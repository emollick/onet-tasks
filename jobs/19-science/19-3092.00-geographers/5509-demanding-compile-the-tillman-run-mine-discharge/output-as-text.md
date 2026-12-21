# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Tillman\_Run\_Discharges.docx

[Open the file](output/Memo_Tillman_Run_Discharges.docx) · Word document, 160 KB

**To:** Layla Dubois, Southern Alleghenies Clean Streams Fund  
**From:** Conemaugh Gap Oxide Recovery, Inc.  
**Date:** February 2, 2026

We can account for **31 mine discharges** in the watershed. **Twenty-two are flowing, one is sealed, three are dry, and five are unconfirmed**: they are on record, but nobody has confirmed them on the ground since 2019. The 22 flowing ones release about 1,290 pounds of iron a day, and five of them account for 960 pounds, or three-quarters.

##### The five biggest by iron load

Three of the five are net alkaline. That water carries enough natural buffering to offset the acid released as its iron settles out, so it is the simpler water for recovering oxide. Net acid water needs alkalinity added first.

|     | **Discharge**              | **Inventory number** | **Flow, gallons per minute** | **Iron, pounds per day** | **Iron range in 2019, pounds per day** | **Net alkaline? (net acidity, mg/L)** |
|-----|----------------------------|----------------------|------------------------------|--------------------------|----------------------------------------|---------------------------------------|
| 1   | Tillman No. 1 main drain   | TLR-01               | 494                          | 244                      | 169 to 320                             | Yes (-89)                             |
| 2   | Tillman No. 2 main heading | TLR-08               | 478                          | 218                      | 131 to 231                             | Yes (-70)                             |
| 3   | Twin pipes, north pipe     | TLR-05               | 257                          | 192                      | 125 to 220                             | Yes (-59)                             |
| 4   | Walsh shaft                | TLR-06               | 190                          | 162                      | 115 to 195                             | No (+48)                              |
| 5   | Crissey, before treatment  | TLR-15               | 150                          | 144                      | 96 to 167                              | No (+142)                             |

*Flow and iron were measured on single days in November 2025. The 2019 range comes from the conservation district’s four visits that year. Negative net acidity means net alkaline.*

**Crissey is already treated.** Its ponds have been running since 2003 and took out 97 percent of the iron in November, so recovery there would keep little new iron out of the stream. The largest untreated source after the first four is the upper Kissell drain (104 pounds a day, net acid). The next net alkaline one is the Blough pipe (41 pounds). The No. 1 flow was timed with a float and should be measured with a meter before equipment is sized.

(picture: Map of the Tillman Run watershed showing the five largest discharges, other flowing sites, sealed or dry sites and five unconfirmed sites.)

*The watershed, its edge dashed. Numbers match the table. The twin south pipe is hidden under number 3.*

##### Calls we made where the sources disagree

- **The Haupt drift is unconfirmed, not gone.** Our November visit found nothing there, but the GPS unit was set to an older map grid, which put the search about 700 feet north of the plotted spot. Other readings from that day have been corrected.

- **Two lab bottles from the twin pipes were switched.** The lab’s acid result carries the north pipe’s label, but field readings that day, and the 1971 and 2019 results, all show the south pipe is the acid one. We switched them back. Uncorrected, the north pipe would rank first, at 365 pounds a day, and look acid.

- **“Fixed” on the state list does not always mean dry.** The state calls the middle Shale Hollow drift abated; it is flowing. The sealed Left Main drift is dry, but water breaks out about 500 feet away, so each has its own entry. The state list also has no entry for nine of the 22 flowing discharges, including the Walsh shaft.

- **Shared entries were split and repeats merged.** The twin pipes and the two Kissell drains are separate waters, so they count as four. The state lists the lower Shale Hollow drift twice; it counts once.

- **Three unconfirmed sites rest on a single source.** Two, a test hole and an old “country bank” mine, appear only in a 1966 coal company record. The third is an orange seep seen only on a 2024 air photo. If it proves not to be mine water, the total drops to 30.

- **Some records were left out.** An orange seep near the Ott farm is natural iron, with almost none of the sulfate that marks mine water. Ferncliff, Luther Road and Elton Pike lie outside the watershed. The workbook lists every record left out and why.

##### Where Astrid should go back first

**First, the Haupt drift.** It is the largest open question: 130 gallons a minute and 69 pounds of iron a day in 1971, net acid, and still reported steady in 1988. At that rate it would rank seventh today. The 2019 stream samples below it show no sign of that much extra iron, though iron settles out along the way, so only a visit will settle it.

**Then, in order:** the air photo seep, because its size is unknown; the Shale Hollow road culvert, once the landowner gives permission; and the country bank and test hole, both small in 1966. On the same trips she should resample both twin pipes and take new samples at Yoder, the Haupt waste pile and Maple Ridge north, where our chemistry dates from 2019.

## Tillman\_Run\_Discharge\_Inventory.xlsx

[Open the file](output/Tillman_Run_Discharge_Inventory.xlsx) · Excel workbook, 44 KB

**Sheet: Inventory**

| Tillman Run mine discharge inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per discharge inside the drainage divide, in the columns and order of the CGOR standard v1.3. Metals in mg/L; net acidity in mg/L as CaCO3 (negative = net alkaline). Blank = no value on record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site\_ID | Name | Source\_IDs | Mine | Seam | Lat\_NAD83 | Lon\_NAD83 | Pos\_source | Pos\_accuracy\_m | Elev\_ft | Recv\_stream | Stream\_mile | Status | Sample\_date | Flow\_gpm | Flow\_method |
| TLR-01 | Tillman No. 1 main drain (old tipple) | SL-1; PA-3307-02; TR-01; TR25-01; F12 No. 1 main drift | Tillman No. 1 | Lower Kittanning (B) | 40.2735 | -78.8999 | CUCD 2019 mapping-grade GPS (TR-01), post-processed; converted from State Plane South NAD 83 | 2 | 1229 | Tillman Run | 0.31 | Active | 2025-11-04 | 494 | Float: 3.2 ft x 0.38 ft x 10 ft in 9.4 s mean, surface speed x 0.85 |
| TLR-02 | Fan house seep | SL-2; TR-02; TR25-02; F12 No. 1 fan drift | Tillman No. 1 | Lower Kittanning (B) | 40.274 | -78.8986 | CUCD 2019 mapping-grade GPS (TR-02), post-processed; converted from State Plane South NAD 83 | 2 | 1241 | Tillman Run | 0.39 | Active | 2025-11-04 | 21.1 | 5 gal pail, 14.2 s |
| TLR-03 | Seep at toe of township road | TR-03; TR25-03 | Not known | Not known | 40.2731 | -78.8947 | CUCD 2019 mapping-grade GPS (TR-03), post-processed; converted from State Plane South NAD 83 | 2 |   | Tillman Run | 0.58 | Active | 2025-11-04 | 13 | 5 gal pail, 23 s, caught with flashing |
| TLR-04 | Twin pipes, south pipe | SL-4; PA-3307-03 (both pipes); TR-04B; TR25-05 field = lab bottle TR25-04 | Tillman No. 1 | Lower Kittanning (B) | 40.2744 | -78.8887 | CUCD 2019 mapping-grade GPS (TR-04B), post-processed; converted from State Plane South NAD 83 | 2 | 1270 | Tillman Run | 0.92 | Active | 2025-11-04 | 34.9 | 5 gal pail, 8.6 s |
| TLR-05 | Twin pipes, north pipe | SL-3; PA-3307-03 (both pipes); TR-04A; TR25-04 field = lab bottle TR25-05 | Tillman No. 1 | Lower Kittanning (B) | 40.2746 | -78.8888 | CUCD 2019 mapping-grade GPS (TR-04A), post-processed; converted from State Plane South NAD 83 | 2 | 1275 | Tillman Run | 0.92 | Active | 2025-11-04 | 257 | 30 gal tub, 7.0 s, three fills |
| TLR-06 | Walsh shaft | TR-10; TR25-06; F12 Walsh shaft | Tillman No. 1 pool, probable | Lower Kittanning (B), probable | 40.2752 | -78.886 | CUCD 2019 mapping-grade GPS (TR-10), post-processed; converted from State Plane South NAD 83 | 2 | 1296 | Tillman Run | 1.1 | Active | 2025-11-04 | 190 | Meter in flume (Igor Daniels) |
| TLR-07 | Test hole BH-6, south bank | F12 BH-6 | Walsh Coal test hole | Not stated | 40.2743 | -78.8824 | Walsh folio 12 mine coordinates, converted through monuments M-1, M-2, M-3, M-5 (M-4 rejected) | 5 | 1322 | Tillman Run | 1.22 | Unverified | June 1966 | 6 | Folio estimate ("abt."); method not given |
| TLR-08 | Tillman No. 2 main heading | SL-5; PA-3307-05; TR-05; TR25-07; F12 No. 2 main heading | Tillman No. 2 | Upper Kittanning (C') | 40.2759 | -78.8812 | CUCD 2019 mapping-grade GPS (TR-05), post-processed; converted from State Plane South NAD 83 | 2 | 1318 | Tillman Run | 1.34 | Active | 2025-11-04 | 478 | 90 degree V-notch weir, head 0.71 ft (Q = 2.49 H^2.48 cfs) |
| TLR-09 | Tillman No. 2 air course | SL-6; F12 No. 2 air course; AR 4 Nov 13:30 | Tillman No. 2 | Upper Kittanning (C') | 40.2762 | -78.8798 | CGOR Garmin, 4 Nov 2025, NAD 83 (bridge check within 3 m) | 5 | 1331 | Tillman Run | 1.43 | Inactive, dry | 1971-08-14 | 12 | Weir or bucket; report does not say which |
| TLR-10 | Breakout below No. 2 Left Main | TR-06; TR25-08 | Tillman No. 2 (Left Main), probable | Upper Kittanning (C'), probable | 40.2769 | -78.8747 | CUCD 2019 mapping-grade GPS (TR-06), post-processed; converted from State Plane South NAD 83 | 2 |   | Tillman Run | 1.72 | Active | 2025-11-04 | 46.9 | 5 gal pail, 6.4 s, off a pipe |
| TLR-11 | Tillman No. 2 Left Main drift | SL-7; PA-3307-07; F12 No. 2 Left Main drift; AR 4 Nov 14:00 | Tillman No. 2 | Upper Kittanning (C') | 40.2781 | -78.8739 | CGOR Garmin, 4 Nov 2025, NAD 83 (bridge check within 3 m) | 5 | 1378 | Tillman Run | 1.76 | Inactive, sealed | 1971-08-15 | 95 | Weir or bucket; report does not say which |
| TLR-12 | Country bank, owner unknown | F12 Country bank, owner unknown | Unknown | Lower Freeport (D) | 40.276 | -78.8713 | Walsh folio 12 mine coordinates, converted through monuments M-1, M-2, M-3, M-5 (M-4 rejected) | 5 | 1401 | Tillman Run | 1.9 | Unverified | June 1966 | 10 | Folio estimate ("abt."); method not given |
| TLR-13 | Kissell, lower drain | PA-3307-11 (both drains); TR-07 (both drains, mixed); TR25-10 | Kissell | Lower Freeport (D) | 40.2776 | -78.8693 | CGOR eTrex, 6 Nov 2025; unit was on NAD 27, converted to NAD 83 (+18 m E, +213 m N) | 8 |   | Tillman Run | 2.02 | Active | 2025-11-06 | 60 | 5 gal pail, 5.0 s |
| TLR-14 | Kissell, upper drain | SL-8; PA-3307-11 (both drains); TR-07 (both drains, mixed); TR25-11 | Kissell | Lower Freeport (D) | 40.2777 | -78.8689 | CGOR eTrex, 6 Nov 2025; unit was on NAD 27, converted to NAD 83 (+18 m E, +213 m N) | 8 | 1395 | Tillman Run | 2.04 | Active | 2025-11-06 | 111 | 5 gal pail, 2.7 s, mean of five |
| TLR-15 | Crissey, raw water at 12 in. inlet | SL-9; PA-3307-12 (plotted at pond outfall); TR-09; TR25-12 | Crissey | Lower Freeport (D) | 40.2793 | -78.8624 | CUCD 2019 mapping-grade GPS (TR-09), post-processed; converted from State Plane South NAD 83 | 2 | 1420 | Tillman Run | 2.4 | Active | 2025-11-06 | 150 | Totalizer on 12 in. inlet pipe |
| TLR-16 | Blough, lower heading | SL-10; TR25-14 (QC duplicate TR25-15) | Blough | Not stated | 40.2781 | -78.8571 | CGOR eTrex, 6 Nov 2025; unit was on NAD 27, converted to NAD 83 (+18 m E, +213 m N) | 8 | 1430 | Tillman Run | 2.68 | Active | 2025-11-06 | 77 | 90 degree V-notch plate, head 0.34 ft (Q = 2.49 H^2.48 cfs) |
| TLR-17 | Orange seep on bare slope, air photo only | Ortho TLR07 (9 Apr 2024), col 1569 row 640 | Not known | Not known | 40.2797 | -78.8553 | 2024 orthophoto TLR07, head of the orange stain | 5 |   | Tillman Run | 2.8 | Unverified |   |   |   |
| TLR-18 | Bantel, clay tile | SL-11; TR-19; TR25-21 | Bantel | Lower Freeport (D) | 40.2792 | -78.8516 | CUCD 2019 mapping-grade GPS (TR-19), post-processed; converted from State Plane South NAD 83 | 2 | 1450 | Tillman Run | 3 | Active | 2025-11-12 | 43.5 | 5 gal pail, 6.9 s |
| TLR-19 | Blough strip, toe drain | PA-3307-16; TR-20; TR25-22 | Blough strip | Upper Freeport (E) | 40.2802 | -78.8511 | CUCD 2019 mapping-grade GPS (TR-20), post-processed; converted from State Plane South NAD 83 | 2 |   | Tillman Run | 3.05 | Active | 2025-11-12 | 27.3 | 5 gal pail, 11 s |
| TLR-20 | Maple Ridge, caved main drift | SL-12; PA-3307-36; TR-16; TR25-23 | Maple Ridge | Upper Freeport (E) | 40.2797 | -78.8465 | CUCD 2019 mapping-grade GPS (TR-16), post-processed; converted from State Plane South NAD 83 | 2 | 1490 | Tillman Run | 3.28 | Active | 2025-11-12 | 65.2 | 5 gal pail, 4.6 s |
| TLR-21 | Maple Ridge, north seep | PA-3307-37; TR-17 | Maple Ridge | Upper Freeport (E), presumed | 40.2803 | -78.8424 | CUCD 2019 mapping-grade GPS (TR-17), post-processed; converted from State Plane South NAD 83 | 2 |   | Tillman Run | 3.5 | Active | 2019-12-11 | 40.7 | Bucket, weir or meter; CUCD did not record which |
| TLR-22 | Maple Ridge, strip spoil at head of run | SL-13; PA-3307-38; AR 12 Nov 13:50 | Maple Ridge strip | Upper Freeport (E), presumed | 40.2799 | -78.8382 | CGOR Garmin, 12 Nov 2025, NAD 83 (bridge check within 3 m) | 15 | 1530 | Tillman Run | 3.72 | Inactive, dry | 1971-08-19 | 25 | Weir or bucket; report does not say which |
| TLR-23 | Ott bank drain | SL-14; TR-11; TR25-19 | Ott country bank | Lower Freeport (D) | 40.2788 | -78.8774 | CUCD 2019 mapping-grade GPS (TR-11), post-processed; converted from State Plane South NAD 83 | 2 | 1360 | North Branch Tillman Run | 0.22 | Active | 2025-11-12 | 37 | 5 gal pail, 8.1 s |
| TLR-24 | Yoder drift | SL-15; TR-12; AR 12 Nov 10:20 (no access) | Yoder country bank | Lower Freeport (D) | 40.2815 | -78.874 | CUCD 2019 mapping-grade GPS (TR-12), post-processed; converted from State Plane South NAD 83 | 2 | 1410 | North Branch Tillman Run | 0.48 | Active | 2019-09-18 | 35.4 | Bucket |
| TLR-25 | Haupt drift | SL-16; PA-3307-21; AR 6 Nov 15:50 (searched in the wrong place) | Haupt | Upper Freeport (E) | 40.2844 | -78.8698 | State list PA-3307-21, interpolated from map 1988; converted from NAD 27 | 30 | 1460 | North Branch Tillman Run | 0.79 | Unverified | 1971-08-22 | 130 | Weir or bucket; report does not say which |
| TLR-26 | Haupt gob, seep at toe | TR-13; AR 12 Nov 10:35 (flow only) | Haupt refuse pile | Upper Freeport (E), presumed | 40.2869 | -78.8665 | CUCD 2019 mapping-grade GPS (TR-13), post-processed; converted from State Plane South NAD 83 | 2 |   | North Branch Tillman Run | 1.05 | Active | 2019-12-11 | 44.9 | 0.10 cfs; bucket, weir or meter, CUCD did not record which |
| TLR-27 | Upper Branch drift | SL-17; AR 12 Nov 11:00 | Not known | Not known | 40.2891 | -78.8629 | CGOR Garmin, 12 Nov 2025, NAD 83 (bridge check within 3 m) | 5 | 1545 | North Branch Tillman Run | 1.3 | Inactive, dry | 1971-08-22 | 15 | Weir or bucket; report does not say which |
| TLR-28 | Shale Hollow, lower drift | SL-18; PA-3307-23; PA-3307-31; TR-14; TR25-16 | Shale Hollow | Not stated | 40.276 | -78.8646 | CUCD 2019 mapping-grade GPS (TR-14), post-processed; converted from State Plane South NAD 83 | 2 | 1415 | Shale Hollow | 0.15 | Active | 2025-11-06 | 31.6 | 5 gal pail, 9.5 s |
| TLR-29 | Shale Hollow, middle drift | SL-19; PA-3307-32; TR-15; TR25-17 | Shale Hollow | Upper Freeport (E) | 40.2725 | -78.8643 | CUCD 2019 mapping-grade GPS (TR-15), post-processed; converted from State Plane South NAD 83 | 2 | 1465 | Shale Hollow | 0.4 | Active | 2025-11-06 | 38.5 | 5 gal pail, 7.8 s |
| TLR-30 | Shale Hollow, road culvert | SL-20 | Not known | Not known | 40.2703 | -78.8637 | 1971 Scarlift Table 6, scaled from map; converted from NAD 27 | 40 | 1485 | Shale Hollow | 0.56 | Unverified | 1971-08-25 | 20 | Weir or bucket; report does not say which |
| TLR-31 | Seep below Ridge Road | PA-3307-33; TR25-18 | Not known | Not known | 40.2693 | -78.8625 | CGOR eTrex, 6 Nov 2025; unit was on NAD 27, converted to NAD 83 (+18 m E, +213 m N) | 8 |   | Shale Hollow | 0.66 | Active | 2025-11-06 | 9.7 | 5 gal pail, 31 s |

… (more columns in the original file)

**Sheet: Not\_in\_inventory**

| Source records that did not go into the inventory |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Positions are converted to NAD 83. "ID is cited" means the entry is listed in Source\_IDs but its figures or position were not used. |   |   |   |   |   |   |   |
| Source | Entry | Name in source | Kind | Reason | Related Site\_ID | Lat\_NAD83 | Lon\_NAD83 |
| 1971 Scarlift book SL-188 | SL-21 | Ferncliff | Outside the watershed | Drains to Ferncliff Run. Plots 410 m outside the divide. |   | 40.2659 | -78.8894 |
| 1971 Scarlift book SL-188 | SL-22 | Luther Road | Outside the watershed | Found while walking the north divide. Plots 560 m outside it. |   | 40.2901 | -78.8404 |
| 1971 Scarlift book SL-188 | SL-23 | Outfall, Village of Tillman | Not mine water | Sewer outfall, sampled in 1971 because of odor (iron 0.6, sulfate 62 mg/L). |   | 40.2722 | -78.8919 |
| State AML list, Dec 2025 | PA-3307-09 | Geistown Edge Subsidence | Not a discharge | Two dry sinkholes. |   | 40.2712 | -78.881 |
| State AML list, Dec 2025 | PA-3307-14 | Crissey Red Dog Pile | Not a discharge | Burned refuse pile, part used for ball field parking. No water on record. |   | 40.2768 | -78.8591 |
| State AML list, Dec 2025 | PA-3307-15 | Blough Strip Highwall | Not a discharge | Backfilled highwall. The water that followed at its toe is a separate record. | TLR-19 | 40.2811 | -78.8538 |
| State AML list, Dec 2025 | PA-3307-22 | Haupt Man-way | Not a discharge | Dry opening, backfilled. Never recorded as flowing. Not the Haupt drift. | TLR-25 | 40.283 | -78.8693 |
| State AML list, Dec 2025 | PA-3307-31 | Shale Hollow No. 1 | Duplicate record | Same drift as PA-3307-23. The two look separate until the 1988 NAD 27 position is converted; then they are 36 m apart, either side of the surveyed point. ID is cited on the row. | TLR-28 | 40.2761 | -78.8648 |
| State AML list, Dec 2025 | PA-3307-34 | Lower Ferncliff | Outside the watershed | Drains to Ferncliff Run. Plots 410 m outside the divide. |   | 40.2661 | -78.8878 |
| State AML list, Dec 2025 | PA-3307-40 | Elton Pike Seeps | Outside the watershed | Drains to the South Fork. Plots 510 m outside the divide. |   | 40.2763 | -78.8258 |
| State AML list, Dec 2025 | PA-3307-44 | No. 1 Tipple Bank | Not a discharge | Steep refuse bank. No water on record. |   | 40.2756 | -78.8953 |
| CUCD 2019 assessment | TR-07 | Kissell, ditch at township road culvert | Mixed water | Ditch below both Kissell drains, not either one as it leaves the ground. Values not used; ID is cited on both rows. | TLR-13, TLR-14 | 40.2771 | -78.8702 |
| CUCD 2019 assessment | TR-08 | Crissey pond, outlet pipe | Treated water | Outlet of the treatment system, not raw mine water. | TLR-15 | 40.2788 | -78.8633 |
| CUCD 2019 assessment | TR-18 | Orange seep in alder swamp | Not mine water | Natural iron seep. Sulfate 11 to 13 mg/L and conductivity 160 to 190, against 160 mg/L or more sulfate in every mine water sampled in Nov 2025; film cracks like a plate, which is iron bacteria, not oil. Wet flat ground. |   | 40.2806 | -78.8784 |
| CUCD 2019 assessment | TR-S1 | Tillman Run 250 ft above mouth | Stream station | Stream sample for the mass balance, not a discharge. |   | 40.2718 | -78.9041 |
| CUCD 2019 assessment | TR-S2 | North Branch above confluence | Stream station | Stream sample for the mass balance, not a discharge. |   | 40.2763 | -78.8782 |
| CUCD 2019 assessment | TR-S3 | Shale Hollow at mouth | Stream station | Stream sample for the mass balance, not a discharge. |   | 40.2772 | -78.8658 |
| CUCD 2019 assessment | TR-S4 | Tillman Run at Bantel lane | Stream station | Stream sample for the mass balance, not a discharge. |   | 40.279 | -78.8515 |
| CGOR field notes, Nov 2025 | AR 6 Nov 15:50 | Haupt drift, spot searched | Wrong place searched | The spot searched is about 214 m north of the plotted drift (receiver on NAD 27). It is not evidence that the drift is dry. Visit is cited on the row. | TLR-25 | 40.2863 | -78.8692 |
| CGOR field notes, Nov 2025 | AR bridge checks, 4, 6 and 12 Nov | CAM 31 | Control point | Receiver checks. The 6 Nov check is what shows the eTrex was on NAD 27. |   |   |   |
| CGOR field notes and lab, Nov 2025 | TR25-09 | DI blank | Quality control | Field blank. All results below reporting limits. |   |   |   |
| CGOR field notes and lab, Nov 2025 | TR25-13 | Crissey, pond outlet | Treated water | Outlet of the treatment system. Quoted in the row remarks for comparison. | TLR-15 | 40.2788 | -78.8632 |
| CGOR field notes and lab, Nov 2025 | TR25-15 | Blough lower heading, second set | Quality control | Duplicate of TR25-14. Iron 44.6 against 44.0 mg/L (1.4 percent). ID is cited on the row. | TLR-16 |   |   |
| CGOR field notes and lab, Nov 2025 | TR25-20 | Orange seep in the alders | Not mine water | Same natural iron seep as TR-18. Sulfate 11 mg/L, conductivity 165. |   | 40.2806 | -78.8784 |
| Walsh Coal map folio 12 | F12 No. 1 man-way | No. 1 man-way | Not a discharge | Dry in 1966. No flow on record. |   | 40.2746 | -78.8967 |
| Walsh Coal map folio 12 | F12 No. 1 supply slope | No. 1 supply slope | Not a discharge | Dry and planked over in 1966. No flow on record. |   | 40.2751 | -78.8942 |
| Walsh Coal map folio 12 | F12 BH-1 | Test hole BH-1 | Not a discharge | Plugged with cement 1957. No flow on record. |   | 40.2767 | -78.8853 |
| Walsh Coal map folio 12 | F12 BH-2 | Test hole BH-2 | Not a discharge | Plugged with cement 1957. No flow on record. |   | 40.2771 | -78.8832 |
| Walsh Coal map folio 12 | F12 BH-3 | Test hole BH-3 | Not a discharge | Dry, 88 ft. No flow on record. |   | 40.2745 | -78.8803 |
| Walsh Coal map folio 12 | F12 BH-4 | Test hole BH-4 | Not a discharge | Plugged with cement 1957. No flow on record. |   | 40.2742 | -78.8769 |
| Walsh Coal map folio 12 | F12 BH-5 | Test hole BH-5 | Not a discharge | Caved, dry. No flow on record. |   | 40.2784 | -78.8782 |
| Walsh Coal map folio 12 | F12 M-1 | Survey monument M-1 | Control point | Used to convert mine coordinates. |   |   |   |
| Walsh Coal map folio 12 | F12 M-2 | Survey monument M-2 | Control point | Used to convert mine coordinates. |   |   |   |
| Walsh Coal map folio 12 | F12 M-3 | Survey monument M-3 | Control point | Used to convert mine coordinates. |   |   |   |
| Walsh Coal map folio 12 | F12 M-4 | Survey monument M-4 | Control point | Rejected: misses the fit of the other four by 212 ft, while they agree within 1 ft. Its mine coordinates were carried forward from 1951 and the marker is beside a new haul road, so it was probably moved. |   |   |   |
| Walsh Coal map folio 12 | F12 M-5 | Survey monument M-5 | Control point | Used to convert mine coordinates. |   |   |   |
| 2024 air photo tile TLR07 | Start of orange in Tillman Run | col 942, row 987 | Not a discharge | Where iron from the Blough pipe begins to color the bed, about 130 m downstream of the pipe. No separate source there. | TLR-16 | 40.2782 | -78.8586 |
| 2024 air photo tile TLR07 | Orange and olive ponds, west edge | Crissey treatment cells | Treated water | Treatment ponds. | TLR-15 |   |   |
| 2024 air photo tile TLR07 | Red surfaces south of the road | Red dog pile and parking; ball field infield | Not a discharge | Burned refuse and infield dirt, not water staining. |   |   |   |
| County control sheet | CAM 31 | Brass disk, township bridge | Control point | Used to check the GPS receivers. |   |   |   |

**Sheet: Where\_each\_entry\_went**

| Where each source entry went |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every entry in every source, in source order, with its position converted to NAD 83. Earlier rounds at the same CUCD station are not listed one by one. |   |   |   |   |   |   |   |
| Source | Entry | Name in source | Went to | What was used | Lat\_NAD83 | Lon\_NAD83 | Distance from inventory point (m) |
| 1971 Scarlift book SL-188 | SL-1 | Tillman No. 1, main drain | TLR-01 | History only | 40.2734 | -78.8998 | 19 |
| 1971 Scarlift book SL-188 | SL-2 | Tillman No. 1, fan house | TLR-02 | History only | 40.2742 | -78.8987 | 25 |
| 1971 Scarlift book SL-188 | SL-3 | Relief boreholes, north pipe | TLR-05 | History only | 40.2747 | -78.8887 | 18 |
| 1971 Scarlift book SL-188 | SL-4 | Relief boreholes, south pipe | TLR-04 | History only | 40.2745 | -78.8887 | 4 |
| 1971 Scarlift book SL-188 | SL-5 | Tillman No. 2, main heading | TLR-08 | History only | 40.2761 | -78.8812 | 18 |
| 1971 Scarlift book SL-188 | SL-6 | Tillman No. 2, air course | TLR-09 | Values | 40.2764 | -78.8798 | 20 |
| 1971 Scarlift book SL-188 | SL-7 | Tillman No. 2, Left Main | TLR-11 | Values | 40.2771 | -78.8741 | 115 |
| 1971 Scarlift book SL-188 | SL-8 | Kissell | TLR-14 | History only | 40.2774 | -78.8687 | 35 |
| 1971 Scarlift book SL-188 | SL-9 | Crissey | TLR-15 | History only | 40.2791 | -78.8626 | 32 |
| 1971 Scarlift book SL-188 | SL-10 | Blough, lower heading | TLR-16 | History only | 40.2782 | -78.8572 | 15 |
| 1971 Scarlift book SL-188 | SL-11 | Bantel | TLR-18 | History only | 40.2799 | -78.8512 | 85 |
| 1971 Scarlift book SL-188 | SL-12 | Maple Ridge, main drift | TLR-20 | History only | 40.2796 | -78.8465 | 13 |
| 1971 Scarlift book SL-188 | SL-13 | Maple Ridge, stripping | TLR-22 | Values | 40.2799 | -78.8383 | 8 |
| 1971 Scarlift book SL-188 | SL-14 | Ott | TLR-23 | History only | 40.2788 | -78.8772 | 18 |
| 1971 Scarlift book SL-188 | SL-15 | Yoder | TLR-24 | History only | 40.2812 | -78.8741 | 27 |
| 1971 Scarlift book SL-188 | SL-16 | Haupt, drift | TLR-25 | Values | 40.2843 | -78.8694 | 33 |
| 1971 Scarlift book SL-188 | SL-17 | Upper branch drift | TLR-27 | Values | 40.2892 | -78.863 | 14 |
| 1971 Scarlift book SL-188 | SL-18 | Shale Hollow, lower | TLR-28 | History only | 40.2758 | -78.8644 | 26 |
| 1971 Scarlift book SL-188 | SL-19 | Shale Hollow, middle | TLR-29 | History only | 40.2725 | -78.8644 | 6 |
| 1971 Scarlift book SL-188 | SL-20 | Shale Hollow, road culvert | TLR-30 | Values and position | 40.2703 | -78.8637 | 0 |
| 1971 Scarlift book SL-188 | SL-21 | Ferncliff | Not in inventory | Outside the watershed | 40.2659 | -78.8894 |   |
| 1971 Scarlift book SL-188 | SL-22 | Luther Road | Not in inventory | Outside the watershed | 40.2901 | -78.8404 |   |
| 1971 Scarlift book SL-188 | SL-23 | Outfall, Village of Tillman | Not in inventory | Not mine water | 40.2722 | -78.8919 |   |
| State AML list, Dec 2025 | PA-3307-02 | Tillman No. 1 Discharge | TLR-01 | ID and remarks only | 40.2734 | -78.8999 | 14 |
| State AML list, Dec 2025 | PA-3307-03 | Twin Pipes | TLR-04, TLR-05 | ID and remarks only | 40.2747 | -78.8889 |   |
| State AML list, Dec 2025 | PA-3307-05 | Tillman No. 2 Main Heading | TLR-08 | ID and remarks only | 40.2761 | -78.8812 | 18 |
| State AML list, Dec 2025 | PA-3307-07 | Tillman No. 2 Left Main | TLR-11 | ID and remarks only | 40.2781 | -78.8738 | 16 |
| State AML list, Dec 2025 | PA-3307-09 | Geistown Edge Subsidence | Not in inventory | Not a discharge | 40.2712 | -78.881 |   |
| State AML list, Dec 2025 | PA-3307-11 | Kissell Mine | TLR-13, TLR-14 | ID and remarks only | 40.2776 | -78.869 |   |
| State AML list, Dec 2025 | PA-3307-12 | Crissey Passive Treatment System | TLR-15 | ID only; position is the pond outfall | 40.2788 | -78.8632 | 88 |
| State AML list, Dec 2025 | PA-3307-14 | Crissey Red Dog Pile | Not in inventory | Not a discharge | 40.2768 | -78.8591 |   |
| State AML list, Dec 2025 | PA-3307-15 | Blough Strip Highwall | Not in inventory | Not a discharge | 40.2811 | -78.8538 |   |
| State AML list, Dec 2025 | PA-3307-16 | Blough Strip Toe Drain | TLR-19 | ID and remarks only | 40.2803 | -78.851 | 15 |
| State AML list, Dec 2025 | PA-3307-21 | Haupt Mine | TLR-25 | Position | 40.2844 | -78.8698 | 0 |
| State AML list, Dec 2025 | PA-3307-22 | Haupt Man-way | Not in inventory | Not a discharge | 40.283 | -78.8693 |   |
| State AML list, Dec 2025 | PA-3307-23 | Shale Hollow Lower | TLR-28 | ID and remarks only | 40.2759 | -78.8645 | 13 |
| State AML list, Dec 2025 | PA-3307-31 | Shale Hollow No. 1 | TLR-28 | Duplicate of PA-3307-23; not used | 40.2761 | -78.8648 | 23 |
| State AML list, Dec 2025 | PA-3307-32 | Shale Hollow Middle | TLR-29 | ID and remarks only | 40.2726 | -78.8645 | 16 |
| State AML list, Dec 2025 | PA-3307-33 | Ridge Road Seep | TLR-31 | ID and remarks only | 40.2692 | -78.8624 | 12 |
| State AML list, Dec 2025 | PA-3307-34 | Lower Ferncliff | Not in inventory | Outside the watershed | 40.2661 | -78.8878 |   |
| State AML list, Dec 2025 | PA-3307-36 | Maple Ridge Mine | TLR-20 | ID and remarks only; longitude typing error corrected | 40.2798 | -78.8464 | 13 |
| State AML list, Dec 2025 | PA-3307-37 | Maple Ridge North | TLR-21 | ID and remarks only | 40.2802 | -78.8425 | 11 |
| State AML list, Dec 2025 | PA-3307-38 | Maple Ridge Strip Spoil | TLR-22 | ID and remarks only | 40.28 | -78.838 | 13 |
| State AML list, Dec 2025 | PA-3307-40 | Elton Pike Seeps | Not in inventory | Outside the watershed | 40.2763 | -78.8258 |   |
| State AML list, Dec 2025 | PA-3307-44 | No. 1 Tipple Bank | Not in inventory | Not a discharge | 40.2756 | -78.8953 |   |
| CUCD 2019 assessment | TR-01 | Big orange discharge at old No. 1 tipple | TLR-01 | Position | 40.2735 | -78.8999 | 0 |
| CUCD 2019 assessment | TR-02 | Seep by brick fan house | TLR-02 | Position | 40.274 | -78.8986 | 0 |
| CUCD 2019 assessment | TR-03 | Toe seep, township road fill, left descending bank | TLR-03 | Position | 40.2731 | -78.8947 | 0 |
| CUCD 2019 assessment | TR-04A | Twin relief pipes, upstream/north pipe | TLR-05 | Position | 40.2746 | -78.8888 | 0 |
| CUCD 2019 assessment | TR-04B | Twin relief pipes, south pipe nearest the run | TLR-04 | Position | 40.2744 | -78.8887 | 0 |
| CUCD 2019 assessment | TR-05 | No. 2 heading, at weir | TLR-08 | Position | 40.2759 | -78.8812 | 0 |
| CUCD 2019 assessment | TR-06 | Orange breakout from under rocks, N bank | TLR-10 | Position | 40.2769 | -78.8747 | 0 |
| CUCD 2019 assessment | TR-07 | Kissell, ditch at township road culvert | TLR-13, TLR-14 | Mixed water; not used | 40.2771 | -78.8702 |   |
| CUCD 2019 assessment | TR-08 | Crissey pond, outlet pipe | Not in inventory | Treated water | 40.2788 | -78.8633 |   |
| CUCD 2019 assessment | TR-09 | Crissey, 12 in. pipe into first cell | TLR-15 | Position | 40.2793 | -78.8624 | 0 |
| CUCD 2019 assessment | TR-10 | Walsh pump shaft, overflow pipe | TLR-06 | Position | 40.2752 | -78.886 | 0 |
| CUCD 2019 assessment | TR-11 | Ott bank drain | TLR-23 | Position | 40.2788 | -78.8774 | 0 |

… (68 more rows in the original file)

**Sheet: Return\_visits**

| Where to go back |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Coordinates can be typed straight into a receiver set to NAD 83, UTM zone 17. |   |   |   |   |   |   |
| Order | Site\_ID | Name | UTM 17 East, NAD 83 (m) | UTM 17 North, NAD 83 (m) | What to do | Why |
| Every trip |   | Before starting |   |   | Set the receiver to NAD 83 (or WGS 84) and check it on CAM 31: it should read 678270 E, 4460114 N within a few meters. | On 6 November the spare unit was on NAD 27 and read 214 m south. |
| 1 | TLR-25 | Haupt drift | 681085 | 4461502 | Start here, search 50 m each way along the left bank close to the water. Also try 681114 E, 4461494 N (the 1971 plot). If running: flow, field pH, full sample. | Biggest unknown: 130 gpm, 69 lb/day of iron in 1971, reported steady in 1988. November search was in the wrong place. |
| 2 | TLR-17 | Orange seep on bare slope, air photo only | 682329 | 4461005 | Walk up to the head of the orange. Confirm it is water and not stained rock; flow, pH, conductivity, sample. | Seen only on the April 2024 photo. May be an unrecorded discharge. |
| 3 | TLR-30 | Shale Hollow, road culvert | 681641 | 4459945 | Get permission first; posted on both sides. | 20 gpm and acid in 1971, not seen since. |
| 4 | TLR-12 | Country bank, owner unknown | 680979 | 4460565 | South side of the run. Look for a fallen-in drift and red water. | Known only from the 1966 folio, about 10 gpm. |
| 4 | TLR-07 | Test hole BH-6, south bank | 680038 | 4460358 | South bank, about 130 m from the run. Look for open casing flowing at the collar. | Known only from the 1966 folio, about 6 gpm. |
| 5 | TLR-26 | Haupt gob, seep at toe | 681354 | 4461784 | Take the sample lost in November, with flow. Close to the Haupt drift. | Chemistry is from 2019. |
| 5 | TLR-24 | Yoder drift | 680738 | 4461167 | Ask for access; flow and sample. | Latest full visit is September 2019, the dry-season low. |
| 5 | TLR-21 | Maple Ridge, north seep | 683425 | 4461096 | Flow and sample. | Not reached in November; values are from 2019. |
| 6 | TLR-05 | Twin pipes, north pipe | 679498 | 4460370 | Resample both pipes, labeling each bottle at the pipe. | Confirms the bottle swap before the north pipe is used for sizing. |
| 6 | TLR-01 | Tillman No. 1 main drain (old tipple) | 678552 | 4460230 | Measure flow with a meter, ideally at spring high water; same for the other large sources. | November flow is a float estimate. |

**Sheet: Iron\_load\_by\_season**

| Iron load by season, for sizing the pilot |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each inventory row is one day. These are the same sites on the four CUCD rounds. Flow in gpm, total iron in lb/day. Blank = not measured or dry. No seasonal record exists for sites not listed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site\_ID | Name | CUCD station | 19 Mar 2019 gpm | 19 Mar 2019 lb/day | 12 Jun 2019 gpm | 12 Jun 2019 lb/day | 18 Sep 2019 gpm | 18 Sep 2019 lb/day | 11 Dec 2019 gpm | 11 Dec 2019 lb/day | Nov 2025 gpm | Nov 2025 lb/day |
| TLR-01 | Tillman No. 1 main drain (old tipple) | TR-01 | 756 | 319.9 | 536 | 276.4 | 292 | 169.2 | 496 | 259.3 | 494 | 243.5 |
| TLR-02 | Fan house seep | TR-02 | 28.7 | 5 | 20.1 | 4.2 | 11.7 | 2.9 | 18.9 | 4 | 21.1 | 4.7 |
| TLR-03 | Seep at toe of township road | TR-03 | 20 | 1.9 | 13.5 | 1.5 |   |   | 13.5 | 1.6 | 13 | 1.5 |
| TLR-04 | Twin pipes, south pipe | TR-04B | 57 | 63.6 | 40.1 | 52.3 | 21 | 32.8 | 36.9 | 50.3 | 34.9 | 49.5 |
| TLR-05 | Twin pipes, north pipe | TR-04A | 359 | 220.1 | 249 | 185 | 149 | 125.4 | 242 | 186.5 | 257 | 191.5 |
| TLR-06 | Walsh shaft | TR-10 | 283 | 195.3 | 209 | 180.6 | 114 | 114.8 | 209 | 179.6 | 190 | 162.1 |
| TLR-08 | Tillman No. 2 main heading | TR-05 | 637.3 | 231.4 | 444.3 | 186.4 | 264.8 | 130.5 | 421.9 | 183.6 | 478 | 218.3 |
| TLR-10 | Breakout below No. 2 Left Main | TR-06 | 65 | 18.8 | 44.9 | 15.2 | 24.3 | 9.8 | 44.5 | 15.2 | 46.9 | 15.5 |
| TLR-15 | Crissey, raw water at 12 in. inlet | TR-09 | 212 | 166.7 | 153 | 142.7 | 85 | 96.2 | 138 | 135.2 | 150 | 144.2 |
| TLR-18 | Bantel, clay tile | TR-19 | 65 | 25.2 | 46.5 | 21.3 | 24.5 | 13 | 43 | 20.3 | 43.5 | 19.1 |
| TLR-19 | Blough strip, toe drain | TR-20 | 37.6 | 1.5 | 29.2 | 1.4 | 15.5 | 0.8 | 25.7 | 1.2 | 27.3 | 1.3 |
| TLR-20 | Maple Ridge, caved main drift | TR-16 | 103 | 14.7 | 76 | 12.7 | 39.7 | 7.6 | 73 | 12.6 | 65.2 | 11.6 |
| TLR-21 | Maple Ridge, north seep | TR-17 | 57 | 10.6 | 42.6 | 9.6 | 22.4 | 6 | 40.7 | 9.2 |   |   |
| TLR-23 | Ott bank drain | TR-11 | 49.9 | 8 | 35.6 | 6.7 | 19.4 | 4.4 | 35.5 | 6.7 | 37 | 6.8 |
| TLR-24 | Yoder drift | TR-12 | 94 | 38.5 | 70 | 34.3 | 35.4 | 20.3 |   |   |   |   |
| TLR-26 | Haupt gob, seep at toe | TR-13 | 62.8 | 7.2 | 44.9 | 6.3 | 26.9 | 4.2 | 44.9 | 6.2 |   |   |
| TLR-28 | Shale Hollow, lower drift | TR-14 | 46 | 5.6 | 33.5 | 4.8 | 18.2 | 3.2 | 32.8 | 5 | 31.6 | 4.7 |
| TLR-29 | Shale Hollow, middle drift | TR-15 | 49.2 | 11.5 | 38.1 | 10.1 | 19.8 | 6.3 | 36.1 | 10 | 38.5 | 10.2 |
| TLR-13 + TLR-14 | Kissell, both drains together | TR-07 | 250 | 151.2 | 186 | 136.8 | 101 | 86.1 | 172 | 133.1 | 171 | 126.5 |

**Sheet: Workings**

| 1. Flows from field measurements (formulas are live) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Site\_ID | Name | Method | Volume (gal) or head (ft) | Time (s) | Formula result, gpm | Used, gpm |
| TLR-02 | Fan house seep | Pail or tub | 5 | 14.2 | 21.1268 | 21.1 |
| TLR-03 | Seep at toe of township road | Pail or tub | 5 | 23 | 13.0435 | 13 |
| TLR-05 | Twin pipes, north pipe | Pail or tub | 30 | 7 | 257.143 | 257 |
| TLR-04 | Twin pipes, south pipe | Pail or tub | 5 | 8.6 | 34.8837 | 34.9 |
| TLR-10 | Breakout below No. 2 Left Main | Pail or tub | 5 | 6.4 | 46.875 | 46.9 |
| TLR-13 | Kissell, lower drain | Pail or tub | 5 | 5 | 60 | 60 |
| TLR-14 | Kissell, upper drain | Pail or tub | 5 | 2.7 | 111.111 | 111 |
| TLR-18 | Bantel, clay tile | Pail or tub | 5 | 6.9 | 43.4783 | 43.5 |
| TLR-19 | Blough strip, toe drain | Pail or tub | 5 | 11 | 27.2727 | 27.3 |
| TLR-20 | Maple Ridge, caved main drift | Pail or tub | 5 | 4.6 | 65.2174 | 65.2 |
| TLR-23 | Ott bank drain | Pail or tub | 5 | 8.1 | 37.037 | 37 |
| TLR-28 | Shale Hollow, lower drift | Pail or tub | 5 | 9.5 | 31.5789 | 31.6 |
| TLR-29 | Shale Hollow, middle drift | Pail or tub | 5 | 7.8 | 38.4615 | 38.5 |
| TLR-31 | Seep below Ridge Road | Pail or tub | 5 | 31 | 9.6774 | 9.7 |
| TLR-08 | Tillman No. 2 main heading | 90 degree V-notch, Q = 2.49 H^2.48 cfs, x 448.83 | 0.71 |   | 477.971 | 478 |
| TLR-16 | Blough, lower heading | 90 degree V-notch, Q = 2.49 H^2.48 cfs, x 448.83 | 0.34 |   | 76.9749 | 77 |
| TLR-01 | Tillman No. 1 main drain (old tipple) | Float: 3.2 x 0.38 ft x 10 ft / mean time x 0.85 x 448.83 |   | 9.4 | 493.522 | 494 |
| Meter, totalizer and CUCD flows are used as reported; cfs x 448.83. Iron load, lb/day = gpm x mg/L x 0.01202. Lab results converted from ug/L. |   |   |   |   |   |   |
| 2. Twin pipes: why the two lab bottles were swapped back |   |   |   |   |   |   |
|   | Field pH | Field SC | Lab pH | Lab SC | Lab iron, mg/L | Lab net acidity |
| Bottle TR25-04, filled at north pipe | 6.3 | 1235 | 3.3 | 2050 | 118 | 393 |
| Bottle TR25-05, filled at south pipe | 3.2 | 2060 | 6.5 | 1240 | 62 | -59 |
| CUCD Dec 2019, north pipe | 6.2 | 1240 |   |   | 64.1 | -48 |
| CUCD Dec 2019, south pipe | 3.1 | 2050 |   |   | 113.5 | 385 |
| Every other bottle agrees with its field reading within 0.2 pH units and 10 uS/cm. Left as labeled, the north pipe would have shown 365 lb/day of acid water instead of 191.5 lb/day of alkaline water. |   |   |   |   |   |   |
| 3. GPS receiver on 6 November |   |   |   |   |   |   |
| CAM 31, published NAD 83 (UTM 17, m) | 678269.8 E | 4460114.2 N |   |   |   |   |
| CAM 31, same point in NAD 27, computed | 678251.6 E | 4459901.0 N |   |   |   |   |
| eTrex reading, 6 Nov | 678252 E | 4459900 N |   |   |   |   |
| Garmin readings, 4 and 12 Nov | 678270 E | 4460117 N, 4460115 N |   |   |   |   |
| The eTrex was showing NAD 27. All 6 November positions were converted (+18 m E, +213 m N). Afterward they fall within 4 m of CUCD stations at Crissey inlet and outlet and both Shale Hollow drifts. The Haupt number typed into the unit was NAD 83, so it led to a point about 214 m north of the plotted … |   |   |   |   |   |   |
| 4. Walsh folio mine coordinates |   |   |   |   |   |   |
| Monument | Miss with M-4 left out of the fit, ft (N, E) |   |   |   |   |   |
| M-1 | +0.0, +0.2 |   |   |   |   |   |
| M-2 | +0.1, +0.1 |   |   |   |   |   |
| M-3 | -0.4, -0.6 |   |   |   |   |   |
| M-4 | +157.3, -141.9 |   |   |   |   |   |
| M-5 | +0.3, +0.3 |   |   |   |   |   |
| Rotation 31.39 degrees, scale 0.99991, then State Plane NAD 27 to NAD 83. Check: six folio openings that can be found on the ground today land within 2.5 m of their GPS positions. With M-4 left in, the fit is off by up to 150 ft. |   |   |   |   |   |   |
| 5. Other checks |   |   |   |   |   |   |
| 1971 positions: inches scaled from the sheet corner at 1:24,000 (1 in = 2,000 ft), NAD 27 converted to NAD 83. Against surveyed points most miss by 5 to 35 m; Bantel misses by 85 m and Left Main by 115 m. Those two were matched on description and elevation. |   |   |   |   |   |   |
| Conversion NAD 27 to NAD 83 uses the national three-parameter shift. The finer NADCON grid was not available; the two differ here by an estimated 7 m or less (the plotted Haupt and Upper Branch numbers in the field notes are 7 m from the ones computed here). This affects only map-scaled positions … |   |   |   |   |   |   |
| CUCD "mineral acidity" is not net acidity. Alkalinity was subtracted for the three rows that use 2019 chemistry (TLR-21, TLR-24, TLR-26). Lab "acidity, hot" for 2025 is already net and was used as reported. |   |   |   |   |   |   |
| All 1971 iron loads recompute from flow and iron to within 1 lb/day. |   |   |   |   |   |   |
| Haupt drift: in March, June and September 2019 the iron carried by North Branch at its mouth (49, 44, 27 lb/day) was slightly below the sum of Ott, Yoder and Haupt gob (54, 47, 29). It shows no sign of another 69 lb/day, but iron settles out on the way down, so this does not prove the drift has … |   |   |   |   |   |   |

**Sheet: Notes**

| Count by status |   |
|---|---|
| Status | Rows |
| Active | 22 |
| Inactive, sealed | 1 |
| Inactive, dry | 3 |
| Unverified | 5 |
| Total | 31 |
| Iron load, active sites, lb/day | 1288.1 |
| Source codes |   |
| SL-n | Operation Scarlift SL-188, source number, field work 1971 |
| PA-3307-nn | State abandoned mine land list, December 2025 extract |
| TR-nn | Cambria Uplands Conservation District (CUCD), 2019 |
| TR25-nn | CGOR sample, November 2025, field notes and lab (L25-6410, 6447, 6531) |
| AR date time | CGOR field book 7 stop with no sample |
| F12 | Walsh Coal map folio 12, condition June 1966 |
| Ortho TLR07 | Air photo tile, 9 April 2024 |
| How the standard was applied |   |
| Positions are NAD 83. CUCD GPS was preferred to handheld GPS, handheld to the folio or a scaled map. Accuracy figures are realistic estimates, not instrument claims. |   |
| Stream\_mile is measured along the GIS hydro line from the mouth of the receiving stream to the point nearest the site. Site numbers follow that order; the twin pipes are level with each other and the south pipe comes first by a few feet. |   |
| Status "Active" needs someone to have seen it flowing on the ground in 2019 or later. The air photo seep is therefore Unverified. |   |
| Elevations are from the Walsh folio where given, otherwise the 1971 altimeter (good to 10 ft). Neither source states its vertical datum. |   |
| Fe\_load is given for active sites only, as the standard requires. Crissey is the raw load before treatment. |   |
| Inactive and unverified rows carry 1966 or 1971 figures. They are history, not current conditions. |   |
