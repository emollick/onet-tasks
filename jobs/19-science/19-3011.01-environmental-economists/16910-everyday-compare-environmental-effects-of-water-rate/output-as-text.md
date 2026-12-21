# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## rate\_options\_environmental\_comparison\_2027.xlsx

[Open the file](output/rate_options_environmental_comparison_2027.xlsx) · Excel workbook, 1.3 MB

**Sheet: Read me**

| Environmental comparison of the four 2027 rate options |   |
|---|---|
| Great Miami Basin Water Authority, Resource Planning. For the Rates and Resources Committee meeting of April 23, 2026. |   |
| Question | How do the four rate options differ for the aquifer and the air in 2027, each compared with staying on today's rates? Revenue and bills are handled by Finance. |
| Path through the sheets |   |
| Results | The answer: every measure, every option, central with low and high. |
| Inputs | Rates, elasticities, emission factors and constants, each with its source. Change one and the whole workbook updates. |
| Bills | Step 1. All 20,517 billing rows. Cancelled and replaced bills are netted to one final bill per account and month. |
| Billed volume | Step 2. Billed totals for every class and month, and a check that the sample agrees with them. |
| Option 3 blocks | Step 3. Single-family bills counted by size, and how each size responds to the three blocks. |
| Volume change | Step 4. Change in billed volume for each option, class and month. |
| Withdrawal | Step 5. Billed volume turned into water pumped from the wellfields. |
| Trigger days | Step 6. Each option applied to the 2025 daily record; days above 68 MG counted. |
| Electricity &amp; lime | Step 7. Electricity, emissions, lime and residuals from the change in pumping. |
| Operations | Monthly record 2023-2025 and the 2025 audit, as received. Feeds steps 5 and 7. |
| Sensitivity | What happens to the central results if a judgment is changed. |
| Checks | Tie-outs to the source files. |
| Cases |   |
| Low | Weaker end of the 95% interval in RP-2025-07, all classes and seasons together. |
| Central | Central values in RP-2025-07. |
| High | Stronger end of the same interval. |
| 14% step test | Central values, but no rate step counts for more than 14%, the largest in the local record. Used on "Sensitivity" only. |
| Assumptions |   |
| 1 | 2025 stands in for 2027 on today's rates. No growth is added. Summer 2025 was close to normal (May-September rain 3% under the 30-year mean). |
| 2 | 2027 is the first full year after the change. Longer-run response is likely larger and has not been estimated. |
| 3 | Only the commodity rate on the last unit of the bill affects use. Base charges do not (RP-2025-07), so Option 2 is driven by its 4% lower commodity rate. |
| 4 | Wholesale use does not change: those contracts run through 2029 on their own schedule. |
| 5 | Leakage, meter under-registration and unbilled use stay at 2025 levels, so one gallon less billed is one gallon less finished water. |
| 6 | Hot days and mild days in a month respond alike (Wellfield Protection Plan 5.4). If hot-day use responds more, trigger days would move further than shown. |
| 7 | Pumping electricity per MG comes from 36 months of records, after separating out winter heating load. |
| 8 | Emissions from purchased power and from making lime are kept apart, as SO-EF-2026 asks. The other treatment chemicals are too small to matter and are left out. |
| 9 | The October 2024 booster reading, partly estimated by the power company, is kept. Dropping it moves the booster rate by 0.2%. |
| Colours | Blue = typed in from a source file. Black = calculated. |

**Sheet: Results**

| Results: change from staying on today's rates, first full year (2027) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Base year 2025. Low = weaker customer response, High = stronger response (RP-2025-07). Plus = more than today, minus = less. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Change from today's rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Unit | Today's rates | Option 1 Across-the-board |   |   | Option 2 Base charge |   |   | Option 3 Residential blocks |   |   | Option 4 Summer rate |   |   |
|   |   |   | Central | Low | High | Central | Low | High | Central | Low | High | Central | Low | High |
| Groundwater withdrawal, year | MG | 19877.8 | -254.466 | -123.868 | -383.757 | 126.134 | 61.093 | 191.495 | -458.201 | -262.425 | -642.613 | -342.922 | -188.13 | -493.583 |
| Groundwater withdrawal, June-September | MG | 7865.6 | -152.906 | -83.2113 | -221.775 | 76.2408 | 41.2193 | 111.467 | -338.648 | -213.349 | -453.756 | -342.922 | -188.13 | -493.583 |
| Trigger days (change) | days | 29 | -11 | -9 | -14 | 8 | 4 | 10 | -23 | -14 | -25 | -22 | -14 | -26 |
| Electricity | MWh | 33693.4 | -352.033 | -171.362 | -530.897 | 174.496 | 84.5172 | 264.918 | -633.884 | -363.043 | -889.003 | -474.404 | -260.263 | -682.831 |
| CO2e from power plants (scope 2) | tons | changes only | -299.524 | -145.802 | -451.709 | 148.468 | 71.9106 | 225.403 | -539.334 | -308.892 | -756.399 | -403.642 | -221.442 | -580.98 |
| NOx from power plants | lb | changes only | -318.013 | -154.802 | -479.592 | 157.633 | 76.3496 | 239.316 | -572.626 | -327.959 | -803.091 | -428.558 | -235.112 | -616.843 |
| SO2 from power plants | lb | changes only | -347.596 | -169.202 | -524.205 | 172.297 | 83.4518 | 261.578 | -625.894 | -358.467 | -877.797 | -468.424 | -256.982 | -674.224 |
| Quicklime used | tons | 16823 | -214.784 | -104.552 | -323.913 | 106.464 | 51.566 | 161.633 | -386.748 | -221.501 | -542.402 | -289.445 | -158.793 | -416.612 |
| CO2e from making the lime (scope 3) | tons | 20187.6 | -257.74 | -125.462 | -388.696 | 127.757 | 61.8791 | 193.959 | -464.097 | -265.802 | -650.882 | -347.334 | -190.551 | -499.934 |
| Lime residuals | dry tons | 36991 | -472.163 | -229.838 | -712.064 | 234.042 | 113.358 | 355.32 | -850.194 | -486.93 | -1192.37 | -636.293 | -349.077 | -915.845 |
| B. Levels under each option |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Unit | Today's rates | Option 1 Across-the-board |   |   | Option 2 Base charge |   |   | Option 3 Residential blocks |   |   | Option 4 Summer rate |   |   |
|   |   |   | Central | Low | High | Central | Low | High | Central | Low | High | Central | Low | High |
| Trigger days in the year | days | 29 | 18 | 20 | 15 | 37 | 33 | 39 | 6 | 15 | 4 | 7 | 15 | 3 |
| Highest day of the year | MG | 78.06 | 76.5324 | 77.2245 | 75.8485 | 78.8218 | 78.4739 | 79.1718 | 74.366 | 75.7086 | 73.1331 | 74.6338 | 76.171 | 73.1377 |
| Withdrawal, year | MG | 19877.8 | 19623.3 | 19753.9 | 19494 | 20003.9 | 19938.9 | 20069.3 | 19419.6 | 19615.4 | 19235.2 | 19534.9 | 19689.7 | 19384.2 |
| Withdrawal, June-September | MG | 7865.6 | 7712.69 | 7782.39 | 7643.82 | 7941.84 | 7906.82 | 7977.07 | 7526.95 | 7652.25 | 7411.84 | 7522.68 | 7677.47 | 7372.02 |
| C. Percent change from today's rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Unit | Today's rates | Option 1 Across-the-board |   |   | Option 2 Base charge |   |   | Option 3 Residential blocks |   |   | Option 4 Summer rate |   |   |
|   |   |   | Central | Low | High | Central | Low | High | Central | Low | High | Central | Low | High |
| Withdrawal, year | % |   | -0.0128 | -0.0062 | -0.0193 | 0.0063 | 0.0031 | 0.0096 | -0.0231 | -0.0132 | -0.0323 | -0.0173 | -0.0095 | -0.0248 |
| Withdrawal, June-September | % |   | -0.0194 | -0.0106 | -0.0282 | 0.0097 | 0.0052 | 0.0142 | -0.0431 | -0.0271 | -0.0577 | -0.0436 | -0.0239 | -0.0628 |
| Electricity | % |   | -0.0104 | -0.0051 | -0.0158 | 0.0052 | 0.0025 | 0.0079 | -0.0188 | -0.0108 | -0.0264 | -0.0141 | -0.0077 | -0.0203 |
| Quicklime | % |   | -0.0128 | -0.0062 | -0.0193 | 0.0063 | 0.0031 | 0.0096 | -0.023 | -0.0132 | -0.0322 | -0.0172 | -0.0094 | -0.0248 |
| Lime residuals | % |   | -0.0128 | -0.0062 | -0.0192 | 0.0063 | 0.0031 | 0.0096 | -0.023 | -0.0132 | -0.0322 | -0.0172 | -0.0094 | -0.0248 |
| Billed retail volume | % |   | -0.016 | -0.0078 | -0.0241 | 0.0079 | 0.0038 | 0.012 | -0.0288 | -0.0165 | -0.0403 | -0.0215 | -0.0118 | -0.031 |
| Trigger days: the Wellfield Protection Plan goal is fewer than 20 in a year. 2025 had 29. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Low and High come only from the customer-response range. They leave out weather, growth, and error in the pumping and lime rates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Under Option 2 the commodity rate falls, so use goes up. There, High means the larger increase. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emissions are shown as changes because the non-baseload rate fits a change in use, not our total. "Today's rates" electricity is all five accounts, 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Options 3 and 4 go past the largest single rate step in the local record (14%). Their edge over Option 1 rests on that. See "Sensitivity", block 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 ton = 2,000 lb. 1 MG = 1 million gallons. 2025 stands in for 2027 on today's rates: no growth and near-normal summer weather. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = typed in from the source named beside each table. Everything else in this workbook is calculated from these and the data sheets. |   |   |   |   |   |   |   |
| A. Commodity rates, \$ per CCF  (rate\_options\_2027\_rev\_Apr8.xlsx, sheet "Commodity rates") |   |   |   |   |   |   |   |
| Class | Current | Option 1 | Option 2 | Option 3 | Option 4, Oct-May | Option 4, Jun-Sep |   |
| Single-family residential | 2.94 | 3.2 | 2.82 | blocks | 2.94 | 3.57 |   |
| Multi-family | 2.71 | 2.95 | 2.6 | 2.95 | 2.71 | 3.29 |   |
| Commercial | 2.71 | 2.95 | 2.6 | 2.95 | 2.71 | 3.29 |   |
| Public / institutional | 2.71 | 2.95 | 2.6 | 2.95 | 2.71 | 3.29 |   |
| Industrial | 2.18 | 2.38 | 2.09 | 2.38 | 2.18 | 2.65 |   |
| Base charges also differ by option but do not enter the volume estimate: RP-2025-07 tested them and found no measurable effect on use. |   |   |   |   |   |   |   |
| B. Option 3 single-family blocks, monthly use per bill  (same source) |   |   |   |   |   |   |   |
| Block | Over, CCF | Up to, CCF | \$ per CCF | Consultant share of volume |   |   |   |
| Block 1 | 0 | 5 | 2.8 | 0.7256 |   |   |   |
| Block 2 | 5 | 10 | 3.9 | 0.1999 |   |   |   |
| Block 3 | 10 | no limit | 5.22 | 0.0745 |   |   |   |
| C. Price elasticities  (RP-2025-07, S. Henry, September 18, 2025) |   |   |   |   |   |   |   |
| Class | Oct-May Low | Oct-May Central | Oct-May High | Jun-Sep Low | Jun-Sep Central | Jun-Sep High |   |
| Single-family residential | -0.05 | -0.11 | -0.17 | -0.22 | -0.34 | -0.46 |   |
| Multi-family | -0.02 | -0.06 | -0.1 | -0.03 | -0.1 | -0.17 |   |
| Commercial | -0.06 | -0.14 | -0.22 | -0.14 | -0.26 | -0.38 |   |
| Public / institutional | -0.03 | -0.1 | -0.17 | -0.18 | -0.41 | -0.64 |   |
| Industrial | -0.08 | -0.22 | -0.36 | -0.08 | -0.22 | -0.36 |   |
| New use = old use x (new rate / old rate) ^ elasticity. Posted rates compared directly, no inflation adjustment. Low and High move all classes and seasons together. |   |   |   |   |   |   |   |
| D. Constants |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   | Source |
| Gallons per CCF | 748 | gal |   |   |   |   | Rate options file, note 4 |
| Plant use, share of finished water | 0.024 |   |   |   |   |   | Operations record, Notes. Withdrawal = finished water x 1.024 |
| Leakage change when customer use changes | 0 | MG |   |   |   |   | Operations record, Notes: not seen to move with demand |
| Trigger level, combined withdrawal in a day | 68 | MG |   |   |   |   | Wellfield Protection Plan 5.2 (above 68) |
| Plan goal, trigger days in a year: fewer than | 20 | days |   |   |   |   | Wellfield Protection Plan 5.2 |
| Grid losses, share of generation | 0.048 |   |   |   |   |   | SO-EF-2026: divide metered MWh by 0.952 |
| CO2e, non-baseload | 1620 | lb/MWh |   |   |   |   | SO-EF-2026. Non-baseload is for policies that raise or lower use |
| NOx, non-baseload | 0.86 | lb/MWh |   |   |   |   | SO-EF-2026 |
| SO2, non-baseload | 0.94 | lb/MWh |   |   |   |   | SO-EF-2026 |
| CO2e, total output (grid average) | 940 | lb/MWh |   |   |   |   | SO-EF-2026. For the inventory; used only on Sensitivity |
| Quicklime upstream CO2e | 1.2 | ton/ton |   |   |   |   | SO-EF-2026. Upstream (scope 3), reported apart from electricity |
| Pounds per short ton | 2000 | lb |   |   |   |   | SO-EF-2026 |
| Largest rate step in the local record | 0.14 |   |   |   |   |   | RP-2025-07, Limits. Used only in the "14% step test" case |
| Cap on rate step, Low / Central / High cases | 99 |   |   |   |   |   | No cap. Set very high so it never binds |

**Sheet: Bills**

| Billing sample, 2025: every row received, with cancelled bills netted |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| billing\_sample\_2025.csv in its original order (20,517 rows). Columns A-F as received; G-I calculated. |   |   |   |   |   |   |   |   |
| acct\_id | class | meter\_in | svc\_month | usage\_ccf | read\_type | Month | Final bill, CCF (running) | Last row for bill (1 = yes) |
| X100894 | SFR | 0.625 | 2025-01 | 4 | E | 1 | 4 | 1 |
| X100894 | SFR | 0.625 | 2025-02 | 4 | A | 2 | 4 | 1 |
| X100894 | SFR | 0.625 | 2025-03 | 4 | A | 3 | 4 | 1 |
| X100894 | SFR | 0.625 | 2025-04 | 3 | A | 4 | 3 | 1 |
| X100894 | SFR | 0.625 | 2025-05 | 5 | A | 5 | 5 | 1 |
| X100894 | SFR | 0.625 | 2025-06 | 7 | A | 6 | 7 | 1 |
| X100894 | SFR | 0.625 | 2025-07 | 9 | A | 7 | 9 | 1 |
| X100894 | SFR | 0.625 | 2025-08 | 8 | A | 8 | 8 | 1 |
| X100894 | SFR | 0.625 | 2025-09 | 6 | A | 9 | 6 | 1 |
| X100894 | SFR | 0.625 | 2025-10 | 5 | A | 10 | 5 | 1 |
| X100894 | SFR | 0.625 | 2025-11 | 4 | A | 11 | 4 | 1 |
| X100894 | SFR | 0.625 | 2025-12 | 4 | E | 12 | 4 | 1 |
| X101667 | SFR | 0.625 | 2025-01 | 3 | A | 1 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-02 | 3 | A | 2 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-03 | 3 | A | 3 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-04 | 3 | A | 4 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-05 | 4 | A | 5 | 4 | 1 |
| X101667 | SFR | 0.625 | 2025-06 | 4 | A | 6 | 4 | 1 |
| X101667 | SFR | 0.625 | 2025-07 | 3 | A | 7 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-08 | 3 | A | 8 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-09 | 4 | A | 9 | 4 | 1 |
| X101667 | SFR | 0.625 | 2025-10 | 3 | A | 10 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-11 | 3 | A | 11 | 3 | 1 |
| X101667 | SFR | 0.625 | 2025-12 | 3 | E | 12 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-01 | 2 | A | 1 | 2 | 1 |
| X102813 | SFR | 0.625 | 2025-02 | 2 | A | 2 | 2 | 1 |
| X102813 | SFR | 0.625 | 2025-03 | 2 | A | 3 | 2 | 1 |
| X102813 | SFR | 0.625 | 2025-04 | 2 | A | 4 | 2 | 1 |
| X102813 | SFR | 0.625 | 2025-05 | 2 | A | 5 | 2 | 1 |
| X102813 | SFR | 0.625 | 2025-06 | 3 | A | 6 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-07 | 3 | A | 7 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-08 | 3 | E | 8 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-09 | 3 | A | 9 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-10 | 3 | A | 10 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-11 | 3 | A | 11 | 3 | 1 |
| X102813 | SFR | 0.625 | 2025-12 | 3 | A | 12 | 3 | 1 |
| X103073 | SFR | 0.625 | 2025-01 | 2 | A | 1 | 2 | 1 |
| X103073 | SFR | 0.625 | 2025-02 | 2 | A | 2 | 2 | 1 |
| X103073 | SFR | 0.625 | 2025-03 | 2 | A | 3 | 2 | 1 |
| X103073 | SFR | 0.625 | 2025-04 | 2 | A | 4 | 2 | 1 |
| X103073 | SFR | 0.625 | 2025-05 | 5 | A | 5 | 5 | 1 |
| X103073 | SFR | 0.625 | 2025-06 | 7 | A | 6 | 7 | 1 |
| X103073 | SFR | 0.625 | 2025-07 | 8 | A | 7 | 8 | 1 |
| X103073 | SFR | 0.625 | 2025-08 | 11 | A | 8 | 11 | 1 |
| X103073 | SFR | 0.625 | 2025-09 | 8 | A | 9 | 8 | 1 |
| X103073 | SFR | 0.625 | 2025-10 | 4 | A | 10 | 4 | 1 |
| X103073 | SFR | 0.625 | 2025-11 | 2 | A | 11 | 2 | 1 |
| X103073 | SFR | 0.625 | 2025-12 | 2 | A | 12 | 2 | 1 |
| X104271 | SFR | 0.625 | 2025-01 | 3 | A | 1 | 3 | 1 |
| X104271 | SFR | 0.625 | 2025-02 | 4 | A | 2 | 4 | 1 |
| X104271 | SFR | 0.625 | 2025-03 | 5 | A | 3 | 5 | 1 |
| X104271 | SFR | 0.625 | 2025-04 | 4 | A | 4 | 4 | 1 |
| X104271 | SFR | 0.625 | 2025-05 | 4 | A | 5 | 4 | 1 |
| X104271 | SFR | 0.625 | 2025-06 | 4 | A | 6 | 4 | 1 |
| X104271 | SFR | 0.625 | 2025-07 | 4 | A | 7 | 4 | 1 |
| X104271 | SFR | 0.625 | 2025-08 | 5 | A | 8 | 5 | 1 |
| X104271 | SFR | 0.625 | 2025-09 | 5 | A | 9 | 5 | 1 |

… (20,460 more rows in the original file)

**Sheet: Billed volume**

| Billed volume by class and month, 2025 (CCF) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Billing system year-end close, report BR-41. These totals are what the estimates are scaled to. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Code | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year | Jun-Sep |
| Single-family residential | SFR | 514499 | 467215 | 523118 | 510271 | 650057 | 820750 | 943302 | 906268 | 764187 | 586730 | 498108 | 518514 | 7703019 | 3434507 |
| Multi-family | MF | 293653 | 262049 | 290694 | 284846 | 311759 | 312110 | 332563 | 333894 | 309456 | 303636 | 288574 | 301568 | 3624802 | 1288023 |
| Commercial | COM | 300441 | 269562 | 298116 | 296768 | 338659 | 391861 | 425966 | 432429 | 376604 | 327962 | 296176 | 303473 | 4058017 | 1626860 |
| Public / institutional | PUB | 91900 | 86687 | 92747 | 97949 | 146737 | 209740 | 233154 | 237933 | 200609 | 121934 | 90786 | 94073 | 1704249 | 881436 |
| Industrial | IND | 299863 | 268224 | 304797 | 297130 | 305350 | 324626 | 346478 | 340391 | 325114 | 315842 | 289767 | 295885 | 3713467 | 1336609 |
| Wholesale (contract) | WHL | 120158 | 111533 | 121801 | 122561 | 132002 | 146884 | 158292 | 157388 | 137023 | 128968 | 119142 | 121184 | 1576936 | 599587 |
| Retail total |   | 1500356 | 1353737 | 1509472 | 1486964 | 1752562 | 2059087 | 2281463 | 2250915 | 1975970 | 1656104 | 1463411 | 1513513 | 20803554 | 8567435 |
| All classes |   | 1620514 | 1465270 | 1631273 | 1609525 | 1884564 | 2205971 | 2439755 | 2408303 | 2112993 | 1785072 | 1582553 | 1634697 | 22380490 | 9167022 |
| Does the account sample line up with billed volume?  Expanded sample / billed volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Accts per sample acct | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |   |
| Single-family residential | 93.6667 | 0.9949 | 0.9968 | 0.9941 | 0.9909 | 0.9961 | 0.9914 | 0.9972 | 0.9978 | 0.9964 | 0.993 | 0.9946 | 0.9901 | 0.9947 |   |
| Multi-family | 26.0667 | 1.0098 | 1.0087 | 1.0133 | 1.0103 | 1.0042 | 1.0092 | 1.0059 | 1.0129 | 1.0078 | 1.0052 | 0.9973 | 1.0125 | 1.0081 |   |
| Commercial | 36 | 0.9826 | 0.9875 | 0.9947 | 0.9884 | 0.9875 | 0.9813 | 0.9834 | 0.993 | 0.9808 | 0.987 | 0.9956 | 0.9866 | 0.9871 |   |
| Public / institutional | 8.7222 | 1.0059 | 1.0048 | 1.0105 | 1.0074 | 1.0068 | 1.0155 | 1.012 | 1.008 | 1.011 | 1.0115 | 1.0087 | 1.003 | 1.0095 |   |
| Industrial | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Wholesale (contract) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Cancelled bills net out because each X row carries the negative of the bill it cancels. Every month lands within about 2%, as the billing file says it should. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The sample is needed only for Option 3, where a bill's size decides its rate. Elsewhere one rate covers the whole class, so billed volume is used directly. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Option 3 blocks**

| Option 3: single-family response, bill by bill |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bills are whole CCF, so all bills of the same size respond alike. Counting bills by size and month gives the same answer as 14,212 separate rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Change in single-family use under Option 3, by month (carried to "Volume change") |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |   |   |   |
| Low | -0.0061 | -0.0046 | -0.0065 | -0.0058 | -0.0104 | -0.0643 | -0.0747 | -0.072 | -0.0585 | -0.0082 | -0.0056 | -0.0059 |   |   |   |
| Central | -0.0132 | -0.01 | -0.0142 | -0.0127 | -0.0225 | -0.0941 | -0.1088 | -0.1048 | -0.0853 | -0.0179 | -0.0122 | -0.0127 |   |   |   |
| High | -0.02 | -0.0152 | -0.0216 | -0.0193 | -0.0343 | -0.1204 | -0.139 | -0.1333 | -0.1091 | -0.0272 | -0.0185 | -0.0194 |   |   |   |
| 14% step test | -0.0042 | -0.0027 | -0.0045 | -0.004 | -0.0079 | -0.0319 | -0.0349 | -0.0344 | -0.0304 | -0.0062 | -0.0037 | -0.0042 |   |   |   |
| B. Where bills and water fall, year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Share of bills |   | Share of water |   | L&amp;V share |   |   |   |   |   |   |   |   |   |   |
| Block 1 | 0.6039 |   | 0.7256 |   | 0.7256 |   |   |   |   |   |   |   |   |   |   |
| Block 2 | 0.3162 |   | 0.1999 |   | 0.1999 |   |   |   |   |   |   |   |   |   |   |
| Block 3 | 0.0799 |   | 0.0745 |   | 0.0745 |   |   |   |   |   |   |   |   |   |   |
| Sample CCF | 5465 | 4972 | 5552 | 5398 | 6913 | 8687 | 10043 | 9654 | 8129 | 6220 | 5289 | 5481 | 81803 |   |   |
| Bills | 1183 | 1184 | 1186 | 1185 | 1186 | 1185 | 1186 | 1185 | 1186 | 1184 | 1183 | 1179 | 14212 |   |   |
| A bill responds to the rate of the block it ends in (RP-2025-07). If the response would carry it over a block edge, it is held at the edge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block 1 is cheaper than today (\$2.80 against \$2.94), so bills of 5 CCF or less edge up. Larger bills come down, most of all in summer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Bills by size (number of final bills, from "Bills") and new use per bill, CCF |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Number of bills in the sample |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bill, CCF | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year | Block | New rate, \$ |
| 0 | 1 | 3 | 5 | 6 | 4 | 2 | 3 | 4 | 3 | 2 | 1 | 0 | 34 | 1 | 2.8 |
| 1 | 18 | 34 | 20 | 22 | 1 | 2 | 1 | 1 | 1 | 4 | 24 | 23 | 151 | 1 | 2.8 |
| 2 | 130 | 190 | 138 | 130 | 69 | 53 | 30 | 33 | 57 | 86 | 148 | 132 | 1196 | 1 | 2.8 |
| 3 | 259 | 288 | 247 | 257 | 142 | 111 | 90 | 93 | 121 | 187 | 270 | 244 | 2309 | 1 | 2.8 |
| 4 | 260 | 261 | 261 | 269 | 226 | 165 | 154 | 151 | 161 | 272 | 280 | 275 | 2735 | 1 | 2.8 |
| 5 | 198 | 167 | 190 | 195 | 218 | 160 | 136 | 144 | 180 | 207 | 167 | 195 | 2157 | 1 | 2.8 |
| 6 | 133 | 97 | 132 | 122 | 145 | 133 | 128 | 134 | 156 | 128 | 121 | 105 | 1534 | 2 | 3.9 |
| 7 | 69 | 58 | 69 | 78 | 130 | 136 | 105 | 101 | 126 | 104 | 75 | 78 | 1129 | 2 | 3.9 |
| 8 | 45 | 39 | 51 | 39 | 88 | 87 | 114 | 102 | 117 | 75 | 29 | 46 | 832 | 2 | 3.9 |
| 9 | 28 | 15 | 26 | 29 | 59 | 84 | 88 | 87 | 66 | 50 | 34 | 43 | 609 | 2 | 3.9 |
| 10 | 15 | 16 | 19 | 13 | 35 | 61 | 55 | 74 | 49 | 22 | 12 | 19 | 390 | 2 | 3.9 |
| 11 | 13 | 6 | 11 | 11 | 11 | 39 | 60 | 55 | 41 | 16 | 6 | 5 | 274 | 3 | 5.22 |
| 12 | 3 | 4 | 8 | 5 | 15 | 29 | 35 | 44 | 23 | 13 | 6 | 6 | 191 | 3 | 5.22 |
| 13 | 6 | 3 | 3 | 2 | 10 | 23 | 43 | 23 | 17 | 7 | 3 | 0 | 140 | 3 | 5.22 |
| 14 | 3 | 1 | 1 | 4 | 13 | 19 | 23 | 27 | 10 | 3 | 2 | 3 | 109 | 3 | 5.22 |
| 15 | 0 | 0 | 0 | 1 | 4 | 20 | 16 | 16 | 13 | 3 | 1 | 0 | 74 | 3 | 5.22 |
| 16 | 1 | 1 | 1 | 0 | 7 | 7 | 12 | 19 | 10 | 3 | 1 | 3 | 65 | 3 | 5.22 |
| 17 | 0 | 0 | 1 | 1 | 1 | 10 | 15 | 11 | 6 | 1 | 1 | 1 | 48 | 3 | 5.22 |
| 18 | 0 | 0 | 0 | 1 | 3 | 7 | 8 | 7 | 4 | 0 | 0 | 0 | 30 | 3 | 5.22 |
| 19 | 0 | 0 | 0 | 0 | 1 | 6 | 11 | 12 | 6 | 1 | 0 | 0 | 37 | 3 | 5.22 |
| 20 | 0 | 0 | 0 | 0 | 1 | 5 | 8 | 6 | 3 | 0 | 0 | 0 | 23 | 3 | 5.22 |
| 21 | 0 | 0 | 0 | 0 | 0 | 3 | 6 | 6 | 2 | 0 | 2 | 0 | 19 | 3 | 5.22 |
| 22 | 1 | 0 | 0 | 0 | 1 | 4 | 4 | 3 | 2 | 0 | 0 | 0 | 15 | 3 | 5.22 |
| 23 | 0 | 0 | 0 | 0 | 0 | 5 | 9 | 6 | 3 | 0 | 0 | 0 | 23 | 3 | 5.22 |
| 24 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 2 | 1 | 0 | 0 | 0 | 8 | 3 | 5.22 |
| 25 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 5 | 0 | 0 | 0 | 0 | 7 | 3 | 5.22 |
| 26 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 5 | 1 | 0 | 0 | 0 | 14 | 3 | 5.22 |
| 27 | 0 | 0 | 1 | 0 | 0 | 1 | 5 | 2 | 0 | 0 | 0 | 0 | 9 | 3 | 5.22 |
| 28 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 3 | 2 | 0 | 0 | 0 | 7 | 3 | 5.22 |
| 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 3 | 5.22 |
| 30 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 4 | 3 | 5.22 |
| 31 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 3 | 5.22 |
| 32 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 3 | 5.22 |
| 33 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 5.22 |
| 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 3 | 5.22 |
| 35 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 6 | 3 | 5.22 |
| 36 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 5.22 |
| 37 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 5.22 |
| 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 5.22 |
| 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 3 | 5.22 |

… (45 more rows and more columns in the original file)

**Sheet: Volume change**

| Change in billed volume by option, class and month (CCF) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Billed volume x ((new rate / current rate) ^ elasticity - 1). Filter on Option, Case or Class. Finance can take volumes by class from here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Case | Class | Current rate | New rate Oct-May | New rate Jun-Sep | Elast. Oct-May | Elast. Jun-Sep | Cap on step | Jan | Feb | Mar | Apr | May | Jun | Jul |
| 1 Across-the-board | Low | Single-family residential | 2.94 | 3.2 | 3.2 | -0.05 | -0.22 | 99 | -2175.35 | -1975.43 | -2211.79 | -2157.48 | -2748.5 | -15159.6 | -17423.1 |
| 1 Across-the-board | Low | Multi-family | 2.71 | 2.95 | 2.95 | -0.02 | -0.03 | 99 | -497.945 | -444.354 | -492.927 | -483.011 | -528.647 | -793.527 | -845.528 |
| 1 Across-the-board | Low | Commercial | 2.71 | 2.95 | 2.95 | -0.06 | -0.14 | 99 | -1525.78 | -1368.96 | -1513.97 | -1507.12 | -1719.86 | -4627.73 | -5030.5 |
| 1 Across-the-board | Low | Public / institutional | 2.71 | 2.95 | 2.95 | -0.03 | -0.18 | 99 | -233.652 | -220.398 | -235.805 | -249.031 | -373.073 | -3179.26 | -3534.18 |
| 1 Across-the-board | Low | Industrial | 2.18 | 2.38 | 2.38 | -0.08 | -0.08 | 99 | -2098.28 | -1876.88 | -2132.8 | -2079.15 | -2136.67 | -2271.55 | -2424.46 |
| 1 Across-the-board | Low | Retail total |   |   |   |   |   |   | -6531 | -5886.03 | -6587.3 | -6475.79 | -7506.76 | -26031.6 | -29257.8 |
| 1 Across-the-board | Central | Single-family residential | 2.94 | 3.2 | 3.2 | -0.11 | -0.34 | 99 | -4773.64 | -4334.93 | -4853.61 | -4734.41 | -6031.37 | -23310 | -26790.6 |
| 1 Across-the-board | Central | Multi-family | 2.71 | 2.95 | 2.95 | -0.06 | -0.1 | 99 | -1491.3 | -1330.8 | -1476.28 | -1446.58 | -1583.25 | -2637.25 | -2810.07 |
| 1 Across-the-board | Central | Commercial | 2.71 | 2.95 | 2.95 | -0.14 | -0.26 | 99 | -3548.1 | -3183.43 | -3520.64 | -3504.72 | -3999.44 | -8550.84 | -9295.05 |
| 1 Across-the-board | Central | Public / institutional | 2.71 | 2.95 | 2.95 | -0.1 | -0.41 | 99 | -776.532 | -732.484 | -783.689 | -827.645 | -1239.89 | -7171.62 | -7972.22 |
| 1 Across-the-board | Central | Industrial | 2.18 | 2.38 | 2.38 | -0.22 | -0.22 | 99 | -5734.99 | -5129.89 | -5829.36 | -5682.72 | -5839.93 | -6208.6 | -6626.52 |
| 1 Across-the-board | Central | Retail total |   |   |   |   |   |   | -16324.6 | -14711.5 | -16463.6 | -16196.1 | -18693.9 | -47878.4 | -53494.5 |
| 1 Across-the-board | High | Single-family residential | 2.94 | 3.2 | 3.2 | -0.17 | -0.46 | 99 | -7358.74 | -6682.45 | -7482.02 | -7298.27 | -9297.6 | -31378.1 | -36063.4 |
| 1 Across-the-board | High | Multi-family | 2.71 | 2.95 | 2.95 | -0.1 | -0.17 | 99 | -2481.3 | -2214.25 | -2456.29 | -2406.88 | -2634.29 | -4470.06 | -4762.99 |
| 1 Across-the-board | High | Commercial | 2.71 | 2.95 | 2.95 | -0.22 | -0.38 | 99 | -5556.73 | -4985.62 | -5513.73 | -5488.8 | -6263.59 | -12434.2 | -13516.4 |
| 1 Across-the-board | High | Public / institutional | 2.71 | 2.95 | 2.95 | -0.17 | -0.64 | 99 | -1316.2 | -1241.54 | -1328.33 | -1402.83 | -2101.58 | -11086.8 | -12324.5 |
| 1 Across-the-board | High | Industrial | 2.18 | 2.38 | 2.38 | -0.36 | -0.36 | 99 | -9327.29 | -8343.16 | -9480.77 | -9242.28 | -9497.97 | -10097.6 | -10777.3 |
| 1 Across-the-board | High | Retail total |   |   |   |   |   |   | -26040.3 | -23467 | -26261.1 | -25839.1 | -29795 | -69466.7 | -77444.5 |
| 1 Across-the-board | 14% step test | Single-family residential | 2.94 | 3.2 | 3.2 | -0.11 | -0.34 | 0.14 | -4773.64 | -4334.93 | -4853.61 | -4734.41 | -6031.37 | -23310 | -26790.6 |
| 1 Across-the-board | 14% step test | Multi-family | 2.71 | 2.95 | 2.95 | -0.06 | -0.1 | 0.14 | -1491.3 | -1330.8 | -1476.28 | -1446.58 | -1583.25 | -2637.25 | -2810.07 |
| 1 Across-the-board | 14% step test | Commercial | 2.71 | 2.95 | 2.95 | -0.14 | -0.26 | 0.14 | -3548.1 | -3183.43 | -3520.64 | -3504.72 | -3999.44 | -8550.84 | -9295.05 |
| 1 Across-the-board | 14% step test | Public / institutional | 2.71 | 2.95 | 2.95 | -0.1 | -0.41 | 0.14 | -776.532 | -732.484 | -783.689 | -827.645 | -1239.89 | -7171.62 | -7972.22 |
| 1 Across-the-board | 14% step test | Industrial | 2.18 | 2.38 | 2.38 | -0.22 | -0.22 | 0.14 | -5734.99 | -5129.89 | -5829.36 | -5682.72 | -5839.93 | -6208.6 | -6626.52 |
| 1 Across-the-board | 14% step test | Retail total |   |   |   |   |   |   | -16324.6 | -14711.5 | -16463.6 | -16196.1 | -18693.9 | -47878.4 | -53494.5 |
| 2 Base charge | Low | Single-family residential | 2.94 | 2.82 | 2.82 | -0.05 | -0.22 | 99 | 1073.15 | 974.52 | 1091.12 | 1064.33 | 1355.89 | 7559.23 | 8687.95 |
| 2 Base charge | Low | Multi-family | 2.71 | 2.6 | 2.6 | -0.02 | -0.03 | 99 | 243.464 | 217.262 | 241.011 | 236.162 | 258.475 | 388.23 | 413.671 |
| 2 Base charge | Low | Commercial | 2.71 | 2.6 | 2.6 | -0.06 | -0.14 | 99 | 747.895 | 671.027 | 742.107 | 738.752 | 843.032 | 2279.87 | 2478.3 |
| 2 Base charge | Low | Public / institutional | 2.71 | 2.6 | 2.6 | -0.03 | -0.18 | 99 | 114.313 | 107.829 | 115.367 | 121.838 | 182.524 | 1570.24 | 1745.53 |
| 2 Base charge | Low | Industrial | 2.18 | 2.09 | 2.09 | -0.08 | -0.08 | 99 | 1013.1 | 906.211 | 1029.77 | 1003.87 | 1031.64 | 1096.77 | 1170.6 |
| 2 Base charge | Low | Retail total |   |   |   |   |   |   | 3191.92 | 2876.85 | 3219.38 | 3164.95 | 3671.57 | 12894.3 | 14496 |
| 2 Base charge | Central | Single-family residential | 2.94 | 2.82 | 2.82 | -0.11 | -0.34 | 99 | 2363.88 | 2146.63 | 2403.48 | 2344.45 | 2986.7 | 11711.7 | 13460.5 |
| 2 Base charge | Central | Multi-family | 2.71 | 2.6 | 2.6 | -0.06 | -0.1 | 99 | 730.998 | 652.325 | 723.632 | 709.074 | 776.069 | 1295.98 | 1380.91 |
| 2 Base charge | Central | Commercial | 2.71 | 2.6 | 2.6 | -0.14 | -0.26 | 99 | 1747.99 | 1568.33 | 1734.46 | 1726.62 | 1970.34 | 4244.6 | 4614.03 |
| 2 Base charge | Central | Public / institutional | 2.71 | 2.6 | 2.6 | -0.1 | -0.41 | 99 | 381.598 | 359.952 | 385.115 | 406.715 | 609.298 | 3593.77 | 3994.95 |
| 2 Base charge | Central | Industrial | 2.18 | 2.09 | 2.09 | -0.22 | -0.22 | 99 | 2794.28 | 2499.45 | 2840.26 | 2768.81 | 2845.41 | 3025.04 | 3228.66 |
| 2 Base charge | Central | Retail total |   |   |   |   |   |   | 8018.74 | 7226.69 | 8086.94 | 7955.67 | 9187.82 | 23871.1 | 26679.1 |
| 2 Base charge | High | Single-family residential | 2.94 | 2.82 | 2.82 | -0.17 | -0.46 | 99 | 3657.84 | 3321.67 | 3719.11 | 3627.78 | 4621.59 | 15885.1 | 18257 |
| 2 Base charge | High | Multi-family | 2.71 | 2.6 | 2.6 | -0.1 | -0.17 | 99 | 1219.34 | 1088.11 | 1207.05 | 1182.77 | 1294.52 | 2206.37 | 2350.95 |
| 2 Base charge | High | Commercial | 2.71 | 2.6 | 2.6 | -0.22 | -0.38 | 99 | 2751.4 | 2468.61 | 2730.1 | 2717.76 | 3101.39 | 6219.13 | 6760.4 |
| 2 Base charge | High | Public / institutional | 2.71 | 2.6 | 2.6 | -0.17 | -0.64 | 99 | 649.659 | 612.807 | 655.646 | 692.42 | 1037.31 | 5636.67 | 6265.92 |
| 2 Base charge | High | Industrial | 2.18 | 2.09 | 2.09 | -0.36 | -0.36 | 99 | 4586 | 4102.13 | 4661.46 | 4544.21 | 4669.92 | 4964.72 | 5298.92 |
| 2 Base charge | High | Retail total |   |   |   |   |   |   | 12864.2 | 11593.3 | 12973.4 | 12764.9 | 14724.7 | 34912 | 38933.2 |
| 2 Base charge | 14% step test | Single-family residential | 2.94 | 2.82 | 2.82 | -0.11 | -0.34 | 0.14 | 2363.88 | 2146.63 | 2403.48 | 2344.45 | 2986.7 | 11711.7 | 13460.5 |
| 2 Base charge | 14% step test | Multi-family | 2.71 | 2.6 | 2.6 | -0.06 | -0.1 | 0.14 | 730.998 | 652.325 | 723.632 | 709.074 | 776.069 | 1295.98 | 1380.91 |
| 2 Base charge | 14% step test | Commercial | 2.71 | 2.6 | 2.6 | -0.14 | -0.26 | 0.14 | 1747.99 | 1568.33 | 1734.46 | 1726.62 | 1970.34 | 4244.6 | 4614.03 |
| 2 Base charge | 14% step test | Public / institutional | 2.71 | 2.6 | 2.6 | -0.1 | -0.41 | 0.14 | 381.598 | 359.952 | 385.115 | 406.715 | 609.298 | 3593.77 | 3994.95 |
| 2 Base charge | 14% step test | Industrial | 2.18 | 2.09 | 2.09 | -0.22 | -0.22 | 0.14 | 2794.28 | 2499.45 | 2840.26 | 2768.81 | 2845.41 | 3025.04 | 3228.66 |
| 2 Base charge | 14% step test | Retail total |   |   |   |   |   |   | 8018.74 | 7226.69 | 8086.94 | 7955.67 | 9187.82 | 23871.1 | 26679.1 |
| 3 Residential blocks | Low | Single-family residential | 2.94 | blocks | blocks | -0.05 | -0.22 | 99 | -3114.31 | -2154.72 | -3409.97 | -2972.78 | -6733.27 | -52799 | -70510.4 |
| 3 Residential blocks | Low | Multi-family | 2.71 | 2.95 | 2.95 | -0.02 | -0.03 | 99 | -497.945 | -444.354 | -492.927 | -483.011 | -528.647 | -793.527 | -845.528 |
| 3 Residential blocks | Low | Commercial | 2.71 | 2.95 | 2.95 | -0.06 | -0.14 | 99 | -1525.78 | -1368.96 | -1513.97 | -1507.12 | -1719.86 | -4627.73 | -5030.5 |
| 3 Residential blocks | Low | Public / institutional | 2.71 | 2.95 | 2.95 | -0.03 | -0.18 | 99 | -233.652 | -220.398 | -235.805 | -249.031 | -373.073 | -3179.26 | -3534.18 |
| 3 Residential blocks | Low | Industrial | 2.18 | 2.38 | 2.38 | -0.08 | -0.08 | 99 | -2098.28 | -1876.88 | -2132.8 | -2079.15 | -2136.67 | -2271.55 | -2424.46 |
| 3 Residential blocks | Low | Retail total |   |   |   |   |   |   | -7469.96 | -6065.31 | -7785.47 | -7291.1 | -11491.5 | -63671.1 | -82345.1 |
| 3 Residential blocks | Central | Single-family residential | 2.94 | blocks | blocks | -0.11 | -0.34 | 99 | -6766.53 | -4677.95 | -7407.72 | -6458.72 | -14631.9 | -77223.1 | -102656 |
| 3 Residential blocks | Central | Multi-family | 2.71 | 2.95 | 2.95 | -0.06 | -0.1 | 99 | -1491.3 | -1330.8 | -1476.28 | -1446.58 | -1583.25 | -2637.25 | -2810.07 |
| 3 Residential blocks | Central | Commercial | 2.71 | 2.95 | 2.95 | -0.14 | -0.26 | 99 | -3548.1 | -3183.43 | -3520.64 | -3504.72 | -3999.44 | -8550.84 | -9295.05 |

… (40 more rows and more columns in the original file)

**Sheet: Withdrawal**

| From billed volume to groundwater withdrawal, by month (MG) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change in billed volume = change in finished water (leakage does not move). Withdrawal change = finished water change x 1.024 for plant use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Case | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year | Jun-Sep |
| 2025 base (the "today's rates" case for 2027) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Billed, all classes |   | 1212.14 | 1096.02 | 1220.19 | 1203.92 | 1409.65 | 1650.07 | 1824.94 | 1801.41 | 1580.52 | 1335.23 | 1183.75 | 1222.75 | 16740.6 | 6856.93 |
| Finished water to system |   | 1480.2 | 1341.6 | 1459.5 | 1404.7 | 1621.4 | 1851.6 | 2042 | 2005.9 | 1777.9 | 1547.4 | 1394.2 | 1476.6 | 19403 | 7677.4 |
| Withdrawal |   | 1515 | 1375.3 | 1495.6 | 1438.7 | 1658.8 | 1895.2 | 2093.8 | 2057 | 1819.6 | 1583.8 | 1430.1 | 1514.9 | 19877.8 | 7865.6 |
| Change in finished water, MG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 Across-the-board | Low | -4.8852 | -4.4027 | -4.9273 | -4.8439 | -5.6151 | -19.4717 | -21.8848 | -21.4551 | -18.4494 | -5.3716 | -4.7557 | -4.9028 | -120.965 | -81.261 |
| 1 Across-the-board | Central | -12.2108 | -11.0042 | -12.3147 | -12.1147 | -13.983 | -35.813 | -40.0139 | -39.3762 | -34.119 | -13.4115 | -11.8886 | -12.2523 | -248.502 | -149.322 |
| 1 Across-the-board | High | -19.4781 | -17.5533 | -19.6433 | -19.3276 | -22.2867 | -51.9611 | -57.9285 | -57.0844 | -49.6033 | -21.3882 | -18.9648 | -19.5438 | -374.763 | -216.577 |
| 1 Across-the-board | 14% step test | -12.2108 | -11.0042 | -12.3147 | -12.1147 | -13.983 | -35.813 | -40.0139 | -39.3762 | -34.119 | -13.4115 | -11.8886 | -12.2523 | -248.502 | -149.322 |
| 2 Base charge | Low | 2.3876 | 2.1519 | 2.4081 | 2.3674 | 2.7463 | 9.645 | 10.843 | 10.6287 | 9.1365 | 2.626 | 2.3243 | 2.3963 | 59.6611 | 40.2532 |
| 2 Base charge | Central | 5.998 | 5.4056 | 6.049 | 5.9508 | 6.8725 | 17.8556 | 19.9559 | 19.636 | 17.0064 | 6.5893 | 5.8398 | 6.0188 | 123.178 | 74.4539 |
| 2 Base charge | High | 9.6224 | 8.6718 | 9.7041 | 9.5482 | 11.0141 | 26.1142 | 29.122 | 28.6961 | 24.9222 | 10.5677 | 9.3689 | 9.6551 | 187.007 | 108.854 |
| 2 Base charge | 14% step test | 5.998 | 5.4056 | 6.049 | 5.9508 | 6.8725 | 17.8556 | 19.9559 | 19.636 | 17.0064 | 6.5893 | 5.8398 | 6.0188 | 123.178 | 74.4539 |
| 3 Residential blocks | Low | -5.5875 | -4.5369 | -5.8235 | -5.4537 | -8.5957 | -47.626 | -61.5941 | -57.7717 | -41.357 | -7.1254 | -5.2679 | -5.5348 | -256.274 | -208.349 |
| 3 Residential blocks | Central | -13.7015 | -11.2608 | -14.2252 | -13.4045 | -20.4162 | -76.14 | -96.7612 | -91.1789 | -66.6311 | -17.1843 | -12.9661 | -13.5921 | -447.462 | -330.711 |
| 3 Residential blocks | High | -21.6783 | -17.8818 | -22.4852 | -21.2244 | -32.0229 | -102.423 | -129.056 | -121.526 | -90.1167 | -27.0634 | -20.5456 | -21.529 | -627.552 | -443.121 |
| 3 Residential blocks | 14% step test | -10.2445 | -8.709 | -10.4375 | -10.0843 | -13.2979 | -37.9716 | -44.6248 | -43.4351 | -35.2761 | -12.0391 | -9.8004 | -10.2639 | -246.184 | -161.308 |
| 4 Summer rate | Low | 0 | 0 | 0 | 0 | 0 | -44.0221 | -49.4814 | -48.5104 | -41.7071 | 0 | 0 | 0 | -183.721 | -183.721 |
| 4 Summer rate | Central | 0 | 0 | 0 | 0 | 0 | -80.316 | -89.7461 | -88.3152 | -76.5072 | 0 | 0 | 0 | -334.885 | -334.885 |
| 4 Summer rate | High | 0 | 0 | 0 | 0 | 0 | -115.643 | -128.937 | -127.054 | -110.38 | 0 | 0 | 0 | -482.014 | -482.014 |
| 4 Summer rate | 14% step test | 0 | 0 | 0 | 0 | 0 | -54.7115 | -61.1397 | -60.1652 | -52.113 | 0 | 0 | 0 | -228.13 | -228.13 |
| Change in withdrawal, MG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 Across-the-board | Low | -5.0024 | -4.5084 | -5.0456 | -4.9601 | -5.7498 | -19.939 | -22.4101 | -21.97 | -18.8922 | -5.5005 | -4.8699 | -5.0204 | -123.868 | -83.2113 |
| 1 Across-the-board | Central | -12.5038 | -11.2683 | -12.6103 | -12.4054 | -14.3186 | -36.6725 | -40.9742 | -40.3212 | -34.9379 | -13.7334 | -12.1739 | -12.5464 | -254.466 | -152.906 |
| 1 Across-the-board | High | -19.9456 | -17.9746 | -20.1148 | -19.7915 | -22.8215 | -53.2082 | -59.3188 | -58.4544 | -50.7938 | -21.9016 | -19.42 | -20.0128 | -383.757 | -221.775 |
| 1 Across-the-board | 14% step test | -12.5038 | -11.2683 | -12.6103 | -12.4054 | -14.3186 | -36.6725 | -40.9742 | -40.3212 | -34.9379 | -13.7334 | -12.1739 | -12.5464 | -254.466 | -152.906 |
| 2 Base charge | Low | 2.4449 | 2.2035 | 2.4659 | 2.4242 | 2.8122 | 9.8764 | 11.1033 | 10.8837 | 9.3558 | 2.689 | 2.3801 | 2.4539 | 61.093 | 41.2193 |
| 2 Base charge | Central | 6.142 | 5.5353 | 6.1942 | 6.0937 | 7.0374 | 18.2841 | 20.4349 | 20.1072 | 17.4145 | 6.7474 | 5.98 | 6.1632 | 126.134 | 76.2408 |
| 2 Base charge | High | 9.8534 | 8.8799 | 9.937 | 9.7773 | 11.2784 | 26.7409 | 29.821 | 29.3848 | 25.5203 | 10.8213 | 9.5938 | 9.8869 | 191.495 | 111.467 |
| 2 Base charge | 14% step test | 6.142 | 5.5353 | 6.1942 | 6.0937 | 7.0374 | 18.2841 | 20.4349 | 20.1072 | 17.4145 | 6.7474 | 5.98 | 6.1632 | 126.134 | 76.2408 |
| 3 Residential blocks | Low | -5.7216 | -4.6457 | -5.9633 | -5.5846 | -8.802 | -48.769 | -63.0724 | -59.1582 | -42.3496 | -7.2964 | -5.3944 | -5.6677 | -262.425 | -213.349 |
| 3 Residential blocks | Central | -14.0303 | -11.5311 | -14.5666 | -13.7262 | -20.9062 | -77.9673 | -99.0835 | -93.3672 | -68.2302 | -17.5968 | -13.2773 | -13.9183 | -458.201 | -338.648 |
| 3 Residential blocks | High | -22.1986 | -18.311 | -23.0249 | -21.7338 | -32.7914 | -104.881 | -132.153 | -124.442 | -92.2795 | -27.7129 | -21.0387 | -22.0457 | -642.613 | -453.756 |
| 3 Residential blocks | 14% step test | -10.4904 | -8.918 | -10.688 | -10.3264 | -13.617 | -38.8829 | -45.6958 | -44.4776 | -36.1227 | -12.328 | -10.0357 | -10.5102 | -252.093 | -165.179 |
| 4 Summer rate | Low | 0 | 0 | 0 | 0 | 0 | -45.0786 | -50.669 | -49.6747 | -42.708 | 0 | 0 | 0 | -188.13 | -188.13 |
| 4 Summer rate | Central | 0 | 0 | 0 | 0 | 0 | -82.2436 | -91.9 | -90.4347 | -78.3434 | 0 | 0 | 0 | -342.922 | -342.922 |
| 4 Summer rate | High | 0 | 0 | 0 | 0 | 0 | -118.418 | -132.032 | -130.104 | -113.029 | 0 | 0 | 0 | -493.583 | -493.583 |
| 4 Summer rate | 14% step test | 0 | 0 | 0 | 0 | 0 | -56.0246 | -62.6071 | -61.6092 | -53.3638 | 0 | 0 | 0 | -233.605 | -233.605 |
| Change in withdrawal, % of the month (carried to "Trigger days") |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 Across-the-board | Low | -0.0033 | -0.0033 | -0.0034 | -0.0034 | -0.0035 | -0.0105 | -0.0107 | -0.0107 | -0.0104 | -0.0035 | -0.0034 | -0.0033 | -0.0062 | -0.0106 |
| 1 Across-the-board | Central | -0.0083 | -0.0082 | -0.0084 | -0.0086 | -0.0086 | -0.0194 | -0.0196 | -0.0196 | -0.0192 | -0.0087 | -0.0085 | -0.0083 | -0.0128 | -0.0194 |
| 1 Across-the-board | High | -0.0132 | -0.0131 | -0.0134 | -0.0138 | -0.0138 | -0.0281 | -0.0283 | -0.0284 | -0.0279 | -0.0138 | -0.0136 | -0.0132 | -0.0193 | -0.0282 |
| 1 Across-the-board | 14% step test | -0.0083 | -0.0082 | -0.0084 | -0.0086 | -0.0086 | -0.0194 | -0.0196 | -0.0196 | -0.0192 | -0.0087 | -0.0085 | -0.0083 | -0.0128 | -0.0194 |
| 2 Base charge | Low | 0.0016 | 0.0016 | 0.0016 | 0.0017 | 0.0017 | 0.0052 | 0.0053 | 0.0053 | 0.0051 | 0.0017 | 0.0017 | 0.0016 | 0.0031 | 0.0052 |
| 2 Base charge | Central | 0.0041 | 0.004 | 0.0041 | 0.0042 | 0.0042 | 0.0096 | 0.0098 | 0.0098 | 0.0096 | 0.0043 | 0.0042 | 0.0041 | 0.0063 | 0.0097 |
| 2 Base charge | High | 0.0065 | 0.0065 | 0.0066 | 0.0068 | 0.0068 | 0.0141 | 0.0142 | 0.0143 | 0.014 | 0.0068 | 0.0067 | 0.0065 | 0.0096 | 0.0142 |
| 2 Base charge | 14% step test | 0.0041 | 0.004 | 0.0041 | 0.0042 | 0.0042 | 0.0096 | 0.0098 | 0.0098 | 0.0096 | 0.0043 | 0.0042 | 0.0041 | 0.0063 | 0.0097 |
| 3 Residential blocks | Low | -0.0038 | -0.0034 | -0.004 | -0.0039 | -0.0053 | -0.0257 | -0.0301 | -0.0288 | -0.0233 | -0.0046 | -0.0038 | -0.0037 | -0.0132 | -0.0271 |
| 3 Residential blocks | Central | -0.0093 | -0.0084 | -0.0097 | -0.0095 | -0.0126 | -0.0411 | -0.0473 | -0.0454 | -0.0375 | -0.0111 | -0.0093 | -0.0092 | -0.0231 | -0.0431 |
| 3 Residential blocks | High | -0.0147 | -0.0133 | -0.0154 | -0.0151 | -0.0198 | -0.0553 | -0.0631 | -0.0605 | -0.0507 | -0.0175 | -0.0147 | -0.0146 | -0.0323 | -0.0577 |
| 3 Residential blocks | 14% step test | -0.0069 | -0.0065 | -0.0071 | -0.0072 | -0.0082 | -0.0205 | -0.0218 | -0.0216 | -0.0199 | -0.0078 | -0.007 | -0.0069 | -0.0127 | -0.021 |
| 4 Summer rate | Low | 0 | 0 | 0 | 0 | 0 | -0.0238 | -0.0242 | -0.0241 | -0.0235 | 0 | 0 | 0 | -0.0095 | -0.0239 |
| 4 Summer rate | Central | 0 | 0 | 0 | 0 | 0 | -0.0434 | -0.0439 | -0.044 | -0.0431 | 0 | 0 | 0 | -0.0173 | -0.0436 |
| 4 Summer rate | High | 0 | 0 | 0 | 0 | 0 | -0.0625 | -0.0631 | -0.0632 | -0.0621 | 0 | 0 | 0 | -0.0248 | -0.0628 |
| 4 Summer rate | 14% step test | 0 | 0 | 0 | 0 | 0 | -0.0296 | -0.0299 | -0.03 | -0.0293 | 0 | 0 | 0 | -0.0118 | -0.0297 |
| Withdrawal under each option, MG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 Across-the-board | Low | 1510 | 1370.79 | 1490.55 | 1433.74 | 1653.05 | 1875.26 | 2071.39 | 2035.03 | 1800.71 | 1578.3 | 1425.23 | 1509.88 | 19753.9 | 7782.39 |

… (15 more rows in the original file)

**Sheet: Trigger days**

| Trigger days: days with combined withdrawal above 68 MG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each month's % change in withdrawal is applied to every day of that month in 2025, then days still above 68 MG are counted (Wellfield Protection Plan 5.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | 2025 base |   | 1 Across-the-board | 1 Across-the-board | 1 Across-the-board | 1 Across-the-board | 2 Base charge | 2 Base charge | 2 Base charge | 2 Base charge | 3 Residential blocks | 3 Residential blocks | 3 Residential blocks |
|   |   |   |   |   | Low | Central | High | 14% step test | Low | Central | High | 14% step test | Low | Central | High |
| Trigger days, year |   |   | 29 |   | 20 | 18 | 15 | 18 | 33 | 37 | 39 | 37 | 15 | 6 | 4 |
| Change from base |   |   |   |   | -9 | -11 | -14 | -11 | 4 | 8 | 10 | 8 | -14 | -23 | -25 |
| Highest day, MG |   |   | 78.06 |   | 77.2245 | 76.5324 | 75.8485 | 76.5324 | 78.4739 | 78.8218 | 79.1718 | 78.8218 | 75.7086 | 74.366 | 73.1331 |
| By month: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jan |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Feb |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mar |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Apr |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| May |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jun |   |   | 4 |   | 3 | 3 | 3 | 3 | 4 | 5 | 7 | 5 | 3 | 2 | 1 |
| Jul |   |   | 15 |   | 10 | 8 | 8 | 8 | 17 | 18 | 18 | 18 | 8 | 4 | 3 |
| Aug |   |   | 10 |   | 7 | 7 | 4 | 7 | 12 | 14 | 14 | 14 | 4 | 0 | 0 |
| Sep |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Oct |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nov |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec |   |   | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Several 2025 days sat within half a million gallons of 68, so differences of one or two days between options mean little. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Daily record, MG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Eastbank | Stillwater | Combined, 2025 | Month | 1, Low | 1, Central | 1, High | 1, 14% step test | 2, Low | 2, Central | 2, High | 2, 14% step test | 3, Low | 3, Central | 3, High |
| 2025-01-01 | 27.59 | 21.48 | 49.07 | 1 | 48.908 | 48.665 | 48.424 | 48.665 | 49.1492 | 49.2689 | 49.3891 | 49.2689 | 48.8847 | 48.6156 | 48.351 |
| 2025-01-02 | 28.68 | 20.43 | 49.11 | 1 | 48.9478 | 48.7047 | 48.4634 | 48.7047 | 49.1893 | 49.3091 | 49.4294 | 49.3091 | 48.9245 | 48.6552 | 48.3904 |
| 2025-01-03 | 27.85 | 20.77 | 48.62 | 1 | 48.4595 | 48.2187 | 47.9799 | 48.2187 | 48.6985 | 48.8171 | 48.9362 | 48.8171 | 48.4364 | 48.1697 | 47.9076 |
| 2025-01-04 | 28.41 | 20.53 | 48.94 | 1 | 48.7784 | 48.5361 | 48.2957 | 48.5361 | 49.019 | 49.1384 | 49.2583 | 49.1384 | 48.7552 | 48.4868 | 48.2229 |
| 2025-01-05 | 27.76 | 20.26 | 48.02 | 1 | 47.8614 | 47.6237 | 47.3878 | 47.6237 | 48.0975 | 48.2147 | 48.3323 | 48.2147 | 47.8386 | 47.5753 | 47.3164 |
| 2025-01-06 | 27.87 | 20.89 | 48.76 | 1 | 48.599 | 48.3576 | 48.1181 | 48.3576 | 48.8387 | 48.9577 | 49.0771 | 48.9577 | 48.5759 | 48.3084 | 48.0455 |
| 2025-01-07 | 28.65 | 20.69 | 49.34 | 1 | 49.1771 | 48.9328 | 48.6904 | 48.9328 | 49.4196 | 49.54 | 49.6609 | 49.54 | 49.1537 | 48.8831 | 48.617 |
| 2025-01-08 | 29.33 | 20.67 | 50 | 1 | 49.8349 | 49.5873 | 49.3417 | 49.5873 | 50.0807 | 50.2027 | 50.3252 | 50.2027 | 49.8112 | 49.537 | 49.2674 |
| 2025-01-09 | 30.67 | 20.19 | 50.86 | 1 | 50.6921 | 50.4402 | 50.1904 | 50.4402 | 50.9421 | 51.0662 | 51.1908 | 51.0662 | 50.6679 | 50.389 | 50.1148 |
| 2025-01-10 | 29 | 21.42 | 50.42 | 1 | 50.2535 | 50.0039 | 49.7562 | 50.0039 | 50.5014 | 50.6244 | 50.7479 | 50.6244 | 50.2296 | 49.9531 | 49.6812 |
| 2025-01-11 | 29.28 | 20.97 | 50.25 | 1 | 50.0841 | 49.8353 | 49.5884 | 49.8353 | 50.3311 | 50.4537 | 50.5768 | 50.4537 | 50.0602 | 49.7846 | 49.5137 |
| 2025-01-12 | 29.41 | 20.17 | 49.58 | 1 | 49.4163 | 49.1708 | 48.9273 | 49.1708 | 49.66 | 49.781 | 49.9025 | 49.781 | 49.3928 | 49.1208 | 48.8535 |
| 2025-01-13 | 27.69 | 21.39 | 49.08 | 1 | 48.9179 | 48.6749 | 48.4338 | 48.6749 | 49.1592 | 49.279 | 49.3992 | 49.279 | 48.8946 | 48.6255 | 48.3609 |
| 2025-01-14 | 28.34 | 20.85 | 49.19 | 1 | 49.0276 | 48.784 | 48.5424 | 48.784 | 49.2694 | 49.3894 | 49.5099 | 49.3894 | 49.0042 | 48.7345 | 48.4692 |
| 2025-01-15 | 27.97 | 20.94 | 48.91 | 1 | 48.7485 | 48.5063 | 48.2661 | 48.5063 | 48.9889 | 49.1083 | 49.2281 | 49.1083 | 48.7253 | 48.457 | 48.1933 |
| 2025-01-16 | 27.7 | 20.44 | 48.14 | 1 | 47.981 | 47.7427 | 47.5062 | 47.7427 | 48.2177 | 48.3352 | 48.4531 | 48.3352 | 47.9582 | 47.6942 | 47.4346 |
| 2025-01-17 | 26.65 | 20.71 | 47.36 | 1 | 47.2036 | 46.9691 | 46.7365 | 46.9691 | 47.4364 | 47.552 | 47.668 | 47.552 | 47.1811 | 46.9214 | 46.6661 |
| 2025-01-18 | 28.42 | 19 | 47.42 | 1 | 47.2634 | 47.0286 | 46.7957 | 47.0286 | 47.4965 | 47.6122 | 47.7284 | 47.6122 | 47.2409 | 46.9808 | 46.7252 |
| 2025-01-19 | 27.56 | 19.34 | 46.9 | 1 | 46.7451 | 46.5129 | 46.2825 | 46.5129 | 46.9757 | 47.0901 | 47.205 | 47.0901 | 46.7229 | 46.4657 | 46.2128 |
| 2025-01-20 | 27.22 | 20.23 | 47.45 | 1 | 47.2933 | 47.0584 | 46.8253 | 47.0584 | 47.5266 | 47.6424 | 47.7586 | 47.6424 | 47.2708 | 47.0106 | 46.7547 |
| 2025-01-21 | 28.65 | 19.92 | 48.57 | 1 | 48.4096 | 48.1691 | 47.9306 | 48.1691 | 48.6484 | 48.7669 | 48.8859 | 48.7669 | 48.3866 | 48.1202 | 47.8583 |
| 2025-01-22 | 27.34 | 20.95 | 48.29 | 1 | 48.1305 | 47.8914 | 47.6542 | 47.8914 | 48.3679 | 48.4858 | 48.6041 | 48.4858 | 48.1076 | 47.8428 | 47.5824 |
| 2025-01-23 | 27.09 | 21.59 | 48.68 | 1 | 48.5193 | 48.2782 | 48.0391 | 48.2782 | 48.7586 | 48.8774 | 48.9966 | 48.8774 | 48.4962 | 48.2292 | 47.9667 |
| 2025-01-24 | 27.78 | 21.66 | 49.44 | 1 | 49.2768 | 49.032 | 48.7891 | 49.032 | 49.5198 | 49.6404 | 49.7616 | 49.6404 | 49.2533 | 48.9821 | 48.7156 |
| 2025-01-25 | 28.37 | 20.14 | 48.51 | 1 | 48.3498 | 48.1096 | 47.8713 | 48.1096 | 48.5883 | 48.7067 | 48.8255 | 48.7067 | 48.3268 | 48.0608 | 47.7992 |
| 2025-01-26 | 28.48 | 20.35 | 48.83 | 1 | 48.6688 | 48.427 | 48.1871 | 48.427 | 48.9088 | 49.028 | 49.1476 | 49.028 | 48.6456 | 48.3778 | 48.1145 |
| 2025-01-27 | 28.21 | 21.18 | 49.39 | 1 | 49.2269 | 48.9824 | 48.7398 | 48.9824 | 49.4697 | 49.5902 | 49.7112 | 49.5902 | 49.2035 | 48.9326 | 48.6663 |
| 2025-01-28 | 30.04 | 18.97 | 49.01 | 1 | 48.8482 | 48.6055 | 48.3648 | 48.6055 | 49.0891 | 49.2087 | 49.3288 | 49.2087 | 48.8249 | 48.5561 | 48.2919 |
| 2025-01-29 | 28.22 | 19.92 | 48.14 | 1 | 47.981 | 47.7427 | 47.5062 | 47.7427 | 48.2177 | 48.3352 | 48.4531 | 48.3352 | 47.9582 | 47.6942 | 47.4346 |
| 2025-01-30 | 29.64 | 20.29 | 49.93 | 1 | 49.7651 | 49.5179 | 49.2727 | 49.5179 | 50.0106 | 50.1324 | 50.2547 | 50.1324 | 49.7414 | 49.4676 | 49.1984 |
| 2025-01-31 | 28.46 | 20.34 | 48.8 | 1 | 48.6389 | 48.3972 | 48.1575 | 48.3972 | 48.8788 | 48.9978 | 49.1174 | 48.9978 | 48.6157 | 48.3481 | 48.085 |
| 2025-02-01 | 27.98 | 20.54 | 48.52 | 2 | 48.3609 | 48.1225 | 47.8859 | 48.1225 | 48.5977 | 48.7153 | 48.8333 | 48.7153 | 48.3561 | 48.1132 | 47.874 |
| 2025-02-02 | 26.99 | 21.07 | 48.06 | 2 | 47.9025 | 47.6662 | 47.4319 | 47.6662 | 48.137 | 48.2534 | 48.3703 | 48.2534 | 47.8977 | 47.657 | 47.4201 |
| 2025-02-03 | 27.99 | 20.44 | 48.43 | 2 | 48.2712 | 48.0332 | 47.797 | 48.0332 | 48.5076 | 48.6249 | 48.7427 | 48.6249 | 48.2664 | 48.0239 | 47.7852 |
| 2025-02-04 | 28.33 | 21.43 | 49.76 | 2 | 49.5969 | 49.3523 | 49.1097 | 49.3523 | 49.8397 | 49.9603 | 50.0813 | 49.9603 | 49.5919 | 49.3428 | 49.0975 |
| 2025-02-05 | 29 | 20.91 | 49.91 | 2 | 49.7464 | 49.5011 | 49.2577 | 49.5011 | 49.99 | 50.1109 | 50.2323 | 50.1109 | 49.7414 | 49.4915 | 49.2455 |
| 2025-02-06 | 28.79 | 20.91 | 49.7 | 2 | 49.5371 | 49.2928 | 49.0504 | 49.2928 | 49.7796 | 49.9 | 50.0209 | 49.9 | 49.5321 | 49.2833 | 49.0383 |

… (328 more rows and more columns in the original file)

**Sheet: Electricity &amp; lime**

| Electricity, power-plant emissions, lime and residuals |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| How much each moves when one more or one less million gallons is pumped, then applied to the withdrawal change. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Electricity that moves with flow: regression on 36 months, kWh = a + b x flow + c x heating degree days |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Flow measure | b: kWh per MG | Std. error | c: kWh per HDD | a: fixed, kWh per month | R-squared | 2025 average, kWh per MG |   |   |   |   |   |
| Well pumps | Withdrawal | 481.023 | 7.7561 | 4.3317 | 7300.21 | 0.9967 | 485.758 |   |   |   |   |   |
| Treatment plant | Withdrawal | 77.7159 | 5.0307 | 107.983 | 229220 | 0.9799 | 247.024 |   |   |   |   |   |
| High-service pumps | Finished water | 747.263 | 12.0365 | -1.0283 | 55222.5 | 0.9968 | 779.823 |   |   |   |   |   |
| Booster stations | Finished water | 97.2086 | 3.579 | 11.8134 | 52175.5 | 0.9772 | 133.077 |   |   |   |   |   |
| Shops and offices | none | 0 |   |   |   |   |   |   |   |   |   |   |
| Degree days are in the equation because winter heating load runs opposite to summer pumping and would otherwise hide the flow effect, most of all at the treatment plant. |   |   |   |   |   |   |   |   |   |   |   |   |
| Shops and offices are set to zero: their summer rise is cooling, not water. Average kWh per MG would overstate the change (see "Sensitivity"). |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Lime and residuals per MG withdrawn, 36-month totals |   |   |   |   |   |   |   |   |   |   |   |   |
| Material |   | Tons per MG |   | Regression check: slope | Regression check: intercept |   |   |   |   |   |   |   |
| Quicklime, tons |   | 0.8441 |   | 0.8459 | -3.0844 |   |   |   |   |   |   |   |
| Lime residuals, dry tons |   | 1.8555 |   | 1.8009 | 91.4554 |   |   |   |   |   |   |   |
| Intercepts are small (neither differs from zero statistically), so lime and residuals are treated as fully proportional to water pumped. |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Change from today's rates, year |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Case | Withdrawal, MG | Finished water, MG | Well pumps, MWh | Treatment plant, MWh | High-service, MWh | Booster, MWh | Electricity total, MWh | At the power plant, MWh | CO2e, tons | NOx, lb | SO2, lb |
| 1 Across-the-board | Low | -123.868 | -120.965 | -59.5836 | -9.6265 | -90.3929 | -11.7589 | -171.362 | -180.002 | -145.802 | -154.802 | -169.202 |
| 1 Across-the-board | Central | -254.466 | -248.502 | -122.404 | -19.7761 | -185.696 | -24.1565 | -352.033 | -369.783 | -299.524 | -318.013 | -347.596 |
| 1 Across-the-board | High | -383.757 | -374.763 | -184.596 | -29.8241 | -280.047 | -36.4302 | -530.897 | -557.665 | -451.709 | -479.592 | -524.205 |
| 1 Across-the-board | 14% step test | -254.466 | -248.502 | -122.404 | -19.7761 | -185.696 | -24.1565 | -352.033 | -369.783 | -299.524 | -318.013 | -347.596 |
| 2 Base charge | Low | 61.093 | 59.6611 | 29.3871 | 4.7479 | 44.5826 | 5.7996 | 84.5172 | 88.7786 | 71.9106 | 76.3496 | 83.4518 |
| 2 Base charge | Central | 126.134 | 123.178 | 60.6734 | 9.8026 | 92.0462 | 11.9739 | 174.496 | 183.294 | 148.468 | 157.633 | 172.297 |
| 2 Base charge | High | 191.495 | 187.007 | 92.1135 | 14.8822 | 139.743 | 18.1787 | 264.918 | 278.275 | 225.403 | 239.316 | 261.578 |
| 2 Base charge | 14% step test | 126.134 | 123.178 | 60.6734 | 9.8026 | 92.0462 | 11.9739 | 174.496 | 183.294 | 148.468 | 157.633 | 172.297 |
| 3 Residential blocks | Low | -262.425 | -256.274 | -126.233 | -20.3946 | -191.504 | -24.9121 | -363.043 | -381.348 | -308.892 | -327.959 | -358.467 |
| 3 Residential blocks | Central | -458.201 | -447.462 | -220.405 | -35.6095 | -334.372 | -43.4971 | -633.884 | -665.844 | -539.334 | -572.626 | -625.894 |
| 3 Residential blocks | High | -642.613 | -627.552 | -309.112 | -49.9413 | -468.946 | -61.0034 | -889.003 | -933.826 | -756.399 | -803.091 | -877.797 |
| 3 Residential blocks | 14% step test | -252.093 | -246.184 | -121.262 | -19.5916 | -183.964 | -23.9312 | -348.75 | -366.334 | -296.73 | -315.047 | -344.354 |
| 4 Summer rate | Low | -188.13 | -183.721 | -90.495 | -14.6207 | -137.288 | -17.8593 | -260.263 | -273.385 | -221.442 | -235.112 | -256.982 |
| 4 Summer rate | Central | -342.922 | -334.885 | -164.953 | -26.6505 | -250.247 | -32.5536 | -474.404 | -498.324 | -403.642 | -428.558 | -468.424 |
| 4 Summer rate | High | -493.583 | -482.014 | -237.425 | -38.3592 | -360.192 | -46.8559 | -682.831 | -717.26 | -580.98 | -616.843 | -674.224 |
| 4 Summer rate | 14% step test | -233.605 | -228.13 | -112.369 | -18.1548 | -170.473 | -22.1761 | -323.173 | -339.467 | -274.969 | -291.942 | -319.099 |
| D. Lime and residuals, change from today's rates, year |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Case | Withdrawal, MG | Quicklime, tons | CO2e from making the lime, tons | Lime residuals, dry tons |   |   |   |   |   |   |   |
| 1 Across-the-board | Low | -123.868 | -104.552 | -125.462 | -229.838 |   |   |   |   |   |   |   |
| 1 Across-the-board | Central | -254.466 | -214.784 | -257.74 | -472.163 |   |   |   |   |   |   |   |
| 1 Across-the-board | High | -383.757 | -323.913 | -388.696 | -712.064 |   |   |   |   |   |   |   |
| 1 Across-the-board | 14% step test | -254.466 | -214.784 | -257.74 | -472.163 |   |   |   |   |   |   |   |
| 2 Base charge | Low | 61.093 | 51.566 | 61.8791 | 113.358 |   |   |   |   |   |   |   |
| 2 Base charge | Central | 126.134 | 106.464 | 127.757 | 234.042 |   |   |   |   |   |   |   |
| 2 Base charge | High | 191.495 | 161.633 | 193.959 | 355.32 |   |   |   |   |   |   |   |
| 2 Base charge | 14% step test | 126.134 | 106.464 | 127.757 | 234.042 |   |   |   |   |   |   |   |
| 3 Residential blocks | Low | -262.425 | -221.501 | -265.802 | -486.93 |   |   |   |   |   |   |   |
| 3 Residential blocks | Central | -458.201 | -386.748 | -464.097 | -850.194 |   |   |   |   |   |   |   |
| 3 Residential blocks | High | -642.613 | -542.402 | -650.882 | -1192.37 |   |   |   |   |   |   |   |
| 3 Residential blocks | 14% step test | -252.093 | -212.78 | -255.337 | -467.759 |   |   |   |   |   |   |   |
| 4 Summer rate | Low | -188.13 | -158.793 | -190.551 | -349.077 |   |   |   |   |   |   |   |
| 4 Summer rate | Central | -342.922 | -289.445 | -347.334 | -636.293 |   |   |   |   |   |   |   |
| 4 Summer rate | High | -493.583 | -416.612 | -499.934 | -915.845 |   |   |   |   |   |   |   |
| 4 Summer rate | 14% step test | -233.605 | -197.175 | -236.611 | -433.454 |   |   |   |   |   |   |   |

**Sheet: Operations**

| Monthly operating record, 2023-2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| operations\_record\_2023-2025.xlsx (G. Payne), as received. Columns P-R repeat withdrawal, heating degree days and finished water side by side for the regressions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Eastbank Wellfield, MG | Stillwater Wellfield, MG | Total withdrawal, MG | Finished water to system, MG | Heating degree days (Dayton airport) | Well pumps, kWh | Treatment plant, kWh | High-service pumps, kWh | Booster stations, kWh | Shops and offices, kWh | Quicklime, tons | Lime residuals, dry tons | Withdrawal, MG | HDD |
| 2023-01-01 | 31 | 865.7 | 656.7 | 1522.4 | 1488.6 | 1119 | 751300 | 477600 | 1160200 | 210900 | 145000 | 1268 | 2872 | 1522.4 | 1119 |
| 2023-02-01 | 28 | 811.8 | 586.3 | 1398.1 | 1363.8 | 873 | 690400 | 427400 | 1082300 | 196000 | 134800 | 1133 | 2459 | 1398.1 | 873 |
| 2023-03-01 | 31 | 890.5 | 638.5 | 1529 | 1495.9 | 686 | 749800 | 414700 | 1189700 | 204000 | 126900 | 1339 | 3057 | 1529 | 686 |
| 2023-04-01 | 30 | 847.8 | 615.5 | 1463.3 | 1425.7 | 399 | 711900 | 388400 | 1121300 | 193700 | 107600 | 1231 | 2643 | 1463.3 | 399 |
| 2023-05-01 | 31 | 991 | 725.8 | 1716.8 | 1675.1 | 175 | 846400 | 386300 | 1311700 | 220800 | 101100 | 1459 | 3022 | 1716.8 | 175 |
| 2023-06-01 | 30 | 1157.2 | 835.5 | 1992.7 | 1946.2 | 18 | 957200 | 383300 | 1495700 | 243300 | 103600 | 1749 | 3969 | 1992.7 | 18 |
| 2023-07-01 | 31 | 1294 | 912.4 | 2206.4 | 2155.9 | 1 | 1067200 | 400300 | 1679600 | 257900 | 108900 | 1824 | 4010 | 2206.4 | 1 |
| 2023-08-01 | 31 | 1182.6 | 840.4 | 2023 | 1973.6 | 4 | 986600 | 389700 | 1518800 | 243600 | 109700 | 1710 | 3755 | 2023 | 4 |
| 2023-09-01 | 30 | 1140.3 | 814 | 1954.3 | 1906.6 | 85 | 939900 | 388400 | 1492200 | 241000 | 101800 | 1629 | 3468 | 1954.3 | 85 |
| 2023-10-01 | 31 | 951.4 | 656.4 | 1607.8 | 1570.3 | 333 | 791600 | 386100 | 1210900 | 203000 | 106600 | 1361 | 2926 | 1607.8 | 333 |
| 2023-11-01 | 30 | 826.9 | 621 | 1447.9 | 1414.9 | 724 | 718800 | 416800 | 1134400 | 196000 | 126000 | 1222 | 2667 | 1447.9 | 724 |
| 2023-12-01 | 31 | 890.3 | 651 | 1541.3 | 1506.2 | 899 | 756700 | 451900 | 1188300 | 207900 | 132800 | 1326 | 2991 | 1541.3 | 899 |
| 2024-01-01 | 31 | 887 | 634.7 | 1521.7 | 1487 | 1182 | 742900 | 480400 | 1163100 | 214000 | 151100 | 1312 | 2891 | 1521.7 | 1182 |
| 2024-02-01 | 29 | 833.3 | 606.3 | 1439.6 | 1403.3 | 876 | 700000 | 432400 | 1089300 | 199800 | 134700 | 1203 | 2704 | 1439.6 | 876 |
| 2024-03-01 | 31 | 877.5 | 636.4 | 1513.9 | 1478.9 | 676 | 733600 | 426300 | 1142600 | 206300 | 123800 | 1245 | 2775 | 1513.9 | 676 |
| 2024-04-01 | 30 | 839.1 | 615.6 | 1454.7 | 1419.9 | 439 | 712500 | 394400 | 1129200 | 190900 | 111300 | 1239 | 2765 | 1454.7 | 439 |
| 2024-05-01 | 31 | 899.6 | 643.8 | 1543.4 | 1507.6 | 190 | 739000 | 367300 | 1182500 | 197900 | 103700 | 1276 | 2805 | 1543.4 | 190 |
| 2024-06-01 | 30 | 1124.1 | 840.7 | 1964.8 | 1917.1 | 17 | 961800 | 383200 | 1506700 | 237700 | 103000 | 1626 | 3536 | 1964.8 | 17 |
| 2024-07-01 | 31 | 1267 | 877.1 | 2144.1 | 2094 | 1 | 1032000 | 389300 | 1615100 | 256000 | 112700 | 1806 | 3970 | 2144.1 | 1 |
| 2024-08-01 | 31 | 1217.7 | 844.3 | 2062 | 2013.2 | 4 | 996000 | 393500 | 1569400 | 244200 | 105500 | 1721 | 3601 | 2062 | 4 |
| 2024-09-01 | 30 | 1032.4 | 733.1 | 1765.5 | 1725.1 | 77 | 855500 | 370700 | 1335200 | 225200 | 97500 | 1478 | 3412 | 1765.5 | 77 |
| 2024-10-01 | 31 | 928.8 | 666.5 | 1595.3 | 1556.2 | 372 | 775400 | 390100 | 1211600 | 209100 | 103900 | 1366 | 3033 | 1595.3 | 372 |
| 2024-11-01 | 30 | 839.8 | 615.6 | 1455.4 | 1421.4 | 695 | 701100 | 421800 | 1114800 | 203300 | 119800 | 1229 | 2607 | 1455.4 | 695 |
| 2024-12-01 | 31 | 878.3 | 646.6 | 1524.9 | 1490.3 | 1011 | 750500 | 452400 | 1164300 | 209000 | 143200 | 1293 | 2895 | 1524.9 | 1011 |
| 2025-01-01 | 31 | 878.3 | 636.7 | 1515 | 1480.2 | 1305 | 733500 | 484700 | 1151500 | 206200 | 154100 | 1253 | 2769 | 1515 | 1305 |
| 2025-02-01 | 28 | 798 | 577.3 | 1375.3 | 1341.6 | 963 | 664600 | 438300 | 1062000 | 189500 | 135200 | 1152 | 2638 | 1375.3 | 963 |
| 2025-03-01 | 31 | 866 | 629.6 | 1495.6 | 1459.5 | 784 | 719600 | 425900 | 1156700 | 205500 | 129300 | 1296 | 2962 | 1495.6 | 784 |
| 2025-04-01 | 30 | 836.9 | 601.8 | 1438.7 | 1404.7 | 434 | 701200 | 392500 | 1097100 | 193700 | 107100 | 1220 | 2708 | 1438.7 | 434 |
| 2025-05-01 | 31 | 957.7 | 701.1 | 1658.8 | 1621.4 | 171 | 806700 | 381800 | 1255100 | 214500 | 100400 | 1397 | 2853 | 1658.8 | 171 |
| 2025-06-01 | 30 | 1095.1 | 800.1 | 1895.2 | 1851.6 | 17 | 922000 | 375700 | 1437200 | 229600 | 103200 | 1653 | 3568 | 1895.2 | 17 |
| 2025-07-01 | 31 | 1213.9 | 879.9 | 2093.8 | 2042 | 1 | 1026900 | 393900 | 1570200 | 252500 | 111300 | 1797 | 4077 | 2093.8 | 1 |
| 2025-08-01 | 31 | 1191.2 | 865.8 | 2057 | 2005.9 | 4 | 992200 | 390100 | 1556000 | 252200 | 105000 | 1740 | 3731 | 2057 | 4 |
| 2025-09-01 | 30 | 1057.9 | 761.7 | 1819.6 | 1777.9 | 78 | 877400 | 386700 | 1383700 | 222100 | 101600 | 1501 | 3378 | 1819.6 | 78 |
| 2025-10-01 | 31 | 920 | 663.8 | 1583.8 | 1547.4 | 364 | 766200 | 389300 | 1211500 | 206500 | 105300 | 1315 | 2842 | 1583.8 | 364 |
| 2025-11-01 | 30 | 830.8 | 599.3 | 1430.1 | 1394.2 | 676 | 699700 | 407000 | 1095500 | 201200 | 123900 | 1216 | 2672 | 1430.1 | 676 |
| 2025-12-01 | 31 | 881.2 | 633.7 | 1514.9 | 1476.6 | 900 | 745800 | 444400 | 1154400 | 208600 | 137900 | 1283 | 2793 | 1514.9 | 900 |
| 2025 total | 365 | 11527 | 8350.8 | 19877.8 | 19403 | 5697 | 9655800 | 4910300 | 15130900 | 2582100 | 1414300 | 16823 | 36991 |   |   |
| 3-year total | 1096 | 35001.1 | 25265 | 60266.1 | 58839.8 | 16553 | 29323900 | 14723000 | 45939800 | 7793600 | 4229300 | 50868 | 111824 |   |   |
| 2025 water audit, MG (annual audit filed March 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finished water to system |   |   |   |   | 19403 | High-service discharge meters |   |   |   |   |   |   |   |   |   |
| Billed, retail and wholesale |   |   |   |   | 16741.8 | Billing system |   |   |   |   |   |   |   |   |   |
| Unbilled authorized use |   |   |   |   | 158 | Hydrant flushing, fire service, main disinfection |   |   |   |   |   |   |   |   |   |
| Apparent losses |   |   |   |   | 312 | Meter under-registration and billing error, estimated |   |   |   |   |   |   |   |   |   |
| Real losses |   |   |   |   | 2191.2 | Background leakage, main and service breaks, by difference |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sensitivity**

| Sensitivity: how much the central results move if a judgment changes |   |   |   |   |   |
|---|---|---|---|---|---|
| Central elasticities throughout. Each block changes one thing. |   |   |   |   |   |
| 1. Response limited to the largest rate step customers here have seen (14%) |   |   |   |   |   |
| Measure | Today's rates | 1 Across-the-board | 2 Base charge | 3 Residential blocks | 4 Summer rate |
| Withdrawal, year, MG: main estimate |   | -254.466 | 126.134 | -458.201 | -342.922 |
| Withdrawal, year, MG: response stops at a 14% step |   | -254.466 | 126.134 | -252.093 | -233.605 |
| Withdrawal, June-September, MG: main estimate |   | -152.906 | 76.2408 | -338.648 | -342.922 |
| Withdrawal, June-September, MG: response stops at a 14% step |   | -152.906 | 76.2408 | -165.179 | -233.605 |
| Trigger days: main estimate | 29 | 18 | 37 | 6 | 7 |
| Trigger days: response stops at a 14% step | 29 | 18 | 37 | 17 | 15 |
| If response stopped at 14%, Options 3 and 4 would lose most of their edge over Option 1. Option 3 raises the upper blocks 33% and 78%; Option 4 raises summer rates about 21%. This test treats any step above 14% as if it were 14%. Options 1 and 2 are inside the record. |   |   |   |   |   |
| 2. A slightly wetter or drier year than 2025: every day's pumping 2% lower or 2% higher |   |   |   |   |   |
| Measure | Today's rates | 1 Across-the-board | 2 Base charge | 3 Residential blocks | 4 Summer rate |
| Trigger days: 2% lower | 18 | 10 | 20 | 3 | 3 |
| Trigger days: main estimate | 29 | 18 | 37 | 6 | 7 |
| Trigger days: 2% higher | 45 | 29 | 50 | 15 | 15 |
| Trigger days depend heavily on the weather. The record runs from 17 (2021) to 45 (2023). |   |   |   |   |   |
| 3. Electricity per MG: average in place of the part that moves with flow |   |   |   |   |   |
| Measure | Today's rates | 1 Across-the-board | 2 Base charge | 3 Residential blocks | 4 Summer rate |
| Electricity, MWh: main estimate |   | -352.033 | 174.496 | -633.884 | -474.404 |
| Electricity, MWh: 2025 average (shops and offices left out) |   | -413.221 | 204.826 | -744.062 | -556.863 |
| The average counts heating, lighting and fixed schedules that do not change with water use. |   |   |   |   |   |
| 4. Grid-average emission rate in place of non-baseload |   |   |   |   |   |
| Measure | Today's rates | 1 Across-the-board | 2 Base charge | 3 Residential blocks | 4 Summer rate |
| CO2e, tons: main estimate |   | -299.524 | 148.468 | -539.334 | -403.642 |
| CO2e, tons: grid average |   | -173.798 | 86.1483 | -312.947 | -234.212 |
| SO-EF-2026 assigns the grid average to the yearly inventory and the non-baseload rate to choices like this one. |   |   |   |   |   |
| 5. Meter under-registration moves with customer use instead of staying fixed |   |   |   |   |   |
| Measure | Today's rates | 1 Across-the-board | 2 Base charge | 3 Residential blocks | 4 Summer rate |
| Withdrawal, year, MG: main estimate |   | -254.466 | 126.134 | -458.201 | -342.922 |
| Withdrawal, year, MG: apparent losses in proportion to billed use |   | -256.868 | 127.324 | -462.525 | -346.158 |
| The operating notes settle leakage but not under-registration. The difference is about 2% of the change. |   |   |   |   |   |

… (1 more sheets in the original file: Checks)

## rate\_options\_one\_page\_comparison.docx

[Open the file](output/rate_options_one_page_comparison.docx) · Word document, 38 KB

#### Four rate options: what each means for the aquifer and the air

Rates and Resources Committee, April 23, 2026 \| Great Miami Basin Water Authority, Resource Planning

All four options are built to raise the same money, before counting any change in water use. They differ in how much water customers are likely to use. The table shows the expected change in 2027, the first full year, compared with staying on today’s rates.

[TABLE]

Bold is our best estimate. The figures under it are the low and high, depending on how strongly customers respond to the new rates. All are rounded. Power-plant emissions are estimated only as changes, with no 2025 amount.

##### What to know when reading the table

- **Trigger days** are days when pumping tops 68 million gallons and the southern Eastbank wells must run. That can draw an old solvent plume toward the wells. Weather matters too: the past five years ranged from 17 to 45.

- **Option 2 is the only one that raises pumping,** because each unit of water would cost a little less than today.

- **Options 3 and 4 are too close to call on summer pumping and trigger days.** Option 3 also lowers use in the other months; Option 4 does not.

- **Options 3 and 4 are also less certain.** Our customers have never had block or seasonal rates, and no rate step since 2014 has topped 14%. If their response stopped at that level, trigger days would be 18 under Option 1, 17 under Option 3 and 15 under Option 4.

Basis: 2025 use, pumping and weather stand in for 2027 on today’s rates, with no growth. Wholesale customers are on separate contracts and are not affected. Revenue and bill impacts are covered separately by Finance.
