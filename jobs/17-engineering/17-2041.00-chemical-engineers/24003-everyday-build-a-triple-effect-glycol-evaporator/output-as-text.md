# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EV-200\_heat\_material\_balance\_model.xlsx

[Open the file](output/EV-200_heat_material_balance_model.xlsx) · Excel workbook, 573 KB

**Sheet: What-if**

| EV-200 what-if |   |   |   |   |   |
|---|---|---|---|---|---|
| Type in the yellow cells. Both answers update by themselves, and the case picked on the right is shown for comparison. |   |   |   |   |   |
| Inputs | Units | What-if |   | Compare with case: | 1 |
| Feed (for answer A) | lb/h | 21000 |   | 21000 |   |
| Feed EG | wt% | 28 |   | 38 |   |
| Feed dissolved solids | wt% | 1.1 |   | 1.4 |   |
| Feed temperature to EV-201 | °F | 150 |   | 165 |   |
| V-203 pressure | inHg abs | 3 |   | 3 |   |
| Product EG | wt% | 80 |   | 80 |   |
| Chest pressure (for answer B) | psig | 15 |   | 15 |   |
| E-201 tubes: June, Clean, or a U value |   | June |   | June |   |
| E-202 tubes: June, Clean, or a U value |   | June |   | June |   |
| E-203 tubes: June, Clean, or a U value |   | June |   | June |   |
| U used, E-201 / E-202 / E-203 | Btu/h·ft²·°F | 385 / 316 / 158 |   | 385 / 316 / 158 |   |
| A.  At 21,000 lb/h the chest needs 18.1 psig and 6,065 lb/h of steam. That is over the 15.0 psig limit, so EV-200 cannot run it. |   |   |   |   |   |
| B.  With up to 15.0 psig in the chest, the most EV-200 can take is 19,658 lb/h, using 5,612 lb/h of steam. |   |   |   |   |   |
| Outside the June test range (feed 33.1 to 41.8 wt% EG, product 78.1 to 80.6 wt% EG), so this is extrapolated. |   |   |   |   |   |
| Results | Units | A. At the feed given | B. Most feed | Case 1 A | Case 1 B |
| Feed | lb/h | 21000 | 19658 | 21000 | 22598 |
| E-201 chest pressure | psig | 18.1308 | 15 | 12.2566 | 15 |
| What sets the feed |   | Given | Chest pressure | Given | Chest pressure |
| Steam to E-201 | lb/h | 6065.34 | 5611.6 | 4634.77 | 5051.82 |
| Steam economy | lb/lb | 2.3299 | 2.3565 | 2.4755 | 2.4451 |
| Product to T-230 | lb/h | 6868.62 | 6434.47 | 9526.77 | 10245.8 |
| Liquor temperature, effect 1 | °F | 227.06 | 223.226 | 222.084 | 225.774 |
| Liquor temperature, effect 2 | °F | 194.999 | 192.657 | 191.703 | 193.976 |
| Liquor temperature, effect 3 | °F | 147.414 | 147.411 | 147.043 | 147.045 |
| Vapor pressure, V-201 | psia | 17.0443 | 15.8365 | 14.4518 | 15.5193 |
| Vapor pressure, V-202 | psia | 8.1453 | 7.7446 | 6.9355 | 7.2876 |
| Vapor pressure, V-203 | psia | 1.4735 | 1.4735 | 1.4735 | 1.4735 |
| EG in liquor, effect 1 | wt% | 35.0196 | 35.0642 | 45.1187 | 45.0637 |
| EG in liquor, effect 2 | wt% | 48.153 | 48.2354 | 56.9825 | 56.8927 |
| EG in liquor, effect 3 (product) | wt% | 80 | 80 | 80 | 80 |
| Process condensate to T-240 | lb/h | 14131.4 | 13223.6 | 11473.2 | 12352.2 |
| EG in process condensate | wt% | 2.7252 | 2.6972 | 3.1254 | 3.162 |
| Glycol in process condensate | lb/h | 385.106 | 356.672 | 358.586 | 390.581 |
| Feed glycol lost to condensate | % of feed EG | 6.5494 | 6.4799 | 4.4936 | 4.5484 |
| E-204 duty (rated 7.0) | MMBtu/h | 5.0579 | 4.7169 | 4.2055 | 4.5484 |
| Chest duty, E-201 | MMBtu/h | 5.7176 | 5.3101 | 4.4016 | 4.7804 |
| Chest duty, E-202 | MMBtu/h | 4.1863 | 3.9442 | 3.3191 | 3.5439 |
| Chest duty, E-203 | MMBtu/h | 4.5934 | 4.3042 | 3.7253 | 4.0043 |
| Model checks (see Checks page) |   | All checks pass |   |   |   |

**Sheet: Cases**

| EV-200 cases for fall campaign planning |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Steady-state model on property basis TCG-PE-014. Yellow cells can be changed; everything re-solves. |   |   |   |   |   |   |
| Case |   | 1 | 2 | 3 | 4 | 5 |
| Description |   | Summer normal | Fall lean feed, evaporator as it is today | Fall lean feed, after E-203 is cleaned in August | Warm cooling water, poorer vacuum | Stronger product to unload the finishing still |
| Inputs |   |   |   |   |   |   |
| Feed | lb/h | 21000 | 21000 | 21000 | 21000 | 21000 |
| Feed EG | wt% | 38 | 28 | 28 | 38 | 38 |
| Feed dissolved solids | wt% | 1.4 | 1.1 | 1.1 | 1.4 | 1.4 |
| Feed temperature to EV-201 | °F | 165 | 150 | 150 | 165 | 165 |
| V-203 pressure | inHg abs | 3 | 3 | 3 | 4 | 3 |
| Product EG | wt% | 80 | 80 | 80 | 80 | 85 |
| Chest pressure limit for B | psig | 15 | 15 | 15 | 15 | 15 |
| E-201 tubes: June, Clean, or a U value |   | June | June | June | June | June |
| E-202 tubes: June, Clean, or a U value |   | June | June | June | June | June |
| E-203 tubes: June, Clean, or a U value |   | June | June | Clean | June | June |
| U used, E-201 / E-202 / E-203 | Btu/h·ft²·°F | 385 / 316 / 158 | 385 / 316 / 158 | 385 / 316 / 230 | 385 / 316 / 158 | 385 / 316 / 158 |
| In brief |   |   |   |   |   |   |
| Runs at the listed feed within all limits? |   | YES | NO | YES | NO | NO |
| Most feed EV-200 can take | lb/h | 22598 | 19658 | 22675 | 18739 | 17611.6 |
| Most feed against the listed feed |   | 0.0761 | -0.0639 | 0.0798 | -0.1077 | -0.1614 |
| A. At the listed feed |   |   |   |   |   |   |
| E-201 chest pressure needed | psig | 12.2566 | 18.1308 | 11.8927 | 19.321 | 22.1068 |
| Steam to E-201 | lb/h | 4634.77 | 6065.34 | 5850.6 | 4891.31 | 5187.36 |
| Steam economy | lb/lb | 2.4755 | 2.3299 | 2.4121 | 2.3583 | 2.3676 |
| Product to T-230 | lb/h | 9526.77 | 6868.62 | 6888.04 | 9464.8 | 8718.19 |
| Liquor temperature, effect 1 | °F | 222.084 | 227.06 | 215.75 | 234.496 | 237.875 |
| Liquor temperature, effect 2 | °F | 191.703 | 194.999 | 183.599 | 203.837 | 205.707 |
| Liquor temperature, effect 3 | °F | 147.043 | 147.414 | 147.401 | 158.722 | 157.775 |
| Vapor pressure, V-201 | psia | 14.4518 | 17.0443 | 13.6899 | 18.2819 | 19.3763 |
| Vapor pressure, V-202 | psia | 6.9355 | 8.1453 | 6.3551 | 8.9473 | 9.0958 |
| Vapor pressure, V-203 | psia | 1.4735 | 1.4735 | 1.4735 | 1.9646 | 1.4735 |
| EG in liquor, effect 1 | wt% | 45.1187 | 35.0196 | 35.0978 | 45.0983 | 45.6228 |
| EG in liquor, effect 2 | wt% | 56.9825 | 48.153 | 48.422 | 56.955 | 58.706 |
| EG in liquor, effect 3 (product) | wt% | 80 | 80 | 80 | 80 | 85 |
| Process condensate to T-240 | lb/h | 11473.2 | 14131.4 | 14112 | 11535.2 | 12281.8 |
| EG in process condensate | wt% | 3.1254 | 2.7252 | 2.6189 | 3.5384 | 4.6373 |
| Glycol in process condensate | lb/h | 358.586 | 385.106 | 369.571 | 408.159 | 569.539 |
| Feed glycol lost to condensate | % of feed EG | 4.4936 | 6.5494 | 6.2852 | 5.1148 | 7.1371 |
| E-204 duty (rated 7.0) | MMBtu/h | 4.2055 | 5.0579 | 4.998 | 4.1977 | 4.4478 |
| B. Most feed, with the chest at its limit |   |   |   |   |   |   |
| Most feed | lb/h | 22598 | 19658 | 22675 | 18739 | 17611.6 |
| What sets it |   | Chest pressure | Chest pressure | Chest pressure | Chest pressure | Chest pressure |
| E-201 chest pressure | psig | 15 | 15 | 15 | 15 | 15 |
| Steam to E-201 | lb/h | 5051.82 | 5611.6 | 6393.53 | 4287.48 | 4231.95 |
| Steam economy | lb/lb | 2.4451 | 2.3565 | 2.3841 | 2.399 | 2.4309 |
| Product to T-230 | lb/h | 10245.8 | 6434.47 | 7432.29 | 8453.12 | 7324.21 |
| Process condensate to T-240 | lb/h | 12352.2 | 13223.6 | 15242.7 | 10285.8 | 10287.4 |
| EG in process condensate | wt% | 3.162 | 2.6972 | 2.645 | 3.4835 | 4.5378 |
| Glycol in process condensate | lb/h | 390.581 | 356.672 | 403.165 | 358.309 | 466.825 |
| Feed glycol lost to condensate | % of feed EG | 4.5484 | 6.4799 | 6.3501 | 5.0319 | 6.9754 |
| E-204 duty (rated 7.0) | MMBtu/h | 4.5484 | 4.7169 | 5.417 | 3.7189 | 3.6915 |
| U values are from the June runs: feed 33.1 to 41.8 wt% EG, product 78.1 to 80.6 wt% EG. Cases outside that are extrapolated. The model matched June feed rates within 1.5%. Clean means the October 2019 commissioning U. |   |   |   |   |   |   |

**Sheet: Test runs**

| Model against the June 2026 test runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One set of U values for all four runs: E-201 385, E-202 316, E-203 158 Btu/h·ft²·°F. Measured values are 3 h averages; strengths are the average of two lab samples. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set from the test data | Units | TR-1  Normal rate |   |   | TR-2  Turned down |   |   | TR-3  Weaker feed |   |   | TR-4  High rate |   |   |   |   |
|   |   | 06/09/2026 |   |   | 06/11/2026 |   |   | 06/16/2026 |   |   | 06/18/2026 |   |   |   |   |
| Feed | lb/h | 20949.2 |   |   | 17520 |   |   | 19403.1 |   |   | 22546.2 |   |   |   |   |
| Feed EG | wt% | 38.25 |   |   | 37.8 |   |   | 33.1 |   |   | 41.75 |   |   |   |   |
| Feed dissolved solids | wt% | 1.42 |   |   | 1.385 |   |   | 1.25 |   |   | 1.5 |   |   |   |   |
| Feed temperature | °F | 165.892 |   |   | 163.385 |   |   | 160.515 |   |   | 168.138 |   |   |   |   |
| V-203 pressure | inHg abs | 2.9854 |   |   | 2.8892 |   |   | 3.1008 |   |   | 3.2146 |   |   |   |   |
| Product EG | wt% | 80 |   |   | 79.85 |   |   | 80.6 |   |   | 78.1 |   |   |   |   |
| A. Measured feed given | Units | Meas. | Model | Diff. | Meas. | Model | Diff. | Meas. | Model | Diff. | Meas. | Model | Diff. | Average diff. | Largest diff. |
| E-201 chest pressure, PT-210 | psig | 12.4408 | 11.9428 | -0.4979 | 6.1108 | 6.2623 | 0.1516 | 13.0823 | 13.327 | 0.2447 | 10.9115 | 11.3892 | 0.4777 | 0.094 | -0.4979 |
| Steam, FT-210 | lb/h | 4592.31 | 4573.64 | -0.0041 | 3740.77 | 3762.79 | 0.0059 | 4882.31 | 4882.96 | 0.0001 | 4282.31 | 4372.4 | 0.021 | 0.0057 | 0.021 |
| Steam economy | lb/lb | 2.5027 | 2.4878 | -0.0148 | 2.5474 | 2.5462 | -0.0012 | 2.424 | 2.4339 | 0.0099 | 2.5204 | 2.4976 | -0.0228 | -0.0073 | -0.0228 |
| Product, FT-235 | lb/h | 9560 | 9570.72 | 0.0011 | 7919.23 | 7939.29 | 0.0025 | 7615.38 | 7518.68 | -0.0127 | 11836.9 | 11625.8 | -0.0178 | -0.0067 | -0.0178 |
| Process condensate, FT-240 | lb/h | 11493.1 | 11378.5 | -0.01 | 9529.23 | 9580.71 | 0.0054 | 11834.6 | 11884.4 | 0.0042 | 10793.1 | 10920.3 | 0.0118 | 0.0029 | 0.0118 |
| EG in process condensate, lab | wt% | 3.18 | 3.1331 | -0.0469 | 2.92 | 2.9542 | 0.0342 | 2.99 | 3.0491 | 0.0591 | 3.045 | 3.0516 | 0.0066 | 0.0133 | 0.0591 |
| Liquor temperature, TT-211 | °F | 222.308 | 221.694 | -0.6136 | 211.508 | 212.005 | 0.4971 | 222.754 | 223.186 | 0.4323 | 220.908 | 221.418 | 0.5102 | 0.2065 | -0.6136 |
| Liquor temperature, TT-221 | °F | 192.092 | 191.395 | -0.6975 | 184.808 | 184.863 | 0.0549 | 192.792 | 193.458 | 0.6659 | 190.292 | 191.014 | 0.7217 | 0.1863 | 0.7217 |
| Liquor temperature, TT-231 | °F | 147.246 | 146.879 | -0.3673 | 145.231 | 145.279 | 0.0483 | 149.385 | 149.544 | 0.159 | 146.931 | 146.744 | -0.1868 | -0.0867 | -0.3673 |
| Vapor pressure, PT-211 | psia | 14.5277 | 14.3149 | -0.2127 | 11.7746 | 11.8657 | 0.091 | 15.1677 | 15.2884 | 0.1208 | 13.6977 | 13.8855 | 0.1878 | 0.0467 | -0.2127 |
| Vapor pressure, PT-221 | psia | 7.0277 | 6.8727 | -0.155 | 5.9838 | 5.9815 | -0.0023 | 7.4631 | 7.5085 | 0.0454 | 6.6008 | 6.6704 | 0.0696 | -0.0106 | -0.155 |
| EG in effect 1 liquor, lab | wt% | 45.25 | 45.3603 | 0.1103 | 45.5 | 45.0349 | -0.4651 | 40.4 | 40.4046 | 0.0046 | 48.9 | 48.3648 | -0.5352 | -0.2213 | -0.5352 |
| EG in effect 2 liquor, lab | wt% | 56.9 | 57.1785 | 0.2785 | 56.9 | 56.9765 | 0.0765 | 53.4 | 53.2282 | -0.1718 | 59 | 58.9492 | -0.0508 | 0.0331 | 0.2785 |
| B. Measured chest pressure given | Units | Meas. | Model | Diff. | Meas. | Model | Diff. | Meas. | Model | Diff. | Meas. | Model | Diff. | Average diff. | Largest diff. |
| Feed, FT-201 | lb/h | 20949.2 | 21254.1 | 0.0146 | 17520 | 17406.4 | -0.0065 | 19403.1 | 19275.3 | -0.0066 | 22546.2 | 22205.3 | -0.0151 | -0.0034 | -0.0151 |
| What this says. Given the measured chest pressure, the model finds the feed within 1.5% on all four runs. Given the measured feed, it finds the chest pressure within 0.5 psi. When comparing cases, treat a difference smaller than about 2% of feed or 0.5 psi as noise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What it does not say. The U values were tuned to these same four runs, so this shows the fit, not an independent test. As a harder test, each run was also predicted with U values from the other three only: feed was then within 2.2%. No run had feed below 33 wt% EG or product above 81 wt%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TR-4. The glycol balance is 1.7% short and FT-210 reads 1.8% under the heat balance. A feed sample about 0.5 wt% EG low would explain most of both. See the U fit page. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Basis**

| EV-200 model: basis and assumptions |   |
|---|---|
| Triple-effect, forward-feed, forced-circulation evaporator. Steady state. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_   Checked by: \_\_\_\_\_\_\_\_\_\_\_\_ |   |
| What it solves |   |
| A | Given the feed, the E-201 chest pressure and steam needed to make the product strength. |
| B | Given the chest pressure, the most feed that still makes the product strength. The answer is held to the P-201 maximum (32,000 lb/h) and the E-204 rated duty (7.0 MMBtu/h), and says which limit applies. |
| Sources |   |
| 1 | Properties, vapor-liquid equilibrium, conversions and the 14.3 psia barometer: TCG-PE-014 Rev 2. Areas, clean U values, limits and heat loss: DS-EV200 Rev 4. Tuning data: June 2026 test runs. Cases: K. Mensah, 07/13/2026. |
| Basis and assumptions |   |
| 1 | Each effect is one equilibrium stage, well mixed. Liquor leaves at the strength and boiling temperature of its vessel. No carryover. |
| 2 | EG and solids are wt% as received, with solids counted in the total. Solids stay in the liquor, leave with the product, and do not raise the boiling point. |
| 3 | Chests condense at the saturation temperature of water at the vapor pressure feeding them. No pressure drop between a vessel and the next chest, no vapor superheat. |
| 4 | Chest condensate leaves at its condensing temperature and is not flashed. 98% of chest duty reaches the liquor. Steam reaches E-201 saturated. |
| 5 | U is constant for each exchanger, on chest-side duty. It does not change with strength, rate or temperature. Thicker liquor above 81 wt% EG would lower the E-203 U, so results there are optimistic. |
| 6 | "June" U values are the average of the four runs, rounded: see U fit. They describe the tubes in June. E-201 and E-202 keep fouling after that, and the model does not age them. |
| 7 | "Clean" is the October 2019 commissioning U. For Case 3 this assumes the August cleaning brings E-203 all the way back to 230. |
| 8 | V-203 pressure is an input. The model checks E-204 duty against its rating but does not work out the vacuum from cooling water. E-204 duty is latent heat only, with no subcooling or air. |
| 9 | Feed temperature is an input, at the E-205 outlet. E-205 is outside the model, as on the data sheet. |
| How it works |   |
| 1 | Each solve starts from a rough guess and repeats one full pass through the three effects 30 times, left to right, on the Calc pages. It settles by about pass 15. There are no macros, circular references or Goal Seek, so it works with Excel on its normal settings. |
| 2 | In question B each pass rescales the feed by the temperature drop available over the temperature drop used. |
| 3 | The Checks page confirms the model repeats the 2019 commissioning balance and the TCG-PE-014 check values, and that every solve closes. Look there if a page shows "n/a". |
| 4 | Workable range: product up to about 88 wt% EG. Above that so much glycol boils off that there may be no steady answer, and the page says so. |
| Picking it up later |   |
| 1 | To re-tune: paste new data into Historian and Lab in the same columns, and put the run names in the header of U fit. The averages, U values and comparison follow. Update the run titles, dates and notes on Test runs and U fit by hand. |
| 2 | To add a case: change a yellow input on Cases, or use What-if. Equipment changes (area, limits, clean U) go on Constants. |

**Sheet: Constants**

| Constants |   |   |   |   |
|---|---|---|---|---|
| Every calculation in this file reads these cells. Change a value here and the whole file re-solves. |   |   |   |   |
| Property basis (TCG-PE-014 Rev 2) | Water | Glycol | Solids | Source and use |
| Molecular weight | 18.015 | 62.07 |   | Section 1 |
| Liquid Cp, Btu/lb·°F | 1 | 0.63 | 0.25 | Section 1. Mixed by weight, no heat of mixing. |
| Vapor pressure constant A | 8.0713 | 8.0908 |   | Section 2. log10 P = A − B/(C+T), mmHg and °C. |
| Vapor pressure constant B | 1730.63 | 2088.94 |   | Section 2 |
| Vapor pressure constant C | 233.426 | 203.454 |   | Section 2 |
| Latent heat at 0 °F intercept, Btu/lb | 1100.5 | 470 |   | Section 4. λ = intercept − slope × T(°F), 110 to 270 °F. |
| Latent heat slope, Btu/lb·°F | 0.62 | 0.25 |   | Section 4 |
| Conversions and limits | Value | Unit |   | Source and use |
| mmHg per psi | 51.715 | mmHg |   | TCG-PE-014 section 6 |
| mmHg per inHg | 25.4 | mmHg |   | TCG-PE-014 section 6 |
| Local barometer | 14.3 | psia |   | TCG-PE-014 section 6. Used for every psig reading. |
| Heat loss and vents, each effect | 0.02 | of chest duty |   | DS-EV200 section 3. 98% of chest duty reaches the liquor. |
| E-201 chest pressure, maximum | 15 | psig |   | DS-EV200 section 3, LP header limit |
| Feed pump P-201, maximum | 32000 | lb/h |   | DS-EV200 section 3 |
| E-204 duty, rated | 7000000 | Btu/h |   | DS-EV200 section 3 |
| Heat exchangers | E-201 | E-202 | E-203 | Source and use |
| Area, ft² | 540 | 540 | 800 | DS-EV200 section 2 |
| U clean, Btu/h·ft²·°F | 420 | 360 | 230 | DS-EV200 section 2, commissioning test October 2019 |
| U as in June 2026 test runs, Btu/h·ft²·°F | 385 | 316 | 158 | From the U fit page, rounded to a whole number. This is what "June" means on the What-if and Cases pages. |
| June U as percent of clean | 0.9167 | 0.8778 | 0.687 |   |

**Sheet: U fit**

| U values from the June 2026 test runs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Feed, temperatures, pressures and strengths are measured. Vapor rates come from the heat balance, so FT-210 is left as an independent check. |   |   |   |   |   |   |   |
| Run | Units | TR-1 | TR-2 | TR-3 | TR-4 |   |   |
| Historian, average of the 3 h window |   |   |   |   |   |   |   |
| Feed, FT-201 | lb/h | 20949.2 | 17520 | 19403.1 | 22546.2 |   |   |
| Feed temperature, TT-202 | °F | 165.892 | 163.385 | 160.515 | 168.138 |   |   |
| Steam, FT-210 | lb/h | 4592.31 | 3740.77 | 4882.31 | 4282.31 |   |   |
| E-201 chest pressure, PT-210 | psig | 12.4408 | 6.1108 | 13.0823 | 10.9115 |   |   |
| V-201 pressure, PT-211 | psia | 14.5277 | 11.7746 | 15.1677 | 13.6977 |   |   |
| Liquor 1 temperature, TT-211 | °F | 222.308 | 211.508 | 222.754 | 220.908 |   |   |
| V-202 pressure, PT-221 | psia | 7.0277 | 5.9838 | 7.4631 | 6.6008 |   |   |
| Liquor 2 temperature, TT-221 | °F | 192.092 | 184.808 | 192.792 | 190.292 |   |   |
| V-203 pressure, PT-231 | inHg abs | 2.9854 | 2.8892 | 3.1008 | 3.2146 |   |   |
| Liquor 3 temperature, TT-231 | °F | 147.246 | 145.231 | 149.385 | 146.931 |   |   |
| Product, FT-235 | lb/h | 9560 | 7919.23 | 7615.38 | 11836.9 |   |   |
| Process condensate, FT-240 | lb/h | 11493.1 | 9529.23 | 11834.6 | 10793.1 |   |   |
| Lab, average of the two samples |   |   |   |   |   |   |   |
| EG in feed | wt% | 38.25 | 37.8 | 33.1 | 41.75 |   |   |
| Solids in feed | wt% | 1.42 | 1.385 | 1.25 | 1.5 |   |   |
| EG in liquor 1 | wt% | 45.25 | 45.5 | 40.4 | 48.9 |   |   |
| Solids in liquor 1 | wt% | 1.68 | 1.67 | 1.575 | 1.775 |   |   |
| EG in liquor 2 | wt% | 56.9 | 56.9 | 53.4 | 59 |   |   |
| Solids in liquor 2 | wt% | 2.14 | 2.095 | 2.05 | 2.185 |   |   |
| EG in product | wt% | 80 | 79.85 | 80.6 | 78.1 |   |   |
| Solids in product | wt% | 3.145 | 3.07 | 3.175 | 2.895 |   |   |
| EG in process condensate | wt% | 3.18 | 2.92 | 2.99 | 3.045 |   |   |
| Heat balance at the measured conditions (same equations as the solver) |   |   |   |   |   |   |   |
| E-201 condensing temperature | °F | 243.64 | 228.956 | 244.962 | 240.379 |   |   |
| E-202 condensing temperature | °F | 211.417 | 201.068 | 213.585 | 208.483 |   |   |
| E-203 condensing temperature | °F | 177.103 | 170.03 | 179.793 | 174.325 |   |   |
| EG in vapor 1 | wt frac | 0.0194 | 0.0178 | 0.016 | 0.0222 |   |   |
| EG in vapor 2 | wt frac | 0.0238 | 0.0221 | 0.0207 | 0.0255 |   |   |
| EG in vapor 3 | wt frac | 0.0482 | 0.0464 | 0.0516 | 0.0418 |   |   |
| Latent heat, vapor 1 made | Btu/lb | 952.023 | 959.512 | 953.637 | 951.333 |   |   |
| Latent heat, vapor 2 made | Btu/lb | 968.103 | 973.498 | 969.383 | 968.234 |   |   |
| Latent heat, vapor 3 made | Btu/lb | 981.451 | 983.707 | 978.207 | 985.3 |   |   |
| Latent heat, vapor 1 condensed | Btu/lb | 958.697 | 965.915 | 959.268 | 958.934 |   |   |
| Latent heat, vapor 2 condensed | Btu/lb | 977.265 | 982.539 | 977.342 | 977.983 |   |   |
| Feed heat capacity | Btu/lb·°F | 0.8478 | 0.8498 | 0.8682 | 0.8343 |   |   |
| V2 = a·V1 + b: a |   | 0.9395 | 0.9451 | 0.939 | 0.9392 |   |   |
| V2 = a·V1 + b: b | lb/h | 554.346 | 408.322 | 520.65 | 594.759 |   |   |
| V3 = c·V1 + d: c |   | 0.8289 | 0.8474 | 0.834 | 0.829 |   |   |
| V3 = c·V1 + d: d | lb/h | 1327.41 | 982.354 | 1234.34 | 1380.39 |   |   |
| Vapor 1 | lb/h | 3430.89 | 2932.99 | 3652.21 | 3231.84 |   |   |
| Vapor 2 | lb/h | 3777.64 | 3180.35 | 3950.25 | 3630.19 |   |   |
| Vapor 3 | lb/h | 4171.13 | 3467.88 | 4280.25 | 4059.64 |   |   |
| E-201 chest duty | Btu/h | 4,355,402.26 | 3,602,732.84 | 4,623,757.57 | 4,150,128.41 |   |   |
| E-202 chest duty | Btu/h | 3,289,183.07 | 2,833,020.34 | 3,503,446.44 | 3,099,119.05 |   |   |
| E-203 chest duty | Btu/h | 3,691,751.68 | 3,124,822.15 | 3,860,746.62 | 3,550,264.29 |   |   |
| U = duty ÷ (area × temperature difference) |   |   |   |   |   | Average | Std dev |
| U, E-201 | Btu/h·ft²·°F | 378.098 | 382.369 | 385.561 | 394.697 | 385.181 | 7.0424 |
| U, E-202 | Btu/h·ft²·°F | 315.202 | 322.651 | 312.014 | 315.504 | 316.343 | 4.4922 |
| U, E-203 | Btu/h·ft²·°F | 154.561 | 157.508 | 158.702 | 162 | 158.193 | 3.0775 |
| Checks on the data |   |   |   |   |   |   |   |
| Total balance, (in − out) ÷ feed | % | -0.005 | 0.0041 | -0.0024 | -0.0037 |   |   |
| Glycol balance, (in − out) ÷ feed glycol | % | -0 | 0.0031 | -0.0108 | -0.017 |   |   |
| Solids balance, (in − out) ÷ feed solids | % | -0.0107 | -0.0019 | 0.0031 | -0.0133 |   |   |
| Steam by heat balance | lb/h | 4587.32 | 3758.53 | 4874.17 | 4361.83 |   |   |
| FT-210 against heat balance | % | 0.0011 | -0.0047 | 0.0017 | -0.0182 |   |   |
| Boiling pressure from TT and lab strength, against V-201 gauge | % | -0.002 | -0.0059 | -0.0005 | -0.0011 |   |   |

… (4 more rows in the original file)

**Sheet: Checks**

| Model checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Overall | All checks pass |   |   |   |   |   |
| 1. Commissioning balance, October 2019 | Units | Data sheet | Model | Difference | Within rounding? |   |
| E-201 condensing temperature | °F | 243.1 | 243.079 | -0.0211 | Yes |   |
| E-202 condensing temperature | °F | 208.4 | 208.354 | -0.046 | Yes |   |
| E-203 condensing temperature | °F | 171.8 | 171.811 | 0.0111 | Yes |   |
| Liquor 1 temperature | °F | 220 | 219.963 | -0.0373 | Yes |   |
| Liquor 2 temperature | °F | 187.6 | 187.61 | 0.0102 | Yes |   |
| Liquor 3 temperature | °F | 146.8 | 146.825 | 0.0252 | Yes |   |
| V-201 pressure | psia | 13.66 | 13.6622 | 0.0022 | Yes |   |
| V-202 pressure | psia | 6.23 | 6.2335 | 0.0035 | Yes |   |
| V-203 pressure | psia | 1.47 | 1.4735 | 0.0035 | Yes |   |
| E-201 chest duty | MMBtu/h | 5.24 | 5.2428 | 0.0028 | Yes |   |
| E-202 chest duty | MMBtu/h | 4.03 | 4.0326 | 0.0026 | Yes |   |
| E-203 chest duty | MMBtu/h | 4.6 | 4.5974 | -0.0026 | Yes |   |
| Vapor 1 | lb/h | 4200 | 4200.47 | 0.4726 | Yes |   |
| Vapor 2 | lb/h | 4690 | 4690.28 | 0.2848 | Yes |   |
| Vapor 3 | lb/h | 5160 | 5164.51 | 4.5057 | Yes |   |
| EG in vapor 1 | wt% | 2 | 2.0399 | 0.0399 | Yes |   |
| EG in vapor 2 | wt% | 2.4 | 2.4306 | 0.0306 | Yes |   |
| EG in vapor 3 | wt% | 4.7 | 4.7347 | 0.0347 | Yes |   |
| Liquor leaving effect 1 | lb/h | 22800 | 22799.5 | -0.4726 | Yes |   |
| Liquor leaving effect 2 | lb/h | 18110 | 18109.2 | -0.7573 | Yes |   |
| Liquor leaving effect 3 | lb/h | 12940 | 12944.7 | 4.7369 | Yes |   |
| EG in liquor 1 | wt% | 47 | 46.9936 | -0.0064 | Yes |   |
| EG in liquor 2 | wt% | 58.5 | 58.5354 | 0.0354 | Yes |   |
| Steam to E-201 | lb/h | 5520 | 5519.9 | -0.0983 | Yes |   |
| E-201 chest pressure | psig | 12.2 | 12.1724 | -0.0276 | Yes |   |
| Steam economy | lb/lb | 2.55 | 2.5463 | -0.0037 | Yes |   |
| Process condensate | lb/h | 14060 | 14055.3 | -4.7369 | Yes |   |
| EG in process condensate | wt% | 3.2 | 3.1605 | -0.0395 | Yes |   |
| 2. Property check values at 760 mmHg (TCG-PE-014 section 3) | Boiling point, °F | Pressure there, mmHg | EG in vapor, basis wt% | EG in vapor, model wt% | Within rounding? |   |
| 0 wt% EG in liquid | 212 | 760.086 | 0 | 0 | Yes | 0 |
| 20 wt% EG in liquid | 215.5 | 760.718 | 0.54 | 0.5438 | Yes | 20 |
| 40 wt% EG in liquid | 220.8 | 760.276 | 1.5 | 1.5051 | Yes | 40 |
| 50 wt% EG in liquid | 224.7 | 759.854 | 2.32 | 2.3163 | Yes | 50 |
| 60 wt% EG in liquid | 230.1 | 759.495 | 3.59 | 3.5905 | Yes | 60 |
| 70 wt% EG in liquid | 238.2 | 760.539 | 5.83 | 5.8337 | Yes | 70 |
| 80 wt% EG in liquid | 251.4 | 759.602 | 10.55 | 10.5474 | Yes | 80 |
| 90 wt% EG in liquid | 278.6 | 759.512 | 24.45 | 24.4492 | Yes | 90 |
| 3. Every solve in this file | Status |   | Worst closure | Change, last pass |   |   |
| What-if A | Solved |   | 0 | 0 |   |   |
| What-if B | Solved |   | 0 | 0 |   |   |
| Case 1A | Solved |   | 0 | 0 |   |   |
| Case 1B | Solved |   | 0 | 0 |   |   |
| Case 2A | Solved |   | 0 | 0 |   |   |
| Case 2B | Solved |   | 0 | 0 |   |   |
| Case 3A | Solved |   | 0 | 0 |   |   |
| Case 3B | Solved |   | 0 | 0 |   |   |
| Case 4A | Solved |   | 0 | 0 |   |   |
| Case 4B | Solved |   | 0 | 0 |   |   |
| Case 5A | Solved |   | 0 | 0 |   |   |
| Case 5B | Solved |   | 0 | 0 |   |   |
| Test run TR-1A | Solved |   | 0 | 0 |   |   |
| Test run TR-1B | Solved |   | 0 | 0 |   |   |
| Test run TR-2A | Solved |   | 0 | 0 |   |   |
| Test run TR-2B | Solved |   | 0 | 0 |   |   |
| Test run TR-3A | Solved |   | 0 | 0 |   |   |
| Test run TR-3B | Solved |   | 0 | 0 |   |   |
| Test run TR-4A | Solved |   | 0 | 0 |   |   |

… (2 more rows in the original file)

**Sheet: Calc What-if**

| Solver: What-if page |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain formulas, no circular references. Each block solves one question by repeating the same pass 30 times; it settles to better than 1 part in a million. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What-if A: feed given, find chest pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | Units | How it is found | Answer | Start | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question |   | A = feed given. B = chest pressure given. | A |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed given | lb/h | Used by question A | 21000 |   |   |   |   |   |   |   |   |   |   |   |   |
| EG in feed | wt frac | As received, solids counted in the total | 0.28 |   |   |   |   |   |   |   |   |   |   |   |   |
| Solids in feed | wt frac |   | 0.011 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed temperature | °F | At the E-205 outlet | 150 |   |   |   |   |   |   |   |   |   |   |   |   |
| V-203 pressure | mmHg |   | 76.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| EG in product | wt frac | As received, solids counted in the total | 0.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Chest pressure given | psig | Used by question B | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
| Condensing temperature at that pressure | °F | Saturation temperature of water | 248.767 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-201 | Btu/h·°F |   | 207900 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-202 | Btu/h·°F |   | 170640 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-203 | Btu/h·°F |   | 126400 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed heat capacity | Btu/lb·°F | Mixed by weight | 0.8881 |   |   |   |   |   |   |   |   |   |   |   |   |
| Input check |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Passes |   | Each column is one full pass through the three effects. The Answer column is the last pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed | lb/h | B: last feed × ΔT available ÷ ΔT used, held to P-201 and E-204 limits | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 |
| EG in liquor 1, solids left out | mol frac | From weight fractions, water and EG only | 0.1378 |   | 0.1565 | 0.1376 | 0.1376 | 0.1378 | 0.1378 | 0.1378 | 0.1378 | 0.1378 | 0.1378 | 0.1378 | 0.1378 |
| EG in liquor 2, solids left out | mol frac |   | 0.2188 |   | 0.2426 | 0.2191 | 0.2182 | 0.2188 | 0.2188 | 0.2188 | 0.2188 | 0.2188 | 0.2188 | 0.2188 | 0.2188 |
| EG in liquor 3, solids left out | mol frac |   | 0.5826 |   | 0.5794 | 0.5826 | 0.5826 | 0.5826 | 0.5826 | 0.5826 | 0.5826 | 0.5826 | 0.5826 | 0.5826 | 0.5826 |
| Liquor 3 temperature | °F | Boiling point at V-203 pressure (Raoult) | 147.414 | 145.138 | 147.132 | 147.419 | 147.417 | 147.414 | 147.414 | 147.414 | 147.414 | 147.414 | 147.414 | 147.414 | 147.414 |
| EG in vapor 1 | wt frac | In equilibrium with liquor 1 | 0.0131 |   | 0.0144 | 0.0135 | 0.0131 | 0.0131 | 0.0132 | 0.0131 | 0.0131 | 0.0131 | 0.0131 | 0.0131 | 0.0131 |
| EG in vapor 2 | wt frac | In equilibrium with liquor 2 | 0.0171 |   | 0.0177 | 0.0174 | 0.0171 | 0.0171 | 0.0171 | 0.0171 | 0.0171 | 0.0171 | 0.0171 | 0.0171 | 0.0171 |
| EG in vapor 3 | wt frac | In equilibrium with liquor 3 | 0.0489 |   | 0.0481 | 0.0489 | 0.0489 | 0.0489 | 0.0489 | 0.0489 | 0.0489 | 0.0489 | 0.0489 | 0.0489 | 0.0489 |
| Latent heat, vapor 1 made | Btu/lb | At liquor 1 temperature | 952.537 |   | 956.133 | 950.464 | 952.636 | 952.566 | 952.534 | 952.537 | 952.537 | 952.537 | 952.537 | 952.537 | 952.537 |
| Latent heat, vapor 2 made | Btu/lb | At liquor 2 temperature | 970.048 |   | 975.76 | 968.774 | 970.058 | 970.073 | 970.046 | 970.047 | 970.048 | 970.048 | 970.048 | 970.048 | 970.048 |
| Latent heat, vapor 3 made | Btu/lb | At liquor 3 temperature | 980.949 |   | 981.56 | 980.941 | 980.942 | 980.949 | 980.949 | 980.949 | 980.949 | 980.949 | 980.949 | 980.949 | 980.949 |
| Latent heat, vapor 1 condensed in E-202 | Btu/lb | At E-202 condensing temperature | 957.167 |   | 963.51 | 955.826 | 957.253 | 957.188 | 957.165 | 957.167 | 957.167 | 957.167 | 957.167 | 957.167 | 957.167 |
| Latent heat, vapor 2 condensed in E-203 | Btu/lb | At E-203 condensing temperature | 976.948 |   | 984.962 | 976.579 | 976.969 | 976.953 | 976.947 | 976.948 | 976.948 | 976.948 | 976.948 | 976.948 | 976.948 |
| V2 = a·V1 + b: a |   | Heat balance on effect 2 | 0.9341 |   | 0.932 | 0.9326 | 0.9343 | 0.9341 | 0.9341 | 0.9341 | 0.9341 | 0.9341 | 0.9341 | 0.9341 | 0.9341 |
| V2 = a·V1 + b: b | lb/h |   | 616.424 |   | 669.007 | 642.489 | 613.403 | 616.284 | 616.479 | 616.422 | 616.423 | 616.424 | 616.424 | 616.424 | 616.424 |
| V3 = c·V1 + d: c |   | Heat balance on effect 3 | 0.8184 |   | 0.8422 | 0.8132 | 0.8186 | 0.8185 | 0.8184 | 0.8184 | 0.8184 | 0.8184 | 0.8184 | 0.8184 | 0.8184 |
| V3 = c·V1 + d: d | lb/h |   | 1476.68 |   | 1354.33 | 1533.19 | 1474.4 | 1475.84 | 1476.76 | 1476.69 | 1476.67 | 1476.68 | 1476.68 | 1476.68 | 1476.68 |
| Vapor 1 | lb/h | Overall glycol and total balance, with the two lines above | 4373.61 |   | 4366.14 | 4355.81 | 4374.67 | 4373.81 | 4373.58 | 4373.61 | 4373.61 | 4373.61 | 4373.61 | 4373.61 | 4373.61 |
| Vapor 2 | lb/h | a·V1 + b | 4701.8 |   | 4738.32 | 4704.83 | 4700.81 | 4701.86 | 4701.82 | 4701.8 | 4701.8 | 4701.8 | 4701.8 | 4701.8 | 4701.8 |
| Vapor 3 | lb/h | c·V1 + d | 5055.97 |   | 5031.4 | 5075.42 | 5055.39 | 5055.65 | 5056 | 5055.97 | 5055.97 | 5055.97 | 5055.97 | 5055.97 | 5055.97 |
| Liquor 1 | lb/h | Feed − vapor 1 | 16626.4 |   | 16633.9 | 16644.2 | 16625.3 | 16626.2 | 16626.4 | 16626.4 | 16626.4 | 16626.4 | 16626.4 | 16626.4 | 16626.4 |
| Liquor 2 | lb/h | Liquor 1 − vapor 2 | 11924.6 |   | 11895.5 | 11939.4 | 11924.5 | 11924.3 | 11924.6 | 11924.6 | 11924.6 | 11924.6 | 11924.6 | 11924.6 | 11924.6 |
| Product (liquor 3) | lb/h | Liquor 2 − vapor 3 | 6868.62 |   | 6864.15 | 6863.95 | 6869.13 | 6868.68 | 6868.61 | 6868.62 | 6868.62 | 6868.62 | 6868.62 | 6868.62 | 6868.62 |
| EG in liquor 1 | wt frac | Glycol balance | 0.3502 | 0.384 | 0.3497 | 0.3498 | 0.3502 | 0.3502 | 0.3502 | 0.3502 | 0.3502 | 0.3502 | 0.3502 | 0.3502 | 0.3502 |
| EG in liquor 2 | wt frac | Glycol balance | 0.4815 | 0.514 | 0.482 | 0.4807 | 0.4816 | 0.4815 | 0.4815 | 0.4815 | 0.4815 | 0.4815 | 0.4815 | 0.4815 | 0.4815 |
| Solids in liquor 1 | wt frac | All solids stay in the liquor | 0.0139 | 0.0151 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 | 0.0139 |
| Solids in liquor 2 | wt frac |   | 0.0194 | 0.0202 | 0.0194 | 0.0193 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 |
| Solids in product | wt frac |   | 0.0336 | 0.0314 | 0.0337 | 0.0337 | 0.0336 | 0.0336 | 0.0336 | 0.0336 | 0.0336 | 0.0336 | 0.0336 | 0.0336 | 0.0336 |
| E-201 chest duty | Btu/h | (Vapor 1 latent heat + heat to bring feed to boiling) ÷ (1 − loss) | 5,717,627.77 |   | 5,594,662.92 | 5,749,903.57 | 5,716,702.70 | 5,717,095.47 | 5,717,675.55 | 5,717,634.09 | 5,717,626.59 | 5,717,627.73 | 5,717,627.79 | 5,717,627.77 | 5,717,627.77 |
| E-202 chest duty | Btu/h | Vapor 1 × latent heat | 4,186,276.45 |   | 4,206,815.37 | 4,163,395.02 | 4,187,666.50 | 4,186,556.82 | 4,186,237.86 | 4,186,273.99 | 4,186,277.24 | 4,186,276.45 | 4,186,276.44 | 4,186,276.45 | 4,186,276.45 |
| E-203 chest duty | Btu/h | Vapor 2 × latent heat | 4,593,420.14 |   | 4,667,066.70 | 4,594,638.17 | 4,592,545.70 | 4,593,496.55 | 4,593,428.51 | 4,593,418.27 | 4,593,420.12 | 4,593,420.17 | 4,593,420.14 | 4,593,420.14 | 4,593,420.14 |
| E-203 condensing temperature | °F | Liquor 3 + duty ÷ (U × area) | 183.754 | 170.138 | 184.055 | 183.769 | 183.751 | 183.755 | 183.754 | 183.754 | 183.754 | 183.754 | 183.754 | 183.754 | 183.754 |
| V-202 pressure | mmHg | Water vapor pressure at E-203 condensing temperature | 421.232 |   | 424.02 | 421.367 | 421.196 | 421.234 | 421.232 | 421.232 | 421.232 | 421.232 | 421.232 | 421.232 | 421.232 |
| Liquor 2 temperature | °F | Boiling point at V-202 pressure | 194.999 | 185.138 | 196.777 | 195.03 | 194.961 | 195.001 | 195 | 194.999 | 194.999 | 194.999 | 194.999 | 194.999 | 194.999 |
| E-202 condensing temperature | °F | Liquor 2 + duty ÷ (U × area) | 219.532 | 208.138 | 221.43 | 219.429 | 219.502 | 219.536 | 219.532 | 219.532 | 219.532 | 219.532 | 219.532 | 219.532 | 219.532 |
| V-201 pressure | mmHg | Water vapor pressure at E-202 condensing temperature | 881.447 |   | 914.439 | 879.677 | 880.926 | 881.508 | 881.453 | 881.446 | 881.447 | 881.447 | 881.447 | 881.447 | 881.447 |
| Liquor 1 temperature | °F | Boiling point at V-201 pressure | 227.06 | 220.138 | 230.149 | 226.934 | 227.015 | 227.064 | 227.06 | 227.06 | 227.06 | 227.06 | 227.06 | 227.06 | 227.06 |
| E-201 condensing temperature | °F | Liquor 1 + duty ÷ (U × area) | 254.561 |   | 257.059 | 254.591 | 254.512 | 254.564 | 254.562 | 254.561 | 254.561 | 254.561 | 254.561 | 254.561 | 254.561 |
| E-204 duty | Btu/h | Vapor 3 × latent heat at V-203 saturation temperature | 5,057,868.37 |   | 5,035,555.91 | 5,077,296.25 | 5,057,263.43 | 5,057,555.08 | 5,057,896.78 | 5,057,872.09 | 5,057,867.67 | 5,057,868.35 | 5,057,868.38 | 5,057,868.37 | 5,057,868.37 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (98 more rows and more columns in the original file)

**Sheet: Calc Cases**

| Solver: the five cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain formulas, no circular references. Each block solves one question by repeating the same pass 30 times; it settles to better than 1 part in a million. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 1A: feed given, find chest pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | Units | How it is found | Answer | Start | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question |   | A = feed given. B = chest pressure given. | A |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed given | lb/h | Used by question A | 21000 |   |   |   |   |   |   |   |   |   |   |   |   |
| EG in feed | wt frac | As received, solids counted in the total | 0.38 |   |   |   |   |   |   |   |   |   |   |   |   |
| Solids in feed | wt frac |   | 0.014 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed temperature | °F | At the E-205 outlet | 165 |   |   |   |   |   |   |   |   |   |   |   |   |
| V-203 pressure | mmHg |   | 76.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| EG in product | wt frac | As received, solids counted in the total | 0.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Chest pressure given | psig | Used by question B | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
| Condensing temperature at that pressure | °F | Saturation temperature of water | 248.767 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-201 | Btu/h·°F |   | 207900 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-202 | Btu/h·°F |   | 170640 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-203 | Btu/h·°F |   | 126400 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed heat capacity | Btu/lb·°F | Mixed by weight | 0.8489 |   |   |   |   |   |   |   |   |   |   |   |   |
| Input check |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Passes |   | Each column is one full pass through the three effects. The Answer column is the last pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed | lb/h | B: last feed × ΔT available ÷ ΔT used, held to P-201 and E-204 limits | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 | 21000 |
| EG in liquor 1, solids left out | mol frac | From weight fractions, water and EG only | 0.1975 |   | 0.2061 | 0.1971 | 0.1974 | 0.1975 | 0.1975 | 0.1975 | 0.1975 | 0.1975 | 0.1975 | 0.1975 | 0.1975 |
| EG in liquor 2, solids left out | mol frac |   | 0.2881 |   | 0.2871 | 0.2887 | 0.2879 | 0.2881 | 0.2881 | 0.2881 | 0.2881 | 0.2881 | 0.2881 | 0.2881 | 0.2881 |
| EG in liquor 3, solids left out | mol frac |   | 0.5786 |   | 0.5766 | 0.5785 | 0.5786 | 0.5786 | 0.5786 | 0.5786 | 0.5786 | 0.5786 | 0.5786 | 0.5786 | 0.5786 |
| Liquor 3 temperature | °F | Boiling point at V-203 pressure (Raoult) | 147.043 | 145.138 | 146.873 | 147.041 | 147.043 | 147.043 | 147.043 | 147.043 | 147.043 | 147.043 | 147.043 | 147.043 | 147.043 |
| EG in vapor 1 | wt frac | In equilibrium with liquor 1 | 0.0193 |   | 0.02 | 0.0193 | 0.0193 | 0.0193 | 0.0193 | 0.0193 | 0.0193 | 0.0193 | 0.0193 | 0.0193 | 0.0193 |
| EG in vapor 2 | wt frac | In equilibrium with liquor 2 | 0.0238 |   | 0.0222 | 0.0239 | 0.0238 | 0.0238 | 0.0238 | 0.0238 | 0.0238 | 0.0238 | 0.0238 | 0.0238 | 0.0238 |
| EG in vapor 3 | wt frac | In equilibrium with liquor 3 | 0.0479 |   | 0.0474 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 |
| Latent heat, vapor 1 made | Btu/lb | At liquor 1 temperature | 952.237 |   | 953.049 | 951.797 | 952.25 | 952.249 | 952.236 | 952.237 | 952.237 | 952.237 | 952.237 | 952.237 | 952.237 |
| Latent heat, vapor 2 made | Btu/lb | At liquor 2 temperature | 968.346 |   | 973.254 | 968.148 | 968.317 | 968.355 | 968.345 | 968.345 | 968.346 | 968.346 | 968.346 | 968.346 | 968.346 |
| Latent heat, vapor 3 made | Btu/lb | At liquor 3 temperature | 981.732 |   | 982.103 | 981.737 | 981.731 | 981.732 | 981.732 | 981.732 | 981.732 | 981.732 | 981.732 | 981.732 | 981.732 |
| Latent heat, vapor 1 condensed in E-202 | Btu/lb | At E-202 condensing temperature | 958.936 |   | 960.401 | 958.832 | 958.931 | 958.944 | 958.935 | 958.935 | 958.936 | 958.936 | 958.936 | 958.936 | 958.936 |
| Latent heat, vapor 2 condensed in E-203 | Btu/lb | At E-203 condensing temperature | 977.629 |   | 982.431 | 977.414 | 977.626 | 977.633 | 977.628 | 977.629 | 977.629 | 977.629 | 977.629 | 977.629 | 977.629 |
| V2 = a·V1 + b: a |   | Heat balance on effect 2 | 0.9393 |   | 0.9314 | 0.9389 | 0.9394 | 0.9393 | 0.9393 | 0.9393 | 0.9393 | 0.9393 | 0.9393 | 0.9393 | 0.9393 |
| V2 = a·V1 + b: b | lb/h |   | 559.29 |   | 641.088 | 567.804 | 558.198 | 559.204 | 559.312 | 559.291 | 559.29 | 559.29 | 559.29 | 559.29 | 559.29 |
| V3 = c·V1 + d: c |   | Heat balance on effect 3 | 0.8292 |   | 0.8384 | 0.8282 | 0.8291 | 0.8292 | 0.8292 | 0.8292 | 0.8292 | 0.8292 | 0.8292 | 0.8292 | 0.8292 |
| V3 = c·V1 + d: d | lb/h |   | 1331.57 |   | 1298.29 | 1343.12 | 1331.43 | 1331.26 | 1331.59 | 1331.57 | 1331.56 | 1331.57 | 1331.57 | 1331.57 | 1331.57 |
| Vapor 1 | lb/h | Overall glycol and total balance, with the two lines above | 3461.22 |   | 3439.33 | 3456.01 | 3461.56 | 3461.31 | 3461.21 | 3461.22 | 3461.22 | 3461.22 | 3461.22 | 3461.22 | 3461.22 |
| Vapor 2 | lb/h | a·V1 + b | 3810.51 |   | 3844.35 | 3812.81 | 3810.02 | 3810.51 | 3810.51 | 3810.51 | 3810.51 | 3810.51 | 3810.51 | 3810.51 | 3810.51 |
| Vapor 3 | lb/h | c·V1 + d | 4201.51 |   | 4181.73 | 4205.37 | 4201.58 | 4201.38 | 4201.51 | 4201.51 | 4201.51 | 4201.51 | 4201.51 | 4201.51 | 4201.51 |
| Liquor 1 | lb/h | Feed − vapor 1 | 17538.8 |   | 17560.7 | 17544 | 17538.4 | 17538.7 | 17538.8 | 17538.8 | 17538.8 | 17538.8 | 17538.8 | 17538.8 | 17538.8 |
| Liquor 2 | lb/h | Liquor 1 − vapor 2 | 13728.3 |   | 13716.3 | 13731.2 | 13728.4 | 13728.2 | 13728.3 | 13728.3 | 13728.3 | 13728.3 | 13728.3 | 13728.3 | 13728.3 |
| Product (liquor 3) | lb/h | Liquor 2 − vapor 3 | 9526.77 |   | 9534.59 | 9525.81 | 9526.84 | 9526.8 | 9526.76 | 9526.77 | 9526.77 | 9526.77 | 9526.77 | 9526.77 | 9526.77 |
| EG in liquor 1 | wt frac | Glycol balance | 0.4512 | 0.464 | 0.4505 | 0.451 | 0.4512 | 0.4512 | 0.4512 | 0.4512 | 0.4512 | 0.4512 | 0.4512 | 0.4512 | 0.4512 |
| EG in liquor 2 | wt frac | Glycol balance | 0.5698 | 0.569 | 0.5706 | 0.5697 | 0.5698 | 0.5698 | 0.5698 | 0.5698 | 0.5698 | 0.5698 | 0.5698 | 0.5698 | 0.5698 |
| Solids in liquor 1 | wt frac | All solids stay in the liquor | 0.0168 | 0.0171 | 0.0167 | 0.0168 | 0.0168 | 0.0168 | 0.0168 | 0.0168 | 0.0168 | 0.0168 | 0.0168 | 0.0168 | 0.0168 |
| Solids in liquor 2 | wt frac |   | 0.0214 | 0.021 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 | 0.0214 |
| Solids in product | wt frac |   | 0.0309 | 0.0295 | 0.0308 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 |
| E-201 chest duty | Btu/h | (Vapor 1 latent heat + heat to bring feed to boiling) ÷ (1 − loss) | 4,401,558.09 |   | 4,347,750.65 | 4,407,087.79 | 4,401,759.83 | 4,401,368.20 | 4,401,568.47 | 4,401,562.30 | 4,401,557.56 | 4,401,558.01 | 4,401,558.11 | 4,401,558.09 | 4,401,558.09 |
| E-202 chest duty | Btu/h | Vapor 1 × latent heat | 3,319,085.13 |   | 3,303,134.19 | 3,313,732.98 | 3,319,393.17 | 3,319,196.82 | 3,319,073.31 | 3,319,082.93 | 3,319,085.54 | 3,319,085.16 | 3,319,085.12 | 3,319,085.13 | 3,319,085.13 |
| E-203 chest duty | Btu/h | Vapor 2 × latent heat | 3,725,260.72 |   | 3,776,805.34 | 3,726,699.30 | 3,724,777.61 | 3,725,282.33 | 3,725,266.37 | 3,725,259.91 | 3,725,260.66 | 3,725,260.75 | 3,725,260.72 | 3,725,260.72 | 3,725,260.72 |
| E-203 condensing temperature | °F | Liquor 3 + duty ÷ (U × area) | 176.515 | 170.138 | 176.753 | 176.524 | 176.512 | 176.515 | 176.515 | 176.515 | 176.515 | 176.515 | 176.515 | 176.515 | 176.515 |
| V-202 pressure | mmHg | Water vapor pressure at E-203 condensing temperature | 358.668 |   | 360.588 | 358.742 | 358.64 | 358.669 | 358.668 | 358.668 | 358.668 | 358.668 | 358.668 | 358.668 | 358.668 |
| Liquor 2 temperature | °F | Boiling point at V-202 pressure | 191.703 | 185.138 | 191.915 | 191.754 | 191.69 | 191.704 | 191.704 | 191.703 | 191.703 | 191.703 | 191.703 | 191.703 | 191.703 |
| E-202 condensing temperature | °F | Liquor 2 + duty ÷ (U × area) | 211.154 | 208.138 | 211.272 | 211.174 | 211.143 | 211.155 | 211.155 | 211.154 | 211.154 | 211.154 | 211.154 | 211.154 | 211.154 |
| V-201 pressure | mmHg | Water vapor pressure at E-202 condensing temperature | 747.375 |   | 749.136 | 747.664 | 747.207 | 747.386 | 747.379 | 747.374 | 747.375 | 747.375 | 747.375 | 747.375 | 747.375 |
| Liquor 1 temperature | °F | Boiling point at V-201 pressure | 222.084 | 220.138 | 222.751 | 222.074 | 222.066 | 222.085 | 222.084 | 222.084 | 222.084 | 222.084 | 222.084 | 222.084 | 222.084 |
| E-201 condensing temperature | °F | Liquor 1 + duty ÷ (U × area) | 243.255 |   | 243.664 | 243.272 | 243.239 | 243.256 | 243.256 | 243.255 | 243.255 | 243.255 | 243.255 | 243.255 | 243.255 |
| E-204 duty | Btu/h | Vapor 3 × latent heat at V-203 saturation temperature | 4,205,486.14 |   | 4,186,837.81 | 4,209,371.77 | 4,205,554.31 | 4,205,362.31 | 4,205,493.32 | 4,205,488.94 | 4,205,485.79 | 4,205,486.09 | 4,205,486.15 | 4,205,486.14 | 4,205,486.14 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (738 more rows and more columns in the original file)

**Sheet: Calc Tests**

| Solver: June test runs and commissioning check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain formulas, no circular references. Each block solves one question by repeating the same pass 30 times; it settles to better than 1 part in a million. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TR-1A: measured feed, find chest pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | Units | How it is found | Answer | Start | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question |   | A = feed given. B = chest pressure given. | A |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed given | lb/h | Used by question A | 20949.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| EG in feed | wt frac | As received, solids counted in the total | 0.3825 |   |   |   |   |   |   |   |   |   |   |   |   |
| Solids in feed | wt frac |   | 0.0142 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed temperature | °F | At the E-205 outlet | 165.892 |   |   |   |   |   |   |   |   |   |   |   |   |
| V-203 pressure | mmHg |   | 75.8288 |   |   |   |   |   |   |   |   |   |   |   |   |
| EG in product | wt frac | As received, solids counted in the total | 0.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Chest pressure given | psig | Used by question B | 12.4408 |   |   |   |   |   |   |   |   |   |   |   |   |
| Condensing temperature at that pressure | °F | Saturation temperature of water | 243.64 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-201 | Btu/h·°F |   | 207900 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-202 | Btu/h·°F |   | 170640 |   |   |   |   |   |   |   |   |   |   |   |   |
| U × area, E-203 | Btu/h·°F |   | 126400 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed heat capacity | Btu/lb·°F | Mixed by weight | 0.8478 |   |   |   |   |   |   |   |   |   |   |   |   |
| Input check |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Passes |   | Each column is one full pass through the three effects. The Answer column is the last pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed | lb/h | B: last feed × ΔT available ÷ ΔT used, held to P-201 and E-204 limits | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 | 20949.2 |
| EG in liquor 1, solids left out | mol frac | From weight fractions, water and EG only | 0.1992 |   | 0.2075 | 0.1987 | 0.1991 | 0.1992 | 0.1992 | 0.1992 | 0.1992 | 0.1992 | 0.1992 | 0.1992 | 0.1992 |
| EG in liquor 2, solids left out | mol frac |   | 0.2899 |   | 0.2884 | 0.2905 | 0.2897 | 0.2899 | 0.2899 | 0.2899 | 0.2899 | 0.2899 | 0.2899 | 0.2899 | 0.2899 |
| EG in liquor 3, solids left out | mol frac |   | 0.5789 |   | 0.5769 | 0.5788 | 0.5789 | 0.5789 | 0.5789 | 0.5789 | 0.5789 | 0.5789 | 0.5789 | 0.5789 | 0.5789 |
| Liquor 3 temperature | °F | Boiling point at V-203 pressure (Raoult) | 146.879 | 144.966 | 146.709 | 146.877 | 146.879 | 146.879 | 146.879 | 146.879 | 146.879 | 146.879 | 146.879 | 146.879 | 146.879 |
| EG in vapor 1 | wt frac | In equilibrium with liquor 1 | 0.0194 |   | 0.0201 | 0.0195 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 | 0.0194 |
| EG in vapor 2 | wt frac | In equilibrium with liquor 2 | 0.0239 |   | 0.0223 | 0.024 | 0.0239 | 0.0239 | 0.0239 | 0.0239 | 0.0239 | 0.0239 | 0.0239 | 0.0239 | 0.0239 |
| EG in vapor 3 | wt frac | In equilibrium with liquor 3 | 0.0479 |   | 0.0474 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 | 0.0479 |
| Latent heat, vapor 1 made | Btu/lb | At liquor 1 temperature | 952.404 |   | 953.079 | 952.01 | 952.416 | 952.415 | 952.403 | 952.404 | 952.404 | 952.404 | 952.404 | 952.404 | 952.404 |
| Latent heat, vapor 2 made | Btu/lb | At liquor 2 temperature | 968.459 |   | 973.304 | 968.292 | 968.431 | 968.468 | 968.459 | 968.459 | 968.46 | 968.46 | 968.459 | 968.459 | 968.459 |
| Latent heat, vapor 3 made | Btu/lb | At liquor 3 temperature | 981.849 |   | 982.22 | 981.855 | 981.848 | 981.849 | 981.849 | 981.849 | 981.849 | 981.849 | 981.849 | 981.849 | 981.849 |
| Latent heat, vapor 1 condensed in E-202 | Btu/lb | At E-202 condensing temperature | 959.155 |   | 960.43 | 959.087 | 959.149 | 959.162 | 959.154 | 959.155 | 959.155 | 959.155 | 959.155 | 959.155 | 959.155 |
| Latent heat, vapor 2 condensed in E-203 | Btu/lb | At E-203 condensing temperature | 977.8 |   | 982.48 | 977.595 | 977.796 | 977.804 | 977.8 | 977.8 | 977.8 | 977.8 | 977.8 | 977.8 | 977.8 |
| V2 = a·V1 + b: a |   | Heat balance on effect 2 | 0.9395 |   | 0.9313 | 0.9392 | 0.9396 | 0.9395 | 0.9395 | 0.9395 | 0.9395 | 0.9395 | 0.9395 | 0.9395 | 0.9395 |
| V2 = a·V1 + b: b | lb/h |   | 555.68 |   | 638.696 | 563.67 | 554.624 | 555.601 | 555.7 | 555.68 | 555.679 | 555.68 | 555.68 | 555.68 | 555.68 |
| V3 = c·V1 + d: c |   | Heat balance on effect 3 | 0.8297 |   | 0.8383 | 0.8288 | 0.8297 | 0.8297 | 0.8297 | 0.8297 | 0.8297 | 0.8297 | 0.8297 | 0.8297 | 0.8297 |
| V3 = c·V1 + d: d | lb/h |   | 1322.63 |   | 1293.21 | 1333 | 1322.5 | 1322.35 | 1322.65 | 1322.63 | 1322.63 | 1322.63 | 1322.63 | 1322.63 | 1322.63 |
| Vapor 1 | lb/h | Overall glycol and total balance, with the two lines above | 3430.64 |   | 3407.89 | 3425.8 | 3430.97 | 3430.72 | 3430.63 | 3430.63 | 3430.64 | 3430.64 | 3430.64 | 3430.64 | 3430.64 |
| Vapor 2 | lb/h | a·V1 + b | 3778.84 |   | 3812.62 | 3781.1 | 3778.38 | 3778.85 | 3778.85 | 3778.84 | 3778.84 | 3778.84 | 3778.84 | 3778.84 | 3778.84 |
| Vapor 3 | lb/h | c·V1 + d | 4169.03 |   | 4150.13 | 4172.45 | 4169.1 | 4168.92 | 4169.04 | 4169.04 | 4169.03 | 4169.03 | 4169.03 | 4169.03 | 4169.03 |
| Liquor 1 | lb/h | Feed − vapor 1 | 17518.6 |   | 17541.3 | 17523.4 | 17518.3 | 17518.5 | 17518.6 | 17518.6 | 17518.6 | 17518.6 | 17518.6 | 17518.6 | 17518.6 |
| Liquor 2 | lb/h | Liquor 1 − vapor 2 | 13739.8 |   | 13728.7 | 13742.3 | 13739.9 | 13739.7 | 13739.8 | 13739.8 | 13739.8 | 13739.8 | 13739.8 | 13739.8 | 13739.8 |
| Product (liquor 3) | lb/h | Liquor 2 − vapor 3 | 9570.72 |   | 9578.59 | 9569.89 | 9570.78 | 9570.75 | 9570.72 | 9570.72 | 9570.72 | 9570.72 | 9570.72 | 9570.72 | 9570.72 |
| EG in liquor 1 | wt frac | Glycol balance | 0.4536 | 0.466 | 0.4529 | 0.4535 | 0.4536 | 0.4536 | 0.4536 | 0.4536 | 0.4536 | 0.4536 | 0.4536 | 0.4536 | 0.4536 |
| EG in liquor 2 | wt frac | Glycol balance | 0.5718 | 0.5704 | 0.5725 | 0.5716 | 0.5718 | 0.5718 | 0.5718 | 0.5718 | 0.5718 | 0.5718 | 0.5718 | 0.5718 | 0.5718 |
| Solids in liquor 1 | wt frac | All solids stay in the liquor | 0.017 | 0.0173 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 | 0.017 |
| Solids in liquor 2 | wt frac |   | 0.0217 | 0.0212 | 0.0217 | 0.0216 | 0.0217 | 0.0217 | 0.0217 | 0.0217 | 0.0217 | 0.0217 | 0.0217 | 0.0217 | 0.0217 |
| Solids in product | wt frac |   | 0.0311 | 0.0297 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 | 0.0311 |
| E-201 chest duty | Btu/h | (Vapor 1 latent heat + heat to bring feed to boiling) ÷ (1 − loss) | 4,345,370.72 |   | 4,294,294.95 | 4,350,210.49 | 4,345,571.67 | 4,345,197.25 | 4,345,380.21 | 4,345,374.60 | 4,345,370.22 | 4,345,370.65 | 4,345,370.73 | 4,345,370.72 | 4,345,370.72 |
| E-202 chest duty | Btu/h | Vapor 1 × latent heat | 3,290,511.86 |   | 3,273,043.31 | 3,285,638.51 | 3,290,809.86 | 3,290,613.60 | 3,290,500.88 | 3,290,509.84 | 3,290,512.24 | 3,290,511.89 | 3,290,511.85 | 3,290,511.86 | 3,290,511.86 |
| E-203 chest duty | Btu/h | Vapor 2 × latent heat | 3,694,952.96 |   | 3,745,824.58 | 3,696,383.78 | 3,694,484.45 | 3,694,973.23 | 3,694,958.29 | 3,694,952.21 | 3,694,952.90 | 3,694,952.99 | 3,694,952.96 | 3,694,952.96 | 3,694,952.96 |
| E-203 condensing temperature | °F | Liquor 3 + duty ÷ (U × area) | 176.111 | 169.966 | 176.344 | 176.12 | 176.108 | 176.111 | 176.111 | 176.111 | 176.111 | 176.111 | 176.111 | 176.111 | 176.111 |
| V-202 pressure | mmHg | Water vapor pressure at E-203 condensing temperature | 355.421 |   | 357.286 | 355.494 | 355.394 | 355.422 | 355.421 | 355.421 | 355.421 | 355.421 | 355.421 | 355.421 | 355.421 |
| Liquor 2 temperature | °F | Boiling point at V-202 pressure | 191.395 | 184.966 | 191.567 | 191.444 | 191.383 | 191.395 | 191.395 | 191.395 | 191.395 | 191.395 | 191.395 | 191.395 | 191.395 |
| E-202 condensing temperature | °F | Liquor 2 + duty ÷ (U × area) | 210.678 | 207.966 | 210.748 | 210.699 | 210.668 | 210.679 | 210.678 | 210.678 | 210.678 | 210.678 | 210.678 | 210.678 | 210.678 |
| V-201 pressure | mmHg | Water vapor pressure at E-202 condensing temperature | 740.298 |   | 741.331 | 740.605 | 740.146 | 740.308 | 740.301 | 740.297 | 740.297 | 740.298 | 740.298 | 740.298 | 740.298 |
| Liquor 1 temperature | °F | Boiling point at V-201 pressure | 221.694 | 219.966 | 222.297 | 221.685 | 221.678 | 221.695 | 221.694 | 221.694 | 221.694 | 221.694 | 221.694 | 221.694 | 221.694 |
| E-201 condensing temperature | °F | Liquor 1 + duty ÷ (U × area) | 242.595 |   | 242.952 | 242.609 | 242.58 | 242.596 | 242.596 | 242.595 | 242.595 | 242.595 | 242.595 | 242.595 | 242.595 |
| E-204 duty | Btu/h | Vapor 3 × latent heat at V-203 saturation temperature | 4,173,493.76 |   | 4,155,704.39 | 4,176,930.52 | 4,173,561.23 | 4,173,380.64 | 4,173,500.37 | 4,173,496.34 | 4,173,493.43 | 4,173,493.71 | 4,173,493.77 | 4,173,493.76 | 4,173,493.76 |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (658 more rows and more columns in the original file)

**Sheet: Historian**

| Historian export   EV-200   interval 15 min, snapshot |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | Tag | FT-201 | TT-202 | FT-210 | PT-210 | PT-211 | TT-211 | PT-221 | TT-221 | PT-231 | TT-231 | FT-235 | FT-240 |
|   | Description | Feed to EV-201 | Feed temp, E-205 outlet | Steam to E-201 | E-201 chest pressure | V-201 vapor pressure | Effect 1 liquor temp | V-202 vapor pressure | Effect 2 liquor temp | V-203 vapor pressure | Effect 3 liquor temp | Product to T-230 | Combined process condensate to T-240 |
| Run | Time | lb/h | °F | lb/h | psig | psia | °F | psia | °F | inHg abs | °F | lb/h | lb/h |
| TR-1 | 2026-06-09 10:00 | 20900 | 165.4 | 4680 | 12.59 | 14.52 | 222.2 | 7.05 | 192.1 | 2.92 | 147.2 | 9410 | 11520 |
| TR-1 | 2026-06-09 10:15 | 20860 | 165.9 | 4580 | 12.44 | 14.55 | 221.8 | 7.02 | 192.2 | 3 | 147.8 | 9480 | 11470 |
| TR-1 | 2026-06-09 10:30 | 20920 | 166.4 | 4580 | 12.24 | 14.5 | 222.2 | 7.02 | 192 | 3.02 | 147.5 | 9570 | 11510 |
| TR-1 | 2026-06-09 10:45 | 20940 | 165.3 | 4560 | 12.35 | 14.64 | 222.8 | 6.97 | 192.4 | 3.02 | 147.2 | 9630 | 11580 |
| TR-1 | 2026-06-09 11:00 | 21000 | 165.9 | 4490 | 12.46 | 14.54 | 222.2 | 6.97 | 192.2 | 3.04 | 147.4 | 9580 | 11500 |
| TR-1 | 2026-06-09 11:15 | 21040 | 166 | 4620 | 12.28 | 14.51 | 222.2 | 7.04 | 191.9 | 2.98 | 147.1 | 9510 | 11430 |
| TR-1 | 2026-06-09 11:30 | 20990 | 166 | 4560 | 12.49 | 14.52 | 222.8 | 7 | 192.2 | 2.98 | 146.8 | 9510 | 11440 |
| TR-1 | 2026-06-09 11:45 | 20810 | 165.4 | 4590 | 12.42 | 14.53 | 222.5 | 7.06 | 192.5 | 2.97 | 146.4 | 9580 | 11470 |
| TR-1 | 2026-06-09 12:00 | 21030 | 166.2 | 4590 | 12.36 | 14.43 | 222.5 | 7.13 | 191.5 | 3.03 | 147.2 | 9610 | 11560 |
| TR-1 | 2026-06-09 12:15 | 20880 | 165.9 | 4680 | 12.46 | 14.51 | 222.4 | 7.08 | 192.3 | 2.94 | 147.4 | 9610 | 11510 |
| TR-1 | 2026-06-09 12:30 | 20990 | 165.5 | 4580 | 12.7 | 14.49 | 222.4 | 6.94 | 192.2 | 2.98 | 147.7 | 9550 | 11390 |
| TR-1 | 2026-06-09 12:45 | 20940 | 165.8 | 4580 | 12.55 | 14.55 | 221.7 | 7.07 | 191.9 | 2.99 | 147.6 | 9580 | 11530 |
| TR-1 | 2026-06-09 13:00 | 21040 | 166.9 | 4610 | 12.39 | 14.57 | 222.3 | 7.01 | 191.8 | 2.94 | 146.9 | 9660 | 11500 |
| TR-2 | 2026-06-11 09:30 | 17510 | 163.3 | 3770 | 6.06 | 11.77 | 211.6 | 5.97 | 184.4 | 2.9 | 145.8 | 7870 | 9670 |
| TR-2 | 2026-06-11 09:45 | 17340 | 163.8 | 3730 | 5.99 | 11.72 | 211.6 | 5.96 | 185.3 | 2.9 | 146.1 | 7900 | 9560 |
| TR-2 | 2026-06-11 10:00 | 17420 | 163.7 | 3700 | 6.15 | 11.83 | 211.3 | 5.98 | 184.4 | 2.89 | 144.7 | 7990 | 9580 |
| TR-2 | 2026-06-11 10:15 | 17690 | 163.4 | 3780 | 5.99 | 11.76 | 211.6 | 5.98 | 184.9 | 2.82 | 144.9 | 7850 | 9510 |
| TR-2 | 2026-06-11 10:30 | 17520 | 163.2 | 3730 | 6.2 | 11.73 | 211.5 | 5.96 | 184.7 | 2.91 | 145.4 | 8010 | 9470 |
| TR-2 | 2026-06-11 10:45 | 17690 | 162.8 | 3720 | 6.14 | 11.82 | 211.7 | 5.92 | 184.7 | 2.86 | 145.1 | 7900 | 9410 |
| TR-2 | 2026-06-11 11:00 | 17680 | 163.4 | 3700 | 6.21 | 11.74 | 211.3 | 6.08 | 184.8 | 2.91 | 144.6 | 8000 | 9650 |
| TR-2 | 2026-06-11 11:15 | 17490 | 164.1 | 3760 | 6.14 | 11.84 | 211.7 | 6.04 | 185 | 2.88 | 145.7 | 8030 | 9520 |
| TR-2 | 2026-06-11 11:30 | 17400 | 163 | 3790 | 6.1 | 11.72 | 210.7 | 5.96 | 184.9 | 2.88 | 144.4 | 7870 | 9550 |
| TR-2 | 2026-06-11 11:45 | 17540 | 163 | 3670 | 6.1 | 11.79 | 211.6 | 6.01 | 184.3 | 2.94 | 145.6 | 7860 | 9470 |
| TR-2 | 2026-06-11 12:00 | 17590 | 163.7 | 3740 | 6.03 | 11.76 | 211.9 | 6.04 | 185.2 | 2.84 | 145.2 | 7820 | 9520 |
| TR-2 | 2026-06-11 12:15 | 17420 | 163.4 | 3810 | 6.13 | 11.73 | 211.4 | 5.89 | 184.7 | 2.89 | 146 | 7940 | 9410 |
| TR-2 | 2026-06-11 12:30 | 17470 | 163.2 | 3730 | 6.2 | 11.86 | 211.7 | 6 | 185.2 | 2.94 | 144.5 | 7910 | 9560 |
| TR-3 | 2026-06-16 11:00 | 19350 | 159.6 | 4940 | 13.02 | 15.22 | 222.6 | 7.42 | 192.2 | 3.12 | 149.1 | 7540 | 11700 |
| TR-3 | 2026-06-16 11:15 | 19420 | 160.7 | 4920 | 13.16 | 15.25 | 222.6 | 7.48 | 193 | 3.14 | 149.8 | 7690 | 11780 |
| TR-3 | 2026-06-16 11:30 | 19430 | 161.5 | 4890 | 13.04 | 15.15 | 223.2 | 7.49 | 192.5 | 3.08 | 149.1 | 7710 | 11740 |
| TR-3 | 2026-06-16 11:45 | 19280 | 160.2 | 4810 | 12.93 | 15.2 | 222.7 | 7.42 | 192.9 | 3.1 | 149 | 7590 | 11940 |
| TR-3 | 2026-06-16 12:00 | 19540 | 160.7 | 4860 | 13.06 | 15.18 | 222.7 | 7.45 | 193.1 | 3.12 | 149.6 | 7740 | 12000 |
| TR-3 | 2026-06-16 12:15 | 19390 | 160.3 | 4890 | 13.21 | 15.1 | 222.3 | 7.48 | 192.8 | 3.1 | 149.6 | 7560 | 11870 |
| TR-3 | 2026-06-16 12:30 | 19370 | 160.6 | 4890 | 13.18 | 15.24 | 222.6 | 7.56 | 193.1 | 3.1 | 150 | 7600 | 11840 |
| TR-3 | 2026-06-16 12:45 | 19240 | 160.6 | 4880 | 13.07 | 15.19 | 222.7 | 7.42 | Bad | 3.09 | 149.4 | 7700 | 11790 |
| TR-3 | 2026-06-16 13:00 | 19440 | 160.8 | 4820 | 12.76 | 15.02 | 222.9 | 7.44 | 193.4 | 3.07 | 149 | 7540 | 11860 |
| TR-3 | 2026-06-16 13:15 | 19460 | 160.2 | 4920 | 13.12 | 15.18 | 222.8 | 7.49 | 192.5 | 3.09 | 149.2 | 7520 | 11820 |
| TR-3 | 2026-06-16 13:30 | 19400 | 160 | 4890 | 13.22 | 15.13 | 222.6 | 7.47 | 192.4 | 3.1 | 149.2 | 7570 | 11890 |
| TR-3 | 2026-06-16 13:45 | 19390 | 160.8 | 4850 | 13.14 | 15.18 | 223.2 | 7.49 | 192.8 | 3.11 | 149.3 | 7510 | 11780 |
| TR-3 | 2026-06-16 14:00 | 19530 | 160.7 | 4910 | 13.16 | 15.14 | 222.9 | 7.41 | 192.8 | 3.09 | 149.7 | 7730 | 11840 |
| TR-4 | 2026-06-18 10:00 | 22630 | 168.3 | 4210 | 10.84 | 13.75 | 220.2 | 6.66 | 190.6 | 3.19 | 146.9 | 11790 | 10870 |
| TR-4 | 2026-06-18 10:15 | 22660 | 168.1 | 4240 | 10.8 | 13.81 | 220.9 | 6.62 | 190.5 | 3.25 | 146.6 | 11700 | 10840 |
| TR-4 | 2026-06-18 10:30 | 22490 | 168.3 | 4300 | 10.9 | 13.64 | 220.8 | 6.59 | 189.8 | 3.2 | 146.5 | 11770 | 10820 |
| TR-4 | 2026-06-18 10:45 | 22490 | 168.2 | 4310 | 10.77 | 13.64 | 221.1 | 6.52 | 191 | 3.27 | 147.4 | 11800 | 10740 |
| TR-4 | 2026-06-18 11:00 | 22460 | 168.1 | 4320 | 10.93 | 13.66 | 220.8 | 6.48 | 189.9 | 3.2 | 146.8 | 11950 | 10800 |
| TR-4 | 2026-06-18 11:15 | 22410 | 167.9 | 4310 | 10.75 | 13.67 | 221.2 | 6.57 | 190.2 | 3.27 | 147.2 | 11880 | 10830 |
| TR-4 | 2026-06-18 11:30 | 22620 | 168.7 | 4310 | 11.27 | 13.79 | 220.7 | 6.66 | 190.1 | 3.22 | 147.4 | 11810 | 10770 |
| TR-4 | 2026-06-18 11:45 | 22520 | 168 | 4250 | 10.89 | 13.68 | 221.2 | 6.57 | 190.4 | 3.21 | 146.6 | 11800 | 10770 |
| TR-4 | 2026-06-18 12:00 | 22500 | 168.4 | 4290 | 10.7 | 13.7 | 221.2 | 6.63 | 190.3 | 3.18 | 146.6 | 11900 | 10750 |
| TR-4 | 2026-06-18 12:15 | 22340 | 167.8 | 4270 | 11.1 | 13.62 | 221 | 6.62 | 190.1 | 3.15 | 147 | 11890 | 10820 |
| TR-4 | 2026-06-18 12:30 | 22650 | 168.1 | 4310 | 11.11 | 13.7 | 220.8 | 6.62 | 190.2 | 3.2 | 146.7 | 11930 | 10560 |
| TR-4 | 2026-06-18 12:45 | 22730 | 168.2 | 4250 | 10.79 | 13.68 | 220.9 | 6.65 | 190.2 | 3.21 | 147.3 | 11780 | 10910 |
| TR-4 | 2026-06-18 13:00 | 22600 | 167.7 | 4300 | 11 | 13.73 | 221 | 6.62 | 190.5 | 3.24 | 147.1 | 11880 | 10830 |

**Sheet: Lab**

| Lab results, EV-200 test runs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| EG by GC (TCG-LAB-07), dissolved solids as ash plus chloride (TCG-LAB-11). Both wt% of sample as received. Water by difference. |   |   |   |   |   |   |
| Sample no. | Run | Time | Stream | EG, wt% | Dissolved solids, wt% | Analyst |
| L-26061 | TR-1 | 2026-06-09 10:45 | Feed | 38 | 1.45 | EJ |
| L-26062 | TR-1 | 2026-06-09 10:45 | Effect 1 liquor | 45.4 | 1.69 | EJ |
| L-26063 | TR-1 | 2026-06-09 10:45 | Effect 2 liquor | 57 | 2.16 | EJ |
| L-26064 | TR-1 | 2026-06-09 10:45 | Product | 79.9 | 3.14 | EJ |
| L-26065 | TR-1 | 2026-06-09 10:45 | Combined process condensate | 3.19 | &lt;0.01 | EJ |
| L-26069 | TR-1 | 2026-06-09 12:30 | Feed | 38.5 | 1.39 | EJ |
| L-26070 | TR-1 | 2026-06-09 12:30 | Effect 1 liquor | 45.1 | 1.67 | EJ |
| L-26071 | TR-1 | 2026-06-09 12:30 | Effect 2 liquor | 56.8 | 2.12 | EJ |
| L-26072 | TR-1 | 2026-06-09 12:30 | Product | 80.1 | 3.15 | EJ |
| L-26073 | TR-1 | 2026-06-09 12:30 | Combined process condensate | 3.17 | &lt;0.01 | EJ |
| L-26077 | TR-2 | 2026-06-11 10:15 | Feed | 37.7 | 1.39 | WS |
| L-26078 | TR-2 | 2026-06-11 10:15 | Effect 1 liquor | 45.4 | 1.66 | WS |
| L-26079 | TR-2 | 2026-06-11 10:15 | Effect 2 liquor | 57.1 | 2.15 | WS |
| L-26080 | TR-2 | 2026-06-11 10:15 | Product | 79.6 | 3.06 | WS |
| L-26081 | TR-2 | 2026-06-11 10:15 | Combined process condensate | 2.99 | &lt;0.01 | WS |
| L-26085 | TR-2 | 2026-06-11 12:00 | Feed | 37.9 | 1.38 | WS |
| L-26086 | TR-2 | 2026-06-11 12:00 | Effect 1 liquor | 45.6 | 1.68 | WS |
| L-26087 | TR-2 | 2026-06-11 12:00 | Effect 2 liquor | 56.7 | 2.04 | WS |
| L-26088 | TR-2 | 2026-06-11 12:00 | Product | 80.1 | 3.08 | WS |
| L-26089 | TR-2 | 2026-06-11 12:00 | Combined process condensate | 2.85 | &lt;0.01 | WS |
| L-26093 | TR-3 | 2026-06-16 11:45 | Feed | 33.1 | 1.24 | EJ |
| L-26094 | TR-3 | 2026-06-16 11:45 | Effect 1 liquor | 40 | 1.58 | EJ |
| L-26095 | TR-3 | 2026-06-16 11:45 | Effect 2 liquor | 53.5 | 2.05 | EJ |
| L-26096 | TR-3 | 2026-06-16 11:45 | Product | 80.4 | 3.19 | EJ |
| L-26097 | TR-3 | 2026-06-16 11:45 | Combined process condensate | 2.94 | &lt;0.01 | EJ |
| L-26101 | TR-3 | 2026-06-16 13:30 | Feed | 33.1 | 1.26 | EJ |
| L-26102 | TR-3 | 2026-06-16 13:30 | Effect 1 liquor | 40.8 | 1.57 | EJ |
| L-26103 | TR-3 | 2026-06-16 13:30 | Effect 2 liquor | 53.3 | 2.05 | EJ |
| L-26104 | TR-3 | 2026-06-16 13:30 | Product | 80.8 | 3.16 | EJ |
| L-26105 | TR-3 | 2026-06-16 13:30 | Combined process condensate | 3.04 | &lt;0.01 | EJ |
| L-26109 | TR-4 | 2026-06-18 10:45 | Feed | 42 | 1.53 | WS |
| L-26110 | TR-4 | 2026-06-18 10:45 | Effect 1 liquor | 48.6 | 1.78 | WS |
| L-26111 | TR-4 | 2026-06-18 10:45 | Effect 2 liquor | 59.1 | 2.18 | WS |
| L-26112 | TR-4 | 2026-06-18 10:45 | Product | 78.2 | 2.9 | WS |
| L-26113 | TR-4 | 2026-06-18 10:45 | Combined process condensate | 3.01 | &lt;0.01 | WS |
| L-26117 | TR-4 | 2026-06-18 12:30 | Feed | 41.5 | 1.47 | WS |
| L-26118 | TR-4 | 2026-06-18 12:30 | Effect 1 liquor | 49.2 | 1.77 | WS |
| L-26119 | TR-4 | 2026-06-18 12:30 | Effect 2 liquor | 58.9 | 2.19 | WS |
| L-26120 | TR-4 | 2026-06-18 12:30 | Product | 78 | 2.89 | WS |
| L-26121 | TR-4 | 2026-06-18 12:30 | Combined process condensate | 3.08 | &lt;0.01 | WS |
