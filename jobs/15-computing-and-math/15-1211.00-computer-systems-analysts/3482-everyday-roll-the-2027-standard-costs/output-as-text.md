# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2027\_Standard\_Cost\_Roll.xlsx

[Open the file](output/2027_Standard_Cost_Roll.xlsx) · Excel workbook, 207 KB

**Sheet: Start Here**

| 2027 Standard Cost Roll |   |   |   |
|---|---|---|---|
| Cost set STD2027, effective January 1, 2027   \|   On-hand as of 12/10/2026 |   |   |   |
| All 15 checks OK |   |   |   |
| Where to change things (yellow tabs, yellow cells) |   |   |   |
| L&amp;I rate, when the notice comes | Rates, E16:E20 | Estimate today: the 2026 factor |   |
| Wages and payroll burden | Rates, C16:C20 and B14 |   |   |
| Overhead budget and hours | Rates, B25:F31 and B33:F33 |   |   |
| Freight-in % | Rates, C39:C44 |   |   |
| Vendor prices | Vendor Prices, column E | Orange "Last PO" rows have no 2027 quote yet |   |
| Outside processing prices | Outside Proc, column D |   |   |
| On-hand balances | On Hand, columns A to F | Clear A:F, paste the export at A1, change the date in I1 |   |
| Dealer net prices | Item Master, column K | Try a price here and the Margin tab follows |   |
| Results with the inputs as they stand now |   |   |   |
| Report | Tab | Amount | Note |
| Finished goods under target margin | Margin | 5 | of 23 active or new finished goods |
| Items rolled | Cost Roll | 85 | 3 inactive items left at their current standard |
| Movers | Movers | 22 | moved 8% or more |
| Revaluation 1310 Raw Materials | Revaluation | 8504.5 |   |
| Revaluation 1320 Subassemblies | Revaluation | 1549.06 |   |
| Revaluation 1330 Finished Goods | Revaluation | 8575.34 |   |
| Revaluation, total (other side 5190) | Revaluation | 18628.9 | Positive = debit inventory, credit 5190 |
| Load file trailer total | Load File | 1014.77 | Trailers match: the delivered file is current. |
| Still open |   |   |   |
| L&amp;I is the 2026 factor on all five work centers until the 2027 rate notice comes. |   |   |   |
| 5 items are priced at last PO because there is no 2027 quote. They are orange on Vendor Prices. |   |   |   |
| The revaluation uses balances as of 12/10/2026. Paste the 12/31 balances before booking. |   |   |   |
| How it was rolled |   |   |   |
| FIN-012 Rev D throughout. BOMs taken as exported; only lines in effect on the effective date count. |   |   |   |
| BK-310 gets a content label on 03/01/2027 (ECN-0335, about \$0.02). It is after January 1, so it is not in this standard. |   |   |   |
| "Finished goods" on the Margin tab means every active or new item in GL 1330, so harnesses and replacement parts are in. |   |   |   |
| Grey tabs are the workings: BOM, Routing, Purchased Calc, Drivers, Part Effects, Checks. Change numbers there if you need to, but do not sort, insert or delete rows. |   |   |   |

**Sheet: Rates**

| Rates and settings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells are inputs. Everything else in the workbook follows them. |   |   |   |   |   |   |
| Settings |   |   |   |   |   |   |
| Cost set | STD2027 | Goes in the load file header |   |   |   |   |
| Effective date of new standards | 2027-01-01 | BOM lines in effect on this date are used |   |   |   |   |
| BOM date behind the current standards | 2026-01-01 | Only used to show what moved because of a BOM change |   |   |   |   |
| Movers list threshold | 0.08 | FIN-012 section 5 |   |   |   |   |
| Target margin | 0.35 | Margin tab flag |   |   |   |   |
| Price rounds up to the next | 0.25 | Margin tab |   |   |   |   |
| Labor rates |   |   |   |   |   |   |
| Payroll burden % of wage (taxes, PFML, health, PTO) | 0.248 |   |   |   |   |   |
| Work center | Name | Avg base wage \$/hr | Burden \$/hr | L&amp;I \$/hr  (estimate: 2026 factor) | 2027 loaded rate \$/hr | 2026 loaded rate \$/hr (in current stds) |
| CUT | Cutting | 22.4 | 5.5552 | 1.06 | 29.02 | 28.06 |
| SEW1 | Sewing - light | 20.85 | 5.1708 | 0.91 | 26.93 | 26.02 |
| SEW2 | Sewing - heavy / walking foot | 22.1 | 5.4808 | 0.91 | 28.49 | 27.45 |
| HDW | Hardware set &amp; rivet | 21.3 | 5.2824 | 1.38 | 27.96 | 26.98 |
| ASM | Assembly, inspect &amp; pack | 19.95 | 4.9476 | 0.97 | 25.87 | 25.04 |
| When the 2027 L&amp;I rate notice comes, change E16:E20. Wages are the work center averages with the January increase in. |   |   |   |   |   |   |
| Shop overhead budget |   |   |   |   |   |   |
| Budget line | CUT | SEW1 | SEW2 | HDW | ASM | Total |
| Building lease &amp; property tax | 21600 | 21400 | 38200 | 12400 | 26000 | 119600 |
| Utilities | 5200 | 7900 | 14300 | 4100 | 4600 | 36100 |
| Equipment depreciation | 26800 | 17600 | 41900 | 14200 | 3800 | 104300 |
| Repairs, needles &amp; dies | 14900 | 16300 | 36400 | 11800 | 2100 | 81500 |
| Supervision &amp; QC | 15200 | 49800 | 80300 | 11900 | 28700 | 185900 |
| Shop supplies &amp; safety | 3900 | 9100 | 15200 | 4900 | 9400 | 42500 |
| Liability &amp; property insurance | 5600 | 10700 | 19800 | 4000 | 6500 | 46600 |
| Total overhead \$ | 93200 | 132800 | 246100 | 63300 | 81100 | 616500 |
| Planned direct labor hours | 4300 | 9200 | 14600 | 3800 | 6100 | 38000 |
| 2027 overhead rate \$/DLH | 21.67 | 14.43 | 16.86 | 16.66 | 13.3 |   |
| 2026 overhead rate \$/DLH (in current stds) | 20.35 | 13.9 | 16.45 | 15.8 | 12.6 |   |
| Freight-in % by commodity code |   |   |   |   |   |   |
| Comm code | Commodity | 2027 % | 2026 % (in current stds) |   |   |   |
| FAB | Fabric &amp; foam | 0.045 | 0.04 |   |   |   |
| WEB | Webbing, tape, cordage | 0.03 | 0.03 |   |   |   |
| HDW | Hardware | 0.02 | 0.02 |   |   |   |
| SHL | Bucket shells | 0.075 | 0.065 |   |   |   |
| THD | Thread | 0 | 0 |   |   |   |
| PKG | Labels &amp; packaging | 0 | 0 |   |   |   |
| FOB origin quotes only. Delivered prices get none. |   |   |   |   |   |   |

**Sheet: Vendor Prices**

| 2027 vendor prices for cost roll |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Aisha Pruitt, Purchasing - updated 12/09/26. Same columns as her file, so a new version can be pasted straight over A5:K51. |   |   |   |   |   |   |   |   |   |   |
| Price is per the unit in the PER column. Priced at our normal order quantity. Change the yellow cells. If the quote is in a different unit, change Per as well. |   |   |   |   |   |   |   |   |   |   |
| Our item | Description | Vendor | Vendor part no. | 2027 price | Per | Freight terms | Basis | Quote / PO ref | Ref date | Notes |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | Cascade Duck &amp; Textile Co. | C650-19 | 1021 | RL | FOB origin | Quote | Q5525 | 2026-10-08 | Cotton up again. Holds through 6/30. |
| F-1012 | DUCK 10 OZ NATURAL 60IN | Cascade Duck &amp; Textile Co. | C954-95 | 548 | RL | FOB origin | Quote | Q5525 | 2026-10-08 |   |
| F-1020 | NYLON 1000D BLK PU COATED 60IN | Cascade Duck &amp; Textile Co. | C638-22 | 449 | RL | FOB origin | Quote | Q5525 | 2026-10-08 |   |
| F-1024 | PACKCLOTH 420D GREEN 60IN | Cascade Duck &amp; Textile Co. | C986-42 | 4.35 | YD | FOB origin | Quote | Q5525 | 2026-10-08 | They quote by the yard now |
| F-1030 | VINYL CTD POLY 18 OZ WHITE 61IN | Cascade Duck &amp; Textile Co. | C267-72 | 346.5 | RL | FOB origin | Quote | Q5525 | 2026-10-08 |   |
| F-1032 | PVC MESH 70PCT BLK 72IN | Cascade Duck &amp; Textile Co. | C192-96 | 5.38 | YD | FOB origin | Quote | Q5525 | 2026-10-08 | Quoted by the yard |
| F-1036 | RADIANT REFL WOVEN 72IN | Cascade Duck &amp; Textile Co. | C418-31 | 596 | RL | FOB origin | Quote | Q5525 | 2026-10-08 |   |
| F-1042 | FLANNEL COTTON LINER 60IN | Cascade Duck &amp; Textile Co. | C912-66 | 361 | RL | FOB origin | Quote | Q5525 | 2026-10-08 |   |
| F-1046 | FELT PAD ABSORBENT WHT 72IN | Cascade Duck &amp; Textile Co. | C334-46 | 214 | RL | FOB origin | Quote | Q5525 | 2026-10-08 | New for CV-710. First 2 rolls due late Jan |
| F-1040 | FOAM CLOSED CELL 3/8 X 54IN | Columbia Die &amp; Foam | C168-98 | 389 | RL | Delivered | Quote | Q9232 | 2026-11-04 |   |
| W-1110 | WEB 2IN POLYPRO BLK | Puget Webbing &amp; Trim | P338-34 | 42.75 | RL | FOB origin | Contract | 2027 blanket | 2026-11-09 |   |
| W-1112 | WEB 2IN COTTON NATURAL | Puget Webbing &amp; Trim | P300-45 | 84.5 | RL | FOB origin | Contract | 2027 blanket | 2026-11-09 | Last buy, harness going to polypro |
| W-1114 | WEB 1-1/2IN POLYESTER BLK | Puget Webbing &amp; Trim | P753-25 | 46.5 | RL | FOB origin | Contract | 2027 blanket | 2026-11-09 |   |
| W-1116 | WEB 1IN POLYPRO BLK | Puget Webbing &amp; Trim | P752-37 | 22 | RL | FOB origin | Contract | 2027 blanket | 2026-11-09 |   |
| W-1120 | BINDING TAPE 1-1/4IN POLY | Puget Webbing &amp; Trim | P703-33 | 27.5 | RL | FOB origin | Contract | 2027 blanket | 2026-11-09 |   |
| W-1122 | BINDING VINYL 1IN WHT | Puget Webbing &amp; Trim | P590-49 | 27.8 | RL | FOB origin | Contract | 2027 blanket | 2026-11-09 |   |
| W-1130 | ROPE BRAIDED POLY 1/4IN | Puget Webbing &amp; Trim | P569-26 | 88 | SP | FOB origin | Quote | Q7199 | 2026-11-09 |   |
| W-1132 | SHOCK CORD 1/4IN BLK | Puget Webbing &amp; Trim | P551-69 | 70 | SP | FOB origin | Last PO | PO 26557 | 2026-10-17 | No 2027 quote back, PO price from Oct |
| H-1210 | D-RING 2IN WELDED NI | Inland Fastener Supply | I498-56 | 40.8 | C | Delivered | Quote | Q6500 | 2026-11-22 | Steel |
| H-1212 | D-RING 1-1/2IN WELDED NI | Inland Fastener Supply | I379-35 | 30.8 | C | Delivered | Quote | Q6500 | 2026-11-22 | Steel |
| H-1214 | SLIDE TRI-GLIDE 2IN STEEL | Inland Fastener Supply | I344-85 | 23.1 | C | Delivered | Quote | Q6500 | 2026-11-22 | Steel |
| H-1216 | LADDER LOCK 1-1/2IN ACETAL | Inland Fastener Supply | I638-72 | 11 | C | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1218 | SNAP HOOK 2IN WEB ZN | Inland Fastener Supply | I613-94 | 124 | C | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1220 | ROPE HOOK FORMED WIRE | Inland Fastener Supply | I778-88 | 36.5 | C | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1222 | CROSS PATCH LEATHER 4IN | Inland Fastener Supply | I508-49 | 1.08 | EA | FOB origin | Last PO | PO 26483 | 2026-10-16 | No 2027 quote back |
| H-1230 | GROMMET #2 BRASS W/WASHER | Inland Fastener Supply | I239-13 | 13.35 | GR | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1232 | GROMMET #4 BRASS W/WASHER | Inland Fastener Supply | I176-95 | 21.1 | GR | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1240 | RIVET TUBULAR 3/8 STL | Inland Fastener Supply | I908-47 | 33.2 | M | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1242 | RIVET BURR | Inland Fastener Supply | I499-96 | 12.6 | M | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1244 | SNAP BUTTON SET LINE 24 | Inland Fastener Supply | I396-71 | 23.2 | GR | Delivered | Quote | Q6500 | 2026-11-22 |   |
| H-1250 | RIM HOOP WIRE 3/16 OVAL BAG | Inland Fastener Supply | I255-98 | 1.52 | EA | FOB origin | Quote | Q6500 | 2026-11-22 | New tooling at their end |
| H-1260 | BUCKET SHELL POLY 1/2 BU | Ellis Molded Products | E956-76 | 8.1 | EA | FOB origin | Quote | Q6076 | 2026-11-22 |   |
| H-1264 | BUCKET SHELL POLY CHERRY 20 LB | Ellis Molded Products | E530-83 | 5.7 | EA | FOB origin | Quote | Q6076 | 2026-11-22 |   |
| H-1266 | RIM GUARD VINYL TUBE SPLIT | Ellis Molded Products | E421-32 | 46.5 | RL | FOB origin | Quote | Q6076 | 2026-11-22 |   |
| H-1270 | HOLSTER LINER MOLDED | Ellis Molded Products | E523-16 | 0.9 | EA | FOB origin | Last PO | PO 26442 | 2026-10-18 | No 2027 quote back |
| H-1262 | BUCKET SHELL GALV 1/2 BU | Yakima Sheet Metal Forming | Y245-16 | 15.2 | EA | FOB origin | Quote | Q7133 | 2026-11-07 | Steel. Ellis has no galv, so no second source yet |
| T-1310 | THREAD T-90 BND NYL NAT 16OZ | Rainier Thread Co. | R563-24 | 20.1 | CN | Delivered | Quote | Q6813 | 2026-11-13 |   |
| T-1312 | THREAD T-135 BND NYL NAT 16OZ | Rainier Thread Co. | R643-49 | 21.8 | CN | Delivered | Quote | Q6813 | 2026-11-13 |   |
| T-1314 | THREAD T-69 BND NYL BLK 16OZ | Rainier Thread Co. | R351-30 | 19.4 | CN | Delivered | Quote | Q6813 | 2026-11-13 |   |
| K-1410 | LABEL WOVEN LOGO 2X3 | Tri-Valley Carton &amp; Label | T897-80 | 70 | M | Delivered | Last PO | PO 26417 | 2026-10-08 | Still on the 2026 run |
| K-1412 | LABEL CONTENT/SIZE | Tri-Valley Carton &amp; Label | T602-49 | 24 | M | Delivered | Last PO | PO 26504 | 2026-10-21 | Still on the 2026 run |
| K-1414 | HANGTAG 4/C W/BARCODE | Tri-Valley Carton &amp; Label | T715-21 | 94 | M | Delivered | Quote | Q6412 | 2026-11-24 |   |
| K-1420 | POLYBAG 14X20 2MIL | Tri-Valley Carton &amp; Label | T297-28 | 78 | M | Delivered | Quote | Q6412 | 2026-11-24 |   |
| K-1430 | CARTON 24X16X16 200# | Tri-Valley Carton &amp; Label | T958-39 | 51.25 | BD | Delivered | Quote | Q6412 | 2026-11-24 |   |
| K-1432 | CARTON 20X20X20 200# | Tri-Valley Carton &amp; Label | T489-77 | 46.2 | BD | Delivered | Quote | Q6412 | 2026-11-24 |   |
| K-1434 | CARTON 18X12X8 200# | Tri-Valley Carton &amp; Label | T362-77 | 24.75 | BD | Delivered | Quote | Q6412 | 2026-11-24 |   |

**Sheet: Outside Proc**

| Outside processing 2027 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| We drop off and pick up, no freight. Die cut is per pair of pads. |   |   |   |   |   |   |   |
| OSP code | Description | Vendor | 2027 price | Per | 2026 price | Basis | Ref date |
| OSP-P1 | SCREEN PRINT 1 COLOR 1 LOC | Sunnyside Screen Print | 0.68 | EA | 0.62 | Quote | 2026-11-23 |
| OSP-P2 | SCREEN PRINT 2 COLOR 1 LOC | Sunnyside Screen Print | 1.1 | EA | 0.98 | Quote | 2026-11-23 |
| OSP-DC | DIE CUT FOAM PAD PR | Columbia Die &amp; Foam | 0.45 | EA | 0.44 | Quote | 2026-11-04 |

**Sheet: On Hand**

| ITEM | DESCRIPTION | LOCATION | QTY\_ON\_HAND | UM | LAST\_COUNT | Balances as of | 2026-12-10 |
|---|---|---|---|---|---|---|---|
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | CONS-WEN | 24 | EA | 2026-11-17 |   |   |
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | FG-1 | 515 | EA | 2026-10-21 | To load the 12/31 balances: |   |
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | FG-2 | 97 | EA | 2026-11-28 | 1. Clear columns A to F on this tab. |   |
| BK-310 | BUCKET POLY 1/2 BU PADDED HARNESS | FG-1 | 190 | EA | 2026-06-05 | 2. Paste the MillTrack export at A1, headings included. |   |
| BK-310 | BUCKET POLY 1/2 BU PADDED HARNESS | FG-2 | 84 | EA | 2026-11-25 | 3. Change the date in I1. |   |
| BK-320 | BUCKET GALV 1/2 BU STD HARNESS | FG-1 | 388 | EA | 2026-06-27 | 4. Look at the Checks tab. It catches unknown items, |   |
| BK-325 | BUCKET GALV 1/2 BU PADDED HARNESS | FG-1 | 131 | EA | 2026-11-18 | quantities pasted as text and leftover rows. |   |
| BK-330 | BUCKET POLY CHERRY 20 LB | CONS-WEN | 24 | EA | 2026-06-08 |   |   |
| BK-330 | BUCKET POLY CHERRY 20 LB | FG-1 | 304 | EA | 2026-06-27 |   |   |
| BK-330 | BUCKET POLY CHERRY 20 LB | FG-2 | 98 | EA | 2026-09-12 |   |   |
| CK-100 | CUT KIT PB-100 | SUB | 240 | EA | 2026-06-11 |   |   |
| CK-110 | CUT KIT PB-110 | SUB | 96 | EA | 2026-10-21 |   |   |
| CK-120 | CUT KIT PB-120 LINED | FLOOR | 14 | EA | 2026-09-09 |   |   |
| CK-120 | CUT KIT PB-120 LINED | SUB | 104 | EA | 2026-09-26 |   |   |
| CK-200 | CUT KIT PB-200 | FLOOR | 36 | EA | 2026-11-21 |   |   |
| CK-200 | CUT KIT PB-200 | SUB | 150 | EA | 2026-10-10 |   |   |
| CK-220 | STRAP PAD DIE CUT PR | SUB | 430 | EA | 2026-11-27 |   |   |
| CK-250 | CUT DROP CHUTE 1/2 BU | SUB | 388 | EA | 2026-10-05 |   |   |
| CK-254 | CUT DROP CHUTE CHERRY | FLOOR | 52 | EA | 2026-11-20 |   |   |
| CK-254 | CUT DROP CHUTE CHERRY | SUB | 153 | EA | 2026-11-14 |   |   |
| CK-600 | CUT KIT PC-600 APRON | SUB | 84 | EA | 2026-10-14 |   |   |
| CK-700 | CUT PANEL BIN COVER 4X4 | SUB | 60 | EA | 2026-11-13 |   |   |
| CV-700 | BIN COVER 4X4 VENTED MESH | FG-1 | 116 | EA | 2026-09-27 |   |   |
| CV-700 | BIN COVER 4X4 VENTED MESH | FG-2 | 38 | EA | 2026-11-24 |   |   |
| CV-705 | BIN COVER 4X4 VINYL SOLID | FG-1 | 76 | EA | 2026-06-04 |   |   |
| CV-705 | BIN COVER 4X4 VINYL SOLID | FG-2 | 16 | EA | 2026-11-06 |   |   |
| CV-720 | TRAILER TARP 8X12 MESH | FG-1 | 23 | EA | 2026-09-20 |   |   |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | RM-A | 1502 | YD | 2026-06-21 |   |   |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | RM-B | 338 | YD | 2026-06-07 |   |   |
| F-1012 | DUCK 10 OZ NATURAL 60IN | RM-A | 960 | YD | 2026-10-12 |   |   |
| F-1014 | DUCK 10 OZ DK GREEN 60IN \*USE F-1012\* | RM-A | 62 | YD | 2026-11-22 |   |   |
| F-1020 | NYLON 1000D BLK PU COATED 60IN | RM-A | 498 | YD | 2026-10-12 |   |   |
| F-1020 | NYLON 1000D BLK PU COATED 60IN | RM-B | 87 | YD | 2026-10-17 |   |   |
| F-1024 | PACKCLOTH 420D GREEN 60IN | RM-A | 410 | YD | 2026-09-01 |   |   |
| F-1030 | VINYL CTD POLY 18 OZ WHITE 61IN | RM-A | 251 | YD | 2026-06-17 |   |   |
| F-1030 | VINYL CTD POLY 18 OZ WHITE 61IN | RM-B | 114 | YD | 2026-06-08 |   |   |
| F-1032 | PVC MESH 70PCT BLK 72IN | RM-A | 720 | YD | 2026-06-13 |   |   |
| F-1040 | FOAM CLOSED CELL 3/8 X 54IN | RM-A | 110 | YD | 2026-09-06 |   |   |
| F-1040 | FOAM CLOSED CELL 3/8 X 54IN | RM-B | 35 | YD | 2026-06-23 |   |   |
| F-1042 | FLANNEL COTTON LINER 60IN | RM-A | 185 | YD | 2026-11-12 |   |   |
| F-1042 | FLANNEL COTTON LINER 60IN | RM-B | 45 | YD | 2026-06-17 |   |   |
| H-1210 | D-RING 2IN WELDED NI | TRIM | 6420 | EA | 2026-11-16 |   |   |
| H-1212 | D-RING 1-1/2IN WELDED NI | TRIM | 2310 | EA | 2026-10-22 |   |   |
| H-1214 | SLIDE TRI-GLIDE 2IN STEEL | TRIM | 5880 | EA | 2026-09-15 |   |   |
| H-1216 | LADDER LOCK 1-1/2IN ACETAL | FLOOR | 1149 | EA | 2026-11-23 |   |   |
| H-1216 | LADDER LOCK 1-1/2IN ACETAL | TRIM | 2491 | EA | 2026-10-11 |   |   |
| H-1218 | SNAP HOOK 2IN WEB ZN | TRIM | 3275 | EA | 2026-10-17 |   |   |
| H-1220 | ROPE HOOK FORMED WIRE | FLOOR | 1362 | EA | 2026-10-14 |   |   |
| H-1220 | ROPE HOOK FORMED WIRE | TRIM | 3788 | EA | 2026-06-05 |   |   |
| H-1222 | CROSS PATCH LEATHER 4IN | FLOOR | 198 | EA | 2026-10-25 |   |   |
| H-1222 | CROSS PATCH LEATHER 4IN | TRIM | 1282 | EA | 2026-11-02 |   |   |
| H-1230 | GROMMET #2 BRASS W/WASHER | FLOOR | 1810 | EA | 2026-09-19 |   |   |
| H-1230 | GROMMET #2 BRASS W/WASHER | TRIM | 7406 | EA | 2026-06-13 |   |   |
| H-1232 | GROMMET #4 BRASS W/WASHER | TRIM | 14050 | EA | 2026-10-21 |   |   |
| H-1240 | RIVET TUBULAR 3/8 STL | TRIM | 46800 | EA | 2026-09-01 |   |   |
| H-1242 | RIVET BURR | TRIM | 51200 | EA | 2026-09-01 |   |   |
| H-1244 | SNAP BUTTON SET LINE 24 | TRIM | 2736 | EA | 2026-06-14 |   |   |
| H-1250 | RIM HOOP WIRE 3/16 OVAL BAG | TRIM | 1120 | EA | 2026-11-26 |   |   |
| H-1260 | BUCKET SHELL POLY 1/2 BU | FLOOR | 236 | EA | 2026-11-20 |   |   |

… (65 more rows in the original file)

**Sheet: Item Master**

| ITEM | DESCRIPTION | TYPE | STATUS | COMM\_CODE | PROD\_LINE | GL\_INV\_ACCT | STK\_UM | BUY\_UM | BUY\_CONV | DLR\_NET | CUR\_MATL | CUR\_LABOR | CUR\_OVHD | CUR\_OUTSD | CUR\_TOTAL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | M | A |   | BUCKET | 1330 | EA |   |   | 67 | 24.2948 | 10.3327 | 6.0912 | 0 | 40.7187 |
| BK-310 | BUCKET POLY 1/2 BU PADDED HARNESS | M | A |   | BUCKET | 1330 | EA |   |   | 78.5 | 26.8102 | 12.5213 | 7.3127 | 0.449 | 47.0932 |
| BK-320 | BUCKET GALV 1/2 BU STD HARNESS | M | A |   | BUCKET | 1330 | EA |   |   | 76 | 29.0818 | 10.844 | 6.3893 | 0 | 46.3151 |
| BK-325 | BUCKET GALV 1/2 BU PADDED HARNESS | M | A |   | BUCKET | 1330 | EA |   |   | 86.5 | 31.5972 | 13.1739 | 7.6908 | 0.449 | 52.9109 |
| BK-330 | BUCKET POLY CHERRY 20 LB | M | A |   | BUCKET | 1330 | EA |   |   | 42.5 | 13.8767 | 6.9493 | 3.8811 | 0.2245 | 24.9316 |
| CK-100 | CUT KIT PB-100 | M | A |   |   | 1320 | EA |   |   |   | 11.1563 | 1.4848 | 1.0769 | 0 | 13.718 |
| CK-110 | CUT KIT PB-110 | M | A |   |   | 1320 | EA |   |   |   | 13.8077 | 1.7304 | 1.2549 | 0 | 16.793 |
| CK-120 | CUT KIT PB-120 LINED | M | A |   |   | 1320 | EA |   |   |   | 13.4421 | 2.0889 | 1.5149 | 0 | 17.0459 |
| CK-150 | CUT KIT PB-150 | M | I |   |   | 1320 | EA |   |   |   | 7.2214 | 1.6302 | 1.1986 | 0 | 10.0502 |
| CK-200 | CUT KIT PB-200 | M | A |   |   | 1320 | EA |   |   |   | 5.3058 | 1.2978 | 0.9412 | 0 | 7.5448 |
| CK-220 | STRAP PAD DIE CUT PR | M | A |   |   | 1320 | EA |   |   |   | 0.93 | 0.1294 | 0.0651 | 0.44 | 1.5645 |
| CK-250 | CUT DROP CHUTE 1/2 BU | M | A |   |   | 1320 | EA |   |   |   | 4.7923 | 0.7249 | 0.5257 | 0 | 6.0429 |
| CK-254 | CUT DROP CHUTE CHERRY | M | A |   |   | 1320 | EA |   |   |   | 2.1807 | 0.6781 | 0.4918 | 0 | 3.3506 |
| CK-600 | CUT KIT PC-600 APRON | M | A |   |   | 1320 | EA |   |   |   | 6.0736 | 1.0756 | 0.7801 | 0 | 7.9293 |
| CK-700 | CUT PANEL BIN COVER 4X4 | M | A |   |   | 1320 | EA |   |   |   | 8.6802 | 1.9642 | 1.4245 | 0 | 12.0689 |
| CV-700 | BIN COVER 4X4 VENTED MESH | M | A |   | COVER | 1330 | EA |   |   | 49.5 | 16.6993 | 8.5997 | 5.2977 | 0 | 30.5967 |
| CV-705 | BIN COVER 4X4 VINYL SOLID | M | A |   | COVER | 1330 | EA |   |   | 48.5 | 16.996 | 7.1655 | 4.4388 | 0 | 28.6003 |
| CV-710 | BIN COVER 4X4 CHERRY COOL PAD | M | N |   | COVER | 1330 | EA |   |   | 62 | 0 | 0 | 0 | 0 | 0 |
| CV-720 | TRAILER TARP 8X12 MESH | M | A |   | COVER | 1330 | EA |   |   | 209 | 49.7964 | 44.8705 | 27.6482 | 0 | 122.315 |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | P | A | FAB |   | 1310 | YD | RL | 100 |   | 9.4848 | 0 | 0 | 0 | 9.4848 |
| F-1012 | DUCK 10 OZ NATURAL 60IN | P | A | FAB |   | 1310 | YD | RL | 100 |   | 5.1792 | 0 | 0 | 0 | 5.1792 |
| F-1014 | DUCK 10 OZ DK GREEN 60IN \*USE F-1012\* | P | I | FAB |   | 1310 | YD | RL | 100 |   | 5.3812 | 0 | 0 | 0 | 5.3812 |
| F-1020 | NYLON 1000D BLK PU COATED 60IN | P | A | FAB |   | 1310 | YD | RL | 50 |   | 9.1104 | 0 | 0 | 0 | 9.1104 |
| F-1024 | PACKCLOTH 420D GREEN 60IN | P | A | FAB |   | 1310 | YD | RL | 100 |   | 4.3784 | 0 | 0 | 0 | 4.3784 |
| F-1030 | VINYL CTD POLY 18 OZ WHITE 61IN | P | A | FAB |   | 1310 | YD | RL | 50 |   | 6.8432 | 0 | 0 | 0 | 6.8432 |
| F-1032 | PVC MESH 70PCT BLK 72IN | P | A | FAB |   | 1310 | YD | RL | 100 |   | 5.2624 | 0 | 0 | 0 | 5.2624 |
| F-1036 | RADIANT REFL WOVEN 72IN | P | A | FAB |   | 1310 | YD | RL | 125 |   | 4.8922 | 0 | 0 | 0 | 4.8922 |
| F-1040 | FOAM CLOSED CELL 3/8 X 54IN | P | A | FAB |   | 1310 | YD | RL | 50 |   | 7.44 | 0 | 0 | 0 | 7.44 |
| F-1042 | FLANNEL COTTON LINER 60IN | P | A | FAB |   | 1310 | YD | RL | 100 |   | 3.6192 | 0 | 0 | 0 | 3.6192 |
| F-1046 | FELT PAD ABSORBENT WHT 72IN | P | N | FAB |   | 1310 | YD | RL | 40 |   | 0 | 0 | 0 | 0 | 0 |
| H-1210 | D-RING 2IN WELDED NI | P | A | HDW |   | 1310 | EA | C | 100 |   | 0.364 | 0 | 0 | 0 | 0.364 |
| H-1212 | D-RING 1-1/2IN WELDED NI | P | A | HDW |   | 1310 | EA | C | 100 |   | 0.275 | 0 | 0 | 0 | 0.275 |
| H-1214 | SLIDE TRI-GLIDE 2IN STEEL | P | A | HDW |   | 1310 | EA | C | 100 |   | 0.204 | 0 | 0 | 0 | 0.204 |
| H-1216 | LADDER LOCK 1-1/2IN ACETAL | P | A | HDW |   | 1310 | EA | C | 100 |   | 0.108 | 0 | 0 | 0 | 0.108 |
| H-1218 | SNAP HOOK 2IN WEB ZN | P | A | HDW |   | 1310 | EA | C | 100 |   | 1.12 | 0 | 0 | 0 | 1.12 |
| H-1220 | ROPE HOOK FORMED WIRE | P | A | HDW |   | 1310 | EA | C | 100 |   | 0.33 | 0 | 0 | 0 | 0.33 |
| H-1222 | CROSS PATCH LEATHER 4IN | P | A | HDW |   | 1310 | EA | EA | 1 |   | 1.0404 | 0 | 0 | 0 | 1.0404 |
| H-1230 | GROMMET #2 BRASS W/WASHER | P | A | HDW |   | 1310 | EA | GR | 144 |   | 0.0861 | 0 | 0 | 0 | 0.0861 |
| H-1232 | GROMMET #4 BRASS W/WASHER | P | A | HDW |   | 1310 | EA | GR | 144 |   | 0.1361 | 0 | 0 | 0 | 0.1361 |
| H-1240 | RIVET TUBULAR 3/8 STL | P | A | HDW |   | 1310 | EA | M | 1000 |   | 0.0305 | 0 | 0 | 0 | 0.0305 |
| H-1242 | RIVET BURR | P | A | HDW |   | 1310 | EA | M | 1000 |   | 0.0118 | 0 | 0 | 0 | 0.0118 |
| H-1244 | SNAP BUTTON SET LINE 24 | P | A | HDW |   | 1310 | EA | GR | 144 |   | 0.1556 | 0 | 0 | 0 | 0.1556 |
| H-1250 | RIM HOOP WIRE 3/16 OVAL BAG | P | A | HDW |   | 1310 | EA | EA | 1 |   | 1.3362 | 0 | 0 | 0 | 1.3362 |
| H-1260 | BUCKET SHELL POLY 1/2 BU | P | A | SHL |   | 1310 | EA | EA | 1 |   | 8.3603 | 0 | 0 | 0 | 8.3603 |
| H-1262 | BUCKET SHELL GALV 1/2 BU | P | A | SHL |   | 1310 | EA | EA | 1 |   | 13.0995 | 0 | 0 | 0 | 13.0995 |
| H-1264 | BUCKET SHELL POLY CHERRY 20 LB | P | A | SHL |   | 1310 | EA | EA | 1 |   | 5.9108 | 0 | 0 | 0 | 5.9108 |
| H-1266 | RIM GUARD VINYL TUBE SPLIT | P | A | HDW |   | 1310 | FT | RL | 250 |   | 0.1836 | 0 | 0 | 0 | 0.1836 |
| H-1270 | HOLSTER LINER MOLDED | P | A | HDW |   | 1310 | EA | EA | 1 |   | 0.8976 | 0 | 0 | 0 | 0.8976 |
| HN-400 | HARNESS STD | M | A |   | HARNESS | 1330 | EA |   |   | 26 | 7.4486 | 4.6364 | 2.7621 | 0 | 14.8471 |
| HN-410 | HARNESS PADDED | M | A |   | HARNESS | 1330 | EA |   |   | 36.5 | 9.964 | 6.825 | 3.9836 | 0.449 | 21.2216 |
| HN-420 | HARNESS CHERRY SINGLE STRAP | M | A |   | HARNESS | 1330 | EA |   |   | 13.75 | 3.6428 | 2.3531 | 1.2442 | 0.2245 | 7.4646 |
| K-1410 | LABEL WOVEN LOGO 2X3 | P | A | PKG |   | 1310 | EA | M | 1000 |   | 0.068 | 0 | 0 | 0 | 0.068 |
| K-1412 | LABEL CONTENT/SIZE | P | A | PKG |   | 1310 | EA | M | 1000 |   | 0.024 | 0 | 0 | 0 | 0.024 |
| K-1414 | HANGTAG 4/C W/BARCODE | P | A | PKG |   | 1310 | EA | M | 1000 |   | 0.091 | 0 | 0 | 0 | 0.091 |
| K-1420 | POLYBAG 14X20 2MIL | P | A | PKG |   | 1310 | EA | M | 1000 |   | 0.074 | 0 | 0 | 0 | 0.074 |
| K-1430 | CARTON 24X16X16 200# | P | A | PKG |   | 1310 | EA | BD | 25 |   | 1.95 | 0 | 0 | 0 | 1.95 |
| K-1432 | CARTON 20X20X20 200# | P | A | PKG |   | 1310 | EA | BD | 20 |   | 2.2 | 0 | 0 | 0 | 2.2 |
| K-1434 | CARTON 18X12X8 200# | P | A | PKG |   | 1310 | EA | BD | 25 |   | 0.94 | 0 | 0 | 0 | 0.94 |
| PB-100 | PICKING BAG APPLE CANVAS STD | M | A |   | PICKBAG | 1330 | EA |   |   | 62.5 | 20.1613 | 10.1446 | 6.1826 | 0.62 | 37.1085 |

… (29 more rows and more columns in the original file)

**Sheet: Margin**

| Margin on finished goods at dealer net, new standards |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Under 35%: 5 of 23 finished goods |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin = (dealer net - new standard) / dealer net. Dealer net comes from column K of the Item Master tab; change a price there and this page follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Price needed = new standard / (1 - target), rounded up to the next quarter. Cost room = how far the standard can still rise at that price (at today's price if not flagged) before margin drops under target. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | At the dealer net price in the item master |   |   |   |   | Price that gets it back to target |   |   |   |   |
| Item | Description | Product line | Status | Dealer net | New standard | Margin \$ | Margin % | Flag | Price needed | Increase \$ | Increase % | Margin % at that price | Cost room left |
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | BUCKET | A | 67 | 42.2321 | 24.7679 | 0.3697 |   |   |   |   |   | 1.3179 |
| BK-310 | BUCKET POLY 1/2 BU PADDED HARNESS | BUCKET | A | 78.5 | 49.6628 | 28.8372 | 0.3674 |   |   |   |   |   | 1.3622 |
| BK-320 | BUCKET GALV 1/2 BU STD HARNESS | BUCKET | A | 76 | 50.7859 | 25.2141 | 0.3318 | UNDER 35% | 78.25 | 2.25 | 0.0296 | 0.351 | 0.0766 |
| BK-325 | BUCKET GALV 1/2 BU PADDED HARNESS | BUCKET | A | 86.5 | 58.4473 | 28.0527 | 0.3243 | UNDER 35% | 90 | 3.5 | 0.0405 | 0.3506 | 0.0527 |
| BK-330 | BUCKET POLY CHERRY 20 LB | BUCKET | A | 42.5 | 26.0864 | 16.4136 | 0.3862 |   |   |   |   |   | 1.5386 |
| CV-700 | BIN COVER 4X4 VENTED MESH | COVER | A | 49.5 | 33.1423 | 16.3577 | 0.3305 | UNDER 35% | 51 | 1.5 | 0.0303 | 0.3502 | 0.0077 |
| CV-705 | BIN COVER 4X4 VINYL SOLID | COVER | A | 48.5 | 29.95 | 18.55 | 0.3825 |   |   |   |   |   | 1.575 |
| CV-710 | BIN COVER 4X4 CHERRY COOL PAD | COVER | N | 62 | 39.6272 | 22.3728 | 0.3609 |   |   |   |   |   | 0.6728 |
| CV-720 | TRAILER TARP 8X12 MESH | COVER | A | 209 | 128.014 | 80.9859 | 0.3875 |   |   |   |   |   | 7.8359 |
| HN-400 | HARNESS STD | HARNESS | A | 26 | 14.8219 | 11.1781 | 0.4299 |   |   |   |   |   | 2.0781 |
| HN-410 | HARNESS PADDED | HARNESS | A | 36.5 | 22.2526 | 14.2474 | 0.3903 |   |   |   |   |   | 1.4724 |
| HN-420 | HARNESS CHERRY SINGLE STRAP | HARNESS | A | 13.75 | 7.7717 | 5.9783 | 0.4348 |   |   |   |   |   | 1.1658 |
| PB-100 | PICKING BAG APPLE CANVAS STD | PICKBAG | A | 62.5 | 39.0248 | 23.4752 | 0.3756 |   |   |   |   |   | 1.6002 |
| PB-110 | PICKING BAG APPLE CANVAS LARGE | PICKBAG | A | 77.5 | 50.6774 | 26.8226 | 0.3461 | UNDER 35% | 78 | 0.5 | 0.0065 | 0.3503 | 0.0226 |
| PB-120 | PICKING BAG PEAR LINED | PICKBAG | A | 84 | 54.1452 | 29.8548 | 0.3554 |   |   |   |   |   | 0.4548 |
| PB-200 | PICKING BAG CHERRY LT WT | PICKBAG | A | 46 | 27.3734 | 18.6266 | 0.4049 |   |   |   |   |   | 2.5266 |
| PC-600 | THINNING APRON 2 PKT | POUCH | A | 29.95 | 17.2038 | 12.7462 | 0.4256 |   |   |   |   |   | 2.2637 |
| PC-610 | CLIPPER HOLSTER | POUCH | A | 10.95 | 5.8117 | 5.1383 | 0.4693 |   |   |   |   |   | 1.3058 |
| PC-620 | TWINE POUCH HOPYARD | POUCH | A | 23.95 | 14.6549 | 9.2951 | 0.3881 |   |   |   |   |   | 0.9126 |
| PC-630 | TOOL POUCH 5 PKT | POUCH | A | 22.5 | 14.4962 | 8.0038 | 0.3557 |   |   |   |   |   | 0.1288 |
| RP-500 | REPL DROP CHUTE POLY 1/2 BU | PARTS | A | 21.5 | 14.0681 | 7.4319 | 0.3457 | UNDER 35% | 21.75 | 0.25 | 0.0116 | 0.3532 | 0.0694 |
| RP-510 | REPL DROP CHUTE CHERRY | PARTS | A | 13.95 | 8.1451 | 5.8049 | 0.4161 |   |   |   |   |   | 0.9224 |
| RP-520 | ROPE &amp; HOOK KIT 10 PK | PARTS | A | 28.5 | 17.5277 | 10.9723 | 0.385 |   |   |   |   |   | 0.9973 |
| PB-150 is inactive, so it is not shown. Harnesses and replacement parts are included: they are stocked in 1330 and carry a dealer price. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost Roll**

| 2027 standard cost roll: new against current |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost set STD2027, effective 01/01/2027. Grey rows are inactive: not rolled, they keep their current standard. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | New standard |   |   |   |   | Current standard |   |   |   |   | Change |
| Item | Description | Type | Status | GL acct | Material | Labor | Overhead | Outside | Total | Material | Labor | Overhead | Outside | Total | Material \$ |
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | M | A | 1330 | 25.1868 | 10.7081 | 6.3372 | 0 | 42.2321 | 24.2948 | 10.3327 | 6.0912 | 0 | 40.7187 | 0.892 |
| BK-310 | BUCKET POLY 1/2 BU PADDED HARNESS | M | A | 1330 | 28.6218 | 12.9736 | 7.6082 | 0.4592 | 49.6628 | 26.8102 | 12.5213 | 7.3127 | 0.449 | 47.0932 | 1.8116 |
| BK-320 | BUCKET GALV 1/2 BU STD HARNESS | M | A | 1330 | 32.8964 | 11.238 | 6.6515 | 0 | 50.7859 | 29.0818 | 10.844 | 6.3893 | 0 | 46.3151 | 3.8146 |
| BK-325 | BUCKET GALV 1/2 BU PADDED HARNESS | M | A | 1330 | 36.3314 | 13.6498 | 8.0069 | 0.4592 | 58.4473 | 31.5972 | 13.1739 | 7.6908 | 0.449 | 52.9109 | 4.7342 |
| BK-330 | BUCKET POLY CHERRY 20 LB | M | A | 1330 | 14.5951 | 7.1913 | 4.0704 | 0.2296 | 26.0864 | 13.8767 | 6.9493 | 3.8811 | 0.2245 | 24.9316 | 0.7184 |
| CK-100 | CUT KIT PB-100 | M | A | 1320 | 12.5138 | 1.5356 | 1.1467 | 0 | 15.1961 | 11.1563 | 1.4848 | 1.0769 | 0 | 13.718 | 1.3575 |
| CK-110 | CUT KIT PB-110 | M | A | 1320 | 15.49 | 1.7896 | 1.3363 | 0 | 18.6159 | 13.8077 | 1.7304 | 1.2549 | 0 | 16.793 | 1.6823 |
| CK-120 | CUT KIT PB-120 LINED | M | A | 1320 | 14.8964 | 2.1604 | 1.6132 | 0 | 18.67 | 13.4421 | 2.0889 | 1.5149 | 0 | 17.0459 | 1.4543 |
| CK-150 | CUT KIT PB-150 | M | I | 1320 | 7.2214 | 1.6302 | 1.1986 | 0 | 10.0502 | 7.2214 | 1.6302 | 1.1986 | 0 | 10.0502 | 0 |
| CK-200 | CUT KIT PB-200 | M | A | 1320 | 5.3593 | 1.3422 | 1.0022 | 0 | 7.7037 | 5.3058 | 1.2978 | 0.9412 | 0 | 7.5448 | 0.0535 |
| CK-220 | STRAP PAD DIE CUT PR | M | A | 1320 | 0.9725 | 0.1337 | 0.0687 | 0.45 | 1.6249 | 0.93 | 0.1294 | 0.0651 | 0.44 | 1.5645 | 0.0425 |
| CK-250 | CUT DROP CHUTE 1/2 BU | M | A | 1320 | 5.3909 | 0.7497 | 0.5598 | 0 | 6.7004 | 4.7923 | 0.7249 | 0.5257 | 0 | 6.0429 | 0.5986 |
| CK-254 | CUT DROP CHUTE CHERRY | M | A | 1320 | 2.4112 | 0.7013 | 0.5237 | 0 | 3.6362 | 2.1807 | 0.6781 | 0.4918 | 0 | 3.3506 | 0.2305 |
| CK-600 | CUT KIT PC-600 APRON | M | A | 1320 | 6.2561 | 1.1124 | 0.8307 | 0 | 8.1992 | 6.0736 | 1.0756 | 0.7801 | 0 | 7.9293 | 0.1825 |
| CK-700 | CUT PANEL BIN COVER 4X4 | M | A | 1320 | 9.2736 | 2.0314 | 1.5169 | 0 | 12.8219 | 8.6802 | 1.9642 | 1.4245 | 0 | 12.0689 | 0.5934 |
| CV-700 | BIN COVER 4X4 VENTED MESH | M | A | 1330 | 18.7111 | 8.9121 | 5.5191 | 0 | 33.1423 | 16.6993 | 8.5997 | 5.2977 | 0 | 30.5967 | 2.0118 |
| CV-705 | BIN COVER 4X4 VINYL SOLID | M | A | 1330 | 17.8916 | 7.424 | 4.6344 | 0 | 29.95 | 16.996 | 7.1655 | 4.4388 | 0 | 28.6003 | 0.8956 |
| CV-710 | BIN COVER 4X4 CHERRY COOL PAD | M | N | 1330 | 23.1476 | 10.1796 | 6.3 | 0 | 39.6272 | 0 | 0 | 0 | 0 | 0 | 23.1476 |
| CV-720 | TRAILER TARP 8X12 MESH | M | A | 1330 | 52.8466 | 46.5274 | 28.6401 | 0 | 128.014 | 49.7964 | 44.8705 | 27.6482 | 0 | 122.315 | 3.0502 |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | P | A | 1310 | 10.6695 | 0 | 0 | 0 | 10.6695 | 9.4848 | 0 | 0 | 0 | 9.4848 | 1.1847 |
| F-1012 | DUCK 10 OZ NATURAL 60IN | P | A | 1310 | 5.7266 | 0 | 0 | 0 | 5.7266 | 5.1792 | 0 | 0 | 0 | 5.1792 | 0.5474 |
| F-1014 | DUCK 10 OZ DK GREEN 60IN \*USE F-1012\* | P | I | 1310 | 5.3812 | 0 | 0 | 0 | 5.3812 | 5.3812 | 0 | 0 | 0 | 5.3812 | 0 |
| F-1020 | NYLON 1000D BLK PU COATED 60IN | P | A | 1310 | 9.3841 | 0 | 0 | 0 | 9.3841 | 9.1104 | 0 | 0 | 0 | 9.1104 | 0.2737 |
| F-1024 | PACKCLOTH 420D GREEN 60IN | P | A | 1310 | 4.5458 | 0 | 0 | 0 | 4.5458 | 4.3784 | 0 | 0 | 0 | 4.3784 | 0.1674 |
| F-1030 | VINYL CTD POLY 18 OZ WHITE 61IN | P | A | 1310 | 7.2419 | 0 | 0 | 0 | 7.2419 | 6.8432 | 0 | 0 | 0 | 6.8432 | 0.3987 |
| F-1032 | PVC MESH 70PCT BLK 72IN | P | A | 1310 | 5.6221 | 0 | 0 | 0 | 5.6221 | 5.2624 | 0 | 0 | 0 | 5.2624 | 0.3597 |
| F-1036 | RADIANT REFL WOVEN 72IN | P | A | 1310 | 4.9826 | 0 | 0 | 0 | 4.9826 | 4.8922 | 0 | 0 | 0 | 4.8922 | 0.0904 |
| F-1040 | FOAM CLOSED CELL 3/8 X 54IN | P | A | 1310 | 7.78 | 0 | 0 | 0 | 7.78 | 7.44 | 0 | 0 | 0 | 7.44 | 0.34 |
| F-1042 | FLANNEL COTTON LINER 60IN | P | A | 1310 | 3.7725 | 0 | 0 | 0 | 3.7725 | 3.6192 | 0 | 0 | 0 | 3.6192 | 0.1533 |
| F-1046 | FELT PAD ABSORBENT WHT 72IN | P | N | 1310 | 5.5908 | 0 | 0 | 0 | 5.5908 | 0 | 0 | 0 | 0 | 0 | 5.5908 |
| H-1210 | D-RING 2IN WELDED NI | P | A | 1310 | 0.408 | 0 | 0 | 0 | 0.408 | 0.364 | 0 | 0 | 0 | 0.364 | 0.044 |
| H-1212 | D-RING 1-1/2IN WELDED NI | P | A | 1310 | 0.308 | 0 | 0 | 0 | 0.308 | 0.275 | 0 | 0 | 0 | 0.275 | 0.033 |
| H-1214 | SLIDE TRI-GLIDE 2IN STEEL | P | A | 1310 | 0.231 | 0 | 0 | 0 | 0.231 | 0.204 | 0 | 0 | 0 | 0.204 | 0.027 |
| H-1216 | LADDER LOCK 1-1/2IN ACETAL | P | A | 1310 | 0.11 | 0 | 0 | 0 | 0.11 | 0.108 | 0 | 0 | 0 | 0.108 | 0.002 |
| H-1218 | SNAP HOOK 2IN WEB ZN | P | A | 1310 | 1.24 | 0 | 0 | 0 | 1.24 | 1.12 | 0 | 0 | 0 | 1.12 | 0.12 |
| H-1220 | ROPE HOOK FORMED WIRE | P | A | 1310 | 0.365 | 0 | 0 | 0 | 0.365 | 0.33 | 0 | 0 | 0 | 0.33 | 0.035 |
| H-1222 | CROSS PATCH LEATHER 4IN | P | A | 1310 | 1.1016 | 0 | 0 | 0 | 1.1016 | 1.0404 | 0 | 0 | 0 | 1.0404 | 0.0612 |
| H-1230 | GROMMET #2 BRASS W/WASHER | P | A | 1310 | 0.0927 | 0 | 0 | 0 | 0.0927 | 0.0861 | 0 | 0 | 0 | 0.0861 | 0.0066 |
| H-1232 | GROMMET #4 BRASS W/WASHER | P | A | 1310 | 0.1465 | 0 | 0 | 0 | 0.1465 | 0.1361 | 0 | 0 | 0 | 0.1361 | 0.0104 |
| H-1240 | RIVET TUBULAR 3/8 STL | P | A | 1310 | 0.0332 | 0 | 0 | 0 | 0.0332 | 0.0305 | 0 | 0 | 0 | 0.0305 | 0.0027 |
| H-1242 | RIVET BURR | P | A | 1310 | 0.0126 | 0 | 0 | 0 | 0.0126 | 0.0118 | 0 | 0 | 0 | 0.0118 | 0.0008 |
| H-1244 | SNAP BUTTON SET LINE 24 | P | A | 1310 | 0.1611 | 0 | 0 | 0 | 0.1611 | 0.1556 | 0 | 0 | 0 | 0.1556 | 0.0055 |
| H-1250 | RIM HOOP WIRE 3/16 OVAL BAG | P | A | 1310 | 1.5504 | 0 | 0 | 0 | 1.5504 | 1.3362 | 0 | 0 | 0 | 1.3362 | 0.2142 |
| H-1260 | BUCKET SHELL POLY 1/2 BU | P | A | 1310 | 8.7075 | 0 | 0 | 0 | 8.7075 | 8.3603 | 0 | 0 | 0 | 8.3603 | 0.3472 |
| H-1262 | BUCKET SHELL GALV 1/2 BU | P | A | 1310 | 16.34 | 0 | 0 | 0 | 16.34 | 13.0995 | 0 | 0 | 0 | 13.0995 | 3.2405 |
| H-1264 | BUCKET SHELL POLY CHERRY 20 LB | P | A | 1310 | 6.1275 | 0 | 0 | 0 | 6.1275 | 5.9108 | 0 | 0 | 0 | 5.9108 | 0.2167 |
| H-1266 | RIM GUARD VINYL TUBE SPLIT | P | A | 1310 | 0.1897 | 0 | 0 | 0 | 0.1897 | 0.1836 | 0 | 0 | 0 | 0.1836 | 0.0061 |
| H-1270 | HOLSTER LINER MOLDED | P | A | 1310 | 0.918 | 0 | 0 | 0 | 0.918 | 0.8976 | 0 | 0 | 0 | 0.8976 | 0.0204 |
| HN-400 | HARNESS STD | M | A | 1330 | 7.1645 | 4.8091 | 2.8483 | 0 | 14.8219 | 7.4486 | 4.6364 | 2.7621 | 0 | 14.8471 | -0.2841 |
| HN-410 | HARNESS PADDED | M | A | 1330 | 10.5995 | 7.0746 | 4.1193 | 0.4592 | 22.2526 | 9.964 | 6.825 | 3.9836 | 0.449 | 21.2216 | 0.6355 |
| HN-420 | HARNESS CHERRY SINGLE STRAP | M | A | 1330 | 3.8122 | 2.4346 | 1.2953 | 0.2296 | 7.7717 | 3.6428 | 2.3531 | 1.2442 | 0.2245 | 7.4646 | 0.1694 |
| K-1410 | LABEL WOVEN LOGO 2X3 | P | A | 1310 | 0.07 | 0 | 0 | 0 | 0.07 | 0.068 | 0 | 0 | 0 | 0.068 | 0.002 |
| K-1412 | LABEL CONTENT/SIZE | P | A | 1310 | 0.024 | 0 | 0 | 0 | 0.024 | 0.024 | 0 | 0 | 0 | 0.024 | 0 |
| K-1414 | HANGTAG 4/C W/BARCODE | P | A | 1310 | 0.094 | 0 | 0 | 0 | 0.094 | 0.091 | 0 | 0 | 0 | 0.091 | 0.003 |
| K-1420 | POLYBAG 14X20 2MIL | P | A | 1310 | 0.078 | 0 | 0 | 0 | 0.078 | 0.074 | 0 | 0 | 0 | 0.074 | 0.004 |
| K-1430 | CARTON 24X16X16 200# | P | A | 1310 | 2.05 | 0 | 0 | 0 | 2.05 | 1.95 | 0 | 0 | 0 | 1.95 | 0.1 |

… (32 more rows and more columns in the original file)

**Sheet: Movers**

| Movers list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Items whose total standard moves 8% or more, up or down: 22 items, largest first. New items are left off (FIN-012 section 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Total standard |   |   |   | What the change is made of, \$ |   |   |   |   |   |   |   |   |
| Item | Description | Type | Current | New | Change \$ | Change % | Vendor price | Freight-in % | BOM change | Labor rate | Overhead rate | Outside price | Main driver | What drove it (anything 15% or more of the change; part amounts include freight) | Purchasing note on the largest part |
| H-1262 | BUCKET SHELL GALV 1/2 BU | P | 13.0995 | 16.34 | 3.2405 | 0.2474 | 3.0885 | 0.152 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$3.0885 | Steel. Ellis has no galv, so no second source yet |
| H-1250 | RIM HOOP WIRE 3/16 OVAL BAG | P | 1.3362 | 1.5504 | 0.2142 | 0.1603 | 0.2142 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.2142 | New tooling at their end |
| H-1214 | SLIDE TRI-GLIDE 2IN STEEL | P | 0.204 | 0.231 | 0.027 | 0.1324 | 0.027 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.0270 | Steel |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | P | 9.4848 | 10.6695 | 1.1847 | 0.1249 | 1.1336 | 0.0511 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$1.1336 | Cotton up again. Holds through 6/30. |
| H-1210 | D-RING 2IN WELDED NI | P | 0.364 | 0.408 | 0.044 | 0.1209 | 0.044 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.0440 | Steel |
| H-1212 | D-RING 1-1/2IN WELDED NI | P | 0.275 | 0.308 | 0.033 | 0.12 | 0.033 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.0330 | Steel |
| W-1112 | WEB 2IN COTTON NATURAL | P | 0.7828 | 0.8704 | 0.0876 | 0.1119 | 0.0876 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.0876 | Last buy, harness going to polypro |
| CK-250 | CUT DROP CHUTE 1/2 BU | M | 6.0429 | 6.7004 | 0.6575 | 0.1088 | 0.5728 | 0.0258 | 0 | 0.0248 | 0.0341 | 0 | Vendor price | Vendor price +\$0.5728 (largest: F-1010 DUCK #8 18 OZ NATURAL 60IN +\$0.5986) | Cotton up again. Holds through 6/30. |
| CK-110 | CUT KIT PB-110 | M | 16.793 | 18.6159 | 1.8229 | 0.1086 | 1.6081 | 0.0742 | 0 | 0.0592 | 0.0814 | 0 | Vendor price | Vendor price +\$1.6081 (largest: F-1010 DUCK #8 18 OZ NATURAL 60IN +\$1.4494) | Cotton up again. Holds through 6/30. |
| CK-100 | CUT KIT PB-100 | M | 13.718 | 15.1961 | 1.4781 | 0.1077 | 1.2976 | 0.0599 | 0 | 0.0508 | 0.0698 | 0 | Vendor price | Vendor price +\$1.2976 (largest: F-1010 DUCK #8 18 OZ NATURAL 60IN +\$1.1595) | Cotton up again. Holds through 6/30. |
| H-1218 | SNAP HOOK 2IN WEB ZN | P | 1.12 | 1.24 | 0.12 | 0.1071 | 0.12 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.1200 |   |
| H-1220 | ROPE HOOK FORMED WIRE | P | 0.33 | 0.365 | 0.035 | 0.1061 | 0.035 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.0350 |   |
| F-1012 | DUCK 10 OZ NATURAL 60IN | P | 5.1792 | 5.7266 | 0.5474 | 0.1057 | 0.52 | 0.0274 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.5200 |   |
| BK-325 | BUCKET GALV 1/2 BU PADDED HARNESS | M | 52.9109 | 58.4473 | 5.5364 | 0.1046 | 4.5459 | 0.1883 | 0 | 0.4759 | 0.3161 | 0.0102 | Vendor price | Vendor price +\$4.5459 (largest: H-1262 BUCKET SHELL GALV 1/2 BU +\$3.2732) | Steel. Ellis has no galv, so no second source yet |
| SA-210 | SHOULDER STRAP ASSY STD PR | M | 5.2902 | 4.7377 | -0.5525 | -0.1044 | 0.1735 | 0 | -0.8059 | 0.0525 | 0.0274 | 0 | BOM change | Vendor price +\$0.1735 (largest: H-1210 D-RING 2IN WELDED NI +\$0.0880); BOM change -\$0.8059 (ECN-0331: W-1112 out, W-1110 in) |   |
| BK-320 | BUCKET GALV 1/2 BU STD HARNESS | M | 46.3151 | 50.7859 | 4.4708 | 0.0965 | 4.4409 | 0.1796 | -0.8059 | 0.394 | 0.2622 | 0 | Vendor price | Vendor price +\$4.4409 (largest: H-1262 BUCKET SHELL GALV 1/2 BU +\$3.2732); BOM change -\$0.8059 (ECN-0331: W-1112 out, W-1110 in) | Steel. Ellis has no galv, so no second source yet |
| CK-120 | CUT KIT PB-120 LINED | M | 17.0459 | 18.67 | 1.6241 | 0.0953 | 1.383 | 0.0713 | 0 | 0.0715 | 0.0983 | 0 | Vendor price | Vendor price +\$1.3830 (largest: F-1010 DUCK #8 18 OZ NATURAL 60IN +\$1.1595) | Cotton up again. Holds through 6/30. |
| H-1240 | RIVET TUBULAR 3/8 STL | P | 0.0305 | 0.0332 | 0.0027 | 0.0885 | 0.0027 | 0 | 0 | 0 | 0 | 0 | Vendor price | Vendor price +\$0.0027 |   |
| SA-260 | BAG MOUTH RIM ASSY | M | 4.1362 | 4.492 | 0.3558 | 0.086 | 0.3079 | 0.0035 | 0 | 0.0319 | 0.0125 | 0 | Vendor price | Vendor price +\$0.3079 (largest: H-1250 RIM HOOP WIRE 3/16 OVAL BAG +\$0.2164) | New tooling at their end |
| CK-254 | CUT DROP CHUTE CHERRY | M | 3.3506 | 3.6362 | 0.2856 | 0.0852 | 0.219 | 0.0115 | 0 | 0.0232 | 0.0319 | 0 | Vendor price | Vendor price +\$0.2190 (largest: F-1012 DUCK 10 OZ NATURAL 60IN +\$0.2305) |   |
| CV-700 | BIN COVER 4X4 VENTED MESH | M | 30.5967 | 33.1423 | 2.5456 | 0.0832 | 0.9933 | 0.0549 | 0.9636 | 0.3124 | 0.2214 | 0 | Vendor price | Vendor price +\$0.9933 (largest: F-1032 PVC MESH 70PCT BLK 72IN +\$0.5993); BOM change +\$0.9636 (ECN-0312: H-1230 out, H-1232 in) | Quoted by the yard |
| SA-250 | DROP CHUTE SEWN 1/2 BU | M | 10.3445 | 11.1776 | 0.8331 | 0.0805 | 0.6381 | 0.0261 | 0 | 0.0987 | 0.0702 | 0 | Vendor price | Vendor price +\$0.6381 (largest: F-1010 DUCK #8 18 OZ NATURAL 60IN +\$0.6046) | Cotton up again. Holds through 6/30. |

**Sheet: Revaluation**

| Inventory revaluation |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| On-hand balances as of 12/10/2026, new STD2027 standards against current. Each item is rounded to the cent, then totaled by GL account. |   |   |   |   |   |   |   |   |   |   |   |
| GL acct | Account | Debit | Credit |   | At current standard | At new standard |   |   |   |   |   |
| 1310 | Raw Materials | 8504.5 | 0 |   | 96925.6 | 105430 |   |   |   |   |   |
| 1320 | Subassemblies | 1549.06 | 0 |   | 26763.7 | 28312.7 |   |   |   |   |   |
| 1330 | Finished Goods | 8575.34 | 0 |   | 153299 | 161874 |   |   |   |   |   |
| 5190 | Inventory Revaluation | 0 | 18628.9 |   |   |   |   |   |   |   |   |
|   | Entry total | 18628.9 | 18628.9 |   | 276988 | 295617 |   |   |   |   |   |
| Net revaluation \$18,628.90. All locations count, including consignment and small FLOOR negatives. Inactive items keep their standard, so they revalue at zero. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | GL acct | Status | On hand | Stock UM | Current standard | New standard | Change | Revaluation \$ | Value at current \$ | Value at new \$ |
| BK-300 | BUCKET POLY 1/2 BU STD HARNESS | 1330 | A | 636 | EA | 40.7187 | 42.2321 | 1.5134 | 962.52 | 25897.1 | 26859.6 |
| BK-310 | BUCKET POLY 1/2 BU PADDED HARNESS | 1330 | A | 274 | EA | 47.0932 | 49.6628 | 2.5696 | 704.07 | 12903.5 | 13607.6 |
| BK-320 | BUCKET GALV 1/2 BU STD HARNESS | 1330 | A | 388 | EA | 46.3151 | 50.7859 | 4.4708 | 1734.67 | 17970.3 | 19704.9 |
| BK-325 | BUCKET GALV 1/2 BU PADDED HARNESS | 1330 | A | 131 | EA | 52.9109 | 58.4473 | 5.5364 | 725.27 | 6931.33 | 7656.6 |
| BK-330 | BUCKET POLY CHERRY 20 LB | 1330 | A | 426 | EA | 24.9316 | 26.0864 | 1.1548 | 491.94 | 10620.9 | 11112.8 |
| CK-100 | CUT KIT PB-100 | 1320 | A | 240 | EA | 13.718 | 15.1961 | 1.4781 | 354.74 | 3292.32 | 3647.06 |
| CK-110 | CUT KIT PB-110 | 1320 | A | 96 | EA | 16.793 | 18.6159 | 1.8229 | 175 | 1612.13 | 1787.13 |
| CK-120 | CUT KIT PB-120 LINED | 1320 | A | 118 | EA | 17.0459 | 18.67 | 1.6241 | 191.64 | 2011.42 | 2203.06 |
| CK-150 | CUT KIT PB-150 | 1320 | I | 0 | EA | 10.0502 | 10.0502 | 0 | 0 | 0 | 0 |
| CK-200 | CUT KIT PB-200 | 1320 | A | 186 | EA | 7.5448 | 7.7037 | 0.1589 | 29.56 | 1403.33 | 1432.89 |
| CK-220 | STRAP PAD DIE CUT PR | 1320 | A | 430 | EA | 1.5645 | 1.6249 | 0.0604 | 25.97 | 672.74 | 698.71 |
| CK-250 | CUT DROP CHUTE 1/2 BU | 1320 | A | 388 | EA | 6.0429 | 6.7004 | 0.6575 | 255.11 | 2344.65 | 2599.76 |
| CK-254 | CUT DROP CHUTE CHERRY | 1320 | A | 205 | EA | 3.3506 | 3.6362 | 0.2856 | 58.55 | 686.87 | 745.42 |
| CK-600 | CUT KIT PC-600 APRON | 1320 | A | 84 | EA | 7.9293 | 8.1992 | 0.2699 | 22.67 | 666.06 | 688.73 |
| CK-700 | CUT PANEL BIN COVER 4X4 | 1320 | A | 60 | EA | 12.0689 | 12.8219 | 0.753 | 45.18 | 724.13 | 769.31 |
| CV-700 | BIN COVER 4X4 VENTED MESH | 1330 | A | 154 | EA | 30.5967 | 33.1423 | 2.5456 | 392.02 | 4711.89 | 5103.91 |
| CV-705 | BIN COVER 4X4 VINYL SOLID | 1330 | A | 92 | EA | 28.6003 | 29.95 | 1.3497 | 124.17 | 2631.23 | 2755.4 |
| CV-710 | BIN COVER 4X4 CHERRY COOL PAD | 1330 | N | 0 | EA | 0 | 39.6272 | 39.6272 | 0 | 0 | 0 |
| CV-720 | TRAILER TARP 8X12 MESH | 1330 | A | 23 | EA | 122.315 | 128.014 | 5.699 | 131.08 | 2813.25 | 2944.32 |
| F-1010 | DUCK #8 18 OZ NATURAL 60IN | 1310 | A | 1840 | YD | 9.4848 | 10.6695 | 1.1847 | 2179.85 | 17452 | 19631.9 |
| F-1012 | DUCK 10 OZ NATURAL 60IN | 1310 | A | 960 | YD | 5.1792 | 5.7266 | 0.5474 | 525.5 | 4972.03 | 5497.54 |
| F-1014 | DUCK 10 OZ DK GREEN 60IN \*USE F-1012\* | 1310 | I | 62 | YD | 5.3812 | 5.3812 | 0 | 0 | 333.63 | 333.63 |
| F-1020 | NYLON 1000D BLK PU COATED 60IN | 1310 | A | 585 | YD | 9.1104 | 9.3841 | 0.2737 | 160.11 | 5329.58 | 5489.7 |
| F-1024 | PACKCLOTH 420D GREEN 60IN | 1310 | A | 410 | YD | 4.3784 | 4.5458 | 0.1674 | 68.63 | 1795.14 | 1863.78 |
| F-1030 | VINYL CTD POLY 18 OZ WHITE 61IN | 1310 | A | 365 | YD | 6.8432 | 7.2419 | 0.3987 | 145.53 | 2497.77 | 2643.29 |
| F-1032 | PVC MESH 70PCT BLK 72IN | 1310 | A | 720 | YD | 5.2624 | 5.6221 | 0.3597 | 258.98 | 3788.93 | 4047.91 |
| F-1036 | RADIANT REFL WOVEN 72IN | 1310 | A | 0 | YD | 4.8922 | 4.9826 | 0.0904 | 0 | 0 | 0 |
| F-1040 | FOAM CLOSED CELL 3/8 X 54IN | 1310 | A | 145 | YD | 7.44 | 7.78 | 0.34 | 49.3 | 1078.8 | 1128.1 |
| F-1042 | FLANNEL COTTON LINER 60IN | 1310 | A | 230 | YD | 3.6192 | 3.7725 | 0.1533 | 35.26 | 832.42 | 867.68 |
| F-1046 | FELT PAD ABSORBENT WHT 72IN | 1310 | N | 0 | YD | 0 | 5.5908 | 5.5908 | 0 | 0 | 0 |
| H-1210 | D-RING 2IN WELDED NI | 1310 | A | 6420 | EA | 0.364 | 0.408 | 0.044 | 282.48 | 2336.88 | 2619.36 |
| H-1212 | D-RING 1-1/2IN WELDED NI | 1310 | A | 2310 | EA | 0.275 | 0.308 | 0.033 | 76.23 | 635.25 | 711.48 |
| H-1214 | SLIDE TRI-GLIDE 2IN STEEL | 1310 | A | 5880 | EA | 0.204 | 0.231 | 0.027 | 158.76 | 1199.52 | 1358.28 |
| H-1216 | LADDER LOCK 1-1/2IN ACETAL | 1310 | A | 3640 | EA | 0.108 | 0.11 | 0.002 | 7.28 | 393.12 | 400.4 |
| H-1218 | SNAP HOOK 2IN WEB ZN | 1310 | A | 3275 | EA | 1.12 | 1.24 | 0.12 | 393 | 3668 | 4061 |
| H-1220 | ROPE HOOK FORMED WIRE | 1310 | A | 5150 | EA | 0.33 | 0.365 | 0.035 | 180.25 | 1699.5 | 1879.75 |
| H-1222 | CROSS PATCH LEATHER 4IN | 1310 | A | 1480 | EA | 1.0404 | 1.1016 | 0.0612 | 90.58 | 1539.79 | 1630.37 |
| H-1230 | GROMMET #2 BRASS W/WASHER | 1310 | A | 9216 | EA | 0.0861 | 0.0927 | 0.0066 | 60.83 | 793.5 | 854.32 |
| H-1232 | GROMMET #4 BRASS W/WASHER | 1310 | A | 14050 | EA | 0.1361 | 0.1465 | 0.0104 | 146.12 | 1912.21 | 2058.33 |
| H-1240 | RIVET TUBULAR 3/8 STL | 1310 | A | 46800 | EA | 0.0305 | 0.0332 | 0.0027 | 126.36 | 1427.4 | 1553.76 |
| H-1242 | RIVET BURR | 1310 | A | 51200 | EA | 0.0118 | 0.0126 | 0.0008 | 40.96 | 604.16 | 645.12 |
| H-1244 | SNAP BUTTON SET LINE 24 | 1310 | A | 2736 | EA | 0.1556 | 0.1611 | 0.0055 | 15.05 | 425.72 | 440.77 |
| H-1250 | RIM HOOP WIRE 3/16 OVAL BAG | 1310 | A | 1120 | EA | 1.3362 | 1.5504 | 0.2142 | 239.9 | 1496.54 | 1736.45 |
| H-1260 | BUCKET SHELL POLY 1/2 BU | 1310 | A | 1344 | EA | 8.3603 | 8.7075 | 0.3472 | 466.64 | 11236.2 | 11702.9 |
| H-1262 | BUCKET SHELL GALV 1/2 BU | 1310 | A | 612 | EA | 13.0995 | 16.34 | 3.2405 | 1983.19 | 8016.89 | 10000.1 |
| H-1264 | BUCKET SHELL POLY CHERRY 20 LB | 1310 | A | 960 | EA | 5.9108 | 6.1275 | 0.2167 | 208.03 | 5674.37 | 5882.4 |
| H-1266 | RIM GUARD VINYL TUBE SPLIT | 1310 | A | 6750 | FT | 0.1836 | 0.1897 | 0.0061 | 41.18 | 1239.3 | 1280.48 |
| H-1270 | HOLSTER LINER MOLDED | 1310 | A | 540 | EA | 0.8976 | 0.918 | 0.0204 | 11.02 | 484.7 | 495.72 |
| HN-400 | HARNESS STD | 1330 | A | 176 | EA | 14.8471 | 14.8219 | -0.0252 | -4.44 | 2613.09 | 2608.65 |
| HN-410 | HARNESS PADDED | 1330 | A | 121 | EA | 21.2216 | 22.2526 | 1.031 | 124.75 | 2567.81 | 2692.56 |

… (39 more rows in the original file)

**Sheet: Load File**

| H,STD2027,20270101 | To save the load file again after a change |
|---|---|
| D,BK-300,25.1868,10.7081,6.3372,0.0000,42.2321 | 1. Click the Name Box (left of the formula bar), type A1:A87 and press Enter. Then Ctrl+C. |
| D,BK-310,28.6218,12.9736,7.6082,0.4592,49.6628 | 2. Open Notepad and paste. |
| D,BK-320,32.8964,11.2380,6.6515,0.0000,50.7859 | 3. File &gt; Save As. Type STDLOAD\_2027.csv and set "Save as type" to All files. |
| D,BK-325,36.3314,13.6498,8.0069,0.4592,58.4473 | Do not use Excel's own Save As &gt; CSV on this tab. It puts quotes around |
| D,BK-330,14.5951,7.1913,4.0704,0.2296,26.0864 | each record, and the MillTrack layout allows none. |
| D,CK-100,12.5138,1.5356,1.1467,0.0000,15.1961 |   |
| D,CK-110,15.4900,1.7896,1.3363,0.0000,18.6159 | Is the delivered STDLOAD\_2027.csv still current? |
| D,CK-120,14.8964,2.1604,1.6132,0.0000,18.6700 | Delivered file trailer:  T,85,1014.7669 |
| D,CK-200,5.3593,1.3422,1.0022,0.0000,7.7037 | This tab's trailer now:  T,85,1014.7669 |
| D,CK-220,0.9725,0.1337,0.0687,0.4500,1.6249 | Trailers match: the delivered file is current. |
| D,CK-250,5.3909,0.7497,0.5598,0.0000,6.7004 |   |
| D,CK-254,2.4112,0.7013,0.5237,0.0000,3.6362 |   |
| D,CK-600,6.2561,1.1124,0.8307,0.0000,8.1992 |   |
| D,CK-700,9.2736,2.0314,1.5169,0.0000,12.8219 |   |
| D,CV-700,18.7111,8.9121,5.5191,0.0000,33.1423 |   |
| D,CV-705,17.8916,7.4240,4.6344,0.0000,29.9500 |   |
| D,CV-710,23.1476,10.1796,6.3000,0.0000,39.6272 |   |
| D,CV-720,52.8466,46.5274,28.6401,0.0000,128.0141 |   |
| D,F-1010,10.6695,0.0000,0.0000,0.0000,10.6695 |   |
| D,F-1012,5.7266,0.0000,0.0000,0.0000,5.7266 |   |
| D,F-1020,9.3841,0.0000,0.0000,0.0000,9.3841 |   |
| D,F-1024,4.5458,0.0000,0.0000,0.0000,4.5458 |   |
| D,F-1030,7.2419,0.0000,0.0000,0.0000,7.2419 |   |
| D,F-1032,5.6221,0.0000,0.0000,0.0000,5.6221 |   |
| D,F-1036,4.9826,0.0000,0.0000,0.0000,4.9826 |   |
| D,F-1040,7.7800,0.0000,0.0000,0.0000,7.7800 |   |
| D,F-1042,3.7725,0.0000,0.0000,0.0000,3.7725 |   |
| D,F-1046,5.5908,0.0000,0.0000,0.0000,5.5908 |   |
| D,H-1210,0.4080,0.0000,0.0000,0.0000,0.4080 |   |
| D,H-1212,0.3080,0.0000,0.0000,0.0000,0.3080 |   |
| D,H-1214,0.2310,0.0000,0.0000,0.0000,0.2310 |   |
| D,H-1216,0.1100,0.0000,0.0000,0.0000,0.1100 |   |
| D,H-1218,1.2400,0.0000,0.0000,0.0000,1.2400 |   |
| D,H-1220,0.3650,0.0000,0.0000,0.0000,0.3650 |   |
| D,H-1222,1.1016,0.0000,0.0000,0.0000,1.1016 |   |
| D,H-1230,0.0927,0.0000,0.0000,0.0000,0.0927 |   |
| D,H-1232,0.1465,0.0000,0.0000,0.0000,0.1465 |   |
| D,H-1240,0.0332,0.0000,0.0000,0.0000,0.0332 |   |
| D,H-1242,0.0126,0.0000,0.0000,0.0000,0.0126 |   |
| D,H-1244,0.1611,0.0000,0.0000,0.0000,0.1611 |   |
| D,H-1250,1.5504,0.0000,0.0000,0.0000,1.5504 |   |
| D,H-1260,8.7075,0.0000,0.0000,0.0000,8.7075 |   |
| D,H-1262,16.3400,0.0000,0.0000,0.0000,16.3400 |   |
| D,H-1264,6.1275,0.0000,0.0000,0.0000,6.1275 |   |
| D,H-1266,0.1897,0.0000,0.0000,0.0000,0.1897 |   |
| D,H-1270,0.9180,0.0000,0.0000,0.0000,0.9180 |   |
| D,HN-400,7.1645,4.8091,2.8483,0.0000,14.8219 |   |
| D,HN-410,10.5995,7.0746,4.1193,0.4592,22.2526 |   |
| D,HN-420,3.8122,2.4346,1.2953,0.2296,7.7717 |   |
| D,K-1410,0.0700,0.0000,0.0000,0.0000,0.0700 |   |
| D,K-1412,0.0240,0.0000,0.0000,0.0000,0.0240 |   |
| D,K-1414,0.0940,0.0000,0.0000,0.0000,0.0940 |   |
| D,K-1420,0.0780,0.0000,0.0000,0.0000,0.0780 |   |
| D,K-1430,2.0500,0.0000,0.0000,0.0000,2.0500 |   |
| D,K-1432,2.3100,0.0000,0.0000,0.0000,2.3100 |   |
| D,K-1434,0.9900,0.0000,0.0000,0.0000,0.9900 |   |
| D,PB-100,21.4110,10.5164,6.4174,0.6800,39.0248 |   |
| D,PB-110,27.9206,13.4801,8.1375,1.1392,50.6774 |   |
| D,PB-120,27.2775,15.8250,9.4835,1.5592,54.1452 |   |

… (27 more rows in the original file)

**Sheet: BOM**

| Bills of material with costs extended |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to J are the MillTrack export. K on is calculated. Do not sort: each parent adds up its own block of rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PARENT | LINE | COMPONENT | COMP\_DESC | QTY\_PER | UM | SCRAP\_PCT | EFF\_FROM | EFF\_TO | ECN | In effect new std? | Required qty | Material \$ | Labor \$ | Overhead \$ | Outside \$ |
| BK-300 | 10 | H-1260 | BUCKET SHELL POLY 1/2 BU | 1 | EA | 1 | 2024-01-01 |   |   | 1 | 1.0101 | 8.7955 | 0 | 0 | 0 |
| BK-300 | 20 | SA-250 | DROP CHUTE SEWN 1/2 BU | 1 | EA | 0 | 2024-01-01 |   |   | 1 | 1 | 6.6152 | 2.7915 | 1.7709 | 0 |
| BK-300 | 30 | SA-240 | ROPE &amp; HOOK ASSY | 1 | EA | 0 | 2024-01-01 |   |   | 1 | 1 | 1.0609 | 0.3932 | 0.2022 | 0 |
| BK-300 | 40 | HN-400 | HARNESS STD | 1 | EA | 0 | 2024-01-01 |   |   | 1 | 1 | 7.1645 | 4.8091 | 2.8483 | 0 |
| BK-300 | 50 | H-1266 | RIM GUARD VINYL TUBE SPLIT | 3.6 | FT | 2 | 2024-01-01 |   |   | 1 | 3.6735 | 0.6969 | 0 | 0 | 0 |
| BK-300 | 60 | H-1240 | RIVET TUBULAR 3/8 STL | 8 | EA | 2 | 2024-01-01 |   |   | 1 | 8.1633 | 0.271 | 0 | 0 | 0 |
| BK-300 | 70 | H-1242 | RIVET BURR | 8 | EA | 2 | 2024-01-01 |   |   | 1 | 8.1633 | 0.1029 | 0 | 0 | 0 |
| BK-300 | 80 | K-1414 | HANGTAG 4/C W/BARCODE | 1 | EA | 1 | 2024-01-01 |   |   | 1 | 1.0101 | 0.0949 | 0 | 0 | 0 |
| BK-300 | 90 | K-1432 | CARTON 20X20X20 200# | 0.1667 | EA | 0 | 2024-01-01 |   |   | 1 | 0.1667 | 0.3851 | 0 | 0 | 0 |
| BK-310 | 10 | H-1260 | BUCKET SHELL POLY 1/2 BU | 1 | EA | 1 | 2022-09-01 |   |   | 1 | 1.0101 | 8.7955 | 0 | 0 | 0 |
| BK-310 | 20 | SA-250 | DROP CHUTE SEWN 1/2 BU | 1 | EA | 0 | 2022-09-01 |   |   | 1 | 1 | 6.6152 | 2.7915 | 1.7709 | 0 |
| BK-310 | 30 | SA-240 | ROPE &amp; HOOK ASSY | 1 | EA | 0 | 2022-09-01 |   |   | 1 | 1 | 1.0609 | 0.3932 | 0.2022 | 0 |
| BK-310 | 40 | HN-410 | HARNESS PADDED | 1 | EA | 0 | 2022-09-01 |   |   | 1 | 1 | 10.5995 | 7.0746 | 4.1193 | 0.4592 |
| BK-310 | 50 | H-1266 | RIM GUARD VINYL TUBE SPLIT | 3.6 | FT | 2 | 2022-09-01 |   |   | 1 | 3.6735 | 0.6969 | 0 | 0 | 0 |
| BK-310 | 60 | H-1240 | RIVET TUBULAR 3/8 STL | 8 | EA | 2 | 2022-09-01 |   |   | 1 | 8.1633 | 0.271 | 0 | 0 | 0 |
| BK-310 | 70 | H-1242 | RIVET BURR | 8 | EA | 2 | 2022-09-01 |   |   | 1 | 8.1633 | 0.1029 | 0 | 0 | 0 |
| BK-310 | 80 | K-1414 | HANGTAG 4/C W/BARCODE | 1 | EA | 1 | 2022-09-01 |   |   | 1 | 1.0101 | 0.0949 | 0 | 0 | 0 |
| BK-310 | 90 | K-1432 | CARTON 20X20X20 200# | 0.1667 | EA | 0 | 2022-09-01 |   |   | 1 | 0.1667 | 0.3851 | 0 | 0 | 0 |
| BK-310 | 100 | K-1412 | LABEL CONTENT/SIZE | 1 | EA | 1 | 2027-03-01 |   | ECN-0335 | 0 | 0 | 0 | 0 | 0 | 0 |
| BK-320 | 10 | H-1262 | BUCKET SHELL GALV 1/2 BU | 1 | EA | 1 | 2022-09-01 |   |   | 1 | 1.0101 | 16.5051 | 0 | 0 | 0 |
| BK-320 | 20 | SA-250 | DROP CHUTE SEWN 1/2 BU | 1 | EA | 0 | 2022-09-01 |   |   | 1 | 1 | 6.6152 | 2.7915 | 1.7709 | 0 |
| BK-320 | 30 | SA-240 | ROPE &amp; HOOK ASSY | 1 | EA | 0 | 2022-09-01 |   |   | 1 | 1 | 1.0609 | 0.3932 | 0.2022 | 0 |
| BK-320 | 40 | HN-400 | HARNESS STD | 1 | EA | 0 | 2022-09-01 |   |   | 1 | 1 | 7.1645 | 4.8091 | 2.8483 | 0 |
| BK-320 | 50 | H-1266 | RIM GUARD VINYL TUBE SPLIT | 3.6 | FT | 2 | 2022-09-01 |   |   | 1 | 3.6735 | 0.6969 | 0 | 0 | 0 |
| BK-320 | 60 | H-1240 | RIVET TUBULAR 3/8 STL | 8 | EA | 2 | 2022-09-01 |   |   | 1 | 8.1633 | 0.271 | 0 | 0 | 0 |
| BK-320 | 70 | H-1242 | RIVET BURR | 8 | EA | 2 | 2022-09-01 |   |   | 1 | 8.1633 | 0.1029 | 0 | 0 | 0 |
| BK-320 | 80 | K-1414 | HANGTAG 4/C W/BARCODE | 1 | EA | 1 | 2022-09-01 |   |   | 1 | 1.0101 | 0.0949 | 0 | 0 | 0 |
| BK-320 | 90 | K-1432 | CARTON 20X20X20 200# | 0.1667 | EA | 0 | 2022-09-01 |   |   | 1 | 0.1667 | 0.3851 | 0 | 0 | 0 |
| BK-325 | 10 | H-1262 | BUCKET SHELL GALV 1/2 BU | 1 | EA | 1 | 2021-03-15 |   |   | 1 | 1.0101 | 16.5051 | 0 | 0 | 0 |
| BK-325 | 20 | SA-250 | DROP CHUTE SEWN 1/2 BU | 1 | EA | 0 | 2021-03-15 |   |   | 1 | 1 | 6.6152 | 2.7915 | 1.7709 | 0 |
| BK-325 | 30 | SA-240 | ROPE &amp; HOOK ASSY | 1 | EA | 0 | 2021-03-15 |   |   | 1 | 1 | 1.0609 | 0.3932 | 0.2022 | 0 |
| BK-325 | 40 | HN-410 | HARNESS PADDED | 1 | EA | 0 | 2021-03-15 |   |   | 1 | 1 | 10.5995 | 7.0746 | 4.1193 | 0.4592 |
| BK-325 | 50 | H-1266 | RIM GUARD VINYL TUBE SPLIT | 3.6 | FT | 2 | 2021-03-15 |   |   | 1 | 3.6735 | 0.6969 | 0 | 0 | 0 |
| BK-325 | 60 | H-1240 | RIVET TUBULAR 3/8 STL | 8 | EA | 2 | 2021-03-15 |   |   | 1 | 8.1633 | 0.271 | 0 | 0 | 0 |
| BK-325 | 70 | H-1242 | RIVET BURR | 8 | EA | 2 | 2021-03-15 |   |   | 1 | 8.1633 | 0.1029 | 0 | 0 | 0 |
| BK-325 | 80 | K-1414 | HANGTAG 4/C W/BARCODE | 1 | EA | 1 | 2021-03-15 |   |   | 1 | 1.0101 | 0.0949 | 0 | 0 | 0 |
| BK-325 | 90 | K-1432 | CARTON 20X20X20 200# | 0.1667 | EA | 0 | 2021-03-15 |   |   | 1 | 0.1667 | 0.3851 | 0 | 0 | 0 |
| BK-330 | 10 | H-1264 | BUCKET SHELL POLY CHERRY 20 LB | 1 | EA | 1 | 2024-01-01 |   |   | 1 | 1.0101 | 6.1894 | 0 | 0 | 0 |
| BK-330 | 20 | SA-254 | DROP CHUTE SEWN CHERRY | 1 | EA | 0 | 2024-01-01 |   |   | 1 | 1 | 3.1667 | 2.4285 | 1.4745 | 0 |
| BK-330 | 30 | HN-420 | HARNESS CHERRY SINGLE STRAP | 1 | EA | 0 | 2024-01-01 |   |   | 1 | 1 | 3.8122 | 2.4346 | 1.2953 | 0.2296 |
| BK-330 | 40 | H-1266 | RIM GUARD VINYL TUBE SPLIT | 2.8 | FT | 2 | 2024-01-01 |   |   | 1 | 2.8571 | 0.542 | 0 | 0 | 0 |
| BK-330 | 50 | H-1240 | RIVET TUBULAR 3/8 STL | 6 | EA | 2 | 2024-01-01 |   |   | 1 | 6.1224 | 0.2033 | 0 | 0 | 0 |
| BK-330 | 60 | H-1242 | RIVET BURR | 6 | EA | 2 | 2024-01-01 |   |   | 1 | 6.1224 | 0.0771 | 0 | 0 | 0 |
| BK-330 | 70 | W-1132 | SHOCK CORD 1/4IN BLK | 1.5 | FT | 2 | 2024-01-01 |   |   | 1 | 1.5306 | 0.2207 | 0 | 0 | 0 |
| BK-330 | 80 | K-1414 | HANGTAG 4/C W/BARCODE | 1 | EA | 1 | 2024-01-01 |   |   | 1 | 1.0101 | 0.0949 | 0 | 0 | 0 |
| BK-330 | 90 | K-1432 | CARTON 20X20X20 200# | 0.125 | EA | 0 | 2024-01-01 |   |   | 1 | 0.125 | 0.2888 | 0 | 0 | 0 |
| CK-100 | 10 | F-1010 | DUCK #8 18 OZ NATURAL 60IN | 0.92 | YD | 6 | 2019-01-01 |   |   | 1 | 0.9787 | 10.4425 | 0 | 0 | 0 |
| CK-100 | 20 | F-1012 | DUCK 10 OZ NATURAL 60IN | 0.34 | YD | 6 | 2019-01-01 |   |   | 1 | 0.3617 | 2.0713 | 0 | 0 | 0 |
| CK-110 | 10 | F-1010 | DUCK #8 18 OZ NATURAL 60IN | 1.15 | YD | 6 | 2022-09-01 |   |   | 1 | 1.2234 | 13.0531 | 0 | 0 | 0 |
| CK-110 | 20 | F-1012 | DUCK 10 OZ NATURAL 60IN | 0.4 | YD | 6 | 2022-09-01 |   |   | 1 | 0.4255 | 2.4369 | 0 | 0 | 0 |
| CK-120 | 10 | F-1010 | DUCK #8 18 OZ NATURAL 60IN | 0.92 | YD | 6 | 2024-01-01 |   |   | 1 | 0.9787 | 10.4425 | 0 | 0 | 0 |
| CK-120 | 20 | F-1012 | DUCK 10 OZ NATURAL 60IN | 0.34 | YD | 6 | 2024-01-01 |   |   | 1 | 0.3617 | 2.0713 | 0 | 0 | 0 |
| CK-120 | 30 | F-1042 | FLANNEL COTTON LINER 60IN | 0.6 | YD | 5 | 2024-01-01 |   |   | 1 | 0.6316 | 2.3826 | 0 | 0 | 0 |
| CK-150 | 10 | F-1014 | DUCK 10 OZ DK GREEN 60IN \*USE F-1012\* | 1.2 | YD | 6 | 2022-09-01 |   |   | 1 | 1.2766 | 6.8696 | 0 | 0 | 0 |
| CK-150 | 20 | W-1120 | BINDING TAPE 1-1/4IN POLY | 1.5 | YD | 2 | 2022-09-01 |   |   | 1 | 1.5306 | 0.3011 | 0 | 0 | 0 |
| CK-200 | 10 | F-1012 | DUCK 10 OZ NATURAL 60IN | 0.28 | YD | 5 | 2024-01-01 | 2026-05-31 | ECN-0318 | 0 | 0 | 0 | 0 | 0 | 0 |
| CK-200 | 20 | F-1024 | PACKCLOTH 420D GREEN 60IN | 0.82 | YD | 5 | 2024-01-01 |   |   | 1 | 0.8632 | 3.9237 | 0 | 0 | 0 |

… (198 more rows and more columns in the original file)

… (5 more sheets in the original file: Routing, Purchased Calc, Drivers, Part Effects, Checks)

## STDLOAD\_2027.csv

[Open the file](output/STDLOAD_2027.csv) · CSV table, 4 KB

| H | STD2027 | 20270101 |   |   |   |   |
|---|---|---|---|---|---|---|
| D | BK-300 | 25.1868 | 10.7081 | 6.3372 | 0.0000 | 42.2321 |
| D | BK-310 | 28.6218 | 12.9736 | 7.6082 | 0.4592 | 49.6628 |
| D | BK-320 | 32.8964 | 11.2380 | 6.6515 | 0.0000 | 50.7859 |
| D | BK-325 | 36.3314 | 13.6498 | 8.0069 | 0.4592 | 58.4473 |
| D | BK-330 | 14.5951 | 7.1913 | 4.0704 | 0.2296 | 26.0864 |
| D | CK-100 | 12.5138 | 1.5356 | 1.1467 | 0.0000 | 15.1961 |
| D | CK-110 | 15.4900 | 1.7896 | 1.3363 | 0.0000 | 18.6159 |
| D | CK-120 | 14.8964 | 2.1604 | 1.6132 | 0.0000 | 18.6700 |
| D | CK-200 | 5.3593 | 1.3422 | 1.0022 | 0.0000 | 7.7037 |
| D | CK-220 | 0.9725 | 0.1337 | 0.0687 | 0.4500 | 1.6249 |
| D | CK-250 | 5.3909 | 0.7497 | 0.5598 | 0.0000 | 6.7004 |
| D | CK-254 | 2.4112 | 0.7013 | 0.5237 | 0.0000 | 3.6362 |
| D | CK-600 | 6.2561 | 1.1124 | 0.8307 | 0.0000 | 8.1992 |
| D | CK-700 | 9.2736 | 2.0314 | 1.5169 | 0.0000 | 12.8219 |
| D | CV-700 | 18.7111 | 8.9121 | 5.5191 | 0.0000 | 33.1423 |
| D | CV-705 | 17.8916 | 7.4240 | 4.6344 | 0.0000 | 29.9500 |
| D | CV-710 | 23.1476 | 10.1796 | 6.3000 | 0.0000 | 39.6272 |
| D | CV-720 | 52.8466 | 46.5274 | 28.6401 | 0.0000 | 128.0141 |
| D | F-1010 | 10.6695 | 0.0000 | 0.0000 | 0.0000 | 10.6695 |
| D | F-1012 | 5.7266 | 0.0000 | 0.0000 | 0.0000 | 5.7266 |
| D | F-1020 | 9.3841 | 0.0000 | 0.0000 | 0.0000 | 9.3841 |
| D | F-1024 | 4.5458 | 0.0000 | 0.0000 | 0.0000 | 4.5458 |
| D | F-1030 | 7.2419 | 0.0000 | 0.0000 | 0.0000 | 7.2419 |
| D | F-1032 | 5.6221 | 0.0000 | 0.0000 | 0.0000 | 5.6221 |
| D | F-1036 | 4.9826 | 0.0000 | 0.0000 | 0.0000 | 4.9826 |
| D | F-1040 | 7.7800 | 0.0000 | 0.0000 | 0.0000 | 7.7800 |
| D | F-1042 | 3.7725 | 0.0000 | 0.0000 | 0.0000 | 3.7725 |
| D | F-1046 | 5.5908 | 0.0000 | 0.0000 | 0.0000 | 5.5908 |
| D | H-1210 | 0.4080 | 0.0000 | 0.0000 | 0.0000 | 0.4080 |
| D | H-1212 | 0.3080 | 0.0000 | 0.0000 | 0.0000 | 0.3080 |
| D | H-1214 | 0.2310 | 0.0000 | 0.0000 | 0.0000 | 0.2310 |
| D | H-1216 | 0.1100 | 0.0000 | 0.0000 | 0.0000 | 0.1100 |
| D | H-1218 | 1.2400 | 0.0000 | 0.0000 | 0.0000 | 1.2400 |
| D | H-1220 | 0.3650 | 0.0000 | 0.0000 | 0.0000 | 0.3650 |
| D | H-1222 | 1.1016 | 0.0000 | 0.0000 | 0.0000 | 1.1016 |
| D | H-1230 | 0.0927 | 0.0000 | 0.0000 | 0.0000 | 0.0927 |
| D | H-1232 | 0.1465 | 0.0000 | 0.0000 | 0.0000 | 0.1465 |
| D | H-1240 | 0.0332 | 0.0000 | 0.0000 | 0.0000 | 0.0332 |
| D | H-1242 | 0.0126 | 0.0000 | 0.0000 | 0.0000 | 0.0126 |
| D | H-1244 | 0.1611 | 0.0000 | 0.0000 | 0.0000 | 0.1611 |
| D | H-1250 | 1.5504 | 0.0000 | 0.0000 | 0.0000 | 1.5504 |
| D | H-1260 | 8.7075 | 0.0000 | 0.0000 | 0.0000 | 8.7075 |
| D | H-1262 | 16.3400 | 0.0000 | 0.0000 | 0.0000 | 16.3400 |
| D | H-1264 | 6.1275 | 0.0000 | 0.0000 | 0.0000 | 6.1275 |
| D | H-1266 | 0.1897 | 0.0000 | 0.0000 | 0.0000 | 0.1897 |
| D | H-1270 | 0.9180 | 0.0000 | 0.0000 | 0.0000 | 0.9180 |
| D | HN-400 | 7.1645 | 4.8091 | 2.8483 | 0.0000 | 14.8219 |
| D | HN-410 | 10.5995 | 7.0746 | 4.1193 | 0.4592 | 22.2526 |
| D | HN-420 | 3.8122 | 2.4346 | 1.2953 | 0.2296 | 7.7717 |
| D | K-1410 | 0.0700 | 0.0000 | 0.0000 | 0.0000 | 0.0700 |
| D | K-1412 | 0.0240 | 0.0000 | 0.0000 | 0.0000 | 0.0240 |
| D | K-1414 | 0.0940 | 0.0000 | 0.0000 | 0.0000 | 0.0940 |
| D | K-1420 | 0.0780 | 0.0000 | 0.0000 | 0.0000 | 0.0780 |
| D | K-1430 | 2.0500 | 0.0000 | 0.0000 | 0.0000 | 2.0500 |
| D | K-1432 | 2.3100 | 0.0000 | 0.0000 | 0.0000 | 2.3100 |
| D | K-1434 | 0.9900 | 0.0000 | 0.0000 | 0.0000 | 0.9900 |
| D | PB-100 | 21.4110 | 10.5164 | 6.4174 | 0.6800 | 39.0248 |
| D | PB-110 | 27.9206 | 13.4801 | 8.1375 | 1.1392 | 50.6774 |
| D | PB-120 | 27.2775 | 15.8250 | 9.4835 | 1.5592 | 54.1452 |

… (27 more rows in the original file)
