# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Box\_Shipments\_Forecast\_Workbook\_2026-11.xlsx

[Open the file](output/Box_Shipments_Forecast_Workbook_2026-11.xlsx) · Excel workbook, 99 KB

**Sheet: Read me**

| Regional Box Shipments Outlook, November 2026: forecast workbook |   |
|---|---|
| Ohio Valley Independent Box Makers Association. For Olga Banks, Statistics Committee. Shipment volume only. No plant is identified. |   |
| How to trace a number |   |
| Start here | Text: look the number up in Numbers in text. Tables and Figure 1: go to Outlook tables. Both link to the sheet where the figure is worked out, and that sheet links to the data. |
| Colors | Blue figures are typed in from a source file. Black figures are formulas. |
| Sheets |   |
| Outlook tables | Tables 1 to 3 and the Figure 1 data. |
| Numbers in text | Each number in the text, its formula and a check. |
| Monthly, Shipping days | The October shipments file, in the same cells as the source. |
| Scioto October | The October baseline and downside case. |
| Revisions | May, June and July totals, August and now. |
| Quarterly | Shipments per day, explanatory variables, fitted values and residuals. |
| Equation | Coefficients, fit, comparison with August and residual checks. |
| Forecast | The quarterly forecast for both cases, the ranges, the years and the seasonally adjusted rate. |
| August check | August outlook reproduced, the third-quarter miss split into parts, and the change in the 2027 forecast explained. |
| End use | The fall by end use and by cause. |
| Equation tests | The equation against five alternatives. |
| Method |   |
| Equation | Ordinary least squares, 2017Q1 to 2026Q3, same variables as August. It was tested and kept. Nothing in the method has changed. |
| Current quarter | October as reported, plus the equation for November and December using the five-year ratio. |
| Ranges | 80 percent prediction interval, t distribution. Fourth quarter of 2026: the two months to come only. Years: from the covariance of the quarterly forecasts. |
| Downside | The Scioto downside case through the same equation. October is the same in both cases. |
| Judgments and limits |   |
| October is preliminary | 41 of 43 plants had reported. The statistics office expects the total to move by no more than 2 or 3 MMSF. |
| October plant count | The count falls from 44 to 43 because two reports were combined. No volume was lost and no adjustment is needed. |
| Third-quarter output | Scioto still labels it an estimate. It will be revised on 21 January 2027. |
| 2025Q4 | Shipments ran 2.2 percent above the equation, the largest miss in the sample. The quarter is kept. Equation tests shows the effect of setting it aside. |
| The ranges are narrow | They cover error in the equation, not error in the output assumptions. The third quarter of 2026 fell below the August range and the August downside case for that reason. |
| Plant details left out | The source file gives plant numbers in its revision reasons and notes. They are removed here. |
| Checks |   |
| Numbers in text | OK: all printed numbers agree with the workbook |
| August check | OK: the August outlook is reproduced |
| August check | OK: parts of the third-quarter miss add up |
| Equation | OK: two routes to the standard errors agree |
| Revisions | OK: revised totals agree with Monthly |

**Sheet: Outlook tables**

| Figures behind the tables and chart in the November 2026 outlook |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All cells are links to the working sheets. |   |   |   |   |   |   |   |   |   |   |
| Table 1. Box shipments, actual and forecast |   |   |   |   |   |   |   |   |   |   |
| Period | Shipments (MMSF) | Change from year ago | Shipping days | Shipments per day | Change from year ago | 80% range, low | 80% range, high | Downside case (MMSF) | Downside, change from year ago | Where it comes from |
| 2026 Q1 (actual) | 2519.7 | -0.0269 | 63 | 39.9952 | -0.0269 |   |   |   |   | Quarterly, column C |
| 2026 Q2 (actual) | 2569.4 | -0.0335 | 64 | 40.1469 | -0.0335 |   |   |   |   | Quarterly, column C |
| 2026 Q3 (actual) | 2499.5 | -0.0392 | 64 | 39.0547 | -0.0392 |   |   |   |   | Quarterly, column C |
| 2026 Q4 | 2425.72 | -0.0623 | 63 | 38.5035 | -0.0623 | 2407.58 | 2444.08 | 2419.6 | -0.0647 | Forecast, sections 2 and 4 |
| 2027 Q1 | 2441.75 | -0.0309 | 63 | 38.7579 | -0.0309 | 2413.82 | 2470 | 2402.69 | -0.0464 | Forecast, sections 2 and 4 |
| 2027 Q2 | 2536.64 | -0.0127 | 64 | 39.635 | -0.0127 | 2507.8 | 2565.81 | 2469.7 | -0.0388 | Forecast, sections 2 and 4 |
| 2027 Q3 | 2514.29 | 0.0059 | 64 | 39.2858 | 0.0059 | 2485.93 | 2542.98 | 2439.99 | -0.0238 | Forecast, sections 2 and 4 |
| 2027 Q4 | 2413.58 | -0.005 | 62 | 38.9287 | 0.011 | 2385.95 | 2441.52 | 2344.64 | -0.031 | Forecast, sections 2 and 4 |
| 2025 (actual) | 10436.4 | -0.0033 | 254 | 41.0882 | 0.0006 |   |   |   |   | Forecast, section 3 |
| 2026 | 10014.3 | -0.0404 | 254 | 39.4265 | -0.0404 | 9996.07 | 10032.6 | 10008.2 | -0.041 | Forecast, section 3 |
| 2027 | 9906.26 | -0.0108 | 253 | 39.1552 | -0.0069 | 9840.98 | 9971.55 | 9657.02 | -0.0351 | Forecast, section 3 |
| Table 2. Output assumptions (2017 = 100) |   |   |   |   |   |   |   |   |   |   |
| Index | 2026 Q1 | 2026 Q2 | 2026 Q3 | 2026 Q4 | 2027 Q1 | 2027 Q2 | 2027 Q3 | 2027 Q4 |   |   |
| Nondurable goods | 101.5 | 100.8 | 100 | 99.9 | 100.1 | 100.5 | 101 | 101.4 |   |   |
| August outlook | 101.5 | 101 | 101.4 | 101.7 | 102 | 102.3 | 102.6 | 102.8 |   |   |
| Downside case | 101.5 | 100.8 | 100 | 99.6 | 99 | 98.7 | 98.9 | 99.3 |   |   |
| Durable goods | 100.1 | 98.6 | 97.2 | 96.9 | 97.2 | 97.9 | 98.7 | 99.5 |   |   |
| August outlook | 100.1 | 99.2 | 99.9 | 100.5 | 101.1 | 101.6 | 102.1 | 102.5 |   |   |
| Downside case | 100.1 | 98.6 | 97.2 | 96.3 | 94.4 | 93.2 | 93.6 | 94.7 |   |   |
| Table 3. Shipments per day by end use, January through October |   |   |   |   |   |   |   |   |   |   |
| End use | 2025 | 2026 | Change | Points of the total |   |   |   |   |   |   |
| Food &amp; beverage | 16.429 | 15.9944 | -0.0265 | -1.0551 |   |   |   |   |   |   |
| Other nondurables | 7.0799 | 6.7437 | -0.0475 | -0.8163 |   |   |   |   |   |   |
| Durable goods | 8.8355 | 8.131 | -0.0797 | -1.7104 |   |   |   |   |   |   |
| Retail &amp; e-commerce | 6.2626 | 6.2803 | 0.0028 | 0.0429 |   |   |   |   |   |   |
| All other | 2.5836 | 2.5272 | -0.0218 | -0.137 |   |   |   |   |   |   |
| Total | 41.1907 | 39.6765 | -0.0368 | -3.6759 |   |   |   |   |   |   |
| Figure 1. Box shipments per shipping day by quarter (MMSF) |   |   |   |   |   |   |   |   |   |   |
| Quarter | Actual | Forecast | 80% range, low | 80% range, high | Downside case | August forecast |   |   |   |   |
| 2021 Q1 | 44.3222 |   |   |   |   |   |   |   |   |   |
| 2021 Q2 | 46.0875 |   |   |   |   |   |   |   |   |   |
| 2021 Q3 | 45.5656 |   |   |   |   |   |   |   |   |   |
| 2021 Q4 | 44.7613 |   |   |   |   |   |   |   |   |   |
| 2022 Q1 | 42.4688 |   |   |   |   |   |   |   |   |   |
| 2022 Q2 | 43.9688 |   |   |   |   |   |   |   |   |   |
| 2022 Q3 | 42.7797 |   |   |   |   |   |   |   |   |   |
| 2022 Q4 | 42.0258 |   |   |   |   |   |   |   |   |   |
| 2023 Q1 | 41.7 |   |   |   |   |   |   |   |   |   |
| 2023 Q2 | 42.0203 |   |   |   |   |   |   |   |   |   |
| 2023 Q3 | 41.6063 |   |   |   |   |   |   |   |   |   |
| 2023 Q4 | 40.8145 |   |   |   |   |   |   |   |   |   |
| 2024 Q1 | 41.0281 |   |   |   |   |   |   |   |   |   |
| 2024 Q2 | 41.7641 |   |   |   |   |   |   |   |   |   |
| 2024 Q3 | 40.7672 |   |   |   |   |   |   |   |   |   |
| 2024 Q4 | 40.6841 |   |   |   |   |   |   |   |   |   |
| 2025 Q1 | 41.1016 |   |   |   |   |   |   |   |   |   |
| 2025 Q2 | 41.5391 |   |   |   |   |   |   |   |   |   |
| 2025 Q3 | 40.6484 |   |   |   |   |   |   |   |   |   |
| 2025 Q4 | 41.0635 |   |   |   |   |   |   |   |   |   |
| 2026 Q1 | 39.9952 |   |   |   |   |   |   |   |   |   |
| 2026 Q2 | 40.1469 |   |   |   |   | 40.0688 |   |   |   |   |
| 2026 Q3 | 39.0547 | 39.0547 | 39.0547 | 39.0547 | 39.0547 | 39.6975 |   |   |   |   |
| 2026 Q4 |   | 38.5035 | 38.2155 | 38.7949 | 38.4063 | 39.5165 |   |   |   |   |
| 2027 Q1 |   | 38.7579 | 38.3146 | 39.2064 | 38.1379 | 39.7287 |   |   |   |   |
| 2027 Q2 |   | 39.635 | 39.1844 | 40.0908 | 38.589 | 40.5481 |   |   |   |   |
| 2027 Q3 |   | 39.2858 | 38.8426 | 39.7341 | 38.1249 | 40.1363 |   |   |   |   |

… (1 more rows in the original file)

(1 chart on this sheet)

**Sheet: Numbers in text**

| Every number quoted in the text of the outlook, with its source |   |   |   |   |   |
|---|---|---|---|---|---|
| Column C is what the outlook prints. Column D is calculated here from the linked sheets. Column E compares the two at the printed precision. |   |   |   |   |   |
| Section | Number | In the outlook | Calculated | Agrees | Source |
| Opening | 2026 shipments, billion square feet | 10.01 | 10.0143 | OK | Forecast, section 3 |
| Opening | 2026 decline from 2025 | 0.04 | 0.0404 | OK | Forecast, section 3 |
| Opening | 2027 shipments, billion square feet | 9.91 | 9.9063 | OK | Forecast, section 3 |
| Opening | 2027 decline from 2026 | 0.011 | 0.0108 | OK | Forecast, section 3 |
| Opening | August forecast of the 2026 decline | 0.031 | 0.0309 | OK | August outlook, Table 1 |
| Opening | August forecast for 2027: no change (published as +0.1 percent) | 0.001 | 0.0011 | OK | August outlook, Table 1 |
| What happened so far | Shipments, January through October 2026 (MMSF) | 8451 | 8451.1 | OK | End use, section 1 |
| What happened so far | Decline from the same months of 2025 | 0.041 | 0.0413 | OK | End use, section 1 |
| What happened so far | Fewer shipping days | 1 | 1 | OK | End use, section 1 |
| What happened so far | Decline per shipping day | 0.037 | 0.0368 | OK | End use, section 1 |
| What happened so far | Durable goods boxes, decline per day | 0.08 | 0.0797 | OK | End use, section 1 |
| What happened so far | Durable goods boxes, points of the 3.7 | 1.7 | 1.7104 | OK | End use, section 1 |
| What happened so far | Food and beverage, points | 1.1 | 1.0551 | OK | End use, section 1 |
| What happened so far | Other nondurables, points | 0.8 | 0.8163 | OK | End use, section 1 |
| What happened so far | August forecast for the third quarter (MMSF) | 2541 | 2540.64 | OK | August check, section 5 |
| What happened so far | Third quarter as shipped (MMSF). 2,499.5 rounds to 2,500. | 2500 | 2499.5 | OK | August check, section 5 |
| What happened so far | Third quarter below forecast | 0.016 | 0.0162 | OK | August check, section 5 |
| What happened so far | Shipped was below the August range. Low end (MMSF) | 2521 | 2521 | OK | August outlook, Table 1 |
| What happened so far | Shipped was below the August downside case (MMSF) | 2526 | 2526 | OK | August outlook, Table 1 |
| What happened so far | Size of the miss (MMSF) | 41 | 41.1414 | OK | August check, section 5 |
| What happened so far | Miss from output assumptions (MMSF) | 30 | 29.7984 | OK | August check, section 5 |
| What happened so far | Miss from the equation (MMSF) | 8 | 7.743 | OK | August check, section 5 |
| The forecast | October shipments (MMSF) | 862.5 | 862.5 | OK | Monthly, row 122 |
| The forecast | November and December forecast (MMSF) | 1563 | 1563.22 | OK | Forecast, section 2 |
| The forecast | Fourth quarter of 2026 (MMSF) | 2426 | 2425.72 | OK | Forecast, section 2 |
| The forecast | Fourth quarter, decline from a year earlier | 0.062 | 0.0623 | OK | Outlook tables, Table 1 |
| The forecast | Points of that from the strong fourth quarter of 2025 | 2 | 2.0541 | OK | Forecast, section 7 |
| The forecast | Rise per quarter in 2027, seasonally adjusted, average | 0.003 | 0.0027 | OK | Forecast, section 5 |
| The forecast | First quarter with a rise per day from a year earlier: quarter of 2027 | 3 | 3 | OK | Forecast, section 5 |
| The forecast | Same, in the August outlook | 2 | 2 | OK | August check, section 4 |
| What drives it | Effect of 1 percent more nondurable output (percent) | 0.76 | 0.7589 | OK | Equation |
| What drives it | Effect of 1 percent more durable output (percent) | 0.26 | 0.2648 | OK | Equation |
| What drives it | Trend per quarter (percent) | 0.25 | 0.2506 | OK | Equation |
| What drives it | Trend per year (percent) | 1 | 1.0022 | OK | Equation |
| What drives it | Shipments per day, first three quarters, average decline (percent) | 3.3 | 3.3214 | OK | End use, section 3 |
| What drives it | from nondurable output (points) | 1.4 | 1.3696 | OK | End use, section 3 |
| What drives it | from durable output (points) | 1.1 | 1.0889 | OK | End use, section 3 |
| What drives it | from the trend (points) | 1 | 1.0022 | OK | End use, section 3 |
| What drives it | 2027 forecast lower than August (MMSF) | 219 | 218.631 | OK | August check, section 6 |
| What drives it | 2027 forecast lower than August | 0.022 | 0.0216 | OK | August check, section 6 |
| What drives it | from nondurable output (MMSF) | 126 | 126.256 | OK | August check, section 6 |
| What drives it | from durable output (MMSF) | 92 | 91.5 | OK | August check, section 6 |
| What could change it | Downside case, 2026 (MMSF) | 10008 | 10008.2 | OK | Forecast, section 3 |
| What could change it | Downside case, 2027 (MMSF) | 9657 | 9657.02 | OK | Forecast, section 3 |
| What could change it | Downside case, decline in 2027 | 0.035 | 0.0351 | OK | Forecast, section 3 |
| What could change it | Downside low, seasonally adjusted: quarter of 2027 | 2 | 2 | OK | Forecast, section 5. Second and third quarters are almost equal |
| What could change it | Fourth quarter of 2025 above the equation (percent) | 2.2 | 2.1907 | OK | Quarterly, row 40 |
| What could change it | 2027 lower if that quarter is left out | 0.003 | 0.0029 | OK | Equation tests, row 6 |
| Equation note | Observations | 39 | 39 | OK | Equation |
| Equation note | R-squared | 0.97 | 0.9675 | OK | Equation |
| Equation note | Standard error (percent) | 0.8 | 0.7833 | OK | Equation |

**Sheet: Monthly**

| Monthly box shipments by end use, MMSF, not seasonally adjusted |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Box\_Shipments\_thru\_2026-10.xlsx, sheet Monthly, run date 13 November 2026. Columns A to K sit in the same cells as in the source. Columns L and M are added. Status: F final, R revised since August, P preliminary. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Shipping days | Plants in program | Plants reporting | Food &amp; beverage | Other nondurables | Durable goods | Retail &amp; e-commerce | All other | Total | Status | Quarter | Total per day |
| 2017-01-01 | 21 | 49 | 49 | 349.3 | 159.7 | 193.3 | 108.7 | 63.4 | 874.4 | F | 2017Q1 | 41.6381 |
| 2017-02-01 | 20 | 49 | 49 | 337.2 | 152.4 | 189.5 | 106.2 | 59.5 | 844.8 | F | 2017Q1 | 42.24 |
| 2017-03-01 | 23 | 49 | 49 | 394.1 | 180.7 | 219.3 | 123.2 | 70 | 987.3 | F | 2017Q1 | 42.9261 |
| 2017-04-01 | 20 | 49 | 49 | 354.3 | 156.1 | 192.4 | 113.7 | 61.1 | 877.6 | F | 2017Q2 | 43.88 |
| 2017-05-01 | 22 | 49 | 49 | 393.8 | 174.1 | 207 | 123 | 68.1 | 966 | F | 2017Q2 | 43.9091 |
| 2017-06-01 | 22 | 49 | 49 | 390.8 | 171 | 213.3 | 125.3 | 68.3 | 968.7 | F | 2017Q2 | 44.0318 |
| 2017-07-01 | 20 | 49 | 49 | 348 | 151.2 | 188.3 | 109.5 | 59.9 | 856.9 | F | 2017Q3 | 42.845 |
| 2017-08-01 | 23 | 49 | 49 | 401.9 | 178.2 | 212.6 | 126.9 | 71.2 | 990.8 | F | 2017Q3 | 43.0783 |
| 2017-09-01 | 20 | 49 | 49 | 354.1 | 154.6 | 184.5 | 114.9 | 62 | 870.1 | F | 2017Q3 | 43.505 |
| 2017-10-01 | 22 | 49 | 49 | 384.6 | 173 | 214.7 | 133.5 | 66.7 | 972.5 | F | 2017Q4 | 44.2045 |
| 2017-11-01 | 20 | 49 | 49 | 337.6 | 154.9 | 189 | 123.8 | 59.6 | 864.9 | F | 2017Q4 | 43.245 |
| 2017-12-01 | 20 | 49 | 49 | 332.5 | 148.1 | 183.4 | 119.9 | 57.8 | 841.7 | F | 2017Q4 | 42.085 |
| 2018-01-01 | 22 | 49 | 49 | 370.1 | 168.6 | 213.8 | 120.3 | 66.3 | 939.1 | F | 2018Q1 | 42.6864 |
| 2018-02-01 | 20 | 49 | 49 | 343.4 | 155.3 | 198.2 | 109.7 | 61.5 | 868.1 | F | 2018Q1 | 43.405 |
| 2018-03-01 | 22 | 49 | 49 | 387 | 177.2 | 220.8 | 121.7 | 66.1 | 972.8 | F | 2018Q1 | 44.2182 |
| 2018-04-01 | 21 | 49 | 49 | 370.2 | 167.9 | 212.4 | 118.5 | 63.1 | 932.1 | F | 2018Q2 | 44.3857 |
| 2018-05-01 | 22 | 49 | 49 | 398.3 | 177.7 | 221.1 | 129.4 | 67.8 | 994.3 | F | 2018Q2 | 45.1955 |
| 2018-06-01 | 21 | 49 | 49 | 373.6 | 164.7 | 213 | 121.4 | 66.2 | 938.9 | F | 2018Q2 | 44.7095 |
| 2018-07-01 | 21 | 49 | 49 | 363.3 | 159.9 | 204.1 | 117.2 | 60.2 | 904.7 | F | 2018Q3 | 43.081 |
| 2018-08-01 | 23 | 49 | 49 | 409.8 | 178.4 | 230.5 | 134.5 | 67.3 | 1020.5 | F | 2018Q3 | 44.3696 |
| 2018-09-01 | 19 | 49 | 49 | 333.9 | 146.8 | 184.9 | 108.4 | 57 | 831 | F | 2018Q3 | 43.7368 |
| 2018-10-01 | 23 | 49 | 49 | 391.8 | 182 | 220 | 144.3 | 67.1 | 1005.2 | F | 2018Q4 | 43.7043 |
| 2018-11-01 | 20 | 49 | 49 | 337.9 | 153.3 | 188.5 | 125.1 | 58.5 | 863.3 | F | 2018Q4 | 43.165 |
| 2018-12-01 | 20 | 49 | 49 | 326.2 | 148.9 | 184 | 119.7 | 55.9 | 834.7 | F | 2018Q4 | 41.735 |
| 2019-01-01 | 22 | 48 | 48 | 380.7 | 173.2 | 214.6 | 122.5 | 64.6 | 955.6 | F | 2019Q1 | 43.4364 |
| 2019-02-01 | 20 | 48 | 48 | 349.3 | 155.8 | 198.8 | 111 | 60.1 | 875 | F | 2019Q1 | 43.75 |
| 2019-03-01 | 21 | 48 | 48 | 364.7 | 164.9 | 209.9 | 118.5 | 64.1 | 922.1 | F | 2019Q1 | 43.9095 |
| 2019-04-01 | 22 | 48 | 48 | 386.4 | 173.9 | 209.8 | 125.9 | 64.9 | 960.9 | F | 2019Q2 | 43.6773 |
| 2019-05-01 | 22 | 48 | 48 | 390.7 | 174.9 | 220.4 | 128.7 | 65.8 | 980.5 | F | 2019Q2 | 44.5682 |
| 2019-06-01 | 20 | 48 | 48 | 358 | 157.2 | 200.2 | 117.5 | 62 | 894.9 | F | 2019Q2 | 44.745 |
| 2019-07-01 | 22 | 48 | 48 | 384 | 168.8 | 208.7 | 127.1 | 65.1 | 953.7 | F | 2019Q3 | 43.35 |
| 2019-08-01 | 22 | 48 | 48 | 389.1 | 169.2 | 212.7 | 127 | 63.6 | 961.6 | F | 2019Q3 | 43.7091 |
| 2019-09-01 | 20 | 48 | 48 | 358 | 156.1 | 191.8 | 118.6 | 59.6 | 884.1 | F | 2019Q3 | 44.205 |
| 2019-10-01 | 23 | 48 | 48 | 390.1 | 173.6 | 213.9 | 145.1 | 65.2 | 987.9 | F | 2019Q4 | 42.9522 |
| 2019-11-01 | 19 | 48 | 48 | 314.6 | 146.1 | 172.6 | 120.2 | 52.2 | 805.7 | F | 2019Q4 | 42.4053 |
| 2019-12-01 | 21 | 48 | 48 | 338 | 151.5 | 189.5 | 127.8 | 56.3 | 863.1 | F | 2019Q4 | 41.1 |
| 2020-01-01 | 22 | 47 | 47 | 367.3 | 165.7 | 201.3 | 124 | 64.4 | 922.7 | F | 2020Q1 | 41.9409 |
| 2020-02-01 | 20 | 47 | 47 | 345 | 152.6 | 183.8 | 113.6 | 59.6 | 854.6 | F | 2020Q1 | 42.73 |
| 2020-03-01 | 22 | 47 | 47 | 380.1 | 168.9 | 207.1 | 128 | 64.3 | 948.4 | F | 2020Q1 | 43.1091 |
| 2020-04-01 | 22 | 47 | 47 | 372.1 | 158.1 | 139.4 | 143.2 | 63.8 | 876.6 | F | 2020Q2 | 39.8455 |
| 2020-05-01 | 20 | 47 | 47 | 339.2 | 143.6 | 131.4 | 128.9 | 59.5 | 802.6 | F | 2020Q2 | 40.13 |
| 2020-06-01 | 22 | 47 | 47 | 376.5 | 159.1 | 143.1 | 145 | 64.2 | 887.9 | F | 2020Q2 | 40.3591 |
| 2020-07-01 | 22 | 47 | 47 | 382.8 | 162.1 | 184.3 | 145.7 | 63.9 | 938.8 | F | 2020Q3 | 42.6727 |
| 2020-08-01 | 21 | 47 | 47 | 375.6 | 159.3 | 185.4 | 143.5 | 64.8 | 928.6 | F | 2020Q3 | 44.219 |
| 2020-09-01 | 21 | 47 | 47 | 375.3 | 162.2 | 188.9 | 143.4 | 62 | 931.8 | F | 2020Q3 | 44.3714 |
| 2020-10-01 | 22 | 47 | 47 | 388.4 | 170.8 | 203.4 | 164.2 | 62.8 | 989.6 | F | 2020Q4 | 44.9818 |
| 2020-11-01 | 19 | 47 | 47 | 324.5 | 145.5 | 174.6 | 141 | 54.6 | 840.2 | F | 2020Q4 | 44.2211 |
| 2020-12-01 | 22 | 47 | 47 | 370.2 | 162.6 | 198.3 | 157.6 | 62.6 | 951.3 | F | 2020Q4 | 43.2409 |
| 2021-01-01 | 20 | 47 | 47 | 339.2 | 151.5 | 184.6 | 128.8 | 56.9 | 861 | F | 2021Q1 | 43.05 |
| 2021-02-01 | 20 | 47 | 47 | 358.6 | 160.2 | 188.8 | 130.6 | 62.3 | 900.5 | F | 2021Q1 | 45.025 |
| 2021-03-01 | 23 | 47 | 47 | 408.5 | 180.5 | 220.5 | 153.6 | 67.7 | 1030.8 | F | 2021Q1 | 44.8174 |
| 2021-04-01 | 22 | 47 | 47 | 399.9 | 177.8 | 215.7 | 152.7 | 67.7 | 1013.8 | F | 2021Q2 | 46.0818 |
| 2021-05-01 | 20 | 47 | 47 | 363 | 159.8 | 196.4 | 136.7 | 58.8 | 914.7 | F | 2021Q2 | 45.735 |
| 2021-06-01 | 22 | 47 | 47 | 406.9 | 179.4 | 217.3 | 153.3 | 64.2 | 1021.1 | F | 2021Q2 | 46.4136 |
| 2021-07-01 | 21 | 47 | 47 | 372.7 | 159.3 | 197.4 | 142.4 | 60.7 | 932.5 | F | 2021Q3 | 44.4048 |
| 2021-08-01 | 22 | 47 | 47 | 403.6 | 172.4 | 218.4 | 155.1 | 64.2 | 1013.7 | F | 2021Q3 | 46.0773 |
| 2021-09-01 | 21 | 47 | 47 | 388.4 | 166.3 | 205.8 | 146.7 | 62.8 | 970 | F | 2021Q3 | 46.1905 |

… (61 more rows in the original file)

**Sheet: Shipping days**

| Shipping days by month, 2017 to 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: same file, sheet Shipping days. Same cell addresses. Weekdays less the seven program holidays. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year total |
| 2017 | 21 | 20 | 23 | 20 | 22 | 22 | 20 | 23 | 20 | 22 | 20 | 20 | 253 |
| 2018 | 22 | 20 | 22 | 21 | 22 | 21 | 21 | 23 | 19 | 23 | 20 | 20 | 254 |
| 2019 | 22 | 20 | 21 | 22 | 22 | 20 | 22 | 22 | 20 | 23 | 19 | 21 | 254 |
| 2020 | 22 | 20 | 22 | 22 | 20 | 22 | 22 | 21 | 21 | 22 | 19 | 22 | 255 |
| 2021 | 20 | 20 | 23 | 22 | 20 | 22 | 21 | 22 | 21 | 21 | 20 | 21 | 253 |
| 2022 | 21 | 20 | 23 | 21 | 21 | 22 | 20 | 23 | 21 | 21 | 20 | 21 | 254 |
| 2023 | 21 | 20 | 23 | 20 | 22 | 22 | 20 | 23 | 20 | 22 | 20 | 20 | 253 |
| 2024 | 22 | 21 | 21 | 22 | 22 | 20 | 22 | 22 | 20 | 23 | 19 | 21 | 255 |
| 2025 | 22 | 20 | 21 | 22 | 21 | 21 | 22 | 21 | 21 | 23 | 18 | 22 | 254 |
| 2026 | 21 | 20 | 22 | 22 | 20 | 22 | 22 | 21 | 21 | 22 | 19 | 22 | 254 |
| 2027 | 20 | 20 | 23 | 22 | 20 | 22 | 21 | 22 | 21 | 21 | 20 | 21 | 253 |

**Sheet: Scioto October**

| Scioto Macro Advisors, Ohio Valley Quarterly, October 2026 (2017 = 100, seasonally adjusted) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: Scioto\_OhioValley\_Quarterly\_2026-10.csv, released 22 October 2026. BASE is the baseline, DOWN the downside case. ND nondurable output, DUR durable output, CONS.GOODS real consumer goods spending, EMP.MFG factory employment. |   |   |   |   |   |   |   |   |   |
| quarter | status | OV.MFG.ND.BASE | OV.MFG.ND.DOWN | OV.MFG.DUR.BASE | OV.MFG.DUR.DOWN | OV.CONS.GOODS.BASE | OV.CONS.GOODS.DOWN | OV.EMP.MFG.BASE | OV.EMP.MFG.DOWN |
| 2017Q1 | history | 99.2 | 99.2 | 100 | 100 | 99.1 | 99.1 | 99.4 | 99.4 |
| 2017Q2 | history | 99.7 | 99.7 | 99.6 | 99.6 | 99.8 | 99.8 | 99.8 | 99.8 |
| 2017Q3 | history | 100.1 | 100.1 | 99.5 | 99.5 | 100.3 | 100.3 | 100.2 | 100.2 |
| 2017Q4 | history | 100.9 | 100.9 | 100.9 | 100.9 | 100.8 | 100.8 | 100.6 | 100.6 |
| 2018Q1 | history | 100.6 | 100.6 | 103 | 103 | 101.2 | 101.2 | 101.1 | 101.1 |
| 2018Q2 | history | 102.2 | 102.2 | 103.4 | 103.4 | 101.9 | 101.9 | 101.6 | 101.6 |
| 2018Q3 | history | 101.7 | 101.7 | 103.8 | 103.8 | 102.4 | 102.4 | 102 | 102 |
| 2018Q4 | history | 102.8 | 102.8 | 103.8 | 103.8 | 102.6 | 102.6 | 102.2 | 102.2 |
| 2019Q1 | history | 102.2 | 102.2 | 103.4 | 103.4 | 103 | 103 | 102.3 | 102.3 |
| 2019Q2 | history | 101.7 | 101.7 | 102.7 | 102.7 | 103.9 | 103.9 | 102.1 | 102.1 |
| 2019Q3 | history | 102.1 | 102.1 | 102.4 | 102.4 | 104.6 | 104.6 | 101.8 | 101.8 |
| 2019Q4 | history | 101.4 | 101.4 | 101.3 | 101.3 | 105 | 105 | 101.3 | 101.3 |
| 2020Q1 | history | 101.6 | 101.6 | 98.8 | 98.8 | 104.4 | 104.4 | 100.8 | 100.8 |
| 2020Q2 | history | 95.5 | 95.5 | 73.9 | 73.9 | 101.8 | 101.8 | 88.9 | 88.9 |
| 2020Q3 | history | 99.4 | 99.4 | 94 | 94 | 109.7 | 109.7 | 94.1 | 94.1 |
| 2020Q4 | history | 101.9 | 101.9 | 98.9 | 98.9 | 110.3 | 110.3 | 95.6 | 95.6 |
| 2021Q1 | history | 101.4 | 101.4 | 100.2 | 100.2 | 114.9 | 114.9 | 96.2 | 96.2 |
| 2021Q2 | history | 103.3 | 103.3 | 101.7 | 101.7 | 117.6 | 117.6 | 96.9 | 96.9 |
| 2021Q3 | history | 102.2 | 102.2 | 102.3 | 102.3 | 116.8 | 116.8 | 97.8 | 97.8 |
| 2021Q4 | history | 103.6 | 103.6 | 103.9 | 103.9 | 117.4 | 117.4 | 98.6 | 98.6 |
| 2022Q1 | history | 104.4 | 104.4 | 105.4 | 105.4 | 117.1 | 117.1 | 99.5 | 99.5 |
| 2022Q2 | history | 104.7 | 104.7 | 107.2 | 107.2 | 116.6 | 116.6 | 100.4 | 100.4 |
| 2022Q3 | history | 103.2 | 103.2 | 106.9 | 106.9 | 116.3 | 116.3 | 101 | 101 |
| 2022Q4 | history | 102.5 | 102.5 | 105.5 | 105.5 | 116.5 | 116.5 | 101.2 | 101.2 |
| 2023Q1 | history | 101.6 | 101.6 | 105.9 | 105.9 | 117.2 | 117.2 | 101.4 | 101.4 |
| 2023Q2 | history | 101 | 101 | 105.1 | 105.1 | 117.6 | 117.6 | 101.3 | 101.3 |
| 2023Q3 | history | 101.7 | 101.7 | 104.9 | 104.9 | 118.4 | 118.4 | 101.2 | 101.2 |
| 2023Q4 | history | 101.1 | 101.1 | 104 | 104 | 119 | 119 | 101 | 101 |
| 2024Q1 | history | 100.9 | 100.9 | 104.1 | 104.1 | 119.3 | 119.3 | 100.7 | 100.7 |
| 2024Q2 | history | 102.8 | 102.8 | 102.8 | 102.8 | 120.1 | 120.1 | 100.4 | 100.4 |
| 2024Q3 | history | 101.5 | 101.5 | 101.9 | 101.9 | 121.2 | 121.2 | 100 | 100 |
| 2024Q4 | history | 101.8 | 101.8 | 102 | 102 | 122 | 122 | 99.6 | 99.6 |
| 2025Q1 | history | 102.8 | 102.8 | 103.3 | 103.3 | 122.2 | 122.2 | 99.4 | 99.4 |
| 2025Q2 | history | 102.7 | 102.7 | 102.6 | 102.6 | 122.9 | 122.9 | 99.2 | 99.2 |
| 2025Q3 | history | 102.3 | 102.3 | 102.4 | 102.4 | 123.1 | 123.1 | 98.9 | 98.9 |
| 2025Q4 | history | 102.4 | 102.4 | 101.1 | 101.1 | 123 | 123 | 98.5 | 98.5 |
| 2026Q1 | history | 101.5 | 101.5 | 100.1 | 100.1 | 122.8 | 122.8 | 98 | 98 |
| 2026Q2 | history | 100.8 | 100.8 | 98.6 | 98.6 | 122.6 | 122.6 | 97.4 | 97.4 |
| 2026Q3 | estimate | 100 | 100 | 97.2 | 97.2 | 122.4 | 122.4 | 96.8 | 96.8 |
| 2026Q4 | forecast | 99.9 | 99.6 | 96.9 | 96.3 | 122.5 | 121.9 | 96.4 | 96.1 |
| 2027Q1 | forecast | 100.1 | 99 | 97.2 | 94.4 | 122.9 | 121.4 | 96.2 | 95.3 |
| 2027Q2 | forecast | 100.5 | 98.7 | 97.9 | 93.2 | 123.5 | 121.2 | 96.2 | 94.6 |
| 2027Q3 | forecast | 101 | 98.9 | 98.7 | 93.6 | 124.2 | 121.6 | 96.4 | 94.3 |
| 2027Q4 | forecast | 101.4 | 99.3 | 99.5 | 94.7 | 124.9 | 122.2 | 96.7 | 94.4 |

**Sheet: Revisions**

| Totals revised since the August 2026 outlook (MMSF) |   |   |   |   |
|---|---|---|---|---|
| Source: same file, sheet Revisions. Reasons are given without plant numbers because plant information is confidential to the statistics office. |   |   |   |   |
| Month | As of 14 Aug 2026 | As of 13 Nov 2026 | Change | Reason |
| 2026-05-01 | 803.3 | 804.6 | 1.3 | A corrected report was filed. |
| 2026-06-01 | 880 | 883.7 | 3.7 | A late report replaced an estimate. |
| 2026-07-01 | 847.4 | 843.8 | -3.6 | Reports replaced estimates (July was preliminary in August). |
| Check: current totals agree with Monthly |   |   |   | OK |

**Sheet: Quarterly**

| Quarterly data for the equation, with fitted values and residuals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Estimation sample is 2017Q1 to 2026Q3 (rows 5 to 43, 39 quarters). Columns F to M are the explanatory variables. Columns N and O replace G and H in the downside case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter | Shipping days | Shipments (MMSF) | Shipments per day | ln(shipments per day) | Constant | ln(nondurable output) | ln(durable output) | Trend | Pandemic period | Q2 | Q3 | Q4 | ln(nondurable), downside | ln(durable), downside | Equation, ln |
| 2017Q1 | 64 | 2706.5 | 42.2891 | 3.7445 | 1 | 4.5971 | 4.6052 | 1 | 0 | 0 | 0 | 0 | 4.5971 | 4.6052 | 3.7582 |
| 2017Q2 | 64 | 2812.3 | 43.9422 | 3.7829 | 1 | 4.6022 | 4.6012 | 2 | 0 | 1 | 0 | 0 | 4.6022 | 4.6012 | 3.7784 |
| 2017Q3 | 63 | 2717.8 | 43.1397 | 3.7644 | 1 | 4.6062 | 4.6002 | 3 | 0 | 0 | 1 | 0 | 4.6062 | 4.6002 | 3.7664 |
| 2017Q4 | 62 | 2679.1 | 43.2113 | 3.7661 | 1 | 4.6141 | 4.6141 | 4 | 0 | 0 | 0 | 1 | 4.6141 | 4.6141 | 3.7619 |
| 2018Q1 | 64 | 2780 | 43.4375 | 3.7713 | 1 | 4.6112 | 4.6347 | 5 | 0 | 0 | 0 | 0 | 4.6112 | 4.6347 | 3.7667 |
| 2018Q2 | 64 | 2865.3 | 44.7703 | 3.8015 | 1 | 4.6269 | 4.6386 | 6 | 0 | 1 | 0 | 0 | 4.6269 | 4.6386 | 3.7971 |
| 2018Q3 | 63 | 2756.2 | 43.7492 | 3.7785 | 1 | 4.622 | 4.6425 | 7 | 0 | 0 | 1 | 0 | 4.622 | 4.6425 | 3.7797 |
| 2018Q4 | 63 | 2703.2 | 42.9079 | 3.7591 | 1 | 4.6328 | 4.6425 | 8 | 0 | 0 | 0 | 1 | 4.6328 | 4.6425 | 3.7735 |
| 2019Q1 | 63 | 2752.7 | 43.6937 | 3.7772 | 1 | 4.6269 | 4.6386 | 9 | 0 | 0 | 0 | 0 | 4.6269 | 4.6386 | 3.7696 |
| 2019Q2 | 64 | 2836.3 | 44.3172 | 3.7914 | 1 | 4.622 | 4.6318 | 10 | 0 | 1 | 0 | 0 | 4.622 | 4.6318 | 3.7816 |
| 2019Q3 | 64 | 2799.4 | 43.7406 | 3.7783 | 1 | 4.626 | 4.6289 | 11 | 0 | 0 | 1 | 0 | 4.626 | 4.6289 | 3.769 |
| 2019Q4 | 63 | 2656.7 | 42.1698 | 3.7417 | 1 | 4.6191 | 4.6181 | 12 | 0 | 0 | 0 | 1 | 4.6191 | 4.6181 | 3.7467 |
| 2020Q1 | 64 | 2725.7 | 42.5891 | 3.7516 | 1 | 4.621 | 4.5931 | 13 | 0 | 0 | 0 | 0 | 4.621 | 4.5931 | 3.7431 |
| 2020Q2 | 64 | 2567.1 | 40.1109 | 3.6916 | 1 | 4.5591 | 4.3027 | 14 | 1 | 1 | 0 | 0 | 4.5591 | 4.3027 | 3.6949 |
| 2020Q3 | 64 | 2799.2 | 43.7375 | 3.7782 | 1 | 4.5992 | 4.5433 | 15 | 1 | 0 | 1 | 0 | 4.5992 | 4.5433 | 3.7743 |
| 2020Q4 | 63 | 2781.1 | 44.1444 | 3.7875 | 1 | 4.624 | 4.5941 | 16 | 1 | 0 | 0 | 1 | 4.624 | 4.5941 | 3.7923 |
| 2021Q1 | 63 | 2792.3 | 44.3222 | 3.7915 | 1 | 4.6191 | 4.6072 | 17 | 1 | 0 | 0 | 0 | 4.6191 | 4.6072 | 3.7936 |
| 2021Q2 | 64 | 2949.6 | 46.0875 | 3.8305 | 1 | 4.6376 | 4.622 | 18 | 1 | 1 | 0 | 0 | 4.6376 | 4.622 | 3.8291 |
| 2021Q3 | 64 | 2916.2 | 45.5656 | 3.8192 | 1 | 4.6269 | 4.6279 | 19 | 1 | 0 | 1 | 0 | 4.6269 | 4.6279 | 3.8077 |
| 2021Q4 | 62 | 2775.2 | 44.7613 | 3.8013 | 1 | 4.6405 | 4.6434 | 20 | 1 | 0 | 0 | 1 | 4.6405 | 4.6434 | 3.8079 |
| 2022Q1 | 64 | 2718 | 42.4688 | 3.7488 | 1 | 4.6482 | 4.6578 | 21 | 0 | 0 | 0 | 0 | 4.6482 | 4.6578 | 3.7608 |
| 2022Q2 | 64 | 2814 | 43.9688 | 3.7835 | 1 | 4.6511 | 4.6747 | 22 | 0 | 1 | 0 | 0 | 4.6511 | 4.6747 | 3.7849 |
| 2022Q3 | 64 | 2737.9 | 42.7797 | 3.7561 | 1 | 4.6367 | 4.6719 | 23 | 0 | 0 | 1 | 0 | 4.6367 | 4.6719 | 3.7585 |
| 2022Q4 | 62 | 2605.6 | 42.0258 | 3.7383 | 1 | 4.6299 | 4.6587 | 24 | 0 | 0 | 0 | 1 | 4.6299 | 4.6587 | 3.7355 |
| 2023Q1 | 64 | 2668.8 | 41.7 | 3.7305 | 1 | 4.621 | 4.6625 | 25 | 0 | 0 | 0 | 0 | 4.621 | 4.6625 | 3.7314 |
| 2023Q2 | 64 | 2689.3 | 42.0203 | 3.7382 | 1 | 4.6151 | 4.6549 | 26 | 0 | 1 | 0 | 0 | 4.6151 | 4.6549 | 3.7424 |
| 2023Q3 | 63 | 2621.2 | 41.6063 | 3.7283 | 1 | 4.622 | 4.653 | 27 | 0 | 0 | 1 | 0 | 4.622 | 4.653 | 3.7323 |
| 2023Q4 | 62 | 2530.5 | 40.8145 | 3.709 | 1 | 4.6161 | 4.6444 | 28 | 0 | 0 | 0 | 1 | 4.6161 | 4.6444 | 3.7113 |
| 2024Q1 | 64 | 2625.8 | 41.0281 | 3.7143 | 1 | 4.6141 | 4.6454 | 29 | 0 | 0 | 0 | 0 | 4.6141 | 4.6454 | 3.7116 |
| 2024Q2 | 64 | 2672.9 | 41.7641 | 3.732 | 1 | 4.6328 | 4.6328 | 30 | 0 | 1 | 0 | 0 | 4.6328 | 4.6328 | 3.7399 |
| 2024Q3 | 64 | 2609.1 | 40.7672 | 3.7079 | 1 | 4.6201 | 4.624 | 31 | 0 | 0 | 1 | 0 | 4.6201 | 4.624 | 3.7131 |
| 2024Q4 | 63 | 2563.1 | 40.6841 | 3.7058 | 1 | 4.623 | 4.625 | 32 | 0 | 0 | 0 | 1 | 4.623 | 4.625 | 3.7014 |
| 2025Q1 | 63 | 2589.4 | 41.1016 | 3.716 | 1 | 4.6328 | 4.6376 | 33 | 0 | 0 | 0 | 0 | 4.6328 | 4.6376 | 3.7137 |
| 2025Q2 | 64 | 2658.5 | 41.5391 | 3.7266 | 1 | 4.6318 | 4.6308 | 34 | 0 | 1 | 0 | 0 | 4.6318 | 4.6308 | 3.7286 |
| 2025Q3 | 64 | 2601.5 | 40.6484 | 3.705 | 1 | 4.6279 | 4.6289 | 35 | 0 | 0 | 1 | 0 | 4.6279 | 4.6289 | 3.7104 |
| 2025Q4 | 63 | 2587 | 41.0635 | 3.7151 | 1 | 4.6289 | 4.6161 | 36 | 0 | 0 | 0 | 1 | 4.6289 | 4.6161 | 3.6934 |
| 2026Q1 | 63 | 2519.7 | 39.9952 | 3.6888 | 1 | 4.6201 | 4.6062 | 37 | 0 | 0 | 0 | 0 | 4.6201 | 4.6062 | 3.6857 |
| 2026Q2 | 64 | 2569.4 | 40.1469 | 3.6925 | 1 | 4.6131 | 4.5911 | 38 | 0 | 1 | 0 | 0 | 4.6131 | 4.5911 | 3.6939 |
| 2026Q3 | 64 | 2499.5 | 39.0547 | 3.665 | 1 | 4.6052 | 4.5768 | 39 | 0 | 0 | 1 | 0 | 4.6052 | 4.5768 | 3.6693 |
| 2026Q4 | 63 |   |   |   | 1 | 4.6042 | 4.5737 | 40 | 0 | 0 | 0 | 1 | 4.6012 | 4.5675 | 3.6534 |
| 2027Q1 | 63 |   |   |   | 1 | 4.6062 | 4.5768 | 41 | 0 | 0 | 0 | 0 | 4.5951 | 4.5475 | 3.6573 |
| 2027Q2 | 64 |   |   |   | 1 | 4.6102 | 4.5839 | 42 | 0 | 1 | 0 | 0 | 4.5921 | 4.5347 | 3.6797 |
| 2027Q3 | 64 |   |   |   | 1 | 4.6151 | 4.5921 | 43 | 0 | 0 | 1 | 0 | 4.5941 | 4.539 | 3.6709 |
| 2027Q4 | 62 |   |   |   | 1 | 4.6191 | 4.6002 | 44 | 0 | 0 | 0 | 1 | 4.5981 | 4.5507 | 3.6617 |

… (more columns in the original file)

**Sheet: Equation**

| The estimated equation: ln(shipments per day), 2017Q1 to 2026Q3, ordinary least squares |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same specification as August. Coefficients come from LINEST on the Quarterly sheet. August coefficients come from re-running the August data (sheet August check). |   |   |   |   |   |   |   |   |
| Variable | Coefficient | Standard error | t statistic | August coefficient | Change since August | Change in August std. errors |   |   |
| Constant | -0.9478 | 0.5574 | -1.7004 | -0.9411 | -0.0068 | -0.0117 |   |   |
| Nondurable output | 0.7589 | 0.157 | 4.833 | 0.7599 | -0.0009 | -0.0058 |   |   |
| Durable output | 0.2648 | 0.0462 | 5.7271 | 0.2624 | 0.0024 | 0.0508 |   |   |
| Trend | -0.0025 | 0.0001 | -21.0967 | -0.0025 | -0 | -0.0002 |   |   |
| Pandemic period | 0.0583 | 0.004 | 14.4329 | 0.0581 | 0.0002 | 0.0363 |   |   |
| Q2 | 0.02 | 0.0036 | 5.4811 | 0.0194 | 0.0006 | 0.1511 |   |   |
| Q3 | 0.0077 | 0.0035 | 2.1761 | 0.0082 | -0.0005 | -0.1319 |   |   |
| Q4 | -0.0041 | 0.0037 | -1.1139 | -0.0041 | -0 | -0.0036 |   |   |
| Coefficients in row form (used by the other sheets, order as in Quarterly F to M) |   |   |   |   |   |   |   |   |
|   | Constant | Nondurable output | Durable output | Trend | Pandemic period | Q2 | Q3 | Q4 |
| Coefficient | -0.9478 | 0.7589 | 0.2648 | -0.0025 | 0.0583 | 0.02 | 0.0077 | -0.0041 |
| LINEST output (variables run right to left: Q4 first, constant last) |   |   |   |   |   |   |   |   |
|   | Q4 | Q3 | Q2 | Pandemic period | Trend | Durable output | Nondurable output | Constant |
| Coefficients | -0.0041 | 0.0077 | 0.02 | 0.0583 | -0.0025 | 0.2648 | 0.7589 | -0.9478 |
| Standard errors | 0.0037 | 0.0035 | 0.0036 | 0.004 | 0.0001 | 0.0462 | 0.157 | 0.5574 |
| R-squared \| standard error | 0.9675 | 0.0078 |   |   |   |   |   |   |
| F \| degrees of freedom | 132.042 | 31 |   |   |   |   |   |   |
| Regression SS \| residual SS | 0.0567 | 0.0019 |   |   |   |   |   |   |
| Fit and residual checks |   |   |   |   |   |   |   |   |
| Observations | 39 |   |   |   |   |   |   |   |
| Degrees of freedom | 31 |   |   |   |   |   |   |   |
| R-squared | 0.9675 |   |   |   |   |   |   |   |
| Standard error (ln) | 0.0078 | About 0.8 percent of shipments per day. |   |   |   |   |   |   |
| t value for 80 percent range | 1.3095 | Two-sided 80 percent, so 10 percent in each tail. |   |   |   |   |   |   |
| Durbin-Watson | 1.9861 | Close to 2, so no sign of serial correlation. |   |   |   |   |   |   |
| Largest residual (ln) | 0.0217 | 2025Q4. Shipments ran 2.2 percent above the equation. See Equation tests. |   |   |   |   |   |   |
| as multiple of the standard error | 2.7665 |   |   |   |   |   |   |   |
| Mean residual, last four quarters | 0.0048 | Positive because of 2025Q4. The other three average close to zero. |   |   |   |   |   |   |
| Inverse of X'X (order: constant, nondurable, durable, trend, pandemic, Q2, Q3, Q4) |   |   |   |   |   |   |   |   |
| Constant | 5064.35 | -1395.21 | 297.214 | 0.3376 | 10.8821 | 4.861 | -1.8842 | 4.2149 |
| Nondurable output | -1395.21 | 401.902 | -99.3438 | -0.0942 | -4.0522 | -1.7626 | 0.4748 | -1.1384 |
| Durable output | 297.214 | -99.3438 | 34.851 | 0.0201 | 1.6824 | 0.6874 | -0.0855 | 0.2047 |
| Trend | 0.3376 | -0.0942 | 0.0201 | 0.0002 | 0.0015 | 0 | -0.0006 | -0 |
| Pandemic period | 10.8821 | -4.0522 | 1.6824 | 0.0015 | 0.2658 | 0.0156 | -0.0223 | -0.0164 |
| Q2 | 4.861 | -1.7626 | 0.6874 | 0 | 0.0156 | 0.2161 | 0.1012 | 0.1057 |
| Q3 | -1.8842 | 0.4748 | -0.0855 | -0.0006 | -0.0223 | 0.1012 | 0.2036 | 0.1013 |
| Q4 | 4.2149 | -1.1384 | 0.2047 | -0 | -0.0164 | 0.1057 | 0.1013 | 0.218 |
| Check: standard errors from this matrix agree with LINEST |   |   |   | OK |   |   |   |   |

(1 chart on this sheet)

**Sheet: Forecast**

| Quarterly forecast, baseline and downside, 2026Q4 to 2027Q4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Method as in the method note: October as reported, the equation for November and December, and the equation for every quarter of 2027. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Share of the quarter already in hand: ratio of November-December to whole-quarter shipments per day |   |   |   |   |   |   |   |   |   |   |   |
| Fourth quarter of | Nov + Dec MMSF | Nov + Dec days | Per day, Nov-Dec | Per day, quarter | Ratio |   |   |   |   |   |   |
| 2021 | 1820.7 | 41 | 44.4073 | 44.7613 | 0.9921 |   |   |   |   |   |   |
| 2022 | 1703.1 | 41 | 41.539 | 42.0258 | 0.9884 |   |   |   |   |   |   |
| 2023 | 1616.3 | 40 | 40.4075 | 40.8145 | 0.99 |   |   |   |   |   |   |
| 2024 | 1595 | 40 | 39.875 | 40.6841 | 0.9801 |   |   |   |   |   |   |
| 2025 | 1621.6 | 40 | 40.54 | 41.0635 | 0.9873 |   |   |   |   |   |   |
| Average of five years |   |   |   |   | 0.9876 |   |   |   |   |   |   |
| 2. Forecast |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026Q4 | 2027Q1 | 2027Q2 | 2027Q3 | 2027Q4 |   |   |   |   |   |   |
| Shipping days in the quarter | 63 | 63 | 64 | 64 | 62 |   |   |   |   |   |   |
| October as reported (MMSF) | 862.5 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| Shipping days still to forecast | 41 | 63 | 64 | 64 | 62 |   |   |   |   |   |   |
| Ratio applied | 0.9876 | 1 | 1 | 1 | 1 |   |   |   |   |   |   |
| Baseline: equation, shipments per day | 38.6069 | 38.7579 | 39.635 | 39.2858 | 38.9287 |   |   |   |   |   |   |
| Baseline: forecast part (MMSF) | 1563.22 | 2441.75 | 2536.64 | 2514.29 | 2413.58 |   |   |   |   |   |   |
| Baseline: shipments (MMSF) | 2425.72 | 2441.75 | 2536.64 | 2514.29 | 2413.58 |   |   |   |   |   |   |
| Baseline: shipments per day | 38.5035 | 38.7579 | 39.635 | 39.2858 | 38.9287 |   |   |   |   |   |   |
| Standard error of forecast (ln) | 0.0089 | 0.0088 | 0.0087 | 0.0087 | 0.0088 |   |   |   |   |   |   |
| Lower end of 80% range (MMSF) | 2407.58 | 2413.82 | 2507.8 | 2485.93 | 2385.95 |   |   |   |   |   |   |
| Upper end of 80% range (MMSF) | 2444.08 | 2470 | 2565.81 | 2542.98 | 2441.52 |   |   |   |   |   |   |
| Downside: equation, shipments per day | 38.4556 | 38.1379 | 38.589 | 38.1249 | 37.8168 |   |   |   |   |   |   |
| Downside: forecast part (MMSF) | 1557.1 | 2402.69 | 2469.7 | 2439.99 | 2344.64 |   |   |   |   |   |   |
| Downside: shipments (MMSF) | 2419.6 | 2402.69 | 2469.7 | 2439.99 | 2344.64 |   |   |   |   |   |   |
| Downside: shipments per day | 38.4063 | 38.1379 | 38.589 | 38.1249 | 37.8168 |   |   |   |   |   |   |
| 3. Years |   |   |   |   |   |   |   |   |   |   |   |
|   | 2024 | 2025 | 2026 | 2027 |   |   |   |   |   |   |   |
| Shipments, baseline (MMSF) | 10470.9 | 10436.4 | 10014.3 | 9906.26 |   |   |   |   |   |   |   |
| Shipping days | 255 | 254 | 254 | 253 |   |   |   |   |   |   |   |
| Shipments per day | 41.0624 | 41.0882 | 39.4265 | 39.1552 |   |   |   |   |   |   |   |
| Half-width of 80% range (MMSF) |   |   | 18.2501 | 65.2871 |   |   |   |   |   |   |   |
| Lower end (MMSF) |   |   | 9996.07 | 9840.98 |   |   |   |   |   |   |   |
| Upper end (MMSF) |   |   | 10032.6 | 9971.55 |   |   |   |   |   |   |   |
| Shipments, downside (MMSF) |   |   | 10008.2 | 9657.02 |   |   |   |   |   |   |   |
| Downside, change from year ago |   |   | -0.041 | -0.0351 |   |   |   |   |   |   |   |
| Baseline, change from year ago |   | -0.0033 | -0.0404 | -0.0108 |   |   |   |   |   |   |   |
| Baseline per day, change from year ago |   | 0.0006 | -0.0404 | -0.0069 |   |   |   |   |   |   |   |
| 4. Covariance of the quarterly forecasts (ln). The year range comes from here. Adding the quarterly ranges would make it too wide. |   |   |   |   |   |   | Coefficient part only |   |   |   |   |
|   | 2026Q4 | 2027Q1 | 2027Q2 | 2027Q3 | 2027Q4 |   |   |   |   |   |   |
| 2026Q4 | 0.0001 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 2027Q1 | 0 | 0.0001 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 2027Q2 | 0 | 0 | 0.0001 | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 2027Q3 | 0 | 0 | 0 | 0.0001 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 2027Q4 | 0 | 0 | 0 | 0 | 0.0001 |   | 0 | 0 | 0 | 0 | 0 |
| Same, in MMSF squared (each entry times the two forecast parts) |   |   |   |   |   |   |   |   |   |   |   |
| 2026Q4 | 194.243 | 38.8411 | 37.3774 | 31.4734 | 60.544 |   |   |   |   |   |   |
| 2027Q1 | 38.8411 | 460.275 | 54.4249 | 49.5091 | 53.524 |   |   |   |   |   |   |
| 2027Q2 | 37.3774 | 54.4249 | 490.526 | 46.2932 | 51.2563 |   |   |   |   |   |   |
| 2027Q3 | 31.4734 | 49.5091 | 46.2932 | 474.616 | 50.0871 |   |   |   |   |   |   |
| 2027Q4 | 60.544 | 53.524 | 51.2563 | 50.0871 | 450.206 |   |   |   |   |   |   |
| 5. When the fall ends: shipments per day with the seasonal terms taken out |   |   |   |   |   |   |   |   |   |   |   |
|   | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | 2027Q1 | 2027Q2 | 2027Q3 | 2027Q4 |   |   |
| Baseline per day, as published | 41.0635 | 39.9952 | 40.1469 | 39.0547 | 38.5035 | 38.7579 | 39.635 | 39.2858 | 38.9287 |   |   |
| Baseline per day, seasonally adjusted | 41.2311 | 39.9952 | 39.3536 | 38.7555 | 38.6607 | 38.7579 | 38.8519 | 38.9848 | 39.0876 |   |   |
| change from previous quarter |   | -0.03 | -0.016 | -0.0152 | -0.0024 | 0.0025 | 0.0024 | 0.0034 | 0.0026 |   |   |
| change per day from a year earlier | 0.0093 | -0.0269 | -0.0335 | -0.0392 | -0.0623 | -0.0309 | -0.0127 | 0.0059 | 0.011 |   |   |
| Downside per day, as published | 41.0635 | 39.9952 | 40.1469 | 39.0547 | 38.4063 | 38.1379 | 38.589 | 38.1249 | 37.8168 |   |   |
| Downside per day, seasonally adjusted | 41.2311 | 39.9952 | 39.3536 | 38.7555 | 38.5631 | 38.1379 | 37.8265 | 37.8328 | 37.9712 |   |   |

… (11 more rows in the original file)

**Sheet: August check**

| The August outlook: reproduced, scored against the third quarter, and compared with the new forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| August data = this workbook with May and June 2026 as first published, the sample ending in 2026Q2, and the Scioto July baseline (Table 2 of the October release). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Does the re-run match what was published? | OK | Published and re-run figures agree to rounding. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. August equation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | LINEST output, Q4 first and constant last |   |   |   |   |   |   |   |
| Variable | Coefficient | Standard error | As published |   |   |   |   |   |   |   |   |   |   |   |
| Constant | -0.9411 | 0.5784 |   |   |   |   | -0.0041 | 0.0082 | 0.0194 | 0.0581 | -0.0025 | 0.2624 | 0.7599 | -0.9411 |
| Nondurable output | 0.7599 | 0.1618 | 0.76 |   |   |   | 0.0037 | 0.0037 | 0.0037 | 0.0041 | 0.0001 | 0.0472 | 0.1618 | 0.5784 |
| Durable output | 0.2624 | 0.0472 | 0.26 |   |   |   | 0.9628 | 0.008 |   |   |   |   |   |   |
| Trend | -0.0025 | 0.0001 | -0.0025 |   |   |   | 111.049 | 30 |   |   |   |   |   |   |
| Pandemic period | 0.0581 | 0.0041 |   |   |   |   | 0.0497 | 0.0019 |   |   |   |   |   |   |
| Q2 | 0.0194 | 0.0037 |   |   |   |   |   |   |   |   |   |   |   |   |
| Q3 | 0.0082 | 0.0037 |   |   |   |   |   |   |   |   |   |   |   |   |
| Q4 | -0.0041 | 0.0037 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. August forecast for the third quarter of 2026 |   |   |   |   | 4. August forecast, quarter by quarter |   |   |   |   |   |   |   |   |   |
| July, as reported in August | 847.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shipping days, August and September | 42 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ratio of Aug-Sep to whole quarter, 2021 to 2025 | 1.0091 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Equation, shipments per day | 39.9508 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August and September forecast (MMSF) | 1693.24 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. The third-quarter miss (MMSF) |   |   |   |   | Period | August, re-run (MMSF) | August, published (MMSF) | Re-run per day | Published per day | Published 80% range, low | Difference (MMSF) | Published 80% range, high | Published downside |   |
| August forecast | 2540.64 |   |   |   | 2026Q1 | 2519.7 | 2520 | 39.9952 | 40 |   | 0.3 |   |   |   |
| Shipped | 2499.5 |   |   |   | 2026Q2 | 2564.4 | 2564 | 40.0688 | 40.07 |   | 0.4 |   |   |   |
| Miss | -41.1414 |   |   |   | 2026Q3 | 2540.64 | 2541 | 39.6975 | 39.7 | 2521 | 0.3586 | 2560 | 2526 |   |
| percent of forecast | -0.0162 |   |   |   | 2026Q4 | 2489.54 | 2490 | 39.5165 | 39.52 | 2461 | 0.4591 | 2518 | 2456 |   |
| Output assumptions, August and September | -29.7984 |   |   |   | 2027Q1 | 2502.91 | 2503 | 39.7287 | 39.73 | 2474 | 0.092 | 2532 | 2441 |   |
| nondurable output lower than assumed | -17.7942 |   |   |   | 2027Q2 | 2595.08 | 2595 | 40.5481 | 40.55 | 2565 | 0.0797 | 2625 | 2511 |   |
| durable output lower than assumed | -12.0042 |   |   |   | 2027Q3 | 2568.72 | 2569 | 40.1363 | 40.14 | 2539 | 0.2751 | 2599 | 2482 |   |
| Revision to July shipments | -3.6 |   |   |   | 2027Q4 | 2458.18 | 2458 | 39.6481 | 39.65 | 2429 | 0.1816 | 2487 | 2381 |   |
| Equation (what is left) | -7.743 |   |   |   | 2026 | 10114.3 | 10114 | 39.82 | 39.82 | 10078 | 0.2823 | 10151 | 10066 |   |
| Check: parts add to the miss | OK |   |   |   | 2027 | 10124.9 | 10125 | 40.0193 | 40.02 | 10058 | 0.1059 | 10192 | 9815 |   |
| Share of miss from output assumptions | 0.7243 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third-quarter output is still a Scioto estimate. The split will shift a little if it is revised in January. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. Why the forecast has changed since August (MMSF) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026Q4 | 2027Q1 | 2027Q2 | 2027Q3 | 2027Q4 | 2027 |   |   |   |   |   |   |   |   |
| August forecast | 2489.54 | 2502.91 | 2595.08 | 2568.72 | 2458.18 | 10124.9 |   |   |   |   |   |   |   |   |
| Nondurable output assumptions | -33.5541 | -35.5076 | -34.7709 | -30.4967 | -25.4805 | -126.256 |   |   |   |   |   |   |   |   |
| Durable output assumptions | -23.3998 | -25.3429 | -24.8055 | -22.4604 | -18.8911 | -91.5 |   |   |   |   |   |   |   |   |
| Re-estimated equation and October as reported | -6.8641 | -0.3082 | 1.1379 | -1.4736 | -0.2315 | -0.8754 |   |   |   |   |   |   |   |   |
| November forecast | 2425.72 | 2441.75 | 2536.64 | 2514.29 | 2413.58 | 9906.26 |   |   |   |   |   |   |   |   |
| Change since August | -63.818 | -61.1588 | -58.4385 | -54.4308 | -44.6032 | -218.631 |   |   |   |   |   |   |   |   |
| percent | -0.0256 | -0.0244 | -0.0225 | -0.0212 | -0.0181 | -0.0216 |   |   |   |   |   |   |   |   |
| Share of 2027 change from output assumptions |   |   |   |   |   | 0.996 |   |   |   |   |   |   |   |   |
| Scioto July baseline, as used in August (2017 = 100) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | 2027Q1 | 2027Q2 | 2027Q3 | 2027Q4 |   |   |   |   |   |   |
| Nondurable, July | 101.5 | 101 | 101.4 | 101.7 | 102 | 102.3 | 102.6 | 102.8 |   |   |   |   |   |   |
| Durable, July | 100.1 | 99.2 | 99.9 | 100.5 | 101.1 | 101.6 | 102.1 | 102.5 |   |   |   |   |   |   |
| Source: Table 2 of the October release (2026Q2 on) and Table 2 of the August outlook (2026Q1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. August data set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter | Shipments per day | ln(shipments per day) | Shipments (MMSF) | ln(nondurable output) | ln(durable output) | Trend | Pandemic period | Q2 | Q3 | Q4 |   |   | Equation, per day |   |
| 2017Q1 | 42.2891 | 3.7445 | 2706.5 | 4.5971 | 4.6052 | 1 | 0 | 0 | 0 | 0 |   |   | 42.8744 |   |
| 2017Q2 | 43.9422 | 3.7829 | 2812.3 | 4.6022 | 4.6012 | 2 | 0 | 1 | 0 | 0 |   |   | 43.7255 |   |
| 2017Q3 | 43.1397 | 3.7644 | 2717.8 | 4.6062 | 4.6002 | 3 | 0 | 0 | 1 | 0 |   |   | 43.2497 |   |
| 2017Q4 | 43.2113 | 3.7661 | 2679.1 | 4.6141 | 4.6141 | 4 | 0 | 0 | 0 | 1 |   |   | 43.0327 |   |
| 2018Q1 | 43.4375 | 3.7713 | 2780 | 4.6112 | 4.6347 | 5 | 0 | 0 | 0 | 0 |   |   | 43.2354 |   |
| 2018Q2 | 44.7703 | 3.8015 | 2865.3 | 4.6269 | 4.6386 | 6 | 0 | 1 | 0 | 0 |   |   | 44.5475 |   |
| 2018Q3 | 43.7492 | 3.7785 | 2756.2 | 4.622 | 4.6425 | 7 | 0 | 0 | 1 | 0 |   |   | 43.8214 |   |
| 2018Q4 | 42.9079 | 3.7591 | 2703.2 | 4.6328 | 4.6425 | 8 | 0 | 0 | 0 | 1 |   |   | 43.5344 |   |
| 2019Q1 | 43.6937 | 3.7772 | 2752.7 | 4.6269 | 4.6386 | 9 | 0 | 0 | 0 | 0 |   |   | 43.3646 |   |
| 2019Q2 | 44.3172 | 3.7914 | 2836.3 | 4.622 | 4.6318 | 10 | 0 | 1 | 0 | 0 |   |   | 43.8609 |   |

… (34 more rows in the original file)

**Sheet: End use**

| Why shipments have fallen: end uses, output and box design |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. January through October, 2025 and 2026 |   |   |   |   |   |   |   |   |   |   |
| End use | Jan-Oct 2025 (MMSF) | Jan-Oct 2026 (MMSF) | Change (MMSF) | Change | Per day 2025 | Per day 2026 | Change per day | Points of the change per day | Share of the drop per day | Share of 2025 shipments |
| Food &amp; beverage | 3515.8 | 3406.8 | -109 | -0.031 | 16.429 | 15.9944 | -0.0265 | -1.0551 | 0.287 | 0.3989 |
| Other nondurables | 1515.1 | 1436.4 | -78.7 | -0.0519 | 7.0799 | 6.7437 | -0.0475 | -0.8163 | 0.2221 | 0.1719 |
| Durable goods | 1890.8 | 1731.9 | -158.9 | -0.084 | 8.8355 | 8.131 | -0.0797 | -1.7104 | 0.4653 | 0.2145 |
| Retail &amp; e-commerce | 1340.2 | 1337.7 | -2.5 | -0.0019 | 6.2626 | 6.2803 | 0.0028 | 0.0429 | -0.0117 | 0.152 |
| All other | 552.9 | 538.3 | -14.6 | -0.0264 | 2.5836 | 2.5272 | -0.0218 | -0.137 | 0.0373 | 0.0627 |
| Total | 8814.8 | 8451.1 | -363.7 | -0.0413 | 41.1907 | 39.6765 | -0.0368 | -3.6759 | 1 | 1 |
| Shipping days | 214 | 213 | -1 |   |   |   |   |   |   |   |
| October 2026 is preliminary. Two plants were estimated. |   |   |   |   |   |   |   |   |   |   |
| 2. Shipments per day, change from a year earlier |   |   |   |   |   |   |   |   |   |   |
| End use | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 | Oct 2026 |   |   |   |   |   |
| Food &amp; beverage | 0.019 | -0.0244 | -0.0199 | -0.0244 | -0.0571 |   |   |   |   |   |
| Other nondurables | -0.0048 | -0.0277 | -0.0362 | -0.0663 | -0.0839 |   |   |   |   |   |
| Durable goods | -0.0103 | -0.0614 | -0.0905 | -0.0836 | -0.0907 |   |   |   |   |   |
| Retail &amp; e-commerce | 0.0406 | 0.0073 | 0.0055 | 0.0116 | -0.0329 |   |   |   |   |   |
| All other | -0.0265 | -0.0012 | -0.009 | -0.0345 | -0.0795 |   |   |   |   |   |
| Total | 0.0093 | -0.0269 | -0.0335 | -0.0392 | -0.066 |   |   |   |   |   |
| 3. What the equation says: change per day from a year earlier, in points |   |   |   |   |   |   |   |   |   |   |
|   | 2026Q1 | 2026Q2 | 2026Q3 | Average |   |   |   |   |   |   |
| Nondurable output | -0.9659 | -1.4172 | -1.7258 | -1.3696 |   |   |   |   |   |   |
| Durable output | -0.8334 | -1.0532 | -1.3802 | -1.0889 |   |   |   |   |   |   |
| Trend: lighter, better-fitted boxes | -1.0022 | -1.0022 | -1.0022 | -1.0022 |   |   |   |   |   |   |
| Not explained | 0.0729 | 0.0637 | 0.1085 | 0.0817 |   |   |   |   |   |   |
| Total change (log points) | -2.7286 | -3.409 | -3.9997 | -3.3791 |   |   |   |   |   |   |
| Total change (percent) | -2.6917 | -3.3515 | -3.9208 | -3.3214 |   |   |   |   |   |   |
| The two splits answer different questions. Section 1 sorts boxes by the customer that bought them. Section 3 sorts the fall by cause, and the trend runs through every end use. |   |   |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Equation tests)

## Outlook\_2026-11\_November.docx

[Open the file](output/Outlook_2026-11_November.docx) · Word document, 128 KB

November 2026 \| Ohio Valley Independent Box Makers Association, Cincinnati

**We expect members to ship 10.01 billion square feet of boxes in 2026, 4.0 percent less than in 2025, and 9.91 billion in 2027, another 1.1 percent less.** In August we expected a decline of 3.1 percent this year and no change in 2027. Factory output has fallen further than we assumed and is now expected to recover later. Shipments per day should stop falling around the turn of the year, but they stay below year-earlier levels until the third quarter of 2027.

#### What happened so far this year

Shipments from January through October were 8,451 MMSF, 4.1 percent below the same months of 2025. With one fewer shipping day, the fall per day was 3.7 percent. Boxes for durable goods fell 8.0 percent and account for 1.7 points of that, as appliance and auto-parts plants cut output to work down stocks. Food and beverage took off 1.1 points and other nondurables 0.8. Retail and e-commerce held level (Table 3).

Our August outlook put the third quarter at 2,541 MMSF. It came in at 2,500, or 1.6 percent lower. That was below both our 80 percent range and our downside case. About 30 of the 41 MMSF came from factory output, which fell when we had assumed a small rise. The equation itself missed by about 8, and a revision to July was the rest.

#### The forecast

October was 862.5 MMSF. With November and December forecast at 1,563 together, the fourth quarter comes to 2,426, 6.2 percent below a year earlier. About 2 points of that is because the fourth quarter of 2025 was unusually strong. Allowing for the season, shipments per day reach their low this quarter and then rise by about 0.3 percent a quarter. They pass the year-earlier rate in the third quarter of 2027, not the second as we said in August.

Table 1. Box shipments, actual and forecast

| **Period**        | **Shipments (MMSF)** | **Change from year ago** | **Shipping days** | **Shipments per day** | **Change from year ago** | **80% range (MMSF)** | **Downside case (MMSF)** |
|-------------------|----------------------|--------------------------|-------------------|-----------------------|--------------------------|----------------------|--------------------------|
| 2026 Q1 (actual)  | 2,520                | −2.7%                    | 63                | 40.00                 | −2.7%                    |                      |                          |
| 2026 Q2 (actual)  | 2,569                | −3.4%                    | 64                | 40.15                 | −3.4%                    |                      |                          |
| 2026 Q3 (actual)  | 2,500                | −3.9%                    | 64                | 39.05                 | −3.9%                    |                      |                          |
| 2026 Q4           | 2,426                | −6.2%                    | 63                | 38.50                 | −6.2%                    | 2,408 to 2,444       | 2,420                    |
| 2027 Q1           | 2,442                | −3.1%                    | 63                | 38.76                 | −3.1%                    | 2,414 to 2,470       | 2,403                    |
| 2027 Q2           | 2,537                | −1.3%                    | 64                | 39.64                 | −1.3%                    | 2,508 to 2,566       | 2,470                    |
| 2027 Q3           | 2,514                | +0.6%                    | 64                | 39.29                 | +0.6%                    | 2,486 to 2,543       | 2,440                    |
| 2027 Q4           | 2,414                | −0.5%                    | 62                | 38.93                 | +1.1%                    | 2,386 to 2,442       | 2,345                    |
| **2025 (actual)** | **10,436**           | **−0.3%**                | **254**           | **41.09**             | **+0.1%**                |                      |                          |
| **2026**          | **10,014**           | **−4.0%**                | **254**           | **39.43**             | **−4.0%**                | **9,996 to 10,033**  | **10,008**               |
| **2027**          | **9,906**            | **−1.1%**                | **253**           | **39.16**             | **−0.7%**                | **9,841 to 9,972**   | **9,657**                |

MMSF is million square feet. Not seasonally adjusted. October 2026 is preliminary. Figures may not add because of rounding. The range covers error in the equation only, not the chance that factory output differs from the assumptions in Table 2.

Figure 1. Box shipments per shipping day by quarter (MMSF)

(picture: Line chart of box shipments per shipping day by quarter, 2021 to 2027. Actual shipments fall from about 46 MMSF in 2021 to 39 in the third quarter of 2026. The forecast dips to 38.5 in the fourth quarter of 2026 and is about 39 in 2027, below the August forecast and above the downside case.)

#### What drives it

The forecast comes from an equation that relates shipments per day to nondurable and durable goods output in the Ohio Valley, with a trend for lighter and better-fitted boxes. A 1 percent rise in nondurable output raises shipments by 0.76 percent, and a 1 percent rise in durable output by 0.26 percent. The trend takes off 0.25 percent a quarter, or about 1 percent a year. The output figures are the October baseline from Scioto Macro Advisors. Re-estimated with third-quarter data, the equation still holds up, and the method has not changed since August.

Factory output explains most of this year’s fall. In the first three quarters, shipments per day averaged 3.3 percent below a year earlier. Lower nondurable output took off about 1.4 points and lower durable output 1.1. The trend took off 1.0, as it does every year, and a small remainder worked the other way. On the nondurable side, Scioto reports that grocers bought closer to need and beverage producers ran fewer summer promotions.

The forecast for 2027 is 219 MMSF, or 2.2 percent, lower than in August. Lower assumptions for nondurable output account for 126 of that and for durable output 92. Scioto had expected factories to finish working down stocks by midsummer and now assumes the first quarter of 2027. Both indexes reach their low this quarter.

Table 2. Output assumptions, October 2026 baseline (2017 = 100)

| **Index**        | **2026 Q1** | **2026 Q2** | **2026 Q3** | **2026 Q4** | **2027 Q1** | **2027 Q2** | **2027 Q3** | **2027 Q4** |
|------------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| Nondurable goods | 101.5       | 100.8       | 100.0       | 99.9        | 100.1       | 100.5       | 101.0       | 101.4       |
| August outlook   | 101.5       | 101.0       | 101.4       | 101.7       | 102.0       | 102.3       | 102.6       | 102.8       |
| Downside case    | 101.5       | 100.8       | 100.0       | 99.6        | 99.0        | 98.7        | 98.9        | 99.3        |
| Durable goods    | 100.1       | 98.6        | 97.2        | 96.9        | 97.2        | 97.9        | 98.7        | 99.5        |
| August outlook   | 100.1       | 99.2        | 99.9        | 100.5       | 101.1       | 101.6       | 102.1       | 102.5       |
| Downside case    | 100.1       | 98.6        | 97.2        | 96.3        | 94.4        | 93.2        | 93.6        | 94.7        |

Table 3. Shipments per day by end use, January through October (MMSF)

| **End use**           | **2025**  | **2026**  | **Change** | **Points of the total** |
|-----------------------|-----------|-----------|------------|-------------------------|
| Food and beverage     | 16.43     | 15.99     | −2.6%      | −1.1                    |
| Other nondurables     | 7.08      | 6.74      | −4.7%      | −0.8                    |
| Durable goods         | 8.84      | 8.13      | −8.0%      | −1.7                    |
| Retail and e-commerce | 6.26      | 6.28      | +0.3%      | 0.0                     |
| All other             | 2.58      | 2.53      | −2.2%      | −0.1                    |
| **Total**             | **41.19** | **39.68** | **−3.7%**  | **−3.7**                |

#### What could change it

The main risk is factory output. In the Scioto downside case, consumer goods spending falls for three quarters and durable goods output keeps falling through the second quarter of 2027. Shipments would then be 10,008 MMSF this year and 9,657 in 2027, a further decline of 3.5 percent. Shipments per day would not reach their low until the middle of 2027 and would still be below year-earlier levels in the fourth quarter. Scioto puts the chance of an outcome this weak or weaker at about one in four.

The ranges in Table 1 assume that the output figures are right, and the third quarter showed how much that matters. Scioto’s third-quarter figures are still estimates and will be revised in January. Separately, shipments in the fourth quarter of 2025 ran 2.2 percent above the equation, its largest miss. We kept that quarter in the data. Leaving it out would lower the 2027 forecast by 0.3 percent.

A faster move to right-sized parcels would also lower the forecast. An early recovery in appliance and auto-parts production would raise it.

Equation: ordinary least squares on the log of quarterly shipments per day, 2017 Q1 to 2026 Q3, 39 observations. R-squared 0.97, standard error 0.8 percent. Prepared by Minh Wheeler, Economist. The next outlook is due in February 2027.
