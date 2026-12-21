# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OVWD\_trend\_results\_2014-2025.xlsx

[Open the file](output/OVWD_trend_results_2014-2025.xlsx) · Excel workbook, 199 KB

**Sheet: Contents**

| Alder Pond tributaries, 2014-2025: numbers behind the trend review |   |
|---|---|
| Prepared for Orrin Valley Water District by Thibodeau Harlow Associates, January 2026. Companion to OVWD\_trend\_review\_2014-2025.docx. |   |
| Sheet | What is in it |
| Trend results | Main results (Table 1 of the report) with full detail, and the same tests without flow adjustment and without the serial-correlation correction. |
| Lab comparison | The 2019 split samples: all 72 pairs, the summary for each analyte, and the correction factor used for phosphorus. |
| Phosphorus correction | Phosphorus trends as reported, corrected, at both ends of the factor range, and within each lab alone. |
| Chloride and salt | Yearly chloride and road salt by winter, before-and-after averages, and correlations. |
| Chloride split trends | Chloride trends before and after November 2020, when brine began. |
| Yearly medians | Calendar-year medians for all parameters and stations, as reported and adjusted. |
| Check against 2019 | Our calculation run on 2014-2018, beside the published 2019 Table 2. |
| Other checks | Weather, reference-brook comparison, and sensitivity runs. |
| Data used | Every routine result that went into the tests, with the value used, the correction, and the flow-adjusted value. |
| Method in brief |   |
| Tests: seasonal Kendall, twelve monthly seasons, two-sided, with continuity and tie corrections. Up or Down when p is below 0.05. |   |
| Flow: at BB-1, CB-1 and LB-1, LOWESS (span 0.5, three robust passes) of ln concentration on ln flow; residuals are tested. AP-IN is tested on ln concentration. |   |
| Rate: seasonal Sen slope b on the log scale, as 100 x (exp(b) - 1) percent per year. Units per year = percent rate x station median. |   |
| Non-detects: half the reporting limit. There are two, both phosphorus at LB-1 (March 2014, February 2017). |   |
| Field duplicates (144 results) are for quality control and are not in the tests. |   |
| DEPARTURE 1. Phosphorus results from the old lab (DEL, through June 2019) are multiplied by the split-sample factor in Lab comparison. Reason: the labs differ by 18%. |   |
| DEPARTURE 2. Variances include the Hirsch and Slack (1984) serial-correlation covariance, as the 2019 review recommended for ten or more years. Intervals use the same variance. |   |
| DEPARTURE 3. Chloride is also tested before and after November 2020. Each part is under ten years, so the 2019 rule applies and serial correlation is not corrected there. |   |
| DEPARTURE 4. A regression check adds rainfall over the previous 12 months. It does not change Table 1. |   |
| Salt year: November through October, named for the winter. The first starts in January 2014. November and December 2025 belong to winter 2025-26, for which there are no salt figures. |   |
| Blue numbers are inputs from the District files. Black numbers are results. Sums, averages, the lab factor, units per year and the corrected values are live formulas; tests and LOWESS were run outside Excel and entered as values. |   |

**Sheet: Trend results**

| Trend results, January 2014 to December 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BB-1, CB-1 and LB-1 flow-adjusted; AP-IN not adjusted. Phosphorus corrected to the new-lab basis. Columns A to M follow Table 2 of the 2019 review. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CB-1 chloride: "No trend" over twelve years hides a rise to 2020 and a fall since. See Chloride split trends. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Station | n | Non-detects | Median | Trend, % per year | 95% low | 95% high | Trend, units per year | Units low | Units high | p | Result | Kendall S | Variance of S, corrected | Variance of S, uncorrected |
| Chloride, mg/L | BB-1 | 140 | 0 | 24.5 | 3.3264 | 1.8817 | 4.8945 | 0.815 | 0.461 | 1.1992 | 0.0008 | Up | 452 | 18140 | 2361.33 |
| Chloride, mg/L | CB-1 | 141 | 0 | 49.9 | -1.2278 | -3.0501 | 0.741 | -0.6126 | -1.522 | 0.3697 | 0.2234 | No trend | -155 | 16001 | 2409 |
| Chloride, mg/L | LB-1 | 135 | 0 | 1.9 | 0.1311 | -0.5836 | 0.7552 | 0.0025 | -0.0111 | 0.0143 | 0.6491 | No trend | 20 | 1743.33 | 2174 |
| Chloride, mg/L | AP-IN | 141 | 0 | 10.5 | 1.8222 | 1.1234 | 2.4371 | 0.1913 | 0.118 | 0.2559 | 0.0002 | Up | 539 | 21403.7 | 2393 |
| Total phosphorus, µg/L | BB-1 | 140 | 0 | 10.9427 | -0.0632 | -0.9243 | 0.7023 | -0.0069 | -0.1011 | 0.0768 | 0.9786 | No trend | -2 | 1385.33 | 2361.33 |
| Total phosphorus, µg/L | CB-1 | 141 | 0 | 21.1 | 3.5788 | 1.6398 | 5.7271 | 0.7551 | 0.346 | 1.2084 | 0.0012 | Up | 345 | 11291.7 | 2409 |
| Total phosphorus, µg/L | LB-1 | 135 | 2 | 5.9613 | 0.255 | -0.2538 | 1.0129 | 0.0152 | -0.0151 | 0.0604 | 0.3742 | No trend | 24 | 670 | 2174 |
| Total phosphorus, µg/L | AP-IN | 141 | 0 | 6.4 | 0.2827 | -0.3247 | 0.8091 | 0.0181 | -0.0208 | 0.0518 | 0.4718 | No trend | 27 | 1305.67 | 2399 |
| DOC, mg/L | BB-1 | 140 | 0 | 6.6 | 1.4115 | 0.4733 | 2.4809 | 0.0932 | 0.0312 | 0.1637 | 0.0043 | Up | 238 | 6880 | 2361.33 |
| DOC, mg/L | CB-1 | 141 | 0 | 5 | 1.5838 | 0.4478 | 2.9059 | 0.0792 | 0.0224 | 0.1453 | 0.006 | Up | 239 | 7511.67 | 2409 |
| DOC, mg/L | LB-1 | 135 | 0 | 6 | 1.4202 | 0.3711 | 2.5675 | 0.0852 | 0.0223 | 0.1541 | 0.0049 | Up | 216 | 5840.67 | 2174 |
| DOC, mg/L | AP-IN | 141 | 0 | 4.1 | 1.0052 | 0.4339 | 1.681 | 0.0412 | 0.0178 | 0.0689 | 0.0011 | Up | 338 | 10725.3 | 2296.67 |
| Same tests without flow adjustment (brooks only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Station | n | Non-detects | Median | Trend, % per year | 95% low | 95% high | Trend, units per year | Units low | Units high | p | Result | Kendall S | Variance of S, corrected | Variance of S, uncorrected |
| Chloride, mg/L | BB-1 | 140 | 0 | 24.5 | 3.0956 | 1.389 | 4.7837 | 0.7584 | 0.3403 | 1.172 | 0.0018 | Up | 379 | 14687 | 2354.33 |
| Chloride, mg/L | CB-1 | 141 | 0 | 49.9 | -1.5861 | -3.5988 | 0.6198 | -0.7915 | -1.7958 | 0.3093 | 0.1379 | No trend | -180 | 14553.3 | 2406 |
| Chloride, mg/L | LB-1 | 135 | 0 | 1.9 | -0.1486 | -0.7992 | 0.5798 | -0.0028 | -0.0152 | 0.011 | 0.7248 | No trend | -17 | 2065.67 | 2169 |
| Total phosphorus, µg/L | BB-1 | 140 | 0 | 10.9427 | 0.4855 | -0.2105 | 1.1237 | 0.0531 | -0.023 | 0.123 | 0.1561 | No trend | 58 | 1615.33 | 2352.67 |
| Total phosphorus, µg/L | CB-1 | 141 | 0 | 21.1 | 4.0462 | 1.4611 | 6.6122 | 0.8538 | 0.3083 | 1.3952 | 0.0041 | Up | 307 | 11357 | 2405 |
| Total phosphorus, µg/L | LB-1 | 135 | 2 | 5.9613 | 0.2516 | -0.1726 | 0.9323 | 0.015 | -0.0103 | 0.0556 | 0.1838 | No trend | 37 | 733.667 | 2169 |
| DOC, mg/L | BB-1 | 140 | 0 | 6.6 | 1.4108 | 0.521 | 2.5624 | 0.0931 | 0.0344 | 0.1691 | 0.0043 | Up | 235 | 6721 | 2332.33 |
| DOC, mg/L | CB-1 | 141 | 0 | 5 | 1.788 | 0.4831 | 2.9428 | 0.0894 | 0.0242 | 0.1471 | 0.0089 | Up | 224 | 7267.33 | 2382.67 |
| DOC, mg/L | LB-1 | 135 | 0 | 6 | 1.494 | 0.4915 | 2.5536 | 0.0896 | 0.0295 | 0.1532 | 0.0046 | Up | 202 | 5034 | 2149.33 |

… (more columns in the original file)

**Sheet: Lab comparison**

| 2019 split samples: old lab (DEL) and new lab (NAL) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each pair is one bottle set split between the labs. 24 pairs per analyte, April to September 2019. Ratio = NAL / DEL. The average ratio is the geometric mean. |   |   |   |   |   |   |   |   |   |
| Phosphorus: the new lab is lower in all 24 pairs. Chloride and DOC: no difference, so no correction. |   |   |   |   |   |   |   |   |   |
| Analyte | Pairs | Average ratio | 95% low | 95% high | NAL lower | Same | NAL higher | p (paired t on ln ratio) | p (Wilcoxon) |
| Chloride | 24 | 1.0044 | 0.9978 | 1.0111 | 9 | 5 | 10 | 0.1825 | 0.1474 |
| Total phosphorus | 24 | 0.8166 | 0.7934 | 0.8405 | 24 | 0 | 0 | 0 | 0 |
| DOC | 24 | 1.002 | 0.9891 | 1.0151 | 10 | 4 | 10 | 0.7514 | 0.9702 |
| The phosphorus ratio in cell C7 is the factor applied to old-lab results. |   |   |   |   |   |   |   |   |   |
| Average ratio by station |   |   |   |   |   |   |   |   |   |
| Analyte | BB-1 | CB-1 | LB-1 | AP-IN |   |   |   |   |   |
| Chloride | 1.0117 | 1.0084 | 0.9962 | 1.0015 |   |   |   |   |   |
| Total phosphorus | 0.8141 | 0.8311 | 0.7929 | 0.8289 |   |   |   |   |   |
| DOC | 0.9981 | 1.0174 | 0.9935 | 0.9992 |   |   |   |   |   |
| Phosphorus ratio does not depend on concentration (p = 0.40), so one factor is used. |   |   |   |   |   |   |   |   |   |
| All pairs |   |   |   |   |   |   |   |   |   |
| Sample ID | Station | Date | Analyte | Units | DEL (old) | NAL (new) | ln(NAL/DEL) | Ratio NAL/DEL | Difference NAL-DEL |
| 190409-LB1 | LB-1 | 2019-04-09 | CL | mg/L | 1.56 | 1.54 | -0.0129 | 0.9872 | -0.02 |
| 190409-BB1 | BB-1 | 2019-04-09 | CL | mg/L | 19.2 | 19.1 | -0.0052 | 0.9948 | -0.1 |
| 190409-CB1 | CB-1 | 2019-04-09 | CL | mg/L | 51.2 | 52.3 | 0.0213 | 1.0215 | 1.1 |
| 190409-API | AP-IN | 2019-04-09 | CL | mg/L | 10.1 | 10 | -0.01 | 0.9901 | -0.1 |
| 190514-LB1 | LB-1 | 2019-05-14 | CL | mg/L | 1.94 | 1.97 | 0.0153 | 1.0155 | 0.03 |
| 190514-BB1 | BB-1 | 2019-05-14 | CL | mg/L | 24.6 | 24.7 | 0.0041 | 1.0041 | 0.1 |
| 190514-CB1 | CB-1 | 2019-05-14 | CL | mg/L | 41.5 | 40.8 | -0.017 | 0.9831 | -0.7 |
| 190514-API | AP-IN | 2019-05-14 | CL | mg/L | 10.3 | 10.3 | 0 | 1 | 0 |
| 190611-LB1 | LB-1 | 2019-06-11 | CL | mg/L | 1.72 | 1.72 | 0 | 1 | 0 |
| 190611-BB1 | BB-1 | 2019-06-11 | CL | mg/L | 22.4 | 22.1 | -0.0135 | 0.9866 | -0.3 |
| 190611-CB1 | CB-1 | 2019-06-11 | CL | mg/L | 49.9 | 49.3 | -0.0121 | 0.988 | -0.6 |
| 190611-API | AP-IN | 2019-06-11 | CL | mg/L | 9.99 | 9.98 | -0.001 | 0.999 | -0.01 |
| 190709-LB1 | LB-1 | 2019-07-09 | CL | mg/L | 1.84 | 1.83 | -0.0054 | 0.9946 | -0.01 |
| 190709-BB1 | BB-1 | 2019-07-09 | CL | mg/L | 23.8 | 24.5 | 0.029 | 1.0294 | 0.7 |
| 190709-CB1 | CB-1 | 2019-07-09 | CL | mg/L | 49.9 | 50.8 | 0.0179 | 1.018 | 0.9 |
| 190709-API | AP-IN | 2019-07-09 | CL | mg/L | 9.9 | 10.1 | 0.02 | 1.0202 | 0.2 |
| 190814-LB1 | LB-1 | 2019-08-14 | CL | mg/L | 2.52 | 2.52 | 0 | 1 | 0 |
| 190814-BB1 | BB-1 | 2019-08-14 | CL | mg/L | 32.7 | 33.3 | 0.0182 | 1.0183 | 0.6 |
| 190814-CB1 | CB-1 | 2019-08-14 | CL | mg/L | 71.2 | 72.6 | 0.0195 | 1.0197 | 1.4 |
| 190814-API | AP-IN | 2019-08-14 | CL | mg/L | 10.7 | 10.7 | 0 | 1 | 0 |
| 190910-LB1 | LB-1 | 2019-09-10 | CL | mg/L | 2.01 | 1.97 | -0.0201 | 0.9801 | -0.04 |
| 190910-BB1 | BB-1 | 2019-09-10 | CL | mg/L | 29 | 30.1 | 0.0372 | 1.0379 | 1.1 |
| 190910-CB1 | CB-1 | 2019-09-10 | CL | mg/L | 67.9 | 69.3 | 0.0204 | 1.0206 | 1.4 |
| 190910-API | AP-IN | 2019-09-10 | CL | mg/L | 11 | 11 | 0 | 1 | 0 |
| 190409-LB1 | LB-1 | 2019-04-09 | TP | ug/L | 8.6 | 7.5 | -0.1369 | 0.8721 | -1.1 |
| 190409-BB1 | BB-1 | 2019-04-09 | TP | ug/L | 25.1 | 20.3 | -0.2122 | 0.8088 | -4.8 |
| 190409-CB1 | CB-1 | 2019-04-09 | TP | ug/L | 36.6 | 31 | -0.1661 | 0.847 | -5.6 |
| 190409-API | AP-IN | 2019-04-09 | TP | ug/L | 8.7 | 6.8 | -0.2464 | 0.7816 | -1.9 |
| 190514-LB1 | LB-1 | 2019-05-14 | TP | ug/L | 5.4 | 4.5 | -0.1823 | 0.8333 | -0.9 |
| 190514-BB1 | BB-1 | 2019-05-14 | TP | ug/L | 12.9 | 9.4 | -0.3165 | 0.7287 | -3.5 |
| 190514-CB1 | CB-1 | 2019-05-14 | TP | ug/L | 34.4 | 29.6 | -0.1503 | 0.8605 | -4.8 |
| 190514-API | AP-IN | 2019-05-14 | TP | ug/L | 8.2 | 7.1 | -0.144 | 0.8659 | -1.1 |
| 190611-LB1 | LB-1 | 2019-06-11 | TP | ug/L | 8.3 | 6.8 | -0.1993 | 0.8193 | -1.5 |
| 190611-BB1 | BB-1 | 2019-06-11 | TP | ug/L | 19.1 | 16.6 | -0.1403 | 0.8691 | -2.5 |
| 190611-CB1 | CB-1 | 2019-06-11 | TP | ug/L | 33 | 26.6 | -0.2156 | 0.8061 | -6.4 |
| 190611-API | AP-IN | 2019-06-11 | TP | ug/L | 9.9 | 8.1 | -0.2007 | 0.8182 | -1.8 |
| 190709-LB1 | LB-1 | 2019-07-09 | TP | ug/L | 8 | 6.2 | -0.2549 | 0.775 | -1.8 |
| 190709-BB1 | BB-1 | 2019-07-09 | TP | ug/L | 19.5 | 17.1 | -0.1313 | 0.8769 | -2.4 |
| 190709-CB1 | CB-1 | 2019-07-09 | TP | ug/L | 39.3 | 35.5 | -0.1017 | 0.9033 | -3.8 |
| 190709-API | AP-IN | 2019-07-09 | TP | ug/L | 7.9 | 6.7 | -0.1648 | 0.8481 | -1.2 |
| 190814-LB1 | LB-1 | 2019-08-14 | TP | ug/L | 9.7 | 7.7 | -0.2309 | 0.7938 | -2 |
| 190814-BB1 | BB-1 | 2019-08-14 | TP | ug/L | 14.6 | 11.2 | -0.2651 | 0.7671 | -3.4 |
| 190814-CB1 | CB-1 | 2019-08-14 | TP | ug/L | 42.3 | 33.3 | -0.2392 | 0.7872 | -9 |
| 190814-API | AP-IN | 2019-08-14 | TP | ug/L | 9 | 6.9 | -0.2657 | 0.7667 | -2.1 |

… (28 more rows in the original file)

**Sheet: Phosphorus correction**

| Total phosphorus trends under different treatments of the lab change |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All flow-adjusted at the brooks. Within-lab rows cover 5.5 and 6.5 years, so serial correlation is not corrected there (2019 rule). |   |   |   |   |   |   |   |
| Three apparent downward trends vanish with the correction. Crockett Brook is up with or without it, and at both ends of the factor range. |   |   |   |   |   |   |   |
| At LB-1 the result is sensitive: at the low end of the factor, and with its own station factor, it shows a slow rise. |   |   |   |   |   |   |   |
| Treatment | Station | Factor on old-lab results | Trend, % per year | 95% low | 95% high | p | Result |
| As reported, no correction | BB-1 | 1 | -2.5372 | -4.9383 | -0.5778 | 0.0054 | Down |
| As reported, no correction | CB-1 | 1 | 1.2855 | 0.1493 | 2.2766 | 0.0132 | Up |
| As reported, no correction | LB-1 | 1 | -2.1584 | -3.8514 | -0.4878 | 0.0209 | Down |
| As reported, no correction | AP-IN | 1 | -1.9354 | -3.5294 | -0.3906 | 0.0142 | Down |
| Corrected (used in report) | BB-1 | 0.8166 | -0.0632 | -0.9243 | 0.7023 | 0.9786 | No trend |
| Corrected (used in report) | CB-1 | 0.8166 | 3.5788 | 1.6398 | 5.7271 | 0.0012 | Up |
| Corrected (used in report) | LB-1 | 0.8166 | 0.255 | -0.2538 | 1.0129 | 0.3742 | No trend |
| Corrected (used in report) | AP-IN | 0.8166 | 0.2827 | -0.3247 | 0.8091 | 0.4718 | No trend |
| Factor at low end of its 95% interval | BB-1 | 0.7934 | 0.3302 | -0.7023 | 0.9876 | 0.4491 | No trend |
| Factor at low end of its 95% interval | CB-1 | 0.7934 | 3.8805 | 1.8191 | 6.3923 | 0.0011 | Up |
| Factor at low end of its 95% interval | LB-1 | 0.7934 | 0.5651 | 0.0114 | 1.4066 | 0.0413 | Up |
| Factor at low end of its 95% interval | AP-IN | 0.7934 | 0.5773 | -0.0102 | 1.3058 | 0.1063 | No trend |
| Factor at high end of its 95% interval | BB-1 | 0.8405 | -0.48 | -1.3136 | 0.4138 | 0.3689 | No trend |
| Factor at high end of its 95% interval | CB-1 | 0.8405 | 3.1092 | 1.4639 | 5.2527 | 0.0013 | Up |
| Factor at high end of its 95% interval | LB-1 | 0.8405 | -0.0428 | -0.6855 | 0.6168 | 0.9708 | No trend |
| Factor at high end of its 95% interval | AP-IN | 0.8405 | -0.0059 | -0.6329 | 0.5288 | 0.7866 | No trend |
| Separate factor for each station | BB-1 | 0.8141 | 0.014 | -0.8827 | 0.7339 | 1 | No trend |
| Separate factor for each station | CB-1 | 0.8311 | 3.2814 | 1.4846 | 5.506 | 0.0013 | Up |
| Separate factor for each station | LB-1 | 0.7929 | 0.5714 | 0.0179 | 1.4077 | 0.0413 | Up |
| Separate factor for each station | AP-IN | 0.8289 | 0.0893 | -0.4859 | 0.6645 | 0.6553 | No trend |
| Old lab only, Jan 2014 to Jun 2019 | BB-1 | n/a | -1.2036 | -5.5275 | 1.1875 | 0.3837 | No trend |
| Old lab only, Jan 2014 to Jun 2019 | CB-1 | n/a | 1.8202 | -1.0153 | 4.8146 | 0.4553 | No trend |
| Old lab only, Jan 2014 to Jun 2019 | LB-1 | n/a | 0.2621 | -2.9732 | 6.659 | 0.9465 | No trend |
| Old lab only, Jan 2014 to Jun 2019 | AP-IN | n/a | 3.1479 | 0 | 5.1042 | 0.0819 | No trend |
| New lab only, Jul 2019 to Dec 2025 | BB-1 | n/a | 0.0797 | -3.0583 | 3.2703 | 0.9204 | No trend |
| New lab only, Jul 2019 to Dec 2025 | CB-1 | n/a | 0.9206 | -0.405 | 3.3641 | 0.1534 | No trend |
| New lab only, Jul 2019 to Dec 2025 | LB-1 | n/a | 1.0023 | -1.3875 | 3.0595 | 0.51 | No trend |
| New lab only, Jul 2019 to Dec 2025 | AP-IN | n/a | 0 | -1.4712 | 1.8962 | 0.8426 | No trend |

**Sheet: Chloride and salt**

| Yearly chloride and road salt, winters 2013-14 to 2024-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Salt: tons of sodium chloride applied November through April, brine as dry-salt equivalent (District file). Private contractor salt is not recorded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chloride: median of monthly samples, November through the next October, mg/L. The first year starts in January 2014. Flow-adjusted at the brooks; intake as measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter | Storms treated | Crockett State, tons | Crockett Town, tons | Crockett total, tons | Crockett Town tons per storm | Bowden State, tons | Bowden Town, tons | Bowden total, tons | Bowden Town tons per storm | Chloride CB-1, flow-adj. | Chloride BB-1, flow-adj. | Chloride LB-1, flow-adj. | Chloride AP-IN | CB-1, as measured | BB-1, as measured |
| 2013-14 | 31 | 60 | 119 | 179 | 3.8387 | 229 | 93 | 322 | 3 | 48.4434 | 20.5432 | 1.9802 | 9.66 | 49.65 | 22.45 |
| 2014-15 | 34 | 62 | 136 | 198 | 4 | 236 | 94 | 330 | 2.7647 | 49.2665 | 20.3713 | 1.7697 | 9.75 | 49.7 | 20.9 |
| 2015-16 | 22 | 57 | 110 | 167 | 5 | 212 | 79 | 291 | 3.5909 | 48.0729 | 20.8595 | 1.7384 | 9.895 | 47.35 | 20.3 |
| 2016-17 | 33 | 66 | 146 | 212 | 4.4242 | 247 | 101 | 348 | 3.0606 | 53.2668 | 22.3217 | 1.9316 | 10.15 | 55.1 | 24.25 |
| 2017-18 | 32 | 67 | 152 | 219 | 4.75 | 265 | 101 | 366 | 3.1562 | 53.6989 | 22.6353 | 1.912 | 10.4 | 52.8 | 23.35 |
| 2018-19 | 35 | 71 | 170 | 241 | 4.8571 | 310 | 105 | 415 | 3 | 57.2737 | 24.7698 | 1.9468 | 10.2 | 53.3 | 23.6 |
| 2019-20 | 27 | 65 | 157 | 222 | 5.8148 | 292 | 96 | 388 | 3.5556 | 64.4898 | 26.6135 | 1.9679 | 10.6 | 62.9 | 27.5 |
| 2020-21 | 25 | 64 | 108 | 172 | 4.32 | 289 | 91 | 380 | 3.64 | 51.2348 | 26.7391 | 1.9179 | 10.75 | 49.45 | 26.65 |
| 2021-22 | 28 | 68 | 104 | 172 | 3.7143 | 304 | 90 | 394 | 3.2143 | 50.5535 | 26.9329 | 1.9201 | 11.2 | 48.3 | 25.4 |
| 2022-23 | 27 | 67 | 102 | 169 | 3.7778 | 304 | 97 | 401 | 3.5926 | 47.6625 | 28.9288 | 1.879 | 11.5 | 49.55 | 29.25 |
| 2023-24 | 21 | 59 | 80 | 139 | 3.8095 | 288 | 86 | 374 | 4.0952 | 43.0985 | 26.6588 | 1.8219 | 11.4 | 43.6 | 25.8 |
| 2024-25 | 29 | 66 | 95 | 161 | 3.2759 | 333 | 101 | 434 | 3.4828 | 40.7229 | 26.6467 | 1.9368 | 11.5 | 40.95 | 25.9 |
| Five winters before and after brine began on Crockett Brook Town routes (winter 2020-21) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter | Storms treated | Crockett State, tons | Crockett Town, tons | Crockett total, tons | Crockett Town tons per storm | Bowden State, tons | Bowden Town, tons | Bowden total, tons | Bowden Town tons per storm | Chloride CB-1, flow-adj. | Chloride BB-1, flow-adj. | Chloride LB-1, flow-adj. | Chloride AP-IN |   |   |
| 2015-16 to 2019-20 | 29.8 | 65.2 | 147 | 212.2 | 4.9329 | 265.2 | 96.4 | 361.6 | 3.2349 | 55.3604 | 23.44 | 1.8994 | 10.249 |   |   |
| 2020-21 to 2024-25 | 26 | 64.8 | 97.8 | 162.6 | 3.7615 | 303.6 | 93 | 396.6 | 3.5769 | 46.6544 | 27.1813 | 1.8952 | 11.27 |   |   |
| Change | -0.1275 | -0.0061 | -0.3347 | -0.2337 | -0.2375 | 0.1448 | -0.0353 | 0.0968 | 0.1057 | -0.1573 | 0.1596 | -0.0022 | 0.0996 |   |   |
| Tons per storm in the period rows is average tons divided by average storms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Correlation of yearly chloride with recorded salt (12 winters; 11 when lagged) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Brook | Winters | Same winter, r | p | Winter before, r | p |   |   |   |   |   |   |   |   |   |   |
| Crockett chloride, Crockett salt | 12 | 0.8274 | 0.0009 | 0.8222 | 0.0019 |   |   |   |   |   |   |   |   |   |   |
| Bowden chloride, Bowden salt | 12 | 0.8185 | 0.0011 | 0.8517 | 0.0009 |   |   |   |   |   |   |   |   |   |   |
| Ledge chloride, Crockett salt | 12 | 0.3833 | 0.2188 | 0.2092 | 0.5369 |   |   |   |   |   |   |   |   |   |   |
| These p values treat years as independent, which they are not quite. Ledge Brook, which gets no salt, is a comparison and should show no link. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Chloride split trends**

| Chloride before and after November 2020, when brine began on Crockett Brook Town routes |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same test and flow adjustment as the main results. The date comes from the program history, not from the data. |   |   |   |   |   |   |   |   |   |   |
| Each part is under ten years, so serial correlation is not corrected (2019 rule). The last column is a stricter check that shuffles whole years and needs no such correction. |   |   |   |   |   |   |   |   |   |   |
| Station | Period | n | Median, mg/L | Trend, % per year | 95% low | 95% high | Trend, mg/L per year | p | Result | p, shuffling whole years |
| BB-1 | Jan 2014 to Oct 2020 | 79 | 22.6 | 3.9951 | 2.4404 | 5.6693 | 0.9029 | 0 | Up | 0.0016 |
| BB-1 | Nov 2020 to Dec 2025 | 61 | 26.1 | 1.1191 | -0.5202 | 2.864 | 0.2921 | 0.3067 | No trend | 0.5194 |
| CB-1 | Jan 2014 to Oct 2020 | 79 | 52.2 | 4.5477 | 3.0729 | 5.8348 | 2.3739 | 0 | Up | 0.0004 |
| CB-1 | Nov 2020 to Dec 2025 | 62 | 45.05 | -5.5411 | -7.2775 | -4.9076 | -2.4963 | 0 | Down | 0.0028 |
| LB-1 | Jan 2014 to Oct 2020 | 75 | 1.94 | 0.0034 | -1.5474 | 1.8762 | 0.0001 | 1 | No trend | 1 |
| LB-1 | Nov 2020 to Dec 2025 | 60 | 1.885 | -0.5814 | -2.7812 | 2.2472 | -0.011 | 0.9446 | No trend | 0.9417 |
| AP-IN | Jan 2014 to Oct 2020 | 79 | 10.2 | 1.5121 | 0.9687 | 1.9417 | 0.1542 | 0 | Up | 0.0044 |
| AP-IN | Nov 2020 to Dec 2025 | 62 | 11.4 | 1.6467 | 0.9009 | 2.2078 | 0.1877 | 0 | Up | 0.0167 |

**Sheet: Yearly medians**

| Calendar-year medians of monthly results |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Adjusted = flow-adjusted at the brooks, and phosphorus on the new-lab basis at all stations. Intake is not flow-adjusted. There are no April or May samples in 2020. |   |   |   |   |   |   |   |   |   |   |   |   |
| Adjusted |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | Chloride, mg/L BB-1 | Chloride, mg/L CB-1 | Chloride, mg/L LB-1 | Chloride, mg/L AP-IN | Total phosphorus, µg/L BB-1 | Total phosphorus, µg/L CB-1 | Total phosphorus, µg/L LB-1 | Total phosphorus, µg/L AP-IN | DOC, mg/L BB-1 | DOC, mg/L CB-1 | DOC, mg/L LB-1 | DOC, mg/L AP-IN |
| 2014 | 20.4506 | 47.8148 | 1.9802 | 9.66 | 10.9004 | 18.3976 | 5.6927 | 6.1247 | 5.9031 | 4.9658 | 5.7053 | 3.9 |
| 2015 | 20.5339 | 49.3078 | 1.7271 | 9.675 | 11.8179 | 19.3495 | 6.395 | 6.2063 | 6.4041 | 4.5846 | 5.5643 | 3.9 |
| 2016 | 21.407 | 48.0729 | 1.9432 | 10.05 | 11.0361 | 19.1388 | 6.1697 | 6.288 | 6.4635 | 4.7403 | 6.0825 | 4.1 |
| 2017 | 22.3487 | 53.9509 | 1.9391 | 10.2 | 10.5305 | 19.2027 | 5.8093 | 6.2063 | 6.0404 | 4.8827 | 5.5633 | 4.1 |
| 2018 | 22.1548 | 53.6989 | 1.912 | 10.4 | 10.7579 | 17.2798 | 5.8127 | 6.533 | 6.2437 | 4.499 | 5.911 | 4.15 |
| 2019 | 24.8577 | 62.6988 | 1.9436 | 10.25 | 10.7434 | 22.2169 | 6.1691 | 7.0023 | 6.4615 | 5.0115 | 6.078 | 4.15 |
| 2020 | 26.4151 | 57.6249 | 2.012 | 10.7 | 10.2483 | 21.7571 | 5.5029 | 6.45 | 6.4949 | 4.9668 | 6.0566 | 4.1 |
| 2021 | 27.1614 | 51.2348 | 1.8811 | 10.8 | 10.362 | 25.0901 | 5.403 | 5.55 | 6.8896 | 5.6523 | 5.9981 | 4.15 |
| 2022 | 26.9329 | 50.5535 | 2.005 | 11.35 | 10.2425 | 22.013 | 6.4235 | 6.35 | 7.0853 | 5.3349 | 6.403 | 4.3 |
| 2023 | 28.5211 | 46.6832 | 1.8562 | 11.55 | 11.7813 | 22.2244 | 6.5039 | 6.95 | 7.0116 | 5.1029 | 6.1632 | 4.25 |
| 2024 | 25.9154 | 42.735 | 1.8671 | 11.35 | 10.6878 | 24.8387 | 5.5863 | 6.2 | 7.1334 | 5.7606 | 6.2768 | 4.5 |
| 2025 | 27.2962 | 40.2022 | 1.8604 | 11.6 | 11.0708 | 23.6493 | 6.0767 | 6.3 | 7.1669 | 5.455 | 6.7137 | 4.4 |
| As reported (non-detects at half the reporting limit) |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | Chloride, mg/L BB-1 | Chloride, mg/L CB-1 | Chloride, mg/L LB-1 | Chloride, mg/L AP-IN | Total phosphorus, µg/L BB-1 | Total phosphorus, µg/L CB-1 | Total phosphorus, µg/L LB-1 | Total phosphorus, µg/L AP-IN | DOC, mg/L BB-1 | DOC, mg/L CB-1 | DOC, mg/L LB-1 | DOC, mg/L AP-IN |
| 2014 | 21.65 | 47.15 | 1.99 | 9.66 | 14.05 | 21.1 | 7.2 | 7.5 | 6.05 | 4.95 | 5.6 | 3.9 |
| 2015 | 19.4 | 49.7 | 1.705 | 9.675 | 14.6 | 21.8 | 7.7 | 7.6 | 6.4 | 4.4 | 5.4 | 3.9 |
| 2016 | 20.75 | 47.7 | 1.9 | 10.05 | 13.25 | 24.2 | 7.15 | 7.7 | 6.55 | 4.7 | 5.9 | 4.1 |
| 2017 | 24.15 | 55.1 | 1.955 | 10.2 | 13.1 | 20.05 | 7.1 | 7.6 | 5.95 | 4.7 | 5.45 | 4.1 |
| 2018 | 22.35 | 52.55 | 1.94 | 10.4 | 13.5 | 21.75 | 7.3 | 8 | 6.25 | 4.4 | 5.6 | 4.15 |
| 2019 | 24.55 | 59.5 | 1.94 | 10.25 | 11.05 | 22.05 | 6.2 | 7.9 | 6.5 | 5 | 6 | 4.15 |
| 2020 | 27.35 | 62 | 2.05 | 10.7 | 10 | 22.4 | 5.75 | 6.45 | 6.5 | 4.75 | 5.85 | 4.1 |
| 2021 | 25.85 | 49.05 | 1.83 | 10.8 | 10.45 | 24.55 | 5.35 | 5.55 | 7.05 | 5.6 | 6 | 4.15 |
| 2022 | 26.6 | 50.7 | 2 | 11.35 | 10 | 22.7 | 6.2 | 6.35 | 7.1 | 5.2 | 6.1 | 4.3 |
| 2023 | 29.25 | 47.4 | 1.87 | 11.55 | 11.5 | 21 | 6.2 | 6.95 | 7 | 4.95 | 5.95 | 4.25 |
| 2024 | 25.4 | 42.45 | 1.83 | 11.35 | 12 | 26.15 | 6.05 | 6.2 | 7.1 | 5.75 | 6.1 | 4.5 |
| 2025 | 25.9 | 41.1 | 1.82 | 11.6 | 11.7 | 23.3 | 6.6 | 6.3 | 7 | 5.15 | 6.5 | 4.4 |

**Sheet: Check against 2019**

| Our calculation on January 2014 to December 2018, beside the published 2019 Table 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as 2019: no lab correction needed (one lab), no serial-correlation correction. Every row agrees to the published rounding. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last three columns give the twelve-year result. Its intervals include serial correlation; the 2019 intervals did not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Station | 2019: n | Ours: n | 2019: median | Ours: median | 2019: % per year | Ours: % per year | 2019: 95% low | Ours: 95% low | 2019: 95% high | Ours: 95% high | 2019: p | Ours: p | 2019: result | Ours: result |
| Chloride, mg/L | BB-1 | 59 | 59 | 22.1 | 22.1 | 1.9 | 1.9405 | 0.2 | 0.1818 | 3.6 | 3.5751 | 0.025 | 0.0253 | Up | Up |
| Chloride, mg/L | CB-1 | 59 | 59 | 51 | 51 | 3.2 | 3.1544 | 0.9 | 0.8702 | 5.3 | 5.34 | 0.003 | 0.0031 | Up | Up |
| Chloride, mg/L | LB-1 | 56 | 56 | 1.92 | 1.92 | -0.5 | -0.5359 | -2.6 | -2.5745 | 3.2 | 3.2287 | 0.646 | 0.6464 | No trend | No trend |
| Chloride, mg/L | AP-IN | 59 | 59 | 10 | 10 | 1.7 | 1.7421 | 0.7 | 0.715 | 2.5 | 2.4515 | &lt;0.001 | 0.0005 | Up | Up |
| Total phosphorus, µg/L | BB-1 | 59 | 59 | 13.5 | 13.5 | -1.6 | -1.6121 | -5 | -5.0305 | 1.6 | 1.6115 | 0.427 | 0.4273 | No trend | No trend |
| Total phosphorus, µg/L | CB-1 | 59 | 59 | 21.7 | 21.7 | 2.5 | 2.4546 | -0.6 | -0.5749 | 5.7 | 5.7298 | 0.427 | 0.4273 | No trend | No trend |
| Total phosphorus, µg/L | LB-1 | 56 | 56 | 7.2 | 7.25 | 3 | 2.9793 | -2.7 | -2.7449 | 9.2 | 9.2117 | 0.284 | 0.2843 | No trend | No trend |
| Total phosphorus, µg/L | AP-IN | 59 | 59 | 7.6 | 7.6 | 2.3 | 2.2782 | -1.8 | -1.8182 | 5.2 | 5.1762 | 0.383 | 0.3827 | No trend | No trend |
| DOC, mg/L | BB-1 | 59 | 59 | 6.1 | 6.1 | 1.8 | 1.8454 | -1.8 | -1.7593 | 3.4 | 3.375 | 0.22 | 0.2199 | No trend | No trend |
| DOC, mg/L | CB-1 | 59 | 59 | 4.6 | 4.6 | 1.1 | 1.1332 | -2.1 | -2.0572 | 3.7 | 3.7254 | 0.718 | 0.7182 | No trend | No trend |
| DOC, mg/L | LB-1 | 56 | 56 | 5.5 | 5.55 | 2.9 | 2.8707 | -0.3 | -0.2758 | 5.7 | 5.688 | 0.126 | 0.1262 | No trend | No trend |
| DOC, mg/L | AP-IN | 59 | 59 | 4 | 4 | 1.3 | 1.3336 | 0 | 0 | 2.5 | 2.5 | 0.008 | 0.0085 | Up | Up |

… (more columns in the original file)

**Sheet: Other checks**

| Checks on the main results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| None of these changes a result in Table 1. |   |   |   |   |   |   |   |   |   |   |
| A. Weather. Trend with and without rainfall over the previous 12 months in the model |   |   |   |   |   |   |   |   |   |   |
| Regression of ln concentration on time, month and (brooks) flow, with and without ln rainfall. Standard errors allow 12 months of serial correlation. A check only; Table 1 decides. |   |   |   |   |   |   |   |   |   |   |
| Parameter | Station | Without rain, % per year | 95% low | 95% high | p | With rain, % per year | 95% low | 95% high | p | p for rainfall |
| Chloride, mg/L | BB-1 | 3.2846 | 2.6339 | 3.9394 | 0 | 3.3141 | 2.6124 | 4.0205 | 0 | 0.9292 |
| Chloride, mg/L | CB-1 | -1.2092 | -2.7769 | 0.3837 | 0.136 | -1.3521 | -3.4292 | 0.7698 | 0.2099 | 0.8239 |
| Chloride, mg/L | LB-1 | 0.2599 | -0.2755 | 0.798 | 0.3421 | 0.2074 | -0.66 | 1.0824 | 0.6404 | 0.8566 |
| Chloride, mg/L | AP-IN | 1.7698 | 1.5872 | 1.9527 | 0 | 1.8635 | 1.6093 | 2.1183 | 0 | 0.1774 |
| Total phosphorus, µg/L | BB-1 | -0.4483 | -1.4213 | 0.5343 | 0.3699 | -0.627 | -1.7 | 0.4576 | 0.2561 | 0.6325 |
| Total phosphorus, µg/L | CB-1 | 3.5029 | 2.8328 | 4.1773 | 0 | 3.1888 | 1.8722 | 4.5224 | 0 | 0.4623 |
| Total phosphorus, µg/L | LB-1 | 0.277 | -0.6722 | 1.2351 | 0.5687 | 1.0922 | -0.0834 | 2.2817 | 0.0687 | 0.0415 |
| Total phosphorus, µg/L | AP-IN | 0.5347 | 0.0618 | 1.0098 | 0.0266 | -0.0096 | -0.7455 | 0.7318 | 0.9797 | 0.0288 |
| DOC, mg/L | BB-1 | 1.1414 | 0.5949 | 1.6908 | 0 | 1.1077 | 0.3308 | 1.8906 | 0.0051 | 0.8925 |
| DOC, mg/L | CB-1 | 1.4999 | 0.9574 | 2.0454 | 0 | 1.6713 | 0.8668 | 2.4822 | 0 | 0.566 |
| DOC, mg/L | LB-1 | 1.2376 | 0.7928 | 1.6845 | 0 | 1.3173 | 0.5225 | 2.1183 | 0.0011 | 0.7884 |
| DOC, mg/L | AP-IN | 1.0593 | 0.7903 | 1.329 | 0 | 1.1168 | 0.7628 | 1.472 | 0 | 0.6673 |
| AP-IN phosphorus reaches p = 0.03 in this model without rain and 0.98 with it. The seasonal Kendall test finds no trend (p = 0.47). |   |   |   |   |   |   |   |   |   |   |
| B. Yearly weather at the plant |   |   |   |   |   |   |   |   |   |   |
| Year | Precip., in | Snow, in | Mean temp., F |   |   |   |   |   |   |   |
| 2013 | 40.98 | 68.9 | 44.75 |   |   |   |   |   |   |   |
| 2014 | 39.5 | 92.1 | 44.0833 |   |   |   |   |   |   |   |
| 2015 | 38.01 | 61 | 43.9917 |   |   |   |   |   |   |   |
| 2016 | 34.82 | 54.8 | 43.825 |   |   |   |   |   |   |   |
| 2017 | 38.9 | 98.4 | 44.325 |   |   |   |   |   |   |   |
| 2018 | 44.6 | 82.8 | 45.6167 |   |   |   |   |   |   |   |
| 2019 | 43.9 | 52.3 | 45.575 |   |   |   |   |   |   |   |
| 2020 | 38.6 | 76.4 | 44.4167 |   |   |   |   |   |   |   |
| 2021 | 42.7 | 67.3 | 44.6667 |   |   |   |   |   |   |   |
| 2022 | 44.09 | 66 | 44.1667 |   |   |   |   |   |   |   |
| 2023 | 53.2 | 63 | 43.4667 |   |   |   |   |   |   |   |
| 2024 | 48.38 | 49.9 | 44.8583 |   |   |   |   |   |   |   |
| 2025 | 41.2 | 96.5 | 44.6 |   |   |   |   |   |   |   |
| C. Trend in flow at sampling |   |   |   |   |   |   |   |   |   |   |
| Brook | Station | % per year | 95% low | 95% high | p |   |   |   |   |   |
| Bowden Brook | BB-1 | 2.6562 | -0.1291 | 5.4448 | 0.0623 |   |   |   |   |   |
| Crockett Brook | CB-1 | 2.7272 | -0.4981 | 5.1481 | 0.0729 |   |   |   |   |   |
| Ledge Brook | LB-1 | 2.4951 | -1.0419 | 5.7075 | 0.2066 |   |   |   |   |   |
| D. Difference from the reference brook (station minus LB-1, same months) |   |   |   |   |   |   |   |   |   |   |
| Parameter | Station | Months | % per year | 95% low | 95% high | p |   |   |   |   |
| Chloride, mg/L | BB-1 | 135 | 2.9864 | 1.3428 | 5.0698 | 0.0025 |   |   |   |   |
| Chloride, mg/L | CB-1 | 135 | -1.6026 | -3.339 | 0.2591 | 0.0789 |   |   |   |   |
| Chloride, mg/L | AP-IN | 134 | 1.7387 | 0.6115 | 2.7876 | 0.0049 |   |   |   |   |
| Total phosphorus, µg/L | BB-1 | 135 | -0.1534 | -1.148 | 0.7957 | 0.6743 |   |   |   |   |
| Total phosphorus, µg/L | CB-1 | 135 | 3.7213 | 1.0663 | 6.616 | 0.0063 |   |   |   |   |
| Total phosphorus, µg/L | AP-IN | 134 | -0.1126 | -1.2046 | 1.3399 | 0.8757 |   |   |   |   |
| DOC, mg/L | BB-1 | 135 | 0.0238 | -0.6166 | 0.6744 | 0.9135 |   |   |   |   |
| DOC, mg/L | CB-1 | 135 | 0.2467 | -0.8334 | 1.3243 | 0.7023 |   |   |   |   |
| DOC, mg/L | AP-IN | 134 | -0.2793 | -1.059 | 0.1176 | 0.1252 |   |   |   |   |
| DOC at the other stations is not rising faster than at Ledge Brook. |   |   |   |   |   |   |   |   |   |   |
| E. Sensitivity runs |   |   |   |   |   |   |   |   |   |   |
| Change | Station | n | Parameter | % per year | 95% low | 95% high | p | Result | Main result | Same? |
| Leave out ice-estimated flows | BB-1 | 125 | Chloride | 3.3243 | 1.8716 | 4.8601 | 0.0007 | Up | Up | Yes |
| LOWESS span 0.3 | BB-1 | 140 | Chloride | 3.3122 | 1.8465 | 4.7876 | 0.0009 | Up | Up | Yes |
| LOWESS span 0.7 | BB-1 | 140 | Chloride | 3.3361 | 1.8338 | 4.9215 | 0.0007 | Up | Up | Yes |
| Leave out dry months, Jul-Oct 2025 | BB-1 | 136 | Chloride | 3.343 | 1.776 | 4.9182 | 0.0008 | Up | Up | Yes |
| Leave out 3 samples taken upstream, 2017 | BB-1 | 137 | Chloride | 3.2988 | 1.8055 | 4.7381 | 0.0011 | Up | Up | Yes |
| Stop at December 2024 | BB-1 | 128 | Chloride | 3.5462 | 1.9636 | 5.1812 | 0.0011 | Up | Up | Yes |
| Leave out ice-estimated flows | CB-1 | 124 | Chloride | -1.3246 | -3.5527 | 0.6881 | 0.2145 | No trend | No trend | Yes |
| LOWESS span 0.3 | CB-1 | 141 | Chloride | -1.0825 | -2.984 | 0.814 | 0.2793 | No trend | No trend | Yes |

… (46 more rows in the original file)

**Sheet: Data used**

| Routine monthly results used in the tests |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Value used: half the reporting limit for non-detects (U). Corrected value: old-lab phosphorus x the factor in Lab comparison. Flow-adjusted: LOWESS residual returned to concentration units at the station median. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Station | Date | Analyte | Result | Units | Qualifier | Lab | Reporting limit | Flow, cfs | Value used | Corrected value | Flow-adjusted value |
| 140114-BB1 | BB-1 | 2014-01-14 | CL | 18.8 | mg/L |   | DEL | 1 | 15.4 | 18.8 | 18.8 | 20.53 |
| 140211-BB1 | BB-1 | 2014-02-11 | CL | 20.1 | mg/L |   | DEL | 1 | 14.3 | 20.1 | 20.1 | 21.7364 |
| 140311-BB1 | BB-1 | 2014-03-11 | CL | 26.2 | mg/L |   | DEL | 1 | 11.1 | 26.2 | 26.2 | 27.2265 |
| 140408-BB1 | BB-1 | 2014-04-08 | CL | 15.7 | mg/L |   | DEL | 1 | 45.6 | 15.7 | 15.7 | 18.9451 |
| 140513-BB1 | BB-1 | 2014-05-13 | CL | 18.5 | mg/L |   | DEL | 1 | 12.4 | 18.5 | 18.5 | 19.5721 |
| 140610-BB1 | BB-1 | 2014-06-10 | CL | 22.5 | mg/L |   | DEL | 1 | 6.15 | 22.5 | 22.5 | 20.5564 |
| 140708-BB1 | BB-1 | 2014-07-08 | CL | 22.4 | mg/L |   | DEL | 1 | 4.52 | 22.4 | 22.4 | 19.3895 |
| 140812-BB1 | BB-1 | 2014-08-12 | CL | 24 | mg/L |   | DEL | 1 | 3.4 | 24 | 24 | 19.6652 |
| 140909-BB1 | BB-1 | 2014-09-09 | CL | 24.5 | mg/L |   | DEL | 1 | 4.11 | 24.5 | 24.5 | 20.797 |
| 141014-BB1 | BB-1 | 2014-10-14 | CL | 26.2 | mg/L |   | DEL | 1 | 3.52 | 26.2 | 26.2 | 21.6079 |
| 141111-BB1 | BB-1 | 2014-11-11 | CL | 20.9 | mg/L |   | DEL | 1 | 8.4 | 20.9 | 20.9 | 20.3713 |
| 141209-BB1 | BB-1 | 2014-12-09 | CL | 17.3 | mg/L |   | DEL | 1 | 24.9 | 17.3 | 17.3 | 19.6898 |
| 150113-BB1 | BB-1 | 2015-01-13 | CL | 23.3 | mg/L |   | DEL | 1 | 10.9 | 23.3 | 23.3 | 24.1316 |
| 150310-BB1 | BB-1 | 2015-03-10 | CL | 19.1 | mg/L |   | DEL | 1 | 21.9 | 19.1 | 19.1 | 21.5083 |
| 150414-BB1 | BB-1 | 2015-04-14 | CL | 17.9 | mg/L |   | DEL | 1 | 20.4 | 17.9 | 17.9 | 20.0809 |
| 150512-BB1 | BB-1 | 2015-05-12 | CL | 21.3 | mg/L |   | DEL | 1 | 6.57 | 21.3 | 21.3 | 19.7401 |
| 150609-BB1 | BB-1 | 2015-06-09 | CL | 18.3 | mg/L |   | DEL | 1 | 11.4 | 18.3 | 18.3 | 19.1041 |
| 150714-BB1 | BB-1 | 2015-07-14 | CL | 28.6 | mg/L |   | DEL | 1 | 5.09 | 28.6 | 28.6 | 25.359 |
| 150811-BB1 | BB-1 | 2015-08-11 | CL | 28.3 | mg/L |   | DEL | 1 | 2.09 | 28.3 | 28.3 | 21.7884 |
| 150908-BB1 | BB-1 | 2015-09-08 | CL | 25.1 | mg/L |   | DEL | 1 | 3.32 | 25.1 | 25.1 | 20.4753 |
| 151013-BB1 | BB-1 | 2015-10-13 | CL | 18 | mg/L |   | DEL | 1 | 9.8 | 18 | 18 | 18.1966 |
| 151110-BB1 | BB-1 | 2015-11-10 | CL | 19.4 | mg/L |   | DEL | 1 | 15.4 | 19.4 | 19.4 | 21.1852 |
| 151208-BB1 | BB-1 | 2015-12-08 | CL | 18.5 | mg/L |   | DEL | 1 | 17.6 | 18.5 | 18.5 | 20.5339 |
| 160112-BB1 | BB-1 | 2016-01-12 | CL | 20.1 | mg/L |   | DEL | 1 | 18.8 | 20.1 | 20.1 | 22.4294 |
| 160209-BB1 | BB-1 | 2016-02-09 | CL | 19.7 | mg/L |   | DEL | 1 | 15.1 | 19.7 | 19.7 | 21.4657 |
| 160309-BB1 | BB-1 | 2016-03-09 | CL | 20.5 | mg/L |   | DEL | 1 | 14.1 | 20.5 | 20.5 | 22.1303 |
| 160412-BB1 | BB-1 | 2016-04-12 | CL | 15.2 | mg/L |   | DEL | 1 | 16.3 | 15.2 | 15.2 | 16.7304 |
| 160510-BB1 | BB-1 | 2016-05-10 | CL | 21 | mg/L |   | DEL | 1 | 12.2 | 21 | 21 | 22.1602 |
| 160614-BB1 | BB-1 | 2016-06-14 | CL | 21.1 | mg/L |   | DEL | 1 | 8.22 | 21.1 | 21.1 | 20.4748 |
| 160712-BB1 | BB-1 | 2016-07-12 | CL | 24.3 | mg/L |   | DEL | 1 | 6.27 | 24.3 | 24.3 | 22.2975 |
| 160809-BB1 | BB-1 | 2016-08-09 | CL | 22.2 | mg/L |   | DEL | 1 | 6.05 | 22.2 | 22.2 | 20.2084 |
| 160913-BB1 | BB-1 | 2016-09-13 | CL | 22.1 | mg/L |   | DEL | 1 | 5.29 | 22.1 | 22.1 | 19.6867 |
| 161011-BB1 | BB-1 | 2016-10-11 | CL | 17.3 | mg/L |   | DEL | 1 | 13.8 | 17.3 | 17.3 | 18.6204 |
| 161108-BB1 | BB-1 | 2016-11-08 | CL | 18.8 | mg/L |   | DEL | 1 | 24.3 | 18.8 | 18.8 | 21.3482 |
| 161213-BB1 | BB-1 | 2016-12-13 | CL | 24.8 | mg/L |   | DEL | 1 | 6.99 | 24.8 | 24.8 | 23.2905 |
| 170110-BB1 | BB-1 | 2017-01-10 | CL | 20.7 | mg/L |   | DEL | 1 | 7.6 | 20.7 | 20.7 | 19.7798 |
| 170214-BB1 | BB-1 | 2017-02-14 | CL | 24.5 | mg/L |   | DEL | 1 | 5.8 | 24.5 | 24.5 | 22.1279 |
| 170314-BB1 | BB-1 | 2017-03-14 | CL | 22.6 | mg/L |   | DEL | 1 | 7.84 | 22.6 | 22.6 | 21.7286 |
| 170412-BB1 | BB-1 | 2017-04-12 | CL | 24 | mg/L |   | DEL | 1 | 7.5 | 24 | 24 | 22.8722 |
| 170509-BB1 | BB-1 | 2017-05-09 | CL | 16.8 | mg/L |   | DEL | 1 | 31.8 | 16.8 | 16.8 | 19.5816 |
| 170613-BB1 | BB-1 | 2017-06-13 | CL | 24.8 | mg/L |   | DEL | 1 | 7.15 | 24.8 | 24.8 | 23.4063 |
| 170711-BB1 | BB-1 | 2017-07-11 | CL | 29.4 | mg/L |   | DEL | 1 | 3.03 | 29.4 | 29.4 | 23.6258 |
| 170808-BB1 | BB-1 | 2017-08-08 | CL | 30 | mg/L |   | DEL | 1 | 1.18 | 30 | 30 | 21.614 |
| 170912-BB1 | BB-1 | 2017-09-12 | CL | 25.3 | mg/L |   | DEL | 1 | 5.98 | 25.3 | 25.3 | 22.9729 |
| 171010-BB1 | BB-1 | 2017-10-10 | CL | 23.9 | mg/L |   | DEL | 1 | 7.09 | 23.9 | 23.9 | 22.5154 |
| 171114-BB1 | BB-1 | 2017-11-14 | CL | 22.1 | mg/L |   | DEL | 1 | 9.52 | 22.1 | 22.1 | 22.1819 |
| 171213-BB1 | BB-1 | 2017-12-13 | CL | 24.3 | mg/L |   | DEL | 1 | 7.62 | 24.3 | 24.3 | 23.2321 |
| 180110-BB1 | BB-1 | 2018-01-10 | CL | 24.5 | mg/L |   | DEL | 1 | 7.05 | 24.5 | 24.5 | 23.052 |
| 180214-BB1 | BB-1 | 2018-02-14 | CL | 25.7 | mg/L |   | DEL | 1 | 11 | 25.7 | 25.7 | 26.6647 |
| 180313-BB1 | BB-1 | 2018-03-13 | CL | 20.6 | mg/L |   | DEL | 1 | 14 | 20.6 | 20.6 | 22.2186 |
| 180410-BB1 | BB-1 | 2018-04-10 | CL | 22.3 | mg/L |   | DEL | 1 | 26.9 | 22.3 | 22.3 | 25.5709 |
| 180508-BB1 | BB-1 | 2018-05-08 | CL | 22.4 | mg/L |   | DEL | 1 | 7.43 | 22.4 | 22.4 | 21.3096 |
| 180612-BB1 | BB-1 | 2018-06-12 | CL | 18.9 | mg/L |   | DEL | 1 | 24.6 | 18.9 | 18.9 | 21.4863 |
| 180710-BB1 | BB-1 | 2018-07-10 | CL | 27.7 | mg/L |   | DEL | 1 | 4.7 | 27.7 | 27.7 | 24.1819 |
| 180814-BB1 | BB-1 | 2018-08-14 | CL | 29.2 | mg/L |   | DEL | 1 | 2.92 | 29.2 | 29.2 | 23.35 |
| 180912-BB1 | BB-1 | 2018-09-12 | CL | 24.9 | mg/L |   | DEL | 1 | 3.37 | 24.9 | 24.9 | 20.369 |
| 181009-BB1 | BB-1 | 2018-10-09 | CL | 19.6 | mg/L |   | DEL | 1 | 22.2 | 19.6 | 19.6 | 22.091 |

… (1,614 more rows in the original file)

## OVWD\_trend\_review\_2014-2025.docx

[Open the file](output/OVWD_trend_review_2014-2025.docx) · Word document, 520 KB

Prepared for Orrin Valley Water District, Source Protection Committee

Thibodeau Harlow Associates, Bangor, Maine. January 2026

Scott Walsh, Statistician

#### 1. What we found

**What is going up, and what is going down?**

- **Chloride** is rising in Bowden Brook (3.3% a year) and in raw water at the intake (1.8% a year). In Crockett Brook it rose until 2020 and has fallen since. Ledge Brook, the forested reference, has not changed.

- **Phosphorus** is rising in Crockett Brook, by about 3.6% a year. We found no trend in the other brooks or at the intake.

- **DOC** (dissolved organic carbon) is rising slowly, 1.0% to 1.6% a year, at all four stations.

- **Over the twelve years as a whole, nothing is going down.** The one clear fall is chloride in Crockett Brook since 2020.

**How sure are we?** Very sure of the direction of each rise: if nothing were really changing, a pattern as strong as any of these would turn up less than once in 100 tries. The speeds are less certain. Figure 1 and Table 1 give the likely range for each.

**Is the drop in phosphorus real?** No. It comes from the change of laboratory. When both labs tested the same water in 2019, the new lab read 18% lower on average, and lower in all 24 pairs. Once the older results are put on the new lab’s footing, the drop disappears.

**Is it just wet years?** No. The last few years were wetter, but allowing for the amount of water in the brooks changes the rates only slightly and changes none of the findings.

**Is chloride following road salt, and does the brine show?** Yes to both. Chloride rose in Bowden Brook as more salt was used there. In Crockett Brook it turned down in the winter the Town began using brine, and by 2025 it was more than a third below its peak. Fewer storms helped, so brine does not deserve all the credit.

(picture: Chart of yearly percent change with 95 percent intervals for chloride, phosphorus and DOC at four stations. Values are in Table 1.)

Figure 1. Yearly rate of change, 2014–2025. Dots are the best estimates and bars the 95% intervals. Orange marks a clear trend; gray marks no clear trend.

#### 2. Results

Table 1. Trend results, January 2014 to December 2025

| **Parameter**          | **Station** | **n** | **Non-detects** | **Median** | **Trend, % per year** | **95% interval** | **Trend, units per year** | **p**   | **Result** |
|------------------------|-------------|-------|-----------------|------------|-----------------------|------------------|---------------------------|---------|------------|
| Chloride, mg/L         | BB-1        | 140   | 0               | 24.5       | +3.3                  | +1.9 to +4.9     | +0.81                     | \<0.001 | **Up**     |
| Chloride, mg/L         | CB-1        | 141   | 0               | 49.9       | −1.2                  | −3.1 to +0.7     | −0.61                     | 0.223   | No trend ᵃ |
| Chloride, mg/L         | LB-1        | 135   | 0               | 1.90       | +0.1                  | −0.6 to +0.8     | 0.00                      | 0.649   | No trend   |
| Chloride, mg/L         | AP-IN       | 141   | 0               | 10.5       | +1.8                  | +1.1 to +2.4     | +0.19                     | \<0.001 | **Up**     |
| Total phosphorus, µg/L | BB-1        | 140   | 0               | 10.9       | −0.1                  | −0.9 to +0.7     | −0.01                     | 0.979   | No trend   |
| Total phosphorus, µg/L | CB-1        | 141   | 0               | 21.1       | +3.6                  | +1.6 to +5.7     | +0.76                     | 0.001   | **Up**     |
| Total phosphorus, µg/L | LB-1        | 135   | 2               | 6.0        | +0.3                  | −0.3 to +1.0     | +0.02                     | 0.374   | No trend   |
| Total phosphorus, µg/L | AP-IN       | 141   | 0               | 6.4        | +0.3                  | −0.3 to +0.8     | +0.02                     | 0.472   | No trend   |
| DOC, mg/L              | BB-1        | 140   | 0               | 6.6        | +1.4                  | +0.5 to +2.5     | +0.09                     | 0.004   | **Up**     |
| DOC, mg/L              | CB-1        | 141   | 0               | 5.0        | +1.6                  | +0.4 to +2.9     | +0.08                     | 0.006   | **Up**     |
| DOC, mg/L              | LB-1        | 135   | 0               | 6.0        | +1.4                  | +0.4 to +2.6     | +0.09                     | 0.005   | **Up**     |
| DOC, mg/L              | AP-IN       | 141   | 0               | 4.1        | +1.0                  | +0.4 to +1.7     | +0.04                     | 0.001   | **Up**     |

BB-1 Bowden Brook, CB-1 Crockett Brook, LB-1 Ledge Brook (reference), AP-IN intake. Same layout as Table 2 of the 2019 review. BB-1, CB-1 and LB-1 flow-adjusted; AP-IN not adjusted. n is the number of monthly samples. Phosphorus is corrected for the lab change, so its medians are about 18% lower than old-lab values in the 2019 review.

ᵃ Two opposite trends that cancel: up 4.5% a year through October 2020, then down 5.5% a year. See section 4.

**How to read it.** The 95% interval is the range that probably holds the true rate. If it includes zero, we cannot say which way things are moving. The p value is the chance of seeing a pattern this strong if nothing were changing; we report Up or Down when it is below 0.05, as in 2019. “No trend” means none was found. It does not prove that nothing changed.

**Compared with the 2019 review.** The rise in chloride at Bowden Brook and the intake has continued (2019 rates: 1.9% and 1.7% a year). The rise then seen in Crockett Brook has reversed. DOC was rising only at the intake in 2019; with twelve years of data the rise is clear in the brooks too. Chloride at the intake, about 11.6 mg/L in 2025, is far below the federal secondary standard of 250 mg/L, which is set for taste.

#### 3. Phosphorus and the change of laboratory

The District changed labs in July 2019, and the new lab measures phosphorus by a different method. From April to September 2019 each sample was split and sent to both labs. The new lab read lower every time, by 18% on average (95% interval 16% to 21%). The gap was similar at all four stations. Chloride and DOC showed no difference, so those results need no correction.

(picture: Left: scatter of 24 split samples, all below the line of agreement. Center: intake phosphorus appears to drop as reported but is flat once corrected. Right: Crockett Brook phosphorus rises more clearly once corrected.)

Figure 2. Phosphorus and the lab change. Left: the 24 split samples. Center and right: yearly medians as reported, and with old-lab results lowered by 18%.

Table 2. Phosphorus trend before and after the lab correction, % per year

| **Station**    | **As reported** | **95% interval** | **Result** | **Corrected** | **95% interval** | **Result** |
|----------------|-----------------|------------------|------------|---------------|------------------|------------|
| Bowden Brook   | −2.5            | −4.9 to −0.6     | Down       | −0.1          | −0.9 to +0.7     | No trend   |
| Crockett Brook | +1.3            | +0.1 to +2.3     | Up         | +3.6          | +1.6 to +5.7     | Up         |
| Ledge Brook    | −2.2            | −3.9 to −0.5     | Down       | +0.3          | −0.3 to +1.0     | No trend   |
| Intake         | −1.9            | −3.5 to −0.4     | Down       | +0.3          | −0.3 to +0.8     | No trend   |

**The lower numbers are not a success in the watershed.** Uncorrected, phosphorus seems to fall by 2% to 3% a year in Bowden Brook, Ledge Brook and the intake. That includes conservation land where nothing changed. With the correction, all three are flat.

**The correction also uncovers a rise in Crockett Brook.** The lab change had been hiding most of it. The direction is solid: phosphorus rises there even without the correction. The speed is less so. Most of the increase came between 2018 and 2021, across the lab change, and neither lab’s results show a clear trend on their own. The watershed has been building up, with hard surfaces growing from 11% of the area in 2014 to 16% in 2024. That is a likely place to look, but we have not tested it as the cause.

#### 4. Chloride and road salt

(picture: Monthly chloride at four stations. Bowden Brook and the intake rise, Crockett Brook rises to 2020 then falls, Ledge Brook is flat.)

Figure 3. Chloride, 2014–2025. Points are monthly samples; the line is a smooth through time. Each panel has its own scale.

**Crockett Brook turned around when brine began.** Chloride rose 4.5% a year through October 2020 (95% interval 3.1% to 5.8%). It has since fallen 5.5% a year (4.9% to 7.3%). The yearly level went from 64 mg/L in 2019–20 to 41 in 2024–25, below the 48 of 2013–14. Bowden Brook and the intake did not turn down, and Ledge Brook stayed flat, so a region-wide cause is unlikely.

**Bowden Brook follows its salt too, in the other direction.** Recorded salt went from 322 tons in 2013–14 to 434 in 2024–25. Nearly all of the increase is State salt on River Road, where the climbing lane opened and treatment was stepped up in November 2017. Chloride climbed fastest up to 2020. Since then the rate has been lower (1.1% a year) and is not clearly different from zero.

**The intake is still rising**, by 1.6% a year since late 2020. The pond takes about two years to turn over and mixes water from all three brooks, so it responds slowly to the gain in Crockett Brook and also takes in the increase from Bowden Brook.

(picture: Four panels. Crockett Brook chloride peaks at 64 in 2019-20 and falls to 41 as Town salt drops. Bowden Brook chloride rises from 21 to 27 as State salt rises.)

Figure 4. Chloride and recorded road salt, by winter. Chloride is the flow-adjusted median from November through the next October; for 2013–14 it starts in January. Salt is November through April, with brine counted as dry salt.

Table 3. Five winters before and after brine began (averages per winter)

|                                              | **2015–16 to 2019–20** | **2020–21 to 2024–25** | **Change** |
|----------------------------------------------|------------------------|------------------------|------------|
| Storms treated                               | 30                     | 26                     | −13%       |
| Crockett: Town salt, tons                    | 147                    | 98                     | −33%       |
| Crockett: Town salt per storm, tons          | 4.9                    | 3.8                    | −24%       |
| Crockett: all recorded salt, tons            | 212                    | 163                    | −23%       |
| Crockett: chloride, mg/L                     | 55.4                   | 46.7                   | −16%       |
| Bowden: Town salt per storm, tons (no brine) | 3.2                    | 3.6                    | +11%       |
| Bowden: all recorded salt, tons              | 362                    | 397                    | +10%       |
| Bowden: chloride, mg/L                       | 23.4                   | 27.2                   | +16%       |
| Ledge: chloride, mg/L (no salt)              | 1.9                    | 1.9                    | 0%         |

**How much is brine?** Town salt on the Crockett routes fell by a third. Part of that is fewer storms to treat (down 13%). But salt per storm also fell by 24%, while on the Town’s Bowden routes, which did not change, it rose. So most of the saving came from the new practice. The brook’s average fell by less than the salt did, partly because chloride was still dropping through those five years, which is what we would expect if older salt is washing out of the ground.

**How strong is the link?** In both brooks, years with more salt were years with more chloride (correlation 0.83 in Crockett and 0.82 in Bowden, where 1 is a perfect match). Twelve winters is a small number, and in Bowden both simply rose together. The Crockett evidence is stronger because chloride went up and then down with the salt.

#### 5. DOC and the wet years

(picture: DOC yearly medians rise slowly at all four stations.)

Figure 5. DOC by year. Yearly medians, flow-adjusted at the brooks.

DOC is rising at nearly the same pace everywhere, including Ledge Brook, which is 99% forest. Once Ledge Brook’s rise is taken away, nothing is left at the other stations. That points to something shared across the region rather than anything in one watershed. These data cannot say what it is.

Precipitation averaged 38 inches a year in 2014–2017 and 47 in 2022–2025. Flow adjustment takes most of this out at the brooks: with and without it, the rates differ by about half a point a year at most, and every result stays the same. The intake has no flow to adjust for, so we checked it against rainfall over the previous twelve months. Its chloride and DOC rises held.

#### 6. Method, and where it differs from 2019

The method is the 2019 method: seasonal Kendall tests by month, LOWESS flow adjustment (span 0.5), seasonal Sen slopes, non-detects at half the reporting limit, and a 0.05 decision level. Run on 2014–2018 alone, our calculation reproduces every row of the 2019 table. We departed from it, or added to it, in four places:

| **What we did**                                               | **Why**                                                                                                             | **What it changes**                                                                                                              |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Multiplied old-lab phosphorus results by 0.817 before testing | The labs differ by 18%. Left alone, the change of lab looks like a trend.                                           | Three false “Down” results become “No trend”. Crockett Brook goes from +1.3% to +3.6% a year.                                    |
| Corrected for serial correlation (Hirsch and Slack, 1984)     | The 2019 review said to do this once about ten years were available.                                                | Most intervals are wider than under the 2019 calculation. Without it, Crockett Brook chloride would be listed as “Down” overall. |
| Also tested chloride before and after November 2020           | One twelve-year trend hides the turn in Crockett Brook. The date is when brine began, not one picked from the data. | Adds the before and after rates in section 4. Each part is under ten years, so, as in 2019, serial correlation is not corrected. |
| Checked the intake against rainfall                           | The 2019 method makes no allowance for wet years at the intake.                                                     | Nothing. The rises hold.                                                                                                         |

#### 7. Limits and suggestions

**Limits.** Samples are taken on fixed dates, so storms are lightly represented; the results describe ordinary conditions, not storm loads. Salt used by private contractors on parking lots and driveways is not recorded, and it may matter most in Crockett Brook. Finally, this is one brook with brine and no second one to confirm it. The timing and the comparison brooks make a good case, not proof.

**What else we checked.** We repeated the tests without ice-estimated flows, without the three Bowden Brook samples taken upstream in 2017, without results analyzed late, without the dry months of 2025, and with the record stopped at 2024. No result changed. The seven rises also hold after allowing for the fact that we ran twelve tests at once. One result is close to the line: if the true gap between the labs is at the wide end of its range (21%), phosphorus at Ledge Brook would show a very slow rise of 0.6% a year.

**What we suggest.**

1.  Do not report the phosphorus drop as an improvement. Use the corrected figures for any comparison that spans July 2019.

2.  Tell the Town that its change shows in Crockett Brook. Any similar gain in Bowden Brook depends mostly on the State, which applied 77% of the recorded salt there last winter.

3.  Look into phosphorus in Crockett Brook, starting with upstream and downstream samples around the newer development.

4.  Ask the larger parking-lot owners on Upper Main Street for their salt use.

5.  If the lab or a method ever changes again, split samples first, as was done in 2019.

Full results, the lab pairs, the yearly chloride and salt figures, and further checks are in the workbook OVWD_trend_results_2014-2025.xlsx.
