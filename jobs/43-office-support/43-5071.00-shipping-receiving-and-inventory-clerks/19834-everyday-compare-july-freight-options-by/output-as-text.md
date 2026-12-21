# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## July\_2026\_outbound\_comparison.xlsx

[Open the file](output/July_2026_outbound_comparison.xlsx) · Excel workbook, 105 KB

**Sheet: Dock**

| July 2026 outbound loads from Billings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In pickup order. No freight moves Friday July 3. |   |   |   |   |   |   |   |
| Load | Where it's going | How it's going | Carrier | Route | Pickup | Due | Why it's not the usual way |
| 26-0719 | Palouse Relay Labs, Pullman, WA | Parcel, ground | Continental Parcel | I-90 to Spokane, US-195 | 2026-07-02 | 2026-07-09 | Ground makes the date, air not needed |
| 26-0711 | Kalispell District Yard, Kalispell, MT | Company flatbed | Our tractor, crane flatbed | I-90, US-93 | 2026-07-07 | 2026-07-10 | No change, usual way |
| 26-0712 | Lewistown, Havre and Great Falls yards, MT (3 drops) | Company flatbed, finish at Great Falls | Our tractor, crane flatbed | US-87 to Lewistown, MT-80 to Havre, US-87 to Great Falls | 2026-07-07 | 2026-07-10 | Brings back 19 retired transformers, so no empty trip home |
| 26-0713 | Miles City, Glendive and Sidney yards, MT (3 drops) | LTL, 3 consignments | Hi-Line Freight | I-94 | 2026-07-08 | 2026-07-13 | Shared LTL space, no empty truck coming home |
| 26-0717 | Red River Wire &amp; Cable, Bonham, TX | Intermodal | Front Range Drayage, then rail and destination dray | Denver ramp, Fort Worth ramp | 2026-07-08 | 2026-07-24 | Over half the trip by rail, makes the date |
| 26-0721 | Front Range Dielectric Testing, Commerce City, CO | LTL | Prairie Lakes Motor Freight | I-90, I-25 | 2026-07-09 | 2026-07-17 | 2 pallets LTL beats parcel. Two carriers tie, this one has lower NOx |
| 26-0714 | Four Corners Transformer Rebuild, Joplin, MO | Rail carload | Laurel Transload, then rail and destination dray | Laurel transload, Joplin team track | 2026-07-10 | 2026-07-31 | Boxcar has lowest CO2 and makes the date |
| 26-0716 | Wasatch Metals Recovery, North Salt Lake, UT | Truckload van | Gallatin Mountain Truckload | US-310, US-20, WY-28, I-80 | 2026-07-13 | 2026-07-24 | Shorter route, 560 miles instead of 641 |
| 26-0715 | Great Basin Environmental Services, Grantsville, UT | PCB carrier, straight truck | Mission Hazmat Services | US-310, US-20, WY-28, I-80 | 2026-07-14 | 2026-07-24 | Smaller PCB truck, shorter route |
| 26-0718 | Desert Loop Electronics Recycling, Mesa, AZ | LTL | Bison Summit Motor Express | Salt Lake City terminal | 2026-07-15 | 2026-07-31 | Shorter LTL route through Salt Lake City |
| 26-0720 | Calumet Oil Re-Refining, East Chicago, IN | Intermodal | Front Range Drayage, then rail and destination dray | Denver ramp, Chicago ramp | 2026-07-16 | 2026-07-30 | Most of the trip by rail, carriers take totes |
| 26-0722 | Spearfish District Yard, Spearfish, SD | Contract flatbed | Sweetgrass Flatbed | US-212 through Broadus | 2026-07-20 | 2026-07-23 | No empty truck coming home; US-212 is shorter |
| 26-0723 | Lakeshore Switchgear Service, Waukesha, WI | LTL, air-ride | Prairie Lakes Motor Freight | Fargo and St. Paul terminals | 2026-07-21 | 2026-07-31 | Shared air-ride LTL beats a full truck, makes the date |

**Sheet: Picks vs default**

| July picks against the routing guide defaults |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Figured by ENV-114 Rev. 3. Difference = pick minus default, so a minus sign is a reduction. Every number here is a live formula off the All options sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| July total, 13 loads |   | Routing guide defaults | Picks |   | Difference |   | Change | Change if rail picks stayed on default |   |   |   |   |   |   |   |
| CO2 (kg) |   | 15077 | 10144.3 |   | -4932.74 |   | -0.3272 | -2207.62 |   |   |   |   |   |   |   |
| NOx (g) |   | 29245.7 | 35450.9 |   | 6205.27 |   | 0.2122 | -3449.92 |   |   |   |   |   |   |   |
| PM2.5 (g) |   | 432.504 | 733.278 |   | 300.774 |   | 0.6954 | -24.8261 |   |   |   |   |   |   |   |
| Red = the pick is higher than the default. Rail is what raises NOx and PM2.5. The last column shows what the change would be if those loads stayed on their defaults. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Default |   | Pick |   |   |   |   |   |   |   | CO2, kg |   |   | NOx, g |
| Load no. | Going to | Method | Opt | Method | Opt | Carrier | Route | Why it isn't the default | Pickup | Delivers | Due | Default | Pick | Difference | Default |
| 26-0711 | Kalispell District Yard, Kalispell, MT | Company flatbed | A | Company flatbed | A | Our tractor, crane flatbed | I-90, US-93 | No change, usual way | 2026-07-07 | 2026-07-09 | 2026-07-10 | 1428.19 | 1428.19 | 0 | 2407.6 |
| 26-0712 | Lewistown, Havre and Great Falls yards, MT (3 drops) | Company flatbed, finish at Havre | A | Company flatbed, finish at Great Falls | B | Our tractor, crane flatbed | US-87 to Lewistown, MT-80 to Havre, US-87 to Great Falls | Brings back 19 retired transformers, so no empty trip home | 2026-07-07 | 2026-07-09 | 2026-07-10 | 919.189 | 636.245 | -282.944 | 1541.8 |
| 26-0713 | Miles City, Glendive and Sidney yards, MT (3 drops) | Company straight truck | A | LTL, 3 consignments | C | Hi-Line Freight | I-94 | Shared LTL space, no empty truck coming home | 2026-07-08 | 2026-07-10 | 2026-07-13 | 634.687 | 268.115 | -366.572 | 1017.5 |
| 26-0714 | Four Corners Transformer Rebuild, Joplin, MO | Truckload van | A | Rail carload | D | Laurel Transload, then rail and destination dray | Laurel transload, Joplin team track | Boxcar has lowest CO2 and makes the date | 2026-07-10 | 2026-07-30 | 2026-07-31 | 1873.47 | 695.581 | -1177.89 | 3664.2 |
| 26-0715 | Great Basin Environmental Services, Grantsville, UT | PCB carrier, tractor-trailer | A | PCB carrier, straight truck | B | Mission Hazmat Services | US-310, US-20, WY-28, I-80 | Smaller PCB truck, shorter route | 2026-07-14 | 2026-07-16 | 2026-07-24 | 1243.06 | 748.88 | -494.18 | 2458.8 |
| 26-0716 | Wasatch Metals Recovery, North Salt Lake, UT | Truckload van | A | Truckload van | B | Gallatin Mountain Truckload | US-310, US-20, WY-28, I-80 | Shorter route, 560 miles instead of 641 | 2026-07-13 | 2026-07-15 | 2026-07-24 | 1015.99 | 911.68 | -104.305 | 1987.1 |
| 26-0717 | Red River Wire &amp; Cable, Bonham, TX | Truckload van | A | Intermodal | B | Front Range Drayage, then rail and destination dray | Denver ramp, Fort Worth ramp | Over half the trip by rail, makes the date | 2026-07-08 | 2026-07-20 | 2026-07-24 | 2204.74 | 1316.11 | -888.628 | 4312.1 |
| 26-0718 | Desert Loop Electronics Recycling, Mesa, AZ | LTL | A | LTL | B | Bison Summit Motor Express | Salt Lake City terminal | Shorter LTL route through Salt Lake City | 2026-07-15 | 2026-07-21 | 2026-07-31 | 731.016 | 617.994 | -113.022 | 1698.84 |
| 26-0719 | Palouse Relay Labs, Pullman, WA | Parcel, 2-day air | A | Parcel, ground | C | Continental Parcel | I-90 to Spokane, US-195 | Ground makes the date, air not needed | 2026-07-02 | 2026-07-08 | 2026-07-09 | 171.635 | 15.3162 | -156.319 | 664.663 |
| 26-0720 | Calumet Oil Re-Refining, East Chicago, IN | Truckload van | A | Intermodal | B | Front Range Drayage, then rail and destination dray | Denver ramp, Chicago ramp | Most of the trip by rail, carriers take totes | 2026-07-16 | 2026-07-28 | 2026-07-30 | 2000.27 | 1341.67 | -658.603 | 3912.2 |
| 26-0721 | Front Range Dielectric Testing, Commerce City, CO | Parcel, ground | A | LTL | C | Prairie Lakes Motor Freight | I-90, I-25 | 2 pallets LTL beats parcel. Two carriers tie, this one has lower NOx | 2026-07-09 | 2026-07-13 | 2026-07-17 | 91.4995 | 54.8688 | -36.6307 | 293.664 |
| 26-0722 | Spearfish District Yard, Spearfish, SD | Company flatbed | A | Contract flatbed | D | Sweetgrass Flatbed | US-212 through Broadus | No empty truck coming home; US-212 is shorter | 2026-07-20 | 2026-07-21 | 2026-07-23 | 937.395 | 484.276 | -453.119 | 1716 |
| 26-0723 | Lakeshore Switchgear Service, Waukesha, WI | Truckload van, air-ride | A | LTL, air-ride | C | Prairie Lakes Motor Freight | Fargo and St. Paul terminals | Shared air-ride LTL beats a full truck, makes the date | 2026-07-21 | 2026-07-27 | 2026-07-31 | 1825.92 | 1625.39 | -200.531 | 3571.2 |
| July total |   |   |   |   |   |   |   | 12 of 13 loads change from the default |   |   |   | 15077 | 10144.3 | -4932.74 | 29245.7 |
| Before booking |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0712 |   | Must finish at Great Falls and be home with the 19 retired transformers before the 26-0714 pickup on Jul 10. If it runs the usual way to Havre, they miss that load. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0714 |   | 43,200 lb against a 43,500 lb limit on both drays, so confirm the weight before pickup. Arrives Jul 30, due Jul 31: one business day to spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0713 |   | Three separate LTL consignments, one per yard. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0714, 0717, 0720 |   | The railroad and the far-end drayman aren't named in TMS. The drayman on 26-0720 has to take liquid in totes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0719 |   | Goes ground on Thu Jul 2 and arrives Jul 8, due Jul 9. If pickup slips, the next one is Mon Jul 6 and it arrives on the due date. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0721 |   | Goes as 2 pallets, not 14 loose cartons. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0722 |   | Sweetgrass has no crane, so the Spearfish yard unloads with its own loader. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-0723 |   | 19,600 lb and 22 ft against LTL limits of 20,000 lb and 24 ft, so confirm both. If it runs over either, the pick becomes the Gallatin truckload van (option B). Ask for air-ride on every leg, including after the Fargo and St. Paul terminals. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: All options**

| All 47 TMS options: CO2, NOx, PM2.5, and which can be used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Emissions add up from the Legs sheet. Checks compare each option with the load sheet, carrier limits and deliver-by date. Blue = typed from the source files, black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load no. | Opt | Method | Via | Carrier | Routing guide default | Transit (bus. days) | Pickup | Delivers | Due | CO2 (kg) | NOx (g) | PM2.5 (g) | Usable? | Why it's out | Result |
| 26-0711 | A | Company flatbed | I-90, US-93 | Our tractor, crane flatbed | Y | 2 | 2026-07-07 | 2026-07-09 | 2026-07-10 | 1428.19 | 2407.6 | 28.706 | Yes |   | PICK |
| 26-0711 | B | Company flatbed | US-87, US-89, US-2 over Marias Pass | Our tractor, crane flatbed |   | 2 | 2026-07-07 | 2026-07-09 | 2026-07-10 | 1553.5 | 2319.2 | 27.652 | Yes |   | Usable, 9% more CO2 than lowest |
| 26-0711 | C | Contract flatbed | I-90, US-93 | Sweetgrass Flatbed |   | 2 | 2026-07-07 | 2026-07-09 | 2026-07-10 | 806.546 | 1551.05 | 24.076 | No | No crane, yard can't unload it | Out |
| 26-0712 | A | Company flatbed, finish at Havre | US-87 to Lewistown, Great Falls, Havre | Our tractor, crane flatbed | Y | 2 | 2026-07-07 | 2026-07-09 | 2026-07-10 | 919.189 | 1541.8 | 18.383 | Yes |   | Usable, 44% more CO2 than lowest |
| 26-0712 | B | Company flatbed, finish at Great Falls | US-87 to Lewistown, MT-80 to Havre, US-87 to Great Falls | Our tractor, crane flatbed |   | 2 | 2026-07-07 | 2026-07-09 | 2026-07-10 | 636.245 | 993.2 | 11.842 | Yes |   | PICK |
| 26-0712 | C | LTL, 3 consignments | Great Falls terminal | Hi-Line Freight |   | 2 | 2026-07-07 | 2026-07-09 | 2026-07-10 | 895.151 | 3362.74 | 66.3075 | Yes |   | Usable, 41% more CO2 than lowest |
| 26-0713 | A | Company straight truck | I-94, MT-16 both ways | Our straight truck | Y | 2 | 2026-07-08 | 2026-07-10 | 2026-07-13 | 634.687 | 1017.5 | 13.2 | Yes |   | Usable, 137% more CO2 than lowest |
| 26-0713 | B | Company straight truck | I-94, MT-16 out, MT-200 and US-87 back | Our straight truck |   | 2 | 2026-07-08 | 2026-07-10 | 2026-07-13 | 671.208 | 1097.05 | 14.232 | Yes |   | Usable, 150% more CO2 than lowest |
| 26-0713 | C | LTL, 3 consignments | I-94 | Hi-Line Freight |   | 2 | 2026-07-08 | 2026-07-10 | 2026-07-13 | 268.115 | 1007.21 | 19.8604 | Yes |   | PICK |
| 26-0714 | A | Truckload van | I-90, I-29, I-49 | Redcliff Transport | Y | 3 | 2026-07-10 | 2026-07-15 | 2026-07-31 | 1873.47 | 3664.2 | 56.736 | Yes |   | Usable, 169% more CO2 than lowest |
| 26-0714 | B | Contract flatbed | I-90, I-29, I-49 | Sweetgrass Flatbed |   | 3 | 2026-07-10 | 2026-07-15 | 2026-07-31 | 2059.04 | 3959.7 | 61.464 | Yes |   | Usable, 196% more CO2 than lowest |
| 26-0714 | C | Intermodal | Denver ramp, Kansas City ramp | Front Range Drayage, then rail and destination dray |   | 7 | 2026-07-10 | 2026-07-21 | 2026-07-31 | 1584.35 | 7437.5 | 165.749 | Yes |   | Usable, 128% more CO2 than lowest |
| 26-0714 | D | Rail carload | Laurel transload, Joplin team track | Laurel Transload, then rail and destination dray |   | 14 | 2026-07-10 | 2026-07-30 | 2026-07-31 | 695.581 | 9711.94 | 249.245 | Yes |   | PICK |
| 26-0715 | A | PCB carrier, tractor-trailer | I-90, I-15, I-80 | Tri-State Environmental Transport | Y | 2 | 2026-07-14 | 2026-07-16 | 2026-07-24 | 1243.06 | 2458.8 | 39.614 | Yes |   | Usable, 66% more CO2 than lowest |
| 26-0715 | B | PCB carrier, straight truck | US-310, US-20, WY-28, I-80 | Mission Hazmat Services |   | 2 | 2026-07-14 | 2026-07-16 | 2026-07-24 | 748.88 | 1420.8 | 23.088 | Yes |   | PICK |
| 26-0715 | C | LTL | Salt Lake City terminal | Bison Summit Motor Express |   | 3 | 2026-07-14 | 2026-07-17 | 2026-07-24 | 263.322 | 871.424 | 17.4285 | No | Carrier can't take PCB 50 ppm+ | Out |
| 26-0716 | A | Truckload van | I-90, I-15 | Redcliff Transport | Y | 2 | 2026-07-13 | 2026-07-15 | 2026-07-24 | 1015.99 | 1987.1 | 30.768 | Yes |   | Usable, 11% more CO2 than lowest |
| 26-0716 | B | Truckload van | US-310, US-20, WY-28, I-80 | Gallatin Mountain Truckload |   | 2 | 2026-07-13 | 2026-07-15 | 2026-07-24 | 911.68 | 1148 | 11.76 | Yes |   | PICK |
| 26-0716 | C | Intermodal | Denver ramp, Salt Lake City ramp | Front Range Drayage, then rail and destination dray |   | 6 | 2026-07-13 | 2026-07-21 | 2026-07-24 | 1268 | 6236.58 | 140.468 | Yes |   | Usable, 39% more CO2 than lowest |
| 26-0716 | D | Rail carload | Laurel transload, consignee siding | Laurel Transload, then rail |   | 13 | 2026-07-13 | 2026-07-30 | 2026-07-24 | 601.112 | 8456.77 | 217.138 | No | Arrives Jul 30, due Jul 24 | Out |
| 26-0717 | A | Truckload van | I-90, I-25, US-287 | Redcliff Transport | Y | 3 | 2026-07-08 | 2026-07-13 | 2026-07-24 | 2204.74 | 4312.1 | 66.768 | Yes |   | Usable, 68% more CO2 than lowest |
| 26-0717 | B | Intermodal | Denver ramp, Fort Worth ramp | Front Range Drayage, then rail and destination dray |   | 8 | 2026-07-08 | 2026-07-20 | 2026-07-24 | 1316.11 | 4919.62 | 103.237 | Yes |   | PICK |
| 26-0717 | C | LTL | Denver and Dallas terminals | Prairie Lakes Motor Freight |   | 5 | 2026-07-08 | 2026-07-15 | 2026-07-24 | 1770.56 | 4114.69 | 76.0594 | No | Needs 50 ft, carrier limit 24 ft | Out |
| 26-0717 | D | Rail carload | Laurel transload, Bonham team track | Laurel Transload, then rail and destination dray |   | 15 | 2026-07-08 | 2026-07-29 | 2026-07-24 | 331.157 | 4388.71 | 112.206 | No | Arrives Jul 29, due Jul 24 | Out |
| 26-0718 | A | LTL | Denver and Albuquerque terminals | Prairie Lakes Motor Freight | Y | 5 | 2026-07-15 | 2026-07-22 | 2026-07-31 | 731.016 | 1698.84 | 31.4028 | Yes |   | Usable, 18% more CO2 than lowest |
| 26-0718 | B | LTL | Salt Lake City terminal | Bison Summit Motor Express |   | 4 | 2026-07-15 | 2026-07-21 | 2026-07-31 | 617.994 | 2045.16 | 40.9032 | Yes |   | PICK |
| 26-0718 | C | Truckload van | US-310, WY-28, I-80, I-15, US-93 | Gallatin Mountain Truckload |   | 3 | 2026-07-15 | 2026-07-20 | 2026-07-31 | 1995.93 | 2513.3 | 25.746 | Yes |   | Usable, 223% more CO2 than lowest |
| 26-0719 | A | Parcel, 2-day air | Louisville hub | Continental Parcel | Y | 2 | 2026-07-02 | 2026-07-07 | 2026-07-09 | 171.635 | 664.663 | 5.8026 | Yes |   | Usable, 1021% more CO2 than lowest |
| 26-0719 | B | Parcel, next-day air | Louisville hub | Continental Parcel |   | 1 | 2026-07-02 | 2026-07-06 | 2026-07-09 | 171.635 | 664.663 | 5.8026 | Yes |   | Usable, 1021% more CO2 than lowest |
| 26-0719 | C | Parcel, ground | I-90 to Spokane, US-195 | Continental Parcel |   | 3 | 2026-07-02 | 2026-07-08 | 2026-07-09 | 15.3162 | 49.1568 | 0.802 | Yes |   | PICK |
| 26-0720 | A | Truckload van | I-90, I-94 | Redcliff Transport | Y | 3 | 2026-07-16 | 2026-07-21 | 2026-07-30 | 2000.27 | 3912.2 | 60.576 | Yes |   | Usable, 49% more CO2 than lowest |
| 26-0720 | B | Intermodal | Denver ramp, Chicago ramp | Front Range Drayage, then rail and destination dray |   | 8 | 2026-07-16 | 2026-07-28 | 2026-07-30 | 1341.67 | 6912.12 | 157.198 | Yes |   | PICK |
| 26-0720 | C | LTL | Fargo, St. Paul and Chicago terminals | Prairie Lakes Motor Freight |   | 4 | 2026-07-16 | 2026-07-22 | 2026-07-30 | 2455.68 | 5706.85 | 105.49 | No | 27,000 lb, carrier limit 20,000 | Out |
| 26-0720 | D | Rail carload | Laurel transload, East Chicago siding | Laurel Transload, then rail |   | 14 | 2026-07-16 | 2026-08-05 | 2026-07-30 | 446.975 | 6186.01 | 158.648 | No | A carrier on this option can't take liquid in totes; Arrives Aug 5, due Jul 30 | Out |
| 26-0721 | A | Parcel, ground | I-90, I-25 | Continental Parcel | Y | 2 | 2026-07-09 | 2026-07-13 | 2026-07-17 | 91.4995 | 293.664 | 4.7914 | Yes |   | Usable, 70% more CO2 than lowest |
| 26-0721 | B | LTL | I-90, I-25 | Bison Summit Motor Express |   | 2 | 2026-07-09 | 2026-07-13 | 2026-07-17 | 53.7096 | 177.744 | 3.5549 | Yes |   | Even on CO2, higher NOx |
| 26-0721 | C | LTL | I-90, I-25 | Prairie Lakes Motor Freight |   | 2 | 2026-07-09 | 2026-07-13 | 2026-07-17 | 54.8688 | 127.512 | 2.357 | Yes |   | PICK |
| 26-0721 | D | Company straight truck | I-90, I-25 | Our straight truck |   | 2 | 2026-07-09 | 2026-07-13 | 2026-07-17 | 1228.65 | 2042.4 | 26.496 | Yes |   | Usable, 2188% more CO2 than lowest |
| 26-0722 | A | Company flatbed | I-90 through Gillette | Our tractor, crane flatbed | Y | 1 | 2026-07-20 | 2026-07-21 | 2026-07-23 | 937.395 | 1716 | 20.46 | Yes |   | Usable, 94% more CO2 than lowest |
| 26-0722 | B | Company flatbed | US-212 through Broadus | Our tractor, crane flatbed |   | 1 | 2026-07-20 | 2026-07-21 | 2026-07-23 | 850.498 | 1445.6 | 17.236 | Yes |   | Usable, 76% more CO2 than lowest |
| 26-0722 | C | Contract flatbed | I-90 through Gillette | Sweetgrass Flatbed |   | 1 | 2026-07-20 | 2026-07-21 | 2026-07-23 | 574.86 | 1105.5 | 17.16 | Yes |   | Usable, 19% more CO2 than lowest |
| 26-0722 | D | Contract flatbed | US-212 through Broadus | Sweetgrass Flatbed |   | 1 | 2026-07-20 | 2026-07-21 | 2026-07-23 | 484.276 | 931.3 | 14.456 | Yes |   | PICK |
| 26-0722 | E | LTL | I-90, Rapid City terminal | Hi-Line Freight |   | 3 | 2026-07-20 | 2026-07-23 | 2026-07-23 | 617.047 | 2318.01 | 45.7072 | No | Needs 44 ft, carrier limit 24 ft | Out |
| 26-0723 | A | Truckload van, air-ride | I-94 | Redcliff Transport | Y | 3 | 2026-07-21 | 2026-07-24 | 2026-07-31 | 1825.92 | 3571.2 | 55.296 | Yes |   | Usable, 12% more CO2 than lowest |
| 26-0723 | B | Truckload van, air-ride | I-94 | Gallatin Mountain Truckload |   | 3 | 2026-07-21 | 2026-07-24 | 2026-07-31 | 1875.46 | 2361.6 | 24.192 | Yes |   | Usable, 15% more CO2 than lowest |
| 26-0723 | C | LTL, air-ride | Fargo and St. Paul terminals | Prairie Lakes Motor Freight |   | 4 | 2026-07-21 | 2026-07-27 | 2026-07-31 | 1625.39 | 3777.31 | 69.823 | Yes |   | PICK |
| 26-0723 | D | Intermodal | Denver ramp, Chicago ramp | Front Range Drayage, then rail and destination dray |   | 8 | 2026-07-21 | 2026-07-31 | 2026-07-31 | 1396.88 | 5973.01 | 130.146 | No | Air-ride only and no rail allowed | Out |

… (more columns in the original file)

**Sheet: Legs**

| Leg-by-leg working for every option |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per leg in the TMS export. Blue = typed from the source files, black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load no. | Opt | Leg | Carrier code | Carrier | Mode | From | To | Miles | Trip log route | Direction | Drop | Weight (lb) | Space (ft) | Longest piece (ft) | Figure is per |
| 26-0711 | A | 1 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Billings, MT | Kalispell, MT | 463 | KAL-I90 | OUT |   | 31800 | 40 | 10 | vehicle-mile |
| 26-0711 | A | 2 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Kalispell, MT | Billings, MT | 463 | KAL-I90 | BACK |   | 31800 | 40 | 10 | vehicle-mile |
| 26-0711 | B | 1 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Billings, MT | Kalispell, MT | 446 | KAL-US2 | OUT |   | 31800 | 40 | 10 | vehicle-mile |
| 26-0711 | B | 2 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Kalispell, MT | Billings, MT | 446 | KAL-US2 | BACK |   | 31800 | 40 | 10 | vehicle-mile |
| 26-0711 | C | 1 | SWFB | Sweetgrass Flatbed | TL flatbed | Billings, MT | Kalispell, MT | 463 |   |   |   | 31800 | 40 | 10 | vehicle-mile |
| 26-0712 | A | 1 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Billings, MT | Lewistown, MT | 126 | NOR-LGH | OUT |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | A | 2 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Lewistown, MT | Great Falls, MT | 105 | NOR-LGH | OUT |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | A | 3 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Great Falls, MT | Havre, MT | 114 | NOR-LGH | OUT |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | A | 4 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Havre, MT | Billings, MT | 248 | NOR-LGH | BACK |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | B | 1 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Billings, MT | Lewistown, MT | 126 | NOR-LHG | OUT |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | B | 2 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Lewistown, MT | Havre, MT | 142 | NOR-LHG | OUT |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | B | 3 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Havre, MT | Great Falls, MT | 114 | NOR-LHG | OUT |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | B | 4 | NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | Great Falls, MT | Billings, MT | 219 | NOR-LHG | BACK |   | 40000 | 48 | 8 | vehicle-mile |
| 26-0712 | C | 1 | HLNF | Hi-Line Freight | LTL | Billings, MT | Lewistown, MT | 126 |   |   | Lewistown Yard | 9500 | 12 | 8 | ton-mile |
| 26-0712 | C | 2 | HLNF | Hi-Line Freight | LTL | Billings, MT | Great Falls, MT | 219 |   |   | Great Falls Yard | 16500 | 20 | 8 | ton-mile |
| 26-0712 | C | 3 | HLNF | Hi-Line Freight | LTL | Billings, MT | Havre, MT | 333 |   |   | Havre Yard | 14000 | 16 | 8 | ton-mile |
| 26-0713 | A | 1 | NBE-S | Our straight truck, 26 ft box | Company truck | Billings, MT | Miles City, MT | 145 | EAS-I94 | OUT |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | A | 2 | NBE-S | Our straight truck, 26 ft box | Company truck | Miles City, MT | Glendive, MT | 77 | EAS-I94 | OUT |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | A | 3 | NBE-S | Our straight truck, 26 ft box | Company truck | Glendive, MT | Sidney, MT | 53 | EAS-I94 | OUT |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | A | 4 | NBE-S | Our straight truck, 26 ft box | Company truck | Sidney, MT | Billings, MT | 275 | EAS-I94 | BACK |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | B | 1 | NBE-S | Our straight truck, 26 ft box | Company truck | Billings, MT | Miles City, MT | 145 | EAS-I94 | OUT |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | B | 2 | NBE-S | Our straight truck, 26 ft box | Company truck | Miles City, MT | Glendive, MT | 77 | EAS-I94 | OUT |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | B | 3 | NBE-S | Our straight truck, 26 ft box | Company truck | Glendive, MT | Sidney, MT | 53 | EAS-I94 | OUT |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | B | 4 | NBE-S | Our straight truck, 26 ft box | Company truck | Sidney, MT | Billings, MT | 318 | EAS-200 | BACK |   | 12900 | 24 | 6 | vehicle-mile |
| 26-0713 | C | 1 | HLNF | Hi-Line Freight | LTL | Billings, MT | Miles City, MT | 145 |   |   | Miles City Yard | 4200 | 8 | 6 | ton-mile |
| 26-0713 | C | 2 | HLNF | Hi-Line Freight | LTL | Billings, MT | Glendive, MT | 222 |   |   | Glendive Yard | 3100 | 6 | 6 | ton-mile |
| 26-0713 | C | 3 | HLNF | Hi-Line Freight | LTL | Billings, MT | Sidney, MT | 275 |   |   | Sidney Yard | 5600 | 10 | 6 | ton-mile |
| 26-0714 | A | 1 | RDCT | Redcliff Transport | TL van | Billings, MT | Joplin, MO | 1182 |   |   |   | 43200 | 48 | 4 | vehicle-mile |
| 26-0714 | B | 1 | SWFB | Sweetgrass Flatbed | TL flatbed | Billings, MT | Joplin, MO | 1182 |   |   |   | 43200 | 48 | 4 | vehicle-mile |
| 26-0714 | C | 1 | FRDY | Front Range Drayage | Intermodal dray | Billings, MT | Denver, CO ramp | 555 |   |   |   | 43200 | 48 | 4 | vehicle-mile |
| 26-0714 | C | 2 | RLIM | Class I rail, intermodal | Rail | Denver, CO ramp | Kansas City, KS ramp | 641 |   |   |   | 43200 | 48 | 4 | ton-mile |
| 26-0714 | C | 3 | DDRY | Destination dray (average) | Intermodal / rail dray | Kansas City, KS ramp | Joplin, MO | 161 |   |   |   | 43200 | 48 | 4 | vehicle-mile |
| 26-0714 | D | 1 | YTRN | Laurel Transload | Rail transload dray | Billings, MT | Laurel, MT transload | 17 |   |   |   | 43200 | 48 | 4 | vehicle-mile |
| 26-0714 | D | 2 | RLCL | Class I rail, carload | Rail | Laurel, MT transload | Joplin, MO team track | 1348 |   |   |   | 43200 | 48 | 4 | ton-mile |
| 26-0714 | D | 3 | DDRY | Destination dray (average) | Intermodal / rail dray | Joplin, MO team track | Joplin, MO | 6 |   |   |   | 43200 | 48 | 4 | vehicle-mile |
| 26-0715 | A | 1 | TSEV | Tri-State Environmental Transport | PCB / hazmat TL | Billings, MT | Grantsville, UT | 683 |   |   |   | 6400 | 8 | 4 | vehicle-mile |
| 26-0715 | B | 1 | MSHZ | Mission Hazmat Services | PCB / hazmat straight truck | Billings, MT | Grantsville, UT | 592 |   |   |   | 6400 | 8 | 4 | vehicle-mile |
| 26-0715 | C | 1 | BSMX | Bison Summit Motor Express | LTL | Billings, MT | Salt Lake City, UT terminal | 556 |   |   |   | 6400 | 8 | 4 | ton-mile |
| 26-0715 | C | 2 | BSMX | Bison Summit Motor Express | LTL | Salt Lake City, UT terminal | Grantsville, UT | 36 |   |   |   | 6400 | 8 | 4 | ton-mile |
| 26-0716 | A | 1 | RDCT | Redcliff Transport | TL van | Billings, MT | North Salt Lake, UT | 641 |   |   |   | 42600 | 44 | 4 | vehicle-mile |
| 26-0716 | B | 1 | GMTL | Gallatin Mountain Truckload | TL van | Billings, MT | North Salt Lake, UT | 560 |   |   |   | 42600 | 44 | 4 | vehicle-mile |
| 26-0716 | C | 1 | FRDY | Front Range Drayage | Intermodal dray | Billings, MT | Denver, CO ramp | 555 |   |   |   | 42600 | 44 | 4 | vehicle-mile |
| 26-0716 | C | 2 | RLIM | Class I rail, intermodal | Rail | Denver, CO ramp | Salt Lake City, UT ramp | 570 |   |   |   | 42600 | 44 | 4 | ton-mile |
| 26-0716 | C | 3 | DDRY | Destination dray (average) | Intermodal / rail dray | Salt Lake City, UT ramp | North Salt Lake, UT | 9 |   |   |   | 42600 | 44 | 4 | vehicle-mile |
| 26-0716 | D | 1 | YTRN | Laurel Transload | Rail transload dray | Billings, MT | Laurel, MT transload | 17 |   |   |   | 42600 | 44 | 4 | vehicle-mile |
| 26-0716 | D | 2 | RLCL | Class I rail, carload | Rail | Laurel, MT transload | North Salt Lake, UT siding | 1192 |   |   |   | 42600 | 44 | 4 | ton-mile |
| 26-0717 | A | 1 | RDCT | Redcliff Transport | TL van | Billings, MT | Bonham, TX | 1391 |   |   |   | 9800 | 50 | 5 | vehicle-mile |
| 26-0717 | B | 1 | FRDY | Front Range Drayage | Intermodal dray | Billings, MT | Denver, CO ramp | 555 |   |   |   | 9800 | 50 | 5 | vehicle-mile |
| 26-0717 | B | 2 | RLIM | Class I rail, intermodal | Rail | Denver, CO ramp | Fort Worth, TX ramp | 802 |   |   |   | 9800 | 50 | 5 | ton-mile |
| 26-0717 | B | 3 | DDRY | Destination dray (average) | Intermodal / rail dray | Fort Worth, TX ramp | Bonham, TX | 98 |   |   |   | 9800 | 50 | 5 | vehicle-mile |
| 26-0717 | C | 1 | PLMF | Prairie Lakes Motor Freight | LTL | Billings, MT | Denver, CO terminal | 555 |   |   |   | 9800 | 50 | 5 | ton-mile |
| 26-0717 | C | 2 | PLMF | Prairie Lakes Motor Freight | LTL | Denver, CO terminal | Dallas, TX terminal | 796 |   |   |   | 9800 | 50 | 5 | ton-mile |
| 26-0717 | C | 3 | PLMF | Prairie Lakes Motor Freight | LTL | Dallas, TX terminal | Bonham, TX | 74 |   |   |   | 9800 | 50 | 5 | ton-mile |
| 26-0717 | D | 1 | YTRN | Laurel Transload | Rail transload dray | Billings, MT | Laurel, MT transload | 17 |   |   |   | 9800 | 50 | 5 | vehicle-mile |
| 26-0717 | D | 2 | RLCL | Class I rail, carload | Rail | Laurel, MT transload | Bonham, TX team track | 1487 |   |   |   | 9800 | 50 | 5 | ton-mile |
| 26-0717 | D | 3 | DDRY | Destination dray (average) | Intermodal / rail dray | Bonham, TX team track | Bonham, TX | 4 |   |   |   | 9800 | 50 | 5 | vehicle-mile |
| 26-0718 | A | 1 | PLMF | Prairie Lakes Motor Freight | LTL | Billings, MT | Denver, CO terminal | 555 |   |   |   | 7200 | 16 | 4 | ton-mile |

… (45 more rows and more columns in the original file)

**Sheet: Truck mpg**

| Company truck mpg by route code and direction |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Total miles ÷ total gallons from the Trip log sheet. VOID lines skipped. Home mpg uses empty trips only (ENV-114 sec. 3). Only the route codes in the July options are listed. |   |   |   |   |   |   |   |   |   |
| Route code | Trips out | Miles out | Gallons out | mpg out | Empty trips home | Miles home | Gallons home | mpg home, empty | Log lines skipped |
| KAL-I90 | 4 | 1845 | 313 | 5.8946 | 4 | 1857 | 246 | 7.5488 | 2 |
| KAL-US2 | 3 | 1340 | 261.1 | 5.1321 | 3 | 1339 | 195.9 | 6.8351 | 0 |
| NOR-LGH | 3 | 1048 | 174.2 | 6.0161 | 3 | 752 | 99.1 | 7.5883 | 0 |
| NOR-LHG | 3 | 1150 | 187.6 | 6.1301 | 1 | 221 | 29.8 | 7.4161 | 2 |
| EAS-I94 | 3 | 824 | 99.6 | 8.2731 | 3 | 831 | 87.4 | 9.508 | 2 |
| EAS-200 | 2 | 548 | 65.8 | 8.3283 | 2 | 636 | 65 | 9.7846 | 0 |
| DEN-I25 | 2 | 1117 | 129 | 8.6589 | 2 | 1113 | 114.1 | 9.7546 | 0 |
| SPF-I90 | 3 | 987 | 151.2 | 6.5278 | 3 | 995 | 124.4 | 7.9984 | 0 |
| SPF-212 | 3 | 829 | 136.4 | 6.0777 | 3 | 846 | 114.3 | 7.4016 | 0 |

**Sheet: Settings &amp; notes**

| Settings, reasons and notes |   |   |
|---|---|---|
| Change a blue value here and the whole workbook follows. |   |   |
| Setting | Value | Where it comes from |
| Diesel CO2, kg per gallon | 10.21 | ENV-114 sec. 2 |
| Light freight minimum, lb per linear ft (LTL and rail) | 350 | ENV-114 sec. 2 |
| Pounds per short ton | 2000 | ENV-114 sec. 2 |
| CO2 counted as even if within | 0.05 | ENV-114 sec. 4 |
| Holiday, no freight moves | 2026-07-03 | K. Little, 6/17/2026 |
| Handling on the load sheet | Carrier must have | Wording when an option fails |
| Crane offload | Crane | No crane, yard can't unload it |
| PCB 50 ppm+ | Takes PCB 50 ppm+ | Carrier can't take PCB 50 ppm+ |
| Liquid in totes | Takes liquid in totes | A carrier on this option can't take liquid in totes |
| Air-ride, no rail | Air-ride, and no rail leg | Air-ride only and no rail allowed |
| Load | Reason written for option | Reason shown on Dock and Picks |
| 26-0711 | A | No change, usual way |
| 26-0712 | B | Brings back 19 retired transformers, so no empty trip home |
| 26-0713 | C | Shared LTL space, no empty truck coming home |
| 26-0714 | D | Boxcar has lowest CO2 and makes the date |
| 26-0715 | B | Smaller PCB truck, shorter route |
| 26-0716 | B | Shorter route, 560 miles instead of 641 |
| 26-0717 | B | Over half the trip by rail, makes the date |
| 26-0718 | B | Shorter LTL route through Salt Lake City |
| 26-0719 | C | Ground makes the date, air not needed |
| 26-0720 | B | Most of the trip by rail, carriers take totes |
| 26-0721 | C | 2 pallets LTL beats parcel. Two carriers tie, this one has lower NOx |
| 26-0722 | D | No empty truck coming home; US-212 is shorter |
| 26-0723 | C | Shared air-ride LTL beats a full truck, makes the date |
| Notes and assumptions |   |   |
| 1. 26-0712 trip home: option B finishes at Great Falls and brings back 19 retired transformers that ship on 26-0714. That freight had to move anyway, so the trip home is left out of CO2, NOx and PM2.5 (ENV-114 sec. 3). It is the one leg marked N under "Count leg?" on the Legs sheet. Change it to Y … |   |   |
| 2. The routing guide default for 26-0712 finishes at Havre and leaves those 19 transformers behind. No extra trip to fetch them has been added to the default total, so the July saving is, if anything, understated. |   |   |
| 3. Trip log: 4 lines are marked VOID (T26-028 and T26-034, both directions) and are skipped. Trips home with freight on board are left out of the home mpg. |   |   |
| 4. Parcel limits are per carton. The load sheet gives no carton weights, so gross weight is split evenly: 42 lb each on 26-0719, 40 lb each on 26-0721, against a 150 lb limit. |   |   |
| 5. The light freight minimum is applied to LTL and rail only, as ENV-114 says. Parcel goes on actual weight. |   |   |
| 6. Far-end drays use the "Destination dray (average)" figure because those draymen aren't known yet. All railroads use one Class I figure. |   |   |
| 7. Contract flatbed isn't usable for 26-0711 because Sweetgrass has no crane. The other yards and consignees show no crane requirement on the load sheet. |   |   |
| 8. The carrier notes list states served. Every pick is inside them. That was checked by reading, not by a formula. |   |   |
| 9. Transit days are as listed in TMS. Delivery date = pickup date plus transit business days, skipping weekends and July 3. |   |   |
| 10. No rates or costs are included. |   |   |

**Sheet: Loads**

| Load list, S. Delgado, as of 6/16/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from July\_outbound\_loads.xlsx. Columns N to P are added. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load no. | Type | Ship to | City | Freight | Pieces | Gross wt (lb) | Trailer space (linear ft) | Longest piece (ft) | Handling | Ready | Deliver by | Notes | Cartons (parcel) | Avg carton (lb) | Destination as shown on Dock |
| 26-0711 | STO | Kalispell District Yard | Kalispell, MT | Crossarms, pad-mount xfmrs (new), anchors, hardware | 11 plt / 6 pad-mounts | 31800 | 40 | 10 | Crane offload | 2026-07-07 | 2026-07-10 | No forklift or dock at the yard. Has to come off with the crane on our own flatbed. |   |   | Kalispell District Yard, Kalispell, MT |
| 26-0712 | STO | Lewistown / Great Falls / Havre Yards | 3 drops, see Drops tab | Monthly line stock: wire, insulators, pole-top xfmrs (new), cutouts | 34 plt / 9 reels | 40000 | 48 | 8 | None | 2026-07-07 | 2026-07-10 | If our truck finishes at Great Falls it comes home with 19 retired pole-top xfmrs (go out on 26-0714). Great Falls can't have them ready any earlier in the run. |   |   | Lewistown, Havre and Great Falls yards, MT (3 drops) |
| 26-0713 | STO | Miles City / Glendive / Sidney Yards | 3 drops, see Drops tab | Monthly line stock, gas fittings, meter sets | 13 plt | 12900 | 24 | 6 | None | 2026-07-08 | 2026-07-13 | Nothing to bring back this month. All three yards have forklifts. |   |   | Miles City, Glendive and Sidney yards, MT (3 drops) |
| 26-0714 | RPR | Four Corners Transformer Rebuild | Joplin, MO | Retired pole-top xfmrs, drained, non-PCB (&lt;1 ppm tested) | 96 ea on 24 plt | 43200 | 48 | 4 | None | 2026-07-10 | 2026-07-31 | Incl. 19 ea from Great Falls off 26-0712. Rebuild slot is first week of Aug. |   |   | Four Corners Transformer Rebuild, Joplin, MO |
| 26-0715 | HAZ | Great Basin Environmental Services | Grantsville, UT | Retired xfmrs, PCB 50 ppm and over, UN3432/UN2315, RQ | 8 ea / 4 drip-pan plt | 6400 | 8 | 4 | PCB 50 ppm+ | 2026-07-14 | 2026-07-24 | Oldest unit out of service 7/28/2025, one-year disposal clock. Facility wants them by 7/24. |   |   | Great Basin Environmental Services, Grantsville, UT |
| 26-0716 | SCR | Wasatch Metals Recovery | North Salt Lake, UT | Scrap ACSR conductor, baled | 28 bales | 42600 | 44 | 4 | None | 2026-07-13 | 2026-07-24 | Price lock on SO 88127 ends 7/24, has to be scaled in by then. |   |   | Wasatch Metals Recovery, North Salt Lake, UT |
| 26-0717 | RET | Red River Wire &amp; Cable | Bonham, TX | Empty returnable steel reels, 60 in. | 40 ea | 9800 | 50 | 5 | None | 2026-07-08 | 2026-07-24 | Deposit credit expires 7/24 (RGA 5531). |   |   | Red River Wire &amp; Cable, Bonham, TX |
| 26-0718 | SCR | Desert Loop Electronics Recycling | Mesa, AZ | Retired AMR meters, gaylords, no batteries | 8 gaylords | 7200 | 16 | 4 | None | 2026-07-15 | 2026-07-31 | Cert of destruction req'd. No hurry on this one. |   |   | Desert Loop Electronics Recycling, Mesa, AZ |
| 26-0719 | WTY | Palouse Relay Labs | Pullman, WA | Protective relays, warranty return | 2 ctn | 84 | 1 | 2 | None | 2026-07-02 | 2026-07-09 | RMA 20418. Always gone 2-day air because somebody once asked for it. | 2 | 42 | Palouse Relay Labs, Pullman, WA |
| 26-0720 | WST | Calumet Oil Re-Refining | East Chicago, IN | Used mineral insulating oil, non-PCB (&lt;2 ppm), non-reg | 12 IBC totes | 27000 | 24 | 4 | Liquid in totes | 2026-07-16 | 2026-07-30 | Totes are one-way, not coming back. |   |   | Calumet Oil Re-Refining, East Chicago, IN |
| 26-0721 | TST | Front Range Dielectric Testing | Commerce City, CO | Rubber gloves, sleeves, blankets for 6-mo. dielectric test | 14 ctn (2 plt if LTL) | 560 | 4 | 4 | None | 2026-07-09 | 2026-07-17 | Returns direct to districts from the lab. | 14 | 40 | Front Range Dielectric Testing, Commerce City, CO |
| 26-0722 | STO | Spearfish District Yard | Spearfish, SD | PE gas pipe, 2 in. MDPE coils | 22 coils | 11900 | 44 | 7 | None | 2026-07-20 | 2026-07-23 | Yard has a loader with forks. Truck comes back empty if it's ours. |   |   | Spearfish District Yard, Spearfish, SD |
| 26-0723 | RPR | Lakeshore Switchgear Service | Waukesha, WI | Vacuum breakers, 15 kV, 6 ea, for overhaul | 6 crates | 19600 | 22 | 8 | Air-ride, no rail | 2026-07-21 | 2026-07-31 | Mfr handling sheet: air-ride only, no rail. Shock indicators on every crate. |   |   | Lakeshore Switchgear Service, Waukesha, WI |

**Sheet: Drops**

| Loads with more than one drop |   |   |   |
|---|---|---|---|
| Copied from July\_outbound\_loads.xlsx. |   |   |   |
| Load no. | Drop | Gross wt (lb) | Trailer space (linear ft) |
| 26-0712 | Lewistown Yard | 9500 | 12 |
| 26-0712 | Great Falls Yard | 16500 | 20 |
| 26-0712 | Havre Yard | 14000 | 16 |
| 26-0713 | Miles City Yard | 4200 | 8 |
| 26-0713 | Glendive Yard | 3100 | 6 |
| 26-0713 | Sidney Yard | 5600 | 10 |

**Sheet: Carriers**

| Carrier emission figures, calendar 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Carrier\_emission\_figures\_2026.xlsx (SmartWay, pulled 3/12/2026). The Crane column is added, taken from the notes. Company truck CO2 comes from the trip log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Carrier | Mode | Figure is per | CO2 (g) | NOx (g) | PM2.5 (g) | Max wt (lb) | Max trailer space (linear ft) | Max piece (ft) | Takes PCB 50 ppm+ | Takes liquid in totes | Air-ride | Notes | Crane |
| HLNF | Hi-Line Freight | LTL | ton-mile | 189 | 0.71 | 0.014 | 20000 | 24 | 16 | N | N | N | MT, ND, northern WY, western SD. Limits are per consignment. | N |
| BSMX | Bison Summit Motor Express | LTL | ton-mile | 139 | 0.46 | 0.0092 | 20000 | 24 | 16 | N | N | N | MT, WY, CO, UT, AZ, ID. Limits are per consignment. | N |
| PLMF | Prairie Lakes Motor Freight | LTL | ton-mile | 142 | 0.33 | 0.0061 | 20000 | 24 | 16 | N | Y | Y | National. Limits are per consignment. | N |
| RDCT | Redcliff Transport | TL van | vehicle-mile | 1585 | 3.1 | 0.048 | 45000 | 53 | 52 | N | Y | Y | 53 ft van | N |
| GMTL | Gallatin Mountain Truckload | TL van | vehicle-mile | 1628 | 2.05 | 0.021 | 44500 | 53 | 52 | N | N | Y | 53 ft van | N |
| SWFB | Sweetgrass Flatbed | TL flatbed | vehicle-mile | 1742 | 3.35 | 0.052 | 47500 | 48 | 53 | N | N | N | 48 ft flatbed. No crane, customer unloads. | N |
| TSEV | Tri-State Environmental Transport | PCB / hazmat TL | vehicle-mile | 1820 | 3.6 | 0.058 | 42000 | 48 | 48 | Y | Y | Y | Tractor and 48 ft van, exclusive use | N |
| MSHZ | Mission Hazmat Services | PCB / hazmat straight truck | vehicle-mile | 1265 | 2.4 | 0.039 | 12000 | 22 | 20 | Y | Y | N | 24 ft box, exclusive use | N |
| FRDY | Front Range Drayage | Intermodal dray | vehicle-mile | 1765 | 3.95 | 0.066 | 43500 | 52 | 50 | N | Y | N | Billings to and from Denver ramp. Nearest ramp for us. | N |
| DDRY | Destination dray (average) | Intermodal / rail dray | vehicle-mile | 1830 | 4.2 | 0.071 | 43500 | 52 | 50 | N | Y | N | Used where the far-end drayman isn't known yet | N |
| YTRN | Laurel Transload | Rail transload dray | vehicle-mile | 1905 | 4.6 | 0.078 | 43500 | 50 | 48 | N | N | N | Billings to Laurel, load to boxcar. No liquids. | N |
| RLIM | Class I rail, intermodal | Rail | ton-mile | 22.4 | 0.33 | 0.0085 | 43500 | 52 | 50 | N | Y | N | One figure for all railroads | N |
| RLCL | Class I rail, carload | Rail | ton-mile | 22.4 | 0.33 | 0.0085 | 140000 | 50 | 48 | N | N | N | One figure for all railroads. 50 ft boxcar. | N |
| CPGD | Continental Parcel, ground | Parcel | ton-mile | 592 | 1.9 | 0.031 | 150 |   | 9 | N | N | N | Weight limit is per carton | N |
| CPAR | Continental Parcel, air | Parcel air | ton-mile | 1340 | 5.2 | 0.045 | 150 |   | 9 | N | N | N | Weight limit is per carton. Air legs only, ground ends are CPGD. | N |
| NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | vehicle-mile | trip log | 2.6 | 0.031 | 42000 | 48 | 53 | N | N | N | Units 412, 415, 418 | Y |
| NBE-S | Our straight truck, 26 ft box | Company truck | vehicle-mile | trip log | 1.85 | 0.024 | 15000 | 26 | 24 | N | N | N | Units 231, 236 | N |

**Sheet: Trip log**

| Company truck trip log, 2026 to date |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Fleet\_trip\_log\_2026.csv. The last column is added and decides what counts toward mpg. |   |   |   |   |   |   |   |   |   |   |
| trip\_no | date | unit | route\_code | direction | run | load\_lb | miles | gallons | remarks | Counts toward mpg? |
| T26-001 | 2026-01-12 | 418 | KAL-US2 | OUT | Billings-Kalispell | 28300 | 446 | 88.1 |   | Yes |
| T26-001 | 2026-01-13 | 418 | KAL-US2 | BACK | Kalispell-Billings | 0 | 451 | 65.5 |   | Yes |
| T26-002 | 2026-01-19 | 231 | SHR-I90 | OUT | Billings-Sheridan | 11300 | 136 | 16.1 |   | Yes |
| T26-002 | 2026-01-19 | 231 | SHR-I90 | BACK | Sheridan-Billings | 0 | 133 | 13.7 |   | Yes |
| T26-003 | 2026-01-20 | 415 | SPF-I90 | OUT | Billings-Spearfish | 19600 | 330 | 49.9 |   | Yes |
| T26-003 | 2026-01-21 | 415 | SPF-I90 | BACK | Spearfish-Billings | 0 | 330 | 42.3 |   | Yes |
| T26-004 | 2026-01-26 | 415 | BZN-I90 | OUT | Billings-Bozeman | 26700 | 146 | 24 |   | Yes |
| T26-004 | 2026-01-26 | 415 | BZN-I90 | BACK | Bozeman-Billings | 0 | 140 | 18.6 |   | Yes |
| T26-005 | 2026-01-27 | 415 | SPF-212 | OUT | Billings-Spearfish | 20700 | 277 | 44.6 |   | Yes |
| T26-005 | 2026-01-28 | 415 | SPF-212 | BACK | Spearfish-Billings | 0 | 281 | 38.8 |   | Yes |
| T26-006 | 2026-02-02 | 418 | NOR-LHG | OUT | Billings-Lewistown-Havre-Great Falls | 39100 | 384 | 63 |   | Yes |
| T26-006 | 2026-02-03 | 418 | NOR-LHG | BACK | Great Falls-Billings | 17800 | 221 | 35.1 | retired xfmrs ex Great Falls | No, loaded home |
| T26-007 | 2026-02-03 | 236 | EAS-I94 | OUT | Billings-Miles City-Glendive-Sidney | 14300 | 273 | 32 |   | Yes |
| T26-007 | 2026-02-04 | 236 | EAS-I94 | BACK | Sidney-Billings | 0 | 279 | 28.7 |   | Yes |
| T26-008 | 2026-02-09 | 412 | BZN-I90 | OUT | Billings-Bozeman | 36700 | 143 | 23 |   | Yes |
| T26-008 | 2026-02-09 | 412 | BZN-I90 | BACK | Bozeman-Billings | 0 | 146 | 19.2 |   | Yes |
| T26-009 | 2026-02-11 | 415 | NOR-LGH | OUT | Billings-Lewistown-Great Falls-Havre | 33200 | 349 | 58.2 |   | Yes |
| T26-009 | 2026-02-12 | 415 | NOR-LGH | BACK | Havre-Billings | 0 | 246 | 32.4 |   | Yes |
| T26-010 | 2026-02-16 | 412 | NOR-LHG | OUT | Billings-Lewistown-Havre-Great Falls | 33600 | 382 | 62.5 |   | Yes |
| T26-010 | 2026-02-17 | 412 | NOR-LHG | BACK | Great Falls-Billings | 14500 | 223 | 36.1 | retired xfmrs ex Great Falls | No, loaded home |
| T26-011 | 2026-02-19 | 236 | SHR-I90 | OUT | Billings-Sheridan | 6700 | 134 | 15.4 |   | Yes |
| T26-011 | 2026-02-19 | 236 | SHR-I90 | BACK | Sheridan-Billings | 0 | 132 | 13.4 |   | Yes |
| T26-012 | 2026-02-23 | 415 | KAL-I90 | OUT | Billings-Kalispell | 28900 | 462 | 79.6 |   | Yes |
| T26-012 | 2026-02-24 | 415 | KAL-I90 | BACK | Kalispell-Billings | 0 | 462 | 62.2 |   | Yes |
| T26-013 | 2026-02-26 | 231 | EAS-I94 | OUT | Billings-Miles City-Glendive-Sidney | 12100 | 274 | 33.5 |   | Yes |
| T26-013 | 2026-02-27 | 231 | EAS-I94 | BACK | Sidney-Billings | 0 | 272 | 28.9 |   | Yes |
| T26-014 | 2026-03-02 | 418 | SPF-I90 | OUT | Billings-Spearfish | 20100 | 329 | 50 |   | Yes |
| T26-014 | 2026-03-03 | 418 | SPF-I90 | BACK | Spearfish-Billings | 0 | 335 | 40.8 |   | Yes |
| T26-015 | 2026-03-05 | 231 | SHR-I90 | OUT | Billings-Sheridan | 12100 | 134 | 15.9 |   | Yes |
| T26-015 | 2026-03-05 | 231 | SHR-I90 | BACK | Sheridan-Billings | 0 | 134 | 14.2 |   | Yes |
| T26-016 | 2026-03-09 | 418 | BZN-I90 | OUT | Billings-Bozeman | 19500 | 142 | 23.7 |   | Yes |
| T26-016 | 2026-03-09 | 418 | BZN-I90 | BACK | Bozeman-Billings | 0 | 142 | 18.5 |   | Yes |
| T26-017 | 2026-03-16 | 412 | BZN-I90 | OUT | Billings-Bozeman | 33300 | 139 | 23.2 |   | Yes |
| T26-017 | 2026-03-16 | 412 | BZN-I90 | BACK | Bozeman-Billings | 0 | 141 | 18.3 |   | Yes |
| T26-018 | 2026-03-17 | 236 | EAS-200 | OUT | Billings-Miles City-Glendive-Sidney | 9400 | 275 | 33.1 |   | Yes |
| T26-018 | 2026-03-18 | 236 | EAS-200 | BACK | Sidney-Billings | 0 | 317 | 32.3 |   | Yes |
| T26-019 | 2026-03-23 | 415 | BTE-I90 | OUT | Billings-Butte | 32100 | 222 | 38.5 |   | Yes |
| T26-019 | 2026-03-23 | 415 | BTE-I90 | BACK | Butte-Billings | 0 | 228 | 30.5 |   | Yes |
| T26-020 | 2026-03-24 | 415 | BTE-I90 | OUT | Billings-Butte | 22100 | 223 | 38.7 |   | Yes |
| T26-020 | 2026-03-24 | 415 | BTE-I90 | BACK | Butte-Billings | 0 | 226 | 30.2 |   | Yes |
| T26-021 | 2026-03-30 | 418 | SPF-212 | OUT | Billings-Spearfish | 25200 | 275 | 46.3 |   | Yes |
| T26-021 | 2026-03-31 | 418 | SPF-212 | BACK | Spearfish-Billings | 0 | 283 | 38.3 |   | Yes |
| T26-022 | 2026-04-01 | 231 | EAS-200 | OUT | Billings-Miles City-Glendive-Sidney | 13100 | 273 | 32.7 |   | Yes |
| T26-022 | 2026-04-02 | 231 | EAS-200 | BACK | Sidney-Billings | 0 | 319 | 32.7 |   | Yes |
| T26-023 | 2026-04-06 | 412 | NOR-LGH | OUT | Billings-Lewistown-Great Falls-Havre | 35800 | 350 | 57.7 |   | Yes |
| T26-023 | 2026-04-07 | 412 | NOR-LGH | BACK | Havre-Billings | 0 | 253 | 33.6 |   | Yes |
| T26-024 | 2026-04-08 | 412 | BTE-I90 | OUT | Billings-Butte | 26100 | 227 | 37.9 |   | Yes |
| T26-024 | 2026-04-08 | 412 | BTE-I90 | BACK | Butte-Billings | 12100 | 224 | 34.2 | surplus poles ex Butte | No, loaded home |
| T26-025 | 2026-04-13 | 231 | SHR-I90 | OUT | Billings-Sheridan | 8500 | 135 | 16.1 |   | Yes |
| T26-025 | 2026-04-13 | 231 | SHR-I90 | BACK | Sheridan-Billings | 0 | 133 | 13.8 |   | Yes |
| T26-026 | 2026-04-16 | 418 | SPF-I90 | OUT | Billings-Spearfish | 21300 | 328 | 51.3 |   | Yes |
| T26-026 | 2026-04-17 | 418 | SPF-I90 | BACK | Spearfish-Billings | 0 | 330 | 41.3 |   | Yes |
| T26-027 | 2026-04-20 | 415 | KAL-I90 | OUT | Billings-Kalispell | 32100 | 460 | 77.4 |   | Yes |
| T26-028 | 2026-04-20 | 412 | KAL-I90 | OUT | Billings-Kalispell | 29900 | 465 | 31.4 | VOID - second fuel receipt lost | No, void |
| T26-027 | 2026-04-21 | 415 | KAL-I90 | BACK | Kalispell-Billings | 0 | 465 | 60.5 |   | Yes |
| T26-028 | 2026-04-21 | 412 | KAL-I90 | BACK | Kalispell-Billings | 0 | 464 | 61.9 | VOID - see OUT | No, void |
| T26-029 | 2026-04-23 | 412 | KAL-I90 | OUT | Billings-Kalispell | 30900 | 463 | 77.9 |   | Yes |

… (29 more rows in the original file)
