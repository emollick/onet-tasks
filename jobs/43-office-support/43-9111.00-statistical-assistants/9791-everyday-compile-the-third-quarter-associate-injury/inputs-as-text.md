# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Delgado\_Q3\_report\_requests.eml

[Open the file](inputs/Delgado_Q3_report_requests.eml) · email, 2 KB

```
From: Joan Delgado <joan.delgado@yountharbison.com>
To: Crystal Smith <crystal.smith@yountharbison.com>
Cc: Jeffrey Ryan <jeffrey.ryan@yountharbison.com>
Date: Thu, 05 Nov 2026 08:47:12 -0500
Subject: Q3 injury report for the 11/19 meeting

Crystal,

A few things from the committee after last quarter. Nobody faulted the
numbers, but most of them told me they read the first page and then got lost
in the tables. For November could we have:

1. A first page that stands by itself. Half the room will only read that.

2. Where the company stands against the 3.9 goal for the year, and how the
   trend looks over the last couple of years, with Distribution and Retail
   shown separately. Monthly for Distribution too, please. People remember
   August and will ask if it was really out of line or just a bad month.

3. A page on Newton. Jeffrey will be asked about it and wants to know what
   the numbers do and don't say. They hired a lot of people this summer.

4. What is hurting people, and which of those injuries keep them away from
   their regular job the longest.

5. New associates. I keep hearing the first 90 days are the problem. I also
   keep hearing it's the night shift. Can we say anything about either one?

6. How the locations compare this quarter, as a picture. The full location
   table can go at the back for people who want it.

Eight pages at the most, counting the table at the back. We'll work out what
to do about it in the meeting, so no need for recommendations.

Thanks, and thank Matthew for turning the analysis around so fast.

Joan Delgado
Vice President, Safety and Loss Prevention
Chair, Safety Steering Committee
Yount-Harbison Foods, Inc.
```

## Q3\_2026\_injury\_analysis.xlsx

[Open the file](inputs/Q3_2026_injury_analysis.xlsx) · Excel workbook, 39 KB

**Sheet: NOTES**

- Associate injury analysis, third quarter 2026
- Matthew Espinoza, Risk Statistics.  Final run 11/6/2026.
- SOURCE
- Recordable cases: OSHA 300 log extract, all locations, pulled 10/30/2026. Hours: payroll hours worked, closed through September.
- Period: January 2024 through September 2026 (33 months, 11 quarters). YTD means January through September.
- MEASURES
- TRIR = recordable cases x 200,000 / hours worked. DART rate = cases with days away, restricted or transferred x 200,000 / hours worked.
- LCL/UCL on the rate tabs are 95% exact Poisson confidence limits. RR = 2026 rate / 2025 rate, with exact 95% limits and two-sided exact P (conditional binomial). A dot means not calculable.
- T4 is a u chart. Center line is the January 2024 - December 2025 average, held fixed; 2026 months are plotted against it. Limits are 3 sigma and move with each month's hours. LCL\_U is set to 0 where it computes negative.
- DAYS are calendar days away, restricted or transferred per case, counted through 10/30/2026 and capped at 180. Q3 cases with people still out will keep adding days.
- Tenure is measured at date of injury. Tenure and shift hours come from the payroll tenure file.
- THINGS TO KNOW
- Q3 2026 is preliminary. See T9 for how much past quarters have moved after first report. Q2 2026 has been restated: four cases came in late and one was reclassified to first aid.
- T2 compares 15 locations, so one result under .05 by luck alone would not be a surprise. Newton is also most of the August point on the Distribution u chart, which is why I do not read it as luck.
- The regression (separate listing) is Distribution only and runs on YTD because Q3 by itself is too thin to model. It shows association. It has nothing in it about training, volume or equipment.
- Transportation, Manufacturing and Corporate are too small to split by cause, so T5 and T6 carry Company, Distribution and Retail. Company includes everybody.
- Codes for locations, divisions, causes and body parts are on the CODES tab.

**Sheet: T1\_QUARTERLY**

| T1. Recordable and DART rates by division and quarter |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| DIV | QTR | HRS | N\_REC | TRIR | TRIR\_LCL | TRIR\_UCL | N\_DART | DART\_RATE | DART\_LCL | DART\_UCL |
| ALL | 2024Q1 | 4079607 | 92 | 4.5102 | 3.6359 | 5.5314 | 53 | 2.5983 | 1.9463 | 3.3986 |
| ALL | 2024Q2 | 4221079 | 92 | 4.3591 | 3.514 | 5.346 | 45 | 2.1322 | 1.5552 | 2.853 |
| ALL | 2024Q3 | 4231565 | 98 | 4.6319 | 3.7604 | 5.6447 | 50 | 2.3632 | 1.754 | 3.1156 |
| ALL | 2024Q4 | 4415522 | 91 | 4.1218 | 3.3186 | 5.0607 | 47 | 2.1289 | 1.5642 | 2.8309 |
| ALL | 2025Q1 | 4131754 | 95 | 4.5985 | 3.7205 | 5.6215 | 59 | 2.8559 | 2.1741 | 3.6839 |
| ALL | 2025Q2 | 4287562 | 93 | 4.3381 | 3.5014 | 5.3145 | 50 | 2.3323 | 1.7311 | 3.0749 |
| ALL | 2025Q3 | 4292125 | 91 | 4.2403 | 3.414 | 5.2062 | 60 | 2.7958 | 2.1335 | 3.5988 |
| ALL | 2025Q4 | 4464728 | 91 | 4.0764 | 3.2821 | 5.0049 | 54 | 2.419 | 1.8172 | 3.1562 |
| ALL | 2026Q1 | 4215600 | 80 | 3.7954 | 3.0095 | 4.7237 | 44 | 2.0875 | 1.5168 | 2.8024 |
| ALL | 2026Q2 | 4363151 | 82 | 3.7588 | 2.9894 | 4.6656 | 52 | 2.3836 | 1.7802 | 3.1258 |
| ALL | 2026Q3 | 4385920 | 95 | 4.332 | 3.5049 | 5.2957 | 58 | 2.6448 | 2.0083 | 3.4191 |
| DIST | 2024Q1 | 857748 | 26 | 6.0624 | 3.9602 | 8.8828 | 19 | 4.4302 | 2.6673 | 6.9183 |
| DIST | 2024Q2 | 879840 | 28 | 6.3648 | 4.2294 | 9.1989 | 18 | 4.0917 | 2.425 | 6.4666 |
| DIST | 2024Q3 | 894253 | 29 | 6.4859 | 4.3437 | 9.3148 | 15 | 3.3548 | 1.8776 | 5.5332 |
| DIST | 2024Q4 | 928074 | 25 | 5.3875 | 3.4865 | 7.953 | 14 | 3.017 | 1.6494 | 5.062 |
| DIST | 2025Q1 | 863251 | 26 | 6.0237 | 3.9349 | 8.8262 | 16 | 3.7069 | 2.1188 | 6.0198 |
| DIST | 2025Q2 | 898721 | 28 | 6.2311 | 4.1405 | 9.0056 | 16 | 3.5606 | 2.0352 | 5.7822 |
| DIST | 2025Q3 | 904380 | 27 | 5.9709 | 3.9349 | 8.6874 | 18 | 3.9806 | 2.3592 | 6.2911 |
| DIST | 2025Q4 | 941162 | 27 | 5.7376 | 3.7811 | 8.3479 | 14 | 2.975 | 1.6265 | 4.9916 |
| DIST | 2026Q1 | 887661 | 25 | 5.6328 | 3.6452 | 8.3151 | 16 | 3.605 | 2.0606 | 5.8543 |
| DIST | 2026Q2 | 929215 | 27 | 5.8114 | 3.8297 | 8.4552 | 16 | 3.4438 | 1.9684 | 5.5925 |
| DIST | 2026Q3 | 947761 | 41 | 8.652 | 6.2088 | 11.7374 | 26 | 5.4866 | 3.584 | 8.0392 |
| TRAN | 2024Q1 | 323751 | 9 | 5.5598 | 2.5423 | 10.5543 | 4 | 2.471 | 0.6733 | 6.3268 |
| TRAN | 2024Q2 | 335396 | 7 | 4.1742 | 1.6782 | 8.6004 | 4 | 2.3852 | 0.6499 | 6.1072 |
| TRAN | 2024Q3 | 337947 | 10 | 5.9181 | 2.838 | 10.8836 | 4 | 2.3672 | 0.645 | 6.0611 |
| TRAN | 2024Q4 | 351451 | 10 | 5.6907 | 2.7289 | 10.4654 | 6 | 3.4144 | 1.253 | 7.4317 |
| TRAN | 2025Q1 | 329267 | 9 | 5.4667 | 2.4997 | 10.3775 | 6 | 3.6445 | 1.3375 | 7.9325 |
| TRAN | 2025Q2 | 342391 | 8 | 4.673 | 2.0175 | 9.2077 | 5 | 2.9206 | 0.9483 | 6.8158 |
| TRAN | 2025Q3 | 343297 | 8 | 4.6607 | 2.0122 | 9.1834 | 7 | 4.0781 | 1.6396 | 8.4024 |
| TRAN | 2025Q4 | 353343 | 10 | 5.6602 | 2.7143 | 10.4094 | 7 | 3.9622 | 1.593 | 8.1636 |
| TRAN | 2026Q1 | 336414 | 9 | 5.3506 | 2.4466 | 10.157 | 6 | 3.567 | 1.309 | 7.7639 |
| TRAN | 2026Q2 | 350509 | 8 | 4.5648 | 1.9708 | 8.9945 | 5 | 2.853 | 0.9264 | 6.6579 |
| TRAN | 2026Q3 | 346635 | 8 | 4.6158 | 1.9928 | 9.095 | 6 | 3.4619 | 1.2704 | 7.535 |
| RETL | 2024Q1 | 2428317 | 52 | 4.2828 | 3.1986 | 5.6163 | 28 | 2.3061 | 1.5324 | 3.333 |
| RETL | 2024Q2 | 2522197 | 52 | 4.1234 | 3.0795 | 5.4073 | 20 | 1.5859 | 0.9687 | 2.4493 |
| RETL | 2024Q3 | 2511549 | 55 | 4.3798 | 3.2994 | 5.7009 | 30 | 2.389 | 1.6118 | 3.4104 |
| RETL | 2024Q4 | 2630678 | 51 | 3.8773 | 2.8869 | 5.098 | 23 | 1.7486 | 1.1085 | 2.6238 |
| RETL | 2025Q1 | 2464965 | 54 | 4.3814 | 3.2914 | 5.7168 | 32 | 2.5964 | 1.7759 | 3.6653 |
| RETL | 2025Q2 | 2550459 | 52 | 4.0777 | 3.0454 | 5.3474 | 27 | 2.1173 | 1.3953 | 3.0805 |
| RETL | 2025Q3 | 2547771 | 52 | 4.082 | 3.0486 | 5.353 | 33 | 2.5905 | 1.7832 | 3.638 |
| RETL | 2025Q4 | 2652464 | 50 | 3.7701 | 2.7982 | 4.9704 | 29 | 2.1866 | 1.4644 | 3.1404 |
| RETL | 2026Q1 | 2504228 | 41 | 3.2745 | 2.3498 | 4.4422 | 21 | 1.6772 | 1.0382 | 2.5637 |
| RETL | 2026Q2 | 2585208 | 42 | 3.2493 | 2.3418 | 4.392 | 26 | 2.0114 | 1.3139 | 2.9472 |
| RETL | 2026Q3 | 2591213 | 41 | 3.1645 | 2.2709 | 4.2931 | 23 | 1.7752 | 1.1253 | 2.6637 |
| MFGR | 2024Q1 | 167233 | 4 | 4.7837 | 1.3034 | 12.2483 | 1 | 1.1959 | 0.0303 | 6.6633 |
| MFGR | 2024Q2 | 171538 | 5 | 5.8296 | 1.8929 | 13.6044 | 3 | 3.4978 | 0.7213 | 10.222 |
| MFGR | 2024Q3 | 170670 | 3 | 3.5156 | 0.725 | 10.2739 | 1 | 1.1719 | 0.0297 | 6.5291 |
| MFGR | 2024Q4 | 178076 | 4 | 4.4925 | 1.224 | 11.5025 | 3 | 3.3693 | 0.6948 | 9.8467 |
| MFGR | 2025Q1 | 166938 | 5 | 5.9902 | 1.945 | 13.9792 | 4 | 4.7922 | 1.3057 | 12.2699 |
| MFGR | 2025Q2 | 175527 | 4 | 4.5577 | 1.2418 | 11.6695 | 1 | 1.1394 | 0.0288 | 6.3485 |
| MFGR | 2025Q3 | 174680 | 4 | 4.5798 | 1.2478 | 11.7261 | 2 | 2.2899 | 0.2773 | 8.2719 |
| MFGR | 2025Q4 | 184543 | 3 | 3.2513 | 0.6705 | 9.5016 | 3 | 3.2513 | 0.6705 | 9.5016 |
| MFGR | 2026Q1 | 171836 | 4 | 4.6556 | 1.2685 | 11.9202 | 1 | 1.1639 | 0.0295 | 6.4848 |
| MFGR | 2026Q2 | 175586 | 5 | 5.6952 | 1.8492 | 13.2907 | 5 | 5.6952 | 1.8492 | 13.2907 |
| MFGR | 2026Q3 | 178443 | 4 | 4.4832 | 1.2215 | 11.4788 | 2 | 2.2416 | 0.2715 | 8.0975 |
| CORP | 2024Q1 | 302558 | 1 | 0.661 | 0.0167 | 3.683 | 1 | 0.661 | 0.0167 | 3.683 |
| CORP | 2024Q2 | 312108 | 0 | 0 | 0 | 2.3638 | 0 | 0 | 0 | 2.3638 |
| CORP | 2024Q3 | 317146 | 1 | 0.6306 | 0.016 | 3.5136 | 0 | 0 | 0 | 2.3263 |

… (8 more rows in the original file)

**Sheet: T2\_Q3\_VS\_Q3**

| T2. Third quarter 2026 against third quarter 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| METRIC | LEVEL | CODE | N\_2025 | HRS\_2025 | RATE\_2025 | LCL\_2025 | UCL\_2025 | N\_2026 | HRS\_2026 | RATE\_2026 | LCL\_2026 | UCL\_2026 | RR | RR\_LCL | RR\_UCL |
| TRIR | COMPANY | ALL | 91 | 4292125 | 4.2403 | 3.414 | 5.2062 | 95 | 4385920 | 4.332 | 3.5049 | 5.2957 | 1.0216 | 0.7582 | 1.3772 |
| TRIR | DIVISION | DIST | 27 | 904380 | 5.9709 | 3.9349 | 8.6874 | 41 | 947761 | 8.652 | 6.2088 | 11.7374 | 1.449 | 0.8702 | 2.4495 |
| TRIR | DIVISION | TRAN | 8 | 343297 | 4.6607 | 2.0122 | 9.1834 | 8 | 346635 | 4.6158 | 1.9928 | 9.095 | 0.9904 | 0.324 | 3.0272 |
| TRIR | DIVISION | RETL | 52 | 2547771 | 4.082 | 3.0486 | 5.353 | 41 | 2591213 | 3.1645 | 2.2709 | 4.2931 | 0.7752 | 0.5019 | 1.1902 |
| TRIR | DIVISION | MFGR | 4 | 174680 | 4.5798 | 1.2478 | 11.7261 | 4 | 178443 | 4.4832 | 1.2215 | 11.4788 | 0.9789 | 0.1823 | 5.2557 |
| TRIR | DIVISION | CORP | 0 | 321997 | 0 | 0 | 2.2913 | 1 | 321868 | 0.6214 | 0.0157 | 3.4621 | . | . | . |
| TRIR | LOCATION | DC01 | 11 | 305931 | 7.1912 | 3.5898 | 12.867 | 10 | 311890 | 6.4125 | 3.0751 | 11.7928 | 0.8917 | 0.3395 | 2.3128 |
| TRIR | LOCATION | DC02 | 5 | 217570 | 4.5962 | 1.4924 | 10.726 | 18 | 248983 | 14.4588 | 8.5692 | 22.8512 | 3.1458 | 1.1256 | 10.8392 |
| TRIR | LOCATION | DC03 | 4 | 121666 | 6.5754 | 1.7916 | 16.8356 | 5 | 124296 | 8.0453 | 2.6123 | 18.7751 | 1.2236 | 0.2634 | 6.1662 |
| TRIR | LOCATION | DC04 | 5 | 175894 | 5.6852 | 1.846 | 13.2675 | 5 | 178642 | 5.5978 | 1.8176 | 13.0634 | 0.9846 | 0.2266 | 4.2783 |
| TRIR | LOCATION | DC05 | 2 | 83319 | 4.8008 | 0.5814 | 17.3422 | 3 | 83950 | 7.1471 | 1.4739 | 20.8869 | 1.4887 | 0.1705 | 17.8242 |
| TRIR | LOCATION | TR01 | 6 | 230846 | 5.1983 | 1.9077 | 11.3144 | 6 | 235055 | 5.1052 | 1.8735 | 11.1118 | 0.9821 | 0.2626 | 3.6736 |
| TRIR | LOCATION | TR02 | 2 | 112451 | 3.5571 | 0.4308 | 12.8495 | 2 | 111580 | 3.5849 | 0.4341 | 12.9498 | 1.0078 | 0.0731 | 13.9037 |
| TRIR | LOCATION | RT01 | 10 | 501126 | 3.991 | 1.9138 | 7.3396 | 8 | 516323 | 3.0988 | 1.3379 | 6.1059 | 0.7765 | 0.2663 | 2.185 |
| TRIR | LOCATION | RT02 | 8 | 382605 | 4.1819 | 1.8054 | 8.2399 | 6 | 390943 | 3.0695 | 1.1265 | 6.681 | 0.734 | 0.2099 | 2.4123 |
| TRIR | LOCATION | RT03 | 6 | 299339 | 4.0088 | 1.4712 | 8.7255 | 5 | 302435 | 3.3065 | 1.0736 | 7.7163 | 0.8248 | 0.1991 | 3.2437 |
| TRIR | LOCATION | RT04 | 9 | 422147 | 4.2639 | 1.9497 | 8.0942 | 7 | 434759 | 3.2202 | 1.2947 | 6.6348 | 0.7552 | 0.239 | 2.2789 |
| TRIR | LOCATION | RT05 | 11 | 587737 | 3.7432 | 1.8686 | 6.6976 | 9 | 587698 | 3.0628 | 1.4005 | 5.8141 | 0.8182 | 0.2997 | 2.1719 |
| TRIR | LOCATION | RT06 | 8 | 354817 | 4.5094 | 1.9468 | 8.8853 | 6 | 359055 | 3.3421 | 1.2265 | 7.2744 | 0.7411 | 0.212 | 2.4358 |
| TRIR | LOCATION | MF01 | 4 | 174680 | 4.5798 | 1.2478 | 11.7261 | 4 | 178443 | 4.4832 | 1.2215 | 11.4788 | 0.9789 | 0.1823 | 5.2557 |
| TRIR | LOCATION | CO01 | 0 | 321997 | 0 | 0 | 2.2913 | 1 | 321868 | 0.6214 | 0.0157 | 3.4621 | . | . | . |
| DART | COMPANY | ALL | 60 | 4292125 | 2.7958 | 2.1335 | 3.5988 | 58 | 4385920 | 2.6448 | 2.0083 | 3.4191 | 0.946 | 0.6479 | 1.3804 |
| DART | DIVISION | DIST | 18 | 904380 | 3.9806 | 2.3592 | 6.2911 | 26 | 947761 | 5.4866 | 3.584 | 8.0392 | 1.3783 | 0.7272 | 2.6688 |
| DART | DIVISION | TRAN | 7 | 343297 | 4.0781 | 1.6396 | 8.4024 | 6 | 346635 | 3.4619 | 1.2704 | 7.535 | 0.8489 | 0.2357 | 2.9499 |
| DART | DIVISION | RETL | 33 | 2547771 | 2.5905 | 1.7832 | 3.638 | 23 | 2591213 | 1.7752 | 1.1253 | 2.6637 | 0.6853 | 0.3842 | 1.2029 |
| DART | DIVISION | MFGR | 2 | 174680 | 2.2899 | 0.2773 | 8.2719 | 2 | 178443 | 2.2416 | 0.2715 | 8.0975 | 0.9789 | 0.071 | 13.505 |
| DART | DIVISION | CORP | 0 | 321997 | 0 | 0 | 2.2913 | 1 | 321868 | 0.6214 | 0.0157 | 3.4621 | . | . | . |

… (more columns in the original file)

**Sheet: T3\_YTD\_VS\_YTD**

| T3. January-September 2026 against January-September 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| METRIC | LEVEL | CODE | N\_2025 | HRS\_2025 | RATE\_2025 | LCL\_2025 | UCL\_2025 | N\_2026 | HRS\_2026 | RATE\_2026 | LCL\_2026 | UCL\_2026 | RR | RR\_LCL | RR\_UCL |
| TRIR | COMPANY | ALL | 279 | 12711441 | 4.3897 | 3.8897 | 4.9362 | 257 | 12964671 | 3.9646 | 3.4947 | 4.4801 | 0.9032 | 0.7594 | 1.0738 |
| TRIR | DIVISION | DIST | 81 | 2666352 | 6.0757 | 4.825 | 7.5516 | 93 | 2764637 | 6.7278 | 5.4302 | 8.242 | 1.1073 | 0.8132 | 1.5105 |
| TRIR | DIVISION | TRAN | 25 | 1014955 | 4.9263 | 3.1881 | 7.2722 | 25 | 1033558 | 4.8377 | 3.1307 | 7.1413 | 0.982 | 0.5411 | 1.7821 |
| TRIR | DIVISION | RETL | 158 | 7563195 | 4.1781 | 3.552 | 4.8828 | 124 | 7680649 | 3.2289 | 2.6856 | 3.8498 | 0.7728 | 0.6059 | 0.9839 |
| TRIR | DIVISION | MFGR | 13 | 517145 | 5.0276 | 2.677 | 8.5974 | 13 | 525865 | 4.9442 | 2.6326 | 8.4548 | 0.9834 | 0.42 | 2.3026 |
| TRIR | DIVISION | CORP | 2 | 949794 | 0.4211 | 0.051 | 1.5213 | 2 | 959962 | 0.4167 | 0.0505 | 1.5052 | 0.9894 | 0.0717 | 13.6498 |
| TRIR | LOCATION | DC01 | 29 | 904040 | 6.4156 | 4.2967 | 9.2139 | 27 | 921851 | 5.8578 | 3.8603 | 8.5228 | 0.913 | 0.5201 | 1.5979 |
| TRIR | LOCATION | DC02 | 18 | 637176 | 5.6499 | 3.3485 | 8.9293 | 33 | 700916 | 9.4162 | 6.4817 | 13.2239 | 1.6666 | 0.9115 | 3.1437 |
| TRIR | LOCATION | DC03 | 13 | 361572 | 7.1908 | 3.8288 | 12.2965 | 12 | 368709 | 6.5092 | 3.3634 | 11.3703 | 0.9052 | 0.3775 | 2.1518 |
| TRIR | LOCATION | DC04 | 14 | 518358 | 5.4017 | 2.9531 | 9.0631 | 15 | 525911 | 5.7044 | 3.1927 | 9.4085 | 1.056 | 0.4752 | 2.3613 |
| TRIR | LOCATION | DC05 | 7 | 245206 | 5.7095 | 2.2955 | 11.7637 | 6 | 247250 | 4.8534 | 1.7811 | 10.5638 | 0.8501 | 0.236 | 2.954 |
| TRIR | LOCATION | TR01 | 17 | 686965 | 4.9493 | 2.8832 | 7.9243 | 18 | 702426 | 5.1251 | 3.0375 | 8.0999 | 1.0355 | 0.5036 | 2.1383 |
| TRIR | LOCATION | TR02 | 8 | 327990 | 4.8782 | 2.1061 | 9.612 | 7 | 331132 | 4.2279 | 1.6998 | 8.7111 | 0.8667 | 0.2675 | 2.7352 |
| TRIR | LOCATION | RT01 | 31 | 1502643 | 4.1261 | 2.8035 | 5.8566 | 25 | 1527571 | 3.2732 | 2.1182 | 4.8318 | 0.7933 | 0.4491 | 1.3883 |
| TRIR | LOCATION | RT02 | 23 | 1131496 | 4.0654 | 2.5771 | 6.1001 | 19 | 1156396 | 3.2861 | 1.9784 | 5.1316 | 0.8083 | 0.4163 | 1.5516 |
| TRIR | LOCATION | RT03 | 19 | 885657 | 4.2906 | 2.5832 | 6.7003 | 14 | 900998 | 3.1077 | 1.699 | 5.2141 | 0.7243 | 0.336 | 1.5236 |
| TRIR | LOCATION | RT04 | 28 | 1254772 | 4.463 | 2.9656 | 6.4502 | 21 | 1280674 | 3.2795 | 2.0301 | 5.0131 | 0.7348 | 0.3967 | 1.3414 |
| TRIR | LOCATION | RT05 | 34 | 1743384 | 3.9005 | 2.7012 | 5.4505 | 26 | 1757242 | 2.9592 | 1.933 | 4.3359 | 0.7587 | 0.4372 | 1.3023 |
| TRIR | LOCATION | RT06 | 23 | 1045243 | 4.4009 | 2.7898 | 6.6035 | 19 | 1057768 | 3.5925 | 2.1629 | 5.6101 | 0.8163 | 0.4204 | 1.567 |
| TRIR | LOCATION | MF01 | 13 | 517145 | 5.0276 | 2.677 | 8.5974 | 13 | 525865 | 4.9442 | 2.6326 | 8.4548 | 0.9834 | 0.42 | 2.3026 |
| TRIR | LOCATION | CO01 | 2 | 949794 | 0.4211 | 0.051 | 1.5213 | 2 | 959962 | 0.4167 | 0.0505 | 1.5052 | 0.9894 | 0.0717 | 13.6498 |
| DART | COMPANY | ALL | 169 | 12711441 | 2.659 | 2.2732 | 3.0915 | 154 | 12964671 | 2.3757 | 2.0153 | 2.7819 | 0.8934 | 0.7135 | 1.1181 |
| DART | DIVISION | DIST | 50 | 2666352 | 3.7504 | 2.7837 | 4.9445 | 58 | 2764637 | 4.1958 | 3.1861 | 5.4241 | 1.1188 | 0.7532 | 1.6671 |
| DART | DIVISION | TRAN | 18 | 1014955 | 3.547 | 2.1022 | 5.6057 | 17 | 1033558 | 3.2896 | 1.9163 | 5.267 | 0.9274 | 0.4491 | 1.9072 |
| DART | DIVISION | RETL | 92 | 7563195 | 2.4328 | 1.9612 | 2.9837 | 70 | 7680649 | 1.8228 | 1.4209 | 2.303 | 0.7492 | 0.5411 | 1.0336 |
| DART | DIVISION | MFGR | 7 | 517145 | 2.7072 | 1.0884 | 5.5778 | 8 | 525865 | 3.0426 | 1.3136 | 5.9951 | 1.1239 | 0.3561 | 3.6408 |
| DART | DIVISION | CORP | 2 | 949794 | 0.4211 | 0.051 | 1.5213 | 1 | 959962 | 0.2083 | 0.0053 | 1.1608 | 0.4947 | 0.0084 | 9.5028 |

… (more columns in the original file)

**Sheet: T4\_MONTHLY\_U**

| T4. Monthly recordable rate, u chart |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| DIV | MONTH | HRS | N\_REC | U\_RATE | CL | LCL\_U | UCL\_U | SIGNAL |
| ALL | 2024-01 | 1355034 | 26 | 3.8375 | 4.3547 | 1.9496 | 6.7599 |   |
| ALL | 2024-02 | 1322405 | 27 | 4.0835 | 4.3547 | 1.9201 | 6.7893 |   |
| ALL | 2024-03 | 1402168 | 39 | 5.5628 | 4.3547 | 1.9903 | 6.7191 |   |
| ALL | 2024-04 | 1401805 | 41 | 5.8496 | 4.3547 | 1.99 | 6.7194 |   |
| ALL | 2024-05 | 1406348 | 34 | 4.8352 | 4.3547 | 1.9939 | 6.7156 |   |
| ALL | 2024-06 | 1412926 | 17 | 2.4064 | 4.3547 | 1.9994 | 6.7101 |   |
| ALL | 2024-07 | 1408817 | 32 | 4.5428 | 4.3547 | 1.9959 | 6.7135 |   |
| ALL | 2024-08 | 1405904 | 23 | 3.2719 | 4.3547 | 1.9935 | 6.7159 |   |
| ALL | 2024-09 | 1416844 | 43 | 6.0698 | 4.3547 | 2.0026 | 6.7068 |   |
| ALL | 2024-10 | 1420848 | 28 | 3.9413 | 4.3547 | 2.0059 | 6.7035 |   |
| ALL | 2024-11 | 1495831 | 25 | 3.3426 | 4.3547 | 2.0656 | 6.6439 |   |
| ALL | 2024-12 | 1498843 | 38 | 5.0706 | 4.3547 | 2.0679 | 6.6416 |   |
| ALL | 2025-01 | 1375438 | 33 | 4.7985 | 4.3547 | 1.9675 | 6.742 |   |
| ALL | 2025-02 | 1334283 | 25 | 3.7473 | 4.3547 | 1.9309 | 6.7785 |   |
| ALL | 2025-03 | 1422033 | 37 | 5.2038 | 4.3547 | 2.0069 | 6.7025 |   |
| ALL | 2025-04 | 1430606 | 29 | 4.0542 | 4.3547 | 2.014 | 6.6955 |   |
| ALL | 2025-05 | 1426831 | 31 | 4.3453 | 4.3547 | 2.0109 | 6.6986 |   |
| ALL | 2025-06 | 1430125 | 33 | 4.615 | 4.3547 | 2.0136 | 6.6959 |   |
| ALL | 2025-07 | 1428977 | 29 | 4.0588 | 4.3547 | 2.0126 | 6.6968 |   |
| ALL | 2025-08 | 1430798 | 33 | 4.6128 | 4.3547 | 2.0141 | 6.6953 |   |
| ALL | 2025-09 | 1432350 | 29 | 4.0493 | 4.3547 | 2.0154 | 6.694 |   |
| ALL | 2025-10 | 1433399 | 23 | 3.2092 | 4.3547 | 2.0162 | 6.6932 |   |
| ALL | 2025-11 | 1514859 | 30 | 3.9608 | 4.3547 | 2.08 | 6.6294 |   |
| ALL | 2025-12 | 1516470 | 38 | 5.0116 | 4.3547 | 2.0812 | 6.6282 |   |
| ALL | 2026-01 | 1400953 | 17 | 2.4269 | 4.3547 | 1.9893 | 6.7201 |   |
| ALL | 2026-02 | 1364531 | 35 | 5.13 | 4.3547 | 1.958 | 6.7515 |   |
| ALL | 2026-03 | 1450116 | 28 | 3.8618 | 4.3547 | 2.0298 | 6.6797 |   |
| ALL | 2026-04 | 1449666 | 28 | 3.863 | 4.3547 | 2.0294 | 6.68 |   |
| ALL | 2026-05 | 1454874 | 22 | 3.0243 | 4.3547 | 2.0336 | 6.6759 |   |
| ALL | 2026-06 | 1458611 | 32 | 4.3877 | 4.3547 | 2.0365 | 6.6729 |   |
| ALL | 2026-07 | 1460968 | 26 | 3.5593 | 4.3547 | 2.0384 | 6.671 |   |
| ALL | 2026-08 | 1463215 | 47 | 6.4242 | 4.3547 | 2.0402 | 6.6692 |   |
| ALL | 2026-09 | 1461737 | 22 | 3.0101 | 4.3547 | 2.039 | 6.6704 |   |
| DIST | 2024-01 | 286687 | 9 | 6.2786 | 6.0273 | 0 | 12.1789 |   |
| DIST | 2024-02 | 277337 | 7 | 5.048 | 6.0273 | 0 | 12.2818 |   |
| DIST | 2024-03 | 293724 | 10 | 6.8091 | 6.0273 | 0 | 12.1048 |   |
| DIST | 2024-04 | 291095 | 11 | 7.5577 | 6.0273 | 0 | 12.1322 |   |
| DIST | 2024-05 | 294512 | 15 | 10.1863 | 6.0273 | 0 | 12.0967 |   |
| DIST | 2024-06 | 294233 | 2 | 1.3595 | 6.0273 | 0 | 12.0995 |   |
| DIST | 2024-07 | 297365 | 13 | 8.7435 | 6.0273 | 0 | 12.0675 |   |
| DIST | 2024-08 | 298064 | 7 | 4.697 | 6.0273 | 0 | 12.0604 |   |
| DIST | 2024-09 | 298824 | 9 | 6.0236 | 6.0273 | 0.0018 | 12.0527 |   |
| DIST | 2024-10 | 296365 | 7 | 4.7239 | 6.0273 | 0 | 12.0777 |   |
| DIST | 2024-11 | 313460 | 5 | 3.1902 | 6.0273 | 0.1442 | 11.9104 |   |
| DIST | 2024-12 | 318249 | 13 | 8.1697 | 6.0273 | 0.1886 | 11.8659 |   |
| DIST | 2025-01 | 288329 | 9 | 6.2429 | 6.0273 | 0 | 12.1614 |   |
| DIST | 2025-02 | 279385 | 6 | 4.2951 | 6.0273 | 0 | 12.2588 |   |
| DIST | 2025-03 | 295537 | 11 | 7.4441 | 6.0273 | 0 | 12.0861 |   |
| DIST | 2025-04 | 298916 | 7 | 4.6836 | 6.0273 | 0.0028 | 12.0518 |   |
| DIST | 2025-05 | 299019 | 11 | 7.3574 | 6.0273 | 0.0038 | 12.0507 |   |
| DIST | 2025-06 | 300786 | 10 | 6.6492 | 6.0273 | 0.0215 | 12.033 |   |
| DIST | 2025-07 | 301930 | 9 | 5.9616 | 6.0273 | 0.0329 | 12.0216 |   |
| DIST | 2025-08 | 299995 | 6 | 4.0001 | 6.0273 | 0.0136 | 12.0409 |   |
| DIST | 2025-09 | 302455 | 12 | 7.9351 | 6.0273 | 0.0381 | 12.0164 |   |
| DIST | 2025-10 | 301610 | 8 | 5.3049 | 6.0273 | 0.0297 | 12.0248 |   |
| DIST | 2025-11 | 321869 | 8 | 4.971 | 6.0273 | 0.2215 | 11.833 |   |
| DIST | 2025-12 | 317683 | 11 | 6.9251 | 6.0273 | 0.1834 | 11.8711 |   |
| DIST | 2026-01 | 293652 | 6 | 4.0865 | 6.0273 | 0 | 12.1055 |   |

… (8 more rows in the original file)

**Sheet: T5\_CAUSE**

| T5. Recordable cases by cause |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| DAYS\_MEDIAN is per DART case. Days not shown for 2025: those cases have had a year longer to accumulate. |   |   |   |   |   |   |   |
| DIV | PERIOD | CAUSE | N\_REC | PCT | N\_DART | DAYS\_TOTAL | DAYS\_MEDIAN |
| ALL | 2026Q3 | OEX | 32 | 33.6842 | 23 | 625 | 28 |
| ALL | 2026Q3 | STK | 17 | 17.8947 | 10 | 125 | 12 |
| ALL | 2026Q3 | FSL | 14 | 14.7368 | 8 | 206 | 16.5 |
| ALL | 2026Q3 | CUT | 8 | 8.4211 | 3 | 27 | 10 |
| ALL | 2026Q3 | PIE | 5 | 5.2632 | 5 | 76 | 9 |
| ALL | 2026Q3 | FTL | 5 | 5.2632 | 3 | 89 | 15 |
| ALL | 2026Q3 | REP | 5 | 5.2632 | 2 | 51 | 25.5 |
| ALL | 2026Q3 | MVA | 1 | 1.0526 | 1 | 9 | 9 |
| ALL | 2026Q3 | TMP | 4 | 4.2105 | 0 | 0 | . |
| ALL | 2026Q3 | OTH | 4 | 4.2105 | 3 | 59 | 21 |
| ALL | YTD2026 | OEX | 89 | 34.6304 | 63 | 1770 | 27 |
| ALL | YTD2026 | STK | 39 | 15.1751 | 24 | 289 | 11 |
| ALL | YTD2026 | FSL | 44 | 17.1206 | 23 | 486 | 12 |
| ALL | YTD2026 | CUT | 30 | 11.6732 | 9 | 100 | 10 |
| ALL | YTD2026 | PIE | 12 | 4.6693 | 10 | 277 | 26 |
| ALL | YTD2026 | FTL | 8 | 3.1128 | 6 | 160 | 22 |
| ALL | YTD2026 | REP | 12 | 4.6693 | 8 | 165 | 14 |
| ALL | YTD2026 | MVA | 2 | 0.7782 | 2 | 18 | 9 |
| ALL | YTD2026 | TMP | 9 | 3.5019 | 1 | 48 | 48 |
| ALL | YTD2026 | OTH | 12 | 4.6693 | 8 | 121 | 9.5 |
| ALL | YTD2025 | OEX | 91 | 32.6165 | 68 | . | . |
| ALL | YTD2025 | STK | 35 | 12.5448 | 19 | . | . |
| ALL | YTD2025 | FSL | 49 | 17.5627 | 28 | . | . |
| ALL | YTD2025 | CUT | 39 | 13.9785 | 13 | . | . |
| ALL | YTD2025 | PIE | 12 | 4.3011 | 9 | . | . |
| ALL | YTD2025 | FTL | 15 | 5.3763 | 9 | . | . |
| ALL | YTD2025 | REP | 11 | 3.9427 | 10 | . | . |
| ALL | YTD2025 | MVA | 4 | 1.4337 | 3 | . | . |
| ALL | YTD2025 | TMP | 14 | 5.0179 | 6 | . | . |
| ALL | YTD2025 | OTH | 9 | 3.2258 | 4 | . | . |
| DIST | 2026Q3 | OEX | 17 | 41.4634 | 12 | 380 | 28 |
| DIST | 2026Q3 | STK | 4 | 9.7561 | 2 | 12 | 6 |
| DIST | 2026Q3 | FSL | 3 | 7.3171 | 2 | 80 | 40 |
| DIST | 2026Q3 | CUT | 3 | 7.3171 | 1 | 10 | 10 |
| DIST | 2026Q3 | PIE | 5 | 12.1951 | 5 | 76 | 9 |
| DIST | 2026Q3 | FTL | 2 | 4.878 | 1 | 15 | 15 |
| DIST | 2026Q3 | REP | 2 | 4.878 | 1 | 37 | 37 |
| DIST | 2026Q3 | MVA | 0 | 0 | 0 | 0 | . |
| DIST | 2026Q3 | TMP | 3 | 7.3171 | 0 | 0 | . |
| DIST | 2026Q3 | OTH | 2 | 4.878 | 2 | 29 | 14.5 |
| DIST | YTD2026 | OEX | 41 | 44.086 | 28 | 818 | 27 |
| DIST | YTD2026 | STK | 12 | 12.9032 | 8 | 97 | 13 |
| DIST | YTD2026 | FSL | 7 | 7.5269 | 2 | 80 | 40 |
| DIST | YTD2026 | CUT | 6 | 6.4516 | 2 | 17 | 8.5 |
| DIST | YTD2026 | PIE | 9 | 9.6774 | 8 | 231 | 26 |
| DIST | YTD2026 | FTL | 4 | 4.3011 | 3 | 63 | 21 |
| DIST | YTD2026 | REP | 3 | 3.2258 | 2 | 50 | 25 |
| DIST | YTD2026 | MVA | 0 | 0 | 0 | 0 | . |
| DIST | YTD2026 | TMP | 5 | 5.3763 | 1 | 48 | 48 |
| DIST | YTD2026 | OTH | 6 | 6.4516 | 4 | 69 | 14.5 |
| DIST | YTD2025 | OEX | 36 | 44.4444 | 25 | . | . |
| DIST | YTD2025 | STK | 12 | 14.8148 | 8 | . | . |
| DIST | YTD2025 | FSL | 7 | 8.642 | 4 | . | . |
| DIST | YTD2025 | CUT | 3 | 3.7037 | 0 | . | . |
| DIST | YTD2025 | PIE | 9 | 11.1111 | 7 | . | . |
| DIST | YTD2025 | FTL | 4 | 4.9383 | 2 | . | . |
| DIST | YTD2025 | REP | 2 | 2.4691 | 2 | . | . |

… (33 more rows in the original file)

**Sheet: T6\_BODY\_PART**

| T6. Recordable cases by body part |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| DIV | PERIOD | BODYPART | N\_REC | PCT | N\_DART | DAYS\_TOTAL | DAYS\_MEDIAN |
| ALL | 2026Q3 | BACK | 19 | 20 | 12 | 243 | 18.5 |
| ALL | 2026Q3 | SHLD | 14 | 14.7368 | 9 | 234 | 29 |
| ALL | 2026Q3 | HAND | 20 | 21.0526 | 9 | 108 | 10 |
| ALL | 2026Q3 | KNLG | 10 | 10.5263 | 8 | 199 | 17.5 |
| ALL | 2026Q3 | FTAN | 10 | 10.5263 | 4 | 68 | 17 |
| ALL | 2026Q3 | ARMW | 14 | 14.7368 | 10 | 226 | 20.5 |
| ALL | 2026Q3 | HEAD | 2 | 2.1053 | 1 | 8 | 8 |
| ALL | 2026Q3 | MULT | 6 | 6.3158 | 5 | 181 | 30 |
| ALL | YTD2026 | BACK | 53 | 20.6226 | 31 | 800 | 22 |
| ALL | YTD2026 | SHLD | 39 | 15.1751 | 26 | 610 | 17 |
| ALL | YTD2026 | HAND | 59 | 22.9572 | 29 | 427 | 12 |
| ALL | YTD2026 | KNLG | 26 | 10.1167 | 20 | 431 | 17 |
| ALL | YTD2026 | FTAN | 28 | 10.8949 | 16 | 327 | 15.5 |
| ALL | YTD2026 | ARMW | 29 | 11.284 | 18 | 431 | 17.5 |
| ALL | YTD2026 | HEAD | 8 | 3.1128 | 3 | 49 | 8 |
| ALL | YTD2026 | MULT | 15 | 5.8366 | 11 | 359 | 23 |
| ALL | YTD2025 | BACK | 55 | 19.7133 | 37 | . | . |
| ALL | YTD2025 | SHLD | 40 | 14.3369 | 27 | . | . |
| ALL | YTD2025 | HAND | 57 | 20.4301 | 22 | . | . |
| ALL | YTD2025 | KNLG | 43 | 15.4122 | 27 | . | . |
| ALL | YTD2025 | FTAN | 28 | 10.0358 | 16 | . | . |
| ALL | YTD2025 | ARMW | 33 | 11.828 | 25 | . | . |
| ALL | YTD2025 | HEAD | 14 | 5.0179 | 9 | . | . |
| ALL | YTD2025 | MULT | 9 | 3.2258 | 6 | . | . |
| DIST | 2026Q3 | BACK | 6 | 14.6341 | 4 | 136 | 28.5 |
| DIST | 2026Q3 | SHLD | 7 | 17.0732 | 5 | 156 | 29 |
| DIST | 2026Q3 | HAND | 9 | 21.9512 | 4 | 46 | 7.5 |
| DIST | 2026Q3 | KNLG | 5 | 12.1951 | 5 | 75 | 13 |
| DIST | 2026Q3 | FTAN | 4 | 9.7561 | 2 | 20 | 10 |
| DIST | 2026Q3 | ARMW | 5 | 12.1951 | 3 | 108 | 37 |
| DIST | 2026Q3 | HEAD | 2 | 4.878 | 1 | 8 | 8 |
| DIST | 2026Q3 | MULT | 3 | 7.3171 | 2 | 90 | 45 |
| DIST | YTD2026 | BACK | 19 | 20.4301 | 12 | 364 | 27 |
| DIST | YTD2026 | SHLD | 15 | 16.129 | 9 | 194 | 16 |
| DIST | YTD2026 | HAND | 19 | 20.4301 | 9 | 186 | 30 |
| DIST | YTD2026 | KNLG | 12 | 12.9032 | 11 | 222 | 21 |
| DIST | YTD2026 | FTAN | 10 | 10.7527 | 7 | 189 | 17 |
| DIST | YTD2026 | ARMW | 9 | 9.6774 | 6 | 212 | 40 |
| DIST | YTD2026 | HEAD | 4 | 4.3011 | 2 | 16 | 8 |
| DIST | YTD2026 | MULT | 5 | 5.3763 | 2 | 90 | 45 |
| DIST | YTD2025 | BACK | 20 | 24.6914 | 13 | . | . |
| DIST | YTD2025 | SHLD | 13 | 16.0494 | 8 | . | . |
| DIST | YTD2025 | HAND | 9 | 11.1111 | 4 | . | . |
| DIST | YTD2025 | KNLG | 12 | 14.8148 | 9 | . | . |
| DIST | YTD2025 | FTAN | 11 | 13.5802 | 6 | . | . |
| DIST | YTD2025 | ARMW | 8 | 9.8765 | 5 | . | . |
| DIST | YTD2025 | HEAD | 4 | 4.9383 | 3 | . | . |
| DIST | YTD2025 | MULT | 4 | 4.9383 | 2 | . | . |
| RETL | 2026Q3 | BACK | 10 | 24.3902 | 6 | 83 | 13.5 |
| RETL | 2026Q3 | SHLD | 5 | 12.1951 | 3 | 48 | 13 |
| RETL | 2026Q3 | HAND | 10 | 24.3902 | 5 | 62 | 12 |
| RETL | 2026Q3 | KNLG | 4 | 9.7561 | 2 | 92 | 46 |
| RETL | 2026Q3 | FTAN | 4 | 9.7561 | 1 | 19 | 19 |
| RETL | 2026Q3 | ARMW | 6 | 14.6341 | 4 | 80 | 21.5 |
| RETL | 2026Q3 | HEAD | 0 | 0 | 0 | 0 | . |
| RETL | 2026Q3 | MULT | 2 | 4.878 | 2 | 31 | 15.5 |
| RETL | YTD2026 | BACK | 27 | 21.7742 | 15 | 318 | 22 |
| RETL | YTD2026 | SHLD | 17 | 13.7097 | 12 | 307 | 15.5 |

… (14 more rows in the original file)

**Sheet: T7\_TENURE\_SHIFT**

| T7. Recordable rates by length of service and shift, YTD 2026 (unadjusted) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| DIV | FACTOR | LEVEL | HRS | PCT\_HRS | N\_REC | TRIR | LCL | UCL |
| ALL | TENURE | T1 | 1178290 | 9.0885 | 66 | 11.2027 | 8.6641 | 14.2525 |
| ALL | TENURE | T2 | 2227019 | 17.1776 | 53 | 4.7597 | 3.5654 | 6.2258 |
| ALL | TENURE | T3 | 4544460 | 35.0526 | 69 | 3.0367 | 2.3627 | 3.8431 |
| ALL | TENURE | T4 | 5014902 | 38.6813 | 69 | 2.7518 | 2.1411 | 3.4826 |
| DIST | TENURE | T1 | 284946 | 10.3068 | 23 | 16.1434 | 10.2335 | 24.223 |
| DIST | TENURE | T2 | 457576 | 16.551 | 22 | 9.6159 | 6.0262 | 14.5586 |
| DIST | TENURE | T3 | 975169 | 35.2729 | 26 | 5.3324 | 3.4833 | 7.8132 |
| DIST | TENURE | T4 | 1046946 | 37.8692 | 22 | 4.2027 | 2.6338 | 6.3629 |
| DIST | SHIFT | DAY | 1319997 | 47.7458 | 37 | 5.6061 | 3.9472 | 7.7272 |
| DIST | SHIFT | EVE | 779643 | 28.2006 | 26 | 6.6697 | 4.3569 | 9.7727 |
| DIST | SHIFT | NGT | 664997 | 24.0537 | 30 | 9.0226 | 6.0875 | 12.8803 |
| RETL | TENURE | T1 | 766781 | 9.9833 | 33 | 8.6074 | 5.9249 | 12.088 |
| RETL | TENURE | T2 | 1472842 | 19.176 | 26 | 3.5306 | 2.3063 | 5.1731 |
| RETL | TENURE | T3 | 2690335 | 35.0274 | 28 | 2.0815 | 1.3832 | 3.0084 |
| RETL | TENURE | T4 | 2750691 | 35.8133 | 37 | 2.6902 | 1.8942 | 3.7081 |

**Sheet: T8\_NEWTON**

| T8. Newton Perishables DC (DC02), third quarter by length of service |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TENURE | HRS\_2025Q3 | PCT\_HRS\_25 | N\_2025Q3 | TRIR\_2025Q3 | HRS\_2026Q3 | PCT\_HRS\_26 | N\_2026Q3 | TRIR\_2026Q3 | LCL\_2026 | UCL\_2026 | RR | RR\_LCL | RR\_UCL | P |
| UNDER 90 DAYS | 17173 | 7.8931 | 1 | 11.6462 | 53384 | 21.4408 | 9 | 33.718 | 15.418 | 64.0072 | 2.8952 | 0.4012 | 126.899 | 0.4681 |
| 90 DAYS AND OVER | 200397 | 92.1069 | 4 | 3.9921 | 195599 | 78.5592 | 9 | 9.2025 | 4.208 | 17.4692 | 2.3052 | 0.6434 | 10.2439 | 0.1747 |
| ALL | 217570 | 100 | 5 | 4.5962 | 248983 | 100 | 18 | 14.4588 | 8.5692 | 22.8512 | 3.1458 | 1.1256 | 10.8392 | 0.0201 |
| Newton by month, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MONTH | HRS | N\_REC | TRIR |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01 | 73108 | 1 | 2.7357 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02 | 69246 | 3 | 8.6648 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03 | 75682 | 3 | 7.9279 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04 | 78819 | 3 | 7.6124 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05 | 76965 | 1 | 2.5986 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-06 | 78113 | 4 | 10.2416 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-07 | 83624 | 4 | 9.5666 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-08 | 82054 | 10 | 24.3742 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09 | 83305 | 4 | 9.6033 |   |   |   |   |   |   |   |   |   |   |   |
| Newton by cause, third quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CAUSE | N\_2025Q3 | N\_2026Q3 |   |   |   |   |   |   |   |   |   |   |   |   |
| OEX | 1 | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| STK | 1 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| FSL | 1 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| CUT | 0 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| PIE | 2 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| FTL | 0 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| REP | 0 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| TMP | 0 | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| OTH | 0 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: T9\_REVISIONS**

| T9. Recordable cases as first reported and as they stand now |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| First reported = count in that quarter's published report. Now = 10/30/2026 extract. |   |   |   |   |   |   |   |
| DIV | QTR | N\_FIRST | N\_NOW | CHANGE | PCT\_CHANGE | TRIR\_FIRST | TRIR\_NOW |
| ALL | 2025Q1 | 92 | 95 | 3 | 3.2609 | 4.4533 | 4.5985 |
| ALL | 2025Q2 | 91 | 93 | 2 | 2.1978 | 4.2448 | 4.3381 |
| ALL | 2025Q3 | 87 | 91 | 4 | 4.5977 | 4.0539 | 4.2403 |
| ALL | 2025Q4 | 89 | 91 | 2 | 2.2472 | 3.9868 | 4.0764 |
| ALL | 2026Q1 | 77 | 80 | 3 | 3.8961 | 3.6531 | 3.7954 |
| ALL | 2026Q2 | 79 | 82 | 3 | 3.7975 | 3.6212 | 3.7588 |
| DIST | 2026Q2 | 26 | 27 | 1 | 3.8462 | 5.5961 | 5.8114 |
| TRAN | 2026Q2 | 7 | 8 | 1 | 14.2857 | 3.9942 | 4.5648 |
| RETL | 2026Q2 | 41 | 42 | 1 | 2.439 | 3.1719 | 3.2493 |
| MFGR | 2026Q2 | 5 | 5 | 0 | 0 | 5.6952 | 5.6952 |
| CORP | 2026Q2 | 0 | 0 | 0 | . | 0 | 0 |

**Sheet: CODES**

| Codes |   |   |   |   |
|---|---|---|---|---|
| Associates = active headcount at 9/30/2026, full and part time. |   |   |   |   |
| TYPE | CODE | DESCRIPTION | DIVISION | ASSOCIATES |
| LOCATION | DC01 | Hickory Grocery DC | Distribution | 585 |
| LOCATION | DC02 | Newton Perishables DC | Distribution | 470 |
| LOCATION | DC03 | Conover Frozen DC | Distribution | 232 |
| LOCATION | DC04 | Spartanburg DC | Distribution | 338 |
| LOCATION | DC05 | Statesville GM/HBC DC | Distribution | 156 |
| LOCATION | TR01 | Hickory Fleet Terminal | Transportation | 402 |
| LOCATION | TR02 | Spartanburg Fleet Terminal | Transportation | 187 |
| LOCATION | RT01 | Catawba Valley District | Retail | 1460 |
| LOCATION | RT02 | Foothills District | Retail | 1105 |
| LOCATION | RT03 | High Country District | Retail | 870 |
| LOCATION | RT04 | Iredell-Rowan District | Retail | 1210 |
| LOCATION | RT05 | Gaston-West Charlotte District | Retail | 1695 |
| LOCATION | RT06 | Upstate SC District | Retail | 1020 |
| LOCATION | MF01 | Claremont Fresh Kitchens | Fresh Manufacturing | 348 |
| LOCATION | CO01 | Corporate and Support Offices | Corporate and Support | 664 |
| DIVISION | ALL | Company |   | 10742 |
| DIVISION | DIST | Distribution |   | 1781 |
| DIVISION | TRAN | Transportation |   | 589 |
| DIVISION | RETL | Retail |   | 7360 |
| DIVISION | MFGR | Fresh Manufacturing |   | 348 |
| DIVISION | CORP | Corporate and Support |   | 664 |
| CAUSE | OEX | Overexertion (lift, push, pull) |   |   |
| CAUSE | STK | Struck by or against object |   |   |
| CAUSE | FSL | Fall, slip or trip - same level |   |   |
| CAUSE | CUT | Cut or laceration |   |   |
| CAUSE | PIE | Powered equipment contact |   |   |
| CAUSE | FTL | Fall to lower level |   |   |
| CAUSE | REP | Repetitive motion |   |   |
| CAUSE | MVA | Motor vehicle incident |   |   |
| CAUSE | TMP | Heat, cold or burn |   |   |
| CAUSE | OTH | All other |   |   |
| BODY PART | BACK | Back and trunk |   |   |
| BODY PART | SHLD | Shoulder |   |   |
| BODY PART | HAND | Hand and fingers |   |   |
| BODY PART | KNLG | Knee and leg |   |   |
| BODY PART | FTAN | Foot and ankle |   |   |
| BODY PART | ARMW | Arm, elbow and wrist |   |   |
| BODY PART | HEAD | Head, face and eyes |   |   |
| BODY PART | MULT | Multiple or other |   |   |
| TENURE | T1 | Under 90 days |   |   |
| TENURE | T2 | 90 days to 1 year |   |   |
| TENURE | T3 | 1 to 5 years |   |   |
| TENURE | T4 | Over 5 years |   |   |
| SHIFT | DAY | Day |   |   |
| SHIFT | EVE | Evening |   |   |
| SHIFT | NGT | Night |   |   |

## RS-04\_Reporting\_Standards.docx

[Open the file](inputs/RS-04_Reporting_Standards.docx) · Word document, 38 KB

RS-04, revision 6, effective March 2, 2026. Risk Statistics, Yount-Harbison Foods, Inc. Questions to Crystal Smith.

#### 1. Rates and rounding

- Recordable and DART rates are per 200,000 hours worked. Say so the first time a rate appears and on every chart axis that carries one.

- Rates and percents are shown to one decimal. Rate ratios are shown to two decimals in tables. In text, turn them into words: about 20 percent lower, about twice.

- Round once, at the end, from the analyst's figures.

- Show the case count somewhere near every rate, in the table, on the chart or in the note.

#### 2. Comparisons

- Write higher, lower, up, down, improved or worse only when the 95% range for the rate ratio excludes 1. Otherwise write no clear change, and give both rates so the reader can see them.

- On a control chart, a month is called unusual only when it is outside the limits.

- Model results are associations. Do not write that a factor caused a difference.

- P values stay out of committee reports. Give the 95% range where the reader needs to see how sure we are.

- Compare the year to date with the goal as a plain statement of where we stand, over or under.

#### 3. Small counts

- Mark any rate based on fewer than 5 cases with a dagger. It may be printed in a table but is not ranked, described as a change, or drawn on a location chart. Name the locations left off in the note under the chart.

- Nothing in a report should let a reader pick out an individual associate. No case narratives, names, job titles or dates of injury.

#### 4. Preliminary and revised figures

- The newest quarter is preliminary. Mark it p in tables and say so on charts.

- Mark any figure that differs from the last published report r, and state what changed in the notes section.

#### 5. Charts

- The title says what the chart shows the reader, in one sentence. A subtitle or note gives measure, coverage and period.

- Bars start at zero. No pie charts, 3-D effects or second vertical axes.

- Label lines and bars directly where there is room.

- Colors: company navy 1F3A5F, Distribution orange D9822B, Retail teal 2A7F8E, everything else gray 8C8C8C. Several committee members print in black and white, so do not let color be the only thing that tells two series apart.

- Source line under every chart and table: the log extract date and payroll hours.

#### 6. Report layout

- Letter, portrait, 1 inch margins, Calibri. Number figures and tables in separate sequences and mention each one in the text.

- First page carries title, report number, meeting date, prepared by and reviewed by, and the summary.

- Footer on every page: company name, report number, Internal use, page number.

- Use location, division and cause names, never system codes.

- Last section is About the numbers: sources, definitions, how comparisons are made, what is preliminary or revised, and limits of the analysis.

- Reports describe and interpret. Recommendations belong to the committee.

## RS-2026-Q2\_Injury\_Report.pdf

[Open the file](inputs/RS-2026-Q2_Injury_Report.pdf) · PDF, 107 KB

```
--- page 1 of 3 ---
Yount-Harbison Foods, Inc.  |  RS-2026-Q2  |  Internal use
Page 1
Associate Injury Report, Second Quarter 2026
Report RS-2026-Q2  |  Safety Steering Committee, August 20, 2026
Prepared by Bobby Bowman, Statistical Assistant, Risk Statistics. Reviewed by Crystal Smith.
Summary
There were 79 recordable injuries in the second quarter, a rate of 3.6 per 200,000 hours worked. The second
quarter of 2025 finished at 93 cases and a rate of 4.3. The difference is within what chance alone could produce.
For January through June the company rate is 3.7, against 4.5 for the same months of 2025. The company goal for
the full year is 3.9. The first half is under the goal, but the difference from last year is not yet clear of chance.
Retail is running at 3.2 for the half year against 4.2 a year ago. That would be a real improvement if it holds, but at
this point no clear change can be claimed. Distribution is at 5.6 against 6.1, no clear change.
Overexertion is the leading cause, as it has been in every quarter since this report began in 2021.
Table 1. Recordable injuries by division, second quarter
Division
Cases
Q2 2025
Rate
Q2 2025
Cases
Q2 2026 p
Rate
Q2 2026 p
95% range
Q2 2026
DART rate
Q2 2026 p
Compared with
Q2 2025
Distribution
28
6.2
26
5.6
3.7 to 8.2
3.2
no clear change
Transportation
8
4.7
7
4.0
1.6 to 8.2
2.9
no clear change
Retail
52
4.1
41
3.2
2.3 to 4.3
1.9
no clear change
Fresh Manufacturing
4
4.6†
5
5.7
1.8 to 13.3
5.7
too few cases
Corporate and Support
1
0.6†
0
0.0†
0.0 to 2.3
0.0†
too few cases
Company
93
4.3
79
3.6
2.9 to 4.5
2.3
no clear change
Rate = cases x 200,000 / hours worked. p preliminary. † fewer than 5 cases; read with caution. DART = days away, restricted or transferred.
Source: OSHA 300 log extract of 7/31/2026 and payroll hours.

--- page 2 of 3 ---
Yount-Harbison Foods, Inc.  |  RS-2026-Q2  |  Internal use
Page 2
Trend
Figure 1. Recordable rate by quarter, company, Distribution and Retail
Q2 2026 is preliminary. Transportation, Fresh Manufacturing and Corporate are not drawn: quarterly counts are small and the lines jump
around.
The company rate has been between 3.6 and 4.6 in every quarter since the start of 2024. Distribution runs higher
than the company as a whole, which is expected for warehouse work.
Cause of injury
Table 2. Recordable injuries by cause, January through June 2026
Cause
Cases
Percent
DART cases
Overexertion (lift, push, pull)
55
34.6
39
Fall, slip or trip - same level
29
18.2
15
Cut or laceration
23
14.5
6
Struck by or against object
22
13.8
14
Powered equipment contact
7
4.4
5
Repetitive motion
6
3.8
5
Heat, cold or burn
5
3.1
1
Fall to lower level
3
1.9
3
Motor vehicle incident
1
0.6
1
All other
8
5.0
5
Total
159
100.0
94
Percents may not add to 100.0 because of rounding.

--- page 3 of 3 ---
Yount-Harbison Foods, Inc.  |  RS-2026-Q2  |  Internal use
Page 3
Locations
Table 3. Recordable injuries by location, second quarter
Location
Division
Cases
Q2 2025
Rate
Q2 2025
Hours
Q2 2026
Cases
Q2 2026 p
Rate
Q2 2026 p
95% range
Q2 2026
Hickory Grocery DC
Distribution
10
6.6
308,783
9
5.8
2.7 to 11.1
Newton Perishables DC
Distribution
7
6.5
233,897
8
6.8
3.0 to 13.5
Conover Frozen DC
Distribution
4
6.6†
125,081
3
4.8†
1.0 to 14.0
Spartanburg DC
Distribution
4
4.6†
178,277
4
4.5†
1.2 to 11.5
Statesville GM/HBC DC
Distribution
3
7.3†
83,177
2
4.8†
0.6 to 17.4
Hickory Fleet Terminal
Transportation
5
4.3
238,152
4
3.4†
0.9 to 8.6
Spartanburg Fleet Terminal
Transportation
3
5.5†
112,357
3
5.3†
1.1 to 15.6
Catawba Valley District
Retail
10
3.9
514,439
10
3.9
1.9 to 7.1
Foothills District
Retail
7
3.7
388,017
7
3.6
1.5 to 7.4
High Country District
Retail
6
4.0
301,816
3
2.0†
0.4 to 5.8
Iredell-Rowan District
Retail
10
4.8
426,497
7
3.3
1.3 to 6.8
Gaston-West Charlotte District
Retail
12
4.1
598,204
7
2.3
0.9 to 4.8
Upstate SC District
Retail
7
4.0
356,235
7
3.9
1.6 to 8.1
Claremont Fresh Kitchens
Fresh Manufacturing
4
4.6†
175,586
5
5.7
1.8 to 13.3
Corporate and Support Offices
Corporate and Support
1
0.6†
322,633
0
0.0†
0.0 to 2.3
† fewer than 5 cases; read with caution. p preliminary.
No location's second quarter rate is clearly different from its rate a year earlier.
About the numbers
Counts come from the OSHA 300 logs kept at each location. Hours are payroll hours worked, all shifts, full and part
time. The 95% range is the range the true underlying rate could reasonably fall in given the number of cases. A
comparison is described as higher or lower only when the 95% range for the ratio of the two rates excludes 1. The
most recent quarter is preliminary and usually rises by two to four cases as late reports arrive. Third quarter results
are planned for November.
```

## dist\_ytd26\_genmod.lst.txt

[Open the file](inputs/dist_ytd26_genmod.lst.txt) · text, 5 KB

```
Yount-Harbison Foods, Inc.   Risk Statistics                          16:42 Friday, November 6, 2026

                    Distribution recordable injuries, January-September 2026
                   Poisson regression, log link, offset = log(hours/200,000)

                                      The GENMOD Procedure

                                       Model Information

                            Data Set                WORK.DIST_YTD26
                            Distribution            Poisson
                            Link Function           Log
                            Dependent Variable      N_REC
                            Offset Variable         LOGEXP

                            Number of Observations Used     60
                            Total recordable cases          93
                            Total hours worked              2,764,637

                                    Class Level Information

                            Class     Levels    Values
                            UNIT           5    DC02 DC03 DC04 DC05 DC01
                            TENURE         4    T1 T2 T3 T4
                            SHIFT          3    EVE NGT DAY

       Reference levels: UNIT=DC01 (Hickory Grocery)  TENURE=T4 (over 5 years)  SHIFT=DAY

                             Criteria For Assessing Goodness Of Fit

                      Criterion                   DF       Value    Value/DF
                      Deviance                    50     51.6509      1.0330
                      Pearson Chi-Square          50     43.0985      0.8620
                      Log Likelihood                    -80.6573

                                      Algorithm converged.


                       Analysis Of Maximum Likelihood Parameter Estimates

                                   Standard     Wald 95% Confidence        Wald
Parameter          DF   Estimate      Error           Limits          Chi-Square   Pr > ChiSq

Intercept           1     1.3069     0.2809     0.7564    1.8574         21.65       <.0001
UNIT       DC02     1     0.3556     0.2613    -0.1566    0.8678          1.85       0.1736
UNIT       DC03     1     0.1068     0.3469    -0.5732    0.7868          0.09       0.7582
UNIT       DC04     1    -0.0203     0.3220    -0.6515    0.6108          0.00       0.9496
UNIT       DC05     1    -0.1877     0.4513    -1.0724    0.6969          0.17       0.6774
UNIT       DC01     0     0.0000     0.0000     0.0000    0.0000             .            .
TENURE     T1       1     1.2283     0.3105     0.6198    1.8369         15.65       <.0001
TENURE     T2       1     0.7697     0.3069     0.1683    1.3711          6.29       0.0121
TENURE     T3       1     0.2125     0.2913    -0.3583    0.7833          0.53       0.4656
TENURE     T4       0     0.0000     0.0000     0.0000    0.0000             .            .
SHIFT      EVE      1     0.0334     0.2586    -0.4733    0.5402          0.02       0.8971
SHIFT      NGT      1     0.1995     0.2547    -0.2996    0.6987          0.61       0.4334
SHIFT      DAY      0     0.0000     0.0000     0.0000    0.0000             .            .

                           NOTE: The scale parameter was held fixed.


                               LR Statistics For Type 3 Analysis

                            Source        DF    Chi-Square    Pr > ChiSq
                            UNIT           4          2.98        0.5612
                            TENURE         3         18.29        0.0004
                            SHIFT          2          0.66        0.7181


         Rate Ratios (exponentiated estimates), each factor adjusted for the other two

            Contrast                           Rate Ratio    95% Confidence Limits   Pr > ChiSq

            UNIT DC02 vs DC01                        1.43          0.86       2.38       0.1736
            UNIT DC03 vs DC01                        1.11          0.56       2.20       0.7582
            UNIT DC04 vs DC01                        0.98          0.52       1.84       0.9496
            UNIT DC05 vs DC01                        0.83          0.34       2.01       0.6774
            TENURE T1 vs T4                          3.42          1.86       6.28       <.0001
            TENURE T2 vs T4                          2.16          1.18       3.94       0.0121
            TENURE T3 vs T4                          1.24          0.70       2.19       0.4656
            SHIFT EVE vs DAY                         1.03          0.62       1.72       0.8971
            SHIFT NGT vs DAY                         1.22          0.74       2.01       0.4334
```
