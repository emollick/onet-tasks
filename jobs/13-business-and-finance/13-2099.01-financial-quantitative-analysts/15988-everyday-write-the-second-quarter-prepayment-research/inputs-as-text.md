# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2Q26\_prepay\_results.xlsx

[Open the file](inputs/2Q26_prepay_results.xlsx) · Excel workbook, 47 KB

**Sheet: Contents**

| 2Q26 prepayment run - results |   |
|---|---|
| Tab | What is in it |
| Cohorts | Static data for the 15 cohorts as of 6/30/2026 |
| Monthly | Balances, paydowns and speeds by cohort, Apr 2025 - Jun 2026 |
| Tracking | Actual vs. locked projection vs. model re-run, by cohort and month, Jan - Jun 2026 |
| Rate\_Index | Member Lock Index, monthly average |
| Seasonals | Turnover seasonal factors |
| LoanSize | 30-year 6.0, 6.5 and 7.0 pools by average loan size, Jan - Jun 2026 |
| LoanSize\_Reg | Pool-level regression of the model miss on loan size |
| Proj\_3Q26 | Projected speeds Jul - Sep 2026, model v4.3 |
| Valuation | Average life and book yield, March speeds vs. July speeds |
| Speed\_Grid | Average life and book yield of the premium cohorts across a range of speeds |
| Run ID | PQ-2026Q2-03 (final) |
| Run by | K. Jimenez, 7/10/2026 |
| Factor tapes | May, June and July 2026 (July tape received 7/7/2026) |
| Universe | Agency MBS held by 58 credit unions on the bond accounting service; fixed-rate UMBS/Gold/PC, 30-year and 15-year |
| Month convention | Month = month the borrower paid. June 2026 = July factor. |
| SMM | Prepaid principal / (beginning balance - scheduled principal) |
| CPR | 1 - (1 - SMM)^12 |

**Sheet: Cohorts**

| Cohorts as of 6/30/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Carrying price = amortized cost per 100 of current face, balance-weighted across holders. Average loan size is current balance. |   |   |   |   |   |   |   |   |   |   |   |
| Cohort | Term (yrs) | Coupon | Origination | WAC (%) | WALA (mos) | WAM (mos) | Avg loan size (\$000) | Pools | Credit unions holding | Ending balance 6/30/26 (\$) | Avg carrying price |
| U30-2.0 | 30 | 2 | 2020-21 | 2.93 | 64 | 294 | 298 | 212 | 49 | 371266428 | 101.42 |
| U30-2.5 | 30 | 2.5 | 2020-21 | 3.36 | 62 | 296 | 286 | 198 | 47 | 328179904 | 102.18 |
| U30-3.0 | 30 | 3 | 2021-22 | 3.72 | 53 | 305 | 279 | 121 | 38 | 163729485 | 101.87 |
| U30-3.5 | 30 | 3.5 | 2022 | 4.21 | 50 | 308 | 264 | 74 | 29 | 85965909 | 100.64 |
| U30-4.0 | 30 | 4 | 2018-19 | 4.58 | 88 | 270 | 201 | 63 | 27 | 61816479 | 101.55 |
| U30-4.5 | 30 | 4.5 | 2022 | 5.24 | 45 | 313 | 271 | 58 | 26 | 78299750 | 99.72 |
| U30-5.0 | 30 | 5 | 2022-23 | 5.81 | 41 | 317 | 283 | 84 | 33 | 151951480 | 99.31 |
| U30-5.5 | 30 | 5.5 | 2022-24 | 6.34 | 33 | 325 | 304 | 117 | 41 | 240753216 | 100.18 |
| U30-6.0 | 30 | 6 | 2023-24 | 6.87 | 28 | 330 | 322 | 96 | 36 | 177390158 | 101.52 |
| U30-6.5 | 30 | 6.5 | 2023-24 | 7.36 | 27 | 331 | 331 | 52 | 22 | 69856384 | 102.61 |
| U30-7.0 | 30 | 7 | 2023-24 | 7.84 | 29 | 329 | 288 | 9 | 4 | 9306999 | 103.44 |
| U15-1.5 | 15 | 1.5 | 2020-21 | 2.41 | 62 | 116 | 214 | 61 | 31 | 97018631 | 100.96 |
| U15-2.0 | 15 | 2 | 2020-21 | 2.79 | 63 | 115 | 207 | 88 | 37 | 132054355 | 101.63 |
| U15-2.5 | 15 | 2.5 | 2021-22 | 3.24 | 55 | 123 | 194 | 40 | 22 | 51148548 | 101.21 |
| U15-5.0 | 15 | 5 | 2023-24 | 5.79 | 29 | 149 | 236 | 31 | 17 | 58824627 | 100.37 |

**Sheet: Monthly**

| Paydowns and speeds by cohort and month |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| End balance = beginning balance - scheduled - prepaid + net purchases. Net purchases come in at month end. |   |   |   |   |   |   |   |   |
| Month | Cohort | Beginning balance (\$) | Scheduled principal (\$) | Prepaid principal (\$) | Net purchases (\$) | Ending balance (\$) | SMM (%) | CPR (%) |
| 2025-04-01 | U30-2.0 | 413375008 | 901693 | 1932800 | 0 | 410540515 | 0.4686 | 5.4804 |
| 2025-05-01 | U30-2.0 | 410540515 | 899659 | 2289854 | 0 | 407351002 | 0.559 | 6.5055 |
| 2025-06-01 | U30-2.0 | 407351002 | 896814 | 2273316 | 0 | 404180872 | 0.5593 | 6.509 |
| 2025-07-01 | U30-2.0 | 404180872 | 893976 | 2285825 | 0 | 401001071 | 0.5668 | 6.5935 |
| 2025-08-01 | U30-2.0 | 401001071 | 891079 | 2213450 | 0 | 397896542 | 0.5532 | 6.4402 |
| 2025-09-01 | U30-2.0 | 397896542 | 888314 | 1846476 | 0 | 395161752 | 0.4651 | 5.4406 |
| 2025-10-01 | U30-2.0 | 395161752 | 886341 | 1962703 | 0 | 392312708 | 0.4978 | 5.8127 |
| 2025-11-01 | U30-2.0 | 392312708 | 884082 | 1733057 | 0 | 389695569 | 0.4428 | 5.1855 |
| 2025-12-01 | U30-2.0 | 389695569 | 882317 | 1708163 | 0 | 387105089 | 0.4393 | 5.1464 |
| 2026-01-01 | U30-2.0 | 387105089 | 880585 | 1377595 | 0 | 384846909 | 0.3567 | 4.1972 |
| 2026-02-01 | U30-2.0 | 384846909 | 879587 | 1400964 | 0 | 382566358 | 0.3649 | 4.2916 |
| 2026-03-01 | U30-2.0 | 382566358 | 878517 | 1780430 | 0 | 379907411 | 0.4665 | 5.4562 |
| 2026-04-01 | U30-2.0 | 379907411 | 876555 | 1830840 | 0 | 377200016 | 0.483 | 5.6448 |
| 2026-05-01 | U30-2.0 | 377200016 | 874450 | 2127317 | 0 | 374198249 | 0.5653 | 6.5765 |
| 2026-06-01 | U30-2.0 | 374198249 | 871630 | 2060191 | 0 | 371266428 | 0.5518 | 6.4248 |
| 2025-04-01 | U30-2.5 | 365694260 | 742390 | 1893554 | 0 | 363058316 | 0.5189 | 6.0516 |
| 2025-05-01 | U30-2.5 | 363058316 | 740606 | 1956611 | 0 | 360361099 | 0.54 | 6.2913 |
| 2025-06-01 | U30-2.5 | 360361099 | 738669 | 2168898 | 0 | 357453532 | 0.6031 | 7.0019 |
| 2025-07-01 | U30-2.5 | 357453532 | 736269 | 2108720 | 0 | 354608543 | 0.5911 | 6.8676 |
| 2025-08-01 | U30-2.5 | 354608543 | 733966 | 2001403 | 0 | 351873174 | 0.5656 | 6.5796 |
| 2025-09-01 | U30-2.5 | 351873174 | 731859 | 1850726 | 0 | 349290589 | 0.5271 | 6.1446 |
| 2025-10-01 | U30-2.5 | 349290589 | 730040 | 1737594 | 0 | 346822955 | 0.4985 | 5.8207 |
| 2025-11-01 | U30-2.5 | 346822955 | 728435 | 1473212 | 0 | 344621308 | 0.4257 | 4.9901 |
| 2025-12-01 | U30-2.5 | 344621308 | 727365 | 1526003 | 0 | 342367940 | 0.4437 | 5.1969 |
| 2026-01-01 | U30-2.5 | 342367940 | 726165 | 1312261 | 0 | 340329514 | 0.3841 | 4.5131 |
| 2026-02-01 | U30-2.5 | 340329514 | 725401 | 1331688 | 0 | 338272425 | 0.3921 | 4.6054 |
| 2026-03-01 | U30-2.5 | 338272425 | 724580 | 1645888 | 0 | 335901957 | 0.4876 | 5.6968 |
| 2026-04-01 | U30-2.5 | 335901957 | 723065 | 1754588 | 0 | 333424304 | 0.5235 | 6.104 |
| 2026-05-01 | U30-2.5 | 333424304 | 721294 | 1825688 | 0 | 330877322 | 0.5487 | 6.3898 |
| 2026-06-01 | U30-2.5 | 330877322 | 719345 | 1978073 | 0 | 328179904 | 0.5991 | 6.9573 |
| 2025-04-01 | U30-3.0 | 182030537 | 335059 | 933234 | 0 | 180762244 | 0.5136 | 5.9923 |
| 2025-05-01 | U30-3.0 | 180762244 | 334371 | 1074578 | 0 | 179353295 | 0.5956 | 6.9173 |
| 2025-06-01 | U30-3.0 | 179353295 | 333410 | 1073120 | 0 | 177946765 | 0.5994 | 6.9608 |
| 2025-07-01 | U30-3.0 | 177946765 | 332439 | 1086994 | 0 | 176527332 | 0.612 | 7.1017 |
| 2025-08-01 | U30-3.0 | 176527332 | 331429 | 1038754 | 0 | 175157149 | 0.5895 | 6.8496 |
| 2025-09-01 | U30-3.0 | 175157149 | 330496 | 862632 | 0 | 173964021 | 0.4934 | 5.763 |
| 2025-10-01 | U30-3.0 | 173964021 | 329885 | 848055 | 0 | 172786081 | 0.4884 | 5.7061 |
| 2025-11-01 | U30-3.0 | 172786081 | 329291 | 751250 | 0 | 171705540 | 0.4356 | 5.104 |
| 2025-12-01 | U30-3.0 | 171705540 | 328873 | 802314 | 0 | 170574353 | 0.4682 | 5.4755 |
| 2026-01-01 | U30-3.0 | 170574353 | 328348 | 618178 | 0 | 169627827 | 0.3631 | 4.2713 |
| 2026-02-01 | U30-3.0 | 169627827 | 328170 | 663279 | 0 | 168636378 | 0.3918 | 4.6013 |
| 2026-03-01 | U30-3.0 | 168636378 | 327898 | 847197 | 0 | 167461283 | 0.5034 | 5.8759 |
| 2026-04-01 | U30-3.0 | 167461283 | 327259 | 854355 | 0 | 166279669 | 0.5112 | 5.9646 |
| 2026-05-01 | U30-3.0 | 166279669 | 326595 | 936196 | 0 | 165016878 | 0.5641 | 6.5635 |
| 2026-06-01 | U30-3.0 | 165016878 | 325759 | 961634 | 0 | 163729485 | 0.5839 | 6.7861 |
| 2025-04-01 | U30-3.5 | 95847083 | 161002 | 498848 | 0 | 95187233 | 0.5213 | 6.0798 |
| 2025-05-01 | U30-3.5 | 95187233 | 160725 | 586216 | 0 | 94440292 | 0.6169 | 7.1567 |
| 2025-06-01 | U30-3.5 | 94440292 | 160294 | 606882 | 0 | 93673116 | 0.6437 | 7.4567 |
| 2025-07-01 | U30-3.5 | 93673116 | 159821 | 611856 | 0 | 92901439 | 0.6543 | 7.5751 |
| 2025-08-01 | U30-3.5 | 92901439 | 159332 | 591675 | 0 | 92150432 | 0.638 | 7.3927 |
| 2025-09-01 | U30-3.5 | 92150432 | 158871 | 515271 | 0 | 91476290 | 0.5601 | 6.5183 |
| 2025-10-01 | U30-3.5 | 91476290 | 158535 | 481686 | 0 | 90836069 | 0.5275 | 6.1494 |
| 2025-11-01 | U30-3.5 | 90836069 | 158252 | 445081 | 0 | 90232736 | 0.4908 | 5.7336 |
| 2025-12-01 | U30-3.5 | 90232736 | 158028 | 439480 | 0 | 89635228 | 0.4879 | 5.7003 |
| 2026-01-01 | U30-3.5 | 89635228 | 157809 | 342894 | 0 | 89134525 | 0.3832 | 4.5029 |
| 2026-02-01 | U30-3.5 | 89134525 | 157755 | 350770 | 0 | 88626000 | 0.3942 | 4.6295 |
| 2026-03-01 | U30-3.5 | 88626000 | 157685 | 450903 | 0 | 88017412 | 0.5097 | 5.9476 |

… (168 more rows in the original file)

**Sheet: Tracking**

| Actual vs. projected prepayments, model v4.2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Locked = projection as published, index held flat from the lock date (1Q26 locked 12/31/2025 at 6.21; 2Q26 locked 3/31/2026 at 5.94). |   |   |   |   |   |   |   |   |   |
| Re-run = same model on the index as it actually came in. Projected dollars are projected SMM x actual (beginning balance - scheduled). |   |   |   |   |   |   |   |   |   |
| Quarter | Month | Cohort | Beginning balance less scheduled (\$) | Actual prepaid (\$) | Locked projection prepaid (\$) | Re-run prepaid (\$) | Actual CPR (%) | Locked CPR (%) | Re-run CPR (%) |
| 1Q26 | 2026-01-01 | U30-2.0 | 386224504 | 1377595 | 1469904 | 1469904 | 4.1972 | 4.4726 | 4.4726 |
| 1Q26 | 2026-02-01 | U30-2.0 | 383967322 | 1400964 | 1500610 | 1500610 | 4.2916 | 4.5903 | 4.5903 |
| 1Q26 | 2026-03-01 | U30-2.0 | 381687841 | 1780430 | 1865019 | 1865019 | 5.4562 | 5.7085 | 5.7085 |
| 2Q26 | 2026-04-01 | U30-2.0 | 379030856 | 1830840 | 1989633 | 1989633 | 5.6448 | 6.1204 | 6.1204 |
| 2Q26 | 2026-05-01 | U30-2.0 | 376325566 | 2127317 | 2171553 | 2171553 | 6.5765 | 6.7089 | 6.7089 |
| 2Q26 | 2026-06-01 | U30-2.0 | 373326619 | 2060191 | 2232386 | 2232386 | 6.4248 | 6.9443 | 6.9443 |
| 1Q26 | 2026-01-01 | U30-2.5 | 341641775 | 1312261 | 1372746 | 1372746 | 4.5131 | 4.7166 | 4.7166 |
| 1Q26 | 2026-02-01 | U30-2.5 | 339604113 | 1331688 | 1401298 | 1401298 | 4.6054 | 4.8407 | 4.8407 |
| 1Q26 | 2026-03-01 | U30-2.5 | 337547845 | 1645888 | 1741914 | 1741914 | 5.6968 | 6.0198 | 6.0198 |
| 2Q26 | 2026-04-01 | U30-2.5 | 335178892 | 1754588 | 1858409 | 1858409 | 6.104 | 6.4542 | 6.4542 |
| 2Q26 | 2026-05-01 | U30-2.5 | 332703010 | 1825688 | 2028155 | 2028154 | 6.3898 | 7.0748 | 7.0748 |
| 2Q26 | 2026-06-01 | U30-2.5 | 330157977 | 1978073 | 2085780 | 2085780 | 6.9573 | 7.3231 | 7.3231 |
| 1Q26 | 2026-01-01 | U30-3.0 | 170246005 | 618178 | 708201 | 708201 | 4.2713 | 4.8792 | 4.8792 |
| 1Q26 | 2026-02-01 | U30-3.0 | 169299657 | 663279 | 723241 | 723242 | 4.6013 | 5.0076 | 5.0076 |
| 1Q26 | 2026-03-01 | U30-3.0 | 168308480 | 847197 | 899406 | 899407 | 5.8759 | 6.2274 | 6.2274 |
| 2Q26 | 2026-04-01 | U30-3.0 | 167134024 | 854355 | 959670 | 959670 | 5.9646 | 6.6768 | 6.6768 |
| 2Q26 | 2026-05-01 | U30-3.0 | 165953074 | 936196 | 1047779 | 1047778 | 6.5635 | 7.3188 | 7.3188 |
| 2Q26 | 2026-06-01 | U30-3.0 | 164691119 | 961634 | 1077647 | 1077645 | 6.7861 | 7.5756 | 7.5756 |
| 1Q26 | 2026-01-01 | U30-3.5 | 89477419 | 342894 | 384923 | 384923 | 4.5029 | 5.0419 | 5.0419 |
| 1Q26 | 2026-02-01 | U30-3.5 | 88976770 | 350770 | 393092 | 393093 | 4.6295 | 5.1746 | 5.1746 |
| 1Q26 | 2026-03-01 | U30-3.5 | 88468315 | 450903 | 489009 | 489012 | 5.9476 | 6.435 | 6.4351 |
| 2Q26 | 2026-04-01 | U30-3.5 | 87859981 | 464184 | 521873 | 521873 | 6.1589 | 6.8995 | 6.8995 |
| 2Q26 | 2026-05-01 | U30-3.5 | 87238648 | 553267 | 569847 | 569843 | 7.3505 | 7.5629 | 7.5628 |
| 2Q26 | 2026-06-01 | U30-3.5 | 86528681 | 562772 | 585801 | 585794 | 7.5314 | 7.8282 | 7.8282 |
| 1Q26 | 2026-01-01 | U30-4.0 | 65270523 | 335941 | 336716 | 336716 | 6.0044 | 6.0179 | 6.0179 |
| 1Q26 | 2026-02-01 | U30-4.0 | 64799884 | 322923 | 343348 | 343352 | 5.8189 | 6.1762 | 6.1763 |
| 1Q26 | 2026-03-01 | U30-4.0 | 64342423 | 380017 | 427078 | 427095 | 6.8616 | 7.6807 | 7.681 |
| 2Q26 | 2026-04-01 | U30-4.0 | 63828152 | 426209 | 455503 | 455503 | 7.7251 | 8.2354 | 8.2354 |
| 2Q26 | 2026-05-01 | U30-4.0 | 63268076 | 842558 | 496856 | 496840 | 14.8607 | 9.0273 | 9.027 |
| 2Q26 | 2026-06-01 | U30-4.0 | 62292930 | 476451 | 507158 | 507128 | 8.8018 | 9.344 | 9.3435 |
| 1Q26 | 2026-01-01 | U30-4.5 | 81696925 | 368842 | 375041 | 375041 | 5.2852 | 5.3718 | 5.3718 |
| 1Q26 | 2026-02-01 | U30-4.5 | 81208901 | 338924 | 382885 | 382999 | 4.8948 | 5.5133 | 5.5149 |
| 1Q26 | 2026-03-01 | U30-4.5 | 80750774 | 471474 | 476459 | 476949 | 6.7857 | 6.8551 | 6.8619 |
| 2Q26 | 2026-04-01 | U30-4.5 | 80160276 | 524555 | 509155 | 509155 | 7.576 | 7.3613 | 7.3613 |
| 2Q26 | 2026-05-01 | U30-4.5 | 79516959 | 547377 | 555522 | 555018 | 7.9548 | 8.0687 | 8.0617 |
| 2Q26 | 2026-06-01 | U30-4.5 | 78851123 | 551373 | 570948 | 570030 | 8.0758 | 8.3512 | 8.3383 |
| 1Q26 | 2026-01-01 | U30-5.0 | 148529509 | 726694 | 754184 | 754184 | 5.7157 | 5.9259 | 5.9259 |
| 1Q26 | 2026-02-01 | U30-5.0 | 149945041 | 680982 | 782394 | 785603 | 5.3158 | 6.0848 | 6.1091 |
| 1Q26 | 2026-03-01 | U30-5.0 | 151742156 | 1010611 | 989245 | 1003242 | 7.7057 | 7.5486 | 7.6516 |
| 2Q26 | 2026-04-01 | U30-5.0 | 150532592 | 974049 | 1078531 | 1078531 | 7.4944 | 8.2669 | 8.2669 |
| 2Q26 | 2026-05-01 | U30-5.0 | 149359920 | 1001060 | 1176675 | 1162330 | 7.7528 | 9.0547 | 8.949 |
| 2Q26 | 2026-06-01 | U30-5.0 | 148160613 | 1126175 | 1208797 | 1182582 | 8.7494 | 9.3628 | 9.1686 |
| 1Q26 | 2026-01-01 | U30-5.5 | 242521816 | 1390294 | 1509172 | 1509172 | 6.6664 | 7.217 | 7.217 |
| 1Q26 | 2026-02-01 | U30-5.5 | 240858208 | 1573575 | 1547323 | 1609425 | 7.5642 | 7.4424 | 7.7302 |
| 1Q26 | 2026-03-01 | U30-5.5 | 242059297 | 2139712 | 1901128 | 2164143 | 10.1067 | 9.0281 | 10.2165 |
| 2Q26 | 2026-04-01 | U30-5.5 | 239644138 | 2397820 | 2455239 | 2455239 | 11.3677 | 11.6248 | 11.6248 |
| 2Q26 | 2026-05-01 | U30-5.5 | 236972186 | 2232187 | 2653976 | 2399892 | 10.7359 | 12.6417 | 11.4982 |
| 2Q26 | 2026-06-01 | U30-5.5 | 238123633 | 2068542 | 2741961 | 2258650 | 9.9403 | 12.9755 | 10.8068 |
| 1Q26 | 2026-01-01 | U30-6.0 | 196085898 | 2698257 | 2655952 | 2655952 | 15.3186 | 15.096 | 15.096 |
| 1Q26 | 2026-02-01 | U30-6.0 | 199890120 | 3469572 | 2822347 | 3189240 | 18.9511 | 15.6876 | 17.5521 |
| 1Q26 | 2026-03-01 | U30-6.0 | 196223006 | 4953367 | 3095768 | 4360054 | 26.4211 | 17.3728 | 23.635 |
| 2Q26 | 2026-04-01 | U30-6.0 | 191075982 | 5377232 | 4956205 | 4956205 | 29.0039 | 27.048 | 27.048 |
| 2Q26 | 2026-05-01 | U30-6.0 | 185509465 | 4750298 | 5101675 | 4308645 | 26.7494 | 28.44 | 24.5726 |
| 2Q26 | 2026-06-01 | U30-6.0 | 180573673 | 3183515 | 5037243 | 3217905 | 19.2205 | 28.7879 | 19.4082 |
| 1Q26 | 2026-01-01 | U30-6.5 | 84610579 | 2945251 | 2682036 | 2682036 | 34.6333 | 32.0598 | 32.0598 |
| 1Q26 | 2026-02-01 | U30-6.5 | 83703654 | 3333921 | 2705142 | 2836168 | 38.5987 | 32.5796 | 33.8767 |

… (34 more rows in the original file)

**Sheet: Rate\_Index**

| Member Lock Index (30-year fixed, monthly average, %) |   |
|---|---|
| Balance-weighted note rate on conforming 30-year fixed locks reported by 61 member credit unions. Model incentive = WAC less (65% prior month, 35% month before). |   |
| Index on 7/10/2026: 6.35 |   |
| Month | Index (%) |
| 2025-02-01 | 6.88 |
| 2025-03-01 | 6.71 |
| 2025-04-01 | 6.76 |
| 2025-05-01 | 6.85 |
| 2025-06-01 | 6.83 |
| 2025-07-01 | 6.74 |
| 2025-08-01 | 6.6 |
| 2025-09-01 | 6.38 |
| 2025-10-01 | 6.27 |
| 2025-11-01 | 6.25 |
| 2025-12-01 | 6.21 |
| 2026-01-01 | 6.12 |
| 2026-02-01 | 5.98 |
| 2026-03-01 | 5.94 |
| 2026-04-01 | 6.1 |
| 2026-05-01 | 6.26 |
| 2026-06-01 | 6.33 |

**Sheet: Seasonals**

| Turnover seasonal factors (average = 1.00) |   |
|---|---|
| Estimated on discount 30-year speeds, 2016 - 2025. Applied to the turnover piece of the model only. |   |
| Month | Factor |
| Jan | 0.76 |
| Feb | 0.78 |
| Mar | 0.97 |
| Apr | 1.04 |
| May | 1.14 |
| Jun | 1.18 |
| Jul | 1.16 |
| Aug | 1.15 |
| Sep | 1.02 |
| Oct | 1.01 |
| Nov | 0.88 |
| Dec | 0.91 |

**Sheet: LoanSize**

| 30-year 6.0, 6.5 and 7.0 pools by average current loan size |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 157 pools. Bucket = pool average current loan size at 6/30/2026. v4.3 = model with loan-size term, back-cast over the same months on the actual index. |   |   |   |   |   |   |   |   |   |
| Loan size | Pools | Month | Beginning balance less scheduled (\$) | Actual prepaid (\$) | v4.2 re-run prepaid (\$) | v4.3 back-cast prepaid (\$) | Actual CPR (%) | v4.2 re-run CPR (%) | v4.3 back-cast CPR (%) |
| Under \$200k | 7 | 2026-01-01 | 25339263 | 281875 | 544071 | 258017 | 12.5617 | 22.9306 | 11.5574 |
| Under \$200k | 7 | 2026-02-01 | 25689010 | 239141 | 595639 | 277116 | 10.6163 | 24.536 | 12.2037 |
| Under \$200k | 7 | 2026-03-01 | 25686866 | 315126 | 719015 | 338495 | 13.7678 | 28.872 | 14.7161 |
| Under \$200k | 7 | 2026-04-01 | 25347444 | 328359 | 771030 | 361035 | 14.4841 | 30.9741 | 15.8147 |
| Under \$200k | 7 | 2026-05-01 | 25111701 | 302071 | 740563 | 364301 | 13.5172 | 30.1774 | 16.0847 |
| Under \$200k | 7 | 2026-06-01 | 24897773 | 284443 | 651458 | 342558 | 12.8799 | 27.2517 | 15.3165 |
| \$200k-\$300k | 54 | 2026-01-01 | 100384550 | 1648141 | 1827105 | 1607344 | 18.0167 | 19.7822 | 17.6093 |
| \$200k-\$300k | 54 | 2026-02-01 | 101736664 | 1938278 | 2064285 | 1808418 | 20.6125 | 21.807 | 19.3639 |
| \$200k-\$300k | 54 | 2026-03-01 | 100429233 | 2398389 | 2599951 | 2268073 | 25.1777 | 27.0031 | 23.9754 |
| \$200k-\$300k | 54 | 2026-04-01 | 97934220 | 2300024 | 2832047 | 2461784 | 24.8126 | 29.6812 | 26.3246 |
| \$200k-\$300k | 54 | 2026-05-01 | 95626499 | 2509991 | 2588881 | 2262390 | 27.3257 | 28.0611 | 24.9725 |
| \$200k-\$300k | 54 | 2026-06-01 | 93316887 | 1874617 | 2105129 | 1857263 | 21.6135 | 23.9521 | 21.4348 |
| \$300k-\$400k | 69 | 2026-01-01 | 120084439 | 2928680 | 2363059 | 2878184 | 25.6428 | 21.2187 | 25.2573 |
| \$300k-\$400k | 69 | 2026-02-01 | 120730125 | 3329883 | 2639531 | 3243357 | 28.5109 | 23.2999 | 27.876 |
| \$300k-\$400k | 69 | 2026-03-01 | 118302797 | 4354649 | 3278451 | 4045087 | 36.2402 | 28.6265 | 34.1302 |
| \$300k-\$400k | 69 | 2026-04-01 | 113836100 | 4628644 | 3511964 | 4355662 | 39.2331 | 31.3428 | 37.385 |
| \$300k-\$400k | 69 | 2026-05-01 | 109166761 | 4045465 | 3146798 | 3827466 | 36.4371 | 29.601 | 34.8372 |
| \$300k-\$400k | 69 | 2026-06-01 | 105404640 | 3144348 | 2523388 | 2975698 | 30.4707 | 25.2316 | 29.0822 |
| Over \$400k | 27 | 2026-01-01 | 45714516 | 1200477 | 1011940 | 1391755 | 27.3368 | 23.5564 | 30.9963 |
| Over \$400k | 27 | 2026-02-01 | 45839819 | 1637706 | 1123112 | 1562603 | 35.3748 | 25.7455 | 34.0448 |
| Over \$400k | 27 | 2026-03-01 | 44586519 | 1926907 | 1367631 | 1914869 | 41.1482 | 31.1918 | 40.9486 |
| Over \$400k | 27 | 2026-04-01 | 42617840 | 1932217 | 1446649 | 2039960 | 42.6947 | 33.927 | 44.4895 |
| Over \$400k | 27 | 2026-05-01 | 40687085 | 1848568 | 1289422 | 1774649 | 42.7635 | 32.0536 | 41.4426 |
| Over \$400k | 27 | 2026-06-01 | 38956836 | 1205826 | 1024017 | 1353850 | 31.4293 | 27.3597 | 34.587 |

**Sheet: LoanSize\_Reg**

| Pool-level regression: actual SMM less v4.2 re-run SMM, in percentage points of SMM |   |   |   |
|---|---|---|---|
| 942 pool-months (157 pools x Jan - Jun 2026). OLS, unweighted, standard errors clustered by pool. R-squared 0.35. |   |   |   |
| Term | Coefficient | Std. error | t-stat |
| Intercept | -0.3932 | 0.3118 | -1.261 |
| ln(avg loan size / \$300k) | 2.617 | 0.2412 | 10.8483 |
| Rate incentive (WAC - lagged index, pts) | 0.6146 | 0.4039 | 1.5219 |
| 6.5 / 7.0 coupon dummy | 0.1101 | 0.2471 | 0.4458 |

**Sheet: Proj\_3Q26**

| Projected CPR (%), 3Q26, model v4.3 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Locked 7/10/2026 with the index flat at 6.35. Down 50 / up 50 move the index on 7/10 and hold it there. Published lines (6.5 and 7.0 combined). |   |   |   |   |   |   |
| Line | Jul 2026 | Aug 2026 | Sep 2026 | 3Q26 base | 3Q26 index down 50 bp | 3Q26 index up 50 bp |
| 30yr 2.0 | 6.4119 | 6.3566 | 5.6381 | 6.1375 | 6.1375 | 6.1375 |
| 30yr 2.5 | 6.7616 | 6.7034 | 5.9456 | 6.4724 | 6.4724 | 6.4724 |
| 30yr 3.0 | 6.9948 | 6.9345 | 6.1506 | 6.6957 | 6.6957 | 6.6957 |
| 30yr 3.5 | 7.228 | 7.1657 | 6.3556 | 6.919 | 6.9191 | 6.919 |
| 30yr 4.0 | 8.627 | 8.5526 | 7.5858 | 8.2588 | 8.2591 | 8.2588 |
| 30yr 4.5 | 7.6971 | 7.6303 | 6.7679 | 7.368 | 7.3781 | 7.3667 |
| 30yr 5.0 | 8.4399 | 8.36 | 7.4181 | 8.0762 | 8.2428 | 8.0549 |
| 30yr 5.5 | 9.7124 | 9.5343 | 8.4984 | 9.2532 | 11.2512 | 8.9677 |
| 30yr 6.0 | 16.4863 | 15.4697 | 14.2195 | 15.4075 | 25.3466 | 12.2985 |
| 30yr 6.5 &amp; 7.0 | 35.3017 | 33.872 | 32.352 | 33.8867 | 39.371 | 25.0213 |
| 15yr 1.5 | 7.6943 | 7.628 | 6.7657 | 7.3656 | 7.3656 | 7.3656 |
| 15yr 2.0 | 8.3938 | 8.3214 | 7.3807 | 8.0355 | 8.0355 | 8.0355 |
| 15yr 2.5 | 8.8601 | 8.7837 | 7.7908 | 8.4821 | 8.4821 | 8.4821 |
| 15yr 5.0 | 10.9935 | 10.8933 | 9.6643 | 10.5232 | 10.6491 | 10.507 |
| All 30yr |   |   |   | 9.4042 | 11.1453 | 8.5379 |
| All 15yr |   |   |   | 8.3474 | 8.3697 | 8.3446 |
| Total |   |   |   | 9.2323 | 10.697 | 8.5064 |

**Sheet: Valuation**

| Average life (years) and book yield (%, bond-equivalent) at 6/30/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Book yield = yield to carrying price on 6/30/2026 balances and WAM. March speeds = v4.2 at 3/31/2026 (index 5.94); July speeds = v4.3 at 7/10/2026 (index 6.35). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both sets run on the same 6/30 balances, so the change is speeds only. Speeds are life CPR. Published lines (6.5 and 7.0 combined). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Balance (\$) | Carrying price | March life CPR | March avg life | March book yield | July life CPR | July avg life | July book yield | Up 100 CPR | Up 100 avg life | Up 100 book yield | Down 100 CPR | Down 100 avg life | Down 100 book yield |
| 30yr 2.0 | 371266428 | 101.42 | 6.3 | 8.411 | 1.8011 | 6 | 8.5907 | 1.8051 | 5.6 | 8.8393 | 1.8103 | 6.8 | 8.1236 | 1.7945 |
| 30yr 2.5 | 328179904 | 102.18 | 6.5 | 8.4245 | 2.1922 | 6.2 | 8.6057 | 2.1982 | 5.8 | 8.8562 | 2.2061 | 7.1 | 8.0789 | 2.1801 |
| 30yr 3.0 | 163729485 | 101.87 | 6.8 | 8.481 | 2.7272 | 6.4 | 8.7302 | 2.7345 | 5.9 | 9.0573 | 2.7434 | 7.8 | 7.9026 | 2.7088 |
| 30yr 3.5 | 85965909 | 100.64 | 7 | 8.5128 | 3.3977 | 6.6 | 8.7652 | 3.4009 | 6 | 9.1651 | 3.4055 | 8.5 | 7.6574 | 3.3857 |
| 30yr 4.0 | 61816479 | 101.55 | 8 | 7.4058 | 3.73 | 7.7 | 7.5497 | 3.7349 | 6.9 | 7.9542 | 3.7478 | 10.1 | 6.5037 | 3.6947 |
| 30yr 4.5 | 78299750 | 99.72 | 7.9 | 8.245 | 4.5393 | 7.4 | 8.551 | 4.5394 | 6.4 | 9.2164 | 4.5396 | 11.2 | 6.5878 | 4.5387 |
| 30yr 5.0 | 151951480 | 99.31 | 9.3 | 7.6033 | 5.1162 | 8.6 | 7.989 | 5.1137 | 6.9 | 9.0593 | 5.1079 | 15.2 | 5.2534 | 5.1384 |
| 30yr 5.5 | 240753216 | 100.18 | 12.2 | 6.3895 | 5.4497 | 10.6 | 7.1001 | 5.4587 | 8 | 8.5506 | 5.4728 | 22.9 | 3.6164 | 5.3835 |
| 30yr 6.0 | 177390158 | 101.52 | 21.5 | 3.883 | 5.4761 | 18.9 | 4.4082 | 5.5341 | 11.2 | 6.9203 | 5.6944 | 33.5 | 2.4044 | 5.1836 |
| 30yr 6.5 &amp; 7.0 | 79163383 | 102.71 | 27 | 3.0736 | 5.4542 | 28.8 | 2.8634 | 5.3827 | 17 | 4.9044 | 5.8244 | 40.5 | 1.9202 | 4.878 |
| 15yr 1.5 | 97018631 | 100.96 | 7.6 | 3.9767 | 1.2314 | 7.4 | 4.0014 | 1.233 | 7 | 4.0514 | 1.2362 | 8.2 | 3.9037 | 1.2265 |
| 15yr 2.0 | 132054355 | 101.63 | 8.1 | 3.9088 | 1.5413 | 7.9 | 3.9329 | 1.544 | 7.4 | 3.9939 | 1.5507 | 8.9 | 3.8143 | 1.5304 |
| 15yr 2.5 | 51148548 | 101.21 | 8.6 | 4.0784 | 2.1553 | 8.4 | 4.105 | 2.1575 | 7.8 | 4.1864 | 2.164 | 9.9 | 3.9103 | 2.141 |
| 15yr 5.0 | 58824627 | 100.37 | 14.1 | 3.969 | 4.8464 | 14 | 3.9836 | 4.8471 | 9.8 | 4.668 | 4.8739 | 24.4 | 2.7861 | 4.771 |

**Sheet: Speed\_Grid**

| Premium cohorts: average life and book yield at a constant speed for life |   |   |   |   |
|---|---|---|---|---|
| Same balances, WAM and carrying price as the Valuation tab. |   |   |   |   |
| Line | Carrying price | CPR (%) | Avg life (yrs) | Book yield (%) |
| 30yr 6.0 | 101.52 | 5 | 11.1184 | 5.8088 |
| 30yr 6.0 | 101.52 | 10 | 7.5184 | 5.7177 |
| 30yr 6.0 | 101.52 | 15 | 5.4518 | 5.6176 |
| 30yr 6.0 | 101.52 | 20 | 4.1724 | 5.5098 |
| 30yr 6.0 | 101.52 | 25 | 3.3236 | 5.3951 |
| 30yr 6.0 | 101.52 | 30 | 2.7261 | 5.2733 |
| 30yr 6.0 | 101.52 | 35 | 2.2846 | 5.144 |
| 30yr 6.0 | 101.52 | 40 | 1.9452 | 5.0062 |
| 30yr 6.0 | 101.52 | 45 | 1.6759 | 4.8588 |
| 30yr 6.0 | 101.52 | 50 | 1.4564 | 4.7003 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 5 | 11.2783 | 6.2046 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 10 | 7.5968 | 6.056 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 15 | 5.4935 | 5.893 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 20 | 4.1965 | 5.718 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 25 | 3.3386 | 5.5318 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 30 | 2.7359 | 5.3342 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 35 | 2.2913 | 5.1245 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 40 | 1.95 | 4.9011 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 45 | 1.6794 | 4.6623 |
| 30yr 6.5 &amp; 7.0 | 102.71 | 50 | 1.459 | 4.4054 |

## Angela\_member\_questions.eml

[Open the file](inputs/Angela_member_questions.eml) · email, 2 KB

```
From: Angela Bergstrom <abergstrom@sciotocorporate.org>
To: Olivia Abebe <oabebe@sciotocorporate.org>
Cc: Kyle Jimenez <kjimenez@sciotocorporate.org>
Date: Mon, 13 Jul 2026 10:47:12 -0400
Subject: What members are asking about prepayments

Hi Olivia,

You asked what I'm hearing before the next Prepayment Quarterly. Three questions keep coming up on my calls. I've put them more or less the way people say them.

1. "My 2s and 2.5s finally started paying faster this spring. Is that money going to keep coming back sooner, or is this it?" Several CFOs have real liquidity plans riding on this one, and a couple have already penciled the spring pace into next year's cash forecast.

2. "I paid up for 6s and 6.5s and they're melting. How long does this go on, and what is it doing to my yield?" This is the one they're most worried about.

3. "Does it matter which 6.5s I own?" A broker has been telling people that pools with smaller loans hold up better, and they want to know whether our numbers show that. I know we can't tell them what to buy. I'd just like something I can point to.

People really do read this, by the way. Two CFOs told me they take the first page straight to their ALCO, so the more that page can stand on its own, the better.

Thanks so much, and thank Kyle for the speed grid!

Angela

Angela Bergstrom
VP, Member Investment Services
Scioto Corporate Credit Union | Columbus, Ohio
```

## Prepayment\_Quarterly\_1Q26.docx

[Open the file](inputs/Prepayment_Quarterly_1Q26.docx) · Word document, 130 KB

**SCIOTO CORPORATE CREDIT UNION \| INVESTMENT RESEARCH & ANALYTICS**

Prepayment Quarterly

First quarter 2026 \| Published April 23, 2026

#### At a glance

- **Low coupons slowed, as they do every winter.** Speeds on 30-year 2.0s through 3.5s fell to 4.8 CPR from 5.4. Essentially all of that is the winter calendar. Underlying turnover has hardly moved.

- **High coupons sped up.** The 6.0s rose to 20.3 CPR from 14.3, and the 6.5s and 7.0s to 38.1 from 34.9, as mortgage rates on our Member Lock Index slipped below 6%.

- **Our projections ran a little slow.** The book as a whole paid 8.8 CPR against a projection of 8.3. We were too low on 6.0s and above. Lower rates explain part of that, and we are looking into the rest.

- **Second quarter looks faster across the board.** With the index flat at 5.94%, we project 28.1 CPR for the 6.0s and 40.0 for the 6.5s and 7.0s. Low coupons should pick up with the spring.

#### Speeds this quarter

Credit unions on our bond accounting service held \$2.1 billion of fixed-rate agency MBS at March 31. Those securities prepaid at 8.8 CPR in the first quarter, up from 8.5 in the fourth. The total hides two opposite moves. Every 30-year coupon of 5.0 or below slowed, and so did all of the 15-year paper, while 30-year 5.5s and above got faster.

**Table 1. Quarterly speeds by coupon (CPR, %)**

|                   | **Balance 3/31 (\$ mil.)** | **1Q25** | **4Q25** | **1Q26** | **Change from 4Q25** | **Change from 1Q25** |
|-------------------|----------------------------|----------|----------|----------|----------------------|----------------------|
| 30-year 2.0       | 380                        | 4.6      | 5.4      | 4.6      | −0.8                 | 0.0                  |
| 30-year 2.5       | 336                        | 4.9      | 5.3      | 4.9      | −0.4                 | 0.0                  |
| 30-year 3.0       | 167                        | 5.0      | 5.4      | 4.9      | −0.5                 | −0.1                 |
| 30-year 3.5       | 88                         | 5.2      | 5.9      | 5.0      | −0.9                 | −0.2                 |
| 30-year 4.0       | 64                         | 6.2      | 7.0      | 6.2      | −0.8                 | 0.0                  |
| 30-year 4.5       | 80                         | 5.5      | 6.2      | 5.7      | −0.5                 | +0.2                 |
| 30-year 5.0       | 151                        | 6.0      | 6.6      | 6.3      | −0.3                 | +0.3                 |
| 30-year 5.5       | 240                        | 6.6      | 7.8      | 8.1      | +0.3                 | +1.5                 |
| 30-year 6.0       | 191                        | 7.4      | 14.3     | 20.3     | +6.0                 | +12.9                |
| 30-year 6.5 & 7.0 | 89                         | 13.1     | 34.9     | 38.1     | +3.2                 | +25.0                |
| 15-year 1.5       | 101                        | 5.5      | 6.3      | 5.8      | −0.5                 | +0.3                 |
| 15-year 2.0       | 138                        | 6.0      | 6.8      | 5.9      | −0.9                 | −0.1                 |
| 15-year 2.5       | 53                         | 6.4      | 7.2      | 6.1      | −1.1                 | −0.3                 |
| 15-year 5.0       | 57                         | 7.9      | 8.9      | 8.2      | −0.7                 | +0.3                 |
| **All 30-year**   | **1,786**                  | **6.0**  | **8.8**  | **9.3**  | **+0.5**             | **+3.3**             |
| **All 15-year**   | **349**                    | **6.2**  | **7.1**  | **6.3**  | **−0.8**             | **+0.1**             |
| **Total**         | **2,135**                  | **6.0**  | **8.5**  | **8.8**  | **+0.3**             | **+2.8**             |

*The 6.5s and 7.0s are shown together because fewer than five credit unions hold 7.0s.*

The 6.0s are the coupon to notice. A borrower in this group pays about 6.87% and did not have much reason to refinance until last fall. As the index went from 6.38% in September to 5.94% in March, the 6.0s went from 9.6 CPR to 26.4. Borrowers in the 6.5s and 7.0s had already been refinancing in volume since October, so their speeds rose by less.

**Figure 1. High coupons have pulled away from the rest of the book (monthly CPR)**

(picture: Line chart of monthly CPR for 30-year 2.0, 5.5, 6.0 and 6.5 and 7.0 coupons, April 2025 to March 2026)

#### How our projections did

Each quarter we lock a projection that holds mortgage rates flat, then compare it with what happened. We also re-run the model on the rates that actually came in. The gap between the locked projection and the re-run is what rates did. The gap between the re-run and the actual speed is what the model got wrong.

**Table 2. First-quarter projections against actual speeds (CPR, %)**

|                   | **Locked 12/31** | **Re-run on actual rates** | **Actual** | **Due to rates** | **Due to model** |
|-------------------|------------------|----------------------------|------------|------------------|------------------|
| 30-year 2.0       | 4.9              | 4.9                        | 4.6        | 0.0              | −0.3             |
| 30-year 2.5       | 5.2              | 5.2                        | 4.9        | 0.0              | −0.3             |
| 30-year 3.0       | 5.4              | 5.4                        | 4.9        | 0.0              | −0.5             |
| 30-year 5.0       | 6.5              | 6.6                        | 6.3        | +0.1             | −0.3             |
| 30-year 5.5       | 7.9              | 8.4                        | 8.1        | +0.5             | −0.3             |
| 30-year 6.0       | 16.1             | 18.8                       | 20.3       | +2.7             | +1.5             |
| 30-year 6.5 & 7.0 | 33.5             | 34.9                       | 38.1       | +1.4             | +3.2             |
| **All 30-year**   | **8.6**          | **9.1**                    | **9.3**    | **+0.5**         | **+0.2**         |
| **All 15-year**   | **6.7**          | **6.7**                    | **6.3**    | **0.0**          | **−0.4**         |
| **Total**         | **8.3**          | **8.7**                    | **8.8**    | **+0.4**         | **+0.1**         |

We had the 6.0s at 16.1 CPR and they paid 20.3. About two-thirds of that gap came from rates, which fell after we locked. The rest, and most of the gap on the 6.5s and 7.0s, is the model responding too little to the refinancing incentive. Our first look suggests the size of the loans has something to do with it, and we will come back to this once we have another quarter of data. On low coupons and 15-year paper we were slightly too fast.

#### Focus: how much of the winter slowdown is the calendar?

People move less in January than in June, so low-coupon MBS, which pay off mainly when a house is sold, slow down every winter. Our seasonal factors, estimated on 2016 to 2025 speeds, average 0.93 for October through December and 0.84 for January through March. A pool whose underlying turnover had not changed at all would therefore have slowed by about 10% from the fourth quarter to the first.

The 30-year 2.0s through 3.5s went from 5.4 CPR to 4.8, a drop of 11%. After seasonal adjustment both quarters come to 5.8. The calendar accounts for essentially all of the decline. The same arithmetic runs the other way in spring.

**Figure 2. Low-coupon speeds follow the calendar (30-year 2.0s to 3.5s combined)**

(picture: Bar chart of monthly actual CPR for low coupons with a line showing flat turnover times the seasonal factor)

#### What it means for average life and book yield

Table 3 shows average life and book yield at our March 31 long-run speeds, and what happens if mortgage rates move 100 basis points in either direction and stay there. Book yield is the yield on average carrying price.

**Table 3. Average life and book yield at March 31, 2026**

|                   | **Life CPR (%)** | **Avg life (yrs)** | **Book yield (%)** | **Avg life, rates +100** | **Yield, rates +100** | **Avg life, rates −100** | **Yield, rates −100** |
|-------------------|------------------|--------------------|--------------------|--------------------------|-----------------------|--------------------------|-----------------------|
| 30-year 2.0       | 6.3              | 8.5                | 1.80               | 8.7                      | 1.81                  | 8.0                      | 1.79                  |
| 30-year 2.5       | 6.5              | 8.5                | 2.19               | 8.8                      | 2.20                  | 7.9                      | 2.17                  |
| 30-year 3.0       | 6.8              | 8.5                | 2.73               | 8.9                      | 2.74                  | 7.6                      | 2.70                  |
| 30-year 5.0       | 9.3              | 7.6                | 5.12               | 8.8                      | 5.11                  | 4.8                      | 5.15                  |
| 30-year 5.5       | 12.2             | 6.4                | 5.45               | 8.2                      | 5.47                  | 3.7                      | 5.38                  |
| 30-year 6.0       | 21.5             | 3.9                | 5.47               | 6.3                      | 5.66                  | 2.6                      | 5.24                  |
| 30-year 6.5 & 7.0 | 27.0             | 3.1                | 5.44               | 5.1                      | 5.85                  | 2.2                      | 5.07                  |
| 15-year 2.0       | 8.1              | 4.0                | 1.54               | 4.1                      | 1.55                  | 3.9                      | 1.53                  |
| 15-year 5.0       | 14.1             | 4.0                | 4.85               | 4.7                      | 4.87                  | 2.8                      | 4.77                  |

Low coupons barely react. The 2.0s have an average life of 8.5 years in our base case and 8.0 if rates fall by a full point, because none of those borrowers would have a reason to refinance. The premium coupons are where speeds matter. If rates fell by a point, the 6.5s and 7.0s would shorten from 3.1 years to 2.2, and their book yield would go from 5.44% to 5.07% as the premium is written off faster.

#### Next quarter

These projections were locked on March 31, 2026, with the Member Lock Index flat at 5.94%. We will report against them in July.

**Table 4. Projected speeds, second quarter 2026 (CPR, %)**

|             | **1Q26 actual** | **2Q26 projected** |                   | **1Q26 actual** | **2Q26 projected** |
|-------------|-----------------|--------------------|-------------------|-----------------|--------------------|
| 30-year 2.0 | 4.6             | 6.6                | 30-year 6.0       | 20.3            | 28.1               |
| 30-year 2.5 | 4.9             | 6.9                | 30-year 6.5 & 7.0 | 38.1            | 40.0               |
| 30-year 3.0 | 4.9             | 7.2                | 15-year 1.5       | 5.8             | 7.9                |
| 30-year 3.5 | 5.0             | 7.4                | 15-year 2.0       | 5.9             | 8.6                |
| 30-year 4.0 | 6.2             | 8.9                | 15-year 2.5       | 6.1             | 9.1                |
| 30-year 4.5 | 5.7             | 7.9                | 15-year 5.0       | 8.2             | 11.5               |
| 30-year 5.0 | 6.3             | 8.9                | Total             | 8.8             | 11.7               |
| 30-year 5.5 | 8.1             | 12.4               |                   |                 |                    |

#### About the numbers

CPR is the annualized share of the balance that prepays, over and above scheduled principal. Quarterly speeds pool the three months: total prepaid principal over total balance net of scheduled principal, then annualized. A month is the month the borrower paid, so March speeds come from the April factors. The Member Lock Index is the average 30-year fixed rate on locks reported by 61 member credit unions. Data cover 57 credit unions. Projections use model v4.2.

##### Disclosure

Prepayment Quarterly is prepared by the Investment Research & Analytics desk of Scioto Corporate Credit Union for member credit unions and is provided for information only. It is not investment advice, and it is not a recommendation or an offer to buy, sell or hold any security.

Speeds are calculated from agency factor data for securities held on the Scioto Corporate bond accounting service. They may not match the speeds of any one credit union’s holdings or of the market as a whole. Projections depend on the model and interest rate assumptions stated in the text and will differ from actual results. Average life and book yield change as speeds change.

Each credit union is responsible for its own investment decisions and should consider its own policy, liquidity and interest rate risk position.

## RP-07\_Research\_Publication\_Standards.pdf

[Open the file](inputs/RP-07_Research_Publication_Standards.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
RP-07 Research Publication Standards
Page 1
SCIOTO CORPORATE CREDIT UNION
Research Publication Standards
RP-07  |  Revised March 3, 2025  |  Owner: Kavita Olson, Compliance  |  Applies to Prepayment Quarterly and all other
desk publications sent to members
1. Readers
1.1
Members’ CFOs and investment officers read these reports. Many run the portfolio alongside several
other jobs. Write for someone who knows what an MBS is and does not build models.
2. Layout of Prepayment Quarterly
2.1
Sections run in this order: At a glance, Speeds this quarter, How our projections did, Focus, What it
means for average life and book yield, Next quarter, About the numbers, Disclosure.
2.2
Four to six pages including the disclosure. The Focus changes every quarter.
2.3
House colors are navy (#1F3A5F) and teal (#2A8C82). Body type is Calibri. Number tables and
figures and refer to them in the text.
3. Numbers
3.1
CPR and average life to one decimal, yields to two decimals, balances to the nearest million dollars
(or tenth of a billion).
3.2
Speeds for a quarter or a combined line are pooled: total prepaid principal divided by total beginning
balance less scheduled principal, then annualized. Do not average CPRs.
3.3
Give changes in speed in points of CPR.
3.4
Every projection is shown with its lock date, rate assumption and model version.
3.5
When a projection was published, the next issue reports against it as published, whether or not it was
close.
4. Member confidentiality
4.1
Do not name a credit union or describe its holdings so that it could be recognized.
4.2
Do not publish a separate figure for any line held by fewer than five credit unions. Combine it with its
neighbor and say so.
5. Language
5.1
We describe what securities did and what our models project. We do not tell members to buy, sell,
hold or avoid anything, and we are not registered to do so.
5.2
Say how sure we are. Results that rest on a short history or a small number of pools are described
that way.
6. Disclosure
6.1
The following text closes every issue, word for word:
Prepayment Quarterly is prepared by the Investment Research & Analytics desk of Scioto Corporate
Credit Union for member credit unions and is provided for information only. It is not investment
advice, and it is not a recommendation or an offer to buy, sell or hold any security.
Speeds are calculated from agency factor data for securities held on the Scioto Corporate bond
accounting service. They may not match the speeds of any one credit union’s holdings or of the
market as a whole. Projections depend on the model and interest rate assumptions stated in the text

--- page 2 of 2 ---
RP-07 Research Publication Standards
Page 2
and will differ from actual results. Average life and book yield change as speeds change.
Each credit union is responsible for its own investment decisions and should consider its own policy,
liquidity and interest rate risk position.
7. Review
7.1
The Manager, Research & Analytics edits each issue. The Chief Investment Officer approves it.
Marketing makes the PDF and sends it.
```

## Run\_notes\_2Q26\_KJ.docx

[Open the file](inputs/Run_notes_2Q26_KJ.docx) · Word document, 37 KB

#### 2Q26 prepayment run: notes for whoever writes it up

Kyle Jimenez, July 13, 2026. Goes with 2Q26_prepay_results.xlsx, run PQ-2026Q2-03. This is the final run; 01 and 02 were before the July tape corrections.

##### Data

- 58 credit unions now, up from 57. The new one came on in June. Its pools are mostly 5.0s and 5.5s and they show up as June net purchases, so they start counting toward speeds in July.

- 7.0s still have only four holders. Combine them with the 6.5s on anything we publish, same as last time. The Monthly and Tracking tabs have them separately because the engine runs by cohort. The projection, valuation and speed grid tabs are already combined.

- 4.0s, May: 14.9 CPR is not refinancing. One pool had \$402,318 of delinquent loans bought out by the servicer, and the factor counts that as prepaid principal. I left it in the data because the holders did get the cash. To see the cohort without it, take the \$402,318 out of May prepaid.

- Seasonal factors are unchanged from last quarter. We re-estimate them in January.

- The 1Q26 figures in the workbook match the 1Q issue.

##### Tracking

- Locked and re-run are both v4.2, so they line up with what we published in April. Locked held the index at 5.94. It came in at 6.10, 6.26 and 6.33.

- The model uses the index with a lag (65% prior month, 35% the month before that), so April speeds were still driven by February and March rates.

##### Loan size follow-up

- In the 1Q issue we said we would come back to the high-coupon miss. I split the 157 pools in 30-year 6.0 to 7.0 by average loan size, then ran the pool-level miss on loan size, incentive and a coupon dummy. LoanSize and LoanSize_Reg tabs.

- I also tried adding WALA and the three largest servicers. Neither was significant, and the loan-size coefficient stayed between 2.4 and 2.8.

- Limits: it is six months of data, all with the index between 5.94 and 6.33. There are only seven pools under \$200k. State and credit score are not on our tape, so loan size could be standing in for some of that.

- v4.3 adds the loan-size term and lowers base turnover by about 6%. The v4.3 column is a back-cast on the same January to June data it was fitted to, so it is not an out-of-sample test. The real test is 3Q.

- Model review group (Edward Armstrong, chair) approved v4.3 on July 9. Everything dated 7/10 in the workbook is v4.3.

##### Projections and valuation

- 3Q projections hold the index flat at 6.35, the July 10 reading. The down 50 and up 50 cases move it on July 10 and leave it there.

- Valuation: both the March and the July speeds are run on June 30 balances, so the difference between them is only speeds. That means the March columns will be a tenth or so off Table 3 in the 1Q issue, which was on March 31 balances.

- The change from March to July speeds mixes two things: rates are about 40 bp higher, and the model changed. I have not split them.

- Speed_Grid is new. Angela asked for something a CFO could use to look up what a given speed does to yield on the premium coupons.
