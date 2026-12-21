# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kelso\_Check\_Calculations.xlsx

[Open the file](output/Kelso_Check_Calculations.xlsx) · Excel workbook, 76 KB

**Sheet: Summary**

| Former Kelso Cleaners, Malden: check calculations |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Check of the Pine Banks Phase IV Remedy Implementation Plan, January 23, 2026 (RTN 3-41877; Claim MS-PLL-24-01763). Supports the comments in Attachment A of our review letter. |   |   |   |   |   |   |   |   |
| No. | Question | Plan value | Our check | Unit | Finding | What it means | Sheet | Comment no. |
| 1 | Groundwater velocity, upper sand | 0.224 | 0.803 | ft/day | Change needed | Plan averages two layers; the tracer agrees with us | 1 | 7 |
| 2 | Reach of 600 gallons per point | 7.5 | 3.5729 | ft | Change needed | About half the barrier line would be reached | 2 | 9 |
| 3 | Time water spends in the barrier | 66.9643 | 18.68 | days | Change needed | About 140 days needed at the pilot rate | 3 | 8 |
| 4 | PCE half-life | 12 | 29.8626 | days | Change needed | Pilot result is 2.5 times slower than the literature value | 3 | 8 |
| 5 | PCE leaving the barrier (goal 50) | 27.1699 | 842.635 | ug/L | Change needed | 27 is what the plan inputs give. Misses even with K, zone length and half-life all set in the plan's favor (54). | 3 | 8 |
| 6 | Solvent molecules left after the 90-day pilot | not reported | 0.9793 |   | Change needed | PCE became cDCE; nothing reached ethene | 4 | 10 |
| 7 | pH at PZ-3 after 90 days | not reported | 5.2 |   | Change needed | Too acid for the microbes that finish the job | 4 | 11 |
| 8 | Barrier oil, supplied / needed | 1.5868 | 0.1843 | ratio | Change needed | About one year's supply, not five | 5 | 12 |
| 9 | Dissolved PCE below the injection zone, source area | not reported | 0.898 |   | Change needed | Most of the solvent is in the layer left untreated | 6 | 13 |
| 10 | Highest PCE below 18 ft (GW-3 goal 30,000) | 46,000 | 46000 | ug/L | Change needed | Over the plan's own goal, with no treatment proposed | 6 | 13 |
| 11 | That result as a share of PCE solubility | not reported | 0.23 |   | Change needed | With the dye test, points to DNAPL above the clay | 6 | 14 |
| 12 | Borings over soil goals but outside the dig | not reported | 1 | boring | Change needed | SB-9, 7 ft west on the floor drain line | 7 | 1 |
| 13 | Spring water above the bottom of the dig | not reported | 0.4 | ft | Change needed | Plan digs to the water table but does not say how water will be handled | 7 | 3 |
| 14 | Water travel time, barrier to houses | not reported | 80.9467 | days | Change needed | First sampling round is at six months | 8 | 15, 18 |
| 15 | Horizontal gradient | 0.008 | 0.008 | ft/ft | Sound | Same in all four rounds | 1 |   |
| 16 | Excavation volume | about 150 | 148.148 | yd3 | Sound |   | 7 |   |
| 17 | Soil below 8 ft inside the dig: highest PCE (goal 10) | 10 | 6.8 | mg/kg | Sound | Eight feet is deep enough at all five borings | 7 |   |
| 18 | Appendix A arithmetic and conversion factors | 1.6 | 1.5868 | ratio | Sound | Method is right; K and sulfate inputs are not | 5 | 12 |
| 19 | Plan Tables 1 and 2 against electronic data | 17 rows | 17 | rows match | Sound |   | 9 |   |
| How to read this workbook |   |   |   |   |   |   |   |   |
| Sheets 1 to 9 hold one question each. Every step has its value, the arithmetic in words, and its source. All calculated values are live formulas. |   |   |   |   |   |   |   |   |
| Blue numbers are typed in from a document or are reference values. Black numbers are calculated. Shaded rows are the results that matter. |   |   |   |   |   |   |   |   |
| Plan inputs lists every design number and where it is in the plan. The gray D tabs are Pine Banks' own data tables, unchanged except for tab names and with the original cell addresses, plus the pilot memo tables (D Pilot). |   |   |   |   |   |   |   |   |
| These calculations test the design as submitted. They are not a replacement design. Costs were not reviewed. |   |   |   |   |   |   |   |   |
| General reference values (solubility, Dhc and pH yardsticks, diffusion) are in part C of Plan inputs. They are not site data and no source documents for them were in the file. |   |   |   |   |   |   |   |   |

**Sheet: 1 Velocity**

| 1. How fast does groundwater move through the treatment zone? |   |   |   |   |   |
|---|---|---|---|---|---|
| The plan averages nine slug tests from two different layers. The injections go only into the upper sand, so the upper sand value is the one that counts. |   |   |   |   |   |
| A. Hydraulic conductivity by layer |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it | Source or note |
| 1 | Geometric mean, all nine wells | 5.6007 | ft/day | Nine average K values, both layers mixed. Reproduces the plan number. | Tab D Slug tests |
| 2 | Geometric mean, upper sand | 20.0749 | ft/day | MW-1S, 2S, 4S, 5S, 7S (15, 19, 22, 26, 20) | Tab D Slug tests |
| 3 | Geometric mean, lower silty sand | 1.1356 | ft/day | MW-2D, 4D, 5D, 7D (0.9, 1.2, 1.1, 1.4) | Tab D Slug tests |
| 4 | Upper sand / lower silty sand | 17.6774 | times | Step 2 / step 3. The plan itself says "about 20 times" (Sec. 2.3). |   |
| 5 | Lowest upper sand result | 15 | ft/day | Used later as the case most favorable to the plan | MW-1S |
| B. Gradient check |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it | Source or note |
| 6 | November 18, 2025, MW-1S to MW-7S | 0.008 | ft/ft | Drop in water level / distance along flow (200 ft) | Tab D Gauging |
| 7 | May 14, 2025, MW-1S to MW-7S | 0.0079 | ft/ft | Same | Tab D Gauging |
| 8 | November 13, 2024, MW-1S to MW-7S | 0.008 | ft/ft | Same | Tab D Gauging |
| 9 | April 16, 2024, MW-1S to MW-5S | 0.0079 | ft/ft | MW-7S not yet installed. The plan gradient of 0.008 is sound. | Tab D Gauging |
| C. Groundwater velocity = K x gradient / porosity |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it | Source or note |
| 10 | Plan | 0.224 | ft/day | 5.6 x 0.008 / 0.20 | Plan Sec. 2.2 |
| 11 | Upper sand | 0.803 | ft/day | Same formula, upper sand K |   |
| 12 | Upper sand, per year | 293.295 | ft/year | Plan says about 82 ft/year |   |
| 13 | Upper sand / plan | 3.5848 | times | How far the plan understates velocity |   |
| 14 | Lower silty sand | 0.0454 | ft/day | Same formula, lower silty sand K |   |
| 15 | Lower silty sand, per year | 16.5915 | ft/year |   |   |
| D. Independent check: Pine Banks' own bromide tracer |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it | Source or note |
| 16 | Day bromide peaked at PZ-3 (10 ft downgradient) | 14 | days | Day of highest reading | Pilot memo Table P-1 |
| 17 | Day bromide peaked at PZ-4 (24 ft downgradient) | 30 | days | Day of highest reading | Pilot memo Table P-1 |
| 18 | Velocity, injection point to PZ-3 | 0.7143 | ft/day | Distance / peak day |   |
| 19 | Velocity, injection point to PZ-4 | 0.8 | ft/day | Distance / peak day. Longest path, so the better number. |   |
| 20 | Velocity, PZ-3 to PZ-4 | 0.875 | ft/day | Leaves out the push from the injection itself |   |
| 21 | Slowest velocity the PZ-4 readings allow | 0.5333 | ft/day | The true peak lies between the day 21 and day 45 readings |   |
| 22 | Day the peak would reach PZ-4 at the plan velocity | 107.143 | days | The tracer had come and gone (0.6 mg/L by day 90) |   |
| Result: the upper sand moves at about 0.8 ft/day, not 0.22. Slug tests and tracer agree with each other and disagree with the plan. |   |   |   |   |   |

**Sheet: 2 Injection reach**

| 2. How far from each point does 600 gallons reach? |   |   |   |   |   |
|---|---|---|---|---|---|
| The points are 15 feet apart, so each one has to reach 7.5 feet sideways for neighbors just to touch. |   |   |   |   |   |
| A. Reach by volume: a cylinder of pore space filled by 600 gallons |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it | Source or note |
| 1 | Injection interval | 10 | ft | 18 - 8 | Plan Sec. 4.2 |
| 2 | Volume injected | 80.2085 | ft3 | 600 gal / 7.4805 |   |
| 3 | Radius filled by 600 gallons | 3.5729 | ft | Square root of \[volume / (pi x 10 ft x 0.20)\] |   |
| 4 | Gallons needed to fill a 7.5 ft radius | 2643.83 | gal/point | pi x 7.5 squared x 10 ft x 0.20 x 7.4805 |   |
| 5 | 600 gallons as a share of that | 0.2269 |   | Step 1 plan volume / step 4 |   |
| 6 | Untreated gap between neighboring points | 7.8542 | ft | 15 ft spacing - 2 x radius |   |
| 7 | Share of the barrier line reached | 0.4764 |   | 2 x radius / 15 ft |   |
| B. What the pilot measured sideways (cross-gradient), where flow does not help |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it | Source or note |
| 8 | Bromide at PZ-1, 4 ft, day 2, share of injected | 0.64 |   | 96 / 150 mg/L. Reached, about two-thirds strength. | Pilot memo Table P-1 |
| 9 | Bromide at PZ-2, 8 ft, highest, share of injected | 0.004 |   | 0.6 / 150 mg/L. Not reached. | Pilot memo Table P-1 |
| 10 | TOC at PZ-2, 8 ft, highest | 3.1 | mg/L | Started at 2.0. No real change in 90 days. | Pilot memo Table P-2 |
| 11 | TOC at PZ-3, 10 ft downgradient, day 2 | 2 | mg/L | Nothing on day 2, when the fluid had already reached PZ-1. It arrived between days 2 and 7. | Pilot memo Table P-2 |
| 12 | Distance groundwater carries the front by day 7 | 9.1939 | ft | Step 3 radius + 7 days x 0.80 ft/day. About the distance to PZ-3. |   |
| C. Does the answer depend on porosity? |   |   |   |   |   |
|   | Effective porosity | Radius (ft) | Share of line reached | Gallons for 7.5 ft |   |
|   | 0.1 | 5.0528 | 0.6737 | 1321.91 |   |
|   | 0.15 | 4.1256 | 0.5501 | 1982.87 |   |
|   | 0.2 | 3.5729 | 0.4764 | 2643.83 |   |
|   | 0.25 | 3.1957 | 0.4261 | 3304.78 |   |
|   | 0.3 | 2.9173 | 0.389 | 3965.74 |   |
| Result: the pilot shows sideways reach of at least 4 ft and less than 8 ft; the volume gives 3.6 ft. PZ-3 was reached because groundwater carried the carbon downgradient, so it does not support a 7.5 ft radius across the flow. |   |   |   |   |   |
| In the plan's favor: drift does carry carbon downgradient, so the zone along the flow is longer than the radius. Sheet 3 gives credit for that. |   |   |   |   |   |

**Sheet: 3 Barrier time**

| 3. Does water stay in the biobarrier long enough? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| PCE has to fall from 1,300 to 50 ug/L while water crosses the treated zone. |   |   |   |   |   |   |   |   |   |
| A. Time needed and time available |   |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   |   | Source or note |
| 1 | Half-lives needed, 1,300 to 50 ug/L | 4.7004 | half-lives | ln(1300/50) / ln 2. Plan arithmetic is right. |   |   |   |   | Plan Sec. 4.3 |
| 2 | Width of treated zone along flow | 15 | ft | Kept at the plan value here, to test velocity alone |   |   |   |   | Plan Sec. 4.3 |
| 3 | Time in zone, plan velocity | 66.9643 | days | 15 / 0.224 |   |   |   |   | Plan Sec. 4.3 |
| 4 | Time in zone, upper sand velocity | 18.68 | days | 15 / 0.80 |   |   |   |   |   |
| 5 | Time needed at 12-day half-life | 56.4053 | days | 4.7 x 12 |   |   |   |   | Plan Sec. 4.3 |
| 6 | Half-life measured in the pilot (PZ-3) | 29.8626 | days | PCE 2,100 to 260 ug/L in 90 days |   |   |   |   | Pilot memo Table P-3 |
| 7 | Time needed at pilot half-life | 140.367 | days | 4.7 x 30 |   |   |   |   |   |
| 8 | Zone width that time would take | 112.715 | ft | Time needed x velocity. A measure of the shortfall, not a design. |   |   |   |   |   |
| B. PCE leaving the barrier under different assumptions (goal 50 ug/L) |   |   |   |   |   |   |   |   |   |
|   | Case | K (ft/day) | Zone width (ft) | Half-life (days) | Velocity (ft/day) | Time in zone (days) | PCE leaving (ug/L) | Result |   |
|   | 1. As the plan has it | 5.6 | 15 | 12 | 0.224 | 66.9643 | 27.1699 | Meets goal |   |
|   | 2. Correct velocity only | 20.0749 | 15 | 12 | 0.803 | 18.68 | 441.916 | Misses goal |   |
|   | 3. Correct velocity and pilot half-life (our check) | 20.0749 | 15 | 29.8626 | 0.803 | 18.68 | 842.635 | Misses goal |   |
|   | 4. As 3, lowest upper sand K | 15 | 15 | 29.8626 | 0.6 | 25 | 727.663 | Misses goal |   |
|   | 5. As 3, longest zone the pilot could support | 20.0749 | 27.5729 | 29.8626 | 0.803 | 34.3375 | 585.874 | Misses goal |   |
|   | 6. Set in the plan's favor: lowest K, longest zone, 10-day half-life | 15 | 27.5729 | 10 | 0.6 | 45.9548 | 53.7731 | Misses goal |   |
| Zone width in cases 5 and 6 is the 3.6 ft radius plus 24 ft of downgradient drift. TOC passed 20 mg/L at PZ-3 (10 ft) but reached only 12 mg/L at PZ-4 (24 ft), so 24 ft is generous. |   |   |   |   |   |   |   |   |   |
| Sorption slows PCE relative to water, but only dissolved PCE degrades, so for a first-order rate the two effects cancel and water velocity is the right one to use. |   |   |   |   |   |   |   |   |   |
| All cases assume every drop crossing the line passes through treated ground. Sheet 2 shows that about half would not, so these results favor the plan. |   |   |   |   |   |   |   |   |   |
| This sheet tests PCE only, as the plan does. Sheet 4 covers TCE, cDCE and VC, for which the plan has no calculation. |   |   |   |   |   |   |   |   |   |
| Result: water is in the barrier about 19 days; about 140 are needed. PCE would leave at several hundred ug/L. |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Pilot chemistry**

| 4. Did the pilot actually destroy the solvents? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counting molecules (umol/L) shows whether PCE was destroyed or only turned into something else. One molecule of PCE makes one of TCE, cDCE, VC and then ethene. |   |   |   |   |   |   |   |   |
| A. Molar balance at PZ-3 (ug/L divided by molecular weight) |   |   |   |   |   |   |   |   |
|   | Day | PCE (umol/L) | TCE (umol/L) | cDCE (umol/L) | VC (umol/L) | Total (umol/L) | Share of day 0 | ln(PCE), for the fit in part B |
|   | 0 | 12.6636 | 3.6532 | 11.863 | 0.144 | 28.3238 | 1 | 7.6497 |
|   | 30 | 6.9348 | 4.4904 | 15.8861 | 0.224 | 27.5354 | 0.9722 | 7.0475 |
|   | 60 | 3.1357 | 3.2727 | 20.9408 | 0.352 | 27.7012 | 0.978 | 6.2538 |
|   | 90 | 1.5679 | 2.3594 | 23.3134 | 0.496 | 27.7366 | 0.9793 | 5.5607 |
| Step | Quantity | Value | Unit | How we got it |   |   |   | Source or note |
| 1 | Total solvent molecules left at day 90 | 0.9793 |   | Day 90 total / day 0 total. Almost nothing was destroyed. |   |   |   |   |
| 2 | PCE and TCE lost | 12.3896 | umol/L | Day 0 - day 90 |   |   |   |   |
| 3 | cDCE and VC gained | 11.8024 | umol/L | Day 90 - day 0. Nearly equal to step 2, so PCE was converted, not diluted or flushed. |   |   |   |   |
| 4 | cDCE, day 90 / day 0 | 1.9652 | times | 1,150 to 2,260 ug/L |   |   |   | Pilot memo Table P-3 |
| 5 | VC, day 90 / day 0 | 3.4444 | times | 9 to 31 ug/L. Ethene below 1 ug/L in every round. |   |   |   | Pilot memo Table P-3 |
| B. PCE half-life |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   | Source or note |
| 6 | Day 0 to day 90 | 29.8626 | days | Sheet 3, step 6 |   |   |   |   |
| 7 | Best fit, all four rounds | 29.4508 | days | Straight-line fit of ln(PCE) against time (column J above) |   |   |   |   |
| 8 | Day 30 to day 90 only | 27.9714 | days | Leaves out day 0, whose values match MW-4S exactly (sheet 9) |   |   |   |   |
| C. Conditions for the microbes that finish the job (Dehalococcoides, Dhc) |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   | Source or note |
| 9 | Upper sand pH, November 2025, highest of plume wells | 5.9 |   | MW-2S, 4S, 5S, 7S |   |   |   | Tab D Geochemistry |
| 10 | pH at PZ-3, day 90 | 5.2 |   | Down from 5.9. Activity slows sharply below about 6.0. |   |   |   | Pilot memo Table P-3 |
| 11 | Alkalinity, plume wells, upper sand, highest | 31 | mg/L | Little natural buffering |   |   |   | Tab D Geochemistry |
| 12 | Dhc at PZ-3, day 90 | 40 | cells/mL | Up from 12 |   |   |   | Pilot memo Table P-3 |
| 13 | Guideline / measured | 250 | times short | 10,000 / 40 |   |   |   | Reference value, tab Plan inputs |
| D. Reductions still needed at MW-7S (November 2025 result / goal) |   |   |   |   |   |   |   |   |
|   | Compound | MW-7S (ug/L) | Goal (ug/L) | Times over goal | Half-lives needed |   |   |   |
|   | PCE | 640 | 50 | 12.8 | 3.6781 |   |   |   |
|   | TCE | 260 | 5 | 52 | 5.7004 |   |   |   |
|   | cDCE | 1050 | 20 | 52.5 | 5.7142 |   |   |   |
|   | VC | 18 | 2 | 9 | 3.1699 |   |   |   |
| The plan shows a time calculation for PCE only. The pilot gives no half-life for cDCE or VC because neither one fell. |   |   |   |   |   |   |   |   |
| E. Upper bound on VC |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   | Source or note |
| 14 | VC if every molecule at MW-5S stopped at VC | 1614.5 | ug/L | Sum of umol/L x 62.5. A ceiling, not a forecast. The goal is 2 ug/L. |   |   |   | Tab D GW VOCs, MW-5S |
| Result: the pilot turned PCE into cDCE and stopped there. Acidity rose and the needed microbes stayed scarce. The plan adds neither buffer nor microbes. |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: 5 Oil dose**

| 5. Is there enough oil for five years? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Appendix A rerun with the same method. Column C repeats the plan. The next columns change one input at a time, and column F changes both. |   |   |   |   |   |   |   |
| A. Appendix A, barrier |   |   |   |   |   |   |   |
|   | Step | As the plan has it | Add sulfate only | Correct K only | Both (our check) | Unit | How we got it |
|   | K (ft/day) | 5.6 | 5.6 | 20.0749 | 20.0749 | ft/day | Sheet 1 |
|   | Flux through barrier | 40.32 | 40.32 | 144.54 | 144.54 | ft3/day | K x 0.008 x 90 ft x 10 ft |
|   | Water treated in five years | 2.0851 | 2.0851 | 7.4747 | 7.4747 | million L | Flux x 28.3168 x 365.25 x 5 |
|   | H2 demand: dissolved oxygen | 0.1511 | 0.1511 | 0.1511 | 0.1511 | mg/L | 1.2 / 7.94 |
|   | H2 demand: nitrate | 0.4878 | 0.4878 | 0.4878 | 0.4878 | mg/L | 6.0 / 12.30 |
|   | H2 demand: sulfate | 0 | 4.618 | 0 | 4.618 | mg/L | MW-5S, November 2025: 55 / 11.91. The plan shows "no data (Aug 2025)" and enters nothing. |
|   | H2 demand: PCE | 0.0632 | 0.0632 | 0.0632 | 0.0632 | mg/L | 1.3 / 20.57 |
|   | H2 demand: TCE | 0.0189 | 0.0189 | 0.0189 | 0.0189 | mg/L | 0.41 / 21.73 |
|   | H2 demand: cDCE | 0.059 | 0.059 | 0.059 | 0.059 | mg/L | 1.42 / 24.05 |
|   | H2 demand: VC | 0.0005 | 0.0005 | 0.0005 | 0.0005 | mg/L | 0.014 / 31.00 |
|   | H2 demand: methane allowance | 2.5126 | 2.5126 | 2.5126 | 2.5126 | mg/L | 5.0 / 1.99 |
|   | Total H2 demand | 3.2931 | 7.911 | 3.2931 | 7.911 | mg/L | Sum |
|   | H2 needed over five years | 6.8663 | 16.4952 | 24.6145 | 59.1322 | kg | Million L x mg/L = kg |
|   | Oil needed, no safety factor | 18.9678 | 45.5669 | 67.9959 | 163.349 | kg | H2 / 0.362 |
|   | Oil needed, design factor 5 | 94.8389 | 227.834 | 339.979 | 816.743 | kg | x 5 |
|   | Oil supplied | 150.49 | 150.49 | 150.49 | 150.49 | kg | 6 points x 12 gal x 60% x 7.68 lb/gal x 0.45359 |
|   | Supplied / needed with design factor | 1.5868 | 0.6605 | 0.4426 | 0.1843 |   | 1.0 or more passes |
|   | Supplied / needed with no safety factor | 7.934 | 3.3026 | 2.2132 | 0.9213 |   | Below 1.0 the oil runs out even if none is wasted |
|   | Years supplied at design factor 5 | 7.934 | 3.3026 | 2.2132 | 0.9213 | years | 5 years x ratio |
| The plan's method, conversion factors and arithmetic are right; column C reproduces Appendix A. The problem is two inputs. |   |   |   |   |   |   |   |
| B. Same check on the source area grid (the plan gives none) |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   | Source or note |
| 1 | Water crossing the grid in five years, upper sand | 3.7373 | million L | K x 0.008 x 45 ft x 10 ft |   |   |   |
| 2 | H2 demand, MW-2S water | 8.4302 | mg/L | Same factors as part A, MW-2S November 2025 results |   |   |   |
| 3 | Oil needed, design factor 5 | 435.172 | kg |   |   |   |   |
| 4 | Oil supplied, 12 points | 300.981 | kg |   |   |   |   |
| 5 | Supplied / needed | 0.6916 |   | Dissolved demand only. Solvent held on soil or present as DNAPL would add to it. |   |   |   |
| C. What the pilot says about how long the carbon lasts |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   | Source or note |
| 6 | TOC half-life at PZ-3 after its day 21 peak | 55.2366 | days | 145 to 61 mg/L in 69 days |   |   | Pilot memo Table P-2 |
| 7 | Day TOC would fall to 20 mg/L at that rate | 178.865 | days | An extrapolation past day 90, so indicative only |   |   |   |
| 8 | Sulfate used up at PZ-3 in 90 days | 0.8929 |   | 56 to 6 mg/L. Sulfate is a real demand at this site. |   |   | Pilot memo Table P-3 |
| Result: corrected, the barrier has about one-fifth of the oil the plan's own method calls for, or roughly one year's worth. |   |   |   |   |   |   |   |

**Sheet: 6 Deep layer**

| 6. What is left in the lower silty sand, which the plan does not treat? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Injection stops at 18 feet. The lower silty sand runs from about 18 to 28 feet. |   |   |   |   |   |   |   |   |   |
| A. Average PCE by layer, and where the solvent is (both layers 10 ft thick, same porosity) |   |   |   |   |   |   |   |   |   |
|   | Location | Upper sand, PCE (ug/L) | Lower silty sand, PCE (ug/L) | Dissolved PCE in lower layer | PCE flow carried by lower layer | Highest PCE, lower layer (ug/L) | Highest, share of solubility | GW-3 goal 30,000 |   |
|   | VP-1, source area | 3750 | 33000 | 0.898 | 0.3324 | 46000 | 0.23 | Over |   |
|   | VP-2, near MW-4S | 1650 | 9766.67 | 0.8555 | 0.2508 | 13000 | 0.065 | Under |   |
|   | VP-3, barrier center | 1110 | 4933.33 | 0.8163 | 0.2009 | 6800 | 0.034 | Under |   |
|   | VP-4, barrier southwest | 135 | 966.667 | 0.8775 | 0.2883 | 1300 | 0.0065 | Under |   |
|   | VP-5, barrier northeast | 100 | 716.667 | 0.8776 | 0.2885 | 980 | 0.0049 | Under |   |
| Share of flow = concentration x K, since gradient and thickness are the same for both layers. |   |   |   |   |   |   |   |   |   |
| B. GW-3 goal and trend at MW-2D |   |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   |   | Source or note |
| 1 | MW-2D, April 2024 | 38000 | ug/L |   |   |   |   |   | Tab D GW VOCs |
| 2 | MW-2D, November 2024 | 32000 | ug/L |   |   |   |   |   | Tab D GW VOCs |
| 3 | MW-2D, May 2025 | 36000 | ug/L |   |   |   |   |   | Tab D GW VOCs |
| 4 | MW-2D, November 2025 | 34000 | ug/L | Over 30,000 in all four rounds |   |   |   |   | Tab D GW VOCs |
| 5 | Best-fit decline | 0.0438 | per year | Fit of ln(PCE) against years. Only four points and they scatter, so the decline may not be real. |   |   |   |   |   |
| 6 | Years for VP-1 (46,000) to reach 30,000 at that rate | 9.7544 | years | The plan allows five |   |   |   |   |   |
| C. Can diffusion or flushing clean the layer in five years? |   |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   |   | Source or note |
| 7 | Distance PCE diffuses in five years | 1.3032 | ft | Square root of (2 x D x t). The layer is 10 ft thick. |   |   |   |   | Reference value, tab Plan inputs |
| 8 | Years for water to move from VP-1 to the barrier, lower layer | 4.3396 | years | 72 ft / 17 ft per year. PCE itself moves slower. |   |   |   |   |   |
| 9 | Vertical gradient at MW-2S/2D, November 2025 | 0.0056 | ft/ft | Positive = downward. Screen midpoints 12 and 24.5 ft. Slightly downward at all four pairs, so the deep layer is not pushing water up. |   |   |   |   | Tab D Gauging |
| D. Signs of DNAPL (undissolved solvent) |   |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   |   | Source or note |
| 10 | 1% of PCE solubility | 2000 | ug/L | Yardstick for possible DNAPL |   |   |   |   | Reference value, tab Plan inputs |
| 11 | VP-1 at 23 to 25 ft, share of solubility | 0.23 |   | 46,000 / 200,000 |   |   |   |   | Plan Table 2 |
| 12 | MW-2D, November 2025, share of solubility | 0.17 |   | 34,000 / 200,000 |   |   |   |   | Plan Table 1 |
| 13 | Top of dye staining in boring MW-2D | 27.2 | ft bgs | "Faint red staining at 27.2-27.9, just above clay." Highest PID reading in the boring: 1,850 ppm. |   |   |   |   | Boring log MW-2D, notes |
| 14 | Bottom of MW-2D well screen | 27 | ft bgs | The screen ends above the stained zone, so the well could not show DNAPL there |   |   |   |   | Boring log MW-2D |
| Result: 80 to 90 percent of the dissolved PCE is in the untreated layer. It carries a fifth to a third of the PCE moving in groundwater, and at the source it is over the plan's own GW-3 goal. |   |   |   |   |   |   |   |   |   |
| Helper for step 5: years since April 16, 2024, and ln(PCE) at MW-2D |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Date | Years | ln(PCE) |   |   |
|   |   |   |   |   | 2024-04-16 | 0 | 10.5453 |   |   |
|   |   |   |   |   | 2024-11-13 | 0.5777 | 10.3735 |   |   |
|   |   |   |   |   | 2025-05-14 | 1.076 | 10.4913 |   |   |
|   |   |   |   |   | 2025-11-18 | 1.5907 | 10.4341 |   |   |

**Sheet: 7 Excavation**

| 7. Does the excavation take out the soil above the goals? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each boring is tested against the excavation limits and the plan's soil goals (PCE 10, TCE 0.3 mg/kg). |   |   |   |   |   |   |   |   |   |
| A. Borings |   |   |   |   |   |   |   |   |   |
|   | Boring | Excavation | PCE, 2 to 7 ft, highest | TCE, 2 to 7 ft, highest | PCE, 8 to 9 ft | TCE, 8 to 9 ft | Soil above 8 ft | Soil below 8 ft | Result |
|   | SB-1 | Inside | 380 | 4.6 | 6.8 | 0.21 | Over | Under | Removed; meets goals below 8 ft |
|   | SB-2 | Inside | 145 | 2 | 4.1 | 0.12 | Over | Under | Removed; meets goals below 8 ft |
|   | SB-3 | Inside | 96 | 1.1 | 5.5 | 0.17 | Over | Under | Removed; meets goals below 8 ft |
|   | SB-4 | Inside | 63 | 0.85 | 3.6 | 0.1 | Over | Under | Removed; meets goals below 8 ft |
|   | SB-5 | Inside | 72 | 0.94 | 4.9 | 0.14 | Over | Under | Removed; meets goals below 8 ft |
|   | SB-6 | Outside | 1.9 | 0.06 | 2.2 | 0.08 | Under | Under | Outside and clean |
|   | SB-7 | Outside | 1.2 | 0 | 0.88 | &lt;0.05 | Under | Under | Outside and clean |
|   | SB-8 | Outside | 0.74 | 0 | 1.1 | 0.05 | Under | Under | Outside and clean |
|   | SB-9 | Outside | 24 | 0.33 | 3.9 | 0.11 | Over | Under | Over goal and left in place |
|   | SB-10 | Outside | 0.36 | 0 | 0.28 | &lt;0.05 | Under | Under | Outside and clean |
| Step | Quantity | Value | Unit | How we got it |   |   |   |   | Source or note |
| 1 | SB-9, distance outside the west edge | 7 | ft | X of west edge - X of SB-9 |   |   |   |   | Plan Fig. 4; tab D Soil |
| 2 | SB-10 (clean), distance outside the west edge | 20 | ft | So the line is bounded somewhere between 7 and 20 ft out |   |   |   |   | Plan Fig. 4; tab D Soil |
| 3 | In-place volume | 148.148 | yd3 | 25 x 20 x 8 / 27. Plan says about 150. Sound. |   |   |   |   | Plan Sec. 4.1 |
| 4 | Bottom samples at one per 250 ft2 | 2 | samples | 500 / 250, plus four sidewalls |   |   |   |   | Plan Sec. 4.1 |
| B. Water level against the bottom of the dig (MW-2S, ground elevation 32.0 ft) |   |   |   |   |   |   |   |   |   |
|   | Date | Water elevation (ft) | Water depth (ft below ground) | Dig bottom (ft below ground) | Water above bottom (ft) |   |   |   |   |
|   | April 16, 2024 | 24.4 | 7.6 | 8 | 0.4 |   |   |   |   |
|   | November 13, 2024 | 23.44 | 8.56 | 8 | -0.56 |   |   |   |   |
|   | May 14, 2025 | 24.27 | 7.73 | 8 | 0.27 |   |   |   |   |
|   | November 18, 2025 | 23.78 | 8.22 | 8 | -0.22 |   |   |   |   |
| Tables show 0.00 where the result was not detected. |   |   |   |   |   |   |   |   |   |
| The plan's depths to water (7.4 to 8.0 ft) are measured from the top of the well casing, which at MW-2S is 0.29 ft below ground. |   |   |   |   |   |   |   |   |   |
| Result: the depth and the footprint around the former machine are sound. SB-9 is over both goals and outside the limits. In spring the bottom few inches are likely to be under water. |   |   |   |   |   |   |   |   |   |

**Sheet: 8 Monitoring**

| 8. Would the monitoring catch a problem in time? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Travel times use the upper sand velocity from sheet 1. |   |   |   |   |   |   |
| A. Timing |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   | Source or note |
| 1 | Water travel time, barrier to MW-7S | 72.2294 | days | 58 ft / 0.80 |   |   |
| 2 | Water travel time, barrier to the Coburn Street houses | 80.9467 | days | (20 + 45) ft / 0.80. Dissolved solvents move somewhat slower than water. |   |   |
| 3 | Distance water moves before the first round (six months) | 146.647 | ft | The houses are 65 ft from the barrier |   |   |
| B. Well positions |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   | Source or note |
| 4 | MW-5S, distance upgradient of the barrier | 6 | ft | Inside the plan's own 7.5 ft design radius, so it cannot show untreated inflow |   | Plan Table 4 |
| 5 | MW-8S, distance from point B-1 | 2.2361 | ft | It would sample injected fluid, not treated groundwater |   | Scaled from plan Fig. 1 |
| 6 | MW-6S, PCE compared with MW-5S | 0.0654 |   | At the plume edge. The only other well just downgradient. |   | Plan Table 1 |
| 7 | Wells in the lower silty sand sampled for VOCs | 0 | wells | Table 4 lists upper sand wells only |   | Plan Table 4 |
| C. 18 Coburn Street |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   | Source or note |
| 8 | TCE at MW-8S, November 2025 | 6.4 | ug/L | The GW-2 goal for TCE is 5. MW-8S is upgradient of 18 Coburn. |   | Tab D GW VOCs |
| Plan Figure 2 draws the 50 ug/L PCE line out to the north edge of 18 Coburn Street. There is no well between MW-8S and that house. |   |   |   |   |   |   |
| D. Is it safe to wait? PCE and VC at MW-7S over time |   |   |   |   |   |   |
|   | Date | PCE (ug/L) | TCE (ug/L) | cDCE (ug/L) | VC (ug/L) |   |
|   | November 13, 2024 | 610 | 270 | 980 | 16 |   |
|   | May 14, 2025 | 680 | 250 | 1000 | 20 |   |
|   | November 18, 2025 | 640 | 260 | 1050 | 18 |   |
| Steady over three rounds. With the house systems running and December 2025 indoor air meeting thresholds (plan Sec. 2.5), a short hold on injection does not change conditions at the houses. We did not see the indoor air data. |   |   |   |   |   |   |
| Result: if the barrier made vinyl chloride, it could reach the houses in about 12 weeks, before the first round at six months. |   |   |   |   |   |   |

**Sheet: 9 Data checks**

| 9. Do the plan tables match the electronic data? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Plan values typed from the PDF and compared with Pine Banks' spreadsheet. |   |   |   |   |   |   |   |   |
| A. Plan Table 1 (November 18, 2025, ug/L) |   |   |   |   |   |   |   |   |
|   | Well | PCE | TCE | cDCE | VC | All match? |   |   |
|   | MW-1S | &lt;1 | &lt;1 | &lt;1 | &lt;1 | Yes |   |   |
|   | MW-2S | 4200 | 610 | 880 | 6 | Yes |   |   |
|   | MW-2D | 34000 | 1900 | 1400 | &lt;100 | Yes |   |   |
|   | MW-3S | 3.1 | &lt;1 | &lt;1 | &lt;1 | Yes |   |   |
|   | MW-4S | 2100 | 480 | 1150 | 9 | Yes |   |   |
|   | MW-4D | 9600 | 840 | 720 | &lt;50 | Yes |   |   |
|   | MW-5S | 1300 | 410 | 1420 | 14 | Yes |   |   |
|   | MW-5D | 5200 | 620 | 540 | &lt;20 | Yes |   |   |
|   | MW-6S | 85 | 31 | 74 | 1.2 | Yes |   |   |
|   | MW-7S | 640 | 260 | 1050 | 18 | Yes |   |   |
|   | MW-7D | 1100 | 190 | 230 | &lt;5 | Yes |   |   |
|   | MW-8S | 22 | 6.4 | 11 | &lt;1 | Yes |   |   |
| B. Plan Table 2 (vertical profiles, PCE, ug/L) |   |   |   |   |   |   |   |   |
|   | Location | 9-11 ft | 14-16 ft | 19-21 ft | 23-25 ft | 26-28 ft | All match? |   |
|   | VP-1 | 1900 | 5600 | 31000 | 46000 | 22000 | Yes |   |
|   | VP-2 | 700 | 2600 | 8900 | 13000 | 7400 | Yes |   |
|   | VP-3 | 420 | 1800 | 4100 | 6800 | 3900 | Yes |   |
|   | VP-4 | 60 | 210 | 900 | 1300 | 700 | Yes |   |
|   | VP-5 | 40 | 160 | 650 | 980 | 520 | Yes |   |
| C. Other checks |   |   |   |   |   |   |   |   |
| Step | Quantity | Value | Unit | How we got it |   |   |   | Source or note |
| 1 | Largest error in water elevation (TOC - depth to water) | 0 | ft | Sum of the largest error in each of two blocks; MW-3S was not sampled in November 2024 |   |   |   | Tab D Gauging |
| 2 | Field duplicate, MW-5S PCE, relative difference | 0.0312 |   | 1,300 and 1,260 ug/L. Good agreement. |   |   |   | Tab D GW VOCs |
| D. Open question: PZ-3 day 0 (September 2025) against MW-4S (November 18, 2025), ug/L |   |   |   |   |   |   |   |   |
|   |   | PCE | TCE | cDCE | VC |   |   |   |
|   | PZ-3, day 0, pilot memo | 2100 | 480 | 1150 | 9 |   |   |   |
|   | MW-4S, November 18, 2025 | 2100 | 480 | 1150 | 9 |   |   |   |
|   | Same? | Same | Same | Same | Same |   |   |   |
| All four results are identical although the two points are about 29 ft apart and the dates about ten weeks apart. Comment 20 asks for the PZ-3 laboratory report. Our half-life holds without day 0 (sheet 4, part B). |   |   |   |   |   |   |   |   |

**Sheet: Plan inputs**

| Plan inputs and reference values |   |   |   |   |   |
|---|---|---|---|---|---|
| Every design number taken from the plan or pilot memo, and every outside reference value. A few distances and conversion factors are typed inside formulas on the calculation sheets; the words beside each formula show them. |   |   |   |   |   |
| A. From the Phase IV plan (January 23, 2026) |   |   |   |   |   |
| No. | Quantity | Value | Unit | What it is used for | Plan location |
| 1 | Hydraulic conductivity used in design | 5.6 | ft/day | Velocity, barrier time, oil dose | Sec. 2.2; App. A-1 |
| 2 | Horizontal gradient | 0.008 | ft/ft | Velocity, flux | Sec. 2.2 |
| 3 | Effective porosity | 0.2 |   | Velocity, injection reach | Sec. 2.2 |
| 4 | Design radius of influence | 7.5 | ft | Point spacing | Sec. 4.3 |
| 5 | Point spacing | 15 | ft | Point spacing | Sec. 4.2, 4.3 |
| 6 | Fluid per point | 600 | gal | Injection reach | Sec. 4.2 to 4.4 |
| 7 | Top of injection interval | 8 | ft bgs | Injection interval | Sec. 4.2, 4.3 |
| 8 | Bottom of injection interval | 18 | ft bgs | Injection interval | Sec. 4.2, 4.3 |
| 9 | Barrier length | 90 | ft | Oil dose | Sec. 4.3; App. A-1 |
| 10 | Barrier points | 6 | points | Oil dose | Sec. 4.3 |
| 11 | Source area points | 12 | points | Oil dose | Sec. 4.2 |
| 12 | Source grid width across flow | 45 | ft | Oil dose (source area) | Sec. 4.2 |
| 13 | PCE entering barrier (MW-5S) | 1300 | ug/L | Barrier time | Sec. 4.3 |
| 14 | PCE half-life used in design | 12 | days | Barrier time | Sec. 4.3 (literature value) |
| 15 | PCE GW-2 goal | 50 | ug/L | Barrier time | Table 3 |
| 16 | TCE GW-2 goal | 5 | ug/L | Goals at MW-7S | Table 3 |
| 17 | cDCE GW-2 goal | 20 | ug/L | Goals at MW-7S | Table 3 |
| 18 | VC GW-2 goal | 2 | ug/L | Goals at MW-7S | Table 3 |
| 19 | PCE GW-3 goal, all wells and depths | 30000 | ug/L | Deep layer | Table 3; Sec. 3 |
| 20 | Soil goal, PCE | 10 | mg/kg | Excavation | Table 3 |
| 21 | Soil goal, TCE | 0.3 | mg/kg | Excavation | Table 3 |
| 22 | EVO concentrate per point | 12 | gal | Oil dose | Sec. 4.4 |
| 23 | Oil content of concentrate | 0.6 | vol/vol | Oil dose | Sec. 4.4 |
| 24 | Oil density | 7.68 | lb/gal | Oil dose | App. A-3 |
| 25 | Hydrogen yield of soybean oil | 0.362 | kg H2/kg oil | Oil dose | App. A-3 |
| 26 | Design factor | 5 |   | Oil dose | App. A-3 |
| 27 | Design life | 5 | years | Oil dose | App. A-1 |
| 28 | Methane formed (allowance) | 5 | mg/L | Oil dose | App. A-2 |
| 29 | Excavation length (along flow) | 25 | ft | Excavation | Sec. 4.1; Fig. 1 |
| 30 | Excavation width (across flow) | 20 | ft | Excavation | Sec. 4.1; Fig. 1 |
| 31 | Excavation depth | 8 | ft bgs | Excavation | Sec. 4.1 |
| 32 | Barrier to property line | 20 | ft | Travel time | Sec. 4.3 |
| 33 | Property line to houses | 45 | ft | Travel time | Sec. 2.1 |
| 34 | Barrier to MW-7S | 58 | ft | Travel time | Table 4 |
| B. Scaled from plan Figures 1 and 4 (site grid, feet) |   |   |   |   |   |
| No. | Quantity | Value | Unit | What it is used for | Plan location |
| 35 | Excavation west edge, X | 62 | ft | Location tests | Scaled by us, good to about 1 ft |
| 36 | Excavation east edge, X | 87 | ft | Location tests | Scaled by us, good to about 1 ft |
| 37 | Excavation south edge, Y | 52 | ft | Location tests | Scaled by us, good to about 1 ft |
| 38 | Excavation north edge, Y | 72 | ft | Location tests | Scaled by us, good to about 1 ft |
| 39 | Barrier line, X | 150 | ft | Location tests | Scaled by us, good to about 1 ft |
| 40 | Barrier point B-1, Y | 27 | ft | Location tests | Scaled by us, good to about 1 ft |
| C. General reference values (not site data) |   |   |   |   |   |
| These are standard published values, not taken from the plan. Where one is used as a yardstick, the calculation sheet says so. Pine Banks may substitute its own with a citation. |   |   |   |   |   |
| No. | Quantity | Value | Unit | What it is used for | Basis |
| 41 | Gallons per cubic foot | 7.4805 | gal/ft3 | Unit conversion | Constant |
| 42 | Liters per cubic foot | 28.3168 | L/ft3 | Unit conversion | Constant |
| 43 | Kilograms per pound | 0.4536 | kg/lb | Unit conversion | Constant |
| 44 | Days per year | 365.25 | days | Unit conversion | Constant |
| 45 | Molecular weight, PCE | 165.83 | g/mol | Pilot molar balance | Constant |
| 46 | Molecular weight, TCE | 131.39 | g/mol | Pilot molar balance | Constant |
| 47 | Molecular weight, cDCE | 96.94 | g/mol | Pilot molar balance | Constant |
| 48 | Molecular weight, VC | 62.5 | g/mol | Pilot molar balance | Constant |
| 49 | PCE solubility in water | 200000 | ug/L | DNAPL yardstick | Published values run from about 150,000 to 206,000 ug/L |
| 50 | DNAPL yardstick: share of solubility | 0.01 |   | DNAPL yardstick | Common rule of thumb; suggests DNAPL, does not prove it |
| 51 | Dhc level generally linked to useful rates | 10000 | cells/mL | Microbe yardstick | Common guideline of 10 million cells per liter |

… (3 more rows in the original file)

**Sheet: D Pilot**

| Pilot test data |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from Pine Banks' pilot test memorandum, December 18, 2025 (Tables P-1 to P-3). Injection September 8, 2025. "&lt;" values kept as reported. |   |   |   |   |   |   |   |   |   |   |
| Table P-1. Bromide tracer (mg/L). Injected at 150 mg/L. |   |   |   |   |   |   |   |   |   |   |
|   | Day | 0 | 2 | 7 | 14 | 21 | 30 | 45 | 60 | 90 |
|   | PZ-1 (4 ft, cross-gradient) | &lt;0.5 | 96 | 31 | 4.2 | 0.9 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 |
|   | PZ-2 (8 ft, cross-gradient) | &lt;0.5 | &lt;0.5 | 0.6 | 0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 |
|   | PZ-3 (10 ft, downgradient) | &lt;0.5 | &lt;0.5 | 9.1 | 38 | 21 | 7.8 | 2.1 | 0.7 | &lt;0.5 |
|   | PZ-4 (24 ft, downgradient) | &lt;0.5 | &lt;0.5 | &lt;0.5 | 1.4 | 7.5 | 17 | 6.2 | 1.8 | 0.6 |
| Table P-2. Total organic carbon (mg/L) |   |   |   |   |   |   |   |   |   |   |
|   | Day | 0 | 2 | 7 | 14 | 21 | 30 | 45 | 60 | 90 |
|   | PZ-1 (4 ft, cross-gradient) | 2.2 | 640 | 520 | 410 | 330 | 270 | 190 | 150 | 96 |
|   | PZ-2 (8 ft, cross-gradient) | 2 | 2.3 | 2.6 | 2.4 | 3.1 | 2.9 | 2.5 | 2.2 | 2 |
|   | PZ-3 (10 ft, downgradient) | 2.1 | 2 | 38 | 120 | 145 | 130 | 105 | 88 | 61 |
|   | PZ-4 (24 ft, downgradient) | 1.9 | 2 | 2.1 | 2.4 | 3.3 | 6.2 | 9.4 | 12 | 7.5 |
| Table P-3. Results at PZ-3 |   |   |   |   |   |   |   |   |   |   |
|   | Day | PCE ug/L | TCE ug/L | cDCE ug/L | VC ug/L | Ethene ug/L | pH | Sulfate mg/L | ORP mV | Dhc cells/mL |
|   | 0 | 2100 | 480 | 1150 | 9 | &lt;1 | 5.9 | 56 | 48 | 12 |
|   | 30 | 1150 | 590 | 1540 | 14 | &lt;1 | 5.6 | 31 | -64 | NA |
|   | 60 | 520 | 430 | 2030 | 22 | &lt;1 | 5.3 | 12 | -118 | NA |
|   | 90 | 260 | 310 | 2260 | 31 | &lt;1 | 5.2 | 6 | -131 | 40 |

… (7 more sheets in the original file: D Wells, D Gauging, D Slug tests, D GW VOCs, D Geochemistry, D Vertical profile, D Soil)

## Kelso\_Review\_Letter\_MS-PLL-24-01763.docx

[Open the file](output/Kelso_Review_Letter_MS-PLL-24-01763.docx) · Word document, 121 KB

February 13, 2026

Christina Murphy, Senior Claims Examiner, Environmental  
Merrimack Specialty Insurance Company

Re: Work plan review  
Claim: MS-PLL-24-01763  
Insured: Harriman Street Realty Trust  
Site: Former Kelso Cleaners, 57 Harriman Street, Malden, MA, RTN 3-41877  
Plan reviewed: Phase IV Remedy Implementation Plan,  
Pine Banks Environmental, Inc., January 23, 2026

Dear Christina:

#### 1. Recommendation

**No, the plan will not clean up this site as proposed. But part of it is ready, and you can consent to that part now.**

The soil excavation is sound and stands on its own. With the conditions below, it can keep the week of March 23. The groundwater treatment should be held and redesigned. It leaves most of the solvent untreated, and its key design numbers do not match the site data or Pine Banks' own field test.

Excavation will not fix the groundwater, so please word your consent so that it covers only the tasks and conditions below.

| **Task** | **Proposed work**                               | **Recommendation**          | **Condition or reason**                                                                                                                                                                                                                                                                             |
|----------|-------------------------------------------------|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Permits, utility clearance, mobilization        | **Consent with conditions** | Go ahead with everything the excavation needs. Registration of the injections with MassDEP waits for the revised design.                                                                                                                                                                            |
| 2        | Soil excavation                                 | **Consent with conditions** | Before digging, Pine Banks confirms in writing that it will (a) extend the dig to take in contaminated soil at boring SB-9, (b) keep digging if test samples fail, (c) manage groundwater in the hole, (d) sample, seal and replace two monitoring wells, and (e) monitor air at the site boundary. |
| 3        | Groundwater injection, source area              | **Hold**                    | It treats only the upper of two contaminated layers. About 90 percent of the dissolved solvent at the source is in the lower one.                                                                                                                                                                   |
| 4        | Groundwater injection, barrier at Coburn Street | **Hold**                    | Groundwater moves more than three times as fast as the plan assumes. The barrier would have gaps, too little treatment time and about one-fifth of the oil it needs.                                                                                                                                |
| 5        | Five years of monitoring                        | **Hold**                    | The wells, tests and timing would not show whether treatment is working or warn of a problem near the houses. Revise with Tasks 3 and 4.                                                                                                                                                            |
| 6        | LSP services and state filings                  | **Consent with conditions** | Covers services for Tasks 1 and 2 and for revising the plan. Services tied to the injections wait.                                                                                                                                                                                                  |

**Is it safe to wait on Tasks 3 to 5?** For a redesign, yes, on the information we have. Solvent levels in the well nearest the houses have been steady since November 2024. The plan reports that the vapor systems at 12 and 14 Coburn Street are running and that December 2025 indoor air met state threshold values. We did not see those air results. Both systems must stay on.

**One question to put to Pine Banks now.** The house at 18 Coburn Street has no vapor system because the plan says it is outside the plume. The plan's own map draws the plume edge at that house. We ask for an answer along with the excavation conditions (Attachment A, comment 16).

#### 2. What the plan proposes

A dry cleaner released the solvent tetrachloroethene (PCE). The plan has three parts:

- Dig out and replace contaminated soil above the water table, in an area 20 by 25 feet and 8 feet deep.

- Inject emulsified vegetable oil into groundwater at 12 points near the source. The oil feeds native bacteria that break PCE down in steps to TCE, then cDCE, then vinyl chloride, and finally harmless ethene.

- Inject the same oil at six points along Coburn Street to form a barrier ahead of the houses.

#### 3. Will it work?

We ran the plan's design numbers against the site data and the pilot test. Oil injection is an accepted method for PCE, and the upper sand takes fluid easily. The problems are in this design, not in the method.

##### Soil excavation (Task 2): yes, with changes

The location and depth are right. All five borings inside the dig area meet the soil goals below 8 feet, and the borings to the north, south and east are clean (plan Figure 4).

The gap is to the west. Boring SB-9, on the old floor drain line 7 feet outside the dig, has PCE at 24 mg/kg against a goal of 10. The plan also fixes the limits of the dig in advance (Section 4.1), so contaminated soil could be left behind even if samples find it. In spring, groundwater is likely to stand a few inches deep in the hole, and the plan does not say how it will be handled.

##### Source area injection (Task 3): not as designed

The plan injects oil from 8 to 18 feet. Most of the solvent is deeper, in a silty sand from 18 to 28 feet (Figure A; plan Table 2 and Section 4.2).

The plan expects the lower layer to clean itself up. The data do not support that. At the source it is over the plan's own groundwater goal (30,000 ug/L) and no treatment is proposed there. It also carries roughly a fifth to a third of the PCE moving in groundwater, which would pass beneath the barrier.

There are also signs of pure, undissolved solvent sitting on the clay at about 27 to 28 feet. A dye test recorded in the MW-2D boring log was faintly positive, and the plan does not mention it. If confirmed, this source could feed the plume for many years.

(picture: Bar charts of PCE in groundwater by depth at three borings. Concentrations below 18 feet, where no treatment is proposed, are several times higher than those in the 8 to 18 foot injection zone.)

**Figure A.** PCE in groundwater by depth, November 2025 (ug/L, plan Table 2). Bars are scaled separately for each location. 80 to 90 percent of the dissolved PCE is below the injection zone.

##### Barrier at Coburn Street (Task 4): not as designed

The barrier is in the right place and is long enough. It falls short in four ways.

- **Speed.** The plan averages test results from the fast upper layer and the slow lower layer. In the upper layer, where the barrier sits, water moves about 0.8 feet per day, not 0.22. Pine Banks' tracer test shows the same speed.

- **Time.** Water would spend about 19 days in the treated zone. At the rate measured in the pilot test it needs about 140 to meet the PCE goal.

- **Coverage.** Each injection would reach about 3.6 feet, not 7.5. In the pilot, a well 8 feet to the side saw essentially no oil. About half the barrier line would be missed.

- **Oil supply.** The calculation (Appendix A) uses the slow speed and leaves out sulfate, which uses up the oil. Corrected, the supply lasts roughly one year, not five.

##### Will the treatment finish the job? Not shown

This applies to both injection tasks. In the pilot, PCE fell 88 percent, which is encouraging. But it only turned into cDCE. After 90 days, 98 percent of the solvent molecules were still there in one form or another, and no ethene was found. The water became too acidic for the bacteria that complete the process, and those bacteria were scarce. The plan reports none of this and proposes no remedy for it.

This matters because vinyl chloride, the last step before ethene, is toxic and can move as vapor. A treatment that stalls there could make conditions at the houses worse.

##### Monitoring and backup plan (Task 5): not as designed

The first sampling is six months after injection, but water from the barrier could reach the houses in about 12 weeks. No well checks the lower layer, and none sits just past the center of the barrier. The tests listed would not show whether treatment has stalled. The backup plan (Section 6) does not act until year five.

#### 4. What we need to see before consent to held tasks

A revised plan for Tasks 3, 4 and 5 that does the following. Comment numbers refer to Attachment A.

1.  Shows how the lower silty sand will meet the cleanup goals, and reports whether undissolved solvent is present (13, 14).

2.  Uses the correct groundwater speed throughout (7).

3.  Shows that water stays in the barrier long enough, at a treatment rate supported by site data (8).

4.  Shows from field data that the treated areas overlap (9).

5.  Shows that treatment can go all the way to ethene here, with acidity and bacteria addressed (10, 11). The pilot wells are still in place. Sampling them now is the quickest first step.

6.  Corrects the oil calculation and says when more oil will be added (12).

7.  Protects the houses with vapor checks and action levels set before any injection (15).

8.  Monitors the right wells, for the right things, early enough, with set triggers for action (17 to 19).

#### 5. Basis and limits of this review

This review is based only on the documents listed in the Re block and those sent with them. We did not visit the site or collect data. We have not reviewed cost. The LSP of Record remains responsible for the remedy under the Massachusetts Contingency Plan. Nothing here is a coverage position.

The documents sent with the plan were the site data tables, the boring logs and the pilot test memorandum of December 18, 2025. Some comments use general published guidelines, such as how much PCE dissolves in water. Our check calculations mark these and are in a separate workbook.

Sincerely,

FORT POINT TECHNICAL REVIEW, LLC

Beverly Harris, P.G.  
Principal

Attachment A: Comments for the insured's consultant

#### Attachment A. Comments for the insured's consultant

Site: Former Kelso Cleaners, 57 Harriman Street, Malden, MA, RTN 3-41877  
Plan: Phase IV Remedy Implementation Plan, Pine Banks Environmental, Inc., January 23, 2026  
Comments dated: February 13, 2026

To: Dwight Walsh, P.G., LSP of Record. Fort Point Technical Review prepared these comments for Merrimack Specialty Insurance Company. We reviewed the plan, the electronic data tables, the boring logs and the December 18, 2025 pilot test memorandum. "Sheet" numbers refer to our check calculations workbook. We have tested the design as submitted and have not proposed another one. Please send written responses to comments 1 to 6 and 16 before the excavation contractor mobilizes. The others go with the revised injection plan.

**Priority 1:** resolve before consent. **Priority 2:** resolve before field work on that task. **Priority 3:** recommended, or for the record.

| **No.**                                                  | **Plan section**                | **Comment**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | **Response or change requested**                                                                                                                                                                                                             | **Priority** |
|----------------------------------------------------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **Soil excavation and permits (Tasks 1 and 2)**          |                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                              |              |
| 1                                                        | 2.3, 4.1; Fig. 4                | SB-9 at 5 to 7 ft has PCE at 24 mg/kg and TCE at 0.33 mg/kg, over the soil goals of 10 and 0.3. It is on the former floor drain line, 7 ft west of the excavation. SB-10, 20 ft west, is clean. As drawn, the plan leaves soil above its own goals in place. (Sheet 7)                                                                                                                                                                                                                                                                                                | Extend the limits to take in the soil above goals at SB-9 and along the drain line. Send a revised Figure 4.                                                                                                                                 | 2            |
| 2                                                        | 4.1                             | "The limits shown are the limits of the work." The plan does not say what happens if a sidewall or bottom sample fails. One sample is planned for the west wall, where the drain line crosses.                                                                                                                                                                                                                                                                                                                                                                        | State that digging continues until samples meet Table 3, or what will be done where it cannot. Hold backfill until results are in. Sample the west wall where the drain line crosses it.                                                     | 2            |
| 3                                                        | 2.2, 4.1                        | The dig reaches the water table, but water handling is not covered. Water at MW-2S was 7.6 ft below ground in April 2024 and 7.7 ft in May 2025, so in March the bottom 0.3 to 0.4 ft of an 8 ft hole is likely to be under water. PCE at MW-2S is 4,200 ug/L. The depths in Section 2.2 are from top of casing, not ground surface. (Sheet 7)                                                                                                                                                                                                                        | Describe water control, storage, treatment or disposal, and any permit needed. Say how bottom samples will be taken if the soil is under water. Correct Section 2.2.                                                                         | 2            |
| 4                                                        | 4.1; Table 4                    | MW-2S and MW-2D will be removed and are not replaced. MW-2D is the only well over the PCE GW-3 goal, and it passes through the upper sand into the lower silty sand.                                                                                                                                                                                                                                                                                                                                                                                                  | Sample both before removal and check MW-2D for DNAPL. Seal MW-2D over its full depth so it cannot connect the two layers. Replace both after backfilling. The new deep well should be able to detect DNAPL at the top of the clay.           | 2            |
| 5                                                        | 4.1, 4.5                        | Soil in the dig holds up to 380 mg/kg PCE and there are homes across Coburn Street. The plan describes no air monitoring at the site boundary. We have not seen the health and safety plan.                                                                                                                                                                                                                                                                                                                                                                           | Confirm boundary monitoring for vapor and dust, with action levels and the response if they are exceeded.                                                                                                                                    | 2            |
| 6                                                        | 4.5 (Task 1)                    | The UIC registration and Remedial Additive requirements apply to an injection design that needs to change.                                                                                                                                                                                                                                                                                                                                                                                                                                                            | File on the revised design. Task 1 work needed for the excavation can go ahead without it.                                                                                                                                                   | 2            |
| **Source area injection and biobarrier (Tasks 3 and 4)** |                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                              |              |
| 7                                                        | 2.2, 4.3; App. A-1              | The design K of 5.6 ft/day is the geometric mean of nine wells in two units. The injections go only into the upper sand, where five wells give 15 to 26 ft/day (geometric mean 20.1). The lower silty sand gives 1.1. With your gradient and porosity, velocity in the upper sand is 0.80 ft/day, not 0.22. Your tracer agrees: bromide peaked at PZ-4, 24 ft away, on day 30, which is 0.80 ft/day. At 0.22 it would have taken about 107 days. (Sheet 1)                                                                                                            | Use a separate K for each unit. Check the velocity against the tracer. Carry the result through the residence time and Appendix A.                                                                                                           | 1            |
| 8                                                        | 4.3                             | At 0.80 ft/day, water crosses the 15 ft zone in 19 days, not 67. The plan uses a 12-day literature half-life; the pilot measured 30 days. Going from 1,300 to 50 ug/L takes 4.7 half-lives: 56 days at your rate, 140 at the pilot rate. PCE would leave at about 840 ug/L, or 440 at your rate. With the lowest upper sand K, a 28 ft zone and a 10-day half-life, it still leaves at 54. (Sheet 3)                                                                                                                                                                  | Redo the residence time with the site velocity and the pilot rate, or support another rate with site data. Include TCE, cDCE and VC (comment 10).                                                                                            | 1            |
| 9                                                        | 4.2, 4.3; pilot Tables P-1, P-2 | PZ-3 does not support a 7.5 ft radius of influence. It is directly downgradient, and carbon reached it between days 2 and 7, carried by groundwater. Across the flow, PZ-1 at 4 ft was reached by day 2, but PZ-2 at 8 ft never was (TOC 3.1 mg/L at most, bromide 0.6). By volume, 600 gal fills a radius of 3.6 ft over 10 ft at a porosity of 0.20. A 7.5 ft radius would take about 2,600 gal. At 15 ft spacing about half the line is missed. (Sheet 2)                                                                                                          | Show the reach across the flow from field data, and revise the layout so that treated zones overlap. Do not count downgradient drift as reach across the flow. Apply the same to the source grid.                                            | 1            |
| 10                                                       | 2.4, 4.3; pilot Table P-3       | The pilot turned PCE into cDCE and stopped. Total chlorinated ethenes at PZ-3 were 28.3 umol/L on day 0 and 27.7 on day 90 (98 percent). cDCE doubled to 2,260 ug/L, VC rose from 9 to 31, and ethene stayed below 1. The plan does not report this. MW-7S is 52 times over the goals for TCE and cDCE and 9 times over for VC, but the plan has a calculation for PCE only. (Sheet 4)                                                                                                                                                                                | Show that conversion to ethene can be completed at this site, and give a design calculation for TCE, cDCE and VC. Sample PZ-1 to PZ-4 now, while they are in place, for VOCs, ethene, methane, TOC, pH, sulfate, Dhc and VC reductase genes. | 1            |
| 11                                                       | 2.4, 4.4; pilot Table P-3       | pH in the upper sand plume wells is 5.7 to 5.9 with alkalinity of only 26 to 31 mg/L. At PZ-3 it fell to 5.2. Dhc activity drops sharply below about pH 6. Dhc reached 40 cells/mL by day 90; a common guideline for useful rates is about 10,000. Detection alone does not support leaving out bioaugmentation. (Sheet 4)                                                                                                                                                                                                                                            | State how pH will be kept in a workable range and how enough Dhc able to take VC to ethene will be present. If you believe neither step is needed, show it with site data.                                                                   | 1            |
| 12                                                       | 4.3, 4.4; App. A                | The method and arithmetic check. Two inputs do not. The correct K raises five-year flow from 2.1 to 7.5 million liters. Sulfate was left out as "no data (Aug 2025)", but November 2025 found 55 mg/L at MW-5S, which raises hydrogen demand from 3.3 to 7.9 mg/L. In the pilot, sulfate fell from 56 to 6. With your design factor of 5, about 820 kg of oil is needed and 150 is supplied: a ratio of 0.18, not 1.6, or about one year. The source grid has no calculation. The same method gives 0.69 there, before any demand from sorbed PCE or DNAPL. (Sheet 5) | Correct both inputs and rerun the calculation for the barrier and the source grid. State the expected life of one injection and what result will trigger another.                                                                            | 1            |
| 13                                                       | 2.3, 3, 4.2; Table 2; Fig. 3    | Nothing is proposed for the lower silty sand (18 to 28 ft). It holds 82 to 90 percent of the dissolved PCE at VP-1 to VP-3. PCE reached 46,000 ug/L at VP-1, and MW-2D has been over the 30,000 GW-3 goal in all four rounds. Section 3 applies that goal at all depths. K is about 18 times lower, but PCE is 4 to 9 times higher, so this unit carries 20 to 33 percent of the PCE flux and passes it under the barrier. Diffusion reaches only about 1 ft in five years. MW-2D shows no clear decline. The pilot did not test injection here. (Sheet 6)            | Say how the lower silty sand will meet the goals in the five-year period, with field evidence that the method works in this soil. If you propose to leave it, show by calculation that the goals will still be met.                          | 1            |
| 14                                                       | 2.3; log MW-2D                  | The plan says no DNAPL has been measured in any well. It does not mention the MW-2D dye test: faint red staining at 27.2 to 27.9 ft, just above the clay, with the highest PID reading in the boring (1,850 ppm). The well screen ends at 27 ft, above the stain. The 46,000 ug/L at VP-1 is about 23 percent of PCE solubility; 1 percent is a common warning sign. (Sheet 6)                                                                                                                                                                                        | Report the dye result. Assess whether DNAPL is present on the clay and how far it extends before settling the source design. Say what it means for the five-year goal.                                                                       | 1            |
| 15                                                       | 2.5, 4.3, 5                     | EVO can raise VC and methane. VC at PZ-3 more than tripled in 90 days. VC at MW-7S is already 18 ug/L against a goal of 2. Groundwater would travel from the barrier to the houses in about 12 weeks. Keeping the two depressurization systems running is right, but the plan has no vapor, VC or methane monitoring to show they remain enough. (Sheet 8)                                                                                                                                                                                                            | Add vapor and system checks at 12 and 14 Coburn Street for VOCs and methane, with action levels and a response. Set them before injection.                                                                                                   | 1            |
| 16                                                       | 2.5; Fig. 2                     | 18 Coburn Street is described as outside the plume. Figure 2 draws the 50 ug/L PCE line to the north edge of the house. MW-8S, upgradient of it, has TCE at 6.4 ug/L against the GW-2 goal of 5. There is no well between them. (Sheet 8)                                                                                                                                                                                                                                                                                                                             | Reassess 18 Coburn Street against all four compounds. Please answer with comments 1 to 6. This does not depend on the injections.                                                                                                            | 2            |
| **Monitoring and contingency (Task 5)**                  |                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                              |              |
| 17                                                       | 5; Table 4                      | No well in the lower silty sand is sampled for VOCs. MW-5S is 6 ft upgradient of the barrier, inside your 7.5 ft design radius. MW-8S is about 2 ft from B-1. MW-6S is at the plume edge (PCE 85 ug/L). The first well on the plume centerline past the barrier is MW-7S, 58 ft away across the street. (Sheet 8)                                                                                                                                                                                                                                                     | Monitor VOCs in both units at the source, upgradient of the barrier outside the injected zone, and just downgradient of the barrier on the plume centerline. Include MW-7D.                                                                  | 1            |
| 18                                                       | 5; Table 4                      | The list leaves out ethene, methane, pH, dissolved oxygen, ORP, sulfate, iron, alkalinity and Dhc, so it could not tell a stall from success. The first round is at six months, when groundwater will have moved nearly 150 ft. The November 2025 baseline predates the excavation. (Sheet 8)                                                                                                                                                                                                                                                                         | Add these analyses. Sample earlier and more often in the first year. Take a new baseline after excavation and before injection.                                                                                                              | 1            |
| 19                                                       | 6                               | No action is considered until the end of year five, at one well, and "not approaching the goals" is not defined.                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Set numeric triggers and dates for pH, TOC, cDCE, VC and ethene, and for VC at MW-7S. State the action each one starts.                                                                                                                      | 1            |
| **Data and schedule**                                    |                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                              |              |
| 20                                                       | Pilot Table P-3                 | PZ-3 day 0 results (September 2025) are identical to MW-4S on November 18, 2025 for all four compounds (2,100 / 480 / 1,150 / 9 ug/L). The points are almost 30 ft apart. Our findings hold without day 0: days 30 to 90 give a 28-day half-life and no loss of total ethenes. (Sheets 4, 9)                                                                                                                                                                                                                                                                          | Send the laboratory reports for all PZ-3 rounds. Confirm or correct day 0.                                                                                                                                                                   | 2            |
| 21                                                       | 4.4                             | Batches are mostly potable water, which can carry chlorine and oxygen. Both harm the bacteria the remedy relies on.                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Say how the water will be treated before mixing.                                                                                                                                                                                             | 3            |
| 22                                                       | 7 (Task 6)                      | The schedule shows Final Inspection and Phase IV completion in summer 2026, based on injection in the spring and before any performance data.                                                                                                                                                                                                                                                                                                                                                                                                                         | Update the schedule to separate the excavation from the injection tasks.                                                                                                                                                                     | 3            |

##### Checked and found sound

- Excavation depth. All five borings inside the limits meet the soil goals at 8 to 9 ft. Volume is 148 cubic yards against your 150.

- Excavation limits to the north, south and east, bounded by clean borings SB-7, SB-8 and SB-6.

- Doing the excavation first and the injections after it.

- Horizontal gradient of 0.008, the same in all four gauging rounds. The tracer supports the porosity of 0.20.

- Barrier position and 90 ft length, for PCE in the upper sand.

- Injection into the upper sand: 4 gal/min at 5 to 8 psi with nothing surfacing. The pressure limit, utility clearance and stop-work rule in Section 4.5 are suitable there.

- EVO as a method for the first step. PCE at PZ-3 fell 88 percent in 90 days.

- Appendix A method, conversion factors, oil yield and arithmetic.

- Plan Tables 1 and 2, which match the electronic data. The field duplicate at MW-5S agrees within 3 percent for PCE.
