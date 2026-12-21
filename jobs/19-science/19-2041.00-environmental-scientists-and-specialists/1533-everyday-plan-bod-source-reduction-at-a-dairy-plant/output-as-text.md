# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Billings\_BOD\_reduction\_workbook.xlsx

[Open the file](output/Billings_BOD_reduction_workbook.xlsx) · Excel workbook, 143 KB

**Sheet: Summary**

| Billings plant BOD source reduction plan - results |   |   |   |
|---|---|---|---|
| Work request ENV-26-1187. Workbook behind the plan. Every figure here is a live formula. |   |   |   |
| Result | Value | Units | Where it comes from |
| Baseline BOD at MH-1 | 2860.49 | lb/day | Baseline |
| With Line 5, nothing done | 3510.49 | lb/day | Baseline; the permit limit is 3,000 |
| Operating target | 2400 | lb/day | ENV-07, 80% of the limit |
| Reduction required | 1110.49 | lb/day | Baseline |
| Booked reduction, package | 1405.23 | lb/day | Measures, at 85% of trial |
| BOD at MH-1 after the plan, with Line 5 | 2105.26 | lb/day | Measures |
| Room under the target | 294.741 | lb/day |   |
| Installed cost | 148900 | \$ | Savings |
| Capital left | 1100 | \$ |   |
| Net annual savings | 328318 | \$ per year | Savings, after hauling |
| Payback, package | 0.4535 | years | ENV-07 limit is 3 |
| Hauling | 35700 | \$ per year | Feed tank, one stop every weekday |
| Checks |   |   |   |
| Check | Result |   | Detail |
| Sources within 10% of MH-1 | Yes |   | Closure on BOD |
| Meets the operating target with Line 5 | Yes |   |   |
| Within the capital | Yes |   |   |
| Every measure pays back in 3 years or less | Yes |   | With tank and hauling shared by gallons |
| Package pays back in 3 years or less | Yes |   |   |
| Savings agree with the City surcharge formula | Yes |   | Savings, cross-checks |
| Savings agree with the Alternatives sheet | Yes |   | Two separate calculations. Only agrees while the Measures switches match the plan row |
| Average day in the feed tank holds 3.5% solids | Yes |   | Low-return days can fall short. See Feed tank |
| TSS and flow stay under 80% of their limits | Yes |   | Line 5 TSS is an assumption |
| Everything ordered on the PO date arrives before its window | Yes |   | Schedule |
| How to follow the savings |   |   |   |
| 1. Measures: lb of BOD each measure takes out, in order. The 1/0 column turns a measure on or off. |   |   |   |
| 2. Savings: turns the booked lb and gallons into dollars, one row per measure, one column per kind of saving. |   |   |   |
| 3. Options and Alternatives: why these measures and not others. |   |   |   |
| 4. Feed tank: gallons, hauling cost and solids. Rinse settings: the table for the PLC. |   |   |   |
| Blue on yellow is typed in from the attachments. Everything else is a formula. Calculated lb, gallons and dollars are not rounded, so printed figures can differ by 1. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = typed in from the source named beside it. Change a value here and everything follows. |   |   |   |
| Limits and target |   |   |   |
| Item | Value | Units | Source |
| BOD5 permit limit, monthly average | 3000 | lb/day | City permit BIU-0147 extract |
| BOD5 permit limit, daily maximum | 4200 | lb/day | City permit BIU-0147 extract |
| TSS permit limit, monthly average | 1500 | lb/day | City permit BIU-0147 extract |
| Flow permit limit, monthly average | 165000 | gal/day | City permit BIU-0147 extract |
| Operating target, share of limit | 0.8 |   | ENV-07 Rev 4 rule 1 |
| BOD operating target | 2400 | lb/day | Calculated |
| Line 5 BOD | 650 | lb/day | Walkdown notes 10/6/26, design basis |
| Line 5 flow | 9500 | gal/day | Walkdown notes 10/6/26, design basis |
| Line 5 TSS per lb BOD (assumed) | 0.3 | lb/lb | ASSUMPTION: no TSS in the Line 5 design basis. Set close to the plant average on the Baseline sheet |
| Capital available, FY27 | 150000 | \$ | Walkdown notes 10/6/26 |
| Booking factor | 0.85 |   | ENV-07 Rev 4 rule 5 |
| Longest payback allowed | 3 | years | ENV-07 Rev 4 rule 6 |
| Rates and factors |   |   |   |
| Item | Value | Units | Source |
| Surcharge, BOD above base | 0.39 | \$ per lb | City Schedule C, FY27 |
| Surcharge, TSS above base | 0.31 | \$ per lb | City Schedule C, FY27 |
| Surcharge base strength, BOD and TSS | 300 | mg/L | City Schedule C, FY27 |
| Water | 3.45 | \$ per 1,000 gal | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Sewer volume charge | 4.6 | \$ per 1,000 gal | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Milk kept as product | 0.195 | \$ per lb | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Production days | 255 | per year | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Production weeks | 51 | per year | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Load conversion | 8.34 | lb/gal of water | City permit Part 2 |
| Weight of milk | 8.6 | lb/gal | Standard value for fluid milk, assumed |
| BOD5 per COD, this plant | 0.62 |   | CIP\_and\_line\_trials, Rinse samples (24 pairs) |
| BOD in whole milk, rinses, interface | 0.104 | lb per lb | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Total solids in whole milk | 0.125 | lb per lb | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| BOD in returned product | 0.105 | lb per lb | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Total solids in returned product | 0.126 | lb per lb | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| BOD in chocolate milk | 0.13 | lb per lb | Options\_and\_rates, Rates sheet (D. Phillips, 10/8/26) |
| Plant facts |   |   |   |
| Item | Value | Units | Source |
| Returned product | 3400 | lb/day | Survey, Breakdown notes (dock log Aug 3 - Sep 25) |
| Changeovers today | 4 | per day | Survey, Breakdown notes |
| Changeovers, chocolate last | 2 | per day | Options list, L |
| Days a week chocolate last works | 4 | of 5 | Walkdown notes 10/6/26: not Thursday |
| BOD per changeover | 25 | lb | Survey, Breakdown notes |
| Filler drips, jams, start-up cartons | 140 | lb BOD/day | Survey, Breakdown notes |
| HTST divert events | 6 | per day | Survey, Breakdown notes (2 x 3) |
| Trial and quoted results |   |   |   |
| Item | Value | Units | Source |
| K: S9 load down at 30-minute interval | 0.28 |   | Other trials |
| J: S10 load down with dry pickup | 0.2 |   | Other trials |
| H: PT pre-rinse load down with air blow | 0.25 |   | Other trials |
| B: returned product to the tank | 0.97 |   | Options list |
| E: what still goes to the divert line | 1 |   | Options list |
| G: purges and drips caught | 0.6 |   | Options list |
| M: final rinse available for reuse | 8400 | gal/day | Options list |
| N: cultured room (S7) load | 0.45 |   | Options list |
| P: MH-1 BOD | 0.5 |   | Options list |
| P: running cost | 210000 | \$ per year | Options list |
| Feed hauling and rinse rules |   |   |   |
| Item | Value | Units | Source |
| Price per stop | 140 | \$ | Pryor Creek quote PC-1062 |
| Most gallons per stop | 5500 | gal | Pryor Creek quote PC-1062 |
| Least total solids, as blended | 0.035 |   | Pryor Creek quote PC-1062 |

… (23 more rows in the original file)

**Sheet: Measures**

| Load: what each measure takes out, in order |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ENV-07 rules 3, 4 and 5: stop the loss first, count each measure on what the one before it leaves, then book 85%. Column D is the on/off switch. |   |   |   |   |   |   |   |   |   |   |
| ID | Measure | Source | In plan (1/0) | Load it acts on, lb/day | Share removed | Trial result, lb/day | Counted in plan, lb/day | Booked, lb/day | MH-1 load after, with Line 5 | Basis |
|   | Today plus Line 5 |   |   |   |   |   |   |   | 3510.49 | Baseline sheet |
| L | Chocolate last | S6 | 1 | 100 | 0.4 | 40 | 40 | 34 | 3476.49 | Four days a week at 2 changeovers, Thursday stays at 4: average 2.4 a day |
| K | Separator desludge every 30 min | S9 | 1 | 164.975 | 0.28 | 46.1931 | 46.1931 | 39.2641 | 3437.23 | Share of the whole S9 load, from the trial |
| J | Drain baskets and dry pickup | S10 | 0 | 136.96 | 0.2 | 27.3919 | 0 | 0 | 3437.23 | Not in the plan. Set to 1 to test it |
| H | Air blow on transfer lines | S5 | 1 | 403.677 | 0.25 | 100.919 | 100.919 | 85.7814 | 3351.45 | Acts on the PT pre-rinse load, not all of S5 |
| F | HTST turbidity sensors | S3 | 1 | 486.014 | 0.6666 | 323.968 | 323.968 | 275.373 | 3076.07 | Six events a day, timer load less sensor load |
| B | Returns to the tank | S8 | 1 | 357 | 0.97 | 346.29 | 346.29 | 294.346 | 2781.73 | Returned product only. Floor rinse water in S8 is not counted |
| C | Tanker bay first rinse | S1 | 1 | 136.215 | 0.7628 | 103.904 | 103.904 | 88.3184 | 2693.41 | Seconds 0 to the TB cut-off |
| D1 | Skid 1 first rinse (silos) | S2 | 1 | 84.3647 | 0.8289 | 69.9265 | 69.9265 | 59.4375 | 2633.97 | Seconds 0 to the RS cut-off |
| D2 | Skid 2 first rinse (tanks) | S5 | 1 | 302.758 | 0.8576 | 259.655 | 259.655 | 220.707 | 2413.26 | On what air blow (H) leaves behind |
| D3 | Skid 3 first rinse (cultured vats) | S7 | 1 | 228.368 | 0.8772 | 200.315 | 200.315 | 170.267 | 2243 | Seconds 0 to the CV cut-off |
| E | HTST interface to feed | S3 | 1 | 162.045 | 1 | 162.045 | 162.045 | 137.739 | 2105.26 | On what the sensors (F) leave behind |
| G | Filler purge and drip collection | S6 | 0 | 200 | 0.6 | 120 | 0 | 0 | 2105.26 | Not in the plan. On what chocolate last (L) leaves. Set to 1 to test it |
|   | Package |   |   |   |   | 1800.61 | 1653.22 | 1405.23 | 2105.26 |   |
| Does it hold? |   |   |   |   |   |   |   |   |   |   |
|   | Operating target, lb/day |   |   |   |   |   |   |   | 2400 |   |
|   | Room under the target, lb/day |   |   |   |   |   |   |   | 294.741 |   |
|   | Share of trial results needed to just reach the target |   |   |   |   |   |   |   | 0.6717 |   |
|   | Load if every measure lands at 81% of trial (low end in ENV-07) |   |   |   |   |   |   |   | 2171.39 |   |
|   | Load if the feed tank is not running (stop-loss measures only) |   |   |   |   |   |   |   | 3076.07 |   |
|   | Load if skids 1-3 recovery (D) delivers nothing |   |   |   |   |   |   |   | 2555.67 |   |
|   | Load if booked removal is used at each step of the chain instead |   |   |   |   |   |   |   | 2052.92 |   |
|   | Load if the PT feed setting is cut back to the Rinse calc value once air blow runs |   |   |   |   |   |   |   | 2119.09 |   |
|   | Load added on a day the feed tank is down, lb |   |   |   |   |   |   |   | 970.815 |   |
|   | Days a month (21 days) the tank can be down before the average passes the target |   |   |   |   |   |   |   | 6 |   |
|   | MH-1 load to see before Line 5 starts (target less Line 5) |   |   |   |   |   |   |   | 1750 |   |
|   | MH-1 load expected before Line 5 starts |   |   |   |   |   |   |   | 1455.26 |   |
| TSS and flow at MH-1 with Line 5, after the plan |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Before | After | 80% of limit |   |
|   | TSS, lb/day |   |   |   |   |   | 1040 | 663.855 | 1200 |   |
|   | Flow, gal/day |   |   |   |   |   | 125860 | 118215 | 132000 |   |

**Sheet: Savings**

| Savings and payback for the measures in the plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENV-07 rules 5, 6 and 7. Dollars per year at booked (85%) results. Tank cost and hauling are shared by gallons sent to the tank. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Measure | In plan | Booked BOD, lb/day | TSS per lb BOD | Booked TSS, lb/day | Product kept, lb/day | Gallons kept out of sewer, gal/day | Rinse water saved, gal/day | BOD surcharge, \$ | TSS surcharge, \$ | Lost base allowance, \$ | Water and sewer, \$ | Product kept, \$ | Gross savings, \$/yr | Share of hauling, \$ |
| L | Chocolate last | 1 | 34 | 0.2587 | 8.7949 | 261.538 | 30.4114 | 0 | 3381.3 | 695.237 | -13.582 | 35.6726 | 13005 | 17103.6 | 0 |
| K | Separator desludge every 30 min | 1 | 39.2641 | 0.4002 | 15.7117 | 0 | 0 | 0 | 3904.81 | 1242.01 | 0 | 0 | 0 | 5146.83 | 0 |
| J | Drain baskets and dry pickup | 0 | 0 | 0.6715 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H | Air blow on transfer lines | 1 | 85.7814 | 0.2622 | 22.4877 | 824.822 | 95.9095 | 0 | 8530.96 | 1777.65 | -42.8338 | 112.502 | 41014.3 | 51392.5 | 0 |
| F | HTST turbidity sensors | 1 | 275.373 | 0.2398 | 66.0328 | 2647.82 | 484.5 | 0 | 27385.8 | 5219.89 | -216.381 | 568.318 | 131663 | 164620 | 0 |
| T | HTST pre-rinse timer, 600 to 300 s | 1 | 0 | 0 | 0 | 0 | 0 | 935 | 0 | 0 | -417.577 | 1919.32 | 0 | 1501.74 | 0 |
| B | Returns to the tank | 1 | 294.346 | 0.2698 | 79.4162 | 0 | 325.965 | 0 | 29272.8 | 6277.85 | -145.578 | 382.357 | 0 | 35787.4 | -3541.28 |
| C | Tanker bay first rinse | 1 | 88.3184 | 0.2781 | 24.5607 | 0 | 490.875 | 624.75 | 8783.26 | 1941.52 | -498.246 | 1858.25 | 0 | 12084.8 | -5332.85 |
| D | Skids 1-3 first rinse | 1 | 450.412 | 0.28 | 126.117 | 0 | 2188.75 | 2188.75 | 44793.5 | 9969.52 | -1955.02 | 7060.36 | 0 | 59868.3 | -23778.5 |
| E | HTST interface to feed | 1 | 137.739 | 0.2398 | 33.0289 | 0 | 280.5 | 0 | 13698.1 | 2610.93 | -125.273 | 329.026 | 0 | 16512.8 | -3047.34 |
| G | Filler purge and drip collection | 0 | 0 | 0.2587 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Package |   | 1405.23 |   | 376.149 | 3734.18 | 3896.91 | 3748.5 | 139751 | 29734.6 | -3414.49 | 12265.8 | 185682 | 364018 | -35700 |
| Cross-checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Surcharge from the City formula, today plus Line 5, \$/yr |   |   |   |   |   |   |   | 375121 |   |   |   |   |   |   |
|   | Same, after the plan, \$/yr |   |   |   |   |   |   |   | 209050 |   |   |   |   |   |   |
|   | Drop in surcharge, City formula |   |   |   |   |   |   |   | 166071 |   |   |   |   |   |   |
|   | Drop in surcharge, sum of measures (columns J + K + L) |   |   |   |   |   |   |   | 166071 |   |   |   |   |   |   |
|   | Difference, should be 0 |   |   |   |   |   |   |   | 0 |   |   |   |   |   |   |
|   | Booked BOD here less booked BOD on Measures, should be 0 |   |   |   |   |   |   |   | 0 |   |   |   |   |   |   |
|   | Package payback with no value at all for product kept, years |   |   |   |   |   |   |   | 1.0439 |   |   |   |   |   |   |
|   | Payback on C if rinse time savings are left out (they can be had for free), years |   |   |   |   |   |   |   | 2.9131 |   |   |   |   |   |   |
|   | Payback on D, same test, years |   |   |   |   |   |   |   | 1.795 |   |   |   |   |   |   |
|   | Lost base allowance: the City charges only for load above 300 mg/L. Each 1,000 gal kept out of the sewer also removes 2.5 lb of free BOD and TSS, worth \$1.75. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | No product credit on K: the trial did not split sludge from milk. No product credit on anything sent to feed. Hauling is at full cost, not 85%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Options**

| Every option: decision and reason |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All 14 options on the October list, plus the HTST rinse timer. |   |   |   |   |   |   |   |
| ID | Option | Decision | Installed cost, \$ | Booked BOD if run, lb/day | Net savings if run, \$/yr | Payback, years | Reason |
| A | Feed recovery tank | Do now | 46500 |   |   |   | Needed for B, C, D and E. Without it the plant is over the permit limit once Line 5 runs. Cost is shared across those four. |
| B | Returns tipping station | Do now | 6200 | 294.346 | 32246.1 | 0.3353 | Second largest reduction in the plan. Returns also keep the tank above the hauler's 3.5% solids. |
| C | Tanker bay first-rinse recovery | Do now | 9800 | 88.3184 | 6751.94 | 2.4802 | Passes with its full share of the tank and hauling. First to drop if prices come in high: the target is still met without it. |
| D | CIP first-rinse recovery, skids 1-3 | Do now | 27500 | 450.412 | 36089.8 | 1.6202 | Largest reduction in the plan. No mix of A to L reaches the target without it. |
| E | HTST interface to feed | Do now | 5400 | 137.739 | 13465.4 | 0.6958 | Counted only on the 55 gal per event the sensors leave. Strongest stream in the tank after returns. |
| F | HTST turbidity sensors | Do now | 41000 | 275.373 | 164620 | 0.2491 | Largest saving. Full-strength milk stays in product instead of going to drain or feed. |
| G | Filler purge and drip collection | Wait, FY28 | 14000 | 102 | 12312.5 | 1.1371 | Passes payback, but does not fit under \$150,000 with the measures above. First in line for FY28. |
| H | Air blow on tank transfer lines | Do now | 12500 | 85.7814 | 51392.5 | 0.2432 | Pushes the line into the filler bowl, so it is product. Comes before D on the same circuits. |
| J | Drain baskets and dry pickup | Wait, FY28 | 3200 | 23.2831 | 3551.36 | 0.9011 | Passes payback but takes the package over \$150,000. Small load. Two-week lead and no outage, so it is the quick add if the plan falls short. |
| K | Separator interval 20 to 30 min | Do now | 0 | 39.2641 | 5146.83 |   | No cost. QA checks cell count and plate count daily for two weeks. |
| L | Chocolate run order | Do now | 0 | 34 | 17103.6 |   | No cost. Average 2.4 changeovers a day, not 2, because Thursday stays at four. |
| M | Final-rinse reuse | No | 38000 | 0 | 11188 | 3.3965 | No BOD comes out. Fails payback at the rates and gallons left after the new rinse times. Final rinse follows acid, so it cannot be used for the seconds that go to feed. |
| N | Pigging, cultured lines | No | 96000 | 146.416 | not established | not established | Cannot be in before Line 5. Arrives after the last plant-down window, and pigs will not pass the reducers without re-piping, which is unpriced and needs three weeks down. |
| P | Equalization and DAF | No | 1350000 | 1215.71 | -60708.7 | never | Nine times the capital available, arrives in August 2027, and costs more to run than it saves. Treatment is last in the ENV-07 order. |
| T | HTST pre-rinse timer, 600 to 300 s | Do now | 0 | 0 | 1501.74 |   | Not on the list. Comes out of the rinse trials. Timer change only, no cost. |
| B, C, D and E paybacks include their share of the tank and hauling. G assumes the tank is already there and adds no extra stop. |   |   |   |   |   |   |   |

**Sheet: Alternatives**

| Combinations of measures compared |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 256 combinations of the eight measures that cost money, with chocolate last, 30-minute desludge and the HTST timer in every one. Same rules and rates as the plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Value of each measure on its own terms (not affected by the switches on Measures) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   |   |   |   |   |   |   |   |   | Booked BOD, lb/day | Gross savings, \$/yr | Gallons to tank |   | Cost, \$ |   |
| Always in: L, K and HTST timer |   |   |   |   |   |   |   |   |   | 73.2641 | 23752.2 | 0 |   | 0 |   |
| H |   |   |   |   |   |   |   |   |   | 85.7814 | 51392.5 | 0 |   | 12500 |   |
| J |   |   |   |   |   |   |   |   |   | 23.2831 | 3551.36 | 0 |   | 3200 |   |
| F |   |   |   |   |   |   |   |   |   | 275.373 | 164620 | 0 |   | 41000 |   |
| B |   |   |   |   |   |   |   |   |   | 294.346 | 35787.4 | 383.488 |   | 6200 |   |
| C |   |   |   |   |   |   |   |   |   | 88.3184 | 12084.8 | 577.5 |   | 9800 |   |
| D without H |   |   |   |   |   |   |   |   |   | 523.981 | 68709.3 | 2575 |   | 27500 |   |
| D with H |   |   |   |   |   |   |   |   |   | 450.412 | 59868.3 | 2575 |   | 27500 |   |
| E without F |   |   |   |   |   |   |   |   |   | 413.111 | 49470.4 | 900 |   | 5400 |   |
| E with F |   |   |   |   |   |   |   |   |   | 137.739 | 16512.8 | 330 |   | 5400 |   |
| G |   |   |   |   |   |   |   |   |   | 102 | 12312.5 | 134.168 |   | 14000 |   |
| The ones worth looking at |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combination | H | J | F | B | C | D | E | G | Tank | Installed cost, \$ | Booked BOD, lb/day | MH-1 with Line 5 | Meets target? | Within capital? | Net savings, \$/yr |
| The plan | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 148900 | 1405.23 | 2105.26 | Yes | Yes | 328318 |
| Everything that passes payback | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 166100 | 1530.52 | 1979.98 | Yes | No | 344182 |
| Drop C, add J | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 142300 | 1340.2 | 2170.29 | Yes | Yes | 319785 |
| Drop C, add nothing | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 139100 | 1316.92 | 2193.58 | Yes | Yes | 316234 |
| G in place of C and E | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 147700 | 1281.18 | 2229.32 | Yes | Yes | 312033 |
| Cheapest that meets the target: no F, no H | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 85600 | 1304.7 | 2205.79 | Yes | Yes | 142019 |
| No skid 1-3 recovery (D) | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 138600 | 1080.11 | 2430.39 | No | Yes | 298594 |
| No feed tank at all | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 56700 | 457.702 | 3052.79 | No | Yes | 243316 |
| Try your own (change the 1s and 0s) | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 148900 | 1405.23 | 2105.26 | Yes | Yes | 328318 |
| Plan row less Savings sheet, \$/yr (0 = the two methods agree) |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| All 256 combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combination | H | J | F | B | C | D | E | G | Tank | Installed cost, \$ | Booked BOD, lb/day | MH-1 with Line 5 | Meets target? | Within capital? | Net savings, \$/yr |
| Combination 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 73.2641 | 3437.23 | No | Yes | 23752.2 |
| Combination 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 60500 | 175.264 | 3335.23 | No | Yes | 14644.6 |
| Combination 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 51900 | 486.376 | 3024.12 | No | Yes | 51802.6 |
| Combination 4 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 65900 | 588.376 | 2922.12 | No | Yes | 64115.1 |
| Combination 5 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 74000 | 597.245 | 2913.25 | No | Yes | 71041.5 |
| Combination 6 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 88000 | 699.245 | 2811.25 | No | Yes | 83354 |
| Combination 7 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 79400 | 1010.36 | 2500.14 | No | Yes | 106232 |
| Combination 8 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 93400 | 1112.36 | 2398.14 | Yes | Yes | 118544 |
| Combination 9 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 56300 | 161.583 | 3348.91 | No | Yes | 14417 |
| Combination 10 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 70300 | 263.582 | 3246.91 | No | Yes | 26729.4 |
| Combination 11 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 61700 | 574.694 | 2935.8 | No | Yes | 63887.4 |
| Combination 12 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 75700 | 676.694 | 2833.8 | No | Yes | 76199.9 |
| Combination 13 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 83800 | 685.563 | 2824.93 | No | Yes | 68846.3 |
| Combination 14 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 97800 | 787.563 | 2722.93 | No | Yes | 81158.8 |
| Combination 15 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 89200 | 1098.67 | 2411.82 | No | Yes | 118317 |
| Combination 16 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 103200 | 1200.67 | 2309.82 | Yes | Yes | 130629 |
| Combination 17 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 52700 | 367.611 | 3142.88 | No | Yes | 38119.6 |
| Combination 18 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 66700 | 469.611 | 3040.88 | No | Yes | 50432 |
| Combination 19 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 58100 | 780.722 | 2729.77 | No | Yes | 87590 |
| Combination 20 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 72100 | 882.722 | 2627.77 | No | Yes | 99902.5 |
| Combination 21 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 80200 | 891.591 | 2618.9 | No | Yes | 92548.9 |
| Combination 22 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 94200 | 993.591 | 2516.9 | No | Yes | 104861 |
| Combination 23 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 85600 | 1304.7 | 2205.79 | Yes | Yes | 142019 |
| Combination 24 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 99600 | 1406.7 | 2103.79 | Yes | Yes | 154332 |
| Combination 25 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 62500 | 455.929 | 3054.56 | No | Yes | 50204.4 |
| Combination 26 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 76500 | 557.929 | 2952.56 | No | Yes | 62516.8 |
| Combination 27 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 67900 | 869.04 | 2641.45 | No | Yes | 99674.8 |
| Combination 28 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 81900 | 971.04 | 2539.45 | No | Yes | 111987 |
| Combination 29 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 90000 | 979.91 | 2530.58 | No | Yes | 104634 |
| Combination 30 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 104000 | 1081.91 | 2428.58 | No | Yes | 116946 |
| Combination 31 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 95400 | 1393.02 | 2117.47 | Yes | Yes | 154104 |

… (225 more rows and more columns in the original file)

**Sheet: Rinse settings**

| Rinse settings for the PLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Second 0 = return flow switch makes. Settings come from the Rinse calc sheet. |   |   |   |   |   |   |   |   |   |
| Circuit | Covers | Return flow, gpm | Seconds to feed | Second the valve goes back to drain | Total pre-rinse, s | Old pre-rinse, s | Cut from old, s | Gallons to feed per CIP | CIPs per day |
| TB | Tanker bay (Tanker bay skid) | 70 | 55 | 55 | 230 | 300 | 70 | 64.1667 | 9 |
| RS | Raw silos (CIP skid 1) | 80 | 85 | 85 | 290 | 360 | 70 | 113.333 | 3 |
| PT | Process / past. tanks + transfer lines (CIP skid 2) | 90 | 90 | 90 | 290 | 420 | 130 | 135 | 11 |
| CV | Cultured vats (CIP skid 3) | 60 | 150 | 150 | 450 | 480 | 30 | 150 | 5 |
| HT | HTST 1 and 2 (HTST CIP skid) | 110 | 0 | 0 | 300 | 600 | 300 | 0 | 2 |
| HT: valve stays to drain the whole pre-rinse. The rinse is too thin to recover. The trial says 210 s is enough to clean, but 300 s is the floor because the rinse also cools the plates. |   |   |   |   |   |   |   |   |   |
| Total pre-rinse times can go in as a timer-only change on any weekend. Seconds to feed go live when the tank and feed valves are proved. |   |   |   |   |   |   |   |   |   |
| PT was sampled without air blow. Once air blow runs, the cut-off moves earlier. If the whole curve drops 25%, it comes to this many seconds: |   |   |   |   |   |   | 75 |   |   |
| Take three grabs per circuit after the change and before the PT feed valve goes live, then reset PT by the same rule. |   |   |   |   |   |   |   |   |   |

**Sheet: Feed tank**

| Feed tank: gallons, pickups and solids |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checks the plan against the Pryor Creek terms (quote PC-1062). |   |   |   |   |   |   |
| What goes in on an average day, trial results |   |   |   |   |   |   |
| Stream | BOD, lb/day | Gallons/day | Share of gallons | Weight, lb/day | Solids, lb/day | Solids, % |
| Returned product (B) | 346.29 | 383.488 | 0.0992 | 3298 | 415.548 | 0.126 |
| Tanker first rinse (C) | 103.904 | 577.5 | 0.1494 | 4816.35 | 124.885 | 0.0259 |
| Skid 1 first rinse (D) | 69.9265 | 340 | 0.0879 | 2835.6 | 84.0462 | 0.0296 |
| Skid 2 first rinse (D) | 259.655 | 1485 | 0.3841 | 12384.9 | 312.086 | 0.0252 |
| Skid 3 first rinse (D) | 200.315 | 750 | 0.194 | 6255 | 240.763 | 0.0385 |
| HTST interface (E) | 162.045 | 330 | 0.0854 | 2838 | 194.766 | 0.0686 |
| Filler purges and drips (G) | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 1142.14 | 3865.99 | 1 | 32427.8 | 1372.09 | 0.0423 |
| Pickups |   |   |   |   |   |   |
| Gallons a day | 3865.99 |   |   |   |   |   |
| Would two days fit in one stop? | No |   |   |   |   |   |
| Stops a week | 5 | 3 a week is Monday, Wednesday, Friday. Anything less breaks the 72-hour limit. |   |   |   |   |
| Share of a 5,500 gal stop used on a daily schedule | 0.7029 |   |   |   |   |   |
| Days the tank can hold | 1.552 |   |   |   |   |   |
| Longest age: Friday after pickup to Monday, same hour | 72 | Monday pickup must be no later in the day than Friday pickup. |   |   |   |   |
| Stops a year | 255 |   |   |   |   |   |
| Hauling, \$/yr | 35700 |   |   |   |   |   |
| Tank cost to share, \$ | 46500 |   |   |   |   |   |
| Does the blend hold 3.5% solids? |   |   |   |   |   |   |
| Case | Solids, lb/day | Weight, lb/day | Solids, % | 3.5% or better? |   |   |
| Average day, trial results | 1372.09 | 32427.8 | 0.0423 | Yes |   |   |
| Average day, every stream at 85% of trial solids, same rinse gallons | 1166.28 | 31933.2 | 0.0365 | Yes |   |   |
| No returned product that day, trial results | 956.545 | 29129.8 | 0.0328 | No |   |   |
| Returns at half the average, trial results | 1164.32 | 30778.8 | 0.0378 | Yes |   |   |
| Returns at half, tanker rinse sent to drain | 1039.43 | 25962.5 | 0.04 | Yes |   |   |
| Average day, streams at 85%, tanker rinse sent to drain | 1060.13 | 27116.8 | 0.0391 | Yes |   |   |
| Returned product needed each day to hold 3.5%, rinses at trial results, lb | 692.301 |   |   |   |   |   |
| Same, rinses at 85% of trial solids, lb | 2269.02 |   |   |   |   |   |

**Sheet: Schedule**

| Order, delivery and install dates |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Delivery = PO date + quoted lead time. Change the PO date to see what slips. |   |   |   |   |   |   |   |   |   |
|   | PO date | 2026-11-02 |   |   |   |   |   |   |   |
|   | Line 5 commissioning starts | 2027-04-05 |   |   |   |   |   |   |   |
|   | December window starts | 2026-12-24 |   |   |   |   |   |   |   |
|   | January window starts | 2027-01-16 |   |   |   |   |   |   |   |
|   | Latest City notice (90 days before Line 5) | 2027-01-05 |   |   |   |   |   |   |   |
|   | Pryor Creek quote expires | 2026-12-31 |   |   |   |   |   |   |   |
| ID | Item | Lead time, weeks | Delivered | Planned window | Work in that window | Window starts | Days to spare | Latest PO date | OK? |
| A | Feed recovery tank, header | 10 | 2027-01-11 | January 16-18 | Tank on pad before, header tie-in | 2027-01-16 | 5 | 2026-11-07 | Yes |
| B | Returns tipping station | 6 | 2026-12-14 | January 16-18 | Set in December, tie in to tank | 2027-01-16 | 33 | 2026-12-05 | Yes |
| C | Tanker skid feed valve | 5 | 2026-12-07 | December 24-27 | Valve, switch, feed port capped | 2026-12-24 | 17 | 2026-11-19 | Yes |
| D | Feed valves, skids 1-3 | 6 | 2026-12-14 | December 24-27 | Valves, switches, feed ports capped | 2026-12-24 | 10 | 2026-11-12 | Yes |
| E | HTST feed branches | 6 | 2026-12-14 | December 24-27 | Branches and valves, capped | 2026-12-24 | 10 | 2026-11-12 | Yes |
| F | HTST turbidity sensors | 6 | 2026-12-14 | December 24-27 | Sensors and divert program | 2026-12-24 | 10 | 2026-11-12 | Yes |
| H | Air blow stations, 6 lines | 4 | 2026-11-30 | December 24-27 | Air stations and valves | 2026-12-24 | 24 | 2026-11-26 | Yes |
|   | Not in the plan: |   |   |   |   |   |   |   |   |
| G | Filler collection | 8 | 2026-12-28 | January 16-18 | Would miss December | 2027-01-16 | 19 | 2026-11-21 | Yes |
| J | Baskets and dry pickup | 2 | 2026-11-16 | Any time | No outage needed | 2026-11-16 | 0 | 2026-11-02 | Yes |
| M | Final-rinse reuse | 10 | 2027-01-11 | January 16-18 |   | 2027-01-16 | 5 | 2026-11-07 | Yes |
| N | Pigging | 14 | 2027-02-08 | January 16-18 | Also needs three weeks down | 2027-01-16 | -23 | 2026-10-10 | Misses it |
| P | Equalization and DAF | 40 | 2027-08-09 | January 16-18 |   | 2027-01-16 | -205 | 2026-04-11 | Misses it |

**Sheet: Baseline**

| Baseline, load by source and closure |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Load, lb/day = gal/day x mg/L x 8.34 / 1,000,000. ENV-07 rule 2. |   |   |   |   |   |   |   |
| ID | Source | Flow, gal/day | BOD, lb/day | TSS, lb/day | Share of BOD | TSS per lb BOD | BOD expected after the plan, lb/day |
| S1 | Tanker bay | 6300 | 151.023 | 41.9983 | 0.0542 | 0.2781 | 62.7043 |
| S2 | Raw silo CIP | 4702 | 101.958 | 26.9975 | 0.0366 | 0.2648 | 42.5202 |
| S3 | HTST start-up / changeover / shutdown | 3402 | 492.177 | 118.021 | 0.1765 | 0.2398 | 79.0653 |
| S4 | HTST CIP | 9300 | 118.02 | 30.9967 | 0.0423 | 0.2626 | 118.02 |
| S5 | Process &amp; pasteurized tank CIP | 14600 | 472.021 | 123.741 | 0.1693 | 0.2622 | 165.532 |
| S6 | Filler room | 19400 | 402.1 | 104.013 | 0.1442 | 0.2587 | 368.1 |
| S7 | Cultured room | 13900 | 382.786 | 118.072 | 0.1373 | 0.3085 | 212.518 |
| S8 | Returns / out-of-code dump | 902 | 362.885 | 97.9083 | 0.1302 | 0.2698 | 68.5386 |
| S9 | Separator desludge | 1000 | 164.975 | 66.0156 | 0.0592 | 0.4002 | 125.711 |
| S10 | Case washer, COP, general floors | 26500 | 136.96 | 91.9638 | 0.0491 | 0.6715 | 136.96 |
| S11 | Utilities | 16200 | 2.9158 | 3.9427 | 0.001 | 1.3522 | 2.9158 |
|   | Sum of sources | 116206 | 2787.82 | 823.669 | 1 | 0.2955 | 1382.59 |
|   | MH-1 baseline, average of ten days | 116360 | 2860.49 | 845.005 |   | 0.2954 |   |
|   | Closure, sources / MH-1 | 0.9987 | 0.9746 | 0.9748 |   |   |   |
|   | Within 10%? | Yes | Yes | Yes |   |   |   |
| What has to come out |   |   |   |   |   |   |   |
|   | Baseline BOD at MH-1 |   | 2860.49 |   |   |   |   |
|   | Line 5 |   | 650 |   |   |   |   |
|   | With Line 5, nothing else done |   | 3510.49 |   |   |   |   |
|   | Operating target |   | 2400 |   |   |   |   |
|   | Reduction required |   | 1110.49 |   |   |   |   |
|   | Highest survey day |   | 2996.09 |   |   |   |   |
|   | Highest month reported in 2026 |   | 2875 |   |   |   |   |
|   | Line 5 as a share of today, BOD |   | 0.2272 |   |   |   |   |
|   | Line 5 as a share of today, flow |   | 0.0816 |   |   |   |   |

**Sheet: Rinse calc**

| Rinse trial calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages and highest values of the three runs, cut-off times and BOD recovered. From the Rinse data sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut-offs and loads by circuit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | TB | RS | PT | CV | HT |   |   |   |   |   |   |   |   |   |   |
| Return flow, gpm | 70 | 80 | 90 | 60 | 110 |   |   |   |   |   |   |   |   |   |   |
| Pre-rinse now, s | 300 | 360 | 420 | 480 | 600 |   |   |   |   |   |   |   |   |   |   |
| CIPs per day | 9 | 3 | 11 | 5 | 2 |   |   |   |   |   |   |   |   |   |   |
| Second the average falls to feed cut-off | 56.5385 | 83.125 | 88.4615 | 150.073 | 0 |   |   |   |   |   |   |   |   |   |   |
| Seconds to feed, rounded | 55 | 85 | 90 | 150 | 0 |   |   |   |   |   |   |   |   |   |   |
| First sample with all runs under 500 | 200 | 260 | 260 | 420 | 180 |   |   |   |   |   |   |   |   |   |   |
| Plus 30 s, rounded | 230 | 290 | 290 | 450 | 210 |   |   |   |   |   |   |   |   |   |   |
| Floor, s | 0 | 0 | 0 | 0 | 300 |   |   |   |   |   |   |   |   |   |   |
| New total pre-rinse, s | 230 | 290 | 290 | 450 | 300 |   |   |   |   |   |   |   |   |   |   |
| Gallons to feed per CIP | 64.1667 | 113.333 | 135 | 150 | 0 |   |   |   |   |   |   |   |   |   |   |
| Gallons to feed per day | 577.5 | 340 | 1485 | 750 | 0 |   |   |   |   |   |   |   |   |   |   |
| BOD to feed, lb per CIP | 11.5449 | 23.3088 | 31.4734 | 40.0629 | 0 |   |   |   |   |   |   |   |   |   |   |
| BOD to feed, lb/day | 103.904 | 69.9265 | 346.207 | 200.315 | 0 |   |   |   |   |   |   |   |   |   |   |
| Whole pre-rinse BOD, lb per CIP | 15.135 | 28.1216 | 36.6979 | 45.6737 | 5.3055 |   |   |   |   |   |   |   |   |   |   |
| Whole pre-rinse BOD, lb/day | 136.215 | 84.3647 | 403.677 | 228.368 | 10.6111 |   |   |   |   |   |   |   |   |   |   |
| Pre-rinse water saved, gal/day | 735 | 280 | 2145 | 150 | 1100 |   |   |   |   |   |   |   |   |   |   |
| New pre-rinse use, gal/day | 2415 | 1160 | 4785 | 2250 | 1100 |   |   |   |   |   |   |   |   |   |   |
| PT only: seconds to feed if air blow cuts the curve 25% |   |   | 75 |   |   |   |   |   |   |   |   |   |   |   |   |
| PT only: BOD to feed at that setting with air blow, lb/day |   |   | 243.387 |   |   |   |   |   |   |   |   |   |   |   |   |
| Curve by 20-second step. COD in mg/L; lb = BOD in the step, trapezoid between samples |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seconds | TB average | RS average | PT average | CV average | HT average | TB highest | RS highest | PT highest | CV highest | HT highest | TB lb to feed | RS lb to feed | PT lb to feed | CV lb to feed | HT lb to feed |
| 0 | 65166.7 | 86000 | 101167 | 124000 | 8833.33 | 66500 | 87500 | 106000 | 124500 | 8900 | 6.2136 | 9.6292 | 12.9529 | 11.1 | 0 |
| 20 | 37833.3 | 53666.7 | 65833.3 | 90666.7 | 6366.67 | 39000 | 55500 | 68000 | 94000 | 6500 | 3.6196 | 6.2279 | 8.4155 | 8.325 | 0 |
| 40 | 22166.7 | 36666.7 | 42666.7 | 70333.3 | 4733.33 | 23500 | 38000 | 44000 | 72000 | 4800 | 1.7118 | 4.1826 | 5.4035 | 6.429 | 0 |
| 60 | 13500 | 24000 | 27000 | 54000 | 3200 | 14200 | 25500 | 27500 | 55000 | 3300 | 0 | 2.7463 | 3.4567 | 4.895 | 0 |
| 80 | 7766.67 | 15833.3 | 17566.7 | 40666.7 | 2266.67 | 8600 | 16600 | 17800 | 41500 | 2300 | 0 | 0.5228 | 1.2449 | 3.6627 | 0 |
| 100 | 4500 | 10500 | 11500 | 30166.7 | 1673.33 | 4900 | 10700 | 11600 | 31500 | 1730 | 0 | 0 | 0 | 2.7405 | 0 |
| 120 | 2766.67 | 6833.33 | 7233.33 | 22833.3 | 1200 | 3000 | 7100 | 7300 | 23500 | 1220 | 0 | 0 | 0 | 2.0752 | 0 |
| 140 | 1606.67 | 4433.33 | 4700 | 17300 | 890 | 1660 | 4600 | 4900 | 17700 | 900 | 0 | 0 | 0 | 0.8355 | 0 |
| 160 | 1016.67 | 3033.33 | 3200 | 12733.3 | 646.667 | 1120 | 3200 | 3300 | 13200 | 670 | 0 | 0 | 0 | 0 | 0 |
| 180 | 620 | 1973.33 | 2003.33 | 9966.67 | 473.333 | 720 | 2100 | 2100 | 10300 | 490 | 0 | 0 | 0 | 0 | 0 |
| 200 | 383.333 | 1273.33 | 1333.33 | 7533.33 | 346.667 | 430 | 1350 | 1350 | 7600 | 360 | 0 | 0 | 0 | 0 | 0 |
| 220 | 246.667 | 893.333 | 893.333 | 5833.33 | 256.667 | 260 | 970 | 900 | 6000 | 260 | 0 | 0 | 0 | 0 | 0 |
| 240 | 176.667 | 593.333 | 603.333 | 4266.67 | 200 | 190 | 630 | 630 | 4400 | 230 | 0 | 0 | 0 | 0 | 0 |
| 260 | 133.333 | 406.667 | 400 | 3300 | 163.333 | 140 | 430 | 410 | 3400 | 170 | 0 | 0 | 0 | 0 | 0 |
| 280 | 106.667 | 300 | 276.667 | 2400 | 126.667 | 110 | 320 | 280 | 2400 | 140 | 0 | 0 | 0 | 0 | 0 |
| 300 | 73.3333 | 213.333 | 206.667 | 1896.67 | 110 | 80 | 220 | 210 | 1950 | 120 |   | 0 | 0 | 0 | 0 |
| 320 |   | 156.667 | 150 | 1440 | 100 |   | 170 | 170 | 1470 | 120 |   | 0 | 0 | 0 | 0 |
| 340 |   | 116.667 | 123.333 | 1123.33 | 86.6667 |   | 140 | 130 | 1150 | 100 |   | 0 | 0 | 0 | 0 |
| 360 |   | 103.333 | 100 | 876.667 | 76.6667 |   | 110 | 110 | 900 | 90 |   |   | 0 | 0 | 0 |
| 380 |   |   | 90 | 673.333 | 70 |   |   | 110 | 680 | 70 |   |   | 0 | 0 | 0 |
| 400 |   |   | 73.3333 | 543.333 | 60 |   |   | 80 | 550 | 70 |   |   | 0 | 0 | 0 |
| 420 |   |   | 70 | 393.333 | 60 |   |   | 70 | 410 | 70 |   |   |   | 0 | 0 |
| 440 |   |   |   | 330 | 60 |   |   |   | 370 | 70 |   |   |   | 0 | 0 |
| 460 |   |   |   | 266.667 | 60 |   |   |   | 290 | 70 |   |   |   | 0 | 0 |
| 480 |   |   |   | 213.333 | 56.6667 |   |   |   | 220 | 60 |   |   |   |   | 0 |
| 500 |   |   |   |   | 53.3333 |   |   |   |   | 60 |   |   |   |   | 0 |
| 520 |   |   |   |   | 53.3333 |   |   |   |   | 60 |   |   |   |   | 0 |
| 540 |   |   |   |   | 53.3333 |   |   |   |   | 60 |   |   |   |   | 0 |
| 560 |   |   |   |   | 50 |   |   |   |   | 60 |   |   |   |   | 0 |
| 580 |   |   |   |   | 50 |   |   |   |   | 60 |   |   |   |   | 0 |
| 600 |   |   |   |   | 46.6667 |   |   |   |   | 50 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: HTST trial**

| HTST divert trial |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Trial on HTST 1. HTST 2 runs the same timer and flow. |   |   |   |   |   |   |
| Date | Unit | Event | Divert controlled by | To drain, gal | BOD5, mg/L | BOD, lb |
| 2026-09-15 | HTST 1 | Start-up | Timer, 90 s | 150 | 70500 | 88.1955 |
| 2026-09-15 | HTST 1 | Changeover | Timer, 90 s | 150 | 59300 | 74.1843 |
| 2026-09-15 | HTST 1 | Shutdown | Timer, 90 s | 150 | 66100 | 82.6911 |
| 2026-09-16 | HTST 1 | Start-up | Timer, 90 s | 150 | 63000 | 78.813 |
| 2026-09-16 | HTST 1 | Changeover | Timer, 90 s | 150 | 70300 | 87.9453 |
| 2026-09-16 | HTST 1 | Shutdown | Timer, 90 s | 150 | 59300 | 74.1843 |
| 2026-09-28 | HTST 1 | Start-up | Turbidity sensor (loaner) | 53 | 60600 | 26.7864 |
| 2026-09-28 | HTST 1 | Changeover | Turbidity sensor (loaner) | 54 | 55900 | 25.1751 |
| 2026-09-28 | HTST 1 | Shutdown | Turbidity sensor (loaner) | 55 | 62500 | 28.6687 |
| 2026-09-29 | HTST 1 | Start-up | Turbidity sensor (loaner) | 57 | 63500 | 30.1866 |
| 2026-09-29 | HTST 1 | Changeover | Turbidity sensor (loaner) | 54 | 55800 | 25.1301 |
| 2026-09-29 | HTST 1 | Shutdown | Turbidity sensor (loaner) | 57 | 54900 | 26.0984 |
|   |   |   | Average per event, timer | 150 |   | 81.0023 |
|   |   |   | Average per event, sensor | 55 |   | 27.0076 |
|   |   |   | Per day, timer | 900 |   | 486.014 |
|   |   |   | Per day, sensor | 330 |   | 162.045 |
|   |   |   | Timer events as a share of S3 |   |   | 0.9875 |

… (2 more sheets in the original file: Survey data, Rinse data)

## Billings\_BOD\_source\_reduction\_plan.docx

[Open the file](output/Billings_BOD_source_reduction_plan.docx) · Word document, 134 KB

**Source Reduction Plan: BOD at MH-1 with Line 5**

Northern Plains Dairymen, Billings plant. Work request ENV-26-1187, October 2026. Prepared to ENV-07 Rev 4. For approval by October 30, 2026. Calculations: Billings_BOD_reduction_workbook.xlsx.

**The plan.** Nine items from the October list take BOD at MH-1 from 3,510 lb/day with Line 5 to **2,105 lb/day**. The operating target is 2,400. The cost is **\$148,900** of the \$150,000 available, and net savings are about **\$328,000 a year**, a payback of about six months. All of it can be running by February 1, two months before Line 5.

**Three dates carry the plan:**

- **Friday, November 6** is the last working day to order the feed tank. It takes 10 weeks and has to be here for the January 16-18 window, the last one before Line 5. Without the tank we would run at about 3,076 lb/day with Line 5, over the 3,000 permit limit.

- **December 31** is when the Pryor Creek hauling quote expires, before the tank is ready. It has to be signed first.

- **January 5** is the last day to give the City written notice of Line 5. The permit asks for 90 days on any new discharge that moves BOD by more than 10%, and Line 5 is 23%.

#### 1. Purpose and target

Billings is above its ENV-07 operating target now, and Line 5 (commissioning starts Monday, April 5, 2027) would put it over the permit limit. Permit BIU-0147 limits BOD5 at MH-1 to a monthly average of 3,000 lb/day. The target is 80% of that.

|                                                                   | **BOD, lb/day** |
|-------------------------------------------------------------------|-----------------|
| Baseline at MH-1, average of ten production days, September 14-25 | 2,860           |
| Line 5 design load, with its own recovery counted                 | 650             |
| With Line 5, nothing else done                                    | 3,510           |
| Operating target, 80% of 3,000                                    | 2,400           |
| **Reduction required**                                            | **1,110**       |

#### 2. Where the load comes from

Average of five flow-paced 24-hour composites at each source. The eleven sources add up to 2,788 lb/day, 97.5% of the MH-1 baseline. ENV-07 asks for within 10%.

| **ID** | **Source**                          | **Gal/day** | **BOD, lb/day** | **Share** | **What is in it**                 |
|--------|-------------------------------------|-------------|-----------------|-----------|-----------------------------------|
| S3     | HTST start-up, changeover, shutdown | 3,402       | 492             | 18%       | Six diverts a day, 81 lb each     |
| S5     | Process and pasteurized tank CIP    | 14,600      | 472             | 17%       | 404 lb is in the pre-rinse        |
| S6     | Filler room                         | 19,400      | 402             | 14%       | Purges 100 lb, drips and jams 140 |
| S7     | Cultured room                       | 13,900      | 383             | 14%       | 228 lb is in the vat pre-rinse    |
| S8     | Returns and out-of-code dump        | 902         | 363             | 13%       | 3,400 lb/day of returned product  |
| S9     | Separator desludge                  | 1,000       | 165             | 6%        | Sludge, every 20 minutes          |
| S1     | Tanker bay                          | 6,300       | 151             | 5%        | 136 lb is in the pre-rinse        |
| S10    | Case washer, COP, general floors    | 26,500      | 137             | 5%        |                                   |
| S4     | HTST CIP                            | 9,300       | 118             | 4%        |                                   |
| S2     | Raw silo CIP                        | 4,702       | 102             | 4%        | 84 lb is in the pre-rinse         |
| S11    | Utilities                           | 16,200      | 3               | 0%        |                                   |
|        | **Sum of sources**                  | **116,206** | **2,788**       | **100%**  |                                   |

#### 3. Measures considered

In the ENV-07 order: stop the loss, keep it as product, send it to feed, treat it. Booked loads are 85% of trial or quoted results, after any measure that acts on the same loss first.

|     | **Option**                       | **Decision** | **Installed cost** | **Booked BOD, lb/day** | **Payback** | **Reason**                                                                                                       |
|-----|----------------------------------|--------------|--------------------|------------------------|-------------|------------------------------------------------------------------------------------------------------------------|
| L   | Chocolate run order              | Do now       | None               | 34                     | \-          | Four days a week. Thursday keeps four changeovers for the school half-pints, so the average is 2.4 a day, not 2. |
| K   | Separator interval, 20 to 30 min | Do now       | None               | 39                     | \-          | Free. The trial held, and the OEM accepts 30 minutes.                                                            |
| J   | Drain baskets and dry pickup     | Wait, FY28   | \$3,200            | 23                     | 0.9 yr      | Worth doing, but puts the package over \$150,000. Quickest add if we fall short: two weeks, no outage.           |
| F   | HTST turbidity sensors           | Do now       | \$41,000           | 275                    | 0.2 yr      | Largest saving. Full-strength milk stays in product.                                                             |
| H   | Air blow on transfer lines       | Do now       | \$12,500           | 86                     | 0.2 yr      | Puts the line contents in the filler bowl as product.                                                            |
| A   | Feed recovery tank               | Do now       | \$46,500           | \-                     | \-          | Needed for B, C, D and E. Its cost is shared across them.                                                        |
| B   | Returns tipping station          | Do now       | \$6,200            | 294                    | 0.3 yr      | Also keeps the tank above the hauler's 3.5% solids.                                                              |
| C   | Tanker first-rinse recovery      | Do now       | \$9,800            | 88                     | 2.5 yr      | Passes with its share of tank and hauling. First to drop if prices come in high; the target still holds.         |
| D   | First-rinse recovery, skids 1-3  | Do now       | \$27,500           | 450                    | 1.6 yr      | Largest reduction. No mix of A to L meets the target without it.                                                 |
| E   | HTST interface to feed           | Do now       | \$5,400            | 138                    | 0.7 yr      | Takes the part the sensors still divert.                                                                         |
| G   | Filler purge and drip collection | Wait, FY28   | \$14,000           | 102                    | 1.1 yr      | Passes, but does not fit the capital. First in line for FY28.                                                    |
| M   | Final-rinse reuse                | No           | \$38,000           | 0                      | 3.4 yr      | Water only, no BOD. With the shorter rinses it pays back in 3.4 years. Follows acid, so it cannot go to feed.    |
| N   | Pigging, cultured lines          | No           | \$96,000           | 146                    | \-          | Arrives February 8, after the last window. Pigs need re-piping that is not priced and a three-week outage.       |
| P   | Equalization and DAF             | No           | \$1,350,000        | 1,216                  | Never       | Nine times the capital, arrives August 2027, and costs more a year to run than it saves.                         |

The HTST pre-rinse cut in section 4 was not on the list. It comes out of the rinse trials, costs nothing, and saves water only.

**Why this set.** We compared all 256 combinations of the eight options between B and J that cost money (plus the tank where needed). This one has the highest net savings of every combination that meets the target and fits the capital.

| **Set**                                          | **Installed cost** | **BOD with Line 5, lb/day** | **Net savings, \$/yr** | **Verdict**              |
|--------------------------------------------------|--------------------|-----------------------------|------------------------|--------------------------|
| **This plan**                                    | **\$148,900**      | **2,105**                   | **\$328,318**          | **Chosen**               |
| Same, without C                                  | \$139,100          | 2,194                       | \$316,234              | Meets it, saves less     |
| Cheapest that meets the target: A, B, D, E, K, L | \$85,600           | 2,206                       | \$142,019              | Meets it, saves far less |
| Everything that pays back (adds G and J)         | \$166,100          | 1,980                       | \$344,182              | Over the capital         |
| All of those except D                            | \$138,600          | 2,430                       | \$298,594              | Misses the target        |
| No feed tank: F, H, J, K, L                      | \$56,700           | 3,053                       | \$243,316              | Over the permit limit    |

#### 4. The new methods

Owners below are proposed from the October 6 walkdown. Roy to confirm, and to name a dock lead and a production scheduler. Settings marked \* are our proposal. The rest come from the trials, the walkdown or the hauler.

##### Rinse settings (for Andrew)

Second 0 is when the return flow switch makes, not when the step starts.

| **Circuit** | **Covers**                                                | **Seconds to feed** | **Second the valve goes back to drain** | **Total pre-rinse, seconds** | **Old pre-rinse, seconds** |
|-------------|-----------------------------------------------------------|---------------------|-----------------------------------------|------------------------------|----------------------------|
| TB          | Tanker bay                                                | 55                  | 55                                      | 230                          | 300                        |
| RS          | Raw silos, skid 1                                         | 85                  | 85                                      | 290                          | 360                        |
| PT          | Process and pasteurized tanks with transfer lines, skid 2 | 90                  | 90                                      | 290                          | 420                        |
| CV          | Cultured vats, skid 3                                     | 150                 | 150                                     | 450                          | 480                        |
| HT          | HTST 1 and 2                                              | 0 (never)           | Stays to drain                          | 300                          | 600                        |

- **When.** The new totals are timer-only and can go in the weekend of November 7-8. Until the tank is running, keep seconds to feed at 0 on every circuit.

- **PT will need a second look.** Its samples were taken without air blow. If air blow takes 25% off the whole curve, the 15,000 mg/L point moves from 90 to about 75 seconds. Evelyn takes three grabs with air blow running before the feed valve goes live, and the PT feed time is reset by the same rule. The change would cost about 14 lb/day.

- **HT stays at 300 seconds.** The trial shows it clean at 210, but the rinse also cools the plates.

- **Interlock on every feed valve.** Rests and fails to drain. Opens only in pre-rinse (for E, only during the divert) and only with room in the tank. The position switch must prove it shut before any caustic, acid or sanitizer step can start.

##### Each measure

[TABLE]

**One QA ruling is needed on E.** The walkdown rule says feed recovery only during pre-rinse. The HTST interface comes off during production, before any chemical, so we have treated it as allowed. Carolyn should confirm by October 30, before the valve is ordered. Without E the plan still meets the target, at 2,243 lb/day.

#### 5. Expected result

(picture)

Light bars stop the loss or keep it as product. Dark bars send it to feed. All at 85% of trial.

The package is booked at 1,405 lb/day against 1,110 required, which leaves 295 lb/day of room.

- If every measure lands at 81% of trial, the low end seen at our plants, the load is 2,171 lb/day. We would still reach the target at 67% of trial.

- Skids 1-3 recovery (D) is the one we cannot lose. If it delivered nothing we would be at 2,556.

- A day with the feed tank down adds about 970 lb. About six such days in a month use up the room.

- TSS and flow stay inside 80% of their limits: about 660 lb/day against 1,200, and 118,200 gal/day against 132,000. Line 5 has no TSS figure in its design basis, so we assumed 0.30 lb per lb of BOD.

#### 6. Cost and payback

Savings are at 85% of trial. The tank and hauling are shared by gallons sent to the tank. Hauling is at full cost.

|     | **Measure**           | **Installed cost with tank share** | **Surcharge, \$/yr** | **Water and sewer, \$/yr** | **Product kept, \$/yr** | **Hauling, \$/yr** | **Net savings, \$/yr** | **Payback** |
|-----|-----------------------|------------------------------------|----------------------|----------------------------|-------------------------|--------------------|------------------------|-------------|
| L   | Chocolate last        | \-                                 | \$4,063              | \$36                       | \$13,005                | \-                 | \$17,104               | No cost     |
| K   | 30-minute desludge    | \-                                 | \$5,147              | \$0                        | \-                      | \-                 | \$5,147                | No cost     |
|     | HTST rinse timer      | \-                                 | -\$418               | \$1,919                    | \-                      | \-                 | \$1,502                | No cost     |
| F   | HTST sensors          | \$41,000                           | \$32,389             | \$568                      | \$131,663               | \-                 | \$164,620              | 0.2 yr      |
| H   | Air blow              | \$12,500                           | \$10,266             | \$113                      | \$41,014                | \-                 | \$51,393               | 0.2 yr      |
| B   | Returns to tank       | \$10,813                           | \$35,405             | \$382                      | \-                      | -\$3,541           | \$32,246               | 0.3 yr      |
| C   | Tanker first rinse    | \$16,746                           | \$10,227             | \$1,858                    | \-                      | -\$5,333           | \$6,752                | 2.5 yr      |
| D   | Skids 1-3 first rinse | \$58,472                           | \$52,808             | \$7,060                    | \-                      | -\$23,779          | \$36,090               | 1.6 yr      |
| E   | HTST interface        | \$9,369                            | \$16,184             | \$329                      | \-                      | -\$3,047           | \$13,465               | 0.7 yr      |
|     | **Package**           | **\$148,900**                      | **\$166,071**        | **\$12,266**               | **\$185,682**           | **-\$35,700**      | **\$328,318**          | **0.45 yr** |

- **Capital.** \$148,900 leaves \$1,100. Prices include 10% contingency. If quotes come in over, drop C: that frees \$9,800 and the load is 2,194 lb/day.

- **Operating cost.** Hauling is 255 stops at \$140, \$35,700 a year. It needs a budget line.

- **Product kept** is 57% of net savings and rests on the \$0.195/lb standard cost. With no value on product at all, the package still pays back in 1.0 years.

- **Surcharge** is net of the free allowance. The City charges only above 300 mg/L, so every gallon we keep out of the sewer takes a little of that allowance with it.

#### 7. Schedule

| **Date**        | **Step**                                                                                                                        | **Who**                    |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| Fri Oct 30      | Plan approved                                                                                                                   | Roy, Heather               |
| Mon Nov 2       | POs out, **tank first**. Last working day for the tank is Fri Nov 6; for the sensors and valves, Thu Nov 12.                    | Diane                      |
| Mon Nov 2       | Chocolate last and 30-minute desludge start                                                                                     | Scheduler, Andrew, Carolyn |
| Nov 7-8         | New pre-rinse totals go in. Three grabs per circuit the following week.                                                         | Andrew, Evelyn, Jessica    |
| By Mon Nov 30   | Pryor Creek agreement signed (quote expires Dec 31)                                                                             | Heather                    |
| By Fri Dec 11   | City notice for Line 5 sent. **Permit deadline Tue Jan 5.**                                                                     | Heather                    |
| Nov 30 - Dec 14 | Air blow, feed valves, HTST branches, sensors and tipper arrive                                                                 | Harold                     |
| Dec 24-27       | Plant down: sensors, air blow, feed valves on tanker bay and skids 1-3, HTST branches. Feed ports capped, valves held to drain. | Harold, Andrew             |
| Jan 4-8         | PT grabs with air blow running, PT feed time reset                                                                              | Evelyn, Andrew             |
| Mon Jan 11      | Tank arrives. Set on the pad that week.                                                                                         | Harold                     |
| Jan 16-18       | **Last plant-down window:** header tie-in, tipper connection, interlocks proved on water, anything left from December           | Harold, Andrew, Deepa      |
| By Mon Feb 1    | First feed pickup. Pryor Creek needs up to two weeks after the tank is ready.                                                   | Heather, Deepa             |
| Feb 1-26        | Proving month, 20 production days                                                                                               | Evelyn, Jessica            |
| Mon Mar 1       | Go or no-go for Line 5 on BOD (section 8)                                                                                       | Roy, Heather               |
| Mon Apr 5       | Line 5 commissioning starts                                                                                                     | Roy                        |

The tank has five days between delivery and its window. Ask TriState to confirm the January 11 date in writing with the order, and check progress with them on December 14.

#### 8. Checking it works

| **What**                                         | **How often**                               | **Who**              | **Act when**                                                                                                                |
|--------------------------------------------------|---------------------------------------------|----------------------|-----------------------------------------------------------------------------------------------------------------------------|
| BOD and flow at MH-1                             | Every production day, month-to-date average | Evelyn, Jessica      | Before Line 5: average over **1,750** lb/day (expected 1,455). After: over **2,400** (expected 2,105).                      |
| Source composites S1 to S3 and S5 to S9          | Five days in February, five in May          | Evelyn, Jessica      | A source is over its expected load below                                                                                    |
| Rinse grabs, three per circuit                   | After each change, then quarterly           | Evelyn               | Over 500 mg/L COD at 30 seconds before the end, or 15,000 reached more than 10 seconds from the setting\*                   |
| Tank solids, pH, gallons, log                    | Every weekday before pickup                 | Deepa, Jessica       | Solids under 3.5%: tanker rinse to drain, then tip more returns. pH outside 3.8 to 7.5: hold the load and call Pryor Creek. |
| HTST gallons per divert                          | Weekly from the PLC                         | Andrew               | Any event over 65 gal\*                                                                                                     |
| Cell count and plate count                       | Daily for two weeks from Nov 2              | Carolyn              | QA is not satisfied: back to 20 minutes                                                                                     |
| Changeovers; returns tipped against the dock log | Weekly                                      | Scheduler, dock lead | Over 12 a week; under 97% tipped                                                                                            |
| Surcharge bill and hauling invoices              | Monthly                                     | Diane, Heather       | Savings run under plan two months in a row                                                                                  |

**Expected source loads after the plan, lb/day** (today in brackets):

| **S1**   | **S2**   | **S3**   | **S5**    | **S6**    | **S7**    | **S8**   | **S9**    |
|----------|----------|----------|-----------|-----------|-----------|----------|-----------|
| 63 (151) | 43 (102) | 79 (492) | 166 (472) | 368 (402) | 213 (383) | 69 (363) | 126 (165) |

**If it falls short**

- **On March 1.** If the February average is over 1,750 lb/day, use the source composites to find the measure that is short and fix that first. Add drain baskets (J) at once: two weeks, no outage. Line 5 should not start until MH-1 has averaged 1,750 or less for ten production days. That call is Roy's and Heather's.

- **After April 5.** If the month-to-date average passes 2,400, do the same, and bring forward filler collection (G).

- **If the tank is down.** All feed valves go to drain and returns are held in the cooler. Call Pryor Creek the same day. Tell Heather if it will last more than two days.

- **If the tank slips past January 18.** There is no other window before Line 5. Roy and Heather decide between a special outage and a later Line 5 start.

#### Approval

Approval covers the measures in section 3, \$148,900 of FY27 capital, and the Pryor Creek hauling agreement. After both signatures it goes to the plant controller.

| **Role**              | **Name**                 | **Signature** | **Date** |
|-----------------------|--------------------------|---------------|----------|
| Prepared by           | Environmental Specialist |               |          |
| Plant Manager         | Roy Duncan               |               |          |
| Environmental Manager | Heather Guerrero         |               |          |
