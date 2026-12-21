# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lawley\_solar\_analysis.xlsx

[Open the file](output/Lawley_solar_analysis.xlsx) · Excel workbook, 111 KB

**Sheet: Summary**

| Lawley House solar hot water: analysis behind the March 19, 2026 memo |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All live. To test a gas price, change Inputs B5 and come back here |   |   |   |   |   |   |
| What it does |   |   |   |   |   |   |
| Per year, at Year 1 prices | Shawmut says, today | Our data, today | After repair | Change |   |   |
| Useful heat, MMBtu | 268.8 | 104.367 | 373.48 | 269.113 |   |   |
| Gas saved, therms | 3278 | 1288.48 | 4610.86 | 3322.39 |   |   |
| Gas saved, \$ |   | 1929.24 | 7693.96 | 5764.72 |   |   |
| Pump electricity, \$ |   | -364.265 | -488.991 | -124.725 |   |   |
| Shawmut service, \$ |   | -2400 | -2400 | 0 |   |   |
| NET, before certificates, \$ |   | -835.028 | 4804.97 | 5640 |   |   |
| Certificates at honest count, \$ (after over-issue is paid back) |   | 217.5 | 817.5 | 600 |   |   |
| The choices |   |   |   |   |   |   |
| Option | Price | Useful heat, MMBtu/yr | Net per year, \$ (Year 1, before certificates) | NPV to roof work | NPV against retiring (3A) | Who approves |
| Leave as is | 0 | 104.367 | -835.028 | -4099.85 | 1800.15 | - |
| REPAIR: 2A, 2B, 2C, 2F, 2H (recommended) | 20655 | 373.48 | 4804.97 | 7878.28 | 13778.3 | Walter |
| Retire in place (3A) | 5900 | 0 | 0 | -5900 | 0 | Walter |
| Retire and remove now (3B) | 47400 | 0 | 0 | -12467 | -6566.97 | Lender consent |
| Replace 40 collectors as quoted (Option 1) | 148600 | 174.18 | 555.216 | -144664 | -138764 | Lender consent |
| Option 1 plus 2B and 2C | 157530 | 385.34 | 5055.47 | -127675 | -121775 | Lender consent |
| Option 1 if Shawmut's 512 MMBtu were true | 148600 | 512 | 6574.44 | -110733 | -104833 | Lender consent |
| The order |   |   |   |   |   |   |
| Item | Price | Buy? |   |   |   |   |
| 2A  Reopen Bank 4, fix header joints, rebalance | 3350 | Yes |   |   |   |   |
| 2B  New check valve | 1480 | Yes |   |   |   |   |
| 2C  Recirc return back to the heaters | 6250 | Yes |   |   |   |   |
| 2D  Diverting valve (full price) | 10900 | No |   |   |   |   |
| 2E  Third 1,000 gal tank | 36800 | No |   |   |   |   |
| 2F  New glycol | 7400 | Yes |   |   |   |   |
| 2G  ECM pump | 6900 | No |   |   |   |   |
| 2H  Set up and verify meter | 975 | Yes |   |   |   |   |
| Mob.  Mobilization, one visit | 1200 | Yes |   |   |   |   |
| Order total | 20655 |   |   |   |   |   |
| Where to look |   |   |   |   |   |   |
| Inputs | Every price, rate and assumption |   |   |   |   |   |
| Today | Measured heat, therms and dollars by month |   |   |   |   |   |
| Meter and collectors | Why BM-1 reads high; why the collectors are fine |   |   |   |   |   |
| Heat losses | Where the heat goes; the January test |   |   |   |   |   |
| Gas check | The gas bills against our numbers |   |   |   |   |   |
| After repair | Model results and check against measured |   |   |   |   |   |
| Line items | Each Shawmut item, yes or no |   |   |   |   |   |
| Options compared | Cash flows and NPV |   |   |   |   |   |
| What if | Gas price and performance tables, break-evens |   |   |   |   |   |
| Certificates | Corrected quantities |   |   |   |   |   |
| Daily data / Notes | Data; method, assumptions, acceptance tests |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = type over it and everything recalculates. Start with the gas price change in B5. |   |   |   |
| Gas price | Value | Unit | Source / comment |
| Gas price change from today, all per-therm parts | 0 | % | CHANGE THIS to test a higher or lower gas price (for example 20% or -15%) |
| Distribution, Nov-Apr | 0.5872 | \$/therm | Gas account workbook, "Rates now in effect" |
| Distribution, May-Oct | 0.3624 | \$/therm | same |
| LDAF, all year | 0.3742 | \$/therm | same |
| Supply, Nov-Apr | 0.9356 | \$/therm | same; fixed contract through 4/2027, volumetric |
| Supply, May-Oct | 0.7514 | \$/therm | same |
| Price used, Nov-Apr | 1.897 | \$/therm | Only the per-therm parts. The \$184.25/month customer charge is paid with or without solar |
| Price used, May-Oct | 1.488 | \$/therm | same |
| Money rules | Value | Unit | Source / comment |
| Discount rate, nominal | 0.06 | %/yr | D. Elliott email 3/9/2026. End-of-year cash flows |
| Escalation: gas, electricity, service | 0.03 | %/yr | same. Year 1 (June 2026 - May 2027) is taken at today's prices; escalation starts in Year 2 |
| Years of service before the roof work | 6 | years | Capital plan rev. 1/22/2026: main roof starts June 2032, collectors must come off, no reinstall carried. June 2026 - May 2032 = 6 years (max 10 in this workbook) |
| Electricity, all in | 0.287 | \$/kWh | D. Elliott email |
| Shawmut service agreement | 2400 | \$/yr | D. Elliott email. Stays if the system runs, dropped if it is retired |
| Certificate price, net | 7.5 | \$ each | BTC-0388 statement, from Q1 2025. Held flat, no escalation |
| MMBtu per certificate | 3.412 | MMBtu | same |
| Earlier over-issued certificates, placeholder | 35 | certificates | ASSUMED, for 9/2022 - 3/2024. Not on the statement we have. Replace when Baystate sends the early statements |
| Walter's signature limit | 25000 | \$ | D. Elliott email. Above this: reserve draw, lender consent, 90-120 days |
| 2032 collector take-down already in capital plan | 41500 | \$ (2026) | Capital plan. Spent in every case, so left out of every option except 3B (which avoids it) |
| Plant data | Value | Unit | Source / comment |
| Heater efficiency on saved heat | 0.81 |   | Slope of 12 gas bills against heater load (sheet Gas check) = 81%. Balancer measured 80.5-81.1% combustion. Nameplate 82% |
| Recirculation flow | 12.2 | gpm | Balancer report 25-1187, measured twice. P-2 runs constantly. (Heater load values on Daily data are fixed at 12.2) |
| Water heat constant | 8.33 | Btu/gal-F | Same for cold and recirc water. Using hot-water density for recirc would raise useful heat about 4 MMBtu/yr |
| Solar pump P-1 power now | 0.62 | kW | Balancer report, measured at 31 gpm |
| Solar pump power at 40 gpm | 0.7 | kW | ASSUMED. More flow with Bank 4 open, so a little more power |
| Glycol strength | 48 | % vol | Mystic lab report 2/24/2026 |
| Tank and pipe standing loss | 73.5 | Btu/h-F | From our own data: tank heat balance over the 100 hours in January 2026 when the solar loop was valved shut |
| Performance after repair against model | 1 | % | 100% = model result. Lower it to see what happens if the repair under-delivers |
| Largest share of pump power a 2G pump could save | 0.6 | % | ASSUMED, generous |
| Shawmut prices, P26-0318 | Price | Unit | Description |
| Option 1 | 148600 | \$ | Replace 40 collectors. Interior piping not changed |
| Mobilization | 1200 | \$ | One charge for any set of Option 2 items done in one visit |
| 2A | 3350 | \$ | Array leak repairs, all banks back in service, rebalance |
| 2B | 1480 | \$ | New soft-seat spring check valve CV-1 |
| 2C | 6250 | \$ | Recirc return back to heater inlet, set up TV-1 |
| 2D | 10900 | \$ | Instead of 2C: motorized diverting valve |
| 2E | 36800 | \$ | Third 1,000 gal tank |
| 2F | 7400 | \$ | Flush and recharge glycol |
| 2G | 6900 | \$ | ECM pump |
| 2H | 975 | \$ | Set up and verify meter BM-1 |
| 3A | 5900 | \$ | Retire: drain, cap, bypass tanks, recirc back to heaters |
| 3B | 47400 | \$ | 3A plus remove collectors and racks now |

**Sheet: Today**

| What the system does for us today |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Measured, March 2025 - February 2026, priced at the rates on Inputs |   |   |   |   |   |   |   |   |   |   |   |   |
| Useful heat = heat the cold water picks up in the solar tanks, minus the heat the recirculation water loses in them. This is what the gas heaters did not have to make. Below zero means the solar system made the gas heaters work harder. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Gas season | BM-1 reading, MMBtu | BM-1 corrected for glycol | Cold water heated in tanks, MMBtu | Recirc water cooled in tanks, MMBtu | USEFUL HEAT, MMBtu | Therms saved | \$/therm | Gas \$ saved | P-1 hours | P-1 kWh | P-1 \$ |
| 2025-03-01 | Peak | 22.764 | 20.7524 | 59.1861 | -51.941 | 7.2451 | 89.4456 | 1.897 | 169.678 | 163.6 | 101.432 | 29.111 |
| 2025-04-01 | Peak | 23.417 | 21.3477 | 52.8034 | -43.8081 | 8.9953 | 111.054 | 1.897 | 210.669 | 176.7 | 109.554 | 31.442 |
| 2025-05-01 | Off-peak | 26.64 | 24.2858 | 50.5644 | -36.2645 | 14.3 | 176.543 | 1.488 | 262.695 | 205.8 | 127.596 | 36.6201 |
| 2025-06-01 | Off-peak | 29.137 | 26.5622 | 41.8039 | -22.4652 | 19.3387 | 238.749 | 1.488 | 355.259 | 212.55 | 131.781 | 37.8211 |
| 2025-07-01 | Off-peak | 31.761 | 28.9543 | 35.5055 | -14.3526 | 21.1529 | 261.147 | 1.488 | 388.586 | 213.15 | 132.153 | 37.9279 |
| 2025-08-01 | Off-peak | 34.142 | 31.1249 | 35.0396 | -10.7694 | 24.2701 | 299.631 | 1.488 | 445.852 | 239.625 | 148.567 | 42.6389 |
| 2025-09-01 | Off-peak | 27.235 | 24.8283 | 35.1887 | -20.0745 | 15.1142 | 186.595 | 1.488 | 277.654 | 176.7 | 109.554 | 31.442 |
| 2025-10-01 | Off-peak | 21.563 | 19.6575 | 41.6586 | -33.8419 | 7.8167 | 96.5026 | 1.488 | 143.596 | 155.65 | 96.503 | 27.6964 |
| 2025-11-01 | Peak | 12.596 | 11.4829 | 45.3047 | -48.6149 | -3.3103 | -40.8674 | 1.897 | -77.5255 | 135.25 | 83.855 | 24.0664 |
| 2025-12-01 | Peak | 10.465 | 9.5402 | 53.3155 | -59.7262 | -6.4107 | -79.1441 | 1.897 | -150.136 | 118.5 | 73.47 | 21.0859 |
| 2026-01-01 | Peak | 12.062 | 10.9961 | 58.1464 | -62.4152 | -4.2688 | -52.7011 | 1.897 | -99.974 | 113 | 70.06 | 20.1072 |
| 2026-02-01 | Peak | 16.981 | 15.4804 | 54.2592 | -54.136 | 0.1232 | 1.5208 | 1.897 | 2.885 | 136.6 | 84.692 | 24.3066 |
| Year |   | 268.763 | 245.013 | 562.776 | -458.41 | 104.367 | 1288.48 |   | 1929.24 | 2047.12 | 1269.22 | 364.265 |
| Is it saving us money? |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   |   |   | 1929.24 |   |   |   |   |   |   |   |   |
| Pump electricity |   |   |   | -364.265 |   |   |   |   |   |   |   |   |
| Shawmut service agreement |   |   |   | -2400 |   |   |   |   |   |   |   |   |
| Net before certificates |   |   |   | -835.028 |   |   |   |   |   |   |   |   |
| Certificates we could honestly have earned in this year |   |   |   | 217.5 |   |   |   |   |   |   |   |   |
| Net with honest certificates |   |   |   | -617.528 |   |   |   |   |   |   |   |   |
| Against what Shawmut says |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Shawmut | Our data | Ours / theirs |   |   |   |   |   |   |
| Heat, MMBtu/yr |   |   |   | 268.8 | 104.367 | 0.3883 |   |   |   |   |   |   |
| Gas saved, therms/yr |   |   |   | 3278 | 1288.48 | 0.3931 |   |   |   |   |   |   |
| How sure are we: useful heat is a small difference between two large numbers. A 2% error in recirc flow moves it 9 MMBtu, and a 0.4 F sensor error can move it about 25. We read it as 104, give or take 25. The balance on sheet Heat losses gets to the same number by a separate route. At the top of … |   |   |   |   |   |   |   |   |   |   |   |   |
| High-end check: net before certificates at +25 MMBtu |   |   |   |   |   | -372.897 |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Meter and collectors**

| Is the meter right, and are the collectors worn out? |   |   |   |   |
|---|---|---|---|---|
| 1. BM-1 is set for plain water. The loop holds 48% propylene glycol. |   |   |   |   |
| O&amp;M manual section 6 data | 45% glycol | 50% glycol | At our strength | Comment |
| Density at 120 F, lb/ft3 | 63.7 | 64 | 63.88 |   |
| Density at 160 F, lb/ft3 | 62.8 | 63 | 62.92 |   |
| Specific heat at 120 F, Btu/lb-F | 0.898 | 0.879 | 0.8866 |   |
| Specific heat at 160 F, Btu/lb-F | 0.914 | 0.898 | 0.9044 |   |
| Temperature at flow meter (energy-weighted), F |   |   | 124.5 | From trend, TT-2 while pumping. Flow meter sits in the return line |
| Mean loop temperature (energy-weighted), F |   |   | 129.5 | From trend, average of TT-1 and TT-2 |
| Glycol heat per gallon-F |   |   | 7.5939 |   |
| Meter setting, per gallon-F (8.33 x 1.000) |   |   | 8.33 | BM-1 config export: media 01 WATER, factory default, never changed |
| Correction factor |   |   | 0.9116 | Meter reads about 10% high, every reading since 9/13/2022 |
| 2. Shawmut's "76% of rated", rebuilt |   |   |   |   |
| Step | Output | Rated | % of rated | What changed |
| a. Shawmut's comparison | 268.763 | 354.263 | 0.7587 | Meter as read, against 40 collectors. We get the same 354 they did |
| b. Correct the meter for glycol | 245.013 | 354.263 | 0.6916 | Heat really collected |
| c. Count only the 30 collectors that are open | 245.013 | 265.697 | 0.9221 | Bank 4 was valved off 10/15/2024 (ticket SL-3615) and never reopened. Flow fell from 40 to 31 gpm and stayed there |
| d. Allow for the angle of the sun | 245.013 | 253.267 | 0.9674 | O&amp;M manual section 4 incidence angle factor, left out by Shawmut |
| Result: the 30 open collectors give about 97% of their 2011 catalog rating. The missing output is the closed bank and the wrong meter setting, not worn coatings. New collectors (rated intercept 0.735 against 0.706) would add only about 4% at the glass. The rating equation uses pump-on intervals … |   |   |   |   |

**Sheet: Heat losses**

| Where the collected heat goes |   |   |   |   |
|---|---|---|---|---|
| Two separate routes to the same answer |   |   |   |   |
| Balance for the year, MMBtu |   |   |   |   |
| BM-1 as read | 268.763 |   |   |   |
| Less: meter set for water, loop is glycol | -23.7504 |   |   | Meter and collectors |
| Heat really collected | 245.013 |   |   |   |
| Less: lost back through the roof when the pump is off | -121.83 |   |   | Estimated from the night test below |
| Less: lost from tanks and pipes to the basement | -19.0077 |   |   | Standing loss measured while the loop was shut, 1/12-1/16/2026 |
| Expected useful heat | 104.174 |   |   |   |
| Useful heat measured at the tanks (sheet Today) | 104.367 |   |   | Independent measurement |
| Difference | -0.192 |   |   | The closeness is partly luck; treat the two as agreeing within about 10 |
| Night test: tank heat loss, midnight to 4 am, Btu/h |   |   |   |   |
|   | Valves open, as it runs | Valves shut 1/13-1/16 | Reduction | Comment |
| All nights in the year | 30027.9 | 4213.29 | 0.8597 |   |
| December through February only | 38301.4 | 4213.29 | 0.89 | Closest comparison: same cold weather |
| Average tank-minus-outdoor temperature, F (all nights) | 59.8772 | 82.5289 |   | The shut nights were colder than average, yet lost far less |
| What is happening: on 2/6/2024 the inside of check valve CV-1 was taken out to stop a pipe noise (ticket SL-3517). With the pump off, warm glycol now rises to the cold roof and falls back through the tank coils all night. The flow is too slow for the flow meter (it reads zero below 3 gpm) and runs … |   |   |   |   |
| Night roof loss estimate: fitted line through 360 open-valve nights, loss = 522 x (lower tank temp minus outdoor) - 3,859 Btu/h after standing loss, r2 = 0.99. Applied to every interval with the pump off, less the warming effect of any sun on the collectors. |   |   |   |   |
| Why it costs gas: on 9/20/2023 the building recirculation return was moved from the heater inlet to the solar tank inlet (ticket SL-3465), against drawing M-501. Water the gas heaters already warmed to 116 F now flows through the solar tanks around the clock at 12 gpm. When the tanks are cooler … |   |   |   |   |

**Sheet: Gas check**

| Does the gas meter agree? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Account 4471-0417-03 serves only WH-1 and WH-2 |   |   |   |   |   |   |   |
| From | To | Days | Therms billed | Heater load from BAS, MMBtu | Therms / day | Load / day, therms of heat | Predicted therms / day |
| 2025-03-03 | 2025-04-02 | 30 | 1341 | 106.305 | 44.7 | 35.4349 | 44.7075 |
| 2025-04-02 | 2025-05-05 | 33 | 1349 | 106.723 | 40.8788 | 32.3402 | 40.8798 |
| 2025-05-05 | 2025-06-05 | 31 | 1108 | 87.4043 | 35.7419 | 28.1949 | 35.7526 |
| 2025-06-05 | 2025-07-01 | 26 | 799 | 62.7221 | 30.7308 | 24.1239 | 30.7172 |
| 2025-07-01 | 2025-08-01 | 31 | 881 | 69.0883 | 28.4194 | 22.2865 | 28.4447 |
| 2025-08-01 | 2025-09-03 | 33 | 869 | 67.8714 | 26.3333 | 20.5671 | 26.3179 |
| 2025-09-03 | 2025-10-03 | 30 | 952 | 74.7967 | 31.7333 | 24.9322 | 31.717 |
| 2025-10-03 | 2025-11-02 | 30 | 1082 | 85.3755 | 36.0667 | 28.4585 | 36.0786 |
| 2025-11-02 | 2025-12-02 | 30 | 1304 | 103.303 | 43.4667 | 34.4343 | 43.4699 |
| 2025-12-02 | 2026-01-05 | 34 | 1670 | 132.643 | 49.1176 | 39.0127 | 49.1328 |
| 2026-01-05 | 2026-02-01 | 27 | 1358 | 107.867 | 50.2963 | 39.9507 | 50.293 |
| 2026-02-01 | 2026-02-28 | 27 | 1329 | 105.473 | 49.2222 | 39.064 | 49.1962 |
| Total |   | 362 | 14042 | 1109.57 |   |   |   |
| Therms burned per therm of heat (slope) |   |   |   | 1.2369 |   |   |   |
| Burner standing use, therms/day (intercept) |   |   |   | 0.8791 |   |   |   |
| Fit, r2 |   |   |   | 1 |   |   |   |
| Efficiency on each added or saved therm = 1/slope |   |   |   | 0.8085 |   |   |   |
| Prior year (3/2024-2/2025), therms |   |   |   | 14073 |   |   |   |
| Reading: the heater load we calculate from flow and temperature explains the gas bills almost exactly, so the recirc flow and tank temperatures behind the useful-heat number are sound. It also shows 81% is the right efficiency to price a saved therm. Comparing one year's bill with the other cannot … |   |   |   |   |   |   |   |

**Sheet: After repair**

| What we get once it is fixed: model results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Useful heat, MMBtu. Values from the simulation described in Notes; totals and dollars are live |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Jan | Feb | Year | P-1 hours |
| As is (model) | 7.13 | 8.48 | 13.32 | 18.19 | 19.66 | 23.48 | 14.64 | 7.6 | -3.38 | -6.57 | -4.78 | 0.18 | 97.95 | 2022 |
| 2A | 12.63 | 14.05 | 19.6 | 24.51 | 25.09 | 30.59 | 20.19 | 12.59 | 0.07 | -3.69 | -1.02 | 4.55 | 159.16 | 2043 |
| 2B | 19.38 | 19.79 | 22.4 | 24.45 | 26.38 | 28.74 | 22.88 | 17.98 | 10.16 | 8.11 | 11.26 | 14.39 | 225.92 | 1999 |
| 2C | 27.81 | 26.36 | 29.07 | 29.75 | 29.34 | 32.7 | 25.94 | 22.3 | 15.2 | 14.85 | 18.14 | 20.47 | 291.93 | 2473 |
| 2A+2B | 24.89 | 25.38 | 28.67 | 30.95 | 31.99 | 36.15 | 28.63 | 23.05 | 13.56 | 10.95 | 14.99 | 18.72 | 287.93 | 2015 |
| 2A+2C | 34.04 | 32.39 | 35.55 | 35.4 | 33.38 | 37.57 | 30.72 | 27.41 | 19.1 | 18.73 | 22.69 | 25.47 | 352.45 | 2477 |
| 2B+2C | 29.2 | 27.6 | 29.92 | 30.31 | 30.49 | 33.5 | 27.54 | 24.01 | 17.43 | 16.72 | 20.48 | 22.6 | 309.8 | 2450 |
| 2A+2B+2C | 35.73 | 33.93 | 36.68 | 36.48 | 34.61 | 38.72 | 32.54 | 29.48 | 21.54 | 20.77 | 25.2 | 27.8 | 373.48 | 2434 |
| 2A+2B+2D | 36.08 | 34.41 | 37.51 | 38.27 | 39.07 | 42.53 | 35.11 | 30.17 | 21.54 | 20.77 | 25.2 | 27.83 | 388.49 | 2496 |
| 2A+2B+2C+2E | 37.23 | 34.97 | 37.75 | 37.91 | 36.26 | 40.78 | 34.24 | 30.6 | 22.43 | 21.33 | 26.34 | 28.97 | 388.81 | 2344 |
| Option 1 as quoted | 14.11 | 15.5 | 21.17 | 25.92 | 26 | 32 | 21.3 | 13.78 | 1.13 | -2.7 | 0.14 | 5.83 | 174.18 | 2072 |
| Option 1 + 2B + 2C | 37.06 | 35.25 | 38 | 37.41 | 35.23 | 39.36 | 33.18 | 30.53 | 22.44 | 21.68 | 26.28 | 28.92 | 385.34 | 2439 |
| \$/therm by month | 1.897 | 1.897 | 1.488 | 1.488 | 1.488 | 1.488 | 1.488 | 1.488 | 1.897 | 1.897 | 1.897 | 1.897 |   |   |
| Gas dollars saved per year against no solar at all |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Jan | Feb | Year \$ | Therms |
| As is (model) | 166.983 | 198.6 | 244.693 | 334.157 | 361.161 | 431.336 | 268.942 | 139.615 | -79.1588 | -153.868 | -111.946 | 4.2156 | 1804.73 | 1209.26 |
| 2A | 295.791 | 329.048 | 360.059 | 450.258 | 460.913 | 561.95 | 370.898 | 231.283 | 1.6394 | -86.4189 | -23.8881 | 106.56 | 3058.09 | 1964.94 |
| 2B | 453.875 | 463.477 | 411.496 | 449.156 | 484.61 | 527.964 | 420.314 | 330.299 | 237.945 | 189.934 | 263.706 | 337.01 | 4569.79 | 2789.14 |
| 2C | 651.303 | 617.345 | 534.027 | 546.519 | 538.987 | 600.711 | 476.527 | 409.659 | 355.98 | 347.783 | 424.834 | 479.402 | 5983.08 | 3604.07 |
| 2A+2B | 582.918 | 594.393 | 526.678 | 568.563 | 587.668 | 664.089 | 525.944 | 423.437 | 317.572 | 256.446 | 351.062 | 438.418 | 5837.19 | 3554.69 |
| 2A+2C | 797.208 | 758.566 | 653.067 | 650.311 | 613.203 | 690.175 | 564.338 | 503.532 | 447.317 | 438.652 | 531.394 | 596.501 | 7244.26 | 4351.23 |
| 2B+2C | 683.857 | 646.385 | 549.641 | 556.806 | 560.113 | 615.407 | 505.92 | 441.073 | 408.206 | 391.578 | 479.637 | 529.286 | 6367.91 | 3824.69 |
| 2A+2B+2C | 836.788 | 794.632 | 673.825 | 670.151 | 635.798 | 711.301 | 597.772 | 541.558 | 504.462 | 486.428 | 590.178 | 651.069 | 7693.96 | 4610.86 |
| 2A+2B+2D | 844.985 | 805.874 | 689.073 | 703.034 | 717.73 | 781.292 | 644.984 | 554.234 | 504.462 | 486.428 | 590.178 | 651.772 | 7974.04 | 4796.17 |
| 2A+2B+2C+2E | 871.917 | 818.989 | 693.481 | 696.421 | 666.11 | 749.144 | 629.001 | 562.133 | 525.305 | 499.543 | 616.876 | 678.47 | 8007.39 | 4800.12 |
| Option 1 as quoted | 330.453 | 363.006 | 388.901 | 476.16 | 477.63 | 587.852 | 391.289 | 253.144 | 26.4643 | -63.2333 | 3.2788 | 136.537 | 3371.48 | 2150.37 |
| Option 1 + 2B + 2C | 867.936 | 825.546 | 698.074 | 687.236 | 647.188 | 723.058 | 609.529 | 560.847 | 525.539 | 507.74 | 615.471 | 677.299 | 7945.46 | 4757.28 |
| Does the model match what was measured? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As it ran, 3/2025-2/2026 | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Jan | Feb | Year |   |
| Collected heat, model | 21.2 | 21.63 | 24.27 | 26.36 | 28.5 | 30.73 | 24.9 | 19.87 | 11.88 | 9.79 | 11.26 | 15.94 | 246.33 |   |
| Collected heat, measured | 20.7524 | 21.3477 | 24.2858 | 26.5622 | 28.9543 | 31.1249 | 24.8283 | 19.6575 | 11.4829 | 9.5402 | 10.9961 | 15.4804 | 245.013 |   |
| Useful heat, model | 7.13 | 8.48 | 13.32 | 18.19 | 19.66 | 23.48 | 14.64 | 7.6 | -3.38 | -6.57 | -4.37 | 0.18 | 98.36 |   |
| Useful heat, measured | 7.2451 | 8.9953 | 14.3 | 19.3387 | 21.1529 | 24.2701 | 15.1142 | 7.8167 | -3.3103 | -6.4107 | -4.2688 | 0.1232 | 104.367 |   |
| Tank outlet temperature, typical miss: 1.2 F |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Does the answer depend on how the model layers the tank? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Useful heat, MMBtu/yr | 2 layers (used) | 4 layers | 6 layers | 12 layers |   |   |   |   |   |   |   |   |   |   |
| As is (model) | 97.9 | 91.3 | 99.8 | 97.6 |   |   |   |   |   |   |   |   |   |   |
| 2A+2B | 287.9 | 276.8 | 290.2 | 285.7 |   |   |   |   |   |   |   |   |   |   |
| 2A+2C | 352.4 | 351.4 | 360.3 | 353.8 |   |   |   |   |   |   |   |   |   |   |
| 2B+2C | 309.8 | 305.1 | 304.7 | 296.8 |   |   |   |   |   |   |   |   |   |   |
| 2A+2B+2C | 373.5 | 370 | 371.7 | 363.1 |   |   |   |   |   |   |   |   |   |   |
| 2A+2B+2D | 388.5 | 383.1 | 391.8 | 386.8 |   |   |   |   |   |   |   |   |   |   |
| 2A+2B+2C+2E | 388.8 | 384.3 | 391.9 | 388.3 |   |   |   |   |   |   |   |   |   |   |
| Option 1 as quoted | 174.2 | 162.3 | 177.5 | 172.8 |   |   |   |   |   |   |   |   |   |   |
| No. The repaired system lands at 363 to 374 in every version. The design estimate of 512 cannot be reached: it assumed 5,400 gal/day of hot water and the building uses about 3,670. Case names are Shawmut item numbers. 2D replaces 2C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Line items**

| Shawmut proposal, line by line |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each item judged by what it adds to the recommended package, over the years left before the roof work |   |   |   |   |   |   |   |   |   |   |
| Item | What it is | Price | Shawmut says | Adds alone, to today's system, MMBtu/yr | Adds to the recommended set, MMBtu/yr | Worth per year, \$ (Year 1) | Worth over service life, \$ (PV) | PV less price, \$ | Buy? | Why |
| 2A | Reopen Bank 4, fix header joints, rebalance | 3350 | No savings | 61.21 | 63.68 | 1273.02 | 6714.74 | 3364.74 | Yes | Puts 10 of 40 collectors back to work. Shut since 10/15/2024. Best return in the proposal. |
| 2B | New check valve | 1480 | Housekeeping, no savings | 127.97 | 21.03 | 458.337 | 2417.58 | 937.581 | Yes | On its own it would more than double today's useful heat. Once 2C is done most of that gain overlaps, and on energy alone 2B is close to break-even (the four model versions give 8 to 21 MMBtu). Also needed so the meter can be trusted for certificates, and so freezing glycol from the roof cannot … |
| 2C | Recirc return back to the heaters | 6250 | Not recommended | 193.98 | 85.55 | 1772.6 | 9349.87 | 3099.87 | Yes | The largest single fix: on its own it would nearly triple useful heat. Stops gas-heated water being cooled in the solar tanks and lets the collectors work on cold water. Returns piping to drawing M-501. |
| 2D | Diverting valve instead of 2C | 4650 | +27 MMBtu/yr | n/a | 15.01 | 267.626 | 1411.64 | -3238.36 | No | Extra over 2C shown (price and savings). 2C gets nearly all of it. Even Shawmut's 27 MMBtu would not repay the added \$4,650 by 2032. One more motorized part to fail. |
| 2E | Third 1,000 gal tank | 36800 | +40 MMBtu/yr | n/a | 15.33 | 331.51 | 1748.61 | -35051.4 | No | Building uses a third less hot water than the 2011 design assumed. The two tanks we have are enough. |
| 2F | New glycol | 7400 | Can wait | 0 | 0 | 0 | 0 | -7400 | Yes | The lab's -24 F is freeze protection only. The corrosion protection is used up: pH 6.6 (new 9-10, was 8.6 in 2021), reserve alkalinity 2.1 (new 12 minimum), brown, with breakdown acids. Shawmut changed Savin Terrace at pH 6.7. The loop is opened for 2A anyway. This is protection, not savings. |
| 2G | ECM pump | 6900 | 1,900 kWh/yr | n/a | n/a | 293.394 | 1547.56 | -5352.44 | No | P-1 used about 1,270 kWh in the whole year, so it cannot save 1,900. Worth shown assumes a generous 60% cut. |
| 2H | Set up and verify meter | 975 | Optional, reads normally | n/a | n/a | 817.5 | 3188.61 | 2213.61 | Yes | Meter is set for water and reads about 10% high. Worth shown is the certificate income it protects, after paying back over-issued ones. Also gives us the proof that the repair worked. |
| Mob. | Mobilization, one visit | 1200 |   |   |   |   |   |   | Yes | One charge because all items are done together |
|   | RECOMMENDED ORDER | 20655 |   |   |   |   |   |   |   |   |
|   | Left under the approval limit | 4345 |   |   |   |   |   |   |   |   |
|   | Inside Walter's signature? | Yes |   |   |   |   |   |   |   |   |
| Savings do not add up the way Shawmut says ("may be added together"): each repair fixes part of the same loss. Columns E and F show how different they are. Changing Yes/No in column J changes the order total only, not the heat model. |   |   |   |   |   |   |   |   |   |   |
| Every combination of 2A, 2B and 2C (each with 2F, 2H and mobilization) |   |   |   |   |   |   |   |   |   |   |
|   | Package | Price |   | Useful heat, MMBtu/yr | Gas saved, \$/yr | Net after pump and service, \$/yr | PV over service life | PV less price, \$ | Best? |   |
|   | 2A | 12925 |   | 159.16 | 3058.09 | 247.653 | 1306.29 | -11618.7 |   |   |
|   | 2B | 11055 |   | 225.92 | 4569.79 | 1814.09 | 9568.71 | -1486.29 |   |   |
|   | 2C | 15825 |   | 291.93 | 5983.08 | 3143.03 | 16578.5 | 753.474 |   |   |
|   | 2A+2B | 14405 |   | 287.93 | 5837.19 | 3032.37 | 15994.8 | 1589.79 |   |   |
|   | 2A+2C | 19175 |   | 352.45 | 7244.26 | 4346.63 | 22927.1 | 3752.08 |   |   |
|   | 2B+2C | 17305 |   | 309.8 | 6367.91 | 3531.96 | 18629.9 | 1324.92 |   |   |
|   | 2A+2B+2C | 20655 |   | 373.48 | 7693.96 | 4804.97 | 25344.7 | 4689.67 | Best |   |
| Certificates left out here. If Bank 4 turns out to be beyond repair, the package is the 2B+2C line. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options compared**

| The choices side by side |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cash flows against having no solar at all. Discount rate, escalation and years of service come from Inputs |   |   |   |   |   |   |   |   |   |   |   |
| Year | Today | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 12 months ending May | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 |
| In service (1) or not (0) |   | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Price factor |   | 1 | 1.03 | 1.0609 | 1.0927 | 1.1255 | 1.1593 | 1.1941 | 1.2299 | 1.2668 | 1.3048 |
| Discount factor | 1 | 0.9434 | 0.89 | 0.8396 | 0.7921 | 0.7473 | 0.705 | 0.6651 | 0.6274 | 0.5919 | 0.5584 |
| PV of \$1 a year, escalated, over service life | 5.2747 |   |   |   |   |   |   |   |   |   |   |
| A. Leave it as it is |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 1929.24 | 1987.12 | 2046.73 | 2108.13 | 2171.37 | 2236.52 | 0 | 0 | 0 | 0 |
| Pump electricity |   | -364.265 | -375.193 | -386.449 | -398.043 | -409.984 | -422.284 | 0 | 0 | 0 | 0 |
| Service agreement |   | -2400 | -2472 | -2546.16 | -2622.54 | -2701.22 | -2782.26 | 0 | 0 | 0 | 0 |
| Certificates, after paying back over-issue |   | 0 | 0 | 0 | 0 | 202.5 | 217.5 | 0 | 0 | 0 | 0 |
| Price and one-time items | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | 0 | -835.028 | -860.078 | -885.881 | -912.457 | -737.331 | -750.526 | 0 | 0 | 0 | 0 |
| NET PRESENT VALUE | -4099.85 |   |   |   |   |   |   |   |   |   |   |
| B. Repair: 2A + 2B + 2C + 2F + 2H (recommended) |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 7693.96 | 7924.78 | 8162.52 | 8407.4 | 8659.62 | 8919.41 | 0 | 0 | 0 | 0 |
| Pump electricity |   | -488.991 | -503.66 | -518.77 | -534.333 | -550.363 | -566.874 | 0 | 0 | 0 | 0 |
| Service agreement |   | -2400 | -2472 | -2546.16 | -2622.54 | -2701.22 | -2782.26 | 0 | 0 | 0 | 0 |
| Certificates, after paying back over-issue |   | 0 | 750 | 817.5 | 817.5 | 817.5 | 817.5 | 0 | 0 | 0 | 0 |
| Price and one-time items | -20655 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -20655 | 4804.97 | 5699.12 | 5915.09 | 6068.02 | 6225.54 | 6387.78 | 0 | 0 | 0 | 0 |
| NET PRESENT VALUE | 7878.28 |   |   |   |   |   |   |   |   |   |   |
| C. Retire in place: 3A |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pump electricity |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Service agreement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Certificates, after paying back over-issue |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Price and one-time items | -5900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -5900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NET PRESENT VALUE | -5900 |   |   |   |   |   |   |   |   |   |   |
| D. Retire and remove now: 3B (2032 take-down then not needed) |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pump electricity |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Service agreement |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Certificates, after paying back over-issue |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Price and one-time items | -47400 | 0 | 0 | 0 | 0 | 0 | 49553.2 | 0 | 0 | 0 | 0 |
| Net cash flow | -47400 | 0 | 0 | 0 | 0 | 0 | 49553.2 | 0 | 0 | 0 | 0 |
| NET PRESENT VALUE | -12467 |   |   |   |   |   |   |   |   |   |   |
| E. New collectors as quoted: Option 1 |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 3371.48 | 3472.62 | 3576.8 | 3684.11 | 3794.63 | 3908.47 | 0 | 0 | 0 | 0 |
| Pump electricity |   | -416.265 | -428.753 | -441.615 | -454.864 | -468.51 | -482.565 | 0 | 0 | 0 | 0 |
| Service agreement |   | -2400 | -2472 | -2546.16 | -2622.54 | -2701.22 | -2782.26 | 0 | 0 | 0 | 0 |
| Certificates, after paying back over-issue |   | 0 | 0 | 217.5 | 367.5 | 367.5 | 367.5 | 0 | 0 | 0 | 0 |
| Price and one-time items | -148600 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -148600 | 555.216 | 571.872 | 806.529 | 974.199 | 992.4 | 1011.15 | 0 | 0 | 0 | 0 |
| NET PRESENT VALUE | -144664 |   |   |   |   |   |   |   |   |   |   |
| F. New collectors plus the two repairs they leave out (2B, 2C, mobilization) |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 7945.46 | 8183.83 | 8429.34 | 8682.22 | 8942.69 | 9210.97 | 0 | 0 | 0 | 0 |
| Pump electricity |   | -489.995 | -504.695 | -519.836 | -535.431 | -551.494 | -568.039 | 0 | 0 | 0 | 0 |
| Service agreement |   | -2400 | -2472 | -2546.16 | -2622.54 | -2701.22 | -2782.26 | 0 | 0 | 0 | 0 |
| Certificates, after paying back over-issue |   | 0 | 750 | 817.5 | 817.5 | 817.5 | 817.5 | 0 | 0 | 0 | 0 |
| Price and one-time items | -157530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -157530 | 5055.47 | 5957.13 | 6180.85 | 6341.75 | 6507.47 | 6678.17 | 0 | 0 | 0 | 0 |
| NET PRESENT VALUE | -127675 |   |   |   |   |   |   |   |   |   |   |
| G. New collectors if Shawmut's 512 MMBtu were true |   |   |   |   |   |   |   |   |   |   |   |
| Gas saved |   | 9464.43 | 9748.37 | 10040.8 | 10342 | 10652.3 | 10971.9 | 0 | 0 | 0 | 0 |
| Pump electricity |   | -489.995 | -504.695 | -519.836 | -535.431 | -551.494 | -568.039 | 0 | 0 | 0 | 0 |
| Service agreement |   | -2400 | -2472 | -2546.16 | -2622.54 | -2701.22 | -2782.26 | 0 | 0 | 0 | 0 |

… (6 more rows in the original file)

**Sheet: What if**

| What if gas prices or performance come in different? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live. Net present value over the service life, on top of any change made on Inputs |   |   |   |   |   |   |   |
| Repair (option B): net present value |   |   |   |   |   |   |   |
| Performance against model  \|  Gas price change | -0.4 | -0.2 | 0 | 0.2 | 0.4 |   | Certificate PV |
| 0.6 | -19685.4 | -14815.5 | -9945.49 | -5075.51 | -205.531 |   | 1598.11 |
| 0.7 | -16852.8 | -11171.2 | -5489.55 | 192.095 | 5873.74 |   | 1995.73 |
| 0.8 | -14020.2 | -7526.91 | -1033.61 | 5459.7 | 11953 |   | 2393.36 |
| 0.9 | -11187.6 | -3882.63 | 3422.34 | 10727.3 | 18032.3 |   | 2790.99 |
| 1 | -8354.98 | -238.354 | 7878.28 | 15994.9 | 24111.5 |   | 3188.61 |
| 1.1 | -5521.61 | 3406.69 | 12335 | 21263.3 | 30191.6 |   | 3587 |
| Repair minus retire in place (3A): positive means repair wins |   |   |   |   |   |   |   |
| Performance against model  \|  Gas price change | -0.4 | -0.2 | 0 | 0.2 | 0.4 |   |   |
| 0.6 | -13785.4 | -8915.47 | -4045.49 | 824.491 | 5694.47 |   |   |
| 0.7 | -10952.8 | -5271.19 | 410.454 | 6092.1 | 11773.7 |   |   |
| 0.8 | -8120.21 | -1626.91 | 4866.39 | 11359.7 | 17853 |   |   |
| 0.9 | -5287.6 | 2017.37 | 9322.34 | 16627.3 | 23932.3 |   |   |
| 1 | -2454.98 | 5661.65 | 13778.3 | 21894.9 | 30011.5 |   |   |
| 1.1 | 378.392 | 9306.69 | 18235 | 27163.3 | 36091.6 |   |   |
| Break-even points for the repair |   |   |   |   |   |   |   |
| Heat delivered at which repair just pays for itself, % of model | 0.8232 |   |   |   |   |   |   |
| Heat delivered at which repair just ties retiring, % of model | 0.6908 |   |   |   |   |   |   |
| ... in MMBtu a year | 257.996 |   |   |   |   |   |   |
| Simple payback of the repair against retiring, years (Year 1 net) | 3.0708 |   |   |   |   |   |   |
| NPV if Bank 4 cannot be revived (2B+2C heat, same price, certificates left out) | -2025.08 |   |   |   |   |   |   |
| Check: centre cell equals Options compared |   |   |   |   |   |   |   |
| Difference (should be 0) | 0 |   |   |   |   |   |   |
| The same percentage applies to gas price and to performance because both simply scale gas dollars. Certificate income scales with performance too (column H), after paying back the over-issued ones. |   |   |   |   |   |   |   |
| Working for the break-even points (repeats until it settles) |   |   |   |   |   |   |   |
| Share of model heat | Start | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 | Step 6 |
| Repair pays for itself | 0.8 | 0.8255 | 0.823 | 0.8232 | 0.8232 | 0.8232 | 0.8232 |
| Repair ties retiring in place | 0.8 | 0.6801 | 0.6918 | 0.6907 | 0.6908 | 0.6908 | 0.6908 |

**Sheet: Certificates**

| Certificates: what was reported and what the agreement allows |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Baystate BTC-0388. Reported = BM-1 readings. Allowed = useful heat (Agreement 2.4), zero if negative |   |   |   |   |   |   |   |   |   |
| Quarter | BM-1 start | BM-1 end | Reported, MMBtu | BM-1 corrected for glycol | Less: losses | Useful heat, MMBtu | Certificates issued | Corrected certificates | Over-issued |
| Q2 2024 | 770.4 | 869.2 | 98.8 | 90.0691 | -29.5617 | 60.5074 | 28 | 17 | 11 |
| Q3 2024 | 869.2 | 985.2 | 116 | 105.749 | -24.3702 | 81.3789 | 33 | 23 | 10 |
| Q4 2024 | 985.2 | 1034.3 | 49.1 | 44.7611 | -42.5848 | 2.1762 | 14 | 0 | 14 |
| Q1 2025 | 1034.3 | 1086.7 | 52.4 | 47.7695 | -44.1294 | 3.6401 | 15 | 1 | 14 |
| Q2 2025 | 1086.7 | 1165.9 | 79.2 | 72.2012 | -29.5617 | 42.634 | 23 | 12 | 11 |
| Q3 2025 | 1165.9 | 1259 | 93.1 | 84.8728 | -24.3702 | 60.5372 | 27 | 17 | 10 |
| Q4 2025 | 1259 | 1303.6 | 44.6 | 40.6587 | -42.5848 | -1.9042 | 13 | 0 | 13 |
| Total |   |   | 533.2 | 486.082 | -237.163 | 248.97 | 153 | 70 | 83 |
| Over-issued since April 2024, certificates |   |   |   |   |   |   | 83 |   |   |
| Plus earlier quarters (placeholder, Inputs) |   |   |   |   |   |   | 35 |   |   |
| To be worked off before we earn again |   |   |   |   |   |   | 118 |   |   |
| Value at current price |   |   |   |   |   |   | 885 |   |   |
| Year |   |   |   |   |   |   | Today (as is) | After repair | Option 1 as quoted |
| Q2 (Apr-Jun) |   |   |   |   |   |   | 12 | 31 | 18 |
| Q3 (Jul-Sep) |   |   |   |   |   |   | 17 | 31 | 23 |
| Q4 (Oct-Dec) |   |   |   |   |   |   | 0 | 21 | 3 |
| Q1 (Jan-Mar) |   |   |   |   |   |   | 0 | 26 | 5 |
| Per year |   |   |   |   |   |   | 29 | 109 | 49 |
| Q2-Q4 2025 are measured. Q2 2024 - Q1 2025 are estimates: the trend starts 3/1/2025, so the losses of the same months in the measured year are applied (Bank 4 was still open until 10/15/2024, so true losses then may differ). Pull the older BAS history before filing final corrected figures. |   |   |   |   |   |   |   |   |   |
| What the agreement needs from us: 4.3 written notice within 30 days of learning a reported quantity was off by more than 5%, with corrected quantities. Every quarter since the meter went in (9/13/2022) is at least 9% high from the glycol setting alone. No penalty if we disclose. 4.1 allows a … |   |   |   |   |   |   |   |   |   |
| Q1 2026 window is April 1-15. January-February 2026 useful heat was about -4 MMBtu and last March was +7, so expect close to zero. Do not submit the BM-1 reading. |   |   |   |   |   |   |   |   |   |
| In the option cash flows, new certificates are first used to pay back the over-issued ones (4.3: "retire or offset the excess against future issuance"). |   |   |   |   |   |   |   |   |   |

**Sheet: Daily data**

| Daily totals from the 15-minute BAS trend, March 2025 - February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values. 35,040 intervals summed by day. See Notes for how. 13.5 blank hours on 8/19-20/2025 filled with the average of the day before and after; BM-1 kept counting so its daily steps are as read. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Sun on array, kWh/m2 | Outdoor avg, F | Cold water into tanks, gal | BM-1 end of day, MMBtu | BM-1 for the day, MMBtu | Cold water heating, gal x F | Recirc gain, hours x F | P-1 run hours | Gas heater load, MMBtu | Tank minus room, hours x F | Night roof loss, MMBtu (est.) | Rated 40 coll., MMBtu | Rated 30 coll. with sun angle, MMBtu | Night test: tank heat loss 0-4 am, Btu/h | Night test: tank minus outdoor, F |
| 2025-03-01 | 5.658 | 39.7052 | 4049.25 | 1064.82 | 0.903 | 246856 | -267.65 | 6.3 | 3.5511 | 660.6 | 0.3919 | 1.205 | 0.8825 | 38837.2 | 74.4 |
| 2025-03-02 | 5.5755 | 40.0823 | 3876 | 1065.7 | 0.876 | 238360 | -265.975 | 7.8 | 3.489 | 664.4 | 0.3902 | 1.1938 | 0.8586 | 32288.6 | 65.8938 |
| 2025-03-03 | 7.8042 | 26.7375 | 3521.85 | 1066.99 | 1.293 | 227605 | -208.05 | 8 | 3.0592 | 738.025 | 0.4871 | 1.7103 | 1.2352 | 38290.2 | 75.5031 |
| 2025-03-04 | 7.9045 | 21.1292 | 4000.05 | 1068.27 | 1.273 | 251380 | -247.525 | 7.75 | 3.411 | 707.788 | 0.5183 | 1.7049 | 1.2322 | 47341.9 | 91.2875 |
| 2025-03-05 | 4.5935 | 24.8719 | 3837.75 | 1068.83 | 0.564 | 228797 | -322.55 | 5 | 3.9296 | 636.8 | 0.5198 | 0.7481 | 0.5485 | 41739.2 | 83.7656 |
| 2025-03-06 | 5.201 | 34.526 | 3980.4 | 1069.55 | 0.724 | 241091 | -296.3 | 6.15 | 3.732 | 647.125 | 0.4176 | 0.9234 | 0.6612 | 41375.3 | 81.4656 |
| 2025-03-07 | 1.5015 | 44.3958 | 3652.2 | 1069.58 | 0.024 | 209249 | -362.625 | 0.3 | 4.1449 | 576.225 | 0.4317 | 0.0159 | 0.0114 | 32208.3 | 64.5281 |
| 2025-03-08 | 7.5505 | 42.9958 | 4393.2 | 1070.95 | 1.371 | 274486 | -230.35 | 8.2 | 3.3132 | 689.413 | 0.3512 | 1.8157 | 1.3121 | 34192.1 | 66.4 |
| 2025-03-09 | 5.755 | 42.2469 | 3929.85 | 1071.89 | 0.946 | 241539 | -264.075 | 6.65 | 3.4675 | 660.325 | 0.3725 | 1.2203 | 0.8938 | 34843.8 | 67.7719 |
| 2025-03-10 | 7.6198 | 44.7115 | 3626.4 | 1073.26 | 1.366 | 234939 | -180.75 | 8.4 | 2.8739 | 739.288 | 0.3518 | 1.8212 | 1.3118 | 34665 | 67.5781 |
| 2025-03-11 | 1.1282 | 44.4208 | 3762.3 | 1073.26 | 0 | 212701 | -369.95 | 0 | 4.2307 | 563.525 | 0.4409 | 0 | 0 | 33344.8 | 62.2 |
| 2025-03-12 | 8.1602 | 43.501 | 3609.15 | 1074.76 | 1.496 | 236105 | -167.3 | 8.6 | 2.8142 | 754.825 | 0.3609 | 1.9903 | 1.433 | 34301.1 | 68.4312 |
| 2025-03-13 | 6.3772 | 45.3885 | 4001.55 | 1075.86 | 1.103 | 249186 | -243.125 | 8 | 3.3046 | 681.15 | 0.3454 | 1.4702 | 1.0619 | 34031.6 | 66.125 |
| 2025-03-14 | 7.735 | 44.3677 | 3737.25 | 1077.27 | 1.415 | 239935 | -182.35 | 8.55 | 2.943 | 735.85 | 0.352 | 1.8532 | 1.3386 | 32544.1 | 65.5344 |
| 2025-03-15 | 5.149 | 44.7792 | 3929.25 | 1078.04 | 0.768 | 238266 | -273.125 | 7.8 | 3.5262 | 654.763 | 0.3426 | 1.0232 | 0.7309 | 34342.4 | 68.1281 |
| 2025-03-16 | 3.3922 | 47.3823 | 4597.65 | 1078.44 | 0.402 | 259416 | -353.8 | 4.35 | 4.2874 | 567.925 | 0.3321 | 0.5406 | 0.3791 | 31038 | 61.9969 |
| 2025-03-17 | 7.995 | 49.3031 | 3914.1 | 1079.95 | 1.509 | 249889 | -178.85 | 8.85 | 2.9556 | 730.425 | 0.3116 | 2.0093 | 1.4467 | 31277 | 62.9719 |
| 2025-03-18 | 8.1365 | 50.5875 | 3300.15 | 1081.48 | 1.528 | 216235 | -128.5 | 8.85 | 2.6089 | 774.85 | 0.3104 | 2.0274 | 1.4577 | 30357.6 | 60.7156 |
| 2025-03-19 | 6.894 | 45.0823 | 3731.85 | 1082.67 | 1.187 | 236045 | -208.725 | 8.8 | 3.0138 | 711.788 | 0.3447 | 1.6018 | 1.1437 | 29922.3 | 61.9219 |
| 2025-03-20 | 4.9498 | 41.1583 | 3871.5 | 1083.38 | 0.712 | 231512 | -278.725 | 5.45 | 3.5746 | 648.35 | 0.3813 | 0.9485 | 0.6976 | 34617.1 | 69.4812 |
| 2025-03-21 | 7.7582 | 41.5781 | 3689.7 | 1084.73 | 1.351 | 233744 | -184.475 | 8.2 | 2.9139 | 739.075 | 0.3616 | 1.7965 | 1.3 | 34134.2 | 68.7781 |
| 2025-03-22 | 2.5328 | 41.6802 | 3901.2 | 1084.94 | 0.208 | 222386 | -347.35 | 2.55 | 4.084 | 590.062 | 0.408 | 0.2367 | 0.1713 | 34537.9 | 68.0875 |
| 2025-03-23 | 1.148 | 42.3135 | 4039.95 | 1084.94 | 0 | 222040 | -382.275 | 0 | 4.3997 | 554.562 | 0.4293 | 0 | 0 | 33087.1 | 66.4688 |
| 2025-03-24 | 4.963 | 41.8927 | 3312.45 | 1085.62 | 0.685 | 204034 | -248.65 | 7.4 | 3.2371 | 683.125 | 0.375 | 0.9397 | 0.6624 | 33969 | 68.8375 |
| 2025-03-25 | 4.0938 | 41.6135 | 3418.05 | 1086.12 | 0.495 | 203962 | -272.275 | 5.25 | 3.4569 | 659.462 | 0.3781 | 0.6553 | 0.4834 | 34601.9 | 69.1719 |
| 2025-03-26 | 0.3935 | 42.2875 | 3555.3 | 1086.12 | 0 | 197657 | -365.925 | 0 | 4.1621 | 574.725 | 0.5608 | 0 | 0 | 34411.1 | 67.3531 |
| 2025-03-27 | 1.7468 | 43.5677 | 3518.4 | 1086.16 | 0.041 | 199118 | -337.275 | 0.6 | 3.9385 | 598.775 | 0.4093 | 0.0281 | 0.0206 | 33392.5 | 66.925 |
| 2025-03-28 | 2.6425 | 46.8938 | 3557.55 | 1086.38 | 0.219 | 204755 | -315.475 | 3 | 3.777 | 615.65 | 0.3503 | 0.2352 | 0.1712 | 33252.8 | 65.0594 |
| 2025-03-29 | 1.2078 | 51.6365 | 3935.55 | 1086.4 | 0.018 | 216129 | -355.4 | 0.25 | 4.1514 | 567.65 | 0.3637 | 0.0118 | 0.0088 | 28575.2 | 60.0812 |
| 2025-03-30 | 0.6225 | 54.6562 | 4206.3 | 1086.4 | 0 | 227308 | -375.225 | 0 | 4.3556 | 538.062 | 0.3642 | 0 | 0 | 27719.2 | 55.5781 |
| 2025-03-31 | 2.63 | 53.2646 | 3673.65 | 1086.68 | 0.287 | 210446 | -303.7 | 2.55 | 3.696 | 608.875 | 0.3154 | 0.3678 | 0.2693 | 27666.6 | 55.9656 |
| 2025-04-01 | 6.6595 | 50.4312 | 3740.85 | 1087.87 | 1.186 | 233719 | -202.675 | 8.7 | 2.9422 | 710.375 | 0.3124 | 1.5891 | 1.1412 | 31707.3 | 62.8375 |
| 2025-04-02 | 4.2595 | 50.0552 | 3249.45 | 1088.44 | 0.566 | 194780 | -244.325 | 6.6 | 3.2006 | 678.038 | 0.3133 | 0.7004 | 0.4986 | 32391.8 | 63.1469 |
| 2025-04-03 | 1.6582 | 46.5281 | 3352.05 | 1088.5 | 0.068 | 188873 | -320.65 | 1.15 | 3.7792 | 606.525 | 0.4255 | 0.081 | 0.0607 | 31290.5 | 61.6562 |
| 2025-04-04 | 6.539 | 43.6146 | 3494.4 | 1089.58 | 1.08 | 215367 | -198.225 | 8.6 | 2.911 | 726.587 | 0.3555 | 1.4445 | 1.0395 | 34620.9 | 70.2656 |
| 2025-04-05 | 7.1035 | 44.3135 | 4701.45 | 1090.85 | 1.266 | 279916 | -249.65 | 8.75 | 3.4719 | 673.362 | 0.3369 | 1.6628 | 1.1948 | 35030.7 | 68.85 |
| 2025-04-06 | 4.015 | 38.8365 | 3846.3 | 1091.28 | 0.429 | 218639 | -310.275 | 4.2 | 3.8086 | 632.087 | 0.3806 | 0.5638 | 0.4031 | 33527.9 | 67.4625 |
| 2025-04-07 | 6.9835 | 33.8104 | 3541.2 | 1092.38 | 1.097 | 218085 | -213.875 | 8 | 3.0328 | 728.712 | 0.4151 | 1.4755 | 1.065 | 40073 | 78.5406 |
| 2025-04-08 | 7.367 | 33.9302 | 3397.2 | 1093.57 | 1.193 | 212368 | -190.075 | 8.35 | 2.8367 | 751.575 | 0.4195 | 1.5732 | 1.1323 | 40030 | 79.2781 |
| 2025-04-09 | 6.7125 | 36.7031 | 3472.35 | 1094.62 | 1.053 | 212345 | -209.675 | 8.35 | 2.9845 | 726.538 | 0.3994 | 1.4163 | 1.014 | 39959.9 | 77.7812 |
| 2025-04-10 | 2.4455 | 40.6469 | 3523.8 | 1094.86 | 0.24 | 197079 | -314.825 | 2.35 | 3.78 | 621.237 | 0.4518 | 0.3023 | 0.2261 | 35021.4 | 70.4094 |
| 2025-04-11 | 4.3182 | 43.6198 | 3523.8 | 1095.39 | 0.524 | 204803 | -266.05 | 6.05 | 3.4011 | 666.65 | 0.3588 | 0.688 | 0.4772 | 34298 | 70.4969 |
| 2025-04-12 | 6.6948 | 44.2677 | 3882 | 1096.53 | 1.145 | 232450 | -213.1 | 7.75 | 3.0787 | 709.35 | 0.3416 | 1.5004 | 1.0914 | 33886.2 | 67.4438 |
| 2025-04-13 | 7.551 | 41.9146 | 4001.4 | 1097.84 | 1.306 | 241181 | -196.15 | 8.6 | 2.9876 | 727.45 | 0.3522 | 1.7337 | 1.2455 | 35939.9 | 70.45 |
| 2025-04-14 | 0.996 | 40.4229 | 4184.4 | 1097.84 | 0 | 218931 | -382.375 | 0 | 4.4101 | 562.013 | 0.4763 | 0 | 0 | 34487.5 | 68.5125 |
| 2025-04-15 | 2.084 | 38.6687 | 3858.3 | 1097.96 | 0.12 | 207704 | -348.975 | 1.65 | 4.0959 | 593.362 | 0.4512 | 0.1177 | 0.0876 | 36010.3 | 69.1875 |
| 2025-04-16 | 1.2898 | 41.8844 | 3112.65 | 1097.96 | 0 | 170965 | -320.925 | 0 | 3.7384 | 623.1 | 0.4602 | 0 | 0 | 35854.8 | 71.4688 |
| 2025-04-17 | 0.8932 | 42.2115 | 3519 | 1097.96 | 0 | 188360 | -336.45 | 0 | 3.9377 | 603.763 | 0.4939 | 0 | 0 | 33571.2 | 64.7875 |
| 2025-04-18 | 3.2485 | 45.5979 | 3703.95 | 1098.29 | 0.332 | 204803 | -301.45 | 4.4 | 3.6861 | 627.888 | 0.3572 | 0.4128 | 0.2952 | 35222.5 | 70.7531 |
| 2025-04-19 | 6.8248 | 50.2115 | 4252.2 | 1099.5 | 1.208 | 248124 | -211.95 | 8.9 | 3.1163 | 701.975 | 0.2964 | 1.6104 | 1.15 | 30306.3 | 61.125 |
| 2025-04-20 | 2.7355 | 43.6083 | 3799.05 | 1099.76 | 0.265 | 205918 | -314.625 | 3.25 | 3.8252 | 618.212 | 0.4005 | 0.3276 | 0.232 | 32060.8 | 63.975 |
| 2025-04-21 | 7.6495 | 44.7385 | 3369.9 | 1101.1 | 1.338 | 208577 | -154.175 | 8.75 | 2.5895 | 767.875 | 0.3434 | 1.7645 | 1.2629 | 36435 | 72.7312 |
| 2025-04-22 | 7.6548 | 52.2375 | 3697.5 | 1102.51 | 1.412 | 224979 | -155 | 8.95 | 2.6404 | 756.087 | 0.2932 | 1.8726 | 1.3398 | 31968.4 | 64.45 |
| 2025-04-23 | 7.584 | 57.0604 | 2986.35 | 1103.91 | 1.398 | 183597 | -94.725 | 9.05 | 2.2965 | 806.487 | 0.2668 | 1.8489 | 1.3211 | 30444.2 | 59.6062 |
| 2025-04-24 | 7.2605 | 61.2156 | 3446.85 | 1105.28 | 1.372 | 208360 | -130.175 | 9.2 | 2.4933 | 764.612 | 0.2354 | 1.8259 | 1.3026 | 27345.6 | 55.2844 |
| 2025-04-25 | 7.652 | 58.9156 | 3191.4 | 1106.72 | 1.439 | 197846 | -107.3 | 9.05 | 2.2995 | 790.888 | 0.2537 | 1.9141 | 1.3686 | 25642.5 | 52.7969 |
| 2025-04-26 | 0.9632 | 51.1708 | 3856.5 | 1106.72 | 0 | 199884 | -340.575 | 0 | 4.0093 | 588.438 | 0.3936 | 0 | 0 | 29214.1 | 57.5781 |

… (308 more rows and more columns in the original file)

… (1 more sheets in the original file: Notes)

## Lawley\_solar\_memo.docx

[Open the file](output/Lawley_solar_memo.docx) · Word document, 126 KB

**To:** Walter Garza **Date:** March 19, 2026  
**From:** Alexander Perez **cc:** Latoya Harris, Doris Elliott  
**Subject:** Lawley House solar hot water: sign a \$20,655 repair, not \$148,600 of new collectors

#### Is it saving us money?

**No. It costs us about \$835 a year more than it saves.** Last year it saved 1,290 therms of gas, worth about \$1,930. Shawmut's service agreement (\$2,400) and the pump's electricity (\$365) cost more than that. Shawmut's proposal says it saves 3,278 therms. That figure comes from a meter that reads high and misses the heat we lose at night.

**It is worth fixing, and the fix is cheap.** The collectors are in good shape. The trouble is in the valves and piping around them. Repaired, the system should save about 4,600 therms a year and clear **about \$4,800 a year** after service and electricity.

| **Per year**                           | **Shawmut says, today** | **Our data, today** | **After repair** |
|----------------------------------------|-------------------------|---------------------|------------------|
| Useful heat (MMBtu)                    | 269                     | 104                 | 373              |
| Gas saved (therms)                     | 3,278                   | 1,290               | 4,610            |
| Gas saved                              | not stated              | \$1,930             | \$7,690          |
| Service agreement and pump electricity | not stated              | −\$2,765            | −\$2,890         |
| **Net to us, before certificates**     |                         | **−\$835**          | **+\$4,805**     |

#### What you are signing

A **\$20,655** order for five items from Shawmut's menu plus one mobilization charge. It is under \$25,000, so it comes from the Lawley operating reserve on your signature, with no lender consent. Prices hold if we release the work by **April 6**. Work would finish by the end of May.

| **Choice**                                   | **Price**    | **Net per year** | **Value to us by 2032\*** | **Approval** |
|----------------------------------------------|--------------|------------------|---------------------------|--------------|
| **Repair (recommended)**                     | **\$20,655** | **+\$4,805**     | **+\$7,900**              | **You**      |
| Leave it as it is                            | \$0          | −\$835           | −\$4,100                  | None         |
| Retire it, leave collectors on the roof (3A) | \$5,900      | \$0              | −\$5,900                  | You          |
| Retire it and remove collectors now (3B)     | \$47,400     | \$0              | −\$12,500                 | Lender       |
| Replace all 40 collectors (Option 1)         | \$148,600    | +\$555           | −\$144,700                | Lender       |

\*In today's dollars, after the price, on Doris's ground rules. Compared with having no solar. We count six years because the capital plan has the collectors coming off for the new roof in June 2032. That take-down (\$41,500) is budgeted whatever we choose, so only 3B gets credit for avoiding it. "Net per year" is the first year, before certificate income.

**Why not new collectors?** They would come off with the roof after six years, and Option 1 leaves the faulty interior piping as it is. Even if Shawmut's promised output were real, we would be about \$111,000 worse off.

[TABLE]

#### What is wrong with it

(picture)

- **The roof cools our hot water every night.** In February 2024 Shawmut took the insides out of a check valve to stop a pipe noise. Since then, warm fluid has drifted up to the cold roof all night and come back cold. In January the valves were shut for four nights for a pump repair, and the tanks' night heat loss fell by 89% compared with other winter nights.

- **Water we already paid to heat runs through the solar tanks.** In September 2023 Shawmut re-piped the building's hot water loop into the solar tanks to settle a complaint about uneven water temperature. The tanks are usually cooler than that water, so it loses heat there. From November to January the solar system made us burn more gas.

- **A quarter of the collectors are off.** Ten of the 40 were shut for a leak in October 2024 and never turned back on. The 30 still running give about 97% of their original rating, so they are not worn out.

- **The meter is wrong.** It is set for plain water, but the loop holds antifreeze, so it reads about 10% high. It also cannot see the heat going backwards at night.

**How sure am I?** Useful heat last year was 104 MMBtu, give or take 25. At the high end we still lose money. Two checks support it: adding up the losses gets to the same number separately, and the heater load behind it matches all 12 gas bills.

#### The proposal, line by line

| **Item**                                   | **Price** | **Buy?** | **Why**                                                                                                                                                                                               |
|--------------------------------------------|-----------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2A Reopen the closed collectors, fix leaks | \$3,350   | **Yes**  | Adds about \$1,270 a year.                                                                                                                                                                            |
| 2B New check valve                         | \$1,480   | **Yes**  | Stops the night loss. Adds about \$460 a year on top of 2C, and keeps the meter honest.                                                                                                               |
| 2C Move hot water loop back to the heaters | \$6,250   | **Yes**  | Shawmut advises against it. It is the biggest single fix: about \$1,770 a year on top of the others.                                                                                                  |
| 2D Motorized valve in place of 2C          | \$10,900  | No       | \$4,650 more than 2C for about \$270 a year.                                                                                                                                                          |
| 2E Third storage tank                      | \$36,800  | No       | About \$330 a year. The building uses a third less hot water than the 2011 design assumed.                                                                                                            |
| 2F New antifreeze                          | \$7,400   | **Yes**  | Protection, not savings. Shawmut says it can wait, but the lab result shows only that it won't freeze. Its corrosion protection is used up. Costs about a year and a half of the savings it protects. |
| 2G Efficient pump                          | \$6,900   | No       | Claimed to save 1,900 kWh. The pump only used 1,270 all year.                                                                                                                                         |
| 2H Set up the meter correctly              | \$975     | **Yes**  | Needed for honest certificates, and to prove the repair worked.                                                                                                                                       |
| Mobilization, one visit                    | \$1,200   | **Yes**  | Charged once if all items are done together.                                                                                                                                                          |

#### What could change the answer

- **Gas price.** If gas falls 20%, the repair roughly breaks even but still beats retiring the system by about \$5,700. If gas rises 20%, the repair is worth about \$16,000. You can change the price in cell B5 of the Inputs sheet.

- **Performance.** The repaired output (373 MMBtu a year) comes from a computer model that closely reproduced last year's measured results. The repair pays for itself if we get 82% of that, and beats retiring if we get 69%.

- **Hidden damage.** The closed collectors have sat for 17 months, and Shawmut bills surprises as change orders. We have \$4,345 of room under the limit. If those ten cannot be saved, the repair roughly breaks even and still beats retiring.

#### We need to correct our certificate reports

We have been reporting the raw meter reading to Baystate as useful heat. Our agreement counts only heat that replaces gas. Since April 2024 we were issued 153 certificates and I estimate we earned about 70. The money is small, roughly \$600, but the reports are certified as true. The agreement gives us **30 days from learning of the error** to tell them in writing, with no penalty if we do. Earlier reports, back to the meter's installation in September 2022, are also high. Baystate will take the excess out of future certificates, so plan on **no certificate income until about summer 2027**, then about \$800 a year. The value in the table on page 1 already reflects this.

#### What I assumed

Savings are priced at today's per-therm rates for the first year, then 3% growth. Future weather and hot water use look like last year's. The heaters turn 81% of each extra therm into hot water, which is what our gas bills show. Pump power after the repair and the pre-2024 certificate excess are my estimates. I did not inspect the roof or the racks.

#### Who does what, by when

| **Who**           | **What**                                                                                                                                                                           | **By**     |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| Walter            | Sign the decision on page 1 and report it at capital committee.                                                                                                                    | Mar 24     |
| Latoya            | Ask Shawmut for credit on 2B and 2C (\$7,730). Both undo changes made on its own service calls. Our numbers do not count on it.                                                    | Mar 31     |
| Latoya            | Release the order in writing with the \$25,000 cap, the meter set for antifreeze, and final payment held until the tests on the workbook's Notes sheet pass.                       | Apr 6      |
| Alexander         | Pull meter history back to September 2022 and finish the corrected certificate quantities.                                                                                         | Apr 10     |
| Latoya, Alexander | First-quarter certificate report: do **not** send the meter reading. Alexander calculates the figure (likely near zero). An authorized signer certifies it.                        | Apr 15     |
| Latoya            | Send Karen Chavez at Baystate written notice with corrected quantities. Counting from today, the 30 days end Saturday, April 18.                                                   | Apr 17     |
| Doris             | Set the \$20,655 against the operating reserve. Take Lawley certificate income out of Latoya's budget until summer 2027. Keep the 2032 collector take-down in the plan.            | Apr 30     |
| Alexander         | Check the heater temperature setting with whoever keeps the building's water safety plan. The solar tanks will run cooler in winter after 2C.                                      | May 15     |
| Alexander         | Witness start-up and tests with Shawmut. Ask the Lawley manager to report any water that is too hot or lukewarm. If it comes back, the mixing valve gets adjusted, not the piping. | End of May |
| Alexander         | Report three months of actual savings against this memo.                                                                                                                           | Sep 30     |
