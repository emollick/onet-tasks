# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ALV-11\_Alvarado\_cut\_sheet.pdf

[Open the file](inputs/ALV-11_Alvarado_cut_sheet.pdf) · PDF, 182 KB

```
--- page 1 of 2 ---
Calder & Reyes Lighting   ALV-11 rev. F   01/2026
Page 1
CALDER & REYES LIGHTING    Compton, California
ALVARADO LED Area Luminaire
Catalog sheet ALV-11, rev. F, January 2026.   Project: Elysian Hills College Lot F.   Submitted by K. Pierce.
Die-cast aluminum housing with flat glass optics for parking lots, drives and campus walks. Mounts level on a rigid arm.
Universal voltage. UL 1598, suitable for wet locations. 3G vibration rated.
Ordering code
Series
Package
CCT
Optic
Shield
Voltage
Control
Finish
ALV
P1   P2   P3
27K   30K   40K
T3M   T4M   T5M
HS (T4M only)
UNV 120-277
N wireless node
PC receptacle
only
DB   BK
  GN
Example: ALV-P2-40K-T4M-HS-UNV-N-DB
Lumen packages
Package
Input watts
Output relative to P2
Amps at 120 V
Amps at 208 V
Amps at 277 V
Power
factor
P1
52
0.68
0.46
0.26
0.20
0.95
P2
78
1.00
0.68
0.39
0.30
0.95
P3
104
1.31
0.91
0.53
0.40
0.95
IES files are issued for P2 at 4000 K. Multiply candela by the package factor above and the color factor below.
Distribution shape does not change with package or color.
Delivered lumens, P2, 4000 K
Optic
T3M
T4M
T4M-HS
T5M
Lumens
10,950
10,800
8,350
11,150
Color factor
CCT
4000 K
3000 K
2700 K
Output factor
1.00
0.96
0.91
BUG rating at 2700 K (IES TM-15)
Package
T3M
T4M
T4M-HS
T5M
P1
B1-U0-G2
B1-U0-G2
B1-U0-G1
B3-U0-G1
P2
B2-U0-G2
B2-U0-G2
B1-U0-G2
B3-U0-G2
P3
B2-U0-G2
B2-U0-G2
B1-U0-G2
B4-U0-G2
Lumen maintenance, 25 C ambient (TM-21 from LM-80 data)
Hours
25,000
36,000
50,000
60,000
100,000
Lamp lumen depreciation
0.96
0.94
0.92
0.90
0.83

--- page 2 of 2 ---
Calder & Reyes Lighting   ALV-11 rev. F   01/2026
Page 2
Photometric distribution, P2, 4000 K, candela
Zero degrees horizontal is the street side, away from the pole. Solid line: vertical plane through maximum candela.
Dashed: 180 degrees (house side), drawn to the left. Grey: zero degrees.
Mounting
Rigid arm, flush to pole top. The photometric center lies 1.5 ft from the pole centerline, on the street side, at the elevation
of the pole top. Drilling patterns: single, two at 90 degrees, two at 180 degrees. The optic is fixed in the housing, so the
street side always faces away from the pole. Weight 27 lb. EPA 0.62 sq ft.
House-side shield, option HS
Factory-installed internal louver behind each optic row. Not available for T3M or T5M. Photometry for the shielded unit is
in its own IES file; no further shield factor applies.
Control node, option N
Wireless mesh node with passive infrared occupancy sensor, photocell and real-time clock. Detection: 45 ft radius at 20
to 25 ft mounting. Each luminaire is addressed individually and can be grouped.
Setting
Range
Factory default
High-end trim
10 to 100 percent of output, steps of 5 percent
100
Output when vacant
0, or 10 to 100 percent, steps of 5 percent
100 (sensor disabled)
Time delay after last detection
1 to 30 minutes
15
Schedule periods
Up to 6 per day; separate trim and vacant settings in each
None
Input power is proportional to output over the dimming range (50 percent output draws 50 percent of rated watts, within 2
percent).
The node keeps time, reports and meshes with its neighbors only while energized. Supply the luminaire from a circuit
that is live at all hours. Do not install downstream of a contactor, time switch or photocell. Loss of line voltage for more
than 4 hours clears the schedule.
Electrical
Driver 120 to 277 V, 50/60 Hz, THD under 15 percent. Inrush 22 A peak, 180 microseconds at 208 V. Surge protection 20
kV / 10 kA. Field wiring terminals accept No. 14 to No. 8 copper.
Warranty ten years. Specifications may change without notice.
```

## ALV-P2-40K-T3M.ies

[Open the file](inputs/ALV-P2-40K-T3M.ies) · IES file, 3 KB

```
IESNA:LM-63-2002
[TEST] CRL-24-3117
[TESTLAB] SOUTH BAY PHOTOMETRIC LABORATORY, GARDENA, CA
[ISSUEDATE] 09-SEP-2024
[MANUFAC] CALDER & REYES LIGHTING
[LUMCAT] ALV-P2-40K-T3M
[LUMINAIRE] ALVARADO LED AREA LUMINAIRE, P2 LUMEN PACKAGE, TYPE III MEDIUM
[LAMP] 48 LEDS, 4000K, 70 CRI
[BALLAST] ELECTRONIC DRIVER 120-277V
[OTHER] ABSOLUTE PHOTOMETRY, 25C AMBIENT. 0 DEG HORIZONTAL = STREET SIDE (AWAY FROM POLE)
[OTHER] LUMINAIRE OUTPUT 10950 LUMENS
[OTHER] SCALE CANDELA FOR OTHER PACKAGES AND CCT PER CATALOG SHEET ALV-11
TILT=NONE
1 -1 1 25 19 1 1 1.08 1.42 0
1 1 78
0 5 10 15 20 25 30 35 40 45 50 55
60 62.5 65 67.5 70 72.5 75 77.5 80 82.5 85 87.5
90
0 10 20 30 40 50 60 70 80 90 100 110
120 130 140 150 160 170 180
2055 2064 2069 2083 2116 2181 2288 2442 2635 2843 3025 3133
3123 2973 2643 2231 1769 1316 925 601 337 156 59 17
0
2055 2063 2068 2080 2112 2176 2284 2443 2646 2871 3077 3212
3228 3093 2785 2391 1911 1407 967 614 340 156 59 17
0
2055 2061 2064 2074 2104 2168 2284 2462 2704 2990 3276 3502
3600 3512 3263 2919 2371 1701 1102 656 348 157 59 17
0
2055 2059 2060 2069 2098 2170 2307 2531 2852 3256 3693 4081
4323 4308 4142 3860 3179 2212 1335 728 363 159 59 17
0
2055 2057 2057 2064 2098 2184 2355 2648 3083 3649 4287 4889
5315 5385 5307 5084 4217 2864 1631 820 381 160 59 17
0
2055 2056 2053 2059 2095 2194 2400 2757 3297 4012 4834 5629
6220 6363 6358 6180 5143 3444 1893 900 395 161 58 17
0
2055 2053 2045 2045 2076 2174 2387 2763 3340 4111 5006 5879
6541 6720 6758 6612 5513 3674 1993 926 397 160 57 17
0
2055 2049 2030 2015 2026 2099 2275 2602 3111 3798 4598 5383
5979 6144 6188 6067 5072 3397 1858 874 380 154 56 16
0
2055 2042 2006 1964 1940 1963 2067 2285 2642 3131 3705 4268
4688 4801 4825 4726 3971 2702 1526 755 344 144 52 15
0
2055 2032 1972 1894 1824 1786 1806 1901 2084 2349 2666 2973
3193 3244 3240 3159 2680 1883 1130 607 298 130 48 14
0
2055 2021 1934 1817 1699 1606 1555 1553 1603 1697 1817 1932
2000 2003 1978 1913 1649 1221 800 476 253 114 42 12
0
2055 2012 1900 1748 1592 1458 1360 1301 1276 1276 1288 1296
1282 1261 1226 1172 1032 816 589 385 216 100 38 11
0
2055 2005 1876 1699 1516 1356 1234 1147 1089 1048 1014 978
931 900 862 815 733 614 477 331 192 90 34 10
0
2055 2001 1861 1670 1471 1297 1162 1064 994 938 889 837
779 746 709 665 605 525 424 302 178 84 32 9
0
2055 1998 1852 1653 1446 1265 1125 1022 948 888 834 779
719 685 648 607 555 488 400 288 171 81 30 9
0
2055 1997 1848 1645 1434 1249 1106 1002 926 866 811 755
695 661 625 584 536 473 389 281 167 79 30 9
0
2055 1997 1846 1641 1427 1241 1097 992 916 856 801 745
685 652 616 576 528 467 384 278 165 78 30 9
0
2055 1996 1845 1639 1424 1237 1092 987 911 851 796 741
681 648 612 572 524 464 382 277 164 78 29 9
0
2055 1996 1844 1637 1423 1235 1090 985 909 848 794 738
679 646 610 570 523 462 381 276 164 77 29 9
0
```

## ALV-P2-40K-T4M-HS.ies

[Open the file](inputs/ALV-P2-40K-T4M-HS.ies) · IES file, 3 KB

```
IESNA:LM-63-2002
[TEST] CRL-24-3125
[TESTLAB] SOUTH BAY PHOTOMETRIC LABORATORY, GARDENA, CA
[ISSUEDATE] 09-SEP-2024
[MANUFAC] CALDER & REYES LIGHTING
[LUMCAT] ALV-P2-40K-T4M-HS
[LUMINAIRE] ALVARADO LED AREA LUMINAIRE, P2 LUMEN PACKAGE, TYPE IV MEDIUM WITH INTERNAL HOUSE-SIDE SHIELD
[LAMP] 48 LEDS, 4000K, 70 CRI
[BALLAST] ELECTRONIC DRIVER 120-277V
[OTHER] ABSOLUTE PHOTOMETRY, 25C AMBIENT. 0 DEG HORIZONTAL = STREET SIDE (AWAY FROM POLE)
[OTHER] LUMINAIRE OUTPUT 8350 LUMENS
[OTHER] SCALE CANDELA FOR OTHER PACKAGES AND CCT PER CATALOG SHEET ALV-11
TILT=NONE
1 -1 1 25 19 1 1 1.08 1.42 0
1 1 78
0 5 10 15 20 25 30 35 40 45 50 55
60 62.5 65 67.5 70 72.5 75 77.5 80 82.5 85 87.5
90
0 10 20 30 40 50 60 70 80 90 100 110
120 130 140 150 160 170 180
1818 1831 1845 1878 1950 2087 2318 2663 3121 3662 4212 4673
4938 4967 4870 4259 3175 2047 1186 642 321 141 52 15
0
1818 1831 1844 1877 1948 2085 2318 2666 3133 3686 4253 4733
5014 5049 4959 4368 3265 2099 1207 647 322 141 52 15
0
1818 1830 1842 1874 1944 2083 2320 2682 3174 3763 4378 4910
5238 5291 5220 4676 3522 2247 1265 662 324 141 52 15
0
1818 1828 1840 1870 1939 2079 2323 2702 3224 3860 4535 5132
5519 5594 5549 5065 3844 2434 1339 681 327 141 52 15
0
1818 1826 1836 1862 1928 2062 2301 2678 3205 3855 4554 5182
5601 5691 5666 5247 4012 2533 1377 689 327 141 52 15
0
1818 1824 1829 1848 1900 2013 2221 2553 3023 3609 4244 4818
5204 5287 5270 4924 3796 2416 1326 672 323 140 52 15
0
1818 1819 1818 1823 1852 1926 2072 2314 2662 3099 3575 4004
4286 4341 4320 4056 3166 2063 1178 626 312 138 51 15
0
1818 1813 1799 1784 1780 1804 1873 2002 2198 2449 2724 2966
3112 3129 3096 2912 2321 1583 971 559 294 133 50 14
0
1818 1803 1766 1715 1667 1634 1628 1655 1718 1809 1909 1991
2021 2006 1965 1847 1522 1114 753 473 262 121 45 13
0
1818 1786 1704 1592 1476 1376 1303 1258 1236 1230 1229 1219
1188 1160 1120 1051 903 717 533 360 208 97 37 11
0
1818 1762 1618 1422 1220 1047 916 827 769 729 698 665
626 603 575 538 480 406 321 227 133 63 24 7
0
1818 1743 1547 1281 1010 779 610 498 430 388 359 334
308 294 279 261 237 207 168 121 72 34 13 4
0
1818 1733 1509 1208 900 641 452 332 262 222 199 182
166 158 149 139 127 112 92 67 40 19 7 2
0
1818 1729 1494 1179 857 586 390 266 196 158 137 124
112 107 101 94 86 76 63 45 27 13 5 1
0
1818 1727 1489 1168 842 567 369 243 173 135 116 103
94 89 84 78 72 63 52 38 22 11 4 1
0
1818 1727 1487 1165 837 561 361 236 165 128 108 97
87 83 78 73 67 59 49 35 21 10 4 1
0
1818 1727 1487 1164 835 558 359 233 162 125 106 94
85 81 76 71 65 58 48 34 20 10 4 1
0
1818 1727 1487 1164 834 558 358 232 161 125 105 94
85 80 76 71 65 57 47 34 20 10 4 1
0
1818 1727 1487 1163 834 557 358 232 161 124 105 93
85 80 76 71 65 57 47 34 20 10 4 1
0
```

## ALV-P2-40K-T4M.ies

[Open the file](inputs/ALV-P2-40K-T4M.ies) · IES file, 3 KB

```
IESNA:LM-63-2002
[TEST] CRL-24-3121
[TESTLAB] SOUTH BAY PHOTOMETRIC LABORATORY, GARDENA, CA
[ISSUEDATE] 09-SEP-2024
[MANUFAC] CALDER & REYES LIGHTING
[LUMCAT] ALV-P2-40K-T4M
[LUMINAIRE] ALVARADO LED AREA LUMINAIRE, P2 LUMEN PACKAGE, TYPE IV MEDIUM
[LAMP] 48 LEDS, 4000K, 70 CRI
[BALLAST] ELECTRONIC DRIVER 120-277V
[OTHER] ABSOLUTE PHOTOMETRY, 25C AMBIENT. 0 DEG HORIZONTAL = STREET SIDE (AWAY FROM POLE)
[OTHER] LUMINAIRE OUTPUT 10800 LUMENS
[OTHER] SCALE CANDELA FOR OTHER PACKAGES AND CCT PER CATALOG SHEET ALV-11
TILT=NONE
1 -1 1 25 19 1 1 1.08 1.42 0
1 1 78
0 5 10 15 20 25 30 35 40 45 50 55
60 62.5 65 67.5 70 72.5 75 77.5 80 82.5 85 87.5
90
0 10 20 30 40 50 60 70 80 90 100 110
120 130 140 150 160 170 180
2109 2125 2142 2182 2269 2436 2716 3136 3696 4358 5035 5606
5940 5981 5872 5152 3839 2461 1411 755 375 164 60 17
0
2109 2124 2140 2179 2265 2431 2710 3132 3697 4367 5057 5644
5993 6040 5939 5243 3918 2508 1429 759 375 164 60 17
0
2109 2123 2137 2173 2256 2419 2699 3126 3706 4402 5130 5760
6151 6215 6135 5500 4140 2637 1479 771 376 163 60 17
0
2109 2120 2132 2165 2243 2402 2681 3115 3714 4444 5218 5903
6346 6432 6379 5820 4418 2799 1541 785 377 163 60 17
0
2109 2118 2126 2152 2223 2372 2641 3067 3663 4400 5191 5903
6376 6476 6446 5967 4563 2884 1572 789 376 162 60 17
0
2109 2114 2116 2132 2186 2312 2548 2929 3470 4145 4877 5540
5986 6083 6064 5666 4366 2775 1521 769 369 160 59 17
0
2109 2109 2100 2098 2125 2209 2382 2674 3096 3629 4209 4735
5085 5156 5135 4823 3754 2429 1370 718 354 156 58 17
0
2109 2101 2076 2047 2036 2064 2155 2329 2594 2935 3309 3644
3855 3887 3857 3630 2872 1924 1148 641 331 148 55 16
0
2109 2091 2042 1978 1920 1887 1895 1956 2071 2231 2408 2560
2640 2636 2595 2443 1983 1405 910 551 299 137 51 15
0
2109 2078 1999 1891 1781 1691 1632 1608 1618 1651 1692 1720
1711 1684 1639 1540 1296 989 702 459 260 121 46 13
0
2109 2065 1952 1797 1636 1496 1390 1317 1270 1240 1214 1183
1134 1099 1056 990 866 709 544 376 219 103 39 11
0
2109 2053 1909 1713 1509 1332 1195 1097 1028 975 928 879
821 788 750 701 631 541 434 309 182 86 32 9
0
2109 2045 1878 1652 1418 1215 1060 951 874 817 767 717
662 631 598 559 509 446 365 263 156 73 28 8
0
2109 2040 1859 1615 1362 1144 979 864 786 728 679 632
581 553 523 489 448 395 325 235 139 66 25 7
0
2109 2037 1849 1594 1331 1105 935 817 738 681 634 588
540 514 486 454 416 368 303 219 130 62 23 7
0
2109 2035 1843 1583 1315 1085 911 792 713 657 610 566
520 495 468 437 401 354 292 211 126 59 22 7
0
2109 2035 1840 1577 1307 1074 900 780 701 644 599 556
510 485 459 429 393 347 286 207 123 58 22 6
0
2109 2034 1839 1575 1303 1069 894 774 694 638 593 550
505 481 454 424 389 344 283 205 122 58 22 6
0
2109 2034 1838 1573 1301 1067 891 771 691 635 590 548
503 478 452 422 387 342 282 204 121 57 22 6
0
```

## ALV-P2-40K-T5M.ies

[Open the file](inputs/ALV-P2-40K-T5M.ies) · IES file, 3 KB

```
IESNA:LM-63-2002
[TEST] CRL-24-3129
[TESTLAB] SOUTH BAY PHOTOMETRIC LABORATORY, GARDENA, CA
[ISSUEDATE] 09-SEP-2024
[MANUFAC] CALDER & REYES LIGHTING
[LUMCAT] ALV-P2-40K-T5M
[LUMINAIRE] ALVARADO LED AREA LUMINAIRE, P2 LUMEN PACKAGE, TYPE V MEDIUM
[LAMP] 48 LEDS, 4000K, 70 CRI
[BALLAST] ELECTRONIC DRIVER 120-277V
[OTHER] ABSOLUTE PHOTOMETRY, 25C AMBIENT. 0 DEG HORIZONTAL = STREET SIDE (AWAY FROM POLE)
[OTHER] LUMINAIRE OUTPUT 11150 LUMENS
[OTHER] SCALE CANDELA FOR OTHER PACKAGES AND CCT PER CATALOG SHEET ALV-11
TILT=NONE
1 -1 1 25 19 1 1 1.08 1.42 0
1 1 78
0 5 10 15 20 25 30 35 40 45 50 55
60 62.5 65 67.5 70 72.5 75 77.5 80 82.5 85 87.5
90
0 10 20 30 40 50 60 70 80 90 100 110
120 130 140 150 160 170 180
1257 1259 1261 1270 1300 1369 1502 1722 2043 2451 2898 3300
3561 3610 3591 3193 2334 1456 835 469 251 117 46 14
0
1257 1258 1260 1270 1299 1367 1497 1714 2031 2433 2873 3269
3525 3573 3554 3161 2312 1445 831 468 251 117 46 14
0
1257 1258 1260 1269 1296 1361 1486 1695 1999 2386 2809 3190
3436 3481 3461 3079 2258 1417 820 466 251 117 46 14
0
1257 1258 1259 1267 1293 1354 1473 1672 1963 2333 2737 3100
3334 3375 3355 2987 2196 1386 809 463 250 117 46 14
0
1257 1258 1259 1266 1291 1350 1465 1658 1940 2298 2690 3042
3267 3307 3286 2926 2156 1366 801 461 250 117 46 14
0
1257 1258 1259 1266 1291 1350 1465 1658 1940 2298 2690 3042
3267 3307 3286 2926 2156 1366 801 461 250 117 46 14
0
1257 1258 1259 1267 1293 1354 1473 1672 1963 2333 2737 3100
3334 3375 3355 2987 2196 1386 809 463 250 117 46 14
0
1257 1258 1260 1269 1296 1361 1486 1695 1999 2386 2809 3190
3436 3481 3461 3079 2258 1417 820 466 251 117 46 14
0
1257 1258 1260 1270 1299 1367 1497 1714 2031 2433 2873 3269
3525 3573 3554 3161 2312 1445 831 468 251 117 46 14
0
1257 1259 1261 1270 1300 1369 1502 1722 2043 2451 2898 3300
3561 3610 3591 3193 2334 1456 835 469 251 117 46 14
0
1257 1258 1260 1270 1299 1367 1497 1714 2031 2433 2873 3269
3525 3573 3554 3161 2312 1445 831 468 251 117 46 14
0
1257 1258 1260 1269 1296 1361 1486 1695 1999 2386 2809 3190
3436 3481 3461 3079 2258 1417 820 466 251 117 46 14
0
1257 1258 1259 1267 1293 1354 1473 1672 1963 2333 2737 3100
3334 3375 3355 2987 2196 1386 809 463 250 117 46 14
0
1257 1258 1259 1266 1291 1350 1465 1658 1940 2298 2690 3042
3267 3307 3286 2926 2156 1366 801 461 250 117 46 14
0
1257 1258 1259 1266 1291 1350 1465 1658 1940 2298 2690 3042
3267 3307 3286 2926 2156 1366 801 461 250 117 46 14
0
1257 1258 1259 1267 1293 1354 1473 1672 1963 2333 2737 3100
3334 3375 3355 2987 2196 1386 809 463 250 117 46 14
0
1257 1258 1260 1269 1296 1361 1486 1695 1999 2386 2809 3190
3436 3481 3461 3079 2258 1417 820 466 251 117 46 14
0
1257 1258 1260 1270 1299 1367 1497 1714 2031 2433 2873 3269
3525 3573 3554 3161 2312 1445 831 468 251 117 46 14
0
1257 1259 1261 1270 1300 1369 1502 1722 2043 2451 2898 3300
3561 3610 3591 3193 2334 1456 835 469 251 117 46 14
0
```

## EHC\_DS\_26-56-00\_Exterior\_Area\_Lighting.pdf

[Open the file](inputs/EHC_DS_26-56-00_Exterior_Area_Lighting.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
EHC Design Standard 26 56 00, Issue 5, 09/2024
Page 1
ELYSIAN HILLS COLLEGE
Design Standard 26 56 00
Exterior Area Lighting
Issue
Date
Approved
Change
3
08/2017
F. Morales
LED only. HID deleted.
4
05/2021
F. Morales
Table 1 revised with Campus Safety; adopted by the Board of Trustees
05/18/2021.
5
09/2024
R. Mills
Basis-of-design luminaire changed to Calder & Reyes ALVARADO. Section 3
rewritten.
1. GENERAL
1.1  This Standard applies to new and replacement lighting of parking lots, drives and walks on all College
property. It is used by College design staff and by consultants.
1.2  Adopted codes and conditions of land use approvals apply in addition to this Standard. Where they differ from
it, the more restrictive requirement governs.
1.3  Table 1 is a security commitment adopted by the Board of Trustees. It is not reduced to suit a budget, a
construction schedule or the use of surplus material.
2. DESIGN CRITERIA
2.1  Horizontal illuminance at finished grade shall be as given in Table 1. All values are maintained values in
footcandles.
Table 1
Area
Minimum
Max : min
When
A
Parking stalls and aisles
0.5 fc at every calculation point
Not over 15 : 1
Dusk to 10:00 p.m.
B
Parking stalls and aisles, late setting
0.2 fc at every calculation point
Not limited
10:00 p.m. to dawn
C
Marked accessible routes
1.0 fc at every point on
centerline
Not limited
Whenever the campus
is open (6:00 a.m. to
midnight)
D
Open walks, not marked accessible
0.2 fc
Not limited
Dusk to midnight
2.2  Values in Table 1 apply to an occupied lot. Where luminaires are dimmed on vacancy they shall restore the
Table 1 value on detection.
2.3  Color temperature shall be 4000 K, 70 CRI minimum, unless otherwise directed.
3. CALCULATIONS
3.1  Calculations shall be point by point from the manufacturer's IES files, direct component only, with no
allowance for reflected light or for light from other properties.
3.2  Parking: calculate on a 10 ft by 10 ft grid, first point 6 ft in from the west and south faces of curb. Omit points
inside a planter or median and points beneath a tree canopy. Accessible routes: calculate on the centerline
at 4 ft intervals, first point 2 ft from the west curb, ending at the east edge of the median where a route
crosses one.
3.3  Maintained values shall be based on 60,000 hours. Light loss factor is lamp lumen depreciation (from the
manufacturer's table) multiplied by luminaire dirt depreciation. Use a dirt depreciation factor of 0.92 for all
campus lots. No other loss factor is applied.
3.4  A tree of more than 6 inches trunk diameter shall be modeled as an opaque vertical cylinder of the canopy
radius, from the underside to the top of the canopy. Parked vehicles, poles and fences are not modeled.
3.5  The calculation record shall show every point value, the factors used, and each luminaire's position, height,
aim, optic and lumen package, so that another person can repeat it.

--- page 2 of 2 ---
EHC Design Standard 26 56 00, Issue 5, 09/2024
Page 2
4. POLES AND FOUNDATIONS
4.1  Poles shall be straight round steel, 16, 18, 20 or 25 ft long. Other lengths are not stocked. The photometric
center of the luminaire is at the top of the pole.
4.2  Foundations shall stand 30 inches above finished grade. Existing foundations may be reused where surveyed
as sound.
4.3  New foundations shall be 24 in. diameter drilled piers, placed only at test pit stations cleared in the project field
survey. Intermediate stations are not acceptable, as the medians carry live irrigation mains and abandoned
gas lines.
4.4  Not more than two luminaires shall be mounted on a pole. Aim shall be square to the parking grid (north,
south, east or west). Two luminaires on one pole are set at 90 or 180 degrees and may differ in optic or
package. Tilt is not permitted.
5. LUMINAIRES
5.1  Basis of design: Calder & Reyes ALVARADO, catalog sheet ALV-11. Lumen packages P1, P2 and P3.
Integral control node, option N.
5.2  Provide an internal house-side shield where needed to control light behind the pole. Field-applied external
shields are not acceptable.
6. ELECTRICAL
6.1  Lot lighting shall be supplied at 208 V, two-pole, unless the panel serving the lot is 480Y/277 V.
6.2  Conductors shall be copper, THWN-2, No. 12 minimum and No. 8 maximum in pole bases. Branch circuit
voltage drop shall not exceed 3 percent.
6.3  Provide an equipment grounding conductor in every raceway. Do not rely on the raceway or a ground rod.
6.4  Fuse both ungrounded conductors in the pole handhole with breakaway in-line holders. Supplementary
ground rod at each new foundation.
6.5  New raceway shall be 1 in. Schedule 40 PVC, 24 in. minimum cover. Existing PVC raceway may be reused if
mandrel-tested.
7. CONTROLS
7.1  Lot lighting shall be off in daylight and shall follow the hours of Table 1. The installed wireless network controls
each ALVARADO luminaire individually.
7.2  Every project shall include a sequence of operation that states the output of each luminaire or group in every
time period.
8. DRAWINGS
8.1  Sheets shall be 24 x 36 in. on title block EHC-TB-24x36, numbered EL-101, EL-102 and so on. Lighting plans
shall be plotted at 1 in. = 20 ft. Minimum plotted text height is 3/32 in.
8.2  Use the following layers. Existing work shall plot lighter than new work.
Layer
Content
Layer
Content
E-LITE-EXTR
New luminaires and poles
E-ANNO-TAGS
Pole, circuit and type tags
E-LITE-FNDN
New foundations
E-ANNO-TEXT
Notes
E-LITE-COND
New raceway and handholes
E-ANNO-SCHD
Schedules and diagrams
E-LITE-CALC
Illuminance values and contours
E-DEMO
Work to be removed
8.3  A lighting plan shall let an electrician install the work without reference to the calculation record. Each
luminaire shall carry its pole number, type, aim and circuit. Each raceway run shall show its conductors.
```

## EHC\_titleblock\_24x36.dxf

[Open the file](inputs/EHC_titleblock_24x36.dxf) · CAD drawing (DXF), 60 KB

```
Drawing with 43 objects on the layers 0, Defpoints, G-TTLB, G-TTLB-LINE, G-TTLB-TEXT, G-TTLB-ATTR
Text in the drawing:
ELYSIAN HILLS COLLEGE
FACILITIES PLANNING, DESIGN
AND CONSTRUCTION
LOS ANGELES, CALIFORNIA
ENGINEER OF RECORD
CONSULTANT / KEY PLAN
REVISIONS
PROJECT
SHEET TITLE
DRAWN / CHECKED
DATE / SCALE
SHEET NO.
(SEAL)
EHC-TB-24x36  REV 2022-08   PLOT 1:1 (INCHES)
```

## FS-26-014\_LotF\_field\_survey.xlsx

[Open the file](inputs/FS-26-014_LotF_field_survey.xlsx) · Excel workbook, 12 KB

**Sheet: Cover**

| Field survey | FS-26-014 |
|---|---|
| Project | FP-2611 Lot F Lighting Replacement |
| Prepared by | Kwame Vega, Facilities Planning, Design and Construction |
| Field dates | 02/04/2026, 02/05/2026 (foundations, raceway, test pits); 02/10/2026 (night readings); 02/12/2026 (windows, total station) |
| Grid | Same local grid as LotF\_base\_plan.dxf. Decimal feet. 0,0 = face of curb at SW corner of paving. +X east, +Y north. |
| Elevations | NAVD 88. Lot F paving 412.5. |
| Sheets | Foundations; Test pits; Raceway; Windows; Night readings |

**Sheet: Foundations**

| Existing pole foundations, Lot F |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Inspected 02/04/2026. Poles (30 ft) and MH heads still in place. |   |   |   |   |   |   |   |   |   |
| Mark | X (ft) | Y (ft) | Diameter (in) | Top above grade (in) | Anchor bolts | Bolt circle (in) | Conduit stubs | Condition | Remarks |
| F-1 | -4 | 28 | 24 | 30 | 4 x 3/4 in. | 9 | 1 | Sound | Minor surface spalling, NE corner. Cosmetic. |
| F-2 | -4 | 96 | 24 | 30 | 4 x 3/4 in. | 9 | 2 | Sound | 10 ft south of accessible route. |
| F-3 | -4 | 184 | 24 | 30 | 4 x 3/4 in. | 9 | 2 | Sound | Feed to Walk 3 path lights passes through this base. |
| F-4 | 136 | 32 | 24 | 30 | 4 x 3/4 in. | 9 | 2 | Sound |   |
| F-5 | 136 | 106 | 24 | 30 | 4 x 3/4 in. | 9 | 2 | Sound |   |
| F-6 | 136 | 180 | 24 | 30 | 4 x 3/4 in. | 9 | 1 | Sound | Handhole cover missing. |
| All six accept the College standard pole base plate (K. Vega, checked against template). |   |   |   |   |   |   |   |   |   |

**Sheet: Test pits**

| Test pits for new foundations, center median |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Potholed for utility conflicts only. Stations are pier centers. |   |   |   |   |   |   |
| Station | X (ft) | Y (ft) | Date | Depth (ft-in) | Found | Utility status |
| TP-1 | 66 | 14 | 02/04/2026 | 6-0 | Irrigation main at 2-10, 3 ft west. Clear at station. | Cleared |
| TP-2 | 66 | 50 | 02/04/2026 | 6-6 | Sandy clay. Clear. | Cleared |
| TP-3 | 66 | 106 | 02/04/2026 | 6-6 | Concrete walk 4 in. over base, then sandy clay. No utilities. | Cleared |
| TP-4 | 66 | 134 | 02/05/2026 | 6-3 | Abandoned 1 1/4 gas, capped, 2-6 east of station. | Cleared |
| TP-5 | 66 | 150 | 02/05/2026 | 6-0 | Roots to 1 in. diameter at 1-2 and 1-10. No utilities. | Cleared |
| TP-6 | 66 | 196 | 02/05/2026 | 6-6 | Clear. | Cleared |
| Any one station will take a 24 in. drilled pier as far as utilities are concerned. No pits were dug in the paving or in the east and west planters. |   |   |   |   |   |   |

**Sheet: Raceway**

| Existing raceway serving Lot F |   |   |   |   |   |
|---|---|---|---|---|---|
| All 1 in. Schedule 40 PVC, 28 to 34 in. cover. Lengths are wire lengths, with risers and slack, taped. |   |   |   |   |   |
| Run | From | To | Wire length (ft) | Conductors in raceway | Test |
| R1 | Panel LF | HH-1 | 228 | Lot F circuit: 2 #8, 1 #8 ground (1987) | Mandrel passed |
| R2 | HH-1 | F-1 | 12 | as R1 | Mandrel passed |
| R3 | HH-1 | F-2 | 82 | as R1 | Mandrel passed |
| R4 | F-2 | F-3 | 96 | as R1 | Mandrel passed |
| R5 | HH-1 | F-4 | 158 | as R1 | Mandrel passed |
| R6 | F-4 | F-5 | 82 | as R1 | Mandrel passed |
| R7 | F-5 | F-6 | 82 | as R1 | Mandrel passed |
| R8 | F-3 | Walk 3, first path light | 48 | 2 #10, 1 #10 ground (2019) | Not tested |
| R5 crosses the median at X = 66, Y = 20. A handhole could be set there. |   |   |   |   |   |
| Path lights: 8 at 30 W, 208 V, on Walk 3 north of the lot. They take their supply from the Lot F circuit at F-3. |   |   |   |   |   |

**Sheet: Windows**

| Windows facing Lot F, adjoining R1 lots |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Centers of glazing by total station from the College side of the fence. |   |   |   |   |   |   |
| Window | Lot | Floor | X (ft) | Y (ft) | Elevation, center (ft) | Faces |
| W1G | 14 | Ground | 155 | 10 | 413.5 | West |
| W1U | 14 | Upper | 155 | 10 | 422.5 | West |
| W2G | 14 | Ground | 155 | 34 | 413.5 | West |
| W2U | 14 | Upper | 155 | 34 | 422.5 | West |
| W3G | 15 | Ground | 155 | 58 | 413.5 | West |
| W3U | 15 | Upper | 155 | 58 | 422.5 | West |
| W4G | 15 | Ground | 155 | 82 | 413.5 | West |
| W4U | 15 | Upper | 155 | 82 | 422.5 | West |
| W5G | 16 | Ground | 155 | 108 | 413.5 | West |
| W5U | 16 | Upper | 155 | 108 | 422.5 | West |
| W6G | 16 | Ground | 155 | 132 | 413.5 | West |
| W6U | 16 | Upper | 155 | 132 | 422.5 | West |
| W7G | 17 | Ground | 155 | 158 | 413.5 | West |
| W7U | 17 | Upper | 155 | 158 | 422.5 | West |
| W8G | 17 | Ground | 155 | 182 | 413.5 | West |
| W8U | 17 | Upper | 155 | 182 | 422.5 | West |
| W9G | 17 | Ground | 155 | 202 | 413.5 | West |
| W9U | 17 | Upper | 155 | 202 | 422.5 | West |
| These are all the windows with a line of sight to Lot F. |   |   |   |   |   |   |

**Sheet: Night readings**

| Vertical illuminance at windows, footcandles |   |   |   |
|---|---|---|---|
| 02/10/2026, dry, before moonrise. Meter vertical, facing west, at the window centers (pole-mounted sensor). Street lamps masked. |   |   |   |
| Window | Time | Lot F lights off | Lot F lights on (existing MH) |
| W1G | 21:12 | 0.02 | 1.2 |
| W1U | 21:15 | 0.03 | 2.45 |
| W2G | 21:18 | 0.03 | 1.6 |
| W2U | 21:21 | 0.04 | 3.53 |
| W3G | 21:24 | 0.03 | 1.77 |
| W3U | 21:27 | 0.04 | 2.99 |
| W4G | 21:30 | 0.04 | 1.62 |
| W4U | 21:33 | 0.06 | 2.88 |
| W5G | 21:36 | 0.05 | 1.84 |
| W5U | 21:39 | 0.07 | 3.49 |
| W6G | 21:42 | 0.04 | 1.83 |
| W6U | 21:45 | 0.06 | 2.67 |
| W7G | 21:48 | 0.03 | 1.64 |
| W7U | 21:51 | 0.04 | 2.79 |
| W8G | 21:54 | 0.03 | 1.49 |
| W8U | 21:57 | 0.03 | 3.31 |
| W9G | 22:00 | 0.02 | 1.09 |
| W9U | 22:03 | 0.03 | 2.26 |
| "Lot F lights off" is light from other College sources only: Walk 3 path lights, Library terrace and the Annex wall packs. Those sources stay in service. |   |   |   |
| Meter: Konica Minolta T-10A, calibrated 08/2025. Readings to 0.01 fc. |   |   |   |

## LotF\_base\_plan.dxf

[Open the file](inputs/LotF_base_plan.dxf) · CAD drawing (DXF), 97 KB

```
Drawing with 298 objects on the layers 0, Defpoints, C-CURB, C-PVMT-STRP, C-PVMT-ACCS, C-WALK, C-PROP, C-FENC, C-TOPO-SPOT, L-TREE, L-TREE-TPZ, A-BLDG-ADJC, A-GLAZ-ADJC, E-LITE-EXST, E-COND-EXST, G-ANNO-TEXT, G-ANNO-NPLT
Text in the drawing:
EXIST. 6'-0" CONC. WALK 3
ACC
ACC
ACC
ACC
ACCESSIBLE ROUTE R-1, 6'-0" CLEAR
CURB RAMP
CUT-THRU
26'-0" AISLE
26'-0" AISLE
ROW A
ROW B
ROW C
ROW D
SERVICE ROAD (S)
NORTH CAMPUS DRIVE
T-1
T-1 COAST LIVE OAK, 22" DBH
PROTECTED. CANOPY R=12',
UNDERSIDE +9', TOP +32'.
TREE PROTECTION ZONE
R=17' (DASHED): NO
EXCAVATION, DRILLING
OR TRENCHING
PROPERTY LINE
EXIST. 5' OPEN STEEL PICKET FENCE
LOT 14
2-STY DWELLING, R1 ZONE
LOT 15
2-STY DWELLING, R1 ZONE
LOT 16
2-STY DWELLING, R1 ZONE
LOT 17
2-STY DWELLING, R1 ZONE
W1G/W1U
W2G/W2U
W3G/W3U
W4G/W4U
W5G/W5U
W6G/W6U
W7G/W7U
W8G/W8U
W9G/W9U
412.5
412.5
412.4
412.6
412.5
412.5
412.5
408.0
408.1
F-1
F-2
F-3
F-4
F-5
F-6
HH-1
EXIST. 1" PVC-40 (TYP.)
TO PANEL LF, MAINT. ANNEX
TO WALK 3 PATH LTS
N
0
10
20
30
40
FEET
BASE PLAN NOTES
1. UNITS ARE DECIMAL FEET. LOCAL GRID: 0,0 = FACE OF CURB, SW CORNER OF PAVING. +X EAST, +Y NORTH.
2. LOT F PAVING IS NOMINALLY LEVEL AT EL. 412.5. TREAT AS A LEVEL PLANE FOR LIGHTING CALCULATIONS.
3. FOUNDATIONS, WINDOWS, TEST PITS AND RACEWAYS: SEE FIELD SURVEY WORKBOOK FS-26-014 (SAME GRID).
4. WINDOW TAGS: G = GROUND FLOOR, U = UPPER FLOOR.
5. EXISTING POLES AND HID LUMINAIRES F-1 TO F-6 (30', 400 W MH, 1987) ARE TO BE REMOVED; FOUNDATIONS REMAIN.
6. BASE COMPILED FROM TOPO BY OTHERS, 01/2026. TREES FROM ARBORIST REPORT AR-25-31.
LOT F - EXISTING CONDITIONS BASE PLAN
ELYSIAN HILLS COLLEGE   PROJECT FP-2611   FILE LOTF-BASE   K. VEGA   02/13/2026
```

## Panel\_LF\_schedule.xlsx

[Open the file](inputs/Panel_LF_schedule.xlsx) · Excel workbook, 7 KB

**Sheet: Panel LF**

| PANELBOARD SCHEDULE |   | LF |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Location |   | Maintenance Annex, Room 104 |   |   |   |   |   |   |
| Voltage |   | 208Y/120 V, 3 phase, 4 wire |   |   |   |   |   |   |
| Main |   | 100 A main breaker, 42 poles, bolt-on, 22 kAIC |   |   |   |   |   |   |
| Fed from |   | MSB-2, 100 A/3P, 4 #1 + 1 #6 ground in 1 1/2 in. EMT, 410 ft |   |   |   |   |   |   |
| Feeder voltage drop |   | 3.8 percent at calculated demand (F. Morales, calc E-25-118, 11/2025). Use for branch design until feeder is replaced. |   |   |   |   |   |   |
| Revised |   | 01/22/2026  K. Vega |   |   |   |   |   |   |
| Ckt | Breaker | Load served | VA | Phase | VA | Load served | Breaker | Ckt |
| 1 | 20/2 | Lot F lighting and Walk 3 path lts (via LC-1) | 1500 | A | 3400 | Compressor | 50/3 | 2 |
| 3 |   | " | 1500 | B | 3400 | " |   | 4 |
| 5 | 20/1 | Receptacles, Rm 104 | 900 | C | 3400 | " |   | 6 |
| 7 | 20/1 | Receptacles, Rm 106 | 720 | A | 700 | Gate operator | 20/1 | 8 |
| 9 | 30/2 | Water heater | 2250 | B | 600 | Telecom rack | 20/1 | 10 |
| 11 |   | " | 2250 | C | 600 | Telecom rack | 20/1 | 12 |
| 13 | 20/1 | Annex interior lighting | 1100 | A | 0 | Spare | 20/2 | 14 |
| 15 | 20/1 | Annex wall packs | 240 | B | 0 | " |   | 16 |
| 17 | 20/1 | Irrigation controller | 180 | C | 0 | Spare | 20/1 | 18 |
| 19 | 20/1 | Fire alarm panel (locked on) | 300 | A | 480 | Library terrace lighting | 20/1 | 20 |
| 21 | 20/3 | Exhaust fan EF-2 | 600 | B | 2080 | Electric cart charger 1 | 30/2 | 22 |
| 23 |   | " | 600 | C | 2080 | " |   | 24 |
| 25 |   | " | 600 | A | 2080 | Electric cart charger 2 | 30/2 | 26 |
| 27 | 20/1 | Spare | 0 | B | 2080 | " |   | 28 |
| 29 | 20/1 | Space heater, office | 1500 | C | 600 | Refrigerator, break room | 20/1 | 30 |
| 31 | 20/1 | Receptacles, shop bench | 900 | A | 1200 | Microwave | 20/1 | 32 |
| 33 | 20/1 | Receptacles, shop bench | 900 | B | 60 | Time switch TS-1 and contactor coil | 20/1 | 34 |
| 35 |   | Space | 0 | C | 0 | Space |   | 36 |
| 37 |   | Space | 0 | A | 0 | Space |   | 38 |
| 39 |   | Space | 0 | B | 0 | Space |   | 40 |
| 41 |   | Space | 0 | C | 0 | Space |   | 42 |
|   |   | Connected VA by side | 16040 |   | 22760 |   |   |   |
|   |   | Total connected VA | 38800 |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |
| 1. LC-1: 2-pole 30 A lighting contactor in a separate enclosure beside the panel. Switches circuit 1-3. Coil from TS-1, astronomical time switch: on at sunset, off at 1:00 a.m., on 5:00 a.m. to sunrise. |   |   |   |   |   |   |   |   |
| 2. Circuit 1-3 VA includes the existing Lot F metal halide luminaires (6 at 458 W) and 8 Walk 3 path lights at 30 W (2019). The path lights have no controls of their own and are to stay on TS-1. |   |   |   |   |   |   |   |   |
| 3. Maximum recorded demand 54 A (30-day recorder, 10/2025). |   |   |   |   |   |   |   |   |

## Porter\_energy\_memo\_2026-02-20.docx

[Open the file](inputs/Porter_energy_memo_2026-02-20.docx) · Word document, 37 KB

#### Porter Building Energy Consulting

Glendale, California

**MEMORANDUM**

To: Rachel Mills, Elysian Hills College  
Copy: Frank Morales, PE  
From: Liam Porter, CEA  
Date: February 20, 2026  
Re: FP-2611 Lot F lighting, plan check B25-07714: outdoor lighting power and CALGreen

The permit application was accepted for plan check on December 18, 2025. The project is therefore reviewed under the 2022 California Energy Code, the 2022 California Electrical Code and 2022 CALGreen, each with City of Los Angeles amendments.

Outdoor lighting power. The site is in Outdoor Lighting Zone 3. I have taken the general hardscape allowance for the Lot F paving and its adjoining planters. The allowance for all new luminaires lighting Lot F is 575 W. It may not be traded with the building or with other lots. Please count full rated input watts, whatever trim or schedule is set. The Walk 3 path lights are existing, unaltered and are not counted.

CALGreen light pollution, Section 5.106.8. The limits that apply in Lighting Zone 3 are below. Distances are from the pole to the property line, in mounting heights (MH). They apply to the rating of the luminaire as ordered. The east property line is the only one near enough to matter.

| Distance to property line | Maximum backlight, where the back of the luminaire faces the line | Maximum glare, where the front faces the line |
|---------------------------|-------------------------------------------------------------------|-----------------------------------------------|
| More than 2 MH            | No limit                                                          | G3                                            |
| 1 to 2 MH                 | B4                                                                | G1                                            |
| 0.5 to 1 MH               | B3                                                                | G1                                            |
| Less than 0.5 MH          | B1                                                                | G0                                            |

Uplight is U0 at all distances.

Forms. I will prepare NRCC-LTO-E from your luminaire schedule and sequence of operation. The mandatory requirements of Sections 130.2 and 130.5 are to be met by the design and shown on the drawings. I have not reviewed them, as I have not seen a layout.

Please send the schedule when it is ready. Two working days is enough for the form.

Liam Porter

## ZA-2025-2297-CU-PA1\_determination.pdf

[Open the file](inputs/ZA-2025-2297-CU-PA1_determination.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CASE NO. ZA-2025-2297-CU-PA1
Page 1
OFFICE OF ZONING ADMINISTRATION
CITY OF LOS ANGELES
October 21, 2025
Elysian Hills College (A)(O)
Attn: Carol Henry, Community and Government Relations
1480 Amador Terrace
Los Angeles, CA 90012
CASE NO. ZA-2025-2297-CU-PA1
PLAN APPROVAL, LOT F (LOWER EAST LOT)
1480 North Amador Terrace
Zone: [Q]R3-1 (campus); R1-1 (adjoining, east)
Related case: ZA-1986-0412-CU
Pursuant to Los Angeles Municipal Code Section 12.24-M, I hereby APPROVE a Plan Approval to permit the
continued use and improvement of an existing 89-space surface parking lot in conjunction with a private
college, upon the following additional terms and conditions:
CONDITIONS OF APPROVAL
1.  All other use, height and area regulations of the Municipal Code and all other applicable government and
regulatory agencies shall be strictly complied with in the development and use of the property, except as
such regulations are herein specifically varied or required.
2.  The use and development of the property shall be in substantial conformance with the plot plan submitted
with the application and marked Exhibit "A", except as may be revised as a result of this action.
3.  The authorized use shall be conducted at all times with due regard for the character of the surrounding
district, and the right is reserved to the Zoning Administrator to impose additional corrective conditions if,
in the Administrator's opinion, such conditions are proven necessary for the protection of persons in the
neighborhood or occupants of adjacent property.
4.  All graffiti on the site shall be removed or painted over to match the color of the surface to which it is
applied within 24 hours of its occurrence.
5.  A copy of the first page of this grant and all conditions shall be printed on the building plans submitted to
the Department of Building and Safety for purposes of having a building permit issued.
6.  Parking. Lot F shall provide not fewer than 89 striped spaces, including accessible spaces as required by
Building and Safety. No space shall be removed, shortened or narrowed for the placement of equipment.
7.  Access. Vehicular access shall be from the Service Road and North Campus Drive only. No pedestrian or
vehicular gate shall be opened in the easterly fence.
8.  Events. The lot shall not be used for assembly, amplified sound, film production basecamp or storage.
9.  Trees. The coast live oak identified as T-1 in Arborist Report AR-25-31 shall be retained. The tree
protection zone shown on Exhibit "A" shall be observed for the life of the grant.
10.  Landscape. The easterly planter shall be maintained with drought-tolerant shrubs not exceeding 42 inches
in height. No new trees shall be planted in the easterly planter without the written agreement of the
adjoining owner.
11.  Maintenance. Leaf blowers, sweepers and similar equipment shall not be operated in Lot F before 8:00
a.m. or after 6:00 p.m., nor on Sundays.

--- page 2 of 2 ---
CASE NO. ZA-2025-2297-CU-PA1
Page 2
Elysian Hills College, Lot F
12.  Lighting. Existing lighting in Lot F shall be removed before any new lighting is energized. New lighting
shall comply with the following:
(a)  No pole, luminaire or attachment shall exceed 23 feet in height, measured from the adjacent finished
grade and including any exposed foundation.
(b)  Luminaires shall be fully shielded, mounted level, and emit no light above the horizontal. The
correlated color temperature shall not exceed 2,700 K.
(c)  The vertical illuminance received at the center of any window of a dwelling on the adjoining R1 lots,
in the plane of the glazing, from all exterior lighting on the College property combined, shall at no
time exceed 0.2 foot-candle.
(d)  Between 10:00 p.m. and 6:00 a.m. the total power drawn by the luminaires lighting Lot F shall not
exceed 50 percent of their total installed power, whether or not the lot is occupied.
(e)  No luminaire shall be used for advertising, security strobe or decorative effect.
(f)  Within 60 days of energizing the new lighting, the College shall submit measurements at the
windows identified in its survey demonstrating compliance with Condition 12(c).
13.  Monitoring. A telephone number for complaints shall be posted at the Service Road entrance. The
College shall keep a log of complaints and responses, to be furnished to the Zoning Administrator on
request.
14.  Construction hours. Exterior construction shall be limited to 8:00 a.m. to 5:00 p.m., Monday through
Friday. Drilling of foundations within 60 feet of the easterly property line shall be preceded by 72 hours'
written notice to the adjoining residents.
15.  Review. Not sooner than 12 months nor later than 18 months after the issuance of a certificate of
completion, the applicant shall file for a review of compliance with these conditions.
16.  Indemnification. The applicant shall defend, indemnify and hold harmless the City from any and all
actions against the City relating to or arising out of this approval.
FINDINGS (EXTRACT)
At the public hearing of September 9, 2025, five residents of the adjoining R1 lots testified that the existing
30-foot poles in Lot F light their bedrooms and that the fixtures have been on until 1:00 a.m. The applicant's
representative stated that the College would lower the poles, use warmer lamps and shield the fixtures nearest
the fence. The applicant submitted that the lot serves evening classes and the library, which close at midnight,
and that a lot that is wholly dark would not be acceptable to Campus Safety.
The conditions on height, color and light received at windows are necessary for the required finding that the use
will be compatible with and not adversely affect adjacent properties. The applicant's request for a 30-foot limit
was considered and is denied. Reduced power after 10:00 p.m. was offered by the applicant and accepted by the
residents present.
The Zoning Administrator's determination in this matter will become effective after November 5, 2025, unless
an appeal therefrom is filed with the City Planning Department. (No appeal was filed. C. Henry, 11/10/25)
LAUREN BISHOP
Associate Zoning Administrator
cc: Adjoining property owners; Building and Safety, plan check
```
