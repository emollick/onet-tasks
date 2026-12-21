# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PCC\_pilot\_analysis\_workbook.xlsx

[Open the file](output/PCC_pilot_analysis_workbook.xlsx) · Excel workbook, 661 KB

**Sheet: Read me**

| Predictive cruise pilot: analysis workbook |   |
|---|---|
| Supports the report to the Equipment Council, September 29, 2026. Pilot plan VTR-2026-014, Rev B. |   |
| To change the diesel price | Go to Inputs and change the yellow cell. Lane tests, Lane budget, Diesel price and What if all recalculate. |
| Colors | Yellow cell: the diesel price. Blue text: typed-in input, with its source beside it. Black text: formula, or a result carried in from the statistical analysis where the sheet says so. |
| Units | Miles, US gallons, pounds, degrees F. Leg filter also keeps the metric values from the export and converts them by formula. |
| Sheet | What it holds |
| Inputs | Diesel price, supplier prices, planning values, Council limits, and the pilot savings used for every lane |
| Lane tests | The 18 lanes, worked per tractor: miles, gallons, dollars, payback, running time and the three tests |
| Lane budget | The same lanes multiplied by the number of capable tractors: what to spend and what comes back |
| Diesel price | Payback for every lane at 13 diesel prices |
| What if | Payback for every lane if the fuel saving turns out lower or higher than the pilot average |
| Pilot results | Fuel, running time, braking and cruise use from the pilot, with 95 percent confidence intervals and alternative analyses |
| Drivers | Use of predictive cruise by driver, and fuel saving by tractor |
| Checks | Reconciliations, and a live regression that reproduces the fuel savings from the pilot data |
| Leg filter | All 1,040 exported legs, with the five exclusion rules applied by formula |
| Fuel by terrain | The 953 legs kept, split by terrain class (two rows per leg). This is the data behind the savings |
| How a lane figure is built |   |
| Step 1 | Round trips per tractor per year = round trips per week x operating weeks / all tractors assigned to the lane, capable or not. (Planning values: the work is shared evenly.) |
| Step 2 | Miles in each terrain class per tractor per year = one-way miles x 2 x round trips per tractor. |
| Step 3 | Gallons saved = miles in the class x credited saving in gallons per 100 miles / 100. Flat miles are credited at zero because the pilot did not show a saving there at 95 percent confidence. |
| Step 4 | Payback in months = activation price / (gallons saved x diesel price - yearly service charge) x 12. |
| Step 5 | A lane gets predictive cruise when it passes all three Council tests. The budget then counts only the predictive-capable tractors. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Change the yellow cell to test another diesel price. Everything else traces to the source shown. |   |   |   |   |   |
| Prices and planning values |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| Diesel price | 3.92 | \$/gal | FY27 budget, net of fuel tax credits. J. Sanders, 09/02/2026 (Planning values tab) |   |   |
| Gradeline activation, one time | 1240 | \$ per tractor | Halvorsen quotation Q-26-3381, item 1. Valid through December 31, 2026. Sales tax not included |   |   |
| Map and connectivity service | 15.5 | \$ per tractor-month | Halvorsen quotation Q-26-3381, item 2. Billed yearly |   |   |
| Operating weeks per year | 51 | weeks | Planning values tab |   |   |
| Payback limit | 18 | months | Pilot plan section 7, test 3 |   |   |
| Running time limit | 0.01 | longer, at most | Pilot plan section 7, test 2 |   |   |
| Service charge per tractor per year | 186 | \$ | Formula |   |   |
| Yearly fuel dollars a tractor must save to pass test 3 | 1012.67 | \$ | Formula: activation / 1.5 years + service |   |   |
| Yearly gallons a tractor must save to pass test 3 | 258.333 | gallons | Formula: dollars above / diesel price |   |   |
| Fuel saving by terrain class, gallons per 100 miles (from the pilot, as driven) |   |   |   |   |   |
| Terrain class | Measured saving | 95% low | 95% high | Credited saving | Rule |
| Flat | 0.026 | -0.019 | 0.07 | 0 | Test 1: credited only if the whole 95 percent interval is above zero. Figures are from Pilot results, rounded to three decimals. |
| Rolling | 0.317 | 0.272 | 0.361 | 0.317 | Test 1: credited only if the whole 95 percent interval is above zero. Figures are from Pilot results, rounded to three decimals. |
| Mountain | 0.587 | 0.487 | 0.687 | 0.587 | Test 1: credited only if the whole 95 percent interval is above zero. Figures are from Pilot results, rounded to three decimals. |
| Running time by terrain class, seconds per mile (from the pilot) |   |   |   |   |   |
| Terrain class | Change with feature on | 95% low | 95% high | Time with feature off | Change used for lanes |
| Flat | -0.051 | -0.249 | 0.148 | 58.15 | 0 |
| Rolling | 0.211 | 0.025 | 0.398 | 58.11 | 0.211 |
| Mountain | 0.371 | 0.148 | 0.595 | 61.21 | 0.371 |
| Rule: where the 95 percent interval includes zero, the change is taken as zero. On flat road that is slightly cautious, since the measured change was a small gain. |   |   |   |   |   |

**Sheet: Lane tests**

| The 18 lanes against the three Council tests, per tractor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are from S. Andrews, Linehaul Planning, 09/09/2026. All other columns are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | One-way miles |   |   |   | Lane work |   |   | Per tractor per year: trips and miles |   |   |   | Per tractor per year: fuel and payback |   |   |
| Lane | Terminals | Flat | Rolling | Mountain | Total | Round trips per week | Tractors assigned | Of those, capable | Round trips | Flat miles | Rolling miles | Mountain miles | Gallons saved | Fuel saved, \$ | Service, \$ |
| FTW-RIC | Fort Wayne IN - Richfield OH | 158 | 55 | 0 | 213 | 45 | 9 | 9 | 255 | 80580 | 28050 | 0 | 88.9185 | 348.56 | 186 |
| FTW-LOU | Fort Wayne IN - Louisville KY | 148 | 73 | 0 | 221 | 40 | 8 | 8 | 255 | 75480 | 37230 | 0 | 118.019 | 462.635 | 186 |
| CIN-KNX | Sharonville OH - Knoxville TN | 0 | 135 | 126 | 261 | 60 | 12 | 12 | 255 | 0 | 68850 | 64260 | 595.461 | 2334.21 | 186 |
| FTW-CHH | Fort Wayne IN - Chicago Heights IL | 146 | 0 | 0 | 146 | 90 | 12 | 9 | 382.5 | 111690 | 0 | 0 | 0 | 0 | 186 |
| FTW-ROM | Fort Wayne IN - Romulus MI | 138 | 17 | 0 | 155 | 50 | 7 | 7 | 364.286 | 100543 | 12385.7 | 0 | 39.2627 | 153.91 | 186 |
| FTW-GRR | Fort Wayne IN - Grand Rapids MI | 118 | 54 | 0 | 172 | 35 | 6 | 4 | 297.5 | 70210 | 32130 | 0 | 101.852 | 399.26 | 186 |
| FTW-CIN | Fort Wayne IN - Sharonville OH | 121 | 42 | 0 | 163 | 70 | 10 | 10 | 357 | 86394 | 29988 | 0 | 95.062 | 372.643 | 186 |
| IND-PNB | Indianapolis IN - Pontoon Beach IL | 187 | 48 | 0 | 235 | 55 | 11 | 8 | 255 | 95370 | 24480 | 0 | 77.6016 | 304.198 | 186 |
| IND-NSH | Indianapolis IN - Nashville TN | 78 | 174 | 36 | 288 | 50 | 10 | 10 | 255 | 39780 | 88740 | 18360 | 389.079 | 1525.19 | 186 |
| CMH-CRW | Columbus OH - Charleston WV | 58 | 66 | 38 | 162 | 40 | 5 | 5 | 408 | 47328 | 53856 | 31008 | 352.74 | 1382.74 | 186 |
| CRW-CLT | Charleston WV - Charlotte NC | 14 | 92 | 157 | 263 | 30 | 6 | 6 | 255 | 7140 | 46920 | 80070 | 618.747 | 2425.49 | 186 |
| KNX-ATL | Knoxville TN - Atlanta GA | 12 | 148 | 54 | 214 | 45 | 9 | 6 | 255 | 6120 | 75480 | 27540 | 400.931 | 1571.65 | 186 |
| RIC-CAR | Richfield OH - Carlisle PA | 8 | 142 | 143 | 293 | 75 | 15 | 15 | 255 | 4080 | 72420 | 72930 | 657.67 | 2578.07 | 186 |
| RIC-NST | Richfield OH - New Stanton PA | 21 | 83 | 24 | 128 | 50 | 5 | 5 | 510 | 21420 | 84660 | 24480 | 412.07 | 1615.31 | 186 |
| RIC-BUF | Richfield OH - Buffalo NY | 139 | 74 | 0 | 213 | 40 | 8 | 5 | 255 | 70890 | 37740 | 0 | 119.636 | 468.972 | 186 |
| CAR-SBR | Carlisle PA - South Brunswick NJ | 41 | 112 | 14 | 167 | 80 | 10 | 10 | 408 | 33456 | 91392 | 11424 | 356.772 | 1398.54 | 186 |
| PNB-KCY | Pontoon Beach IL - Kansas City MO | 44 | 207 | 0 | 251 | 50 | 10 | 7 | 255 | 22440 | 105570 | 0 | 334.657 | 1311.86 | 186 |
| CHH-OAK | Chicago Heights IL - Oak Creek WI | 93 | 11 | 0 | 104 | 60 | 6 | 3 | 510 | 94860 | 11220 | 0 | 35.5674 | 139.424 | 186 |
| Total |   |   |   |   |   | 965 | 159 | 139 |   |   |   |   |   |   |   |
| Round trips per tractor use all tractors assigned to the lane, because older tractors take an equal share of the trips. Only the capable ones are counted in the budget. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test 1 is read as: the lane has miles in at least one terrain class where the pilot showed a saving. FTW-CHH is all flat, so nothing can be credited to it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Never" means the yearly service charge is more than the fuel saved. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Miles on the three pilot lanes are the whole-mile figures from the lane list. The pilot plan has them to a tenth (213.3, 221.2 and 261.0). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lane budget**

| What it costs and what it saves in a year, by lane |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Per-tractor figures from Lane tests times the predictive-capable tractors. A full year with every capable tractor running. Before sales tax. |   |   |   |   |   |   |   |   |   |   |
| Lane | Terminals | Gets it in FY27? | Capable tractors | Activation, one time, \$ | Service, per year, \$ | Gallons saved per year | Diesel saved per year, \$ | Net in first year, \$ | Net in each later year, \$ | Payback, months |
| FTW-RIC | Fort Wayne IN - Richfield OH | No | 9 | 11160 | 1674 | 800.266 | 3137.04 | -9696.96 | 1463.04 | 91.5351 |
| FTW-LOU | Fort Wayne IN - Louisville KY | No | 8 | 9920 | 1488 | 944.153 | 3701.08 | -7706.92 | 2213.08 | 53.7893 |
| CIN-KNX | Sharonville OH - Knoxville TN | Yes | 12 | 14880 | 2232 | 7145.53 | 28010.5 | 10898.5 | 25778.5 | 6.9267 |
| FTW-CHH | Fort Wayne IN - Chicago Heights IL | No | 9 | 11160 | 1674 | 0 | 0 | -12834 | -1674 | Never |
| FTW-ROM | Fort Wayne IN - Romulus MI | No | 7 | 8680 | 1302 | 274.839 | 1077.37 | -8904.63 | -224.631 | Never |
| FTW-GRR | Fort Wayne IN - Grand Rapids MI | No | 4 | 4960 | 744 | 407.408 | 1597.04 | -4106.96 | 853.041 | 69.7739 |
| FTW-CIN | Fort Wayne IN - Sharonville OH | No | 10 | 12400 | 1860 | 950.62 | 3726.43 | -10533.6 | 1866.43 | 79.7244 |
| IND-PNB | Indianapolis IN - Pontoon Beach IL | No | 8 | 9920 | 1488 | 620.813 | 2433.59 | -8974.41 | 945.586 | 125.89 |
| IND-NSH | Indianapolis IN - Nashville TN | Yes | 10 | 12400 | 1860 | 3890.79 | 15251.9 | 991.897 | 13391.9 | 11.1112 |
| CMH-CRW | Columbus OH - Charleston WV | Yes | 5 | 6200 | 930 | 1763.7 | 6913.71 | -216.287 | 5983.71 | 12.4338 |
| CRW-CLT | Charleston WV - Charlotte NC | Yes | 6 | 7440 | 1116 | 3712.48 | 14552.9 | 5996.94 | 13436.9 | 6.6444 |
| KNX-ATL | Knoxville TN - Atlanta GA | Yes | 6 | 7440 | 1116 | 2405.59 | 9429.91 | 873.907 | 8313.91 | 10.7386 |
| RIC-CAR | Richfield OH - Carlisle PA | Yes | 15 | 18600 | 2790 | 9865.06 | 38671 | 17281 | 35881 | 6.2206 |
| RIC-NST | Richfield OH - New Stanton PA | Yes | 5 | 6200 | 930 | 2060.35 | 8076.57 | 946.568 | 7146.57 | 10.4106 |
| RIC-BUF | Richfield OH - Buffalo NY | No | 5 | 6200 | 930 | 598.179 | 2344.86 | -4785.14 | 1414.86 | 52.5846 |
| CAR-SBR | Carlisle PA - South Brunswick NJ | Yes | 10 | 12400 | 1860 | 3567.72 | 13985.4 | -274.556 | 12125.4 | 12.2717 |
| PNB-KCY | Pontoon Beach IL - Kansas City MO | Yes | 7 | 8680 | 1302 | 2342.6 | 9182.99 | -799.015 | 7880.99 | 13.2166 |
| CHH-OAK | Chicago Heights IL - Oak Creek WI | No | 3 | 3720 | 558 | 106.702 | 418.273 | -3859.73 | -139.727 | Never |
| Lanes that pass (recommended) |   |   | 76 | 94240 | 14136 | 36753.8 | 144075 | 35698.9 | 129939 | 8.7032 |
| Lanes that do not pass |   |   | 63 | 78120 | 11718 | 4702.98 | 18435.7 | -71402.3 | 6717.68 | 139.548 |
| All 18 lanes, for comparison |   |   | 139 | 172360 | 25854 | 41456.8 | 162511 | -35703.4 | 136657 | 15.1352 |
| How sure the recommended total is (pilot sampling error only) |   |   |   |   |   |   |   |   |   |   |
| Measure |   |   | Estimate | 95% low | 95% high |   |   |   |   |   |
| Rolling miles per year on recommended tractors, hundreds |   |   | 58797.9 |   |   |   |   |   |   |   |
| Mountain miles per year on recommended tractors, hundreds |   |   | 30860.1 |   |   |   |   |   |   |   |
| Gallons saved per year |   |   | 36753.8 | 32167.4 | 41340.3 |   |   |   |   |   |
| Diesel saved per year, \$ |   |   | 144075 | 126096 | 162054 |   |   |   |   |   |
| Half-width of the interval, gallons |   |   | 4586.45 |   |   |   |   |   |   |   |
| The interval covers the pilot measurement only. It does not cover differences in drivers, traffic or season between the pilot lanes and the others. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Diesel price**

| Payback in months at other diesel prices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Uses the gallons saved in Lane tests. Change any price in row 4. Green cells pass the 18-month test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lane | Gallons saved per tractor | 2.5 | 2.75 | 3 | 3.25 | 3.5 | 3.75 | 4 | 4.25 | 4.5 | 4.75 | 5 | 5.25 | 5.5 |
| FTW-RIC | 88.9185 | 409.96 | 254.246 | 184.26 | 144.487 | 118.836 | 100.919 | 87.6976 | 77.5389 | 69.4894 | 62.954 | 57.5423 | 52.9873 | 49.1005 |
| FTW-LOU | 118.019 | 136.454 | 107.396 | 88.5412 | 75.3181 | 65.5314 | 57.9955 | 52.0141 | 47.1511 | 43.1197 | 39.7234 | 36.823 | 34.3173 | 32.1309 |
| CIN-KNX | 595.461 | 11.4229 | 10.2513 | 9.2978 | 8.5065 | 7.8394 | 7.2693 | 6.7764 | 6.3462 | 5.9673 | 5.6312 | 5.3308 | 5.0609 | 4.817 |
| FTW-CHH | 0 | Never | Never | Never | Never | Never | Never | Never | Never | Never | Never | Never | Never | Never |
| FTW-ROM | 39.2627 | Never | Never | Never | Never | Never | Never | Never | Never | Never | 29885.9 | 1442.76 | 739.223 | 496.912 |
| FTW-GRR | 101.852 | 216.814 | 158.141 | 124.46 | 102.607 | 87.2818 | 75.9395 | 67.2061 | 60.2743 | 54.6387 | 49.9668 | 46.031 | 42.6699 | 39.7663 |
| FTW-CIN | 95.062 | 288.066 | 197.294 | 150.021 | 121.023 | 101.42 | 87.2818 | 76.6032 | 68.2527 | 61.5439 | 56.0358 | 51.4328 | 47.5285 | 44.1752 |
| IND-PNB | 77.6016 | 1859.07 | 542.979 | 317.916 | 224.756 | 173.82 | 141.706 | 119.608 | 103.472 | 91.1724 | 81.4862 | 73.6604 | 67.2061 | 61.7918 |
| IND-NSH | 389.079 | 18.9145 | 16.8332 | 15.1645 | 13.7969 | 12.6555 | 11.6885 | 10.8588 | 10.1391 | 9.5089 | 8.9524 | 8.4575 | 8.0144 | 7.6154 |
| CMH-CRW | 352.74 | 21.3839 | 18.9787 | 17.0599 | 15.4934 | 14.1905 | 13.0896 | 12.1473 | 11.3316 | 10.6185 | 9.9898 | 9.4314 | 8.9322 | 8.4831 |
| CRW-CLT | 618.747 | 10.9342 | 9.8182 | 8.9089 | 8.1537 | 7.5166 | 6.9718 | 6.5007 | 6.0892 | 5.7267 | 5.4049 | 5.1174 | 4.8589 | 4.6253 |
| KNX-ATL | 400.931 | 18.228 | 16.2346 | 14.6342 | 13.3211 | 12.2242 | 11.2942 | 10.4957 | 9.8026 | 9.1955 | 8.6591 | 8.1819 | 7.7545 | 7.3695 |
| RIC-CAR | 657.67 | 10.2045 | 9.1705 | 8.3268 | 7.6252 | 7.0326 | 6.5256 | 6.0867 | 5.7031 | 5.365 | 5.0648 | 4.7964 | 4.555 | 4.3367 |
| RIC-NST | 412.07 | 17.6267 | 15.7096 | 14.1686 | 12.9029 | 11.8448 | 10.9471 | 10.1759 | 9.5062 | 8.9192 | 8.4005 | 7.9388 | 7.5252 | 7.1525 |
| RIC-BUF | 119.636 | 131.577 | 104.057 | 86.0576 | 73.3669 | 63.938 | 56.6567 | 50.8643 | 46.1464 | 42.2294 | 38.9254 | 36.1008 | 33.6585 | 31.5256 |
| CAR-SBR | 356.772 | 21.0786 | 18.7141 | 16.8266 | 15.2849 | 14.0021 | 12.9179 | 11.9895 | 11.1856 | 10.4828 | 9.863 | 9.3125 | 8.8201 | 8.3772 |
| PNB-KCY | 334.657 | 22.8697 | 20.264 | 18.1914 | 16.5034 | 15.102 | 13.92 | 12.9096 | 12.036 | 11.2731 | 10.6012 | 10.0048 | 9.472 | 8.993 |
| CHH-OAK | 35.5674 | Never | Never | Never | Never | Never | Never | Never | Never | Never | Never | Never | 20415.7 | 1546.66 |
| Lanes passing |   | 4 | 6 | 8 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| Capable tractors |   | 38 | 54 | 69 | 76 | 76 | 76 | 76 | 76 | 76 | 76 | 76 | 76 | 76 |

**Sheet: What if**

| Payback in months if the fuel saving is lower or higher than the pilot average |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| At the diesel price on Inputs. Savings in rows 6 to 8 are gallons per 100 miles. Blue cells can be changed. |   |   |   |   |   |   |   |
|   | Pilot average (used) | Low end of 95% interval | High end of 95% interval, flat included | Measured flat saving credited too | Mountain saving as low as tractor 61430 | Every tractor saves as little as the lowest pilot tractor | Low end if only whole tractors count as evidence |
| Flat saving | 0 | 0 | 0.07 | 0.026 | 0 | 0 | 0 |
| Rolling saving | 0.317 | 0.272 | 0.361 | 0.317 | 0.317 | 0.178 | 0.254 |
| Mountain saving | 0.587 | 0.487 | 0.687 | 0.587 | 0.312 | 0.312 | 0.021 |
| Lane | Payback, months | Payback, months | Payback, months | Payback, months | Payback, months | Payback, months | Payback, months |
| FTW-RIC | 91.5351 | 131.588 | 34.4402 | 60.8122 | 91.5351 | 1530.6 | 159.506 |
| FTW-LOU | 53.7893 | 70.5343 | 27.155 | 42.0857 | 53.7893 | 201.691 | 80.5667 |
| CIN-KNX | 6.9267 | 8.3838 | 5.9074 | 6.9267 | 10.2234 | 13.7735 | 26.9358 |
| FTW-CHH | Never | Never | 123.509 | Never | Never | Never | Never |
| FTW-ROM | Never | Never | 56.1166 | 211.414 | Never | Never | Never |
| FTW-GRR | 69.7739 | 95.0295 | 32.2543 | 52.2438 | 69.7739 | 389.628 | 111.118 |
| FTW-CIN | 79.7244 | 111.257 | 31.2979 | 54.169 | 79.7244 | 640.158 | 132.167 |
| IND-PNB | 125.89 | 198.359 | 35.2509 | 69.081 | 125.89 | Never | 257.696 |
| IND-NSH | 11.1112 | 13.3972 | 8.8922 | 10.7847 | 13.0381 | 22.6228 | 20.8789 |
| CMH-CRW | 12.4338 | 15.1807 | 9.6557 | 11.952 | 17.2526 | 26.15 | 39.5998 |
| CRW-CLT | 6.6444 | 8.0745 | 5.6069 | 6.6229 | 10.8113 | 13.2777 | 42.8711 |
| KNX-ATL | 10.7386 | 13.0008 | 9.0699 | 10.6905 | 13.6668 | 21.9633 | 25.2971 |
| RIC-CAR | 6.2206 | 7.5211 | 5.2877 | 6.2098 | 9.2659 | 12.2845 | 25.0039 |
| RIC-NST | 10.4106 | 12.5674 | 8.6008 | 10.254 | 12.7679 | 21.1326 | 21.9762 |
| RIC-BUF | 52.5846 | 68.7619 | 27.4241 | 41.8891 | 52.5846 | 192.411 | 78.4109 |
| CAR-SBR | 12.2717 | 14.7832 | 9.8755 | 11.9361 | 13.659 | 25.1599 | 20.2897 |
| PNB-KCY | 13.2166 | 15.836 | 10.8651 | 12.9535 | 13.2166 | 27.0238 | 17.1995 |
| CHH-OAK | Never | Never | 63.8428 | 296.973 | Never | Never | Never |
| Lanes passing | 9 | 9 | 9 | 9 | 9 | 3 | 1 |
| Recommended tractors together (lanes marked Yes on Lane tests) |   |   |   |   |   |   |   |
| Gallons saved per year | 36753.8 | 31021.9 | 43388.7 | 37111 | 28267.3 | 20094.4 | 15582.7 |
| Net saving per year, \$ | 129939 | 107470 | 155948 | 131339 | 96671.8 | 64634 | 46948.3 |
| Payback, months | 8.7032 | 10.5228 | 7.2517 | 8.6104 | 11.6981 | 17.4967 | 24.0878 |
| Lowest pilot tractors: 61421 on rolling road, 61430 on mountain road. See Drivers. |   |   |   |   |   |   |   |
| Last column: treats each tractor, not each tractor-week, as one piece of evidence. Only three tractors ran mountain road, so that interval is very wide. |   |   |   |   |   |   |   |

**Sheet: Pilot results**

| Pilot results with 95 percent confidence intervals |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Carried in from the statistical analysis. The fuel savings are reproduced live on Checks. Positive fuel figures are savings. |   |   |   |   |   |   |   |   |
| Fuel saving by terrain class |   |   |   |   |   |   |   |   |
| Terrain class | Saving, gal per 100 mi | 95% low | 95% high | Fuel with feature off, gal per 100 mi | Saving, % | 95% low | 95% high | Tractor-weeks |
| Flat | 0.0256 | -0.0188 | 0.07 | 13.4762 | 0.0019 | -0.0014 | 0.0052 | 72 |
| Rolling | 0.3166 | 0.2717 | 0.3615 | 14.5971 | 0.0217 | 0.0186 | 0.0248 | 107 |
| Mountain | 0.587 | 0.4868 | 0.6872 | 17.1243 | 0.0343 | 0.0284 | 0.0401 | 35 |
| Fuel saving over each pilot lane, end to end |   |   |   |   |   |   |   |   |
| Lane | Saving, gal per 100 mi | 95% low | 95% high | Fuel with feature off, gal per 100 mi | Saving, % | 95% low | 95% high | Saving before adjustment, % |
| FTW-RIC | 0.0905 | 0.0273 | 0.1537 | 13.657 | 0.0066 | 0.002 | 0.0113 | 0.0119 |
| FTW-LOU | 0.1189 | 0.0533 | 0.1846 | 13.8086 | 0.0086 | 0.0039 | 0.0134 | 0.0041 |
| CIN-KNX | 0.4794 | 0.4084 | 0.5504 | 16.0861 | 0.0298 | 0.0254 | 0.0342 | 0.0255 |
| Running time |   |   |   |   |   |   |   |   |
| Terrain class or lane | Change, s per mile | 95% low | 95% high | Time with feature off, s per mile | Change, % | 95% low | 95% high |   |
| Flat | -0.0508 | -0.2492 | 0.1475 | 58.1504 | -0.0009 | -0.0043 | 0.0025 |   |
| Rolling | 0.2113 | 0.0249 | 0.3978 | 58.1107 | 0.0036 | 0.0004 | 0.0068 |   |
| Mountain | 0.3712 | 0.1478 | 0.5946 | 61.2127 | 0.0061 | 0.0024 | 0.0097 |   |
| FTW-RIC | -0.067 | -0.2983 | 0.1642 | 57.4788 | -0.0012 | -0.0052 | 0.0029 |   |
| FTW-LOU | 0.1 | -0.1231 | 0.3231 | 58.4731 | 0.0017 | -0.0021 | 0.0055 |   |
| CIN-KNX | 0.3327 | 0.1887 | 0.4768 | 60.1668 | 0.0055 | 0.0031 | 0.0079 |   |
| Service brake applications |   |   |   |   |   |   |   |   |
| Terrain class | Change, per 100 mi | 95% low | 95% high | Feature off, per 100 mi | Change, % |   |   |   |
| Flat | -0.1202 | -0.4835 | 0.243 | 7.9049 | -0.0152 |   |   |   |
| Rolling | -3.3752 | -3.927 | -2.8233 | 16.706 | -0.202 |   |   |   |
| Mountain | -8.0469 | -9.3367 | -6.7572 | 38.06 | -0.2114 |   |   |   |
| Fuel saving by geofenced segment |   |   |   |   |   |   |   |   |
| Segment | Saving, gal per 100 mi | 95% low | 95% high | Fuel with feature off, gal per 100 mi | Saving, % | Terrain class | % of miles at 1.5% grade or more |   |
| R1  US-24, Fort Wayne (I-469) to Napoleon OH | 0.0363 | -0.0441 | 0.1166 | 13.4361 | 0.0027 | Flat | 1.9 |   |
| R2  US-24, Napoleon OH to Maumee OH (I-80/90) | 0.0159 | -0.0543 | 0.086 | 13.557 | 0.0012 | Flat | 2.6 |   |
| R3  I-80/90, Exit 59 Maumee to Exit 118 Sandusky | 0.0077 | -0.077 | 0.0925 | 13.2757 | 0.0006 | Flat | 3.1 |   |
| R4  I-80/90, Exit 118 Sandusky to Exit 173 Richfield | 0.2903 | 0.1993 | 0.3813 | 14.3791 | 0.0202 | Rolling | 16.8 |   |
| L1  I-69, Fort Wayne (I-469) to Exit 234 Daleville | 0.028 | -0.0656 | 0.1215 | 13.3976 | 0.0021 | Flat | 2.4 |   |
| L2  I-69 / I-465, Exit 234 Daleville to I-65 Southport | 0.0564 | -0.0203 | 0.1331 | 13.9289 | 0.004 | Flat | 4 |   |
| L3  I-65, Southport to Exit 68 Columbus IN | 0.0183 | -0.0534 | 0.09 | 13.3041 | 0.0014 | Flat | 3.3 |   |
| L4  I-65, Exit 68 Columbus IN to Exit 29 Scottsburg | 0.3258 | 0.2266 | 0.4249 | 14.0562 | 0.0232 | Rolling | 14.2 |   |
| L5  I-65, Exit 29 Scottsburg to Louisville terminal | 0.2455 | 0.1539 | 0.337 | 14.6461 | 0.0168 | Rolling | 22.5 |   |
| K1  I-75, Sharonville OH to Exit 171 Walton KY | 0.4105 | 0.3227 | 0.4984 | 15.3463 | 0.0268 | Rolling | 24.9 |   |
| K2  I-75, Exit 171 Walton to Exit 126 Georgetown | 0.4072 | 0.331 | 0.4835 | 15.1081 | 0.027 | Rolling | 29.7 |   |
| K3  I-75, Exit 126 Georgetown to Exit 87 Richmond | 0.3134 | 0.2188 | 0.4079 | 14.9185 | 0.021 | Rolling | 26.3 |   |
| K4  I-75, Exit 87 Richmond to Exit 41 London | 0.5588 | 0.45 | 0.6676 | 16.5723 | 0.0337 | Mountain | 41.6 |   |
| K5  I-75, Exit 41 London to TN state line | 0.6379 | 0.5105 | 0.7652 | 16.942 | 0.0376 | Mountain | 44.8 |   |
| K6  I-75, TN state line to Exit 122 Norris | 0.567 | 0.4512 | 0.6828 | 17.9703 | 0.0316 | Mountain | 58.3 |   |
| K7  I-75, Exit 122 Norris to Knoxville terminal | 0.3886 | 0.3119 | 0.4653 | 15.0943 | 0.0257 | Rolling | 27.1 |   |
| Does the answer depend on the method? Fuel saving, gallons per 100 miles |   |   |   |   |   |   |   |   |
| Analysis | Flat | Rolling | Rolling 95% low | Rolling 95% high | Mountain | Mountain 95% low | Mountain 95% high |   |
| Main analysis | 0.0256 | 0.3166 | 0.2717 | 0.3615 | 0.587 | 0.4868 | 0.6872 |   |
| No adjustment for load and temperature | 0.0359 | 0.3002 | 0.2091 | 0.3912 | 0.4785 | 0.2715 | 0.6856 |   |
| Each pilot week given its own level as well | 0.0257 | 0.3136 | 0.2714 | 0.3558 | 0.5296 | 0.4702 | 0.5889 |   |
| Legs weighted by miles | 0.0253 | 0.3328 | 0.291 | 0.3745 | 0.5871 | 0.4869 | 0.6873 |   |
| Bid drivers only, relief nights dropped | 0.0226 | 0.3226 | 0.2771 | 0.3681 | 0.6139 | 0.5052 | 0.7226 |   |
| Regeneration legs put back in | 0.0365 | 0.3059 | 0.2606 | 0.3513 | 0.578 | 0.4865 | 0.6695 |   |
| All legs put back except the substitute tractor and the two mixed legs | 0.0422 | 0.3044 | 0.2606 | 0.3482 | 0.5895 | 0.4951 | 0.6839 |   |
| Tractor 61430 left out | 0.0256 | 0.3138 | 0.2638 | 0.3637 | 0.7376 | 0.6421 | 0.8331 |   |
| Tractor 61421 left out | 0.043 | 0.3349 | 0.2892 | 0.3806 | 0.587 | 0.4868 | 0.6873 |   |
| Interval based on whole tractors, not tractor-weeks | 0.0256 | 0.3166 | 0.2542 | 0.379 | 0.587 | 0.0215 | 1.1526 |   |
| Error terms used for the interval on the recommended total (Lane budget) |   |   |   |   |   |   |   |   |
| Variance of the rolling saving | 0.0005 |   |   |   |   |   |   |   |
| Variance of the mountain saving | 0.0024 |   |   |   |   |   |   |   |
| Covariance of the two | 0.0003 |   |   |   |   |   |   |   |
| t multiplier, 34 degrees of freedom | 2.0322 |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Drivers**

| Use of predictive cruise by driver, and fuel saving by tractor |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Shares of running time are live from Fuel by terrain. Savings are from the statistical analysis and include relief nights on that tractor. |   |   |   |   |   |   |   |   |
| Share of running time |   |   |   |   |   |   |   |   |
| Driver | Bid tractor | Lane | Predictive active, feature on |   |   | Standard cruise active, feature off |   |   |
|   |   |   | Flat | Rolling | Mountain | Flat | Rolling | Mountain |
| D-2207 | 61402 | FTW-RIC | 0.7908 | 0.7212 |   | 0.7826 | 0.7032 |   |
| D-1964 | 61407 | FTW-RIC | 0.8136 | 0.7627 |   | 0.8105 | 0.7184 |   |
| D-3015 | 61409 | FTW-RIC | 0.7942 | 0.7064 |   | 0.7838 | 0.6936 |   |
| D-2581 | 61415 | FTW-LOU | 0.7597 | 0.6833 |   | 0.7615 | 0.6602 |   |
| D-2740 | 61418 | FTW-LOU | 0.7841 | 0.7233 |   | 0.7819 | 0.6805 |   |
| D-1733 | 61421 | FTW-LOU | 0.6375 | 0.5777 |   | 0.712 | 0.6171 |   |
| D-2866 | 61427 | CIN-KNX |   | 0.7192 | 0.612 |   | 0.6896 | 0.4744 |
| D-1882 | 61430 | CIN-KNX |   | 0.653 | 0.2294 |   | 0.6161 | 0.2867 |
| D-3102 | 61434 | CIN-KNX |   | 0.7213 | 0.607 |   | 0.685 | 0.4712 |
| D-3340 | Relief | FTW lanes | 0.837 | 0.7623 |   | 0.8312 | 0.7216 |   |
| D-3291 | Relief | CIN-KNX |   | 0.7272 | 0.6296 |   | 0.6977 | 0.4836 |
| All drivers |   |   | 0.7695 | 0.6966 | 0.4769 | 0.7766 | 0.6728 | 0.4226 |
| Fuel saving by tractor, gallons per 100 miles |   |   |   |   |   |   |   |   |
| Tractor | Lane | Terrain | Saving | 95% low | 95% high | Saving, % |   |   |
| 61402 | FTW-RIC | Flat | 0.0619 | -0.0249 | 0.1486 | 0.0046 |   |   |
| 61402 | FTW-RIC | Rolling | 0.3334 | 0.1527 | 0.5141 | 0.0233 |   |   |
| 61407 | FTW-RIC | Flat | 0.0389 | -0.0771 | 0.1548 | 0.0029 |   |   |
| 61407 | FTW-RIC | Rolling | 0.3279 | 0.1748 | 0.4811 | 0.0228 |   |   |
| 61409 | FTW-RIC | Flat | -0.0424 | -0.1706 | 0.0858 | -0.0031 |   |   |
| 61409 | FTW-RIC | Rolling | 0.208 | 0.0513 | 0.3648 | 0.0144 |   |   |
| 61415 | FTW-LOU | Flat | 0.0649 | -0.0334 | 0.1631 | 0.0047 |   |   |
| 61415 | FTW-LOU | Rolling | 0.3085 | 0.1823 | 0.4347 | 0.0212 |   |   |
| 61418 | FTW-LOU | Flat | 0.0946 | 0.011 | 0.1781 | 0.0069 |   |   |
| 61418 | FTW-LOU | Rolling | 0.3753 | 0.2413 | 0.5093 | 0.0261 |   |   |
| 61421 | FTW-LOU | Flat | -0.0575 | -0.2043 | 0.0893 | -0.0043 |   |   |
| 61421 | FTW-LOU | Rolling | 0.1785 | 0.0098 | 0.3472 | 0.0126 |   |   |
| 61427 | CIN-KNX | Rolling | 0.4064 | 0.2841 | 0.5287 | 0.0271 |   |   |
| 61427 | CIN-KNX | Mountain | 0.7947 | 0.6486 | 0.9408 | 0.0468 |   |   |
| 61430 | CIN-KNX | Rolling | 0.3383 | 0.2569 | 0.4197 | 0.0221 |   |   |
| 61430 | CIN-KNX | Mountain | 0.3119 | 0.222 | 0.4018 | 0.0178 |   |   |
| 61434 | CIN-KNX | Rolling | 0.3979 | 0.2778 | 0.5181 | 0.0267 |   |   |
| 61434 | CIN-KNX | Mountain | 0.683 | 0.5454 | 0.8206 | 0.0406 |   |   |
| Average load and temperature by tractor, legs kept |   |   |   |   |   |   |   |   |
| Tractor | Load off, lb | Load on, lb | Temp off, F | Temp on, F |   |   |   |   |
| 61402 | 63710.9 | 62681.1 | 65.4512 | 66.7533 |   |   |   |   |
| 61407 | 63376.7 | 63062.2 | 66.3732 | 65.103 |   |   |   |   |
| 61409 | 63031.7 | 62356.7 | 65.4738 | 66.7909 |   |   |   |   |
| 61415 | 63442.7 | 63151.4 | 66.5288 | 65.5764 |   |   |   |   |
| 61418 | 62316.7 | 62330.5 | 65.2836 | 66.6721 |   |   |   |   |
| 61421 | 61710.9 | 63554.9 | 66.4025 | 65.4993 |   |   |   |   |
| 61427 | 63220 | 64240.8 | 68.0767 | 67.7613 |   |   |   |   |
| 61430 | 62253.8 | 62106.3 | 68.4596 | 67.7438 |   |   |   |   |
| 61434 | 62674.3 | 63220.9 | 68.1188 | 67.8552 |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every cell in the Result columns should read OK. |   |   |   |   |   |   |   |
| Reconciliation |   |   |   |   |   |   |   |
| Check | This workbook | Expected | Result |   |   |   |   |
| Legs in the export | 1040 | 1040 | OK |   |   |   |   |
| Legs kept | 953 | 953 | OK |   |   |   |   |
| Kept legs with the feature on | 469 | 469 | OK |   |   |   |   |
| Miles on kept legs: leg file against segment file | 220366 | 220366 | OK |   |   |   |   |
| Gallons on kept legs: leg file against segment file | 31872.5 | 31872.5 | OK |   |   |   |   |
| Lane miles add up to the lane list total | 3649 | 3649 | OK |   |   |   |   |
| Round trips per week, all lanes | 965 | 965 | OK |   |   |   |   |
| Tractors assigned, all lanes | 159 | 159 | OK |   |   |   |   |
| Capable tractors, all lanes | 139 | 139 | OK |   |   |   |   |
| Passing and failing lanes add to the total, \$ saved | 162511 | 162511 | OK |   |   |   |   |
| Why legs were left out |   |   |   |   |   |   |   |
| Rule | Legs breaking it | Breaking only this rule |   |   |   |   |   |
| Not one of the nine pilot tractors | 10 | 10 |   |   |   |   |   |
| Feature not in one setting for the whole leg | 2 | 2 |   |   |   |   |   |
| Data coverage under 95 percent | 21 | 4 |   |   |   |   |   |
| Distance more than 3 percent off | 26 | 9 |   |   |   |   |   |
| Active DPF regeneration | 47 | 45 |   |   |   |   |   |
| Legs left out (some break two rules) | 87 |   |   |   |   |   |   |
| Fuel saving reproduced live from Fuel by terrain, gallons per 100 miles |   |   |   |   |   |   |   |
| Terrain class | Adjusted: LINEST | Adjusted: Pilot results | Result | Unadjusted: total gallons / total miles, off less on |   |   |   |
| Flat | 0.0256 | 0.0256 | OK | 0.0336 |   |   |   |
| Rolling | 0.3166 | 0.3166 | OK | 0.321 |   |   |   |
| Mountain | 0.587 | 0.587 | OK | 0.5049 |   |   |   |
| LINEST regresses fuel on setting, weight and temperature after the average for each tractor, direction and class is taken out. It gives the saving, not the confidence interval. |   |   |   |   |   |   |   |
| The intervals were calculated in Python, because Excel has no built-in function for errors grouped by tractor-week. |   |   |   |   |   |   |   |
| Averages by terrain class, tractor and direction (used by the regression) |   |   |   |   |   |   |   |
| Terrain class | Tractor | Direction | Legs | Gal per 100 mi | On | Weight, 1,000 lb | Temp, F |
| Flat | 61402 | IN | 50 | 13.0418 | 0.52 | 59.1848 | 63.2012 |
| Flat | 61402 | OUT | 54 | 13.6827 | 0.5185 | 66.8719 | 68.8367 |
| Flat | 61407 | IN | 51 | 13.1124 | 0.5098 | 59.5992 | 62.9388 |
| Flat | 61407 | OUT | 55 | 13.6108 | 0.4909 | 66.5764 | 68.3338 |
| Flat | 61409 | IN | 56 | 13.2207 | 0.4643 | 58.7969 | 63.3843 |
| Flat | 61409 | OUT | 55 | 13.7776 | 0.4909 | 66.693 | 68.8705 |
| Flat | 61415 | IN | 54 | 13.7016 | 0.5185 | 62.1205 | 63.0867 |
| Flat | 61415 | OUT | 54 | 13.8351 | 0.5185 | 64.4628 | 68.9833 |
| Flat | 61418 | IN | 55 | 13.4841 | 0.4909 | 60.9594 | 63.2055 |
| Flat | 61418 | OUT | 53 | 13.6389 | 0.4906 | 63.739 | 68.8287 |
| Flat | 61421 | IN | 56 | 13.1288 | 0.4821 | 60.709 | 63.2654 |
| Flat | 61421 | OUT | 56 | 13.4222 | 0.5179 | 64.5569 | 68.6364 |
| Rolling | 61402 | IN | 50 | 13.513 | 0.52 | 59.1848 | 63.2012 |
| Rolling | 61402 | OUT | 54 | 14.7796 | 0.5185 | 66.8719 | 68.8367 |
| Rolling | 61407 | IN | 51 | 13.711 | 0.5098 | 59.5992 | 62.9388 |
| Rolling | 61407 | OUT | 55 | 14.7916 | 0.4909 | 66.5764 | 68.3338 |
| Rolling | 61409 | IN | 56 | 13.7065 | 0.4643 | 58.7969 | 63.3843 |
| Rolling | 61409 | OUT | 55 | 14.9627 | 0.4909 | 66.693 | 68.8705 |
| Rolling | 61415 | IN | 54 | 14.4201 | 0.5185 | 62.1205 | 63.0867 |
| Rolling | 61415 | OUT | 54 | 14.4493 | 0.5185 | 64.4628 | 68.9833 |
| Rolling | 61418 | IN | 55 | 14.1853 | 0.4909 | 60.9594 | 63.2055 |
| Rolling | 61418 | OUT | 53 | 14.1849 | 0.4906 | 63.739 | 68.8287 |
| Rolling | 61421 | IN | 56 | 13.8398 | 0.4821 | 60.709 | 63.2654 |
| Rolling | 61421 | OUT | 56 | 14.0273 | 0.5179 | 64.5569 | 68.6364 |
| Rolling | 61427 | IN | 50 | 14.3222 | 0.46 | 59.4926 | 65.2784 |
| Rolling | 61427 | OUT | 50 | 15.5297 | 0.46 | 67.8865 | 70.5848 |
| Rolling | 61430 | IN | 56 | 14.548 | 0.4821 | 58.6319 | 65.3 |
| Rolling | 61430 | OUT | 52 | 15.6054 | 0.4808 | 66.0068 | 71.1465 |
| Rolling | 61434 | IN | 49 | 14.2629 | 0.5102 | 58.8153 | 65.4322 |

… (7 more rows in the original file)

**Sheet: Leg filter**

| All exported legs and the five exclusion rules |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to N are the export as received. Rules are in pilot plan section 5. 1 = the leg breaks that rule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One-way miles: |   | FTW-RIC | 213.3 | FTW-LOU | 221.2 | CIN-KNX | 261 | km per mile | 1.6093 | L per gal | 3.7854 | kg per lb | 0.4536 |   |   |
| leg\_id | depart\_local | tractor | driver\_id | lane | direction | gcw\_kg | amb\_temp\_c | distance\_km | fuel\_l | run\_time\_s | pcc\_mode | regen\_active\_s | data\_coverage\_pct | Pilot week | Scheduled setting |
| LH418201 | 2026-06-01 20:55 | 61402 | D-2207 | FTW-RIC | OUT | 27010 | 17.7 | 343.18 | 104.85 | 12268 | ON | 0 | 99.7 | 1 | ON |
| LH418208 | 2026-06-02 01:26 | 61402 | D-2207 | FTW-RIC | IN | 23580 | 14.6 | 342.86 | 99.92 | 12154 | ON | 0 | 99.4 | 1 | ON |
| LH418214 | 2026-06-01 21:03 | 61407 | D-1964 | FTW-RIC | OUT | 30480 | 17 | 342.69 | 119.1 | 12113 | OFF | 0 | 99.3 | 1 | OFF |
| LH418216 | 2026-06-02 01:54 | 61407 | D-1964 | FTW-RIC | IN | 26590 | 14.6 | 343.44 | 104.23 | 12103 | OFF | 0 | 99.6 | 1 | OFF |
| LH418224 | 2026-06-01 20:18 | 61409 | D-3015 | FTW-RIC | OUT | 28600 | 18.3 | 343.11 | 111.28 | 12200 | ON | 0 | 99.2 | 1 | ON |
| LH418225 | 2026-06-02 01:07 | 61409 | D-3015 | FTW-RIC | IN | 27680 | 14.7 | 343.16 | 104.02 | 12266 | ON | 0 | 99.6 | 1 | ON |
| LH418227 | 2026-06-01 20:54 | 61415 | D-2581 | FTW-LOU | OUT | 27990 | 17.7 | 355.94 | 119.73 | 12783 | OFF | 0 | 99.7 | 1 | OFF |
| LH418234 | 2026-06-02 01:32 | 61415 | D-2581 | FTW-LOU | IN | 30660 | 13.8 | 355.73 | 120.06 | 12761 | OFF | 0 | 99.3 | 1 | OFF |
| LH418242 | 2026-06-01 21:21 | 61418 | D-2740 | FTW-LOU | OUT | 29680 | 16.9 | 356.17 | 119.05 | 12938 | ON | 0 | 99.2 | 1 | ON |
| LH418246 | 2026-06-02 02:19 | 61418 | D-2740 | FTW-LOU | IN | 26890 | 14.5 | 355.89 | 113.03 | 12933 | ON | 0 | 99.8 | 1 | ON |
| LH418251 | 2026-06-01 21:15 | 61421 | D-1733 | FTW-LOU | OUT | 30060 | 17.2 | 356.14 | 123.92 | 13419 | OFF | 0 | 99.2 | 1 | OFF |
| LH418258 | 2026-06-02 01:53 | 61421 | D-1733 | FTW-LOU | IN | 26910 | 14.2 | 356.42 | 111.41 | 12822 | OFF | 0 | 99.7 | 1 | OFF |
| LH418260 | 2026-06-01 21:15 | 61427 | D-2866 | CIN-KNX | OUT | 34140 | 18.2 | 420.14 | 176.07 | 15747 | ON | 0 | 99.3 | 1 | ON |
| LH418267 | 2026-06-02 02:34 | 61427 | D-2866 | CIN-KNX | IN | 27880 | 15.2 | 419.97 | 146.64 | 15720 | ON | 0 | 99.5 | 1 | ON |
| LH418270 | 2026-06-01 21:23 | 61430 | D-1882 | CIN-KNX | OUT | 29830 | 18.3 | 419.67 | 164.75 | 15904 | OFF | 0 | 99.1 | 1 | OFF |
| LH418273 | 2026-06-02 03:11 | 61430 | D-1882 | CIN-KNX | IN | 29490 | 14.6 | 420.04 | 164.85 | 15927 | OFF | 0 | 99.1 | 1 | OFF |
| LH418278 | 2026-06-01 21:25 | 61434 | D-3102 | CIN-KNX | OUT | 32020 | 18.3 | 419.45 | 162.38 | 15713 | ON | 0 | 98.8 | 1 | ON |
| LH418281 | 2026-06-02 02:49 | 61434 | D-3102 | CIN-KNX | IN | 24180 | 14.6 | 419.89 | 132.49 | 16904 | ON | 0 | 99.9 | 1 | ON |
| LH418283 | 2026-06-02 20:44 | 61402 | D-2207 | FTW-RIC | OUT | 29760 | 21.2 | 343.18 | 110.54 | 12120 | ON | 0 | 99.8 | 1 | ON |
| LH418284 | 2026-06-03 00:53 | 61402 | D-2207 | FTW-RIC | IN | 27380 | 17.6 | 344.04 | 108.44 | 12207 | ON | 0 | 99.9 | 1 | ON |
| LH418290 | 2026-06-02 20:19 | 61407 | D-1964 | FTW-RIC | OUT | 30750 | 20.9 | 343.21 | 108.32 | 12173 | OFF | 0 | 99.9 | 1 | OFF |
| LH418292 | 2026-06-03 00:46 | 61407 | D-1964 | FTW-RIC | IN | 26270 | 17.4 | 244.05 | 81.06 | 8624 | OFF | 0 | 84.8 | 1 | OFF |
| LH418295 | 2026-06-02 21:02 | 61409 | D-3015 | FTW-RIC | OUT | 32300 | 23.4 | 343.27 | 117.04 | 12268 | ON | 0 | 99.8 | 1 | ON |
| LH418301 | 2026-06-03 01:57 | 61409 | D-3015 | FTW-RIC | IN | 26590 | 19 | 343.82 | 107.43 | 12301 | ON | 0 | 99.1 | 1 | ON |
| LH418306 | 2026-06-02 21:18 | 61415 | D-2581 | FTW-LOU | OUT | 32000 | 21.5 | 355.78 | 120.34 | 12990 | OFF | 0 | 99.7 | 1 | OFF |
| LH418311 | 2026-06-03 01:50 | 61415 | D-2581 | FTW-LOU | IN | 26250 | 16.1 | 356.67 | 113.94 | 12792 | OFF | 0 | 99.7 | 1 | OFF |
| LH418315 | 2026-06-02 21:04 | 61418 | D-2740 | FTW-LOU | OUT | 29770 | 21.6 | 355.95 | 111.37 | 12774 | ON | 0 | 99.7 | 1 | ON |
| LH418319 | 2026-06-03 01:28 | 61418 | D-2740 | FTW-LOU | IN | 24900 | 18 | 355.95 | 105.85 | 12966 | ON | 0 | 99.5 | 1 | ON |
| LH418320 | 2026-06-02 20:16 | 61421 | D-1733 | FTW-LOU | OUT | 28910 | 21.1 | 356.09 | 115.45 | 12778 | OFF | 0 | 99.6 | 1 | OFF |
| LH418324 | 2026-06-03 00:35 | 61421 | D-1733 | FTW-LOU | IN | 23690 | 17.3 | 356.45 | 103.39 | 12821 | OFF | 0 | 99.5 | 1 | OFF |
| LH418326 | 2026-06-02 20:54 | 61427 | D-2866 | CIN-KNX | OUT | 31980 | 22.3 | 420.17 | 160.39 | 15752 | ON | 0 | 99.9 | 1 | ON |
| LH418329 | 2026-06-03 02:48 | 61427 | D-2866 | CIN-KNX | IN | 28180 | 18.6 | 420.06 | 150.67 | 15694 | ON | 0 | 99.8 | 1 | ON |
| LH418331 | 2026-06-02 20:42 | 61430 | D-1882 | CIN-KNX | OUT | 33270 | 21.7 | 420.18 | 179.71 | 15684 | OFF | 0 | 99.8 | 1 | OFF |
| LH418336 | 2026-06-03 02:28 | 61430 | D-1882 | CIN-KNX | IN | 27730 | 19.7 | 420.24 | 156.06 | 15588 | OFF | 0 | 99.4 | 1 | OFF |
| LH418340 | 2026-06-02 21:08 | 61434 | D-3102 | CIN-KNX | OUT | 35610 | 21.6 | 420.18 | 168.14 | 15683 | ON | 0 | 99.6 | 1 | ON |
| LH418348 | 2026-06-03 02:24 | 61434 | D-3102 | CIN-KNX | IN | 24390 | 19.3 | 419.86 | 143.97 | 15696 | ON | 0 | 99.9 | 1 | ON |
| LH418352 | 2026-06-03 20:23 | 61407 | D-1964 | FTW-RIC | OUT | 25410 | 13.2 | 342.99 | 108.97 | 12201 | OFF | 0 | 99.8 | 1 | OFF |
| LH418354 | 2026-06-04 01:10 | 61407 | D-1964 | FTW-RIC | IN | 25580 | 11.2 | 343.28 | 107.85 | 12118 | OFF | 0 | 99.3 | 1 | OFF |
| LH418358 | 2026-06-03 20:29 | 61409 | D-3015 | FTW-RIC | OUT | 29060 | 13.4 | 344.32 | 115.93 | 12257 | ON | 0 | 99.8 | 1 | ON |
| LH418359 | 2026-06-04 01:06 | 61409 | D-3015 | FTW-RIC | IN | 26150 | 11.2 | 343.41 | 104.84 | 12160 | ON | 0 | 99.9 | 1 | ON |
| LH418362 | 2026-06-03 20:20 | 61415 | D-2581 | FTW-LOU | OUT | 30660 | 14.4 | 356.24 | 125.25 | 12785 | OFF | 0 | 99.6 | 1 | OFF |
| LH418367 | 2026-06-04 01:11 | 61415 | D-2581 | FTW-LOU | IN | 22500 | 11.5 | 355.92 | 109.3 | 12815 | OFF | 0 | 99.6 | 1 | OFF |
| LH418372 | 2026-06-03 21:18 | 61418 | D-2740 | FTW-LOU | OUT | 32180 | 15.1 | 355.86 | 121.6 | 13307 | ON | 0 | 99.5 | 1 | ON |
| LH418379 | 2026-06-04 01:53 | 61418 | D-2740 | FTW-LOU | IN | 25760 | 11.4 | 356.31 | 109.63 | 12945 | ON | 0 | 99.6 | 1 | ON |
| LH418386 | 2026-06-03 20:59 | 61421 | D-1733 | FTW-LOU | OUT | 23140 | 13.5 | 356.01 | 103.16 | 12945 | OFF | 0 | 99.2 | 1 | OFF |
| LH418387 | 2026-06-04 01:46 | 61421 | D-1733 | FTW-LOU | IN | 26190 | 9.9 | 356.72 | 108.71 | 13255 | OFF | 0 | 99.4 | 1 | OFF |
| LH418393 | 2026-06-03 20:59 | 61427 | D-2866 | CIN-KNX | OUT | 28640 | 14.5 | 419.87 | 158.37 | 15669 | ON | 0 | 99.3 | 1 | ON |
| LH418398 | 2026-06-04 02:17 | 61427 | D-2866 | CIN-KNX | IN | 26680 | 11 | 420.03 | 151.42 | 15633 | ON | 0 | 99.8 | 1 | ON |
| LH418402 | 2026-06-03 20:31 | 61430 | D-1882 | CIN-KNX | OUT | 30360 | 15.1 | 419.93 | 166.28 | 15626 | OFF | 0 | 99.5 | 1 | OFF |
| LH418405 | 2026-06-04 02:18 | 61430 | D-1882 | CIN-KNX | IN | 27230 | 11.2 | 420.41 | 164.03 | 16264 | OFF | 0 | 99.8 | 1 | OFF |
| LH418410 | 2026-06-03 20:44 | 61434 | D-3102 | CIN-KNX | OUT | 34540 | 13.9 | 420.65 | 164.03 | 15667 | ON | 0 | 99.2 | 1 | ON |
| LH418414 | 2026-06-04 02:38 | 61434 | D-3102 | CIN-KNX | IN | 27180 | 10.7 | 420.45 | 156.65 | 15695 | ON | 0 | 99.8 | 1 | ON |
| LH418420 | 2026-06-04 20:51 | 61402 | D-2207 | FTW-RIC | OUT | 31700 | 20.5 | 343.2 | 110.7 | 12198 | ON | 0 | 99.2 | 1 | ON |
| LH418427 | 2026-06-05 01:06 | 61402 | D-2207 | FTW-RIC | IN | 30180 | 18 | 343.28 | 114.67 | 12211 | ON | 0 | 99.3 | 1 | ON |
| LH418431 | 2026-06-04 21:20 | 61407 | D-1964 | FTW-RIC | OUT | 31020 | 20.8 | 342.7 | 114.05 | 12255 | OFF | 0 | 99.7 | 1 | OFF |
| LH418439 | 2026-06-05 01:45 | 61407 | D-1964 | FTW-RIC | IN | 26450 | 19.1 | 343.17 | 99.81 | 12112 | OFF | 0 | 99.4 | 1 | OFF |

… (984 more rows and more columns in the original file)

**Sheet: Fuel by terrain**

| Legs kept, split by terrain class |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sums of the geofenced segments in each class, in US units. Shaded columns: each value less the average for that tractor, direction and class (used on Checks). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| leg\_id | Terrain | Lane | Tractor | Driver | Direction | Week | Setting | On = 1 | Gross weight, lb | Temp, F | Miles | Run time, s | Cruise active, s | Predictive active, s | Service brake uses |
| LH418227 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 1 | OFF | 0 | 61707.4 | 63.86 | 147.582 | 8501 | 6340 | 0 | 6 |
| LH418234 | Flat | FTW-LOU | 61415 | D-2581 | IN | 1 | OFF | 0 | 67593.7 | 56.84 | 147.632 | 8545 | 6522 | 0 | 18 |
| LH418306 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 1 | OFF | 0 | 70547.9 | 70.7 | 147.613 | 8733 | 6763 | 0 | 12 |
| LH418311 | Flat | FTW-LOU | 61415 | D-2581 | IN | 1 | OFF | 0 | 57871.3 | 60.98 | 147.948 | 8542 | 6327 | 0 | 11 |
| LH418362 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 1 | OFF | 0 | 67593.7 | 57.92 | 148.036 | 8593 | 6349 | 0 | 16 |
| LH418367 | Flat | FTW-LOU | 61415 | D-2581 | IN | 1 | OFF | 0 | 49604 | 52.7 | 147.905 | 8571 | 6313 | 0 | 8 |
| LH418464 | Flat | FTW-LOU | 61415 | D-2581 | IN | 1 | OFF | 0 | 71077 | 64.76 | 147.619 | 9047 | 7280 | 0 | 16 |
| LH418530 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 1 | OFF | 0 | 61971.9 | 60.98 | 148.054 | 8944 | 7151 | 0 | 10 |
| LH418537 | Flat | FTW-LOU | 61415 | D-2581 | IN | 1 | OFF | 0 | 63537.2 | 58.82 | 147.47 | 9148 | 6581 | 0 | 21 |
| LH418595 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 2 | ON | 1 | 73722.6 | 62.06 | 147.992 | 8610 | 6556 | 6426 | 13 |
| LH418600 | Flat | FTW-LOU | 61415 | D-2581 | IN | 2 | ON | 1 | 67373.3 | 56.48 | 147.47 | 8696 | 7128 | 6919 | 7 |
| LH418675 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 2 | ON | 1 | 74317.8 | 72.5 | 147.905 | 8627 | 6192 | 6106 | 16 |
| LH418681 | Flat | FTW-LOU | 61415 | D-2581 | IN | 2 | ON | 1 | 68189 | 68.18 | 147.843 | 8572 | 6925 | 6765 | 16 |
| LH418755 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 2 | ON | 1 | 70547.9 | 69.08 | 147.52 | 8542 | 6179 | 5965 | 5 |
| LH418758 | Flat | FTW-LOU | 61415 | D-2581 | IN | 2 | ON | 1 | 65477.3 | 66.38 | 147.47 | 8609 | 6484 | 6333 | 8 |
| LH418830 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 2 | ON | 1 | 62567.2 | 70.52 | 147.955 | 8659 | 6486 | 6307 | 11 |
| LH418938 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 2 | ON | 1 | 58488.6 | 69.08 | 148.247 | 8605 | 6425 | 6225 | 11 |
| LH418943 | Flat | FTW-LOU | 61415 | D-2581 | IN | 2 | ON | 1 | 63823.8 | 66.56 | 147.663 | 8527 | 6771 | 6628 | 11 |
| LH419010 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 3 | OFF | 0 | 67042.6 | 71.6 | 147.656 | 8834 | 6470 | 0 | 13 |
| LH419017 | Flat | FTW-LOU | 61415 | D-2581 | IN | 3 | OFF | 0 | 65168.6 | 65.12 | 147.731 | 8643 | 6768 | 0 | 12 |
| LH419100 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 3 | OFF | 0 | 51367.7 | 68.18 | 147.75 | 8585 | 7047 | 0 | 8 |
| LH419101 | Flat | FTW-LOU | 61415 | D-2581 | IN | 3 | OFF | 0 | 63096.3 | 62.24 | 147.737 | 8582 | 6566 | 0 | 13 |
| LH419179 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 3 | OFF | 0 | 63338.8 | 61.88 | 148.017 | 8560 | 6102 | 0 | 16 |
| LH419185 | Flat | FTW-LOU | 61415 | D-2581 | IN | 3 | OFF | 0 | 55799 | 55.04 | 147.855 | 8555 | 6122 | 0 | 12 |
| LH419261 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 3 | OFF | 0 | 68674 | 70.88 | 147.893 | 8570 | 6414 | 0 | 14 |
| LH419269 | Flat | FTW-LOU | 61415 | D-2581 | IN | 3 | OFF | 0 | 63823.8 | 64.76 | 147.973 | 8566 | 6249 | 0 | 10 |
| LH419329 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 3 | OFF | 0 | 62368.8 | 71.96 | 147.812 | 8678 | 6818 | 0 | 8 |
| LH419334 | Flat | FTW-LOU | 61415 | D-2581 | IN | 3 | OFF | 0 | 65411.2 | 64.94 | 147.526 | 8596 | 6754 | 0 | 14 |
| LH419427 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 4 | ON | 1 | 78506.6 | 68.54 | 148.303 | 8559 | 6673 | 6512 | 18 |
| LH419429 | Flat | FTW-LOU | 61415 | D-2581 | IN | 4 | ON | 1 | 64375 | 64.22 | 147.414 | 8798 | 6708 | 6509 | 11 |
| LH419491 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 4 | ON | 1 | 68321.3 | 67.46 | 147.719 | 8641 | 7036 | 6819 | 7 |
| LH419495 | Flat | FTW-LOU | 61415 | D-2581 | IN | 4 | ON | 1 | 65653.7 | 62.24 | 147.706 | 8606 | 6940 | 6783 | 10 |
| LH419566 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 4 | ON | 1 | 63052.2 | 65.48 | 147.855 | 8620 | 6857 | 6790 | 12 |
| LH419572 | Flat | FTW-LOU | 61415 | D-2581 | IN | 4 | ON | 1 | 71077 | 60.26 | 148.017 | 8675 | 6896 | 6727 | 14 |
| LH419650 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 4 | ON | 1 | 67241 | 74.12 | 147.855 | 8617 | 6673 | 6467 | 7 |
| LH419658 | Flat | FTW-LOU | 61415 | D-2581 | IN | 4 | ON | 1 | 60869.6 | 67.64 | 147.557 | 9147 | 6981 | 6763 | 18 |
| LH419738 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 4 | ON | 1 | 65080.5 | 78.44 | 147.47 | 8553 | 6617 | 6431 | 13 |
| LH419739 | Flat | FTW-LOU | 61415 | D-2581 | IN | 4 | ON | 1 | 62434.9 | 75.74 | 148.066 | 9085 | 7061 | 6921 | 21 |
| LH419826 | Flat | FTW-LOU | 61415 | D-3340 | OUT | 5 | OFF | 0 | 71495.9 | 76.46 | 147.955 | 8615 | 7063 | 0 | 9 |
| LH419906 | Flat | FTW-LOU | 61415 | D-3340 | OUT | 5 | OFF | 0 | 70062.9 | 71.78 | 147.663 | 8595 | 7353 | 0 | 7 |
| LH419912 | Flat | FTW-LOU | 61415 | D-3340 | IN | 5 | OFF | 0 | 71826.6 | 66.2 | 147.998 | 8544 | 7401 | 0 | 14 |
| LH419995 | Flat | FTW-LOU | 61415 | D-3340 | OUT | 5 | OFF | 0 | 65719.8 | 71.24 | 147.998 | 8632 | 7047 | 0 | 10 |
| LH420001 | Flat | FTW-LOU | 61415 | D-3340 | IN | 5 | OFF | 0 | 61971.9 | 66.74 | 147.874 | 8970 | 7543 | 0 | 14 |
| LH420095 | Flat | FTW-LOU | 61415 | D-3340 | OUT | 5 | OFF | 0 | 62919.9 | 70.52 | 147.582 | 8581 | 6611 | 0 | 18 |
| LH420100 | Flat | FTW-LOU | 61415 | D-3340 | IN | 5 | OFF | 0 | 54829 | 64.04 | 147.774 | 9323 | 7856 | 0 | 16 |
| LH420148 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 6 | ON | 1 | 62479 | 68.36 | 147.818 | 8664 | 6841 | 6742 | 13 |
| LH420149 | Flat | FTW-LOU | 61415 | D-2581 | IN | 6 | ON | 1 | 56460.4 | 60.26 | 148.023 | 8620 | 6389 | 6142 | 14 |
| LH420312 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 6 | ON | 1 | 53947.1 | 69.44 | 147.42 | 8601 | 6932 | 6710 | 8 |
| LH420320 | Flat | FTW-LOU | 61415 | D-2581 | IN | 6 | ON | 1 | 62368.8 | 64.58 | 148.036 | 8626 | 6274 | 6138 | 10 |
| LH420395 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 6 | ON | 1 | 65212.7 | 67.46 | 147.899 | 8663 | 6514 | 6346 | 14 |
| LH420401 | Flat | FTW-LOU | 61415 | D-2581 | IN | 6 | ON | 1 | 71694.3 | 61.52 | 148.066 | 9936 | 7844 | 7598 | 20 |
| LH420459 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 6 | ON | 1 | 61310.6 | 74.3 | 147.774 | 8573 | 6830 | 6655 | 15 |
| LH420461 | Flat | FTW-LOU | 61415 | D-2581 | IN | 6 | ON | 1 | 53462.1 | 68 | 147.818 | 8643 | 6935 | 6696 | 10 |
| LH420544 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 7 | OFF | 0 | 67527.6 | 71.96 | 147.501 | 8607 | 6790 | 0 | 15 |
| LH420551 | Flat | FTW-LOU | 61415 | D-2581 | IN | 7 | OFF | 0 | 57959.5 | 65.84 | 147.886 | 8583 | 5896 | 0 | 10 |
| LH420623 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 7 | OFF | 0 | 58003.6 | 74.3 | 147.688 | 8532 | 6075 | 0 | 10 |
| LH420700 | Flat | FTW-LOU | 61415 | D-2581 | OUT | 7 | OFF | 0 | 61795.6 | 68.72 | 147.905 | 8523 | 5606 | 0 | 8 |

… (1,849 more rows and more columns in the original file)

## PCC\_pilot\_report.docx

[Open the file](output/PCC_pilot_report.docx) · Word document, 392 KB

| **For**                                                      | **Pilot plan**      | **Prepared by**                            | **Analysis workbook**            |
|--------------------------------------------------------------|---------------------|--------------------------------------------|----------------------------------|
| Equipment Council, September 29, 2026. Arthur Daniels, Chair | VTR-2026-014, Rev B | Adaeze Turner, Vehicle Technology Research | PCC_pilot_analysis_workbook.xlsx |

#### 1. Recommendation

**Put predictive cruise on 9 of the 18 lanes in fiscal 2027, 76 tractors in all, and leave it off the other 9.** It saves fuel on hills. On flat road we found no saving we can count on.

| **Gets it**                                                                     | **Does not get it**                                                             |
|---------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| RIC-CAR, CRW-CLT, CIN-KNX, RIC-NST, KNX-ATL, IND-NSH, CAR-SBR, CMH-CRW, PNB-KCY | RIC-BUF, FTW-LOU, FTW-GRR, FTW-CIN, FTW-RIC, IND-PNB, FTW-ROM, CHH-OAK, FTW-CHH |

Table 1. What the recommendation costs and returns

| **For the 76 tractors**                             | **At \$3.92 diesel, full year**                        |
|-----------------------------------------------------|--------------------------------------------------------|
| Activation, paid once                               | \$94,240                                               |
| Map service, every year                             | \$14,136                                               |
| **Diesel saved, every year**                        | **\$144,100 (36,754 gallons)**                         |
| Net in the first year, after activation and service | \$35,700                                               |
| Net in each later year                              | \$129,900                                              |
| Payback                                             | 8.7 months; slowest lane 13.2 months. The limit is 18. |

**The fuel.** Predictive cruise cut fuel use by 2.2 percent on rolling road and 3.4 percent on mountain road, as our drivers actually used it. Running time rose by about half a percent on the hilliest lane, well inside the 1.0 percent limit.

**The choice of lanes is clear-cut.** The weakest lane that passes saves 335 gallons per tractor a year. The strongest lane that fails saves 120. A tractor needs 258 to pay back in 18 months. The same nine lanes pass at any diesel price from \$3.03 to \$8.46 a gallon.

**The main risk is drivers switching it off.** One of our three mountain drivers did, because the truck ran out further downhill than he or she was comfortable with. That tractor saved less than half what the other two did. If every tractor saved as little as the lowest one in the pilot, only three lanes would pass.

We ask the Council to:

1.  approve \$94,240 for activation and \$14,136 a year for the map service, before sales tax

2.  make switch-on for the eight lanes with mountain miles depend on a review of downhill speeds with doubles, finished in time to order before the supplier’s quote expires on December 31, 2026

3.  require a check of actual savings on the three closest lanes (PNB-KCY, CMH-CRW and CAR-SBR) after 12 weeks.

#### 2. What we tested

Predictive cruise uses GPS and a stored map of road grade to adjust speed and gear ahead of each hill. It builds up to 2 mph before a climb, lets speed fall near the crest and recovers it on the way down. On level road it works like standard cruise control.

Nine tractors ran it for twelve weeks, June 1 to August 21, 2026, three each on FTW-RIC, FTW-LOU and CIN-KNX. Each tractor switched between a week on and a week off, so every tractor and bid driver is compared with itself. In the off weeks the drivers had standard cruise control.

The export holds 1,040 one-way legs. The plan’s five exclusion rules removed 87, most of them for engine particulate-filter cleaning, which burns extra fuel. That leaves **953 legs and 220,366 miles: 469 legs with the feature on and 484 with it off.** Appendix A lists what was left out.

Loads and weather did not split evenly between on and off weeks. Our fuel figures therefore allow for gross weight and temperature. Appendix B explains how.

#### 3. Fuel: how much, where, and how sure

Figure 1. Fuel saved by terrain, with 95 percent confidence range

(picture: Fuel saved: flat 0.2 percent, range minus 0.1 to 0.5; rolling 2.2 percent, range 1.9 to 2.5; mountain 3.4 percent, range 2.8 to 4.0)

The 95 percent range shows how far the true saving could plausibly be from our estimate. If the range includes zero, we cannot claim a saving.

Table 2. Fuel saving by terrain class, as driven

| **Terrain** | **Gallons per 100 miles, feature off** | **Gallons saved per 100 miles** | **95% range**   | **Saving** | **Credited to lanes?**  |
|-------------|----------------------------------------|---------------------------------|-----------------|------------|-------------------------|
| Flat        | 13.48                                  | 0.026                           | −0.019 to 0.070 | 0.2%       | No: range includes zero |
| Rolling     | 14.60                                  | 0.317                           | 0.272 to 0.361  | 2.2%       | Yes                     |
| Mountain    | 17.12                                  | 0.587                           | 0.487 to 0.687  | 3.4%       | Yes                     |

**Where.** The saving follows the hills. Figure 2 shows all 16 measured road segments. None of the six flat ones shows a clear saving. All ten with hills do.

Figure 2. Fuel saved on each road segment, against how hilly it is

(picture: Scatter of 16 segments. Flat segments cluster near zero; rolling segments save about 1.7 to 2.8 percent; mountain segments about 3.2 to 3.8 percent)

Lines show the 95 percent range. Dotted lines mark the limits between flat, rolling and mountain.

Table 3. Fuel saving over each pilot lane, end to end

| **Pilot lane** | **Terrain**               | **Gallons per 100 miles, off** | **Gallons saved per 100 miles** | **Saving** | **95% range** | **Before allowing for load and weather** |
|----------------|---------------------------|--------------------------------|---------------------------------|------------|---------------|------------------------------------------|
| FTW-RIC        | 74% flat, 26% rolling     | 13.66                          | 0.091                           | 0.7%       | 0.2% to 1.1%  | 1.2%                                     |
| FTW-LOU        | 67% flat, 33% rolling     | 13.81                          | 0.119                           | 0.9%       | 0.4% to 1.3%  | 0.4%                                     |
| CIN-KNX        | 52% rolling, 48% mountain | 16.09                          | 0.479                           | 3.0%       | 2.5% to 3.4%  | 2.6%                                     |

The last column shows why the adjustment matters. FTW-RIC looks twice as good without it, because its tractors ran lighter and warmer in the weeks the feature was on.

**How sure.** We are confident of a real saving on hills. It held up under every check we tried: dropping relief drivers, dropping any one tractor, putting excluded legs back, and allowing for each week’s weather separately. Two limits matter.

- **The mountain figure rests on three tractors on one lane.** If each tractor counts as only one piece of evidence, the mountain range widens to 0.02 to 1.15 gallons per 100 miles. It is still above zero, but the low end would not pay.

- **It was summer.** Average leg temperatures ran from 50 to 83 °F. We have no winter data.

The supplier reports customer savings of 2 to 5 percent in rolling and mountain country, without a guarantee. Our results fall in the lower half of that range.

#### 4. Running time, braking and how drivers used it

##### Running time

Table 4. Change in running time

|                     | **Change with feature on** | **95% range**  | **Per one-way trip** |
|---------------------|----------------------------|----------------|----------------------|
| Flat road           | −0.1%                      | −0.4% to +0.3% |                      |
| Rolling road        | +0.4%                      | +0.0% to +0.7% |                      |
| Mountain road       | +0.6%                      | +0.2% to +1.0% |                      |
| FTW-RIC, end to end | −0.1%                      | −0.5% to +0.3% | 14 seconds shorter   |
| FTW-LOU, end to end | +0.2%                      | −0.2% to +0.6% | 22 seconds longer    |
| CIN-KNX, end to end | +0.6%                      | +0.3% to +0.8% | 87 seconds longer    |

The clear cost in time is on hills. On CIN-KNX it came to about a minute and a half per one-way trip. Applied to the 18 lanes, the longest increase is 0.5 percent.

##### Braking

Drivers used the service brakes less on hills: about 20 percent fewer applications on rolling road (17 down to 13 per 100 miles) and 21 percent fewer on mountain road (38 down to 30). Flat road showed no clear change. We have not put a dollar value on brake wear.

##### Use

With the feature on, it was active for 69 percent of running time: 77 percent on flat road, 70 percent on rolling and 48 percent on mountain. Two drivers stand out; Figure 3 shows them in red.

What the drivers told Angela Mendez fits the data:

- **D-1882 (CIN-KNX)** shuts it off south of London because the truck runs out further on the downhills than he or she likes with two trailers. The data shows 23 percent use on mountain road, against 61 percent for the other two, and the low use starts further north, at Richmond. This driver also uses standard cruise less there than the others do.

- **D-1733 (FTW-LOU)** takes it off in traffic, because cars dive in front when speed drops over a crest. This driver had the lowest use on rolling road, and the tractor saved the least.

- **The other two CIN-KNX bid drivers** like it. D-2866 called it the “best thing on the truck.” D-3102 took a week to trust it.

- **Relief driver D-3291** was not shown how it worked the first night. Once shown, it was fine.

- **The FTW-RIC drivers** hardly noticed it, which fits a lane that is mostly flat.

Figure 3. Use of predictive cruise and fuel saved, by bid driver and tractor

(picture: On mountain road D-2866 and D-3102 had it active 61 percent of the time and their tractors saved 4.7 and 4.1 percent; D-1882 23 percent and 1.8 percent. On rolling road use ran from 58 to 76 percent and savings from 1.3 to 2.7 percent)

Time active is for the bid driver’s own legs in on weeks. Fuel saved is for the tractor, relief nights included. Lines show the 95 percent range.

The system dropped out partway through two legs, out of about 500 with it switched on: July 22 on FTW-RIC and August 11 on CIN-KNX. Each time the truck went back to standard cruise control.

#### 5. Which lanes should get it

We applied the pilot’s rolling and mountain savings to each lane’s miles, credited nothing on flat road, and ran the Council’s three tests. A lane’s round trips are shared equally by all its tractors, including those too old for the feature.

Every lane passes the running time test. Payback decides the list. Figure 4 and Table 5 have the detail.

**Two of our three pilot lanes do not pass.** FTW-RIC and FTW-LOU did save fuel overall, but too little to pay back in 18 months. They would take 92 and 54 months. Using each lane’s own pilot result instead of the all-lane average does not change the answer for any of the three.

**A rule of thumb for planners.** At \$3.92 diesel, a tractor needs about 81,500 rolling miles or 44,000 mountain miles a year to pass. If a lane’s freight or assignments change, that is the test to run again.

Figure 4. Gallons saved per tractor per year, all 18 lanes

(picture: Nine lanes save 335 to 658 gallons per tractor a year, above the 258 gallon line. Nine lanes save 120 or less)

Table 5. The 18 lanes against the three tests, per tractor per year

| **Lane** | **Terminals**                       | **One-way miles: flat / rolling / mountain** | **Gallons saved** | **Fuel saved** | **Payback, months** | **Time** | **1 Fuel** | **2 Time** | **3 Pay** | **Gets it** |
|----------|-------------------------------------|----------------------------------------------|-------------------|----------------|---------------------|----------|------------|------------|-----------|-------------|
| RIC-CAR  | Richfield OH to Carlisle PA         | 8 / 142 / 143                                | 658               | \$2,578        | 6.2                 | 0.5%     | Pass       | Pass       | Pass      | Yes         |
| CRW-CLT  | Charleston WV to Charlotte NC       | 14 / 92 / 157                                | 619               | \$2,425        | 6.6                 | 0.5%     | Pass       | Pass       | Pass      | Yes         |
| CIN-KNX  | Sharonville OH to Knoxville TN      | 0 / 135 / 126                                | 595               | \$2,334        | 6.9                 | 0.5%     | Pass       | Pass       | Pass      | Yes         |
| RIC-NST  | Richfield OH to New Stanton PA      | 21 / 83 / 24                                 | 412               | \$1,615        | 10.4                | 0.4%     | Pass       | Pass       | Pass      | Yes         |
| KNX-ATL  | Knoxville TN to Atlanta GA          | 12 / 148 / 54                                | 401               | \$1,572        | 10.7                | 0.4%     | Pass       | Pass       | Pass      | Yes         |
| IND-NSH  | Indianapolis IN to Nashville TN     | 78 / 174 / 36                                | 389               | \$1,525        | 11.1                | 0.3%     | Pass       | Pass       | Pass      | Yes         |
| CAR-SBR  | Carlisle PA to South Brunswick NJ   | 41 / 112 / 14                                | 357               | \$1,399        | 12.3                | 0.3%     | Pass       | Pass       | Pass      | Yes         |
| CMH-CRW  | Columbus OH to Charleston WV        | 58 / 66 / 38                                 | 353               | \$1,383        | 12.4                | 0.3%     | Pass       | Pass       | Pass      | Yes         |
| PNB-KCY  | Pontoon Beach IL to Kansas City MO  | 44 / 207 / 0                                 | 335               | \$1,312        | 13.2                | 0.3%     | Pass       | Pass       | Pass      | Yes         |
| RIC-BUF  | Richfield OH to Buffalo NY          | 139 / 74 / 0                                 | 120               | \$469          | 52.6                | 0.1%     | Pass       | Pass       | Fail      | No          |
| FTW-LOU  | Fort Wayne IN to Louisville KY      | 148 / 73 / 0                                 | 118               | \$463          | 53.8                | 0.1%     | Pass       | Pass       | Fail      | No          |
| FTW-GRR  | Fort Wayne IN to Grand Rapids MI    | 118 / 54 / 0                                 | 102               | \$399          | 69.8                | 0.1%     | Pass       | Pass       | Fail      | No          |
| FTW-CIN  | Fort Wayne IN to Sharonville OH     | 121 / 42 / 0                                 | 95                | \$373          | 79.7                | 0.1%     | Pass       | Pass       | Fail      | No          |
| FTW-RIC  | Fort Wayne IN to Richfield OH       | 158 / 55 / 0                                 | 89                | \$349          | 91.5                | 0.1%     | Pass       | Pass       | Fail      | No          |
| IND-PNB  | Indianapolis IN to Pontoon Beach IL | 187 / 48 / 0                                 | 78                | \$304          | 125.9               | 0.1%     | Pass       | Pass       | Fail      | No          |
| FTW-ROM  | Fort Wayne IN to Romulus MI         | 138 / 17 / 0                                 | 39                | \$154          | Never               | 0.0%     | Pass       | Pass       | Fail      | No          |
| CHH-OAK  | Chicago Heights IL to Oak Creek WI  | 93 / 11 / 0                                  | 36                | \$139          | Never               | 0.0%     | Pass       | Pass       | Fail      | No          |
| FTW-CHH  | Fort Wayne IN to Chicago Heights IL | 146 / 0 / 0                                  | 0                 | \$0            | Never               | 0.0%     | Fail       | Pass       | Fail      | No          |

“Never” means the map service costs more than the fuel saved. We read test 1 as needing miles on at least one terrain class with a proven saving. FTW-CHH has none.

#### 6. What it would cost and save in a year

Table 6. Yearly cost and saving by lane, \$3.92 diesel

| **Lane**                   | **Capable tractors** | **Activation, once** | **Map service, per year** | **Gallons saved** | **Diesel saved** | **Net, first year** | **Net, later years** |
|----------------------------|----------------------|----------------------|---------------------------|-------------------|------------------|---------------------|----------------------|
| RIC-CAR                    | 15                   | \$18,600             | \$2,790                   | 9,865             | \$38,671         | \$17,281            | \$35,881             |
| CRW-CLT                    | 6                    | \$7,440              | \$1,116                   | 3,712             | \$14,553         | \$5,997             | \$13,437             |
| CIN-KNX                    | 12                   | \$14,880             | \$2,232                   | 7,146             | \$28,010         | \$10,898            | \$25,778             |
| RIC-NST                    | 5                    | \$6,200              | \$930                     | 2,060             | \$8,077          | \$947               | \$7,147              |
| KNX-ATL                    | 6                    | \$7,440              | \$1,116                   | 2,406             | \$9,430          | \$874               | \$8,314              |
| IND-NSH                    | 10                   | \$12,400             | \$1,860                   | 3,891             | \$15,252         | \$992               | \$13,392             |
| CAR-SBR                    | 10                   | \$12,400             | \$1,860                   | 3,568             | \$13,985         | -\$275              | \$12,125             |
| CMH-CRW                    | 5                    | \$6,200              | \$930                     | 1,764             | \$6,914          | -\$216              | \$5,984              |
| PNB-KCY                    | 7                    | \$8,680              | \$1,302                   | 2,343             | \$9,183          | -\$799              | \$7,881              |
| **Nine lanes**             | **76**               | **\$94,240**         | **\$14,136**              | **36,754**        | **\$144,075**    | **\$35,699**        | **\$129,939**        |
| Other nine, for comparison | 63                   | \$78,120             | \$11,718                  | 4,703             | \$18,436         | -\$71,402           | \$6,718              |

The 95 percent range on the diesel saving is \$126,000 to \$162,000 a year. That range covers measurement error in the pilot only. It does not cover differences in drivers, traffic or season on lanes we have not tested.

These figures assume a full year with all 76 tractors running it. A phased start will save less in the first year. They leave out sales tax and about 45 minutes of shop time per tractor. CIN-KNX includes its three pilot tractors, whose loaned licences end December 31, 2026, and are priced like any other after that.

Adding the other nine lanes would cost \$78,120 more to activate and would net about \$6,700 a year. That would take almost 12 years to pay back.

#### 7. What could change the answer

Table 7. How the answer moves with the fuel saving

| **If…**                                                                   | **Lanes passing** | **Net saving per year, the 76 tractors** | **Payback, the 76 tractors, months** |
|---------------------------------------------------------------------------|-------------------|------------------------------------------|--------------------------------------|
| **Pilot average, \$3.92 diesel**                                          | **9**             | **\$129,900**                            | **8.7**                              |
| Savings at the low end of the 95% range                                   | 9                 | \$107,500                                | 10.5                                 |
| Savings at the high end, flat road credited too                           | 9                 | \$155,900                                | 7.3                                  |
| Every mountain tractor saves as little as 61430, whose driver shut it off | 9                 | \$96,700                                 | 11.7                                 |
| Every tractor saves as little as the lowest one in the pilot              | 3                 | \$64,600                                 | 17.5                                 |
| Low end if each tractor counts as only one piece of evidence              | 1                 | \$46,900                                 | 24.1                                 |

**Diesel price.** At \$3.00 a gallon PNB-KCY drops out and the other eight still pass. At \$2.50, four lanes pass. The workbook recalculates everything from one price cell.

**Driver use.** This matters more than price. As a group the 76 tractors still pay back inside 18 months when every tractor saves as little as the lowest, but six lanes fail on their own.

**The thinnest margins.** Savings could fall short of the pilot by 23 percent on PNB-KCY, 27 percent on CMH-CRW and 28 percent on CAR-SBR before those lanes fail. On the other six the cushion is a third or more.

#### 8. What we should do next

Table 8. Proposed actions

| **Step**                                                                                                                                                                                                                                                                                                                                                                              | **Proposed lead**           | **By**                 |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|------------------------|
| Pull downhill speeds from the gateway’s once-a-second records for the CIN-KNX tractors, on weeks against off weeks. The engine brake comes in only at 4 mph over set speed, which is 71 mph at our 67 mph cruise limit. (On grades over 5 percent the supplier narrows the band to 2 mph.) The export we analyzed has no speed records, so we cannot yet say how fast the trucks ran. | Duane Begay                 | October 31             |
| Review those speeds with Angela Mendez and Safety. Ask Halvorsen whether the downhill limit can be set lower for doubles. Decide on switch-on for the eight mountain lanes.                                                                                                                                                                                                           | Vehicle Technology Research | November 30            |
| Order the 76 licences. The quote expires, and the pilot loans end, on December 31, 2026. Have Halvorsen confirm map coverage for all nine lanes first.                                                                                                                                                                                                                                | Kathleen Berry              | Mid-December           |
| Switch the feature off on the six pilot tractors on FTW-RIC and FTW-LOU when the loans end.                                                                                                                                                                                                                                                                                           | Vehicle Technology Research | December 31            |
| Show every bid and relief driver on the nine lanes how it works before their first night with it. Cover crests, downhills and when to take it off.                                                                                                                                                                                                                                    | Angela Mendez               | Before each switch-on  |
| Tell the pilot drivers what the Council decided. They have asked.                                                                                                                                                                                                                                                                                                                     | Angela Mendez               | Week after the meeting |

##### Still worth studying

- **Savings on the three closest lanes.** Run PNB-KCY, CMH-CRW and CAR-SBR week on, week off for the first 12 weeks, on at least three tractors each. PNB-KCY has no mountain miles and needs at least 0.245 gallons saved per 100 rolling miles to pass; the pilot average was 0.317. If a lane falls short, we can end its map service on 60 days’ notice.

- **Winter.** Schedule that check for the cold months, so one exercise answers both questions.

- **More mountain tractors.** Include at least three on RIC-CAR or CRW-CLT, the two lanes with the most mountain miles. This would firm up our least certain figure.

##### Not worth more study

Flat road. Even at the top of its 95 percent range, the flat saving would take about 10 years to pay back on FTW-CHH.

#### Appendix A. Data left out and log entries that matter

| **Rule in the pilot plan**             | **Legs** | **Main reason**                                                                                |
|----------------------------------------|----------|------------------------------------------------------------------------------------------------|
| Not a pilot tractor                    | 10       | Substitute 61390 covered for 61427, July 13 to 17                                              |
| Setting changed during the leg         | 2        | Two dropouts, 61407 on July 22 and 61434 on August 11                                          |
| Data coverage under 95 percent         | 21       | Ten were on July 7, when gateway firmware was loading                                          |
| Distance more than 3 percent off       | 26       | 17 short from missing records (counted above too); 9 long from the I-75 detour, August 4 and 5 |
| Active particulate-filter regeneration | 47       | 27 with the feature off and 20 with it on; 2 also had low coverage                             |
| **Total left out**                     | **87**   | **17 legs broke more than one rule and are counted once here**                                 |

Tractor 61418 was found still switched off in the week of June 15. Its four legs on Monday and Tuesday are counted as off, following the logged setting, as the plan requires.

#### Appendix B. How the savings were calculated

Each leg was split into its terrain classes. We then compared gallons per 100 miles with the feature on and off, for each tractor in each direction, allowing for gross weight and air temperature. This is a least-squares regression, run separately for each terrain class, with every leg counted once. Results are stated at the pilot’s average load of 62,896 pounds and 67 °F.

Weight mattered most. An extra 1,000 pounds added 0.09 gallons per 100 miles on flat road, 0.12 on rolling and 0.16 on mountain. Tractor 61421, for example, ran about 1,800 pounds heavier in its on weeks.

Legs by the same tractor in the same week are alike, so the ranges treat each tractor-week as one group (107 in all). Savings are as driven. We did not scale them up to full use.

Table 9. Gallons saved per 100 miles under other methods, with 95 percent range

| **Analysis**                                                           | **Flat**                    | **Rolling**                | **Mountain**               |
|------------------------------------------------------------------------|-----------------------------|----------------------------|----------------------------|
| **Main analysis**                                                      | **0.026 (−0.019 to 0.070)** | **0.317 (0.272 to 0.361)** | **0.587 (0.487 to 0.687)** |
| No adjustment for load and temperature                                 | 0.036 (−0.044 to 0.116)     | 0.300 (0.209 to 0.391)     | 0.479 (0.271 to 0.686)     |
| Each pilot week given its own level as well                            | 0.026 (−0.016 to 0.068)     | 0.314 (0.271 to 0.356)     | 0.530 (0.470 to 0.589)     |
| Legs weighted by miles                                                 | 0.025 (−0.019 to 0.070)     | 0.333 (0.291 to 0.375)     | 0.587 (0.487 to 0.687)     |
| Bid drivers only, relief nights dropped                                | 0.023 (−0.019 to 0.065)     | 0.323 (0.277 to 0.368)     | 0.614 (0.505 to 0.723)     |
| Regeneration legs put back in                                          | 0.036 (−0.010 to 0.083)     | 0.306 (0.261 to 0.351)     | 0.578 (0.487 to 0.670)     |
| All legs put back except the substitute tractor and the two mixed legs | 0.042 (−0.003 to 0.087)     | 0.304 (0.261 to 0.348)     | 0.589 (0.495 to 0.684)     |
| Tractor 61430 left out                                                 | 0.026 (−0.019 to 0.070)     | 0.314 (0.264 to 0.364)     | 0.738 (0.642 to 0.833)     |
| Tractor 61421 left out                                                 | 0.043 (−0.002 to 0.088)     | 0.335 (0.289 to 0.381)     | 0.587 (0.487 to 0.687)     |
| Interval based on whole tractors, not tractor-weeks                    | 0.026 (−0.039 to 0.090)     | 0.317 (0.254 to 0.379)     | 0.587 (0.021 to 1.153)     |
