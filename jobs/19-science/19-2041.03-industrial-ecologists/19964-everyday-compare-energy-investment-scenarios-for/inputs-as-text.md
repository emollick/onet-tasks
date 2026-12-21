# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Emission\_factors\_Miami\_plant.xlsx

[Open the file](inputs/Emission_factors_Miami_plant.xlsx) · Excel workbook, 10 KB

**Sheet: Factors**

| Emission and life-cycle factors - Miami plant |   |   |   |   |
|---|---|---|---|---|
| Same set as the FY25 greenhouse gas inventory, plus life-cycle items added for the energy scenarios. GWP100, AR5. Rev. 12 Oct 2026, A. Mitchell |   |   |   |   |
| Item | Value | Unit | Counts in | Basis / note |
| Natural gas, combustion | 5.311 | kg CO2e / therm | Scope 1 | EPA emission factors: CO2 53.06 kg/MMBtu plus CH4 and N2O |
| Purchased electricity | see Grid path | kg CO2e / kWh | Scope 2 | eGRID FRCC subregion average, location-based. Solar we own and net-meter is credited at the same factor (we keep the RECs) |
| R-513A refrigerant, GWP100 | 573 | kg CO2e / kg | Scope 1 | Heat pump only. Charge is on the quote; use a 3% annual leak rate |
| Natural gas, upstream (production, pipeline, leakage) | 1.13 | kg CO2e / therm | Life cycle only | Scope 3 category 3. Held constant |
| Electricity, upstream fuel and line losses | 0.058 | kg CO2e / kWh | Life cycle only | Scope 3 category 3. Held constant. Applies to kWh bought or avoided |
| Solar PV system, embodied | 1050 | kg CO2e / kWdc | Life cycle only | Modules, racking, inverters including one inverter change. Once, at installation |
| Heat recovery skid and tank, embodied | 38000 | kg CO2e | Life cycle only | Estimated from shipping weight, stainless and carbon steel |
| Heat pump module, embodied | 46000 | kg CO2e | Life cycle only | Estimated from shipping weight |
| NOx, new boiler (30 ppm burner) | 0.036 | lb / MMBtu fired | Local air | Higher heating value basis |
| NOx, grid electricity | 0.34 | lb / MWh | Regional air | eGRID FRCC. Use for the first operating year only |
| Non-baseload grid factor (2026) | 0.428 | kg CO2e / kWh | Not used | Reference only. Company convention is the subregion average, so scenario results tie to the inventory |
| Inventory check, Scope 1+2, stationary sources and electricity |   |   |   |   |
| FY25 natural gas as reported | 2592 | t CO2e |   |   |
| FY25 electricity as reported | 1082 | t CO2e |   |   |
| FY25 total as reported (target base year) | 3674 | t CO2e |   |   |
| Plant target: Scope 1+2 in FY31 at least 25% below FY25. Adopted by the board March 2026. Fleet is under a separate target. The new boiler's own gain counts toward the target, but not as tonnes avoided by an alternative. |   |   |   |   |
| Delivered heat to fuel: therms = MMBtu delivered x 10 / boiler efficiency. Water at 8.34 lb/gal, 1 Btu/lb-F. |   |   |   |   |

**Sheet: Grid path**

| Grid emission factor by fiscal year |   |   |
|---|---|---|
| FY25-FY26: current eGRID figure. FY27 on: 3% a year decline, our planning assumption from the utility's ten-year site plan. |   |   |
| Fiscal year | kg CO2e / kWh | Status |
| FY25 | 0.369 | Inventory |
| FY26 | 0.369 | Inventory |
| FY27 | 0.3579 | Projected |
| FY28 | 0.3472 | Projected |
| FY29 | 0.3368 | Projected |
| FY30 | 0.3267 | Projected |
| FY31 | 0.3169 | Projected |
| FY32 | 0.3074 | Projected |
| FY33 | 0.2981 | Projected |
| FY34 | 0.2892 | Projected |
| FY35 | 0.2805 | Projected |
| FY36 | 0.2721 | Projected |
| FY37 | 0.2639 | Projected |
| FY38 | 0.256 | Projected |
| FY39 | 0.2483 | Projected |
| FY40 | 0.2409 | Projected |
| FY41 | 0.2337 | Projected |
| FY42 | 0.2267 | Projected |
| FY43 | 0.2199 | Projected |
| FY44 | 0.2133 | Projected |
| FY45 | 0.2069 | Projected |
| FY46 | 0.2007 | Projected |
| FY47 | 0.1946 | Projected |

## Finance\_evaluation\_basis\_2026-10-09.docx

[Open the file](inputs/Finance_evaluation_basis_2026-10-09.docx) · Word document, 38 KB

#### Evaluation basis: Miami plant energy scenarios

From: Denise Patel, CFO  
To: Abigail Mitchell, Sustainability & Energy  
Cc: Kwame Tesfaye, Controller  
Date: 9 October 2026

The Capital Committee meets on 5 November. Use the figures below for every scenario so that the five alternatives can be set side by side.

##### Financial basis

| **Item**        | **Use**                                                                                                                                                                                                                          |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Comparison case | Like-for-like boiler replacement. The boiler money is spent in every scenario, so each alternative is judged on its added cost and added savings against that case.                                                              |
| Timing          | Year 0 = FY27 (capital). Year 1 = FY28, first operating year. Run 20 operating years, FY28 to FY47. Fiscal year is October to September. In service 1 October 2027.                                                              |
| Discount rate   | 8.0% nominal, after tax, year-end cash flows; Year 0 not discounted                                                                                                                                                              |
| Energy prices   | Start from FY26 average per-unit charges on our own bills, including the taxes and fees charged on them. Per kWh charges for energy, per kW charges for demand, per therm charges for gas. Fixed customer charges do not change. |
| Price growth    | Electricity (kWh and kW) 2.5% a year, gas 3.0% a year, counted from FY26. FY28 is therefore two years of growth.                                                                                                                 |
| Operating costs | Vendor maintenance figures and the insurance figure are Year 1 amounts; grow 2.5% a year from Year 2. Mid-life replacements are quoted in the dollars of the year they fall in; do not grow them.                                |
| Residual value  | None at Year 20                                                                                                                                                                                                                  |
| Throughput      | Hold at FY26                                                                                                                                                                                                                     |
| Property tax    | Leave out. Kwame picks it up at the budget stage.                                                                                                                                                                                |
| Contingency     | None in the base figures. The 15% capital test covers it.                                                                                                                                                                        |

##### Tax

Confirmed by our tax adviser, Cynthia Fontenot at Fontenot Bellamy CPAs, on 6 October:

- Combined federal and Florida rate 25.3%. Assume we can use every deduction and credit in the year it arises. Tax applies to the net operating savings each year.

- Solar qualifies for the 30% investment tax credit (Section 48E). The array is under 1 MWac, so the wage and apprenticeship rules do not apply. Because construction starts after 4 July 2026, it must be in service by 31 December 2027. Miss that date and there is no credit.

- The credit basis is the solar contract price plus our own engineering and interconnection costs.

- No credit for heat recovery or the heat pump. No utility rebates are confirmed, so assume none.

- All alternative equipment is written off 100% for tax in the year it enters service. For solar, the write-off basis is cut by half of the credit. Take the credit and the write-off in Year 1. Ignore the Florida timing difference.

##### What the committee needs to see

For each alternative, against the comparison case:

- Added capital before and after the tax credit, and total project capital including the boiler

- Year 1 net savings before tax (energy savings less maintenance and insurance), and simple payback (capital after credit divided by those savings)

- After-tax NPV and IRR

- Tonnes of CO2e avoided, Scope 1+2, in Year 1 and over 20 years, and the life-cycle figure over 20 years

- Net cost per tonne: NPV with the sign reversed, divided by 20-year Scope 1+2 tonnes, not discounted

- NPV including our internal carbon value: \$75 per tonne of Scope 1+2 avoided, flat, not taxed, discounted at 8%. Show it separately from the financial NPV.

- Change in NOx in Year 1

- Whether the plant reaches its FY31 target

##### Tests, one at a time

| **Test**                         | **Low**                              | **High** |
|----------------------------------|--------------------------------------|----------|
| Gas price growth                 | 1.0%                                 | 5.0%     |
| Electricity price growth         | 1.0%                                 | 4.5%     |
| Capital cost of the alternatives | \-                                   | +15%     |
| Solar misses 31 December 2027    | No credit, full basis written off    | \-       |
| Grid emission factor             | Stays at the FY26 level through FY47 | \-       |

There is no fixed ceiling on this request. FY27 has \$2.3 million uncommitted, and the boiler comes out of that too. Anything above it means borrowing, which the committee will not like. The tax credit arrives in FY28, so it does not help FY27 cash. I want a recommendation, with the reason in plain terms.

Denise

## Miami\_plant\_utility\_data\_FY25-FY26.xlsx

[Open the file](inputs/Miami_plant_utility_data_FY25-FY26.xlsx) · Excel workbook, 17 KB

**Sheet: Electric**

| Coral Reach Linen Service - Miami plant - electric bills |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FPL, rate GSLD-1 (General Service Large Demand, 500-1,999 kW). One service, one meter (KV 4417082). Keyed from invoices. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FY | Service month | Read date | kWh | Billed demand (kW) | Customer charge (\$) | Base energy charge (\$) | Fuel charge (\$) | Environmental clause, per kWh (\$) | Base demand charge (\$) | Capacity, conservation &amp; storm clauses, per kW (\$) | Franchise fee, gross receipts &amp; sales tax (\$) | Invoice total (\$) | Note |
| FY25 | 2024-10-01 | 2024-11-01 | 245760 | 594 | 86.15 | 5431.3 | 6733.82 | 761.86 | 8345.7 | 2031.48 | 3695.67 | 27086 |   |
| FY25 | 2024-11-01 | 2024-12-01 | 231440 | 566 | 86.15 | 5114.82 | 6341.46 | 717.46 | 7952.3 | 1935.72 | 3499.37 | 25647.3 |   |
| FY25 | 2024-12-01 | 2025-01-01 | 233000 | 566 | 86.15 | 5149.3 | 6384.2 | 722.3 | 7952.3 | 1935.72 | 3512.34 | 25742.3 |   |
| FY25 | 2025-01-01 | 2025-02-01 | 229280 | 570 | 86.15 | 5067.09 | 6282.27 | 710.77 | 8008.5 | 1949.4 | 3492.46 | 25596.6 |   |
| FY25 | 2025-02-01 | 2025-03-01 | 226000 | 556 | 86.15 | 4994.6 | 6192.4 | 700.6 | 7811.8 | 1901.52 | 3426.56 | 25113.6 |   |
| FY25 | 2025-03-01 | 2025-04-01 | 249440 | 570 | 86.15 | 5512.62 | 6834.66 | 773.26 | 8008.5 | 1949.4 | 3660.01 | 26824.6 |   |
| FY25 | 2025-04-01 | 2025-05-01 | 248360 | 580 | 86.15 | 5488.76 | 6805.06 | 769.92 | 8149 | 1983.6 | 3678.63 | 26961.1 |   |
| FY25 | 2025-05-01 | 2025-06-01 | 250320 | 592 | 86.15 | 5532.07 | 6858.77 | 775.99 | 8317.6 | 2024.64 | 3728.04 | 27323.3 |   |
| FY25 | 2025-06-01 | 2025-07-01 | 254280 | 608 | 86.15 | 5619.59 | 6967.27 | 788.27 | 8542.4 | 2079.36 | 3805.12 | 27888.2 |   |
| FY25 | 2025-07-01 | 2025-08-01 | 263280 | 608 | 86.15 | 5818.49 | 7213.87 | 816.17 | 8542.4 | 2079.36 | 3879.92 | 28436.4 |   |
| FY25 | 2025-08-01 | 2025-09-01 | 258920 | 612 | 86.15 | 5722.13 | 7094.41 | 802.65 | 8598.6 | 2093.04 | 3854.72 | 28251.7 |   |
| FY25 | 2025-09-01 | 2025-10-01 | 241320 | 596 | 86.15 | 5333.17 | 6612.17 | 748.09 | 8373.8 | 2038.32 | 3664.29 | 26856 |   |
| FY26 | 2025-10-01 | 2025-11-01 | 241120 | 592 | 86.15 | 5328.75 | 6606.69 | 747.47 | 8317.6 | 2024.64 | 3651.59 | 26762.9 |   |
| FY26 | 2025-11-01 | 2025-12-01 | 223520 | 570 | 86.15 | 4939.79 | 6124.45 | 692.91 | 8008.5 | 1949.4 | 3444.59 | 25245.8 |   |
| FY26 | 2025-12-01 | 2026-01-01 | 219520 | 566 | 86.15 | 4851.39 | 6014.85 | 680.51 | 7952.3 | 1935.72 | 3400.31 | 24921.2 |   |
| FY26 | 2026-01-01 | 2026-02-01 | 222400 | 558 | 94.5 | 5448.8 | 6627.52 | 733.92 | 8715.96 | 2070.18 | 3743.16 | 27434 | New base rates and fuel factor from 1 Jan 2026 |
| FY26 | 2026-02-01 | 2026-03-01 | 220320 | 564 | 94.5 | 5397.84 | 6565.54 | 727.06 | 8809.68 | 2092.44 | 3742.56 | 27429.6 |   |
| FY26 | 2026-03-01 | 2026-04-01 | 244080 | 574 | 94.5 | 5979.96 | 7273.58 | 805.46 | 8965.88 | 2129.54 | 3989.33 | 29238.2 |   |
| FY26 | 2026-04-01 | 2026-05-01 | 244480 | 588 | 94.5 | 5989.76 | 7285.5 | 806.78 | 9184.56 | 2181.48 | 4035.73 | 29578.3 |   |
| FY26 | 2026-05-01 | 2026-06-01 | 243440 | 604 | 94.5 | 5964.28 | 7254.51 | 803.35 | 9434.48 | 2240.84 | 4075.13 | 29867.1 |   |
| FY26 | 2026-06-01 | 2026-07-01 | 243360 | 604 | 94.5 | 5962.32 | 7252.13 | 803.09 | 9434.48 | 2240.84 | 4074.4 | 29861.8 |   |
| FY26 | 2026-07-01 | 2026-08-01 | 256240 | 612 | 94.5 | 6277.88 | 7635.95 | 845.59 | 9559.44 | 2270.52 | 4216.05 | 30899.9 |   |
| FY26 | 2026-08-01 | 2026-09-01 | 254640 | 610 | 94.5 | 6238.68 | 7588.27 | 840.31 | 9528.2 | 2263.1 | 4195.38 | 30748.4 |   |
| FY26 | 2026-09-01 | 2026-10-01 | 228840 | 598 | 94.5 | 5606.58 | 6819.43 | 755.17 | 9340.76 | 2218.58 | 3923.93 | 28759 | Plant down 2 days, storm prep |
| FY25 total |   |   | 2931400 |   | 1033.8 | 64783.9 | 80320.4 | 9087.34 | 98602.9 | 24001.6 | 43897.1 | 321727 |   |
| FY26 total |   |   | 2841960 |   | 1108.95 | 67986 | 83048.4 | 9241.62 | 107252 | 25617.3 | 46492.2 | 340746 |   |
| Taxes and fees are charged on every line of the bill above them. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net metering (PSC Rule 25-6.065): solar output reduces billed kWh within the month; any excess carries forward at the same per-kWh charges and is settled at year end. It does not reduce billed kW unless output falls on the peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Gas**

| Coral Reach Linen Service - Miami plant - natural gas bills |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One utility account, two in-plant submeters. M-1 = boiler. M-2 = direct-fired dryers. Commodity bought on a monthly index through the marketer; distribution from the gas utility. |   |   |   |   |   |   |   |   |   |   |   |   |
| FY | Service month | M-1 boiler (therms) | M-2 dryers (therms) | Billed therms | Commodity price (\$/therm) | Commodity (\$) | Distribution &amp; riders, per therm (\$) | Customer charge (\$) | Taxes &amp; fees (\$) | Invoice total (\$) | Read (A actual, E estimated) | Note |
| FY25 | 2024-10-01 | 23047 | 15426 | 38473 | 0.412 | 15850.9 | 15466.1 | 400 | 2775.24 | 34492.3 | A |   |
| FY25 | 2024-11-01 | 24326 | 16035 | 40361 | 0.438 | 17678.1 | 16225.1 | 400 | 3001.53 | 37304.8 | A |   |
| FY25 | 2024-12-01 | 26019 | 17619 | 43638 | 0.521 | 22735.4 | 17542.5 | 400 | 3559.31 | 44237.2 | A |   |
| FY25 | 2025-01-01 | 25991 | 17375 | 43366 | 0.604 | 26193.1 | 17433.1 | 400 | 3852.29 | 47878.5 | A |   |
| FY25 | 2025-02-01 | 25636 | 17251 | 42887 | 0.583 | 25003.1 | 17240.6 | 400 | 3731.32 | 46375 | A |   |
| FY25 | 2025-03-01 | 26984 | 18443 | 45427 | 0.517 | 23485.8 | 18261.7 | 400 | 3687.9 | 45835.3 | A |   |
| FY25 | 2025-04-01 | 25371 | 16564 | 41935 | 0.489 | 20506.2 | 16857.9 | 400 | 3304.36 | 41068.4 | A |   |
| FY25 | 2025-05-01 | 23875 | 16118 | 39993 | 0.472 | 18876.7 | 16077.2 | 400 | 3093.47 | 38447.4 | A |   |
| FY25 | 2025-06-01 | 23364 | 15735 | 39099 | 0.468 | 18298.3 | 15717.8 | 400 | 3011.41 | 37427.5 | A |   |
| FY25 | 2025-07-01 | 23978 | 15607 | 39585 | 0.481 | 19040.4 | 15913.2 | 400 | 3093.44 | 38447 | A |   |
| FY25 | 2025-08-01 | 25462 | 16307 | 41769 | 0.463 | 19339 | 16791.1 | 400 | 3196.39 | 39726.6 | E | Meter locked out during yard paving, utility estimated |
| FY25 | 2025-09-01 | 18622 | 12942 | 31564 | 0.455 | 14361.6 | 12688.7 | 400 | 2401.91 | 29852.3 | A | Trued up to actual read |
| FY26 | 2025-10-01 | 23123 | 15274 | 38397 | 0.449 | 17240.2 | 15435.6 | 400 | 2894.14 | 35970 | A |   |
| FY26 | 2025-11-01 | 23667 | 15720 | 39387 | 0.487 | 19181.5 | 15833.6 | 400 | 3098.82 | 38513.9 | A |   |
| FY26 | 2025-12-01 | 24550 | 16580 | 41130 | 0.561 | 23073.9 | 16534.3 | 400 | 3500.72 | 43508.9 | A |   |
| FY26 | 2026-01-01 | 25181 | 16619 | 41800 | 0.628 | 26250.4 | 17493.3 | 400 | 3862.57 | 48006.3 | A | New distribution rate |
| FY26 | 2026-02-01 | 24202 | 16212 | 40414 | 0.611 | 24693 | 16913.3 | 400 | 3675.54 | 45681.8 | A |   |
| FY26 | 2026-03-01 | 26625 | 18004 | 44629 | 0.532 | 23742.6 | 18677.2 | 400 | 3746.74 | 46566.6 | A |   |
| FY26 | 2026-04-01 | 24685 | 16694 | 41379 | 0.498 | 20606.7 | 17317.1 | 400 | 3353.34 | 41677.2 | A |   |
| FY26 | 2026-05-01 | 23728 | 15295 | 39023 | 0.486 | 18965.2 | 16331.1 | 400 | 3123.43 | 38819.7 | A |   |
| FY26 | 2026-06-01 | 22262 | 15146 | 37408 | 0.479 | 17918.4 | 15655.2 | 400 | 2972.7 | 36946.4 | A |   |
| FY26 | 2026-07-01 | 23078 | 15466 | 38544 | 0.495 | 19079.3 | 16130.7 | 400 | 3115.87 | 38725.8 | A |   |
| FY26 | 2026-08-01 | 22455 | 15286 | 37741 | 0.488 | 18417.6 | 15794.6 | 400 | 3028.57 | 37640.8 | A |   |
| FY26 | 2026-09-01 | 19576 | 13205 | 32781 | 0.474 | 15538.2 | 13718.9 | 400 | 2594.99 | 32252 | A |   |
| FY25 total |   | 292675 | 195422 | 488097 |   | 241369 | 196215 | 4800 | 38708.6 | 481092 |   |   |
| FY26 total |   | 283132 | 189501 | 472633 |   | 244707 | 195835 | 4800 | 38967.4 | 484309 |   |   |
| Taxes and fees are charged on commodity, distribution and customer charge. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Production**

| Coral Reach Linen Service - Miami plant - production and wash water |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Clean pounds from the plant system. Water from the two tunnel-header meters. Hot = fresh make-up that goes through the hot-water tank. |   |   |   |   |   |   |   |   |
| FY | Service month | Operating days | Hotel (lb) | Cruise (lb) | Healthcare (lb) | Total clean (lb) | Hot make-up (kgal) | Cold make-up (kgal) |
| FY25 | 2024-10-01 | 27 | 1112000 | 625800 | 354500 | 2092300 | 1183.4 | 932.3 |
| FY25 | 2024-11-01 | 25 | 1124900 | 676600 | 369600 | 2171100 | 1224.2 | 965.9 |
| FY25 | 2024-12-01 | 26 | 1181800 | 770900 | 386400 | 2339100 | 1340.1 | 1023.4 |
| FY25 | 2025-01-01 | 27 | 1188600 | 751400 | 397700 | 2337700 | 1311 | 1034.4 |
| FY25 | 2025-02-01 | 24 | 1164200 | 752100 | 390900 | 2307200 | 1317.9 | 1009.6 |
| FY25 | 2025-03-01 | 26 | 1202000 | 861300 | 402500 | 2465800 | 1387.9 | 1101.9 |
| FY25 | 2025-04-01 | 26 | 1160300 | 744700 | 376000 | 2281000 | 1284.3 | 1028.4 |
| FY25 | 2025-05-01 | 27 | 1136500 | 656900 | 363400 | 2156800 | 1210.7 | 954.1 |
| FY25 | 2025-06-01 | 25 | 1108600 | 627300 | 344700 | 2080600 | 1174.3 | 913.6 |
| FY25 | 2025-07-01 | 26 | 1153000 | 627800 | 367100 | 2147900 | 1228.1 | 958.9 |
| FY25 | 2025-08-01 | 26 | 1081500 | 606900 | 359900 | 2048300 | 1150.3 | 900.9 |
| FY25 | 2025-09-01 | 26 | 1071200 | 527100 | 311200 | 1909500 | 1064.9 | 850.8 |
| FY26 | 2025-10-01 | 27 | 1104100 | 625600 | 361500 | 2091200 | 1168.1 | 900.5 |
| FY26 | 2025-11-01 | 25 | 1088800 | 662800 | 366700 | 2118300 | 1202.9 | 919.9 |
| FY26 | 2025-12-01 | 26 | 1148600 | 732000 | 384100 | 2264700 | 1270.3 | 966.9 |
| FY26 | 2026-01-01 | 27 | 1148100 | 743700 | 386800 | 2278600 | 1241 | 967.4 |
| FY26 | 2026-02-01 | 24 | 1144600 | 700800 | 384800 | 2230200 | 1249.5 | 960.9 |
| FY26 | 2026-03-01 | 26 | 1179000 | 838200 | 415300 | 2432500 | 1348.5 | 1038.5 |
| FY26 | 2026-04-01 | 26 | 1150300 | 736000 | 389800 | 2276100 | 1255.5 | 996.2 |
| FY26 | 2026-05-01 | 26 | 1097400 | 634600 | 375700 | 2107700 | 1165.1 | 908.7 |
| FY26 | 2026-06-01 | 26 | 1081500 | 589400 | 356300 | 2027200 | 1123.7 | 849.5 |
| FY26 | 2026-07-01 | 26 | 1127800 | 632600 | 353000 | 2113400 | 1164.1 | 896.7 |
| FY26 | 2026-08-01 | 26 | 1083200 | 615900 | 349700 | 2048800 | 1138.7 | 888 |
| FY26 | 2026-09-01 | 24 | 998600 | 475300 | 307600 | 1781500 | 989.9 | 751.9 |
| FY25 total |   | 311 | 13684600 | 8228800 | 4423900 | 26337300 | 14877.1 | 11674.2 |
| FY26 total |   | 309 | 13352000 | 7986900 | 4431300 | 25770200 | 14317.3 | 11045.1 |

## Proposal\_solar\_Keystrand\_KS-2609-114.pdf

[Open the file](inputs/Proposal_solar_Keystrand_KS-2609-114.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Keystrand Solar & Electric, LLC
Doral, FL  |  Commercial rooftop solar  |  Design, build, maintain
Proposal KS-2609-114 - 744 kWdc rooftop solar
Page 1
Proposal
KS-2609-114
Date
22 September 2026
Customer
Coral Reach Linen Service, 3620 NW 71st Street, Miami, FL 33147
Prepared by
James Fisher, Commercial Projects
Valid
120 days
System
Item
Description
Array size
744.0 kWdc: 1,200 modules at 620 W
Inverters
600 kWac, ten 60 kW string inverters, 480 V
Mounting
Attached low-slope racking, 10 degree tilt, facing south, with Miami-Dade product
approval for high-velocity hurricane zone
Roof area used
About 48,000 sq ft of 105,000 sq ft
Interconnection
FPL net metering, Tier 3 (over 100 kW to 2 MW)
Module warranty
25 years product, 30 years output. First-year output as tabled, then 0.5% a year loss
RECs
Remain with the system owner
Sourcing
Modules and inverters meet the material assistance threshold for projects started in 2026.
Certificate supplied at contract
Price
Item
Amount
Modules, inverters and racking
$812,300
Electrical balance of system and switchgear tie-in
$286,700
Installation labor, crane and safety
$274,500
Design, permits, commissioning and monitoring setup
$113,000
Contract price
$1,486,500
Not included: structural letter for the existing roof, utility application fee and study, insurance.

--- page 2 of 2 ---
Keystrand Solar & Electric, LLC
Doral, FL  |  Commercial rooftop solar  |  Design, build, maintain
Proposal KS-2609-114 - 744 kWdc rooftop solar
Page 2
Expected output, first full year (AC, after losses)
Month
kWh
Month
kWh
January
79,710
July
98,210
February
82,580
August
96,740
March
101,990
September
84,480
April
105,970
October
84,410
May
105,320
November
74,540
June
92,990
December
73,660
Year
1,080,600
Modeled on typical-year weather for Miami International Airport, 14% system losses. Specific output 1,452 kWh per
kWdc.
Operating costs
Item
Amount
Maintenance plan: two cleanings, annual electrical test, monitoring, storm inspection
$9,670 a year
Inverter replacement, year 13 (price in year-13 dollars)
$64,000
Savings illustration
For illustration only. Uses your average all-in electric cost and a 4% annual price increase. Your tax adviser should
confirm the credit.
Item
Value
Average electric cost used
$0.120 per kWh
First-year savings
$129,672
Contract price after 30% federal credit
$1,040,550
Simple payback
8.0 years
Schedule
Contract by 15 January 2027. Permits and utility study February to May. Construction June to August. Permission to
operate expected by 17 September 2027, about fifteen weeks before the 31 December 2027 tax credit date.
Terms
10% with contract, 40% on module delivery, 40% on mechanical completion, 10% on permission to operate.
Workmanship warranty 10 years.
```

## Quote\_boiler\_Dunmore\_Q26-3318.pdf

[Open the file](inputs/Quote_boiler_Dunmore_Q26-3318.pdf) · PDF, 4 KB

```
Dunmore Boiler & Mechanical, Inc.
Hialeah, FL  |  Sales, installation and service of commercial boilers
Quote Q26-3318 - Boiler replacement
Page 1
Quote
Q26-3318, rev. 1
Date
18 September 2026
Customer
Coral Reach Linen Service, 3620 NW 71st Street, Miami, FL 33147
Attention
Marcus Hayes, Plant Engineer
Valid
150 days
Scope
Remove one 1994 fire-tube steam boiler and furnish and install one new packaged boiler in the same bay, connected
to existing steam header, feedwater, gas train and stack breeching.
Item
Description
Boiler
One 300 HP, 3-pass wet-back fire-tube, 150 psig design, operating 110 psig steam
Burner
Natural gas, 30 ppm NOx (0.036 lb/MMBtu), 8:1 turndown, oxygen trim
Efficiency
83% fuel-to-steam at high fire. 80% seasonal expected at your load profile, including
blowdown and cycling
Controls
Combustion controls, low-water cutoffs, Modbus output to plant system
Site work
Rigging, pad repair, piping tie-ins, insulation, startup, operator training
Permits
County mechanical permit and state boiler certificate included
Price
Item
Amount
Boiler, burner and controls
$268,900
Removal and disposal of existing unit
$31,400
Installation, piping, stack and electrical
$98,700
Startup, permits and training
$13,600
Total installed
$412,600
Annual service agreement: same scope and price as your current agreement with us ($11,800 a year).
Schedule
Equipment lead time 26 weeks from order. Outage 8 days. Order needed by 1 February 2027 to hold the 4
September 2027 outage.
Terms
30% with order, 60% on delivery, 10% on acceptance. Temporary rental boiler during the outage is not included; the
customer plans the outage for a shutdown week.
```

## Quote\_heat\_recovery\_Hollis-Brandt\_HB-7742.pdf

[Open the file](inputs/Quote_heat_recovery_Hollis-Brandt_HB-7742.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Hollis-Brandt Process Heat
Charlotte, NC  |  Wastewater heat recovery and industrial heat pumps for laundries
Quote HB-7742 - Wastewater heat recovery with heat pump option
Page 1
Quote
HB-7742
Date
11 September 2026
Customer
Coral Reach Linen Service, 3620 NW 71st Street, Miami, FL 33147
Prepared by
Amanda Garcia, Applications Engineer
Valid
180 days
Base bid: wastewater heat exchanger
Tunnel and extractor effluent is screened for lint, held in a pit, and pumped through a self-cleaning shell-and-tube
exchanger against fresh hot make-up water.
Item
Value
Effluent temperature, in
116 F average
Fresh water, in / out
78 F / 106 F
Design fresh flow
75 gpm
Screen, pit pumps, circulation pumps
33,700 kWh a year; 6 kW added to billed demand
Maintenance
$5,200 a year: tube inspection, screen parts, pump seals
Expected life
20 years plus
Installed price, including tank, controls, piping
$286,400
Option 1: heat pump module (requires base bid)
Water-to-water heat pump takes further heat from the effluent after the exchanger and raises make-up water from the
exchanger outlet to 140 F.
Item
Value
Fresh water, in / out
106 F / 140 F
Nominal heating capacity
1,000 MBH
Seasonal COP at these temperatures, pumps
included
4.2
Added billed demand
58 kW
Refrigerant
R-513A, 95 kg charge
Maintenance
$9,800 a year
Compressor overhaul, year 10 (price in year-10
dollars)
$41,000
Expected life
20 years
Added installed price
$538,000
Not included in Option 1: electrical feeder and breaker from your main switchboard.

--- page 2 of 2 ---
Hollis-Brandt Process Heat
Charlotte, NC  |  Wastewater heat recovery and industrial heat pumps for laundries
Quote HB-7742 - Wastewater heat recovery with heat pump option
Page 2
Savings estimate
Based on survey data from our site visit of 12 May 2026. Assumes 16,500 kgal a year of hot make-up, existing boiler
at 72% efficiency, and gas at $1.18 per therm. Please substitute your own figures.
Base bid
Option 1
Heat delivered (MMBtu a year)
3,660
4,304
Gas saved (therms a year)
50,839
59,784
Electricity used by heat pump (kWh a year)
-
300,371
Net savings a year, energy charges only
$59,990
$51,021
Simple payback
4.8 years
10.5 years
Installation
Pit work and equipment setting can be done while the plant runs. Final tie-ins to the hot-water header take four days
with the header out of service. We can work inside your boiler outage if we have an order by 26 February 2027.
Connections for Option 1 are supplied blanked with the base bid, so the module can be added later without a header
outage.
Guarantee
Outlet temperature of 106 F is guaranteed at design flow with effluent at or above 114 F. Heat pump COP is
guaranteed within 5% at the stated temperatures.
Terms
30% with order, 60% on shipment, 10% after a 30-day performance run. Freight to Miami included. Sales tax
included.
```

## Scenario\_definitions\_2026-09-30.docx

[Open the file](inputs/Scenario_definitions_2026-09-30.docx) · Word document, 38 KB

#### Miami plant energy: scenario definitions

Meeting of 30 September 2026, plant conference room  
Present: Marcus Hayes (plant engineer), Yolanda Tidwell (production), Jennifer Richardson (customer accounts), Abigail Mitchell (notes)

##### Why now

The 1994 fire-tube boiler failed its tube inspection in August. The insurer has extended cover to 30 September 2027 and no further. It has to be replaced in FY27 whatever else we do. That opens the wall and the piping once, so this is the time to settle the rest.

Jennifer: two cruise lines and one hotel group, together about 40% of our pounds, now ask for progress against the FY31 target at each renewal. The first renewal is in spring 2028.

##### Scenarios

| **Ref** | **Scenario**                    | **What is built**                                    |
|---------|---------------------------------|------------------------------------------------------|
| A       | Like-for-like (comparison case) | New 300 HP gas boiler                                |
| B       | Rooftop solar                   | A + 744 kWdc rooftop array                           |
| C       | Heat recovery                   | A + wastewater heat exchanger preheating hot make-up |
| D       | Heat recovery and heat pump     | C + heat pump module on the same wastewater loop     |
| E       | Heat recovery and solar         | C + solar as in B                                    |
| F       | All three                       | D + solar as in B                                    |

##### Technical basis (Marcus)

- Old boiler runs at 72% seasonal efficiency, from the March 2026 audit. New boiler 80%, same basis. Steam and hot water demand do not change, so boiler gas falls in that ratio in every scenario, A included. Dryers are direct-fired and are not affected by any of this.

- Fresh hot make-up comes in at 78 F on average and is stored at 150 F. Heat exchanger lifts it to 106 F. Heat pump lifts it from 106 F to 140 F. Boiler does the last 10 F and all the ironer and tunnel steam.

- Availability: heat exchanger 95%, heat pump 92%. When either is down, the boiler covers.

- Boiler stays at 300 HP in every scenario. Ironers set the size and we start up cold on Mondays.

- Use FY26 metered hot make-up for volumes. The heat recovery vendor sized on higher volumes and the old boiler.

- Solar gets no demand savings. Our peak sets between 5 and 7 am when the second tunnel and the ironers come up together. Output never exceeds monthly use, so all of it is worth the per-kWh charges.

- Heat exchanger pumps and the heat pump do add to billed demand, all twelve months. Figures are on the quote.

- Heat pump needs a new feeder and breaker, ours to provide: \$22,000.

- Solar needs a structural letter and the FPL Tier 3 interconnection application and study, ours to provide: \$18,500.

- Roof was replaced in 2023 with a 25-year membrane. No re-roofing inside the study period.

Insurance: broker quotes \$7,400 a year added windstorm and property premium for the array. Nothing extra for the indoor equipment.

Yolanda: tie-ins for the heat exchanger have to share the boiler outage, 4 to 12 September 2027 (Labor Day week). Coming back later for the heat exchanger means another outage of about four days. The heat pump can be added later on blanked connections without one.

##### Looked at and dropped

- Battery: early-morning peak is flat and long, and there is no room in the switchgear yard.

- Solar hot water: competes with heat recovery for the same low-temperature load.

- Renewable natural gas contract: only offer was 10 years take-or-pay at about four times our commodity price.
