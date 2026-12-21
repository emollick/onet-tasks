# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-017\_availability\_workbook\_rev0.xlsx

[Open the file](output/26-017_availability_workbook_rev0.xlsx) · Excel workbook, 171 KB

**Sheet: Results**

| Mill Creek Central Plant: availability results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |
| Values: plant record and library, no what-ifs. |   |   |   |   |   |   |
| Plant availability and short hours |   |   |   |   |   |   |
| Load level |   | Load | Hours per year | Plant availability | Short hours per year |   |
| Level 1 |   | Up to 1,200 tons | 5087 | 0.9992 | 4.0354 |   |
| Level 2 |   | Over 1,200 to 1,800 tons | 1634 | 0.9991 | 1.5152 |   |
| Level 3 |   | Over 1,800 to 2,400 tons | 1030 | 0.9987 | 1.3497 |   |
| Level 4 |   | Over 2,400 to 3,600 tons | 1009 | 0.9925 | 7.5604 |   |
| Year |   | All loads, weighted by hours | 8760 | 0.9983 | 14.4608 |   |
| Availability of each group of blocks |   |   |   |   |   |   |
| Group of blocks |   |   | Level 1 | Level 2 | Level 3 | Level 4 |
| Shared event SE-UTIL |   |   | 0.9998 | 0.9998 | 0.9998 | 0.9998 |
| Power supply: UTIL-A/TX-A, UTIL-B/TX-B |   |   | 1 | 1 | 1 | 1 |
| Switchgear SWGR-1 |   |   | 1 | 1 | 1 | 1 |
| Controllers: PLC-1, PLC-2 |   |   | 1 | 1 | 1 | 1 |
| Control network NET-1 |   |   | 0.9995 | 0.9995 | 0.9995 | 0.9995 |
| Chiller trains 1 to 4 |   |   | 1 | 0.9999 | 0.9999 | 0.9937 |
| Tower cells CT-1 to CT-5 |   |   | 1 | 1 | 1 | 1 |
| Distribution pumps DP-1 to DP-3 |   |   | 1 | 1 | 0.9996 | 0.9996 |
| Headers HDR-1 |   |   | 1 | 1 | 1 | 1 |
| Importance ranking, by hours owned over the year |   |   |   |   |   |   |
| Rank | Tag | Unit | Availability | Structural weight | Hours owned per year | Half-repair gain, h per year |
| 1 | NET-1 | Control network core switch and fiber | 0.9995 | 0.9988 | 4.1201 | 2.0596 |
| 2 | CH-1 | Centrifugal chiller 1 | 0.9592 | 0.01 | 3.5906 | 1.7579 |
| 3 | CH-2 | Centrifugal chiller 2 | 0.9703 | 0.0113 | 2.9476 | 1.4516 |
| 4 | CH-4 | Centrifugal chiller 4 | 0.9783 | 0.0123 | 2.3333 | 1.1539 |
| 5 | SE-UTIL | Shared event: both utility services lost together | 0.9998 | 0.9986 | 2.122 | 1.0609 |
| 6 | CH-3 | Centrifugal chiller 3 | 0.988 | 0.0134 | 1.4176 | 0.7045 |
| 7 | CWP-3 | Condenser water pump 3 | 0.9943 | 0.0134 | 0.6637 | 0.3309 |
| 8 | CWP-4 | Condenser water pump 4 | 0.9943 | 0.0121 | 0.601 | 0.2996 |
| 9 | CWP-2 | Condenser water pump 2 | 0.9943 | 0.0111 | 0.5503 | 0.2743 |
| 10 | DP-1 | Distribution pump 1, with VFD | 0.9886 | 0.0053 | 0.5291 | 0.263 |
| 10 | DP-2 | Distribution pump 2, with VFD | 0.9886 | 0.0053 | 0.5291 | 0.263 |
| 10 | DP-3 | Distribution pump 3, with VFD | 0.9886 | 0.0053 | 0.5291 | 0.263 |
| 13 | CWP-1 | Condenser water pump 1 | 0.9943 | 0.0097 | 0.4814 | 0.24 |
| 14 | SWGR-1 | Main switchgear and MCC lineup with auto transfer | 1 | 0.9984 | 0.3594 | 0.1797 |
| 15 | HDR-1 | Chilled water supply and return headers, expansion tank | 1 | 0.9984 | 0.3115 | 0.1557 |
| 16 | STR-3 | VFD for CH-3 | 0.9978 | 0.0133 | 0.2537 | 0.1267 |
| 17 | STR-4 | Solid state starter for CH-4 | 0.9978 | 0.012 | 0.2297 | 0.1147 |
| 18 | STR-2 | Solid state starter for CH-2 | 0.9978 | 0.011 | 0.2103 | 0.105 |
| 19 | STR-1 | Solid state starter for CH-1 | 0.9978 | 0.0097 | 0.184 | 0.0919 |
| 20 | CT-1 | Cooling tower cell 1 | 0.9902 | 0.0001 | 0.0057 | 0.0028 |
| 20 | CT-2 | Cooling tower cell 2 | 0.9902 | 0.0001 | 0.0057 | 0.0028 |
| 20 | CT-3 | Cooling tower cell 3 | 0.9902 | 0.0001 | 0.0057 | 0.0028 |
| 20 | CT-4 | Cooling tower cell 4 | 0.9902 | 0.0001 | 0.0057 | 0.0028 |
| 20 | CT-5 | Cooling tower cell 5 | 0.9902 | 0.0001 | 0.0057 | 0.0028 |
| 25 | UTIL-A | Utility service A, 13.2 kV | 0.9993 | 0.0009 | 0.0054 | 0.0027 |
| 25 | UTIL-B | Utility service B, 13.2 kV | 0.9993 | 0.0009 | 0.0054 | 0.0027 |
| 27 | TX-A | Transformer, 13.2 kV / 4.16 kV | 0.9998 | 0.0009 | 0.0012 | 0.0006 |
| 27 | TX-B | Transformer, 13.2 kV / 4.16 kV | 0.9998 | 0.0009 | 0.0012 | 0.0006 |
| 29 | PLC-1 | Plant controller, lead | 0.9999 | 0.0001 | 0 | 0 |
| 29 | PLC-2 | Plant controller, standby | 0.9999 | 0.0001 | 0 | 0 |
| Hours owned do not add up to the total short hours where there is redundancy: an hour lost with two units down at once is owned by both. Units with equal hours share a rank. SE-UTIL is the loss of both utility services together, carried as its own block. Figures are rounded for display only: totals … |   |   |   |   |   |   |

**Sheet: Unit values**

| Unit values |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| To try a repair time: type it in the yellow what-if MTTR cell of one unit here, or of a whole pool on the Group values sheet. The year and the ranking follow. Clear the cell to go back. Changed values turn orange. |   |   |   |   |   |   |   |   |   |   |   |   |
| Availability = MTBF / (MTBF + MTTR). Units in a pool carry the pooled value. + joins work orders that are one outage. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Plant availability | Short hours per year |   |   |   |   |   |   |   |   |
| Year, values in use |   |   | 0.9983 | 14.4608 |   |   |   |   |   |   |   |   |
| Year, sourced values (no what-ifs) |   |   | 0.9983 | 14.4608 |   |   |   |   |   |   |   |   |
| Tag | Unit | Value group | Source | Work order numbers, or library line | MTBF, h | MTTR, h | What-if MTBF, h | What-if MTTR, h | MTBF in use, h | MTTR in use, h | Availability in use | Availability, sourced |
| SE-UTIL | Shared event: both utility services lost together | SE-UTIL | Record, 2 failures | 25-1090 + 25-1091, 25-1234 + 25-1236 | 8757.88 | 2.125 |   |   | 8757.88 | 2.125 | 0.9998 | 0.9998 |
| UTIL-A | Utility service A, 13.2 kV | UTIL | Record, 5 failures, pool of 2 | 24-1127, 25-1049, 25-1187, 24-1174, 26-1006 | 7003 | 5 |   |   | 7003 | 5 | 0.9993 | 0.9993 |
| UTIL-B | Utility service B, 13.2 kV | UTIL | Record, 5 failures, pool of 2 | 24-1127, 25-1049, 25-1187, 24-1174, 26-1006 | 7003 | 5 |   |   | 7003 | 5 | 0.9993 | 0.9993 |
| TX-A | Transformer, 13.2 kV / 4.16 kV | TX | Library XFMR-LIQ, issue 2026-1 | 0.0082 failures per unit-year, 165 h. No failure on record. | 1,068,292.68 | 165 |   |   | 1,068,292.68 | 165 | 0.9998 | 0.9998 |
| TX-B | Transformer, 13.2 kV / 4.16 kV | TX | Library XFMR-LIQ, issue 2026-1 | 0.0082 failures per unit-year, 165 h. No failure on record. | 1,068,292.68 | 165 |   |   | 1,068,292.68 | 165 | 0.9998 | 0.9998 |
| SWGR-1 | Main switchgear and MCC lineup with auto transfer | SWGR-1 | Library SWGR-LINEUP, issue 2026-1 | 0.012 failures per unit-year, 30 h. No failure on record. | 730000 | 30 |   |   | 730000 | 30 | 1 | 1 |
| PLC-1 | Plant controller, lead | PLC | Library PLC-HSBY, issue 2026-1 | 0.11 failures per unit-year, 6 h. One failure on record, 25-1020. | 79636.4 | 6 |   |   | 79636.4 | 6 | 0.9999 | 0.9999 |
| PLC-2 | Plant controller, standby | PLC | Library PLC-HSBY, issue 2026-1 | 0.11 failures per unit-year, 6 h. One failure on record, 25-1020. | 79636.4 | 6 |   |   | 79636.4 | 6 | 0.9999 | 0.9999 |
| NET-1 | Control network core switch and fiber | NET-1 | Record, 4 failures | 24-1145, 25-1043, 25-1117, 26-1028 | 4377.94 | 2.0625 |   |   | 4377.94 | 2.0625 | 0.9995 | 0.9995 |
| CH-1 | Centrifugal chiller 1 | CH-1 | Record, 9 failures | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107, 25-1118, 25-1193, 26-1013, 26-1051 | 1849.33 | 78.7222 |   |   | 1849.33 | 78.7222 | 0.9592 | 0.9592 |
| CH-2 | Centrifugal chiller 2 | CH-2 | Record, 7 failures | 24-1132, 24-1177, 25-1008, 25-1098, 25-1129, 25-1229, 26-1041 | 2406.68 | 73.5714 |   |   | 2406.68 | 73.5714 | 0.9703 | 0.9703 |
| CH-3 | Centrifugal chiller 3 | CH-3 | Record, 4 failures | 24-1220, 25-1065, 25-1146, 26-1004 | 3584.19 | 43.6875 |   |   | 3584.19 | 43.6875 | 0.988 | 0.988 |
| CH-4 | Centrifugal chiller 4 | CH-4 | Record, 6 failures | 24-1117, 24-1161, 25-1006, 25-1111, 25-1180, 26-1035 | 2831.96 | 62.75 |   |   | 2831.96 | 62.75 | 0.9783 | 0.9783 |
| STR-1 | Solid state starter for CH-1 | STR | Record, 5 failures, pool of 4 | 24-1136, 25-1150, 25-1101, 25-1115, 24-1129 | 13388.4 | 29.2 |   |   | 13388.4 | 29.2 | 0.9978 | 0.9978 |
| STR-2 | Solid state starter for CH-2 | STR | Record, 5 failures, pool of 4 | 24-1136, 25-1150, 25-1101, 25-1115, 24-1129 | 13388.4 | 29.2 |   |   | 13388.4 | 29.2 | 0.9978 | 0.9978 |
| STR-3 | VFD for CH-3 | STR | Record, 5 failures, pool of 4 | 24-1136, 25-1150, 25-1101, 25-1115, 24-1129 | 13388.4 | 29.2 |   |   | 13388.4 | 29.2 | 0.9978 | 0.9978 |
| STR-4 | Solid state starter for CH-4 | STR | Record, 5 failures, pool of 4 | 24-1136, 25-1150, 25-1101, 25-1115, 24-1129 | 13388.4 | 29.2 |   |   | 13388.4 | 29.2 | 0.9978 | 0.9978 |
| CWP-1 | Condenser water pump 1 | CWP | Record, 7 failures, pool of 4 | 24-1150, 25-1160, 24-1239, 25-1110, 25-1085, 25-1003, 25-1212 | 9524.93 | 54.3571 |   |   | 9524.93 | 54.3571 | 0.9943 | 0.9943 |
| CWP-2 | Condenser water pump 2 | CWP | Record, 7 failures, pool of 4 | 24-1150, 25-1160, 24-1239, 25-1110, 25-1085, 25-1003, 25-1212 | 9524.93 | 54.3571 |   |   | 9524.93 | 54.3571 | 0.9943 | 0.9943 |
| CWP-3 | Condenser water pump 3 | CWP | Record, 7 failures, pool of 4 | 24-1150, 25-1160, 24-1239, 25-1110, 25-1085, 25-1003, 25-1212 | 9524.93 | 54.3571 |   |   | 9524.93 | 54.3571 | 0.9943 | 0.9943 |
| CWP-4 | Condenser water pump 4 | CWP | Record, 7 failures, pool of 4 | 24-1150, 25-1160, 24-1239, 25-1110, 25-1085, 25-1003, 25-1212 | 9524.93 | 54.3571 |   |   | 9524.93 | 54.3571 | 0.9943 | 0.9943 |
| CT-1 | Cooling tower cell 1 | CT | Record, 13 failures, pool of 5 | 24-1124, 25-1069, 25-1225, 24-1169, 25-1105, 26-1040, 24-1204, 25-1137, 24-1130, 25-1044 + 25-1045, 26-1008, 25-1027, 25-1155 | 6654.23 | 66.0769 |   |   | 6654.23 | 66.0769 | 0.9902 | 0.9902 |
| CT-2 | Cooling tower cell 2 | CT | Record, 13 failures, pool of 5 | 24-1124, 25-1069, 25-1225, 24-1169, 25-1105, 26-1040, 24-1204, 25-1137, 24-1130, 25-1044 + 25-1045, 26-1008, 25-1027, 25-1155 | 6654.23 | 66.0769 |   |   | 6654.23 | 66.0769 | 0.9902 | 0.9902 |
| CT-3 | Cooling tower cell 3 | CT | Record, 13 failures, pool of 5 | 24-1124, 25-1069, 25-1225, 24-1169, 25-1105, 26-1040, 24-1204, 25-1137, 24-1130, 25-1044 + 25-1045, 26-1008, 25-1027, 25-1155 | 6654.23 | 66.0769 |   |   | 6654.23 | 66.0769 | 0.9902 | 0.9902 |
| CT-4 | Cooling tower cell 4 | CT | Record, 13 failures, pool of 5 | 24-1124, 25-1069, 25-1225, 24-1169, 25-1105, 26-1040, 24-1204, 25-1137, 24-1130, 25-1044 + 25-1045, 26-1008, 25-1027, 25-1155 | 6654.23 | 66.0769 |   |   | 6654.23 | 66.0769 | 0.9902 | 0.9902 |
| CT-5 | Cooling tower cell 5 | CT | Record, 13 failures, pool of 5 | 24-1124, 25-1069, 25-1225, 24-1169, 25-1105, 26-1040, 24-1204, 25-1137, 24-1130, 25-1044 + 25-1045, 26-1008, 25-1027, 25-1155 | 6654.23 | 66.0769 |   |   | 6654.23 | 66.0769 | 0.9902 | 0.9902 |
| DP-1 | Distribution pump 1, with VFD | DP | Record, 7 failures, pool of 3 | 24-1138, 25-1121, 24-1226, 25-1108, 26-1060, 25-1047, 25-1227 | 7415 | 85.2857 |   |   | 7415 | 85.2857 | 0.9886 | 0.9886 |
| DP-2 | Distribution pump 2, with VFD | DP | Record, 7 failures, pool of 3 | 24-1138, 25-1121, 24-1226, 25-1108, 26-1060, 25-1047, 25-1227 | 7415 | 85.2857 |   |   | 7415 | 85.2857 | 0.9886 | 0.9886 |
| DP-3 | Distribution pump 3, with VFD | DP | Record, 7 failures, pool of 3 | 24-1138, 25-1121, 24-1226, 25-1108, 26-1060, 25-1047, 25-1227 | 7415 | 85.2857 |   |   | 7415 | 85.2857 | 0.9886 | 0.9886 |
| HDR-1 | Chilled water supply and return headers, expansion tank | HDR-1 | Library PIPE-HDR, issue 2026-1 | 0.006 failures per unit-year, 52 h. No failure on record. | 1460000 | 52 |   |   | 1460000 | 52 | 1 | 1 |

**Sheet: Group values**

| Group values: record or library, after pooling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Failures, forced hours and exposure are added across the pool first. Two or more failures: record. None or one: library for both MTBF and MTTR. The shared event is always valued from the record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To try a value on a whole pool, type it in the yellow what-if cells. Leave them blank to use the sourced value. A what-if for a single unit goes on the Unit values sheet and takes precedence over one typed here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Failures needed, after pooling, to use the record |   |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Value group | Units | Library class | Kind | Units in pool | Failures | Forced hours | Exposure, h | Record MTBF, h | Record MTTR, h | Library MTBF, h | Library MTTR, h | Source used | MTBF, h | MTTR, h | What-if MTBF, h |
| SE-UTIL | Both utility services lost together |   | Shared event | 1 | 2 | 4.25 | 17520 | 8757.88 | 2.125 | n/a | n/a | Record | 8757.88 | 2.125 |   |
| UTIL | UTIL-A, UTIL-B | UTIL-FDR | Unit | 2 | 5 | 25 | 35040 | 7003 | 5 | 8342.86 | 4.2 | Record | 7003 | 5 |   |
| TX | TX-A, TX-B | XFMR-LIQ | Unit | 2 | 0 | 0 | 35040 | none | none | 1,068,292.68 | 165 | Library | 1,068,292.68 | 165 |   |
| SWGR-1 | SWGR-1 | SWGR-LINEUP | Unit | 1 | 0 | 0 | 17520 | none | none | 730000 | 30 | Library | 730000 | 30 |   |
| PLC | PLC-1, PLC-2 | PLC-HSBY | Unit | 2 | 1 | 7 | 35034 | 35027 | 7 | 79636.4 | 6 | Library | 79636.4 | 6 |   |
| NET-1 | NET-1 | NET-CORE | Unit | 1 | 4 | 8.25 | 17520 | 4377.94 | 2.0625 | 31285.7 | 4.5 | Record | 4377.94 | 2.0625 |   |
| CH-1 | CH-1 | CHLR-CENT | Unit | 1 | 9 | 708.5 | 17352.5 | 1849.33 | 78.7222 | 6488.89 | 58 | Record | 1849.33 | 78.7222 |   |
| CH-2 | CH-2 | CHLR-CENT | Unit | 1 | 7 | 515 | 17361.8 | 2406.68 | 73.5714 | 6488.89 | 58 | Record | 2406.68 | 73.5714 |   |
| CH-3 | CH-3 | CHLR-CENT | Unit | 1 | 4 | 174.75 | 14511.5 | 3584.19 | 43.6875 | 6488.89 | 58 | Record | 3584.19 | 43.6875 |   |
| CH-4 | CH-4 | CHLR-CENT | Unit | 1 | 6 | 376.5 | 17368.2 | 2831.96 | 62.75 | 6488.89 | 58 | Record | 2831.96 | 62.75 |   |
| STR | STR-1 to STR-4 | STRTR-MV | Unit | 4 | 5 | 146 | 67087.8 | 13388.4 | 29.2 | 46105.3 | 27 | Record | 13388.4 | 29.2 |   |
| CWP | CWP-1 to CWP-4 | PUMP-CENT | Unit | 4 | 7 | 380.5 | 67055 | 9524.93 | 54.3571 | 20857.1 | 49 | Record | 9524.93 | 54.3571 |   |
| CT | CT-1 to CT-5 | TWR-CELL | Unit | 5 | 13 | 859 | 87364 | 6654.23 | 66.0769 | 13272.7 | 61 | Record | 6654.23 | 66.0769 |   |
| DP | DP-1 to DP-3 | PUMP-CENT | Unit | 3 | 7 | 597 | 52502 | 7415 | 85.2857 | 20857.1 | 49 | Record | 7415 | 85.2857 |   |
| HDR-1 | HDR-1 | PIPE-HDR | Unit | 1 | 0 | 0 | 17520 | none | none | 1460000 | 52 | Library | 1460000 | 52 |   |

… (more columns in the original file)

**Sheet: Unit record**

| Unit record: exposure, failures and forced hours by unit |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |
| Exposure = calendar hours in service inside the window, less planned outage hours. Run hours are not used. |   |   |   |   |   |   |   |   |   |   |
| Window | Start (05/01/2024 00:00) |   |   | 2024-05-01 |   |   |   |   |   |   |
|   | End (05/01/2026 00:00) |   |   | 2026-05-01 |   |   |   |   |   |   |
|   | Window, hours |   |   | 17520 |   |   |   |   |   |   |
| Tag | Unit | Value group | Tag before 01/01/2025 | In service since | Calendar hours in window | Planned outage hours | Exposure, h | Failures | Forced hours | Work orders behind the failures (+ joins work orders that are one outage) |
| SE-UTIL | Shared event: both utility services lost together | SE-UTIL |   |   | 17520 | 0 | 17520 | 2 | 4.25 | 25-1090 + 25-1091, 25-1234 + 25-1236 |
| UTIL-A | Utility service A, 13.2 kV | UTIL |   | 2006-03-20 | 17520 | 0 | 17520 | 3 | 12.75 | 24-1127, 25-1049, 25-1187 |
| UTIL-B | Utility service B, 13.2 kV | UTIL |   | 2006-03-20 | 17520 | 0 | 17520 | 2 | 12.25 | 24-1174, 26-1006 |
| TX-A | Transformer, 13.2 kV / 4.16 kV | TX |   | 2006-03-20 | 17520 | 0 | 17520 | 0 | 0 | None on record |
| TX-B | Transformer, 13.2 kV / 4.16 kV | TX |   | 2006-03-20 | 17520 | 0 | 17520 | 0 | 0 | None on record |
| SWGR-1 | Main switchgear and MCC lineup with auto transfer | SWGR-1 |   | 2006-03-20 | 17520 | 0 | 17520 | 0 | 0 | None on record |
| PLC-1 | Plant controller, lead | PLC |   | 2019-10-07 | 17520 | 3 | 17517 | 0 | 0 | None on record |
| PLC-2 | Plant controller, standby | PLC |   | 2019-10-07 | 17520 | 3 | 17517 | 1 | 7 | 25-1020 |
| NET-1 | Control network core switch and fiber | NET-1 |   | 2019-10-07 | 17520 | 0 | 17520 | 4 | 8.25 | 24-1145, 25-1043, 25-1117, 26-1028 |
| CH-1 | Centrifugal chiller 1 | CH-1 |   | 2006-04-24 | 17520 | 167.5 | 17352.5 | 9 | 708.5 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107, 25-1118, 25-1193, 26-1013, 26-1051 |
| CH-2 | Centrifugal chiller 2 | CH-2 |   | 2006-04-24 | 17520 | 158.25 | 17361.8 | 7 | 515 | 24-1132, 24-1177, 25-1008, 25-1098, 25-1129, 25-1229, 26-1041 |
| CH-3 | Centrifugal chiller 3 | CH-3 |   | 2024-09-01 | 14568 | 56.5 | 14511.5 | 4 | 174.75 | 24-1220, 25-1065, 25-1146, 26-1004 |
| CH-4 | Centrifugal chiller 4 | CH-4 |   | 2013-05-06 | 17520 | 151.75 | 17368.2 | 6 | 376.5 | 24-1117, 24-1161, 25-1006, 25-1111, 25-1180, 26-1035 |
| STR-1 | Solid state starter for CH-1 | STR |   | 2006-04-24 | 17520 | 12.5 | 17507.5 | 2 | 54.25 | 24-1136, 25-1150 |
| STR-2 | Solid state starter for CH-2 | STR |   | 2006-04-24 | 17520 | 11.5 | 17508.5 | 1 | 46 | 25-1101 |
| STR-3 | VFD for CH-3 | STR |   | 2024-09-01 | 14568 | 4 | 14564 | 1 | 18.25 | 25-1115 |
| STR-4 | Solid state starter for CH-4 | STR |   | 2013-05-06 | 17520 | 12.25 | 17507.8 | 1 | 27.5 | 24-1129 |
| CWP-1 | Condenser water pump 1 | CWP |   | 2006-04-24 | 17520 | 19.5 | 17500.5 | 2 | 132.5 | 24-1150, 25-1160 |
| CWP-2 | Condenser water pump 2 | CWP |   | 2006-04-24 | 17520 | 17 | 17503 | 2 | 97.75 | 24-1239, 25-1110 |
| CWP-3 | Condenser water pump 3 | CWP |   | 2024-09-01 | 14568 | 14.5 | 14553.5 | 1 | 19.5 | 25-1085 |
| CWP-4 | Condenser water pump 4 | CWP |   | 2013-05-06 | 17520 | 22 | 17498 | 2 | 130.75 | 25-1003, 25-1212 |
| CT-1 | Cooling tower cell 1 | CT | T1 | 2017-04-10 | 17520 | 48 | 17472 | 3 | 189.75 | 24-1124, 25-1069, 25-1225 |
| CT-2 | Cooling tower cell 2 | CT | T2 | 2017-04-10 | 17520 | 48.5 | 17471.5 | 3 | 187 | 24-1169, 25-1105, 26-1040 |
| CT-3 | Cooling tower cell 3 | CT | T3 | 2017-04-10 | 17520 | 46 | 17474 | 2 | 127.75 | 24-1204, 25-1137 |
| CT-4 | Cooling tower cell 4 | CT | T4 | 2017-04-10 | 17520 | 44 | 17476 | 3 | 238 | 24-1130, 25-1044 + 25-1045, 26-1008 |
| CT-5 | Cooling tower cell 5 | CT | T5 | 2017-04-10 | 17520 | 49.5 | 17470.5 | 2 | 116.5 | 25-1027, 25-1155 |
| DP-1 | Distribution pump 1, with VFD | DP |   | 2018-02-12 | 17520 | 18.5 | 17501.5 | 2 | 134.75 | 24-1138, 25-1121 |
| DP-2 | Distribution pump 2, with VFD | DP |   | 2018-02-12 | 17520 | 19.5 | 17500.5 | 3 | 266.25 | 24-1226, 25-1108, 26-1060 |
| DP-3 | Distribution pump 3, with VFD | DP |   | 2018-02-12 | 17520 | 20 | 17500 | 2 | 196 | 25-1047, 25-1227 |
| HDR-1 | Chilled water supply and return headers, expansion tank | HDR-1 |   | 2006-03-20 | 17520 | 0 | 17520 | 0 | 0 | None on record |
| SE-UTIL is our tag for the shared event. Its exposure is the full window. The two shared events stay out of the UTIL-A and UTIL-B counts and hours, and the exposure of those units is left alone. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Forced outages**

| Forced outages behind the values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every work order coded F, sorted by what it counts to. Yellow cells are typed from the plant export; the shared event number is ours. One outage is one failure, from the first out of service to the last back in service. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A work order with a parent belongs to the parent's outage. A blank end is an outage still open when the export was run, cut off at the end of the window. Keep the sort order if rows are added: the work order lists are built down the page. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work orders with a shared event number count once to SE-UTIL and not to UTIL-A or UTIL-B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work order | Parent | Tag as logged | Shared event no. | Out of service | Back in service | Fail code | Description | Back in service, used | Tag now | Counts to | Outage no. | Failure | Outage hours | Value group | Work orders so far, this unit |
| 25-1090 |   | UTIL-A | S1 | 2025-05-20 18:15 | 2025-05-20 21:00 | UTL | BOTH SVCS lost, transmission fault. Plant down. | 2025-05-20 21:00 | UTIL-A | SE-UTIL | S1 | 1 | 2.75 | SE-UTIL | 25-1090 |
| 25-1091 |   | UTIL-B | S1 | 2025-05-20 18:15 | 2025-05-20 21:00 | UTL | BOTH SVCS lost, transmission fault. Plant down. See UTIL-A. | 2025-05-20 21:00 | UTIL-B | SE-UTIL | S1 | 0 | 0 | SE-UTIL | 25-1090 + 25-1091 |
| 25-1234 |   | UTIL-B | S2 | 2025-12-28 21:30 | 2025-12-28 23:00 | UTL | BOTH SVCS lost, utility bulk station. Plant down. See UTIL-A. | 2025-12-28 23:00 | UTIL-B | SE-UTIL | S2 | 1 | 1.5 | SE-UTIL | 25-1090 + 25-1091, 25-1234 |
| 25-1236 |   | UTIL-A | S2 | 2025-12-28 21:30 | 2025-12-28 23:00 | UTL | BOTH SVCS lost, utility bulk station. Plant down. | 2025-12-28 23:00 | UTIL-A | SE-UTIL | S2 | 0 | 0 | SE-UTIL | 25-1090 + 25-1091, 25-1234 + 25-1236 |
| 24-1127 |   | UTIL-A |   | 2024-06-26 17:45 | 2024-06-26 22:00 | UTL | Svc A lost, tree on line. Transferred to B, no effect on plant. | 2024-06-26 22:00 | UTIL-A | UTIL-A | 24-1127 | 1 | 4.25 | UTIL | 24-1127 |
| 25-1049 |   | UTIL-A |   | 2025-04-03 02:15 | 2025-04-03 08:45 | UTL | Svc A lost in storm. Plant on B. | 2025-04-03 08:45 | UTIL-A | UTIL-A | 25-1049 | 1 | 6.5 | UTIL | 24-1127, 25-1049 |
| 25-1187 |   | UTIL-A |   | 2025-10-29 11:00 | 2025-10-29 13:00 | UTL | Svc A lost, utility switching error. Plant on B. | 2025-10-29 13:00 | UTIL-A | UTIL-A | 25-1187 | 1 | 2 | UTIL | 24-1127, 25-1049, 25-1187 |
| 24-1174 |   | UTIL-B |   | 2024-09-18 14:30 | 2024-09-18 18:15 | UTL | Svc B lost, cable splice. Plant on A. | 2024-09-18 18:15 | UTIL-B | UTIL-B | 24-1174 | 1 | 3.75 | UTIL | 24-1174 |
| 26-1006 |   | UTIL-B |   | 2026-01-25 05:00 | 2026-01-25 13:30 | UTL | Svc B lost, ice. Plant on A. | 2026-01-25 13:30 | UTIL-B | UTIL-B | 26-1006 | 1 | 8.5 | UTIL | 24-1174, 26-1006 |
| 25-1020 |   | PLC-2 |   | 2025-02-11 10:00 | 2025-02-11 17:00 | CTL | Pwr supply failed, PLC-1 held plant. Replaced supply. | 2025-02-11 17:00 | PLC-2 | PLC-2 | 25-1020 | 1 | 7 | PLC | 25-1020 |
| 24-1145 |   | NET-1 |   | 2024-08-07 13:15 | 2024-08-07 15:30 | CTL | Core switch hung, plant lost control and tripped. Rebooted, firmware load. | 2024-08-07 15:30 | NET-1 | NET-1 | 24-1145 | 1 | 2.25 | NET-1 | 24-1145 |
| 25-1043 |   | NET-1 |   | 2025-03-19 04:30 | 2025-03-19 06:15 | CTL | Broadcast storm from bad card, plant tripped. Card pulled. | 2025-03-19 06:15 | NET-1 | NET-1 | 25-1043 | 1 | 1.75 | NET-1 | 24-1145, 25-1043 |
| 25-1117 |   | NET-1 |   | 2025-07-22 15:45 | 2025-07-22 18:45 | CTL | Core switch pwr supply failed, plant tripped. Replaced. | 2025-07-22 18:45 | NET-1 | NET-1 | 25-1117 | 1 | 3 | NET-1 | 24-1145, 25-1043, 25-1117 |
| 26-1028 |   | NET-1 |   | 2026-02-19 09:30 | 2026-02-19 10:45 | CTL | Fiber patch pulled in panel work, plant tripped. Reseated. | 2026-02-19 10:45 | NET-1 | NET-1 | 26-1028 | 1 | 1.25 | NET-1 | 24-1145, 25-1043, 25-1117, 26-1028 |
| 24-1125 |   | CH-1 |   | 2024-06-11 14:30 | 2024-06-13 08:00 | LUB | Tripped on low oil press. Oil pump motor grounded, replaced motor. | 2024-06-13 08:00 | CH-1 | CH-1 | 24-1125 | 1 | 41.5 | CH-1 | 24-1125 |
| 24-1139 |   | CH-1 |   | 2024-08-02 05:15 | 2024-08-03 07:30 | CTL | Trip on hi cond press, tower temps normal. Bad press xdcr, replaced and calibrated. | 2024-08-03 07:30 | CH-1 | CH-1 | 24-1139 | 1 | 26.25 | CH-1 | 24-1125, 24-1139 |
| 24-1200 |   | CH-1 |   | 2024-10-19 09:00 | 2024-10-23 09:30 | REF | Refrig leak at relief valve flange. Regasket, leak test, recharge. | 2024-10-23 09:30 | CH-1 | CH-1 | 24-1200 | 1 | 96.5 | CH-1 | 24-1125, 24-1139, 24-1200 |
| 25-1040 |   | CH-1 |   | 2025-03-08 07:00 | 2025-03-15 16:00 | CMP | Hi vib alarm then trip. Compressor opened up, thrust brg wiped. | 2025-03-15 16:00 | CH-1 | CH-1 | 25-1040 | 1 | 267 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 |
| 25-1042 | 25-1040 | CH-1 |   | 2025-03-12 13:00 | 2025-03-19 10:00 | CMP | Shaft seal found scored during teardown. Wait on seal kit, install, align, run in. | 2025-03-19 10:00 | CH-1 | CH-1 | 25-1040 | 0 | 0 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042 |
| 25-1107 |   | CH-1 |   | 2025-06-23 16:45 | 2025-06-25 02:30 | CTL | Guide vane actuator stuck at 40 pct. Replaced actuator. | 2025-06-25 02:30 | CH-1 | CH-1 | 25-1107 | 1 | 33.75 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107 |
| 25-1118 |   | CH-1 |   | 2025-07-30 11:30 | 2025-08-01 22:00 | LUB | Oil heater failed, refrig in oil, would not restart. New heater + oil change. | 2025-08-01 22:00 | CH-1 | CH-1 | 25-1118 | 1 | 58.5 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107, 25-1118 |
| 25-1193 |   | CH-1 |   | 2025-11-04 08:15 | 2025-11-05 03:15 | CTL | Evap flow switch nuisance trips. Replaced paddle switch. | 2025-11-05 03:15 | CH-1 | CH-1 | 25-1193 | 1 | 19 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107, 25-1118, 25-1193 |
| 26-1013 |   | CH-1 |   | 2026-02-06 10:00 | 2026-02-11 08:45 | TUB | Moisture in purge. Eddy current found 2 leaking cond tubes, plugged. | 2026-02-11 08:45 | CH-1 | CH-1 | 26-1013 | 1 | 118.75 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107, 25-1118, 25-1193, 26-1013 |
| 26-1051 |   | CH-1 |   | 2026-04-09 15:30 | 2026-04-11 14:45 | REF | Purge unit pumping out constantly. Leak at sight glass, repaired. | 2026-04-11 14:45 | CH-1 | CH-1 | 26-1051 | 1 | 47.25 | CH-1 | 24-1125, 24-1139, 24-1200, 25-1040 + 25-1042, 25-1107, 25-1118, 25-1193, 26-1013, 26-1051 |
| 24-1132 |   | CH-2 |   | 2024-07-16 13:15 | 2024-07-18 17:30 | LUB | Low oil press trip. Oil filter collapsed, cooler flushed. | 2024-07-18 17:30 | CH-2 | CH-2 | 24-1132 | 1 | 52.25 | CH-2 | 24-1132 |
| 24-1177 |   | CH-2 |   | 2024-09-27 06:45 | 2024-09-28 00:15 | CTL | Panel lost comms to starter. Replaced I/O board. | 2024-09-28 00:15 | CH-2 | CH-2 | 24-1177 | 1 | 17.5 | CH-2 | 24-1132, 24-1177 |
| 25-1008 |   | CH-2 |   | 2025-02-03 09:30 | 2025-02-10 13:00 | TUB | Tube leak at cond water box end. Plugged 3 tubes, dehydrate, recharge. | 2025-02-10 13:00 | CH-2 | CH-2 | 25-1008 | 1 | 171.5 | CH-2 | 24-1132, 24-1177, 25-1008 |
| 25-1098 |   | CH-2 |   | 2025-05-29 17:00 | 2025-05-31 08:00 | REF | Low refrig cutout. Leak at motor cooling line fitting. | 2025-05-31 08:00 | CH-2 | CH-2 | 25-1098 | 1 | 39 | CH-2 | 24-1132, 24-1177, 25-1008, 25-1098 |
| 25-1129 |   | CH-2 |   | 2025-08-12 12:30 | 2025-08-15 05:15 | MTR | Motor winding temp hi trip. Cooling orifice plugged. Megger OK, cleared. | 2025-08-15 05:15 | CH-2 | CH-2 | 25-1129 | 1 | 64.75 | CH-2 | 24-1132, 24-1177, 25-1008, 25-1098, 25-1129 |
| 25-1229 |   | CH-2 |   | 2025-12-15 08:00 | 2025-12-21 03:00 | CMP | Guide vane linkage broken, vanes closed. Fabricated pins, reassembled. | 2025-12-21 03:00 | CH-2 | CH-2 | 25-1229 | 1 | 139 | CH-2 | 24-1132, 24-1177, 25-1008, 25-1098, 25-1129, 25-1229 |
| 26-1041 |   | CH-2 |   | 2026-03-24 14:15 | 2026-03-25 21:15 | CTL | Trip on evap low temp, sensor drifted. Replaced RTD pair. | 2026-03-25 21:15 | CH-2 | CH-2 | 26-1041 | 1 | 31 | CH-2 | 24-1132, 24-1177, 25-1008, 25-1098, 25-1129, 25-1229, 26-1041 |
| 24-1220 |   | CH-3 |   | 2024-11-12 10:30 | 2024-11-13 08:30 | CTL | Controller locked up on restart. Factory reload of software. | 2024-11-13 08:30 | CH-3 | CH-3 | 24-1220 | 1 | 22 | CH-3 | 24-1220 |
| 25-1065 |   | CH-3 |   | 2025-04-22 07:45 | 2025-04-25 04:15 | REF | Leak at factory joint, economizer line. Warranty repair. | 2025-04-25 04:15 | CH-3 | CH-3 | 25-1065 | 1 | 68.5 | CH-3 | 24-1220, 25-1065 |
| 25-1146 |   | CH-3 |   | 2025-08-27 15:00 | 2025-08-28 20:45 | CTL | Expansion valve stepper failed. Warranty part. | 2025-08-28 20:45 | CH-3 | CH-3 | 25-1146 | 1 | 29.75 | CH-3 | 24-1220, 25-1065, 25-1146 |
| 26-1004 |   | CH-3 |   | 2026-01-13 09:15 | 2026-01-15 15:45 | LUB | Oil reclaim line plugged, low oil level trip. | 2026-01-15 15:45 | CH-3 | CH-3 | 26-1004 | 1 | 54.5 | CH-3 | 24-1220, 25-1065, 25-1146, 26-1004 |
| 24-1117 |   | CH-4 |   | 2024-05-20 13:45 | 2024-05-22 10:15 | CTL | Hi discharge temp trip. Guide vane out of cal, reset and stroked. | 2024-05-22 10:15 | CH-4 | CH-4 | 24-1117 | 1 | 44.5 | CH-4 | 24-1117 |
| 24-1161 |   | CH-4 |   | 2024-08-21 16:30 | 2024-08-24 15:45 | MTR | Motor ground fault. Moisture in terminal box, dried and re-terminated. | 2024-08-24 15:45 | CH-4 | CH-4 | 24-1161 | 1 | 71.25 | CH-4 | 24-1117, 24-1161 |
| 25-1006 |   | CH-4 |   | 2025-01-31 08:30 | 2025-02-04 04:30 | REF | Leak at purge suction. Cut out and re-brazed, recharge. | 2025-02-04 04:30 | CH-4 | CH-4 | 25-1006 | 1 | 92 | CH-4 | 24-1117, 24-1161, 25-1006 |
| 25-1111 |   | CH-4 |   | 2025-07-08 14:00 | 2025-07-09 18:15 | LUB | Low oil temp lockout. Replaced oil temp control valve. | 2025-07-09 18:15 | CH-4 | CH-4 | 25-1111 | 1 | 28.25 | CH-4 | 24-1117, 24-1161, 25-1006, 25-1111 |
| 25-1180 |   | CH-4 |   | 2025-10-20 11:15 | 2025-10-24 18:45 | CMP | Surge at part load. Diffuser ring seized, freed and reset. | 2025-10-24 18:45 | CH-4 | CH-4 | 25-1180 | 1 | 103.5 | CH-4 | 24-1117, 24-1161, 25-1006, 25-1111, 25-1180 |
| 26-1035 |   | CH-4 |   | 2026-03-03 09:00 | 2026-03-04 22:00 | CTL | No start, cond flow not proved. Replaced DP switch and wiring. | 2026-03-04 22:00 | CH-4 | CH-4 | 26-1035 | 1 | 37 | CH-4 | 24-1117, 24-1161, 25-1006, 25-1111, 25-1180, 26-1035 |
| 24-1136 |   | STR-1 |   | 2024-07-23 12:15 | 2024-07-24 19:45 | ELE | Starter SCR shorted. Replaced phase B stack. | 2024-07-24 19:45 | STR-1 | STR-1 | 24-1136 | 1 | 31.5 | STR | 24-1136 |
| 25-1150 |   | STR-1 |   | 2025-09-04 13:30 | 2025-09-05 12:15 | ELE | Control power xfmr failed. | 2025-09-05 12:15 | STR-1 | STR-1 | 25-1150 | 1 | 22.75 | STR | 24-1136, 25-1150 |
| 25-1101 |   | STR-2 |   | 2025-06-05 15:15 | 2025-06-07 13:15 | ELE | Contactor K1 welded. Replaced contactor and tips. | 2025-06-07 13:15 | STR-2 | STR-2 | 25-1101 | 1 | 46 | STR | 25-1101 |
| 25-1115 |   | STR-3 |   | 2025-07-17 10:45 | 2025-07-18 05:00 | ELE | VFD fault, DC bus hi. Replaced gate driver under warranty. | 2025-07-18 05:00 | STR-3 | STR-3 | 25-1115 | 1 | 18.25 | STR | 25-1115 |
| 24-1129 |   | STR-4 |   | 2024-06-27 14:30 | 2024-06-28 18:00 | ELE | Starter cooling fan failed, hi temp trip. | 2024-06-28 18:00 | STR-4 | STR-4 | 24-1129 | 1 | 27.5 | STR | 24-1129 |
| 24-1150 |   | CWP-1 |   | 2024-08-13 07:30 | 2024-08-15 13:30 | SEA | Mech seal blew. Replaced seal and sleeve. | 2024-08-15 13:30 | CWP-1 | CWP-1 | 24-1150 | 1 | 54 | CWP | 24-1150 |
| 25-1160 |   | CWP-1 |   | 2025-10-07 09:00 | 2025-10-10 15:30 | BRG | Inbd brg failed. Replaced brgs both ends, aligned. | 2025-10-10 15:30 | CWP-1 | CWP-1 | 25-1160 | 1 | 78.5 | CWP | 24-1150, 25-1160 |
| 24-1239 |   | CWP-2 |   | 2024-12-04 08:45 | 2024-12-05 21:00 | CPL | Coupling insert shredded. New insert, laser align. | 2024-12-05 21:00 | CWP-2 | CWP-2 | 24-1239 | 1 | 36.25 | CWP | 24-1239 |
| 25-1110 |   | CWP-2 |   | 2025-07-02 13:00 | 2025-07-05 02:30 | SEA | Seal leaking to floor, taken off. Seal replaced. | 2025-07-05 02:30 | CWP-2 | CWP-2 | 25-1110 | 1 | 61.5 | CWP | 24-1239, 25-1110 |
| 25-1085 |   | CWP-3 |   | 2025-05-14 10:15 | 2025-05-15 05:45 | ELE | Motor OL tripping. Loose lug at MCC bucket. | 2025-05-15 05:45 | CWP-3 | CWP-3 | 25-1085 | 1 | 19.5 | CWP | 25-1085 |
| 25-1003 |   | CWP-4 |   | 2025-01-15 07:15 | 2025-01-18 23:15 | MTR | Motor failed to ground. Sent out for rewind, spare installed. | 2025-01-18 23:15 | CWP-4 | CWP-4 | 25-1003 | 1 | 88 | CWP | 25-1003 |
| 25-1212 |   | CWP-4 |   | 2025-11-18 14:00 | 2025-11-20 08:45 | SEA | Mech seal replaced. | 2025-11-20 08:45 | CWP-4 | CWP-4 | 25-1212 | 1 | 42.75 | CWP | 25-1003, 25-1212 |
| 24-1124 |   | T1 |   | 2024-06-04 11:00 | 2024-06-07 13:30 | GBX | Fan gearbox low on oil, input shaft seal out. Rebuilt on deck. | 2024-06-07 13:30 | CT-1 | CT-1 | 24-1124 | 1 | 74.5 | CT | 24-1124 |

… (21 more rows and more columns in the original file)

**Sheet: Planned outages**

| Planned outages: hours taken out of exposure |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |
| Every work order coded P. Yellow cells are typed from the plant export. Planned outages are not failures. |   |   |   |   |   |   |
| Work order | Tag as logged | Tag now | Out of service | Back in service | Hours in window | Description |
| 24-1182 | PLC-1 | PLC-1 | 2024-10-15 09:00 | 2024-10-15 10:30 | 1.5 | Firmware patch and battery. Other controller carried plant. |
| 25-1171 | PLC-1 | PLC-1 | 2025-10-21 09:00 | 2025-10-21 10:30 | 1.5 | Firmware patch and battery. Other controller carried plant. |
| 24-1187 | PLC-2 | PLC-2 | 2024-10-17 09:00 | 2024-10-17 10:30 | 1.5 | Firmware patch and battery. Other controller carried plant. |
| 25-1175 | PLC-2 | PLC-2 | 2025-10-23 09:00 | 2025-10-23 10:30 | 1.5 | Firmware patch and battery. Other controller carried plant. |
| 24-1237 | CH-1 | CH-1 | 2024-12-09 07:00 | 2024-12-12 16:30 | 81.5 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 25-1237 | CH-1 | CH-1 | 2026-01-05 07:00 | 2026-01-08 21:00 | 86 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 24-1202 | CH-2 | CH-2 | 2024-11-11 07:00 | 2024-11-14 13:00 | 78 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 25-1184 | CH-2 | CH-2 | 2025-11-10 07:00 | 2025-11-13 15:15 | 80.25 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 25-1216 | CH-3 | CH-3 | 2025-12-01 07:00 | 2025-12-03 15:30 | 56.5 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 24-1230 | CH-4 | CH-4 | 2024-12-02 07:00 | 2024-12-05 09:45 | 74.75 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 25-1224 | CH-4 | CH-4 | 2025-12-08 07:00 | 2025-12-11 12:00 | 77 | Annual: oil/filter, brush cond tubes, relief vlv insp, calibrate safeties. |
| 24-1238 | STR-1 | STR-1 | 2024-12-09 08:00 | 2024-12-09 14:00 | 6 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 25-1232 | STR-1 | STR-1 | 2026-01-05 08:00 | 2026-01-05 14:30 | 6.5 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 24-1209 | STR-2 | STR-2 | 2024-11-11 08:00 | 2024-11-11 14:00 | 6 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 25-1189 | STR-2 | STR-2 | 2025-11-10 08:00 | 2025-11-10 13:30 | 5.5 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 25-1206 | STR-3 | STR-3 | 2025-12-01 08:00 | 2025-12-01 12:00 | 4 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 24-1232 | STR-4 | STR-4 | 2024-12-02 08:00 | 2024-12-02 14:15 | 6.25 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 25-1221 | STR-4 | STR-4 | 2025-12-08 08:00 | 2025-12-08 14:00 | 6 | Annual: clean, torque, IR and megger. Done w/ chiller annual. |
| 24-1103 | CWP-1 | CWP-1 | 2024-05-14 08:00 | 2024-05-14 11:00 | 3 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1201 | CWP-1 | CWP-1 | 2024-11-05 08:00 | 2024-11-05 12:00 | 4 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1062 | CWP-1 | CWP-1 | 2025-05-01 08:00 | 2025-05-01 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1185 | CWP-1 | CWP-1 | 2025-11-06 08:00 | 2025-11-06 11:30 | 3.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 26-1048 | CWP-1 | CWP-1 | 2026-04-14 08:00 | 2026-04-14 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1104 | CWP-2 | CWP-2 | 2024-05-20 08:00 | 2024-05-20 12:00 | 4 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1208 | CWP-2 | CWP-2 | 2024-11-11 08:00 | 2024-11-11 11:00 | 3 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1066 | CWP-2 | CWP-2 | 2025-05-06 08:00 | 2025-05-06 12:00 | 4 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1190 | CWP-2 | CWP-2 | 2025-11-11 08:00 | 2025-11-11 11:00 | 3 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 26-1053 | CWP-2 | CWP-2 | 2026-04-20 08:00 | 2026-04-20 11:00 | 3 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1213 | CWP-3 | CWP-3 | 2024-11-15 08:00 | 2024-11-15 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1068 | CWP-3 | CWP-3 | 2025-05-12 08:00 | 2025-05-12 11:00 | 3 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1197 | CWP-3 | CWP-3 | 2025-11-17 08:00 | 2025-11-17 12:00 | 4 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 26-1056 | CWP-3 | CWP-3 | 2026-04-24 08:00 | 2026-04-24 11:00 | 3 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1119 | CWP-4 | CWP-4 | 2024-05-29 08:00 | 2024-05-29 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1222 | CWP-4 | CWP-4 | 2024-11-20 08:00 | 2024-11-20 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1073 | CWP-4 | CWP-4 | 2025-05-16 08:00 | 2025-05-16 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 25-1205 | CWP-4 | CWP-4 | 2025-11-24 08:00 | 2025-11-24 12:30 | 4.5 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 26-1057 | CWP-4 | CWP-4 | 2026-04-29 08:00 | 2026-04-29 12:00 | 4 | Semi-annual: grease, check seal and alignment, clean strainer. |
| 24-1095 | T1 | CT-1 | 2024-05-08 07:00 | 2024-05-08 17:30 | 10.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1175 | T1 | CT-1 | 2024-10-09 07:00 | 2024-10-09 16:30 | 9.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1050 | CT-1 | CT-1 | 2025-04-16 07:00 | 2025-04-16 16:00 | 9 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1159 | CT-1 | CT-1 | 2025-10-15 07:00 | 2025-10-15 16:00 | 9 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 26-1042 | CT-1 | CT-1 | 2026-04-08 07:00 | 2026-04-08 17:00 | 10 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1097 | T2 | CT-2 | 2024-05-10 07:00 | 2024-05-10 17:30 | 10.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1185 | T2 | CT-2 | 2024-10-11 07:00 | 2024-10-11 15:30 | 8.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1051 | CT-2 | CT-2 | 2025-04-18 07:00 | 2025-04-18 17:30 | 10.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1157 | CT-2 | CT-2 | 2025-10-17 07:00 | 2025-10-17 17:00 | 10 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 26-1043 | CT-2 | CT-2 | 2026-04-10 07:00 | 2026-04-10 16:00 | 9 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1100 | T3 | CT-3 | 2024-05-13 07:00 | 2024-05-13 15:30 | 8.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1186 | T3 | CT-3 | 2024-10-14 07:00 | 2024-10-14 16:00 | 9 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1059 | CT-3 | CT-3 | 2025-04-21 07:00 | 2025-04-21 16:30 | 9.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1172 | CT-3 | CT-3 | 2025-10-20 07:00 | 2025-10-20 15:30 | 8.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 26-1045 | CT-3 | CT-3 | 2026-04-13 07:00 | 2026-04-13 17:30 | 10.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1099 | T4 | CT-4 | 2024-05-14 07:00 | 2024-05-14 15:30 | 8.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 24-1190 | T4 | CT-4 | 2024-10-15 07:00 | 2024-10-15 16:30 | 9.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1054 | CT-4 | CT-4 | 2025-04-22 07:00 | 2025-04-22 15:30 | 8.5 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |
| 25-1167 | CT-4 | CT-4 | 2025-10-21 07:00 | 2025-10-21 16:00 | 9 | Semi-annual: drain/clean basin, nozzles, gear oil, belts/shaft insp. |

… (19 more rows in the original file)

**Sheet: Library**

| Component library lines for the units in this plant |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |
| Harpeth Bend Reliability component library, issue 2026-1. Yellow cells are typed from the library. Library MTBF = 8,760 / failures per unit-year. |   |   |   |   |   |   |
| Library issue | 2026-1 |   |   |   |   |   |
| Library class | Description | Failures per unit-year | Mean repair time, h | Unit-years behind value | Jobs | Last reviewed |
| UTIL-FDR | Utility service, medium voltage, single | 1.05 | 4.2 | 198 | 14-006, 18-020, 19-022, 23-009 | 2026-02-17 |
| XFMR-LIQ | Transformer, liquid filled | 0.0082 | 165 | 486 | 14-006, 18-020, 19-022, 23-009 | 2026-02-17 |
| SWGR-LINEUP | Switchgear lineup, bus and main breakers | 0.012 | 30 | 417 | 14-006, 18-020, 19-022, 23-009 | 2026-02-17 |
| PLC-HSBY | Plant controller, one of a standby pair | 0.11 | 6 | 164 | 19-008, 22-018, 25-003 | 2026-01-19 |
| NET-CORE | Control network core switch | 0.28 | 4.5 | 87 | 19-008, 22-018, 25-003 | 2026-01-19 |
| CHLR-CENT | Centrifugal chiller, water cooled | 1.35 | 58 | 188 | 16-014, 18-020, 21-005, 24-012 | 2026-02-17 |
| STRTR-MV | Medium voltage starter or drive | 0.19 | 27 | 176 | 18-020, 21-005, 24-012 | 2026-02-17 |
| PUMP-CENT | Centrifugal pump, motor and coupling | 0.42 | 49 | 731 | 16-014, 18-020, 20-011, 21-005, 24-012 | 2026-02-17 |
| TWR-CELL | Cooling tower cell, fan, gearbox and basin | 0.66 | 61 | 243 | 16-014, 18-020, 21-005, 24-012 | 2026-02-17 |
| PIPE-HDR | Welded steel header with tank and fittings | 0.006 | 52 | 334 | 16-014, 18-020, 21-005 | 2026-02-17 |

**Sheet: Load levels**

| Load levels: hours and units needed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hourly average chilled water load, 05/01/2025 to 04/30/2026, plant trend export of 05/04/2026. Yellow cells are typed. Each step is over the first figure and up to and including the second. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tons per chiller train |   |   |   | 1200 |   |   |   |   |   |   |   |   |   |   |   |
| Tower cells per running train |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Tons per distribution pump |   |   |   | 1800 |   |   |   |   |   |   |   |   |   |   |   |
| Utility / transformer sides needed |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Controllers needed |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Over, tons | Up to, tons | May 2025 | Jun 2025 | Jul 2025 | Aug 2025 | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | Year, h | Trains needed |
| 0 | 200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 200 | 400 | 0 | 0 | 0 | 0 | 0 | 0 | 64 | 298 | 208 | 173 | 64 | 0 | 807 | 1 |
| 400 | 600 | 47 | 0 | 0 | 0 | 11 | 241 | 297 | 382 | 403 | 385 | 335 | 142 | 2243 | 1 |
| 600 | 800 | 65 | 0 | 0 | 1 | 43 | 118 | 114 | 56 | 108 | 85 | 145 | 80 | 815 | 1 |
| 800 | 1000 | 72 | 0 | 27 | 20 | 104 | 108 | 85 | 7 | 19 | 26 | 62 | 120 | 650 | 1 |
| 1000 | 1200 | 87 | 12 | 50 | 67 | 59 | 82 | 60 | 1 | 6 | 3 | 56 | 89 | 572 | 1 |
| 1200 | 1400 | 72 | 44 | 77 | 100 | 84 | 59 | 48 | 0 | 0 | 0 | 33 | 80 | 597 | 2 |
| 1400 | 1600 | 68 | 82 | 79 | 72 | 89 | 43 | 27 | 0 | 0 | 0 | 18 | 71 | 549 | 2 |
| 1600 | 1800 | 81 | 71 | 78 | 66 | 75 | 43 | 17 | 0 | 0 | 0 | 16 | 41 | 488 | 2 |
| 1800 | 2000 | 61 | 56 | 73 | 62 | 59 | 26 | 6 | 0 | 0 | 0 | 6 | 27 | 376 | 2 |
| 2000 | 2200 | 55 | 61 | 61 | 76 | 42 | 8 | 2 | 0 | 0 | 0 | 9 | 26 | 340 | 2 |
| 2200 | 2400 | 38 | 75 | 71 | 61 | 39 | 3 | 0 | 0 | 0 | 0 | 0 | 27 | 314 | 2 |
| 2400 | 2600 | 18 | 62 | 53 | 51 | 46 | 3 | 0 | 0 | 0 | 0 | 0 | 10 | 243 | 3 |
| 2600 | 2800 | 24 | 53 | 49 | 51 | 23 | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 214 | 3 |
| 2800 | 3000 | 14 | 47 | 39 | 52 | 16 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 3 |
| 3000 | 3200 | 18 | 78 | 38 | 42 | 21 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 199 | 3 |
| 3200 | 3400 | 15 | 70 | 41 | 16 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 3 |
| 3400 | 3600 | 9 | 9 | 8 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 3 |
| Hours |   | 744 | 720 | 744 | 744 | 720 | 744 | 720 | 744 | 744 | 672 | 744 | 720 | 8760 |   |
| Load levels: each needs a different set of units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Level | Load |   |   | Over, tons |   | Up to, tons |   | Hours per year |   | Sides | PLCs | Trains | Cells | Pumps |   |
| 1 | Up to 1,200 tons |   |   | 0 |   | 1200 |   | 5087 |   | 1 | 1 | 1 | 1 | 1 |   |
| 2 | Over 1,200 to 1,800 tons |   |   | 1200 |   | 1800 |   | 1634 |   | 1 | 1 | 2 | 2 | 1 |   |
| 3 | Over 1,800 to 2,400 tons |   |   | 1800 |   | 2400 |   | 1030 |   | 1 | 1 | 2 | 2 | 2 |   |
| 4 | Over 2,400 to 3,600 tons |   |   | 2400 |   | 3600 |   | 1009 |   | 1 | 1 | 3 | 3 | 2 |   |
| Year |   |   |   |   |   |   |   | 8760 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Combination**

| Combination: from unit values to plant availability |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |
| Built from the availabilities in use on the Unit values sheet. Blocks are independent once the shared event has been taken out. |   |   |   |   |   |   |   |
| 1. Trains, sides and pairs |   |   |   |   |   |   |   |
| Train | Starter or drive | Chiller | Cond. water pump | Train (all three up) |   |   |   |
| Train 1: STR-1, CH-1, CWP-1 | 0.9978 | 0.9592 | 0.9943 | 0.9517 |   |   |   |
| Train 2: STR-2, CH-2, CWP-2 | 0.9978 | 0.9703 | 0.9943 | 0.9627 |   |   |   |
| Train 3: STR-3, CH-3, CWP-3 | 0.9978 | 0.988 | 0.9943 | 0.9802 |   |   |   |
| Train 4: STR-4, CH-4, CWP-4 | 0.9978 | 0.9783 | 0.9943 | 0.9707 |   |   |   |
| Side | Utility service | Transformer | Side (both up) |   |   |   |   |
| Side A: UTIL-A, TX-A | 0.9993 | 0.9998 | 0.9991 |   |   |   |   |
| Side B: UTIL-B, TX-B | 0.9993 | 0.9998 | 0.9991 |   |   |   |   |
| 2. Chance of exactly this many units up |   |   |   |   |   |   |   |
| Units are added one at a time. Each figure = (same number up before x chance this unit is down) + (one fewer up before x chance this unit is up). |   |   |   |   |   |   |   |
| Power sides | Availability | 0 | 1 | 2 |   |   |   |
| Side A | 0.9991 | 0.0009 | 0.9991 |   |   |   |   |
| Side B | 0.9991 | 0 | 0.0017 | 0.9983 |   |   |   |
| Controllers | Availability | 0 | 1 | 2 |   |   |   |
| PLC-1 | 0.9999 | 0.0001 | 0.9999 |   |   |   |   |
| PLC-2 | 0.9999 | 0 | 0.0002 | 0.9998 |   |   |   |
| Chiller trains | Availability | 0 | 1 | 2 | 3 | 4 |   |
| Train 1 | 0.9517 | 0.0483 | 0.9517 |   |   |   |   |
| Train 2 | 0.9627 | 0.0018 | 0.082 | 0.9162 |   |   |   |
| Train 3 | 0.9802 | 0 | 0.0034 | 0.0985 | 0.8981 |   |   |
| Train 4 | 0.9707 | 0 | 0.0001 | 0.0062 | 0.122 | 0.8717 |   |
| Tower cells | Availability | 0 | 1 | 2 | 3 | 4 | 5 |
| CT-1 | 0.9902 | 0.0098 | 0.9902 |   |   |   |   |
| CT-2 | 0.9902 | 0.0001 | 0.0195 | 0.9804 |   |   |   |
| CT-3 | 0.9902 | 0 | 0.0003 | 0.0289 | 0.9708 |   |   |
| CT-4 | 0.9902 | 0 | 0 | 0.0006 | 0.0382 | 0.9612 |   |
| CT-5 | 0.9902 | 0 | 0 | 0 | 0.0009 | 0.0473 | 0.9518 |
| Distribution pumps | Availability | 0 | 1 | 2 | 3 |   |   |
| DP-1 | 0.9886 | 0.0114 | 0.9886 |   |   |   |   |
| DP-2 | 0.9886 | 0.0001 | 0.0225 | 0.9774 |   |   |   |
| DP-3 | 0.9886 | 0 | 0.0004 | 0.0333 | 0.9663 |   |   |
| 3. Availability of each group of blocks, and the plant |   |   |   |   |   |   |   |
| A redundant group is up when at least the number needed is up. The plant is the product of the groups. |   |   |   |   |   |   |   |
| Group of blocks | Level 1 | Level 2 | Level 3 | Level 4 | Year |   |   |
| Load | Up to 1,200 tons | Over 1,200 to 1,800 tons | Over 1,800 to 2,400 tons | Over 2,400 to 3,600 tons |   |   |   |
| Hours per year | 5087 | 1634 | 1030 | 1009 | 8760 |   |   |
| Shared event SE-UTIL | 0.9998 | 0.9998 | 0.9998 | 0.9998 |   |   |   |
| Power supply: UTIL-A/TX-A, UTIL-B/TX-B | 1 | 1 | 1 | 1 |   |   |   |
| Switchgear SWGR-1 | 1 | 1 | 1 | 1 |   |   |   |
| Controllers: PLC-1, PLC-2 | 1 | 1 | 1 | 1 |   |   |   |
| Control network NET-1 | 0.9995 | 0.9995 | 0.9995 | 0.9995 |   |   |   |
| Chiller trains 1 to 4 | 1 | 0.9999 | 0.9999 | 0.9937 |   |   |   |
| Tower cells CT-1 to CT-5 | 1 | 1 | 1 | 1 |   |   |   |
| Distribution pumps DP-1 to DP-3 | 1 | 1 | 0.9996 | 0.9996 |   |   |   |
| Headers HDR-1 | 1 | 1 | 1 | 1 |   |   |   |
| Plant availability | 0.9992 | 0.9991 | 0.9987 | 0.9925 | 0.9983 |   |   |
| Short hours per year | 4.0354 | 1.5152 | 1.3497 | 7.5604 | 14.4608 |   |   |

**Sheet: Importance**

| Importance of each unit and shared event |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |   |
| One unit changed at a time, including one unit of a pool, measured on the year. Structural weight = availability with the unit always up less always down. Hours owned = short hours removed if it never failed. |   |   |   |   |   |   |   |   |   |   |   |
| Half-repair gain = short hours removed if its MTTR were halved. Hours owned do not add up to the total short hours, because of redundancy: an hour lost with two units down at once is owned by both. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Unit | Availability in use | Availability, MTTR halved | Plant, unit always up | Plant, unit always down | Plant, MTTR halved | Structural weight | Hours owned per year | Half-repair gain, h per year | Rank | List order |
| SE-UTIL | Shared event: both utility services lost together | 0.9998 | 0.9999 | 0.9986 | 0 | 0.9985 | 0.9986 | 2.122 | 1.0609 | 5 | 5 |
| UTIL-A | Utility service A, 13.2 kV | 0.9993 | 0.9996 | 0.9983 | 0.9975 | 0.9983 | 0.0009 | 0.0054 | 0.0027 | 25 | 25 |
| UTIL-B | Utility service B, 13.2 kV | 0.9993 | 0.9996 | 0.9983 | 0.9975 | 0.9983 | 0.0009 | 0.0054 | 0.0027 | 25 | 26 |
| TX-A | Transformer, 13.2 kV / 4.16 kV | 0.9998 | 0.9999 | 0.9983 | 0.9975 | 0.9983 | 0.0009 | 0.0012 | 0.0006 | 27 | 27 |
| TX-B | Transformer, 13.2 kV / 4.16 kV | 0.9998 | 0.9999 | 0.9983 | 0.9975 | 0.9983 | 0.0009 | 0.0012 | 0.0006 | 27 | 28 |
| SWGR-1 | Main switchgear and MCC lineup with auto transfer | 1 | 1 | 0.9984 | 0 | 0.9984 | 0.9984 | 0.3594 | 0.1797 | 14 | 14 |
| PLC-1 | Plant controller, lead | 0.9999 | 1 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0 | 0 | 29 | 29 |
| PLC-2 | Plant controller, standby | 0.9999 | 1 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0 | 0 | 29 | 30 |
| NET-1 | Control network core switch and fiber | 0.9995 | 0.9998 | 0.9988 | 0 | 0.9986 | 0.9988 | 4.1201 | 2.0596 | 1 | 1 |
| CH-1 | Centrifugal chiller 1 | 0.9592 | 0.9792 | 0.9988 | 0.9887 | 0.9985 | 0.01 | 3.5906 | 1.7579 | 2 | 2 |
| CH-2 | Centrifugal chiller 2 | 0.9703 | 0.9849 | 0.9987 | 0.9873 | 0.9985 | 0.0113 | 2.9476 | 1.4516 | 3 | 3 |
| CH-3 | Centrifugal chiller 3 | 0.988 | 0.9939 | 0.9985 | 0.9851 | 0.9984 | 0.0134 | 1.4176 | 0.7045 | 6 | 6 |
| CH-4 | Centrifugal chiller 4 | 0.9783 | 0.989 | 0.9986 | 0.9863 | 0.9985 | 0.0123 | 2.3333 | 1.1539 | 4 | 4 |
| STR-1 | Solid state starter for CH-1 | 0.9978 | 0.9989 | 0.9984 | 0.9887 | 0.9984 | 0.0097 | 0.184 | 0.0919 | 19 | 19 |
| STR-2 | Solid state starter for CH-2 | 0.9978 | 0.9989 | 0.9984 | 0.9873 | 0.9984 | 0.011 | 0.2103 | 0.105 | 18 | 18 |
| STR-3 | VFD for CH-3 | 0.9978 | 0.9989 | 0.9984 | 0.9851 | 0.9984 | 0.0133 | 0.2537 | 0.1267 | 16 | 16 |
| STR-4 | Solid state starter for CH-4 | 0.9978 | 0.9989 | 0.9984 | 0.9863 | 0.9984 | 0.012 | 0.2297 | 0.1147 | 17 | 17 |
| CWP-1 | Condenser water pump 1 | 0.9943 | 0.9972 | 0.9984 | 0.9887 | 0.9984 | 0.0097 | 0.4814 | 0.24 | 13 | 13 |
| CWP-2 | Condenser water pump 2 | 0.9943 | 0.9972 | 0.9984 | 0.9873 | 0.9984 | 0.0111 | 0.5503 | 0.2743 | 9 | 9 |
| CWP-3 | Condenser water pump 3 | 0.9943 | 0.9972 | 0.9984 | 0.9851 | 0.9984 | 0.0134 | 0.6637 | 0.3309 | 7 | 7 |
| CWP-4 | Condenser water pump 4 | 0.9943 | 0.9972 | 0.9984 | 0.9863 | 0.9984 | 0.0121 | 0.601 | 0.2996 | 8 | 8 |
| CT-1 | Cooling tower cell 1 | 0.9902 | 0.9951 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0.0057 | 0.0028 | 20 | 20 |
| CT-2 | Cooling tower cell 2 | 0.9902 | 0.9951 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0.0057 | 0.0028 | 20 | 21 |
| CT-3 | Cooling tower cell 3 | 0.9902 | 0.9951 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0.0057 | 0.0028 | 20 | 22 |
| CT-4 | Cooling tower cell 4 | 0.9902 | 0.9951 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0.0057 | 0.0028 | 20 | 23 |
| CT-5 | Cooling tower cell 5 | 0.9902 | 0.9951 | 0.9983 | 0.9983 | 0.9983 | 0.0001 | 0.0057 | 0.0028 | 20 | 24 |
| DP-1 | Distribution pump 1, with VFD | 0.9886 | 0.9943 | 0.9984 | 0.9931 | 0.9984 | 0.0053 | 0.5291 | 0.263 | 10 | 10 |
| DP-2 | Distribution pump 2, with VFD | 0.9886 | 0.9943 | 0.9984 | 0.9931 | 0.9984 | 0.0053 | 0.5291 | 0.263 | 10 | 11 |
| DP-3 | Distribution pump 3, with VFD | 0.9886 | 0.9943 | 0.9984 | 0.9931 | 0.9984 | 0.0053 | 0.5291 | 0.263 | 10 | 12 |
| HDR-1 | Chilled water supply and return headers, expansion tank | 1 | 1 | 0.9984 | 0 | 0.9984 | 0.9984 | 0.3115 | 0.1557 | 15 | 15 |
| Units with the same hours owned (to nine decimals) share a rank. List order breaks ties for the Results sheet only. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Runs**

| Runs: the whole plant worked out again with one unit changed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each row is the whole plant. "Base" uses the values in use. "Up" sets one unit to 1, "Down" sets it to 0, "Half" uses its availability with MTTR halved. "Sourced" ignores the what-if cells. Every row uses the same formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Availability in use |   |   | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| With MTTR halved |   |   | 0.9999 | 0.9996 | 0.9996 | 0.9999 | 0.9999 | 1 | 1 | 1 | 0.9998 | 0.9792 | 0.9849 | 0.9939 | 0.989 |
| Sourced |   |   | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| Run | Unit | Change | SE-UTIL | UTIL-A | UTIL-B | TX-A | TX-B | SWGR-1 | PLC-1 | PLC-2 | NET-1 | CH-1 | CH-2 | CH-3 | CH-4 |
| 0 |   | Base | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 1 |   | Sourced | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 2 | SE-UTIL | Up | 1 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 3 | SE-UTIL | Down | 0 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 4 | SE-UTIL | Half | 0.9999 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 5 | UTIL-A | Up | 0.9998 | 1 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 6 | UTIL-A | Down | 0.9998 | 0 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 7 | UTIL-A | Half | 0.9998 | 0.9996 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 8 | UTIL-B | Up | 0.9998 | 0.9993 | 1 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 9 | UTIL-B | Down | 0.9998 | 0.9993 | 0 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 10 | UTIL-B | Half | 0.9998 | 0.9993 | 0.9996 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 11 | TX-A | Up | 0.9998 | 0.9993 | 0.9993 | 1 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 12 | TX-A | Down | 0.9998 | 0.9993 | 0.9993 | 0 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 13 | TX-A | Half | 0.9998 | 0.9993 | 0.9993 | 0.9999 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 14 | TX-B | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 1 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 15 | TX-B | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 16 | TX-B | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9999 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 17 | SWGR-1 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 18 | SWGR-1 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 0 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 19 | SWGR-1 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 20 | PLC-1 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 1 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 21 | PLC-1 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 22 | PLC-1 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 1 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 23 | PLC-2 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 1 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 24 | PLC-2 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 25 | PLC-2 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 1 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 26 | NET-1 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 1 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 27 | NET-1 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 28 | NET-1 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9998 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 29 | CH-1 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 1 | 0.9703 | 0.988 | 0.9783 |
| 30 | CH-1 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0 | 0.9703 | 0.988 | 0.9783 |
| 31 | CH-1 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9792 | 0.9703 | 0.988 | 0.9783 |
| 32 | CH-2 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 1 | 0.988 | 0.9783 |
| 33 | CH-2 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0 | 0.988 | 0.9783 |
| 34 | CH-2 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9849 | 0.988 | 0.9783 |
| 35 | CH-3 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 1 | 0.9783 |
| 36 | CH-3 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0 | 0.9783 |
| 37 | CH-3 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.9939 | 0.9783 |
| 38 | CH-4 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 1 |
| 39 | CH-4 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0 |
| 40 | CH-4 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.989 |
| 41 | STR-1 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 42 | STR-1 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 43 | STR-1 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 44 | STR-2 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 45 | STR-2 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 46 | STR-2 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 47 | STR-3 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 48 | STR-3 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 49 | STR-3 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 50 | STR-4 | Up | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 51 | STR-4 | Down | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |
| 52 | STR-4 | Half | 0.9998 | 0.9993 | 0.9993 | 0.9998 | 0.9998 | 1 | 0.9999 | 0.9999 | 0.9995 | 0.9592 | 0.9703 | 0.988 | 0.9783 |

… (39 more rows and more columns in the original file)

**Sheet: Assumptions**

| Assumptions |   |
|---|---|
| Job 26-017  \|  Mill Creek Central Plant  \|  Mill Creek Campus Energy  \|  MS-04 issue 6  \|  Rev 0, 05/14/2026 |   |
| No. | Assumption |
| 1 | The figures are the short hours the plant as built should expect in an average year from forced outages. They are long-run averages, not a forecast of any one year. |
| 2 | The boundary runs from the two 13.2 kV utility services to the chilled water headers at the plant wall. Campus piping, building coils, make-up water (MUV-1), the chemical feed skid (CHEM-1), the pump room sump (SUMP-1) and the control room split unit (AC-1) are out. |
| 3 | The coming year's load is the same, hour for hour, as 05/01/2025 to 04/30/2026: 8,760 hours. |
| 4 | An hour is either carried or short. If the plant is one machine short, the whole hour is short. There is no credit for storage or for carrying part of the load, and units are not run above their rating. |
| 5 | A chiller train carries up to 1,200 tons, each running train needs one tower cell, and a distribution pump carries up to 1,800 tons. Power, controls and headers are needed at every load. |
| 6 | A train is up only when its own chiller, starter or drive, and condenser water pump are all up. Pumps and starters cannot be swapped between trains. Any tower cell can serve any chiller, and any distribution pump can run with any chiller. |
| 7 | Either utility service with its own transformer carries the whole plant. There is no tie ahead of the transformers. Either controller runs the plant. |
| 8 | Changeover between redundant units always works and takes no time. That covers the automatic transfer, the controller pair, and starting a spare chiller train, cell or pump. |
| 9 | Blocks fail and are repaired independently of each other once the shared events have been taken out. A repair on one unit does not wait for a repair on another. |
| 10 | A unit has the same availability at every load and in every season. The record is not split by season. |
| 11 | Planned outages are not failures. Their hours are taken out of exposure, and the model does not count the loss of a spare while planned work is under way. The plant takes planned outages only when it has a spare to cover them. |
| 12 | The record runs from 05/01/2024 00:00 to 05/01/2026 00:00, 17,520 hours. The plant clock stays on Central Standard Time, so no hour is added or lost for daylight saving. |
| 13 | The plant's outage codes are used as logged: F is forced, P is planned, N left the unit available. |
| 14 | Tower work orders tagged T1 to T5 before 01/01/2025 belong to CT-1 to CT-5. |
| 15 | Chiller CH-3, drive STR-3 and pump CWP-3 went into service on 09/01/2024 at 00:00. Their exposure starts then. |
| 16 | Work orders 25-1040 and 25-1042 on CH-1 are one outage. Work orders 25-1044 and 25-1045 on CT-4 are one outage. Each runs from the first out of service to the last back in service. |
| 17 | DP-2 was still out on work order 26-1060 when the export was run. It counts as a failure and is cut off at the end of the window, at 65.5 hours. |
| 18 | Both utility services were lost together twice, on 05/20/2025 (25-1090 and 25-1091) and on 12/28/2025 (25-1234 and 25-1236). Each is counted once, as the shared event SE-UTIL, and not against UTIL-A or UTIL-B. SE-UTIL is our tag and is not on the plant register. |
| 19 | Transformers, switchgear, controllers and headers have one failure or none on record after pooling, so both their MTBF and MTTR come from the component library. Everything else is valued from the record. |
| 20 | Units of the same kind, duty and condition share one pooled value: the two utility services, the two transformers, the two controllers, the four starters and drives, the four condenser water pumps, the five tower cells and the three distribution pumps. The four chillers each stand on their own … |

… (1 more sheets in the original file: Checks)

## 26-017\_reliability\_block\_diagram\_rev0.pdf

[Open the file](output/26-017_reliability_block_diagram_rev0.pdf) · PDF, 6 KB

```
Reliability block diagram
Reliability logic, not pipework. Blocks in a line are all needed. Blocks side by side are redundant: the number needed is under each group.
IN
SE-UTIL
Loss of both services
0.999757
UTIL-A
Utility service A
0.999287
TX-A
Transformer A
0.999846
UTIL-B
Utility service B
0.999287
TX-B
Transformer B
0.999846
Power supply: 2 sides
Needed: 1 of 2
at every load level
SWGR-1
Switchgear, transfer
0.999959
PLC-1
Controller, lead
0.999925
PLC-2
Controller, standby
0.999925
Controllers: 2 installed
Needed: 1 of 2
at every load level
NET-1
Control network
0.999529
STR-1
Starter
0.997824
CH-1
Chiller 1
0.959170
CWP-1
Cond. water pump
0.994326
STR-2
Starter
0.997824
CH-2
Chiller 2
0.970337
CWP-2
Cond. water pump
0.994326
STR-3
Drive (VFD)
0.997824
CH-3
Chiller 3
0.987958
CWP-3
Cond. water pump
0.994326
STR-4
Starter
0.997824
CH-4
Chiller 4
0.978323
CWP-4
Cond. water pump
0.994326
Chiller trains: 4 installed
Needed:
Level 1: 1 of 4
Level 2: 2 of 4
Level 3: 2 of 4
Level 4: 3 of 4
CT-1
Tower cell
0.990168
CT-2
Tower cell
0.990168
CT-3
Tower cell
0.990168
CT-4
Tower cell
0.990168
CT-5
Tower cell
0.990168
Tower cells: 5 installed
Needed:
Level 1: 1 of 5
Level 2: 2 of 5
Level 3: 2 of 5
Level 4: 3 of 5
DP-1
Distribution pump
0.988629
DP-2
Distribution pump
0.988629
DP-3
Distribution pump
0.988629
Distribution pumps: 3 installed
Needed:
Level 1: 1 of 3
Level 2: 1 of 3
Level 3: 2 of 3
Level 4: 2 of 3
HDR-1
CHW headers, tank
0.999964
OUT
Number needed of number installed, and plant availability, by load level
Level
Load
Hours per year
Power
Controllers
Trains
Cells
Pumps
Plant availability
Short h per year
1
Up to 1,200 tons
5,087
1 of 2
1 of 2
1 of 4
1 of 5
1 of 3
0.999207
4.04
2
Over 1,200 to 1,800 tons
1,634
1 of 2
1 of 2
2 of 4
2 of 5
1 of 3
0.999073
1.52
3
Over 1,800 to 2,400 tons
1,030
1 of 2
1 of 2
2 of 4
2 of 5
2 of 3
0.998690
1.35
4
Over 2,400 to 3,600 tons
1,009
1 of 2
1 of 2
3 of 4
3 of 5
2 of 3
0.992507
7.56
Year
Weighted by hours
8,760
0.998349
14.46
Valued from the plant record
Valued from component library 2026-1
Shared event (SE-UTIL), from the plant record
Figure in each block: availability.
Client
Mill Creek Campus Energy
Plant
Mill Creek Central Plant
Title
Reliability block diagram
Job no.
26-017
Date
05/14/2026
Revision
0
Drawn by
Office
Harpeth Bend Reliability, Nashville
Values match 26-017_availability_workbook_rev0.xlsx as issued.
```
