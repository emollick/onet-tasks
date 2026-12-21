# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-017\_marine\_trades\_footprint\_2025.xlsx

[Open the file](output/26-017_marine_trades_footprint_2025.xlsx) · Excel workbook, 645 KB

**Sheet: README**

| Greenhouse gas footprint of the marine trades, 2025 |   |
|---|---|
| Project | 26-017, Task Order 3, for the Tri-County Marine Trades Association. Ibis Key Economics, Inc. 19 August 2026. |
| What it estimates | Greenhouse gases caused in calendar 2025 by the seven marine segments in Miami-Dade, Broward and Palm Beach counties and by their suppliers at every tier, in the United States and abroad. |
| Method | Environmentally extended input-output analysis with SFL2R release 3.1 (2022), two regions, 49 industries each, industry by industry, industry technology assumption. AR5 GWP100 without climate-carbon feedbacks. |
| To revise receipts or fuel | Change only the yellow cells on Inputs. Results, Page14, Comparison and Reliability recalculate. Results shows the change from the delivered figures. Page14 says whether the printed wording still holds. |
| Receipts | For marinas, distributors and dealers change lines 12 and 15 together. For brokerage change 12, 12c, 13 and 12d together. Checks warns if a pair falls out of step. |
| Fuel | Changes the segments' own emissions. Emissions from producing the fuel are in the supplier figure and follow receipts, not gallons. |
| Order of calculation |   |
| Segments | Step 1: receipts to own revenue to 2022 dollars. Step 2: fuel to direct emissions. |
| D\_SFL, D\_RUS, A\_matrix | Step 3: make and use tables to market shares (D) to input coefficients (A). Array formulas. |
| L\_net | Step 4: requirements per dollar with the seven segments held at census output, so that nothing is counted twice. Array formula. |
| SupplyChain | Step 5: activity and emissions of 98 region-industry pairs, and imports, for each segment. |
| Purchases | The same supplier emissions arranged by product bought. |
| L\_full | Ordinary Leontief inverse. Used for standalone footprints and the cross-check only. |
| Other sheets | Results: what Task Order 3, section 4, asks for, items (a) to (e). Page14: printed figures. Choices: decisions and effects. Comparison: inventory and 2019 study. Reliability: margin of error, alternatives, exclusions. Checks: balances and cross-checks. |
| Source sheets (grey tabs) | Make\_, Use\_, FinalDemand, ValueAdded, GHG\_ and ImportFactors are copied unaltered from the Meridian files, with the same cell positions. Columns J to L of the GHG sheets are added. |
| Colors | Blue type: typed from a source. Yellow fill: may be revised. Black: calculated. Green type: fuel-based value used in place of a satellite value. |
| Units | USD million; kt = thousand metric tons CO2e. kg per USD x USD million = kt. |
| License | The Meridian accounts are licensed to Ibis Key Economics for single-project use. Confirm that the license allows the grey sheets to go to the county before sending. |
| Status of checks | ALL PASS |

**Sheet: Results**

| Results: the seven marine segments and their supply chains, calendar 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Thousand metric tons CO2e (kt) unless stated. AR5 GWP100 without climate-carbon feedbacks. Every number on this sheet is calculated; nothing is typed except the "as delivered" columns. |   |   |   |   |   |   |   |   |
| (a) The marine trades as a whole |   |   |   |   |   |   |   |   |
|   | This run | As delivered | Change |   |   |   |   |   |
| Total, kt CO2e | 1566.29 | 1566.29 | 0 |   |   |   |   |   |
| Total, million metric tons CO2e | 1.5663 | 1.5663 | -0 |   |   |   |   |   |
| Metric tons CO2e per USD 1 million of own revenue (2025 USD) | 250.39 | 250.39 | 0 |   |   |   |   |   |
| (b) By segment |   |   |   |   |   |   |   |   |
| Segment | Own emissions | Suppliers outside the seven segments | Total | Share of total | Standalone footprint (see note) | Tons per USD m own revenue | As delivered, total | Change |
| Boat building | 32.1934 | 437.591 | 469.785 | 0.2999 | 491.8 | 386.781 | 469.785 | 0 |
| Boatyards, ship repair and refit | 57.6553 | 389.937 | 447.592 | 0.2858 | 505.905 | 276.582 | 447.592 | -0 |
| Marinas and dry storage | 22.772 | 115.412 | 138.184 | 0.0882 | 144.356 | 225.129 | 138.184 | -0 |
| Marine wholesale distribution | 24.161 | 65.6973 | 89.8583 | 0.0574 | 90.437 | 154.715 | 89.8583 | -0 |
| Boat dealers and chandleries | 41.0174 | 80.1585 | 121.176 | 0.0774 | 144.575 | 140.104 | 121.176 | -0 |
| Yacht charter and crewed excursions | 148.806 | 109.435 | 258.241 | 0.1649 | 321.762 | 329.852 | 258.241 | 0 |
| Yacht brokerage, survey and naval architecture | 4.3009 | 37.1526 | 41.4535 | 0.0265 | 49.2259 | 71.4593 | 41.4535 | 0 |
| All marine trades | 330.906 | 1235.38 | 1566.29 | 1 | 1748.06 | 250.39 | 1566.29 | 0 |
| Share of total | 0.2113 | 0.7887 |   |   |   |   |   |   |
| Total column: when one segment buys from another, the emissions stay with the seller. The seven lines therefore add to the total without counting anything twice. |   |   |   |   |   |   |   |   |
| Standalone column: the footprint of one segment taken alone, with what it buys from the other six included. These overlap, so their sum exceeds the total. Use this column for a statement about one segment only. |   |   |   |   |   |   |   |   |
| (c) By place of emission |   |   |   |   |   |   |   |   |
| Place | Segments' own | Suppliers | Total | Share of total | As delivered, total | Change |   |   |
| Miami-Dade, Broward and Palm Beach counties | 247.575 | 389.553 | 637.128 | 0.4068 | 637.128 | 0 |   |   |
| Rest of the United States | 26.7852 | 510.783 | 537.568 | 0.3432 | 537.568 | 0 |   |   |
| Abroad | 56.5464 | 335.048 | 391.595 | 0.25 | 391.595 | -0 |   |   |
| Total | 330.906 | 1235.38 | 1566.29 | 1 | 1566.29 | 0 |   |   |
| Charter vessels are placed by where the logs show they burned fuel (census Table 3). Other segments' fuel is placed in the three counties. |   |   |   |   |   |   |   |   |
| Suppliers are placed by where the operator is based, as SFL2R records them. Airlines and shipping lines based in the three counties burn most of their fuel elsewhere; they are the amount in the next line. |   |   |   |   |   |   |   |   |
| Of the three-county suppliers: air and water transport (481, 483), kt |   |   | 17.361 |   |   |   |   |   |
| (d) The ten industries, in either region, that emit the most on the marine trades' account |   |   |   |   |   |   |   |   |
| Industry | Region | Code | Emissions, kt | Share of total | Rank |   |   |   |
| Electric power generation, transmission and distribution | Three counties | 2211 | 222.058 | 0.1418 | 1 |   |   |   |
| Yacht charter and crewed excursions | Three counties | MT6 | 148.806 | 0.095 | 2 |   |   |   |
| Electric power generation, transmission and distribution | Rest of US | 2211 | 121.845 | 0.0778 | 3 |   |   |   |
| Basic chemicals, resins and synthetic fibers | Rest of US | 3251 | 68.0945 | 0.0435 | 4 |   |   |   |
| Boatyards, ship repair and refit | Three counties | MT2 | 57.6553 | 0.0368 | 5 |   |   |   |
| Waste management and remediation | Three counties | 562 | 49.0092 | 0.0313 | 6 |   |   |   |
| Oil and gas extraction | Rest of US | 211 | 46.8032 | 0.0299 | 7 |   |   |   |
| Boat dealers and chandleries | Three counties | MT5 | 41.0174 | 0.0262 | 8 |   |   |   |
| Truck transportation | Rest of US | 484 | 37.057 | 0.0237 | 9 |   |   |   |
| Iron and steel mills and steel products | Rest of US | 3311 | 35.8791 | 0.0229 | 10 |   |   |   |
| Ten together |   |   | 828.225 | 0.5288 |   |   |   |   |
| The ranking covers the 98 region-industry pairs of the model, the seven segments included. Emissions abroad cannot be ranked by industry in this model; they are in (c). Boat dealers are in the ten only because of the retail-average refrigerant figure (10 kt); on fuel alone they would be outside it. |   |   |   |   |   |   |   |   |
| The next five, kt (positions 8 to 15 lie close together and could change places within the error of the estimate) |   |   |   |   |   |   |   |   |
| Nonmetallic mineral products (incl. glass fiber) | Three counties | 327 | 33.0267 | 0.0211 | 11 |   |   |   |
| Petroleum and coal products | Rest of US | 324 | 32.3633 | 0.0207 | 12 |   |   |   |
| Boat building | Three counties | MT1 | 32.1934 | 0.0206 | 13 |   |   |   |
| Nonmetallic mineral products (incl. glass fiber) | Rest of US | 327 | 31.0612 | 0.0198 | 14 |   |   |   |
| Truck transportation | Three counties | 484 | 25.8115 | 0.0165 | 15 |   |   |   |
| (e) Position relative to the inventory and the 2019 study (worked on Comparison) |   |   |   |   |   |   |   |   |
| Emitted inside the three counties, million metric tons | 0.6371 |   |   |   |   |   |   |   |
| as a share of everything emitted there in 2023 (inventory Scope 1, all lines) | 0.011 |   |   |   |   |   |   |   |
| 2019 study, published total for 2018, million metric tons | 5.7811 |   |   |   |   |   |   |   |
| 2018 on the present method, million metric tons | 1.4556 |   |   |   |   |   |   |   |
| Change 2018 to 2025 on the present method (activity only) | 0.076 |   |   |   |   |   |   |   |

**Sheet: Page14**

| Figures printed on page 14 |   |   |   |   |
|---|---|---|---|---|
| Rounded for print. If the entries on Inputs change, read the new page figures here. |   |   |   |   |
| In the text |   |   |   |   |
| Figure | Printed | This run, unrounded | Same? | Where it comes from |
| Sales, USD billion | 15.4 | 15.4215 | Yes | Census line 12 |
| Own revenue, USD billion | 6.3 | 6.2554 | Yes | Segments, output 2025 |
| Total, million metric tons | 1.6 | 1.5663 | Yes | Results (a) |
| Emitted inside the three counties, million metric tons | 0.6 | 0.6371 | Yes | Results (c) |
| Share of what is emitted in the three counties | 0.01 | 0.011 | Yes | Comparison, part 2 |
| Segments' own emissions, share of total ("about one-fifth") | 0.2 | 0.2113 | Yes | Results (b) |
| Electricity bought by the segments, share of total ("about one-sixth") | 0.16 | 0.1574 | Yes | Purchases, code 2211, with everything upstream of it |
| Boat building and boatyards, share of total | 0.59 | 0.5857 | Yes | Results (b) |
| Metric tons per USD 1 million of own revenue ("about 250") | 250 | 250.39 | Yes | Results (a); compared to the nearest 10 |
| Accuracy, percent either way ("about 25") | 0.25 | 0.2601 | Yes | Reliability, part 1; compared to the nearest 5 points |
| In the table |   |   |   |   |
| Segment | Sales 2025, USD million | Emissions, thousand metric tons | Share of total, percent | Unrounded emissions, kt, and shares |
| Boat building | 1214.6 | 470 | 30 | 469.8 kt;  30.0% |
| Boatyards, ship repair and refit | 1618.3 | 450 | 29 | 447.6 kt;  28.6% |
| Marinas and dry storage | 745.2 | 140 | 9 | 138.2 kt;  8.8% |
| Marine wholesale distribution | 2352.7 | 90 | 6 | 89.9 kt;  5.7% |
| Boat dealers and chandleries | 3906.4 | 120 | 8 | 121.2 kt;  7.7% |
| Yacht charter and crewed excursions | 782.9 | 260 | 16 | 258.2 kt;  16.5% |
| Yacht brokerage, survey and naval architecture | 4801.4 | 40 | 3 | 41.5 kt;  2.6% |
| All marine trades | 15421.5 | 1570 | 100 |   |
| Sum of the rounded lines |   | 1570 | 101 | Where this differs from the line above, the page carries a rounding note. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells with blue type are the entries that may be revised. Change them here only; all other sheets follow. |   |   |   |   |   |   |   |   |
| A. Receipts and costs, calendar 2025, USD million (census Table 1a) |   |   |   |   |   |   |   |   |
| Segment | Code | Total receipts (line 12) | Cost of goods resold (line 15) | Materials consumed (line 16) | Closing value of clients' vessels (line 12c) | Commissions kept (line 13) | Fees and other service receipts (line 12d) | How to revise |
| A. Boat building | MT1 | 1214.6 |   | 596.3 |   |   |   | Change line 12. |
| B. Boatyards, ship repair and refit | MT2 | 1618.3 |   | 402.7 |   |   |   | Change line 12. Parts billed to customers stay in. |
| C. Marinas and dry storage | MT3 | 745.2 | 131.4 | 38.8 |   |   |   | Change lines 12 and 15 together. |
| D. Marine wholesale distribution | MT4 | 2352.7 | 1771.9 | 17.6 |   |   |   | Change lines 12 and 15 together. |
| E. Boat dealers and chandleries | MT5 | 3906.4 | 3041.5 | 52.2 |   |   |   | Change lines 12 and 15 together. |
| F. Yacht charter and crewed excursions | MT6 | 782.9 |   | 119.4 |   |   |   | Change line 12. |
| G. Yacht brokerage, survey and naval architecture | MT7 | 4801.4 |   | 6.1 | 4633 | 411.7 | 168.4 | Change 12, 12c, 13 and 12d together. |
| All segments |   | 15421.5 | 4944.8 | 1233.1 | 4633 | 411.7 | 168.4 |   |
| Line 16 is shown for checking only. It is not deducted: materials are an input to the work, not goods passed through. |   |   |   |   |   |   |   |   |
| B. Receipts and costs, calendar 2018, USD million (census Table 1b). Used only for the comparison with the 2019 study |   |   |   |   |   |   |   |   |
| Segment | Code | Total receipts (line 12) | Cost of goods resold (line 15) | Materials consumed (line 16) | Closing value of clients' vessels (line 12c) | Commissions kept (line 13) | Fees and other service receipts (line 12d) |   |
| A. Boat building | MT1 | 889 |   | 424.9 |   |   |   |   |
| B. Boatyards, ship repair and refit | MT2 | 1037.2 |   | 260.3 |   |   |   |   |
| C. Marinas and dry storage | MT3 | 472.5 | 96.9 | 25.5 |   |   |   |   |
| D. Marine wholesale distribution | MT4 | 1596.3 | 1184.4 | 12.5 |   |   |   |   |
| E. Boat dealers and chandleries | MT5 | 2686.1 | 2073.7 | 36.8 |   |   |   |   |
| F. Yacht charter and crewed excursions | MT6 | 469.2 |   | 69.9 |   |   |   |   |
| G. Yacht brokerage, survey and naval architecture | MT7 | 3427.5 |   | 3.7 | 3313.2 | 301.5 | 114.3 |   |
| All segments |   | 10577.8 | 3355 | 833.6 | 3313.2 | 301.5 | 114.3 |   |
| C. Fuel burned in the segments' own equipment, vehicles and vessels, calendar 2025 (census Table 2) |   |   |   |   |   |   |   |   |
| Segment | Code | Diesel, thousand gal | Gasoline, thousand gal | Propane, thousand gal | Natural gas, thousand therms |   |   |   |
| A. Boat building | MT1 | 1486 | 312 | 148 | 2310 |   |   |   |
| B. Boatyards, ship repair and refit | MT2 | 4420 | 388 | 196 | 1120 |   |   |   |
| C. Marinas and dry storage | MT3 | 1615 | 492 | 66 | 181 |   |   |   |
| D. Marine wholesale distribution | MT4 | 1508 | 655 | 121 | 96 |   |   |   |
| E. Boat dealers and chandleries | MT5 | 1842 | 1104 | 87 | 214 |   |   |   |
| F. Yacht charter and crewed excursions | MT6 | 13870 | 264 | 31 | 0 |   |   |   |
| G. Yacht brokerage, survey and naval architecture | MT7 | 96 | 338 | 0 | 24 |   |   |   |
| All segments |   | 24837 | 3553 | 649 | 3945 |   |   |   |
| Memo: sold to customers' vessels at marina fuel docks (not in the total) |   | 21350 | 11420 |   |   |   |   |   |
| D. Where charter vessels burned their fuel, 2025 (census Table 3) |   |   |   |   |   |   |   |   |
| Operating area |   | Share of gallons |   |   |   |   |   |   |
| Within the three counties |   | 0.44 |   |   |   |   |   |   |
| Other Florida and other U.S. waters |   | 0.18 |   |   |   |   |   |   |
| Bahamas, Cuba approaches and Caribbean |   | 0.38 |   |   |   |   |   |   |
| Total |   | 1 |   |   |   |   |   |   |
| E. Output price index, 2022 = 100 (industry\_output\_price\_index\_2012\_2025.csv) |   |   |   |   |   |   |   |   |
| Segment | Code | 2012 | 2018 | 2022 | 2025 |   |   |   |
| Boat building | MT1 | 66.8 | 77.6 | 100 | 109.2 |   |   |   |
| Boatyards, ship repair and refit | MT2 | 70.9 | 81.4 | 100 | 114.3 |   |   |   |
| Marinas and dry storage | MT3 | 68.2 | 79.8 | 100 | 116.7 |   |   |   |
| Marine wholesale distribution | MT4 | 72.6 | 80.9 | 100 | 106.1 |   |   |   |
| Boat dealers and chandleries | MT5 | 69.3 | 76.9 | 100 | 104.8 |   |   |   |
| Yacht charter and crewed excursions | MT6 | 72.4 | 81.2 | 100 | 108.4 |   |   |   |
| Yacht brokerage, survey and naval architecture | MT7 | 74 | 83.6 | 100 | 107.3 |   |   |   |
| Machinery (incl. marine engines), for the memo item on resold goods | 333 | 76.3 | 83.3 | 100 | 109 |   |   |   |
| F. Global warming potentials, AR5, 100-year, without climate-carbon feedbacks |   |   |   |   |   |   |   |   |
| Gas |   | GWP | Unit in satellites | Multiplier to kt CO2e |   |   |   |   |
| CO2 |   | 1 | kt | 1 |   |   |   |   |
| CH4 |   | 28 | t | 0.028 |   |   |   |   |
| N2O |   | 265 | t | 0.265 |   |   |   |   |
| HFC-134a equivalent |   | 1300 | t | 1.3 |   |   |   |   |
| SF6 |   | 23500 | kg | 0.0235 |   |   |   |   |
| G. Emission factors for fuel burned |   |   |   |   |   |   |   |   |
| Fuel | Unit | CO2, kg per unit | CH4, g per unit | N2O, g per unit | CO2e, kg per unit |   |   |   |
| Diesel | gallon | 10.21 | 6.41 | 0.17 | 10.4345 |   |   |   |

… (7 more rows in the original file)

**Sheet: Choices**

| Choices made and their effect |   |   |   |   |   |
|---|---|---|---|---|---|
| Each choice is one a reviewer could have made differently. Effects are live: change in the all-trades total if the alternative were used. |   |   |   |   |   |
| No. | Question | Choice made | Reason | Effect of the alternative, kt | Where |
| 1 | What is the activity of dealers, distributors, marinas and brokers? | Own revenue: receipts less goods resold (line 15); for brokers, commissions plus fees. Materials (line 16) are not deducted. | SFL2R is at basic prices and measures trade by its margin. After this step the census and SFL2R agree within 10 percent for every segment. | 818.543 | Segments, step 1 |
| 2 | Which year's dollars? | 2025 output is divided by the price index of each segment to reach 2022 dollars. | The model's emissions per dollar are per 2022 dollar. | 136.003 | Segments, step 1 |
| 3 | Own emissions: SFL2R satellites or census fuel? | Census fuel times emission factors. Refrigerants, which the census did not ask, stay at the satellite value. | The satellites for MT1 to MT7 are parent-industry averages (method P). For charter they imply about five times the fuel actually burned. | 636.639 | Segments, step 2 |
| 4 | Adding seven segments that buy from one another | The seven are held at their census output and the model may not call for more of them. | Adding standalone footprints counts the yard's work twice: once for the yard, once for the charter boat it repaired. | 181.77 | L\_net, SupplyChain |
| 5 | Which segment carries work sold to another segment? | The seller. Standalone footprints are given beside it. | The lines then add to 100 percent, and each line shows what the segment's own operations and outside purchases cause. The total does not depend on this choice. | 0 | Results (b) |
| 6 | Imports | All imports, bought directly or by any US supplier, at the Meridian import factor for the product. | The Task Order asks for suppliers at every tier, in the United States and abroad. | -335.048 | A\_matrix row 105 |
| 7 | Household spending of wages (induced effects) | Left out. | The Task Order asks for the segments and their suppliers only. The 2019 study included it. | n/a | Comparison, part 3 |
| 8 | Boats and goods made elsewhere and resold here; fuel sold to customers | Left out of the total, with a rough size shown. | Follows from measuring trade by margin. The goods' emissions belong to their maker and user. | 1381.35 | Reliability, part 3 |
| 9 | Place of charter emissions | By the fuel logs: 44 percent in the three counties, 18 percent elsewhere in the United States, 38 percent abroad. | SFL2R would place all of it here because the operators are based here. | 0 | Results (c) |
| 10 | Denominator for the regional comparison | Scope 1 summed over all lines, 58.1 million metric tons, against the in-county part of our total only. | It is the only inventory figure that counts everything released inside the boundary, power plants included, and nothing released outside. | n/a | Comparison, parts 1 and 2 |
| 11 | Industry technology, two regions | A = D x B with the region's own market shares; both regions solved together. | Required by the Task Order. Interregional feedback is included. | n/a | D\_SFL, D\_RUS, A\_matrix |
| 12 | Emission factors for fuel | US EPA published values, entered without a source file. | None were supplied in the folder. To be checked against the current EPA table before print. | n/a | Inputs, part G |
| 13 | Materials bought by builders and yards | SFL2R shares kept as supplied. | The Task Order names the SFL2R accounts. The census reports lower shares, so the figure for yards may be high. | -86.3451 | Reliability, part 4 |

**Sheet: Segments**

| Step 1 and Step 2. Segment output in 2022 dollars, and direct emissions from fuel |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Step 1. From receipts to output. Output is what the segment itself adds: trade is measured by its margin, brokerage by commissions and fees |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Code | Receipts 2025, USD m | less goods resold | less clients' vessels | plus commissions kept | Output 2025 (own revenue), USD m | Price index 2025, 2022 = 100 | Output in 2022 USD m | SFL2R output 2022, USD m | 2025 as ratio of 2022 |   |   |
| Boat building | MT1 | 1214.6 | 0 | 0 | 0 | 1214.6 | 109.2 | 1112.27 | 1162.32 | 0.9569 |   |   |
| Boatyards, ship repair and refit | MT2 | 1618.3 | 0 | 0 | 0 | 1618.3 | 114.3 | 1415.84 | 1352.12 | 1.0471 |   |   |
| Marinas and dry storage | MT3 | 745.2 | -131.4 | 0 | 0 | 613.8 | 116.7 | 525.964 | 507.555 | 1.0363 |   |   |
| Marine wholesale distribution | MT4 | 2352.7 | -1771.9 | 0 | 0 | 580.8 | 106.1 | 547.408 | 539.197 | 1.0152 |   |   |
| Boat dealers and chandleries | MT5 | 3906.4 | -3041.5 | 0 | 0 | 864.9 | 104.8 | 825.286 | 841.793 | 0.9804 |   |   |
| Yacht charter and crewed excursions | MT6 | 782.9 | 0 | 0 | 0 | 782.9 | 108.4 | 722.232 | 657.232 | 1.0989 |   |   |
| Yacht brokerage, survey and naval architecture | MT7 | 4801.4 | 0 | -4633 | 411.7 | 580.1 | 107.3 | 540.634 | 527.118 | 1.0256 |   |   |
| All segments |   | 15421.5 | -4944.8 | -4633 | 411.7 | 6255.4 |   | 5689.63 | 5587.34 | 1.0183 |   |   |
| The last column is a plausibility test: census output restated to 2022 dollars should be near the output Meridian holds for 2022. With undeducted receipts the dealers, distributors and brokers would be 4 to 9 times too large. |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2. Direct emissions, from the fuel the segments report, kt CO2e |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Code | Diesel | Gasoline | Propane | Natural gas | All fuel | Refrigerant, kg CO2e per 2022 USD | Refrigerant leakage | Direct emissions | Direct, kg per 2022 USD output | SFL2R satellite would give | Satellite / fuel-based |
| Boat building | MT1 | 15.5057 | 2.801 | 0.8496 | 12.2694 | 31.4258 | 0.0007 | 0.7676 | 32.1934 | 0.0289 | 51.1645 | 1.5893 |
| Boatyards, ship repair and refit | MT2 | 46.1206 | 3.4833 | 1.1252 | 5.9488 | 56.678 | 0.0007 | 0.9774 | 57.6553 | 0.0407 | 65.1295 | 1.1296 |
| Marinas and dry storage | MT3 | 16.8518 | 4.417 | 0.3789 | 0.9614 | 22.609 | 0.0003 | 0.163 | 22.772 | 0.0433 | 16.3049 | 0.716 |
| Marine wholesale distribution | MT4 | 15.7353 | 5.8803 | 0.6946 | 0.5099 | 22.8201 | 0.0024 | 1.3409 | 24.161 | 0.0441 | 26.8225 | 1.1102 |
| Boat dealers and chandleries | MT5 | 19.2204 | 9.9113 | 0.4995 | 1.1367 | 30.7678 | 0.0124 | 10.2496 | 41.0174 | 0.0497 | 37.9625 | 0.9255 |
| Yacht charter and crewed excursions | MT6 | 144.727 | 2.3701 | 0.178 | 0 | 147.275 | 0.0021 | 1.5314 | 148.806 | 0.206 | 765.567 | 5.1447 |
| Yacht brokerage, survey and naval architecture | MT7 | 1.0017 | 3.0344 | 0 | 0.1275 | 4.1636 | 0.0003 | 0.1373 | 4.3009 | 0.008 | 4.5947 | 1.0683 |
| All segments |   | 259.162 | 31.8974 | 3.7258 | 20.9537 | 315.739 |   | 15.1672 | 330.906 |   | 967.545 | 2.9239 |
| The SFL2R satellites for MT1 to MT7 are the parent industry's emissions shared out by output (method P). Charter therefore inherits the fuel intensity of cargo and cruise ships. |   |   |   |   |   |   |   |   |   |   |   |   |
| The census asked each segment for its fuel, so fuel replaces the satellite values. Charter falls from about 770 kt to about 150 kt. |   |   |   |   |   |   |   |   |   |   |   |   |
| SFL2R's own accounts agree with the census: charter bought USD 42 million of petroleum products in 2022 (Use sheets, code 324), enough for roughly 12 to 14 million gallons, not the 65 to 70 million that the satellite value implies. |   |   |   |   |   |   |   |   |   |   |   |   |
| Refrigerants were not asked in the census, so the satellite value is kept for them. For dealers it is probably high, because the parent (retail) includes supermarkets. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: SupplyChain**

| Step 5. Activity required and emissions by industry, region and segment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Activity = L\_net column of the segment x segment output. Emissions = activity x emission intensity. Import emissions = activity x import intensity. USD million of 2022 and kt CO2e. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Code | Industry | Emission intensity, kg/USD | Import intensity, kg/USD | Activity MT1 | Activity MT2 | Activity MT3 | Activity MT4 | Activity MT5 | Activity MT6 | Activity MT7 | Emissions MT1 | Emissions MT2 | Emissions MT3 | Emissions MT4 |
| SFL | 111CA | Crop and animal production | 1.15 | 0.0585 | 0.0875 | 0.0426 | 0.0175 | 0.0289 | 0.0313 | 0.1353 | 0.0333 | 0.1007 | 0.049 | 0.0201 | 0.0332 |
| SFL | 113FF | Forestry, fishing and related activities | 0.19 | 0.0141 | 0.0859 | 0.046 | 0.0174 | 0.0061 | 0.0284 | 0.0353 | 0.0167 | 0.0163 | 0.0087 | 0.0033 | 0.0012 |
| SFL | 211 | Oil and gas extraction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SFL | 212 | Mining, except oil and gas | 0.24 | 0.0249 | 0.4373 | 0.3868 | 0.2268 | 0.0573 | 0.1155 | 0.0338 | 0.0367 | 0.1049 | 0.0928 | 0.0544 | 0.0137 |
| SFL | 2211 | Electric power generation, transmission and distribution | 2.56 | 0.0317 | 14.8754 | 25.5829 | 22.4704 | 5.6845 | 11.5921 | 3.0486 | 3.4875 | 38.081 | 65.4921 | 57.5242 | 14.5522 |
| SFL | 2212 | Natural gas distribution | 0.22 | 0.0509 | 1.8343 | 2.0825 | 1.2203 | 0.5628 | 0.9881 | 0.5381 | 0.4644 | 0.4035 | 0.4581 | 0.2685 | 0.1238 |
| SFL | 2213 | Water, sewage and other systems | 0.41 | 0.0085 | 1.3178 | 3.696 | 5.3602 | 0.6615 | 1.0365 | 0.8722 | 0.6486 | 0.5403 | 1.5154 | 2.1977 | 0.2712 |
| SFL | 23 | Construction | 0.041 | 0.0482 | 7.5428 | 11.813 | 30.2477 | 5.1053 | 7.4414 | 4.788 | 4.2598 | 0.3093 | 0.4843 | 1.2402 | 0.2093 |
| SFL | 311FT | Food, beverage and tobacco products | 0.052 | 0.0737 | 0.1936 | 0.2496 | 0.1027 | 0.0945 | 0.1363 | 4.6388 | 0.1054 | 0.0101 | 0.013 | 0.0053 | 0.0049 |
| SFL | 313TT | Textile mills, textile products and canvas | 0.06 | 0.1071 | 4.3079 | 3.4384 | 0.0693 | 0.0203 | 0.0274 | 0.7635 | 0.0076 | 0.2585 | 0.2063 | 0.0042 | 0.0012 |
| SFL | 321 | Wood products | 0.08 | 0.0356 | 4.2411 | 2.3448 | 0.6159 | 0.0323 | 0.0875 | 0.0382 | 0.047 | 0.3393 | 0.1876 | 0.0493 | 0.0026 |
| SFL | 322 | Paper products and printing | 0.09 | 0.0382 | 0.8797 | 0.9415 | 0.3604 | 0.7928 | 0.513 | 0.4943 | 0.3778 | 0.0792 | 0.0847 | 0.0324 | 0.0713 |
| SFL | 324 | Petroleum and coal products | 0.06 | 0.0904 | 0.1301 | 0.2033 | 0.0582 | 0.0682 | 0.0889 | 0.4523 | 0.0378 | 0.0078 | 0.0122 | 0.0035 | 0.0041 |
| SFL | 3251 | Basic chemicals, resins and synthetic fibers | 0.21 | 0.0896 | 1.615 | 0.4974 | 0.009 | 0.007 | 0.0132 | 0.0353 | 0.0066 | 0.3391 | 0.1045 | 0.0019 | 0.0015 |
| SFL | 3255 | Pharmaceuticals, paints, coatings and other chemical products | 0.022 | 0.061 | 3.5709 | 9.2691 | 0.0425 | 0.0273 | 0.0378 | 0.0157 | 0.0184 | 0.0786 | 0.2039 | 0.0009 | 0.0006 |
| SFL | 326 | Plastics and rubber products | 0.03 | 0.102 | 5.8843 | 2.6693 | 0.0855 | 0.0489 | 0.0947 | 0.0587 | 0.0245 | 0.1765 | 0.0801 | 0.0026 | 0.0015 |
| SFL | 327 | Nonmetallic mineral products (incl. glass fiber) | 1.42 | 0.059 | 16.0729 | 6.086 | 0.4884 | 0.1007 | 0.1458 | 0.2024 | 0.162 | 22.8236 | 8.6421 | 0.6935 | 0.143 |
| SFL | 3311 | Iron and steel mills and steel products | 0.21 | 0.0936 | 0.508 | 1.0272 | 0.0416 | 0.0197 | 0.0132 | 0.0191 | 0.0107 | 0.1067 | 0.2157 | 0.0087 | 0.0041 |
| SFL | 3313 | Aluminum and other nonferrous metals | 0.06 | 0.1397 | 1.6932 | 1.2621 | 0.0067 | 0.002 | 0.0208 | 0.0192 | 0.0019 | 0.1016 | 0.0757 | 0.0004 | 0.0001 |
| SFL | 332 | Fabricated metal products | 0.023 | 0.096 | 11.2865 | 10.0747 | 1.028 | 0.2686 | 0.4291 | 0.3943 | 0.295 | 0.2596 | 0.2317 | 0.0236 | 0.0062 |
| SFL | 333 | Machinery (incl. marine engines) | 0.018 | 0.0607 | 7.5059 | 6.0626 | 0.0598 | 0.0142 | 0.0221 | 0.3999 | 0.013 | 0.1351 | 0.1091 | 0.0011 | 0.0003 |
| SFL | 334 | Computer, navigation and electronic products | 0.011 | 0.0256 | 3.986 | 2.7324 | 0.3244 | 0.247 | 0.426 | 0.3182 | 0.2488 | 0.0438 | 0.0301 | 0.0036 | 0.0027 |
| SFL | 335 | Electrical equipment, appliances and components | 0.018 | 0.0796 | 2.3614 | 3.1478 | 0.2849 | 0.0362 | 0.0298 | 0.0275 | 0.0146 | 0.0425 | 0.0567 | 0.0051 | 0.0007 |
| SFL | 336OT | Motor vehicles, aircraft and other transportation equipment | 0.02 | 0.0773 | 0.2123 | 0.1939 | 0.0368 | 0.0629 | 0.0495 | 0.0788 | 0.0245 | 0.0042 | 0.0039 | 0.0007 | 0.0013 |
| SFL | 33MS | Furniture and miscellaneous manufacturing | 0.019 | 0.0502 | 4.0025 | 0.6267 | 0.1993 | 0.1625 | 0.2542 | 0.8103 | 0.1287 | 0.076 | 0.0119 | 0.0038 | 0.0031 |
| SFL | 42 | Wholesale trade (other than marine) | 0.049 | 0.0041 | 31.1976 | 28.3989 | 6.459 | 7.493 | 8.0834 | 6.9886 | 5.1828 | 1.5287 | 1.3915 | 0.3165 | 0.3672 |
| SFL | 44RT | Retail trade (other than marine) | 0.046 | 0.0032 | 0.8252 | 1.6189 | 1.7501 | 0.7193 | 0.7253 | 0.5987 | 0.6164 | 0.038 | 0.0745 | 0.0805 | 0.0331 |
| SFL | 481 | Air transportation | 0.74 | 0.0241 | 2.5892 | 3.3179 | 1.5018 | 1.8617 | 2.087 | 7.3807 | 4.0135 | 1.916 | 2.4552 | 1.1113 | 1.3776 |
| SFL | 483 | Water transportation (other than charter) | 1.06 | 0.0169 | 0.1348 | 0.1084 | 0.0252 | 0.015 | 0.1892 | 0.0131 | 0.0092 | 0.1429 | 0.1149 | 0.0267 | 0.0159 |
| SFL | 484 | Truck transportation | 0.58 | 0.0186 | 9.3353 | 6.2049 | 2.3262 | 13.0752 | 8.8561 | 2.7904 | 1.9146 | 5.4145 | 3.5988 | 1.3492 | 7.5836 |
| SFL | 48OT | Rail, pipeline, transit, warehousing and support activities | 0.115 | 0.009 | 7.283 | 8.7882 | 3.7437 | 22.9905 | 5.3805 | 3.9811 | 3.0256 | 0.8375 | 1.0106 | 0.4305 | 2.6439 |
| SFL | 51 | Information | 0.008 | 0.0046 | 10.1201 | 13.0104 | 4.5093 | 5.2069 | 10.1965 | 6.0397 | 7.4622 | 0.081 | 0.1041 | 0.0361 | 0.0417 |
| SFL | 52 | Finance and insurance | 0.004 | 0.0042 | 15.3704 | 29.3166 | 16.9117 | 13.7946 | 21.1013 | 33.1903 | 12.6491 | 0.0615 | 0.1173 | 0.0676 | 0.0552 |
| SFL | 53 | Real estate, rental and leasing | 0.013 | 0.0032 | 28.847 | 79.8091 | 63.6824 | 37.392 | 62.7271 | 21.2215 | 32.4011 | 0.375 | 1.0375 | 0.8279 | 0.4861 |
| SFL | 54 | Professional, scientific and technical services | 0.0085 | 0.0034 | 25.9401 | 28.9882 | 17.6864 | 22.8533 | 40.4201 | 22.1212 | 27.5991 | 0.2205 | 0.2464 | 0.1503 | 0.1943 |
| SFL | 5556 | Management, administrative and support services | 0.024 | 0.0031 | 32.7864 | 77.5054 | 28.014 | 28.033 | 32.9855 | 30.7796 | 18.1502 | 0.7869 | 1.8601 | 0.6723 | 0.6728 |
| SFL | 562 | Waste management and remediation | 1.16 | 0.008 | 4.2805 | 20.858 | 8.448 | 1.9237 | 2.644 | 2.3681 | 1.7269 | 4.9654 | 24.1952 | 9.7997 | 2.2315 |
| SFL | 6162 | Education, health care and social assistance | 0.014 | 0.0096 | 0.3235 | 0.0523 | 0.0372 | 0.2318 | 0.0355 | 0.0264 | 0.0226 | 0.0045 | 0.0007 | 0.0005 | 0.0032 |
| SFL | 71 | Arts, recreation and amusement (other than marinas) | 0.031 | 0.0028 | 0.6545 | 0.8533 | 0.3134 | 0.3567 | 0.1297 | 0.113 | 0.0846 | 0.0203 | 0.0265 | 0.0097 | 0.0111 |
| SFL | 72 | Accommodation and food services | 0.024 | 0.0161 | 7.7467 | 9.9794 | 4.0565 | 3.7045 | 5.4307 | 4.7033 | 3.6472 | 0.1859 | 0.2395 | 0.0974 | 0.0889 |
| SFL | 81 | Other services, except government | 0.027 | 0.0043 | 5.9382 | 15.2911 | 3.3468 | 3.3277 | 5.1463 | 3.8964 | 3.0123 | 0.1603 | 0.4129 | 0.0904 | 0.0898 |
| SFL | GOV | Government | 0.03 | 0.0069 | 3.6448 | 5.5164 | 3.8254 | 1.8583 | 2.7565 | 1.9168 | 1.6441 | 0.1093 | 0.1655 | 0.1148 | 0.0557 |
| SFL | MT1 | Boat building | 0.0289 | 0.0982 | 1112.27 | 0 | 0 | 0 | 0 | 0 | 0 | 32.1934 | 0 | 0 | 0 |
| SFL | MT2 | Boatyards, ship repair and refit | 0.0407 | 0.0562 | 0 | 1415.84 | 0 | 0 | 0 | 0 | 0 | 0 | 57.6553 | 0 | 0 |
| SFL | MT3 | Marinas and dry storage | 0.0433 | 0.0057 | 0 | 0 | 525.964 | 0 | 0 | 0 | 0 | 0 | 0 | 22.772 | 0 |
| SFL | MT4 | Marine wholesale distribution | 0.0441 | 0.0055 | 0 | 0 | 0 | 547.408 | 0 | 0 | 0 | 0 | 0 | 0 | 24.161 |
| SFL | MT5 | Boat dealers and chandleries | 0.0497 | 0.0044 | 0 | 0 | 0 | 0 | 825.286 | 0 | 0 | 0 | 0 | 0 | 0 |
| SFL | MT6 | Yacht charter and crewed excursions | 0.206 | 0.019 | 0 | 0 | 0 | 0 | 0 | 722.232 | 0 | 0 | 0 | 0 | 0 |
| SFL | MT7 | Yacht brokerage, survey and naval architecture | 0.008 | 0.0054 | 0 | 0 | 0 | 0 | 0 | 0 | 540.634 | 0 | 0 | 0 | 0 |
| RUS | 111CA | Crop and animal production | 1.05 | 0.0518 | 2.7369 | 2.043 | 0.5494 | 0.5963 | 0.6865 | 11.0923 | 0.5832 | 2.8737 | 2.1452 | 0.5769 | 0.6261 |
| RUS | 113FF | Forestry, fishing and related activities | 0.21 | 0.0132 | 3.6862 | 2.034 | 0.5842 | 0.1131 | 0.3135 | 0.5941 | 0.1743 | 0.7741 | 0.4271 | 0.1227 | 0.0237 |
| RUS | 211 | Oil and gas extraction | 0.47 | 0.0177 | 26.6967 | 23.8071 | 7.7746 | 6.0596 | 7.6648 | 24.2717 | 3.3068 | 12.5475 | 11.1893 | 3.654 | 2.848 |
| RUS | 212 | Mining, except oil and gas | 0.58 | 0.0225 | 9.2467 | 7.8586 | 1.255 | 0.41 | 0.6859 | 0.6109 | 0.2713 | 5.3631 | 4.558 | 0.7279 | 0.2378 |
| RUS | 2211 | Electric power generation, transmission and distribution | 2.98 | 0.03 | 14.0856 | 13.8894 | 4.0244 | 1.8406 | 2.8334 | 3.0201 | 1.1943 | 41.9751 | 41.3904 | 11.9927 | 5.485 |
| RUS | 2212 | Natural gas distribution | 0.26 | 0.0491 | 3.5264 | 2.9951 | 0.8234 | 0.47 | 0.6782 | 0.6759 | 0.3365 | 0.9169 | 0.7787 | 0.2141 | 0.1222 |
| RUS | 2213 | Water, sewage and other systems | 0.39 | 0.0083 | 0.8176 | 0.8246 | 0.3309 | 0.1369 | 0.1787 | 0.3104 | 0.0997 | 0.3189 | 0.3216 | 0.129 | 0.0534 |
| RUS | 23 | Construction | 0.048 | 0.0439 | 6.0213 | 5.8899 | 2.6515 | 1.3506 | 1.6145 | 2.2711 | 0.8968 | 0.289 | 0.2827 | 0.1273 | 0.0648 |

… (48 more rows and more columns in the original file)

**Sheet: Purchases**

| What the segments buy: supplier emissions by product purchased |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Supplier emissions traced to the product the segment itself buys (first tier), with everything upstream of it. kt CO2e. Purchases from another marine segment in the three counties are zero here because that segment carries them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Product bought | From SFL, kg per USD | From RUS, kg per USD | Imported, kg per USD | MT1 | MT2 | MT3 | MT4 | MT5 | MT6 | MT7 | All segments | Share of supplier emissions | Helper: supplier multiplier of the industry, SFL | Helper: supplier multiplier of the industry, RUS |
| 111CA | Crop and animal production | 1.6774 | 1.5551 | 1.773 | 0.709 | 0 | 0.0462 | 0.3062 | 0.1885 | 0.0175 | 0.3063 | 1.5736 | 0.0013 | 1.6774 | 1.5551 |
| 113FF | Forestry, fishing and related activities | 0.457 | 0.4852 | 0.5291 | 0.0799 | 0 | 0 | 0 | 0.0885 | 0.1265 | 0.0491 | 0.344 | 0.0003 | 0.321 | 0.3442 |
| 211 | Oil and gas extraction | 0 | 0.6228 | 0.5858 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6228 |
| 212 | Mining, except oil and gas | 0.4966 | 0.871 | 0.9511 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.4966 | 0.871 |
| 2211 | Electric power generation, transmission and distribution | 2.7131 | 3.1031 | 0.372 | 40.974 | 75.947 | 66.6446 | 14.9045 | 32.8464 | 6.519 | 8.686 | 246.522 | 0.1996 | 2.8371 | 3.2727 |
| 2212 | Natural gas distribution | 0.5122 | 0.5771 | 0 | 0.6771 | 0.6044 | 0.1919 | 0.1953 | 0.3233 | 0.2577 | 0.1981 | 2.4478 | 0.002 | 0.5122 | 0.5743 |
| 2213 | Water, sewage and other systems | 0.5415 | 0.5164 | 0 | 0.7347 | 2.3152 | 3.6401 | 0.3414 | 0.5721 | 0.4972 | 0.3631 | 8.4639 | 0.0069 | 0.6486 | 0.6509 |
| 23 | Construction | 0.2799 | 0.2858 | 0 | 1.2789 | 1.5333 | 7.4434 | 0.6013 | 0.9076 | 0.8464 | 0.5973 | 13.2082 | 0.0107 | 0.2799 | 0.2858 |
| 311FT | Food, beverage and tobacco products | 0.7179 | 0.7795 | 0.8372 | 0 | 0 | 0 | 0 | 0 | 24.7889 | 0.0804 | 24.8693 | 0.0201 | 0.7179 | 0.7795 |
| 313TT | Textile mills, textile products and canvas | 0.4716 | 0.5053 | 0.746 | 13.6082 | 11.6856 | 0.1882 | 0.0403 | 0.0558 | 2.6416 | 0 | 28.2198 | 0.0228 | 0.4716 | 0.5053 |
| 321 | Wood products | 0.3438 | 0.3655 | 0.3943 | 11.4341 | 6.323 | 1.2671 | 0 | 0.1547 | 0 | 0.0685 | 19.2474 | 0.0156 | 0.3438 | 0.3655 |
| 322 | Paper products and printing | 0.4319 | 0.598 | 0.6458 | 1.9838 | 2.3002 | 0.9209 | 2.8579 | 1.477 | 1.3074 | 0.9761 | 11.8235 | 0.0096 | 0.4319 | 0.598 |
| 324 | Petroleum and coal products | 0.5553 | 0.6709 | 0.6679 | 5.0918 | 9.2498 | 2.5172 | 2.125 | 4.1979 | 31.188 | 1.3815 | 55.7512 | 0.0451 | 0.5476 | 0.6669 |
| 3251 | Basic chemicals, resins and synthetic fibers | 0.6269 | 1.0354 | 1.5159 | 69.3943 | 18.335 | 0 | 0 | 0.2764 | 0.2822 | 0.1253 | 88.4131 | 0.0716 | 0.7097 | 1.0934 |
| 3255 | Pharmaceuticals, paints, coatings and other chemical products | 0.2958 | 0.3381 | 0.3481 | 8.824 | 27.2169 | 0 | 0.0375 | 0.051 | 0 | 0.02 | 36.1494 | 0.0293 | 0.2936 | 0.3125 |
| 326 | Plastics and rubber products | 0.4804 | 0.5174 | 0.7145 | 29.7775 | 12.8084 | 0 | 0.0652 | 0.2087 | 0.0587 | 0.0198 | 42.9382 | 0.0348 | 0.4808 | 0.5165 |
| 327 | Nonmetallic mineral products (incl. glass fiber) | 1.8704 | 1.0763 | 1.799 | 77.295 | 23.6123 | 0.3932 | 0.1162 | 0.1571 | 0.551 | 0.4477 | 102.573 | 0.083 | 1.8704 | 1.0763 |
| 3311 | Iron and steel mills and steel products | 0.7805 | 0.991 | 1.6499 | 12.6512 | 30.0595 | 0.0241 | 0.3542 | 0 | 0.2235 | 0.0627 | 43.3751 | 0.0351 | 0.693 | 0.9889 |
| 3313 | Aluminum and other nonferrous metals | 0.5962 | 0.7759 | 1.4287 | 38.4836 | 26.9923 | 0 | 0 | 0.3779 | 0.3828 | 0 | 66.2367 | 0.0536 | 0.5962 | 0.7759 |
| 332 | Fabricated metal products | 0.3644 | 0.3993 | 0.5557 | 23.4929 | 25.8018 | 1.6151 | 0.4388 | 0.6956 | 0.5939 | 0.482 | 53.1202 | 0.043 | 0.3685 | 0.3874 |
| 333 | Machinery (incl. marine engines) | 0.259 | 0.2649 | 0.3216 | 36.0405 | 26.5756 | 0 | 0.0009 | 0.0025 | 2.0949 | 0 | 64.7143 | 0.0524 | 0.2534 | 0.2601 |
| 334 | Computer, navigation and electronic products | 0.1161 | 0.1349 | 0.2139 | 5.5692 | 3.6119 | 0.2715 | 0.2679 | 0.4349 | 0.3517 | 0.278 | 10.7851 | 0.0087 | 0.1145 | 0.1317 |
| 335 | Electrical equipment, appliances and components | 0.2596 | 0.2805 | 0.4043 | 12.4097 | 14.6876 | 1.0417 | 0.0879 | 0 | 0.0656 | 0 | 28.2925 | 0.0229 | 0.2736 | 0.2883 |
| 336OT | Motor vehicles, aircraft and other transportation equipment | 0.3067 | 0.3034 | 0.3299 | 0 | 0 | 0.0433 | 0 | 0.0455 | 0.1334 | 0 | 0.2222 | 0.0002 | 0.3067 | 0.3034 |
| 33MS | Furniture and miscellaneous manufacturing | 0.2196 | 0.2394 | 0.3091 | 6.808 | 0.5928 | 0.2151 | 0.2124 | 0.3347 | 1.484 | 0.201 | 9.848 | 0.008 | 0.2162 | 0.2316 |
| 42 | Wholesale trade (other than marine) | 0.13 | 0.1348 | 0 | 4.1592 | 3.5005 | 0.5578 | 0.8512 | 0.8342 | 0.7539 | 0.5598 | 11.2166 | 0.0091 | 0.1301 | 0.1348 |
| 44RT | Retail trade (other than marine) | 0.1262 | 0.1384 | 0 | 0 | 0 | 0.0257 | 0.0295 | 0 | 0.0086 | 0.025 | 0.0889 | 0.0001 | 0.1261 | 0.1384 |
| 481 | Air transportation | 0.9886 | 1.0419 | 1.1424 | 3.1661 | 4.1698 | 1.688 | 1.6943 | 2.5096 | 12.3707 | 6.7315 | 32.33 | 0.0262 | 0.9886 | 1.0419 |
| 483 | Water transportation (other than charter) | 1.2708 | 1.1926 | 1.3088 | 0.2771 | 0.1829 | 0.0209 | 0 | 0.3692 | 0 | 0 | 0.8501 | 0.0007 | 1.2708 | 1.1926 |
| 484 | Truck transportation | 0.7844 | 0.8582 | 0.9399 | 12.7806 | 5.4369 | 2.2801 | 19.462 | 11.3612 | 2.9764 | 2.2731 | 56.5703 | 0.0458 | 0.812 | 0.8691 |
| 48OT | Rail, pipeline, transit, warehousing and support activities | 0.2583 | 0.3526 | 0.3849 | 1.6594 | 2.1513 | 0.7372 | 8.2027 | 1.2376 | 0.9742 | 0.7513 | 15.7136 | 0.0127 | 0.2352 | 0.3327 |
| 51 | Information | 0.0756 | 0.0774 | 0.0833 | 1.1045 | 1.3046 | 0.5229 | 0.5543 | 1.118 | 0.6897 | 0.8835 | 6.1775 | 0.005 | 0.0757 | 0.0775 |
| 52 | Finance and insurance | 0.0777 | 0.0789 | 0.0853 | 1.2483 | 2.4278 | 1.5887 | 1.0964 | 1.9584 | 3.4313 | 1.136 | 12.887 | 0.0104 | 0.0777 | 0.0789 |
| 53 | Real estate, rental and leasing | 0.0984 | 0.1083 | 0 | 1.8885 | 6.4679 | 5.6463 | 3.0625 | 5.5113 | 1.4934 | 2.74 | 26.8099 | 0.0217 | 0.0982 | 0.1082 |
| 54 | Professional, scientific and technical services | 0.0727 | 0.0732 | 0.0794 | 1.7567 | 1.5528 | 1.1818 | 1.9641 | 3.2185 | 1.8238 | 2.4036 | 13.9012 | 0.0113 | 0.072 | 0.0725 |
| 5556 | Management, administrative and support services | 0.0838 | 0.0881 | 0.0957 | 2.4881 | 6.7685 | 2.2591 | 2.4937 | 2.8279 | 2.7872 | 1.5051 | 21.1295 | 0.0171 | 0.084 | 0.0884 |
| 562 | Waste management and remediation | 1.4558 | 1.2393 | 0 | 4.8026 | 26.8782 | 10.7439 | 2.0112 | 2.794 | 2.6457 | 1.9097 | 51.7853 | 0.0419 | 1.4558 | 1.2393 |
| 6162 | Education, health care and social assistance | 0.096 | 0.1076 | 0 | 0.0297 | 0 | 0 | 0.0213 | 0 | 0 | 0 | 0.051 | 0 | 0.0952 | 0.1063 |
| 71 | Arts, recreation and amusement (other than marinas) | 0.128 | 0.142 | 0.1547 | 0.0689 | 0.0896 | 0.0302 | 0.0399 | 0 | 0 | 0 | 0.2286 | 0.0002 | 0.1186 | 0.1312 |
| 72 | Accommodation and food services | 0.2559 | 0.2839 | 0.3069 | 1.8679 | 2.3127 | 0.8531 | 0.8556 | 1.2697 | 1.1624 | 0.8777 | 9.1991 | 0.0074 | 0.2604 | 0.2895 |
| 81 | Other services, except government | 0.0933 | 0.1016 | 0.1099 | 0.4919 | 1.4262 | 0.2391 | 0.2475 | 0.4232 | 0.3339 | 0.2496 | 3.4114 | 0.0028 | 0.0917 | 0.0997 |
| GOV | Government | 0.1244 | 0.1438 | 0 | 0.2822 | 0.3559 | 0.1333 | 0.1467 | 0.2068 | 0.1673 | 0.1454 | 1.4377 | 0.0012 | 0.1244 | 0.1438 |
| MT1 | Boat building | 0 | 0.4459 | 0.4406 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.455 |
| MT2 | Boatyards, ship repair and refit | 0 | 0.3646 | 0.3707 | 0.7131 | 2.3234 | 0.3055 | 0 | 0.7959 | 2.2193 | 0.247 | 6.6043 | 0.0053 | 0 | 0.3729 |
| MT3 | Marinas and dry storage | 0 | 0.2672 | 0 | 0.0238 | 0.0991 | 0 | 0.0114 | 0.1648 | 0.3788 | 0.0403 | 0.7181 | 0.0006 | 0 | 0.2672 |
| MT4 | Marine wholesale distribution | 0 | 0.1743 | 0 | 1.0235 | 1.9635 | 0.1355 | 0 | 0.1618 | 0.4451 | 0 | 3.7293 | 0.003 | 0 | 0.1743 |
| MT5 | Boat dealers and chandleries | 0 | 0.1839 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.1825 |
| MT6 | Yacht charter and crewed excursions | 0 | 1.2167 | 1.329 | 0 | 0 | 0 | 0 | 0 | 0 | 0.331 | 0.331 | 0.0003 | 0 | 1.2167 |
| MT7 | Yacht brokerage, survey and naval architecture | 0 | 0.1378 | 0.1491 | 0.4419 | 0.2728 | 0 | 0 | 0 | 0.3615 | 0 | 1.0763 | 0.0009 | 0 | 0.1008 |
|   | Total, equals supplier emissions on Results |   |   |   | 437.591 | 389.937 | 115.412 | 65.6973 | 80.1585 | 109.435 | 37.1526 | 1235.38 |   |   |   |
|   | of which goods (codes 111CA to 212 and 311FT to 33MS) |   |   |   | 353.652 | 239.853 | 8.5434 | 6.9104 | 8.7468 | 66.2916 | 4.4984 | 688.496 |   |   |   |
|   | of which electricity (code 2211) |   |   |   | 40.974 | 75.947 | 66.6446 | 14.9045 | 32.8464 | 6.519 | 8.686 | 246.522 |   |   |   |
|   | of which services and everything else |   |   |   | 42.9648 | 74.1373 | 40.2244 | 43.8823 | 38.5653 | 36.6244 | 23.9682 | 300.367 |   |   |   |
| The supplier multiplier of an industry counts its own emissions and those of everyone upstream of it, at home and abroad, other than the seven segments. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Comparison**

| Standing against the regional inventory and the 2019 study |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Regional inventory, 2023, million metric tons CO2e |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub-sector | Scope 1 | Scope 2 | Scope 3 | In BASIC? | Counted in BASIC |   |   |   |   |   |   |   |   |   |
| I.1 Residential buildings | 0.31 | 10.94 | 0.55 | S1+S2 | 11.25 |   |   |   |   |   |   |   |   |   |
| I.2 Commercial and institutional buildings | 0.98 | 10.67 | 0.53 | S1+S2 | 11.65 |   |   |   |   |   |   |   |   |   |
| I.3 Manufacturing and construction | 0.74 | 1.62 | 0.08 | S1+S2 | 2.36 |   |   |   |   |   |   |   |   |   |
| I.4.4 Energy generation supplied to the grid | 20.42 |   |   | No | 0 |   |   |   |   |   |   |   |   |   |
| I.8 Fugitive, natural gas systems | 0.19 |   |   | S1+S2 | 0.19 |   |   |   |   |   |   |   |   |   |
| II.1 On-road transportation | 23.9 | 0.19 | 0.01 | S1+S2 | 24.09 |   |   |   |   |   |   |   |   |   |
| II.2 Railways | 0.11 | 0.04 | 0 | S1+S2 | 0.15 |   |   |   |   |   |   |   |   |   |
| II.3 Waterborne navigation, in-boundary | 0.86 |   | 6.92 | S1+S2 | 0.86 |   |   |   |   |   |   |   |   |   |
| II.4 Aviation, in-boundary | 0.78 |   | 11.63 | S1+S2 | 0.78 |   |   |   |   |   |   |   |   |   |
| II.5 Off-road | 1.37 |   |   | S1+S2 | 1.37 |   |   |   |   |   |   |   |   |   |
| III.1 Solid waste, landfilled | 2.62 |   | 0.21 | S1+S3 | 2.83 |   |   |   |   |   |   |   |   |   |
| III.4 Wastewater | 0.36 |   |   | S1+S2 | 0.36 |   |   |   |   |   |   |   |   |   |
| IV.1 Industrial processes (cement, lime) | 1.62 |   |   | No | 0 |   |   |   |   |   |   |   |   |   |
| IV.2 Product use (refrigerants and other) | 2.35 |   |   | No | 0 |   |   |   |   |   |   |   |   |   |
| V Agriculture, forestry and other land use | 1.48 |   |   | No | 0 |   |   |   |   |   |   |   |   |   |
| Sum | 58.09 | 23.46 | 19.93 |   | 55.89 |   |   |   |   |   |   |   |   |   |
| Published BASIC total (headline) |   |   |   |   | 55.9 |   |   |   |   |   |   |   |   |   |
| The sum of the BASIC lines reproduces the published 55.9. Scope 1 summed over every line is what is physically emitted inside the three counties, power plants and cement included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. The footprint against the inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Value |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Our total, all places, million metric tons | 1.5663 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| emitted inside the three counties | 0.6371 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| emitted elsewhere | 0.9292 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Everything emitted inside the three counties, 2023 (Scope 1, all lines) | 58.09 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In-county part of our total as a share of that | 0.011 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not valid: our total as a share of the 55.9 headline | 0.028 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last line is the percentage the draft page asked for. It sets emissions released all over the world against an inventory of three counties, so it has no meaning and is not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The years differ (2025 against 2023). Airlines and shipping lines based here are counted in full by SFL2R but only within the boundary by the inventory; moving them out would lower the in-county share by less than 0.05 points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. From the 2019 study to the present estimate, kt CO2e |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Level after step | Change | How calculated |   |   |   |   |   |   |   |   |   |   |   |
| 2019 study as published, for 2018 | 5781.14 |   | Appendix B, Table B-2 |   |   |   |   |   |   |   |   |   |   |   |
| Leave out household spending of wages (induced) | 3585.6 | -2195.54 | Direct and indirect factors only. Task Order 3 asks for the segments and their supply chains |   |   |   |   |   |   |   |   |   |   |   |
| Count own revenue, not the price of goods resold and clients' vessels | 2293.22 | -1292.39 | 2018 census lines 15, 12c and 13 applied to the study's factors |   |   |   |   |   |   |   |   |   |   |   |
| Put 2018 dollars on the 2012 price basis of the study's factors | 2015.54 | -277.673 | Output price index 2018 and 2012 |   |   |   |   |   |   |   |   |   |   |   |
| Use charter's fuel instead of the water-transport average | 1554.76 | -460.779 | 2025 fuel per constant dollar applied to 2018 activity; fuel was not asked in 2018 |   |   |   |   |   |   |   |   |   |   |   |
| Count purchases between segments once | 1393 | -161.766 | Overlap measured with SFL2R at 2018 activity |   |   |   |   |   |   |   |   |   |   |   |
| Newer model, two regions, import factors, AR5 gases (remainder) | 1455.6 | 62.599 | What is left. 2018 activity with the present method in full |   |   |   |   |   |   |   |   |   |   |   |
| More activity in 2025 than in 2018 | 1566.29 | 110.693 | Own revenue in constant dollars, 2025 against 2018 |   |   |   |   |   |   |   |   |   |   |   |
| Present estimate, 2025 | 1566.29 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The size of each step depends on the order in which the steps are taken. The two ends do not. Because the same emission rates are used for both years, the 2018 to 2025 change shows growth in activity only; it cannot show cleaner or dirtier practice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working for part 3 (2018) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Own revenue 2018, USD m | Index 2018 | In 2022 USD m | Present method, kt | Standalone, kt | Study factor, direct | Study direct on receipts, kt | Study indirect on receipts, kt | Study induced on receipts, kt | Study total, kt | Direct + indirect on own revenue, kt | Same, in 2012 USD, kt | Study factor, indirect | Study factor, induced |
| Boat building | 889 | 77.6 | 1145.62 | 483.87 | 506.545 | 0.074 | 65.786 | 442.722 | 205.359 | 713.867 | 508.508 | 437.736 | 0.498 | 0.231 |
| Boatyards, ship repair and refit | 1037.2 | 81.4 | 1274.2 | 402.817 | 455.296 | 0.083 | 86.0876 | 416.954 | 277.97 | 781.012 | 503.042 | 438.153 | 0.402 | 0.268 |
| Marinas and dry storage | 375.6 | 79.8 | 470.677 | 123.659 | 129.182 | 0.058 | 27.405 | 139.86 | 105.84 | 273.105 | 132.962 | 113.635 | 0.296 | 0.224 |
| Marine wholesale distribution | 411.9 | 80.9 | 509.147 | 83.5777 | 84.1159 | 0.083 | 132.493 | 272.967 | 300.104 | 705.565 | 104.623 | 93.8888 | 0.171 | 0.188 |
| Boat dealers and chandleries | 612.4 | 76.9 | 796.359 | 116.928 | 139.507 | 0.079 | 212.202 | 504.987 | 486.184 | 1203.37 | 163.511 | 147.351 | 0.188 | 0.181 |
| Yacht charter and crewed excursions | 469.2 | 81.2 | 577.832 | 206.61 | 257.431 | 1.386 | 650.311 | 174.542 | 114.016 | 938.869 | 824.854 | 735.461 | 0.372 | 0.243 |
| Yacht brokerage, survey and naval architecture | 415.8 | 83.6 | 497.368 | 38.1361 | 45.2865 | 0.017 | 58.2675 | 401.017 | 706.065 | 1165.35 | 55.7172 | 49.3191 | 0.117 | 0.206 |
| All segments | 4211.1 |   | 5271.2 | 1455.6 | 1617.36 |   | 1232.55 | 2353.05 | 2195.54 | 5781.14 | 2293.22 | 2015.54 |   |   |
| Real growth of own revenue, 2018 to 2025 |   |   | 0.0794 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Reliability**

| How far the estimate can be relied upon |   |   |   |   |
|---|---|---|---|---|
| 1. Margin of error, kt CO2e |   |   |   |   |
| Component | Size | Relative standard error | Standard error | Basis for the error |
| Charter fuel | 148.806 | 0.07 | 10.4164 | Census Notes: 7 percent on diesel |
| Other segments' fuel and refrigerants | 182.1 | 0.1 | 18.21 | Judgment; no error is published |
| Suppliers: what the segments buy | 1235.38 | 0.12 | 148.246 | Meridian documentation, section 8: near 12 percent on the larger marine inputs. Taken as common to all inputs, which is cautious |
| Suppliers: 2022 technology, prices and emission rates applied to 2025; import factors | 1235.38 | 0.1 | 123.538 | Judgment; not quantified by Meridian |
| Own revenue (census response 61 to 88 percent of receipts) | 1235.38 | 0.05 | 61.7692 | Judgment; no error is published |
| Combined standard error (errors taken as independent) |   |   | 203.701 |   |
| Margin at two standard errors, percent of total |   |   | 0.2601 |   |
| Low end, million metric tons |   |   | 1.1589 |   |
| High end, million metric tons |   |   | 1.9737 |   |
| Three of the five errors are judgment, so the margin is indicative. It is stated as "about 25 percent" in the memorandum and on the page. |   |   |   |   |
| 2. What happens to the total if one thing is done differently, kt CO2e |   |   |   |   |
| Alternative | Total | Change | Change, percent | Comment |
| Use SFL2R satellite values for the segments' own emissions, not fuel | 2202.93 | 636.639 | 0.4065 | Charter would be charged with cargo-ship fuel rates |
| Do not adjust 2025 dollars to 2022 prices | 1702.29 | 136.003 | 0.0868 | Inflation would be read as activity |
| Add the seven standalone footprints | 1748.06 | 181.77 | 0.1161 | Work passed between segments would be counted twice |
| Use receipts (line 12) in place of own revenue | 2384.83 | 818.543 | 0.5226 | Boats passing through dealers and brokers would be treated as services they produce |
| All four together | 3891.57 | 2325.28 | 1.4846 | Receipts, undeflated, satellites, standalone factors. The mechanical answer from the model files |
| Cut goods bought by boat builders and boatyards to census line 16 | 1479.95 | -86.3451 | -0.0551 | SFL2R gives these two more materials than they reported. See part 4 |
| Leave out refrigerants | 1551.12 | -15.1672 | -0.0097 | Not asked in the census |
| Charter diesel 14 percent higher (two standard errors) | 1586.55 | 20.2618 | 0.0129 |   |
| 3. Left out of the total, with their rough size, kt CO2e |   |   |   |   |
| Item | Low | High |   | How estimated |
| Fuel sold at marina docks and burned in customers' vessels | 325.301 | 325.301 |   | Gallons in census Table 2 memo line. Part was sold to charter vessels and is already in the total. |
| Making of the boats, engines and parts that distributors and dealers resell | 1381.35 | 1513.1 |   | Distributors at machinery factors; dealers at boat-building factors, less USD 665.7 million bought from segments here (census Table 4b). Assumes all goods are new. Used boats would lower it. |
| Factors, kg CO2e per 2022 USD |   |   |   |   |
| Machinery (lower and higher of US-made and imported) | 0.2601 | 0.3216 |   |   |
| Boat building (lower and higher of US-made and imported) | 0.4406 | 0.4552 |   |   |
| Emissions from making goods that a trader passes on belong to the goods. Input-output accounts measure trade by its margin for this reason. Some other methods, such as corporate Scope 3 reporting, would include them; the total would then be about twice as large. |   |   |   |   |
| Also outside: buildings, travel lifts and other equipment bought as investment (SFL2R holds these in final demand), and household spending of wages. |   |   |   |   |
| 4. Does SFL2R describe the segments as the census does? |   |   |   |   |
| Materials consumed as share of output | SFL2R goods bought | Census line 16 | Census / SFL2R | Comment |
| Boat building | 0.5316 | 0.4909 | 0.9235 | Near, SFL2R slightly higher |
| Boatyards, ship repair and refit | 0.3305 | 0.2488 | 0.7528 | SFL2R higher by about a third; boatyards may be overstated |
| Marinas and dry storage | 0.036 | 0.0632 | 1.7573 |   |
| Marine wholesale distribution | 0.0232 | 0.0303 | 1.3082 |   |
| Boat dealers and chandleries | 0.0201 | 0.0604 | 3.0102 |   |
| Yacht charter and crewed excursions | 0.1439 | 0.1525 | 1.0599 | Near |
| Yacht brokerage, survey and naval architecture | 0.0156 | 0.0105 | 0.6745 |   |
| For the four trade and service segments goods are a small part of cost, so a wide ratio matters little. Line 16 is at invoice value and includes distributors' margins; SFL2R shows goods at the factory price. SFL2R was kept unadjusted, as the Task Order names it; the effect is in part 2. |   |   |   |   |
| Working for "all four together": standalone factor with satellite direct emissions, kg CO2e per 2022 USD |   |   |   |   |
| Segment | Factor |   |   |   |
| Boat building | 0.4601 |   |   |   |
| Boatyards, ship repair and refit | 0.3634 |   |   |   |
| Marinas and dry storage | 0.2624 |   |   |   |
| Marine wholesale distribution | 0.17 |   |   |   |
| Boat dealers and chandleries | 0.1713 |   |   |   |
| Yacht charter and crewed excursions | 1.3001 |   |   |   |
| Yacht brokerage, survey and naval architecture | 0.0962 |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All checks | ALL PASS |   |   |   |   |   |   |   |
| Check | Value 1 | Value 2 | Difference | Result | What it shows |   |   |   |
| Total by segment = total by place, kt | 1566.29 | 1566.29 | 0 | PASS | Nothing lost between the two breakdowns |   |   |   |
| Total recomputed by a second route, kt | 1566.29 | 1566.29 | 0 | PASS | Ordinary Leontief inverse driven by sales outside the seven segments. See working to the right |   |   |   |
| Supplier emissions by industry = by product purchased, kt | 1235.38 | 1235.38 | 0 | PASS | SupplyChain and Purchases agree |   |   |   |
| L\_net: largest error in (I - A\*) x L\_net = I, SFL marine columns and all rows | 0 | 0 | 0 | PASS | Inverse is exact |   |   |   |
| SFL output: make table rows = value-added sheet, USD m | 795399 | 795399 | 0 | PASS | Copied accounts balance |   |   |   |
| RUS output: make table rows = value-added sheet, USD m | 42,841,679.14 | 42,841,679.14 | 0 | PASS | Copied accounts balance |   |   |   |
| SFL commodities: output = use + final demand, USD m | 795399 | 795399 | 0 | PASS | Copied accounts balance |   |   |   |
| RUS commodities: output = use + final demand, USD m | 42,841,679.14 | 42,841,679.14 | 0 | PASS | Copied accounts balance |   |   |   |
| SFL inputs + value added = output, USD m | 795399 | 795399 | 0 | PASS | Copied accounts balance |   |   |   |
| Largest SFL column sum of A plus value-added share = 1 (power, 2211) | 1 | 1 | 0 | PASS | A matrix keeps the column balance |   |   |   |
| Census receipts add to the published total, USD m (warns if revised) | 15421.5 | 15421.5 | 0 | PASS | Inputs as received |   |   |   |
| Brokerage: line 12 = 12c + 12d, USD m | 4801.4 | 4801.4 | 0 | PASS | Keep the four brokerage entries consistent |   |   |   |
| Charter location shares add to 1 | 1 | 1 | 0 | PASS |   |   |   |   |
| Inventory BASIC lines add to the published total, million metric tons | 55.89 | 55.9 | -0.01 | PASS | Inventory read correctly | Working for the second route |   |   |
| 2019 study Table B-2 total reproduced, kt | 5781.14 | 5781 | 0.1402 | PASS | Study read correctly | Code | Standalone factor | Sales outside the seven, 2022 USD m |
|   |   |   |   |   |   | MT1 | 0.4422 | 1097.17 |
|   |   |   |   |   |   | MT2 | 0.3573 | 1120.95 |
|   |   |   |   |   |   | MT3 | 0.2745 | 381.736 |
|   |   |   |   |   |   | MT4 | 0.1652 | 434.982 |
| Margins kept by the trade segments (warns if line 12 is revised without line 15) |   |   |   |   |   | MT5 | 0.1752 | 804.181 |
| Segment | Margin 2025 | Margin 2018 | Difference | Result |   | MT6 | 0.4455 | 717.605 |
| Marinas and dry storage | 0.8237 | 0.7949 | 0.0288 | PASS |   | MT7 | 0.0911 | 476.856 |
| Marine wholesale distribution | 0.2469 | 0.258 | -0.0112 | PASS |   |   |   |   |
| Boat dealers and chandleries | 0.2214 | 0.228 | -0.0066 | PASS |   |   |   |   |
| Purchases between segments, 2025 USD million: SFL2R against census Table 4a (information only) |   |   |   |   |   |   |   |   |
| Selling segment | SFL2R, scaled to 2025 | Census T4a, invoice value | Census, at margin for trade |   |   |   |   |   |
| Boat building | 0 | 16.5 | 16.5 |   |   |   |   |   |
| Boatyards, ship repair and refit | 389.474 | 337 | 337 |   |   |   |   |   |
| Marinas and dry storage | 153.621 | 168.4 | 138.706 |   |   |   |   |   |
| Marine wholesale distribution | 119.199 | 483.2 | 119.285 |   |   |   |   |   |
| Boat dealers and chandleries | 0 | 99.8 | 22.0963 |   |   |   |   |   |
| Yacht charter and crewed excursions | 3.1853 | 5.1 | 5.1 |   |   |   |   |   |
| Yacht brokerage, survey and naval architecture | 73.149 | 68.3 | 68.3 |   |   |   |   |   |
| All | 738.628 | 1178.3 | 706.988 |   |   |   |   |   |
| Table 4a is at invoice value, so it contains the goods passing through distributors and dealers. At margin it is close to what SFL2R holds. Table 4a is therefore a test of the netting, not an input to it. Table 4b (resale) needs no adjustment once trade is measured by margin. |   |   |   |   |   |   |   |   |

**Sheet: D\_SFL**

| Step 3. Market shares, SFL: industry share of each commodity produced in the region |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D = Make / column total of Make (industry technology assumption). Rows industries, columns commodities. Columns sum to 1, or 0 where the region does not make the commodity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Industry | 111CA | 113FF | 211 | 212 | 2211 | 2212 | 2213 | 23 | 311FT | 313TT | 321 | 322 | 324 | 3251 |
| 111CA | Crop and animal production | 1 | 0.1003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 113FF | Forestry, fishing and related activities | 0 | 0.8997 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 211 | Oil and gas extraction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 212 | Mining, except oil and gas | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2211 | Electric power generation, transmission and distribution | 0 | 0 | 0 | 0 | 0.9539 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2212 | Natural gas distribution | 0 | 0 | 0 | 0 | 0.003 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2213 | Water, sewage and other systems | 0 | 0 | 0 | 0 | 0 | 0 | 0.7956 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | Construction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 311FT | Food, beverage and tobacco products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 313TT | Textile mills, textile products and canvas | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 321 | Wood products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 322 | Paper products and printing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 324 | Petroleum and coal products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9526 | 0.0123 |
| 3251 | Basic chemicals, resins and synthetic fibers | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0474 | 0.7935 |
| 3255 | Pharmaceuticals, paints, coatings and other chemical products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.1942 |
| 326 | Plastics and rubber products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 327 | Nonmetallic mineral products (incl. glass fiber) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3311 | Iron and steel mills and steel products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3313 | Aluminum and other nonferrous metals | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 332 | Fabricated metal products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 333 | Machinery (incl. marine engines) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 334 | Computer, navigation and electronic products | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 335 | Electrical equipment, appliances and components | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 336OT | Motor vehicles, aircraft and other transportation equipment | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 33MS | Furniture and miscellaneous manufacturing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 42 | Wholesale trade (other than marine) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 44RT | Retail trade (other than marine) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 481 | Air transportation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 483 | Water transportation (other than charter) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 484 | Truck transportation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 48OT | Rail, pipeline, transit, warehousing and support activities | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 51 | Information | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 52 | Finance and insurance | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 53 | Real estate, rental and leasing | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 54 | Professional, scientific and technical services | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5556 | Management, administrative and support services | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 562 | Waste management and remediation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6162 | Education, health care and social assistance | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 71 | Arts, recreation and amusement (other than marinas) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 72 | Accommodation and food services | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 81 | Other services, except government | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GOV | Government | 0 | 0 | 0 | 0 | 0.0431 | 0 | 0.2044 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT1 | Boat building | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT2 | Boatyards, ship repair and refit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT3 | Marinas and dry storage | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT4 | Marine wholesale distribution | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT5 | Boat dealers and chandleries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT6 | Yacht charter and crewed excursions | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MT7 | Yacht brokerage, survey and naval architecture | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Total | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

… (more columns in the original file)

… (17 more sheets in the original file: D\_RUS, A\_matrix, L\_net, L\_full, Make\_SFL, Make\_RUS, Use\_SFL\_fromSFL, Use\_SFL\_fromRUS, Use\_SFL\_imports, Use\_RUS\_fromSFL, Use\_RUS\_fromRUS, Use\_RUS\_imports, FinalDemand, ValueAdded, GHG\_SFL, GHG\_RUS, ImportFactors)

## 26-017\_memorandum\_footprint\_2025.docx

[Open the file](output/26-017_memorandum_footprint_2025.docx) · Word document, 130 KB

**To:** Nicholas Campbell **From:** Jordan **Copy:** Evelyn Martinez **Date:** 19 August 2026

**Subject:** Greenhouse gas footprint of the marine trades, 2025 (project 26-017, Task Order 3)

#### Result

In 2025 the seven marine segments and their suppliers caused about **1.6 million metric tons** of greenhouse gases, measured as carbon dioxide equivalent. The figure is good to about 25 percent either way, so the true value probably lies between 1.2 and 2.0 million. About one-fifth comes from the segments' own fuel and refrigerants. Four-fifths comes from suppliers.

Page 14 is ready to print as attached. Several statements in Mr. Bennett's draft are not supported by the results, chiefly the percentage drop since 2019 and the credit given to cleaner engines. They have been changed, and page 3 gives the reasons.

| **Thousand metric tons, 2025**                 | **Own emissions** | **Suppliers** | **Total** | **Share, %** | **Taken alone\*** |
|------------------------------------------------|-------------------|---------------|-----------|--------------|-------------------|
| Boat building                                  | 32                | 438           | 470       | 30           | 492               |
| Boatyards, ship repair and refit               | 58                | 390           | 448       | 29           | 506               |
| Marinas and dry storage                        | 23                | 115           | 138       | 9            | 144               |
| Marine wholesale distribution                  | 24                | 66            | 90        | 6            | 90                |
| Boat dealers and chandleries                   | 41                | 80            | 121       | 8            | 145               |
| Yacht charter and crewed excursions            | 149               | 109           | 258       | 16           | 322               |
| Yacht brokerage, survey and naval architecture | 4                 | 37            | 41        | 3            | 49                |
| **All marine trades**                          | **331**           | **1,235**     | **1,566** | **100**      | **–**             |

\* When one segment buys from another, the emissions stay with the seller, so the lines add to the total (shares are rounded). "Taken alone" adds what the segment buys from the other six. Use it to speak about one segment. These figures overlap and must not be added.

Boat building and boatyards carry nearly 60 percent because they use the most materials: resin, glass fiber, aluminum, steel and engines. Charter is third, and over half of its figure is its own fuel. Dealers and brokers together carry 10 percent. The fuel the segments burn and the electricity they buy make up 37 percent of the total. Those are the parts owners can act on directly.

#### Where the gases are emitted, and by whom

| **Place of emission, thousand metric tons** | **Own emissions** | **Suppliers** | **Total** | **Share, %** |
|---------------------------------------------|-------------------|---------------|-----------|--------------|
| Three counties                              | 248               | 390           | 637       | 41           |
| Rest of the United States                   | 27                | 511           | 538       | 34           |
| Abroad                                      | 57                | 335           | 392       | 25           |
| **Total**                                   | **331**           | **1,235**     | **1,566** | **100**      |

Charter fuel is placed where the vessels' logs show it was burned: 38 percent of it in the Bahamas and the Caribbean. Suppliers are placed where they are based. The ten industries below emit the most on the marine trades' account. Together they make up 53% of the total.

|     | **Industry**                             | **Thousand tons** |     | **Industry**                         | **Thousand tons** |
|-----|------------------------------------------|-------------------|-----|--------------------------------------|-------------------|
| 1   | Electric power, three counties           | 222               | 6   | Waste management, three counties     | 49                |
| 2   | Yacht charter, three counties            | 149               | 7   | Oil and gas extraction, rest of U.S. | 47                |
| 3   | Electric power, rest of U.S.             | 122               | 8   | Boat dealers, three counties         | 41                |
| 4   | Basic chemicals and resins, rest of U.S. | 68                | 9   | Truck transportation, rest of U.S.   | 37                |
| 5   | Boatyards, three counties                | 58                | 10  | Iron and steel, rest of U.S.         | 36                |

#### How the result was reached

The method starts from a table, for 2022, of what every industry here and in the rest of the country buys from every other (the SFL2R model). For each dollar a boatyard earns, the model follows the yard's purchases, then its suppliers' purchases, and so on to the end of the chain, and applies the emissions per dollar of each industry. Imports carry an average factor for the product. The first three of the four steps below decide the answer. Without them the same files would give 3.9 million tons.

1.  **Own revenue, not sales.** A dealer who sells a \$1 million boat did not build it. Dealers, distributors and marinas are counted at receipts less the cost of goods resold, and brokers at commissions and fees. Sales of \$15.4 billion become own revenue of \$6.3 billion. That is then restated in 2022 prices to match the model.

2.  **The segments' own fuel.** Own emissions come from the gallons reported in our census, with U.S. EPA factors. The model has only an average for all water transport, cargo and cruise ships included. It would have charged charter with five times the fuel it burns.

3.  **No counting twice.** A yard's work on a charter boat would appear under both. Adding the seven "taken alone" figures would give 1.75 million. The total counts each purchase once.

4.  **Suppliers only.** Household spending of wages is left out, as the Task Order asks.

#### How far it can be relied upon

**Firm:** the overall size, the lead of builders and yards, and the finding that suppliers outweigh own operations. Charter fuel carries a census error of 7 percent.

**Less firm:** the supplier figures. The model describes 2022, and its marine purchases carry an error near 12 percent. The 25 percent margin also includes our own judgment of errors that nobody has measured. The model gives builders and yards more materials than they reported to us, and their own figures would lower the total by about 6 percent. In the list of ten, positions 8 to 15 are too close to rank with confidence. Boat dealers appear there only because of a retail-average figure for refrigerants.

**Left out:** the making of boats, engines and parts that are produced elsewhere and resold here, very roughly 1.4 to 1.5 million tons if all were new, and about 0.3 million tons from fuel that marinas sell to customers. Those emissions belong to the goods, not to the trade in them. A wider definition would about double the total, so the page states the exclusion.

#### Against the regional inventory

The inventory's headline of 55.9 million tons counts fuel and waste emissions in the three counties, plus the power used there. Nearly 60 percent of our total is emitted elsewhere, so dividing 1.6 by 55.9 would compare unlike things. The fair comparison is our 0.64 million tons inside the counties against everything released there in 2023, which is 58.1 million tons when the inventory's in-county lines are added up, power plants and cement included. That is **about 1 percent**.

#### Against the 2019 study

The 2019 study reported 5.8 million tons for 2018. The present figure is lower because it measures something different, not because emissions fell. Million metric tons:

(picture)

On the present method 2018 comes to about 1.5 million tons, and 2025 is about 8 percent higher because the trades did about 8 percent more business after inflation. This does not show that practice became cleaner or dirtier. The 2018 census did not ask for fuel, so the same emission rates had to be used for both years. Steps are rounded, and their size depends somewhat on the order in which they are taken.

#### Changes to Mr. Bennett's wording on page 14

| **Draft**                                                                                    | **As printed**                                                               | **Reason to give him**                                                                                                                                                                          |
|----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \$15.4 billion in sales                                                                      | Kept, as is the sales column. Own revenue of \$6.3 billion added             | The sales figure includes \$4.6 billion of clients' boats and \$4.9 billion of goods resold. The emissions rest on own revenue.                                                                 |
| \[ \] percent of all the greenhouse gases emitted in South Florida                           | 0.6 million tons emitted here, about 1 percent                               | Most of the total is emitted elsewhere and is not in any South Florida count.                                                                                                                   |
| \[ \] percent less than the 2019 study. Cleaner engines, yards and power made the difference | Removed. The page says the two cannot be compared                            | The methods differ. No data show a reduction or its cause. Any reader of the 2019 appendix could see this.                                                                                      |
| Most of the total comes from our members' own engines, yards and docks                       | One-fifth from our own, one-sixth from electricity we buy. Both in our hands | Four-fifths comes from suppliers. His point about control is kept where it holds. "Members" became "our" because non-members are counted.                                                       |
| Dealers and brokerages are the largest source                                                | Boat building and boatyards                                                  | Dealers and brokers have the most sales but only 10 percent of emissions.                                                                                                                       |
| Every \$1 million in marine sales                                                            | Every \$1 million of our own revenue: 250 tons                               | On sales it would be about 100 tons, which understates the rate because most of those sales are goods and boats passed through. It is an average: brokerage is near 70, boat building near 390. |
| Source line and draft marks                                                                  | Accuracy, exclusions and rounding stated. Draft marks removed                | Our name is given as the source, so the limits must be on the page. The table is rounded to the nearest ten thousand tons for the same reason. The text is within the 230 words.                |

#### To settle before the page goes to print

- **Fuel factors.** The EPA factors were not in the project folder and were entered without a source file. They should be checked against the current EPA table. An error is unlikely to move the total by more than 1 percent.

- **What the total leaves out.** If the board expects the footprint to include the boats its members sell, it should hear from us first that it does not, and that including them would about double the figure.

- **A last revision of receipts or fuel.** The workbook recalculates, and its sheet "Page14" shows whether each printed figure still holds. Dealers, distributors and marinas should revise receipts and cost of goods resold together.

## Working\_Waterfront\_2026\_p14.docx

[Open the file](output/Working_Waterfront_2026_p14.docx) · Word document, 37 KB

WORKING WATERFRONT 2026 \| page 14

**Our carbon footprint**

In 2025 the marine trades of Miami-Dade, Broward and Palm Beach counties recorded \$15.4 billion in sales. Of that, \$6.3 billion was our own revenue. The rest was goods resold and clients' boats. Through our own operations and our supply chains we were responsible for about 1.6 million metric tons of greenhouse gases.

About 0.6 million tons of that was emitted in the three counties, equal to about 1 percent of all the greenhouse gases emitted here in 2023.

The total cannot be compared with the 5.8 million metric tons in our 2019 study, which also counted goods we resell and the household spending of wages.

About one-fifth of the total comes from our own engines, yards and docks, and one-sixth from electricity we buy. Both are in our hands to reduce. Boat building and boatyards use the most materials and are the largest sources, with 59 percent.

**Every \$1 million of our own revenue carries about 250 metric tons of greenhouse gases.**

| **Segment**                                    | **Sales 2025, \$ million** | **Emissions, thousand metric tons** | **Share of total, percent** |
|------------------------------------------------|----------------------------|-------------------------------------|-----------------------------|
| Boat building                                  | 1,214.6                    | 470                                 | 30                          |
| Boatyards, ship repair and refit               | 1,618.3                    | 450                                 | 29                          |
| Marinas and dry storage                        | 745.2                      | 140                                 | 9                           |
| Marine wholesale distribution                  | 2,352.7                    | 90                                  | 6                           |
| Boat dealers and chandleries                   | 3,906.4                    | 120                                 | 8                           |
| Yacht charter and crewed excursions            | 782.9                      | 260                                 | 16                          |
| Yacht brokerage, survey and naval architecture | 4,801.4                    | 40                                  | 3                           |
| **All marine trades**                          | **15,421.5**               | **1,570**                           | **100**                     |

*Accurate to about 25 percent. Excludes the making of goods we resell and the fuel we sell. Shares are rounded. Source: Ibis Key Economics, Inc., for the Tri-County Marine Trades Association.*
