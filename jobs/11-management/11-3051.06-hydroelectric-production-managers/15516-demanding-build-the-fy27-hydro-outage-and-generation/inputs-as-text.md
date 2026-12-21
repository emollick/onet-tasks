# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Unit\_Data\_Sheet\_HYD-STD-004.xlsx

[Open the file](inputs/01_Unit_Data_Sheet_HYD-STD-004.xlsx) · Excel workbook, 9 KB

**Sheet: Units**

| Calder River Project - Unit Data Sheet |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| HYD-STD-004 Rev 7, updated 04/02/2026 R. Payne |   |   |   |   |   |   |   |   |   |
| Unit | Plant | Turbine | In service | Generator nameplate (MVA) | Rated output (MW) | Present operating limit (MW) | Step-up transformer | Interconnection | Remarks |
| GB1 | Granite Bar | Vertical Francis, 240 rpm | 1988 | 16.1 | 14.5 | 14.5 | T1 (35 MVA, 13.8/60 kV, shared) | 60 kV | Rewound 2011 |
| GB2 | Granite Bar | Vertical Francis, 240 rpm | 1988 | 16.1 | 14.5 | 11 | T1 (35 MVA, 13.8/60 kV, shared) | 60 kV | Limited to 11.0 MW since 11/2025, stator partial discharge. Returns to 14.5 MW on completion of rewind. |
| SR1 | Sorrel | Vertical Kaplan, 120 rpm | 1991 | 5.6 | 5 | 5 | T3 (14 MVA, 4.16/60 kV) | 60 kV |   |
| SR2 | Sorrel | Vertical Kaplan, 120 rpm | 1991 | 5.6 | 5 | 5 | T3 (14 MVA, 4.16/60 kV) | 60 kV |   |
| SR3 | Sorrel | Horizontal propeller | 2009 | 0.8 | 0.7 | 0.7 | T3 (14 MVA, 4.16/60 kV) | 60 kV | Fishway attraction water. First 140 cfs of Sorrel release always goes here, or over the weir beside it when SR3 is down. |
| AT1 | Arroyo Turnout | Pump-as-turbine, in-conduit | 2014 | 2.5 | 2.2 | 2.2 | Pad-mount | 12 kV | Runs on aqueduct deliveries only |
| Metering: the PPA delivery meter is on the high side. Deduct 1.5% from generator-terminal MWh for transformer and gen-tie losses (all plants). Station service is on separate retail accounts. |   |   |   |   |   |   |   |   |   |
| T1 is the only step-up at Granite Bar. No spare is held. |   |   |   |   |   |   |   |   |   |

**Sheet: GB Rating**

| Granite Bar unit rating by forebay elevation (2019 index test, reduced to planning values) |   |   |
|---|---|---|
| Forebay elevation (ft) | Output per cfs (kW/cfs) at generator terminals | Maximum turbine flow, each unit (cfs) |
| 840 | 18.16 | 575 |
| 850 | 18.93 | 590 |
| 860 | 19.69 | 600 |
| 870 | 20.46 | 610 |
| 880 | 21.23 | 625 |
| 890 | 21.99 | 635 |
| 900 | 22.76 | 645 |
| 910 | 23.53 | 655 |
| 912 | 23.68 | 660 |
| Tailwater 598 ft and average penstock loss already taken out. |   |   |
| Interpolate between elevations. Hold kW/cfs constant over the load range; units do not run below 180 cfs. |   |   |
| A unit is held to whichever is lower: maximum turbine flow, or the MW limit on the Units tab. |   |   |
| Release above what the available units can take goes through the fixed-cone valve and makes no energy. |   |   |

**Sheet: Sorrel and Arroyo**

| Sorrel and Arroyo planning values |   |   |   |   |
|---|---|---|---|---|
| Unit | Output per cfs (kW/cfs) | Maximum flow (cfs) | Minimum flow (cfs) | Remarks |
| SR1 | 5.08 | 985 | 150 | Sorrel forebay is held within 1 ft, head treated as constant |
| SR2 | 5.08 | 985 | 150 |   |
| SR3 | 4.95 | 140 | 40 |   |
| AT1 | 7.1 | 310 | 120 | Flow above 310 cfs bypasses through the sleeve valve |

**Sheet: Release Facilities**

| Granite Bar Dam - release facilities other than the units |   |   |
|---|---|---|
| Spillway crest el. 912.0 ft (gated, top of gates 926). Capacities are full open. See drawing GB-M-010. |   |   |
| Forebay elevation (ft) | 72-in fixed-cone valve (FCV) (cfs) | 30-in bypass valve (cfs) |
| 840 | 715 | 112 |
| 850 | 730 | 113 |
| 860 | 745 | 114 |
| 870 | 760 | 115 |
| 880 | 775 | 116 |
| 890 | 790 | 118 |
| 900 | 800 | 119 |
| 910 | 815 | 120 |
| 912 | 820 | 120 |
| FCV is on the low-level outlet (LLO) conduit behind the LLO guard gate. |   |   |
| 30-in bypass has its own intake in Block 9 and discharges to the same pool as the units. Hand operated. |   |   |
| FCV is currently restricted, see condition report R-26-03. |   |   |
| FCV power unit and controls run off the valve house battery, not the powerhouse battery. |   |   |

## 02\_FY27\_Water\_Operations\_Forecast.xlsx

[Open the file](inputs/02_FY27_Water_Operations_Forecast.xlsx) · Excel workbook, 13 KB

**Sheet: Read me**

- FY27 Water Operations Forecast for Hydro
- Issued 05/04/2026, M. Johnston, Water Operations. Weeks run Monday to Sunday. Week 1 starts 06/29/2026, week 52 ends 06/27/2027.
- Three traces: Dry, Median, Wet. Planning weights are 25 / 50 / 25 percent. July to September is mostly set by this year's snowpack, so the traces are close until October.
- Release is the total leaving each dam by any route, weekly average in cfs. It already covers river minimums, downstream diverters and flood reservation (Granite Bar at or below el. 882 from November 1 to March 15).
- Releases are set by water supply, the river license and the flood rules. They are not moved to suit generation, and water not put through a unit is not saved for later.
- Releases are held flat through the day. There is no peaking on this river (license Article 408).
- Arroyo column is raw water aqueduct flow at the turnout. Zero during the aqueduct shutdown, 01/11/2027 to 01/31/2027. Those dates are fixed with Treatment and will not move.
- Aqueduct deliveries can ride through about 5 days of reduced Sorrel inflow from terminal storage.
- When the January snow survey comes out (about January 6) we normally know whether the winter is tracking wet. Over the last 30 years that call has held up about 4 years in 5.
- Wet trace from mid-March on is snowmelt and flood release. Those flows have to go when the calendar says so.

**Sheet: Dry**

| Dry trace |   |   |   |   |   |
|---|---|---|---|---|---|
| Week | Week starting | Granite Bar release (cfs) | Granite Bar forebay (ft) | Sorrel release (cfs) | Arroyo aqueduct flow (cfs) |
| 1 | 2026-06-29 | 1025 | 896 | 705 | 305 |
| 2 | 2026-07-06 | 1030 | 893.5 | 720 | 295 |
| 3 | 2026-07-13 | 1010 | 891.2 | 690 | 305 |
| 4 | 2026-07-20 | 1005 | 889 | 685 | 300 |
| 5 | 2026-07-27 | 975 | 886.6 | 670 | 305 |
| 6 | 2026-08-03 | 935 | 884 | 645 | 300 |
| 7 | 2026-08-10 | 960 | 881.4 | 660 | 300 |
| 8 | 2026-08-17 | 900 | 878.6 | 620 | 295 |
| 9 | 2026-08-24 | 900 | 875.9 | 620 | 295 |
| 10 | 2026-08-31 | 810 | 873.6 | 555 | 285 |
| 11 | 2026-09-07 | 750 | 871.2 | 530 | 280 |
| 12 | 2026-09-14 | 700 | 869.9 | 510 | 280 |
| 13 | 2026-09-21 | 605 | 867.3 | 450 | 280 |
| 14 | 2026-09-28 | 540 | 865.2 | 425 | 265 |
| 15 | 2026-10-05 | 475 | 863.9 | 385 | 265 |
| 16 | 2026-10-12 | 430 | 862.8 | 370 | 255 |
| 17 | 2026-10-19 | 395 | 860.9 | 355 | 245 |
| 18 | 2026-10-26 | 350 | 860.2 | 335 | 240 |
| 19 | 2026-11-02 | 330 | 859.2 | 335 | 230 |
| 20 | 2026-11-09 | 310 | 859.3 | 325 | 225 |
| 21 | 2026-11-16 | 295 | 858.3 | 325 | 225 |
| 22 | 2026-11-23 | 280 | 857.1 | 320 | 215 |
| 23 | 2026-11-30 | 260 | 856.8 | 315 | 215 |
| 24 | 2026-12-07 | 265 | 856.6 | 320 | 215 |
| 25 | 2026-12-14 | 255 | 856.4 | 310 | 210 |
| 26 | 2026-12-21 | 265 | 856.5 | 330 | 210 |
| 27 | 2026-12-28 | 250 | 855.7 | 320 | 205 |
| 28 | 2027-01-04 | 245 | 855.9 | 310 | 205 |
| 29 | 2027-01-11 | 260 | 856.7 | 320 | 0 |
| 30 | 2027-01-18 | 260 | 856.9 | 320 | 0 |
| 31 | 2027-01-25 | 260 | 856.7 | 325 | 0 |
| 32 | 2027-02-01 | 270 | 857.3 | 330 | 200 |
| 33 | 2027-02-08 | 280 | 858.3 | 335 | 205 |
| 34 | 2027-02-15 | 285 | 858.5 | 335 | 210 |
| 35 | 2027-02-22 | 290 | 859.4 | 335 | 205 |
| 36 | 2027-03-01 | 305 | 860.2 | 345 | 205 |
| 37 | 2027-03-08 | 315 | 861.7 | 360 | 220 |
| 38 | 2027-03-15 | 340 | 863.4 | 375 | 225 |
| 39 | 2027-03-22 | 390 | 865.7 | 415 | 230 |
| 40 | 2027-03-29 | 425 | 868 | 440 | 235 |
| 41 | 2027-04-05 | 465 | 869.8 | 455 | 245 |
| 42 | 2027-04-12 | 520 | 872.4 | 495 | 255 |
| 43 | 2027-04-19 | 560 | 873.7 | 505 | 255 |
| 44 | 2027-04-26 | 595 | 875.5 | 530 | 265 |
| 45 | 2027-05-03 | 645 | 876.3 | 560 | 270 |
| 46 | 2027-05-10 | 675 | 876.5 | 565 | 265 |
| 47 | 2027-05-17 | 685 | 876.9 | 565 | 280 |
| 48 | 2027-05-24 | 715 | 877.9 | 580 | 280 |
| 49 | 2027-05-31 | 760 | 877.5 | 605 | 290 |
| 50 | 2027-06-07 | 770 | 876.8 | 595 | 295 |
| 51 | 2027-06-14 | 775 | 875.4 | 600 | 290 |
| 52 | 2027-06-21 | 800 | 874.7 | 610 | 290 |

**Sheet: Median**

| Median trace |   |   |   |   |   |
|---|---|---|---|---|---|
| Week | Week starting | Granite Bar release (cfs) | Granite Bar forebay (ft) | Sorrel release (cfs) | Arroyo aqueduct flow (cfs) |
| 1 | 2026-06-29 | 1045 | 898 | 735 | 305 |
| 2 | 2026-07-06 | 1030 | 896 | 720 | 300 |
| 3 | 2026-07-13 | 1070 | 893.6 | 745 | 300 |
| 4 | 2026-07-20 | 975 | 891.5 | 675 | 305 |
| 5 | 2026-07-27 | 1030 | 889.7 | 705 | 300 |
| 6 | 2026-08-03 | 1020 | 887.3 | 710 | 305 |
| 7 | 2026-08-10 | 965 | 884.2 | 670 | 300 |
| 8 | 2026-08-17 | 945 | 882.1 | 655 | 300 |
| 9 | 2026-08-24 | 895 | 879.8 | 620 | 295 |
| 10 | 2026-08-31 | 880 | 877.6 | 620 | 290 |
| 11 | 2026-09-07 | 765 | 875.3 | 545 | 280 |
| 12 | 2026-09-14 | 710 | 873.6 | 525 | 280 |
| 13 | 2026-09-21 | 630 | 872.2 | 485 | 270 |
| 14 | 2026-09-28 | 600 | 870.5 | 475 | 270 |
| 15 | 2026-10-05 | 520 | 868.7 | 430 | 265 |
| 16 | 2026-10-12 | 465 | 867.6 | 390 | 255 |
| 17 | 2026-10-19 | 455 | 866.2 | 395 | 245 |
| 18 | 2026-10-26 | 405 | 864.3 | 365 | 235 |
| 19 | 2026-11-02 | 385 | 863.5 | 355 | 235 |
| 20 | 2026-11-09 | 390 | 863.1 | 375 | 225 |
| 21 | 2026-11-16 | 365 | 863.1 | 355 | 225 |
| 22 | 2026-11-23 | 355 | 862.3 | 350 | 220 |
| 23 | 2026-11-30 | 365 | 862.3 | 365 | 215 |
| 24 | 2026-12-07 | 375 | 862.7 | 385 | 215 |
| 25 | 2026-12-14 | 375 | 863.4 | 390 | 205 |
| 26 | 2026-12-21 | 385 | 863.5 | 410 | 205 |
| 27 | 2026-12-28 | 380 | 864.1 | 410 | 205 |
| 28 | 2027-01-04 | 425 | 865.1 | 460 | 205 |
| 29 | 2027-01-11 | 465 | 866.1 | 510 | 0 |
| 30 | 2027-01-18 | 490 | 867.2 | 545 | 0 |
| 31 | 2027-01-25 | 520 | 868.5 | 580 | 0 |
| 32 | 2027-02-01 | 545 | 869.7 | 605 | 205 |
| 33 | 2027-02-08 | 610 | 871 | 695 | 205 |
| 34 | 2027-02-15 | 695 | 872.8 | 780 | 210 |
| 35 | 2027-02-22 | 725 | 874 | 810 | 210 |
| 36 | 2027-03-01 | 760 | 875.7 | 840 | 210 |
| 37 | 2027-03-08 | 860 | 877.9 | 955 | 220 |
| 38 | 2027-03-15 | 935 | 881.2 | 1040 | 225 |
| 39 | 2027-03-22 | 980 | 884.6 | 1065 | 230 |
| 40 | 2027-03-29 | 1035 | 888.2 | 1125 | 240 |
| 41 | 2027-04-05 | 1135 | 890.8 | 1195 | 245 |
| 42 | 2027-04-12 | 1185 | 893.9 | 1220 | 250 |
| 43 | 2027-04-19 | 1255 | 896.3 | 1270 | 255 |
| 44 | 2027-04-26 | 1320 | 899.1 | 1340 | 265 |
| 45 | 2027-05-03 | 1325 | 901.2 | 1320 | 270 |
| 46 | 2027-05-10 | 1290 | 902.3 | 1240 | 275 |
| 47 | 2027-05-17 | 1340 | 904.4 | 1255 | 275 |
| 48 | 2027-05-24 | 1290 | 906.3 | 1200 | 280 |
| 49 | 2027-05-31 | 1270 | 906.8 | 1165 | 280 |
| 50 | 2027-06-07 | 1215 | 906 | 1075 | 290 |
| 51 | 2027-06-14 | 1130 | 905.1 | 990 | 290 |
| 52 | 2027-06-21 | 1100 | 904.2 | 930 | 295 |

**Sheet: Wet**

| Wet trace |   |   |   |   |   |
|---|---|---|---|---|---|
| Week | Week starting | Granite Bar release (cfs) | Granite Bar forebay (ft) | Sorrel release (cfs) | Arroyo aqueduct flow (cfs) |
| 1 | 2026-06-29 | 1065 | 898.6 | 750 | 310 |
| 2 | 2026-07-06 | 1075 | 896.7 | 755 | 305 |
| 3 | 2026-07-13 | 1070 | 894.8 | 745 | 305 |
| 4 | 2026-07-20 | 1075 | 892.3 | 755 | 300 |
| 5 | 2026-07-27 | 1070 | 890.8 | 750 | 310 |
| 6 | 2026-08-03 | 1005 | 888.5 | 700 | 300 |
| 7 | 2026-08-10 | 1045 | 885.7 | 730 | 300 |
| 8 | 2026-08-17 | 1000 | 883.5 | 710 | 295 |
| 9 | 2026-08-24 | 935 | 881.2 | 660 | 295 |
| 10 | 2026-08-31 | 875 | 879.3 | 625 | 290 |
| 11 | 2026-09-07 | 825 | 877.8 | 595 | 280 |
| 12 | 2026-09-14 | 750 | 876.2 | 565 | 275 |
| 13 | 2026-09-21 | 685 | 874 | 535 | 270 |
| 14 | 2026-09-28 | 625 | 872.6 | 510 | 270 |
| 15 | 2026-10-05 | 565 | 871.1 | 470 | 260 |
| 16 | 2026-10-12 | 525 | 869.4 | 450 | 255 |
| 17 | 2026-10-19 | 490 | 869 | 440 | 250 |
| 18 | 2026-10-26 | 460 | 867.5 | 435 | 235 |
| 19 | 2026-11-02 | 460 | 867.2 | 445 | 230 |
| 20 | 2026-11-09 | 495 | 867.4 | 500 | 225 |
| 21 | 2026-11-16 | 535 | 867.6 | 545 | 225 |
| 22 | 2026-11-23 | 545 | 867.7 | 570 | 220 |
| 23 | 2026-11-30 | 570 | 868.4 | 620 | 215 |
| 24 | 2026-12-07 | 645 | 869.5 | 705 | 210 |
| 25 | 2026-12-14 | 695 | 870.2 | 775 | 215 |
| 26 | 2026-12-21 | 780 | 871.3 | 875 | 205 |
| 27 | 2026-12-28 | 850 | 871.8 | 975 | 205 |
| 28 | 2027-01-04 | 965 | 872.9 | 1110 | 205 |
| 29 | 2027-01-11 | 980 | 873.8 | 1140 | 0 |
| 30 | 2027-01-18 | 1060 | 874.5 | 1235 | 0 |
| 31 | 2027-01-25 | 1180 | 875.6 | 1395 | 0 |
| 32 | 2027-02-01 | 1205 | 876.3 | 1430 | 205 |
| 33 | 2027-02-08 | 1285 | 877 | 1520 | 205 |
| 34 | 2027-02-15 | 1300 | 878 | 1570 | 210 |
| 35 | 2027-02-22 | 1320 | 878.5 | 1605 | 210 |
| 36 | 2027-03-01 | 1320 | 879.3 | 1620 | 210 |
| 37 | 2027-03-08 | 1415 | 879.7 | 1715 | 220 |
| 38 | 2027-03-15 | 1550 | 881.7 | 1840 | 225 |
| 39 | 2027-03-22 | 1650 | 885.1 | 1940 | 230 |
| 40 | 2027-03-29 | 1785 | 887.4 | 2030 | 240 |
| 41 | 2027-04-05 | 1925 | 891 | 2210 | 245 |
| 42 | 2027-04-12 | 1930 | 894.2 | 2185 | 245 |
| 43 | 2027-04-19 | 1975 | 897.7 | 2230 | 255 |
| 44 | 2027-04-26 | 2015 | 901.2 | 2250 | 265 |
| 45 | 2027-05-03 | 2080 | 903.7 | 2320 | 265 |
| 46 | 2027-05-10 | 1930 | 905.3 | 2160 | 275 |
| 47 | 2027-05-17 | 1915 | 907.5 | 2120 | 280 |
| 48 | 2027-05-24 | 1910 | 909.7 | 2060 | 280 |
| 49 | 2027-05-31 | 1930 | 910.5 | 2050 | 290 |
| 50 | 2027-06-07 | 1725 | 910.5 | 1820 | 285 |
| 51 | 2027-06-14 | 1705 | 910.5 | 1740 | 285 |
| 52 | 2027-06-21 | 1570 | 910.1 | 1595 | 300 |

## 03\_FY27\_Outage\_Work\_List.xlsx

[Open the file](inputs/03_FY27_Outage_Work_List.xlsx) · Excel workbook, 10 KB

**Sheet: Outage Work**

| CMMS export - Hydro outage work requested for FY27 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run 05/06/2026 07:52 by MFIELDS. Filter: Division = HYDRO, Outage flag = Y |   |   |   |   |   |   |   |   |   |   |   |
| WO | Location | Description | CMMS priority | Status | Duration (weeks) | Mech crew per week | Elec crew per week | O&amp;M cost (\$) | Plant condition needed | Material ETA | Planner remarks |
| 26-0418 | GB2 | Stator rewind, wicket gate bushings (project CP-4471) | 1 | OPEN | 16 | 2 | 1 | 0 | GB2 off. Contractor work, crew shown is our support | 2026-11-09 | Capital, not O&amp;M. 11 weeks on two shifts. See Norcastle proposal |
| 26-0433 | GB plant | T1 internal inspection, reseal, oil processing | 3 | OPEN | 3 | 0 | 3 | 390000 | GB1 and GB2 off, T1 de-energized |   | Lab has it Condition 1. Goes with the March plant outage |
| 26-0440 | GB plant | Penstock interior inspection (FERC Part 12) | 1 | OPEN | 2 | 2 | 0 | 165000 | Headgate closed, penstock dewatered. Week 1 dewater and inspect, week 2 repairs | In hand | REG |
| 26-0441 | GB | Fixed-cone valve hood replacement and stroke test | 2 | OPEN | 4 | 5 | 0 | 340000 | LLO guard gate closed, conduit drained | 2026-08-03 | Put with the plant outage so it is all one mobilization |
| 26-0447 | GB2 | TSV2 downstream seat and seal replacement | 3 | OPEN | 2 | 3 | 0 | 120000 | Penstock dewatered | In hand |   |
| 26-0448 | GB1 | TSV1 downstream seat and seal replacement | 4 | OPEN | 2 | 3 | 0 | 115000 | Penstock dewatered | In hand | Same kit as TSV2 |
| 26-0452 | GB plant | Station battery replacement, 125 VDC, 60 cells | 4 | OPEN | 1 | 0 | 2 | 85000 | GB1 and GB2 off | 2026-07-20 | Propose defer to FY28 |
| 26-0455 | GB plant | Protective relay calibration and trip tests | 1 | OPEN | 2 | 0 | 3 | 70000 | GB1 and GB2 off, T1 de-energized or isolated | n/a | REG - NERC PRC-005. Cannot move |
| 26-0460 | GB1 | Annual inspection | 2 | OPEN | 1 | 3 | 1 | 45000 | GB1 off | In hand |   |
| 26-0462 | GB | Powerhouse bridge crane annual and proof load test | 3 | OPEN | 1 | 1 | 0 | 22000 | No lifts that week. No unit outage | n/a | Cert. expires 10/31/2026 |
| 26-0470 | SR1 | Runner hub blade seal replacement | 3 | OPEN | 4 | 5 | 1 | 285000 | SR1 off, draft tube stoplogs set, unit dewatered | 2026-08-31 | Leaks oil, we top it up |
| 26-0471 | SR1 | Annual inspection | 2 | OPEN |   | 0 | 0 | 30000 | SR1 off | In hand | No added crew if done inside 26-0470 |
| 26-0472 | SR2 | Annual inspection | 2 | OPEN | 1 | 3 | 1 | 30000 | SR2 off. No dewatering | In hand |   |
| 26-0475 | SR2 | Runner cavitation weld repair | 2 | OPEN | 3 | 4 | 0 | 185000 | SR2 off, draft tube stoplogs set, unit dewatered | In hand | Last done 2017 |
| 26-0479 | SR3 | Guide bearing replacement | 3 | OPEN | 2 | 2 | 0 | 60000 | SR3 off | 2026-07-13 | Propose defer to FY28 |
| 26-0483 | SR dam | Spill gate 2 wire rope replacement | 1 | OPEN | 2 | 3 | 0 | 95000 | Gate 2 bulkhead set. No unit outage | In hand | Dam Safety wants all gates ready by December 1 |
| 26-0488 | SR2 | Excitation system replacement | 3 | OPEN | 3 | 0 | 3 | 310000 | SR2 off | 2026-10-12 | Propose defer to FY28 |
| 26-0491 | AT1 | Pump-turbine overhaul | 2 | OPEN | 3 | 4 | 1 | 240000 | AT1 off, aqueduct down | 2026-11-30 | Aqueduct shutdown only |
| 26-0492 | AT1 | RTU and flow meter replacement | 3 | OPEN | 1 | 0 | 2 | 55000 | AT1 off, aqueduct down | In hand | Aqueduct shutdown only |
| 26-0399 | GB2 | Annual inspection | 2 | CLOSED | 1 | 3 | 1 | 0 | GB2 off | n/a | Covered by 26-0418 |
| 25-0912 | SR dam | Boat barrier anchor repair | 3 | CLOSED | 1 | 2 | 0 | 0 | None | n/a | Finished 04/17/2026 |
| 26-0466 | GB1 | Annual inspection | 2 | DUP | 1 | 3 | 1 | 0 | GB1 off | n/a | Duplicate of 26-0460 |

**Sheet: Crew**

| Hydro maintenance crew available, FY27 (people per week, all plants) |   |   |   |
|---|---|---|---|
| Week starting | Mechanical | Electrical | Note |
| 2026-06-29 | 5 | 3 | July 4 |
| 2026-07-06 | 8 | 5 |   |
| 2026-07-13 | 8 | 5 |   |
| 2026-07-20 | 8 | 5 |   |
| 2026-07-27 | 8 | 5 |   |
| 2026-08-03 | 8 | 5 |   |
| 2026-08-10 | 8 | 5 |   |
| 2026-08-17 | 8 | 5 |   |
| 2026-08-24 | 8 | 5 |   |
| 2026-08-31 | 8 | 5 |   |
| 2026-09-07 | 7 | 4 | Labor Day |
| 2026-09-14 | 8 | 5 |   |
| 2026-09-21 | 8 | 5 |   |
| 2026-09-28 | 8 | 5 |   |
| 2026-10-05 | 8 | 5 |   |
| 2026-10-12 | 8 | 5 |   |
| 2026-10-19 | 8 | 5 |   |
| 2026-10-26 | 8 | 5 |   |
| 2026-11-02 | 8 | 5 |   |
| 2026-11-09 | 8 | 5 |   |
| 2026-11-16 | 8 | 5 |   |
| 2026-11-23 | 5 | 3 | Thanksgiving |
| 2026-11-30 | 8 | 5 |   |
| 2026-12-07 | 8 | 5 |   |
| 2026-12-14 | 8 | 5 |   |
| 2026-12-21 | 5 | 3 | Holiday leave |
| 2026-12-28 | 4 | 3 | Holiday leave |
| 2027-01-04 | 8 | 5 |   |
| 2027-01-11 | 8 | 5 |   |
| 2027-01-18 | 8 | 5 |   |
| 2027-01-25 | 8 | 5 |   |
| 2027-02-01 | 8 | 5 |   |
| 2027-02-08 | 8 | 5 |   |
| 2027-02-15 | 8 | 5 |   |
| 2027-02-22 | 8 | 5 |   |
| 2027-03-01 | 8 | 5 |   |
| 2027-03-08 | 8 | 5 |   |
| 2027-03-15 | 8 | 5 |   |
| 2027-03-22 | 8 | 5 |   |
| 2027-03-29 | 8 | 5 |   |
| 2027-04-05 | 8 | 5 |   |
| 2027-04-12 | 8 | 5 |   |
| 2027-04-19 | 8 | 5 |   |
| 2027-04-26 | 8 | 5 |   |
| 2027-05-03 | 8 | 5 |   |
| 2027-05-10 | 8 | 5 |   |
| 2027-05-17 | 8 | 5 |   |
| 2027-05-24 | 8 | 5 |   |
| 2027-05-31 | 7 | 4 | Memorial Day |
| 2027-06-07 | 8 | 5 |   |
| 2027-06-14 | 8 | 5 |   |
| 2027-06-21 | 8 | 5 |   |
| Both crews cover Granite Bar, Sorrel and Arroyo. Routine rounds and trouble calls are already taken out of these numbers. |   |   |   |
| Once a job starts it runs in consecutive weeks at the crew shown on the work list. |   |   |   |

## 04\_Outage\_Calendar\_RevA.xlsx

[Open the file](inputs/04_Outage_Calendar_RevA.xlsx) · Excel workbook, 9 KB

**Sheet: Calendar**

| FY27 Hydro Outage Calendar - Rev A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M. Fields 04/24/2026. Carries last year's layout forward. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WO | Unit | Work | Start | End | 06/29 | 07/06 | 07/13 | 07/20 | 07/27 | 08/03 | 08/10 | 08/17 | 08/24 | 08/31 | 09/07 |
| 26-0441, 0433, 0440, 0447, 0448, 0455 | GB1 + GB2 | Granite Bar plant outage: T1, penstock, FCV, TSV1, TSV2, relays | 2027-03-08 | 2027-04-04 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0418 | GB2 | Rewind, two shifts | 2026-11-16 | 2027-01-31 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0460 | GB1 | Annual | 2027-04-05 | 2027-04-11 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0462 | GB | Crane load test | 2027-03-01 | 2027-03-07 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0475 | SR2 | Cavitation repair | 2026-10-05 | 2026-10-25 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0472 | SR2 | Annual | 2026-10-26 | 2026-11-01 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0470, 0471 | SR1 | Hub seal, annual | 2026-11-30 | 2026-12-27 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0483 | SR dam | Gate 2 ropes | 2026-11-02 | 2026-11-15 |   |   |   |   |   |   |   |   |   |   |   |
| 26-0491, 0492 | AT1 | Overhaul, RTU | 2027-01-11 | 2027-01-31 |   |   |   |   |   |   |   |   |   |   |   |
| Deferred to FY28: 26-0452 battery, 26-0479 SR3 bearing, 26-0488 SR2 exciter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O&amp;M total for what is left: \$2,187,000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lost generation**

| Lost generation estimate, Rev A (rating x hours) |   |   |   |   |
|---|---|---|---|---|
| Outage | MW out | Weeks | Hours | MWh lost |
| GB plant outage | 29 | 4 | 672 | 19488 |
| GB2 rewind, two shifts | 14.5 | 11 | 1848 | 26796 |
| GB2 rewind, one shift (for comparison) | 14.5 | 16 | 2688 | 38976 |
| GB1 annual | 14.5 | 1 | 168 | 2436 |
| SR2 cavitation and annual | 5 | 4 | 672 | 3360 |
| SR1 hub seal | 5 | 4 | 672 | 3360 |
| AT1 overhaul | 2.2 | 3 | 504 | 1108.8 |

## 05\_Tamarack\_PPA\_Extract.pdf

[Open the file](inputs/05_Tamarack_PPA_Extract.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
TCE-2021-044 conformed through Amendment 2. Working extract.
Page 1
Power Purchase Agreement: Calder River Hydroelectric Units
between Guadalupe Crest Municipal Water District ("Seller") and Tamarack Community Energy Authority
("Buyer"). Agreement No. TCE-2021-044, dated November 9, 2021, as conformed through Amendment 2
(March 2025).
Working extract kept by Hydro Operations. Articles 2, 3, 5, 6, 8 through 19 and 21 are not reproduced.
Article 20 is in part.
ARTICLE 1. DEFINITIONS
"Capacity Rate" means the monthly rate in Exhibit B.
"Contract Capacity" means, for each Unit, the capacity in Exhibit A, as reset under Section 4.4.
"Contract Year" means each twelve-month period starting July 1.
"Major Maintenance Outage" means an outage of one Unit for rewind, runner replacement or work of like
scale that meets Section 7.4.
"Outage Hours" means hours in which a Unit is not available to generate for any reason, whether or not
water would have been released through it. A Unit operating under a limit is available so long as it can be
dispatched to its Contract Capacity.
"Planned Outage" means an outage listed on the Annual Outage Schedule delivered under Section 7.1, as
changed under Section 7.5.
"Summer Period" means July 1 through September 30.
"Unexcused Outage Hours" means Outage Hours that are not excused under Article 7.
"Unit" means each generating unit listed in Exhibit A. Dams, outlets, gates, valves, canals and fish facilities
are not Units.
ARTICLE 4. PRICE AND PAYMENT
4.1 Energy. Buyer shall pay for all energy delivered at the Delivery Point at the prices in Exhibit B. Buyer
takes all energy as generated. Seller makes no commitment as to the amount of energy in any period.
4.2 Water. The parties acknowledge that Seller releases water for municipal supply, downstream rights, flood
management and its federal license, and that generation is incidental to those purposes. Low streamflow is not
a breach and is not an outage.
4.3 Capacity. For each month and each Unit, Buyer shall pay: Contract Capacity (kW) x Capacity Rate x [1 -
(Unexcused Outage Hours x W) / hours in the month]. W is 2 in the Summer Period and 1 in all other months.
The payment for a Unit in a month shall not be less than zero.
4.4 Reset of Contract Capacity. Seller may retest a Unit at any time. A new Contract Capacity takes effect on
the July 1 following an accepted test and not earlier.
4.5 Environmental attributes. All renewable energy credits from the Units pass to Buyer with the energy, at no
added price.
ARTICLE 7. OUTAGES
7.1 Annual Outage Schedule. By June 1 before each Contract Year, Seller shall deliver to Buyer a schedule of
outages for that Contract Year in the form of Exhibit F. The schedule shall cover every Unit and show start,
end, hours and cumulative hours against the allowances in this Article.

--- page 2 of 3 ---
TCE-2021-044 conformed through Amendment 2. Working extract.
Page 2
7.2 Summer Period. Outage Hours in the Summer Period are Unexcused Outage Hours, whether or not
planned.
7.3 Standard allowance. Outside the Summer Period, Planned Outage hours are excused up to 672 hours for
each Unit in each Contract Year.
7.4 Major Maintenance Outage. In addition to Section 7.3, one Major Maintenance Outage for a Unit is
excused up to 2,016 hours, not more than once in any 60 months for that Unit, if Seller has given Buyer
written notice not less than 180 days before its first day. The notice shall name the Unit, the work, the first day
and the maximum number of hours. Notice takes effect when received by Buyer's Scheduling Manager at the
address in Article 20. If notice is late, the outage has no allowance under this Section or Section 7.3 and its
hours are Unexcused Outage Hours.
7.5 Changes. Seller may move the first day of a Planned Outage or Major Maintenance Outage by up to 10
days either way on 45 days' notice. Seller may shorten an outage at any time. An outage may be lengthened
only with Buyer's written consent, and added hours without consent are Unexcused Outage Hours. Hours
stated in a notice that are more than the allowance do not void the notice.
7.6 Buyer requests. Buyer may ask Seller to move a Planned Outage. Seller shall consider the request in good
faith and is not obliged to agree.
7.7 Unplanned outages. Outage Hours that are not Planned Outage or Major Maintenance Outage hours are
Unexcused Outage Hours, including hours for work that Seller chose to do on short notice to prevent a failure.
7.8 Counting. Hours count in the order they occur. Hours of a Major Maintenance Outage count first against
Section 7.4, then against whatever remains of Section 7.3. When one event takes out more than one Unit,
hours count for each Unit.
ARTICLE 20. NOTICES (part)
20.2 Outage notices go to: Scheduling Manager, Tamarack Community Energy Authority (N. Bergstrom),
scheduling@tamarackcea.org. Email is sufficient. A notice received after 5:00 p.m. counts as received the
next business day.

--- page 3 of 3 ---
TCE-2021-044 conformed through Amendment 2. Working extract.
Page 3
EXHIBIT A. UNITS AND CONTRACT CAPACITY (Contract Year starting July 1,
2026)
Unit
Plant
Contract Capacity (kW)
Last accepted test
GB1
Granite Bar
14,500
06/2024
GB2
Granite Bar
11,000
02/2026
SR1
Sorrel
5,000
06/2024
SR2
Sorrel
5,000
06/2024
SR3
Sorrel
700
06/2023
AT1
Arroyo Turnout
2,200
06/2025
EXHIBIT B. PRICES (Contract Year starting July 1, 2026)
Month
On-Peak $/MWh (HE17 to HE21, all
days)
Off-Peak $/MWh (all other hours)
Capacity Rate
$/kW-month
July
104.00
58.00
9.50
August
110.00
60.00
9.50
September
106.00
58.00
9.50
October
88.00
52.00
6.00
November
80.00
50.00
6.00
December
84.00
54.00
6.00
January
82.00
52.00
6.00
February
72.00
44.00
6.00
March
62.00
36.00
6.00
April
56.00
30.00
6.00
May
56.00
30.00
6.00
June
74.00
42.00
6.00
EXHIBIT F. FORM OF ANNUAL OUTAGE SCHEDULE
Unit
First day
(00:00)
Last day
(24:00)
Hours
Type
Work
Cumulative
hours, Sec.
7.3
Cumulative
hours, Sec.
7.4
Unexcused
hours
S = standard
M = major
U = Summer
Period
List every Unit. Enter "none" where no outage is planned. Do not include cost, condition or cause information
that Seller regards as confidential.
```

## 06\_License\_Compliance\_Packet.pdf

[Open the file](inputs/06_License_Compliance_Packet.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
P-14986-CA compliance packet, rev. 04/29/2026
Page 1
Calder River Project, FERC Project No. 14986-CA
License compliance packet for outage planning. Assembled by L. Vandenberg, Regulatory Compliance,
04/29/2026. Part 1 is extracted from the license order. Part 2 is the Division of Dam Safety letter of March 18,
2026.
PART 1. LICENSE ARTICLES (EXTRACT)
Article 403. Minimum flows. The Licensee shall release not less than the following instantaneous flows, or
inflow adjusted for storage if the Commission so approves:
Period
Below Granite Bar Dam (cfs)
Below Sorrel Dam (cfs)
Purpose
July 1 to September 30
100
140
Rearing
October 1 to December 31
220
250
Fall-run spawning
January 1 to March 31
180
200
Incubation
April 1 to June 30
200
250
Outmigration
Flows may be released through any combination of units, outlets and spill gates. A release below the
minimum for any cause shall be reported to the Commission and the resource agencies within 24 hours, with a
written report in 30 days.
Article 404. Continuity. Minimum flows shall be maintained at all times, including during outages and
equipment failures. The Licensee shall have a means of release in place that does not depend on the equipment
being serviced.
Article 405. Ramping. Below Granite Bar Dam, flow shall not be reduced faster than 150 cfs per hour or 400
cfs per day. Below Sorrel Dam, 100 cfs per hour from October 1 to March 31 and 200 cfs per hour otherwise.
Emergency operation is excepted and shall be reported.
Article 408. Run of schedule. Releases shall be held level through each day. Peaking for power is not
authorized.
Article 411. Work in the channel at Sorrel. To protect spawning gravels downstream of the draft tubes,
setting or pulling draft tube stoplogs, unwatering a draft tube, and any other work in the tailrace at Sorrel shall
be confined to July 1 through October 15. The tailrace shall be clear of stoplogs, pumps and hoses by the end
of October 15. The Commission has not granted a variance to this article.
Article 412. Agency notice. The Licensee shall notify the U.S. Fish and Wildlife Service, the National
Marine Fisheries Service and the California Department of Fish and Wildlife not less than 30 days before any
planned work that transfers all of the release at either dam from the generating units to another outlet, or that
takes a flow release facility out of service.
Article 415. Spill gates. All spill gates at Sorrel Dam shall be operable from December 1 to April 15.
Article 417. Flow records. The Licensee shall record 15-minute flow below each dam and file an annual
summary by March 1.

--- page 2 of 2 ---
P-14986-CA compliance packet, rev. 04/29/2026
Page 2
PART 2. LETTER
FEDERAL ENERGY REGULATORY COMMISSION
Office of Energy Projects
Division of Dam Safety and Inspections, San Francisco Regional Office
March 18, 2026
In reply refer to: P-14986-CA, Granite Bar Dam
Ms. Diane Andrews
Assistant General Manager, Operations
Guadalupe Crest Municipal Water District
San Jose, California
Subject: Part 12 inspection follow-up, Granite Bar penstock
Dear Ms. Andrews:
We have reviewed the December 2025 consultant safety inspection report. Recommendation 7 calls for an
interior inspection of the 9-foot-diameter steel penstock, including shell thickness readings at 24 stations, the
bifurcation crotch plate welds and the lining. The last interior inspection was in 2016.
Please complete the inspection and file a report signed by your independent consultant by December 31,
2026. The report should state remaining life at the measured corrosion rate and list any repairs with dates.
Your January 22 letter asked to hold the inspection to spring 2027. We do not agree. The 2016 readings
showed up to 18 percent section loss at stations 14 and 15, and ten years have passed. If you believe the date
cannot be met, file a request with supporting reasons at least 60 days before it.
If you have questions please contact this office.
Sincerely,
Regional Engineer
```

## 07\_T1\_Oil\_Report\_BA-26-20817.pdf

[Open the file](inputs/07_T1_Oil_Report_BA-26-20817.pdf) · PDF, 4 KB

```
BA-26-20817  Granite Bar T1
Page 1
Basin Analytical Oil Laboratory
Transformer oil report no. BA-26-20817. Reported 04/24/2026.
Customer
Guadalupe Crest Municipal Water District, Hydro Division
Equipment
Granite Bar T1, generator step-up, 35 MVA, 13.8 / 60 kV, 3 phase, built 1988
Oil
5,900 gal mineral oil, conservator with bladder
Tap changer
De-energized type, in main tank. No load tap changer.
Sample
Bottom valve, syringe, 04/14/2026, oil temp. 54 C, load 22 MVA. Sampled by M. Crawford
Dissolved gas, ASTM D3612
Gas (ppm)
04/12/22
04/18/23
04/16/24
04/22/25
10/07/25
04/14/26
Hydrogen H2
18
22
26
35
68
118
Methane CH4
12
14
15
19
30
44
Ethane C2H6
20
22
24
25
27
30
Ethylene C2H4
9
10
12
16
29
46
Acetylene C2H2
ND
ND
0.6
3
14
41
Carbon monoxide CO
240
255
262
270
288
300
TDCG
299
323
340
368
456
579
Carbon dioxide CO2
2850
2910
3040
3120
3260
3390
Oxygen O2
2100
2240
2180
2310
2260
2290
Nitrogen N2
58100
57700
59200
58800
59000
59400
TDCG is the sum of hydrogen, methane, ethane, ethylene, acetylene and carbon monoxide. ND is less than 0.5
ppm.
Oil quality
Test
04/22/25
04/14/26
In-service guide
Moisture D1533 (ppm)
12
14
35 max
Dielectric breakdown D1816, 2 mm (kV)
49
47
40 min
Acid number D974 (mg KOH/g)
0.06
0.07
0.20 max
Interfacial tension D971 (dyn/cm)
32
31
25 min
2-furaldehyde D5837 (ppb)
140
155
-
Status
TDCG 579 ppm. CONDITION 1 (limit 720 ppm). Continue normal operation. Next sample: 12 months.
Status is set on TDCG only, as chosen on the customer account form (2009). Single-gas, rate and ratio evaluation is not included in this
service level and is available on request.
Sample history notes
10/07/25: extra sample at customer request after 60 kV line fault of 09/28/25.
04/14/26: routine annual.
```

## 08\_Norcastle\_Proposal\_26-1140\_R2.pdf

[Open the file](inputs/08_Norcastle_Proposal_26-1140_R2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Norcastle 26-1140 R2. Commercial in confidence.
Page 1
Norcastle Electric Machine Services
Proposal 26-1140, Revision 2, April 30, 2026
To: Guadalupe Crest Municipal Water District, Hydro Division, San Jose
Project: Granite Bar Unit 2 stator rewind (your CP-4471)
1. Scope
Remove rotor. Strip and replace all 216 stator coils with Class F epoxy-mica coils. Core loop test before
and after. Re-wedge, new RTDs, new circuit rings and neutral leads. Head cover off for replacement of
wicket gate bushings and seals while the unit is apart. Reassemble, align, dry out, high-potential test,
support commissioning to 14.5 MW.
2. Schedule
Coils ship from our plant November 2 and reach site November 9, 2026. We are on site from Monday,
November 16, 2026. That slot is held for you until June 12, 2026. If it is released, the next one is
September 2027.
Basis
Weeks
Last day
Price
Base: one 10-hour shift, 6 days
16
March 7, 2027
$2,460,000
Alternate: two 10-hour shifts, 6 days, from day one
11
January 31, 2027
$2,880,000
Weeks (base)
Work
1 to 2
Mobilize, uncouple, rotor and head cover out
3 to 7
Strip, clean, core repair allowance (5 days), bushings
8
Core loop test. Hold point with Owner
9 to 13
Wind, braze, connect, wedge
14 to 15
Rotor in, head cover on, align
16
Dry out, tests, commissioning
The base durations carry 5 days for core iron repair. On four like machines since 2018 our final date moved
by 0, 0, 1 and 3 weeks, the last due to core damage found at the loop test.
3. Owner provides
1
Two mechanics and one electrician for the whole job.
2
Use of the powerhouse bridge crane. Rotor lift is 61 tons on a 75-ton crane. Current certification and
proof load test must be in hand before our first lift.
3
Spiral case and draft tube drained, dry and under clearance from week 1 to week 15. Our people are in
the turbine pit and on open wicket gates the whole time.
4
Warm, dry laydown on the generator floor.
5
Clearance coordination with the unit that stays in service.
4. Delay
Standby caused by Owner, including loss of clearance, is $9,500 per calendar day.

--- page 2 of 2 ---
Norcastle 26-1140 R2. Commercial in confidence.
Page 2
5. Adding a second shift later
If Owner starts on the base schedule, a second shift can be added for the winding and reassembly work
after the week 8 hold point. Order in writing by Friday, January 8, 2027. The price is $185,000 and the last
day moves from March 7 to February 14, 2027. The option lapses if not used. We cannot add it after that
date because the second crew will be assigned elsewhere.
6. Terms
Price is firm to June 12, 2026. Payment by milestone: 30% coils, 30% core test, 30% commissioning, 10%
at 60 days. Warranty five years.
Submitted by Norcastle Electric Machine Services, Field Projects, Stockton, California
```

## 09\_Condition\_Report\_R-26-03.docx

[Open the file](inputs/09_Condition_Report_R-26-03.docx) · Word document, 38 KB

#### Condition Report R-26-03: Calder River Hydro

Prepared by Ruben Payne, Plant Engineer. April 30, 2026. Covers findings from the winter inspections and open items that feed the FY27 outage list. Costs and crew are in CMMS, not here.

##### 1. Granite Bar fixed-cone valve (WO 26-0441)

Dye check on January 14 found cracks at the hood end of four of the six vanes, longest 11 inches. Cause is vibration at high opening. Since January 15 the valve is tagged to 45 percent opening, which is about 45 percent of the full-open flow in the unit data sheet.

The fix is a new hood and vane assembly, then a stroke test to full open. The shop confirms delivery August 3. The job takes four weeks with the LLO guard gate closed and the conduit drained from start to finish. Once it passes the stroke test the full rating comes back.

I do not want the valve opened past 45 percent before then, other than to save the dam.

##### 2. Turbine shutoff valves TSV1 and TSV2 (WO 26-0448, 26-0447)

Both are the original 78-inch butterfly valves. Leak-by past the closed disc, measured at the scroll case drain:

| Valve      | 2021    | 2024    | 2026    |
|------------|---------|---------|---------|
| TSV1 (GB1) | 0.2 cfs | 0.3 cfs | 0.3 cfs |
| TSV2 (GB2) | 0.4 cfs | 1.1 cfs | 2.5 cfs |

TSV2 runs a steady stream at the bottom quadrant. The scroll case drain cannot keep up with it. In February we could not get a dry case for the GB2 annual on the valve alone, so we closed the headgate and took both units down for the four days.

The seat and seal are on the downstream face but the disc has to be unloaded, so either job needs the penstock empty. After this inspection the next planned dewatering is 2031.

##### 3. Penstock (WO 26-0440)

Our independent consultant is Hallmark Dam Engineers. They want one week after dewatering for readings and two or three days after that for anything we have to grind and recheck. Their signed report takes six weeks from the last field day.

##### 4. Station battery, Granite Bar (WO 26-0452)

Sixty vented lead-acid cells, installed 2007. Eight-hour discharge test to 1.75 V per cell:

| Test date  | Capacity, % of manufacturer rating |
|------------|------------------------------------|
| March 2018 | 101                                |
| March 2023 | 91                                 |
| March 2026 | 76                                 |

It carries the breaker trip coils, the protective relays, governor shutdown solenoids and emergency lube oil pumps for both units. Two cells were jumpered out in April. Float voltage and specific gravity are otherwise even. Replacement takes both units off for the week.

##### 5. Sorrel Unit 1 hub (WO 26-0470)

Blade trunnion seals are passing oil into the water passage. Make-up to the hub (ISO 68 mineral turbine oil):

| Month    | Make-up (gal) |
|----------|---------------|
| January  | 4             |
| February | 9             |
| March    | 17            |
| April    | 27            |

Operators saw a light sheen in the tailrace on April 3 and again on April 21. Each time they put out boom and it was gone in about an hour. Logged as under 42 gallons, no report made.

Seal kit is special order, due August 31. Work needs the draft tube unwatered behind stoplogs, four weeks including the annual inspection. SR2 can run while SR1 is down.

##### 6. Sorrel Unit 2 runner (WO 26-0475)

Cavitation on the suction side near the blade tips, all five blades. Deepest pit 3/16 inch against 5/32 inch in the 2023 survey. Blade section there is 1-1/4 inch. Total area about 40 square inches per blade. No cracks on dye check. No change in output or vibration.

##### 7. Sorrel Unit 3 guide bearing (WO 26-0479)

Metal temperature has gone from 62 C to 71 C in a year at the same load. Alarm is 80 C, trip 85 C. Oil sample shows babbitt. New bearing arrives in July.

##### 8. Sorrel Unit 2 exciter (WO 26-0488)

Analog set from 1991. The maker stopped support in 2019. We hold two spare regulator cards and one spare bridge. No exciter trips in the past five years.

##### 9. Arroyo Unit 1 (WO 26-0491)

At 31,000 hours since overhaul, against the maker's 32,000. Mechanical seal weeping. It can only come apart when the aqueduct is down.

##### 10. Not on the list

T1: see the lab report. I have not looked at it in detail. Relays at Granite Bar were last calibrated in August 2020, all in tolerance.

## 10\_FY27\_Budget\_Instructions.docx

[Open the file](inputs/10_FY27_Budget_Instructions.docx) · Word document, 37 KB

#### FY27 budget: Hydro Division

To: Hydro Division  
From: Barbara Choi, Budget Office  
Date: May 7, 2026

This is what is set and what I still need from Hydro for the July 1 budget.

| Item                                                       | FY27         |
|------------------------------------------------------------|--------------|
| Hydro outage O&M (contracts, materials, overtime)          | \$2,200,000  |
| Project CP-4471, GB2 rewind, Board authorized January 2026 | \$2,900,000  |
| Hydro power revenue                                        | Open         |
| FY26 adopted hydro power revenue, for reference            | \$11,860,000 |

The outage O&M figure is final. It was cut from a request of \$2.64 million. There is no second round, and I would not plan on a mid-year transfer.

CP-4471 covers the Norcastle contract and nothing else. Any balance goes back to the capital reserve and cannot be used for O&M. Anything over the authorization has to go to the Board.

For revenue I book one number, and the rate stabilization fund covers the year if we come in under it. The fund holds \$2.6 million for this purpose. I also want the low and the high so I can tell the Board what the fund is exposed to.

Conventions, so that your number matches mine:

- Use the 52 water operations weeks as the fiscal year for energy. Price a week at the month its Monday falls in. Week 1 takes July.

- Capacity payments run on twelve calendar months, July to June.

- Take 2 percent off energy for forced outages. Do not take anything off capacity for them.

- Revenue is at the PPA meter. Lost capacity payments come off revenue and are not an O&M cost.

- Whole-dollar weekly detail in the workbook, nearest \$10,000 in anything the Board sees.

## 11\_RevA\_Comments\_Thread.eml

[Open the file](inputs/11_RevA_Comments_Thread.eml) · email, 3 KB

```
From: Mason Fields <mfields@guadalupecrestwater.org>
To: Diane Andrews <dandrews@guadalupecrestwater.org>
Cc: Jorge Yang <jyang@guadalupecrestwater.org>, Marvin Crawford <mcrawford@guadalupecrestwater.org>
Date: Fri, 08 May 2026 16:41:10 -0700
Subject: FW: RE: Rev A outage calendar, comments

Diane,

Comments on Rev A are below. I have not changed anything yet.

Mason

-----
From: Nancy Bergstrom (Tamarack Community Energy Authority)
To: Mason Fields
Date: Friday, May 8, 2026 2:15 PM
Subject: RE: Rev A outage calendar, comments

Hi Mason,

Thanks for the early look. Two things from our side. October has been hot the last three years and we are short capacity through the 31st, so we would much prefer Granite Bar stays whole until November. March works well for us. Our spring position is long and we will hardly miss it.

I still need the formal schedule by June 1. Your calendar is helpful but it is not the Exhibit F form and I can't count it as notice of anything.

Nancy

-----
From: Marvin Crawford
To: Mason Fields
Date: Thursday, May 7, 2026 11:02 AM
Subject: RE: Rev A outage calendar, comments

T1 is fine for March. Lab has it Condition 1 again and the oil tests clean. I would sooner use October for the relays. They are two weeks with my whole bench and the NERC tag makes me nervous. I can't put a crew on the relays and a crew on T1 in the same week, I have five people.

If T1 has to come open I need Delta Oil Services for the processing rig. They want 60 days.

Battery: agree it can wait if money is short. It floats fine.

Marvin

-----
From: Jorge Yang
To: Mason Fields
Date: Wednesday, May 6, 2026 6:20 PM
Subject: RE: Rev A outage calendar, comments

We always do the plant outage in March so the operators know the drill. My one gripe is that March is when the river is up. Last year we had 900 going through the cone valve for two weeks and it shook the whole valve house.

GB2 is holding 11 megawatts with no change in the PD readings since December. GB1 runs fine.

For the rewind I need somebody to tell me how we are isolating GB2 with GB1 running. Norcastle's lead asked me the same thing on the walkdown.

Jorge

-----
From: Lauren Vandenberg
To: Mason Fields
Date: Wednesday, May 6, 2026 10:37 AM
Subject: RE: Rev A outage calendar, comments

The penstock date is in the San Francisco office letter. I would not expect a second answer from them.

I do the agency notices under 412 but somebody has to give me the dates.

Lauren

-----
From: Michael Johnston
To: Mason Fields
Date: Tuesday, May 5, 2026 8:48 AM
Subject: RE: Rev A outage calendar, comments

New forecast went out yesterday, use that one and not the January version. People keep asking if I can hold water back during outages. I can't. The reservoir has to be down by November 1 and the diverters take what they take.

Mike

-----
From: Mason Fields
Sent: Friday, April 24, 2026 4:12 PM
To: Jorge Yang; Marvin Crawford; Lauren Vandenberg; Michael Johnston; Ruben Payne; Nancy Bergstrom
Subject: Rev A outage calendar, comments

All,

Rev A is attached. It is last year's layout with the rewind dropped in. Two shifts on the rewind because it saves five weeks of GB2 at 14.5 MW, about 12,000 MWh. Comments by May 8 please.

Mason
```

## 12\_Drawing\_GB-M-010\_RevD.pdf

[Open the file](inputs/12_Drawing_GB-M-010_RevD.pdf) · PDF, 23 KB

```
GUADALUPE CREST MUNICIPAL WATER DISTRICT
GRANITE BAR DAM AND POWERHOUSE
WATER PASSAGE AND MAIN POWER SCHEMATIC
DWG GB-M-010   REV D   03/11/2024   NOT TO SCALE
GRANITE BAR RESERVOIR
MAX 926.0   CREST 912.0
DAM
HEADGATE
PENSTOCK  9 FT DIA
TSV1  78 IN
52-G1
TO TAILRACE EL. 598
TSV2  78 IN
52-G2
TO TAILRACE EL. 598
13.8 KV
T1  35 MVA
13.8 / 60 KV
52-T1
60 KV TO
CALDER JCT
LLO GUARD GATE
LOW-LEVEL OUTLET CONDUIT  78 IN
FCV  72 IN
FIXED CONE
TO PLUNGE POOL
30 IN BYPASS, SEPARATE INTAKE, BLOCK 9
HAND OPERATED
TO PLUNGE POOL
NOTES
1. ONE PENSTOCK SERVES BOTH UNITS.  SINGLE BIFURCATION AT STA 9+40.
2. LLO CONDUIT IS INDEPENDENT OF THE PENSTOCK.
3. PLUNGE POOL AND TAILRACE JOIN AT THE GAUGE, 600 FT DOWNSTREAM.
GB1
GB2
```
