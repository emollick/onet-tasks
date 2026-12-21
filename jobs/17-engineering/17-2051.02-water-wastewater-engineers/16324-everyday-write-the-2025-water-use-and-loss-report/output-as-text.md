# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Telge\_Prairie\_MUD\_2025\_Water\_Balance.xlsx

[Open the file](output/Telge_Prairie_MUD_2025_Water_Balance.xlsx) · Excel workbook, 114 KB

**Sheet: Read me**

| Telge Prairie MUD: 2025 water balance calculations |   |
|---|---|
| Supports the 2025 Annual Water Use and Water Loss Report. Volumes in thousand gallons (kgal) unless a heading says otherwise. |   |
| Sheet | What is in it |
| Inputs | Every constant, with its source. Change a value here and everything follows. |
| Production | Daily log, corrected meter by meter. |
| Billing | Consumption, accounts, revenue, meter groups, District facilities. |
| Meter tests | Bench tests and the composite customer meter accuracy. |
| Leak log | All 65 leaks, with reported and survey leaks separated. |
| Flushing and other | Unbilled, unmetered water. |
| Report tables | Tables 1 to 8 as printed. |
| 2025 programs | Leak survey payback and other program results. |
| Budget 2026 | How the \$150,000 split was worked out. |
| State filing | The same results in gallons for the May 1 filing. |
| Checks | Reconciliations, a rerun of the 2024 report's numbers, and what-ifs. |
| Colors |   |
| Blue text | Typed from a source file |
| Black text | Formula |
| Yellow fill | Assumption made for this report |
| Shaded | Headline result |
| To confirm before sealing and filing |   |
| Wholesale sale | 2,940 kgal to Bear Hollow MUD is from the interconnect meter, last verified 11/2023. The bookkeeper's invoice was not in the files. Please tie the two together. |
| Reported leaks | The 14 survey leaks are in "unreported and background leakage", because nobody reported them. Adding them to "reported" gives 2,035 kgal and changes no total. |
| Old Well 2 meter | It under-recorded about 1,802 kgal from January 1 to July 13. If the pumpage report to the Authority used raw readings, the \$3.95 fee on that water is about \$7,100. Worth checking how it was reported. |
| Large meter count | Meter group D equals apartments plus institutional plus hydrant meters in every month, so 35 permanent meters of 3 in and up are inferred. Please check against the meter list. |
| Large meter price | \$850 is taken as a full test and rebuild for each of the 14 apartment meters. |
| Estimated readings | Surface water on March 3 and 4 and Well 1 on November 9 are estimates. They are in the totals as logged. |
| State form | Entry names on "State filing" follow the usual audit order. The current form was not available, and its data-quality scoring questions are not answered here. |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every constant used in the calculations, with its source. Blue = typed from a source file. Yellow = an assumption made for this report. |   |   |   |
| Item | Value | Unit | Source / basis |
| System, 2025 |   |   |   |
| Days in year | 365 | days | 2025 calendar |
| Service population | 12700 | people | 06 System Data and Program Notes, s.1 |
| Active service connections, 12/31/25 | 4191 | conn | 06 System Data and Program Notes, s.1; ties to 02 Billing Summary, Accounts, Dec less hydrant meters |
| Inactive service connections | 31 | conn | 06 System Data and Program Notes, s.1 |
| Service connections for the audit | 4222 | conn | Active plus inactive |
| Miles of water main | 52.6 | mi | 06 System Data and Program Notes, s.1 |
| Average operating pressure | 58 | psi | 06 System Data and Program Notes, s.1 |
| Customer-side service line | 0 | mi | Zero because meters are at the property line |
| Source meter registration (meter reading / true volume) |   |   |   |
| Well 1 | 0.991 | ratio | 05 Verification, BBF-25-0311A, 3/11/25 |
| Well 2, old propeller meter | 0.964 | ratio | 05 Verification, BBF-25-0311B, 3/11/25 |
| Well 2, new magnetic meter | 1.003 | ratio | 05 Verification, BBF-25-0718, 7/18/25 |
| Surface water, Authority take point | 0.997 | ratio | 05 Verification, CFR-M-25-118, 9/23/25 |
| Bear Hollow interconnect meter | 1 | ratio | 01 Production Log, Meters &amp; notes: last verified 11/2023, use as read |
| First day on new Well 2 meter | 2025-07-18 | date | 01 Production Log and BBF-25-0718. Well 2 was off 7/14 to 7/17 |
| Method constants |   |   |   |
| Data handling errors, share of billed metered | 0.0025 | ratio | 07 2024 report, Appendix A (default) |
| Unauthorized use, share of system input | 0.0025 | ratio | 07 2024 report, Appendix A (default) |
| Meter test weight, low flow | 0.15 | ratio | 06 System Data and Program Notes, s.4 |
| Meter test weight, middle flow | 0.7 | ratio | 06 System Data and Program Notes, s.4 |
| Meter test weight, high flow | 0.15 | ratio | 06 System Data and Program Notes, s.4 |
| Unit costs, 2025 |   |   |   |
| Authority groundwater pumpage fee | 3.95 | \$/kgal | 06 System Data and Program Notes, s.2 |
| Well power and chemicals | 0.38 | \$/kgal | 06 System Data and Program Notes, s.2 |
| Authority surface water rate | 4.4 | \$/kgal | 06 System Data and Program Notes, s.2 |
| Surface water repumping power and chemicals | 0.14 | \$/kgal | 06 System Data and Program Notes, s.2 |
| Conservation plan goals |   |   |   |
| Total GPCD, 2029 goal | 122 | GPCD | 08 Conservation Plan, Table 4-1 |
| Total GPCD, 2034 goal | 118 | GPCD | 08 Conservation Plan, Table 4-1 |
| Residential GPCD, 2029 goal | 85 | GPCD | 08 Conservation Plan, Table 4-1 |
| Residential GPCD, 2034 goal | 82 | GPCD | 08 Conservation Plan, Table 4-1 |
| Water loss GPCD, 2029 goal | 11 | GPCD | 08 Conservation Plan, Table 4-1 |
| Water loss GPCD, 2034 goal | 9 | GPCD | 08 Conservation Plan, Table 4-1 |
| Water loss % of input, 2029 goal | 0.09 | ratio | 08 Conservation Plan, Table 4-1 |
| Water loss % of input, 2034 goal | 0.08 | ratio | 08 Conservation Plan, Table 4-1 |
| 2024 values, from last year's report |   |   |   |
| Days in year, 2024 | 366 | days | 07 2024 report, Appendix A |
| Population, 2024 | 12430 | people | 07 2024 report, s.2 |
| Service connections, 2024 | 4172 | conn | 07 2024 report, s.2 |
| Miles of main, 2024 | 52.1 | mi | 07 2024 report, s.2 |
| Well 1 registered, 2024 | 116029 | kgal | 07 2024 report, Table 1 |
| Well 2 registered, 2024 | 99262 | kgal | 07 2024 report, Table 1 |
| Surface water registered, 2024 | 375641 | kgal | 07 2024 report, Table 1 |
| Well 1 accuracy, 2024 | 0.994 | ratio | 07 2024 report, Table 1 |
| Well 2 accuracy, 2024 | 0.969 | ratio | 07 2024 report, Table 1 |
| Surface water accuracy, 2024 | 0.998 | ratio | 07 2024 report, Table 1 |
| System input volume, 2024 | 595561 | kgal | 07 2024 report, Table 1 |
| Billed metered, 2024 | 521160 | kgal | 07 2024 report, Table 2 |
| Unbilled metered, 2024 | 4010 | kgal | 07 2024 report, Table 4 |
| Unbilled unmetered, 2024 | 4980 | kgal | 07 2024 report, Table 4 |
| Water losses, 2024 | 65411 | kgal | 07 2024 report, Table 4 |
| Apparent losses, 2024 | 20020 | kgal | 07 2024 report, Table 4 |
| Customer meter under-registration, 2024 | 17228 | kgal | 07 2024 report, Table 4 |
| Data handling errors, 2024 | 1303 | kgal | 07 2024 report, Table 4 |
| Unauthorized consumption, 2024 | 1489 | kgal | 07 2024 report, Table 4 |
| Real losses, 2024 | 45391 | kgal | 07 2024 report, Table 4 |

… (40 more rows in the original file)

**Sheet: Production**

| Daily production, as registered and corrected |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Registered volumes are from the operator's log. Corrected = registered / meter registration. Flag E days are estimated readings already in the log. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Well 1 | Well 2 | Surface water | Out to Bear Hollow | Well 2 meter registration | Well 1 corrected | Well 2 corrected | Surface corrected | Export corrected | System input | Flag | Remarks |
| 2025-01-01 | 226 | 195 | 726 | 0 | 0.964 | 228.053 | 202.282 | 728.185 | 0 | 1158.52 |   |   |
| 2025-01-02 | 236 | 193 | 726 | 0 | 0.964 | 238.143 | 200.208 | 728.185 | 0 | 1166.54 |   |   |
| 2025-01-03 | 211 | 190 | 725 | 0 | 0.964 | 212.916 | 197.095 | 727.182 | 0 | 1137.19 |   |   |
| 2025-01-04 | 216 | 184 | 716 | 0 | 0.964 | 217.962 | 190.871 | 718.154 | 0 | 1126.99 |   |   |
| 2025-01-05 | 233 | 214 | 717 | 0 | 0.964 | 235.116 | 221.992 | 719.158 | 0 | 1176.27 |   |   |
| 2025-01-06 | 228 | 200 | 719 | 0 | 0.964 | 230.071 | 207.469 | 721.163 | 0 | 1158.7 |   |   |
| 2025-01-07 | 217 | 165 | 694 | 0 | 0.964 | 218.971 | 171.162 | 696.088 | 0 | 1086.22 |   |   |
| 2025-01-08 | 204 | 200 | 723 | 0 | 0.964 | 205.853 | 207.469 | 725.176 | 0 | 1138.5 |   |   |
| 2025-01-09 | 202 | 182 | 733 | 0 | 0.964 | 203.834 | 188.797 | 735.206 | 0 | 1127.84 |   |   |
| 2025-01-10 | 230 | 178 | 741 | 0 | 0.964 | 232.089 | 184.647 | 743.23 | 0 | 1159.97 |   |   |
| 2025-01-11 | 217 | 207 | 732 | 0 | 0.964 | 218.971 | 214.73 | 734.203 | 0 | 1167.9 |   |   |
| 2025-01-12 | 204 | 171 | 688 | 0 | 0.964 | 205.853 | 177.386 | 690.07 | 0 | 1073.31 |   |   |
| 2025-01-13 | 221 | 218 | 767 | 0 | 0.964 | 223.007 | 226.141 | 769.308 | 0 | 1218.46 |   |   |
| 2025-01-14 | 213 | 163 | 654 | 0 | 0.964 | 214.934 | 169.087 | 655.968 | 0 | 1039.99 |   |   |
| 2025-01-15 | 210 | 188 | 697 | 0 | 0.964 | 211.907 | 195.021 | 699.097 | 0 | 1106.03 |   |   |
| 2025-01-16 | 233 | 189 | 723 | 0 | 0.964 | 235.116 | 196.058 | 725.176 | 0 | 1156.35 |   |   |
| 2025-01-17 | 212 | 197 | 697 | 0 | 0.964 | 213.925 | 204.357 | 699.097 | 0 | 1117.38 |   |   |
| 2025-01-18 | 204 | 204 | 779 | 0 | 0.964 | 205.853 | 211.618 | 781.344 | 0 | 1198.82 |   |   |
| 2025-01-19 | 213 | 178 | 713 | 0 | 0.964 | 214.934 | 184.647 | 715.145 | 0 | 1114.73 |   |   |
| 2025-01-20 | 194 | 177 | 719 | 0 | 0.964 | 195.762 | 183.61 | 721.163 | 0 | 1100.54 |   |   |
| 2025-01-21 | 221 | 195 | 720 | 0 | 0.964 | 223.007 | 202.282 | 722.167 | 0 | 1147.46 |   | Hard freeze |
| 2025-01-22 | 202 | 162 | 702 | 0 | 0.964 | 203.834 | 168.05 | 704.112 | 0 | 1076 |   | Hard freeze |
| 2025-01-23 | 204 | 179 | 667 | 0 | 0.964 | 205.853 | 185.685 | 669.007 | 0 | 1060.54 |   |   |
| 2025-01-24 | 208 | 205 | 705 | 0 | 0.964 | 209.889 | 212.656 | 707.121 | 0 | 1129.67 |   |   |
| 2025-01-25 | 190 | 174 | 738 | 0 | 0.964 | 191.726 | 180.498 | 740.221 | 0 | 1112.44 |   |   |
| 2025-01-26 | 218 | 185 | 744 | 0 | 0.964 | 219.98 | 191.909 | 746.239 | 0 | 1158.13 |   |   |
| 2025-01-27 | 202 | 167 | 709 | 0 | 0.964 | 203.834 | 173.237 | 711.133 | 0 | 1088.2 |   |   |
| 2025-01-28 | 185 | 176 | 716 | 0 | 0.964 | 186.68 | 182.573 | 718.154 | 0 | 1087.41 |   |   |
| 2025-01-29 | 211 | 207 | 717 | 0 | 0.964 | 212.916 | 214.73 | 719.158 | 0 | 1146.8 |   |   |
| 2025-01-30 | 195 | 180 | 643 | 0 | 0.964 | 196.771 | 186.722 | 644.935 | 0 | 1028.43 |   |   |
| 2025-01-31 | 207 | 208 | 674 | 0 | 0.964 | 208.88 | 215.768 | 676.028 | 0 | 1100.68 |   |   |
| 2025-02-01 | 246 | 187 | 837 | 0 | 0.964 | 248.234 | 193.983 | 839.519 | 0 | 1281.74 |   |   |
| 2025-02-02 | 240 | 173 | 753 | 0 | 0.964 | 242.18 | 179.461 | 755.266 | 0 | 1176.91 |   |   |
| 2025-02-03 | 185 | 187 | 705 | 0 | 0.964 | 186.68 | 193.983 | 707.121 | 0 | 1087.78 |   |   |
| 2025-02-04 | 250 | 210 | 778 | 0 | 0.964 | 252.27 | 217.842 | 780.341 | 0 | 1250.45 |   |   |
| 2025-02-05 | 241 | 201 | 787 | 0 | 0.964 | 243.189 | 208.506 | 789.368 | 0 | 1241.06 |   |   |
| 2025-02-06 | 224 | 206 | 764 | 0 | 0.964 | 226.034 | 213.693 | 766.299 | 0 | 1206.03 |   |   |
| 2025-02-07 | 222 | 183 | 756 | 0 | 0.964 | 224.016 | 189.834 | 758.275 | 0 | 1172.12 |   |   |
| 2025-02-08 | 227 | 200 | 786 | 0 | 0.964 | 229.062 | 207.469 | 788.365 | 0 | 1224.9 |   |   |
| 2025-02-09 | 223 | 189 | 795 | 0 | 0.964 | 225.025 | 196.058 | 797.392 | 0 | 1218.48 |   |   |
| 2025-02-10 | 274 | 180 | 829 | 0 | 0.964 | 276.488 | 186.722 | 831.495 | 0 | 1294.7 |   |   |
| 2025-02-11 | 236 | 230 | 741 | 0 | 0.964 | 238.143 | 238.589 | 743.23 | 0 | 1219.96 |   |   |
| 2025-02-12 | 253 | 218 | 748 | 0 | 0.964 | 255.298 | 226.141 | 750.251 | 0 | 1231.69 |   |   |
| 2025-02-13 | 249 | 220 | 759 | 0 | 0.964 | 251.261 | 228.216 | 761.284 | 0 | 1240.76 |   |   |
| 2025-02-14 | 235 | 186 | 824 | 0 | 0.964 | 237.134 | 192.946 | 826.479 | 0 | 1256.56 |   |   |
| 2025-02-15 | 226 | 207 | 759 | 0 | 0.964 | 228.053 | 214.73 | 761.284 | 0 | 1204.07 |   |   |
| 2025-02-16 | 243 | 195 | 788 | 0 | 0.964 | 245.207 | 202.282 | 790.371 | 0 | 1237.86 |   |   |
| 2025-02-17 | 241 | 196 | 799 | 0 | 0.964 | 243.189 | 203.32 | 801.404 | 0 | 1247.91 |   |   |
| 2025-02-18 | 224 | 208 | 833 | 0 | 0.964 | 226.034 | 215.768 | 835.506 | 0 | 1277.31 |   |   |
| 2025-02-19 | 245 | 198 | 830 | 0 | 0.964 | 247.225 | 205.394 | 832.497 | 0 | 1285.12 |   |   |
| 2025-02-20 | 253 | 196 | 798 | 0 | 0.964 | 255.298 | 203.32 | 800.401 | 0 | 1259.02 |   |   |
| 2025-02-21 | 233 | 194 | 773 | 0 | 0.964 | 235.116 | 201.245 | 775.326 | 0 | 1211.69 |   |   |
| 2025-02-22 | 234 | 193 | 775 | 0 | 0.964 | 236.125 | 200.208 | 777.332 | 0 | 1213.66 |   |   |
| 2025-02-23 | 222 | 210 | 758 | 0 | 0.964 | 224.016 | 217.842 | 760.281 | 0 | 1202.14 |   |   |
| 2025-02-24 | 237 | 217 | 814 | 0 | 0.964 | 239.152 | 225.104 | 816.449 | 0 | 1280.71 |   |   |
| 2025-02-25 | 224 | 189 | 726 | 0 | 0.964 | 226.034 | 196.058 | 728.185 | 0 | 1150.28 |   |   |
| 2025-02-26 | 232 | 195 | 810 | 0 | 0.964 | 234.107 | 202.282 | 812.437 | 0 | 1248.83 |   |   |

… (309 more rows in the original file)

**Sheet: Billing**

| Billed consumption, accounts and revenue |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From 02 Billing Summary (prepared 1/19/26). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Billed metered consumption by class (kgal) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 total |
| Single-family | 22041 | 22066 | 24191 | 28454 | 31788 | 35604 | 38546 | 41688 | 35425 | 31287 | 24899 | 23192 | 359181 |
| Multifamily (master-metered) | 2612 | 2543 | 2620 | 2668 | 2719 | 2807 | 2803 | 2878 | 2716 | 2696 | 2595 | 2635 | 32292 |
| Commercial | 2322 | 2250 | 2448 | 2715 | 2924 | 3155 | 3348 | 3496 | 3214 | 2954 | 2582 | 2414 | 33822 |
| Institutional | 1222 | 1283 | 1377 | 1545 | 1749 | 1474 | 1395 | 2030 | 2129 | 1821 | 1386 | 1138 | 18549 |
| Irrigation (dedicated) | 1369 | 1195 | 2553 | 4902 | 6995 | 8875 | 10921 | 12116 | 9052 | 6568 | 3091 | 1554 | 69191 |
| Hydrant meters (construction) | 66 | 75 | 124 | 151 | 134 | 144 | 175 | 129 | 126 | 120 | 96 | 60 | 1400 |
| Total | 29632 | 29412 | 33313 | 40435 | 46309 | 52059 | 57188 | 62337 | 52662 | 45446 | 34649 | 30993 | 514435 |
| Active accounts at month end |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 average |
| Single-family | 3812 | 3817 | 3822 | 3830 | 3836 | 3844 | 3853 | 3861 | 3868 | 3875 | 3883 | 3889 | 3849.17 |
| Multifamily (master-metered) | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| Commercial | 116 | 116 | 116 | 117 | 117 | 117 | 118 | 118 | 118 | 119 | 119 | 119 | 117.5 |
| Institutional | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 | 21 |
| Irrigation (dedicated) | 143 | 143 | 144 | 144 | 145 | 145 | 146 | 146 | 147 | 147 | 148 | 148 | 145.5 |
| Hydrant meters (construction) | 3 | 3 | 4 | 5 | 5 | 6 | 6 | 5 | 5 | 4 | 4 | 3 | 4.4167 |
| Total | 4109 | 4114 | 4121 | 4131 | 4138 | 4147 | 4158 | 4165 | 4173 | 4180 | 4189 | 4194 | 4151.58 |
| District volumetric charge (\$) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 total |
| Single-family | 45486 | 45458 | 50456 | 60795 | 69249 | 78859 | 86815 | 95261 | 78303 | 67664 | 52012 | 47945 | 778303 |
| Multifamily (master-metered) | 5485 | 5340 | 5502 | 5603 | 5710 | 5895 | 5886 | 6044 | 5704 | 5662 | 5450 | 5534 | 67815 |
| Commercial | 4876 | 4725 | 5141 | 5702 | 6140 | 6626 | 7031 | 7342 | 6749 | 6203 | 5422 | 5069 | 71026 |
| Institutional | 2566 | 2694 | 2892 | 3244 | 3673 | 3095 | 2930 | 4263 | 4471 | 3824 | 2911 | 2390 | 38953 |
| Irrigation (dedicated) | 4449 | 3884 | 8297 | 15932 | 22734 | 28844 | 35493 | 39377 | 29419 | 21346 | 10046 | 5050 | 224871 |
| Hydrant meters (construction) | 264 | 300 | 496 | 604 | 536 | 576 | 700 | 516 | 504 | 480 | 384 | 240 | 5600 |
| Total | 63126 | 62401 | 72784 | 91880 | 108042 | 123895 | 138855 | 152803 | 125150 | 105179 | 76225 | 66228 | 1186568 |
| Authority fee pass-through (\$) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 total |
| Single-family | 99625 | 99738 | 109343 | 128612 | 143682 | 160930 | 174228 | 188430 | 160121 | 141417 | 112543 | 104828 | 1623497 |
| Multifamily (master-metered) | 11806 | 11494 | 11842 | 12059 | 12290 | 12688 | 12670 | 13009 | 12276 | 12186 | 11729 | 11910 | 145959 |
| Commercial | 10495 | 10170 | 11065 | 12272 | 13216 | 14261 | 15133 | 15802 | 14527 | 13352 | 11671 | 10911 | 152875 |
| Institutional | 5523 | 5799 | 6224 | 6983 | 7905 | 6662 | 6305 | 9176 | 9623 | 8231 | 6265 | 5144 | 83840 |
| Irrigation (dedicated) | 6188 | 5401 | 11540 | 22157 | 31617 | 40115 | 49363 | 54764 | 40915 | 29687 | 13971 | 7024 | 312742 |
| Hydrant meters (construction) | 298 | 339 | 560 | 683 | 606 | 651 | 791 | 583 | 570 | 542 | 434 | 271 | 6328 |
| Total | 133935 | 132941 | 150574 | 182766 | 209316 | 235307 | 258490 | 281764 | 238032 | 205415 | 156613 | 140088 | 2325241 |
| Billed consumption by meter test group (kgal) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 total |
| A  5/8 and 3/4 in, installed 2010 or earlier | 12040 | 11964 | 12968 | 14958 | 16309 | 17708 | 18614 | 19590 | 16247 | 14045 | 10933 | 9998 | 175374 |
| B  5/8 and 3/4 in, installed after 2010 | 10001 | 10102 | 11223 | 13496 | 15479 | 17896 | 19932 | 22098 | 19178 | 17242 | 13966 | 13194 | 183807 |
| C  1 to 2 in | 3691 | 3445 | 5001 | 7617 | 9919 | 12030 | 14269 | 15612 | 12266 | 9522 | 5673 | 3968 | 103013 |
| D  3 in and larger | 3900 | 3901 | 4121 | 4364 | 4602 | 4425 | 4373 | 5037 | 4971 | 4637 | 4077 | 3833 | 52241 |
| Total | 29632 | 29412 | 33313 | 40435 | 46309 | 52059 | 57188 | 62337 | 52662 | 45446 | 34649 | 30993 | 514435 |
| Group A meters in service, month end |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 average |
| 412 changed to AMI registers/meters in 2025 | 2114 | 2101 | 2080 | 2044 | 1998 | 1941 | 1889 | 1842 | 1801 | 1766 | 1731 | 1702 | 1917.42 |
| District facilities, metered and not billed (kgal) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2025 total |
| WWTP plant water (2-in meter) | 295 | 285 | 319 | 285 | 313 | 311 | 288 | 317 | 325 | 303 | 308 | 260 | 3609 |
| Admin bldg / director meeting room | 7 | 5 | 8 | 8 | 8 | 6 | 8 | 8 | 7 | 6 | 5 | 5 | 81 |
| Detention park irrigation &amp; restrooms | 14 | 12 | 19 | 31 | 44 | 57 | 66 | 71 | 52 | 38 | 20 | 13 | 437 |
| Total | 316 | 302 | 346 | 324 | 365 | 374 | 362 | 396 | 384 | 347 | 333 | 278 | 4127 |
| Single-family accounts by monthly use |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monthly use, kgal | Feb accounts | Feb kgal | Aug accounts | Aug kgal |   |   |   |   |   |   |   |   |   |
| 0 - 3 | 968 | 2028 | 432 | 910 |   |   |   |   |   |   |   |   |   |
| 3 - 6 | 1522 | 6651 | 973 | 4355 |   |   |   |   |   |   |   |   |   |
| 6 - 10 | 866 | 6683 | 977 | 7686 |   |   |   |   |   |   |   |   |   |
| 10 - 15 | 320 | 3875 | 672 | 8188 |   |   |   |   |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Meter tests**

| Customer meter bench tests and composite accuracy |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From 04 Customer Meter Tests. Meter accuracy = 15% low + 70% middle + 15% high flow. Group = simple average of its tested meters. Composite = groups weighted by billed volume. |   |   |   |   |   |   |   |   |   |
| Group | Meters tested | Average accuracy | 2025 billed, kgal | Billed x accuracy | By-group under-registration, kgal |   |   |   |   |
| A | 30 | 0.9407 | 175374 | 164983 | 11046 |   |   |   |   |
| B | 15 | 0.9953 | 183807 | 182939 | 872.302 |   |   |   |   |
| C | 12 | 0.9743 | 103013 | 100369 | 2713.2 |   |   |   |   |
| D | 8 | 0.9802 | 52241 | 51205.3 | 1056.63 |   |   |   |   |
| Total | 65 | 0.971 | 514435 | 499496 | 15688.1 |   |   |   |   |
| Composite, rounded to 0.1% as in 2024 |   | 0.971 |   |   |   |   |   |   |   |
| The 2024 report's 17,228 kgal only reproduces from a composite rounded to 96.8%, so 2025 is rounded the same way. The by-group total in F9 is a check, not used. |   |   |   |   |   |   |   |   |   |
| Serial | Group | Size | Installed | Tested | Low | Middle | High | Weighted accuracy | Remarks |
| 35-492273 | A | 3/4 | 2007 | 2025-02-03 | 0.796 | 0.971 | 1.003 | 0.9496 |   |
| 35-350010 | A | 5/8x3/4 | 2006 | 2025-02-07 | 0.698 | 0.958 | 0.982 | 0.9226 |   |
| 71-165314 | B | 3/4 | 2012 | 2025-02-11 | 0.985 | 0.993 | 1 | 0.9929 |   |
| 90-300161 | D | 4 | 2009 | 2025-02-17 | 0.91 | 0.988 | 0.986 | 0.976 |   |
| 35-155217 | A | 5/8x3/4 | 2008 | 2025-02-19 | 0.781 | 0.965 | 0.972 | 0.9385 |   |
| 71-127715 | B | 5/8x3/4 | 2021 | 2025-02-24 | 0.969 | 1.001 | 0.994 | 0.9951 |   |
| 71-977173 | B | 5/8x3/4 | 2019 | 2025-02-27 | 0.991 | 0.994 | 0.998 | 0.9941 |   |
| 35-431233 | A | 5/8x3/4 | 2007 | 2025-03-03 | 0.665 | 0.984 | 0.981 | 0.9357 |   |
| 71-838956 | B | 5/8x3/4 | 2012 | 2025-03-07 | 0.98 | 0.993 | 0.997 | 0.9917 |   |
| 90-584066 | D | 3 | 2009 | 2025-03-11 | 0.897 | 0.988 | 0.996 | 0.9756 |   |
| 71-739424 | B | 5/8x3/4 | 2021 | 2025-03-17 | 0.935 | 1.012 | 1 | 0.9987 |   |
| 35-516036 | A | 5/8x3/4 | 2006 | 2025-03-20 | 0.808 | 0.97 | 0.992 | 0.949 |   |
| 71-656371 | B | 5/8x3/4 | 2014 | 2025-03-24 | 0.985 | 0.988 | 1.007 | 0.9904 |   |
| 90-741681 | D | 4 | 2009 | 2025-03-28 | 0.908 | 0.989 | 0.983 | 0.9759 |   |
| 35-155516 | A | 5/8x3/4 | 2006 | 2025-04-01 | 0.79 | 0.953 | 0.977 | 0.9322 |   |
| 90-878876 | D | 3 | 2012 | 2025-04-07 | 0.947 | 0.994 | 0.988 | 0.986 |   |
| 71-113168 | B | 3/4 | 2025 | 2025-04-09 | 0.957 | 0.998 | 1 | 0.9921 |   |
| 50-353055 | C | 2 | 2017 | 2025-04-14 | 0.923 | 0.979 | 1 | 0.9738 |   |
| 50-955325 | C | 2 | 2011 | 2025-04-17 | 0.95 | 0.987 | 0.979 | 0.9802 |   |
| 50-350071 | C | 1-1/2 | 2013 | 2025-04-21 | 0.848 | 0.988 | 0.982 | 0.9661 |   |
| 71-691691 | B | 5/8x3/4 | 2019 | 2025-04-28 | 0.976 | 0.989 | 1.003 | 0.9891 |   |
| 50-691883 | C | 1 | 2019 | 2025-04-30 | 0.928 | 0.979 | 0.992 | 0.9733 |   |
| 35-447190 | A | 5/8x3/4 | 2006 | 2025-04-30 |   |   |   |   | Body cracked on removal, not tested |
| 50-530266 | C | 1 | 2008 | 2025-05-05 | 0.907 | 0.971 | 1.002 | 0.966 |   |
| 35-435390 | A | 5/8x3/4 | 2009 | 2025-05-08 | 0.725 | 0.974 | 0.969 | 0.9359 |   |
| 35-427763 | A | 5/8x3/4 | 2010 | 2025-05-12 | 0.805 | 0.959 | 0.982 | 0.9394 |   |
| 35-811222 | A | 5/8x3/4 | 2006 | 2025-05-16 | 0.704 | 0.981 | 0.984 | 0.9399 |   |
| 35-867116 | A | 5/8x3/4 | 2005 | 2025-05-20 | 0.982 | 0.954 | 0.991 | 0.9637 |   |
| 35-252687 | A | 5/8x3/4 | 2006 | 2025-05-27 | 0.714 | 0.972 | 0.976 | 0.9339 |   |
| 35-822580 | A | 5/8x3/4 | 2010 | 2025-05-28 | 0.802 | 0.975 | 0.988 | 0.951 |   |
| 35-657376 | A | 5/8x3/4 | 2009 | 2025-06-02 | 0.586 | 0.952 | 0.973 | 0.9002 | Worn disc |
| 35-909936 | A | 5/8x3/4 | 2007 | 2025-06-05 | 0.805 | 0.968 | 0.984 | 0.9459 |   |
| 71-323826 | B | 3/4 | 2018 | 2025-06-10 | 0.971 | 1.001 | 0.998 | 0.996 |   |
| 35-684696 | A | 5/8x3/4 | 2008 | 2025-06-16 | 0.822 | 0.969 | 0.983 | 0.949 |   |
| 35-580490 | A | 3/4 | 2006 | 2025-06-18 | 0.868 | 0.954 | 0.99 | 0.9465 |   |
| 35-621034 | A | 3/4 | 2007 | 2025-06-23 | 0.95 | 0.97 | 0.991 | 0.9701 |   |
| 35-923439 | A | 5/8x3/4 | 2006 | 2025-06-26 | 0.877 | 0.943 | 0.98 | 0.9386 |   |
| 35-261783 | A | 5/8x3/4 | 2006 | 2025-06-30 | 0.835 | 0.942 | 0.97 | 0.9302 |   |
| 35-894394 | A | 5/8x3/4 | 2010 | 2025-07-07 | 0.857 | 0.977 | 0.961 | 0.9566 |   |
| 50-429221 | C | 2 | 2015 | 2025-07-08 | 0.949 | 0.986 | 0.98 | 0.9796 |   |
| 71-516632 | B | 3/4 | 2021 | 2025-07-14 | 0.975 | 1.001 | 1.001 | 0.9971 |   |
| 71-534930 | B | 3/4 | 2018 | 2025-07-17 | 0.99 | 1.007 | 1.002 | 1.0037 |   |
| 71-498938 | B | 3/4 | 2021 | 2025-07-21 | 0.983 | 0.999 | 1.007 | 0.9978 |   |
| 35-997161 | A | 5/8x3/4 | 2010 | 2025-07-25 | 0.831 | 0.967 | 0.978 | 0.9483 |   |
| 50-448718 | C | 1 | 2011 | 2025-07-29 | 0.946 | 0.971 | 1.008 | 0.9728 |   |
| 35-800090 | A | 3/4 | 2006 | 2025-08-04 | 0.789 | 0.973 | 0.977 | 0.946 |   |
| 35-196174 | A | 5/8x3/4 | 2007 | 2025-08-06 | 0.813 | 0.956 | 0.97 | 0.9366 |   |
| 90-973730 | D | 3 | 2012 | 2025-08-11 | 0.955 | 0.997 | 0.991 | 0.9898 |   |
| 35-291490 | A | 3/4 | 2007 | 2025-08-14 | 0.904 | 0.957 | 0.968 | 0.9507 |   |

… (17 more rows in the original file)

**Sheet: Leak log**

| Leak and break log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From 03 Field Log. Street addresses are left out because this file may be made public. Work order numbers tie back to the log. |   |   |   |   |   |   |   |   |   |   |   |   |
| WO no. | Reported | Repaired | Type | Line, in | Found by | Est. gpm | Hours | Gallons in log | Repair cost, \$ | Gallons check (gpm x hours x 60) | Saved by 12/31/25 if survey leak, kgal | Notes |
| TP25-1017 | 2025-01-17 14:00 | 2025-01-17 18:00 | Service | 1 | Contractor call | 20 | 4 | 4800 | 1690 | 4800 | 0 | Contractor hit (fiber), repaired same day |
| TP25-1026 | 2025-01-21 05:30 | 2025-01-21 13:00 | Main | 8 | Customer call | 180 | 7.5 | 81000 | 6120 | 81000 | 0 | Circumferential break, AC pipe, after freeze |
| TP25-1036 | 2025-01-22 09:00 | 2025-01-22 15:00 | Main | 6 | Customer call | 120 | 6 | 43200 | 4480 | 43200 | 0 | AC, full-circle clamp |
| TP25-1043 | 2025-01-24 15:30 | 2025-01-25 13:30 | Service | 1 | Customer call | 4 | 22 | 5300 | 2770 | 5280 | 0 | Meter coupling on District side |
| TP25-1045 | 2025-02-11 09:00 | 2025-02-13 13:00 | Hydrant/valve | 6 | Operator | 6 | 52 | 18700 | 690 | 18720 | 0 | Hydrant main valve not seating |
| TP25-1052 | 2025-02-12 14:30 | 2025-02-19 14:30 | Service | 1 | Customer call | 3 | 168 | 30200 | 1560 | 30240 | 0 | Poly service, pinhole, clamped then replaced |
| TP25-1059 | 2025-02-20 13:45 | 2025-02-21 11:45 | Service | 1 | Customer call | 2 | 22 | 2600 | 1360 | 2640 | 0 | Poly service split at corp stop |
| TP25-1070 | 2025-02-21 14:15 | 2025-02-23 12:15 | Service | 1 | Customer call | 3 | 46 | 8300 | 2630 | 8280 | 0 | Blue poly cracked, replaced full length |
| TP25-1074 | 2025-03-09 15:15 | 2025-03-11 17:15 | Service | 1 | Operator | 3 | 50 | 9000 | 2200 | 9000 | 0 | Poly service split at corp stop |
| TP25-1080 | 2025-03-14 14:15 | 2025-03-15 01:15 | Main | 8 | Operator | 60 | 11 | 39600 | 5210 | 39600 | 0 | Bell joint leak, PVC |
| TP25-1089 | 2025-03-15 19:45 | 2025-03-21 18:45 | Service | 1 | Customer call | 5 | 143 | 42900 | 2390 | 42900 | 0 | Corp stop leak |
| TP25-1098 | 2025-03-20 13:00 | 2025-03-20 17:00 | Service | 1 | Contractor call | 20 | 4 | 4800 | 1950 | 4800 | 0 | Contractor hit (fiber), repaired same day |
| TP25-1104 | 2025-04-03 13:00 | 2025-04-04 16:00 | Hydrant/valve | 6 | Operator | 15 | 27 | 24300 | 4870 | 24300 | 0 | Hydrant struck by vehicle, isolated |
| TP25-1108 | 2025-04-10 10:15 | 2025-04-17 10:15 | Service | 1 | Customer call | 3 | 168 | 30200 | 1890 | 30240 | 0 | Blue poly cracked, replaced full length |
| TP25-1119 | 2025-04-18 07:00 | 2025-04-23 07:00 | Service | 1 | Operator | 5 | 120 | 36000 | 1870 | 36000 | 0 | Poly service, pinhole, clamped then replaced |
| TP25-1126 | 2025-04-21 17:30 | 2025-04-24 19:30 | Service | 1 | Customer call | 5 | 74 | 22200 | 1980 | 22200 | 0 | Blue poly cracked, replaced full length |
| TP25-1131 | 2025-04-26 12:45 | 2025-04-27 10:45 | Service | 1 | Customer call | 6 | 22 | 7900 | 2890 | 7920 | 0 | Corp stop leak |
| TP25-1139 | 2025-05-02 19:15 | 2025-05-05 18:15 | Service | 1 | Customer call | 8 | 71 | 34100 | 2810 | 34080 | 0 | Blue poly cracked, replaced full length |
| TP25-1144 | 2025-05-06 10:00 | 2025-05-06 14:00 | Main | 8 | Contractor call | 210 | 4 | 50400 | 3890 | 50400 | 0 | Hit by drainage contractor, back-billed for repair |
| TP25-1155 | 2025-05-07 17:45 | 2025-05-08 15:45 | Service | 1 | Operator | 3 | 22 | 4000 | 2620 | 3960 | 0 | Blue poly cracked, replaced full length |
| TP25-1158 | 2025-05-12 10:15 | 2025-05-12 14:15 | Service | 1 | Contractor call | 20 | 4 | 4800 | 1620 | 4800 | 0 | Contractor hit (fiber), repaired same day |
| TP25-1168 | 2025-05-19 08:30 | 2025-05-23 06:30 | Hydrant/valve | 6 | Operator | 4 | 94 | 22600 | 410 | 22560 | 0 | Gate valve packing |
| TP25-1174 | 2025-05-19 16:45 | 2025-05-22 15:45 | Service | 1 | Operator | 10 | 71 | 42600 | 1590 | 42600 | 0 | Blue poly cracked, replaced full length |
| TP25-1181 | 2025-06-01 12:45 | 2025-06-07 11:45 | Service | 1 | Customer call | 3 | 143 | 25700 | 2390 | 25740 | 0 | Meter coupling on District side |
| TP25-1189 | 2025-06-16 15:30 | 2025-06-18 17:30 | Service | 1 | Customer call | 6 | 50 | 18000 | 2490 | 18000 | 0 | Blue poly cracked, replaced full length |
| TP25-1193 | 2025-06-20 13:45 | 2025-06-21 17:45 | Service | 1 | Customer call | 3 | 28 | 5000 | 1990 | 5040 | 0 | Corp stop leak |
| TP25-1204 | 2025-06-24 08:30 | 2025-06-25 12:30 | Service | 1 | Customer call | 10 | 28 | 16800 | 2200 | 16800 | 0 | Poly service, pinhole, clamped then replaced |
| TP25-1206 | 2025-06-27 16:45 | 2025-06-28 01:15 | Main | 12 | Operator | 240 | 8.5 | 122400 | 9740 | 122400 | 0 | PVC split \~4 ft, replaced 10 ft |
| TP25-1218 | 2025-07-08 10:00 | 2025-07-11 09:00 | Hydrant/valve | 6 | Operator | 5 | 71 | 21300 | 520 | 21300 | 0 | Hydrant drain leak |
| TP25-1222 | 2025-07-19 17:15 | 2025-07-21 15:15 | Service | 1 | Operator | 4 | 46 | 11000 | 1680 | 11040 | 0 | Blue poly cracked, replaced full length |
| TP25-1231 | 2025-07-24 06:15 | 2025-07-24 13:15 | Main | 8 | Customer call | 140 | 7 | 58800 | 5890 | 58800 | 0 | AC beam break, dry soil movement |
| TP25-1234 | 2025-07-26 10:45 | 2025-07-26 14:45 | Service | 1 | Contractor call | 20 | 4 | 4800 | 1790 | 4800 | 0 | Contractor hit (fiber), repaired same day |
| TP25-1244 | 2025-07-30 10:30 | 2025-08-02 09:30 | Service | 1 | Customer call | 5 | 71 | 21300 | 1860 | 21300 | 0 | Leak at curb stop, replaced |
| TP25-1251 | 2025-08-07 10:15 | 2025-08-11 11:15 | Service | 1 | Operator | 5 | 97 | 29100 | 1510 | 29100 | 0 | Poly service split at corp stop |
| TP25-1257 | 2025-08-09 21:00 | 2025-08-10 06:00 | Main | 6 | Operator | 110 | 9 | 59400 | 5060 | 59400 | 0 | AC beam break |
| TP25-1265 | 2025-08-11 08:30 | 2025-08-17 07:30 | Service | 1 | Customer call | 3 | 143 | 25700 | 1510 | 25740 | 0 | Meter coupling on District side |
| TP25-1272 | 2025-08-12 15:15 | 2025-08-15 17:15 | Service | 1 | Customer call | 4 | 74 | 17800 | 1610 | 17760 | 0 | Blue poly cracked, replaced full length |
| TP25-1276 | 2025-08-12 19:30 | 2025-08-12 23:30 | Service | 1 | Contractor call | 20 | 4 | 4800 | 1440 | 4800 | 0 | Contractor hit (fiber), repaired same day |
| TP25-1288 | 2025-08-21 03:30 | 2025-08-21 10:30 | Main | 12 | Customer call | 320 | 7 | 134400 | 11350 | 134400 | 0 | AC 12-in, two clamps, boil water notice not required |
| TP25-1292 | 2025-08-29 19:30 | 2025-09-04 18:30 | Service | 1 | Customer call | 10 | 143 | 85800 | 2310 | 85800 | 0 | Poly service split at corp stop |
| TP25-1297 | 2025-09-01 10:30 | 2025-09-01 14:30 | Service | 1 | Contractor call | 20 | 4 | 4800 | 2140 | 4800 | 0 | Contractor hit (fiber), repaired same day |
| TP25-1307 | 2025-09-03 12:30 | 2025-09-03 18:30 | Main | 8 | Customer call | 150 | 6 | 54000 | 5475 | 54000 | 0 | AC beam break |
| TP25-1314 | 2025-09-07 14:30 | 2025-09-10 13:30 | Service | 1 | Operator | 4 | 71 | 17000 | 2180 | 17040 | 0 | Leak at curb stop, replaced |
| TP25-1320 | 2025-09-09 10:00 | 2025-09-22 10:00 | Service | 1 | Leak survey | 1.5 | 312 | 28100 | 2140 | 28080 | 217.26 | Correlated to corp stop |
| TP25-1326 | 2025-09-10 10:00 | 2025-09-24 10:00 | Service | 1 | Leak survey | 2 | 336 | 40300 | 2480 | 40320 | 283.92 | Poly service, not surfacing |
| TP25-1335 | 2025-09-11 10:00 | 2025-09-19 10:00 | Main | 8 | Leak survey | 3 | 192 | 34600 | 5310 | 34560 | 447.48 | Joint leak draining to storm sewer |
| TP25-1339 | 2025-09-16 10:00 | 2025-10-03 10:00 | Service | 1 | Leak survey | 1 | 408 | 24500 | 1620 | 24480 | 129 | Curb stop |
| TP25-1349 | 2025-09-18 10:00 | 2025-10-03 10:00 | Hydrant/valve | 6 | Leak survey | 0.8 | 360 | 17300 | 980 | 17280 | 103.2 | Hydrant foot valve |
| TP25-1356 | 2025-09-23 10:00 | 2025-10-14 10:00 | Service | 1 | Leak survey | 1.2 | 504 | 36300 | 2210 | 36288 | 135.792 | Saddle |
| TP25-1361 | 2025-09-24 10:00 | 2025-10-03 10:00 | Main | 6 | Leak survey | 3.5 | 216 | 45400 | 5890 | 45360 | 451.5 | AC collar leak, running to ditch |
| TP25-1370 | 2025-09-25 10:00 | 2025-10-14 10:00 | Service | 1 | Leak survey | 1.5 | 456 | 41000 | 2060 | 41040 | 169.74 | Corp stop |
| TP25-1377 | 2025-09-26 11:00 | 2025-10-01 09:00 | Hydrant/valve | 6 | Operator | 3 | 118 | 21200 | 430 | 21240 | 0 | Gate valve packing |
| TP25-1385 | 2025-09-30 10:00 | 2025-10-23 10:00 | Service | 1 | Leak survey | 0.8 | 552 | 26500 | 1340 | 26496 | 80.16 | Curb stop packing |
| TP25-1390 | 2025-10-02 10:00 | 2025-10-22 10:00 | Service | 1 | Leak survey | 2.2 | 480 | 63400 | 2730 | 63360 | 223.608 | Poly service, not surfacing |
| TP25-1397 | 2025-10-07 10:00 | 2025-10-19 10:00 | Main | 8 | Leak survey | 2.8 | 288 | 48400 | 4975 | 48384 | 296.688 | Joint leak draining to storm sewer |
| TP25-1406 | 2025-10-09 10:00 | 2025-10-30 10:00 | Hydrant/valve | 6 | Leak survey | 1 | 504 | 30200 | 1120 | 30240 | 90.12 | Hydrant drain |
| TP25-1414 | 2025-10-14 10:00 | 2025-10-31 10:00 | Service | 1 | Leak survey | 1.8 | 408 | 44100 | 2290 | 44064 | 159.624 | Corp stop |

… (16 more rows in the original file)

**Sheet: Flushing and other**

| Unbilled, unmetered water |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From 03 Field Log: flushing (rate x minutes) and other authorized unmetered use. |   |   |   |   |   |   |   |
| Date | Category | Location or basis | gpm | Minutes | Gallons | Check: gpm x min | Notes |
| 2025-01-09 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-01-19 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-01-31 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 620 | 21700 | 21700 | 20 min/night |
| 2025-01-31 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 620 | 18600 | 18600 | 20 min/night |
| 2025-01-31 | Auto-flusher | AF-3 Section 7 stub-out, Wagon Yard Rd | 45 | 620 | 27900 | 27900 | 20 min/night |
| 2025-01-31 | Auto-flusher | AF-4 Coneflower Trl | 30 | 620 | 18600 | 18600 | 20 min/night |
| 2025-01-31 | Auto-flusher | AF-5 Rice Dryer Rd at FM line | 40 | 620 | 24800 | 24800 | 20 min/night |
| 2025-01-31 | Auto-flusher | AF-6 Section 9 entry | 45 | 620 | 27900 | 27900 | 20 min/night |
| 2025-02-08 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-02-17 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-02-28 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 560 | 19600 | 19600 | 20 min/night |
| 2025-02-28 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 560 | 16800 | 16800 | 20 min/night |
| 2025-02-28 | Auto-flusher | AF-3 Section 7 stub-out, Wagon Yard Rd | 45 | 560 | 25200 | 25200 | 20 min/night |
| 2025-02-28 | Auto-flusher | AF-4 Coneflower Trl | 30 | 560 | 16800 | 16800 | 20 min/night |
| 2025-02-28 | Auto-flusher | AF-5 Rice Dryer Rd at FM line | 40 | 560 | 22400 | 22400 | 20 min/night |
| 2025-02-28 | Auto-flusher | AF-6 Section 9 entry | 45 | 560 | 25200 | 25200 | 20 min/night |
| 2025-03-08 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-03-10 | Special | Free-chlorine conversion, north loop | 650 | 420 | 273000 | 273000 | Annual nitrification control, Authority conversion 3/3-3/31 |
| 2025-03-12 | Special | Free-chlorine conversion, south loop | 650 | 455 | 295750 | 295750 |   |
| 2025-03-19 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-03-19 | Special | Free-chlorine conversion, Section 5-9 | 600 | 390 | 234000 | 234000 |   |
| 2025-03-31 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 930 | 32550 | 32550 | 30 min/night |
| 2025-03-31 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 930 | 27900 | 27900 | 30 min/night |
| 2025-03-31 | Auto-flusher | AF-3 Section 7 stub-out, Wagon Yard Rd | 45 | 930 | 41850 | 41850 | 30 min/night |
| 2025-03-31 | Auto-flusher | AF-4 Coneflower Trl | 30 | 930 | 27900 | 27900 | 30 min/night |
| 2025-03-31 | Auto-flusher | AF-5 Rice Dryer Rd at FM line | 40 | 930 | 37200 | 37200 | 30 min/night |
| 2025-03-31 | Auto-flusher | AF-6 Section 9 entry | 45 | 930 | 41850 | 41850 | 30 min/night |
| 2025-04-01 | Special | Return to chloramine, system-wide | 700 | 360 | 252000 | 252000 |   |
| 2025-04-13 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-04-15 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-04-30 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 750 | 26250 | 26250 | 25 min/night |
| 2025-04-30 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 750 | 22500 | 22500 | 25 min/night |
| 2025-04-30 | Auto-flusher | AF-3 Section 7 stub-out, Wagon Yard Rd | 45 | 750 | 33750 | 33750 | 25 min/night |
| 2025-04-30 | Auto-flusher | AF-4 Coneflower Trl | 30 | 750 | 22500 | 22500 | 25 min/night |
| 2025-04-30 | Auto-flusher | AF-5 Rice Dryer Rd at FM line | 40 | 750 | 30000 | 30000 | 25 min/night |
| 2025-04-30 | Auto-flusher | AF-6 Section 9 entry | 45 | 750 | 33750 | 33750 | 25 min/night |
| 2025-05-08 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-05-17 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-05-21 | Special | Discolored water, Saddle Ridge Ln | 400 | 55 | 22000 | 22000 | 3 calls |
| 2025-05-31 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 930 | 32550 | 32550 | 30 min/night |
| 2025-05-31 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 930 | 27900 | 27900 | 30 min/night |
| 2025-05-31 | Auto-flusher | AF-3 Section 7 stub-out, Wagon Yard Rd | 45 | 930 | 41850 | 41850 | 30 min/night |
| 2025-05-31 | Auto-flusher | AF-4 Coneflower Trl | 30 | 930 | 27900 | 27900 | 30 min/night |
| 2025-05-31 | Auto-flusher | AF-5 Rice Dryer Rd at FM line | 40 | 930 | 37200 | 37200 | 30 min/night |
| 2025-05-31 | Auto-flusher | AF-6 Section 9 entry | 45 | 930 | 41850 | 41850 | 30 min/night |
| 2025-06-11 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-06-18 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-06-30 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 1050 | 36750 | 36750 | 35 min/night |
| 2025-06-30 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 1050 | 31500 | 31500 | 35 min/night |
| 2025-06-30 | Auto-flusher | AF-3 Section 7 stub-out, Wagon Yard Rd | 45 | 1050 | 47250 | 47250 | 35 min/night |
| 2025-06-30 | Auto-flusher | AF-4 Coneflower Trl | 30 | 665 | 19950 | 19950 | Controller down 6/20-6/30 |
| 2025-06-30 | Auto-flusher | AF-5 Rice Dryer Rd at FM line | 40 | 1050 | 42000 | 42000 | 35 min/night |
| 2025-06-30 | Auto-flusher | AF-6 Section 9 entry | 45 | 1050 | 47250 | 47250 | 35 min/night |
| 2025-07-09 | Dead-end (monthly) | Route 1, 22 blow-offs | 150 | 176 | 26400 | 26400 |   |
| 2025-07-15 | Dead-end (monthly) | Route 2, 19 blow-offs | 150 | 152 | 22800 | 22800 |   |
| 2025-07-31 | Auto-flusher | AF-1 Teal Landing Dr dead end | 35 | 1240 | 43400 | 43400 | 40 min/night |
| 2025-07-31 | Auto-flusher | AF-2 Pintail Hollow Ct | 30 | 1240 | 37200 | 37200 | 40 min/night |

… (79 more rows in the original file)

**Sheet: Report tables**

| Tables 1 to 8, as printed in the report |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same tables and method as the 2024 report, with 2024 alongside. Annual volumes are rounded to whole kgal at the source so the balance adds exactly. |   |   |   |   |   |   |   |   |
| Table 1. Water supplied to the system (kgal) |   |   |   |   |   |   |   |   |
| Source | Registered | Meter accuracy | Corrected | 2024 corrected |   |   |   |   |
| Well 1 | 111841 | 0.991 | 112857 | 116729 |   |   |   |   |
| Well 2, old meter (Jan 1 to Jul 13) | 48264 | 0.964 | 50066 |   |   |   |   |   |
| Well 2, new meter (Jul 18 to Dec 31) | 48674 | 1.003 | 48528 |   |   |   |   |   |
| Well 2, year | 96938 | 0.9832 | 98594 | 102438 |   |   |   |   |
| Surface water, Authority take point | 373202 | 0.997 | 374325 | 376394 |   |   |   |   |
| Less: wholesale exported (Bear Hollow MUD, Aug 12 to 17) | 2940 | 1 | 2940 | 0 |   |   |   |   |
| System input volume | 579041 |   | 582836 | 595561 |   |   |   |   |
| Table 2. Billed metered consumption by class (kgal) |   |   |   |   |   |   |   |   |
| Class | Average accounts | Consumption | Share | Avg. kgal/account/month | 2024 consumption |   |   |   |
| Single-family | 3849.17 | 359181 | 0.6982 | 7.7762 | 362900 |   |   |   |
| Multifamily (master-metered) | 14 | 32292 | 0.0628 | 192.214 | 32040 |   |   |   |
| Commercial | 117.5 | 33822 | 0.0657 | 23.9872 | 33260 |   |   |   |
| Institutional | 21 | 18549 | 0.0361 | 73.6071 | 18890 |   |   |   |
| Irrigation (dedicated) | 145.5 | 69191 | 0.1345 | 39.6283 | 72460 |   |   |   |
| Hydrant meters (construction) | 4.4167 | 1400 | 0.0027 | 26.4151 | 1610 |   |   |   |
| Total | 4151.58 | 514435 | 1 |   | 521160 |   |   |   |
| Table 3. Monthly balance (kgal) |   |   |   |   |   |   |   |   |
| Month | System input | Billed metered | Unbilled authorized | Water loss | Loss, gal/conn/day | 2024 water loss | 2024 loss, gal/conn/day | Days |
| Jan | 34866 | 29632 | 532 | 4702 | 35.9255 | 5130 | 39.6654 | 31 |
| Feb | 34307 | 29412 | 503 | 4392 | 37.1523 | 4760 | 39.3427 | 28 |
| Mar | 39501 | 33313 | 1439 | 4749 | 36.2846 | 5048 | 39.0313 | 31 |
| Apr | 46239 | 40435 | 838 | 4966 | 39.2073 | 5227 | 41.7625 | 30 |
| May | 52397 | 46309 | 668 | 5420 | 41.4113 | 5580 | 43.1448 | 31 |
| Jun | 58827 | 52059 | 724 | 6044 | 47.7183 | 5747 | 45.9172 | 30 |
| Jul | 63851 | 57188 | 731 | 5932 | 45.3233 | 6181 | 47.7917 | 31 |
| Aug | 69391 | 62337 | 861 | 6193 | 47.3174 | 6128 | 47.3819 | 31 |
| Sep | 58695 | 52662 | 747 | 5286 | 41.7338 | 5859 | 46.8121 | 30 |
| Oct | 50856 | 45446 | 705 | 4705 | 35.9484 | 5543 | 42.8587 | 31 |
| Nov | 38798 | 34649 | 726 | 3423 | 27.0251 | 5060 | 40.4283 | 30 |
| Dec | 35110 | 30993 | 516 | 3601 | 27.5133 | 5148 | 39.8045 | 31 |
| Total | 582836 | 514435 | 8990 | 59411 | 38.5528 | 65411 | 42.8376 | 365 |
| Totals are the annual figures. Months are rounded one by one, so they can add to 1 or 2 kgal more or less. |   |   |   |   |   |   |   |   |
| Table 4. Annual water balance (kgal) |   |   |   |   |   |   |   |   |
| Component | 2025 | % of input | 2024 | Change |   |   |   |   |
| System input volume (corrected) | 582836 | 1 | 595561 | -12725 |   |   |   |   |
| Authorized consumption | 523425 | 0.8981 | 530150 | -6725 |   |   |   |   |
| Billed metered | 514435 | 0.8826 | 521160 | -6725 |   |   |   |   |
| Billed unmetered | 0 | 0 | 0 | 0 |   |   |   |   |
| Unbilled metered (District facilities) | 4127 | 0.0071 | 4010 | 117 |   |   |   |   |
| Unbilled unmetered (flushing, fire, other) | 4863 | 0.0083 | 4980 | -117 |   |   |   |   |
| Water losses | 59411 | 0.1019 | 65411 | -6000 |   |   |   |   |
| Apparent losses | 18107 | 0.0311 | 20020 | -1913 |   |   |   |   |
| Customer meter under-registration | 15364 | 0.0264 | 17228 | -1864 |   |   |   |   |
| Data handling errors | 1286 | 0.0022 | 1303 | -17 |   |   |   |   |
| Unauthorized consumption | 1457 | 0.0025 | 1489 | -32 |   |   |   |   |
| Real losses | 41304 | 0.0709 | 45391 | -4087 |   |   |   |   |
| Reported leaks and breaks | 1511 | 0.0026 | 2210 | -699 |   |   |   |   |
| Unreported and background leakage | 39793 | 0.0683 | 43181 | -3388 |   |   |   |   |
| Table 5. Performance indicators |   |   |   |   |   |   |   |   |
| Indicator | 2025 | 2024 |   |   |   |   |   |   |
| Apparent losses, gal/connection/day | 11.7499 | 13.1 |   |   |   |   |   |   |
| Real losses, gal/connection/day | 26.8029 | 29.7 |   |   |   |   |   |   |
| Real losses, gal/connection/day/psi | 0.4621 | 0.51 |   |   |   |   |   |   |
| Unavoidable annual real losses (UARL), MG/year | 19.4312 | 19.3 |   |   |   |   |   |   |
| Infrastructure leakage index (ILI) | 2.1257 | 2.36 |   |   |   |   |   |   |
| Table 6. Cost of water losses |   |   |   |   |   |   |   |   |

… (17 more rows in the original file)

**Sheet: 2025 programs**

| Leak survey payback and other 2025 program results |   |   |   |
|---|---|---|---|
| Fall 2025 leak survey: did it pay for itself? |   |   |   |
| Item | Value | Unit | Basis |
| Survey fee | 7752 | \$ | 27.2 miles at \$285 |
| Repairs to the 14 leaks found | 37325 | \$ | Leak log |
| Total cost | 45077 | \$ |   |
| Average repair | 2666.07 | \$ |   |
| Flow stopped | 24.6 | gpm | Sum of estimated rates |
| Water saved per year | 12929.8 | kgal/yr | If the leaks would otherwise have kept running all year |
| Value per year | 57721 | \$/yr | At variable production cost (Table 6) |
| Water saved by December 31, 2025 | 2910.31 | kgal | Each leak from its own repair date |
| Value by December 31, 2025 | 12992.2 | \$ |   |
| Survey fee covered by December 31? | Yes |   |   |
| Survey and repairs covered by December 31? | No |   |   |
| Still to recover on January 1, 2026 | 32084.8 | \$ |   |
| Date the full cost is recovered | 2026-07-22 21:20 | date | At the same daily saving |
| Full cost / yearly saving | 9.3714 | months | Simple payback |
| If the leak rates were really half the estimate, recovery date | 2027-05-03 22:25 | date | Sensitivity. Rates are field estimates |
| Extra saving in 2026 over 2025 (full year) | 10019.4 | kgal |   |
| What the fall 2025 repairs do to 2026 losses, if nothing new breaks |   |   |   |
| Item | Value | Unit | Basis |
| 2025 losses less the extra full-year saving | 49391.6 | kgal | Not a forecast. New leaks will start |
| Loss, % of input | 0.0862 |   |   |
| Loss GPCD | 10.6551 | GPCD | 2025 population |
| Do the monthly balances show it? |   |   |   |
| Item | Value | Unit | Basis |
| November and December loss, 2024 | 167.344 | kgal/day | 07 2024 report, Table 3 |
| November and December loss, 2025 | 115.147 | kgal/day | Table 3 |
| Drop | 52.1967 | kgal/day |   |
| Survey leaks stopped | 35.424 | kgal/day |   |
| January to August loss, 2024 | 179.512 | kgal/day |   |
| January to August loss, 2025 | 174.477 | kgal/day |   |
| Share of the year's drop that came in November and December | 0.5307 |   |   |
| Residential meters |   |   |   |
| Item | Value | Unit | Basis |
| Billed use per old (Group A) meter | 91.4637 | kgal/yr | Group A volume / average meters in service |
| Extra use recorded per meter changed | 5.3017 | kgal/yr | Group A to Group B accuracy |
| Single-family value of recorded water | 6.6869 | \$/kgal | Volumetric charge plus Authority fee |
| Added billing per meter | 35.4515 | \$/yr |   |
| Simple payback | 8.7443 | years |   |
| 412 meters changed in 2025: cost | 127720 | \$ |   |
| 412 meters: extra use recorded in a full year | 2184.28 | kgal/yr |   |
| 412 meters: added billing in a full year | 14606 | \$/yr |   |
| All 1,702 left: rise in measured residential GPCD | 1.9466 | GPCD | The water is already being used. New meters make it visible |
| Other programs |   |   |   |
| Item | Value | Unit | Basis |
| Nine audited irrigation accounts: drop | 2830 | kgal |   |
| as a share | 0.1743 |   |   |
| All other irrigation accounts: change | -0.0078 |   | Background change, weather and account growth |
| Saving net of the background change | 2703.19 | kgal |   |
| Toilet rebates: yearly saving | 579.5 | kgal/yr | 9,500 gallons per toilet |
| August: single-family accounts over 20 kgal | 461 | accounts | Third rate block |
| share of accounts | 0.1194 |   |   |
| share of single-family water | 0.3496 |   |   |

**Sheet: Budget 2026**

| How to split the \$150,000 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Payback = cost / yearly value. Leaks are valued at production cost, meters at the retail volumetric rate, as in Table 6. |   |   |   |   |   |   |   |   |
| What each option returns, per unit |   |   |   |   |   |   |   |   |
| Option | Unit | Price | Water per unit, kgal/yr | Value, \$/kgal | Value per unit, \$/yr | Payback, years | Most that can be bought | Notes |
| Leak survey, new areas, with repairs | mile | 971.121 | 237.679 | 4.4642 | 1061.05 | 0.9152 | 25.4 | Half the fall 2025 leak rate per mile |
| Apartment master meters, test and rebuild | meter | 850 | 34.8865 | 6.62 | 230.95 | 3.6805 | 14 | 14 meters serve 624 apartments |
| Other large meters (institutional), test and rebuild | meter | 850 | 13.3596 | 6.6199 | 88.4393 | 9.6111 | 21 | Count inferred from the billing file, to be confirmed |
| Residential meter change | meter | 310 | 5.3017 | 6.6869 | 35.4515 | 8.7443 | 1702 | Meters installed 2010 or earlier |
| Auto-flusher meters | meter | 2400 | 0 |   | 0 | none | 6 | Measures water already counted as authorized. Saves nothing by itself |
| Working |   |   |   |   |   |   |   |   |
| Leaks expected per mile, new areas |   | 0.2574 |   |   |   |   |   |   |
| Average repair, fall 2025 survey leaks |   | 2666.07 |   |   |   |   |   |   |
| Leaks expected in 25.4 miles at half rate |   | 6.5368 |   |   |   |   |   |   |
| Leaks in 25.4 miles at the full fall 2025 rate |   | 13.0735 |   |   |   |   |   |   |
| Repair cost at the full rate |   | 34855 |   |   |   |   |   |   |
| Use per apartment master meter, kgal/yr |   | 2306.57 |   |   |   |   |   |   |
| Use per institutional meter, kgal/yr |   | 883.286 |   |   |   |   |   |   |
| Leakage left after a full year of the fall 2025 repairs, kgal/yr |   | 31284.6 |   |   |   |   |   |   |
| less the practical minimum (UARL), kgal/yr |   | 11853.3 |   |   |   |   |   |   |
| new-area leaks at the full rate, kgal/yr |   | 12074.1 | Row 22 would use up all of row 21. That is why half the rate is used for savings, and the full rate only for the repair allowance. |   |   |   |   |   |
| new-area leaks at half rate, kgal/yr |   | 6037.06 |   |   |   |   |   |   |
| Auto-flusher water in 2025, kgal |   | 2424.07 |   |   |   |   |   |   |
| as a share of system input |   | 0.0042 |   |   |   |   |   |   |
| at production cost |   | 10821.5 |   |   |   |   |   |   |
| Recommended split |   |   |   |   |   |   |   |   |
| Item | Quantity | Unit price | Cost | Share of \$150,000 | Expected water, kgal/yr | Expected value, \$/yr | Payback, years | Notes |
| 1. Leak survey of the remaining main | 25.4 | 285 | 7239 | 0.0483 |   |   |   | Savings shown with the repairs |
| 2. Repairs to what the survey finds (allowance) |   |   | 35000 | 0.2333 | 6037.06 | 26950.6 | 0.9152 | Payback uses the survey fee plus expected repairs at half rate |
| 3. Apartment master meters, test and rebuild | 14 | 850 | 11900 | 0.0793 | 488.412 | 3233.3 | 3.6805 |   |
| 4. Residential meter changes | 300 | 310 | 93000 | 0.62 | 1590.5 | 10635.5 | 8.7443 | High-use homes first |
| 5. Held in reserve |   |   | 2861 | 0.0191 |   |   |   | Rolls into item 4 in the fall if not needed |
| Total |   |   | 150000 | 1 | 8115.97 | 40819.4 |   |   |
| If repairs come in at half rate: unspent allowance plus reserve |   |   | 20433.5 |   |   |   |   |   |
| more residential meters that buys |   |   | 65 |   |   |   |   |   |
| Comparison: all \$150,000 on residential meters, meters |   |   | 483 |   |   |   |   |   |
| value per year |   |   | 17123.1 |   |   |   |   |   |
| Group A meters left after 2026 |   |   | 1402 |   |   |   |   |   |

**Sheet: State filing**

| Inputs for the May 1 state filing |   |   |   |
|---|---|---|---|
| In gallons. Descriptions follow the usual water loss audit order. Match them to the current Texas Water Development Board form before entry. |   |   |   |
| Entry | Value | Unit | Where it comes from |
| Public water system ID | TX1019984 |   | 06 System Data and Program Notes |
| Audit period | 1/1/2025 to 12/31/2025 |   |   |
| Retail population served | 12700 | people | Inputs |
| Service connections, active | 4191 | conn | Inputs |
| Service connections, inactive | 31 | conn | Inputs |
| Service connections, total | 4222 | conn | Inputs |
| Miles of main | 52.6 | mi | Inputs |
| Average operating pressure | 58 | psi | Inputs |
| Customer-side service line length | 0 | mi | Meters at property line |
| Groundwater produced, registered | 208779000 | gal | Table 1 |
| Groundwater produced, corrected | 211451000 | gal | Table 1 |
| Treated water purchased, registered | 373202000 | gal | Table 1 |
| Treated water purchased, corrected | 374325000 | gal | Table 1 |
| Source meters, volume-weighted accuracy (before export) | 0.9935 |   | Registered / corrected |
| Wholesale water exported | 2940000 | gal | Bear Hollow MUD, Aug 12 to 17. Tie to the bookkeeper's invoice, which was not in the files |
| System input volume, corrected | 582836000 | gal | Table 4 |
| Billed metered, single-family | 359181000 | gal | Table 2 |
| Billed metered, multifamily | 32292000 | gal | Table 2 |
| Billed metered, commercial | 33822000 | gal | Table 2 |
| Billed metered, institutional | 18549000 | gal | Table 2 |
| Billed metered, irrigation | 69191000 | gal | Table 2 |
| Billed metered, hydrant meters | 1400000 | gal | Table 2 |
| Billed metered, total | 514435000 | gal | Table 4 |
| Billed unmetered | 0 | gal | None |
| Unbilled metered | 4127000 | gal | Table 4 |
| Unbilled unmetered | 4863000 | gal | Table 4. Built up from logs, not the default percentage |
| Total authorized consumption | 523425000 | gal | Table 4 |
| Total water loss | 59411000 | gal | Table 4 |
| Average customer meter accuracy | 0.971 |   | Meter tests |
| Customer meter under-registration | 15364000 | gal | Table 4 |
| Data handling errors | 1286000 | gal | Default, 0.25% of billed metered |
| Unauthorized consumption | 1457000 | gal | Default, 0.25% of system input |
| Apparent losses | 18107000 | gal | Table 4 |
| Reported breaks and leaks | 1511000 | gal | Table 4. 51 leaks; the 14 survey leaks (523,300 gal in the log) are in the next line |
| Unreported loss | 39793000 | gal | Table 4 |
| Real losses | 41304000 | gal | Table 4 |
| Average retail volumetric rate | 0.0068 | \$/gal | Table 6 |
| Variable production cost | 0.0045 | \$/gal | Table 6 |
| Value of apparent losses | 123608 | \$ | Table 6 |
| Value of real losses | 184389 | \$ | Table 6 |
| Total GPCD | 125.733 | GPCD | Table 7 |
| Residential GPCD | 84.4511 | GPCD | Table 7 |
| Water loss GPCD | 12.8165 | GPCD | Table 7 |
| Infrastructure leakage index | 2.1257 |   | Table 5 |
| Toilet rebates, fixtures | 61 |   | Inputs |
| Toilet rebates, yearly saving | 579500 | gal | 2025 programs |
| Residential meters changed | 412 |   | Inputs |

**Sheet: Checks**

| Reconciliations and what-ifs |   |   |   |   |
|---|---|---|---|---|
| Every check in the first block should read OK. |   |   |   |   |
| Reconciliation | This file | Should equal | Result | Comment |
| Days in the production log | 365 | 365 | OK |   |
| Daily corrected input adds to Table 1 | 582836 | 582836 | OK | Rounding only |
| Billing by class = billing by meter group | 514435 | 514435 | OK |   |
| Pass-through revenue = \$4.52 x billed volume | 2325241 | 2,325,246.20 | OK | Monthly rounding |
| December active accounts less hydrant meters = active connections | 4191 | 4191 | OK |   |
| August single-family volume by use band = billing | 41688 | 41688 | OK |   |
| Leak log gallons = gpm x hours x 60 | 2034700 | 2034852 | OK | Log rounds each leak to 100 gal |
| Flushing gallons = gpm x minutes | 4222085 | 4222085 | OK |   |
| Months add to the annual loss | 59413 | 59411 | OK | Rounding only |
| Population basis: 3,849 x 2.98 + 624 x 94% x 2.1 | 12701.8 | 12700 | OK |   |
| Surveyed plus unsurveyed main = total main | 52.6 | 52.6 | OK |   |
| Authorized plus losses = input | 582836 | 582836 | OK |   |
| Does this file's method reproduce the 2024 report from the 2024 inputs? |   |   |   |   |
| 2024 figure | Recomputed | Printed | Result | Comment |
| System input volume | 595561 | 595561 | OK |   |
| Customer meter under-registration | 17228.4 | 17228 | OK | Uses the composite rounded to 0.1% |
| Unauthorized consumption | 1488.9 | 1489 | OK |   |
| UARL, MG/yr | 19.2678 | 19.3 | OK |   |
| Total GPCD | 130.91 | 130.9 | OK | 366 days in 2024 |
| Residential GPCD | 86.8118 | 86.8 | OK |   |
| Water loss GPCD | 14.378 | 14.4 | OK |   |
| Well 2 meter change: what it did and did not do |   |   |   |   |
| Case | Loss, kgal | Loss, % | Difference, kgal | Comment |
| As reported: each meter corrected for the days it was in use | 59411 | 0.1019 | 0 |   |
| If Well 2 were not corrected at all | 57755 | 0.0994 | -1656 | Loss would look too small |
| If the old meter's 96.4% were applied all year | 61374.7 | 0.1049 | 1963.7 | Loss would look too large |
| If the old meter slipped another 0.5 points after its March test | 59672.4 | 0.1023 | 261.424 | Bounds the main unknown |
| If the wholesale sale were left in | 62351 | 0.1064 | 2940 | Loss would look too large |
| How much higher the new meter reads than the old one for the same water | 0.0405 |   |   | Why the raw log looks different after July |
| Loss, gal/conn/day: August 2024 | 47.3819 |   |   | Before the swap |
| Loss, gal/conn/day: August 2025 | 47.3174 |   |   | First full month after the swap. No step |
| Well 2 corrected volume, November and December 2025, kgal | 12466.6 |   |   |   |
| Drop in loss, November and December 2025 against 2024, kgal | 3184 |   |   |   |
| Error in the new meter needed to explain that drop | 0.2554 |   |   | It tested within 0.3% |
| Is the drop bigger than the measuring error? |   |   |   |   |
| Drop in losses, 2024 to 2025, kgal | 6000 |   |   |   |
| Half a percent of system input, one year, kgal | 2914.18 |   |   | Reference meter tolerance in the well meter reports, +/-0.5%, applied to all sources |
| Two years combined (root sum of squares), kgal | 4166.51 |   |   | The drop is larger |
| Drop in loss per day | 0.0892 |   |   | Allows for the leap year |
| Judgment calls that move water between lines but not the total loss |   |   |   |   |
| Choice | Used | Other way | Difference | Comment |
| Customer meter under-registration: rounded composite, or group by group | 15364 | 15688.1 | 324.133 | Group by group moves this much from real to apparent losses |
| ILI | 2.1257 | 2.109 | -0.0167 |   |
| Reported leaks: without or with the 14 survey leaks | 1511 | 2034.7 | 523.7 | Real losses do not change |

## Telge\_Prairie\_MUD\_2025\_Water\_Report.docx

[Open the file](output/Telge_Prairie_MUD_2025_Water_Report.docx) · Word document, 198 KB

**Telge Prairie Municipal Utility District**

2025 Annual Water Use and Water Loss Report

Prepared for the Board of Directors by Sabine Gulf Utility Services. March 2026.

[TABLE]

##### Are we losing less water than last year?

**Yes.** Losses fell from 65.4 million gallons to 59.4 million, a drop of about 9%, even though the District grew. About two-thirds of the drop is less leakage. Most of the rest is customer meters that count better.

##### Did the leak survey pay for itself?

**The survey did. The survey plus the repairs has not yet, but should by late July 2026.** Last fall a contractor listened for hidden leaks on the older half of the system and found 14. The survey cost \$7,752 and the repairs cost \$37,325. Those leaks were wasting about 35,000 gallons a day. Stopping them had saved about \$13,000 by New Year's Eve and saves about \$158 more each day.

##### Are we on track for our 2029 goals?

**Yes, on all four.** Home use already meets its goal. One hot, dry summer could push use back up, as 2023 did.

| **Gallons per person per day, unless noted** | **2024** | **2025** | **2029 goal** | **Where we stand** |
|----------------------------------------------|----------|----------|---------------|--------------------|
| All water supplied                           | 130.9    | 125.7    | 122           | On track           |
| Water used in homes                          | 86.8     | 84.5     | 85            | Met                |
| Water lost                                   | 14.4     | 12.8     | 11            | On track           |
| Water lost, share of supply                  | 11.0%    | 10.2%    | 9%            | On track           |

##### Did the new well meter change the numbers?

**It changed the raw readings, not the losses.** The old meter at Well 2 read 3.6% low. The new one is accurate to within 0.3%. Both years' reports correct for what each meter missed, so the comparison is fair.

##### What should we do next?

The Board has set aside \$150,000. We recommend about **\$42,000 to find and fix leaks** in the half of the system not yet checked, **\$93,000 to replace 300 old home meters**, **\$12,000 to test and rebuild the 14 meters serving apartments**, and about \$3,000 in reserve. Section 6 gives the reasons.

#### 1. Summary

Sections 1 to 6 and Tables 1 to 8 follow the 2024 report, with the same method. Where a table has room, 2024 is shown beside 2025. Tables 9 to 11 are new.

In calendar year 2025 the District put 582.8 million gallons (MG) of water into its distribution system, net of a wholesale sale. Of this, 523.4 MG is accounted for as authorized consumption and 59.4 MG, or 10.2%, was lost. Real losses (leakage) were 41.3 MG and apparent losses (metering, data and unauthorized use) were 18.1 MG. Total use was 125.7 gallons per capita per day (GPCD). The infrastructure leakage index (ILI), which compares leakage with the practical minimum for a system this size, was 2.13.

Losses are 6,000 thousand gallons (kgal) lower than in 2024. The reference meters used to check the well meters are good to about half a percent. Applied to all supply in both years, that is an uncertainty of about 4,200 kgal. The drop is larger than that, so we are confident it is real, though its exact size is less certain.

#### 2. System and supply

The District serves an estimated 12,700 people through 4,222 service connections (active and inactive) and 52.6 miles of water main. Average operating pressure is 58 psi. Supply is groundwater from two District wells blended with treated surface water from the Cypress Forks Regional Water Authority. From August 12 to 17 the District sold 2,940 kgal to Bear Hollow MUD while its ground tank was out of service. That water is subtracted below.

Table 1. Water supplied to the system, 2025 (kgal)

[TABLE]

##### The Well 2 meter change

Last year's report recommended replacing the Well 2 meter, and it was done in July. Here is what that did to the numbers:

- **Raw readings went up.** For the same water pumped, the new meter reads about 4% higher than the old one. Anyone comparing the operator's log before and after July will see that.

- **Reported losses did not.** We corrected each meter with its own test for the days it ran. If we had skipped the Well 2 correction, losses would look 1,656 kgal too small. If we had used the old meter's correction all year, they would look 1,964 kgal too large.

- **The meter does not explain the improvement.** In August, the first full month on the new meter, losses were 47 gallons per connection per day, the same as August 2024. Most of the drop came in the fall, as leaks were repaired (Figure 2). For the new meter to explain the November and December drop, it would have to be wrong by about 26%. It tested within 0.3%.

One uncertainty remains. The old meter was last tested in March, and it was wearing out. If it slipped another half point by July, true losses were about 260 kgal higher than shown. That would not change any conclusion here.

#### 3. Consumption

Billed use fell 1.3% while accounts grew. Single-family use fell 1.0% and dedicated irrigation fell 4.5%.

Table 2. Billed metered consumption by class, 2025 (kgal)

| **Class**                     | **Average accounts** | **Consumption** | **Share**  | **Avg. kgal/ account/month** | **2024 consumption** |
|-------------------------------|----------------------|-----------------|------------|------------------------------|----------------------|
| Single-family                 | 3,849                | 359,181         | 69.8%      | 7.8                          | 362,900              |
| Multifamily (master-metered)  | 14                   | 32,292          | 6.3%       | 192.2                        | 32,040               |
| Commercial                    | 118                  | 33,822          | 6.6%       | 24.0                         | 33,260               |
| Institutional                 | 21                   | 18,549          | 3.6%       | 73.6                         | 18,890               |
| Irrigation (dedicated)        | 146                  | 69,191          | 13.4%      | 39.6                         | 72,460               |
| Hydrant meters (construction) | 4                    | 1,400           | 0.3%       | 26.4                         | 1,610                |
| **Total**                     | **4,152**            | **514,435**     | **100.0%** |                              | **521,160**          |

Figure 1. System input and billed consumption by month, 2025

(picture: Line chart of monthly system input and billed consumption in 2025. Both rise from about 30 to 35 million gallons in winter to a peak in August of 69 million gallons supplied and 62 million billed.)

Table 3. Monthly balance, 2025 (kgal)

| **Month** | **System input** | **Billed metered** | **Unbilled authorized** | **Water loss** | **Loss, gal/conn/day** | **2024 loss, gal/conn/day** |
|-----------|------------------|--------------------|-------------------------|----------------|------------------------|-----------------------------|
| Jan       | 34,866           | 29,632             | 532                     | 4,702          | 36                     | 40                          |
| Feb       | 34,307           | 29,412             | 503                     | 4,392          | 37                     | 39                          |
| Mar       | 39,501           | 33,313             | 1,439                   | 4,749          | 36                     | 39                          |
| Apr       | 46,239           | 40,435             | 838                     | 4,966          | 39                     | 42                          |
| May       | 52,397           | 46,309             | 668                     | 5,420          | 41                     | 43                          |
| Jun       | 58,827           | 52,059             | 724                     | 6,044          | 48                     | 46                          |
| Jul       | 63,851           | 57,188             | 731                     | 5,932          | 45                     | 48                          |
| Aug       | 69,391           | 62,337             | 861                     | 6,193          | 47                     | 47                          |
| Sep       | 58,695           | 52,662             | 747                     | 5,286          | 42                     | 47                          |
| Oct       | 50,856           | 45,446             | 705                     | 4,705          | 36                     | 43                          |
| Nov       | 38,798           | 34,649             | 726                     | 3,423          | 27                     | 40                          |
| Dec       | 35,110           | 30,993             | 516                     | 3,601          | 28                     | 40                          |
| **Total** | **582,836**      | **514,435**        | **8,990**               | **59,411**     | **39**                 | **43**                      |

Months are rounded one at a time, so they add to 2 kgal more than the annual totals. The unbilled total of 8,990 kgal is the same as in 2024. That is a coincidence: its two parts in Table 4 both changed.

Figure 2. Water loss per connection by month, 2024 and 2025

(picture: Line chart of water loss in gallons per connection per day by month. The 2025 line stays close to 2024 through August, then falls below it from September as survey leaks are repaired, ending near 27 in November and December against 40 a year earlier. A marker shows the new Well 2 meter on July 18, with no step in the line.)

More than half of the year's drop came in November and December, after the survey leaks were fixed. Losses in those two months ran 52 kgal a day below 2024. The repaired leaks account for about 35 kgal a day of that. Two months is a short record, and monthly figures move around, so 2026 will be the real test.

#### 4. Water balance

Table 4. Annual water balance, 2025

[TABLE]

Table 5. Performance indicators, 2025

| **Indicator**                                  | **2025** | **2024** |
|------------------------------------------------|----------|----------|
| Apparent losses, gal/connection/day            | 11.7     | 13.1     |
| Real losses, gal/connection/day                | 26.8     | 29.7     |
| Real losses, gal/connection/day/psi            | 0.46     | 0.51     |
| Unavoidable annual real losses (UARL), MG/year | 19.4     | 19.3     |
| Infrastructure leakage index (ILI)             | 2.13     | 2.36     |

Table 6. Cost of water losses, 2025

| **Loss**                                           | **kgal**   | **Unit value, \$/kgal** | **Annual value** | **2024 annual value** |
|----------------------------------------------------|------------|-------------------------|------------------|-----------------------|
| Apparent losses, at average retail volumetric rate | 18,107     | 6.83                    | \$123,608        | \$128,929             |
| Real losses, at variable production cost           | 41,304     | 4.46                    | \$184,389        | \$193,155             |
| **Total**                                          | **59,411** |                         | **\$307,997**    | **\$322,084**         |

Dollar values use unrounded unit values. The Authority's charges are most of both unit values, so every gallon not leaked saves real cash.

#### 5. Per capita use and conservation goals

Table 7. Per capita use against Water Conservation Plan goals (GPCD)

| **Measure**                   | **2024** | **2025** | **On-pace mark for 2025** | **2029 goal** | **2034 goal** |
|-------------------------------|----------|----------|---------------------------|---------------|---------------|
| Total GPCD                    | 130.9    | 125.7    | 129.1                     | 122           | 118           |
| Residential GPCD              | 86.8     | 84.5     | 86.4                      | 85            | 82            |
| Water loss GPCD               | 14.4     | 12.8     | 13.7                      | 11            | 9             |
| Water loss, % of system input | 11.0%    | 10.2%    | 10.6%                     | 9%            | 8%            |

The on-pace mark is one-fifth of the way from 2024 to the 2029 goal. Lower is better.

All four measures are ahead of pace. Three cautions:

- **Weather.** Residential use rose about 3 GPCD in 2023, the drought year. A year like that would put it above 85 again. No drought stage was called in 2025, and rainfall was 44.5 inches against 47.9 in 2024.

- **New meters make home use look higher.** Changing all 1,702 old meters that remain would add about 2 GPCD to measured residential use, with nobody using more water. That alone would take 84.5 back over the goal of 85.

- **Leaks come back.** If last fall's repairs work for all of 2026 and nothing new breaks, losses would be about 8.6% and 10.7 GPCD, inside both 2029 goals. Something new will break, so holding that gain takes steady work.

Table 8. Five-year history

| **Year** | **Population** | **Input, kgal** | **Loss, kgal** | **Loss, %** | **Total GPCD** | **Res. GPCD** | **Loss GPCD** | **ILI**  |
|----------|----------------|-----------------|----------------|-------------|----------------|---------------|---------------|----------|
| 2021     | 11,860         | 554,099         | 61,903         | 11.2%       | 128.0          | 86.4          | 14.3          | 2.28     |
| 2022     | 12,070         | 595,630         | 67,405         | 11.3%       | 135.2          | 90.8          | 15.3          | 2.45     |
| 2023     | 12,250         | 626,422         | 75,117         | 12.0%       | 140.1          | 93.6          | 16.8          | 2.71     |
| 2024     | 12,430         | 595,561         | 65,411         | 11.0%       | 130.9          | 86.8          | 14.4          | 2.36     |
| **2025** | **12,700**     | **582,836**     | **59,411**     | **10.2%**   | **125.7**      | **84.5**      | **12.8**      | **2.13** |

2023 was a drought year with outdoor watering well above normal.

##### What was done in 2025

Table 9. Conservation Plan programs, 2025

| **Program**    | **What was done**                                                                                                                                                | **Water effect**                                                                                                     |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| 5.1 Meters     | 412 residential meters changed, about \$127,720. 65 customer meters tested. Well 2 production meter replaced, \$18,400.                                          | None saved, but about 2.2 MG a year more is recorded, worth about \$14,600 a year in billing                         |
| 5.2 Leaks      | 27.2 miles surveyed, 14 hidden leaks fixed. 51 other leaks fixed in an average of 2.2 days, against 5.1 days in 2024. A second service crew started in February. | Survey: 2.9 MG in 2025, about 12.9 MG in a full year                                                                 |
| 5.3 Rates      | Three-block single-family rates in force. In August, 12% of homes used more than 20,000 gallons and took 35% of single-family water.                             | Not estimated                                                                                                        |
| 5.4 Toilets    | 61 rebates, \$4,575 paid.                                                                                                                                        | About 0.6 MG a year                                                                                                  |
| 5.5 Irrigation | 9 of 20 planned audits done. Voluntary twice-a-week watering, May to September.                                                                                  | Audited accounts used 2.8 MG less (17%). About 2.7 MG after allowing for the small drop at other irrigation accounts |
| 5.6 Education  | Bill inserts in May (watering schedule) and October (toilet leaks). This report is posted on the website.                                                        | Not estimated                                                                                                        |

##### Did the leak survey pay for itself?

Table 10. Fall 2025 leak survey, cost and savings

| **Item**                                          | **Amount**                      |
|---------------------------------------------------|---------------------------------|
| Survey, 27.2 miles at \$285                       | \$7,752                         |
| Repairs to 14 leaks, average \$2,666              | \$37,325                        |
| Total cost                                        | \$45,077                        |
| Leakage stopped                                   | 24.6 gpm, or 12,930 kgal a year |
| Value of a full year's saving, at production cost | \$57,721                        |
| Saved by December 31, 2025                        | 2,910 kgal, worth \$12,992      |
| Date the full cost is recovered                   | About July 22, 2026             |

The survey fee was covered before the year ended. Survey and repairs together take about nine months of savings. The leak rates are field estimates. If the true rates were half as large, full payback would move to about May 2027, which is still good. The sums assume the leaks would have kept running. None had been reported, and three were draining to ditches or storm sewers.

#### 6. Recommendations

Of last year's five recommendations, the Well 2 meter and the leak survey are done. Residential meter changes (412 of about 2,100) and irrigation audits (9 of 20) are under way. Meters for the automatic flushing valves were not bought.

We recommend that the Board **approve the split in Table 11** and authorize the survey to start in April.

Table 11. Recommended use of the \$150,000

| **Item**                                        | **Cost**      | **Expected return**                    | **Payback**               |
|-------------------------------------------------|---------------|----------------------------------------|---------------------------|
| 1\. Leak survey of the remaining 25.4 miles     | \$7,239       | Finds the leaks                        | See item 2                |
| 2\. Repairs to what it finds (allowance)        | \$35,000      | About 6.0 MG, \$27,000 a year          | About 1 year, with item 1 |
| 3\. Test and rebuild 14 apartment master meters | \$11,900      | About 0.5 MG recorded, \$3,200 a year  | About 4 years             |
| 4\. Change 300 residential meters               | \$93,000      | About 1.6 MG recorded, \$10,600 a year | About 9 years             |
| 5\. Reserve                                     | \$2,861       | Goes to item 4 if not needed           |                           |
| **Total**                                       | **\$150,000** | **About \$41,000 a year**              |                           |

**Leaks come first because they pay back fastest.** Leakage is 70% of all losses. The remaining pipe is newer and mostly PVC, so we expect about half as many leaks per mile as last fall, or six or seven. The repair allowance is larger than that needs. It would cover 13 leaks, the rate found last fall, so that nothing found has to wait for money.

**The apartment meters are next.** Each one carries about 2.3 MG a year, as much as 25 homes on old meters, so a small error costs more. This assumes a rebuild brings them from 98.0% to 99.5% accurate. Any that test well should be left alone, and the \$850 kept.

**Residential meters get the largest share but not all of it.** Old meters recorded 94.1% of the water in our tests, and newer ones 99.5%. Each change adds about \$35 a year in billing for \$310. Unlike leak savings, this is money customers start paying for water they already use. Spending all \$150,000 here would buy 483 meters and return about \$17,000 a year, less than half of what this split returns. Within the old group, our tests show no clear pattern by age, so change the meters at high-use homes first. After 2026, about 1,402 old meters would remain.

**Meters for the flushing valves can wait.** Six would cost \$14,400. The valves use about 2.4 MG a year, 0.4% of supply. That water is already counted as authorized use, so meters would measure it but not reduce losses. First, try shorter run times where chlorine levels allow. That costs almost nothing.

##### Timing

- **April:** survey starts. First 150 residential meters ordered.

- **By August:** survey repairs finished. Apartment meters tested and rebuilt.

- **October:** we report to the Board what was found and spent. If repairs cost about what we expect, some \$20,000 will be left, enough for about 65 more residential meters.

##### Outside this budget

- Finish the other 11 irrigation audits.

- Plan to survey Sections 1 to 6 again in fall 2027. At today's price that is \$7,752, plus repairs.

- Get a price for replacing 1 to 2 inch meters. They tested at 97.4% and missed about 2.7 MG in 2025, second only to the old residential meters.

#### Appendix A. Method

The method is the same as in 2024. The balance follows AWWA Manual M36 and the Texas Water Development Board water loss audit. Volumes are in thousand gallons (kgal) and cover January 1 to December 31. 2025 had 365 days.

**Supply.** Corrected volume = registered volume / meter accuracy, by meter.

**Customer meter under-registration.** Billed volume / accuracy, less billed volume. Accuracy comes from bench tests by meter group, weighted by billed volume. The 2025 composite was 97.1% (96.8% in 2024).

**Data handling errors.** 0.25% of billed metered consumption (default). **Unauthorized consumption.** 0.25% of system input volume (default).

**Real losses.** Water losses less apparent losses. Reported leaks come from the leak log. The rest is unreported and background leakage.

**UARL** (gal/day) = (5.41 Lm + 0.15 Nc + 7.5 Lp) x P, where Lm is miles of main, Nc is service connections, Lp is miles of customer-side service line (taken as zero because meters are at the property line) and P is average pressure in psi. ILI = real losses / UARL.

**Per capita.** Total GPCD = system input / population / days. Residential GPCD = single-family plus multifamily billed consumption / population / days. Water loss GPCD = total water losses / population / days.

**Cost.** Average retail volumetric rate = volumetric water revenue plus Authority fee pass-through, divided by billed volume. Variable production cost is the volume-weighted cost of groundwater and surface water (fee or purchase price plus power and chemicals).

##### New situations in 2025

- **Two meters at Well 2.** Each was corrected with its own test: 96.4% through July 13 and 100.3% from July 18. The well was off in between.

- **Wholesale sale.** The Bear Hollow water was subtracted as read. It is not in the District's use or per capita figures.

- **Leaks found by the survey.** The 14 survey leaks are counted as unreported leakage, because nobody had reported them. Their 523 kgal in the leak log is therefore not in the "reported" line of Table 4. Counting it there would make that line 2,035 kgal and change no total.

- **Meter tests.** One of 66 test meters cracked when removed and was not tested. It is left out.

##### Engineer's review

[TABLE]
