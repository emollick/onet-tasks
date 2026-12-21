# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Section\_6\_Check\_Workbook.xlsx

[Open the file](output/Section_6_Check_Workbook.xlsx) · Excel workbook, 152 KB

**Sheet: Start here**

| Section 6 check workbook: answers for the three cases |   |   |   |   |
|---|---|---|---|---|
| Pool parameters FY27, asset register of March 2, 2026, RO log CY2024-2025, stocking model v3 |   |   |   |   |
| Case | Result | Budget | Spent | In one line |
| Case 1: seven Members, both draws | GUARANTEE MET | 150000 | 149490 | 46 units. All seven inside 1.25%, but Mokelumne Hills, Feather River and Bear River only just. |
| Case 2: seven Members, July draw only | GUARANTEE NOT MET | 80000 | 79550 | 25 units, placed under Agreement 5.4. All seven over 1.25%. Meeting it takes \$132,110. |
| Case 3: eight Members, with Dry Creek | NO ANSWER: SHOP OVERLOADED | 190000 |   | 1,757 stand hours of work a year against 1,700. No list is valid at any budget. |
| What is on each sheet |   |   |   |   |
| July PO | Order lines for Case 2, and what January would add |   |   |   |
| Case 1, Case 2 | How many to buy, where they sit, and what each Member can expect |   |   |   |
| Case 3 | Why there is no answer, what the overload does year by year, and what would fix it |   |   |   |
| Case 3 what-ifs | Two worked examples of a fix. Not plans. Good eight-Member tests for the program |   |   |   |
| Inputs | Every number used, with its source. Amber = not in the Pool Parameters workbook today |   |   |   |
| Steps 1-4 | Shop load, stand wait, cores out, units owed (in-between numbers) |   |   |   |
| Step 5 example | One unit at one Member, worked all the way through |   |   |   |
| Step 5 tables | Expected buses waiting for every unit, Member and stock level |   |   |   |
| Step 6 | Search sizes, goals and bounds, extra budgets, and stop tests |   |   |   |
| How firm | The Case 1 and 2 lists held fixed while the inputs move |   |   |   |
| How close the program should come |   |   |   |   |
| Steps 1 to 5 | every number within 0.00001 of the one here |   |   |   |
| Budget spent, units, shelves | exactly the same for Cases 1 and 2 and what-ifs 3A and 3B |   |   |   |
| Total buses waiting | within 0.0001 |   |   |   |
| If the list differs | work down the Steps sheets in order; the first one that differs is the step to fix. If Steps 1 to 5 all agree, compare totals: a different list with the same total to 0.0001 that passes every limit is equally good |   |   |   |
| Totals, costs, percentages and the shop load are live formulas. Shelf stock, the distributions and the expected-waiting figures are results of the Section 6 listing, run on the Inputs sheet (Python 3.13, numpy 2.5, scipy 1.18). |   |   |   |   |

**Sheet: July PO**

| July 2026 purchase order lines (Case 2) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Grant agreement SBP-26-0417, July draw \$80,000. Prices from the Pool Parameters workbook, quotes good through December 2026 |   |   |   |   |   |   |   |
| Unit | Code | Buy in July | Unit price | July cost | January adds | January cost | Both draws |
| Differential carrier, rear | DIF | 0 | 7600 | 0 | 1 | 7600 | 1 |
| Turbocharger | TUR | 2 | 3900 | 7800 | 3 | 11700 | 5 |
| Air compressor | ACP | 4 | 2450 | 9800 | 4 | 9800 | 8 |
| Alternator, 450 A oil-cooled | ALT | 3 | 3300 | 9900 | 4 | 13200 | 7 |
| Hydraulic fan drive motor | FAN | 1 | 4150 | 4150 | 2 | 8300 | 3 |
| Steering gear | STG | 2 | 2850 | 5700 | 1 | 2850 | 3 |
| Engine control module | ECM | 3 | 3650 | 10950 | 0 | 0 | 3 |
| HVAC compressor | HVC | 2 | 4900 | 9800 | 1 | 4900 | 3 |
| Wheelchair ramp drive assembly | RMP | 1 | 5200 | 5200 | 1 | 5200 | 2 |
| Entrance door actuator | DOR | 5 | 1480 | 7400 | 3 | 4440 | 8 |
| Radiator / charge air cooler stack | CAC | 1 | 6900 | 6900 | 0 | 0 | 1 |
| CNG fuel pressure regulator | CPR | 1 | 1950 | 1950 | 1 | 1950 | 2 |
| Total |   | 25 |   | 79550 | 21 | 69940 | 46 |
| Grant money available |   |   |   | 80000 |   | 70450 |   |
| Left over |   |   |   | 450 |   | 510 |   |
| Not on the July list: transmission, differential, engine. The Pool holds 3, 1 and 1 of these. |   |   |   |   |   |   |   |
| Every July unit is also in the Case 1 list and in both Case 3 what-ifs, so nothing bought in July is wasted whichever way January and the Dry Creek vote go. |   |   |   |   |   |   |   |
| The January column is the cheapest route from the July order to the Case 1 plan: re-solving Case 1 with the July units already owned gives the same list as solving it fresh. |   |   |   |   |   |   |   |
| January prices: the quotes run out in December 2026, before the January draw arrives. Case 1 has only \$510 to spare, so a price rise of 1% on the January lines would already break the budget. Re-run with new quotes before ordering. |   |   |   |   |   |   |   |

**Sheet: Case 1**

| Case 1: seven Members, \$150,000 (both draws). GUARANTEE MET |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Takes effect only when the January units are on the shelf. Until then the Pool is at Case 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 1: how many to buy and where they sit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | Own now | BUY | Unit cost | Cost to buy | Own after | POOL | ART | CCT | FRT | PCT | MHR | NBS | BRL |
| Automatic transmission, 6-speed | TRN | 3 | 0 | 16800 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Differential carrier, rear | DIF | 1 | 1 | 7600 | 7600 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Turbocharger | TUR | 3 | 5 | 3900 | 19500 | 8 | 5 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| Air compressor | ACP | 3 | 8 | 2450 | 19600 | 11 | 6 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| Alternator, 450 A oil-cooled | ALT | 4 | 7 | 3300 | 23100 | 11 | 7 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| Hydraulic fan drive motor | FAN | 2 | 3 | 4150 | 12450 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Steering gear | STG | 1 | 3 | 2850 | 8550 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine, long block, diesel | ENG | 1 | 0 | 31500 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine control module | ECM | 1 | 3 | 3650 | 10950 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HVAC compressor | HVC | 2 | 3 | 4900 | 14700 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Wheelchair ramp drive assembly | RMP | 2 | 2 | 5200 | 10400 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Entrance door actuator | DOR | 3 | 8 | 1480 | 11840 | 11 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Radiator / charge air cooler stack | CAC | 1 | 1 | 6900 | 6900 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CNG fuel pressure regulator | CPR | 1 | 2 | 1950 | 3900 | 3 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Total |   | 28 | 46 |   | 149490 | 74 | 51 | 3 | 3 | 4 | 2 | 6 | 1 | 4 |
| Budget |   |   |   |   | 150000 |   |   |   |   |   |   |   |   |   |
| Left over |   |   |   |   | 510 |   |   |   |   |   |   |   |   |   |
| Shelf numbers are stock levels as Section 3 defines them: units on the shelf plus units due back, less units owed. They cover the units already owned as well as the new ones. Grey = Member does not run that unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 1: what each Member can expect (average buses waiting) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code |   |   |   |   | All Members |   | ART | CCT | FRT | PCT | MHR | NBS | BRL |
| Automatic transmission, 6-speed | TRN |   |   |   |   | 0.1704 |   | 0.0267 | 0.0207 | 0.0455 | 0.019 | 0.0197 | 0.0138 | 0.025 |
| Differential carrier, rear | DIF |   |   |   |   | 0.0513 |   | 0.0078 | 0.006 | 0.0139 | 0.0054 | 0.0069 | 0.0036 | 0.0078 |
| Turbocharger | TUR |   |   |   |   | 0.0775 |   | 0.0242 | 0.0186 | 0.0039 | 0.0166 | 0.0007 | 0.0121 | 0.0013 |
| Air compressor | ACP |   |   |   |   | 0.0374 |   | 0.0021 | 0.0013 | 0.0038 | 0.0164 | 0.0007 | 0.0119 | 0.0013 |
| Alternator, 450 A oil-cooled | ALT |   |   |   |   | 0.0813 |   | 0.0038 | 0.0261 | 0.007 | 0.0233 | 0.0014 | 0.0171 | 0.0025 |
| Hydraulic fan drive motor | FAN |   |   |   |   | 0.0778 |   | 0.0123 | 0.0098 | 0.0259 | 0.0085 | 0.0002 | 0.0064 | 0.0147 |
| Steering gear | STG |   |   |   |   | 0.0544 |   | 0.0071 | 0.0054 | 0.0159 | 0.0047 | 0.0088 | 0.0034 | 0.0092 |
| Engine, long block, diesel | ENG |   |   |   |   | 0.2148 |   | 0.0537 | 0 | 0.0712 | 0 | 0.0251 | 0.0268 | 0.038 |
| Engine control module | ECM |   |   |   |   | 0.0639 |   | 0.0085 | 0.0066 | 0.0186 | 0.0059 | 0.0101 | 0.004 | 0.0103 |
| HVAC compressor | HVC |   |   |   |   | 0.114 |   | 0.0185 | 0.0141 | 0.0378 | 0.0127 | 0.0003 | 0.0092 | 0.0214 |
| Wheelchair ramp drive assembly | RMP |   |   |   |   | 0.1062 |   | 0.015 | 0.0115 | 0.0301 | 0.0102 | 0.0148 | 0.0075 | 0.0172 |
| Entrance door actuator | DOR |   |   |   |   | 0.0083 |   | 0.0014 | 0.0008 | 0.0033 | 0.0007 | 0.0007 | 0.0004 | 0.0011 |
| Radiator / charge air cooler stack | CAC |   |   |   |   | 0.0794 |   | 0.012 | 0.0095 | 0.0217 | 0.0082 | 0.0106 | 0.0057 | 0.0118 |
| CNG fuel pressure regulator | CPR |   |   |   |   | 0.0166 |   | 0 | 0.0091 | 0 | 0.0074 | 0 | 0 | 0 |
| Buses waiting, all units |   |   |   |   |   | 1.1533 |   | 0.193 | 0.1395 | 0.2986 | 0.1389 | 0.1 | 0.1219 | 0.1615 |
| Active Fleet |   |   |   |   |   | 110 |   | 21 | 17 | 24 | 16 | 8 | 11 | 13 |
| Percent of Active Fleet |   |   |   |   |   | 0.0105 |   | 0.0092 | 0.0082 | 0.0124 | 0.0087 | 0.0125 | 0.0111 | 0.0124 |
| Guarantee (Agreement 5.2) |   |   |   |   |   |   |   | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 |
| Within the guarantee? |   |   |   |   |   |   |   | yes | yes | yes | yes | yes | yes | yes |
| Days a bus waits per removal, average |   |   |   |   |   |   |   | 1.5213 | 1.3153 | 1.866 | 1.4696 | 1.7215 | 1.9345 | 1.7973 |

**Sheet: Case 2**

| Case 2: seven Members, \$80,000 (July draw only). GUARANTEE NOT MET |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stock chosen and placed under Agreement 5.4: the worst-served Member as low as the money allows, then least waiting overall. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 2: how many to buy and where they sit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | Own now | BUY | Unit cost | Cost to buy | Own after | POOL | ART | CCT | FRT | PCT | MHR | NBS | BRL |
| Automatic transmission, 6-speed | TRN | 3 | 0 | 16800 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Differential carrier, rear | DIF | 1 | 0 | 7600 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Turbocharger | TUR | 3 | 2 | 3900 | 7800 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Air compressor | ACP | 3 | 4 | 2450 | 9800 | 7 | 4 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| Alternator, 450 A oil-cooled | ALT | 4 | 3 | 3300 | 9900 | 7 | 4 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| Hydraulic fan drive motor | FAN | 2 | 1 | 4150 | 4150 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Steering gear | STG | 1 | 2 | 2850 | 5700 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine, long block, diesel | ENG | 1 | 0 | 31500 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine control module | ECM | 1 | 3 | 3650 | 10950 | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| HVAC compressor | HVC | 2 | 2 | 4900 | 9800 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Wheelchair ramp drive assembly | RMP | 2 | 1 | 5200 | 5200 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Entrance door actuator | DOR | 3 | 5 | 1480 | 7400 | 8 | 4 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| Radiator / charge air cooler stack | CAC | 1 | 1 | 6900 | 6900 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CNG fuel pressure regulator | CPR | 1 | 1 | 1950 | 1950 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total |   | 28 | 25 |   | 79550 | 53 | 41 | 1 | 0 | 3 | 0 | 5 | 0 | 3 |
| Budget |   |   |   |   | 80000 |   |   |   |   |   |   |   |   |   |
| Left over |   |   |   |   | 450 |   |   |   |   |   |   |   |   |   |
| Shelf numbers are stock levels as Section 3 defines them: units on the shelf plus units due back, less units owed. They cover the units already owned as well as the new ones. Grey = Member does not run that unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 2: what each Member can expect (average buses waiting) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code |   |   |   |   | All Members |   | ART | CCT | FRT | PCT | MHR | NBS | BRL |
| Automatic transmission, 6-speed | TRN |   |   |   |   | 0.1704 |   | 0.0267 | 0.0207 | 0.0455 | 0.019 | 0.0197 | 0.0138 | 0.025 |
| Differential carrier, rear | DIF |   |   |   |   | 0.1231 |   | 0.0213 | 0.0164 | 0.0306 | 0.0147 | 0.0131 | 0.0098 | 0.0172 |
| Turbocharger | TUR |   |   |   |   | 0.1935 |   | 0.0337 | 0.026 | 0.0595 | 0.0232 | 0.0012 | 0.0168 | 0.0332 |
| Air compressor | ACP |   |   |   |   | 0.1433 |   | 0.0436 | 0.0333 | 0.0102 | 0.0293 | 0.0018 | 0.0214 | 0.0036 |
| Alternator, 450 A oil-cooled | ALT |   |   |   |   | 0.2619 |   | 0.0756 | 0.0586 | 0.0241 | 0.0522 | 0.0043 | 0.0383 | 0.0088 |
| Hydraulic fan drive motor | FAN |   |   |   |   | 0.1239 |   | 0.0185 | 0.0147 | 0.0338 | 0.0128 | 0.0154 | 0.0096 | 0.0192 |
| Steering gear | STG |   |   |   |   | 0.0682 |   | 0.0097 | 0.0074 | 0.0191 | 0.0064 | 0.0101 | 0.0046 | 0.011 |
| Engine, long block, diesel | ENG |   |   |   |   | 0.2148 |   | 0.0537 | 0 | 0.0712 | 0 | 0.0251 | 0.0268 | 0.038 |
| Engine control module | ECM |   |   |   |   | 0.0895 |   | 0.0157 | 0.0123 | 0.0277 | 0.0109 | 0.0002 | 0.0075 | 0.0153 |
| HVAC compressor | HVC |   |   |   |   | 0.1325 |   | 0.0185 | 0.0141 | 0.0378 | 0.0127 | 0.0188 | 0.0092 | 0.0214 |
| Wheelchair ramp drive assembly | RMP |   |   |   |   | 0.1832 |   | 0.0295 | 0.0225 | 0.0479 | 0.0199 | 0.0212 | 0.0147 | 0.0274 |
| Entrance door actuator | DOR |   |   |   |   | 0.0692 |   | 0.0014 | 0.0247 | 0.0033 | 0.0222 | 0.0007 | 0.0158 | 0.0011 |
| Radiator / charge air cooler stack | CAC |   |   |   |   | 0.0794 |   | 0.012 | 0.0095 | 0.0217 | 0.0082 | 0.0106 | 0.0057 | 0.0118 |
| CNG fuel pressure regulator | CPR |   |   |   |   | 0.0482 |   | 0 | 0.0254 | 0 | 0.0228 | 0 | 0 | 0 |
| Buses waiting, all units |   |   |   |   |   | 1.9012 |   | 0.3598 | 0.2854 | 0.4324 | 0.2544 | 0.1422 | 0.1942 | 0.2328 |
| Active Fleet |   |   |   |   |   | 110 |   | 21 | 17 | 24 | 16 | 8 | 11 | 13 |
| Percent of Active Fleet |   |   |   |   |   | 0.0173 |   | 0.0171 | 0.0168 | 0.018 | 0.0159 | 0.0178 | 0.0177 | 0.0179 |
| Guarantee (Agreement 5.2) |   |   |   |   |   |   |   | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 |
| Within the guarantee? |   |   |   |   |   |   |   | NO | NO | NO | NO | NO | NO | NO |
| Days a bus waits per removal, average |   |   |   |   |   |   |   | 2.8362 | 2.6917 | 2.7024 | 2.6917 | 2.4481 | 3.0816 | 2.5911 |
| For the Agreement 5.3 notice |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Money needed to meet 5.2 |   |   |   |   | 132110 |   |   |   |   |   |   |   |   |   |
| More than the July draw by |   |   |   |   | 52110 |   |   |   |   |   |   |   |   |   |
| Proved to be the least: the search closed with no gap. The list that does it, for checking (units to buy): |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TRN | DIF | TUR | ACP | ALT | FAN | STG | ENG | ECM | HVC | RMP | DOR | CAC | CPR |   |
| 0 | 1 | 4 | 6 | 5 | 2 | 3 | 0 | 4 | 3 | 2 | 7 | 1 | 2 |   |
| Percent of Active Fleet with that list: ART 1.2357, CCT 1.2441, FRT 1.2412, PCT 1.1724, MHR 1.2297, NBS 1.2491, BRL 1.2440 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Case 3**

| Case 3: eight Members, \$190,000. NO ANSWER: SHOP OVERLOADED |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The stand cannot keep up with eight Members, so the queue has no long-run average and neither do the buses waiting. More units do not help. |   |   |   |   |   |   |   |   |   |
| 1. The stand is asked for more hours than it has |   |   |   |   |   |   |   |   |   |
| Work for the stand | Seven Members, jobs/yr | Dry Creek, jobs/yr | Stand hours per job | Hours/yr, seven Members | Hours/yr, Dry Creek | Hours/yr, all eight |   |   |   |
| Automatic transmission, 6-speed | 16.9 | 3.5 | 34 | 574.6 | 119 | 693.6 |   |   |   |
| Differential carrier, rear | 6.9 | 1.5 | 16.2 | 111.78 | 24.3 | 136.08 |   |   |   |
| Turbocharger | 25.9 | 5.5 | 7.1 | 183.89 | 39.05 | 222.94 |   |   |   |
| Air compressor | 29.4 | 6.5 | 4.7 | 138.18 | 30.55 | 168.73 |   |   |   |
| Alternator, 450 A oil-cooled | 38.5 | 8 | 4 | 154 | 32 | 186 |   |   |   |
| Hydraulic fan drive motor | 15.8 | 3.5 | 6.9 | 109.02 | 24.15 | 133.17 |   |   |   |
| Steering gear | 11.2 | 2.5 | 4.9 | 54.88 | 12.25 | 67.13 |   |   |   |
| Outside Work (school district, Delgado) | 12 | 0 | 12.44 | 149.28 | 0 | 149.28 |   |   |   |
| Work booked |   |   |   | 1475.63 | 281.3 | 1756.93 |   |   |   |
| Stand hours available |   |   |   | 1700 |   | 1700 |   |   |   |
| Load (must be under 100%) |   |   |   | 0.868 |   | 1.0335 |   |   |   |
| Falls behind by, hours a year |   |   |   |   |   | 56.93 |   |   |   |
| 2. What happens if Dry Creek joins and nothing else changes (simulated, percent of Active Fleet waiting) |   |   |   |   |   |   |   |   |   |
| Average over the year | ART | CCT | FRT | PCT | MHR | NBS | BRL | DCT | Backlog at year end, stand hours |
| FY27, with Dry Creek | 0.0142 | 0.0133 | 0.0143 | 0.0127 | 0.0138 | 0.0142 | 0.0137 | 0.0133 | 181.061 |
| FY28, with Dry Creek | 0.0375 | 0.04 | 0.0337 | 0.0379 | 0.0258 | 0.0376 | 0.0314 | 0.0322 | 279.07 |
| FY29, with Dry Creek | 0.0704 | 0.0772 | 0.0632 | 0.073 | 0.044 | 0.0683 | 0.0571 | 0.0604 | 362.056 |
| FY27, seven Members (Case 1 list) | 0.008 | 0.0069 | 0.0113 | 0.0071 | 0.0118 | 0.0094 | 0.0111 |   | 62.1891 |
| FY28, seven Members (Case 1 list) | 0.0088 | 0.0078 | 0.0121 | 0.0081 | 0.0123 | 0.0105 | 0.012 |   | 63.7273 |
| FY29, seven Members (Case 1 list) | 0.0092 | 0.008 | 0.0124 | 0.0085 | 0.0123 | 0.0109 | 0.0123 |   | 65.647 |
| 8,000 simulated three-year runs starting from the shop's present workload, with all the units on the shelf from July 1, 2026 (so both are a little kind). Sampling error at most 0.02 points in FY27 and 0.1 in FY29. The stock for the eight-Member rows is the 3B list (\$189,570). These are averages … |   |   |   |   |   |   |   |   |   |
| 3. What would fix it: best possible worst-served Member with \$190,000 |   |   |   |   |   |   |   |   |   |
| Change | Load | Worst-served Member | Guarantee? | What it depends on |   |   |   |   |   |
| Nothing changes | 1.0335 | no answer | not met | Any budget |   |   |   |   |   |
| Outside Work ends | 0.9457 | 0.0308 | not met | Not enough by itself, and the paper runs through June 2027 |   |   |   |   |   |
| Transmissions go to an outside vendor, 45 days | 0.6255 | 0.0081 | met | 45 days is assumed. No vendor, turnaround or rebuild price is in the folder. Committee decision (Agreement 7.1) |   |   |   |   |   |
| The same, 100 days | 0.6255 | 0.012 | met | About the longest vendor turnaround that still works |   |   |   |   |   |
| Differentials and fan motors go to vendors, 30 days | 0.8751 | 0.0124 | met | 30 days is assumed |   |   |   |   |   |
| Outside Work ends and differentials go to a vendor, 30 days | 0.8656 | 0.0116 | met | 30 days is assumed. Not before July 2027 |   |   |   |   |   |
| 260 more stand hours a year (1,960) | 0.8964 | 0.0122 | met | Only just: 1,950 hours falls short. Helen is not adding staff and there is no room for a second stand (K. Brooks, March 5) |   |   |   |   |   |
| "Worst-served Member" here is the lowest figure the \$190,000 can reach for the worst-off of the eight (Section 6 run B, to within 3%), so the options compare like with like. The what-if sheet shows run A lists, which spread the money for least total waiting. |   |   |   |   |   |   |   |   |   |

**Sheet: Case 3 what-ifs**

| NOT PLANS. Two ways the eight-Member case could be made to work |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For discussion, and as eight-Member tests for the program. Neither change has been decided by anyone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3A, transmissions rebuilt by a vendor in 45 days (assumed): how many to buy and where they sit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | Own now | BUY | Unit cost | Cost to buy | Own after | POOL | ART | CCT | FRT | PCT | MHR | NBS | BRL | DCT |
| Automatic transmission, 6-speed | TRN | 3 | 2 | 16800 | 33600 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Differential carrier, rear | DIF | 1 | 0 | 7600 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Turbocharger | TUR | 3 | 3 | 3900 | 11700 | 6 | 2 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| Air compressor | ACP | 3 | 6 | 2450 | 14700 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Alternator, 450 A oil-cooled | ALT | 4 | 5 | 3300 | 16500 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Hydraulic fan drive motor | FAN | 2 | 1 | 4150 | 4150 | 3 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Steering gear | STG | 1 | 4 | 2850 | 11400 | 5 | 2 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| Engine, long block, diesel | ENG | 1 | 0 | 31500 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine control module | ECM | 1 | 4 | 3650 | 14600 | 5 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| HVAC compressor | HVC | 2 | 6 | 4900 | 29400 | 8 | 5 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| Wheelchair ramp drive assembly | RMP | 2 | 3 | 5200 | 15600 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Entrance door actuator | DOR | 3 | 10 | 1480 | 14800 | 13 | 5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Radiator / charge air cooler stack | CAC | 1 | 2 | 6900 | 13800 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CNG fuel pressure regulator | CPR | 1 | 5 | 1950 | 9750 | 6 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| Total |   | 28 | 51 |   | 190000 | 79 | 40 | 3 | 4 | 8 | 4 | 6 | 3 | 4 | 7 |
| Budget |   |   |   |   | 190000 |   |   |   |   |   |   |   |   |   |   |
| Left over |   |   |   |   | 0 |   |   |   |   |   |   |   |   |   |   |
| Shelf numbers are stock levels as Section 3 defines them: units on the shelf plus units due back, less units owed. They cover the units already owned as well as the new ones. Grey = Member does not run that unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3A, transmissions rebuilt by a vendor in 45 days (assumed): what each Member can expect (average buses waiting) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code |   |   |   |   | All Members |   | ART | CCT | FRT | PCT | MHR | NBS | BRL | DCT |
| Automatic transmission, 6-speed | TRN |   |   |   |   | 0.1743 |   | 0.0213 | 0.0165 | 0.0384 | 0.0151 | 0.0173 | 0.011 | 0.0211 | 0.0336 |
| Differential carrier, rear | DIF |   |   |   |   | 0.055 |   | 0.0063 | 0.0049 | 0.0121 | 0.0044 | 0.0062 | 0.0029 | 0.0068 | 0.0114 |
| Turbocharger | TUR |   |   |   |   | 0.0532 |   | 0.0172 | 0.0133 | 0.0009 | 0.0118 | 0.0002 | 0.0086 | 0.0003 | 0.0008 |
| Air compressor | ACP |   |   |   |   | 0.0103 |   | 0.0013 | 0.0008 | 0.003 | 0.0006 | 0.0006 | 0.0003 | 0.001 | 0.0027 |
| Alternator, 450 A oil-cooled | ALT |   |   |   |   | 0.0191 |   | 0.0025 | 0.0015 | 0.0057 | 0.0012 | 0.0011 | 0.0006 | 0.0019 | 0.0046 |
| Hydraulic fan drive motor | FAN |   |   |   |   | 0.0711 |   | 0.009 | 0.0071 | 0.0003 | 0.0062 | 0.0112 | 0.0047 | 0.0123 | 0.0204 |
| Steering gear | STG |   |   |   |   | 0.0265 |   | 0.0061 | 0.0046 | 0.0001 | 0.0041 | 0 | 0.0029 | 0.0085 | 0.0001 |
| Engine, long block, diesel | ENG |   |   |   |   | 0.2148 |   | 0.0537 | 0 | 0.0712 | 0 | 0.0251 | 0.0268 | 0.038 | 0 |
| Engine control module | ECM |   |   |   |   | 0.0706 |   | 0.0101 | 0.0079 | 0.0005 | 0.0071 | 0.0109 | 0.0048 | 0.0114 | 0.0179 |
| HVAC compressor | HVC |   |   |   |   | 0.066 |   | 0.0153 | 0.0116 | 0.0008 | 0.0105 | 0.0002 | 0.0076 | 0.0191 | 0.0008 |
| Wheelchair ramp drive assembly | RMP |   |   |   |   | 0.1172 |   | 0.0123 | 0.0094 | 0.0267 | 0.0083 | 0.0136 | 0.0061 | 0.0153 | 0.0254 |
| Entrance door actuator | DOR |   |   |   |   | 0.0074 |   | 0.0008 | 0.0005 | 0.0023 | 0.0004 | 0.0005 | 0.0002 | 0.0007 | 0.0019 |
| Radiator / charge air cooler stack | CAC |   |   |   |   | 0.0648 |   | 0.0069 | 0.0054 | 0.0153 | 0.0047 | 0.0082 | 0.0033 | 0.0083 | 0.0127 |
| CNG fuel pressure regulator | CPR |   |   |   |   | 0.0038 |   | 0 | 0.0008 | 0 | 0.0006 | 0 | 0 | 0 | 0.0024 |
| Buses waiting, all units |   |   |   |   |   | 0.9541 |   | 0.1628 | 0.0844 | 0.1774 | 0.075 | 0.0951 | 0.08 | 0.1447 | 0.1347 |
| Active Fleet |   |   |   |   |   | 132 |   | 21 | 17 | 24 | 16 | 8 | 11 | 13 | 22 |
| Percent of Active Fleet |   |   |   |   |   | 0.0072 |   | 0.0078 | 0.005 | 0.0074 | 0.0047 | 0.0119 | 0.0073 | 0.0111 | 0.0061 |
| Guarantee (Agreement 5.2) |   |   |   |   |   |   |   | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 | 0.0125 |
| Within the guarantee? |   |   |   |   |   |   |   | yes | yes | yes | yes | yes | yes | yes | yes |
| Days a bus waits per removal, average |   |   |   |   |   |   |   | 1.2833 | 0.7956 | 1.1088 | 0.794 | 1.6381 | 1.2692 | 1.61 | 0.8477 |
| 3A: load 0.6255. Least money that meets the guarantee for all eight: \$110,360 (proved). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3B, 1,960 stand hours a year: how many to buy and where they sit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | Own now | BUY | Unit cost | Cost to buy | Own after | POOL | ART | CCT | FRT | PCT | MHR | NBS | BRL | DCT |
| Automatic transmission, 6-speed | TRN | 3 | 0 | 16800 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Differential carrier, rear | DIF | 1 | 1 | 7600 | 7600 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Turbocharger | TUR | 3 | 7 | 3900 | 27300 | 10 | 6 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| Air compressor | ACP | 3 | 9 | 2450 | 22050 | 12 | 7 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| Alternator, 450 A oil-cooled | ALT | 4 | 9 | 3300 | 29700 | 13 | 8 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| Hydraulic fan drive motor | FAN | 2 | 3 | 4150 | 12450 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Steering gear | STG | 1 | 4 | 2850 | 11400 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Engine, long block, diesel | ENG | 1 | 0 | 31500 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine control module | ECM | 1 | 3 | 3650 | 10950 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HVAC compressor | HVC | 2 | 5 | 4900 | 24500 | 7 | 4 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| Wheelchair ramp drive assembly | RMP | 2 | 3 | 5200 | 15600 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Entrance door actuator | DOR | 3 | 9 | 1480 | 13320 | 12 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Radiator / charge air cooler stack | CAC | 1 | 1 | 6900 | 6900 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (28 more rows in the original file)

**Sheet: Inputs**

| Inputs used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Amber = not in the Pool Parameters workbook today. Pedro to add a field. |   |   |   |   |   |   |   |   |   |   |   |
| Units |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | Rebuilt by | Unit cost c (\$) | Weight (lb) | Stand hours per job h | Stand hours std dev v (RO log) | Vendor days R | Own now e (register) | For information: log average stand hours | Jobs in log | Workbook shop TAT (NOT USED) |
| Automatic transmission, 6-speed | TRN | Shop | 16800 | 780 | 34 | 9.89 |   | 3 | 32 | 31 | 13.7 |
| Differential carrier, rear | DIF | Shop | 7600 | 540 | 16.2 | 4.4 |   | 1 | 17.25 | 10 | 9 |
| Turbocharger | TUR | Shop | 3900 | 62 | 7.1 | 3.54 |   | 3 | 7.8409 | 44 | 6.4 |
| Air compressor | ACP | Shop | 2450 | 71 | 4.7 | 1.38 |   | 3 | 4.4906 | 53 | 6.7 |
| Alternator, 450 A oil-cooled | ALT | Shop | 3300 | 88 | 4 | 1.55 |   | 4 | 3.9508 | 61 | 8.6 |
| Hydraulic fan drive motor | FAN | Shop | 4150 | 47 | 6.9 | 2.91 |   | 2 | 6.3393 | 28 | 7.7 |
| Steering gear | STG | Shop | 2850 | 96 | 4.9 | 1.15 |   | 1 | 4.0882 | 17 | 7 |
| Engine, long block, diesel | ENG | Vendor | 31500 | 2150 |   |   | 52 | 1 |   |   |   |
| Engine control module | ECM | Vendor | 3650 | 9 |   |   | 34 | 1 |   |   |   |
| HVAC compressor | HVC | Vendor | 4900 | 84 |   |   | 24 | 2 |   |   |   |
| Wheelchair ramp drive assembly | RMP | Vendor | 5200 | 118 |   |   | 29 | 2 |   |   |   |
| Entrance door actuator | DOR | Vendor | 1480 | 21 |   |   | 18 | 3 |   |   |   |
| Radiator / charge air cooler stack | CAC | Vendor | 6900 | 205 |   |   | 21 | 1 |   |   |   |
| CNG fuel pressure regulator | CPR | Vendor | 1950 | 14 |   |   | 27 | 1 |   |   |   |
| Removals per year (seven Members: workbook. Dry Creek: Form M-2 24-month counts divided by 2) |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | ART | CCT | FRT | PCT | MHR | NBS | BRL | DCT | Seven | Eight |
| Automatic transmission, 6-speed | TRN | 3.1 | 2.4 | 4 | 2.2 | 1.4 | 1.6 | 2.2 | 3.5 | 16.9 | 20.4 |
| Differential carrier, rear | DIF | 1.3 | 1 | 1.6 | 0.9 | 0.6 | 0.6 | 0.9 | 1.5 | 6.9 | 8.4 |
| Turbocharger | TUR | 4.8 | 3.7 | 6.1 | 3.3 | 2.2 | 2.4 | 3.4 | 5.5 | 25.9 | 31.4 |
| Air compressor | ACP | 5.5 | 4.2 | 6.9 | 3.7 | 2.5 | 2.7 | 3.9 | 6.5 | 29.4 | 35.9 |
| Alternator, 450 A oil-cooled | ALT | 7.1 | 5.5 | 9 | 4.9 | 3.3 | 3.6 | 5.1 | 8 | 38.5 | 46.5 |
| Hydraulic fan drive motor | FAN | 2.9 | 2.3 | 3.7 | 2 | 1.3 | 1.5 | 2.1 | 3.5 | 15.8 | 19.3 |
| Steering gear | STG | 2.1 | 1.6 | 2.6 | 1.4 | 1 | 1 | 1.5 | 2.5 | 11.2 | 13.7 |
| Engine, long block, diesel | ENG | 1.2 | 0 | 1.5 | 0 | 0.5 | 0.6 | 0.8 | 0 | 4.6 | 4.6 |
| Engine control module | ECM | 2.3 | 1.8 | 2.9 | 1.6 | 1.1 | 1.1 | 1.6 | 2.5 | 12.4 | 14.9 |
| HVAC compressor | HVC | 4.2 | 3.2 | 5.3 | 2.9 | 1.9 | 2.1 | 3 | 5 | 22.6 | 27.6 |
| Wheelchair ramp drive assembly | RMP | 3.4 | 2.6 | 4.2 | 2.3 | 1.5 | 1.7 | 2.4 | 4 | 18.1 | 22.1 |
| Entrance door actuator | DOR | 6.5 | 5 | 8.2 | 4.5 | 3 | 3.2 | 4.6 | 7.5 | 35 | 42.5 |
| Radiator / charge air cooler stack | CAC | 1.9 | 1.5 | 2.4 | 1.3 | 0.9 | 0.9 | 1.3 | 2 | 10.2 | 12.2 |
| CNG fuel pressure regulator | CPR | 0 | 3.9 | 0 | 3.5 | 0 | 0 | 0 | 6 | 7.4 | 13.4 |
| Members |   |   |   |   |   |   |   |   |   |   |   |
| Member | Code | Buses owned | Contingency | Active Fleet F | Ship days O | Forklift (Exhibit A, M-2) |   |   |   |   |   |
| Auburn Ravine Transit | ART | 25 | 4 | 21 | 1 | Yes |   |   |   |   |   |
| Cosumnes Community Transit | CCT | 20 | 3 | 17 | 1 | Yes |   |   |   |   |   |
| Feather River Transit | FRT | 29 | 5 | 24 | 2 | Yes |   |   |   |   |   |
| Putah Creek Transit | PCT | 18 | 2 | 16 | 1 | Yes |   |   |   |   |   |
| Mokelumne Hills Rides | MHR | 10 | 2 | 8 | 3 | No |   |   |   |   |   |
| Natomas Basin Shuttle | NBS | 11 | 0 | 11 | 1 | No |   |   |   |   |   |
| Bear River Lines | BRL | 16 | 3 | 13 | 2 | Yes |   |   |   |   |   |
| Dry Creek Transit District | DCT | 26 | 4 | 22 | 2 | Yes |   |   |   |   |   |
| Single numbers |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Symbol | Value | Unit |   | Source |   |   |   |   |   |   |
| Stand hours available | H | 1700 | hours/yr |   | K. Brooks, March 5, 2026 |   |   |   |   |   |   |
| Core return, bus to shop or dock | K | 3 | days |   | Workbook Notes A11 (text only) |   |   |   |   |   |   |
| Guarantee | g | 0.0125 | of fleet |   | Agreement 5.2 |   |   |   |   |   |   |
| Heavy Unit line |   | 400 | lb |   | Agreement 6.3: over this, forklift needed and one per type |   |   |   |   |   |   |
| Outside Work arrivals | λo | 12 | jobs/yr |   | RO log: 24 jobs in 24 months |   |   |   |   |   |   |
| Outside Work stand hours, average | ho | 12.44 | hours |   | RO log, 24 jobs |   |   |   |   |   |   |
| Outside Work stand hours, std dev | vo | 5.07 | hours |   | RO log, 24 jobs |   |   |   |   |   |   |
| Budget, Case 1 / 2 / 3 | B | 150,000 / 80,000 / 190,000 | \$ |   | L. Contreras, March 9, 2026 |   |   |   |   |   |   |
| Stand hours: the workbook averages were adopted by the committee and are used as they stand. The RO log does not reproduce them exactly (compare the two columns). See How firm for what the difference does. |   |   |   |   |   |   |   |   |   |   |   |
| Shop TAT is not used. It is what the stand managed in 2024-2025 with six Members. Bear River raises the load from about 75% to 87% and the wait for the stand roughly doubles. |   |   |   |   |   |   |   |   |   |   |   |
| RO log handling: RO-24098 is void (entered twice) and dropped. RO-24357, 24359 and 24360 were unfinished at the export and have no hours, so they are left out of the averages. Vendor std dev is not needed by the method. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Steps 1-4**

| Steps 1 to 4: in-between numbers for Cases 1 and 2 (seven Members) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Budget does not enter until Step 6, so these are the same for both cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. Shop load, and Step 2. Wait for the stand |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work | Code | λ, jobs/yr | h, hours | v, hours | Booked hours/yr | a, jobs per stand hour | a h | a (h²+v²) |   |   |   |   |   |   |   |
| Automatic transmission, 6-speed | TRN | 16.9 | 34 | 9.89 | 574.6 | 0.0099 | 0.338 | 12.4644 |   |   |   |   |   |   |   |
| Differential carrier, rear | DIF | 6.9 | 16.2 | 4.4 | 111.78 | 0.0041 | 0.0658 | 1.1438 |   |   |   |   |   |   |   |
| Turbocharger | TUR | 25.9 | 7.1 | 3.54 | 183.89 | 0.0152 | 0.1082 | 0.9589 |   |   |   |   |   |   |   |
| Air compressor | ACP | 29.4 | 4.7 | 1.38 | 138.18 | 0.0173 | 0.0813 | 0.415 |   |   |   |   |   |   |   |
| Alternator, 450 A oil-cooled | ALT | 38.5 | 4 | 1.55 | 154 | 0.0226 | 0.0906 | 0.4168 |   |   |   |   |   |   |   |
| Hydraulic fan drive motor | FAN | 15.8 | 6.9 | 2.91 | 109.02 | 0.0093 | 0.0641 | 0.5212 |   |   |   |   |   |   |   |
| Steering gear | STG | 11.2 | 4.9 | 1.15 | 54.88 | 0.0066 | 0.0323 | 0.1669 |   |   |   |   |   |   |   |
| Outside Work | OUT | 12 | 12.44 | 5.07 | 149.28 | 0.0071 | 0.0878 | 1.2738 |   |   |   |   |   |   |   |
| Sum |   |   |   |   | 1475.63 | 0.0921 | 0.868 | 17.3607 |   |   |   |   |   |   |   |
| Load ρ |   | 0.868 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A₂ |   | 17.3607 | stand hours |   |   |   |   |   |   |   |   |   |   |   |   |
| Average wait for the stand, w̄ |   | 65.7691 | stand hours |   |   |   |   |   |   |   |   |   |   |   |   |
| The same in calendar days |   | 14.121 | days |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3. Cores out, X (P(X = n) from the transform; average checked two ways) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | λ | Average turnaround incl. core return, days (13) | E\[X\] from (13) | E\[X\] from transform | Variance of X | n=0 | n=1 | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 |
| Automatic transmission, 6-speed | TRN | 16.9 | 24.421 | 1.1307 | 1.1307 | 1.7072 | 0.3921 | 0.3147 | 0.163 | 0.0737 | 0.0321 | 0.0139 | 0.006 | 0.0026 | 0.0011 |
| Differential carrier, rear | DIF | 6.9 | 20.5992 | 0.3894 | 0.3894 | 0.4842 | 0.7046 | 0.2236 | 0.0548 | 0.013 | 0.0031 | 0.0007 | 0.0002 | 0 | 0 |
| Turbocharger | TUR | 25.9 | 18.6454 | 1.3231 | 1.3231 | 2.6573 | 0.3905 | 0.2791 | 0.1532 | 0.082 | 0.044 | 0.0237 | 0.0127 | 0.0068 | 0.0037 |
| Air compressor | ACP | 29.4 | 18.1301 | 1.4603 | 1.4603 | 3.1764 | 0.3699 | 0.2714 | 0.1554 | 0.0877 | 0.0498 | 0.0283 | 0.0161 | 0.0092 | 0.0052 |
| Alternator, 450 A oil-cooled | ALT | 38.5 | 17.9798 | 1.8965 | 1.8965 | 4.8395 | 0.3034 | 0.2554 | 0.1631 | 0.1021 | 0.0645 | 0.0409 | 0.0259 | 0.0164 | 0.0104 |
| Hydraulic fan drive motor | FAN | 15.8 | 18.6025 | 0.8053 | 0.8053 | 1.3014 | 0.5297 | 0.2742 | 0.1149 | 0.0475 | 0.0197 | 0.0082 | 0.0034 | 0.0014 | 0.0006 |
| Steering gear | STG | 11.2 | 18.1731 | 0.5576 | 0.5576 | 0.8067 | 0.6287 | 0.2472 | 0.0826 | 0.0276 | 0.0092 | 0.0031 | 0.001 | 0.0003 | 0.0001 |
| Engine, long block, diesel | ENG | 4.6 | 55 | 0.6932 | 0.6932 | 0.6932 | 0.5 | 0.3466 | 0.1201 | 0.0278 | 0.0048 | 0.0007 | 0.0001 | 0 | 0 |
| Engine control module | ECM | 12.4 | 37 | 1.257 | 1.257 | 1.257 | 0.2845 | 0.3576 | 0.2248 | 0.0942 | 0.0296 | 0.0074 | 0.0016 | 0.0003 | 0 |
| HVAC compressor | HVC | 22.6 | 27 | 1.6718 | 1.6718 | 1.6718 | 0.1879 | 0.3141 | 0.2626 | 0.1463 | 0.0612 | 0.0204 | 0.0057 | 0.0014 | 0.0003 |
| Wheelchair ramp drive assembly | RMP | 18.1 | 32 | 1.5868 | 1.5868 | 1.5868 | 0.2046 | 0.3246 | 0.2576 | 0.1362 | 0.054 | 0.0172 | 0.0045 | 0.001 | 0.0002 |
| Entrance door actuator | DOR | 35 | 21 | 2.0137 | 2.0137 | 2.0137 | 0.1335 | 0.2688 | 0.2707 | 0.1817 | 0.0915 | 0.0368 | 0.0124 | 0.0036 | 0.0009 |
| Radiator / charge air cooler stack | CAC | 10.2 | 24 | 0.6707 | 0.6707 | 0.6707 | 0.5114 | 0.343 | 0.115 | 0.0257 | 0.0043 | 0.0006 | 0.0001 | 0 | 0 |
| CNG fuel pressure regulator | CPR | 7.4 | 30 | 0.6082 | 0.6082 | 0.6082 | 0.5443 | 0.3311 | 0.1007 | 0.0204 | 0.0031 | 0.0004 | 0 | 0 | 0 |
| Step 4. Units owed, E\[D\], for each Pool shelf level k |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Code | K (highest level searched) | k=0 | k=1 | k=2 | k=3 | k=4 | k=5 | k=6 | k=7 | k=8 | k=9 | k=10 | k=11 | k=12 |
| Automatic transmission, 6-speed | TRN | 9 | 1.1307 | 0.5228 | 0.2297 | 0.0995 | 0.0429 | 0.0185 | 0.008 | 0.0035 | 0.0015 | 0.0006 | 0.0003 | 0.0001 | 0.0001 |
| Differential carrier, rear | DIF | 5 | 0.3894 | 0.0941 | 0.0223 | 0.0053 | 0.0012 | 0.0003 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 |
| Turbocharger | TUR | 12 | 1.3231 | 0.7136 | 0.3832 | 0.206 | 0.1108 | 0.0596 | 0.032 | 0.0172 | 0.0093 | 0.005 | 0.0027 | 0.0014 | 0.0008 |
| Air compressor | ACP | 13 | 1.4603 | 0.8303 | 0.4716 | 0.2683 | 0.1527 | 0.0869 | 0.0494 | 0.0281 | 0.016 | 0.0091 | 0.0052 | 0.003 | 0.0017 |
| Alternator, 450 A oil-cooled | ALT | 16 | 1.8965 | 1.1999 | 0.7587 | 0.4805 | 0.3044 | 0.1929 | 0.1222 | 0.0774 | 0.0491 | 0.0311 | 0.0197 | 0.0125 | 0.0079 |
| Hydraulic fan drive motor | FAN | 8 | 0.8053 | 0.335 | 0.1388 | 0.0576 | 0.0239 | 0.0099 | 0.0041 | 0.0017 | 0.0007 | 0.0003 | 0.0001 | 0.0001 | 0 |
| Steering gear | STG | 7 | 0.5576 | 0.1864 | 0.0623 | 0.0208 | 0.007 | 0.0023 | 0.0008 | 0.0003 | 0.0001 | 0 | 0 | 0 | 0 |
| Engine, long block, diesel | ENG | 5 | 0.6932 | 0.1931 | 0.0397 | 0.0064 | 0.0008 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Engine control module | ECM | 6 | 1.257 | 0.5415 | 0.1836 | 0.0505 | 0.0116 | 0.0023 | 0.0004 | 0.0001 | 0 | 0 | 0 | 0 | 0 |
| HVAC compressor | HVC | 7 | 1.6718 | 0.8597 | 0.3618 | 0.1264 | 0.0374 | 0.0095 | 0.0021 | 0.0004 | 0.0001 | 0 | 0 | 0 | 0 |
| Wheelchair ramp drive assembly | RMP | 7 | 1.5868 | 0.7914 | 0.3206 | 0.1074 | 0.0303 | 0.0074 | 0.0016 | 0.0003 | 0.0001 | 0 | 0 | 0 | 0 |
| Entrance door actuator | DOR | 8 | 2.0137 | 1.1472 | 0.5495 | 0.2225 | 0.0771 | 0.0232 | 0.0062 | 0.0015 | 0.0003 | 0.0001 | 0 | 0 | 0 |
| Radiator / charge air cooler stack | CAC | 5 | 0.6707 | 0.182 | 0.0364 | 0.0057 | 0.0007 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CNG fuel pressure regulator | CPR | 4 | 0.6082 | 0.1525 | 0.0279 | 0.004 | 0.0005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Step 1 and 2 for the other shop loads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run |   | ρ | A₂, stand hours | w̄, stand hours | w̄, days |   |   |   |   |   |   |   |   |   |   |
| What-if 3A |   | 0.6255 | 5.6797 | 7.5828 | 1.6281 |   |   |   |   |   |   |   |   |   |   |
| What-if 3B |   | 0.8964 | 17.9761 | 86.7514 | 16.1552 |   |   |   |   |   |   |   |   |   |   |
| Case 3 |   | 1.0335 | stop | stop | stop |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Step 5 example**

| Step 5 worked through: air compressor at Feather River, Pool shelf k = 4 (Case 2) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Share λij/λi | 0.2347 |   |   |   |   |   |   |   |   |   |   |   |
| Average in transit λij Oj/365 | 0.0378 |   |   |   |   |   |   |   |   |   |   |   |
| E\[D\] at this k (Step 4) | 0.1527 |   |   |   |   |   |   |   |   |   |   |   |
|   | n=0 | n=1 | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | n=8 | n=9 | n=10 | n=11 |
| P(D = n), units owed, all Members | 0.9342 | 0.0283 | 0.0161 | 0.0092 | 0.0052 | 0.003 | 0.0017 | 0.001 | 0.0005 | 0.0003 | 0.0002 | 0.0001 |
| P(B = n), of those, owed to FRT | 0.9726 | 0.0209 | 0.0049 | 0.0012 | 0.0003 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 |
| P(T = n), in transit to FRT | 0.9629 | 0.0364 | 0.0007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P(N = n), on the way to FRT | 0.9366 | 0.0555 | 0.0062 | 0.0013 | 0.0003 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 |
| P(N &gt; s), s = n | 0.0634 | 0.0079 | 0.0017 | 0.0004 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | s=0 | s=1 | s=2 | s=3 | s=4 |   |   |   |   |   |   |   |
| E\[W\] for shelf level s at FRT | 0.0736 | 0.0102 | 0.0023 | 0.0005 | 0.0001 |   |   |   |   |   |   |   |
| The same from the listing | 0.0736 | 0.0102 | 0.0023 | 0.0005 | 0.0001 |   |   |   |   |   |   |   |
| Case 2 puts 1 on the Feather River shelf, so E\[W\] for this unit and Member is the s = 1 figure. It is the ACP, FRT entry on the Case 2 sheet. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Step 5 tables**

| Step 5: expected buses waiting E\[W\] for every unit, Member, Pool shelf level k and Member shelf level s (seven Members) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Section 6 equations (25) and (26). Shown for k up to the highest level searched (at most 12) and s up to 5, before any storage limit. |   |   |   |   |   |   |   |   |   |   |
| Unit | Member | Share λij/λi | In transit λij Oj/365 | k | s=0 | s=1 | s=2 | s=3 | s=4 | s=5 |
| TRN | ART | 0.1834 | 0.0085 | 0 | 0.2159 | 0.0289 | 0.0036 | 0.0004 | 0.0001 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 1 | 0.1044 | 0.0127 | 0.0016 | 0.0002 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 2 | 0.0506 | 0.0055 | 0.0007 | 0.0001 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 3 | 0.0267 | 0.0024 | 0.0003 | 0 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 4 | 0.0164 | 0.0011 | 0.0001 | 0 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 5 | 0.0119 | 0.0005 | 0.0001 | 0 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 6 | 0.01 | 0.0002 | 0 | 0 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 7 | 0.0091 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 8 | 0.0088 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | ART | 0.1834 | 0.0085 | 9 | 0.0086 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 0 | 0.1672 | 0.0178 | 0.0018 | 0.0002 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 1 | 0.0808 | 0.0078 | 0.0008 | 0.0001 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 2 | 0.0392 | 0.0034 | 0.0003 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 3 | 0.0207 | 0.0015 | 0.0001 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 4 | 0.0127 | 0.0007 | 0.0001 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 5 | 0.0092 | 0.0003 | 0 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 6 | 0.0077 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 7 | 0.0071 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 8 | 0.0068 | 0 | 0 | 0 | 0 | 0 |
| TRN | CCT | 0.142 | 0.0066 | 9 | 0.0067 | 0 | 0 | 0 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 0 | 0.2895 | 0.049 | 0.0076 | 0.0012 | 0.0002 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 1 | 0.1457 | 0.0217 | 0.0033 | 0.0005 | 0.0001 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 2 | 0.0763 | 0.0095 | 0.0014 | 0.0002 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 3 | 0.0455 | 0.0043 | 0.0006 | 0.0001 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 4 | 0.0321 | 0.002 | 0.0003 | 0 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 5 | 0.0263 | 0.001 | 0.0001 | 0 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 6 | 0.0238 | 0.0006 | 0.0001 | 0 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 7 | 0.0227 | 0.0004 | 0 | 0 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 8 | 0.0223 | 0.0003 | 0 | 0 | 0 | 0 |
| TRN | FRT | 0.2367 | 0.0219 | 9 | 0.0221 | 0.0003 | 0 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 0 | 0.1532 | 0.0151 | 0.0014 | 0.0001 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 1 | 0.0741 | 0.0066 | 0.0006 | 0.0001 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 2 | 0.0359 | 0.0029 | 0.0003 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 3 | 0.019 | 0.0013 | 0.0001 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 4 | 0.0116 | 0.0006 | 0 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 5 | 0.0084 | 0.0002 | 0 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 6 | 0.0071 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 7 | 0.0065 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 8 | 0.0062 | 0 | 0 | 0 | 0 | 0 |
| TRN | PCT | 0.1302 | 0.006 | 9 | 0.0061 | 0 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 0 | 0.1052 | 0.0071 | 0.0004 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 1 | 0.0548 | 0.0031 | 0.0002 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 2 | 0.0305 | 0.0014 | 0.0001 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 3 | 0.0197 | 0.0006 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 4 | 0.0151 | 0.0003 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 5 | 0.013 | 0.0002 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 6 | 0.0122 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 7 | 0.0118 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 8 | 0.0116 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | MHR | 0.0828 | 0.0115 | 9 | 0.0116 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 0 | 0.1114 | 0.0082 | 0.0006 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 1 | 0.0539 | 0.0036 | 0.0002 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 2 | 0.0261 | 0.0016 | 0.0001 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 3 | 0.0138 | 0.0007 | 0 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 4 | 0.0084 | 0.0003 | 0 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 5 | 0.0061 | 0.0001 | 0 | 0 | 0 | 0 |
| TRN | NBS | 0.0947 | 0.0044 | 6 | 0.0051 | 0.0001 | 0 | 0 | 0 | 0 |

… (753 more rows in the original file)

**Sheet: Step 6**

| Step 6: the search |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | Cases 1 and 2 | 3A | 3B |   |   |   |   |   |   |   |   |   |   |   |   |
| Yes/no columns y (27) | 126 | 97 | 150 |   |   |   |   |   |   |   |   |   |   |   |   |
| Yes/no columns z (28) | 2243 | 1759 | 3177 |   |   |   |   |   |   |   |   |   |   |   |   |
| Whole-number columns n | 14 | 14 | 14 |   |   |   |   |   |   |   |   |   |   |   |   |
| Already spent on owned stock, \$ | 170040 | 170040 | 170040 |   |   |   |   |   |   |   |   |   |   |   |   |
| What each search should return |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case and run | Goal value | Lower bound | Unit | Finished? | Nodes (guide only) |   |   |   |   |   |   |   |   |   |   |
| Case 1, run A (total) | 1.1533 | 1.1533 | buses | yes | 82 |   |   |   |   |   |   |   |   |   |   |
| Case 2, run A (total) | impossible |   |   | yes |   |   |   |   |   |   |   |   |   |   |   |
| Case 2, run B (worst) | 1.8016 | 1.8016 | % of fleet | yes | 116 |   |   |   |   |   |   |   |   |   |   |
| Case 2, run C (total) | 1.9012 | 1.9012 | buses | yes | 45 |   |   |   |   |   |   |   |   |   |   |
| Case 2, run D (money) | 132.11 | 132.11 | \$ thousand | yes | 11662 |   |   |   |   |   |   |   |   |   |   |
| 3A, run A (total) | 0.9541 | 0.9541 | buses | yes | 1 |   |   |   |   |   |   |   |   |   |   |
| 3B, run A (total) | 1.5437 | 1.5437 | buses | yes | 149 |   |   |   |   |   |   |   |   |   |   |
| Extra budgets, seven Members |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Budget | Result | Spent | Total buses waiting | Worst Member, % | Closed to 0.0001%? | Run time, seconds | TRN | DIF | TUR | ACP | ALT | FAN | STG | ENG | ECM |
| 0 | NOT MET | 0 | 4.8732 | 4.6337 | yes | 0.2194 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 60000 | NOT MET | 59950 | 2.2571 | 2.1563 | yes | 8.1259 | 0 | 0 | 2 | 4 | 3 | 0 | 2 | 0 | 2 |
| 80000 | NOT MET | 79550 | 1.9012 | 1.8016 | yes | 6.222 | 0 | 0 | 2 | 4 | 3 | 1 | 2 | 0 | 3 |
| 100000 | NOT MET | 99680 | 1.6566 | 1.5315 | yes | 23.404 | 0 | 0 | 3 | 5 | 5 | 2 | 2 | 0 | 2 |
| 120000 | NOT MET | 119730 | 1.431 | 1.3269 | yes | 3.6197 | 0 | 1 | 4 | 5 | 5 | 2 | 2 | 0 | 3 |
| 135000 | MET | 134840 | 1.3144 | 1.246 | no, 3.0% gap | 10.6259 | 0 | 1 | 4 | 6 | 5 | 2 | 3 | 0 | 3 |
| 150000 | MET | 149490 | 1.1533 | 1.2498 | yes | 2.7312 | 0 | 1 | 5 | 8 | 7 | 3 | 3 | 0 | 3 |
| 180000 | MET | 179790 | 0.9551 | 1.2435 | yes | 1.8548 | 0 | 1 | 6 | 8 | 8 | 4 | 3 | 0 | 3 |
| 220000 | MET | 219920 | 0.747 | 1.2271 | yes | 0.5678 | 0 | 1 | 7 | 9 | 9 | 3 | 3 | 1 | 4 |
| Unit columns = number to buy. Run times are for runs A to C on one processor. At \$135,000 the search stops at its node limit with a usable plan; another program version may return a slightly different list there, so do not use that line as an exact test. Budgets between about \$129,000 and \$134,000 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop tests: the program must print the message and no list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change to make | Expected message |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 3 as asked | SHOP OVERLOADED: 1757 hours of work a year, 1700 available |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 2 with stand hours set to 1,480 (load 0.997) | SHOP TOO CLOSE TO FULL to give a dependable answer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 2 with the forklift field blank for NBS | INPUT ERROR: forklift, row 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 2 with stand hours std dev blank for TRN | INPUT ERROR: stand hours std dev, row 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: How firm**

| How firm are Cases 1 and 2? The same lists, with one input moved |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Percent of Active Fleet waiting. The lists and shelves are held as they are on the Case sheets. |   |   |   |   |   |   |   |   |   |
| Case 1 list |   |   |   |   |   |   |   |   |   |
| Change | Shop load | ART | CCT | FRT | PCT | MHR | NBS | BRL | Members over 1.25% |
| As planned | 0.868 | 0.0092 | 0.0082 | 0.0124 | 0.0087 | 0.0125 | 0.0111 | 0.0124 | 0 |
| One week of stand time lost (1,664 hours) | 0.8868 | 0.0105 | 0.0098 | 0.0137 | 0.0105 | 0.0134 | 0.013 | 0.0136 | 4 |
| 50 more stand hours (1,750) | 0.8432 | 0.0083 | 0.0071 | 0.0116 | 0.0075 | 0.0118 | 0.0098 | 0.0116 | 0 |
| 100 fewer stand hours (1,600) | 0.9223 | 0.0177 | 0.0181 | 0.0207 | 0.0195 | 0.0184 | 0.0226 | 0.0198 | 7 |
| All removals 5% higher | 0.907 | 0.0142 | 0.0139 | 0.0175 | 0.0148 | 0.0163 | 0.0178 | 0.017 | 7 |
| All removals 5% lower | 0.829 | 0.0073 | 0.0062 | 0.0105 | 0.0066 | 0.0108 | 0.0087 | 0.0106 | 0 |
| Stand hours per job straight from the RO log | 0.8484 | 0.0083 | 0.0071 | 0.0116 | 0.0075 | 0.0119 | 0.0099 | 0.0117 | 0 |
| No Outside Work | 0.7802 | 0.0076 | 0.0063 | 0.011 | 0.0066 | 0.0114 | 0.0089 | 0.0111 | 0 |
| Case 2 list |   |   |   |   |   |   |   |   |   |
| Change | Shop load | ART | CCT | FRT | PCT | MHR | NBS | BRL | Members over 1.25% |
| As planned | 0.868 | 0.0171 | 0.0168 | 0.018 | 0.0159 | 0.0178 | 0.0177 | 0.0179 | 7 |
| One week of stand time lost (1,664 hours) | 0.8868 | 0.0208 | 0.0203 | 0.0208 | 0.0193 | 0.0196 | 0.0212 | 0.0204 | 7 |
| 50 more stand hours (1,750) | 0.8432 | 0.0143 | 0.0141 | 0.016 | 0.0133 | 0.0164 | 0.0149 | 0.016 | 7 |
| 100 fewer stand hours (1,600) | 0.9223 | 0.0369 | 0.0356 | 0.0335 | 0.0337 | 0.0285 | 0.0365 | 0.0322 | 7 |
| All removals 5% higher | 0.907 | 0.029 | 0.0282 | 0.0275 | 0.0267 | 0.0246 | 0.0291 | 0.0267 | 7 |
| All removals 5% lower | 0.829 | 0.0123 | 0.0121 | 0.0142 | 0.0115 | 0.0148 | 0.0129 | 0.0143 | 4 |
| Stand hours per job straight from the RO log | 0.8484 | 0.0145 | 0.0143 | 0.0161 | 0.0135 | 0.0165 | 0.0151 | 0.0162 | 7 |
| No Outside Work | 0.7802 | 0.012 | 0.0119 | 0.0144 | 0.0112 | 0.0153 | 0.0127 | 0.0146 | 4 |
| The shop is the sensitive part. At 87% load a small loss of stand time makes the queue grow quickly, so Case 1 is best described as "meets the guarantee if the shop holds its hours", not as a comfortable pass. |   |   |   |   |   |   |   |   |   |

## Section\_6\_Computational\_Method.docx

[Open the file](output/Section_6_Computational_Method.docx) · Word document, 53 KB

#### For Helen and Marisol: what the three cases come out to

*Take this page out before Section 6 goes into the model document.*

| Case                          | Money     | Does it meet the 1.25% guarantee?     | Buy                      | Buses waiting, by Member (% of Active Fleet) |
|-------------------------------|-----------|---------------------------------------|--------------------------|----------------------------------------------|
| 1\. Seven Members, both draws | \$150,000 | Yes, with no room to spare            | 46 units, \$149,490      | 0.82% to 1.25%                               |
| 2\. Seven Members, July only  | \$80,000  | No, not for any Member                | 25 units, \$79,550       | 1.59% to 1.80%                               |
| 3\. With Dry Creek            | \$190,000 | No valid plan: the shop is overloaded | Nothing to recommend yet | Keeps growing                                |

**Case 2 is the July PO,** and Lori can write it now from the July PO sheet. All 25 units are also in the Case 1 list, so none is wasted. But Agreement 5.3 applies: before the plan takes effect, every Member must be told in writing its expected figure and the money needed, which is **\$132,110** (\$52,110 more than the July draw). That holds even if January comes through, because Case 1 starts only when the January units are on the shelf.

**Case 1 passes only if the shop holds its hours.** One lost week of stand time puts four Members over. It has \$510 to spare, and the price quotes run out in December, before the January money arrives.

**Case 3 has no plan at any price.** With Dry Creek the shop has about 1,757 hours of work a year and 1,700 hours to do it in, so the queue keeps growing. If they join and nothing else changes, I estimate the seven existing Members at 1.3–1.4% in the first year, 2.6–4.0% in the second and 4.4–7.7% in the third. (Agreement 9.2 requires an estimate before the vote.) It can work if about 260 hours a year come off the stand. Sending transmissions to a vendor would do it, if the vendor takes no more than about 100 days, but we have no quote. Ending the outside work is not enough by itself.

#### 6. Computational method

##### 6.1 What a run does

A run takes the inputs in 6.2 and one budget. It returns either a stock list or a plain statement that there isn’t one. The steps, in order:

| Step | What it works out                                                                     | Where |
|------|---------------------------------------------------------------------------------------|-------|
| 0    | Are the inputs complete and sensible?                                                 | 6.3   |
| 1    | How much of the shop’s stand time is booked. Stop if it is all booked                 | 6.4   |
| 2    | How long a core waits for the stand                                                   | 6.4   |
| 3    | For each unit, the chance that 0, 1, 2, … cores are out (*X_(i)*)                     | 6.5   |
| 4    | For each Pool shelf level, how many units the Pool owes (*D_(i)*)                     | 6.6   |
| 5    | For each Member and shelf level, the average number of buses waiting, E\[ *W_(ij)* \] | 6.6   |
| 6    | The search: which stock list is best for this budget                                  | 6.7   |

Steps 1 to 5 do not use the budget. Work them out once and keep them while only the budget changes.

**Last year’s script (stock_calc_2025.py) is not this method and should not be ported.** It runs on the new workbook and prints a list, but:

- It takes shop turnaround from the Avg shop TAT column. That is what the stand managed in 2024–2025 with six Members. Turnaround depends on how busy the stand is, so here it is an answer (Step 2), not an input. The script would print a normal-looking list for Case 3.

- It treats cores in the shop as if they did not hold each other up. They share one line, so they bunch.

- It does not know about the guarantee, the storage limits or Agreement 5.4.

For Case 2 its list looks like 1.06 buses waiting. Worked out properly, the same list gives 2.06, and Mokelumne Hills is at 2.61% where this method gets 1.78%.

##### 6.2 Inputs

Notation is that of Section 3, with these additions. **NEW** marks what the Pool Parameters workbook does not hold today and needs a field for. A year is 365 calendar days throughout.

| Symbol           | Meaning                                                 | Unit             | Where it comes from                                                                           |
|------------------|---------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------------|
| *λ_(ij)*         | removals of unit *i* at Member *j*                      | per year         | Removals sheet. 0 = does not run it. For Dry Creek, the Form M-2 24-month counts divided by 2 |
| *c_(i)*          | purchase cost                                           | \$               | Units, Unit cost                                                                              |
| *e_(i)*          | number already owned                                    | units            | Asset register: count the rows with Status ACTIVE, wherever they are                          |
| *O_(j)*          | ship days, Pool to Member                               | calendar days    | Members, Ship days                                                                            |
| *F_(j)*          | Active Fleet                                            | buses            | Members: Buses owned less contingency fleet (Agreement 1.1)                                   |
| *R_(i)*          | vendor turnaround, dock to Pool shelf                   | calendar days    | Units, Avg vendor TAT. Vendor units only                                                      |
| *h_(i)*          | average stand time per job                              | stand hours      | Units, Avg stand hours. Shop units only                                                       |
| *v_(i)*          | standard deviation of stand time per job                | stand hours      | **NEW** column on Units. RO log, see below                                                    |
| *K*              | core return, bus to shop or dock                        | calendar days    | **NEW** field: 3. Today it is only a sentence on the Notes sheet                              |
| *H*              | stand hours available                                   | hours per year   | **NEW** field: 1,700 (K. Brooks, March 5, 2026)                                               |
| *λ_(o)*          | Outside Work jobs                                       | per year         | **NEW** field: 12. RO log, 24 jobs in 24 months                                               |
| *h_(o)*, *v_(o)* | Outside Work stand time, average and standard deviation | stand hours      | **NEW** fields: 12.44 and 5.07. RO log                                                        |
| *g*              | guarantee                                               | share of *F_(j)* | **NEW** field: 0.0125 (Agreement 5.2)                                                         |
| forklift         | has a forklift on site                                  | yes / no         | **NEW** column on Members. Agreement Exhibit A, or Form M-2                                   |
| weight           | unit weight                                             | lb               | Units, Weight. Over 400 lb is a Heavy Unit (Agreement 6.3)                                    |
| *B*              | budget                                                  | \$               | **NEW** field, entered for each run                                                           |

**Standard deviations from the RO log.** Drop rows marked VOID and rows with no Stand_Hours (not finished at the export). An Owner starting with OUTSIDE is Outside Work, taken as one group whatever the unit. Group the rest by Unit_Code. Use the sample standard deviation (divide by *n* − 1, STDEV.S in Excel). For CY2024–2025, in hours: TRN 9.89, DIF 4.40, TUR 3.54, ACP 1.38, ALT 1.55, FAN 2.91, STG 1.15.

**Not used:** Avg shop TAT, and Vendor TAT std dev. When vendors are never backed up, only their average matters.

**Members joining or leaving** means adding or removing one Removals column and one Members row. **A unit moving between the shop and a vendor** means changing Rebuilt by and filling in *R_(i)*, or *h_(i)* and *v_(i)*. Nothing else changes by hand.

In Section 7, “rebuild times” now means average stand hours and vendor turnaround. Shop turnaround is worked out, not read in.

##### 6.3 Step 0: check the inputs

Stop with INPUT ERROR, naming the field, if anything needed is blank or not a number. A blank is never a zero. Also stop if: a removal rate, ship days or standard deviation is negative; a cost, weight, Active Fleet, *H* or *h_(o)* is zero or less; *h_(i)* is zero or less for a shop unit, or *R_(i)* for a vendor unit; or a Member appears on one sheet and not the other. If no Member runs a unit, keep what is owned on the Pool shelf, buy none, and count no buses waiting for it.

##### 6.4 Steps 1 and 2: the shop

The stand works on one job at a time in the order received, and Outside Work is in the same line. First add up the removals of each unit, then turn them into jobs per **stand hour**. Sums over “shop” run over every unit rebuilt in the shop plus Outside Work.

*λ_(i)* = Σ*_(j)* *λ_(ij)* removals per year (8)

*a_(i)* = *λ_(i)* / *H*, *a_(o)* = *λ_(o)* / *H* jobs per stand hour (9)

*ρ* = Σ*_(shop)* *a* *h* load: the share of stand time booked, no unit (10)

**If** *ρ* **≥ 1, stop: SHOP OVERLOADED** (6.9). Work arrives faster than it can be done, the queue has no long-run average, and no stock list at any budget has an answer. Otherwise

*A₂* = Σ*_(shop)* *a* ( *h*² + *v*² ) stand hours (11)

*w̄* = *A₂* / ( 2 ( 1 − *ρ* ) ) average wait for the stand, in stand hours (12)

To turn stand hours into calendar days, multiply by 365 / *H* (0.2147 for 1,700 hours). The average number of cores out must then come to

E\[ *X_(i)* \] = *λ_(i)* ( *K* / 365 + ( *w̄* + *h_(i)* ) / *H* ) for a shop unit, *λ_(i)* ( *K* + *R_(i)* ) / 365 for a vendor unit. (13)

Equation (13) is the check on Step 3.

##### 6.5 Step 3: how many cores are out

The average alone is not enough. Expected buses waiting depends on how often many cores are out at once, so we need the whole distribution of *X_(i)*. The method packs that distribution into *N* = 2,048 complex numbers, one formula each, and unpacks it with one inverse fast Fourier transform. For *m* = 0, 1, …, *N* − 1 let

*u_(m)* = 1 − exp( −2π√(−1) *m* / *N* ).

**Vendor unit.** Every core starts its turnaround at once, so

*G_(im)* = exp( −*λ_(i)* ( *K* + *R_(i)* ) *u_(m)* / 365 ). (14)

**Shop unit.** The core rides the courier, waits for the stand, then is worked on. Stand time is described by its average *h* and standard deviation *v* through

*Φ*( *s*; *h*, *v* ) = ( 1 + *s* *v*² / *h* ) to the power −*h*² / *v*² (if *v* = 0: exp( −*s* *h* ) ) (15)

*s_(m)* = *λ_(i)* *u_(m)* / *H*, *β_(m)* = Σ*_(shop)* *a* ( 1 − *Φ*( *s_(m)*; *h*, *v* ) ) both per stand hour (16)

*ω₀* = 1, *ω_(m)* = ( 1 − *ρ* ) *s_(m)* / ( *s_(m)* − *β_(m)* ) for *m* ≥ 1 (17)

*G_(im)* = exp( −*λ_(i)* *K* *u_(m)* / 365 ) · *ω_(m)* · *Φ*( *s_(m)*; *h_(i)*, *v_(i)* ). (18)

In (16) the sum is over all shop work, because unit *i* waits behind everything. The three parts of (18) are the courier, the wait and the job itself. Then, for both kinds of unit,

P( *X_(i)* = *n* ) = real part of numpy.fft.ifft( *G_(i)* )\[ *n* \], *n* = 0, …, *N* − 1. (19)

Set negatives (about 10⁻¹⁷, rounding only) to zero. The average Σ *n* P( *X_(i)* = *n* ) must match (13) to 0.00001. If P( *X_(i)* ≥ 1,024 ) is more than 10⁻⁹, the distribution does not fit: stop with SHOP TOO CLOSE TO FULL.

##### 6.6 Steps 4 and 5: units owed and buses waiting

**Step 4.** For each Pool shelf level *k* = 0, 1, 2, … (that is, *s_(i0)* = *k*), from equation (1):

P( *D_(i)* = 0 ) = P( *X_(i)* ≤ *k* ), P( *D_(i)* = *d* ) = P( *X_(i)* = *k* + *d* ) for *d* ≥ 1 (20)

E\[ *D_(i)* \] = E\[ *X_(i)* \] − Σ*_(n\<k)* P( *X_(i)* \> *n* ) units (21)

**Step 5.** For each Member *j* that runs unit *i*, *N_(ij)* in equation (2) has two parts. Requests are filled in order, so each unit owed belongs to Member *j* with chance *q* = *λ_(ij)* / *λ_(i)*. Call the Member’s share of the units owed *Y*, and the units already released and on the courier *Z*, which averages *μ* = *λ_(ij)* *O_(j)* / 365 units:

P( *Y* = *b* ) = Σ*_(d≥b)* P( *D_(i)* = *d* ) · C( *d*, *b* ) *q*^(b) ( 1 − *q* )^(d−b) scipy.stats.binom (22)

P( *Z* = *b* ) = e^(−μ) *μ*^(b) / *b*! scipy.stats.poisson (23)

P( *N_(ij)* = *n* ) = Σ*_(b=0..n)* P( *Y* = *b* ) P( *Z* = *n* − *b* ) numpy.convolve (24)

Average buses waiting with *s* units on the Member’s shelf, starting from none and adding one at a time:

E\[ *W_(ij)* \| *k*, 0 \] = *q* E\[ *D_(i)* \] + *μ* buses (25)

E\[ *W_(ij)* \| *k*, *s* + 1 \] = E\[ *W_(ij)* \| *k*, *s* \] − P( *N_(ij)* \> *s* ) (26)

Store these as one table per unit and Member, with a row for each *k* and a column for each *s*. The figure must fall as *k* or *s* rises. As *s* rises, each drop must be smaller than the one before. Do not replace (22) with a Poisson distribution of the same average. That understates the bunching.

##### 6.7 Step 6: the search

Adding the best unit per dollar, one at a time, does not work here. A unit on the Pool shelf and a unit on a Member’s shelf change each other’s worth, and the guarantee ties all the units together. Use the mixed-integer solver in scipy (scipy.optimize.milp, which is HiGHS: free, no licence).

**6a. Levels to consider.** Highest Pool level *K_(i)*: the smallest *k* with P( *X_(i)* \> *k* ) \< 0.0005, or *e_(i)* if that is larger. Highest Member level, for each *j* and *k*: go up from 0 while the next unit takes at least 0.0005 off E\[ *W_(ij)* \]. For a Heavy Unit stop at 1 if the Member has a forklift and at 0 if not (constraint 7). A Member that does not run the unit gets no columns.

**6b. Columns and rows.** For each unit *i*: a yes/no column *y_(ik)* for each Pool level; a yes/no column *z_(ijks)* for each Member, Pool level and Member level; and a whole-number column *n_(i)*, the total owned.

Σ*_(k)* *y_(ik)* = 1 for every *i* one Pool level (27)

Σ*_(s)* *z_(ijks)* = *y_(ik)* for every *i*, *j*, *k* one Member level, under the chosen Pool level (28)

*n_(i)* = Σ*_(k)* *k* *y_(ik)* + Σ*_(j)* Σ*_(k)* Σ*_(s)* *s* *z_(ijks)* (29)

Buses waiting at Member *j* is then *V_(j)* = Σ E\[ *W_(ij)* \| *k*, *s* \] *z_(ijks)*, summed over *i*, *k* and *s*. No sell-down (5) is *n_(i)* ≥ *e_(i)*. Budget (4) is Σ*_(i)* *c_(i)* *n_(i)* ≤ *B* + Σ*_(i)* *c_(i)* *e_(i)*. Enter money in thousands of dollars and Members’ figures in percent of Active Fleet, so the solver sees numbers of similar size. Keep units and Members in workbook order.

**6c. After every search,** round the columns, read off the stock levels, and work out spending and buses waiting again from the Step 5 tables. Report those, not the solver’s own figures.

**6d. Which search, in what order.** Let *G* = 100 *g* = 1.25.

| Run | Make as small as possible                    | Subject to                                                                      | When                                                                                       |
|-----|----------------------------------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| A   | total buses waiting, Σ*_(j)* *V_(j)*         | (4), (5), (7), and 100 *V_(j)* / *F_(j)* ≤ *G* for every *j*                    | Always first. If it finds a plan: **guarantee met**, finished                              |
| B   | *t*, the worst-served Member’s percent       | (4), (5), (7), and 100 *V_(j)* / *F_(j)* ≤ *t* for every *j* (30)               | If A finds none. Agreement 5.4                                                             |
| C   | total buses waiting, Σ*_(j)* *V_(j)*         | (4), (5), (7), and 100 *V_(j)* / *F_(j)* ≤ the larger of *G* and the *t* from B | After B. Its plan is the answer. If it finds none, use B’s plan                            |
| D   | money, Σ*_(i)* *c_(i)* ( *n_(i)* − *e_(i)* ) | (5), (7), and 100 *V_(j)* / *F_(j)* ≤ *G* for every *j*; no budget              | When the guarantee is not met: the “amount of money that would be needed” in Agreement 5.3 |

Allow 0.0000001 on the right-hand side of the Member limits in A, C and D, so that run C does not reject B’s own plan through rounding. Run D does not depend on the budget, so do it once for a set of inputs and keep it. If the budget is at least D’s cost and A finds nothing before its node limit, use D’s plan and report the guarantee as met.

**6e. Buying in stages.** When ordered units arrive, add them to the register and set *B* to the money left. Constraint (5) then keeps them. January’s run is an ordinary run.

##### 6.8 How accurate, and when to stop

| What                   | Setting                                                                                                                                                        |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Steps 1 to 5           | Within 0.00001 of the check workbook. More is wasted: a 5% change in removals moves the Case 1 worst Member from 1.25% to 1.78%                                |
| Runs A, B, C           | mip_rel_gap = 0.000001, node_limit = 500                                                                                                                       |
| Run D                  | mip_rel_gap = 0.00001, node_limit = 20000                                                                                                                      |
| Time                   | Never set a time limit. A time limit gives different answers on a busy day. A node limit does not                                                              |
| Node limit reached     | If a plan was found, use it and print how far it could be from the best: ( goal − bound ) / bound. For run D, print the range from the bound to the cost found |
| Same answer every time | Fix the versions of numpy and scipy. Round only for printing, never for a comparison                                                                           |
| Print                  | Buses to 3 decimals, percent to 2, money to the dollar. Member limits are judged on unrounded figures                                                          |

Measured on one processor: 3 seconds for Case 1, 6 for Case 2, up to 25 at most other budgets, and up to about 50 between \$129,000 and \$134,000, where it is hard to tell whether the guarantee can be met. Run D took 55 seconds for seven Members. Put the list on the screen first, then start D.

##### 6.9 When there is no proper answer

A run ends in exactly one of these. The first four print no buying list.

| Print                  | When                                                        | Also say                                                                                                                          |
|------------------------|-------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| INPUT ERROR            | Step 0 fails                                                | Which field, which row                                                                                                            |
| SHOP OVERLOADED        | *ρ* ≥ 1                                                     | Hours booked ( *ρH* ), hours available, and the difference. “More units will not fix this. Take work off the stand or add hours.” |
| SHOP TOO CLOSE TO FULL | *ρ* \< 1 but the test under (19) fails                      | Same as above. At 1,700 hours it happens just under *ρ* = 1                                                                       |
| SEARCH FAILED          | Run B finds no plan within its node limit                   | Not seen in testing. B always has an answer, so treat it as a fault                                                               |
| GUARANTEE NOT MET      | A is proved impossible, or B’s lower bound is above *G*     | “Agreement 5.3 notice required.” Each Member’s expected figure, and the money from run D. Print the run C list                    |
| BORDERLINE             | A is undecided, B’s plan is above *G*, but B’s bound is not | “Cannot show the guarantee is met at this budget.” Print the list and treat as not met, until run D settles it                    |
| GUARANTEE MET          | Otherwise                                                   | The list                                                                                                                          |

**Add a caution when the load is 0.90 or more:** “The shop is nearly full. Small changes in stand hours or removals will move these figures a lot.”

##### 6.10 What a run reports

- Case name, date, budget, input file names, and the result in capitals from 6.9.

- Shop: hours booked, hours available, load, average wait for the stand in calendar days.

- For each unit: number owned, number to buy, unit cost, cost, and the level at the Pool and at each Member.

- For each Member: average buses waiting, percent of Active Fleet, the limit, and met or not.

- Total buses waiting, money spent, money left.

- For the 5.3 notice, when it applies: the money needed from run D.

- On a second page: the in-between numbers of 6.11 for every unit, the gap and node count of each search, and a copy of every input used.

##### 6.11 Numbers to check against

FY27 inputs, seven Members. All units, Members and levels are in Section_6_Check_Workbook.xlsx. Work down in order. The first number that differs is the step to fix.

| Step | Quantity                                           | Transmission                   | Air compressor   | Door actuator    |
|------|----------------------------------------------------|--------------------------------|------------------|------------------|
| 1    | load *ρ*; *A₂*                                     | 0.868018; 17.36072             | same             | not a shop unit  |
| 2    | wait *w̄*                                           | 65.76909 hours = 14.12101 days | same             | not a shop unit  |
| 3    | *λ_(i)*; E\[ *X_(i)* \]                            | 16.9; 1.13073                  | 29.4; 1.46034    | 35.0; 2.01370    |
| 3    | P( *X_(i)* = 0 ); P( *X_(i)* = 3 )                 | 0.39212; 0.07369               | 0.36991; 0.08771 | 0.13349; 0.18167 |
| 4    | E\[ *D_(i)* \] at Pool level                       | 0.09946 at 3                   | 0.15265 at 4     | 0.07712 at 4     |
| 5    | E\[ *W_(ij)* \] at Feather River, *s* = 0; *s* = 1 | 0.04546; 0.00426               | 0.07363; 0.01020 | 0.06300; 0.00331 |
| 6    | Highest Pool level *K_(i)*                         | 9                              | 13               | 8                |
| 6    | Buy, Case 1; Case 2                                | 0; 0                           | 8; 4             | 8; 5             |

| Step 6                     | Case 1    | Case 2     |
|----------------------------|-----------|------------|
| Run A, total buses waiting | 1.15328   | impossible |
| Run B, worst Member        | not run   | 1.80157%   |
| Run C, total buses waiting | not run   | 1.90117    |
| Run D, money needed        | not run   | \$132,110  |
| Spent                      | \$149,490 | \$79,550   |

Case 3 must print SHOP OVERLOADED: *ρ* = 1.03349, 1,756.9 hours booked against 1,700.

##### 6.12 Assumptions this section adds

These are working choices needed to compute the model. They do not change Section 4 or 5.

- **Stand time is spread evenly over the year.** The real week is four nine-hour days with three weeks shut. A simulation on the real calendar gave total waiting within about 2% of this method. Run on the 2024–2025 workload, the method predicts 6.9 to 13.0 days of shop turnaround by unit. The log shows 6.4 to 13.7.

- **Hours per job follow a gamma distribution** with the average and standard deviation given. Using the actual jobs in the log instead moves no Member by more than 0.01 of a percentage point.

- **The workbook’s average stand hours are used as adopted,** although the RO log does not reproduce them (transmission: 34 in the workbook, 32.0 in the log; steering gear 4.9 and 4.1). The log averages would put the load at 85% instead of 87%. Case 1 would still be met and Case 2 still not. The Operations Committee should settle which is right.

- **Vendors are never backed up,** as the workbook notes say.

- **“As evenly as practicable” in Agreement 5.4** is read as: make the worst-served Member as well served as possible, then wait as little as possible overall. Going on to the second-worst, third-worst and so on gives the same list for Case 2.

- **Figures are long-run averages with all the units in place.** After a jump in workload the queue takes a year or so to build, so the first year runs somewhat better.

As a check on the whole chain, the Case 1 and Case 2 lists were run through a separate simulation of 40,000 years of removals, shop, courier and shelves. Every Member came within about 0.01 of a percentage point of the figures here.

##### 6.13 Listing

This is the program that produced the check workbook. The text above says what it must do, and the listing shows one way that works. Inputs go in as a dictionary d of arrays in workbook order, with nan for a blank. Start with run(d, budget).

import numpy as np

from scipy.stats import binom, poisson

from scipy.optimize import milp, LinearConstraint, Bounds

from scipy.sparse import coo_matrix

N, KTOP, STOP, EPS, HEAVY = 2048, 60, 12, 0.0005, 400

class NoAnswer(Exception):

"""Print the message. Never print a buying list with it."""

\# d holds the inputs of 6.2. Arrays run over units (rows) and Members (columns)

\# in workbook order: lam\[i,j\], O\[j\], F\[j\], forklift\[j\], c\[i\], e\[i\], lbs\[i\],

\# inshop\[i\], h\[i\], v\[i\], R\[i\]; single numbers K, H, g, lam_o, h_o, v_o.

def check(d): \# Step 0 (blank = nan)

bad = \[\]

def test(name, ok):

bad.extend(\[name\] if np.ndim(ok) == 0 and not ok else

\[f"{name}, row {k + 1}" for k in np.flatnonzero(\~np.atleast_1d(ok))\])

lam, shop = np.asarray(d\["lam"\], float), np.asarray(d\["inshop"\], bool)

test("removals, unit", (lam \>= 0).all(axis=1))

test("unit cost", d\["c"\] \> 0)

test("weight", d\["lbs"\] \> 0)

test("units owned", (d\["e"\] \>= 0) & (d\["e"\] == np.floor(d\["e"\])))

test("stand hours", \~shop \| (d\["h"\] \> 0))

test("stand hours std dev", \~shop \| (d\["v"\] \>= 0))

test("vendor days", shop \| (d\["R"\] \> 0))

test("Active Fleet", d\["F"\] \> 0)

test("ship days", d\["O"\] \>= 0)

test("forklift", np.isin(d\["forklift"\], \[0, 1\]))

test("core return days", d\["K"\] \>= 0)

test("stand hours available", d\["H"\] \> 0)

test("guarantee", 0 \< d\["g"\] \< 1)

test("Outside Work", d\["lam_o"\] \>= 0 and d\["h_o"\] \> 0 and d\["v_o"\] \>= 0)

if bad:

raise NoAnswer("INPUT ERROR: " + "; ".join(bad))

def shop_load(d): \# Step 1 and 2

L = d\["lam"\].sum(axis=1)

use = \[i for i in range(len(L)) if d\["inshop"\]\[i\] and L\[i\] \> 0\]

a = np.array(\[L\[i\] for i in use\] + \[d\["lam_o"\]\]) / d\["H"\]

h = np.array(\[d\["h"\]\[i\] for i in use\] + \[d\["h_o"\]\])

v = np.array(\[d\["v"\]\[i\] for i in use\] + \[d\["v_o"\]\])

rho = (a \* h).sum()

if rho \>= 1:

raise NoAnswer(f"SHOP OVERLOADED: {rho \* d\['H'\]:.0f} hours of work a year, "

f"{d\['H'\]:.0f} available")

A2 = (a \* (h\*\*2 + v\*\*2)).sum()

return dict(a=a, h=h, v=v, rho=rho, A2=A2, wbar=A2 / (2 \* (1 - rho)))

def Phi(s, h, v): \# (15)

return np.exp(-s \* h) if v == 0 else (1 + s \* v\*\*2 / h) \*\* (-(h / v) \*\* 2)

def cores_out(d, i, q): \# Step 3

L = d\["lam"\]\[i\].sum()

u = 1 - np.exp(-2j \* np.pi \* np.arange(N) / N)

if not d\["inshop"\]\[i\]:

G = np.exp(-L \* (d\["K"\] + d\["R"\]\[i\]) / 365 \* u) \# (14)

else:

s = L \* u / d\["H"\] \# (16)

beta = sum(a \* (1 - Phi(s, h, v)) for a, h, v in zip(q\["a"\], q\["h"\], q\["v"\]))

w = np.ones(N, complex)

w\[1:\] = (1 - q\["rho"\]) \* s\[1:\] / (s\[1:\] - beta\[1:\]) \# (17)

G = np.exp(-L \* d\["K"\] / 365 \* u) \* w \* Phi(s, d\["h"\]\[i\], d\["v"\]\[i\])

return np.clip(np.fft.ifft(G).real, 0, None) \# (19)

def tables(d): \# Steps 1 to 5

q = shop_load(d)

nu, nm = d\["lam"\].shape

P, EX, ED, EW = np.zeros((nu, N)), np.zeros(nu), np.zeros((nu, KTOP + 1)), {}

for i in range(nu):

L = d\["lam"\]\[i\].sum()

if L == 0:

P\[i, 0\] = 1

continue

P\[i\] = cores_out(d, i, q)

if P\[i, N // 2:\].sum() \> 1e-9:

raise NoAnswer("SHOP TOO CLOSE TO FULL to give a dependable answer")

EX\[i\] = (np.arange(N) \* P\[i\]).sum()

over = 1 - np.cumsum(P\[i\]) \# P(X \> n)

ED\[i\] = EX\[i\] - np.r\_\[0, np.cumsum(over)\]\[:KTOP + 1\] \# (21)

top = int(np.argmax(over \< 1e-12)) + 1 if (over \< 1e-12).any() else N // 2

b = np.arange(STOP + 1)

for j in range(nm):

if d\["lam"\]\[i, j\] == 0:

continue

share = d\["lam"\]\[i, j\] / L

moving = d\["lam"\]\[i, j\] \* d\["O"\]\[j\] / 365

B = binom.pmf(b\[None, :\], np.arange(top + 1)\[:, None\], share)

T = poisson.pmf(b, moving)

t = np.zeros((KTOP + 1, STOP + 1))

for k in range(KTOP + 1):

D = np.r\_\[P\[i, :k + 1\].sum(), P\[i, k + 1:k + 1 + top\]\] \# (20)

pn = np.convolve(D @ B\[:len(D)\], T)\[:STOP + 1\] \# (22)-(24)

more = 1 - np.cumsum(pn) \# P(N \> s)

t\[k\] = share \* ED\[i, k\] + moving - np.r\_\[0, np.cumsum(more)\[:-1\]\]

EW\[i, j\] = np.clip(t, 0, None) \# (25),(26)

return dict(q=q, P=P, EX=EX, ED=ED, EW=EW)

def levels(d, t): \# Step 6a

out = \[\]

for i in range(len(d\["c"\])):

over = 1 - np.cumsum(t\["P"\]\[i\])

Ki = max(int(np.argmax(over \< EPS)), int(d\["e"\]\[i\]))

if Ki \> KTOP:

raise NoAnswer(f"raise KTOP: unit {i} needs {Ki} Pool shelf levels")

top = {}

for j in range(len(d\["F"\])):

if (i, j) in t\["EW"\]:

cap = STOP if d\["lbs"\]\[i\] \<= HEAVY else int(d\["forklift"\]\[j\])

for k in range(Ki + 1):

w, s = t\["EW"\]\[i, j\]\[k\], 0

while s \< cap and w\[s\] - w\[s + 1\] \>= EPS:

s += 1

top\[j, k\] = s

out.append((Ki, top))

return out

def search(d, t, lev, goal, budget=None, cap=None, nodes=500, gap=1e-6): \# Step 6b

"""goal 'total', 'worst' or 'money'; cap in percent of Active Fleet"""

nu, nm = d\["lam"\].shape

var, rows = \[\], \[\] \# rows: (columns, values, lo, hi)

cnt, wait = \[{} for \_ in range(nu)\], \[{} for \_ in range(nm)\]

def new(\*name):

var.append(name)

return len(var) - 1

for i, (Ki, top) in enumerate(lev):

y = \[new("y", i, k) for k in range(Ki + 1)\]

rows.append((y, \[1.0\] \* len(y), 1, 1)) \# (27)

cnt\[i\].update(zip(y, range(Ki + 1)))

for j in sorted({j for j, \_ in top}):

for k in range(Ki + 1):

z = \[new("z", i, j, k, s) for s in range(top\[j, k\] + 1)\]

rows.append((z + \[y\[k\]\], \[1.0\] \* len(z) + \[-1.0\], 0, 0)) \# (28)

for s, col in enumerate(z):

cnt\[i\]\[col\] = s

wait\[j\]\[col\] = t\["EW"\]\[i, j\]\[k, s\]

own = \[\]

for i in range(nu):

own.append(new("n", i))

rows.append((list(cnt\[i\]) + \[own\[i\]\], \[float(x) for x in cnt\[i\].values()\] + \[-1.0\], 0, 0))

tcol = new("t")

obj, lo = np.zeros(len(var)), np.zeros(len(var))

hi, whole = np.ones(len(var)), np.ones(len(var))

hi\[tcol\], whole\[tcol\] = np.inf, 0

lo\[own\], hi\[own\] = d\["e"\], np.inf \# (5)

kusd = np.asarray(d\["c"\], float) / 1000

have = float((kusd \* d\["e"\]).sum())

if goal == "money":

obj\[own\] = kusd

else:

rows.append((own, list(kusd), -np.inf, have + budget / 1000)) \# (4)

for j in range(nm):

col, w = list(wait\[j\]), np.array(list(wait\[j\].values()))

pct = list(100 \* w / d\["F"\]\[j\])

if goal == "worst":

rows.append((col + \[tcol\], pct + \[-1.0\], -np.inf, 0)) \# (30)

elif cap is not None:

rows.append((col, pct, -np.inf, cap + 1e-7)) \# (6)

if goal == "total":

obj\[col\] = w \# (3)

if goal == "worst":

obj\[tcol\] = 1

at_row = np.repeat(np.arange(len(rows)), \[len(x\[0\]) for x in rows\])

at_col = np.concatenate(\[x\[0\] for x in rows\])

values = np.concatenate(\[x\[1\] for x in rows\])

A = coo_matrix((values, (at_row, at_col)), shape=(len(rows), len(var))).tocsr()

r = milp(obj, integrality=whole, bounds=Bounds(lo, hi),

constraints=LinearConstraint(A, \[x\[2\] for x in rows\], \[x\[3\] for x in rows\]),

options=dict(mip_rel_gap=gap, node_limit=nodes))

back = have if goal == "money" else 0

out = dict(impossible=r.status == 2, found=r.x is not None,

finished=r.status == 0, nodes=r.mip_node_count,

bound=None if r.mip_dual_bound is None else r.mip_dual_bound - back)

if r.x is not None:

S = np.zeros((nu, nm + 1), int) \# column 0 is the Pool shelf

for name, x in zip(var, r.x):

if x \> 0.5 and name\[0\] == "y": S\[name\[1\], 0\] = name\[2\]

if x \> 0.5 and name\[0\] == "z": S\[name\[1\], name\[2\] + 1\] = name\[4\]

out.update(goal=r.fun - back, \*\*score(d, t, S))

return out

def score(d, t, S): \# Step 6c

W = np.zeros(d\["lam"\].shape)

for (i, j), w in t\["EW"\].items():

W\[i, j\] = w\[S\[i, 0\], S\[i, j + 1\]\]

buy = S.sum(axis=1) - d\["e"\]

return dict(S=S, W=W, buy=buy, spent=float((buy \* d\["c"\]).sum()), total=W.sum(),

pct=100 \* W.sum(axis=0) / d\["F"\])

def run(d, budget, known=None): \# Step 6d

"""known: money_needed() for these same inputs, if it has been worked out"""

check(d)

t = tables(d)

lev, G = levels(d, t), 100 \* d\["g"\]

a = search(d, t, lev, "total", budget, cap=G)

if not a\["found"\] and known and known\["spent"\] \<= budget:

a = known \# it meets (4) to (7)

if a\["found"\]:

return dict(status="MET", plan=a, t=t, lev=lev)

w = search(d, t, lev, "worst", budget)

if not w\["found"\]:

raise NoAnswer("SEARCH FAILED: no plan found within the node limit")

p = search(d, t, lev, "total", budget, cap=max(G, w\["goal"\]))

p = p if p\["found"\] else w

if w\["goal"\] \<= G:

status = "MET"

else:

status = "NOT MET" if a\["impossible"\] or w\["bound"\] \> G else "BORDERLINE"

return dict(status=status, plan=p, worst=w, t=t, lev=lev)

def money_needed(d, t, lev): \# Step 6d, run D

return search(d, t, lev, "money", cap=100 \* d\["g"\], nodes=20000, gap=1e-5)
