# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hollis\_Branch\_Harvest\_Workbook\_2027-2036.xlsx

[Open the file](output/Hollis_Branch_Harvest_Workbook_2027-2036.xlsx) · Excel workbook, 108 KB

**Sheet: Read me**

| Hollis Branch harvest schedule and calculations, 2027 to 2036 |   |
|---|---|
| Companion to the Hollis Branch Management Plan, November 2026. All dollars are October 2026 dollars, not escalated. |   |
| What this is | The field-by-field harvest schedule for Hollis Branch and every calculation behind the plan: water capacity under permit Condition B, wood, dryer fuel, and money. All results are live formulas except the Comparison sheet. |
| Change a field or a year | 1. Go to Schedule. 2. Set cell D4 to 6, "My trial". 3. Change years in column L (it starts as a copy of the plan). 4. Read the results at the top of the same sheet. Set D4 back to 1 to see the plan again. |
| Other things to try | On Schedule: a planting delay (column N), poor survival (column O), or a field that cannot run at its permit rate, such as 32 with laterals off (column P). On Inputs: nitrogen in the water, extra flow in any year, prices, and the wood rule. |
| Colors | Yellow cells with blue type are inputs. White and grey cells are formulas. Green passes a check, red fails it, amber needs a look. |
| Sheet | What it holds |
| Schedule | The scenarios, the field table, the checks and the year-by-year results. Start here. |
| Inputs | Permit terms, uptake by age, dryer heat, prices and forecasts, each with its source. |
| Effluent N | The flow-weighted 12-month nitrogen average. |
| Age | Stand age by field and year. |
| Annual depth | The most water each field can take each year, in inches. Brian can use this as the spraying ceiling. |
| Capacity | The Condition B table for EPD, with a chart. |
| Yield and Wood | Yield by age, and tons by product from each field cut. |
| Dryer | Our wood, bought chips and gas by year. |
| Money | Capital, operating and income by year, with the comparison to no harvest. |
| Green-up | The certification check on neighboring fields. |
| Dryer log | Two years of fuel records checked against the heat balance. |
| Comparison | Fixed results for the other scenarios and for the stress tests. |
| Limits | The model is annual. It does not track the pond, weekly rates or weather. Stand tons carry the cruise error of about 9%. Wood cut in spring is counted at its full age for that year. The scenarios are not all allowed; check the results panel. |
| Right now | Scenario in use: 1. Plan (recommended).  ALL CHECKS PASS for 2027 to 2036. |

**Sheet: Schedule**

| Schedule: which field is cut in which year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick a scenario in D4. To test your own idea, set D4 to 6 and change years in column L. Everything in the workbook follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario in use (1 to 6) |   |   | 1 | 1. Plan (recommended) |   |   |   |   |   |   |   |   |   |   |   |
| Results for the scenario in use |   |   |   |   | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 |
| Fields cut |   |   |   |   | 2 | 2 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| Acres cut |   |   |   |   | 99.5 | 92 | 0 | 62 | 53.7 | 0 | 60.4 | 0 | 44.5 | 0 | 0 |
| Crew check (35 to 115 acres) |   |   |   |   | OK | OK | - | OK | OK | - | OK | - | OK | - | - |
| Site capacity, MGD |   |   |   |   | 11.011 | 10.5623 | 10.9336 | 10.7824 | 10.9405 | 11.2383 | 11.1029 | 11.3941 | 11.3442 | 11.5346 | 11.5751 |
| Forecast flow, MGD |   |   |   |   | 9.92 | 10.02 | 10.12 | 10.23 | 10.35 | 10.45 | 10.55 | 10.65 | 10.75 | 10.85 | 10.93 |
| Capacity the permit requires (105%), MGD |   |   |   |   | 10.416 | 10.521 | 10.626 | 10.7415 | 10.8675 | 10.9725 | 11.0775 | 11.1825 | 11.2875 | 11.3925 | 11.4765 |
| Headroom over the requirement, MGD |   |   |   |   | 0.595 | 0.0413 | 0.3076 | 0.0409 | 0.073 | 0.2658 | 0.0254 | 0.2116 | 0.0567 | 0.1421 | 0.0986 |
| Capacity as % of flow |   |   |   |   | 1.11 | 1.0541 | 1.0804 | 1.054 | 1.0571 | 1.0754 | 1.0524 | 1.0699 | 1.0553 | 1.0631 | 1.059 |
| Permit condition B.4 |   |   |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Our wood to the dryer, green tons |   |   |   |   | 13326.6 | 12572.8 | 0 | 8567.26 | 7360.62 | 0 | 7505.57 | 0 | 6487.19 | 0 |   |
| Chips bought, green tons |   |   |   |   | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 |   |
| Natural gas, MMBtu |   |   |   |   | 0 | 6687.68 | 94709.8 | 37377.4 | 47306.2 | 99584.8 | 49558.6 | 102835 | 59816.8 | 106085 |   |
| Dryer heat from our wood |   |   |   |   | 0.6895 | 0.6433 | 0 | 0.4284 | 0.3638 | 0 | 0.3625 | 0 | 0.3063 | 0 |   |
| Dryer heat from all wood |   |   |   |   | 1 | 0.9503 | 0.3036 | 0.7284 | 0.6603 | 0.2931 | 0.6522 | 0.2865 | 0.5896 | 0.2802 |   |
| Net cost (forest, fuel, less income), \$ |   |   |   |   | 203754 | 469750 | 857995 | 445186 | 571391 | 818844 | 456058 | 848669 | 541827 | 839282 |   |
| Saving against no Hollis Branch wood, \$ |   |   |   |   | 477821 | 220225 | -159620 | 262288 | 145183 | -93169.5 | 278717 | -104794 | 211147 | -77207.5 |   |
| Field pairs cut too close together in time |   |   |   |   | 0 | Must be 0. Details on the Green-up sheet. |   |   |   |   |   |   |   |   |   |
| Nest fields (02, 07) scheduled for harvest |   |   |   |   | 0 | Must be 0. |   |   |   |   |   |   |   |   |   |
| Overall, 2027 to 2036 |   |   |   |   | ALL CHECKS PASS |   |   |   |   |   |   |   |   |   |   |
| Field table. Yellow cells are for you to change. Years run 2027 to 2036; leave blank for no harvest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Compart-ment | Wetted acres | Soil series | Weekly rate (in) | Year planted | 1. Plan (recommended) | 2. Oldest first, 1 field a year | 3. Oldest first, 2 fields a year | 4. No harvest at all | 5. Alternative: 10 fields, no slack | 6. My trial (change this one) | Year cut (in use) | Extra years before replanting | Survival at 450+ trees/ac? (Y/N) | Share of permit rate usable |
| 01 | North | 47.1 | Cecil | 2 | 1987 |   | 2031 | 2029 |   | 2030 |   |   | 0 | Y | 1 |
| 02 | North | 54.4 | Pacolet | 2.25 | 1987 |   | 2032 | 2029 |   |   |   |   | 0 | Y | 1 |
| 03 | North | 48.3 | Madison | 2.5 | 1988 | 2028 | 2033 | 2030 |   | 2028 | 2028 | 2028 | 0 | Y | 1 |
| 04 | North | 55.8 | Madison | 2.5 | 2011 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 05 | North | 50.2 | Cecil | 2 | 2012 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 06 | North | 51.9 | Enon | 1.5 | 1986 |   | 2029 | 2028 |   |   |   |   | 0 | Y | 1 |
| 07 | North | 58.9 | Madison | 2.5 | 1988 |   | 2034 | 2030 |   |   |   |   | 0 | Y | 1 |
| 08 | North | 47.8 | Pacolet | 2.25 | 2009 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 09 | North | 60.4 | Pacolet | 2.25 | 1990 | 2033 | 2035 | 2031 |   |   | 2033 | 2033 | 0 | Y | 1 |
| 10 | North | 50.2 | Appling | 1.75 | 2014 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 11 | North | 51.3 | Enon | 1.5 | 1986 | 2027 | 2030 | 2028 |   | 2027 | 2027 | 2027 | 0 | Y | 1 |
| 12 | North | 55.5 | Cecil | 2 | 1996 |   |   | 2034 |   | 2033 |   |   | 0 | Y | 1 |
| 13 | North | 43.7 | Madison | 2.5 | 1997 | 2028 |   | 2035 |   | 2029 | 2028 | 2028 | 0 | Y | 1 |
| 14 | North | 49.3 | Cecil | 2 | 1990 |   | 2036 | 2031 |   |   |   |   | 0 | Y | 1 |
| 15 | North | 49.3 | Pacolet | 2.25 | 2016 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 16 | South | 52.6 | Pacolet | 2.25 | 1996 |   |   | 2034 |   | 2032 |   |   | 0 | Y | 1 |
| 17 | South | 44.5 | Madison | 2.5 | 1998 | 2035 |   | 2035 |   | 2028 | 2035 | 2035 | 0 | Y | 1 |
| 18 | South | 54.2 | Appling | 1.75 | 1998 |   |   | 2036 |   |   |   |   | 0 | Y | 1 |
| 19 | South | 48.6 | Pacolet | 2.25 | 2018 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 20 | South | 48.8 | Cecil | 2 | 2019 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 21 | South | 62 | Madison | 2.5 | 1995 | 2030 |   | 2033 |   | 2036 | 2030 | 2030 | 0 | Y | 1 |
| 22 | South | 47.2 | Cecil | 2 | 2005 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 23 | South | 54.4 | Madison | 2.5 | 2006 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 24 | South | 48 | Enon | 1.5 | 2000 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 25 | South | 53.7 | Cecil | 2 | 2000 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 26 | East | 53.7 | Madison | 2.5 | 1992 | 2031 |   | 2032 |   | 2027 | 2031 | 2031 | 0 | Y | 1 |
| 27 | East | 56.4 | Pacolet | 2.25 | 1992 |   |   | 2032 |   |   |   |   | 0 | Y | 1 |
| 28 | East | 49.6 | Cecil | 2 | 2021 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 29 | East | 44.7 | Appling | 1.75 | 1985 |   | 2027 | 2027 |   |   |   |   | 0 | Y | 1 |
| 30 | East | 48.2 | Madison | 2.5 | 1993 | 2027 |   | 2033 |   | 2031 | 2027 | 2027 | 0 | Y | 1 |
| 31 | East | 51.7 | Madison | 2.5 | 2022 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 32 | East | 51.3 | Enon | 1.5 | 1985 |   | 2028 | 2027 |   |   |   |   | 0 | Y | 1 |
| 33 | East | 58.3 | Pacolet | 2.25 | 2003 |   |   |   |   |   |   |   | 0 | Y | 1 |
| 34 | East | 47.9 | Appling | 1.75 | 2004 |   |   |   |   |   |   |   | 0 | Y | 1 |
| Total |   | 1749.9 |   |   |   | 412.1 | 517.6 | 988.4 | 0 | 506.9 | 412.1 |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs: every number the calculations use |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells can be changed. The source of each one is beside it. |   |   |   |   |   |   |   |   |   |   |
| Water and nitrogen | Value | Unit | Source | Year | Water produced, MGD | Wetlands, MGD | Reuse, MGD | Extra flow to test, MGD | To Hollis Branch, MGD | Biosolids, dry tons |
| Total nitrogen used in the calculation | 21.7978 | mg/L | Permit B.2(a): flow-weighted mean of the latest 12 months, October 2025 to September 2026. Type a number here to test another value. | 2027 | 20.22 | 8.2 | 2.1 | 0 | 9.92 | 10640 |
| Credited to denitrification and volatilization | 0.2 | of applied N | Permit B.2(b) | 2028 | 20.38 | 8.2 | 2.16 | 0 | 10.02 | 10760 |
| Nitrate limit leaving the root zone | 10 | mg/L | Permit A.3 and B.1(b) | 2029 | 20.54 | 8.2 | 2.22 | 0 | 10.12 | 10880 |
| Operable weeks a year | 46 | weeks | Permit B.1(a) | 2030 | 20.71 | 8.2 | 2.28 | 0 | 10.23 | 11010 |
| Normal annual precipitation | 50.2 | inches | Permit Attachment B, sum of 12 months | 2031 | 20.89 | 8.2 | 2.34 | 0 | 10.35 | 11140 |
| Normal annual potential evapotranspiration | 37.8 | inches | Permit Attachment B, sum of 12 months | 2032 | 21.45 | 8.6 | 2.4 | 0 | 10.45 | 11270 |
| Pounds per acre in one inch of water at 1 mg/L | 0.2266 | lb/ac | Unit conversion (27,154 gal x 8.345 lb/gal / 1,000,000) | 2033 | 21.61 | 8.6 | 2.46 | 0 | 10.55 | 11400 |
| Gallons in one acre-inch | 27154 | gal | Unit conversion | 2034 | 21.77 | 8.6 | 2.52 | 0 | 10.65 | 11530 |
| Capacity required as a share of flow | 1.05 | of flow | Permit B.4 | 2035 | 21.93 | 8.6 | 2.58 | 0 | 10.75 | 11660 |
| Multiplier on uptake, all ages (test only) | 1 | x | 1.00 = accepted values. The consultant found about 12% scatter between plots, so 0.88 is a hard test. | 2036 | 22.09 | 8.6 | 2.64 | 0 | 10.85 | 11790 |
| Share of table uptake when survival is poor, ages 1 and 2 | 0.5 | of table | N uptake report, May 2024 | 2037 | 22.23 | 8.6 | 2.7 | 0 | 10.93 | 11920 |
| Years a neighbor must have grown before the next cut | 3 | years | SFI Forest Management Standard green-up: 3 years old or 5 ft tall | 2038 | 22.36 | 8.6 | 2.76 | 0 | 11 | 12040 |
|   |   |   |   | 2039 | 22.48 | 8.6 | 2.82 | 0 | 11.06 | 12160 |
| Net nitrogen uptake by stand age | From age | lb N/ac/yr | Source | 2040 | 22.6 | 8.6 | 2.88 | 0 | 11.12 | 12280 |
| First growing season | 0 | 40 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 1 | 75 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. | Source: Flow and Solids Forecast rev. 3, September 2026. |   |   |   |   |   |   |
|   | 2 | 120 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 3 | 175 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 6 | 230 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 21 | 190 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 26 | 155 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 31 | 125 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. |   |   |   |   |   |   |   |
|   | 36 | 100 | Piedmont Silvics &amp; Soils, May 2024; accepted by EPD August 6, 2024. One plot only |   |   |   |   |   |   |   |
| Dryer | Value | Unit | Source |   |   |   |   |   |   |   |
| Heat to the drum per dry ton of biosolids | 10.25 | MMBtu | Dryer commissioning test, May 2021 |   |   |   |   |   |   |   |
| Pine chips, heating value, oven-dry | 8550 | Btu/lb | Same |   |   |   |   |   |   |   |
| Chip moisture | 0.5 | wet basis | Same; the fuel log averages 50% |   |   |   |   |   |   |   |
| Wood furnace efficiency | 0.66 |   | Same |   |   |   |   |   |   |   |
| Gas burner efficiency | 0.82 |   | Same |   |   |   |   |   |   |   |
| Heat to the drum from one green ton of chips | 5.643 | MMBtu | Calculated |   |   |   |   |   |   |   |
| Most chips we can buy in a year | 6000 | green tons | Ocmulgee Fiber Fuels agreement WP-0419 |   |   |   |   |   |   |   |
| Wood rule: 1 = plan, 2 = every ton to the dryer | 1 | 1 or 2 | 1 sends pulpwood, tops and limbs to the dryer, then chip-n-saw only where it replaces gas. 2 sends sawtimber too. |   |   |   |   |   |   |   |
| Share of tops, limbs and foliage taken off the field | 1 | of tops | Must stay at 100%. The uptake values hold only when the whole tree leaves. |   |   |   |   |   |   |   |
| Tops, limbs and foliage as a share of merchantable tons | 0.28 |   | 2025 cruise workbook, yield table |   |   |   |   |   |   |   |
| Months of harvest before June 30 (pad check) | 4 | months | Assumed: March 1 to June 30 in two-field years |   |   |   |   |   |   |   |
| Costs and prices, October 2026 dollars | Value | Unit | Source |   |   |   |   |   |   |   |
| Remove laterals and risers | 390 | \$/ac | Unit cost sheet. Paid in the harvest year |   |   |   |   |   |   |   |
| Stump grinding and site preparation | 640 | \$/ac | Unit cost sheet. Paid in the planting year |   |   |   |   |   |   |   |
| Seedlings and machine planting, 605/ac | 170 | \$/ac | Unit cost sheet. Paid in the planting year |   |   |   |   |   |   |   |
| Cover crop and release spray | 95 | \$/ac | Unit cost sheet. Paid in the planting year |   |   |   |   |   |   |   |
| Reset laterals and risers | 830 | \$/ac | Unit cost sheet. Paid in the planting year |   |   |   |   |   |   |   |
| Interplanting where survival is poor (column O = N) | 150 | \$/ac | Brian Johnson, October 15, 2026. Paid the year after planting |   |   |   |   |   |   |   |
| Insecticide-treated seedlings, added cost | 0 | \$/ac | Not on the unit cost sheet, so zero here. The plan carries an allowance of \$40/ac outside the budget until a quote is in hand. |   |   |   |   |   |   |   |
| Cut, whole-tree chip and haul to the dryer | 16.5 | \$/green ton | Unit cost sheet |   |   |   |   |   |   |   |
| Pulpwood on the stump | 8 | \$/green ton | Unit cost sheet |   |   |   |   |   |   |   |
| Chip-n-saw on the stump | 16 | \$/green ton | Unit cost sheet |   |   |   |   |   |   |   |
| Sawtimber on the stump | 27 | \$/green ton | Unit cost sheet |   |   |   |   |   |   |   |
| Whole-tree chips bought, delivered | 28 | \$/green ton | Unit cost sheet |   |   |   |   |   |   |   |
| Natural gas, delivered | 5.6 | \$/MMBtu | Unit cost sheet |   |   |   |   |   |   |   |
| Worth of a green ton, \$ | Value | Unit | How to read it |   |   |   |   |   |   |   |
| A ton of our wood that replaces bought chips saves | 11.5 | \$/green ton | More than pulpwood earns on the stump, less than chip-n-saw |   |   |   |   |   |   |   |
| A ton of our wood that replaces natural gas saves | 22.0376 | \$/green ton | More than chip-n-saw earns on the stump, less than sawtimber. This is why sawtimber is sold. |   |   |   |   |   |   |   |
| Gas price above which chip-n-saw belongs in the dryer | 4.7227 | \$/MMBtu | Today 5.60, so yes |   |   |   |   |   |   |   |
| Gas price above which even sawtimber would pay in the dryer | 6.3211 | \$/MMBtu | Today 5.60, so no |   |   |   |   |   |   |   |

**Sheet: Effluent N**

| Effluent nitrogen: the 12-month average the permit asks for |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Flow-weighted by the gallons sent in each month. Source: LAS monthly operations file. |   |   |   |   |   |   |   |
| Month | Flow to LAS, MGD | Total N, mg/L | Days in month | MG x mg/L | 12 months | Total N, mg/L | Flow, MGD |
| 2023-10 | 9.37 | 17.4 | 31 | 5054.18 |   |   |   |
| 2023-11 | 9.68 | 19 | 30 | 5517.6 | October 2023 to September 2024 | 18.1539 | 9.5778 |
| 2023-12 | 9.61 | 17.8 | 31 | 5302.8 | October 2024 to September 2025 | 18.1588 | 9.7326 |
| 2024-01 | 9.95 | 17.8 | 31 | 5490.41 | October 2025 to September 2026  (used) | 21.7978 | 9.785 |
| 2024-02 | 9.95 | 17.9 | 29 | 5165.05 | Latest six months, April to September 2026 | 21.9264 | 9.674 |
| 2024-03 | 9.98 | 18.9 | 31 | 5847.28 |   |   |   |
| 2024-04 | 9.89 | 18.3 | 30 | 5429.61 | Nitrogen rose by about 3.6 mg/L in October 2025, when digester centrate began returning to the head of the plant. That is what puts the older stands on a nitrogen limit. An older calculation at 18 mg/L no longer applies. |   |   |
| 2024-05 | 9.5 | 18.9 | 31 | 5566.05 |   |   |   |
| 2024-06 | 9.3 | 17.7 | 30 | 4938.3 |   |   |   |
| 2024-07 | 9.25 | 18.4 | 31 | 5276.2 |   |   |   |
| 2024-08 | 9.28 | 17.4 | 31 | 5005.63 |   |   |   |
| 2024-09 | 9.19 | 18.3 | 30 | 5045.31 |   |   |   |
| 2024-10 | 9.47 | 18.3 | 31 | 5372.33 | To update each December: add the new months below row 40 and move the ranges in H8 to the latest 12. |   |   |
| 2024-11 | 9.67 | 18.8 | 30 | 5453.88 |   |   |   |
| 2024-12 | 9.96 | 17.5 | 31 | 5403.3 |   |   |   |
| 2025-01 | 10.11 | 18.6 | 31 | 5829.43 |   |   |   |
| 2025-02 | 10.07 | 18.4 | 28 | 5188.06 |   |   |   |
| 2025-03 | 10 | 18.9 | 31 | 5859 |   |   |   |
| 2025-04 | 9.79 | 18.3 | 30 | 5374.71 |   |   |   |
| 2025-05 | 9.8 | 17.4 | 31 | 5286.12 |   |   |   |
| 2025-06 | 9.57 | 17.9 | 30 | 5139.09 |   |   |   |
| 2025-07 | 9.49 | 17.3 | 31 | 5089.49 |   |   |   |
| 2025-08 | 9.41 | 18.7 | 31 | 5454.98 |   |   |   |
| 2025-09 | 9.47 | 17.8 | 30 | 5056.98 |   |   |   |
| 2025-10 | 9.61 | 21.5 | 31 | 6405.06 |   |   |   |
| 2025-11 | 9.8 | 21.2 | 30 | 6232.8 |   |   |   |
| 2025-12 | 9.87 | 21 | 31 | 6425.37 |   |   |   |
| 2026-01 | 9.94 | 21.9 | 31 | 6748.27 |   |   |   |
| 2026-02 | 10.04 | 21.9 | 28 | 6156.53 |   |   |   |
| 2026-03 | 10.13 | 22.5 | 31 | 7065.68 |   |   |   |
| 2026-04 | 9.92 | 21.5 | 30 | 6398.4 |   |   |   |
| 2026-05 | 9.74 | 21.1 | 31 | 6370.93 |   |   |   |
| 2026-06 | 9.68 | 22.4 | 30 | 6504.96 |   |   |   |
| 2026-07 | 9.5 | 21.9 | 31 | 6449.55 |   |   |   |
| 2026-08 | 9.61 | 22.2 | 31 | 6613.6 |   |   |   |
| 2026-09 | 9.6 | 22.5 | 30 | 6480 |   |   |   |

**Sheet: Age**

| Stand age in each year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Calendar year minus year planted. -1 means the field counts as zero: its harvest has begun or it has not been replanted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Wetted acres | Weekly rate (in) | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 |
| 01 | 47.1 | 2 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 |
| 02 | 54.4 | 2.25 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 |
| 03 | 48.3 | 2.5 | 39 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 04 | 55.8 | 2.5 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 05 | 50.2 | 2 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
| 06 | 51.9 | 1.5 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 |
| 07 | 58.9 | 2.5 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 |
| 08 | 47.8 | 2.25 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
| 09 | 60.4 | 2.25 | 37 | 38 | 39 | 40 | 41 | 42 | -1 | 0 | 1 | 2 | 3 | 4 | 5 |
| 10 | 50.2 | 1.75 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
| 11 | 51.3 | 1.5 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 12 | 55.5 | 2 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 |
| 13 | 43.7 | 2.5 | 30 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 14 | 49.3 | 2 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 |
| 15 | 49.3 | 2.25 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
| 16 | 52.6 | 2.25 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 |
| 17 | 44.5 | 2.5 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | -1 | 0 | 1 | 2 | 3 |
| 18 | 54.2 | 1.75 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 |
| 19 | 48.6 | 2.25 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 20 | 48.8 | 2 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| 21 | 62 | 2.5 | 32 | 33 | 34 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 22 | 47.2 | 2 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
| 23 | 54.4 | 2.5 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 |
| 24 | 48 | 1.5 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
| 25 | 53.7 | 2 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
| 26 | 53.7 | 2.5 | 35 | 36 | 37 | 38 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 27 | 56.4 | 2.25 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
| 28 | 49.6 | 2 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| 29 | 44.7 | 1.75 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 |
| 30 | 48.2 | 2.5 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 31 | 51.7 | 2.5 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| 32 | 51.3 | 1.5 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 |
| 33 | 58.3 | 2.25 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 |
| 34 | 47.9 | 1.75 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |

… (more columns in the original file)

**Sheet: Annual depth**

| Most water each field can take in each year, inches |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The lesser of the hydraulic limit and the nitrogen limit (permit B.1). This is also the annual ceiling for spraying each field. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Wetted acres | Weekly rate (in) | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 |
| 01 | 47.1 | 2 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 02 | 54.4 | 2.25 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 03 | 48.3 | 2.5 | 76.0003 | 0 | 40.4025 | 61.1679 | 87.8662 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 |
| 04 | 55.8 | 2.5 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 108.632 | 108.632 | 108.632 |
| 05 | 50.2 | 2 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 |
| 06 | 51.9 | 1.5 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 |
| 07 | 58.9 | 2.5 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 08 | 47.8 | 2.25 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 |
| 09 | 60.4 | 2.25 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 0 | 40.4025 | 61.1679 | 87.8662 | 103.5 | 103.5 | 103.5 |
| 10 | 50.2 | 1.75 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 |
| 11 | 51.3 | 1.5 | 0 | 40.4025 | 61.1679 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 |
| 12 | 55.5 | 2 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 13 | 43.7 | 2.5 | 108.632 | 0 | 40.4025 | 61.1679 | 87.8662 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 |
| 14 | 49.3 | 2 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 15 | 49.3 | 2.25 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 |
| 16 | 52.6 | 2.25 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 17 | 44.5 | 2.5 | 108.632 | 108.632 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 76.0003 | 0 | 40.4025 | 61.1679 | 87.8662 | 115 |
| 18 | 54.2 | 1.75 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 19 | 48.6 | 2.25 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 |
| 20 | 48.8 | 2 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 |
| 21 | 62 | 2.5 | 90.8327 | 90.8327 | 90.8327 | 0 | 40.4025 | 61.1679 | 87.8662 | 115 | 115 | 115 | 115 | 115 | 115 |
| 22 | 47.2 | 2 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 90.8327 | 90.8327 | 90.8327 | 90.8327 |
| 23 | 54.4 | 2.5 | 115 | 115 | 115 | 115 | 115 | 108.632 | 108.632 | 108.632 | 108.632 | 108.632 | 90.8327 | 90.8327 | 90.8327 |
| 24 | 48 | 1.5 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 |
| 25 | 53.7 | 2 | 92 | 92 | 92 | 92 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 26 | 53.7 | 2.5 | 90.8327 | 76.0003 | 76.0003 | 76.0003 | 0 | 40.4025 | 61.1679 | 87.8662 | 115 | 115 | 115 | 115 | 115 |
| 27 | 56.4 | 2.25 | 90.8327 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 28 | 49.6 | 2 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 |
| 29 | 44.7 | 1.75 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 | 76.0003 |
| 30 | 48.2 | 2.5 | 0 | 40.4025 | 61.1679 | 87.8662 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 |
| 31 | 51.7 | 2.5 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 | 115 |
| 32 | 51.3 | 1.5 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 | 69 |
| 33 | 58.3 | 2.25 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 103.5 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 90.8327 | 76.0003 |
| 34 | 47.9 | 1.75 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 | 80.5 |
| How the nitrogen limit is found |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Applied depth D leaves D + rain - evapotranspiration as percolate. Nitrogen left = 0.2266 x D x TN x (1 - 20%) - uptake. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting nitrogen left / (0.2266 x percolate) equal to 10 mg/L gives  D = (uptake / 0.2266 + 10 x (50.2 - 37.8)) / (0.8 x TN - 10). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Example, Field 03 at age 39: (100 / 0.2266 + 124) / (0.8 x 21.80 - 10) = 76.0 in. Its hydraulic limit is 2.50 x 46 = 115 in. The lesser, 76.0 in, counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Orange cells are held down by nitrogen. White cells are held down by the soil. Grey cells count as zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Capacity**

| Site capacity by field and year, MGD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Annual depth x wetted acres x 27,154 gallons / 365 days. This is the permit Condition B calculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Wetted acres | Weekly rate (in) | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 |
| 01 | 47.1 | 2 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 | 0.2663 |
| 02 | 54.4 | 2.25 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 | 0.3076 |
| 03 | 48.3 | 2.5 | 0.2731 | 0 | 0.1452 | 0.2198 | 0.3157 | 0.4132 | 0.4132 | 0.4132 | 0.4132 | 0.4132 | 0.4132 | 0.4132 | 0.4132 |
| 04 | 55.8 | 2.5 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.4774 | 0.451 | 0.451 | 0.451 |
| 05 | 50.2 | 2 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 | 0.3436 |
| 06 | 51.9 | 1.5 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 | 0.2664 |
| 07 | 58.9 | 2.5 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 |
| 08 | 47.8 | 2.25 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 | 0.3681 |
| 09 | 60.4 | 2.25 | 0.3415 | 0.3415 | 0.3415 | 0.3415 | 0.3415 | 0.3415 | 0 | 0.1815 | 0.2749 | 0.3948 | 0.4651 | 0.4651 | 0.4651 |
| 10 | 50.2 | 1.75 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 | 0.3006 |
| 11 | 51.3 | 1.5 | 0 | 0.1542 | 0.2334 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 |
| 12 | 55.5 | 2 | 0.375 | 0.375 | 0.375 | 0.375 | 0.375 | 0.3138 | 0.3138 | 0.3138 | 0.3138 | 0.3138 | 0.3138 | 0.3138 | 0.3138 |
| 13 | 43.7 | 2.5 | 0.3532 | 0 | 0.1314 | 0.1989 | 0.2857 | 0.3739 | 0.3739 | 0.3739 | 0.3739 | 0.3739 | 0.3739 | 0.3739 | 0.3739 |
| 14 | 49.3 | 2 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 | 0.2787 |
| 15 | 49.3 | 2.25 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 | 0.3796 |
| 16 | 52.6 | 2.25 | 0.3554 | 0.3554 | 0.3554 | 0.3554 | 0.3554 | 0.2974 | 0.2974 | 0.2974 | 0.2974 | 0.2974 | 0.2974 | 0.2974 | 0.2974 |
| 17 | 44.5 | 2.5 | 0.3596 | 0.3596 | 0.3007 | 0.3007 | 0.3007 | 0.3007 | 0.3007 | 0.2516 | 0 | 0.1338 | 0.2025 | 0.2909 | 0.3807 |
| 18 | 54.2 | 1.75 | 0.3246 | 0.3246 | 0.3246 | 0.3246 | 0.3246 | 0.3246 | 0.3246 | 0.3064 | 0.3064 | 0.3064 | 0.3064 | 0.3064 | 0.3064 |
| 19 | 48.6 | 2.25 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 | 0.3742 |
| 20 | 48.8 | 2 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 |
| 21 | 62 | 2.5 | 0.419 | 0.419 | 0.419 | 0 | 0.1864 | 0.2821 | 0.4053 | 0.5304 | 0.5304 | 0.5304 | 0.5304 | 0.5304 | 0.5304 |
| 22 | 47.2 | 2 | 0.3231 | 0.3231 | 0.3231 | 0.3231 | 0.3231 | 0.3231 | 0.3231 | 0.3231 | 0.3231 | 0.319 | 0.319 | 0.319 | 0.319 |
| 23 | 54.4 | 2.5 | 0.4654 | 0.4654 | 0.4654 | 0.4654 | 0.4654 | 0.4396 | 0.4396 | 0.4396 | 0.4396 | 0.4396 | 0.3676 | 0.3676 | 0.3676 |
| 24 | 48 | 1.5 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 | 0.2464 |
| 25 | 53.7 | 2 | 0.3675 | 0.3675 | 0.3675 | 0.3675 | 0.3629 | 0.3629 | 0.3629 | 0.3629 | 0.3629 | 0.3036 | 0.3036 | 0.3036 | 0.3036 |
| 26 | 53.7 | 2.5 | 0.3629 | 0.3036 | 0.3036 | 0.3036 | 0 | 0.1614 | 0.2444 | 0.351 | 0.4594 | 0.4594 | 0.4594 | 0.4594 | 0.4594 |
| 27 | 56.4 | 2.25 | 0.3811 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 | 0.3189 |
| 28 | 49.6 | 2 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 | 0.3395 |
| 29 | 44.7 | 1.75 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 |
| 30 | 48.2 | 2.5 | 0 | 0.1449 | 0.2193 | 0.3151 | 0.4124 | 0.4124 | 0.4124 | 0.4124 | 0.4124 | 0.4124 | 0.4124 | 0.4124 | 0.4124 |
| 31 | 51.7 | 2.5 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 | 0.4423 |
| 32 | 51.3 | 1.5 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 | 0.2633 |
| 33 | 58.3 | 2.25 | 0.4489 | 0.4489 | 0.4489 | 0.4489 | 0.4489 | 0.4489 | 0.4489 | 0.394 | 0.394 | 0.394 | 0.394 | 0.394 | 0.3296 |
| 34 | 47.9 | 1.75 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 | 0.2869 |
| Site capacity, MGD |   |   | 11.011 | 10.5623 | 10.9336 | 10.7824 | 10.9405 | 11.2383 | 11.1029 | 11.3941 | 11.3442 | 11.5346 | 11.5751 | 11.6635 | 11.689 |
| Forecast flow, MGD |   |   | 9.92 | 10.02 | 10.12 | 10.23 | 10.35 | 10.45 | 10.55 | 10.65 | 10.75 | 10.85 | 10.93 | 11 | 11.06 |
| Required: 105% of flow |   |   | 10.416 | 10.521 | 10.626 | 10.7415 | 10.8675 | 10.9725 | 11.0775 | 11.1825 | 11.2875 | 11.3925 | 11.4765 | 11.55 | 11.613 |
| Headroom, MGD |   |   | 0.595 | 0.0413 | 0.3076 | 0.0409 | 0.073 | 0.2658 | 0.0254 | 0.2116 | 0.0567 | 0.1421 | 0.0986 | 0.1135 | 0.076 |
| Capacity / flow |   |   | 1.11 | 1.0541 | 1.0804 | 1.054 | 1.0571 | 1.0754 | 1.0524 | 1.0699 | 1.0553 | 1.0631 | 1.059 | 1.0603 | 1.0569 |
| Condition B.4 |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Fields at zero |   |   | 2 | 2 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Fields limited by nitrogen |   |   | 14 | 14 | 16 | 14 | 14 | 14 | 13 | 15 | 13 | 15 | 15 | 15 | 14 |
| 2037 to 2040 lie past the plan. They are shown so the next plan does not start in a hole. No harvest after 2036 is assumed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Yield**

| Stand yield by age |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yield table from the 2025 cruise workbook, with ages in between filled in on a straight line. |   |   |   |   |   |   |   |   |   |
| Table age | Merch green t/ac | Pulpwood % | Chip-n-saw % | Sawtimber % | Age | Merch green t/ac | Pulpwood % | Chip-n-saw % | Sawtimber % |
| 0 | 0 | 100 | 0 | 0 | 0 | 0 | 100 | 0 | 0 |
| 5 | 8 | 100 | 0 | 0 | 1 | 1.6 | 100 | 0 | 0 |
| 10 | 36 | 100 | 0 | 0 | 2 | 3.2 | 100 | 0 | 0 |
| 15 | 70 | 85 | 15 | 0 | 3 | 4.8 | 100 | 0 | 0 |
| 20 | 102 | 60 | 34 | 6 | 4 | 6.4 | 100 | 0 | 0 |
| 25 | 127 | 45 | 38 | 17 | 5 | 8 | 100 | 0 | 0 |
| 30 | 145 | 35 | 37 | 28 | 6 | 13.6 | 100 | 0 | 0 |
| 35 | 157 | 27 | 35 | 38 | 7 | 19.2 | 100 | 0 | 0 |
| 40 | 165 | 22 | 30 | 48 | 8 | 24.8 | 100 | 0 | 0 |
| 45 | 170 | 19 | 27 | 54 | 9 | 30.4 | 100 | 0 | 0 |
| 50 | 172 | 17 | 25 | 58 | 10 | 36 | 100 | 0 | 0 |
| 60 | 172 | 17 | 25 | 58 | 11 | 42.8 | 97 | 3 | 0 |
|   |   |   |   |   | 12 | 49.6 | 94 | 6 | 0 |
| Ages 0 and 60 were added so the lookup has ends. Nothing in the plan uses them. |   |   |   |   | 13 | 56.4 | 91 | 9 | 0 |
|   |   |   |   |   | 14 | 63.2 | 88 | 12 | 0 |
|   |   |   |   |   | 15 | 70 | 85 | 15 | 0 |
|   |   |   |   |   | 16 | 76.4 | 80 | 18.8 | 1.2 |
|   |   |   |   |   | 17 | 82.8 | 75 | 22.6 | 2.4 |
|   |   |   |   |   | 18 | 89.2 | 70 | 26.4 | 3.6 |
|   |   |   |   |   | 19 | 95.6 | 65 | 30.2 | 4.8 |
|   |   |   |   |   | 20 | 102 | 60 | 34 | 6 |
|   |   |   |   |   | 21 | 107 | 57 | 34.8 | 8.2 |
|   |   |   |   |   | 22 | 112 | 54 | 35.6 | 10.4 |
|   |   |   |   |   | 23 | 117 | 51 | 36.4 | 12.6 |
|   |   |   |   |   | 24 | 122 | 48 | 37.2 | 14.8 |
|   |   |   |   |   | 25 | 127 | 45 | 38 | 17 |
|   |   |   |   |   | 26 | 130.6 | 43 | 37.8 | 19.2 |
|   |   |   |   |   | 27 | 134.2 | 41 | 37.6 | 21.4 |
|   |   |   |   |   | 28 | 137.8 | 39 | 37.4 | 23.6 |
|   |   |   |   |   | 29 | 141.4 | 37 | 37.2 | 25.8 |
|   |   |   |   |   | 30 | 145 | 35 | 37 | 28 |
|   |   |   |   |   | 31 | 147.4 | 33.4 | 36.6 | 30 |
|   |   |   |   |   | 32 | 149.8 | 31.8 | 36.2 | 32 |
|   |   |   |   |   | 33 | 152.2 | 30.2 | 35.8 | 34 |
|   |   |   |   |   | 34 | 154.6 | 28.6 | 35.4 | 36 |
|   |   |   |   |   | 35 | 157 | 27 | 35 | 38 |
|   |   |   |   |   | 36 | 158.6 | 26 | 34 | 40 |
|   |   |   |   |   | 37 | 160.2 | 25 | 33 | 42 |
|   |   |   |   |   | 38 | 161.8 | 24 | 32 | 44 |
|   |   |   |   |   | 39 | 163.4 | 23 | 31 | 46 |
|   |   |   |   |   | 40 | 165 | 22 | 30 | 48 |
|   |   |   |   |   | 41 | 166 | 21.4 | 29.4 | 49.2 |
|   |   |   |   |   | 42 | 167 | 20.8 | 28.8 | 50.4 |
|   |   |   |   |   | 43 | 168 | 20.2 | 28.2 | 51.6 |
|   |   |   |   |   | 44 | 169 | 19.6 | 27.6 | 52.8 |
|   |   |   |   |   | 45 | 170 | 19 | 27 | 54 |
|   |   |   |   |   | 46 | 170.4 | 18.6 | 26.6 | 54.8 |
|   |   |   |   |   | 47 | 170.8 | 18.2 | 26.2 | 55.6 |
|   |   |   |   |   | 48 | 171.2 | 17.8 | 25.8 | 56.4 |
|   |   |   |   |   | 49 | 171.6 | 17.4 | 25.4 | 57.2 |
|   |   |   |   |   | 50 | 172 | 17 | 25 | 58 |
|   |   |   |   |   | 51 | 172 | 17 | 25 | 58 |
|   |   |   |   |   | 52 | 172 | 17 | 25 | 58 |
|   |   |   |   |   | 53 | 172 | 17 | 25 | 58 |
|   |   |   |   |   | 54 | 172 | 17 | 25 | 58 |
|   |   |   |   |   | 55 | 172 | 17 | 25 | 58 |
|   |   |   |   |   | 56 | 172 | 17 | 25 | 58 |

… (4 more rows in the original file)

**Sheet: Wood**

| Wood from each field in its harvest year, green tons |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each stand is grown from its 2025 cruise with the yield table. Tons shown only for fields cut in the scenario in use. Site total is good to about 9% either way. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Acres | Year cut | Age at cut | Cruised merch t/ac, 2025 | Table t/ac at cruise age | Stand / table | Merch t/ac at cut | Merch tons | Pulpwood tons | Chip-n-saw tons | Sawtimber tons | Tops, limbs, foliage tons | Whole-tree tons |
| 01 | 47.1 |   |   | 152.6 | 161.8 | 0.9431 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 02 | 54.4 |   |   | 153.1 | 161.8 | 0.9462 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 03 | 48.3 | 2028 | 40 | 151.2 | 160.2 | 0.9438 | 155.73 | 7521.78 | 1654.79 | 2256.53 | 3610.45 | 2106.1 | 9627.87 |
| 04 | 55.8 |   |   | 64.4 | 63.2 | 1.019 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 05 | 50.2 |   |   | 62.1 | 56.4 | 1.1011 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 06 | 51.9 |   |   | 185.6 | 163.4 | 1.1359 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 07 | 58.9 |   |   | 155.4 | 160.2 | 0.97 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 08 | 47.8 |   |   | 86 | 76.4 | 1.1257 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 09 | 60.4 | 2033 | 43 | 152 | 157 | 0.9682 | 162.65 | 9824.04 | 1984.46 | 2770.38 | 5069.2 | 2750.73 | 12574.8 |
| 10 | 50.2 |   |   | 43.4 | 42.8 | 1.014 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 51.3 | 2027 | 41 | 182.5 | 163.4 | 1.1169 | 185.404 | 9511.22 | 2035.4 | 2796.3 | 4679.52 | 2663.14 | 12174.4 |
| 12 | 55.5 |   |   | 152.7 | 141.4 | 1.0799 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 43.7 | 2028 | 31 | 143.1 | 137.8 | 1.0385 | 153.069 | 6689.13 | 2234.17 | 2448.22 | 2006.74 | 1872.96 | 8562.08 |
| 14 | 49.3 |   |   | 155.9 | 157 | 0.993 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | 49.3 |   |   | 33.8 | 30.4 | 1.1118 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 52.6 |   |   | 143.6 | 141.4 | 1.0156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 44.5 | 2035 | 37 | 142 | 134.2 | 1.0581 | 169.511 | 7543.25 | 1885.81 | 2489.27 | 3168.16 | 2112.11 | 9655.36 |
| 18 | 54.2 |   |   | 138.1 | 134.2 | 1.0291 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | 48.6 |   |   | not cruised | 19.2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | 48.8 |   |   | not cruised | 13.6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | 62 | 2030 | 35 | 141.8 | 145 | 0.9779 | 153.535 | 9519.18 | 2570.18 | 3331.71 | 3617.29 | 2665.37 | 12184.6 |
| 22 | 47.2 |   |   | 110.4 | 102 | 1.0824 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 54.4 |   |   | 100.8 | 95.6 | 1.0544 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 48 |   |   | 134.6 | 127 | 1.0598 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | 53.7 |   |   | 115.8 | 127 | 0.9118 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26 | 53.7 | 2031 | 39 | 155.7 | 152.2 | 1.023 | 167.158 | 8976.36 | 2064.56 | 2782.67 | 4129.13 | 2513.38 | 11489.7 |
| 27 | 56.4 |   |   | 155.5 | 152.2 | 1.0217 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | 49.6 |   |   | not cruised | 6.4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 29 | 44.7 |   |   | 144.8 | 165 | 0.8776 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 30 | 48.2 | 2027 | 34 | 156.2 | 149.8 | 1.0427 | 161.205 | 7770.08 | 2222.24 | 2750.61 | 2797.23 | 2175.62 | 9945.71 |
| 31 | 51.7 |   |   | not cruised | 4.8 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 32 | 51.3 |   |   | 181.5 | 165 | 1.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 33 | 58.3 |   |   | 119.2 | 112 | 1.0643 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 34 | 47.9 |   |   | 108.1 | 107 | 1.0103 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 412.1 |   |   |   |   |   |   | 67355 | 16651.6 | 21625.7 | 29077.7 | 18859.4 | 86214.4 |

**Sheet: Dryer**

| Dryer fuel by year |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Our pulpwood, tops and limbs go first, then bought chips, then chip-n-saw where it replaces gas. Gas makes up the rest. |   |   |   |   |   |   |   |   |   |   |   |
| Line | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 10 years |
| Biosolids dried, dry tons | 10640 | 10760 | 10880 | 11010 | 11140 | 11270 | 11400 | 11530 | 11660 | 11790 | 112080 |
| Heat needed at the drum, MMBtu | 109060 | 110290 | 111520 | 112852 | 114185 | 115518 | 116850 | 118182 | 119515 | 120848 | 1148820 |
| Same, as green tons of chips | 19326.6 | 19544.6 | 19762.5 | 19998.7 | 20234.8 | 20470.9 | 20707.1 | 20943.2 | 21179.3 | 21415.5 | 203583 |
| Cut: pulpwood, tons | 4257.65 | 3888.96 | 0 | 2570.18 | 2064.56 | 0 | 1984.46 | 0 | 1885.81 | 0 | 16651.6 |
| Cut: tops, limbs and foliage, tons | 4838.77 | 3979.05 | 0 | 2665.37 | 2513.38 | 0 | 2750.73 | 0 | 2112.11 | 0 | 18859.4 |
| Cut: chip-n-saw, tons | 5546.91 | 4704.75 | 0 | 3331.71 | 2782.67 | 0 | 2770.38 | 0 | 2489.27 | 0 | 21625.7 |
| Cut: sawtimber, tons | 7476.75 | 5617.19 | 0 | 3617.29 | 4129.13 | 0 | 5069.2 | 0 | 3168.16 | 0 | 29077.7 |
| To dryer: our pulpwood, tops and limbs | 9096.41 | 7868.01 | 0 | 5235.55 | 4577.94 | 0 | 4735.19 | 0 | 3997.92 | 0 | 35511 |
| To dryer: our chip-n-saw and sawtimber, wood rule 2 only | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| To dryer: bought chips | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 60000 |
| To dryer: our chip-n-saw, wood rule 1 | 4230.19 | 4704.75 | 0 | 3331.71 | 2782.67 | 0 | 2770.38 | 0 | 2489.27 | 0 | 20309 |
| All our wood to the dryer, green tons | 13326.6 | 12572.8 | 0 | 8567.26 | 7360.62 | 0 | 7505.57 | 0 | 6487.19 | 0 | 55820 |
| Natural gas, MMBtu | 0 | 6687.68 | 94709.8 | 37377.4 | 47306.2 | 99584.8 | 49558.6 | 102835 | 59816.8 | 106085 | 603961 |
| Share of heat from our wood | 0.6895 | 0.6433 | 0 | 0.4284 | 0.3638 | 0 | 0.3625 | 0 | 0.3063 | 0 | 0.2742 |
| Share of heat from all wood | 1 | 0.9503 | 0.3036 | 0.7284 | 0.6603 | 0.2931 | 0.6522 | 0.2865 | 0.5896 | 0.2802 | 0.5689 |
| Share of heat from gas | 0 | 0.0497 | 0.6964 | 0.2716 | 0.3397 | 0.7069 | 0.3478 | 0.7135 | 0.4104 | 0.7198 | 0.4311 |
| Sold on the stump: pulpwood, tons | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sold on the stump: chip-n-saw, tons | 1316.72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1316.72 |
| Sold on the stump: sawtimber, tons | 7476.75 | 5617.19 | 0 | 3617.29 | 4129.13 | 0 | 5069.2 | 0 | 3168.16 | 0 | 29077.7 |
| Our wood waiting at the pad at the end of June, tons | 6884.4 | 6057.91 | 0 | 1901.04 | 615.681 | 0 | 603.21 | 0 | 0 | 0 |   |
| FY26 actual for comparison: 5,449 tons of bought chips and 91,898 MMBtu of gas for 10,343 dry tons (Dryer log sheet). |   |   |   |   |   |   |   |   |   |   |   |
| No allowance is made for chips lost to decay in the pile. The pad line shows why logs should be decked and chipped as needed in two-field years. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Money**

| Costs and income by year, October 2026 dollars |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cash timing follows the Finance unit cost sheet: laterals come out in the harvest year; everything else is paid in the planting year. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Budget | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | Total |
| Remove laterals and risers | Capital | 38805 | 35880 | 0 | 24180 | 20943 | 0 | 23556 | 0 | 17355 | 0 | 0 | 160719 |
| Stump grinding and site preparation | Capital | 0 | 63680 | 58880 | 0 | 39680 | 34368 | 0 | 38656 | 0 | 28480 | 0 | 263744 |
| Seedlings and planting | Capital | 0 | 16915 | 15640 | 0 | 10540 | 9129 | 0 | 10268 | 0 | 7565 | 0 | 70057 |
| Cover crop and release spray | Capital | 0 | 9452.5 | 8740 | 0 | 5890 | 5101.5 | 0 | 5738 | 0 | 4227.5 | 0 | 39149.5 |
| Reset laterals and risers | Capital | 0 | 82585 | 76360 | 0 | 51460 | 44571 | 0 | 50132 | 0 | 36935 | 0 | 342043 |
| Interplanting, if survival is poor | Operating | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Cut, chip and haul our wood to the dryer | Operating | 219889 | 207451 | 0 | 141360 | 121450 | 0 | 123842 | 0 | 107039 | 0 |   | 921030 |
| Bought chips | Operating | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 |   | 1680000 |
| Natural gas | Operating | 0 | 37451 | 530375 | 209313 | 264914 | 557675 | 277528 | 575875 | 334974 | 594075 |   | 3,382,179.66 |
| Sold: pulpwood | Income | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Sold: chip-n-saw | Income | 21067.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 21067.5 |
| Sold: sawtimber | Income | 201872 | 151664 | 0 | 97666.8 | 111486 | 0 | 136869 | 0 | 85540.4 | 0 |   | 785099 |
| Capital |   | 38805 | 208512 | 159620 | 24180 | 128513 | 93169.5 | 23556 | 104794 | 17355 | 77207.5 | 0 | 875712 |
| Operating |   | 387889 | 412902 | 698375 | 518673 | 554365 | 725675 | 569370 | 743875 | 610013 | 762075 | 0 | 5,983,209.67 |
| Total cost |   | 426694 | 621414 | 857995 | 542853 | 682878 | 818844 | 592926 | 848669 | 627368 | 839282 | 0 | 6,858,922.17 |
| Timber income |   | 222940 | 151664 | 0 | 97666.8 | 111486 | 0 | 136869 | 0 | 85540.4 | 0 | 0 | 806166 |
| Net cost |   | 203754 | 469750 | 857995 | 445186 | 571391 | 818844 | 456058 | 848669 | 541827 | 839282 | 0 | 6,052,756.08 |
| What the dryer would cost with no Hollis Branch wood and no harvest |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bought chips |   | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 | 168000 |   | 1680000 |
| Natural gas |   | 513575 | 521975 | 530375 | 539475 | 548575 | 557675 | 566775 | 575875 | 584975 | 594075 |   | 5,533,346.34 |
| Saving from the harvest schedule |   | 477821 | 220225 | -159620 | 262288 | 145183 | -93169.5 | 278717 | -104794 | 211147 | -77207.5 | 0 | 1,160,590.26 |
| The Capital and Operating labels in column B are an assumption for Finance to confirm. Type over a label and the totals follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2037 carries only the replanting of a field cut in 2036. The recommended plan has none. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not included: dryer labor and power, spraying, monitoring, staff time, removal of the Field 11 beetle spot this fall, and treated seedlings. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Green-up**

| Green-up: neighbors must be three years grown before the next clearcut |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every pair of fields less than 100 ft apart, measured from the field map file. Pairs meeting only at a corner are treated as neighbors. |   |   |   |   |   |   |   |   |   |
| Fields 28 (planted 2021) and 31 (planted 2022) are already past green-up in 2027. Fields cut in the same year never touch in the plan. |   |   |   |   |   |   |   |   |   |
| Field | Neighbor | Feet apart | Field cut | Neighbor cut | First cut | First one replanted | Second cut | Years grown at second cut | Check |
| 01 | 02 | 40 |   |   |   |   |   |   | - |
| 01 | 06 | 40 |   |   |   |   |   |   | - |
| 01 | 07 | 60 |   |   |   |   |   |   | - |
| 02 | 03 | 40 |   | 2028 |   |   |   |   | - |
| 02 | 06 | 54 |   |   |   |   |   |   | - |
| 02 | 07 | 40 |   |   |   |   |   |   | - |
| 02 | 08 | 59 |   |   |   |   |   |   | - |
| 03 | 04 | 40 | 2028 |   |   |   |   |   | - |
| 03 | 07 | 56 | 2028 |   |   |   |   |   | - |
| 03 | 08 | 40 | 2028 |   |   |   |   |   | - |
| 03 | 09 | 59 | 2028 | 2033 | 2028 | 2029 | 2033 | 4 | OK |
| 04 | 05 | 40 |   |   |   |   |   |   | - |
| 04 | 08 | 55 |   |   |   |   |   |   | - |
| 04 | 09 | 40 |   | 2033 |   |   |   |   | - |
| 04 | 10 | 62 |   |   |   |   |   |   | - |
| 05 | 09 | 53 |   | 2033 |   |   |   |   | - |
| 05 | 10 | 40 |   |   |   |   |   |   | - |
| 06 | 07 | 40 |   |   |   |   |   |   | - |
| 06 | 11 | 40 |   | 2027 |   |   |   |   | - |
| 06 | 12 | 62 |   |   |   |   |   |   | - |
| 07 | 08 | 40 |   |   |   |   |   |   | - |
| 07 | 11 | 52 |   | 2027 |   |   |   |   | - |
| 07 | 12 | 40 |   |   |   |   |   |   | - |
| 07 | 13 | 60 |   | 2028 |   |   |   |   | - |
| 08 | 09 | 40 |   | 2033 |   |   |   |   | - |
| 08 | 12 | 54 |   |   |   |   |   |   | - |
| 08 | 13 | 40 |   | 2028 |   |   |   |   | - |
| 08 | 14 | 63 |   |   |   |   |   |   | - |
| 09 | 10 | 40 | 2033 |   |   |   |   |   | - |
| 09 | 13 | 52 | 2033 | 2028 | 2028 | 2029 | 2033 | 4 | OK |
| 09 | 14 | 40 | 2033 |   |   |   |   |   | - |
| 09 | 15 | 56 | 2033 |   |   |   |   |   | - |
| 10 | 14 | 57 |   |   |   |   |   |   | - |
| 10 | 15 | 40 |   |   |   |   |   |   | - |
| 11 | 12 | 40 | 2027 |   |   |   |   |   | - |
| 12 | 13 | 40 |   | 2028 |   |   |   |   | - |
| 13 | 14 | 40 | 2028 |   |   |   |   |   | - |
| 14 | 15 | 40 |   |   |   |   |   |   | - |
| 16 | 17 | 40 |   | 2035 |   |   |   |   | - |
| 16 | 21 | 40 |   | 2030 |   |   |   |   | - |
| 16 | 22 | 65 |   |   |   |   |   |   | - |
| 17 | 18 | 40 | 2035 |   |   |   |   |   | - |
| 17 | 21 | 51 | 2035 | 2030 | 2030 | 2031 | 2035 | 4 | OK |
| 17 | 22 | 40 | 2035 |   |   |   |   |   | - |
| 17 | 23 | 64 | 2035 |   |   |   |   |   | - |
| 18 | 19 | 40 |   |   |   |   |   |   | - |
| 18 | 22 | 51 |   |   |   |   |   |   | - |
| 18 | 23 | 40 |   |   |   |   |   |   | - |
| 18 | 24 | 61 |   |   |   |   |   |   | - |
| 19 | 20 | 40 |   |   |   |   |   |   | - |
| 19 | 23 | 53 |   |   |   |   |   |   | - |
| 19 | 24 | 40 |   |   |   |   |   |   | - |
| 19 | 25 | 61 |   |   |   |   |   |   | - |
| 20 | 24 | 53 |   |   |   |   |   |   | - |
| 20 | 25 | 40 |   |   |   |   |   |   | - |
| 21 | 22 | 40 | 2030 |   |   |   |   |   | - |

… (23 more rows in the original file)

… (2 more sheets in the original file: Dryer log, Comparison)

## Hollis\_Branch\_Management\_Plan\_2027-2036.docx

[Open the file](output/Hollis_Branch_Management_Plan_2027-2036.docx) · Word document, 738 KB

Flint Headwaters Regional Water Authority. For the Resource Committee, November 18, 2026, and for EPD under permit GAJ020587, Condition C.2. Dated November 6, 2026.

##### What the committee is asked to approve

Hollis Branch cleans our reclaimed water by spraying it on pine trees, which take up the nitrogen. Old trees take up less than half as much as young ones. We recommend cutting and replanting **eight of the 34 fields, 412 acres,** over ten years. The site can then take the forecast flow in every year of the plan with the 5% margin the permit requires, but with very little to spare. Please approve:

1.  **The harvest schedule below.** It saves about \$1.16 million over ten years compared with no harvest, mostly in natural gas.

2.  **Replanting and pipe work of \$875,700 over ten years,** with \$38,800 in 2027 and \$208,500 in 2028.

3.  **A check every December.** Staff may hold or swap the next harvest if the permit margin would be missed, and will report to you when they do.

4.  **A study of removing nitrogen from the digester return water,** with options and costs back to you by November 2027. This water raised the nitrogen we spray by a fifth in October 2025. If nitrogen rises another 0.1 mg/L, this schedule misses the permit margin in some years. At 0.3 mg/L more, no harvest schedule we tested that includes Field 11 can meet it.

|                          | **2027**  | **2028**  | **2029** | **2030** | **2031** | **2032** | **2033** | **2034** | **2035** | **2036** |
|--------------------------|-----------|-----------|----------|----------|----------|----------|----------|----------|----------|----------|
| Fields cut               | 11 and 30 | 03 and 13 | none     | 21       | 26       | none     | 09       | none     | 17       | none     |
| Acres                    | 99.5      | 92.0      | 0        | 62.0     | 53.7     | 0        | 60.4     | 0        | 44.5     | 0        |
| Capacity as % of flow    | 111.0     | 105.4     | 108.0    | 105.4    | 105.7    | 107.5    | 105.2    | 107.0    | 105.5    | 106.3    |
| Dryer heat from our wood | 69%       | 64%       | 0%       | 43%      | 36%      | 0%       | 36%      | 0%       | 31%      | 0%       |

The permit needs 105% every year. All costs are in October 2026 dollars.

**One job should not wait for the vote.** Field 11 has an active southern pine beetle attack. Staff should cut out the infested trees this month. It counts as maintenance under the permit and needs only a phone call to EPD (Section 5).

**What had to give.** The oldest stands do not go first. The dryer does not run on our wood alone. Logging moves from fall to spring. Fields 02 and 07 stay standing because of an eagle nest. Section 1 gives the reasons.

#### 1. What gave, and why

| **What was asked**                                         | **What this plan does**                                                                                                                     | **Why**                                                                                                                                                                                                        |
|------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Cut the oldest stands first                                | Cuts the stands where a harvest gains the most water capacity. Three of the oldest (03, 09, 11) are among them.                             | Cutting one field a year, oldest first, drops the site below the permit margin from 2031 to 2036. Several of the oldest fields sit on tight clay that takes the same water whether the trees are young or old. |
| Send every ton to the dryer and be off natural gas by 2029 | Sends all pulpwood, tops and limbs, and nearly all the chip-n-saw. Sells the sawtimber. Our wood supplies 27% of dryer heat over ten years. | All-wood from our own land takes about 100 acres a year. That breaks the permit margin by 2029. Sawtimber earns \$27 a ton sold and saves \$22 burned. Section 6 shows another way off gas.                    |
| Show that the site can take the flow every year            | Met, 2027 to 2036. The tightest year is 2033, at 105.2%.                                                                                    | Section 3 has the calculation.                                                                                                                                                                                 |
| Log August to December and replant the same winter         | Keeps the same-winter replant. Moves logging to spring, done by June 30.                                                                    | The fall cuts of 2017 and 2018 lost half their seedlings, and the signs point to bark-feeding weevils, not drought (Section 4).                                                                                |
| Take \$1.50 a ton off and leave tops in the field          | Declined.                                                                                                                                   | The permit credit for nitrogen holds only if the whole tree leaves. It would also cost about \$350,000 in fuel over ten years, net of the discount.                                                            |
| Keep the SFI certificate                                   | Met. No two neighboring fields are open at once. The average clearcut is 52 acres.                                                          | The auditor can read the order of harvest from the map in Section 2.                                                                                                                                           |

#### 2. The harvest schedule

Table 1. Fields to cut, 2027 to 2036

| **Year cut** | **Field** | **Acres** | **Age** | **Water limit before, in/yr** | **Water limit at age 6, in/yr** | **Stem wood, tons** | **Whole tree, tons** | **Why this field, why this year**                             |
|--------------|-----------|-----------|---------|-------------------------------|---------------------------------|---------------------|----------------------|---------------------------------------------------------------|
| 2027         | 11        | 51.3      | 41      | 69                            | 69                              | 9,511               | 12,174               | Beetles. It goes in 2027, when there is room to lose a field. |
| 2027         | 30        | 48.2      | 34      | 91                            | 115                             | 7,770               | 9,946                | Fast soil. Best truck access, so it can start in March.       |
| 2028         | 03        | 48.3      | 40      | 76                            | 115                             | 7,522               | 9,628                | Most to gain of any field we can cut today: 39 inches a year. |
| 2028         | 13        | 43.7      | 31      | 109                           | 115                             | 6,689               | 8,562                | Fast soil. With 03 it makes one 92-acre season.               |
| 2030         | 21        | 62.0      | 35      | 91                            | 115                             | 9,519               | 12,185               | Fast soil, largest field, best sawlogs.                       |
| 2031         | 26        | 53.7      | 39      | 76                            | 115                             | 8,976               | 11,490               | Fast soil. Waits for 30 to grow up.                           |
| 2033         | 09        | 60.4      | 43      | 76                            | 104                             | 9,824               | 12,575               | Largest old field clear of the nest.                          |
| 2035         | 17        | 44.5      | 37      | 76                            | 115                             | 7,543               | 9,655                | Fast soil. Waits for 21 to grow up.                           |
| **Total**    | **8**     | **412.1** |         |                               |                                 | **67,355**          | **86,214**           |                                                               |

Each field is replanted by the end of February after it is cut. No field is cut in 2029, 2032, 2034 or 2036, because capacity needs those years to recover. Appendix A gives a decision for all 34 fields.

##### The rules the schedule follows

- Capacity is at least 105% of forecast flow in every year (permit B.4).

- One crew and one move-in a year. Whole fields only, 35 to 115 acres.

- A field is not cut until its neighbors are three years grown. This follows the SFI green-up rule of three years or five feet. Fields that meet only at a corner count as neighbors.

- Fields 02 and 07 are left alone for the eagle nest.

- Field 11 goes in 2027.

We ran an optimization search over all fields and years under these rules. Among schedules that do not leave a deeper hole by 2040, this one is within 0.2 points of the widest margin we found. It also keeps the first season under 100 acres, so the logger has a fair chance to finish by June 30. A heavier one with ten fields and 507 acres would save about \$268,000 more. It holds 105% through 2040, but it has nothing to spare in 2029 and 2033 and few open years to absorb a setback. It is scenario 5 in the workbook.

Figure 1. Order of harvest. Field lines from drawing LA-101, rev. 6

(picture)

#### 3. How much water the site can take

##### Why the trees now matter more

Until September 2025 the water we sprayed carried about 18.2 mg/L of nitrogen. At that level the soil set the limit on every field and the age of the trees made no difference. On October 1, 2025, digester centrate began returning to the head of the plant. The latest 12-month average is **21.8 mg/L**. At this level nitrogen, not soil, sets the limit on 15 of the 34 fields in 2027 before any harvest, nearly all of them older stands on good soil. Any earlier calculation at 18 mg/L no longer applies.

The schedule follows from this. A harvest takes a field to zero for a year and it recovers over the next three or four. On fast soil it comes back far better than before: Field 03 goes from 76 inches a year to 115. On tight clay, such as Fields 06, 24 and 32, it comes back the same.

Table 2. Site capacity under permit Condition B, million gallons a day (MGD)

| **Year** | **Fields at zero** | **Capacity** | **Forecast flow** | **Required (105%)** | **Room to spare** | **Capacity / flow** |
|----------|--------------------|--------------|-------------------|---------------------|-------------------|---------------------|
| 2027     | 11 and 30          | 11.01        | 9.92              | 10.42               | +0.59             | 111.0%              |
| 2028     | 03 and 13          | 10.56        | 10.02             | 10.52               | +0.04             | 105.4%              |
| 2029     | none               | 10.93        | 10.12             | 10.63               | +0.31             | 108.0%              |
| 2030     | 21                 | 10.78        | 10.23             | 10.74               | +0.04             | 105.4%              |
| 2031     | 26                 | 10.94        | 10.35             | 10.87               | +0.07             | 105.7%              |
| 2032     | none               | 11.24        | 10.45             | 10.97               | +0.27             | 107.5%              |
| 2033     | 09                 | 11.10        | 10.55             | 11.08               | +0.03             | 105.2%              |
| 2034     | none               | 11.39        | 10.65             | 11.18               | +0.21             | 107.0%              |
| 2035     | 17                 | 11.34        | 10.75             | 11.29               | +0.06             | 105.5%              |
| 2036     | none               | 11.53        | 10.85             | 11.39               | +0.14             | 106.3%              |
| 2037     | not planned        | 11.58        | 10.93             | 11.48               | +0.10             | 105.9%              |
| 2038     | not planned        | 11.66        | 11.00             | 11.55               | +0.11             | 106.0%              |
| 2039     | not planned        | 11.69        | 11.06             | 11.61               | +0.08             | 105.7%              |
| 2040     | not planned        | 11.63        | 11.12             | 11.68               | -0.05             | 104.6%              |

Figure 2. Capacity against the permit requirement under four schedules

(picture)

With no harvest at all, the site falls below the requirement in 2033 as the trees age. With two of the oldest fields a year, enough to run the dryer, it falls below in 2029 and is under the flow itself in 2031.

##### How thin the margin is

In 2033 the spare room is 0.025 MGD, about a quarter of one percent of the flow. Small changes matter:

Table 3. What would push this plan below 105% by 2036

| **If this happens**                                               | **Lowest year through 2036** | **Years below 105%**         |
|-------------------------------------------------------------------|------------------------------|------------------------------|
| Nitrogen stays at the 21.9 mg/L averaged over the last six months | 104.8% in 2033               | 2028, 2030 and 2033          |
| Nitrogen rises to 22.5 mg/L                                       | 102.1% in 2033               | Every year from 2028 to 2036 |
| Half the seedlings die in each replanted field                    | 102.0% in 2030               | 2030, 2031, 2033, 2035, 2036 |
| Each field is planted a year late                                 | 101.2% in 2031               | Every year from 2028 to 2036 |
| Wetland Cell 9 does not open in 2032 (0.4 MGD)                    | 101.4% in 2033               | Every year from 2032 to 2036 |
| Field 32 can take only half its permit rate                       | 104.0% in 2033               | 2028, 2030, 2031, 2033, 2035 |
| Nitrogen comes down to 20 mg/L                                    | 111.7% in 2035               | None                         |

The first row is likely. Above about 22 mg/L we found no harvest schedule that includes Field 11 and leaves the nest alone and still meets the permit in every year. **The trees cannot absorb more nitrogen than this, so the treatment study is part of the plan and not an extra.** More reuse contracts would also help: 0.1 MGD sent elsewhere adds about one percentage point.

##### After 2036

With no further harvest, capacity stays above 105% through 2039 and is 0.05 MGD short in 2040. Nitrogen at 21.7 mg/L would close that gap. The next plan will have almost no room to take fields out of service unless nitrogen comes down or flow goes elsewhere.

#### 4. How each field is harvested and replanted

Table 4. The working year for a harvest

| **When**                                                 | **What**                                                                                                                                                                            | **Who**      |
|----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| Week after the vote (2026); by December 1 in later years | Book the logger for spring. Order seedlings for the winter after harvest.                                                                                                           | Kwame        |
| January 1                                                | Stop spraying the field. It counts as zero for the whole year once harvest begins, so an early stop costs no permit credit and lets the ground dry.                                 | Brian        |
| January and February                                     | Pull laterals and risers.                                                                                                                                                           | Brian        |
| By January 29                                            | Written notice to EPD, at least 30 days before harvest starts (permit C.3).                                                                                                         | Cynthia      |
| March 1 (two fields) or April 1 (one field)              | Start harvest. Work when the road is dry. Keep out of the stream buffers except at marked crossings.                                                                                | Kwame        |
| **June 30**                                              | **All trees down.** If the second field has not been started by June 1, leave it standing and it keeps its capacity for the year. Field 11 is the exception: it comes down in 2027. | Kwame        |
| July to December                                         | Finish hauling tops. Grind stumps. Drill the cover crop in October.                                                                                                                 | Brian        |
| January to end of February                               | Plant 605 loblolly seedlings an acre. **The last day of February is a permit deadline** (B.3). Then reset laterals and spray at the age-0 depth.                                    | Kwame, Brian |
| November after planting                                  | Count survival. Below 450 trees an acre, interplant that winter.                                                                                                                    | Kwame        |

##### Why spring and not fall

In 2017 and 2018 we finished cutting in November and planted that winter. By June half the seedlings were dead, many with bark chewed off in patches near the ground. That is the mark of reproduction weevils (pales and pitch-eating weevils). They breed in fresh pine stumps and then feed on new seedlings. The usual rule in the South is to wait a full year before planting any ground cut after mid-summer. We cannot wait, because a missed February leaves the field at zero for a second year. Cutting by June 30 gives the weevils time to move on before we plant.

Spring costs us little in ground conditions. Normal rain from April through June is 11.5 inches, the same as August through October, and evaporation is higher. Anything felled after June 30 should be planted with insecticide-treated seedlings.

The 2027 season is 99.5 acres, starting March 1. At the logger's usual pace of about 23 acres a month it would end around July 10. He needs to confirm he can finish by June 30. **Start in Field 30,** on the better-drained soil with the best road. **Move to Field 11 by mid-April.** If the beetles have spread by March, go to Field 11 first.

##### The whole tree leaves the field

The tops, limbs and foliage hold about 45% of the nitrogen above ground. Left behind, it returns to the soil in two or three years and was never removed. EPD accepted our uptake values on the basis that everything goes. The sawtimber sale contract must therefore let our chipping contractor take the tops.

##### How the nitrogen credit is kept up (permit C.2)

Four things protect it: whole-tree removal, a cover crop in the first year, planting by the end of February, and at least 450 living trees an acre after the first season. Where survival falls short we will report half the table value for ages 1 and 2, as the uptake study measured.

##### The eagle nest

Kwame found an occupied bald eagle nest in Field 07 on February 17 and two chicks on April 28. The nest is also 229 feet from Field 02. Federal guidelines advise no clearcutting within 330 feet at any time, and no logging within 660 feet in the nesting season, which we take as October 1 to May 15. We split no fields, so both stay standing. In season, keep crews, saws and log trucks out of the 660-foot ring, and haul Field 03 east and Field 11 along the south side. Fields 01 and 06 touch the ring at a corner; neither is cut in this plan.

#### 5. Field 11: beetles, now

On September 29 Kwame found about 55 trees under attack over an acre and a half at the south end of Field 11. Crossing S-shaped galleries and fresh pitch blobs mean southern pine beetle. The spot is moving northeast, into one of the two most crowded old stands on the site. It has never been thinned. A spot like this can kill many acres in one summer.

- **This week:** walk the spot again, mark its edge, and ask the Georgia Forestry Commission to confirm the beetle.

- **This month:** cut the green and fading trees that have pitch blobs, plus a strip of healthy trees about 50 to 100 feet wide along the northeast side. Bare trees have already lost their beetles and can wait.

- **Haul the wood to the dryer and chip it at once.** Do not leave it on the ground or at the pad.

- **Keep the opening under 5.1 acres.** Below 10% of the field it is maintenance and needs only a phone call to EPD (permit C.4). Stay out of the stream buffer.

- **Every month until the field is cut:** walk 11, its neighbors 06, 07 and 12, and Field 32, which is also crowded. From October 1 to May 15 check Field 07 from the road.

At three acres the job is about 700 tons, or \$12,000 at the contractor's rate before any move-in charge. It is a 2026 cost and is not in Section 7. Cutting the whole field in 2027 gains no water capacity. It is there because 2027 is the year with the most room for it. If the beetles took Field 11 in 2028 or 2030, the site would fall below 105% that year.

#### 6. Wood for the dryer

Figure 3. What heats the dryer each year

(picture)

Table 5. Dryer fuel by year

|                               | **2027** | **2028** | **2029** | **2030** | **2031** | **2032** | **2033** | **2034** | **2035** | **2036** | **Total** |
|-------------------------------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|-----------|
| Fuel needed, as tons of chips | 19,327   | 19,545   | 19,763   | 19,999   | 20,235   | 20,471   | 20,707   | 20,943   | 21,179   | 21,415   | 203,583   |
| Our wood, tons                | 13,327   | 12,573   | 0        | 8,567    | 7,361    | 0        | 7,506    | 0        | 6,487    | 0        | 55,820    |
| Bought chips, tons            | 6,000    | 6,000    | 6,000    | 6,000    | 6,000    | 6,000    | 6,000    | 6,000    | 6,000    | 6,000    | 60,000    |
| Natural gas, MMBtu            | 0        | 6,688    | 94,710   | 37,377   | 47,306   | 99,585   | 49,559   | 102,835  | 59,817   | 106,085  | 603,961   |
| Sawtimber sold, tons          | 7,477    | 5,617    | 0        | 3,617    | 4,129    | 0        | 5,069    | 0        | 3,168    | 0        | 29,078    |

**The rule for each ton.** Pulpwood, tops and limbs go to the dryer. Bought chips come next, up to the 6,000-ton contract limit. Chip-n-saw goes to the dryer where it replaces gas: it saves \$22 a ton there and earns \$16 sold. Sawtimber is sold, because it earns \$27. The contractor should deck logs at the pad and chip them as needed. About 6,900 tons will be waiting at the end of June 2027.

##### Getting off natural gas

Our land cannot do it alone. The dryer needs about 19,800 tons in 2029. Even with every acre cut at its best age and every stick burned, the site would grow about 11,400 tons a year. Burning our sawtimber as well would lift our share from 27% to 41% and cost \$235,000 more than selling it.

**Bought wood could.** Chips at \$28 a ton give heat that costs \$38.50 as gas. Replacing all the gas in this plan would take about 88,000 more tons over ten years and save roughly \$925,000 at today's prices. The furnace can carry the full load. We suggest Marvin ask for quotes on a second chip contract of 13,000 to 15,000 tons a year for the years without a harvest. Keep the gas burner as backup: chip supply failed in February 2025 and January 2026.

#### 7. Costs and income

Table 6. Costs and income by year, thousands of October 2026 dollars

|                         | **2027** | **2028** | **2029**  | **2030** | **2031** | **2032** | **2033** | **2034**  | **2035** | **2036** | **Total** |
|-------------------------|----------|----------|-----------|----------|----------|----------|----------|-----------|----------|----------|-----------|
| Pull laterals           | 39       | 36       | 0         | 24       | 21       | 0        | 24       | 0         | 17       | 0        | 161       |
| Site preparation        | 0        | 64       | 59        | 0        | 40       | 34       | 0        | 39        | 0        | 28       | 264       |
| Planting and cover crop | 0        | 26       | 24        | 0        | 16       | 14       | 0        | 16        | 0        | 12       | 109       |
| Reset laterals          | 0        | 83       | 76        | 0        | 51       | 45       | 0        | 50        | 0        | 37       | 342       |
| **Capital**             | **39**   | **209**  | **160**   | **24**   | **129**  | **93**   | **24**   | **105**   | **17**   | **77**   | **876**   |
| Chip and haul our wood  | 220      | 207      | 0         | 141      | 121      | 0        | 124      | 0         | 107      | 0        | 921       |
| Bought chips            | 168      | 168      | 168       | 168      | 168      | 168      | 168      | 168       | 168      | 168      | 1,680     |
| Natural gas             | 0        | 37       | 530       | 209      | 265      | 558      | 278      | 576       | 335      | 594      | 3,382     |
| **Operating**           | **388**  | **413**  | **698**   | **519**  | **554**  | **726**  | **569**  | **744**   | **610**  | **762**  | **5,983** |
| Timber income           | 223      | 152      | 0         | 98       | 111      | 0        | 137      | 0         | 86       | 0        | 806       |
| **Net cost**            | **204**  | **470**  | **858**   | **445**  | **571**  | **819**  | **456**  | **849**   | **542**  | **839**  | **6,053** |
| Cost with no harvest    | 682      | 690      | 698       | 707      | 717      | 726      | 735      | 744       | 753      | 762      | 7,213     |
| **Saving**              | **478**  | **220**  | **(160)** | **262**  | **145**  | **(93)** | **279**  | **(105)** | **211**  | **(77)** | **1,161** |

Pulling laterals is paid in the harvest year and all replanting work the year after, as Finance asked. Every replanting bill falls inside the plan, because nothing is cut in 2036. The capital and operating split is an assumption for Leticia to confirm. "Cost with no harvest" is the dryer fuel bill with 6,000 tons of bought chips and the rest gas.

**Not in the table.** Allow \$62,000 to interplant all eight fields if survival fails, at \$150 an acre. Allow about \$16,500 for treated seedlings on every field, at an assumed \$40 an acre. The beetle work in Section 5 and the nitrogen study are also outside it. The tonnage carries the cruise error of about 9% either way.

#### 8. What we watch, and what would change our course

Each December, Cynthia and Kwame put the latest 12 months of nitrogen and the current flow forecast into the workbook. **The next harvest goes ahead only if it meets 105% in the year of the cut and the three years after, counting no later harvests.** If the site is projected below 105%, the permit requires us to tell EPD before the year begins and to start no further harvest until capacity is restored (B.4). The 2027 harvest passes this test even at 22.5 mg/L.

Table 7. Signals and responses

| **What we watch**                                | **Change course when**                                     | **What we do**                                                                                                                                                                                     | **Who**        |
|--------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| Nitrogen in the water, 12-month average, monthly | Above 21.85 mg/L                                           | Rerun the workbook. If 2028 falls short, hold Field 13. At 21.9 mg/L that protects 2028 through 2032, but leaves 2033 and after lower, so it only buys time. Bring treatment or diversion forward. | Cynthia        |
|                                                  | Above about 22 mg/L                                        | No harvest schedule is enough through 2036. Tell EPD and bring the committee a treatment or diversion decision.                                                                                    | Cynthia, Linda |
|                                                  | Below 21 mg/L                                              | Add harvests. This is when the dryer can have more of our wood.                                                                                                                                    | Kwame          |
| Flow to Hollis Branch                            | 0.02 MGD above forecast in a tight year (2028, 2030, 2033) | Rerun the workbook. Look for reuse contracts first.                                                                                                                                                | Yuki           |
| Wetland Cell 9                                   | Not certain to open by January 2032, as judged in mid-2031 | Hold Field 09 in 2033 and find 0.4 MGD of other outlets.                                                                                                                                           | Yuki           |
| Seedling survival, each November                 | Below 450 an acre                                          | Interplant that winter. Report half uptake for ages 1 and 2.                                                                                                                                       | Kwame          |
| Beetles, monthly from March to October           | Fading trees or fresh pitch blobs                          | Cut out the spot within two weeks if under 10% of the field. If larger, it is a harvest: swap it for the next field on the list.                                                                   | Kwame          |
| Logger progress                                  | Behind on June 1                                           | Do not start the second field. Use treated seedlings on ground felled after June 30.                                                                                                               | Kwame          |
| Nest, each December to May                       | A nest moves or a new one appears                          | Move the rings with it and rerun the schedule. If the nest is abandoned, ask the agencies when 02 and 07 can return.                                                                               | Kwame, Kelly   |
| Monitoring wells, quarterly                      | Nitrate above 8 mg/L two quarters in a row                 | Cut loading on the fields that drain to the well and report in 30 days (permit F.2).                                                                                                               | Cynthia        |
| Natural gas price                                | Above \$6.30 per MMBtu                                     | Sawtimber is worth more in the dryer than sold.                                                                                                                                                    | Marvin         |
|                                                  | Below \$4.70 per MMBtu                                     | Sell the chip-n-saw as well.                                                                                                                                                                       | Marvin         |
| Permit renewal, June 30, 2029                    | Any change to Condition B                                  | Rebuild the schedule from 2030 on.                                                                                                                                                                 | Cynthia        |

##### The first 120 days

The names here and in the tables above are suggestions for Linda to confirm.

| **By**             | **What**                                                                                                                            | **Who**        |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------|----------------|
| Week of November 9 | Beetle work in Field 11 starts. Phone EPD and the Georgia Forestry Commission.                                                      | Kwame, Cynthia |
| November 18        | Committee vote.                                                                                                                     | Linda          |
| November 25        | Logger booked for March 1, with June 30 finish in writing. Treated seedlings priced and 60,000 seedlings reserved for January 2028. | Kwame          |
| December 15        | U.S. Fish and Wildlife Service and Georgia DNR asked to confirm the nest distances and dates. First December check run.             | Kelly, Cynthia |
| January 1          | Spraying stops in Fields 11 and 30. Field 32 laterals 4 to 7 fixed and back in service.                                             | Brian          |
| January 29         | Plan filed with EPD (deadline). Written notice for Fields 11 and 30.                                                                | Cynthia        |
| March 1            | Harvest starts in Field 30.                                                                                                         | Kwame          |
| March 9 to 11      | SFI audit. Field 30 will be under harvest, so tell the auditor beforehand.                                                          | Kelly          |

#### 9. What we assumed

| **Assumption**                                                                                                                               | **Why it matters**                                                                       | **Who confirms**                    |
|----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|-------------------------------------|
| The logger can start March 1 and fell about 25 acres a month.                                                                                | His usual pace, 115 acres over August to December, is about 23.                          | Kwame                               |
| The nest distances and dates in Section 4 are those of the federal bald eagle guidelines. We had no copy in hand.                            | They decide that Fields 02 and 07 stay.                                                  | Kelly                               |
| The SFI standard asks for an average clearcut of 120 acres or less, and neighbors three years old or five feet tall. We had no copy in hand. | It sets the spacing of every harvest.                                                    | Kelly                               |
| The 2017 and 2018 losses were weevils. This rests on Brian's description.                                                                    | It moves logging to spring.                                                              | Kwame, with the Forestry Commission |
| Every field can take its full permit rate. In January, four laterals were off in Field 32 and Field 06 ponds in one corner.                  | Field 32 at half rate puts 2028 below 105%.                                              | Brian                               |
| Stands grow by the 2025 yield table, and a spring harvest is counted at the full age for that year.                                          | It slightly overstates tons. It does not affect water capacity.                          | Kwame                               |
| Chips keep their heat in the pile, and the pad can hold 6,900 tons of logs and chips.                                                        | Losses would mean more gas.                                                              | Marvin                              |
| The sawtimber buyer will take logs while our contractor chips the tops from the same trees at \$16.50 a ton.                                 | Whole-tree removal depends on it.                                                        | Kwame                               |
| The uptake value for trees 36 and older rests on one plot.                                                                                   | It carries the case for replanting. A second plot this winter would be money well spent. | Cynthia                             |
| We had no monitoring well results.                                                                                                           | If a well is already near 8 mg/L, the fields that drain to it come first.                | Cynthia                             |

#### Appendix A. A decision for every field

| **Field** | **Acres** | **Soil** | **Planted** | **Age in 2027** | **Limit in 2027, in** | **Soil limit, in** | **Cut**  | **Why, and what to know**                                                                                                                                            |
|-----------|-----------|----------|-------------|-----------------|-----------------------|--------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01        | 47.1      | Cecil    | 1987        | 40              | 76                    | 92                 | No       | A corner is inside the 660 ft nest zone. First in line for the next plan. "Some vines" (Sept 30).                                                                    |
| 02        | 54.4      | Pacolet  | 1987        | 40              | 76                    | 104                | No       | Eagle nest is 229 ft from this field; 0.8 ac lies within 330 ft and 8.3 ac within 660 ft.                                                                            |
| 03        | 48.3      | Madison  | 1988        | 39              | 76                    | 115                | **2028** | Best gain on the site: 76 in a year now, 115 in once regrown. Haul east, away from the nest.                                                                         |

… (the rest is in the original file)
