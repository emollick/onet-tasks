# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CiboloRidge\_measure\_setup\_completed.xlsx

[Open the file](output/CiboloRidge_measure_setup_completed.xlsx) · Excel workbook, 222 KB

**Sheet: Read me**

| Measure setup workbook |   |
|---|---|
| Client | Cibolo Ridge Animal Health Supply, San Antonio DC |
| Prepared by | Olmos Data Partners |
| Template version | 3.1, issued 12/09/2026 |
| Register | One row per measure. Theresa signs this page, so write it in words, not field names, except in the Source column. |
| Targets | One row per measure and cut. 13-week baseline, then the June 30, 2027 target and the trip points. Theresa signs this page too. |
| Baseline weekly | One row per measure, cut and week. This is the load file. Keep the row order and column order as they are. |
| Extract fields | What the fields in the extracts mean. For reference, nothing to fill in. |
| Weeks | Monday to Sunday, labeled by the Monday. 13 weeks, 08/31/2026 through 11/29/2026. |
| Percentages | Enter as fractions (0.965). The cells are already formatted. |
| 13-week figures | Total numerator over total denominator. Not the average of the weekly percentages. |
| Best 4 weeks | Best four weeks in a row, also total over total. |
| Extra tabs | Add your own after Extract fields. I only load the named ones. |

**Sheet: Register**

| Measure register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cibolo Ridge Animal Health Supply, San Antonio DC |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Measure | What it tells us | Numerator | Denominator | Left out | Source extract and fields | Week it lands in | Cuts | Unit | Better is | Owner | First move when red |
| M01 | On-time shipping | Did each order leave the building by the day our cutoff rules called for? It shows whether the floor kept up, apart from what the truck or UPS did afterward. | Those orders that shipped on or before the day they were due out. Shipping early counts as on time.<br>Due out means: released by 3:00 p.m. on a business day, that same day. Released later, or on a weekend or closed day, the next business day. UPS orders with a refrigerated item wait for the first … | Original orders shipped that week by our trucks or by UPS. | Will-call. Manufacturer drop shipments. Backorder releases (the -1 orders).<br>Time on credit or license hold does not count against us, because the clock starts when the order is released, not when it is entered. | orders\_shipped: order\_type = STD; ship\_via = ROUTE, UPS GND, UPS NDA; released\_at, cold\_item, shipped\_at (date only). Closed days from standards book, section 2. | The week the order shipped. | ALL | % | Higher | Terry Lynch | Terry lists the late orders by the day they were due and checks whether orders due the next day went out ahead of them. He resets pick order and staffing for the days that slipped. |
| M02 | On-time delivery | Did the customer get the order by the date we promised? Trucks and UPS are shown together and separately. | Those orders with a delivery scan dated on or before the promised date. We compare the day, not the hour. No delivery scan counts as a miss. | Original orders shipped that week by our trucks or by UPS. Trucks and UPS each have their own line. | Will-call. Manufacturer drop shipments. Backorder releases.<br>Orders with no delivery scan stay in and count as misses. | orders\_shipped: order\_type = STD; ship\_via = ROUTE (trucks), UPS GND and UPS NDA (parcel); promised\_date, delivered\_at (date only, blank = miss). | The week the order shipped, even if delivery was promised for the following week. | ALL, ROUTE, PARCEL | % | Higher | Yolanda Reyes | Yolanda sorts the misses into shipped late, late on the road, and no scan, then by route or UPS service. Shipped-late orders go to Terry. She calls the drivers or the UPS rep on the rest that day. |
| M03 | Line fill rate | How much of what the customer wanted did we ship in full the first time? | Those lines that shipped in full on the first shipment. A line shipped part full does not count. | Lines on original orders that the customer still wanted when the order was released to the floor. Includes truck, UPS and will-call orders. | Lines the customer cancelled before release. Manufacturer drop shipments. Backorder releases.<br>Items on manufacturer allocation stay in and count as short. | orders\_shipped: order\_type = STD; ship\_via not DROP; lines\_shipped\_first over (lines\_ordered minus lines\_cancelled). | The week the order shipped. | ALL | % | Higher | Marvin Morris | Marvin lists the short lines by item, largest first, with the cause and the next receipt date. Customer Service gets the list of what will stay short so they can call ahead. |
| M04 | Order accuracy | How many orders left our floor with no warehouse mistake that a customer reported? | Those orders with no warehouse claim. Warehouse claims are wrong item, wrong quantity, pack damage, wrong label and short date. Two claims on one order still make one bad order. | Every order that left our floor that week: truck, UPS, will-call and backorder releases. A backorder release counts as its own order. | Manufacturer drop shipments.<br>Claims for carrier damage, price, customer error and manufacturer defects do not make an order bad. | orders\_shipped: ship\_via not DROP, both order types. order\_claims\_log: Claim code = WRONG ITEM, WRONG QTY, PACK DAMAGE, WRONG LABEL, SHORT DATE; Order no matched to order\_no, including any -1. | The week the order shipped, not the week the claim came in. Customers have 10 calendar days after delivery to report, so a week can still drop until that window closes. | ALL | % | Higher | Terry Lynch | Terry pulls every warehouse claim for the week, groups them by code, and traces each back to the pick or the pack station. He takes the most common error to the crew at the next shift start. |
| M05 | Perfect order | How many orders went right all the way through: on time, complete and with no warehouse mistake? | Those orders that passed all three tests: delivered by the promised date, every wanted line shipped in full on the first shipment, and no warehouse claim. | The same orders as on-time delivery: original orders shipped that week by our trucks or by UPS. | Will-call. Manufacturer drop shipments. Backorder releases. | orders\_shipped: same rows as M02; delivered\_at, promised\_date; lines\_shipped\_first = lines\_ordered minus lines\_cancelled. order\_claims\_log: same five codes as M04. | The week the order shipped. Customers have 10 calendar days after delivery to report, so a week can still drop until that window closes. | ALL | % | Higher | Vincent Coleman | Vincent splits the misses into short, late and claim. The largest group goes to the owner of that measure, who brings the fix. This measure does not get a fix of its own. |
| M06 | Dock-to-stock within standard | How often is product put away inside our standard once a supplier's truck is at the door? Ambient, cooler and vault are each shown, plus the total. | Those receipts whose last line was scanned to its storage location within standard:<br>Ambient, by the end of the next business day after arrival.<br>Cooler, within 2 hours of arrival.<br>Vault, the same day as arrival. | Purchase order receipts that arrived that week. One receiver in one storage class is one receipt. | Customer returns. | receipts: receipt\_type = PO; storage\_class; arrived\_at to putaway\_done\_at. checked\_in\_at is not used. Closed days from standards book, section 2. | The week the truck arrived, even if putaway finished the next week. | ALL, AMB, COOL, VAULT | % | Higher | Paul Wheeler | Paul lists the late receipts by storage class and how long each sat after check-in. Vault first, then cooler. He checks that the product is sound and assigns who puts away the next day's arrivals. |
| M07 | Inventory record accuracy | When we count a location, does the system have the right quantity? | Those locations where the verified count is within tolerance of the system quantity: class A 0.5%, class B 1%, class C 3%, vault exact. The verified count is the recount where there is one, otherwise the first count. | Locations counted that week, all classes. | Nothing. A first count that a recount proved wrong is a miscount, not an inventory error, so it is judged on the recount. | cycle\_counts: Class, System qty, Recount (or First count if Recount is blank). Tolerances from standards book, section 7. | The week of the count date. | ALL | % | Higher | Amy Burke | Amy lists the locations out of tolerance by class and aisle, then traces each item's last receipts, picks and moves. She recounts the neighboring locations that week. |
| M08 | Lines per outbound labor hour | How many order lines do we ship for each hour worked in picking, packing and loading? | All lines shipped in full off our floor that week, including will-call and backorder releases. | Hours worked that week in order picking, pack and ship, and route loading. Regular, overtime and agency hours all count. | Lines on manufacturer drop shipments. Lines shipped part full, which the extract does not count.<br>Hours in receiving, putaway, inventory control, supervision and driving. Paid time off and holiday pay. | orders\_shipped: ship\_via not DROP, both order types; lines\_shipped\_first. dc\_labor\_hours: Dept 430, 440, 445; Regular + Overtime + Agency hrs worked. | Lines in the week the order shipped. Hours in the payroll week, which is the same Monday to Sunday. | ALL | lines/hr | Higher | Terry Lynch | Terry sets lines against hours day by day and finds where hours held while lines fell. He adjusts agency and overtime for the coming week, after checking that on-time shipping and order accuracy are not red too. |
|   | Approved: Theresa Jacobs, VP Operations |   | Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   | Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |

**Sheet: Targets**

| Baseline and targets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline 08/31/2026 through 11/29/2026. Target date June 30, 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Measure | Cut | 13-week numerator | 13-week denominator | 13-week baseline | Best 4 weeks in a row | Best 4 weeks: first Monday | Worst week | Worst week: Monday | Published service level | Target 06/30/2027 | Green from | Red below | Basis for target and how we get there |
| M01 | On-time shipping | ALL | 11535 | 11900 | 0.9693 | 0.9771 | 2026-10-19 | 0.9456 | 2026-11-23 | 0.98 | 0.98 | 0.98 | 0.96 | Set at the published level. Not yet held: best four weeks were 97.7%. The target allows about 18 late orders a week, down from 28.<br>How: 312 of the 365 late orders missed by one business day, and on 60 of the 63 days that left an order behind, orders not due until a later day still went out. At … |
| M02 | On-time delivery | ALL | 11205 | 11900 | 0.9416 | 0.951 | 2026-09-14 | 0.887 | 2026-10-12 | 0.96 | 0.96 | 0.96 | 0.935 | Set at the published level. Not yet held: best four weeks were 95.1%. Misses are now 5.8% of orders and have to come down to 4.0%.<br>How: shipped late, 3.1 to 2.0 (on-time shipping at target). Late on the road, 2.3 to 1.9 (no repeat of the October breakdown). No scan, 0.5 to 0.1 (daily no-scan … |
| M02 | On-time delivery | ROUTE | 7485 | 7920 | 0.9451 | 0.9546 | 2026-10-19 | 0.8756 | 2026-10-12 | 0.96 | 0.96 | 0.96 | 0.935 | Set at the published level, which covers truck and parcel alike. Not yet held: best four weeks were 95.5%.<br>How: of 435 misses, 234 shipped late, 153 were late on the road and 48 had no scan. Routes 4 and 7 from Oct 9 to 15 account for 45 of the 153. On-time shipping at target plus a backup truck … |
| M02 | On-time delivery | PARCEL | 3720 | 3980 | 0.9347 | 0.9495 | 2026-09-14 | 0.899 | 2026-08-31 | 0.96 | 0.96 | 0.96 | 0.915 | Set at the published level, which covers truck and parcel alike. Not yet held: best four weeks were 94.9%. This is the hardest of the three.<br>How: of 260 misses, 131 shipped late, 121 were late with UPS and 8 had no scan. Beyond on-time shipping at target, UPS lates must fall from 9 a week to 5 … |
| M03 | Line fill rate | ALL | 70820 | 75283 | 0.9407 | 0.9505 | 2026-08-31 | 0.9166 | 2026-11-09 | 0.95 | 0.95 | 0.95 | 0.93 | Set at the published level. Held for four weeks, Aug 31 to Sep 27. Since Oct 26 every week has been below 94%, two of them before the allocation. Getting back to it takes about 54 fewer short lines a week.<br>How: Marvin works a weekly short-line list by item and resets order points on the repeat … |
| M04 | Order accuracy | ALL | 13698 | 13816 | 0.9915 | 0.9943 | 2026-09-21 | 0.9874 | 2026-11-23 | 0.995 | 0.995 | 0.995 | 0.988 | Set at the published level. Not yet held: best four weeks were 99.43%. The target allows about 5 bad orders a week, down from 9.<br>How: 80 of the 118 bad orders were wrong item or wrong quantity. A scan or second check of item and quantity at the pack station has to cut those in half. A packing … |
| M05 | Perfect order | ALL | 9582 | 11900 | 0.8052 | 0.8295 | 2026-09-07 | 0.7526 | 2026-11-16 | None | 0.84 | 0.84 | 0.785 | Set from the three measures that feed it. At target they give 96.0% on time x 88.4% complete x 99.5% no claim = 84.4%. The 88.4% is what 95.0% line fill means for whole orders; it was 86.4% in the baseline. Best four weeks were 82.9%.<br>How: no separate plan. Of 2,318 misses, 1,623 had a short … |
| M06 | Dock-to-stock within standard | ALL | 1250 | 1363 | 0.9171 | 0.9442 | 2026-10-05 | 0.8427 | 2026-09-07 | None | 0.96 | 0.96 | 0.88 | No published level for the total. The three class targets at our mix of receipts (71% ambient, 22% cooler, 7% vault) come to 96.0%. Not yet held: best four weeks were 94.4%.<br>How: comes from the three lines below.<br>Red in 3 of 13 baseline weeks: Sep 7, Nov 9, Nov 23. |
| M06 | Dock-to-stock within standard | AMB | 879 | 970 | 0.9062 | 0.9414 | 2026-10-05 | 0.7941 | 2026-09-07 | 0.95 | 0.95 | 0.95 | 0.86 | Set at the published level. Not yet held: best four weeks were 94.1%. The target allows about 4 late receipts a week, down from 7.<br>How: late receipts were checked in as fast as the others and then waited. 66 of 91 missed by one business day. Paul runs a list each noon of yesterday's receipts … |
| M06 | Dock-to-stock within standard | COOL | 278 | 298 | 0.9329 | 0.9792 | 2026-09-07 | 0.75 | 2026-11-02 | 0.98 | 0.98 | 0.98 | 0.9 | Set at the published level. Not yet held: best four weeks were 97.9%. The target allows about 6 late receipts in 13 weeks, down from 20.<br>How: the wait is after check-in, 3.0 hours on late receipts against 0.8 on the rest. Paul names one person per shift who stops other work for cooler arrivals. … |
| M06 | Dock-to-stock within standard | VAULT | 93 | 95 | 0.9789 | 1 | 2026-09-28 | 0.875 | 2026-09-14 | 1 | 1 | 1 | 1 | Set at the published level. These are controlled substances, so we allow no misses. Held since Sep 28. Any miss is red, so there is no yellow.<br>How: both misses arrived around midday on a Friday (Sep 18 and 25) and were not scanned in until Monday. Paul signs off that the vault dock is clear … |
| M07 | Inventory record accuracy | ALL | 2631 | 2712 | 0.9701 | 0.9781 | 2026-11-02 | 0.9481 | 2026-08-31 | 0.97 | 0.975 | 0.975 | 0.955 | Above the published 97.0%, which the baseline already meets. Held: 97.6% and 97.8% in the last two four-week runs, so it is fair to ask.<br>How: keep the current count program. Amy traces every class B and C miss to its cause; they were 57 of the 81. With about 210 counts a week, chance alone moves … |
| M08 | Lines per outbound labor hour | ALL | 74346 | 5287.5 | 14.0607 | 14.483 | 2026-09-14 | 12.7573 | 2026-11-23 | None | 14.4 | 14.4 | 13.6 | No published level. Held: 14.5 for the four weeks from Sep 14. Same lines in about 10 fewer hours a week.<br>How: match agency and overtime to the day's released lines, mostly in full weeks. Not to be met by shorting the floor: if on-time shipping or order accuracy is red, fix that first.<br>Red in … |
| Green is the June 30 target or better. Red means the owner brings the cause and the fix to the Tuesday meeting. Anything between is yellow. Compare the unrounded number. Red lines sit where an ordinary week seldom reaches but the known bad weeks do. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Until June most measures will show yellow, because few weeks in the baseline reached target. Vincent will review the red lines at the end of March 2027, after 12 live weeks, and bring any change to Theresa. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Approved: Theresa Jacobs, VP Operations |   | Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   | Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |

**Sheet: Baseline weekly**

| measure\_id | cut | week\_start | numerator | denominator | value | note |
|---|---|---|---|---|---|---|
| M01 | ALL | 2026-08-31 | 908 | 945 | 0.9608 |   |
| M01 | ALL | 2026-09-07 | 731 | 758 | 0.9644 | Short week: closed Labor Day, Sep 7. 4 shipping days. |
| M01 | ALL | 2026-09-14 | 929 | 959 | 0.9687 |   |
| M01 | ALL | 2026-09-21 | 945 | 968 | 0.9762 |   |
| M01 | ALL | 2026-09-28 | 918 | 945 | 0.9714 |   |
| M01 | ALL | 2026-10-05 | 947 | 968 | 0.9783 |   |
| M01 | ALL | 2026-10-12 | 916 | 965 | 0.9492 | Trucks 4 and 7 both in the shop. Only 9 of 49 late orders were on routes 4 and 7; 18 were UPS. |
| M01 | ALL | 2026-10-19 | 936 | 964 | 0.971 |   |
| M01 | ALL | 2026-10-26 | 907 | 923 | 0.9827 |   |
| M01 | ALL | 2026-11-02 | 960 | 972 | 0.9877 |   |
| M01 | ALL | 2026-11-09 | 955 | 987 | 0.9676 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M01 | ALL | 2026-11-16 | 927 | 958 | 0.9676 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M01 | ALL | 2026-11-23 | 556 | 588 | 0.9456 | Short week: closed Nov 26 and 27 for Thanksgiving. 3 shipping days. Lowest week. |
| M02 | ALL | 2026-08-31 | 887 | 945 | 0.9386 |   |
| M02 | ALL | 2026-09-07 | 706 | 758 | 0.9314 | Short week: closed Labor Day, Sep 7. 4 shipping days. 27 of 52 misses shipped late. |
| M02 | ALL | 2026-09-14 | 912 | 959 | 0.951 |   |
| M02 | ALL | 2026-09-21 | 920 | 968 | 0.9504 |   |
| M02 | ALL | 2026-09-28 | 903 | 945 | 0.9556 |   |
| M02 | ALL | 2026-10-05 | 917 | 968 | 0.9473 | Truck breakdown starts here: 9 orders that left on routes 4 and 7 on Fri Oct 9 arrived late. |
| M02 | ALL | 2026-10-12 | 856 | 965 | 0.887 | Trucks 4 and 7 both in the shop. Routes 4 and 7: 68 of 114 on time. Other routes: 93.4%. |
| M02 | ALL | 2026-10-19 | 913 | 964 | 0.9471 |   |
| M02 | ALL | 2026-10-26 | 878 | 923 | 0.9512 |   |
| M02 | ALL | 2026-11-02 | 926 | 972 | 0.9527 |   |
| M02 | ALL | 2026-11-09 | 931 | 987 | 0.9433 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M02 | ALL | 2026-11-16 | 906 | 958 | 0.9457 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M02 | ALL | 2026-11-23 | 550 | 588 | 0.9354 | Short week: closed Nov 26 and 27 for Thanksgiving. 3 shipping days. 32 of 38 misses shipped late. |
| M02 | ROUTE | 2026-08-31 | 620 | 648 | 0.9568 |   |
| M02 | ROUTE | 2026-09-07 | 455 | 483 | 0.942 | Short week: closed Labor Day, Sep 7. 4 shipping days. 16 of 28 misses shipped late. |
| M02 | ROUTE | 2026-09-14 | 596 | 625 | 0.9536 |   |
| M02 | ROUTE | 2026-09-21 | 589 | 617 | 0.9546 |   |
| M02 | ROUTE | 2026-09-28 | 608 | 631 | 0.9635 |   |
| M02 | ROUTE | 2026-10-05 | 600 | 641 | 0.936 | Truck breakdown starts here: 9 orders that left on routes 4 and 7 on Fri Oct 9 arrived late. |
| M02 | ROUTE | 2026-10-12 | 577 | 659 | 0.8756 | Trucks 4 and 7 both in the shop. Routes 4 and 7: 68 of 114 on time. Other routes: 93.4%. |
| M02 | ROUTE | 2026-10-19 | 622 | 650 | 0.9569 |   |
| M02 | ROUTE | 2026-10-26 | 583 | 615 | 0.948 |   |
| M02 | ROUTE | 2026-11-02 | 641 | 667 | 0.961 |   |
| M02 | ROUTE | 2026-11-09 | 616 | 647 | 0.9521 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M02 | ROUTE | 2026-11-16 | 615 | 648 | 0.9491 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M02 | ROUTE | 2026-11-23 | 363 | 389 | 0.9332 | Short week: closed Nov 26 and 27 for Thanksgiving. 3 shipping days. 22 of 26 misses shipped late. |
| M02 | PARCEL | 2026-08-31 | 267 | 297 | 0.899 | Lowest UPS week. 20 of 30 misses shipped late. |
| M02 | PARCEL | 2026-09-07 | 251 | 275 | 0.9127 | Short week: closed Labor Day, Sep 7. 4 shipping days. 13 of 24 misses were late with UPS. |
| M02 | PARCEL | 2026-09-14 | 316 | 334 | 0.9461 |   |
| M02 | PARCEL | 2026-09-21 | 331 | 351 | 0.943 |   |
| M02 | PARCEL | 2026-09-28 | 295 | 314 | 0.9395 |   |
| M02 | PARCEL | 2026-10-05 | 317 | 327 | 0.9694 |   |
| M02 | PARCEL | 2026-10-12 | 279 | 306 | 0.9118 | Truck breakdown does not touch UPS orders. 18 of 27 misses here shipped late. |
| M02 | PARCEL | 2026-10-19 | 291 | 314 | 0.9268 |   |
| M02 | PARCEL | 2026-10-26 | 295 | 308 | 0.9578 |   |
| M02 | PARCEL | 2026-11-02 | 285 | 305 | 0.9344 |   |
| M02 | PARCEL | 2026-11-09 | 315 | 340 | 0.9265 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M02 | PARCEL | 2026-11-16 | 291 | 310 | 0.9387 | Two vaccine makers had us on allocation. No clear effect on this measure. |
| M02 | PARCEL | 2026-11-23 | 187 | 199 | 0.9397 | Short week: closed Nov 26 and 27 for Thanksgiving. 3 shipping days. |
| M03 | ALL | 2026-08-31 | 5464 | 5769 | 0.9471 |   |
| M03 | ALL | 2026-09-07 | 4618 | 4835 | 0.9551 | Short week: closed Labor Day, Sep 7. 4 shipping days. |
| M03 | ALL | 2026-09-14 | 6069 | 6397 | 0.9487 |   |
| M03 | ALL | 2026-09-21 | 5916 | 6216 | 0.9517 |   |
| M03 | ALL | 2026-09-28 | 5497 | 5840 | 0.9413 |   |
| M03 | ALL | 2026-10-05 | 5715 | 6064 | 0.9424 |   |
| M03 | ALL | 2026-10-12 | 5576 | 5884 | 0.9477 | Trucks 4 and 7 both in the shop. No clear effect on this measure. |

… (110 more rows in the original file)

**Sheet: Extract fields**

| Extract | Field | Meaning |
|---|---|---|
| orders\_shipped\_0831-1129.csv | (whole file) | Every order with a ship date 08/31/2026 through 11/29/2026. One row per order. Pulled from the WMS 12/08/2026. Times are Central. |
|   | order\_no | Sales order. A -1 on the end is the backorder release of that order. |
|   | order\_type | STD = original order. BO = backorder release. |
|   | entered\_at / released\_at | Order keyed or received / order dropped to the warehouse floor. Orders on credit or license hold release when the hold clears. |
|   | ship\_via | ROUTE = our trucks. UPS GND, UPS NDA = parcel. WILL CALL = customer pickup at the counter. DROP = manufacturer ships direct. |
|   | route | Truck route, where the order goes by truck. |
|   | cold\_item | Y = at least one refrigerated item on the order. |
|   | lines\_ordered | Lines on the order as entered. On a BO row, the lines released. |
|   | lines\_cancelled | Lines the customer cancelled before release. Still included in lines\_ordered. |
|   | lines\_shipped\_first | Lines shipped in full on this shipment. A line shipped part full is not counted here. |
|   | shipped\_at | Parcel manifest close or truck load close. Will-call: time picked up. Drop: date the manufacturer reports. |
|   | promised\_date | Delivery date confirmed to the customer when the order released. |
|   | delivered\_at | Driver or UPS delivery scan. Blank = no scan on file. |
| order\_claims\_log.xlsx | Claim code | As keyed by Customer Service. Codes are in section 5 of the standards book. Log is by date reported, 08/31 through 12/07, so the first few claims are on orders shipped before 08/31. |
| receipts\_0831-1129.csv | (whole file) | One row per receiver and storage class, by arrival date. |
|   | receipt\_type | PO = purchase order receipt. RMA = customer return. |
|   | storage\_class | AMB = ambient. COOL = cooler, 36 to 46 F. VAULT = controlled substances. |
|   | arrived\_at / checked\_in\_at / putaway\_done\_at | Truck at the door / receiver closed / last line scanned to its location. |
| cycle\_counts\_0831-1129.xlsx | First count / Recount | Recount is filled only where the first count did not match the system. The recount is the verified count. |
|   | Class | A, B, C by usage. V = vault item. |
| dc\_labor\_hours\_by\_week.xlsx | Hours columns | Regular, overtime and agency are hours worked. PTO / holiday is hours paid, not worked. |

**Sheet: Count steps**

| Count steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the rows in each extract to the numerators and denominators on Baseline weekly. Bold rows are the ones loaded. Every record that missed is on the Miss list, so you can match yours against it one by one. Choices the notes leave open are at the bottom. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Step | 2026-08-31 | 2026-09-07 | 2026-09-14 | 2026-09-21 | 2026-09-28 | 2026-10-05 | 2026-10-12 | 2026-10-19 | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | 2026-11-23 | 13 weeks |
| Which orders count |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O1 | Orders in the extract | 1129 | 896 | 1128 | 1112 | 1123 | 1149 | 1129 | 1154 | 1087 | 1152 | 1160 | 1186 | 730 | 14135 |
| O2 | Less manufacturer drop shipments | 31 | 20 | 33 | 25 | 27 | 27 | 21 | 26 | 19 | 21 | 25 | 27 | 17 | 319 |
| O3 | Orders that left our floor (M04 denominator) | 1098 | 876 | 1095 | 1087 | 1096 | 1122 | 1108 | 1128 | 1068 | 1131 | 1135 | 1159 | 713 | 13816 |
| O4 | Less backorder releases | 112 | 80 | 93 | 88 | 104 | 100 | 102 | 111 | 96 | 121 | 108 | 147 | 97 | 1359 |
| O5 | Less will-call | 41 | 38 | 43 | 31 | 47 | 54 | 41 | 53 | 49 | 38 | 40 | 54 | 28 | 557 |
| O6 | Original orders by truck or UPS (M01, M02, M05 denominator) | 945 | 758 | 959 | 968 | 945 | 968 | 965 | 964 | 923 | 972 | 987 | 958 | 588 | 11900 |
| O7 | of which truck (M02 ROUTE denominator) | 648 | 483 | 625 | 617 | 631 | 641 | 659 | 650 | 615 | 667 | 647 | 648 | 389 | 7920 |
| O8 | of which UPS (M02 PARCEL denominator) | 297 | 275 | 334 | 351 | 314 | 327 | 306 | 314 | 308 | 305 | 340 | 310 | 199 | 3980 |
| M01 On-time shipping |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S1 | Shipped 1 business day after due | 34 | 23 | 25 | 19 | 24 | 16 | 45 | 21 | 16 | 11 | 29 | 22 | 27 | 312 |
| S2 | Shipped 2 business days after due | 3 | 4 | 5 | 4 | 3 | 5 | 4 | 7 | 0 | 1 | 3 | 9 | 5 | 53 |
| S3 | Shipped on time (M01 numerator) | 908 | 731 | 929 | 945 | 918 | 947 | 916 | 936 | 907 | 960 | 955 | 927 | 556 | 11535 |
| S4 | Check (should be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M02 On-time delivery |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Truck: shipped late, then delivered late | 17 | 16 | 19 | 16 | 15 | 17 | 31 | 18 | 15 | 7 | 19 | 22 | 22 | 234 |
| D2 | Truck: shipped on time, late on the road | 9 | 6 | 8 | 7 | 6 | 21 | 49 | 6 | 12 | 14 | 6 | 7 | 2 | 153 |
| D3 | Truck: no delivery scan | 2 | 6 | 2 | 5 | 2 | 3 | 2 | 4 | 5 | 5 | 6 | 4 | 2 | 48 |
| D4 | Truck on time (M02 ROUTE numerator) | 620 | 455 | 596 | 589 | 608 | 600 | 577 | 622 | 583 | 641 | 616 | 615 | 363 | 7485 |
| D5 | UPS: shipped late, then delivered late | 20 | 11 | 11 | 7 | 12 | 4 | 18 | 10 | 1 | 5 | 13 | 9 | 10 | 131 |
| D6 | UPS: shipped on time, late with UPS | 9 | 13 | 6 | 12 | 6 | 6 | 9 | 11 | 12 | 15 | 10 | 10 | 2 | 121 |
| D7 | UPS: no delivery scan | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 8 |
| D8 | UPS on time (M02 PARCEL numerator) | 267 | 251 | 316 | 331 | 295 | 317 | 279 | 291 | 295 | 285 | 315 | 291 | 187 | 3720 |
| D9 | All on time (M02 ALL numerator) | 887 | 706 | 912 | 920 | 903 | 917 | 856 | 913 | 878 | 926 | 931 | 906 | 550 | 11205 |
| D10 | Check (should be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M03 Line fill rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L1 | Lines ordered on original orders | 5806 | 4855 | 6437 | 6253 | 5880 | 6111 | 5916 | 6100 | 5990 | 5940 | 6438 | 6324 | 3746 | 75796 |
| L2 | Less lines the customer cancelled | 37 | 20 | 40 | 37 | 40 | 47 | 32 | 32 | 48 | 52 | 56 | 39 | 33 | 513 |
| L3 | Lines still wanted at release (M03 denominator) | 5769 | 4835 | 6397 | 6216 | 5840 | 6064 | 5884 | 6068 | 5942 | 5888 | 6382 | 6285 | 3713 | 75283 |
| L4 | Less lines short on the first shipment | 305 | 217 | 328 | 300 | 343 | 349 | 308 | 274 | 390 | 378 | 532 | 503 | 236 | 4463 |
| L5 | Lines shipped in full (M03 numerator) | 5464 | 4618 | 6069 | 5916 | 5497 | 5715 | 5576 | 5794 | 5552 | 5510 | 5850 | 5782 | 3477 | 70820 |
| L6 | Check (should be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M04 Order accuracy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Warehouse claims on orders that left our floor | 15 | 2 | 11 | 7 | 5 | 5 | 8 | 14 | 13 | 12 | 14 | 12 | 9 | 127 |
| A2 | Less second claims on the same order | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 2 | 0 | 9 |
| A3 | Bad orders | 12 | 2 | 10 | 7 | 5 | 5 | 8 | 14 | 13 | 11 | 12 | 10 | 9 | 118 |
| A4 | Orders with no warehouse claim (M04 numerator) | 1086 | 874 | 1085 | 1080 | 1091 | 1117 | 1100 | 1114 | 1055 | 1120 | 1123 | 1149 | 704 | 13698 |
| A5 | Check (should be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M05 Perfect order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P1 | Failed on delivery only | 50 | 47 | 43 | 45 | 35 | 44 | 93 | 44 | 38 | 39 | 47 | 48 | 33 | 606 |
| P2 | Failed on completeness only | 115 | 79 | 110 | 97 | 121 | 121 | 94 | 98 | 128 | 130 | 177 | 177 | 76 | 1523 |
| P3 | Failed on a warehouse claim only | 4 | 2 | 10 | 6 | 4 | 3 | 7 | 12 | 9 | 10 | 7 | 7 | 6 | 87 |
| P4 | Failed on two or more | 9 | 5 | 4 | 4 | 7 | 8 | 16 | 8 | 8 | 8 | 13 | 5 | 7 | 102 |
| P5 | Passed all three (M05 numerator) | 767 | 625 | 792 | 816 | 778 | 792 | 755 | 802 | 740 | 785 | 743 | 721 | 466 | 9582 |
| P6 | Check (should be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M06 Dock-to-stock within standard |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R1 | Receipts in the extract | 116 | 100 | 117 | 122 | 115 | 120 | 122 | 129 | 109 | 107 | 128 | 122 | 68 | 1475 |
| R2 | Less customer returns | 10 | 11 | 6 | 9 | 12 | 11 | 7 | 9 | 5 | 6 | 12 | 10 | 4 | 112 |
| R3 | PO receipts (M06 ALL denominator) | 106 | 89 | 111 | 113 | 103 | 109 | 115 | 120 | 104 | 101 | 116 | 112 | 64 | 1363 |
| R4 | Ambient receipts (M06 AMB denominator) | 71 | 68 | 76 | 73 | 68 | 80 | 85 | 88 | 71 | 83 | 82 | 83 | 42 | 970 |
| R5 | Ambient late | 6 | 14 | 5 | 3 | 9 | 4 | 9 | 4 | 2 | 6 | 11 | 10 | 8 | 91 |
| R6 | Ambient within standard (M06 AMB numerator) | 65 | 54 | 71 | 70 | 59 | 76 | 76 | 84 | 69 | 77 | 71 | 73 | 34 | 879 |
| R7 | Cooler receipts (M06 COOL denominator) | 27 | 14 | 27 | 32 | 23 | 21 | 24 | 25 | 25 | 12 | 28 | 22 | 18 | 298 |
| R8 | Cooler late | 2 | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 3 | 3 | 1 | 20 |
| R9 | Cooler within standard (M06 COOL numerator) | 25 | 14 | 27 | 31 | 22 | 20 | 22 | 23 | 24 | 9 | 25 | 19 | 17 | 278 |
| R10 | Vault receipts (M06 VAULT denominator) | 8 | 7 | 8 | 8 | 12 | 8 | 6 | 7 | 8 | 6 | 6 | 7 | 4 | 95 |
| R11 | Vault late | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

… (31 more rows and more columns in the original file)

**Sheet: Miss list**

| measure\_id | week\_start | record | method or class | due or allowed | actual | units missed | why it missed |
|---|---|---|---|---|---|---|---|
| M01 | 2026-08-31 | SO621599 | UPS GND | 2026-08-27 | 2026-08-31 17:32 | 1 | Released 08/27/2026 11:33. Shipped 2 business days after due. |
| M01 | 2026-08-31 | SO621627 | UPS NDA cold | 2026-08-27 | 2026-08-31 14:15 | 1 | Released 08/27/2026 11:52. Shipped 2 business days after due. |
| M01 | 2026-08-31 | SO621702 | ROUTE R2 | 2026-08-28 | 2026-08-31 20:05 | 1 | Released 08/27/2026 15:21. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO621770 | ROUTE R4 | 2026-09-01 | 2026-09-02 19:37 | 1 | Released 08/31/2026 16:19. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO621777 | UPS GND | 2026-08-28 | 2026-08-31 17:00 | 1 | Released 08/28/2026 13:37. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO621824 | UPS GND | 2026-08-28 | 2026-08-31 14:48 | 1 | Released 08/28/2026 11:03. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO621839 | ROUTE R3 | 2026-08-28 | 2026-08-31 19:39 | 1 | Released 08/28/2026 12:01. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO621956 | UPS GND | 2026-08-31 | 2026-09-01 13:38 | 1 | Released 08/28/2026 17:33. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622083 | ROUTE R2 | 2026-08-31 | 2026-09-01 17:39 | 1 | Released 08/31/2026 10:00. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622163 | UPS GND | 2026-08-31 | 2026-09-01 15:44 | 1 | Released 08/31/2026 13:24. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622183 | ROUTE R2 | 2026-08-31 | 2026-09-01 19:41 | 1 | Released 08/31/2026 13:42. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622201 | UPS GND | 2026-08-31 | 2026-09-01 14:13 | 1 | Released 08/31/2026 14:45. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622203 | UPS GND | 2026-08-31 | 2026-09-01 16:05 | 1 | Released 08/31/2026 14:37. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622217 | ROUTE R7 | 2026-08-31 | 2026-09-01 16:30 | 1 | Released 08/31/2026 14:56. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622236 | ROUTE R4 | 2026-09-01 | 2026-09-03 18:46 | 1 | Released 08/31/2026 15:46. Shipped 2 business days after due. |
| M01 | 2026-08-31 | SO622269 | UPS GND | 2026-09-01 | 2026-09-02 17:16 | 1 | Released 08/31/2026 17:25. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622379 | UPS GND | 2026-09-01 | 2026-09-02 16:45 | 1 | Released 09/01/2026 10:43. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622483 | ROUTE R1 | 2026-09-02 | 2026-09-03 20:14 | 1 | Released 09/01/2026 15:52. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622494 | UPS GND | 2026-09-02 | 2026-09-03 14:48 | 1 | Released 09/01/2026 16:55. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622495 | ROUTE R2 | 2026-09-02 | 2026-09-03 19:59 | 1 | Released 09/01/2026 16:05. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622497 | ROUTE R3 | 2026-09-02 | 2026-09-03 19:03 | 1 | Released 09/01/2026 16:11. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622513 | UPS GND | 2026-09-02 | 2026-09-03 14:33 | 1 | Released 09/01/2026 17:00. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622543 | ROUTE R1 | 2026-09-02 | 2026-09-03 17:02 | 1 | Released 09/01/2026 22:29. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622545 | UPS GND | 2026-09-02 | 2026-09-03 15:08 | 1 | Released 09/02/2026 08:05. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622546 | ROUTE R3 | 2026-09-02 | 2026-09-03 19:57 | 1 | Released 09/02/2026 07:30. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622586 | ROUTE R4 | 2026-09-02 | 2026-09-03 17:08 | 1 | Released 09/02/2026 08:54. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622613 | UPS GND | 2026-09-02 | 2026-09-03 15:04 | 1 | Released 09/02/2026 10:57. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622643 | UPS GND | 2026-09-02 | 2026-09-03 14:27 | 1 | Released 09/02/2026 11:51. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622647 | UPS GND | 2026-09-02 | 2026-09-03 13:26 | 1 | Released 09/02/2026 11:32. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622679 | UPS GND | 2026-09-02 | 2026-09-03 15:02 | 1 | Released 09/02/2026 13:04. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622717 | ROUTE R5 | 2026-09-03 | 2026-09-04 20:26 | 1 | Released 09/02/2026 15:33. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622798 | ROUTE R3 | 2026-09-03 | 2026-09-04 20:24 | 1 | Released 09/02/2026 21:30. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622800 | UPS GND | 2026-09-03 | 2026-09-04 17:16 | 1 | Released 09/02/2026 21:51. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622831 | ROUTE R6 | 2026-09-03 | 2026-09-04 18:25 | 1 | Released 09/03/2026 08:45. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622860 | UPS GND | 2026-09-03 | 2026-09-04 15:56 | 1 | Released 09/03/2026 09:46. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622894 | ROUTE R2 | 2026-09-03 | 2026-09-04 16:49 | 1 | Released 09/03/2026 11:17. Shipped 1 business day after due. |
| M01 | 2026-08-31 | SO622950 | UPS GND | 2026-09-03 | 2026-09-04 17:55 | 1 | Released 09/03/2026 13:54. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO622932 | UPS NDA cold | 2026-09-03 | 2026-09-08 14:28 | 1 | Released 09/03/2026 12:59. Shipped 2 business days after due. |
| M01 | 2026-09-07 | SO623056 | ROUTE R8 | 2026-09-04 | 2026-09-08 19:14 | 1 | Released 09/04/2026 08:12. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623099 | ROUTE R3 | 2026-09-04 | 2026-09-09 19:46 | 1 | Released 09/04/2026 11:26. Shipped 2 business days after due. |
| M01 | 2026-09-07 | SO623238 | ROUTE R1 | 2026-09-08 | 2026-09-10 19:50 | 1 | Released 09/04/2026 19:12. Shipped 2 business days after due. |
| M01 | 2026-09-07 | SO623242 | UPS GND | 2026-09-08 | 2026-09-09 17:23 | 1 | Released 09/04/2026 20:04. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623249 | ROUTE R5 | 2026-09-08 | 2026-09-09 17:19 | 1 | Released 09/04/2026 21:59. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623271 | ROUTE R7 | 2026-09-08 | 2026-09-09 17:19 | 1 | Released 09/05/2026 13:53. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623339 | ROUTE R5 | 2026-09-08 | 2026-09-09 19:40 | 1 | Released 09/08/2026 09:24. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623372 | ROUTE R1 | 2026-09-08 | 2026-09-09 17:46 | 1 | Released 09/08/2026 09:43. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623429 | UPS GND | 2026-09-08 | 2026-09-09 15:11 | 1 | Released 09/08/2026 12:15. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623434 | UPS GND | 2026-09-10 | 2026-09-11 13:36 | 1 | Released 09/09/2026 16:46. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623440 | ROUTE R6 | 2026-09-08 | 2026-09-09 17:07 | 1 | Released 09/08/2026 12:31. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623450 | UPS GND | 2026-09-08 | 2026-09-09 13:36 | 1 | Released 09/08/2026 13:17. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623467 | ROUTE R3 | 2026-09-08 | 2026-09-10 18:26 | 1 | Released 09/08/2026 14:06. Shipped 2 business days after due. |
| M01 | 2026-09-07 | SO623515 | ROUTE R5 | 2026-09-09 | 2026-09-10 17:10 | 1 | Released 09/08/2026 16:04. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623614 | ROUTE R3 | 2026-09-09 | 2026-09-10 17:34 | 1 | Released 09/09/2026 08:56. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623681 | UPS NDA cold | 2026-09-09 | 2026-09-10 17:26 | 1 | Released 09/09/2026 12:49. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623690 | ROUTE R6 | 2026-09-09 | 2026-09-10 19:27 | 1 | Released 09/09/2026 12:22. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623692 | UPS GND | 2026-09-09 | 2026-09-10 13:18 | 1 | Released 09/09/2026 12:28. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623741 | ROUTE R4 | 2026-09-10 | 2026-09-11 17:19 | 1 | Released 09/09/2026 15:11. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623747 | ROUTE R3 | 2026-09-09 | 2026-09-10 19:52 | 1 | Released 09/09/2026 14:56. Shipped 1 business day after due. |
| M01 | 2026-09-07 | SO623760 | UPS NDA | 2026-09-10 | 2026-09-11 14:11 | 1 | Released 09/09/2026 15:20. Shipped 1 business day after due. |

… (5,329 more rows in the original file)
