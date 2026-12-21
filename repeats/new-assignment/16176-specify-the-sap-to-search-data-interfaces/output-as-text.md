# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Search\_SAP\_Field\_Map.xlsx

[Open the file](output/Search_SAP_Field_Map.xlsx) · Excel workbook, 64 KB

**Sheet: Field map**

| # | Destination | Flow | Attribute | Status | Source system | Source field | Interface | Conversion rule | When the source is blank |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Primary product data | 2 | id | Required | SAP S/4HANA | MATNR (A\_Product.Product) | INT-014. Boomi to Merchant API, product write | Numeric MATNR: strip the leading zeros. MATNR starting CSS-: send as stored. Must equal the Adobe sku. | Cannot be blank in SAP. If no Adobe sku matches, the item has no page: leave it out. |
| 2 | Primary product data | 2 | title | Required | Adobe Commerce | name | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | Send as is. If over 150 characters, cut at the last whole word within 150. (Cut assumed; longest in the sample is 80.) Never use MAKTX. | Required. Leave the item out and list it in the nightly exceptions. (Assumed; no case in the sample.) |
| 3 | Primary product data | 2 | description | Required | Adobe Commerce | description | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | Replace every HTML tag with a space, decode HTML entities, reduce runs of white space to one space, trim. Cut at 5,000 characters. | Required. Leave the item out and list it in the nightly exceptions. (Assumed; no case in the sample.) |
| 4 | Primary product data | 2 | link | Required | Adobe Commerce | url\_key | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | https://www.tulespringssupply.com/ + url\_key + .html | No live page: leave the item out. |
| 5 | Primary product data | 2 | image\_link | Required | Adobe Commerce | base\_image | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | https://www.tulespringssupply.com/media/catalog/product + base\_image. base\_image already starts with a slash. | Blank or no\_selection: leave the item out. |
| 6 | Primary product data | 3 | availability | Required | SAP S/4HANA | LABST, EISBE, WERKS (stock). VMSTA (ProductSalesStatus), UMREZ (QuantityNumerator) | INT-042, reset each day from INT-043. VMSTA and UMREZ from INT-014. Boomi to Merchant API, product write | For each web DC (WEB\_SHIP = X: 9010, 9020, 9030): units = round down( max(0, LABST - EISBE) / UMREZ ). Add the three results. 1 or more: in\_stock. 0 and VMSTA 20: backorder. 0 and any other status: out\_of\_stock. Round down per DC, before adding: half a case in each of two DCs is not a case. Never … | No stock row for a DC: count 0. Blank LABST or EISBE: count 0. Blank VMSTA means active. |
| 7 | Primary product data | 3 | availability\_date | With backorder | SAP S/4HANA | PLIFZ (A\_ProductPlant.PlannedDeliveryDurationInDays) | INT-014. Boomi to Merchant API, product write | Only when availability = backorder. Run date + PLIFZ calendar days, as yyyy-mm-ddT00:00 with the Pacific offset of that date (-0800 or -0700). Recalculated every night. Assumed: INT-014 holds PLIFZ per plant; if the three web DCs differ, use the longest. | Hold: do not send backorder without a date. Send out\_of\_stock and list the item. (Assumed; no case in the sample.) |
| 8 | Primary product data | 1 | price | Required | SAP S/4HANA | REG\_PRICE, KPEIN, KMEIN, REG\_FROM. UMREZ, MEINS, VRKME | INT-033. Units from INT-014. Boomi to Merchant API, product write | Use the record with the latest REG\_FROM that has started. If KMEIN = VRKME: REG\_PRICE / KPEIN. If KMEIN = MEINS: REG\_PRICE / KPEIN x UMREZ. Round half up to 2 decimals, once, at the end. Add " USD". Any other KMEIN: hold. Always the regular price, also during a promo. Send to Google only after … | Hold: the last good value stays in Google and on the page, the record goes to the dead-letter queue, and the owner is alerted. A new item is not sent. |
| 9 | Primary product data | 1 | sale\_price | When on promo | SAP S/4HANA | PROMO\_PRICE, PROMO\_TO, KPEIN, KMEIN. UMREZ, MEINS, VRKME | INT-033. Units from INT-014. Boomi to Merchant API, product write | Same unit rule and rounding as price. Send when PROMO\_TO is the run date or later (running and upcoming). Drop when PROMO\_TO has passed. One promo per item: the running one, else the next to start. If it is not below price, do not send and alert. (Last check assumed; no case in the sample.) | No promo: leave out, and clear any value sent before. |
| 10 | Primary product data | 1 | sale\_price\_effective\_date | With sale\_price | SAP S/4HANA | PROMO\_FROM, PROMO\_TO | INT-033. Boomi to Merchant API, product write | PROMO\_FROM at 00:00 / PROMO\_TO at 23:59, each with its own Pacific offset. Clocks change on 1 November 2026 at 02:00, so a promo from 1 to 30 November is 2026-11-01T00:00-0700/2026-11-30T23:59-0800. | Either date blank: do not send sale\_price. Alert. (Assumed; no case in the sample.) |
| 11 | Primary product data | 2 | brand | Required | Adobe Commerce | brand | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | Send as is. | Required. Leave the item out and list it in the nightly exceptions. (Assumed; no case in the sample.) |
| 12 | Primary product data | 2 | gtin | When one exists | SAP S/4HANA | EAN11 (ProductStandardID), EANTP, MEINH (AlternativeUnit), VRKME (SalesMeasureUnit) | INT-014. Boomi to Merchant API, product write | Take the EAN row where MEINH = VRKME. Send if EANTP is UC, HE or IC. UC shorter than 12 digits: add leading zeros to 12. Send HE (13) and IC (14) as stored. Never send IE. Never use ITEM.EAN11 on a case item: it is the number of the base unit. Check digit must pass, else treat as blank. (Check … | Leave out. Do not fall back to the each code. |
| 13 | Primary product data | 2 | mpn | Send when held | SAP S/4HANA | MFRPN (ProductManufacturerNumber) | INT-014. Boomi to Merchant API, product write | Trim. Send whenever it is filled, with or without a GTIN. | Leave out. |
| 14 | Primary product data | 2 | identifier\_exists | Conditional | SAP S/4HANA | Derived from gtin and mpn above | INT-014. Boomi to Merchant API, product write | Send no when both gtin and mpn are blank after the rules above. Otherwise leave out. Never send yes. | This is the blank rule for gtin and mpn. |
| 15 | Primary product data | 2 | condition | Required | Constant | new | None. Boomi to Merchant API, product write | Always new. | Cannot be blank. |
| 16 | Primary product data | 2 | google\_product\_category | Optional | Adobe Commerce | google\_product\_category | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | Send the full path as is. | Leave out. |
| 17 | Primary product data | 2 | product\_type | Wanted | Adobe Commerce | categories | Adobe catalog export, nightly file to SFTP. No INT number: SAP is not touched. Boomi to Merchant API, product write | Remove "Default Category/" at the start. Replace each remaining "/" with " &gt; ". | Leave out. |
| 18 | Primary product data | 2 | shipping\_weight | Wanted | SAP S/4HANA | BRGEW (GrossWeight), GEWEI (WeightUnit), UMREZ | INT-014. Boomi to Merchant API, product write | BRGEW x UMREZ, no rounding, no trailing zeros, then a space and the unit in lower case: LB to lb, OZ to oz, G to g, KG to kg. Do not convert between units. | BRGEW blank or 0, or GEWEI blank: leave out. |
| 19 | Primary product data | 2 | custom\_label\_0 | Wanted | SAP S/4HANA | MATKL (ProductGroup) | INT-014. Boomi to Merchant API, product write | Look up the material group name in the list on the Lookups tab. INT-014 returns the code only, so the list is kept as a table in Boomi. | Leave out. A code not in the list: leave out and alert. |
| 20 | Local inventory | 3 | store\_code | Required | SAP S/4HANA | GBP\_STORE\_CODE (with WERKS, TYPE, OPEN\_DATE, CLOSE\_DATE, GBP\_STATUS) | INT-078. Boomi: daily file to the Merchant Center SFTP folder, and Merchant API local inventory write on change | Look up WERKS and send GBP\_STORE\_CODE exactly as held. Never build it from the plant number: 11 stores have CSS- codes (1138 is CSS-003). | Leave the store out. It has no Business Profile. |
| 21 | Local inventory | 3 | id | Required | SAP S/4HANA | MATNR | INT-042 and INT-043. Boomi: daily file to the Merchant Center SFTP folder, and Merchant API local inventory write on change | Same rule as primary id. Send only ids that are in the primary product data; Google refuses the rest. | Cannot be blank. No matching product: skip the row. |
| 22 | Local inventory | 3 | availability | Required | SAP S/4HANA | LABST, EISBE. UMREZ | INT-042 on change, INT-043 once a day. UMREZ from INT-014. Boomi: daily file to the Merchant Center SFTP folder, and Merchant API local inventory write on change | units = round down( max(0, LABST - EISBE) / UMREZ ) for the store. 2 or more: in\_stock. 1: limited\_availability. 0: out\_of\_stock. | Blank LABST or EISBE counts as 0. A pair sent yesterday and missing from INT-043 today: 0, out\_of\_stock. |
| 23 | Local inventory | 3 | quantity | Required | SAP S/4HANA | LABST, EISBE. UMREZ | INT-042 on change, INT-043 once a day. UMREZ from INT-014. Boomi: daily file to the Merchant Center SFTP folder, and Merchant API local inventory write on change | The same units figure, as a whole number, never below 0. Assumed: a change in quantity that does not change availability waits for the daily file. Up to 905,000 events a day do not fit the 250,000 write quota. | As availability: 0. |
| 24 | Local inventory | 1 | price | Not sent | None | None | None | Do not send the column. Stores sell at the web price and inherit the product price. | Not applicable. |
| 25 | Page markup | 2 | Product.name | Required | Adobe Commerce | name | None. Written in Adobe, printed by the page template. | Same value as title. | The page does not go live without it. (Assumed.) |
| 26 | Page markup | 2 | Product.sku | Required | Adobe Commerce | sku (= MATNR without leading zeros) | None. Written in Adobe, printed by the page template. | Web SKU as is. | Cannot be blank. |
| 27 | Page markup | 2 | Product.gtin | When one exists | SAP S/4HANA | EAN11, EANTP, MEINH, VRKME | INT-014. Boomi to Adobe POST /async/bulk/V1/products, attribute gtin | Same value and rule as primary gtin. | Write an empty value. The template leaves the property out. |
| 28 | Page markup | 2 | Product.mpn | Send when held | SAP S/4HANA | MFRPN | INT-014. Boomi to Adobe POST /async/bulk/V1/products, attribute mpn | Same value and rule as primary mpn. | Write an empty value. The template leaves the property out. |
| 29 | Page markup | 2 | Product.brand.name | Required | Adobe Commerce | brand | None. Written in Adobe, printed by the page template. | Same value as primary brand. | Content team fills it. List in the nightly exceptions. |
| 30 | Page markup | 2 | Product.image | Required | Adobe Commerce | base\_image | None. Written in Adobe, printed by the page template. | Same URL as image\_link. | no\_selection: the template prints no image; the item is left out of the feed. |
| 31 | Page markup | 2 | Product.description | Required | Adobe Commerce | description | None. Written in Adobe, printed by the page template. | Same plain text as primary description. | Content team fills it. List in the nightly exceptions. |
| 32 | Page markup | 2 | Product.offers.url | Required | Adobe Commerce | url\_key | None. Written in Adobe, printed by the page template. | Same URL as link. | No page. |
| 33 | Page markup | 1 | Product.offers.price | Required | SAP S/4HANA | REG\_PRICE, PROMO\_PRICE, PROMO\_FROM, PROMO\_TO, KPEIN, KMEIN. UMREZ, MEINS, VRKME | INT-033. Boomi to Adobe base-prices and special-price | The promo price while a promo runs, else the regular price. Number only, 2 decimals, no currency. Adobe works it out from the base and special price Boomi writes. | Hold: the last good price stays on the page. Alert. |
| 34 | Page markup | 1 | Product.offers.priceCurrency | Required | Constant | USD | None. Written in Adobe, printed by the page template. | Always USD. | Cannot be blank. |
| 35 | Page markup | 1 | Product.offers.priceValidUntil | During a promo | SAP S/4HANA | PROMO\_TO | INT-033. Boomi to Adobe special-price (to date) | PROMO\_TO as yyyy-mm-dd, only while the promo runs. | No running promo: leave out. |
| 36 | Page markup | 3 | Product.offers.availability | Required | SAP S/4HANA | LABST, EISBE, WERKS. VMSTA, UMREZ | INT-042, reset from INT-043. Boomi to Adobe inventory/source-items. VMSTA reaches Adobe each night with INT-022 (assumed: the template reads it) | Boomi writes units per plant (same sum as primary availability). Web stock in Adobe uses sources 9010, 9020 and 9030 only. Above 0: https://schema.org/InStock. 0 and VMSTA 20: https://schema.org/BackOrder. Else https://schema.org/OutOfStock. | No stock row: 0. |
| 37 | Page markup | 2 | Product.offers.itemCondition | Required | Constant | https://schema.org/NewCondition | None. Written in Adobe, printed by the page template. | Always this value. | Cannot be blank. |
| 38 | Closed quotes | 4 | Google Click ID | Required | Adobe Commerce | gclid (web quote, joined on quote\_no = BSTNK) | Web quotes GET /V1/tsrs/webquotes. Join key from INT-052. Boomi: CSV to the Google Ads SFTP folder, Data Manager import | Trim and upper-case BSTNK, then match quote\_no exactly. Send gclid as stored; upper and lower case matter. | Leave the row out and count it as "no GCLID". Do not use gbraid or wbraid in this phase. |
| 39 | Closed quotes | 4 | Conversion Name | Required | Constant | Equipment quote invoiced | None. Boomi: CSV to the Google Ads SFTP folder, Data Manager import | Always this text, spelled as the conversion action in Google Ads. | Cannot be blank. |
| 40 | Closed quotes | 4 | Conversion Time | Required | SAP S/4HANA | FKDAT, ERZET | INT-052. Boomi: CSV to the Google Ads SFTP folder, Data Manager import | FKDAT + ERZET as yyyy-mm-dd hh:mm:ss with the Pacific offset of that date: -08:00, or -07:00 from 14 March 2027 02:00. Must be no more than 90 days after click\_at. | Hold the row and alert. click\_at blank: leave the row out and count it. (Assumed.) |
| 41 | Closed quotes | 4 | Conversion Value | Required | SAP S/4HANA | NETWR\_SO | INT-052. Boomi: CSV to the Google Ads SFTP folder, Data Manager import | 2 decimals, point as decimal mark, no thousands mark, no currency sign. | Blank, 0 or negative: hold the row and alert. (Assumed.) |
| 42 | Closed quotes | 4 | Conversion Currency | Required | SAP S/4HANA | WAERK | INT-052. Boomi: CSV to the Google Ads SFTP folder, Data Manager import | Must be USD. Anything else: hold the row and alert. | Hold the row and alert. Do not assume USD. |
| 43 | Closed quotes | 4 | Order ID | Required | SAP S/4HANA | VBELN\_SO | INT-052. Boomi: CSV to the Google Ads SFTP folder, Data Manager import | Send exactly as in the file, the same way every time. Google uses it to ignore a repeated row. | Hold the row and alert. Without it a repeat counts twice. |
|   | Which records go |   |   |   |   |   |   |   |   |
|   | Primary product data |   |   | Send an item only if it is in the Adobe catalog export with status 1 and visibility above 1, has a main image, VMSTA is not 40, and it is not a VMSTA 30 item with 0 units in the web DCs. "Nothing left" is read as no sales unit left after the reserve, the same test as availability. An item that … |   |   |   |   |   |
|   | Local inventory |   |   | Plants with TYPE ST, OPEN\_DATE reached, CLOSE\_DATE blank or still ahead, and GBP\_STATUS = Verified. On 10 November that is 135 stores and 1,513,843 store and item rows (sum of RANGED\_WEB\_SKUS). The test runs every night, so a store joins by itself once its profile is verified. |   |   |   |   |   |
|   | Page markup |   |   | Every live product page. |   |   |   |   |   |
|   | Closed quotes |   |   | INT-052 rows invoiced in the last 30 days where BSTNK is WQ- and 7 digits, the web quote has a gclid, and first invoice is no more than 90 days after click\_at. Drop KUNNR, NAME1 and SMTP\_ADDR as the file is read. They are not stored and not sent. |   |   |   |   |   |
|   | How to read this map |   |   |   |   |   |   |   |   |
|   | Flow |   |   | 1 price and promo, 2 item data, 3 stock, 4 closed quotes, as in the specification. |   |   |   |   |   |
|   | Hold |   |   | Keep the last good value in the target, put the record in the dead-letter queue, alert the interface owner. |   |   |   |   |   |
|   | Merchant API form |   |   | The Sample output tab shows values as text, the way the requirements write them. The API takes the same values in its own types: 15.99 USD as amountMicros 15990000 with currencyCode USD; in\_stock as IN\_STOCK; times may come back in UTC (2026-11-01T00:00-0700 is 2026-11-01T07:00:00Z). Compare after … |   |   |   |   |   |
|   | Source field names |   |   | SAP field first, OData property in brackets where the register gives one. |   |   |   |   |   |

**Sheet: Sample output**

| id | title | description | link | image\_link | availability | availability\_date | price | sale\_price | sale\_price\_effective\_date | brand | gtin | mpn | identifier\_exists | condition | google\_product\_category |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 402526 | Harrow &amp; Pike 8" Chef Knife with White Handle | High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-8in-chef-knife-with-white-handle-402526.html | https://www.tulespringssupply.com/media/catalog/product/h/a/402526\_main.jpg | in\_stock |   | 18.49 USD |   |   | Harrow &amp; Pike | 852417000612 | HP-8108W |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 402699 | Harrow &amp; Pike 10" Chef Knife with White Handle | High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-10in-chef-knife-with-white-handle-402699.html | https://www.tulespringssupply.com/media/catalog/product/h/a/402699\_main.jpg | in\_stock |   | 21.99 USD | 18.69 USD | 2026-11-01T00:00-0700/2026-11-30T23:59-0800 | Harrow &amp; Pike | 852417000698 | HP-8110W |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 402829 | Harrow &amp; Pike 10" Chef Knife with Black Handle | High-carbon stainless blade holds its edge through a full prep shift. Black handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-10in-chef-knife-with-black-handle-402829.html | https://www.tulespringssupply.com/media/catalog/product/h/a/402829\_main.jpg | in\_stock |   | 21.99 USD |   |   | Harrow &amp; Pike | 852417000759 | HP-8110B |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 403257 | Harrow &amp; Pike 12" Chef Knife with Black Handle | High-carbon stainless blade holds its edge through a full prep shift. Black handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-12in-chef-knife-with-black-handle-403257.html | https://www.tulespringssupply.com/media/catalog/product/h/a/403257\_main.jpg | in\_stock |   | 26.49 USD |   |   | Harrow &amp; Pike | 852417000834 | HP-8112B |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 403413 | Harrow &amp; Pike 6" Boning Knife with White Handle | High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-6in-boning-knife-with-white-handle-403413.html | https://www.tulespringssupply.com/media/catalog/product/h/a/403413\_main.jpg | in\_stock |   | 13.79 USD |   |   | Harrow &amp; Pike | 852417000865 | HP-8206W |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 403705 | Harrow &amp; Pike 10" Bread Knife with White Handle | High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-10in-bread-knife-with-white-handle-403705.html | https://www.tulespringssupply.com/media/catalog/product/h/a/403705\_main.jpg | out\_of\_stock |   | 16.99 USD |   |   | Harrow &amp; Pike | 852417000933 | HP-8310W |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 403833 | Harrow &amp; Pike 3 1/4" Paring Knife with Red Handle | High-carbon stainless blade holds its edge through a full prep shift. Red handle is textured for a wet grip and NSF listed. | https://www.tulespringssupply.com/harrow-and-pike-3-1-4in-paring-knife-with-red-handle-403833.html | https://www.tulespringssupply.com/media/catalog/product/h/a/403833\_main.jpg | in\_stock |   | 4.29 USD |   |   | Harrow &amp; Pike | 852417001008 | HP-8403R |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |
| 404124 | Harrow &amp; Pike 7" Stainless Steel Utility Tongs | Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 7 inches long. | https://www.tulespringssupply.com/harrow-and-pike-7in-stainless-steel-utility-tongs-404124.html | https://www.tulespringssupply.com/media/catalog/product/h/a/404124\_main.jpg | in\_stock |   | 2.19 USD |   |   | Harrow &amp; Pike | 852417001053 | HP-T07 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |
| 404132 | Harrow &amp; Pike 9" Stainless Steel Utility Tongs | Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 9 inches long. | https://www.tulespringssupply.com/harrow-and-pike-9in-stainless-steel-utility-tongs-404132.html | https://www.tulespringssupply.com/media/catalog/product/h/a/404132\_main.jpg | out\_of\_stock |   | 2.49 USD |   |   | Harrow &amp; Pike | 852417001107 | HP-T09 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |
| 404153 | Harrow &amp; Pike 12" Stainless Steel Utility Tongs | Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 12 inches long. | https://www.tulespringssupply.com/harrow-and-pike-12in-stainless-steel-utility-tongs-404153.html | https://www.tulespringssupply.com/media/catalog/product/h/a/404153\_main.jpg | in\_stock |   | 2.89 USD | 2.59 USD | 2026-11-01T00:00-0700/2026-11-30T23:59-0800 | Harrow &amp; Pike | 852417001183 | HP-T12 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |
| 404248 | Harrow &amp; Pike 12" Stainless Steel Utility Tongs with Blue Coated Handle | Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 12 inches long. | https://www.tulespringssupply.com/harrow-and-pike-12in-stainless-steel-utility-tongs-with-blue-coated-handle-404248.html | https://www.tulespringssupply.com/media/catalog/product/h/a/404248\_main.jpg | in\_stock |   | 4.59 USD |   |   | Harrow &amp; Pike | 852417001268 | HP-T12BL |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |
| 404785 | Harrow &amp; Pike 1 oz. One-Piece Stainless Steel Ladle | One-piece construction leaves no weld to trap food. Capacity of 1 fl. oz. is stamped in the handle. | https://www.tulespringssupply.com/harrow-and-pike-1-oz-one-piece-stainless-steel-ladle-404785.html | https://www.tulespringssupply.com/media/catalog/product/h/a/404785\_main.jpg | in\_stock |   | 2.69 USD |   |   | Harrow &amp; Pike | 852417001350 | HP-L01 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |
| 404836 | Harrow &amp; Pike 2 oz. One-Piece Stainless Steel Ladle | One-piece construction leaves no weld to trap food. Capacity of 2 fl. oz. is stamped in the handle. | https://www.tulespringssupply.com/harrow-and-pike-2-oz-one-piece-stainless-steel-ladle-404836.html | https://www.tulespringssupply.com/media/catalog/product/h/a/404836\_main.jpg | in\_stock |   | 2.99 USD |   |   | Harrow &amp; Pike | 852417001404 | HP-L02 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |
| 405241 | Harrow &amp; Pike 4 oz. One-Piece Stainless Steel Ladle | One-piece construction leaves no weld to trap food. Capacity of 4 fl. oz. is stamped in the handle. | https://www.tulespringssupply.com/harrow-and-pike-4-oz-one-piece-stainless-steel-ladle-405241.html | https://www.tulespringssupply.com/media/catalog/product/h/a/405241\_main.jpg | in\_stock |   | 3.59 USD |   |   | Harrow &amp; Pike | 852417001428 | HP-L04 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |
| 405521 | Harrow &amp; Pike 6 oz. One-Piece Stainless Steel Ladle | One-piece construction leaves no weld to trap food. Capacity of 6 fl. oz. is stamped in the handle. | https://www.tulespringssupply.com/harrow-and-pike-6-oz-one-piece-stainless-steel-ladle-405521.html | https://www.tulespringssupply.com/media/catalog/product/h/a/405521\_main.jpg | in\_stock |   | 4.19 USD |   |   | Harrow &amp; Pike | 852417001480 | HP-L06 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |
| 405632 | Harrow &amp; Pike 8 oz. One-Piece Stainless Steel Ladle | One-piece construction leaves no weld to trap food. Capacity of 8 fl. oz. is stamped in the handle. | https://www.tulespringssupply.com/harrow-and-pike-8-oz-one-piece-stainless-steel-ladle-405632.html | https://www.tulespringssupply.com/media/catalog/product/h/a/405632\_main.jpg | out\_of\_stock |   | 4.79 USD |   |   | Harrow &amp; Pike | 852417001503 | HP-L08 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |
| 405737 | Millrace 15" x 20" x 1/2" White Polyethylene Cutting Board | High-density polyethylene board resists scoring and will not dull blades. White for color-coded prep stations. | https://www.tulespringssupply.com/millrace-15in-x-20in-x-1-2in-white-polyethylene-cutting-board-405737.html | https://www.tulespringssupply.com/media/catalog/product/m/i/405737\_main.jpg | in\_stock |   | 15.99 USD |   |   | Millrace | 062519000414 | CB1520-WH |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |
| CSS-20418 | Millrace 15" x 20" x 1/2" Green Polyethylene Cutting Board | High-density polyethylene board resists scoring and will not dull blades. Green for color-coded prep stations. | https://www.tulespringssupply.com/millrace-15in-x-20in-x-1-2in-green-polyethylene-cutting-board-css-20418.html | https://www.tulespringssupply.com/media/catalog/product/m/i/css-20418\_main.jpg | in\_stock |   | 17.49 USD |   |   | Millrace | 062519000421 | CB1520-GN |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |
| CSS-20455 | Millrace 15" x 20" x 1/2" Red Polyethylene Cutting Board | High-density polyethylene board resists scoring and will not dull blades. Red for color-coded prep stations. | https://www.tulespringssupply.com/millrace-15in-x-20in-x-1-2in-red-polyethylene-cutting-board-css-20455.html | https://www.tulespringssupply.com/media/catalog/product/m/i/css-20455\_main.jpg | in\_stock |   | 17.49 USD |   |   | Millrace | 062519000476 | CB1520-RD |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |
| 406379 | Millrace 18" x 24" x 1/2" White Polyethylene Cutting Board | High-density polyethylene board resists scoring and will not dull blades. White for color-coded prep stations. | https://www.tulespringssupply.com/millrace-18in-x-24in-x-1-2in-white-polyethylene-cutting-board-406379.html | https://www.tulespringssupply.com/media/catalog/product/m/i/406379\_main.jpg | in\_stock |   | 22.99 USD |   |   | Millrace | 062519000537 | CB1824-WH |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |
| CSS-20492 | Millrace 18" x 24" x 1/2" Yellow Polyethylene Cutting Board | High-density polyethylene board resists scoring and will not dull blades. Yellow for color-coded prep stations. | https://www.tulespringssupply.com/millrace-18in-x-24in-x-1-2in-yellow-polyethylene-cutting-board-css-20492.html | https://www.tulespringssupply.com/media/catalog/product/m/i/css-20492\_main.jpg | in\_stock |   | 24.99 USD |   |   | Millrace | 062519000582 | CB1824-YL |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |
| 406792 | Millrace 12" x 18" x 1/2" White Polyethylene Cutting Board | High-density polyethylene board resists scoring and will not dull blades. White for color-coded prep stations. | https://www.tulespringssupply.com/millrace-12in-x-18in-x-1-2in-white-polyethylene-cutting-board-406792.html | https://www.tulespringssupply.com/media/catalog/product/m/i/406792\_main.jpg | in\_stock |   | 10.99 USD |   |   | Millrace | 062519000612 | CB1218-WH |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |
| 407228 | Millrace 2 Qt. Clear Square Polycarbonate Food Storage Container | Break-resistant polycarbonate with molded quart and liter graduations. Holds 2 quarts; lid sold separately. | https://www.tulespringssupply.com/millrace-2-qt-clear-square-polycarbonate-food-storage-container-407228.html | https://www.tulespringssupply.com/media/catalog/product/m/i/407228\_main.jpg | in\_stock |   | 8.49 USD |   |   | Millrace | 062519000674 | FS02C |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |
| 407615 | Millrace 4 Qt. Clear Square Polycarbonate Food Storage Container | Break-resistant polycarbonate with molded quart and liter graduations. Holds 4 quarts; lid sold separately. | https://www.tulespringssupply.com/millrace-4-qt-clear-square-polycarbonate-food-storage-container-407615.html | https://www.tulespringssupply.com/media/catalog/product/m/i/407615\_main.jpg | in\_stock |   | 11.29 USD |   |   | Millrace | 062519000681 | FS04C |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |
| 408057 | Millrace 6 Qt. Clear Square Polycarbonate Food Storage Container | Break-resistant polycarbonate with molded quart and liter graduations. Holds 6 quarts; lid sold separately. | https://www.tulespringssupply.com/millrace-6-qt-clear-square-polycarbonate-food-storage-container-408057.html | https://www.tulespringssupply.com/media/catalog/product/m/i/408057\_main.jpg | in\_stock |   | 14.79 USD | 12.59 USD | 2026-11-01T00:00-0700/2026-11-30T23:59-0800 | Millrace | 062519000704 | FS06C |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |
| 408112 | Millrace 8 Qt. Clear Square Polycarbonate Food Storage Container | Break-resistant polycarbonate with molded quart and liter graduations. Holds 8 quarts; lid sold separately. | https://www.tulespringssupply.com/millrace-8-qt-clear-square-polycarbonate-food-storage-container-408112.html | https://www.tulespringssupply.com/media/catalog/product/m/i/408112\_main.jpg | in\_stock |   | 16.99 USD |   |   | Millrace | 062519000773 | FS08C |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |
| 408355 | Millrace 12 Qt. Clear Square Polycarbonate Food Storage Container | Break-resistant polycarbonate with molded quart and liter graduations. Holds 12 quarts; lid sold separately. | https://www.tulespringssupply.com/millrace-12-qt-clear-square-polycarbonate-food-storage-container-408355.html | https://www.tulespringssupply.com/media/catalog/product/m/i/408355\_main.jpg | in\_stock |   | 24.49 USD |   |   | Millrace | 062519000810 | FS12C |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |
| 408823 | Millrace 22 Qt. Clear Square Polycarbonate Food Storage Container | Break-resistant polycarbonate with molded quart and liter graduations. Holds 22 quarts; lid sold separately. | https://www.tulespringssupply.com/millrace-22-qt-clear-square-polycarbonate-food-storage-container-408823.html | https://www.tulespringssupply.com/media/catalog/product/m/i/408823\_main.jpg | out\_of\_stock |   | 36.49 USD |   |   | Millrace | 062519000841 | FS22C |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |
| 409057 | Millrace 20" x 15" x 5" Gray Polypropylene Bus Tub | Reinforced rim and smooth bottom for stacking and sliding. 5 inch depth. | https://www.tulespringssupply.com/millrace-20in-x-15in-x-5in-gray-polypropylene-bus-tub-409057.html | https://www.tulespringssupply.com/media/catalog/product/m/i/409057\_main.jpg | in\_stock |   | 7.29 USD |   |   | Millrace | 062519000919 | BT5-GY |   | new | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |
| 409126 | Millrace 20" x 15" x 7" Gray Polypropylene Bus Tub | Reinforced rim and smooth bottom for stacking and sliding. 7 inch depth. | https://www.tulespringssupply.com/millrace-20in-x-15in-x-7in-gray-polypropylene-bus-tub-409126.html | https://www.tulespringssupply.com/media/catalog/product/m/i/409126\_main.jpg | in\_stock |   | 8.49 USD |   |   | Millrace | 062519000933 | BT7-GY |   | new | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |
| 409404 | Millrace 20" x 15" x 7" Black Polypropylene Bus Tub | Reinforced rim and smooth bottom for stacking and sliding. 7 inch depth. | https://www.tulespringssupply.com/millrace-20in-x-15in-x-7in-black-polypropylene-bus-tub-409404.html | https://www.tulespringssupply.com/media/catalog/product/m/i/409404\_main.jpg | in\_stock |   | 8.49 USD |   |   | Millrace | 062519000940 | BT7-BK |   | new | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |
| CSS-20529 | Millrace 20" x 15" x 5" Black, 12/Case Polypropylene Bus Tub | Reinforced rim and smooth bottom for stacking and sliding. 5 inch depth. | https://www.tulespringssupply.com/millrace-20in-x-15in-x-5in-black-12-case-polypropylene-bus-tub-css-20529.html | https://www.tulespringssupply.com/media/catalog/product/m/i/css-20529\_main.jpg | in\_stock |   | 79.99 USD |   |   | Millrace | 10062519001005 | BT5-BK |   | new | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |
| CSS-20566 | Millrace 20" x 15" x 7" Gray, 12/Case Polypropylene Bus Tub | Reinforced rim and smooth bottom for stacking and sliding. 7 inch depth. | https://www.tulespringssupply.com/millrace-20in-x-15in-x-7in-gray-12-case-polypropylene-bus-tub-css-20566.html | https://www.tulespringssupply.com/media/catalog/product/m/i/css-20566\_main.jpg | in\_stock |   | 92.99 USD |   |   | Millrace | 10062519001081 | BT7-GY12 |   | new | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |
| 410543 | Ferrowell 7" Aluminum Fry Pan | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 7 inch top diameter. | https://www.tulespringssupply.com/ferrowell-7in-aluminum-fry-pan-410543.html | https://www.tulespringssupply.com/media/catalog/product/f/e/410543\_main.jpg | in\_stock |   | 11.49 USD |   |   | Ferrowell | 839551000340 | FW-FP07 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 410676 | Ferrowell 8" Aluminum Fry Pan | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 8 inch top diameter. | https://www.tulespringssupply.com/ferrowell-8in-aluminum-fry-pan-410676.html | https://www.tulespringssupply.com/media/catalog/product/f/e/410676\_main.jpg | in\_stock |   | 12.99 USD |   |   | Ferrowell | 839551000364 | FW-FP08 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 410976 | Ferrowell 10" Aluminum Fry Pan | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 10 inch top diameter. | https://www.tulespringssupply.com/ferrowell-10in-aluminum-fry-pan-410976.html | https://www.tulespringssupply.com/media/catalog/product/f/e/410976\_main.jpg | in\_stock |   | 17.49 USD |   |   | Ferrowell | 839551000456 | FW-FP10 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 411189 | Ferrowell 12" Aluminum Fry Pan | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 12 inch top diameter. | https://www.tulespringssupply.com/ferrowell-12in-aluminum-fry-pan-411189.html | https://www.tulespringssupply.com/media/catalog/product/f/e/411189\_main.jpg | in\_stock |   | 23.99 USD |   |   | Ferrowell | 839551000548 | FW-FP12 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 411589 | Ferrowell 8" Aluminum Fry Pan with Non-Stick Coating | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 8 inch top diameter. | https://www.tulespringssupply.com/ferrowell-8in-aluminum-fry-pan-with-non-stick-coating-411589.html | https://www.tulespringssupply.com/media/catalog/product/f/e/411589\_main.jpg | in\_stock |   | 18.99 USD |   |   | Ferrowell | 839551000555 | FW-FP08N |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 411602 | Ferrowell 10" Aluminum Fry Pan with Non-Stick Coating | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 10 inch top diameter. | https://www.tulespringssupply.com/ferrowell-10in-aluminum-fry-pan-with-non-stick-coating-411602.html | https://www.tulespringssupply.com/media/catalog/product/f/e/411602\_main.jpg | in\_stock |   | 24.99 USD | 20.99 USD | 2026-11-01T00:00-0700/2026-11-30T23:59-0800 | Ferrowell | 839551000586 | FW-FP10N |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 411635 | Ferrowell 12" Aluminum Fry Pan with Non-Stick Coating | Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 12 inch top diameter. | https://www.tulespringssupply.com/ferrowell-12in-aluminum-fry-pan-with-non-stick-coating-411635.html | https://www.tulespringssupply.com/media/catalog/product/f/e/411635\_main.jpg | in\_stock |   | 33.49 USD |   |   | Ferrowell | 839551000678 | FW-FP12N |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |
| 412353 | Ferrowell 12 Qt. Heavy-Duty Aluminum Stock Pot | Riveted loop handles and a thick base for long simmers. 12 quart capacity. Cover sold separately. | https://www.tulespringssupply.com/ferrowell-12-qt-heavy-duty-aluminum-stock-pot-412353.html | https://www.tulespringssupply.com/media/catalog/product/f/e/412353\_main.jpg | in\_stock |   | 38.99 USD |   |   | Ferrowell | 839551000777 | FW-SP12 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |
| 412749 | Ferrowell 20 Qt. Heavy-Duty Aluminum Stock Pot | Riveted loop handles and a thick base for long simmers. 20 quart capacity. Cover sold separately. | https://www.tulespringssupply.com/ferrowell-20-qt-heavy-duty-aluminum-stock-pot-412749.html | https://www.tulespringssupply.com/media/catalog/product/f/e/412749\_main.jpg | in\_stock |   | 52.99 USD | 46.99 USD | 2026-11-01T00:00-0700/2026-11-30T23:59-0800 | Ferrowell | 839551000784 | FW-SP20 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |
| 412816 | Ferrowell 40 Qt. Heavy-Duty Aluminum Stock Pot | Riveted loop handles and a thick base for long simmers. 40 quart capacity. Cover sold separately. | https://www.tulespringssupply.com/ferrowell-40-qt-heavy-duty-aluminum-stock-pot-412816.html | https://www.tulespringssupply.com/media/catalog/product/f/e/412816\_main.jpg | in\_stock |   | 89.99 USD |   |   | Ferrowell | 839551000876 | FW-SP40 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |
| 413081 | Ferrowell 60 Qt. Heavy-Duty Aluminum Stock Pot | Riveted loop handles and a thick base for long simmers. 60 quart capacity. Cover sold separately. | https://www.tulespringssupply.com/ferrowell-60-qt-heavy-duty-aluminum-stock-pot-413081.html | https://www.tulespringssupply.com/media/catalog/product/f/e/413081\_main.jpg | in\_stock |   | 124.99 USD |   |   | Ferrowell | 839551000890 | FW-SP60 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |
| 413440 | Ferrowell 20 Qt. Stainless Steel Induction-Ready Stock Pot | Riveted loop handles and a thick base for long simmers. 20 quart capacity. Cover sold separately. | https://www.tulespringssupply.com/ferrowell-20-qt-stainless-steel-induction-ready-stock-pot-413440.html | https://www.tulespringssupply.com/media/catalog/product/f/e/413440\_main.jpg | in\_stock |   | 109.99 USD |   |   | Ferrowell | 839551000937 | FW-SS20 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |
| 413475 | Ferrowell 40 Qt. Stainless Steel Induction-Ready Stock Pot | Riveted loop handles and a thick base for long simmers. 40 quart capacity. Cover sold separately. | https://www.tulespringssupply.com/ferrowell-40-qt-stainless-steel-induction-ready-stock-pot-413475.html | https://www.tulespringssupply.com/media/catalog/product/f/e/413475\_main.jpg | out\_of\_stock |   | 179.99 USD |   |   | Ferrowell | 839551001019 | FW-SS40 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |
| 413903 | Ferrowell Full Size 18 Gauge 18" x 26" Aluminum Sheet Pan | Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 26". Fits standard bun pan racks. | https://www.tulespringssupply.com/ferrowell-full-size-18-gauge-18in-x-26in-aluminum-sheet-pan-413903.html | https://www.tulespringssupply.com/media/catalog/product/f/e/413903\_main.jpg | in\_stock |   | 14.99 USD |   |   | Ferrowell | 839551001095 | FW-BP18F |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |
| 413985 | Ferrowell Half Size 18 Gauge 18" x 13" Aluminum Sheet Pan | Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 13". Fits standard bun pan racks. | https://www.tulespringssupply.com/ferrowell-half-size-18-gauge-18in-x-13in-aluminum-sheet-pan-413985.html | https://www.tulespringssupply.com/media/catalog/product/f/e/413985\_main.jpg | in\_stock |   | 8.29 USD | 7.29 USD | 2026-11-01T00:00-0700/2026-11-30T23:59-0800 | Ferrowell | 839551001118 | FW-BP18H |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |
| 414263 | Ferrowell Half Size 19 Gauge 18" x 13" Aluminum Sheet Pan | Wire-in-rim aluminum sheet pan, 19 gauge, 18" x 13". Fits standard bun pan racks. | https://www.tulespringssupply.com/ferrowell-half-size-19-gauge-18in-x-13in-aluminum-sheet-pan-414263.html | https://www.tulespringssupply.com/media/catalog/product/f/e/414263\_main.jpg | in\_stock |   | 6.79 USD |   |   | Ferrowell | 839551001194 | FW-BP19H |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |
| 414278 | Ferrowell Quarter Size 18 Gauge 9 1/2" x 13" Aluminum Sheet Pan | Wire-in-rim aluminum sheet pan, 18 gauge, 9 1/2" x 13". Fits standard bun pan racks. | https://www.tulespringssupply.com/ferrowell-quarter-size-18-gauge-9-1-2in-x-13in-aluminum-sheet-pan-414278.html | https://www.tulespringssupply.com/media/catalog/product/f/e/414278\_main.jpg | in\_stock |   | 5.99 USD |   |   | Ferrowell | 839551001262 | FW-BP18Q |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |
| 414465 | Ferrowell Full Size 18 Gauge 18" x 26" Aluminum Sheet Pan - 12/Case | Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 26". Fits standard bun pan racks. | https://www.tulespringssupply.com/ferrowell-full-size-18-gauge-18in-x-26in-aluminum-sheet-pan-12-case-414465.html | https://www.tulespringssupply.com/media/catalog/product/f/e/414465\_main.jpg | in\_stock |   | 159.99 USD |   |   | Ferrowell | 10839551001337 | FW-BP18F-12 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |
| 414766 | Ferrowell Half Size 18 Gauge 18" x 13" Aluminum Sheet Pan - 12/Case | Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 13". Fits standard bun pan racks. | https://www.tulespringssupply.com/ferrowell-half-size-18-gauge-18in-x-13in-aluminum-sheet-pan-12-case-414766.html | https://www.tulespringssupply.com/media/catalog/product/f/e/414766\_main.jpg | in\_stock |   | 87.99 USD |   |   | Ferrowell |   | FW-BP18H-12 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |
| 414804 | Solano China 6 1/4" Bright White Wide Rim Porcelain Plate - 36/Case | Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 36 per case. | https://www.tulespringssupply.com/solano-china-6-1-4in-bright-white-wide-rim-porcelain-plate-36-case-414804.html | https://www.tulespringssupply.com/media/catalog/product/s/o/414804\_main.jpg | in\_stock |   | 74.99 USD |   |   | Solano China |   | SC-WR06 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |
| 414885 | Solano China 9" Bright White Wide Rim Porcelain Plate - 24/Case | Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 24 per case. | https://www.tulespringssupply.com/solano-china-9in-bright-white-wide-rim-porcelain-plate-24-case-414885.html | https://www.tulespringssupply.com/media/catalog/product/s/o/414885\_main.jpg | in\_stock |   | 83.99 USD |   |   | Solano China | 10866274000248 | SC-WR09 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |
| 415250 | Solano China 10 1/4" Bright White Wide Rim Porcelain Plate - 12/Case | Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case. | https://www.tulespringssupply.com/solano-china-10-1-4in-bright-white-wide-rim-porcelain-plate-12-case-415250.html | https://www.tulespringssupply.com/media/catalog/product/s/o/415250\_main.jpg | in\_stock |   | 61.99 USD | 54.99 USD | 2026-11-20T00:00-0800/2026-11-30T23:59-0800 | Solano China | 10866274000323 | SC-WR10 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |
| 415379 | Solano China 12" Bright White Wide Rim Porcelain Plate - 12/Case | Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case. | https://www.tulespringssupply.com/solano-china-12in-bright-white-wide-rim-porcelain-plate-12-case-415379.html | https://www.tulespringssupply.com/media/catalog/product/s/o/415379\_main.jpg | in\_stock |   | 86.49 USD |   |   | Solano China |   | SC-WR12 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |
| 415727 | Solano China 10 1/4" Ivory Narrow Rim Porcelain Plate - 12/Case | Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case. | https://www.tulespringssupply.com/solano-china-10-1-4in-ivory-narrow-rim-porcelain-plate-12-case-415727.html | https://www.tulespringssupply.com/media/catalog/product/s/o/415727\_main.jpg | in\_stock |   | 57.49 USD |   |   | Solano China | 10866274000460 | SC-NR10 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |
| 415792 | Solano China 11 3/4" Matte Black Coupe Porcelain Plate - 12/Case | Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case. | https://www.tulespringssupply.com/solano-china-11-3-4in-matte-black-coupe-porcelain-plate-12-case-415792.html | https://www.tulespringssupply.com/media/catalog/product/s/o/415792\_main.jpg | in\_stock |   | 102.99 USD |   |   | Solano China | 10866274000514 | SC-CP11 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |
| 416501 | Solano China 8 oz. Bright White Porcelain Bouillon Bowl - 36/Case | Deep well keeps soups and pasta hot to the table. 8 oz. capacity, 36 per case. | https://www.tulespringssupply.com/solano-china-8-oz-bright-white-porcelain-bouillon-bowl-36-case-416501.html | https://www.tulespringssupply.com/media/catalog/product/s/o/416501\_main.jpg | in\_stock |   | 88.99 USD |   |   | Solano China | 10866274000651 | SC-BB08 |   | new | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Bowls |

… (93 more rows and more columns in the original file)

**Sheet: Left out**

| id | SAP MATNR | SAP short text (MAKTX) | Page name | Reason | Second reason | Evidence, 10 November | What brings it back |
|---|---|---|---|---|---|---|---|
| 404514 | 000000000000404514 | TONG UTIL 12IN SS RED HDL | Harrow &amp; Pike 12" Stainless Steel Utility Tongs with Red Coated Handle | Blocked for sale |   | VMSTA = 40 | Sales status changed in SAP |
| 404614 | 000000000000404614 | TONG UTIL 16IN SS | Harrow &amp; Pike 16" Stainless Steel Utility Tongs | Phase-out, nothing left to sell |   | VMSTA = 30; no sales unit after the reserve. 9010: 2 on hand, 2 reserve; 9020: 2 on hand, 2 reserve; 9030: 0 on hand, 0 reserve (EA, 1 per EA) | Stock above the reserve in a web DC |
| 408762 | 000000000000408762 | FD STOR CNTR SQ 18QT CLR PC |   | No web page |   | Not in the Adobe catalog export of 10 November | Content team creates and enables the page |
| 411965 | 000000000000411965 | FRY PAN ALUM 14IN NSTK | Ferrowell 14" Aluminum Fry Pan with Non-Stick Coating | Blocked for sale | Page not live | VMSTA = 40. Adobe status = 2 (disabled) | Sales status changed in SAP; Content team enables the page |
| 416042 | 000000000000416042 | PLATE 9IN BLK CPE PORC | Solano China 9" Matte Black Coupe Porcelain Plate - 24/Case | Phase-out, nothing left to sell |   | VMSTA = 30; no sales unit after the reserve. 9010: 0 on hand, 0 reserve; 9020: 48 on hand, 48 reserve; 9030: 0 on hand, 0 reserve (EA, 24 per CS) | Stock above the reserve in a web DC |
| 417298 | 000000000000417298 | GLS 10OZ ROCKS STK | Dunmore 10 oz. Stackable Rocks Glass - 36/Case | Page not live |   | Adobe status = 2 (disabled) | Content team enables the page |
| 423545 | 000000000000423545 | TO CNTR BAG 9X9 1C 200CS | Paxton Ridge 9" x 9" x 3" 1-Compartment Bagasse Clamshell - 200/Case | No main image |   | base\_image = no\_selection | Content team adds a main image |
| 427175 | 000000000000427175 | NAPKIN BEV 2PLY BLK 1000CS | Springs Select 2-Ply Black Beverage Napkin, 9" x 9" - 1000/Case | Phase-out, nothing left to sell |   | VMSTA = 30; no sales unit after the reserve. 9010: 0 on hand, 0 reserve; 9020: 8 on hand, 8 reserve; 9030: 8 on hand, 8 reserve (PK, 4 per CS) | Stock above the reserve in a web DC |
| 427914 | 000000000000427914 | CHEM DISHMCH LT 5GL 1CS | Vantrel Low-Temp Dish Machine Detergent, 5 Gallon - 1/Case | Blocked for sale | Page not live | VMSTA = 40. Adobe status = 2 (disabled) | Sales status changed in SAP; Content team enables the page |
| 430639 | 000000000000430639 | PAN RACK 10T ALUM KD |   | No web page |   | Not in the Adobe catalog export of 10 November | Content team creates and enables the page |
| 437552 | 000000000000437552 | STEAK KNF PAKKA 12PK | Dunmore 5" Steak Knife with Pakkawood Handle - 12/Case | Blocked for sale | Page not live | VMSTA = 40. Adobe status = 2 (disabled) | Sales status changed in SAP; Content team enables the page |
| 438097 | 000000000000438097 | SQZ BTL 12OZ RED 6CS | Springs Select 12 oz. Red Squeeze Bottle - 6/Case | No main image |   | base\_image = no\_selection | Content team adds a main image |
| 438598 | 000000000000438598 | S&amp;P SHKR 2OZ GLS 24CS | Springs Select 2 oz. Glass Salt and Pepper Shaker - 24/Case | No main image |   | base\_image = no\_selection | Content team adds a main image |
| 440071 | 000000000000440071 | TBL TOP 30X30 WAL/OAK |   | No web page |   | Not in the Adobe catalog export of 10 November | Content team creates and enables the page |
| 440434 | 000000000000440434 | BOOSTER SEAT STK BLK | Springs Select Stacking Plastic Booster Seat, Black | No main image |   | base\_image = no\_selection | Content team adds a main image |

**Sheet: Working**

| MATNR | id | Result | VMSTA | MEINS | VRKME | UMREZ | KMEIN | KPEIN | REG\_PRICE | PROMO\_PRICE | Promo on 10 Nov | Regular price per sales unit | EAN11 on the sales unit, as stored | EANTP | gtin after rules |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 000000000000402526 | 402526 | Sent |   | EA | EA | 1 | EA | 1 | 18.49 | 16.29 | finished | 18.49 | 852417000612 | UC | 852417000612 |
| 000000000000402699 | 402699 | Sent |   | EA | EA | 1 | EA | 1 | 21.99 | 18.69 | running | 21.99 | 852417000698 | UC | 852417000698 |
| 000000000000402829 | 402829 | Sent |   | EA | EA | 1 | EA | 1 | 21.99 |   |   | 21.99 | 852417000759 | UC | 852417000759 |
| 000000000000403257 | 403257 | Sent |   | EA | EA | 1 | EA | 1 | 26.49 |   |   | 26.49 | 852417000834 | UC | 852417000834 |
| 000000000000403413 | 403413 | Sent |   | EA | EA | 1 | EA | 1 | 13.79 |   |   | 13.79 | 852417000865 | UC | 852417000865 |
| 000000000000403705 | 403705 | Sent |   | EA | EA | 1 | EA | 1 | 16.99 |   |   | 16.99 | 852417000933 | UC | 852417000933 |
| 000000000000403833 | 403833 | Sent |   | EA | EA | 1 | EA | 1 | 4.29 |   |   | 4.29 | 852417001008 | UC | 852417001008 |
| 000000000000404124 | 404124 | Sent |   | EA | EA | 1 | EA | 1 | 2.19 |   |   | 2.19 | 852417001053 | UC | 852417001053 |
| 000000000000404132 | 404132 | Sent |   | EA | EA | 1 | EA | 1 | 2.49 |   |   | 2.49 | 852417001107 | UC | 852417001107 |
| 000000000000404153 | 404153 | Sent |   | EA | EA | 1 | EA | 1 | 2.89 | 2.59 | running | 2.89 | 852417001183 | UC | 852417001183 |
| 000000000000404248 | 404248 | Sent |   | EA | EA | 1 | EA | 1 | 4.59 |   |   | 4.59 | 852417001268 | UC | 852417001268 |
| 000000000000404514 | 404514 | Left out | 40 | EA | EA | 1 | EA | 1 | 4.59 |   |   | 4.59 | 852417001275 | UC | 852417001275 |
| 000000000000404614 | 404614 | Left out | 30 | EA | EA | 1 | EA | 1 | 3.79 |   |   | 3.79 | 852417001299 | UC | 852417001299 |
| 000000000000404785 | 404785 | Sent |   | EA | EA | 1 | EA | 1 | 2.69 |   |   | 2.69 | 852417001350 | UC | 852417001350 |
| 000000000000404836 | 404836 | Sent |   | EA | EA | 1 | EA | 1 | 2.99 |   |   | 2.99 | 852417001404 | UC | 852417001404 |
| 000000000000405241 | 405241 | Sent |   | EA | EA | 1 | EA | 1 | 3.59 |   |   | 3.59 | 852417001428 | UC | 852417001428 |
| 000000000000405521 | 405521 | Sent |   | EA | EA | 1 | EA | 1 | 4.19 |   |   | 4.19 | 852417001480 | UC | 852417001480 |
| 000000000000405632 | 405632 | Sent |   | EA | EA | 1 | EA | 1 | 4.79 |   |   | 4.79 | 852417001503 | UC | 852417001503 |
| 000000000000405737 | 405737 | Sent |   | EA | EA | 1 | EA | 1 | 15.99 |   |   | 15.99 | 062519000414 | UC | 062519000414 |
| CSS-20418 | CSS-20418 | Sent |   | EA | EA | 1 | EA | 1 | 17.49 |   |   | 17.49 | 062519000421 | UC | 062519000421 |
| CSS-20455 | CSS-20455 | Sent |   | EA | EA | 1 | EA | 1 | 17.49 |   |   | 17.49 | 062519000476 | UC | 062519000476 |
| 000000000000406379 | 406379 | Sent |   | EA | EA | 1 | EA | 1 | 22.99 |   |   | 22.99 | 062519000537 | UC | 062519000537 |
| CSS-20492 | CSS-20492 | Sent |   | EA | EA | 1 | EA | 1 | 24.99 |   |   | 24.99 | 062519000582 | UC | 062519000582 |
| 000000000000406792 | 406792 | Sent |   | EA | EA | 1 | EA | 1 | 10.99 |   |   | 10.99 | 62519000612 | UC | 062519000612 |
| 000000000000407228 | 407228 | Sent |   | EA | EA | 1 | EA | 1 | 8.49 |   |   | 8.49 | 062519000674 | UC | 062519000674 |
| 000000000000407615 | 407615 | Sent |   | EA | EA | 1 | EA | 1 | 11.29 |   |   | 11.29 | 062519000681 | UC | 062519000681 |
| 000000000000408057 | 408057 | Sent |   | EA | EA | 1 | EA | 1 | 14.79 | 12.59 | running | 14.79 | 062519000704 | UC | 062519000704 |
| 000000000000408112 | 408112 | Sent |   | EA | EA | 1 | EA | 1 | 16.99 |   |   | 16.99 | 062519000773 | UC | 062519000773 |
| 000000000000408355 | 408355 | Sent |   | EA | EA | 1 | EA | 1 | 24.49 |   |   | 24.49 | 62519000810 | UC | 062519000810 |
| 000000000000408762 | 408762 | Left out |   | EA | EA | 1 | EA | 1 | 31.99 |   |   | 31.99 | 062519000827 | UC | 062519000827 |
| 000000000000408823 | 408823 | Sent |   | EA | EA | 1 | EA | 1 | 36.49 |   |   | 36.49 | 062519000841 | UC | 062519000841 |
| 000000000000409057 | 409057 | Sent |   | EA | EA | 1 | EA | 1 | 7.29 |   |   | 7.29 | 62519000919 | UC | 062519000919 |
| 000000000000409126 | 409126 | Sent |   | EA | EA | 1 | EA | 1 | 8.49 |   |   | 8.49 | 062519000933 | UC | 062519000933 |
| 000000000000409404 | 409404 | Sent |   | EA | EA | 1 | EA | 1 | 8.49 |   |   | 8.49 | 062519000940 | UC | 062519000940 |
| CSS-20529 | CSS-20529 | Sent |   | EA | CS | 12 | CS | 1 | 79.99 |   |   | 79.99 | 10062519001005 | IC | 10062519001005 |
| CSS-20566 | CSS-20566 | Sent |   | EA | CS | 12 | CS | 1 | 92.99 |   |   | 92.99 | 10062519001081 | IC | 10062519001081 |
| 000000000000410543 | 410543 | Sent |   | EA | EA | 1 | EA | 1 | 11.49 |   |   | 11.49 | 839551000340 | UC | 839551000340 |
| 000000000000410676 | 410676 | Sent |   | EA | EA | 1 | EA | 1 | 12.99 |   |   | 12.99 | 839551000364 | UC | 839551000364 |
| 000000000000410976 | 410976 | Sent |   | EA | EA | 1 | EA | 1 | 17.49 |   |   | 17.49 | 839551000456 | UC | 839551000456 |
| 000000000000411189 | 411189 | Sent |   | EA | EA | 1 | EA | 1 | 23.99 |   |   | 23.99 | 839551000548 | UC | 839551000548 |
| 000000000000411589 | 411589 | Sent |   | EA | EA | 1 | EA | 1 | 18.99 |   |   | 18.99 | 839551000555 | UC | 839551000555 |
| 000000000000411602 | 411602 | Sent |   | EA | EA | 1 | EA | 1 | 24.99 | 20.99 | running | 24.99 | 839551000586 | UC | 839551000586 |
| 000000000000411635 | 411635 | Sent |   | EA | EA | 1 | EA | 1 | 33.49 |   |   | 33.49 | 839551000678 | UC | 839551000678 |
| 000000000000411965 | 411965 | Left out | 40 | EA | EA | 1 | EA | 1 | 44.99 |   |   | 44.99 | 839551000715 | UC | 839551000715 |
| 000000000000412353 | 412353 | Sent |   | EA | EA | 1 | EA | 1 | 38.99 |   |   | 38.99 | 839551000777 | UC | 839551000777 |
| 000000000000412749 | 412749 | Sent |   | EA | EA | 1 | EA | 1 | 52.99 | 46.99 | running | 52.99 | 839551000784 | UC | 839551000784 |
| 000000000000412816 | 412816 | Sent |   | EA | EA | 1 | EA | 1 | 89.99 |   |   | 89.99 | 839551000876 | UC | 839551000876 |
| 000000000000413081 | 413081 | Sent | 30 | EA | EA | 1 | EA | 1 | 124.99 |   |   | 124.99 | 839551000890 | UC | 839551000890 |
| 000000000000413440 | 413440 | Sent |   | EA | EA | 1 | EA | 1 | 109.99 |   |   | 109.99 | 839551000937 | UC | 839551000937 |
| 000000000000413475 | 413475 | Sent |   | EA | EA | 1 | EA | 1 | 179.99 |   |   | 179.99 | 839551001019 | UC | 839551001019 |
| 000000000000413903 | 413903 | Sent |   | EA | EA | 1 | EA | 1 | 14.99 |   |   | 14.99 | 839551001095 | UC | 839551001095 |
| 000000000000413985 | 413985 | Sent |   | EA | EA | 1 | EA | 1 | 8.29 | 7.29 | running | 8.29 | 839551001118 | UC | 839551001118 |
| 000000000000414263 | 414263 | Sent |   | EA | EA | 1 | EA | 1 | 6.79 |   |   | 6.79 | 839551001194 | UC | 839551001194 |
| 000000000000414278 | 414278 | Sent |   | EA | EA | 1 | EA | 1 | 5.99 |   |   | 5.99 | 839551001262 | UC | 839551001262 |
| 000000000000414465 | 414465 | Sent |   | EA | CS | 12 | CS | 1 | 159.99 |   |   | 159.99 | 10839551001337 | IC | 10839551001337 |
| 000000000000414766 | 414766 | Sent |   | EA | CS | 12 | CS | 1 | 87.99 |   |   | 87.99 |   |   |   |
| 000000000000414804 | 414804 | Sent |   | EA | CS | 36 | CS | 1 | 74.99 |   |   | 74.99 |   |   |   |
| 000000000000414885 | 414885 | Sent |   | EA | CS | 24 | CS | 1 | 83.99 |   |   | 83.99 | 10866274000248 | IC | 10866274000248 |
| 000000000000415250 | 415250 | Sent |   | EA | CS | 12 | CS | 1 | 61.99 | 54.99 | upcoming | 61.99 | 10866274000323 | IC | 10866274000323 |

… (108 more rows and more columns in the original file)

**Sheet: Lookups**

| Plant (WERKS) | Plant name | Type | store\_code (GBP\_STORE\_CODE) | Used for | Why | MATKL | custom\_label\_0 |
|---|---|---|---|---|---|---|---|
| 1101 | LAS VEGAS SPRING MOUNTAIN RD | ST | TSRS-1101 | Local inventory |   | 0110 | Cutlery |
| 1102 | LAS VEGAS W SAHARA AVE | ST | TSRS-1102 | Local inventory |   | 0120 | Kitchen Utensils |
| 1103 | LAS VEGAS E TROPICANA AVE | ST | TSRS-1103 | Local inventory |   | 0130 | Food Prep &amp; Storage |
| 1105 | LAS VEGAS S EASTERN AVE | ST | TSRS-1105 | Local inventory |   | 0140 | Bussing |
| 1108 | LAS VEGAS N RANCHO DR | ST | TSRS-1108 | Local inventory |   | 0210 | Cookware |
| 1109 | LAS VEGAS W CRAIG RD | ST | TSRS-1109 | Local inventory |   | 0220 | Bakeware |
| 1110 | LAS VEGAS FREMONT ST | ST | TSRS-1110 | Local inventory |   | 0310 | Dinnerware |
| 1111 | LAS VEGAS E CHARLESTON BLVD | ST | TSRS-1111 | Local inventory |   | 0320 | Glassware |
| 1112 | NORTH LAS VEGAS | ST | TSRS-1112 | Local inventory |   | 0330 | Flatware |
| 1115 | HENDERSON N STEPHANIE ST | ST | TSRS-1115 | Local inventory |   | 0410 | Cups &amp; Lids |
| 1116 | HENDERSON ST ROSE PKWY | ST | TSRS-1116 | Local inventory |   | 0420 | Take-Out Containers |
| 1117 | PAHRUMP | ST | TSRS-1117 | Local inventory |   | 0430 | Gloves |
| 1118 | RENO S VIRGINIA ST | ST | TSRS-1118 | Local inventory |   | 0440 | Napkins |
| 1119 | RENO E PLUMB LN | ST | TSRS-1119 | Local inventory |   | 0510 | Cleaning Chemicals |
| 1120 | SPARKS | ST | TSRS-1120 | Local inventory |   | 0610 | Shelving |
| 1121 | CARSON CITY | ST | TSRS-1121 | Local inventory |   | 0620 | Tables, Carts &amp; Racks |
| 1122 | ELKO | ST | TSRS-1122 | Local inventory |   | 0710 | Refrigeration |
| 1124 | MESQUITE | ST | TSRS-1124 | Local inventory |   | 0720 | Ice Machines |
| 1126 | LAUGHLIN | ST | TSRS-1126 | Not used | Closed 2026-03-28 | 0810 | Cooking Equipment |
| 1127 | PHOENIX W BUCKEYE RD | ST | TSRS-1127 | Local inventory |   | 0820 | Holding &amp; Warming |
| 1128 | PHOENIX N 43RD AVE | ST | TSRS-1128 | Local inventory |   | 0910 | Tabletop Service |
| 1131 | PHOENIX E WASHINGTON ST | ST | TSRS-1131 | Local inventory |   | 0920 | Seating &amp; Tables |
| 1132 | PHOENIX E BELL RD | ST | TSRS-1132 | Local inventory |   |   |   |
| 1133 | PHOENIX W CAMELBACK RD | ST | TSRS-1133 | Local inventory |   |   |   |
| 1134 | TEMPE | ST | TSRS-1134 | Local inventory |   |   |   |
| 1135 | MESA S COUNTRY CLUB DR | ST | TSRS-1135 | Local inventory |   |   |   |
| 1136 | MESA E MAIN ST | ST | TSRS-1136 | Local inventory |   |   |   |
| 1137 | CHANDLER | ST | TSRS-1137 | Local inventory |   |   |   |
| 1138 | GLENDALE | ST | CSS-003 | Local inventory |   |   |   |
| 1139 | PEORIA | ST | TSRS-1139 | Local inventory |   |   |   |
| 1140 | SCOTTSDALE | ST | TSRS-1140 | Local inventory |   |   |   |
| 1142 | TUCSON N ORACLE RD | ST | TSRS-1142 | Local inventory |   |   |   |
| 1143 | TUCSON W GRANT RD | ST | TSRS-1143 | Local inventory |   |   |   |
| 1144 | TUCSON E BROADWAY BLVD | ST | TSRS-1144 | Local inventory |   |   |   |
| 1145 | FLAGSTAFF | ST | CSS-005 | Local inventory |   |   |   |
| 1148 | YUMA | ST | CSS-006 | Local inventory |   |   |   |
| 1150 | PRESCOTT | ST | CSS-009 | Local inventory |   |   |   |
| 1151 | KINGMAN | ST | CSS-011 | Local inventory |   |   |   |
| 1153 | LAKE HAVASU CITY | ST | CSS-014 | Local inventory |   |   |   |
| 1156 | CASA GRANDE | ST | CSS-017 | Local inventory |   |   |   |
| 1159 | SIERRA VISTA | ST | CSS-018 | Local inventory |   |   |   |
| 1161 | LOS ANGELES E 7TH ST | ST | TSRS-1161 | Local inventory |   |   |   |
| 1162 | LOS ANGELES S ALAMEDA ST | ST | TSRS-1162 | Local inventory |   |   |   |
| 1165 | LOS ANGELES E OLYMPIC BLVD | ST | TSRS-1165 | Local inventory |   |   |   |
| 1166 | VAN NUYS | ST | TSRS-1166 | Local inventory |   |   |   |
| 1167 | BURBANK | ST | TSRS-1167 | Not used | Closed 2025-11-15 |   |   |
| 1169 | EL MONTE | ST | TSRS-1169 | Local inventory |   |   |   |
| 1170 | LONG BEACH | ST | TSRS-1170 | Local inventory |   |   |   |
| 1171 | TORRANCE | ST | TSRS-1171 | Local inventory |   |   |   |
| 1173 | ANAHEIM | ST | TSRS-1173 | Local inventory |   |   |   |
| 1175 | SANTA ANA | ST | TSRS-1175 | Local inventory |   |   |   |
| 1177 | RIVERSIDE | ST | TSRS-1177 | Local inventory |   |   |   |
| 1178 | SAN BERNARDINO | ST | TSRS-1178 | Local inventory |   |   |   |
| 1179 | ONTARIO | ST | TSRS-1179 | Local inventory |   |   |   |
| 1181 | PALM DESERT | ST | TSRS-1181 | Local inventory |   |   |   |
| 1182 | INDIO | ST | TSRS-1182 | Local inventory |   |   |   |
| 1183 | VICTORVILLE | ST | TSRS-1183 | Local inventory |   |   |   |
| 1186 | SAN DIEGO MORENA BLVD | ST | TSRS-1186 | Local inventory |   |   |   |
| 1187 | SAN DIEGO PACIFIC HWY | ST | TSRS-1187 | Local inventory |   |   |   |

… (93 more rows in the original file)

## Search\_SAP\_Interface\_Specification.docx

[Open the file](output/Search_SAP_Interface_Specification.docx) · Word document, 308 KB

For the Architecture Review Board, Friday 20 November 2026. Sponsor: Carolyn Reid, Digital Marketing. Issued 18 November 2026. Field map: Search_SAP_Field_Map.xlsx.

Four data flows replace the Merchant Center file that Angela Medina uploads by hand each Monday, and the SAP PI price feed that stops on 31 January 2027. **All four use production interfaces already in the register, run through Boomi, and need no new ABAP.** Price goes live first, on 12 January. The last flow goes live on 16 February, ten days before the 26 February deadline.

| **Flow**                  | **Method**                                                                                                                               | **Register no.**                         | **Live**                           |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|------------------------------------|
| 1 Price and promo         | Boomi reads the web price list every 15 minutes, holds next-day prices and releases them at 00:00, to the page first and then to Google. | INT-033                                  | Page Tue 12 Jan; Google Tue 19 Jan |
| 2 Item data               | Boomi reads changed items each night, writes GTIN and MPN to the page, and sends the full product set to Google.                         | INT-014                                  | Tue 19 Jan                         |
| 3 Stock, store and online | Boomi subscribes to stock events and sends what changed. A daily snapshot resets every balance.                                          | INT-042, with INT-043 as the daily reset | Tue 9 Feb                          |
| 4 Closed quotes           | Boomi joins each first invoice to the click ID on the web quote and leaves a CSV for Google Ads.                                         | INT-052                                  | Tue 16 Feb                         |

##### What the Board is asked to decide

1.  **Approve the four methods**, one per flow, as specified on pages 3 to 6.

2.  **Grant one exception to section 6.3, for INT-052 as read by flow 4.** The file holds one day of invoiced orders, so its row count moves by more than 10 percent from day to day and is likely to be zero on a weekend. The hold rule would stop good files. In its place: the record count must match the rows, and a business day with no rows raises an alert.

3.  **Accept late stock overnight.** SAP holds INT-042 events from 23:30 to 02:30. A posting in that window cannot meet the 15-minute page target or the 60-minute Google target. In the worst case a 23:30 posting shows on the page by 02:57. No permitted path is faster (section 4.2).

##### Does the design meet the freshness targets?

| **Data**                    | **Target**               | **Design, peak day** | **How it adds up**                                                            |
|-----------------------------|--------------------------|----------------------|-------------------------------------------------------------------------------|
| Price at 00:00, page        | 01:00                    | 00:20                | 14,500 at 1,000/min = 14.5 min + 5 min page cache                             |
| Price at 00:00, Google      | 01:00, never before page | 00:30                | 00:19:30 + 14,500 at 1,500/min = 9.7 min                                      |
| Same-day correction         | 60 min                   | 21 min               | 15 min poll + 4 s read + under 10 s write + 5 min cache; Google seconds later |
| Item data, page / Google    | 06:00                    | 02:53 / 04:56        | 02:40 + 48 s + 12.1 min / 04:15 + 40.5 min                                    |
| Stock, page                 | 15 min                   | 7 min                | 40 s median event + 1 min batch + 8 s write + 5 min cache                     |
| Stock, Google               | 60 min                   | 7 min                | 40 s + 5 min batch + under 1 min write                                        |
| Stock posted 23:30 to 02:30 | 15 / 60 min              | **Missed**           | Released at 02:30; see decision 3                                             |
| Closed quotes               | 10:00 next day           | 08:00                | INT-052 at 05:30, file by 06:30, import at 08:00                              |

Google times are when Google accepts the write. Assumed: Google shows it within the time left, at least 30 minutes for price and 50 for stock. Three failed tries add 21 minutes: peak midnight prices still reach the page by 00:41 and Google by 00:51, but a stock write that needs the third retry misses the 15-minute page target.

#### How the four flows fit together

(picture)

Every file, in or out, passes through sftp.tulespringssupply.com. Google collects its files from its own folder with its own key.

##### Rules every flow follows

- **One item record.** Boomi keeps one record per SKU in its database: sales unit, units per case, price, stock, and the last value sent to each target. Price and stock both need the units per case, so the INT-014 read goes live with flow 1.

- **One writer per field.** Flow 2 sends the whole product to Google once a night from the item record. Flows 1 and 3 send only their own attributes during the day, as a partial product update.

- **Newest wins (6.2).** Each value carries its SAP time: CHANGED_ON, POSTED_AT or LastChangeDateTime. Boomi drops any value older than the last one sent, also on a retry. All writes set a value and never add to one, so a repeat does no harm.

- **Retry and alert (6.1).** Three retries at 1, 5 and 15 minutes, then the dead-letter queue and an alert to the interface owner.

- **Quiet window (4.2).** No SAP call or extract from 23:30 to 02:30. The midnight price release runs from Boomi alone.

- **Security (5).** OAuth 2.0 for SAP, Adobe and Google. Flows 1 and 2 each get their own read-only SAP service user. Files use SSH keys.

- **Owners.** Stephen Padilla owns all four interfaces and gets the alerts. Priya Banks owns the Adobe side, Angela Medina the Google accounts, Tammy Dubois the price content. Proposed here for the Board to confirm.

##### The day, Pacific time

| **Time** | **What runs**                                | **Time**       | **What runs**                                     |
|----------|----------------------------------------------|----------------|---------------------------------------------------|
| 00:00    | 1: release base prices to Adobe, then Google | 05:30          | 4: INT-052 written; 05:45 web quotes read         |
| 02:30    | 3: SAP releases held stock events            | 06:00          | 3: build store file; 4: build quote file by 06:30 |
| 02:40    | 2: INT-014 changes, GTIN and MPN to Adobe    | 06:30          | 3: Merchant Center collects the store file        |
| 03:15    | INT-022 to Adobe, as today                   | 07:00 to 18:15 | 1: INT-033 every 15 minutes                       |
| 04:00    | 2: Adobe catalog export (assumed time)       | 08:00          | 4: Google Ads imports the quote file              |
| 04:15    | 2: full product set to Google                | 18:30          | 1: full price list read, new promos sent          |
| 04:55    | 3: INT-043 on the share, balances reset      | 19:00          | 2: full item read, for the daily check            |

#### Flow 1. Price and promo: INT-033

INT-033 is the only production interface that returns the winning regular and promo price together with future start dates. That lets Boomi collect tomorrow’s prices in the evening and release them at midnight, when SAP takes no calls.

[TABLE]

**What today’s path misses.** On 10 November, 8 of the 164 sample items with a page showed a different price from SAP: six regular prices, all lower on the page, and two promos that had been running in SAP since 1 November and were not on the page at all. They are listed on the Working tab of the field map. The full load on 12 January corrects them.

#### Flow 2. Item data: INT-014

INT-014 is the only production interface that carries the GTIN of each unit, the manufacturer part number and the sales status. Titles, descriptions, images, brand and categories belong to the content team in Adobe, so they come from Adobe and nothing from SAP overwrites them.

[TABLE]

#### Flow 3. Stock by store and online: INT-042, reset daily from INT-043

INT-042 is the only interface that meets 15 minutes: one event per posting, for every plant, carrying the new balance. INT-043 is part of the same method. It gives the full refresh Merchant Center needs once a day and repairs any lost event.

[TABLE]

**For Angela to note.** Local inventory needs a product to attach to. A phase-out item with no stock left in the web DCs leaves the product data, so any stock of it still in stores will not show on Google.

#### Flow 4. Closed equipment quotes to Google Ads: INT-052

INT-052 is the only production interface that links a quotation to its order and first invoice. It also carries the web quote number, which leads to the click ID stored in Adobe.

[TABLE]

**What Google Ads will see.** In October, 312 web quotes were first invoiced. 203 had a GCLID, and 187 of those were invoiced within 90 days of the click. At that rate 40 percent of closed web quotes will not be reported: 109 with no GCLID and 16 too late. Bidding and reports should be read with that in mind.

#### Load arithmetic

Volumes are October 2026, from the register. Page sizes and seconds per page are from the register, Adobe rates from the 4 November load test, and Google quotas from the account on 2 November. “Average” and “peak” are per day unless marked. The peaks are assumed to fall on the same day.

| **Step**                                     | **Average day**                               | **Peak day**                                                    | **Limit**                   | **Peak use**   |
|----------------------------------------------|-----------------------------------------------|-----------------------------------------------------------------|-----------------------------|----------------|
| **SAP, one call at a time**                  |                                               |                                                                 |                             |                |
| INT-033 day reads, 46 polls (07:00 to 18:15) | 46 calls x 4 s = 3.1 min                      | 45 + 14,630 / 1,000 = 60 calls x 4 s = 4.0 min                  | 60 calls/min                | 15/min, 25%    |
| INT-033 full read, 18:30                     | (48,612 + 1,850) / 1,000 = 51 calls = 3.4 min | (48,612 + 14,500) / 1,000 = 64 calls = 4.3 min                  | 60 calls/min; done by 23:30 | 15/min, 25%    |
| INT-014 changes, 02:40                       | 410 / 500 = 1 call = 8 s                      | 2,900 / 500 = 6 calls x 8 s = 48 s                              | 60 calls/min                | 7.5/min, 13%   |
| INT-014 full read, 19:00                     | 48,612 / 500 = 98 calls x 8 s = 13.1 min      | Same                                                            | 60 calls/min; done by 23:30 | 7.5/min, 13%   |
| All OData calls                              | 196 calls, 19.7 min                           | 228 calls, 22.1 min                                             | Outside 23:30 to 02:30      | None inside    |
| **Adobe Commerce**                           |                                               |                                                                 |                             |                |
| Base price, 00:00                            | 1,850 / 1,000 = 1.9 min                       | 14,500 / 1,000 = 14.5 min                                       | 1,000/min                   | 14.5 of 60 min |
| GTIN and MPN                                 | 410 / 240 = 1.7 min                           | 2,900 / 240 = 12.1 min                                          | 240/min                     | Done 02:53     |
| Stock events                                 | 612,000 / 1,440 = 425/min                     | Busiest hour 88,000 / 60 = 1,467/min                            | 12,000/min                  | 12%            |
| Stock released at 02:30                      | 3 h x 25,500 = 76,500 = 6.4 min               | 3 h x 88,000 = 264,000 = 22 min                                 | 12,000/min                  | 22 min         |
| **Google**                                   |                                               |                                                                 |                             |                |
| Price after 00:00                            | 1,850 / 1,500 = 1.2 min                       | 14,500 / 1,500 = 9.7 min                                        | 1,500/min                   | 9.7 min        |
| Full product set, 04:15                      | 48,612 / 1,200 = 40.5 min                     | Same                                                            | 1,500/min                   | 80%            |
| All product writes                           | 48,612 + 1,850 + 40 + 1,150 = 51,652          | 48,612 + 14,500 + 130 + 3,400 = **66,642**                      | 100,000/day                 | **67%**        |
| Local inventory writes                       | 38,400                                        | 61,300; busiest hour 61,300 x 88,000 / 905,000 = 5,961 = 99/min | 250,000/day, 3,000/min      | 25%, 3%        |
| Store file                                   | 1,513,843 rows x about 45 bytes = 70 MB       | Same                                                            | 1 fetch a day, 4 GB         | 2%             |
| Closed quotes file                           | 187 / 31 = 6 new rows                         | Not in register                                                 | 1 import a day              | Negligible     |

**One-off loads.** Base price 48,612 / 1,000 = 49 minutes. GTIN and MPN 48,612 / 240 = 3 hours 23 minutes. Stock: 138 open stores, 1,549,373 rows, plus three web DCs x 48,612 = 1,695,209 rows / 12,000 = 2 hours 21 minutes.

**Assumed.** The full reads are limited to the 48,612 web-active items. If price list WB holds more items, because stores use it too, each extra 10,000 adds 40 seconds to the 18:30 read, which has five hours. The busiest hour for store changes is taken as the same share of the day as for stock events.

**Boomi database.** It must hold about 1.7 million plant and item balances with the last value sent. Priya’s note calls the database small. Its size and speed must be proven in test before flow 3 is built on it (open point 4).

#### Build order and dates

The holiday freeze runs from 16 November to 4 January, with development and test open. Build and test therefore run inside the freeze, and production work starts on 5 January.

| **Date**                 | **Step**                                                                                                                                                                                                                                                                  | **Who**                |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Fri 20 Nov               | Board decides.                                                                                                                                                                                                                                                            | Carolyn                |
| Mon 23 Nov to Fri 18 Dec | Build and test flow 1 with the INT-014 read. Pass: with the run date set to 10 November, the 167 sample items give the same 152 rows and the same 15 left out as the field map; 14,500 prices reach page and Google inside 60 minutes; a promo turns on and off at 00:00. | Stephen, Priya, Tammy  |
| Mon 30 Nov to Fri 15 Jan | Build and test flow 2, then flows 3 and 4. Flow 3 pass: 88,000 events in an hour, and the Boomi database at 1.7 million rows.                                                                                                                                             | Stephen, Priya, Angela |
| Wed 6 Jan                | Flow 1 and the INT-014 read into production, reading only. Compare its prices with INT-009 until Mon 11 Jan. (Tue 5 Jan is the monthly cost update, so no release that day.)                                                                                              | Stephen, Tammy         |
| **Tue 12 Jan**           | **Flow 1 live on the page.** Stop the INT-009 schedule after its last run, then load all 48,612 base prices. Two writers must not run side by side. INT-009 stays ready to restart.                                                                                       | Stephen, Priya         |
| Sat 16 Jan               | Load GTIN and MPN for all items, 3 hours 23 minutes.                                                                                                                                                                                                                      | Stephen, Priya         |
| Mon 18 Jan               | Last hand upload. Boomi starts to collect INT-052 files, so the first quote file covers four weeks, and loads web quotes from the 90 days before, one call per day.                                                                                                       | Angela, Stephen        |
| **Tue 19 Jan**           | **Flow 2 live, and flow 1 live to Google.** “Web primary” is removed once all products show from the API source.                                                                                                                                                          | Stephen, Angela        |
| Tue 26 Jan               | Latest safe date for flow 1 if 12 January slips.                                                                                                                                                                                                                          | Carolyn, Stephen       |
| Fri 29 Jan               | Confirm INT-009 is no longer needed. PI goes off on Sun 31 Jan, and the way back goes with it.                                                                                                                                                                            | Stephen                |
| Tue 2 Feb                | First monthly cost update on the new path. Team on watch from 00:00 to 01:00.                                                                                                                                                                                             | Stephen, Tammy         |
| Sun 7 Feb                | Load all stock from that morning’s INT-043, 2 hours 21 minutes.                                                                                                                                                                                                           | Stephen, Priya         |
| **Tue 9 Feb**            | **Flow 3 live.** Stop whatever feeds stock to Adobe today (open point 2).                                                                                                                                                                                                 | Stephen, Priya         |
| Sun 14 Feb               | Run the 167-item test again after ERP release 2027.1 on 13 February. Nothing of ours is in that release.                                                                                                                                                                  | Stephen                |
| **Tue 16 Feb**           | **Flow 4 live.**                                                                                                                                                                                                                                                          | Stephen, Angela        |
| Wed 17 to Fri 26 Feb     | Reserve. All four flows confirmed live by Fri 26 Feb.                                                                                                                                                                                                                     | Carolyn                |

##### Open points

| **\#** | **Assumed in this specification**                                                                                                                            | **To confirm**  | **By** |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|--------|
| 1      | The Adobe catalog export can run nightly at 04:00 to the SFTP host. No product read endpoint was listed or load tested.                                      | Priya           | 4 Dec  |
| 2      | Something feeds stock to Adobe today, but the register shows no such interface. It must be named and stopped on 9 February.                                  | Priya           | 4 Dec  |
| 3      | The page prints BackOrder for VMSTA 20 with no stock, and web stock uses sources 9010, 9020 and 9030 only.                                                   | Priya           | 4 Dec  |
| 4      | The Boomi database can hold 1.7 million balances.                                                                                                            | Priya, Stephen  | 18 Dec |
| 5      | INT-014 returns planned delivery time per plant; where the web DCs differ, the longest is used. Sales status and sales unit are read for the web sales area. | Stephen         | 4 Dec  |
| 6      | The Merchant API accepts our Google Cloud project, and partial updates work on the new source. Test with the sample items first.                             | Angela, Stephen | 4 Dec  |
