# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VMR-Net\_Figures\_2026-04.xlsx

[Open the file](output/VMR-Net_Figures_2026-04.xlsx) · Excel workbook, 284 KB

**Sheet: Read me**

| VMR-Net figures, April 2026 |   |   |
|---|---|---|
| Backs the tables in the April 2026 system report. |   |   |
| Sheet | What it holds |   |
| Summary | Section 1 table, with February and March |   |
| Customer use | Section 6 table, with account numbers and March figures. Use this one for customer usage. |   |
| Talkgroup use | The same usage split by talkgroup |   |
| Site activity | Section 2 table |   |
| Daily calls | Figure 1 |   |
| Busy hour | Section 3 table and figure 2 |   |
| Signal Hill | Queueing with and without the RPT 3 days, and the fourth repeater what-if. Figure 3. Queueing by hour of day. |   |
| Availability | Section 4 tables, with the alarm number and log number for every event |   |
| Backhaul | Section 5 table |   |
| Trend | Section 7 table |   |
| Data ... (four grey tabs) | The April exports, unchanged. The site hourly tab has one added column, WORKDAY. |   |
| How to read it |   |   |
| Every April figure is a live formula back to the data tabs. Figures in blue are typed in, from the March report or worked outside the sheet. |   |   |
| Orange shading marks a missed target, a fault, or a customer over fair use. |   |   |
| Definitions are the ones in section 9 of the report, the same as March. |   |   |
| Radio counts, voice slots, commissioned RSL and talkgroup owners are from the system data book, rev 14. |   |   |
| Checks |   |   |
| Calls | Talkgroup export total equals the customer total | OK |
| Calls | Daily total equals the customer total | OK |
| Airtime | Talkgroup export total equals the customer total | OK |
| Site data | 3,600 rows: 5 sites x 30 days x 24 hours | OK |
| Site data | Granted plus timed out equals call requests | OK |
| Availability | Every site down and site trunking alarm is listed | OK |
| Working days | 22 in April | OK |

**Sheet: Summary**

| Month at a glance (report section 1) |   |   |   |   |   |
|---|---|---|---|---|---|
| February and March (blue) are typed in from the March report. April is calculated. |   |   |   |   |   |
| Measure | Target | February | March | April | April on target? |
| Calls |   | 400912 | 440837 | 463572 |   |
| Airtime, hours |   | 1024.6 | 1127.2 | 1183.88 |   |
| Site channel-hours |   | 1519.3 | 1659.8 | 1737.81 |   |
| Worst busy hour queueing (Signal Hill) | 5% or less | 0.029 | 0.04 | 0.0994 | No |
| Site availability, five-site average | 99.9% each site | 0.9998 | 0.9999 | 0.9994 |   |
| Sites below 99.9% | 0 | 0 | 0 | 1 | No |
| Wide-area availability, five-site average | 99.8% each site | 0.9995 | 0.9998 | 0.9987 |   |
| Sites below 99.8% | 0 | 0 | 0 | 2 | No |
| Changes since March |   |   |   |   |   |
| Calls |   |   |   | 0.0516 |   |
| Airtime |   |   |   | 0.0503 |   |
| Extra calls, all customers |   |   |   | 22735 |   |
| Extra calls, Cabrillo |   |   |   | 16406 |   |

**Sheet: Customer use**

| Customer use, April 2026 (report section 6) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each call counted once. Minutes per radio uses contracted radios at April 30. Fair use is 60 minutes a radio. March airtime (blue) is from the March report. |   |   |   |   |   |   |   |   |   |   |
| Account | Customer | Radios, Apr 30 | Calls | Airtime, h | Share of airtime | Min per radio | Over 60? | March calls | March airtime, h | Change in airtime, h |
| C-1004 | Los Feliz Tow &amp; Recovery | 96 | 27472 | 70.0153 | 0.0591 | 43.7595 |   | 26936 | 69 | 1.0153 |
| C-1009 | Crescenta Mutual Water Co. | 38 | 6103 | 15.8322 | 0.0134 | 24.9982 |   | 5953 | 15.3 | 0.5322 |
| C-1012 | San Gabriel Valley Ready Mix | 174 | 46468 | 118.615 | 0.1002 | 40.9018 |   | 44963 | 114.9 | 3.7153 |
| C-1017 | Westlake Security Patrol | 122 | 58178 | 148.605 | 0.1255 | 73.0843 | Over | 55850 | 143.2 | 5.4047 |
| C-1021 | Chatsworth School Bus Lines | 212 | 31967 | 81.6092 | 0.0689 | 23.0969 |   | 33217 | 84.8 | -3.1908 |
| C-1023 | Pacific Rim Waste Haulers | 188 | 44056 | 112.389 | 0.0949 | 35.869 |   | 42504 | 109 | 3.3894 |
| C-1026 | Arroyo Medical Transport | 134 | 39936 | 101.689 | 0.0859 | 45.5325 |   | 40095 | 102.3 | -0.6108 |
| C-1030 | Cabrillo Harbor Drayage | 212 | 64032 | 164.079 | 0.1386 | 46.4376 |   | 47626 | 121.5 | 42.5794 |
| C-1031 | Terminal Island Crane &amp; Rigging | 84 | 29670 | 75.8908 | 0.0641 | 54.2077 |   | 29299 | 74.7 | 1.1908 |
| C-1034 | Long Beach Yard Services | 116 | 41083 | 104.863 | 0.0886 | 54.2397 |   | 40538 | 103.4 | 1.4633 |
| C-1037 | Anaheim Hills Landscape | 142 | 25185 | 64.2858 | 0.0543 | 27.163 |   | 24705 | 63.3 | 0.9858 |
| C-1038 | Canyon Crest Golf &amp; Grounds | 52 | 10556 | 26.9531 | 0.0228 | 31.0997 |   | 10473 | 26.8 | 0.1531 |
| C-1040 | Glassell Park Courier | 88 | 22870 | 58.375 | 0.0493 | 39.8011 |   | 22485 | 57.5 | 0.875 |
| C-1042 | Topanga Event Productions | 64 | 13755 | 34.8614 | 0.0294 | 32.6826 |   | 13838 | 35.5 | -0.6386 |
| VMR | VMR shop / test | 16 | 2241 | 5.82 | 0.0049 | 21.825 |   | 2355 | 6.1 | -0.28 |
| Total |   | 1738 | 463572 | 1183.88 | 1 | 40.8706 |   | 440837 | 1127.2 | 56.6842 |
| Cabrillo had 148 radios through April 5 and 212 from April 6. Minutes per radio uses 212, the count at month end. |   |   |   |   |   |   |   |   |   |   |
| Chatsworth buses were not running March 30 to April 3 (spring break). |   |   |   |   |   |   |   |   |   |   |
| March airtime total is as published. The rounded customer figures add to 1,127.3. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Talkgroup use**

| Talkgroup use, April 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Detail behind Customer use. Retired talkgroups had no traffic and are left out. |   |   |   |   |   |   |   |
| TGID | Alias | Account | Customer | Calls | Airtime, h | Sec per call | Days with calls |
| 1101 | LFT DISP | C-1004 | Los Feliz Tow &amp; Recovery | 17116 | 43.5497 | 9.1598 | 30 |
| 1102 | LFT HVY | C-1004 | Los Feliz Tow &amp; Recovery | 6890 | 17.6489 | 9.2215 | 30 |
| 1103 | LFT IMPOUND | C-1004 | Los Feliz Tow &amp; Recovery | 3466 | 8.8167 | 9.1575 | 30 |
| 1201 | CMW OPS | C-1009 | Crescenta Mutual Water Co. | 4944 | 12.8728 | 9.3734 | 30 |
| 1202 | CMW PUMP | C-1009 | Crescenta Mutual Water Co. | 1159 | 2.9594 | 9.1924 | 30 |
| 1301 | SGV DISP 1 | C-1012 | San Gabriel Valley Ready Mix | 20019 | 51.1044 | 9.1901 | 26 |
| 1302 | SGV DISP 2 | C-1012 | San Gabriel Valley Ready Mix | 15927 | 40.4664 | 9.1467 | 26 |
| 1303 | SGV PLANT | C-1012 | San Gabriel Valley Ready Mix | 8082 | 20.8047 | 9.2671 | 26 |
| 1304 | SGV QC | C-1012 | San Gabriel Valley Ready Mix | 2440 | 6.2397 | 9.2061 | 26 |
| 1401 | WSP DISP | C-1017 | Westlake Security Patrol | 30610 | 78.4281 | 9.2238 | 30 |
| 1402 | WSP DTLA | C-1017 | Westlake Security Patrol | 18354 | 46.6686 | 9.1537 | 30 |
| 1403 | WSP SUPV | C-1017 | Westlake Security Patrol | 6195 | 15.7003 | 9.1236 | 30 |
| 1404 | WSP EVENT | C-1017 | Westlake Security Patrol | 3019 | 7.8078 | 9.3104 | 30 |
| 1501 | CSB NORTH | C-1021 | Chatsworth School Bus Lines | 15024 | 38.5186 | 9.2297 | 26 |
| 1502 | CSB SOUTH | C-1021 | Chatsworth School Bus Lines | 13128 | 33.2836 | 9.1271 | 26 |
| 1503 | CSB SHOP | C-1021 | Chatsworth School Bus Lines | 3712 | 9.555 | 9.2667 | 26 |
| 1504 | CSB EMERG | C-1021 | Chatsworth School Bus Lines | 103 | 0.2519 | 8.8058 | 21 |
| 1601 | PRW EAST | C-1023 | Pacific Rim Waste Haulers | 15352 | 38.995 | 9.1442 | 30 |
| 1602 | PRW WEST | C-1023 | Pacific Rim Waste Haulers | 15581 | 39.7275 | 9.1791 | 30 |
| 1603 | PRW ROLLOFF | C-1023 | Pacific Rim Waste Haulers | 7727 | 19.7011 | 9.1787 | 30 |
| 1604 | PRW MRF | C-1023 | Pacific Rim Waste Haulers | 5396 | 13.9658 | 9.3175 | 30 |
| 1701 | AMT DISP A | C-1026 | Arroyo Medical Transport | 18220 | 46.055 | 9.0998 | 30 |
| 1702 | AMT DISP B | C-1026 | Arroyo Medical Transport | 14457 | 37.1161 | 9.2424 | 30 |
| 1703 | AMT WHEELCH | C-1026 | Arroyo Medical Transport | 7259 | 18.5181 | 9.1838 | 30 |
| 1801 | GPC DISP | C-1040 | Glassell Park Courier | 16412 | 41.7203 | 9.1514 | 26 |
| 1802 | GPC RUSH | C-1040 | Glassell Park Courier | 6458 | 16.6547 | 9.2841 | 26 |
| 1901 | TEP OPS | C-1042 | Topanga Event Productions | 6642 | 16.8144 | 9.1135 | 30 |
| 1902 | TEP STAGE | C-1042 | Topanga Event Productions | 4426 | 11.4183 | 9.2874 | 30 |
| 1903 | TEP PARKING | C-1042 | Topanga Event Productions | 2687 | 6.6286 | 8.8809 | 30 |
| 3101 | CHD PIER A | C-1030 | Cabrillo Harbor Drayage | 16576 | 42.3683 | 9.2016 | 30 |
| 3102 | CHD PIER B | C-1030 | Cabrillo Harbor Drayage | 13064 | 33.5756 | 9.2523 | 30 |
| 3103 | CHD YARD | C-1030 | Cabrillo Harbor Drayage | 9765 | 24.8336 | 9.1552 | 30 |
| 3104 | CHD ICTF | C-1030 | Cabrillo Harbor Drayage | 6637 | 17.1089 | 9.2801 | 30 |
| 3105 | CHD SUPV | C-1030 | Cabrillo Harbor Drayage | 1991 | 5.2164 | 9.4319 | 30 |
| 3107 | CHD INLAND 1 | C-1030 | Cabrillo Harbor Drayage | 9416 | 24.3653 | 9.3155 | 25 |
| 3108 | CHD INLAND 2 | C-1030 | Cabrillo Harbor Drayage | 6583 | 16.6114 | 9.0842 | 25 |
| 3201 | TIC LIFT 1 | C-1031 | Terminal Island Crane &amp; Rigging | 13234 | 33.8414 | 9.2058 | 30 |
| 3202 | TIC LIFT 2 | C-1031 | Terminal Island Crane &amp; Rigging | 9815 | 25.1486 | 9.2241 | 30 |
| 3203 | TIC YARD | C-1031 | Terminal Island Crane &amp; Rigging | 6621 | 16.9008 | 9.1894 | 30 |
| 3301 | LBY HOSTLER | C-1034 | Long Beach Yard Services | 25487 | 65.2519 | 9.2167 | 30 |
| 3302 | LBY GATE | C-1034 | Long Beach Yard Services | 10541 | 26.7022 | 9.1194 | 30 |
| 3303 | LBY SHOP | C-1034 | Long Beach Yard Services | 5055 | 12.9092 | 9.1935 | 30 |
| 4101 | AHL CREWS N | C-1037 | Anaheim Hills Landscape | 10690 | 27.3247 | 9.202 | 26 |
| 4102 | AHL CREWS S | C-1037 | Anaheim Hills Landscape | 10962 | 27.93 | 9.1724 | 26 |
| 4103 | AHL IRRIG | C-1037 | Anaheim Hills Landscape | 3533 | 9.0311 | 9.2024 | 26 |
| 4201 | CCG GROUNDS | C-1038 | Canyon Crest Golf &amp; Grounds | 6317 | 16.0939 | 9.1718 | 30 |
| 4202 | CCG STARTER | C-1038 | Canyon Crest Golf &amp; Grounds | 4239 | 10.8592 | 9.2222 | 30 |
| 9001 | VMR SHOP | VMR | VMR shop / test | 1223 | 3.2083 | 9.444 | 27 |
| 9002 | VMR FIELD | VMR | VMR shop / test | 815 | 2.0533 | 9.0699 | 25 |
| 9099 | VMR TEST | VMR | VMR shop / test | 203 | 0.5583 | 9.9015 | 24 |
| Total |   |   |   | 463572 | 1183.88 | 9.1938 |   |
| 3107 and 3108 are the Cabrillo inland division, opened April 6. |   |   |   |   |   |   |   |

**Sheet: Site activity**

| Site activity (report section 2) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A call carried by more than one site counts at each, so totals are higher than the system figures. |   |   |   |   |   |   |
| Site | Site ID | Call requests | Channel-hours | Share of channel-hours | Peak slots in use | Voice slots built |
| Mt. Lukens | LUK | 234803 | 598.66 | 0.3445 | 7 | 7 |
| Verdugo Peak | VER | 123289 | 314.693 | 0.1811 | 5 | 5 |
| Oat Mountain | OAT | 73551 | 187.709 | 0.108 | 5 | 5 |
| Signal Hill | SIG | 174577 | 446.306 | 0.2568 | 5 | 5 |
| Santiago Peak | STG | 74513 | 190.44 | 0.1096 | 5 | 5 |
| Total |   | 680733 | 1737.81 | 1 |   | 27 |

**Sheet: Daily calls**

| Calls per day (report figure 1) |   |   |   |   |
|---|---|---|---|---|
| Date | Day | Working day | Calls | Airtime, h |
| 2026-04-01 | Wed | 1 | 16571 | 42.2942 |
| 2026-04-02 | Thu | 1 | 16561 | 42.4711 |
| 2026-04-03 | Fri | 1 | 15160 | 38.7342 |
| 2026-04-04 | Sat | 0 | 8707 | 22.2347 |
| 2026-04-05 | Sun | 0 | 5148 | 13.2069 |
| 2026-04-06 | Mon | 1 | 19482 | 49.8378 |
| 2026-04-07 | Tue | 1 | 18817 | 48.2447 |
| 2026-04-08 | Wed | 1 | 19387 | 49.5097 |
| 2026-04-09 | Thu | 1 | 18653 | 47.7833 |
| 2026-04-10 | Fri | 1 | 18077 | 46.1164 |
| 2026-04-11 | Sat | 0 | 9287 | 23.7547 |
| 2026-04-12 | Sun | 0 | 4910 | 12.5844 |
| 2026-04-13 | Mon | 1 | 19338 | 49.2675 |
| 2026-04-14 | Tue | 1 | 18534 | 47.1467 |
| 2026-04-15 | Wed | 1 | 19484 | 49.6208 |
| 2026-04-16 | Thu | 1 | 18691 | 47.0992 |
| 2026-04-17 | Fri | 1 | 17613 | 45.245 |
| 2026-04-18 | Sat | 0 | 9227 | 23.3936 |
| 2026-04-19 | Sun | 0 | 5313 | 13.7003 |
| 2026-04-20 | Mon | 1 | 18905 | 48.4667 |
| 2026-04-21 | Tue | 1 | 18929 | 48.2508 |
| 2026-04-22 | Wed | 1 | 18942 | 48.7581 |
| 2026-04-23 | Thu | 1 | 18802 | 47.9853 |
| 2026-04-24 | Fri | 1 | 17947 | 45.6903 |
| 2026-04-25 | Sat | 0 | 9394 | 23.8467 |
| 2026-04-26 | Sun | 0 | 5176 | 12.9256 |
| 2026-04-27 | Mon | 1 | 19912 | 50.4281 |
| 2026-04-28 | Tue | 1 | 19509 | 49.8481 |
| 2026-04-29 | Wed | 1 | 18419 | 47.4428 |
| 2026-04-30 | Thu | 1 | 18677 | 47.9967 |
| Total |   | 22 | 463572 | 1183.88 |

**Sheet: Busy hour**

| Busy hour and grade of service (report section 3, figure 2) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Busy hour is the clock hour with the highest average airtime over the 22 working days. |   |   |   |   |   |   |   |   |   |   |   |
| Table |   |   |   |   |   |   |   |   |   |   |   |
| Site | Site ID | Voice slots | Busy hour | Erlangs | Slot use | Busy hour requests | Queued calls | Queued | Avg wait, queued calls, s | Longest wait, month, s | Timed out, month |
| Mt. Lukens | LUK | 7 | 10 | 2.1474 | 0.3068 | 18717 | 114 | 0.0061 | 1.3737 | 9.9 | 0 |
| Verdugo Peak | VER | 5 | 14 | 1.099 | 0.2198 | 9609 | 96 | 0.01 | 1.9271 | 7.9 | 0 |
| Oat Mountain | OAT | 5 | 14 | 0.9017 | 0.1803 | 7843 | 27 | 0.0034 | 2.0259 | 4.9 | 0 |
| Signal Hill | SIG | 5 | 10 | 2.0112 | 0.4022 | 17351 | 1724 | 0.0994 | 3.7342 | 15 | 73 |
| Santiago Peak | STG | 5 | 10 | 0.9147 | 0.1829 | 8000 | 11 | 0.0014 | 1.1455 | 5.3 | 0 |
| Shaded: over the 5% queueing limit. |   |   |   |   |   |   |   |   |   |   |   |
| Average Erlangs by hour, working days (airtime seconds / 3,600 / working days) |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Mt. Lukens | Verdugo Peak | Oat Mountain | Signal Hill | Santiago Peak |   |   |   |   |   |   |
| 0 | 0.2799 | 0.1288 | 0.0226 | 0.0341 | 0 |   |   |   |   |   |   |
| 1 | 0.2371 | 0.1002 | 0.0207 | 0.0257 | 0 |   |   |   |   |   |   |
| 2 | 0.2102 | 0.0941 | 0.0197 | 0.0239 | 0 |   |   |   |   |   |   |
| 3 | 0.1902 | 0.0854 | 0.0158 | 0.0223 | 0 |   |   |   |   |   |   |
| 4 | 0.1518 | 0.0698 | 0.0122 | 0.0603 | 0.0068 |   |   |   |   |   |   |
| 5 | 0.3046 | 0.2313 | 0.2475 | 0.1962 | 0.0731 |   |   |   |   |   |   |
| 6 | 0.7554 | 0.6042 | 0.6964 | 0.5868 | 0.2391 |   |   |   |   |   |   |
| 7 | 1.4252 | 0.8736 | 0.787 | 1.2608 | 0.5605 |   |   |   |   |   |   |
| 8 | 1.7418 | 0.8749 | 0.5465 | 1.5635 | 0.7072 |   |   |   |   |   |   |
| 9 | 1.972 | 0.9162 | 0.4007 | 1.7985 | 0.8338 |   |   |   |   |   |   |
| 10 | 2.1474 | 0.9815 | 0.4333 | 2.0112 | 0.9147 |   |   |   |   |   |   |
| 11 | 1.9464 | 0.8761 | 0.3898 | 1.727 | 0.7994 |   |   |   |   |   |   |
| 12 | 1.496 | 0.7358 | 0.3978 | 1.1848 | 0.5791 |   |   |   |   |   |   |
| 13 | 1.7504 | 0.9297 | 0.6221 | 1.5615 | 0.7128 |   |   |   |   |   |   |
| 14 | 1.863 | 1.099 | 0.9017 | 1.6341 | 0.7694 |   |   |   |   |   |   |
| 15 | 1.6719 | 0.953 | 0.7109 | 1.4451 | 0.6429 |   |   |   |   |   |   |
| 16 | 1.3325 | 0.6774 | 0.439 | 1.1269 | 0.4861 |   |   |   |   |   |   |
| 17 | 0.9655 | 0.4838 | 0.2437 | 0.6979 | 0.2983 |   |   |   |   |   |   |
| 18 | 0.6265 | 0.301 | 0.1227 | 0.4993 | 0.1591 |   |   |   |   |   |   |
| 19 | 0.4984 | 0.2486 | 0.0918 | 0.3532 | 0.0889 |   |   |   |   |   |   |
| 20 | 0.448 | 0.2322 | 0.0852 | 0.2743 | 0.0599 |   |   |   |   |   |   |
| 21 | 0.382 | 0.2027 | 0.0647 | 0.1957 | 0.0206 |   |   |   |   |   |   |
| 22 | 0.3712 | 0.1739 | 0.0543 | 0.1338 | 0.0145 |   |   |   |   |   |   |
| 23 | 0.3282 | 0.1419 | 0.0333 | 0.0851 | 0.0067 |   |   |   |   |   |   |

**Sheet: Signal Hill**

| Signal Hill: is it the RPT 3 fault, or do we need RPT 4? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The 10:00 hour on every working day. RPT 3 was out April 14 08:51 to April 15 14:22, so both those busy hours had 3 voice slots, not 5. |   |   |   |   |   |   |   |   |   |
| Queueing at 10:00 by group of days |   |   |   |   |   |   |   |   |   |
| Working days | Days | Requests | Queued calls | Queued | Erlangs | Avg wait, queued, s | Timed out | Sec per call |   |
| All working days (the reported figure) | 22 | 17351 | 1724 | 0.0994 | 2.0112 | 3.7342 | 24 | 9.1801 |   |
| Without the RPT 3 days (Apr 14, 15) | 20 | 15707 | 988 | 0.0629 | 2.0118 | 2.5668 | 4 | 9.2219 |   |
| Apr 1 to 3, before the new radios | 3 | 2107 | 88 | 0.0418 | 1.8265 | 2.1148 | 0 | 9.3621 |   |
| From Apr 6, without the RPT 3 days | 17 | 13600 | 900 | 0.0662 | 2.0445 | 2.611 | 4 | 9.2002 |   |
| RPT 3 out (Apr 14, 15) | 2 | 1644 | 736 | 0.4477 | 2.0049 | 5.3014 | 20 | 8.7804 |   |
| What-if, Erlang C at the measured busy hour traffic |   |   |   |   |   |   |   |   |   |
| Case | Voice slots | Erlangs | Queued, Erlang C | Queued, measured | Avg wait, queued, Erlang C, s | Calls queued per busy hour | Traffic at the 5% limit, Erlangs |   |   |
| RPT 3 out | 3 | 2.0112 | 0.4497 | 0.4477 | 9.2837 | 354.665 | 0.79 |   |   |
| As built, 3 repeaters | 5 | 2.0112 | 0.0609 | 0.0629 | 3.0715 | 48.0447 | 1.91 |   |   |
| RPT 4 built, 4 repeaters | 7 | 2.0112 | 0.005 | not built | 1.8401 | 3.9096 | 3.19 |   |   |
| RPT 4 built, any one repeater out | 5 | 2.0112 | 0.0609 | not built | 3.0715 | 48.0447 | 1.91 |   |   |
| Erlang C: chance a call waits = P(N) / (P(N) + (1 - A/N) x P(0 to N-1)), Poisson terms with A Erlangs and N voice slots. Average wait = seconds per call / (N - A). |   |   |   |   |   |   |   |   |   |
| Traffic at the 5% limit (blue) was solved outside the sheet. To check one, put it in the Erlangs column and the result is 5.0%. |   |   |   |   |   |   |   |   |   |
| Signal Hill 10:00 hour, every working day (report figure 3) |   |   |   |   |   |   |   |   |   |
| Date | Requests | Queued calls | Queued | Airtime, s | Queue time, s | Timed out | Longest wait, s | Peak slots | Group |
| 2026-04-01 | 725 | 25 | 0.0345 | 6833 | 54.2 | 0 | 5.4 | 5 | Before |
| 2026-04-02 | 711 | 24 | 0.0338 | 6583 | 48.3 | 0 | 6.2 | 5 | Before |
| 2026-04-03 | 671 | 39 | 0.0581 | 6310 | 83.6 | 0 | 6.1 | 5 | Before |
| 2026-04-06 | 799 | 66 | 0.0826 | 7180 | 195.3 | 0 | 8.6 | 5 | After |
| 2026-04-07 | 799 | 39 | 0.0488 | 7436 | 104 | 0 | 5.2 | 5 | After |
| 2026-04-08 | 865 | 59 | 0.0682 | 7789 | 136 | 0 | 11 | 5 | After |
| 2026-04-09 | 783 | 65 | 0.083 | 7306 | 254.9 | 1 | 15 | 5 | After |
| 2026-04-10 | 789 | 51 | 0.0646 | 7153 | 128.6 | 0 | 9.7 | 5 | After |
| 2026-04-13 | 849 | 53 | 0.0624 | 7787 | 110.7 | 0 | 5.7 | 5 | After |
| 2026-04-14 | 832 | 385 | 0.4627 | 7263 | 1946.7 | 11 | 15 | 3 | Fault |
| 2026-04-15 | 812 | 351 | 0.4323 | 7172 | 1955.1 | 9 | 15 | 3 | Fault |
| 2026-04-16 | 821 | 59 | 0.0719 | 7381 | 146.3 | 0 | 11.4 | 5 | After |
| 2026-04-17 | 694 | 29 | 0.0418 | 6357 | 83.1 | 0 | 9 | 5 | After |
| 2026-04-20 | 846 | 71 | 0.0839 | 7840 | 267.5 | 3 | 15 | 5 | After |
| 2026-04-21 | 774 | 45 | 0.0581 | 7036 | 92.8 | 0 | 5.8 | 5 | After |
| 2026-04-22 | 809 | 51 | 0.063 | 7554 | 68.6 | 0 | 4.2 | 5 | After |
| 2026-04-23 | 757 | 45 | 0.0594 | 6944 | 88.6 | 0 | 6.7 | 5 | After |
| 2026-04-24 | 764 | 50 | 0.0654 | 7041 | 114 | 0 | 7.2 | 5 | After |
| 2026-04-27 | 895 | 74 | 0.0827 | 8303 | 191.4 | 0 | 7.3 | 5 | After |
| 2026-04-28 | 785 | 47 | 0.0599 | 7179 | 126.9 | 0 | 11.7 | 5 | After |
| 2026-04-29 | 780 | 42 | 0.0538 | 7296 | 58.5 | 0 | 3.5 | 5 | After |
| 2026-04-30 | 791 | 54 | 0.0683 | 7541 | 182.7 | 0 | 8.2 | 5 | After |
| Timed out calls, all hours |   |   |   |   |   |   |   |   |   |
| While RPT 3 was out (Apr 14 08:00 to Apr 15 14:59) | 69 |   |   |   |   |   |   |   |   |
| Rest of April | 4 |   |   |   |   |   |   |   |   |
| Queueing by hour of day, working days |   |   |   |   |   |   |   |   |   |
| Queued calls / requests at Signal Hill in each clock hour. Shaded: over 5%. The RPT 3 days are April 14 and 15. |   |   |   |   |   |   |   |   |   |
| Hour | All 22 working days | Without the RPT 3 days | From Apr 6, without the RPT 3 days |   |   |   |   |   |   |
| 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 1 | 0 | 0 | 0 |   |   |   |   |   |   |
| 2 | 0 | 0 | 0 |   |   |   |   |   |   |
| 3 | 0 | 0 | 0 |   |   |   |   |   |   |
| 4 | 0 | 0 | 0 |   |   |   |   |   |   |
| 5 | 0 | 0 | 0 |   |   |   |   |   |   |
| 6 | 0.0008 | 0 | 0 |   |   |   |   |   |   |
| 7 | 0.0161 | 0.011 | 0.0121 |   |   |   |   |   |   |
| 8 | 0.0342 | 0.0218 | 0.0234 |   |   |   |   |   |   |
| 9 | 0.0746 | 0.0389 | 0.0413 |   |   |   |   |   |   |
| 10 | 0.0994 | 0.0629 | 0.0662 |   |   |   |   |   |   |
| 11 | 0.0683 | 0.0363 | 0.0357 |   |   |   |   |   |   |
| 12 | 0.0207 | 0.0064 | 0.0063 |   |   |   |   |   |   |

… (11 more rows in the original file)

**Sheet: Availability**

| Availability (report section 4) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Times come from the NMS alarms by alarm number. Planned work with five working days of notice is taken out of the down time and out of the minutes. |   |   |   |   |   |   |   |   |
| Minutes in April | 43200 |   |   |   |   |   |   |   |
| Site | Site ID | Planned, min | Site down, min | Site trunking, min | Minutes counted | Site availability | Wide-area availability |   |
| Mt. Lukens | LUK | 0 | 0 | 0 | 43200 | 1 | 1 |   |
| Verdugo Peak | VER | 0 | 6.3 | 0 | 43200 | 0.9999 | 0.9999 |   |
| Oat Mountain | OAT | 0 | 131.367 | 0 | 43200 | 0.997 | 0.997 |   |
| Signal Hill | SIG | 0 | 0 | 18.2 | 43200 | 1 | 0.9996 |   |
| Santiago Peak | STG | 38.2667 | 0 | 117.567 | 43161.7 | 1 | 0.9973 |   |
| Five-site average |   |   |   |   |   | 0.9994 | 0.9987 |   |
| Target, each site |   |   |   |   |   | 0.999 | 0.998 |   |
| Sites below target |   |   |   |   |   | 1 | 2 |   |
| Santiago, hop fades only |   |   |   | 99.35 | 43161.7 |   | 0.9977 |   |
| Events |   |   |   |   |   |   |   |   |
| Site | Alarm no. | Site ID | Type | Raised | Cleared | Length, min | Log no. | What happened |
| Oat Mountain | 58262 | OAT | Down | 2026-04-09 17:42 | 2026-04-09 19:53 | 131.367 | SL-3322 | Wind took out utility power 13:05. Generator did not start. Site ran on batteries until they were flat. |
| Santiago Peak | 58283 | STG | Trunking | 2026-04-11 04:52 | 2026-04-11 05:11 | 19.4333 | SL-3324 | Signal Hill to Santiago hop faded before dawn. |
| Santiago Peak | 58290 | STG | Trunking | 2026-04-12 05:31 | 2026-04-12 05:58 | 27.75 | SL-3325 | Same hop, same cause. |
| Santiago Peak | 58354 | STG | Planned | 2026-04-19 01:14 | 2026-04-19 01:52 | 38.2667 | SL-3330 | Firmware 4.2.1 to 4.2.3. Customers emailed April 8, seven working days ahead. |
| Santiago Peak | 58372 | STG | Trunking | 2026-04-21 03:40 | 2026-04-21 04:14 | 34.5833 | SL-3331 | Signal Hill to Santiago hop faded before dawn. |
| Signal Hill | 58416 | SIG | Trunking | 2026-04-26 06:12 | 2026-04-26 06:30 | 18.2 | SL-3334 | Verdugo to Signal Hill modem card locked up, Signal Hill end. |
| Santiago Peak | 58417 | STG | Trunking | 2026-04-26 06:12 | 2026-04-26 06:30 | 18.2167 | SL-3334 | Same modem card. Santiago is reached through Signal Hill. |
| Verdugo Peak | 58428 | VER | Down | 2026-04-27 03:17 | 2026-04-27 03:24 | 6.3 | SL-3335 | Controller failed over to standby. Known bug in firmware 4.2.1. |
| Santiago Peak | 58437 | STG | Trunking | 2026-04-28 05:06 | 2026-04-28 05:24 | 17.5833 | SL-3336 | Signal Hill to Santiago hop faded before dawn. |
| Check: SITE DOWN and SITE TRUNKING alarms in the export |   |   |   |   |   | 9 | All listed |   |
| RPT 3 out at Signal Hill (alarm 58304, April 14 08:51 to April 15 14:22, 29.5 hours) is not site down. It shows up in queueing instead. |   |   |   |   |   |   |   |   |

**Sheet: Backhaul**

| Backhaul (report section 5) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| More than 3 dB below the commissioned level is reported as a fault. |   |   |   |   |   |   |   |   |   |   |
| Hop | Commissioned RSL, dBm | April median RSL, dBm | Difference, dB | ES | SES | UAS | Availability | Over 3 dB? | Rx threshold, dBm | Fade margin at April level, dB |
| H1 Office - Verdugo Peak | -36.6 | -36.95 | -0.35 | 18 | 2 | 0 | 1 |   | -71.5 | 34.55 |
| H2 Verdugo Peak - Mt. Lukens | -40.5 | -41 | -0.5 | 12 | 0 | 0 | 1 |   | -71.5 | 30.5 |
| H3 Verdugo Peak - Oat Mountain | -35.2 | -42.5 | -7.3 | 235 | 64 | 7862 | 0.997 | Fault | -73 | 30.5 |
| H4 Verdugo Peak - Signal Hill | -37.8 | -38.2 | -0.4 | 122 | 12 | 1064 | 0.9996 |   | -73 | 34.8 |
| H5 Signal Hill - Santiago Peak | -35.7 | -36 | -0.3 | 1237 | 228 | 5861 | 0.9977 |   | -73 | 37 |
| H3 before and after the wind on April 9 |   |   |   |   |   |   |   |   |   |   |
| Period | Median RSL, dBm | Difference, dB | Fade margin left, dB |   |   |   |   |   |   |   |
| Apr 1 to 8 | -35.6 | -0.4 | 37.4 |   |   |   |   |   |   |   |
| Apr 10 to 30 | -42.8 | -7.6 | 30.2 |   |   |   |   |   |   |   |
| H3 UAS is all on April 9, while Oat Mountain had no power (131 minutes). H4 UAS is the April 26 modem card lock-up. H5 UAS is the four pre-dawn fades. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trend**

| Six-month trend (report section 7) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| November to March (blue) are from the March report. |   |   |   |   |   |   |   |
| Month | Working days | Calls | Airtime, h | Signal Hill busy hour Erlangs | Signal Hill queued | Lowest site availability | Lowest wide-area availability |
| Nov 2025 | 18 | 366725 | 938.4 | 1.46 | 0.017 | 0.9996 | 0.9996 |
| Dec 2025 | 22 | 398046 | 1018.2 | 1.44 | 0.016 | 1 | 0.9994 |
| Jan 2026 | 21 | 405377 | 1036.5 | 1.57 | 0.023 | 0.9998 | 0.9998 |
| Feb 2026 | 20 | 400912 | 1024.6 | 1.66 | 0.029 | 0.9993 | 0.9991 |
| Mar 2026 | 22 | 440837 | 1127.2 | 1.76 | 0.04 | 0.9997 | 0.999 |
| Apr 2026 | 22 | 463572 | 1183.88 | 2.0112 | 0.0994 | 0.997 | 0.997 |

**Sheet: Data site hourly**

| NMS export: site\_traffic\_hourly\_2026-04.csv |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WORKDAY is added: 1 for Monday to Friday, no company holidays in April. |   |   |   |   |   |   |   |   |   |   |   |   |
| DATE | HOUR | SITE\_ID | SITE\_NAME | CALL\_REQ | GRANTED | QUEUED | TIMEOUT | QUEUE\_SEC | MAX\_WAIT\_S | AIRTIME\_S | PEAK\_CH | WORKDAY |
| 2026-04-01 | 0 | LUK | Mt. Lukens | 96 | 96 | 0 | 0 | 0 | 0 | 842 | 3 | 1 |
| 2026-04-01 | 0 | VER | Verdugo Peak | 43 | 43 | 0 | 0 | 0 | 0 | 396 | 2 | 1 |
| 2026-04-01 | 0 | OAT | Oat Mountain | 8 | 8 | 0 | 0 | 0 | 0 | 50 | 1 | 1 |
| 2026-04-01 | 0 | SIG | Signal Hill | 12 | 12 | 0 | 0 | 0 | 0 | 98 | 1 | 1 |
| 2026-04-01 | 0 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2026-04-01 | 1 | LUK | Mt. Lukens | 87 | 87 | 0 | 0 | 0 | 0 | 842 | 2 | 1 |
| 2026-04-01 | 1 | VER | Verdugo Peak | 40 | 40 | 0 | 0 | 0 | 0 | 349 | 2 | 1 |
| 2026-04-01 | 1 | OAT | Oat Mountain | 5 | 5 | 0 | 0 | 0 | 0 | 38 | 1 | 1 |
| 2026-04-01 | 1 | SIG | Signal Hill | 8 | 8 | 0 | 0 | 0 | 0 | 86 | 2 | 1 |
| 2026-04-01 | 1 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2026-04-01 | 2 | LUK | Mt. Lukens | 90 | 90 | 0 | 0 | 0 | 0 | 791 | 2 | 1 |
| 2026-04-01 | 2 | VER | Verdugo Peak | 36 | 36 | 0 | 0 | 0 | 0 | 306 | 2 | 1 |
| 2026-04-01 | 2 | OAT | Oat Mountain | 5 | 5 | 0 | 0 | 0 | 0 | 57 | 1 | 1 |
| 2026-04-01 | 2 | SIG | Signal Hill | 8 | 8 | 0 | 0 | 0 | 0 | 56 | 1 | 1 |
| 2026-04-01 | 2 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2026-04-01 | 3 | LUK | Mt. Lukens | 70 | 70 | 0 | 0 | 0 | 0 | 688 | 3 | 1 |
| 2026-04-01 | 3 | VER | Verdugo Peak | 31 | 31 | 0 | 0 | 0 | 0 | 333 | 3 | 1 |
| 2026-04-01 | 3 | OAT | Oat Mountain | 7 | 7 | 0 | 0 | 0 | 0 | 95 | 1 | 1 |
| 2026-04-01 | 3 | SIG | Signal Hill | 6 | 6 | 0 | 0 | 0 | 0 | 71 | 1 | 1 |
| 2026-04-01 | 3 | STG | Santiago Peak | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2026-04-01 | 4 | LUK | Mt. Lukens | 67 | 67 | 0 | 0 | 0 | 0 | 647 | 2 | 1 |
| 2026-04-01 | 4 | VER | Verdugo Peak | 32 | 32 | 0 | 0 | 0 | 0 | 284 | 2 | 1 |
| 2026-04-01 | 4 | OAT | Oat Mountain | 3 | 3 | 0 | 0 | 0 | 0 | 31 | 1 | 1 |
| 2026-04-01 | 4 | SIG | Signal Hill | 25 | 25 | 0 | 0 | 0 | 0 | 228 | 1 | 1 |
| 2026-04-01 | 4 | STG | Santiago Peak | 1 | 1 | 0 | 0 | 0 | 0 | 13 | 1 | 1 |
| 2026-04-01 | 5 | LUK | Mt. Lukens | 119 | 119 | 0 | 0 | 0 | 0 | 982 | 3 | 1 |
| 2026-04-01 | 5 | VER | Verdugo Peak | 58 | 58 | 0 | 0 | 0 | 0 | 517 | 2 | 1 |
| 2026-04-01 | 5 | OAT | Oat Mountain | 14 | 14 | 0 | 0 | 0 | 0 | 104 | 1 | 1 |
| 2026-04-01 | 5 | SIG | Signal Hill | 77 | 77 | 0 | 0 | 0 | 0 | 657 | 2 | 1 |
| 2026-04-01 | 5 | STG | Santiago Peak | 25 | 25 | 0 | 0 | 0 | 0 | 224 | 2 | 1 |
| 2026-04-01 | 6 | LUK | Mt. Lukens | 283 | 283 | 0 | 0 | 0 | 0 | 2546 | 5 | 1 |
| 2026-04-01 | 6 | VER | Verdugo Peak | 104 | 104 | 0 | 0 | 0 | 0 | 871 | 2 | 1 |
| 2026-04-01 | 6 | OAT | Oat Mountain | 47 | 47 | 0 | 0 | 0 | 0 | 426 | 2 | 1 |
| 2026-04-01 | 6 | SIG | Signal Hill | 210 | 210 | 0 | 0 | 0 | 0 | 2003 | 4 | 1 |
| 2026-04-01 | 6 | STG | Santiago Peak | 86 | 86 | 0 | 0 | 0 | 0 | 747 | 3 | 1 |
| 2026-04-01 | 7 | LUK | Mt. Lukens | 492 | 492 | 3 | 0 | 4.4 | 2 | 4632 | 7 | 1 |
| 2026-04-01 | 7 | VER | Verdugo Peak | 206 | 206 | 0 | 0 | 0 | 0 | 1952 | 5 | 1 |
| 2026-04-01 | 7 | OAT | Oat Mountain | 68 | 68 | 0 | 0 | 0 | 0 | 720 | 3 | 1 |
| 2026-04-01 | 7 | SIG | Signal Hill | 448 | 448 | 3 | 0 | 6.2 | 3.7 | 4251 | 5 | 1 |
| 2026-04-01 | 7 | STG | Santiago Peak | 184 | 184 | 0 | 0 | 0 | 0 | 1637 | 5 | 1 |
| 2026-04-01 | 8 | LUK | Mt. Lukens | 671 | 671 | 0 | 0 | 0 | 0 | 5995 | 7 | 1 |
| 2026-04-01 | 8 | VER | Verdugo Peak | 296 | 296 | 0 | 0 | 0 | 0 | 2600 | 4 | 1 |
| 2026-04-01 | 8 | OAT | Oat Mountain | 102 | 102 | 0 | 0 | 0 | 0 | 916 | 3 | 1 |
| 2026-04-01 | 8 | SIG | Signal Hill | 532 | 532 | 10 | 0 | 24.8 | 5.4 | 4933 | 5 | 1 |
| 2026-04-01 | 8 | STG | Santiago Peak | 264 | 264 | 0 | 0 | 0 | 0 | 2218 | 4 | 1 |
| 2026-04-01 | 9 | LUK | Mt. Lukens | 780 | 780 | 5 | 0 | 8.5 | 4.4 | 7216 | 7 | 1 |
| 2026-04-01 | 9 | VER | Verdugo Peak | 356 | 356 | 1 | 0 | 1.8 | 1.8 | 3262 | 5 | 1 |
| 2026-04-01 | 9 | OAT | Oat Mountain | 130 | 130 | 0 | 0 | 0 | 0 | 1223 | 3 | 1 |
| 2026-04-01 | 9 | SIG | Signal Hill | 635 | 635 | 7 | 0 | 5.2 | 1.5 | 5735 | 5 | 1 |
| 2026-04-01 | 9 | STG | Santiago Peak | 310 | 310 | 1 | 0 | 0.4 | 0.4 | 2726 | 5 | 1 |
| 2026-04-01 | 10 | LUK | Mt. Lukens | 875 | 875 | 4 | 0 | 5.4 | 3.6 | 8283 | 7 | 1 |
| 2026-04-01 | 10 | VER | Verdugo Peak | 381 | 381 | 1 | 0 | 0.5 | 0.5 | 3504 | 5 | 1 |
| 2026-04-01 | 10 | OAT | Oat Mountain | 147 | 147 | 0 | 0 | 0 | 0 | 1460 | 4 | 1 |
| 2026-04-01 | 10 | SIG | Signal Hill | 725 | 725 | 25 | 0 | 54.2 | 5.4 | 6833 | 5 | 1 |
| 2026-04-01 | 10 | STG | Santiago Peak | 348 | 348 | 1 | 0 | 0 | 0 | 3323 | 5 | 1 |
| 2026-04-01 | 11 | LUK | Mt. Lukens | 826 | 826 | 6 | 0 | 9.4 | 3.2 | 7640 | 7 | 1 |
| 2026-04-01 | 11 | VER | Verdugo Peak | 332 | 332 | 0 | 0 | 0 | 0 | 3087 | 5 | 1 |

… (3,543 more rows in the original file)

… (3 more sheets in the original file: Data talkgroup, Data microwave, Data alarms)

## VMR-Net\_System\_Report\_2026-04.docx

[Open the file](output/VMR-Net_System_Report_2026-04.docx) · Word document, 219 KB

**April 2026**

To: Bernice Meyer, Bobby Hart  
Cc: Adaeze Fields, Pedro Soto  
From: Network systems  
Date: May 6, 2026

#### 1. Month at a glance

Three sites missed a target in April.

- **Signal Hill needs the fourth repeater.** 9.9% of busy hour calls had to wait, against a 5% limit. Without the RPT 3 fault it would have been 6.3%, still over. With RPT 4 built, about 0.5%.

- **Oat Mountain was off the air for 2 hours 11 minutes on April 9.** Utility power failed in high wind and the generator did not start. The generator is fixed. The microwave dish still needs re-aiming.

- **Santiago Peak was cut off from the rest of the network for 118 minutes** over five mornings, four of them hop fades. It kept working locally but missed the 99.8% wide-area target.

Calls were up 5.2% on March, with the same 22 working days. Cabrillo made 16,406 of the 22,735 extra calls.

| **Measure**                               | **Target**      | **February** | **March** | **April** |
|-------------------------------------------|-----------------|--------------|-----------|-----------|
| Calls                                     |                 | 400,912      | 440,837   | 463,572   |
| Airtime, hours                            |                 | 1,024.6      | 1,127.2   | 1,183.9   |
| Site channel-hours                        |                 | 1,519.3      | 1,659.8   | 1,737.8   |
| Worst busy hour queueing (Signal Hill)    | 5% or less      | 2.9%         | 4.0%      | **9.9%**  |
| Site availability, five-site average      | 99.9% each site | 99.982%      | 99.994%   | 99.936%   |
| Sites below 99.9%                         | 0               | 0            | 0         | **1**     |
| Wide-area availability, five-site average | 99.8% each site | 99.954%      | 99.975%   | 99.873%   |
| Sites below 99.8%                         | 0               | 0            | 0         | **2**     |

#### 2. System activity

Users made 463,572 calls totaling 1,183.9 hours of airtime, an average of 9.2 seconds a call. Many calls go out over more than one site, so the site figures below add up to more than the system figures.

| **Site**      | **Call requests** | **Channel-hours** | **Share of channel-hours** | **Peak slots in use** |
|---------------|-------------------|-------------------|----------------------------|-----------------------|
| Mt. Lukens    | 234,803           | 598.7             | 34.4%                      | 7 of 7                |
| Verdugo Peak  | 123,289           | 314.7             | 18.1%                      | 5 of 5                |
| Oat Mountain  | 73,551            | 187.7             | 10.8%                      | 5 of 5                |
| Signal Hill   | 174,577           | 446.3             | 25.7%                      | 5 of 5                |
| Santiago Peak | 74,513            | 190.4             | 11.0%                      | 5 of 5                |
| **Total**     | **680,733**       | **1,737.8**       | **100.0%**                 |                       |

(picture: Bar chart of calls per day in April 2026)

*Figure 1. Calls per day.*

#### 3. Busy hour and grade of service

Signal Hill was over the 5% queueing limit at 9.9%, up from 4.0% in March, on 2.01 Erlangs. The other four sites were at 1.0% or less.

| **Site**      | **Voice slots** | **Busy hour** | **Erlangs** | **Slot use** | **Queued** | **Avg wait, queued calls** | **Longest wait, month** | **Timed out, month** |
|---------------|-----------------|---------------|-------------|--------------|------------|----------------------------|-------------------------|----------------------|
| Mt. Lukens    | 7               | 10:00         | 2.15        | 31%          | 0.6%       | 1.4 s                      | 9.9 s                   | 0                    |
| Verdugo Peak  | 5               | 14:00         | 1.10        | 22%          | 1.0%       | 1.9 s                      | 7.9 s                   | 0                    |
| Oat Mountain  | 5               | 14:00         | 0.90        | 18%          | 0.3%       | 2.0 s                      | 4.9 s                   | 0                    |
| Signal Hill   | 5               | 10:00         | 2.01        | 40%          | **9.9%**   | 3.7 s                      | 15.0 s                  | 73                   |
| Santiago Peak | 5               | 10:00         | 0.91        | 18%          | 0.1%       | 1.1 s                      | 5.3 s                   | 0                    |

(picture: Line chart of average Erlangs by hour of day at the five sites)

*Figure 2. Average traffic by hour, weekdays.*

##### Signal Hill: do we need the fourth repeater?

**Yes. Build it. April was not just the RPT 3 fault.** The fault hit two of the month's 22 busy hours. Leave those two days out and 6.3% of busy hour calls still queued, against the 5% limit. Since the new radios went on, 15 of the 17 working days with all three repeaters up were over it.

The cause is traffic. Five voice slots reach 5% queueing at about 1.9 Erlangs. Signal Hill ran at 1.76 in March, 1.83 on April 1 to 3, and 2.04 since the Cabrillo radios went on. Those radios are staying, so expect May to be over as well.

(picture: Bar chart of percent of calls queued at Signal Hill at 10:00 on each April working day against the 5% limit)

*Figure 3. Signal Hill, calls queued in the 10:00 busy hour.*

RPT 4 adds two voice slots, making seven. At April's traffic that brings queueing down to about 0.5%. In a typical busy hour about 4 calls would wait instead of about 49.

| **Signal Hill, busy hour**      | **Voice slots** | **Queued, measured** | **Queued, calculated** | **Avg wait, queued calls** |
|---------------------------------|-----------------|----------------------|------------------------|----------------------------|
| RPT 3 out (April 14 and 15)     | 3               | 44.8%                | 45.0%                  | 5.3 s measured             |
| Three repeaters, as built       | 5               | 6.3%                 | 6.1%                   | 2.6 s measured             |
| **Four repeaters, RPT 4 built** | **7**           |                      | **0.5%**               | **1.8 s calculated**       |

The calculated figures are Erlang C at 2.01 Erlangs. With three and five slots, the calculated queued percentages land close to what we measured, so 0.5% for seven should be a good guide. Calculated waits come out longer than measured, 3.1 s against 2.6 s with five slots, so 1.8 s is on the cautious side. Seven slots would stay inside 5% up to about 3.2 Erlangs, more than half as much traffic again.

RPT 4 also covers the next repeater fault. RPT 3 was out for 29.5 hours, until the shop spare was fitted the next afternoon. Long Beach Yard and Cabrillo both called about waiting for a channel, and 69 calls timed out without getting one. The rest of April had 4. With four repeaters, losing one leaves five voice slots, the same as today.

The RPT 4 pair is already licensed and coordinated, and the rack space and combiner port are there. The shelter cooling and battery time still need checking (section 8). Until it is built, expect 6% to 7% queued at 10:00, with waits averaging under 3 seconds. With all three repeaters up, the other hours of the day are inside the limit. The next highest is 09:00, at about 4%.

#### 4. Availability

Oat Mountain missed both targets. Santiago Peak missed the wide-area target. The other three sites met both. Planned work is left out of the percentages.

| **Site**      | **Planned, min** | **Site down, min** | **Site trunking, min** | **Site availability** | **Wide-area availability** |
|---------------|------------------|--------------------|------------------------|-----------------------|----------------------------|
| Mt. Lukens    | 0.0              | 0.0                | 0.0                    | 100.000%              | 100.000%                   |
| Verdugo Peak  | 0.0              | 6.3                | 0.0                    | 99.985%               | 99.985%                    |
| Oat Mountain  | 0.0              | 131.4              | 0.0                    | **99.696%**           | **99.696%**                |
| Signal Hill   | 0.0              | 0.0                | 18.2                   | 100.000%              | 99.958%                    |
| Santiago Peak | 38.3             | 0.0                | 117.6                  | 100.000%              | **99.728%**                |

| **Date**      | **Site**                   | **Length** | **What happened**                                                                                                                |
|---------------|----------------------------|------------|----------------------------------------------------------------------------------------------------------------------------------|
| Apr 9, 17:42  | Oat Mountain               | 131.4 min  | Wind took out utility power at 13:05 and the generator did not start. The site ran on batteries until they were flat. See below. |
| Apr 11, 04:52 | Santiago Peak              | 19.4 min   | Signal Hill to Santiago hop faded before dawn. Site trunking.                                                                    |
| Apr 12, 05:31 | Santiago Peak              | 27.8 min   | Same hop, same cause.                                                                                                            |
| Apr 19, 01:14 | Santiago Peak              | 38.3 min   | Planned controller and repeater firmware, 4.2.1 to 4.2.3. Notice sent April 8. Not counted.                                      |
| Apr 21, 03:40 | Santiago Peak              | 34.6 min   | Signal Hill to Santiago hop faded before dawn. Site trunking.                                                                    |
| Apr 26, 06:12 | Signal Hill, Santiago Peak | 18.2 min   | Modem card on the Verdugo to Signal Hill hop locked up. Both sites trunking. Card reset from the NMS.                            |
| Apr 27, 03:17 | Verdugo Peak               | 6.3 min    | Controller failed over to standby and the site was off air. Same firmware 4.2.1 bug Lukens had in March.                         |
| Apr 28, 05:06 | Santiago Peak              | 17.6 min   | Signal Hill to Santiago hop faded before dawn. Site trunking.                                                                    |

RPT 3 at Signal Hill was out from 08:51 on April 14 to 14:22 on April 15 with a failed power amplifier. One repeater out is not site down, so it shows up in section 3 and not here.

##### Oat Mountain, April 9

Bobby, this paragraph is written for customers. Check with Pedro for a climber date before you send it, and update the last sentence if he has one.

> On Thursday, April 9, high wind knocked out utility power at our Oat Mountain site at 1:05 pm. The backup generator did not start, and the site ran on batteries until they ran out. Oat Mountain was off the air from 5:42 pm to 7:53 pm, 2 hours and 11 minutes, until our technician got it running on a portable generator. Our other sites stayed on the air. The generator has since been repaired and tested. One repair is still open: the wind appears to have moved the dish that links Oat Mountain to the rest of our network. Calls are going through normally, but the dish needs a tower climber to re-aim it, and we do not have a date yet.

For us, the point to settle is the response. The generator alarm came in at 13:05, and the batteries gave us four and a half hours. We were on site at 19:20, after the site had dropped, with the road blocked by a downed limb. The generator had run its weekly exercise normally the morning before, so the exercise did not show that the start battery was weak.

#### 5. Backhaul

H3 to Oat Mountain is 7.3 dB below its commissioned level for the month, which makes it a fault. It dropped on the afternoon of April 9 and has held about 7.6 dB down since. It still has about 30 dB of fade margin out of 37.8, so it is carrying traffic normally. The alarm was still active on May 1. The other hops are within 3 dB.

| **Hop**                        | **Commissioned RSL, dBm** | **April median RSL, dBm** | **Difference, dB** | **ES** | **SES** | **UAS** | **Availability** |
|--------------------------------|---------------------------|---------------------------|--------------------|--------|---------|---------|------------------|
| H1 Office - Verdugo Peak       | -36.6                     | -37.0                     | -0.4               | 18     | 2       | 0       | 100.000%         |
| H2 Verdugo Peak - Mt. Lukens   | -40.5                     | -41.0                     | -0.5               | 12     | 0       | 0       | 100.000%         |
| H3 Verdugo Peak - Oat Mountain | -35.2                     | -42.5                     | **-7.3**           | 235    | 64      | 7,862   | 99.697%          |
| H4 Verdugo Peak - Signal Hill  | -37.8                     | -38.2                     | -0.4               | 122    | 12      | 1,064   | 99.959%          |
| H5 Signal Hill - Santiago Peak | -35.7                     | -36.0                     | -0.3               | 1,237  | 228     | 5,861   | 99.774%          |

The unavailable time on H3 is the Oat Mountain power outage, not the dish. On H4 it is the modem card on April 26. On H5 it is the four pre-dawn fades in section 4.

#### 6. Customer use

Westlake Security ran at 73 minutes a radio, over the 60 minute fair use figure for a third month. Nobody else was over. Cabrillo is now the biggest user, up from 121.5 to 164.1 hours with the 64 new radios. Chatsworth was down, with no buses running April 1 to 3.

| **Customer**                    | **Radios** | **Calls**   | **Airtime, h** | **Share**  | **Min per radio** | **March airtime, h** |
|---------------------------------|------------|-------------|----------------|------------|-------------------|----------------------|
| Los Feliz Tow & Recovery        | 96         | 27,472      | 70.0           | 5.9%       | 43.8              | 69.0                 |
| Crescenta Mutual Water Co.      | 38         | 6,103       | 15.8           | 1.3%       | 25.0              | 15.3                 |
| San Gabriel Valley Ready Mix    | 174        | 46,468      | 118.6          | 10.0%      | 40.9              | 114.9                |
| Westlake Security Patrol        | 122        | 58,178      | 148.6          | 12.6%      | **73.1**          | 143.2                |
| Chatsworth School Bus Lines     | 212        | 31,967      | 81.6           | 6.9%       | 23.1              | 84.8                 |
| Pacific Rim Waste Haulers       | 188        | 44,056      | 112.4          | 9.5%       | 35.9              | 109.0                |
| Arroyo Medical Transport        | 134        | 39,936      | 101.7          | 8.6%       | 45.5              | 102.3                |
| Cabrillo Harbor Drayage         | 212        | 64,032      | 164.1          | 13.9%      | 46.4              | 121.5                |
| Terminal Island Crane & Rigging | 84         | 29,670      | 75.9           | 6.4%       | 54.2              | 74.7                 |
| Long Beach Yard Services        | 116        | 41,083      | 104.9          | 8.9%       | 54.2              | 103.4                |
| Anaheim Hills Landscape         | 142        | 25,185      | 64.3           | 5.4%       | 27.2              | 63.3                 |
| Canyon Crest Golf & Grounds     | 52         | 10,556      | 27.0           | 2.3%       | 31.1              | 26.8                 |
| Glassell Park Courier           | 88         | 22,870      | 58.4           | 4.9%       | 39.8              | 57.5                 |
| Topanga Event Productions       | 64         | 13,755      | 34.9           | 2.9%       | 32.7              | 35.5                 |
| VMR shop / test                 | 16         | 2,241       | 5.8            | 0.5%       | 21.8              | 6.1                  |
| **Total**                       | **1,738**  | **463,572** | **1,183.9**    | **100.0%** | **40.9**          | **1,127.2**          |

#### 7. Six-month trend

Signal Hill traffic has grown every month since December.

| **Month** | **Working days** | **Calls** | **Airtime, h** | **Signal Hill busy hour Erlangs** | **Signal Hill queued** | **Lowest site availability** | **Lowest wide-area availability** |
|-----------|------------------|-----------|----------------|-----------------------------------|------------------------|------------------------------|-----------------------------------|
| Nov 2025  | 18               | 366,725   | 938.4          | 1.46                              | 1.7%                   | 99.958%                      | 99.958%                           |
| Dec 2025  | 22               | 398,046   | 1,018.2        | 1.44                              | 1.6%                   | 100.000%                     | 99.937%                           |
| Jan 2026  | 21               | 405,377   | 1,036.5        | 1.57                              | 2.3%                   | 99.979%                      | 99.979%                           |
| Feb 2026  | 20               | 400,912   | 1,024.6        | 1.66                              | 2.9%                   | 99.935%                      | 99.912%                           |
| Mar 2026  | 22               | 440,837   | 1,127.2        | 1.76                              | 4.0%                   | 99.972%                      | 99.904%                           |
| Apr 2026  | 22               | 463,572   | 1,183.9        | 2.01                              | **9.9%**               | **99.696%**                  | **99.696%**                       |

#### 8. Items for attention

1.  **Signal Hill fourth repeater.** Queueing is over 5% with or without the RPT 3 fault, so build it. Signal Hill has an 8 hour battery and no generator, so check the battery time with the extra repeater on it. The shelter also had three high temperature alarms in April, on the 17th, 18th and 28th, so check the cooling too before RPT 4 goes in. Adaeze, for a decision on Thursday.

2.  **Oat Mountain dish.** Needs a tower climber to re-aim it. The log shows no date. Until then that hop has less margin if the wind moves it again. Check the shelter cooling on the same visit. It has had high temperature alarms on six afternoons since April 12 and none earlier in the month. Pedro, to confirm or get a date.

3.  **Santiago Peak hop (H5).** The fades alone put Santiago at 99.770%, under the 99.8% wide-area target. The March report said that was the point to look at space diversity on that path, so start the study. The dish and feed at the Santiago end were checked on April 29 and were tight and dry. Network systems.

4.  **Controller firmware 4.2.3.** Santiago is done. Verdugo is set for Sunday, May 17. The notice has to go out by Friday, May 8, to give five working days. Oat Mountain and Signal Hill still need dates. They run the version that took Lukens and Verdugo off the air. Pedro.

5.  **No spare power amplifier.** The shop spare is in RPT 3. The failed one is to go back to the vendor on RMA, but the log does not show it shipped. Another failure at Signal Hill before RPT 4 is built would put it back to about 45% queued, with nothing on the shelf. Pedro, to confirm it has shipped and get a return date, or borrow one.

6.  **Fault response.** Agree who goes, and how soon, when a generator fails to start or a repeater goes out. Test the start batteries at Lukens, Verdugo and Santiago. Adaeze and Pedro.

7.  **Verdugo to Signal Hill modem card.** One lock-up cut off both Signal Hill and Santiago. Vendor case 88213 is open. Network systems.

8.  **Westlake Security over fair use for a third month.** Bobby, to raise at renewal.

#### 9. How the figures are worked

- Working days are Monday to Friday. Company holidays are taken out. There are none between New Year's Day and Memorial Day.

- Busy hour is the clock hour with the highest average airtime at that site over the working days of the month. Erlangs is that average airtime in seconds divided by 3,600. Slot use is Erlangs divided by voice slots.

- Queued is queued requests divided by all call requests, summed over the busy hour on every working day. The limit is 5% at every site. Average wait is over queued calls only, in the same hours. Longest wait and timed out calls are for the whole month, all hours.

- What-if figures for adding slots use Erlang C at the measured busy hour traffic.

- Signal Hill figures without the RPT 3 fault leave out April 14 and 15. Both 10:00 busy hours fell inside the fault. The figures in the section 1, 3 and 7 tables count every working day.

- Site down means no control channel (NMS alarm SITE DOWN). Site trunking means the site is working but cut off from the core, so calls stay local (NMS alarm SITE TRUNKING). A single repeater out of service is not site down.

- Site availability counts site down time. Wide-area availability counts site down and site trunking time. Both are percentages of the minutes in the month. Planned work with at least five working days of notice is taken out of the down time and out of the minutes. April had 43,200 minutes.

- Hop availability is 100% less unavailable seconds (UAS) over the seconds in the month. Median RSL is the median of the daily medians. A hop more than 3 dB below its commissioned level is reported as a fault.

- Customer airtime counts each call once. Minutes per radio uses contracted radios at month end. Fair use is 60 minutes a radio a month. VMR shop and test traffic is in the totals.
