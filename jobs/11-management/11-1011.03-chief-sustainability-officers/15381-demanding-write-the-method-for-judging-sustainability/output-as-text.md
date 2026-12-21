# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FIN-26-0442\_Calculations.xlsx

[Open the file](output/FIN-26-0442_Calculations.xlsx) · Excel workbook, 1.4 MB

**Sheet: README**

| Calculations behind the Method for deciding whether a sustainability initiative worked |   |
|---|---|
| What this is | Live formulas from the source files to the verdicts and the FY2027 plan. No macros, no add-ins. LINEST, TINV and the other functions used are built into Excel. |
| Reading order | Summary &gt; C-1 to C-5 &gt; Left\_Out &gt; Sensitivity &gt; Compare &gt; Plan &gt; Metering &gt; P07\_Draw. Trace lists every figure quoted in the Word file and the cell it comes from. |
| Blue | Typed input. All typed inputs sit on Params with the source beside them, or in blue on the sheet that uses them. |
| Black | Formula. |
| Grey tabs | Src\_ sheets hold the source files as received. Two changes of layout only: the six rewash tabs sit side by side, and hotel months are stored as dates. |
| Light grey tabs | "C-1 no gen", "C-1 washed", "C-1 all wks" are what-if runs. "Check\_DAB" and "Check\_FTM" run the test where nothing was installed. "Noise\_DAB" and "Noise\_FTM" measure scatter for the Plan. None of these is a verdict. |
| Weekly | One row per plant-week, same row numbers as Src\_Utilities. Adds rewash, clean pounds, the estimated-gas correction and site events. |
| C-1 to C-4 | Settings top left, regression top middle, result top right. Below: all 182 weeks with a status and reason, then the weeks kept. The regression reads only the weeks kept. |
| C-5 | Settings and result at the top, one row per hotel below. |
| Signs | Positive is a saving. Negative means more was used. |
| Re-running | Change a date or rule on Params or in the settings block and everything follows. To add weeks, extend Src\_Utilities, Src\_Rewash and the 182-row blocks. |

**Sheet: Summary**

| Results for the five closed initiatives |   |   |   |   |   |
|---|---|---|---|---|---|
| Positive = saving. Negative = more was used. 90% two-sided intervals. Reporting period 52 weeks, except C-2 (16 weeks) and C-5 (12 months). |   |   |   |   |   |
|   | C-1 KIS ozone | C-2 ORL heat recovery | C-3 TPA water recycling | C-4 JAX lighting and air | C-5 Second Night |
| Measure | Gas | Gas | Water | Electricity | Pounds per occupied room |
| Approved | 0.14 | 0.12 | 0.25 | 0.04 | 0.08 |
| Line | 0.112 | 0.096 | 0.2 | 0.032 | 0.064 |
| Saving | 0.0885 | 0.1071 | 0.2496 | 0.0208 | 0.0506 |
| lower end | 0.0694 | 0.0793 | 0.2407 | -0 | 0.0403 |
| upper end | 0.1068 | 0.1333 | 0.2584 | 0.0408 | 0.0608 |
| VERDICT | Unsuccessful | No verdict | Successful | No verdict | Unsuccessful |
| Reporting weeks used | 52 | 16 | 52 | 52 | 52 |
| Gas, % | 0.0885 | 0.1071 | 0.0317 | 0.0001 | not measured |
| lower | 0.0694 | 0.0793 | 0.0171 | -0.0143 |   |
| upper | 0.1068 | 0.1333 | 0.0459 | 0.0141 |   |
| Water, % | -0.0542 | 0.0043 | 0.2496 | -0.0098 | not measured |
| lower | -0.0724 | -0.0156 | 0.2407 | -0.0202 |   |
| upper | -0.0366 | 0.0235 | 0.2584 | 0.0005 |   |
| Electricity, % | -0.0454 | -0.0064 | -0.0654 | 0.0208 | not measured |
| lower | -0.0671 | -0.0228 | -0.0781 | -0 |   |
| upper | -0.0246 | 0.0095 | -0.0529 | 0.0408 |   |
| Gas saved, therms | 53497.7 | 30305.3 | 24488 | 48.1113 | 17844.6 |
| half-width | 12421.4 | 8540.79 | 11502.4 | 10157.9 |   |
| Water saved, kgal | -1647.19 | 63.7736 | 10669.4 | -382.002 | 1182.01 |
| half-width | 515.514 | 288.997 | 504.371 | 400.219 |   |
| Electricity saved, kWh | -96611.8 | -6588.21 | -173541 | 48743.8 | 69013.2 |
| half-width | 43208 | 16477 | 31420.2 | 48845.9 |   |
| Net at 2025 rates, \$ | 27140.7 | 32194.1 | 134341 | 593.636 | 40099.5 |
| lower | 11946.2 | 22364.3 | 120375 | -12221.7 | 31602.8 |
| upper | 42335.2 | 42024 | 148307 | 13409 | 48688.3 |
| Net, t CO2e | 249.776 | 158.582 | 68.4239 | 17.5595 | 119.255 |
| lower | 182.058 | 112.855 | 6.336 | -39.0975 | 93.9858 |
| upper | 317.493 | 204.31 | 130.512 | 74.2166 | 144.798 |
| Scorecard | 0.1302 | 0.1765 | 0.1621 | -0.0236 | 0.0816 |
| Scorecard verdict | Met | Met | Not met | Not met | Met |
| Capital, \$ | 612000 | 1280000 | 1740000 | 88000 | 146000 |
| Capital / net \$ a year, years | 22.5491 | not annual | 12.9521 | net not above zero | 3.6409 |
| C-5 utilities are worked out from pounds avoided x what one more pound adds at each plant. They are not metered separately, and the interval reflects the pounds only. |   |   |   |   |   |
| C-2 gas is after taking off the boiler re-tune. Its 16 weeks are March to June; no yearly figure is given. No total is shown: the periods and bases differ, and percentages from different plants cannot be added. |   |   |   |   |   |
| Re-tune of 24 Feb 2026, share of ORL gas, taken off C-2 |   | 0.017 |   |   |   |
| Checks |   |   |   |   |   |
| Plant rows in source / matched with a rewash row |   | 1092 | 1092 | OK |   |
| Estimated weeks / corrected next week at the same plant |   | 11 | 11 | OK |   |
| Total gas before / after averaging estimated weeks |   | 13631247 | 13631247 | OK |   |
| Scorecard results that reproduce to 0.1 point |   | 5 | 5 | OK |   |

**Sheet: Compare**

| The Scorecard figures reproduced, and what separates them from the new results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 full weeks before work started against 12 weeks from acceptance, utility divided by pounds over the wash scales (Scorecard v2.1). |   |   |   |   |   |   |   |   |   |   |
| ID | Plant | Work started | Accepted | Use per lb, before | Use per lb, after | Scorecard recomputed | Scorecard as published | New result | Scorecard verdict | New verdict |
| C-1 | KIS | 2025-02-10 | 2025-03-03 | 0.0312 | 0.0272 | 0.1302 | 0.13 | 0.0885 | Met | Unsuccessful |
| C-2 | ORL | 2026-02-16 | 2026-03-09 | 0.03 | 0.0247 | 0.1765 | 0.177 | 0.1071 | Met | No verdict |
| C-3 | TPA | 2025-03-03 | 2025-03-24 | 0.0015 | 0.0013 | 0.1621 | 0.162 | 0.2496 | Not met | Successful |
| C-4 | JAX | 2025-05-12 | 2025-06-09 | 0.1124 | 0.1151 | -0.0236 | -0.024 | 0.0208 | Not met | No verdict |
| C-5 | 4 plants |   |   | 10.6403 | 9.7723 | 0.0816 | 0.082 | 0.0506 | Met | Unsuccessful |
| What moved between the two Scorecard windows |   |   |   |   |   |   |   |   |   |   |
| ID | Plant | Healthcare share of pounds, before | after | Inlet water F, before | after | Rewash share of pounds, before | after |   |   |   |
| C-1 | KIS | 0.2606 | 0.173 | 71.4917 | 73.3333 | 0.039 | 0.0925 |   |   |   |
| C-2 | ORL | 0.0675 | 0.0662 | 70.6917 | 73.8833 | 0.0366 | 0.0378 |   |   |   |
| C-3 | TPA | 0.1406 | 0.2569 | 70.1167 | 74.9417 | 0.0366 | 0.0367 |   |   |   |
| C-4 | JAX | 0.373 | 0.4131 | 70.8083 | 79.125 | 0.0402 | 0.0386 |   |   |   |
| Rewash at KIS, share of pounds washed, over the test periods |   |   |   |   |   |   |   |   |   |   |
| Baseline |   |   | all / hosp / hc | 0.0379 | 0.0362 | 0.0435 |   |   |   |   |
| Reporting period |   |   |   | 0.092 | 0.0919 | 0.0926 |   |   |   |   |
| Extra pounds rewashed at KIS in the reporting year |   |   |   | 1,115,679.46 |   |   |   |   |   |   |

**Sheet: Sensitivity**

| What changes if a choice is made differently |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| None of these is the verdict. They show which choices matter. |   |   |   |   |   |   |
| Initiative | Run | Saving | Lower end | Upper end | Line | Verdict would be |
| C-1 | VERDICT RUN | 0.0885 | 0.0694 | 0.1068 | 0.112 | Unsuccessful |
| C-1 | Three generator-failure weeks left out | 0.0938 | 0.0781 | 0.1091 | 0.112 | Unsuccessful |
| C-1 | Pounds over the wash scales, rewash counted as production | 0.1225 | 0.1039 | 0.1404 | 0.112 | No verdict |
| C-1 | All weeks to June 2026 | 0.0912 | 0.074 | 0.1079 | 0.112 | Unsuccessful |
| C-2 | VERDICT RUN | 0.1071 | 0.0793 | 0.1333 | 0.096 | No verdict |
| C-2 | Boiler repair not taken off | 0.1223 | 0.095 | 0.148 | 0.096 | No verdict |
| C-2 | Boilers 50% of plant gas | 0.1097 | 0.082 | 0.1358 | 0.096 | No verdict |
| C-2 | Boilers 70% of plant gas | 0.1046 | 0.0767 | 0.1308 | 0.096 | No verdict |
| C-3 | VERDICT RUN | 0.2496 | 0.2407 | 0.2584 | 0.2 | Successful |
| C-4 | VERDICT RUN | 0.0208 | -0 | 0.0408 | 0.032 | No verdict |
| C-5 | VERDICT RUN | 0.0506 | 0.0403 | 0.0608 | 0.064 | Unsuccessful |
| C-5 | Nine hotels that withdrew left out | 0.051 | 0.0404 | 0.0614 | 0.064 | Unsuccessful |
| C-5 | Compared only with hotels called that declined | 0.0457 | 0.0277 | 0.0632 | 0.064 | Unsuccessful |
| C-5 | Base year includes the quarter used to choose the hotels | 0.0688 | 0.0589 | 0.0787 | 0.064 | No verdict |
| False-alarm check: utilities and plants where no saving was possible |   |   |   |   |   |   |
| Sheet | Test | Saving | Lower end | Upper end |   | Includes zero? |
| Check\_DAB | DAB, nothing installed: gas | 0.0275 | 0.0114 | 0.0432 |   | No |
| Check\_DAB | DAB: water | 0.0161 | 0.0049 | 0.027 |   | No |
| Check\_DAB | DAB: electricity | 0.006 | -0.0099 | 0.0214 |   | Yes |
| Check\_FTM | FTM, nothing installed: gas | -0.0177 | -0.0369 | 0.0009 |   | Yes |
| Check\_FTM | FTM: water | -0.0006 | -0.0109 | 0.0094 |   | Yes |
| Check\_FTM | FTM: electricity | 0.0124 | -0.0056 | 0.0298 |   | Yes |
| C-4 | JAX lighting job: gas | 0.0001 | -0.0143 | 0.0141 |   | Yes |
| C-4 | JAX lighting job: water | -0.0098 | -0.0202 | 0.0005 |   | Yes |
|   | Intervals that include zero / tests run. About nine in ten expected. | 6 | 8 |   |   |   |
|   | Largest false saving found | 0.0275 |   |   |   |   |

**Sheet: C-1**

| C-1: KIS ozone low-temperature wash |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant-meter test. Steps and row order follow Section 3 of the Method. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   | Regression, one per utility |   |   |   |   | Result |   |   |   |   |   |   |
| ID | C-1 |   |   | Cell | Gas, therms | Water, kgal | Electricity, kWh |   | Saving on the named utility | 0.0885 |   |   |   |   |   |
| Plant | KIS |   |   | Step (change per week) | -1028.8 | 31.6767 | 1857.92 |   | lower end | 0.0694 |   |   |   |   |   |
| Utility named in the Register | Gas |   |   | Inlet water, per F | -69.0918 | -0.8647 | 18.9729 |   | upper end | 0.1068 |   |   |   |   |   |
| Approved saving | 0.14 |   |   | Outdoor air, per F | 0.8132 | 0.1415 | 127.897 |   | Line | 0.112 |   |   |   |   |   |
| Line, 80% of approved | 0.112 |   |   | Healthcare, per 000 lb | 32.3282 | 2.5901 | 85.7557 |   | VERDICT | Unsuccessful |   |   |   |   |   |
| Baseline starts | 2023-01-02 |   |   | Hospitality, per 000 lb | 20.4687 | 1.3317 | 75.4663 |   | Net of all three utilities, \$ | 27140.7 |   |   |   |   |   |
| Work started | 2025-02-10 |   |   | Fixed use per week | 8868.05 | 101.39 | 2546.15 |   | half-width, \$ | 15194.5 |   |   |   |   |   |
| Commissioning complete | 2025-03-31 |   |   | Standard error of the step | 87.907 | 4.8197 | 316.161 |   | Net, t CO2e | 249.776 |   |   |   |   |   |
| Reporting weeks, maximum | 52 |   |   | Scatter left over, per week | 374.448 | 20.5299 | 1346.71 |   | half-width, t CO2e | 67.7179 |   |   |   |   |   |
| Last reporting week | 2026-03-23 |   |   | Degrees of freedom | 155 | 155 | 155 |   | Distance from estimate to line | 0.0235 |   |   |   |   |   |
| Overlap taken off, share of use | 0 |   |   | R squared | 0.9442 | 0.9403 | 0.8233 |   | Interval could be this many times wider before the verdict changed | 1.2827 |   |   |   |   |   |
| Pounds used | Clean |   |   | Lag-1 correlation of scatter | 0.459 | 0.2142 | 0.4322 |   | Half-width factor (scatter x widening x t), % of use | 0.0875 |   |   |   |   |   |
| Sensitivity only: also leave out from |   |   |   | Widening factor | 1.6422 | 1.243 | 1.5883 |   | Reporting weeks needed for a verdict if the estimate holds | have one |   |   |   |   |   |
| Sensitivity only: to |   |   |   | t value, 90% | 1.6547 | 1.6547 | 1.6547 |   |   |   |   |   |   |   |   |
| Weeks in the regression | 161 |   |   | Average use per reporting week | 10600.4 | 615.921 | 42789.2 |   |   |   |   |   |   |   |   |
| of which baseline | 109 |   |   | Half-width, per week | 238.874 | 9.9137 | 830.924 |   |   |   |   |   |   |   |   |
| of which reporting | 52 |   |   | Would have used, per week | 11629.2 | 584.244 | 40931.3 |   |   |   |   |   |   |   |   |
| Weeks left out | 8 |   |   | Saving, per week | 1028.8 | -31.6767 | -1857.92 |   |   |   |   |   |   |   |   |
| Weeks after the reporting period | 13 |   |   | SAVING, % of would-have-used | 0.0885 | -0.0542 | -0.0454 |   |   |   |   |   |   |   |   |
|   |   |   |   | lower end | 0.0694 | -0.0724 | -0.0671 |   |   |   |   |   |   |   |   |
|   |   |   |   | upper end | 0.1068 | -0.0366 | -0.0246 |   |   |   |   |   |   |   |   |
|   |   |   |   | Saving over the reporting period | 53497.7 | -1647.19 | -96611.8 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width | 12421.4 | 515.514 | 43208 |   |   |   |   |   |   |   |   |
|   |   |   |   | At 2025 rates, \$ | 56707.6 | -19519.2 | -10047.6 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, \$ | 13166.7 | 6108.84 | 4493.64 |   |   |   |   |   |   |   |   |
|   |   |   |   | t CO2e | 284.073 | 0 | -34.2972 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, t CO2e | 65.9578 | 0 | 15.3389 |   |   |   |   |   |   |   |   |
|   |   |   |   | Scatter, % of average use | 0.0308 | 0.0309 | 0.0309 |   |   |   |   |   |   |   |   |
| All weeks, with the reason for each one left out |   |   |   |   |   |   |   |   |   |   |   |   | Weeks kept, in order: the regression reads this block only |   |   |
| Week no. | Week | Row in Weekly | Gas | Water | Electricity | Hospitality, 000 lb | Healthcare, 000 lb | Outdoor F | Inlet F | Status | Keep no. | Left-out no. | No. | Row | Week |
| 1 | 2023-01-02 | 5 | 11152 | 548.6 | 38320 | 286.81 | 47.83 | 63.5 | 71 | Baseline | 1 |   | 1 | 1 | 2023-01-02 |
| 2 | 2023-01-09 | 11 | 10576 | 547.8 | 36760 | 265.24 | 48.7 | 65.3 | 70.9 | Baseline | 2 |   | 2 | 2 | 2023-01-09 |
| 3 | 2023-01-16 | 17 | 10995 | 511.6 | 33880 | 253.83 | 49.35 | 62.1 | 67.9 | Baseline | 3 |   | 3 | 3 | 2023-01-16 |
| 4 | 2023-01-23 | 23 | 10741 | 574.1 | 35730 | 281.59 | 45.01 | 57.5 | 70.5 | Baseline | 4 |   | 4 | 4 | 2023-01-23 |
| 5 | 2023-01-30 | 29 | 11406 | 590.8 | 37300 | 309.12 | 47.91 | 61.8 | 70.6 | Baseline | 5 |   | 5 | 5 | 2023-01-30 |
| 6 | 2023-02-06 | 35 | 12006 | 610.5 | 37700 | 329.27 | 45.94 | 62.1 | 69.8 | Baseline | 6 |   | 6 | 6 | 2023-02-06 |
| 7 | 2023-02-13 | 41 | 12002 | 569.8 | 36870 | 308.86 | 46.94 | 60.7 | 71.5 | Baseline | 7 |   | 7 | 7 | 2023-02-13 |
| 8 | 2023-02-20 | 47 | 12830 | 622.9 | 40800 | 342.83 | 48.41 | 58.6 | 69 | Baseline | 8 |   | 8 | 8 | 2023-02-20 |
| 9 | 2023-02-27 | 53 | 11525 | 535.6 | 39150 | 304.04 | 46.95 | 63.4 | 68.9 | Baseline | 9 |   | 9 | 9 | 2023-02-27 |
| 10 | 2023-03-06 | 59 | 12428 | 638.2 | 42030 | 340.09 | 48.42 | 59.5 | 69.9 | Baseline | 10 |   | 10 | 10 | 2023-03-06 |
| 11 | 2023-03-13 | 65 | 11297 | 579.1 | 38800 | 287.39 | 47.76 | 65 | 70.7 | Baseline | 11 |   | 11 | 11 | 2023-03-13 |
| 12 | 2023-03-20 | 71 | 11778 | 579.1 | 42310 | 320.47 | 44.34 | 66.6 | 72.1 | Baseline | 12 |   | 12 | 12 | 2023-03-20 |
| 13 | 2023-03-27 | 77 | 12199 | 546.3 | 40390 | 299.96 | 45.3 | 74.1 | 73.1 | Baseline | 13 |   | 13 | 13 | 2023-03-27 |
| 14 | 2023-04-03 | 83 | 12084 | 566.9 | 38730 | 307.15 | 45.91 | 71.9 | 72 | Baseline | 14 |   | 14 | 14 | 2023-04-03 |
| 15 | 2023-04-10 | 89 | 12281 | 584.9 | 42580 | 323.3 | 45.52 | 72.7 | 74.6 | Baseline | 15 |   | 15 | 15 | 2023-04-10 |
| 16 | 2023-04-17 | 95 | 12327 | 623.6 | 42510 | 326.82 | 47.82 | 73.1 | 73.4 | Baseline | 16 |   | 16 | 16 | 2023-04-17 |
| 17 | 2023-04-24 | 101 | 11645 | 564.7 | 39520 | 293.27 | 45.3 | 72.5 | 75.3 | Baseline | 17 |   | 17 | 17 | 2023-04-24 |
| 18 | 2023-05-01 | 107 | 10803 | 542.2 | 39540 | 280.73 | 44.83 | 73.8 | 76.4 | Baseline | 18 |   | 18 | 18 | 2023-05-01 |
| 19 | 2023-05-08 | 113 | 11564 | 571.3 | 42230 | 308.31 | 46.74 | 74.5 | 75.4 | Baseline | 19 |   | 19 | 19 | 2023-05-08 |
| 20 | 2023-05-15 | 119 | 11111 | 523.6 | 42640 | 282.24 | 48.39 | 79.3 | 75.9 | Baseline | 20 |   | 20 | 20 | 2023-05-15 |
| 21 | 2023-05-22 | 125 | 11053 | 595.2 | 42380 | 286 | 50.3 | 82.1 | 76.7 | Baseline | 21 |   | 21 | 21 | 2023-05-22 |
| 22 | 2023-05-29 | 131 | 11979 | 626.4 | 43640 | 333.02 | 47.32 | 78.8 | 77.7 | Baseline | 22 |   | 22 | 22 | 2023-05-29 |
| 23 | 2023-06-05 | 137 | 11459 | 602.2 | 43490 | 324.98 | 42.88 | 80.5 | 78 | Baseline | 23 |   | 23 | 23 | 2023-06-05 |
| 24 | 2023-06-12 | 143 | 11676 | 638.5 | 45430 | 329.43 | 48.44 | 83.5 | 79.2 | Baseline | 24 |   | 24 | 24 | 2023-06-12 |
| 25 | 2023-06-19 | 149 | 12087 | 576.7 | 43410 | 333.14 | 47.09 | 86.3 | 78.5 | Baseline | 25 |   | 25 | 25 | 2023-06-19 |
| 26 | 2023-06-26 | 155 | 11939 | 559.2 | 44000 | 321.49 | 49.61 | 87.2 | 81.7 | Baseline | 26 |   | 26 | 26 | 2023-06-26 |
| 27 | 2023-07-03 | 161 | 11116 | 567.8 | 40850 | 300.78 | 50.19 | 89.4 | 79.7 | Baseline | 27 |   | 27 | 27 | 2023-07-03 |

… (155 more rows and more columns in the original file)

**Sheet: C-2**

| C-2: ORL wastewater heat recovery |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant-meter test. Steps and row order follow Section 3 of the Method. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   | Regression, one per utility |   |   |   |   | Result |   |   |   |   |   |   |
| ID | C-2 |   |   | Cell | Gas, therms | Water, kgal | Electricity, kWh |   | Saving on the named utility | 0.1071 |   |   |   |   |   |
| Plant | ORL |   |   | Step (change per week) | -2199.74 | -3.9859 | 411.763 |   | lower end | 0.0793 |   |   |   |   |   |
| Utility named in the Register | Gas |   |   | Inlet water, per F | -1.7151 | -2.7521 | 34.8277 |   | upper end | 0.1333 |   |   |   |   |   |
| Approved saving | 0.12 |   |   | Outdoor air, per F | -28.9411 | 1.1195 | 191.411 |   | Line | 0.096 |   |   |   |   |   |
| Line, 80% of approved | 0.096 |   |   | Healthcare, per 000 lb | 31.2737 | 2.0214 | -52.7389 |   | VERDICT | No verdict |   |   |   |   |   |
| Baseline starts | 2023-01-02 |   |   | Hospitality, per 000 lb | 20.2051 | 1.2412 | 72.8193 |   | Net of all three utilities, \$ | 32194.1 |   |   |   |   |   |
| Work started | 2026-02-16 |   |   | Fixed use per week | 7348.02 | 247.898 | 7831.66 |   | half-width, \$ | 9829.83 |   |   |   |   |   |
| Commissioning complete | 2026-03-09 |   |   | Standard error of the step | 198.28 | 7.4659 | 505.947 |   | Net, t CO2e | 158.582 |   |   |   |   |   |
| Reporting weeks, maximum | 52 |   |   | Scatter left over, per week | 713.643 | 26.871 | 1820.99 |   | half-width, t CO2e | 45.7273 |   |   |   |   |   |
| Last reporting week | 2026-06-22 |   |   | Degrees of freedom | 172 | 172 | 172 |   | Distance from estimate to line | 0.0111 |   |   |   |   |   |
| Overlap taken off, share of use | 0.017 |   |   | R squared | 0.6688 | 0.8164 | 0.7802 |   | Interval could be this many times wider before the verdict changed | n/a |   |   |   |   |   |
| Pounds used | Clean |   |   | Lag-1 correlation of scatter | 0.4656 | 0.3631 | 0.2047 |   | Half-width factor (scatter x widening x t), % of use | 0.1105 |   |   |   |   |   |
| Sensitivity only: also leave out from |   |   |   | Widening factor | 1.656 | 1.4629 | 1.2308 |   | Reporting weeks needed for a verdict if the estimate holds | 251.976 |   |   |   |   |   |
| Sensitivity only: to |   |   |   | t value, 90% | 1.6538 | 1.6538 | 1.6538 |   |   |   |   |   |   |   |   |
| Weeks in the regression | 178 |   |   | Average use per reporting week | 15785.7 | 914.888 | 64630 |   |   |   |   |   |   |   |   |
| of which baseline | 162 |   |   | Half-width, per week | 543.028 | 18.0623 | 1029.81 |   |   |   |   |   |   |   |   |
| of which reporting | 16 |   |   | Would have used, per week | 17679.8 | 918.873 | 64218.2 |   |   |   |   |   |   |   |   |
| Weeks left out | 4 |   |   | Saving, per week | 1894.08 | 3.9859 | -411.763 |   |   |   |   |   |   |   |   |
| Weeks after the reporting period | 0 |   |   | SAVING, % of would-have-used | 0.1071 | 0.0043 | -0.0064 |   |   |   |   |   |   |   |   |
|   |   |   |   | lower end | 0.0793 | -0.0156 | -0.0228 |   |   |   |   |   |   |   |   |
|   |   |   |   | upper end | 0.1333 | 0.0235 | 0.0095 |   |   |   |   |   |   |   |   |
|   |   |   |   | Saving over the reporting period | 30305.3 | 63.7736 | -6588.21 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width | 8540.79 | 288.997 | 16477 |   |   |   |   |   |   |   |   |
|   |   |   |   | At 2025 rates, \$ | 32123.6 | 755.717 | -685.174 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, \$ | 9053.24 | 3424.62 | 1713.61 |   |   |   |   |   |   |   |   |
|   |   |   |   | t CO2e | 160.921 | 0 | -2.3388 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, t CO2e | 45.3516 | 0 | 5.8493 |   |   |   |   |   |   |   |   |
|   |   |   |   | Scatter, % of average use | 0.0422 | 0.0312 | 0.0299 |   |   |   |   |   |   |   |   |
| All weeks, with the reason for each one left out |   |   |   |   |   |   |   |   |   |   |   |   | Weeks kept, in order: the regression reads this block only |   |   |
| Week no. | Week | Row in Weekly | Gas | Water | Electricity | Hospitality, 000 lb | Healthcare, 000 lb | Outdoor F | Inlet F | Status | Keep no. | Left-out no. | No. | Row | Week |
| 1 | 2023-01-02 | 6 | 18469 | 909.5 | 67600 | 572.76 | 39.04 | 67.1 | 70.4 | Baseline | 1 |   | 1 | 1 | 2023-01-02 |
| 2 | 2023-01-09 | 12 | 17984 | 903.7 | 62160 | 579.11 | 38.98 | 61.5 | 70.1 | Baseline | 2 |   | 2 | 2 | 2023-01-09 |
| 3 | 2023-01-16 | 18 | 18289 | 919.1 | 61940 | 569.44 | 40.26 | 63.8 | 70.3 | Baseline | 3 |   | 3 | 3 | 2023-01-16 |
| 4 | 2023-01-23 | 24 | 16945 | 791.1 | 59360 | 497.64 | 39.6 | 65.1 | 70.3 | Baseline | 4 |   | 4 | 4 | 2023-01-23 |
| 5 | 2023-01-30 | 30 | 16629 | 788.8 | 57500 | 487.44 | 36.55 | 63.6 | 70.4 | Baseline | 5 |   | 5 | 5 | 2023-01-30 |
| 6 | 2023-02-06 | 36 | 16730 | 783.1 | 55200 | 485.92 | 37.28 | 60.9 | 67.9 | Baseline | 6 |   | 6 | 6 | 2023-02-06 |
| 7 | 2023-02-13 | 42 | 17493 | 843.2 | 57810 | 529.7 | 38.33 | 62.8 | 70.3 | Baseline | 7 |   | 7 | 7 | 2023-02-13 |
| 8 | 2023-02-20 | 48 | 17620 | 834.4 | 58520 | 535.6 | 40.84 | 59.5 | 69.3 | Baseline | 8 |   | 8 | 8 | 2023-02-20 |
| 9 | 2023-02-27 | 54 | 17125 | 883.8 | 60450 | 553.93 | 39.42 | 62.1 | 71 | Baseline | 9 |   | 9 | 9 | 2023-02-27 |
| 10 | 2023-03-06 | 60 | 16736 | 921.9 | 62850 | 570.77 | 41.61 | 68.3 | 71.2 | Baseline | 10 |   | 10 | 10 | 2023-03-06 |
| 11 | 2023-03-13 | 66 | 16359 | 930.8 | 59100 | 545.5 | 43.17 | 68.5 | 71.1 | Baseline | 11 |   | 11 | 11 | 2023-03-13 |
| 12 | 2023-03-20 | 72 | 16887 | 985.7 | 65360 | 605.07 | 41.05 | 63.7 | 71.5 | Baseline | 12 |   | 12 | 12 | 2023-03-20 |
| 13 | 2023-03-27 | 78 | 17136 | 954.5 | 67420 | 591.31 | 41.69 | 69.4 | 71.6 | Baseline | 13 |   | 13 | 13 | 2023-03-27 |
| 14 | 2023-04-03 | 84 | 19504 | 933.9 | 64220 | 575.43 | 40.93 | 69.6 | 73 | Baseline | 14 |   | 14 | 14 | 2023-04-03 |
| 15 | 2023-04-10 | 90 | 17982 | 882 | 58690 | 533.77 | 40.77 | 64.1 | 71.9 | Baseline | 15 |   | 15 | 15 | 2023-04-10 |
| 16 | 2023-04-17 | 96 | 16325 | 845.8 | 54950 | 486.02 | 43.54 | 70.1 | 73.2 | Baseline | 16 |   | 16 | 16 | 2023-04-17 |
| 17 | 2023-04-24 | 102 | 16587 | 844.8 | 56970 | 498.85 | 45.84 | 75.4 | 74.6 | Baseline | 17 |   | 17 | 17 | 2023-04-24 |
| 18 | 2023-05-01 | 108 | 17386 | 827.3 | 57110 | 495.11 | 44.1 | 71.7 | 76.1 | Baseline | 18 |   | 18 | 18 | 2023-05-01 |
| 19 | 2023-05-08 | 114 | 16174 | 786.9 | 58310 | 488.4 | 40.53 | 74.7 | 76.9 | Baseline | 19 |   | 19 | 19 | 2023-05-08 |
| 20 | 2023-05-15 | 120 | 14959 | 773.2 | 56560 | 460.04 | 36.81 | 74.3 | 76.5 | Baseline | 20 |   | 20 | 20 | 2023-05-15 |
| 21 | 2023-05-22 | 126 | 15579 | 789.7 | 56010 | 482.45 | 40.86 | 74.8 | 76.7 | Baseline | 21 |   | 21 | 21 | 2023-05-22 |
| 22 | 2023-05-29 | 132 | 16173 | 875.9 | 63880 | 550.18 | 41.76 | 81.7 | 79.5 | Baseline | 22 |   | 22 | 22 | 2023-05-29 |
| 23 | 2023-06-05 | 138 | 16277 | 823 | 61750 | 505.27 | 42.47 | 78.1 | 78.2 | Baseline | 23 |   | 23 | 23 | 2023-06-05 |
| 24 | 2023-06-12 | 144 | 15277 | 795.4 | 61770 | 486.01 | 41.49 | 81.6 | 78.6 | Baseline | 24 |   | 24 | 24 | 2023-06-12 |
| 25 | 2023-06-19 | 150 | 16620 | 911.8 | 66000 | 566.58 | 42.01 | 81.5 | 80.4 | Baseline | 25 |   | 25 | 25 | 2023-06-19 |
| 26 | 2023-06-26 | 156 | 14868 | 811.2 | 57360 | 477.18 | 38.39 | 86.8 | 79.5 | Baseline | 26 |   | 26 | 26 | 2023-06-26 |
| 27 | 2023-07-03 | 162 | 15619 | 843.8 | 59050 | 479.39 | 39.02 | 83.5 | 80.5 | Baseline | 27 |   | 27 | 27 | 2023-07-03 |

… (155 more rows and more columns in the original file)

**Sheet: C-3**

| C-3: TPA wash-water recycling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant-meter test. Steps and row order follow Section 3 of the Method. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   | Regression, one per utility |   |   |   |   | Result |   |   |   |   |   |   |
| ID | C-3 |   |   | Cell | Gas, therms | Water, kgal | Electricity, kWh |   | Saving on the named utility | 0.2496 |   |   |   |   |   |
| Plant | TPA |   |   | Step (change per week) | -470.923 | -205.18 | 3337.34 |   | lower end | 0.2407 |   |   |   |   |   |
| Utility named in the Register | Water |   |   | Inlet water, per F | -69.9929 | -0.3602 | 11.6488 |   | upper end | 0.2584 |   |   |   |   |   |
| Approved saving | 0.25 |   |   | Outdoor air, per F | 4.1779 | 0.0025 | 156.513 |   | Line | 0.2 |   |   |   |   |   |
| Line, 80% of approved | 0.2 |   |   | Healthcare, per 000 lb | 32.0267 | 2.6443 | 87.5411 |   | VERDICT | Successful |   |   |   |   |   |
| Baseline starts | 2023-01-02 |   |   | Hospitality, per 000 lb | 20.0821 | 1.1784 | 69.3742 |   | Net of all three utilities, \$ | 134341 |   |   |   |   |   |
| Work started | 2025-03-03 |   |   | Fixed use per week | 8931.47 | 114.805 | 3949.61 |   | half-width, \$ | 13966.3 |   |   |   |   |   |
| Commissioning complete | 2025-04-07 |   |   | Standard error of the step | 95.8319 | 4.3903 | 272.454 |   | Net, t CO2e | 68.4239 |   |   |   |   |   |
| Reporting weeks, maximum | 52 |   |   | Scatter left over, per week | 463.592 | 21.2384 | 1318.01 |   | half-width, t CO2e | 62.0879 |   |   |   |   |   |
| Last reporting week | 2026-03-30 |   |   | Degrees of freedom | 156 | 156 | 156 |   | Distance from estimate to line | 0.0496 |   |   |   |   |   |
| Overlap taken off, share of use | 0 |   |   | R squared | 0.8907 | 0.959 | 0.9313 |   | Interval could be this many times wider before the verdict changed | 5.5374 |   |   |   |   |   |
| Pounds used | Clean |   |   | Lag-1 correlation of scatter | 0.3211 | 0.2813 | 0.2848 |   | Half-width factor (scatter x widening x t), % of use | 0.0571 |   |   |   |   |   |
| Sensitivity only: also leave out from |   |   |   | Widening factor | 1.395 | 1.3352 | 1.3403 |   | Reporting weeks needed for a verdict if the estimate holds | have one |   |   |   |   |   |
| Sensitivity only: to |   |   |   | t value, 90% | 1.6547 | 1.6547 | 1.6547 |   |   |   |   |   |   |   |   |
| Weeks in the regression | 162 |   |   | Average use per reporting week | 14392.8 | 616.802 | 54378.3 |   |   |   |   |   |   |   |   |
| of which baseline | 110 |   |   | Half-width, per week | 221.2 | 9.6994 | 604.235 |   |   |   |   |   |   |   |   |
| of which reporting | 52 |   |   | Would have used, per week | 14863.8 | 821.982 | 51040.9 |   |   |   |   |   |   |   |   |
| Weeks left out | 8 |   |   | Saving, per week | 470.923 | 205.18 | -3337.34 |   |   |   |   |   |   |   |   |
| Weeks after the reporting period | 12 |   |   | SAVING, % of would-have-used | 0.0317 | 0.2496 | -0.0654 |   |   |   |   |   |   |   |   |
|   |   |   |   | lower end | 0.0171 | 0.2407 | -0.0781 |   |   |   |   |   |   |   |   |
|   |   |   |   | upper end | 0.0459 | 0.2584 | -0.0529 |   |   |   |   |   |   |   |   |
|   |   |   |   | Saving over the reporting period | 24488 | 10669.4 | -173541 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width | 11502.4 | 504.371 | 31420.2 |   |   |   |   |   |   |   |   |
|   |   |   |   | At 2025 rates, \$ | 25957.2 | 126432 | -18048.3 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, \$ | 12192.5 | 5976.79 | 3267.71 |   |   |   |   |   |   |   |   |
|   |   |   |   | t CO2e | 130.031 | 0 | -61.6072 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, t CO2e | 61.0777 | 0 | 11.1542 |   |   |   |   |   |   |   |   |
|   |   |   |   | Scatter, % of average use | 0.0331 | 0.0306 | 0.0263 |   |   |   |   |   |   |   |   |
| All weeks, with the reason for each one left out |   |   |   |   |   |   |   |   |   |   |   |   | Weeks kept, in order: the regression reads this block only |   |   |
| Week no. | Week | Row in Weekly | Gas | Water | Electricity | Hospitality, 000 lb | Healthcare, 000 lb | Outdoor F | Inlet F | Status | Keep no. | Left-out no. | No. | Row | Week |
| 1 | 2023-01-02 | 7 | 14726 | 806.9 | 52050 | 361.49 | 128.42 | 63.2 | 71.1 | Baseline | 1 |   | 1 | 1 | 2023-01-02 |
| 2 | 2023-01-09 | 13 | 15896 | 885.5 | 53830 | 402.5 | 124.91 | 59.1 | 69.7 | Baseline | 2 |   | 2 | 2 | 2023-01-09 |
| 3 | 2023-01-16 | 19 | 16001 | 870.4 | 51940 | 361.06 | 129.17 | 66.6 | 69.6 | Baseline | 3 |   | 3 | 3 | 2023-01-16 |
| 4 | 2023-01-23 | 25 | 17283 | 892.6 | 50560 | 403.13 | 119.91 | 58.9 | 70.4 | Baseline | 4 |   | 4 | 4 | 2023-01-23 |
| 5 | 2023-01-30 | 31 | 16708 | 867.3 | 50270 | 386.51 | 117.71 | 64 | 68.3 | Baseline | 5 |   | 5 | 5 | 2023-01-30 |
| 6 | 2023-02-06 | 37 | 16517 | 892.9 | 51520 | 406.07 | 113.84 | 59.1 | 69.1 | Baseline | 6 |   | 6 | 6 | 2023-02-06 |
| 7 | 2023-02-13 | 43 | 16331 | 897.8 | 52150 | 396.65 | 113.74 | 58.7 | 69.5 | Baseline | 7 |   | 7 | 7 | 2023-02-13 |
| 8 | 2023-02-20 | 49 | 16683 | 964.5 | 56850 | 433.92 | 118.78 | 61.8 | 70.1 | Baseline | 8 |   | 8 | 8 | 2023-02-20 |
| 9 | 2023-02-27 | 55 | 16021 | 894.6 | 54570 | 425.49 | 117.95 | 61.9 | 70.6 | Baseline | 9 |   | 9 | 9 | 2023-02-27 |
| 10 | 2023-03-06 | 61 | 15023 | 854.4 | 52390 | 382.92 | 119.22 | 62.6 | 70.4 | Baseline | 10 |   | 10 | 10 | 2023-03-06 |
| 11 | 2023-03-13 | 67 | 15656 | 857.4 | 52980 | 383.12 | 129.78 | 71.8 | 71.2 | Baseline | 11 |   | 11 | 11 | 2023-03-13 |
| 12 | 2023-03-20 | 73 | 14575 | 820.1 | 49770 | 322.32 | 130.61 | 69 | 71.6 | Baseline | 12 |   | 12 | 12 | 2023-03-20 |
| 13 | 2023-03-27 | 79 | 14572 | 812.2 | 52190 | 310.38 | 130.21 | 72.2 | 71.1 | Baseline | 13 |   | 13 | 13 | 2023-03-27 |
| 14 | 2023-04-03 | 85 | 15692 | 811.1 | 53190 | 348.01 | 130.38 | 69.7 | 72 | Baseline | 14 |   | 14 | 14 | 2023-04-03 |
| 15 | 2023-04-10 | 91 | 16293 | 848.3 | 50380 | 351.86 | 129.88 | 71.6 | 72.9 | Baseline | 15 |   | 15 | 15 | 2023-04-10 |
| 16 | 2023-04-17 | 97 | 15745 | 833 | 50040 | 344.16 | 132.76 | 75.2 | 73.1 | Baseline | 16 |   | 16 | 16 | 2023-04-17 |
| 17 | 2023-04-24 | 103 | 15738 | 841.4 | 52130 | 359.7 | 133.49 | 71.2 | 74.5 | Baseline | 17 |   | 17 | 17 | 2023-04-24 |
| 18 | 2023-05-01 | 109 | 15556 | 912.6 | 53870 | 401.29 | 124.27 | 70.9 | 74.5 | Baseline | 18 |   | 18 | 18 | 2023-05-01 |
| 19 | 2023-05-08 | 115 | 16292 | 906.5 | 53500 | 400.46 | 122.3 | 78.7 | 76.3 | Baseline | 19 |   | 19 | 19 | 2023-05-08 |
| 20 | 2023-05-15 | 121 | 15594 | 940.8 | 53550 | 407.71 | 124.8 | 75.4 | 76.1 | Baseline | 20 |   | 20 | 20 | 2023-05-15 |
| 21 | 2023-05-22 | 127 | 14996 | 913.1 | 52340 | 378.39 | 127.44 | 77.8 | 77.5 | Baseline | 21 |   | 21 | 21 | 2023-05-22 |
| 22 | 2023-05-29 | 133 | 16024 | 890.8 | 55320 | 396.05 | 127.38 | 76.1 | 78.8 | Baseline | 22 |   | 22 | 22 | 2023-05-29 |
| 23 | 2023-06-05 | 139 | 15313 | 888.8 | 56560 | 393.58 | 127.46 | 85.6 | 78.6 | Baseline | 23 |   | 23 | 23 | 2023-06-05 |
| 24 | 2023-06-12 | 145 | 15101 | 871.3 | 59050 | 396.15 | 125.57 | 82 | 79.8 | Baseline | 24 |   | 24 | 24 | 2023-06-12 |
| 25 | 2023-06-19 | 151 | 15368 | 864.3 | 53780 | 347.13 | 123.34 | 79.8 | 79.4 | Baseline | 25 |   | 25 | 25 | 2023-06-19 |
| 26 | 2023-06-26 | 157 | 14828 | 782.2 | 51490 | 324.36 | 115.15 | 88.4 | 80.9 | Baseline | 26 |   | 26 | 26 | 2023-06-26 |
| 27 | 2023-07-03 | 163 | 14796 | 847.2 | 53030 | 353.63 | 127.99 | 85.4 | 80.3 | Baseline | 27 |   | 27 | 27 | 2023-07-03 |

… (155 more rows and more columns in the original file)

**Sheet: C-4**

| C-4: JAX lighting and compressed air |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant-meter test. Steps and row order follow Section 3 of the Method. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   | Regression, one per utility |   |   |   |   | Result |   |   |   |   |   |   |
| ID | C-4 |   |   | Cell | Gas, therms | Water, kgal | Electricity, kWh |   | Saving on the named utility | 0.0208 |   |   |   |   |   |
| Plant | JAX |   |   | Step (change per week) | -0.9252 | 7.3462 | -937.382 |   | lower end | -0 |   |   |   |   |   |
| Utility named in the Register | Electricity |   |   | Inlet water, per F | -11.7884 | 0.7729 | 125.494 |   | upper end | 0.0408 |   |   |   |   |   |
| Approved saving | 0.04 |   |   | Outdoor air, per F | -13.2207 | -0.2196 | 150.836 |   | Line | 0.032 |   |   |   |   |   |
| Line, 80% of approved | 0.032 |   |   | Healthcare, per 000 lb | 29.1758 | 1.9923 | 68.502 |   | VERDICT | No verdict |   |   |   |   |   |
| Baseline starts | 2023-01-02 |   |   | Hospitality, per 000 lb | 21.1883 | 1.4879 | 80.534 |   | Net of all three utilities, \$ | 593.636 |   |   |   |   |   |
| Work started | 2025-05-12 |   |   | Fixed use per week | 6061.18 | 52.2739 | -4143.68 |   | half-width, \$ | 12815.4 |   |   |   |   |   |
| Commissioning complete | 2025-06-09 |   |   | Standard error of the step | 80.561 | 3.6943 | 271.883 |   | Net, t CO2e | 17.5595 |   |   |   |   |   |
| Reporting weeks, maximum | 52 |   |   | Scatter left over, per week | 464.079 | 21.2815 | 1566.21 |   | half-width, t CO2e | 56.657 |   |   |   |   |   |
| Last reporting week | 2026-06-01 |   |   | Degrees of freedom | 168 | 168 | 168 |   | Distance from estimate to line | 0.0112 |   |   |   |   |   |
| Overlap taken off, share of use | 0 |   |   | R squared | 0.6873 | 0.7894 | 0.6697 |   | Interval could be this many times wider before the verdict changed | n/a |   |   |   |   |   |
| Pounds used | Clean |   |   | Lag-1 correlation of scatter | 0.3649 | 0.2268 | 0.6271 |   | Half-width factor (scatter x widening x t), % of use | 0.12 |   |   |   |   |   |
| Sensitivity only: also leave out from |   |   |   | Widening factor | 1.466 | 1.2596 | 2.0889 |   | Reporting weeks needed for a verdict if the estimate holds | 1832.54 |   |   |   |   |   |
| Sensitivity only: to |   |   |   | t value, 90% | 1.654 | 1.654 | 1.654 |   |   |   |   |   |   |   |   |
| Weeks in the regression | 174 |   |   | Average use per reporting week | 13753 | 758.55 | 44166.7 |   |   |   |   |   |   |   |   |
| of which baseline | 122 |   |   | Half-width, per week | 195.343 | 7.6965 | 939.344 |   |   |   |   |   |   |   |   |
| of which reporting | 52 |   |   | Would have used, per week | 13753.9 | 751.204 | 45104.1 |   |   |   |   |   |   |   |   |
| Weeks left out | 5 |   |   | Saving, per week | 0.9252 | -7.3462 | 937.382 |   |   |   |   |   |   |   |   |
| Weeks after the reporting period | 3 |   |   | SAVING, % of would-have-used | 0.0001 | -0.0098 | 0.0208 |   |   |   |   |   |   |   |   |
|   |   |   |   | lower end | -0.0143 | -0.0202 | -0 |   |   |   |   |   |   |   |   |
|   |   |   |   | upper end | 0.0141 | 0.0005 | 0.0408 |   |   |   |   |   |   |   |   |
|   |   |   |   | Saving over the reporting period | 48.1113 | -382.002 | 48743.8 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width | 10157.9 | 400.219 | 48845.9 |   |   |   |   |   |   |   |   |
|   |   |   |   | At 2025 rates, \$ | 50.998 | -4526.72 | 5069.36 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, \$ | 10767.3 | 4742.6 | 5079.97 |   |   |   |   |   |   |   |   |
|   |   |   |   | t CO2e | 0.2555 | 0 | 17.3041 |   |   |   |   |   |   |   |   |
|   |   |   |   | half-width, t CO2e | 53.9382 | 0 | 17.3403 |   |   |   |   |   |   |   |   |
|   |   |   |   | Scatter, % of average use | 0.0341 | 0.0287 | 0.0355 |   |   |   |   |   |   |   |   |
| All weeks, with the reason for each one left out |   |   |   |   |   |   |   |   |   |   |   |   | Weeks kept, in order: the regression reads this block only |   |   |
| Week no. | Week | Row in Weekly | Gas | Water | Electricity | Hospitality, 000 lb | Healthcare, 000 lb | Outdoor F | Inlet F | Status | Keep no. | Left-out no. | No. | Row | Week |
| 1 | 2023-01-02 | 4 | 12947 | 751.5 | 42030 | 233.25 | 142.56 | 55.1 | 69.5 | Baseline | 1 |   | 1 | 1 | 2023-01-02 |
| 2 | 2023-01-09 | 10 | 12823 | 728.9 | 41760 | 221.52 | 153.47 | 51.8 | 69 | Baseline | 2 |   | 2 | 2 | 2023-01-09 |
| 3 | 2023-01-16 | 16 | 13973 | 775.9 | 44660 | 259.6 | 154.3 | 55.7 | 68.1 | Baseline | 3 |   | 3 | 3 | 2023-01-16 |
| 4 | 2023-01-23 | 22 | 13181 | 690.9 | 41070 | 239.2 | 139.57 | 53.1 | 67.8 | Baseline | 4 |   | 4 | 4 | 2023-01-23 |
| 5 | 2023-01-30 | 28 | 13403 | 736.9 | 42090 | 246.86 | 148.41 | 55.9 | 68.3 | Baseline | 5 |   | 5 | 5 | 2023-01-30 |
| 6 | 2023-02-06 | 34 | 12681 | 763.1 | 45250 | 249.72 | 151.61 | 59.3 | 68.3 | Baseline | 6 |   | 6 | 6 | 2023-02-06 |
| 7 | 2023-02-13 | 40 | 12912 | 723.7 | 41950 | 214.78 | 152.33 | 56.2 | 67.4 | Baseline | 7 |   | 7 | 7 | 2023-02-13 |
| 8 | 2023-02-20 | 46 | 13077 | 700.5 | 41090 | 216.81 | 155.98 | 52.2 | 67.8 | Baseline | 8 |   | 8 | 8 | 2023-02-20 |
| 9 | 2023-02-27 | 52 | 14928 | 758.1 | 42900 | 232.74 | 155.38 | 56.1 | 69.3 | Baseline | 9 |   | 9 | 9 | 2023-02-27 |
| 10 | 2023-03-06 | 58 | 14604 | 753 | 40540 | 237.7 | 150.88 | 55.6 | 69.9 | Baseline | 10 |   | 10 | 10 | 2023-03-06 |
| 11 | 2023-03-13 | 64 | 14626 | 753.1 | 41030 | 235.87 | 152.65 | 62.9 | 69.5 | Baseline | 11 |   | 11 | 11 | 2023-03-13 |
| 12 | 2023-03-20 | 70 | 13758 | 735 | 42270 | 222.99 | 155.53 | 63.6 | 70 | Baseline | 12 |   | 12 | 12 | 2023-03-20 |
| 13 | 2023-03-27 | 76 | 13622 | 733.6 | 42080 | 228.06 | 150.82 | 62.2 | 71 | Baseline | 13 |   | 13 | 13 | 2023-03-27 |
| 14 | 2023-04-03 | 82 | 14128 | 737.7 | 43030 | 241.55 | 148.95 | 64.2 | 69.7 | Baseline | 14 |   | 14 | 14 | 2023-04-03 |
| 15 | 2023-04-10 | 88 | 14327 | 760.8 | 42840 | 209.92 | 168.49 | 65.5 | 72.4 | Baseline | 15 |   | 15 | 15 | 2023-04-10 |
| 16 | 2023-04-17 | 94 | 13446 | 711.7 | 41130 | 212.87 | 153.03 | 67.3 | 71.8 | Baseline | 16 |   | 16 | 16 | 2023-04-17 |
| 17 | 2023-04-24 | 100 | 13839 | 777 | 46870 | 246.58 | 151.49 | 68.4 | 73 | Baseline | 17 |   | 17 | 17 | 2023-04-24 |
| 18 | 2023-05-01 | 106 | 14115 | 799 | 48820 | 255.44 | 158.06 | 69.4 | 74.1 | Baseline | 18 |   | 18 | 18 | 2023-05-01 |
| 19 | 2023-05-08 | 112 | 13319 | 769.7 | 46240 | 230.96 | 149.37 | 66.7 | 74.5 | Baseline | 19 |   | 19 | 19 | 2023-05-08 |
| 20 | 2023-05-15 | 118 | 13753 | 733.9 | 48740 | 251.56 | 145.41 | 73.2 | 74.6 | Baseline | 20 |   | 20 | 20 | 2023-05-15 |
| 21 | 2023-05-22 | 124 | 13254 | 701.6 | 45360 | 219.4 | 149.3 | 77.6 | 74.5 | Baseline | 21 |   | 21 | 21 | 2023-05-22 |
| 22 | 2023-05-29 | 130 | 12035 | 668.4 | 42550 | 197.84 | 141.51 | 81.9 | 76.2 | Baseline | 22 |   | 22 | 22 | 2023-05-29 |
| 23 | 2023-06-05 | 136 | 13249 | 706.1 | 45150 | 216.59 | 155.59 | 76.6 | 77.2 | Baseline | 23 |   | 23 | 23 | 2023-06-05 |
| 24 | 2023-06-12 | 142 | 13475 | 747.2 | 47230 | 228.01 | 160.92 | 84.3 | 78.5 | Baseline | 24 |   | 24 | 24 | 2023-06-12 |
| 25 | 2023-06-19 | 148 | 13345 | 705.8 | 47360 | 223.46 | 150.58 | 81.8 | 78.3 | Baseline | 25 |   | 25 | 25 | 2023-06-19 |
| 26 | 2023-06-26 | 154 | 12879 | 738.9 | 48510 | 222 | 154.14 | 83.6 | 78.6 | Baseline | 26 |   | 26 | 26 | 2023-06-26 |
| 27 | 2023-07-03 | 160 | 13647 | 732.3 | 49770 | 227.29 | 150.33 | 84.1 | 78.7 | Baseline | 27 |   | 27 | 27 | 2023-07-03 |

… (155 more rows and more columns in the original file)

**Sheet: C-5**

| C-5: Second Night, hotel-account test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Steps follow Section 4 of the Method. One row per hotel from row 40. Every hotel that signed stays in, including the nine that withdrew. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period |   | First month | Last month |   | Test |   | Verdict run | Drop the nine that withdrew | Compare with called-and-declined only | Base year includes the choosing quarter |   |   |   |   |   |
| Base year |   | 2023-10-01 | 2024-09-01 |   | Signed hotels |   | 70 | 61 | 70 | 70 |   |   |   |   |   |
| Reporting year |   | 2025-02-01 | 2026-01-01 |   | Comparison hotels |   | 140 | 140 | 24 | 140 |   |   |   |   |   |
| Alternative base, includes the choosing quarter |   | 2024-02-01 | 2025-01-01 |   | Average log change, signed |   | -0.0917 | -0.092 | -0.0917 | -0.0961 |   |   |   |   |   |
| P-07 rehearsal, 8 months |   | 2024-12-01 | 2025-07-01 |   | Average log change, comparison |   | -0.0397 | -0.0397 | -0.0449 | -0.0248 |   |   |   |   |   |
| Scorecard before |   | 2024-10-01 | 2024-12-01 |   | Difference |   | -0.0519 | -0.0523 | -0.0467 | -0.0713 |   |   |   |   |   |
| Scorecard after |   | 2025-02-01 | 2025-04-01 |   | Standard error |   | 0.0065 | 0.0067 | 0.0112 | 0.0064 |   |   |   |   |   |
|   |   |   |   |   | t value, 90% |   | 1.6522 | 1.6525 | 1.6616 | 1.6522 |   |   |   |   |   |
|   |   |   |   |   | SAVING, % of would-have-used |   | 0.0506 | 0.051 | 0.0457 | 0.0688 |   |   |   |   |   |
|   |   |   |   |   | lower end |   | 0.0403 | 0.0404 | 0.0277 | 0.0589 |   |   |   |   |   |
|   |   |   |   |   | upper end |   | 0.0608 | 0.0614 | 0.0632 | 0.0787 |   |   |   |   |   |
|   |   |   |   |   | Line |   | 0.064 | 0.064 | 0.064 | 0.064 |   |   |   |   |   |
|   |   |   |   |   | VERDICT |   | Unsuccessful | Unsuccessful | Unsuccessful | No verdict |   |   |   |   |   |
| Pounds and utilities avoided over the reporting year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant |   | Signed hotels, lb billed |   | Pounds avoided |   | Therms per 000 lb | kgal per 000 lb | kWh per 000 lb | After other closed work, gas | After, water | After, electricity | Therms avoided | kgal avoided | kWh avoided |   |
| ORL |   | 5706392 |   | 304261 |   | 20.2051 | 1.2412 | 72.8193 | 1 | 1 | 1 | 6147.64 | 377.648 | 22156.1 |   |
| KIS |   | 4206471 |   | 224287 |   | 20.4687 | 1.3317 | 75.4663 | 0.9115 | 1.0542 | 1.0454 | 4184.73 | 314.872 | 17694.4 |   |
| DAB |   | 3072140 |   | 163805 |   | 20.7967 | 1.3587 | 78.7261 | 1 | 1 | 1 | 3406.6 | 222.568 | 12895.7 |   |
| FTM |   | 4006447 |   | 213621 |   | 19.2194 | 1.2495 | 76.1487 | 1 | 1 | 1 | 4105.68 | 266.92 | 16267 |   |
| Total |   | 16991450 |   | 905974 |   |   |   |   |   |   |   | 17844.6 | 1182.01 | 69013.2 |   |
| Per-pound figures are the hospitality coefficients in the plant regressions: what one more clean pound adds, not the plant average. ORL, KIS from C-2 and C-1; DAB and FTM from the check sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pounds avoided | 905974 |   | Spread of hotel changes, rehearsal (for P-07) |   |   |   |   |   |   |   |   |   |   |   |   |
| lower end | 714007 |   | Signed |   |   |   | 0.0498 |   |   |   |   |   |   |   |   |
| upper end | 1,100,022.90 |   | Not signed |   |   |   | 0.0509 |   |   |   |   |   |   |   |   |
| At 2025 rates, \$ | 40099.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| lower end | 31602.8 |   | Hotels in the file / signed / withdrew |   |   |   | 210 | 70 | 9 |   |   |   |   |   |   |
| upper end | 48688.3 |   | Hotels left out |   |   |   | 0 |   |   |   |   |   |   |   |   |
| t CO2e | 119.255 |   | Fall in pounds per room, signed hotels |   |   |   | 0.0876 |   |   |   |   |   |   |   |   |
| lower end | 93.9858 |   | Fall in pounds per room, comparison hotels |   |   |   | 0.0389 |   |   |   |   |   |   |   |   |
| upper end | 144.798 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Utility cost avoided per pound, \$ | 0.0443 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Alternative base: 12 months before the start |
| Account | Property | Segment | Plant | Group | Withdrew | Base lb | Base rooms | Report lb | Report rooms | Log change | Signed | Not signed | Signed, stayed | Called, declined | Alt base lb |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | Not called |   | 278704 | 21333 | 241888 | 20125 | -0.0834 |   | -0.0834 |   |   | 259690 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | Not called |   | 139131 | 18530 | 148109 | 19464 | 0.0134 |   | 0.0134 |   |   | 143389 |
| 10136 | Azalea Suites Orlando | Extended stay | ORL | Signed |   | 88777 | 16494 | 79200 | 16481 | -0.1134 | -0.1134 |   | -0.1134 |   | 90739 |
| 10148 | Heritage Grand Hotel Orlando | Full service | ORL | Not called |   | 307983 | 29904 | 273385 | 29785 | -0.1152 |   | -0.1152 |   |   | 302556 |
| 10159 | Osprey Lodge Lake Buena Vista | Select service | ORL | Not called |   | 92197 | 11240 | 91410 | 11027 | 0.0106 |   | 0.0106 |   |   | 89210 |
| 10174 | Banyan Hotel Sanford | Full service | ORL | Signed | 2025-04-26 | 256558 | 21974 | 223319 | 21762 | -0.1291 | -0.1291 |   |   |   | 250890 |
| 10179 | Magnolia Inn Lake Buena Vista | Select service | ORL | Not called |   | 94273 | 12327 | 91285 | 12339 | -0.0332 |   | -0.0332 |   |   | 96306 |
| 10183 | Silver Lake Hotel &amp; Conference Center Lake Buena Vista | Full service | ORL | Signed |   | 305840 | 28785 | 280634 | 27630 | -0.0451 | -0.0451 |   | -0.0451 |   | 315783 |
| 10195 | Lantern Lodge Lake Buena Vista | Select service | ORL | Not called |   | 100121 | 11729 | 97233 | 11788 | -0.0343 |   | -0.0343 |   |   | 94842 |
| 10204 | Azalea Inn Lake Buena Vista | Select service | ORL | Not called |   | 209696 | 27954 | 208138 | 28750 | -0.0355 |   | -0.0355 |   |   | 202537 |
| 10211 | Live Oak Lodge Lake Buena Vista | Select service | ORL | Not called |   | 102076 | 13855 | 90466 | 14032 | -0.1334 |   | -0.1334 |   |   | 103589 |
| 10219 | Sandhill Resort Orlando | Resort | ORL | Not called |   | 306190 | 22809 | 326889 | 23946 | 0.0168 |   | 0.0168 |   |   | 299629 |
| 10224 | Orange Grove Inn &amp; Suites Lake Buena Vista | Select service | ORL | Not called |   | 149015 | 19950 | 147339 | 20144 | -0.021 |   | -0.021 |   |   | 153573 |
| 10237 | Dunes Inn &amp; Suites Winter Park | Select service | ORL | Not called |   | 112166 | 13507 | 105789 | 13555 | -0.0621 |   | -0.0621 |   |   | 110399 |
| 10253 | Citrus Park Beach Resort Sanford | Resort | ORL | Signed |   | 345339 | 28085 | 294251 | 27095 | -0.1242 | -0.1242 |   | -0.1242 |   | 345218 |
| 10259 | Heritage Grand Hotel Lake Buena Vista | Full service | ORL | Signed |   | 233213 | 22909 | 222666 | 24005 | -0.093 | -0.093 |   | -0.093 |   | 245746 |
| 10268 | Ponce Grand Hotel Altamonte Springs | Full service | ORL | Signed |   | 181176 | 16082 | 158760 | 15721 | -0.1094 | -0.1094 |   | -0.1094 |   | 175116 |
| 10280 | Seabreeze Resort Winter Park | Resort | ORL | Not called |   | 587245 | 48966 | 571743 | 48112 | -0.0092 |   | -0.0092 |   |   | 580129 |
| 10291 | Silver Lake Suites Lake Buena Vista | Extended stay | ORL | Not called |   | 74091 | 13539 | 73331 | 13942 | -0.0396 |   | -0.0396 |   |   | 71607 |
| 10298 | Blue Heron Hotel Winter Park | Full service | ORL | Not called |   | 301333 | 29224 | 310053 | 28980 | 0.0369 |   | 0.0369 |   |   | 282295 |
| 10303 | Seabreeze Inn Sanford | Select service | ORL | Signed |   | 142370 | 16089 | 130919 | 15677 | -0.0579 | -0.0579 |   | -0.0579 |   | 143307 |
| 10319 | Driftwood Hotel &amp; Conference Center Orlando | Full service | ORL | Signed |   | 280856 | 24475 | 247760 | 24575 | -0.1295 | -0.1295 |   | -0.1295 |   | 270677 |
| 10328 | Seabreeze Express Inn Winter Park | Select service | ORL | Not called |   | 100177 | 12662 | 97867 | 12732 | -0.0288 |   | -0.0288 |   |   | 100763 |
| 10338 | Egret Villas &amp; Resort Lake Buena Vista | Resort | ORL | Not called |   | 378132 | 27894 | 386636 | 28446 | 0.0026 |   | 0.0026 |   |   | 357065 |
| 10353 | Egret Lodge Lake Buena Vista | Select service | ORL | Declined |   | 99466 | 11076 | 93575 | 11062 | -0.0598 |   | -0.0598 |   | -0.0598 | 95960 |

… (185 more rows and more columns in the original file)

**Sheet: Left\_Out**

| What was left out, and why |   |   |   |   |   |
|---|---|---|---|---|---|
| Every plant-week removed from each verdict run. The same three rules were applied to every initiative (Method, Section 3, Rule 2). |   |   |   |   |   |
| ID | Week | Reason | ID | Week | Reason |
| C-1 | 2024-10-07 | Left out. Storm: Hurricane Milton, plants down, linen moved (CL-323) | C-2 | 2024-10-07 | Left out. Storm: Hurricane Milton, plants down, linen moved (CL-323) |
| C-1 | 2025-02-10 | Left out. Installation and commissioning | C-2 | 2026-02-16 | Left out. Installation and commissioning |
| C-1 | 2025-02-17 | Left out. Installation and commissioning | C-2 | 2026-02-23 | Left out. Installation and commissioning |
| C-1 | 2025-02-24 | Left out. Installation and commissioning | C-2 | 2026-03-02 | Left out. Installation and commissioning |
| C-1 | 2025-03-03 | Left out. Installation and commissioning |   |   |   |
| C-1 | 2025-03-10 | Left out. Installation and commissioning |   |   |   |
| C-1 | 2025-03-17 | Left out. Installation and commissioning |   |   |   |
| C-1 | 2025-03-24 | Left out. Installation and commissioning |   |   |   |
| Total | 8 | plus 13 weeks after the reporting period ended, not used | Total | 4 | plus 0 weeks after the reporting period ended, not used |
| ID | Week | Reason | ID | Week | Reason |
| C-3 | 2024-09-23 | Left out. Storm: Hurricane Helene, two shifts lost (CL-322) | C-4 | 2024-10-07 | Left out. Storm: Hurricane Milton, plants down, linen moved (CL-323) |
| C-3 | 2024-10-07 | Left out. Storm: Hurricane Milton, plants down, linen moved (CL-323) | C-4 | 2025-05-12 | Left out. Installation and commissioning |
| C-3 | 2024-10-14 | Left out. Storm: restart, reduced volume to 20 Oct (CL-324) | C-4 | 2025-05-19 | Left out. Installation and commissioning |
| C-3 | 2025-03-03 | Left out. Installation and commissioning | C-4 | 2025-05-26 | Left out. Installation and commissioning |
| C-3 | 2025-03-10 | Left out. Installation and commissioning | C-4 | 2025-06-02 | Left out. Installation and commissioning |
| C-3 | 2025-03-17 | Left out. Installation and commissioning |   |   |   |
| C-3 | 2025-03-24 | Left out. Installation and commissioning |   |   |   |
| C-3 | 2025-03-31 | Left out. Installation and commissioning |   |   |   |
| Total | 8 | plus 12 weeks after the reporting period ended, not used | Total | 5 | plus 3 weeks after the reporting period ended, not used |
| C-5 |   | Hotels left out: 0. The nine that withdrew are kept, because the approval was for the group signed. |   |   |   |
|   |   | Months outside both periods: Jul to Sep 2023 (before the base year), Oct to Dec 2024 (used to choose the hotels), Jan 2025 (sign-up), Feb to Jun 2026 (after the reporting year). |   |   |   |
| Estimated gas readings: not left out. The estimated week and the week that corrects it each take the average of the two. |   |   |   |   |   |
| Plant | Week | Used in |   |   |   |
| DAB | 2023-06-05 | Check sheet only |   |   |   |
| ORL | 2023-08-21 | C-2 |   |   |   |
| FTM | 2023-09-25 | Check sheet only |   |   |   |
| JAX | 2023-11-13 | C-4 (gas effect only) |   |   |   |
| KIS | 2023-12-25 | C-1 |   |   |   |
| TPA | 2024-02-26 | C-3 |   |   |   |
| DAB | 2024-05-13 | Check sheet only |   |   |   |
| ORL | 2024-11-11 | C-2 |   |   |   |
| FTM | 2025-02-10 | Check sheet only |   |   |   |
| DAB | 2025-06-16 | Check sheet only |   |   |   |
| KIS | 2025-09-08 | C-1 |   |   |   |
| Looked at and kept: KIS ozone generator failure, 17 Nov to 7 Dec 2025 (CL-339). It is the initiative's own downtime. Effect on the result is on the Sensitivity sheet. |   |   |   |   |   |

**Sheet: Plan**

| FY2027 plan: can each initiative reach a verdict by September 14, 2027? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Half-width = scatter x widening x t x SQRT(1/baseline weeks + 1/reporting weeks). The gate is passed if the half-width is no wider than the margin between the request and the line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rows marked \* are the recommended option. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Option | Start of work | Weeks to steady | First reporting week | Baseline starts | Baseline weeks | Reporting weeks | Scatter | Lag-1 corr. | Widening | t | Half-width, % of meter | Meter as share of plant use | Half-width, % of plant use | Requested saving |
| P-01 | Planned start, plant gas meter | 2026-10-05 | 4 | 2026-11-02 | 2026-03-09 | 30 | 43 | 0.0422 | 0.4656 | 1.656 | 1.6679 | 0.0278 | 1 | 0.0278 | 0.14 |
| P-01 | \* Latest start, plant gas meter | 2026-11-30 | 4 | 2026-12-28 | 2026-03-09 | 38 | 35 | 0.0422 | 0.4656 | 1.656 | 1.6679 | 0.0273 | 1 | 0.0273 | 0.14 |
| P-02 | \* Planned start, plant gas meter with package C | 2026-11-02 | 4 | 2026-11-30 | 2023-01-02 | 199 | 37 | 0.0414 | 0.4957 | 1.7222 | 1.6515 | 0.0211 | 1 | 0.0216 | 0.14 |
| P-02 | Latest start, with package C | 2026-12-28 | 4 | 2027-01-25 | 2023-01-02 | 207 | 29 | 0.0414 | 0.4957 | 1.7222 | 1.6515 | 0.0233 | 1 | 0.0242 | 0.14 |
| P-02 | Planned start, without package C | 2026-11-02 | 4 | 2026-11-30 | 2023-01-02 | 199 | 9 | 0.0414 | 0.4957 | 1.7222 | 1.6524 | 0.0401 | 1 | 0.0401 | 0.14 |
| P-03 | Planned start, package C | 2026-12-07 | 2 | 2026-12-21 | 2026-09-28 | 6 | 36 | 0.03 | 0 | 1 | 1.6883 | 0.0223 | 0.4 | 0.0089 | 0.05 |
| P-03 | Latest start, without package C (plant meter) | 2027-02-01 | 2 | 2027-02-15 | 2026-11-30 | 9 | 28 | 0.0414 | 0.4957 | 1.7222 | 1.6955 | 0.0463 | 1 | 0.0463 | 0.05 |
| P-03 | \* Latest start, package C | 2027-02-01 | 2 | 2027-02-15 | 2026-09-28 | 14 | 28 | 0.03 | 0 | 1 | 1.6883 | 0.0166 | 0.4 | 0.0066 | 0.05 |
| P-03 | stress: dryers drift like the plant meter | 2027-02-01 | 2 | 2027-02-15 | 2026-09-28 | 14 | 28 | 0.03 | 0.4957 | 1.7222 | 1.6883 | 0.0286 | 0.4 | 0.0114 | 0.05 |
| P-04 | \* Planned start, package D | 2026-10-19 | 1 | 2026-10-26 | 2026-08-31 | 7 | 44 | 0.05 | 0 | 1 | 1.6794 | 0.0342 | 0.1028 | 0.0035 | 0.03 |
| P-04 | Planned start, plant electricity meter | 2026-10-19 | 1 | 2026-10-26 | 2025-06-09 | 71 | 44 | 0.0355 | 0.6271 | 2.0889 | 1.659 | 0.0236 | 1 | 0.0236 | 0.03 |
| P-06 | \* Planned start, plant water meter | 2027-01-11 | 1 | 2027-01-18 | 2025-04-07 | 92 | 32 | 0.0306 | 0.2813 | 1.3352 | 1.6579 | 0.0139 | 1 | 0.0139 | 0.025 |
| P-06 | Latest start, plant water meter | 2027-03-08 | 1 | 2027-03-15 | 2025-04-07 | 100 | 24 | 0.0306 | 0.2813 | 1.3352 | 1.6579 | 0.0154 | 1 | 0.0154 | 0.025 |
| P-08 | \* Planned start, plant electricity meter | 2026-09-21 | 0 | 2026-09-21 | 2023-01-02 | 193 | 49 | 0.0373 | 0.5317 | 1.8086 | 1.6513 | 0.0178 | 1 | 0.0178 | 0.015 |
| P-08 | Latest start, plant electricity meter | 2026-11-16 | 0 | 2026-11-16 | 2023-01-02 | 201 | 41 | 0.0373 | 0.5317 | 1.8086 | 1.6513 | 0.0191 | 1 | 0.0191 | 0.015 |
| P-05 | \* Planned start, inverter output meter | 2026-11-16 | 2 | 2026-11-30 |   |   | 39 |   |   |   | 1.6464 | 0.005 | 0.31 | 0.0015 | 0.31 |
| P-07 | \* Random order, all non-signers compared | 2026-10-01 |   | 2026-12-01 |   | 80 | 60 | 0.0498 |   |   | 1.656 | 0.0143 | 1 | 0.0143 | 0.08 |
| P-03 | Latest start, package C, if P-02 has not started | 2027-02-01 | 2 | 2027-02-15 | 2026-09-28 | 18 | 28 | 0.03 | 0 | 1 | 1.6839 | 0.0153 | 0.4 | 0.0061 | 0.05 |
| C-2 with package A |   |   |   | Other planning figures |   |   |   |   |   |   |   | Requested value at 2025 rates, \$ and t CO2e a year |   |   |   |
|   | Heat meter reads from | 2026-10-12 |   | P-03: most scatter the test can stand |   |   |   |   |   | 0.0452 |   | P-01 | 131440 | 658.44 |   |
|   | P-01 starts | 2026-11-30 |   | P-03: requested saving as share of dryer gas |   |   |   |   |   | 0.125 |   | P-02 | 65190 | 326.565 |   |
|   | Clean weeks | 7 |   | P-03: line as share of dryer gas |   |   |   |   |   | 0.1 |   | P-03 | 23320 | 116.82 |   |
|   | C-2 saving, best present estimate | 0.1071 |   | P-04: requested saving, kWh a week |   |   |   |   |   | 1342.31 |   | P-04 | 7259.2 | 24.779 |   |
|   | Meter accuracy, +/- of reading | 0.03 |   | P-04: as share of fan use |   |   |   |   |   | 0.2918 |   | P-05 | 58240 | 198.8 |   |
|   | Half-width, week-to-week part | 0.0063 |   | P-04: most scatter the test can stand |   |   |   |   |   | 0.0854 |   | P-06 | 9598.5 | 0 |   |
|   | Half-width, meter part | 0.0032 |   | ORL gas, 52 weeks before C-2 work, therms |   |   |   |   |   | 889029 |   | P-08 | 2787.2 | 9.514 |   |
|   | Half-width, both | 0.0071 |   | P-01: ORL gas implied by the request, therms |   |   |   |   |   | 885714 |   |   |   |   |   |
|   | Line | 0.096 |   | ORL gas after C-2 and the re-tune, therms |   |   |   |   |   | 780295 |   |   |   |   |   |
|   | Verdict if the meter confirms the estimate | Successful |   | P-01 saving at 14% of that, therms |   |   |   |   |   | 109241 |   |   |   |   |   |
|   | Standard error of today's estimate | 0.0163 |   | P-02: therms a year at the C-1 result |   |   |   |   |   | 38862.2 |   |   |   |   |   |
|   | Chance the meter gives a verdict, either way | 0.7307 |   | P-02: net \$ a year at C-1 results |   |   |   |   |   | 19509.5 |   |   |   |   |   |
|   | of which successful | 0.5984 |   | years to recover the capital |   |   |   |   |   | 27.6789 |   |   |   |   |   |
|   | ORL inlet water, 12 Oct to 29 Nov last year, F | 75.4429 |   | P-02: gas \$ a year as requested |   |   |   |   |   | 65190 |   |   |   |   |   |
|   | ORL inlet water, last 52 weeks, F | 75.3231 |   | P-05: \$ a year net of lease |   |   |   |   |   | 27240 |   |   |   |   |   |
|   | Gas-meter weeks C-2 would need instead | 251.976 |   | P-05: t CO2e a year, location-based |   |   |   |   |   | 198.8 |   |   |   |   |   |
|   |   |   |   | P-06: \$ a year |   |   |   |   |   | 9598.5 |   |   |   |   |   |
|   |   |   |   | P-08: \$ a year |   |   |   |   |   | 2787.2 |   |   |   |   |   |
|   |   |   |   | P-07: calls needed for 80 signed |   |   |   |   |   | 108 |   |   |   |   |   |
|   |   |   |   | P-07: hotels never called |   |   |   |   |   | 32 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Metering**

| Metering: which packages to buy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every combination of the seven packages is priced. Value is the money waiting on a verdict that the package makes possible. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Package | Plant | Reads | Price, \$ | Readings start | Serves | Money waiting, \$ | Buy? | Reason | No. | A | B | C | D | E | F |
| A | ORL | Heat meter on the wastewater heat recovery loop | 13800 | 2026-10-12 | C-2 | 2100000 | Buy | Only route to a C-2 verdict | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| B | ORL | Gas submeter on the boiler header | 16900 | 2026-09-28 | P-01 | 0 | Turn down | P-01 has a route through the plant gas meter; nothing is waiting on it | 2 | 0 | 1 | 0 | 0 | 0 | 0 |
| C | DAB | Gas submeter on the dryer header, seven dryers | 18500 | 2026-09-28 | P-02, P-03 | 2190000 | Buy | Separates the dryers from ozone. Neither has a verdict without it | 3 | 1 | 1 | 0 | 0 | 0 | 0 |
| D | JAX | Power loggers on six exhaust and combustion-air fans | 6400 | 2026-08-31 | P-04 | 230000 | Buy | Plant meter cannot see a saving this small | 4 | 0 | 0 | 1 | 0 | 0 | 0 |
| E | TPA | Clamp-on water meter, press-water return line | 7900 | 2026-09-14 | P-06 | 0 | Turn down | Would work, but with A and C it goes over the budget, and nothing is waiting | 5 | 1 | 0 | 1 | 0 | 0 | 0 |
| F | JAX | Power meters on two lighting panels and two air compressors | 9200 | 2026-09-07 | C-4 | 0 | Turn down | Cannot recover the missing "before" readings | 6 | 0 | 1 | 1 | 0 | 0 | 0 |
| G | FTM | Power meters on office and finishing-area air handlers, three circuits | 11000 | 2026-09-14 | P-08 | 0 | Turn down | Costs more than the project, and nothing is waiting | 7 | 1 | 1 | 1 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   | 8 | 0 | 0 | 0 | 1 | 0 | 0 |
|   |   |   |   |   |   |   |   |   | 9 | 1 | 0 | 0 | 1 | 0 | 0 |
| Budget, \$ |   |   | 40000 |   |   |   |   |   | 10 | 0 | 1 | 0 | 1 | 0 | 0 |
| Most money-waiting any affordable set settles, \$ |   |   | 4520000 |   |   |   |   |   | 11 | 1 | 1 | 0 | 1 | 0 | 0 |
| Combination no. (cheapest set that settles it) |   |   | 13 |   |   |   |   |   | 12 | 0 | 0 | 1 | 1 | 0 | 0 |
| Price of that set, \$ |   |   | 38700 |   |   |   |   |   | 13 | 1 | 0 | 1 | 1 | 0 | 0 |
| Left over, \$ |   |   | 1300 |   |   |   |   |   | 14 | 0 | 1 | 1 | 1 | 0 | 0 |
| First-year calibration, packages bought, \$ |   |   | 900 |   |   |   |   |   | 15 | 1 | 1 | 1 | 1 | 0 | 0 |
| Left after calibration, \$ |   |   | 400 |   |   |   |   |   | 16 | 0 | 0 | 0 | 0 | 1 | 0 |
| A + C + E, \$ |   |   | 40200 |   |   |   |   |   | 17 | 1 | 0 | 0 | 0 | 1 | 0 |
| over budget by, \$ |   |   | 200 |   |   |   |   |   | 18 | 0 | 1 | 0 | 0 | 1 | 0 |
| Result if P-02 is held (value of C is P-03 only): best value, \$ |   |   | 2970000 |   |   |   |   |   | 19 | 1 | 1 | 0 | 0 | 1 | 0 |
| same set? |   |   | Yes |   |   |   |   |   | 20 | 0 | 0 | 1 | 0 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 21 | 1 | 0 | 1 | 0 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 22 | 0 | 1 | 1 | 0 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 23 | 1 | 1 | 1 | 0 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 24 | 0 | 0 | 0 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 25 | 1 | 0 | 0 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 26 | 0 | 1 | 0 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 27 | 1 | 1 | 0 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 28 | 0 | 0 | 1 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 29 | 1 | 0 | 1 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 30 | 0 | 1 | 1 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 31 | 1 | 1 | 1 | 1 | 1 | 0 |
|   |   |   |   |   |   |   |   |   | 32 | 0 | 0 | 0 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 33 | 1 | 0 | 0 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 34 | 0 | 1 | 0 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 35 | 1 | 1 | 0 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 36 | 0 | 0 | 1 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 37 | 1 | 0 | 1 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 38 | 0 | 1 | 1 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 39 | 1 | 1 | 1 | 0 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 40 | 0 | 0 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 41 | 1 | 0 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 42 | 0 | 1 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 43 | 1 | 1 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 44 | 0 | 0 | 1 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 45 | 1 | 0 | 1 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 46 | 0 | 1 | 1 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 47 | 1 | 1 | 1 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | 48 | 0 | 0 | 0 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 49 | 1 | 0 | 0 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 50 | 0 | 1 | 0 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 51 | 1 | 1 | 0 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 52 | 0 | 0 | 1 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 53 | 1 | 0 | 1 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 54 | 0 | 1 | 1 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 55 | 1 | 1 | 1 | 0 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 56 | 0 | 0 | 0 | 1 | 1 | 1 |
|   |   |   |   |   |   |   |   |   | 57 | 1 | 0 | 0 | 1 | 1 | 1 |

… (70 more rows and more columns in the original file)

… (21 more sheets in the original file: P07\_Draw, ORL\_question, Trace, Params, Weekly, C-1 no gen, C-1 washed, C-1 all wks, Check\_DAB, Check\_FTM, Noise\_DAB, Noise\_FTM, Src\_Utilities, Src\_Rewash, Src\_Hotels, Src\_Enrollment, Src\_Closed, Src\_Pipeline, Src\_Rates, Src\_ChangeLog, Src\_Quote)

## FIN-26-0442\_Method.docx

[Open the file](output/FIN-26-0442_Method.docx) · Word document, 122 KB

Work order FIN-26-0442. July 24, 2026. From the Chief Sustainability Officer to Astrid Gonzalez, CFO, for the Capital Review Committee of July 28. Copy to Vernon Arnold, Internal Audit. Replaces Scorecard v2.1.

**Of the five closed initiatives, one delivered what you approved, two did not, and two have no verdict.** One of those two, ORL heat recovery, can probably be settled by mid-December with a \$13,800 meter. The other cannot be settled at all. The Scorecard had three of the five backwards and could not support the other two.

The line is 80% of the approved saving. **Successful**: the whole 90% interval is at or above the line. **Unsuccessful**: the whole interval is below it. **No verdict**: the interval crosses it.

| **Initiative**               | **Approved (line)** | **Saving (90% interval)** | **Verdict**      | **Scorecard** | **What to know**                                                                  |
|------------------------------|---------------------|---------------------------|------------------|---------------|-----------------------------------------------------------------------------------|
| **C-1 KIS ozone wash**       | 14% (11.2%)         | 8.8% (6.9 to 10.7%)       | **Unsuccessful** | Met           | Rewash rose from 3.8% to 9.2% of pounds and ate part of the saving                |
| **C-2 ORL heat recovery**    | 12% (9.6%)          | 10.7% (7.9 to 13.3%)      | **No verdict**   | Met           | Order package A. Verdict likely in December                                       |
| **C-3 TPA water recycling**  | 25% (20.0%)         | 25.0% (24.1 to 25.8%)     | **Successful**   | Not met       | Also cut gas 3.2%; power up 6.5%                                                  |
| **C-4 JAX lighting and air** | 4% (3.2%)           | 2.1% (0.0 to 4.1%)        | **No verdict**   | Not met       | No readings were taken before the work. Spend nothing more on it                  |
| **C-5 Second Night**         | 8% (6.4%)           | 5.1% (4.0 to 6.1%)        | **Unsuccessful** | Met           | Hotels that never joined also cut pounds; the program itself added only this much |

#### Decisions needed on July 28

|       | **Decision**                                                     | **My recommendation**                                                                                                                                                                                                               |
|-------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1** | Adopt this method and the five verdicts                          | **Yes.** Correct the 11 board slides that quote the Scorecard, and take its results out of the plant managers' bonus measure.                                                                                                       |
| **2** | Metering, purchase orders August 3                               | **Buy A (ORL heat meter), C (DAB dryer gas) and D (JAX fan power): \$38,700 of \$40,000. Turn down B, E, F and G.** These three give \$4.52M of waiting spending a route to a verdict. No other set within the budget does as much. |
| **3** | Start dates                                                      | **Move P-01 to Nov 30 and P-03 to Feb 1.** P-07: Oct 1 and Dec 1; its proposed January wave is outside the Register limit. Others start as planned.                                                                                 |
| **4** | \$2.1M for heat recovery at KIS, TPA, JAX                        | **Keep on hold** until the C-2 meter result, mid-December 2026. Chance that it gives a verdict either way: about 73%.                                                                                                               |
| **5** | P-02, DAB ozone, \$540,000, and the \$1.55M behind it            | **Hold.** It copies C-1's approved 14%. C-1 delivered 8.8% and raised water and power. At C-1 results P-02 saves about \$19,500 a year net. Refile with rewash counted.                                                             |
| **6** | P-07, Second Night phase 2, \$96,000                             | **Approve only if** hotels are called in random order and Finance first states the billing we lose. Hotels pay by the pound.                                                                                                        |
| **7** | P-06, press water, and P-08, thermostats: no verdict is possible | **Approve both as small engineering jobs** (\$36,000 and \$9,500), with no saving to be reported for either.                                                                                                                        |
| **8** | Can P-01, P-03, P-04 and P-05 be judged in time?                 | **Yes: P-03 (80% chance of a verdict), P-04 (88%) and P-05 (near certain). P-01 only at even odds (52%).** Fund P-01 (\$1,050,000) only once its saving is refiled: after C-2, 14% of ORL gas is about 109,000 therms, not 124,000. |

#### 1. Rules for every initiative

An analyst needs the source files, this document and Excel, and nothing else. Sections 1 and 2 set the choices; Sections 3 to 5 are the arithmetic. Do not round before comparing with the line.

- **Rule 1. Settings first.** Write down the plant, utility, line, dates and test from Table 1 before opening the data. After results are run, no setting changes.

- **Rule 2. What is left out.** Three things only, for every initiative. (a) Installation weeks: from the week of Work started up to, not including, the week of Commissioning complete. (b) Storm weeks: each plant-week named in a Change Log entry whose Item is "Site", for the plants in its Plant column. These are TPA the week of Sep 23, 2024; all six plants the week of Oct 7, 2024; TPA the week of Oct 14, 2024. (c) Installation weeks of another initiative on the same meter. List each one with its reason (Appendix A).

- **Rule 3. What stays in.** Everything else, including breakdowns of the initiative itself, ordinary repairs and weeks that look odd. A hotel that signed stays in if it later withdraws.

- **Rule 4. Overlap.** Read the Change Log for the plant, from the baseline start to the last reporting week. If an entry changed how equipment on the same meter uses energy or water, and gives a measured before and after, take its effect off. Like-for-like repairs and inspections do not count. Pounds moving between plants do not count either: the regression handles them. If there is no measured before and after, there is no verdict until there is. One entry qualifies today: CL-343, the ORL boiler re-tune. Overlap = boiler share of ORL gas 60% × (1 − 78.9% ÷ 81.2%) = **1.7%** of ORL gas.

- **Rule 5. Periods.** The baseline is every week from Jan 2, 2023 to the week before work started. If a new meter is the source, it runs from that meter's first full week. Do not shorten it: healthcare pounds only changed independently in 2023, and without those weeks their effect cannot be separated. The reporting period is the first 52 weeks from Commissioning complete, or up to the last week in the file if there are fewer. C-2's stops when P-01 starts.

- **Rule 6. Verdict.** Use the three definitions on page 1. If there is no verdict, say what would give one, or that nothing practical will.

#### 2. Table 1: which test to use, and the dates

| **Initiative**       | **Test**          | **Reads**             | **Work starts** | **Reporting period (first to last week)** | **Line** |
|----------------------|-------------------|-----------------------|-----------------|-------------------------------------------|----------|
| **C-1 KIS**          | A                 | Plant gas             | Feb 10, 2025    | Mar 31, 2025 to Mar 23, 2026              | 11.2%    |
| **C-2 ORL**          | A; C from Oct 12  | Plant gas; heat meter | Feb 16, 2026    | Mar 9, 2026 to Jun 22, 2026               | 9.6%     |
| **C-3 TPA**          | A                 | Plant water           | Mar 3, 2025     | Apr 7, 2025 to Mar 30, 2026               | 20.0%    |
| **C-4 JAX**          | A                 | Plant electricity     | May 12, 2025    | Jun 9, 2025 to Jun 1, 2026                | 3.2%     |
| **C-5 four plants**  | B                 | Hotel file            | Feb 1, 2025     | Feb 2025 to Jan 2026                      | 6.4%     |
| **P-01 ORL**         | A, extra step     | Plant gas             | Nov 30, 2026    | Dec 28, 2026 to Aug 23, 2027              | 11.2%    |
| **P-02 DAB**         | A, with package C | Plant gas             | Nov 2, 2026     | Nov 30, 2026 to Aug 23, 2027              | 11.2%    |
| **P-03 DAB**         | A, on package C   | Dryer gas             | Feb 1, 2027     | Feb 15, 2027 to Aug 23, 2027              | 4.0%     |
| **P-04 JAX**         | C, package D      | Fan power             | Oct 19, 2026    | Oct 26, 2026 to Aug 23, 2027              | 2.4%     |
| **P-05 FTM**         | C                 | Inverter meter        | Nov 16, 2026    | Nov 30, 2026 to Aug 23, 2027              | 24.8%    |
| **P-06 TPA**         | None can decide   | Plant water           | Jan 11, 2027    | Jan 18, 2027 to Aug 23, 2027              | 2.0%     |
| **P-07 four plants** | B                 | Hotel file            | Oct 1, 2026     | Dec 2026 to Jul 2027                      | 6.4%     |
| **P-08 FTM**         | None can decide   | Plant electricity     | Sep 21, 2026    | Sep 21, 2026 to Aug 23, 2027              | 1.2%     |

*Workbook: settings blocks of C-1 to C-5; Plan. A = plant-meter test, B = hotel test, C = direct-meter test. Weeks are named by their Monday. Aug 23, 2027 is the week ending Aug 29.*

#### 3. Test A: plant meter

The idea: learn from the baseline how much the plant uses for the pounds it washes and the weather, then measure how far the reporting weeks sit below that. Run it for all three utilities every time.

**1.** From the plant file keep the rows for the plant, in week order. Beside each week put the two rewash figures from the rewash log.

**2.** Clean hospitality = (wash_lb_hosp − rewash_lb_hosp) ÷ 1,000. Clean healthcare = the same with the \_hc columns. Every load crosses the wash scales, rewash included, so washed pounds count the same linen twice.

**3.** Gas only: where gas_read is E, give that week and the next week the average of their two readings. The second reading corrects the first.

**4.** Mark each week Baseline, Left out, Reporting or After, from Table 1 and Rule 2. Delete the Left out and After rows, so that no gaps remain. Call the rows that are left n.

**5.** Set out six columns in this order: the utility (y); then clean hospitality, clean healthcare, avg_oat_f, avg_inlet_f, and Step (0 in Baseline weeks, 1 in Reporting weeks).

**6.** Select 5 rows by 6 columns and enter =LINEST(y, the five columns, TRUE, TRUE), with Ctrl+Shift+Enter in older Excel. LINEST prints right to left. Top left is **b**, the step. Below it is **se**, its standard error. Row 4, second cell, is **df**. The last cell of row 1 is the fixed use; the cells between are inlet, outdoor, healthcare and hospitality.

**7.** Residual = y − (fixed use + each coefficient × its column). Then **r** = SUMPRODUCT(residuals 2 to n, residuals 1 to n−1) / SUMSQ(all residuals). If r is below 0, use 0. Widening **w** = SQRT((1+r)/(1−r)). One week resembles the next, so n weeks tell us less than n separate facts; w allows for that.

**8.** Half-width **h** = TINV(0.10, df) × se × w.

**9. m** = average weekly use in the Reporting weeks. **o** = overlap from Rule 4, for that utility only; otherwise 0. **Saving = 1 − m ÷ ((m − b) × (1 − o)).** For the lower end use b + h in place of b; for the upper end use b − h.

**10.** Compare the named utility's interval with the line. That is the verdict.

**11.** Weekly saving in units = (m − b) × (1 − o) − m, plus or minus h × (1 − o). Multiply by the number of reporting weeks, then by the rates in Section 7. For the net of three utilities, the half-width is the square root of the sum of the three squared half-widths.

**Variations.** P-01: an earlier initiative is on the same meter, so add a second step column, before the last one, that is 0 before Mar 9, 2026 and 1 from then on. Both installation periods are left out. P-03: y is the dryer submeter from Sep 28, 2026; use washed pounds, not clean, because dryers dry rewash too; leave out Nov 2 to 29, 2026 under Rule 2(c). Then saving = weekly dryer therms saved ÷ (average plant therms + weekly dryer therms saved). P-02: before step 5, add P-03's weekly saving back to the plant gas in each week from Feb 15, 2027, and leave out the two P-03 installation weeks. Combine the two half-widths by square root of the sum of squares, P-03's first scaled by the share of P-02's reporting weeks it covers.

**Check your work on C-1 gas:** n = 161, b = −1,028.8, se = 87.9, r = 0.46, h = 238.9, m = 10,600.4.

#### 4. Test B: hotels

Hotels were called because their last quarter was high. A high quarter tends to be followed by a lower one, program or not. So the base year must not include that quarter, and the signed hotels must be compared with hotels that did not sign.

**1.** Take every account in the hotel file. **Signed** = Signed is Y in the enrollment list, withdrawals included. **Comparison** = all the rest. Leave none out. For P-07, start from the 140 hotels that had not signed by July 2026; the phase 1 hotels belong in neither group.

**2.** Base year = the 12 full months ended before the quarter used to choose hotels. For C-5: Oct 2023 to Sep 2024. If no quarter was used, the 12 full months before the first start (P-07: Oct 2025 to Sep 2026). Reporting = the months in Table 1.

**3.** For each hotel: pounds per room = total clean_lb ÷ total occupied_rooms in the period. Change = LN(reporting ÷ base).

**4. D** = average change of signed − average change of comparison. **se** = SQRT(VAR(signed)/count + VAR(comparison)/count). **t** = TINV(0.10, all hotels − 2).

**5. Saving = 1 − EXP(D).** Lower end = 1−EXP(D + t×se). Upper end = 1−EXP(D − t×se). Compare with the line.

**6.** Pounds avoided = signed hotels' reporting pounds × saving ÷ (1 − saving), by plant. For utilities, multiply by the hospitality coefficient from Test A at that plant: C-2 for ORL, C-1 for KIS, and for DAB and FTM Test A run with the C-1 dates. At KIS multiply each utility again by (1 − its C-1 saving), so no saving is counted twice.

**Check your work on C-5:** 70 signed, 140 comparison, D = −0.0519, se = 0.0065, t = 1.652.

#### 5. Test C: direct meter

Each reporting week: **S = units saved ÷ (plant use + units saved)**. The saving is the average S. Half-width = square root of \[(meter accuracy × S)² + (t × standard deviation of S ÷ √weeks)²\], with t = TINV(0.10, weeks − 1). With 20 weeks or more, multiply the second term by w from Test A step 7.

- **C-2, from Oct 12, 2026 until P-01 starts.** Gas saved = heat delivered in therms ÷ 0.812, the tested boiler efficiency. Plant use = plant gas. Steam-line losses are not credited, so the result leans low. Accuracy ±3%.

- **P-04.** Fans run at fixed speed, so the baseline is their average running kW, Aug 31, 2026 to the start. kWh saved = baseline kW × hours run − kWh read. Plant use = JAX electricity. Add a third squared term for the baseline weeks: t × standard deviation of weekly kW ÷ average kW × fan share of plant use ÷ √baseline weeks.

- **P-05.** kWh saved = inverter output less any power exported. Plant use = FTM utility meter, which now reads net of solar. Every week is metered, so only the accuracy term applies.

#### 6. Before money is spent

From now on every capital request carries this block, filled in by the sponsor and checked by the CSO before the Committee sees it: utility and line; test; baseline in hand on the start date; meter, price and ready date; other work on the same meter; and the result of this gate.

**Gate.** Planned half-width = scatter × w × t × SQRT(1/baseline weeks + 1/reporting weeks). Scatter is LINEST row 3, second cell, ÷ average use, from the plant's latest Test A. **The request passes if the planned half-width is no more than 20% of the requested saving**, the distance from the request to the line. Chance of a verdict if the request is true = NORMSDIST((margin − half-width) × t ÷ half-width). For any other true saving, use its distance from the line in place of the margin. A pass at the limit is only an even chance. A request that fails can be approved, but the approval must say that no saving will be reported.

#### 7. Units, dollars and carbon

Report the metered unit first, then 2025 rates: gas \$1.06 a therm, electricity \$0.104 a kWh, water and sewer \$11.85 a kgal. Carbon: gas 0.00531 and electricity 0.000355 t CO2e per unit. The Register has no factor for water, so water carbon is reported as not determined and counted as zero.

No saving is counted twice. Percentages are never added: they are shares of different totals. Each test holds pounds fixed, so fewer pounds (C-5) and less use per pound (C-1 to C-4) do not overlap. P-01 and C-2 heat the same water. P-01's request of 124,000 therms is 14% of ORL gas before C-2; after C-2 the same 14% is about 109,000. P-01 should be refiled on that basis.

#### 8. Results for the five closed initiatives

|                     | **C-1 KIS**               | **C-2 ORL**               | **C-3 TPA**                  | **C-4 JAX**             | **C-5 hotels**            |
|---------------------|---------------------------|---------------------------|------------------------------|-------------------------|---------------------------|
| **Verdict**         | **Unsuccessful**          | **No verdict**            | **Successful**               | **No verdict**          | **Unsuccessful**          |
| **Line**            | 11.2%                     | 9.6%                      | 20.0%                        | 3.2%                    | 6.4%                      |
| **Gas saving, %**   | 8.8% (6.9 to 10.7)        | 10.7% (7.9 to 13.3)       | 3.2% (1.7 to 4.6)            | 0.0% (−1.4 to 1.4)      | See below                 |
| **Water saving, %** | −5.4% (−7.2 to −3.7)      | 0.4% (−1.6 to 2.4)        | 25.0% (24.1 to 25.8)         | −1.0% (−2.0 to 0.0)     | See below                 |
| **Power saving, %** | −4.5% (−6.7 to −2.5)      | −0.6% (−2.3 to 0.9)       | −6.5% (−7.8 to −5.3)         | 2.1% (0.0 to 4.1)       | See below                 |
| **Gas, therms**     | 53,498 ± 12,421           | 30,305 ± 8,541            | 24,488 ± 11,502              | 48 ± 10,158             | 17,845                    |
| **Water, kgal**     | −1,647 ± 516              | 64 ± 289                  | 10,669 ± 504                 | −382 ± 400              | 1,182                     |
| **Power, kWh**      | −96,612 ± 43,208          | −6,588 ± 16,477           | −173,541 ± 31,420            | 48,744 ± 48,846         | 69,013                    |
| **Net, \$**         | 27,141 (11,946 to 42,335) | 32,194 (22,364 to 42,024) | 134,341 (120,375 to 148,307) | 594 (−12,222 to 13,409) | 40,100 (31,603 to 48,688) |
| **Net, t CO2e**     | 250 (182 to 317)          | 159 (113 to 204)          | 68 (6 to 131)                | 18 (−39 to 74)          | 119 (94 to 145)           |
| **Capital, \$**     | 612,000                   | 1,280,000                 | 1,740,000                    | 88,000                  | 146,000                   |
| **Period**          | 52 weeks                  | 16 weeks                  | 52 weeks                     | 52 weeks                | 12 months                 |

*Workbook: Summary B5:F36. Positive is a saving, negative means more was used. Brackets and ± are 90% intervals. C-2 is after taking off the re-tune and covers March to June only; no yearly figure is given.*

(picture)

##### Why the answers changed

- **C-1, Met to Unsuccessful.** The Scorecard divided by washed pounds. Ozone raised KIS rewash from 3.8% to 9.2%, about 1,120,000 extra pounds a year, and each rewashed pound made gas per pound look better. On washed pounds the saving would be 12.3%; on clean pounds it is 8.8%. Water and power rose 5.4% and 4.5% for the same reason. The Osceola linen also left KIS on the day commissioning ended, and healthcare linen takes about 32 therms per 1,000 lb against 20 for hospitality.

- **C-2, Met to No verdict.** The Scorecard compared winter with spring and credited C-2 with the boiler re-tune done in the same stoppage (1.7% of ORL gas). What would give a verdict: heat meter package A, read for 7 weeks before P-01 starts. Last year ORL inlet water in those weeks averaged 75.4°F, against 75.3°F for the year, so on temperature they are a fair sample. The gas meter alone would need about 250 weeks.

- **C-3, Not met to Successful.** The Osceola linen arrived at TPA during the test. Healthcare rose from 14% to 26% of pounds and takes more than twice the water (2.64 against 1.18 kgal per 1,000 lb). The Scorecard read that as a failure of the skid. The skid also returns warm water, which saves gas, and needs more power.

- **C-4, Not met to No verdict.** The "increase" was the season: February to May against June to August. The best estimate is a saving of 2.1%, but the interval runs from zero to above the line. Nothing practical will settle it. The old lamps and leaks are gone, so no meter bought now can read the "before". At the present estimate the plant meter would need about 1,830 weeks. The water and net-dollar changes at JAX are within noise.

- **C-5, Met to Unsuccessful.** The Scorecard compared the high quarter used to pick the hotels with the quarter after, left out the nine that withdrew, and had no comparison group. Signed hotels used 8.8% less per room, and hotels that never joined used 3.9% less. The difference, 5.1%, is the program. It avoided 906,000 lb (714,000 to 1,100,000), against 1,506,000 approved. Utilities are worked out, not metered: 17,800 therms, against 47,400 approved. The request used the plant-average 0.0315 therms per lb; one pound less saves about 20 therms per 1,000 lb, because much plant gas is fixed. Each pound avoided saves \$0.044 in utilities and loses its billed price. That price is not in the folder, so the effect on profit cannot be determined.

##### Choices that matter

Different choices were tested (workbook, Sensitivity). C-1 stays unsuccessful without the three generator weeks and with all weeks to June 2026. C-2 has no verdict for any boiler share from 50% to 70%. C-5 stays unsuccessful without withdrawals and against decliners only. Two choices would change a verdict to "no verdict": washed pounds for C-1, and a base year that includes the choosing quarter for C-5. Both are wrong for the reasons above.

#### 9. Measurement plan for P-01 to P-08

|                             | **How it will be judged**                                                              | **In place before work starts**                                                                                                                 | **Start**                                                                     | **Verdict by Sep 14, 2027?**                                                                                                              |
|-----------------------------|----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| **P-01 ORL water heaters**  | Test A, plant gas, with a step for C-2. Planned half-width 2.7%, margin 2.8%           | Package A reading from Oct 12, and 7 clean weeks for C-2. Therms refiled for gas after C-2                                                      | **Nov 30, 2026** (planned Oct 5)                                              | **Yes, at even odds: 52%.** If there is none, rerun at 52 reporting weeks. Package B might improve the odds, but its scatter is not known |
| **P-02 DAB ozone**          | Test A, plant gas, with P-03's metered saving added back. Half-width 2.2%, margin 2.8% | Request refiled. Package C reading from Sep 28. Weekly DAB rewash report to the CSO                                                             | **Nov 2, 2026** if refiled and approved; each later week costs a reading week | **Yes, 69% chance** if 14% is true. 56% if it does what C-1 did, and then most likely unsuccessful. Without C: no                         |
| **P-03 DAB dryer controls** | Test A, dryer submeter. Half-width 0.7%, margin 1.0% of plant gas                      | Package C. 14 baseline weeks. Gate rerun on real readings the week of Jan 25: scatter must be under 4.5%                                        | **Feb 1, 2027** (planned Dec 7)                                               | **Yes, 80% chance** if dryers hold as quoted. 42% if they drift like the plant meter. 86% if P-02 has not started                         |
| **P-04 JAX fan drives**     | Test C, package D. Saving is 29% of fan power                                          | Package D reading from Aug 31: 7 weeks at fixed speed. Fans stay at fixed speed until then                                                      | **Oct 19, 2026** (as planned)                                                 | **Yes, 88% chance**, assuming 5% weekly scatter. The test works up to 8.5%                                                                |
| **P-05 FTM solar**          | Test C, inverter meter                                                                 | Export reading agreed with the lessor. FTM meter noted as net of solar                                                                          | **Nov 16, 2026** (as planned)                                                 | **Yes**, on 39 weeks. Autumn is missing; confirm at week 52                                                                               |
| **P-06 TPA press water**    | No test can decide. Plant water half-width 1.4%, margin 0.5%                           | Approval states no saving will be reported                                                                                                      | **Jan 11, 2027** (as planned)                                                 | **No.** Package E would do it, but not inside the budget with A and C                                                                     |
| **P-07 Second Night 2**     | Test B, 80 signed against 60 not signed. Half-width 1.4%, margin 1.6%                  | Random calling order fixed before the first call. Only hotels that report occupied rooms. Target pounds = 8% of signed hotels' base-year pounds | **Oct 1, 2026** (40) and **Dec 1, 2026** (40)                                 | **Yes, 58% chance** if 8% is true, 46% at C-5's result                                                                                    |
| **P-08 FTM thermostats**    | No test can decide. Plant power half-width 1.8%, margin 0.3%                           | Approval states no saving will be reported                                                                                                      | **Sep 21, 2026** (as planned)                                                 | **No.** Package G costs more than the project                                                                                             |

*Workbook: Plan rows 5 to 22. Percentages are the chance of a verdict if the stated saving is true. Half-width and margin are shares of plant use.*

##### Metering: \$38,700 committed, \$1,300 left

| **Package** | **Price** | **Reads from** | **Decision**  | **Why**                                                                          |
|-------------|-----------|----------------|---------------|----------------------------------------------------------------------------------|
| **A ORL**   | \$13,800  | Oct 12, 2026   | **Buy**       | C-2, and \$2.1M waiting on it. Must read before P-01 changes how ORL heats water |
| **B ORL**   | \$16,900  | Sep 28, 2026   | **Turn down** | P-01 only. Nothing waits on it, and buying B means giving up C                   |
| **C DAB**   | \$18,500  | Sep 28, 2026   | **Buy**       | P-02 and P-03 share one gas meter. C separates them. \$2.19M waiting             |
| **D JAX**   | \$6,400   | Aug 31, 2026   | **Buy**       | P-04. \$230,000 waiting. The plant meter cannot see a saving this small          |
| **E TPA**   | \$7,900   | Sep 14, 2026   | **Turn down** | P-06. With A and C it comes to \$40,200, \$200 over. Nothing waits on it         |
| **F JAX**   | \$9,200   | Sep 7, 2026    | **Turn down** | C-4. Cannot recover the missing "before"                                         |
| **G FTM**   | \$11,000  | Sep 14, 2026   | **Turn down** | P-08, which saves \$2,787 a year                                                 |

*Workbook: Metering. All 127 combinations were priced. The choice is the same if P-02 stays on hold. First-year calibration of \$900 fits in what is left.*

##### Calendar

| **Date**                 | **What happens**                                                                            |
|--------------------------|---------------------------------------------------------------------------------------------|
| Aug 3, 2026              | Purchase orders for A, C and D. Random calling order for P-07 fixed                         |
| Aug 31, 2026             | Package D reads. P-04 baseline starts                                                       |
| Sep 21, 2026             | P-08 starts                                                                                 |
| Sep 28, 2026             | Package C reads. P-03 baseline starts                                                       |
| Oct 1, 2026              | First 40 hotels of P-07                                                                     |
| Oct 12, 2026             | Package A reads. C-2 clean weeks start                                                      |
| Oct 19, 2026             | P-04 starts                                                                                 |
| Nov 2, 2026              | P-02 starts, if refiled and approved                                                        |
| Nov 16, 2026             | P-05 starts                                                                                 |
| Nov 30, 2026             | P-01 starts. C-2 weeks end. C-2 verdict to the Committee by mid-December                    |
| Dec 1, 2026              | Second 40 hotels of P-07                                                                    |
| Jan 11, 2027             | P-06 starts                                                                                 |
| **Week of Jan 25, 2027** | P-03 gate rerun on real dryer readings. If it fails, the Committee hears before work starts |
| Feb 1, 2027              | P-03 starts                                                                                 |
| **Aug 29, 2027**         | Last day of data. Verdicts to the Committee September 14                                    |

##### Notes the Committee may be asked about

- **P-02 economics.** As filed, gas worth \$65,190 a year. At C-1's results, with water and power counted, about \$19,500, or 28 years to recover the capital. C-1 has already answered the question P-02 would ask. A second test is worth funding once the rewash is fixed.

- **P-05 carbon.** The lessor keeps the certificates. We may report 199 t CO2e a year less on the location-based line, nothing on the market-based line, and we may not say the plant runs on solar. After the lease it saves about \$27,240 a year.

- **P-07 order.** 74% of hotels called last time signed, so 80 signatures need about 108 calls and leave 32 never called. The order is in the workbook (P07_Draw) and rests on a published formula. Internal Audit may replace its one number before the first call.

#### 10. Answers to the July 8 thread

| **Point**                                                                              | **Answer**                                                                                                                                                                                                                                                                                                                                                          |
|----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Clyde Wallace: leave out three KIS ozone weeks**                                     | **Disagree.** The generator is part of what we bought, and its downtime is part of what it delivered. The rule (Rule 3) is the same for everyone. It would not help: without those weeks C-1 is 9.4% (7.8 to 10.9%), still below 11.2%.                                                                                                                             |
| **Clyde: meter the JAX circuits to settle it**                                         | **Half right.** The Scorecard was wrong that power use rose because of the job; the season did that. But package F (\$9,200) would read only the "after". Turned down.                                                                                                                                                                                              |
| **Clyde: DAB ozone and dryer controls before the spring peak**                         | **Yes on timing, if P-02 is refiled and approved.** Ozone Nov 2, steady by Nov 30. Dryer controls Feb 1, steady by Feb 15. His offer to let the dryers wait is what makes both measurable.                                                                                                                                                                          |
| **Clyde: ORL crew booked for October 5**                                               | **Move it to Nov 30.** The C-2 meter reads from Oct 12 and cannot come sooner. Starting October 5 would end any chance of a clean C-2 reading, with \$2.1M waiting on it.                                                                                                                                                                                           |
| **Mark Ward: Second Night beat its target; do not reopen**                             | **Disagree.** See C-5 above. Leaving withdrawals out was not what misled us (5.1% without them, 5.1% with). The choosing quarter and the missing comparison were.                                                                                                                                                                                                   |
| **Mark: phase 2 from the top of the April to June list, 40 in October, 40 in January** | **Disagree on both.** Ranking on a recent quarter repeats the C-5 error, and leaves only low users to compare with. January is past the Register's latest start, Dec 1, 2026. Sign 40 this quarter for October 1 and 40 next quarter for December 1. That keeps to 40 a quarter.                                                                                    |
| **Mark: why did ORL therms per pound rise about 1%?**                                  | ORL washed 3.1% fewer pounds. About 30% of its gas does not move with pounds, so it is spread over fewer of them. That alone predicts a rise of 1.0%; the actual rise was 1.0%. Total gas fell 2.2%. Second Night explains about 0.3 of a point; lower volume elsewhere explains the rest. Therms per pound is the wrong measure for a program that removes pounds. |
| **Leticia Montgomery: rewash log is current**                                          | **Used, and it changed the C-1 verdict.** Healthcare rewash at KIS doubled too, from 4.3% to 9.3%. Please find out why, since ozone is not validated for barrier work.                                                                                                                                                                                              |
| **Leticia: healthcare ozone formulas not validated before 2028**                       | **Agree, and it has a cost.** TPA is now about a quarter healthcare linen. Take TPA out of the \$1.55M ozone plan until then. C-1 also moved the Osceola linen's gas and water from KIS to TPA. Those are not savings, and none is counted here.                                                                                                                    |

#### 11. Audit requirements, and the limits of this method

| **IA-26-014**                    | **Where it is met**                                                                                                                             |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **R1 Same data, same answer**    | Sections 1 to 5: every choice is fixed in advance, in Excel functions. Not yet proven by two people. Internal Audit's August test will do that. |
| **R2 Verdicts and interval**     | Page 1, Section 8. What would give a verdict: C-2 package A; C-4 nothing practical.                                                             |
| **R3 Exclusions**                | Rules 2 and 3, applied to all. Full list in Appendix A and in the workbook (Left_Out).                                                          |
| **R4 Before money is spent**     | Section 6 for all future requests; Section 9 for P-01 to P-08.                                                                                  |
| **R5 Units, no double counting** | Section 7, Rule 4, and Section 8.                                                                                                               |

- **False alarms.** We ran the test 8 times where no saving was possible. 6 intervals included zero; about nine in ten should. Both misses were at DAB, the larger 2.8%. Real intervals may be somewhat wider than stated, most of all at DAB. C-1's interval could be 1.28 times wider and the verdict would hold.

- **C-2 covers spring only.** Its saving in winter is not known. Package A's seven autumn weeks answer the verdict, not the season.

- **Planning figures I had to assume** are marked in the workbook (Params): fan scatter, heat-meter scatter, inverter accuracy, and reading Bayline's "within 3%" as one standard deviation. Each is checked on real readings before work starts.

- **Not determined:** lost Second Night billing, the cost of rewash labor and linen wear at KIS, trucking for Osceola, and carbon from water. None is in the folder.

#### Appendix A. What was left out of the five results

|             | **Left out**                                | **Why**                                                   |
|-------------|---------------------------------------------|-----------------------------------------------------------|

… (the rest is in the original file)
