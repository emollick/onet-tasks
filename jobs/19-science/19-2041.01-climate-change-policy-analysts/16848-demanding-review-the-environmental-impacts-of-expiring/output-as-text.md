# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 7400\_series\_impact\_calculations.xlsx

[Open the file](output/7400_series_impact_calculations.xlsx) · Excel workbook, 264 KB

**Sheet: Read me**

| 7400 series environmental impact review: calculations |   |
|---|---|
| Las Vegas Basin School District, Environmental Policy &amp; Sustainability. November 2026. Prepared under Procedure R-1240. Supports the Word report to the Policy Committee. |   |
| How to trace a number |   |
| 1 | Start at Summary. Click any figure: it is a link to the regulation's own sheet. |
| 2 | Each regulation sheet has results on top and the records they come from below, one row per site, unit, area or bus. |
| 3 | The "Source row" column gives the row in the original file in the folder. |
| 4 | Constants (emission rates, gallons per square foot, warming potentials) are on Rates, with their source. Formulas call them by name, for example EF\_GAS. |
| Sheets |   |
| Summary | Every regulation: greenhouse gases, water by source, other effects, confidence |
| Series | All regulations compared with none |
| Vs benefits statement | The September 14 benefits statement and this review, line by line, with reasons |
| Rates; Trial | Constants and the control trial table |
| 7410 &amp; 7415 | 138 sites. The HVAC Shop may want to check the state given to each site (column T). |
| 7420; 7425; 7425 units; Service log | Cooling replacements and refrigerants |
| 7430; 7432; 7434 | Water regulations |
| 7440; 7450; 7405 7445 7455 | Idling, renewable electricity, and the regulations with no measurable effect |
| Checks | Ranges, what-if tests, the statement's figures rebuilt, and data checks |
| Conventions |   |
| Colors | Blue text = copied from a source file or typed in. Black = formula. Yellow fill = a result used in the report. |
| Signs | Minus = a reduction. Plus = an increase. |
| FY2026 | July 1, 2025 to June 30, 2026. With the regulation as carried out, against without it, everything else unchanged. |
| 2027 to 2031 | Renewed against expired. Practices stop on expiration and finished work stays. Planned work counts from January 1 of the year after it is done. |
| Net water use | Only water that does not come back. Wastewater from most District sites is treated and returned to Lake Mead, so cutting it saves little. Evaporated and irrigation water is gone. |
| Taken from outside the folder (please verify) |   |
| R-22 warming potential | 1,760, IPCC Fifth Assessment Report. The rates file does not hold it. |
| R-22 ozone potential | 0.055, Montreal Protocol. |
| Lake Mead return credits | Treated wastewater from the four valley plants returns to Lake Mead and is credited to Nevada's Colorado River share. |
| Nevada AB 356 (2021) | No Colorado River water on nonfunctional turf from January 1, 2027. Decides how much of the planned turf work counts as an effect of Reg. 7432. |
| Federal refrigerant rules | Leak repair and certified recovery for R-22 already required (40 CFR 82, Subpart F). Limits on new R-410A equipment noted on 7420. |

**Sheet: Summary**

| Results by regulation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t = metric tons CO2e. Water in million gallons. Minus = less, plus = more. Every figure is a link to its calculation sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Greenhouse gases (t) |   | Water, FY2026 |   |   |   | Water, 2027 to 2031 |   |   |   |   |   |   |
| Reg. | Title | FY2026 | 2027 to 2031 | Drinking water (Colorado River) | Reclaimed | Wells | Net water use | Drinking water (Colorado River) | Reclaimed | Wells | Net water use | Other effects that matter | How sure | Why |
| 7405 | General provisions | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | None of its own. | High | It sets scope and offices only. |
| 7410 | Building temperatures and schedules | -10666.3 | -53331.6 | -3.7483 | 0 | 0 | -2.6988 | -18.7417 | 0 | 0 | -13.494 | None on file. | Medium | Randomized trial in 24 District schools, applied to actual schedules. A single school can differ by 20% or more. The renewal figure assumes staff stop setting back if the rule expires. |
| 7415 | Outdoor air flushing and filtration | 10909.7 | 54548.7 | 5.8805 | 0 | 0 | 4.2339 | 29.4023 | 0 | 0 | 21.1696 | Adopted to lower infection risk; that benefit is outside this review. Filter energy and waste: no data, so harm may be understated. | Medium | Same trial and method as 7410. |
| 7420 | Replacement of water-using cooling equipment | 4014.42 | 4265.16 | -29.963 | 0 | 0 | -21.846 | -32.053 | 0 | 0 | -23.328 | 52 new units brought in a refrigerant the old coolers did not have (included in GHG). | FY2026 high; renewal medium | FY2026 is metered at all 22 sites. Renewal uses capital-plan estimates. |
| 7425 | Refrigerants | 825.023 | 791.568 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Kept about 2,551 lb of ozone-depleting R-22 out of the air in FY2026; about 2,448 lb more by 2031. | Medium | Leaks are logged unit by unit. What the units would have leaked on R-22 is inferred from 66 similar units. |
| 7430 | Indoor water fixtures | -378.369 | -210.334 | -64.205 | 0 | -0.275 | -2.252 | -35.329 | 0 | -0.75 | -3.884 | None on file. | Tap saving high; lasting saving medium | Tap saving is metered at 96 sites. Lasting saving rests on where each site drains and on Lake Mead return credits. |
| 7432 | Turf replacement | no data | no data | -183.127 | -44.7043 | -3.1185 | -230.95 | -78.5261 | 0 | -13.464 | -91.9901 | 880 mature trees removed; 793,400 sq ft of synthetic turf, four areas in kindergarten yards. Heat likely worse; no readings. | FY2026 medium; renewal low | Average irrigation rates, not meters on each area. Renewal depends on how state law applies to ornamental turf. |
| 7434 | Reclaimed water on athletic fields | no data | no data | -125.794 | 136.004 | 0 | 10.21 | -114.756 | 123.939 | 0 | 9.183 | Salt added to soil; no readings. | FY2026 high; renewal medium | Both sides are metered. The conclusion rests on unused reclaimed water returning to Lake Mead. |
| 7440 | Vehicle idling | -35.4528 | -177.264 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Less exhaust at schools is likely but unmeasured. | Medium | Clear comparison between buses with and without shutdown software. Part of the 6% may have other causes. |
| 7445 | Grounds equipment on ozone advisory days | no data | no data | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Purpose is to lower daytime ozone. No evidence either way. | Cannot be known | No records on file. |
| 7450 | Renewable electricity | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | None on file. | Certificates high; solar FY2026 medium; renewal high | Contract terms are clear. How the utility used the solar credits is not on file. |
| 7455 | Environmentally preferable purchasing | no data | no data | no data | no data | no data | no data | no data | no data | no data | no data | No evidence either way. | Cannot be known | The regulation requires no records. |
|   | Sum of the lines | 4669.05 | 5886.27 | -400.957 | 91.2997 | -3.3935 | -243.302 | -250.004 | 123.939 | -14.214 | -102.344 |   |   |   |
|   | Overlap between regulations | -4415.11 | -23841.6 | -3.0181 | 0 | 0 | -2.173 | -12.9343 | 0 | 0 | -9.3127 | Setback and flushing act on the same equipment. Each is measured with the other in place, so their lines cannot simply be added. In FY2026 a small part also comes from Reg. 7420 (see Series). |   |   |
|   | Series as a whole | 253.948 | -17955.3 | -403.975 | 91.2997 | -3.3935 | -245.476 | -262.938 | 123.939 | -14.214 | -111.656 |   | GHG: medium, direction uncertain in FY2026. Water: medium. | See Series and Checks for the ranges. |
|   | Zeros in the water columns mean no route by which the regulation affects water, or none on file. "no data" means an effect is possible and nothing on file can size it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Net water use counts only water that does not come back. Water that drains to a valley treatment plant returns to Lake Mead and is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Series**

| The series as a whole |   |   |   |   |
|---|---|---|---|---|
| R-1240 section 3: the effect of having all of the regulations compared with having none. This is not the sum of the separate lines. |   |   |   |   |
|   | Greenhouse gases (t CO2e) | FY2026 | 2027 to 2031 | Why this is the right figure for the series |
|   | 7410 and 7415 together | -4171.68 | -22624.4 | FY2026: actual state against no setback and no flushing. At the 22 sites Reg. 7420 converted, the rates for the OLD cooling system are used, because with no regulations that system would still be there and the 7420 meter change is already counted below. Renewal: current systems, because finished … |
|   | 7420 | 4014.42 | 4265.16 | Metered change at the operating schedule |
|   | 7425 | 825.023 | 791.568 | Acts on different units from 7420; no overlap |
|   | 7430 | -378.369 | -210.334 | No overlap |
|   | 7440 | -35.4528 | -177.264 | No overlap |
|   | 7450 | 0 | 0 | No effect |
|   | 7432, 7434, 7445, 7455 | not estimated | not estimated | No data, so not counted. The true effect may be above or below zero. |
|   | 7405 | 0 | 0 | No effect of its own |
|   | Series total | 253.948 | -17955.3 | FY2026 is close to zero: gains from 7410 are offset by 7415, 7420 and 7425. Renewal differs because finished cooling work (and its extra power use) stays either way, while setback and flushing would both stop. |
|   | Low end | -1307.47 | -25762.4 | Trial measurement error only (95%), from Checks section A. Other uncertainties are in Checks section B. |
|   | High end | 1815.37 | -10148.2 |   |
|   | Water (million gal) | FY2026 | 2027 to 2031 | How |
|   | At the meter, by source: |   |   |   |
|   | Drinking water, Colorado River | -403.975 | -262.938 | 7410 and 7415 together, 7420, 7430, 7432, 7434. At the meter. |
|   | Reclaimed | 91.2997 | 123.939 | 7432 and 7434 |
|   | District wells | -3.3935 | -14.214 | 7430 and 7432 |
|   | Less: water that would have drained back to Lake Mead | -70.5931 | -41.5566 | Reductions in water that was coming back anyway |
|   | Net water use | -245.476 | -111.656 | Minus = water kept in the river, Lake Mead and the wells |
|   | Check: net water use added up by regulation | -245.476 | -111.656 | Same answer by the other route |

**Sheet: Vs benefits statement**

| Line by line against the benefits statement |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: benefits\_statement\_FY2026.pdf. Its "avoided" and "saved" figures are shown here with a minus sign so both sets read the same way. |   |   |   |   |   |   |   |   |   |   |
|   |   | Greenhouse gases, FY2026 (t) |   |   | Water, FY2026 (million gal) |   |   | Statement rebuilt |   |   |
| Reg. | Measure in the statement | Statement | This review | Difference | Statement | This review, at the meter | This review, net water use | GHG (t) | Water (M gal) | Why they differ |
| 7410 | Night and weekend setback | -10510 | -10666.3 | -156 | no entry | -3.7483 | -2.6988 | -10510.3 |   | Two differences that nearly cancel. The statement uses savings measured with flushing switched off, though both run together at 67 sites, and it values power at the average rate. It also leaves out cooling water. |
| 7415 | Outdoor air flushing and filters | no entry | 10909.7 | 10910 | no entry | 5.8805 | 4.2339 |   |   | The statement makes no entry because it is a health measure. The same trial report it cites shows flushing raises power, gas and water use. |
| 7420 | Waterless cooling | no entry | 4014.42 | 4014 | -30 | -29.963 | -21.846 |   | -29.963 | Same meter figure. The statement leaves out the extra electricity and refrigerant leaks, and does not say that about a quarter of the water was already returning to Lake Mead. |
| 7425 | Ozone-safe refrigerants | not quantified | 825.023 | 825 | no entry | 0 | 0 |   |   | The statement says the swap "reduces refrigerant impact". It does for the ozone layer. For climate it does the reverse: the new refrigerant warms about 40% more per pound and leaks at the same rate. |
| 7430 | Indoor fixtures | -378 | -378.369 | 0 | -64.5 | -64.48 | -2.252 | -378.369 | -64.48 | Same meter figures. Nearly all that water drains to valley plants and returns to Lake Mead, so only 8 sites on septic or ponds give a lasting saving. |
| 7432 | Turf replacement | no entry | no data |   | -184 | -230.95 | -230.95 |   | -183.967 | The statement leaves out 16 areas on reclaimed or well water. That water does not come back either. It also counts three areas finished in fall 2025 as if for a full year. |
| 7434 | Reclaimed water on fields | no entry | no data |   | -125.8 | 10.21 | 10.21 |   | -125.794 | The statement counts drinking water replaced but not the reclaimed water used instead, which is 8% more. Unused, it would have gone back to Lake Mead. |
| 7440 | Idling limit | -519 | -35.4528 | 484 | no entry | 0 | 0 | -518.762 |   | The statement credits the rule with all the drop in idling. Most came from engine software the maker installed in 2022. |
| 7450 | Renewable energy certificates | -66040 | 0 | 66040 | no entry | 0 | 0 | -66040.4 |   | The certificates deliver no power and come from wind farms that were already running. Buying them did not change emissions. |
| 7450 | On-site solar | -8456 | 0 | 8456 | no entry | 0 | 0 | -8456.09 |   | The panels are real, but the contract gives the credit to the utility, which can use it to meet a state requirement in place of other renewable power. |
|   | Overlap (see Summary) |   | -4415.11 |   |   | -3.0181 | -2.173 |   |   | Setback and flushing cannot simply be added. |
|   | Total | -85904 | 253.948 | 86157.9 | -404.2 | -316.069 | -245.476 | -85903.9 | -404.204 | The certificates and solar are 87% of the statement's total. The rest goes because flushing, cooling power, refrigerant and the engine software were not taken into account. |
|   | Lines in the statement add to 85,903 and 404.3; its totals differ by rounding. |   |   |   |   |   |   |   |   |   |
| From the statement's 7410 figure to this review's, in steps (t CO2e) |   |   |   |   |   |   |   |   |   |   |
|   | Statement figure, rebuilt | -10510.3 |   | State 2 minus state 1 at every site with setback programmed, average electricity rate |   |   |   |   |   |   |
|   | Use the non-baseload rate | -4924.37 |   | Makes the saving larger |   |   |   |   |   |   |
|   | Measure setback with flushing running where it runs | 4768.31 |   | Makes the saving smaller: state 4 minus state 3 at the 67 sites with both |   |   |   |   |   |   |
|   | This review | -10666.3 |   |   |   |   |   |   |   |   |

**Sheet: 7410 &amp; 7415**

| Regs. 7410 (setback) and 7415 (flushing): site by site |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each site is given the trial state its controls are actually programmed for, then compared with the state it would be in without the regulation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Measure |   | Reg. 7410 alone | Reg. 7415 alone | Both together, current cooling systems | Both together, systems before 7420 |   | How a site gets its state |   |   |   |   |   |   |   |
|   | Electricity (kWh) |   | -17605695 | 17102343 | -7,970,079.00 | -7,355,065.00 |   | Setback counts as running when the unoccupied setpoints are wider than the occupied ones. Several sites carry the same figure in both, so setback does nothing there. |   |   |   |   |   |   |   |
|   | Gas (therms) |   | -182962 | 281004 | -25624 | -22885.7 |   | Flushing counts as running only when dampers are commanded 100% open both before and after hours. Eight sites show 10% before and 0% after with no extra run time; that is not flushing. |   |   |   |   |   |   |   |
|   | Makeup water at the meter (million gal) |   | -3.7483 | 5.8805 | -0.4547 | -0.886 |   | Sites on stand-alone thermostats are State 1 (trial report section 4: spot checks found them at occupied temperatures round the clock, no flushing). |   |   |   |   |   |   |   |
|   | of which drained to Lake Mead plants (million gal) |   | -1.0495 | 1.6465 | -0.1273 | -0.2481 |   | The schedule file was exported 05/18/2026. Its latest edit is 05/23/2025, before FY2026 began, so the schedules held for the whole year to that date. |   |   |   |   |   |   |   |
|   | GHG from electricity (t CO2e) |   | -9694.78 | 9417.61 | -4388.82 | -4050.15 |   | Each regulation alone is measured with the other one left in place (R-1240 section 3). The two act on the same equipment, so they do not add up to "both together". |   |   |   |   |   |   |   |
|   | GHG from gas (t CO2e) |   | -971.527 | 1492.13 | -136.064 | -121.523 |   | "Pre-7420 system" is used only for the FY2026 series total, where the comparison is with no regulations at all. See Series. |   |   |   |   |   |   |   |
|   | GHG, FY2026 (t CO2e) |   | -10666.3 | 10909.7 | -4524.88 | -4171.68 |   | Not counted, no data: MERV 13 filter energy (7415.4), filter waste, occupied-hour setpoint limits (7410.1), appliance rule (7410.5). The trial says it has nothing on filter energy. |   |   |   |   |   |   |   |
|   | Net water use, FY2026 (million gal) |   | -2.6988 | 4.2339 | -0.3274 | -0.6379 |   | The trial used schools only, none built after 2014. Four non-school BAS sites (1030, 1058, 1177, 1208) are given the same rates. |   |   |   |   |   |   |   |
|   | GHG, 2027 to 2031 (t CO2e) |   | -53331.6 | 54548.7 | -22624.4 |   |   | Renewal figures hold FY2026 conditions for five years. The last two columns show how little planned 7420 replacements would change that; see Checks. |   |   |   |   |   |   |   |
|   | Water at the meter, 2027 to 2031 (million gal) |   | -18.7417 | 29.4023 | -2.2737 |   |   |   |   |   |   |   |   |   |   |
|   | Net water use, 2027 to 2031 (million gal) |   | -13.494 | 21.1696 | -1.6371 |   |   |   |   |   |   |   |   |   |   |
|   | Sites with setback running |   | 88 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Sites with flushing running |   |   | 78 |   |   |   |   |   |   |   |   |   |   |   |
|   | Sites with both |   |   |   | 67 |   |   |   |   |   |   |   |   |   |   |
|   | Sites with neither |   |   |   | 39 |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Type | Gross floor area (sq ft) | Cooling system now | Controls | Wastewater to | Register row | BAS file row | Occ. cooling °F | Unocc. cooling °F | Occ. heating °F | Unocc. heating °F | Damper % before hours | Damper % after hours | Last edit |
| 1004 | Centennial Ridge ES | Elementary | 68470 | Packaged rooftop DX | Building automation system | On-site septic | 5 | 2 | 75 | 85 | 68 | 60 | 100 | 100 | 2024-11-17 |
| 1007 | McCullough ES | Elementary | 73520 | Packaged rooftop DX | Stand-alone thermostats (no schedule or damper control) | Clark County WRD, Flamingo | 6 | none |   |   |   |   |   |   |   |
| 1009 | Arroyo Grande HS | High | 232630 | Central chilled water, wet cooling tower | Building automation system | City of Las Vegas WPCF | 7 | 3 | 76 | 85 | 68 | 60 | 100 | 100 | 2022-09-29 |
| 1011 | Rhodes Crossing ES | Elementary | 73330 | Packaged rooftop DX | Stand-alone thermostats (no schedule or damper control) | City of Las Vegas WPCF | 8 | none |   |   |   |   |   |   |   |
| 1013 | Tule Flats ES | Elementary | 67620 | Packaged rooftop DX | Stand-alone thermostats (no schedule or damper control) | City of North Las Vegas WRF | 9 | none |   |   |   |   |   |   |   |
| 1015 | Bonanza Trail ES | Elementary | 85040 | Direct evaporative coolers | Building automation system | City of Las Vegas WPCF | 10 | 4 | 76 | 85 | 69 | 60 | 100 | 100 | 2024-11-20 |
| 1018 | Jones Park MS | Middle | 169670 | Central chilled water, wet cooling tower | Building automation system | City of Las Vegas WPCF | 11 | 5 | 76 | 84 | 68 | 60 | 100 | 100 | 2021-08-26 |
| 1019 | Stewart Avenue ES | Elementary | 61380 | Packaged rooftop DX | Building automation system | City of Henderson WRF | 12 | 6 | 76 | 84 | 68 | 60 | 100 | 100 | 2025-01-29 |
| 1022 | Warm Springs HS | High | 284780 | Central chilled water, wet cooling tower | Building automation system | City of Henderson WRF | 13 | 7 | 76 | 76 | 68 | 68 | 100 | 100 | 2024-03-02 |
| 1024 | Keystone MS | Middle | 141120 | Central chilled water, wet cooling tower | Building automation system | City of Henderson WRF | 14 | 8 | 76 | 85 | 69 | 60 | 100 | 100 | 2021-07-21 |
| 1026 | Ocotillo MS | Middle | 146840 | Central chilled water, air-cooled chillers | Building automation system | City of Henderson WRF | 15 | 9 | 76 | 85 | 68 | 60 | 10 | 0 | 2022-12-13 |
| 1028 | Hollywood East ES | Elementary | 66270 | Packaged rooftop DX | Building automation system | City of Henderson WRF | 16 | 10 | 76 | 85 | 68 | 58 | 0 | 0 | 2025-05-21 |
| 1030 | Central Kitchen &amp; Food Distribution | Support | 112700 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 17 | 11 | 76 | 85 | 69 | 58 | 100 | 100 | 2021-05-29 |
| 1033 | Blue Diamond Wash ES | Elementary | 72410 | Packaged rooftop DX | Building automation system | City of North Las Vegas WRF | 18 | 12 | 76 | 76 | 69 | 69 | 0 | 0 | 2025-04-10 |
| 1034 | Westleigh ES | Elementary | 78170 | Packaged rooftop DX | Building automation system | City of Las Vegas WPCF | 19 | 13 | 75 | 85 | 68 | 60 | 100 | 100 | 2024-09-12 |
| 1036 | Pebble Creek ES | Elementary | 62330 | Direct evaporative coolers | Stand-alone thermostats (no schedule or damper control) | City of Las Vegas WPCF | 20 | none |   |   |   |   |   |   |   |
| 1038 | Lake Mead East ES | Elementary | 74380 | Packaged rooftop DX | Stand-alone thermostats (no schedule or damper control) | City of Las Vegas WPCF | 21 | none |   |   |   |   |   |   |   |
| 1041 | Flamingo Wash ES | Elementary | 62080 | Packaged rooftop DX | Building automation system | City of Las Vegas WPCF | 22 | 14 | 76 | 85 | 69 | 60 | 100 | 100 | 2024-04-15 |
| 1043 | Cholla HS | High | 248430 | Central chilled water, wet cooling tower | Building automation system | Clark County WRD, Flamingo | 23 | 15 | 76 | 85 | 68 | 60 | 100 | 100 | 2024-10-15 |
| 1047 | Sahara West HS | High | 299240 | Central chilled water, air-cooled chillers | Building automation system | Clark County WRD, Flamingo | 24 | 16 | 75 | 85 | 69 | 60 | 0 | 0 | 2021-11-21 |
| 1050 | Paradise Palms ES | Elementary | 70870 | Packaged rooftop DX | Building automation system | City of Las Vegas WPCF | 25 | 17 | 75 | 75 | 69 | 69 | 100 | 100 | 2023-11-30 |
| 1052 | Las Colinas ES | Elementary | 88390 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 26 | 18 | 75 | 75 | 68 | 68 | 0 | 0 | 2023-08-15 |
| 1056 | Railroad Pass MS | Middle | 158650 | Central chilled water, wet cooling tower | Stand-alone thermostats (no schedule or damper control) | Clark County WRD, Flamingo | 27 | none |   |   |   |   |   |   |   |
| 1058 | Technical Training Annex | Support | 52300 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 28 | 19 | 76 | 84 | 68 | 60 | 100 | 100 | 2025-02-06 |
| 1060 | Windmill ES | Elementary | 62080 | Packaged rooftop DX | Building automation system | City of Henderson WRF | 29 | 20 | 76 | 76 | 69 | 69 | 0 | 0 | 2024-01-28 |
| 1063 | Sloan ES | Elementary | 88360 | Packaged rooftop DX | Building automation system | City of Henderson WRF | 30 | 21 | 76 | 85 | 68 | 60 | 100 | 100 | 2024-11-19 |
| 1067 | Cheyenne Wash ES | Elementary | 69630 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 31 | 22 | 76 | 85 | 69 | 60 | 100 | 100 | 2023-05-15 |
| 1069 | Central Administration Building | Support | 148200 | Packaged rooftop DX | Stand-alone thermostats (no schedule or damper control) | City of Henderson WRF | 32 | none |   |   |   |   |   |   |   |
| 1073 | Lakeview Terrace HS | High | 300580 | Central chilled water, wet cooling tower | Building automation system | City of North Las Vegas WRF | 33 | 23 | 75 | 85 | 69 | 60 | 100 | 100 | 2021-10-21 |
| 1076 | Saltbush MS | Middle | 166040 | Central chilled water, wet cooling tower | Building automation system | Clark County WRD, Flamingo | 34 | 24 | 76 | 76 | 68 | 68 | 0 | 0 | 2023-01-10 |
| 1078 | Charleston Park ES | Elementary | 77340 | Packaged rooftop DX | Building automation system | On-site septic | 35 | 25 | 76 | 85 | 69 | 60 | 10 | 0 | 2022-01-15 |
| 1080 | Cottonwood Flat School | Combined | 58300 | Direct evaporative coolers | Stand-alone thermostats (no schedule or damper control) | Evaporation ponds (town) | 36 | none |   |   |   |   |   |   |   |
| 1082 | Stephanie ES | Elementary | 77850 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 37 | 26 | 75 | 84 | 68 | 60 | 100 | 100 | 2023-04-01 |
| 1084 | Desert Inn ES | Elementary | 69340 | Packaged rooftop DX | Building automation system | City of Las Vegas WPCF | 38 | 27 | 76 | 85 | 68 | 60 | 0 | 0 | 2024-07-06 |
| 1086 | Sunset Mesa MS | Middle | 152470 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 39 | 28 | 76 | 85 | 69 | 60 | 100 | 100 | 2021-06-21 |
| 1088 | Cadence HS | High | 284710 | Central chilled water, wet cooling tower | Building automation system | City of Las Vegas WPCF | 40 | 29 | 76 | 76 | 68 | 68 | 100 | 100 | 2021-08-21 |
| 1089 | Turtlehead ES | Elementary | 75590 | Packaged rooftop DX | Building automation system | City of Las Vegas WPCF | 41 | 30 | 76 | 85 | 68 | 60 | 100 | 100 | 2022-04-17 |
| 1091 | Lone Mountain ES | Elementary | 76000 | Packaged rooftop DX | Building automation system | Clark County WRD, Flamingo | 42 | 31 | 75 | 85 | 68 | 58 | 100 | 100 | 2022-08-08 |
| 1095 | Quail Run ES | Elementary | 81250 | Direct evaporative coolers | Building automation system | City of North Las Vegas WRF | 43 | 32 | 76 | 85 | 68 | 60 | 100 | 100 | 2023-09-10 |
| 1098 | Rainbow Crest HS | High | 273070 | Central chilled water, air-cooled chillers | Building automation system | Clark County WRD, Flamingo | 44 | 33 | 76 | 84 | 68 | 60 | 100 | 100 | 2023-10-02 |

… (98 more rows and more columns in the original file)

**Sheet: 7420**

| Reg. 7420: replacement of water-using cooling equipment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The old equipment used water and little power. The new equipment uses no water and more power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Measure | FY2026 | 2027 to 2031 | How |   |   |   |   |   |   |   |   |   |   |   |
|   | Added electricity (kWh) | 6888580 | 7299800 | FY2026: 22 finished sites, metered. Renewal: planned sites only, each times the years it runs before the end of 2031. Finished work stays in place either way. |   |   |   |   |   |   |   |   |   |   |   |
|   | GHG from electricity (t CO2e) | 3793.28 | 4019.72 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | R-410A leaked from new rooftop units (lb) | 253.4 | 281.233 | FY2026: service log, units marked "New, Reg. 7420 replacement". Renewal: planned charge times the same leak rate. The old coolers held no refrigerant. |   |   |   |   |   |   |   |   |   |   |   |
|   | GHG from leaks (t CO2e) | 221.145 | 245.436 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GHG, total (t CO2e) | 4014.42 | 4265.16 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Water at the meter (million gal) | -29.963 | -32.053 | All drinking water from the Colorado River |   |   |   |   |   |   |   |   |   |   |   |
|   | of which used to drain to Lake Mead plants (million gal) | -8.117 | -8.725 | Bleed water went to the sewer and came back. Only the evaporated part is a lasting saving. |   |   |   |   |   |   |   |   |   |   |   |
|   | Net water use (million gal) | -21.846 | -23.328 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Not counted: R-134a leaks at the nine chiller plants. None were logged at the new air-cooled chillers; the old water-cooled chillers held the same refrigerant and no before-records exist. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Not counted: water evaporated at power plants to make the added electricity. No rate on file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Outside the folder: federal rules now restrict new R-410A equipment and have been under revision. If planned units come with a lower-warming refrigerant, the renewal leak figure would be smaller. It is a small part of the total. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Finished replacements. Source: cooling\_and\_refrigerant\_records.xlsx, Cooling replacements, rows 6 to 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Removed | Installed | Completed | Tons | Cooling kWh before | Cooling kWh after | Makeup water before (kgal) | Bleed before (kgal) | Bleed drains to | New R-410A charge (lb) | Added kWh | GHG from electricity (t) | Wastewater to (register) | Drains to Lake Mead? (1/0) |
| 1159 | Arville ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2017-06-01 | 190 | 86120 | 365180 | 985 | 245 | Sanitary sewer | 456 | 279060 | 153.668 | Clark County WRD, Flamingo | 1 |
| 1007 | McCullough ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2017-06-23 | 185 | 92810 | 388360 | 963 | 217 | Sanitary sewer | 444 | 295550 | 162.748 | Clark County WRD, Flamingo | 1 |
| 1286 | Rancho Circle ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2017-07-05 | 175 | 84470 | 305400 | 827 | 195 | Sanitary sewer | 420 | 220930 | 121.658 | City of Las Vegas WPCF | 1 |
| 1058 | Technical Training Annex | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2017-08-06 | 130 | 69770 | 274820 | 698 | 173 | Sanitary sewer | 312 | 205050 | 112.913 | Clark County WRD, Flamingo | 1 |
| 1098 | Rainbow Crest HS | Wet cooling tower | Air-cooled chillers | 2018-06-23 | 650 | 773440 | 1257730 | 2770 | 746 | Sanitary sewer | 0 | 484290 | 266.68 | Clark County WRD, Flamingo | 1 |
| 1116 | Sunrise Bench HS | Wet cooling tower | Air-cooled chillers | 2018-08-12 | 600 | 664100 | 1140670 | 2434 | 649 | Sanitary sewer | 0 | 476570 | 262.429 | Clark County WRD, Flamingo | 1 |
| 1208 | Northeast Transportation Yard | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2018-08-15 | 95 | 45750 | 177000 | 453 | 114 | Sanitary sewer | 228 | 131250 | 72.2744 | Clark County WRD, Flamingo | 1 |
| 1034 | Westleigh ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2019-08-06 | 195 | 77570 | 360550 | 925 | 239 | Sanitary sewer | 468 | 282980 | 155.826 | City of Las Vegas WPCF | 1 |
| 1047 | Sahara West HS | Wet cooling tower | Air-cooled chillers | 2020-06-23 | 710 | 732030 | 1293490 | 2709 | 761 | Sanitary sewer | 0 | 561460 | 309.175 | Clark County WRD, Flamingo | 1 |
| 1216 | Carey Park ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2020-07-13 | 160 | 84120 | 328650 | 860 | 239 | Sanitary sewer | 384 | 244530 | 134.653 | Clark County WRD, Flamingo | 1 |
| 1334 | Whitney Mesa ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2021-06-06 | 170 | 80740 | 354630 | 933 | 264 | Sanitary sewer | 408 | 273890 | 150.821 | Clark County WRD, Flamingo | 1 |
| 1222 | Sage Hollow MS | Wet cooling tower | Air-cooled chillers | 2022-06-13 | 390 | 417860 | 736270 | 1539 | 445 | Sanitary sewer | 0 | 318410 | 175.336 | City of North Las Vegas WRF | 1 |
| 1026 | Ocotillo MS | Wet cooling tower | Air-cooled chillers | 2022-07-05 | 350 | 365860 | 655840 | 1426 | 383 | Sanitary sewer | 0 | 289980 | 159.681 | City of Henderson WRF | 1 |
| 1265 | Owens Field MS | Wet cooling tower | Air-cooled chillers | 2022-07-18 | 400 | 440000 | 772860 | 1709 | 514 | Sanitary sewer | 0 | 332860 | 183.293 | City of Las Vegas WPCF | 1 |
| 1328 | Providence North MS | Wet cooling tower | Air-cooled chillers | 2023-06-09 | 380 | 427250 | 762240 | 1610 | 443 | Sanitary sewer | 0 | 334990 | 184.466 | City of Las Vegas WPCF | 1 |
| 1038 | Lake Mead East ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2023-07-05 | 185 | 81770 | 322200 | 920 | 250 | Sanitary sewer | 444 | 240430 | 132.396 | City of Las Vegas WPCF | 1 |
| 1144 | Washington Grove MS | Wet cooling tower | Air-cooled chillers | 2023-08-27 | 350 | 391410 | 675520 | 1504 | 446 | Sanitary sewer | 0 | 284110 | 156.448 | Clark County WRD, Flamingo | 1 |
| 1299 | Decatur North ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2024-06-07 | 165 | 77660 | 344600 | 922 | 244 | Sanitary sewer | 396 | 266940 | 146.994 | City of Las Vegas WPCF | 1 |
| 1281 | Cimarron ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2024-06-14 | 160 | 73490 | 305740 | 748 | 171 | Sanitary sewer | 384 | 232250 | 127.891 | City of North Las Vegas WRF | 1 |
| 1101 | Lee Canyon Road ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2024-07-24 | 210 | 117440 | 444080 | 1092 | 240 | Sanitary sewer | 504 | 326640 | 179.868 | Clark County WRD, Flamingo | 1 |
| 1183 | Roadrunner ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2024-08-03 | 165 | 93020 | 357940 | 914 | 238 | Sanitary sewer | 396 | 264920 | 145.881 | City of North Las Vegas WRF | 1 |
| 1198 | Kit Fox HS | Wet cooling tower | Air-cooled chillers | 2025-06-20 | 730 | 803440 | 1344930 | 3022 | 901 | Sanitary sewer | 0 | 541490 | 298.178 | Clark County WRD, Flamingo | 1 |
| B. Planned replacements. Source: cooling\_and\_refrigerant\_records.xlsx, Planned 2027-2030, rows 5 to 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Remove | Install | Planned year | Tons | Added cooling kWh/yr (est.) | Makeup avoided (kgal/yr) | of which bleed (kgal/yr) | New R-410A charge (lb) | Source row | Years counted to 2031 | Wastewater to (register) | Drains to Lake Mead? (1/0) |   |   |
| 1236 | Lindell MS | Wet cooling tower | Air-cooled chillers | 2027 | 350 | 279600 | 1421 | 398 | 0 | 5 | 4 | City of Las Vegas WPCF | 1 |   |   |
| 1157 | Nighthawk MS | Wet cooling tower | Air-cooled chillers | 2027 | 300 | 239700 | 1218 | 341 | 0 | 6 | 4 | City of Henderson WRF | 1 |   |   |
| 1309 | Red Tail ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2027 | 160 | 227000 | 821 | 213 | 384 | 7 | 4 | City of North Las Vegas WRF | 1 |   |   |
| 1209 | Valley View MS | Wet cooling tower | Air-cooled chillers | 2028 | 370 | 295600 | 1503 | 421 | 0 | 8 | 3 | Clark County WRD, Flamingo | 1 |   |   |
| 1105 | Mission Hills ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2028 | 200 | 283800 | 1026 | 267 | 480 | 9 | 3 | City of Las Vegas WPCF | 1 |   |   |
| 1211 | Alta Vista ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2028 | 185 | 262500 | 949 | 247 | 444 | 10 | 3 | Clark County WRD, Flamingo | 1 |   |   |
| 1245 | Commerce Street MS | Wet cooling tower | Air-cooled chillers | 2029 | 390 | 311600 | 1584 | 443 | 0 | 11 | 2 | City of Las Vegas WPCF | 1 |   |   |
| 1308 | Horizon Ridge ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2029 | 205 | 290900 | 1051 | 273 | 492 | 12 | 2 | City of Las Vegas WPCF | 1 |   |   |
| 1325 | Tortoise Ridge MS | Wet cooling tower | Air-cooled chillers | 2030 | 340 | 271700 | 1381 | 387 | 0 | 13 | 1 | Clark County WRD, Flamingo | 1 |   |   |
| 1277 | Green Valley East ES | Direct evaporative coolers | Packaged rooftop DX (R-410A) | 2030 | 220 | 312200 | 1128 | 293 | 528 | 14 | 1 | City of Henderson WRF | 1 |   |   |

… (more columns in the original file)

**Sheet: 7425**

| Reg. 7425: refrigerants |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The regulation swaps R-22 for R-422D in old rooftop units. R-422D spares the ozone layer but warms the climate more per pound. |   |   |   |   |   |   |   |
| A. Leaks by group of units, FY2026 |   |   |   |   |   |   |   |
|   | Group | Full charge (lb) | Leaked FY2026 (lb) | Leak rate | Units | Units leaking over 10% | What it shows |
|   | R-22 rooftop units, not yet retrofitted | 6748 | 958.4 | 0.142 | 66 | 32 | Comparison group: what the old units leak without the regulation |
|   | R-22 units retrofitted to R-422D (Reg. 7425) | 17483 | 2551 | 0.1459 | 176 | 103 | Leak at about the same rate. The retrofit did not fix leaks. |
|   | R-410A, end-of-life replacement | 13173 | 377 | 0.0286 | 116 | 7 | Not caused by any regulation in the series |
|   | R-134a chillers | 39662 | 378.5 | 0.0095 | 70 | 3 | Not affected by Reg. 7425 |
|   | R-410A, new under Reg. 7420 | 5244 | 253.4 | 0.0483 | 52 | 6 | Counted under Reg. 7420 |
|   | All units | 82310 | 4518.3 |   | 480 |   |   |
|   | "Recovered and returned to same unit" entries are not leaks and are left out. So are entries before 07/01/2025 and after 06/30/2026. |   |   |   |   |   |   |
| B. Results |   |   |   |   |   |   |   |
|   | Measure | FY2026 | 2027 to 2031 | How |   |   |   |
|   | Pounds leaked from retrofitted units | 2551 | 2447.56 | Renewal: 66 units still on R-22, at the rate they leak now, for the years each would be on R-422D |   |   |   |
|   | GHG with the regulation: as R-422D (t CO2e) | 2861.55 | 2745.51 |   |   |   |   |
|   | GHG without it: same pounds as R-22 (t CO2e) | 2036.52 | 1953.94 | Units would have stayed on reclaimed R-22 (HVAC Shop work plan note). Equal leaks assumed: rates of the two groups differ by less than half a point. |   |   |   |
|   | GHG effect (t CO2e) | 825.023 | 791.568 | Positive = the regulation adds to warming |   |   |   |
|   | R-22 kept out of the air (lb) | 2551 | 2447.56 | The ozone-layer benefit |   |   |   |
|   | the same in CFC-11 equivalent (lb) | 140.305 | 134.616 |   |   |   |   |
|   | Leak repair (7425.3) and certified recovery (7425.4) are counted at zero: federal Clean Air Act rules (40 CFR 82, Subpart F; outside the folder) already require both for R-22. |   |   |   |   |   |   |
|   | The leak-repair duty in 7425.3 covers ozone-depleting refrigerants only. Once a unit is moved to R-422D, 7425.3 no longer applies to it, although these units leak just as much (table A). |   |   |   |   |   |   |
|   | Not counted, no data: any loss of cooling efficiency after a retrofit. There are no before-and-after meter readings for these units. |   |   |   |   |   |   |
| C. Planned retrofits. Source: cooling\_and\_refrigerant\_records.xlsx, Planned R-22 retrofits, rows 5 to 70 |   |   |   |   |   |   |   |
| Unit ID | Site | Full charge (lb) | Planned year | Years counted to 2031 | Source row |   |   |
| 1041-01 | 1041 | 99 | 2027 | 4 | 5 |   |   |
| 1041-02 | 1041 | 101 | 2027 | 4 | 6 |   |   |
| 1041-03 | 1041 | 104 | 2027 | 4 | 7 |   |   |
| 1041-04 | 1041 | 92 | 2027 | 4 | 8 |   |   |
| 1063-01 | 1063 | 129 | 2027 | 4 | 9 |   |   |
| 1063-02 | 1063 | 129 | 2027 | 4 | 10 |   |   |
| 1063-03 | 1063 | 137 | 2027 | 4 | 11 |   |   |
| 1063-04 | 1063 | 125 | 2027 | 4 | 12 |   |   |
| 1290-01 | 1290 | 118 | 2027 | 4 | 13 |   |   |
| 1290-02 | 1290 | 108 | 2027 | 4 | 14 |   |   |
| 1290-03 | 1290 | 132 | 2027 | 4 | 15 |   |   |
| 1290-04 | 1290 | 129 | 2027 | 4 | 16 |   |   |
| 1316-01 | 1316 | 90 | 2027 | 4 | 17 |   |   |
| 1316-02 | 1316 | 97 | 2027 | 4 | 18 |   |   |
| 1316-03 | 1316 | 102 | 2027 | 4 | 19 |   |   |
| 1316-04 | 1316 | 96 | 2027 | 4 | 20 |   |   |
| 1013-01 | 1013 | 96 | 2028 | 3 | 21 |   |   |
| 1013-02 | 1013 | 99 | 2028 | 3 | 22 |   |   |
| 1013-03 | 1013 | 86 | 2028 | 3 | 23 |   |   |
| 1013-04 | 1013 | 86 | 2028 | 3 | 24 |   |   |
| 1019-01 | 1019 | 89 | 2028 | 3 | 25 |   |   |
| 1019-02 | 1019 | 90 | 2028 | 3 | 26 |   |   |
| 1019-03 | 1019 | 85 | 2028 | 3 | 27 |   |   |
| 1019-04 | 1019 | 92 | 2028 | 3 | 28 |   |   |
| 1114-01 | 1114 | 85 | 2028 | 3 | 29 |   |   |
| 1114-02 | 1114 | 90 | 2028 | 3 | 30 |   |   |
| 1114-03 | 1114 | 76 | 2028 | 3 | 31 |   |   |
| 1114-04 | 1114 | 78 | 2028 | 3 | 32 |   |   |
| 1114-05 | 1114 | 91 | 2028 | 3 | 33 |   |   |
| 1269-01 | 1269 | 84 | 2028 | 3 | 34 |   |   |
| 1269-02 | 1269 | 89 | 2028 | 3 | 35 |   |   |
| 1269-03 | 1269 | 74 | 2028 | 3 | 36 |   |   |
| 1269-04 | 1269 | 92 | 2028 | 3 | 37 |   |   |
| 1269-05 | 1269 | 85 | 2028 | 3 | 38 |   |   |
| 1030-01 | 1030 | 163 | 2029 | 2 | 39 |   |   |
| 1030-02 | 1030 | 150 | 2029 | 2 | 40 |   |   |

… (30 more rows in the original file)

**Sheet: 7425 units**

| Refrigerant equipment list with FY2026 leaks |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: cooling\_and\_refrigerant\_records.xlsx, Refrigerant units, rows 5 to 484. Last two columns add the pounds leaked, from the Service log sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Unit ID | Site | Equipment | Tons | Full charge (lb) | Original refrigerant | Current refrigerant | Retrofit date | Reason for current refrigerant | Leaked in FY2026 (lb) | Leak as % of charge | Source row |
| 1004-01 | 1004 | Packaged rooftop DX | 30 | 72 | R-22 | R-422D | 2024-07-03 | Reg. 7425 retrofit | 0 | 0 | 5 |
| 1004-02 | 1004 | Packaged rooftop DX | 30 | 65 | R-22 | R-422D | 2024-07-03 | Reg. 7425 retrofit | 14 | 0.2154 | 6 |
| 1004-03 | 1004 | Packaged rooftop DX | 30 | 68 | R-22 | R-422D | 2024-07-03 | Reg. 7425 retrofit | 13.5 | 0.1985 | 7 |
| 1004-04 | 1004 | Packaged rooftop DX | 30 | 68 | R-22 | R-422D | 2024-07-03 | Reg. 7425 retrofit | 0 | 0 | 8 |
| 1004-05 | 1004 | Packaged rooftop DX | 30 | 70 | R-22 | R-422D | 2024-07-03 | Reg. 7425 retrofit | 0 | 0 | 9 |
| 1004-06 | 1004 | Packaged rooftop DX | 30 | 63 | R-22 | R-422D | 2024-07-03 | Reg. 7425 retrofit | 6.2 | 0.0984 | 10 |
| 1007-01 | 1007 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 11 |
| 1007-02 | 1007 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 4.5 | 0.0405 | 12 |
| 1007-03 | 1007 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 13 |
| 1007-04 | 1007 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 14 |
| 1009-01 | 1009 | Chiller, water-cooled | 280 | 609 | R-134a | R-134a |   | (not given) | 0 | 0 | 15 |
| 1009-02 | 1009 | Chiller, water-cooled | 280 | 609 | R-134a | R-134a |   | (not given) | 0 | 0 | 16 |
| 1011-01 | 1011 | Packaged rooftop DX | 45 | 115 | R-410A | R-410A |   | End-of-life replacement | 5.7 | 0.0496 | 17 |
| 1011-02 | 1011 | Packaged rooftop DX | 45 | 112 | R-410A | R-410A |   | End-of-life replacement | 0 | 0 | 18 |
| 1011-03 | 1011 | Packaged rooftop DX | 45 | 98 | R-410A | R-410A |   | End-of-life replacement | 0 | 0 | 19 |
| 1011-04 | 1011 | Packaged rooftop DX | 45 | 121 | R-410A | R-410A |   | End-of-life replacement | 4.5 | 0.0372 | 20 |
| 1013-01 | 1013 | Packaged rooftop DX | 40 | 96 | R-22 | R-22 |   | (not given) | 0 | 0 | 21 |
| 1013-02 | 1013 | Packaged rooftop DX | 40 | 99 | R-22 | R-22 |   | (not given) | 50.9 | 0.5141 | 22 |
| 1013-03 | 1013 | Packaged rooftop DX | 40 | 86 | R-22 | R-22 |   | (not given) | 42.2 | 0.4907 | 23 |
| 1013-04 | 1013 | Packaged rooftop DX | 40 | 86 | R-22 | R-22 |   | (not given) | 37.6 | 0.4372 | 24 |
| 1018-01 | 1018 | Chiller, water-cooled | 200 | 444 | R-134a | R-134a |   | (not given) | 0 | 0 | 25 |
| 1018-02 | 1018 | Chiller, water-cooled | 200 | 444 | R-134a | R-134a |   | (not given) | 87.3 | 0.1966 | 26 |
| 1019-01 | 1019 | Packaged rooftop DX | 40 | 89 | R-22 | R-22 |   | (not given) | 0 | 0 | 27 |
| 1019-02 | 1019 | Packaged rooftop DX | 40 | 90 | R-22 | R-22 |   | (not given) | 0 | 0 | 28 |
| 1019-03 | 1019 | Packaged rooftop DX | 40 | 85 | R-22 | R-22 |   | (not given) | 0 | 0 | 29 |
| 1019-04 | 1019 | Packaged rooftop DX | 40 | 92 | R-22 | R-22 |   | (not given) | 0 | 0 | 30 |
| 1022-01 | 1022 | Chiller, water-cooled | 340 | 746 | R-134a | R-134a |   | (not given) | 0 | 0 | 31 |
| 1022-02 | 1022 | Chiller, water-cooled | 340 | 746 | R-134a | R-134a |   | (not given) | 0 | 0 | 32 |
| 1024-01 | 1024 | Chiller, water-cooled | 170 | 370 | R-134a | R-134a |   | (not given) | 0 | 0 | 33 |
| 1024-02 | 1024 | Chiller, water-cooled | 170 | 370 | R-134a | R-134a |   | (not given) | 0 | 0 | 34 |
| 1026-01 | 1026 | Chiller, air-cooled | 170 | 385 | R-134a | R-134a |   | (not given) | 0 | 0 | 35 |
| 1026-02 | 1026 | Chiller, air-cooled | 170 | 385 | R-134a | R-134a |   | (not given) | 0 | 0 | 36 |
| 1028-01 | 1028 | Packaged rooftop DX | 35 | 82 | R-410A | R-410A |   | End-of-life replacement | 0 | 0 | 37 |
| 1028-02 | 1028 | Packaged rooftop DX | 35 | 88 | R-410A | R-410A |   | End-of-life replacement | 4.7 | 0.0534 | 38 |
| 1028-03 | 1028 | Packaged rooftop DX | 35 | 79 | R-410A | R-410A |   | End-of-life replacement | 6 | 0.0759 | 39 |
| 1028-04 | 1028 | Packaged rooftop DX | 35 | 93 | R-410A | R-410A |   | End-of-life replacement | 5.6 | 0.0602 | 40 |
| 1028-05 | 1028 | Packaged rooftop DX | 35 | 81 | R-410A | R-410A |   | End-of-life replacement | 3.6 | 0.0444 | 41 |
| 1030-01 | 1030 | Packaged rooftop DX | 70 | 163 | R-22 | R-22 |   | (not given) | 0 | 0 | 42 |
| 1030-02 | 1030 | Packaged rooftop DX | 70 | 150 | R-22 | R-22 |   | (not given) | 16.1 | 0.1073 | 43 |
| 1030-03 | 1030 | Packaged rooftop DX | 70 | 152 | R-22 | R-22 |   | (not given) | 0 | 0 | 44 |
| 1030-04 | 1030 | Packaged rooftop DX | 70 | 166 | R-22 | R-22 |   | (not given) | 0 | 0 | 45 |
| 1033-01 | 1033 | Packaged rooftop DX | 35 | 85 | R-22 | R-22 |   | (not given) | 72.2 | 0.8494 | 46 |
| 1033-02 | 1033 | Packaged rooftop DX | 35 | 83 | R-22 | R-22 |   | (not given) | 29.4 | 0.3542 | 47 |
| 1033-03 | 1033 | Packaged rooftop DX | 35 | 78 | R-22 | R-22 |   | (not given) | 0 | 0 | 48 |
| 1033-04 | 1033 | Packaged rooftop DX | 35 | 90 | R-22 | R-22 |   | (not given) | 20 | 0.2222 | 49 |
| 1033-05 | 1033 | Packaged rooftop DX | 35 | 84 | R-22 | R-22 |   | (not given) | 0 | 0 | 50 |
| 1034-01 | 1034 | Packaged rooftop DX | 49 | 117 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 51 |
| 1034-02 | 1034 | Packaged rooftop DX | 49 | 117 | R-410A | R-410A |   | New, Reg. 7420 replacement | 5.1 | 0.0436 | 52 |
| 1034-03 | 1034 | Packaged rooftop DX | 49 | 117 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 53 |
| 1034-04 | 1034 | Packaged rooftop DX | 49 | 117 | R-410A | R-410A |   | New, Reg. 7420 replacement | 4.8 | 0.041 | 54 |
| 1038-01 | 1038 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 8.5 | 0.0766 | 55 |
| 1038-02 | 1038 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 56 |
| 1038-03 | 1038 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 8 | 0.0721 | 57 |
| 1038-04 | 1038 | Packaged rooftop DX | 46 | 111 | R-410A | R-410A |   | New, Reg. 7420 replacement | 0 | 0 | 58 |
| 1041-01 | 1041 | Packaged rooftop DX | 40 | 99 | R-22 | R-22 |   | (not given) | 23.4 | 0.2364 | 59 |
| 1041-02 | 1041 | Packaged rooftop DX | 40 | 101 | R-22 | R-22 |   | (not given) | 0 | 0 | 60 |
| 1041-03 | 1041 | Packaged rooftop DX | 40 | 104 | R-22 | R-22 |   | (not given) | 0 | 0 | 61 |

… (423 more rows in the original file)

**Sheet: Service log**

| Refrigerant service log (copy) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: cooling\_and\_refrigerant\_records.xlsx, Service log, rows 5 to 641. Unchanged, plus one column that marks what counts as a FY2026 leak. |   |   |   |   |   |   |   |   |   |   |
| Date | Work order | Unit ID | Site | Refrigerant | Action | Pounds | Tech | Remarks | Leak in FY2026 (lb) | Source row |
| 2025-01-05 | WO-412022 | 1261-02 | 1261 | R-410A | Added | 3.4 | TW | leak not found, recheck | 0 | 5 |
| 2025-01-07 | WO-412076 | 1291-02 | 1291 | R-422D | Added | 13.2 | KO | no cooling call | 0 | 6 |
| 2025-01-08 | WO-412122 | 1314-05 | 1314 | R-422D | Added | 8.6 | RM | brazed joint repaired | 0 | 7 |
| 2025-01-09 | WO-412156 | 1058-02 | 1058 | R-410A | Added | 3.9 | RM | no cooling call | 0 | 8 |
| 2025-01-09 | WO-412210 | 1122-05 | 1122 | R-422D | Added | 19.3 | RM | low charge alarm | 0 | 9 |
| 2025-01-09 | WO-412267 | 1299-01 | 1299 | R-410A | Added | 7.5 | DJ | PM top-off | 0 | 10 |
| 2025-01-11 | WO-412277 | 1033-05 | 1033 | R-22 | Added | 20.8 | RM | PM top-off | 0 | 11 |
| 2025-01-12 | WO-412293 | 1214-04 | 1214 | R-22 | Added | 19.1 | DJ | condenser coil pinhole | 0 | 12 |
| 2025-01-12 | WO-412330 | 1260-03 | 1260 | R-422D | Added | 9.1 | DJ | leak not found, recheck | 0 | 13 |
| 2025-01-13 | WO-412373 | 1101-04 | 1101 | R-410A | Added | 3.6 | RM | flare nut | 0 | 14 |
| 2025-01-13 | WO-412399 | 1176-03 | 1176 | R-422D | Added | 28.9 | KO | low charge alarm | 0 | 15 |
| 2025-01-19 | WO-412436 | 1041-02 | 1041 | R-22 | Added | 34.2 | KO | flare nut | 0 | 16 |
| 2025-01-21 | WO-412457 | 1163-05 | 1163 | R-422D | Added | 5 | KO | leak not found, recheck | 0 | 17 |
| 2025-01-22 | WO-412476 | 1110-03 | 1110 | R-422D | Added | 7.4 | KO | condenser coil pinhole | 0 | 18 |
| 2025-01-25 | WO-412502 | 1334-02 | 1334 | R-410A | Added | 7.3 | TW | leak not found, recheck | 0 | 19 |
| 2025-01-26 | WO-412523 | 1091-05 | 1091 | R-22 | Added | 17.8 | LS | PM top-off | 0 | 20 |
| 2025-01-26 | WO-412555 | 1172-04 | 1172 | R-422D | Added | 6.2 | RM | condenser coil pinhole | 0 | 21 |
| 2025-01-27 | WO-412602 | 1129-02 | 1129 | R-422D | Added | 19.9 | KO | suction line rub-through, repaired | 0 | 22 |
| 2025-01-27 | WO-412630 | 1129-02 | 1129 | R-422D | Recovered and returned to same unit | 77.2 | KO | pumped down for repair, same charge put back | 0 | 23 |
| 2025-01-28 | WO-412666 | 1007-01 | 1007 | R-410A | Added | 7.1 | LS | low charge alarm | 0 | 24 |
| 2025-01-28 | WO-412725 | 1163-01 | 1163 | R-422D | Added | 11.2 | LS | PM top-off | 0 | 25 |
| 2025-01-29 | WO-412731 | 1127-04 | 1127 | R-422D | Added | 7.2 | RM | low charge alarm | 0 | 26 |
| 2025-01-30 | WO-412736 | 1110-04 | 1110 | R-422D | Added | 17.2 | LS | brazed joint repaired | 0 | 27 |
| 2025-01-31 | WO-412778 | 1172-06 | 1172 | R-422D | Added | 9.2 | KO | leak not found, recheck | 0 | 28 |
| 2025-02-02 | WO-412786 | 1007-02 | 1007 | R-410A | Added | 8.3 | DJ | leak not found, recheck | 0 | 29 |
| 2025-02-04 | WO-412791 | 1034-02 | 1034 | R-410A | Added | 10.7 | LS | condenser coil pinhole | 0 | 30 |
| 2025-02-04 | WO-412851 | 1312-04 | 1312 | R-422D | Added | 17.2 | TW | brazed joint repaired | 0 | 31 |
| 2025-02-06 | WO-412862 | 1058-04 | 1058 | R-410A | Added | 2.5 | LS | suction line rub-through, repaired | 0 | 32 |
| 2025-02-06 | WO-412914 | 1119-02 | 1119 | R-422D | Added | 32.7 | RM | flare nut | 0 | 33 |
| 2025-02-07 | WO-412953 | 1004-05 | 1004 | R-422D | Added | 8.1 | TW | low charge alarm | 0 | 34 |
| 2025-02-08 | WO-412956 | 1224-01 | 1224 | R-422D | Added | 10.9 | DJ | schrader core | 0 | 35 |
| 2025-02-09 | WO-413004 | 1063-02 | 1063 | R-22 | Added | 20.5 | KO | PM top-off | 0 | 36 |
| 2025-02-09 | WO-413031 | 1269-01 | 1269 | R-22 | Added | 19.8 | DJ | shaft seal | 0 | 37 |
| 2025-02-10 | WO-413043 | 1084-04 | 1084 | R-422D | Added | 9.1 | LS | shaft seal | 0 | 38 |
| 2025-02-10 | WO-413058 | 1084-04 | 1084 | R-422D | Recovered and returned to same unit | 60.4 | LS | pumped down for repair, same charge put back | 0 | 39 |
| 2025-02-11 | WO-413107 | 1205-01 | 1205 | R-410A | Added | 5.3 | KO | PM top-off | 0 | 40 |
| 2025-02-12 | WO-413117 | 1041-03 | 1041 | R-22 | Added | 21.8 | LS | condenser coil pinhole | 0 | 41 |
| 2025-02-14 | WO-413154 | 1288-05 | 1288 | R-422D | Added | 17.2 | TW | shaft seal | 0 | 42 |
| 2025-02-16 | WO-413168 | 1260-01 | 1260 | R-422D | Added | 9 | LS | low charge alarm | 0 | 43 |
| 2025-02-16 | WO-413191 | 1312-03 | 1312 | R-422D | Added | 14.1 | RM | schrader core | 0 | 44 |
| 2025-02-17 | WO-413245 | 1290-01 | 1290 | R-22 | Added | 26.9 | KO | brazed joint repaired | 0 | 45 |
| 2025-02-17 | WO-413266 | 1332-03 | 1332 | R-410A | Added | 2.8 | LS | shaft seal | 0 | 46 |
| 2025-02-17 | WO-413272 | 1332-03 | 1332 | R-410A | Recovered and returned to same unit | 74.2 | LS | pumped down for repair, same charge put back | 0 | 47 |
| 2025-02-18 | WO-413289 | 1319-01 | 1319 | R-422D | Added | 14.2 | TW | flare nut | 0 | 48 |
| 2025-02-20 | WO-413294 | 1060-04 | 1060 | R-422D | Added | 10.5 | LS | condenser coil pinhole | 0 | 49 |
| 2025-02-20 | WO-413299 | 1084-03 | 1084 | R-422D | Added | 4.8 | RM | PM top-off | 0 | 50 |
| 2025-02-20 | WO-413343 | 1299-02 | 1299 | R-410A | Added | 2.9 | RM | no cooling call | 0 | 51 |
| 2025-02-24 | WO-413390 | 1173-03 | 1173 | R-410A | Added | 3.8 | KO | condenser coil pinhole | 0 | 52 |
| 2025-02-24 | WO-413395 | 1173-03 | 1173 | R-410A | Recovered and returned to same unit | 45.3 | KO | pumped down for repair, same charge put back | 0 | 53 |
| 2025-02-25 | WO-413416 | 1114-05 | 1114 | R-22 | Added | 10.7 | DJ | brazed joint repaired | 0 | 54 |
| 2025-02-25 | WO-413446 | 1242-02 | 1242 | R-410A | Added | 5.2 | TW | schrader core | 0 | 55 |
| 2025-02-25 | WO-413465 | 1242-02 | 1242 | R-410A | Recovered and returned to same unit | 52 | TW | pumped down for repair, same charge put back | 0 | 56 |
| 2025-02-26 | WO-413472 | 1290-03 | 1290 | R-22 | Added | 38.1 | TW | no cooling call | 0 | 57 |
| 2025-02-26 | WO-413503 | 1321-03 | 1321 | R-422D | Added | 13.2 | LS | shaft seal | 0 | 58 |
| 2025-02-28 | WO-413512 | 1129-01 | 1129 | R-422D | Added | 12.6 | DJ | suction line rub-through, repaired | 0 | 59 |
| 2025-03-01 | WO-413551 | 1078-04 | 1078 | R-410A | Added | 6.5 | DJ | suction line rub-through, repaired | 0 | 60 |
| 2025-03-01 | WO-413602 | 1101-03 | 1101 | R-410A | Added | 3.8 | DJ | schrader core | 0 | 61 |

… (580 more rows in the original file)

**Sheet: 7430**

| Reg. 7430: indoor water fixtures |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Metered savings are real at the tap. Most of that water was already being treated and returned to Lake Mead. |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Measure | FY2026 | 2027 to 2031 | How |   |   |   |   |   |   |   |   |
|   | Water at the meter (million gal) | -64.48 | -36.079 | Renewal: planned sites only, times years counted. Finished fixtures stay in place either way. |   |   |   |   |   |   |   |   |
|   | of which drinking water, Colorado River | -64.205 | -35.329 |   |   |   |   |   |   |   |   |   |
|   | of which District wells | -0.275 | -0.75 |   |   |   |   |   |   |   |   |   |
|   | of which used to drain to Lake Mead plants | -62.228 | -32.195 | This water came back. Saving it at the tap does not add to the supply. |   |   |   |   |   |   |   |   |
|   | Net water use (million gal) | -2.252 | -3.884 | Only sites on septic or evaporation ponds |   |   |   |   |   |   |   |   |
|   | Share of metered saving that lasts | 0.0349 | 0.1077 |   |   |   |   |   |   |   |   |   |
|   | Gas saved (therms) | -71256 | -39611 | Less hot water to heat |   |   |   |   |   |   |   |   |
|   | GHG (t CO2e) | -378.369 | -210.334 |   |   |   |   |   |   |   |   |   |
|   | Not counted, no data: power to pump and treat water; fixtures that would have worn out and been replaced with lower-flow ones anyway. The second means the figures may be somewhat high. |   |   |   |   |   |   |   |   |   |   |   |
| A. Finished sites. Source: water\_and\_landscape\_records.xlsx, Indoor fixtures, rows 5 to 100 |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Completed | Fixtures | Use before (kgal/yr) | Use after (kgal/yr) | Gas saved (therms/yr) | Water saved (kgal/yr) | Wastewater to (register) | Water supply (register) | Drains to Lake Mead? (1/0) | Lasting saving (kgal/yr) | Source row |
| 1004 | Centennial Ridge ES | 2023-08-06 | 212 | 1633 | 1207 | 458 | 426 | On-site septic | Las Vegas Valley Water District | 0 | 426 | 5 |
| 1007 | McCullough ES | 2025-06-18 | 157 | 2056 | 1484 | 613 | 572 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 6 |
| 1009 | Arroyo Grande HS | 2020-12-26 | 241 | 7471 | 5501 | 2223 | 1970 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 7 |
| 1015 | Bonanza Trail ES | 2023-12-05 | 42 | 2122 | 1527 | 750 | 595 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 8 |
| 1024 | Keystone MS | 2017-08-13 | 232 | 2240 | 1692 | 557 | 548 | City of Henderson WRF | City of Henderson | 1 | 0 | 9 |
| 1028 | Hollywood East ES | 2018-12-05 | 168 | 1850 | 1347 | 550 | 503 | City of Henderson WRF | City of Henderson | 1 | 0 | 10 |
| 1033 | Blue Diamond Wash ES | 2020-08-01 | 46 | 1323 | 1028 | 329 | 295 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 11 |
| 1036 | Pebble Creek ES | 2022-06-15 | 247 | 2101 | 1586 | 600 | 515 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 12 |
| 1038 | Lake Mead East ES | 2025-06-18 | 135 | 2126 | 1583 | 546 | 543 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 13 |
| 1041 | Flamingo Wash ES | 2025-06-18 | 224 | 2162 | 1626 | 564 | 536 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 14 |
| 1047 | Sahara West HS | 2023-12-02 | 39 | 4340 | 3237 | 1343 | 1103 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 15 |
| 1052 | Las Colinas ES | 2025-06-18 | 60 | 1781 | 1364 | 464 | 417 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 16 |
| 1056 | Railroad Pass MS | 2020-06-02 | 143 | 3243 | 2253 | 1229 | 990 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 17 |
| 1060 | Windmill ES | 2019-06-24 | 212 | 1365 | 943 | 509 | 422 | City of Henderson WRF | City of Henderson | 1 | 0 | 18 |
| 1067 | Cheyenne Wash ES | 2019-07-16 | 76 | 2099 | 1449 | 729 | 650 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 19 |
| 1073 | Lakeview Terrace HS | 2024-06-11 | 195 | 6398 | 4420 | 2185 | 1978 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 20 |
| 1078 | Charleston Park ES | 2020-08-03 | 199 | 1649 | 1198 | 542 | 451 | On-site septic | Las Vegas Valley Water District | 0 | 451 | 21 |
| 1080 | Cottonwood Flat School | 2017-06-06 | 192 | 399 | 300 | 121 | 99 | Evaporation ponds (town) | Local wells (district-owned) | 0 | 99 | 22 |
| 1082 | Stephanie ES | 2020-06-04 | 223 | 1533 | 1071 | 472 | 462 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 23 |
| 1088 | Cadence HS | 2018-12-20 | 109 | 5956 | 4355 | 1987 | 1601 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 24 |
| 1091 | Lone Mountain ES | 2018-07-09 | 222 | 2350 | 1793 | 701 | 557 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 25 |
| 1095 | Quail Run ES | 2018-12-01 | 230 | 2435 | 1776 | 781 | 659 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 26 |
| 1098 | Rainbow Crest HS | 2020-07-24 | 42 | 5240 | 3968 | 1451 | 1272 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 27 |
| 1101 | Lee Canyon Road ES | 2019-07-01 | 83 | 1906 | 1317 | 632 | 589 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 28 |
| 1105 | Mission Hills ES | 2024-08-07 | 77 | 1895 | 1355 | 635 | 540 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 29 |
| 1109 | Seven Hills MS | 2020-06-13 | 64 | 4245 | 3089 | 1321 | 1156 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 30 |
| 1110 | Paloverde ES | 2020-06-19 | 140 | 1405 | 981 | 515 | 424 | City of Henderson WRF | City of Henderson | 1 | 0 | 31 |
| 1114 | Twin Lakes ES | 2022-06-26 | 199 | 2072 | 1577 | 530 | 495 | City of Henderson WRF | City of Henderson | 1 | 0 | 32 |
| 1116 | Sunrise Bench HS | 2018-08-13 | 184 | 5513 | 3956 | 1877 | 1557 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 33 |
| 1122 | Black Ridge ES | 2024-08-23 | 80 | 1323 | 917 | 492 | 406 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 34 |
| 1123 | Corn Creek MS | 2022-07-02 | 100 | 3548 | 2698 | 885 | 850 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 35 |
| 1124 | Calico Basin MS | 2016-07-21 | 208 | 3738 | 2762 | 1102 | 976 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 36 |
| 1127 | Ann Meadows ES | 2021-07-07 | 178 | 1813 | 1290 | 652 | 523 | City of Henderson WRF | City of Henderson | 1 | 0 | 37 |
| 1129 | Phainopepla ES | 2025-06-27 | 81 | 1567 | 1210 | 352 | 357 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 38 |
| 1133 | Oakey ES | 2021-06-04 | 81 | 1685 | 1174 | 477 | 511 | City of North Las Vegas WRF | City of North Las Vegas | 1 | 0 | 39 |
| 1135 | Hacienda ES | 2017-08-18 | 94 | 2123 | 1486 | 716 | 637 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 40 |
| 1139 | Alexander Road ES | 2019-08-21 | 106 | 1505 | 1145 | 399 | 360 | City of Henderson WRF | City of Henderson | 1 | 0 | 41 |
| 1144 | Washington Grove MS | 2024-08-22 | 126 | 2748 | 1983 | 857 | 765 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 42 |
| 1149 | Mule Spring School | 2022-12-20 | 247 | 198 | 152 | 54 | 46 | Evaporation ponds (town) | Local wells (district-owned) | 0 | 46 | 43 |
| 1151 | Wigwam ES | 2016-07-27 | 129 | 2234 | 1716 | 497 | 518 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 44 |
| 1157 | Nighthawk MS | 2022-07-24 | 95 | 3081 | 2355 | 711 | 726 | City of Henderson WRF | City of Henderson | 1 | 0 | 45 |
| 1159 | Arville ES | 2022-12-11 | 137 | 1835 | 1352 | 601 | 483 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 46 |
| 1169 | Desert Willow MS | 2024-12-13 | 61 | 3731 | 2582 | 1182 | 1149 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 47 |
| 1172 | Creosote ES | 2018-06-21 | 132 | 1267 | 911 | 352 | 356 | City of Las Vegas WPCF | Las Vegas Valley Water District | 1 | 0 | 48 |
| 1173 | Gowan ES | 2018-06-27 | 218 | 1351 | 1012 | 387 | 339 | Clark County WRD, Flamingo | Las Vegas Valley Water District | 1 | 0 | 49 |

… (76 more rows in the original file)

**Sheet: 7432**

| Reg. 7432: turf replacement |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Irrigation water soaks in or evaporates and does not come back, so all of this saving lasts, whatever the source. |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Water, by source (million gal) | FY2026 | 2027 to 2031 | 2027 to 2031, before allowing for state law | How |   |   |   |   |   |   |   |
|   | Drinking water, Colorado River | -183.127 | -78.5261 | -167.027 | Benefits statement counts this line only |   |   |   |   |   |   |   |
|   | Reclaimed | -44.7043 | 0 | 0 | Reclaimed water left unused flows on to Lake Mead, so this is a real saving |   |   |   |   |   |   |   |
|   | District wells | -3.1185 | -13.464 | -13.464 |   |   |   |   |   |   |   |   |
|   | Net water use (million gal) | -230.95 | -91.9901 | -180.491 | The same as the meter figure: none of it comes back |   |   |   |   |   |   |   |
|   | Other effects | To June 30, 2026 | Planned 2027 to 2030 |   | How |   |   |   |   |   |   |   |
|   | Mature trees removed | 880 | not recorded |   | The regulation says to keep trees where drip can serve them (7432.5) |   |   |   |   |   |   |   |
|   | Areas where trees were removed | 68 | not recorded |   | Out of 105 areas |   |   |   |   |   |   |   |
|   | Synthetic turf laid (sq ft) | 793400 | 341400 |   | No surface temperature readings exist (A. Gilbert email 11/05/2026) |   |   |   |   |   |   |   |
|   | of which kindergarten yards (sq ft) | 229900 | none listed |   | Four yards. 7432.4 says playground turf is kept. |   |   |   |   |   |   |   |
|   | Synthetic turf planned on fields in active use (areas) |   | 5 |   | All five are listed with regular student or community use |   |   |   |   |   |   |   |
|   | State law. Nevada Assembly Bill 356 (2021; outside the folder) bars the use of Colorado River water on nonfunctional turf at properties other than single-family homes from January 1, 2027. |   |   |   |   |   |   |   |   |   |   |   |
|   | R-1240 section 3 takes state law as it stands. So planned ornamental areas on drinking water would lose their irrigation with or without Reg. 7432, and column D counts them at zero. Column E shows the figure if the law did not apply. |   |   |   |   |   |   |   |   |   |   |   |
|   | The law is not applied to wells, or to the five practice fields, which are in recreational use. FY2026 falls before the law's date, so FY2026 is counted in full. Legal reading to be confirmed by the General Counsel. |   |   |   |   |   |   |   |   |   |   |   |
|   | GHG: no figure. Nothing on file for turf manufacture, lost tree carbon, mowing fuel or pumping. |   |   |   |   |   |   |   |   |   |   |   |
|   | Gallons per square foot are District averages, not meters on each area. |   |   |   |   |   |   |   |   |   |   |   |
|   | Reclaimed areas are taken as recorded. One (site 1018) was removed in 2018, before the main field there moved to reclaimed water in 2022. |   |   |   |   |   |   |   |   |   |   |   |
| A. Finished areas. Source: water\_and\_landscape\_records.xlsx, Turf replaced, rows 5 to 109 |   |   |   |   |   |   |   |   |   |   |   |   |
| Work finished before FY2026 counts for a full year. Three areas finished in October and November 2025 count from the day after completion (R-1240 section 3). |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Area | Turf removed (sq ft) | Irrigated with | Saved per full year (kgal) | Replaced by | Mature trees removed | Completed | Saving rate (gal/sq ft) | Share of FY2026 | Saved in FY2026 (kgal) | Source row |
| 1227 | Craig Junction ES | Overflow field | 36700 | Potable | 2679.1 | Synthetic turf | 0 | 2018-02-14 | 73 | 1 | 2679.1 | 5 |
| 1119 | Eldorado Valley MS/HS | Entry lawn | 25300 | Potable | 1391.5 | Desert landscape | 0 | 2018-02-20 | 55 | 1 | 1391.5 | 6 |
| 1233 | Pittman ES | Bus loop median | 13200 | Potable | 726 | Desert landscape | 22 | 2018-04-01 | 55 | 1 | 726 | 7 |
| 1311 | Boulder Highway ES | Lower play field | 62400 | Potable | 4555.2 | Synthetic turf | 13 | 2018-04-02 | 73 | 1 | 4555.2 | 8 |
| 1273 | Elkhorn HS | Courtyard | 53500 | Reclaimed | 2942.5 | Desert landscape | 13 | 2018-04-06 | 55 | 1 | 2942.5 | 9 |
| 1018 | Jones Park MS | Retention basin edge | 73000 | Reclaimed | 4015 | Desert landscape | 0 | 2018-04-25 | 55 | 1 | 4015 | 10 |
| 1013 | Tule Flats ES | Courtyard | 22900 | Potable | 1259.5 | Desert landscape | 9 | 2018-06-04 | 55 | 1 | 1259.5 | 11 |
| 1309 | Red Tail ES | Admin building lawn | 32900 | Potable | 1809.5 | Desert landscape | 0 | 2018-06-26 | 55 | 1 | 1809.5 | 12 |
| 1308 | Horizon Ridge ES | Courtyard | 46600 | Potable | 2563 | Desert landscape | 19 | 2018-06-28 | 55 | 1 | 2563 | 13 |
| 1176 | Kyle Wash MS | Entry lawn | 12200 | Potable | 671 | Desert landscape | 16 | 2018-10-11 | 55 | 1 | 671 | 14 |
| 1091 | Lone Mountain ES | Lower play field | 59000 | Potable | 4307 | Synthetic turf | 9 | 2018-11-11 | 73 | 1 | 4307 | 15 |
| 1233 | Pittman ES | Entry lawn | 33300 | Potable | 1831.5 | Desert landscape | 17 | 2018-11-14 | 55 | 1 | 1831.5 | 16 |
| 1091 | Lone Mountain ES | Parking islands | 32700 | Potable | 1798.5 | Desert landscape | 19 | 2018-11-26 | 55 | 1 | 1798.5 | 17 |
| 1165 | Burrowing Owl ES | Street frontage | 14500 | Potable | 797.5 | Desert landscape | 14 | 2019-02-08 | 55 | 1 | 797.5 | 18 |
| 1233 | Pittman ES | Retention basin edge | 23500 | Potable | 1292.5 | Desert landscape | 17 | 2019-02-13 | 55 | 1 | 1292.5 | 19 |
| 1050 | Paradise Palms ES | Bus loop median | 19900 | Potable | 1094.5 | Desert landscape | 19 | 2019-02-20 | 55 | 1 | 1094.5 | 20 |
| 1011 | Rhodes Crossing ES | Parking islands | 9500 | Potable | 522.5 | Desert landscape | 0 | 2019-02-27 | 55 | 1 | 522.5 | 21 |
| 1269 | Galleria North ES | Lower play field | 49700 | Potable | 3628.1 | Synthetic turf | 12 | 2019-04-13 | 73 | 1 | 3628.1 | 22 |
| 1041 | Flamingo Wash ES | Bus loop median | 15600 | Potable | 858 | Desert landscape | 0 | 2019-06-18 | 55 | 1 | 858 | 23 |
| 1101 | Lee Canyon Road ES | Slope behind gym | 48000 | Potable | 2640 | Desert landscape | 0 | 2019-10-22 | 55 | 1 | 2640 | 24 |
| 1308 | Horizon Ridge ES | Retention basin edge | 25100 | Potable | 1380.5 | Desert landscape | 0 | 2019-10-25 | 55 | 1 | 1380.5 | 25 |
| 1255 | Southwest Transportation Yard | Slope behind gym | 32800 | Potable | 1804 | Desert landscape | 0 | 2019-11-01 | 55 | 1 | 1804 | 26 |
| 1321 | Grand Teton ES | Perimeter strip | 42200 | Potable | 2321 | Desert landscape | 8 | 2019-11-04 | 55 | 1 | 2321 | 27 |
| 1105 | Mission Hills ES | Entry lawn | 46700 | Potable | 2568.5 | Desert landscape | 11 | 2019-11-19 | 55 | 1 | 2568.5 | 28 |
| 1288 | Bighorn ES | Kindergarten yard | 47600 | Potable | 3474.8 | Synthetic turf | 7 | 2019-11-22 | 73 | 1 | 3474.8 | 29 |
| 1177 | Arville Service Center | Entry lawn | 50400 | Potable | 2772 | Desert landscape | 7 | 2019-11-28 | 55 | 1 | 2772 | 30 |
| 1144 | Washington Grove MS | Entry lawn | 51100 | Potable | 2810.5 | Desert landscape | 11 | 2020-02-03 | 55 | 1 | 2810.5 | 31 |
| 1312 | Mountains Edge ES | Parking islands | 37000 | Potable | 2035 | Desert landscape | 0 | 2020-02-11 | 55 | 1 | 2035 | 32 |
| 1231 | Russell Road ES | Slope behind gym | 23600 | Potable | 1298 | Desert landscape | 0 | 2020-04-09 | 55 | 1 | 1298 | 33 |
| 1332 | Calico Ridge ES | Bus loop median | 10300 | Potable | 566.5 | Desert landscape | 12 | 2020-04-11 | 55 | 1 | 566.5 | 34 |
| 1015 | Bonanza Trail ES | Street frontage | 39500 | Potable | 2172.5 | Desert landscape | 13 | 2020-04-14 | 55 | 1 | 2172.5 | 35 |
| 1251 | Cactus Wren HS | Street frontage | 32600 | Potable | 1793 | Desert landscape | 12 | 2020-06-08 | 55 | 1 | 1793 | 36 |
| 1058 | Technical Training Annex | Street frontage | 38500 | Potable | 2117.5 | Desert landscape | 19 | 2020-11-13 | 55 | 1 | 2117.5 | 37 |
| 1013 | Tule Flats ES | Bus loop median | 46500 | Potable | 2557.5 | Desert landscape | 0 | 2020-11-25 | 55 | 1 | 2557.5 | 38 |
| 1277 | Green Valley East ES | Lower play field | 32200 | Potable | 2350.6 | Synthetic turf | 23 | 2021-02-14 | 73 | 1 | 2350.6 | 39 |
| 1179 | Beverly Green MS | Admin building lawn | 13000 | Potable | 715 | Desert landscape | 0 | 2021-02-20 | 55 | 1 | 715 | 40 |
| 1312 | Mountains Edge ES | Retention basin edge | 11200 | Potable | 616 | Desert landscape | 21 | 2021-04-15 | 55 | 1 | 616 | 41 |

… (102 more rows in the original file)

**Sheet: 7434**

| Reg. 7434: reclaimed water on athletic fields |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reclaimed water comes from the valley treatment plants. If it were not used on fields it would flow back to Lake Mead. |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |
|   | Water, by source (million gal) | FY2026 | 2027 to 2031 | How |   |   |   |   |
|   | Drinking water, Colorado River | -125.794 | -114.756 | Benefits statement counts this line only |   |   |   |   |
|   | Reclaimed | 136.004 | 123.939 | More is needed than before, to wash salt below the roots (7434.3) |   |   |   |   |
|   | Net water use (million gal) | 10.21 | 9.183 | Positive = the regulation uses more water than it saves |   |   |   |   |
|   | Extra water as a share of what it replaced | 0.0812 | 0.08 |   |   |   |   |   |
|   | Renewal counts the three planned conversions only. Fields already converted are taken to stay on reclaimed water if the regulation expires. |   |   |   |   |   |   |   |
|   | Not counted, no data: difference in pumping and treatment power; salt and nutrient effects on soil and groundwater; summer peak relief on the drinking water system. |   |   |   |   |   |   |   |
| A. Converted fields. Source: water\_and\_landscape\_records.xlsx, Reclaimed water fields, rows 5 to 13 |   |   |   |   |   |   |   |   |
| Site | Name | Field area (sq ft) | Switched | Drinking water before (kgal/yr) | Reclaimed now (kgal/yr) | Extra water (kgal/yr) | Extra (%) | Source row |
| 1009 | Arroyo Grande HS | 180000 | 2022-03-13 | 13073 | 13910 | 837 | 0.064 | 5 |
| 1018 | Jones Park MS | 213000 | 2022-10-27 | 15372 | 16556 | 1184 | 0.077 | 6 |
| 1086 | Sunset Mesa MS | 179000 | 2018-11-02 | 13275 | 14505 | 1230 | 0.0927 | 7 |
| 1116 | Sunrise Bench HS | 182000 | 2021-11-12 | 12936 | 13916 | 980 | 0.0758 | 8 |
| 1123 | Corn Creek MS | 197000 | 2017-10-22 | 14915 | 15985 | 1070 | 0.0717 | 9 |
| 1124 | Calico Basin MS | 218000 | 2016-11-16 | 16260 | 17872 | 1612 | 0.0991 | 10 |
| 1273 | Elkhorn HS | 178000 | 2017-03-21 | 12568 | 13755 | 1187 | 0.0944 | 11 |
| 1325 | Tortoise Ridge MS | 213000 | 2016-11-08 | 15166 | 16392 | 1226 | 0.0808 | 12 |
| 1328 | Providence North MS | 166000 | 2016-11-08 | 12229 | 13113 | 884 | 0.0723 | 13 |
| B. Planned conversions. Source: water\_and\_landscape\_records.xlsx, Planned reclaimed, rows 5 to 7 |   |   |   |   |   |   |   |   |
| Site | Name | Field area (sq ft) | Planned year | Drinking water now (kgal/yr) | Reclaimed after (kgal/yr, est.) | Years counted to 2031 | Source row |   |
| 1245 | Commerce Street MS | 164000 | 2027 | 11972 | 12930 | 4 | 5 |   |
| 1076 | Saltbush MS | 184000 | 2028 | 13432 | 14507 | 3 | 6 |   |
| 1056 | Railroad Pass MS | 182000 | 2029 | 13286 | 14349 | 2 | 7 |   |

… (6 more sheets in the original file: 7440, 7450, 7405 7445 7455, Rates, Trial, Checks)

## 7400\_series\_impact\_report.docx

[Open the file](output/7400_series_impact_report.docx) · Word document, 95 KB

*Review under Procedure R-1240, for the Policy Committee meeting of December 1, 2026. Environmental Policy & Sustainability, Las Vegas Basin School District. November 23, 2026.*

**The series saves a lot of water, nearly all of it by replacing turf. Taken together, it made almost no difference to greenhouse gases in FY2026.** The 85,904-ton reduction in the October benefits statement is not supported by the evidence.

- **Water.** In FY2026 the series saved about 245 million gallons that would otherwise have been used up. The statement says 404 million, but it counts water that returns to Lake Mead anyway and leaves out the reclaimed water used on fields.

- **Greenhouse gases.** FY2026 emissions were about what they would have been with no regulations. The best estimate is 250 tons higher, and measurement error alone could make it anywhere from 1,300 lower to 1,800 higher. District electricity, gas and bus fuel produce about 117,500 tons a year.

- **If all are renewed, 2027 to 2031.** About 18,000 tons and 112 million gallons saved. All of that emission gain comes from turning buildings down at night and on weekends (7410).

- **Doing harm.** Air flushing (7415) adds as much greenhouse gas as 7410 saves. Reclaimed water on fields (7434) uses more water than it replaces. Cooling replacement (7420) and the refrigerant swap (7425) each help one thing and add to emissions.

- **Doing nothing we can find.** Renewable electricity (7450) changes no emissions. Two regulations (7445 and 7455) have no records, so their effect cannot be known.

**Table 1. Each regulation: FY2026, and what renewal changes over 2027 to 2031**

|          |                               |                 | **Greenhouse gases (tons)** |             | **Net water use (million gal)** |             |                    |
|----------|-------------------------------|-----------------|-----------------------------|-------------|---------------------------------|-------------|--------------------|
| **Reg.** | **What it covers**            | **Verdict**     | **FY2026**                  | **2027–31** | **FY2026**                      | **2027–31** | **How sure**       |
| 7410     | Night and weekend setback     | Helps           | −10,700                     | −53,300     | −2.7                            | −13.5       | Medium             |
| 7415     | Outdoor air flushing, filters | Harms           | +10,900                     | +54,500     | +4.2                            | +21.2       | Medium             |
| 7420     | Waterless cooling             | Mixed           | +4,000                      | +4,300      | −21.8                           | −23.3       | High; plans medium |
| 7425     | Refrigerants                  | Mixed           | +830                        | +790        | 0                               | 0           | Medium             |
| 7430     | Indoor water fixtures         | Helps a little  | −380                        | −210        | −2.3                            | −3.9        | Medium             |
| 7432     | Turf replacement              | Helps water     | No data                     | No data     | −231                            | −92.0       | Medium; plans low  |
| 7434     | Reclaimed water on fields     | Harms           | No data                     | No data     | +10.2                           | +9.2        | High; plans medium |
| 7440     | Vehicle idling                | Helps a little  | −35                         | −180        | 0                               | 0           | Medium             |
| 7450     | Renewable electricity         | No effect       | 0                           | 0           | 0                               | 0           | High; solar medium |
| 7445     | Yard equipment, ozone days    | Unknown         | No data                     | No data     | No data                         | No data     | Cannot be known    |
| 7455     | Green purchasing              | Unknown         | No data                     | No data     | No data                         | No data     | Cannot be known    |
| 7405     | General provisions            | None of its own | 0                           | 0           | 0                               | 0           | High               |
|          | **Whole series\***            |                 | **+250**                    | **−18,000** | **−245**                        | **−112**    | **Medium**         |

Minus means less, plus means more. Tons are metric tons of CO2 equivalent. Net water use leaves out water that drains to a valley treatment plant, because it is cleaned and returned to Lake Mead. \*The lines do not add to the total: 7410 and 7415 work on the same equipment.

#### What each regulation does

##### 7410. Night and weekend setback: cuts emissions

Setback ran at 88 of 138 sites in FY2026 and avoided about 10,700 tons and 2.7 million gallons. At the other 50 sites setback did nothing: 24 have central controls with no setback programmed, and 26 have hand-set thermostats that spot checks found were not turned down. Renewal keeps about 53,300 tons of savings over five years. **Medium confidence:** a controlled trial in 24 District schools, applied to each site’s actual schedule.

##### 7415. Outdoor air flushing and filters: adds emissions and uses water

Its purpose is to lower infection risk, which this review does not judge. At 78 sites the dampers open fully for two hours before and two hours after occupied hours, with rooms held at daytime temperatures. That added about 10,900 tons and 4.2 million gallons, as much greenhouse gas as setback saved. Renewal means about 54,500 more tons. The power needed to push air through finer filters, and the filter waste, are not known, so the harm may be greater. **Medium confidence:** same trial.

##### 7420. Waterless cooling: saves water, adds emissions

Replacing water-using equipment at 22 sites saved 30 million gallons at the meter. About a quarter of that already drained back to Lake Mead, leaving a net 21.8 million. The new equipment uses more electricity and leaks refrigerant, adding about 4,000 tons. Ten more planned sites would save 23.3 million gallons and add 4,300 tons by 2031. **High confidence** for FY2026, which is metered; **medium** for the plans.

##### 7425. Refrigerants: protects the ozone layer, adds to warming

The regulation moved 176 units off R-22, which damages the ozone layer. That kept about 2,550 pounds of it out of the air in FY2026. But the replacement warms the climate about 40 percent more per pound, and the units leak just as much: about 15 percent of their charge a year. The result is 830 tons more. The 66 units still to be converted would add 790 tons by 2031 and keep out another 2,450 pounds of R-22. Federal law already requires leak repair and recovery for R-22. **Medium confidence.**

##### 7430. Indoor water fixtures: small gains

New fixtures at 96 sites cut metered use by 64.5 million gallons. Nearly all of that water was already being treated and returned to Lake Mead. Only eight sites, on septic systems or evaporation ponds, give a lasting saving: 2.3 million gallons. Heating less water avoided 380 tons. The 22 planned sites would save 3.9 million gallons net and 210 tons by 2031. **High confidence** at the meter, **medium** for the net figure.

##### 7432. Turf replacement: the largest water saving, with side effects

Irrigation water does not come back, so the whole 231 million gallons is a real saving. Crews also removed 880 mature trees from 68 of 105 areas and laid 793,400 square feet (18 acres) of synthetic turf. Four of those areas are kindergarten yards, although the regulation says playground turf is kept. Less shade and more synthetic surface probably mean more heat. Coaches have complained about the surface in August and September, but nobody has taken temperatures.

Renewal would save 92 million gallons by 2031. That counts only five practice fields and four areas on District wells. State law (Assembly Bill 356) bars Colorado River water on ornamental turf from January 1, 2027, so the other planned areas lose their water whether or not 7432 is renewed. If that law did not apply, the figure would be 180 million. All five practice fields are in regular use by students or the community. **Medium confidence** for FY2026, **low** for renewal.

##### 7434. Reclaimed water on fields: uses more water than it saves

Nine fields stopped using 126 million gallons of drinking water and now take 136 million of reclaimed water. The extra washes salt out of the soil. Unused reclaimed water would have flowed back to Lake Mead, so the region is about 10 million gallons worse off. Three more planned fields would add 9.2 million by 2031. The regulation does free up drinking water supply. **High confidence** for FY2026, **medium** for the plans.

##### 7440. Vehicle idling: a very small saving

Idling fell 37 percent after FY2019, but most of the drop came from engine software the maker installed in 2022. It shuts 365 of the 612 buses off after five minutes, whatever the driver does. The 247 buses without it idled only 6 percent less. That is the regulation’s effect: 35 tons in FY2026 and at most 180 by 2031. School air quality has not been measured; some principals say loading zones smell better. **Medium confidence.**

##### 7450. Renewable electricity: no effect on emissions

**Certificates.** The District buys certificates equal to all its grid power. They deliver no electricity. They come from Oklahoma and Texas wind farms that opened between 2009 and 2012 and run whether or not the District buys. **High confidence.**

**Solar.** The panels produced 23,870 megawatt-hours, but the contract gives the credits to the utility, which can use them to meet Nevada’s renewable power requirement. The utility then needs that much less renewable power from elsewhere. **Medium confidence:** if the utility did not need the credits, solar avoided up to 13,100 tons in FY2026. Renewal changes nothing, because the contract runs to 2039 and no more panels are planned. **High confidence.**

##### 7445, 7455 and 7405: no evidence, or no effect

**7445** moves gasoline yard work to after 6 p.m. on ozone days. Moving the work does not cut fuel, and nobody recorded the days, the hours or the air quality. **7455** asks buyers to prefer greener products but requires no records, so nothing can be shown. **7405** sets scope and expiration dates and has no effect of its own.

#### Water by source

**Table 2. Change at the meter, and net (million gallons)**

|          |                   | **FY2026**   |               |           |          | **2027–31**  |               |           |          |
|----------|-------------------|--------------|---------------|-----------|----------|--------------|---------------|-----------|----------|
| **Reg.** |                   | **Drinking** | **Reclaimed** | **Wells** | **Net**  | **Drinking** | **Reclaimed** | **Wells** | **Net**  |
| 7410     | Setback           | −3.7         | 0             | 0         | −2.7     | −18.7        | 0             | 0         | −13.5    |
| 7415     | Flushing          | +5.9         | 0             | 0         | +4.2     | +29.4        | 0             | 0         | +21.2    |
| 7420     | Waterless cooling | −30.0        | 0             | 0         | −21.8    | −32.1        | 0             | 0         | −23.3    |
| 7430     | Indoor fixtures   | −64.2        | 0             | −0.3      | −2.3     | −35.3        | 0             | −0.8      | −3.9     |
| 7432     | Turf              | −183         | −44.7         | −3.1      | −231     | −78.5        | 0             | −13.5     | −92.0    |
| 7434     | Reclaimed fields  | −126         | +136          | 0         | +10.2    | −115         | +124          | 0         | +9.2     |
|          | **Whole series**  | **−404**     | **+91.3**     | **−3.4**  | **−245** | **−263**     | **+124**      | **−14.2** | **−112** |

Drinking water here is Colorado River water. Net leaves out water that drains back to Lake Mead. Other regulations have no known effect on water.

#### How this compares with the benefits statement

Table 3 sets our FY2026 figures beside those in the September 14 statement. We rebuilt every one of its figures from the same records, so the differences come from what was counted, not from arithmetic. Its description of District operations as “100 percent renewable” is not supported: the certificates deliver no power, and the solar credits belong to the utility.

**Table 3. FY2026, line by line**

|                        | **Greenhouse gases (tons)** |            | **Water (million gal)** |                  |                                                                                                                                                                   |
|------------------------|-----------------------------|------------|-------------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Regulation**         | **Statement**               | **Review** | **Statement**           | **Review (net)** | **Why they differ**                                                                                                                                               |
| 7410 Setback           | −10,510                     | −10,666    | –                       | −2.7             | Nearly equal by chance. The statement used savings measured with flushing off, but most of these sites flush. It also used a lower emission rate for electricity. |
| 7415 Flushing, filters | –                           | +10,910    | –                       | +4.2             | Left out as a health measure. The trial report the statement relies on shows flushing raises energy and water use.                                                |
| 7420 Waterless cooling | –                           | +4,014     | −30.0                   | −21.8            | Same meter reading. The statement omits the added electricity and leaks, and the water that was already returning to Lake Mead.                                   |
| 7425 Refrigerants      | Not quantified              | +825       | –                       | 0                | “Reduces refrigerant impact” is true for the ozone layer. For climate it is the reverse.                                                                          |
| 7430 Indoor fixtures   | −378                        | −378       | −64.5                   | −2.3             | Same meter reading. Nearly all of this water was already returning to Lake Mead.                                                                                  |
| 7432 Turf              | –                           | No data    | −184.0                  | −230.9           | The statement leaves out turf on reclaimed and well water, which is also a real saving.                                                                           |
| 7434 Reclaimed water   | –                           | No data    | −125.8                  | +10.2            | The statement omits the reclaimed water used instead, which is 8 percent more.                                                                                    |
| 7440 Idling            | −519                        | −35        | –                       | 0                | The statement credits the rule with savings made by the engine software.                                                                                          |
| 7450 Certificates      | −66,040                     | 0          | –                       | 0                | The wind farms run whether or not the District buys certificates.                                                                                                 |
| 7450 On-site solar     | −8,456                      | 0          | –                       | 0                | The contract gives the credits to the utility, which can use them in place of other renewable power.                                                              |
| **Total\***            | **−85,904**                 | **+254**   | **−404.2**              | **−245.5**       | **Certificates and solar are 87 percent of the statement’s tons.**                                                                                                |

Our figures are shown to the last digit here so they can be compared; they are not that exact. The statement’s “avoided” and “saved” figures carry a minus sign. A dash means no entry. \*Our lines do not add to the total, for the reason given under Table 1.

#### The series as a whole

- **Why the lines do not add up.** Setback saves less because flushing runs, and flushing costs more because setback would otherwise be on. Table 1 measures each with the other in place. Compared with having neither, the two together saved about 4,200 tons in FY2026, which the added power and refrigerant under 7420 and 7425 cancel out.

- **Why five years looks better than one.** FY2026 counts all the cooling equipment already replaced, with its extra power use. That equipment stays whether or not the series is renewed. Renewal decides whether setback and flushing continue, and with today’s equipment those two together save about 4,500 tons a year. Measurement error puts the five-year saving between 10,100 and 25,800 tons.

- **The largest open question on emissions** is solar. If the utility did not need the District’s credits, the series cut FY2026 emissions by about 13,000 tons rather than zero. The five-year figure would not change.

**Figure 1. Why FY2026 emissions come out near zero (tons; left is less, right is more)**

(picture: Bar chart of FY2026 greenhouse gas effects: 7410 and 7415 together save about 4,200 tons, 7420 adds 4,000, 7425 adds 830, 7430 saves 380, 7440 saves 35, 7450 zero, whole series plus 250.)

#### How we counted

- **Review-year figures** compare FY2026 as it happened with FY2026 without the regulation, everything else unchanged. **Renewal figures** compare renewing with expiring. Finished work stays in place, required practices stop, and planned work counts from the January after it is done.

- **Electricity** is counted at 1,214 pounds per megawatt-hour, the Southwest rate for plants that run more or less as demand changes. The statement used 781, the average for all plants. At 781 the five-year saving would be 11,600 tons, and no regulation would change from help to harm or back.

- **From outside our records:** the warming value for R-22, the return of treated water to Lake Mead, the state turf law and the federal refrigerant rules. The workbook marks each one.

#### What cannot be known from the records

- How much hotter grounds are where trees were removed or synthetic turf was laid.

- Greenhouse gases from making synthetic turf, losing trees, or pumping and treating water.

- Filter energy and waste under 7415, and exhaust levels at schools under 7440.

- Whether the utility needed the District’s solar credits.

- Anything about the results of 7445 or 7455.
