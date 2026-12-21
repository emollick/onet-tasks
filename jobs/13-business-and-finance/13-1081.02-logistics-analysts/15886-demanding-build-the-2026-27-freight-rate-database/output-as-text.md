# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Freight\_rate\_database.xlsx

[Open the file](output/Freight_rate_database.xlsx) · Excel workbook, 1.2 MB

**Sheet: Start**

| Brunot freight rate database |   |
|---|---|
| Five carriers, in effect August 1, 2026 through July 31, 2027 |   |
| Right now |   |
| Latest diesel index | \$3.742 for Monday Jul 20, 2026 |
| Budget | \$207,090 for Aug 2026 through Jul 2027, diesel flat at \$3.742 |
| Volume commitments | AWF: Met on plan. MVM: Met on plan. |
| Quote a shipment |   |
| Quote tab | Pick the ship-to, type up to four SKUs and quantities. It shows every carrier’s cost, marks the cheapest, says why a carrier can’t take it, and gives the carrier to book. |
| Every Monday |   |
| Diesel tab | Type the Monday date and the index on the next empty yellow row. Quotes for ship dates from that Monday on use it. Older quotes keep their own week’s index. |
| When a carrier sends new rates |   |
| 1. Rate tables | Paste the new rates under the last row of that carrier’s table (LTL rates, Fuel tables, Lakeland, Gateway, Tri-River or Classes) with a new table ID, such as MVM620-2027. Do not touch the old rows. |
| 2. Terms tab | Copy the carrier’s last version column into the next one. Change the start and end dates, the table IDs and any term that moved. If the old version ends early, change its end date too. |
| 3. Check | On the Quote tab, try a ship date before the change and one after. The first should show the old price and the second the new one. |
| Old rates | Stay in the tables with their dates. To see an old price, quote with the old ship date. |
| When something else changes |   |
| New ship-to or SKU | Add it on the next empty row of the Ship-tos or Items tab. It shows up in the quote drop-downs. |
| Change a default carrier | Ship-tos tab, column L. The quote and the Carrier plan both follow. |
| Tabs |   |
| Quote | Customer service quote sheet. |
| Carrier plan | Budget, business by carrier, volume commitments, default for each ship-to. |
| Last year priced | All 604 shipments from Jul 2025 to Jun 2026 at the new rates. This is where the budget comes from. |
| Last year lines | Weight, pallets, class and base charges for each line. |
| Diesel, Ship-tos, Items | Lists you keep up to date. |
| Terms | Every discount, minimum, limit and extra, with its source and dates. |
| LTL rates to Classes | Rate, zone, fuel and class tables. |
| Other charges | Contract charges that are not in the quote. |
| In effect, Quote calc | Working formulas. Nothing to type. |
| Yellow cells | are for typing. Everything else is a formula or a heading. |

**Sheet: Quote**

| Freight quote from Pittsburgh |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fill in the yellow cells. Everything else works itself out. |   |   |   |   |   |   |   |
|   | Ship-to | 1004  Cuyahoga Heat Treating, Cleveland |   |   |   |   |   |
|   | Ship date (blank = today) | 2026-08-03 | Regular dock delivery. Default carrier: AWF |   |   |   |   |
|   | Date used | 2026-08-03 | Diesel \$3.742, week of Jul 20, 2026. Newer index may be out: check the Diesel tab |   |   |   |   |
|   | SKU | Quantity | Unit | Pallets | Weight lb | Class for the BOL | Description |
|   | BC-3000 | 80 | BAG | 2 | 4496 | 50 | Brucast 3000 dense castable, 55 lb bag |
|   | FB8-1 | 16 | CTN | 1 | 608 | 175 | Ceramic fiber blanket 8 lb, 1in x 24in x 25ft |
|   | Total |   |   | 3 | 5104 |   | 201 cu ft, 25.4 lb per cu ft, 5 Lakeland positions |
|   | Book AWF, this ship-to’s default. MVM is only \$6.56 less, inside the 5% we allow before switching. |   |   |   |   |   |   |
|   | Carrier | Total cost |   | Before fuel | Fuel | Extras | Notes |
|   | AWF | 412.92 |   | 323.86 | 89.06 | 0 |   |
|   | MVM | 406.36 | CHEAPEST | 327.71 | 78.65 | 0 |   |
|   | Lakeland | 640 |   | 640 | 0 | 0 | 5 positions. Fuel is in the rate |
|   | Tri-River | 3825.44 |   | 3255.68 | 569.76 | 0 | By the piece, no pallets: 96 packages |
|   | Gateway | 875.54 |   | 825 | 50.54 | 0 | 1 truck. Needs a dock and forklift |
|   | Prices assume our standard pallets, one SKU per pallet. Delivery needs come from the Ship-tos tab. Put the class shown above on the bill of lading, not the one in the old item master. |   |   |   |   |   |   |
|   | The sheet is locked so formulas can’t be typed over. There is no password: Review &gt; Unprotect Sheet. |   |   |   |   |   |   |

**Sheet: Carrier plan**

| Carrier plan and freight budget, August 2026 through July 2027 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Last year’s shipments, minus the one-time furnace rebuild, at the new rates with everyone following the defaults. |   |   |   |   |   |   |   |   |   |
| Budget settings |   |   |   |   |   |   |   |   |   |
| Rates as of |   | 2026-08-01 | Leave at Aug 1, 2026 so later rate changes don’t move the budget. |   |   |   |   |   |   |
| Diesel index |   | 3.742 | Priya’s flat index. The Monday log does not touch it. |   |   |   |   |   |   |
| Switch away from the default only if another carrier is cheaper by more than |   | 0.05 | Used by the Quote tab too. Parcel is the exception: if Tri-River is cheapest, use it. |   |   |   |   |   |   |
| Budget: outbound freight we pay |   | 207090 |   |   |   |   |   |   |   |
| Carrier | Type | Shipments | Freight \$ | Share of \$ | Weight lb | Shipments last year | Billed last year \$ |   |   |
| AWF | LTL | 235 | 114232 | 0.5516 | 1124325 | 237 | 141508 |   |   |
| MVM | LTL | 88 | 23797.8 | 0.1149 | 161590 | 116 | 49237 |   |   |
| Lakeland | Pallet | 38 | 14912 | 0.072 | 47232 | 0 | 0 |   |   |
| Tri-River | Parcel | 152 | 9232.69 | 0.0446 | 20606 | 157 | 10285.7 |   |   |
| Gateway | Truckload | 39 | 44915.4 | 0.2169 | 812856 | 42 | 46176.7 |   |   |
| Total |   | 552 | 207090 | 1 | 2166609 | 552 | 247207 |   |   |
| Both columns leave out the rebuild and collect shipments. Last year was billed at last year’s rates and diesel. |   |   |   |   |   |   |   |   |   |
| Volume commitment |   | Plan | Needed | Cushion | Back-billed if missed \$ | Status |   |   |   |
| AWF Qualifying Revenue, \$ |   | 88441.1 | 85000 | 3441.11 | 18656.8 | Met |   |   |   |
| MVM shipments we pay for |   | 88 | 84 | 4 | 3859.83 | Met |   |   |   |
| AWF Qualifying Revenue is the net charge before fuel and extras. Capacity loads (Item 390) don’t count. |   |   |   |   |   |   |   |   |   |
| Not in the budget |   | Shipments | At new rates \$ |   |   |   |   |   |   |
| Maumee F2 furnace rebuild, Oct to Nov 2025 |   | 22 | 16472.1 |   |   |   |   |   |   |
| Collect, customer pays (Gary, Weirton) |   | 30 | 0 |   |   |   |   |   |   |
| All shipments last year |   | 604 |   |   |   |   |   |   |   |
| Default carrier by ship-to, and who gets the shipments under the plan |   |   |   |   |   |   |   |   |   |
| Ship-to | No. | Default carrier | AWF | MVM | Lakeland | Tri-River | Gateway | All shipments | Budget \$ |
| Cuyahoga Heat Treating, Cleveland OH | 1004 | AWF | 8 | 11 | 3 | 4 | 0 | 26 | 8271.6 |
| Nimishillen Steel Castings, Canton OH | 1009 | AWF | 11 | 6 | 2 | 3 | 2 | 24 | 7562.42 |
| Maumee Container Glass, Toledo OH | 1012 | MVM | 3 | 5 | 0 | 2 | 2 | 12 | 5216.99 |
| Scioto Industrial Furnace, Columbus OH | 1015 | AWF | 11 | 4 | 0 | 4 | 2 | 21 | 8648.84 |
| Great Miami Forge, Dayton OH | 1021 | AWF | 5 | 3 | 2 | 3 | 2 | 15 | 6934.15 |
| Mill Creek Boiler Service, Cincinnati OH | 1023 | MVM | 1 | 7 | 4 | 3 | 0 | 15 | 4535.13 |
| Mosquito Creek Alloys, Youngstown OH | 1027 | MVM | 1 | 8 | 0 | 5 | 3 | 17 | 5282.47 |
| Presque Isle Foundry, Erie PA | 1030 | AWF | 8 | 1 | 2 | 10 | 0 | 21 | 4733.82 |
| Tulpehocken Boiler &amp; Stack, Reading PA | 1033 | AWF | 8 | 1 | 3 | 3 | 2 | 17 | 6671.93 |
| Monocacy Heat Treat, Bethlehem PA | 1036 | MVM | 2 | 7 | 1 | 5 | 0 | 15 | 3290.09 |
| Codorus Kiln &amp; Furnace, York PA | 1038 | AWF | 3 | 3 | 1 | 4 | 3 | 14 | 4870.49 |
| Stonycreek Castings, Johnstown PA | 1041 | MVM | 0 | 8 | 1 | 4 | 0 | 13 | 3360.36 |
| Logan Valley School District - Boiler Plant, Altoona PA | 1044 | MVM | 0 | 3 | 0 | 3 | 0 | 6 | 1325.73 |
| Scajaquada Metalworks, Buffalo NY | 1047 | AWF | 9 | 0 | 3 | 8 | 0 | 20 | 5703.28 |
| Onondaga Ceramics, Syracuse NY | 1050 | AWF | 3 | 1 | 1 | 8 | 0 | 13 | 2759.34 |
| Irondequoit Furnace Repair, Rochester NY | 1052 | MVM | 0 | 6 | 1 | 5 | 0 | 12 | 3043.57 |
| Chemung Technical Glass, Corning NY | 1055 | AWF | 9 | 1 | 1 | 2 | 1 | 14 | 6496.12 |
| Rouge Thermal Systems, Detroit MI | 1058 | AWF | 16 | 3 | 1 | 4 | 1 | 25 | 10438.1 |
| Plaster Creek Die Casting, Grand Rapids MI | 1061 | AWF | 8 | 0 | 1 | 5 | 0 | 14 | 5303.43 |
| Tittabawassee Iron, Saginaw MI | 1063 | AWF | 8 | 1 | 3 | 3 | 1 | 16 | 7648.9 |
| Three Rivers Heat Treat, Fort Wayne IN | 1066 | AWF | 8 | 1 | 1 | 4 | 2 | 16 | 6284.93 |
| Eagle Creek Forge, Indianapolis IN | 1069 | AWF | 7 | 2 | 2 | 4 | 3 | 18 | 7385.67 |
| Calumet Ladle &amp; Tundish, Gary IN | 1072 | Collect, theirs | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| White River Aluminum, Muncie IN | 1074 | AWF | 7 | 2 | 0 | 2 | 3 | 14 | 6614.5 |
| Lake Calumet Furnace Co, Chicago IL | 1077 | AWF | 11 | 0 | 0 | 6 | 3 | 20 | 9827.69 |
| Kishwaukee Fastener Heat Treat, Rockford IL | 1080 | AWF | 9 | 0 | 0 | 3 | 0 | 12 | 6471.62 |
| Beargrass Boiler Works, Louisville KY | 1083 | AWF | 9 | 2 | 0 | 5 | 0 | 16 | 5267.01 |
| Guyandotte Alloy Casting, Huntington WV | 1086 | AWF | 8 | 1 | 0 | 5 | 1 | 15 | 5480.2 |
| Kings Creek Tin Plate, Weirton WV | 1088 | Collect, theirs | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Little Kanawha Glass, Parkersburg WV | 1091 | AWF | 5 | 1 | 0 | 5 | 2 | 13 | 3815.41 |
| Curtis Bay Industrial Insulation, Baltimore MD | 1094 | AWF | 7 | 0 | 2 | 7 | 2 | 18 | 6880.26 |
| Falling Creek Foundry, Richmond VA | 1097 | AWF | 8 | 0 | 0 | 3 | 1 | 12 | 4941.49 |
| Ironbound Furnace &amp; Kiln, Newark NJ | 1101 | AWF | 9 | 0 | 0 | 7 | 2 | 18 | 7265.68 |
| Cooper River Boiler Repair, Camden NJ | 1104 | AWF | 5 | 0 | 3 | 3 | 0 | 11 | 3699.16 |
| Quinsigamond Heat Treating, Worcester MA | 1107 | AWF | 10 | 0 | 0 | 0 | 0 | 10 | 6427.09 |

… (5 more rows in the original file)

**Sheet: Last year priced**

| Last year’s shipments priced at the new rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jul 2025 to Jun 2026 volume. Rates of Aug 1, 2026, diesel from the Carrier plan tab. The budget is the sum of column Y for rows marked “In budget”. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | In-budget totals | 247207 | 2166609 |   |   |   |   |
| Shipment | Ship date | Ship-to no. | Name | City | PO / ref | Terms | One-time job? | In budget? | Moved by last year | Billed last year \$ | Weight lb | Pallets | Cubic feet | AWF \$ | MVM \$ |
| S25070 | 2025-07-01 | 1004 | Cuyahoga Heat Treating | Cleveland, OH | PO 81642 | PPD |   | Y | AWF | 247.1 | 2309 | 3 | 99.4444 | 200.66 | 190.55 |
| S25071 | 2025-07-01 | 1094 | Curtis Bay Industrial Insulation | Baltimore, MD | PO 4270-2 | PPD |   | Y | AWF | 224.06 | 1503 | 2 | 65.5556 | 182.82 | no |
| S25072 | 2025-07-02 | 1027 | Mosquito Creek Alloys | Youngstown, OH | PO 94718 | PPD |   | Y | Tri-River | 11.57 | 64 | 1 | 16.1111 | 175.95 | 153.76 |
| S25073 | 2025-07-03 | 1009 | Nimishillen Steel Castings | Canton, OH | PO 7809-A | PPD |   | Y | MVM | 249.56 | 2736 | 1 | 46.1111 | 231.16 | 226.98 |
| S25074 | 2025-07-08 | 1023 | Mill Creek Boiler Service | Cincinnati, OH | PO 38647 | PPD |   | Y | AWF | 360.24 | 1919 | 2 | 77.2222 | 306.38 | 270.01 |
| S25075 | 2025-07-08 | 1094 | Curtis Bay Industrial Insulation | Baltimore, MD | P/O 1178-E | PPD |   | Y | Tri-River | 33.15 | 124 | 1 | 12.7778 | 175.95 | no |
| S25076 | 2025-07-09 | 1058 | Rouge Thermal Systems | Detroit, MI | PO 65841 | PPD |   | Y | AWF | 303.12 | 2248 | 1 | 46.1111 | 243.79 | 243.09 |
| S25077 | 2025-07-10 | 1086 | Guyandotte Alloy Casting | Huntington, WV | PO 52717 | PPD |   | Y | Tri-River | 38.04 | 96 | 1 | 16.1111 | 175.95 | 156.28 |
| S25078 | 2025-07-11 | 1012 | Maumee Container Glass | Toledo, OH | PO 80660 | PPD |   | Y | MVM | 826.23 | 9504 | 3 | 101.667 | 631.29 | 732.16 |
| S25079 | 2025-07-11 | 1036 | Monocacy Heat Treat | Bethlehem, PA | PO 7740-D | PPD |   | Y | MVM | 230.7 | 1503 | 2 | 65.5556 | 216.55 | 206.03 |
| S25080 | 2025-07-11 | 1055 | Chemung Technical Glass | Corning, NY | Req 2181-2 | PPD |   | Y | AWF | 301.36 | 928 | 1 | 83.8889 | 216.18 | 156.51 |
| S25081 | 2025-07-11 | 1086 | Guyandotte Alloy Casting | Huntington, WV | PO 4769-A | PPD |   | Y | MVM | 498.83 | 1216 | 2 | 218.167 | 445.92 | 463.62 |
| S25082 | 2025-07-11 | 1104 | Cooper River Boiler Repair | Camden, NJ | PO 38392 | PPD |   | Y | AWF | 423.12 | 1260 | 3 | 174.944 | 359.98 | no |
| S25083 | 2025-07-14 | 1055 | Chemung Technical Glass | Corning, NY | Req 7147-C | PPD |   | Y | Gateway | 893.26 | 8352 | 9 | 755 | 957.18 | no |
| S25084 | 2025-07-14 | 1061 | Plaster Creek Die Casting | Grand Rapids, MI | PO 15562 | PPD |   | Y | MVM | 665.22 | 736 | 2 | 206.667 | 637.92 | 614.37 |
| S25085 | 2025-07-14 | 1063 | Tittabawassee Iron | Saginaw, MI | PO 78438 | PPD |   | Y | AWF | 647.33 | 5472 | 2 | 92.2222 | 514.88 | 550.56 |
| S25086 | 2025-07-15 | 1015 | Scioto Industrial Furnace | Columbus, OH | PO 456-D | PPD |   | Y | MVM | 441.56 | 4176 | 2 | 123.333 | 363.22 | 393.77 |
| S25087 | 2025-07-15 | 1041 | Stonycreek Castings | Johnstown, PA | PO 76000 | PPD |   | Y | AWF | 365.34 | 2638 | 2 | 68.3333 | 308.44 | 296.96 |
| S25088 | 2025-07-15 | 1066 | Three Rivers Heat Treat | Fort Wayne, IN | PO 1508-D | PPD |   | Y | Tri-River | 55.65 | 102 | 1 | 32.0833 | 175.95 | 158.14 |
| S25089 | 2025-07-15 | 1091 | Little Kanawha Glass | Parkersburg, WV | PO 60784 | PPD |   | Y | AWF | 339.28 | 2136 | 4 | 324.333 | 279.1 | 370.31 |
| S25090 | 2025-07-16 | 1015 | Scioto Industrial Furnace | Columbus, OH | PO 33745 | PPD |   | Y | MVM | 276.53 | 2526 | 2 | 98.8889 | 243.41 | 247.37 |
| S25091 | 2025-07-17 | 1015 | Scioto Industrial Furnace | Columbus, OH | PO 77295 | PPD |   | Y | AWF | 234.43 | 1767 | 2 | 62.2222 | 192.72 | 195.86 |
| S25092 | 2025-07-17 | 1058 | Rouge Thermal Systems | Detroit, MI | P/O 6086-E | PPD |   | Y | AWF | 166.08 | 480 | 1 | 19.4444 | 175.95 | 160.02 |
| S25093 | 2025-07-17 | 1069 | Eagle Creek Forge | Indianapolis, IN | PO 24946 | PPD |   | Y | Tri-River | 51.09 | 105 | 1 | 22.2222 | 175.95 | 162.7 |
| S25094 | 2025-07-21 | 1004 | Cuyahoga Heat Treating | Cleveland, OH | Req 5890-6 | PPD |   | Y | MVM | 315.92 | 3396 | 2 | 72.2222 | 295.12 | 280.25 |
| S25095 | 2025-07-21 | 1047 | Scajaquada Metalworks | Buffalo, NY | PO 3885-2 | PPD |   | Y | Tri-River | 67.72 | 129 | 1 | 32.0833 | 175.95 | 156.84 |
| S25096 | 2025-07-21 | 1050 | Onondaga Ceramics | Syracuse, NY | P/O 446-C | PPD |   | Y | Tri-River | 111.9 | 188 | 1 | 32.0833 | 175.95 | 159.9 |
| S25097 | 2025-07-22 | 1009 | Nimishillen Steel Castings | Canton, OH | PO 13011 | PPD |   | Y | AWF | 399.76 | 4128 | 2 | 72.2222 | 317.17 | 334.17 |
| S25098 | 2025-07-22 | 1021 | Great Miami Forge | Dayton, OH | PO 86809 | PPD |   | Y | Tri-River | 23.7 | 75 | 1 | 32.0833 | 175.95 | 153.76 |
| S25099 | 2025-07-22 | 1080 | Kishwaukee Fastener Heat Treat | Rockford, IL | PO 28550 | PPD |   | Y | AWF | 1063.66 | 1920 | 4 | 436.333 | 825.96 | no |
| S25100 | 2025-07-22 | 1107 | Quinsigamond Heat Treating | Worcester, MA | PO 39384 | PPD |   | Y | AWF | 903.94 | 5660 | 5 | 306.861 | 728.17 | no |
| S25101 | 2025-07-28 | 1055 | Chemung Technical Glass | Corning, NY | Req 6996-A | PPD |   | Y | AWF | 1232.59 | 15600 | 5 | 141.667 | 982.81 | no |
| S25102 | 2025-07-29 | 1055 | Chemung Technical Glass | Corning, NY | PO 90203 | PPD |   | Y | Tri-River | 91.96 | 188 | 1 | 32.0833 | 205.95 | 156.51 |
| S25103 | 2025-07-29 | 1072 | Calumet Ladle &amp; Tundish | Gary, IN | P/O 8398-A | COL |   | N | Cust. carrier |   | 3396 | 2 | 72.2222 | 444.22 | 450.98 |
| S25104 | 2025-07-29 | 1086 | Guyandotte Alloy Casting | Huntington, WV | PO 1813-A | PPD |   | Y | Gateway | 914.55 | 2944 | 8 | 826.667 | 1807.15 | no |
| S25105 | 2025-07-29 | 1113 | Village Creek Pipe Foundry | Birmingham, AL | PO 42380 | PPD |   | Y | Tri-River | 38.93 | 92 | 1 | 19.4444 | 175.95 | no |
| S25106 | 2025-07-30 | 1038 | Codorus Kiln &amp; Furnace | York, PA | PO 38916 | PPD |   | Y | Tri-River | 12.34 | 64 | 1 | 16.1111 | 175.95 | 156.81 |
| S25107 | 2025-07-30 | 1063 | Tittabawassee Iron | Saginaw, MI | Req 6453-B | PPD |   | Y | AWF | 658.56 | 1216 | 2 | 218.167 | 541.02 | 506.49 |
| S25108 | 2025-07-31 | 1088 | Kings Creek Tin Plate | Weirton, WV | Req 5694-A | COL |   | N | Cust. carrier |   | 480 | 1 | 19.4444 | 175.95 | 153.76 |
| S25109 | 2025-07-31 | 1091 | Little Kanawha Glass | Parkersburg, WV | PO 75508 | PPD |   | Y | Gateway | 858.32 | 31200 | 10 | 283.333 | no | no |
| S25110 | 2025-08-04 | 1038 | Codorus Kiln &amp; Furnace | York, PA | P/O 7708-C | PPD |   | Y | Gateway | 905.4 | 5760 | 12 | 1309 | 2088.49 | no |
| S25111 | 2025-08-04 | 1080 | Kishwaukee Fastener Heat Treat | Rockford, IL | PO 13989 | PPD |   | Y | AWF | 268.46 | 1263 | 1 | 49.4444 | 213.68 | no |
| S25112 | 2025-08-05 | 1030 | Presque Isle Foundry | Erie, PA | Req 1069-E | PPD |   | Y | MVM | 303.81 | 3120 | 1 | 28.3333 | 260.74 | 279.06 |
| S25113 | 2025-08-05 | 1047 | Scajaquada Metalworks | Buffalo, NY | Req 6699-2 | PPD |   | Y | MVM | 466.57 | 3786 | 3 | 94.4444 | 384.34 | 415.98 |
| S25114 | 2025-08-05 | 1094 | Curtis Bay Industrial Insulation | Baltimore, MD | PO 224-A | PPD |   | Y | AWF | 555.22 | 1216 | 2 | 218.167 | 436.61 | no |
| S25115 | 2025-08-06 | 1072 | Calumet Ladle &amp; Tundish | Gary, IN | PO 16132 | COL |   | N | Cust. carrier |   | 66 | 1 | 15.2734 | 205.95 | 164.93 |
| S25116 | 2025-08-06 | 1077 | Lake Calumet Furnace Co | Chicago, IL | Req 1991-D | PPD |   | Y | Tri-River | 221.6 | 348 | 2 | 35 | 175.95 | no |
| S25117 | 2025-08-06 | 1083 | Beargrass Boiler Works | Louisville, KY | P/O 9640-A | PPD |   | Y | MVM | 350.61 | 608 | 1 | 109.083 | 325.25 | 318.8 |
| S25118 | 2025-08-06 | 1086 | Guyandotte Alloy Casting | Huntington, WV | PO 34034 | PPD |   | Y | Tri-River | 94.24 | 158 | 1 | 11.1111 | 175.95 | 156.28 |
| S25119 | 2025-08-07 | 1058 | Rouge Thermal Systems | Detroit, MI | PO 9657-2 | PPD |   | Y | MVM | 590.88 | 1440 | 3 | 327.25 | 552.25 | 518.95 |
| S25120 | 2025-08-07 | 1094 | Curtis Bay Industrial Insulation | Baltimore, MD | PO 96965 | PPD |   | Y | AWF | 974.47 | 12528 | 6 | 370 | 765.94 | no |
| S25121 | 2025-08-08 | 1047 | Scajaquada Metalworks | Buffalo, NY | PO 30755 | PPD |   | Y | MVM | 785.99 | 7112 | 4 | 241.667 | 636.37 | 718.31 |
| S25122 | 2025-08-08 | 1088 | Kings Creek Tin Plate | Weirton, WV | P/O 7927-6 | COL |   | N | Cust. carrier |   | 76 | 1 | 16.3889 | 175.95 | 153.76 |
| S25123 | 2025-08-11 | 1004 | Cuyahoga Heat Treating | Cleveland, OH | PO 22851 | PPD |   | Y | MVM | 361.1 | 4920 | 3 | 70 | 328.34 | 332.36 |
| S25124 | 2025-08-11 | 1033 | Tulpehocken Boiler &amp; Stack | Reading, PA | PO 131-B | PPD |   | Y | Tri-River | 25.25 | 80 | 1 | 16.1111 | 175.95 | 159.02 |
| S25125 | 2025-08-11 | 1058 | Rouge Thermal Systems | Detroit, MI | PO 4676-2 | PPD |   | Y | MVM | 396.81 | 3396 | 2 | 72.2222 | 368.28 | 367.21 |

… (548 more rows and more columns in the original file)

**Sheet: Last year lines**

| Last year’s shipment lines: weight, pallets, class and base charges |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Supports the next tab over. One row per SKU on each shipment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shipment | Line | SKU | Qty | Unit | Item row | Ship-to ZIP3 | Shipment weight lb | Lb per unit | Units per layer | Units per pallet | Pallet L x W sq in | Full pallets | Units left over | Pallets | Heaviest pallet lb |
| S25070 | 1 | IC-22 | 45 | BAG | 4 | 441 | 2309 | 40.5 | 5 | 30 | 1920 | 1 | 15 | 2 | 1263 |
| S25070 | 2 | MW-55 | 6 | PAIL | 9 | 441 | 2309 | 57 | 12 | 36 | 1920 | 0 | 6 | 1 | 390 |
| S25071 | 1 | IC-22 | 30 | BAG | 4 | 212 | 1503 | 40.5 | 5 | 30 | 1920 | 1 | 0 | 1 | 1263 |
| S25071 | 2 | MW-15 | 12 | PAIL | 10 | 212 | 1503 | 16 | 20 | 100 | 1920 | 0 | 12 | 1 | 240 |
| S25072 | 1 | MW-15 | 1 | PAIL | 10 | 445 | 64 | 16 | 20 | 100 | 1920 | 0 | 1 | 1 | 64 |
| S25073 | 1 | PR-85 | 48 | CTN | 5 | 447 | 2736 | 56 | 12 | 48 | 1920 | 1 | 0 | 1 | 2736 |
| S25074 | 1 | IC-22 | 45 | BAG | 4 | 452 | 1919 | 40.5 | 5 | 30 | 1920 | 1 | 15 | 2 | 1263 |
| S25075 | 1 | AV-310 | 2 | BOX | 19 | 212 | 124 | 38 | 12 | 96 | 1920 | 0 | 2 | 1 | 124 |
| S25076 | 1 | BC-3000 | 40 | BAG | 1 | 482 | 2248 | 55 | 5 | 40 | 1920 | 1 | 0 | 1 | 2248 |
| S25077 | 1 | MW-15 | 3 | PAIL | 10 | 257 | 96 | 16 | 20 | 100 | 1920 | 0 | 3 | 1 | 96 |
| S25078 | 1 | SD-9S | 1200 | PC | 6 | 436 | 9504 | 7.8 | 40 | 400 | 1920 | 3 | 0 | 3 | 3168 |
| S25079 | 1 | IC-22 | 30 | BAG | 4 | 180 | 1503 | 40.5 | 5 | 30 | 1920 | 1 | 0 | 1 | 1263 |
| S25079 | 2 | MW-15 | 12 | PAIL | 10 | 180 | 1503 | 16 | 20 | 100 | 1920 | 0 | 12 | 1 | 240 |
| S25080 | 1 | FBD-1 | 20 | CTN | 15 | 148 | 928 | 44 | 2 | 20 | 1920 | 1 | 0 | 1 | 928 |
| S25081 | 1 | FB8-1 | 32 | CTN | 11 | 257 | 1216 | 35 | 4 | 16 | 2016 | 2 | 0 | 2 | 608 |
| S25082 | 1 | FBK-40 | 24 | BAG | 17 | 081 | 1260 | 40.5 | 3 | 12 | 2016 | 2 | 0 | 2 | 534 |
| S25082 | 2 | AW-304 | 6 | BOX | 20 | 081 | 1260 | 24 | 12 | 96 | 1920 | 0 | 6 | 1 | 192 |
| S25083 | 1 | FBD-1 | 180 | CTN | 15 | 148 | 8352 | 44 | 2 | 20 | 1920 | 9 | 0 | 9 | 928 |
| S25084 | 1 | RS-6 | 32 | CTN | 18 | 495 | 736 | 20 | 4 | 16 | 2304 | 2 | 0 | 2 | 368 |
| S25085 | 1 | PR-85 | 96 | CTN | 5 | 486 | 5472 | 56 | 12 | 48 | 1920 | 2 | 0 | 2 | 2736 |
| S25086 | 1 | IFB-23 | 80 | CTN | 8 | 432 | 4176 | 51 | 8 | 40 | 1920 | 2 | 0 | 2 | 2088 |
| S25087 | 1 | BC-60LC | 40 | BAG | 2 | 159 | 2638 | 55 | 5 | 40 | 1920 | 1 | 0 | 1 | 2248 |
| S25087 | 2 | MW-55 | 6 | PAIL | 9 | 159 | 2638 | 57 | 12 | 36 | 1920 | 0 | 6 | 1 | 390 |
| S25088 | 1 | FB6-1 | 2 | CTN | 13 | 468 | 102 | 27 | 4 | 16 | 2016 | 0 | 2 | 1 | 102 |
| S25089 | 1 | FBK-40 | 48 | BAG | 17 | 261 | 2136 | 40.5 | 3 | 12 | 2016 | 4 | 0 | 4 | 534 |
| S25090 | 1 | IC-22 | 60 | BAG | 4 | 432 | 2526 | 40.5 | 5 | 30 | 1920 | 2 | 0 | 2 | 1263 |
| S25091 | 1 | IC-22 | 30 | BAG | 4 | 432 | 1767 | 40.5 | 5 | 30 | 1920 | 1 | 0 | 1 | 1263 |
| S25091 | 2 | AV-310 | 12 | BOX | 19 | 432 | 1767 | 38 | 12 | 96 | 1920 | 0 | 12 | 1 | 504 |
| S25092 | 1 | AW-304 | 18 | BOX | 20 | 482 | 480 | 24 | 12 | 96 | 1920 | 0 | 18 | 1 | 480 |
| S25093 | 1 | MW-55 | 1 | PAIL | 9 | 462 | 105 | 57 | 12 | 36 | 1920 | 0 | 1 | 1 | 105 |
| S25094 | 1 | BC-3000 | 60 | BAG | 1 | 441 | 3396 | 55 | 5 | 40 | 1920 | 1 | 20 | 2 | 2248 |
| S25095 | 1 | FB6-1 | 3 | CTN | 13 | 142 | 129 | 27 | 4 | 16 | 2016 | 0 | 3 | 1 | 129 |
| S25096 | 1 | FB8-1 | 4 | CTN | 11 | 132 | 188 | 35 | 4 | 16 | 2016 | 0 | 4 | 1 | 188 |
| S25097 | 1 | PR-85 | 72 | CTN | 5 | 447 | 4128 | 56 | 12 | 48 | 1920 | 1 | 24 | 2 | 2736 |
| S25098 | 1 | FB6-1 | 1 | CTN | 13 | 454 | 75 | 27 | 4 | 16 | 2016 | 0 | 1 | 1 | 75 |
| S25099 | 1 | FB6-1 | 64 | CTN | 13 | 611 | 1920 | 27 | 4 | 16 | 2016 | 4 | 0 | 4 | 480 |
| S25100 | 1 | IC-22 | 120 | BAG | 4 | 016 | 5660 | 40.5 | 5 | 30 | 1920 | 4 | 0 | 4 | 1263 |
| S25100 | 2 | FB8-1 | 16 | CTN | 11 | 016 | 5660 | 35 | 4 | 16 | 2016 | 1 | 0 | 1 | 608 |
| S25101 | 1 | HA70-9S | 1600 | PC | 7 | 148 | 15600 | 9.6 | 40 | 320 | 1920 | 5 | 0 | 5 | 3120 |
| S25102 | 1 | FB8-1 | 4 | CTN | 11 | 148 | 188 | 35 | 4 | 16 | 2016 | 0 | 4 | 1 | 188 |
| S25103 | 1 | BC-3000 | 60 | BAG | 1 | 464 | 3396 | 55 | 5 | 40 | 1920 | 1 | 20 | 2 | 2248 |
| S25104 | 1 | RS-6 | 128 | CTN | 18 | 257 | 2944 | 20 | 4 | 16 | 2304 | 8 | 0 | 8 | 368 |
| S25105 | 1 | FP-18 | 2 | CTN | 16 | 352 | 92 | 22 | 6 | 36 | 1920 | 0 | 2 | 1 | 92 |
| S25106 | 1 | MW-15 | 1 | PAIL | 10 | 174 | 64 | 16 | 20 | 100 | 1920 | 0 | 1 | 1 | 64 |
| S25107 | 1 | FB8-1 | 32 | CTN | 11 | 486 | 1216 | 35 | 4 | 16 | 2016 | 2 | 0 | 2 | 608 |
| S25108 | 1 | AW-304 | 18 | BOX | 20 | 260 | 480 | 24 | 12 | 96 | 1920 | 0 | 18 | 1 | 480 |
| S25109 | 1 | HA70-9S | 3200 | PC | 7 | 261 | 31200 | 9.6 | 40 | 320 | 1920 | 10 | 0 | 10 | 3120 |
| S25110 | 1 | FB6-1 | 192 | CTN | 13 | 174 | 5760 | 27 | 4 | 16 | 2016 | 12 | 0 | 12 | 480 |
| S25111 | 1 | IC-22 | 30 | BAG | 4 | 611 | 1263 | 40.5 | 5 | 30 | 1920 | 1 | 0 | 1 | 1263 |
| S25112 | 1 | HA70-9S | 320 | PC | 7 | 165 | 3120 | 9.6 | 40 | 320 | 1920 | 1 | 0 | 1 | 3120 |
| S25113 | 1 | BC-60LC | 60 | BAG | 2 | 142 | 3786 | 55 | 5 | 40 | 1920 | 1 | 20 | 2 | 2248 |
| S25113 | 2 | MW-55 | 6 | PAIL | 9 | 142 | 3786 | 57 | 12 | 36 | 1920 | 0 | 6 | 1 | 390 |
| S25114 | 1 | FB8-2 | 32 | CTN | 12 | 212 | 1216 | 35 | 4 | 16 | 2016 | 2 | 0 | 2 | 608 |
| S25115 | 1 | TG-SS | 1 | CTN | 22 | 464 | 66 | 18 | 6 | 48 | 2295 | 0 | 1 | 1 | 66 |
| S25116 | 1 | AW-304 | 1 | BOX | 20 | 606 | 348 | 24 | 12 | 96 | 1920 | 0 | 1 | 1 | 72 |
| S25116 | 2 | MW-55 | 4 | PAIL | 9 | 606 | 348 | 57 | 12 | 36 | 1920 | 0 | 4 | 1 | 276 |
| S25117 | 1 | FB8-1 | 16 | CTN | 11 | 402 | 608 | 35 | 4 | 16 | 2016 | 1 | 0 | 1 | 608 |

… (708 more rows and more columns in the original file)

**Sheet: Diesel**

| US on-highway diesel average, Monday index |   |   |   |   |
|---|---|---|---|---|
| Every Monday: type the date and the index on the next empty yellow row. Nothing else to do. Keep the old rows. |   |   |   |   |
| Monday | Index, \$ per gallon | Logged by | Latest index logged | 2026-07-20 |
| 2025-06-30 | 3.627 | lo |   | 3.742 |
| 2025-07-07 | 3.615 | lo |   |   |
| 2025-07-14 | 3.62 | re | Go to the next empty row |   |
| 2025-07-21 | 3.63 | lo |   |   |
| 2025-07-28 | 3.64 | lo |   |   |
| 2025-08-04 | 3.672 | re |   |   |
| 2025-08-11 | 3.693 | lo |   |   |
| 2025-08-18 | 3.686 | lo |   |   |
| 2025-08-25 | 3.71 | re |   |   |
| 2025-09-01 | 3.697 | lo |   |   |
| 2025-09-08 | 3.679 | lo |   |   |
| 2025-09-15 | 3.701 | re |   |   |
| 2025-09-22 | 3.693 | lo |   |   |
| 2025-09-29 | 3.669 | lo |   |   |
| 2025-10-06 | 3.653 | re |   |   |
| 2025-10-13 | 3.687 | lo |   |   |
| 2025-10-20 | 3.654 | lo |   |   |
| 2025-10-27 | 3.63 | re |   |   |
| 2025-11-03 | 3.65 | lo |   |   |
| 2025-11-10 | 3.66 | lo |   |   |
| 2025-11-17 | 3.636 | re |   |   |
| 2025-11-24 | 3.603 | lo |   |   |
| 2025-12-01 | 3.596 | lo |   |   |
| 2025-12-08 | 3.586 | re |   |   |
| 2025-12-15 | 3.602 | lo |   |   |
| 2025-12-22 | 3.62 | lo |   |   |
| 2025-12-29 | 3.586 | re |   |   |
| 2026-01-05 | 3.591 | lo |   |   |
| 2026-01-12 | 3.599 | lo |   |   |
| 2026-01-19 | 3.617 | re |   |   |
| 2026-01-26 | 3.622 | lo |   |   |
| 2026-02-02 | 3.589 | lo |   |   |
| 2026-02-09 | 3.619 | re |   |   |
| 2026-02-16 | 3.646 | lo |   |   |
| 2026-02-23 | 3.61 | lo |   |   |
| 2026-03-02 | 3.614 | re |   |   |
| 2026-03-09 | 3.615 | lo |   |   |
| 2026-03-16 | 3.61 | lo |   |   |
| 2026-03-23 | 3.633 | re |   |   |
| 2026-03-30 | 3.62 | lo |   |   |
| 2026-04-06 | 3.601 | lo |   |   |
| 2026-04-13 | 3.623 | re |   |   |
| 2026-04-20 | 3.603 | lo |   |   |
| 2026-04-27 | 3.619 | lo |   |   |
| 2026-05-04 | 3.645 | re |   |   |
| 2026-05-11 | 3.67 | lo |   |   |
| 2026-05-18 | 3.658 | lo |   |   |
| 2026-05-25 | 3.666 | re |   |   |
| 2026-06-01 | 3.695 | lo |   |   |
| 2026-06-08 | 3.733 | lo |   |   |
| 2026-06-15 | 3.717 | re |   |   |
| 2026-06-22 | 3.744 | lo |   |   |
| 2026-06-29 | 3.768 | lo |   |   |
| 2026-07-06 | 3.751 | re |   |   |
| 2026-07-13 | 3.729 | lo |   |   |
| 2026-07-20 | 3.742 | lo |   |   |

… (99 more rows in the original file)

**Sheet: Ship-tos**

| Ship-tos, delivery needs and default carrier |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a default in column L and both the quote and the plan follow. Add a new ship-to on the next empty row. |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick-list name | Ship-to no. | Name | City | ST | ZIP | ZIP3 | Terms | Liftgate | Appointment or notify | Limited access | Default carrier | Notes |
| 1004  Cuyahoga Heat Treating, Cleveland | 1004 | Cuyahoga Heat Treating | Cleveland | OH | 44105 | 441 | PPD | N | N | N | AWF |   |
| 1009  Nimishillen Steel Castings, Canton | 1009 | Nimishillen Steel Castings | Canton | OH | 44706 | 447 | PPD | N | N | N | AWF |   |
| 1012  Maumee Container Glass, Toledo | 1012 | Maumee Container Glass | Toledo | OH | 43611 | 436 | PPD | N | Y | N | MVM | F2 melter rebuilt Oct-Nov 2025, F2 last done 2013. F1 is next, plant says 2032 or later. Between rebuilds they only buy repair stock. |
| 1015  Scioto Industrial Furnace, Columbus | 1015 | Scioto Industrial Furnace | Columbus | OH | 43207 | 432 | PPD | N | N | N | AWF |   |
| 1021  Great Miami Forge, Dayton | 1021 | Great Miami Forge | Dayton | OH | 45402 | 454 | PPD | N | N | N | AWF |   |
| 1023  Mill Creek Boiler Service, Cincinnati | 1023 | Mill Creek Boiler Service | Cincinnati | OH | 45215 | 452 | PPD | Y | N | N | MVM | Street delivery only, no dock |
| 1027  Mosquito Creek Alloys, Youngstown | 1027 | Mosquito Creek Alloys | Youngstown | OH | 44502 | 445 | PPD | N | N | N | MVM |   |
| 1030  Presque Isle Foundry, Erie | 1030 | Presque Isle Foundry | Erie | PA | 16501 | 165 | PPD | N | N | N | AWF |   |
| 1033  Tulpehocken Boiler &amp; Stack, Reading | 1033 | Tulpehocken Boiler &amp; Stack | Reading | PA | 19601 | 196 | PPD | N | N | N | AWF |   |
| 1036  Monocacy Heat Treat, Bethlehem | 1036 | Monocacy Heat Treat | Bethlehem | PA | 18015 | 180 | PPD | N | Y | N | MVM |   |
| 1038  Codorus Kiln &amp; Furnace, York | 1038 | Codorus Kiln &amp; Furnace | York | PA | 17404 | 174 | PPD | N | N | N | AWF |   |
| 1041  Stonycreek Castings, Johnstown | 1041 | Stonycreek Castings | Johnstown | PA | 15902 | 159 | PPD | Y | N | N | MVM | No dock |
| 1044  Logan Valley School District - Boiler Plant, Altoona | 1044 | Logan Valley School District - Boiler Plant | Altoona | PA | 16601 | 166 | PPD | Y | N | Y | MVM | School, deliver 7-2 |
| 1047  Scajaquada Metalworks, Buffalo | 1047 | Scajaquada Metalworks | Buffalo | NY | 14207 | 142 | PPD | N | N | N | AWF |   |
| 1050  Onondaga Ceramics, Syracuse | 1050 | Onondaga Ceramics | Syracuse | NY | 13204 | 132 | PPD | N | N | N | AWF |   |
| 1052  Irondequoit Furnace Repair, Rochester | 1052 | Irondequoit Furnace Repair | Rochester | NY | 14606 | 146 | PPD | Y | N | N | MVM | No dock |
| 1055  Chemung Technical Glass, Corning | 1055 | Chemung Technical Glass | Corning | NY | 14830 | 148 | PPD | N | Y | N | AWF |   |
| 1058  Rouge Thermal Systems, Detroit | 1058 | Rouge Thermal Systems | Detroit | MI | 48209 | 482 | PPD | N | N | N | AWF |   |
| 1061  Plaster Creek Die Casting, Grand Rapids | 1061 | Plaster Creek Die Casting | Grand Rapids | MI | 49503 | 495 | PPD | N | N | N | AWF |   |
| 1063  Tittabawassee Iron, Saginaw | 1063 | Tittabawassee Iron | Saginaw | MI | 48601 | 486 | PPD | N | N | N | AWF |   |
| 1066  Three Rivers Heat Treat, Fort Wayne | 1066 | Three Rivers Heat Treat | Fort Wayne | IN | 46803 | 468 | PPD | N | N | N | AWF |   |
| 1069  Eagle Creek Forge, Indianapolis | 1069 | Eagle Creek Forge | Indianapolis | IN | 46241 | 462 | PPD | N | N | N | AWF |   |
| 1072  Calumet Ladle &amp; Tundish, Gary | 1072 | Calumet Ladle &amp; Tundish | Gary | IN | 46402 | 464 | COL | N | Y | N | Collect | Collect on their account. We do not pay this freight. |
| 1074  White River Aluminum, Muncie | 1074 | White River Aluminum | Muncie | IN | 47302 | 473 | PPD | N | N | N | AWF |   |
| 1077  Lake Calumet Furnace Co, Chicago | 1077 | Lake Calumet Furnace Co | Chicago | IL | 60617 | 606 | PPD | N | N | N | AWF |   |
| 1080  Kishwaukee Fastener Heat Treat, Rockford | 1080 | Kishwaukee Fastener Heat Treat | Rockford | IL | 61104 | 611 | PPD | N | N | N | AWF |   |
| 1083  Beargrass Boiler Works, Louisville | 1083 | Beargrass Boiler Works | Louisville | KY | 40210 | 402 | PPD | N | N | N | AWF |   |
| 1086  Guyandotte Alloy Casting, Huntington | 1086 | Guyandotte Alloy Casting | Huntington | WV | 25702 | 257 | PPD | N | N | N | AWF |   |
| 1088  Kings Creek Tin Plate, Weirton | 1088 | Kings Creek Tin Plate | Weirton | WV | 26062 | 260 | COL | N | N | N | Collect | Collect, their truck or their carrier |
| 1091  Little Kanawha Glass, Parkersburg | 1091 | Little Kanawha Glass | Parkersburg | WV | 26101 | 261 | PPD | N | N | N | AWF |   |
| 1094  Curtis Bay Industrial Insulation, Baltimore | 1094 | Curtis Bay Industrial Insulation | Baltimore | MD | 21224 | 212 | PPD | N | N | N | AWF |   |
| 1097  Falling Creek Foundry, Richmond | 1097 | Falling Creek Foundry | Richmond | VA | 23224 | 232 | PPD | N | N | N | AWF |   |
| 1101  Ironbound Furnace &amp; Kiln, Newark | 1101 | Ironbound Furnace &amp; Kiln | Newark | NJ | 07105 | 071 | PPD | N | N | N | AWF |   |
| 1104  Cooper River Boiler Repair, Camden | 1104 | Cooper River Boiler Repair | Camden | NJ | 08105 | 081 | PPD | Y | Y | N | AWF | No dock, call driver ahead. (Appointment was N in the old list. Set to Y because calling ahead is a paid notify at AWF.) |
| 1107  Quinsigamond Heat Treating, Worcester | 1107 | Quinsigamond Heat Treating | Worcester | MA | 01604 | 016 | PPD | N | N | N | AWF |   |
| 1110  Naugatuck Brass &amp; Casting, Waterbury | 1110 | Naugatuck Brass &amp; Casting | Waterbury | CT | 06704 | 067 | PPD | N | N | N | AWF |   |
| 1113  Village Creek Pipe Foundry, Birmingham | 1113 | Village Creek Pipe Foundry | Birmingham | AL | 35207 | 352 | PPD | N | N | N | AWF |   |
| 1116  Citico Creek Furnace, Chattanooga | 1116 | Citico Creek Furnace | Chattanooga | TN | 37406 | 374 | PPD | N | N | Y | AWF | Deliveries through TVA gate, limited access |

… (65 more rows in the original file)

**Sheet: Items**

| Items and palletizing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the item master and warehouse standard rev 6. Add a new SKU on the next empty row. White columns are formulas: copy them down. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Description | Family | Sales unit | Gross lb per unit | Unit L in | Unit W in | Unit H in | Class on file (Mar 2023) | Class basis | OK to ship parcel | Units per layer | Max layers | Units per full pallet | Loaded L in | Loaded W in |
| BC-3000 | Brucast 3000 dense castable, 55 lb bag | Castable | BAG | 55 | 22 | 15 | 4.5 | 50 | COMM | Y | 5 | 8 | 40 | 48 | 40 |
| BC-60LC | Brucast 60 LC low-cement castable, 55 lb bag | Castable | BAG | 55 | 22 | 15 | 4.5 | 50 | COMM | Y | 5 | 8 | 40 | 48 | 40 |
| BG-2600 | Brugun 2600 gunning mix, 55 lb bag | Castable | BAG | 55 | 22 | 15 | 4.5 | 50 | COMM | Y | 5 | 8 | 40 | 48 | 40 |
| IC-22 | Insulcast 22 LW insulating castable, 40 lb bag | Castable | BAG | 40.5 | 24 | 16 | 6.5 | 65 | COMM | Y | 5 | 6 | 30 | 48 | 40 |
| PR-85 | Plastic ram 85% Al2O3, 55 lb carton | Castable | CTN | 56 | 13 | 9.5 | 9 | 50 | COMM | Y | 12 | 4 | 48 | 48 | 40 |
| SD-9S | Super duty 9in straight, 9 x 4.5 x 2.5 | Brick | PC | 7.8 | 9 | 4.5 | 2.5 | 50 | COMM | N | 40 | 10 | 400 | 48 | 40 |
| HA70-9S | 70% alumina 9in straight, 9 x 4.5 x 2.5 | Brick | PC | 9.6 | 9 | 4.5 | 2.5 | 50 | COMM | N | 40 | 8 | 320 | 48 | 40 |
| IFB-23 | Insulating firebrick K-23 straights, carton of 24 | Brick | CTN | 51 | 24 | 10 | 10 | 60 | COMM | Y | 8 | 5 | 40 | 48 | 40 |
| MW-55 | Air-set wet mortar, 55 lb pail | Mortar | PAIL | 57 | 12 | 12 | 14.5 | 55 | COMM | Y | 12 | 3 | 36 | 48 | 40 |
| MW-15 | Air-set wet mortar, 15 lb pail | Mortar | PAIL | 16 | 8.5 | 8.5 | 9 | 55 | COMM | Y | 20 | 5 | 100 | 48 | 40 |
| FB8-1 | Ceramic fiber blanket 8 lb, 1in x 24in x 25ft | Fiber | CTN | 35 | 22 | 18 | 22 | 100 | DENS | Y | 4 | 4 | 16 | 48 | 42 |
| FB8-2 | Ceramic fiber blanket 8 lb, 2in x 24in x 12.5ft | Fiber | CTN | 35 | 22 | 18 | 22 | 100 | DENS | Y | 4 | 4 | 16 | 48 | 42 |
| FB6-1 | Ceramic fiber blanket 6 lb, 1in x 24in x 25ft | Fiber | CTN | 27 | 22 | 18 | 22 | 100 | DENS | Y | 4 | 4 | 16 | 48 | 42 |
| FM-10 | Fiber modules 10 lb, 12 x 12 x 8, carton of 8 | Fiber | CTN | 58 | 24 | 20 | 19 | 100 | DENS | Y | 4 | 4 | 16 | 48 | 40 |
| FBD-1 | Ceramic fiber board 1in x 24in x 40in, carton of 4 | Fiber | CTN | 44 | 40 | 24 | 7 | 100 | DENS | Y | 2 | 10 | 20 | 48 | 40 |
| FP-18 | Ceramic fiber paper 1/8in roll | Fiber | CTN | 22 | 24 | 12 | 12 | 100 | DENS | Y | 6 | 6 | 36 | 48 | 40 |
| FBK-40 | Bulk ceramic fiber, 40 lb compressed bag | Fiber | BAG | 40.5 | 26 | 20 | 16 | 100 | DENS | Y | 3 | 4 | 12 | 48 | 42 |
| RS-6 | Vacuum-formed riser sleeves 6in, carton of 24 | Fiber | CTN | 20 | 24 | 24 | 18 | 100 | DENS | Y | 4 | 4 | 16 | 48 | 48 |
| AV-310 | 310SS V-anchors 1/4in x 4in, box of 250 | Anchor | BOX | 38 | 14 | 10 | 6 | 60 | COMM | Y | 12 | 8 | 96 | 48 | 40 |
| AW-304 | 304SS wavy anchors 3/16in, box of 300 | Anchor | BOX | 24 | 12 | 10 | 6 | 60 | COMM | Y | 12 | 8 | 96 | 48 | 40 |
| RG-12 | Fiberglass rope gasket 1/2in x 200ft spool | Gasket | SPL | 14 | 14 | 14 | 9.25 | 85 | COMM | Y | 6 | 6 | 36 | 48 | 40 |
| TG-SS | Thermocouple guard tubes, SS, carton | Gasket | CTN | 18 | 51 | 7.5 | 6 | 70 | COMM | Y | 6 | 8 | 48 | 51 | 45 |
| Orange = the class on file is wrong. Fiber is classed on density, and class 100 from 2023 no longer fits. A part pallet can land in a different class, so use the class the Quote tab shows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Terms**

| Contract terms by carrier |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is one version of a carrier’s terms. New terms: copy that carrier’s last column into the next one, change the start date and whatever moved. The quote picks the version by ship date. |   |   |   |   |   |   |   |   |   |   |   |
| Carrier | Term | Unit | Where it comes from | Version 1 | Version 2 | Version 3 | Version 4 | Version 5 | Version 6 | Version 7 | Version 8 |
| AWF |   |   |   |   |   |   |   |   |   |   |   |
| AWF | Starts | date | Agreement AWF-15225-0388, Section 1 | 2026-08-01 |   |   |   |   |   |   |   |
| AWF | Ends | date | Agreement AWF-15225-0388, Section 1 | 2027-07-31 |   |   |   |   |   |   |   |
| AWF | Agreement |   |   | AWF-15225-0388 |   |   |   |   |   |   |   |
| AWF | Base rate table ID | LTL rates tab | Agreement AWF-15225-0388, Section 3 (NCT 504-C) | NCT504-C |   |   |   |   |   |   |   |
| AWF | Fuel table ID | Fuel tables tab | AWF 100-K Item 500 | AWF-100K-500 |   |   |   |   |   |   |   |
| AWF | FAK table ID | Classes tab | Agreement AWF-15225-0388, Section 5 | AWF-0388-FAK |   |   |   |   |   |   |   |
| AWF | Discount billed (Level 2) | % off base | Agreement AWF-15225-0388, Section 4 | 0.76 |   |   |   |   |   |   |   |
| AWF | Discount if volume is missed (Level 1) | % off base | Agreement AWF-15225-0388, Section 4 and 8.3 | 0.72 |   |   |   |   |   |   |   |
| AWF | Net minimum charge | \$ per shipment | Agreement AWF-15225-0388, Section 4 | 138 |   |   |   |   |   |   |   |
| AWF | Weight must be under | lb | Agreement AWF-15225-0388, Section 2 | 20000 |   |   |   |   |   |   |   |
| AWF | Rate as next weight group when that is cheaper | Y / N | Not in our extract. Assumed from last year’s bills | Y |   |   |   |   |   |   |   |
| AWF | Liftgate | \$ per shipment | Agreement AWF-15225-0388, Section 6 | 95 |   |   |   |   |   |   |   |
| AWF | Limited access | \$ per shipment | Agreement AWF-15225-0388, Section 6 | 110 |   |   |   |   |   |   |   |
| AWF | Appointment or notify | \$ per shipment | Agreement AWF-15225-0388, Section 6 | 30 |   |   |   |   |   |   |   |
| AWF | Heaviest pallet a liftgate takes | lb | AWF 100-K Item 610 | 2500 |   |   |   |   |   |   |   |
| AWF | Capacity load: cubic feet at or above | cu ft | AWF 100-K Item 390 | 750 |   |   |   |   |   |   |   |
| AWF | Capacity load: density below | lb/cu ft | AWF 100-K Item 390 | 6 |   |   |   |   |   |   |   |
| AWF | Capacity load: rated at class | class | AWF 100-K Item 390 | 125 |   |   |   |   |   |   |   |
| AWF | Capacity load: weight charged | lb per cu ft | AWF 100-K Item 390 | 6 |   |   |   |   |   |   |   |
| AWF | Capacity load: discount | % off base | AWF 100-K Item 390 | 0.6 |   |   |   |   |   |   |   |
| AWF | Qualifying Revenue needed for Level 2 | \$ per year | Agreement AWF-15225-0388, Section 8.1 | 85000 |   |   |   |   |   |   |   |
| MVM |   |   |   |   |   |   |   |   |   |   |   |
| MVM | Starts | date | Letter MVM-P-6127, heading | 2026-08-01 |   |   |   |   |   |   |   |
| MVM | Ends | date | Letter MVM-P-6127, heading | 2027-07-31 |   |   |   |   |   |   |   |
| MVM | Agreement |   |   | MVM-P-6127 |   |   |   |   |   |   |   |
| MVM | Base rate table ID | LTL rates tab | Letter MVM-P-6127, Base | MVM620-2026 |   |   |   |   |   |   |   |
| MVM | Fuel table ID | Fuel tables tab | Letter MVM-P-6127, Fuel | MVM-P6127-FSC |   |   |   |   |   |   |   |
| MVM | FAK table ID | Classes tab | Letter MVM-P-6127, FAK | MVM-P6127-FAK |   |   |   |   |   |   |   |
| MVM | Discount billed | % off base | Letter MVM-P-6127, Discount | 0.805 |   |   |   |   |   |   |   |
| MVM | Discount if volume is missed | % off base | Letter MVM-P-6127, Volume | 0.77 |   |   |   |   |   |   |   |
| MVM | Net minimum charge | \$ per shipment | Letter MVM-P-6127, Discount | 124 |   |   |   |   |   |   |   |
| MVM | Weight must be under | lb | Letter MVM-P-6127, What fits | 10000 |   |   |   |   |   |   |   |
| MVM | Most pallets | pallet spaces | Letter MVM-P-6127, What fits | 6 |   |   |   |   |   |   |   |
| MVM | Rate as next weight group when that is cheaper | Y / N | Not in the letter. Assumed from last year’s bills | Y |   |   |   |   |   |   |   |
| MVM | Liftgate | \$ per shipment | Letter MVM-P-6127, Extras | 70 |   |   |   |   |   |   |   |
| MVM | Limited access | \$ per shipment | Letter MVM-P-6127, Extras | 85 |   |   |   |   |   |   |   |
| MVM | Appointment | \$ per shipment | Letter MVM-P-6127, Extras | 0 |   |   |   |   |   |   |   |
| MVM | Shipments needed to keep the discount | per year | Letter MVM-P-6127, Volume | 84 |   |   |   |   |   |   |   |
| Lakeland |   |   |   |   |   |   |   |   |   |   |   |
| Lakeland | Starts | date | Rate card LPN-Q-20718, line 2 | 2026-08-01 |   |   |   |   |   |   |   |
| Lakeland | Ends | date | Rate card LPN-Q-20718, line 2 | 2027-07-31 |   |   |   |   |   |   |   |
| Lakeland | Quote |   |   | LPN-Q-20718 |   |   |   |   |   |   |   |
| Lakeland | Rate and zone table ID | Lakeland tab | Rate card LPN-Q-20718, Zones | LPN-20718 |   |   |   |   |   |   |   |
| Lakeland | Most positions | positions | Rate card LPN-Q-20718, term 3 | 6 |   |   |   |   |   |   |   |
| Lakeland | Pallet counts as two positions over | lb | Rate card LPN-Q-20718, term 2 | 1500 |   |   |   |   |   |   |   |
| Lakeland | Largest footprint, each side | in | Rate card LPN-Q-20718, term 1 | 48 |   |   |   |   |   |   |   |
| Lakeland | Tallest pallet | in | Rate card LPN-Q-20718, term 1 | 96 |   |   |   |   |   |   |   |
| Lakeland | Liftgate | \$ per shipment | Rate card LPN-Q-20718, term 5 | 45 |   |   |   |   |   |   |   |
| Lakeland | Limited access | \$ per shipment | Rate card LPN-Q-20718, term 5 | 95 |   |   |   |   |   |   |   |
| Lakeland | Appointment | \$ per shipment | Rate card LPN-Q-20718, term 5 | 20 |   |   |   |   |   |   |   |
| Tri-River |   |   |   |   |   |   |   |   |   |   |   |
| Tri-River | Starts | date | Pricing letter 4471-BRS, heading | 2026-08-01 |   |   |   |   |   |   |   |
| Tri-River | Ends | date | Pricing letter 4471-BRS, heading | 2027-07-31 |   |   |   |   |   |   |   |
| Tri-River | Pricing letter |   |   | 4471-BRS |   |   |   |   |   |   |   |
| Tri-River | List and zone table ID | Tri-River tab | 2026 Ground list | TRP-2026 |   |   |   |   |   |   |   |
| Tri-River | Discount table ID | Tri-River tab | Pricing letter 4471-BRS, Rates | TRP-4471 |   |   |   |   |   |   |   |

… (29 more rows in the original file)

**Sheet: LTL rates**

| LTL base rates, from Pittsburgh ZIP3 152 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dollars per 100 lb by class and weight group. New tariff: paste its rows under the last row with a new table ID, then point to that ID on the Terms tab. Never overwrite old rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Table ID | Tariff | Tariff effective | Origin ZIP3 | Dest ZIP3 | ST | Class | MC (minimum charge) | L5C (under 500 lb) | M5C (500+) | M1M (1,000+) | M2M (2,000+) | M5M (5,000+) | M10M (10,000+) |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 50 |   | 75.71 | 59.52 | 45.56 | 38.01 | 28.56 | 22.8 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 55 |   | 81.59 | 64.16 | 49.39 | 40.9 | 30.71 | 24.62 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 60 |   | 88.71 | 69.6 | 53.4 | 44.33 | 33.38 | 26.74 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 65 |   | 95.09 | 74.22 | 57.1 | 47.47 | 35.87 | 28.67 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 70 |   | 102.59 | 80.35 | 61.49 | 51.26 | 38.54 | 30.87 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 77.5 |   | 112.3 | 87.79 | 67.7 | 56.2 | 42.08 | 33.88 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 85 |   | 122.86 | 95.76 | 73.61 | 61.26 | 46.29 | 36.92 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 92.5 |   | 135.32 | 105.16 | 81.29 | 67.4 | 50.78 | 40.62 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 100 |   | 151.16 | 118.41 | 91 | 75.67 | 57.03 | 45.48 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 110 |   | 167.16 | 130.59 | 100.02 | 83.15 | 62.53 | 50.24 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 125 |   | 187.61 | 146.98 | 112.99 | 93.63 | 70.91 | 56.39 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 150 |   | 222.85 | 175.09 | 135.03 | 111.3 | 84.14 | 67.4 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 175 |   | 260.89 | 204.44 | 157.05 | 130.7 | 98.19 | 78.32 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 200 |   | 298.15 | 232.38 | 179.17 | 148.4 | 111.64 | 89.73 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 250 |   | 372.1 | 290.12 | 222.96 | 185.8 | 139.86 | 111.84 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 300 |   | 445.77 | 347.42 | 268.11 | 223.44 | 167.42 | 134.57 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 400 |   | 592.39 | 463.7 | 356.79 | 296.82 | 224.07 | 179.18 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 011 | MA | 500 |   | 743.94 | 581.71 | 448.52 | 372.11 | 278.91 | 222.88 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 50 |   | 78.86 | 62.11 | 47.67 | 39.54 | 29.81 | 23.88 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 55 |   | 85.51 | 66.67 | 51.63 | 42.56 | 32.05 | 25.65 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 60 |   | 92.43 | 72.53 | 55.56 | 46.12 | 34.81 | 27.94 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 65 |   | 98.94 | 78.01 | 59.69 | 49.8 | 37.3 | 30.01 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 70 |   | 107.14 | 83.9 | 64.37 | 53.55 | 40.27 | 32.02 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 77.5 |   | 117 | 91.54 | 70.42 | 58.5 | 44.05 | 35.21 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 85 |   | 127.7 | 100.24 | 77.03 | 64.21 | 48.03 | 38.46 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 92.5 |   | 140.78 | 109.83 | 84.62 | 70.47 | 53.18 | 42.34 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 100 |   | 157.51 | 123.78 | 95.14 | 78.94 | 59.59 | 47.58 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 110 |   | 173.71 | 136.4 | 104.79 | 87.01 | 65.4 | 52.37 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 125 |   | 196.26 | 154.1 | 118.39 | 98.36 | 74.01 | 58.83 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 150 |   | 232.88 | 182.25 | 140.43 | 116.86 | 87.95 | 70.01 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 175 |   | 270.97 | 212.65 | 163.21 | 136.04 | 102.14 | 82.23 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 200 |   | 311.09 | 243.79 | 187.06 | 155.31 | 116.63 | 93.49 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 250 |   | 388.83 | 304.48 | 233.79 | 193.96 | 145.42 | 117.14 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 300 |   | 466.3 | 363.45 | 280.28 | 232.01 | 175.56 | 139.77 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 400 |   | 621.67 | 486.99 | 372.44 | 310.49 | 232.5 | 186.42 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 016 | MA | 500 |   | 772.86 | 606.18 | 467.1 | 386.38 | 291.76 | 233.16 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 50 |   | 70.97 | 55.51 | 42.83 | 35.47 | 26.78 | 21.34 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 55 |   | 76.6 | 60.02 | 46.36 | 38.42 | 29 | 23.16 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 60 |   | 83.46 | 65.11 | 49.98 | 41.48 | 31.42 | 25.09 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 65 |   | 89.3 | 70.07 | 53.9 | 44.47 | 33.51 | 26.8 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 70 |   | 95.89 | 74.92 | 57.9 | 47.94 | 36.2 | 28.94 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 77.5 |   | 105.03 | 82.65 | 63.35 | 52.4 | 39.57 | 31.58 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 85 |   | 114.92 | 90.34 | 69.1 | 57.75 | 43.49 | 34.68 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 92.5 |   | 126.69 | 99.23 | 76.21 | 63.08 | 47.77 | 38.17 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 100 |   | 141.96 | 111.76 | 85.79 | 70.83 | 53.38 | 42.94 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 110 |   | 156.65 | 122.3 | 93.99 | 78.14 | 58.78 | 47.1 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 125 |   | 175.83 | 137.63 | 105.8 | 88.29 | 66.37 | 52.93 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 150 |   | 209.48 | 163.83 | 126.14 | 105.04 | 78.85 | 63.29 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 175 |   | 244.56 | 191.75 | 147.85 | 122.27 | 92.4 | 73.46 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 200 |   | 279.73 | 219.12 | 167.63 | 139.93 | 105.09 | 84.18 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 250 |   | 348.66 | 273.39 | 209.04 | 174.09 | 131.58 | 105 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 300 |   | 417.76 | 326.96 | 251.4 | 208.24 | 156.81 | 126.38 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 400 |   | 555.77 | 437.22 | 334.98 | 278.78 | 209.46 | 168.16 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 061 | CT | 500 |   | 699.25 | 546.94 | 420.49 | 348.23 | 262.55 | 209.96 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 067 | CT | 50 |   | 74.51 | 58.14 | 44.94 | 37.06 | 28.1 | 22.38 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 067 | CT | 55 |   | 80.22 | 63.11 | 48.34 | 40.15 | 30.29 | 24.18 |
| NCT504-C | NCT 504-C | 2025-01-06 | 152 | 067 | CT | 60 |   | 87.25 | 68.07 | 52.39 | 43.45 | 32.74 | 26.15 |

… (2,355 more rows in the original file)

**Sheet: Fuel tables**

| Fuel surcharge tables |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Percent by Monday US on-highway diesel average. A new table goes under the last row with a new table ID. Gateway fuel is a formula, on the Terms tab. |   |   |   |   |   |   |
| Table ID | Carrier | Effective from | Index from \$ | Index to \$ | Surcharge | Source |
| AWF-100K-500 | AWF | 2026-08-01 | 3 | 3.049 | 0.205 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.05 | 3.099 | 0.21 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.1 | 3.149 | 0.215 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.15 | 3.199 | 0.22 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.2 | 3.249 | 0.225 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.25 | 3.299 | 0.23 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.3 | 3.349 | 0.235 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.35 | 3.399 | 0.24 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.4 | 3.449 | 0.245 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.45 | 3.499 | 0.25 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.5 | 3.549 | 0.255 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.55 | 3.599 | 0.26 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.6 | 3.649 | 0.265 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.65 | 3.699 | 0.27 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.7 | 3.749 | 0.275 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.75 | 3.799 | 0.28 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.8 | 3.849 | 0.285 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.85 | 3.899 | 0.29 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.9 | 3.949 | 0.295 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 3.95 | 3.999 | 0.3 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4 | 4.049 | 0.305 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.05 | 4.099 | 0.31 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.1 | 4.149 | 0.315 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.15 | 4.199 | 0.32 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.2 | 4.249 | 0.325 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.25 | 4.299 | 0.33 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.3 | 4.349 | 0.335 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.35 | 4.399 | 0.34 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.4 | 4.449 | 0.345 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.45 | 4.499 | 0.35 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.5 | 4.549 | 0.355 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.55 | 4.599 | 0.36 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.6 | 4.649 | 0.365 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.65 | 4.699 | 0.37 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.7 | 4.749 | 0.375 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.75 | 4.799 | 0.38 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.8 | 4.849 | 0.385 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.85 | 4.899 | 0.39 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.9 | 4.949 | 0.395 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 4.95 | 4.999 | 0.4 | AWF 100-K Item 500 |
| AWF-100K-500 | AWF | 2026-08-01 | 5 | 5.049 | 0.405 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.05 | 5.099 | 0.41 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.1 | 5.149 | 0.415 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.15 | 5.199 | 0.42 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.2 | 5.249 | 0.425 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.25 | 5.299 | 0.43 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.3 | 5.349 | 0.435 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.35 | 5.399 | 0.44 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.4 | 5.449 | 0.445 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.45 | 5.499 | 0.45 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.5 | 5.549 | 0.455 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.55 | 5.599 | 0.46 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.6 | 5.649 | 0.465 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.65 | 5.699 | 0.47 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.7 | 5.749 | 0.475 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.75 | 5.799 | 0.48 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |
| AWF-100K-500 | AWF | 2026-08-01 | 5.8 | 5.849 | 0.485 | AWF 100-K Item 500: add 0.5 point per \$0.05 above \$4.999 |

… (43 more rows in the original file)

**Sheet: Lakeland**

| Lakeland Pallet Network: rate card and zones |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Dollars per shipment, dock to dock, fuel included. New card: add rows under each block with a new table ID. |   |   |   |   |   |   |   |   |   |   |
| Table ID | Zone | 1 position | 2 positions | 3 positions | 4 positions | 5 positions | 6 positions | Table ID | State | Zone |
| LPN-20718 | L1 | 189 | 312 | 428 | 538 | 640 | 735 | LPN-20718 | IL | L3 |
| LPN-20718 | L2 | 229 | 384 | 528 | 664 | 792 | 926 | LPN-20718 | IN | L2 |
| LPN-20718 | L3 | 286 | 489 | 676 | 852 | 1018 | 1175 | LPN-20718 | MD | L2 |
|   |   |   |   |   |   |   |   | LPN-20718 | MI | L2 |
|   |   |   |   |   |   |   |   | LPN-20718 | NJ | L2 |
|   |   |   |   |   |   |   |   | LPN-20718 | NY | L2 |
|   |   |   |   |   |   |   |   | LPN-20718 | OH | L1 |
|   |   |   |   |   |   |   |   | LPN-20718 | PA | L1 |

… (6 more sheets in the original file: Gateway, Tri-River, Classes, Other charges, In effect, Quote calc)

## Freight\_rates\_memo.docx

[Open the file](output/Freight_rates_memo.docx) · Word document, 39 KB

**Memo**

**To:** Rosa Guerrero **Cc:** Priya Richards, Adaeze Butler **Date:** July 21, 2026  
**Re:** New freight rates: budget, default carriers and phone cheat sheet

**The budget number is \$207,100** for outbound freight from August 2026 through July 2027, with diesel flat at \$3.742. The same 552 shipments cost \$247,200 last year. It assumes everyone follows the defaults below and our bills of lading show the right freight class for fiber. Wrong classes would add about \$3,100 in correction fees.

#### Why we can’t just take the cheapest carrier every time

AWF’s 76% discount depends on giving them \$85,000 of net freight in the year. Taking the cheapest carrier on every shipment gives them about \$79,600, and they would bill us back about \$16,800. The defaults steer enough freight to AWF to clear the line. That costs about \$300 more than the cheapest choice. MVM’s discount needs 84 shipments, and the plan gives them 88.

**Both cushions are thin:** \$88,400 against \$85,000 at AWF, and 88 shipments against 84 at MVM. Check AWF’s statement on the 10th of each month. If it runs below \$7,100 a month, raise the switch percent on the Carrier plan tab from 5% to 8%. That gives AWF about \$3,500 more a year and costs us about \$500, but MVM drops to about 80 and its discount goes. Protect AWF first. Under this plan, missing AWF’s target would cost about \$18,700, and missing MVM’s about \$3,900.

#### Default carriers, and what each one gets

**The rule:** book the ship-to’s default unless the quote sheet shows another carrier more than 5% cheaper. If parcel is cheapest, always use parcel. If the default can’t take it, use the cheapest carrier that can. The quote sheet applies this and says who to book.

| **Carrier**   | **Default for**                                                                                                                                                                                                                                                                                    | **Shipments** | **Freight \$** | **Last year, shipments / \$** |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|----------------|-------------------------------|
| **AWF**       | Baltimore, Birmingham, Buffalo, Camden, Canton, Chattanooga, Chicago, Cleveland, Columbus, Corning, Dayton, Detroit, Erie, Fort Wayne, Grand Rapids, Huntington, Indianapolis, Louisville, Muncie, Newark, Parkersburg, Reading, Richmond, Rockford, Saginaw, Syracuse, Waterbury, Worcester, York | 235           | \$114,200      | 237 / \$141,500               |
| **MVM**       | Altoona, Bethlehem, Cincinnati, Johnstown, Rochester, Toledo, Youngstown                                                                                                                                                                                                                           | 88            | \$23,800       | 116 / \$49,200                |
| **Gateway**   | No ship-to. Truckloads                                                                                                                                                                                                                                                                             | 39            | \$44,900       | 42 / \$46,200                 |
| **Lakeland**  | No ship-to. Fiber pallets, when over 5% cheaper                                                                                                                                                                                                                                                    | 38            | \$14,900       | New                           |
| **Tri-River** | No ship-to. Small carton, bag and pail orders                                                                                                                                                                                                                                                      | 152           | \$9,200        | 157 / \$10,300                |
| **Total**     |                                                                                                                                                                                                                                                                                                    | **552**       | **\$207,100**  | **552 / \$247,200**           |

Gary and Weirton are collect, so their carriers stay their choice. These are forecasts from last year’s orders, not promises. The Carrier plan tab shows the count for every ship-to. Adaeze, two points for your calls: MVM loses about half its dollars, and AWF also carried \$17,000 of furnace rebuild freight last year that is not in this table and will not repeat.

#### Phone cheat sheet: regular dock delivery, one product on the order

| **City**       | **BC-3000, full pallets: truckload from** | **FB8-1, full pallets: truckload from** | **FB8-1, loose cartons: parcel up to** |
|----------------|-------------------------------------------|-----------------------------------------|----------------------------------------|
| **Cleveland**  | 8 pallets                                 | 7 pallets                               | 7 cartons                              |
| **Detroit**    | 7                                         | 7                                       | 9                                      |
| **Buffalo**    | 7                                         | 6                                       | 9                                      |
| **Reading**    | 7                                         | 7                                       | 6                                      |
| **Chicago**    | 8                                         | 7                                       | 10                                     |
| **Louisville** | 8                                         | 6                                       | 6                                      |
| **Newark**     | 9                                         | 7                                       | 8                                      |
| **Worcester**  | 9                                         | 9 \*                                    | 11                                     |

\* At exactly 7 pallets, Worcester also goes truckload (\$2,064 against \$2,298). At 8 it goes back to AWF. One truck holds 19 pallets of BC-3000 or 26 of FB8-1. The truckload points hold while diesel is between \$3.60 and \$4.20, and the carton counts between \$3.70 and \$3.79. Outside that, use the quote sheet.

#### What I assumed

- **Furnace rebuild left out.** Maumee’s 22 rebuild shipments last fall would cost \$16,500 at the new rates. Their next rebuild is 2032 or later. Counting them would also have made AWF’s \$85,000 look safe when it is not.

- **Fiber class comes from density, not our item master.** Our file says class 100, set in 2023. Full pallets now work out to class 175 for blanket (FB8-1, FB8-2, FB6-1), 250 for RS-6, 125 for FBK-40, 100 for FP-18, and 92.5 for FM-10 and FBD-1. I used the national (NMFC) density scale in effect since July 2025. It was not in the folder, so that part is from general knowledge. Last year’s AWF and MVM bills fit it. Using class 100 would put the budget about \$13,200 too low.

- **AWF and MVM charge the next weight group’s rate when that comes out cheaper.** Neither contract says so. Last year’s bills do: it would have mattered on 95 of them, and 85 fit. Without it the budget rises about \$5,400.

- **A 53 ft trailer holds 26 of our pallets,** because we don’t stack. No Gateway paper gives a count.

- **Camden pays for a call ahead.** The ship-to list says no appointment, but the note says to call first. AWF charges \$30 for that and Lakeland \$20.

- **AWF’s capacity rule is read as written.** From 7 pallets of FB8-1, AWF charges by cube. This does not affect the budget.

#### What I need from you before August 1

- **Have the bills of lading show the new fiber classes.** The quote sheet gives the right class for each order, including part pallets. A wrong class costs \$35 at AWF and \$25 at MVM each time, and about 100 shipments a year would carry one if nothing changes.

- **Ask AWF and MVM to confirm two things in writing:** the next-weight-group rule, and the density class table.

- **Ask MVM and Lakeland what their liftgates can lift.** AWF stops at 2,500 lb a pallet, and our brick and ram pallets weigh 2,700 to 3,200 lb. The plan has four shipments like that going to Johnstown on MVM. Neither carrier’s paper gives a limit.
