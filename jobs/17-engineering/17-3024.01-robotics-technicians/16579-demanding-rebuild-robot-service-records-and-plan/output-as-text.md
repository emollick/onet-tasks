# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_robot\_load\_R-01\_to\_R-08.xlsx

[Open the file](output/Corvane_robot_load_R-01_to_R-08.xlsx) · Excel workbook, 63 KB

**Sheet: Read\_Me**

- Corvane CMMS - robot history load template
- Prepared by Ruth Santos, Maintenance Systems. Load date 12/01/2026.
- 1. Do not rename tabs or change the column headings. Extra columns go to the right of the last one.
- 2. Dates as real dates. Hours as numbers.
- 3. Service\_History: one row for each completed job on each robot, oldest first, from commissioning to 11/18/2026. Cancelled and open work orders are not loaded. A job entered twice is loaded once.
- 4. Arm\_Hours is the running total for the arm since commissioning. Corvane keeps one running total per robot and rejects a row if the figure is lower than an earlier row for that robot. If no reading was taken, work it out from the nearest readings.
- 5. Component\_Register: the tracked component fitted in each position now, one row each.
- 6. PM\_Status: one row per robot per PM code, 56 rows, as of 11/18/2026. Corvane schedules from these, so whatever is in Last\_Done is what it will count from.
- 7. Record\_Queries: anything where the load differs from MaintTrak, or that the records cannot settle.
- 8. Allowed values are on the Lists tab.

**Sheet: Service\_History**

| Robot | Completed\_Date | Job\_Type | PM\_Code | Description | Arm\_Hours | Performed\_By | Labour\_Hrs | Serial\_Out | Serial\_In | Source\_Ref | Record\_Status | Remarks | MaintTrak\_Meter | Arm\_Hours\_Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | 2022-05-21 | CM |   | Vacuum generator blocked | 713 | L. Murphy | 0.6 |   |   | W-010427 | AS RECORDED | MaintTrak note: Cleaned, new silencer. | 713 | MaintTrak reading |
| R-01 | 2022-06-26 | PM | P1 | Quarterly inspection | 1071 | T. Harris | 1.2 |   |   | W-010438 | AS RECORDED | MaintTrak note: Done. Wiped down, no leaks at covers. | 1071 | MaintTrak reading |
| R-02 | 2022-06-26 | PM | P1 | Quarterly inspection | 1224 | R. Clark | 1.8 |   |   | W-010449 | AS RECORDED | MaintTrak note: Done in Sunday stop. | 1224 | MaintTrak reading |
| R-02 | 2022-07-03 | CM |   | Vacuum cups replaced | 1313 | L. Murphy | 0.7 |   |   | W-010464 | AS RECORDED | MaintTrak note: Cups zone A replaced, vacuum back to normal. | 1313 | MaintTrak reading |
| R-03 | 2022-07-10 | PM | P1 | Quarterly inspection | 764 | R. Clark | 1.5 |   |   | W-010476 | AS RECORDED | MaintTrak note: No defects. Gripper bolts checked. |   | Worked out from nearest readings |
| R-03 | 2022-08-06 | CM |   | Air leak at gripper | 1063 | L. Murphy | 1 |   |   | W-010487 | AS RECORDED | MaintTrak note: Split hose replaced at manifold. | 1063 | MaintTrak reading |
| R-01 | 2022-09-18 | PM | P1 | Quarterly inspection | 1934 | T. Harris | 1.5 |   |   | W-010498 | AS RECORDED | MaintTrak note: All good | 1934 | MaintTrak reading |
| R-01 | 2022-09-24 | CM |   | Case-present sensor fault | 2000 | T. Harris | 0.6 |   |   | W-010514 | AS RECORDED | MaintTrak note: Photo eye replaced and aligned. | 2000 | MaintTrak reading |
| R-02 | 2022-09-25 | PM | P1 | Quarterly inspection | 2375 | L. Murphy | 1.5 |   |   | W-010518 | AS RECORDED | MaintTrak note: OK, slight oil film J2 cover, wiped, watch. | 2375 | MaintTrak reading |
| R-02 | 2022-09-25 | PM | P7 | Controller backup | 2375 | L. Murphy | 0.5 |   |   | W-010522 | AS RECORDED | MaintTrak note: AOA/image to server R-folder. |   | Worked out from nearest readings |
| R-03 | 2022-10-02 | PM | P1 | Quarterly inspection | 1727 | L. Murphy | 1.5 |   |   | W-010533 | AS RECORDED | MaintTrak note: OK | 1727 | MaintTrak reading |
| R-01 | 2022-10-23 | PM | P7 | Controller backup | 2311 | R. Clark | 0.5 |   |   | W-010538 | AS RECORDED | MaintTrak note: AOA/image to server R-folder. | 2311 | MaintTrak reading |
| R-03 | 2022-11-14 | CM |   | Air leak at gripper | 2247 | R. Clark | 1 |   |   | W-010553 | AS RECORDED | MaintTrak note: Split hose replaced at manifold. | 2247 | MaintTrak reading |
| R-05 | 2022-11-20 | PM | P7 | Controller backup | 818 | T. Harris | 0.5 |   |   | W-010558 | AS RECORDED | MaintTrak note: AOA/image to server R-folder. | 818 | MaintTrak reading |
| R-04 | 2022-11-27 | PM | P1 | Quarterly inspection | 1018 | R. Clark | 1.8 |   |   | W-010569 | AS RECORDED | MaintTrak note: OK, slight oil film J2 cover, wiped, watch. | 1018 | MaintTrak reading |
| R-02 | 2022-12-02 | CM |   | Vacuum generator blocked | 3253 | R. Clark | 0.9 |   |   | W-010583 | AS RECORDED | MaintTrak note: Cleaned, new silencer. |   | Worked out from nearest readings |
| R-06 | 2022-12-05 | CM |   | Cabinet over-temperature warning | 1133 | L. Murphy | 0.5 |   |   | W-010589 | AS RECORDED | MaintTrak note: Filters replaced. |   | Worked out from nearest readings |
| R-01 | 2022-12-11 | PM | P1 | Quarterly inspection | 2824 | T. Harris | 1.2 |   |   | W-010603 | AS RECORDED | MaintTrak note: No defects. Gripper bolts checked. | 2824 | MaintTrak reading |
| R-02 | 2022-12-18 | PM | P1 | Quarterly inspection | 3464 | T. Harris | 1.8 |   |   | W-010620 | AS RECORDED | MaintTrak note: No defects. Gripper bolts checked. | 3464 | MaintTrak reading |
| R-03 | 2022-12-18 | PM | P7 | Controller backup | 2624 | L. Murphy | 0.5 |   |   | W-010638 | AS RECORDED | MaintTrak note: AOA/image to server R-folder. | 2624 | MaintTrak reading |
| R-05 | 2022-12-24 | CM |   | Case-present sensor fault | 1186 | L. Murphy | 0.9 |   |   | W-010654 | AS RECORDED | MaintTrak note: Photo eye replaced. | 1186 | MaintTrak reading |
| R-03 | 2022-12-25 | PM | P1 | Quarterly inspection | 2712 | L. Murphy | 1.5 |   |   | W-010660 | AS RECORDED | MaintTrak note: All good | 2712 | MaintTrak reading |
| R-04 | 2022-12-31 | CM |   | Air leak at gripper | 1355 | L. Murphy | 0.9 |   |   | W-010673 | AS RECORDED | MaintTrak note: Hose and fitting replaced. | 1355 | MaintTrak reading |
| R-02 | 2023-01-07 | CM |   | Vacuum cups replaced | 3722 | L. Murphy | 0.9 |   |   | W-010688 | AS RECORDED | MaintTrak note: Cups zone B replaced, vacuum back to normal. | 3722 | MaintTrak reading |
| R-08 | 2023-01-09 | CM |   | Cabinet over-temperature warning | 515 | L. Murphy | 0.3 |   |   | W-010707 | AS RECORDED | MaintTrak note: Filters replaced. |   | Worked out from nearest readings |
| R-05 | 2023-01-15 | PM | P1 | Quarterly inspection | 1421 | R. Clark | 1.2 |   |   | W-010720 | AS RECORDED | MaintTrak note: Done. Wiped down, no leaks at covers. | 1421 | MaintTrak reading |
| R-06 | 2023-01-15 | PM | P1 | Quarterly inspection | 1700 | L. Murphy | 1.8 |   |   | W-010729 | AS RECORDED | MaintTrak note: No abnormal noise. Fan filters cleaned. \| Also entered as W-010730; loaded once. | 1700 | MaintTrak reading |
| R-06 | 2023-01-21 | CM |   | Washdown cover torn | 1789 | L. Murphy | 0.7 |   |   | W-010737 | AS RECORDED | MaintTrak note: Wrist cover replaced. | 1789 | MaintTrak reading |
| R-02 | 2023-01-28 | CM |   | Gripper side clamp sticking | 4002 | L. Murphy | 0.7 |   |   | W-010752 | AS RECORDED | MaintTrak note: Bushings cleaned, food-grade lube on clamp rods. | 4002 | MaintTrak reading |
| R-08 | 2023-01-29 | PM | P1 | Quarterly inspection | 708 | L. Murphy | 1.2 |   |   | W-010756 | AS RECORDED | MaintTrak note: OK, slight oil film J2 cover, wiped, watch. | 708 | MaintTrak reading |
| R-04 | 2023-02-03 | CM |   | Dress pack rubbing at J3 | 1683 | L. Murphy | 0.9 |   |   | W-010768 | AS RECORDED | MaintTrak note: Ties and sleeve replaced, rerouted. | 1683 | MaintTrak reading |
| R-07 | 2023-02-12 | PM | P1 | Quarterly inspection | 1211 | R. Clark | 1.5 |   |   | W-010784 | AS RECORDED | MaintTrak note: All good | 1211 | MaintTrak reading |
| R-08 | 2023-02-15 | CM |   | Clamp pads worn | 861 | T. Harris | 0.9 |   |   | W-010797 | AS RECORDED | MaintTrak note: Pads replaced both sides. | 861 | MaintTrak reading |
| R-04 | 2023-02-19 | PM | P1 | Quarterly inspection | 1849 | L. Murphy | 1.2 |   |   | W-010810 | AS RECORDED | MaintTrak note: OK | 1849 | MaintTrak reading |
| R-04 | 2023-02-19 | PM | P7 | Controller backup | 1849 | R. Clark | 0.5 |   |   | W-010824 | AS RECORDED | MaintTrak note: Saved to server, opened on laptop to check. | 1849 | MaintTrak reading |
| R-08 | 2023-02-26 | PM | P7 | Controller backup | 969 | R. Clark | 0.5 |   |   | W-010829 | AS RECORDED | MaintTrak note: Saved to server, opened on laptop to check. | 969 | MaintTrak reading |
| R-06 | 2023-03-11 | CM |   | Washdown cover torn | 2460 | R. Clark | 0.8 |   |   | W-010848 | AS RECORDED | MaintTrak note: Wrist cover replaced. | 2460 | MaintTrak reading |
| R-01 | 2023-03-12 | PM | P1 | Quarterly inspection | 3802 | L. Murphy | 1.5 |   |   | W-010860 | AS RECORDED | MaintTrak note: OK |   | Worked out from nearest readings |
| R-01 | 2023-03-12 | PM | P2 | Annual inspection | 3802 | T. Harris | 4 |   |   | W-010878 | AS RECORDED | MaintTrak note: Connectors, brakes, hard stops, fans, gripper checked per MS-114. |   | Worked out from nearest readings |
| R-01 | 2023-03-12 | PM | P3 | Arm battery replacement | 3802 | R. Clark | 1 |   |   | W-010896 | AS RECORDED | MaintTrak note: 4 x D fitted. | 3802 | MaintTrak reading |
| R-02 | 2023-03-19 | PM | P1 | Quarterly inspection | 4649 | R. Clark | 1.8 |   |   | W-010904 | AS RECORDED | MaintTrak note: All good | 4649 | MaintTrak reading |
| R-02 | 2023-03-19 | PM | P2 | Annual inspection | 4649 | L. Murphy | 4 |   |   | W-010911 | AS RECORDED | MaintTrak note: Connectors, brakes, hard stops, fans, gripper checked per MS-114. | 4649 | MaintTrak reading |
| R-02 | 2023-03-19 | PM | P3 | Arm battery replacement | 4649 | L. Murphy | 1 |   |   | W-010924 | AS RECORDED | MaintTrak note: 4 cells replaced, date label on box. | 4649 | MaintTrak reading |
| R-03 | 2023-03-19 | PM | P1 | Quarterly inspection | 3704 | T. Harris | 1.8 |   |   | W-010930 | AS RECORDED | MaintTrak note: No abnormal noise. Fan filters cleaned. | 3704 | MaintTrak reading |
| R-02 | 2023-03-26 | PM | P7 | Controller backup | 4736 | L. Murphy | 0.5 |   |   | W-010939 | AS RECORDED | MaintTrak note: AOA/image to server R-folder. |   | Worked out from nearest readings |
| R-06 | 2023-04-02 | CM |   | Case-present sensor fault | 2755 | T. Harris | 0.6 |   |   | W-010957 | AS RECORDED | MaintTrak note: Photo eye replaced. | 2755 | MaintTrak reading |
| R-05 | 2023-04-09 | PM | P1 | Quarterly inspection | 2361 | T. Harris | 1.5 |   |   | W-010964 | AS RECORDED | MaintTrak note: No defects. Gripper bolts checked. | 2361 | MaintTrak reading |
| R-06 | 2023-04-16 | PM | P1 | Quarterly inspection | 2940 | T. Harris | 1.8 |   |   | W-010968 | AS RECORDED | MaintTrak note: Done. Wiped down, no leaks at covers. |   | Worked out from nearest readings |
| R-07 | 2023-04-16 | PM | P7 | Controller backup | 2008 | R. Clark | 0.5 |   |   | W-010985 | AS RECORDED | MaintTrak note: Saved to server, opened on laptop to check. | 2008 | MaintTrak reading |
| R-01 | 2023-04-23 | PM | P7 | Controller backup | 4234 | T. Harris | 0.5 |   |   | W-011001 | AS RECORDED | MaintTrak note: Saved to server, opened on laptop to check. | 4234 | MaintTrak reading |
| R-06 | 2023-04-23 | PM | P7 | Controller backup | 3032 | L. Murphy | 0.5 |   |   | W-011019 | AS RECORDED | MaintTrak note: AOA + image to server. | 3032 | MaintTrak reading |
| R-08 | 2023-04-23 | PM | P1 | Quarterly inspection | 1468 | T. Harris | 1.8 |   |   | W-011022 | AS RECORDED | MaintTrak note: No defects. Gripper bolts checked. | 1468 | MaintTrak reading |
| R-03 | 2023-04-30 | PM | P2 | Annual inspection | 4187 | L. Murphy | 4 |   |   | W-011037 | AS RECORDED | MaintTrak note: Connectors, brakes, hard stops, fans, gripper checked per MS-114. | 4187 | MaintTrak reading |
| R-03 | 2023-04-30 | PM | P3 | Arm battery replacement | 4187 | R. Clark | 0.5 |   |   | W-011043 | AS RECORDED | MaintTrak note: 4 x D fitted. | 4187 | MaintTrak reading |
| R-05 | 2023-05-07 | PM | P7 | Controller backup | 2660 | T. Harris | 0.5 |   |   | W-011055 | AS RECORDED | MaintTrak note: AOA + image to server. | 2660 | MaintTrak reading |
| R-07 | 2023-05-10 | CM |   | Cabinet over-temperature warning | 2291 | R. Clark | 0.5 |   |   | W-011065 | AS RECORDED | MaintTrak note: Filters replaced. | 2291 | MaintTrak reading |
| R-07 | 2023-05-14 | PM | P1 | Quarterly inspection | 2344 | T. Harris | 1.5 |   |   | W-011072 | AS RECORDED | MaintTrak note: Dress pack ties x3 replaced. | 2344 | MaintTrak reading |
| R-04 | 2023-05-21 | PM | P1 | Quarterly inspection | 2718 | R. Clark | 1.5 |   |   | W-011091 | AS RECORDED | MaintTrak note: Gripper finger pads worn, still inside limit. | 2718 | MaintTrak reading |
| R-01 | 2023-06-04 | PM | P1 | Quarterly inspection | 4663 | L. Murphy | 1.8 |   |   | W-011107 | AS RECORDED | MaintTrak note: Gripper finger pads worn, still inside limit. | 4663 | MaintTrak reading |

… (338 more rows in the original file)

**Sheet: Component\_Register**

| Robot | Component | Position | Serial\_No | Fitted\_Date | Arm\_Hours\_At\_Fit | Hours\_In\_This\_Position | Total\_Component\_Hours | Previous\_Serial | Source\_Ref | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | ARM | - | F218341 | 2022-03-14 | 0 | 18095.1 | 18095.1 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-01 | CONTROLLER | - | E22C04417 | 2022-03-14 | 0 | 18095.1 | 18095.1 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-01 | MAIN BOARD | - | MB-2203-1178 | 2022-03-14 | 0 | 18095.1 | 18095.1 |   | Asset register | Original, fitted at commissioning. |
| R-01 | SERVO MOTOR | J1 | C2203-0978 | 2022-03-14 | 0 | 18095.1 | 18095.1 |   | Asset register | Original, fitted at commissioning. |
| R-01 | SERVO MOTOR | J2 | C2431-0288 | 2025-03-08 | 11411 | 6684.1 | 6684.1 | C2203-0797 | W-012800; RS2-250308-01 |   |
| R-01 | SERVO MOTOR | J3 | C2203-0331 | 2022-03-14 | 0 | 18095.1 | 18095.1 |   | Asset register | Original, fitted at commissioning. |
| R-01 | CABLE HARNESS | J1-J3 | H-41207 | 2025-12-27 | 14557 | 3538.1 | 3538.1 | H-30300 | W-013547 |   |
| R-02 | ARM | - | F218342 | 2022-03-21 | 0 | 22227.6 | 22227.6 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-02 | CONTROLLER | - | E24F01963 | 2025-02-08 | 13637 | 8590.6 | 14804.6 | E22C04418 | W-012750; FSR-25-0162; RS2-250208-02; walkdown 11/18/2026 | Refurbished unit: came with 6,214 h servo-on already on it. Its own timer (14,804.6 h) is therefore not the arm total. |
| R-02 | MAIN BOARD | - | MB-2406-0085 | 2025-02-08 | 13637 | 8590.6 | 14804.6 | MB-2203-1181 | W-012750; FSR-25-0162 | Supplied in the refurbished controller. Total assumes the board carries the same 6,214 h as the cabinet; Merrow report does not split them. |
| R-02 | SERVO MOTOR | J1 | C2203-0624 | 2022-03-21 | 0 | 22227.6 | 22227.6 |   | Asset register | Original, fitted at commissioning. |
| R-02 | SERVO MOTOR | J2 | C2203-0150 | 2022-03-21 | 0 | 22227.6 | 22227.6 |   | Asset register | Original, fitted at commissioning. |
| R-02 | SERVO MOTOR | J3 | C2203-0169 | 2022-03-21 | 0 | 22227.6 | 22227.6 |   | Asset register | Original, fitted at commissioning. |
| R-02 | CABLE HARNESS | J1-J3 | H-38854 | 2025-02-08 | 13637 | 8590.6 | 8590.6 | H-30871 | W-012756; FSR-25-0162 |   |
| R-03 | ARM | - | F219007 | 2022-05-02 | 0 | 19536.4 | 19536.4 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-03 | CONTROLLER | - | E22D05102 | 2022-05-02 | 0 | 19536.4 | 19536.4 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-03 | MAIN BOARD | - | MB-2204-0236 | 2022-05-02 | 0 | 19536.4 | 19536.4 |   | Asset register | Original, fitted at commissioning. |
| R-03 | SERVO MOTOR | J1 | C2418-0731 | 2024-08-17 | 9698 | 9838.4 | 9838.4 | C2205-0864 | W-012198; RS2-240817-03 |   |
| R-03 | SERVO MOTOR | J2 | C2205-0945 | 2022-05-02 | 0 | 19536.4 | 19536.4 |   | Asset register | Original, fitted at commissioning. |
| R-03 | SERVO MOTOR | J3 | C2205-0490 | 2022-05-02 | 0 | 19536.4 | 19536.4 |   | Asset register | Original, fitted at commissioning. |
| R-03 | CABLE HARNESS | J1-J3 | H-40916 | 2025-11-29 | 15311 | 4225.4 | 4225.4 | H-30233 | W-013515 |   |
| R-04 | ARM | - | F221560 | 2022-08-15 | 0 | 15168.7 | 15168.7 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-04 | CONTROLLER | - | E22G07733 | 2022-08-15 | 0 | 15168.7 | 15168.7 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-04 | MAIN BOARD | - | MB-2207-0914 | 2022-08-15 | 0 | 15168.7 | 15168.7 |   | Asset register | Original, fitted at commissioning. |
| R-04 | SERVO MOTOR | J1 | C2208-0152 | 2022-08-15 | 0 | 15168.7 | 15168.7 |   | Asset register | Original, fitted at commissioning. |
| R-04 | SERVO MOTOR | J2 | C2208-0947 | 2022-08-15 | 0 | 15168.7 | 15168.7 |   | Asset register | Original, fitted at commissioning. |
| R-04 | SERVO MOTOR | J3 | C2208-0696 | 2022-08-15 | 0 | 15168.7 | 15168.7 |   | Asset register | Original, fitted at commissioning. |
| R-04 | CABLE HARNESS | J1-J6 | H-43377 | 2026-07-04 | 13800 | 1368.7 | 1368.7 | H-30362 | W-014140 |   |
| R-05 | ARM | - | F222018 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-05 | CONTROLLER | - | E22H08120 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-05 | MAIN BOARD | - | MB-2208-0377 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register | Original, fitted at commissioning. |
| R-05 | WRIST UNIT | J5/J6 | WU-2109 | 2025-10-18 | 12676 | 4567.4 | 15947.4 | WU-2107 | W-013410; RS2-251018-05; FSR-25-1033; FSR-25-0417 | Rebuilt unit. Ran 11,380 h on R-06 first, then rebuilt 04/22/2025 with new housing, reducers, bearings and seals, so wear counts from this fitting. Plate painted over: read serial at next stop. WU-2107 scrapped. |
| R-05 | SERVO MOTOR | J1 | C2209-0568 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register | Original, fitted at commissioning. |
| R-05 | SERVO MOTOR | J2 | C2209-0817 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register | Original, fitted at commissioning. |
| R-05 | SERVO MOTOR | J3 | C2209-0621 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register | Original, fitted at commissioning. |
| R-05 | CABLE HARNESS | J1-J6 | H-30655 | 2022-09-12 | 0 | 17243.4 | 17243.4 |   | Asset register | Original, fitted at commissioning. Past its limit. Replacement on PO 88134, due 12/18/2026. |
| R-06 | ARM | - | F222019 | 2022-09-12 | 0 | 20532.2 | 20532.2 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-06 | CONTROLLER | - | E22H08121 | 2022-09-12 | 0 | 20532.2 | 20532.2 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-06 | MAIN BOARD | - | MB-2208-0379 | 2022-09-12 | 0 | 20532.2 | 20532.2 |   | Asset register | Original, fitted at commissioning. |
| R-06 | WRIST UNIT | J5/J6 | WU-1874 | 2025-01-17 | 11380 | 9152.2 | 9152.2 | WU-2109 | W-012695; FSR-25-0093; RS2-250117-06; walkdown 11/18/2026 | New spare fitted 01/17/2025. Serial read on the robot 11/18/2026. MaintTrak shows WU-2109 here in error. |
| R-06 | SERVO MOTOR | J1 | C2209-0201 | 2022-09-12 | 0 | 20532.2 | 20532.2 |   | Asset register | Original, fitted at commissioning. |
| R-06 | SERVO MOTOR | J2 | C2209-0539 | 2022-09-12 | 0 | 20532.2 | 20532.2 |   | Asset register | Original, fitted at commissioning. |
| R-06 | SERVO MOTOR | J3 | C2209-0734 | 2022-09-12 | 0 | 20532.2 | 20532.2 |   | Asset register | Original, fitted at commissioning. |
| R-06 | CABLE HARNESS | J1-J6 | H-40688 | 2025-10-18 | 15086 | 5446.2 | 5446.2 | H-30719 | W-013423 |   |
| R-07 | ARM | - | F223144 | 2022-11-07 | 0 | 18577.7 | 18577.7 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-07 | CONTROLLER | - | E22K08846 | 2022-11-07 | 0 | 18577.7 | 18577.7 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-07 | MAIN BOARD | - | MB-2605-0440 | 2026-09-16 | 17730 | 847.7 | 847.7 | MB-2210-0652 | W-014484; FSR-26-0871 | New. The timer on this board reads about 2,380 h less than the arm total. |
| R-07 | WRIST UNIT | J5/J6 | WU-2131 | 2022-11-07 | 0 | 18577.7 | 18577.7 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-07 | SERVO MOTOR | J1 | C2211-0751 | 2022-11-07 | 0 | 18577.7 | 18577.7 |   | Asset register | Original, fitted at commissioning. |
| R-07 | SERVO MOTOR | J2 | C2211-0307 | 2022-11-07 | 0 | 18577.7 | 18577.7 |   | Asset register | Original, fitted at commissioning. |
| R-07 | SERVO MOTOR | J3 | C2611-0159 | 2026-06-11 | 16538 | 2039.7 | 2039.7 | C2211-0106 | W-014080; FSR-26-0588; RS2-260611-07 |   |
| R-07 | CABLE HARNESS | J1-J6 | H-42015 | 2026-02-14 | 15060 | 3517.7 | 3517.7 | H-30955 | W-013646 |   |
| R-08 | ARM | - | F223290 | 2022-11-14 | 0 | 13727.5 | 13727.5 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-08 | CONTROLLER | - | E22K08901 | 2022-11-14 | 0 | 13727.5 | 13727.5 |   | Asset register; walkdown 11/18/2026 | Original, fitted at commissioning. |
| R-08 | MAIN BOARD | - | MB-2210-0660 | 2022-11-14 | 0 | 13727.5 | 13727.5 |   | Asset register | Original, fitted at commissioning. |
| R-08 | SERVO MOTOR | J1 | C2211-0922 | 2022-11-14 | 0 | 13727.5 | 13727.5 |   | Asset register | Original, fitted at commissioning. |
| R-08 | SERVO MOTOR | J2 | C2609-0512 | 2026-08-15 | 12794 | 933.5 | 933.5 | C2211-0136 | W-014280; Stores ledger 08/15/2026 | MaintTrak shows C2609-0467, which went back to stores unfitted. Motor plate not read: check at next stop. |
| R-08 | SERVO MOTOR | J3 | C2211-0600 | 2022-11-14 | 0 | 13727.5 | 13727.5 |   | Asset register | Original, fitted at commissioning. |
| R-08 | CABLE HARNESS | J1-J6 | H-43390 | 2026-08-15 | 12794 | 933.5 | 933.5 | H-30352 | W-014302 |   |

**Sheet: PM\_Status**

| Robot | PM\_Code | Last\_Done\_Date | Last\_Done\_Arm\_Hours | Hours\_Since | Limit\_By\_Date | Limit\_By\_Hours\_Date | Next\_Due | Status | Source\_Ref | Remarks | Arm\_Hours\_Now | Avg\_Hours\_Per\_Day |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | P1 | 2026-09-20 | 17429 | 666 | 2026-12-20 |   | 2026-12-20 | DUE BY 02/13/2027 | W-014489 |   | 18095 | 11 |
| R-01 | P2 | 2026-03-15 | 15434 | 2661 | 2027-03-15 |   | 2027-03-15 | OK | W-013794 | Needs a longer outage than a Sunday stop. Plan for 02/13-02/15/2027. | 18095 | 11 |
| R-01 | P3 | 2026-03-15 | 15434 | 2661 | 2027-03-15 |   | 2027-03-15 | OK | W-013804 |   | 18095 | 11 |
| R-01 | P4 | 2024-10-12 | 9795 | 8300 | 2027-10-12 | 2027-09-05 | 2027-09-05 | OK | FSR-24-1187 | Not due. Tracker said overdue because the Merrow visit was never recorded in MaintTrak. | 18095 | 11 |
| R-01 | P5 | 2025-12-27 | 14557 | 3538 | 2029-12-27 | 2029-10-23 | 2029-10-23 | OK | W-013547 |   | 18095 | 11 |
| R-01 | P6 | 2026-03-15 | 15434 | 2661 | 2030-03-15 |   | 2030-03-15 | OK | W-013811 |   | 18095 | 11 |
| R-01 | P7 | 2026-09-20 | 17429 | 666 | 2027-03-20 |   | 2027-03-20 | OK | W-014507 |   | 18095 | 11 |
| R-02 | P1 | 2026-10-18 | 21784 | 444 | 2027-01-18 |   | 2027-01-18 | DUE BY 02/13/2027 | W-014562 |   | 22228 | 13.8 |
| R-02 | P2 | 2026-03-22 | 19041 | 3187 | 2027-03-22 |   | 2027-03-22 | OK | W-013830 | Needs a longer outage than a Sunday stop. Plan for 02/13-02/15/2027. | 22228 | 13.8 |
| R-02 | P3 | 2026-03-22 | 19041 | 3187 | 2027-03-22 |   | 2027-03-22 | OK | W-013838 |   | 22228 | 13.8 |
| R-02 | P4 | 2024-06-15 | 10467 | 11761 | 2027-06-15 | 2026-11-02 | 2026-11-02 | OVERDUE | W-012047 | OVERDUE. Passed 11,520 h about 11/02/2026 with no RS-7, so it cannot be extended. Tracker said OK to 06/15/2027: it was counting on the refurbished cabinet timer. In the Thanksgiving list. | 22228 | 13.8 |
| R-02 | P5 | 2025-02-08 | 13637 | 8591 | 2029-02-08 | 2028-03-21 | 2028-03-21 | OK | W-012756; FSR-25-0162 | Harness fitted the day of the controller exchange, arm hours 13,637. | 22228 | 13.8 |
| R-02 | P6 | 2025-02-08 | 13637 | 8591 | 2029-02-08 |   | 2029-02-08 | OK | FSR-25-0162 | Battery came new with the replacement main board. Counted from installation. Tracker said overdue. | 22228 | 13.8 |
| R-02 | P7 | 2026-08-23 | 21022 | 1206 | 2027-02-23 |   | 2027-02-23 | OK | W-014345 |   | 22228 | 13.8 |
| R-03 | P1 | 2026-10-04 | 18973 | 563 | 2027-01-04 |   | 2027-01-04 | DUE BY 02/13/2027 | W-014519 |   | 19536 | 12.3 |
| R-03 | P2 | 2026-05-03 | 17166 | 2370 | 2027-05-03 |   | 2027-05-03 | OK | W-013983 |   | 19536 | 12.3 |
| R-03 | P3 | 2026-05-03 | 17166 | 2370 | 2027-05-03 |   | 2027-05-03 | OK | W-013989 |   | 19536 | 12.3 |
| R-03 | P4 | 2023-12-09 | 6686 | 12850 | 2026-12-09 | 2026-08-02 | 2026-08-02 | OVERDUE | W-011632 | OVERDUE. W-013670 (02/21/2026) not credited: wrong grease, one cartridge. Counted from 12/09/2023. Passed 11,520 h about 08/02/2026. Needs the extra purge. In the Thanksgiving list. | 19536 | 12.3 |
| R-03 | P5 | 2025-11-29 | 15311 | 4225 | 2029-11-29 | 2029-05-09 | 2029-05-09 | OK | W-013515 |   | 19536 | 12.3 |
| R-03 | P6 | 2026-05-03 | 17166 | 2370 | 2030-05-03 |   | 2030-05-03 | OK | W-014003 |   | 19536 | 12.3 |
| R-03 | P7 | 2026-10-04 | 18973 | 563 | 2027-04-04 |   | 2027-04-04 | OK | W-014527 |   | 19536 | 12.3 |
| R-04 | P1 | 2026-10-11 | 14772 | 397 | 2027-01-11 |   | 2027-01-11 | DUE BY 02/13/2027 | W-014547 |   | 15169 | 10.3 |
| R-04 | P2 | 2026-07-26 | 14007 | 1162 | 2027-07-26 |   | 2027-07-26 | OK | W-014259 |   | 15169 | 10.3 |
| R-04 | P3 | 2025-05-16 | 9707 | 5462 | 2026-05-16 |   | 2026-05-16 | OVERDUE | W-013008 | OVERDUE. W-014041 (05/19/2026) not credited: no batteries drawn. Low battery alarm since 10/03/2026. Change on Sunday 11/22/2026, controller power ON, and in any case before MCC-4 goes off at 06:00 on 11/27/2026. | 15169 | 10.3 |
| R-04 | P4 | 2025-05-17 | 9719 | 5450 | 2028-05-17 | 2028-06-29 | 2028-05-17 | OK | W-013017 |   | 15169 | 10.3 |
| R-04 | P5 | 2026-07-04 | 13800 | 1369 | 2030-07-04 | 2030-08-07 | 2030-07-04 | OK | W-014140 |   | 15169 | 10.3 |
| R-04 | P6 | 2026-07-26 | 14007 | 1162 | 2030-07-26 |   | 2030-07-26 | OK | W-014266 |   | 15169 | 10.3 |
| R-04 | P7 | 2026-07-05 | 13800 | 1369 | 2027-01-05 |   | 2027-01-05 | DUE BY 02/13/2027 | W-014151 |   | 15169 | 10.3 |
| R-05 | P1 | 2026-09-13 | 16483 | 760 | 2026-12-13 |   | 2026-12-13 | DUE BY 02/13/2027 | W-014424 |   | 17243 | 11.5 |
| R-05 | P2 | 2026-09-13 | 16483 | 760 | 2027-09-13 |   | 2027-09-13 | OK | W-014430 |   | 17243 | 11.5 |
| R-05 | P3 | 2026-09-13 | 16483 | 760 | 2027-09-13 |   | 2027-09-13 | OK | W-014446 |   | 17243 | 11.5 |
| R-05 | P4 | 2024-09-21 | 8183 | 9060 | 2027-09-21 | 2027-06-19 | 2027-06-19 | OK | W-012335 | Not due. Tracker counted power-on hours from March 2026 (33,854); servo-on hours are 17,243. | 17243 | 11.5 |
| R-05 | P5 | 2022-09-12 | 0 | 17243 | 2026-09-12 | 2026-06-08 | 2026-06-08 | OVERDUE | Asset register, as-built; W-014004 open; PO 88134 | OVERDUE. Harness is the original, so it is counted from commissioning. Passed 15,360 h about 06/08/2026 and 48 months on 09/12/2026. No RS-7, cannot be extended. Part due 12/18/2026 (PO 88134). Fit 02/13-02/15/2027, or at any earlier stop that takes the packer down for a shift. | 17243 | 11.5 |
| R-05 | P6 | 2026-09-13 | 16483 | 760 | 2030-09-13 |   | 2030-09-13 | OK | W-014465 |   | 17243 | 11.5 |
| R-05 | P7 | 2026-09-14 | 16494 | 749 | 2027-03-14 |   | 2027-03-14 | OK | W-014480 |   | 17243 | 11.5 |
| R-06 | P1 | 2026-09-06 | 19495 | 1037 | 2026-12-06 |   | 2026-12-06 | DUE BY 02/13/2027 | W-014363 |   | 20532 | 14.2 |
| R-06 | P2 | 2026-09-06 | 19495 | 1037 | 2027-09-06 |   | 2027-09-06 | OK | W-014373 |   | 20532 | 14.2 |
| R-06 | P3 | 2026-08-09 | 19112 | 1420 | 2027-08-09 |   | 2027-08-09 | OK | Night notebook 08/09/2026; stores ledger 08/09/2026 | Done 08/09/2026 (notebook and stores ledger). Open W-014267 is complete. Tracker said overdue. | 20532 | 14.2 |
| R-06 | P4 | 2024-11-30 | 10732 | 9800 | 2027-11-30 | 2027-03-19 | 2027-03-19 | OK | W-012524 | Falls due mid-March 2027, after the 02/13/2027 window and before any later one we know of. Plan it for 02/13-02/15/2027. | 20532 | 14.2 |
| R-06 | P5 | 2025-10-18 | 15086 | 5446 | 2029-10-18 | 2028-10-18 | 2028-10-18 | OK | W-013423 |   | 20532 | 14.2 |
| R-06 | P6 | 2026-09-06 | 19495 | 1037 | 2030-09-06 |   | 2030-09-06 | OK | W-014380 |   | 20532 | 14.2 |
| R-06 | P7 | 2026-09-06 | 19495 | 1037 | 2027-03-06 |   | 2027-03-06 | OK | W-014393 |   | 20532 | 14.2 |
| R-07 | P1 | 2026-11-08 | 18437 | 141 | 2027-02-08 |   | 2027-02-08 | DUE BY 02/13/2027 | W-014610 |   | 18578 | 13.2 |
| R-07 | P2 | 2026-11-08 | 18437 | 141 | 2027-11-08 |   | 2027-11-08 | OK | W-014622 |   | 18578 | 13.2 |
| R-07 | P3 | 2026-06-11 | 16538 | 2040 | 2027-06-11 |   | 2027-06-11 | OK | W-014083 |   | 18578 | 13.2 |
| R-07 | P4 | 2024-03-16 | 6144 | 12434 | 2027-03-16 | 2026-09-11 | 2026-09-11 | OVERDUE | W-011826 | OVERDUE. Passed 11,520 h about 09/11/2026 with no RS-7, so it cannot be extended. Tracker said OK to 03/12/2027: the timer went back about 2,380 h when the main board was replaced. Hours are within about 20 h. In the Thanksgiving list. | 18578 | 13.2 |
| R-07 | P5 | 2026-02-14 | 15060 | 3518 | 2030-02-14 | 2029-05-04 | 2029-05-04 | OK | W-013646 |   | 18578 | 13.2 |
| R-07 | P6 | 2026-09-16 | 17730 | 848 | 2030-09-16 |   | 2030-09-16 | OK | FSR-26-0871 | New battery came with main board MB-2605-0440. Tracker said due. | 18578 | 13.2 |
| R-07 | P7 | 2026-03-09 | 15351 | 3227 | 2026-09-09 |   | 2026-06-11 | OVERDUE | W-013720; server backup folder list; night notebook 07/22/2026 | OVERDUE. Backup was required after the 06/11/2026 motor change. The 07/22/2026 backup is on a USB stick and the 09/16/2026 server backup holds the wrong mastering and safety zone, so neither counts. Back up after R-07 is put right. | 18578 | 13.2 |
| R-08 | P1 | 2026-11-01 | 13559 | 168 | 2027-02-01 |   | 2027-02-01 | DUE BY 02/13/2027 | W-014596 |   | 13728 | 9.9 |
| R-08 | P2 | 2026-11-01 | 13559 | 168 | 2027-11-01 |   | 2027-11-01 | OK | W-014602 |   | 13728 | 9.9 |
| R-08 | P3 | 2026-08-15 | 12794 | 934 | 2027-08-15 |   | 2027-08-15 | OK | W-014297 |   | 13728 | 9.9 |
| R-08 | P4 | 2023-11-25 | 3427 | 10300 | 2026-11-25 | 2027-03-21 | 2026-11-25 | DUE BY 02/13/2027 | W-011592 | Reaches 36 months on 11/25/2026. Wait to 02/13/2027 is allowed ONLY with form RS-7 signed by both managers before 11/25/2026. If not signed it is overdue from 11/25/2026. RS-7 limit about 03/14/2027. | 13728 | 9.9 |
| R-08 | P5 | 2026-08-15 | 12794 | 934 | 2030-08-15 | 2030-11-18 | 2030-08-15 | OK | W-014302 |   | 13728 | 9.9 |
| R-08 | P6 | 2026-08-15 | 12794 | 934 | 2030-08-15 |   | 2030-08-15 | OK | W-014306 |   | 13728 | 9.9 |
| R-08 | P7 | 2026-07-12 | 12481 | 1246 | 2027-01-12 |   | 2026-08-15 | OVERDUE | W-014202; server backup folder list | OVERDUE. Last backup (07/12/2026) is older than the J2 motor change and re-mastering on 08/15/2026. Do it Sunday 11/22/2026. | 13728 | 9.9 |

**Sheet: Shutdown\_List**

| Order | Robot | Job | When | Plan\_Hours | Parts | Reason | Sign\_Off\_Needed | Counts\_In\_40h |
|---|---|---|---|---|---|---|---|---|
| 1 | R-07 | STOP. Take out of automatic and lock out. Line 4 hand loads until lines 5 to 7 are done. | NOW. Do not wait for the window | 0 | None | Safety zone is back on the old limit (1650 mm, should be 1040 mm). The arm can travel 24 in past the guard where the tray-load operators now stand. | Plant Manager to order hand loading. EHS Manager must be told today | 0 |
| 2 | R-04 | P3 arm batteries | Sun 11/22/2026, Sunday stop. Last chance is Thu 11/26/2026, before MCC-4 goes off Fri 06:00 | 1 | 4 D cells (8 on shelf) | Batteries are overdue and alarming. They hold the arm position when the power is off. MCC-4 is off for 12 h on Friday: with flat batteries the robot loses its position on all six axes. Change with controller power ON. | None | 0 |
| 3 | R-08 | Check J2 at the zero mark, write the missing RS-2 sheet | Sun 11/22/2026, Sunday stop. If short of time, next Sunday stop | 0.5 | None | J2 motor changed 08/15/2026 and no sheet filed. Controller J2 count today is 3096596. MS-114 gives no plan hours for a check; 0.5 h allowed. | None | 0 |
| 4 | R-08 | P7 controller backup | Sun 11/22/2026, Sunday stop. Not Fri 11/27/2026 (no power) | 0.5 | None | Required after the 08/15/2026 motor change. Newest backup on the server is 07/12/2026. | None | 0 |
| 5 | R-07 | Restore J3 mastering to 6726539, check all zero marks, new RS-2 sheet | Thu 11/26/2026 06:00, first job. Sooner if Line 4 is released for about 4 hours | 2 | RS2-260722-07; red USB, locker 14 | Controller holds the pre-June count (6844345). This is why trays land low at the far end. | None | 2 |
| 6 | R-07 | Load DCS zone 1 X+ limit 1040 mm, stop test in T1 and AUTO, RS-2 sheet | Thu 11/26/2026, after line 5 | 2 | RS2-260722-07 (signature 1347094957) | Puts the safety stop back inside the new guard line. Do after mastering, because the zone is worked out from axis positions. | RS-2 sheet signed by a second person. Stop-test result to EHS Manager | 2 |
| 7 | R-07 | Check and re-teach TRAY\_MAIN and TRAY\_ALT | Thu 11/26/2026, after line 6 | 2 | Test trays | Points were touched up on 09/24, 10/07 and 10/29/2026 to suit the wrong mastering and will be off once it is right. | None | 2 |
| 8 | R-03 | P4 grease, all gearboxes, with extra purge | Thu 11/26/2026 | 14 | 28 kg RE0 (2 pails) | Overdue since about 08/02/2026, no RS-7. February job used one cartridge of food grade grease. 10 h + 4 h extra purge, double grease. | None | 14 |
| 9 | R-07 | P4 grease, all gearboxes | Fri 11/27/2026 | 8 | 6 kg RE0 (1 pail) | Overdue since about 09/11/2026, no RS-7. | None | 8 |
| 10 | R-07 | P7 controller backup, and copy the red USB to the server | Fri 11/27/2026, last job on R-07 | 0.5 | None | Server backups dated 2026-03-09 and 2026-09-16 both hold wrong settings. Mark them DO NOT RESTORE. | None | 0.5 |
| 11 | R-02 | P4 grease, all gearboxes | Fri 11/27/2026 | 10 | 14 kg RE0 (1 pail) | Overdue since about 11/02/2026, no RS-7. | None | 10 |
| 12 | R-08 | P4 grease, all gearboxes | DEFERRED to Sat 02/13 - Mon 02/15/2027 | 11 | 12 kg RE0 (order 1 pail) | Due 11/25/2026. Of the four grease jobs now due, the only one still inside its limit, so the only one that can be extended. Does not fit in the 1.5 h left, and has no power on Friday 11/27/2026. | Form RS-7: both managers, by Tue 11/24/2026 | 0 |
| 13 | R-05 | P5 cable harness | DEFERRED to Sat 02/13 - Mon 02/15/2027, or any earlier stop that takes the packer down for a shift | 8 | Harness HN-M710, PO 88134, due 12/18/2026 | Overdue since about 06/08/2026. No part before 12/18/2026 and no December outage. Cannot be extended on RS-7. | No form applies. Both managers accept it runs overdue | 0 |

**Sheet: Record\_Queries**

| Query\_No | Robot | MaintTrak\_Ref | MaintTrak\_Says | Load\_File\_Says | Evidence | Action\_Needed | Owner |
|---|---|---|---|---|---|---|---|
| 1 | R-07 | W-014484 | Main board replaced 09/16/2026, running again, closed. | Job loaded. R-07 is NOT fit to run: controller has J3 count 6844345 and zone 1 X+ 1650 mm. | Merrow restored the 03/09/2026 backup, which is older than the 06/11/2026 J3 motor change and the 07/22/2026 zone change. RS2-260722-07 calls for J3 6726539, X+ 1040 mm, signature 1347094957. Snapshot 11/18/2026 shows 6844345, 1650 mm, -1446910974. Trays low on 09/24, 10/07, 10/14, 10/29. No RS-2 … | STOP R-07 now. Then Shutdown\_List lines 5-7. Tell EHS: people have worked at the new stand since 09/16 with the old zone, and last month's ergonomic review would not have shown it. Take up the restore with Merrow. | K. Hawkins; V. Turner; E. Duncan (Merrow) |
| 2 | R-07 | W-014484, W-014538, W-014578, W-014610, W-014622 | Meter 15,351 to 16,058 from 09/16/2026. | Arm hours = timer + 2,379 from 09/16/2026. Arm total now 18,578. | Timer came back with the restored backup. Last good reading 17,529 on 08/31/2026, 12.6 h/day to the failure gives 17,730. Good to about 20 h. No P4 conclusion changes inside that margin. | Corvane readings for R-07 must add 2,379 to the controller timer from now on. Same for the monthly meter log. | R. Santos |
| 3 | R-07 | W-014346 (open), W-013720 | Backup 03/09/2026 is last; new one open. | P7 OVERDUE, last credited 03/09/2026. | 07/22/2026 backup is on the red USB in locker 14 (notebook). 09/16/2026 server backup was taken after the bad restore. | Open the USB and check it shows 1040 mm and J3 6726539 before using it. Copy to server. Mark the 2026-03-09 and 2026-09-16 folders DO NOT RESTORE. New backup after repair. Raise as open work in Corvane. | Robotics Technician |
| 4 | R-07 | None | No record of the C7 and guard move on 07/22/2026. | MOD row added. | FSR-26-0702, RS2-260722-07, notebook 07/22/2026. | None. Safety changes need a work order in future. | K. Hawkins |
| 5 | R-07 | W-011826 | P4 done 03/16/2024. Tracker: OK to 03/12/2027. | P4 OVERDUE, 12,434 h since. | Limit 11,520 h passed about 09/11/2026, before the timer was reset. No RS-7 in the folder. | In Thanksgiving list. | Robotics Technician |
| 6 | R-03 | W-013670 | P4 complete 02/21/2026, all axes, 0.8 h. | Row kept, NOT SUPPORTED. P4 counted from 12/09/2023, OVERDUE, 12,850 h since. | Ledger: 1 cartridge GR-H1-400 drawn, no RE0. The job needs 14 kg RE0 and 10 h. | In Thanksgiving list with extra purge. Ask T. Harris which gearboxes got the cartridge. I assumed all four. | K. Hawkins; T. Harris |
| 7 | R-04 | W-014041 | P3 complete 05/19/2026, 0.3 h. | Row kept, NOT SUPPORTED. P3 counted from 05/16/2025, OVERDUE. | No D cells drawn. Stores count has no variance. Low battery alarms on all six axes 10/03/2026, and on J1 since, latest 11/17/2026. | Change on Sunday 11/22/2026, power ON, before the MCC-4 cut. Ask T. Harris what was done. | Robotics Technician; K. Hawkins |
| 8 | R-02 | W-012750, W-012756, W-012764, W-012776, W-012788, W-012836, W-012851, W-012863, W-013026, W-013044, W-013052, W-013166, W-013178, W-013441, W-013641, W-013689, W-013830, W-013838, W-013980, W-014231, W-014345, W-014562 | Meter restarts at 6,214 on 02/08/2025. | Arm hours = timer + 7,423 from 02/08/2025. Arm total now 22,228. | FSR-25-0162: old controller read 13,637 at removal, refurbished one came with 6,214 on it. | Corvane readings for R-02 must add 7,423 to the controller timer from now on. Same for the monthly meter log. | R. Santos |
| 9 | R-02 | W-012047 | P4 done 06/15/2024. Tracker: OK to 06/15/2027. | P4 OVERDUE, 11,761 h since. | Limit 11,520 h passed about 11/02/2026 on corrected hours. No RS-7 in the folder. | In Thanksgiving list. | Robotics Technician |
| 10 | R-02 | None | No P6 on file. Tracker: overdue. | P6 row added, 02/08/2025. Not due until 02/08/2029. | FSR-25-0162: new main board battery fitted at Merrow shop. Shop date not given, so counted from installation. | None. | None |
| 11 | R-01 | W-012387 (cancelled), W-012827 (open) | P4 never done. Tracker: OVERDUE. | P4 row added, 10/12/2024 at 9,795 h. Next due 09/05/2027. | FSR-24-1187: full purge with 14 kg RE0. Notebook: R-01 down for Merrow that day. | Do not carry W-012827 into Corvane. R-01 comes off the Thanksgiving list. | R. Santos |
| 12 | R-05 | W-013758, W-013819, W-013849, W-014012, W-014424, W-014430, W-014446 | Meter 28,626 to 32,795 from 03/12/2026. | Servo-on hours worked out between 14,200 (02/27/2026) and 17,243.4 (11/18/2026). Arm total now 17,243. | Readings jump from 14,200 to 29,055 in a month. Controller shows power-on 34,285, servo-on 17,243: the power-on line was being read from March. | Read the servo-on line for R-05. Show whoever takes the readings. | K. Hawkins; R. Santos |
| 13 | R-05 | W-014052 (open), W-012335 | P4 due on meter. Tracker: OVERDUE. | P4 OK. 9,060 h since 09/21/2024. Next due 06/19/2027. | Corrected hours, see query 12. | Do not carry W-014052 into Corvane. R-05 comes off the Thanksgiving grease list. | R. Santos |
| 14 | R-05 | W-013410 | Wrist WU-2109 fitted to R-06 on 10/18/2025. | Job and wrist WU-2109 loaded to R-05. R-06 keeps WU-1874. | 12,676 h is the R-05 meter. RS2-251018-05 is for R-05. WU-2107 (R-05 original) came to Merrow tagged case packer A (FSR-25-1033). Notebook: "A got the rebuilt wrist". Walkdown read WU-1874 on R-06. | R-05 wrist plate is painted over. Clean it and read it at the next stop. | Robotics Technician |
| 15 | R-05 | W-014004 (open) | P5 open, harness on order. | P5 OVERDUE. Counted from commissioning 09/12/2022. | Original harness. 15,360 h passed about 06/08/2026, 48 months on 09/12/2026. No RS-7. PO 88134 promised 12/18/2026. | Carry into Corvane as open, planned 02/13/2027. Keep the harness at hand from 12/18/2026. | K. Hawkins; N. Black |
| 16 | R-06 | W-014267 (open) | P3 not done. Tracker: OVERDUE. | P3 row added, 08/09/2026. Next due 08/09/2027. | Notebook 08/09/2026: 4 cells, could not get into MaintTrak. Ledger: 4 D cells to R. Clark the same day, no WO. | Do not carry W-014267 into Corvane. R-06 comes off the Thanksgiving list. Check the date label on the box. | R. Santos; R. Clark |
| 17 | R-08 | W-014280 | J2 motor C2609-0467 fitted 08/15/2026. | J2 motor is C2609-0512. Removed motor C2211-0136. | Ledger: C2609-0467 returned the same day, wrong brake connector, not fitted. C2609-0512 issued on the same WO. | Motor plate is behind the guard and was not read. Read it at the Sunday stop. | Robotics Technician |
| 18 | R-08 | W-014280, W-014202 | RS-2 sheet not mentioned. Last backup 07/12/2026. | P7 OVERDUE since 08/15/2026. | Controller J2 count is 3096596, only sheet on file says 2831650 (commissioning). No 08/15/2026 sheet in the binder. Newest server backup 07/12/2026. Robot has stacked square since. | Check J2 zero mark, write the RS-2 sheet, then back up. Sunday 11/22/2026. | Robotics Technician; T. Harris |
| 19 | R-08 | W-014603 (open) | P4 planned for Thanksgiving. | P4 due 11/25/2026. Planned 02/13/2027, on condition of RS-7. | 36 months from 11/25/2023. 10,300 h since, so the date comes first. 10 percent limit is about 03/14/2027. | RS-7 signed by K. Hawkins and B. Howard by 11/24/2026. If not signed, change status to OVERDUE on 11/25/2026 before the load. | K. Hawkins; B. Howard |
| 20 | R-07 | None | No P6 on file. Tracker: due. | P6 row added, 09/16/2026. | FSR-26-0871: main board fitted with new battery. | None. | None |
| 21 | R-01 | None | No record. | CM row added, 06/19/2025: teach pendant cable. | Notebook; ledger TP-CBL-10 issued 06/19/2025, no WO. | None. Labour hours not recorded, left blank. | None |
| 22 | R-03 | None | No record. | CM row added, 01/13/2026: cabinet fan. | Notebook; ledger FN-CAB-24 issued 01/13/2026, no WO. | None. Labour hours not recorded, left blank. | None |
| 23 | R-08 | None | No record. | CM row added, 04/02/2026: clamp prox. | Notebook; ledger PX-M12-PNP issued 04/02/2026, no WO. | None. Labour hours not recorded, left blank. | None |
| 24 | R-07 | None | No record. | CM row added, 09/24/2026: position touch-up. | Notebook only. | None. Labour hours not recorded, left blank. | None |
| 25 | R-06 | W-010729, W-010730 | P1 on 01/15/2023 closed twice. | Loaded once, as W-010729. | Same robot, job, dates, technician, hours and notes. | None. | None |
| 26 | R-01 | W-011730, W-011731 | P1 on 02/18/2024 closed twice. | Loaded once, as W-011730. | Same robot, job, dates, technician, hours and notes. | None. | None |
| 27 | R-05 | W-011935, W-011936 | P7 on 04/14/2024 closed twice. | Loaded once, as W-011935. | Same robot, job, dates, technician, hours and notes. | None. | None |
| 28 | R-04 | W-012732, W-012733 | P7 on 01/26/2025 closed twice. | Loaded once, as W-012732. | Same robot, job, dates, technician, hours and notes. | None. | None |
| 29 | R-08 | W-013473, W-013474 | P2 on 11/09/2025 closed twice. | Loaded once, as W-013473. | Same robot, job, dates, technician, hours and notes. | None. | None |
| 30 | R-02 | W-013641, W-013642 | P1 on 02/01/2026 closed twice. | Loaded once, as W-013641. | Same robot, job, dates, technician, hours and notes. | None. | None |
| 31 | R-02 | None (asset register) | Register: controller E22C04418, main board MB-2203-1181. | Controller E24F01963, main board MB-2406-0085. | FSR-25-0162. Walkdown 11/18/2026 read E24F01963. | Update the asset register. | K. Hawkins |
| 32 | R-07 | None (asset register) | Register: main board MB-2210-0652. | Main board MB-2605-0440. | FSR-26-0871. | Update the asset register. | K. Hawkins |
| 33 | All | 68 closed jobs with no meter reading | Meter blank. | Arm hours worked out between the nearest readings. Marked in Arm\_Hours\_Basis. | Template rule 4. | None. | None |
| 34 | All | W-012387, W-012514, W-012734, W-013045, W-013085, W-011144 | Cancelled. | Not loaded. | Template rule 3. W-012387 is replaced by the Merrow job, see query 11. | None. | None |
| 35 | All | None | - | File shows the position at 11/18/2026, so the Thanksgiving jobs still show as overdue. | Load is 12/01/2026, after the window. | Enter jobs done 11/19-11/30/2026 in Corvane straight after the load, or it will schedule them again. | R. Santos; Robotics Technician |
| 36 | All | None | - | Serials for original parts are from the as-built list and were not read on the robots, apart from arm, controller and the R-06 and R-07 wrists. | Walkdown 11/18/2026 was done from outside the fence. | Read motor and harness plates as each robot comes down for work. | Robotics Technician |

**Sheet: Lists**

| Robot | Job\_Type | PM\_Code | Component | Record\_Status | Status |
|---|---|---|---|---|---|
| R-01 | PM | P1 | ARM | AS RECORDED | OK |
| R-02 | CM | P2 | CONTROLLER | CORRECTED | DUE BY 02/13/2027 |
| R-03 | MOD | P3 | MAIN BOARD | ADDED | OVERDUE |
| R-04 |   | P4 | WRIST UNIT | NOT SUPPORTED |   |
| R-05 |   | P5 | SERVO MOTOR |   |   |
| R-06 |   | P6 | CABLE HARNESS |   |   |
| R-07 |   | P7 |   |   |   |
| R-08 |   |   |   |   |   |

## Memo\_B\_Howard\_Thanksgiving\_robots.docx

[Open the file](output/Memo_B_Howard_Thanksgiving_robots.docx) · Word document, 38 KB

**MEMO**

**To:** Beatriz Howard, Plant Manager

**From:** Kavita Hawkins, Maintenance and Reliability Manager

**Cc:** Victoria Turner, EHS Manager

**Date:** November 20, 2026

**Subject:** Stop the Line 4 tray loader today, and the Thanksgiving robot work

**Please stop the Line 4 tray loader robot today and keep it stopped until we reset its safety zone.** When its control board failed in September, old settings were loaded. Its safety stop is now set about two feet past the guard, where people stand at the new tray-load position. If it goes wrong and swings out that far, nothing stops it short of them.

##### What I need from you by Tuesday night, November 24

1.  **Line 4.** Hand load from today with the three agency people. The repair is our first job on Thanksgiving morning. I would rather have Line 4 for about four hours this Sunday, November 22, so hand loading ends then. It uses the same hours, moved out of the window. Can we have it?

2.  **Tub dumper B.** Sign form RS-7 with me. It lets the gearbox grease job wait from November 25 to Presidents’ Day.

3.  **Case packer A.** Agree that its arm cables run overdue to Presidents’ Day. There is no form for this one.

##### What we do with the window

| **Robot**          | **Work**                                                                     | **Tech-hours** | **Why now**                                                                               |
|--------------------|------------------------------------------------------------------------------|----------------|-------------------------------------------------------------------------------------------|
| Line 4 tray loader | Reset safety zone and arm position, check pick points, change gearbox grease | 14.5           | Safety. Grease overdue since September                                                    |
| Line 3 palletizer  | Change gearbox grease, with extra flushing                                   | 14             | Overdue since August. Stores records show the wrong grease was drawn for the February job |
| Line 2 palletizer  | Change gearbox grease                                                        | 10             | Overdue since early November                                                              |
| **Total**          |                                                                              | **38.5 of 40** |                                                                                           |

All three grease jobs are past the limit in our standard and cannot be put off. Worn gearboxes mean a long unplanned stop. We also change the arm batteries on tub dumper A in this Sunday’s normal stop, so that Friday’s breaker test does not wipe its position.

##### What waits for Presidents’ Day, February 13 to 15

- **Tub dumper B grease (11 hours).** Of the four grease jobs now due, this is the only one still inside its limit, so the only one we may extend. It does not fit in the hours left. The form must carry both our signatures before November 25. Without them the robot is overdue from that day.

- **Case packer A arm cables (8 hours).** Past their limit since June. The part arrives December 18 and the supplier cannot do better. The risk is a cable fault that stops the packer without warning. The robot’s log shows no sign of one. From December 18 we keep the part at hand and fit it if the packer goes down first.

I am not asking for a planned outage in December.

Kavita Hawkins \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Items 1 to 3 agreed, Beatriz Howard \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_
