# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Week13\_brine\_workbook.xlsx

[Open the file](output/Week13_brine_workbook.xlsx) · Excel workbook, 145 KB

**Sheet: Read me**

| Lower Sodium peppers, week 13: lab numbers for the soak tanks and brine tanks |   |
|---|---|
| Tabs |   |
| Inputs | Decisions, tank targets, limits, certificates, constants. Yellow cells are typed; change them here. |
| BR-12 BT-1, BR-12 BT-2 | Completed tickets. Signature lines are blank for the people who sign. |
| Finished vs spec | Composition of every jar code, sodium, sulfite, process letter check, and why LS-P32 cannot reach 3.00% salts. |
| Jar readings | Expected LM-07 and LM-09 results, g per 100 mL. |
| Soaks | Stock to pull, soak water, carry-through, chloride to the sewer, and a check of the soak model against the fall floor data. |
| Tanks | Brine demand, the window each item allows, exact and rounded charges. |
| Regular sodium, Stock | Baselines and stock composition built from the lab summary. |
| Lab summary | Every lab number in the log, worked up from raw readings. |
| Plan screen | All 162 lot and soak plans, each against three tank splits and the sewer limit. |
| Memo trace | Every calculated number in the memo, its cell, and a check that they still agree. |
| Register to SO2 LM-18 | Yuki's log as received. Green columns on the right are added calculations. |
| How the number flows |   |
| 1 | Buret reading, less blank, x standardized normality = g per 100 mL (method tabs). / density = % w/w (Lab summary). |
| 2 | Stock liquid x soak share ^ soaks = liquid in the soaked pepper (Soaks). |
| 3 | Soaked pepper liquid + cover brine, by weight = equilibrated liquid (Finished vs spec). The charges are set so this lands inside every limit (Tanks). |
| Assumptions |   |
| Serving | 30 g of drained pepper. Salt is in its liquid part only; insolubles by LM-15. |
| Insolubles | The insoluble share of the pepper does not change in the soak tank or jar. Drained weight is unchanged, per the brine room. |
| City water | No analysis on file. Figured as free of sodium and chloride. |
| LS-P32 salts floor | 2.80% (Inputs), the lowest pepperoncini level the panel passed. This is not the spec. It needs a written exception. |
| BR-0903 | Composition from the mid-drum flesh sample. Sulfite was run only on the dipped liquor, so it is scaled up by the same ratio as chloride. |
| Regular jars | Only jars at least 8 days from packing count. Younger jars in the log had not equilibrated. |
| Equilibrium pH | Not calculated. No pH reading is in the log; it has to be measured against 3.9 on the first equilibrated jars. |
| Temperature | Gallons are figured at 20 °C. |

**Sheet: Inputs**

| Inputs and decisions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are typed. Change one and everything downstream follows. |   |   |   |   |   |   |   |
| A. Decisions |   |   |   |   |   |   |   |
| Item | Stock lot | Soaks | Tank |   |   |   | Reason |
| LS-J12 | JS-2214 | 2 | BT-1 |   |   |   | High-calcium lot goes to the item with less pepper in the jar. One soak leaves too much calcium to share a tank; two fix it. |
| LS-J128 | JS-2231 | 1 | BT-2 |   |   |   | The only jalapeño lot that meets the calcium and sodium limits in the gallon on one soak. |
| LS-B16 | BR-0876 | 1 | BT-2 |   |   |   | Older lot first, per run sheet. One soak meets the sodium limit; a second only adds sewer chloride. |
| LS-B16 | BR-0903 | 1 | BT-2 |   |   |   | Finishes the item. Same soak count as BR-0876: the brine room cannot split an item. |
| LS-P32 | PW-1190 | 2 | BT-1 |   |   |   | Two soaks so it can share a salty brine with LS-J12. PW-1204 is on hold and is not needed. |
| B. Tank targets, % by weight of brine as pure solute |   |   |   |   |   |   |   |
| Solute | BT-1 | BT-2 |   |   |   |   | Reason |
| Sodium chloride | 2.34 | 0.21 |   |   |   |   | As high as it can go with the tightest item in each tank at least 36.0% below the regular item (1 point above the 35% claim). |
| Potassium chloride | 1.48 | 1.52 |   |   |   |   | BT-1: lifts LS-J12 over 3.00% salts; holds LS-P32 under 0.75% KCl. BT-2: only enough to lift LS-J128 over 3.00%. |
| Calcium chloride, anhydrous | 0.25 | 0.28 |   |   |   |   | Near the middle of the window on Tanks; keeps every item clear of both calcium limits. |
| Acetic acid | 1.9 | 1.9 |   |   |   |   | Near the middle of the window; every item sits at least 0.09 above the 0.90% scheduled-process floor. |
| C. Run sheet rev C and spec MP-4471 rev. 2 items |   |   |   |   |   |   |   |
| Item | Cases | Jars per case | Pepper fill | Unit | Brine fill | Unit | Source |
| LS-J12 | 2400 | 12 | 185 | g | 160 | g | Run sheet |
| LS-J128 | 1000 | 4 | 80 | oz | 50 | oz | Run sheet: 5 lb 0 oz pepper, 3 lb 2 oz brine |
| LS-B16 | 2000 | 12 | 255 | g | 205 | g | Run sheet |
| LS-P32 | 900 | 6 | 480 | g | 440 | g | Run sheet |
| D. Limits |   |   |   |   |   |   |   |
| Sodium chloride plus potassium chloride, minimum | 3 | % w/w | Spec MP-4471 rev. 2, section 2 |   |   |   |   |
| Salts floor used for LS-P32 in this plan | 2.8 | % w/w | Assumption: lowest pepperoncini level the 1/22/26 panel passed (15 right, 18 is significant). Needs Marlowe &amp; Pine written exception. |   |   |   |   |
| Potassium chloride, maximum | 0.75 | % w/w | Spec section 2 |   |   |   |   |
| Titratable acidity, minimum | 0.9 | % w/w | Spec section 2 and Reed letter 26-014 |   |   |   |   |
| Titratable acidity, maximum | 1.15 | % w/w | Spec section 2 |   |   |   |   |
| Calcium chloride, minimum | 0.15 | % w/w | Spec section 2 |   |   |   |   |
| Calcium chloride, maximum | 0.3 | % w/w | Spec section 2 |   |   |   |   |
| Sodium reduction, minimum | 0.35 | fraction | Spec section 2 and printed front panel |   |   |   |   |
| Serving | 30 | g | Spec section 2; taken as drained pepper |   |   |   |   |
| Reed letter: potassium chloride, maximum | 1 | % w/w | Letter 26-014 |   |   |   |   |
| Reed letter: drained pepper share of net fill, maximum | 0.62 | fraction | Letter 26-014 |   |   |   |   |
| Sulfite declaration threshold | 10 | ppm SO2 | 21 CFR 101.100(a)(4) |   |   |   |   |
| E. Sewer, week of March 23 |   |   |   |   |   |   |   |
| Permit, chloride as Cl, per Monday to Sunday week | 2450 | lb Cl | A. Guzman, 3/16/26 |   |   |   |   |
| Olive de-brining already booked, as NaCl | 1140 | lb NaCl | A. Guzman, 3/16/26. Stated as salt, so it is converted to Cl |   |   |   |   |
| F. Brine room and yield |   |   |   |   |   |   |   |
| Soak water per lb drained stock | 1 | lb/lb | Barnes notes: equal weights, pump-down fixed |   |   |   |   |
| Culls and trim after soaking | 0.03 | fraction of stock | Run sheet note, row 10 |   |   |   |   |
| Overflow and spill, over jar demand | 0.04 | fraction | Barnes notes |   |   |   |   |
| Heel and lines, each tank | 250 | lb | Barnes notes |   |   |   |   |
| Tank working volume | 3000 | gal | Barnes notes |   |   |   |   |
| Minimum days from packing for a regular jar to count as equilibrated | 8 | days | Log: acidity is flat at 1.02% from day 8 on, and 1.11 to 1.28% at day 5 and under. See Regular sodium |   |   |   |   |
| G. Ingredient certificates |   |   |   |   |   |   |   |
| Salt, lot SF-60212, as NaCl | 0.997 | fraction | COA |   |   |   |   |
| Potassium chloride, lot KC-25-1187, as KCl | 0.994 | fraction | COA |   |   |   |   |
| Calcium chloride flake, lot CX-40931, as CaCl2 | 0.78 | fraction | COA. Balance is water of hydration |   |   |   |   |
| Vinegar, ticket V-8816, acidity | 200.8 | grain | COA. 10 grain = 1 g acetic acid per 100 mL |   |   |   |   |
| Vinegar specific gravity 20/20 °C | 1.0252 |   | COA |   |   |   |   |
| H. Constants |   |   |   |   |   |   |   |
| NaCl | 58.44 | g/mol | LM-07 |   |   |   |   |
| Acetic acid | 60.05 | g/mol | LM-09 |   |   |   |   |
| CaCl2 | 110.98 | g/mol | LM-12 |   |   |   |   |
| Potassium hydrogen phthalate | 204.22 | g/mol | Titrants tab |   |   |   |   |
| CaCO3 | 100.09 | g/mol | Standard value |   |   |   |   |
| KCl | 74.55 | g/mol | Standard value |   |   |   |   |
| Chloride, Cl | 35.45 | g/mol | Standard value |   |   |   |   |
| Sodium, Na | 22.99 | g/mol | Standard value |   |   |   |   |
| Grams per pound | 453.592 | g |   |   |   |   |   |

… (23 more rows in the original file)

**Sheet: BR-12 BT-1**

| KINGS CANYON PEPPER &amp; OLIVE PACKERS |   |   |   |
|---|---|---|---|
| BRINE BATCH TICKET   Form BR-12   Rev 6 |   |   |   |
| Tank | BT-1 |   |   |
| Run week | Week 13, Mar 23 to 27, 2026 |   |   |
| Items served | LS-J12, LS-P32 |   |   |
| Batch size, lb | 16263 |   |   |
| CHARGE | AMOUNT | UNIT | % OF BATCH, AS PURE SOLUTE |
| City water, by meter | 1682 | gal | none |
| Vinegar, 200 grain, by meter | 184 | gal | 1.8964 |
| Salt | 382 | lb | 2.3424 |
| Potassium chloride | 242 | lb | 1.4795 |
| Calcium chloride flake | 52 | lb | 0.2495 |
| Batch check, weight of all charges | 16259.1 | lb |   |
| Expected density at 20 °C | 1.0348 | g/mL |   |
| Prepared by |   |   |   |
| Checked by |   |   |   |
| Brine room sign-off |   |   |   |
| Charge order: water to two thirds, calcium, salts, vinegar, top up with water. Weigh salts to the pound. Meters read to the gallon. |   |   |   |
| Lots: salt SF-60212; potassium chloride KC-25-1187; calcium chloride CX-40931; vinegar ticket V-8816. |   |   |   |
| Density is on the lab pycnometer basis. The handbook figure is 1.029; the lab pycnometer reads 0.0056 above handbook on every brine in the Q1 log. Batch volume is 1,893 gal. |   |   |   |
| One batch for the week. Do not water back or add salt on a density reading alone; call the lab. |   |   |   |

**Sheet: BR-12 BT-2**

| KINGS CANYON PEPPER &amp; OLIVE PACKERS |   |   |   |
|---|---|---|---|
| BRINE BATCH TICKET   Form BR-12   Rev 6 |   |   |   |
| Tank | BT-2 |   |   |
| Run week | Week 13, Mar 23 to 27, 2026 |   |   |
| Items served | LS-J128, LS-B16 |   |   |
| Batch size, lb | 24530.6 |   |   |
| CHARGE | AMOUNT | UNIT | % OF BATCH, AS PURE SOLUTE |
| City water, by meter | 2598 | gal | none |
| Vinegar, 200 grain, by meter | 278 | gal | 1.899 |
| Salt | 52 | lb | 0.2113 |
| Potassium chloride | 375 | lb | 1.5195 |
| Calcium chloride flake | 88 | lb | 0.2798 |
| Batch check, weight of all charges | 24531.5 | lb |   |
| Expected density at 20 °C | 1.0202 | g/mL |   |
| Prepared by |   |   |   |
| Checked by |   |   |   |
| Brine room sign-off |   |   |   |
| Charge order: water to two thirds, calcium, salts, vinegar, top up with water. Weigh salts to the pound. Meters read to the gallon. |   |   |   |
| Lots: salt SF-60212; potassium chloride KC-25-1187; calcium chloride CX-40931; vinegar ticket V-8816. |   |   |   |
| Density is on the lab pycnometer basis. The handbook figure is 1.015; the lab pycnometer reads 0.0056 above handbook on every brine in the Q1 log. Batch volume is 2,897 gal. |   |   |   |
| One batch for the week. Do not water back or add salt on a density reading alone; call the lab. |   |   |   |

**Sheet: Finished vs spec**

| Calculated finished composition against MP-4471 rev. 2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Percent by weight in the equilibrated liquid, from the rounded ticket charges. Each banana lot is its own jar code and is shown on its own. |   |   |   |   |   |   |   |
|   | Unit | LS-J12 | LS-J128 | LS-B16 | LS-B16 | LS-P32 | Basis |
| Stock lot |   | JS-2214 | JS-2231 | BR-0876 | BR-0903 | PW-1190 |   |
| Brine tank |   | BT-1 | BT-2 | BT-2 | BT-2 | BT-1 |   |
| NaCl | % w/w | 2.3057 | 2.4119 | 2.3735 | 2.5286 | 2.0759 | Pepper liquid x its share + brine x its share |
| KCl | % w/w | 0.7128 | 0.6091 | 0.6996 | 0.7005 | 0.7393 | Brine only; the stock has none |
| NaCl + KCl | % w/w | 3.0185 | 3.021 | 3.0731 | 3.229 | 2.8152 | Minimum 3.00 |
| Titratable acidity, as acetic | % w/w | 1.028 | 0.9932 | 1.0708 | 1.0638 | 1.045 | 0.90 to 1.15. Stock acid counts (Reed letter) |
| CaCl2, anhydrous | % w/w | 0.2585 | 0.1985 | 0.2469 | 0.2334 | 0.1875 | 0.15 to 0.30 |
| Sulfur dioxide, calculated | ppm w/w | 0 | 0 | 62.2392 | 59.6535 | 0.5376 | Report. No loss taken for binding or heat. LS-P32 is an upper bound from &lt;5 mg/L |
| Sulfur dioxide if one more soak were given | ppm w/w | 0 | 0 | 30.1937 | 28.9041 | 0.2573 | Shows another soak does not bring LS-B16 under 10 ppm |
| Sodium |   |   |   |   |   |   |   |
| Sodium, this item | mg/30 g | 253.107 | 265.886 | 263.929 | 280.509 | 224.831 | 30 g drained pepper x liquid share x NaCl x 22.99/58.44 |
| Sodium, regular item by analysis | mg/30 g | 444.813 | 455.863 | 438.738 | 438.738 | 351.501 | Regular sodium |
| Reduction | % | 0.431 | 0.4167 | 0.3984 | 0.3606 | 0.3604 | Minimum 35% |
| Reduction against the lowest regular jar counted | % | 0.425 | 0.4115 | 0.3928 | 0.3547 | 0.3542 | Margin check: the claim still holds if the regular item runs at its lowest |
| Verdict by property |   |   |   |   |   |   |   |
| NaCl + KCl, 3.00% minimum |   | Meets | Meets | Meets | Meets | BELOW MIN |   |
| KCl, 0.75% maximum |   | Meets | Meets | Meets | Meets | Meets |   |
| Acidity, 0.90 to 1.15% |   | Meets | Meets | Meets | Meets | Meets |   |
| CaCl2, 0.15 to 0.30% |   | Meets | Meets | Meets | Meets | Meets |   |
| Sodium, 35% less |   | Meets | Meets | Meets | Meets | Meets |   |
| Sulfite declaration needed on label? |   | No | No | YES | YES | No | 10 ppm or more has to be declared. The printed LS-B16 statement has no sulfite |
| Salts above (below) the 3.00% minimum | points | 0.0185 | 0.021 | 0.0731 | 0.229 | -0.1848 |   |
| Reed letter 26-014 |   |   |   |   |   |   |   |
| Drained pepper share of net fill | fraction | 0.5362 | 0.6154 | 0.5543 | 0.5543 | 0.5217 | Maximum 62% |
| Most pepper that stays inside 62% at this brine fill | run unit | 261.053 | 81.5789 | 334.474 | 334.474 | 717.895 | LS-J128 in ounces, the rest in grams |
| Pepper fill room before 62% | run unit | 76.0526 | 1.5789 | 79.4737 | 79.4737 | 237.895 | LS-J128 is the tight one |
| Acidity, KCl and fill inside the letter? |   | Meets | Meets | Meets | Meets | Meets | Equilibrium pH (3.9 max) and cook temperature are measured, not calculated |
| LS-P32: the spec cannot be met as written, by any plan |   |   |   |   |   |   |   |
| Highest NaCl that still gives 35% less sodium | % w/w |   |   |   |   | 2.1096 | Independent of lot, soaks and tank: it is set by the regular pepperoncini |
| Highest KCl allowed | % w/w |   |   |   |   | 0.75 |   |
| Highest salts possible | % w/w |   |   |   |   | 2.8596 |   |
| Short of the 3.00% minimum by | % w/w |   |   |   |   | 0.1404 |   |
| KCl it would take to reach 3.00% | % w/w |   |   |   |   | 0.8904 | The panel rejected 0.90% KCl: 26 of 36 right, "metallic", "bitter" |

**Sheet: Jar readings**

| For Yuki: what LM-07 and LM-09 should read on the first equilibrated jars |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| LM-07 titrates all the chloride (NaCl, KCl and CaCl2) and reports it as NaCl, per 100 mL. It will read above the NaCl and above the salts in the spec table. That is expected. |   |   |   |   |   |   |   |
|   | Unit | LS-J12 | LS-J128 | LS-B16 | LS-B16 | LS-P32 | Basis |
| Stock lot |   | JS-2214 | JS-2231 | BR-0876 | BR-0903 | PW-1190 |   |
| Total chloride as NaCl | % w/w | 3.1367 | 3.0985 | 3.1819 | 3.3234 | 2.8529 | NaCl + KCl x 58.44/74.55 + CaCl2 x 2 x 58.44/110.98 |
| Jar liquid density at 20 °C, as this lab reads it | g/mL | 1.0284 | 1.028 | 1.0288 | 1.0298 | 1.0264 | Handbook plus the log offset (Lab summary P54) |
| LM-07 expected, as NaCl | g/100 mL | 3.226 | 3.1852 | 3.2736 | 3.4225 | 2.9283 | % w/w x density |
| LM-09 expected, as acetic acid | g/100 mL | 1.0573 | 1.021 | 1.1017 | 1.0954 | 1.0726 |   |
| LM-12 expected, as CaCl2 (not asked for; a cross-check) | g/100 mL | 0.2659 | 0.2041 | 0.254 | 0.2403 | 0.1924 |   |
| The spec limits, put into bench units |   |   |   |   |   |   |   |
| LM-07 at the salts floor | g/100 mL | 3.2069 | 3.1636 | 3.1984 | 3.1866 | 2.9126 | NaCl lowered until salts hit 3.00% (LS-P32: 2.80%), KCl and CaCl2 as calculated |
| LM-07 at the 35% sodium limit | g/100 mL | 3.5634 | 3.4689 | 3.4702 | 3.4658 | 2.9628 | NaCl raised to the sodium limit, KCl and CaCl2 as calculated |
| LM-09 at 0.90% w/w, process minimum | g/100 mL | 0.9256 | 0.9252 | 0.9259 | 0.9268 | 0.9238 | A reading under this is a process deviation: hold the code |
| LM-09 at 1.15% w/w, spec maximum | g/100 mL | 1.1827 | 1.1822 | 1.1831 | 1.1843 | 1.1804 |   |
| When to pull |   |   |   |   |   |   |   |
| Sliced items and rings: day 8 or later. Every regular jar at 8 days or more reads 1.02% acid; jars at 1 and 2 days do not. |   |   |   |   |   |   |   |
| Whole pepperoncini: the log has a 5-day jar that had not equilibrated (26-0135) and nothing between that and day 20 (26-0165). Packed 3/27, day 20 is April 16, after the April 13 first ship date. |   |   |   |   |   |   |   |
| For LS-P32, pull at two dates several days apart before shipping. Release only if the two sets agree and match the reading above. |   |   |   |   |   |   |   |
| Days since packing, latest pepperoncini jar not equilibrated | days | 5 |   |   |   |   |   |
| Days since packing, earliest pepperoncini jar equilibrated | days | 20 |   |   |   |   |   |
| LS-P32 days from fill (3/27) to first ship (4/13) | days | 17 |   |   |   |   |   |

**Sheet: Soaks**

| Soak tank: stock, water, carry-through and sewer chloride |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One soak: free liquid in the pepper mixes with an equal weight of water (by pepper). Every solute falls to the same share. The second soak repeats it with fresh water. |   |   |   |   |   |   |   |   |
|   | Unit | LS-J12 | LS-J128 | LS-B16 | LS-B16 | LS-P32 | Total | Basis |
| Stock lot |   | JS-2214 | JS-2231 | BR-0876 | BR-0903 | PW-1190 |   |   |
| Soaks | no. | 2 | 1 | 1 | 1 | 2 |   | Inputs |
| Stock into the soak tank, drained weight | lb | 12109.5 | 20618.6 | 9200 | 4709.59 | 5891.12 | 52528.8 | Jars x pepper fill / (1 - 3% culls). Culls come out after soaking. BR-0876 to the end, then BR-0903 |
| Drained weight on hand | lb | 22400 | 21600 | 9200 | 9900 | 7900 |   | Inputs, count of 3/16/26 |
| Left over | lb | 10290.5 | 981.443 | 0 | 5190.41 | 2008.88 |   |   |
| Drums to stage | drums | 31 | 52 | 23 | 12 | 15 |   | Lot average lb per drum, rounded up to whole drums |
| Fresh city water, each soak | lb | 12109.5 | 20618.6 | 9200 | 4709.59 | 5891.12 |   | Equal weights |
| Fresh city water, each soak | gal | 1453.66 | 2475.1 | 1104.39 | 565.351 | 707.185 |   |   |
| Jars packed from this lot | jars | 28800 | 4000 | 15873.9 | 8126.06 | 5400 |   | Jar code changes at the banana lot change |
| Cases packed from this lot | cases | 2400 | 1000 | 1322.83 | 677.172 | 900 | 6300 |   |
| Carry-through |   |   |   |   |   |   |   |   |
| Insolubles in pepper | fraction | 0.0699 | 0.0659 | 0.0578 | 0.06 | 0.0823 |   | Stock |
| Share left after one soak | fraction | 0.4819 | 0.483 | 0.4851 | 0.4845 | 0.4785 |   | Free liquid / (free liquid + water) |
| NaCl, in stock liquid | % w/w | 9.7814 | 8.0427 | 8.6954 | 9.3088 | 7.9029 |   | Stock |
| Titratable acidity, in stock liquid | % w/w | 0.9498 | 0.8017 | 0.7506 | 0.7211 | 0.8496 |   |   |
| CaCl2, in stock liquid | % w/w | 1.1493 | 0.2985 | 0.451 | 0.3996 | 0.5481 |   |   |
| Chloride as NaCl, in stock liquid | % w/w | 10.9918 | 8.3571 | 9.1704 | 9.7296 | 8.4802 |   |   |
| Sulfur dioxide, in stock liquid | ppm | 0 | 0 | 237.762 | 228.411 | 4.6926 |   |   |
| NaCl, in pepper liquid after soaking | % w/w | 2.2716 | 3.8843 | 4.2183 | 4.5104 | 1.8098 |   | Stock value x share ^ soaks |
| Titratable acidity, in pepper liquid after soaking | % w/w | 0.2206 | 0.3872 | 0.3641 | 0.3494 | 0.1946 |   |   |
| CaCl2, in pepper liquid after soaking | % w/w | 0.2669 | 0.1442 | 0.2188 | 0.1936 | 0.1255 |   |   |
| Chloride as NaCl, in pepper liquid after soaking | % w/w | 2.5527 | 4.0362 | 4.4488 | 4.7143 | 1.9419 |   |   |
| Sulfur dioxide, in pepper liquid after soaking | ppm | 0 | 0 | 115.344 | 110.672 | 1.0746 |   |   |
| Chloride to the sewer |   |   |   |   |   |   |   |   |
| First soak dumped, as Cl | lb | 389.103 | 504.814 | 248.275 | 134.681 | 145.019 | 1421.89 | Water weight x its chloride. The pepper keeps the same weight of liquid, so the water leaves at full weight |
| Second soak dumped, as Cl | lb | 187.511 | 0 | 0 | 0 | 69.3972 | 256.908 |   |
| All soaks, as Cl | lb | 576.614 | 504.814 | 248.275 | 134.681 | 214.416 | 1678.8 | LM-07 reports total chloride, so CaCl2 chloride is included |
| Permit, week of March 23 | lb Cl | 2450 |   |   |   |   |   |   |
| Olive side, converted from NaCl to Cl | lb Cl | 691.53 |   |   |   |   |   |   |
| Left for pepper soaks | lb Cl | 1758.47 |   |   |   |   |   |   |
| Pepper soaks, this plan | lb Cl | 1678.8 |   |   |   |   |   |   |
| Under the limit by | lb Cl | 79.6689 |   |   |   |   |   |   |
| Check |   | Within permit |   |   |   |   |   |   |
| If every staged drum is soaked whole, as Cl | lb | 590.445 | 509.257 | 248.275 | 135.894 | 215.649 | 1699.52 | Worst case if the brine room does not stop at the planned weight |
| Under the limit by, whole drums | lb Cl | 58.9492 |   |   |   |   |   |   |
| Does the soak model match the floor? Barnes overnight checks, fall 2025 |   |   |   |   |   |   |   |   |
| Lot and soak | Soak no. | Liquor before, % as NaCl | Soak water measured, % | Insolubles used | Soak water predicted, % | Difference, % |   |   |
| JS-2187 | 1 | 10.4 | 5 | 0.0679 | 5.0173 | 0.0173 |   | Insolubles not run on the fall lots; mean of this run's lots of the same pepper used |
| JS-2187 | 2 | 10.4 | 2.4 | 0.0679 | 2.4205 | 0.0205 |   |   |
| BR-0861 | 1 | 9.2 | 4.5 | 0.0589 | 4.4604 | -0.0396 |   |   |
| PW-1171 | 1 | 8.8 | 4.2 | 0.0823 | 4.2111 | 0.0111 |   |   |
| JS-2205 | 1 | 9.8 | 4.7 | 0.0679 | 4.7278 | 0.0278 |   |   |
| JS-2205 | 2 | 9.8 | 2.3 | 0.0679 | 2.2809 | -0.0191 |   |   |
| Soak start, last possible night: LS-J12 fills Monday 3/23, so its first soak goes in Saturday night 3/21 and its second Sunday night. LS-P32 fills Friday 3/27: Wednesday and Thursday nights. |   |   |   |   |   |   |   |   |

**Sheet: Tanks**

| Brine tanks: demand, the window each item allows, and the charges |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
|   | Unit | LS-J12 | LS-J128 | LS-B16 | LS-B16 | LS-P32 | Total | Basis |
| Stock lot |   | JS-2214 | JS-2231 | BR-0876 | BR-0903 | PW-1190 |   |   |
| Tank |   | BT-1 | BT-2 | BT-2 | BT-2 | BT-1 |   | Inputs |
| Cover brine into jars | lb | 10158.9 | 12500 | 7174.2 | 3672.56 | 5238.19 | 38743.8 | Jars x brine fill |
| Free liquid in pepper, per jar | run unit | 172.077 | 74.7268 | 240.264 | 239.696 | 440.489 |   | Pepper fill x (1 - insolubles) |
| Brine share of the equilibrated liquid | fraction | 0.4818 | 0.4009 | 0.4604 | 0.461 | 0.4997 |   |   |
| NaCl the pepper brings to the jar | % w/w | 1.1771 | 2.3272 | 2.2762 | 2.4312 | 0.9054 |   |   |
| CaCl2 the pepper brings to the jar | % w/w | 0.1383 | 0.0864 | 0.1181 | 0.1044 | 0.0628 |   |   |
| Acidity the pepper brings to the jar | % w/w | 0.1143 | 0.232 | 0.1965 | 0.1883 | 0.0973 |   |   |
| Highest NaCl in the jar at 35% less sodium | % w/w | 2.6338 | 2.6879 | 2.5646 | 2.5707 | 2.1096 |   | Regular sodium x 65%, back through this lot's insolubles |
| What each item needs from its tank, % w/w of brine |   |   |   |   |   |   |   |   |
| NaCl, highest | % w/w | 3.0235 | 0.8998 | 0.6264 | 0.3027 | 2.4097 |   | From the sodium limit |
| NaCl + KCl, lowest | % w/w | 3.7834 | 1.6784 | 1.5721 | 1.234 | 3.7913 |   | From 3.00% salts; LS-P32 from the 2.80% panel point |
| KCl, highest | % w/w | 1.5566 | 1.8709 | 1.629 | 1.6269 | 1.5008 |   | From 0.75% KCl |
| CaCl2, lowest | % w/w | 0.0243 | 0.1587 | 0.0694 | 0.099 | 0.1745 |   |   |
| CaCl2, highest | % w/w | 0.3356 | 0.5329 | 0.3952 | 0.4244 | 0.4747 |   |   |
| Acetic acid, lowest | % w/w | 1.6307 | 1.6664 | 1.528 | 1.5438 | 1.6062 |   |   |
| Acetic acid, highest | % w/w | 2.1496 | 2.2901 | 2.071 | 2.0861 | 2.1065 |   |   |
| Window for each tank, and the target chosen |   |   |   |   |   |   |   |   |
| Solute |   | BT-1 lowest | BT-1 target | BT-1 highest | BT-2 lowest | BT-2 target | BT-2 highest | Inside? |
| NaCl | % w/w | 0 | 2.34 | 2.4097 | 0 | 0.21 | 0.3027 | Yes, both tanks |
| KCl | % w/w | 1.4513 | 1.48 | 1.5008 | 1.4684 | 1.52 | 1.6269 | Yes, both tanks |
| CaCl2 | % w/w | 0.1745 | 0.25 | 0.3356 | 0.1587 | 0.28 | 0.3952 | Yes, both tanks |
| Acetic acid | % w/w | 1.6307 | 1.9 | 2.1065 | 1.6664 | 1.9 | 2.071 | Yes, both tanks |
| KCl lowest is the salts need less the NaCl target. It is the least KCl that does the job at that NaCl. |   |   |   |   |   |   |   |   |
| Batch size |   |   |   |   |   |   |   |   |
|   | Unit | BT-1 | BT-2 |   |   |   |   | Basis |
| Cover brine into jars | lb | 15397.1 | 23346.8 |   |   |   |   |   |
| Batch to make | lb | 16263 | 24530.6 |   |   |   |   | 4% over jar demand, plus 250 lb for heel and lines |
| Charges, exact |   |   |   |   |   |   |   |   |
|   | Unit | BT-1 | BT-2 |   |   |   |   | Basis |
| Salt | lb | 381.699 | 51.6693 |   |   |   |   | Pure NaCl / 99.7% |
| Potassium chloride | lb | 242.145 | 375.116 |   |   |   |   | Pure KCl / 99.4% |
| Calcium chloride flake | lb | 52.1249 | 88.0586 |   |   |   |   | Anhydrous CaCl2 / 78.0% |
| Vinegar density | g/mL | 1.0234 | 1.0234 |   |   |   |   | Specific gravity 20/20 x water density |
| Vinegar strength | % w/w acetic | 19.6217 | 19.6217 |   |   |   |   | Grain / 10 = g per 100 mL; / density = % w/w |
| Vinegar | lb | 1574.77 | 2375.33 |   |   |   |   |   |
| Vinegar | gal | 184.392 | 278.132 |   |   |   |   |   |
| City water | lb | 14012.2 | 21640.4 |   |   |   |   | Balance of the batch |
| City water | gal | 1682.06 | 2597.77 |   |   |   |   |   |
| Charges as they go on the ticket: pounds and gallons to the whole number, and what that makes |   |   |   |   |   |   |   |   |
|   | Unit | BT-1 | BT-2 |   |   |   |   | Basis |
| City water | gal | 1682 | 2598 |   |   |   |   |   |
| Vinegar | gal | 184 | 278 |   |   |   |   |   |
| Salt | lb | 382 | 52 |   |   |   |   |   |
| Potassium chloride | lb | 242 | 375 |   |   |   |   |   |
| Calcium chloride flake | lb | 52 | 88 |   |   |   |   |   |
| City water | lb | 14011.7 | 21642.3 |   |   |   |   |   |
| Vinegar | lb | 1571.42 | 2374.21 |   |   |   |   |   |
| Weight of all charges | lb | 16259.1 | 24531.5 |   |   |   |   | Load cell check |
| NaCl, as charged | % w/w | 2.3424 | 0.2113 |   |   |   |   | Finished vs spec is figured from these as-charged values |
| KCl, as charged | % w/w | 1.4795 | 1.5195 |   |   |   |   |   |
| CaCl2, as charged | % w/w | 0.2495 | 0.2798 |   |   |   |   |   |
| Acetic acid, as charged | % w/w | 1.8964 | 1.899 |   |   |   |   |   |
| Density at 20 °C, handbook | g/mL | 1.0292 | 1.0146 |   |   |   |   | Used for volume |
| Density at 20 °C, as this lab's pycnometer will read it | g/mL | 1.0348 | 1.0202 |   |   |   |   | Handbook plus the constant offset seen on every brine in the log (Lab summary P54) |
| Batch volume | gal | 1892.97 | 2897.24 |   |   |   |   |   |
| Fits the 3,000 gal working volume? |   | Yes | Yes |   |   |   |   |   |

**Sheet: Regular sodium**

| Regular items: sodium per 30 g serving, by analysis |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A jar counts only once it has equilibrated. Jars opened at 1 to 5 days still read high in acid and low in salt, so they are left out of the baseline. |   |   |   |   |   |   |   |   |
| Regular item | Lab no. | Pack code | Days since packing | Acidity, % w/w | NaCl, % w/w | Counts? | NaCl counted | Note |
| Regular sliced jalapeño 12 oz | 26-0119 | K6014 JS | 1 | 1.2002 | 3.5946 | No |   |   |
| Regular sliced jalapeño 12 oz | 26-0125 | K6014 JS | 13 | 1.0202 | 4.0892 | Yes | 4.0892 | Log remark "endpoint a shade past". Kept: duplicates agree; within range of the other codes |
| Regular sliced jalapeño 12 oz | 26-0141 | K6029 JS | 20 | 1.0185 | 4.0046 | Yes | 4.0046 |   |
| Regular sliced jalapeño 12 oz | 26-0144 | K6041 JS | 8 | 1.0211 | 4.0787 | Yes | 4.0787 |   |
| Regular sliced jalapeño 12 oz | 26-0153 | K6055 JS | 9 | 1.0206 | 4.0138 | Yes | 4.0138 |   |
| Regular sliced jalapeño 12 oz | 26-0168 | K6069 JS | 1 | 1.2009 | 3.592 | No |   |   |
| Regular sliced jalapeño gallon | 26-0123 | K6020 JG | 2 | 1.1118 | 3.8668 | No |   |   |
| Regular sliced jalapeño gallon | 26-0131 | K6020 JG | 16 | 1.0194 | 4.1116 | Yes | 4.1116 |   |
| Regular sliced jalapeño gallon | 26-0139 | K6035 JG | 13 | 1.0203 | 4.1947 | Yes | 4.1947 |   |
| Regular sliced jalapeño gallon | 26-0145 | K6048 JG | 1 | 1.2215 | 3.5454 | No |   |   |
| Regular sliced jalapeño gallon | 26-0160 | K6056 JG | 12 | 1.0207 | 4.1219 | Yes | 4.1219 |   |
| Regular sliced jalapeño gallon | 26-0169 | K6048 JG | 22 | 1.02 | 4.167 | Yes | 4.167 |   |
| Regular banana rings 16 oz | 26-0126 | K6016 BR | 12 | 1.0205 | 3.9897 | Yes | 3.9897 |   |
| Regular banana rings 16 oz | 26-0127 | K6027 BR | 1 | 1.1934 | 3.4869 | No |   |   |
| Regular banana rings 16 oz | 26-0140 | K6027 BR | 21 | 1.0199 | 3.9134 | Yes | 3.9134 |   |
| Regular banana rings 16 oz | 26-0147 | K6043 BR | 14 | 1.0204 | 3.9183 | Yes | 3.9183 |   |
| Regular banana rings 16 oz | 26-0158 | K6057 BR | 8 | 1.0217 | 3.9788 | Yes | 3.9788 |   |
| Regular banana rings 16 oz | 26-0179 | K6070 BR | 1 | 1.1921 | 3.481 | No |   |   |
| Regular whole pepperoncini 32 oz | 26-0121 | K6013 PW | 2 | 1.2814 | 2.4631 | No |   |   |
| Regular whole pepperoncini 32 oz | 26-0134 | K6013 PW | 28 | 1.0195 | 3.2817 | Yes | 3.2817 |   |
| Regular whole pepperoncini 32 oz | 26-0135 | K6037 PW | 5 | 1.1438 | 2.874 | No |   |   |
| Regular whole pepperoncini 32 oz | 26-0146 | K6030 PW | 21 | 1.0222 | 3.2166 | Yes | 3.2166 |   |
| Regular whole pepperoncini 32 oz | 26-0165 | K6049 PW | 20 | 1.022 | 3.2659 | Yes | 3.2659 |   |
| Regular whole pepperoncini 32 oz | 26-0170 | K6037 PW | 33 | 1.0211 | 3.226 | Yes | 3.226 |   |
| Baseline |   |   |   |   |   |   |   |   |
| Regular item | Jars counted | Mean NaCl in liquid, % w/w | Lowest jar, % w/w | Insolubles in drained pepper | Sodium, mg per serving | Lowest jar, mg per serving | Highest allowed at 35% less, mg | Serving basis |
| Regular sliced jalapeño 12 oz | 4 | 4.0466 | 4.0046 | 0.0686 | 444.813 | 440.201 | 289.129 | Insolubles by LM-15, lab no. 26-0174. Salt is in the liquid part of the pepper only |
| Regular sliced jalapeño gallon | 4 | 4.1488 | 4.1116 | 0.069 | 455.863 | 451.772 | 296.311 | Insolubles by LM-15, lab no. 26-0177. Salt is in the liquid part of the pepper only |
| Regular banana rings 16 oz | 4 | 3.95 | 3.9134 | 0.0589 | 438.738 | 434.664 | 285.179 | Insolubles by LM-15, lab no. 26-0178. Salt is in the liquid part of the pepper only |
| Regular whole pepperoncini 32 oz | 4 | 3.2475 | 3.2166 | 0.0829 | 351.501 | 348.151 | 228.476 | Insolubles by LM-15, lab no. 26-0189. Salt is in the liquid part of the pepper only |

**Sheet: Stock**

| Stock lots: composition of the liquid held in the pepper |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Salt, acid and calcium sit in the liquid part of the pepper. The insoluble part carries none. |   |   |   |   |   |   |
|   | JS-2214 | JS-2231 | BR-0876 | BR-0903 | PW-1190 | Basis |
| Lab no. used for composition | 26-0163 | 26-0164 | 26-0166 | 26-0190 | 26-0173 | BR-0903 uses the mid-drum flesh sample, not the drum liquor (see below) |
| Lab no. for insolubles | 26-0183 | 26-0184 | 26-0186 | 26-0193 | 26-0187 | LM-15 |
| Insolubles, fraction of drained pepper | 0.0699 | 0.0659 | 0.0578 | 0.06 | 0.0823 | Mean of three dishes |
| Chloride as NaCl, % w/w of liquid | 10.9918 | 8.3571 | 9.1704 | 9.7296 | 8.4802 | Liquor: from Lab summary. Flesh: per 100 g flesh / (1 - insolubles) |
| CaCl2, % w/w of liquid | 1.1493 | 0.2985 | 0.451 | 0.3996 | 0.5481 | Same |
| Titratable acidity, % w/w of liquid | 0.9498 | 0.8017 | 0.7506 | 0.7211 | 0.8496 | Same |
| NaCl, % w/w of liquid | 9.7814 | 8.0427 | 8.6954 | 9.3088 | 7.9029 | Chloride as NaCl less 2 x 58.44/110.98 x CaCl2 |
| Sulfur dioxide, ppm w/w of liquid | 0 | 0 | 237.762 | 228.411 | 4.6926 | mg/L / density. BR-0903 scaled up by the chloride ratio below. PW-1190 is an upper bound. Jalapeño lots: none declared by the vendor, not tested |
| Vendor chloride as NaCl, % w/w | 10.9 | 8.4 | 9.2 | 9.7 | 8.5 | Salt stock receiving records |
| Lab less vendor, % w/w | 0.0918 | -0.0429 | -0.0296 | 0.0296 | -0.0198 | Agreement check |
| BR-0903: why the drum liquor reading is not used |   |   |   |   |   |   |
|   | Drum liquor 26-0167 | Mid-drum flesh 26-0190, liquid basis | Ratio flesh / liquor |   |   | What it shows |
| Titratable acidity, % w/w | 0.5516 | 0.7211 | 1.3073 |   |   | Register: drums stood on the rack since receipt and were dipped at the bung, not rolled. |
| CaCl2, % w/w | 0.3068 | 0.3996 | 1.3027 |   |   | All three solutes are low by the same ratio: the top of the drum is watery. |
| Chloride as NaCl, % w/w | 7.4506 | 9.7296 | 1.3059 |   |   | Flesh result agrees with the vendor figure (9.7%). Ratio also scales SO2, which was run on the same dipped liquor. |

**Sheet: Lab summary**

| Lab summary: every sample in the log, worked up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LM-07 is total chloride. Sodium chloride = total chloride as NaCl, less the chloride that came in as CaCl2 (2 x 58.44 / 110.98 per g). % w/w = g per 100 mL / density; flesh samples are already per 100 g. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab no. | Date in | Sample | Lot or pack code | Material | Days since packing | Chloride as NaCl, g/100 | Titratable acidity, g/100 | CaCl2, g/100 | Density, g/mL | Divisor | Chloride as NaCl, % w/w | CaCl2, % w/w | Acidity, % w/w | NaCl, % w/w | Density less handbook, g/mL |
| 26-0119 | 2026-01-15 | Regular sliced jalapeño 12 oz | K6014 JS | Jar brine | 1 | 4.2429 | 1.2422 | 0.4961 | 1.035 | 1.035 | 4.0994 | 0.4793 | 1.2002 | 3.5946 | 0.0055 |
| 26-0121 | 2026-01-15 | Regular whole pepperoncini 32 oz | K6013 PW | Jar brine | 2 | 3.125 | 1.3168 | 0.5639 | 1.0276 | 1.0276 | 3.0411 | 0.5488 | 1.2814 | 2.4631 | 0.0054 |
| 26-0122 | 2026-01-15 | Olive storage tank 14 brine |   | Brine |   | 6.3945 | 0.6508 |   | 1.0482 | 1.0482 | 6.1005 |   | 0.6209 |   |   |
| 26-0123 | 2026-01-22 | Regular sliced jalapeño gallon | K6020 JG | Jar brine | 2 | 4.4785 | 1.1527 | 0.4458 | 1.0368 | 1.0368 | 4.3196 | 0.4299 | 1.1118 | 3.8668 | 0.0059 |
| 26-0124 | 2026-01-22 | Olive storage tank 9 brine |   | Brine |   | 5.9652 | 0.6049 |   | 1.0451 | 1.0451 | 5.7078 |   | 0.5788 |   |   |
| 26-0125 | 2026-01-27 | Regular sliced jalapeño 12 oz | K6014 JS | Jar brine | 13 | 4.7094 | 1.0588 | 0.4422 | 1.0378 | 1.0378 | 4.5379 | 0.4261 | 1.0202 | 4.0892 | 0.0055 |
| 26-0126 | 2026-01-28 | Regular banana rings 16 oz | K6016 BR | Jar brine | 12 | 4.5555 | 1.0581 | 0.3974 | 1.0369 | 1.0369 | 4.3934 | 0.3833 | 1.0205 | 3.9897 | 0.0057 |
| 26-0127 | 2026-01-28 | Regular banana rings 16 oz | K6027 BR | Jar brine | 1 | 4.0712 | 1.2337 | 0.4428 | 1.0338 | 1.0338 | 3.9381 | 0.4284 | 1.1934 | 3.4869 | 0.0055 |
| 26-0130 | 2026-02-03 | Ripe olive can brine, line 4 |   | Brine |   | 2.4962 |   |   | 1.0217 | 1.0217 | 2.4432 |   |   |   |   |
| 26-0131 | 2026-02-05 | Regular sliced jalapeño gallon | K6020 JG | Jar brine | 16 | 4.6988 | 1.0578 | 0.4104 | 1.0377 | 1.0377 | 4.5281 | 0.3955 | 1.0194 | 4.1116 | 0.0055 |
| 26-0132 | 2026-02-05 | Olive storage tank 14 brine |   | Brine |   | 6.2021 | 0.6919 |   | 1.0463 | 1.0463 | 5.9276 |   | 0.6613 |   |   |
| 26-0134 | 2026-02-10 | Regular whole pepperoncini 32 oz | K6013 PW | Jar brine | 28 | 3.871 | 1.0524 | 0.459 | 1.0323 | 1.0323 | 3.7499 | 0.4446 | 1.0195 | 3.2817 | 0.0056 |
| 26-0135 | 2026-02-11 | Regular whole pepperoncini 32 oz | K6037 PW | Jar brine | 5 | 3.4933 | 1.1781 | 0.5062 | 1.03 | 1.03 | 3.3915 | 0.4914 | 1.1438 | 2.874 | 0.0056 |
| 26-0137 | 2026-02-16 | Spanish style barrel 210 liquor |   | Brine |   | 7.5964 | 0.8883 |   | 1.0558 | 1.0558 | 7.195 |   | 0.8414 |   |   |
| 26-0138 | 2026-02-16 | Spanish style barrel 214 liquor |   | Brine |   | 7.8333 | 0.8349 |   | 1.0573 | 1.0573 | 7.4088 |   | 0.7896 |   |   |
| 26-0139 | 2026-02-17 | Regular sliced jalapeño gallon | K6035 JG | Jar brine | 13 | 4.7994 | 1.0597 | 0.4205 | 1.0386 | 1.0386 | 4.6211 | 0.4048 | 1.0203 | 4.1947 | 0.0057 |
| 26-0140 | 2026-02-17 | Regular banana rings 16 oz | K6027 BR | Jar brine | 21 | 4.4655 | 1.0566 | 0.3905 | 1.036 | 1.036 | 4.3103 | 0.3769 | 1.0199 | 3.9134 | 0.0054 |
| 26-0141 | 2026-02-18 | Regular sliced jalapeño 12 oz | K6029 JS | Jar brine | 20 | 4.6076 | 1.0566 | 0.4303 | 1.0374 | 1.0374 | 4.4415 | 0.4148 | 1.0185 | 4.0046 | 0.0058 |
| 26-0144 | 2026-02-18 | Regular sliced jalapeño 12 oz | K6041 JS | Jar brine | 8 | 4.694 | 1.0594 | 0.439 | 1.0375 | 1.0375 | 4.5244 | 0.4232 | 1.0211 | 4.0787 | 0.0053 |
| 26-0145 | 2026-02-18 | Regular sliced jalapeño gallon | K6048 JG | Jar brine | 1 | 4.1742 | 1.2636 | 0.4809 | 1.0345 | 1.0345 | 4.035 | 0.4649 | 1.2215 | 3.5454 | 0.0054 |
| 26-0146 | 2026-02-20 | Regular whole pepperoncini 32 oz | K6030 PW | Jar brine | 21 | 3.7941 | 1.0548 | 0.4509 | 1.0319 | 1.0319 | 3.6768 | 0.437 | 1.0222 | 3.2166 | 0.0057 |
| 26-0147 | 2026-02-26 | Regular banana rings 16 oz | K6043 BR | Jar brine | 14 | 4.4726 | 1.0578 | 0.3898 | 1.0367 | 1.0367 | 4.3143 | 0.376 | 1.0204 | 3.9183 | 0.006 |
| 26-0150 | 2026-03-03 | Ripe olive can brine, line 4 |   | Brine |   | 2.566 |   |   | 1.0221 | 1.0221 | 2.5105 |   |   |   |   |
| 26-0153 | 2026-03-05 | Regular sliced jalapeño 12 oz | K6055 JS | Jar brine | 9 | 4.621 | 1.059 | 0.4332 | 1.0376 | 1.0376 | 4.4536 | 0.4175 | 1.0206 | 4.0138 | 0.0059 |
| 26-0156 | 2026-03-05 | Olive storage tank 9 brine |   | Brine |   | 5.7489 | 0.627 |   | 1.0438 | 1.0438 | 5.5077 |   | 0.6007 |   |   |
| 26-0158 | 2026-03-06 | Regular banana rings 16 oz | K6057 BR | Jar brine | 8 | 4.5426 | 1.0593 | 0.3963 | 1.0368 | 1.0368 | 4.3814 | 0.3822 | 1.0217 | 3.9788 | 0.0056 |
| 26-0160 | 2026-03-09 | Regular sliced jalapeño gallon | K6056 JG | Jar brine | 12 | 4.7121 | 1.0596 | 0.4113 | 1.0381 | 1.0381 | 4.5392 | 0.3962 | 1.0207 | 4.1219 | 0.0058 |
| 26-0163 | 2026-03-09 | Sliced jalapeño stock | JS-2214 | Drum liquor |   | 11.9206 | 1.0301 | 1.2464 | 1.0845 | 1.0845 | 10.9918 | 1.1493 | 0.9498 | 9.7814 | 0.0059 |
| 26-0164 | 2026-03-09 | Sliced jalapeño stock | JS-2231 | Drum liquor |   | 8.8953 | 0.8533 | 0.3178 | 1.0644 | 1.0644 | 8.3571 | 0.2985 | 0.8017 | 8.0427 | 0.0054 |
| 26-0165 | 2026-03-10 | Regular whole pepperoncini 32 oz | K6049 PW | Jar brine | 20 | 3.8553 | 1.0551 | 0.4592 | 1.0324 | 1.0324 | 3.7343 | 0.4448 | 1.022 | 3.2659 | 0.0058 |
| 26-0166 | 2026-03-10 | Banana ring stock | BR-0876 | Drum liquor |   | 9.816 | 0.8034 | 0.4828 | 1.0704 | 1.0704 | 9.1704 | 0.451 | 0.7506 | 8.6954 | 0.0056 |
| 26-0167 | 2026-03-10 | Banana ring stock | BR-0903 | Drum liquor |   | 7.8805 | 0.5834 | 0.3245 | 1.0577 | 1.0577 | 7.4506 | 0.3068 | 0.5516 | 7.1275 | 0.0055 |
| 26-0168 | 2026-03-11 | Regular sliced jalapeño 12 oz | K6069 JS | Jar brine | 1 | 4.2393 | 1.2429 | 0.4952 | 1.035 | 1.035 | 4.0959 | 0.4785 | 1.2009 | 3.592 | 0.0055 |
| 26-0169 | 2026-03-11 | Regular sliced jalapeño gallon | K6048 JG | Jar brine | 22 | 4.7663 | 1.059 | 0.4176 | 1.0383 | 1.0383 | 4.5905 | 0.4022 | 1.02 | 4.167 | 0.0056 |
| 26-0170 | 2026-03-11 | Regular whole pepperoncini 32 oz | K6037 PW | Jar brine | 33 | 3.8045 | 1.0539 | 0.4507 | 1.0322 | 1.0322 | 3.6859 | 0.4366 | 1.0211 | 3.226 | 0.0059 |
| 26-0173 | 2026-03-11 | Whole pepperoncini stock | PW-1190 | Drum liquor |   | 9.0356 | 0.9053 | 0.5841 | 1.0655 | 1.0655 | 8.4802 | 0.5481 | 0.8496 | 7.9029 | 0.0054 |
| 26-0174 | 2026-03-11 | Regular sliced jalapeño 12 oz | 3 pack codes, pooled | Drained solids, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0177 | 2026-03-11 | Regular sliced jalapeño gallon | 3 pack codes, pooled | Drained solids, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0178 | 2026-03-11 | Regular banana rings 16 oz | 3 pack codes, pooled | Drained solids, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0179 | 2026-03-12 | Regular banana rings 16 oz | K6070 BR | Jar brine | 1 | 4.0663 | 1.2325 | 0.4437 | 1.0339 | 1.0339 | 3.933 | 0.4292 | 1.1921 | 3.481 | 0.0056 |
| 26-0180 | 2026-03-12 | Ripe olive can brine, line 4 |   | Brine |   | 2.4403 |   |   | 1.0213 | 1.0213 | 2.3894 |   |   |   |   |
| 26-0183 | 2026-03-12 | Sliced jalapeño stock | JS-2214 | Drained flesh, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0184 | 2026-03-12 | Sliced jalapeño stock | JS-2231 | Drained flesh, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0186 | 2026-03-12 | Banana ring stock | BR-0876 | Drained flesh, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0187 | 2026-03-12 | Whole pepperoncini stock | PW-1190 | Drained flesh, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0189 | 2026-03-12 | Regular whole pepperoncini 32 oz | 3 pack codes, pooled | Drained solids, blended |   |   |   |   |   |   |   |   |   |   |   |
| 26-0190 | 2026-03-13 | Banana ring stock | BR-0903 | Drained flesh, blended |   | 9.1457 | 0.6778 | 0.3756 |   | 1 | 9.1457 | 0.3756 | 0.6778 | 8.7501 |   |
| 26-0193 | 2026-03-13 | Banana ring stock | BR-0903 | Drained flesh, blended |   |   |   |   |   |   |   |   |   |   |   |
| Column P: the lab pycnometer reads the same amount above the handbook figure on every sample, stock and jar alike, so it is carried as a constant when predicting bench readings. |   |   |   |   |   |   |   |   |   |   |   |   | Mean |   | 0.0056 |
| Check the pycnometer with distilled water at 20 °C (0.9982). Weight percent of stock and regular jars shift together, so the sodium reduction does not move. |   |   |   |   |   |   |   |   |   |   |   |   | Std. dev. |   | 0.0002 |

**Sheet: Plan screen**

| Plan screen: every lot, soak and tank pairing, tested against the same limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A pair can share a tank only if one brine satisfies both items on sodium, salts, KCl, calcium and acid. LS-P32 is tested at the salts floor on Inputs (2.80%); at 3.00% it fails on its own. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Each item on each lot at 0, 1 and 2 soaks: limits it puts on the brine, % w/w |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Stock lot | Soaks | Brine share | NaCl from pepper | CaCl2 from pepper | Acid from pepper | NaCl cap in jar | NaCl highest | Salts lowest | KCl highest | CaCl2 lowest | CaCl2 highest | Acid lowest | Acid highest | Chloride to sewer, lb Cl |
| LS-J12 | JS-2231 | 0 | 0.4808 | 4.1761 | 0.155 | 0.4163 | 2.6227 | -3.231 | -2.4463 | 1.56 | -0.0104 | 0.3016 | 1.0062 | 1.5262 | 0 |
| LS-J12 | JS-2231 | 1 | 0.4808 | 2.0169 | 0.0749 | 0.201 | 2.6227 | 1.2602 | 2.0449 | 1.56 | 0.1563 | 0.4683 | 1.4539 | 1.9739 | 296.483 |
| LS-J12 | JS-2231 | 2 | 0.4808 | 0.9741 | 0.0362 | 0.0971 | 2.6227 | 3.4293 | 4.214 | 1.56 | 0.2368 | 0.5488 | 1.6701 | 2.1901 | 439.673 |
| LS-J12 | JS-2214 | 0 | 0.4818 | 5.0686 | 0.5956 | 0.4922 | 2.6338 | -5.0533 | -4.2933 | 1.5566 | -0.9247 | -0.6134 | 0.8464 | 1.3653 | 0 |
| LS-J12 | JS-2214 | 1 | 0.4818 | 2.4426 | 0.287 | 0.2372 | 2.6338 | 0.397 | 1.1569 | 1.5566 | -0.2843 | 0.027 | 1.3757 | 1.8945 | 389.103 |
| LS-J12 | JS-2214 | 2 | 0.4818 | 1.1771 | 0.1383 | 0.1143 | 2.6338 | 3.0235 | 3.7834 | 1.5566 | 0.0243 | 0.3356 | 1.6307 | 2.1496 | 576.614 |
| LS-J128 | JS-2231 | 0 | 0.4009 | 4.8186 | 0.1789 | 0.4803 | 2.6879 | -5.3151 | -4.5365 | 1.8709 | -0.072 | 0.3022 | 1.0469 | 1.6706 | 0 |
| LS-J128 | JS-2231 | 1 | 0.4009 | 2.3272 | 0.0864 | 0.232 | 2.6879 | 0.8998 | 1.6784 | 1.8709 | 0.1587 | 0.5329 | 1.6664 | 2.2901 | 504.814 |
| LS-J128 | JS-2231 | 2 | 0.4009 | 1.1239 | 0.0417 | 0.112 | 2.6879 | 3.9013 | 4.6799 | 1.8709 | 0.2701 | 0.6443 | 1.9656 | 2.5893 | 748.619 |
| LS-J128 | JS-2214 | 0 | 0.4019 | 5.8504 | 0.6874 | 0.5681 | 2.6993 | -7.8407 | -7.0924 | 1.8662 | -1.3372 | -0.964 | 0.8259 | 1.4479 | 0 |
| LS-J128 | JS-2214 | 1 | 0.4019 | 2.8193 | 0.3313 | 0.2738 | 2.6993 | -0.2987 | 0.4496 | 1.8662 | -0.451 | -0.0778 | 1.5582 | 2.1803 | 662.515 |
| LS-J128 | JS-2214 | 2 | 0.4019 | 1.3586 | 0.1596 | 0.1319 | 2.6993 | 3.3358 | 4.0841 | 1.8662 | -0.024 | 0.3493 | 1.9111 | 2.5332 | 981.785 |
| LS-B16 | BR-0876 | 0 | 0.4604 | 4.692 | 0.2434 | 0.405 | 2.5646 | -4.6208 | -3.6751 | 1.629 | -0.2028 | 0.123 | 1.0751 | 1.6181 | 0 |
| LS-B16 | BR-0876 | 1 | 0.4604 | 2.2762 | 0.1181 | 0.1965 | 2.5646 | 0.6264 | 1.5721 | 1.629 | 0.0694 | 0.3952 | 1.528 | 2.071 | 248.275 |
| LS-B16 | BR-0876 | 2 | 0.4604 | 1.1042 | 0.0573 | 0.0953 | 2.5646 | 3.1719 | 4.1176 | 1.629 | 0.2014 | 0.5272 | 1.7478 | 2.2908 | 368.719 |
| LS-B16 | BR-0903 | 0 | 0.461 | 5.0175 | 0.2154 | 0.3887 | 2.5707 | -5.3078 | -4.3765 | 1.6269 | -0.1419 | 0.1835 | 1.1092 | 1.6515 | 0 |
| LS-B16 | BR-0903 | 1 | 0.461 | 2.4312 | 0.1044 | 0.1883 | 2.5707 | 0.3027 | 1.234 | 1.6269 | 0.099 | 0.4244 | 1.5438 | 2.0861 | 134.681 |
| LS-B16 | BR-0903 | 2 | 0.461 | 1.178 | 0.0506 | 0.0912 | 2.5707 | 3.0211 | 3.9524 | 1.6269 | 0.2157 | 0.5411 | 1.7544 | 2.2967 | 199.939 |
| LS-P32 | PW-1190 | 0 | 0.4997 | 3.9536 | 0.2742 | 0.425 | 2.1096 | -3.6902 | -2.3086 | 1.5008 | -0.2486 | 0.0516 | 0.9505 | 1.4507 | 0 |
| LS-P32 | PW-1190 | 1 | 0.4997 | 1.892 | 0.1312 | 0.2034 | 2.1096 | 0.4355 | 1.8171 | 1.5008 | 0.0376 | 0.3377 | 1.394 | 1.8943 | 145.019 |
| LS-P32 | PW-1190 | 2 | 0.4997 | 0.9054 | 0.0628 | 0.0973 | 2.1096 | 2.4097 | 3.7913 | 1.5008 | 0.1745 | 0.4747 | 1.6062 | 2.1065 | 214.416 |
| 2. Can they share? One row per pair of items in one tank |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item A | Lot A | Soaks A | Item B | Lot B | Soaks B | One brine works? |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 0 | LS-J128 | JS-2214 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 0 | LS-J128 | JS-2214 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 0 | LS-J128 | JS-2214 | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 1 | LS-J128 | JS-2214 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 1 | LS-J128 | JS-2214 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 1 | LS-J128 | JS-2214 | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 2 | LS-J128 | JS-2214 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 2 | LS-J128 | JS-2214 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 2 | LS-J128 | JS-2214 | 2 | 1 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 0 | LS-J128 | JS-2231 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 0 | LS-J128 | JS-2231 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 0 | LS-J128 | JS-2231 | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 1 | LS-J128 | JS-2231 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 1 | LS-J128 | JS-2231 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 1 | LS-J128 | JS-2231 | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 2 | LS-J128 | JS-2231 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 2 | LS-J128 | JS-2231 | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 2 | LS-J128 | JS-2231 | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 0 | LS-B16 | both BR lots | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 0 | LS-B16 | both BR lots | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 0 | LS-B16 | both BR lots | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 1 | LS-B16 | both BR lots | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 1 | LS-B16 | both BR lots | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 1 | LS-B16 | both BR lots | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 2 | LS-B16 | both BR lots | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 2 | LS-B16 | both BR lots | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2231 | 2 | LS-B16 | both BR lots | 2 | 1 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 0 | LS-B16 | both BR lots | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 0 | LS-B16 | both BR lots | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 0 | LS-B16 | both BR lots | 2 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 1 | LS-B16 | both BR lots | 0 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 1 | LS-B16 | both BR lots | 1 | 0 |   |   |   |   |   |   |   |   |   |
| LS-J12 | JS-2214 | 1 | LS-B16 | both BR lots | 2 | 0 |   |   |   |   |   |   |   |   |   |

… (241 more rows and more columns in the original file)

… (9 more sheets in the original file: Memo trace, Register, Titrants, Chloride LM-07, Acidity LM-09, Calcium LM-12, Density, Insolubles LM-15, SO2 LM-18)

## Week13\_lower\_sodium\_memo.docx

[Open the file](output/Week13_lower_sodium_memo.docx) · Word document, 41 KB

**To:** Delia Anderson, Director of Technical Services  
**From:** Jacqueline Alvarez  
**Date:** March 18, 2026  
**Subject:** Lower Sodium peppers, week 13: soak plan, brine tanks and finished composition

All four items can run in week 13 on two tanks and inside the sewer limit. I tested 162 lot and soak plans: 2 work with two tanks, and only 1 of those also fits the sewer limit. It swaps Walter's two jalapeño lots. LS-J12, LS-J128 and LS-B16 meet Marlowe & Pine's composition limits. LS-P32 falls short of their salts minimum, and no plan can fix that. The workbook tab Memo trace gives the cell for every calculated number here. Three things need action:

- **Walter, by noon Thursday 3/19:** stage JS-2214 for LS-J12 and JS-2231 for LS-J128, the reverse of run sheet rev C.

- **LS-P32, before its first soak Wednesday night 3/25:** get Mei Simmons's written exception to run at 2.82% salts instead of 3.00%. If she refuses, do not pack it. The LS-J12 brine does not change.

- **LS-B16, before it ships:** the printed label does not declare sulfite, and the product will carry a calculated 62 ppm (lot 0876) and 60 ppm (lot 0903). It cannot go out under that label.

#### The plan

**Table 1. Soaks.** Workbook: Inputs B6:D10; Soaks C7:G12.

| **Item**      | **Stock lot** | **Drums to stage** | **Stock to soak, lb** | **Soaks** | **City water per soak, gal** | **Brine tank** |
|---------------|---------------|--------------------|-----------------------|-----------|------------------------------|----------------|
| LS-J12        | JS-2214       | 31                 | 12,110                | 2         | 1,454                        | BT-1           |
| LS-J128       | JS-2231       | 52                 | 20,619                | 1         | 2,475                        | BT-2           |
| LS-B16, first | BR-0876       | 23                 | 9,200                 | 1         | 1,104                        | BT-2           |
| LS-B16, then  | BR-0903       | 12                 | 4,710                 | 1         | 565                          | BT-2           |
| LS-P32        | PW-1190       | 15                 | 5,891                 | 2         | 707                          | BT-1           |

**Table 2. Tank charges.** Workbook: Tanks C51:D62, and the two BR-12 tickets.

| **Tank**              | **Water, gal** | **Vinegar, gal** | **Salt, lb** | **KCl, lb** | **CaCl₂ flake, lb** | **Total, lb** | **% of brine: NaCl / KCl / CaCl₂ / acetic** |
|-----------------------|----------------|------------------|--------------|-------------|---------------------|---------------|---------------------------------------------|
| BT-1: LS-J12, LS-P32  | 1,682          | 184              | 382          | 242         | 52                  | 16,259        | 2.34 / 1.48 / 0.25 / 1.90                   |
| BT-2: LS-J128, LS-B16 | 2,598          | 278              | 52           | 375         | 88                  | 24,532        | 0.21 / 1.52 / 0.28 / 1.90                   |

LS-J12 fills Monday, so its first soak has to go in by Saturday night 3/21. The reasons for each choice (Plan screen T6:T25; Tanks C16:H29; Stock B18:D20):

- **Lots.** JS-2214 is the firming-treated lot. In the gallon, one soak would leave 0.33% CaCl₂ and 2.82% NaCl from the pepper alone, over the 0.30% limit and the 2.70% the sodium claim allows. Two soaks would put 981.8 lb of chloride down the sewer from that item alone.

- **Two soaks, LS-J12.** After one, the pepper still holds so much calcium that its brine could carry no more than 0.027% CaCl₂. The least any partner would need is 0.038%.

- **Two soaks, LS-P32.** LS-J12 then needs a brine with at least 3.78% salts. On one soak, LS-P32 could take only 0.44% NaCl in that brine.

- **One soak, LS-J128 and LS-B16.** A second would add 243.8 lb or 185.7 lb of chloride, and there is 79.7 lb of room.

- **Tanks.** Twice-soaked items need a salty brine; once-soaked items need one with no more than 0.30% NaCl. Any three items in one tank would exceed 3,000 gal.

- **Salt and KCl.** NaCl is as high as it can go with every item at least 36.0% below its regular item, one point clear of the claim. KCl is then only enough to bring LS-J12 and LS-J128 to 3.02% salts.

- **Acid and calcium.** Both sit near the middle of what the items allow. The lowest finished acidity is 0.99%, against Reed's 0.90% floor.

- **BR-0903 analysis.** I used the mid-drum pepper sample (9.73% chloride as NaCl), not the drum liquor (7.45%). Those drums were dipped unrolled and read weak on top; the vendor figure is 9.7%.

#### Finished composition against MP-4471 rev. 2

**Table 3. Calculated, % by weight in the equilibrated liquid.** Workbook: Finished vs spec C7:G17. Serving is 30 g drained pepper. SO₂ assumes no loss in cooking; none means none declared by the vendor.

| **Item, stock lot** | **NaCl, %** | **KCl, %**   | **NaCl + KCl, %** | **Acidity, %**   | **CaCl₂, %**     | **SO₂, ppm** | **Sodium, mg/30 g** | **Regular, mg/30 g** | **Less sodium** |
|---------------------|-------------|--------------|-------------------|------------------|------------------|--------------|---------------------|----------------------|-----------------|
| LS-J12, JS-2214     | 2.31        | 0.71         | 3.02              | 1.03             | 0.26             | none         | 253                 | 445                  | 43.1%           |
| LS-J128, JS-2231    | 2.41        | 0.61         | 3.02              | 0.99             | 0.20             | none         | 266                 | 456                  | 41.7%           |
| LS-B16, BR-0876     | 2.37        | 0.70         | 3.07              | 1.07             | 0.25             | 62           | 264                 | 439                  | 39.8%           |
| LS-B16, BR-0903     | 2.53        | 0.70         | 3.23              | 1.06             | 0.23             | 60           | 281                 | 439                  | 36.1%           |
| LS-P32, PW-1190     | 2.08        | 0.74         | **2.82**          | 1.05             | 0.19             | under 1      | 225                 | 352                  | 36.0%           |
| **Spec**            |             | **0.75 max** | **3.00 min**      | **0.90 to 1.15** | **0.15 to 0.30** | **report**   |                     |                      | **35% min**     |

**LS-P32.** Regular pepperoncini is already the lowest-salt item. Taking 35% off its sodium caps NaCl at 2.11%; with KCl at its 0.75% maximum, salts cannot pass 2.86%. I kept the label claim and the KCl limit and let salts give. The January panel could not tell pepperoncini at 2.80% salts from the control (15 right; 18 is significant) but rejected 0.90% KCl (26 right). Salt is not a critical factor in Reed's letter. (Finished vs spec G35:G39)

**LS-B16.** Both banana lots were packed with metabisulfite. Sulfite at 10 ppm or more must be declared (21 CFR 101.100(a)(4)), and a second soak would still leave 29 to 30 ppm. Mei needs to approve a corrected label. (Finished vs spec E12:F13)

**Regular baseline.** Each figure is the mean of 4 jars opened 8 days or more after packing. I left out jars opened at 1 to 5 days; they had not equilibrated and read low in salt. (Regular sodium A5:H28)

**Gallon fill.** LS-J128 runs 61.5% drained pepper against Reed's 62% maximum. An overfill of 1.6 oz of pepper reaches the limit. (Finished vs spec D29:D31)

#### Soak chloride, for Albert

**The pepper soaks will send 1,678.8 lb of chloride, as Cl, to the sewer, 79.7 lb under the pepper share.** The permit allows 2,450 lb. The olive side's 1,140 lb is salt, which is 691.5 lb as Cl, and leaves 1,758.5 lb. First soaks are 1,421.9 lb and second soaks 256.9 lb, all counted to the week of March 23. If every staged drum is soaked whole, the total is 1,699.5 lb, still inside. Adding a soak to LS-J128 or LS-B16 would put us over. (Soaks C31:H42)

#### What the first equilibrated jars should read, for Yuki

**Table 4. Bench readings.** Workbook: Jar readings C8:G15. LS-P32 uses the 2.80% salts floor.

[TABLE]

LM-07 counts chloride from KCl and CaCl₂ too, so it reads above the NaCl in Table 3. LS-J12 and LS-J128 clear the salts minimum by only 0.02 points. Pull slices and rings at day 8 or later. For pepperoncini, the log shows jars not equilibrated at day 5 and equilibrated by day 20, with nothing between. LS-P32 ships 17 days after fill, so pull twice, run LM-07 in triplicate because its window is narrow, and release only if both sets agree. Equilibrium pH (3.9 maximum) cannot be calculated and must be measured. The pycnometer reads 0.0056 g/mL above handbook on every brine in the log; check it on distilled water before using the ticket densities.
