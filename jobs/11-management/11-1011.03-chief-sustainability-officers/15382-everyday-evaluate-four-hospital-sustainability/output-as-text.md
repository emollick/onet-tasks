# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Sustainability\_Program\_Evaluation\_2025.xlsx

[Open the file](output/Sustainability_Program_Evaluation_2025.xlsx) · Excel workbook, 139 KB

**Sheet: Guide**

| 2025 sustainability programs: year-end evaluation |   |
|---|---|
| Workbook behind the memo to the Operations Council, February 23, 2026. Rough River Regional Health. |   |
| To trace a number in the memo |   |
| 1. Find it on the Memo numbers tab. They are in memo order. |   |
| 2. Click the link in column F to go to the calculation. |   |
| 3. The calculation reads from the src tabs, which are the files as received, on the same rows. |   |
| Tabs |   |
| Memo numbers | Every calculated number in the memo, live, with a link |
| Scorecard | Targets, dollars and hospitals on one page |
| SUS-01 to SUS-04 | One calculation tab for each program. SUS-04 Lines holds the 72 device rows |
| 2026 outlook | Estimates for next year, with the judgments in yellow |
| Cost by program | Ledger totals by code and account |
| Plan inputs | Targets, budgets and gas factors from the approved plan |
| Checks | Ties to file totals and to the plan baselines |
| src ... | Source data as received |
| Colors |   |
| Blue on yellow | Typed in: plan values and judgments |
| Blue | Source data |
| Black | Formula |
| Choices the plan leaves open |   |
| Energy regression | One straight line per fuel on 12 monthly totals in 2023. Adding days in the month changes the results by about 0.1 point. |
| Contract price | The price in effect on the first day of the quarter. The only change in 2025 was the pulse oximeter sensor on July 1. |
| Hospital split, SUS-02 | Each hospital is measured against its own 2024 rate, using the system cost per pound. The three add to within 41 lb of the system figure. |
| Patient volume | SUS-02 and SUS-03 are per patient day and per case, so volume is taken out. SUS-01 is adjusted for weather only, as the plan says. SUS-04 has no baseline; savings rise and fall with units used. |
| Capital | The \$412,000 spent in 2024 is not charged to the 2025 result. Payback is shown on the SUS-01 tab. |
| Estimates | The cost of the AHU override, the on-time manifold case and the whole 2026 outlook tab are estimates. Everything else is counted from the files. |
| Checks failing | 0 |

**Sheet: Memo numbers**

| Memo numbers |   |   |   |   |   |
|---|---|---|---|---|---|
| Every calculated number in the memo, in the order it appears. Column D is live. Click column F to go to the calculation. |   |   |   |   |   |
| # | Memo section | What it is | Live value | As printed | Calculated at |
| 1 | Opening | Total saved | 315341 | \$315,000 | Scorecard F24 |
| 2 | Opening | Total program cost | 108084 | \$108,000 | Scorecard D24 |
| 3 | Opening | Total net saving | 207258 | \$207,000 | Scorecard G24 |
| 4 | Results table | SUS-01 cost | 38995 | \$38,995 | Scorecard D20 |
| 5 | Results table | SUS-01 saved | 112529 | \$112,529 | Scorecard F20 |
| 6 | Results table | SUS-01 net saving | 73533.5 | \$73,534 | Scorecard G20 |
| 7 | Results table | SUS-02 cost | 29540.5 | \$29,541 | Scorecard D21 |
| 8 | Results table | SUS-02 saved | 23939.5 | \$23,940 | Scorecard F21 |
| 9 | Results table | SUS-02 net saving | -5600.98 | -\$5,601 | Scorecard G21 |
| 10 | Results table | SUS-03 cost | 13710 | \$13,710 | Scorecard D22 |
| 11 | Results table | SUS-03 saved | 15434.3 | \$15,434 | Scorecard F22 |
| 12 | Results table | SUS-03 net saving | 1724.29 | \$1,724 | Scorecard G22 |
| 13 | Results table | SUS-04 cost | 25838 | \$25,838 | Scorecard D23 |
| 14 | Results table | SUS-04 saved | 163439 | \$163,439 | Scorecard F23 |
| 15 | Results table | SUS-04 net saving | 137601 | \$137,601 | Scorecard G23 |
| 16 | Results table | Electricity below adjusted 2023 | 0.0977 | 9.8% | SUS-01 Energy B31 |
| 17 | Results table | Gas below adjusted 2023 | 0.0663 | 6.6% | SUS-01 Energy C31 |
| 18 | Results table | RMW share, system, full year | 0.1001 | 10.0% | SUS-02 Red bag D31 |
| 19 | Results table | RMW lb per patient day, reduction | 0.2825 | 28% | SUS-02 Red bag D32 |
| 20 | Results table | kg CO2e per case, change (both hospitals) | -0.3742 | 37% | SUS-03 Gases G35 |
| 21 | Results table | Reprocessed share | 0.66 | 66% | SUS-04 Devices B10 |
| 22 | Results table | 2026 net, SUS-01 low | 72403.3 | \$72,000 | 2026 outlook B9 |
| 23 | Results table | 2026 net, SUS-01 high | 83539.6 | \$84,000 | 2026 outlook C9 |
| 24 | Results table | 2026 net, SUS-02 | 24302.5 | \$24,000 | 2026 outlook E24 |
| 25 | Results table | 2026 net, SUS-03 | 22540.1 | \$23,000 | 2026 outlook D37 |
| 26 | Results table | 2026 net, SUS-04 | 142090 | \$142,000 | 2026 outlook B45 |
| 27 | SUS-01 | Metered electricity, change since 2023 | -0.0414 | 4.1% | SUS-01 Energy B42 |
| 28 | SUS-01 | Metered gas, change since 2023 | -0.0096 | 1.0% | SUS-01 Energy C42 |
| 29 | SUS-01 | Cooling degree days, change | 0.2 | 20% | SUS-01 Energy B43 |
| 30 | SUS-01 | Heating degree days, change | 0.1302 | 13% | SUS-01 Energy C43 |
| 31 | SUS-01 | Standard error of the electricity saving (margin over target is 0.8 point) | 0.0096 | narrow | SUS-01 Energy B73 |
| 32 | SUS-01 | Gas saving, January to April | 0.1342 | 13.4% | SUS-01 Energy N26 |
| 33 | SUS-01 | Gas saving, May to December | 0.0101 | 1.0% | SUS-01 Energy N27 |
| 34 | SUS-01 | Gas lost to override, low | 12911.4 | \$13,000 | SUS-01 Energy C64 |
| 35 | SUS-01 | Gas lost to override, high | 22170.6 | \$22,000 | SUS-01 Energy B64 |
| 36 | SUS-01 | Gas lost in December, low | 6082.28 | \$6,000 | SUS-01 Energy B67 |
| 37 | SUS-01 | Gas lost in December, high | 7020.81 | \$7,000 | SUS-01 Energy C67 |
| 38 | SUS-01 | 2024 capital | 412000 | \$412,000 | SUS-01 Energy D53 |
| 39 | Hospital table | RMW share, Leitchfield, 2024 | 0.1406 | 14.1% | SUS-02 Red bag B25 |
| 40 | Hospital table | RMW share, Leitchfield, Q2 2025 | 0.0856 | 8.6% | SUS-02 Red bag D25 |
| 41 | Hospital table | RMW share, Leitchfield, Q4 2025 | 0.0799 | 8.0% | SUS-02 Red bag F25 |
| 42 | Hospital table | RMW share, Hardinsburg, 2024 | 0.1267 | 12.7% | SUS-02 Red bag B26 |
| 43 | Hospital table | RMW share, Hardinsburg, Q2 2025 | 0.1265 | 12.7% | SUS-02 Red bag D26 |
| 44 | Hospital table | RMW share, Hardinsburg, Q4 2025 | 0.1234 | 12.3% | SUS-02 Red bag F26 |
| 45 | Hospital table | RMW share, Morgantown, 2024 | 0.153 | 15.3% | SUS-02 Red bag B27 |
| 46 | Hospital table | RMW share, Morgantown, Q2 2025 | 0.0937 | 9.4% | SUS-02 Red bag D27 |
| 47 | Hospital table | RMW share, Morgantown, Q4 2025 | 0.1513 | 15.1% | SUS-02 Red bag F27 |
| 48 | Hospital table | Avoided red bag cost, Leitchfield | 22137.3 | \$22,137 | SUS-02 Red bag B58 |
| 49 | Hospital table | Avoided red bag cost, Hardinsburg | 115.401 | \$115 | SUS-02 Red bag C58 |
| 50 | Hospital table | Avoided red bag cost, Morgantown | 1668.69 | \$1,669 | SUS-02 Red bag D58 |
| 51 | Hospital table | Anesthetic purchase cost saved, Leitchfield | 15110 | \$15,110 | SUS-03 Gases C42 |
| 52 | Hospital table | Anesthetic purchase cost saved, Hardinsburg | 540.258 | \$540 | SUS-03 Gases D42 |
| 53 | Hospital table | kg CO2e per case, Leitchfield, 2024 | 128.947 | 129 | SUS-03 Gases B34 |
| 54 | Hospital table | kg CO2e per case, Leitchfield, 2025 | 87.3579 | 87 | SUS-03 Gases C34 |
| 55 | Hospital table | Change, Leitchfield | -0.3225 | 32% | SUS-03 Gases C35 |
| 56 | Hospital table | kg CO2e per case, Hardinsburg, 2024 | 185.609 | 186 | SUS-03 Gases D34 |
| 57 | Hospital table | kg CO2e per case, Hardinsburg, 2025 | 49.4609 | 49 | SUS-03 Gases E34 |

… (54 more rows in the original file)

**Sheet: Scorecard**

| Scorecard |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 2025 results by program. All cells are links. |   |   |   |   |   |   |
| A. Targets |   |   |   |   |   |   |
| Program | Measure | 2025 result | Target | Met? |   |   |
| SUS-01 Building energy | Electricity below weather-adjusted 2023 | 0.0977 | 0.09 | Met |   |   |
|   | Gas below weather-adjusted 2023 | 0.0663 | 0.1 | Missed |   |   |
| SUS-02 Red bag waste | RMW share, system, full year (at most) | 0.1001 | 0.11 | Met |   |   |
|   | RMW lb per patient day, reduction | 0.2825 | 0.25 | Met |   |   |
|   | RMW share Q4, Leitchfield (at most) | 0.0799 | 0.11 | Met |   |   |
|   | RMW share Q4, Hardinsburg (at most) | 0.1234 | 0.11 | Missed |   |   |
|   | RMW share Q4, Morgantown (at most) | 0.1513 | 0.11 | Missed |   |   |
| SUS-03 Anesthetic gases | kg CO2e per case, reduction, both hospitals | 0.3742 | 0.6 | Missed |   |   |
| SUS-04 Device reprocessing | Net saving after program cost | 137601 | 150000 | Missed |   |   |
|   | Reprocessed share of units bought | 0.66 | 0.5 | Met |   |   |
| B. Dollars |   |   |   |   |   |   |
| Program | Recommendation | Budget | Cost |   | Saved | Net saving |
| SUS-01 Building energy | Fix | 42000 | 38995 |   | 112529 | 73533.5 |
| SUS-02 Red bag waste | Fix | 36000 | 29540.5 |   | 23939.5 | -5600.98 |
| SUS-03 Anesthetic gases | Keep | 15000 | 13710 |   | 15434.3 | 1724.29 |
| SUS-04 Device reprocessing | Fix | 30000 | 25838 |   | 163439 | 137601 |
| Total |   | 123000 | 108084 |   | 315341 | 207258 |
| C. By hospital |   |   |   |   |   |   |
| Program | Measure | Leitchfield | Hardinsburg | Morgantown |   |   |
| SUS-02 | RMW share, 2024 | 0.1406 | 0.1267 | 0.153 |   |   |
| SUS-02 | RMW share, best quarter of 2025 | 0.0799 | 0.1234 | 0.0937 |   |   |
| SUS-02 | RMW share, Q4 2025 | 0.0799 | 0.1234 | 0.1513 |   |   |
| SUS-02 | Avoided red bag cost | 22137.3 | 115.401 | 1668.69 |   |   |
| SUS-03 | kg CO2e per case, 2024 | 128.947 | 185.609 | No ORs |   |   |
| SUS-03 | kg CO2e per case, 2025 | 87.3579 | 49.4609 | No ORs |   |   |
| SUS-03 | Change | -0.3225 | -0.7335 | No ORs |   |   |
| SUS-04 | Saved before program cost | 146464 | 12491.2 | 4483.4 |   |   |
| SUS-04 | Reprocessed share | 0.6573 | 0.6801 | 0.6653 |   |   |
| SUS-01 is at Leitchfield only. |   |   |   |   |   |   |

**Sheet: SUS-01 Energy**

| SUS-01  Building energy tune-up, Leitchfield |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023 use is regressed on degree days, then applied to 2025 degree days. The Infusion Center submeter is taken out. 2024 is not used. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. 2023 regression, 12 months |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Electricity, kWh on CDD | Gas, Mcf on HDD |   |   |   |   |   |   |   |   |   |   |
| Use per degree day (slope) | 1512.16 | 4.5458 |   |   |   |   |   |   |   |   |   |   |
| Base use per month (intercept) | 607179 | 1696.85 |   |   |   |   |   |   |   |   |   |   |
| R squared | 0.9924 | 0.9979 |   |   |   |   |   |   |   |   |   |   |
| Standard error, one month | 18816.1 | 67.5842 |   |   |   |   |   |   |   |   |   |   |
| B. 2025 month by month |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | CDD | Main meter kWh | Infusion kWh | Hospital kWh | Adjusted 2023 kWh | Saved kWh | Saved % | HDD | Mcf | Adjusted 2023 Mcf | Saved Mcf | Saved % |
| 2025-01-01 | 0 | 553920 | 0 | 553920 | 607179 | 53259.3 | 0.0877 | 1063 | 5707.2 | 6529.04 | 821.838 | 0.1259 |
| 2025-02-01 | 0 | 498200 | 0 | 498200 | 607179 | 108979 | 0.1795 | 761 | 4381.8 | 5156.21 | 774.406 | 0.1502 |
| 2025-03-01 | 11 | 565920 | 0 | 565920 | 623813 | 57893 | 0.0928 | 472 | 3369 | 3842.47 | 473.469 | 0.1232 |
| 2025-04-01 | 41 | 588640 | 0 | 588640 | 669178 | 80537.8 | 0.1204 | 241 | 2404.4 | 2792.39 | 387.989 | 0.1389 |
| 2025-05-01 | 109 | 707800 | 0 | 707800 | 772005 | 64204.5 | 0.0832 | 108 | 2177.7 | 2187.8 | 10.097 | 0.0046 |
| 2025-06-01 | 322 | 986720 | 0 | 986720 | 1,094,094.17 | 107374 | 0.0981 | 2 | 1613.6 | 1705.94 | 92.342 | 0.0541 |
| 2025-07-01 | 431 | 1169520 | 24180 | 1145340 | 1,258,919.39 | 113579 | 0.0902 | 0 | 1683.2 | 1696.85 | 13.6504 | 0.008 |
| 2025-08-01 | 366 | 1090800 | 29640 | 1061160 | 1,160,629.12 | 99469.1 | 0.0857 | 3 | 1739.3 | 1710.49 | -28.8122 | -0.0168 |
| 2025-09-01 | 228 | 882840 | 27310 | 855530 | 951951 | 96421.3 | 0.1013 | 24 | 1749.8 | 1805.95 | 56.1497 | 0.0311 |
| 2025-10-01 | 72 | 686320 | 23890 | 662430 | 716055 | 53624.7 | 0.0749 | 252 | 2859.4 | 2842.39 | -17.0074 | -0.006 |
| 2025-11-01 | 4 | 575120 | 25460 | 549660 | 613228 | 63567.9 | 0.1037 | 533 | 4082.3 | 4119.76 | 37.463 | 0.0091 |
| 2025-12-01 | 0 | 591760 | 31220 | 560540 | 607179 | 46639.3 | 0.0768 | 958 | 5992.9 | 6051.73 | 58.8289 | 0.0097 |
| 2025 total | 1584 | 8897560 | 161700 | 8735860 | 9,681,409.72 | 945550 | 0.0977 | 4417 | 37760.6 | 40441 | 2680.41 | 0.0663 |
| January to April, before the override | 52 | 2206680 | 0 | 2206680 | 2,507,349.36 | 300669 | 0.1199 | 2537 | 15862.4 | 18320.1 | 2457.7 | 0.1342 |
| May to December, AHU-3 to 6 in hand | 1532 | 6690880 | 161700 | 6529180 | 7,174,060.36 | 644880 | 0.0899 | 1880 | 21898.2 | 22120.9 | 222.712 | 0.0101 |
| C. Result against target |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Electricity | Natural gas |   |   |   |   |   |   |   |   |   |   |
| Below adjusted 2023 | 0.0977 | 0.0663 |   |   |   |   |   |   |   |   |   |   |
| Target | 0.09 | 0.1 |   |   |   |   |   |   |   |   |   |   |
| Met? | Met | Missed |   |   |   |   |   |   |   |   |   |   |
| D. What moved the meter, 2023 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Electricity, kWh | Natural gas, Mcf |   |   |   |   |   |   |   |   |   |   |
| 2023 metered use | 9282200 | 38127.2 |   |   |   |   |   |   |   |   |   |   |
| Weather | 399210 | 2313.81 |   |   |   |   |   |   |   |   |   |   |
| Infusion Center (opened July 7) | 161700 | 0 |   |   |   |   |   |   |   |   |   |   |
| Tune-up measures (net saving) | -945550 | -2680.41 |   |   |   |   |   |   |   |   |   |   |
| 2025 metered use | 8897560 | 37760.6 |   |   |   |   |   |   |   |   |   |   |
| Change in metered use, % | -0.0414 | -0.0096 |   |   |   |   |   |   |   |   |   |   |
| Change in degree days, % | 0.2 | 0.1302 |   |   |   |   |   |   |   |   |   |   |
| The plan adjusts for weather only. There are no 2023 patient days in the files. Leitchfield patient days rose from 2024 to 2025, so any volume effect would make the saving slightly understated. |   |   |   |   |   |   |   |   |   |   |   |   |
| E. Dollars |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Electricity | Natural gas | Total |   |   |   |   |   |   |   |   |   |
| 2025 billed \$ | 855162 | 304995 | 1,160,156.89 |   |   |   |   |   |   |   |   |   |
| 2025 average billed cost per unit | 0.0961 | 8.0771 |   |   |   |   |   |   |   |   |   |   |
| Saved, \$ | 90878.6 | 21649.9 | 112529 |   |   |   |   |   |   |   |   |   |
| Program cost (ledger) |   |   | 38995 |   |   |   |   |   |   |   |   |   |
| Net saving after program cost |   |   | 73533.5 |   |   |   |   |   |   |   |   |   |
| 2024 capital project (plan, page 1) |   |   | 412000 |   |   |   |   |   |   |   |   |   |
| Years to recover the capital at the 2025 net saving |   |   | 5.6029 |   |   |   |   |   |   |   |   |   |
| The saving comes from the 2024 capital project. The 2025 program pays to hold it. The \$412,000 is not charged against the 2025 net. |   |   |   |   |   |   |   |   |   |   |   |   |
| F. Gas lost to the AHU override, May to December (estimate) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Saving follows gas use | Saving follows heating degree days |   |   |   |   |   |   |   |   |   |   |
| January to April saving rate | 0.1342 | 0.9687 |   |   |   |   |   |   |   |   |   |   |
| May to December basis (Mcf or HDD) | 22120.9 | 1880 |   |   |   |   |   |   |   |   |   |   |
| Saving if the rate had held, Mcf | 2967.59 | 1821.24 |   |   |   |   |   |   |   |   |   |   |
| Actual saving, Mcf | 222.712 | 222.712 |   |   |   |   |   |   |   |   |   |   |
| Lost, Mcf | 2744.88 | 1598.53 |   |   |   |   |   |   |   |   |   |   |
| Lost, \$ | 22170.6 | 12911.4 |   |   |   |   |   |   |   |   |   |   |
| Full-year gas saving if the rate had held | 0.1342 | 0.1058 |   |   |   |   |   |   |   |   |   |   |
| Two ways of carrying the January to April rate forward give the range in the memo. Both clear the 10% target. Electricity is not estimated: in kWh the monthly saving did not clearly fall after April. |   |   |   |   |   |   |   |   |   |   |   |   |

… (9 more rows in the original file)

(1 chart on this sheet)

**Sheet: SUS-02 Red bag**

| SUS-02  Red bag waste reduction, all three hospitals |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| RMW = red bag + sharps + pathology and trace chemo. Total waste = all streams except construction debris and confidential shredding. |   |   |   |   |   |   |   |   |
| A. Pounds and rates by year |   |   |   |   |   |   |   |   |
|   | Leitchfield 2024 | Leitchfield 2025 | Hardinsburg 2024 | Hardinsburg 2025 | Morgantown 2024 | Morgantown 2025 | System 2024 | System 2025 |
| Facility name in waste file | RRMC Leitchfield | RRMC Leitchfield | RR Hardinsburg | RR Hardinsburg | RR Morgantown | RR Morgantown |   |   |
| Year | 2024 | 2025 | 2024 | 2025 | 2024 | 2025 | 2024 | 2025 |
| Solid waste | 727700 | 801760 | 136240 | 135520 | 105680 | 110560 | 969620 | 1047840 |
| Recycling - OCC/mixed | 134632 | 141863 | 15723 | 15581 | 10468 | 10397 | 160823 | 167841 |
| Pharmaceutical | 9291 | 9291 | 1110 | 1054 | 847 | 845 | 11248 | 11190 |
| RMW - red bag | 112512 | 65936 | 18711 | 18199 | 18240 | 14785 | 149463 | 98920 |
| RMW - sharps | 22166 | 23553 | 3495 | 3454 | 2890 | 2883 | 28551 | 29890 |
| RMW - path/trace chemo | 7889 | 7715 | 0 | 0 | 0 | 0 | 7889 | 7715 |
| Total waste counted | 1014190 | 1050118 | 175279 | 173808 | 138125 | 139470 | 1327594 | 1363396 |
| RMW pounds | 142567 | 97204 | 22206 | 21653 | 21130 | 17668 | 185903 | 136525 |
| RMW share of total waste | 0.1406 | 0.0926 | 0.1267 | 0.1246 | 0.153 | 0.1267 | 0.14 | 0.1001 |
| Adjusted patient days | 67196 | 69237 | 10867 | 10721 | 8845 | 8997 | 86908 | 88955 |
| RMW lb per adjusted patient day | 2.1217 | 1.4039 | 2.0434 | 2.0197 | 2.3889 | 1.9638 | 2.1391 | 1.5348 |
| Red bag lb per adjusted patient day | 1.6744 | 0.9523 | 1.7218 | 1.6975 | 2.0622 | 1.6433 | 1.7198 | 1.112 |
| RMW lb per patient day, change |   | -0.3383 |   | -0.0116 |   | -0.178 |   | -0.2825 |
| Adjusted patient days, change |   | 0.0304 |   | -0.0134 |   | 0.0172 |   | 0.0236 |
| B. RMW share by quarter, 2025 |   |   |   |   |   |   |   |   |
| Hospital | 2024 full year | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | Q4 target | Met? |   |
| Leitchfield | 0.1406 | 0.1209 | 0.0856 | 0.0823 | 0.0799 | 0.11 | Met |   |
| Hardinsburg | 0.1267 | 0.1249 | 0.1265 | 0.1236 | 0.1234 | 0.11 | Missed |   |
| Morgantown | 0.153 | 0.1298 | 0.0937 | 0.1301 | 0.1513 | 0.11 | Missed |   |
| C. System result against target |   |   |   |   |   |   |   |   |
| Measure | 2024 | 2025 | Result | Target | Met? |   |   |   |
| RMW share, system, full year | 0.14 | 0.1001 | 0.1001 | 0.11 | Met |   |   |   |
| RMW lb per adjusted patient day, reduction | 2.1391 | 1.5348 | 0.2825 | 0.25 | Met |   |   |   |
| D. What moved RMW pounds, 2024 to 2025 |   |   |   |   |   |   |   |   |
|   | System | Leitchfield | Hardinsburg | Morgantown |   |   |   |   |
| 2024 RMW lb | 185903 | 142567 | 22206 | 21130 |   |   |   |   |
| Patient days (2024 rate on the change in days) | 4378.69 | 4330.31 | -298.341 | 363.116 |   |   |   |   |
| Change in lb per patient day | -53756.7 | -49693.3 | -254.659 | -3825.12 |   |   |   |   |
| 2025 RMW lb | 136525 | 97204 | 21653 | 17668 |   |   |   |   |
| Hardinsburg had no bins in place and no training all year. Its rate barely moved, so it serves as the comparison: little of the fall at the other two would have happened anyway. |   |   |   |   |   |   |   |   |
| E. Avoided cost (red bag pounds only, plan rule) |   |   |   |   |   |   |   |   |
| Red bag lb expected at the 2024 system rate | 152983 |   |   |   |   |   |   |   |
| Red bag lb actual 2025 | 98920 |   |   |   |   |   |   |   |
| Pounds avoided | 54063.4 |   |   |   |   |   |   |   |
| Red bag invoices 2025, \$ | 48998.8 |   |   |   |   |   |   |   |
| Solid waste invoices 2025, \$ | 55046.7 |   |   |   |   |   |   |   |
| Red bag average cost per lb | 0.4953 |   |   |   |   |   |   |   |
| Solid waste average cost per lb | 0.0525 |   |   |   |   |   |   |   |
| Difference per lb | 0.4428 |   |   |   |   |   |   |   |
| Avoided cost | 23939.5 |   |   |   |   |   |   |   |
| Program cost (ledger) | 29540.5 |   |   |   |   |   |   |   |
| Net saving after program cost | -5600.98 |   |   |   |   |   |   |   |
| F. By hospital (each against its own 2024 red bag rate, same system cost per lb) |   |   |   |   |   |   |   |   |
|   | Leitchfield | Hardinsburg | Morgantown | Sum | Difference from E (hospital mix) |   |   |   |
| Pounds avoided | 49993.4 | 260.615 | 3768.45 | 54022.5 | 40.9114 |   |   |   |
| Avoided cost | 22137.3 | 115.401 | 1668.69 | 23921.4 | 18.1157 |   |   |   |
| Ledger cost that names one hospital | 19320 | 2232 | 1984 | 23536 |   |   |   |   |
| Shared cost: posters, joint March in-services |   |   |   | 6004.5 |   |   |   |   |
| Total, agrees to ledger |   |   |   | 29540.5 | 0 |   |   |   |
| G. RMW share by month |   |   |   |   |   |   |   |   |
| Month | Leitchfield | Hardinsburg | Morgantown |   |   |   |   |   |
| 2024-01-01 | 0.1372 | 0.1253 | 0.1579 |   |   |   |   |   |
| 2024-02-01 | 0.1393 | 0.127 | 0.1535 |   |   |   |   |   |
| 2024-03-01 | 0.1404 | 0.1251 | 0.1483 |   |   |   |   |   |

… (22 more rows in the original file)

(1 chart on this sheet)

**Sheet: SUS-03 Gases**

| SUS-03  Anesthetic gas reduction, Leitchfield and Hardinsburg |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Purchases net of returns are treated as released. Factors are on the Plan inputs tab. Morgantown has no operating rooms. |   |   |   |   |   |   |
| A. Containers bought, net of returns |   |   |   |   |   |   |
|   | Leitchfield 2024 | Leitchfield 2025 | Hardinsburg 2024 | Hardinsburg 2025 | Both 2024 | Both 2025 |
| Desflurane 240 mL btl | 157 | 27 | 0 | 0 | 157 | 27 |
| Sevoflurane 250 mL btl | 638 | 794 | 49 | 48 | 687 | 842 |
| Isoflurane 100 mL btl | 0 | 0 | 16 | 12 | 16 | 12 |
| Nitrous oxide, H cyl (64 lb) | 61 | 50 | 12 | 2 | 73 | 52 |
| Nitrous oxide, E cyl (6.4 lb) | 0 | 11 | 0 | 8 | 0 | 19 |
| B. kg CO2e |   |   |   |   |   |   |
|   | Leitchfield 2024 | Leitchfield 2025 | Hardinsburg 2024 | Hardinsburg 2025 | Both 2024 | Both 2025 |
| Desflurane 240 mL btl | 140211 | 24112.7 | 0 | 0 | 140211 | 24112.7 |
| Sevoflurane 250 mL btl | 31517.2 | 39223.6 | 2420.6 | 2371.2 | 33937.8 | 41594.8 |
| Isoflurane 100 mL btl | 0 | 0 | 1224 | 918 | 1224 | 918 |
| Nitrous oxide, H cyl (64 lb) | 469269 | 384646 | 92315.1 | 15385.9 | 561584 | 400032 |
| Nitrous oxide, E cyl (6.4 lb) | 0 | 8462.22 | 0 | 6154.34 | 0 | 14616.6 |
| Total | 640997 | 456445 | 95959.7 | 24829.4 | 736956 | 481274 |
| C. Purchase cost |   |   |   |   |   |   |
|   | Leitchfield 2024 | Leitchfield 2025 | Hardinsburg 2024 | Hardinsburg 2025 | Both 2024 | Both 2025 |
| Desflurane 240 mL btl | 26438.8 | 4646.7 | 0 | 0 | 26438.8 | 4646.7 |
| Sevoflurane 250 mL btl | 37578.2 | 48235.5 | 2886.1 | 2916 | 40464.3 | 51151.5 |
| Isoflurane 100 mL btl | 0 | 0 | 345.6 | 265.2 | 345.6 | 265.2 |
| Nitrous oxide, H cyl (64 lb) | 4849.5 | 4150 | 954 | 166 | 5803.5 | 4316 |
| Nitrous oxide, E cyl (6.4 lb) | 0 | 243.1 | 0 | 176.8 | 0 | 419.9 |
| Total | 68866.5 | 57275.3 | 4185.7 | 3524 | 73052.2 | 60799.3 |
| D. Per case |   |   |   |   |   |   |
|   | Leitchfield 2024 | Leitchfield 2025 | Hardinsburg 2024 | Hardinsburg 2025 | Both 2024 | Both 2025 |
| Anesthesia cases | 4971 | 5225 | 517 | 502 | 5488 | 5727 |
| kg CO2e per case | 128.947 | 87.3579 | 185.609 | 49.4609 | 134.285 | 84.036 |
| Change in kg CO2e per case |   | -0.3225 |   | -0.7335 |   | -0.3742 |
| Purchase cost per case | 13.8537 | 10.9618 | 8.0961 | 7.0199 | 13.3113 | 10.6163 |
| Target, both hospitals |   |   |   |   |   | -0.6 |
| Met? |   |   |   |   |   | Missed |
| E. Dollars |   |   |   |   |   |   |
|   | Both | Leitchfield | Hardinsburg |   |   |   |
| Change in cost per case x 2025 cases | 15434.3 | 15110 | 540.258 |   |   |   |
| Program cost (ledger) | 13710 | 9490 | 4220 |   |   |   |
| Net saving after program cost | 1724.29 | 5620.03 | -3679.74 |   |   |   |
| The hospital figures do not add exactly to the total because the mix of cases between hospitals shifted. H cylinder rental is billed to Facilities and is not in the purchase file, so any rental saving is extra. |   |   |   |   |   |   |
| F. What moved kg CO2e, 2024 to 2025 |   |   |   |   |   |   |
|   | kg CO2e | Per case |   |   |   |   |
| 2024 | 736956 | 134.285 |   |   |   |   |
| More cases (2024 rate) | 32094.1 |   |   |   |   |   |
| Desflurane removed | -122204 | -21.3383 |   |   |   |   |
| Sevoflurane used in its place, and isoflurane | 5819.72 | 1.0162 |   |   |   |   |
| Nitrous oxide | -171392 | -29.9269 |   |   |   |   |
| 2025 | 481274 | 84.036 |   |   |   |   |
| G. If Leitchfield had cut over on June 30 as planned (estimate) |   |   |   |   |   |   |
| Portable cylinders a month at Leitchfield | 3 | December 2025, the only full month on portables. |   |   |   |   |
| Months late, June 30 to November 14 | 4.5041 |   |   |   |   |   |
| H cylinders bought at Leitchfield after June 30, before returns | 22 |   |   |   |   |   |
| kg CO2e avoided by an on-time cutover | 158849 |   |   |   |   |   |
| kg CO2e per case, both hospitals | 56.2991 |   |   |   |   |   |
| Reduction from 2024 | 0.5807 |   |   |   |   |   |
| Share of the shortfall explained by the delay | 0.9147 |   |   |   |   |   |
| Assumes the same 3 full H cylinders would have been returned at a June cutover. Even on time, the year would have ended just under the 60% target. |   |   |   |   |   |   |
| H. Nitrous oxide pounds bought by month, 2025 |   |   |   |   |   |   |
| Month | Leitchfield | Hardinsburg |   |   |   |   |
| 2025-01-01 | 320 | 64 |   |   |   |   |
| 2025-02-01 | 320 | 64 |   |   |   |   |

… (10 more rows in the original file)

**Sheet: SUS-04 Devices**

| SUS-04  Device reprocessing, all three hospitals |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Saving = our contract price for the new device that quarter, less the reprocessed price, times reprocessed units bought. List price is not used. |   |   |   |   |   |   |   |   |
| A. Result against target |   |   |   |   |   |   |   |   |
|   | 2025 | Target | Met? |   |   |   |   |   |
| Saving before program cost | 163439 |   |   |   |   |   |   |   |
| Program cost (ledger) | 25838 |   |   |   |   |   |   |   |
| Net saving after program cost | 137601 | 150000 | Missed |   |   |   |   |   |
| Short of target | 12399.1 |   |   |   |   |   |   |   |
| Reprocessed share of units bought | 0.66 | 0.5 | Met |   |   |   |   |   |
| Saving on the vendor statement (list price) | 323593 |   |   |   |   |   |   |   |
| Vendor statement as a multiple of our saving | 1.9799 |   |   |   |   |   |   |   |
| B. By hospital (before program cost; the vendor fee is billed to the system) |   |   |   |   |   |   |   |   |
|   | Reprocessed units | New units | Reprocessed share | Saved \$ | Collected | Rejected | Rejected % | Collected as % of all units bought |
| RRMC Leitchfield | 18089 | 9433 | 0.6573 | 146464 | 22527 | 3694 | 0.164 | 0.8185 |
| RR Hardinsburg | 2175 | 1023 | 0.6801 | 12491.2 | 2872 | 491 | 0.171 | 0.8981 |
| RR Morgantown | 1501 | 755 | 0.6653 | 4483.4 | 1921 | 301 | 0.1567 | 0.8515 |
| Total | 21765 | 11211 | 0.66 | 163439 | 27320 | 4486 | 0.1642 | 0.8285 |
| C. By device |   |   |   |   |   |   |   |   |
|   | Reprocessed units | New units | Reprocessed share | Saved \$ | Collected | Rejected | Rejected % | Collected as % of all units bought |
| Ultrasonic shears | 150 | 376 | 0.2852 | 26850 | 194 | 31 | 0.1598 | 0.3688 |
| Vessel sealer/divider | 132 | 256 | 0.3402 | 24684 | 167 | 29 | 0.1737 | 0.4304 |
| Laparoscopic trocar | 2686 | 1610 | 0.6252 | 45662 | 3386 | 535 | 0.158 | 0.7882 |
| Compression sleeve (pair) | 5711 | 1170 | 0.83 | 36550.4 | 7032 | 1108 | 0.1576 | 1.0219 |
| Pulse oximeter sensor | 9904 | 4545 | 0.6854 | 11421.5 | 12495 | 2132 | 0.1706 | 0.8648 |
| Tourniquet cuff | 356 | 299 | 0.5435 | 5518 | 467 | 76 | 0.1627 | 0.713 |
| Arthroscopic shaver blade | 216 | 329 | 0.3963 | 5184 | 273 | 47 | 0.1722 | 0.5009 |
| ECG lead set | 2610 | 2626 | 0.4985 | 7569 | 3306 | 528 | 0.1597 | 0.6314 |
| Total | 21765 | 11211 | 0.66 | 163439 | 27320 | 4486 | 0.1642 | 0.8285 |
| D. By quarter |   |   |   |   |   |   |   |   |
|   | Reprocessed units | New units | Reprocessed share | Saved \$ | Collected | Rejected | Rejected % | Collected as % of all units bought |
| Q1 2025 | 5461 | 2825 | 0.6591 | 45591.3 | 6909 | 1127 | 0.1631 | 0.8338 |
| Q2 2025 | 5441 | 2703 | 0.6681 | 45723.6 | 6811 | 1088 | 0.1597 | 0.8363 |
| Q3 2025 | 5474 | 2812 | 0.6606 | 35677.2 | 6883 | 1170 | 0.17 | 0.8307 |
| Q4 2025 | 5389 | 2871 | 0.6524 | 36446.7 | 6717 | 1101 | 0.1639 | 0.8132 |
| Total | 21765 | 11211 | 0.66 | 163439 | 27320 | 4486 | 0.1642 | 0.8285 |
| E. Pulse oximeter sensors and the July 1 price |   |   |   |   |   |   |   |   |
| Reprocessed price | 8.75 |   |   |   |   |   |   |   |
| New, contract to June 30 | 11.9 |   |   |   |   |   |   |   |
| New, contract from July 1 | 7.85 |   |   |   |   |   |   |   |
| Reprocessed costs more than new by, per sensor | 0.9 |   |   |   |   |   |   |   |
| Reprocessed sensors bought July to December | 4883 |   |   |   |   |   |   |   |
| Overpaid July to December | 4394.7 |   |   |   |   |   |   |   |
| Saving given up because the new price fell | 19776.2 |   |   |   |   |   |   |   |
| 2025 net saving if the old sensor price had held | 157377 |   |   |   |   |   |   |   |
| 2025 net saving if we had bought new sensors from July 1 | 141996 |   |   |   |   |   |   |   |
| Sensors as % of all units collected | 0.4574 |   |   |   |   |   |   |   |
| F. Shears and vessel sealers |   |   |   |   |   |   |   |   |
|   | Shears | Vessel sealers | Both |   |   |   |   |   |
| Saved per reprocessed unit | 179 | 187 |   |   |   |   |   |   |
| Reprocessed share now | 0.2852 | 0.3402 |   |   |   |   |   |   |
| Highest share possible from what we collect today (collected less rejected) | 0.3099 | 0.3557 |   |   |   |   |   |   |
| Collection rate now (collected / all units bought) | 0.3688 | 0.4304 |   |   |   |   |   |   |
| Collection rate needed for a 50% share | 0.5951 | 0.6051 |   |   |   |   |   |   |
| More reprocessed units at a 50% share | 113 | 62 | 175 |   |   |   |   |   |
| Worth per year | 20227 | 11594 | 31821 |   |   |   |   |   |
| Leitchfield share of this device bought new or reprocessed | 0.9335 | 0.9381 |   |   |   |   |   |   |
| Correcting preference cards alone will not reach 50%. The operating rooms must also collect more used devices, unless the vendor can supply units from its own stock. |   |   |   |   |   |   |   |   |

**Sheet: SUS-04 Lines**

| SUS-04  Line by line, 72 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per vendor statement row. Contract price is the one in effect on the first day of the quarter. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter | Facility | Device | Quarter start | Reprocessed units | Reprocessed \$ | New contract \$ | Saved per unit \$ | Saved \$ | New units bought | Collected | Rejected | List \$ | Saving on vendor statement \$ |
| Q1 2025 | RRMC Leitchfield | Ultrasonic shears | 2025-01-01 | 34 | 289 | 468 | 179 | 6086 | 84 | 47 | 9 | 598 | 10506 |
| Q1 2025 | RRMC Leitchfield | Vessel sealer/divider | 2025-01-01 | 31 | 318 | 505 | 187 | 5797 | 64 | 42 | 8 | 630 | 9672 |
| Q1 2025 | RRMC Leitchfield | Laparoscopic trocar | 2025-01-01 | 609 | 29 | 46 | 17 | 10353 | 386 | 747 | 121 | 59 | 18270 |
| Q1 2025 | RRMC Leitchfield | Compression sleeve (pair) | 2025-01-01 | 1226 | 10.4 | 16.8 | 6.4 | 7846.4 | 217 | 1616 | 254 | 21.5 | 13608.6 |
| Q1 2025 | RRMC Leitchfield | Pulse oximeter sensor | 2025-01-01 | 1945 | 8.75 | 11.9 | 3.15 | 6126.75 | 933 | 2405 | 417 | 14.8 | 11767.2 |
| Q1 2025 | RRMC Leitchfield | Tourniquet cuff | 2025-01-01 | 83 | 22.5 | 38 | 15.5 | 1286.5 | 74 | 114 | 20 | 49 | 2199.5 |
| Q1 2025 | RRMC Leitchfield | Arthroscopic shaver blade | 2025-01-01 | 59 | 37 | 61 | 24 | 1416 | 82 | 76 | 13 | 77 | 2360 |
| Q1 2025 | RRMC Leitchfield | ECG lead set | 2025-01-01 | 519 | 5.2 | 8.1 | 2.9 | 1505.1 | 520 | 650 | 96 | 10.6 | 2802.6 |
| Q1 2025 | RR Hardinsburg | Ultrasonic shears | 2025-01-01 | 2 | 289 | 468 | 179 | 358 | 7 | 3 | 1 | 598 | 618 |
| Q1 2025 | RR Hardinsburg | Vessel sealer/divider | 2025-01-01 | 2 | 318 | 505 | 187 | 374 | 4 | 2 | 0 | 630 | 624 |
| Q1 2025 | RR Hardinsburg | Laparoscopic trocar | 2025-01-01 | 44 | 29 | 46 | 17 | 748 | 29 | 58 | 11 | 59 | 1320 |
| Q1 2025 | RR Hardinsburg | Compression sleeve (pair) | 2025-01-01 | 132 | 10.4 | 16.8 | 6.4 | 844.8 | 39 | 172 | 25 | 21.5 | 1465.2 |
| Q1 2025 | RR Hardinsburg | Pulse oximeter sensor | 2025-01-01 | 298 | 8.75 | 11.9 | 3.15 | 938.7 | 119 | 385 | 60 | 14.8 | 1802.9 |
| Q1 2025 | RR Hardinsburg | Tourniquet cuff | 2025-01-01 | 8 | 22.5 | 38 | 15.5 | 124 | 5 | 10 | 2 | 49 | 212 |
| Q1 2025 | RR Hardinsburg | ECG lead set | 2025-01-01 | 72 | 5.2 | 8.1 | 2.9 | 208.8 | 65 | 90 | 15 | 10.6 | 388.8 |
| Q1 2025 | RR Morgantown | Compression sleeve (pair) | 2025-01-01 | 106 | 10.4 | 16.8 | 6.4 | 678.4 | 29 | 130 | 18 | 21.5 | 1176.6 |
| Q1 2025 | RR Morgantown | Pulse oximeter sensor | 2025-01-01 | 224 | 8.75 | 11.9 | 3.15 | 705.6 | 115 | 274 | 43 | 14.8 | 1355.2 |
| Q1 2025 | RR Morgantown | ECG lead set | 2025-01-01 | 67 | 5.2 | 8.1 | 2.9 | 194.3 | 53 | 88 | 14 | 10.6 | 361.8 |
| Q2 2025 | RRMC Leitchfield | Ultrasonic shears | 2025-04-01 | 38 | 289 | 468 | 179 | 6802 | 93 | 49 | 6 | 598 | 11742 |
| Q2 2025 | RRMC Leitchfield | Vessel sealer/divider | 2025-04-01 | 31 | 318 | 505 | 187 | 5797 | 54 | 41 | 7 | 630 | 9672 |
| Q2 2025 | RRMC Leitchfield | Laparoscopic trocar | 2025-04-01 | 592 | 29 | 46 | 17 | 10064 | 353 | 764 | 120 | 59 | 17760 |
| Q2 2025 | RRMC Leitchfield | Compression sleeve (pair) | 2025-04-01 | 1138 | 10.4 | 16.8 | 6.4 | 7283.2 | 282 | 1418 | 196 | 21.5 | 12631.8 |
| Q2 2025 | RRMC Leitchfield | Pulse oximeter sensor | 2025-04-01 | 2064 | 8.75 | 11.9 | 3.15 | 6501.6 | 811 | 2517 | 413 | 14.8 | 12487.2 |
| Q2 2025 | RRMC Leitchfield | Tourniquet cuff | 2025-04-01 | 76 | 22.5 | 38 | 15.5 | 1178 | 73 | 99 | 14 | 49 | 2014 |
| Q2 2025 | RRMC Leitchfield | Arthroscopic shaver blade | 2025-04-01 | 54 | 37 | 61 | 24 | 1296 | 84 | 67 | 11 | 77 | 2160 |
| Q2 2025 | RRMC Leitchfield | ECG lead set | 2025-04-01 | 523 | 5.2 | 8.1 | 2.9 | 1516.7 | 529 | 649 | 114 | 10.6 | 2824.2 |
| Q2 2025 | RR Hardinsburg | Ultrasonic shears | 2025-04-01 | 3 | 289 | 468 | 179 | 537 | 6 | 4 | 1 | 598 | 927 |
| Q2 2025 | RR Hardinsburg | Vessel sealer/divider | 2025-04-01 | 2 | 318 | 505 | 187 | 374 | 4 | 3 | 0 | 630 | 624 |
| Q2 2025 | RR Hardinsburg | Laparoscopic trocar | 2025-04-01 | 44 | 29 | 46 | 17 | 748 | 29 | 58 | 10 | 59 | 1320 |
| Q2 2025 | RR Hardinsburg | Compression sleeve (pair) | 2025-04-01 | 150 | 10.4 | 16.8 | 6.4 | 960 | 23 | 198 | 40 | 21.5 | 1665 |
| Q2 2025 | RR Hardinsburg | Pulse oximeter sensor | 2025-04-01 | 278 | 8.75 | 11.9 | 3.15 | 875.7 | 104 | 370 | 62 | 14.8 | 1681.9 |
| Q2 2025 | RR Hardinsburg | Tourniquet cuff | 2025-04-01 | 7 | 22.5 | 38 | 15.5 | 108.5 | 6 | 8 | 1 | 49 | 185.5 |
| Q2 2025 | RR Hardinsburg | ECG lead set | 2025-04-01 | 69 | 5.2 | 8.1 | 2.9 | 200.1 | 69 | 93 | 16 | 10.6 | 372.6 |
| Q2 2025 | RR Morgantown | Compression sleeve (pair) | 2025-04-01 | 100 | 10.4 | 16.8 | 6.4 | 640 | 27 | 117 | 21 | 21.5 | 1110 |
| Q2 2025 | RR Morgantown | Pulse oximeter sensor | 2025-04-01 | 212 | 8.75 | 11.9 | 3.15 | 667.8 | 94 | 275 | 43 | 14.8 | 1282.6 |
| Q2 2025 | RR Morgantown | ECG lead set | 2025-04-01 | 60 | 5.2 | 8.1 | 2.9 | 174 | 62 | 81 | 13 | 10.6 | 324 |
| Q3 2025 | RRMC Leitchfield | Ultrasonic shears | 2025-07-01 | 34 | 289 | 468 | 179 | 6086 | 83 | 44 | 7 | 598 | 10506 |
| Q3 2025 | RRMC Leitchfield | Vessel sealer/divider | 2025-07-01 | 29 | 318 | 505 | 187 | 5423 | 57 | 37 | 7 | 630 | 9048 |
| Q3 2025 | RRMC Leitchfield | Laparoscopic trocar | 2025-07-01 | 659 | 29 | 46 | 17 | 11203 | 385 | 848 | 133 | 59 | 19770 |
| Q3 2025 | RRMC Leitchfield | Compression sleeve (pair) | 2025-07-01 | 1159 | 10.4 | 16.8 | 6.4 | 7417.6 | 224 | 1310 | 210 | 21.5 | 12864.9 |
| Q3 2025 | RRMC Leitchfield | Pulse oximeter sensor | 2025-07-01 | 2009 | 8.75 | 7.85 | -0.9 | -1808.1 | 939 | 2556 | 471 | 14.8 | 12154.5 |
| Q3 2025 | RRMC Leitchfield | Tourniquet cuff | 2025-07-01 | 89 | 22.5 | 38 | 15.5 | 1379.5 | 59 | 113 | 20 | 49 | 2358.5 |
| Q3 2025 | RRMC Leitchfield | Arthroscopic shaver blade | 2025-07-01 | 51 | 37 | 61 | 24 | 1224 | 80 | 62 | 12 | 77 | 2040 |
| Q3 2025 | RRMC Leitchfield | ECG lead set | 2025-07-01 | 523 | 5.2 | 8.1 | 2.9 | 1516.7 | 556 | 658 | 99 | 10.6 | 2824.2 |
| Q3 2025 | RR Hardinsburg | Ultrasonic shears | 2025-07-01 | 2 | 289 | 468 | 179 | 358 | 6 | 2 | 0 | 598 | 618 |
| Q3 2025 | RR Hardinsburg | Vessel sealer/divider | 2025-07-01 | 2 | 318 | 505 | 187 | 374 | 4 | 2 | 0 | 630 | 624 |
| Q3 2025 | RR Hardinsburg | Laparoscopic trocar | 2025-07-01 | 43 | 29 | 46 | 17 | 731 | 29 | 59 | 9 | 59 | 1290 |
| Q3 2025 | RR Hardinsburg | Compression sleeve (pair) | 2025-07-01 | 142 | 10.4 | 16.8 | 6.4 | 908.8 | 30 | 191 | 34 | 21.5 | 1576.2 |
| Q3 2025 | RR Hardinsburg | Pulse oximeter sensor | 2025-07-01 | 275 | 8.75 | 7.85 | -0.9 | -247.5 | 109 | 382 | 71 | 14.8 | 1663.75 |
| Q3 2025 | RR Hardinsburg | Tourniquet cuff | 2025-07-01 | 8 | 22.5 | 38 | 15.5 | 124 | 6 | 11 | 2 | 49 | 212 |
| Q3 2025 | RR Hardinsburg | ECG lead set | 2025-07-01 | 73 | 5.2 | 8.1 | 2.9 | 211.7 | 64 | 92 | 15 | 10.6 | 394.2 |
| Q3 2025 | RR Morgantown | Compression sleeve (pair) | 2025-07-01 | 125 | 10.4 | 16.8 | 6.4 | 800 | 16 | 177 | 28 | 21.5 | 1387.5 |
| Q3 2025 | RR Morgantown | Pulse oximeter sensor | 2025-07-01 | 198 | 8.75 | 7.85 | -0.9 | -178.2 | 108 | 270 | 41 | 14.8 | 1197.9 |
| Q3 2025 | RR Morgantown | ECG lead set | 2025-07-01 | 53 | 5.2 | 8.1 | 2.9 | 153.7 | 57 | 69 | 11 | 10.6 | 286.2 |
| Q4 2025 | RRMC Leitchfield | Ultrasonic shears | 2025-10-01 | 34 | 289 | 468 | 179 | 6086 | 91 | 41 | 6 | 598 | 10506 |
| Q4 2025 | RRMC Leitchfield | Vessel sealer/divider | 2025-10-01 | 33 | 318 | 505 | 187 | 6171 | 65 | 37 | 7 | 630 | 10296 |
| Q4 2025 | RRMC Leitchfield | Laparoscopic trocar | 2025-10-01 | 650 | 29 | 46 | 17 | 11050 | 371 | 797 | 119 | 59 | 19500 |

… (16 more rows in the original file)

**Sheet: 2026 outlook**

| 2026 outlook (estimate) |   |   |   |   |   |
|---|---|---|---|---|---|
| Same budget as 2025. Uses 2025 weather, volumes and prices. The yellow cells are judgments; change them and the sheet follows. |   |   |   |   |   |
| SUS-01 Building energy tune-up |   |   |   |   |   |
| 2025 saving | 112529 |   |   |   |   |
| Gas recovered if all four AHUs return to automatic: low, high | 12911.4 | 22170.6 |   |   |   |
| Winter months of 2026 already lost before the units are switched back | 2 |   |   |   | Judgment: January and February, at the December 2025 loss. Low and high use the same method as row 6. |
| 2026 cost: same as 2025 | 38995 |   |   |   |   |
| 2026 net: low, high | 72403.3 | 83539.6 |   |   |   |
| 2026 net if the full budget is spent: low, high | 69398.3 | 80534.6 |   |   |   |
| SUS-02 Red bag waste reduction |   |   |   |   |   |
|   | Leitchfield | Hardinsburg | Morgantown | Total | Basis |
| Red bag lb per patient day, 2024 | 1.6744 | 1.7218 | 2.0622 |   |   |
| Expected in 2026 | 0.7662 | 0.9498 | 1.1375 |   | Leitchfield holds Q4 2025. Morgantown returns to Q2 2025. Hardinsburg gets the same % cut as Morgantown. |
| Pounds avoided | 62879.2 | 8277.13 | 8319.21 | 79475.5 |   |
| Avoided cost | 27843.2 | 3665.15 | 3683.78 | 35192.1 |   |
| Share of the year at the expected rate | 1 | 0.6667 | 0.6667 |   | Judgment: Hardinsburg and Morgantown in place by the end of April. |
| Avoided cost in 2026 | 27843.2 | 2443.43 | 2455.86 | 32742.5 |   |
| Bin audit: same contract amount, four visits shared among the hospitals |   |   |   | 4600 |   |
| In-service hours, Hardinsburg and Morgantown together |   |   |   | 120 | Judgment. March 2025 used 148 hours for Morgantown and part of Leitchfield. |
| Cost per hour (ledger: \$6,784 / 212 hours) |   |   |   | 32 |   |
| 2026 cost |   |   |   | 8440 |   |
| 2026 net |   |   |   | 24302.5 |   |
| 2026 net if the full budget is spent |   |   |   | -3257.52 |   |
| SUS-03 Anesthetic gas reduction |   |   |   |   |   |
|   | Leitchfield | Hardinsburg | Both |   | Basis |
| Cases, as 2025 | 5225 | 502 | 5727 |   |   |
| Sevoflurane bottles | 816.199 | 48 | 864.199 |   | Leitchfield: April to December rate per case, after desflurane. |
| Isoflurane bottles | 0 | 12 | 12 |   |   |
| E cylinders | 36 | 6 | 42 |   | Leitchfield: December rate, one month of data. Hardinsburg: one every two months, as since May. |
| kg CO2e | 68014.8 | 7904.96 | 75919.7 |   |   |
| kg CO2e per case | 13.0172 | 15.7469 | 13.2565 |   |   |
| Reduction from 2024 | 0.8991 | 0.9152 | 0.9013 |   |   |
| Purchase cost at 2025 prices | 50379.7 | 3313.8 | 53693.5 |   |   |
| Saving against 2024 cost per case |   |   | 22540.1 |   | All 2025 cost was one-time. No 2026 cost is identified. |
| 2026 net if the full budget is spent |   |   | 7540.11 |   |   |
| SUS-04 Device reprocessing |   |   |   |   |   |
| 2025 saving without pulse oximeter sensors | 152017 |   |   |   |   |
| Shears and vessel sealers at 50%, full year | 31821 |   |   |   |   |
| Share of the year at the higher rate | 0.5 |   |   |   | Judgment: collection and preference cards fixed by spring, 50% by midyear. |
| 2026 cost: same as 2025 | 25838 |   |   |   |   |
| 2026 net | 142090 |   |   |   |   |
| 2026 net with a full year at 50% | 158000 |   |   |   |   |
| 2026 net if nothing is fixed (sensors still bought at a loss) | 117390 |   |   |   |   |

**Sheet: Cost by program**

| Cost by program |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything posted to each code in the 2025 ledger (plan rule). One-time and continuing is a reading of the descriptions, used only for the 2026 outlook. |   |   |   |   |   |
| Ledger account | SUS-01 | SUS-02 | SUS-03 | SUS-04 | Total |
| 6310 Minor equipment | 0 | 12152 | 5310 | 2260 | 19722 |
| 6510 Repairs and maintenance | 3595 | 0 | 8400 | 0 | 11995 |
| 6120 Education hours | 0 | 11520 | 0 | 1292 | 12812 |
| 6340 Printing | 0 | 1268.5 | 0 | 386 | 1654.5 |
| 6420 Service contracts | 35400 | 4600 | 0 | 21900 | 61900 |
| Program cost 2025 | 38995 | 29540.5 | 13710 | 25838 | 108084 |
| Budget 2025 | 42000 | 36000 | 15000 | 30000 | 123000 |
| Under budget | 3005 | 6459.5 | 1290 | 4162 | 14916.5 |
| Continuing: service contracts | 35400 | 4600 | 0 | 21900 | 61900 |
| Other: equipment, repairs, training, printing | 3595 | 24940.5 | 13710 | 3938 | 46183.5 |
| The \$386 of OR collection tags posted to SUS-02 in May and moved to SUS-04 by journal entry in June nets to zero in SUS-02. |   |   |   |   |   |

**Sheet: Plan inputs**

| Plan inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Targets, counting factors and budgets from the 2025 Sustainability Program Plan, approved January 21, 2025. Blue on yellow = typed in. Everything else in the calculation tabs is a formula. |   |   |   |   |   |
| Budgets |   |   |   |   |   |
| Program | Operating lead | Code | 2025 budget |   |   |
| Building energy tune-up | Gary Luna, Plant Operations | SUS-01 | 42000 |   |   |
| Red bag waste reduction | Otis Thompson, Environmental Services | SUS-02 | 36000 |   |   |
| Anesthetic gas reduction | Dr. Aaron Jackson, Anesthesia | SUS-03 | 15000 |   |   |
| Device reprocessing | Leticia George, Supply Chain | SUS-04 | 30000 |   |   |
| Total |   |   | 123000 |   |   |
| Targets |   |   |   |   |   |
| Measure | Baseline stated in plan | Target | Direction |   |   |
| Electricity, below 2023 adjusted to 2025 weather | Calendar 2023, adjusted | 0.09 | at least |   |   |
| Natural gas, below 2023 adjusted to 2025 weather | Calendar 2023, adjusted | 0.1 | at least |   |   |
| RMW share of total waste, system, full year | 14.0% | 0.11 | at most |   |   |
| RMW share of total waste, each hospital, Q4 | 14.1% / 12.7% / 15.3% | 0.11 | at most |   |   |
| RMW lb per adjusted patient day, reduction | 2.14 lb | 0.25 | at least |   |   |
| kg CO2e per anesthesia case, reduction | 134 kg | 0.6 | at least |   |   |
| Device net savings after program cost | None | 150000 | at least |   |   |
| Reprocessed share of units bought | None | 0.5 | at least |   |   |
| Anesthetic gas factors |   |   |   |   |   |
| Item name in the purchase file | Agent | Contents (mL or lb) | Density, g/mL | GWP 100 yr | kg CO2e per container |
| Desflurane 240 mL btl | Desflurane | 240 | 1.465 | 2540 | 893.064 |
| Sevoflurane 250 mL btl | Sevoflurane | 250 | 1.52 | 130 | 49.4 |
| Isoflurane 100 mL btl | Isoflurane | 100 | 1.5 | 510 | 76.5 |
| Nitrous oxide, H cyl (64 lb) | Nitrous oxide, manifold | 64 |   | 265 | 7692.93 |
| Nitrous oxide, E cyl (6.4 lb) | Nitrous oxide, portable | 6.4 |   | 265 | 769.293 |
| Kilograms per pound |   | 0.4536 | Standard conversion. Not stated in the plan. |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Each line should read OK. |   |   |   |   |
| Check | This workbook | Compared with | Difference | Result |
| Ledger: four codes add to the whole file | 108084 | 108084 | 0 | OK |
| 2023 fitted use equals 2023 metered electricity | 9282200 | 9282200 | 0 | OK |
| Electricity drivers add to the 2025 meter | 8897560 | 8897560 | 0 | OK |
| Gas drivers add to the 2025 meter | 37760.6 | 37760.6 | 0 | OK |
| Waste: counted + debris + shredding = all pounds in file | 2858180 | 2858180 | 0 | OK |
| 2024 RMW share agrees to plan baseline, 14.0% | 0.14 | 0.14 | 0 | OK |
| 2024 RMW lb per patient day agrees to plan, 2.14 | 2.14 | 2.14 | 0 | OK |
| 2024 kg CO2e per case agrees to plan, 134 | 134 | 134 | 0 | OK |
| Purchase file: all dollars are picked up | 133852 | 133852 | 0 | OK |
| Purchase file: quantity x price = extended | 133852 | 133852 | 0 | OK |
| CO2e drivers add to 2025 | 481274 | 481274 | 0 | OK |
| Vendor units agree to statement total | 21765 | 21765 | 0 | OK |
| Vendor savings agree to statement total | 323593 | 323593 | 0 | OK |
| Vendor savings recompute as units x (list - price) | 323593 | 323593 | 0 | OK |
| New units: every row matched | 11211 | 11211 | 0 | OK |
| Contract price found for all 72 rows | 72 | 72 | 0 | OK |
| Savings by device add to total | 163439 | 163439 | 0 | OK |
| Savings by hospital add to total | 163439 | 163439 | 0 | OK |
| SUS-03 costs by hospital add to ledger | 13710 | 13710 | 0 | OK |
| SUS-02 costs by hospital add to ledger | 29540.5 | 29540.5 | 0 | OK |
| Lines that fail | 0 |   |   |   |

… (13 more sheets in the original file: src Electric, src Gas, src Degree days, src Infusion, src Utility notes, src Waste, src Patient days, src Cases, src Purchases, src Vendor stmt, src Contract, src OEM units, src Ledger)

## Sustainability\_Program\_Memo\_2025.docx

[Open the file](output/Sustainability_Program_Memo_2025.docx) · Word document, 116 KB

**To:** Operations Council **From:** Charlotte Alvarez, Chief Sustainability Officer **Date:** February 23, 2026

**For:** decision at the Thursday, February 26 meeting

**I recommend keeping one program, fixing three and ending none.** Together they saved about \$315,000 against \$108,000 of program cost, a net of \$207,000. No program met every target in the plan. Most of the shortfalls trace to specific steps that were late or never done. Please approve the changes listed on page 2.

[TABLE]

Net is after 2025 program cost. The 2026 estimates assume the page 2 changes are made on time.

#### Building energy tune-up (Leitchfield only)

**Program or weather?** The meters hide the saving. Since 2023, metered electricity fell 4.1% and gas 1.0%, but 2025 had 20% more cooling degree days and 13% more heating degree days, and the Infusion Center joined the main meter in July. With weather and the Infusion Center taken out, the upgrades cut electricity 9.8% and gas 6.6%. The electricity pass is narrow, within the error of the weather adjustment.

**Why gas missed.** Gas savings ran 13.4% through April and 1.0% after. On April 29 and 30, humidity alarms in two operating rooms led a technician to put four air handlers on manual at 55 F with night setback off. Only one of them, AHU-5, serves the operating rooms. Its sensor was reading about 9 points high and was replaced October 7, but as of December 18 all four were still on manual. Kestrel, the fault detection vendor, had flagged it twice by June. I estimate the lost gas at \$13,000 to \$22,000 for 2025, and \$6,000 to \$7,000 in December alone.

The savings come from the \$412,000 of upgrades finished in 2024, which is not charged here. The program pays to protect them.

#### Red bag waste reduction

**Program or patient volume?** The program. Patient days rose 2.4%, which alone would have added about 4,400 lb of regulated medical waste. Fewer pounds per patient day removed about 53,800 lb. Leitchfield fell as each unit was switched over and has held near 8% since. Hardinsburg is the comparison: its 18 bins never left the storeroom, its training was canceled twice, and its share barely moved. Morgantown fell below 10% by spring, then lost it all after its Environmental Services (EVS) lead left in June.

**Net.** It lost money in its first year, but about \$25,000 of the cost was one-time: bins, training and printing.

(picture: Line chart of monthly regulated medical waste share in 2025. Leitchfield falls to about 8 percent and holds. Morgantown falls to 9 percent by May and returns to 15 percent. Hardinsburg stays near 12 percent.)

#### How the hospitals differ

|                                                            | **Leitchfield**   | **Hardinsburg**     | **Morgantown**     |
|------------------------------------------------------------|-------------------|---------------------|--------------------|
| **Regulated waste share of total: 2024, Q2 2025, Q4 2025** | 14.1%, 8.6%, 8.0% | 12.7%, 12.7%, 12.3% | 15.3%, 9.4%, 15.1% |
| **Red bag cost avoided**                                   | \$22,137          | \$115               | \$1,669            |
| **Anesthetic gas, kg CO2e per case: 2024 to 2025**         | 129 to 87 (-32%)  | 186 to 49 (-73%)    | No operating rooms |
| **Anesthetic gas, purchase cost saved**                    | \$15,110          | \$540               | No operating rooms |
| **Devices, saved before program cost (reprocessed share)** | \$146,464 (66%)   | \$12,491 (68%)      | \$4,483 (67%)      |

Each hospital is measured against its own 2024 rate, so dollars can differ slightly from the system totals.

#### Anesthetic gas reduction (Leitchfield and Hardinsburg)

**Program or volume?** The measure is per case, so the rise from 5,488 to 5,727 cases is already out. Emissions fell from 134 to 84 kg per case. Dropping desflurane took off 21 kg and cutting nitrous oxide took off 30; the extra sevoflurane added 1 kg. **Why it missed.** Leitchfield’s nitrous manifold ran until November 14, 4.5 months late, because valve drawings were wrong and the verifier could not return until fall. On time, I estimate the year would have ended near 58%, just short of target. Both actions are now complete. At current purchasing, 2026 should run about 90% below 2024, though that rests on one full month of Leitchfield data.

#### Device reprocessing

**Net.** It finished \$12,400 short. The vendor’s statement shows \$323,593 saved, but that is against list price. Against what we pay, it is \$163,439. **Program or volume?** There is no 2024 baseline. Each saving is a reprocessed unit bought in place of a new one, so the program made it, but the total moves with how many devices we use.

**Two problems.** Since July 1 a new pulse oximeter sensor costs us \$7.85 and a reprocessed one \$8.75, and we bought 4,883 reprocessed ones after that date, \$4,395 more than new ones would have cost. At the old price the program would have netted \$157,000. Buying new means throwing more away, so the vendor should get one chance to beat the price. Also, ultrasonic shears and vessel sealers save the most per unit (\$179 and \$187), but only 29% and 34% are reprocessed. Leitchfield’s preference cards list only the new item. We also collect only 37% and 43% of those used, and need about 60% to reach half, so fixing the cards is not enough. If nothing changes, the 2026 net falls to about \$117,000.

#### What changes in 2026

| **Program**        | **Change**                                                                                                                     | **Who**                                           | **By** | **Test**                                                                                     |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|--------|----------------------------------------------------------------------------------------------|
| **Energy**         | Put AHU-3, 4 and 6 back on automatic.                                                                                          | Gary Luna                                         | Mar 6  | Confirmed on the BAS trend                                                                   |
|                    | Put AHU-5 back on automatic after two weeks of in-range operating room humidity on the new sensor.                             | Gary Luna, with Dr. Aaron Jackson’s agreement     | Mar 27 | Gas 10% below adjusted 2023 in April and Q4. If not, do not renew Kestrel (\$35,400 a year). |
|                    | Any manual override gets an end date. Faults open 30 days come to me.                                                          | Gary Luna                                         | Mar 6  | Monthly fault list                                                                           |
| **Red bag**        | Hardinsburg: place the 18 bins and train every unit, clear of survey week and flu clinic.                                      | Bryan Carter, Otis Thompson                       | Apr 30 | 11% or less in Q4. If April 30 is missed, back to council.                                   |
|                    | Morgantown: take cans back out of patient rooms, retrain, name a backup lead.                                                  | Otis Thompson, new EVS lead                       | Mar 31 | 11% or less from Q2 on                                                                       |
|                    | Move two of Leitchfield’s four bin audits, one to each other hospital.                                                         | Otis Thompson                                     | Mar 31 | Same contract cost                                                                           |
| **Anesthetic gas** | No change to the program. Block orders for desflurane and large (H) nitrous cylinders; set the target at 85% below 2024.       | Dr. Aaron Jackson                                 | Mar 13 | Monthly kg CO2e per case                                                                     |
| **Devices**        | Buy new pulse oximeter sensors unless the vendor beats \$7.85. They are 46% of units collected, so reopen the service fee too. | Leticia George                                    | Mar 13 | No reprocessed unit costs more than new                                                      |
|                    | Add reprocessed shears and sealers to preference cards. Check every operating room’s collection bin weekly.                    | Leticia George, with Dr. Jackson for the surgeons | Mar 31 | 50% of each reprocessed by June 30                                                           |

**Budgets** stay at \$123,000 in total. Red bag needs about \$8,400 of its \$36,000; a full year with all three hospitals working is worth only about \$35,000. Anesthetic gas has no 2026 cost identified against its \$15,000. I suggest leaving both balances unspent unless a lead brings a case.
