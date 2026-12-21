# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## hearth\_market\_tracker.xlsx

[Open the file](output/hearth_market_tracker.xlsx) · Excel workbook, 48 KB

**Sheet: Notes**

| Hearth market tracker |   |
|---|---|
| Presumpscot Stove Company, Marketing. Kept by D. Gutierrez. Internal. |   |
| Summary | Type the shipment month in B3 and the fuel/weather month in B4 (first of the month). Everything else on the tab is formulas. |
| Ship\_US, Ship\_NE | HISC monthly report, units. NE = the six New England states. Status: P = preliminary, R = revised once, F = final. When HISC revises a month, overwrite the old figure and change the status. |
| Rolling12 | 12-month total as an index, 12 months to Dec 2023 = 100. Copy the formulas down one row a month. Chart source for Hearth Watch. |
| Fuel | Simple average of every weekly survey dated in the month, all ME, NH and VT rows together. MA is in the file but we don't use it. Gallon prices to the cent, pellets and cordwood to the dollar. |
|   | Cost of delivered heat, \$ per million Btu: oil 138,500 Btu/gal at 85%; kerosene 135,000 at 85%; propane 91,500 at 90%; pellets 16.5 MMBtu/ton at 80%; cordwood 20 MMBtu/cord at 72%. Factors are in row 2 of the tab. |
| DegreeDays | Heating degree days, base 65F, from Casco Weather Data monthly file. Season runs from July 1. |
| Clip\_Log | One row per story. If two papers run the same story, one row with both names. ID = year of publication and a running number. Used = month of the Hearth Watch issue it went in. Rows before July 2025 are in the old file. |
| Hearth Watch | Goes to the sales group, managers and the independent rep agencies, so percent changes and index numbers only. HISC unit counts stay inside the company. |
|   | Whole percents in the issue. Within half a percent either way is 'flat'. Mark preliminary months with (p). |
|   | Shipments run two months behind, fuel and weather one month. |
| Efficiency | Added January 2026. HISC Table 5, US units split at 75% HHV, the old federal credit line. HISC runs it through the March 2026 report. Column E should equal column D. Units, so internal only. |
| Maine\_Fuel | Added January 2026. Maine rows of the weekly survey, oil against pellets, same heat factors as the Fuel tab. For dealer questions. The three-state average in Fuel is still the one for the issue table. |
| Gas, Jun to Oct 2025 | HISC moved one direct-vent model from gas stoves to gas inserts in the November report. Both lines overwritten back to June, US and NE. Gas figures in the August to December 2025 issues are on the old basis. |

**Sheet: Summary**

| Summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Shipment month | 2025-11-01 |   |   |   |   |   |   |   |   |
| Fuel and weather month | 2025-12-01 |   |   |   |   |   |   |   |   |
| United States | Month | Year ago | % chg | YTD | YTD year ago | % chg | 12 mo | 12 mo year ago | % chg |
| Wood stoves | 10773 | 9695 | 0.1112 | 82949 | 76039 | 0.0909 | 90469 | 84255 | 0.0738 |
| Wood inserts | 4271 | 3907 | 0.0932 | 31263 | 29016 | 0.0774 | 34292 | 32196 | 0.0651 |
| Pellet appliances | 5157 | 4833 | 0.067 | 42870 | 38809 | 0.1046 | 46414 | 42697 | 0.0871 |
| Gas stoves | 3568 | 3789 | -0.0583 | 31597 | 32925 | -0.0403 | 34907 | 36427 | -0.0417 |
| Gas inserts | 9133 | 9089 | 0.0048 | 82290 | 81339 | 0.0117 | 90594 | 89559 | 0.0116 |
| Electric fireplaces | 63053 | 60758 | 0.0378 | 408880 | 389723 | 0.0492 | 452783 | 431366 | 0.0496 |
| New England | Month | Year ago | % chg | YTD | YTD year ago | % chg | 12 mo | 12 mo year ago | % chg |
| Wood stoves | 1939 | 1694 | 0.1446 | 14378 | 13101 | 0.0975 | 15699 | 14521 | 0.0811 |
| Wood inserts | 903 | 820 | 0.1012 | 6487 | 6003 | 0.0806 | 7107 | 6647 | 0.0692 |
| Pellet appliances | 1423 | 1443 | -0.0139 | 12707 | 11672 | 0.0887 | 13769 | 12822 | 0.0739 |
| Gas stoves | 514 | 549 | -0.0638 | 4472 | 4662 | -0.0408 | 4944 | 5151 | -0.0402 |
| Gas inserts | 822 | 818 | 0.0049 | 7146 | 7127 | 0.0027 | 7864 | 7871 | -0.0009 |
| Fuel (ME, NH, VT) | \$/unit | Month ago | Year ago | \$/MMBtu | Month ago | Year ago |   |   |   |
| Heating oil, gal | 3.43 | 3.6 | 3.45 | 29.1357 | 30.5797 | 29.3056 |   |   |   |
| Kerosene, gal | 4.18 | 4.31 | 4.19 | 36.427 | 37.5599 | 36.5142 |   |   |   |
| Propane, gal | 3.36 | 3.31 | 3.28 | 40.8015 | 40.1943 | 39.83 |   |   |   |
| Pellets, ton | 397 | 378 | 334 | 30.0758 | 28.6364 | 25.303 |   |   |   |
| Cordwood, cord | 387 | 383 | 370 | 26.875 | 26.5972 | 25.6944 |   |   |   |
| Degree days | Month | Normal | % of normal | Year ago | Season to date | Normal | % of normal | Season, year ago |   |
| Portland ME | 1188 | 1085 | 1.0949 | 1048 | 2661 | 2559 | 1.0399 | 2378 |   |
| Concord NH | 1251 | 1163 | 1.0757 | 1140 | 2906 | 2808 | 1.0349 | 2631 |   |
| Burlington VT | 1284 | 1172 | 1.0956 | 1136 | 2764 | 2676 | 1.0329 | 2502 |   |
| Albany NY | 1230 | 1112 | 1.1061 | 1078 | 2627 | 2510 | 1.0466 | 2341 |   |

**Sheet: Ship\_US**

| Month | Wood stoves | Wood inserts | Pellet appliances | Gas stoves | Gas inserts | Electric fireplaces | Status |
|---|---|---|---|---|---|---|---|
| 2023-01-01 | 5813 | 2216 | 2900 | 2883 | 7331 | 29115 | F |
| 2023-02-01 | 4327 | 1715 | 2137 | 2517 | 6059 | 25460 | F |
| 2023-03-01 | 4516 | 1618 | 2029 | 2367 | 5804 | 23115 | F |
| 2023-04-01 | 4446 | 1738 | 1999 | 2331 | 5535 | 22706 | F |
| 2023-05-01 | 5040 | 2005 | 2469 | 2539 | 6092 | 23474 | F |
| 2023-06-01 | 6586 | 2467 | 3333 | 2690 | 6809 | 25225 | F |
| 2023-07-01 | 7267 | 2932 | 4385 | 3026 | 7238 | 28148 | F |
| 2023-08-01 | 9257 | 3568 | 5539 | 3531 | 8362 | 35303 | F |
| 2023-09-01 | 10833 | 3988 | 6340 | 3839 | 9599 | 46282 | F |
| 2023-10-01 | 11783 | 4515 | 6434 | 4308 | 10623 | 55251 | F |
| 2023-11-01 | 10364 | 4133 | 5331 | 3985 | 9296 | 58015 | F |
| 2023-12-01 | 8216 | 3180 | 3888 | 3502 | 8220 | 41643 | F |
| 2024-01-01 | 5328 | 2060 | 2614 | 2800 | 7158 | 30967 | F |
| 2024-02-01 | 4174 | 1630 | 1926 | 2419 | 6106 | 27000 | F |
| 2024-03-01 | 4258 | 1507 | 1868 | 2377 | 5667 | 24325 | F |
| 2024-04-01 | 4179 | 1636 | 1832 | 2299 | 5336 | 23718 | F |
| 2024-05-01 | 4701 | 1878 | 2207 | 2458 | 6041 | 24450 | F |
| 2024-06-01 | 6238 | 2318 | 3025 | 2615 | 6724 | 27002 | F |
| 2024-07-01 | 6984 | 2747 | 3949 | 2915 | 7097 | 29099 | F |
| 2024-08-01 | 8724 | 3357 | 5116 | 3370 | 8325 | 36879 | F |
| 2024-09-01 | 10390 | 3750 | 5713 | 3731 | 9468 | 48689 | F |
| 2024-10-01 | 11368 | 4226 | 5726 | 4152 | 10328 | 56836 | F |
| 2024-11-01 | 9695 | 3907 | 4833 | 3789 | 9089 | 60758 | F |
| 2024-12-01 | 7520 | 3029 | 3544 | 3310 | 8304 | 43903 | F |
| 2025-01-01 | 5028 | 1909 | 2380 | 2702 | 7039 | 32175 | F |
| 2025-02-01 | 3988 | 1563 | 1770 | 2322 | 6109 | 28575 | F |
| 2025-03-01 | 4095 | 1433 | 1756 | 2323 | 5593 | 25517 | F |
| 2025-04-01 | 4100 | 1588 | 1759 | 2228 | 5382 | 24485 | F |
| 2025-05-01 | 4676 | 1892 | 2146 | 2441 | 6050 | 25806 | F |
| 2025-06-01 | 6305 | 2345 | 3034 | 2506 | 6849 | 28916 | F |
| 2025-07-01 | 7409 | 2892 | 4218 | 2771 | 7250 | 30624 | F |
| 2025-08-01 | 9953 | 3770 | 6032 | 3219 | 8593 | 38400 | F |
| 2025-09-01 | 12596 | 4479 | 7331 | 3529 | 9647 | 51959 | F |
| 2025-10-01 | 14026 | 5121 | 7287 | 3988 | 10645 | 59370 | R |
| 2025-11-01 | 10773 | 4271 | 5157 | 3568 | 9133 | 63053 | P |

**Sheet: Ship\_NE**

| Month | Wood stoves | Wood inserts | Pellet appliances | Gas stoves | Gas inserts | Status |
|---|---|---|---|---|---|---|
| 2023-01-01 | 1029 | 458 | 874 | 406 | 639 | F |
| 2023-02-01 | 733 | 364 | 633 | 358 | 556 | F |
| 2023-03-01 | 763 | 329 | 607 | 328 | 521 | F |
| 2023-04-01 | 760 | 357 | 596 | 330 | 495 | F |
| 2023-05-01 | 864 | 404 | 736 | 363 | 521 | F |
| 2023-06-01 | 1126 | 493 | 997 | 378 | 593 | F |
| 2023-07-01 | 1229 | 596 | 1319 | 446 | 647 | F |
| 2023-08-01 | 1572 | 766 | 1647 | 490 | 723 | F |
| 2023-09-01 | 1927 | 837 | 1855 | 563 | 841 | F |
| 2023-10-01 | 1967 | 905 | 1870 | 637 | 951 | F |
| 2023-11-01 | 1788 | 845 | 1528 | 560 | 823 | F |
| 2023-12-01 | 1420 | 644 | 1150 | 489 | 744 | F |
| 2024-01-01 | 903 | 427 | 768 | 390 | 624 | F |
| 2024-02-01 | 718 | 336 | 566 | 334 | 534 | F |
| 2024-03-01 | 751 | 308 | 557 | 345 | 496 | F |
| 2024-04-01 | 729 | 344 | 560 | 320 | 471 | F |
| 2024-05-01 | 822 | 371 | 669 | 355 | 517 | F |
| 2024-06-01 | 1133 | 481 | 922 | 376 | 590 | F |
| 2024-07-01 | 1225 | 562 | 1201 | 413 | 597 | F |
| 2024-08-01 | 1438 | 691 | 1539 | 485 | 720 | F |
| 2024-09-01 | 1763 | 782 | 1753 | 522 | 840 | F |
| 2024-10-01 | 1925 | 881 | 1694 | 573 | 920 | F |
| 2024-11-01 | 1694 | 820 | 1443 | 549 | 818 | F |
| 2024-12-01 | 1321 | 620 | 1062 | 472 | 718 | F |
| 2025-01-01 | 852 | 396 | 704 | 375 | 605 | F |
| 2025-02-01 | 683 | 326 | 528 | 320 | 528 | F |
| 2025-03-01 | 719 | 294 | 530 | 339 | 487 | F |
| 2025-04-01 | 713 | 333 | 541 | 312 | 472 | F |
| 2025-05-01 | 814 | 373 | 653 | 349 | 516 | F |
| 2025-06-01 | 1141 | 488 | 939 | 361 | 595 | F |
| 2025-07-01 | 1300 | 591 | 1294 | 389 | 604 | F |
| 2025-08-01 | 1640 | 777 | 1820 | 467 | 733 | F |
| 2025-09-01 | 2159 | 926 | 2189 | 497 | 852 | F |
| 2025-10-01 | 2418 | 1080 | 2086 | 549 | 932 | R |
| 2025-11-01 | 1939 | 903 | 1423 | 514 | 822 | P |

**Sheet: Rolling12**

| 12 months to | US Wood stoves | US Wood inserts | US Pellet appliances | US Gas stoves | US Gas inserts | US Electric fireplaces | NE Wood stoves | NE Wood inserts | NE Pellet appliances | NE Gas stoves | NE Gas inserts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-12-01 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 2024-01-01 | 99.4517 | 99.5422 | 99.3887 | 99.7788 | 99.8098 | 100.448 | 99.1699 | 99.557 | 99.2326 | 99.7008 | 99.8138 |
| 2024-02-01 | 99.2787 | 99.2927 | 98.9377 | 99.5176 | 99.8615 | 100.82 | 99.071 | 99.1569 | 98.7475 | 99.2521 | 99.5406 |
| 2024-03-01 | 98.987 | 98.967 | 98.5935 | 99.5442 | 99.7109 | 101.112 | 98.992 | 98.8568 | 98.3855 | 99.5699 | 99.2302 |
| 2024-04-01 | 98.6851 | 98.6676 | 98.2366 | 99.4589 | 99.4921 | 101.357 | 98.7877 | 98.671 | 98.1248 | 99.3829 | 98.9322 |
| 2024-05-01 | 98.3018 | 98.2949 | 97.6766 | 99.243 | 99.4361 | 101.593 | 98.511 | 98.1995 | 97.6397 | 99.2334 | 98.8825 |
| 2024-06-01 | 97.9084 | 97.8577 | 97.0182 | 99.0431 | 99.3426 | 102.022 | 98.5571 | 98.028 | 97.0967 | 99.196 | 98.8453 |
| 2024-07-01 | 97.5884 | 97.3147 | 96.0863 | 98.7473 | 99.1876 | 102.252 | 98.5308 | 97.5422 | 96.2424 | 98.5789 | 98.2245 |
| 2024-08-01 | 96.9858 | 96.6955 | 95.1821 | 98.3181 | 99.147 | 102.633 | 97.6479 | 96.4704 | 95.4605 | 98.4854 | 98.1872 |
| 2024-09-01 | 96.4849 | 95.9971 | 93.8419 | 98.0303 | 99.0029 | 103.215 | 96.5674 | 95.6845 | 94.722 | 97.7188 | 98.1748 |
| 2024-10-01 | 96.0157 | 95.1489 | 92.3286 | 97.6145 | 98.6787 | 103.598 | 96.2907 | 95.3415 | 93.4477 | 96.5221 | 97.7899 |
| 2024-11-01 | 95.2594 | 94.4857 | 91.2641 | 97.0921 | 98.4511 | 104.261 | 95.6714 | 94.9843 | 92.8323 | 96.3164 | 97.7278 |
| 2024-12-01 | 94.4725 | 94.0426 | 90.5288 | 96.5803 | 98.5434 | 104.807 | 95.0191 | 94.6413 | 92.1952 | 95.9985 | 97.405 |
| 2025-01-01 | 94.1333 | 93.5994 | 90.0286 | 96.3191 | 98.4126 | 105.099 | 94.6831 | 94.1983 | 91.7318 | 95.718 | 97.1691 |
| 2025-02-01 | 93.923 | 93.4028 | 89.6952 | 96.0606 | 98.4159 | 105.48 | 94.4525 | 94.0554 | 91.4567 | 95.4562 | 97.0946 |
| 2025-03-01 | 93.7387 | 93.1856 | 89.4558 | 95.9166 | 98.3346 | 105.768 | 94.2417 | 93.8554 | 91.2612 | 95.3441 | 96.9829 |
| 2025-04-01 | 93.6494 | 93.0448 | 89.2998 | 95.7274 | 98.3851 | 105.953 | 94.1362 | 93.6982 | 91.1237 | 95.1945 | 96.9953 |
| 2025-05-01 | 93.6211 | 93.0858 | 89.1694 | 95.6821 | 98.395 | 106.281 | 94.0835 | 93.7268 | 91.0078 | 95.0823 | 96.9829 |
| 2025-06-01 | 93.6969 | 93.1651 | 89.1886 | 95.3915 | 98.5325 | 106.744 | 94.1362 | 93.8268 | 91.1309 | 94.8018 | 97.0449 |
| 2025-07-01 | 94.1774 | 93.5906 | 89.7636 | 95.0077 | 98.7006 | 107.112 | 94.6304 | 94.2412 | 91.8042 | 94.353 | 97.1319 |
| 2025-08-01 | 95.5669 | 94.8026 | 91.7215 | 94.6053 | 98.9953 | 107.48 | 95.9613 | 95.4701 | 93.8387 | 94.0165 | 97.2933 |
| 2025-09-01 | 98.061 | 96.942 | 95.18 | 94.0668 | 99.192 | 108.27 | 98.5703 | 97.5279 | 96.9954 | 93.549 | 97.4423 |
| 2025-10-01 | 101.066 | 99.5686 | 98.5166 | 93.6297 | 99.5405 | 108.883 | 101.818 | 100.371 | 99.8335 | 93.1002 | 97.5913 |
| 2025-11-01 | 102.285 | 100.637 | 99.2091 | 93.0407 | 99.5889 | 109.437 | 103.433 | 101.558 | 99.6887 | 92.4458 | 97.6409 |

(1 chart on this sheet)

**Sheet: Fuel**

| Month | Heating oil \$/gal | Kerosene \$/gal | Propane \$/gal | Pellets \$/ton | Cordwood \$/cord | Oil \$/MMBtu | Kerosene \$/MMBtu | Propane \$/MMBtu | Pellets \$/MMBtu | Cordwood \$/MMBtu |
|---|---|---|---|---|---|---|---|---|---|---|
| Useful MMBtu per unit | 0.1177 | 0.1148 | 0.0824 | 13.2 | 14.4 |   |   |   |   |   |
| 2023-01-01 | 4.48 | 5.32 | 3.6 | 382 | 371 | 38.0548 | 46.3617 | 43.7158 | 28.9394 | 25.7639 |
| 2023-02-01 | 4.26 | 5.12 | 3.56 | 379 | 370 | 36.186 | 44.6187 | 43.2301 | 28.7121 | 25.6944 |
| 2023-03-01 | 4.07 | 4.94 | 3.52 | 375 | 368 | 34.5721 | 43.0501 | 42.7444 | 28.4091 | 25.5556 |
| 2023-04-01 | 3.92 | 4.78 | 3.45 | 368 | 366 | 33.2979 | 41.6558 | 41.8944 | 27.8788 | 25.4167 |
| 2023-05-01 | 3.74 | 4.6 | 3.38 | 361 | 363 | 31.769 | 40.0871 | 41.0443 | 27.3485 | 25.2083 |
| 2023-06-01 | 3.63 | 4.46 | 3.32 | 352 | 361 | 30.8346 | 38.8671 | 40.3157 | 26.6667 | 25.0694 |
| 2023-07-01 | 3.77 | 4.57 | 3.3 | 351 | 363 | 32.0238 | 39.8257 | 40.0729 | 26.5909 | 25.2083 |
| 2023-08-01 | 3.95 | 4.72 | 3.29 | 350 | 364 | 33.5528 | 41.1329 | 39.9514 | 26.5152 | 25.2778 |
| 2023-09-01 | 4.1 | 4.83 | 3.28 | 350 | 365 | 34.8269 | 42.0915 | 39.83 | 26.5152 | 25.3472 |
| 2023-10-01 | 4.05 | 4.81 | 3.3 | 349 | 367 | 34.4022 | 41.9172 | 40.0729 | 26.4394 | 25.4861 |
| 2023-11-01 | 3.98 | 4.77 | 3.32 | 346 | 369 | 33.8076 | 41.5686 | 40.3157 | 26.2121 | 25.625 |
| 2023-12-01 | 3.92 | 4.75 | 3.34 | 346 | 370 | 33.2979 | 41.3943 | 40.5586 | 26.2121 | 25.6944 |
| 2024-01-01 | 3.9 | 4.71 | 3.35 | 343 | 369 | 33.1281 | 41.0458 | 40.68 | 25.9848 | 25.625 |
| 2024-02-01 | 3.88 | 4.68 | 3.35 | 342 | 370 | 32.9582 | 40.7843 | 40.68 | 25.9091 | 25.6944 |
| 2024-03-01 | 3.85 | 4.65 | 3.36 | 339 | 369 | 32.7033 | 40.5229 | 40.8015 | 25.6818 | 25.625 |
| 2024-04-01 | 3.78 | 4.58 | 3.33 | 335 | 366 | 32.1087 | 39.9129 | 40.4372 | 25.3788 | 25.4167 |
| 2024-05-01 | 3.7 | 4.5 | 3.3 | 331 | 365 | 31.4292 | 39.2157 | 40.0729 | 25.0758 | 25.3472 |
| 2024-06-01 | 3.63 | 4.44 | 3.27 | 328 | 362 | 30.8346 | 38.6928 | 39.7086 | 24.8485 | 25.1389 |
| 2024-07-01 | 3.54 | 4.34 | 3.25 | 329 | 363 | 30.0701 | 37.8214 | 39.4657 | 24.9242 | 25.2083 |
| 2024-08-01 | 3.44 | 4.24 | 3.24 | 329 | 364 | 29.2206 | 36.9499 | 39.3443 | 24.9242 | 25.2778 |
| 2024-09-01 | 3.36 | 4.15 | 3.22 | 329 | 365 | 28.5411 | 36.1656 | 39.1014 | 24.9242 | 25.3472 |
| 2024-10-01 | 3.37 | 4.15 | 3.24 | 331 | 366 | 28.626 | 36.1656 | 39.3443 | 25.0758 | 25.4167 |
| 2024-11-01 | 3.4 | 4.17 | 3.26 | 332 | 369 | 28.8809 | 36.3399 | 39.5871 | 25.1515 | 25.625 |
| 2024-12-01 | 3.45 | 4.19 | 3.28 | 334 | 370 | 29.3056 | 36.5142 | 39.83 | 25.303 | 25.6944 |
| 2025-01-01 | 3.66 | 4.39 | 3.35 | 337 | 371 | 31.0894 | 38.2571 | 40.68 | 25.5303 | 25.7639 |
| 2025-02-01 | 3.71 | 4.44 | 3.37 | 337 | 373 | 31.5141 | 38.6928 | 40.9229 | 25.5303 | 25.9028 |
| 2025-03-01 | 3.58 | 4.33 | 3.36 | 334 | 371 | 30.4099 | 37.7342 | 40.8015 | 25.303 | 25.7639 |
| 2025-04-01 | 3.47 | 4.22 | 3.34 | 333 | 371 | 29.4755 | 36.7756 | 40.5586 | 25.2273 | 25.7639 |
| 2025-05-01 | 3.43 | 4.18 | 3.32 | 335 | 372 | 29.1357 | 36.427 | 40.3157 | 25.3788 | 25.8333 |
| 2025-06-01 | 3.39 | 4.14 | 3.29 | 338 | 372 | 28.7959 | 36.0784 | 39.9514 | 25.6061 | 25.8333 |
| 2025-07-01 | 3.38 | 4.11 | 3.27 | 342 | 372 | 28.711 | 35.817 | 39.7086 | 25.9091 | 25.8333 |
| 2025-08-01 | 3.41 | 4.12 | 3.26 | 348 | 373 | 28.9658 | 35.9041 | 39.5871 | 26.3636 | 25.9028 |
| 2025-09-01 | 3.44 | 4.15 | 3.26 | 356 | 376 | 29.2206 | 36.1656 | 39.5871 | 26.9697 | 26.1111 |
| 2025-10-01 | 3.51 | 4.22 | 3.28 | 367 | 379 | 29.8152 | 36.7756 | 39.83 | 27.803 | 26.3194 |
| 2025-11-01 | 3.6 | 4.31 | 3.31 | 378 | 383 | 30.5797 | 37.5599 | 40.1943 | 28.6364 | 26.5972 |
| 2025-12-01 | 3.43 | 4.18 | 3.36 | 397 | 387 | 29.1357 | 36.427 | 40.8015 | 30.0758 | 26.875 |

**Sheet: DegreeDays**

| Month | Portland ME | Portland ME normal | Concord NH | Concord NH normal | Burlington VT | Burlington VT normal | Albany NY | Albany NY normal |
|---|---|---|---|---|---|---|---|---|
| 2024-01-01 | 1148 | 1270 | 1217 | 1362 | 1322 | 1418 | 1195 | 1298 |
| 2024-02-01 | 946 | 1112 | 1034 | 1184 | 1092 | 1255 | 992 | 1136 |
| 2024-03-01 | 821 | 958 | 860 | 1003 | 900 | 1064 | 817 | 951 |
| 2024-04-01 | 584 | 618 | 573 | 597 | 568 | 604 | 506 | 538 |
| 2024-05-01 | 270 | 331 | 225 | 286 | 190 | 241 | 169 | 207 |
| 2024-06-01 | 78 | 104 | 62 | 82 | 42 | 58 | 36 | 49 |
| 2024-07-01 | 12 | 18 | 15 | 22 | 9 | 12 | 6 | 9 |
| 2024-08-01 | 27 | 27 | 41 | 41 | 28 | 28 | 19 | 19 |
| 2024-09-01 | 147 | 168 | 170 | 198 | 133 | 151 | 115 | 131 |
| 2024-10-01 | 442 | 478 | 503 | 538 | 451 | 489 | 430 | 458 |
| 2024-11-01 | 702 | 783 | 762 | 846 | 745 | 824 | 693 | 781 |
| 2024-12-01 | 1048 | 1085 | 1140 | 1163 | 1136 | 1172 | 1078 | 1112 |
| 2025-01-01 | 1284 | 1270 | 1403 | 1362 | 1467 | 1418 | 1334 | 1298 |
| 2025-02-01 | 1158 | 1112 | 1214 | 1184 | 1313 | 1255 | 1167 | 1136 |
| 2025-03-01 | 888 | 958 | 928 | 1003 | 976 | 1064 | 871 | 951 |
| 2025-04-01 | 599 | 618 | 579 | 597 | 588 | 604 | 528 | 538 |
| 2025-05-01 | 350 | 331 | 298 | 286 | 256 | 241 | 222 | 207 |
| 2025-06-01 | 99 | 104 | 79 | 82 | 55 | 58 | 46 | 49 |
| 2025-07-01 | 14 | 18 | 16 | 22 | 9 | 12 | 7 | 9 |
| 2025-08-01 | 28 | 27 | 43 | 41 | 30 | 28 | 20 | 19 |
| 2025-09-01 | 146 | 168 | 176 | 198 | 131 | 151 | 117 | 131 |
| 2025-10-01 | 448 | 478 | 517 | 538 | 458 | 489 | 446 | 458 |
| 2025-11-01 | 837 | 783 | 903 | 846 | 852 | 824 | 807 | 781 |
| 2025-12-01 | 1188 | 1085 | 1251 | 1163 | 1284 | 1172 | 1230 | 1112 |

**Sheet: Clip\_Log**

| ID | Date | Publication | Headline | Topic | Takeaway | Relevance (H/M/L) | Used |
|---|---|---|---|---|---|---|---|
| 25-058 | 2025-07-07 | The Hearth Dealer | Federal stove credit ends December 31 under new tax law | Tax credit | 30% biomass stove credit (75% HHV and up) stops for anything installed after 12/31/25. Was due to run through 2032. | H | Jul |
| 25-059 | 2025-07-10 | Fireside Trade Journal | What the end of the biomass credit means for fall orders | Tax credit | Editors expect orders to come forward into Aug-Oct. | H | Jul |
| 25-060 | 2025-07-14 | Biomass Fuel Weekly | Summer pellet stocks lean after long March | Fuel | Dealers started the fill season about 15% below normal stock. | M | Jul |
| 25-061 | 2025-07-18 | Fabrication Purchasing Report | Plate and sheet quotes hold after June increase | Materials &amp; cost | Mills quoting 30 days firm, no longer 60. Sent to Denise. | M |   |
| 25-062 | 2025-07-24 | Remodeling Northeast | Kitchen work slows, exterior steady | Housing &amp; remodeling | Regional contractors report smaller jobs. | L |   |
| 25-063 | 2025-07-29 | The Hearth Dealer | Ridgeline adds three-year glass warranty on wood line | Competitor | Matches ours on inserts, not on stoves. | M | Aug |
| 25-064 | 2025-08-05 | Northeast Oil &amp; Propane Marketer | Heating oil pre-buy offers open near \$3.40 | Fuel | Cap programs a few cents above last summer. | M | Aug |
| 25-065 | 2025-08-11 | The Hearth Dealer | Dealers push "install by New Year's" message | Tax credit | Promo calendars built round the deadline. Several dealers already booking October. | H | Aug |
| 25-066 | 2025-08-14 | Fireside Trade Journal | Dealer Q&amp;A: which models qualify? | Tax credit | Confusion over HHV and LHV on spec sheets. Passed to Oscar. | M | Aug |
| 25-067 | 2025-08-21 | Biomass Fuel Weekly | Two Maine sawmills trim shifts | Fuel | Less sawdust for pellet mills going into fall. | M | Aug |
| 25-068 | 2025-08-27 | Northeast Oil &amp; Propane Marketer | Propane marketers bundle fireplace service plans | Dealer channel | Three marketers now sell hearth service with fuel contracts. | L |   |
| 25-069 | 2025-09-03 | The Hearth Dealer | Lead times stretch to eight weeks on popular inserts | Dealer channel | Industry average. Ours were at six. | H | Sep |
| 25-070 | 2025-09-09 | Fireside Trade Journal | Q2 Dealer Pulse: traffic up 20% since July | Dealer channel | Floor traffic, not sales. Wood and pellet only. | M | Sep |
| 25-071 | 2025-09-12 | Fabrication Purchasing Report | Ceramic glass supplier sets October increase | Materials &amp; cost | 5% on panels over 2 sq ft. | M | Sep |
| 25-072 | 2025-09-18 | Biomass Fuel Weekly | Pellet prices pass \$350 a ton in northern New England | Fuel | First time since 2023. Matches our survey average. | H | Sep |
| 25-073 | 2025-09-22 | Remodeling Northeast | Electric fireplaces win in condo conversions | Consumer | No venting, no permit in most towns. Boston and Portland projects cited. | M |   |
| 25-074 | 2025-09-29 | The Hearth Dealer | Kettle River recalls 2,100 hopper lids | Competitor | Tamarack's pellet brand. Hinge fault, free repair. | M | Oct |
| 25-075 | 2025-10-02 | Fireside Trade Journal | Installer shortage is this fall's bottleneck | Dealer channel | Dealers turning work away for lack of certified crews. | H | Oct |
| 25-076 | 2025-10-08 | The Hearth Dealer | August shipments up by double digits | Industry statistics | HISC August figures. Wood and pellet only, gas flat. | H | Oct |
| 25-077 | 2025-10-14 | Northeast Oil &amp; Propane Marketer | Warm start to October delays first fills | Fuel | Dealers behind on deliveries by about a week. | L |   |
| 25-078 | 2025-10-16 | Biomass Fuel Weekly | Buyers told to take full-season tonnage now | Fuel | Some retailers limiting to three tons a household. | H | Oct |
| 25-079 | 2025-10-21 | Fireside Trade Journal | Ridgeline opens second shift | Competitor | Temporary, through December. | M | Nov |
| 25-080 | 2025-10-24 | Fabrication Purchasing Report | Foundry surcharges back for Q4 | Materials &amp; cost | Gray iron castings, 2 to 3%. | M |   |
| 25-081 | 2025-10-30 | Remodeling Northeast | Towns speed up chimney permits | Regulation | Six southern Maine and NH towns doing same-week stove permits. | L |   |
| 25-082 | 2025-11-05 | The Hearth Dealer | Deposits taken for December installs hit a record | Tax credit | Dealers warn customers that purchase date does not count. | H | Nov |
| 25-083 | 2025-11-06 | Biomass Fuel Weekly | Pellet mills run flat out, stocks keep falling | Fuel | Regional mills at 96% of capacity in October. | H | Nov |
| 25-084 | 2025-11-12 | Fireside Trade Journal | September shipments: the rush is real | Industry statistics | HISC September. Pellet up 29%, wood stoves up 22%. | H | Nov |
| 25-085 | 2025-11-13 | Northeast Oil &amp; Propane Marketer | Refinery work lifts distillate in November | Fuel | Short-lived, according to wholesalers. | M | Dec |
| 25-086 | 2025-11-19 | The Hearth Dealer | Who buys stoves after January 1? | Tax credit | Opinion piece. Expects a slow first half and more change-out business. | H | Dec |
| 25-087 | 2025-11-20 | Fabrication Purchasing Report | Steel buyers see first-quarter increases | Materials &amp; cost | Plate and sheet, effective January or February. | M |   |
| 25-088 | 2025-11-25 | Remodeling Northeast | Heat pump rebates keep remodelers busy | Housing &amp; remodeling | Contractors asked about backup heat on most jobs. | M | Dec |
| 25-089 | 2025-12-02 | Biomass Fuel Weekly | Retail pellets near \$380 as cold arrives | Fuel | Northern New England retail. No relief expected before February. | H | Dec |
| 25-090 | 2025-12-04 | Fireside Trade Journal | Ridgeline to hold 2026 stove prices through March | Competitor | Covers early-buy orders placed by 3/31. | H | Dec |
| 25-091 | 2025-12-09 | The Hearth Dealer | Show calendar: what's on for spring | Events | Northeast Hearth Expo dates to be confirmed in January. | L |   |
| 25-092 | 2025-12-11 | The Hearth Dealer | October shipments confirm the deadline rush | Industry statistics | HISC October, first figures: pellet up 31%, wood stoves 25%. Since revised to 27% and 23%. | M |   |
| 25-093 | 2025-12-15 | Biomass Fuel Weekly | Mill outage tightens an already short pellet market | Fuel | Fire on 12/3 shut Stillwater Ridge (Maine, about 85,000 tons a year). Retailers on allocation. Dates updated in 26-002. | M |   |
| 25-094 | 2025-12-18 | Fireside Trade Journal | Installers are full through New Year's, and some buyers will miss the credit | Tax credit | 46 of 64 dealers had no slots before 1/1. Several cut stock orders from mid-November. 21 hold 5+ deposits that will miss the date. | H | Jan |
| 25-095 | 2025-12-22 | Fabrication Purchasing Report | Steel and glass: what fabricators should budget for the first quarter | Materials &amp; cost | Plate and sheet up 4 to 6%, ceramic glass 3%, from 2/1. Most service centers honor current plate prices if confirmed before 1/23. | H | Jan |
| 25-096 | 2025-12-29 | Remodeling Northeast | Heat pump owners still want a stove | Consumer | 41% of New England heat pump owners have a usable stove or insert. 17% of the rest likely to add one within two years. | M | Jan |
| 26-001 | 2026-01-01 | Northeast Oil &amp; Propane Marketer | Retail heating oil gives back November's gain | Fuel | January issue, no day given. Full-service oil a little over \$3.30. Dealers are telling customers the gap with pellets has closed. | M |   |
| 26-002 | 2026-01-05 | Biomass Fuel Weekly | Pellet allocation extended through February | Fuel | Stillwater Ridge restart moved to week of 2/16. Retail to hold near \$400 until March. About 9,000 tons coming from Quebec. | H | Jan |
| 26-003 | 2026-01-06 | Fireside Trade Journal; The Hearth Dealer | Tamarack Hearth to leave the pellet business | Competitor | Kettle River ends: final orders 4/15, last stoves 6/30. About 140 dealers in New England and NY. Parts for seven years. The Hearth Dealer ran it 1/7. | H | Jan |
| 26-004 | 2026-01-08 | The Hearth Dealer | Dealer Pulse: a strong fourth quarter, a cautious spring | Dealer channel | 45% plan a smaller wood and pellet early-buy, 15% larger. 38% have above-normal stock. Want terms before discount. Unweighted. | H | Jan |
| 26-005 | 2026-01-08 | Fireside Trade Journal | Change-out vouchers return to northern New England | Regulation | \$2.4 million for ME, NH, VT from 3/2. \$1,500 a stove, \$3,000 under income limit. Dealers must register, from 1/26. | H | Jan |
| 26-006 | 2026-01-09 | Remodeling Northeast | Remodelers expect a flat first half | Housing &amp; remodeling | 31% of 240 New England firms expect growth, 28% a decline. Electric units still gaining in apartments and condos. | L |   |
| 26-007 | 2026-01-09 | The Hearth Dealer | Northeast Hearth Expo set for March 19 to 21 in Springfield | Events | \$45 a person until 2/6, then \$70. Half-day installer certification session on the Thursday. | M | Jan |

**Sheet: Efficiency**

| Month | 75% HHV and above | Below 75% HHV | All wood and pellet | Same month in Ship\_US | 75% and above, % chg | Below 75%, % chg | All, % chg | Status | July to November | 2025 | 2024 | % chg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2024-07-01 | 6183 | 7497 | 13680 | 13680 |   |   |   | F | 75% and above | 58264 | 41890 | 0.3909 |
| 2024-08-01 | 7876 | 9321 | 17197 | 17197 |   |   |   | F | Below 75% | 47051 | 48595 | -0.0318 |
| 2024-09-01 | 9192 | 10661 | 19853 | 19853 |   |   |   | F | All wood and pellet | 105315 | 90485 | 0.1639 |
| 2024-10-01 | 9956 | 11364 | 21320 | 21320 |   |   |   | F |   |   |   |   |
| 2024-11-01 | 8683 | 9752 | 18435 | 18435 |   |   |   | F | January to June (Ship\_US) |   |   |   |
| 2025-07-01 | 7172 | 7347 | 14519 | 14519 | 0.16 | -0.02 | 0.0613 | F | All wood and pellet | 51767 | 53379 | -0.0302 |
| 2025-08-01 | 10676 | 9079 | 19755 | 19755 | 0.3555 | -0.026 | 0.1487 | F |   |   |   |   |
| 2025-09-01 | 14107 | 10299 | 24406 | 24406 | 0.5347 | -0.034 | 0.2293 | F |   |   |   |   |
| 2025-10-01 | 15411 | 11023 | 26434 | 26434 | 0.5479 | -0.03 | 0.2399 | R |   |   |   |   |
| 2025-11-01 | 10898 | 9303 | 20201 | 20201 | 0.2551 | -0.046 | 0.0958 | P |   |   |   |   |

**Sheet: Maine\_Fuel**

| Survey week, Maine | Heating oil \$/gal | Pellets \$/ton | Oil \$/MMBtu | Pellets \$/MMBtu | Pellets less oil, \$/MMBtu | Oil with the heat of one ton of pellets, gal | Cost of that oil, \$ |
|---|---|---|---|---|---|---|---|
| 2025-11-03 | 3.52 | 367 | 29.9002 | 27.803 | -2.0972 | 112.126 | 394.683 |
| 2025-11-10 | 3.57 | 373 | 30.3249 | 28.2576 | -2.0673 | 112.126 | 400.289 |
| 2025-11-17 | 3.61 | 377 | 30.6647 | 28.5606 | -2.1041 | 112.126 | 404.774 |
| 2025-11-24 | 3.52 | 382 | 29.9002 | 28.9394 | -0.9608 | 112.126 | 394.683 |
| 2025-12-01 | 3.46 | 386 | 29.3905 | 29.2424 | -0.1481 | 112.126 | 387.955 |
| 2025-12-08 | 3.43 | 385 | 29.1357 | 29.1667 | 0.031 | 112.126 | 384.591 |
| 2025-12-15 | 3.37 | 393 | 28.626 | 29.7727 | 1.1467 | 112.126 | 377.864 |
| 2025-12-22 | 3.35 | 397 | 28.4561 | 30.0758 | 1.6196 | 112.126 | 375.621 |
| 2025-12-29 | 3.31 | 399 | 28.1164 | 30.2273 | 2.1109 | 112.126 | 371.136 |
| 2026-01-05 | 3.28 | 401 | 27.8615 | 30.3788 | 2.5172 | 112.126 | 367.772 |
| November average | 3.555 | 374.75 | 30.1975 | 28.3902 | -1.8073 | 112.126 | 398.607 |
| December average | 3.384 | 392 | 28.745 | 29.697 | 0.952 | 112.126 | 379.433 |

## Hearth\_Watch\_2026-01.docx

[Open the file](output/Hearth_Watch_2026-01.docx) · Word document, 117 KB

*Monthly market notes for the Presumpscot sales group \| January 2026, No. 24 \| Compiled by Danielle Gutierrez, Marketing*

#### The short version

- The fall was mostly the deadline. All the growth in wood and pellet shipments since July was in models that qualified for the federal credit. Don't use it as the base for spring.

- November cooled. US wood stoves were up 11% (p) and pellet appliances 7% (p), after gains of more than 20% in October. In New England, pellets slipped 1% (p).

- Pellets no longer beat oil. At \$397 a ton in December, their heat cost about \$1 more per million Btu.

#### Real demand or the tax credit deadline?

**Mostly the deadline.** The credit covered wood and pellet models at 75% efficiency and up. The Hearth Industry Statistics Council (HISC) now reports those models separately, and they account for all of the growth.

| **US, change from a year earlier** | **July** | **August** | **September** | **October** | **November (p)** |
|------------------------------------|----------|------------|---------------|-------------|------------------|
| 75% efficiency and above           | +16%     | +36%       | +53%          | +55%        | +26%             |
| Below 75%                          | -2%      | -3%        | -3%           | -3%         | -5%              |
| All wood and pellet                | +6%      | +15%       | +23%          | +24%        | +10%             |

Over the five months, qualifying models rose 39% (p) and the rest fell 3%, with the same weather and fuel prices. Had qualifying models moved like the rest, the total would have been down 3%, not up 16%. It was down 3% from January to June.

**How sure we can be.** We are sure where the growth came from, and fairly sure the credit drove it. Some buyers may just have switched to a qualifying model. We can't yet say how much was borrowed from spring, because these are US factory shipments to dealers, not installs. January, the first month without the credit, will be in our March issue.

**For spring.** Start from last spring's orders, not this fall's, and expect less rather than more. In the latest Dealer Pulse survey, 38% of dealers said wood and pellet stock was above normal, against 21% a year ago.

#### Shipments: November 2025 (p)

| **Change from a year earlier** | **US, November (p)** | **US, year to date** | **New England, November (p)** | **New England, year to date** |
|--------------------------------|----------------------|----------------------|-------------------------------|-------------------------------|
| Wood stoves                    | +11%                 | +9%                  | +14%                          | +10%                          |
| Wood inserts                   | +9%                  | +8%                  | +10%                          | +8%                           |
| Pellet appliances              | +7%                  | +10%                 | -1%                           | +9%                           |
| Gas stoves                     | -6%                  | -4%                  | -6%                           | -4%                           |
| Gas inserts                    | flat                 | +1%                  | flat                          | flat                          |
| Electric fireplaces            | +4%                  | +5%                  | n/a                           | n/a                           |

US wood and pellet shipments together rose 10% (p), against 24% in October. Full install books were part of it: 46 of 64 dealers had no slots left before January 1, and several cut orders from mid-November (Fireside Trade Journal, Dec 18).

**Corrections to earlier issues.** October is revised down: pellet appliances to +27% from +31%, wood stoves to +23% from +25%. One company had also reported a gas insert as a stove since June. With that fixed, US gas stoves are down 4% for the year, not flat as we said in December, and gas inserts are up 1%.

(picture: Line chart of US shipments as a rolling 12-month index, December 2023 to November 2025. Wood stoves end at 102, wood inserts 101, pellet appliances 99, gas inserts 100 and gas stoves 93.)

*US shipments, rolling 12-month total, 12 months to December 2023 = 100. Source: Hearth Industry Statistics Council (HISC); November is preliminary.*

#### Fuel and weather: December 2025

| **Maine, NH and Vermont average** | **December price** | **November** | **December 2024** | **Heat cost, \$ per million Btu** | **November** | **December 2024** |
|-----------------------------------|--------------------|--------------|-------------------|-----------------------------------|--------------|-------------------|
| Heating oil (gal)                 | \$3.43             | \$3.60       | \$3.45            | \$29.14                           | \$30.58      | \$29.31           |
| Kerosene (gal)                    | \$4.18             | \$4.31       | \$4.19            | \$36.43                           | \$37.56      | \$36.51           |
| Propane (gal)                     | \$3.36             | \$3.31       | \$3.28            | \$40.80                           | \$40.19      | \$39.83           |
| Pellets (ton)                     | \$397              | \$378        | \$334             | \$30.08                           | \$28.64      | \$25.30           |
| Cordwood (cord)                   | \$387              | \$383        | \$370             | \$26.88                           | \$26.60      | \$25.69           |

Oil fell 17 cents from November and pellets rose \$19 a ton. Pellets now cost more than oil per unit of heat, for the first time since our records start in January 2023. Cordwood is still cheapest. Heat cost allows for typical appliance efficiency.

**Do pellets still beat oil in Maine? Not right now.** A ton of pellets gives about the same heat as 112 gallons of oil. In Maine on January 5 the ton cost \$401 and that much oil cost \$368. Pellets still beat kerosene and propane, and an old oil boiler running below about 78% efficiency. For any week, multiply the oil price by 112. If the ton costs less, pellets win.

December was colder than normal at all four stations we follow: 109% of normal degree days in Portland, 108% in Concord, 110% in Burlington and 111% in Albany. The season since July 1 is now 3% to 5% colder than normal.

#### From the trade press

**Tamarack Hearth to leave the pellet business (Fireside Trade Journal, Jan 6; The Hearth Dealer, Jan 7).** The Kettle River line ends June 30. About 140 dealers in New England and New York will have a space to fill by fall. Call yours now, before final orders close April 15. Warranties stand and parts will be supplied for seven years.

**Change-out vouchers return to northern New England (Fireside Trade Journal, Jan 8).** \$1,500 toward swapping an uncertified wood stove for a new certified wood, pellet or gas one in Maine, NH or Vermont (\$3,000 under an income limit). Dealers must register. Get yours in early: the 2023 money lasted eleven weeks.

**Dealer Pulse: a cautious spring (The Hearth Dealer, Jan 8).** For wood and pellet, 45% of dealers plan a smaller early-buy than last spring and 15% a larger one. Asked what would get them to commit early, 54% said longer payment terms and 27% a deeper discount. Ask yours what is still on the floor. The survey covered 188 dealers, half in the Northeast.

**Pellet allocation extended through February (Biomass Fuel Weekly, Jan 5).** The Stillwater Ridge mill in Maine now restarts the week of February 16. Tell dealers to check a customer can get fuel before they sell the stove.

**Steel and glass for the first quarter (Fabrication Purchasing Report, Dec 22).** Plate and sheet go up 4% to 6% and ceramic glass 3% from February 1. Most service centers surveyed will hold current plate prices on orders confirmed before January 23. These are suppliers' prices, not news about ours.

**Heat pump owners still want a stove (Remodeling Northeast, Dec 29).** 41% of New England heat pump owners have a usable stove or insert. Among those with no stove, 17% are likely to add one within two years. Lead with very cold days and power outages.

#### What we're watching

- December shipments and HISC's yearly benchmark, due February 11. The benchmark can change past figures.

- Pellet prices. Wholesalers expect about \$400 a ton until March and few will guess at spring.

- Ridgeline's price hold on early-buy orders, which ends March 31.

#### Dates to act on

| **Date**        | **What**                                                      | **Who**                                    |
|-----------------|---------------------------------------------------------------|--------------------------------------------|
| Thu, January 22 | Last day for current plate prices at most service centers     | Purchasing                                 |
| Mon, January 26 | Dealer registration opens for change-out vouchers             | Sales and reps, with ME, NH and VT dealers |
| Fri, February 6 | Last day for the \$45 Northeast Hearth Expo rate (\$70 after) | Anyone going                               |
| Mon, March 2    | Change-out vouchers open to households                        | Sales and reps, with registered dealers    |
| March 19 to 21  | Northeast Hearth Expo, Springfield, Mass.                     | Anyone going                               |
| Wed, April 15   | Last day for dealers to place Kettle River orders             | Sales and reps. Call well before this      |

\(p\) preliminary. Shipments: Hearth Industry Statistics Council (HISC), percent changes only. Fuel: Northeast Delivered Fuels Survey. Degree days: Casco Weather Data. Questions to d.gutierrez@presumpscotstove.com.
