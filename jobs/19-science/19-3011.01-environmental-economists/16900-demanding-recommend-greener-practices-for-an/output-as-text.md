# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kekionga\_package\_workbook.xlsx

[Open the file](output/Kekionga_package_workbook.xlsx) · Excel workbook, 173 KB

**Sheet: Start**

| Kekionga Linen: green loan package, working file |   |   |   |
|---|---|---|---|
| Behind the WECC memo of November 4, 2026. Change a yellow cell on Inputs and everything else moves. |   |   |   |
| The answer, live |   |   |   |
| Project cost | 222600 |   | Load cells, SC-9, dryer sensors, TD-90 |
| Loan | 200000 |   | 6.50%, 84 payments |
| Kekionga cash at closing | 22600 |   |   |
| Net savings a year | 55665.7 |   | Against the FY2026 books |
| Debt service coverage | 1.261 |   | Needs 1.25x |
| Coverage test | PASS |   |   |
| Emissions cut | 0.2194 |   | Needs 20% |
| Emissions test | PASS |   |   |
| Water cut | 0.0917 |   | Leak left out |
| Oil and grease at the outfall, heaviest day | 60.8816 | mg/L | Limit 100 |
| Permit check | PASS |   |   |
| What is on each sheet |   |   |   |
| Inputs | Every rate, price, guarantee and program rule. On/off switch for each practice at the top. |   |   |
| Package | Seven practices: cost, dollars, water, gas, power, emissions, rebate. One total. |   |   |
| Loan | Loan size, payment, coverage, guide tests, and how much can go wrong first. |   |   |
| Sean's list | Each item as quoted and as it would really perform. |   |   |
| Discharge | Oil, grease and zinc at Outfall 001 for eleven kinds of day. Surcharge. Pounds removed. |   |   |
| Water | How the leak was found and sized, the clean baseline, the value of a thousand gallons. |   |   |
| Loads | Load weights by shift, water and gas per load, checks against the meters. |   |   |
| Heat | Heat recovery, the vendor claim corrected, and the ceiling check. |   |   |
| Timeline | Dates, dependencies, the towel bridge, quote expiries. |   |   |
| Memo numbers | Every calculated number in the memo, linked to its cell. |   |   |
| D\_ sheets | Source data, copied as received. |   |   |
| Read before changing things |   |   |   |
| Yellow cell, blue type: an input. Black: a formula. Do not type over black. |   |   |   |
| Switch a practice off on Inputs and the loan, coverage and emissions tests recalculate. Heat recovery falls or rises with the load change because they share the same water. |   |   |   |
| The loan resizes to 90% of project cost, rounded down to the thousand, and stops at the cap. |   |   |   |
| Surcharge effects assume BOD and TSS stay above 250 mg/L, which holds in every case here. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells with blue type are the ones to change. Everything else in the workbook is a formula or source data. |   |   |   |
| Switches (1 = in the package, 0 = out) |   |   |   |
| Towel rule and towel-day sampling | 1 |   | Level towels over five days, cap loads, sample on days with towels. Not optional while towels are washed here. |
| Fix softener B | 1 |   |   |
| Three slings on both shifts, with load cells | 1 |   |   |
| Swap the detergent | 1 |   |   |
| Treat the shop towel drains | 1 |   |   |
| Which treatment unit: 9 or 22 | 9 | SC- | 9 = SC-9 (needs towels levelled). 22 = SC-22. |
| Dryer moisture sensors | 1 |   |   |
| Drain heat recovery | 1 |   |   |
| Rates |   |   |   |
| Water, over 150 kgal a month | 3.96 | per kgal | Rates sheet. Every month is far past 150 kgal, so a gallon saved is saved at this rate. |
| Sewer volume | 9.42 | per kgal | Rates sheet |
| Strength surcharge, BOD | 0.42 | per lb over 250 mg/L | Rates sheet |
| Strength surcharge, TSS | 0.36 | per lb over 250 mg/L | Rates sheet |
| Surcharge threshold | 250 | mg/L | Rates sheet |
| Surcharge factor | 0.0083 | lb per kgal per mg/L | Rates sheet |
| Natural gas, delivered | 0.74 | per therm | Rates sheet. The \$318 monthly customer charge does not move. |
| Electricity, energy | 0.0485 | per kWh | Rates sheet |
| Electricity, riders | 0.0212 | per kWh | Rates sheet |
| Solar sent to the grid, credit | 0.043 | per kWh | Rates sheet |
| BuildPro HD detergent | 1.64 | per lb | Plant data, Chemicals |
| BuildPro AE detergent (no NPE) | 1.87 | per lb | Supplier rep, Aug 12 |
| Shop towels washed in Toledo, round trip | 0.34 | per lb | Site visit notes |
| Prices |   |   |   |
| Softener B rebuild, with plumber | 1850 |   | Site visit notes. Paid by Kekionga now, outside the loan. |
| Load cells, both sling rails, readout at each washer | 14600 |   | Marvin's price from last year. Needs refreshing. |
| SC-9 installed | 66000 |   | Hoosier Clarifier H-26-163 |
| SC-9 running cost | 17800 | per year | Chemicals, 8,000 kWh, operator hour a day, sludge hauling |
| SC-22 installed | 118000 |   | Hoosier Clarifier H-26-163 |
| SC-22 running cost | 21500 | per year |   |
| Dryer sensors, five dryers | 24000 |   | Allen County Laundry Equipment 8834 |
| TD-90 heat exchanger installed | 118000 |   | Thermadrain 26-0748 |
| TD-90 running cost | 2600 | per year | 11,000 kWh and brushes |
| Performance |   |   |   |
| Dryer gas saved by sensors | 0.12 | of dryer gas | Maker guarantee |
| Share of drain heat the TD-90 delivers | 0.55 |   | Thermadrain guarantee |
| TD-90 electricity | 11000 | kWh per year |   |
| SC-9 or SC-22 electricity | 8000 | kWh per year |   |
| SC-9 daily capacity | 9 | kgal per day |   |
| SC-22 daily capacity | 22 | kgal per day |   |
| Treatment removal: oil and grease | 0.9 |   | Hoosier guarantee |
| Treatment removal: zinc | 0.9 |   |   |
| Treatment removal: BOD | 0.35 |   |   |
| Treatment removal: TSS | 0.85 |   |   |
| Sludge cake | 60 | tons per year | Hoosier estimate |
| Measured at the plant |   |   |   |
| Incoming city water | 55 | F | Site visit notes, gauge and Marvin |
| Drain pit water, flow-weighted, Sep 22 to 24 | 98.5 | F | Thermadrain logger, via Benjamin. Not in their quote. |
| Water heater efficiency, meter to washers | 0.74 |   | August contractor test |
| Hottest water the heater must make | 165 | F | Assumed from the hottest bath (T-02 break baths) |
| Day the softener leak starts in the meter record | 2026-05-18 |   | Read off the daily meter: Monday May 18 is the first high day |
| Last day of FY2026 | 2026-09-30 |   |   |
| Shop towel loads allowed per day, package | 9 | loads | Fits under 9,000 gallons at 935 gallons a load |
| Shop towel loads allowed per day, before treatment runs | 3 | loads | Our number. See Discharge for why. |
| Oil and grease limit | 100 | mg/L | Permit Part 2, daily maximum |
| Zinc limit | 2.61 | mg/L | Permit Part 2, daily maximum |
| Loan program guide v3.2 |   |   |   |
| Maximum loan | 300000 |   | Section 2 |

… (32 more rows in the original file)

**Sheet: Package**

| The package, practice by practice |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dollars are against the FY2026 books. Water and emissions are against FY2026 with the softener leak taken out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Practice | One-time cost | In the loan project | Saves, \$ a year | Added cost, \$ a year | Net, \$ a year | Water, kgal | Gas, therms | Power, kWh (minus = more) | CO2e, metric tons | NIPSCO rebate | Simple payback, years | What it does to water, air and waste |
| 1 | Towel rule: level over five days, refuse wet bags, sample on towel days | 0 | 0 | 0 | 5002.14 | -5002.14 | 0 | 0 | 0 | 0 | 0 | none | No payback. Stops over-limit days. The surcharge goes up because the City will finally be billing on water that includes towels. |
| 2 | Fix softener B | 1850 | 0 | 14345.2 | 0 | 14345.2 | 0 | 0 | 0 | 0 | 0 | 0.129 | The leak is in the FY2026 books. It does not count toward the water test because it is abnormal. |
| 3 | Three slings on both shifts, load cells on the rails | 14600 | 14600 | 31624.2 | 0 | 31624.2 | 1857.01 | 13239.9 | 0 | 70.2507 | 0 | 0.4617 | Less water and less hot water. Same linen, same formula. |
| 4 | Swap BuildPro HD for BuildPro AE | 0 | 0 | 0 | 6716 | -6716 | 0 | 0 | 0 | 0 | 0 | none | No payback. Takes NPE out of the drain at the source. |
| 5 | Treat the shop towel drains | 66000 | 66000 | 0 | 17800 | -17800 | 0 | 0 | -8000 | -3.36 | 0 | none | No payback. Permit compliance. Moves oil, grease, solids and zinc from the sewer to about 60 tons a year of sludge. |
| 6 | Moisture sensors on five dryers | 24000 | 24000 | 5097.12 | 0 | 5097.12 | 0 | 6888 | 0 | 36.5477 | 6199.2 | 4.7085 | Less gas burned. Nothing moves elsewhere. |
| 7 | Drain heat recovery, TD-90 | 118000 | 118000 | 36717.4 | 2600 | 34117.4 | 0 | 49618.1 | -11000 | 258.653 | 44656.2 | 3.4586 | Less gas, cooler drain water, slightly more power. |
|   | Package | 224450 | 222600 | 87783.9 | 32118.1 | 55665.7 | 1857.01 | 69745.9 | -19000 | 362.092 | 50855.4 | 4.0321 |   |
| Against the baseline |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Baseline emissions, metric tons CO2e | 1650.7 |   |   |   |   |   |   |   |   |   |   |   |
|   | Emissions cut | 0.2194 |   |   |   |   |   |   |   |   |   |   |   |
|   | Gas cut | 0.2921 |   |   |   |   |   |   |   |   |   |   |   |
|   | Baseline water, leak taken out, kgal | 20258.5 |   |   |   |   |   |   |   |   |   |   |   |
|   | Water cut | 0.0917 |   |   |   |   |   |   |   |   |   |   |   |
|   | Per thousand clean pounds: kg CO2e before | 274.971 |   |   |   |   |   |   |   |   |   |   |   |
|   | Per thousand clean pounds: kg CO2e after | 214.654 |   |   |   |   |   |   |   |   |   |   |   |
| One-time cost of sending towels to Toledo until the SC-9 runs (not in the loan) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Pounds a day to Toledo | 1226.78 |   |   |   |   |   |   |   |   |   |   |   |
|   | Cost a day | 417.105 |   |   |   |   |   |   |   |   |   |   |   |
|   | Open days from cap to SC-9 start | 117 |   |   |   |   |   |   |   |   |   |   |   |
|   | Cost until the SC-9 runs | 48801.3 |   |   |   |   |   |   |   |   |   |   |   |
|   | For comparison: all towels to Toledo for good, per year | 169419 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Loan**

| Loan sizing and program guide tests |   |   |   |
|---|---|---|---|
| Sizing |   |   |   |
| Project cost: load cells, treatment, dryer sensors, heat recovery | 222600 |   | Softener B and the detergent are paid from operations |
| Loan | 200000 |   | Project less the 10% share, rounded down to the thousand |
| Kekionga cash at closing | 22600 |   |   |
| Share of project cost | 0.1015 |   |   |
| Monthly payment | 2969.89 |   |   |
| New debt service | 35638.6 | per year |   |
| Interest over the full term | 49470.5 |   | Before any rebate goes to principal |
| Rebates expected, to principal after commissioning | 50855.4 |   | Not a source at closing |
| Loan after rebates, if paid the first day | 149145 |   | Guide only |
| Who pays for what, in order (Kekionga's cash goes in first) |   |   |   |
| Load cells, all from Kekionga's share | 14600 |   | At closing |
| SC-9, rest of Kekionga's share | 8000 |   | After City sign-off |
| SC-9, from the loan | 58000 |   | After City sign-off. First WECC dollars out. |
| TD-90 and dryer sensors, from the loan | 142000 |   | After City sign-off, NIPSCO letter and the Thermadrain guarantee |
| Loan draws add up to | 200000 |   | Should equal the loan |
| Debt service coverage |   |   |   |
| FY2026 EBITDA | 383000 |   | Unaudited |
| Existing debt service | 301200 | per year |   |
| Annual net savings against the FY2026 books | 55665.7 | per year | The leak counts only for the 136 days it was in the books |
| Coverage with the package | 1.261 |   |   |
| Coverage today, no loan | 1.2716 |   |   |
| Net savings needed to reach the minimum | 50731.1 | per year |   |
| Cushion in net savings | 4934.66 | per year | Thin |
| Program guide tests |   |   |   |
| Loan at or under the cap | PASS |   |   |
| Borrower share at least 10% | PASS |   |   |
| Coverage at least 1.25x | PASS |   |   |
| Water cut at least 25% | FAIL |   | Only one of these two has to pass |
| Greenhouse gas cut at least 20% | PASS |   |   |
| Towel loads fit the treatment unit at the cap | PASS |   |   |
| Oil and grease under the limit on the heaviest day | PASS |   | Fails if treatment or the towel rule is switched off |
| Room for a price overrun |   |   |   |
| Largest loan that still gives 1.25x | 216616 |   | There is no contingency in the quotes |
| Gas price at which coverage falls to 1.25x | 0.6692 | per therm | Everything else unchanged |
| How low heat recovery can go and still pass |   |   |   |
| Therms needed for the 20% cut | 43596.2 | therms per year | All other practices as planned |
| Therms needed for 1.25x | 42949.6 | therms per year |   |
| Floor for the Thermadrain guarantee | 43600 | therms per year | The higher of the two, rounded up |
| Floor as a share of our number | 0.8787 |   |   |
| What if |   |   |   |
| Extra price of the SC-22 | 52000 |   |   |
| Coverage with the SC-22 and no levelling | 1.2224 |   | Below 1.25x. The towel rule is what makes the loan fit. |
| Coverage if second shift gets only half way to first-shift weight | 1.2258 |   | Heat recovery would pick up a little of this. Not credited here. |
| Coverage in a year that also carries the Toledo bill | 1.1161 |   | Not the guide formula. A cash warning for year one. |
| Coverage without heat recovery | 1.2554 |   |   |
| Emissions cut without heat recovery | 0.0627 |   | Fails the 20% test |
| FY2026 EBITDA without the Summit Crossing contribution | -65609 |   | Agreement ends June 30, 2028. The loan runs to late 2033. |
| Summit Crossing share of revenue | 0.4098 |   |   |
| Cash left after existing debt service, FY2026 | 81800 |   | Before tax and capital spending |
| Cash Kekionga needs up front: share, softener, Toledo | 73251.3 |   |   |

**Sheet: Sean's list**

| Sean's list: what was quoted and what it would really do |   |   |   |
|---|---|---|---|
| The list as it adds up |   |   |   |
| Price of the five items | 1267000 |   |   |
| Savings the vendors claim | 502300 | per year |   |
| Whole FY2026 utility bill | 614588 |   | Water, gas and electricity |
| Claims as a share of the whole bill | 0.8173 |   |   |
| Water heater gas claimed by recycling, heat recovery and ozone | 240100 | therms |   |
| Water heater gas burned in FY2026 | 132010 | therms |   |
| Times over | 1.8188 | times | The same heat sold three times |
| 1. Water recycling: NO |   |   |   |
| Water it can use after our package (healthcare, table linen, uniforms) | 15250.6 | kgal per year | Towel drains have to go around it |
| Water recovered at the guaranteed rate | 9150.36 | kgal per year | Vendor counted 14,586 |
| Share of baseline water | 0.4517 |   | The quote says 65% |
| Worth | 107551 | per year |   |
| Less running cost | -54000 | per year |   |
| Net | 53550.6 | per year | No gas counted: the TD-90 already takes that heat |
| Payback | 8.6834 | years | Membranes last 10 for our purposes |
| Payback if we gave it the full gas claim too | 5.9653 | years |   |
| Load fix: water saved as a share of what recycling would recover | 0.2029 |   |   |
| Load fix: price as a share of recycling | 0.0314 |   |   |
| Over our cap by | 165000 |   | Before towel bypass piping, which is not priced |
| Oil and grease at Outfall 001, as quoted, towel day | 316.745 | mg/L | Limit is 100 |
| Zinc at Outfall 001, as quoted, towel day | 2.8081 | mg/L | Limit is 2.61 |
| Oil and grease with the SC-9 running, average day | 117.394 | mg/L | Limit is 100 |
| Cost of recycling plus the DAF-100 that would keep it legal | 701000 |   |   |
| Added power emissions | 40.32 | metric tons CO2e per year |   |
| 2. Solar: NO |   |   |   |
| Share of days the plant is closed | 0.3014 |   |   |
| Power used on site, open days | 199529 | kWh per year | Generous: assumes every open-day kWh is used |
| Power used on site, closed days | 9900 | kWh per year |   |
| Power sent to the grid | 76171.2 | kWh per year |   |
| Worth | 17872.5 | per year | Demand charge not credited: second shift runs after dark |
| Value per kWh used on site | 0.0697 | per kWh | Quote used \$0.1195 |
| Payback with no tax credit | 27.5283 | years | Switch-on March 2028. Solar that starts construction after July 4, 2026 has to be in service by December 31, 2027 to get the credit (2025 tax law). Confirm with tax advisor. |
| Payback even with the credit | 19.2698 | years | Roof not included |
| 3. Ozone: NO |   |   |   |
| Gas it could touch: table linen and uniforms only | 38946.1 | therms per year | Summit Crossing 6.2 requires 160 F for 25 minutes. Shop towels need heat to move oil. |
| Less what heat recovery already saves | 22675.7 | therms per year |   |
| Water | 1154.57 | kgal per year |   |
| Net after running cost, at best | 21350.6 | per year | Vendor has no data on table linen or uniforms |
| Payback at best | 7.8686 | years | Generators last 10 for our purposes |
| 4. Heat recovery: YES |   |   |   |
| Quoted | 75100 | per year |   |
| Ours, after running cost | 34117.4 | per year |   |
| Payback | 3.4586 | years |   |
| 5. Dryer sensors: YES |   |   |   |
| Quoted | 21200 | per year | Took 12% of the whole gas bill |
| Ours | 5097.12 | per year | 12% of dryer gas |
| Payback | 4.7085 | years |   |
| Looked at and left out |   |   |   |
| Dropping shop towels: contribution lost, on the P&amp;L | 72661 | per year | Spread by pounds, so it flatters towels |
| Towel contribution after the new treatment and surcharge cost | 49858.9 | per year |   |
| Uniform revenue on the same routes | 1077300 | per year | 63% of uniform revenue |
| DAF-100 on the whole plant | 236000 |   | Plus \$61,000 a year. Not needed if towels are treated alone. |

**Sheet: Discharge**

| What goes out Outfall 001, by kind of day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mass balance: gallons and drain strength by class (lab report MVL-26-3014), all flows joined. mg/L x kgal x 0.00834 = lb. |   |   |   |   |   |   |   |   |   |   |   |
| Per operating day | No towels, as run (leak on) | Towel day, as run (leak on) | Towel day, leak fixed only | Towels levelled, leak and loads fixed, no treatment | Until SC-9 runs: capped loads, heavy table-linen day | PACKAGE, average day | PACKAGE, heaviest day | SC-9 without levelling (towels on Tue and Fri) | Recycling as quoted, today's towel schedule, leak fixed | Recycling added to the package | Recycling plus DAF-100 |
| Healthcare loads (at today's weight) | 36 | 35.875 | 35.875 | 35.6558 | 35.6558 | 35.6558 | 35.6558 | 35.875 | 35.875 | 35.6558 | 35.6558 |
| Table linen loads | 15.0909 | 16 | 16 | 15.585 | 18 | 15.585 | 18 | 16 | 16 | 15.585 | 15.585 |
| Uniform loads | 18.3636 | 18 | 18 | 18.4027 | 18.4027 | 18.4027 | 18.4027 | 18 | 18 | 18.4027 | 18.4027 |
| Shop towel loads | 0 | 19.75 | 19.75 | 8.0603 | 3 | 8.0603 | 9 | 19.75 | 19.75 | 8.0603 | 8.0603 |
| Healthcare water factor after load fix | 1 | 1 | 1 | 0.8027 | 0.8027 | 0.8027 | 0.8027 | 0.8027 | 1 | 0.8027 | 0.8027 |
| Leak, kgal | 8.9741 | 8.9741 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Other flows, kgal | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 | 4.6701 |
| Towel water treated, kgal | 0 | 0 | 0 | 0 | 0 | 7.5364 | 8.415 | 9 | 0 | 7.5364 | 0 |
| Share of other wash water recycled | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6 | 0.6 | 0.6 |
| Flow to sewer, kgal | 80.5065 | 99.6161 | 90.642 | 72.0127 | 69.9983 | 72.0127 | 75.6083 | 83.3148 | 50.1386 | 36.129 | 36.129 |
| Oil and grease, mg/L | 45.8605 | 159.424 | 175.208 | 120.59 | 84.1342 | 58.8967 | 60.8816 | 126.936 | 316.745 | 117.394 | 24.0361 |
| Zinc, mg/L | 0.1882 | 1.4134 | 1.5533 | 0.9233 | 0.4988 | 0.2829 | 0.2852 | 1.0288 | 2.8081 | 0.5638 | 0.184 |
| Oil and grease over the limit? | under | OVER | OVER | OVER | under | under | under | OVER | OVER | OVER | under |
| Zinc over the limit? | under | under | under | under | under | under | under | under | OVER | under | under |
| How this holds up: on days without towels the method gives the same strength the twelve Wednesday samples gave (see Loads, day by day, and D\_Lab). |   |   |   |   |   |   |   |   |   |   |   |
| Recycling columns assume the membrane reject carries the oil, grease and zinc back to the sewer, as Aquaturn page 2 says (concentrate to the existing sewer connection). Whatever the carbon holds back would lower these a little. |   |   |   |   |   |   |   |   |   |   |   |
| These are estimates from drain samples, not Outfall 001 samples. A towel-day sample at the outfall is the test that counts. |   |   |   |   |   |   |   |   |   |   |   |
| Softener, boiler and restroom flows are taken as zero for oil, grease and zinc. The lab calls them low strength, under 5 mg/L. |   |   |   |   |   |   |   |   |   |   |   |
| Room in the SC-9 |   |   |   |   |   |   |   |   |   |   |   |
| Towel loads per open day, year average | 8.0603 |   |   |   |   |   |   |   |   |   |   |
| Towel loads per open day, busiest month | 8.9633 |   |   |   |   |   |   |   |   |   |   |
| Water at the cap, gallons | 8415 |   |   |   |   |   |   |   |   |   |   |
| Towel water on a Tuesday or Friday now, gallons | 18466.2 |   |   |   |   |   |   |   |   |   |   |
| Towel loads on a Tuesday or Friday now | 19.75 |   |   |   |   |   |   |   |   |   |   |
| Strength surcharge once samples include towels (mg/L x kgal) |   |   |   |   |   |   |   |   |   |   |   |
|   | BOD | TSS |   |   |   |   |   |   |   |   |   |
| Non-towel classes, year | 9,339,155.90 | 6,258,477.73 |   |   |   |   |   |   |   |   |   |
| Shop towels, year | 4,131,809.50 | 5,573,138.40 |   |   |   |   |   |   |   |   |   |
| Towels after treatment (if switched on) | 2,685,676.17 | 835971 |   |   |   |   |   |   |   |   |   |
| Billed in FY2026 (Wednesday samples x volume) | 10585563 | 7107548 |   |   |   |   |   |   |   |   |   |
| Added surcharge with the package | 5002.14 |   |   |   |   |   |   |   |   |   |   |
| Added surcharge if towels were sampled and not treated | 24290.5 |   |   |   |   |   |   |   |   |   |   |
| Surcharge for the year after the package | 33494.6 |   |   |   |   |   |   |   |   |   |   |
| What leaves the drain, pounds a year |   |   |   |   |   |   |   |   |   |   |   |
| Oil and grease taken out by treatment | 9448.26 |   |   |   |   |   |   |   |   |   |   |
| Solids taken out by treatment | 39508 |   |   |   |   |   |   |   |   |   |   |
| Zinc taken out by treatment | 98.0888 |   |   |   |   |   |   |   |   |   |   |
| NPE in the detergent, at 15% | 4380 |   |   |   |   |   |   |   |   |   |   |
| NPE in the detergent, at 25% | 7300 |   |   |   |   |   |   |   |   |   |   |
| Shop towels, share of pounds | 0.083 |   |   |   |   |   |   |   |   |   |   |
| Healthcare, share of pounds | 0.4836 |   |   |   |   |   |   |   |   |   |   |
| Shop towels, share of oil and grease before treatment | 0.5684 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Water**

| Water baseline: the softener leak, and what a thousand gallons is worth |   |   |   |
|---|---|---|---|
| The leak |   |   |   |
| Use on a closed day before the leak | 0.3478 | kgal per day | Weekends and holidays, Oct 1 to May 17 |
| Use on a closed day with the leak | 9.322 | kgal per day | Weekends and holidays, May 18 to Sep 30 |
| Leak | 8.9741 | kgal per day | Runs every day, open or closed. Softener B was still draining at 7:15 pm on Oct 14. |
| Days it ran in FY2026 | 136 | days |   |
| Water lost in FY2026 | 1220.48 | kgal | In the FY2026 bills, so it counts in debt coverage |
| Water it would lose in a full year | 3275.56 | kgal | If nobody fixes it |
| Leak, gallons per minute | 6.232 | gpm |   |
| The baseline (guide section 3: anything abnormal taken out) |   |   |   |
| FY2026 metered water | 21479 | kgal | City bills |
| FY2026 with the leak taken out | 20258.5 | kgal | This is what the 25% test is measured against |
| Days with shop towels in FY2026 (open Tuesdays and Fridays) | 103 | days | The log shows towels only on Tuesdays and Fridays. The meter runs about 18 kgal higher on those days all year. |
| Average use, open Wednesdays before the leak | 71.4313 | kgal per day |   |
| Average use, open Tuesdays and Fridays before the leak | 89.9984 | kgal per day | The two-day reading of Feb 10 is left out |
| What a thousand gallons saved is worth |   |   |   |
| Water and sewer volume, last block | 13.38 | per kgal | Not \$15.13. That average includes meter charges, the first block, surcharge and stormwater, which do not fall. |
| Surcharge given back | 1.6263 | per kgal | Soil stays the same when water falls, so strength goes up and some surcharge comes back |
| Net value of a thousand gallons | 11.7537 | per kgal | Used everywhere in this workbook |
| The average the vendors used | 15.1284 | per kgal | Total bill divided by use |
| Softener B in dollars |   |   |   |
| Cost in the FY2026 books | 14345.2 |   |   |
| Cost of a full year | 38499.9 | per year |   |
| Cost per day | 105.479 | per day |   |
| Days to pay for the rebuild | 17.539 | days |   |

**Sheet: Loads**

| Wash loads, water and hot water by class |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Four-week washroom log and the controller formulas, scaled to the year by pounds. |   |   |   |   |   |   |   |   |   |
|   | Healthcare linen | Food &amp; beverage linen | Industrial uniforms | Shop towels | Total |   |   |   |   |
| Formula | H-160 | F-11 | U-04 | T-02 |   |   |   |   |   |
| Washer rating, lb | 450 | 450 | 275 | 275 |   |   |   |   |   |
| Loads in the log | 683 | 294 | 346 | 158 | 1481 |   |   |   |   |
| Average clean lb per load, first shift | 397.836 | 377.178 | 233.843 | 242.532 |   |   |   |   |   |
| Average clean lb per load, second shift | 266.477 | 376.901 | 236.203 | 242.333 |   |   |   |   |   |
| First shift, share of rating | 0.8841 | 0.8382 | 0.8503 | 0.8819 |   |   |   |   |   |
| Second shift, share of rating | 0.5922 | 0.8376 | 0.8589 | 0.8812 |   |   |   |   |   |
| Average clean lb per load, all | 319.329 | 377.082 | 235.023 | 242.433 |   |   |   |   |   |
| Gallons per load (same however full) | 1035 | 1125 | 687.5 | 935 |   |   |   |   |   |
| Water heater therms per load | 7.3792 | 7.7849 | 3.7812 | 7.7328 |   |   |   |   |   |
| FY2026 pounds | 2903410 | 1498590 | 1102890 | 498290 | 6003180 | Only healthcare changes. The other three classes already run the same weight on both shifts. |   |   |   |
| Loads a year now | 9092.22 | 3974.17 | 4692.68 | 2055.37 | 19814.5 |   |   |   |   |
| Loads a year with both shifts at first-shift weight | 7298.01 | 3974.17 | 4692.68 | 2055.37 | 18020.2 |   |   |   |   |
| Wash water now, kgal | 9410.45 | 4470.94 | 3226.22 | 1921.77 | 19029.4 |   |   |   |   |
| Wash water after, kgal | 7553.44 | 4470.94 | 3226.22 | 1921.77 | 17172.4 |   |   |   |   |
| Water heater therms now | 67093.4 | 30938.7 | 17743.9 | 15893.8 | 131670 |   |   |   |   |
| Water heater therms after | 53853.6 | 30938.7 | 17743.9 | 15893.8 | 118430 |   |   |   |   |
| What the change is worth |   |   |   |   |   |   |   |   |   |
| Healthcare loads avoided per year | 1794.21 |   |   |   |   |   |   |   |   |
| Water, kgal | 1857.01 |   |   |   |   |   |   |   |   |
| Water heater gas, therms | 13239.9 |   |   |   |   |   |   |   |   |
| Second-shift lb needed per load to match first shift | 397.836 |   |   |   |   |   |   |   |   |
| Checks against the meters |   |   |   |   |   |   |   |   |   |
| Wash water from formulas plus log, kgal | 19029.4 |   |   |   |   |   |   |   |   |
| Everything else on the meter (softener cycles, boiler, restrooms), kgal | 1229.13 |   |   |   |   |   |   |   |   |
| Everything else, per open day | 4.6701 |   |   |   |   |   |   |   |   |
| Water heater gas from formulas plus log, therms | 131670 |   |   |   |   |   |   |   |   |
| Water heater gas on the submeter, therms | 132010 |   |   |   |   |   |   |   |   |
| Model as a share of submeter | 0.9974 |   |   |   |   |   |   |   |   |
| Rejects, first-shift healthcare | 0.0301 | Fuller loads are not being rejected more often. |   |   |   |   |   |   |   |
| Rejects, second-shift healthcare | 0.032 |   |   |   |   |   |   |   |   |
| Day by day: loads in the log, the meter, and estimated strength at Outfall 001 as the plant ran |   |   |   |   |   |   |   |   |   |
| Date | Weekday | Healthcare | F&amp;B | Uniforms | Shop towels | Wash water kgal | Metered kgal | Est. oil &amp; grease mg/L | Est. zinc mg/L |
| 2026-08-31 | Mon | 37 | 17 | 18 | 0 | 69.795 | 83.8 | 47.0132 | 0.1863 |
| 2026-09-01 | Tue | 37 | 14 | 18 | 22 | 86.99 | 100.6 | 169.334 | 1.5382 |
| 2026-09-02 | Wed | 37 | 14 | 18 | 0 | 66.42 | 80.3 | 44.355 | 0.1851 |
| 2026-09-03 | Thu | 37 | 14 | 18 | 0 | 66.42 | 79.8 | 44.6329 | 0.1863 |
| 2026-09-04 | Fri | 35 | 17 | 18 | 22 | 88.295 | 101.7 | 170.731 | 1.5264 |
| 2026-09-08 | Tue | 35 | 15 | 18 | 18 | 82.305 | 96.2 | 152.408 | 1.3442 |
| 2026-09-09 | Wed | 35 | 14 | 18 | 0 | 64.35 | 77.7 | 45.1998 | 0.1881 |
| 2026-09-10 | Thu | 37 | 14 | 18 | 0 | 66.42 | 80.3 | 44.355 | 0.1851 |
| 2026-09-11 | Fri | 37 | 18 | 18 | 20 | 89.62 | 103.3 | 157.93 | 1.3845 |
| 2026-09-14 | Mon | 36 | 17 | 20 | 0 | 70.135 | 84 | 47.7677 | 0.1933 |
| 2026-09-15 | Tue | 37 | 15 | 18 | 20 | 86.245 | 99.4 | 160.324 | 1.4313 |
| 2026-09-16 | Wed | 35 | 15 | 18 | 0 | 65.475 | 79.3 | 45.8767 | 0.1875 |
| 2026-09-17 | Thu | 36 | 14 | 18 | 0 | 65.385 | 79 | 44.7704 | 0.1866 |
| 2026-09-18 | Fri | 35 | 18 | 18 | 20 | 87.55 | 101.5 | 160.242 | 1.4066 |
| 2026-09-21 | Mon | 37 | 18 | 18 | 0 | 70.92 | 84.3 | 48.229 | 0.1881 |
| 2026-09-22 | Tue | 37 | 14 | 18 | 18 | 83.25 | 96.9 | 150.52 | 1.3345 |
| 2026-09-23 | Wed | 35 | 15 | 20 | 0 | 66.85 | 80.4 | 46.4633 | 0.1943 |
| 2026-09-24 | Thu | 34 | 14 | 18 | 0 | 63.315 | 77.2 | 45.1708 | 0.1877 |
| 2026-09-25 | Fri | 34 | 17 | 18 | 18 | 83.52 | 97.2 | 153.177 | 1.3342 |
| The September 9 sample came back at 44 mg/L. This method gives, for the same day: |   |   |   |   |   |   |   | 45.1998 |   |
| Highest towel day in the four weeks: |   |   |   |   |   |   |   | 170.731 | 1.5382 |
| Lowest towel day in the four weeks: |   |   |   |   |   |   |   | 150.52 |   |
| Highest day without towels: |   |   |   |   |   |   |   | 48.229 |   |

**Sheet: Heat**

| Drain heat recovery |   |   |   |
|---|---|---|---|
| What we commit to |   |   |   |
| Drain water a year after the leak and the loads are fixed | 18401.5 | kgal | Not 88,000 gallons a day. The vendor sized on three months with the leak running. |
| Same, per open day | 72162.8 | gallons |   |
| Drain water above city water | 43.5 | F | Vendor used 128 F, one washer dumping. The pit averages 98.5 F. |
| Heat in the drain | 6675.88 | MMBtu per year |   |
| Heat delivered to the water heater make-up | 3671.74 | MMBtu per year |   |
| Gas saved | 49618.1 | therms per year |   |
| Share of water heater gas after the loads are fixed | 0.4178 |   |   |
| Cushion we are not counting |   |   |   |
| Drain temperature with the leak gone | 103.646 | F | Softener B was putting cold water in the pit while the logger was there. It carries no heat, so without it the drain runs warmer. |
| Flow past the logger, Sep 22 to 24 | 254.5 | kgal |   |
| Extra gas saved if that heat were captured too | 5869.8 | therms per year | Not in the package |
| Can the water heater take it? |   |   |   |
| Hot water the heater makes | 9580.32 | kgal per year | Heat needed divided by the rise from city water to the hottest bath |
| Most heat its make-up could ever take from the drain | 52524.5 | therms per year | Make-up cannot leave hotter than the drain water |
| Our number as a share of that ceiling | 0.9447 |   | Close to the ceiling. Thermadrain must confirm the heater make-up alone can take the heat, or also pipe warmed water to the washers' cold side. |
| Vendor claim, step by step |   |   |   |
| As quoted | 101541 | therms | 88,000 gal, 128 F |
| With the pit temperature | 60507.5 | therms |   |
| With the pit temperature and the flow after fixes | 49618.1 | therms |   |

**Sheet: Timeline**

| Order of work and dates |   |   |   |   |   |
|---|---|---|---|---|---|
| Dates run from the yellow cells. |   |   |   |   |   |
| Step | What | Start | Days | Done | What has to come first, and who |
| 1a | Book Toledo. Refuse dripping towel bags. | 2026-11-05 | 7 | 2026-11-12 | Toledo wants a week of notice. Benjamin. |
| 1b | Take the November sample on a Tuesday, as the plant runs now. Call City Utilities with the result. | 2026-11-10 |   |   | Permit 3.2 and 3.3. Kekionga, not WECC. Report whatever it shows. |
| 1c | Towel cap starts: 3 loads a day here, every day, the rest to Toledo. | 2026-11-16 |   |   | After Toledo is booked. |
| 2 | Rebuild softener B. | 2026-11-17 |   |   | After the towel cap. Its water has been thinning the discharge. Marvin. |
| 3 | Three slings on second shift. Move the scale display out of the locked office. | 2026-11-17 |   |   | After the towel cap, for the same reason. Benjamin. |
| 4 | Switch to BuildPro AE when the last tote of HD is empty. | 2026-11-30 |   |   | Tell Summit Crossing and the hygiene certifier first. |
| 5 | File NIPSCO pre-approval for the TD-90 and the dryer sensors. | 2026-11-20 | 31 | 2026-12-21 | No order and no deposit on either until the letter is in hand. Reggie with Benjamin. |
| 6 | Closing. Kekionga's cash pays for the load cells. | 2026-12-04 |   |   | Written disclosure to WECC of the permit problem and the plan (guide section 4). |
| 7 | File SC-9 drawings and notice of changes with the City. | 2026-12-01 | 45 | 2027-01-15 | Permit 4.1 and 4.2. Hoosier makes the drawings. |
| 8 | Order the SC-9. Our first money goes out. | 2027-01-15 | 98 | 2027-04-23 | City sign-off on the drawings. Hoosier, 14 weeks. |
| 9 | Order the TD-90 and the dryer sensors. | 2027-01-18 | 112 | 2027-05-10 | City sign-off, NIPSCO letter, Thermadrain guarantee in therms, and a month of flow readings at full loads. 16 weeks. |
| 10 | SC-9 start-up and test. Towels come home at up to 9 loads a day. | 2027-04-23 | 7 | 2027-04-30 | Clean outfall sample on a day with towels. |
| 11 | Everything running | 2027-05-17 |   |   | A week to settle the TD-90. |
| 12 | Twelve months of metered results begin | 2027-06-01 | 365 | 2028-05-31 | Second advance can be asked for after this. |
| Towel bridge |   |   |   |   |   |
|   | Holidays in the window (Thanksgiving, Christmas, New Year) | 2026-11-26 | 2026-12-25 | 2027-01-01 |   |
|   | Open days from the cap to SC-9 start-up done | 117 |   |   |   |
| Prices that run out |   |   |   |   |   |
|   | Thermadrain quote good until | 2026-12-29 |   |   | Order date is after this. Get it extended in writing. |
|   | Hoosier Clarifier budget price good until | 2027-01-07 |   |   | City sign-off is after this. Get it extended in writing. |
|   | Load cell price | last year |   |   | Get it refreshed before closing. |
|   | Truck wrap wording due | 2026-12-15 |   |   | See the memo for what has to be true by then. |
|   | Summit Crossing must give renewal notice by | 2027-12-31 |   |   | Agreement ends June 30, 2028. |

**Sheet: Memo numbers**

| Where every number in the memo comes from |   |   |   |
|---|---|---|---|
| Each value is a live link to the cell that makes it. The memo rounds. |   |   |   |
| Memo section | What the memo says | Value | Comes from |
| Recommendation | Project cost | 222600 | Loan!B5 |
| Recommendation | Loan | 200000 | Loan!B6 |
| Recommendation | Kekionga cash at closing | 22600 | Loan!B7 |
| Recommendation | Net savings a year, against the FY2026 books | 55665.7 | Package!G12 |
| Recommendation | Emissions cut, percent | 0.2194 | Package!C16 |
| Recommendation | Emissions cut, metric tons CO2e | 362.092 | Package!K12 |
| Recommendation | Water cut, percent | 0.0917 | Package!C19 |
| Recommendation | Water cut, thousand gallons | 1857.01 | Package!H12 |
| Recommendation | Debt service coverage | 1.261 | Loan!B26 |
| Recommendation | Cushion in net savings before coverage fails | 4934.66 | Loan!B29 |
| Recommendation | Oil and grease on a towel day, calculated, mg/L | 159.424 | Discharge!C15 |
| Recommendation | Oil and grease limit | 100 | Inputs!B62 |
| Recommendation | Samples taken on a Wednesday, of twelve | 12 | D\_Lab!G18 |
| The seven practices (table 1) | 1 Towel rule: one-time cost | 0 | Package!C5 |
| The seven practices (table 1) | 1 Towel rule: net dollars a year | -5002.14 | Package!G5 |
| The seven practices (table 1) | 1 Towel rule: water, kgal | 0 | Package!H5 |
| The seven practices (table 1) | 1 Towel rule: gas, therms | 0 | Package!I5 |
| The seven practices (table 1) | 1 Towel rule: CO2e, metric tons | 0 | Package!K5 |
| The seven practices (table 1) | 2 Softener B: one-time cost | 1850 | Package!C6 |
| The seven practices (table 1) | 2 Softener B: net dollars a year | 14345.2 | Package!G6 |
| The seven practices (table 1) | 2 Softener B: water, kgal | 0 | Package!H6 |
| The seven practices (table 1) | 2 Softener B: gas, therms | 0 | Package!I6 |
| The seven practices (table 1) | 2 Softener B: CO2e, metric tons | 0 | Package!K6 |
| The seven practices (table 1) | 3 Three slings: one-time cost | 14600 | Package!C7 |
| The seven practices (table 1) | 3 Three slings: net dollars a year | 31624.2 | Package!G7 |
| The seven practices (table 1) | 3 Three slings: water, kgal | 1857.01 | Package!H7 |
| The seven practices (table 1) | 3 Three slings: gas, therms | 13239.9 | Package!I7 |
| The seven practices (table 1) | 3 Three slings: CO2e, metric tons | 70.2507 | Package!K7 |
| The seven practices (table 1) | 4 Detergent: one-time cost | 0 | Package!C8 |
| The seven practices (table 1) | 4 Detergent: net dollars a year | -6716 | Package!G8 |
| The seven practices (table 1) | 4 Detergent: water, kgal | 0 | Package!H8 |
| The seven practices (table 1) | 4 Detergent: gas, therms | 0 | Package!I8 |
| The seven practices (table 1) | 4 Detergent: CO2e, metric tons | 0 | Package!K8 |
| The seven practices (table 1) | 5 SC-9: one-time cost | 66000 | Package!C9 |
| The seven practices (table 1) | 5 SC-9: net dollars a year | -17800 | Package!G9 |
| The seven practices (table 1) | 5 SC-9: water, kgal | 0 | Package!H9 |
| The seven practices (table 1) | 5 SC-9: gas, therms | 0 | Package!I9 |
| The seven practices (table 1) | 5 SC-9: CO2e, metric tons | -3.36 | Package!K9 |
| The seven practices (table 1) | 6 Dryer sensors: one-time cost | 24000 | Package!C10 |
| The seven practices (table 1) | 6 Dryer sensors: net dollars a year | 5097.12 | Package!G10 |
| The seven practices (table 1) | 6 Dryer sensors: water, kgal | 0 | Package!H10 |
| The seven practices (table 1) | 6 Dryer sensors: gas, therms | 6888 | Package!I10 |
| The seven practices (table 1) | 6 Dryer sensors: CO2e, metric tons | 36.5477 | Package!K10 |
| The seven practices (table 1) | 7 Heat recovery: one-time cost | 118000 | Package!C11 |
| The seven practices (table 1) | 7 Heat recovery: net dollars a year | 34117.4 | Package!G11 |
| The seven practices (table 1) | 7 Heat recovery: water, kgal | 0 | Package!H11 |
| The seven practices (table 1) | 7 Heat recovery: gas, therms | 49618.1 | Package!I11 |
| The seven practices (table 1) | 7 Heat recovery: CO2e, metric tons | 258.653 | Package!K11 |
| The seven practices (table 1) | Total one-time cost, softener included | 224450 | Package!C12 |
| The seven practices (table 1) | Total gas, therms | 69745.9 | Package!I12 |
| The seven practices (table 1) | Gas cut, percent | 0.2921 | Package!C17 |
| The seven practices (table 1) | Surcharge added once towels are sampled | 5002.14 | Discharge!B38 |
| The seven practices (table 1) | Surcharge added if towels were sampled and not treated | 24290.5 | Discharge!B39 |
| The seven practices (table 1) | Sludge, tons a year | 60 | Inputs!B51 |
| The seven practices (table 1) | Oil and grease kept out of the sewer, lb a year | 9448.26 | Discharge!B43 |
| The seven practices (table 1) | Solids kept out of the sewer, lb a year | 39508 | Discharge!B44 |
| The seven practices (table 1) | Zinc kept out of the sewer, lb a year | 98.0888 | Discharge!B45 |

… (121 more rows in the original file)

**Sheet: D\_Bills**

| Source data: production and utility bills, FY2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Kekionga\_plant\_data\_FY2026.xlsx |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Production days | Healthcare lb | F&amp;B lb | Uniform lb | Shop towel lb | Total lb | Water kgal | Water bill \$ | BOD mg/L | TSS mg/L | Surcharge \$ | Water heater therms | Dryer therms | Total gas therms | kWh |
| 2025-10-01 | 23 | 261360 | 134500 | 101360 | 44980 | 542200 | 1829 | 28214.1 | 556 | 361 | 2569.97 | 11960 | 5180 | 21580 | 82040 |
| 2025-11-01 | 19 | 219780 | 115230 | 82500 | 38820 | 456330 | 1539 | 23526 | 498 | 342 | 1762.02 | 9970 | 4360 | 19540 | 69960 |
| 2025-12-01 | 22 | 251320 | 141950 | 91770 | 41160 | 526200 | 1770 | 26900.7 | 484 | 362 | 2045.99 | 11550 | 5030 | 23190 | 77640 |
| 2026-01-01 | 21 | 240070 | 105430 | 90420 | 43670 | 479590 | 1627 | 24689.4 | 483 | 336 | 1747.98 | 10570 | 4590 | 21760 | 73080 |
| 2026-02-01 | 20 | 221960 | 102210 | 86810 | 39750 | 450730 | 1529 | 23402.9 | 515 | 327 | 1772.76 | 9870 | 4310 | 19870 | 67040 |
| 2026-03-01 | 22 | 245090 | 123700 | 96160 | 44270 | 509220 | 1722 | 26539.9 | 551 | 349 | 2327.42 | 11240 | 4870 | 20760 | 78000 |
| 2026-04-01 | 22 | 249240 | 127790 | 95400 | 38460 | 510890 | 1722 | 26116.8 | 486 | 343 | 1904.33 | 11080 | 4880 | 19490 | 76360 |
| 2026-05-01 | 20 | 231880 | 127080 | 86540 | 43460 | 488960 | 1774 | 27070.7 | 526 | 334 | 2162.46 | 10790 | 4680 | 17920 | 74680 |
| 2026-06-01 | 22 | 252480 | 141870 | 95220 | 43400 | 532970 | 2063 | 30944 | 497 | 312 | 2168.92 | 11800 | 5100 | 19600 | 83160 |
| 2026-07-01 | 22 | 252500 | 131090 | 94080 | 38160 | 515830 | 2016 | 29847.1 | 430 | 321 | 1700.85 | 11340 | 4930 | 18870 | 79480 |
| 2026-08-01 | 21 | 237740 | 125250 | 92540 | 39170 | 494700 | 1945 | 28721.4 | 437 | 293 | 1525.13 | 10900 | 4730 | 18090 | 75960 |
| 2026-09-01 | 21 | 239990 | 122490 | 90090 | 42990 | 495560 | 1943 | 28969.2 | 469 | 303 | 1799.69 | 10940 | 4740 | 18130 | 76000 |
| FY2026 | 255 | 2903410 | 1498590 | 1102890 | 498290 | 6003180 | 21479 | 324942 |   |   | 23487.5 | 132010 | 57400 | 238800 | 913400 |
| Pounds of BOD and TSS the City billed on, in mg/L x kgal (used on Discharge) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BOD | 10585563 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TSS | 7107548 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas bill check | 180528 | Bills total \$180,528 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (5 more sheets in the original file: D\_Formulas, D\_P&amp;L, D\_Lab, D\_Meter, D\_Log)

## Kekionga\_practices\_memo.docx

[Open the file](output/Kekionga_practices_memo.docx) · Word document, 113 KB

**To:** Loan Committee (Latoya, chair), for November 12, 2026 **Copy:** Sean Marquez, Kekionga Linen  
**From:** Wabash & Erie Community Capital, Green Lending **Date:** November 4, 2026

#### Recommendation

**Lend Kekionga \$200,000 toward a \$222,600 equipment project, as part of seven changes in how the plant runs.** The money buys load cells for the washers, treatment for the shop towel drains, moisture sensors for the dryers, and drain heat recovery. Kekionga puts in \$22,600. We do not recommend the recycling system, the solar or the ozone.

The seven changes together save Kekionga \$55,700 a year after running costs. They cut greenhouse gas emissions 21.9% and water 9.2%. The loan meets the program guide, with debt coverage of 1.26x against a minimum of 1.25x. That is thin: about \$4,900 a year less in savings would fail it.

**One problem comes first.** On the two days a week the plant washes shop towels, we calculate oil and grease at the City sewer outfall at about 160 mg/L. The City limit is 100, every day. All twelve monthly samples passed, but all twelve were taken on Wednesdays, and the washroom log shows no towels on Wednesdays. We can lend to a business with this problem, but not around it. Saving water before fixing it would make it worse, because the same oil would leave in less water. So the towels go first.

#### The seven practices, in order

|     | **Practice**                                                                                                               | **One-time cost** | **Net \$ a year** | **Water, 1,000 gal** | **Gas, therms** | **CO2e, tons** | **What it does, and to what**                                                                                                                  |
|-----|----------------------------------------------------------------------------------------------------------------------------|-------------------|-------------------|----------------------|-----------------|----------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Shop towel rule.** Wash some every day, not all on Tuesday and Friday. Refuse dripping bags. Sample on days with towels. | \$49,000\*        | -\$5,000          | 0                    | 0               | 0              | Permit. No payback. The City surcharge rises because samples will finally include towels.                                                      |
| 2   | **Fix softener B.** Read the meter every Monday.                                                                           | \$1,850           | \$14,300          | 0                    | 0               | 0              | Stops a leak: 1,220 thousand gallons in FY2026. Not counted as a water cut, because a leak is not normal use.                                  |
| 3   | **Three slings on both shifts,** with load cells and a readout at each washer                                              | \$14,600          | \$31,600          | 1,860                | 13,200          | 70             | Less water, less hot water. Same linen, same formula.                                                                                          |
| 4   | **Switch detergent** to BuildPro AE                                                                                        | \$0               | -\$6,700          | 0                    | 0               | 0              | No payback. Keeps 4,400 to 7,300 lb a year of nonylphenol ethoxylates (NPE), whose breakdown products harm fish, out of the sewer.             |
| 5   | **Treat the towel drains** (SC-9 unit, Hoosier Clarifier)                                                                  | \$66,000          | -\$17,800         | 0                    | 0               | -3             | Permit. No payback. Takes about 9,400 lb of oil and grease and 39,500 lb of solids a year out of the sewer and into 60 tons of sludge to haul. |
| 6   | **Moisture sensors** on five dryers                                                                                        | \$24,000          | \$5,100           | 0                    | 6,900           | 37             | Less gas burned. Nothing moves elsewhere.                                                                                                      |
| 7   | **Drain heat recovery** (TD-90 unit, Thermadrain)                                                                          | \$118,000         | \$34,100          | 0                    | 49,600          | 259            | Less gas, cooler drain water, a little more power.                                                                                             |
|     | **Package**                                                                                                                | **\$224,450**     | **\$55,700**      | **1,860**            | **69,700**      | **362**        | **21.9% off emissions, 9.2% off water, 29% off gas**                                                                                           |

\* Sending most towels to Toledo until the SC-9 runs. One time, not in the totals or the loan. Dollars are against the FY2026 books. Emissions (metric tons) and water are against FY2026 with the softener leak taken out. Softener B is paid by Kekionga now, outside the loan. Practices 1, 2 and 4, and the sling change itself, need no loan and should not wait for committee.

#### What the quotes missed

**Shop towels are 8% of the pounds and most of the oil and grease.** They run only on Tuesdays and Fridays, about 20 loads a day. The lab tested each drain in September. Joined with the rest of the plant's water, those results put towel days at 151 to 171 mg/L in the four-week log. The same method gives 45 for September 9, when the outfall sample read 44. This is a calculation, not an outfall sample, so a towel-day sample is the first step.

**Oil and grease at the City sewer outfall, mg/L**

(picture)

Spreading towels over five days is not enough by itself (121 mg/L), but it brings towel water down from about 18,500 gallons on a towel day to at most 8,400, at nine loads. That fits the \$66,000 SC-9. Without spreading, the SC-9 leaves towel days at 127, and Kekionga would need the \$118,000 SC-22. With both, the heaviest day comes to about 61. Treatment also holds down the City's strength surcharge, which will rise once samples include towels: by about \$24,300 a year untreated, \$5,000 treated.

**Softener B has been leaking since May 18.** The meter shows 9.0 thousand gallons a day going out, weekends and holidays included. It cost \$14,300 in FY2026 and would cost \$38,500 over a full year. The \$1,850 rebuild pays for itself in about 18 days.

**Second shift runs healthcare loads a third light.** First shift hangs three slings, 398 lb a load. Second shift hangs two, 266 lb, in the same washers, which fill to the same 1,035 gallons either way. That is about 1,790 extra loads a year. Rejects are no higher on the fuller loads. The scale second shift would need is in an office that gets locked at 3.

#### The recycling system: no

Sean, this is the one you want most, so here is the whole case. Recycling would recover about 9,200 thousand gallons a year, 45% of the plant's normal use. That is the biggest water cut on your list. We still say no, for two reasons.

- **It would break your discharge permit.** The City limits how strong your drain water is, not how much you send: 100 mg/L of oil and grease on any day. Your monthly samples pass because they are taken on Wednesdays, when no shop towels run. On towel days we calculate about 160. Recycling sends clean water back to the washers and puts the dirt down the sewer in far less water. As quoted, with your softener leak fixed, a towel day would reach about 320, and zinc would probably go over its limit too. Even with shop towel treatment running, an average day would be about 117. To stay legal you would also need to treat the whole plant's water, which brings the price to \$701,000.

- **It pays back in about 9 years, not under two.** The quote leaves out \$54,000 a year in running costs, which is on its own page 2. It guarantees 60%, not 65%, and only of the water that is not from towels. It counts the leak and the light loads as water to recycle. And it values water at \$15.13 a thousand gallons, when the next thousand you save is worth \$11.75. The \$245,100 a year becomes about \$53,600. The price is \$165,000 over the most we can lend, and we count membranes as lasting 10 years.

Summit Crossing also has to have city water in the last two baths of every load, and nobody has talked to them about reused water in the others.

**What to do instead:** filling the second-shift washers saves a fifth as much water for 3% of the price. Do not sign with Aquaturn or pay a deposit. If you want to look again, bring it back after twelve months of metered results, with treatment for the whole plant, the towel bypass piping and a trial on your own drains all in the price.

#### The whole list, yes or no

The five quotes total \$1,267,000 and claim \$502,300 a year, which is 82% of the whole \$614,588 utility bill. Recycling, heat recovery and ozone between them claim 240,100 therms of water heating. The plant burned 132,000. They are selling the same heat.

| **Item**                                        | **Answer** | **Quoted, \$ a year** | **Ours, \$ a year** | **Why**                                                                                                                                                                                                                                                                                                                           |
|-------------------------------------------------|------------|-----------------------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Recycling, \$465,000                        | **No**     | \$245,100             | \$53,600            | It would break the discharge permit, and it pays back in about 9 years. See the section above.                                                                                                                                                                                                                                    |
| 2\. Solar, \$492,000                            | **No**     | \$34,100              | \$17,900            | A kWh used on site saves 7 cents, not 12, and the plant is closed 30% of days. Payback is about 28 years with no tax credit. The quote counts on the 30% credit, but solar started after July 4, 2026 must be running by the end of 2027 to get it, and this would switch on in March 2028. It also has to wait for the new roof. |
| 3\. Ozone, \$168,000                            | **No**     | \$126,800             | \$21,400            | Summit Crossing requires 160 F for 25 minutes (section 6.2), so half the pounds are off limits without 90 days of tests and written approval. What is left pays back in about 8 years at best. The vendor's results come from nursing homes, hotels and athletic clubs.                                                           |
| 4\. Heat recovery, \$118,000                    | **Yes**    | \$75,100              | \$34,100            | The quote used 128 F from one washer dump. The vendor's own logger in the pit averaged 98.5 F. We also use the lower flow after the fixes, about 72,000 gallons a day. Payback 3.5 years before the rebate.                                                                                                                       |
| 5\. Dryer sensors, \$24,000                     | **Yes**    | \$21,200              | \$5,100             | The quote took 12% of all the gas in the plant. Dryers use 57,400 of the 238,800 therms. Payback 4.7 years before the rebate.                                                                                                                                                                                                     |
| Not on the list: shop towel treatment, \$66,000 | **Yes**    | None                  | -\$17,800           | Sean, you said you do not want this one. It is what makes the permit, and so the loan, possible.                                                                                                                                                                                                                                  |

##### Looked at and left out

- **The bigger SC-22:** costs \$52,000 more, drops debt coverage to 1.22x, and is not needed once towels are spread out. **Whole-plant treatment (DAF-100):** \$236,000 plus \$61,000 a year to treat water that already passes.

- **Dropping towels, or sending them to Toledo for good:** \$1.08 million of uniform revenue rides on the same routes, and Toledo would cost \$169,400 a year. After treatment costs, towels still contribute about \$49,900.

#### Order of work

| **When**     | **What**                                                                                                                                                                         | **What has to happen first**                                                                                               |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Nov 5 to 10  | Book Toledo for towels. Take the November outfall sample on Tuesday, November 10, with the plant running as it does now. Kekionga reports the result to the City whatever it is. | Toledo needs a week of notice. If the sample is over, the permit gives 24 hours to notify and 30 days to resample.         |
| Nov 16       | **Towel cap: 3 loads a day here, every day. The rest go to Toledo.**                                                                                                             | Keeps a heavy day at about 84 mg/L. If any sample reads over 90, send them all.                                            |
| Nov 17       | Fix softener B. Three slings on second shift. Move the scale display where both shifts can read it.                                                                              | The towel cap. Both changes take away water that has been thinning the oil.                                                |
| By Nov 30    | Switch detergent. File for the NIPSCO rebate by November 20.                                                                                                                     | Tell Summit Crossing and the hygiene certifier about the detergent.                                                        |
| Dec 1 to 4   | Send the SC-9 drawings and notice of changes to the City. Close the loan. Order the load cells.                                                                                  | Written permit disclosure to us. Two weeks of second-shift loads averaging 390 lb or better.                               |
| About Jan 15 | Order the SC-9.                                                                                                                                                                  | City sign-off (45 days).                                                                                                   |
| About Jan 18 | Order the TD-90 and the dryer sensors. **No order or deposit before this, or the rebate is lost.**                                                                               | City sign-off, the NIPSCO letter (30 days), and a Thermadrain guarantee in therms, sized on a month of flow at full loads. |
| About Apr 30 | SC-9 tested. Towels come home, up to 9 loads a day.                                                                                                                              | A passing outfall sample on a day with towels. First sludge load tested.                                                   |
| About May 17 | Everything running. The twelve months we report on start June 1, 2027.                                                                                                           | TD-90 takes 16 weeks from order.                                                                                           |

**The towel bridge costs Kekionga about \$417 a day, or \$49,000 through April.** It is not in the loan. If the City agrees to a written schedule (permit 4.4) that allows more loads here in the meantime, it will cost less.

#### The loan

| **Program guide**    | **Requires**                           | **This package**                                                                                                                                                                                 |                       |
|----------------------|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| Loan size            | \$300,000 or less                      | \$200,000 at 6.50%, 84 payments of \$2,970                                                                                                                                                       | Meets                 |
| Borrower share       | 10% in cash at closing                 | \$22,600, 10.2%                                                                                                                                                                                  | Meets                 |
| Debt coverage        | 1.25x                                  | (\$383,000 + 75% of \$55,666) / (\$301,200 + \$35,639) = 1.26x. Today it is 1.27x.                                                                                                               | Meets, barely         |
| Environmental result | 25% off water or 20% off emissions     | Emissions down 21.9%, 362 of 1,651 metric tons. Water down 9.2%, from 20,260 thousand gallons. This is the result we would report, measured June 2027 to May 2028 and adjusted if pounds change. | Meets on emissions    |
| Permit standing      | In compliance, or disclosed with a fix | On our calculation, Kekionga cannot certify compliance today. It discloses at closing. The towel rule and the SC-9 are the fix.                                                                  | Meets with disclosure |
| Rebates              | To principal, not a source             | About \$50,900 from NIPSCO, after the equipment is checked                                                                                                                                       | Meets                 |

**Terms for the term sheet**

- **Kekionga's cash goes in first:** the \$14,600 load cells at closing, then \$8,000 of the SC-9. Our first dollars, \$58,000 for the SC-9, go out after City sign-off. The last \$142,000 is for the TD-90 and sensors, once every condition in the January 18 row is met.

- **Thermadrain guarantees therms, not a percentage.** We count on 49,600 a year. Below 43,600 the package fails the emissions test, so we should not fund the TD-90 on a lower guarantee. Our figure is already 94% of the most heat the cold water feeding the heater could take, so Thermadrain has to confirm it, or pipe warmed water to the washers' cold side as well.

- **Overruns are Kekionga's.** There is no contingency in the \$222,600. A loan above about \$216,600 would fail the coverage test.

- **Monthly load weights by shift and meter readings to us.** If second shift gets only half way to first shift, coverage falls to 1.23x.

- **Proof of about \$73,000 in cash before closing:** the borrower share, softener B and Toledo. FY2026 left \$81,800 after debt payments, before tax. Counting the Toledo bill, coverage in the first year would be about 1.12x.

- **Notice to us if Summit Crossing does not renew.** It is 41% of revenue, and its agreement ends June 30, 2028, five years before this loan does. Without it FY2026 EBITDA would have been negative. It must give notice by December 31, 2027. No second advance before then.

#### What the trucks can say

Use this, if both conditions below are met when the wording is due on December 15:

[TABLE]

**Conditions:** (1) the last BuildPro HD is out of the building, and the supplier has confirmed in writing that nothing else you buy contains NPE; (2) the log shows both shifts at 390 lb or better on healthcare for two weeks. If either is not true by December 14, print the name and phone number only. After June 2028 you can add “We use \_\_% less natural gas than in 2026,” with the metered number. Any wording that names us comes to us first.

| **In your draft**            | **Verdict** | **Why**                                                                                                                                                                                                       |
|------------------------------|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Eco-friendly linen           | Drop        | It claims everything about you is good for the environment. Federal Trade Commission guidance says not to make broad claims like this, because nobody can prove them. Leaves on the truck say the same thing. |
| Powered by the sun           | Drop        | There are no panels. Even with them, the contract gives the solar company the renewable certificates for 15 years, so the claim would be theirs to make.                                                      |
| 65% less water               | Drop        | That is a brochure number for a system you are not buying. The package cuts 9%.                                                                                                                               |
| Chemical free                | Drop        | The plant uses about 126,000 lb of wash chemicals a year.                                                                                                                                                     |
| Good for Fort Wayne's rivers | Drop        | Not while towel days are over the sewer limit. Afterward, say what you did, as above.                                                                                                                         |

#### To confirm, and with whom

| **Who**                              | **What**                                                                                                                                                                 |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Benjamin, Marvin                     | Towels can be held safely in closed bags for a few days so some run daily. The load cell price, which is a year old, and its delivery time. The last day of BuildPro HD. |
| City Utilities, James Woods          | The towel-day sample result, the 45-day review, and an interim schedule. Kekionga should make this call, with its lawyer if it wants one.                                |
| Hoosier Clarifier                    | Drawings by December 1. Price held past January 7. The SC-9 can handle solvent in the towel water.                                                                       |
| Thermadrain                          | The therm guarantee above. Price held past December 29. The quote expires before the order date. Treated towel water goes back through the pit, so its heat counts.      |
| Supplier, Summit Crossing, certifier | BuildPro AE at \$1.87 a pound, same dose, no NPE. No objection on healthcare linen.                                                                                      |
| State environmental agency (IDEM)    | Solvent-wet towels. Federal rules want no free liquid in the bags when a shop hands them over.                                                                           |
| Kekionga's tax advisor               | That the solar credit is out of reach on this schedule.                                                                                                                  |
