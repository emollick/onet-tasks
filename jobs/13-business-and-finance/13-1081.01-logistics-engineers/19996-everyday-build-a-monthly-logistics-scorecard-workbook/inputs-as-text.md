# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OPS-014\_outbound\_service\_policy.docx

[Open the file](inputs/OPS-014_outbound_service_policy.docx) · Word document, 40 KB

| Effective  | 1 April 2026                                                                                |
|------------|---------------------------------------------------------------------------------------------|
| Owner      | Wanda Howell, DC Manager                                                                    |
| Approved   | Denise Luna, VP Operations                                                                  |
| Applies to | All orders entered in the order system for customers of the Sidney distribution center (DC) |

#### 1. Order types

| **Code** | **Type**                                              | **Service promise applies** |
|----------|-------------------------------------------------------|-----------------------------|
| ST       | Stock order shipped from the DC                       | Yes                         |
| WC       | Will call, picked up at the counter                   | No                          |
| DS       | Drop ship, sent by the supplier, who pays the freight | No                          |
| SM       | Samples and no-charge goods shipped from the DC       | No                          |

Order status is CL (closed), OP (open) or CX (whole order cancelled by the customer before shipping). A CX order is not a service order.

#### 2. When an order is received

A business day is Monday to Friday, except the holidays in section 9. An order entered on a business day before the cutoff for its lane is received that day. Any other order is received on the next business day. All times are Mountain Time, which is how the order system stamps them.

#### 3. Lanes

| **Lane** | **Service**                   | **Cutoff** | **Ships**         | **Transit after shipping** |
|----------|-------------------------------|------------|-------------------|----------------------------|
| F1       | Own fleet, Nebraska Panhandle | 3:00 pm    | Next business day | Same day                   |
| F2       | Own fleet, northeast Colorado | 3:00 pm    | Next business day | Same day                   |
| F3       | Own fleet, southeast Wyoming  | 3:00 pm    | Next business day | Same day                   |
| P1       | Parcel, one-day zone          | 2:00 pm    | Day received      | 1 business day             |
| P2       | Parcel, two-day zone          | 2:00 pm    | Day received      | 2 business days            |
| L3       | LTL, all points               | 11:00 am   | Day received      | 3 business days            |

The lane on the order sets the promise, even if a shipment later goes another way. Carrier codes are LAHS (own fleet), PVPX (Platte Valley Parcel Express) and MGFL (Mid-Grasslands Freight Lines, LTL).

#### 4. Promised date

The standard date is the day the order ships under section 3 plus the transit for its lane, in business days. If the customer requests a later date, the promised date is the requested date, and the order must ship the lane’s transit days ahead of it. If the customer requests an earlier date, the standard date stands.

| **Order**                                                                                                         | **Must ship** | **Promised**  |
|-------------------------------------------------------------------------------------------------------------------|---------------|---------------|
| F1, entered Thu 2 July, 3:40 pm. Missed the cutoff, and Friday 3 July is a holiday, so it is received Mon 6 July. | Tue 7 July    | Tue 7 July    |
| L3, entered Mon 3 August, 9:00 am, requested Fri 14 August. The standard date is Thu 6 August.                    | Tue 11 August | Fri 14 August |

#### 5. Refrigerated product

Items with temperature code R are refrigerated. They go by fleet or parcel, never LTL.

Parcel hold. A parcel order with a refrigerated line ships only on a day from which normal transit has no weekend day or holiday in it. If the order would otherwise ship on another day, it is held to the next business day that qualifies, and its standard date moves with it. Example: a refrigerated P2 order entered Thu 6 August at 10:15 am is held to Mon 10 August and promised Wed 12 August. The order desk does not accept a requested date that would break this rule.

Loggers. Every refrigerated shipment carries a temperature logger. A shipment passes if all three hold:

- lowest reading 32 °F or above

- highest reading 59 °F or below

- no more than 60 minutes in total above 46 °F

A download marked ERR cannot be read. Logger units are reused, so downloads are matched on shipment number.

#### 6. Fill, backorders and cancellations

Qty_Rel1 is the quantity filled when the order is first released to the floor. What cannot be filled is backordered and goes on a later shipment (Seq 2). If nothing on the order can be filled, the first shipment (Seq 1) waits for stock.

| **Field** | **Code** | **Meaning**                                                                           |
|-----------|----------|---------------------------------------------------------------------------------------|
| Ln_Stat   | C        | Closed                                                                                |
| Ln_Stat   | B        | Backorder still open                                                                  |
| Ln_Stat   | X        | Cancelled by the customer before release                                              |
| Ln_Code   | MBO      | Supplier is out of stock. Still counts as a short line.                               |
| Ln_Code   | SUB      | Filled with a substitute the customer approved. Counts as filled.                     |
| Ln_Code   | CBO      | Customer cancelled the backorder after a short release. Still counts as a short line. |

#### 7. Fleet cost

Fleet cost for the month is pooled across F1, F2 and F3 and shared to business units by stops. A stop is one customer on one run, however many orders or shipments are dropped there. Run numbers are the route and date (F1-260803). Fleet shipments show no carrier charge in the shipment file.

#### 8. Claims

| **Reason** | **Meaning**                               | **Logistics error**           |
|------------|-------------------------------------------|-------------------------------|
| SHT        | Short: invoiced but not in the shipment   | Yes                           |
| MIS        | Wrong item picked                         | Yes                           |
| DMG        | Damaged                                   | Yes                           |
| TMP        | Out of temperature on arrival             | Yes                           |
| LAT        | Complaint about a late delivery           | No, measured by delivery date |
| PRC        | Price dispute                             | No                            |
| CHG        | Customer ordered in error or changed mind | No                            |
| EXP        | Short dating                              | No                            |

A claim counts against the order it names unless it is denied. Open claims count.

#### 9. Holidays

The DC and all carriers are closed on these days.

| **2026**                               | **2027**      |
|----------------------------------------|---------------|
| Thu 1 January                          | Fri 1 January |
| Mon 25 May (Memorial Day)              |               |
| Fri 3 July (Independence Day observed) |               |
| Mon 7 September (Labor Day)            |               |
| Thu 26 November (Thanksgiving)         |               |
| Fri 25 December (Christmas)            |               |

#### Revision history

| **Rev.** | **Date**    | **Change**                                                           |
|----------|-------------|----------------------------------------------------------------------|
| 4        | 12 Feb 2024 | Added route F3, moved Torrington and Cheyenne off parcel             |
| 5        | 3 Mar 2025  | Parcel cutoff moved from 1:00 pm to 2:00 pm                          |
| 6        | 1 Apr 2026  | Logger limits restated. Fleet cost shared by stops instead of weight |

## claims\_log\_2026.xlsx

[Open the file](inputs/claims_log_2026.xlsx) · Excel workbook, 13 KB

**Sheet: 2026 from June**

| Customer claims log, June 2026 on |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Logged | Order | Cust\_No | Customer | Item | Reason | Qty | Credit | Status | By | Notes |
| 2026-06-01 | 513694 | 12720 | Hackberry Feedyard | 30-1482 | SHT | 1 | 845 | Approved | TLS | missing from tote |
| 2026-06-01 | 514119 | 10437 | Chalk Bluffs Mixed Practice Vet | 30-1754 | SHT | 1 | 11 | Approved | AVH | missing from tote |
| 2026-06-01 | 514204 | 12072 | Spotted Tail Feeders LLC | 30-1516 | SHT | 1 | 231 | Approved | KJM | inv 5, rcvd 4 |
| 2026-06-01 | 514310 | 11262 | Tollefson Feed &amp; Tack | 30-1907 | PRC | 1 | 5.88 | Approved | OT | contract price not applied |
| 2026-06-02 | 514720 | 10402 | Hackberry Vet Svc | 10-1261 | SHT | 1 | 27 | Approved | KJM | inv 4, rcvd 3 |
| 2026-06-03 | 514745 | 10848 | Applegate Dairy LLC | 30-1788 | MIS | 12 | 0 | Denied | AVH | got wrong size |
| 2026-06-03 | SO 514234 | 10973 | Tollefson Farmers Co-op | 70-2400 | MIS | 4 |   | Open | TLS | got wrong size |
| 2026-06-08 | 514597 | 12495 | Limestone Farm Store | 30-2111 | SHT | 1 | 74 | Approved | AVH | inv 4, rcvd 3 |
| 2026-06-08 | 514603 | 10757 | Buffalo Grass Pet &amp; Vet Hospital | 10-1278 | MIS | 4 | 96 | Approved | TLS | got wrong size |
| 2026-06-08 | 514720 | 10402 | Hackberry Vet Svc | 30-2077 | MIS | 4 | 48 | Approved | TLS | rcvd Gauze 4x4 8-ply 4000/cs instead |
| 2026-06-08 | 514976 | 10408 | Box Butte Ranch Supply | 10-1057 | MIS | 2 | 0 | Denied | OT | got wrong size |
| 2026-06-10 | 515106 | 10568 | Lindgren Animal Hospital | 30-2077 | MIS | 4 | 48 | Approved | AVH | rcvd Implant, steer/hfr 100 hd instead |
| 2026-06-12 | SO 515266 | 10735 | Tollefson Feedyard | 30-2264 | EXP | 5 | 120 | Approved | TLS | short dated |
| 2026-06-15 | 515269 | 11440 | Beckner Vet Clinic &amp; Supply | 30-2060 | LAT | 1 | 0 | Approved | TLS | arrived after chute day |
| 2026-06-15 | 515384 | 10713 | Old Trail Farm Store | 10-1142 | CHG | 9 | 522 | Approved | OT | ordered in error |
| 2026-06-15 | 515548 | 11015 | Windmill Co-op Ag Supply | 30-2264 | SHT | 1 | 24 | Approved | TLS | short 1 on pkg slip |
| 2026-06-15 | SO 515329 | 12467 | Beckner Country Store | 30-2196 | DMG | 1 | 27 | Approved | AVH | btl broken in box |
| 2026-06-16 | 515501 | 11710 | Windmill Mixed Practice Vet | 10-1244 | SHT | 2 | 62 | Approved | AVH | inv 18, rcvd 16 |
| 2026-06-16 | 515697 | 10957 | Spotted Tail Farm Store | 10-1108 | SHT | 8 | 312 | Approved | OT | inv 20, rcvd 12 |
| 2026-06-17 | 515776 | 11245 | Horse Creek Farmers Co-op | 30-1907 | DMG | 5 | 245 | Approved | TLS | crushed ctn |
| 2026-06-18 | 515609 | 11463 | Chalk Bluffs Veterinary Service PC | 10-1295 | SHT | 1 | 118 | Approved | TLS | inv 2, rcvd 1 |
| 2026-06-22 | 515782 | 11153 | Wiedeman Feed &amp; Tack | 30-2349 | CHG | 2 | 26 | Approved | OT | no longer needed |
| 2026-06-22 | 515803 | 11710 | Windmill Mixed Practice Vet | 10-1040 | EXP | 3 | 504 | Approved | AVH | short dated |
| 2026-06-22 | 515933 | 12184 | Brandt Animal Clinic | 30-1686 | DMG | 1 | 176 | Approved | KJM | leaked in transit |
| 2026-06-22 | 515937 | 11988 | Brandt Ranch Supply | 30-2230 | DMG | 2 | 48 | Approved | OT | crushed ctn |
| 2026-06-24 | 515068 | 11253 | Prairie Wind Farmers Co-op | 30-1788 | DMG | 1 | 289 | Approved | OT | btl broken in box |
| 2026-06-24 | 516056 | 90001 | House account - counter | 30-2315 | MIS | 37 | 370 | Approved | AVH | rcvd Tulathromycin 100 mg/ml 500 ml instead |
| 2026-06-25 | 516097 | 12842 | Hruska Country Store | 30-2128 | DMG | 1 | 15 | Approved | KJM | pallet shifted, 1 damaged |
| 2026-06-25 | 516330 | 11514 | High Line Ranch Supply | 10-1176 | PRC | 3 | 31.68 | Approved | TLS | billed at old price |
| 2026-06-29 | 515466 | 10498 | Bluestem Veterinary Service PC | 30-1839 | SHT | 1 | 236 | Approved | OT | missing from tote |
| 2026-06-29 | 516054 | 10668 | Kuhlman Ranch &amp; Home | 10-1193 | MIS | 4 | 296 | Approved | AVH | wrong item pulled, RA issued |
| 2026-06-29 | 516211 | 10780 | Rasmuss Feeders LLC | 30-1788 | DMG | 1 | 289 | Approved | KJM | leaked in transit |
| 2026-06-29 | 516349 | 11600 | Badger Hole Animal Hospital | 30-1992 | SHT | 1 | 17 | Approved | AVH | inv 1, rcvd 0 |
| 2026-06-29 | SO 516277 | 12045 | Schumaker Ranch Supply | 10-1091 | DMG | 6 | 372 | Approved | KJM | crushed ctn |
| 2026-07-01 | 516463 | 12786 | Horse Creek Country Store | 70-2485 | SHT | 21 | 147 | Approved | TLS | inv 46, rcvd 25 |
| 2026-07-02 | 516726 | 10757 | Buffalo Grass Pet &amp; Vet Hospital | 10-1210 | SHT | 1 | 69 | Approved | OT | missing from tote |
| 2026-07-06 | 516450 | 11253 | Prairie Wind Farmers Co-op | 30-2043 | SHT | 1 | 13 | Approved | OT | short 1 on pkg slip |
| 2026-07-06 | 516604 | 11596 | Wiedeman Co-op Ag Supply | 70-2383 | DMG | 1 | 128 | Approved | OT | leaked in transit |
| 2026-07-06 | 516617 | 10317 | Sheep Creek Vet Svc | 10-1380 | DMG | 1 | 23 | Approved | AVH | crushed ctn |
| 2026-07-07 | SO 516963 | 10893 | Kestrel Veterinary Service PC | 30-1873 | MIS | 3 | 27 | Approved | KJM | wrong item pulled, RA issued |
| 2026-07-07 | SO 517010 | 12467 | Beckner Country Store | 30-2060 | MIS | 3 | 39 | Approved | AVH | got wrong size |
| 2026-07-08 | 516843 | 12146 | Zeiler Country Store | 30-1856 | MIS | 14 | 70 | Approved | TLS | got wrong size |
| 2026-07-09 | 517033 | 10317 | Sheep Creek Vet Svc | 30-2026 | SHT | 1 | 62 | Approved | KJM | missing from tote |
| 2026-07-10 | 517134 | 12786 | Horse Creek Country Store | 30-2298 | SHT | 1 | 212 | Approved | OT | missing from tote |
| 2026-07-13 | 517031 | 12682 | Wildcat Rim Ranch Supply | 30-1686 | PRC | 1 | 21.12 | Approved | OT | contract price not applied |
| 2026-07-13 | 517068 | 11596 | Wiedeman Co-op Ag Supply | 10-1244 | PRC | 1 | 3.72 | Approved | KJM | billed at old price |
| 2026-07-13 | 517274 | 12820 | Marlatt Feedlot Inc | 30-2281 | MIS | 13 | 533 | Approved | KJM | wrong item pulled, RA issued |
| 2026-07-13 | 517275 | 12554 | Larkspur Mixed Practice Vet | 10-1312 | LAT | 1 | 0 | Approved | KJM | arrived after chute day |
| 2026-07-20 | 517824 | 12127 | Old Trail Feedlot Inc | 70-2434 | MIS | 34 | 1394 | Approved | OT | rcvd OB lube 1 gal instead |
| 2026-07-20 | SO 517700 | 90002 | House account - employee purch | 30-2332 | MIS | 5 | 235 | Approved | TLS | got wrong size |
| 2026-07-21 | SO 517658 | 12105 | Sandhill Cattle Feeders | 30-1533 | MIS | 4 |   | Open | TLS | wrong item pulled, RA issued |
| 2026-07-23 | 517735 | 12820 | Marlatt Feedlot Inc | 30-2230 | MIS | 46 | 1104 | Approved | AVH | wrong item pulled, RA issued |
| 2026-07-24 | 518166 | 11032 | Plum Thicket Pet &amp; Vet Hospital | 10-1227 | MIS | 2 | 0 | Denied | OT | wrong item pulled, RA issued |
| 2026-07-27 | 518207 | 10597 | Hackberry Farm Store | 30-1907 | DMG | 4 | 196 | Approved | AVH | leaked in transit |
| 2026-07-30 | 518307 | 11268 | Chalk Bluffs Animal Hospital | 30-2009 | DMG | 2 | 18 | Approved | OT | leaked in transit |
| 2026-08-03 | 518391 | 11839 | Dry Fork Veterinary Clinic | 30-1618 | DMG | 1 | 13 | Approved | KJM | leaked in transit |
| 2026-08-03 | 518394 | 12184 | Brandt Animal Clinic | 30-1992 | DMG | 1 | 17 | Approved | KJM | pallet shifted, 1 damaged |
| 2026-08-03 | 518408 | 11973 | Rush Creek Veterinary Service PC | 10-1074 | LAT | 6 |   | Open | OT | cust upset re: late |

… (58 more rows in the original file)

## customer\_master.xlsx

[Open the file](inputs/customer_master.xlsx) · Excel workbook, 13 KB

**Sheet: Customers**

| Cust\_No | Name | City | State | Zip | Class | Dflt\_Lane | Acct\_Since |
|---|---|---|---|---|---|---|---|
| 10253 | Applegate Feed &amp; Tack | Imperial | NE | 69033 | RT | P1 | 2002 |
| 10263 | Hackberry Animal Hospital | Goodland | KS | 67735 | VC | P2 | 2007 |
| 10290 | Broken Spoke Animal Clinic | Guernsey | WY | 82214 | VC | F3 | 2010 |
| 10309 | Rasmuss Animal Clinic | Kimball | NE | 69145 | VC | F1 | 2000 |
| 10317 | Sheep Creek Vet Svc | Grant | NE | 69140 | VC | P1 | 2011 |
| 10342 | Muddy Creek Mixed Practice Vet | Valentine | NE | 69201 | MX | P2 | 2014 |
| 10364 | Crow Butte Mixed Practice Vet | Morrill | NE | 69358 | MX | F1 | 1999 |
| 10373 | Lindgren Feedlot Inc | Scottsbluff | NE | 69361 | FL | F1 | 2004 |
| 10402 | Hackberry Vet Svc | Brush | CO | 80723 | VC | F2 | 2004 |
| 10408 | Box Butte Ranch Supply | Bayard | NE | 69334 | RT | F1 | 2013 |
| 10437 | Chalk Bluffs Mixed Practice Vet | Imperial | NE | 69033 | MX | P1 | 1996 |
| 10459 | Hoagland Feeders LLC | Scottsbluff | NE | 69361 | FL | F1 | 2023 |
| 10486 | Horse Creek Large Animal Vet | Gillette | WY | 82718 | MX | P2 | 2014 |
| 10498 | Bluestem Veterinary Service PC | Rapid City | SD | 57701 | MX | P2 | 2012 |
| 10505 | Cottonwood Animal Hospital | Grant | NE | 69140 | VC | P1 | 2025 |
| 10518 | Muddy Creek Ranch &amp; Home | Colby | KS | 67701 | RT | P2 | 2023 |
| 10547 | Kuhlman Feed &amp; Tack | Laramie | WY | 82070 | RT | P1 | 2012 |
| 10560 | Applegate Pet &amp; Vet Hospital | Yuma | CO | 80759 | VC | F2 | 2010 |
| 10568 | Lindgren Animal Hospital | Casper | WY | 82601 | VC | P2 | 1997 |
| 10577 | Stateline Veterinary Clinic | Goodland | KS | 67735 | VC | P2 | 2008 |
| 10597 | Hackberry Farm Store | Imperial | NE | 69033 | RT | P1 | 2015 |
| 10618 | Old Trail Animal Clinic | Cheyenne | WY | 82001 | VC | F3 | 2016 |
| 10635 | Sorensen Vet Svc | Ogallala | NE | 69153 | VC | P1 | 2008 |
| 10638 | Bluestem Pet &amp; Vet Hospital | Pine Bluffs | WY | 82082 | VC | F3 | 2008 |
| 10662 | Rasmuss Pet &amp; Vet Hospital | North Platte | NE | 69101 | VC | P1 | 2006 |
| 10668 | Kuhlman Ranch &amp; Home | Wheatland | WY | 82201 | RT | F3 | 2019 |
| 10684 | Snake River Pet &amp; Vet Hospital | Rapid City | SD | 57701 | VC | P2 | 2019 |
| 10700 | Box Butte Feedyard | Yuma | CO | 80759 | FL | F2 | 2023 |
| 10713 | Old Trail Farm Store | Fort Collins | CO | 80524 | RT | P1 | 2010 |
| 10735 | Tollefson Feedyard | Bridgeport | NE | 69336 | FL | F1 | 2017 |
| 10748 | Lindgren Country Store | Haxtun | CO | 80731 | RT | F2 | 1997 |
| 10752 | Windmill Country Store | Brush | CO | 80723 | RT | F2 | 2008 |
| 10757 | Buffalo Grass Pet &amp; Vet Hospital | Colby | KS | 67701 | VC | P2 | 2000 |
| 10780 | Rasmuss Feeders LLC | Wray | CO | 80758 | FL | F2 | 2009 |
| 10783 | Sandhill Mixed Practice Vet | Gering | NE | 69341 | MX | F1 | 2006 |
| 10801 | Marlatt Veterinary Service PC | Grant | NE | 69140 | MX | P1 | 2001 |
| 10824 | Rush Creek Feedlot Inc | Lexington | NE | 68850 | FL | P1 | 2000 |
| 10842 | Pospisil Animal Clinic | Guernsey | WY | 82214 | VC | F3 | 2023 |
| 10848 | Applegate Dairy LLC | Guernsey | WY | 82214 | DY | F3 | 2005 |
| 10865 | Rush Creek Animal Clinic | Haxtun | CO | 80731 | VC | F2 | 2015 |
| 10893 | Kestrel Veterinary Service PC | Sterling | CO | 80751 | MX | F2 | 2008 |
| 10922 | North Divide Large Animal Vet | Yuma | CO | 80759 | MX | F2 | 2002 |
| 10925 | Marlatt Animal Hospital | Fort Morgan | CO | 80701 | VC | F2 | 2008 |
| 10935 | Wildcat Rim Vet Svc | Julesburg | CO | 80737 | VC | F2 | 1996 |
| 10957 | Spotted Tail Farm Store | Cheyenne | WY | 82001 | RT | F3 | 2025 |
| 10973 | Tollefson Farmers Co-op | Lexington | NE | 68850 | CO | P1 | 2009 |
| 11000 | Limestone Dairy | Haxtun | CO | 80731 | DY | F2 | 2022 |
| 11015 | Windmill Co-op Ag Supply | Gering | NE | 69341 | CO | F1 | 2005 |
| 11032 | Plum Thicket Pet &amp; Vet Hospital | Lexington | NE | 68850 | VC | P1 | 2022 |
| 11044 | Deadhorse Feedyard | Sterling | CO | 80751 | FL | F2 | 2009 |
| 11064 | Lindgren Feeders LLC | Holyoke | CO | 80734 | FL | F2 | 2014 |
| 11092 | Sage Flat Ranch &amp; Home | Imperial | NE | 69033 | RT | P1 | 2001 |
| 11118 | Schumaker Farm Store | Ainsworth | NE | 69210 | RT | P2 | 2005 |
| 11145 | Antelope Draw Feedyard | Bridgeport | NE | 69336 | FL | F1 | 2025 |
| 11153 | Wiedeman Feed &amp; Tack | Brush | CO | 80723 | RT | F2 | 2011 |
| 11181 | Vandeventer Feeders LLC | Colby | KS | 67701 | FL | P2 | 2000 |
| 11204 | Snake River Vet Svc | Brush | CO | 80723 | VC | F2 | 2020 |
| 11228 | Whitetail Animal Hospital | Ogallala | NE | 69153 | VC | P1 | 2006 |
| 11245 | Horse Creek Farmers Co-op | Morrill | NE | 69358 | CO | F1 | 2023 |

… (99 more rows in the original file)

**Sheet: Class codes**

| Class | Description | Business unit |
|---|---|---|
| VC | Veterinary clinic, companion animal | Clinic |
| MX | Mixed or large animal practice | Clinic |
| FL | Feedlot | Feedlot &amp; Dairy |
| DY | Dairy | Feedlot &amp; Dairy |
| RT | Farm and ranch store | Retail |
| CO | Cooperative, store or ag center | Retail |
| IN | House account (counter, employee purchase) | None |

## kpi\_targets\_and\_finance.xlsx

[Open the file](inputs/kpi_targets_and_finance.xlsx) · Excel workbook, 8 KB

**Sheet: Targets**

| Logistics scorecard: measures and targets |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Agreed at the operations meeting, 15 September 2026. In force from the June 2026 figures on. |   |   |   |   |   |   |   |   |   |   |
| No. | Measure | Unit | Better | Clinic target | Clinic limit | Feedlot &amp; Dairy target | Feedlot &amp; Dairy limit | Retail target | Retail limit | What was agreed |
| 1 | Shipped on schedule | % of orders | Higher | 95 | 92 | 95 | 92 | 95 | 92 | First shipment left on or before the day it had to leave to make the promised date. Not shipped is a miss. |
| 2 | Delivered on time | % of orders | Higher | 94 | 90 | 92 | 88 | 92 | 88 | First shipment delivered on or before the promised date. Early is on time. Not delivered, or no delivery date on file, is a miss. |
| 3 | Line fill | % of lines | Higher | 96 | 94 | 96 | 93 | 95 | 92 | Lines filled complete at first release. A part-filled line is a miss. Lines the customer cancelled are left out. |
| 4 | On time in full (OTIF) | % of orders | Higher | 80 | 75 | 84 | 75 | 80 | 70 | Delivered on time, and every line filled complete at first release. Cancelled lines are left out. |
| 5 | Cold chain pass | % of readable shipments | Higher | 98 | 95 | 98 | 95 | 98 | 95 | Refrigerated shipments with a readable logger that stayed inside the limits in OPS-014. No reading is neither a pass nor a fail. |
| 5a | Logger capture | % of refrigerated shipments | Higher | 95 | 88 | 95 | 88 | 95 | 88 | Refrigerated shipments with a readable logger download. Always printed beside measure 5. |
| 6 | Outbound freight | % of net sales | Lower | 5.8 | 6.5 | 2.5 | 3 | 5 | 5.5 | What we pay: carrier charges plus the fleet cost share. Backorder and sample shipments are in. Freight charged to customers is not netted off. |
| 7 | Logistics claims | per 1,000 order lines | Lower | 5 | 7 | 5 | 8 | 5 | 7 | Claims that count as logistics errors in OPS-014, on the orders in measure 3, over the same lines. |
| Status: green at target or better. Yellow from short of target down to the limit, limit included. Red past the limit. Status is set on the unrounded figure. |   |   |   |   |   |   |   |   |   |   |
| Month: measures 1, 2, 3, 4 and 7 go by the month of the promised date. Measures 5, 5a and 6 go by the month of the ship date. |   |   |   |   |   |   |   |   |   |   |
| Company column: shown for information. It has no target and no status. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Finance**

| Net sales and fleet cost by month |   |   |   |
|---|---|---|---|
| From the general ledger, L. Brooks. One column is added at each month-end close. |   |   |   |
| Net sales, DC stock orders | Jun 2026 | Jul 2026 | Aug 2026 |
| Clinic | 420287 | 423303 | 397599 |
| Feedlot &amp; Dairy | 529512 | 550025 | 793031 |
| Retail | 712118 | 541888 | 627121 |
| Total DC stock sales | 1661917 | 1515216 | 1817751 |
| Net of returns and credits. Drop ship and will call sales are not in these lines. |   |   |   |
| Fleet cost, routes F1 to F3 | Jun 2026 | Jul 2026 | Aug 2026 |
| 6110 Driver wages | 13984 | 14620 | 14310 |
| 6120 Payroll tax and benefits | 3916 | 4094 | 4007 |
| 6210 Diesel | 9143 | 9702 | 9988 |
| 6230 Truck lease, 3 units | 5685 | 5685 | 5685 |
| 6240 Repairs, tires, reefer service | 1462 | 2231 | 3174 |
| 6260 Fleet insurance | 1310 | 1310 | 1310 |
| 6270 Licenses, permits, IFTA | 212 | 187 | 344 |
| Total fleet cost | 35712 | 37829 | 38818 |

## logger\_downloads.csv

[Open the file](inputs/logger_downloads.csv) · CSV table, 96 KB

| Download | Logger\_SN | Ship\_No | Read\_Stat | Min\_F | Max\_F | Mins\_Over\_46F |
|---|---|---|---|---|---|---|
| 05/12/2026 14:47 | TL42570 | 880414 | OK | 39.1 | 45.3 | 0 |
| 05/14/2026 13:32 | TL49029 | 880417 | OK | 39.1 | 43.8 | 0 |
| 05/15/2026 12:46 | TL42692 | 880421 | OK | 38.8 | 43.5 | 0 |
| 05/18/2026 11:04 | TL42805 | 880425 | OK | 37.1 | 45.1 | 0 |
| 05/18/2026 11:27 | TL44392 | 880419 | OK | 36.1 | 45.6 | 0 |
| 05/21/2026 12:10 | TL46806 | 880429 | OK | 37.7 | 41.8 | 0 |
| 05/21/2026 13:35 | TL44584 | 880438 | OK | 37.5 | 42.3 | 0 |
| 05/22/2026 14:30 | TL48719 | 880416 | OK | 37.1 | 43.7 | 0 |
| 05/22/2026 14:34 | TL48403 | 880447 | OK | 37.9 | 44.4 | 0 |
| 05/22/2026 15:29 | TL43684 | 880444 | OK | 36.3 | 44.2 | 0 |
| 05/26/2026 09:53 | TL41046 | 880434 | OK | 37.3 | 47.0 | 46 |
| 05/26/2026 12:45 | TL48567 | 880443 | OK | 37.1 | 45.4 | 0 |
| 05/26/2026 12:47 | TL44639 | 880440 | OK | 38.9 | 42.5 | 0 |
| 05/26/2026 12:51 | TL48002 | 880423 | OK | 38.9 | 45.4 | 0 |
| 05/26/2026 15:21 | TL44266 | 880449 | OK | 38.3 | 44.4 | 0 |
| 05/26/2026 16:10 | TL45263 | 880436 | OK | 36.7 | 48.0 | 37 |
| 05/26/2026 16:39 | TL44496 | 880448 | OK | 35.8 | 45.1 | 0 |
| 05/26/2026 16:51 | TL44304 | 880428 | OK | 38.3 | 45.2 | 0 |
| 05/27/2026 09:56 | TL44733 | 880456 | OK | 37.8 | 44.6 | 0 |
| 05/27/2026 10:05 | TL41335 | 880462 | OK | 37.9 | 45.2 | 0 |
| 05/27/2026 16:48 | TL46753 | 880454 | OK | 37.3 | 43.2 | 0 |
| 05/28/2026 09:32 | TL42230 | 880478 | OK | 38.1 | 43.5 | 0 |
| 05/28/2026 11:13 | TL48032 | 880433 | OK | 36.1 | 43.1 | 0 |
| 05/28/2026 14:13 | TL41137 | 880464 | OK | 37.8 | 45.5 | 0 |
| 05/28/2026 15:51 | TL44496 | 880463 | OK | 39.1 | 44.1 | 0 |
| 05/29/2026 09:26 | TL48831 | 880472 | OK | 36.6 | 44.5 | 0 |
| 05/29/2026 10:24 | TL44496 | 880477 | OK | 36.9 | 41.7 | 0 |
| 05/29/2026 12:05 | TL47940 | 880466 | OK | 36.9 | 41.9 | 0 |
| 06/01/2026 08:08 | TL45731 | 880584 | OK | 38.7 | 43.6 | 0 |
| 06/01/2026 08:34 | TL45985 | 880468 | OK | 36.5 | 43.6 | 0 |
| 06/01/2026 11:32 | TL43527 | 880581 | OK | 38.9 | 52.0 | 50 |
| 06/01/2026 13:00 | TL43850 | 880578 | OK | 37.3 | 43.8 | 0 |
| 06/01/2026 13:30 | TL43125 | 880465 | OK | 35.9 | 44.1 | 0 |
| 06/01/2026 15:43 | TL44715 | 880471 | OK | 38.7 | 42.1 | 0 |
| 06/01/2026 16:04 | TL49569 | 880567 | OK | 36.0 | 43.4 | 0 |
| 06/01/2026 16:14 | TL47220 | 880460 | OK | 38.6 | 43.1 | 0 |
| 06/01/2026 16:44 | TL45991 | 880549 | OK | 37.8 | 44.1 | 0 |
| 06/02/2026 10:50 | TL46656 | 880564 | OK | 37.7 | 42.5 | 0 |
| 06/02/2026 10:56 | TL49545 | 880544 | OK | 39.2 | 42.4 | 0 |
| 06/02/2026 11:31 | TL49988 | 880683 | OK | 37.5 | 43.1 | 0 |
| 06/02/2026 11:49 | TL42336 | 880539 | OK | 38.2 | 45.5 | 0 |
| 06/02/2026 13:11 | TL40764 | 880555 | OK | 38.6 | 43.2 | 0 |
| 06/02/2026 13:38 | TL42570 | 880666 | OK | 38.7 | 42.5 | 0 |
| 06/02/2026 13:41 | TL44231 | 880534 | OK | 37.3 | 42.9 | 0 |
| 06/02/2026 14:00 | TL47851 | 880643 | OK | 38.1 | 47.3 | 34 |
| 06/02/2026 14:47 | TL49988 | 880568 | OK | 35.8 | 51.7 | 45 |
| 06/02/2026 16:37 | TL44266 | 880631 | OK | 38.4 | 49.5 | 7 |
| 06/03/2026 08:28 | TL42898 | 880532 | OK | 38.2 | 43.1 | 0 |
| 06/03/2026 08:55 | TL40855 | 880651 | OK | 37.6 | 49.4 | 27 |
| 06/03/2026 09:16 | TL47220 | 880644 | OK | 39.0 | 41.7 | 0 |
| 06/03/2026 09:41 | TL42985 | 880670 | OK | 37.0 | 41.6 | 0 |
| 06/03/2026 09:44 | TL42802 | 880653 | OK | 37.7 | 41.9 | 0 |
| 06/03/2026 09:51 | TL41965 | 880633 | OK | 38.1 | 42.4 | 0 |
| 06/03/2026 10:13 | TL45736 | 880642 | OK | 38.6 | 43.8 | 0 |
| 06/03/2026 10:16 | TL43355 | 880762 | OK | 36.7 | 43.9 | 0 |
| 06/03/2026 10:32 | TL43644 | 880453 | OK | 38.9 | 44.3 | 0 |
| 06/03/2026 11:25 | TL45985 | 880506 | OK | 38.7 | 41.9 | 0 |
| 06/03/2026 11:38 | TL43370 | 880647 | OK | 37.5 | 41.7 | 0 |
| 06/03/2026 11:49 | TL42802 | 880764 | OK | 36.1 | 45.0 | 0 |

… (1,982 more rows in the original file)

## order\_lines\_0601\_0831.csv

[Open the file](inputs/order_lines_0601_0831.csv) · CSV table, 731 KB

| Order\_No | Ln | Item\_No | Item\_Desc | Temp | UOM | Qty\_Ord | Qty\_Rel1 | Ln\_Stat | Ln\_Code |
|---|---|---|---|---|---|---|---|---|---|
| 513354 | 1 | 30-2196 | Wrap, cohesive 4 in 18/bx | A | BX | 2 | 2 | C |   |
| 513354 | 2 | 30-1465 | Oxytet LA 200 500 ml | A | VL | 4 | 4 | C |   |
| 513354 | 3 | 30-1482 | Tulathromycin 100 mg/ml 500 ml | A | VL | 1 | 1 | C |   |
| 513354 | 4 | 30-2179 | Gauze 4x4 8-ply 4000/cs | A | CS | 2 | 2 | C |   |
| 513354 | 5 | 30-1890 | Fly tags, pyrethroid 20/bg | A | BG | 3 | 3 | C |   |
| 513354 | 6 | 30-1567 | Flunixin inj 250 ml | A | VL | 3 | 0 | C | MBO |
| 513354 | 7 | 30-1686 | Canine flea/tick chew, 10 ds | A | BX | 3 | 3 | C |   |
| 513354 | 8 | 10-1312 | Canine lepto 4-way 25x1 ds | R | TR | 2 | 2 | C |   |
| 513432 | 1 | 70-2400 | Mineral tub, 24% protein 200 lb | A | TB | 16 | 16 | C |   |
| 513432 | 2 | 10-1142 | Clostridial 8-way w/ tetanus 50 ds | R | BT | 13 | 13 | C |   |
| 513432 | 3 | 10-1040 | Bovine resp 5-way MLV 50 ds | R | VL | 1 | 1 | C |   |
| 513432 | 4 | 70-2519 | Teat dip 0.5% iod 15 gal | A | DR | 5 | 0 | C | MBO |
| 513494 | 1 | 30-1567 | Flunixin inj 250 ml | A | VL | 4 | 0 | C | MBO |
| 513494 | 2 | 30-2145 | Chlorhex scrub 4% 1 gal | A | JG | 3 | 3 | C |   |
| 513494 | 3 | 30-2349 | Vitamin B cplx 250 ml | A | VL | 8 | 8 | C |   |
| 513494 | 4 | 30-1890 | Fly tags, pyrethroid 20/bg | A | BG | 19 | 19 | C |   |
| 513494 | 5 | 10-1210 | Lepto/vibrio 5-way 50 ds | R | VL | 1 | 1 | C |   |
| 513494 | 6 | 30-2366 | Rx diet, canine GI 27 lb | A | BG | 1 | 1 | C |   |
| 513494 | 7 | 30-2196 | Wrap, cohesive 4 in 18/bx | A | BX | 5 | 5 | C |   |
| 513494 | 8 | 30-2162 | Iodine tinct 7% 1 gal | A | JG | 1 | 1 | C |   |
| 513494 | 9 | 30-2230 | Ear tags, lg blank 25/bg | A | BG | 1 | 1 | C |   |
| 513523 | 1 | 10-1057 | Bovine resp 5-way MLV 10 ds | R | VL | 4 | 4 | C |   |
| 513523 | 2 | 10-1244 | Equine EWT/WNV 1 ds | R | SY | 8 | 8 | C |   |
| 513523 | 3 | 30-2094 | OB sleeves, shldr 100/bx | A | BX | 2 | 2 | C |   |
| 513523 | 4 | 30-1567 | Flunixin inj 250 ml | A | VL | 4 | 0 | C | MBO |
| 513558 | 1 | 30-1686 | Canine flea/tick chew, 10 ds | A | BX | 3 | 3 | C |   |
| 513558 | 2 | 30-2366 | Rx diet, canine GI 27 lb | A | BG | 2 | 2 | C |   |
| 513558 | 3 | 30-1567 | Flunixin inj 250 ml | A | VL | 1 | 0 | C | MBO |
| 513567 | 1 | 30-2247 | EID tag 840 button 20/bg | A | BG | 9 | 9 | C |   |
| 513567 | 2 | 30-2196 | Wrap, cohesive 4 in 18/bx | A | BX | 6 | 6 | C |   |
| 513567 | 3 | 10-1176 | Pinkeye bacterin 50 ds | R | VL | 1 | 1 | C |   |
| 513567 | 4 | 30-1567 | Flunixin inj 250 ml | A | VL | 3 | 0 | C | MBO |
| 513567 | 5 | 30-1890 | Fly tags, pyrethroid 20/bg | A | BG | 6 | 6 | C |   |
| 513567 | 6 | 30-2094 | OB sleeves, shldr 100/bx | A | BX | 3 | 3 | C |   |
| 513621 | 1 | 10-1108 | Clostridial 7-way 50 ds | R | BT | 5 | 5 | C |   |
| 513621 | 2 | 30-1567 | Flunixin inj 250 ml | A | VL | 6 | 0 | C | MBO |
| 513682 | 1 | 30-2298 | Colostrum replacer 12 pk | A | CS | 4 | 4 | C |   |
| 513682 | 2 | 30-1873 | Pyrantel paste equine | A | EA | 22 | 22 | C | SUB |
| 513682 | 3 | 70-2519 | Teat dip 0.5% iod 15 gal | A | DR | 4 | 0 | C | MBO |
| 513694 | 1 | 30-2111 | Nitrile exam glove L 10x100 | A | CS | 6 | 6 | C |   |
| 513694 | 2 | 30-1482 | Tulathromycin 100 mg/ml 500 ml | A | VL | 1 | 1 | C |   |
| 513694 | 3 | 30-1567 | Flunixin inj 250 ml | A | VL | 12 | 0 | C | MBO |
| 513694 | 4 | 30-2026 | Syringe, repeater 50 ml | A | EA | 6 | 6 | C |   |
| 513694 | 5 | 30-1601 | Dexamethasone 2 mg/ml 100 ml | A | VL | 12 | 12 | C |   |
| 513694 | 6 | 30-1839 | Fenbendazole susp 10% 1 gal | A | JG | 7 | 7 | C |   |
| 513731 | 1 | 10-1108 | Clostridial 7-way 50 ds | R | BT | 10 | 10 | C |   |
| 513731 | 2 | 30-1822 | Ivermectin inj 1% 500 ml | A | VL | 6 | 6 | C |   |
| 513731 | 3 | 10-1193 | Scour guard bacterin 10 ds | R | VL | 1 | 1 | C |   |
| 513731 | 4 | 30-2145 | Chlorhex scrub 4% 1 gal | A | JG | 3 | 3 | C |   |
| 513731 | 5 | 10-1380 | Ovine C/D-T 50 ds | R | BT | 10 | 10 | C |   |
| 513734 | 1 | 70-2417 | Loose mineral 12% phos 50 lb | A | BG | 11 | 11 | C |   |
| 513734 | 2 | 70-2400 | Mineral tub, 24% protein 200 lb | A | TB | 15 | 15 | C |   |
| 513734 | 3 | 70-2434 | Medicated crumbles CTC 50 lb | A | BG | 25 | 0 | C |   |
| 513734 | 4 | 70-2451 | Milk replacer 22/20 50 lb | A | BG | 15 | 15 | C |   |
| 513739 | 1 | 10-1244 | Equine EWT/WNV 1 ds | R | SY | 4 | 4 | C |   |
| 513739 | 2 | 10-1057 | Bovine resp 5-way MLV 10 ds | R | VL | 1 | 1 | C |   |
| 513739 | 3 | 30-1669 | Carprofen chew 100 mg 180 ct | A | BT | 2 | 2 | C |   |
| 513739 | 4 | 30-1567 | Flunixin inj 250 ml | A | VL | 3 | 0 | C | MBO |
| 513739 | 5 | 30-2060 | Needles 18g x 1 100/bx | A | BX | 2 | 2 | C |   |

… (13,483 more rows in the original file)

## orders\_hdr\_0601\_0831.csv

[Open the file](inputs/orders_hdr_0601_0831.csv) · CSV table, 194 KB

| Order\_No | Cust\_No | Ord\_Type | Entered | Entered\_By | Cust\_PO | Req\_Date | Lane | Ord\_Stat |
|---|---|---|---|---|---|---|---|---|
| 513354 | 12583 | ST | 05/08/2026 07:53 | WEB |   |   | F1 | CL |
| 513432 | 11473 | ST | 05/10/2026 08:06 | WEB |   |   | F2 | CL |
| 513494 | 11801 | ST | 05/11/2026 11:42 | WEB |   |   | P2 | CL |
| 513523 | 10801 | ST | 05/11/2026 15:08 | KJM |   |   | P1 | CL |
| 513558 | 12184 | ST | 05/12/2026 09:04 | WEB |   |   | P1 | CL |
| 513567 | 12554 | ST | 05/12/2026 10:20 | AVH | PO2714 |   | F3 | CL |
| 513621 | 11634 | ST | 05/12/2026 15:14 | WEB | 26755 |   | P1 | CL |
| 513682 | 10752 | ST | 05/13/2026 10:58 | KJM | VERBAL |   | F2 | CL |
| 513694 | 12720 | ST | 05/13/2026 12:16 | TLS | 51406 | 05/18/2026 | F2 | CL |
| 513731 | 12520 | ST | 05/14/2026 08:10 | RDP | 0514C | 06/02/2026 | P1 | CL |
| 513734 | 12820 | ST | 05/14/2026 08:32 | KJM |   | 05/27/2026 | L3 | CL |
| 513739 | 12408 | ST | 05/14/2026 09:12 | AVH | 0514C |   | F2 | CL |
| 513799 | 11032 | ST | 05/14/2026 19:16 | WEB | 0514A |   | P1 | CL |
| 513825 | 10402 | ST | 05/15/2026 11:43 | WEB | PO5807 |   | F2 | CL |
| 513832 | 10373 | ST | 05/15/2026 13:10 | RDP |   | 05/29/2026 | F1 | CL |
| 513895 | 12430 | ST | 05/18/2026 09:34 | EDI |   |   | P1 | CL |
| 513948 | 12146 | ST | 05/18/2026 13:49 | EDI |   |   | F1 | CL |
| 513980 | 11596 | ST | 05/19/2026 07:38 | EDI |   |   | P1 | CL |
| 514041 | 12442 | ST | 05/19/2026 14:11 | WEB | PO8551 | 05/21/2026 | P2 | CL |
| 514060 | 10459 | ST | 05/19/2026 16:15 | TLS | 85450 | 05/27/2026 | F1 | CL |
| 514062 | 11228 | ST | 05/19/2026 16:44 | WEB | 53533 |   | P1 | CL |
| 514065 | 12654 | ST | 05/19/2026 17:48 | WEB | PO4467 |   | P1 | CL |
| 514081 | 12045 | ST | 05/20/2026 08:45 | EDI | 21305 |   | F1 | CL |
| 514110 | 12146 | ST | 05/20/2026 10:54 | EDI | 47417 |   | F1 | CL |
| 514119 | 10437 | ST | 05/20/2026 12:08 | TLS | PO9741 |   | P1 | CL |
| 514147 | 12851 | ST | 05/20/2026 15:12 | WEB |   |   | F2 | CL |
| 514150 | 11228 | ST | 05/20/2026 15:21 | WEB | 0520C |   | P1 | CL |
| 514151 | 11262 | ST | 05/20/2026 15:34 | EDI | PO7680 |   | F2 | CL |
| 514161 | 11463 | ST | 05/20/2026 17:19 | WEB | 0520C |   | F2 | CL |
| 514169 | 10713 | ST | 05/21/2026 06:13 | WEB |   |   | L3 | CL |
| 514177 | 11710 | ST | 05/21/2026 08:12 | WEB |   | 06/08/2026 | F2 | CL |
| 514191 | 11865 | ST | 05/21/2026 09:58 | RDP | PO3993 |   | F2 | CL |
| 514204 | 12072 | ST | 05/21/2026 11:31 | WEB | PO2194 |   | F3 | CL |
| 514208 | 11871 | ST | 05/21/2026 12:42 | RDP | PO2425 | 05/22/2026 | F1 | CL |
| 514224 | 10700 | ST | 05/21/2026 14:21 | WEB | 17108 |   | F2 | CL |
| 514227 | 12654 | ST | 05/21/2026 15:01 | EDI | 5886 |   | P1 | CL |
| 514234 | 10973 | ST | 05/21/2026 15:26 | EDI |   |   | L3 | CL |
| 514247 | 10752 | ST | 05/21/2026 20:01 | WEB | 0521C |   | F2 | CL |
| 514274 | 12708 | ST | 05/22/2026 11:02 | EDI | 10616 |   | F1 | CL |
| 514281 | 11145 | ST | 05/22/2026 12:16 | KJM |   |   | F1 | CL |
| 514282 | 12654 | ST | 05/22/2026 12:48 | EDI |   | 06/04/2026 | P1 | CL |
| 514288 | 10713 | ST | 05/22/2026 13:31 | EDI | 0522B | 06/01/2026 | P1 | CL |
| 514296 | 10757 | ST | 05/22/2026 14:15 | WEB | 38282 | 06/04/2026 | P2 | CL |
| 514299 | 10735 | ST | 05/22/2026 14:36 | RDP | PO8971 | 06/09/2026 | F1 | CL |
| 514310 | 11262 | ST | 05/22/2026 15:28 | EDI | 0522C |   | F2 | CL |
| 514313 | 10842 | ST | 05/22/2026 16:16 | WEB |   |   | F3 | CL |
| 514324 | 12292 | ST | 05/23/2026 11:48 | WEB | PO4024 |   | F3 | CL |
| 514330 | 11356 | ST | 05/23/2026 20:41 | WEB |   | 06/02/2026 | F1 | CL |
| 514352 | 12820 | ST | 05/26/2026 07:05 | RDP |   |   | P1 | CL |
| 514364 | 11145 | ST | 05/26/2026 09:44 | TLS | 33452 | 06/01/2026 | F1 | CL |
| 514367 | 12654 | ST | 05/26/2026 09:50 | EDI |   |   | L3 | CL |
| 514369 | 11897 | ST | 05/26/2026 10:24 | AVH | 0526B |   | F1 | CL |
| 514397 | 11044 | ST | 05/26/2026 11:47 | TLS | 0526B |   | F2 | CL |
| 514407 | 11542 | ST | 05/26/2026 13:47 | AVH |   |   | F2 | CL |
| 514409 | 11145 | ST | 05/26/2026 13:56 | WEB |   | 06/04/2026 | F1 | CL |
| 514418 | 10505 | ST | 05/26/2026 14:35 | WEB | 88120 | 05/28/2026 | P1 | CL |
| 514433 | 12606 | ST | 05/26/2026 16:40 | EDI |   |   | F3 | CL |
| 514449 | 11015 | ST | 05/27/2026 07:14 | EDI |   |   | F1 | CL |
| 514452 | 12842 | ST | 05/27/2026 07:24 | EDI |   | 05/29/2026 | L3 | CL |

… (3,919 more rows in the original file)

## shipments\_0601\_0831.csv

[Open the file](inputs/shipments_0601_0831.csv) · CSV table, 298 KB

| Ship\_No | Order\_No | Seq | Carrier | Run\_No | Ship\_Date | Deliv\_Date | Ctns | Wt\_Lb | Temp | Logger\_SN | Frt\_Cost | Frt\_Chgd\_Cust |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 880414 | 513354 | 1 | LAHS | F1-260511 | 05/11/2026 | 05/11/2026 | 2 | 47.2 | R | TL42570 |   | 0.00 |
| 880416 | 513494 | 1 | PVPX |   | 05/11/2026 | 05/13/2026 | 4 | 100.9 | R | TL48719 | 94.12 | 0.00 |
| 880417 | 513432 | 1 | LAHS | F2-260512 | 05/12/2026 | 05/12/2026 | 133 | 3453.0 | R | TL49029 |   | 0.00 |
| 880419 | 513523 | 1 | PVPX |   | 05/12/2026 | 05/13/2026 | 1 | 11.7 | R | TL44392 | 18.14 | 0.00 |
| 880420 | 513558 | 1 | PVPX |   | 05/13/2026 | 05/14/2026 | 2 | 60.0 | A |   | 35.32 | 0.00 |
| 880421 | 513567 | 1 | LAHS | F3-260513 | 05/13/2026 | 05/13/2026 | 1 | 28.2 | R | TL42692 |   | 0.00 |
| 880423 | 513621 | 1 | PVPX |   | 05/13/2026 | 05/14/2026 | 1 | 9.2 | R | TL48002 | 17.12 | 14.95 |
| 880424 | 513682 | 1 | LAHS | F2-260514 | 05/14/2026 | 05/14/2026 | 3 | 71.4 | A |   |   | 0.00 |
| 880425 | 513739 | 1 | LAHS | F2-260515 | 05/15/2026 | 05/15/2026 | 1 | 4.8 | R | TL42805 |   | 0.00 |
| 880427 | 513694 | 1 | LAHS | F2-260518 | 05/18/2026 | 05/18/2026 | 6 | 160.3 | A |   |   | 0.00 |
| 880428 | 513799 | 1 | PVPX |   | 05/18/2026 | 05/19/2026 | 1 | 15.0 | R | TL44304 | 20.17 | 14.95 |
| 880429 | 513825 | 1 | LAHS | F2-260518 | 05/18/2026 | 05/18/2026 | 1 | 2.2 | R | TL46806 |   | 14.95 |
| 880431 | 513895 | 1 | PVPX |   | 05/18/2026 | 05/19/2026 | 1 | 7.6 | A |   | 12.51 | 0.00 |
| 880433 | 513980 | 1 | PVPX |   | 05/19/2026 | 05/20/2026 | 2 | 51.2 | R | TL48032 | 37.07 | 0.00 |
| 880434 | 514062 | 1 | PVPX |   | 05/20/2026 | 05/21/2026 | 2 | 41.0 | R | TL41046 | 36.44 | 0.00 |
| 880435 | 514065 | 1 | PVPX |   | 05/20/2026 | 05/21/2026 | 2 | 57.2 | A |   | 37.75 | 14.95 |
| 880436 | 514119 | 1 | PVPX |   | 05/20/2026 | 05/21/2026 | 1 | 19.1 | R | TL45263 | 22.43 | 0.00 |
| 880437 | 513734 | 1 | MGFL |   | 05/21/2026 | 05/27/2026 | 5 | 4606.9 | A |   | 517.25 | 0.00 |
| 880438 | 514081 | 1 | LAHS | F1-260521 | 05/21/2026 | 05/21/2026 | 118 | 3078.5 | R | TL44584 |   | 0.00 |
| 880439 | 514110 | 1 | LAHS | F1-260521 | 05/21/2026 | 05/21/2026 | 211 | 5489.8 | R | TL44947 |   | 0.00 |
| 880440 | 514150 | 1 | PVPX |   | 05/21/2026 | 05/22/2026 | 1 | 10.0 | R | TL44639 | 18.13 | 0.00 |
| 880441 | 514147 | 1 | LAHS | F2-260522 | 05/22/2026 | 05/22/2026 | 1 | 28.5 | A |   |   | 0.00 |
| 880443 | 514151 | 1 | LAHS | F2-260522 | 05/22/2026 | 05/22/2026 | 1 | 20.0 | R | TL48567 |   | 0.00 |
| 880444 | 514161 | 1 | LAHS | F2-260522 | 05/22/2026 | 05/22/2026 | 1 | 18.5 | R | TL43684 |   | 0.00 |
| 880445 | 514169 | 1 | MGFL |   | 05/22/2026 | 05/28/2026 | 5 | 4485.0 | A |   | 446.20 | 0.00 |
| 880447 | 514191 | 1 | LAHS | F2-260522 | 05/22/2026 | 05/22/2026 | 54 | 1404.2 | R | TL48403 |   | 0.00 |
| 880448 | 514204 | 1 | LAHS | F3-260522 | 05/22/2026 | 05/22/2026 | 26 | 668.0 | R | TL44496 |   | 0.00 |
| 880449 | 514224 | 1 | LAHS | F2-260522 | 05/22/2026 | 05/22/2026 | 1 | 30.0 | R | TL44266 |   | 0.00 |
| 880450 | 514234 | 1 | MGFL |   | 05/22/2026 | 05/28/2026 | 1 | 1285.9 | A |   | 212.21 | 0.00 |
| 880452 | 514208 | 1 | LAHS | F1-260526 | 05/26/2026 | 05/26/2026 | 3 | 84.4 | A |   |   | 0.00 |
| 880453 | 514227 | 1 | PVPX |   | 05/26/2026 | 05/27/2026 | 5 | 135.4 | R | TL43644 | 88.44 | 0.00 |
| 880454 | 514247 | 1 | LAHS | F2-260526 | 05/26/2026 | 05/26/2026 | 7 | 187.9 | R | TL46753 |   | 0.00 |
| 880455 | 514274 | 1 | LAHS | F1-260526 | 05/26/2026 | 05/26/2026 | 64 | 1665.2 | A |   |   | 0.00 |
| 880456 | 514281 | 1 | LAHS | F1-260526 | 05/26/2026 | 05/26/2026 | 3 | 82.5 | R | TL44733 |   | 0.00 |
| 880457 | 514352 | 1 | PVPX |   | 05/26/2026 | 05/27/2026 | 1 | 7.1 | A |   | 11.63 | 14.95 |
| 880459 | 514367 | 1 | MGFL |   | 05/26/2026 | 05/29/2026 | 3 | 2564.3 | A |   | 293.02 | 0.00 |
| 880460 | 514060 | 1 | LAHS | F1-260527 | 05/27/2026 | 05/27/2026 | 1 | 11.8 | R | TL47220 |   | 0.00 |
| 880462 | 514310 | 1 | LAHS | F2-260527 | 05/27/2026 | 05/27/2026 | 2 | 45.7 | R | TL41335 |   | 0.00 |
| 880463 | 514313 | 1 | LAHS | F3-260527 | 05/27/2026 | 05/27/2026 | 1 | 4.0 | R | TL44496 |   | 14.95 |
| 880464 | 514324 | 1 | LAHS | F3-260527 | 05/27/2026 | 05/27/2026 | 3 | 65.6 | R | TL41137 |   | 0.00 |
| 880465 | 514369 | 1 | LAHS | F1-260527 | 05/27/2026 | 05/27/2026 | 138 | 3582.6 | R | TL43125 |   | 0.00 |
| 880466 | 514397 | 1 | LAHS | F2-260527 | 05/27/2026 | 05/27/2026 | 102 | 2644.3 | R | TL47940 |   | 0.00 |
| 880467 | 514407 | 1 | LAHS | F2-260527 | 05/27/2026 | 05/27/2026 | 1 | 9.9 | A |   |   | 14.95 |
| 880468 | 514418 | 1 | PVPX |   | 05/27/2026 | 05/28/2026 | 2 | 52.2 | R | TL45985 | 39.98 | 0.00 |
| 880469 | 514452 | 1 | MGFL |   | 05/27/2026 | 06/01/2026 | 2 | 1644.2 | A |   | 227.45 | 0.00 |
| 880471 | 514433 | 1 | LAHS | F3-260528 | 05/28/2026 | 05/28/2026 | 4 | 104.9 | R | TL44715 |   | 0.00 |
| 880472 | 514449 | 1 | LAHS | F1-260528 | 05/28/2026 | 05/28/2026 | 3 | 74.6 | R | TL48831 |   | 0.00 |
| 880474 | 514469 | 1 | LAHS | F1-260528 | 05/28/2026 | 05/28/2026 | 5 | 141.1 | A |   |   | 0.00 |
| 880476 | 514473 | 1 | LAHS | F3-260528 | 05/28/2026 | 05/28/2026 | 18 | 471.6 | A |   |   | 0.00 |
| 880477 | 514489 | 1 | LAHS | F2-260528 | 05/28/2026 | 05/28/2026 | 68 | 1770.3 | R | TL44496 |   | 0.00 |
| 880478 | 514519 | 1 | LAHS | F1-260528 | 05/28/2026 | 05/28/2026 | 44 | 1137.9 | R | TL42230 |   | 0.00 |
| 880480 | 514527 | 1 | PVPX |   | 05/28/2026 | 06/01/2026 | 1 | 22.9 | A |   | 21.51 | 0.00 |
| 880481 | 514546 | 1 | PVPX |   | 05/28/2026 | 06/01/2026 | 2 | 61.0 | A |   | 46.69 | 14.95 |
| 880482 | 514583 | 1 | PVPX |   | 05/28/2026 | 06/01/2026 | 1 | 2.7 | A |   | 13.36 | 0.00 |
| 880484 | 514288 | 1 | PVPX |   | 05/29/2026 | 06/01/2026 | 1 | 37.2 | A |   | 23.60 | 14.95 |
| 880485 | 514600 | 1 | MGFL |   | 05/29/2026 | 06/03/2026 | 6 | 5605.4 | A |   | 533.78 | 266.89 |
| 880487 | 514602 | 1 | LAHS | F2-260529 | 05/29/2026 | 05/29/2026 | 1 | 7.7 | A |   |   | 14.95 |
| 880488 | 514607 | 1 | MGFL |   | 05/29/2026 | 06/03/2026 | 4 | 3786.5 | A |   | 422.63 | 211.31 |
| 880489 | 514621 | 1 | PVPX |   | 05/29/2026 | 06/02/2026 | 1 | 5.5 | A |   | 14.26 | 14.95 |

… (4,157 more rows in the original file)
