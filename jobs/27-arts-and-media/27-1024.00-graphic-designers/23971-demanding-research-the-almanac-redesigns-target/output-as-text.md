# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2028\_almanac\_audience\_figures.xlsx

[Open the file](output/2028_almanac_audience_figures.xlsx) · Excel workbook, 195 KB

**Sheet: Read me**

| 2028 Snow's Coastal Almanac: audience research, figures |   |
|---|---|
| Work order HS-2611-047. Goes with the audience report and the audience sheet. |   |
| What this is | The figures behind the report and the one-page sheet. "Report figures" lists every number used, with the page it is on and a link to the cell it comes from. |
| How to check one | Find the number in Report figures, follow the link in column E, and look at the formula. Almost every figure runs back by formula to the survey rows or to typed-in source numbers. |
| Yellow cells | Typed in from a source file, or an assumption. Everything else is a formula. |
| Sources | reader\_survey\_2026\_responses.csv, almanac\_sales\_2022-2026.xlsx, customer log October 2025 to October 2026, counter\_notes.xlsx, Ethan's email of 12 November 2026, the participation report extract (pages 14 and 15), and The next reader (4 November 2026). |
| Survey rows left out | Three test rows, 15 people who stopped before question 7, and, for reader figures, 94 people with no 2026 almanac. Some rows have identical tick-box answers but different times. They were kept, because short answer sets match by chance. |
| Weighting | Each reader counts for the 2026 net copies sold through their channel, divided by the number of readers who answered from that channel. See Weights. Twelve readers did not know where their copy came from, so they have no weight. |
| Judgment calls | Cancellation reasons, missing-print types and counter questions were sorted by reading each note. Every row is listed so you can disagree with it and change it. The counts will follow. |
| Estimates | Revenue shares assume online sellers buy at 45% off, which is not in the sales file. The 95% ranges in How firm are typed in from a resampling run. Tide port and current station counts are worked out from the page counts. |
| Two figures that differ | The proposal says 43% of till scans are under 40. That is right without the people who stopped early. With them it is 42%. |
| Keep in the house | The Paddlers sheet uses a report licensed to us for one site. The Survey data sheet holds readers' own comments. The workbook should not go to freelancers. |

**Sheet: Report figures**

| Every figure in the report and on the sheet, and where it comes from |   |   |   |   |
|---|---|---|---|---|
| Column C is live: it reads the working sheet named in column E. Page numbers are report pages; "S" is the audience sheet. |   |   |   |   |
| Page | Figure, as the report uses it | Value | Printed as | Working sheet and cell |
| 1, 2, S | Copies read mostly aboard, weighted | 0.5643 | 56%; sheet: "more than half" | Who reads where, E6 |
| 1 | Copies read mostly aboard | 23147.6 | about 23,100 | Who reads where, F6 |
| 1 | All net copies, 2026 edition | 41020 | 41,020 | Sales, F18 |
| 1, 2, S | Readers aboard who read it in the dark or poor light | 0.806 | 81%, four in five | Who reads where, E13 |
| 1 | Readers aboard who mostly use red light | 0.5663 | more than half | Who reads where, E14 |
| 1 | Copies given as a present | 0.2424 | 24% | Who reads where, E50 |
| 1 | Copies given as a present | 9942.53 | about 9,900 | Who reads where, F50 |
| 1, 2 | Copies read mostly at home or ashore | 0.3341 | 33% | Who reads where, E7 |
| 1 | Copies read mostly at home or ashore | 13703.2 | about 13,700 | Who reads where, F7 |
| 1 | Presents whose reader is at home | 5309.63 | 5,300 | Who reads where, F53 |
| 1 | Copies used by paddlers under 40 | 0.0276 | 3% | Who reads where, E43 |
| 1 | Copies used by paddlers under 40 | 1134.04 | about 1,100 | Who reads where, F43 |
| 1, 9 | Paddlers under 40 on tidal water 10 times or more | 9970.4 | roughly 10,000 | Paddlers, B12 |
| 2 | Survey answers from direct customers | 0.5828 | 58% | Weights, B26 |
| 2 | Direct customers, share of copies sold | 0.2001 | 20% | Sales, I14 |
| 2 | Aboard, raw answers | 0.399 | 40% | Who reads where, D6 |
| 2 | At home, raw answers | 0.5281 | 53% | Who reads where, D7 |
| 2 | Beach or pier, weighted | 0.0622 | with car or truck, 10% | Who reads where, E8 |
| 2 | Car or truck, weighted | 0.0394 | with beach, 10% | Who reads where, E9 |
| 2 | Beach or pier readers who use it in the dark | 0.6127 | about six in ten | Who reads where, E19 |
| 2 | Car or truck readers who use it in the dark | 0.5592 | about six in ten | Who reads where, E20 |
| 2 | Readers aboard under 40 | 0.2481 | 25% | Who reads where, E26 |
| 2 | Readers aboard 40 to 59 | 0.412 | 41% | Who reads where, E27 |
| 2 | Readers aboard 60 or over | 0.34 | 34% | Who reads where, E28 |
| 2 | Readers aboard in powerboats under 26 ft | 0.218 | with larger powerboats, 40% | Who reads where, E44 |
| 2 | Readers aboard in powerboats 26 ft or over | 0.1867 | with smaller powerboats, 40% | Who reads where, E45 |
| 2 | Readers aboard in working boats | 0.2866 | 29% | Who reads where, E47 |
| 2 | Readers aboard in sailboats | 0.2243 | 22% | Who reads where, E46 |
| 2 | Readers at home who read it in the dark | 0.0911 | 9% | Who reads where, E18 |
| 2 | Readers at home 60 or over | 0.7202 | 72% | Who reads where, E31 |
| 2, 3, 7 | Readers aboard who used the current tables | 0.7399 | 74% | Section use, C6 |
| 2, 7 | Readers at home who used the current tables | 0.2715 | 27% | Section use, D6 |
| 2, 5, 7 | Readers aboard who used the articles | 0.1231 | 12% | Section use, C15 |
| 2, 5, 7 | Readers at home who used the articles | 0.5768 | 58% | Section use, D15 |
| 2, 4 | Readers aboard who use glasses or a magnifier | 0.4527 | 45% | Who reads where, E74 |
| 2 | Readers at home who use glasses or a magnifier | 0.7909 | 79% | Who reads where, E75 |
| 2 | Copies aboard given as a present (see Who reads where, presents used aboard / copies aboard) | 3172.7 | 14% of 23,100 | Who reads where, F54 |
| 2 | Copies at home given as a present | 0.3875 | 39% | Who reads where, E55 |
| 2 | Aboard, reply cards only | 0.5546 | 55% | Who reads where, G6 |
| 2 | Aboard, bulk left out | 0.5035 | 50% | How firm, D5 |
| 2 | Aboard, by revenue | 0.5155 | 52% | How firm, E5 |
| 2 | Aboard, 95% range, low | 0.52 | 52% | How firm, G5 |
| 2 | Aboard, 95% range, high | 0.61 | 61% | How firm, H5 |
| 2 | At home, by revenue (highest weighted version) | 0.3923 | 39% | How firm, E6 |
| 2 | Bulk, share of copies | 0.1499 | 15% | Sales, I17 |
| 2, 11 | Bulk answers | 22 | 22 | Weights, D9 |
| 3 | Paddlers under 40 mainly on tidal water | 90640 | 90,600 | Paddlers, B11 |
| 3 | and who use anything printed | 1495.56 | 1,500 | Paddlers, B13 |
| 3 | Same sum for paddlers 40 to 59 | 5019.17 | about 5,000 | Paddlers, C13 |
| 3 | Copies aboard that came from a marine dealer | 0.5167 | 52% | Who reads where, E58 |
| 3 | Copies aboard supplied by employer, marina or club | 0.2415 | 24% | Who reads where, E57 |
| 3 | Own-use buyers watched | 27 | 27 | Counter, B5 |
| 3 | who bought it | 25 | 25 | Counter, B6 |
| 3 | median seconds with the book | 20 | 20 | Counter, B14 |
| 3 | who asked for it by color | 11 | eleven | Counter, B8 |
| 3, 7 | Readers aboard who used the tide tables | 0.9484 | 95% | Section use, C5 |
| 3, 7 | Readers aboard who used the current diagrams | 0.6144 | 61% | Section use, C7 |

… (67 more rows in the original file)

**Sheet: Sales**

| Net copies sold by channel, 2022 to 2026 editions |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shipped and returned are from almanac\_sales\_2022-2026.xlsx. Yellow cells are typed in from the source; everything else is a formula. |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | 2022 shipped | 2023 shipped | 2024 shipped | 2025 shipped | 2026 shipped | 2022 returned | 2023 returned | 2024 returned | 2025 returned | 2026 returned |   |   |
| Marine dealers &amp; chandleries | 19374 | 19713 | 19673 | 19901 | 19672 | 2164 | 2233 | 2283 | 2181 | 2032 |   |   |
| Direct (standing orders, web, phone) | 11624 | 10757 | 9911 | 9065 | 8306 | 144 | 137 | 121 | 105 | 96 |   |   |
| Bookstores, gift &amp; museum shops | 7595 | 7461 | 7996 | 7837 | 7874 | 2575 | 2351 | 2736 | 2597 | 2544 |   |   |
| Online marketplace | 2467 | 2850 | 3234 | 3641 | 3939 | 157 | 170 | 184 | 221 | 249 |   |   |
| Clubs, fleets &amp; companies (bulk) | 4620 | 4980 | 5410 | 5790 | 6150 | 0 | 0 | 0 | 0 | 0 |   |   |
| Net sold | 2022 | 2023 | 2024 | 2025 | 2026 | Change, copies | Change, % | Share of 2026 |   |   |   |   |
| Marine dealers &amp; chandleries | 17210 | 17480 | 17390 | 17720 | 17640 | 430 | 0.025 | 0.43 |   |   |   |   |
| Direct (standing orders, web, phone) | 11480 | 10620 | 9790 | 8960 | 8210 | -3270 | -0.2848 | 0.2001 |   |   |   |   |
| Bookstores, gift &amp; museum shops | 5020 | 5110 | 5260 | 5240 | 5330 | 310 | 0.0618 | 0.1299 |   |   |   |   |
| Online marketplace | 2310 | 2680 | 3050 | 3420 | 3690 | 1380 | 0.5974 | 0.09 |   |   |   |   |
| Clubs, fleets &amp; companies (bulk) | 4620 | 4980 | 5410 | 5790 | 6150 | 1530 | 0.3312 | 0.1499 |   |   |   |   |
| All channels | 40640 | 40870 | 40900 | 41130 | 41020 | 380 | 0.0094 | 1 |   |   |   |   |
| Standing orders, 2026 edition (Notes tab of the source) | 5940 |   |   |   |   |   |   |   |   |   |   |   |
| Standing orders as a share of all net copies | 0.1448 |   |   |   |   |   |   |   |   |   |   |   |
| One-off direct orders, 2026 edition | 2270 |   |   |   |   |   |   |   |   |   |   |   |
| Check: standing + one-off = direct net sold | OK |   |   |   |   |   |   |   |   |   |   |   |
| What the channels are worth, 2026 edition (estimate, before postage and costs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Net copies | Discount off \$19.95 | Net per copy | Revenue | Share |   |   |   |   |   |   |   |
| Marine dealers &amp; chandleries | 17640 | 0.45 | 10.9725 | 193555 | 0.3739 |   |   |   |   |   |   |   |
| Direct (standing orders, web, phone) | 8210 | 0 | 19.95 | 163790 | 0.3164 |   |   |   |   |   |   |   |
| Bookstores, gift &amp; museum shops | 5330 | 0.45 | 10.9725 | 58483.4 | 0.113 |   |   |   |   |   |   |   |
| Online marketplace | 3690 | 0.45 | 10.9725 | 40488.5 | 0.0782 |   |   |   |   |   |   |   |
| Clubs, fleets &amp; companies (bulk) | 6150 | 0.5 | 9.975 | 61346.2 | 0.1185 |   |   |   |   |   |   |   |
| All channels | 41020 |   |   | 517663 |   |   |   |   |   |   |   |   |
| Standing orders alone, at cover price | 5940 |   | 19.95 | 118503 | 0.2289 |   |   |   |   |   |   |   |
| Online terms are not in the sales file. 45% is an assumption, the same as dealers. Christian to correct. |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the bulk copies go, 2026 edition |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Type in source | Copies | Grouped as |   |   |   |   |   |   |   |   |   |
| Broad Sound Pilots | Pilot boats | 120 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Buzzards Bay Marine Services | Tug &amp; barge | 240 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Cape Ann Lobster Co-operative | Fishermen's co-op | 540 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Castle Island Ferry Co. | Passenger ferry | 260 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Danvers River Marina | Marina | 180 | Clubs, marinas, moorings |   |   |   |   |   |   |   |   |   |
| Dorchester Bay Sailing School | Sailing school | 420 | Sailing school |   |   |   |   |   |   |   |   |   |
| Fairhaven Draggers Supply | Fishing fleet | 380 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Falmouth Inner Harbor Slips | Marina | 145 | Clubs, marinas, moorings |   |   |   |   |   |   |   |   |   |
| Gloucester Deliveries LLC | Yacht delivery | 70 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Graves Light Towing | Tug &amp; barge | 310 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Harbor Islands Water Taxi | Launch operator | 105 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Marblehead Neck Sailing Club | Yacht club | 380 | Clubs, marinas, moorings |   |   |   |   |   |   |   |   |   |
| Merrimack Mouth Towboats | Towing &amp; salvage | 110 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Monomoy Charter Skippers | Charter association | 275 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Nahant Marine Science Station | Research station | 45 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Nantasket Launch Service | Launch operator | 185 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Pemberton Harbor Patrol | Harbormaster | 60 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Plum Cove Marine Insurance | Insurance agency | 450 | Client gifts |   |   |   |   |   |   |   |   |   |
| Point Judith Workboats | Crew boats | 170 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Quincy Bay Marina | Marina | 290 | Clubs, marinas, moorings |   |   |   |   |   |   |   |   |   |
| Scituate Moorings Assoc. | Mooring association | 310 | Clubs, marinas, moorings |   |   |   |   |   |   |   |   |   |
| Seaport Marine Finance | Lender | 160 | Client gifts |   |   |   |   |   |   |   |   |   |
| South Shore Lobster Association | Fishermen's co-op | 460 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Vineyard Passage Charters | Charter fleet | 95 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Winthrop Yacht Yard | Boatyard | 150 | Working boats and crews |   |   |   |   |   |   |   |   |   |
| Wollaston Boat Club | Yacht club | 240 | Clubs, marinas, moorings |   |   |   |   |   |   |   |   |   |
| Working boats and crews |   | 3575 | 0.5813 |   |   |   |   |   |   |   |   |   |
| Clubs, marinas, moorings |   | 1545 | 0.2512 |   |   |   |   |   |   |   |   |   |
| Sailing school |   | 420 | 0.0683 |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Weights**

| How survey answers are turned into copies |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each usable answer stands for the copies its channel sold, divided by the answers that channel gave. |   |   |   |   |   |   |
| Where the copy came from (Q5) | Code | Net copies 2026 | Usable answers | Copies per answer | Reply-card answers | Copies per card answer |
| Marine dealers &amp; chandleries | 1 | 17640 | 146 | 120.822 | 50 | 352.8 |
| Direct (standing orders, web, phone) | 2 | 8210 | 352 | 23.3239 | 46 | 178.478 |
| Bookstores, gift &amp; museum shops | 3 | 5330 | 40 | 133.25 | 36 | 148.056 |
| Online marketplace | 4 | 3690 | 44 | 83.8636 | 33 | 111.818 |
| Clubs, fleets &amp; companies (bulk) | 5 | 6150 | 22 | 279.546 | 16 | 384.375 |
| Total |   | 41020 | 604 |   | 181 |   |
| All rows in the file | 728 |   |   |   |   |   |
| less test rows | 3 |   |   |   |   |   |
| Real responses | 725 |   |   |   |   |   |
| of which have no 2026 almanac (Q1 = No) | 94 |   |   |   |   |   |
| of which have one but stopped before Q7 (partial) | 15 |   |   |   |   |   |
| Usable readers | 616 |   |   |   |   |   |
| less source of copy not known (Q5 = 6), no weight possible | 12 |   |   |   |   |   |
| Readers in the weighted figures | 604 |   |   |   |   |   |
| Check against the table above | OK |   |   |   |   |   |
| Real responses by route: newsletter link (E) | 336 |   |   |   |   |   |
| Real responses by route: bound-in card (C) | 193 |   |   |   |   |   |
| Real responses by route: till QR code (Q) | 196 |   |   |   |   |   |
| Direct share of usable answers with a known source | 0.5828 |   |   |   |   |   |
| Why weight. More than half the replies came through the newsletter, which only direct customers get. Direct customers are one copy in five. Unweighted, the survey describes the standing-order list, not the readership. |   |   |   |   |   |   |
| What weighting cannot fix. People chose to answer. Within a channel, keen readers will have answered more than others. Bulk copies rest on a small number of answers, and each stands for about 280 copies. Copies are not people: some boats share one, some readers wear out two. |   |   |   |   |   |   |

**Sheet: Who reads where**

| Who the readers are: raw, weighted to copies sold, and reply cards only |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Base: 604 readers with a 2026 almanac and a known source, unless the row says otherwise. "Aboard" = Q8 codes 2 and 3 (chart table, cabin, helm, cockpit, deck). |   |   |   |   |   |   |
| Measure | Answers | Out of | Raw % | Weighted % | Copies (weighted) | Reply cards only, weighted % |
| Where they most often have it open (Q8) |   |   |   |   |   |   |
| Aboard | 241 | 604 | 0.399 | 0.5643 | 23147.6 | 0.5546 |
| At home or ashore | 319 | 604 | 0.5281 | 0.3341 | 13703.2 | 0.3321 |
| Beach, pier or rocks | 28 | 604 | 0.0464 | 0.0622 | 2553.35 | 0.074 |
| Car or truck | 16 | 604 | 0.0265 | 0.0394 | 1615.86 | 0.0392 |
| Light (Q9, Q10) |   |   |   |   |   |   |
| Aboard and reads it in the dark often or sometimes, share of all | 189 | 604 | 0.3129 | 0.4548 | 18656.9 | 0.4258 |
| Readers aboard: in the dark often or sometimes | 189 | 241 | 0.7842 | 0.806 | 18656.9 | 0.7678 |
| Readers aboard: mostly by red light | 122 | 241 | 0.5062 | 0.5663 | 13108.8 | 0.4901 |
| Readers aboard in the dark: mostly by red light | 116 | 189 | 0.6138 | 0.6565 | 12248.9 | 0.5858 |
| All readers: mostly by red light | 125 | 604 | 0.207 | 0.3251 | 13336.8 | 0.2831 |
| Aboard and by red light, share of all | 122 | 604 | 0.202 | 0.3196 | 13108.8 | 0.2718 |
| Readers at home: in the dark often or sometimes | 29 | 319 | 0.0909 | 0.0911 | 1248 | 0.077 |
| Beach or pier readers: in the dark often or sometimes | 18 | 28 | 0.6429 | 0.6127 | 1564.33 | 0.5933 |
| Car or truck readers: in the dark often or sometimes | 10 | 16 | 0.625 | 0.5592 | 903.623 | 0.4726 |
| Age (Q2) |   |   |   |   |   |   |
| All readers: Under 40 | 61 | 604 | 0.101 | 0.171 | 7015.62 | 0.1165 |
| All readers: 40 to 59 | 168 | 604 | 0.2781 | 0.3498 | 14349.9 | 0.317 |
| All readers: 60 and over | 375 | 604 | 0.6209 | 0.4791 | 19654.4 | 0.5665 |
| Readers aboard: Under 40 | 44 | 241 | 0.1826 | 0.2481 | 5742.58 | 0.1781 |
| Readers aboard: 40 to 59 | 89 | 241 | 0.3693 | 0.412 | 9535.8 | 0.3412 |
| Readers aboard: 60 and over | 108 | 241 | 0.4481 | 0.34 | 7869.16 | 0.4807 |
| Readers at home: Under 40 | 12 | 319 | 0.0376 | 0.0577 | 790.958 | 0.0344 |
| Readers at home: 40 to 59 | 60 | 319 | 0.1881 | 0.2221 | 3042.9 | 0.2493 |
| Readers at home: 60 and over | 247 | 319 | 0.7743 | 0.7202 | 9869.38 | 0.7163 |
| Readers under 40: use it aboard | 44 | 61 | 0.7213 | 0.8185 | 5742.58 | 0.8475 |
| Readers under 40: in the dark often or sometimes | 38 | 61 | 0.623 | 0.6631 | 4651.77 | 0.578 |
| Boat (Q4) |   |   |   |   |   |   |
| Powerboat under 26 ft | 113 | 604 | 0.1871 | 0.2128 | 8727.08 | 0.2155 |
| Powerboat 26 ft or over | 104 | 604 | 0.1722 | 0.1711 | 7019.73 | 0.1676 |
| Sailboat | 187 | 604 | 0.3096 | 0.2471 | 10137.4 | 0.2523 |
| Working or commercial vessel | 46 | 604 | 0.0762 | 0.1617 | 6633.54 | 0.1457 |
| Kayak, canoe or paddleboard | 25 | 604 | 0.0414 | 0.0567 | 2324.75 | 0.0606 |
| No boat, fish, clam or walk the shore | 50 | 604 | 0.0828 | 0.0831 | 3407.4 | 0.0868 |
| No longer go out | 79 | 604 | 0.1308 | 0.0675 | 2770.11 | 0.0715 |
| Kayak, canoe or paddleboard, and under 40 | 10 | 604 | 0.0166 | 0.0276 | 1134.04 | 0.0212 |
| Readers aboard: powerboat under 26 ft | 56 | 241 | 0.2324 | 0.218 | 5046.45 | 0.2194 |
| Readers aboard: powerboat 26 ft or over | 52 | 241 | 0.2158 | 0.1867 | 4321.1 | 0.1811 |
| Readers aboard: sailboat | 70 | 241 | 0.2905 | 0.2243 | 5191.2 | 0.261 |
| Readers aboard: working or commercial vessel | 46 | 241 | 0.1909 | 0.2866 | 6633.54 | 0.2628 |
| How the copy was chosen (Q6) and where it came from (Q5) |   |   |   |   |   |   |
| Given as a present, all readers | 166 | 604 | 0.2748 | 0.2424 | 9942.53 | 0.2388 |
| Chose it themselves, all readers | 416 | 604 | 0.6887 | 0.6077 | 24927.5 | 0.6113 |
| Supplied by club, marina or employer, all readers | 22 | 604 | 0.0364 | 0.1499 | 6150 | 0.1499 |
| Presents: reader mostly at home | 110 | 166 | 0.6627 | 0.534 | 5309.63 | 0.5362 |
| Presents: reader mostly aboard | 42 | 166 | 0.253 | 0.3191 | 3172.7 | 0.3142 |
| Readers at home: given as a present | 110 | 319 | 0.3448 | 0.3875 | 5309.63 | 0.3854 |
| Readers aboard: chose it themselves | 179 | 241 | 0.7427 | 0.6214 | 14383.9 | 0.6282 |
| Readers aboard: supplied | 20 | 241 | 0.083 | 0.2415 | 5590.91 | 0.2366 |
| Readers aboard: copy came from marine dealer | 99 | 241 | 0.4108 | 0.5167 | 11961.4 | 0.5273 |
| Readers aboard: copy came from direct | 88 | 241 | 0.3651 | 0.0887 | 2052.5 | 0.0941 |
| Readers aboard: copy came from bookstore, gift or museum shop | 14 | 241 | 0.0581 | 0.0806 | 1865.5 | 0.0781 |
| Readers aboard: copy came from online | 20 | 241 | 0.083 | 0.0725 | 1677.27 | 0.0639 |
| Readers aboard: copy came from bulk | 20 | 241 | 0.083 | 0.2415 | 5590.91 | 0.2366 |
| Copies from marine dealer: used aboard | 99 | 146 | 0.6781 | 0.6781 | 11961.4 | 0.68 |
| Copies from direct: used aboard | 88 | 352 | 0.25 | 0.25 | 2052.5 | 0.2609 |
| Copies from bookstore, gift or museum shop: used aboard | 14 | 40 | 0.35 | 0.35 | 1865.5 | 0.3333 |

… (14 more rows in the original file)

**Sheet: Section use**

| Which parts were used in the last month (Q11) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Weighted % of readers in each group who ticked the section. Pages are from Ethan's email of 12 November 2026. |   |   |   |   |   |   |
| Section | Pages now | Aboard % | At home % | All readers % | Aboard, answers | At home, answers |
| Daily tide tables | 72 | 0.9484 | 0.9075 | 0.935 | 228 | 296 |
| Daily current tables | 40 | 0.7399 | 0.2715 | 0.5521 | 159 | 77 |
| Current diagrams | 24 | 0.6144 | 0.1961 | 0.4448 | 141 | 64 |
| Tide and current differences | 14 | 0.498 | 0.1237 | 0.3368 | 118 | 43 |
| Lights, buoys and fog signals | 18 | 0.4876 | 0.1474 | 0.3497 | 105 | 37 |
| Navigation rules and signals | 16 | 0.1505 | 0.1248 | 0.1439 | 26 | 42 |
| Distress, emergency, first aid | 6 | 0.0396 | 0.0428 | 0.0428 | 9 | 10 |
| Sun and moon | 8 | 0.3688 | 0.4686 | 0.4079 | 99 | 152 |
| Distance and speed tables | 12 | 0.0897 | 0.0894 | 0.081 | 20 | 29 |
| Ferry, bridge and museum listings | 10 | 0.0488 | 0.0535 | 0.0487 | 15 | 22 |
| Articles and stories | 30 | 0.1231 | 0.5768 | 0.2839 | 49 | 214 |
| Base, answers |   |   |   |   | 241 | 319 |
| Home readers who use the articles, copies |   | 7904.18 |   |   |   |   |
| Direct copies whose reader is at home: use the articles |   | 0.7233 |   |   |   |   |
| Use in the last month undercounts anything carried for an emergency or because the law requires it. Distress pages and the Rules are not judged on these figures. |   |   |   |   |   |   |

**Sheet: How firm**

| How firm are the main figures? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Four ways of working out the same shares. The order of the groups does not change in any of the weighted versions. |   |   |   |   |   |   |   |
| Share of copies | Used here: weighted, all answers | Weighted, reply cards only | Weighted, bulk left out | Weighted by revenue, not copies | Raw, unweighted | 95% range on "used here", low | 95% range, high |
| Aboard | 0.5643 | 0.5546 | 0.5035 | 0.5155 | 0.399 | 0.52 | 0.61 |
| At home or ashore | 0.3341 | 0.3321 | 0.385 | 0.3923 | 0.5281 | 0.3 | 0.37 |
| Aboard and in the dark | 0.4548 | 0.4258 | 0.3907 | 0.4133 | 0.3129 | 0.41 | 0.5 |
| Aboard and by red light | 0.3196 | 0.2718 | 0.2557 | 0.2851 | 0.202 | 0.27 | 0.37 |
| Given as a present | 0.2424 | 0.2388 | 0.2851 | 0.252 | 0.2748 | 0.21 | 0.28 |
| Reader under 40 | 0.171 | 0.1165 | 0.1371 | 0.1497 | 0.101 | 0.13 | 0.22 |
| Paddler under 40 | 0.0276 | 0.0212 | 0.0245 | 0.0239 | 0.0166 | 0.01 | 0.05 |
| The 95% ranges were worked out by resampling answers within each channel 2,000 times and are typed in. They cover chance only. They do not cover who chose to answer. |   |   |   |   |   |   |   |
| Bulk rests on 22 answers and the question paper says one person usually filled it in. With bulk left out entirely, aboard is still the largest group. |   |   |   |   |   |   |   |

**Sheet: Page budget**

| The page budget for 2028 |   |   |   |   |   |
|---|---|---|---|---|---|
| Page counts and prices from Ethan's email of 12 November 2026. Change column D and the checks recalculate. |   |   |   |   |   |
| Section | Pages now | Used aboard % | Change | Pages 2028 | What changes |
| Daily tide tables | 72 | 0.9484 | 36 | 108 | 6 pt to 7.5 pt, two months to a page |
| Daily current tables | 40 | 0.7399 | 20 | 60 | 6 pt to 7.5 pt, two months to a page |
| Current diagrams | 24 | 0.6144 | 0 | 24 | Same pages |
| Tide and current differences | 14 | 0.498 | 0 | 14 | Same pages |
| Lights, buoys and fog signals | 18 | 0.4876 | 0 | 18 | Same pages |
| Navigation rules and signals | 16 | 0.1505 | 0 | 16 | Same pages |
| Distress, emergency, first aid | 6 | 0.0396 | 0 | 6 | Same pages |
| Sun and moon | 8 | 0.3688 | 0 | 8 | Same pages |
| Distance and speed tables | 12 | 0.0897 | -12 | 0 | Dropped |
| Ferry, bridge and museum listings | 10 | 0.0488 | -10 | 0 | Dropped |
| Articles and stories | 30 | 0.1231 | -18 | 12 | Cut to the 12 pages in the sponsor's contract |
| Advertising | 18 |   | 0 | 18 | Sold through 2028 at 18 pages |
| Title, contents, index | 4 |   | 0 | 4 | Has to stay at 4 |
| Total | 272 |   | 16 | 288 |   |
| 288 pages or fewer | OK |   |   |   |   |
| Divides into 16s | OK |   |   |   |   |
| Articles at least 12 pages | OK |   |   |   |   |
| Advertising 18 pages | OK |   |   |   |   |
| Title, contents, index 4 pages | OK |   |   |   |   |
| Pages left over at 288 | 0 |   |   |   |   |
| The choices that were looked at |   |   |   |   |   |
| Choice | Extra pages | Less: going from 272 to 288 | Must be cut | Available from articles, distances and listings | Short by |
| A. Tides and currents at 7.5 pt (recommended) | 56 | 16 | 40 | 40 | 0 |
| B. Tides, currents and differences | 62 | 16 | 46 | 40 | 6 |
| C. Everything legible: B plus the lights list | 70 | 16 | 54 | 40 | 14 |
| D. A plus larger current diagrams | 68 | 16 | 52 | 40 | 12 |
| E. Getting started, plus tides and currents | 72 | 16 | 56 | 40 | 16 |
| F. Tides only, currents stay at 6 pt | 36 | 16 | 20 | 40 | 0 |
| Most that articles, distances and listings can give up | 40 |   |   |   |   |
| What one station costs |   |   |   |   |   |
| Table | Pages now | Pages per station at three months to a page | Stations (worked out) | Pages per station at two months to a page | Pages after |
| Tide ports | 72 | 4 | 18 | 6 | 108 |
| Current stations | 40 | 4 | 10 | 6 | 60 |
| Station counts are worked out from the page counts, not given to us. They match Ethan's prices: 18 ports x 6 pages = 108, 10 stations x 6 pages = 60. Dropping one port would free the 6 pages the differences need. Nobody has asked which ports are used. |   |   |   |   |   |

**Sheet: Missing print**

| The missing-print tickets, sorted by what was missing |   |   |   |   |   |
|---|---|---|---|---|---|
| All 27 tickets coded PRT. "Prints in red" is from Ethan's email: slack water times, tides below zero, Sunday dates, caution boxes, daylight time bar. |   |   |   |   |   |
| What was missing | Tickets | Prints in red now? |   |   |   |
| Slack water times | 7 | Yes |   |   |   |
| Caution box | 3 | Yes |   |   |   |
| Tides below zero | 2 | Yes |   |   |   |
| Sunday dates | 2 | Yes |   |   |   |
| Daylight time bar | 1 | Yes |   |   |   |
| Current figures, item not named | 4 | Not stated; slack is one column in three |   |   |   |
| Nothing named | 2 | Not stated |   |   |   |
| Physical damage or binding | 6 | Not missing print |   |   |   |
| Total | 27 |   |   |   |   |
| Missing-print tickets (total less damage) | 21 |   |   |   |   |
| of which name something that prints in red | 15 |   |   |   |   |
| of which name something that prints in black | 0 |   |   |   |   |
| of which mention dark, night, or the print being there in good light | 9 |   |   |   |   |
| Ticket | Date | What was missing | Points to light? | Why | Note in the log |
| T-3010 | 2025-10-27 | Physical damage or binding |   |   | Smudged across the Portland page, looks like a thumb. Replacement sent. |
| T-3091 | 2025-12-17 | Slack water times |   |   | Slack times not printed in the Race tables, Feb to April. Other figures fine. Sent replacement. |
| T-3104 | 2025-12-22 | Caution box |   |   | Caution box under the Canal page is empty, frame and no words. Sent replacement. |
| T-3105 | 2025-12-22 | Physical damage or binding |   |   | Spine split in first month. Replacement sent. |
| T-3128 | 2026-01-09 | Caution box |   | Same fault in the replacement | Rang back about T-3104. Replacement copy has the same fault. Sent a second from a different carton. |
| T-3144 | 2026-02-02 | Sunday dates |   |   | Says some days in the tide tables have no number against them, about one a week. Replacement sent. |
| T-3162 | 2026-02-10 | Tides below zero |   |   | Low waters below zero are missing on the Boston pages. Replacement sent. |
| T-3188 | 2026-03-16 | Current figures, item not named | Yes | About 2 a.m., under way | Half the columns blank on Hell Gate. Noticed on the way to Port Jefferson around 2 a.m. Replacement sent. |
| T-3193 | 2026-03-17 | Nothing named | Yes | "Looked again at breakfast and it's all there" | Called to say ignore his message, he looked again at breakfast and it's all there. Sent one anyway to be safe. |
| T-3200 | 2026-03-30 | Physical damage or binding |   |   | Pages 161 to 176 bound in twice, 177 to 192 missing. Replacement sent. |
| T-3211 | 2026-04-06 | Slack water times | Yes | Not missing in the office | Yacht club launch driver. Slacks missing. The steward looked at the same book in the office and couldn't see what he meant. Sent 2. |
| T-3223 | 2026-04-13 | Slack water times |   |   | Missing times in Woods Hole currents. Has to work them out from the maximums. Replacement sent. |
| T-3226 | 2026-04-13 | Slack water times |   |   | Wants to know why we stopped printing slack water. Told him we haven't. Sent replacement. |
| T-3257 | 2026-05-04 | Daylight time bar |   |   | No daylight time bar on the summer pages in his. Was an hour out at Cuttyhunk. Replacement sent. |
| T-3267 | 2026-05-11 | Physical damage or binding |   |   | One section upside down. Replacement sent, kept his for Ethan. |
| T-3274 | 2026-05-14 | Nothing named | Yes | "Not how it looked on the boat"; fine at the desk | Photo attached of page, I can see everything on it fine. He says that's not how it looked on the boat. Replacement sent. |
| T-3301 | 2026-06-12 | Slack water times | Yes | In the office copy, not the wheelhouse copy | Tug company. Mate says slacks are in the office copy but not the wheelhouse copy. Sent 4. |
| T-3305 | 2026-06-15 | Physical damage or binding |   |   | Arrived wet. Replacement sent. |
| T-3325 | 2026-06-29 | Tides below zero |   | Same fault in the 2025 edition | Second year running. 2025 had the same thing with the minus tides. Replacement sent. |
| T-3326 | 2026-06-30 | Current figures, item not named | Yes | Coming back after dark | Faint printing, Race pages, parts he "couldn't find at all" coming back from Block Island after dark. Replacement sent. |
| T-3364 | 2026-07-21 | Caution box |   |   | Asks if there is a cheaper printing without the warnings, because his hasn't got any. Replacement sent. |
| T-3390 | 2026-07-30 | Current figures, item not named | Yes | Nothing wrong at the desk | Missing figures in currents. Sent back his copy. I checked it at the desk, nothing wrong with it. Returned to him with a new one. |
| T-3401 | 2026-08-05 | Slack water times | Yes | Anchor watch | Slack column blank, Pollock Rip. Anchor watch. Replacement sent. |
| T-3422 | 2026-08-31 | Current figures, item not named | Yes | At 4 in the morning | Lobsterman, says about a third of the Narrows page isn't there at 4 in the morning. Joking? Replacement sent. |
| T-3432 | 2026-09-07 | Sunday dates |   |   | Dates missing here and there, always the same weekday he thinks. Replacement sent. |
| T-3440 | 2026-09-14 | Physical damage or binding |   |   | Corner torn off in the mail, pages gone. Replacement sent. |
| T-3443 | 2026-09-17 | Slack water times |   | Same fault in all three copies | Charter skipper. Paid for 3, all 3 have the slacks missing. He's going to pencil them in. Offered refund. |

**Sheet: Cancellations**

| Why standing orders were cancelled, October 2025 to October 2026 |   |   |   |
|---|---|---|---|
| 68 tickets coded CXL. Each was read and put under one reason. Notes are left out because they mention deaths and illness; look up the ticket in the log. |   |   |   |
| Reason | Tickets | Share | Could a design change it? |
| Stopped boating or moved away | 20 | 0.2941 | No |
| Cannot read the tables | 17 | 0.25 | Yes |
| Died | 15 | 0.2206 | No |
| App, website or plotter does it | 8 | 0.1176 | Partly |
| Price or postage | 4 | 0.0588 | No |
| No reason given | 4 | 0.0588 | Not known |
| Total | 68 |   |   |
| Left after deaths and those who stopped or moved | 33 |   |   |
| of which cannot read the tables | 0.5152 |   |   |
| Said the book looks old-fashioned | 0 |   |   |
| Ticket | Date | Reason |   |
| T-3009 | 2025-10-27 | Died |   |
| T-3012 | 2025-10-29 | Cannot read the tables |   |
| T-3015 | 2025-10-30 | Died |   |
| T-3018 | 2025-10-31 | Cannot read the tables |   |
| T-3024 | 2025-11-04 | Died |   |
| T-3027 | 2025-11-05 | Stopped boating or moved away |   |
| T-3028 | 2025-11-05 | Price or postage |   |
| T-3034 | 2025-11-06 | Stopped boating or moved away |   |
| T-3039 | 2025-11-07 | Price or postage |   |
| T-3042 | 2025-11-10 | Stopped boating or moved away |   |
| T-3047 | 2025-11-12 | Died |   |
| T-3060 | 2025-11-19 | Died |   |
| T-3061 | 2025-11-21 | Stopped boating or moved away |   |
| T-3062 | 2025-11-24 | Died |   |
| T-3066 | 2025-11-24 | App, website or plotter does it |   |
| T-3071 | 2025-11-27 | App, website or plotter does it |   |
| T-3077 | 2025-12-05 | Cannot read the tables |   |
| T-3079 | 2025-12-08 | Stopped boating or moved away |   |
| T-3084 | 2025-12-15 | Cannot read the tables |   |
| T-3094 | 2025-12-18 | Cannot read the tables |   |
| T-3100 | 2025-12-22 | Died |   |
| T-3122 | 2026-01-06 | Cannot read the tables |   |
| T-3131 | 2026-01-12 | App, website or plotter does it |   |
| T-3133 | 2026-01-19 | Stopped boating or moved away |   |
| T-3134 | 2026-01-23 | Died |   |
| T-3139 | 2026-01-27 | Cannot read the tables |   |
| T-3141 | 2026-01-28 | Stopped boating or moved away |   |
| T-3158 | 2026-02-06 | Stopped boating or moved away |   |
| T-3178 | 2026-03-03 | Cannot read the tables |   |
| T-3179 | 2026-03-12 | Cannot read the tables |   |
| T-3185 | 2026-03-16 | No reason given |   |
| T-3198 | 2026-03-20 | Died |   |
| T-3219 | 2026-04-13 | Died |   |
| T-3229 | 2026-04-14 | App, website or plotter does it |   |
| T-3243 | 2026-04-27 | Died |   |
| T-3247 | 2026-04-27 | Cannot read the tables |   |
| T-3262 | 2026-05-08 | Stopped boating or moved away |   |
| T-3263 | 2026-05-08 | Cannot read the tables |   |
| T-3265 | 2026-05-11 | Stopped boating or moved away |   |
| T-3271 | 2026-05-12 | No reason given |   |
| T-3278 | 2026-05-18 | Stopped boating or moved away |   |
| T-3289 | 2026-06-01 | No reason given |   |
| T-3313 | 2026-06-17 | Stopped boating or moved away |   |
| T-3321 | 2026-06-22 | Died |   |
| T-3329 | 2026-07-06 | No reason given |   |
| T-3335 | 2026-07-07 | Died |   |

… (22 more rows in the original file)

**Sheet: Counter**

| Monique's counter notes, coded |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 48 people at four shops. Own = for themselves or their boat. Other = for somebody else. First three columns and the last two are as she wrote them. |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Own | Other | All |   |   |   |   |   |   |   |   |
| People | 27 | 21 | 48 |   |   |   |   |   |   |   |   |
| Bought it | 25 | 16 | 41 |   |   |   |   |   |   |   |   |
| Did not buy | 2 | 5 | 7 |   |   |   |   |   |   |   |   |
| Asked for it by its color | 11 | 5 | 16 |   |   |   |   |   |   |   |   |
| Asked or looked for where it covers | 2 | 8 | 10 |   |   |   |   |   |   |   |   |
| Asked or looked for the year | 2 | 3 | 5 |   |   |   |   |   |   |   |   |
| Asked what kind of boat or use it suits | 0 | 3 | 3 |   |   |   |   |   |   |   |   |
| Buyers for others who asked where, which year or what kind |   | 14 |   |   |   |   |   |   |   |   |   |
| of those who did not buy, how many had asked one of these |   | 4 |   |   |   |   |   |   |   |   |   |
| Middle (median) seconds with the book | 20 | 60 |   |   |   |   |   |   |   |   |   |
| December visits: people, and buying for others | 20 | 18 |   |   |   |   |   |   |   |   |   |
| No. | Date | Where | Buying for | Own / Other | Said green? | Question | First thing they said | What they did | Bought | Seconds, own | Seconds, other |
| 1 | 2025-12-05 | Derby Landing Museum Shop, Salem | her father | Other | No | Where | Is this the one for Buzzards Bay? | Turned it over, looked at back, opened at middle. Asked me. I said yes. | Y |   | 95 |
| 2 | 2025-12-05 | Derby Landing Museum Shop, Salem | husband | Other | No |   | Where are your tide books | Picked it up, put it down, picked up a knot book. | N |   | 40 |
| 3 | 2025-12-05 | Derby Landing Museum Shop, Salem | brother in law | Other | No | Where | Does this do Rhode Island as well | Read all of the back cover. Found nothing. Opened the contents. | Y |   | 110 |
| 4 | 2025-12-05 | Derby Landing Museum Shop, Salem | dad | Other | Yes |   | He wants the green book. Is this the green book? | Checked phone photo of his old one against it. | Y |   | 35 |
| 5 | 2025-12-05 | Derby Landing Museum Shop, Salem | father in law | Other | No | Year | Is it this coming year's? | Couldn't find the year. I pointed at the bottom edge. | Y |   | 60 |
| 6 | 2025-12-05 | Derby Landing Museum Shop, Salem | himself | Own | Yes |   | Green one please | Paid. | Y | 12 |   |
| 7 | 2025-12-05 | Derby Landing Museum Shop, Salem | boss, has a boat | Other | No | Where | Would this be right for somebody in Maine | Looked for a map. Put it back. | N |   | 85 |
| 8 | 2025-12-05 | Derby Landing Museum Shop, Salem | boyfriend | Other | No |   | It's so cute | Read two of the stories standing up. | Y |   | 180 |
| 9 | 2025-12-05 | Derby Landing Museum Shop, Salem | father | Other | Yes |   | My dad gets this, I think. Green? |   | Y |   | 25 |
| 10 | 2025-12-05 | Derby Landing Museum Shop, Salem | son | Other | No | Kind | Is this for sailboats or motorboats | Asked the till, they didn't know. | N |   | 70 |
| 11 | 2025-12-13 | Tern Books, Duxbury | husband | Other | Yes |   | Do you have the green tide book | Straight to till. | Y |   | 20 |
| 12 | 2025-12-13 | Tern Books, Duxbury | her father | Other | No | Where | What area does it cover? | Opened contents, ran finger down ports, found Duxbury. | Y |   | 75 |
| 13 | 2025-12-13 | Tern Books, Duxbury | himself | Own | No |   | (nothing) | Checked the binding, flicked through back to front. Read an article. | Y | 150 |   |
| 14 | 2025-12-13 | Tern Books, Duxbury | husband | Other | No | Year | Is it 2026 already in this? | Found year on the title page not the cover. | Y |   | 65 |
| 15 | 2025-12-13 | Tern Books, Duxbury | mother in law | Other | No | Kind | She walks on the beach, would it have the beach | Put it back, bought a calendar. | N |   | 50 |
| 16 | 2025-12-13 | Tern Books, Duxbury | neighbor, mows her lawn | Other | No | Where | He has a boat at Green Harbor, is that in here | Looked up Green Harbor in contents, not listed by name. Bought anyway. | Y |   | 120 |
| 17 | 2025-12-13 | Tern Books, Duxbury | father | Other | Yes |   | The green one, he's very particular |   | Y |   | 18 |
| 18 | 2025-12-13 | Tern Books, Duxbury | wife | Other | No | Where | Does it go down as far as Mystic | Couldn't tell. Asked me. | Y |   | 90 |
| 19 | 2025-12-13 | Tern Books, Duxbury | father | Other | No | Year | I got him last year's by mistake last time | Checked title page twice. | Y |   | 55 |
| 20 | 2025-12-13 | Tern Books, Duxbury | brother | Other | No | Where | Is there one for Cape Cod? | Put it back. Said she'd ask him. | N |   | 45 |
| 21 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | Yes |   | Green book | Paid. Had it in his back pocket before the change came. | Y | 10 |   |
| 22 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | No | Year | You got the 26 | Opened at Canal pages, bent the spine back flat, nodded. | Y | 20 |   |
| 23 | 2026-04-18 | Fort Hill Chandlery, Boston | boat | Own | Yes |   | The green one |   | Y | 9 |   |
| 24 | 2026-04-18 | Fort Hill Chandlery, Boston | work boat | Own | Yes |   | Two of the green ones on the account | Never opened. | Y | 15 |   |
| 25 | 2026-04-18 | Fort Hill Chandlery, Boston | herself | Own | No |   | Do you have the almanac | Went to The Race, held it at arm's length, took glasses out. | Y | 30 |   |
| 26 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | No |   | What's the best app for tides | Was shown the book. Looked at price. | N | 25 |   |
| 27 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | No |   | (nothing) | Compared a page with his old copy from the car. | Y | 140 |   |
| 28 | 2026-04-18 | Fort Hill Chandlery, Boston | husband | Other | Yes |   | He sent me for the green one |   | Y |   | 14 |
| 29 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | No |   | Same as last year? | Checked Portland page. | Y | 22 |   |
| 30 | 2026-04-18 | Fort Hill Chandlery, Boston | himself, kayak | Own | No |   | Is this overkill for Boston Harbor | Flicked through. Photographed one page. | N | 70 |   |
| 31 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | Yes |   | The almanac, green | Asked for a plastic bag to keep it dry. | Y | 16 |   |
| 32 | 2026-04-18 | Fort Hill Chandlery, Boston | himself | Own | No | Where | Woods Hole in this? | Found it in five seconds. | Y | 20 |   |
| 33 | 2026-04-18 | Fort Hill Chandlery, Boston | friend, retirement present | Other | No | Where | Does it cover Block Island | Looked at both covers for a map. | Y |   | 60 |
| 34 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | work boat | Own | Yes |   | Green book | On account. | Y | 8 |   |
| 35 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | work boat | Own | No |   | (nothing) | Took one off the stack without looking. | Y | 6 |   |
| 36 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself, crew | Own | Yes |   | Skipper says get the green one |   | Y | 12 |   |
| 37 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | No |   | (nothing) | Opened at the Canal, ran thumb down the edge of the page to find May. | Y | 25 |   |
| 38 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | No |   | Has it come down in price |   | Y | 20 |   |
| 39 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | herself | Own | Yes |   | Got the green tide book | Asked if there is a cover for it. | Y | 20 |   |
| 40 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | No |   | (nothing) | Tried three pairs of shop reading glasses on the tide page. Bought glasses as well. | Y | 160 |   |
| 41 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | Yes |   | Tide book, green |   | Y | 10 |   |
| 42 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | No | Year | 26? | Turned it over looking for the year. | Y | 18 |   |
| 43 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | No | Where | Does it have the currents for Quicks Hole | Found it. | Y | 30 |   |
| 44 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | husband | Other | No | Kind | Is that the one with the currents or just the tides | Asked the counter. | Y |   | 45 |
| 45 | 2026-05-09 | Union Wharf Ship's Stores, Fairhaven | himself | Own | Yes |   | Green one |   | Y | 8 |   |

… (3 more rows in the original file)

**Sheet: Paddlers**

| How many paddlers under 40 could use a tide book? |   |   |   |   |
|---|---|---|---|---|
| Source: Northeast Paddling &amp; Boating Participation 2025, New England extract, pages 14 and 15. Licensed to us, single site. Do not send this sheet outside. |   |   |   |   |
| Step | Under 40 | 40 to 59 | 60 and over | Table |
| Participants, aged 6 and up, one outing or more in 2025 | 412000 | 291000 | 158000 | 5a |
| Main water is a tidal river, marsh or estuary | 0.13 | 0.16 | 0.15 | 5b |
| Main water is open coast, bay or harbor | 0.09 | 0.12 | 0.1 | 5b |
| Went out 10 times or more (of tidal-water paddlers) | 0.11 | 0.22 | 0.24 | 5c |
| Used a printed tide table or almanac, any (of those out 10 times or more) | 0.15 | 0.28 | 0.47 | 5d |
| Paddle mainly on tidal water | 90640 | 81480 | 39500 |   |
| and out 10 times or more | 9970.4 | 17925.6 | 9480 |   |
| and use anything printed | 1495.56 | 5019.17 | 4455.6 |   |
| Copies in the sales proposal (one in twenty of 412,000) | 20600 |   |   |   |
| Copies needed per frequent tidal paddler to reach that | 2.0661 |   |   |   |
| The last step for under-40s rests on 27 people. The report says to treat it as a guide only. The true number could easily be half or double. |   |   |   |   |

… (2 more sheets in the original file: Proposal check, Survey data)

## 2028\_almanac\_audience\_report.pdf

[Open the file](output/2028_almanac_audience_report.pdf) · PDF, 322 KB

```
--- page 1 of 11 ---
Audience report, 2028 Snow's Coastal Almanac
Work order HS-2611-047
1 December 2026, for the meeting on Thursday 3 December
To Linda, Christian, Russell, Ethan and Latoya
Design it for the reader on a dark boat
The 2028 almanac is for the person who opens it aboard, usually in the dark, and often by a red
light. That person can be 25 or 75. More than half of the copies we sell end up in those hands.
Aiming the book at paddlers would miss them, and so would leaving it alone.
First
56%
The reader aboard. About 23,100 of the 41,020 copies sold of the 2026 edition. Four in
five of these readers use it in the dark or in poor light. More than half do it mostly by red
light.
Second
24%
The person who buys it for someone else. About 9,900 copies were presents. This buyer
never reads it and decides in about a minute, from the cover. The cover is where the design
serves them.
Served, but
not the judge
33%
The reader at home, including most of our direct customers. About 13,700 copies. The
design for the first reader gives them the bigger type they are leaving us for. Where the two
disagree, the reader aboard wins.
Not designed
for
3%
Paddlers under 40. About 1,100 copies. Roughly 10,000 of the 412,000 in New England
go out often on tidal water, and few of those use anything printed.
The home reader and the gift buyer overlap: 5,300 of the 9,900 presents go to readers at home. The home group
is the larger of the two. The gift buyer still comes second, because the home reader needs little that the first
reader does not also need, apart from the articles. The gift buyer needs three facts on the cover, and we print only
one of them, in 6 point.
Two things for Linda to decide on Thursday
The page changes. Go to 288 pages. Set the tide and current tables at 7.5 point. Pay for it with 18 pages of
articles, the listings and the distance tables (section 4).
The edition on sale now. Red ink disappears under red light. Our slack water times, minus tides and
cautions print in red, so the reader aboard loses them at night. The 2027 edition prints the same way.
Everything points to this, but nobody has yet tried it with a real copy. Test one by red lamp at the meeting.
If the red print cannot be read, tell readers now and do not wait for 2028 (section 2).
• 
• 
2028 Snow's Coastal Almanac: audience report
1

--- page 2 of 11 ---
1. Who it is for, and the numbers
The survey misleads if you read it as it came in. More than half of the answers (58%) are from people who buy
direct from us, because the survey link went out in the newsletter. Direct customers are only 20% of copies sold.
So each answer has been weighted: it counts for the number of copies its sales channel sold, divided by the
number of answers from that channel.
Where readers most often have the almanac open
Survey question 8, 604 readers with a known source of copy. Raw answers put the home reader first. Weighted to copies sold, the
reader aboard is first.
The reader aboard is a situation, not an age
Of readers aboard, 25% are under 40, 41% are 40 to 59 and 34% are 60 or over. They are in powerboats (40%),
working boats (29%) and sailboats (22%). What they share is the job: a moving boat, little light, and a few seconds
to look.
Anglers on the beach and readers in trucks are another 10% of copies. About six in ten of them also read it in the
dark. A page that works aboard works for them.
Each group in numbers
Weighted to copies sold
Aboard
At home
Share of copies
56%
33%
Read it in the dark or poor light, often or sometimes
81%
9%
Aged 60 or over
34%
72%
Used the current tables in the last month
74%
27%
Used the articles in the last month
12%
58%
Use glasses or a magnifier for the tables
45%
79%
Were given their copy as a present
14%
39%
How firm this is
Four other checks keep the same order. Using only the reply cards bound into every copy, the reader aboard is
55%. With bulk copies left out altogether, 50%. Counted by revenue instead of copies, 52%. Chance alone could
move the 56% between 52% and 61%. In all the weighted versions the home reader is between 33% and 39%.
Two weak spots. Bulk is 15% of copies but rests on 22 answers. And people chose whether to answer, which
weighting cannot correct. Section 7 says how to check both.
Survey answers as they came in
Aboard 40%
At home or ashore 53%
7%
Weighted to copies sold
Aboard 56%
At home or ashore 33%
10%
Right-hand block: beach, pier, car or truck
2028 Snow's Coastal Almanac: audience report
2

--- page 3 of 11 ---
Why not paddlers under 40
From the participation report Christian quotes
Paddlers under 40
Went out at least once in 2025, on any water, own craft or rented, aged 6 and up
412,000
Go mainly on tidal water (22%; the other 78% paddle lakes, ponds and rivers above the tide)
90,600
Of those, went out 10 times or more (11%)
10,000
Of those, used any printed tide table or almanac (15%, from 27 people, a guide only)
1,500
Even if every one of the last group bought ours, it would be 4% of what we sell. Among paddlers aged 40 to 59
the same sum gives about 5,000, so age is not the way into that market either.
2. How they choose it, use it, and what gets in their way
How the reader aboard chooses it
They hardly choose at all. Just over half of these copies (52%) come from a marine dealer, and a quarter (24%)
are supplied by an employer, marina or club. Monique watched 27 people buy for themselves or their boat. The
middle one spent 20 seconds with the book, and 25 of the 27 bought it. Eleven asked for it by its color. In all 48
visits nobody asked for "Snow's".
They don't browse it, it's like buying a filter.
Counter manager at a marine dealer, 52
How they use it
They find the day, read across and shut it. The tide tables are used by 95%, the current tables by 74%, the current
diagrams by 61%, and the differences and the lights list by about half each. Three in four also have a phone app.
They keep the book because a phone screen ruins their night sight, because it works when the rest fails, and
because, as the tug mate said, "nobody argues with the book."
Five seconds. Ten. It's find the day, run across, shut it. If I read across the wrong line that's a real
problem, it's three thousand tons.
Tug mate, 45
What gets in their way, worst first
The red ink disappears. Many boats run red lights at night because white light blinds the crew to what is outside.
Red ink sends back most of the red light that falls on it, as white paper does. Under a red lamp the two look almost
the same. The picture below is a piece of our own Cape Cod Canal page.
White light
Red light
2026 specimen page 84, dummy figures, enlarged. The right-hand picture is a simulation: it keeps only the red part of Ethan's file.
It is not a photograph. The test on a real copy still has to be done.
2028 Snow's Coastal Almanac: audience report
3

--- page 4 of 11 ---
This would also explain the missing-print complaints. Ethan went through 40 file copies with a loupe and found
every one complete. He was right, and so were the readers.
The log has 27 print complaints. Six are damage or binding. The other 21 are about print that is not there.
Fifteen of the 21 name something that prints in red: slack water, caution boxes, tides below zero, Sunday dates,
the daylight time bar. All five are on Ethan's list of what prints in the second ink. None names anything that
prints in black.
Nine of the 21 point to the light. One reader rang back to say he had "looked again at breakfast and it's all
there". Replacement copies had the same fault, because it is not a fault in the copy.
Readers have built habits around it without knowing why. The lobsterman copies out his turning times the night
before. A second mate writes every slack in again in blue pen each January. The charter captain goes below to put
the light on. One surf angler gave up on the current pages: "I thought you only did half the numbers." Of eight
people we can quote, not one connected it with the ink.
It matters for safety. What vanishes is the time of slack, the lowest tides and the warnings. One reader was "an
hour out at Cuttyhunk" because he could not see the daylight bar.
The 2027 edition has the same problem
It went on sale on 5 October with the same pages. Last season half of all copies had shipped by the end of
December. If Thursday's test confirms this, we suggest:
a notice on the website and in the newsletter, and a slip in copies still to ship, saying which figures print in
red and to read them by white light;
a call first to the bulk accounts that run working boats (3,575 copies of the 2026 edition);
Monique stops sending replacements, and Ethan drops the credit claim, because the printer did nothing
wrong.
The type is too small. 34% of readers aboard say the table type is a little small or too small, and 45% use glasses
or a magnifier to read it. The true figure is worse. Of readers who call the type "comfortable", 54% also use
glasses or a magnifier. And some of the people it defeated have gone. Not being able to read the tables is the
reason in 17 of 68 standing-order cancellations. Take out those who died, gave up boating or moved, and it is 17 of
the 33 who are left. Several still go out. One "was mixing up 3s and 8s and nearly put it on the bricks."
It is easy to read the wrong line. Six columns of days sit side by side, with nothing but a date to hold each day
together. Readers report bad hours at Woods Hole and losing their place on the current tables.
It is slow to find the page. Readers fold corners, thumb down the page edge for the month, and fight the wind with
a winch handle. On right-hand pages the station name is at the spine, and the month is never at the outer edge.
They cannot tell if the hour has been added. Daylight time is a thin red bar beside the column, and the reader has
to do the sum. "I can never remember which the book has done."
The differences need work. Half of readers aboard use them. They are in 6 point, with arithmetic to follow.
It falls apart, and it will not stay open. Readers tell us the cover goes by June and the book blows shut in the
wind. Binding and cover stock are not on Ethan's list, so this report does not settle them. They are worth a price
before April.
• 
• 
• 
• 
• 
• 
2028 Snow's Coastal Almanac: audience report
4

--- page 5 of 11 ---
How the gift buyer chooses, and what gets in the way
18 of the 20 people Monique saw in December were buying for somebody else. Three-quarters of the copies from
bookstores and gift shops (78%) are presents. Gift buyers spent about 60 seconds, three times as long as people
buying their own.
14 of 21 gift buyers needed to know one of three things: where it covers (8), which year it is (3), or what kind of
boat or use it suits (3). Five of the other seven asked for it by its color. The cover does not answer any of them
plainly. The year is in 6 point at the foot. The area is not there at all.
What gift buyers wanted to know
People
In their words, at the counter
Does it cover where he goes?
8
"Is this the one for Buzzards Bay?"   "Does it go down as far as
Mystic"   "Would this be right for somebody in Maine"
Is it the right year?
3
"Is it this coming year's?"   "I got him last year's by mistake last time"
Is it right for what he does?
3
"Is this for sailboats or motorboats"   "Is that the one with the currents
or just the tides"
Five of the 21 left without it, and four of those five had asked one of these questions.
Foot of the 2026 front cover at actual size. This is the only place on the outside of the book that gives the year.
Now I look for the year and I can never find it. It's tiny, at the bottom. […] If I couldn't tell I'd get him a
sweater.
Office manager, 46, buys it for her father every December
The reader at home
This reader looks at the tide page most mornings, by a window, with glasses. 58% used the articles in the last
month, against 12% aboard. They want the green cover kept, the articles kept, and type they can read. "I suppose I
wouldn't mind if I could read it without this," said the retired engineer, 74, of his magnifier.
2028 Snow's Coastal Almanac: audience report
5

--- page 6 of 11 ---
3. What the design has to do
In order of importance. If two points conflict, the higher one wins. Each has a check that can be done on a proof or
on a printed page. The pass marks are ours, set from how people told us they use the book. Adjust them once,
before design starts, and then hold to them.
The design must
How to check it
1
Be readable by red light, all of it.
No figure, word or rule in red, orange or any ink that fades
under a red lamp.
Dark room, red headlamp: everything on the page looks
as dark as the black. On a proof, view the red channel
alone. Anything pale fails. Red 485 fails. So does Orange
021.
2
Never rely on color alone.
By red light every dark ink looks black. Slack, tides below
zero, Sundays, cautions and daylight time each need a
second sign: position, weight, a symbol or a word.
Photocopy the page in black and white. Someone who has
not seen it can point to all five.
3
Set tide and current figures at 7.5 point, and keep 3, 6
and 8 apart.
Choose the figures for this before anything else.
Measure it. Then 12 readers, in the glasses they normally
use and by red headlamp, read 20 figures each. No 3, 6
or 8 is taken for another.
4
Make each day one unmistakable block.
Nobody should run across into the next day or the next
month.
With the right page open, a reader finds the next slack for
a given date within 10 seconds. Twenty tries, twenty right.
5
Say in words whether the hour has been added.
In black, on every table page, beside the month.
Show one July page and nothing else. The reader gives
the right clock time first time.
6
Let a gloved hand find the page.
Station and month at the outer edge of every table page.
Boston stays the first tide table.
From a shut book to a named station and month in 15
seconds, gloves on.
7
Still be "the green book".
Green is the main color of front, spine and back.
Put it in a heap with five other books, across a room.
Asked for the green book, people pick it up. In the dark by
red lamp, the lettering alone tells you which book it is.
8
Tell a stranger, with the book shut, which year it is,
which coast it covers and what it is for.
Year on the front and on the spine.
Ten people who have never bought one answer all three
within 10 seconds. The year reads at arm's length without
hunting.
9
Keep the Rules and the distress pages complete and
quick to find.
Skippers carry this as their copy of the Rules, and boats of
12 meters (39 ft) or more must have them aboard.
Russell confirms the Rules are complete. A reader finds
first aid within 10 seconds.
10
Keep 12 pages of articles, together, clear of the tables.
This is for the reader at home.
Count them. No article page falls between two table
pages.
Two things are not on this list on purpose. "Look modern" is not, because nobody who left us gave the look of the
book as a reason. "Look traditional" is not either. The tables are used for the figures in them, and they can change
as much as points 1 to 6 need.
2028 Snow's Coastal Almanac: audience report
6

--- page 7 of 11 ---
4. Which page changes to make, and what we give up
Make both table changes and change the second ink. Nothing else on Ethan's list fits.
Ethan's limit is 288 pages, in sixteens. We are at 272, so there are 16 new pages to use. The two table changes
need 56. That leaves 40 to cut, and the three least-used sections that can be cut give exactly 40.
Section
Now
Change
2028
Used
aboard
Used
at home
Daily tide tables
72
+36
108
95%
91%
Daily current tables
40
+20
60
74%
27%
Current diagrams
24
0
24
61%
20%
Tide and current differences
14
0
14
50%
12%
Lights, buoys, fog signals
18
0
18
49%
15%
Navigation rules and signals
16
0
16
15%
12%
Distress, emergency, first aid
6
0
6
4%
4%
Sun and moon
8
0
8
37%
47%
Distance and speed tables
12
−12
0
9%
9%
Ferry, bridge, museum listings
10
−10
0
5%
5%
Articles and stories
30
−18
12
12%
58%
Advertising (sold at 18)
18
0
18
Title, contents, index
4
0
4
Total
272
+16
288
Use is the weighted share of each group who used the section in the last month. Pages are from Ethan's email. Trim, counter box
and one-pound limit all hold at 288. The Rules and distress pages score low because few people need them in a given month. They
stay: one is required aboard larger boats, and the other is there for the day it is needed.
On Ethan's list
Verdict
Why
Second ink
Change it
No pages, same price, and it fixes the worst problem. All figures and words
go in black. The second ink becomes a dark one that holds up under red
light, used only as a helper. Which ink is settled by test.
Tide tables to 7.5 pt, +36
Yes
Used by 95% aboard and 91% at home.
Current tables to 7.5 pt, +20
Yes
Used by 74% aboard, when the light is worst. This is where slack water is.
Differences to 7.5 pt, +6
No room
The one we most regret. Half of readers aboard use them. See below.
Lights list to 8 pt, +8
No
It is already half a point bigger than the tables. It needs 8 more pages we
do not have.
Larger current diagrams, +12
No
Well used, but nobody in the log or the interviews said they were too small.
Getting started, +16
No
It would take all 16 new pages. The current tables would have to stay at 6
point.
2028 Snow's Coastal Almanac: audience report
7

--- page 8 of 11 ---
What we give up
18 of the 30 pages of articles. This is the real cost, and the reader at home pays it. About 7,900 copies are read
at home by someone who uses the articles. Twelve pages is the least the sponsor's contract allows.
The ferry, bridge and museum listings. 5% used them aboard and 5% at home. They go out of date: four of
the eight corrections in the log are about them. They could live on the website. Russell should check first
whether any bridge number must stay aboard.
The distance and speed tables. 9% used them in each group. Some navigators will miss them.
Bigger type in the differences and the lights list. They stay at 6 and 6.5 point. They do get black ink.
Any spare room. The plan comes to exactly 288. If a section overruns by a page, something else has to lose
one.
The other combinations we tried
Choice
Extra pages
To cut, at 288
Short by
Tide and current tables (what we recommend)
56
40
0
Those, plus the differences
62
46
6
Those, plus the lights list as well
70
54
14
Tide and current tables, plus larger diagrams
68
52
12
Tide and current tables, plus Getting started
72
56
16
Tide tables only
36
20
0
"Short by" is what is still missing after cutting 40 pages of articles, listings and distances. Finding more means cutting the
diagrams, the lights list, the sun and moon pages, the Rules or the distress pages. The last choice fits, but leaves slack water at 6
point.
A possible way to fix the differences. By our sum each tide port will take six pages at the new size, and the
differences need six. If one of the 18 ports is hardly used, dropping it would pay for them. Nobody has asked
which ports people use, so this is a question for section 7 and not a recommendation.
If 288 turns out to cost too much. Ethan has not priced the extra 16 pages of paper and postage. At 272 we can
afford the tide tables (36 pages from the same three sections) but not the currents. The ink change still goes
ahead.
• 
• 
• 
• 
• 
2028 Snow's Coastal Almanac: audience report
8

--- page 9 of 11 ---
5. To Christian: why not paddlers under 40
You are right about the problem. The steady total of 41,000 hides a direct list that has lost 3,270 copies since
2022. All our growth has come from other places.
Net copies sold by channel, with the change from the 2022 to the 2026 edition
You are also right that younger readers matter. Readers under 40 are about 17% of copies today. But 82% of those
are read aboard, and 66% in the dark. Monique's dealer says the young customers who come back for the book
are the ones who got a job on a boat, or bought one. The design for the reader aboard is the design for the young
readers we have, and for the next ones.
In the proposal
What the source shows
412,000 paddlers under 40; one
in twenty is 20,600 copies
It counts anyone aged 6 or over who went once, on any water. About 10,000 go out
often on tidal water. To sell 20,600, each would have to buy two.
43% of till-card scans are under
40
True. But 70% of them do not have an almanac. They were in the shop anyway.
44% without one are likely to buy
a redesign
True: 41 people out of 94. Nine of the 41 are paddlers under 40. The kayaker we
interviewed had said "likely" too. Asked again: "I probably would have. You know, you
want to be nice."
63% of our readers want a more
modern look
The question opened by saying other readers find the book old-fashioned. The retired
engineer said yes because "I didn't want to seem like an old crank". This answer cannot
be used for either side.
62% are 60 or over
True of the answers, which lean to the direct list. Weighted to copies it is about half
(48%, or 57% on reply cards alone).
What you would do
Our answer
White cover, drop the green
No. 16 of the 48 people at the counter asked for it by its color. The dealer we
interviewed remembers a regular who met the blue anniversary cover, left with nothing
and "said we'd run out".
Orange as the second ink
No. By its color values, Orange 021 vanishes under red light even more completely than
our red.
Getting Started, 16 pages
No. It costs the new pages the tables need. Our kayaker: "I'd watch a video. I took a
class."
QR codes on every spread
No. A phone screen at night is what these readers are trying to avoid, and some lose
signal.
Where we think the growth is. Bulk is up 33% since 2022 and online is up 60%. Nine in ten bulk copies are used
aboard, on a small sample. A book that can be read in a dark wheelhouse is something new to sell to every tug,
launch and charter fleet.
0k
5k
10k
15k
20k
2022
2023
2024
2025
2026
Marine dealers 17,640 (+2%)
Direct 8,210 (−28%)
Book, gift, museum shops 5,330 (+6%)
Online 3,690 (+60%)
Bulk 6,150 (+33%)
2028 Snow's Coastal Almanac: audience report
9

--- page 10 of 11 ---
6. To Russell: why not leave it alone
You are right about four things, and the design has to respect them.
The green. It is how people ask for the book. It stays.
Boston first. "If you move the Boston pages from the front I will come and find you," said the lobsterman. They
stay first.
The articles are loved. 72% of direct customers who read at home used them in the last month. The log has
thank-you notes for them.
Nobody is leaving because it looks old. Of 68 cancellations, none said so.
But the evidence does not support leaving it alone.
The standing-order readers are not the almanac. They are 5,940 copies, 14% of what we sell. They are worth
more than that in money, about 23% of revenue by our estimate, because they pay full price. They matter. They
are still not most of the readers, or most of the income.
Leaving it alone is how we are losing them. Direct sales are down 28% in four years. Here is why people
cancelled in the last year:
Reason given, standing-order cancellations
Tickets
Can design help?
Gave up boating or moved away
20
No
Cannot read the tables
17
Yes
Died
15
No
An app, website or plotter does it
8
Partly
Price or postage
4
No
No reason
4
Not known
Total
68
About half of these we could never have kept. Of the rest, the largest reason by far is type we could have set
bigger. One wrote: "Print it bigger and I'll be back." The log also has five requests for a large-print or bigger-type
edition. None could be given one.
What your readers get. Tide and current tables a quarter bigger, in black. The green cover. Boston where it was.
Twelve pages of articles.
What they lose. Eighteen pages of articles, the listings and the distance tables. We do not want to soften that. You
are the best person to choose the twelve pages, and we would like you to do it. Readers' notes point to the stories:
the Hannah Coe, the lightships and the ice harvest.
Why not two audiences at once?
Linda has said we can afford one design. Aiming between Christian's reader and Russell's would leave out the
largest group, which neither proposal mentions. The reader aboard is where most copies go in every weighted
version of the sum, and the one for whom a page that cannot be read is dangerous.
• 
• 
• 
• 
2028 Snow's Coastal Almanac: audience report
10

--- page 11 of 11 ---
7. What we are not sure of, and how to find out
In the order they matter. Page design is settled on Friday 30 April 2027, so everything here is due before then.
Not sure of
How to find out
By
What would change
That red ink vanishes on a real
copy. Everything points to it, but
it has been simulated, not
tested.
A 2026 and a 2027 copy, a dark room, a
red headlamp. Ten minutes. Everyone at
the meeting can look.
Thu 3 Dec
If it can be read, point 1 in
section 3 falls, and the 21 tickets
have no explanation. The type
and page changes still stand.
Which second ink to use. Red
lamps differ, and so does our
paper.
Ethan has three or four dark inks printed
on our stock. View them under several
red lamps and in daylight.
Fri 29 Jan
Picks the ink. If none is clearly
better, print in black only.
Whether 7.5 point is enough.
Nobody has read our tables at
that size.
One current page set at 7.5 in black. Six
people who work at night and six who
cancelled over eyesight read 20 figures
each.
Fri 26 Feb
If those who cancelled still
cannot read it, this edition will
not win them back. A separate
large-print product becomes the
question.
Who really uses the bulk
copies. 6,150 copies rest on 22
answers.
Phone all 26 accounts. Where is it used,
by what light, how many share one copy?
Fri 22 Jan
The size of the first group. Not
the order: it leads without any
bulk copies.
Who would miss what we cut,
and which ports are used.
Ask the same 26 accounts. Ask readers
in the January newsletter, and count
direct customers separately.
Fri 26 Feb
A little-used port could pay for
bigger differences. A section
somebody must carry stays in.
What losing 18 pages of
articles will cost us.
Write to 200 standing-order readers,
spelling out bigger tables and fewer
stories. Ask if they would renew.
Fri 12 Mar
If more would leave than the
bigger type would keep, Linda
chooses again between currents
and articles.
What gift buyers need to see.
We have watched 21 of them.
A day each in Salem and Duxbury before
Christmas, with the 2027 edition. Time
how long people take to find the year and
the area. Ask Christian for dealer returns
on the 2016 blue cover.
Sat 19 Dec
The wording on the cover, and
the score a new cover has to
beat. Miss it and the next gift
season is after the design is
settled.
How many paddlers would use
print. That step rests on 27
people.
A kayak club has asked for a talk. Go,
take the book, and count who is out 10
times a year on tidal water and what they
use.
Fri 26 Mar
Probably nothing. Even at three
times our figure, paddlers under
40 would be a small group.
About the evidence
The survey file has 728 rows. Three are tests. Of 725 real answers, 94 came from people without an almanac and
15 stopped early, which leaves 616 readers. Twelve did not know where their copy came from and cannot be
weighted, so most figures rest on 604. The survey cannot separate standing orders from one-off direct orders. It
counts copies, not people, and some boats share one.
Two of Monique's ten interviews were given as background only, so nothing from them is quoted or described
here. The participation report is licensed to us for one site, so its figures should not leave the building. Reading the
notes in the customer log and sorting them by reason was a judgment. Every ticket is listed in the workbook so
that it can be checked.
2028 Snow's Coastal Almanac: audience report
11
```

## 2028\_almanac\_audience\_sheet.pdf

[Open the file](output/2028_almanac_audience_sheet.pdf) · PDF, 223 KB

```
2028 Snow's Coastal Almanac: audience sheet
1 December 2026
Who we are designing for
Snow's Coastal Almanac is a yearly book of tide and current tables, lights, rules and stories for the Northeast coast.
First
Someone at the wheel at 4 in the morning
The boat is moving. The only light is a red headlamp, because white light would blind them to what is
outside. They have one free hand, maybe in a glove, and five or ten seconds. They need one day, one
place, one time, and the right line. They may be 25 or 75. More than half of all copies are used aboard,
and four in five of those readers use it in the dark.
Second
The gift buyer
In a gift shop in December, for a father
or a husband. They do not use it and
may never open it. They have about a
minute. Is it the right year? Does it
cover where he goes? Is it the green
one?
Also served
The reader at home
At the window each morning, with
glasses or a magnifier. Reads the
stories first. The bigger type helps
them too. If their needs and the first
reader's pull apart, the first reader
wins.
Not designed for
The summer paddler
Under 40, out a few times a year, uses
a phone. Do not try to win them with
surf or app styling, beginner pages or
QR codes. Younger crews and boat
owners are already in the first group.
Inside pages
For the typesetter. If two points conflict, the lower number wins.
1
All of it can be read by red light.
Every figure and word in black. No red or orange ink, anywhere. Check: 
dark room, red headlamp. On a proof, view the red channel alone.
Nothing is pale.
2
Color is never the only sign.
Slack water, tides below zero, Sundays, cautions and daylight time each
have a second one: position, weight, symbol or word. Check: a black
and white photocopy loses nothing.
3
Tide and current figures are 7.5 point. 3, 6 and 8 cannot be
confused.
Check: readers in their usual glasses, by red lamp, read 20 figures with
no mix-up.
4
Each day is one clear block.
The eye cannot slide into the next day or month. Check: find the next
slack for a date in 10 seconds. Twenty tries, twenty right.
5
Each table page says in words whether the hour has been added.
Check: shown one July page, a reader gives the right clock time.
6
Place and month are at the outer edge.
Boston is the first tide table. Check: shut book to named page in 15
seconds, gloves on.
9
Rules and distress pages are complete and quick to find.
Check: first aid in 10 seconds.
10 Twelve pages of articles, together, clear of the tables.
Check: count them.
Cover
For the illustrator.
7
It is still "the green book".
That is how people ask for it. Green is
the main color of front, spine and back. 
Check: in a heap of books across a
room, people pick it out. By red lamp,
where green goes dark, the lettering
still reads.
8
Shut, it tells a stranger three things:
which year, which coast, and what it is
for. The year is on the front and the
spine. Check: ten people who have
never bought one answer all three in 10
seconds. The year reads at arm's
length.
Why no red ink
White light
Red light (simulated)
The 2026 current table. Slack water times print in
red. By red lamp they all but vanish.
Fixed: page 5 3/8 x 8 1/4 in. 288 pages. Inside is black plus one dark second ink, to be chosen by test. Until then, work in
black only. Cover is four-color. Coverage is Portland, Maine, to New York; Russell will confirm the wording. Design settled 30
April 2027. Files to the printer 16 August 2027. Questions: Sven Palmer, design, Hallet & Snow.
```
