# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PE-26-1184\_calculation\_workbook.xlsx

[Open the file](output/PE-26-1184_calculation_workbook.xlsx) · Excel workbook, 117 KB

**Sheet: Summary**

| Line 27-11 rooftop renewable study: results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All figures on this page are live formulas. Change yellow cells on the Inputs sheet. |   |   |   |   |   |   |   |
| Recommended project |   |   |   |   |   |   |   |
| Solar electric size, kWdc | 448 |   |   |   |   |   |   |
| Modules: Section A / Section B | 520 / 280 |   |   |   |   |   |   |
| Electricity used on site, year 1, kWh | 663677 |   |   |   |   |   |   |
| Tons CO2e, year 1 | 285.381 |   |   |   |   |   |   |
| Tons CO2e, 2032 | 278.318 |   |   |   |   |   |   |
| Quoted price with Alternates 1 to 4 | 934628 |   |   |   |   |   |   |
| Line 27-11 request, with allowance | 995000 |   |   |   |   |   |   |
| Federal credit (conditional) | 276788 |   |   |   |   |   |   |
| NET PRESENT COST | 355029 |   |   |   |   |   |   |
| Net present cost if the credit is lost | 613710 |   |   |   |   |   |   |
| First-year saving on the electric bill | 42738.3 |   |   |   |   |   |   |
| First-year maintenance and utility charge | 8188 |   |   |   |   |   |   |
| Section B roof in 2027 dollars (own line, moved from 2028) | 394175 |   |   |   |   |   |   |
| All checks pass? | Yes |   |   |   |   |   |   |
| Options |   |   |   |   |   |   |   |
| Option | Quoted price, \$ | Federal credit, \$ | NPC, \$ | Yearly cost, \$ | Tons, year 1 | Tons, 2032 | What to know |
| V30 tubes as offered, upstream of HR-1 | 742000 | 0 | 747446 | 70553.6 | 65.6296 | 65.6296 | Heats water that waste heat already warms. |
| V30 tubes, tie-in moved to V-124 | 742000 | 0 | 611801 | 57749.7 | 142.046 | 142.046 | Best case for tubes alone. Below the ceiling of the hot water load. |
| F42 flat plate as offered, upstream of HR-1 | 655000 | 0 | 656656 | 61983.7 | 67.7549 | 67.7549 | Same fault as no. 1. |
| F42 flat plate, tie-in moved to V-124 | 655000 | 0 | 548745 | 51797.6 | 128.539 | 128.539 | Cheaper than tubes per ton. |
| PV as quoted, both sections | 854112 | 0 | 477333 | 40960.2 | 321.093 | 313.145 | Cannot be built or counted: overloads Section A, sits on a failed roof, Red Chute keeps the certificates (so claimable tons are 0), no relay, no credit. |
| PV on Section A only | 606048 | 178214 | 206314 | 17703.9 | 185.597 | 181.003 | Falls short. |
| RECOMMENDED: PV, A full + B at Inputs size | 934628 | 276788 | 355029 | 30465.2 | 285.381 | 278.318 | Lowest NPC that meets the target with margin. |
| PV, both sections full | 1038228 | 307868 | 388457 | 33333.7 | 321.093 | 313.145 | Meets with more margin, at higher NPC. |
| Mix: V30 at V-124 on A, PV on B | 1147680 | 118104 | 735212 | 68339.6 | 277.68 | 274.323 | Meets, but costs more. Two systems to run. |
| Mix: F42 at V-124 on A, PV on B | 1060680 | 118104 | 672155 | 62387.5 | 264.173 | 260.816 | Meets on paper with thin margin. |
| Same layout as no. 7 without the credit | 849508 | 0 | 513854 | 44094.1 | 285.381 | 278.318 | Base equipment, roof in 2028 as planned. If everything moves a year later, discounting lowers this NPC by about 7%. |
| Fallback: A in 2027, B in 2028 without credit | 934628 | 178214 | 420973 | 36123.9 | 285.381 | 278.318 | If the Section B roof or the utility slips past 2027. Year 1 column shows both sections running. |
| Sheets |   |   |   |   |   |   |   |
| Inputs | Every price, rate and tariff. Yellow cells are yours to change. |   |   |   |   |   |   |
| Options, PV\_Cases, CashFlows | Each option built up and discounted year by year. |   |   |   |   |   |   |
| Sizing, Sensitivity | Why this size, and what moves cost and tons. |   |   |   |   |   |   |
| Vendor\_Check | Step from each vendor figure to ours. |   |   |   |   |   |   |
| PV\_Model, Bills, Thermal\_Model, Weather | Monthly model results, re-billing, hot water balance. |   |   |   |   |   |   |
| Capital\_2027, Schedule | Funding limit and dates. |   |   |   |   |   |   |
| Method, Checks | How the models work, and cross-checks. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: change the yellow cells |   |   |   |
|---|---|---|---|
| Net present cost (NPC) is positive when the project costs money. Pre-tax. Capital at start of year 1, everything else at year end. |   |   |   |
| LIVE RESULT: NPC of the recommended project | 355029 |   | Meets the target in 2032 |
| Item | Value | Unit | Source or reason |
| Design choice |   |   |   |
| Section B modules installed (steps of 20, 0 to 380) | 280 | modules | Recommended size. See Sizing sheet for how it was chosen. |
| Finance basis (A. Barnes, 11/02/2026) |   |   |   |
| Discount rate | 0.07 | per year | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis |
| Electricity price escalation | 0.025 | per year | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis |
| Natural gas price escalation | 0.03 | per year | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis. Commodity price is fixed by contract through October 2028; not modelled separately. |
| Maintenance cost escalation | 0.025 | per year | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis |
| Roofing cost escalation | 0.03 | per year | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis. Also applied to lifting the arrays for reroofing. |
| Evaluation life, photovoltaic | 25 | years | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis (cash flow sheet holds 25 years at most) |
| Evaluation life, solar thermal | 20 | years | Finance\_basis\_and\_capital\_plan\_2027.xlsx, Finance basis |
| Federal credit (shown on its own line; depends on tax adviser confirmation) |   |   |   |
| Credit on eligible photovoltaic cost | 0.3 | of cost | §48E. Needs: in service by 12/31/2027 (no start of work by 7/4/2026), no disqualifying foreign content (Alternate 2), under 1 MWac. Set to 0% to see NPC without it. |
| Credit on solar thermal cost | 0 | of cost | Helioterra shows 30%. §48E covers electricity only and the older §48 solar rate ended for work started after 2024, so 0% is used. Type 30% to test. |
| Credit received at the end of year (1), or with the capital (0) | 1 | 0 or 1 | Year-end timing is the cautious reading of the finance basis. |
| Photovoltaic quote (Red Chute RC-26-118) |   |   |   |
| Section A modules | 520 | modules | RC-26-118 §1. Section A is all or nothing. The energy model holds 520; do not change without rerunning it. |
| Module rating | 560 | Wdc | RC-26-118 §1 |
| Section A base price | 1.72 | \$/Wdc | RC-26-118 §1 |
| Section B base price | 1.66 | \$/Wdc | RC-26-118 §1 |
| Alternate 1: attached racking, Section A | 0.13 | \$/Wdc | RC-26-118 §3. Needed: ballast is 5.4 psf, Section A can carry 4.0 psf. |
| Alternate 2: Peachtree modules, Brazos inverters | 0.19 | \$/Wdc | RC-26-118 §3. Needed for the federal credit. |
| Alternate 3: we keep the certificates | 12000 | \$ | RC-26-118 §3. Needed for the Brookhaven claim. Not counted in credit cost. |
| Alternate 4: relay, transfer trip, witness test | 38500 | \$ | RC-26-118 §3. Needed above 300 kWac. |
| Monitoring and maintenance | 16 | \$/kWdc-yr | RC-26-118 §5 |
| Inverter replacement | 0.085 | \$/Wdc | RC-26-118 §5, escalated at the maintenance rate |
| Inverter replacement year | 13 | year | RC-26-118 §5 |
| Output decline | 0.005 | per year | RC-26-118 §4 |
| Remove and reinstall array for reroofing | 0.55 | \$/Wdc | RC-26-118 §6 current rate, escalated at the roofing rate |
| Section A array lifted at end of year | 17 | year | 2043: membrane warranty end (Yazzie §2). Year 1 = 2027. |
| Section B array lifted at end of year | 21 | year | 2047: assumes 20 years from the new membrane, as for Section A. |
| Solar thermal quote (Helioterra HT-2209 rev 1) |   |   |   |
| Option 1, V30 evacuated tube, turnkey | 742000 | \$ | HT-2209 §1. Tie-in at V-124 is the same price if decided before submittals (§5). |
| Option 2, F42 flat plate, turnkey | 655000 | \$ | HT-2209 §1 |
| Yearly service | 9500 | \$/yr | HT-2209 §4 |
| Electric tariff (RRP&amp;L LGS, Riders DG and PG-1, 1/1/2026) |   |   |   |
| Customer charge | 142 | \$/month | RRPL tariff extract |
| Demand charge | 8.9 | \$/kW | RRPL tariff extract |
| Energy, first block | 0.0398 | \$/kWh | RRPL tariff extract |
| First block size | 300 | kWh per kW | RRPL tariff extract |
| Energy, additional kWh | 0.0221 | \$/kWh | RRPL tariff extract. Every kWh solar saves comes off this block. |
| Fuel adjustment | 0.0339 | \$/kWh | RRPL tariff extract, 2026 average |
| Riders EE, SR, TC | 0.0046 | \$/kWh | RRPL tariff extract |
| Summer ratchet | 0.8 | of peak | RRPL tariff extract. Does not bind in any month here. |
| Minimum billing demand | 200 | kW | RRPL tariff extract |
| Highest demand, June to September 2025 | 931.4 | kW | Electric bills sheet note |
| Rider DG export credit | 0.0274 | \$/kWh | RRPL tariff extract. PG-1 pays nothing for export. |
| Rider DG charge | 12 | \$/month | RRPL tariff extract |
| PG-1 charge | 85 | \$/month | RRPL tariff extract |
| Rider DG inverter limit | 300 | kWac | RRPL tariff extract |
| Share of modelled demand reduction counted | 1 | 0 to 1 | Peak cut is small: about 10 to 30 kW a month. Set to 0 for energy only. |
| Gas and heaters |   |   |   |
| Gas commodity | 5.85 | \$/MMBtu | Gas bills |
| Gas transport | 1.22 | \$/MMBtu | Gas bills |
| WH-1 / WH-2 efficiency, higher heating value | 0.82 |   | HR-1 performance check, combustion test 08/20/2026 |
| Carbon rules (Brookhaven BM-SC-0417) |   |   |   |
| Required net reduction | 247 | t CO2e/yr | Letter 10/16/2026 |

… (10 more rows in the original file)

**Sheet: Options**

| All options side by side |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same finance basis for all. Yearly cost spreads each NPC over its own life (PV 25 years, thermal 20), so unlike lives can be compared. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Option | Roof used | Quoted price, \$ | Federal credit, \$ | Roof timing cost, \$ | NPC, \$ | Yearly cost, \$ | Tons, year 1 | Tons, 2032 | Meets target in 2032? | Yearly cost per ton, \$ | What to know |
| 1 | V30 tubes as offered, upstream of HR-1 | A | 742000 | 0 | 0 | 747446 | 70553.6 | 65.6296 | 65.6296 | No | 1075.03 | Heats water that waste heat already warms. |
| 2 | V30 tubes, tie-in moved to V-124 | A | 742000 | 0 | 0 | 611801 | 57749.7 | 142.046 | 142.046 | No | 406.558 | Best case for tubes alone. Below the ceiling of the hot water load. |
| 3 | F42 flat plate as offered, upstream of HR-1 | A | 655000 | 0 | 0 | 656656 | 61983.7 | 67.7549 | 67.7549 | No | 914.823 | Same fault as no. 1. |
| 4 | F42 flat plate, tie-in moved to V-124 | A | 655000 | 0 | 0 | 548745 | 51797.6 | 128.539 | 128.539 | No | 402.973 | Cheaper than tubes per ton. |
| 5 | PV as quoted, both sections | A + B | 854112 | 0 | 0 | 477333 | 40960.2 | 321.093 | 313.145 | No (not claimable) | 127.565 | Cannot be built or counted: overloads Section A, sits on a failed roof, Red Chute keeps the certificates (so claimable tons are 0), no relay, no credit. |
| 6 | PV on Section A only | A | 606048 | 178214 | 0 | 206314 | 17703.9 | 185.597 | 181.003 | No | 95.3889 | Falls short. |
| 7 | RECOMMENDED: PV, A full + B at Inputs size | A + B | 934628 | 276788 | 14735.5 | 355029 | 30465.2 | 285.381 | 278.318 | Yes | 106.753 | Lowest NPC that meets the target with margin. |
| 8 | PV, both sections full | A + B | 1038228 | 307868 | 14735.5 | 388457 | 33333.7 | 321.093 | 313.145 | Yes | 103.813 | Meets with more margin, at higher NPC. |
| 9 | Mix: V30 at V-124 on A, PV on B | A + B | 1147680 | 118104 | 14735.5 | 735212 | 68339.6 | 277.68 | 274.323 | Yes | 246.109 | Meets, but costs more. Two systems to run. |
| 10 | Mix: F42 at V-124 on A, PV on B | A + B | 1060680 | 118104 | 14735.5 | 672155 | 62387.5 | 264.173 | 260.816 | Yes | 236.162 | Meets on paper with thin margin. |
| 11 | Same layout as no. 7 without the credit | A + B | 849508 | 0 | 0 | 513854 | 44094.1 | 285.381 | 278.318 | Yes | 154.51 | Base equipment, roof in 2028 as planned. If everything moves a year later, discounting lowers this NPC by about 7%. |
| 12 | Fallback: A in 2027, B in 2028 without credit | A + B | 934628 | 178214 | 0 | 420973 | 36123.9 | 285.381 | 278.318 | Yes | 126.581 | If the Section B roof or the utility slips past 2027. Year 1 column shows both sections running. |
|   | NPC if Helioterra could claim a 30% credit (shown only to test the ranking) |   |   |   |   |   |   |   |   |   |   |   |
|   | V30 at V-124 |   |   |   |   | 403764 |   |   |   |   |   |   |
|   | Mix: V30 at V-124 + PV on B |   |   |   |   | 527174 |   |   |   |   |   |   |
|   | Mix: F42 at V-124 + PV on B |   |   |   |   | 488510 |   |   |   |   |   |   |
|   | Not quoted, checked for completeness: PV on A with about 140 V30 tubes at V-124 on B gives about 271 t in year 1. At a straight share of the Helioterra price (about \$400,000) its NPC is about \$590,000. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sizing**

| How many modules on Section B? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Section A is full size in every row. Rule: the smallest size that still makes 247 t in 2032 in a normal year with all four adverse allowances at once. |   |   |   |   |   |   |   |   |   |   |   |
| Adverse allowances (my judgment; change to test) |   |   |   |   |   |   |   |   |   |   |   |
| Sun data too high (file states about ±5%) |   |   |   |   |   |   | 0.05 |   |   |   |   |
| Extra soiling above the 1% in the quote (smokehouse film on Section D) |   |   |   |   |   |   | 0.03 |   |   |   |   |
| Extra downtime above the 0.5% in the quote |   |   |   |   |   |   | 0.015 |   |   |   |   |
| Output decline per year instead of 0.5% |   |   |   |   |   |   | 0.007 |   |   |   |   |
| Combined factor on year 1 tons, for 2032 |   |   |   |   |   |   | 0.8764 |   |   |   |   |
| Modules on B | B kWdc | Total kWdc | Inverter kWac | Utility schedule | kWh used on site, yr 1 | Tons, year 1 | Tons, 2032 | Tons, 2032 adverse | Passes rule? | Quoted price, \$ | NPC, \$ |
| 0 | 0 | 291.2 | 240 | Rider DG | 431621 | 185.597 | 181.003 | 162.648 | No | 606048 | 206314 |
| 20 | 11.2 | 302.4 | 300 | Rider DG | 448222 | 192.735 | 187.965 | 168.904 | No | 626768 | 227659 |
| 40 | 22.4 | 313.6 | 300 | Rider DG | 464823 | 199.874 | 194.927 | 175.16 | No | 647488 | 234269 |
| 60 | 33.6 | 324.8 | 300 | Rider DG | 481425 | 207.013 | 201.889 | 181.416 | No | 668208 | 240878 |
| 80 | 44.8 | 336 | 300 | Rider DG | 498027 | 214.151 | 208.851 | 187.672 | No | 688928 | 247488 |
| 100 | 56 | 347.2 | 300 | Rider DG | 514628 | 221.29 | 215.813 | 193.928 | No | 709648 | 254117 |
| 120 | 67.2 | 358.4 | 300 | Rider DG | 531230 | 228.429 | 222.775 | 200.184 | No | 730368 | 260727 |
| 140 | 78.4 | 369.6 | 360 | PG-1 | 547831 | 235.567 | 229.737 | 206.44 | No | 789588 | 307879 |
| 160 | 89.6 | 380.8 | 360 | PG-1 | 564433 | 242.706 | 236.699 | 212.696 | No | 810308 | 314568 |
| 180 | 100.8 | 392 | 360 | PG-1 | 581034 | 249.845 | 243.661 | 218.952 | No | 831028 | 321257 |
| 200 | 112 | 403.2 | 360 | PG-1 | 597636 | 256.983 | 250.623 | 225.207 | No | 851748 | 327946 |
| 220 | 123.2 | 414.4 | 360 | PG-1 | 614237 | 264.122 | 257.585 | 231.463 | No | 872468 | 334635 |
| 240 | 134.4 | 425.6 | 360 | PG-1 | 630839 | 271.261 | 264.547 | 237.719 | No | 893188 | 341343 |
| 260 | 145.6 | 436.8 | 360 | PG-1 | 647431 | 278.395 | 271.505 | 243.972 | No | 913908 | 348040 |
| 280 | 156.8 | 448 | 360 | PG-1 | 663677 | 285.381 | 278.318 | 250.094 | Yes | 934628 | 355029 |
| 300 | 168 | 459.2 | 420 | PG-1 | 680627 | 292.67 | 285.426 | 256.481 | Yes | 955348 | 361424 |
| 320 | 179.2 | 470.4 | 420 | PG-1 | 697199 | 299.796 | 292.375 | 262.726 | Yes | 976068 | 368137 |
| 340 | 190.4 | 481.6 | 420 | PG-1 | 713747 | 306.911 | 299.315 | 268.962 | Yes | 996788 | 374871 |
| 360 | 201.6 | 492.8 | 420 | PG-1 | 730263 | 314.013 | 306.241 | 275.186 | Yes | 1017508 | 381632 |
| 380 | 212.8 | 504 | 420 | PG-1 | 746727 | 321.093 | 313.145 | 281.39 | Yes | 1038228 | 388457 |
| Annuity factors used for NPC here |   |   |   |   |   |   |   |   |   |   |   |
| Bill saving |   |   |   |   |   |   | 13.938 |   |   |   |   |
| Maintenance |   |   |   |   |   |   | 14.6314 |   |   |   |   |
| Utility charge |   |   |   |   |   |   | 14.6314 |   |   |   |   |
| The inverter count for a part-size Section B is my assumption (60 kW units). Red Chute must confirm it. Any count above one puts the service over 300 kWac. |   |   |   |   |   |   |   |   |   |   |   |
| Not quoted, worth asking: the recommended 448 kWdc on five inverters (300 kWac) instead of six. Model result, kWh used on site, year 1: |   |   |   |   |   |   |   |   |   |   | 648572 |
| Tons, year 1 |   |   |   |   |   |   |   |   |   |   | 278.886 |
| It would stay on Rider DG, saving Alternate 4 and the PG-1 study. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| What moves the NPC of the recommended project |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row recalculates the whole NPC with its own settings. Blue cells differ from base. Base cells read from Inputs. |   |   |   |   |   |   |   |   |   |   |   |
| Case | Discount rate | Elec. escal. | Saving multiple | Credit rate | Credit year | Price multiple | Maint. multiple | Lift multiple | Added cost, \$ | NPC, \$ | Change, \$ |
| Base | 0.07 | 0.025 | 1 | 0.3 | 1 | 1 | 1 | 1 | 0 | 355029 | 0 |
| No federal credit (Alternate 2 already bought) | 0.07 | 0.025 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 613710 | 258681 |
| Credit counted with the capital, not at end of year 1 | 0.07 | 0.025 | 1 | 0.3 | 0 | 1 | 1 | 1 | 0 | 336921 | -18107.7 |
| Discount rate 5% | 0.05 | 0.025 | 1 | 0.3 | 1 | 1 | 1 | 1 | 0 | 288464 | -66565.3 |
| Discount rate 9% | 0.09 | 0.025 | 1 | 0.3 | 1 | 1 | 1 | 1 | 0 | 409009 | 53979.7 |
| Electricity saving 20% lower | 0.07 | 0.025 | 0.8 | 0.3 | 1 | 1 | 1 | 1 | 0 | 474167 | 119138 |
| Electricity saving 20% higher | 0.07 | 0.025 | 1.2 | 0.3 | 1 | 1 | 1 | 1 | 0 | 235892 | -119138 |
| Electricity escalation 0% | 0.07 | 0 | 1 | 0.3 | 1 | 1 | 1 | 1 | 0 | 470463 | 115434 |
| Electricity escalation 4% | 0.07 | 0.04 | 1 | 0.3 | 1 | 1 | 1 | 1 | 0 | 265064 | -89964.9 |
| Solar price 10% higher (change orders) | 0.07 | 0.025 | 1 | 0.3 | 1 | 1.1 | 1 | 1 | 0 | 422624 | 67594.7 |
| Allowance for items left out of the quotes | 0.07 | 0.025 | 1 | 0.3 | 1 | 1 | 1 | 1 | 60000 | 415029 | 60000 |
| Arrays never lifted | 0.07 | 0.025 | 1 | 0.3 | 1 | 1 | 1 | 0 | 0 | 236049 | -118981 |
| Maintenance 50% higher | 0.07 | 0.025 | 1 | 0.3 | 1 | 1 | 1.5 | 1 | 0 | 407468 | 52438.9 |
| Tons of the recommended project in 2032, one risk at a time |   |   |   |   |   |   |   |   |   |   |   |
| Risk | Tons, 2032 | Margin over target |   |   |   |   |   |   |   |   |   |
| Base, normal weather year | 278.318 | 31.3176 |   |   |   |   |   |   |   |   |   |
| Sun data 5% too high | 264.402 | 17.4017 |   |   |   |   |   |   |   |   |   |
| 3 points more soiling | 269.968 | 22.968 |   |   |   |   |   |   |   |   |   |
| 1.5 points more downtime | 274.143 | 27.1428 |   |   |   |   |   |   |   |   |   |
| 0.7% yearly decline | 275.532 | 28.5316 |   |   |   |   |   |   |   |   |   |
| All four together | 250.094 | 3.0939 |   |   |   |   |   |   |   |   |   |
| Section B not built | 181.003 | -65.9969 |   |   |   |   |   |   |   |   |   |
| Red Chute keeps the certificates (Alternate 3 not bought) | 0 | -247 |   |   |   |   |   |   |   |   |   |

**Sheet: Vendor\_Check**

| Where our numbers differ from the vendors |   |   |   |   |   |
|---|---|---|---|---|---|
| Tons steps run from the vendor claim to our figure. Each step changes one thing. |   |   |   |   |   |
| Helioterra | V30 MMBtu heat | V30 tons | F42 MMBtu heat | F42 tons | What changes |
| Vendor claim (HT-2209 lines g, l; 80% heater) | 4030 | 267.542 | 3410 | 226.381 | As printed. |
| 1. Rating area: V30 curve applies to 2.83 m² aperture, not 4.21 m² gross | 2709 | 179.844 | 3410 | 226.381 | Rating sheet reference area. F42 is rated on gross area, so no change. |
| 2. Hourly weather, sun angles, real draw pattern, tank and pipe losses | 2899.7 | 192.504 | 2961.9 | 196.633 | Tubes gain from side-angle response. Plates lose because real temperature lift and low sun are worse than one 600 W/m² average. Sundays and holidays have no draw. |
| 3. HR-1 then takes less waste heat | 1114.7 | 74.0021 | 1138.7 | 75.5954 | Warmer water into HR-1 picks up less from the 125 F glycol. About 62% of the solar heat only replaces free heat. |
| 4. Heater efficiency 82%, not 80% | 1114.7 | 72.1972 | 1138.7 | 73.7517 | Combustion test 08/20/2026. |
| 5. Pump electricity | 1114.7 | 65.6296 | 1138.7 | 67.7549 | Brookhaven counts net. 4 kW of pumps assumed. |
| If the tie-in moves to V-124 (after HR-1) | 2280.5 | 142.046 | 2058.3 | 128.539 | All of the solar heat now replaces gas, though collectors run hotter. |
| Hot water load |   |   |   |   |   |
|   | Helioterra | Trend file | Difference |   |   |
| Gallons per year | 12775000 | 10,430,596.10 | -0.1835 |   |   |
| Heat, city water to 140 F, MMBtu | 7770 | 6270.8 | -0.1929 |   |   |
| Heat left after HR-1, MMBtu |   | 3261.3 |   |   |   |
| Ceiling on tons from solar hot water |   | 211.229 |   |   |   |
| Red Chute | Quote | Our figure | Difference |   | What changes |
| Yield, kWh per kWdc | 1480 | 1482.21 | 0.0015 |   | The quote is sound. Our model with their loss list gives the same. |
| Value per kWh | 0.0907 | 0.0644 | -0.29 |   | Solar saves the last block, fuel and riders, with little demand. The customer, demand and first-block charges stay. |
| First-year value, both sections full, \$ | 67700 | 47783.9 | -0.2942 |   | Same cause. |
| Sent to grid, both sections full, kWh | 0 | 320.9 |   |   | Nearly all on Sundays. Not counted by Brookhaven and not paid on PG-1. |
| Claimable tons as quoted | 321 | 0 | -1 |   | Red Chute holds the certificates for 15 years unless Alternate 3 is bought. |
| Federal credit on base equipment | 256234 | 0 | -1 |   | Modules and inverters from companies in China fail the foreign-content rule for work started after 2025. |

**Sheet: Capital\_2027**

| 2027 funding check |   |   |   |   |
|---|---|---|---|---|
| The federal credit comes back through tax and does not reduce the capital line. |   |   |   |   |
| Line | Plan today, \$ | As proposed, \$ | Change, \$ | Note |
| 27-03, 27-05, 27-08 approved | 541000 | 541000 | 0 | No change |
| 27-11 Rooftop renewable, quoted price | 1100000 | 934628 | -165372 | Firm quotes |
| 27-11 Allowance for items not quoted | 0 | 60000 | 60000 | My estimate |
| 28-02 Section B roof, moved from 2028 | 0 | 394175 | 394175 | \$406,000 in 2028 dollars, taken back one year at 3% |
| Total 2027 | 1641000 | 1,929,802.76 | 288803 |   |
| 2027 limit | 2150000 | 2150000 |   |   |
| Room left | 509000 | 220197 |   |   |
| Line 27-11 request, rounded up to \$5,000 |   | 995000 |   |   |
| Released from the \$1,100,000 placeholder |   | 105000 |   |   |
| 2028 plan falls by |   | 406000 |   |   |

**Sheet: Schedule**

| Schedule: change a yellow date and the rest moves |   |   |   |   |
|---|---|---|---|---|
| Durations from the quotes, roof survey and tariff. |   |   |   |   |
| Step | Start | Finish | Basis |   |
| Interconnection deposit (\$3,500, credited to the order) | 2027-01-29 |   | RC-26-118 §6. Starts the study before the committee meets. |   |
| Complete PG-1 application to RRP&amp;L | 2027-02-12 |   | Assumes two weeks to prepare. A separate Rider DG application for Section A goes in with it. |   |
| RRP&amp;L system impact study | 2027-02-12 | 2027-06-12 | 120 days, Sheet 38 |   |
| Capital committee | 2027-02-18 |   | Work order |   |
| Notice to roofer | 2027-02-19 |   | About 90 days, Yazzie §3.2 |   |
| Solar order placed | 2027-02-26 |   | Quotes lapse March 31, 2027 |   |
| Plan to Brookhaven | 2027-03-12 |   | Letter |   |
| Section B tear-off and new membrane | 2027-05-24 | 2027-06-25 | 5 weeks, Monday start, window May 15 to September 30 |   |
| Solar equipment arrives | 2027-07-30 |   | 22 weeks with Alternate 2 |   |
| Section A array | 2027-08-02 | 2027-09-10 | 6 weeks, one crew |   |
| Plant outage, 8 hours, main switchgear | 2027-09-12 |   | Sunday after Section A. Fit relay and both tie-ins in the same outage. |   |
| Section A on line under Rider DG | 2027-09-17 |   | 240 kWac is under 300. RRP&amp;L must agree to the two-step start. |   |
| Section B array | 2027-09-13 | 2027-10-15 | 5 weeks |   |
| Witness test, latest | 2027-10-18 | 2027-11-08 | Within 15 business days of notice |   |
| Permission to operate, both sections (planned) | 2027-11-15 |   | One week assumed after the test |   |
| Credit deadline: in service | 2027-12-31 |   | §48E as amended in 2025 |   |
| Brookhaven deadline: operating | 2028-12-31 |   | Letter |   |
| Days of float before the credit deadline | 46 |   |   |   |
| Last safe dates |   |   |   | Holidays |
| Order on the last day of the quotes | 2027-03-31 |   |   | 2027-11-25 |
| both sections in service by about | 2027-12-22 | 9 | Same durations, leaves this many days of float: | 2027-11-26 |
| Tear-off must start by | 2027-08-27 |   | To finish by September 30 |   |
| Roofer notice must go by | 2027-05-29 |   |   |   |

**Sheet: PV\_Cases**

| Photovoltaic cases: what is in each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = included. Capital lines are built from Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | A built | B modules | Alt 1 | Alt 2 | Alt 3 | Alt 4 | Credit on A | Credit on B | B roof moved to 2027 | B starts in year | Section A, \$ | Section B, \$ | Alt 3 + Alt 4, \$ | Quoted price, \$ | Credit base, \$ |
| PV as quoted, both sections, base equipment, ballast | 1 | 380 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 500864 | 353248 | 0 | 854112 | 0 |
| PV Section A only, Alternates 1, 2, 3 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 594048 | 0 | 12000 | 606048 | 594048 |
| RECOMMENDED: PV Section A + Section B at Inputs size, Alternates 1 to 4, 2027 | 1 | 280 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 594048 | 290080 | 50500 | 934628 | 922628 |
| PV both sections full size, Alternates 1 to 4, 2027 | 1 | 380 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 594048 | 393680 | 50500 | 1038228 | 1026228 |
| PV Section B only, 380 modules, Alternates 2, 3 (used in the mixes) | 0 | 380 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 393680 | 12000 | 405680 | 393680 |
| Same layout, no credit: base equipment, Alternates 1, 3, 4, roof stays in 2028 | 1 | 280 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 538720 | 260288 | 50500 | 849508 | 0 |
| Fallback: Section A in 2027 with credit, Section B in 2028 without | 1 | 280 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 2 | 594048 | 290080 | 50500 | 934628 | 594048 |

… (more columns in the original file)

**Sheet: CashFlows**

| Year-by-year cash flows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Year 0 column = start of year 1. Other columns are year ends. Income positive, cost negative. NPC = minus the sum of present values. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| End of year |   | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Discount factor |   | 1 | 0.9346 | 0.8734 | 0.8163 | 0.7629 | 0.713 | 0.6663 | 0.6227 | 0.582 | 0.5439 | 0.5083 | 0.4751 | 0.444 | 0.415 |
| PV as quoted, both sections, base equipment, ballast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quoted price |   | -854112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Section B roof moved from 2028 to 2027 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Federal credit (see Inputs for conditions) |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electric bill saving |   | 0 | 47783.9 | 48733.6 | 49702.2 | 50690 | 51697.5 | 52725 | 53772.9 | 54841.6 | 55931.6 | 57043.2 | 58177 | 59333.2 | 60512.5 |
| Rider DG or PG-1 charge |   | 0 | -1020 | -1045.5 | -1071.64 | -1098.43 | -1125.89 | -1154.04 | -1182.89 | -1212.46 | -1242.77 | -1273.84 | -1305.69 | -1338.33 | -1371.79 |
| Monitoring and maintenance |   | 0 | -8064 | -8265.6 | -8472.24 | -8684.05 | -8901.15 | -9123.68 | -9351.77 | -9585.56 | -9825.2 | -10070.8 | -10322.6 | -10580.7 | -10845.2 |
| Inverter replacement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -57615 |
| Lift and reinstall array for reroofing |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow |   | -854112 | 38699.9 | 39422.5 | 40158.3 | 40907.5 | 41670.4 | 42447.3 | 43238.2 | 44043.6 | 44863.6 | 45698.6 | 46548.7 | 47414.2 | -9319.52 |
| Present value |   | -854112 | 36168.1 | 34433.1 | 32781.1 | 31208.2 | 29710.5 | 28284.4 | 26926.6 | 25633.8 | 24402.8 | 23230.8 | 22114.9 | 21052.5 | -3867.27 |
| NPC (\$), and cost per year over its life | 477333 | 40960.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PV Section A only, Alternates 1, 2, 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quoted price |   | -606048 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Section B roof moved from 2028 to 2027 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Federal credit (see Inputs for conditions) |   | 0 | 178214 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electric bill saving |   | 0 | 28600.3 | 29168.8 | 29748.5 | 30339.7 | 30942.7 | 31557.7 | 32184.9 | 32824.6 | 33477 | 34142.4 | 34820.9 | 35513 | 36218.8 |
| Rider DG or PG-1 charge |   | 0 | -144 | -147.6 | -151.29 | -155.072 | -158.949 | -162.923 | -166.996 | -171.171 | -175.45 | -179.836 | -184.332 | -188.94 | -193.664 |
| Monitoring and maintenance |   | 0 | -4659.2 | -4775.68 | -4895.07 | -5017.45 | -5142.89 | -5271.46 | -5403.24 | -5538.32 | -5676.78 | -5818.7 | -5964.17 | -6113.27 | -6266.11 |
| Inverter replacement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -33288.7 |
| Lift and reinstall array for reroofing |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow |   | -606048 | 202012 | 24245.5 | 24702.1 | 25167.2 | 25640.9 | 26123.3 | 26614.7 | 27115.1 | 27624.8 | 28143.8 | 28672.4 | 29210.8 | -3529.63 |
| Present value |   | -606048 | 188796 | 21176.9 | 20164.3 | 19200 | 18281.6 | 17407.1 | 16574.3 | 15781.2 | 15026 | 14306.9 | 13622.1 | 12969.9 | -1464.67 |
| NPC (\$), and cost per year over its life | 206314 | 17703.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RECOMMENDED: PV Section A + Section B at Inputs size, Alternates 1 to 4, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quoted price |   | -934628 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Section B roof moved from 2028 to 2027 |   | -394175 | 406000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Federal credit (see Inputs for conditions) |   | 0 | 276788 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electric bill saving |   | 0 | 42738.3 | 43587.7 | 44454 | 45337.5 | 46238.6 | 47157.6 | 48094.8 | 49050.7 | 50025.6 | 51019.9 | 52033.9 | 53068.1 | 54122.8 |
| Rider DG or PG-1 charge |   | 0 | -1020 | -1045.5 | -1071.64 | -1098.43 | -1125.89 | -1154.04 | -1182.89 | -1212.46 | -1242.77 | -1273.84 | -1305.69 | -1338.33 | -1371.79 |
| Monitoring and maintenance |   | 0 | -7168 | -7347.2 | -7530.88 | -7719.15 | -7912.13 | -8109.93 | -8312.68 | -8520.5 | -8733.51 | -8951.85 | -9175.65 | -9405.04 | -9640.16 |
| Inverter replacement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -51213.4 |
| Lift and reinstall array for reroofing |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow |   | -1,328,802.76 | 717339 | 35195 | 35851.5 | 36519.9 | 37200.6 | 37893.6 | 38599.3 | 39317.8 | 40049.3 | 40794.2 | 41552.6 | 42324.7 | -8102.53 |
| Present value |   | -1,328,802.76 | 670410 | 30740.7 | 29265.5 | 27860.9 | 26523.5 | 25250.1 | 24037.7 | 22883.3 | 21784.2 | 20737.7 | 19741.3 | 18792.7 | -3362.26 |
| NPC (\$), and cost per year over its life | 355029 | 30465.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PV both sections full size, Alternates 1 to 4, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quoted price |   | -1038228 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Section B roof moved from 2028 to 2027 |   | -394175 | 406000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Federal credit (see Inputs for conditions) |   | 0 | 307868 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electric bill saving |   | 0 | 47783.9 | 48733.6 | 49702.2 | 50690 | 51697.5 | 52725 | 53772.9 | 54841.6 | 55931.6 | 57043.2 | 58177 | 59333.2 | 60512.5 |
| Rider DG or PG-1 charge |   | 0 | -1020 | -1045.5 | -1071.64 | -1098.43 | -1125.89 | -1154.04 | -1182.89 | -1212.46 | -1242.77 | -1273.84 | -1305.69 | -1338.33 | -1371.79 |
| Monitoring and maintenance |   | 0 | -8064 | -8265.6 | -8472.24 | -8684.05 | -8901.15 | -9123.68 | -9351.77 | -9585.56 | -9825.2 | -10070.8 | -10322.6 | -10580.7 | -10845.2 |
| Inverter replacement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -57615 |
| Lift and reinstall array for reroofing |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow |   | -1,432,402.76 | 752568 | 39422.5 | 40158.3 | 40907.5 | 41670.4 | 42447.3 | 43238.2 | 44043.6 | 44863.6 | 45698.6 | 46548.7 | 47414.2 | -9319.52 |
| Present value |   | -1,432,402.76 | 703335 | 34433.1 | 32781.1 | 31208.2 | 29710.5 | 28284.4 | 26926.6 | 25633.8 | 24402.8 | 23230.8 | 22114.9 | 21052.5 | -3867.27 |
| NPC (\$), and cost per year over its life | 388457 | 33333.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PV Section B only, 380 modules, Alternates 2, 3 (used in the mixes) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quoted price |   | -405680 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Section B roof moved from 2028 to 2027 |   | -394175 | 406000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Federal credit (see Inputs for conditions) |   | 0 | 118104 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electric bill saving |   | 0 | 21502.2 | 21929.6 | 22365.4 | 22809.9 | 23263.3 | 23725.6 | 24197.2 | 24678.1 | 25168.6 | 25668.8 | 26179 | 26699.3 | 27229.9 |
| Rider DG or PG-1 charge |   | 0 | -144 | -147.6 | -151.29 | -155.072 | -158.949 | -162.923 | -166.996 | -171.171 | -175.45 | -179.836 | -184.332 | -188.94 | -193.664 |
| Monitoring and maintenance |   | 0 | -3404.8 | -3489.92 | -3577.17 | -3666.6 | -3758.26 | -3852.22 | -3948.52 | -4047.24 | -4148.42 | -4252.13 | -4358.43 | -4467.39 | -4579.08 |
| Inverter replacement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -24326.3 |

… (65 more rows and more columns in the original file)

**Sheet: Bills**

| Electric bills with and without solar, 2026 tariff |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every month is re-billed on Schedule LGS from the metered kWh less solar used on site, and the new peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bill after solar, \$ | No solar | A+0 | A+20 | A+40 | A+60 | A+80 | A+100 | A+120 | A+140 | A+160 | A+180 | A+200 | A+220 | A+240 | A+260 |
| Nov 2025 | 34262.5 | 32522.8 | 32461.7 | 32400.7 | 32339.7 | 32278.7 | 32217.7 | 32156.7 | 32095.7 | 32034.7 | 31973.7 | 31912.7 | 31851.7 | 31790.6 | 31729.6 |
| Dec 2025 | 34325.7 | 32837.9 | 32785.5 | 32733.2 | 32680.8 | 32628.5 | 32576.1 | 32523.7 | 32471.4 | 32419 | 32366.7 | 32314.3 | 32261.9 | 32209.6 | 32157.2 |
| Jan 2026 | 33236.2 | 31615.6 | 31560 | 31504.4 | 31448.8 | 31393.2 | 31337.6 | 31282 | 31226.4 | 31170.8 | 31115.2 | 31059.6 | 31003.9 | 30948.3 | 30892.7 |
| Feb 2026 | 33316.5 | 31314.5 | 31250.8 | 31187 | 31123.2 | 31059.4 | 30995.7 | 30931.9 | 30868.1 | 30804.3 | 30740.6 | 30676.8 | 30613 | 30549.2 | 30485.5 |
| Mar 2026 | 37091.6 | 34802.6 | 34714.3 | 34626 | 34537.8 | 34449.5 | 34362.6 | 34274.4 | 34186.1 | 34097.8 | 34009.5 | 33921.3 | 33833 | 33746.1 | 33658.1 |
| Apr 2026 | 38128.6 | 35179.6 | 35082.8 | 34986 | 34889.2 | 34792.4 | 34695.6 | 34598.8 | 34502 | 34405.2 | 34308.4 | 34211.5 | 34114.7 | 34017.9 | 33921.1 |
| May 2026 | 39093.1 | 36051.2 | 35946.6 | 35842.1 | 35737.5 | 35632.9 | 35528.4 | 35423.8 | 35319.3 | 35214.7 | 35110.1 | 35005.6 | 34901 | 34796.4 | 34692.2 |
| Jun 2026 | 41081.6 | 38013.6 | 37902.6 | 37791.6 | 37680.6 | 37569.6 | 37458.6 | 37347.6 | 37238.1 | 37132.7 | 37027.4 | 36922.1 | 36816.8 | 36711.5 | 36606.2 |
| Jul 2026 | 41976.1 | 39005.3 | 38896.7 | 38788.1 | 38679.5 | 38571 | 38462.4 | 38353.8 | 38245.2 | 38136.7 | 38028.1 | 37919.5 | 37810.9 | 37702.3 | 37593.8 |
| Aug 2026 | 41512.3 | 38578.9 | 38476.5 | 38374 | 38271.6 | 38169.1 | 38066.7 | 37964.3 | 37861.8 | 37759.4 | 37656.9 | 37554.5 | 37452.1 | 37349.6 | 37247.2 |
| Sep 2026 | 39973.2 | 37603.7 | 37515.4 | 37427.1 | 37338.8 | 37250.5 | 37162.2 | 37073.9 | 36985.6 | 36897.3 | 36809 | 36720.7 | 36632.4 | 36544.1 | 36455.8 |
| Oct 2026 | 38893.5 | 36764.9 | 36683.1 | 36601.2 | 36519.3 | 36437.5 | 36355.6 | 36273.7 | 36191.9 | 36110 | 36028.1 | 35946.3 | 35864.4 | 35782.5 | 35700.7 |
| Year | 452891 | 424291 | 423276 | 422262 | 421247 | 420232 | 419219 | 418205 | 417191 | 416183 | 415174 | 414165 | 413156 | 412148 | 411140 |
| Saving on the bill (before Rider DG or PG-1) | 0 | 28600.3 | 29614.9 | 30629.5 | 31644.1 | 32658.6 | 33671.8 | 34686.4 | 35699.5 | 36708.4 | 37717.3 | 38726.2 | 39735.1 | 40742.6 | 41750.9 |
| Saving per solar kWh used |   | 0.0663 | 0.0661 | 0.0659 | 0.0657 | 0.0656 | 0.0654 | 0.0653 | 0.0652 | 0.065 | 0.0649 | 0.0648 | 0.0647 | 0.0646 | 0.0645 |
| Check: tariff formula against bills as sent |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Formula | Billed | Difference |   |   |   |   |   |   |   |   |   |   |   |   |
| Nov 2025 | 34262.5 | 34262.2 | 0.2828 |   |   |   |   |   |   |   |   |   |   |   |   |
| Dec 2025 | 34325.7 | 34325.4 | 0.2838 |   |   |   |   |   |   |   |   |   |   |   |   |
| Jan 2026 | 33236.2 | 33235.9 | 0.2838 |   |   |   |   |   |   |   |   |   |   |   |   |
| Feb 2026 | 33316.5 | 33317.1 | -0.5656 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mar 2026 | 37091.6 | 37091.9 | -0.2883 |   |   |   |   |   |   |   |   |   |   |   |   |
| Apr 2026 | 38128.6 | 38128.1 | 0.5644 |   |   |   |   |   |   |   |   |   |   |   |   |
| May 2026 | 39093.1 | 39092.8 | 0.2811 |   |   |   |   |   |   |   |   |   |   |   |   |
| Jun 2026 | 41081.6 | 41081.6 | 0.0017 |   |   |   |   |   |   |   |   |   |   |   |   |
| Jul 2026 | 41976.1 | 41975.6 | 0.5701 |   |   |   |   |   |   |   |   |   |   |   |   |
| Aug 2026 | 41512.3 | 41512.9 | -0.5663 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sep 2026 | 39973.2 | 39973.2 | -0.0008 |   |   |   |   |   |   |   |   |   |   |   |   |
| Oct 2026 | 38893.5 | 38893.5 | 0.0013 |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | 452891 | 452890 | 0.848 |   |   |   |   |   |   |   |   |   |   |   |   |
| Average cost per kWh (the rate Red Chute used) | 0.0907 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: PV\_Model**

| Photovoltaic model: monthly results for a normal weather year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values from the 15-minute model (see Method). Column head = modules on Section B, with all 520 modules on Section A. "B only" = 380 modules on Section B, none on A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Solar electricity used in the plant, kWh |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | No solar | A+0 | A+20 | A+40 | A+60 | A+80 | A+100 | A+120 | A+140 | A+160 | A+180 | A+200 | A+220 | A+240 | A+260 |
| Nov 2025 | 0 | 26175.6 | 27182.3 | 28189.1 | 29195.8 | 30202.6 | 31209.3 | 32216.1 | 33222.8 | 34229.6 | 35236.3 | 36243.1 | 37249.8 | 38256.6 | 39263.3 |
| Dec 2025 | 0 | 22464.3 | 23328.3 | 24192.3 | 25056.4 | 25920.4 | 26784.4 | 27648.4 | 28512.4 | 29376.4 | 30240.4 | 31104.4 | 31968.5 | 32832.5 | 33696.5 |
| Jan 2026 | 0 | 23858.3 | 24775.9 | 25693.5 | 26611.2 | 27528.8 | 28446.4 | 29364 | 30281.7 | 31199.3 | 32116.9 | 33034.5 | 33952.2 | 34869.8 | 35787.4 |
| Feb 2026 | 0 | 27361.4 | 28413.7 | 29466.1 | 30518.4 | 31570.8 | 32623.1 | 33675.5 | 34727.9 | 35780.2 | 36832.6 | 37884.9 | 38937.3 | 39989.7 | 41042 |
| Mar 2026 | 0 | 36646.8 | 38056.5 | 39466.3 | 40876 | 42285.7 | 43695.5 | 45105.2 | 46514.9 | 47924.7 | 49334.4 | 50744.1 | 52153.8 | 53563.6 | 54970.2 |
| Apr 2026 | 0 | 41535.1 | 43132.6 | 44730.1 | 46327.6 | 47925.1 | 49522.6 | 51120.1 | 52717.6 | 54315.1 | 55912.6 | 57510.1 | 59107.6 | 60705.1 | 62302.6 |
| May 2026 | 0 | 44849.8 | 46575.3 | 48300.7 | 50026.2 | 51751.7 | 53477.2 | 55202.6 | 56928.1 | 58653.6 | 60379.1 | 62104.5 | 63830 | 65555.5 | 67274.7 |
| Jun 2026 | 0 | 45185.5 | 46923.4 | 48661.3 | 50399.2 | 52137.1 | 53875 | 55612.9 | 57350.8 | 59088.7 | 60826.6 | 62564.5 | 64302.4 | 66040.3 | 67778.2 |
| Jul 2026 | 0 | 46585.3 | 48377 | 50168.7 | 51960.5 | 53752.2 | 55544 | 57335.7 | 59127.4 | 60919.2 | 62710.9 | 64502.7 | 66294.4 | 68086.1 | 69877.9 |
| Aug 2026 | 0 | 43950.9 | 45641.4 | 47331.8 | 49022.2 | 50712.7 | 52403.1 | 54093.5 | 55784 | 57474.4 | 59164.9 | 60855.3 | 62545.7 | 64236.2 | 65926.4 |
| Sep 2026 | 0 | 37882.4 | 39339.4 | 40796.4 | 42253.5 | 43710.5 | 45167.5 | 46624.5 | 48081.5 | 49538.5 | 50995.6 | 52452.6 | 53909.6 | 55366.6 | 56823.6 |
| Oct 2026 | 0 | 35125.2 | 36476.1 | 37827.1 | 39178.1 | 40529 | 41880 | 43231 | 44581.9 | 45932.9 | 47283.9 | 48634.9 | 49985.8 | 51336.8 | 52687.8 |
| Year | 0 | 431621 | 448222 | 464823 | 481425 | 498027 | 514628 | 531230 | 547831 | 564433 | 581034 | 597636 | 614237 | 630839 | 647431 |
| Solar electricity sent back to the grid, kWh (not counted by Brookhaven) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | No solar | A+0 | A+20 | A+40 | A+60 | A+80 | A+100 | A+120 | A+140 | A+160 | A+180 | A+200 | A+220 | A+240 | A+260 |
| Nov 2025 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 2025 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jan 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Feb 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mar 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Apr 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| May 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jun 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jul 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Aug 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sep 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Oct 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Year | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Highest 15-minute demand after solar, kW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | No solar | A+0 | A+20 | A+40 | A+60 | A+80 | A+100 | A+120 | A+140 | A+160 | A+180 | A+200 | A+220 | A+240 | A+260 |
| Nov 2025 | 831.9 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 | 821.1 |
| Dec 2025 | 816.3 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 | 807.4 |
| Jan 2026 | 783.1 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 | 770.8 |
| Feb 2026 | 825.4 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 | 801.2 |
| Mar 2026 | 869.5 | 864.7 | 864.5 | 864.3 | 864.1 | 863.9 | 863.8 | 863.6 | 863.4 | 863.2 | 863 | 862.8 | 862.6 | 862.5 | 862.3 |
| Apr 2026 | 890.2 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 | 859.8 |
| May 2026 | 877.5 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 | 854.7 |
| Jun 2026 | 924.2 | 901 | 900.6 | 900.2 | 899.8 | 899.4 | 899 | 898.6 | 898.3 | 898.3 | 898.3 | 898.3 | 898.3 | 898.3 | 898.3 |
| Jul 2026 | 913.8 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 | 903.4 |
| Aug 2026 | 913.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 | 894.8 |
| Sep 2026 | 911.2 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 |
| Oct 2026 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 | 890.6 |
| Highest | 924.2 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 | 906 |
| Metered plant use, kWh (meter E-40117-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | kWh | Peak kW |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nov 2025 | 367973 | 831.88 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dec 2025 | 372675 | 816.28 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jan 2026 | 362481 | 783.08 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feb 2026 | 353887 | 825.44 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mar 2026 | 405841 | 869.52 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Apr 2026 | 418101 | 890.16 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| May 2026 | 436994 | 877.48 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jun 2026 | 458856 | 924.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jul 2026 | 476057 | 913.76 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Aug 2026 | 468403 | 913.84 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sep 2026 | 443615 | 911.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (7 more rows and more columns in the original file)

… (4 more sheets in the original file: Thermal\_Model, Weather, Method, Checks)

## PE-26-1184\_memo.docx

[Open the file](output/PE-26-1184_memo.docx) · Word document, 272 KB

**MEMO: Rooftop renewable study, capital line 27-11**

**To:** Maria Stone, Plant Engineering Manager **From:** Energy Engineer **Work order:** PE-26-1184 **Due:** January 22, 2027

#### Recommendation

**Build solar electric panels, not solar hot water, and build them in 2027.** Cover all of roof Section A and about three quarters of Section B, after Section B gets its new roof. This cuts **285 metric tons** in the first year and **278 in 2032**, against the 247 Brookhaven requires. No other option we studied meets the target with a safe margin at a lower net present cost.

Neither offer works as written. The hot water system would save about 66 tons, not 268, because it mostly replaces heat the plant already recovers for free. The solar electric quote needs all four of its alternates and a new Section B roof.

| **Cost**                                  | **Amount**    | **Note**                                                                                                         |
|-------------------------------------------|---------------|------------------------------------------------------------------------------------------------------------------|
| Firm quoted price, with Alternates 1 to 4 | \$934,600     | 800 panels, 448 kW                                                                                               |
| **Request for line 27-11**                | **\$995,000** | Adds \$60,000, my estimate, for items not in the quote. Placeholder was \$1,100,000.                             |
| Federal tax credit, 30%                   | \$276,800     | Only if running by December 31, 2027, with Alternate 2 equipment. Our tax adviser must confirm.                  |
| **Net present cost, 25 years, pre-tax**   | **\$355,000** | At quoted prices. **\$614,000 if we lose the credit** after ordering. Bill savings are about \$42,700 in year 1. |
| Section B roof (line 28-02, moved up)     | \$394,200     | Already planned for 2028 at \$406,000. Not extra scope.                                                          |

##### What the committee needs to approve on February 18

- \$995,000 on line 27-11 in 2027.

- Moving the Section B roof from 2028 to summer 2027. All 2027 lines then total \$1.93 million, within the \$2.15 million limit.

##### Key dates

| **Date**                   | **What happens**                                                                                                            |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **January 29, 2027**       | Maria approves a \$3,500 deposit, credited to the order, so the utility study starts before the meeting                     |
| **February 12**            | Tax adviser confirms the credit in writing                                                                                  |
| **February 19 and 26**     | Give the roofer 90 days' notice; order the solar equipment                                                                  |
| **March 12**               | Plan goes to Brookhaven                                                                                                     |
| **May 24 to June 25**      | New roof on Section B                                                                                                       |
| **August 2 to October 15** | Panels go up, Section A first. Plant outage of 8 hours on Sunday, September 12                                              |
| **November 15**            | Both sections running, 46 days before the **December 31, 2027** credit deadline. Brookhaven's own deadline is a year later. |

**The main risk is the calendar.** If Section B is late, the plant can still meet Brookhaven's 2028 date, but the net present cost rises to about \$421,000.

#### 1. What each technology would deliver here

| **Technology**                      | **Vendor's tons** | **Our tons, as offered** | **Our tons, best arrangement** | **Energy saved per year, best arrangement** |
|-------------------------------------|-------------------|--------------------------|--------------------------------|---------------------------------------------|
| V30 evacuated tube, Section A       | 268               | 66                       | 142, tie-in moved to V-124     | 2,781 MMBtu gas, less 13,200 kWh of pumping |
| F42 flat plate, Section A           | 226               | 68                       | 129, tie-in moved to V-124     | 2,510 MMBtu gas, less 11,100 kWh of pumping |
| Solar electric, Section A (291 kW)  | 185               | 0 claimable \*           | 186                            | 431,600 kWh                                 |
| Solar electric, Section B (213 kW)  | 135               | 0 claimable \*           | 136                            | 315,400 kWh                                 |
| **Recommended: A plus 157 kW on B** | **–**             | **–**                    | **285**                        | **663,700 kWh**                             |

Normal weather year, first year of operation, Brookhaven's factors and net method. \* The base quote leaves the renewable energy certificates with Red Chute for 15 years. Without them we cannot make the claim.

(picture: Bar chart of tons in 2032 by option against the 247 ton requirement)

*Figure 1. Tons in 2032 by option, after panel output has declined.*

##### Why the hot water offer falls so far short

Helioterra ties in at the cold water header, ahead of HR-1. HR-1 already warms city water from about 68 F to 103 F with compressor heat that is otherwise thrown away. If solar warms the water first, HR-1 picks up less. Opal Singh's test runs and the hourly trend agree on this, and it means about 62% of the solar heat only replaces free heat. Helioterra also applied the tube efficiency to the gross collector area, when the rating sheet is based on the aperture, which is a third smaller.

(picture: Waterfall chart from 268 vendor tons to 66 tons)

*Figure 2. From Helioterra's 268 tons to ours, V30 evacuated tube.*

Moving the tie-in to the blanked tee at V-124, after HR-1, fixes the first fault at no change in price. It still cannot reach 247. The gas heaters have only 3,261 MMBtu a year left to do, so **even a system that did all of it would save 211 tons**. The plant uses 10.4 million gallons a year, not the 12.8 million in the proposal, because Sundays and holidays have almost no draw.

##### Where the solar electric quote differs

The energy estimate is sound. We get 1,482 kWh per kW using our weather, corrected because the file year was 4.9% sunnier than normal. Red Chute shows 1,480. Set against our meter every 15 minutes, almost none is sent to the grid. The dollars are too high. Red Chute values each kWh at our average cost of \$0.0907. Solar saves only the last energy block, fuel and riders, and barely touches our peak, so it is worth **\$0.064**. With both sections full that is \$47,800 a year, not \$67,700.

#### 2. What each would cost

| **Option**                           | **Quoted price** | **Federal credit** | **Net present cost** | **Cost per ton \*** | **Tons, 2032** | **Meets 247?** |
|--------------------------------------|------------------|--------------------|----------------------|---------------------|----------------|----------------|
| V30 tubes as offered                 | \$742,000        | \$0                | \$747,000            | \$1,075             | 66             | No             |
| V30 tubes at V-124                   | \$742,000        | \$0                | \$612,000            | \$407               | 142            | No             |
| F42 plates as offered                | \$655,000        | \$0                | \$657,000            | \$915               | 68             | No             |
| F42 plates at V-124                  | \$655,000        | \$0                | \$549,000            | \$403               | 129            | No             |
| Solar electric, Section A only       | \$606,000        | \$178,200          | \$206,000            | \$95                | 181            | No             |
| **Recommended: A + 280 panels on B** | **\$934,600**    | **\$276,800**      | **\$355,000**        | **\$107**           | **278**        | **Yes**        |
| Solar electric, both sections full   | \$1,038,200      | \$307,900          | \$388,000            | \$104               | 313            | Yes            |
| Mix: F42 on A, electric on B         | \$1,060,700      | \$118,100          | \$672,000            | \$236               | 261            | Yes, thin      |
| Mix: V30 on A, electric on B         | \$1,147,700      | \$118,100          | \$735,000            | \$246               | 274            | Yes            |

\* Net present cost spread evenly over the equipment's life (25 years electric, 20 thermal), per first-year ton.

Anita Barnes's basis: 7% discount rate, pre-tax, her price increases. The figures include maintenance, an inverter replacement in year 13, lifting the panels when each roof is next replaced (2043 and 2047), and \$14,700 for doing the Section B roof a year early. They leave out my \$60,000 allowance. If we spend all of it, the recommended figure becomes \$415,000.

**Federal credit.** Both vendors show 30%. My reading of current law, which our tax adviser must confirm, is:

- Solar hot water gets nothing for work started now. Even with a 30% credit, both mixes would cost more than the recommendation.

- Solar electric that starts now must be in service by December 31, 2027.

- Equipment from companies in China fails the foreign-content test. That rules out the base modules and inverters. Alternate 2 costs \$85,100 here and protects \$276,800.

#### 3. What to build

**Size: 800 modules, 448 kW.** Section A takes 520. Section B takes 280 of a possible 380. Section B with 200 modules would just make 247 tons in 2032 if everything goes to plan. I chose 280 because it is the smallest step that still makes it, at 250 tons, if four things go wrong together: sun data 5% high, 3 points more soiling, 1.5 points more downtime, and faster aging. That margin adds \$27,000 of net present cost. Missing the target would cost us our supplier tier. Filling Section B adds a further \$33,000 that we do not need to spend.

| **Alternate**                           | **Cost** | **Take it?** | **Why**                                                                                                                                   |
|-----------------------------------------|----------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Attached racking, Section A         | \$37,900 | Yes          | Ballasted racking weighs 5.4 psf and Section A can carry 4.0. Attached racking is 2.9. Section B can take ballast once rebuilt (8.5 psf). |
| 2\. Peachtree modules, Brazos inverters | \$85,100 | Yes          | Needed for the federal credit. Adds 13 weeks of lead time.                                                                                |
| 3\. Keep the certificates               | \$12,000 | Yes          | Without them Brookhaven's auditor will not accept the claim.                                                                              |
| 4\. Relay, transfer trip, witness test  | \$38,500 | Yes          | Total inverters of about 360 kW exceed the utility's 300 kW limit for simple connection.                                                  |

##### Order of work

(picture: Timeline from February to December 2027)

*Figure 3. Planned sequence, 2027.*

1.  **Roof first.** Section B is torn off and rebuilt as soon as the May 15 window and 90 days' notice allow. Nothing goes on the old membrane.

2.  **Section A next.** It can start up alone on the utility's simple connection (Rider DG), since it is only 240 kW. That secures \$178,200 of the credit even if Section B or the utility study runs late.

3.  **One outage.** Fit the relay and both tie-ins on Sunday, September 12.

4.  **Section B last,** then the witness test and permission to run both under Schedule PG-1.

5.  **Records from day one.** Claimed savings are the two solar meters less anything the utility meter shows going out.

#### 4. What could stop it

| **Risk**                                  | **Effect**                                                          | **What we do about it**                                                                                                             |
|-------------------------------------------|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Not in service by December 31, 2027       | Lose up to \$276,800. Tons still met if running by the end of 2028. | Order by February 26. Waiting until the quotes lapse on March 31 leaves only 9 days of float.                                       |
| Tax adviser says no credit                | Net present cost \$614,000 if Alternate 2 is already bought         | Get the answer before ordering. If no, drop Alternate 2 and leave the roof in 2028: \$514,000, target still met.                    |
| Section B roof not ready                  | Section A alone gives 181 tons in 2032 and misses the target        | Tear-off must start by August 27 to finish inside the window. If it slips, build B in 2028 without credit: about \$421,000.         |
| Utility study finds upgrades or runs late | Cost not quoted; Section B delayed                                  | Start the study by February 12. Section A runs alone meanwhile.                                                                     |
| Costs the quotes leave out                | Sales tax, structural letter, permits, study fees above \$2,500     | \$60,000 allowance is my estimate. Anita should confirm the sales tax treatment, which could be the largest item.                   |
| Less output than modeled                  | 250 tons with all four setbacks at once                             | Wash panels yearly and check monthly output. Section D's smokehouse film is close to Section B. Space is left for 100 more modules. |
| Tear-off above product assembly           | Food safety and production stoppage                                 | Roofer and Quality agree on a dust and leak plan before notice is given.                                                            |

##### Decide or commit first

| **By**          | **Who**            | **Decision or commitment**                                                                                  |
|-----------------|--------------------|-------------------------------------------------------------------------------------------------------------|
| **January 29**  | Maria              | Approve the \$3,500 deposit. It is at risk only if the project is rejected.                                 |
| **February 5**  | Red Chute          | Confirm inverter count for 280 modules on Section B (see below), and firm delivery in 22 weeks.             |
| **February 12** | Anita, tax adviser | Written view on the credit. Red Chute supplies content certificates for the Peachtree and Brazos equipment. |
| **February 12** | Utility (RRP&L)    | Agree in writing to start Section A first on Rider DG. I assumed this is allowed; the tariff does not say.  |
| **February 12** | Betty Yazzie       | A roofer's price and crew for May 24, and the membrane maker's terms for attachments on Section A.          |
| **February 18** | Committee          | Approve \$995,000 and the roof move.                                                                        |
| **February 26** | Maria              | Structural letter for both sections in hand, then place the order with Alternates 1 to 4.                   |

**One saving to ask for.** With five inverters instead of six, the total would be exactly 300 kW. That would avoid Alternate 4 and the long utility study, and my model still gives 279 tons in year 1. Red Chute has not quoted this, so it is not in the figures. Ask now, before the utility application goes in.

**How sure these numbers are.** The choice does not depend on fine detail: solar hot water is capped at 211 tons whatever its efficiency. The hot water figures could move by about 10%, since Helioterra gave no pump, pipe or tank loss data and I assumed values. The workbook lists every assumption, the monthly results and the method. Prices and rates are in the yellow cells on its Inputs sheet.
