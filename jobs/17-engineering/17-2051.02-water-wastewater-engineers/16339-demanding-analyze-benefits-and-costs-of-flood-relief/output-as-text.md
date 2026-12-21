# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VK\_Flood\_Relief\_BCA.xlsx

[Open the file](output/VK_Flood_Relief_BCA.xlsx) · Excel workbook, 639 KB

**Sheet: Guide**

| Benefit-cost analysis, Vly Kill Flood Relief Program |   |
|---|---|
| Work order WO-26-1183. For the Board meeting of 20 January 2027 and the state grant application due 12 March 2027. |   |
| Answer now showing | Highest net present value at 3.0%: A+B1. At 5.0%: A+B1. |
| Checks | OK |
| 1  To change something |   |
| Discount rate | Inputs B5 (main case) and B6 (second case). |
| Capital cost | Inputs rows 13 and 14. Type a new cost for a component, or a percent change. Residual values and pump replacements follow. |
| O&amp;M | Inputs rows 21 and 22. |
| What updates | Everything except the pasted building damages, Script\_Runs and the "As printed" column of Memo\_Trace. The memo does not update. |
| 2  Codes |   |
| A | Groesbeck Avenue trunk, 72-inch pipe from Winne St to JC-2 |
| B1 / B2 | Quarry Lots detention basin, 14 acre-feet on the South Lot / 21 acre-feet on both lots |
| C | Mercer Flats collector, flap gate and 36-cfs pump station |
| NONE | Build nothing new. The brick sewer in Groesbeck Avenue is still renewed, like for like, in 2031 and 2033 |
| PV | Present value in 2027, in December 2026 dollars |
| 3  How the building damages were produced |   |
| Step 1 | For each of 249 buildings, the model level at its node was read for 12 combinations, 2 rainfall conditions and 9 storms (Levels). |
| Step 2 | If the level was below the lowest opening, damage is zero. Nothing connects the buildings to the storm system, so water comes in only at the opening. |
| Step 3 | Otherwise depth = level less first floor. Structure and contents percentages were read off the building's curve, on a straight line between whole feet (Curves), added, and multiplied by depreciated replacement value in December 2026 dollars. Rounded to the dollar. |
| Step 4 | For the 41 Mercer Flats homes never surveyed, opening and floor were set from the surveyed homes on the same streets (Mercer\_Record). A second set on the elevations as listed is in Bldg\_Damage\_Listed. |
| To verify | A Python script did steps 1 to 4 and the results are pasted as values. Bldg\_Check repeats them with live formulas for any building and combination you pick. |
| 4  Sheets |   |
| Results | The twelve combinations at both rates, and each change from A+B1 |
| Inputs | Every number that can be changed |
| Assumptions | Choices made by the analyst, with source or reason |
| Foster\_Items | The seven proposed benefits, in or out |
| Memo\_Trace | Every figure in the memo and its cell |
| Sensitivity | What would change the answer, and break-even points |
| Sequence | Why the trunk must not open before the basin |
| PV\_Main, PV\_Second | Present values line by line at each rate |
| Annual | Year by year, as a second route to the same totals; rates of return; other discount rates |
| Costs | Estimate E-26-31 rebuilt, with what is left out and why |
| EAD\_ sheets | Expected annual damage: summary, buildings, emergency, roads |
| Mercer\_Record, Record\_2021 | Flood reports set against the elevations and the method |
| Level\_Change | Water levels against today for any combination |
| Bldg\_ sheets | Building-level damage and checks |
| Inventory, Levels, Curves | Source data |
| Script\_Runs | Extra damage runs behind Sensitivity |
| Checks | Arithmetic checks |
| 5  Colors |   |
| Blue on yellow | Input |
| Green | The recommended combination |
| Red tab | Read these with the memo. Blue tabs are working, gray tabs are data |
| 6  Sign-off |   |
| Analyst | ED-07 says the analyst signs for the method.   Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_   Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

**Sheet: Results**

| Benefit-cost results, Vly Kill Flood Relief Program |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| December 2026 dollars, present values to 2027, service 2029 to 2078. The table follows the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest net present value at 3.0%: A+B1. At 5.0%: A+B1. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | At 3.0% |   |   |   |   | At 5.0% |   |   |   |   |
| Combination | Works | Project cost | PV benefits | PV costs | Net present value | Benefit-cost ratio | Rank | PV benefits | PV costs | Net present value | Benefit-cost ratio | Rank |
| NONE | Build nothing | 0 | 0 | 0 | 0 | n/a | 7 | 0 | 0 | 0 | n/a | 2 |
| A | Groesbeck trunk | 6807660 | 5,429,221.78 | 6,382,902.29 | -953681 | 0.85 | 9 | 4,812,352.52 | 6,638,964.02 | -1,826,611.50 | 0.72 | 6 |
| B1 | 14 ac-ft basin | 4938827 | 7,815,713.02 | 5,226,074.15 | 2,589,638.87 | 1.49 | 3 | 5,203,609.27 | 5,253,207.46 | -49598.2 | 0.99 | 3 |
| B2 | 21 ac-ft basin | 6182147 | 9,226,065.33 | 7,414,298.89 | 1,811,766.44 | 1.24 | 4 | 6,161,011.12 | 7,596,325.90 | -1,435,314.78 | 0.81 | 5 |
| C | Mercer Flats pump station | 2996972 | 861988 | 4,219,388.42 | -3,357,400.77 | 0.2 | 11 | 573969 | 3,756,340.86 | -3,182,371.79 | 0.15 | 8 |
| A+B1 | Groesbeck trunk + 14 ac-ft basin | 11371287 | 15,667,675.54 | 11,271,090.88 | 4,396,584.66 | 1.39 | 1 | 11,699,378.15 | 11,543,081.08 | 156297 | 1.01 | 1 |
| A+B2 | Groesbeck trunk + 21 ac-ft basin | 12614607 | 17,313,809.69 | 13,459,315.62 | 3,854,494.07 | 1.28 | 2 | 12,768,838.82 | 13,886,199.52 | -1,117,360.71 | 0.91 | 4 |
| A+C | Groesbeck trunk + Mercer Flats pump station | 9804632 | 6,290,162.17 | 10,602,290.71 | -4,312,128.54 | 0.59 | 12 | 5,364,962.31 | 10,395,304.89 | -5,030,342.57 | 0.51 | 12 |
| B1+C | 14 ac-ft basin + Mercer Flats pump station | 7935799 | 8,692,224.39 | 9,445,462.57 | -753238 | 0.92 | 8 | 5,781,397.62 | 9,009,548.32 | -3,228,150.70 | 0.64 | 9 |
| B2+C | 21 ac-ft basin + Mercer Flats pump station | 9179119 | 10,004,783.47 | 11,633,687.31 | -1,628,903.83 | 0.85 | 10 | 6,668,382.60 | 11,352,666.76 | -4,684,284.16 | 0.58 | 11 |
| A+B1+C | Groesbeck trunk + 14 ac-ft basin + Mercer Flats pump station | 14368259 | 16,560,276.23 | 15,490,479.30 | 1,069,796.93 | 1.06 | 5 | 12,285,550.62 | 15,299,421.94 | -3,013,871.32 | 0.8 | 7 |
| A+B2+C | Groesbeck trunk + 21 ac-ft basin + Mercer Flats pump station | 15611579 | 18,152,988.36 | 17,678,704.04 | 474284 | 1.02 | 6 | 13,329,300.02 | 17,642,540.38 | -4,313,240.37 | 0.75 | 10 |
| Project cost = money still to be spent, lines 1 to 4 of E-26-31, one JC-2 chamber where A and a basin are built together. Ratios are rounded down (ED-07 sec. 5). |   |   |   |   |   |   |   |   |   |   |   |   |
| The choice rests on net present value, not the ratio. The combinations exclude one another and money is not the limit, so the one that leaves the public best off is the one with the largest net gain. B1 alone has the higher ratio on a smaller job. |   |   |   |   |   |   |   |   |   |   |   |   |
| Every change from A+B1 makes the result worse (main rate) |   |   |   |   |   |   |   |   |   |   |   |   |
| Change to | What it means |   | Change in PV benefits | Change in PV costs | Change in net present value |   |   |   |   |   |   |   |
| NONE | Build nothing |   | -15,667,675.54 | -11,271,090.88 | -4,396,584.66 |   |   |   |   |   |   |   |
| B1 | Leave out the Groesbeck trunk |   | -7,851,962.52 | -6,045,016.73 | -1,806,945.79 |   |   |   |   |   |   |   |
| A | Leave out the basin |   | -10,238,453.76 | -4,888,188.59 | -5,350,265.17 |   |   |   |   |   |   |   |
| A+B2 | Build the larger basin |   | 1,646,134.15 | 2,188,224.74 | -542091 |   |   |   |   |   |   |   |
| A+B1+C | Add the Mercer Flats pump station |   | 892601 | 4,219,388.42 | -3,326,787.73 |   |   |   |   |   |   |   |
| Where A+B1 gets its present value (main rate) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item | Amount |   |   |   |   |   |   |   |   |   |   |
|   | Building damage avoided | 9,803,685.49 |   |   |   |   |   |   |   |   |   |   |
|   | Emergency cost avoided | 690142 |   |   |   |   |   |   |   |   |   |   |
|   | Traffic cost avoided | 105225 |   |   |   |   |   |   |   |   |   |   |
|   | Standby pumping saved | 909285 |   |   |   |   |   |   |   |   |   |   |
|   | Groesbeck sewer renewals no longer needed | 4,159,338.79 |   |   |   |   |   |   |   |   |   |   |
|   | Total benefits | 15,667,675.54 |   |   |   |   |   |   |   |   |   |   |
| Expected building damage a year by area, 2029 rainfall |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Area | Today | A+B1 | Change | A alone | B1 alone |   |   |   |   |   |   |
|   | Groesbeck | 191389 | 11229.1 | -180160 | 11878.9 | 166224 |   |   |   |   |   |   |
|   | Visscher | 211430 | 117112 | -94318.5 | 326141 | 88322.6 |   |   |   |   |   |   |
|   | Mercer Flats | 25229.6 | 25635.9 | 406.286 | 25771.4 | 24529.6 |   |   |   |   |   |   |
|   | Kenwood Landing | 92757.8 | 75191.7 | -17566.2 | 135065 | 56634.7 |   |   |   |   |   |   |
|   | Total | 520807 | 229168 | -291639 | 498856 | 335711 |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs. Change the yellow cells; everything else follows |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue on yellow = input. The cells you asked to change are in sections 1, 2 and 3. |   |   |   |   |   |   |   |   |   |   |
| 1  Discount rate |   |   |   |   |   |   |   |   |   |   |
| Discount rate, main case | 0.03 |   |   |   |   |   |   |   |   | ED-07 sec. 1. Drives PV\_Main, Results, Sensitivity |
| Discount rate, second case | 0.05 |   |   |   |   |   |   |   |   | ED-07 sec. 1. Drives PV\_Second |
| Base year | 2027 |   |   |   |   |   |   |   |   | ED-07 sec. 1 |
| First and last year of service | 2029 | 2078 |   |   |   |   |   |   |   | ED-07 sec. 1. Fixed: the two model conditions and the Annual sheet are tied to these years |
| 2  Capital cost by component, December 2026 dollars |   |   |   |   |   |   |   |   |   |   |
|   |   | A | B1 | B2 | C |   |   |   |   |   |
| From the estimate |   | 6807660 | 4938827 | 6182147 | 2996972 |   |   |   |   | Costs sheet, lines 1 to 4 |
| Your figure (leave blank to use the estimate) |   |   |   |   |   |   |   |   |   | Type a full project cost for the component built alone, including its own JC-2 chamber |
| Percent change to apply |   | 0 | 0 | 0 | 0 |   |   |   |   | For example 10% for ten percent more |
| Used |   | 6807660 | 4938827 | 6182147 | 2996972 |   |   |   |   |   |
| JC-2 saving where A is built with a basin |   |   | 375200 | 375200 |   |   |   |   |   | Estimate, Summary note, row 14 |
| 3  Added operation and maintenance, dollars a year |   |   |   |   |   |   |   |   |   |   |
|   |   | A | B1 | B2 | C |   |   |   |   |   |
| From the estimate |   | 3500 | 21500 | 27500 | 29800 |   |   |   |   | E-26-31, O&amp;M sheet, Total column |
| Your figure (leave blank to use the estimate) |   |   |   |   |   |   |   |   |   |   |
| Percent change to apply |   | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Used |   | 3500 | 21500 | 27500 | 29800 |   |   |   |   |   |
| 4  Spending and service dates |   |   |   |   |   |   |   |   |   |   |
|   |   | A | B1 | B2 | C |   |   |   |   |   |
| Share of project cost spent in | 2027 | 0.85 | 0.12 | 0.12 | 0.1 |   |   |   |   | E-26-31, Schedule sheet |
| Share of project cost spent in | 2028 | 0.15 | 0.88 | 0.88 | 0.9 |   |   |   |   | E-26-31, Schedule sheet |
| Share of project cost spent in | 2029 | 0 | 0 | 0 | 0 |   |   |   |   | Zero on the estimate schedule. For testing a later start |
| First full year of service |   | 2028 | 2029 | 2029 | 2029 |   |   |   |   | A in service December 2027; B1, B2 and C December 2028 (Schedule sheet) |
| 5  Asset lives, years (ED-07 sec. 3) |   |   |   |   |   |   |   |   |   |   |
| Storm sewers, manholes, chambers | 75 |   |   |   |   |   |   |   |   |   |
| Detention basins and earthwork | 75 |   |   |   |   |   |   |   |   |   |
| Pump station structures | 50 |   |   |   |   |   |   |   |   |   |
| Mechanical and electrical equipment | 20 |   |   |   |   |   |   |   |   |   |
| Pump station equipment replaced in (two replacements) | 2048 | 2068 |   |   |   |   |   |   |   | Last year of each 20-year life, so the new set serves from the next year |
| Share of last equipment life left at end of 2078 | 0.5 |   |   |   |   |   |   |   |   |   |
| Share of sewer life left at end of 2078 |   | 0.32 | 0.3333 | 0.3333 | 0.3333 |   |   |   |   |   |
| Share of basin life left at end of 2078 |   | 0.32 | 0.3333 | 0.3333 | 0.3333 |   |   |   |   |   |
| Share of pump structure life left at end of 2078 |   | 0 | 0 | 0 | 0 |   |   |   |   |   |
| 6  Unit values and cost index (ED-07 sec. 2 and 4) |   |   |   |   |   |   |   |   |   |   |
| Emergency response etc., per home with water inside, per flood | 3900 |   |   |   |   |   |   |   |   |   |
| The same, per non-residential building | 2300 |   |   |   |   |   |   |   |   |   |
| Traffic delay, per vehicle-hour | 24.1 |   |   |   |   |   |   |   |   |   |
| Added running cost, per vehicle-mile | 0.72 |   |   |   |   |   |   |   |   |   |
| Depth over the crown at which a road is closed, ft | 0.5 |   |   |   |   |   |   |   |   |   |
| Construction cost index 2023 | 178.5 |   |   |   |   |   |   |   |   | The pasted building damages already carry 193.4/178.5. Changing the index here moves Bldg\_Check and the sewer renewals, not the pasted damages |
| Construction cost index 2024 | 182.9 |   |   |   |   |   |   |   |   |   |
| Construction cost index December 2026 | 193.4 |   |   |   |   |   |   |   |   |   |
| 7  Land the Board would give up |   |   |   |   |   |   |   |   |   |   |
| South Lot (B1 and B2) | 310000 |   |   |   |   |   |   |   |   | Board appraiser, minutes of 21 October 2026, item 4 |
| North Lot (B2 only) | 1180000 |   |   |   |   |   |   |   |   | Cash offer from Pine Bush Self Storage, same minutes. Inside the appraised range of \$1,150,000 to \$1,200,000 |
| Year the land is committed | 2027 |   |   |   |   |   |   |   |   | The offer runs to 31 March 2027; the choice is made in January 2027 |
| 8  Standby pumping saved by a basin |   |   |   |   |   |   |   |   |   |   |
| Dollars a year, B1 or B2 in service | 36400 |   |   |   |   |   |   |   |   | K. Foster email of 3 December 2026, item 6, quoting L. Gonzales. Back-up not seen |
| 9  Groesbeck Avenue sewer renewals that A makes unnecessary |   |   |   |   |   |   |   |   |   |   |
|   | Cost, 2024 \$ | Renew by | Cost, Dec 2026 \$ | First full year | Share of life left | Length, ft |   |   |   |   |
| SG-07, Winne St to Bogart St | 2861000 | 2031 | 3,025,245.49 | 2032 | 0.3733 | 1310 |   |   |   | Storm Sewer Renewal Program, adopted 18 March 2026. Grade 5. Together 2,350 ft, the same reach as A |
| SG-08, Bogart St to JC-2 | 2174000 | 2033 | 2,298,805.90 | 2034 | 0.4 | 1040 |   |   |   | Storm Sewer Renewal Program, adopted 18 March 2026. Grade 5. Together 2,350 ft, the same reach as A |
| Total | 5035000 |   | 5,324,051.39 |   |   | 2350 |   |   |   |   |
| 10  Mercer Flats floor elevations for the 41 homes not surveyed |   |   |   |   |   |   |   |   |   |   |
| Basis: 1 = ground plus surveyed offsets, 2 = as listed in rev 4 | 1 |   |   |   |   |   |   |   |   | See Assumptions no. 3 and the Mercer\_Record sheet |
| 11  Storms |   |   |   |   |   |   |   |   |   |   |
| Average recurrence interval, years |   | 1 | 2 | 5 | 10 | 25 | 50 | 100 | 200 | 500 |

… (17 more rows in the original file)

**Sheet: Assumptions**

| Assumptions made by the analyst, with source or reason |   |   |   |   |
|---|---|---|---|---|
| ED-07 fixes rates, dates and unit values and leaves method to the analyst. These are the choices made. The last column says how much each one matters. |   |   |   |   |
| No. | Subject | Assumption | Source or reason | Effect on the answer |
| 1 | Choice rule | The best combination is the one with the highest net present value, not the highest ratio. | The twelve exclude one another and the bonds cover any of them, so the aim is the largest net gain to the public. A ratio favors small jobs. | B1 alone has the better ratio (1.49 against 1.39). A+B1 has the larger net gain by \$1.8 million. |
| 2 | When a building is damaged | No damage until the pond reaches the low opening. Once it does, the depth-damage curve is read at pond level less first floor. | The basement curves give damage from 8 ft below the floor. But the Hudson Basin memo, sec. 3, found no floor drain, sump or footing drain tied to the system, so water can only come in at the opening. The flood reports name windows, bulkheads and door sills. | Large. Reading the curves without this test would multiply the benefits nearly three times and would be wrong. |
| 3 | Mercer Flats floor heights | 41 homes marked "A" in rev 4 were never surveyed and carry a placeholder: opening and floor at ground + 0.5 ft. I used ground + 1.62 ft for the opening and ground + 2.71 ft for the floor, the means of the five surveyed homes on the same streets. | Same period (1958 to 1961), same one-story crawl-space type. Offsets at the five are within 0.25 ft of each other. Six floods produced 100 reports from these streets and none of water inside. See Mercer\_Record. | Decides C. With the placeholders, A+B1+C would rank first. With the surveyed offsets C loses \$3.3 million. A+B1 is in the best combination either way. |
| 4 | Frequency | Expected annual value is the sum over the nine storms of damage x the weight in Inputs section 11 (trapezoid rule on 1/interval). Storms beyond 500 years carry the 500-year damage. | ED-07 sets no method. The memo, sec. 2, gives average recurrence intervals, so 1/interval is the expected number a year. No combination floods a building in the 1-year storm in 2029 or 2078. | Filling in storms between the nine lowers the net gain of A+B1 to \$2.7 million. Ranking of the top combinations does not change (Sensitivity 17). |
| 5 | Years between 2029 and 2078 | Straight line between the two model conditions, for buildings, emergency costs and roads. | ED-07 sec. 1. | With 2029 rainfall throughout, A+B1 still ranks first. |
| 6 | Damage values | Curve percentages for structure and for contents are both applied to depreciated replacement value, raised from 2023 to December 2026 by 193.4/178.5. Assessed value is not used. | The curve file states both as percent of DRV. ED-07 sec. 2 says to use the index for replacement values. Assessed value includes land. | Proportional to building damage. |
| 7 | Repeat floods | Buildings are taken as repaired to the same value after each flood. No one is assumed to move out or raise a house. | Usual practice. Nothing in the files suggests otherwise. | Overstates benefits slightly over 50 years. |
| 8 | Level equal to the opening | Water at the level of the opening counts as inside. Same for a road at exactly 0.5 ft. | ED-07 says "0.5 ft or more" for roads. I used the same rule for buildings. | Requiring water above the opening takes \$0.3 million off A+B1. Ranking holds. |
| 9 | Emergency costs | The \$3,900 applies to buildings listed as Residential, the \$2,300 to all others. | ED-07 sec. 4, matched to the "use" column. | Small. |
| 10 | Kenwood Landing | Counted in full, although it is outside the Board boundary. | ED-07 sec. 1: the public as a whole. The works change its flooding. | Left out, A+B1 still ranks first. A alone would look \$1.6 million better than it is. |
| 11 | Traffic | Vehicles delayed = average daily traffic x closure hours / 24. One set of detour figures per road. A closure in the model is one closure of typical length. | ED-07 sec. 4; Road segments sheet. | Small: \$0.1 million. |
| 12 | Sunk cost | The \$660,200 of design paid to 30 September 2026 is left out. | It is spent whichever combination is chosen. E-26-31 line 5; minutes, item 2. | None on ranking. |
| 13 | Escalation | Left out, for construction and everything else. | ED-07 sec. 1: constant December 2026 dollars. E-26-31 direct costs are already at December 2026 prices. | Would add 2 to 5 percent to cost. |
| 14 | Bond issuance and capitalized interest | Left out. | These are costs of raising money. The discount rate already stands for the cost of money, so counting them would count it twice. | 3.4 percent of cost. |
| 15 | One JC-2 chamber | Where A is built with a basin, one chamber with its 25% and 12% (\$375,200) is taken off the basin cost. | E-26-31 Summary note, row 14. | \$0.4 million to every A-plus-basin combination. |
| 16 | Board-owned land | The basin lots are charged at market value: South Lot \$310,000, North Lot \$1,180,000, in 2027. The full value comes back in 2078. | The estimate shows zero because the Board owns them. Building on a lot means not selling it. Appraisal and offer: minutes of 21 October 2026, item 4. ED-07 sec. 3: land does not depreciate. | Decides between B1 and B2. With free land A+B2 would rank first. |
| 17 | Groesbeck renewals avoided by A | A removes SG-07 and SG-08, so their renewals in 2031 and 2033 (\$5,035,000 in 2024 dollars, \$5,324,000 in 2026 dollars) are counted as a benefit, less the value those new pipes would still have in 2078. | Same reach, 2,350 ft in both documents. Grade 5. The program gives the last year each can serve. Costs raised by 193.4/182.9. That rates pay for them does not matter from the public viewpoint. All combinations without A, including NONE, leave this cost in place. | Decides whether A belongs. Without the credit B1 alone would rank first. |
| 18 | Where the renewals and residuals sit in the ratio | Avoided renewals are added to benefits. Residual values are taken off costs. | ED-07 is silent. PV sheets also show the ratio with renewals taken off costs (A+B1: 1.61). | Ratio only. Net present value is the same either way. |
| 19 | Standby pumping | \$36,400 a year counted for any combination with B1 or B2, from 2029. Nothing for A or C. | Foster email, item 6, quoting L. Gonzales. I have not seen the back-up. Taken as 2026 dollars, as the email says. | \$0.9 million. Ranking holds without it. |
| 20 | Pump station equipment | Pumps, controls, generator and switchgear are replaced at the end of 2048 and 2068 at today's cost, with the same contingency, engineering and design share. Half of the last set's life is left in 2078. | ED-07 sec. 3: 20-year life. The O&amp;M sheet says replacement is not included. | \$0.7 million added to C. |
| 21 | Residual values | Contingency, engineering and remaining design are spread over asset classes in proportion to direct cost. A: 24 of 75 years left. Basins and C collector: 25 of 75. Pump station structure: none. Easements at direct cost. | ED-07 sec. 3, life counted from the first full year of service (A 2028, others 2029). | \$0.8 million off the cost of A+B1. |
| 22 | Timing | Spending follows the Schedule sheet, A first, for every combination. Benefits and O&amp;M start in 2029. | E-26-31 Schedule; ED-07 sec. 1. I recommend holding A a year, but the base case keeps the estimate schedule so the twelve compare on the same footing. | Holding A a year adds about \$0.2 million. |
| 23 | Traffic during construction | Not counted for A. | The estimate carries traffic control for 9 months and does not say the street will shut. The renewals A replaces would dig the same 2,350 ft in 2031 and 2033. | Worst case, street fully shut in both: \$0.8 million off A+B1. Ranking holds. |
| 24 | Baseline performance | The renewed SG-07 and SG-08 are taken to carry the same flow as the present sewer. | The program renews like for like, same size. A new pipe would be somewhat smoother. No model run covers that. | Not tested. Would lower the benefit of A a little. |
| 25 | Model results | Levels are used as issued. Accuracy is about 0.2 ft. | Hudson Basin memo, sec. 5 and 6. Calibration marks within 0.08 ft in 2021. | If every level were 0.2 ft lower, B1 alone would edge ahead of A+B1 by \$0.1 million. |
| 26 | Check against 2021 | The July 2021 storm (3.78 in.) is compared with the 25-year storm of 2029 (3.70 in.). | Storms sheet; memo, sec. 2. | Method agrees with 99 of 103 property reports. See Record\_2021. |
| 27 | Class 3 cost range | Tested at 30 percent over and 20 percent under. | General estimating practice for this class. The estimate itself gives no range. | A+B1 stays first at both ends, narrowly at the high end. |
| 28 | Things not given a value | Injury and stress, lost business income, mud and odor, lawn and street ponding at Mercer Flats, water quality, wildlife. | ED-07 gives no value and the files give no data. | Would add to benefits. Not claimed. |
| Effects in the last column were read at the rates and costs delivered. They do not update; the Sensitivity sheet does. |   |   |   |   |

**Sheet: Foster\_Items**

| Benefits proposed by K. Foster, 3 December 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One of seven is counted. The test is ED-07 sec. 1: the public as a whole. A gain to one person paid for by another is not a gain to the public. |   |   |   |   |   |   |
| Item | Benefit | What was asked | In or out | Why | Amount | Where |
| 1 | Property values | \$6.9 million once for A with a basin, \$3.1 million for a basin alone | OUT | A dry house sells for more because the buyer expects less flood damage. That damage is already counted, year by year. Adding the price rise counts it twice. | - |   |
| 2 | Retail sales | \$385,000 each time the street closes, at one closure every two years | OUT | Most shoppers buy elsewhere or on another day, so one shop's loss is another's gain. Only lost profit that no one else picks up would count, and no figure is given. The closure rate is also too high: the model has Groesbeck Ave and Visscher St closing about once in seven years (expected closures a … | 0.15 | EAD\_Roads!O15 and O17 |
| 3 | Sales tax on item 2 | 8 percent of item 2 | OUT | A tax moves money from shopper to government. It is also a part of item 2, so it falls with it. | - |   |
| 4 | Construction jobs | 64 job-years at \$81,000 | OUT | Wages are what the works cost, and they are already in the estimate. Counting them as a benefit would cancel a real cost. Nothing in the files shows the workers would otherwise be idle. | - |   |
| 5 | Flood insurance | 70 owners at \$1,150 a year | OUT | Premiums pay for flood losses. The losses avoided are counted in full whoever pays, so the premium saving counts them again. Only the insurers' saved handling cost would be new, and no figure is given. | - |   |
| 6 | Standby pumping | \$36,400 a year, ended by either basin | IN | Real money and crew time that a basin saves, whether or not it floods, and not counted elsewhere. Counted from 2029 for every combination with B1 or B2. Not counted for A, C or A+C. The back-up should go in the grant file: I had only the email. | 909285 | PV\_Main row 28 |
| 7 | State grant | Up to 40 percent of cost | OUT | The grant is paid by state taxpayers, who are part of the public. It changes who pays, not what the works cost or return. It belongs in the finance plan, and it does not change which combination is best. | - |   |
| On the ratio: the email notes that many applications show ratios over 2. The figure this analysis supports for A+B1 is: |   |   |   |   | 1.39 |   |
| Items 1, 2, 3, 4, 5 and 7 are the ones an outside reviewer is most likely to strike, and striking them would cast doubt on the rest. |   |   |   |   |   |   |

**Sheet: Memo\_Trace**

| Every figure in the memo, with the cell it comes from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live value follows the Inputs sheet. "As printed" is what the memo says, at the rates and costs delivered. |   |   |   |   |   |   |
|   |   |   |   |   |   | Helper cells |
| Memo section | Figure | As printed | Live value | Cell | Emergency plus traffic, A+B1, PV | 795366 |
| Recommendation | Project cost of A+B1, still to be spent | \$11.4 million | 11371287 | Results!C13 | 40 percent of A+B1 project cost | 4,548,514.80 |
| Recommendation | O&amp;M a year, A+B1 | \$25,000 | 25000 | PV\_Main!H41 | Design paid to date, A and basin | 660200 |
| Recommendation | Design already paid, left out | \$0.66 million | 660200 | Memo\_Trace!H6 |   |   |
| Recommendation | Sum to raise for A+B1, both built in 2028, with escalation and bond costs | \$12.4 million | 12406916 | Costs!C76 |   |   |
| Recommendation | Present value of benefits | \$15.7 million | 15,667,675.54 | Results!D13 |   |   |
| Recommendation | Present value of costs | \$11.3 million | 11,271,090.88 | Results!E13 |   |   |
| Recommendation | Net present value | \$4.4 million | 4,396,584.66 | Results!F13 |   |   |
| Recommendation | Benefit-cost ratio, rounded down | 1.39 | 1.39 | Results!G13 |   |   |
| Recommendation | Net present value at 5 percent | \$0.16 million | 156297 | Results!K13 |   |   |
| Recommendation | Ratio at 5 percent, rounded down | 1.01 | 1.01 | Results!L13 |   |   |
| Recommendation | Benefits: building damage avoided | \$9.8 million | 9,803,685.49 | Results!C33 |   |   |
| Recommendation | Benefits: renewals avoided | \$4.2 million | 4,159,338.79 | Results!C37 |   |   |
| Recommendation | Benefits: standby pumping | \$0.9 million | 909285 | Results!C36 |   |   |
| Recommendation | Benefits: emergency and traffic costs | \$0.8 million | 795366 | Memo\_Trace!H4 |   |   |
| Table 1 | NONE: project cost | 0.00 | 0 | Results!C8 |   |   |
| Table 1 | NONE: PV benefits | 0.00 | 0 | Results!D8 |   |   |
| Table 1 | NONE: PV costs | 0.00 | 0 | Results!E8 |   |   |
| Table 1 | NONE: net gain | 0.00 | 0 | Results!F8 |   |   |
| Table 1 | NONE: return per \$1 | n/a | n/a | Results!G8 |   |   |
| Table 1 | NONE: net gain at 5% | 0.00 | 0 | Results!K8 |   |   |
| Table 1 | NONE: return per \$1 at 5% | n/a | n/a | Results!L8 |   |   |
| Table 1 | A: project cost | 6.81 | 6807660 | Results!C9 |   |   |
| Table 1 | A: PV benefits | 5.43 | 5,429,221.78 | Results!D9 |   |   |
| Table 1 | A: PV costs | 6.38 | 6,382,902.29 | Results!E9 |   |   |
| Table 1 | A: net gain | -0.95 | -953681 | Results!F9 |   |   |
| Table 1 | A: return per \$1 | 0.85 | 0.85 | Results!G9 |   |   |
| Table 1 | A: net gain at 5% | -1.83 | -1,826,611.50 | Results!K9 |   |   |
| Table 1 | A: return per \$1 at 5% | 0.72 | 0.72 | Results!L9 |   |   |
| Table 1 | B1: project cost | 4.94 | 4938827 | Results!C10 |   |   |
| Table 1 | B1: PV benefits | 7.82 | 7,815,713.02 | Results!D10 |   |   |
| Table 1 | B1: PV costs | 5.23 | 5,226,074.15 | Results!E10 |   |   |
| Table 1 | B1: net gain | 2.59 | 2,589,638.87 | Results!F10 |   |   |
| Table 1 | B1: return per \$1 | 1.49 | 1.49 | Results!G10 |   |   |
| Table 1 | B1: net gain at 5% | -0.05 | -49598.2 | Results!K10 |   |   |
| Table 1 | B1: return per \$1 at 5% | 0.99 | 0.99 | Results!L10 |   |   |
| Table 1 | B2: project cost | 6.18 | 6182147 | Results!C11 |   |   |
| Table 1 | B2: PV benefits | 9.23 | 9,226,065.33 | Results!D11 |   |   |
| Table 1 | B2: PV costs | 7.41 | 7,414,298.89 | Results!E11 |   |   |
| Table 1 | B2: net gain | 1.81 | 1,811,766.44 | Results!F11 |   |   |
| Table 1 | B2: return per \$1 | 1.24 | 1.24 | Results!G11 |   |   |
| Table 1 | B2: net gain at 5% | -1.44 | -1,435,314.78 | Results!K11 |   |   |
| Table 1 | B2: return per \$1 at 5% | 0.81 | 0.81 | Results!L11 |   |   |
| Table 1 | C: project cost | 3.00 | 2996972 | Results!C12 |   |   |
| Table 1 | C: PV benefits | 0.86 | 861988 | Results!D12 |   |   |
| Table 1 | C: PV costs | 4.22 | 4,219,388.42 | Results!E12 |   |   |
| Table 1 | C: net gain | -3.36 | -3,357,400.77 | Results!F12 |   |   |
| Table 1 | C: return per \$1 | 0.20 | 0.2 | Results!G12 |   |   |
| Table 1 | C: net gain at 5% | -3.18 | -3,182,371.79 | Results!K12 |   |   |
| Table 1 | C: return per \$1 at 5% | 0.15 | 0.15 | Results!L12 |   |   |
| Table 1 | A+B1: project cost | 11.37 | 11371287 | Results!C13 |   |   |
| Table 1 | A+B1: PV benefits | 15.67 | 15,667,675.54 | Results!D13 |   |   |
| Table 1 | A+B1: PV costs | 11.27 | 11,271,090.88 | Results!E13 |   |   |
| Table 1 | A+B1: net gain | 4.40 | 4,396,584.66 | Results!F13 |   |   |
| Table 1 | A+B1: return per \$1 | 1.39 | 1.39 | Results!G13 |   |   |
| Table 1 | A+B1: net gain at 5% | 0.16 | 156297 | Results!K13 |   |   |
| Table 1 | A+B1: return per \$1 at 5% | 1.01 | 1.01 | Results!L13 |   |   |

… (93 more rows in the original file)

**Sheet: Sensitivity**

| What would change the answer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net present value of every combination with one thing changed at a time. Formulas, except where the damage itself had to be re-run (see Script\_Runs). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Change | NONE | A | B1 | B2 | C | A+B1 | A+B2 | A+C | B1+C | B2+C | A+B1+C | A+B2+C | Best | A+B1 ahead of next best by |
| 0 | Base case | 0 | -953681 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 4,396,584.66 | 3,854,494.07 | -4,312,128.54 | -753238 | -1,628,903.83 | 1,069,796.93 | 474284 | A+B1 | 542091 |
| 1 | Second discount rate (5 percent) | 0 | -1,826,611.50 | -49598.2 | -1,435,314.78 | -3,182,371.79 | 156297 | -1,117,360.71 | -5,030,342.57 | -3,228,150.70 | -4,684,284.16 | -3,013,871.32 | -4,313,240.37 | A+B1 | 156297 |
| 2 | All construction costs 30 percent higher | 0 | -2,842,321.83 | 1,255,343.83 | 141571 | -4,401,686.79 | 1,275,013.97 | 397023 | -7,245,055.88 | -3,131,819.24 | -4,343,385.65 | -3,096,059.78 | -4,027,473.14 | A+B1 | 19670.1 |
| 3 | The same, with the sewer renewals also 30 percent higher | 0 | -1,594,520.20 | 1,255,343.83 | 141571 | -4,401,686.79 | 2,522,815.60 | 1,644,824.26 | -5,997,254.24 | -3,131,819.24 | -4,343,385.65 | -1,848,258.14 | -2,779,671.50 | A+B1 | 877991 |
| 4 | All construction costs 20 percent lower | 0 | 305414 | 3,479,168.90 | 2,925,230.31 | -2,661,210.09 | 6,477,631.78 | 6,159,475.03 | -2,356,843.65 | 832483 | 180751 | 3,847,034.73 | 3,475,455.96 | A+B1 | 318157 |
| 5 | Groesbeck trunk alone 30 percent higher | 0 | -2,842,321.83 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 2,507,943.34 | 1,965,852.75 | -6,200,769.86 | -753238 | -1,628,903.83 | -818844 | -1,414,356.99 | B1 | -81695.5 |
| 6 | Flood damage avoided 30 percent lower | 0 | -1,334,645.41 | 517710 | -683268 | -3,615,997.07 | 1,216,869.09 | 180938 | -4,951,375.56 | -3,088,120.04 | -4,357,553.42 | -2,377,698.85 | -3,451,025.09 | A+B1 | 699159 |
| 7 | Flood damage avoided 30 percent higher | 0 | -572716 | 4,661,567.31 | 4,306,800.59 | -3,098,804.48 | 7,576,300.23 | 7,528,049.88 | -3,672,881.53 | 1,581,643.68 | 1,099,745.75 | 4,517,292.70 | 4,399,593.74 | A+B1 | 48250.3 |
| 8 | O&amp;M doubled | 0 | -1,041,111.75 | 2,052,561.27 | 1,124,806.73 | -4,101,815.30 | 3,772,075.82 | 3,080,103.11 | -5,143,974.31 | -2,034,730.31 | -3,060,278.08 | -299126 | -1,044,521.16 | A+B1 | 691973 |
| 9 | No credit for the sewer renewals A replaces | 0 | -5,113,019.30 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 237246 | -304845 | -8,471,467.33 | -753238 | -1,628,903.83 | -3,089,541.86 | -3,685,054.46 | B1 | -2,352,392.99 |
| 10 | Land treated as free | 0 | -953681 | 2,830,985.28 | 2,971,786.30 | -3,357,400.77 | 4,637,931.07 | 5,014,513.93 | -4,312,128.54 | -511892 | -468884 | 1,311,143.34 | 1,634,304.18 | A+B2 | -376583 |
| 11 | Standby pumping saving left out | 0 | -953681 | 1,680,354.00 | 902482 | -3,357,400.77 | 3,487,299.79 | 2,945,209.21 | -4,312,128.54 | -1,662,523.04 | -2,538,188.70 | 160512 | -435001 | A+B1 | 542091 |
| 12 | Kenwood Landing left out | 0 | 652238 | 1,123,284.07 | 44444.5 | -3,244,652.55 | 3,793,132.29 | 2,740,637.74 | -2,531,092.40 | -2,175,277.76 | -3,255,181.61 | 534821 | -531372 | A+B1 | 1,052,494.55 |
| 13 | Rainfall stays at 2029 depths | 0 | -1,798,231.82 | 700747 | -270792 | -3,565,181.96 | 1,640,452.47 | 488488 | -5,529,434.23 | -2,900,204.82 | -3,988,343.05 | -1,966,914.47 | -3,080,571.40 | A+B1 | 939705 |
| 14 | Mercer Flats homes as low as listed in rev 4 | 0 | -1,080,050.80 | 2,730,962.18 | 2,190,597.49 | 797892 | 4,469,190.99 | 3,938,104.19 | -183603 | 3,428,592.39 | 2,561,610.75 | 5,219,412.35 | 4,628,741.31 | A+B1+C | -750221 |
| 15 | A held one year, to open with the basin | 0 | -736163 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 4,614,101.69 | 4,072,011.10 | -4,094,611.51 | -753238 | -1,628,903.83 | 1,287,313.96 | 691801 | A+B1 | 542091 |
| 16 | Groesbeck Ave shut to traffic for 9 months, with and without A | 0 | -1,801,681.99 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 3,548,583.18 | 3,006,492.59 | -5,160,130.02 | -753238 | -1,628,903.83 | 221795 | -373717 | A+B1 | 542091 |
| 17 | Storms filled in between the nine modeled | 0 | -925986 | 1,758,248.50 | 893558 | -3,488,998.67 | 2,667,402.27 | 1,986,329.31 | -4,377,173.16 | -1,755,536.23 | -2,612,644.53 | -821937 | -1,491,651.60 | A+B1 | 681073 |
| 18 | All model levels 0.2 ft higher | 0 | 1,273,400.99 | 6,906,063.84 | 6,493,337.15 | -2,997,877.38 | 9,600,286.96 | 9,598,828.63 | -1,515,689.57 | 3,697,644.95 | 3,457,013.44 | 6,630,137.53 | 6,643,540.23 | A+B1 | 1458.33 |
| 19 | All model levels 0.2 ft lower | 0 | -1,814,817.54 | 1,136,038.00 | -210961 | -3,744,033.65 | 1,011,266.28 | 147722 | -5,491,605.06 | -2,645,281.95 | -3,925,000.03 | -2,735,833.06 | -3,627,887.95 | B1 | -124772 |
| 20 | Water must rise above the opening, not just reach it | 0 | -1,221,713.25 | 2,247,037.07 | 1,580,631.73 | -3,368,515.41 | 4,069,046.10 | 3,441,074.06 | -4,489,316.09 | -1,138,164.23 | -1,885,629.39 | 680320 | 48652.4 | A+B1 | 627972 |
| 21 | Mercer Flats offsets at the smallest surveyed value | 0 | -959998 | 2,594,836.83 | 1,819,485.51 | -3,295,874.98 | 4,394,440.47 | 3,851,627.29 | -4,250,662.07 | -691712 | -1,567,351.80 | 1,131,263.52 | 535772 | A+B1 | 542813 |
| Break-even points for the recommendation (one thing at a time) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item | Value | Meaning |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Rise in the Groesbeck trunk cost | 0.287 | Above this, B1 alone is the better choice (renewals held at the program figure) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Rise in all construction costs, A+B1 no better than B1 | 0.3033 | Above this, B1 alone is the better choice |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Rise in all construction costs, A+B1 returns only its cost | 0.4225 | Above this, A+B1 costs more than it returns |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Share of the renewal credit needed to keep A in the program | 0.5656 | If SG-07 and SG-08 could be renewed for less than this share of the program cost, B1 alone is better |   |   |   |   |   |   |   |   |   |   |   |   |
|   | North Lot value at which B2 ties with B1 | 483706 | The lot would have to be worth less than this for the bigger basin to win |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Share of the 41 Mercer Flats homes that would have to be as low as listed for C to pay | 0.816 | Straight-line estimate between the two runs |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Fall in flood damage avoided, A+B1 no better than B1 | 0.4893 | Beyond this, B1 alone is better |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Fall in flood damage avoided, A+B1 returns only its cost | 0.4148 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Discount rate at which A+B1 returns only its cost | 0.051 | Above this, build nothing |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Discount rate below which A+B2 is better | 0.0213 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Discount rate above which B1 alone is better than A+B1 | 0.0534 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sequence**

| Why the Groesbeck trunk must not open before the basin |   |   |   |   |
|---|---|---|---|---|
| The estimate schedule has A in service December 2027 and the basin December 2028. For that year A would run alone. ED-07 counts nothing before 2029, so this is outside the net present values. |   |   |   |   |
| Expected building damage a year, 2029 rainfall, \$ | Today | A alone | A+B1 | A alone less today |
| Groesbeck | 191389 | 11878.9 | 11229.1 | -179510 |
| Visscher | 211430 | 326141 | 117112 | 114710 |
| Mercer Flats | 25229.6 | 25771.4 | 25635.9 | 541.81 |
| Kenwood Landing | 92757.8 | 135065 | 75191.7 | 42306.9 |
| Total | 520807 | 498856 | 229168 | -21951.4 |
| Visscher and Kenwood Landing together | 304188 | 461205 | 192304 | 157017 |
| Buildings with water inside, Visscher and Kenwood Landing | Today | A alone | A+B1 | A alone less today |
| 1-year storm, 2029 | 0 | 0 | 0 | 0 |
| 2-year storm, 2029 | 0 | 0 | 0 | 0 |
| 5-year storm, 2029 | 1 | 10 | 0 | 9 |
| 10-year storm, 2029 | 22 | 37 | 3 | 15 |
| 25-year storm, 2029 | 50 | 57 | 33 | 7 |
| 50-year storm, 2029 | 63 | 81 | 58 | 18 |
| 100-year storm, 2029 | 87 | 96 | 86 | 9 |
| 200-year storm, 2029 | 100 | 102 | 102 | 2 |
| 500-year storm, 2029 | 109 | 112 | 112 | 3 |
| Buildings with water inside, all four areas, 2029 | Today | B1 alone | A+B1 | A+B1 less today |
| 1-year storm, 2029 | 0 | 0 | 0 | 0 |
| 2-year storm, 2029 | 0 | 0 | 0 | 0 |
| 5-year storm, 2029 | 2 | 1 | 0 | -2 |
| 10-year storm, 2029 | 33 | 9 | 4 | -29 |
| 25-year storm, 2029 | 75 | 46 | 37 | -38 |
| 50-year storm, 2029 | 109 | 89 | 67 | -42 |
| 100-year storm, 2029 | 145 | 127 | 105 | -40 |
| 200-year storm, 2029 | 188 | 179 | 145 | -43 |
| 500-year storm, 2029 | 237 | 235 | 196 | -41 |
| Net present value gained by holding A one year | 217517 | Interest saved, plus one more year of pipe life in 2078. No benefit is lost under ED-07, which starts the count in 2029. |   |   |
| Latest year for SG-07 | 2031 | A built in 2028 replaces it three years before its last safe year. |   |   |
| Why not hold A longer? Waiting to 2030 or 2031 would save more interest, but SG-07 is grade 5 with four local collapses repaired since 2017, and Groesbeck would stay unprotected. I did not count on it. |   |   |   |   |

**Sheet: PV\_Main**

| Present values at the main discount rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns are the twelve combinations. Every figure is a formula back to Inputs, Costs and EAD\_Summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discount rate | 0.03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| December 2026 dollars |   | NONE | A | B1 | B2 | C | A+B1 | A+B2 | A+C | B1+C | B2+C | A+B1+C | A+B2+C | How it is worked out |
| Discount factors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sum of factors, 2029 to 2078 | 24.9804 |   |   |   |   |   |   |   |   |   |   |   |   | Turns a level yearly amount into a present value |
| Factor on the 2029 annual value | 15.5197 |   |   |   |   |   |   |   |   |   |   |   |   | Straight line between 2029 and 2078, part 1 |
| Factor on the 2078 annual value | 9.4607 |   |   |   |   |   |   |   |   |   |   |   |   | Straight line between 2029 and 2078, part 2 |
| Factor, 2027 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, 2028 | 0.9709 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, 2029 | 0.9426 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, year the land is committed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, first equipment replacement | 0.5375 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, second equipment replacement | 0.2976 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, SG-07 renewal | 0.8885 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, SG-08 renewal | 0.8375 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, 2078 | 0.2215 |   |   |   |   |   |   |   |   |   |   |   |   | Applied to residual values |
| Benefits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building damage avoided, 2029, a year |   | 0 | 21951.4 | 185096 | 230598 | 21791 | 291639 | 330482 | 37689.2 | 205605 | 246694 | 312022 | 352174 | Build nothing less this combination. A minus sign means more flooding than today |
| Building damage avoided, 2078, a year |   | 0 | 102254 | 364874 | 428431 | 39284.4 | 557841 | 656791 | 151049 | 410000 | 471133 | 605728 | 696540 |   |
| PV building damage avoided |   | 0 | 1,308,072.32 | 6,324,583.56 | 7,632,052.21 | 709846 | 9,803,685.49 | 11,342,663.27 | 2,013,945.16 | 7,069,800.86 | 8,285,852.85 | 10,573,067.86 | 12,055,372.31 |   |
| Emergency cost avoided, 2029, a year |   | 0 | -3156.65 | 14135.4 | 17339.5 | 2753.9 | 20403.8 | 22837.6 | -995.55 | 16739.5 | 19688.3 | 22877 | 25535 | Build nothing less this combination. A minus sign means more flooding than today |
| Emergency cost avoided, 2078, a year |   | 0 | 1758.5 | 29955.7 | 34855.3 | 4970.2 | 39477.2 | 46473.5 | 8010.45 | 35403.6 | 40047.8 | 45225.4 | 51258.4 |   |
| PV emergency cost avoided |   | 0 | -32353.6 | 502778 | 598858 | 89761.1 | 690142 | 794103 | 60333.7 | 594733 | 684437 | 782906 | 881234 |   |
| Traffic cost avoided, 2029, a year |   | 0 | -1768.15 | 1627.82 | 1627.82 | 1643.97 | 1921.15 | 2127.02 | -124.18 | 3271.79 | 3271.79 | 3565.11 | 3770.99 | Build nothing less this combination. A minus sign means more flooding than today |
| Traffic cost avoided, 2078, a year |   | 0 | 2283.7 | 5687.1 | 6406.22 | 3896.81 | 7970.8 | 7970.8 | 6180.51 | 7148.4 | 7867.52 | 8493.01 | 9432.1 |   |
| PV traffic cost avoided |   | 0 | -5835.74 | 79067 | 85870.4 | 62380.3 | 105225 | 108420 | 56544.6 | 118406 | 125209 | 135679 | 147759 |   |
| PV standby pumping saved |   | 0 | 0 | 909285 | 909285 | 0 | 909285 | 909285 | 0 | 909285 | 909285 | 909285 | 909285 | Only where a basin is built |
| PV sewer renewals no longer needed (SG-07, SG-08), net of their residual |   | 0 | 4,159,338.79 | 0 | 0 | 0 | 4,159,338.79 | 4,159,338.79 | 4,159,338.79 | 0 | 0 | 4,159,338.79 | 4,159,338.79 | The renewed pipes would also have had life left in 2078, so that value is taken off |
| PRESENT VALUE OF BENEFITS |   | 0 | 5,429,221.78 | 7,815,713.02 | 9,226,065.33 | 861988 | 15,667,675.54 | 17,313,809.69 | 6,290,162.17 | 8,692,224.39 | 10,004,783.47 | 16,560,276.23 | 18,152,988.36 |   |
| Costs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project cost, A, not discounted |   | 0 | 6807660 | 0 | 0 | 0 | 6807660 | 6807660 | 6807660 | 0 | 0 | 6807660 | 6807660 |   |
| Project cost, B1, not discounted |   | 0 | 0 | 4938827 | 0 | 0 | 4563627 | 0 | 0 | 4938827 | 0 | 4563627 | 0 | Less one JC-2 chamber where A is also built |
| Project cost, B2, not discounted |   | 0 | 0 | 0 | 6182147 | 0 | 0 | 5806947 | 0 | 0 | 6182147 | 0 | 5806947 | Less one JC-2 chamber where A is also built |
| Project cost, C, not discounted |   | 0 | 0 | 0 | 0 | 2996972 | 0 | 0 | 2996972 | 2996972 | 2996972 | 2996972 | 2996972 |   |
| Project cost, total, not discounted |   | 0 | 6807660 | 4938827 | 6182147 | 2996972 | 11371287 | 12614607 | 9804632 | 7935799 | 9179119 | 14368259 | 15611579 | December 2026 dollars still to be spent |
| PV project cost, A |   | 0 | 6,777,917.80 | 0 | 0 | 0 | 6,777,917.80 | 6,777,917.80 | 6,777,917.80 | 0 | 0 | 6,777,917.80 | 6,777,917.80 |   |
| PV project cost, B1 |   | 0 | 0 | 4,812,239.59 | 0 | 0 | 4,446,656.37 | 0 | 0 | 4,812,239.59 | 0 | 4,446,656.37 | 0 |   |
| PV project cost, B2 |   | 0 | 0 | 0 | 6,023,691.97 | 0 | 0 | 5,658,108.75 | 0 | 0 | 6,023,691.97 | 0 | 5,658,108.75 |   |
| PV project cost, C |   | 0 | 0 | 0 | 0 | 2,918,410.60 | 0 | 0 | 2,918,410.60 | 2,918,410.60 | 2,918,410.60 | 2,918,410.60 | 2,918,410.60 |   |
| O&amp;M, a year |   | 0 | 3500 | 21500 | 27500 | 29800 | 25000 | 31000 | 33300 | 51300 | 57300 | 54800 | 60800 |   |
| PV O&amp;M |   | 0 | 87431.2 | 537078 | 686960 | 744415 | 624509 | 774391 | 831846 | 1,281,492.13 | 1,431,374.25 | 1,368,923.37 | 1,518,805.49 |   |
| Pump station equipment, cost of one set |   | 0 | 0 | 0 | 0 | 889237 | 0 | 0 | 889237 | 889237 | 889237 | 889237 | 889237 | Direct cost share of pumps, controls and electrical, with the same on-costs |
| PV equipment replacements |   | 0 | 0 | 0 | 0 | 742671 | 0 | 0 | 742671 | 742671 | 742671 | 742671 | 742671 | Years on Inputs row 37 |
| Land given up, market value |   | 0 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 310000 | 1490000 | The Board owns the lots, but using them means not selling them |
| PV land given up |   | 0 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 310000 | 1490000 |   |
| Residual values at the end of 2078 (taken off costs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual, A |   | 0 | 2,178,451.20 | 0 | 0 | 0 | 2,178,451.20 | 2,178,451.20 | 2,178,451.20 | 0 | 0 | 2,178,451.20 | 2,178,451.20 | Constant-dollar cost x share of life left |
| Residual, B1 |   | 0 | 0 | 1,646,275.67 | 0 | 0 | 1521209 | 0 | 0 | 1,646,275.67 | 0 | 1521209 | 0 | Sewers and earthwork each on their own life |
| Residual, B2 |   | 0 | 0 | 0 | 2,060,715.67 | 0 | 0 | 1935649 | 0 | 0 | 2,060,715.67 | 0 | 1935649 | Sewers and earthwork each on their own life |
| Residual, C: collector, structure and last equipment set |   | 0 | 0 | 0 | 0 | 813354 | 0 | 0 | 813354 | 813354 | 813354 | 813354 | 813354 |   |
| Residual, land and easements (do not depreciate) |   | 0 | 0 | 310000 | 1490000 | 27000 | 310000 | 1490000 | 27000 | 337000 | 1517000 | 337000 | 1517000 | Easements at direct cost |
| PV residual values |   | 0 | 482447 | 433243 | 786353 | 186107 | 887992 | 1,241,101.88 | 668554 | 619350 | 972460 | 1,074,099.49 | 1,427,209.25 |   |
| PRESENT VALUE OF COSTS |   | 0 | 6,382,902.29 | 5,226,074.15 | 7,414,298.89 | 4,219,388.42 | 11,271,090.88 | 13,459,315.62 | 10,602,290.71 | 9,445,462.57 | 11,633,687.31 | 15,490,479.30 | 17,678,704.04 |   |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NET PRESENT VALUE |   | 0 | -953681 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 4,396,584.66 | 3,854,494.07 | -4,312,128.54 | -753238 | -1,628,903.83 | 1,069,796.93 | 474284 |   |
| Benefit-cost ratio, unrounded |   | n/a | 0.8506 | 1.4955 | 1.2444 | 0.2043 | 1.3901 | 1.2864 | 0.5933 | 0.9203 | 0.86 | 1.0691 | 1.0268 |   |
| BENEFIT-COST RATIO, rounded down |   | n/a | 0.85 | 1.49 | 1.24 | 0.2 | 1.39 | 1.28 | 0.59 | 0.92 | 0.85 | 1.06 | 1.02 | ED-07 sec. 5: do not round ratios up |
| Ratio if avoided renewals are taken off cost instead of added to benefits |   | n/a | 0.57 | 1.49 | 1.24 | 0.2 | 1.61 | 1.41 | 0.33 | 0.92 | 0.85 | 1.09 | 1.03 | For reviewers who use that convention. Net present value is the same either way |
| Rank by net present value |   | 7 | 9 | 3 | 4 | 11 | 1 | 2 | 12 | 8 | 10 | 5 | 6 |   |

**Sheet: PV\_Second**

| Present values at the second discount rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns are the twelve combinations. Every figure is a formula back to Inputs, Costs and EAD\_Summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discount rate | 0.05 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| December 2026 dollars |   | NONE | A | B1 | B2 | C | A+B1 | A+B2 | A+C | B1+C | B2+C | A+B1+C | A+B2+C | How it is worked out |
| Discount factors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sum of factors, 2029 to 2078 | 17.3866 |   |   |   |   |   |   |   |   |   |   |   |   | Turns a level yearly amount into a present value |
| Factor on the 2029 annual value | 11.9849 |   |   |   |   |   |   |   |   |   |   |   |   | Straight line between 2029 and 2078, part 1 |
| Factor on the 2078 annual value | 5.4016 |   |   |   |   |   |   |   |   |   |   |   |   | Straight line between 2029 and 2078, part 2 |
| Factor, 2027 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, 2028 | 0.9524 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, 2029 | 0.907 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, year the land is committed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, first equipment replacement | 0.3589 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, second equipment replacement | 0.1353 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, SG-07 renewal | 0.8227 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, SG-08 renewal | 0.7462 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor, 2078 | 0.0831 |   |   |   |   |   |   |   |   |   |   |   |   | Applied to residual values |
| Benefits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building damage avoided, 2029, a year |   | 0 | 21951.4 | 185096 | 230598 | 21791 | 291639 | 330482 | 37689.2 | 205605 | 246694 | 312022 | 352174 | Build nothing less this combination. A minus sign means more flooding than today |
| Building damage avoided, 2078, a year |   | 0 | 102254 | 364874 | 428431 | 39284.4 | 557841 | 656791 | 151049 | 410000 | 471133 | 605728 | 696540 |   |
| PV building damage avoided |   | 0 | 815428 | 4,189,286.24 | 5,077,936.82 | 473364 | 6,508,531.22 | 7,508,564.26 | 1,267,613.81 | 4,678,840.97 | 5,501,512.50 | 7,011,490.05 | 7,983,254.94 |   |
| Emergency cost avoided, 2029, a year |   | 0 | -3156.65 | 14135.4 | 17339.5 | 2753.9 | 20403.8 | 22837.6 | -995.55 | 16739.5 | 19688.3 | 22877 | 25535 | Build nothing less this combination. A minus sign means more flooding than today |
| Emergency cost avoided, 2078, a year |   | 0 | 1758.5 | 29955.7 | 34855.3 | 4970.2 | 39477.2 | 46473.5 | 8010.45 | 35403.6 | 40047.8 | 45225.4 | 51258.4 |   |
| PV emergency cost avoided |   | 0 | -28333.5 | 331222 | 396089 | 59852.6 | 457781 | 524741 | 31338 | 391859 | 452288 | 518471 | 582915 |   |
| Traffic cost avoided, 2029, a year |   | 0 | -1768.15 | 1627.82 | 1627.82 | 1643.97 | 1921.15 | 2127.02 | -124.18 | 3271.79 | 3271.79 | 3565.11 | 3770.99 | Build nothing less this combination. A minus sign means more flooding than today |
| Traffic cost avoided, 2078, a year |   | 0 | 2283.7 | 5687.1 | 6406.22 | 3896.81 | 7970.8 | 7970.8 | 6180.51 | 7148.4 | 7867.52 | 8493.01 | 9432.1 |   |
| PV traffic cost avoided |   | 0 | -8855.41 | 50229 | 54113.5 | 40752.1 | 66080.3 | 68547.7 | 31896.6 | 77825.4 | 81709.8 | 88603.9 | 96144 |   |
| PV standby pumping saved |   | 0 | 0 | 632872 | 632872 | 0 | 632872 | 632872 | 0 | 632872 | 632872 | 632872 | 632872 | Only where a basin is built |
| PV sewer renewals no longer needed (SG-07, SG-08), net of their residual |   | 0 | 4,034,113.84 | 0 | 0 | 0 | 4,034,113.84 | 4,034,113.84 | 4,034,113.84 | 0 | 0 | 4,034,113.84 | 4,034,113.84 | The renewed pipes would also have had life left in 2078, so that value is taken off |
| PRESENT VALUE OF BENEFITS |   | 0 | 4,812,352.52 | 5,203,609.27 | 6,161,011.12 | 573969 | 11,699,378.15 | 12,768,838.82 | 5,364,962.31 | 5,781,397.62 | 6,668,382.60 | 12,285,550.62 | 13,329,300.02 |   |
| Costs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project cost, A, not discounted |   | 0 | 6807660 | 0 | 0 | 0 | 6807660 | 6807660 | 6807660 | 0 | 0 | 6807660 | 6807660 |   |
| Project cost, B1, not discounted |   | 0 | 0 | 4938827 | 0 | 0 | 4563627 | 0 | 0 | 4938827 | 0 | 4563627 | 0 | Less one JC-2 chamber where A is also built |
| Project cost, B2, not discounted |   | 0 | 0 | 0 | 6182147 | 0 | 0 | 5806947 | 0 | 0 | 6182147 | 0 | 5806947 | Less one JC-2 chamber where A is also built |
| Project cost, C, not discounted |   | 0 | 0 | 0 | 0 | 2996972 | 0 | 0 | 2996972 | 2996972 | 2996972 | 2996972 | 2996972 |   |
| Project cost, total, not discounted |   | 0 | 6807660 | 4938827 | 6182147 | 2996972 | 11371287 | 12614607 | 9804632 | 7935799 | 9179119 | 14368259 | 15611579 | December 2026 dollars still to be spent |
| PV project cost, A |   | 0 | 6,759,033.86 | 0 | 0 | 0 | 6,759,033.86 | 6,759,033.86 | 6,759,033.86 | 0 | 0 | 6,759,033.86 | 6,759,033.86 |   |
| PV project cost, B1 |   | 0 | 0 | 4,731,866.63 | 0 | 0 | 4,372,389.30 | 0 | 0 | 4,731,866.63 | 0 | 4,372,389.30 | 0 |   |
| PV project cost, B2 |   | 0 | 0 | 0 | 5,923,085.60 | 0 | 0 | 5,563,608.27 | 0 | 0 | 5,923,085.60 | 0 | 5,563,608.27 |   |
| PV project cost, C |   | 0 | 0 | 0 | 0 | 2,868,530.34 | 0 | 0 | 2,868,530.34 | 2,868,530.34 | 2,868,530.34 | 2,868,530.34 | 2,868,530.34 |   |
| O&amp;M, a year |   | 0 | 3500 | 21500 | 27500 | 29800 | 25000 | 31000 | 33300 | 51300 | 57300 | 54800 | 60800 |   |
| PV O&amp;M |   | 0 | 60853.1 | 373812 | 478131 | 518121 | 434665 | 538984 | 578974 | 891932 | 996252 | 952785 | 1,057,105.02 |   |
| Pump station equipment, cost of one set |   | 0 | 0 | 0 | 0 | 889237 | 0 | 0 | 889237 | 889237 | 889237 | 889237 | 889237 | Direct cost share of pumps, controls and electrical, with the same on-costs |
| PV equipment replacements |   | 0 | 0 | 0 | 0 | 439482 | 0 | 0 | 439482 | 439482 | 439482 | 439482 | 439482 | Years on Inputs row 37 |
| Land given up, market value |   | 0 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 310000 | 1490000 | The Board owns the lots, but using them means not selling them |
| PV land given up |   | 0 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 0 | 310000 | 1490000 | 310000 | 1490000 |   |
| Residual values at the end of 2078 (taken off costs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual, A |   | 0 | 2,178,451.20 | 0 | 0 | 0 | 2,178,451.20 | 2,178,451.20 | 2,178,451.20 | 0 | 0 | 2,178,451.20 | 2,178,451.20 | Constant-dollar cost x share of life left |
| Residual, B1 |   | 0 | 0 | 1,646,275.67 | 0 | 0 | 1521209 | 0 | 0 | 1,646,275.67 | 0 | 1521209 | 0 | Sewers and earthwork each on their own life |
| Residual, B2 |   | 0 | 0 | 0 | 2,060,715.67 | 0 | 0 | 1935649 | 0 | 0 | 2,060,715.67 | 0 | 1935649 | Sewers and earthwork each on their own life |
| Residual, C: collector, structure and last equipment set |   | 0 | 0 | 0 | 0 | 813354 | 0 | 0 | 813354 | 813354 | 813354 | 813354 | 813354 |   |
| Residual, land and easements (do not depreciate) |   | 0 | 0 | 310000 | 1490000 | 27000 | 310000 | 1490000 | 27000 | 337000 | 1517000 | 337000 | 1517000 | Easements at direct cost |
| PV residual values |   | 0 | 180923 | 162471 | 294891 | 69792.3 | 333007 | 465427 | 250715 | 232263 | 364683 | 402799 | 535219 |   |
| PRESENT VALUE OF COSTS |   | 0 | 6,638,964.02 | 5,253,207.46 | 7,596,325.90 | 3,756,340.86 | 11,543,081.08 | 13,886,199.52 | 10,395,304.89 | 9,009,548.32 | 11,352,666.76 | 15,299,421.94 | 17,642,540.38 |   |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NET PRESENT VALUE |   | 0 | -1,826,611.50 | -49598.2 | -1,435,314.78 | -3,182,371.79 | 156297 | -1,117,360.71 | -5,030,342.57 | -3,228,150.70 | -4,684,284.16 | -3,013,871.32 | -4,313,240.37 |   |
| Benefit-cost ratio, unrounded |   | n/a | 0.7249 | 0.9906 | 0.8111 | 0.1528 | 1.0135 | 0.9195 | 0.5161 | 0.6417 | 0.5874 | 0.803 | 0.7555 |   |
| BENEFIT-COST RATIO, rounded down |   | n/a | 0.72 | 0.99 | 0.81 | 0.15 | 1.01 | 0.91 | 0.51 | 0.64 | 0.58 | 0.8 | 0.75 | ED-07 sec. 5: do not round ratios up |
| Ratio if avoided renewals are taken off cost instead of added to benefits |   | n/a | 0.29 | 0.99 | 0.81 | 0.15 | 1.02 | 0.88 | 0.2 | 0.64 | 0.58 | 0.73 | 0.68 | For reviewers who use that convention. Net present value is the same either way |
| Rank by net present value |   | 2 | 6 | 3 | 5 | 8 | 1 | 4 | 12 | 9 | 11 | 7 | 10 |   |

**Sheet: Annual**

| Net benefit year by year, not discounted, December 2026 dollars |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| An independent route to the same answer: each year is built up, then discounted. Also used for the rates of return and the rate sweep below. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | NONE | A | B1 | B2 | C | A+B1 | A+B2 | A+C | B1+C | B2+C | A+B1+C | A+B2+C |   |
| 2027 | 0 | -5786511 | -902659 | -2,231,857.64 | -299697 | -6,644,146.24 | -7,973,344.64 | -6,086,208.20 | -1,202,356.44 | -2,531,554.84 | -6,943,843.44 | -8,273,041.84 |   |
| 2028 | 0 | -1021149 | -4,346,167.76 | -5,440,289.36 | -2,697,274.80 | -5,037,140.76 | -6,131,262.36 | -3,718,423.80 | -7,043,442.56 | -8,137,564.16 | -7,734,415.56 | -8,828,537.16 |   |
| 2029 | 0 | 13526.6 | 215759 | 258465 | -3611.16 | 325364 | 360847 | 3269.45 | 210716 | 248754 | 320064 | 357080 |   |
| 2030 | 0 | 15348.5 | 219834 | 262957 | -3162.94 | 331309 | 368108 | 5895.37 | 215348 | 253844 | 326614 | 364749 |   |
| 2031 | 0 | 3,042,415.80 | 223909 | 267450 | -2714.73 | 3,362,499.83 | 3,400,614.03 | 3,033,766.77 | 219979 | 258934 | 3,358,410.45 | 3,397,662.40 |   |
| 2032 | 0 | 18992.1 | 227983 | 271942 | -2266.51 | 343200 | 382630 | 11147.2 | 224610 | 264023 | 339716 | 380085 |   |
| 2033 | 0 | 2,319,619.87 | 232058 | 276435 | -1818.29 | 2,647,951.06 | 2,688,696.45 | 2,312,579.03 | 229242 | 269113 | 2,645,072.19 | 2,686,559.58 |   |
| 2034 | 0 | 22635.8 | 236132 | 280927 | -1370.08 | 355091 | 397152 | 16399 | 233873 | 274203 | 352817 | 395422 |   |
| 2035 | 0 | 24457.6 | 240207 | 285419 | -921.861 | 361036 | 404413 | 19025 | 238504 | 279292 | 359368 | 403090 |   |
| 2036 | 0 | 26279.5 | 244282 | 289912 | -473.644 | 366981 | 411674 | 21650.9 | 243136 | 284382 | 365918 | 410759 |   |
| 2037 | 0 | 28101.3 | 248356 | 294404 | -25.4279 | 372927 | 418935 | 24276.8 | 247767 | 289472 | 372469 | 418427 |   |
| 2038 | 0 | 29923.1 | 252431 | 298897 | 422.789 | 378872 | 426196 | 26902.7 | 252398 | 294561 | 379020 | 426096 |   |
| 2039 | 0 | 31744.9 | 256506 | 303389 | 871.005 | 384818 | 433457 | 29528.6 | 257030 | 299651 | 385570 | 433764 |   |
| 2040 | 0 | 33566.8 | 260580 | 307881 | 1319.22 | 390763 | 440718 | 32154.6 | 261661 | 304741 | 392121 | 441432 |   |
| 2041 | 0 | 35388.6 | 264655 | 312374 | 1767.44 | 396708 | 447979 | 34780.5 | 266292 | 309830 | 398672 | 449101 |   |
| 2042 | 0 | 37210.4 | 268730 | 316866 | 2215.66 | 402654 | 455240 | 37406.4 | 270924 | 314920 | 405222 | 456769 |   |
| 2043 | 0 | 39032.3 | 272804 | 321359 | 2663.87 | 408599 | 462501 | 40032.3 | 275555 | 320010 | 411773 | 464437 |   |
| 2044 | 0 | 40854.1 | 276879 | 325851 | 3112.09 | 414545 | 469762 | 42658.2 | 280186 | 325099 | 418324 | 472106 |   |
| 2045 | 0 | 42675.9 | 280953 | 330343 | 3560.31 | 420490 | 477023 | 45284.2 | 284818 | 330189 | 424874 | 479774 |   |
| 2046 | 0 | 44497.8 | 285028 | 334836 | 4008.52 | 426435 | 484284 | 47910.1 | 289449 | 335279 | 431425 | 487443 |   |
| 2047 | 0 | 46319.6 | 289103 | 339328 | 4456.74 | 432381 | 491545 | 50536 | 294080 | 340369 | 437976 | 495111 |   |
| 2048 | 0 | 48141.4 | 293177 | 343821 | -884332 | 438326 | 498806 | -836075 | -590525 | -543779 | -444711 | -386458 |   |
| 2049 | 0 | 49963.2 | 297252 | 348313 | 5353.17 | 444272 | 506067 | 55787.8 | 303343 | 350548 | 451077 | 510448 |   |
| 2050 | 0 | 51785.1 | 301327 | 352806 | 5801.39 | 450217 | 513328 | 58413.8 | 307974 | 355638 | 457628 | 518116 |   |
| 2051 | 0 | 53606.9 | 305401 | 357298 | 6249.6 | 456163 | 520589 | 61039.7 | 312606 | 360727 | 464178 | 525785 |   |
| 2052 | 0 | 55428.7 | 309476 | 361790 | 6697.82 | 462108 | 527850 | 63665.6 | 317237 | 365817 | 470729 | 533453 |   |
| 2053 | 0 | 57250.6 | 313551 | 366283 | 7146.04 | 468053 | 535111 | 66291.5 | 321868 | 370907 | 477280 | 541121 |   |
| 2054 | 0 | 59072.4 | 317625 | 370775 | 7594.25 | 473999 | 542372 | 68917.4 | 326500 | 375996 | 483830 | 548790 |   |
| 2055 | 0 | 60894.2 | 321700 | 375268 | 8042.47 | 479944 | 549633 | 71543.4 | 331131 | 381086 | 490381 | 556458 |   |
| 2056 | 0 | 62716 | 325774 | 379760 | 8490.69 | 485890 | 556894 | 74169.3 | 335763 | 386176 | 496932 | 564126 |   |
| 2057 | 0 | 64537.9 | 329849 | 384252 | 8938.9 | 491835 | 564155 | 76795.2 | 340394 | 391265 | 503482 | 571795 |   |
| 2058 | 0 | 66359.7 | 333924 | 388745 | 9387.12 | 497780 | 571416 | 79421.1 | 345025 | 396355 | 510033 | 579463 |   |
| 2059 | 0 | 68181.5 | 337998 | 393237 | 9835.34 | 503726 | 578677 | 82047 | 349657 | 401445 | 516584 | 587132 |   |
| 2060 | 0 | 70003.4 | 342073 | 397730 | 10283.6 | 509671 | 585938 | 84672.9 | 354288 | 406534 | 523134 | 594800 |   |
| 2061 | 0 | 71825.2 | 346148 | 402222 | 10731.8 | 515617 | 593199 | 87298.9 | 358919 | 411624 | 529685 | 602468 |   |
| 2062 | 0 | 73647 | 350222 | 406714 | 11180 | 521562 | 600460 | 89924.8 | 363551 | 416714 | 536236 | 610137 |   |
| 2063 | 0 | 75468.9 | 354297 | 411207 | 11628.2 | 527507 | 607721 | 92550.7 | 368182 | 421803 | 542786 | 617805 |   |
| 2064 | 0 | 77290.7 | 358372 | 415699 | 12076.4 | 533453 | 614982 | 95176.6 | 372813 | 426893 | 549337 | 625474 |   |
| 2065 | 0 | 79112.5 | 362446 | 420192 | 12524.6 | 539398 | 622243 | 97802.5 | 377445 | 431983 | 555888 | 633142 |   |
| 2066 | 0 | 80934.3 | 366521 | 424684 | 12972.9 | 545344 | 629504 | 100428 | 382076 | 437072 | 562438 | 640810 |   |
| 2067 | 0 | 82756.2 | 370595 | 429176 | 13421.1 | 551289 | 636765 | 103054 | 386707 | 442162 | 568989 | 648479 |   |
| 2068 | 0 | 84578 | 374670 | 433669 | -875368 | 557234 | 644026 | -783557 | -497899 | -441985 | -313698 | -233090 |   |
| 2069 | 0 | 86399.8 | 378745 | 438161 | 14317.5 | 563180 | 651287 | 108306 | 395970 | 452342 | 582090 | 663815 |   |
| 2070 | 0 | 88221.7 | 382819 | 442654 | 14765.7 | 569125 | 658548 | 110932 | 400601 | 457431 | 588641 | 671484 |   |
| 2071 | 0 | 90043.5 | 386894 | 447146 | 15213.9 | 575071 | 665809 | 113558 | 405233 | 462521 | 595191 | 679152 |   |
| 2072 | 0 | 91865.3 | 390969 | 451638 | 15662.2 | 581016 | 673070 | 116184 | 409864 | 467611 | 601742 | 686821 |   |
| 2073 | 0 | 93687.2 | 395043 | 456131 | 16110.4 | 586962 | 680331 | 118810 | 414495 | 472700 | 608293 | 694489 |   |
| 2074 | 0 | 95509 | 399118 | 460623 | 16558.6 | 592907 | 687592 | 121436 | 419127 | 477790 | 614843 | 702157 |   |
| 2075 | 0 | 97330.8 | 403193 | 465116 | 17006.8 | 598852 | 694853 | 124062 | 423758 | 482880 | 621394 | 709826 |   |
| 2076 | 0 | 99152.6 | 407267 | 469608 | 17455 | 604798 | 702114 | 126688 | 428389 | 487969 | 627945 | 717494 |   |
| 2077 | 0 | 100974 | 411342 | 474100 | 17903.2 | 610743 | 709375 | 129314 | 433021 | 493059 | 634495 | 725162 |   |
| 2078 | 0 | 232300 | 2,371,692.12 | 4,029,308.53 | 858705 | 2,577,401.45 | 4,271,788.54 | 1,101,796.91 | 3,234,281.30 | 4,889,217.86 | 3,442,112.53 | 5,128,337.26 |   |
| Net present value, main rate | 0 | -953681 | 2,589,638.87 | 1,811,766.44 | -3,357,400.77 | 4,396,584.66 | 3,854,494.07 | -4,312,128.54 | -753238 | -1,628,903.83 | 1,069,796.93 | 474284 |   |
| Difference from PV\_Main (should be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Discount rate at which it breaks even | n/a | 0.0154 | 0.0495 | 0.0395 | none | 0.051 | 0.0443 | -0.0112 | 0.026 | 0.0233 | 0.0342 | 0.0315 |   |
| Net present value at other discount rates |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate | NONE | A | B1 | B2 | C | A+B1 | A+B2 | A+C | B1+C | B2+C | A+B1+C | A+B2+C | Best |

… (68 more rows in the original file)

**Sheet: Costs**

| Component costs, rebuilt from estimate E-26-31 (20 November 2026) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item quantities and prices are copied from the estimate. Lines 1 to 4 are counted. Lines 5 to 7 are shown and left out, with the reason. Change costs on the Inputs sheet, not here. |   |   |   |   |   |   |   |
| Item | Description | Quantity | Unit | Unit price | Amount | Asset class | Component |
| A-01 | Mobilization, bonds and insurance | 1 | LS | 205000 | 205000 | Storm sewer | A |
| A-02 | Maintenance and protection of traffic, 9 months | 9 | MO | 24500 | 220500 | Storm sewer | A |
| A-03 | Remove existing 48-in brick trunk, Winne St to JC-2 | 2350 | LF | 142 | 333700 | Storm sewer | A |
| A-04 | 72-in RCP Class IV, furnish and install in same trench | 2350 | LF | 796 | 1870600 | Storm sewer | A |
| A-05 | Trench excavation, shoring and dewatering | 16400 | CY | 37.5 | 615000 | Storm sewer | A |
| A-06 | Manholes, 8-ft dia. precast | 9 | EA | 23800 | 214200 | Storm sewer | A |
| A-07 | Junction chamber JC-2, Groesbeck Ave at Visscher St | 1 | EA | 268000 | 268000 | Storm sewer | A |
| A-08 | Reconnect laterals and catch basins | 64 | EA | 3150 | 201600 | Storm sewer | A |
| A-09 | Water, gas and telecom relocations | 1 | LS | 241000 | 241000 | Storm sewer | A |
| A-10 | Pavement, curb and sidewalk restoration | 7900 | SY | 67 | 529300 | Storm sewer | A |
| A-11 | Temporary bypass of storm flow | 1 | LS | 118000 | 118000 | Storm sewer | A |
| B1-01 | Mobilization, bonds and insurance | 1 | LS | 158000 | 158000 | Detention basin | B1 |
| B1-02 | Clearing, erosion and sediment control | 4.1 | AC | 14200 | 58220 | Detention basin | B1 |
| B1-03 | Excavation, haul and disposal (14 ac-ft) | 31800 | CY | 36.4 | 1157520 | Detention basin | B1 |
| B1-04 | Contaminated fill, allowance | 2100 | TON | 88 | 184800 | Detention basin | B1 |
| B1-05 | Diversion weir and 60-in inlet sewer | 310 | LF | 1240 | 384400 | Storm sewer | B1 |
| B1-06 | Junction chamber JC-2, Groesbeck Ave at Visscher St | 1 | EA | 268000 | 268000 | Storm sewer | B1 |
| B1-07 | Outlet structure and 30-in return sewer | 1 | LS | 347000 | 347000 | Storm sewer | B1 |
| B1-08 | Underdrain and forebay | 1 | LS | 212000 | 212000 | Detention basin | B1 |
| B1-09 | Retaining wall, Park Ter side | 410 | LF | 865 | 354650 | Detention basin | B1 |
| B1-10 | Fence, access drive, planting | 1 | LS | 176000 | 176000 | Detention basin | B1 |
| B1-11 | Site: South Lot, owned by the Board | 0 | LS | 0 | 0 | Land | B1 |
| B2-01 | Mobilization, bonds and insurance | 1 | LS | 196000 | 196000 | Detention basin | B2 |
| B2-02 | Clearing, erosion and sediment control | 9.1 | AC | 14200 | 129220 | Detention basin | B2 |
| B2-03 | Excavation, haul and disposal (21 ac-ft) | 47200 | CY | 35.1 | 1656720 | Detention basin | B2 |
| B2-04 | Contaminated fill, allowance | 3300 | TON | 88 | 290400 | Detention basin | B2 |
| B2-05 | Diversion weir and 60-in inlet sewer | 310 | LF | 1240 | 384400 | Storm sewer | B2 |
| B2-06 | Junction chamber JC-2, Groesbeck Ave at Visscher St | 1 | EA | 268000 | 268000 | Storm sewer | B2 |
| B2-07 | Outlet structure and 30-in return sewer | 1 | LS | 371000 | 371000 | Storm sewer | B2 |
| B2-08 | Underdrain and forebays | 1 | LS | 268000 | 268000 | Detention basin | B2 |
| B2-09 | Retaining wall, Park Ter side | 410 | LF | 865 | 354650 | Detention basin | B2 |
| B2-10 | Fence, access drive, planting | 1 | LS | 236000 | 236000 | Detention basin | B2 |
| B2-11 | Site: South Lot and North Lot, owned by the Board | 0 | LS | 0 | 0 | Land | B2 |
| C-01 | Mobilization, bonds and insurance | 1 | LS | 94000 | 94000 | Pump station structure | C |
| C-02 | Wet well and valve vault, precast | 1 | LS | 418000 | 418000 | Pump station structure | C |
| C-03 | Axial-flow pumps, 3 at 12 cfs, with controls | 1 | LS | 372000 | 372000 | Mechanical/electrical | C |
| C-04 | Standby generator, switchgear, electric service | 1 | LS | 214000 | 214000 | Mechanical/electrical | C |
| C-05 | 48-in collector, Alder Dr and Basswood Dr | 940 | LF | 612 | 575280 | Storm sewer | C |
| C-06 | Flap gate and discharge headwall | 1 | LS | 121000 | 121000 | Pump station structure | C |
| C-07 | Pavement and lawn restoration | 2650 | SY | 58 | 153700 | Storm sewer | C |
| C-08 | Permanent easements, two parcels | 1 | LS | 27000 | 27000 | Land | C |
| Project cost by component, December 2026 dollars |   |   |   |   |   |   |   |
| Line |   | A | B1 | B2 | C | Counted? | Basis |
|   | Contingency rate | 0.25 |   |   |   |   | Estimate, Summary line 2 |
|   | Engineering and inspection rate | 0.12 |   |   |   |   | Estimate, Summary line 3 |
|   | 1 Direct cost | 4816900 | 3300590 | 4154390 | 1974980 | Yes | Sum of items |
|   | 2 Contingency | 1204225 | 825148 | 1038598 | 493745 | Yes | Expected cost of items not yet defined |
|   | 3 Engineering during construction and inspection | 722535 | 495089 | 623159 | 296247 | Yes |   |
|   | 4 Design and permits still to complete | 64000 | 318000 | 366000 | 232000 | Yes | Still to be spent |
|   | Project cost counted (lines 1 to 4) | 6807660 | 4938827 | 6182147 | 2996972 |   | Goes to Inputs |
|   | 5 Design paid to 30 September 2026 | 612400 | 47800 | 47800 | 0 | No | Sunk. Already spent whichever combination is chosen |
|   | 6 Escalation to mid-point of construction | 142961 | 266697 | 333836 | 161836 | No | ED-07 sec. 1 requires constant December 2026 dollars |
|   | 7 Bond issuance and capitalized interest | 236321 | 176988 | 221543 | 107399 | No | Financing. The discount rate already carries the cost of money |
|   | Total as printed in E-26-31 (check) | 7799342 | 5430312 | 6785326 | 3266207 |   | Agrees with the Summary sheet of the estimate |
|   | JC-2 chamber counted twice when A is built with a basin | 375200 |   |   |   |   | One chamber, with its 25% and 12%, taken out of the basin cost. Estimate, Summary note, row 14 |
| Share of direct cost by asset class (used to spread lines 2 to 4, residual values and replacements) |   |   |   |   |   |   |   |
|   | Asset class | A | B1 | B2 | C |   |   |

… (11 more rows in the original file)

… (16 more sheets in the original file: EAD\_Summary, EAD\_Buildings, EAD\_Emergency, EAD\_Roads, Mercer\_Record, Record\_2021, Level\_Change, Bldg\_Check, Bldg\_EAD, Bldg\_Damage, Bldg\_Damage\_Listed, Inventory, Levels, Curves, Script\_Runs, Checks)

## VK\_Flood\_Relief\_Board\_Memo.docx

[Open the file](output/VK_Flood_Relief_Board_Memo.docx) · Word document, 42 KB

Vly Kill Joint Drainage Board

**Memo to the Board: which flood relief works to build**

**To:** Members of the Board, through Karen Stallworth, Executive Director  
**From:** Project Engineer, Capital Planning  
**For decision:** 20 January 2027 **Work order:** WO-26-1183

#### Recommendation

**Build A+B1: the new Groesbeck Avenue trunk sewer and the 14 acre-foot basin on the South Lot. Do not let the new trunk open before the basin does.** On its own, the trunk sends Groesbeck's water down to Visscher Street and Kenwood Landing.

A+B1 will cost \$11.4 million still to be spent, at December 2026 prices, and \$25,000 a year to run. That leaves out \$0.66 million of design already paid, which is gone whatever the Board decides. With price rises and bond costs added, the sum to raise is about \$12.4 million. Over 50 years A+B1 returns \$15.7 million against \$11.3 million in lifetime costs, all in present value (future dollars marked down 3 percent a year). That is a net gain of \$4.4 million, or \$1.39 back for each dollar. No other combination leaves the public better off. At a 5 percent rate, A+B1 still ranks first but barely pays: a \$0.16 million gain, \$1.01 for each dollar.

Of the \$15.7 million, \$9.8 million is building damage avoided. Another \$4.2 million is sewer replacement in Groesbeck Avenue that the Board would no longer have to pay for. Standby pumping saved is \$0.9 million, and emergency and traffic costs avoided are \$0.8 million.

**Table 1. The twelve combinations, \$ million**

| **Combination** | **Works**                        | **Project cost** | **Benefits** | **Lifetime costs** | **Net gain** | **Return per \$1** | **Net gain at 5%** | **Return per \$1 at 5%** |
|-----------------|----------------------------------|------------------|--------------|--------------------|--------------|--------------------|--------------------|--------------------------|
| NONE            | Build nothing                    | 0.00             | 0.00         | 0.00               | 0.00         | n/a                | 0.00               | n/a                      |
| A               | Trunk                            | 6.81             | 5.43         | 6.38               | −0.95        | 0.85               | −1.83              | 0.72                     |
| B1              | Small basin                      | 4.94             | 7.82         | 5.23               | 2.59         | 1.49               | −0.05              | 0.99                     |
| B2              | Large basin                      | 6.18             | 9.23         | 7.41               | 1.81         | 1.24               | −1.44              | 0.81                     |
| C               | Pump station                     | 3.00             | 0.86         | 4.22               | −3.36        | 0.20               | −3.18              | 0.15                     |
| **A+B1**        | **Trunk, small basin**           | **11.37**        | **15.67**    | **11.27**          | **4.40**     | **1.39**           | **0.16**           | **1.01**                 |
| A+B2            | Trunk, large basin               | 12.61            | 17.31        | 13.46              | 3.85         | 1.28               | −1.12              | 0.91                     |
| A+C             | Trunk, pump station              | 9.80             | 6.29         | 10.60              | −4.31        | 0.59               | −5.03              | 0.51                     |
| B1+C            | Small basin, pump station        | 7.94             | 8.69         | 9.45               | −0.75        | 0.92               | −3.23              | 0.64                     |
| B2+C            | Large basin, pump station        | 9.18             | 10.00        | 11.63              | −1.63        | 0.85               | −4.68              | 0.58                     |
| A+B1+C          | Trunk, small basin, pump station | 14.37            | 16.56        | 15.49              | 1.07         | 1.06               | −3.01              | 0.80                     |
| A+B2+C          | Trunk, large basin, pump station | 15.61            | 18.15        | 17.68              | 0.47         | 1.02               | −4.31              | 0.75                     |

Small basin: 14 acre-feet, South Lot. Large basin: 21 acre-feet, both lots. Pump station: Mercer Flats. Benefits, lifetime costs and net gain are present values. Returns per dollar are rounded down.

#### Why A+B1 beats the others

I ranked on net gain, not on return per dollar. The twelve exclude one another and the bonds cover any of them, so the question is which one leaves the public best off. B1 alone earns more per dollar (\$1.49) but does a smaller job. Every change from A+B1 makes the net gain smaller.

**Table 2. What each change from A+B1 does to the net gain**

| **Change**                        | **Net gain**   | **Why**                                                                                                                                                                                                                                                                                                                                                                              |
|-----------------------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Leave out the trunk (B1)**      | −\$1.8 million | The brick sewer in Groesbeck is failing. The Board must replace it by 2031 and 2033 anyway, for \$5.3 million, and at the same size it would flood as before. The new trunk does both jobs in one dig.                                                                                                                                                                               |
| **Leave out the basin (A)**       | −\$5.4 million | The trunk alone moves the flood. Damage in Visscher and Kenwood Landing rises by \$157,000 a year.                                                                                                                                                                                                                                                                                   |
| **Larger basin (A+B2)**           | −\$0.5 million | It brings \$1.6 million more in benefits and costs \$2.2 million more. Much of that is the North Lot, for which the Board has a \$1.18 million offer.                                                                                                                                                                                                                                |
| **Add the pump station (A+B1+C)** | −\$3.3 million | It costs \$4.2 million and brings \$0.9 million. The inventory shows 41 homes on Alder and Basswood Drives low enough to flood, but they were never surveyed. Those two streets sent in 100 reports over six floods, none of water inside a house. I used the opening height found at five surveyed homes there, about 1.6 ft above ground, not the 0.5 ft entered as a placeholder. |
| **Build nothing**                 | −\$4.4 million | Flooding goes on and the \$5.3 million sewer bill still comes.                                                                                                                                                                                                                                                                                                                       |

#### What it will and will not do

A+B1 cuts flooding; it does not end it. In a 10-year storm (one chance in ten in any year), buildings with water inside fall from 33 to 4. In a 100-year storm they fall from 145 to 105. Mercer Flats gets no relief: its streets will still pond.

**Table 3. Building damage in an average year, 2029 rainfall, rounded**

| **Area**        | **Today**     | **A+B1**      | **Trunk alone (A)** |
|-----------------|---------------|---------------|---------------------|
| Groesbeck       | \$191,000     | \$11,000      | \$12,000            |
| Visscher        | \$211,000     | \$117,000     | \$326,000           |
| Mercer Flats    | \$25,000      | \$26,000      | \$26,000            |
| Kenwood Landing | \$93,000      | \$75,000      | \$135,000           |
| **Total**       | **\$521,000** | **\$229,000** | **\$499,000**       |

In storms rarer than about the 100-year storm, the basin fills early and water on Visscher Street and in Kenwood Landing would stand up to 0.3 ft higher than today. Both areas still come out ahead in an average year. Kenwood Landing lies outside our boundary and has no voice in this vote, so it should hear this from us first.

#### What would change my answer

**Table 4. Findings that would change the choice, taken one at a time**

| **If this proves true**                                                                                           | **The better choice is**                                   |
|-------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| The trunk costs about 29 percent more than estimated, and replacing the old sewer does not                        | B1 alone                                                   |
| The old brick sewer can be renewed for less than about 57 percent of the program figure, for example by lining it | B1 alone                                                   |
| Flood levels are really 0.2 ft lower than modeled (the model's stated accuracy)                                   | B1 alone, by \$0.1 million. A+B1 still gains \$1.0 million |
| The North Lot is worth less than \$484,000                                                                        | A+B2                                                       |
| A survey finds about 80 percent or more of the 41 Mercer Flats homes as low as listed                             | A+B1 plus the pump station                                 |
| The right discount rate is below 2.1 percent, or above 5.1 percent                                                | A+B2 below; build nothing above                            |

The size of the gain is less certain than the ranking. A finer treatment of the storms between the nine modeled cuts it to \$2.7 million. A+B1 also stays first if rainfall does not increase, if Kenwood Landing is left out, or if the pumping saving is left out.

#### What the Board must settle or do before it commits

1.  **Do not bid the Groesbeck trunk in February.** The basin is only a concept: its permits and soil tests come in 2027. Award the trunk once those are in hand, and have both open by December 2028. The schedule now has the trunk open a year earlier. In that year a 10-year storm would flood 37 buildings in Visscher and Kenwood Landing, against 22 today. Waiting a year adds \$0.2 million to the gain, and the worst of the old sewer is still replaced before its 2031 limit. Groesbeck residents have waited since 2011 and should be told why. If the basin cannot be permitted, bring the choice back to the Board. Do not build the trunk alone.

2.  **Answer Pine Bush by 31 March 2027.** A+B1 does not need the North Lot. I recommend selling once staff confirm the basin needs no access or work space there. A sale rules out the larger basin for good. Keep the South Lot.

3.  **Inform the Village of Kenwood Landing, and have counsel advise** on the higher levels in rare storms, before any contract is awarded.

4.  **Keep the Groesbeck sewer replacements (SG-07 and SG-08) in the rate plan until the trunk contract is signed.** Then release the money.

5.  **Survey the 41 Mercer Flats homes before the 12 March grant deadline.** If they prove low, the pump station can be added later. Nothing in A+B1 would change.

6.  **Ask the state whether work bid or started before an award can be funded.** A 40 percent grant could pay up to \$4.5 million. It would change who pays, not which works are best.

#### The grant application

It should carry the \$1.39. Of the seven benefits Mr. Foster proposed, I counted one, standby pumping. Higher property values and lower insurance premiums count the same flood damage twice. Shop sales, sales tax and the grant itself move money from one pocket to another. Construction wages are a cost. The workbook answers each item and shows the source of every figure here.

Analyst's signature (ED-07): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
