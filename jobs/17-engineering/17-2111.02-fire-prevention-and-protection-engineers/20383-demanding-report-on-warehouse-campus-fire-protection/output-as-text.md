# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Couchville\_Pike\_Calculations\_and\_Schedule\_2026-04-30.xlsx

[Open the file](output/Couchville_Pike_Calculations_and_Schedule_2026-04-30.xlsx) · Excel workbook, 338 KB

**Sheet: Summary**

| Couchville Pike Campus: calculations and schedule |   |   |   |   |
|---|---|---|---|---|
| Goes with the fire protection report of April 30, 2026. Pruitt Aldersgate Risk Engineering for Caney Fork Distribution. |   |   |   |   |
| Where each building stands (margin in psi at the pump discharge, lowest normal city pressure) |   |   |   |   |
| Building | Today | After engine service, May 2026 | At the end of the plan, March 2027 | Note |
| A | -39.9426 | -27.2756 | 24.328 | K-14.0 today, K-25.2 from March 2027 |
| B | -84.7506 | 5.4972 | 47.7824 | Plastic at 20 ft; plastic at 15 ft; wood at 20 ft |
| C | -6.6182 | 5.9006 | 5.9006 | Accepted 2021 edition, 250 gpm hose |
| D | Impaired. +30.7 once PIV-6 is open | 39.8786 | 39.8786 | Figures hold only with PIV-6 fully open. It was found at 3 turns of about 26 |
| E | 18.3838 | 29.9757 | 29.9757 | Wood pallets, no batteries |
| Capital |   |   |   |   |
| Committed | 451130 |   |   |   |
| Held for surprises | 23870 |   |   |   |
| Tabs |   |   |   |   |
| Demand and margin | Every case, one row each, with the full calculation |   |   |   |
| Supply | City pressure shift, flow test, suction, pump curves |   |   |   |
| PR-118 | What was left out of the record, hours short, monthly lows |   |   |   |
| Pump and drain tests | Pump test checked from raw readings, engine speed by year, main drains, valve turns |   |   |   |
| Storage | Counts from the audit, cost of each storage move, battery energy |   |   |   |
| Standards changes | R-1 to R-11 for each building |   |   |   |
| Budget | Capital plan and the options not chosen |   |   |   |
| Test register | Last completed, right interval, past due |   |   |   |
| Schedule | May 2026 to December 2027, readable |   |   |   |
| Load dates | 202 dated tasks in one flat table for the maintenance system |   |   |   |
| Audit data, PR-118 data | Source data the formulas read |   |   |   |
| Blue figures are source values. Black figures are formulas. Method and limits are in section 9 and Appendix A of the report. |   |   |   |   |

**Sheet: Demand and margin**

| Required against available pressure at the pump discharge gauge, every case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flow and pipe friction scaled from the riser placards. Margin = available − required. Negative = short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | What is being checked | Building | Edition applied | Placard K | Placard end pressure, psi | Placard flow, gpm | Placard riser pressure, psi | Highest sprinkler above riser gauge, ft | Riser gauge above pump gauge, ft | Loop loss at 2,000 gpm, psi | Pipe friction in placard, psi | K for this case | Required end pressure, psi | Sprinkler flow, gpm | Pipe friction, psi |
| A1 | A today: K-14.0, ceiling 31 ft 10 in. (35 ft row) | A | 2021 + \[R\] | 14 | 50 | 1238 | 81 | 29 | 0 | 7 | 18.443 | 14 | 75 | 1516.23 | 26.8359 |
| A2 | A under the old ceiling rule: average 29.9 ft, for comparison | A | 2021 | 14 | 50 | 1238 | 81 | 29 | 0 | 7 | 18.443 | 14 | 50 | 1238 | 18.443 |
| A3 | A option: storage cut to 17 ft (same ceiling row, no change) | A | 2021 + \[R\] | 14 | 50 | 1238 | 81 | 29 | 0 | 7 | 18.443 | 14 | 75 | 1516.23 | 26.8359 |
| A4 | A option: K-16.8 on existing outlets | A | 2026 in full | 14 | 50 | 1238 | 81 | 29 | 0 | 7 | 18.443 | 16.8 | 52 | 1515.02 | 26.7962 |
| A5 | A option, recommended: K-25.2 on new 1 in. outlets | A | 2026 in full | 14 | 50 | 1238 | 81 | 29 | 0 | 7 | 18.443 | 25.2 | 20 | 1409.36 | 23.4418 |
| B1 | B today: plastic pallets, CUP to 20 ft, 0.80 gpm/sq ft | B | 2026 in full | 11.2 | 16.1432 | 1008 | 50 | 26 | 2 | 5.5 | 22.5988 | 11.2 | 51.0204 | 1792 | 65.5178 |
| B2 | B interim: plastic pallets, CUP to 15 ft, 0.60 gpm/sq ft | B | 2026 in full | 11.2 | 16.1432 | 1008 | 50 | 26 | 2 | 5.5 | 22.5988 | 11.2 | 28.699 | 1344 | 38.4789 |
| B3 | B recommended: all wood pallets, Class III to 20 ft, 0.45 gpm/sq ft | B | 2026 in full | 11.2 | 16.1432 | 1008 | 50 | 26 | 2 | 5.5 | 22.5988 | 11.2 | 16.1432 | 1008 | 22.5988 |
| C1 | C today: no change since 2021, 250 gpm hose | C | 2021 + \[R\] | 16.8 | 52 | 1500 | 79 | 31 | 5 | 8 | 13.577 | 16.8 | 52 | 1500 | 13.577 |
| C2 | C if the 2026 edition applied, 500 gpm hose (Lakeshore desk review, or plastic pallets moved in) | C | 2026 in full | 16.8 | 52 | 1500 | 79 | 31 | 5 | 8 | 13.577 | 16.8 | 52 | 1500 | 13.577 |
| D1 | D with PIV-6 fully open: Class II to 15 ft, dry pipe | D | 2021 + \[R\] | 8 | 14.0625 | 900 | 62 | 21 | -3 | 9 | 38.8445 | 8 | 14.0625 | 900 | 38.8445 |
| E1 | E today: CUP to 27 ft on wood | E | 2021 + \[R\] | 25.2 | 20 | 1400 | 58 | 30 | 4 | 10.5 | 25.01 | 25.2 | 20 | 1400 | 25.01 |
| E2 | E if the 2026 edition applied, 500 gpm hose | E | 2026 in full | 25.2 | 20 | 1400 | 58 | 30 | 4 | 10.5 | 25.01 | 25.2 | 20 | 1400 | 25.01 |
| B today needs 0.80 gpm/sq ft and the system was designed for 0.45. The shortfall is in the sprinkler system as much as in the supply. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D is calculated with PIV-6 open. With the valve at 3 turns D is impaired whatever the margin (ES-20, 4.3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New-pump column uses the warranted minimum curve in proposal 26-0417. Case A1 passes by a few psi with the new pump only if the 250 gpm hose allowance still applies, and the pump room would exceed its rating (Supply, section 6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A4 and A5 are scaled from the Building A placard. Tri-Rivers must confirm them with a full hydraulic calculation before the order (June 5, 2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What end-sprinkler pressure can Building A get from the supply? (250 gpm hose; needs 75 psi) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Condition |   |   |   |   |   |   |   |   |   |   |   | End pressure, psi (found by trial) | Sprinkler flow | Pipe friction |
|   | Today |   |   |   |   |   |   |   |   |   |   |   | 53.9 | 1285.38 | 19.7699 |
|   | After engine service |   |   |   |   |   |   |   |   |   |   |   | 59.8 | 1353.9 | 21.7637 |
| How firm are the margins after engine service? psi |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Case | Building | As calculated | City pressure 3 psi lower than 2025 low | Loop losses 20% higher | Pump net 3% lower | All three together | Lowest PR-118 that still works, psi |   |   |   |   |   |   |   |
|   | A with K-25.2 | A | 24.328 | 21.328 | 23.0431 | 22.5841 | 18.2992 | 31.072 |   |   |   |   |   |   |   |
|   | B interim, 15 ft on plastic | B | 5.4972 | 2.4972 | 4.5507 | 3.6969 | -0.2497 | 49.9028 |   |   |   |   |   |   |   |
|   | B on wood, 20 ft | B | 47.7824 | 44.7824 | 47.13 | 45.7363 | 42.0839 | 7.6176 |   |   |   |   |   |   |   |
|   | C, 250 gpm hose | C | 5.9006 | 2.9006 | 4.6509 | 4.0241 | -0.2257 | 49.4994 |   |   |   |   |   |   |   |
|   | D | D | 39.8786 | 36.8786 | 38.9481 | 37.7687 | 33.8382 | 15.5214 |   |   |   |   |   |   |   |
|   | E | E | 29.9757 | 26.9757 | 28.5045 | 28.0246 | 23.5534 | 25.4243 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Supply**

| Water supply at the lowest normal pressure (ES-12, 2.2 and 2.5) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = measured or source value. Black = calculated. |   |   |   |   |   |   |   |
| 1. Pressure shift from test day to the lowest normal hour, PR-118 |   |   |   |   |   |   |   |
| PR-118 in the hour of the hydrant test, March 18, 2026, 10 am | 70.4 |   |   |   |   |   |   |
| PR-118 during the pump test, March 19, 2026, average of 9 and 10 am | 70.4 |   |   |   |   |   |   |
| Lowest normal hour, April 2025 to March 2026 (July 30, 2025, 5 pm) | 55.4 |   |   |   |   |   |   |
| Shift applied to both tests, psi | 15 | Same for pump test |   |   |   |   |   |
| Highest hour in the record | 78 |   |   |   |   |   |   |
| 2. Hydrant flow test, March 18, 2026 (street main at the pump house) |   |   |   |   |   |   |   |
| Static, psi | 62 |   |   |   |   |   |   |
| Residual, psi | 50 |   |   |   |   |   |   |
| Outlets flowing | 2 |   |   |   |   |   |   |
| Outlet diameter, in. | 2.5 |   |   |   |   |   |   |
| Coefficient c | 0.9 |   |   |   |   |   |   |
| Pitot, psi | 36 |   |   |   |   |   |   |
| Flow, gpm = 29.84 c d² √p × outlets | 2014.2 |   |   |   |   |   |   |
| 3. Pump suction gauge. Includes the street main, the double check assembly and the suction pipe |   |   |   |   |   |   |   |
| Suction at no flow, March 19, 2026, psi | 58 |   |   |   |   |   |   |
| Suction at 1,500 gpm, psi | 48.8 |   |   |   |   |   |   |
| Suction at 2,251 gpm, psi (check point) | 38.5 |   |   |   |   |   |   |
| Exponent for friction losses (Hazen-Williams) | 1.85 |   |   |   |   |   |   |
| Curve value at 2,251 gpm on test day. Should match the check point | 38.5054 |   |   |   |   |   |   |
| Suction at no flow, lowest normal pressure | 43 |   |   |   |   |   |   |
| Suction at 2,250 gpm (150%), lowest normal pressure | 23.5214 |   |   |   |   |   |   |
| ES-12, 2.5 limit, psi | 20 |   |   |   |   |   |   |
| Result | Meets 2.5, margin 3.5 psi |   |   |   |   |   |   |
| Highest suction at no flow in the year, psi | 65.6 |   |   |   |   |   |   |
| 4. Pump curves: net pressure = P0 − (P0 − P1) × (Q/Q1)^n, fitted through the three test points |   |   |   |   |   |   |   |
| Curve | No flow, P0 | Q1, gpm | P1, psi | Q2, gpm | P2, psi | n | Net at 1,500 gpm |
| Today: March 2026 test as run, engine slowing to 1,650 and 1,590 rpm | 81.2 | 1500 | 58.2 | 2251 | 30 | 1.9715 | 58.2 |
| After engine service: March 2026 test corrected to 1,760 rpm | 80.8 | 1600 | 66.2 | 2492 | 36.8 | 2.4898 | 68.3672 |
| Cross-check: March 2025 test as run, before the engine was rebuilt | 81.6 | 1504 | 68.5 | 2256 | 45.8 | 2.4795 | 68.5862 |
| Proposed new pump: 1,500 gpm at 105 psi, shutoff 126. 150% point taken at 65% of rated pressure | 126 | 1500 | 105 | 2250 | 68.25 | 2.4949 | 105 |
| 5. Pressure available at the pump discharge gauge, lowest normal pressure, psi |   |   |   |   |   |   |   |
| Flow, gpm | Suction | Today | After engine service | Cross-check, 2025 speeds | With new pump |   |   |
| 0 | 43 | 124.2 | 123.8 | 124.6 | 169 |   |   |
| 250 | 42.6656 | 123.193 | 123.322 | 124.112 | 168.425 |   |   |
| 500 | 41.7946 | 120.358 | 121.788 | 122.541 | 166.44 |   |   |
| 750 | 40.448 | 115.783 | 119.034 | 119.715 | 162.723 |   |   |
| 1000 | 38.6547 | 109.514 | 114.924 | 115.493 | 157.018 |   |   |
| 1250 | 36.434 | 101.579 | 109.338 | 109.753 | 149.109 |   |   |
| 1500 | 33.8 | 92 | 102.167 | 102.386 | 138.8 |   |   |
| 1750 | 30.764 | 80.7957 | 93.3146 | 93.292 | 125.915 |   |   |
| 2000 | 27.3352 | 67.9803 | 82.6883 | 82.3779 | 110.289 |   |   |
| 2250 | 23.5214 | 53.5663 | 70.2027 | 69.5571 | 91.7714 |   |   |
| 2500 | 19.3295 | 37.5644 | 55.7769 | 54.7478 | 70.2168 |   |   |
| 6. Highest pressure in the pump room with no flow, against 175 psi rated parts |   |   |   |   |   |   |   |
| Existing pump, psi | 146.8 |   |   |   |   |   |   |
| Proposed new pump, psi | 191.6 |   |   |   |   |   |   |
| Over the 175 psi rating by | 16.6 |   |   |   |   |   |   |

**Sheet: PR-118**

| City pressure record: what was left out, and when C and B fall short |   |   |   |
|---|---|---|---|
| From Mill Creek hourly averages, April 1, 2025 to March 31, 2026 (8,760 hours). |   |   |   |
| Hours | Count | First | Last |
| Normal hours used | 8746 |   |   |
| Left out: transmitter calibration | 3 | Jun 3, 2025 9 am | Jun 3, 2025 11 am |
| Left out: documented main break | 11 | Nov 9, 2025 3 pm | Nov 10, 2025 1 am |
| Lowest reading in the main break, psi (not used) | 21.9 |   |   |
| Hours in the past year when the engine as it runs today would have left a building short |   |   |   |
| Case | PR-118 needed, psi | Normal hours below that | Share of the year |
| C at 250 gpm hose | 62.0182 | 531 | 0.0607 |
| B at 15 ft on plastic pallets | 63.2692 | 754 | 0.0862 |
| Lowest, average and highest normal hour by month, psi |   |   |   |
| Month | Lowest | Average | Highest |
| April 2025 | 68.8 | 72.8854 | 78 |
| May 2025 | 67.9 | 72.4499 | 78 |
| June 2025 | 61 | 68.8449 | 75.7 |
| July 2025 | 55.4 | 62.3372 | 69.5 |
| August 2025 | 56.5 | 64.3241 | 73.1 |
| September 2025 | 64.2 | 70.7607 | 77.3 |
| October 2025 | 68.1 | 72.5874 | 77.9 |
| November 2025 | 68.6 | 72.8437 | 78 |
| December 2025 | 68.6 | 72.8005 | 77.9 |
| January 2026 | 68.4 | 73.0176 | 78 |
| February 2026 | 68.8 | 72.9153 | 77.9 |
| March 2026 | 68.4 | 72.8168 | 78 |
| Ten lowest normal hours |   |   |   |
| Local time | psi |   |   |
| Jul 30, 2025, 5 PM | 55.4 |   |   |
| Jul 25, 2025, 5 PM | 55.9 |   |   |
| Jul 21, 2025, 5 PM | 56.1 |   |   |
| Jul 23, 2025, 5 PM | 56.2 |   |   |
| Jul 25, 2025, 6 PM | 56.2 |   |   |
| Jul 22, 2025, 5 PM | 56.3 |   |   |
| Jul 19, 2025, 5 PM | 56.4 |   |   |
| Jul 24, 2025, 5 PM | 56.4 |   |   |
| Jul 30, 2025, 4 PM | 56.4 |   |   |
| Jul 18, 2025, 5 PM | 56.5 |   |   |

**Sheet: Pump and drain tests**

| Annual pump tests and quarterly main drains |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sources: Tri-Rivers forms 2024 to 2026, history sheet, quarterly reports Q1 2025 to Q1 2026. |   |   |   |   |   |   |   |   |
| 1. March 19, 2026 pump test, checked from the raw readings |   |   |   |   |   |   |   |   |
| Point | Speed, rpm | Suction, psi | Discharge, psi | Nozzles | Pitot, psi | Flow, gpm | Net as run, psi | Net at 1,760 rpm |
| No flow | 1764 | 58 | 139.2 | 0 | 0 | 0 | 81.2 | 80.8322 |
| 100% | 1650 | 48.8 | 107 | 3 | 31.8 | 1499.62 | 58.2 | 66.2187 |
| 150% | 1590 | 38.5 | 68.5 | 4 | 40.3 | 2250.92 | 30 | 36.758 |
| Net as run at 1,500 gpm as a share of the 70 psi nameplate |   |   |   |   |   |   | 0.8314 |   |
| Net at rated speed and 1,500 gpm as a share of nameplate |   |   |   |   |   |   | 0.9767 |   |
| Speed lost between no flow and 150% |   |   |   |   |   |   | 0.0986 |   |
| 2. Pump and engine by year |   |   |   |   |   |   |   |   |
| Year | Speed at 100%, rpm | Net at 1,760 rpm, rated flow, psi | Share of 1998 acceptance (70.6) |   |   |   |   |   |
| 2021 | 1759 | 69.6 | 0.9858 |   |   |   |   |   |
| 2022 | 1758 | 69.5 | 0.9844 |   |   |   |   |   |
| 2023 | 1758 | 69.3 | 0.9816 |   |   |   |   |   |
| 2024 | 1758 | 69.2 | 0.9802 |   |   |   |   |   |
| 2025 | 1757 | 68.9 | 0.9759 |   |   |   |   |   |
| 2026 | 1650 | 68.4 | 0.9688 |   |   |   |   |   |
| Injection pump and governor rebuilt November 12, 2025 (WO-251492). Only idle and no-load speed were set. |   |   |   |   |   |   |   |   |
| 3. Main drain: static minus residual, psi. A jump in one building points to a restriction feeding that building |   |   |   |   |   |   |   |   |
| Building | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | Q1 2026 | Change, Q1 2025 to Q1 2026 |   |   |
| A | 10 | 9 | 9 | 9 | 9 | -1 |   |   |
| B | 9 | 9 | 9 | 9 | 9 | 0 |   |   |
| C | 11 | 10 | 11 | 10 | 10 | -1 |   |   |
| D | 9 | 10 | 9 | 26 | 27 | 18 |   |   |
| E | 11 | 11 | 12 | 12 | 11 | 0 |   |   |
| Each cell holds static − residual from the quarterly report. PIV-6 was dug up and repacked October 14, 2025 (WO-251443). |   |   |   |   |   |   |   |   |
| 4. Building D: estimate of the extra loss through PIV-6 (indicative only) |   |   |   |   |   |   |   |   |
| Extra loss at the drain flow, psi (Q4 2025 and Q1 2026 average less Q1 to Q3 2025 average) | 17.1667 |   |   |   |   |   |   |   |
| Estimated 2 in. drain flow at 33 psi, gpm (c = 0.8, 2.067 in. bore) | 585.904 |   |   |   |   |   |   |   |
| Extra loss at the 900 gpm sprinkler demand, psi | 40.5058 |   |   |   |   |   |   |   |
| Margin in D with the valve open, today, psi | 30.674 |   |   |   |   |   |   |   |
| 5. Yard valve turns, April 2, 2026 |   |   |   |   |   |   |   |   |
| Valve | Serves | Turns, as found to closed | Share of the 26 turns typical |   |   |   |   |   |
| PIV-1 | Pump | 26 | 1 |   |   |   |   |   |
| PIV-2 | A | 27 | 1.0385 |   |   |   |   |   |
| PIV-3 | B | 26 | 1 |   |   |   |   |   |
| PIV-4 | C | 26.5 | 1.0192 |   |   |   |   |   |
| SV-5 | Loop, north | 27 | 1.0385 |   |   |   |   |   |
| PIV-6 | D | 3 | 0.1154 |   |   |   |   |   |
| PIV-7 | E | 26 | 1 |   |   |   |   |   |

**Sheet: Storage**

| What is stored, March 24 to 26, 2026, and what moving it costs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts are live from the Audit data tab. |   |   |   |   |   |   |   |
| Building | Positions | Filled | Open | Top of storage, ft | Positions on plastic pallets | Share on plastic | Most plastic in product, % |
| A | 13440 | 13130 | 310 | 22 | 0 | 0 | 72 |
| B | 9600 | 8740 | 860 | 20 | 6960 | 0.725 | 4 |
| C | 16800 | 16380 | 420 | 29 | 0 | 0 | 72 |
| D | 3600 | 3350 | 250 | 15 | 0 | 0 | 3 |
| E | 8400 | 6500 | 1900 | 27 | 0 | 0 | 71 |
| Building B: emptying the top level |   |   |   |   |   |   |   |
| Positions in the top level (one of four) | 2400 |   |   |   |   |   |   |
| Loads to move out, after filling the three lower levels | 1540 |   |   |   |   |   |   |
| Wood-pallet loads in B that could move | 2410 |   |   |   |   |   |   |
| Open positions in E | 1900 |   |   |   |   |   |   |
| Open in E after B loads move in | 360 |   |   |   |   |   |   |
| Positions the tool account wants | 1400 |   |   |   |   |   |   |
| Outside storage, \$ per position per month | 14 |   |   |   |   |   |   |
| If those loads went outside: \$ per year | 258720 |   |   |   |   |   |   |
| Return to wood pallets: \$ per year, operating budget | 68000 |   |   |   |   |   |   |
| Building A: the 17 ft idea |   |   |   |   |   |   |   |
| Positions lost (one level of four) | 3360 |   |   |   |   |   |   |
| Loads to find space for | 3050 |   |   |   |   |   |   |
| Cost if they went outside, \$ per year | 512400 |   |   |   |   |   |   |
| Required end pressure at 22 ft, psi | 75 |   |   |   |   |   |   |
| Required end pressure at 17 ft, psi | 75 |   |   |   |   |   |   |
| Tool account: battery energy as described in the April 21 email |   |   |   |   |   |   |   |
| Pack energy, Wh (18 V × 5.0 Ah) | 90 |   |   |   |   |   |   |
| Kit pallet: 48 kits × 2 packs, kWh | 8.64 |   |   |   |   |   |   |
| Spare pack pallet: 120 packs, kWh | 10.8 |   |   |   |   |   |   |
| Account total: 1,250 kit and 150 spare-pack positions, MWh | 12.42 |   |   |   |   |   |   |

**Sheet: Standards changes**

| 2021 to 2026 editions: what each change does at each building |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| \[R\] applies to every system, fix by December 31, 2027. Others apply only where a building has changed or is rebuilt. |   |   |   |   |   |   |   |
| No. | Change | \[R\]? | A | B | C | D | E |
| R-1 | Lowest normal city pressure (ES-12, 2.2) | Yes | Short 40 psi today; counts against A | Counts in every B case | Short 6.6 psi until the engine is serviced | Meets | Meets |
| R-2 | Suction above 20 psi at 150% flow (2.5) | Yes | 23.5 psi. Meets | 23.5 psi. Meets | 23.5 psi. Meets | 23.5 psi. Meets | 23.5 psi. Meets |
| R-3 | Overdue tests reported with dates (ES-20, 3.1) | Yes | Sprinkler sample test overdue | None | Pipe assessment overdue | Dry sprinklers, full trip, air leakage overdue | Pipe assessment overdue |
| R-4 | 5 working days of notice (4.2) | Yes | Dates in Schedule | Dates in Schedule | Dates in Schedule | Dates in Schedule | Dates in Schedule |
| R-5 | Ceiling at highest point (ES-41, 2.1) | Yes | 29.9 ft becomes 31 ft 10 in. Next row: 75 psi, not 50 | 28 ft 8 in. Same row | 34 ft 6 in. Same row | 23 ft flat. Same row | 33 ft 0 in. Same row |
| R-6 | Plastic pallets, one or two classes (2.3) | No | No plastic pallets | Applies: pallets changed. Class III becomes CUP | No plastic pallets | No plastic pallets | No plastic pallets |
| R-7 | ESFR hose 500 gpm (3.2) | No | Applies once sprinklers are replaced | Not ESFR. 500 gpm already | Does not apply. Stays at 250 gpm | Not ESFR. 500 gpm already | Does not apply. Stays at 250 gpm |
| R-8 | Solid shelving up to 20 sq ft (3.4) | Yes | Open wire mesh. Meets | Open wire mesh. Meets | Open wire mesh. Meets | No shelves. Meets | Open wire mesh. Meets |
| R-9 | Transverse flues 3 in. (3.5) | Yes | 3.5 to 6 in. Meets | 3 to 6 in. Meets, no spare | 4 to 6 in. Meets | 4 to 7 in. Meets | 3.5 to 6 in. Meets |
| R-10 | Idle pallets inside: 6 ft, 4 stacks, 8 ft away (4.1) | Yes | None inside | 3 stacks at 5 ft. Distance to racks not recorded, check by May 8 | None inside | None inside | 4 stacks at 5 ft, 12 ft away. Meets |
| R-11 | K-25.2 at 45 ft ceiling (Table 3) | No | Ceiling under 35 ft. No effect | Not ESFR | Not K-25.2 | Not ESFR | Ceiling under 35 ft. No effect |

**Sheet: Budget**

| Capital plan against \$475,000 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prices: Tri-Rivers proposal 26-0417, April 14, 2026, firm for 60 days (order by Friday, June 12). |   |   |   |   |   |   |
| Step | Work | Quantity | Unit price | Cost | When | Why |
| 1 | Service FP-01 engine and flow test it (item 2) | 1 | 11800 | 11800 | May 19 to 20, 2026 | Closes C. Needed for B at 15 ft |
| 2 | Private loop flow test (item 9) | 1 | 5600 | 5600 | Jun 3, 2026 | Past due. Confirms the losses used in every margin |
| 3 | Pipe assessments: C, E, D, A (item 8) | 4 | 1900 | 7600 | Jun 9, Jun 11, Jul 17, 2026; Mar 9, 2027 | C and E past due |
| 4 | Laboratory test, Building A, 22 sprinklers (item 10) | 22 | 165 | 3630 | Jun 16 to 17, 2026 | Past due. A relies on these sprinklers until March 2027 |
| 5 | Replace 62 dry pendent sprinklers in D (item 6) | 1 | 34100 | 34100 | Jul 13 to 16, 2026 | Past due. 2009 sprinklers, frost seen |
| 6 | DPV-1 full flow trip and air leakage test (item 7) | 1 | 2400 | 2400 | Jul 17, 2026 | Past due |
| 7 | Building A: K-25.2 sprinklers (item 4) | 1 | 386000 | 386000 | Order by Jun 12, 2026; on site Jan 19 to Mar 15, 2027 | Closes A |
|   | Committed |   |   | 451130 |   |   |
|   | Approved through 2027 |   |   | 475000 |   |   |
|   | Held for surprises |   |   | 23870 |   | 5.3% of the committed amount |
| Not priced and not in the total: extra work on PIV-6, tamper switches for the seven yard valves, fire watch labor, moving loads in B, our own re-evaluations. |   |   |   |   |   |   |
| Return to wood pallets in B (\$68,000 a year) is in the operating budget, not here. |   |   |   |   |   |   |
| Tri-Rivers quoted \$660 for four sample sprinklers in A. The sample is the larger of 4 or 1% of the sprinklers: 1% of 2,134 = 22. |   |   |   |   |   |   |
| Other ways to spend it |   |   |   |   |   |   |
|   | Option |   |   | Cost | Fits \$475,000? | Result |
|   | New pump only (item 1) |   |   | 318000 | Yes | B stays 47 psi short at 20 ft on plastic. Pump room 17 psi over its rating. A passes by 5 psi only with the old 250 gpm hose allowance |
|   | New pump and K-16.8 in A (items 1 and 3): the Tri-Rivers plan |   |   | 546000 | No | Over budget. B still short. Pump room over its rating |
|   | Engine service and K-16.8 in A (items 2 and 3) |   |   | 239800 | Yes | A still 16 psi short |
|   | In-rack sprinklers in B (item 5) |   |   | 540000 | No | Over budget by itself |
|   | Engine service and K-25.2 in A (items 2 and 4): core of the recommended plan |   |   | 397800 | Yes | A and C adequate. B by storage change |

**Sheet: Test register**

| Every recurring test: last done, correct interval, what is past due |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Status is calculated for the date in B3. Intervals follow NFPA 25, as ES-20, 3.1 requires. Tri-Rivers to confirm the edition in force locally. |   |   |   |   |   |   |   |   |
| Status date | 2026-04-30 |   |   |   |   |   |   |   |
| Asset | Item | Last completed | Interval in your system | Interval to load | Due | Status | Planned | By |
| FP-01 | Fire pump, annual flow test | 2026-03-19 | 12 months | 12 months | 2027-03-19 | Current | May 20, 2026 (after service); Mar 18, 2027 | Tri-Rivers |
| FP-01 | Diesel engine, weekly no-flow run | 2026-04-13 | 7 days | 7 days | 2026-04-20 | Confirm Apr 20, 27 | Every Monday from May 4, 2026 | T. Boyd, L. Ortega |
| FP-01 | Diesel fuel sample | 2025-09-16 | 12 months | 12 months | 2026-09-16 | Current | Sep 15, 2026; Sep 14, 2027 | Tri-Rivers |
| BFP-01 | Double check detector assembly, annual test | 2026-03-19 | 12 months | 12 months | 2027-03-19 | Current | Mar 18, 2027 | Tri-Rivers |
| LOOP | Private loop, full flow test | 2019-05-14 | As needed | 5 years | 2024-05-14 | PAST DUE | Jun 3, 2026 | Tri-Rivers |
| HYD-1 to 8 | Yard hydrants, flow and drain | 2025-09-24 | 12 months | 12 months | 2026-09-24 | Current | Sep 23, 2026; Sep 22, 2027 | T. Boyd, Tri-Rivers |
| VALVES | Control valves, full travel and return | 2025-09-24 | 12 months | 12 months | 2026-09-24 | Current | Sep 22, 2026; Sep 21, 2027 | T. Boyd, Tri-Rivers |
| PIV-1 to 7 | Yard valves, monthly inspection (locked, not electrically supervised) | No record | Not in system | 1 month | Start May 2026 | No record | First Tuesday of each month from May 5, 2026 | T. Boyd |
| GAUGES | Pressure gauges, replace | 2023-02-08 | 60 months | 5 years | 2028-02-08 | Current | Jan 18 to Feb 4, 2028 | Tri-Rivers |
| A-SPK | A: ESFR sprinklers, sample test | No record | 50 years | 20 years, then 10 | 2018-08-01 | PAST DUE | Jun 16, 2026; all replaced by Mar 15, 2027 | Tri-Rivers, laboratory |
| A-INT | A: internal pipe assessment | 2022-06-15 | 60 months | 5 years | 2027-06-15 | Current | Mar 9, 2027 | Tri-Rivers |
| B-SPK | B: upright sprinklers, sample test | No record | 50 years | 50 years | 2054-05-01 | Current | Not due in period | - |
| B-INT | B: internal pipe assessment | 2023-02-08 | 60 months | 5 years | 2028-02-08 | Current | Jan 18 to Feb 4, 2028 | Tri-Rivers |
| C-SPK | C: ESFR sprinklers, sample test | No record | 50 years | 20 years, then 10 | 2031-03-01 | Current | Not due in period | - |
| C-INT | C: internal pipe assessment | 2020-08-19 | 120 months | 5 years | 2025-08-19 | PAST DUE | Jun 9, 2026 | Tri-Rivers |
| D-SPK-U | D: upright sprinklers, roof space, sample test | No record | 50 years | 50 years | 2048-08-01 | Current | Not due in period | - |
| D-SPK-P | D: 62 dry pendent sprinklers, test or replace | No record | 50 years | 10 years (15 in newer editions) | 2019-11-01 | PAST DUE | Replace Jul 13 to 16, 2026 | Tri-Rivers |
| D-DPV-P | D: DPV-1 partial flow trip test | 2025-09-09 | 12 months | 12 months | 2026-09-09 | Current | Jul 17, 2026 (full flow); Jul 13, 2027 | Tri-Rivers |
| D-DPV-F | D: DPV-1 full flow trip test | 2021-09-21 | When modified | 3 years | 2024-09-21 | PAST DUE | Jul 17, 2026 | Tri-Rivers |
| D-AIR | D: air leakage test | 2021-09-21 | When modified | 3 years | 2024-09-21 | PAST DUE | Jul 17, 2026 | Tri-Rivers |
| D-INT | D: internal pipe assessment | 2021-09-21 | 60 months | 5 years | 2026-09-21 | Current | Jul 17, 2026 | Tri-Rivers |
| E-SPK | E: ESFR sprinklers, sample test | No record | 50 years | 20 years, then 10 | 2039-03-01 | Current | Not due in period | - |
| E-INT | E: internal pipe assessment | No record | Not scheduled | 5 years | 2024-03-01 | PAST DUE | Jun 11, 2026 | Tri-Rivers |
| ALL-QTR | Quarterly inspection and main drains, A to E | 2026-02-17 | 3 months | 3 months | 2026-05-17 | Current | May 14, Aug 13, Nov 12, 2026; Feb 11, May 13, Aug 12, Nov 10, 2027 | Tri-Rivers |
| CHK-01 | Pump and riser check valves, internal | 2023-02-08 | 60 months | 5 years | 2028-02-08 | Current | Jan 18 to Feb 4, 2028 | Tri-Rivers |
| EVAL | Five-year storage re-evaluation, A to E | 2021-10-28 | Not in system | 5 years or on change | 2026-10-28 | Current | This report; B Aug 28, 2026; A Mar 31, 2027 | Pruitt Aldersgate |
| Yellow = the interval in your system needs changing. |   |   |   |   |   |   |   |   |
| A-SPK and D-SPK-P are past due under both the older and the newer NFPA 25 intervals (20 or 25 years for fast-response sprinklers; 10 or 15 years for dry sprinklers). |   |   |   |   |   |   |   |   |
| Not in the register at all: annual floor-level check of sprinklers, pipe and hangers; five-year pressure test of fire department connection piping. Ask Tri-Rivers for any record by May 29, 2026. |   |   |   |   |   |   |   |   |
| C-INT: the ten-year interval in the system has no written basis in the records we were given. |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Review schedule, May 2026 through December 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per event. Weekly and monthly rounds are listed at the bottom and dated one by one in the Load dates tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Start | Finish | Type | Asset | Building | What | Who does it | Who sees it is done | Pump or system out? | Notice to Lakeshore by | Last completed | Interval | Cost | Note |
| S-01 | 2026-04-30 | 2026-04-30 | Fix | PIV-6 | D | Open PIV-6 fully (about 23 more turns), lock it, then run the Building D main drain test. Report the impairment to Lakeshore the same day | T. Boyd with Tri-Rivers (R. Jimenez) | C. Arnold | Open now | Same day | 2026-04-02 | Once |   | Residual should return to about 49 to 53 psi with a static near 60. If it does not, D stays impaired. |
| S-02 | 2026-05-01 | 2026-05-01 | Test | FP-01 | Pump | Confirm the weekly runs of April 20 and 27 were done. Our copy of the records stops at April 16 | C. Arnold | C. Arnold | No | - | 2026-04-13 | Once |   |   |
| S-03 | 2026-05-05 | 2026-05-05 | Decision | Program | All | Capital meeting. Release \$451,130 | J. Mendoza | L. Abernathy | No | - | - | Once |   |   |
| S-04 | 2026-05-06 | 2026-05-06 | Decision | B-storage | B | Give the pallet pool 60 days of notice. Stop plastic pallets going to the top level | M. Sanders | M. Sanders | No | - | - | Once |   | Notice ends July 5; six weeks to cycle out ends August 16. |
| S-05 | 2026-05-06 | 2026-05-06 | Decision | Program | All | Order engine service, loop flow test, pipe assessments (C, D, E) and Building A sample test | C. Arnold | C. Arnold | No | - | - | Once |   |   |
| S-06 | 2026-05-08 | 2026-05-08 | Decision | D-SPK-P | D | Order 62 dry pendent sprinklers (8 weeks to ship) | C. Arnold | C. Arnold | No | - | - | Once |   |   |
| S-07 | 2026-05-08 | 2026-05-08 | Storage | B-storage | B | Measure the distance from the 3 idle pallet stacks to the racks. Move them if under 8 ft | M. Sanders | M. Sanders | No | - | - | Once |   |   |
| S-08 | 2026-05-08 | 2026-05-08 | Storage | STORAGE | A, E | Check the vacuum cleaners in A and the returned goods in E for lithium-ion batteries. Separate any found and tell us | M. Sanders | M. Sanders | No | - | - | Once |   |   |
| S-09 | 2026-05-14 | 2026-05-14 | Test | ALL-QTR | A to E | Quarterly inspection, waterflow alarms and main drains. Include the annual floor-level check of sprinklers, pipe and hangers | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-05-07 | 2026-02-17 | 3 months |   | Compare each drain with its own best result in the past year, not with the last quarter. |
| S-10 | 2026-05-19 | 2026-05-20 | Fix | FP-01 | Pump | Service the engine: set governor and injection timing under load. Three-point flow test, results at actual speed | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-05-12 | 2026-03-19 | Once | 11800 | Accept only if speed holds at 1,745 rpm or more at all points and actual net pressure is at least 66.5 psi at 1,500 gpm and 44 psi at 2,250 gpm. |
| S-11 | 2026-05-22 | 2026-05-22 | Storage | B-storage | B | Top level of B empty, no load above 15 ft. 1,540 wood-pallet loads moved to E | M. Sanders | M. Sanders | No | - | - | Once |   |   |
| S-12 | 2026-05-22 | 2026-05-22 | Decision | PIV-1 to 7 | Yard | Get a price for tamper switches on the seven yard valves, to be paid from the reserve | C. Arnold | C. Arnold | No | - | - | Once |   |   |
| S-13 | 2026-05-22 | 2026-05-22 | Decision | Program | A, B | Ask the Nashville Fire Department for a pre-plan visit: connections, storage, pump | C. Arnold | C. Arnold | No | - | - | Once |   |   |
| S-14 | 2026-05-29 | 2026-05-29 | Re-evaluation | Report | All | Addendum 1 to Lakeshore: engine retest, position on C and the supply, B height check. Confirm whether the fire department connection piping has a five-year pressure test on file | Pruitt Aldersgate (K. Grant, C. George) | L. Abernathy | No | - | - | Once |   | Lakeshore's deadline for the report is May 29. |
| S-15 | 2026-06-03 | 2026-06-03 | Test | LOOP | Loop | Private loop flow test, all sections | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-05-27 | 2019-05-14 | 5 years | 5600 | PAST DUE since May 14, 2024. |
| S-16 | 2026-06-05 | 2026-06-05 | Decision | A-SPK | A | Contractor hydraulic calculation for the K-25.2 change sent to Lakeshore. Written acceptance requested by June 11 | Tri-Rivers (R. Jimenez), reviewed by Pruitt Aldersgate | C. Arnold | No | - | - | Once |   |   |
| S-17 | 2026-06-09 | 2026-06-09 | Test | C-INT | C | Internal pipe assessment | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-06-02 | 2020-08-19 | 5 years | 1900 | PAST DUE since August 19, 2025. |
| S-18 | 2026-06-11 | 2026-06-11 | Test | E-INT | E | Internal pipe assessment | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-06-04 | None on record | 5 years | 1900 | PAST DUE since March 2024. Never done. |
| S-19 | 2026-06-12 | 2026-06-12 | Decision | A-SPK | A | Last working day to order the K-25.2 sprinklers at the quoted price (14 weeks to ship) | C. Arnold | C. Arnold | No | - | - | Once |   | Quotation of April 14 is firm for 60 days, to Saturday, June 13. |
| S-20 | 2026-06-16 | 2026-06-17 | Test | A-SPK | A | Remove 22 sprinklers (1% of 2,134) for laboratory test, replace like for like | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-06-09 | None on record | 20 years, then 10 | 3630 | PAST DUE since August 2018 (2023 under the newer 25-year interval). Results due July 29. |
| S-21 | 2026-06-26 | 2026-06-26 | Re-evaluation | Report | All | Addendum 2 to Lakeshore: loop losses from the new test, all margins updated | Pruitt Aldersgate (K. Grant, C. George) | L. Abernathy | No | - | 2019-05-14 | After each loop test |   |   |
| S-22 | 2026-07-13 | 2026-07-16 | Fix | D-SPK-P | D | Replace 62 dry pendent sprinklers through the freezer ceiling | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-07-06 | None on record | 10 years (15 in newer editions) | 34100 | PAST DUE since November 2019 (2024 under the 15-year interval). |
| S-23 | 2026-07-17 | 2026-07-17 | Test | D-DPV-F | D | DPV-1 full flow trip test | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-07-10 | 2021-09-21 | 3 years | 2400 | PAST DUE since September 21, 2024. Also covers the 2026 partial trip. Cost includes the air leakage test. |
| S-24 | 2026-07-17 | 2026-07-17 | Test | D-AIR | D | Air leakage test | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-07-10 | 2021-09-21 | 3 years |   | PAST DUE since September 21, 2024. |
| S-25 | 2026-07-17 | 2026-07-17 | Test | D-INT | D | Internal pipe assessment and inside of DPV-1 | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-07-10 | 2021-09-21 | 5 years | 1900 | Due September 21, 2026. Same shutdown. |
| S-26 | 2026-07-29 | 2026-07-29 | Decision | A-SPK | A | Laboratory results for Building A. If any sprinkler fails, tighten the Building A fire watch and tell Lakeshore | C. Arnold with Pruitt Aldersgate | C. Arnold | No | - | - | Once |   |   |
| S-27 | 2026-08-13 | 2026-08-13 | Test | ALL-QTR | A to E | Quarterly inspection, waterflow alarms and main drains | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-08-06 | 2026-02-17 | 3 months |   |   |
| S-28 | 2026-08-18 | 2026-08-20 | Storage | B-storage | B | Audit every rack run in B: no plastic pallets left | Pruitt Aldersgate (K. Grant, C. George) with M. Sanders | M. Sanders | No | - | 2026-03-26 | Once |   |   |
| S-29 | 2026-08-28 | 2026-08-28 | Re-evaluation | Report | B | Addendum 3 to Lakeshore: B on wood pallets, 20 ft, 2026 edition. Ask for written acceptance | Pruitt Aldersgate (K. Grant, C. George) | L. Abernathy | No | - | 2021-10-28 | 5 years or on change |   |   |
| S-30 | 2026-08-31 | 2026-09-18 | Storage | B-storage | B | Refill the top level of B after Lakeshore accepts in writing | M. Sanders | M. Sanders | No | - | - | Once |   |   |
| S-31 | 2026-09-15 | 2026-09-15 | Test | FP-01 | Pump | Diesel fuel sample | Tri-Rivers (R. Jimenez) | C. Arnold | No | - | 2025-09-16 | 12 months |   |   |
| S-32 | 2026-09-17 | 2026-09-17 | Storage | STORAGE | A to E | Storage audit before peak: product, pallets, height, flues, idle pallets | Pruitt Aldersgate (K. Grant, C. George) with M. Sanders | M. Sanders | No | - | 2026-03-26 | 6 months |   |   |
| S-33 | 2026-09-18 | 2026-09-18 | Fix | A-SPK | A | K-25.2 sprinklers on site (14 weeks from June 12) | Tri-Rivers (R. Jimenez) | C. Arnold | No | - | - | Once |   |   |
| S-34 | 2026-09-22 | 2026-09-22 | Test | VALVES | All | All control valves, full travel and return, turns counted. Main drain after each | T. Boyd with Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-09-15 | 2025-09-24 | 12 months |   |   |
| S-35 | 2026-09-23 | 2026-09-23 | Test | HYD-1 to 8 | Loop | Yard hydrants, flow and drain | T. Boyd with Tri-Rivers (R. Jimenez) | C. Arnold | No | - | 2025-09-24 | 12 months |   |   |
| S-36 | 2026-10-01 | 2027-01-15 | Storage | FREEZE | All | Peak freeze: no sprinkler shutdowns, no contractors in the racks | M. Sanders | M. Sanders | No | - | - | Once |   |   |
| S-37 | 2026-10-09 | 2026-10-09 | Re-evaluation | Report | All | Compare the lowest hour of summer 2026 at PR-118 with 55.4 psi. Tell Lakeshore if it was lower | Pruitt Aldersgate (K. Grant, C. George) with C. Tran, Mill Creek | L. Abernathy | No | - | 2026-04-10 | After each summer |   |   |
| S-38 | 2026-10-27 | 2026-10-27 | Test | DPV-1 | D | Empty low point drains before cold weather | T. Boyd | C. Arnold | No | - | 2025-12-09 | 12 months |   |   |
| S-39 | 2026-11-12 | 2026-11-12 | Test | ALL-QTR | A to E | Quarterly inspection, waterflow alarms and main drains | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2026-11-05 | 2026-02-17 | 3 months |   | No sprinkler valve closed. The pump is tagged out for the drain tests only. |
| S-40 | 2027-01-19 | 2027-03-15 | Fix | A-SPK | A | Replace all K-14.0 sprinklers with K-25.2, six systems, one at a time, each back in service every night | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-01-11 | - | Once | 386000 | 8 weeks on site. |
| S-41 | 2027-02-11 | 2027-02-11 | Test | ALL-QTR | B to E | Quarterly inspection, waterflow alarms and main drains. Include A systems already converted | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-02-04 | 2026-02-17 | 3 months |   |   |
| S-42 | 2027-03-09 | 2027-03-09 | Test | A-INT | A | Internal pipe assessment, with the conversion work | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-03-02 | 2022-06-15 | 5 years | 1900 | Due June 15, 2027. |
| S-43 | 2027-03-17 | 2027-03-17 | Test | Public main | Supply | Hydrant flow test, hydrants 4417 and 4419 | Pruitt Aldersgate (K. Grant, C. George) with C. Tran, Mill Creek | C. Arnold | No | - | 2026-03-18 | 12 months |   |   |
| S-44 | 2027-03-18 | 2027-03-18 | Test | FP-01 | Pump | Annual flow test, results at actual speed and corrected | Tri-Rivers (R. Jimenez), witnessed by Pruitt Aldersgate | C. Arnold | Yes | 2027-03-11 | 2026-03-19 | 12 months |   |   |
| S-45 | 2027-03-18 | 2027-03-18 | Test | BFP-01 | Supply | Double check detector assembly, forward flow and annual test | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-03-11 | 2026-03-19 | 12 months |   |   |
| S-46 | 2027-03-23 | 2027-03-25 | Storage | STORAGE | A to E | Storage audit, every rack run | Pruitt Aldersgate (K. Grant, C. George) with M. Sanders | M. Sanders | No | - | 2026-03-26 | 6 months |   |   |
| S-47 | 2027-03-31 | 2027-03-31 | Re-evaluation | Report | All | Re-evaluation: A as rebuilt (2026 edition) and the supply for all buildings, with a fresh 12-month pressure record. Ask for written acceptance of A | Pruitt Aldersgate (K. Grant, C. George) | L. Abernathy | No | - | 2021-10-28 | 5 years or on change |   | Building A precautions end when Lakeshore accepts. |
| S-48 | 2027-05-13 | 2027-05-13 | Test | ALL-QTR | A to E | Quarterly inspection, waterflow alarms and main drains. Include the annual floor-level check | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-05-06 | 2026-02-17 | 3 months |   |   |
| S-49 | 2027-07-13 | 2027-07-13 | Test | D-DPV-P | D | DPV-1 partial flow trip test and inside of valve | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-07-06 | 2025-09-09 | 12 months |   | Next full flow trip and air leakage test: July 2029. |
| S-50 | 2027-08-12 | 2027-08-12 | Test | ALL-QTR | A to E | Quarterly inspection, waterflow alarms and main drains | Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-08-05 | 2026-02-17 | 3 months |   |   |
| S-51 | 2027-09-14 | 2027-09-14 | Test | FP-01 | Pump | Diesel fuel sample | Tri-Rivers (R. Jimenez) | C. Arnold | No | - | 2025-09-16 | 12 months |   |   |
| S-52 | 2027-09-16 | 2027-09-16 | Storage | STORAGE | A to E | Storage audit before peak | Pruitt Aldersgate (K. Grant, C. George) with M. Sanders | M. Sanders | No | - | 2026-03-26 | 6 months |   |   |
| S-53 | 2027-09-21 | 2027-09-21 | Test | VALVES | All | All control valves, full travel and return, turns counted. Main drain after each | T. Boyd with Tri-Rivers (R. Jimenez) | C. Arnold | Yes | 2027-09-14 | 2025-09-24 | 12 months |   |   |
| S-54 | 2027-09-22 | 2027-09-22 | Test | HYD-1 to 8 | Loop | Yard hydrants, flow and drain | T. Boyd with Tri-Rivers (R. Jimenez) | C. Arnold | No | - | 2025-09-24 | 12 months |   |   |
| S-55 | 2027-10-01 | 2028-01-15 | Storage | FREEZE | All | Peak freeze: no sprinkler shutdowns, no contractors in the racks | M. Sanders | M. Sanders | No | - | - | Once |   |   |
| S-56 | 2027-10-08 | 2027-10-08 | Re-evaluation | Report | All | Compare the lowest hour of summer 2027 at PR-118 with 55.4 psi. Tell Lakeshore if it was lower | Pruitt Aldersgate (K. Grant, C. George) with C. Tran, Mill Creek | L. Abernathy | No | - | 2026-04-10 | After each summer |   |   |
| S-57 | 2027-10-26 | 2027-10-26 | Test | DPV-1 | D | Empty low point drains before cold weather | T. Boyd | C. Arnold | No | - | 2025-12-09 | 12 months |   |   |

… (7 more rows in the original file)

**Sheet: Load dates**

| Task ID | Asset | Building | Task | Start date | Due date | Assigned to | Responsible | Interval | Pump or system out | Notice to Lakeshore by | Last completed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S-01 | PIV-6 | D | Open PIV-6 fully (about 23 more turns), lock it, then run the Building D main drain test. Report the impairment to Lakeshore the same day | 2026-04-30 | 2026-04-30 | T. Boyd with Tri-Rivers (R. Jimenez) | C. Arnold | Once | Y | 2026-04-30 | 2026-04-02 |
| B-01 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-05-01 | 2026-05-01 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-02 | FP-01 | Pump | Confirm the weekly runs of April 20 and 27 were done. Our copy of the records stops at April 16 | 2026-05-01 | 2026-05-01 | C. Arnold | C. Arnold | Once | N |   | 2026-04-13 |
| W-01 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-05-04 | 2026-05-04 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| S-03 | Program | All | Capital meeting. Release \$451,130 | 2026-05-05 | 2026-05-05 | J. Mendoza | L. Abernathy | Once | N |   |   |
| V-01 | PIV-1 to 7 | Yard | Monthly yard valve inspection: target, lock, and wrench test against the open stop | 2026-05-05 | 2026-05-05 | T. Boyd | C. Arnold | 1 month | N |   |   |
| S-04 | B-storage | B | Give the pallet pool 60 days of notice. Stop plastic pallets going to the top level | 2026-05-06 | 2026-05-06 | M. Sanders | M. Sanders | Once | N |   |   |
| S-05 | Program | All | Order engine service, loop flow test, pipe assessments (C, D, E) and Building A sample test | 2026-05-06 | 2026-05-06 | C. Arnold | C. Arnold | Once | N |   |   |
| B-02 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-05-08 | 2026-05-08 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-06 | D-SPK-P | D | Order 62 dry pendent sprinklers (8 weeks to ship) | 2026-05-08 | 2026-05-08 | C. Arnold | C. Arnold | Once | N |   |   |
| S-07 | B-storage | B | Measure the distance from the 3 idle pallet stacks to the racks. Move them if under 8 ft | 2026-05-08 | 2026-05-08 | M. Sanders | M. Sanders | Once | N |   |   |
| S-08 | STORAGE | A, E | Check the vacuum cleaners in A and the returned goods in E for lithium-ion batteries. Separate any found and tell us | 2026-05-08 | 2026-05-08 | M. Sanders | M. Sanders | Once | N |   |   |
| W-02 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-05-11 | 2026-05-11 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| S-09 | ALL-QTR | A to E | Quarterly inspection, waterflow alarms and main drains. Include the annual floor-level check of sprinklers, pipe and hangers | 2026-05-14 | 2026-05-14 | Tri-Rivers (R. Jimenez) | C. Arnold | 3 months | Y | 2026-05-07 | 2026-02-17 |
| B-03 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-05-15 | 2026-05-15 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| W-03 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-05-18 | 2026-05-18 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| S-10 | FP-01 | Pump | Service the engine: set governor and injection timing under load. Three-point flow test, results at actual speed | 2026-05-19 | 2026-05-20 | Tri-Rivers (R. Jimenez) | C. Arnold | Once | Y | 2026-05-12 | 2026-03-19 |
| M-01 | STORAGE | A to E | Monthly storage check: height, pallet type, flues, idle pallets, no batteries in E | 2026-05-20 | 2026-05-20 | M. Sanders | M. Sanders | 1 month | N |   |   |
| B-04 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-05-22 | 2026-05-22 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-11 | B-storage | B | Top level of B empty, no load above 15 ft. 1,540 wood-pallet loads moved to E | 2026-05-22 | 2026-05-22 | M. Sanders | M. Sanders | Once | N |   |   |
| S-12 | PIV-1 to 7 | Yard | Get a price for tamper switches on the seven yard valves, to be paid from the reserve | 2026-05-22 | 2026-05-22 | C. Arnold | C. Arnold | Once | N |   |   |
| S-13 | Program | A, B | Ask the Nashville Fire Department for a pre-plan visit: connections, storage, pump | 2026-05-22 | 2026-05-22 | C. Arnold | C. Arnold | Once | N |   |   |
| W-04 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-05-25 | 2026-05-25 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| B-05 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-05-29 | 2026-05-29 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-14 | Report | All | Addendum 1 to Lakeshore: engine retest, position on C and the supply, B height check. Confirm whether the fire department connection piping has a five-year pressure test on file | 2026-05-29 | 2026-05-29 | Pruitt Aldersgate (K. Grant, C. George) | L. Abernathy | Once | N |   |   |
| W-05 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-06-01 | 2026-06-01 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| V-02 | PIV-1 to 7 | Yard | Monthly yard valve inspection: target, lock, and wrench test against the open stop | 2026-06-02 | 2026-06-02 | T. Boyd | C. Arnold | 1 month | N |   |   |
| S-15 | LOOP | Loop | Private loop flow test, all sections | 2026-06-03 | 2026-06-03 | Tri-Rivers (R. Jimenez) | C. Arnold | 5 years | Y | 2026-05-27 | 2019-05-14 |
| B-06 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-06-05 | 2026-06-05 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-16 | A-SPK | A | Contractor hydraulic calculation for the K-25.2 change sent to Lakeshore. Written acceptance requested by June 11 | 2026-06-05 | 2026-06-05 | Tri-Rivers (R. Jimenez), reviewed by Pruitt Aldersgate | C. Arnold | Once | N |   |   |
| W-06 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-06-08 | 2026-06-08 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| S-17 | C-INT | C | Internal pipe assessment | 2026-06-09 | 2026-06-09 | Tri-Rivers (R. Jimenez) | C. Arnold | 5 years | Y | 2026-06-02 | 2020-08-19 |
| S-18 | E-INT | E | Internal pipe assessment | 2026-06-11 | 2026-06-11 | Tri-Rivers (R. Jimenez) | C. Arnold | 5 years | Y | 2026-06-04 |   |
| B-07 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-06-12 | 2026-06-12 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-19 | A-SPK | A | Last working day to order the K-25.2 sprinklers at the quoted price (14 weeks to ship) | 2026-06-12 | 2026-06-12 | C. Arnold | C. Arnold | Once | N |   |   |
| W-07 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-06-15 | 2026-06-15 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| S-20 | A-SPK | A | Remove 22 sprinklers (1% of 2,134) for laboratory test, replace like for like | 2026-06-16 | 2026-06-17 | Tri-Rivers (R. Jimenez) | C. Arnold | 20 years, then 10 | Y | 2026-06-09 |   |
| M-02 | STORAGE | A to E | Monthly storage check: height, pallet type, flues, idle pallets, no batteries in E | 2026-06-17 | 2026-06-17 | M. Sanders | M. Sanders | 1 month | N |   |   |
| B-08 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-06-19 | 2026-06-19 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| W-08 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-06-22 | 2026-06-22 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| B-09 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-06-26 | 2026-06-26 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-21 | Report | All | Addendum 2 to Lakeshore: loop losses from the new test, all margins updated | 2026-06-26 | 2026-06-26 | Pruitt Aldersgate (K. Grant, C. George) | L. Abernathy | After each loop test | N |   | 2019-05-14 |
| W-09 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-06-29 | 2026-06-29 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| B-10 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-07-03 | 2026-07-03 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| W-10 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-07-06 | 2026-07-06 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| V-03 | PIV-1 to 7 | Yard | Monthly yard valve inspection: target, lock, and wrench test against the open stop | 2026-07-07 | 2026-07-07 | T. Boyd | C. Arnold | 1 month | N |   |   |
| B-11 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-07-10 | 2026-07-10 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-22 | D-SPK-P | D | Replace 62 dry pendent sprinklers through the freezer ceiling | 2026-07-13 | 2026-07-16 | Tri-Rivers (R. Jimenez) | C. Arnold | 10 years (15 in newer editions) | Y | 2026-07-06 |   |
| W-11 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-07-13 | 2026-07-13 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| M-03 | STORAGE | A to E | Monthly storage check: height, pallet type, flues, idle pallets, no batteries in E | 2026-07-15 | 2026-07-15 | M. Sanders | M. Sanders | 1 month | N |   |   |
| B-12 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-07-17 | 2026-07-17 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| S-23 | D-DPV-F | D | DPV-1 full flow trip test | 2026-07-17 | 2026-07-17 | Tri-Rivers (R. Jimenez) | C. Arnold | 3 years | Y | 2026-07-10 | 2021-09-21 |
| S-24 | D-AIR | D | Air leakage test | 2026-07-17 | 2026-07-17 | Tri-Rivers (R. Jimenez) | C. Arnold | 3 years | Y | 2026-07-10 | 2021-09-21 |
| S-25 | D-INT | D | Internal pipe assessment and inside of DPV-1 | 2026-07-17 | 2026-07-17 | Tri-Rivers (R. Jimenez) | C. Arnold | 5 years | Y | 2026-07-10 | 2021-09-21 |
| W-12 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-07-20 | 2026-07-20 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| B-13 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-07-24 | 2026-07-24 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |
| W-13 | FP-01 | Pump | Weekly diesel run, 30 minutes, no flow | 2026-07-27 | 2026-07-27 | T. Boyd, L. Ortega | C. Arnold | 7 days | N |   | 2026-04-13 |
| S-26 | A-SPK | A | Laboratory results for Building A. If any sprinkler fails, tighten the Building A fire watch and tell Lakeshore | 2026-07-29 | 2026-07-29 | C. Arnold with Pruitt Aldersgate | C. Arnold | Once | N |   |   |
| B-14 | B-storage | B | Weekly check of B: height and plastic pallets | 2026-07-31 | 2026-07-31 | M. Sanders | M. Sanders | 7 days until plastic is gone | N |   |   |

… (143 more rows in the original file)

**Sheet: Audit data**

| Building | Aisle | Side | Product | Packaging | Group A plastic, % by weight, product and carton | Class of product (as on wood pallet) | Pallet code | Storage levels | Top of storage, ft | Pallet positions | Positions filled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | A01 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 51 | CUP | W48 | 4 | 21.2 | 240 | 238 |
| A | A01 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 62 | CUP | W48 | 4 | 22 | 240 | 239 |
| A | A02 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 48 | CUP | W48 | 4 | 21.5 | 240 | 238 |
| A | A02 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 33 | CUP | W48 | 4 | 22 | 240 | 228 |
| A | A03 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 29 | CUP | W48 | 4 | 22 | 240 | 234 |
| A | A03 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 63 | CUP | W48 | 4 | 21.5 | 240 | 232 |
| A | A04 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 49 | CUP | W48 | 4 | 22 | 240 | 234 |
| A | A04 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 56 | CUP | W48 | 4 | 21.5 | 240 | 238 |
| A | A05 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 53 | CUP | W48 | 4 | 22 | 240 | 230 |
| A | A05 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 68 | CUP | W48 | 4 | 22 | 240 | 235 |
| A | A06 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 54 | CUP | W48 | 4 | 21.2 | 240 | 231 |
| A | A06 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 41 | CUP | W48 | 4 | 21.2 | 240 | 233 |
| A | A07 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 52 | CUP | W48 | 4 | 21.5 | 240 | 230 |
| A | A07 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 67 | CUP | W48 | 4 | 21.5 | 240 | 237 |
| A | A08 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 59 | CUP | W48 | 4 | 21.2 | 240 | 239 |
| A | A08 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 42 | CUP | W48 | 4 | 21.7 | 240 | 239 |
| A | A09 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 59 | CUP | W48 | 4 | 21.7 | 240 | 232 |
| A | A09 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 67 | CUP | W48 | 4 | 21.2 | 240 | 239 |
| A | A10 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 54 | CUP | W48 | 4 | 21.7 | 240 | 234 |
| A | A10 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 55 | CUP | W48 | 4 | 22 | 240 | 234 |
| A | A11 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 37 | CUP | W48 | 4 | 22 | 240 | 239 |
| A | A11 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 29 | CUP | W48 | 4 | 22 | 240 | 231 |
| A | A12 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 52 | CUP | W48 | 4 | 21.2 | 240 | 240 |
| A | A12 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 59 | CUP | W48 | 4 | 22 | 240 | 229 |
| A | A13 | W | Vacuum cleaners | Corrugated cartons, stretch wrap | 45 | CUP | W48 | 4 | 21.7 | 240 | 230 |
| A | A13 | E | Small kitchen appliances, polypropylene housings | Corrugated cartons, stretch wrap | 34 | CUP | W48 | 4 | 22 | 240 | 239 |
| A | A14 | W | Small kitchen appliances, polypropylene housings | Corrugated cartons, stretch wrap | 70 | CUP | W48 | 4 | 21.7 | 240 | 231 |
| A | A14 | E | Small kitchen appliances, polypropylene housings | Corrugated cartons, stretch wrap | 33 | CUP | W48 | 4 | 22 | 240 | 232 |
| A | A15 | W | Small kitchen appliances, polypropylene housings | Corrugated cartons, stretch wrap | 38 | CUP | W48 | 4 | 21.7 | 240 | 240 |
| A | A15 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 28 | CUP | W48 | 4 | 22 | 240 | 232 |
| A | A16 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 29 | CUP | W48 | 4 | 22 | 240 | 240 |
| A | A16 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 29 | CUP | W48 | 4 | 22 | 240 | 228 |
| A | A17 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 61 | CUP | W48 | 4 | 21.7 | 240 | 233 |
| A | A17 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 70 | CUP | W48 | 4 | 21.2 | 240 | 225 |
| A | A18 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 64 | CUP | W48 | 4 | 21.2 | 240 | 240 |
| A | A18 | E | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 40 | CUP | W48 | 4 | 21.2 | 240 | 238 |
| A | A19 | W | Plastic storage bins, nested, cartoned | Corrugated cartons, stretch wrap | 44 | CUP | W48 | 4 | 22 | 240 | 234 |
| A | A19 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 64 | CUP | W48 | 4 | 22 | 240 | 235 |
| A | A20 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 51 | CUP | W48 | 4 | 21.2 | 240 | 238 |
| A | A20 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 66 | CUP | W48 | 4 | 21.2 | 240 | 229 |
| A | A21 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 31 | CUP | W48 | 4 | 22 | 240 | 230 |
| A | A21 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 39 | CUP | W48 | 4 | 21.7 | 240 | 236 |
| A | A22 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 60 | CUP | W48 | 4 | 21.5 | 240 | 238 |
| A | A22 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 35 | CUP | W48 | 4 | 21.2 | 240 | 232 |
| A | A23 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 72 | CUP | W48 | 4 | 22 | 240 | 237 |
| A | A23 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 56 | CUP | W48 | 4 | 21.7 | 240 | 231 |
| A | A24 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 37 | CUP | W48 | 4 | 21.5 | 240 | 235 |
| A | A24 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 62 | CUP | W48 | 4 | 21.7 | 240 | 237 |
| A | A25 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 65 | CUP | W48 | 4 | 22 | 240 | 239 |
| A | A25 | E | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 71 | CUP | W48 | 4 | 21.2 | 240 | 240 |
| A | A26 | W | Bathroom fittings, ABS, cartoned | Corrugated cartons, stretch wrap | 68 | CUP | W48 | 4 | 22 | 240 | 237 |
| A | A26 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 43 | CUP | W48 | 4 | 21.5 | 240 | 231 |
| A | A27 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 70 | CUP | W48 | 4 | 22 | 240 | 237 |
| A | A27 | E | Toys, cartoned | Corrugated cartons, stretch wrap | 43 | CUP | W48 | 4 | 22 | 240 | 231 |
| A | A28 | W | Toys, cartoned | Corrugated cartons, stretch wrap | 38 | CUP | W48 | 4 | 22 | 240 | 235 |
| A | A28 | E | Vacuum cleaners | Corrugated cartons, stretch wrap | 32 | CUP | W48 | 4 | 21.5 | 240 | 227 |
| B | B01 | W | Copy paper and envelopes | Corrugated cartons, stretch wrap | 3 | III | PX48 | 4 | 19.7 | 240 | 202 |
| B | B01 | E | Hardback and paperback books | Corrugated cartons, stretch wrap | 1 | III | W48 | 4 | 20 | 240 | 236 |
| B | B02 | W | Hardback and paperback books | Corrugated cartons, stretch wrap | 2 | III | W48 | 4 | 19.2 | 240 | 228 |

… (157 more rows in the original file)

… (1 more sheets in the original file: PR-118 data)

## Couchville\_Pike\_Fire\_Protection\_Report\_2026-04-30.docx

[Open the file](output/Couchville_Pike_Fire_Protection_Report_2026-04-30.docx) · Word document, 347 KB

Pruitt Aldersgate Risk Engineering, for Caney Fork Distribution, LLC. April 30, 2026. Lakeshore account 40-11873.

##### For the May 5 capital meeting

**Commit \$451,130 of the \$475,000, and do not buy a new pump.** With one change to the pallets in Building B, this plan brings all five buildings within Lakeshore’s 2026 standards by the end of March 2027. Lakeshore’s limit is December 31, 2027.

| **Building** | **Today**                                                                                                           | **What fixes it**                                                | **When**                                                     | **Capital**                         |
|--------------|---------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|--------------------------------------------------------------|-------------------------------------|
| A            | **Not adequate.** Its sprinklers are too small for the height of the roof                                           | Replace them with a larger type                                  | Order by June 12, 2026. Install January 19 to March 15, 2027 | \$386,000                           |
| B            | **Not adequate.** The plastic pallets that came in October make a hotter fire than the sprinklers were designed for | Empty the top level, then go back to wood pallets                | Top level by May 22. All wood by mid-August                  | None. \$68,000 a year in operations |
| C            | **Short in summer,** when city pressure is low, because the pump engine slows under load                            | Service the pump engine                                          | May 19 to 20, 2026                                           | \$11,800                            |
| D            | **Impaired.** Its water valve is almost closed. Adequate once the valve is open                                     | Open the valve. Replace old freezer sprinklers, do overdue tests | Valve today. Other work July 13 to 17                        | \$38,400                            |
| E            | **Adequate** for what is stored there now                                                                           | No battery storage                                               |                                                              |                                     |
| All          | Overdue tests and inspections                                                                                       | Do them                                                          | June 2026 to March 2027                                      | \$14,930                            |
|              | **Total, leaving \$23,870 in reserve**                                                                              |                                                                  |                                                              | **\$451,130**                       |

**Why not the pump, if it is 28 years old?** The pump itself is sound. It passed in March because the test form corrects the results to full engine speed. The engine did not hold that speed, so in a fire the pump would deliver less than the form shows. An \$11,800 service corrects that. The \$318,000 pump would not fix Building B, and it would put more pressure on the pump room equipment than it is rated for. With the new Building A sprinklers Tri-Rivers proposes, the cost is \$546,000, which is over the budget.

**Decisions needed**

- **May 5:** release the \$451,130. The sprinkler price for Building A expires after June 12.

- **May 6:** accept \$68,000 a year in operating cost for wood pallets in B, about \$94,000 through December 2027.

- **Tool account, June 1: no.** It brings lithium-ion batteries, which Lakeshore’s standards do not cover.

**What stays open.** Building A will not meet the standard until March 2027, after the January 1 renewal. Precautions until then are in section 6. Lakeshore will discuss 2027 rate and deductible terms once it has this report. The reserve is thin, about 5% of the work, and one surprise in Building A or at the valve could use it up.

#### 1. Answers to Lakeshore’s letter of March 27

| **Item**                          | **Answer**                                                                                                                                                                                                                                                                                                                                                                     | **Detail**            |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| 26-01 Position on each building   | **A:** not adequate, 2021 edition with the new ceiling rule. **B:** not adequate, 2026 edition in full, because the pallets changed. **C:** 6.6 psi short today at the lowest city pressure, adequate by 5.9 psi once the engine is serviced, 2021 edition. **D:** impaired today by valve PIV-6, adequate with it open, 2021 edition. **E:** adequate, 2021 edition.          | Section 5             |
| 26-02 Pump test and water supply  | The pump is in good condition: 98% of its rating at full speed. The engine is not: it fell to 1,650 rpm at rated flow, and the pump delivered 83% of its rating. Suction pressure meets ES-12, 2.5 at 23.5 psi. We will retest after service on May 20 and send the result by May 29.                                                                                          | Section 3             |
| 26-03 Building C                  | We disagree with the recommendation. The 500 gpm hose allowance (R-7) is not an \[R\] item, and nothing stored in C has changed since you accepted it in October 2021. Under section 1.3 the allowance stays at 250 gpm. C is short today for a different reason, the engine. We ask you to replace the draft recommendation with one to restore engine speed by May 29, 2026. | Section 5, Building C |
| 26-04 Schedule and past due items | Seven tests are past due today: the loop flow test; sprinkler tests in A and D; the full flow trip and air leakage tests in D; and pipe assessments in C and E. All are dated between June 3 and July 17, 2026.                                                                                                                                                                | Section 8, Appendix B |
| 26-05 Planned changes             | Building B returns to wood pallets by mid-August. Building A gets K-25.2 sprinklers. A tool account with lithium-ion batteries was offered for Building E. We have advised against it, and nothing of the kind should start without your written acceptance.                                                                                                                   | Sections 6 and 7      |

**Impairment to report under ES-20, 4.2 and 4.3.** Valve PIV-6, which feeds Building D, is about 3 turns open out of 26. The records suggest it has been that way since October 14, 2025. We counted the turns on April 2 and did not connect them with the drain tests until we wrote this report. They should have been raised that day.

#### 2. What was done this spring and what it showed

| **Date, 2026**    | **Work**                                           | **What it showed**                                                                                                                                 |
|-------------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| February 24 to 25 | Ceiling heights, risers and placards, A to E       | The high point of the roof in A is 31 ft 10 in. The 2021 evaluation used an average of 29.9 ft. No other building moves to a different ceiling row |
| March 18          | Hydrant flow test with Mill Creek Utility District | 62 psi static, 50 psi residual at 2,014 gpm. City pressure that morning was 15 psi above last summer’s low                                         |
| March 19          | Annual pump test, witnessed                        | The pump is sound. The engine slows under load (section 3)                                                                                         |
| March 24 to 26    | Storage audit, all 216 rack runs                   | 29 of the 40 runs in B are on plastic pallets. Product and layout in A, C, D and E match 2021                                                      |
| April 2           | Yard valves turned and counted                     | Six valves take 26 to 27 turns to close. PIV-6 took 3                                                                                              |
| April 9           | Quarterly reports and asset list                   | Seven tests past due. Several intervals in the maintenance system are too long                                                                     |

Not done this spring: a loop flow test, a trip test at DPV-1, internal pipe work, and sprinkler samples. All are in the schedule.

##### The valve at Building D

PIV-6 was dug up and repacked on October 14, 2025. The work order says it was reopened and locked. Its indicator reads OPEN. Both the turn count and the drain tests say otherwise. From the first drain test after the repair, pressure in D falls about 17 psi further than it did before, and no other building changed.

Figure 1. Pressure drop in the quarterly main drain test, by building

(picture: Line chart. Building D rises from 9 or 10 psi to 26 and 27 psi after October 2025. Buildings A, B, C and E stay between 9 and 12 psi.)

The December report passed D because all the static pressures had recovered from summer. The February report passed it because 33 psi matched the quarter before. Each drain should be compared with its own best result over a year or more.

**What to do today:** notify the monitoring station, open the valve fully and count the turns (about 23 more), lock it, and repeat the main drain test. The residual should be 49 to 53 psi with a static near 60. If it is not, D remains impaired and needs a fire watch until the valve is dug up.

#### 3. The water supply and the pump

##### City pressure

The revised ES-12 asks for the supply at its lowest normal pressure, not on test day. Mill Creek’s recorder, PR-118, read 70.4 psi during both our tests and 55.4 psi in its lowest normal hour, 5 pm on July 30, 2025. We moved both test curves down by the difference, 15.0 psi. We left out three hours of calibration on June 3 and 11 hours of the November 9 main break. Both are documented by the utility.

Figure 2. Lowest hour of each day at PR-118, and what Building C needs

(picture: Line chart of daily low pressure from April 2025 to March 2026. Pressure falls below 62.0 psi from late June to late August 2025 and reaches 55.4 psi on July 30. It never approaches 49.5 psi.)

With the engine as it runs now, C would have been short for 531 hours last year, all between June 30 and August 23. This is why the engine work is set for May.

##### The pump passed, but the engine did not hold speed

| **Test point, March 19, 2026** | **Speed, rpm** | **Net pressure as run, psi** | **Corrected to 1,760 rpm, psi** | **March 2025 as run, psi** |
|--------------------------------|----------------|------------------------------|---------------------------------|----------------------------|
| No flow                        | 1,764          | 81.2                         | 80.8                            | 81.6                       |
| 1,500 gpm (100%)               | 1,650          | 58.2                         | 66.2 at 1,600 gpm               | 68.5 at 1,757 rpm          |
| 2,250 gpm (150%)               | 1,590          | 30.0                         | 36.8 at 2,492 gpm               | 45.8 at 1,749 rpm          |

At rated flow and full speed the pump makes 68.4 psi, 98% of its 70 psi nameplate. Its slow decline, from 69.6 psi in 2021, is normal wear. As it ran, it made 58.2 psi, which is 83%.

The speed held at 1,757 to 1,759 rpm in every test from 2021 to 2025. The injection pump and governor were rebuilt on November 12, 2025, and only the idle and no-load speeds were set. The March test was the first under load since then. The weekly runs are at no flow, so they cannot show the problem. The evidence points to the governor and injection settings, which is what item 2 of the Tri-Rivers proposal covers.

The test form concludes that the supply is adequate for all buildings. That used the corrected curve, the suction on a March morning, and the 1998 to 2019 placards. It does not hold at actual speed and summer pressure, or for what A and B need today.

**After the service,** accept the work only if speed stays at 1,745 rpm or more at all three points, and actual net pressure is at least 66.5 psi at 1,500 gpm and 44 psi at 2,250 gpm. At those minimums C still passes by about 4 psi.

##### Supply against demand

Figure 3. Pressure available and required at the pump discharge, at the lowest normal city pressure

(picture: Chart of two supply curves against demand points. Building A today and Building B today lie above both curves. Building C and Building B at 15 feet lie between the curves. Buildings D and E, A with K-25.2 sprinklers and B on wood pallets lie below both curves.)

A building is adequate when its point lies below the curve. Each calculation is one row in the workbook, and Appendix A works through Building C.

#### 4. What the 2026 standards change here

Three rules decide which edition applies. A building that has not changed keeps the edition it was accepted under (1.3). A building whose commodity, pallets, height or layout has changed is judged to 2026 in full (1.3(a)). Items marked \[R\] apply everywhere and must be corrected by December 31, 2027 (1.3(b)).

| **No.** | **Change**                                                | **\[R\]** | **Effect at Couchville Pike**                                                                                                                  |
|---------|-----------------------------------------------------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------|
| R-1     | Supply at lowest normal city pressure                     | Yes       | Takes 15.0 psi off the spring tests. Decides C until the engine is serviced                                                                    |
| R-2     | Suction above 20 psi at 150% flow                         | Yes       | 23.5 psi. Met by 3.5 psi                                                                                                                       |
| R-3     | Overdue tests reported with dates                         | Yes       | Seven to report (section 8)                                                                                                                    |
| R-4     | 5 working days of notice                                  | Yes       | Notice dates are in Appendix B                                                                                                                 |
| R-5     | Ceiling at the highest point of the roof                  | Yes       | **Moves A to the 35 ft row: 75 psi per sprinkler, not 50.** B (28 ft 8 in.), C (34 ft 6 in.), D (23 ft) and E (33 ft 0 in.) stay in their rows |
| R-6     | Plastic pallets raise the class by one or two             | No        | **Applies to B,** because its pallets changed. Reinforced pallets: two classes, Class III to CUP                                               |
| R-7     | ESFR hose allowance 500 gpm, was 250                      | No        | Does not apply to C or E as they stand. Will apply to A when its sprinklers are replaced                                                       |
| R-8     | Solid shelving up to 20 sq ft                             | Yes       | Met. Wire mesh or no shelves                                                                                                                   |
| R-9     | Transverse flues of 3 in.                                 | Yes       | Met. The tightest is 3 in., in B                                                                                                               |
| R-10    | Idle pallets inside: 6 ft, four stacks, 8 ft from storage | Yes       | E meets it. In B the height and number are fine, but the distance to the racks was not recorded. To be measured by May 8                       |
| R-11    | K-25.2 at a 45 ft ceiling                                 | No        | No effect. Both E and the new sprinklers in A are under 35 ft                                                                                  |

#### 5. Building by building

Margin is pressure available less pressure required at the pump discharge, at the lowest normal city pressure. A minus sign means short.

| **Building and storage now**                                                           | **Edition applied** | **Needs**                           | **Margin today, psi**           | **After engine service, psi** | **End of plan, psi** |
|----------------------------------------------------------------------------------------|---------------------|-------------------------------------|---------------------------------|-------------------------------|----------------------|
| **A.** Cartoned plastics (CUP), wood pallets, 22 ft                                    | 2021 and \[R\]      | 12 K-14.0 at 75 psi, 250 gpm hose   | −39.9                           | −27.3                         | +24.3                |
| **B.** Paper, books, apparel (Class III), 72.5% of positions on plastic pallets, 20 ft | 2026 in full        | 0.80 over 2,000 sq ft, 500 gpm hose | −84.8                           | +5.5 at 15 ft                 | +47.8                |
| **C.** CUP and Class IV, wood pallets, 29 ft                                           | 2021 and \[R\]      | 12 K-16.8 at 52 psi, 250 gpm hose   | −6.6                            | +5.9                          | +5.9                 |
| **D.** Frozen food (Class II), wood pallets, 15 ft                                     | 2021 and \[R\]      | 0.30 over 2,600 sq ft, 500 gpm hose | Impaired. +30.7 with PIV-6 open | +39.9                         | +39.9                |
| **E.** CUP, III and IV, wood pallets, 27 ft                                            | 2021 and \[R\]      | 12 K-25.2 at 20 psi, 250 gpm hose   | +18.4                           | +30.0                         | +30.0                |

##### Building A

Storage has not changed since 2021. The ceiling measurement has. The roof peaks at 31 ft 10 in., the building is open from wall to wall, and the top of the roof now governs. Table 3 asks for 75 psi at each of 12 K-14.0 sprinklers. The supply can give them about 54 psi today and 60 psi after the engine service. No setting of the present pump closes that gap, so the sprinklers have to change.

##### Building B

The pool pallet (PX48) is HDPE with fiberglass rods molded in and has no fire listing. ES-41, 2.3 raises it two classes, so Class III product is protected as CUP. At 20 ft that takes 0.80 gpm per sq ft. The system was designed for 0.45. The wood-pallet aisles do not help, because ES-41, 2.2 protects for the worst commodity in the rack area and far more than 10 loads are on plastic.

On wood pallets, Class III at 20 ft needs exactly the 0.45 the system was built for, and the supply covers it by a wide margin.

##### Building C

Product, pallets, height and layout are the same as in October 2021, all on wood. The highest roof point, 34 ft 6 in., is still within the 35 ft row. The accepted basis therefore stands: 12 sprinklers at 52 psi and 250 gpm for hose.

| **Building C**                         | **Total flow, gpm** | **Required, psi** | **Margin today, psi** | **After engine service, psi** |
|----------------------------------------|---------------------|-------------------|-----------------------|-------------------------------|
| 250 gpm hose, the edition that applies | 1,750               | 87.4              | −6.6                  | +5.9                          |
| 500 gpm hose, Lakeshore’s desk review  | 2,000               | 89.2              | −21.2                 | −6.5                          |

Lakeshore’s arithmetic is right. At 500 gpm the supply does not carry C, even with the engine repaired. But that allowance applies only if C changes. Two things follow. First, plastic pallets, or any other change listed in 1.3(a), must stay out of C. Second, the 5.9 psi margin is real but not large. A city low 3 psi below last summer’s would leave 2.9 psi. If that came together with loop losses 20% higher and a pump 3% weaker, the margin would be gone. The loop test on June 3 settles one of those unknowns. The other two are checked every year.

##### Building D

Class II at 15 ft needs 0.30 over 2,000 sq ft, plus 30% area for a dry system. That matches the placard. The supply carries it easily, provided PIV-6 is open. The 62 dry sprinklers through the freezer ceiling date from 2009, some show frost, and they are past the age limit for testing or replacement. Testing a sample of four would cost \$660, but given their age and the frost a failure is likely enough, and a failure means replacing them all. We recommend replacement now, in one July shutdown with the trip test, air test and pipe assessment.

##### Building E

E is adequate today, and would also pass the 2026 edition with 500 gpm for hose (by 4.0 psi today and 17.9 psi after the service). It has 1,900 open positions, which makes it the place for the loads that must leave the top level of B.

#### 6. What to do, in order

| **Step** | **Work**                                                                             | **When**                      | **Who**                        | **Cost**             |
|----------|--------------------------------------------------------------------------------------|-------------------------------|--------------------------------|----------------------|
| 1        | Open PIV-6, repeat the drain test, report to Lakeshore                               | Today, April 30               | T. Boyd, Tri-Rivers, C. Arnold | \-                   |
| 2        | Give the pallet pool 60 days of notice. Empty the top level of B                     | Notice May 6. Empty by May 22 | M. Sanders                     | Operating            |
| 3        | Service the engine and repeat the three-point flow test                              | May 19 to 20                  | Tri-Rivers                     | \$11,800             |
| 4        | Loop flow test. Pipe assessments in C and E. Test 22 sprinklers from A               | June 3 to 17                  | Tri-Rivers                     | \$13,030             |
| 5        | Order K-25.2 sprinklers for A, after the contractor’s calculation is accepted        | By June 12                    | C. Arnold                      | \$386,000            |
| 6        | D: replace 62 dry sprinklers, full flow trip, air leakage, pipe assessment           | July 13 to 17                 | Tri-Rivers                     | \$38,400             |
| 7        | B all on wood. Audit it, get Lakeshore’s acceptance, refill the top level            | August 18 to September 18     | M. Sanders, Pruitt Aldersgate  | Operating            |
| 8        | A: install K-25.2, one system at a time, back in service each night. Pipe assessment | January 19 to March 15, 2027  | Tri-Rivers                     | \$1,900, plus step 5 |
| 9        | Re-evaluate A and the supply. Ask for Lakeshore’s acceptance                         | March 31, 2027                | Pruitt Aldersgate              | \-                   |
|          | **Total. Reserve \$23,870 of \$475,000**                                             |                               |                                | **\$451,130**        |

We counted every Tri-Rivers item against the \$475,000, including tests that may belong in the operating budget. Not priced: any repair to PIV-6, tamper switches for the yard valves, fire watch labor, moving loads, and our own re-evaluations. If the reserve runs short, the Building A sample test (\$3,630) is the first item to drop, since those sprinklers are being replaced. Lakeshore would need to agree.

##### Building A: the choices

| **Choice**                                    | **Cost**        | **Margin, psi** | **Verdict**                                                                                   |
|-----------------------------------------------|-----------------|-----------------|-----------------------------------------------------------------------------------------------|
| Engine service only                           | \$11,800        | −27.3           | Not enough                                                                                    |
| Engine service and K-16.8 on existing outlets | \$239,800       | −16.5           | Not enough. New sprinklers bring in the 500 gpm hose allowance                                |
| **Engine service and K-25.2**                 | **\$397,800**   | **+24.3**       | **Recommended**                                                                               |
| New pump, sprinklers as they are              | \$318,000       | +5.0            | Passes only with the 250 gpm hose allowance. Pump room 17 psi over its rating. Does not fix B |
| New pump and K-16.8 (Tri-Rivers plan)         | \$546,000       | +10.8           | Over budget. Pump room over its rating. Does not fix B                                        |
| Cut storage to 17 ft                          | 3,360 positions | No change       | Table 3 goes by the ceiling, so the requirement stays at 75 psi                               |

**On the new pump’s pressure.** At no flow it makes 126 psi. Added to the highest suction of the past year, 65.6 psi, that is 191.6 psi against parts rated for 175. Tri-Rivers would hold it down with a relief valve. NFPA 20 does not allow a relief valve to be used for that purpose.

**A faster route worth asking for.** If the sprinklers are ordered by May 8, they arrive by August 14. Four of the six systems could be done before the October 1 freeze. All six would take to about October 9, if Maria can give seven working days. That would put most or all of A behind you before the January 1 renewal. It needs Lakeshore’s early acceptance and a word from Tri-Rivers on price for two visits. We have not counted on it.

##### Building B: the choices

| **Choice**                      | **Cost**                       | **Margin after engine service, psi** | **Verdict**                                                                                             |
|---------------------------------|--------------------------------|--------------------------------------|---------------------------------------------------------------------------------------------------------|
| Stay as it is: plastic, 20 ft   | None                           | −67.8                                | Not acceptable                                                                                          |
| **Wood pallets, 20 ft**         | **\$68,000 a year, operating** | **+47.8**                            | **Recommended. Keeps all four levels**                                                                  |
| Plastic, three levels, 15 ft    | 2,400 positions                | +5.5                                 | Good as a stopgap. As a permanent answer it ties up space in E, or costs about \$259,000 a year outside |
| One level of in-rack sprinklers | \$540,000                      | Not calculated                       | Over budget by itself                                                                                   |
| Swap loads with C               | Labor                          | −6.5 in C                            | No. See section 7                                                                                       |

**The stopgap.** Emptying the top level leaves 1,540 loads without a home. Move wood-pallet loads, of which B has 2,410. E already holds Class III product on wood, so this changes nothing in E and leaves 360 positions open there. The three lower levels then top out at 15 ft, the limit in Table 2, with nothing to spare. Until the engine is serviced, B at 15 ft is 7.9 psi short at summer pressure. Last year city pressure did not fall that far until June 24.

##### Precautions until the work is done

| **Where** | **Precaution**                                                                                                                                  | **Who**                                 | **Until**                                                        |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|------------------------------------------------------------------|
| D         | Fire watch every hour and no hot work                                                                                                           | C. Arnold                               | The drain test passes after PIV-6 is opened                      |
| A         | Fire watch every hour whenever the building is empty. No hot work in the storage area. No new products, no plastic pallets, nothing above 22 ft | C. Arnold (watch), M. Sanders (storage) | Lakeshore accepts the new sprinklers, planned for March 31, 2027 |
| B         | No plastic pallets on the top level from May 6. Fire watch every hour and no hot work                                                           | M. Sanders, C. Arnold                   | Top level is empty and the engine has passed its retest, May 22  |
| B         | Nothing above 15 ft. Weekly check of height and pallets                                                                                         | M. Sanders                              | Lakeshore accepts B on wood, after August 28                     |
| C         | Engine service must not slip past June 12. If it does, or if the retest fails, tell us and Lakeshore the same day                               | C. Arnold                               | Retest passes                                                    |
| All       | While the pump is out for service or testing: fire watch in every building, no hot work, monitoring station told. Pump back in AUTO each night  | C. Arnold                               | Each time                                                        |
| A and B   | Ask the Nashville Fire Department for a pre-plan visit: connections, storage, pump                                                              | C. Arnold                               | Done by May 22                                                   |
| Yard      | Monthly check of every yard valve. Anyone who closes a valve counts the turns back and runs a main drain before leaving                         | T. Boyd                                 | Permanent                                                        |

#### 7. The requests from Operations

##### Tool account, June 1: no

Each kit holds two 18 V, 5.0 Ah lithium-ion packs. At 1,250 kit positions and 150 of spare packs, the account would bring about 12 MWh of battery energy into Building E. ES-41 covers only goods whose fire behavior is represented by its Table 1, and lithium-ion batteries are not. It is also a change of occupancy that needs Lakeshore’s written acceptance first. And the space is needed: after B’s loads move in, E has 360 positions open, not 1,400.

**What Maria can offer instead:** the tools and chargers without batteries, from late September once B is refilled, with Lakeshore’s acceptance. The customer would ship packs from elsewhere. To say yes to batteries, we would need a large-scale fire test that matches the packs, packaging, storage height, ceiling and sprinklers. Any protection it called for is not in this budget.

##### Idea 1, drop A to 17 ft: no

It buys nothing. Table 3 sets the requirement by ceiling height first, and the roof does not move. A would still need 75 psi, and 3,360 positions would be lost.

##### Idea 2, swap B’s plastic-pallet loads with wood-pallet loads from C: no

C’s sprinklers could handle the plastic pallets. But a change of pallet brings C under the 2026 edition in full, with 500 gpm for hose, and C would then be 6.5 psi short even with the engine repaired. B would also take in C’s CUP and Class IV products, and its system is designed for Class III.

#### 8. Tests and inspections: last done, and what is past due

Intervals follow NFPA 25, as ES-20, 3.1 requires. The maintenance system uses several that are too long, shown in bold. Crystal should correct these when she loads the dates.

| **Test**                                                              | **Last done** | **Interval**                                       | **Due**                         | **Planned**                                                        | **By**                 |
|-----------------------------------------------------------------------|---------------|----------------------------------------------------|---------------------------------|--------------------------------------------------------------------|------------------------|
| Private loop, full flow test                                          | May 14, 2019  | **5 years** (was as needed)                        | **PAST DUE** since May 14, 2024 | Jun 3, 2026                                                        | Tri-Rivers             |
| A: ESFR sprinklers, sample test                                       | No record     | **20 years, then 10** (was 50 years)               | **PAST DUE** since Aug 1, 2018  | Jun 16, 2026; all replaced by Mar 15, 2027                         | Tri-Rivers, laboratory |
| C: internal pipe assessment                                           | Aug 19, 2020  | **5 years** (was 120 months)                       | **PAST DUE** since Aug 19, 2025 | Jun 9, 2026                                                        | Tri-Rivers             |
| D: 62 dry pendent sprinklers, test or replace                         | No record     | **10 years (15 in newer editions)** (was 50 years) | **PAST DUE** since Nov 1, 2019  | Replace Jul 13 to 16, 2026                                         | Tri-Rivers             |
| D: DPV-1 full flow trip test                                          | Sep 21, 2021  | **3 years** (was when modified)                    | **PAST DUE** since Sep 21, 2024 | Jul 17, 2026                                                       | Tri-Rivers             |
| D: air leakage test                                                   | Sep 21, 2021  | **3 years** (was when modified)                    | **PAST DUE** since Sep 21, 2024 | Jul 17, 2026                                                       | Tri-Rivers             |
| E: internal pipe assessment                                           | No record     | **5 years** (was not scheduled)                    | **PAST DUE** since Mar 1, 2024  | Jun 11, 2026                                                       | Tri-Rivers             |
| Fire pump, annual flow test                                           | Mar 19, 2026  | 12 months                                          | Mar 19, 2027                    | May 20, 2026 (after service); Mar 18, 2027                         | Tri-Rivers             |
| Diesel engine, weekly no-flow run                                     | Apr 13, 2026  | 7 days                                             | See note                        | Every Monday from May 4, 2026                                      | T. Boyd, L. Ortega     |
| Diesel fuel sample                                                    | Sep 16, 2025  | 12 months                                          | Sep 16, 2026                    | Sep 15, 2026; Sep 14, 2027                                         | Tri-Rivers             |
| Double check detector assembly, annual test                           | Mar 19, 2026  | 12 months                                          | Mar 19, 2027                    | Mar 18, 2027                                                       | Tri-Rivers             |
| Yard hydrants, flow and drain                                         | Sep 24, 2025  | 12 months                                          | Sep 24, 2026                    | Sep 23, 2026; Sep 22, 2027                                         | T. Boyd, Tri-Rivers    |
| Control valves, full travel and return                                | Sep 24, 2025  | 12 months                                          | Sep 24, 2026                    | Sep 22, 2026; Sep 21, 2027                                         | T. Boyd, Tri-Rivers    |
| Yard valves, monthly inspection (locked, not electrically supervised) | No record     | 1 month                                            | See note                        | First Tuesday of each month from May 5, 2026                       | T. Boyd                |
| Pressure gauges, replace                                              | Feb 8, 2023   | 5 years                                            | Feb 8, 2028                     | Jan 18 to Feb 4, 2028                                              | Tri-Rivers             |
| A: internal pipe assessment                                           | Jun 15, 2022  | 5 years                                            | Jun 15, 2027                    | Mar 9, 2027                                                        | Tri-Rivers             |
| B: upright sprinklers, sample test                                    | No record     | 50 years                                           | May 1, 2054                     | Not due in period                                                  | \-                     |
| B: internal pipe assessment                                           | Feb 8, 2023   | 5 years                                            | Feb 8, 2028                     | Jan 18 to Feb 4, 2028                                              | Tri-Rivers             |
| C: ESFR sprinklers, sample test                                       | No record     | **20 years, then 10** (was 50 years)               | Mar 1, 2031                     | Not due in period                                                  | \-                     |
| D: upright sprinklers, roof space, sample test                        | No record     | 50 years                                           | Aug 1, 2048                     | Not due in period                                                  | \-                     |

… (the rest is in the original file)
