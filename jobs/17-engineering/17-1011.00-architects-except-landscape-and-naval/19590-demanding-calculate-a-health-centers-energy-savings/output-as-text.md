# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Eastway\_energy\_savings\_calculation.xlsx

[Open the file](output/Eastway_energy_savings_calculation.xlsx) · Excel workbook, 2.5 MB

**Sheet: Summary**

| Eastway Health Center: energy savings calculation |   |   |   |   |
|---|---|---|---|---|
| CPHFF Energy Performance Guide 2026, Revision 2. ASHRAE 90.1-2019 Appendix G and Section 4.2.1.1. Design basis: 60% construction documents, 28 August 2026. Workbook date 23 November 2026. |   |   |   |   |
| Result | As drawn | Recommended | Reported October 2026 | What it means |
| Improvement beyond the Standard | 0.108 | 0.222 | 0.209 | Guide s.4.1. The October figure is the one given to the Fund on 14 October. |
| Tier reached | Tier 1 | Tier 2 | Tier 2 | Tier 1 from 10.0%, Tier 2 from 20.0%, Tier 3 from 30.0%. |
| Performance award | 150000 | 425000 | 425000 | Repaid in full if the as-built result falls below the committed tier (Guide s.7.2). |
| Margin over the threshold, points | 0.833 | 2.1624 | 0.9176 |   |
| Baseline energy cost, BBP | 88744.8 | 88744.8 | 80843 | October used a gas-heated baseline with too much glass. |
| Cost of a building that just meets the Standard | 66264.8 | 66264.8 | 60815 | The comparison for pro forma line 34. |
| Proposed energy cost with solar, PBP | 52973.5 | 45951.3 | 48093.9 |   |
| Saving against the baseline | 35771.3 | 42793.5 | 32749.1 |   |
| Saving against the baseline, % | 0.4031 | 0.4822 | 0.4051 |   |
| Saving against a building that just meets the Standard | 13291.3 | 20313.5 | n/a | PRO FORMA LINE 34: the Recommended column. |
| Price of alternates | 0 | 158000 | n/a | Alternates 2, 3 and 6. |
| Returned to contingency | 230000 | 72000 | n/a | From the \$230,000 set aside. |
| All checks pass? |   | OK |   |   |
| Findings, for Alternates 2, 3 and 6 |   |   |   |   |
| As drawn, the design reaches Tier 1 only. Alternates 2, 3 and 6 bring it to Tier 2. No other combination within \$230,000 reaches 20.0% (Alternates sheet, part B). |   |   |   |   |
| All three alternates are needed. Losing any one takes the result below 20.0% (Sensitivity sheet). |   |   |   |   |
| Tier 3 is out of reach. All five usable alternates together give 23.4%. |   |   |   |   |
| Alternate 4 (more solar) adds nothing to the Fund's measure, because the Standard limits solar credit to 5% of baseline cost and the array in the base bid already passes that. |   |   |   |   |
| The October figure of 20.9% used the wrong baseline building and four inputs that the Standard does not support. See Bridge. |   |   |   |   |
| Assumptions and open points |   |   |   |   |
| 1. The whole building takes the outpatient healthcare factor (Guide, Appendix A, 90% rule). The pharmacy, community room and administration areas are treated as part of the clinic. |   |   |   |   |
| 2. Demand-controlled ventilation earns credit only where the Standard does not already require it. Dilworth Mechanical should confirm that the energy recovery units meet the exception. |   |   |   |   |
| 3. The control assumptions behind run P-16 are not stated in the delivered files. They are to be restated in the confirming simulation. |   |   |   |   |
| 4. The confirming simulation required before the first disbursement (Guide s.5.3(d)) is to be commissioned. Its cost is not included here. |   |   |   |   |
| 5. Baseline water heating is gas in every run held. The Standard appears to call for electric in a clinic. That would raise the result by about 0.8 points, so it is left out here and shown only on Sensitivity. |   |   |   |   |
| 6. Costs use the rate schedules in effect now. The building opens later, so the figures compare designs and do not forecast bills. |   |   |   |   |
| Sheets |   |   |   |   |
| Inputs | Guide factors, tiers, prices and the accept flags |   |   |   |
| Rates | Utility schedules and holidays |   |   |   |
| Envelope | Window take-off, product U-factor and SHGC, wall U-factor |   |   |   |
| Runs | Which simulation runs conform |   |   |   |
| RunCosts | Annual cost of every run |   |   |   |
| Adjustments | Corrections and alternates by interpolation |   |   |   |
| Results | The Guide calculation, step by step |   |   |   |
| Alternates | Each alternate and all 32 combinations |   |   |   |
| Bridge | From 20.9% to this result |   |   |   |
| Sensitivity | Effect of shortfalls and other readings |   |   |   |
| FormEP3 | Source of every figure on the form |   |   |   |
| Checks | Reconciliation to the TSBA report |   |   |   |
| EndUse, Bill\_G, Bill\_E, Hourly | Source data and bill calculations |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = value typed from a source document. Black = formula. Change the accept flags in column E of the alternates table to test another package; every sheet follows. |   |   |   |   |   |
| Item | Value | Unit | Source |   | Note |
| Gross conditioned floor area | 46800 | sf | TSBA report s.2; run log header |   | 195 ft x 120 ft x 2 floors. Whole building conditioned. |
| Building performance factor (BPF) | 0.63 |   | Guide, Appendix A |   | Healthcare, outpatient; zone 3A (Mecklenburg County). |
| On-site renewable credit allowed, share of BBP | 0.05 |   | 90.1-2019 s.4.2.1.1, applied by Guide s.4.1 |   | Any saving above 5% of BBP is added back to PCI. |
| kBtu per kWh | 3.412 | kBtu | Guide s.5.5 |   |   |
| kBtu per therm | 100 | kBtu | Guide s.5.5 |   |   |
| Unmet load hours allowed in any run | 300 | hours | 90.1-2019 App. G, G3.1.2.3 |   | Heating plus cooling. |
| Baseline vertical fenestration, outpatient healthcare | 0.21 | of gross wall | 90.1-2019 Table G3.1.1-1 |   | Fixed for this building type. The "same as proposed, up to 40%" rule is only for types that are not listed. |
| Baseline system number | 6 |   | 90.1-2019 Tables G3.1.1-3 and G3.1.1-4 |   | Nonresidential, 5 floors or fewer, 25,000 to 150,000 sf, zones 0 to 3A: packaged VAV with parallel fan-powered boxes and electric resistance reheat. |
| Set aside for energy alternates | 230000 |   | L. Sorensen, 16 Nov 2026; L. White, 12 Nov 2026 |   |   |
| Performance tiers (Guide s.2.1) |   |   |   |   |   |
| Tier | Improvement at least | Award | Source |   |   |
| No tier | 0 | 0 | Guide s.2.1, s.2.3 |   |   |
| Tier 1 | 0.1 | 150000 | Guide s.2.1, s.2.3 |   |   |
| Tier 2 | 0.2 | 425000 | Guide s.2.1, s.2.3 |   |   |
| Tier 3 | 0.3 | 800000 | Guide s.2.1, s.2.3 |   |   |
| Construction alternates (Piedmont Crossing Builders, 6 November 2026; prices hold to 18 December 2026) |   |   |   |   |   |
| Alternate | Price, all-in | Run | Scope | Accept? 1 = yes | Use in this calculation |
| 1. Triple insulating glass | 142000 | P-11 | GL-1 replaced in CW, SF and FW. Doors stay GL-1T. | 0 | P-11 was entered at center-of-glass values. Effect recalculated on Envelope and Adjustments. |
| 2. Energy recovery upgrade | 58000 | P-12 | 76% wheels in DOAS-1 and DOAS-2 in place of 50% cores. | 1 | With Alternate 3, simulated together as P-22. |
| 3. Demand-controlled ventilation | 36000 | P-13 | CO2 control in non-clinical zones. | 1 | With Alternate 2, simulated together as P-22. |
| 4. Additional photovoltaic array, 40 kWdc | 118000 | PV file | Array becomes 130 kWdc. | 0 | Adds nothing to the improvement: the 5% credit is already used by the 90 kWdc array. |
| 5. Right-size plant and fans, 55 F setback | -21000 | P-15 | Deduct. | 0 | Leave at 0. P-15 has 468 unmet hours, over the 300 limit, so the Fund disregards it (Guide s.7.3). It is not included in any result. |
| 6. Networked lighting controls | 64000 | P-16 | Luminaire-level control throughout. | 1 | Effect added separately (Guide s.5.3(c)). |
| Total of accepted alternates | 158000 |   |   |   |   |
| Returned to contingency | 72000 |   |   |   |   |
| Figures previously reported (TSBA report, 9 October 2026; letter of inquiry, 14 October 2026) |   |   |   |   |   |
| TSBA baseline energy cost | 80843 |   | TSBA report s.1, s.6 |   |   |
| TSBA proposed energy cost, with PV | 48094 |   | TSBA report s.1, s.6 |   |   |
| TSBA proposed energy cost, without PV | 58605 |   | TSBA report s.1, s.6 |   |   |
| TSBA unregulated baseline cost | 26713 |   | TSBA report s.1, s.6 |   |   |
| TSBA improvement, also given to the Fund | 0.209 |   | TSBA report s.1, s.6 |   |   |

**Sheet: Rates**

| Rate schedules in effect at the site |   |   |   |
|---|---|---|---|
| Catawba Crescent EMC Schedule MGS-T, effective 1 July 2026. Metrolina Gas Company Rate 205, effective 1 August 2026. Sales tax excluded (Guide s.5.1). |   |   |   |
| Electricity, MGS-T | June to September | October to May | Note |
| Basic facilities charge, per month | 96 | 96 |   |
| On-peak energy, per kWh | 0.0914 | 0.0832 |   |
| Off-peak energy, per kWh | 0.0567 | 0.0567 |   |
| On-peak demand, per kW | 12.1 | 8.6 | Highest one-hour on-peak demand in the calendar month |
| Maximum demand, per kW | 3.15 | 3.15 | Highest one-hour demand at any time in the calendar month |
| Credit for surplus generation, per kWh | 0.031 | 0.031 | Load netted hour by hour; surplus is not carried forward |
| On-peak start, hour beginning | 13 | 6 | June to September 1 to 7 p.m.; October to May 6 a.m. to noon. Monday to Friday. |
| On-peak end, before hour | 19 | 12 |   |
| Gas, Rate 205 | All months |   |   |
| Customer charge, per month | 32 |   |   |
| First block, therms per month | 400 |   |   |
| First block, per therm | 1.4125 |   |   |
| Over first block, per therm | 1.236 |   |   |
| Holidays, all hours off-peak | Date observed |   | Note |
| New Year's Day | 2026-01-01 |   |   |
| Memorial Day | 2026-05-25 |   |   |
| Independence Day | 2026-07-03 |   | 4 July 2026 is a Saturday, so it is observed on Friday 3 July. |
| Labor Day | 2026-09-07 |   |   |
| Thanksgiving Day | 2026-11-26 |   |   |
| Christmas Day | 2026-12-25 |   |   |
| Guide, Appendix B requires the rate schedules to be attached to Form EP-3 (file: Utility\_rate\_schedules\_Eastway.pdf). |   |   |   |

**Sheet: Envelope**

| Envelope inputs: what the drawings and submittals support |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fenestration from sheet A-601, framing tables from submittal 08 44 13-002, wall types from sheet A-501. The model must use the whole-product U-factor and SHGC (glass with frame), not center of glass. |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark | Framing | Elevation | Quantity | Width, ft | Height, ft | Spandrel per unit, sf | Glazed area, sf | Drawn U | Drawn SHGC | Alt 1 U | Alt 1 SHGC | Alt 1 glass? |
| CW-1 | CW | South | 1 | 24 | 26 | 84 | 540 | 0.41 | 0.25 | 0.31 | 0.22 | Yes |
| CW-2 | CW | South | 1 | 10 | 26 | 35 | 225 | 0.41 | 0.25 | 0.31 | 0.22 | Yes |
| CW-3 | CW | West | 1 | 20 | 13 | 0 | 260 | 0.41 | 0.25 | 0.31 | 0.22 | Yes |
| CW-4 | CW | West | 1 | 9 | 13 | 0 | 117 | 0.41 | 0.25 | 0.31 | 0.22 | Yes |
| SF-1 | SF | South | 8 | 12 | 8 | 0 | 768 | 0.46 | 0.24 | 0.37 | 0.21 | Yes |
| SF-2W | SF | West | 6 | 10 | 8 | 0 | 480 | 0.46 | 0.24 | 0.37 | 0.21 | Yes |
| SF-2E | SF | East | 4 | 10 | 8 | 0 | 320 | 0.46 | 0.24 | 0.37 | 0.21 | Yes |
| SF-3 | SF | North | 4 | 9 | 8 | 0 | 288 | 0.46 | 0.24 | 0.37 | 0.21 | Yes |
| FW-1S | FW | South | 24 | 5 | 7 | 0 | 840 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-1W | FW | West | 14 | 5 | 7 | 0 | 490 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-1N | FW | North | 20 | 5 | 7 | 0 | 700 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-1E | FW | East | 12 | 5 | 7 | 0 | 420 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-2S | FW | South | 4 | 6 | 7 | 0 | 168 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-2N | FW | North | 8 | 6 | 7 | 0 | 336 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-3W | FW | West | 8 | 4 | 6 | 0 | 192 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-3N | FW | North | 16 | 4 | 6 | 0 | 384 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| FW-3E | FW | East | 10 | 4 | 6 | 0 | 240 | 0.41 | 0.23 | 0.32 | 0.2 | Yes |
| AD-1 | AD | South | 2 | 6 | 8 | 0 | 96 | 0.77 | 0.18 | 0.77 | 0.18 | No |
| AD-2W | AD | West | 1 | 3.5 | 8 | 0 | 28 | 0.77 | 0.18 | 0.77 | 0.18 | No |
| AD-2E | AD | East | 1 | 3.5 | 8 | 0 | 28 | 0.77 | 0.18 | 0.77 | 0.18 | No |
| Total |   |   |   |   |   | 119 | 6920 | 0.4313 | 0.2349 | 0.3416 | 0.2055 |   |
| Area-weighted product values are in row 25. Spandrel (GL-3) is opaque and is left out of the fenestration area. |   |   |   |   |   |   |   |   |   |   |   |   |
| Glass | Drawn GL-1 | Alternate 1 | TSBA input |   |   |   |   |   |   |   |   |   |
| U-factor | 0.29 | 0.17 | 0.29 | Center of glass, Yadkin submittal 08 80 00-003. TSBA used these as if they were whole-product values. |   |   |   |   |   |   |   |   |
| SHGC | 0.28 | 0.25 | 0.28 |   |   |   |   |   |   |   |   |   |
| Glass U | CW | SF | FW | AD |   | U-factor of product, by glass U-factor (Tarheel 08 44 13-002) |   |   |   |   |   |   |
| 0.32 | 0.44 | 0.49 | 0.43 | 0.79 |   |   |   |   |   |   |   |   |
| 0.29 | 0.41 | 0.46 | 0.41 | 0.77 |   |   |   |   |   |   |   |   |
| 0.26 | 0.39 | 0.44 | 0.39 | 0.75 |   |   |   |   |   |   |   |   |
| 0.24 | 0.37 | 0.43 | 0.37 | 0.74 |   |   |   |   |   |   |   |   |
| 0.2 | 0.34 | 0.39 | 0.34 | 0.72 |   |   |   |   |   |   |   |   |
| 0.17 | 0.31 | 0.37 | 0.32 | 0.7 |   |   |   |   |   |   |   |   |
| Glass SHGC | CW | SF | FW | AD |   | SHGC of product, by glass SHGC (Tarheel 08 44 13-002) |   |   |   |   |   |   |
| 0.35 | 0.31 | 0.3 | 0.29 | 0.22 |   |   |   |   |   |   |   |   |
| 0.28 | 0.25 | 0.24 | 0.23 | 0.18 |   |   |   |   |   |   |   |   |
| 0.25 | 0.22 | 0.21 | 0.2 | 0.16 |   |   |   |   |   |   |   |   |
| 0.21 | 0.19 | 0.18 | 0.17 | 0.14 |   |   |   |   |   |   |   |   |
| Window-to-wall ratio and distribution |   |   |   |   |   |   |   |   |   |   |   |   |
| Elevation | Gross wall, sf | Glazed, sf | % of gross | Share of glazing |   |   |   |   |   |   |   |   |
| South | 5655 | 2637 | 0.4663 | 0.3811 |   |   |   |   |   |   |   |   |
| West | 3480 | 1567 | 0.4503 | 0.2264 |   |   |   |   |   |   |   |   |
| North | 5655 | 1708 | 0.302 | 0.2468 |   |   |   |   |   |   |   |   |
| East | 3480 | 1008 | 0.2897 | 0.1457 |   |   |   |   |   |   |   |   |
| Total | 18270 | 6920 | 0.3788 | 1 |   |   |   |   |   |   |   |   |
| Opaque exterior wall: steel studs short-circuit the cavity batt |   |   |   |   |   |   |   |   |   |   |   |   |
| Type | Net area, sf | Batt R | Board R, continuous | TSBA U | U, batt + studs only | U with board | Table U used |   |   |   |   |   |
| EW-1 | 8120 | 19 | 10 | 0.032 | 0.109 | 0.0522 | 0.052 |   |   |   |   |   |
| EW-2 | 3111 | 19 | 7.5 | 0.035 | 0.109 | 0.06 | 0.06 |   |   |   |   |   |
| Area-weighted | 11231 |   |   | 0.0328 | 0.109 | 0.0543 | 0.0542 |   |   |   |   |   |
| Column F and H: 90.1-2019 Normative Appendix A, steel-framed wall table (A3.3.3.1), 6 in. studs at 16 in. o.c., R-19 cavity. Column G recomputes column H from 1/(1/0.109 + R board) as a check. |   |   |   |   |   |   |   |   |   |   |   |   |
| TSBA added the full R-19 to the board and ignored the studs (U-0.033). The stud wall performs at about U-0.054. |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-1 spandrel (119 sf) has no rated U-factor in the submittals. It is left out here, as it was in the simulation, and tested on the Sensitivity sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | 0 | Gross wall less glazing, spandrel and net wall. Should be 0. |   |   |   |   |   |   |   |   |   |   |
| SP-1 sf | 119 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Runs**

| Simulation runs held, and whether each can be used |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the TSBA run log (26-031). The Fund tests every run for conformity with Appendix G and disregards one that fails (Guide s.7.3). |   |   |   |   |   |   |   |   |   |   |
| Run | Model | Description | Glazing, % of gross wall | System no. | Run date | Unmet heating h | Unmet cooling h | Unmet total h | Conforms? | Use in this calculation |
| B1-000 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.379 | 5 | 2026-09-22 | 246 | 53 | 299 | No | Not used. Gas reheat (System 5) is for colder zones, and 37.9% glazing is not the Table G3.1.1-1 value. |
| B1-090 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.379 | 5 | 2026-09-22 | 255 | 52 | 307 | No | Not used. Gas reheat (System 5) is for colder zones, and 37.9% glazing is not the Table G3.1.1-1 value. |
| B1-180 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.379 | 5 | 2026-09-22 | 249 | 11 | 260 | No | Not used. Gas reheat (System 5) is for colder zones, and 37.9% glazing is not the Table G3.1.1-1 value. |
| B1-270 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.379 | 5 | 2026-09-22 | 229 | 10 | 239 | No | Not used. Gas reheat (System 5) is for colder zones, and 37.9% glazing is not the Table G3.1.1-1 value. |
| B2-000 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.379 | 6 | 2026-03-12 | 246 | 53 | 299 | No | Not used. Correct system, but glazing is 37.9% where the Standard fixes 21%. |
| B2-090 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.379 | 6 | 2026-03-12 | 255 | 52 | 307 | No | Not used. Correct system, but glazing is 37.9% where the Standard fixes 21%. |
| B2-180 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.379 | 6 | 2026-03-12 | 249 | 11 | 260 | No | Not used. Correct system, but glazing is 37.9% where the Standard fixes 21%. |
| B2-270 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.379 | 6 | 2026-03-12 | 229 | 10 | 239 | No | Not used. Correct system, but glazing is 37.9% where the Standard fixes 21%. |
| B3-000 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.21 | 5 | 2026-03-13 | 136 | 2 | 138 | No | Not used. Correct glazing, wrong system. |
| B3-090 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.21 | 5 | 2026-03-13 | 142 | 2 | 144 | No | Not used. Correct glazing, wrong system. |
| B3-180 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.21 | 5 | 2026-03-13 | 140 | 1 | 141 | No | Not used. Correct glazing, wrong system. |
| B3-270 | Baseline | Packaged VAV with reheat; hot-water reheat, natural-gas boiler | 0.21 | 5 | 2026-03-13 | 137 | 1 | 138 | No | Not used. Correct glazing, wrong system. |
| B4-000 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.21 | 6 | 2026-03-14 | 136 | 2 | 138 | Yes | BASELINE. System 6, electric resistance reheat, 21% glazing, average of four rotations. Run in March 2026; the log confirms that its ventilation, schedules and set points match P-00 and its envelope matches the other B runs. |
| B4-090 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.21 | 6 | 2026-03-14 | 142 | 2 | 144 | Yes | BASELINE. System 6, electric resistance reheat, 21% glazing, average of four rotations. Run in March 2026; the log confirms that its ventilation, schedules and set points match P-00 and its envelope matches the other B runs. |
| B4-180 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.21 | 6 | 2026-03-14 | 140 | 1 | 141 | Yes | BASELINE. System 6, electric resistance reheat, 21% glazing, average of four rotations. Run in March 2026; the log confirms that its ventilation, schedules and set points match P-00 and its envelope matches the other B runs. |
| B4-270 | Baseline | Packaged VAV; parallel fan-powered boxes, electric resistance reheat | 0.21 | 6 | 2026-03-14 | 137 | 1 | 138 | Yes | BASELINE. System 6, electric resistance reheat, 21% glazing, average of four rotations. Run in March 2026; the log confirms that its ventilation, schedules and set points match P-00 and its envelope matches the other B runs. |
| P-00 | Proposed | Proposed design, 60% CD set | 0.379 | n/a | 2026-09-23 | 41 | 9 | 50 | Yes | Starting point for the proposed design. Corrected on Adjustments. |
| P-01 | Proposed | P-00 with vertical glazing U-0.45 in place of U-0.29 (SHGC held) | 0.379 | n/a | 2026-09-23 | 100 | 22 | 122 | Yes | Interpolation end point for glazing U-factor (0.29 to 0.45). |
| P-02 | Proposed | P-00 with vertical glazing SHGC 0.20 in place of 0.28 (U held) | 0.379 | n/a | 2026-09-23 | 44 | 2 | 46 | Yes | Interpolation end point for glazing SHGC (0.28 to 0.20). |
| P-03 | Proposed | P-00 with opaque wall U-0.064 in place of U-0.033 | 0.379 | n/a | 2026-09-23 | 51 | 12 | 63 | Yes | Interpolation end point for wall U-factor (0.033 to 0.064). |
| P-04 | Proposed | P-00 with receptacle, medical and process at 1.10 W/sf peak in place of 0.93 | 0.379 | n/a | 2026-09-23 | 34 | 13 | 47 | Yes | Receptacle, medical and process load at 1.10 W/sf, equal to the baseline. Full effect used. |
| P-11 | Proposed | P-00 plus Alternate 1: triple insulating glass, entered at U-0.17 / SHGC 0.25 | 0.379 | n/a | 2026-09-24 | 5 | 3 | 8 | No (glass input) | Not used. Alternate 1 entered at center-of-glass values; recalculated from P-01 and P-02. |
| P-12 | Proposed | P-00 plus Alternate 2: DOAS energy recovery wheel, 76% in place of 50% | 0.379 | n/a | 2026-09-24 | 41 | 9 | 50 | Yes | Alternate 2 on its own. |
| P-13 | Proposed | P-00 plus Alternate 3: demand-controlled ventilation, non-clinical zones | 0.379 | n/a | 2026-09-24 | 41 | 9 | 50 | Yes | Alternate 3 on its own. |
| P-15 | Proposed | P-00 plus Alternate 5: right-sized plant and fans, 55 F night setback | 0.379 | n/a | 2026-09-24 | 330 | 138 | 468 | No | Not used. Unmet hours exceed 300. |
| P-16 | Proposed | P-00 plus Alternate 6: networked lighting controls | 0.379 | n/a | 2026-09-24 | 41 | 8 | 49 | Yes | Alternate 6. |
| P-21 | Proposed | P-00 plus Alternates 1 and 2 | 0.379 | n/a | 2026-09-25 | 5 | 3 | 8 | No (glass input) | Not used. Contains the P-11 glass values. |
| P-22 | Proposed | P-00 plus Alternates 2 and 3 | 0.379 | n/a | 2026-09-25 | 41 | 9 | 50 | Yes | Alternates 2 and 3 together. Used where both are accepted. |
| P-23 | Proposed | P-00 plus Alternates 1, 2, 3 and 6 | 0.379 | n/a | 2026-09-25 | 5 | 3 | 8 | No (glass input) | Not used in results (contains the P-11 glass values). Used on Checks to test adding effects. |
| P-00, P-01 to P-03, P-12, P-13, P-16 and P-22 carry receptacle loads of 0.93 W/sf and the uncorrected envelope. They conform only as the source of differences; the design itself is corrected by the four adjustments allowed by Guide s.5.3. |   |   |   |   |   |   |   |   |   |   |

**Sheet: RunCosts**

| Annual energy and cost of every run |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Electricity bill from Bill\_E, gas bill from Bill\_G, quantities from EndUse. Same rate schedules for every run (Guide s.5.1). |   |   |   |   |   |   |   |   |
| Run | Electricity before PV, kWh | Gas, therms | Electricity bill, no PV | Gas bill | Energy cost, no PV | Electricity bill, net of 90 kWdc | Energy cost, net of 90 kWdc | Saving from PV |
| B1-000 | 592484 | 9645 | 67693.4 | 13023.6 | 80717 |   |   |   |
| B1-090 | 593939 | 9801 | 67815 | 13210.7 | 81025.7 |   |   |   |
| B1-180 | 590270 | 9739 | 67402.2 | 13136.2 | 80538.4 |   |   |   |
| B1-270 | 594972 | 9703 | 68005.5 | 13085.6 | 81091.1 |   |   |   |
| B2-000 | 761663 | 960 | 90196.2 | 1740 | 91936.2 |   |   |   |
| B2-090 | 765953 | 960 | 90451.4 | 1740 | 92191.4 |   |   |   |
| B2-180 | 761186 | 960 | 90049.1 | 1740 | 91789.1 |   |   |   |
| B2-270 | 765057 | 960 | 90514.6 | 1740 | 92254.6 |   |   |   |
| B3-000 | 580766 | 8471 | 66004.8 | 11556.8 | 77561.7 |   |   |   |
| B3-090 | 582189 | 8617 | 66193.8 | 11736.7 | 77930.5 |   |   |   |
| B3-180 | 579782 | 8554 | 65834.2 | 11656.9 | 77491.1 |   |   |   |
| B3-270 | 581853 | 8468 | 66102.4 | 11546.7 | 77649.1 |   |   |   |
| B4-000 | 725606 | 960 | 86929.5 | 1740 | 88669.5 |   |   |   |
| B4-090 | 729632 | 960 | 87242.6 | 1740 | 88982.6 |   |   |   |
| B4-180 | 726101 | 960 | 86880.4 | 1740 | 88620.4 |   |   |   |
| B4-270 | 726532 | 960 | 86966.7 | 1740 | 88706.7 |   |   |   |
| P-00 | 468669 | 3815 | 52930.8 | 5673.85 | 58604.7 | 42420.1 | 48093.9 | 10510.7 |
| P-01 | 467707 | 4682 | 52936.8 | 6788.17 | 59724.9 | 42455 | 49243.2 | 10481.8 |
| P-02 | 462763 | 3980 | 52131.1 | 5891.03 | 58022.1 | 41881 | 47772.1 | 10250 |
| P-03 | 468333 | 4087 | 52926.3 | 6025.57 | 58951.9 | 42428.8 | 48454.4 | 10497.5 |
| P-04 | 511765 | 3737 | 57052.8 | 5572.14 | 62625 | 46321.2 | 51893.3 | 10731.7 |
| P-11 | 467769 | 3286 | 52701.4 | 4992.82 | 57694.2 | 42324.3 | 47317.1 | 10377.1 |
| P-12 | 461847 | 2887 | 51383.3 | 4456.95 | 55840.3 | 41095.4 | 45552.3 | 10288 |
| P-13 | 449267 | 3495 | 50379.9 | 5244.79 | 55624.7 | 39938.6 | 45183.4 | 10441.4 |
| P-15 | 455232 | 3652 | 51568.6 | 5469.2 | 57037.8 | 41176.5 | 46645.7 | 10392.1 |
| P-16 | 449377 | 3840 | 50686.6 | 5708.98 | 56395.6 | 40385.3 | 46094.2 | 10301.3 |
| P-21 | 460863 | 2352 | 51144.8 | 3709.03 | 54853.8 | 41024.7 | 44733.7 | 10120.2 |
| P-22 | 443543 | 2720 | 49082 | 4224.41 | 53306.4 | 38847 | 43071.4 | 10235 |
| P-23 | 423229 | 2207 | 46661.8 | 3505.62 | 50167.5 | 36781.3 | 40286.9 | 9880.56 |
| P-00, 130 kWdc |   |   |   |   |   | 38484.6 | 44158.4 |   |
| Baseline cases, average of four rotations (Appendix G, Table G3.1 no. 5) |   |   |   |   |   |   |   |   |
| Baseline case | Electricity, kWh | Gas, therms | Electricity bill | Gas bill | BBP, \$ | Average rate, \$/kWh | Unregulated kWh | BBUEC, \$ |
| B1 | 592916 | 9722 | 67729 | 13114 | 80843 | 0.1142 | 233853 | 26713.1 |
| B2 | 763465 | 960 | 90302.8 | 1740 | 92042.8 | 0.1183 | 233853 | 27660.2 |
| B3 | 581148 | 8527.5 | 66033.8 | 11624.3 | 77658.1 | 0.1136 | 233853 | 26571.9 |
| B4 (used) | 726968 | 960 | 87004.8 | 1740 | 88744.8 | 0.1197 | 233853 | 27987.9 |
| Unregulated cost = annual unregulated energy x average annual rate for the source (Guide s.5.2). All receptacle, medical and process energy is electric. |   |   |   |   |   |   |   |   |

**Sheet: Adjustments**

| Adjustments to the delivered simulations (Guide s.5.3) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each effect is the difference between two simulated runs, taken in proportion by straight line. "No PV" drives the improvement; "net of PV" drives PBP and the utility saving. |   |   |   |   |   |   |   |   |   |
| Adjustment | Value in P-00 | Value in other run | Design value | Fraction applied | Effect on cost, no PV (PBPnre) | Effect on cost, net of PV (PBP) | Effect on electricity, kWh | Effect on gas, therms | Runs used and reason |
| Corrections to the design as drawn (apply whatever alternates are accepted) |   |   |   |   |   |   |   |   |   |
| 1. Glazing U-factor, whole product | 0.29 | 0.45 | 0.4313 | 0.8832 | 989.476 | 1015.03 | -849.674 | 765.766 | P-00 to P-01. TSBA entered center of glass. Frames from submittal 08 44 13-002. |
| 2. Glazing SHGC, whole product | 0.28 | 0.2 | 0.2349 | 0.5639 | -328.542 | -181.514 | -3330.66 | 93.0509 | P-00 to P-02. Same reason. Lowers cooling cost. |
| 3. Opaque wall U-factor, steel studs | 0.033 | 0.064 | 0.0542 | 0.6844 | 237.621 | 246.686 | -229.954 | 186.153 | P-00 to P-03. Stud bridging ignored in TSBA input. |
| 4. Receptacle, medical and process load | 0.93 | 1.1 | 1.1 | 1 | 4020.32 | 3799.37 | 43096 | -78 | P-00 to P-04, full effect. Appendix G requires the same load in both models; the 15% reduction was an assumption. |
| Total corrections, design as drawn |   |   |   |   | 4918.88 | 4879.57 | 38685.7 | 966.971 |   |
| Effect of the alternates |   |   |   |   |   |   |   |   |   |
| Alt 1a. Glazing U-factor, drawn to Alternate 1 | 0.29 | 0.45 | 0.3416 | -0.5605 | -627.873 | -644.091 | 539.161 | -485.918 | P-00 to P-01 line, from the drawn product value to the Alternate 1 product value. Doors unchanged. |
| Alt 1b. Glazing SHGC, drawn to Alternate 1 | 0.28 | 0.2 | 0.2055 | 0.3668 | -213.668 | -118.048 | -2166.1 | 60.5159 | P-00 to P-02 line, same method. |
| Alt 2 alone |   |   |   | 1 | -2764.39 | -2541.63 | -6822 | -928 | P-12 less P-00. |
| Alt 3 alone |   |   |   | 1 | -2979.92 | -2910.55 | -19402 | -320 | P-13 less P-00. |
| Alts 2 and 3 together |   |   |   | 1 | -5298.29 | -5022.54 | -25126 | -1095 | P-22 less P-00. The combination was simulated, so this result governs (Guide s.5.3(c)). |
| Alt 6 |   |   |   | 1 | -2209.08 | -1999.7 | -19292 | 25 | P-16 less P-00. Added to the others (Guide s.5.3(c)). |
| Alt 4, 40 kWdc added to the array |   |   |   |   | 0 | -3935.52 | 0 | 0 | PV file. Changes PBP only; no effect on cost before PV. |
| Effect of the accepted alternates (follows the flags on Inputs) |   |   |   |   |   |   |   |   |   |
| Total, accepted alternates |   |   |   |   | -7507.37 | -7022.23 | -44418 | -1070 |   |

**Sheet: Results**

| Result for the design as drawn and the design recommended |   |   |   |   |
|---|---|---|---|---|
| Guide s.4 and s.5; 90.1-2019 s.4.2.1.1. |   |   |   |   |
| Step | As drawn | Recommended | TSBA method, recomputed | How it is worked out |
| Baseline |   |   |   |   |
| Baseline energy cost, BBP | 88744.8 | 88744.8 | 80843 | Average of four rotations. B4 in columns B and C; B1 in column D. |
| Of which unregulated, BBUEC | 27987.9 | 27987.9 | 26713.1 | Unregulated kWh x average rate (Guide s.5.2). |
| Of which regulated, BBREC | 60756.9 | 60756.9 | 54129.9 | BBP - BBUEC. |
| Cost of a building that just meets the Standard | 66264.8 | 66264.8 | 60815 | BBUEC + BPF x BBREC. This is PCIt x BBP. |
| PCI target, PCIt | 0.7467 | 0.7467 | 0.7523 |   |
| Proposed design |   |   |   |   |
| Run P-00, no PV | 58604.7 | 58604.7 | 58604.7 |   |
| Corrections to the design as drawn | 4918.88 | 4918.88 | 0 | Adjustments, row 10. |
| Accepted alternates | 0 | -7507.37 | 0 | Adjustments, row 22. |
| Energy cost without on-site generation, PBPnre | 63523.5 | 56016.2 | 58604.7 |   |
| Run P-00, net of 90 kWdc PV | 48093.9 | 48093.9 | 48093.9 |   |
| Corrections, net of PV | 4879.57 | 4879.57 | 0 |   |
| Accepted alternates, net of PV | 0 | -7022.23 | 0 |   |
| Energy cost with on-site generation, PBP | 52973.5 | 45951.3 | 48093.9 |   |
| On-site generation |   |   |   |   |
| Cost saved by PV | 10550 | 10064.9 | 10510.7 | PBPnre - PBP. |
| As a share of BBP | 0.1189 | 0.1134 | 0.13 |   |
| Share over the 5% allowance, not credited | 0.0689 | 0.0634 | 0 | 90.1-2019 s.4.2.1.1. TSBA took no account of the limit. |
| PV saving credited, \$ | 4437.24 | 4437.24 | 10510.7 |   |
| Performance cost index |   |   |   |   |
| PCI = PBP / BBP, before the renewable limit | 0.5969 | 0.5178 | 0.5949 |   |
| PCI with on-site generation as s.4.2.1.1 allows | 0.6658 | 0.5812 | 0.5949 | PCI + (PBPnre - PBP)/BBP - 0.05 where that share is over 5%. |
| Improvement beyond the Standard, unrounded | 0.1083 | 0.2216 | 0.2092 | (PCIt - PCI) / PCIt (Guide s.4.1). |
| Improvement beyond the Standard, as stated | 0.108 | 0.222 | 0.209 | One decimal place. The tier is tested on the unrounded figure (Guide s.2.2). |
| Tier reached | Tier 1 | Tier 2 | Tier 2 | Column D shows what the TSBA method gives. It is not a valid result. |
| Performance award at that tier | 150000 | 425000 | 425000 |   |
| Margin over the tier threshold, points | 0.833 | 2.1624 | 0.9176 |   |
| Margin in annual energy cost, \$ | 551.993 | 1432.89 | 558.038 | Increase in PBPnre that would bring the design down to the threshold. |
| Annual savings |   |   |   |   |
| Saving against the baseline, \$ | 35771.3 | 42793.5 | 32749.1 | BBP - PBP. |
| Saving against the baseline, % | 0.4031 | 0.4822 | 0.4051 |   |
| Saving against a building that just meets the Standard, \$  (PRO FORMA LINE 34) | 13291.3 | 20313.5 | 12721 | Cost at the target - PBP. All PV output counts here, because it lowers the bills whether or not the Fund credits it. |
| Of which PV output that the Fund does not credit | 6112.79 | 5627.65 | 0 |   |
| Annual energy (Guide s.5.5) |   |   |   |   |
| Baseline electricity, kWh | 726968 | 726968 | 592916 |   |
| Baseline gas, therms | 960 | 960 | 9722 |   |
| Baseline site EUI before PV, kBtu/sf | 55.0516 | 55.0516 | 64.0006 |   |
| Proposed electricity before PV, kWh | 507355 | 462937 | 468669 | P-00 with the same proportional adjustments. |
| Proposed gas, therms | 4781.97 | 3711.97 | 3815 |   |
| Proposed site EUI before PV, kBtu/sf | 47.2071 | 41.6824 | 42.3205 |   |
| On-site generation, kWh | 125282 | 125282 | 125282 | Sum of hourly PV output, before any surplus. |
| Alternates |   |   |   |   |
| Price of accepted alternates | 0 | 158000 | 0 |   |
| Returned to contingency from the \$230,000 | 230000 | 72000 |   |   |

**Sheet: Alternates**

| How the alternates compare |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All results include the four corrections and the 90 kWdc array in the base bid. Improvement is by the Guide, with the 5% limit on renewable credit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Each alternate on its own, added to the design as drawn |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Alternate |   |   |   | Price | TSBA: points claimed | PBPnre | PBP | Improvement | Points gained | Utility saving per year | Simple payback, years | Recommend |
| 1 | Triple insulating glass |   |   |   | 142000 | 1.3 | 62682 | 52211.4 | 0.121 | 1.27 | 762.139 | 186.318 | Reject |
| 2 | Energy recovery upgrade |   |   |   | 58000 | 4.2 | 60759.1 | 50431.9 | 0.15 | 4.1717 | 2541.63 | 22.82 | Accept |
| 3 | Demand-controlled ventilation |   |   |   | 36000 | 4.8 | 60543.6 | 50063 | 0.1533 | 4.497 | 2910.55 | 12.3688 | Accept |
| 4 | Additional photovoltaic array, 40 kWdc |   |   |   | 118000 | 6.5 | 63523.5 | 49038 | 0.1083 | 0 | 3935.52 | 29.9833 | Reject |
| 5 | Right-size plant and fans, 55 F setback |   |   |   | -21000 | 2.4 | run disregarded |   |   |   |   |   | Reject |
| 6 | Networked lighting controls |   |   |   | 64000 | 3.3 | 61314.5 | 50973.8 | 0.1417 | 3.3337 | 1999.7 | 32.0049 | Accept |
| Alternate 5: 468 unmet hours in run P-15, against 300 allowed. The 55 F setback is also a schedule change that Appendix G does not credit, and the contractor would have to reprice it with Alternate 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Every combination of Alternates 1, 2, 3, 4 and 6, in order of price |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alt 1 | Alt 2 | Alt 3 | Alt 4 | Alt 6 | Price | Within \$230,000? | PBPnre | PBP | Improvement | Tier reached | Award | Award less price | Utility saving per year over as drawn |
| 0 | 0 | 0 | 0 | 0 | 0 | Yes | 63523.5 | 52973.5 | 0.1083 | Tier 1 | 150000 | 150000 | 0 |
| 0 | 0 | 1 | 0 | 0 | 36000 | Yes | 60543.6 | 50063 | 0.1533 | Tier 1 | 150000 | 114000 | 2910.55 |
| 0 | 1 | 0 | 0 | 0 | 58000 | Yes | 60759.1 | 50431.9 | 0.15 | Tier 1 | 150000 | 92000 | 2541.63 |
| 0 | 0 | 0 | 0 | 1 | 64000 | Yes | 61314.5 | 50973.8 | 0.1417 | Tier 1 | 150000 | 86000 | 1999.7 |
| 0 | 1 | 1 | 0 | 0 | 94000 | Yes | 58225.2 | 47951 | 0.1883 | Tier 1 | 150000 | 56000 | 5022.54 |
| 0 | 0 | 1 | 0 | 1 | 100000 | Yes | 58334.5 | 48063.3 | 0.1866 | Tier 1 | 150000 | 50000 | 4910.25 |
| 0 | 0 | 0 | 1 | 0 | 118000 | Yes | 63523.5 | 49038 | 0.1083 | Tier 1 | 150000 | 32000 | 3935.52 |
| 0 | 1 | 0 | 0 | 1 | 122000 | Yes | 58550.1 | 48432.2 | 0.1834 | Tier 1 | 150000 | 28000 | 4541.33 |
| 1 | 0 | 0 | 0 | 0 | 142000 | Yes | 62682 | 52211.4 | 0.121 | Tier 1 | 150000 | 8000 | 762.139 |
| 0 | 0 | 1 | 1 | 0 | 154000 | Yes | 60543.6 | 46127.4 | 0.1533 | Tier 1 | 150000 | -4000 | 6846.07 |
| 0 | 1 | 1 | 0 | 1 | 158000 | Yes | 56016.2 | 45951.3 | 0.2216 | Tier 2 | 425000 | 267000 | 7022.23 |
| 0 | 1 | 0 | 1 | 0 | 176000 | Yes | 60759.1 | 46496.4 | 0.15 | Tier 1 | 150000 | -26000 | 6477.15 |
| 1 | 0 | 1 | 0 | 0 | 178000 | Yes | 59702.1 | 49300.8 | 0.166 | Tier 1 | 150000 | -28000 | 3672.69 |
| 0 | 0 | 0 | 1 | 1 | 182000 | Yes | 61314.5 | 47038.3 | 0.1417 | Tier 1 | 150000 | -32000 | 5935.22 |
| 1 | 1 | 0 | 0 | 0 | 200000 | Yes | 59917.6 | 49669.7 | 0.1627 | Tier 1 | 150000 | -50000 | 3303.77 |
| 1 | 0 | 0 | 0 | 1 | 206000 | Yes | 60472.9 | 50211.7 | 0.1544 | Tier 1 | 150000 | -56000 | 2761.84 |
| 0 | 1 | 1 | 1 | 0 | 212000 | Yes | 58225.2 | 44015.5 | 0.1883 | Tier 1 | 150000 | -62000 | 8958.06 |
| 0 | 0 | 1 | 1 | 1 | 218000 | Yes | 58334.5 | 44127.7 | 0.1866 | Tier 1 | 150000 | -68000 | 8845.77 |
| 1 | 1 | 1 | 0 | 0 | 236000 | No | 57383.7 | 47188.8 | 0.201 | Tier 2 | 425000 | 189000 | 5784.68 |
| 0 | 1 | 0 | 1 | 1 | 240000 | No | 58550.1 | 44496.7 | 0.1834 | Tier 1 | 150000 | -90000 | 8476.85 |
| 1 | 0 | 1 | 0 | 1 | 242000 | No | 57493 | 47301.1 | 0.1993 | Tier 1 | 150000 | -92000 | 5672.39 |
| 1 | 0 | 0 | 1 | 0 | 260000 | No | 62682 | 48275.9 | 0.121 | Tier 1 | 150000 | -110000 | 4697.66 |
| 1 | 1 | 0 | 0 | 1 | 264000 | No | 57708.5 | 47670 | 0.1961 | Tier 1 | 150000 | -114000 | 5303.47 |
| 0 | 1 | 1 | 1 | 1 | 276000 | No | 56016.2 | 42015.8 | 0.2216 | Tier 2 | 425000 | 149000 | 10957.8 |
| 1 | 0 | 1 | 1 | 0 | 296000 | No | 59702.1 | 45365.3 | 0.166 | Tier 1 | 150000 | -146000 | 7608.21 |
| 1 | 1 | 1 | 0 | 1 | 300000 | No | 55174.6 | 45189.1 | 0.2343 | Tier 2 | 425000 | 125000 | 7784.37 |
| 1 | 1 | 0 | 1 | 0 | 318000 | No | 59917.6 | 45734.2 | 0.1627 | Tier 1 | 150000 | -168000 | 7239.29 |
| 1 | 0 | 0 | 1 | 1 | 324000 | No | 60472.9 | 46276.2 | 0.1544 | Tier 1 | 150000 | -174000 | 6697.35 |
| 1 | 1 | 1 | 1 | 0 | 354000 | No | 57383.7 | 43253.3 | 0.201 | Tier 2 | 425000 | 71000 | 9720.2 |
| 1 | 0 | 1 | 1 | 1 | 360000 | No | 57493 | 43365.6 | 0.1993 | Tier 1 | 150000 | -210000 | 9607.91 |
| 1 | 1 | 0 | 1 | 1 | 382000 | No | 57708.5 | 43734.5 | 0.1961 | Tier 1 | 150000 | -232000 | 9238.99 |
| 1 | 1 | 1 | 1 | 1 | 418000 | No | 55174.6 | 41253.6 | 0.2343 | Tier 2 | 425000 | 7000 | 11719.9 |
| Combinations within \$230,000 that reach 20.0% |   |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Lowest price that reaches 20.0% |   |   |   |   |   |   | 158000 |   |   |   |   |   |   |
| Highest improvement with all five alternates |   |   |   |   |   |   | 0.2343 |   |   |   |   |   |   |
| Combinations at any price that reach 30.0% (Tier 3) |   |   |   |   |   |   | 0 |   |   |   |   |   |   |
| Highlighted row = package accepted on Inputs. The combinations with Alternate 1 use product values for the glass; runs P-21 and P-23 cannot stand in for them because they carry center-of-glass values. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bridge**

| From the 20.9% given to the Fund to this calculation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each row keeps the changes above it. The size of a step depends on the order in which the steps are taken; the first and last figures do not. |   |   |   |   |   |   |   |
| Step | BBP | BBUEC | PBPnre | PBP | Improvement | Change, points | Reason |
| TSBA report, 9 October 2026 | 80843 | 26713.1 | 58604.7 | 48093.9 | 0.2092 |   | Reproduced from the run files at the same rates. |
| Baseline heated by electric resistance, not gas | 92042.8 | 27660.2 | 58604.7 | 48093.9 | 0.295 | 8.5854 | Appendix G sets the baseline system by climate zone. In zone 3A it is System 6, electric, whatever fuel the design uses. (Hospitals are the exception; Eastway is an outpatient clinic.) |
| Baseline glazing at 21% of wall, not 37.9% | 88744.8 | 27987.9 | 58604.7 | 48093.9 | 0.2742 | -2.0815 | Table G3.1.1-1 fixes the figure for outpatient healthcare. |
| Credit for solar limited to 5% of baseline cost | 88744.8 | 27987.9 | 58604.7 | 48093.9 | 0.1826 | -9.1655 | 90.1-2019 s.4.2.1.1, adopted by Guide s.4.1. |
| Receptacle and medical loads equal in both models | 88744.8 | 27987.9 | 62625 | 51893.3 | 0.1219 | -6.0671 | The 15% reduction was assumed and Appendix G does not allow it. |
| Glass and frame together, not glass alone | 88744.8 | 27987.9 | 63285.9 | 52726.8 | 0.1119 | -0.9974 | Product values from the framing submittal. |
| Wall with its steel studs: DESIGN AS DRAWN | 88744.8 | 27987.9 | 63523.5 | 52973.5 | 0.1083 | -0.3586 | Appendix A steel-framed wall values. |
| Alternates accepted: DESIGN RECOMMENDED | 88744.8 | 27987.9 | 56016.2 | 45951.3 | 0.2216 | 11.3294 | Effects from Adjustments, row 22. |
| The correct baseline raised the result. The other corrections lowered it by more. The final 22.2% is close to 20.9% by coincidence: it is a different design, with three alternates added. |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| Sensitivity of the recommended design to the Tier 2 threshold |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each case changes one thing in the recommended design unless it says otherwise. Change in PBPnre drives the result because the solar credit is already at its limit. |   |   |   |   |   |   |
| A. Cases |   |   |   |   |   |   |
| Case | BBP | BBUEC | Change in PBPnre | Improvement | Tier 2 held? | Basis |
| Recommended design | 88744.8 | 27987.9 | 0 | 0.2216 | Yes | Results. |
| Alternate 2 not built, or given no credit | 88744.8 | 27987.9 | 2318.37 | 0.1866 | NO | P-22 less P-13. |
| Alternate 3 not built, or given no credit | 88744.8 | 27987.9 | 2533.91 | 0.1834 | NO | P-22 less P-12. The credit stands only where 90.1-2019 s.6.4.3.8 does not already require demand control. The Standard excepts systems with complying energy recovery. The mechanical engineer should confirm this zone by zone. |
| Alternate 6 not built, or given no credit | 88744.8 | 27987.9 | 2209.08 | 0.1883 | NO | P-16. High-end trim is part of this saving, and Appendix G lists fixed credits for lighting controls. The control assumptions in P-16 are not stated in the files. |
| Wheels perform at 70%, not 76% | 88744.8 | 27987.9 | 535.009 | 0.2135 | Yes | Straight line between 50% and 76%. |
| Lighting controls save three quarters of the simulated amount | 88744.8 | 27987.9 | 552.269 | 0.2133 | Yes |   |
| Wall U-factor 20% higher | 88744.8 | 27987.9 | 121.445 | 0.2198 | Yes | P-00 to P-03 slope. The result (about U-0.065) is just past the end of the simulated range. |
| Glazing U-factor 0.03 higher on NFRC certificates | 88744.8 | 27987.9 | 210.053 | 0.2185 | Yes | P-00 to P-01 slope. |
| Spandrel SP-1 counted at U-0.41 | 88744.8 | 27987.9 | 41.7791 | 0.221 | Yes | No rated value in the submittals. |
| All five shortfalls above together (wheels, lighting, wall, glazing, spandrel) | 88744.8 | 27987.9 | 1460.56 | 0.1996 | NO | A deliberately poor combination. |
| Reviewer uses B2 as baseline (electric, 37.9% glazing) | 92042.8 | 27660.2 | 0 | 0.2464 | Yes | Above Tier 2. Glazing does not conform. |
| Reviewer uses B3 as baseline (gas, 21% glazing) | 77658.1 | 26571.9 | 0 | 0.1127 | NO | Below Tier 2. Not a conforming baseline: System 5 is for zones 3B, 3C and 4 to 8. |
| Reviewer uses B1 as baseline (gas, 37.9% glazing) | 80843 | 26713.1 | 0 | 0.1454 | NO | TSBA baseline of record. Below Tier 2. Not a conforming baseline, and B1-090 also has 307 unmet hours. |
| Baseline water heater electric, not gas (estimate, not simulated) | 89698.7 | 27987.9 | 0 | 0.2293 | Yes | Our reading of Table G3.1.1-2 is that a health-care clinic has an electric storage water heater in the baseline. All held runs use gas. Correcting it would raise the result, so the result is stated without it. The confirming simulation should include it. |
| B. How far one item can slip before Tier 2 is lost, all else as simulated |   |   |   |   |   |   |
| Item | Margin, \$ a year | Saving or slope | Can slip by |   |   | Meaning |
| Alternate 2, saving on top of Alternate 3 | 1432.89 | 2318.37 | 0.6181 |   |   | of its simulated saving |
| Alternate 3, saving on top of Alternate 2 | 1432.89 | 2533.91 | 0.5655 |   |   | of its simulated saving |
| Alternate 6 | 1432.89 | 2209.08 | 0.6486 |   |   | of its simulated saving |
| Solar output (value before the credit falls below the 5% limit) | 1432.89 | 10064.9 | 0.5591 |   |   | of its annual value can be lost with no effect on the tier |
| Total energy cost of the design before PV | 1432.89 | 56016.2 | 0.0256 |   |   | rise in annual cost before solar |
| C. Test values used in the cases (change to try others) |   |   |   |   |   |   |
| Wheel effectiveness tested | 0.7 |   |   |   |   |   |
| Share of lighting-control saving achieved | 0.75 |   |   |   |   |   |
| Wall U-factor increase (fasteners, shelf angle, clips) | 0.2 |   |   |   |   |   |
| Glazing U-factor increase on NFRC certificates | 0.03 |   |   |   |   |   |
| Service water heater efficiency, gas to electric estimate | 0.8 |   |   |   |   |   |
| SP-1 spandrel U-factor tested (taken equal to glazed CW) | 0.41 |   |   |   |   |   |

**Sheet: FormEP3**

| Form EP-3: where each entry comes from |   |   |   |
|---|---|---|---|
| The figures in the Word form are these cells, rounded as shown. |   |   |   |
| Form entry | Baseline | Proposed | Source in this workbook |
| Part A and Part B |   |   |   |
| Gross conditioned floor area, sf | n/a | 46800 | Inputs |
| Vertical fenestration, % of gross wall | 0.21 | 0.3788 | Inputs; Envelope |
| Glazing U-factor | 0.57 | 0.4313 | 90.1-2019 Table G3.4-3; Envelope |
| Glazing SHGC | 0.25 | 0.2349 | 90.1-2019 Table G3.4-3; Envelope |
| Opaque wall U-factor | 0.124 | 0.0542 | 90.1-2019 Table G3.4-3; Envelope |
| Receptacle, medical and process, W/sf peak | 1.1 | 1.1 | TSBA Table 2; run P-04 |
| Part C |   |   |   |
| Electricity before on-site generation, kWh | 726968 | 462937 | Results |
| Gas, therms | 960 | 3712 | Results |
| On-site generation, kWh | n/a | 125282 | Results |
| Site EUI before on-site generation, kBtu/sf | 55.1 | 41.7 | Results |
| Energy cost without on-site generation, \$ | 88745 | 56016 | Results |
| Energy cost, BBP and PBP, \$ | 88745 | 45951 | Results |
| Unregulated energy cost, BBUEC, \$ | 27988 | n/a | Results |
| Part D. Baseline column = effect on PBPnre; proposed column = effect on PBP |   |   |   |
| 1. Glazing U-factor | 989.476 | 1015.03 | Adjustments |
| 2. Glazing SHGC | -328.542 | -181.514 | Adjustments |
| 3. Opaque wall U-factor | 237.621 | 246.686 | Adjustments |
| 4. Receptacle, medical and process load | 4020.32 | 3799.37 | Adjustments |
| 5. Alternates 2 and 3 | -5298.29 | -5022.54 | Adjustments |
| 6. Alternate 6 | -2209.08 | -1999.7 | Adjustments |
| Net effect | -2588.5 | -2142.66 | P-00 plus this = PBPnre and PBP |
| Part E and Part F |   |   |   |
| Price of alternates, \$ | n/a | 158000 | Inputs |
| PCI target, PCIt | n/a | 0.747 | Results |
| PCI with on-site generation as s.4.2.1.1 allows | n/a | 0.581 | Results |
| Improvement beyond the Standard, % | n/a | 0.222 | Results |
| Tier | n/a | Tier 2 | Results |

… (5 more sheets in the original file: Checks, EndUse, Bill\_G, Bill\_E, Hourly)

## Eastway\_Form\_EP-3.docx

[Open the file](output/Eastway_Form_EP-3.docx) · Word document, 39 KB

Carolina Piedmont Health Facilities Fund. 2026 award cycle. Complete by the Energy Performance Guide, Revision 2. All entries are for the design on which the sponsor commits, including any alternates listed in Part E.

#### Part A. Project

| Sponsor                                         | Briar Creek Community Health Network                                                                                                           |
|-------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Project name and location                       | Eastway Health Center, 3100 block of Eastway Drive, Charlotte, Mecklenburg County, North Carolina                                              |
| Gross conditioned floor area, sf                | 46,800                                                                                                                                         |
| Building area type and climate zone             | Healthcare, outpatient. Climate zone 3A. BPF 0.63                                                                                              |
| Edition of the Standard                         | ANSI/ASHRAE/IES 90.1-2019, Normative Appendix G and Section 4.2.1.1                                                                            |
| Documents on which the proposed design is based | 60% construction documents, 28 August 2026 (project 2417), with Alternates 2, 3 and 6 as priced by Piedmont Crossing Builders, 6 November 2026 |

#### Part B. Basis of the comparison

| **Item**                                        | **Baseline building design**                                                       | **Proposed design**                                                                                       |
|-------------------------------------------------|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| Simulation runs used                            | B4-000, B4-090, B4-180 and B4-270, averaged                                        | P-00 and the PV_90kWdc file, adjusted by P-01, P-02, P-03, P-04, P-22 and P-16 (Part D)                   |
| Space-conditioning system and heating source    | System 6: packaged VAV with parallel fan-powered boxes. Electric resistance reheat | Four-pipe fan-coil units with two dedicated outdoor air units. Air-cooled chiller. Condensing gas boilers |
| Vertical fenestration, % of gross wall          | 21.0%                                                                              | 37.9% (6,920 sf of 18,270 sf)                                                                             |
| Vertical fenestration, U-factor and SHGC        | U-0.57, SHGC 0.25                                                                  | U-0.43, SHGC 0.23. Whole product, area-weighted                                                           |
| Opaque exterior wall, U-factor                  | U-0.124                                                                            | U-0.054, area-weighted                                                                                    |
| Receptacle, medical and process load, W/sf peak | 1.10                                                                               | 1.10                                                                                                      |

#### Part C. Annual energy and cost

| **Item**                                                                    | **Baseline**   | **Proposed**   |
|-----------------------------------------------------------------------------|----------------|----------------|
| Electricity before on-site generation, kWh                                  | 726,968        | 462,937        |
| Gas, therms                                                                 | 960            | 3,712          |
| On-site generation, kWh                                                     | Not applicable | 125,282        |
| Site energy use intensity before on-site generation, kBtu/sf                | 55.1           | 41.7           |
| Energy cost without on-site generation (PBPnre for the proposed design), \$ | \$88,745       | \$56,016       |
| Energy cost (BBP and PBP), \$                                               | \$88,745       | \$45,951       |
| Unregulated energy cost (BBUEC), \$                                         | \$27,988       | Not applicable |

#### Part D. Adjustments to delivered simulations

[TABLE]

#### Part E. Alternates included in the proposed design

| **No.** | **Alternate**                                                                                       | **Price, \$** |
|---------|-----------------------------------------------------------------------------------------------------|---------------|
| 2       | Energy recovery upgrade: 76% effective wheels in DOAS-1 and DOAS-2                                  | \$58,000      |
| 3       | Demand-controlled ventilation in waiting, community, conference, education and administration zones | \$36,000      |
| 6       | Networked lighting controls throughout                                                              | \$64,000      |
|         | Total                                                                                               | \$158,000     |
|         |                                                                                                     |               |

#### Part F. Result and commitment

| PCI target (PCIt)                                                      | 0.747                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PCI, with on-site generation as Section 4.2.1.1 of the Standard allows | 0.581. PBP / BBP is 0.518. On-site generation saves 11.3% of BBP, and the 6.3% above the 5% allowance is added back                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Improvement beyond the Standard, %                                     | 22.2%                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Tier to which the sponsor commits                                      | Tier 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Difference from any figure given to the Fund earlier, and the reason   | The letter of inquiry of 14 October 2026 gave 20.9% for the design without alternates, from the consultant's report of 9 October 2026, and said Tier 3 was under study. On the basis of this form that design is at 10.8%. The report used a gas-heated baseline with 37.9% glazing where Appendix G requires electric resistance reheat and 21%. It credited all on-site generation, where Section 4.2.1.1 limits the credit to 5% of BBP. It took a 15% reduction in receptacle load that Appendix G does not allow, and it used center-of-glass values and a wall U-factor without stud bridging. The 22.2% stated here includes those corrections and adds Alternates 2, 3 and 6. Tier 3 is no longer under study. |

#### Part G. Signature

I have reviewed this statement. It is complete and correct to the best of my professional knowledge.

| Name and title                |     |
|-------------------------------|-----|
| Registration number and state |     |
| Signature                     |     |
| Date                          |     |

## Eastway\_memorandum\_Crawford\_White.docx

[Open the file](output/Eastway_memorandum_Crawford_White.docx) · Word document, 41 KB

**To:** Christine Crawford, Chief Executive Officer; Luz White, Chief Financial Officer

**From:** Ravi Murray, Senior Project Architect

**Copy:** Latoya Sorensen, AIA, Director of Planning, Design and Construction

**Date:** 23 November 2026

**Subject:** Eastway Health Center: performance award, energy alternates and pro forma line 34

#### Recommendation

**Commit to Tier 2, worth \$425,000, and accept Alternates 2, 3 and 6 for \$158,000.** With them, Eastway is 22.2% better than the energy standard. Tier 2 requires 20.0%. Without them it is 10.8% better, which supports only Tier 1, worth \$150,000. The 20.9% we gave the Fund in October was not correct for the design as drawn.

- **Christine:** please accept the three alternates before the prices lapse on 18 December. If the Board has not accepted them by 4 December, please confirm in the application cover letter that they will be accepted.

- **Luz:** please carry **\$20,313** on line 34, with the footnote below, and return **\$72,000** of the \$230,000 to contingency.

#### What the design saves

| **Annual electricity and gas cost**                    | **As drawn**      | **With Alternates 2, 3 and 6** |
|--------------------------------------------------------|-------------------|--------------------------------|
| Baseline building set by the standard                  | \$88,745          | \$88,745                       |
| Building that just meets the standard                  | \$66,265          | \$66,265                       |
| Eastway, with the 90 kW solar array in the base bid    | \$52,974          | \$45,951                       |
| Saving against the baseline                            | \$35,771 (40.3%)  | \$42,794 (48.2%)               |
| Saving against a building that just meets the standard | \$13,291          | \$20,313 (line 34)             |
| **Improvement by the Fund's measure**                  | **10.8%: Tier 1** | **22.2%: Tier 2**              |

The baseline is a theoretical building of Eastway's size, built to the practice of about twenty years ago. The standard uses it as a fixed measuring point. A building must cost about 25% less to run than the baseline just to meet the standard, and the Fund pays only for what we achieve beyond that.

#### Which alternates to accept

| **Alternate**                     | **Price**     | **Utility saving a year** | **Points gained** | **Decision and reason**                                                                                            |
|-----------------------------------|---------------|---------------------------|-------------------|--------------------------------------------------------------------------------------------------------------------|
| 2\. Energy recovery upgrade       | \$58,000      | \$2,542                   | 4.2               | Accept                                                                                                             |
| 3\. Demand-controlled ventilation | \$36,000      | \$2,911                   | 4.5               | Accept                                                                                                             |
| 6\. Networked lighting controls   | \$64,000      | \$2,000                   | 3.3               | Accept                                                                                                             |
| **2, 3 and 6 together**           | **\$158,000** | **\$7,022**               | **11.3**          | **Accept. Reaches 22.2%**                                                                                          |
| 1\. Triple insulating glass       | \$142,000     | \$762                     | 1.3               | Reject. Highest price, small gain                                                                                  |
| 4\. Additional solar array        | \$118,000     | \$3,936                   | 0.0               | Reject. The base array already uses all the solar credit allowed                                                   |
| 5\. Right-size plant and fans     | (\$21,000)    | Not usable                | None              | Reject. The simulated building missed its set temperatures for too many hours, so the Fund would disregard the run |

**All three are needed.** Any two of them reach between 18.3% and 18.8%. No other combination within \$230,000 reaches 20.0%. Tier 3 requires 30.0% and is out of reach: all five usable alternates together cost \$418,000 and reach 23.4%.

On utility savings alone, the three take more than 22 years to pay back. The case for them rests on the award. After paying for them, Tier 2 leaves the project \$267,000 ahead. Tier 1 with no alternates leaves it \$150,000 ahead.

#### Why this differs from what we told the Fund

The 20.9% came from our consultant's report. We repriced the same simulations and matched the report's dollar figures, so the arithmetic was sound. The starting assumptions were not. In points:

- **Comparison building, up 6.5.** The report compared us with a gas-heated building with as much glass as ours. For a clinic in Charlotte the standard requires electric heat and less glass.

- **Solar, down 9.2.** The standard credits solar only up to 5% of the baseline's energy cost. The report counted all of it.

- **Medical and office equipment, down 6.1.** The report assumed ours would use 15% less. The standard requires the same load in both buildings.

- **Windows and walls, down 1.4.** The report used the rating of the glass without its frame, and ignored the heat lost through the steel studs.

These bring the design as drawn to 10.8%. The three alternates then raise it to 22.2%. (Figures are rounded separately.) Christine could tell Ms. Fox:

> "The 20.9% in our October letter came from our consultant's report. When we did our own calculation under your Guide, we found that the report used the wrong comparison building, counted more solar than the standard allows, and took credit for equipment savings that it does not permit. Corrected, the design as drawn is at 10.8%. We are adding three energy measures, at a cost of \$158,000, that bring it to 22.2%. We are committing to Tier 2 and are no longer pursuing Tier 3."

#### Line 34 of the pro forma

The \$32,749 now on line 34 is a saving against the baseline, not against a building that simply meets the standard, and it rests on the report's errors. The right figure is **\$20,313**. It assumes that Christine accepts the alternates. If she has not done so when the pro forma closes on 24 November, carry \$13,291, which is the figure for the design as drawn, and change the footnote to match (\$52,974 in place of \$45,951, with no alternates). Footnote:

> "Simulated annual energy cost of a building that just meets ASHRAE Standard 90.1-2019 (\$66,265), less that of Eastway with Alternates 2, 3 and 6 and its 90 kW solar array (\$45,951), at utility rates in effect in November 2026, before sales tax; rounded separately. This compares two designs. It is not a forecast of bills and should not be deducted from line 33."

The figure includes \$5,628 of solar savings that the Fund does not credit. They still lower the bills, so they belong on this line.

#### What could cause this to fail

Within a year of completion the Fund recalculates from the finished building. **Below 20.0% we repay the whole \$425,000, from operating reserves.** Our margin is 2.2 points, or about \$1,430 a year in energy cost. It covers any one moderate shortfall we tested. It does not cover several at once: all five together came to just under 20.0%. Luz may wish to disclose the possible repayment until that review is complete.

- **An alternate is dropped or weakened.** Losing any one loses Tier 2. Bulletin 4 should fix the required performance, with no substitution unless the calculation is rerun.

- **The Fund gives no credit for Alternate 3.** Credit applies only where the standard does not already require this control. Our result would fall to 18.3%. Our mechanical engineer, Pedro Watson, should confirm the point in writing before 4 December.

- **The Fund reads the comparison building differently.** Against a gas-heated one we would reach only 11% to 15%. I am confident of our reading, but Latoya should ask the Fund's reviewer to confirm it before she signs.

- **The final simulation disagrees.** The Fund requires one before it pays. We have no consultant engaged and no price, and the cost is not in the \$158,000. We should appoint one now.

- **We buy before we know.** Prices lapse on 18 December and the Fund decides on 29 January. We should ask the contractor to hold the prices into February. If it will not, the \$158,000 is committed without certainty of the award.

**If Mr. Watson cannot confirm the credit for Alternate 3, or the Fund tells us that it reads the comparison building differently, we should not commit to Tier 2.** We cannot move up a tier after 4 December, but an award we have to repay is worse than a smaller one we keep. I would then advise on the lower tier and on which alternates are still worth buying.
