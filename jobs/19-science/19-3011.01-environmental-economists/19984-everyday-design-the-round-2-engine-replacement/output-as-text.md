# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Round\_2\_Plan\_Workbook.xlsx

[Open the file](output/Round_2_Plan_Workbook.xlsx) · Excel workbook, 1.9 MB

**Sheet: Plan**

| Round 2 engine replacement program: plan calculator |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick an offer for each category in the yellow cells. Prices, sign-up rates and goals are on Inputs. Results update at once. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Offers and expected results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Category | Offer | Qualifying units | Expected awards | Would have replaced anyway | Surplus awards | Surplus tons | Community tons | Community share of tons | Incentives | Award handling | Incentives + handling | Cost per surplus ton | Incentive per award | key |   |
| Loader / handler | 55% Tier 4 Final diesel | 57 | 23.0224 | 4.0039 | 19.0185 | 165.876 | 91.6909 | 0.5528 | 4,279,871.41 | 119717 | 4,399,588.10 | 26523.3 | 185900 | Loader / handler\|55% Tier 4 Final diesel |   |
| Yard tractor | 40% Tier 4 Final diesel | 33 | 11.088 | 3.168 | 7.92 | 28.2054 | 26.9634 | 0.956 | 616493 | 57657.6 | 674150 | 23901.4 | 55600 | Yard tractor\|40% Tier 4 Final diesel |   |
| Tug | 40% repower to Tier 3 | 15 | 5 | 1 | 4 | 171.85 | 0 | 0 | 1720000 | 26000 | 1746000 | 10160 | 344000 | Tug\|40% repower to Tier 3 |   |
| Heavy-duty truck | No offer | 76 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 |   |   | Heavy-duty truck\|No offer |   |
| Trailer refrigeration unit | No offer | 41 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 |   |   | Trailer refrigeration unit\|No offer |   |
| Total |   | 222 | 39.1104 | 8.1719 | 30.9385 | 365.932 | 118.654 | 0.3243 | 6,616,364.21 | 203374 | 6,819,738.50 | 18636.6 |   |   |   |
| 2. Tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Result | Limit | Pass? |   |   |   |   |   |   |   |   |   |   |   |   |
| Surplus tons against the planning target | 365.932 | 357.5 | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Surplus tons against the order goal | 365.932 | 325 | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Community share of surplus tons | 0.3243 | 0.3 | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Staff and handling, share of deposits | 0.1118 | 0.12 | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest year-end balance in the Account | 1,146,052.30 | 0 | PASS |   |   |   |   |   |   |   |   |   |   |   |   |
| Left in the Account at the end of 2029 | 1,910,261.50 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Cheapest combinations under the inputs now on file |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question | Incentives + handling | Loader / handler | Yard tractor | Tug | Truck | Refrigeration unit | Awards | Surplus tons | Community share | Compared with the cheapest |   |   |   |   |   |
| Cheapest set that meets every test | 6,819,738.50 | 55% Tier 4 Final diesel | 40% Tier 4 Final diesel | 40% repower to Tier 3 | No offer | No offer | 39.1104 | 365.932 | 0.3243 | 0 |   |   |   |   | 3 |
| Cheapest set if there were no community share rule | 5,595,991.61 | 40% Tier 4 Final diesel | No offer | 55% repower to Tier 3 | No offer | No offer | 23.0156 | 362.539 | 0.1597 | -1,223,746.89 |   |   |   |   | 4 |
| Cheapest set that includes a diesel truck offer | 7,107,214.88 | 55% Tier 4 Final diesel | 25% Tier 4 Final diesel | 40% repower to Tier 3 | 25% newer diesel | 40% all-electric | 53.3895 | 358.869 | 0.3045 | 287476 |   |   |   |   | 75 |
| Cheapest set that includes refrigeration units | 6,890,665.22 | 55% Tier 4 Final diesel | 40% Tier 4 Final diesel | 40% repower to Tier 3 | No offer | 25% all-electric | 42.456 | 366.981 | 0.3262 | 70926.7 |   |   |   |   | 12 |
| What the community share rule adds | 1,223,746.89 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Are the chosen offers the cheapest set? | Yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combinations that pass every test | 88 | 54000 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fractions of an award are kept in the arithmetic. They are expected values, not a forecast for any one owner. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Change them here and every other sheet updates. Nothing else needs typing except the offers on Plan and the yellow cells on Review\_2028. |   |   |   |   |   |   |   |   |
| 1. Goals and money |   |   |   |   |   |   |   |   |
| Order goal, lifetime tons of surplus NOx | 325 | Appendix C.3(a) |   |   |   |   |   |   |
| Planning margin | 0.1 | June 17 minutes, item 3 |   |   |   |   |   |   |
| Community share required | 0.3 | Appendix C.3(b) |   |   |   |   |   |   |
| Deposit available in 2027 | 2800000 | Appendix C.2, due January 15, 2027 |   |   |   |   |   |   |
| Deposit available in 2028 | 3400000 | Appendix C.2, due January 14, 2028 |   |   |   |   |   |   |
| Deposit available in 2029 | 3400000 | Appendix C.2, due January 16, 2029 |   |   |   |   |   |   |
| Program staff, outreach and reporting, per year | 290000 | Round 1 closeout |   |   |   |   |   |   |
| Award handling, per award | 5200 | Round 1 closeout |   |   |   |   |   |   |
| Administrative cost limit, share of deposits | 0.12 | Appendix C.7 |   |   |   |   |   |   |
| Share of payments falling in 2027 | 0.2 | Round 1 closeout, Timing. Handling is assumed to follow the same pattern. |   |   |   |   |   |   |
| Share of payments falling in 2028 | 0.45 | Round 1 closeout |   |   |   |   |   |   |
| Share of payments falling in 2029 | 0.35 | Round 1 closeout |   |   |   |   |   |   |
| Grams per short ton | 907185 | Planning factors |   |   |   |   |   |   |
| Planning target, tons | 357.5 |   |   |   |   |   |   |   |
| Total deposits | 9600000 |   |   |   |   |   |   |   |
| Most awards the 12% limit allows | 54.2308 |   |   |   |   |   |   |   |
| Most incentive + handling the deposits can pay on this timing | 8,646,153.85 |   |   |   |   |   |   |   |
| 2. By category |   |   |   |   |   |   |   |   |
| Category | Counted life, years | Minimum use (hours or miles) | Sign-up rate: signed / said yes | Option A price | Option B price | Option A engine class | Option B engine class | Options |
| Loader / handler | 7 | 750 | 0.72 | 338000 | 735000 | Tier 4F | Zero | A: Tier 4 Final diesel. B: electric, incl. power supply |
| Yard tractor | 6 | 750 | 0.72 | 139000 | 342000 | Tier 4F | Zero | A: Tier 4 Final diesel. B: battery-electric, incl. charger |
| Tug | 10 | 750 | 0.8 | 860000 | 1900000 | Tier 3 | Tier 4 | A: repower to Tier 3. B: repower to Tier 4 |
| Heavy-duty truck | 5 | 12000 | 0.64 | 146000 | 415000 | MY 2021 and newer | Zero | A: MY 2021 or newer diesel. B: battery-electric, incl. charger |
| Trailer refrigeration unit | 4 | 750 | 0.68 | not offered | 64000 | not offered | Zero | B only: all-electric unit, incl. dock plug |
| Sign-up rates come from the Round 1 closeout: trucks 64%, land equipment 72% (used for loaders and yard tractors), tugs 80%, all categories 68% (used for refrigeration units, as the closeout advises). |   |   |   |   |   |   |   |   |
| 3. NOx factors and the engines that qualify |   |   |   |   |   |   |   |   |
| Category | Engine class | NOx factor (g/mile for trucks, g/hp-hr for the rest) | Qualifies under Table C-1? (1 = yes) | Lookup key |   |   |   |   |
| Heavy-duty truck | MY 2003 and older | 15.6 | 1 | Heavy-duty truck\|MY 2003 and older |   |   |   |   |
| Heavy-duty truck | MY 2004-2006 | 10.4 | 1 | Heavy-duty truck\|MY 2004-2006 |   |   |   |   |
| Heavy-duty truck | MY 2007-2009 | 8.2 | 1 | Heavy-duty truck\|MY 2007-2009 |   |   |   |   |
| Heavy-duty truck | MY 2010-2020 | 2.9 | 0 | Heavy-duty truck\|MY 2010-2020 |   |   |   |   |
| Heavy-duty truck | MY 2021 and newer | 1.9 | 0 | Heavy-duty truck\|MY 2021 and newer |   |   |   |   |
| Heavy-duty truck | Zero | 0 | 0 | Heavy-duty truck\|Zero |   |   |   |   |
| Loader / handler | Tier 0 | 8.4 | 1 | Loader / handler\|Tier 0 |   |   |   |   |
| Loader / handler | Tier 1 | 5.6 | 1 | Loader / handler\|Tier 1 |   |   |   |   |
| Loader / handler | Tier 2 | 4.1 | 1 | Loader / handler\|Tier 2 |   |   |   |   |
| Loader / handler | Tier 3 | 2.5 | 0 | Loader / handler\|Tier 3 |   |   |   |   |
| Loader / handler | Tier 4i | 2.2 | 0 | Loader / handler\|Tier 4i |   |   |   |   |
| Loader / handler | Tier 4F | 0.3 | 0 | Loader / handler\|Tier 4F |   |   |   |   |
| Loader / handler | Zero | 0 | 0 | Loader / handler\|Zero |   |   |   |   |
| Yard tractor | Tier 0 | 8.4 | 1 | Yard tractor\|Tier 0 |   |   |   |   |
| Yard tractor | Tier 1 | 5.6 | 1 | Yard tractor\|Tier 1 |   |   |   |   |
| Yard tractor | Tier 2 | 4.1 | 1 | Yard tractor\|Tier 2 |   |   |   |   |
| Yard tractor | Tier 3 | 2.5 | 1 | Yard tractor\|Tier 3 |   |   |   |   |
| Yard tractor | Tier 4i | 2.2 | 0 | Yard tractor\|Tier 4i |   |   |   |   |
| Yard tractor | Tier 4F | 0.3 | 0 | Yard tractor\|Tier 4F |   |   |   |   |
| Yard tractor | Zero | 0 | 0 | Yard tractor\|Zero |   |   |   |   |
| Tug | Tier 0 | 9.8 | 1 | Tug\|Tier 0 |   |   |   |   |
| Tug | Tier 1 | 7.3 | 1 | Tug\|Tier 1 |   |   |   |   |
| Tug | Tier 2 | 5.2 | 0 | Tug\|Tier 2 |   |   |   |   |
| Tug | Tier 3 | 4.1 | 0 | Tug\|Tier 3 |   |   |   |   |
| Tug | Tier 4 | 1.3 | 0 | Tug\|Tier 4 |   |   |   |   |
| Trailer refrigeration unit | Tier 2 | 4.7 | 1 | Trailer refrigeration unit\|Tier 2 |   |   |   |   |
| Trailer refrigeration unit | Tier 4i | 4.4 | 1 | Trailer refrigeration unit\|Tier 4i |   |   |   |   |
| Trailer refrigeration unit | Tier 4F | 3.5 | 0 | Trailer refrigeration unit\|Tier 4F |   |   |   |   |
| Trailer refrigeration unit | Zero | 0 | 0 | Trailer refrigeration unit\|Zero |   |   |   |   |
| 4. Load factors |   |   |   |   |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Offers**

| Every offer the ground rules allow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per category, option and surveyed rate. Awards = units that said yes x (qualifying units / units covered) x sign-up rate. Tons count surplus awards only. All formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Category | Offer | Option | Rate | Price per unit | Qualifying units | Units covered by survey | Said yes at this rate | Said they would anyway (0%) | Sign-up rate | Awards | Would have replaced anyway | Surplus awards | Lifetime tons per unit | Community fraction |
| Loader / handler\|No offer | Loader / handler | No offer | - | 0 |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| Loader / handler\|25% Tier 4 Final diesel | Loader / handler | 25% Tier 4 Final diesel | A | 0.25 | 338000 | 57 | 41 | 8 | 4 | 0.72 | 8.0078 | 4.0039 | 4.0039 | 8.7218 | 0.5528 |
| Loader / handler\|40% Tier 4 Final diesel | Loader / handler | 40% Tier 4 Final diesel | A | 0.4 | 338000 | 57 | 41 | 16 | 4 | 0.72 | 16.0156 | 4.0039 | 12.0117 | 8.7218 | 0.5528 |
| Loader / handler\|55% Tier 4 Final diesel | Loader / handler | 55% Tier 4 Final diesel | A | 0.55 | 338000 | 57 | 41 | 23 | 4 | 0.72 | 23.0224 | 4.0039 | 19.0185 | 8.7218 | 0.5528 |
| Loader / handler\|70% Tier 4 Final diesel | Loader / handler | 70% Tier 4 Final diesel | A | 0.7 | 338000 | 57 | 41 | 28 | 4 | 0.72 | 28.0273 | 4.0039 | 24.0234 | 8.7218 | 0.5528 |
| Loader / handler\|25% electric | Loader / handler | 25% electric | B | 0.25 | 735000 | 57 | 41 | 0 | 0 | 0.72 | 0 | 0 | 0 | 9.2448 | 0.5533 |
| Loader / handler\|40% electric | Loader / handler | 40% electric | B | 0.4 | 735000 | 57 | 41 | 2 | 0 | 0.72 | 2.002 | 0 | 2.002 | 9.2448 | 0.5533 |
| Loader / handler\|55% electric | Loader / handler | 55% electric | B | 0.55 | 735000 | 57 | 41 | 5 | 0 | 0.72 | 5.0049 | 0 | 5.0049 | 9.2448 | 0.5533 |
| Loader / handler\|70% electric | Loader / handler | 70% electric | B | 0.7 | 735000 | 57 | 41 | 9 | 0 | 0.72 | 9.0088 | 0 | 9.0088 | 9.2448 | 0.5533 |
| Loader / handler\|85% electric | Loader / handler | 85% electric | B | 0.85 | 735000 | 57 | 41 | 16 | 0 | 0.72 | 16.0156 | 0 | 16.0156 | 9.2448 | 0.5533 |
| Yard tractor\|No offer | Yard tractor | No offer | - | 0 |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| Yard tractor\|25% Tier 4 Final diesel | Yard tractor | 25% Tier 4 Final diesel | A | 0.25 | 139000 | 33 | 30 | 8 | 4 | 0.72 | 6.336 | 3.168 | 3.168 | 3.5613 | 0.956 |
| Yard tractor\|40% Tier 4 Final diesel | Yard tractor | 40% Tier 4 Final diesel | A | 0.4 | 139000 | 33 | 30 | 14 | 4 | 0.72 | 11.088 | 3.168 | 7.92 | 3.5613 | 0.956 |
| Yard tractor\|55% Tier 4 Final diesel | Yard tractor | 55% Tier 4 Final diesel | A | 0.55 | 139000 | 33 | 30 | 19 | 4 | 0.72 | 15.048 | 3.168 | 11.88 | 3.5613 | 0.956 |
| Yard tractor\|70% Tier 4 Final diesel | Yard tractor | 70% Tier 4 Final diesel | A | 0.7 | 139000 | 33 | 30 | 22 | 4 | 0.72 | 17.424 | 3.168 | 14.256 | 3.5613 | 0.956 |
| Yard tractor\|25% battery-electric | Yard tractor | 25% battery-electric | B | 0.25 | 342000 | 33 | 30 | 2 | 1 | 0.72 | 1.584 | 0.792 | 0.792 | 3.9117 | 0.9567 |
| Yard tractor\|40% battery-electric | Yard tractor | 40% battery-electric | B | 0.4 | 342000 | 33 | 30 | 4 | 1 | 0.72 | 3.168 | 0.792 | 2.376 | 3.9117 | 0.9567 |
| Yard tractor\|55% battery-electric | Yard tractor | 55% battery-electric | B | 0.55 | 342000 | 33 | 30 | 8 | 1 | 0.72 | 6.336 | 0.792 | 5.544 | 3.9117 | 0.9567 |
| Yard tractor\|70% battery-electric | Yard tractor | 70% battery-electric | B | 0.7 | 342000 | 33 | 30 | 14 | 1 | 0.72 | 11.088 | 0.792 | 10.296 | 3.9117 | 0.9567 |
| Yard tractor\|85% battery-electric | Yard tractor | 85% battery-electric | B | 0.85 | 342000 | 33 | 30 | 19 | 1 | 0.72 | 15.048 | 0.792 | 14.256 | 3.9117 | 0.9567 |
| Tug\|No offer | Tug | No offer | - | 0 |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| Tug\|25% repower to Tier 3 | Tug | 25% repower to Tier 3 | A | 0.25 | 860000 | 15 | 12 | 2 | 1 | 0.8 | 2 | 1 | 1 | 42.9626 | 0 |
| Tug\|40% repower to Tier 3 | Tug | 40% repower to Tier 3 | A | 0.4 | 860000 | 15 | 12 | 5 | 1 | 0.8 | 5 | 1 | 4 | 42.9626 | 0 |
| Tug\|55% repower to Tier 3 | Tug | 55% repower to Tier 3 | A | 0.55 | 860000 | 15 | 12 | 7 | 1 | 0.8 | 7 | 1 | 6 | 42.9626 | 0 |
| Tug\|70% repower to Tier 3 | Tug | 70% repower to Tier 3 | A | 0.7 | 860000 | 15 | 12 | 9 | 1 | 0.8 | 9 | 1 | 8 | 42.9626 | 0 |
| Tug\|25% repower to Tier 4 | Tug | 25% repower to Tier 4 | B | 0.25 | 1900000 | 15 | 12 | 0 | 0 | 0.8 | 0 | 0 | 0 | 68.3207 | 0 |
| Tug\|40% repower to Tier 4 | Tug | 40% repower to Tier 4 | B | 0.4 | 1900000 | 15 | 12 | 1 | 0 | 0.8 | 1 | 0 | 1 | 68.3207 | 0 |
| Tug\|55% repower to Tier 4 | Tug | 55% repower to Tier 4 | B | 0.55 | 1900000 | 15 | 12 | 3 | 0 | 0.8 | 3 | 0 | 3 | 68.3207 | 0 |
| Tug\|70% repower to Tier 4 | Tug | 70% repower to Tier 4 | B | 0.7 | 1900000 | 15 | 12 | 5 | 0 | 0.8 | 5 | 0 | 5 | 68.3207 | 0 |
| Heavy-duty truck\|No offer | Heavy-duty truck | No offer | - | 0 |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| Heavy-duty truck\|25% newer diesel | Heavy-duty truck | 25% newer diesel | A | 0.25 | 146000 | 76 | 52 | 12 | 6 | 0.64 | 11.2246 | 5.6123 | 5.6123 | 1.196 | 0.5436 |
| Heavy-duty truck\|40% newer diesel | Heavy-duty truck | 40% newer diesel | A | 0.4 | 146000 | 76 | 52 | 19 | 6 | 0.64 | 17.7723 | 5.6123 | 12.16 | 1.196 | 0.5436 |
| Heavy-duty truck\|55% newer diesel | Heavy-duty truck | 55% newer diesel | A | 0.55 | 146000 | 76 | 52 | 27 | 6 | 0.64 | 25.2554 | 5.6123 | 19.6431 | 1.196 | 0.5436 |
| Heavy-duty truck\|70% newer diesel | Heavy-duty truck | 70% newer diesel | A | 0.7 | 146000 | 76 | 52 | 34 | 6 | 0.64 | 31.8031 | 5.6123 | 26.1908 | 1.196 | 0.5436 |
| Heavy-duty truck\|25% battery-electric | Heavy-duty truck | 25% battery-electric | B | 0.25 | 415000 | 76 | 52 | 1 | 0 | 0.64 | 0.9354 | 0 | 0.9354 | 1.4774 | 0.5429 |
| Heavy-duty truck\|40% battery-electric | Heavy-duty truck | 40% battery-electric | B | 0.4 | 415000 | 76 | 52 | 3 | 0 | 0.64 | 2.8062 | 0 | 2.8062 | 1.4774 | 0.5429 |
| Heavy-duty truck\|55% battery-electric | Heavy-duty truck | 55% battery-electric | B | 0.55 | 415000 | 76 | 52 | 5 | 0 | 0.64 | 4.6769 | 0 | 4.6769 | 1.4774 | 0.5429 |
| Heavy-duty truck\|70% battery-electric | Heavy-duty truck | 70% battery-electric | B | 0.7 | 415000 | 76 | 52 | 10 | 0 | 0.64 | 9.3538 | 0 | 9.3538 | 1.4774 | 0.5429 |
| Heavy-duty truck\|85% battery-electric | Heavy-duty truck | 85% battery-electric | B | 0.85 | 415000 | 76 | 52 | 19 | 0 | 0.64 | 17.7723 | 0 | 17.7723 | 1.4774 | 0.5429 |
| Trailer refrigeration unit\|No offer | Trailer refrigeration unit | No offer | - | 0 |   |   |   |   |   |   | 0 | 0 | 0 |   |   |
| Trailer refrigeration unit\|25% all-electric | Trailer refrigeration unit | 25% all-electric | B | 0.25 | 64000 | 41 | 25 | 3 | 1 | 0.68 | 3.3456 | 1.1152 | 2.2304 | 0.4705 | 1 |
| Trailer refrigeration unit\|40% all-electric | Trailer refrigeration unit | 40% all-electric | B | 0.4 | 64000 | 41 | 25 | 7 | 1 | 0.68 | 7.8064 | 1.1152 | 6.6912 | 0.4705 | 1 |
| Trailer refrigeration unit\|55% all-electric | Trailer refrigeration unit | 55% all-electric | B | 0.55 | 64000 | 41 | 25 | 11 | 1 | 0.68 | 12.2672 | 1.1152 | 11.152 | 0.4705 | 1 |
| Trailer refrigeration unit\|70% all-electric | Trailer refrigeration unit | 70% all-electric | B | 0.7 | 64000 | 41 | 25 | 14 | 1 | 0.68 | 15.6128 | 1.1152 | 14.4976 | 0.4705 | 1 |
| Trailer refrigeration unit\|85% all-electric | Trailer refrigeration unit | 85% all-electric | B | 0.85 | 64000 | 41 | 25 | 18 | 1 | 0.68 | 20.0736 | 1.1152 | 18.9584 | 0.4705 | 1 |
|   | Green rows are the offers now chosen on the Plan sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cash**

| Payments by year against the deposits |   |   |   |   |
|---|---|---|---|---|
| For the offers chosen on Plan. Staff cost is flat. Incentives and handling follow the Round 1 pattern. |   |   |   |   |
|   | 2027 | 2028 | 2029 | Total |
| Balance brought forward | 0 | 1,146,052.30 | 1,187,169.98 |   |
| Deposit in January | 2800000 | 3400000 | 3400000 | 9600000 |
| Available in the year | 2800000 | 4,546,052.30 | 4,587,169.98 |   |
| Incentives | 1,323,272.84 | 2,977,363.90 | 2,315,727.48 | 6,616,364.21 |
| Award handling | 40674.9 | 91518.4 | 71181 | 203374 |
| Program staff, outreach and reporting | 290000 | 290000 | 290000 | 870000 |
| Total payments | 1,653,947.70 | 3,358,882.32 | 2,676,908.47 | 7,689,738.50 |
| Payments as a share of money available | 0.5907 | 0.7389 | 0.5836 |   |
| Balance at year end | 1,146,052.30 | 1,187,169.98 | 1,910,261.50 |   |
| Staff and handling over the three years | 1,073,374.28 |   |   |   |
| Limit: 12% of deposits | 1152000 |   |   |   |
| Room left under the limit | 78625.7 |   |   |   |
| Share of deposits used | 0.1118 |   |   |   |
| The balance at the end of 2029 passes to the School and Home Air Filtration Account once both goals are met and the Program closes (Appendix C.3(c)). |   |   |   |   |

**Sheet: What\_if**

| What if sign-ups differ from the plan? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Uses the offers on Plan and average tons per unit. The other categories stay at plan. |   |   |   |   |   |   |   |   |
| 1. Tugs |   |   |   |   |   |   |   |   |
| Tugs signed | Surplus tons, all categories | Against the order goal | Meets order goal? | Meets planning target? | Community share | Meets community share? | Incentives + handling | Left in Account, end of 2029 |
| 0 | 194.082 | -130.918 | FAIL | FAIL | 0.6114 | PASS | 5,073,738.50 | 3,656,261.50 |
| 1 | 228.452 | -96.5484 | FAIL | FAIL | 0.5194 | PASS | 5,422,938.50 | 3,307,061.50 |
| 2 | 262.822 | -62.1783 | FAIL | FAIL | 0.4515 | PASS | 5,772,138.50 | 2,957,861.50 |
| 3 | 297.192 | -27.8082 | FAIL | FAIL | 0.3993 | PASS | 6,121,338.50 | 2,608,661.50 |
| 4 | 331.562 | 6.5618 | PASS | FAIL | 0.3579 | PASS | 6,470,538.50 | 2,259,461.50 |
| 5 | 365.932 | 40.9319 | PASS | PASS | 0.3243 | PASS | 6,819,738.50 | 1,910,261.50 |
| 6 | 400.302 | 75.302 | PASS | PASS | 0.2964 | FAIL | 7,168,938.50 | 1,561,061.50 |
| 7 | 434.672 | 109.672 | PASS | PASS | 0.273 | FAIL | 7,518,138.50 | 1,211,861.50 |
| 8 | 469.042 | 144.042 | PASS | PASS | 0.253 | FAIL | 7,867,338.50 | 862662 |
| 2. Loaders and handlers |   |   |   |   |   |   |   |   |
| Loaders signed | Surplus tons, all categories | Against the order goal | Meets order goal? | Meets planning target? | Community share | Meets community share? | Incentives + handling | Left in Account, end of 2029 |
| 14 | 300.925 | -24.0745 | FAIL | FAIL | 0.2749 | FAIL | 5,095,550.40 | 3,634,449.60 |
| 16 | 315.335 | -9.6646 | FAIL | FAIL | 0.2876 | FAIL | 5,477,750.40 | 3,252,249.60 |
| 18 | 329.745 | 4.7454 | PASS | FAIL | 0.2992 | FAIL | 5,859,950.40 | 2,870,049.60 |
| 19 | 336.95 | 11.9503 | PASS | FAIL | 0.3046 | PASS | 6,051,050.40 | 2,678,949.60 |
| 20 | 344.155 | 19.1553 | PASS | FAIL | 0.3098 | PASS | 6,242,150.40 | 2,487,849.60 |
| 21 | 351.36 | 26.3603 | PASS | FAIL | 0.3148 | PASS | 6,433,250.40 | 2,296,749.60 |
| 23 | 365.77 | 40.7702 | PASS | PASS | 0.3242 | PASS | 6,815,450.40 | 1,914,549.60 |
| 25 | 380.18 | 55.1802 | PASS | PASS | 0.3328 | PASS | 7,197,650.40 | 1,532,349.60 |
| 27 | 394.59 | 69.5901 | PASS | PASS | 0.3408 | PASS | 7,579,850.40 | 1,150,149.60 |
| 3. All sign-ups move together |   |   |   |   |   |   |   |   |
| Sign-ups as a share of plan | Surplus tons | Against the order goal | Meets order goal? | Meets planning target? | Awards | Within 12% limit? | Incentives + handling | Left in Account, end of 2029 |
| 0.8 | 292.745 | -32.2545 | FAIL | FAIL | 31.2884 | PASS | 5,455,790.80 | 3,274,209.20 |
| 0.9 | 329.339 | 4.3387 | PASS | FAIL | 35.1994 | PASS | 6,137,764.65 | 2,592,235.35 |
| 1 | 365.932 | 40.9319 | PASS | PASS | 39.1104 | PASS | 6,819,738.50 | 1,910,261.50 |
| 1.1 | 402.525 | 77.5251 | PASS | PASS | 43.0215 | PASS | 7,501,712.35 | 1,228,287.65 |
| 1.2 | 439.118 | 114.118 | PASS | PASS | 46.9325 | PASS | 8,183,686.20 | 546314 |
| 1.28 | 468.393 | 143.393 | PASS | PASS | 50.0614 | PASS | 8,729,265.28 | 734.723 |
| 1.39 | 508.645 | 183.645 | PASS | PASS | 54.3635 | FAIL | 9,479,436.51 | -749437 |
| 4. Break-even points |   |   |   |   |   |   |   |   |
| Tugs needed to hold the order goal | 3.8091 |   |   |   |   |   |   |   |
| Tugs above which the community share falls below the rule | 5.8607 |   |   |   |   |   |   |   |
| Loaders needed to hold the order goal | 17.3414 |   |   |   |   |   |   |   |
| Loaders needed to hold the community share | 18.1494 |   |   |   |   |   |   |   |
| Incentive + handling commitments the deposits can cover after staff cost | 8730000 |   |   |   |   |   |   |   |
| Sign-ups, as a share of plan, at which that money runs out | 1.2801 |   |   |   |   |   |   |   |

**Sheet: Review\_2028**

| June 2028 midpoint review |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type the awards signed by May 31, 2028 in the yellow cells. The sheet shows which triggers fire. Replace the average tons with the signed units' own tons if you have them. |   |   |   |   |   |   |
| Share of sign-ups expected by May 31, 2028 | 0.7 | Staff assumption: about 16 of the 23 months between opening (Jan 19, 2027) and the application deadline (Dec 15, 2028), at an even pace. |   |   |   |   |
| Category | Signed so far | Expected by now | Surplus tons signed | Community tons signed | Incentives + handling committed |   |
| Loader / handler | 16 | 16.1157 | 115.28 | 63.7228 | 3057600 |   |
| Yard tractor | 8 | 7.7616 | 20.3502 | 19.4541 | 486400 |   |
| Tug | 3 | 3.5 | 103.11 | 0 | 1047600 |   |
| Total | 27 | 27.3773 | 238.74 | 83.1769 | 4591600 |   |
| Triggers |   |   |   |   |   |   |
| Trigger | Signed | Trigger level | Fires? | Action settled in advance |   |   |
| 1. Total tons low | 238.74 | 227.5 | no | None |   |   |
| 2. Community tons low | 83.1769 | 76.8457 | no | None |   |   |
| 3. Tugs running ahead | 3 | 5 | no | None |   |   |
| 4. Money check before any increase | 4591600 | 8730000 | room: \$4,138,400 | Make an increase only if commitments, including those still expected, stay within the trigger level and awards stay within the 12% limit |   |   |
| What each increase would add if it had applied from the start (a June 2028 change reaches unsigned owners only, so it adds less) |   |   |   |   |   |   |
| Change | Added awards | Added surplus tons | Added community tons | Added cost | Cost per added ton | Cost per added community ton |
| Tug: 40% to 55% | 2 | 85.9252 | 0 | 1601400 | 18637.1 |   |
| Yard tractor: 40% to 55% | 3.96 | 14.1027 | 13.4817 | 554519 | 39320 | 41131.3 |
| Loader / handler: 55% to 70% | 5.0049 | 43.6516 | 24.1292 | 2,377,417.17 | 54463.5 | 98528.7 |

**Sheet: Sensitivity**

| Does the answer hold if an input is wrong? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Recorded results, not live. To reproduce a row, make the change on Inputs and read row 25 of Plan. "Same offers" means the cheapest set is still the recommended one. |   |   |   |   |   |   |   |
| Change to Inputs | Cheapest set: incentives + handling | Offers in the cheapest set | Surplus tons | Community share | Same offers? | Recommended offers under this change: tons | Recommended offers: community share |
| No change | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Loader prices 20% lower | 5,963,764.21 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Loader prices 20% higher | 7,675,712.78 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Yard tractor prices 20% lower | 6,696,439.94 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Yard tractor prices 20% higher | 6,943,037.06 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Tug prices 20% lower | 6,475,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Tug prices 20% higher | 7,163,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Truck prices 20% lower | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Truck prices 20% higher | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Refrigeration unit prices 20% lower | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Refrigeration unit prices 20% higher | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Loader sign-up rate 65% instead of 72% | 6,930,993.95 | trucks 25% diesel, loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3, refrigeration units 25% electric | 357.567 | 0.32 | No | 349.805 | 0.3137 |
| Loader sign-up rate 68% instead of 72% | 6,646,243.66 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3, refrigeration units 25% electric | 357.766 | 0.3203 | No | 356.717 | 0.3183 |
| Loader sign-up rate 80% instead of 72% | 6,887,554.42 | loaders 55% diesel, yard tractors 25% diesel, tugs 40% Tier 3 | 367.439 | 0.3066 | No | 384.363 | 0.3352 |
| Yard tractor sign-up rate 60% instead of 72% | 6,707,380.10 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 361.231 | 0.316 | Yes | 361.231 | 0.316 |
| Yard tractor sign-up rate 80% instead of 72% | 6,894,644.10 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 369.066 | 0.3296 | Yes | 369.066 | 0.3296 |
| Tug sign-up rate 64% instead of 80% | 6,952,908.73 | loaders 40% diesel, yard tractors 70% diesel, tugs 55% Tier 3, refrigeration units 40% electric | 364.902 | 0.3003 | No | 331.562 | 0.3579 |
| Tug sign-up rate 68% instead of 80% | 7,454,704.57 | trucks 25% electric, loaders 55% diesel, yard tractors 55% diesel, tugs 40% Tier 3, refrigeration units 40% electric | 358.787 | 0.3792 | No | 340.154 | 0.3488 |
| Tug sign-up rate 90% instead of 80% | 6,974,810.03 | trucks 40% electric, loaders 40% diesel, yard tractors 70% diesel, tugs 40% Tier 3, refrigeration units 55% electric | 358.258 | 0.318 | No | 387.413 | 0.3063 |
| Truck sign-up rate 50% instead of 64% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Truck sign-up rate 80% instead of 64% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Refrigeration unit sign-up rate 50% instead of 68% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Refrigeration unit sign-up rate 80% instead of 68% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Planning margin 0% instead of 10% | 5,691,327.27 | trucks 25% diesel, loaders 40% diesel, yard tractors 55% diesel, tugs 40% Tier 3 | 325.635 | 0.3132 | No | 365.932 | 0.3243 |
| Planning margin 5% instead of 10% | 6,741,058.57 | trucks 25% electric, loaders 55% diesel, yard tractors 25% diesel, tugs 40% Tier 3, refrigeration units 40% electric | 353.539 | 0.3009 | No | 365.932 | 0.3243 |
| Planning margin 8% instead of 10% | 6,741,058.57 | trucks 25% electric, loaders 55% diesel, yard tractors 25% diesel, tugs 40% Tier 3, refrigeration units 40% electric | 353.539 | 0.3009 | No | 365.932 | 0.3243 |
| Planning margin 9% instead of 10% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Planning margin 12% instead of 10% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Planning margin 15% instead of 10% | 7,374,257.30 | loaders 55% diesel, yard tractors 55% diesel, tugs 40% Tier 3 | 380.035 | 0.3477 | No | 365.932 | 0.3243 |
| Community share 25% instead of 30% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Community share 32% instead of 30% | 6,819,738.50 | loaders 55% diesel, yard tractors 40% diesel, tugs 40% Tier 3 | 365.932 | 0.3243 | Yes | 365.932 | 0.3243 |
| Community share 35% instead of 30% | 7,547,094.17 | trucks 25% electric, loaders 55% diesel, yard tractors 55% diesel, tugs 40% Tier 3, refrigeration units 25% electric | 382.466 | 0.3502 | No | 365.932 | 0.3243 |

**Sheet: Fleet**

| Fleet that qualifies under Table C-1 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| In active service, engine old enough, and enough use in the 12 months to May 31, 2026. All formulas. |   |   |   |   |   |   |   |   |   |   |
| Category | Units listed | Qualifying units | Of those, in a disadvantaged community | At Hunts Point (Food Center and Produce Yard) | Average lifetime tons per unit, option A | Average lifetime tons per unit, option B | Community fraction of tons, option A | Community fraction of tons, option B | Total lifetime tons if all switched, option A | Total lifetime tons if all switched, option B |
| Loader / handler | 108 | 57 | 33 | 0 | 8.7218 | 9.2448 | 0.5528 | 0.5533 | 497.143 | 526.956 |
| Yard tractor | 52 | 33 | 32 | 11 | 3.5613 | 3.9117 | 0.956 | 0.9567 | 117.523 | 129.086 |
| Tug | 21 | 15 | 0 | 0 | 42.9626 | 68.3207 | 0 | 0 | 644.439 | 1024.81 |
| Heavy-duty truck | 170 | 76 | 42 | 4 | 1.196 | 1.4774 | 0.5436 | 0.5429 | 90.8967 | 112.28 |
| Trailer refrigeration unit | 58 | 41 | 41 | 38 | 0 | 0.4705 | 0 | 1 | 0 | 19.2901 |
| All | 409 | 222 | 148 | 53 |   |   |   |   |   |   |
| Tugs work harbor-wide. Their tons count toward the total and the base of the share, but never as community tons (Appendix C.3(b)). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inventory**

| Equipment inventory and tons per unit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the July 2026 inventory. Owner and vessel names are left out on purpose: survey answers are confidential and must not be matched to owners. Columns M to T are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Category | Equipment type | Home facility | Borough | In DAC? | Engine model year | Engine tier | Rated hp | Hours / yr | Miles / yr | Status | Engine class | Qualifies? (1 = yes) | Work per year (hp-hr x load, or miles) | Old NOx factor |
| TRK-001 | Heavy-duty truck | Tractor, day cab | Arlington Yard | Staten Island | Y | 2007 |   | 400 |   | 29800 | A | MY 2007-2009 | 1 | 29800 | 8.2 |
| TRK-002 | Heavy-duty truck | Roll-off truck | Arlington Yard | Staten Island | Y | 2016 |   | 370 |   | 30900 | OOS | MY 2010-2020 | 0 | 30900 | 2.9 |
| TRK-003 | Heavy-duty truck | Dump truck | Arlington Yard | Staten Island | Y | 2009 |   | 450 |   | 38900 | A | MY 2007-2009 | 1 | 38900 | 8.2 |
| TRK-004 | Heavy-duty truck | Dump truck | Arlington Yard | Staten Island | Y | 2021 |   | 425 |   | 29000 | A | MY 2021 and newer | 0 | 29000 | 1.9 |
| TRK-005 | Heavy-duty truck | Roll-off truck | Arlington Yard | Staten Island | Y | 2022 |   | 370 |   | 23000 | A | MY 2021 and newer | 0 | 23000 | 1.9 |
| TRK-006 | Heavy-duty truck | Roll-off truck | Arlington Yard | Staten Island | Y | 2013 |   | 350 |   | 27900 | A | MY 2010-2020 | 0 | 27900 | 2.9 |
| TRK-007 | Heavy-duty truck | Dump truck | College Point Asphalt | Queens | N | 2007 |   | 400 |   | 11500 | A | MY 2007-2009 | 0 | 11500 | 8.2 |
| TRK-008 | Heavy-duty truck | Dump truck | College Point Asphalt | Queens | N | 2007 |   | 370 |   | 37900 | A | MY 2007-2009 | 1 | 37900 | 8.2 |
| TRK-009 | Heavy-duty truck | Dump truck | College Point Asphalt | Queens | N | 2009 |   | 330 |   | 22500 | A | MY 2007-2009 | 1 | 22500 | 8.2 |
| TRK-010 | Heavy-duty truck | Roll-off truck | College Point Asphalt | Queens | N | 2021 |   | 400 |   | 19700 | A | MY 2021 and newer | 0 | 19700 | 1.9 |
| TRK-011 | Heavy-duty truck | Tractor, day cab | College Point Asphalt | Queens | N | 2004 |   | 450 |   | 45700 | A | MY 2004-2006 | 1 | 45700 | 10.4 |
| TRK-012 | Heavy-duty truck | Roll-off truck | College Point Asphalt | Queens | N | 2008 |   | 370 |   | 22400 | A | MY 2007-2009 | 1 | 22400 | 8.2 |
| TRK-013 | Heavy-duty truck | Dump truck | College Point Asphalt | Queens | N | 2009 |   | 400 |   | 29000 | A | MY 2007-2009 | 1 | 29000 | 8.2 |
| TRK-014 | Heavy-duty truck | Dump truck | College Point Asphalt | Queens | N | 2017 |   | 330 |   | 19400 | SOLD | MY 2010-2020 | 0 | 19400 | 2.9 |
| TRK-015 | Heavy-duty truck | Tractor, day cab | College Point Asphalt | Queens | N | 2007 |   | 385 |   | 38200 | A | MY 2007-2009 | 1 | 38200 | 8.2 |
| TRK-016 | Heavy-duty truck | Tractor, day cab | College Point Asphalt | Queens | N | 2004 |   | 350 |   | 29100 | A | MY 2004-2006 | 1 | 29100 | 10.4 |
| TRK-017 | Heavy-duty truck | Dump truck | Gowanus Bay Terminal | Brooklyn | Y | 2005 |   | 425 |   | 27600 | A | MY 2004-2006 | 1 | 27600 | 10.4 |
| TRK-018 | Heavy-duty truck | Tractor, day cab | Gowanus Bay Terminal | Brooklyn | Y | 2007 |   | 370 |   | 24500 | A | MY 2007-2009 | 1 | 24500 | 8.2 |
| TRK-019 | Heavy-duty truck | Dump truck | Gowanus Bay Terminal | Brooklyn | Y | 2014 |   | 330 |   | 38300 | A | MY 2010-2020 | 0 | 38300 | 2.9 |
| TRK-020 | Heavy-duty truck | Roll-off truck | Gowanus Bay Terminal | Brooklyn | Y | 2014 |   | 350 |   | 35700 | A | MY 2010-2020 | 0 | 35700 | 2.9 |
| TRK-021 | Heavy-duty truck | Tractor, day cab | Gowanus Bay Terminal | Brooklyn | Y | 2004 |   | 350 |   | 19700 | A | MY 2004-2006 | 1 | 19700 | 10.4 |
| TRK-022 | Heavy-duty truck | Roll-off truck | Gowanus Bay Terminal | Brooklyn | Y | 2010 |   | 400 |   | 16500 | A | MY 2010-2020 | 0 | 16500 | 2.9 |
| TRK-023 | Heavy-duty truck | Tractor, day cab | Gowanus Bay Terminal | Brooklyn | Y | 2012 |   | 425 |   | 28100 | A | MY 2010-2020 | 0 | 28100 | 2.9 |
| TRK-024 | Heavy-duty truck | Dump truck | Gowanus Bay Terminal | Brooklyn | Y | 2007 |   | 425 |   | 34400 | A | MY 2007-2009 | 1 | 34400 | 8.2 |
| TRK-025 | Heavy-duty truck | Dump truck | Gowanus Bay Terminal | Brooklyn | Y | 2019 |   | 425 |   | 24500 | A | MY 2010-2020 | 0 | 24500 | 2.9 |
| TRK-026 | Heavy-duty truck | Dump truck | Gowanus Bay Terminal | Brooklyn | Y | 2023 |   | 385 |   | 26200 | A | MY 2021 and newer | 0 | 26200 | 1.9 |
| TRK-027 | Heavy-duty truck | Tractor, day cab | Gowanus Bay Terminal | Brooklyn | Y | 2007 |   | 450 |   | 23100 | A | MY 2007-2009 | 1 | 23100 | 8.2 |
| TRK-028 | Heavy-duty truck | Roll-off truck | Gowanus Bay Terminal | Brooklyn | Y | 2024 |   | 370 |   | 28600 | A | MY 2021 and newer | 0 | 28600 | 1.9 |
| TRK-029 | Heavy-duty truck | Dump truck | Hunts Point Food Dist. Ctr | Bronx | Y | 2011 |   | 330 |   | 49800 | OOS | MY 2010-2020 | 0 | 49800 | 2.9 |
| TRK-030 | Heavy-duty truck | Dump truck | Hunts Point Food Dist. Ctr | Bronx | Y | 2006 |   | 370 |   | 26500 | A | MY 2004-2006 | 1 | 26500 | 10.4 |
| TRK-031 | Heavy-duty truck | Tractor, day cab | Hunts Point Food Dist. Ctr | Bronx | Y | 2008 |   | 400 |   | 27700 | A | MY 2007-2009 | 1 | 27700 | 8.2 |
| TRK-032 | Heavy-duty truck | Roll-off truck | Hunts Point Food Dist. Ctr | Bronx | Y | 2013 |   | 425 |   | 25300 | A | MY 2010-2020 | 0 | 25300 | 2.9 |
| TRK-033 | Heavy-duty truck | Dump truck | Hunts Point Food Dist. Ctr | Bronx | Y | 2020 |   | 385 |   | 26500 | A | MY 2010-2020 | 0 | 26500 | 2.9 |
| TRK-034 | Heavy-duty truck | Tractor, day cab | Hunts Point Food Dist. Ctr | Bronx | Y | 2017 |   | 330 |   | 19300 | A | MY 2010-2020 | 0 | 19300 | 2.9 |
| TRK-035 | Heavy-duty truck | Tractor, day cab | Hunts Point Food Dist. Ctr | Bronx | Y | 2003 |   | 400 |   | 14300 | A | MY 2003 and older | 1 | 14300 | 15.6 |
| TRK-036 | Heavy-duty truck | Tractor, day cab | Hunts Point Food Dist. Ctr | Bronx | Y | 2010 |   | 400 |   | 26800 | A | MY 2010-2020 | 0 | 26800 | 2.9 |
| TRK-037 | Heavy-duty truck | Dump truck | Hunts Point Food Dist. Ctr | Bronx | Y | 2021 |   | 385 |   | 24200 | A | MY 2021 and newer | 0 | 24200 | 1.9 |
| TRK-038 | Heavy-duty truck | Roll-off truck | Hunts Point Produce Yard | Bronx | Y | 2009 |   | 385 |   | 5100 | A | MY 2007-2009 | 0 | 5100 | 8.2 |
| TRK-039 | Heavy-duty truck | Roll-off truck | Hunts Point Produce Yard | Bronx | Y | 2006 |   | 350 |   | 17500 | A | MY 2004-2006 | 1 | 17500 | 10.4 |
| TRK-040 | Heavy-duty truck | Roll-off truck | Hunts Point Produce Yard | Bronx | Y | 2013 |   | 350 |   | 14700 | A | MY 2010-2020 | 0 | 14700 | 2.9 |
| TRK-041 | Heavy-duty truck | Dump truck | Maspeth Creek Aggregates | Queens | N | 1999 |   | 350 |   | 36600 | A | MY 2003 and older | 1 | 36600 | 15.6 |
| TRK-042 | Heavy-duty truck | Roll-off truck | Maspeth Creek Aggregates | Queens | N | 2008 |   | 400 |   | 30100 | A | MY 2007-2009 | 1 | 30100 | 8.2 |
| TRK-043 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2014 |   | 450 |   | 37700 | A | MY 2010-2020 | 0 | 37700 | 2.9 |
| TRK-044 | Heavy-duty truck | Roll-off truck | Maspeth Creek Aggregates | Queens | N | 2018 |   | 330 |   | 32900 | A | MY 2010-2020 | 0 | 32900 | 2.9 |
| TRK-045 | Heavy-duty truck | Roll-off truck | Maspeth Creek Aggregates | Queens | N | 2011 |   | 400 |   | 22900 | A | MY 2010-2020 | 0 | 22900 | 2.9 |
| TRK-046 | Heavy-duty truck | Roll-off truck | Maspeth Creek Aggregates | Queens | N | 2015 |   | 400 |   | 16600 | A | MY 2010-2020 | 0 | 16600 | 2.9 |
| TRK-047 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2016 |   | 370 |   | 13700 | A | MY 2010-2020 | 0 | 13700 | 2.9 |
| TRK-048 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2015 |   | 450 |   | 26600 | A | MY 2010-2020 | 0 | 26600 | 2.9 |
| TRK-049 | Heavy-duty truck | Dump truck | Maspeth Creek Aggregates | Queens | N | 2016 |   | 330 |   | 9000 | A | MY 2010-2020 | 0 | 9000 | 2.9 |
| TRK-050 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2008 |   | 385 |   | 21400 | A | MY 2007-2009 | 1 | 21400 | 8.2 |
| TRK-051 | Heavy-duty truck | Dump truck | Maspeth Creek Aggregates | Queens | N | 2001 |   | 330 |   | 34400 | A | MY 2003 and older | 1 | 34400 | 15.6 |
| TRK-052 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2009 |   | 330 |   | 10200 | A | MY 2007-2009 | 0 | 10200 | 8.2 |
| TRK-053 | Heavy-duty truck | Dump truck | Maspeth Creek Aggregates | Queens | N | 2006 |   | 330 |   | 30400 | A | MY 2004-2006 | 1 | 30400 | 10.4 |
| TRK-054 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2008 |   | 425 |   | 32100 | A | MY 2007-2009 | 1 | 32100 | 8.2 |
| TRK-055 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2003 |   | 450 |   | 9400 | A | MY 2003 and older | 0 | 9400 | 15.6 |
| TRK-056 | Heavy-duty truck | Dump truck | Maspeth Creek Aggregates | Queens | N | 2004 |   | 385 |   | 22400 | A | MY 2004-2006 | 1 | 22400 | 10.4 |
| TRK-057 | Heavy-duty truck | Tractor, day cab | Maspeth Creek Aggregates | Queens | N | 2005 |   | 425 |   | 38300 | A | MY 2004-2006 | 1 | 38300 | 10.4 |

… (352 more rows and more columns in the original file)

**Sheet: Survey**

| 2026 owner survey: units owners said they would replace |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rates are the share of cost paid. Counts are cumulative. "n/a" = not asked. The 0% column is what owners would replace with no help. Yellow cells are inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Response | Category | Qualifying units covered | A 0% | A 25% | A 40% | A 55% | A 70% | B 0% | B 25% | B 40% | B 55% | B 70% | B 85% |
| 26-01 | Heavy-duty truck | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26-02 | Trailer refrigeration unit | 1 | n/a | n/a | n/a | n/a | n/a | 0 | 0 | 0 | 1 | 1 | 1 |
| 26-03 | Tug | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | n/a |
| 26-04 | Trailer refrigeration unit | 10 | n/a | n/a | n/a | n/a | n/a | 1 | 3 | 5 | 5 | 7 | 9 |
| 26-05 | Heavy-duty truck | 4 | 1 | 1 | 3 | 4 | 4 | 0 | 0 | 1 | 1 | 1 | 2 |
| 26-06 | Heavy-duty truck | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26-07 | Loader / handler | 6 | 0 | 0 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26-08 | Loader / handler | 5 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26-09 | Loader / handler | 8 | 0 | 0 | 2 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| 26-10 | Loader / handler | 8 | 3 | 4 | 7 | 8 | 8 | 0 | 0 | 2 | 4 | 5 | 6 |
| 26-11 | Trailer refrigeration unit | 8 | n/a | n/a | n/a | n/a | n/a | 0 | 0 | 1 | 4 | 4 | 5 |
| 26-12 | Tug | 3 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | n/a |
| 26-13 | Loader / handler | 6 | 0 | 1 | 3 | 4 | 5 | 0 | 0 | 0 | 0 | 0 | 4 |
| 26-14 | Heavy-duty truck | 6 | 0 | 1 | 1 | 2 | 4 | 0 | 0 | 0 | 0 | 1 | 1 |
| 26-15 | Yard tractor | 10 | 1 | 1 | 6 | 7 | 8 | 0 | 0 | 1 | 2 | 3 | 5 |
| 26-16 | Heavy-duty truck | 4 | 2 | 2 | 2 | 4 | 4 | 0 | 0 | 1 | 1 | 2 | 3 |
| 26-17 | Tug | 2 | 0 | 0 | 1 | 2 | 2 | 0 | 0 | 0 | 1 | 2 | n/a |
| 26-18 | Heavy-duty truck | 6 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 2 |
| 26-19 | Heavy-duty truck | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26-20 | Trailer refrigeration unit | 6 | n/a | n/a | n/a | n/a | n/a | 0 | 0 | 1 | 1 | 2 | 3 |
| 26-21 | Tug | 4 | 1 | 2 | 3 | 4 | 4 | 0 | 0 | 1 | 2 | 3 | n/a |
| 26-22 | Yard tractor | 8 | 0 | 0 | 1 | 3 | 4 | 0 | 0 | 0 | 1 | 2 | 3 |
| 26-23 | Yard tractor | 5 | 1 | 2 | 2 | 3 | 3 | 0 | 1 | 1 | 3 | 4 | 4 |
| 26-24 | Loader / handler | 8 | 1 | 3 | 4 | 5 | 7 | 0 | 0 | 0 | 1 | 4 | 5 |
| 26-25 | Heavy-duty truck | 7 | 1 | 2 | 4 | 6 | 7 | 0 | 1 | 1 | 2 | 3 | 5 |
| 26-26 | Yard tractor | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 |
| 26-27 | Yard tractor | 5 | 1 | 3 | 3 | 4 | 5 | 0 | 0 | 1 | 1 | 3 | 5 |
| 26-28 | Heavy-duty truck | 13 | 2 | 6 | 9 | 10 | 12 | 0 | 0 | 0 | 1 | 2 | 6 |
| Total | Loader / handler | 41 | 4 | 8 | 16 | 23 | 28 | 0 | 0 | 2 | 5 | 9 | 16 |
| Total | Yard tractor | 30 | 4 | 8 | 14 | 19 | 22 | 1 | 2 | 4 | 8 | 14 | 19 |
| Total | Tug | 12 | 1 | 2 | 5 | 7 | 9 | 0 | 0 | 1 | 3 | 5 | 0 |
| Total | Heavy-duty truck | 52 | 6 | 12 | 19 | 27 | 34 | 0 | 1 | 3 | 5 | 10 | 19 |
| Total | Trailer refrigeration unit | 25 | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 7 | 11 | 14 | 18 |
| 28 of 47 interviews were completed. Answers are scaled up to all qualifying units within each category, as the survey notes advise. Interview dates are left out. Do not match response numbers to owners. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Search**

| Search: every combination of offers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each cell from J12 is one combination. It shows the cost (incentives + handling) if the combination meets the planning target, the community share, the 12% limit and the deposit schedule, and is blank if it does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Loader offer | No offer | No offer | No offer | No offer | No offer | No offer | No offer |
|   |   |   |   |   |   |   |   | Yard tractor offer | No offer | 25% Tier 4 Final diesel | 40% Tier 4 Final diesel | 55% Tier 4 Final diesel | 70% Tier 4 Final diesel | 25% battery-electric | 40% battery-electric |
|   |   |   |   |   |   |   |   | Awards | 0 | 6.336 | 11.088 | 15.048 | 17.424 | 1.584 | 3.168 |
|   |   |   |   |   |   |   |   | Surplus tons | 0 | 11.2822 | 28.2054 | 42.3082 | 50.7698 | 3.0981 | 9.2942 |
|   |   |   |   |   |   |   |   | Community tons | 0 | 10.7853 | 26.9634 | 40.445 | 48.534 | 2.9641 | 8.8922 |
|   |   |   |   |   |   |   |   | Incentives + handling | 0 | 253123 | 674150 | 1,228,669.20 | 1785960 | 143669 | 449856 |
| Truck offer | Refrigeration offer | Tug offer | Awards | Surplus tons | Community tons | Incentives + handling | Cheapest in row | Truck option |   |   |   |   |   |   |   |
| No offer | No offer | No offer | 0 | 0 | 0 | 0 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 25% repower to Tier 3 | 2 | 42.9626 | 0 | 440400 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 40% repower to Tier 3 | 5 | 171.85 | 0 | 1746000 | 6,819,738.50 | - |   |   |   |   |   |   |   |
| No offer | No offer | 55% repower to Tier 3 | 7 | 257.776 | 0 | 3347400 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 70% repower to Tier 3 | 9 | 343.701 | 0 | 5464800 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 25% repower to Tier 4 | 0 | 0 | 0 | 0 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 40% repower to Tier 4 | 1 | 68.3207 | 0 | 765200 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 55% repower to Tier 4 | 3 | 204.962 | 0 | 3150600 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 70% repower to Tier 4 | 5 | 341.603 | 0 | 6676000 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | No offer | 3.3456 | 1.0494 | 1.0494 | 70926.7 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 25% repower to Tier 3 | 5.3456 | 44.012 | 1.0494 | 511327 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 40% repower to Tier 3 | 8.3456 | 172.9 | 1.0494 | 1,816,926.72 | 6,890,665.22 | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 55% repower to Tier 3 | 10.3456 | 258.825 | 1.0494 | 3,418,326.72 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 70% repower to Tier 3 | 12.3456 | 344.75 | 1.0494 | 5,535,726.72 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 25% repower to Tier 4 | 3.3456 | 1.0494 | 1.0494 | 70926.7 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 40% repower to Tier 4 | 4.3456 | 69.3701 | 1.0494 | 836127 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 55% repower to Tier 4 | 6.3456 | 206.012 | 1.0494 | 3,221,526.72 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 70% repower to Tier 4 | 8.3456 | 342.653 | 1.0494 | 6,746,926.72 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | No offer | 7.8064 | 3.1482 | 3.1482 | 240437 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 25% repower to Tier 3 | 9.8064 | 46.1107 | 3.1482 | 680837 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 40% repower to Tier 3 | 12.8064 | 174.999 | 3.1482 | 1,986,437.12 | 7,060,175.62 | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 55% repower to Tier 3 | 14.8064 | 260.924 | 3.1482 | 3,587,837.12 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 70% repower to Tier 3 | 16.8064 | 346.849 | 3.1482 | 5,705,237.12 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 25% repower to Tier 4 | 7.8064 | 3.1482 | 3.1482 | 240437 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 40% repower to Tier 4 | 8.8064 | 71.4688 | 3.1482 | 1,005,637.12 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 55% repower to Tier 4 | 10.8064 | 208.11 | 3.1482 | 3,391,037.12 | 7,425,588.73 | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 70% repower to Tier 4 | 12.8064 | 344.752 | 3.1482 | 6,916,437.12 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | No offer | 12.2672 | 5.2469 | 5.2469 | 495595 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 25% repower to Tier 3 | 14.2672 | 48.2095 | 5.2469 | 935995 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 40% repower to Tier 3 | 17.2672 | 177.097 | 5.2469 | 2,241,594.88 | 7,315,333.38 | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 55% repower to Tier 3 | 19.2672 | 263.022 | 5.2469 | 3,842,994.88 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 70% repower to Tier 3 | 21.2672 | 348.948 | 5.2469 | 5,960,394.88 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 25% repower to Tier 4 | 12.2672 | 5.2469 | 5.2469 | 495595 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 40% repower to Tier 4 | 13.2672 | 73.5676 | 5.2469 | 1,260,794.88 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 55% repower to Tier 4 | 15.2672 | 210.209 | 5.2469 | 3,646,194.88 | 7,680,746.49 | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 70% repower to Tier 4 | 17.2672 | 346.85 | 5.2469 | 7,171,594.88 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | No offer | 15.6128 | 6.821 | 6.821 | 780640 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 25% repower to Tier 3 | 17.6128 | 49.7836 | 6.821 | 1221040 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 40% repower to Tier 3 | 20.6128 | 178.671 | 6.821 | 2526640 | 8,150,976.90 | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 55% repower to Tier 3 | 22.6128 | 264.596 | 6.821 | 4128040 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 70% repower to Tier 3 | 24.6128 | 350.522 | 6.821 | 6245440 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 25% repower to Tier 4 | 15.6128 | 6.821 | 6.821 | 780640 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 40% repower to Tier 4 | 16.6128 | 75.1417 | 6.821 | 1545840 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 55% repower to Tier 4 | 18.6128 | 211.783 | 6.821 | 3931240 | 7,965,791.61 | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 70% repower to Tier 4 | 20.6128 | 348.424 | 6.821 | 7456640 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | No offer | 20.0736 | 8.9198 | 8.9198 | 1,196,386.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 25% repower to Tier 3 | 22.0736 | 51.8824 | 8.9198 | 1,636,786.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 40% repower to Tier 3 | 25.0736 | 180.77 | 8.9198 | 2,942,386.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 55% repower to Tier 3 | 27.0736 | 266.695 | 8.9198 | 4,543,786.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 70% repower to Tier 3 | 29.0736 | 352.62 | 8.9198 | 6,661,186.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 25% repower to Tier 4 | 20.0736 | 8.9198 | 8.9198 | 1,196,386.56 |   | - |   |   |   |   |   |   |   |

… (489 more rows and more columns in the original file)

**Sheet: Search\_no\_share**

| Search with the community share switched off |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same as Search but without the 30% community test. Used only to price the community share. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Loader offer | No offer | No offer | No offer | No offer | No offer | No offer | No offer |
|   |   |   |   |   |   |   |   | Yard tractor offer | No offer | 25% Tier 4 Final diesel | 40% Tier 4 Final diesel | 55% Tier 4 Final diesel | 70% Tier 4 Final diesel | 25% battery-electric | 40% battery-electric |
|   |   |   |   |   |   |   |   | Awards | 0 | 6.336 | 11.088 | 15.048 | 17.424 | 1.584 | 3.168 |
|   |   |   |   |   |   |   |   | Surplus tons | 0 | 11.2822 | 28.2054 | 42.3082 | 50.7698 | 3.0981 | 9.2942 |
|   |   |   |   |   |   |   |   | Community tons | 0 | 10.7853 | 26.9634 | 40.445 | 48.534 | 2.9641 | 8.8922 |
|   |   |   |   |   |   |   |   | Incentives + handling | 0 | 253123 | 674150 | 1,228,669.20 | 1785960 | 143669 | 449856 |
| Truck offer | Refrigeration offer | Tug offer | Awards | Surplus tons | Community tons | Incentives + handling | Cheapest in row | Truck option |   |   |   |   |   |   |   |
| No offer | No offer | No offer | 0 | 0 | 0 | 0 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 25% repower to Tier 3 | 2 | 42.9626 | 0 | 440400 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 40% repower to Tier 3 | 5 | 171.85 | 0 | 1746000 | 6,819,738.50 | - |   |   |   |   |   |   |   |
| No offer | No offer | 55% repower to Tier 3 | 7 | 257.776 | 0 | 3347400 | 5,595,991.61 | - |   |   |   |   |   |   |   |
| No offer | No offer | 70% repower to Tier 3 | 9 | 343.701 | 0 | 5464800 | 6,063,783.80 | - |   |   | 6,138,950.40 | 6,693,469.20 | 7250760 |   |   |
| No offer | No offer | 25% repower to Tier 4 | 0 | 0 | 0 | 0 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 40% repower to Tier 4 | 1 | 68.3207 | 0 | 765200 |   | - |   |   |   |   |   |   |   |
| No offer | No offer | 55% repower to Tier 4 | 3 | 204.962 | 0 | 3150600 | 7,185,151.61 | - |   |   |   |   |   |   |   |
| No offer | No offer | 70% repower to Tier 4 | 5 | 341.603 | 0 | 6676000 | 7,274,983.80 | - |   |   | 7,350,150.40 | 7,904,669.20 | 8461960 |   |   |
| No offer | 25% all-electric | No offer | 3.3456 | 1.0494 | 1.0494 | 70926.7 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 25% repower to Tier 3 | 5.3456 | 44.012 | 1.0494 | 511327 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 40% repower to Tier 3 | 8.3456 | 172.9 | 1.0494 | 1,816,926.72 | 6,890,665.22 | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 55% repower to Tier 3 | 10.3456 | 258.825 | 1.0494 | 3,418,326.72 | 5,666,918.33 | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 70% repower to Tier 3 | 12.3456 | 344.75 | 1.0494 | 5,535,726.72 | 6,134,710.52 | - |   |   | 6,209,877.12 | 6,764,395.92 | 7,321,686.72 |   |   |
| No offer | 25% all-electric | 25% repower to Tier 4 | 3.3456 | 1.0494 | 1.0494 | 70926.7 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 40% repower to Tier 4 | 4.3456 | 69.3701 | 1.0494 | 836127 |   | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 55% repower to Tier 4 | 6.3456 | 206.012 | 1.0494 | 3,221,526.72 | 7,256,078.33 | - |   |   |   |   |   |   |   |
| No offer | 25% all-electric | 70% repower to Tier 4 | 8.3456 | 342.653 | 1.0494 | 6,746,926.72 | 7,345,910.52 | - |   |   | 7,421,077.12 | 7,975,595.92 | 8,532,886.72 |   |   |
| No offer | 40% all-electric | No offer | 7.8064 | 3.1482 | 3.1482 | 240437 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 25% repower to Tier 3 | 9.8064 | 46.1107 | 3.1482 | 680837 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 40% repower to Tier 3 | 12.8064 | 174.999 | 3.1482 | 1,986,437.12 | 7,060,175.62 | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 55% repower to Tier 3 | 14.8064 | 260.924 | 3.1482 | 3,587,837.12 | 5,836,428.73 | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 70% repower to Tier 3 | 16.8064 | 346.849 | 3.1482 | 5,705,237.12 | 5,958,360.32 | - |   | 5,958,360.32 | 6,379,387.52 | 6,933,906.32 | 7,491,197.12 |   |   |
| No offer | 40% all-electric | 25% repower to Tier 4 | 7.8064 | 3.1482 | 3.1482 | 240437 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 40% repower to Tier 4 | 8.8064 | 71.4688 | 3.1482 | 1,005,637.12 |   | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 55% repower to Tier 4 | 10.8064 | 208.11 | 3.1482 | 3,391,037.12 | 7,425,588.73 | - |   |   |   |   |   |   |   |
| No offer | 40% all-electric | 70% repower to Tier 4 | 12.8064 | 344.752 | 3.1482 | 6,916,437.12 | 7,515,420.92 | - |   |   | 7,590,587.52 | 8,145,106.32 |   |   |   |
| No offer | 55% all-electric | No offer | 12.2672 | 5.2469 | 5.2469 | 495595 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 25% repower to Tier 3 | 14.2672 | 48.2095 | 5.2469 | 935995 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 40% repower to Tier 3 | 17.2672 | 177.097 | 5.2469 | 2,241,594.88 | 7,315,333.38 | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 55% repower to Tier 3 | 19.2672 | 263.022 | 5.2469 | 3,842,994.88 | 6,091,586.49 | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 70% repower to Tier 3 | 21.2672 | 348.948 | 5.2469 | 5,960,394.88 | 6,213,518.08 | - |   | 6,213,518.08 | 6,634,545.28 | 7,189,064.08 | 7,746,354.88 |   | 6,410,250.88 |
| No offer | 55% all-electric | 25% repower to Tier 4 | 12.2672 | 5.2469 | 5.2469 | 495595 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 40% repower to Tier 4 | 13.2672 | 73.5676 | 5.2469 | 1,260,794.88 |   | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 55% repower to Tier 4 | 15.2672 | 210.209 | 5.2469 | 3,646,194.88 | 7,680,746.49 | - |   |   |   |   |   |   |   |
| No offer | 55% all-electric | 70% repower to Tier 4 | 17.2672 | 346.85 | 5.2469 | 7,171,594.88 | 7,424,718.08 | - |   | 7,424,718.08 | 7,845,745.28 | 8,400,264.08 |   |   |   |
| No offer | 70% all-electric | No offer | 15.6128 | 6.821 | 6.821 | 780640 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 25% repower to Tier 3 | 17.6128 | 49.7836 | 6.821 | 1221040 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 40% repower to Tier 3 | 20.6128 | 178.671 | 6.821 | 2526640 | 8,150,976.90 | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 55% repower to Tier 3 | 22.6128 | 264.596 | 6.821 | 4128040 | 6,376,631.61 | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 70% repower to Tier 3 | 24.6128 | 350.522 | 6.821 | 6245440 | 6,498,563.20 | - |   | 6,498,563.20 | 6,919,590.40 | 7,474,109.20 | 8031400 |   | 6695296 |
| No offer | 70% all-electric | 25% repower to Tier 4 | 15.6128 | 6.821 | 6.821 | 780640 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 40% repower to Tier 4 | 16.6128 | 75.1417 | 6.821 | 1545840 |   | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 55% repower to Tier 4 | 18.6128 | 211.783 | 6.821 | 3931240 | 7,408,500.81 | - |   |   |   |   |   |   |   |
| No offer | 70% all-electric | 70% repower to Tier 4 | 20.6128 | 348.424 | 6.821 | 7456640 | 7,709,763.20 | - |   | 7,709,763.20 | 8,130,790.40 |   |   |   | 7906496 |
| No offer | 85% all-electric | No offer | 20.0736 | 8.9198 | 8.9198 | 1,196,386.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 25% repower to Tier 3 | 22.0736 | 51.8824 | 8.9198 | 1,636,786.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 40% repower to Tier 3 | 25.0736 | 180.77 | 8.9198 | 2,942,386.56 |   | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 55% repower to Tier 3 | 27.0736 | 266.695 | 8.9198 | 4,543,786.56 | 6,792,378.17 | - |   |   |   |   |   |   |   |
| No offer | 85% all-electric | 70% repower to Tier 3 | 29.0736 | 352.62 | 8.9198 | 6,661,186.56 | 6,914,309.76 | - |   | 6,914,309.76 | 7,335,336.96 | 7,889,855.76 | 8,447,146.56 |   | 7,111,042.56 |
| No offer | 85% all-electric | 25% repower to Tier 4 | 20.0736 | 8.9198 | 8.9198 | 1,196,386.56 |   | - |   |   |   |   |   |   |   |

… (489 more rows and more columns in the original file)

… (1 more sheets in the original file: Notes)

## Round\_2\_Program\_Plan.docx

[Open the file](output/Round_2_Program_Plan.docx) · Word document, 128 KB

Working Waterfront Engine Replacement Program, 2027 to 2029

Upper Bay Clean Air Partnership, Inc. Submitted by Heather Lynch for adoption by the Program Committee on September 10, 2026. Consent order Appendix C, DEC File No. R2-20250411-163.

#### 1. What the Committee is asked to adopt

We recommend three offers: loaders and handlers at 55% of cost, yard tractors at 40% and tugs at 40%. We recommend no offer for trucks or trailer refrigeration units. Of every combination the ground rules allow, this is the cheapest one we expect to meet both goals in Appendix C.

Table 1. The offers

| **Category**                                                     | **What we pay toward**               | **Rate** | **Typical payment**    | **Old engine must be** |
|------------------------------------------------------------------|--------------------------------------|----------|------------------------|------------------------|
| **Loader / handler (wheel loader, material handler, excavator)** | New Tier 4 Final diesel machine      | 55%      | \$185,900 of \$338,000 | Tier 0, 1 or 2         |
| **Yard tractor**                                                 | New Tier 4 Final diesel yard tractor | 40%      | \$55,600 of \$139,000  | Tier 0, 1, 2 or 3      |
| **Tug**                                                          | New Tier 3 main engines              | 40%      | \$344,000 of \$860,000 | Tier 0 or 1            |
| **Heavy-duty truck**                                             | No offer (section 5)                 | –        | –                      | –                      |
| **Trailer refrigeration unit**                                   | No offer (section 6)                 | –        | –                      | –                      |

Tiers are EPA’s emission classes for engines. A lower tier is an older, dirtier engine. All three rates are below the order’s 70% maximum.

**Results we expect.** The plan yields 366 lifetime tons against the order’s goal of 325. Of those tons, 32.4% are community tons against a required 30%. Incentives and award handling cost \$6.82 million. With our staff costs the total is \$7.69 million, which leaves \$1.91 million of the \$9.6 million in deposits.

**Main risk.** Nearly half the tons come from five tugs. With four tugs we would pass the total goal by about 7 tons. With three we would miss it (section 8).

The vote covers the offers and rates in Table 1, the yearly budget in Table 3, the award conditions in section 9 and the review triggers in section 10.

#### 2. What we expect to get

Table 2. Expected results by category

| **Category**         | **Units that qualify** | **Awards** | **Would replace anyway** | **Surplus tons** | **Community tons** | **Community share** | **Incentives**  | **Incentives + handling** |
|----------------------|------------------------|------------|--------------------------|------------------|--------------------|---------------------|-----------------|---------------------------|
| **Loader / handler** | 57                     | 23         | 4                        | 166              | 92                 | 55%                 | \$4,280,000     | \$4,400,000               |
| **Yard tractor**     | 33                     | 11         | 3                        | 28               | 27                 | 96%                 | \$616,000       | \$674,000                 |
| **Tug**              | 15                     | 5          | 1                        | 172              | 0                  | 0%                  | \$1,720,000     | \$1,746,000               |
| **Total**            | **105**                | **39**     | **8**                    | **366**          | **119**            | **32.4%**           | **\$6,616,000** | **\$6,820,000**           |

NOx is the smog-forming exhaust gas the order counts. **Lifetime tons** are the tons a replacement avoids each year times the years of life the order allows. **Community tons** come from equipment based in a State-listed disadvantaged community. Tugs work harbor-wide, so their tons count toward the total but never as community tons.

**How we got from the survey to awards.** The 2026 survey covered 160 of the 222 units that qualify, and we scaled its answers up to the rest. We then cut them to match Round 1, where only 68% of the units owners said yes for actually signed. We used each category’s own Round 1 figure: 80% for tugs, 72% for loaders and yard tractors, and 64% for trucks. Refrigeration units were not in Round 1, so they get the overall 68%.

**Owners who would replace anyway.** Going by the survey, about 8 of the 39 awards will go to owners who would replace the equipment without our help. We cannot tell them apart when they apply, so they are paid. Their tons do not count, and the 366 leaves them out. “Surplus” means tons that would not happen without us.

#### 3. Why this is the cheapest set

We priced all 54,000 combinations of the surveyed rates and replacement options. Only 88 meet the tonnage target, the community share, the 12% limit on administrative cost and the deposit schedule. This plan costs least. Every other passing set costs at least \$71,000 more.

Figure 1. Surplus tons removed per \$1 million of incentives and handling (rate in brackets)

(picture: Bar chart of surplus tons per million dollars. Offered: tugs with Tier 3 engines 98, diesel yard tractors 42, diesel loaders 38. Not offered: tugs with Tier 4 engines 89, electric loaders 31, electric yard tractors 22, electric refrigeration units 15, diesel trucks 14, electric trucks 14.)

Each of the three offers is needed, and at the rate shown:

- **Tugs at 40%.** These are the cheapest tons by far. At 55% two more would sign, but tug tons are not community tons, and no combination then passes all four tests. Tier 4 engines also do well per dollar, but only one tug would take them at 40%.

- **Loaders at 55%.** With loaders at 40%, the cheapest set that passes costs \$7.43 million.

- **Yard tractors at 40%.** Drop them, or cut them to 25%, and the other two offers fall short of the tonnage target. Almost all of their tons are community tons.

Electric loaders and yard tractors remove slightly more NOx per machine than new diesels. They cost more than twice as much, though, and far fewer owners would sign at the same rate.

**The 10% margin.** In June the Committee chose to plan for 357.5 tons, 10% above the goal, because Round 1 fell short. Planning for exactly 325 tons would cost \$5.69 million, or \$1.13 million less. That cheaper set would include trucks at 25%. It would also miss the total goal if even one tug dropped out.

**How firm the answer is.** Prices 20% higher or lower in any one category do not change the recommended offers. Sign-up rates matter more: a change of a few points for loaders or tugs can alter the cheapest set. That is why the June 2028 review matters.

#### 4. What the community share requirement adds

**It adds \$1.22 million, or 22%.** Without the 30% rule, the cheapest set would be loaders at 40% and tugs at 55%, with no yard tractors. It would cost \$5.60 million and yield 363 tons, but only 16% would be community tons.

For the extra money, community tons double from 58 to 119. That is about \$20,000 for each added community ton. The \$1.22 million would otherwise have passed to the School and Home Air Filtration Account, which serves the same neighborhoods. That account now stands to receive about \$1.91 million instead of \$3.13 million.

#### 5. Trucks: why there is no offer

**The reason to give truckers:** “The State’s order tells us to meet its goals at the lowest cost. A million dollars spent on loaders removes about 38 tons. Spent on trucks, it removes 14 at best. We can meet both goals without trucks.”

- Replacing one old truck removes about 1.2 tons over its counted life. Replacing one loader removes 8.7.

- At a 25% rate, half the truck awards would go to owners who plan to replace the truck anyway. Higher rates draw in more owners but cost more per ton: \$70,000 at 25%, rising to \$109,000 at 70%. Loaders at 55% cost about \$27,000 per ton.

- The cheapest passing set with a diesel truck offer costs \$287,000 more than this plan and removes 7 fewer tons. Adding newer diesel trucks to this plan at 40% or more would break the 12% limit on administrative cost, because every award costs \$5,200 to handle.

#### 6. Hunts Point refrigeration units: why there is no offer

**No offer in this round.** We tested the all-electric unit at all five rates. Of the 41 units that qualify, 38 are at Hunts Point, and every ton they save would be a community ton. The trouble is size. These are small engines, and one replacement removes about half a ton over its counted life. One yard tractor removes 3.6.

- At 85%, the most the order lets us pay, we would expect 20 awards and 9 tons for \$1.20 million. That is \$134,000 per ton.

- At 40% we would expect 8 awards and 3 tons at \$76,000 per ton. The plan’s community tons cost \$25,000 each from yard tractors and \$48,000 from loaders.

- The cheapest way to include them is a 25% offer: \$71,000 for about three units and one ton.

The order counts only NOx. It gives no credit for less noise, soot or idling, so this result does not say those things are unimportant. It says this Account is the wrong source of money for them, because the order requires the cheapest set of offers. Acting on them would take other funding. Hunts Point does share in this plan: 11 of the 33 yard tractors that qualify are based there.

#### 7. Payments by year against the deposits

Table 3. Yearly budget

|                                                        | **2027**        | **2028**        | **2029**        | **Total**   |
|--------------------------------------------------------|-----------------|-----------------|-----------------|-------------|
| **Balance brought forward**                            | \$0             | \$1,146,000     | \$1,187,000     |             |
| **Deposit (Jan 15, 2027; Jan 14, 2028; Jan 16, 2029)** | \$2,800,000     | \$3,400,000     | \$3,400,000     | \$9,600,000 |
| **Incentives**                                         | \$1,323,000     | \$2,977,000     | \$2,316,000     | \$6,616,000 |
| **Award handling, \$5,200 each**                       | \$41,000        | \$92,000        | \$71,000        | \$203,000   |
| **Program staff, outreach and reporting**              | \$290,000       | \$290,000       | \$290,000       | \$870,000   |
| **Total payments**                                     | \$1,654,000     | \$3,359,000     | \$2,677,000     | \$7,690,000 |
| **Balance at year end**                                | **\$1,146,000** | **\$1,187,000** | **\$1,910,000** |             |

Payments stay within the Account every year. They follow the Round 1 pattern of 20%, 45% and 35%. We assumed award handling follows the same pattern. Figures are rounded, so some sums differ by \$1,000.

Staff and handling come to \$1.07 million, or 11.2% of deposits. The limit is 12%. The room left, about \$79,000, would cover about 15 more awards. The final balance passes to the School and Home Air Filtration Account once both goals are met and the Program closes.

The budget stops in 2029, but the award conditions run on, until 2039 for tugs. None of our figures covers checks after 2029. The Committee will need to settle how those are paid for before the Program closes.

Open enrollment means we do not control how many owners sign. If sign-ups ran 28% above plan, commitments would reach the \$8.73 million the deposits can cover after staff costs. We would stop signing awards at that point. This is a limit on total money, not a cap on any category.

#### 8. If fewer tugs sign than we expect

Table 4. Results by number of tugs signed, with loaders and yard tractors on plan

| **Tugs signed** | **Lifetime tons** | **Against the 325 goal** | **Community share** | **Result**                            |
|-----------------|-------------------|--------------------------|---------------------|---------------------------------------|
| **3**           | 297               | 28 short                 | 39.9%               | **Misses the total goal**             |
| **4**           | 332               | 7 over                   | 35.8%               | Meets both goals, with almost no room |
| **5 (plan)**    | 366               | 41 over                  | 32.4%               | Meets both goals                      |
| **6**           | 400               | 75 over                  | 29.6%               | **Misses the community share**        |

**We can lose one tug, not two.** On average each signed tug adds 34 counted tons, after allowing for owners who would repower anyway. Tugs differ a lot: one repower removes anywhere from 17 to 70 tons. Four small tugs could leave us short, so staff will track tons and not just signatures. Our 80% sign-up rate also rests on only five tugs in Round 1.

**A sixth tug is also a problem,** because it dilutes the community share. Section 10 has a trigger for that. Loaders matter just as much: fewer than 19 of the expected 23 would miss the community share.

**What we will do.** Outreach will start with all 15 tugs that qualify. If two or fewer have signed by the June 2028 review and tons are behind, we raise the tug rate to 55%. The survey points to seven tugs at that rate if it applied from the start; a change in 2028 would bring in fewer. Three tugs by June 2028 would be on pace, but a fourth must still sign before applications close.

#### 9. Award conditions

**Required by the order**

- The old unit is in active service and had at least 750 hours of use in the 12 months ending May 31, 2026.

- The old engine is destroyed within 60 days after the replacement enters service, with photographs of the cut or drilled block and the serial plate.

- We pay only after delivery, inspection and proof of destruction.

- The replacement works at least 75% of its hours in New York City for its counted life: 7 years for loaders, 6 for yard tractors and 10 for tugs. An owner who sells or moves it sooner repays the unearned share.

- No other public grant pays for the same cost.

**Proposed by staff**

- Every eligible owner who applies by December 15, 2028 gets the posted rate on actual eligible cost, while funds last. Survey answers are never used to screen or rank applications.

- Owners order the replacement only after the award is signed.

- The replacement is in service by October 31, 2029, so the old engine is destroyed and the tons count by the December 31, 2029 deadline.

- The unearned share is the incentive times the months left, divided by the months in the counted life. Owners certify hours and location each year.

#### 10. Triggers for the June 2028 review

The order allows one change of rates, for awards not yet signed. Signed awards keep their terms. Staff will report signed awards as of May 31, 2028. By then we expect 70% of sign-ups, about 27 awards and 256 tons, because about 16 of the 23 months of enrollment will have passed. If no trigger is met, rates stay as they are.

Table 5. Triggers and actions

| **Trigger on May 31, 2028**             | **Why this level**                                             | **Action**                                                                                                                                      |
|-----------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **Fewer than 228 surplus tons signed**  | 70% of the 325-ton goal                                        | Two or fewer tugs signed: raise tugs to 55%. Three or more: raise yard tractors to 55%, and loaders to 70% if staff project that is not enough. |
| **Fewer than 77 community tons signed** | 70% of the 110 community tons the plan needs                   | Raise yard tractors to 55%, and loaders to 70% if staff project that is not enough.                                                             |
| **Five or more tugs signed**            | A sixth would break the community share                        | Cut tugs to 25% for new awards. If six or more have signed, also raise yard tractors to 55%.                                                    |
| **Before any increase**                 | \$8.73 million is all the deposits can cover after staff costs | Go ahead only if signed and expected awards stay within \$8.73 million and the 12% administrative limit (54 awards).                            |

All of these rates were tested in the survey. The 70% pace is a staff planning assumption, because the Round 1 closeout does not say when awards were signed.

#### 11. Dates

| **Date**                    | **Step**                                                                  |
|-----------------------------|---------------------------------------------------------------------------|
| **September 18, 2026**      | Adopted plan goes to DEC. The 10-day limit falls on Sunday, September 20. |
| **January 15 and 19, 2027** | First deposit is due; enrollment opens.                                   |
| **June 2028**               | Midpoint review.                                                          |
| **December 15, 2028**       | Applications close (staff proposal).                                      |
| **December 31, 2029**       | Both goals must be met.                                                   |
