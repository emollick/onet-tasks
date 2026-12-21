# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Plastic-Free\_Parcel\_LCA\_Workbook.xlsx

[Open the file](output/Plastic-Free_Parcel_LCA_Workbook.xlsx) · Excel workbook, 503 KB

**Sheet: Read me**

| Plastic-Free Parcel: life cycle comparison for Omaha |   |   |
|---|---|---|
| Prepared for Gregory Spencer and the Packaging Steering Committee meeting of May 21, 2026. Issued May 19, 2026. |   |   |
| The question | Is the Plastic-Free Parcel proposal better for the environment overall, and which of its five changes do the good? |   |
| The answer | As issued May 19: no. The full proposal removes all the plastic but adds 738 t CO2e a year and is worse on water, eutrophication and landfill. 50% recycled poly mailers + paper tape + lighter board, with air pillows and nine carton sizes kept, is better than today on every measure. See Results. |   |
| Scenarios | Today, the full proposal, each change alone, the two quoted mailers, the recommended package, and a route that meets the 80% plastic commitment as worded. |   |
| To change a weight | Go to In\_Packaging and type over a yellow cell. The strip at the top of that tab shows the new result. Nothing else needs touching. |   |
| To try another mix | Go to Scenarios and use the drop-down lists in row 18. It shows on Results as "Your own mix". |   |
| Method | Library v2026-1 conventions: cut-off recycling, no energy credit, biogenic CO2 at zero, water as consumption, no carbon storage credit. One year of orders received undamaged. |   |
| 10% rule | The library treats gaps under 10% on the parts that differ as no clear difference. The model measures that on today's value of the parts that change. |   |
| Screening grade | These are US average factors. Good enough to rank the changes; not for a public claim. |   |
| Units | t = metric tons. GJ = 1,000 MJ. m3 = 1,000 L. |   |
| Model checks | All 14 checks OK |   |
| Cell colors | Yellow, blue text: input from a source file |   |
|   | Orange, blue text: judgment call or test setting |   |
|   | Black text on white: formula |   |
| Tab | What is on it | Source |
| Results | Totals, change from today, verdicts, chart |   |
| Results detail | Drivers, bridge, mailers side by side, plastic commitment, change 5 by size, stages |   |
| Tests | 27 tests, four indicators, and breakevens |   |
| Scenarios | Which packaging each scenario uses | Proposal v3; quote Q-26-0418 |
| In\_Packaging | Weights, sizes, fill and tape use, supplier miles | Packaging\_Specs\_May2026; quote Q-26-0418 |
| In\_Parcels | FY2025 volume by pack code | FY2025\_Omaha\_Parcels\_by\_Pack |
| In\_Damage | Pilot claims and the claim rates used | Pilot\_Results\_Feb-Mar2026 |
| In\_Trailers | Parcels or cube per trailer, linehaul miles | Tammy Jenkins email, 4/30/2026 |
| In\_Factors | The library, unchanged | LCA\_Factor\_Library\_v2026-1 |
| Assumptions | Judgment calls, switches and what is left out |   |
| Calc\_Factors, Calc\_Quantities, Calc\_Impacts | The working, step by step |   |
| Test\_Params, Test\_Factors, Test\_Runs | The working behind the tests |   |
| Checks | Reconciliations |   |
| Data\_FY2025 | The parcel extract as received | WMS run of 4/28/2026 |

**Sheet: Results**

| Plastic-Free Parcel: one year of Omaha parcels at FY2025 volume |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Mailers and cartons delivered undamaged, replacement parcels included. Live: follows every input tab. Final delivery and SIOC left out (they do not change). |   |   |   |   |   |   |   |   |   |   |
| 1. Totals | Carbon (t CO2e) | Fossil energy (GJ) | Water (m3) | Eutrophication (kg N eq) | Landfill (t) | Plastic (t) |   |   |   |   |
| Today | 3758.87 | 53674.8 | 17168.3 | 1846.18 | 380.629 | 108.699 |   |   |   |   |
| Full proposal | 4496.71 | 57221.8 | 22024.6 | 2473.36 | 523.216 | 0 |   |   |   |   |
| Change 1: padded mailer | 4025.45 | 53333.7 | 20063.3 | 2202.27 | 445.371 | 35.6001 |   |   |   |   |
| Change 2: paper void fill | 3897.39 | 54081.1 | 18281.9 | 1984.09 | 429.391 | 87.4373 |   |   |   |   |
| Change 3: paper tape | 3744.77 | 52846.8 | 17411 | 1873.94 | 374.653 | 94.3602 |   |   |   |   |
| Change 4: lighter board | 3553.66 | 51126.1 | 15206.2 | 1650.74 | 341.01 | 108.699 |   |   |   |   |
| Change 5: six sizes | 4247.18 | 60624 | 19260.3 | 2081.7 | 428.436 | 123.03 |   |   |   |   |
| Alternate A: 50% PCR poly | 3706.24 | 51408.8 | 17047.7 | 1842.15 | 380.629 | 108.699 |   |   |   |   |
| Alternate B: kraft mailer | 3760.97 | 50221.6 | 18873.1 | 2035.43 | 390.062 | 35.6001 |   |   |   |   |
| Recommended package | 3486.93 | 48032.1 | 15328.2 | 1674.49 | 335.034 | 94.3602 |   |   |   |   |
| 80% plastic route | 3541.66 | 46844.9 | 17153.6 | 1867.77 | 344.467 | 21.2615 |   |   |   |   |
| Proposal without 5 | 3944.66 | 50363.3 | 19457.4 | 2172.52 | 448.538 | 0 |   |   |   |   |
| Proposal without 5 and 2 | 3806.14 | 49957 | 18343.8 | 2034.6 | 399.776 | 21.2615 |   |   |   |   |
| Your own mix | 3625.45 | 48438.3 | 16441.8 | 1812.41 | 383.796 | 73.0987 |   |   |   |   |
| 2. Change from today | Carbon (t CO2e) | Fossil energy (GJ) | Water (m3) | Eutrophication (kg N eq) | Landfill (t) | Plastic (t) | Carbon, % of total |   |   |   |
| Full proposal | 737.836 | 3546.97 | 4856.27 | 627.186 | 142.587 | -108.699 | 0.1963 |   |   |   |
| Change 1: padded mailer | 266.578 | -341.101 | 2894.93 | 356.092 | 64.7421 | -73.0987 | 0.0709 |   |   |   |
| Change 2: paper void fill | 138.519 | 406.276 | 1113.58 | 137.919 | 48.7622 | -21.2615 | 0.0369 |   |   |   |
| Change 3: paper tape | -14.0985 | -827.993 | 242.67 | 27.767 | -5.9757 | -14.3386 | -0.0038 |   |   |   |
| Change 4: lighter board | -205.209 | -2548.72 | -1962.16 | -195.431 | -39.6194 | 0 | -0.0546 |   |   |   |
| Change 5: six sizes | 488.309 | 6949.11 | 2092.01 | 235.524 | 47.8068 | 14.3315 | 0.1299 |   |   |   |
| Alternate A: 50% PCR poly | -52.6311 | -2266.06 | -120.613 | -4.0204 | 0 | 0 | -0.014 |   |   |   |
| Alternate B: kraft mailer | 2.1023 | -3453.28 | 1704.72 | 189.256 | 9.4329 | -73.0987 | 0.0006 |   |   |   |
| Recommended package | -271.939 | -5642.77 | -1840.1 | -171.684 | -45.5951 | -14.3386 | -0.0723 |   |   |   |
| 80% plastic route | -217.206 | -6829.99 | -14.7729 | 21.5922 | -36.1622 | -87.4373 | -0.0578 |   |   |   |
| Proposal without 5 | 185.788 | -3311.53 | 2289.02 | 326.348 | 67.9092 | -108.699 | 0.0494 |   |   |   |
| Proposal without 5 and 2 | 47.2696 | -3717.81 | 1175.44 | 188.429 | 19.147 | -87.4373 | 0.0126 |   |   |   |
| Your own mix | -133.42 | -5236.49 | -726.525 | -33.7648 | 3.1671 | -35.6001 | -0.0355 |   |   |   |
| 3. Verdict (10% rule, on the parts that differ) | Carbon |   | Fossil energy |   | Water |   | Eutrophication |   | Landfill, % of total | Plastic, % of total |
| Full proposal | 0.2055 | Worse | 0.0692 | No clear diff. | 0.3069 | Worse | 0.3568 | Worse | 0.3746 | -1 |
| Change 1: padded mailer | 0.3236 | Worse | -0.0243 | No clear diff. | 2.4956 | Worse | 2.3292 | Worse | 0.1701 | -0.6725 |
| Change 2: paper void fill | 1.9557 | Worse | 0.224 | Worse | 6.1528 | Worse | 13.698 | Worse | 0.1281 | -0.1956 |
| Change 3: paper tape | -0.2379 | Better | -0.5843 | Better | 1.5914 | Worse | 2.8397 | Worse | -0.0157 | -0.1319 |
| Change 4: lighter board | -0.1439 | Better | -0.1439 | Better | -0.1439 | Better | -0.1439 | Better | -0.1041 | 0 |
| Change 5: six sizes | 0.1765 | Worse | 0.1868 | Worse | 0.1426 | Worse | 0.1467 | Worse | 0.1256 | 0.1318 |
| Alternate A: 50% PCR poly | -0.2151 | Better | -0.3628 | Better | -0.1937 | Better | -0.1156 | Better | 0 | 0 |
| Alternate B: kraft mailer | 0.0073 | No clear diff. | -0.5028 | Better | 1.9968 | Worse | 3.5952 | Worse | 0.0248 | -0.6725 |
| Recommended package | -0.1572 | Better | -0.2223 | Better | -0.1277 | Better | -0.1224 | Better | -0.1198 | -0.1319 |
| 80% plastic route | -0.1224 | Better | -0.2627 | Better | -0.001 | No clear diff. | 0.0152 | No clear diff. | -0.095 | -0.8044 |
| Proposal without 5 | 0.0781 | No clear diff. | -0.0946 | No clear diff. | 0.1513 | Worse | 0.2131 | Worse | 0.1784 | -1 |
| Proposal without 5 and 2 | 0.0205 | No clear diff. | -0.112 | Better | 0.0786 | No clear diff. | 0.1239 | Worse | 0.0503 | -0.8044 |
| Your own mix | -0.0741 | No clear diff. | -0.1926 | Better | -0.0498 | No clear diff. | -0.0239 | No clear diff. | 0.0083 | -0.3275 |
| The 10% rule is for the four LCA indicators. Landfill and plastic are weights, so they are shown as plain changes. A small number can still be a clear difference: the rule looks at the parts that change, not at the whole total. |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Results detail**

| Results in detail |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Where the change comes from, the mailers side by side, the plastic commitment, and change 5 size by size. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What drives the full proposal | Carbon (t CO2e) | Fossil energy (GJ) | Water (m3) | Eutrophication (kg N eq) | Landfill (t) | Plastic (t) |   |   |   |   |   |   |   |
| Change 1: padded mailer | 266.578 | -341.101 | 2894.93 | 356.092 | 64.7421 | -73.0987 |   |   |   |   |   |   |   |
| Change 2: paper void fill | 138.519 | 406.276 | 1113.58 | 137.919 | 48.7622 | -21.2615 |   |   |   |   |   |   |   |
| Change 3: paper tape | -14.0985 | -827.993 | 242.67 | 27.767 | -5.9757 | -14.3386 |   |   |   |   |   |   |   |
| Change 4: lighter board | -205.209 | -2548.72 | -1962.16 | -195.431 | -39.6194 | 0 |   |   |   |   |   |   |   |
| Change 5: six sizes | 488.309 | 6949.11 | 2092.01 | 235.524 | 47.8068 | 14.3315 |   |   |   |   |   |   |   |
| Sum of the five on their own | 674.098 | 3637.58 | 4381.04 | 561.872 | 115.716 | -94.3673 |   |   |   |   |   |   |   |
| Interaction between them | 63.7383 | -90.6069 | 475.231 | 65.314 | 26.8711 | -14.3315 |   |   |   |   |   |   |   |
| Full proposal | 737.836 | 3546.97 | 4856.27 | 627.186 | 142.587 | -108.699 |   |   |   |   |   |   |   |
| The parts do not add up because bigger cartons need more fill, and paper fill is heavier per cubic foot than pillows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. From the proposal to the recommendation | Carbon (t CO2e) | Fossil energy (GJ) | Water (m3) | Eutrophication (kg N eq) | Landfill (t) | Plastic (t) |   |   |   |   |   |   |   |
| Full proposal, change from today | 737.836 | 3546.97 | 4856.27 | 627.186 | 142.587 | -108.699 |   |   |   |   |   |   |   |
| Drop change 5: keep nine sizes | -552.048 | -6858.51 | -2567.25 | -300.838 | -74.6778 | 0 |   |   |   |   |   |   |   |
| Drop change 2: keep air pillows | -138.519 | -406.276 | -1113.58 | -137.919 | -48.7622 | 21.2615 |   |   |   |   |   |   |   |
| Swap padded paper for 50% PCR poly | -319.209 | -1924.96 | -3015.55 | -360.113 | -64.7421 | 73.0987 |   |   |   |   |   |   |   |
| Recommended package, change from today | -271.939 | -5642.77 | -1840.1 | -171.684 | -45.5951 | -14.3386 |   |   |   |   |   |   |   |
| 3. Mailers head to head (% on the parts that differ) | Carbon | Fossil energy | Water | Eutrophication |   |   |   |   |   |   |   |   |   |
| Padded paper against today's poly | 0.3236 | -0.0243 | 2.4956 | 2.3292 |   |   |   |   |   |   |   |   |   |
| Kraft paper against today's poly | 0.0073 | -0.5028 | 1.9968 | 3.5952 |   |   |   |   |   |   |   |   |   |
| 50% PCR poly against today's poly | -0.2151 | -0.3628 | -0.1937 | -0.1156 |   |   |   |   |   |   |   |   |   |
| Padded paper against 50% PCR poly | 0.414 | 0.1633 | 2.9012 | 2.4191 |   |   |   |   |   |   |   |   |   |
| Kraft paper against 50% PCR poly | 0.2315 | -0.258 | 2.4898 | 3.9751 |   |   |   |   |   |   |   |   |   |
| Kraft paper against padded paper | -0.2596 | -0.2448 | -0.3231 | -0.3474 |   |   |   |   |   |   |   |   |   |
| Mailer carbon, kg CO2e per 1,000 parcels | Poly virgin | Padded paper | Poly 50% PCR | Kraft paper |   |   |   |   |   |   |   |   |   |
| Mailer itself, incl. replacements | 72.6605 | 117.6 | 57.0285 | 65.3048 |   |   |   |   |   |   |   |   |   |
| Linehaul | 158.789 | 185.046 | 158.789 | 158.789 |   |   |   |   |   |   |   |   |   |
| Replacing damaged goods | 13.1902 | 21.1702 | 13.1902 | 21.1702 |   |   |   |   |   |   |   |   |   |
| Total | 244.64 | 323.816 | 229.008 | 245.264 |   |   |   |   |   |   |   |   |   |
| 4. Plastic commitment: 80% less by weight by end of 2028 | Plastic (t) | Change | Meets 80%? | Virgin plastic (t) | Change in virgin | Original parcels only (t) | Change |   |   |   |   |   |   |
| Today | 108.699 | 0 | No | 108.699 | 0 | 107.735 | 0 |   |   |   |   |   |   |
| Full proposal | 0 | -1 | Yes | 0 | -1 | 0 | -1 |   |   |   |   |   |   |
| Change 1: padded mailer | 35.6001 | -0.6725 | No | 35.6001 | -0.6725 | 35.0629 | -0.6745 |   |   |   |   |   |   |
| Change 2: paper void fill | 87.4373 | -0.1956 | No | 87.4373 | -0.1956 | 86.7945 | -0.1944 |   |   |   |   |   |   |
| Change 3: paper tape | 94.3602 | -0.1319 | No | 94.3602 | -0.1319 | 93.6129 | -0.1311 |   |   |   |   |   |   |
| Change 4: lighter board | 108.699 | 0 | No | 108.699 | 0 | 107.735 | 0 |   |   |   |   |   |   |
| Change 5: six sizes | 123.03 | 0.1318 | No | 123.03 | 0.1318 | 121.85 | 0.131 |   |   |   |   |   |   |
| Alternate A: 50% PCR poly | 108.699 | 0 | No | 72.1494 | -0.3362 | 107.735 | 0 |   |   |   |   |   |   |
| Alternate B: kraft mailer | 35.6001 | -0.6725 | No | 35.6001 | -0.6725 | 35.0629 | -0.6745 |   |   |   |   |   |   |
| Recommended package | 94.3602 | -0.1319 | No | 57.8108 | -0.4682 | 93.6129 | -0.1311 |   |   |   |   |   |   |
| 80% plastic route | 21.2615 | -0.8044 | Yes | 21.2615 | -0.8044 | 20.9407 | -0.8056 |   |   |   |   |   |   |
| Proposal without 5 | 0 | -1 | Yes | 0 | -1 | 0 | -1 |   |   |   |   |   |   |
| Proposal without 5 and 2 | 21.2615 | -0.8044 | Yes | 21.2615 | -0.8044 | 20.9407 | -0.8056 |   |   |   |   |   |   |
| Your own mix | 73.0987 | -0.3275 | No | 36.5493 | -0.6638 | 72.6722 | -0.3255 |   |   |   |   |   |   |
| Carton volume growth the 80% route can absorb | 0.0225 | The pillows left over grow with carton volume. Beyond this the route falls short of 80%. |   |   |   |   |   |   |   |   |   |   |   |
| Recycled plastic counts as plastic, as the commitment is worded today. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Change 5 by size (today's board, pillows and tape) | Orders moved | Extra board (g each) | Extra void (ft3 each) | Extra outside cube (ft3 each) | Carbon (t CO2e) | Carbon per order (g) |   |   |   |   |   |   |   |
| C30 orders move to C40 | 508869 | 134 | 0.292 | 0.322 | 160.729 | 315.855 |   |   |   |   |   |   |   |
| C50 orders move to C60 | 435132 | 81 | 0.361 | 0.389 | 125.262 | 287.871 |   |   |   |   |   |   |   |
| C70 orders move to C80 | 268912 | 211 | 0.973 | 1.026 | 202.319 | 752.36 |   |   |   |   |   |   |   |
| Total | 1212913 |   |   |   | 488.309 |   |   |   |   |   |   |   |   |
| 6. Carbon by stage (t CO2e) | Today | Full proposal | Change 1: padded mailer | Change 2: paper void fill | Change 3: paper tape | Change 4: lighter board | Change 5: six sizes | Alternate A: 50% PCR poly | Alternate B: kraft mailer | Recommended package | 80% plastic route | Proposal without 5 | Proposal without 5 and 2 |
| Making the packaging | 1424.54 | 1623.38 | 1495.63 | 1505.88 | 1412.81 | 1262.08 | 1613.5 | 1371.91 | 1387.89 | 1197.72 | 1213.69 | 1402.77 | 1321.43 |
| Inbound trucks | 29.2891 | 61.0119 | 43.4796 | 38.5469 | 29.7616 | 27.459 | 33.0188 | 29.2891 | 24.227 | 27.9315 | 22.8693 | 51.3797 | 42.122 |
| End of life of packaging | 347.336 | 489.996 | 413.366 | 395.257 | 344.502 | 306.417 | 393.614 | 347.336 | 364.287 | 303.583 | 320.533 | 417.534 | 369.613 |
| Linehaul | 1744.07 | 2081.82 | 1832.47 | 1744.07 | 1744.07 | 1744.07 | 1993.42 | 1744.07 | 1744.07 | 1744.07 | 1744.07 | 1832.47 | 1832.47 |
| Replacing damaged goods (goods + trip) | 213.631 | 240.499 | 240.499 | 213.631 | 213.631 | 213.631 | 213.631 | 213.631 | 240.499 | 213.631 | 240.499 | 240.499 | 240.499 |
| Total | 3758.87 | 4496.71 | 4025.45 | 3897.39 | 3744.77 | 3553.66 | 4247.18 | 3706.24 | 3760.97 | 3486.93 | 3541.66 | 3944.66 | 3806.14 |
| Memo: packaging inside replacement parcels | 24.9125 | 30.528 | 27.1798 | 27.0025 | 24.6997 | 21.8162 | 28.5179 | 24.6054 | 25.5368 | 21.2964 | 22.2279 | 25.9609 | 23.8709 |

… (7 more rows in the original file)

**Sheet: Tests**

| Tests: would a different assumption change the answer? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % change on the parts that differ. Green = clearly better, red = clearly worse, grey = within 10%, no clear difference. Last two columns compare mailers with each other. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Carbon: % change on the parts that differ | Change 1 padded | Change 2 paper fill | Change 3 paper tape | Change 4 lighter board | Change 5 six sizes | Alt A 50% PCR poly | Alt B kraft | Full proposal | Recommended package | 80% plastic route | Padded vs 50% PCR | Kraft vs 50% PCR | Answers that change |
| 0 | Base case | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.0073 | 0.2055 | -0.1572 | -0.1224 | 0.414 | 0.2315 |   |
| 1 | Paper mailers claim no more than poly | 0.3058 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | -0.1044 | 0.2001 | -0.1572 | -0.1415 | 0.4004 | 0.1411 | Alt B; |
| 2 | Paper mailers: extra claims at low end of pilot 95% range | 0.3121 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | -0.0248 | 0.2029 | -0.1572 | -0.1276 | 0.4017 | 0.1923 |   |
| 3 | Paper mailers: extra claims at high end of pilot 95% range | 0.3352 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.0394 | 0.2082 | -0.1572 | -0.1172 | 0.4263 | 0.2708 |   |
| 4 | Mailer claims from last three pilot weeks only | 0.3126 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | -0.0249 | 0.203 | -0.1572 | -0.1277 | 0.4023 | 0.1933 |   |
| 5 | Kraft claims built up from causes | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.0261 | 0.2055 | -0.1572 | -0.1193 | 0.414 | 0.2545 |   |
| 6 | Kraft claims 1.5 x padded rate | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.1341 | 0.2055 | -0.1572 | -0.1017 | 0.414 | 0.3866 | Alt B; |
| 7 | PCR poly claims 1.5 x today's poly rate | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.1033 | 0.0073 | 0.2055 | -0.1404 | -0.1224 | 0.3734 | 0.1233 |   |
| 8 | Carton pilot gap charged in full to each of changes 2, 3, 4 | 0.3236 | 0.0852 | -0.0033 | -0.1141 | 0.1765 | -0.2151 | 0.0073 | 0.1986 | -0.1338 | -0.1037 | 0.414 | 0.2315 | Change 2; Change 3; |
| 9 | Same, at high end of pilot 95% range | 0.3236 | 0.1038 | 0.0151 | -0.096 | 0.1765 | -0.2151 | 0.0073 | 0.2072 | -0.118 | -0.0882 | 0.414 | 0.2315 | Change 3; Change 4; 80% route; |
| 10 | Change 5 halves carton claims (favors change 5) | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1329 | -0.2151 | 0.0073 | 0.1702 | -0.1572 | -0.1224 | 0.414 | 0.2315 |   |
| 11 | Padded mailers load as well as poly | 0.6164 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.0073 | 0.2126 | -0.1572 | -0.1224 | 0.9763 | 0.2315 |   |
| 12 | Kraft mailers load only as well as padded | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.1099 | 0.2055 | -0.1572 | -0.0558 | 0.414 | 0.1856 | Alt B; 80% route; |
| 13 | Linehaul miles halved | 0.3997 | 1.9557 | -0.2379 | -0.1439 | 0.1683 | -0.2151 | 0.0073 | 0.2094 | -0.1572 | -0.1224 | 0.5459 | 0.2315 |   |
| 14 | No linehaul and no extra claims (materials only) | 0.6128 | 1.9557 | -0.2379 | -0.1439 | 0.1535 | -0.2151 | -0.1044 | 0.2064 | -0.1572 | -0.1415 | 1.0549 | 0.1411 | Alt B; |
| 15 | Carbon storage credit on landfilled fiber (0.80) | 0.2079 | 1.2221 | -0.314 | -0.1439 | 0.1802 | -0.2151 | -0.1695 | 0.1656 | -0.1621 | -0.1551 | 0.2903 | 0.0153 | Alt B; Kraft vs PCR; |
| 16 | All paper recycled at the carton rate (72%) | 0.2567 | 1.59 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | -0.0809 | 0.1782 | -0.1572 | -0.1367 | 0.3425 | 0.1238 |   |
| 17 | Paper and board recycling shares halved | 0.3553 | 2.2604 | -0.1385 | -0.1439 | 0.1725 | -0.2151 | 0.0807 | 0.2056 | -0.1523 | -0.1122 | 0.4478 | 0.3213 |   |
| 18 | Nothing burned: all discards landfilled | 0.4193 | 2.732 | -0.0943 | -0.1439 | 0.1742 | -0.257 | 0.2153 | 0.2343 | -0.1558 | -0.0922 | 0.5216 | 0.5419 | Change 3; Alt B; 80% route; |
| 19 | Paper mailer, fill and tape factors 20% lower | 0.2599 | 1.5687 | -0.3604 | -0.1439 | 0.1765 | -0.2151 | -0.0999 | 0.1762 | -0.1614 | -0.1439 | 0.3459 | 0.1005 |   |
| 20 | Virgin LDPE factor 20% lower | 0.3882 | 2.5074 | -0.2379 | -0.1439 | 0.1746 | -0.1623 | 0.1611 | 0.2224 | -0.1494 | -0.103 | 0.45 | 0.3401 | Alt B; |
| 21 | Recycled LDPE factor 30% higher | 0.3236 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.1622 | 0.0073 | 0.2055 | -0.1497 | -0.1224 | 0.3907 | 0.1676 |   |
| 22 | 35-23-35 board takes 10% more per kg to make | 0.3236 | 1.9557 | -0.2379 | -0.0761 | 0.1765 | -0.2151 | 0.0073 | 0.2361 | -0.1013 | -0.0679 | 0.414 | 0.2315 | Change 4; 80% route; |
| 23 | Merchandise factor halved | 0.3207 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | -0.0111 | 0.2046 | -0.1572 | -0.1259 | 0.4118 | 0.2174 |   |
| 24 | Merchandise factor doubled | 0.3294 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.041 | 0.2075 | -0.1572 | -0.1154 | 0.4182 | 0.2569 |   |
| 25 | Padded mailer 20% lighter | 0.2275 | 1.9557 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.0073 | 0.1835 | -0.1572 | -0.1224 | 0.3113 | 0.2315 |   |
| 26 | Paper void fill used 30% more sparingly | 0.3236 | 1.069 | -0.2379 | -0.1439 | 0.1765 | -0.2151 | 0.0073 | 0.1764 | -0.1572 | -0.1224 | 0.414 | 0.2315 |   |
| 27 | Stacked for paper: tests 1, 11, 15, 16 and 19 together | 0.0071 | 0.8295 | -0.4365 | -0.1439 | 0.1802 | -0.2151 | -0.4403 | 0.12 | -0.1669 | -0.2034 | 0.2831 | -0.2869 | Change 1; Alt B; Kraft vs PCR; |
| No. | Fossil energy: % change on the parts that differ | Change 1 padded | Change 2 paper fill | Change 3 paper tape | Change 4 lighter board | Change 5 six sizes | Alt A 50% PCR poly | Alt B kraft | Full proposal | Recommended package | 80% plastic route | Padded vs 50% PCR | Kraft vs 50% PCR | Answers that change |
| 0 | Base case | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5028 | 0.0692 | -0.2223 | -0.2627 | 0.1633 | -0.258 |   |
| 1 | Paper mailers claim no more than poly | -0.0545 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.6144 | 0.0623 | -0.2223 | -0.2843 | 0.1374 | -0.3948 |   |
| 2 | Paper mailers: extra claims at low end of pilot 95% range | -0.0336 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5216 | 0.0666 | -0.2223 | -0.2676 | 0.1522 | -0.286 |   |
| 3 | Paper mailers: extra claims at high end of pilot 95% range | -0.0149 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.4841 | 0.0718 | -0.2223 | -0.2577 | 0.1745 | -0.23 |   |
| 4 | Mailer claims from last three pilot weeks only | -0.0336 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5229 | 0.0667 | -0.2223 | -0.2678 | 0.1524 | -0.2871 |   |
| 5 | Kraft claims built up from causes | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.4918 | 0.0692 | -0.2223 | -0.2598 | 0.1633 | -0.2416 |   |
| 6 | Kraft claims 1.5 x padded rate | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.4286 | 0.0692 | -0.2223 | -0.2431 | 0.1633 | -0.1472 |   |
| 7 | PCR poly claims 1.5 x today's poly rate | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.283 | -0.5028 | 0.0692 | -0.2046 | -0.2627 | 0.1324 | -0.3066 |   |
| 8 | Carton pilot gap charged in full to each of changes 2, 3, 4 | -0.0243 | 0.0225 | -0.0303 | -0.104 | 0.1868 | -0.3628 | -0.5028 | 0.0683 | -0.1866 | -0.222 | 0.1633 | -0.258 | Change 2; Change 3; |
| 9 | Same, at high end of pilot 95% range | -0.0243 | 0.0419 | -0.0111 | -0.0849 | 0.1868 | -0.3628 | -0.5028 | 0.0768 | -0.1716 | -0.2073 | 0.1633 | -0.258 | Change 2; Change 3; Change 4; |
| 10 | Change 5 halves carton claims (favors change 5) | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1401 | -0.3628 | -0.5028 | 0.0405 | -0.2223 | -0.2627 | 0.1633 | -0.258 |   |
| 11 | Padded mailers load as well as poly | -0.2226 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5028 | 0.0535 | -0.2223 | -0.2627 | 0.1602 | -0.258 | Change 1; |
| 12 | Kraft mailers load only as well as padded | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.1612 | 0.0692 | -0.2223 | -0.17 | 0.1633 | 0.0001 | Kraft vs PCR; |
| 13 | Linehaul miles halved | -0.0894 | 0.224 | -0.5843 | -0.1439 | 0.1814 | -0.3628 | -0.5028 | 0.0323 | -0.2223 | -0.2627 | 0.1624 | -0.258 |   |
| 14 | No linehaul and no extra claims (materials only) | -0.3074 | 0.224 | -0.5843 | -0.1439 | 0.1718 | -0.3628 | -0.6144 | -0.0508 | -0.2223 | -0.2843 | 0.0869 | -0.3948 | Change 1; Padded vs PCR; |
| 15 | Carbon storage credit on landfilled fiber (0.80) | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5028 | 0.0692 | -0.2223 | -0.2627 | 0.1633 | -0.258 |   |
| 16 | All paper recycled at the carton rate (72%) | -0.0232 | 0.2279 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5018 | 0.0697 | -0.2223 | -0.2624 | 0.1646 | -0.2565 |   |
| 17 | Paper and board recycling shares halved | -0.0248 | 0.2207 | -0.5855 | -0.1439 | 0.1869 | -0.3628 | -0.5037 | 0.069 | -0.2226 | -0.2633 | 0.1627 | -0.2593 |   |
| 18 | Nothing burned: all discards landfilled | -0.0244 | 0.2234 | -0.5843 | -0.1439 | 0.1868 | -0.3629 | -0.503 | 0.0692 | -0.2224 | -0.2627 | 0.1632 | -0.2581 |   |
| 19 | Paper mailer, fill and tape factors 20% lower | -0.0797 | 0.0054 | -0.6598 | -0.1439 | 0.1868 | -0.3628 | -0.5688 | 0.039 | -0.2265 | -0.2842 | 0.0973 | -0.3565 | Change 2; Padded vs PCR; |
| 20 | Virgin LDPE factor 20% lower | 0.0679 | 0.5196 | -0.5843 | -0.1439 | 0.1822 | -0.3297 | -0.3961 | 0.1029 | -0.2084 | -0.2266 | 0.2265 | -0.1453 | Full; |
| 21 | Recycled LDPE factor 30% higher | -0.0243 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3259 | -0.5028 | 0.0692 | -0.2133 | -0.2627 | 0.141 | -0.2934 |   |
| 22 | 35-23-35 board takes 10% more per kg to make | -0.0243 | 0.224 | -0.5843 | -0.0623 | 0.1868 | -0.3628 | -0.5028 | 0.1012 | -0.1654 | -0.2071 | 0.1633 | -0.258 | Change 4; Full; |
| 23 | Merchandise factor halved | -0.0304 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5252 | 0.0678 | -0.2223 | -0.2672 | 0.1582 | -0.2843 |   |
| 24 | Merchandise factor doubled | -0.0123 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.4606 | 0.072 | -0.2223 | -0.2537 | 0.1733 | -0.2099 |   |
| 25 | Padded mailer 20% lighter | -0.0861 | 0.224 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5028 | 0.0523 | -0.2223 | -0.2627 | 0.0897 | -0.258 | Padded vs PCR; |
| 26 | Paper void fill used 30% more sparingly | -0.0243 | -0.1432 | -0.5843 | -0.1439 | 0.1868 | -0.3628 | -0.5028 | 0.0476 | -0.2223 | -0.2627 | 0.1633 | -0.258 | Change 2; |
| 27 | Stacked for paper: tests 1, 11, 15, 16 and 19 together | -0.4292 | 0.0093 | -0.6598 | -0.1439 | 0.1868 | -0.3628 | -0.6855 | 0.0104 | -0.2265 | -0.306 | -0.1043 | -0.5065 | Change 1; Change 2; Padded vs PCR; |

… (105 more rows in the original file)

**Sheet: Scenarios**

| Scenarios |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each row is one way of packing the whole year. Pick from the lists to change a mix; row 18 is free for your own. |   |   |   |   |   |   |   |
| No. | Scenario | Mailer | Void fill | Tape | Board | Carton sizes | What it is |
| 0 | Today | Poly virgin | Air pillows | BOPP tape | Board 42-26-42 | 9 | FY2025 packaging |
| 1 | Full proposal | Padded paper | Paper void fill | Paper tape | Board 35-23-35 | 6 | All five changes |
| 2 | Change 1: padded mailer | Padded paper | Air pillows | BOPP tape | Board 42-26-42 | 9 | On its own against today |
| 3 | Change 2: paper void fill | Poly virgin | Paper void fill | BOPP tape | Board 42-26-42 | 9 | On its own (dispensers on the mezzanine) |
| 4 | Change 3: paper tape | Poly virgin | Air pillows | Paper tape | Board 42-26-42 | 9 | On its own |
| 5 | Change 4: lighter board | Poly virgin | Air pillows | BOPP tape | Board 35-23-35 | 9 | On its own |
| 6 | Change 5: six sizes | Poly virgin | Air pillows | BOPP tape | Board 42-26-42 | 6 | On its own |
| 7 | Alternate A: 50% PCR poly | Poly 50% PCR | Air pillows | BOPP tape | Board 42-26-42 | 9 | Quote item A in place of today's mailer |
| 8 | Alternate B: kraft mailer | Kraft paper | Air pillows | BOPP tape | Board 42-26-42 | 9 | Quote item B in place of today's mailer |
| 9 | Recommended package | Poly 50% PCR | Air pillows | Paper tape | Board 35-23-35 | 9 | PCR poly mailer + changes 3 and 4. Keep pillows and nine sizes. |
| 10 | 80% plastic route | Kraft paper | Air pillows | Paper tape | Board 35-23-35 | 9 | Same, but kraft mailer. Clears the 80% plastic commitment as worded. |
| 11 | Proposal without 5 | Padded paper | Paper void fill | Paper tape | Board 35-23-35 | 9 | Step 1 from the proposal to the recommendation |
| 12 | Proposal without 5 and 2 | Padded paper | Air pillows | Paper tape | Board 35-23-35 | 9 | Step 2. Also clears the 80% commitment. |
| 13 | Your own mix | Poly 50% PCR | Paper void fill | Paper tape | Board 35-23-35 | 9 | Free row. Now set to the recommended package with paper void fill. |
| Memo, Results and Tests describe scenarios 0 to 12 as set here. Change row 18 to explore. |   |   |   |   |   |   |   |

**Sheet: In\_Packaging**

| Packaging inputs: change a weight here |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. The strip below shows the effect straight away. Source: Packaging\_Specs\_May2026.xlsx and quote Q-26-0418. |   |   |   |   |   |   |   |   |   |
| Live result against today | Carbon (t CO2e) | Energy (GJ) | Water (m3) | Eutroph. (kg N eq) | Landfill (t) | Plastic (t) | Carbon verdict |   |   |
| Full proposal | 737.836 | 3546.97 | 4856.27 | 627.186 | 142.587 | -108.699 | Worse |   |   |
| Recommended package | -271.939 | -5642.77 | -1840.1 | -171.684 | -45.5951 | -14.3386 | Better |   |   |
| Change 1 alone (padded mailer) | 266.578 | -341.101 | 2894.93 | 356.092 | 64.7421 | -73.0987 | Worse |   |   |
| Mailers: weight each (g) |   |   |   |   |   |   |   |   |   |
| Size | Pack code | Poly virgin (today) | Padded paper (change 1) | Poly 50% PCR (quote A) | Kraft paper (quote B) |   |   |   |   |
| 10 x 13 | M1 | 11.4 | 38 | 11.4 | 23 |   |   |   |   |
| 14.5 x 19 | M2 | 23.2 | 71 | 23.2 | 45 |   |   |   |   |
| 19 x 24 | M3 | 37.6 | 112 | 37.6 | 73 |   |   |   |   |
| Recycled share of the PCR mailer |   |   |   | 0.5 |   |   |   |   |   |
| Cartons: RSC, C flute |   |   |   |   |   |   |   |   |   |
| Pack code | Inside L (in) | Inside W (in) | Inside H (in) | Inside cube (ft3) | Outside cube, closed (ft3) | 42-26-42 board (today), g | 35-23-35 board (change 4), g | Kept in six-size range? | If retired, orders move to |
| C10 | 9 | 6 | 4 | 0.125 | 0.164 | 127 | 109 | Yes |   |
| C20 | 10 | 8 | 6 | 0.278 | 0.339 | 210 | 180 | Yes |   |
| C30 | 12 | 9 | 6 | 0.375 | 0.453 | 261 | 224 | No | C40 |
| C40 | 12 | 12 | 8 | 0.667 | 0.775 | 395 | 338 | Yes |   |
| C50 | 16 | 12 | 8 | 0.889 | 1.026 | 458 | 392 | No | C60 |
| C60 | 18 | 12 | 10 | 1.25 | 1.415 | 539 | 461 | Yes |   |
| C70 | 20 | 14 | 10 | 1.62 | 1.822 | 664 | 568 | No | C80 |
| C80 | 20 | 16 | 14 | 2.593 | 2.848 | 875 | 749 | Yes |   |
| C90 | 24 | 18 | 16 | 4 | 4.342 | 1153 | 987 | Yes |   |
| A retired size moves once, to the size named. Do not point it at another retired size. |   |   |   |   |   |   |   |   |   |
| Void fill and tape |   |   |   |   |   |   |   |   |   |
| Void fill | g per ft3 of void |   |   |   |   |   |   |   |   |
| Air pillows | 24.5 |   |   |   |   |   |   |   |   |
| Paper void fill | 168 |   |   |   |   |   |   |   |   |
| Tape | g per inch | Strips per carton | Added to inside L (in) |   |   |   |   |   |   |
| BOPP tape | 0.062 | 4 | 6 |   |   |   |   |   |   |
| Paper tape | 0.215 | 2 | 6 |   |   |   |   |   |   |
| Inbound truck miles to Omaha, one way |   |   |   |   |   |   |   |   |   |
| Item | Miles | Ships from |   |   |   |   |   |   |   |
| Poly virgin | 690 | Fort Worth, TX |   |   |   |   |   |   |   |
| Padded paper | 510 | Sheboygan, WI |   |   |   |   |   |   |   |
| Poly 50% PCR | 690 | Fort Worth, TX |   |   |   |   |   |   |   |
| Kraft paper | 190 | Kansas City, KS |   |   |   |   |   |   |   |
| Air pillows | 645 | Fort Wayne, IN |   |   |   |   |   |   |   |
| Paper void fill | 385 | St. Paul, MN |   |   |   |   |   |   |   |
| BOPP tape | 820 | Cincinnati, OH |   |   |   |   |   |   |   |
| Paper tape | 560 | Milwaukee, WI |   |   |   |   |   |   |   |
| Board 42-26-42 | 48 | Lincoln, NE |   |   |   |   |   |   |   |
| Board 35-23-35 | 48 | Lincoln, NE |   |   |   |   |   |   |   |

**Sheet: In\_Parcels**

| FY2025 parcels packed in Omaha, by pack code |   |   |   |   |   |
|---|---|---|---|---|---|
| January to December 2025, OMA1 + OMA2, original orders only. Summed live from Data\_FY2025 (WMS extract of 4/28/2026). |   |   |   |   |   |
| Pack code | Parcels | Merchandise cube (ft3) | Merchandise (lb) | of which OMA1 | of which OMA2 |
| M1 | 1187918 | not captured | 453321 | 859898 | 328020 |
| M2 | 1583297 | not captured | 1294657 | 1142397 | 440900 |
| M3 | 595677 | not captured | 924572 | 428615 | 167062 |
| C10 | 211484 | 18771 | 161599 | 122348 | 89136 |
| C20 | 402084 | 76967 | 662575 | 236171 | 165913 |
| C30 | 508869 | 133448 | 1164230 | 294833 | 214036 |
| C40 | 387883 | 170419 | 1465930 | 223814 | 164069 |
| C50 | 435132 | 266946 | 2301953 | 249718 | 185414 |
| C60 | 314317 | 262988 | 2280059 | 182616 | 131701 |
| C70 | 268912 | 296531 | 2562047 | 155572 | 113340 |
| C80 | 169720 | 291440 | 2521670 | 20525 | 149195 |
| C90 | 89219 | 227854 | 1956232 | 10443 | 78776 |
| SIOC | 128560 | not captured | 1822248 | 16108 | 112452 |
| Mailers | 3366892 |   | 2672550 | 2430910 | 935982 |
| Cartons | 2787620 | 1745364 | 15076295 | 1496040 | 1291580 |
| Modeled parcels | 6154512 |   | 17748845 | 3926950 | 2227562 |
| The April reversal for batch 0417 (-1,212 parcels, C20, OMA2) is kept in, so the double scan nets out. |   |   |   |   |   |
| SIOC ships in its own container with a label only. None of the changes touch it, so it is left out of every comparison. |   |   |   |   |   |

**Sheet: In\_Damage**

| Damage inputs: pilot, OMA1 lines 3 and 4, 2/9 to 3/20/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: Pilot\_Results\_Feb-Mar2026.xlsx. Verified damage claims. One replacement parcel goes out per claim, in the same packaging. |   |   |   |   |   |   |   |   |
| Pack type and arm | Parcels | Crushed | Torn or burst | Wet | Other | Claims | Claim rate | Standard error |
| Mailers, control (poly) | 41236 | 108 | 57 | 15 | 62 | 242 | 0.0059 | 0.0004 |
| Mailers, test (padded paper) | 40874 | 81 | 151 | 94 | 59 | 385 | 0.0094 | 0.0005 |
| Cartons, control (today) | 18604 | 171 | 38 | 12 | 64 | 285 | 0.0153 | 0.0009 |
| Cartons, test (changes 2+3+4 together) | 18391 | 183 | 31 | 14 | 66 | 294 | 0.016 | 0.0009 |
| Test less control | Difference | 95% low | 95% high | z score | Reads as |   |   |   |
| Mailers | 0.0036 | 0.0024 | 0.0047 | 5.839 | Real difference |   |   |   |
| Cartons | 0.0007 | -0.0019 | 0.0032 | 0.5166 | Within chance |   |   |   |
| Claim rates used in the model |   |   |   |   |   |   |   |   |
| Packaging | Claim rate | Basis |   |   |   |   |   |   |
| Poly virgin | 0.0059 | Pilot control. |   |   |   |   |   |   |
| Padded paper | 0.0094 | Pilot test. |   |   |   |   |   |   |
| Poly 50% PCR | 0.0059 | ASSUMED equal to today's poly. Quote says same gauge, size, dart, tear and seam spec. Not piloted. |   |   |   |   |   |   |
| Kraft paper | 0.0094 | ASSUMED equal to the padded paper pilot rate. Not piloted; unpadded and not rated for wet, so this may be kind to it. |   |   |   |   |   |   |
| Cartons, today | 0.0153 | Pilot control. |   |   |   |   |   |   |
| Added if change 2, 3 or 4 is used | 0 | ASSUMED zero. The pilot gap is within chance and cannot be split between the three. Tests 8 and 9 put it back. |   |   |   |   |   |   |
| Added if change 5 is used | 0 | ASSUMED zero. Change 5 was not piloted. |   |   |   |   |   |   |
| Merchandise replaced per claim | lb |   |   |   |   |   |   |   |
| Mailers | 0.41 |   |   |   |   |   |   |   |
| Cartons | 1.16 |   |   |   |   |   |   |   |
| Mailer claims by week |   |   |   |   |   |   |   |   |
| Week starting | Poly parcels | Poly claims | Padded parcels | Padded claims | Poly rate | Padded rate | Gap |   |
| 2/9 | 6896 | 50 | 6945 | 85 | 0.0073 | 0.0122 | 0.005 |   |
| 2/16 | 7857 | 37 | 6236 | 57 | 0.0047 | 0.0091 | 0.0044 |   |
| 2/23 | 7017 | 44 | 6605 | 73 | 0.0063 | 0.0111 | 0.0048 |   |
| 3/2 | 6634 | 44 | 6567 | 60 | 0.0066 | 0.0091 | 0.0025 |   |
| 3/9 | 6187 | 34 | 7181 | 59 | 0.0055 | 0.0082 | 0.0027 |   |
| 3/16 | 6645 | 33 | 7340 | 51 | 0.005 | 0.0069 | 0.002 |   |
| Last three weeks | 19466 | 111 | 21088 | 170 | 0.0057 | 0.0081 | 0.0024 |   |
| Padded paper claimed more than poly in all six weeks, but the gap narrowed as the pilot went on. Test 4 uses the last three weeks only. |   |   |   |   |   |   |   |   |
| Kraft rate built from causes | 0.0101 | Crushed and other as poly (no padding), torn and wet as padded paper. Used in test 5. |   |   |   |   |   |   |
| Cartons C80 and C90 share, OMA1 / OMA2 | 0.0207 | 0.1765 | The carton pilot ran at OMA1, which packs few of the big cartons. |   |   |   |   |   |

**Sheet: In\_Trailers**

| Trailer inputs |   |   |   |
|---|---|---|---|
| Source: Tammy Jenkins, email of April 30, 2026. Trailers fill by cube before weight, so a lighter parcel does not save a trailer. |   |   |   |
| Input | Value | Unit | Note |
| Poly virgin, parcels per trailer | 7400 | parcels | Six trailers counted in the pilot |
| Padded paper, parcels per trailer | 6350 | parcels | Six trailers counted in the pilot |
| Poly 50% PCR, parcels per trailer | 7400 | parcels | Same gauge and dimensions as today's poly |
| Kraft paper, parcels per trailer | 7400 | parcels | Tammy: flat like poly, sample cases packed out the same. No trailer counted. |
| Cartons, outside cube per trailer | 2870 | ft3 | Holds for any size mix |
| Linehaul, Omaha to carrier hub, one way | 612 | miles | FY2025 actual, volume weighted. The library factor already includes the empty return. |

**Sheet: In\_Factors**

| LCA factor library v2026-1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied unchanged from the library, issued 1/30/2026. All rows are shown; only the ones named in Calc\_Factors are used. |   |   |   |   |   |   |
| ID | Material, per kg | GWP100 (kg CO2e) | Fossil energy (MJ) | Water (L) | Eutrophication (g N eq) | Scope and notes |
| MAT-011 | LDPE film, virgin | 2.62 | 83 | 8.4 | 0.42 | Resin, film extrusion, bag or mailer converting |
| MAT-012 | LDPE film, post-consumer recycled | 1.18 | 21 | 5.1 | 0.31 | Collection, reprocessing, extrusion, converting. Blend with MAT-011 by recycled share |
| MAT-013 | HDPE bag film, virgin | 2.48 | 81 | 7.6 | 0.4 | Not in current parcel packaging |
| MAT-014 | BOPP tape | 3.35 | 96 | 10.5 | 0.62 | Film plus acrylic adhesive |
| MAT-016 | PLA film | 3.1 | 49 | 38 | 5.2 | Evaluated 2024, not adopted |
| MAT-021 | Paper, padded mailer | 1.16 | 17.2 | 14.6 | 1.28 | Kraft faces, paper cushion, converting |
| MAT-022 | Paper, kraft mailer | 1.08 | 15.8 | 15.2 | 1.22 | Single-ply virgin kraft, converting |
| MAT-024 | Paper, void fill 100% recycled | 0.94 | 13.6 | 8.8 | 0.74 | Fanfold |
| MAT-026 | Paper tape | 1.46 | 21.5 | 15.8 | 1.35 | Water-activated, reinforced |
| MAT-028 | Molded pulp | 1.35 | 18.9 | 16.5 | 1.05 | Ornament trays |
| MAT-031 | Corrugated board | 0.93 | 13.9 | 11.2 | 0.98 | US average recycled content, any basis weight, converted |
| MAT-041 | EPS foam | 3.7 | 94 | 10.8 | 0.58 | Phased out 2023 |
| MAT-090 | Merchandise | 4.7 | 74 | 58 | 3.3 | Spend-weighted average of FY2025 assortment |
| Group | End of life route, per kg | GWP100 (kg CO2e) | Fossil energy (MJ) | Water (L) | Eutrophication (g N eq) |   |
| Plastic | Recycled (collection and sorting) | 0.05 | 0.6 | 0.02 | 0.01 |   |
| Plastic | Landfill | 0.03 | 0.4 | 0.02 | 0.02 |   |
| Plastic | Combustion | 3.05 | 0.5 | 0.1 | 0.06 |   |
| Paper | Recycled (collection and sorting) | 0.05 | 0.6 | 0.02 | 0.01 |   |
| Paper | Landfill | 0.86 | 0.4 | 0.03 | 0.55 |   |
| Paper | Combustion | 0.06 | 0.5 | 0.1 | 0.09 |   |
| Merch | Landfill | 0.14 | 0.4 | 0.03 | 0.12 |   |
| Merch | Combustion | 1.2 | 0.5 | 0.1 | 0.08 |   |
|   | Share recycled by household customers | Share | Basis |   |   |   |
|   | Poly mailer, any recycled content | 0.05 | Store drop-off only |   |   |   |
|   | Air pillows | 0.06 | Store drop-off only |   |   |   |
|   | Padded paper mailer | 0.35 | Curbside, not accepted everywhere |   |   |   |
|   | Kraft paper mailer | 0.45 | Curbside |   |   |   |
|   | Paper void fill | 0.45 | Curbside |   |   |   |
|   | Corrugated carton | 0.72 | Household curbside |   |   |   |
|   | Paper tape | 0.72 | Goes with the carton |   |   |   |
|   | BOPP tape | 0 | Pulled at the mill or binned |   |   |   |
|   | Damaged merchandise | 0 | Not returned |   |   |   |
|   | Unrecycled material sent to landfill | 0.81 |   |   |   |   |
|   | Unrecycled material burned | 0.19 |   |   |   |   |
|   | Carbon storage test value | 0.8 | kg CO2e per kg of fiber landfilled. Off in the base case; test 15 turns it on. |   |   |   |
| ID | Transport | GWP100 (kg CO2e) | Fossil energy (MJ) | Water (L) | Eutrophication (g N eq) | Unit and notes |
| TRN-01 | Inbound supplier truck | 0.198 | 2.66 | 0.11 | 0.038 | Per short ton-mile. Average load, return included |
| TRN-02 | Outbound linehaul, 53 ft van | 1.92 | 25.8 | 1.1 | 0.36 | Per trailer-mile. Per loaded mile, empty return included. Use where trailers fill by cube before weight |
| TRN-05 | Replacement parcel, Omaha to customer | 1.31 | 17.6 | 0.9 | 0.27 | Per parcel. Whole trip including linehaul. Use for replacement parcels only |

**Sheet: Assumptions**

| Assumptions and switches |   |   |   |
|---|---|---|---|
| Orange cells are judgment calls. Change them here or on the tab named. |   |   |   |
| Item | Value | What was assumed and why | Where tested |
| Gap called a clear difference | 0.1 | Library convention. Measured on today's value of the parts that differ, not the whole total. |   |
| Carbon storage credit in landfilled fiber (kg CO2e per kg) | 0 | Library base case is no credit. Type 0.80 to turn it on throughout the model. | Test 15 |
| kg per lb | 0.4536 | Conversion |   |
| kg per short ton | 907.185 | Conversion |   |
| Job being compared |   | One year of Omaha orders in mailers and cartons received undamaged, at FY2025 volume, including the replacement parcels needed to get there. |   |
| Damage, 50% PCR mailer | In\_Damage | Same claim rate as today's poly. The quote gives the same strength spec. Not piloted. | Test 7 and breakeven |
| Damage, kraft mailer | In\_Damage | Same claim rate as the padded paper pilot. Not piloted. | Tests 1 to 6 and breakeven |
| Damage, cartons | In\_Damage | No added damage for changes 2, 3 or 4. The pilot gap (1.60% against 1.53%) is within chance and the changes ran together. | Tests 8, 9 and breakeven |
| Damage, six-size range | In\_Damage | No change in claims. Never piloted. | Test 10 and breakeven |
| Replacement parcels | Calc\_Quantities | One per claim. A replacement is not itself replaced again; the effect would be about 1% of claims. Trip uses TRN-05, which already includes linehaul, so replacements are not loaded onto the linehaul trailers. |   |
| Damaged merchandise | Calc\_Impacts | Replaced at the library merchandise factor and discarded by the customer (81% landfill, 19% burned). It counts in landfill tonnage. Its inbound freight is not in the data and is left out. | Tests 23, 24 |
| Trailer loading, kraft mailer | In\_Trailers | Same as poly, from Tammy's note. No trailer has been counted. | Test 12 |
| Trailers | Calc\_Quantities | Fractions of a trailer are kept; nothing is rounded up. |   |
| Final delivery |   | Left out for original parcels, as the library says. It is per stop and does not change. |   |
| Change 2 equipment |   | Pillow inflators and paper dispensers draw about the same power, so not modeled. Mezzanine steel is not modeled. |   |
| Change 5 volumes | Calc\_Quantities | All C30, C50 and C70 orders move to C40, C60 and C80. Merchandise cube is unchanged, so the extra space is filled at the measured g per ft3. |   |
| Small items left out |   | Shipping cases for packaging supplies and pallets: no data. Mailer liner and label are inside the spec weights. |   |
| Cost |   | Left out at Gregory's request. |   |

**Sheet: Calc\_Factors**

| Burden per kg of each packaging item |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Material + inbound truck + end of life, from In\_Factors, In\_Packaging and Assumptions. kg CO2e, MJ, L and g N eq per kg. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Group | Inbound miles | Share recycled | Share landfilled | Share burned | Material: GWP | Material: MJ | Material: L | Material: g N | Inbound: GWP | Inbound: MJ | Inbound: L | Inbound: g N | End of life: GWP | End of life: MJ |
| Poly virgin | Plastic | 690 | 0.05 | 0.7695 | 0.1805 | 2.62 | 83 | 8.4 | 0.42 | 0.1506 | 2.0232 | 0.0837 | 0.0289 | 0.5761 | 0.428 |
| Padded paper | Paper | 510 | 0.35 | 0.5265 | 0.1235 | 1.16 | 17.2 | 14.6 | 1.28 | 0.1113 | 1.4954 | 0.0618 | 0.0214 | 0.4777 | 0.4824 |
| Poly 50% PCR | Plastic | 690 | 0.05 | 0.7695 | 0.1805 | 1.9 | 52 | 6.75 | 0.365 | 0.1506 | 2.0232 | 0.0837 | 0.0289 | 0.5761 | 0.428 |
| Kraft paper | Paper | 190 | 0.45 | 0.4455 | 0.1045 | 1.08 | 15.8 | 15.2 | 1.22 | 0.0415 | 0.5571 | 0.023 | 0.008 | 0.4119 | 0.5004 |
| Air pillows | Plastic | 645 | 0.06 | 0.7614 | 0.1786 | 2.62 | 83 | 8.4 | 0.42 | 0.1408 | 1.8912 | 0.0782 | 0.027 | 0.5706 | 0.4299 |
| Paper void fill | Paper | 385 | 0.45 | 0.4455 | 0.1045 | 0.94 | 13.6 | 8.8 | 0.74 | 0.084 | 1.1289 | 0.0467 | 0.0161 | 0.4119 | 0.5004 |
| BOPP tape | Plastic | 820 | 0 | 0.81 | 0.19 | 3.35 | 96 | 10.5 | 0.62 | 0.179 | 2.4044 | 0.0994 | 0.0343 | 0.6038 | 0.419 |
| Paper tape | Paper | 560 | 0.72 | 0.2268 | 0.0532 | 1.46 | 21.5 | 15.8 | 1.35 | 0.1222 | 1.642 | 0.0679 | 0.0235 | 0.2342 | 0.5493 |
| Board 42-26-42 | Paper | 48 | 0.72 | 0.2268 | 0.0532 | 0.93 | 13.9 | 11.2 | 0.98 | 0.0105 | 0.1407 | 0.0058 | 0.002 | 0.2342 | 0.5493 |
| Board 35-23-35 | Paper | 48 | 0.72 | 0.2268 | 0.0532 | 0.93 | 13.9 | 11.2 | 0.98 | 0.0105 | 0.1407 | 0.0058 | 0.002 | 0.2342 | 0.5493 |
| Merchandise | Merch | 0 | 0 | 0.81 | 0.19 | 4.7 | 74 | 58 | 3.3 | 0 | 0 | 0 | 0 | 0.3414 | 0.419 |
| Merchandise carries no inbound freight because the library has no figure for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (7 more sheets in the original file: Calc\_Quantities, Calc\_Impacts, Test\_Params, Test\_Factors, Test\_Runs, Checks, Data\_FY2025)

## Plastic-Free\_Parcel\_Memo.docx

[Open the file](output/Plastic-Free_Parcel_Memo.docx) · Word document, 115 KB

**Memo**

**To:** Gregory Spencer, VP Fulfillment

**From:** Madison Gordon

**Cc:** Cheryl Gomez, Director of Sustainability

**Date:** May 19, 2026

**Subject:** Plastic-Free Parcel: is it really better?

**No, not as written.** The proposal takes out all 109 metric tons of plastic, but it is worse for the environment overall. At FY2025 volume it adds 738 t CO2e a year (+20%), with 28% more water use, 34% more eutrophication (nutrient pollution of water) and 37% more landfill. Fossil energy shows no clear difference.

**What I would put forward instead:** poly mailers with 50% recycled content, paper tape and the lighter board. Keep the air pillows and all nine carton sizes. Against today, that package cuts carbon by 272 t (7%) and cuts fossil energy, water, eutrophication and landfill by 9% to 12% each. Its weak point is plastic, which falls 13%, not the 80% we have committed to. The committee needs to see that trade, so it has its own section below.

#### What each piece does

[TABLE]

*Green is clearly better than today, red clearly worse, gray no clear difference (under 10% on the parts that differ, our library's rule). Landfill and plastic are weights and are not rated. The changes do not add up to the full proposal because paper fill costs more in bigger boxes. The 80% route is the recommended package with kraft mailers instead of recycled poly.*

**About half of the proposal's added carbon comes from trailers and damage**

(picture: Bar chart of the change in carbon from today for each change, split into packaging, trailers and damage)

#### What to do with each change

**1. Padded mailers: swap for 50% recycled poly.** The padded mailer weighs three times as much as poly (71 g against 23 g in the middle size). It fills 75 more trailers a year. In the pilot, 0.94% of padded mailers drew a damage claim against 0.59% for poly, which means about 12,000 more replacement parcels a year. The recycled poly mailer has the same size, gauge and strength spec as today's, and is better on all four measures.

**2. Paper void fill: drop, keep the pillows.** It takes 168 g of paper to fill the space that 24.5 g of film fills. More of the paper gets recycled, but not enough to close that gap. If the committee wants it for other reasons, put the dispensers on the mezzanine. Done that way it costs 139 t of carbon; paired with change 5 it costs 691 t.

**3. Paper tape: adopt.** It saves 14 t of carbon and 14 t of plastic. It does use more water and adds eutrophication, about 1.5% of today's total each. The lighter board saves seven to eight times that.

**4. Lighter board: adopt.** This is the best of the five: 14% less fiber per carton at the same 32 ECT rating, and better on every environmental measure. Carton claims in the pilot were 1.60% against 1.53%, which is within chance.

**5. Six carton sizes: drop.** This does the most harm. It moves 1.2 million orders into bigger boxes, which takes 13% more board, 66% more void to fill and 212 more trailers. Its purpose was floor space for the paper dispensers, so without change 2 there is no need for it.

**Kraft mailer: pilot before deciding.** It ties today's poly on carbon and uses less fossil energy, but it is clearly worse on water and eutrophication, and it carries 55 t more carbon than recycled poly. It has no padding, is not rated for wet, and has had no damage test. I assumed it would claim at the padded mailer's rate.

#### The 80% plastic commitment

The recommended package does not meet it. Recycled plastic counts as plastic in the current wording, and counting only virgin plastic would still give just 47%. But the full proposal is not needed to meet it either. **A paper mailer plus paper tape gets to 80.4%,** with the pillows and nine sizes left alone.

With the kraft mailer, that route is still 217 t of carbon better than today, and shows no clear difference on water or eutrophication. Compared with my recommendation it gives up 55 t of carbon, 1,825 m³ of water and 193 kg of nitrogen a year, and uses somewhat less fossil energy. The margin is thin: about 2% growth in carton volume would put us back under 80%. The deadline is the end of 2028, so there is time to pilot the kraft mailer first. The committee can then choose between accepting that cost and asking for the commitment to be reworded.

#### What could change these answers

I ran 27 tests on damage, trailer loading, recycling, landfill carbon storage, weights and factors. The recommended package stayed clearly better than today on carbon in every one and never came out worse on any measure, though its lead on water and eutrophication slips under 10% in two tests. The full proposal stayed clearly worse on carbon, water and eutrophication in every one. The padded mailer only ties today's poly on carbon when five assumptions are set in paper's favor at once. These answers are softer:

- **Kraft mailer.** Its carbon ties today's poly at a 0.91% claim rate. It is clearly better at poly's 0.59% or with credit for carbon stored in landfill, and clearly worse if it loads like the padded mailer.

- **Paper tape.** Its small carbon saving is gone if carton claims pass 1.64%. The pilot ran at 1.60%.

- **Lighter board.** Its saving holds until carton claims double, to 3.2%. But if this grade takes 10% more to make per kg than ordinary board, there is no clear difference. The mill should confirm.

- **Recycled poly.** Not piloted. Its carbon saving holds until claims pass 1.27%, about twice today's rate.

#### What I would ask the committee to approve on May 21

- The recycled poly mailer, paper tape and lighter board for the September build, with damage claims tracked for the first six weeks in **both** buildings. This exact mix has not been piloted. The carton pilot ran only at OMA1, where the two largest cartons are 2% of volume; at OMA2 they are 18%.

- A kraft mailer pilot that includes wet weather and counts full trailers. Pass mark: claims no higher than 0.91%.

- A mailer decision before June 21, when the Prairie Forge quote runs out. Lead time is six weeks after artwork approval.

*Basis: 6.15 million mailer and carton parcels, delivered undamaged, replacements included (which is why plastic reads 109 t, not the proposal's 108); factor library v2026-1. The factors are screening grade, good for this decision but not for public claims. Cost is left out, as you asked. Inputs, working and tests are in Plastic-Free_Parcel_LCA_Workbook.xlsx.*
