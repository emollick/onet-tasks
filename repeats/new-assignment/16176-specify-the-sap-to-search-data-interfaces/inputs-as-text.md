# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Banks\_Adobe\_Commerce\_side\_2026-11-11.eml

[Open the file](inputs/Banks_Adobe_Commerce_side_2026-11-11.eml) · email, 3 KB

```
From: Priya Banks <priya.banks@tulespringssupply.com>
To: Search Strategy <search-strategy@tulespringssupply.com>
Cc: Stephen Padilla <stephen.padilla@tulespringssupply.com>, Angela Medina <angela.medina@tulespringssupply.com>
Date: Wed, 11 Nov 2026 15:42:18 -0800
Subject: Adobe Commerce side of the SAP interface

Here is the web side, ahead of tomorrow's meeting. Catalog export for Stephen's 167 sample items is on the share (adobe_commerce_catalog_export_2026-11-10.csv). Three of the 167 have no page yet, so it has 164 rows.

ENDPOINTS BOOMI CAN USE TODAY
We load tested these on 4 November in staging, which is sized like production.

  Products       POST /rest/all/async/bulk/V1/products                  240 items/min
  Base price     POST /rest/all/async/bulk/V1/products/base-prices      1,000 items/min
  Promo price    POST /rest/all/async/bulk/V1/products/special-price    1,000 items/min
  Stock          POST /rest/all/async/bulk/V1/inventory/source-items    12,000 rows/min
  Web quotes     GET  /rest/V1/tsrs/webquotes?updated_from=             whole day in one call

HOW THEY BEHAVE
- A base price goes live as soon as it lands. Scheduled updates for base price are not set up here, so whatever sends it has to send it at the right time.
- A promo price carries its own from and to dates and switches itself on and off.
- After a price or stock write, the page can stay cached for up to 5 minutes. The bulk job status shows when the write itself is done.
- One inventory source per plant. The source_code is the SAP plant number.
- Product pages print JSON-LD on the server from the same price and stock index as the page. The template already has gtin and mpn slots. Both attributes exist and are empty for every item, because the nightly SAP file does not carry them.
- Name, description, brand, images, categories and Google category are written by the content team in Adobe. Nothing from SAP should overwrite them.

QUOTE FORM
Each web quote stores quote_no (WQ-nnnnnnn), submitted_at, gclid, gbraid, wbraid and click_at. The webquotes endpoint returns all of them. Equipment Sales keys quote_no into the customer reference when they open the SAP quotation.

BOOMI
It already has live connections to SAP Gateway, Event Mesh, Adobe Commerce and the SFTP host. Its HTTP connector can call the Merchant API. It also has a small database we can use to hold queued records and last-sent values. No new licenses are needed for any of this.

Priya Banks
Web Platform Manager
Tule Springs Restaurant Supply, Las Vegas
```

## ERP\_interface\_register\_2026-11.xlsx

[Open the file](inputs/ERP_interface_register_2026-11.xlsx) · Excel workbook, 11 KB

**Sheet: Register**

| INT ID | Name | Business object | Protocol / object | Direction | Trigger | Delta | Page size (records) | Status | Consumers today | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| INT-009 | Item and price to web (legacy) | Item, price | SOAP via SAP PI | SAP &gt; Adobe | Every 4 h | No | - | Production. PI retires 2027-01-31 | Adobe Commerce (price only since 2023) | Price on the site today comes from here. No new consumers. |
| INT-011 | Web orders inbound | Sales order | IDoc ORDERS05 via Boomi | Adobe &gt; SAP | Per order | n/a | - | Production | Order desk |   |
| INT-012 | Order and shipment status | Delivery | OData via Boomi | SAP &gt; Adobe | Every 30 min | Yes | 500 | Production | Adobe account pages |   |
| INT-014 | Product master read | Item | OData V2, API\_PRODUCT\_SRV | SAP &gt; Boomi | On call | Yes, LastChangeDateTime | 500 | Production | Vendor portal | Covers units of measure, GTINs per unit, sales status. About 8 s per page with expands. A change to a GTIN or a status moves LastChangeDateTime. |
| INT-021 | Item change IDoc | Item | IDoc ZMATWM (reduced MATMAS05), change pointers | SAP &gt; WMS | Every 15 min | Yes | - | Production | Warehouse system | Reduced type: dimensions, weight and storage data only. No GTIN, part number or sales status. More segments means ABAP. |
| INT-022 | Nightly item file to web | Item | Fixed-width file, SFTP | SAP &gt; Adobe | 03:15 daily, full | No | - | Production | Adobe Commerce | MATNR, MAKTX, MEINS, BRGEW, GEWEI, VMSTA, MATKL. Nothing else. A new column means ABAP. |
| INT-025 | Bill of material for kits | BOM | File, SFTP | SAP &gt; PIM share | Weekly | No | - | Production | Category managers |   |
| INT-031 | Pricing condition records | Price | OData V2, API\_SLSPRICINGCONDITIONRECORD\_SRV | SAP &gt; Boomi | On call | Yes | 500 | Production | Contract pricing tool | Raw records by access sequence. Caller has to work out which record wins. Net price is not returned. |
| INT-033 | Web price list service | Price | OData V2, ZSD\_NETPRICE\_SRV | SAP &gt; Boomi | On call | Yes, ChangedOn | 1,000 | Production | Shelf label system | Price list WB, winning regular and promo price per item. Returns future-dated records with their start date. About 4 s per page. |
| INT-034 | Price change IDoc | Price | IDoc COND\_A04 | SAP &gt; Boomi | Event | Yes | - | Development only. No transport date | None | Never tested at volume. |
| INT-041 | Material stock read | Stock | OData V2, API\_MATERIAL\_STOCK\_SRV | SAP &gt; Boomi | On call | No | 1 material per call | Production | Call center screen | One material, all plants, per call. Made for a person looking up an item. |
| INT-042 | Stock change events | Stock | Event, SAP Event Mesh topic tsrs/stock/changed | SAP &gt; Boomi | Event | Yes | - | Production | Store pickup app | Every plant. One event per material and plant per posting, carrying the new balance. Median 40 s from posting. Held 23:30-02:30, then released. A second Boomi subscriber is configuration only. |
| INT-043 | Full stock snapshot | Stock | CSV.gz, SFTP | SAP &gt; SFTP share | 04:40 daily, full | No | - | Production | Replenishment planning | Every plant, about 1.8 million rows, 64 MB zipped. On the share by 04:55. |
| INT-051 | Sales quotation read | Quote | OData V2, API\_SALES\_QUOTATION\_SRV | SAP &gt; Boomi | On call | Yes | 200 | Production | Equipment sales desk | Header, items and status. Has the web quote number. No order or invoice data. |
| INT-052 | Quote to invoice extract | Quote, order, invoice | CSV, SFTP | SAP &gt; SFTP share | 05:30 daily, prior day | Yes, prior day only | - | Production | Sales commission reporting | One row per sales order, on the day of its first invoice, where the order came from a quotation. |
| INT-060 | HANA read access | Any | JDBC to HANA views | SAP &gt; BI | On call | n/a | - | Production, Finance BI only | Finance BI | See IT-STD-117 section 2. |
| INT-063 | Customer master to web | Customer | OData via Boomi | SAP &gt; Adobe | Every 30 min | Yes | 500 | Production | Adobe business accounts |   |
| INT-071 | Vendor ship notice | Inbound delivery | EDI 856 | Vendor &gt; SAP | Event | n/a | - | Production | DC receiving |   |
| INT-078 | Store hours and addresses | Plant | CSV, SFTP | SAP &gt; SFTP share | Weekly, Sunday | No | - | Production | Store locator | Same layout as the plant list. |
| INT-090 | Card settlement | Finance | File, SFTP | Processor &gt; SAP | Daily | n/a | - | Production | Treasury |   |

**Sheet: Volumes**

| Measure, October 2026 | Average or month total | Peak day | Remarks |
|---|---|---|---|
| Web-active items | 48612 |   | Items on price list WB with a web page |
| Item master changes per day | 410 | 2900 | Peak is a vendor load day |
| Prices changing at 00:00 per day | 1850 | 14500 | Peak is the monthly cost update, first Tuesday. Pricing releases next-day changes by 18:00 the evening before. |
| Same-day price corrections | 40 | 130 | Take effect on save, 07:00-18:00 |
| Stock change events per day, all plants | 612000 | 905000 | Peak is Friday. Busiest single hour 88,000. |
| Store and item pairs whose local availability value changes per day | 38400 | 61300 | in\_stock, limited\_availability, out\_of\_stock as Search defines them |
| Items whose online availability value changes per day | 1150 | 3400 | DC stock only |
| Web quotes raised in the month | 1140 |   | Equipment quote form |
| Web quotes first invoiced in the month | 312 |   |   |
| of those, with a Google click ID stored on the quote | 203 |   |   |
| of those, first invoiced within 90 days of the click | 187 |   |   |

**Sheet: Fields**

| INT ID | Entity / record | Field | SAP field or meaning |
|---|---|---|---|
| INT-014 | A\_Product | Product | MATNR |
| INT-014 | A\_Product | BaseUnit | MEINS |
| INT-014 | A\_Product | GrossWeight | BRGEW, one base unit |
| INT-014 | A\_Product | WeightUnit | GEWEI |
| INT-014 | A\_Product | ProductGroup | MATKL |
| INT-014 | A\_Product | ProductManufacturerNumber | MFRPN |
| INT-014 | A\_Product | LastChangeDateTime | LAEDA plus time |
| INT-014 | A\_ProductSalesDelivery | SalesMeasureUnit | VRKME |
| INT-014 | A\_ProductSalesDelivery | ProductSalesStatus | VMSTA |
| INT-014 | A\_ProductUnitsOfMeasure | AlternativeUnit | MEINH |
| INT-014 | A\_ProductUnitsOfMeasure | QuantityNumerator | UMREZ |
| INT-014 | A\_ProductUnitsOfMeasureEAN | ProductStandardID | EAN11, per unit |
| INT-014 | A\_ProductUnitsOfMeasureEAN | InternationalArticleNumberCat | EANTP |
| INT-014 | A\_ProductPlant | PlannedDeliveryDurationInDays | PLIFZ |
| INT-014 | A\_ProductDescription | ProductDescription | MAKTX |
| INT-033 | PriceListItem | MATNR | Material |
| INT-033 | PriceListItem | PLTYP | Price list |
| INT-033 | PriceListItem | KMEIN | Unit the price is for |
| INT-033 | PriceListItem | KPEIN | Number of KMEIN the price is for |
| INT-033 | PriceListItem | REG\_PRICE | Regular price, USD |
| INT-033 | PriceListItem | REG\_FROM | Regular price valid from, date |
| INT-033 | PriceListItem | PROMO\_PRICE | Promo price, USD |
| INT-033 | PriceListItem | PROMO\_FROM | Date |
| INT-033 | PriceListItem | PROMO\_TO | Date |
| INT-033 | PriceListItem | CHANGED\_ON | Timestamp, PT |
| INT-042 | payload | MATNR | Material |
| INT-042 | payload | WERKS | Plant |
| INT-042 | payload | MEINS | Base unit |
| INT-042 | payload | LABST | Unrestricted stock after the posting, base units |
| INT-042 | payload | EISBE | Reserve not for sale, base units |
| INT-042 | payload | POSTED\_AT | Timestamp, PT |
| INT-043 | file | MATNR | Material |
| INT-043 | file | WERKS | Plant |
| INT-043 | file | MEINS | Base unit |
| INT-043 | file | LABST | Unrestricted stock, base units |
| INT-043 | file | EISBE | Reserve not for sale, base units |
| INT-052 | file | VBELN\_QT | SAP quotation |
| INT-052 | file | BSTNK | Web quote number, WQ-nnnnnnn. Blank when the quote did not start on the web |
| INT-052 | file | VBELN\_SO | Sales order |
| INT-052 | file | VBELN\_BI | First invoice |
| INT-052 | file | FKDAT | First invoice date, yyyymmdd |
| INT-052 | file | ERZET | First invoice time, hhmmss PT |
| INT-052 | file | NETWR\_SO | Order net value, before tax and freight |
| INT-052 | file | WAERK | Currency |
| INT-052 | file | KUNNR | Customer number |
| INT-052 | file | NAME1 | Customer name |
| INT-052 | file | SMTP\_ADDR | Customer email |
| INT-052 | file | VKGRP | Sales group |

## IT-STD-117\_System\_Integration\_Standard\_v4.2.pdf

[Open the file](inputs/IT-STD-117_System_Integration_Standard_v4.2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tule Springs Restaurant Supply    IT-STD-117 v4.2    Internal
Page 1
System Integration Standard
IT-STD-117, version 4.2. Effective 1 September 2026. Owner: Stephen Padilla, ERP Integration. Approved by the
Architecture Review Board.
1. Scope
1.1  This standard covers every exchange of data between SAP S/4HANA (PRD client 100) and any other system,
inside or outside the company.
2. Permitted paths
2.1  All traffic to and from SAP runs through Boomi. No web application, vendor or ad platform calls SAP directly.
2.2  Direct database reads (INT-060) are for Finance BI only. No exceptions are open.
2.3  Files pass through the company SFTP host, sftp.tulespringssupply.com. Each outside party gets its own folder and
key.
2.4  Boomi is the only system that sends data to an outside API.
3. Choosing an interface
3.1  Use a production interface from the register if one carries the data in time.
3.2  If none does, extend one by configuration.
3.3  New or changed ABAP is the last resort. ABAP objects move to production only in the quarterly ERP releases.
4. Load on SAP
4.1  Each consumer has its own service user. A service user may make 60 OData calls per minute, one at a time.
4.2  From 23:30 to 02:30 PT, seven days a week, SAP runs planning and billing. No calls and no extracts in that
window. Boomi, Adobe Commerce and the SFTP host keep running.
4.3  Every design states calls, records and run time at average and peak day volume, against these limits and those of
the receiving system.
5. Security and personal data
5.1  OAuth 2.0 client credentials for APIs, SSH keys for SFTP. No shared accounts.
5.2  Customer names, email addresses, phone numbers and customer numbers do not leave the company, hashed or
not, without a signed Privacy review. An ad click ID, an order number and an order value may be sent.
5.3  Service users get read access only to the objects the interface needs.
6. Failure and checking
6.1  Retry three times, at 1, 5 and 15 minutes. Then move the record to the dead-letter queue and alert the interface
owner.
6.2  Re-sending a record must not create a duplicate or undo a newer value.
6.3  Every file carries a record count. A file that is more than 10 percent smaller than the last good one is held, and the
last good one stays in use.
6.4  Every interface is reconciled once a day, source against target. A difference over 0.5 percent of records opens an
incident.

--- page 2 of 2 ---
Tule Springs Restaurant Supply    IT-STD-117 v4.2    Internal
Page 2
7. Calendar
Date
Event
16 November 2026 to 4 January 2027
Holiday change freeze. No production changes on SAP, Boomi or Adobe
Commerce. Development and test stay open.
31 January 2027
SAP PI is switched off. Interfaces still on PI stop.
13 February 2027
ERP release 2027.1. ABAP content closed 30 October 2026.
17 April 2027
ERP release 2027.2. Next release open to new ABAP.
8. What the Architecture Review Board expects
One named method for each data flow, with the register number where one applies. For each flow: source, target, path,
trigger and times, peak load against limits, failure handling, owner, and the alternatives turned down with the reason. A
field map goes with it. Diagrams are welcome.
```

## SAP\_plant\_list\_2026-11-10.csv

[Open the file](inputs/SAP_plant_list_2026-11-10.csv) · CSV table, 14 KB

| WERKS | TYPE | NAME1 | STREET | CITY | STATE | ZIP | OPEN\_DATE | CLOSE\_DATE | WEB\_SHIP | GBP\_STORE\_CODE | GBP\_STATUS | RANGED\_WEB\_SKUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1101 | ST | LAS VEGAS SPRING MOUNTAIN RD | 8785 Spring Mountain Rd | Las Vegas | NV | 89102 | 2022-02-07 |   |   | TSRS-1101 | Verified | 10945 |
| 1102 | ST | LAS VEGAS W SAHARA AVE | 4181 W Sahara Ave | Las Vegas | NV | 89102 | 2015-01-18 |   |   | TSRS-1102 | Verified | 12601 |
| 1103 | ST | LAS VEGAS E TROPICANA AVE | 4140 E Tropicana Ave | Las Vegas | NV | 89119 | 2001-03-13 |   |   | TSRS-1103 | Verified | 12449 |
| 1105 | ST | LAS VEGAS S EASTERN AVE | 1771 S Eastern Ave | Las Vegas | NV | 89119 | 2018-07-21 |   |   | TSRS-1105 | Verified | 12248 |
| 1108 | ST | LAS VEGAS N RANCHO DR | 4680 N Rancho Dr | Las Vegas | NV | 89130 | 2005-05-07 |   |   | TSRS-1108 | Verified | 12184 |
| 1109 | ST | LAS VEGAS W CRAIG RD | 2715 W Craig Rd | Las Vegas | NV | 89130 | 2011-08-19 |   |   | TSRS-1109 | Verified | 11097 |
| 1110 | ST | LAS VEGAS FREMONT ST | 2267 Fremont St | Las Vegas | NV | 89104 | 2000-05-21 |   |   | TSRS-1110 | Verified | 9639 |
| 1111 | ST | LAS VEGAS E CHARLESTON BLVD | 3532 E Charleston Blvd | Las Vegas | NV | 89104 | 1994-05-27 |   |   | TSRS-1111 | Verified | 9755 |
| 1112 | ST | NORTH LAS VEGAS | 3359 W Craig Rd | North Las Vegas | NV | 89031 | 2001-08-08 |   |   | TSRS-1112 | Verified | 11977 |
| 1115 | ST | HENDERSON N STEPHANIE ST | 3456 N Stephanie St | Henderson | NV | 89014 | 2022-03-25 |   |   | TSRS-1115 | Verified | 9990 |
| 1116 | ST | HENDERSON ST ROSE PKWY | 4996 St Rose Pkwy | Henderson | NV | 89052 | 2002-12-29 |   |   | TSRS-1116 | Verified | 14520 |
| 1117 | ST | PAHRUMP | 6898 S Hwy 160 | Pahrump | NV | 89048 | 2010-05-13 |   |   | TSRS-1117 | Verified | 10249 |
| 1118 | ST | RENO S VIRGINIA ST | 9704 S Virginia St | Reno | NV | 89502 | 2000-09-12 |   |   | TSRS-1118 | Verified | 10867 |
| 1119 | ST | RENO E PLUMB LN | 5637 E Plumb Ln | Reno | NV | 89502 | 2020-11-23 |   |   | TSRS-1119 | Verified | 12520 |
| 1120 | ST | SPARKS | 5274 Prater Way | Sparks | NV | 89431 | 2008-01-25 |   |   | TSRS-1120 | Verified | 10106 |
| 1121 | ST | CARSON CITY | 7843 S Carson St | Carson City | NV | 89701 | 2015-10-01 |   |   | TSRS-1121 | Verified | 12146 |
| 1122 | ST | ELKO | 5960 Mountain City Hwy | Elko | NV | 89801 | 1996-09-19 |   |   | TSRS-1122 | Verified | 10843 |
| 1124 | ST | MESQUITE | 9096 W Pioneer Blvd | Mesquite | NV | 89027 | 1994-12-22 |   |   | TSRS-1124 | Verified | 15017 |
| 1126 | ST | LAUGHLIN | 7520 S Casino Dr | Laughlin | NV | 89029 | 2010-08-03 | 2026-03-28 |   | TSRS-1126 | Permanently closed | 0 |
| 1127 | ST | PHOENIX W BUCKEYE RD | 3320 W Buckeye Rd | Phoenix | AZ | 85009 | 2002-04-12 |   |   | TSRS-1127 | Verified | 13286 |
| 1128 | ST | PHOENIX N 43RD AVE | 5743 N 43rd Ave | Phoenix | AZ | 85009 | 2005-03-14 |   |   | TSRS-1128 | Verified | 14667 |
| 1131 | ST | PHOENIX E WASHINGTON ST | 8697 E Washington St | Phoenix | AZ | 85034 | 2010-01-28 |   |   | TSRS-1131 | Verified | 9264 |
| 1132 | ST | PHOENIX E BELL RD | 6118 E Bell Rd | Phoenix | AZ | 85022 | 2014-12-04 |   |   | TSRS-1132 | Verified | 13197 |
| 1133 | ST | PHOENIX W CAMELBACK RD | 7194 W Camelback Rd | Phoenix | AZ | 85015 | 1995-10-22 |   |   | TSRS-1133 | Verified | 12773 |
| 1134 | ST | TEMPE | 2529 S Mill Ave | Tempe | AZ | 85281 | 2003-07-07 |   |   | TSRS-1134 | Verified | 9739 |
| 1135 | ST | MESA S COUNTRY CLUB DR | 9032 S Country Club Dr | Mesa | AZ | 85210 | 2006-07-12 |   |   | TSRS-1135 | Verified | 12966 |
| 1136 | ST | MESA E MAIN ST | 1382 E Main St | Mesa | AZ | 85210 | 2008-03-06 |   |   | TSRS-1136 | Verified | 10430 |
| 1137 | ST | CHANDLER | 8027 N Arizona Ave | Chandler | AZ | 85225 | 2008-01-14 |   |   | TSRS-1137 | Verified | 9662 |
| 1138 | ST | GLENDALE | 622 W Glendale Ave | Glendale | AZ | 85301 | 2022-07-01 |   |   | CSS-003 | Verified | 13011 |
| 1139 | ST | PEORIA | 5734 W Peoria Ave | Peoria | AZ | 85345 | 2020-10-21 |   |   | TSRS-1139 | Verified | 12121 |
| 1140 | ST | SCOTTSDALE | 637 N Hayden Rd | Scottsdale | AZ | 85260 | 2014-08-08 |   |   | TSRS-1140 | Verified | 10444 |
| 1142 | ST | TUCSON N ORACLE RD | 3493 N Oracle Rd | Tucson | AZ | 85705 | 2009-02-25 |   |   | TSRS-1142 | Verified | 10224 |
| 1143 | ST | TUCSON W GRANT RD | 6881 W Grant Rd | Tucson | AZ | 85705 | 2019-06-19 |   |   | TSRS-1143 | Verified | 13280 |
| 1144 | ST | TUCSON E BROADWAY BLVD | 7220 E Broadway Blvd | Tucson | AZ | 85711 | 2001-09-25 |   |   | TSRS-1144 | Verified | 10255 |
| 1145 | ST | FLAGSTAFF | 7525 E Route 66 | Flagstaff | AZ | 86001 | 2022-07-01 |   |   | CSS-005 | Verified | 12656 |
| 1148 | ST | YUMA | 7531 S 4th Ave | Yuma | AZ | 85364 | 2022-07-01 |   |   | CSS-006 | Verified | 11641 |
| 1150 | ST | PRESCOTT | 2501 E Gurley St | Prescott | AZ | 86301 | 2022-07-01 |   |   | CSS-009 | Verified | 9602 |
| 1151 | ST | KINGMAN | 3040 Stockton Hill Rd | Kingman | AZ | 86409 | 2022-07-01 |   |   | CSS-011 | Verified | 11185 |
| 1153 | ST | LAKE HAVASU CITY | 9081 McCulloch Blvd | Lake Havasu City | AZ | 86403 | 2022-07-01 |   |   | CSS-014 | Verified | 11840 |
| 1156 | ST | CASA GRANDE | 5928 E Florence Blvd | Casa Grande | AZ | 85122 | 2022-07-01 |   |   | CSS-017 | Verified | 12790 |
| 1159 | ST | SIERRA VISTA | 4702 E Fry Blvd | Sierra Vista | AZ | 85635 | 2022-07-01 |   |   | CSS-018 | Verified | 12418 |
| 1161 | ST | LOS ANGELES E 7TH ST | 4915 E 7th St | Los Angeles | CA | 90021 | 2006-01-16 |   |   | TSRS-1161 | Verified | 11310 |
| 1162 | ST | LOS ANGELES S ALAMEDA ST | 7871 S Alameda St | Los Angeles | CA | 90021 | 2023-04-22 |   |   | TSRS-1162 | Verified | 12439 |
| 1165 | ST | LOS ANGELES E OLYMPIC BLVD | 5440 E Olympic Blvd | Los Angeles | CA | 90023 | 2005-05-29 |   |   | TSRS-1165 | Verified | 13993 |
| 1166 | ST | VAN NUYS | 5943 Sepulveda Blvd | Van Nuys | CA | 91406 | 2014-12-05 |   |   | TSRS-1166 | Verified | 10516 |
| 1167 | ST | BURBANK | 5763 S San Fernando Blvd | Burbank | CA | 91502 | 2006-06-13 | 2025-11-15 |   | TSRS-1167 | Permanently closed | 0 |
| 1169 | ST | EL MONTE | 7470 Valley Blvd | El Monte | CA | 91731 | 2009-11-12 |   |   | TSRS-1169 | Verified | 11923 |
| 1170 | ST | LONG BEACH | 8590 Long Beach Blvd | Long Beach | CA | 90806 | 2009-02-27 |   |   | TSRS-1170 | Verified | 10509 |
| 1171 | ST | TORRANCE | 6032 W Carson St | Torrance | CA | 90501 | 2017-11-27 |   |   | TSRS-1171 | Verified | 12122 |
| 1173 | ST | ANAHEIM | 1392 W Lincoln Ave | Anaheim | CA | 92801 | 2006-11-07 |   |   | TSRS-1173 | Verified | 10859 |
| 1175 | ST | SANTA ANA | 8562 E Edinger Ave | Santa Ana | CA | 92705 | 2001-11-14 |   |   | TSRS-1175 | Verified | 8037 |
| 1177 | ST | RIVERSIDE | 9164 University Ave | Riverside | CA | 92507 | 2007-09-27 |   |   | TSRS-1177 | Verified | 8328 |
| 1178 | ST | SAN BERNARDINO | 3062 E Hospitality Ln | San Bernardino | CA | 92408 | 1995-05-27 |   |   | TSRS-1178 | Verified | 11757 |
| 1179 | ST | ONTARIO | 786 E Holt Blvd | Ontario | CA | 91761 | 2002-04-05 |   |   | TSRS-1179 | Verified | 13128 |
| 1181 | ST | PALM DESERT | 1916 Hwy 111 | Palm Desert | CA | 92260 | 2004-04-23 |   |   | TSRS-1181 | Verified | 12810 |
| 1182 | ST | INDIO | 8008 Indio Blvd | Indio | CA | 92201 | 2002-04-22 |   |   | TSRS-1182 | Verified | 14094 |
| 1183 | ST | VICTORVILLE | 6331 Bear Valley Rd | Victorville | CA | 92392 | 2018-10-04 |   |   | TSRS-1183 | Verified | 12854 |
| 1186 | ST | SAN DIEGO MORENA BLVD | 9770 Morena Blvd | San Diego | CA | 92110 | 1997-05-23 |   |   | TSRS-1186 | Verified | 11422 |
| 1187 | ST | SAN DIEGO PACIFIC HWY | 5843 Pacific Hwy | San Diego | CA | 92110 | 2004-10-30 |   |   | TSRS-1187 | Verified | 10671 |

… (93 more rows in the original file)

## SAP\_sample\_extract\_2026-11-10.xlsx

[Open the file](inputs/SAP_sample_extract_2026-11-10.xlsx) · Excel workbook, 49 KB

**Sheet: ITEM**

| MATNR | MAKTX | MATKL | MEINS | VRKME | UMREZ | EAN11 | NUMTP | MFRPN | BRGEW | GEWEI | VMSTA | PLIFZ | LAEDA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 000000000000402526 | KNF CHEF 8IN WHT HDL | 0110 | EA | EA | 1 | 852417000612 | UC | HP-8108W | 0.48 | LB |   | 7 | 2026-04-04 |
| 000000000000402699 | KNF CHEF 10IN WHT HDL | 0110 | EA | EA | 1 | 852417000698 | UC | HP-8110W | 0.6 | LB |   | 7 | 2026-08-17 |
| 000000000000402829 | KNF CHEF 10IN BLK HDL | 0110 | EA | EA | 1 | 852417000759 | UC | HP-8110B | 0.6 | LB |   | 7 | 2026-10-11 |
| 000000000000403257 | KNF CHEF 12IN BLK HDL | 0110 | EA | EA | 1 | 852417000834 | UC | HP-8112B | 0.72 | LB |   | 5 | 2026-06-20 |
| 000000000000403413 | KNF BONING FLEX 6IN WHT HDL | 0110 | EA | EA | 1 | 852417000865 | UC | HP-8206W | 0.35 | LB |   | 10 | 2026-08-15 |
| 000000000000403705 | KNF BREAD SERR 10IN WHT HDL | 0110 | EA | EA | 1 | 852417000933 | UC | HP-8310W | 0.45 | LB |   | 14 | 2026-07-07 |
| 000000000000403833 | KNF PARING 3 1/4IN RED HDL | 0110 | EA | EA | 1 | 852417001008 | UC | HP-8403R | 1.6 | OZ |   | 7 | 2026-05-07 |
| 000000000000404124 | TONG UTIL 7IN SS | 0120 | EA | EA | 1 | 852417001053 | UC | HP-T07 | 4.2 | OZ |   | 14 | 2026-06-29 |
| 000000000000404132 | TONG UTIL 9IN SS | 0120 | EA | EA | 1 | 852417001107 | UC | HP-T09 | 5.1 | OZ |   | 7 | 2026-01-25 |
| 000000000000404153 | TONG UTIL 12IN SS | 0120 | EA | EA | 1 | 852417001183 | UC | HP-T12 | 6.6 | OZ |   | 10 | 2026-09-13 |
| 000000000000404248 | TONG UTIL 12IN SS BLU HDL | 0120 | EA | EA | 1 | 852417001268 | UC | HP-T12BL | 7.4 | OZ |   | 7 | 2026-08-31 |
| 000000000000404514 | TONG UTIL 12IN SS RED HDL | 0120 | EA | EA | 1 | 852417001275 | UC | HP-T12RD | 7.4 | OZ | 40 | 10 | 2024-11-28 |
| 000000000000404614 | TONG UTIL 16IN SS | 0120 | EA | EA | 1 | 852417001299 | UC | HP-T16 | 8.8 | OZ | 30 | 7 | 2026-10-19 |
| 000000000000404785 | LADLE 1OZ SS 1PC | 0120 | EA | EA | 1 | 852417001350 | UC | HP-L01 | 4 | OZ |   | 5 | 2026-08-25 |
| 000000000000404836 | LADLE 2OZ SS 1PC | 0120 | EA | EA | 1 | 852417001404 | UC | HP-L02 | 4.8 | OZ |   | 14 | 2026-06-01 |
| 000000000000405241 | LADLE 4OZ SS 1PC | 0120 | EA | EA | 1 | 852417001428 | UC | HP-L04 | 6.2 | OZ |   | 7 | 2026-09-13 |
| 000000000000405521 | LADLE 6OZ SS 1PC | 0120 | EA | EA | 1 | 852417001480 | UC | HP-L06 | 7.5 | OZ |   | 10 | 2026-09-05 |
| 000000000000405632 | LADLE 8OZ SS 1PC | 0120 | EA | EA | 1 | 852417001503 | UC | HP-L08 | 8.9 | OZ |   | 7 | 2025-06-24 |
| 000000000000405737 | CUT BRD 15X20X.5 WHT PE | 0130 | EA | EA | 1 | 062519000414 | UC | CB1520-WH | 5.1 | LB |   | 5 | 2026-07-10 |
| CSS-20418 | CUT BRD 15X20X.5 GRN PE | 0130 | EA | EA | 1 | 062519000421 | UC | CB1520-GN | 5.1 | LB |   | 7 | 2026-09-05 |
| CSS-20455 | CUT BRD 15X20X.5 RED PE | 0130 | EA | EA | 1 | 062519000476 | UC | CB1520-RD | 5.1 | LB |   | 14 | 2026-10-16 |
| 000000000000406379 | CUT BRD 18X24X.5 WHT PE | 0130 | EA | EA | 1 | 062519000537 | UC | CB1824-WH | 7.4 | LB |   | 14 | 2026-09-22 |
| CSS-20492 | CUT BRD 18X24X.5 YEL PE | 0130 | EA | EA | 1 | 062519000582 | UC | CB1824-YL | 7.4 | LB |   | 14 | 2025-12-13 |
| 000000000000406792 | CUT BRD 12X18X.5 WHT PE | 0130 | EA | EA | 1 | 62519000612 | UC | CB1218-WH | 3.7 | LB |   | 5 | 2026-09-30 |
| 000000000000407228 | FD STOR CNTR SQ 2QT CLR PC | 0130 | EA | EA | 1 | 062519000674 | UC | FS02C | 0.6 | LB |   | 7 | 2026-10-29 |
| 000000000000407615 | FD STOR CNTR SQ 4QT CLR PC | 0130 | EA | EA | 1 | 062519000681 | UC | FS04C | 0.9 | LB |   | 7 | 2026-09-04 |
| 000000000000408057 | FD STOR CNTR SQ 6QT CLR PC | 0130 | EA | EA | 1 | 062519000704 | UC | FS06C | 1.2 | LB |   | 5 | 2026-10-10 |
| 000000000000408112 | FD STOR CNTR SQ 8QT CLR PC | 0130 | EA | EA | 1 | 062519000773 | UC | FS08C | 1.5 | LB |   | 14 | 2026-09-11 |
| 000000000000408355 | FD STOR CNTR SQ 12QT CLR PC | 0130 | EA | EA | 1 | 62519000810 | UC | FS12C | 2.2 | LB |   | 5 | 2026-10-05 |
| 000000000000408762 | FD STOR CNTR SQ 18QT CLR PC | 0130 | EA | EA | 1 | 062519000827 | UC | FS18C | 2.8 | LB |   | 14 | 2025-10-26 |
| 000000000000408823 | FD STOR CNTR SQ 22QT CLR PC | 0130 | EA | EA | 1 | 062519000841 | UC | FS22C | 3.1 | LB |   | 7 | 2026-05-25 |
| 000000000000409057 | BUS TUB 20X15X5 GRY | 0140 | EA | EA | 1 | 62519000919 | UC | BT5-GY | 2.5 | LB |   | 14 | 2026-06-18 |
| 000000000000409126 | BUS TUB 20X15X7 GRY | 0140 | EA | EA | 1 | 062519000933 | UC | BT7-GY | 3 | LB |   | 7 | 2026-11-02 |
| 000000000000409404 | BUS TUB 20X15X7 BLK | 0140 | EA | EA | 1 | 062519000940 | UC | BT7-BK | 3 | LB |   | 5 | 2023-04-27 |
| CSS-20529 | BUS TUB 20X15X5 BLK | 0140 | EA | CS | 12 | 062519001008 | UC | BT5-BK | 2.5 | LB |   | 10 | 2026-07-13 |
| CSS-20566 | BUS TUB 20X15X7 GRY CS | 0140 | EA | CS | 12 | 062519001084 | UC | BT7-GY12 | 3 | LB |   | 14 | 2026-06-27 |
| 000000000000410543 | FRY PAN ALUM 7IN NAT | 0210 | EA | EA | 1 | 839551000340 | UC | FW-FP07 | 1.1 | LB |   | 14 | 2026-07-21 |
| 000000000000410676 | FRY PAN ALUM 8IN NAT | 0210 | EA | EA | 1 | 839551000364 | UC | FW-FP08 | 1.4 | LB |   | 7 | 2026-05-24 |
| 000000000000410976 | FRY PAN ALUM 10IN NAT | 0210 | EA | EA | 1 | 839551000456 | UC | FW-FP10 | 2.1 | LB |   | 10 | 2026-05-12 |
| 000000000000411189 | FRY PAN ALUM 12IN NAT | 0210 | EA | EA | 1 | 839551000548 | UC | FW-FP12 | 2.9 | LB |   | 7 | 2026-11-01 |
| 000000000000411589 | FRY PAN ALUM 8IN NSTK | 0210 | EA | EA | 1 | 839551000555 | UC | FW-FP08N | 1.5 | LB |   | 10 | 2026-05-30 |
| 000000000000411602 | FRY PAN ALUM 10IN NSTK | 0210 | EA | EA | 1 | 839551000586 | UC | FW-FP10N | 2.2 | LB |   | 5 | 2026-10-13 |
| 000000000000411635 | FRY PAN ALUM 12IN NSTK | 0210 | EA | EA | 1 | 839551000678 | UC | FW-FP12N | 3 | LB |   | 10 | 2026-07-29 |
| 000000000000411965 | FRY PAN ALUM 14IN NSTK | 0210 | EA | EA | 1 | 839551000715 | UC | FW-FP14N | 3.9 | LB | 40 | 5 | 2026-10-30 |
| 000000000000412353 | STK POT 12QT ALUM HD | 0210 | EA | EA | 1 | 839551000777 | UC | FW-SP12 | 4.4 | LB |   | 7 | 2026-10-03 |
| 000000000000412749 | STK POT 20QT ALUM HD | 0210 | EA | EA | 1 | 839551000784 | UC | FW-SP20 | 6.1 | LB |   | 10 | 2025-07-06 |
| 000000000000412816 | STK POT 40QT ALUM HD | 0210 | EA | EA | 1 | 839551000876 | UC | FW-SP40 | 10.2 | LB |   | 7 | 2026-10-23 |
| 000000000000413081 | STK POT 60QT ALUM HD | 0210 | EA | EA | 1 | 839551000890 | UC | FW-SP60 | 13.7 | LB | 30 | 14 | 2026-07-30 |
| 000000000000413440 | STK POT 20QT SS INDUCT | 0210 | EA | EA | 1 | 839551000937 | UC | FW-SS20 | 9.3 | LB |   | 10 | 2026-06-11 |
| 000000000000413475 | STK POT 40QT SS INDUCT | 0210 | EA | EA | 1 | 839551001019 | UC | FW-SS40 | 15.8 | LB |   | 10 | 2026-03-23 |
| 000000000000413903 | SHT PAN FULL 18GA ALUM | 0220 | EA | EA | 1 | 839551001095 | UC | FW-BP18F | 3.6 | LB |   | 5 | 2025-11-19 |
| 000000000000413985 | SHT PAN HALF 18GA ALUM | 0220 | EA | EA | 1 | 839551001118 | UC | FW-BP18H | 1.7 | LB |   | 7 | 2026-07-15 |
| 000000000000414263 | SHT PAN HALF 19GA ALUM | 0220 | EA | EA | 1 | 839551001194 | UC | FW-BP19H | 1.5 | LB |   | 5 | 2026-07-24 |
| 000000000000414278 | SHT PAN QTR 18GA ALUM | 0220 | EA | EA | 1 | 839551001262 | UC | FW-BP18Q | 0.9 | LB |   | 10 | 2026-09-21 |
| 000000000000414465 | SHT PAN FULL 18GA ALUM 12CS | 0220 | EA | CS | 12 | 839551001330 | UC | FW-BP18F-12 | 3.6 | LB |   | 10 | 2026-10-29 |
| 000000000000414766 | SHT PAN HALF 18GA ALUM 12CS | 0220 | EA | CS | 12 | 839551001415 | UC | FW-BP18H-12 | 1.7 | LB |   | 5 | 2026-10-26 |
| 000000000000414804 | PLATE 6 1/4IN WHT WR PORC | 0310 | EA | CS | 36 | 866274000227 | UC | SC-WR06 | 0.62 | LB |   | 10 | 2026-02-10 |
| 000000000000414885 | PLATE 9IN WHT WR PORC | 0310 | EA | CS | 24 | 866274000241 | UC | SC-WR09 | 1.3 | LB |   | 5 | 2026-05-09 |
| 000000000000415250 | PLATE 10 1/4IN WHT WR PORC | 0310 | EA | CS | 12 | 866274000326 | UC | SC-WR10 | 1.75 | LB |   | 5 | 2026-04-29 |

… (108 more rows in the original file)

**Sheet: EAN**

| MATNR | MEINH | EAN11 | EANTP |
|---|---|---|---|
| 000000000000402526 | EA | 852417000612 | UC |
| 000000000000402699 | EA | 852417000698 | UC |
| 000000000000402829 | EA | 852417000759 | UC |
| 000000000000403257 | EA | 852417000834 | UC |
| 000000000000403413 | EA | 852417000865 | UC |
| 000000000000403705 | EA | 852417000933 | UC |
| 000000000000403833 | EA | 852417001008 | UC |
| 000000000000404124 | EA | 852417001053 | UC |
| 000000000000404132 | EA | 852417001107 | UC |
| 000000000000404153 | EA | 852417001183 | UC |
| 000000000000404248 | EA | 852417001268 | UC |
| 000000000000404514 | EA | 852417001275 | UC |
| 000000000000404614 | EA | 852417001299 | UC |
| 000000000000404785 | EA | 852417001350 | UC |
| 000000000000404836 | EA | 852417001404 | UC |
| 000000000000405241 | EA | 852417001428 | UC |
| 000000000000405521 | EA | 852417001480 | UC |
| 000000000000405632 | EA | 852417001503 | UC |
| 000000000000405737 | EA | 062519000414 | UC |
| CSS-20418 | EA | 062519000421 | UC |
| CSS-20455 | EA | 062519000476 | UC |
| 000000000000406379 | EA | 062519000537 | UC |
| CSS-20492 | EA | 062519000582 | UC |
| 000000000000406792 | EA | 62519000612 | UC |
| 000000000000407228 | EA | 062519000674 | UC |
| 000000000000407615 | EA | 062519000681 | UC |
| 000000000000408057 | EA | 062519000704 | UC |
| 000000000000408112 | EA | 062519000773 | UC |
| 000000000000408355 | EA | 62519000810 | UC |
| 000000000000408762 | EA | 062519000827 | UC |
| 000000000000408823 | EA | 062519000841 | UC |
| 000000000000409057 | EA | 62519000919 | UC |
| 000000000000409126 | EA | 062519000933 | UC |
| 000000000000409404 | EA | 062519000940 | UC |
| CSS-20529 | EA | 062519001008 | UC |
| CSS-20529 | CS | 10062519001005 | IC |
| CSS-20566 | EA | 062519001084 | UC |
| CSS-20566 | CS | 10062519001081 | IC |
| 000000000000410543 | EA | 839551000340 | UC |
| 000000000000410676 | EA | 839551000364 | UC |
| 000000000000410976 | EA | 839551000456 | UC |
| 000000000000411189 | EA | 839551000548 | UC |
| 000000000000411589 | EA | 839551000555 | UC |
| 000000000000411602 | EA | 839551000586 | UC |
| 000000000000411635 | EA | 839551000678 | UC |
| 000000000000411965 | EA | 839551000715 | UC |
| 000000000000412353 | EA | 839551000777 | UC |
| 000000000000412749 | EA | 839551000784 | UC |
| 000000000000412816 | EA | 839551000876 | UC |
| 000000000000413081 | EA | 839551000890 | UC |
| 000000000000413440 | EA | 839551000937 | UC |
| 000000000000413475 | EA | 839551001019 | UC |
| 000000000000413903 | EA | 839551001095 | UC |
| 000000000000413985 | EA | 839551001118 | UC |
| 000000000000414263 | EA | 839551001194 | UC |
| 000000000000414278 | EA | 839551001262 | UC |
| 000000000000414465 | EA | 839551001330 | UC |
| 000000000000414465 | CS | 10839551001337 | IC |
| 000000000000414766 | EA | 839551001415 | UC |

… (150 more rows in the original file)

**Sheet: PRICE**

| MATNR | PLTYP | KMEIN | KPEIN | REG\_PRICE | PROMO\_PRICE | PROMO\_FROM | PROMO\_TO |
|---|---|---|---|---|---|---|---|
| 000000000000402526 | WB | EA | 1 | 18.49 | 16.29 | 2026-10-01 | 2026-10-31 |
| 000000000000402699 | WB | EA | 1 | 21.99 | 18.69 | 2026-11-01 | 2026-11-30 |
| 000000000000402829 | WB | EA | 1 | 21.99 |   |   |   |
| 000000000000403257 | WB | EA | 1 | 26.49 |   |   |   |
| 000000000000403413 | WB | EA | 1 | 13.79 |   |   |   |
| 000000000000403705 | WB | EA | 1 | 16.99 |   |   |   |
| 000000000000403833 | WB | EA | 1 | 4.29 |   |   |   |
| 000000000000404124 | WB | EA | 1 | 2.19 |   |   |   |
| 000000000000404132 | WB | EA | 1 | 2.49 |   |   |   |
| 000000000000404153 | WB | EA | 1 | 2.89 | 2.59 | 2026-11-01 | 2026-11-30 |
| 000000000000404248 | WB | EA | 1 | 4.59 |   |   |   |
| 000000000000404514 | WB | EA | 1 | 4.59 |   |   |   |
| 000000000000404614 | WB | EA | 1 | 3.79 |   |   |   |
| 000000000000404785 | WB | EA | 1 | 2.69 |   |   |   |
| 000000000000404836 | WB | EA | 1 | 2.99 |   |   |   |
| 000000000000405241 | WB | EA | 1 | 3.59 |   |   |   |
| 000000000000405521 | WB | EA | 1 | 4.19 |   |   |   |
| 000000000000405632 | WB | EA | 1 | 4.79 |   |   |   |
| 000000000000405737 | WB | EA | 1 | 15.99 |   |   |   |
| CSS-20418 | WB | EA | 1 | 17.49 |   |   |   |
| CSS-20455 | WB | EA | 1 | 17.49 |   |   |   |
| 000000000000406379 | WB | EA | 1 | 22.99 |   |   |   |
| CSS-20492 | WB | EA | 1 | 24.99 |   |   |   |
| 000000000000406792 | WB | EA | 1 | 10.99 |   |   |   |
| 000000000000407228 | WB | EA | 1 | 8.49 |   |   |   |
| 000000000000407615 | WB | EA | 1 | 11.29 |   |   |   |
| 000000000000408057 | WB | EA | 1 | 14.79 | 12.59 | 2026-11-01 | 2026-11-30 |
| 000000000000408112 | WB | EA | 1 | 16.99 |   |   |   |
| 000000000000408355 | WB | EA | 1 | 24.49 |   |   |   |
| 000000000000408762 | WB | EA | 1 | 31.99 |   |   |   |
| 000000000000408823 | WB | EA | 1 | 36.49 |   |   |   |
| 000000000000409057 | WB | EA | 1 | 7.29 |   |   |   |
| 000000000000409126 | WB | EA | 1 | 8.49 |   |   |   |
| 000000000000409404 | WB | EA | 1 | 8.49 |   |   |   |
| CSS-20529 | WB | CS | 1 | 79.99 |   |   |   |
| CSS-20566 | WB | CS | 1 | 92.99 |   |   |   |
| 000000000000410543 | WB | EA | 1 | 11.49 |   |   |   |
| 000000000000410676 | WB | EA | 1 | 12.99 |   |   |   |
| 000000000000410976 | WB | EA | 1 | 17.49 |   |   |   |
| 000000000000411189 | WB | EA | 1 | 23.99 |   |   |   |
| 000000000000411589 | WB | EA | 1 | 18.99 |   |   |   |
| 000000000000411602 | WB | EA | 1 | 24.99 | 20.99 | 2026-11-01 | 2026-11-30 |
| 000000000000411635 | WB | EA | 1 | 33.49 |   |   |   |
| 000000000000411965 | WB | EA | 1 | 44.99 |   |   |   |
| 000000000000412353 | WB | EA | 1 | 38.99 |   |   |   |
| 000000000000412749 | WB | EA | 1 | 52.99 | 46.99 | 2026-11-01 | 2026-11-30 |
| 000000000000412816 | WB | EA | 1 | 89.99 |   |   |   |
| 000000000000413081 | WB | EA | 1 | 124.99 |   |   |   |
| 000000000000413440 | WB | EA | 1 | 109.99 |   |   |   |
| 000000000000413475 | WB | EA | 1 | 179.99 |   |   |   |
| 000000000000413903 | WB | EA | 1 | 14.99 |   |   |   |
| 000000000000413985 | WB | EA | 1 | 8.29 | 7.29 | 2026-11-01 | 2026-11-30 |
| 000000000000414263 | WB | EA | 1 | 6.79 |   |   |   |
| 000000000000414278 | WB | EA | 1 | 5.99 |   |   |   |
| 000000000000414465 | WB | CS | 1 | 159.99 |   |   |   |
| 000000000000414766 | WB | CS | 1 | 87.99 |   |   |   |
| 000000000000414804 | WB | CS | 1 | 74.99 |   |   |   |
| 000000000000414885 | WB | CS | 1 | 83.99 |   |   |   |
| 000000000000415250 | WB | CS | 1 | 61.99 | 54.99 | 2026-11-20 | 2026-11-30 |

… (108 more rows in the original file)

**Sheet: STOCK\_DC**

| MATNR | WERKS | MEINS | LABST | EISBE |
|---|---|---|---|---|
| 000000000000402526 | 9010 | EA | 102 | 10 |
| 000000000000402526 | 9020 | EA | 11 | 6 |
| 000000000000402526 | 9030 | EA | 44 | 12 |
| 000000000000402526 | 9040 | EA | 0 | 0 |
| 000000000000402699 | 9010 | EA | 92 | 12 |
| 000000000000402699 | 9020 | EA | 0 | 0 |
| 000000000000402699 | 9030 | EA | 21 | 12 |
| 000000000000402699 | 9040 | EA | 0 | 0 |
| 000000000000402829 | 9010 | EA | 10 | 4 |
| 000000000000402829 | 9020 | EA | 104 | 6 |
| 000000000000402829 | 9030 | EA | 13 | 10 |
| 000000000000402829 | 9040 | EA | 136 | 0 |
| 000000000000403257 | 9010 | EA | 145 | 12 |
| 000000000000403257 | 9020 | EA | 121 | 12 |
| 000000000000403257 | 9030 | EA | 18 | 4 |
| 000000000000403257 | 9040 | EA | 91 | 0 |
| 000000000000403413 | 9010 | EA | 67 | 10 |
| 000000000000403413 | 9020 | EA | 92 | 6 |
| 000000000000403413 | 9030 | EA | 101 | 10 |
| 000000000000403413 | 9040 | EA | 113 | 0 |
| 000000000000403705 | 9010 | EA | 0 | 2 |
| 000000000000403705 | 9020 | EA | 0 | 0 |
| 000000000000403705 | 9030 | EA | 0 | 0 |
| 000000000000403705 | 9040 | EA | 0 | 0 |
| 000000000000403833 | 9010 | EA | 47 | 12 |
| 000000000000403833 | 9020 | EA | 49 | 6 |
| 000000000000403833 | 9030 | EA | 44 | 12 |
| 000000000000403833 | 9040 | EA | 65 | 0 |
| 000000000000404124 | 9010 | EA | 18 | 4 |
| 000000000000404124 | 9020 | EA | 133 | 12 |
| 000000000000404124 | 9030 | EA | 0 | 0 |
| 000000000000404124 | 9040 | EA | 0 | 0 |
| 000000000000404132 | 9010 | EA | 0 | 0 |
| 000000000000404132 | 9020 | EA | 0 | 0 |
| 000000000000404132 | 9030 | EA | 0 | 0 |
| 000000000000404132 | 9040 | EA | 13 | 0 |
| 000000000000404153 | 9010 | EA | 102 | 4 |
| 000000000000404153 | 9020 | EA | 0 | 0 |
| 000000000000404153 | 9030 | EA | 103 | 12 |
| 000000000000404153 | 9040 | EA | 132 | 0 |
| 000000000000404248 | 9010 | EA | 40 | 10 |
| 000000000000404248 | 9020 | EA | 125 | 12 |
| 000000000000404248 | 9030 | EA | 41 | 4 |
| 000000000000404248 | 9040 | EA | 86 | 0 |
| 000000000000404514 | 9010 | EA | 0 | 2 |
| 000000000000404514 | 9020 | EA | 0 | 2 |
| 000000000000404514 | 9030 | EA | 0 | 0 |
| 000000000000404514 | 9040 | EA | 0 | 0 |
| 000000000000404614 | 9010 | EA | 2 | 2 |
| 000000000000404614 | 9020 | EA | 2 | 2 |
| 000000000000404614 | 9030 | EA | 0 | 0 |
| 000000000000404614 | 9040 | EA | 0 | 0 |
| 000000000000404785 | 9010 | EA | 43 | 4 |
| 000000000000404785 | 9020 | EA | 134 | 6 |
| 000000000000404785 | 9030 | EA | 27 | 6 |
| 000000000000404785 | 9040 | EA | 159 | 0 |
| 000000000000404836 | 9010 | EA | 113 | 4 |
| 000000000000404836 | 9020 | EA | 105 | 10 |
| 000000000000404836 | 9030 | EA | 64 | 4 |

… (555 more rows in the original file)

**Sheet: CODES**

| TAB | FIELD | VALUE | MEANING |
|---|---|---|---|
| General | Extract |   | Pulled 2026-11-10 06:10 PT from PRD client 100. 167 items chosen by Search to cover every department. Dates are PT. |
| ITEM | MATNR |   | Material number. Numeric numbers carry leading zeros to 18 characters. CSS- numbers came over from Cactus State Supply (2022) and are stored as is. |
| ITEM | MAKTX |   | Short text, 40 characters, warehouse abbreviations |
| ITEM | MEINS / VRKME |   | Base unit / sales unit. The web sells in the sales unit. |
| ITEM | UMREZ |   | Base units in one sales unit |
| ITEM | EAN11 / NUMTP |   | Main number on the base unit and its category. All units are on tab EAN. |
| ITEM | BRGEW / GEWEI |   | Gross weight of one base unit / weight unit |
| ITEM | MFRPN |   | Manufacturer part number |
| ITEM | PLIFZ |   | Planned delivery time in calendar days |
| ITEM | LAEDA |   | Last changed on |
| ITEM | VMSTA | blank | Active |
| ITEM | VMSTA | 20 | Special order. Vendor ships on PLIFZ; may or may not be in a DC. |
| ITEM | VMSTA | 30 | Phase-out, sell while stock lasts |
| ITEM | VMSTA | 40 | Blocked for sale |
| EAN | EANTP | UC | UPC-A, 12 digits. Some records loaded before 2019 lost the leading zero. |
| EAN | EANTP | HE | Manufacturer EAN-13 |
| EAN | EANTP | IC | Manufacturer case code, GTIN-14 |
| EAN | EANTP | IE | In-house number for shelf labels, issued by us |
| EAN | MEINH |   | Unit the number is printed on |
| PRICE | REG\_PRICE / PROMO\_PRICE |   | USD per KPEIN of KMEIN. Example: KPEIN 1000, KMEIN EA is the price of one thousand eaches. |
| PRICE | PROMO\_FROM / PROMO\_TO |   | 00:00 on the first day through 23:59 on the last day, PT |
| PRICE | PLTYP | WB | Price list WB, used by the web and by every store since February 2026 |
| STOCK\_DC | LABST / EISBE |   | Unrestricted stock / reserve not offered for sale, both in base units. Web orders ship only from plants flagged WEB\_SHIP in the plant list. |
| Units | MEINS etc. |   | EA each, CS case, BX box, PK pack, KT kit |
| ITEM | MATKL | 0110 | Cutlery |
| ITEM | MATKL | 0120 | Kitchen Utensils |
| ITEM | MATKL | 0130 | Food Prep &amp; Storage |
| ITEM | MATKL | 0140 | Bussing |
| ITEM | MATKL | 0210 | Cookware |
| ITEM | MATKL | 0220 | Bakeware |
| ITEM | MATKL | 0310 | Dinnerware |
| ITEM | MATKL | 0320 | Glassware |
| ITEM | MATKL | 0330 | Flatware |
| ITEM | MATKL | 0410 | Cups &amp; Lids |
| ITEM | MATKL | 0420 | Take-Out Containers |
| ITEM | MATKL | 0430 | Gloves |
| ITEM | MATKL | 0440 | Napkins |
| ITEM | MATKL | 0510 | Cleaning Chemicals |
| ITEM | MATKL | 0610 | Shelving |
| ITEM | MATKL | 0620 | Tables, Carts &amp; Racks |
| ITEM | MATKL | 0710 | Refrigeration |
| ITEM | MATKL | 0720 | Ice Machines |
| ITEM | MATKL | 0810 | Cooking Equipment |
| ITEM | MATKL | 0820 | Holding &amp; Warming |
| ITEM | MATKL | 0910 | Tabletop Service |
| ITEM | MATKL | 0920 | Seating &amp; Tables |

## Search\_channel\_data\_requirements\_v3.xlsx

[Open the file](inputs/Search_channel_data_requirements_v3.xlsx) · Excel workbook, 11 KB

**Sheet: Primary product data**

| Attribute | Status | What we need |
|---|---|---|
| id | Required | Keep the IDs we have: they are the web SKU. Changing them loses item history. |
| title | Required | 150 characters max. Same wording as the page. |
| description | Required | 5,000 characters max. Plain text. |
| link | Required | https://www.tulespringssupply.com/{url\_key}.html |
| image\_link | Required | https://www.tulespringssupply.com/media/catalog/product{base\_image} |
| availability | Required | in\_stock when at least one sales unit can ship from a web DC after the reserve. Special order items with none: backorder. Everything else with none: out\_of\_stock. |
| availability\_date | With backorder | Run date plus planned delivery time. ISO 8601. |
| price | Required | Regular price for the sales unit. Format 15.99 USD. |
| sale\_price | When on promo | Promo price for the sales unit. Send running and upcoming promos. Drop finished ones. |
| sale\_price\_effective\_date | With sale\_price | Start/end, ISO 8601 with offset. 2026-11-20T00:00-0800/2026-11-30T23:59-0800 |
| brand | Required | As on the page |
| gtin | When one exists | The manufacturer's code for the unit we sell. A case gets the case code. Never send the each code on a case or an in-house number. |
| mpn | Send when held | Required where there is no GTIN |
| identifier\_exists | Conditional | Send no only when there is neither a GTIN we may send nor an MPN. Otherwise leave it out. |
| condition | Required | new |
| google\_product\_category | Optional | Full path from the web catalog. Leave out when blank. |
| product\_type | Wanted | Our category path without Default Category, levels split by " &gt; " |
| shipping\_weight | Wanted | Gross weight of the sales unit, with unit. Leave out when SAP has none. Shipping rates are set in the account. |
| custom\_label\_0 | Wanted | Material group name. Angela builds campaigns on it. |
| Leave out of the file |   | Items without a live page or a main image, items blocked for sale, and phase-out items with nothing left in the web DCs. |

**Sheet: Local inventory**

| Attribute | Status | What we need |
|---|---|---|
| store\_code | Required | Exactly as in Business Profile. Open stores with a verified profile only. |
| id | Required | Same ID as the primary product data |
| availability | Required | By sales units on hand after the reserve: 2 or more in\_stock, 1 limited\_availability, 0 out\_of\_stock |
| quantity | Required | Whole sales units on hand after the reserve |
| price | Not sent | Stores sell at the web price, so they inherit the product price |

**Sheet: Page markup**

| Attribute | Status | What we need |
|---|---|---|
| Product.name | Required | Same as title |
| Product.sku | Required | Web SKU |
| Product.gtin | When one exists | Same value as the feed |
| Product.mpn | Send when held | Same value as the feed |
| Product.brand.name | Required |   |
| Product.image | Required |   |
| Product.description | Required |   |
| Product.offers.url | Required |   |
| Product.offers.price | Required | The price a shopper pays now: the promo price while a promo runs, else the regular price. Number only. |
| Product.offers.priceCurrency | Required | USD |
| Product.offers.priceValidUntil | During a promo | Promo end date |
| Product.offers.availability | Required | schema.org InStock, BackOrder or OutOfStock, matching the feed |
| Product.offers.itemCondition | Required | https://schema.org/NewCondition |

**Sheet: Closed quotes**

| Attribute | Status | What we need |
|---|---|---|
| Google Click ID | Required | GCLID saved with the web quote |
| Conversion Name | Required | Equipment quote invoiced |
| Conversion Time | Required | First invoice. yyyy-mm-dd hh:mm:ss-08:00, with the right offset for the date. Must be within 90 days of the click. |
| Conversion Value | Required | Order net value before tax and freight |
| Conversion Currency | Required | USD |
| Order ID | Required | SAP sales order number, so a repeated row is not counted twice |
| Not in this phase |   | Returns and credits, quotes with only a GBRAID or WBRAID, and matching on hashed email. |

**Sheet: Freshness**

| Data | Page and markup | Google | Remarks |
|---|---|---|---|
| Item data | 06:00 next morning | 06:00 next morning | New and changed items |
| Price and promo | 60 minutes | 60 minutes | Counted from the moment the price takes effect. Merchant Center must never show a price before the page does. |
| Store stock | 15 minutes | 60 minutes | Counted from the SAP posting. Full refresh of every store and item in Merchant Center once a day. |
| Online availability | 15 minutes | 60 minutes | DC stock |
| Closed quotes | Not shown | 10:00 the day after first invoice |   |

**Sheet: Google accounts**

| Item | Value | Remarks |
|---|---|---|
| Merchant Center access | Merchant API | Content API for Shopping was shut off in August 2026 |
| Data source today | "Web primary", file, uploaded by hand each Monday | File sources take one scheduled fetch a day from our SFTP host or a web address, 4 GB max. The API cannot write to a file source. We can add an API source, primary or supplemental, ourselves. |
| Local inventory today | None | Can take a scheduled file once a day, API writes against existing products, or both |
| Quota, product writes | 100,000 per day, 1,500 per minute | Read from the account on 2 November 2026. One item per write. |
| Quota, local inventory writes | 250,000 per day, 3,000 per minute | Read from the account on 2 November 2026. One store and item per write. |
| Google Ads offline conversions | Data Manager scheduled import from SFTP, CSV, once a day | Switched on. Manual CSV upload also works. We hold no Google Ads API developer token. |
| Automatic item updates | On for price and availability | Google corrects from page markup when it recrawls. A backstop only. |

## adobe\_commerce\_catalog\_export\_2026-11-10.csv

[Open the file](inputs/adobe_commerce_catalog_export_2026-11-10.csv) · CSV table, 65 KB

| sku | status | visibility | name | brand | description | url\_key | base\_image | categories | google\_product\_category | gtin | mpn | price | special\_price | special\_from\_date | special\_to\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 402526 | 1 | 4 | Harrow &amp; Pike 8" Chef Knife with White Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;White handle is textured for a wet grip and NSF listed.&lt;/li&gt;&lt;/ul&gt; | harrow-and-pike-8in-chef-knife-with-white-handle-402526 | /h/a/402526\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 18.49 | 16.29 | 2026-10-01 | 2026-10-31 |
| 402699 | 1 | 4 | Harrow &amp; Pike 10" Chef Knife with White Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed.&lt;/p&gt; | harrow-and-pike-10in-chef-knife-with-white-handle-402699 | /h/a/402699\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 21.99 | 18.69 | 2026-11-01 | 2026-11-30 |
| 402829 | 1 | 4 | Harrow &amp; Pike 10" Chef Knife with Black Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Black handle is textured for a wet grip and NSF listed.&lt;/li&gt;&lt;/ul&gt; | harrow-and-pike-10in-chef-knife-with-black-handle-402829 | /h/a/402829\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 20.99 |   |   |   |
| 403257 | 1 | 4 | Harrow &amp; Pike 12" Chef Knife with Black Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Black handle is textured for a wet grip and NSF listed.&lt;/li&gt;&lt;/ul&gt; | harrow-and-pike-12in-chef-knife-with-black-handle-403257 | /h/a/403257\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 26.49 |   |   |   |
| 403413 | 1 | 4 | Harrow &amp; Pike 6" Boning Knife with White Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed.&lt;/p&gt; | harrow-and-pike-6in-boning-knife-with-white-handle-403413 | /h/a/403413\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 13.79 |   |   |   |
| 403705 | 1 | 4 | Harrow &amp; Pike 10" Bread Knife with White Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift. White handle is textured for a wet grip and NSF listed.&lt;/p&gt; | harrow-and-pike-10in-bread-knife-with-white-handle-403705 | /h/a/403705\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 16.99 |   |   |   |
| 403833 | 1 | 4 | Harrow &amp; Pike 3 1/4" Paring Knife with Red Handle | Harrow &amp; Pike | &lt;p&gt;High-carbon stainless blade holds its edge through a full prep shift. Red handle is textured for a wet grip and NSF listed.&lt;/p&gt; | harrow-and-pike-3-1-4in-paring-knife-with-red-handle-403833 | /h/a/403833\_main.jpg | Default Category/Smallwares/Cutlery/Chef Knives | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Kitchen Knives |   |   | 4.29 |   |   |   |
| 404124 | 1 | 4 | Harrow &amp; Pike 7" Stainless Steel Utility Tongs | Harrow &amp; Pike | &lt;p&gt;Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 7 inches long.&lt;/p&gt; | harrow-and-pike-7in-stainless-steel-utility-tongs-404124 | /h/a/404124\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Tongs | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |   |   | 2.19 |   |   |   |
| 404132 | 1 | 4 | Harrow &amp; Pike 9" Stainless Steel Utility Tongs | Harrow &amp; Pike | &lt;p&gt;Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;9 inches long.&lt;/li&gt;&lt;/ul&gt; | harrow-and-pike-9in-stainless-steel-utility-tongs-404132 | /h/a/404132\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Tongs | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |   |   | 2.49 |   |   |   |
| 404153 | 1 | 4 | Harrow &amp; Pike 12" Stainless Steel Utility Tongs | Harrow &amp; Pike | &lt;p&gt;Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 12 inches long.&lt;/p&gt; | harrow-and-pike-12in-stainless-steel-utility-tongs-404153 | /h/a/404153\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Tongs | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |   |   | 2.89 | 2.59 | 2026-11-01 | 2026-11-30 |
| 404248 | 1 | 4 | Harrow &amp; Pike 12" Stainless Steel Utility Tongs with Blue Coated Handle | Harrow &amp; Pike | &lt;p&gt;Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 12 inches long.&lt;/p&gt; | harrow-and-pike-12in-stainless-steel-utility-tongs-with-blue-coated-handle-404248 | /h/a/404248\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Tongs | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |   |   | 4.59 |   |   |   |
| 404514 | 1 | 4 | Harrow &amp; Pike 12" Stainless Steel Utility Tongs with Red Coated Handle | Harrow &amp; Pike | &lt;p&gt;Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 12 inches long.&lt;/p&gt; | harrow-and-pike-12in-stainless-steel-utility-tongs-with-red-coated-handle-404514 | /h/a/404514\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Tongs | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |   |   | 4.59 |   |   |   |
| 404614 | 1 | 4 | Harrow &amp; Pike 16" Stainless Steel Utility Tongs | Harrow &amp; Pike | &lt;p&gt;Heavy-gauge one-piece stainless tongs with scalloped edges and a spring that does not walk. 16 inches long.&lt;/p&gt; | harrow-and-pike-16in-stainless-steel-utility-tongs-404614 | /h/a/404614\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Tongs | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Tongs |   |   | 3.79 |   |   |   |
| 404785 | 1 | 4 | Harrow &amp; Pike 1 oz. One-Piece Stainless Steel Ladle | Harrow &amp; Pike | &lt;p&gt;One-piece construction leaves no weld to trap food. Capacity of 1 fl. oz. is stamped in the handle.&lt;/p&gt; | harrow-and-pike-1-oz-one-piece-stainless-steel-ladle-404785 | /h/a/404785\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Ladles | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |   |   | 2.69 |   |   |   |
| 404836 | 1 | 4 | Harrow &amp; Pike 2 oz. One-Piece Stainless Steel Ladle | Harrow &amp; Pike | &lt;p&gt;One-piece construction leaves no weld to trap food. Capacity of 2 fl. oz. is stamped in the handle.&lt;/p&gt; | harrow-and-pike-2-oz-one-piece-stainless-steel-ladle-404836 | /h/a/404836\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Ladles | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |   |   | 2.99 |   |   |   |
| 405241 | 1 | 4 | Harrow &amp; Pike 4 oz. One-Piece Stainless Steel Ladle | Harrow &amp; Pike | &lt;p&gt;One-piece construction leaves no weld to trap food. Capacity of 4 fl. oz. is stamped in the handle.&lt;/p&gt; | harrow-and-pike-4-oz-one-piece-stainless-steel-ladle-405241 | /h/a/405241\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Ladles | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |   |   | 3.59 |   |   |   |
| 405521 | 1 | 4 | Harrow &amp; Pike 6 oz. One-Piece Stainless Steel Ladle | Harrow &amp; Pike | &lt;p&gt;One-piece construction leaves no weld to trap food. Capacity of 6 fl. oz. is stamped in the handle.&lt;/p&gt; | harrow-and-pike-6-oz-one-piece-stainless-steel-ladle-405521 | /h/a/405521\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Ladles | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |   |   | 4.19 |   |   |   |
| 405632 | 1 | 4 | Harrow &amp; Pike 8 oz. One-Piece Stainless Steel Ladle | Harrow &amp; Pike | &lt;p&gt;One-piece construction leaves no weld to trap food.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Capacity of 8 fl. oz. is stamped in the handle.&lt;/li&gt;&lt;/ul&gt; | harrow-and-pike-8-oz-one-piece-stainless-steel-ladle-405632 | /h/a/405632\_main.jpg | Default Category/Smallwares/Kitchen Utensils/Ladles | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Ladles |   |   | 4.79 |   |   |   |
| 405737 | 1 | 4 | Millrace 15" x 20" x 1/2" White Polyethylene Cutting Board | Millrace | &lt;p&gt;High-density polyethylene board resists scoring and will not dull blades.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;White for color-coded prep stations.&lt;/li&gt;&lt;/ul&gt; | millrace-15in-x-20in-x-1-2in-white-polyethylene-cutting-board-405737 | /m/i/405737\_main.jpg | Default Category/Smallwares/Food Storage/Cutting Boards | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |   |   | 14.99 |   |   |   |
| 406379 | 1 | 4 | Millrace 18" x 24" x 1/2" White Polyethylene Cutting Board | Millrace | &lt;p&gt;High-density polyethylene board resists scoring and will not dull blades.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;White for color-coded prep stations.&lt;/li&gt;&lt;/ul&gt; | millrace-18in-x-24in-x-1-2in-white-polyethylene-cutting-board-406379 | /m/i/406379\_main.jpg | Default Category/Smallwares/Food Storage/Cutting Boards | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |   |   | 22.99 |   |   |   |
| 406792 | 1 | 4 | Millrace 12" x 18" x 1/2" White Polyethylene Cutting Board | Millrace | &lt;p&gt;High-density polyethylene board resists scoring and will not dull blades.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;White for color-coded prep stations.&lt;/li&gt;&lt;/ul&gt; | millrace-12in-x-18in-x-1-2in-white-polyethylene-cutting-board-406792 | /m/i/406792\_main.jpg | Default Category/Smallwares/Food Storage/Cutting Boards | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Kitchen Tools &amp; Utensils &gt; Cutting Boards |   |   | 10.99 |   |   |   |
| 407228 | 1 | 4 | Millrace 2 Qt. Clear Square Polycarbonate Food Storage Container | Millrace | &lt;p&gt;Break-resistant polycarbonate with molded quart and liter graduations. Holds 2 quarts; lid sold separately.&lt;/p&gt; | millrace-2-qt-clear-square-polycarbonate-food-storage-container-407228 | /m/i/407228\_main.jpg | Default Category/Smallwares/Food Storage/Storage Containers | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |   |   | 8.49 |   |   |   |
| 407615 | 1 | 4 | Millrace 4 Qt. Clear Square Polycarbonate Food Storage Container | Millrace | &lt;p&gt;Break-resistant polycarbonate with molded quart and liter graduations.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Holds 4 quarts; lid sold separately.&lt;/li&gt;&lt;/ul&gt; | millrace-4-qt-clear-square-polycarbonate-food-storage-container-407615 | /m/i/407615\_main.jpg | Default Category/Smallwares/Food Storage/Storage Containers | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |   |   | 11.29 |   |   |   |
| 408057 | 1 | 4 | Millrace 6 Qt. Clear Square Polycarbonate Food Storage Container | Millrace | &lt;p&gt;Break-resistant polycarbonate with molded quart and liter graduations. Holds 6 quarts; lid sold separately.&lt;/p&gt; | millrace-6-qt-clear-square-polycarbonate-food-storage-container-408057 | /m/i/408057\_main.jpg | Default Category/Smallwares/Food Storage/Storage Containers | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |   |   | 14.79 | 12.59 | 2026-11-01 | 2026-11-30 |
| 408112 | 1 | 4 | Millrace 8 Qt. Clear Square Polycarbonate Food Storage Container | Millrace | &lt;p&gt;Break-resistant polycarbonate with molded quart and liter graduations. Holds 8 quarts; lid sold separately.&lt;/p&gt; | millrace-8-qt-clear-square-polycarbonate-food-storage-container-408112 | /m/i/408112\_main.jpg | Default Category/Smallwares/Food Storage/Storage Containers | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |   |   | 16.99 |   |   |   |
| 408355 | 1 | 4 | Millrace 12 Qt. Clear Square Polycarbonate Food Storage Container | Millrace | &lt;p&gt;Break-resistant polycarbonate with molded quart and liter graduations. Holds 12 quarts; lid sold separately.&lt;/p&gt; | millrace-12-qt-clear-square-polycarbonate-food-storage-container-408355 | /m/i/408355\_main.jpg | Default Category/Smallwares/Food Storage/Storage Containers | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |   |   | 24.49 |   |   |   |
| 408823 | 1 | 4 | Millrace 22 Qt. Clear Square Polycarbonate Food Storage Container | Millrace | &lt;p&gt;Break-resistant polycarbonate with molded quart and liter graduations. Holds 22 quarts; lid sold separately.&lt;/p&gt; | millrace-22-qt-clear-square-polycarbonate-food-storage-container-408823 | /m/i/408823\_main.jpg | Default Category/Smallwares/Food Storage/Storage Containers | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Food Storage &gt; Food Storage Containers |   |   | 36.49 |   |   |   |
| 409057 | 1 | 4 | Millrace 20" x 15" x 5" Gray Polypropylene Bus Tub | Millrace | &lt;p&gt;Reinforced rim and smooth bottom for stacking and sliding.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;5 inch depth.&lt;/li&gt;&lt;/ul&gt; | millrace-20in-x-15in-x-5in-gray-polypropylene-bus-tub-409057 | /m/i/409057\_main.jpg | Default Category/Smallwares/Bussing/Bus Tubs | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |   |   | 7.29 |   |   |   |
| 409126 | 1 | 4 | Millrace 20" x 15" x 7" Gray Polypropylene Bus Tub | Millrace | &lt;p&gt;Reinforced rim and smooth bottom for stacking and sliding. 7 inch depth.&lt;/p&gt; | millrace-20in-x-15in-x-7in-gray-polypropylene-bus-tub-409126 | /m/i/409126\_main.jpg | Default Category/Smallwares/Bussing/Bus Tubs | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |   |   | 8.49 |   |   |   |
| 409404 | 1 | 4 | Millrace 20" x 15" x 7" Black Polypropylene Bus Tub | Millrace | &lt;p&gt;Reinforced rim and smooth bottom for stacking and sliding.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;7 inch depth.&lt;/li&gt;&lt;/ul&gt; | millrace-20in-x-15in-x-7in-black-polypropylene-bus-tub-409404 | /m/i/409404\_main.jpg | Default Category/Smallwares/Bussing/Bus Tubs | Business &amp; Industrial &gt; Food Service &gt; Bus Tubs |   |   | 8.49 |   |   |   |
| 410543 | 1 | 4 | Ferrowell 7" Aluminum Fry Pan | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 7 inch top diameter.&lt;/p&gt; | ferrowell-7in-aluminum-fry-pan-410543 | /f/e/410543\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 11.49 |   |   |   |
| 410676 | 1 | 4 | Ferrowell 8" Aluminum Fry Pan | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 8 inch top diameter.&lt;/p&gt; | ferrowell-8in-aluminum-fry-pan-410676 | /f/e/410676\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 12.99 |   |   |   |
| 410976 | 1 | 4 | Ferrowell 10" Aluminum Fry Pan | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;10 inch top diameter.&lt;/li&gt;&lt;/ul&gt; | ferrowell-10in-aluminum-fry-pan-410976 | /f/e/410976\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 17.49 |   |   |   |
| 411189 | 1 | 4 | Ferrowell 12" Aluminum Fry Pan | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;12 inch top diameter.&lt;/li&gt;&lt;/ul&gt; | ferrowell-12in-aluminum-fry-pan-411189 | /f/e/411189\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 23.99 |   |   |   |
| 411589 | 1 | 4 | Ferrowell 8" Aluminum Fry Pan with Non-Stick Coating | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;8 inch top diameter.&lt;/li&gt;&lt;/ul&gt; | ferrowell-8in-aluminum-fry-pan-with-non-stick-coating-411589 | /f/e/411589\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 18.99 |   |   |   |
| 411602 | 1 | 4 | Ferrowell 10" Aluminum Fry Pan with Non-Stick Coating | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 10 inch top diameter.&lt;/p&gt; | ferrowell-10in-aluminum-fry-pan-with-non-stick-coating-411602 | /f/e/411602\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 24.99 |   |   |   |
| 411635 | 1 | 4 | Ferrowell 12" Aluminum Fry Pan with Non-Stick Coating | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges. 12 inch top diameter.&lt;/p&gt; | ferrowell-12in-aluminum-fry-pan-with-non-stick-coating-411635 | /f/e/411635\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 33.49 |   |   |   |
| 411965 | 2 | 4 | Ferrowell 14" Aluminum Fry Pan with Non-Stick Coating | Ferrowell | &lt;p&gt;Professional-weight 3003 aluminum heats evenly on gas, electric and ceramic ranges.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;14 inch top diameter.&lt;/li&gt;&lt;/ul&gt; | ferrowell-14in-aluminum-fry-pan-with-non-stick-coating-411965 | /f/e/411965\_main.jpg | Default Category/Cookware/Fry Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Skillets &amp; Frying Pans |   |   | 44.99 |   |   |   |
| 412353 | 1 | 4 | Ferrowell 12 Qt. Heavy-Duty Aluminum Stock Pot | Ferrowell | &lt;p&gt;Riveted loop handles and a thick base for long simmers. 12 quart capacity. Cover sold separately.&lt;/p&gt; | ferrowell-12-qt-heavy-duty-aluminum-stock-pot-412353 | /f/e/412353\_main.jpg | Default Category/Cookware/Stock Pots | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |   |   | 38.99 |   |   |   |
| 412749 | 1 | 4 | Ferrowell 20 Qt. Heavy-Duty Aluminum Stock Pot | Ferrowell | &lt;p&gt;Riveted loop handles and a thick base for long simmers.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;20 quart capacity. Cover sold separately.&lt;/li&gt;&lt;/ul&gt; | ferrowell-20-qt-heavy-duty-aluminum-stock-pot-412749 | /f/e/412749\_main.jpg | Default Category/Cookware/Stock Pots | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |   |   | 52.99 | 46.99 | 2026-11-01 | 2026-11-30 |
| 412816 | 1 | 4 | Ferrowell 40 Qt. Heavy-Duty Aluminum Stock Pot | Ferrowell | &lt;p&gt;Riveted loop handles and a thick base for long simmers.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;40 quart capacity. Cover sold separately.&lt;/li&gt;&lt;/ul&gt; | ferrowell-40-qt-heavy-duty-aluminum-stock-pot-412816 | /f/e/412816\_main.jpg | Default Category/Cookware/Stock Pots | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |   |   | 89.99 |   |   |   |
| 413081 | 1 | 4 | Ferrowell 60 Qt. Heavy-Duty Aluminum Stock Pot | Ferrowell | &lt;p&gt;Riveted loop handles and a thick base for long simmers. 60 quart capacity. Cover sold separately.&lt;/p&gt; | ferrowell-60-qt-heavy-duty-aluminum-stock-pot-413081 | /f/e/413081\_main.jpg | Default Category/Cookware/Stock Pots | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |   |   | 124.99 |   |   |   |
| 413440 | 1 | 4 | Ferrowell 20 Qt. Stainless Steel Induction-Ready Stock Pot | Ferrowell | &lt;p&gt;Riveted loop handles and a thick base for long simmers. 20 quart capacity. Cover sold separately.&lt;/p&gt; | ferrowell-20-qt-stainless-steel-induction-ready-stock-pot-413440 | /f/e/413440\_main.jpg | Default Category/Cookware/Stock Pots | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |   |   | 109.99 |   |   |   |
| 413475 | 1 | 4 | Ferrowell 40 Qt. Stainless Steel Induction-Ready Stock Pot | Ferrowell | &lt;p&gt;Riveted loop handles and a thick base for long simmers. 40 quart capacity. Cover sold separately.&lt;/p&gt; | ferrowell-40-qt-stainless-steel-induction-ready-stock-pot-413475 | /f/e/413475\_main.jpg | Default Category/Cookware/Stock Pots | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Cookware &gt; Stock Pots |   |   | 179.99 |   |   |   |
| 413903 | 1 | 4 | Ferrowell Full Size 18 Gauge 18" x 26" Aluminum Sheet Pan | Ferrowell | &lt;p&gt;Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 26".&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Fits standard bun pan racks.&lt;/li&gt;&lt;/ul&gt; | ferrowell-full-size-18-gauge-18in-x-26in-aluminum-sheet-pan-413903 | /f/e/413903\_main.jpg | Default Category/Bakeware/Sheet Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |   |   | 14.99 |   |   |   |
| 413985 | 1 | 4 | Ferrowell Half Size 18 Gauge 18" x 13" Aluminum Sheet Pan | Ferrowell | &lt;p&gt;Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 13". Fits standard bun pan racks.&lt;/p&gt; | ferrowell-half-size-18-gauge-18in-x-13in-aluminum-sheet-pan-413985 | /f/e/413985\_main.jpg | Default Category/Bakeware/Sheet Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |   |   | 8.29 | 7.29 | 2026-11-01 | 2026-11-30 |
| 414263 | 1 | 4 | Ferrowell Half Size 19 Gauge 18" x 13" Aluminum Sheet Pan | Ferrowell | &lt;p&gt;Wire-in-rim aluminum sheet pan, 19 gauge, 18" x 13". Fits standard bun pan racks.&lt;/p&gt; | ferrowell-half-size-19-gauge-18in-x-13in-aluminum-sheet-pan-414263 | /f/e/414263\_main.jpg | Default Category/Bakeware/Sheet Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |   |   | 6.79 |   |   |   |
| 414278 | 1 | 4 | Ferrowell Quarter Size 18 Gauge 9 1/2" x 13" Aluminum Sheet Pan | Ferrowell | &lt;p&gt;Wire-in-rim aluminum sheet pan, 18 gauge, 9 1/2" x 13".&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Fits standard bun pan racks.&lt;/li&gt;&lt;/ul&gt; | ferrowell-quarter-size-18-gauge-9-1-2in-x-13in-aluminum-sheet-pan-414278 | /f/e/414278\_main.jpg | Default Category/Bakeware/Sheet Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |   |   | 5.99 |   |   |   |
| 414465 | 1 | 4 | Ferrowell Full Size 18 Gauge 18" x 26" Aluminum Sheet Pan - 12/Case | Ferrowell | &lt;p&gt;Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 26". Fits standard bun pan racks.&lt;/p&gt; | ferrowell-full-size-18-gauge-18in-x-26in-aluminum-sheet-pan-12-case-414465 | /f/e/414465\_main.jpg | Default Category/Bakeware/Sheet Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |   |   | 159.99 |   |   |   |
| 414766 | 1 | 4 | Ferrowell Half Size 18 Gauge 18" x 13" Aluminum Sheet Pan - 12/Case | Ferrowell | &lt;p&gt;Wire-in-rim aluminum sheet pan, 18 gauge, 18" x 13".&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Fits standard bun pan racks.&lt;/li&gt;&lt;/ul&gt; | ferrowell-half-size-18-gauge-18in-x-13in-aluminum-sheet-pan-12-case-414766 | /f/e/414766\_main.jpg | Default Category/Bakeware/Sheet Pans | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Cookware &amp; Bakeware &gt; Bakeware &gt; Baking &amp; Cookie Sheets |   |   | 87.99 |   |   |   |
| 414804 | 1 | 4 | Solano China 6 1/4" Bright White Wide Rim Porcelain Plate - 36/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 36 per case.&lt;/p&gt; | solano-china-6-1-4in-bright-white-wide-rim-porcelain-plate-36-case-414804 | /s/o/414804\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 74.99 |   |   |   |
| 414885 | 1 | 4 | Solano China 9" Bright White Wide Rim Porcelain Plate - 24/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 24 per case.&lt;/p&gt; | solano-china-9in-bright-white-wide-rim-porcelain-plate-24-case-414885 | /s/o/414885\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 83.99 |   |   |   |
| 415250 | 1 | 4 | Solano China 10 1/4" Bright White Wide Rim Porcelain Plate - 12/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case.&lt;/p&gt; | solano-china-10-1-4in-bright-white-wide-rim-porcelain-plate-12-case-415250 | /s/o/415250\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 61.99 | 54.99 | 2026-11-20 | 2026-11-30 |
| 415379 | 1 | 4 | Solano China 12" Bright White Wide Rim Porcelain Plate - 12/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case.&lt;/p&gt; | solano-china-12in-bright-white-wide-rim-porcelain-plate-12-case-415379 | /s/o/415379\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 86.49 |   |   |   |
| 415727 | 1 | 4 | Solano China 10 1/4" Ivory Narrow Rim Porcelain Plate - 12/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case.&lt;/p&gt; | solano-china-10-1-4in-ivory-narrow-rim-porcelain-plate-12-case-415727 | /s/o/415727\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 57.49 |   |   |   |
| 415792 | 1 | 4 | Solano China 11 3/4" Matte Black Coupe Porcelain Plate - 12/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 12 per case.&lt;/p&gt; | solano-china-11-3-4in-matte-black-coupe-porcelain-plate-12-case-415792 | /s/o/415792\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 102.99 |   |   |   |
| 416042 | 1 | 4 | Solano China 9" Matte Black Coupe Porcelain Plate - 24/Case | Solano China | &lt;p&gt;Fully vitrified porcelain with a rolled edge. Microwave, oven and dishwasher safe. Packed 24 per case.&lt;/p&gt; | solano-china-9in-matte-black-coupe-porcelain-plate-24-case-416042 | /s/o/416042\_main.jpg | Default Category/Dinnerware/Plates | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Plates |   |   | 118.99 |   |   |   |
| 416501 | 1 | 4 | Solano China 8 oz. Bright White Porcelain Bouillon Bowl - 36/Case | Solano China | &lt;p&gt;Deep well keeps soups and pasta hot to the table. 8 oz. capacity, 36 per case.&lt;/p&gt; | solano-china-8-oz-bright-white-porcelain-bouillon-bowl-36-case-416501 | /s/o/416501\_main.jpg | Default Category/Dinnerware/Bowls | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Bowls |   |   | 88.99 |   |   |   |
| 416630 | 1 | 4 | Solano China 15 oz. Bright White Porcelain Nappie Bowl - 36/Case | Solano China | &lt;p&gt;Deep well keeps soups and pasta hot to the table. 15 oz. capacity, 36 per case.&lt;/p&gt; | solano-china-15-oz-bright-white-porcelain-nappie-bowl-36-case-416630 | /s/o/416630\_main.jpg | Default Category/Dinnerware/Bowls | Home &amp; Garden &gt; Kitchen &amp; Dining &gt; Tableware &gt; Dinnerware &gt; Bowls |   |   | 112.99 |   |   |   |

… (105 more rows in the original file)
