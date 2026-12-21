# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LR-2026-03\_Review\_Workbook.xlsx

[Open the file](output/LR-2026-03_Review_Workbook.xlsx) · Excel workbook, 2.0 MB

**Sheet: Guide**

| LR-2026-03 methods review: supporting calculations |   |
|---|---|
| Residential (Rate RS) demand at the hour of system peak, calendar 2025. Read with the memorandum to Mr. Willis. |   |
| Start here | Sheet "Memo trace" lists the numbers in the memorandum. Calculated numbers link to their cells; figures quoted from the papers follow, with the paper and section. All results are live formulas back to the source data held in this file. |
| Colours | Blue figures are copied from the source papers. Black figures are calculated. Yellow cells are results used in the memorandum. Red tabs: results. Green: workings. Grey: source data and checks. |
| Estimate | The figures I support, their standard errors, and the steps from ±2.0% to ±13.7%. |
| Steps | The four corrections applied one at a time to the report's method. |
| Report | The report's Tables 2 and 3 repeated from its own program, to the printed decimal. |
| Clock | Substation telemetry against meter readings: evidence for the one-hour difference. |
| Harris proposal | Error split between and within substations; effect of 140 more accounts at the same fourteen. |
| New sample | Expected precision of 1,500 accounts drawn at random across the class. |
| Sensitivity | Other error formulas, leaving out each substation, accounts passed over, and a check of peak-day against register energy. |
| Overstatement | Error of the 20 MW difference between the report and the supported figure, with its 90% range. |
| Dates | Retention and turnaround dates, with wording for the hold, the billing list, the extract and the meter comparison. |
| Checks | Agreement with a separate calculation, and with the report. |
| Cells, Readings, Residuals | Weights; the reading used for each site and month; its residual. |
| Params, Frame, Log, Sites, Intervals | The source data, unchanged, with lookups and weights beside them. |
| Method | 1. Hour: local meter hour = Eastern hour less one in Central-time counties.   2. Use every reading except status M.   3. Weight = accounts in the substation-stratum ÷ chance the substation was selected ÷ usable sites in that cell.   4. Demand = (Σ weight × kW ÷ Σ weight × kWh) × class energy.   5. … |
| Assumptions | Time zones are those of the counties under 49 CFR Part 71; the papers do not state them. The January telemetry confirms them directly for the sample; the July telemetry, read alone, would not show the shift, so the evening-peak corrections (May to October) rest on the county time zones and … |

**Sheet: Memo trace**

| Where each number in the memorandum comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| Calculated numbers first: column C is a live link to the calculation, and column E goes to the cell. Figures quoted from the papers follow from row 116, with the paper and section in column F. |   |   |   |   |   |
| Memo section | Number | Value | Unit | Calculated at | Source files |
| 1 | 12-CP average in the report | 410.638 | MW | Report!N25 | LR-2026-03 Table 3; peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv |
| 1 | 12-CP average supported | 390.693 | MW | Estimate!N10 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 1 | Difference | -19.9448 | MW | Steps!N10 | as above |
| 1 | Difference in residential cost | -5.982 | \$ million/yr | Steps!O10 | Thibodeaux 7 July; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 1, 2 table | Amount the report is too high: lower limit, 90% | 4.2945 | MW | Overstatement!N11 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 1, 2 table | Amount the report is too high: upper limit, 90% | 35.5951 | MW | Overstatement!N12 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 1, 2 table | lower limit in dollars | 1.2881 | \$ million/yr | Overstatement!O11 | Thibodeaux 7 July |
| 1, 2 table | upper limit in dollars | 10.676 | \$ million/yr | Overstatement!O12 | Thibodeaux 7 July |
| 1 | Precision of the average in the report | 2.0457 | ± % | Report!N34 | LR-2026-03 Table 3 |
| 1 | Precision of the average supported | 13.6997 | ± % | Estimate!N13 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 1 | Margin supported | 53.5237 | ± MW | Estimate!N12 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 1 | Margin in dollars | 16.0533 | ± \$ million/yr | Estimate!N12\*Params!B25 | Thibodeaux 7 July |
| 2 table | Margin claimed by the report | 8.4003 | ± MW | Report!N42 | LR-2026-03 Table 3 |
| 2 table | Margin claimed, in dollars | 2.5195 | ± \$ million/yr | Report!N42\*Params!B25 |   |
| 2 table | Clock correction | -16.4684 | MW | Steps!Q6 | peak\_day\_intervals\_2025.csv; substation\_frame\_2023.xlsx (county) |
| 2 table | in dollars | -4.9394 | \$ million/yr | Steps!R6 |   |
| 2 table | January | -48.7736 | MW | Steps!S6 |   |
| 2 table | July | -6.6859 | MW | Steps!T6 |   |
| 2 table | Genuine zeros kept | -1.9534 | MW | Steps!Q7 | peak\_day\_intervals\_2025.csv; AMI-DOC-017 s.2 |
| 2 table | in dollars | -0.5859 | \$ million/yr | Steps!R7 |   |
| 2 table | Strata as drawn | -0.9154 | MW | Steps!Q8 | site\_selection\_log.xlsx |
| 2 table | Substation weights | -0.6076 | MW | Steps!Q9 | substation\_frame\_2023.xlsx |
| 2 table | Strata and weights together | -1.523 | MW | Steps!Q8+Steps!Q9 |   |
| 2 table | in dollars | -0.4568 | \$ million/yr | Steps!R8+Steps!R9 |   |
| 2 (1) | Precision once repeated households are allowed for | 5.2131 | ± % | Estimate!D38 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 2 (1) | Equivalent independent accounts | 45.6472 | accounts | Estimate!B42 | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx; substation\_frame\_2023.xlsx; system\_peaks\_and\_class\_sales\_2025.xlsx |
| 2 (1) | January kW per 1,000 kWh, Greensburg (lowest) | 1.4473 | kW | MIN(Sensitivity!B68:B81) | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv |
| 2 (1) | January kW per 1,000 kWh, Bronston (highest) | 4.635 | kW | MAX(Sensitivity!B68:B81) | peak\_day\_intervals\_2025.csv; site\_monthly\_kwh\_2025.csv |
| 2 (1) | Other formulas, lowest | 9.6571 | ± % | MIN(Sensitivity!N6:N8) |   |
| 2 (1) | Other formulas, highest | 12.6988 | ± % | MAX(Sensitivity!N6:N8) |   |
| 2 (1) | Months within ±10% under the most favorable formula | 7 | months | COUNTIF(Sensitivity!B8:M8,"&lt;10") |   |
| 2 (2) | Accounts at Central-time substations | 99 | accounts | Report!B55 | substation\_frame\_2023.xlsx |
| 2 (2) | Jan match, Central group, hour as stamped | 0.8474 | correlation | Clock!AD39 | system\_peaks\_and\_class\_sales\_2025.xlsx (telemetry); peak\_day\_intervals\_2025.csv |
| 2 (2) | Jan match, Central group, shifted one hour | 0.954 | correlation | Clock!AE39 |   |
| 2 (2) | Jul match, Central group, hour as stamped (its best) | 0.9785 | correlation | Clock!AD77 | system\_peaks\_and\_class\_sales\_2025.xlsx (telemetry); peak\_day\_intervals\_2025.csv |
| 2 (2) | Jul match, Central group, shifted one hour | 0.9626 | correlation | Clock!AE77 |   |
| 2 (2) | Jul match, Eastern group, hour as stamped | 0.9604 | correlation | Clock!AD78 |   |
| 2 (2) | Jul match, Eastern group, shifted back one hour (its best) | 0.9701 | correlation | Clock!AF78 |   |
| 2 (2) | Clock correction: part from the evening-peak months, May to October | -3.3128 | MW | (SUM(Steps!F6:K6)-SUM(Steps!F5:K5))/12 | Six months' change at step 1, divided by 12; part of the -16.5 MW |
| 2 (3) | Genuine zeros dropped by the report | 153 | readings | Report!B50 | peak\_day\_intervals\_2025.csv |
| 2 (3) | Readings actually missing | 31 | readings | Report!B51 | peak\_day\_intervals\_2025.csv |
| 2 (4) | Accounts moved to another stratum | 66 | accounts | Report!B49 | site\_monthly\_kwh\_2025.csv; site\_selection\_log.xlsx |
| 2 (5) | Accounts drawn | 355 | accounts | Log!Q10 | site\_selection\_log.xlsx |
| 2 (5) | Seasonal passed over | 18 | accounts | Log!Q9 | site\_selection\_log.xlsx |
| 2 (5) | share of accounts | 2.9873 | % | Log!S9 | site\_selection\_log.xlsx; substation\_frame\_2023.xlsx |
| 2 (5) | share of energy | 0.8611 | % | Sensitivity!B32 | site\_selection\_log.xlsx; substation\_frame\_2023.xlsx |
| 2 (5) | limit of effect | 3.3643 | ± MW | Sensitivity!B34 |   |
| 2 (5) | Others passed over | 57 | accounts | Log!Q11 | site\_selection\_log.xlsx |
| 2 (5) | share of accounts | 14.0375 | % | Log!S11 |   |
| 2 (5) | share of energy | 13.0064 | % | Log!T11 |   |
| 2 (5) | effect per 10% difference | 5.0815 | ± MW | Sensitivity!B36 |   |
| 2 (5) | Growth in accounts since July 2023 | 3.7245 | % | Sensitivity!B37 | system\_peaks\_and\_class\_sales\_2025.xlsx; substation\_frame\_2023.xlsx |
| 2 (6) | Average use, report method | 1207.51 | kWh/month | Report!B45 | site\_monthly\_kwh\_2025.csv |
| 2 (6) | Average use, design weights | 1149.93 | kWh/month | Report!B47 | site\_monthly\_kwh\_2025.csv |
| 2 (6) | Average use, class | 1221.97 | kWh/month | Report!B48 | system\_peaks\_and\_class\_sales\_2025.xlsx |
| 3 table | Jan demand supported | 582.936 | MW | Estimate!B10 | Same column of Estimate: margin MW row 12, margin % row 13, limits rows 14 and 15. Report figure: Report!B25 |
| 3 table | Feb demand supported | 532.204 | MW | Estimate!C10 | Same column of Estimate: margin MW row 12, margin % row 13, limits rows 14 and 15. Report figure: Report!C25 |

… (87 more rows in the original file)

**Sheet: Estimate**

| Supported estimate: design weights, correct hour, zeros kept; error measured between substations |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Demand = R × class energy. Standard error from the 14 substation totals of z, which carries the month-to-month correlation into the average. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |
| Σ w·kW | 545072 | 485187 | 356963 | 261194 | 244491 | 329137 | 383112 | 358630 | 311571 | 221133 | 331937 | 428249 |   |
| Σ w·kWh | 204,916,082.97 | 174,858,393.92 | 138,267,932.61 | 103,890,059.08 | 103,443,930.10 | 131,869,160.89 | 155,568,212.12 | 152,036,857.12 | 118,298,000.69 | 98,924,457.63 | 118,693,571.52 | 169,377,720.00 |   |
| Ratio R, kW per kWh | 0.0027 | 0.0028 | 0.0026 | 0.0025 | 0.0024 | 0.0025 | 0.0025 | 0.0024 | 0.0026 | 0.0022 | 0.0028 | 0.0025 |   |
| Class energy, kWh | 219151000 | 191803000 | 150081000 | 115676000 | 117091000 | 147807000 | 176150000 | 169124000 | 132423000 | 110207000 | 128778000 | 182422000 |   |
| Demand, MW | 582.936 | 532.204 | 387.461 | 290.825 | 276.746 | 368.917 | 433.798 | 398.935 | 348.773 | 246.354 | 360.139 | 461.23 | 390.693 |
| Standard error, MW | 40.3929 | 40.2607 | 33.658 | 21.3558 | 21.6658 | 33.4557 | 35.3237 | 36.4177 | 27.6804 | 20.3386 | 26.6643 | 41.0776 | 30.2234 |
| Margin at 90% (t), ± MW | 71.5331 | 71.2991 | 59.606 | 37.8197 | 38.3687 | 59.2479 | 62.556 | 64.4933 | 49.0202 | 36.0182 | 47.2207 | 72.7457 | 53.5237 |
| Relative precision, ± % | 12.2712 | 13.397 | 15.3838 | 13.0043 | 13.8643 | 16.06 | 14.4205 | 16.1663 | 14.0551 | 14.6205 | 13.1118 | 15.7721 | 13.6997 |
| Lower limit, MW | 511.403 | 460.904 | 327.855 | 253.005 | 238.377 | 309.669 | 371.242 | 334.442 | 299.752 | 210.335 | 312.919 | 388.484 | 337.17 |
| Upper limit, MW | 654.469 | 603.503 | 447.067 | 328.645 | 315.114 | 428.165 | 496.354 | 463.429 | 397.793 | 282.372 | 407.36 | 533.976 | 444.217 |
| Substation totals of z, MW (sum to zero in each month) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no. | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Average |
| 1105 | -14.6015 | -11.3061 | -9.3495 | -9.1405 | -8.4291 | -8.9078 | -7.0531 | -8.2646 | -10.1516 | -5.7991 | -9.4628 | -12.4761 | -9.5785 |
| 1119 | -1.07 | -3.8693 | -4.722 | -2.0096 | -4.0267 | -3.464 | -4.479 | -5.8268 | 0.1325 | -3.4639 | -2.7039 | -3.1203 | -3.2186 |
| 1205 | 5.066 | -3.3943 | 3.4071 | -0.9298 | 2.1789 | 0.982 | -3.0017 | -0.8069 | 3.3171 | 3.0017 | 4.5046 | -3.7317 | 0.8828 |
| 1219 | 4.7871 | 1.6459 | 1.1387 | 8.2557 | 2.44 | -1.0031 | 0.1399 | 1.841 | 3.8562 | 1.5911 | 1.4399 | 4.1163 | 2.5207 |
| 1305 | -8.3718 | -10.3887 | -6.2835 | -5.2226 | -4.2475 | -7.8365 | -6.306 | -5.588 | -2.4056 | -4.953 | -3.263 | -8.0071 | -6.0728 |
| 1331 | -10.4127 | -10.2978 | -7.6407 | -5.061 | 0.3775 | -5.5996 | -7.517 | -5.3692 | -3.9628 | -2.3065 | -9.7791 | -7.9398 | -6.2924 |
| 1407 | -3.5094 | 0.2305 | -8.0578 | -0.1401 | -3.3963 | -1.9871 | -6.9928 | -7.7288 | -2.7906 | -4.572 | -1.3285 | -5.5854 | -3.8215 |
| 1425 | 12.6149 | 14.0744 | 15.5988 | 6.4516 | 4.9365 | 4.719 | 7.5283 | 8.2715 | 7.4859 | 0.5207 | 5.9045 | 13.0255 | 8.4276 |
| 1501 | -5.3723 | -5.7406 | -8.0817 | -3.8131 | -5.3896 | -4.9952 | -6.2314 | -6.6644 | -5.5783 | -4.9062 | -6.53 | -8.1056 | -5.9507 |
| 1519 | -5.8598 | -2.9825 | -1.4143 | -0.3397 | -3.7515 | -1.198 | 0.2361 | -1.7464 | -4.3723 | -0.089 | 0.0952 | -0.2312 | -1.8044 |
| 1537 | 8.5945 | 11.4826 | 6.8099 | 4.9252 | 5.3425 | 10.6938 | 14.2803 | 5.781 | 4.1747 | 8.8292 | 9.9619 | 8.1321 | 8.2506 |
| 1701 | 26.6519 | 26.7015 | 19.8869 | 10.3215 | 14.42 | 25.677 | 24.3378 | 29.0653 | 19.639 | 13.1553 | 15.5837 | 29.3569 | 21.2331 |
| 1725 | -7.2994 | -6.9758 | -3.215 | -4.9254 | -1.6628 | -2.5616 | -6.3825 | -3.3456 | -4.991 | -0.8982 | -3.545 | -6.8458 | -4.3873 |
| 1737 | -1.2176 | 0.8203 | 1.9231 | 1.6278 | 1.2082 | -4.5189 | 1.4411 | 0.3818 | -4.3532 | -0.1102 | -0.8776 | 1.4124 | -0.1886 |
| Sum | 0 | -0 | 0 | -0 | -0 | -0 | 0 | 0 | 0 | -0 | -0 | 0 | 0 |
| From the report's ±2.0% to the supported figure (12-CP average) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Std error, MW | × multiplier | ± % | ± MW |   |   |   |   |   |   |   |   |   |
| 1. As printed in the report (months independent) | 5.1066 | 1.645 | 2.0457 | 8.4003 |   |   |   |   |   |   |   |   |   |
| 2. Same sites every month allowed for | 12.3813 | 1.645 | 5.2131 | 20.3672 |   |   |   |   |   |   |   |   |   |
| 3. And the 14 substations allowed for | 30.2234 | 1.645 | 12.7255 | 49.7175 |   |   |   |   |   |   |   |   |   |
| 4. And t for 13 degrees of freedom | 30.2234 | 1.7709 | 13.6997 | 53.5237 |   |   |   |   |   |   |   |   |   |
| Design effect (line 3 ÷ line 2, squared) | 5.9587 |   |   |   |   |   |   |   |   |   |   |   |   |
| Equivalent number of independent accounts | 45.6472 |   |   |   |   |   |   |   |   |   |   |   |   |
| Weighted demand and energy by substation (for the leave-one-out check) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no.: w·kW | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |   |
| 1105 | 16294.3 | 15859.5 | 11465.2 | 8165.13 | 8304.53 | 14391.4 | 19478.1 | 16137.8 | 14196.1 | 9454.25 | 11689.8 | 12355.2 |   |
| 1119 | 39118.4 | 33003.1 | 22710.4 | 18946.8 | 15364.2 | 22028.1 | 25418.1 | 22629.8 | 24199.4 | 13720.5 | 22515.3 | 28777.3 |   |
| 1205 | 58356.6 | 45467.8 | 37299.9 | 23258.5 | 22387.1 | 27814.5 | 30300.7 | 30406.9 | 29528.5 | 21806.8 | 34765.1 | 38698.4 |   |
| 1219 | 44614.8 | 36740.1 | 25636.5 | 25598.9 | 18393.6 | 20155.4 | 22898.2 | 25371.1 | 23639.1 | 16153.3 | 24571.5 | 33230.8 |   |
| 1305 | 32742.7 | 24286.9 | 19573.2 | 12718.6 | 12532.2 | 14608 | 19356.6 | 16644.5 | 17194.3 | 10380.9 | 19427.5 | 22639.3 |   |
| 1331 | 31389.8 | 26466.6 | 20495.7 | 16259.6 | 21608.7 | 23861.9 | 28306.7 | 25664.9 | 21994 | 16936.3 | 16749.8 | 26710.2 |   |
| 1407 | 47379.4 | 44336.3 | 24993.1 | 22840.6 | 17342.6 | 25460.8 | 24922.6 | 22438.9 | 23275.8 | 15096.3 | 28487.2 | 35128.1 |   |
| 1425 | 57944.6 | 53481.4 | 43696.4 | 26511.5 | 22571.8 | 29559.2 | 36333.2 | 34143.8 | 30740.7 | 17899.3 | 30446.4 | 47398.9 |   |
| 1501 | 24671.3 | 22221.4 | 13791.6 | 12685.6 | 11289.8 | 17265.6 | 20142.5 | 19251.8 | 15966.2 | 9816.93 | 14925 | 17532.4 |   |
| 1519 | 34037.8 | 33412.3 | 24255.5 | 18546.4 | 13163.3 | 21701.9 | 24892.7 | 21361.5 | 16436 | 14256.1 | 23740.7 | 31319.9 |   |
| 1537 | 42046.1 | 39897.5 | 28503.6 | 20675.9 | 20281.5 | 31574.7 | 39428.2 | 28869.1 | 23049.3 | 22334.6 | 30378.3 | 32981.7 |   |
| 1701 | 58483.9 | 54582.1 | 40464.4 | 26198 | 28723.8 | 44538.3 | 45780.2 | 50721.8 | 37686.1 | 26713.1 | 36254.1 | 53235.6 |   |
| 1725 | 20476.5 | 18162.2 | 15512.4 | 9518.93 | 13335.8 | 17258.2 | 17113.9 | 18885.1 | 14268.4 | 11415.8 | 14687.3 | 16057.5 |   |
| 1737 | 37515.4 | 37269.4 | 28565.3 | 19269.3 | 19191.9 | 18919 | 28740.7 | 26102.6 | 19396.5 | 15148.9 | 23299.5 | 32183.9 |   |
| Sub no.: w·kWh | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |   |
| 1105 | 11,258,511.48 | 9,430,378.44 | 7,777,419.82 | 6,512,901.49 | 6,664,345.15 | 8,950,020.24 | 10,438,738.87 | 9,991,117.66 | 8,833,284.38 | 6,558,043.49 | 7,298,710.39 | 9,468,211.87 |   |
| 1119 | 15,082,426.84 | 13,165,379.19 | 10,481,860.52 | 8,254,013.33 | 8,005,709.79 | 10,063,808.28 | 11,927,629.03 | 11,814,268.96 | 9,143,160.85 | 7,528,871.07 | 8,942,105.97 | 12,527,626.02 |   |
| 1205 | 20,157,934.43 | 17,501,547.89 | 13,232,077.81 | 9,583,232.06 | 8,657,527.88 | 10,792,907.15 | 13,380,499.15 | 13,198,134.88 | 10,086,361.69 | 8,549,972.14 | 10,946,624.63 | 16,676,075.57 |   |
| 1219 | 15,089,857.13 | 12,700,151.90 | 9,523,805.13 | 7,232,840.73 | 6,870,277.09 | 8,433,851.40 | 9,247,995.26 | 10,054,160.11 | 7,667,431.34 | 6,587,306.48 | 8,311,672.82 | 11,631,572.53 |   |
| 1305 | 15,252,266.39 | 12,166,135.19 | 9,823,883.05 | 6,924,477.40 | 6,890,052.06 | 8,653,865.99 | 10,121,463.26 | 9,185,891.26 | 7,344,322.23 | 6,632,808.41 | 8,022,232.65 | 11,894,580.62 |   |

… (9 more rows in the original file)

**Sheet: Steps**

| Corrections applied one at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block repeats the report's calculation with one more correction. The last step also brings in the substation weights. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Demand, MW | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg | \$ million/yr | Change at step, MW |
| Report as printed (repeated) | 639.625 | 565.151 | 414.242 | 310.493 | 284.937 | 381.51 | 441.67 | 410.682 | 354.888 | 251.258 | 375.243 | 497.955 | 410.638 | 123.163 |   |
| 1. Correct hour at Central-time sites | 590.852 | 541.342 | 390.939 | 293.787 | 281.863 | 371.155 | 434.984 | 401.776 | 349.631 | 245.782 | 360.843 | 467.081 | 394.17 | 118.223 | -16.4684 |
| 2. Keep genuine zeros | 588.732 | 538.788 | 388.142 | 292.006 | 279.784 | 368.9 | 432.812 | 400.964 | 348.152 | 243.643 | 358.622 | 466.05 | 392.216 | 117.637 | -1.9534 |
| 3. Strata as drawn | 586.776 | 536.829 | 387.651 | 289.121 | 279.411 | 369.557 | 432.64 | 401.252 | 344.714 | 245.218 | 358.2 | 464.24 | 391.301 | 117.363 | -0.9154 |
| 4. Weights reflect choice of substation (supported) | 582.936 | 532.204 | 387.461 | 290.825 | 276.746 | 368.917 | 433.798 | 398.935 | 348.773 | 246.354 | 360.139 | 461.23 | 390.693 | 117.181 | -0.6076 |
| Total change, MW | -56.6891 | -32.9476 | -26.7816 | -19.6679 | -8.1916 | -12.5936 | -7.8717 | -11.7464 | -6.115 | -4.9042 | -15.1032 | -36.7256 | -19.9448 | -5.982 |   |
| Report overstates the supported figure by, % | 9.7248 | 6.1908 | 6.9121 | 6.7628 | 2.96 | 3.4137 | 1.8146 | 2.9444 | 1.7533 | 1.9907 | 4.1937 | 7.9625 | 5.105 |   |   |
| Residential share of system peak, supported, % | 63.3695 | 62.3774 | 56.7542 | 50.3768 | 46.7318 | 51.1461 | 55.268 | 51.4291 | 51.7007 | 44.7916 | 55.7233 | 58.8378 | 54.7573 |   |   |
| Step 1. Hour corrected at the five Central-time substations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |   |   |
| n, stratum 1 | 42 | 40 | 38 | 40 | 38 | 40 | 39 | 44 | 38 | 40 | 41 | 42 |   |   |   |
| n, stratum 2 | 77 | 77 | 77 | 76 | 77 | 76 | 75 | 77 | 78 | 77 | 75 | 78 |   |   |   |
| n, stratum 3 | 67 | 68 | 67 | 67 | 68 | 68 | 67 | 67 | 68 | 68 | 68 | 68 |   |   |   |
| n, stratum 4 | 72 | 73 | 72 | 73 | 72 | 73 | 69 | 72 | 72 | 73 | 72 | 73 |   |   |   |
| Σ kW, stratum 1 | 29.805 | 29.392 | 22.67 | 22.963 | 23.354 | 31.125 | 29.709 | 37.579 | 27.497 | 19.106 | 20.77 | 28.804 |   |   |   |
| Σ kW, stratum 2 | 200.167 | 186.633 | 138.749 | 100.13 | 99.746 | 134.612 | 165.419 | 168.42 | 134.998 | 96.01 | 112.24 | 147.302 |   |   |   |
| Σ kW, stratum 3 | 322.044 | 293.451 | 228.631 | 168.583 | 150.07 | 212.43 | 235.643 | 221.382 | 187.359 | 138.301 | 199.828 | 265.522 |   |   |   |
| Σ kW, stratum 4 | 758.467 | 677.681 | 443.834 | 326.217 | 313.885 | 395.692 | 434.899 | 412.424 | 387.585 | 263.037 | 456.151 | 597.647 |   |   |   |
| Σ kWh, stratum 1 | 14631 | 13150 | 10401 | 10008 | 10019 | 12511 | 14030 | 15576 | 11305 | 8638 | 9853 | 13413 |   |   |   |
| Σ kWh, stratum 2 | 77362 | 66861 | 55398 | 43139 | 46066 | 58045 | 66885 | 68220 | 53340 | 43180 | 46612 | 67095 |   |   |   |
| Σ kWh, stratum 3 | 126930 | 110995 | 85838 | 64145 | 63910 | 80321 | 94770 | 92903 | 73868 | 61705 | 73799 | 104830 |   |   |   |
| Σ kWh, stratum 4 | 261266 | 224767 | 168579 | 125745 | 121176 | 158028 | 175091 | 177989 | 138169 | 118177 | 146974 | 216127 |   |   |   |
| Sites used | 258 | 258 | 254 | 256 | 255 | 257 | 250 | 260 | 256 | 258 | 256 | 261 |   |   |   |
| Σ w·kW (w = N(h)/n) | 580789 | 521908 | 377388 | 277988 | 262695 | 348091 | 403563 | 380754 | 330098 | 231764 | 349876 | 455099 |   |   |   |
| Σ w·kWh | 215,418,686.64 | 184,917,553.00 | 144,878,775.12 | 109,455,160.19 | 109,128,460.36 | 138,622,132.20 | 163,425,674.33 | 160,275,227.97 | 125,024,664.99 | 103,921,280.90 | 124,864,090.96 | 177,742,501.14 |   |   |   |
| Ratio R | 0.0027 | 0.0028 | 0.0026 | 0.0025 | 0.0024 | 0.0025 | 0.0025 | 0.0024 | 0.0026 | 0.0022 | 0.0028 | 0.0026 |   |   |   |
| Demand, MW | 590.852 | 541.342 | 390.939 | 293.787 | 281.863 | 371.155 | 434.984 | 401.776 | 349.631 | 245.782 | 360.843 | 467.081 | 394.17 |   |   |
| Step 2. Genuine zero readings kept |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |   |   |
| n, stratum 1 | 53 | 53 | 52 | 53 | 52 | 52 | 53 | 53 | 52 | 51 | 51 | 52 |   |   |   |
| n, stratum 2 | 78 | 78 | 78 | 77 | 78 | 77 | 76 | 77 | 78 | 78 | 76 | 78 |   |   |   |
| n, stratum 3 | 67 | 68 | 67 | 67 | 68 | 68 | 67 | 67 | 68 | 68 | 68 | 68 |   |   |   |
| n, stratum 4 | 72 | 73 | 72 | 73 | 72 | 73 | 69 | 72 | 72 | 73 | 72 | 73 |   |   |   |
| Σ kW, stratum 1 | 29.805 | 29.392 | 22.67 | 22.963 | 23.354 | 31.125 | 29.709 | 37.579 | 27.497 | 19.106 | 20.77 | 28.804 |   |   |   |
| Σ kW, stratum 2 | 200.167 | 186.633 | 138.749 | 100.13 | 99.746 | 134.612 | 165.419 | 168.42 | 134.998 | 96.01 | 112.24 | 147.302 |   |   |   |
| Σ kW, stratum 3 | 322.044 | 293.451 | 228.631 | 168.583 | 150.07 | 212.43 | 235.643 | 221.382 | 187.359 | 138.301 | 199.828 | 265.522 |   |   |   |
| Σ kW, stratum 4 | 758.467 | 677.681 | 443.834 | 326.217 | 313.885 | 395.692 | 434.899 | 412.424 | 387.585 | 263.037 | 456.151 | 597.647 |   |   |   |
| Σ kWh, stratum 1 | 17074 | 15623 | 13467 | 11791 | 11762 | 14470 | 16325 | 16580 | 13319 | 10735 | 11824 | 15182 |   |   |   |
| Σ kWh, stratum 2 | 78023 | 67642 | 55973 | 43605 | 46714 | 58574 | 67525 | 68220 | 53340 | 43668 | 47345 | 67095 |   |   |   |
| Σ kWh, stratum 3 | 126930 | 110995 | 85838 | 64145 | 63910 | 80321 | 94770 | 92903 | 73868 | 61705 | 73799 | 104830 |   |   |   |
| Σ kWh, stratum 4 | 261266 | 224767 | 168579 | 125745 | 121176 | 158028 | 175091 | 177989 | 138169 | 118177 | 146974 | 216127 |   |   |   |
| Sites used | 270 | 272 | 269 | 270 | 270 | 270 | 265 | 269 | 270 | 270 | 267 | 271 |   |   |   |
| Σ w·kW (w = N(h)/n) | 577103 | 517775 | 373883 | 275037 | 259364 | 344283 | 399169 | 378401 | 326937 | 229470 | 347498 | 452959 |   |   |   |
| Σ w·kWh | 214,822,050.44 | 184,322,700.19 | 144,567,726.15 | 108,953,902.34 | 108,545,350.74 | 137,943,644.06 | 162,457,503.84 | 159,607,206.61 | 124,353,470.25 | 103,796,392.89 | 124,783,668.15 | 177,297,980.06 |   |   |   |
| Ratio R | 0.0027 | 0.0028 | 0.0026 | 0.0025 | 0.0024 | 0.0025 | 0.0025 | 0.0024 | 0.0026 | 0.0022 | 0.0028 | 0.0026 |   |   |   |
| Demand, MW | 588.732 | 538.788 | 388.142 | 292.006 | 279.784 | 368.9 | 432.812 | 400.964 | 348.152 | 243.643 | 358.622 | 466.05 | 392.216 |   |   |
| Step 3. Sites kept in the strata in which they were drawn |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |   |   |
| n, stratum 1 | 55 | 55 | 54 | 55 | 54 | 54 | 55 | 55 | 54 | 53 | 53 | 54 |   |   |   |
| n, stratum 2 | 70 | 70 | 70 | 69 | 70 | 70 | 68 | 69 | 70 | 70 | 68 | 70 |   |   |   |
| n, stratum 3 | 66 | 66 | 65 | 65 | 66 | 65 | 65 | 65 | 66 | 66 | 66 | 66 |   |   |   |
| n, stratum 4 | 79 | 81 | 80 | 81 | 80 | 81 | 77 | 80 | 80 | 81 | 80 | 81 |   |   |   |
| Σ kW, stratum 1 | 30.605 | 31.671 | 24.574 | 25.906 | 27.886 | 34.18 | 35.972 | 42.82 | 33.548 | 23.718 | 24.506 | 32.186 |   |   |   |
| Σ kW, stratum 2 | 191.493 | 177.508 | 134.582 | 100.084 | 96.044 | 147.731 | 169.577 | 168.395 | 134.794 | 90.636 | 109.381 | 145.859 |   |   |   |
| Σ kW, stratum 3 | 320.993 | 281.295 | 216.598 | 147.572 | 143.501 | 186.686 | 212.72 | 197.955 | 165.207 | 134.694 | 195.77 | 252.248 |   |   |   |
| Σ kW, stratum 4 | 767.392 | 696.683 | 458.13 | 344.331 | 319.624 | 405.262 | 447.401 | 430.635 | 403.89 | 267.406 | 459.332 | 608.982 |   |   |   |
| Σ kWh, stratum 1 | 18821 | 17308 | 15494 | 13680 | 13626 | 16623 | 18352 | 18678 | 15188 | 12522 | 13730 | 17234 |   |   |   |

… (8 more rows and more columns in the original file)

**Sheet: Report**

| The report's figures repeated from its own files and program |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Uses the hour as stamped, drops every zero, strata by test-year use, and N(h)/n weights, exactly as rs\_cp\_2025.sas does. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stratum totals, ratio and demand |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |
| n, stratum 1 | 42 | 40 | 38 | 40 | 38 | 41 | 39 | 44 | 38 | 40 | 41 | 42 |   |
| n, stratum 2 | 77 | 77 | 77 | 76 | 77 | 76 | 75 | 77 | 78 | 77 | 75 | 78 |   |
| n, stratum 3 | 67 | 68 | 67 | 67 | 68 | 68 | 67 | 67 | 68 | 68 | 68 | 68 |   |
| n, stratum 4 | 72 | 73 | 72 | 73 | 72 | 73 | 69 | 72 | 72 | 73 | 72 | 73 |   |
| Σ kW, stratum 1 | 33.348 | 30.684 | 23.674 | 23.623 | 22.919 | 32.11 | 31.446 | 38.402 | 27.845 | 20.189 | 21.231 | 30.297 |   |
| Σ kW, stratum 2 | 210.263 | 193.653 | 146.574 | 104.599 | 104.184 | 143.636 | 165.997 | 170.409 | 136.22 | 99.094 | 116.875 | 152.549 |   |
| Σ kW, stratum 3 | 345.083 | 310.463 | 238.723 | 179.171 | 151.475 | 215.561 | 239.823 | 230.999 | 194.267 | 140.534 | 208.551 | 283.608 |   |
| Σ kW, stratum 4 | 834.468 | 702.568 | 476.979 | 345.593 | 313.868 | 403.943 | 441.995 | 416.422 | 388.119 | 268.201 | 473.347 | 642.918 |   |
| Σ kWh, stratum 1 | 14631 | 13150 | 10401 | 10008 | 10019 | 12622 | 14030 | 15576 | 11305 | 8638 | 9853 | 13413 |   |
| Σ kWh, stratum 2 | 77362 | 66861 | 55398 | 43139 | 46066 | 58045 | 66885 | 68220 | 53340 | 43180 | 46612 | 67095 |   |
| Σ kWh, stratum 3 | 126930 | 110995 | 85838 | 64145 | 63910 | 80321 | 94770 | 92903 | 73868 | 61705 | 73799 | 104830 |   |
| Σ kWh, stratum 4 | 261266 | 224767 | 168579 | 125745 | 121176 | 158028 | 175091 | 177989 | 138169 | 118177 | 146974 | 216127 |   |
| Sites used | 258 | 258 | 254 | 256 | 255 | 258 | 250 | 260 | 256 | 258 | 256 | 261 |   |
| Σ w·kW (w = N(h)/n) | 628732 | 544863 | 399884 | 293795 | 265561 | 357597 | 409766 | 389194 | 335060 | 236927 | 363838 | 485182 |   |
| Σ w·kWh | 215,418,686.64 | 184,917,553.00 | 144,878,775.12 | 109,455,160.19 | 109,128,460.36 | 138,542,278.52 | 163,425,674.33 | 160,275,227.97 | 125,024,664.99 | 103,921,280.90 | 124,864,090.96 | 177,742,501.14 |   |
| Ratio R | 0.0029 | 0.0029 | 0.0028 | 0.0027 | 0.0024 | 0.0026 | 0.0025 | 0.0024 | 0.0027 | 0.0023 | 0.0029 | 0.0027 |   |
| Demand, MW | 639.625 | 565.151 | 414.242 | 310.493 | 284.937 | 381.51 | 441.67 | 410.682 | 354.888 | 251.258 | 375.243 | 497.955 | 410.638 |
| Variance as the report computes it |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |
| N²(1-n/N)s²/n, stratum 1 | 1,629,231.66 | 1,607,472.41 | 1,413,989.94 | 760867 | 1,253,500.04 | 1,823,052.24 | 1,611,708.38 | 1,731,354.95 | 1,102,557.29 | 495377 | 662308 | 954024 |   |
| N²(1-n/N)s²/n, stratum 2 | 78,592,800.62 | 62,589,767.23 | 29,995,032.76 | 18,643,217.76 | 14,328,238.19 | 21,997,190.37 | 36,393,375.01 | 58,785,734.54 | 18,803,573.47 | 13,118,319.91 | 13,132,356.16 | 19,800,126.80 |   |
| N²(1-n/N)s²/n, stratum 3 | 133,526,720.53 | 104,516,499.76 | 84,416,231.16 | 34,345,491.74 | 39,697,643.33 | 144,557,701.35 | 144,646,709.73 | 100,711,873.88 | 51,417,113.43 | 44,940,078.69 | 63,806,590.09 | 132,500,525.88 |   |
| N²(1-n/N)s²/n, stratum 4 | 405,814,640.01 | 274,265,710.89 | 142,859,075.79 | 61,702,237.35 | 66,778,801.82 | 91,537,306.55 | 181,981,135.76 | 96,755,560.85 | 127,718,263.10 | 61,597,062.85 | 147,463,685.36 | 307,839,744.48 |   |
| Standard error, MW | 25.3223 | 21.8308 | 16.6612 | 11.3555 | 11.8541 | 17.2 | 20.5821 | 16.9487 | 14.9431 | 11.6243 | 15.4724 | 22.0384 | 5.1066 |
| Relative precision, ± % at 90% | 6.5124 | 6.3543 | 6.6163 | 6.0162 | 6.8436 | 7.4163 | 7.6658 | 6.7888 | 6.9265 | 7.6105 | 6.7828 | 7.2804 | 2.0457 |
| Printed in report: demand, MW | 639.6 | 565.2 | 414.2 | 310.5 | 284.9 | 381.5 | 441.7 | 410.7 | 354.9 | 251.3 | 375.2 | 498 | 410.6 |
| Printed in report: precision, % | 6.5 | 6.4 | 6.6 | 6 | 6.8 | 7.4 | 7.7 | 6.8 | 6.9 | 7.6 | 6.8 | 7.3 | 2 |
| Printed in report: sites | 258 | 258 | 254 | 256 | 255 | 258 | 250 | 260 | 256 | 258 | 256 | 261 |   |
| Difference, MW | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Difference, precision points | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Difference, sites | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Margin claimed for the 12-CP average, MW |   |   |   |   |   |   |   |   |   |   |   |   | 8.4003 |
| The report's "check on the sample": average monthly kWh per customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Report method: N(h)/n, test-year strata | 1207.51 |   |   |   |   |   |   |   |   |   |   |   |   |
| N(h)/n, strata as drawn | 1180.52 |   |   |   |   |   |   |   |   |   |   |   |   |
| Design weights (average over months) | 1149.93 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class, from RA-114 | 1221.97 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sites the program placed in another stratum | 66 |   |   |   |   |   |   |   |   |   |   |   |   |
| Genuine zero readings dropped (status A, as stamped) | 153 |   |   |   |   |   |   |   |   |   |   |   |   |
| Missing readings (status M, as stamped) | 31 |   |   |   |   |   |   |   |   |   |   |   |   |
| Zero readings kept after correction (status A) | 154 |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimated readings at the corrected hour (status E) | 14 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sites contributing at least one genuine zero | 31 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sites in substations on Central time | 99 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Clock**

| Evidence that the meters and the system clock differ by one hour at five substations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Telemetry is in Eastern time. Meter profiles are weighted kW per hour as stamped (sites with a full day of readings). If the meters kept Eastern time, the best match would be at no shift. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025-01-22: telemetry, MW (hour ending, Eastern) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no. | Substation | County | Central? | HE1 | HE2 | HE3 | HE4 | HE5 | HE6 | HE7 | HE8 | HE9 | HE10 | HE11 | HE12 |
| 1105 | Greensburg | Green | 1 | 7.74 | 7.52 | 7.46 | 7.4 | 7.51 | 8.35 | 9.6 | 11.08 | 12.43 | 11.61 | 10.91 | 10.28 |
| 1119 | Campbellsville West | Taylor | 0 | 10.95 | 10.32 | 10.21 | 10.69 | 11.94 | 14.18 | 16.62 | 19.03 | 17.78 | 16.42 | 15.2 | 13.68 |
| 1205 | Cane Valley | Adair | 1 | 8.16 | 7.79 | 7.69 | 7.74 | 8.02 | 8.89 | 10.58 | 12.77 | 14.19 | 13.92 | 12.56 | 11.21 |
| 1219 | Center | Metcalfe | 1 | 7.08 | 6.73 | 6.63 | 6.45 | 6.79 | 7.64 | 8.97 | 10.7 | 12.36 | 12.39 | 10.88 | 9.78 |
| 1305 | Cumberland City | Clinton | 1 | 5.41 | 5.24 | 4.97 | 5.09 | 5.15 | 5.8 | 6.73 | 7.75 | 8.81 | 8.23 | 7.51 | 6.99 |
| 1331 | Russell Springs | Russell | 1 | 12.65 | 12.76 | 12.15 | 12.32 | 12.78 | 13.95 | 16.33 | 19.19 | 21.5 | 19.9 | 18.72 | 17.11 |
| 1407 | Junction City | Boyle | 0 | 5.26 | 5.09 | 5 | 5.22 | 5.75 | 6.88 | 8.14 | 9.34 | 8.78 | 7.94 | 7.28 | 6.63 |
| 1425 | Bradfordsville | Marion | 0 | 2.74 | 2.7 | 2.68 | 2.87 | 3.13 | 3.74 | 4.39 | 5.07 | 4.94 | 4.33 | 3.94 | 3.68 |
| 1501 | Dunnville | Casey | 0 | 5.41 | 5.23 | 5.26 | 5.42 | 5.98 | 7 | 8.21 | 9.17 | 8.6 | 8.1 | 7.46 | 6.97 |
| 1519 | Yosemite | Casey | 0 | 6.08 | 5.85 | 5.98 | 6.18 | 6.78 | 7.78 | 9.29 | 10.55 | 10.19 | 8.96 | 8.37 | 7.91 |
| 1537 | Waynesburg | Lincoln | 0 | 4.45 | 4.42 | 4.31 | 4.55 | 4.96 | 5.94 | 7.08 | 7.95 | 7.59 | 6.99 | 6.29 | 5.86 |
| 1701 | Bronston | Pulaski | 0 | 5.64 | 5.45 | 5.33 | 5.7 | 6.16 | 7.45 | 8.72 | 9.89 | 9.34 | 8.63 | 7.71 | 7.35 |
| 1725 | Somerset Mall | Pulaski | 0 | 9.26 | 9.03 | 8.97 | 9.21 | 10.04 | 11.43 | 13.31 | 14.69 | 14.04 | 12.92 | 12.26 | 11.65 |
| 1737 | Livingston | Rockcastle | 0 | 3.81 | 3.67 | 3.7 | 3.78 | 4.14 | 5 | 6.01 | 6.96 | 6.64 | 5.89 | 5.3 | 4.87 |
| 2025-01-22: sample meters, hour as stamped (weighted kW) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no. |   |   | Central? | H01 | H02 | H03 | H04 | H05 | H06 | H07 | H08 | H09 | H10 | H11 | H12 |
| 1105 |   |   | 1 | 9475.31 | 9146.44 | 10194.3 | 10478.4 | 10974.8 | 14374.7 | 16294.3 | 19459.3 | 19098.7 | 16846.2 | 15611.7 | 12240.8 |
| 1119 |   |   | 0 | 21429.4 | 20101 | 21409.7 | 20859.9 | 22922.2 | 29169 | 39478.9 | 39118.4 | 43143.7 | 38702.2 | 33627.3 | 30119 |
| 1205 |   |   | 1 | 39778.3 | 40490.2 | 37907.7 | 37612 | 46085.5 | 52099.2 | 58356.6 | 68088.3 | 70204.8 | 60511.4 | 54457.6 | 51819.9 |
| 1219 |   |   | 1 | 30479 | 29692.3 | 31513.7 | 28856.6 | 36815.1 | 42114 | 44614.8 | 65697 | 56425.6 | 48525.8 | 47861.6 | 39873.4 |
| 1305 |   |   | 1 | 19174.8 | 20479.4 | 18706.4 | 19712.6 | 21512 | 25601 | 32742.7 | 37263.5 | 37012.3 | 31769 | 27644 | 24889.3 |
| 1331 |   |   | 1 | 16200.1 | 17658.3 | 15674.5 | 15130.8 | 18589.5 | 23956.5 | 25619.5 | 32153.3 | 33468 | 27711.6 | 21742.4 | 21909.9 |
| 1407 |   |   | 0 | 28965.2 | 25045.7 | 27269.3 | 26748.7 | 29341.3 | 36496.8 | 42304.8 | 47379.4 | 49654.4 | 44247.3 | 35655.5 | 32608.3 |
| 1425 |   |   | 0 | 34903 | 33579.8 | 29201 | 31012.5 | 37280.8 | 43152.3 | 53503.4 | 57944.6 | 56938.3 | 55431 | 50273.5 | 46400.3 |
| 1501 |   |   | 0 | 11064.7 | 12071.3 | 11458.6 | 11441.7 | 13537.3 | 15392.3 | 20958.6 | 24671.3 | 24497.6 | 20074.9 | 17757.3 | 15359.4 |
| 1519 |   |   | 0 | 19714.1 | 19357.5 | 17868.7 | 18976 | 21017.4 | 23026.5 | 31306.5 | 34037.8 | 36925.9 | 30483.8 | 27089.5 | 24642.2 |
| 1537 |   |   | 0 | 22916.7 | 20263.6 | 20307.9 | 22937.6 | 24260.9 | 32855.2 | 43053.6 | 42046.1 | 40517.4 | 39058.8 | 33731.6 | 30874.6 |
| 1701 |   |   | 0 | 31182.5 | 29445.1 | 30146.2 | 30246 | 32975.4 | 41690.5 | 48850 | 58483.9 | 55168.8 | 47949.5 | 43596.7 | 37677.2 |
| 1725 |   |   | 0 | 11982.2 | 10870.6 | 11022.5 | 11097.4 | 12968.9 | 14146.9 | 18185.7 | 20476.5 | 19316.6 | 18995.5 | 16664 | 14019.7 |
| 1737 |   |   | 0 | 21346.5 | 19607.3 | 20947 | 21081.1 | 23048 | 30124.4 | 36722.5 | 37515.4 | 37466.2 | 34687.8 | 30840.7 | 26565.1 |
|   | Average, Central |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Average, Eastern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025-07-29: telemetry, MW (hour ending, Eastern) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no. | Substation | County | Central? | HE1 | HE2 | HE3 | HE4 | HE5 | HE6 | HE7 | HE8 | HE9 | HE10 | HE11 | HE12 |
| 1105 | Greensburg | Green | 1 | 6.81 | 6.63 | 6.04 | 5.82 | 5.65 | 5.96 | 6.41 | 7.25 | 7.85 | 8.12 | 8.45 | 9.12 |
| 1119 | Campbellsville West | Taylor | 0 | 8.16 | 7.32 | 7.1 | 6.86 | 6.97 | 7.56 | 8.51 | 9.38 | 9.8 | 10.32 | 11.08 | 11.71 |
| 1205 | Cane Valley | Adair | 1 | 4.93 | 4.76 | 4.45 | 4.13 | 4.06 | 4.23 | 4.41 | 5.11 | 5.47 | 5.65 | 6.13 | 6.31 |
| 1219 | Center | Metcalfe | 1 | 4.45 | 4.34 | 4 | 3.69 | 3.56 | 3.66 | 3.91 | 4.4 | 4.86 | 5.08 | 5.32 | 5.8 |
| 1305 | Cumberland City | Clinton | 1 | 3.46 | 3.38 | 3.07 | 2.92 | 2.86 | 2.9 | 3.18 | 3.62 | 3.87 | 4.08 | 4.27 | 4.56 |
| 1331 | Russell Springs | Russell | 1 | 10.32 | 10.01 | 8.94 | 8.55 | 8.33 | 8.57 | 9.25 | 10.19 | 11.25 | 11.62 | 12.28 | 13.16 |
| 1407 | Junction City | Boyle | 0 | 2.9 | 2.67 | 2.45 | 2.37 | 2.4 | 2.62 | 2.94 | 3.21 | 3.35 | 3.51 | 3.84 | 4.09 |
| 1425 | Bradfordsville | Marion | 0 | 1.94 | 1.76 | 1.64 | 1.57 | 1.63 | 1.72 | 1.98 | 2.13 | 2.19 | 2.33 | 2.49 | 2.68 |
| 1501 | Dunnville | Casey | 0 | 3.68 | 3.36 | 3.14 | 3.11 | 3.11 | 3.43 | 3.91 | 4.17 | 4.4 | 4.61 | 4.94 | 5.19 |
| 1519 | Yosemite | Casey | 0 | 3.96 | 3.65 | 3.32 | 3.34 | 3.49 | 3.68 | 4.29 | 4.62 | 4.7 | 4.99 | 5.35 | 5.61 |
| 1537 | Waynesburg | Lincoln | 0 | 3.15 | 2.73 | 2.61 | 2.52 | 2.54 | 2.8 | 3.13 | 3.43 | 3.52 | 3.82 | 4.06 | 4.32 |
| 1701 | Bronston | Pulaski | 0 | 3.69 | 3.35 | 3.11 | 2.97 | 3.02 | 3.23 | 3.7 | 4.01 | 4.26 | 4.44 | 4.73 | 5.22 |
| 1725 | Somerset Mall | Pulaski | 0 | 7.68 | 7.17 | 6.76 | 6.77 | 6.98 | 7.56 | 8.55 | 9.19 | 9.54 | 10.01 | 10.74 | 11.18 |
| 1737 | Livingston | Rockcastle | 0 | 3.05 | 2.85 | 2.71 | 2.64 | 2.71 | 2.95 | 3.36 | 3.62 | 3.81 | 3.9 | 4.22 | 4.43 |
| 2025-07-29: sample meters, hour as stamped (weighted kW) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no. |   |   | Central? | H01 | H02 | H03 | H04 | H05 | H06 | H07 | H08 | H09 | H10 | H11 | H12 |
| 1105 |   |   | 1 | 10215.3 | 8025.62 | 7734.6 | 7137.24 | 7228.05 | 7103.94 | 8867.14 | 9825.67 | 9890.15 | 10918.5 | 12603.5 | 13694.8 |
| 1119 |   |   | 0 | 13171.7 | 11044.6 | 10842.9 | 9993.08 | 10642.5 | 12112.5 | 11764.3 | 11793.3 | 13032 | 14797.4 | 15473 | 17463.4 |
| 1205 |   |   | 1 | 16600.5 | 15719.5 | 13400 | 13271.5 | 12845.4 | 14483.3 | 15951.4 | 17199.4 | 19055 | 21122 | 21836.8 | 21829.2 |
| 1219 |   |   | 1 | 12625.3 | 10922.6 | 10963.7 | 10082.4 | 10064.1 | 11078.6 | 11859.9 | 12466.7 | 13039.2 | 15284.5 | 16246.7 | 18877.9 |
| 1305 |   |   | 1 | 11103 | 9973.37 | 8221.49 | 8138.38 | 8317.37 | 7445.33 | 9568.28 | 11329.9 | 10649.3 | 11313.7 | 13203.1 | 14947.1 |
| 1331 |   |   | 1 | 15948.5 | 11805.9 | 11163 | 11415.3 | 10941.9 | 11558.8 | 14246.8 | 14640.2 | 15775.9 | 17584.4 | 17497.2 | 21237 |

… (12 more rows and more columns in the original file)

**Sheet: Harris proposal**

| Adding ten accounts at each of the same fourteen substations |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Splits the sampling error into the part between substations (unchanged by more accounts at them) and the part within (falls by 20/30). |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |
| Demand, MW | 582.936 | 532.204 | 387.461 | 290.825 | 276.746 | 368.917 | 433.798 | 398.935 | 348.773 | 246.354 | 360.139 | 461.23 | 390.693 |
| Total variance, MW² | 1631.58 | 1620.93 | 1132.86 | 456.071 | 469.408 | 1119.29 | 1247.77 | 1326.25 | 766.206 | 413.657 | 710.986 | 1687.37 | 913.455 |
| Within-substation part, MW² | 332.042 | 339.939 | 199.586 | 83.9442 | 106.588 | 212.475 | 357.38 | 208.287 | 156.944 | 102.386 | 189.069 | 317.176 | 102.658 |
| Within part, % of total | 20.3509 | 20.9719 | 17.618 | 18.406 | 22.7068 | 18.9831 | 28.6416 | 15.705 | 20.4833 | 24.7513 | 26.5925 | 18.7971 | 11.2384 |
| Between-substation part, MW² | 1299.54 | 1280.99 | 933.271 | 372.126 | 362.82 | 906.812 | 890.386 | 1117.96 | 609.262 | 311.271 | 521.917 | 1370.19 | 810.797 |
| ± % now | 12.2712 | 13.397 | 15.3838 | 13.0043 | 13.8643 | 16.06 | 14.4205 | 16.1663 | 14.0551 | 14.6205 | 13.1118 | 15.7721 | 13.6997 |
| ± % with 420 accounts, same substations | 11.8476 | 12.9202 | 14.9252 | 12.599 | 13.3292 | 15.5435 | 13.7149 | 15.7375 | 13.5668 | 14.0044 | 12.5172 | 15.27 | 13.4406 |
| Margin reduced by, % | 3.4514 | 3.5586 | 2.9808 | 3.1162 | 3.8589 | 3.2155 | 4.8933 | 2.6527 | 3.4742 | 4.214 | 4.5349 | 3.1835 | 1.891 |
| ± % if every account at the 14 were metered | 10.9516 | 11.9096 | 13.963 | 11.7467 | 12.189 | 14.4555 | 12.1816 | 14.8427 | 12.5332 | 12.6827 | 11.2339 | 14.2127 | 12.9069 |
| Reduction Mr. Harris expects (square root rule), % |   |   |   |   |   |   |   |   |   |   |   |   | 18.3503 |
| Accounts per substation now | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| Accounts per substation proposed | 30 |   |   |   |   |   |   |   |   |   |   |   |   |
| Within-substation variance by cell: n·s²·(1 - n/N), z in MW |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cell no. | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Average |
| 1 | 0.0439 | 0.0203 | 0.0354 | 0.038 | 0.0356 | 0.1211 | 0.1171 | 0.0877 | 0.0029 | 0.0114 | 0.0999 | 0.0799 | 0.0441 |
| 2 | 0.3885 | 1.1376 | 0.6119 | 0.1716 | 0.662 | 1.7101 | 7.5568 | 3.5036 | 1.8015 | 0.4882 | 0.5281 | 0.318 | 0.579 |
| 3 | 1.7315 | 2.6151 | 1.1695 | 0.2407 | 0.3879 | 1.265 | 5.4459 | 0.8766 | 1.459 | 0.6519 | 1.0842 | 0.3519 | 0.6788 |
| 4 | 0.1944 | 0.2285 | 0.3986 | 0.0688 | 0.0692 | 0.2515 | 0.3891 | 0.2165 | 0.0718 | 0.1116 | 0.1444 | 0.3063 | 0.117 |
| 5 | 0.0025 | 0.0032 | 0.0001 | 0.1026 | 0.0192 | 0.0212 | 0.0737 | 0.0162 | 0.0519 | 0.0197 | 0.053 | 0.0065 | 0.0158 |
| 6 | 1.6144 | 3.025 | 0.689 | 1.769 | 1.1596 | 4.0348 | 10.6143 | 1.8455 | 5.7493 | 0.5611 | 1.1156 | 0.682 | 0.825 |
| 7 | 4.1065 | 5.7124 | 2.2587 | 3.4158 | 1.2019 | 1.4833 | 0.0759 | 2.9048 | 2.6362 | 1.0991 | 1.1547 | 10.9319 | 1.1124 |
| 8 | 9.9136 | 5.4911 | 0.735 | 0.718 | 0.1689 | 0.5212 | 5.3789 | 1.9118 | 3.1486 | 0.2799 | 2.8741 | 1.3449 | 1.0783 |
| 9 | 0.0467 | 0.026 | 0.0578 | 0.0442 | 0.026 | 0.0382 | 0.0054 | 0.0188 | 0.0216 | 0.0161 | 0.0116 | 0.0303 | 0.0049 |
| 10 | 0.3894 | 0.6305 | 0.1173 | 0.1906 | 0.2808 | 0.2586 | 0.0442 | 0.8537 | 0.0999 | 0.0518 | 1.0855 | 0.3915 | 0.2343 |
| 11 | 2.7458 | 0.8945 | 0.0668 | 0.4764 | 1.039 | 6.4374 | 5.3158 | 2.1035 | 1.2365 | 0.8373 | 2.9977 | 2.68 | 0.7956 |
| 12 | 50.551 | 18.3525 | 22.7835 | 14.7807 | 17.9425 | 9.0161 | 3.6875 | 10.4781 | 29.2139 | 10.7888 | 7.744 | 16.7498 | 8.6375 |
| 13 | 0.0967 | 0.1649 | 0.0611 | 0.076 | 0.1138 | 0.3764 | 0.4394 | 0.3095 | 0.0526 | 0.0928 | 0.0147 | 0.1793 | 0.0718 |
| 14 | 8.0644 | 2.3406 | 1.1463 | 2.666 | 0.5113 | 1.0415 | 0.4791 | 2.5727 | 2.9811 | 2.6754 | 1.1108 | 0.4715 | 1.1663 |
| 15 | 15.9659 | 14.173 | 3.6001 | 4.017 | 0.6755 | 1.9179 | 0.7887 | 0.468 | 1.2584 | 0.3358 | 2.233 | 1.7412 | 0.4135 |
| 16 | 7.9576 | 4.1281 | 1.9637 | 4.9513 | 3.3843 | 2.1255 | 1.1673 | 4.1491 | 2.3258 | 4.0854 | 7.4137 | 7.1989 | 2.5448 |
| 17 | 0.0755 | 0.0841 | 0.0819 | 0.0435 | 0.1616 | 0.149 | 0.0767 | 0.2654 | 1.0995 | 0.0923 | 0.0199 | 0.1173 | 0.107 |
| 18 | 0.9187 | 3.0966 | 0.8385 | 0.749 | 0.3528 | 0.8043 | 4.4871 | 0.6338 | 1.2482 | 0.3674 | 0.5683 | 1.0962 | 0.8259 |
| 19 | 19.3596 | 13.2225 | 6.158 | 1.5736 | 2.1829 | 1.4691 | 5.3339 | 1.4739 | 2.5319 | 0.9675 | 2.6547 | 2.3467 | 2.9488 |
| 20 | 3.5936 | 8.9113 | 1.0925 | 0.444 | 0.3591 | 0.1367 | 0.7114 | 1.5703 | 1.8648 | 0.5285 | 1.1775 | 2.4878 | 0.7161 |
| 21 | 0.0072 | 0.0397 | 0.0055 | 0.0084 | 0.0767 | 0.0107 | 0.0739 | 0.1991 | 0.0387 | 0.1668 | 0.0616 | 0.015 | 0.0239 |
| 22 | 0.8644 | 3.2213 | 1.0565 | 0.1401 | 0.9379 | 2.8907 | 0.5987 | 3.1541 | 0.871 | 0.3303 | 1.3363 | 0.7665 | 0.591 |
| 23 | 3.3257 | 2.0452 | 0.4912 | 1.5493 | 1.3294 | 0.2633 | 9.7198 | 1.0352 | 3.3287 | 0.3472 | 0.4548 | 1.0967 | 0.5098 |
| 24 | 13.3539 | 20.206 | 2.9471 | 1.7441 | 5.9142 | 7.7875 | 15.1934 | 10.7307 | 4.0228 | 15.1454 | 7.5746 | 41.1253 | 8.6751 |
| 25 | 0.0284 | 0.0104 | 0.0577 | 0.0403 | 0.0183 | 0.0211 | 0.0197 | 0.0222 | 0.0676 | 0.0423 | 0.0704 | 0.0244 | 0.0147 |
| 26 | 11.1446 | 4.6332 | 2.4023 | 3.2576 | 1.6505 | 1.4839 | 4.915 | 2.4199 | 0.8457 | 0.5524 | 0.4138 | 1.9626 | 2.2186 |
| 27 | 9.5076 | 1.7451 | 2.3819 | 1.9091 | 2.0385 | 0.6958 | 2.7119 | 0.0342 | 1.3634 | 0.7783 | 2.4725 | 0.9177 | 0.8982 |
| 28 | 14.5014 | 6.029 | 0.9659 | 6.7904 | 0.9373 | 4.5445 | 7.3497 | 3.1216 | 4.6364 | 4.0625 | 10.1191 | 11.4715 | 2.2595 |
| 29 | 0.0121 | 0.4803 | 0.0832 | 0.1266 | 0.1756 | 0.0522 | 0.1144 | 0.0891 | 0.0136 | 0.0816 | 0.2193 | 0.1691 | 0.0879 |
| 30 | 7.4549 | 5.458 | 7.2351 | 3.5739 | 0.8196 | 2.0235 | 2.1553 | 12.7123 | 1.5802 | 2.1146 | 0.7765 | 1.9401 | 2.1457 |
| 31 | 9.2294 | 9.0479 | 4.3326 | 1.2695 | 1.1338 | 0.6769 | 2.1668 | 0.4226 | 0.4953 | 0.1002 | 1.0514 | 10.1099 | 0.7122 |
| 32 | 13.1546 | 21.7923 | 32.3741 | 5.0623 | 11.6717 | 5.4266 | 29.7349 | 9.9123 | 28.7959 | 2.8755 | 8.97 | 33.2111 | 6.9899 |
| 33 | 0.0427 | 0.0502 | 0.0347 | 0.0324 | 0.0088 | 0.0214 | 0.0417 | 0.0411 | 0.0613 | 0.0119 | 0.0383 | 0.0281 | 0.0182 |
| 34 | 0.9547 | 0.3604 | 0.1572 | 0.2868 | 0.1881 | 1.2305 | 3.631 | 3.0452 | 0.4938 | 0.2891 | 0.2095 | 1.3866 | 0.194 |
| 35 | 0.4778 | 3.8345 | 0.774 | 0.0654 | 0.7353 | 0.602 | 0.2234 | 0.9756 | 1.0837 | 0.3795 | 0.8711 | 3.1674 | 0.6292 |
| 36 | 3.68 | 5.0466 | 0.1748 | 0.2808 | 0.3308 | 0.5841 | 0.8098 | 0.2326 | 0.3673 | 0.2904 | 1.4038 | 2.4283 | 0.5963 |
| 37 | 0.2633 | 0.031 | 0.1678 | 0.103 | 0.0401 | 0.1532 | 0.0503 | 0.0505 | 0.0325 | 0.1026 | 0.0855 | 0.0165 | 0.0783 |
| 38 | 2.4348 | 3.9971 | 0.9953 | 0.3625 | 0.9078 | 0.6223 | 1.7937 | 0.7561 | 0.9359 | 0.4878 | 0.9705 | 1.2739 | 0.8283 |
| 39 | 5.5001 | 10.207 | 9.4535 | 1.0407 | 0.9886 | 12.1152 | 5.9759 | 8.6762 | 6.9124 | 1.8277 | 10.0367 | 15.0566 | 5.2771 |
| 40 | 9.9332 | 5.8658 | 1.1668 | 4.6674 | 1.1371 | 2.0808 | 27.1665 | 12.6319 | 2.3422 | 1.415 | 12.8914 | 2.9762 | 3.731 |
| 41 | 0.4082 | 0.5929 | 0.418 | 0.1094 | 0.5642 | 0.3334 | 0.112 | 0.2317 | 0.1101 | 0.0194 | 0.0415 | 0.1594 | 0.1121 |
| 42 | 1.046 | 0.352 | 0.4468 | 0.4533 | 0.6724 | 1.748 | 0.0835 | 1.0646 | 0.4904 | 3.1829 | 0.363 | 1.1971 | 0.4041 |
| 43 | 19.1068 | 16.6323 | 8.7864 | 0.9526 | 1.8278 | 38.2418 | 89.1572 | 21.859 | 7.5487 | 19.6268 | 7.7706 | 3.06 | 10.3362 |

… (13 more rows in the original file)

**Sheet: New sample**

| What 1,500 accounts drawn at random across the whole class would give |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Planning figure. Stratum spread of the residual is taken from the present sample with design weights. Simple random choice within stratum, no substation stage, so the normal multiplier applies. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Std deviation of residual per account, kW | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg | Accounts, n |
| Stratum 1 | 0.5227 | 0.5918 | 0.5456 | 0.4139 | 0.5377 | 0.6 | 0.6384 | 0.635 | 0.5139 | 0.4606 | 0.5079 | 0.4366 | 0.4125 | 150 |
| Stratum 2 | 1.8847 | 1.915 | 1.5022 | 1.0051 | 0.8493 | 1.3245 | 1.7657 | 2.0376 | 1.2406 | 0.8763 | 1.0175 | 1.3288 | 1.1308 | 400 |
| Stratum 3 | 2.2355 | 2.235 | 1.9774 | 1.0697 | 1.4602 | 2.5745 | 2.8056 | 1.9635 | 1.3851 | 1.3738 | 1.9033 | 2.3567 | 1.4948 | 450 |
| Stratum 4 | 5.5712 | 5.3884 | 3.7855 | 2.5642 | 2.7952 | 3.0476 | 4.1946 | 3.3488 | 3.7027 | 2.6272 | 3.8391 | 5.4218 | 3.0477 | 500 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   | 1500 |
| Expected standard error, MW | 8.5693 | 8.4405 | 6.4802 | 4.1244 | 4.6056 | 6.5271 | 7.9645 | 6.6942 | 5.6201 | 4.3779 | 6.0767 | 8.1395 | 5.0463 |   |
| Expected precision, ± % at 90% | 2.4182 | 2.6089 | 2.7512 | 2.3329 | 2.7376 | 2.9104 | 3.0202 | 2.7604 | 2.6507 | 2.9233 | 2.7757 | 2.903 | 2.1247 |   |
| Expected precision if one reading in ten is lost, ± % | 2.549 | 2.75 | 2.9 | 2.4591 | 2.8857 | 3.0679 | 3.1836 | 2.9097 | 2.7941 | 3.0814 | 2.9258 | 3.06 | 2.2396 |   |
| Largest month, ± % | 3.0202 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest month, ± % | 2.3329 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For comparison: 140 accounts at fourteen NEW substations (12-CP average) |   |   |   |   |   |   |   |   |   |   |   |   | 9.503 |   |
| Take the strata from 2025 use, and weight by the 2025 number of accounts in each, both from the billing list (wording on sheet Dates). The allocation leans to large users, whose demand varies most. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| How far the answer depends on choices I made, and on what the files cannot show |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A. Other ways to measure the sampling error (± % at 90%) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |
| Supported: 14 substation totals, t with 13 d.f. | 12.2712 | 13.397 | 15.3838 | 13.0043 | 13.8643 | 16.06 | 14.4205 | 16.1663 | 14.0551 | 14.6205 | 13.1118 | 15.7721 | 13.6997 |
| With allowance for share of substations sampled | 11.0898 | 12.1964 | 14.1056 | 11.5887 | 12.5585 | 14.7147 | 13.189 | 14.8597 | 12.7732 | 13.3306 | 11.7153 | 14.3941 | 12.4699 |
| Successive differences in list order, t with 13 d.f. | 11.6993 | 12.3648 | 15.4183 | 12.9152 | 12.8516 | 13.3623 | 12.7353 | 15.5042 | 13.7213 | 11.5469 | 11.3868 | 15.5759 | 12.6988 |
| Seven adjacent pairs, t with 7 d.f. | 9.2534 | 8.5168 | 14.0863 | 10.5613 | 9.7684 | 9.2766 | 9.0881 | 13.8398 | 11.5883 | 7.0032 | 8.0208 | 13.4753 | 9.6571 |
| No method comes near the report's 2.0%. The pairs figure rests on only 7 d.f. and is itself uncertain; I do not rely on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Leaving out one substation at a time: 12-CP average, MW |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Substation left out | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |
| 1105 | 598.387 | 544.154 | 397.368 | 300.577 | 285.755 | 378.473 | 441.359 | 407.781 | 359.743 | 252.565 | 370.222 | 474.445 | 400.902 |
| 1119 | 584.091 | 536.388 | 392.57 | 293.008 | 281.11 | 372.667 | 438.649 | 405.253 | 348.629 | 250.103 | 363.064 | 464.599 | 394.178 |
| 1205 | 577.317 | 535.975 | 383.693 | 291.849 | 274.368 | 367.847 | 437.082 | 399.819 | 345.146 | 243.068 | 355.177 | 465.369 | 389.726 |
| 1219 | 577.769 | 530.429 | 386.238 | 281.952 | 274.132 | 369.988 | 433.65 | 396.964 | 344.649 | 244.649 | 358.591 | 456.81 | 387.985 |
| 1305 | 591.981 | 543.369 | 394.225 | 296.421 | 281.296 | 377.304 | 440.543 | 404.883 | 351.337 | 251.663 | 363.639 | 469.842 | 397.209 |
| 1331 | 594.199 | 543.323 | 395.74 | 296.324 | 276.332 | 375.055 | 442.07 | 404.803 | 353.089 | 248.877 | 370.741 | 469.856 | 397.534 |
| 1407 | 586.805 | 531.95 | 396.323 | 290.979 | 280.45 | 371.083 | 441.409 | 407.354 | 351.815 | 251.36 | 361.599 | 467.396 | 394.877 |
| 1425 | 569.154 | 516.842 | 370.466 | 283.818 | 271.412 | 363.804 | 425.638 | 389.998 | 340.66 | 245.788 | 353.754 | 447.034 | 381.531 |
| 1501 | 588.618 | 538.288 | 396.054 | 294.889 | 282.514 | 374.265 | 440.477 | 406.104 | 354.753 | 251.597 | 367.109 | 469.839 | 397.042 |
| 1519 | 589.254 | 535.426 | 388.984 | 291.191 | 280.768 | 370.204 | 433.546 | 400.801 | 353.45 | 246.449 | 360.037 | 461.479 | 392.632 |
| 1537 | 573.77 | 519.98 | 380.199 | 285.573 | 271.04 | 357.456 | 418.443 | 392.746 | 344.322 | 236.909 | 349.498 | 452.584 | 381.877 |
| 1701 | 554.536 | 503.727 | 366.259 | 279.788 | 261.317 | 341.434 | 407.813 | 367.73 | 327.776 | 232.248 | 343.455 | 429.977 | 368.005 |
| 1725 | 590.62 | 539.551 | 390.851 | 296.028 | 278.516 | 371.64 | 440.584 | 402.498 | 354.083 | 247.304 | 363.887 | 468.454 | 395.335 |
| 1737 | 584.247 | 531.317 | 385.382 | 289.078 | 275.441 | 373.774 | 432.246 | 398.524 | 353.477 | 246.472 | 361.086 | 459.708 | 390.896 |
| Lowest |   |   |   |   |   |   |   |   |   |   |   |   | 368.005 |
| Highest |   |   |   |   |   |   |   |   |   |   |   |   | 400.902 |
| Standard error by this method (jackknife), MW: agrees with sheet Estimate |   |   |   |   |   |   |   |   |   |   |   |   | 30.0657 |
| C. Accounts the sample cannot speak for (not in the ± figure) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seasonal accounts passed over: share of class energy, % | 0.8611 |   |   |   |   |   |   |   |   |   |   |   |   |
| If they used nothing at the peaks, 12-CP average changes by, MW | -3.3643 |   |   |   |   |   |   |   |   |   |   |   |   |
| If they drew twice the usual kW per kWh, MW | 3.3643 |   |   |   |   |   |   |   |   |   |   |   |   |
| Other accounts passed over (signal, refusal, access): share of class energy, % | 13.0064 |   |   |   |   |   |   |   |   |   |   |   |   |
| For each 10% their kW per kWh differs from enrolled accounts, ± MW | 5.0815 |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth in accounts since the frame (2025 average over July 2023), % | 3.7245 |   |   |   |   |   |   |   |   |   |   |   |   |
| For each 10% their kW per kWh differs, ± MW | 1.4029 |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimated (E) readings at the peak hour: their net effect on the 12-CP average, MW | 0.1184 |   |   |   |   |   |   |   |   |   |   |   |   |
| Passed-over shares are estimated from the 355 accounts drawn, using frame-year energy. The log gives no 2025 readings for them. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section A, second line, counts 1 minus each substation's chance of selection (an approximation for systematic selection). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Peak-day energy as a multiple of the average day (interval readings ÷ register): a check on the readings |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub no. | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
| 1105 | 0.928 | 0.8334 | 0.9027 | 0.7282 | 0.6454 | 0.7901 | 0.8439 | 0.8541 | 0.8243 | 0.7107 | 0.899 | 0.8115 | 0.8143 |
| 1119 | 1.3973 | 1.0398 | 1.0887 | 1.0571 | 0.9077 | 0.9458 | 1.0304 | 0.9104 | 1.1172 | 0.8851 | 1.0647 | 1.111 | 1.0463 |
| 1205 | 1.8627 | 1.4607 | 1.7725 | 1.4086 | 1.2093 | 1.2363 | 1.2946 | 1.2673 | 1.499 | 1.2883 | 1.6493 | 1.5457 | 1.4579 |
| 1219 | 2.03 | 1.5891 | 1.5601 | 2.0372 | 1.4541 | 1.3059 | 1.5825 | 1.4187 | 1.5872 | 1.3048 | 1.8309 | 1.8182 | 1.6266 |
| 1305 | 1.32 | 1.0789 | 1.201 | 1.1462 | 1.0185 | 0.921 | 1.0603 | 0.962 | 1.1693 | 0.8923 | 1.3077 | 1.1602 | 1.1031 |
| 1331 | 1.2216 | 1.1627 | 1.1986 | 1.1343 | 1.3459 | 1.1711 | 1.1206 | 1.0529 | 1.2066 | 1.21 | 1.109 | 1.3169 | 1.1875 |
| 1407 | 1.4464 | 1.3384 | 1.1525 | 1.2519 | 1.0325 | 1.1573 | 1.0238 | 1.0426 | 1.1026 | 0.871 | 1.2949 | 1.2044 | 1.1599 |
| 1425 | 1.9016 | 1.699 | 2.1543 | 1.6171 | 1.4833 | 1.4439 | 1.5984 | 1.7303 | 1.6522 | 1.2326 | 1.8258 | 1.8524 | 1.6826 |
| 1501 | 1.1336 | 1.1299 | 0.9507 | 0.9979 | 0.905 | 0.9952 | 0.9617 | 0.9259 | 1.0464 | 0.8601 | 1.0386 | 0.9143 | 0.9883 |
| 1519 | 1.3398 | 1.1838 | 1.2798 | 1.3046 | 1.004 | 1.221 | 1.29 | 1.0549 | 1.0402 | 1.0552 | 1.1591 | 1.2276 | 1.18 |
| 1537 | 1.8899 | 1.9601 | 2.0505 | 1.6387 | 1.7836 | 1.7606 | 1.7299 | 1.4955 | 1.703 | 1.6715 | 2.3145 | 1.7277 | 1.8105 |
| 1701 | 2.6125 | 2.4161 | 2.549 | 2.133 | 2.1902 | 2.2631 | 2.1955 | 2.2939 | 2.5311 | 1.9762 | 2.3301 | 2.6812 | 2.3477 |
| 1725 | 0.9864 | 1.0897 | 1.1639 | 0.8615 | 0.9622 | 0.9007 | 0.9143 | 0.992 | 0.9084 | 0.9275 | 1.123 | 1.0229 | 0.9877 |
| 1737 | 1.4856 | 1.4107 | 1.3548 | 1.4641 | 1.1773 | 1.0736 | 1.2081 | 1.2109 | 1.2626 | 1.1683 | 1.3701 | 1.3977 | 1.2987 |
| All but 1701 | 1.4666 | 1.3077 | 1.3768 | 1.2709 | 1.1437 | 1.144 | 1.1937 | 1.1407 | 1.2271 | 1.0773 | 1.372 | 1.3245 | 1.2537 |
| Share of all between-substation spread in the 12-CP average due to 1701, % |   |   |   |   |   |   |   |   |   |   |   |   | 53.1523 |
| Sample-based residential load at 1701 as % of telemetry at the January peak hour |   |   |   |   |   |   |   |   |   |   |   |   | 76.8216 |
| The same at the July peak hour |   |   |   |   |   |   |   |   |   |   |   |   | 86.6957 |
| Bronston (1701) runs far above the average day on every peak day; Greensburg (1105) runs below it, even in January. Telemetry does not contradict either, so both are kept. AMI Operations should compare interval and register values at the two. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E. Peak-hour kW per 1,000 kWh of monthly energy, by substation |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (15 more rows in the original file)

**Sheet: Overstatement**

| How closely the report's overstatement is known |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The errors are certain; their size is an estimate from the same 14 substations. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each substation is left out in turn, the report's method and the supported method are both run again on the rest, and the spread of the differences gives the error (jackknife). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MW | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg | \$ million/yr |
| Report | 639.625 | 565.151 | 414.242 | 310.493 | 284.937 | 381.51 | 441.67 | 410.682 | 354.888 | 251.258 | 375.243 | 497.955 | 410.638 |   |
| Supported | 582.936 | 532.204 | 387.461 | 290.825 | 276.746 | 368.917 | 433.798 | 398.935 | 348.773 | 246.354 | 360.139 | 461.23 | 390.693 |   |
| Report too high by | 56.6891 | 32.9476 | 26.7816 | 19.6679 | 8.1916 | 12.5936 | 7.8717 | 11.7464 | 6.115 | 4.9042 | 15.1032 | 36.7256 | 19.9448 | 5.982 |
| Standard error (jackknife) | 23.8637 | 12.6615 | 10.3886 | 7.9413 | 6.7202 | 10.0315 | 9.4544 | 6.7188 | 8.0323 | 6.7501 | 7.6854 | 14.5321 | 8.8373 |   |
| Margin at 90% (t, 13 d.f.), ± | 42.261 | 22.4227 | 18.3975 | 14.0635 | 11.901 | 17.7651 | 16.743 | 11.8985 | 14.2247 | 11.954 | 13.6103 | 25.7354 | 15.6503 | 4.694 |
| Lower limit | 14.4281 | 10.525 | 8.384 | 5.6043 | -3.7094 | -5.1715 | -8.8713 | -0.1521 | -8.1097 | -7.0499 | 1.4929 | 10.9902 | 4.2945 | 1.2881 |
| Upper limit | 98.9502 | 55.3703 | 45.1791 | 33.7314 | 20.0926 | 30.3587 | 24.6147 | 23.6449 | 20.3397 | 16.8582 | 28.7136 | 62.4611 | 35.5951 | 10.676 |
| In May to October the change in a single month is within its own error. The average is too high whichever substation is left out (section D). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| This margin is narrower than that of the demand itself because both figures come from the same homes, so much of the sampling error cancels. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Report's method, leaving out one substation at a time, MW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Substation left out | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |   |
| 1105 | 657.024 | 582.601 | 425.252 | 323.341 | 296.941 | 394.051 | 455.577 | 420.887 | 366.688 | 259.516 | 386.531 | 512.883 | 423.441 |   |
| 1119 | 646.852 | 573.52 | 423.021 | 315.895 | 290.432 | 387.273 | 447.696 | 418.523 | 355.817 | 256.136 | 380.564 | 505.693 | 416.785 |   |
| 1205 | 632.099 | 563.042 | 406.695 | 308.85 | 283.986 | 384.002 | 442.902 | 410.669 | 354.435 | 249.503 | 372.827 | 495.083 | 408.674 |   |
| 1219 | 616.851 | 558.96 | 411.075 | 297.434 | 281.942 | 379.043 | 438.718 | 409.27 | 350.038 | 248.05 | 370.239 | 488.07 | 404.141 |   |
| 1305 | 647.811 | 573.111 | 417.624 | 314.104 | 287.935 | 387.386 | 447.683 | 415.919 | 357.914 | 255.92 | 378.094 | 506.714 | 415.851 |   |
| 1331 | 648.507 | 574.926 | 418.722 | 314.467 | 283.495 | 384.551 | 447.902 | 415.45 | 357.522 | 251.609 | 382.592 | 501.658 | 415.117 |   |
| 1407 | 645.987 | 564.957 | 421.778 | 310.802 | 287.507 | 383.613 | 446.623 | 417.803 | 357.616 | 255.186 | 378.393 | 505.996 | 414.688 |   |
| 1425 | 629.557 | 549.608 | 398.264 | 304.102 | 279.346 | 376.345 | 433.925 | 400.877 | 346.017 | 250.357 | 367.775 | 486.501 | 401.889 |   |
| 1501 | 649.105 | 572.972 | 425.853 | 316.231 | 291.36 | 389.426 | 450.707 | 419.831 | 362.308 | 257.58 | 383.714 | 510.148 | 419.103 |   |
| 1519 | 646.424 | 569.444 | 415.899 | 309.661 | 288.816 | 381.676 | 441.003 | 413.447 | 358.484 | 251.053 | 375.191 | 499.561 | 412.555 |   |
| 1537 | 633.514 | 553.824 | 407.447 | 305.887 | 278.23 | 370.221 | 426.027 | 405.021 | 351.034 | 243.013 | 362.938 | 489.249 | 402.201 |   |
| 1701 | 600.4 | 531.493 | 389.338 | 297.689 | 264.766 | 348.281 | 411.899 | 374.462 | 327.873 | 232.282 | 355.665 | 459.968 | 382.843 |   |
| 1725 | 656.288 | 577.391 | 422.188 | 318.438 | 288.647 | 387.817 | 451.33 | 417.205 | 363.815 | 254.233 | 382.043 | 509.993 | 419.116 |   |
| 1737 | 644.223 | 565.974 | 415.486 | 309.916 | 285.55 | 387.134 | 441.597 | 409.743 | 358.947 | 252.824 | 376.677 | 499.246 | 412.276 |   |
| C. Supported method, leaving out one substation at a time, MW (from sheet Sensitivity, section B) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Substation left out | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |   |
| 1105 | 598.387 | 544.154 | 397.368 | 300.577 | 285.755 | 378.473 | 441.359 | 407.781 | 359.743 | 252.565 | 370.222 | 474.445 | 400.902 |   |
| 1119 | 584.091 | 536.388 | 392.57 | 293.008 | 281.11 | 372.667 | 438.649 | 405.253 | 348.629 | 250.103 | 363.064 | 464.599 | 394.178 |   |
| 1205 | 577.317 | 535.975 | 383.693 | 291.849 | 274.368 | 367.847 | 437.082 | 399.819 | 345.146 | 243.068 | 355.177 | 465.369 | 389.726 |   |
| 1219 | 577.769 | 530.429 | 386.238 | 281.952 | 274.132 | 369.988 | 433.65 | 396.964 | 344.649 | 244.649 | 358.591 | 456.81 | 387.985 |   |
| 1305 | 591.981 | 543.369 | 394.225 | 296.421 | 281.296 | 377.304 | 440.543 | 404.883 | 351.337 | 251.663 | 363.639 | 469.842 | 397.209 |   |
| 1331 | 594.199 | 543.323 | 395.74 | 296.324 | 276.332 | 375.055 | 442.07 | 404.803 | 353.089 | 248.877 | 370.741 | 469.856 | 397.534 |   |
| 1407 | 586.805 | 531.95 | 396.323 | 290.979 | 280.45 | 371.083 | 441.409 | 407.354 | 351.815 | 251.36 | 361.599 | 467.396 | 394.877 |   |
| 1425 | 569.154 | 516.842 | 370.466 | 283.818 | 271.412 | 363.804 | 425.638 | 389.998 | 340.66 | 245.788 | 353.754 | 447.034 | 381.531 |   |
| 1501 | 588.618 | 538.288 | 396.054 | 294.889 | 282.514 | 374.265 | 440.477 | 406.104 | 354.753 | 251.597 | 367.109 | 469.839 | 397.042 |   |
| 1519 | 589.254 | 535.426 | 388.984 | 291.191 | 280.768 | 370.204 | 433.546 | 400.801 | 353.45 | 246.449 | 360.037 | 461.479 | 392.632 |   |
| 1537 | 573.77 | 519.98 | 380.199 | 285.573 | 271.04 | 357.456 | 418.443 | 392.746 | 344.322 | 236.909 | 349.498 | 452.584 | 381.877 |   |
| 1701 | 554.536 | 503.727 | 366.259 | 279.788 | 261.317 | 341.434 | 407.813 | 367.73 | 327.776 | 232.248 | 343.455 | 429.977 | 368.005 |   |
| 1725 | 590.62 | 539.551 | 390.851 | 296.028 | 278.516 | 371.64 | 440.584 | 402.498 | 354.083 | 247.304 | 363.887 | 468.454 | 395.335 |   |
| 1737 | 584.247 | 531.317 | 385.382 | 289.078 | 275.441 | 373.774 | 432.246 | 398.524 | 353.477 | 246.472 | 361.086 | 459.708 | 390.896 |   |
| D. Report less supported, MW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Substation left out | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 12-CP avg |   |
| 1105 | 58.6374 | 38.4466 | 27.8848 | 22.7635 | 11.1858 | 15.578 | 14.2178 | 13.1058 | 6.9441 | 6.9519 | 16.3091 | 38.4384 | 22.5386 |   |
| 1119 | 62.7612 | 37.1316 | 30.4508 | 22.8866 | 9.3219 | 14.606 | 9.0465 | 13.2697 | 7.1879 | 6.0334 | 17.4999 | 41.0941 | 22.6075 |   |
| 1205 | 54.7813 | 27.0663 | 23.0017 | 17.0004 | 9.618 | 16.1548 | 5.8192 | 10.8498 | 9.2888 | 6.4348 | 17.6499 | 29.7137 | 18.9482 |   |
| 1219 | 39.0826 | 28.5309 | 24.8372 | 15.482 | 7.8098 | 9.0547 | 5.0683 | 12.3061 | 5.3889 | 3.4011 | 11.6479 | 31.2597 | 16.1558 |   |
| 1305 | 55.8293 | 29.7413 | 23.3992 | 17.6837 | 6.6382 | 10.0822 | 7.1404 | 11.0364 | 6.5767 | 4.2572 | 14.4548 | 36.8723 | 18.6427 |   |
| 1331 | 54.3081 | 31.6032 | 22.9824 | 18.143 | 7.1632 | 9.4969 | 5.8318 | 10.6465 | 4.433 | 2.7324 | 11.8506 | 31.802 | 17.5828 |   |
| 1407 | 59.1821 | 33.0066 | 25.4549 | 19.8229 | 7.0567 | 12.5295 | 5.214 | 10.4488 | 5.8007 | 3.8256 | 16.7946 | 38.6006 | 19.8114 |   |
| 1425 | 60.402 | 32.7659 | 27.798 | 20.2842 | 7.9342 | 12.5407 | 8.2875 | 10.8791 | 5.356 | 4.5682 | 14.0205 | 39.4673 | 20.3586 |   |
| 1501 | 60.4866 | 34.684 | 29.7994 | 21.3423 | 8.8463 | 15.161 | 10.2303 | 13.7264 | 7.5554 | 5.9832 | 16.6047 | 40.309 | 22.0607 |   |
| 1519 | 57.1702 | 34.0184 | 26.9151 | 18.4694 | 8.0477 | 11.4725 | 7.4573 | 12.6465 | 5.0339 | 4.6042 | 15.1541 | 38.0815 | 19.9226 |   |
| 1537 | 59.7446 | 33.8443 | 27.2485 | 20.3143 | 7.1898 | 12.7654 | 7.5837 | 12.2747 | 6.7123 | 6.1045 | 13.4401 | 36.6649 | 20.3239 |   |
| 1701 | 45.864 | 27.7654 | 23.0789 | 17.9007 | 3.4489 | 6.8475 | 4.0859 | 6.7313 | 0.0963 | 0.0346 | 12.2093 | 29.9911 | 14.8378 |   |

… (183 more rows in the original file)

**Sheet: Dates**

| Retention and turnaround dates |   |   |   |
|---|---|---|---|
| Rules from AMI-DOC-017, sections 5 and 6: hourly values kept 18 full calendar months after the month recorded, then reduced to daily totals; holds need 5 working days; extracts take 10. |   |   |   |
| 2025 month | Hourly values kept through | Reduced to daily totals on | Last day to request a hold |
| 2025-01-01 | 2026-07-31 | 2026-08-01 | 2026-07-24 |
| 2025-02-01 | 2026-08-31 | 2026-09-01 | 2026-08-24 |
| 2025-03-01 | 2026-09-30 | 2026-10-01 | 2026-09-23 |
| 2025-04-01 | 2026-10-31 | 2026-11-01 | 2026-10-23 |
| 2025-05-01 | 2026-11-30 | 2026-12-01 | 2026-11-23 |
| 2025-06-01 | 2026-12-31 | 2027-01-01 | 2026-12-24 |
| 2025-07-01 | 2027-01-31 | 2027-02-01 | 2027-01-22 |
| 2025-08-01 | 2027-02-28 | 2027-03-01 | 2027-02-19 |
| 2025-09-01 | 2027-03-31 | 2027-04-01 | 2027-03-24 |
| 2025-10-01 | 2027-04-30 | 2027-05-01 | 2027-04-23 |
| 2025-11-01 | 2027-05-31 | 2027-06-01 | 2027-05-24 |
| 2025-12-01 | 2027-06-30 | 2027-07-01 | 2027-06-23 |
| Holidays are not allowed for. One hold covering all twelve months is enough. A request on 24 July takes effect only on 31 July, the last day January is kept, so send it at once and get written confirmation. |   |   |   |
| Meter list sent | Extract due (10 working days) |   |   |
| 2026-07-29 | 2026-08-12 | Planned; the Bronston and Greensburg comparison goes the same day and is due the same day |   |
| 2026-08-07 | 2026-08-21 | Latest that still leaves a week before the 28 August close. If the billing list is late, the draw can slip to this date |   |
| Wording for the requests (AMI Operations: Steven Hughes) |   |   |   |
| HOLD (send at once, no later than Friday, 24 July): "Please hold, without reduction to daily totals, the hourly interval values of every Rate RS meter for January through December 2025, until Load Research releases the hold in writing. January 2025 is due for reduction on 1 August 2026. Please … |   |   |   |
| BILLING LIST (send by Friday, 24 July, to the keeper of the billing system; the 2023 list was extract CIS-4471): "Please send Load Research a list of every account active on Rate RS at any time in 2025. For each account please give: the account number; the number of each meter in service in 2025, … |   |   |   |
| EXTRACT (send Wednesday, 29 July, with the list of 1,500 meters): "Please extract hours H01 to H24 with status for the attached 1,500 meters on these twelve dates: 22 January, 20 February, 6 March, 9 April, 15 May, 24 June, 29 July, 18 August, 4 September, 6 October, 11 November and 15 December … |   |   |   |
| COMPARISON (send Wednesday, 29 July, with the list of 40 meters): "Please compare hourly and register readings for the attached 40 meters: the residential sample sites at Bronston (substation 1701, sites R221 to R240) and Greensburg (substation 1105, sites R001 to R020). For each meter and each … |   |   |   |

**Sheet: Checks**

| Reasonableness checks |   |   |   |
|---|---|---|---|
| Column B is from this workbook; column C was computed separately in Python straight from the CSV files. |   |   |   |
| Check | Workbook | Independent | Result |
| Jan demand, MW | 582.936 | 582.936 | ok |
| Feb demand, MW | 532.204 | 532.204 | ok |
| Mar demand, MW | 387.461 | 387.461 | ok |
| Apr demand, MW | 290.825 | 290.825 | ok |
| May demand, MW | 276.746 | 276.746 | ok |
| Jun demand, MW | 368.917 | 368.917 | ok |
| Jul demand, MW | 433.798 | 433.798 | ok |
| Aug demand, MW | 398.935 | 398.935 | ok |
| Sep demand, MW | 348.773 | 348.773 | ok |
| Oct demand, MW | 246.354 | 246.354 | ok |
| Nov demand, MW | 360.139 | 360.139 | ok |
| Dec demand, MW | 461.23 | 461.23 | ok |
| Jan precision, % | 12.2712 | 12.2712 | ok |
| Feb precision, % | 13.397 | 13.397 | ok |
| Mar precision, % | 15.3838 | 15.3838 | ok |
| Apr precision, % | 13.0043 | 13.0043 | ok |
| May precision, % | 13.8643 | 13.8643 | ok |
| Jun precision, % | 16.06 | 16.06 | ok |
| Jul precision, % | 14.4205 | 14.4205 | ok |
| Aug precision, % | 16.1663 | 16.1663 | ok |
| Sep precision, % | 14.0551 | 14.0551 | ok |
| Oct precision, % | 14.6205 | 14.6205 | ok |
| Nov precision, % | 13.1118 | 13.1118 | ok |
| Dec precision, % | 15.7721 | 15.7721 | ok |
| 12-CP average, MW | 390.693 | 390.693 | ok |
| 12-CP standard error, MW | 30.2234 | 30.2234 | ok |
| Report repeated: 12-CP average | 410.638 | 410.638 | ok |
| Report repeated: independent standard error | 5.1066 | 5.1066 | ok |
| Step 1 | 394.17 | 394.17 | ok |
| Step 2 | 392.216 | 392.216 | ok |
| Step 3 | 391.301 | 391.301 | ok |
| Report less supported: 90% margin, MW | 15.6503 | 15.6503 | ok |
| Substation parts add to the report's sums (n, kW, kWh) |   |   | ok |
| Report demand repeated to the printed decimal, all months |   |   | ok |
| Substation selection repeats (14 hits, all agree) |   |   | ok |
| Weights add to the frame count |   |   | ok |
| Any CHECK above? |   |   | none |

… (8 more sheets in the original file: Cells, Readings, Residuals, Params, Frame, Log, Sites, Intervals)

## Memo\_Willis\_LR-2026-03\_Review.docx

[Open the file](output/Memo_Willis_LR-2026-03_Review.docx) · Word document, 152 KB

**Rolling Fork Power & Light Company**

Load Research, Liberty, Kentucky

**MEMORANDUM**

**Date:** 22 July 2026

**To:** Mr. Andrew Willis, Director of Rates and Regulatory Affairs

**From:** \[Name\], reviewing statistician, Load Research

**Copy:** Kenneth Novak, Load Research; Minh Thibodeaux, Cost of Service

**Subject:** Whether the residential demands in report LR-2026-03 may be filed

#### 1. Opinion

**The twelve monthly demands and their average should not be filed.** The report handled its data wrongly in three ways. Correcting these errors lowers the average from 410.6 MW to 390.7 MW. My best estimate is therefore that the report’s average is 20 MW too high (90 percent range about 4 to 36 MW). At Ms. Thibodeaux’s rate of \$0.30 million per megawatt, the report would charge the residential class about \$6 million a year too much (range about \$1 million to \$11 million). The errors are certain; only their size is an estimate, because it comes from the same 14 substations. The report’s figure does fall within the wider margin given below, but that margin covers chance in the sample, not mistakes in handling it.

The stated accuracy is also wrong. The report gives the average as within ±2.0 percent. The sample supports only **±13.7 percent, or ±54 MW (about ±\$16 million a year)**. By my calculation no month meets the Company’s standard of ±10 percent.

I have corrected the level. The precision cannot be repaired with the present sample, but a better sample can be had before the cost model closes on 28 August, at no internal charge. I need three decisions from you:

- **At once, and no later than Friday, 24 July:** have a written hold placed on the 2025 hourly meter data. Without it, the January 2025 hourly readings are erased on 1 August, and January is our highest month.

- **By Monday, 27 July:** approve a new random sample of 1,500 existing meters across the whole system.

- **By Friday, 31 July:** decline Mr. Harris’s proposal.

#### 2. Findings, in order of consequence

| **Finding**                                          | **Effect on the 12-month average**       | **\$ million a year** |
|------------------------------------------------------|------------------------------------------|-----------------------|
| 1\. Accuracy greatly overstated                      | Margin is ±54 MW, not ±8 MW              | ±16.1, not ±2.5       |
| 2\. Wrong hour read at five substations              | −16.5 MW (January −48.8, July −6.7)      | −4.9                  |
| 3\. Genuine zero readings thrown out                 | −2.0 MW                                  | −0.6                  |
| 4\. Accounts weighted incorrectly                    | −1.5 MW                                  | −0.5                  |
| **Correction, findings 2 to 4 (rounded separately)** | **−19.9 MW (90% range −4 to −36)**       | **−6.0 (−1 to −11)**  |
| 5\. Some accounts never sampled                      | Not measurable from the files; see below | —                     |
| 6\. The report’s own check proves little             | None on the figures                      | —                     |

##### Finding 1. The accuracy is greatly overstated

The program treats the 272 accounts as if each had been drawn separately from the whole class. They were not. To save crew travel, the 2023 plan drew 14 of our 81 substations and then 20 accounts at each. Homes on one substation resemble one another and differ from homes elsewhere: for each 1,000 kWh used in January, the sampled homes at Greensburg drew 1.4 kW at the peak and those at Bronston 4.6 kW. The sample therefore tells us about as much as 46 accounts drawn separately.

The program also treats the twelve months as twelve separate samples whose errors cancel. The same homes are read every month, so an error in one month tends to repeat in the next. Allowing for this alone raises ±2.0 percent to ±5.2. Allowing for the 14 substations raises it to ±13.7. Other accepted formulas give ±9.7 to ±12.7 percent; none comes near ±2. The most favorable of them would bring seven single months within ±10 percent, but it rests on only seven comparisons and I do not rely on it.

##### Finding 2. The wrong hour was read at five substations

The system peak hour is stated in Eastern time, but each meter records local time. Greensburg, Cane Valley, Center, Cumberland City and Russell Springs, with 99 of the 272 accounts, are in counties on Central time. When it is 8 a.m. in Liberty it is 7 a.m. there. The program read the hour stamped 8, which is an hour after the system peak and near the top of the morning rise in those homes. The evening peaks are affected too, but less. The county time zones are from federal rules, not our files. Our January load records confirm them directly (Figure 1). The July records, read alone, would not show the shift: the Central-time group matches best with the hour as stamped. Their only support is that the best matches for the two groups still differ by one hour. The corrections for the evening-peak months, May to October (3.3 of the 16.5 MW), therefore rest on the county time zones and the metering notes.

(picture)

**Figure 1. January peak day, 22 January 2025.** At the Central-time substations the meter stamps run an hour behind the load record. At the others they agree.

##### Finding 3. Genuine zero readings were thrown out

The program deletes every zero as a failed reading. The metering notes say otherwise: a zero with status A means the meter reported and no power was used. The report dropped 153 such readings, all from accounts drawn in the lowest usage group (under 500 kWh a month). Only 31 readings were actually missing. Removing customers who used nothing makes the rest look larger.

##### Finding 4. The accounts were weighted incorrectly

The program re-sorted the accounts into usage groups by their 2025 use, moving 66 of them, but kept the 2023 customer counts for those groups (−0.9 MW). It also gave all accounts in a group the same weight, although the plan gave them different chances of selection at different substations (−0.6 MW).

##### Finding 5. Some accounts were never sampled

Of 355 accounts drawn in 2023, 75 were passed over. Eighteen were seasonal. They stand for 3 percent of accounts but under 1 percent of energy, so even if they used nothing at the peaks, or twice the usual amount for their energy, the average would move by only 3.4 MW. The other 57 had poor signal, declined, or had no safe access to the meter. They stand for 14 percent of accounts. We have no 2025 demands for them, so their effect is unknown. For each 10 percent by which their peak use per kWh differs from the rest, the average moves by 5.1 MW. Customers added since July 2023 (net growth 3.7 percent) are also missing. **None of this is inside the ±13.7 percent.**

##### Finding 6. The report’s own check proves little

The report calls the sample representative because its average use, 1,207.5 kWh a month, is close to the class figure of 1,222.0. Monthly energy cannot show that the wrong hour was read. The closeness also depends on the faulty weights; with correct weights the sample average is 1,149.9 kWh.

**What was sound.** The 14 substations were properly drawn; I repeated the selection exactly. The program reproduces every printed figure. The peak hours and class energy agree with their sources, and the ratio method suits the purpose.

#### 3. The figures I support

| **Month**            | **Report, MW** | **Supported, MW** | **Change, MW** | **Margin, ±%** | **± MW** | **90% range, MW** |
|----------------------|----------------|-------------------|----------------|----------------|----------|-------------------|
| Jan                  | 639.6          | 582.9             | −56.7          | 12.3           | 72       | 511 to 654        |
| Feb                  | 565.2          | 532.2             | −33.0          | 13.4           | 71       | 461 to 604        |
| Mar                  | 414.2          | 387.5             | −26.7          | 15.4           | 60       | 328 to 447        |
| Apr                  | 310.5          | 290.8             | −19.7          | 13.0           | 38       | 253 to 329        |
| May                  | 284.9          | 276.7             | −8.2           | 13.9           | 38       | 238 to 315        |
| Jun                  | 381.5          | 368.9             | −12.6          | 16.1           | 59       | 310 to 428        |
| Jul                  | 441.7          | 433.8             | −7.9           | 14.4           | 63       | 371 to 496        |
| Aug                  | 410.7          | 398.9             | −11.8          | 16.2           | 64       | 334 to 463        |
| Sep                  | 354.9          | 348.8             | −6.1           | 14.1           | 49       | 300 to 398        |
| Oct                  | 251.3          | 246.4             | −4.9           | 14.6           | 36       | 210 to 282        |
| Nov                  | 375.2          | 360.1             | −15.1          | 13.1           | 47       | 313 to 407        |
| Dec                  | 498.0          | 461.2             | −36.8          | 15.8           | 73       | 388 to 534        |
| **12-month average** | **410.6**      | **390.7**         | **−19.9**      | **13.7**       | **54**   | **337 to 444**    |

These are at the customer meter and at 90 percent confidence. They put the residential share of the system average at 54.8 percent, against 57.6 percent in the report. The changes are estimates too; from May to October each is within its own sampling error. The supported figures are fit for drafting now. I would file them only if the new sample cannot be completed, and then with their margins stated. January and July, which feed the seasonal rates, are no firmer than the rest.

One point is unresolved. Bronston alone accounts for about half of the spread between substations; without it the average would be 368.0 MW. Its homes used 2.3 times an average day’s energy on our peak days, while Greensburg’s used 0.8 times. I found no error and kept both. AMI Operations should compare hourly and register readings at the two before these figures are used for filing (Section 5).

#### 4. Mr. Harris’s proposal

**I advise against it.** Adding ten accounts at each of the same 14 substations would cost about \$41,000 and cut the margin on the average by about 2 percent of itself, from ±13.7 to ±13.4. The gain in single months would be 3 to 5 percent, not the 18 percent the square root rule suggests. That rule holds only when accounts are drawn separately across the class. Our error comes from having only 14 substations: metering every home on them would still leave about ±12.9 percent. Accounts that start reading on 1 September would also miss the cost model.

**Do this instead.** Every district has recorded hourly use since November 2024, so the 2025 readings already exist for nearly every customer. AMI Operations will extract up to 1,500 meters in one request, in ten working days, at no internal charge and with no crew visits. Drawn at random across all 81 substations, 1,500 accounts should give about ±3 percent in each month and about ±2 percent on the average. These are planning figures based on the present sample. The new sample would also bring in the seasonal, poor-signal and newer accounts. Only the 212 opt-outs, and any accounts whose readings were lost, would remain outside. The draw needs a current list of every Rate RS account from the billing system; the 2023 list will not do (Section 5).

#### 5. What to do, and by when

| **By**                      | **Action**                                                                                                                                                                                                                                                                                                        | **Who**                         |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| At once; Fri 24 July latest | Send AMI Operations a written hold on all Rate RS hourly data for January to December 2025, to last until the case is closed. A hold takes five working days and January is erased on 1 August: 24 July leaves no slack.                                                                                          | You; Load Research to prepare   |
| Fri 24 July                 | Request a billing list of every account active on Rate RS in 2025, with account and meter numbers, county, substation, monthly kWh for 2025, active dates and opt-outs. List due Tuesday, 28 July.                                                                                                                | Novak                           |
| Fri 24 July                 | Withdraw LR-2026-03 from use. Put the supported figures in the cost model as placeholders.                                                                                                                                                                                                                        | Novak; Thibodeaux               |
| Mon 27 July                 | Approve the new sample of 1,500 meters.                                                                                                                                                                                                                                                                           | You                             |
| Wed 29 July                 | Draw 1,500 accounts at random from the billing list: 150, 400, 450 and 500 from the lowest to the highest usage group (workbook sheet “New sample”). Set the groups by 2025 use and the weights by 2025 account counts. Record each county’s time zone. Send the list to AMI Operations (7 August at the latest). | Novak; I will check the draw    |
| Wed 29 July                 | Ask AMI Operations to compare hourly with register readings, month by month, at the 40 Bronston and Greensburg sites.                                                                                                                                                                                             | Novak                           |
| Thu 30 July                 | Check that AMI Operations has confirmed the hold in writing. If not, press for it that day and tell you: without it there can be no new January figure.                                                                                                                                                           | Load Research                   |
| Fri 31 July                 | Tell Mr. Harris no, and release the \$41,000.                                                                                                                                                                                                                                                                     | You                             |
| Wed 12 Aug                  | Extract due. Bronston and Greensburg comparison due.                                                                                                                                                                                                                                                              | AMI Operations                  |
| Fri 21 Aug                  | New estimates complete and independently checked. Decide: file the new figures, or fall back on Section 3 with its margins stated and any error found at Bronston or Greensburg corrected.                                                                                                                        | Novak; I will check; you decide |
| Wed 26 Aug                  | Final twelve demands and average to Cost of Service, two days before the model closes on 28 August.                                                                                                                                                                                                               | Novak; Thibodeaux               |
| Fri 11 Sept                 | Corrected report issued. Testimony paragraph given to Ms. Ortega, rewritten if the new sample is used (Section 6).                                                                                                                                                                                                | Load Research; the witness      |
| Wed 30 Sept                 | Application filed.                                                                                                                                                                                                                                                                                                | You                             |

#### 6. Paragraph for testimony

This paragraph describes the present sample and the Section 3 figures. If the new sample is used, it must be rewritten, not just renumbered: the description of the sample, every figure, the statement on the 10 percent standard, and who was left out (then opt-outs and lost readings) would all change.

> “The Company estimated residential demand at the hour of each monthly system peak in 2025 from the hourly meter readings of 272 residential accounts at 14 of its 81 distribution substations. The average of the twelve monthly estimates is 390.7 megawatts. Because it comes from a sample, it is subject to sampling error. At the 90 percent confidence level the margin of error is plus or minus 54 megawatts, or 13.7 percent, which gives a range of 337 to 444 megawatts. If the sampling were repeated many times, about 90 percent of the ranges calculated in this way would contain the true value. The margins for single months run from 12 to 16 percent, so no month meets the Company’s own standard of plus or minus 10 percent. These margins do not cover differences that may exist between the accounts studied and those that were not: accounts passed over when the sample was enrolled, which represent about 17 percent of residential accounts, and accounts added since July 2023.”

Calculations are in the workbook LR-2026-03_Review_Workbook.xlsx. Its sheet “Memo trace” gives the source of each number above, calculated or quoted; sheet “Dates” has wording for the requests.
