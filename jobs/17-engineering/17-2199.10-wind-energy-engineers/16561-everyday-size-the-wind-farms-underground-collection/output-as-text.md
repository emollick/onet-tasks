# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4173-E-CAL-012\_RevA\_CollectionCableSizing.xlsx

[Open the file](output/4173-E-CAL-012_RevA_CollectionCableSizing.xlsx) · Excel workbook, 101 KB

**Sheet: Basis**

| 34.5 kV collection cable sizing calculation |   |   |   |   |   |
|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |
| 1. Result |   |   |   |   |   |
| Limit | Allowed | Worst case | Where | Margin | Check |
| Ampacity, A (tightest segment by %) | 402.137 | 396.35 | C5-1 | 0.0144 | OK |
| Voltage rise, % of nominal | 0.025 | 0.0244 | T01 | 0.0006 | OK |
| System losses, % of nameplate | 0.011 | 0.0109 | System | 0.0001 | OK |
| Conductor fault, kA | 13.6031 | 10.191 | C3-6 | 3.4121 | OK |
| Neutral fault, kA | 11.6253 | 9.6 | 4/0 AWG neutral | 2.0253 | OK |
| Size does not increase outward | 30 segments | 30 | All | n/a | OK |
| Cable at installed length, USD (selection basis) | 2,692,391.19 |   |   |   |   |
| Cable at order quantity, USD | 2768810 |   |   |   |   |
| Full takeoff at budget prices, USD | 2871461 |   |   |   |   |
| Segments changed from the Rev A issue | 0 |   |   |   |   |
| 2. Design inputs |   |   |   |   |   |
| Input | Value | Unit | Source |   |   |
| Turbine rating | 4.5 | MW | Criteria section 1 |   |   |
| Turbines in project | 27 |   | Criteria section 1 |   |   |
| Nominal voltage | 34.5 | kV | Criteria section 1 |   |   |
| Frequency | 60 | Hz | Criteria section 1 |   |   |
| Power factor, ampacity and voltage rise | 0.95 |   | Criteria sections 4 and 5 |   |   |
| Loading limit on derated ampacity | 0.95 |   | Criteria section 4 |   |   |
| Voltage rise limit | 0.025 | of nominal | Criteria section 5, Rev 2 |   |   |
| System loss limit | 0.011 | of nameplate | Criteria section 6, Rev 2 |   |   |
| Trench cover to top of cable | 48 | in. | Criteria section 2; drawing note 4 |   |   |
| Cable slack | 0.02 | of plan | Criteria section 2 |   |   |
| End allowance, substation | 60 | ft | Criteria section 2 |   |   |
| End allowance, turbine | 45 | ft | Criteria section 2 |   |   |
| End allowance, junction cabinet | 30 | ft | Criteria section 2 |   |   |
| Cutting waste | 0.02 |   | Criteria section 10 |   |   |
| Order quantity rounds up to | 1000 | ft | Criteria section 10 |   |   |
| Bus fault, three-phase | 16.5 | kA | D. Gardner email, 5 Nov 2026 (4173-E-CAL-003 Rev 1) |   |   |
| Bus fault X/R, three-phase | 22 |   | D. Gardner email |   |   |
| Bus fault, line-to-ground | 9.6 | kA | D. Gardner email |   |   |
| Total clearing time | 8 | cycles | D. Gardner email |   |   |
| Aluminum initial temperature | 90 | °C | Criteria section 7 |   |   |
| Aluminum final temperature | 250 | °C | Criteria section 7 |   |   |
| Copper neutral initial temperature | 80 | °C | Criteria section 7 |   |   |
| Copper neutral final temperature | 200 | °C | Criteria section 7 |   |   |
| Aluminum constant | 0.0125 |   | ICEA P-32-382; not in the project documents |   |   |
| Aluminum inferred zero-resistance temperature | 228 | °C | ICEA P-32-382; not in the project documents |   |   |
| Copper constant | 0.0297 |   | ICEA P-45-482; not in the project documents |   |   |
| Copper inferred zero-resistance temperature | 234 | °C | ICEA P-45-482; not in the project documents |   |   |
| Nameplate | 121500 | kW | Calculated |   |   |
| Clearing time | 0.1333 | s | Calculated |   |   |
| Source resistance at bus | 0.0548 | ohm | Calculated |   |   |
| Source reactance at bus | 1.2059 | ohm | Calculated |   |   |
| Blue values are inputs. Cable data, derating tables, soil values and prices are on the Data sheet. |   |   |   |   |   |
| 3. Source documents |   |   |   |   |   |
| Document | Revision | Date | Used for |   |   |
| 4173-E-DC-001, Design criteria | Rev 2 | 2 Nov 2026 | Limits, methods, takeoff rules |   |   |
| 4173-C-TBL-004, Route table | Rev C | 4 Nov 2026 | Plan lengths, trench sections, soil units |   |   |
| 4173-E-101, Routing plan | Rev C | 4 Nov 2026 | Topology and branch points. All 30 lengths and 4 bores agree with the table |   |   |
| CWC-WL35-26, Cable data sheet |   | 21 Oct 2026 | R, X, C, ampacity, derating, reel lengths |   |   |
| DB26-0917, Thermal resistivity report |   | 23 Oct 2026 | Section 5 resistivity and earth temperature |   |   |
| D. Gardner email (4173-E-CAL-003 Rev 1) |   | 5 Nov 2026 | Fault levels, clearing time |   |   |
| Collection budget prices |   | 6 Nov 2026 | Unit prices, lead times |   |   |
| 4. Method |   |   |   |   |   |
| Design current: I = n x 4.5 MW / (√3 x 34.5 kV x 0.95), with n the turbines carried by the segment. |   |   |   |   |   |
| Derated ampacity: data sheet base x resistivity factor x √((90 - T)/70) x depth factor x grouping factor, for each route piece. The lowest piece rates the segment. Depth does not apply to bores. |   |   |   |   |   |

… (14 more rows in the original file)

**Sheet: Segment Calc**

| Segment calculation |   |   |   | Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   | Change a size in the yellow column. Everything else in the workbook recalculates. Row order runs from the substation outward; keep it. |   |   |   |   |   |   |   |   |   |   |   |
| Segment |   |   |   | Length and load |   |   |   |   | Size |   |   |   | Ampacity, criteria section 4 |   |   |
| Segment | Feeder | From | To | Turbines carried | Plan length, ft | End allow., ft | Installed, ft per phase | Design current, A | SELECTED SIZE | Size index | Smallest size for ampacity | Set by | Limiting piece | Base ampacity, A | Combined factor |
| C1-1 | F1 | SUB | T12 | 6 | 9395 | 105 | 9688 | 475.62 | 1250 kcmil | 5 | 1250 kcmil | Ampacity: trench grouping | TS-3, soil 2 | 715 | 0.7362 |
| C1-2 | F1 | T12 | T11 | 5 | 2820 | 90 | 2966 | 396.35 | 1000 kcmil | 4 | 1000 kcmil | Ampacity: soil resistivity | TS-1, soil 1 | 655 | 0.819 |
| C1-3 | F1 | T11 | T10 | 4 | 2890 | 90 | 3038 | 317.08 | 500 kcmil | 3 | 500 kcmil | Ampacity: soil resistivity | TS-1, soil 1 | 460 | 0.819 |
| C1-4 | F1 | T10 | T09 | 3 | 3010 | 90 | 3160 | 237.81 | 500 kcmil | 3 | 500 kcmil | Ampacity: soil resistivity | TS-1, soil 1 | 460 | 0.819 |
| C1-5 | F1 | T09 | T08 | 2 | 2960 | 90 | 3109 | 158.54 | 4/0 AWG | 2 | 4/0 AWG | Ampacity: soil resistivity | TS-1, soil 1 | 290 | 0.819 |
| C1-6 | F1 | T08 | T07 | 1 | 2830 | 90 | 2977 | 79.2701 | 1/0 AWG | 1 | 1/0 AWG | Smallest approved size | TS-1, soil 1 | 200 | 0.819 |
| C2-1 | F2 | SUB | JB-2 | 6 | 17105 | 90 | 17537 | 475.62 | 1250 kcmil | 5 | 1250 kcmil | Ampacity: trench grouping | TS-3, soil 2 | 715 | 0.7362 |
| C2-2 | F2 | JB-2 | T04 | 4 | 2110 | 75 | 2227 | 317.08 | 500 kcmil | 3 | 500 kcmil | Ampacity: soil resistivity | TS-1, soil 1 | 460 | 0.819 |
| C2-3 | F2 | T04 | T03 | 3 | 3820 | 90 | 3986 | 237.81 | 500 kcmil | 3 | 500 kcmil | Ampacity: soil resistivity | TS-1, soil 1 | 460 | 0.819 |
| C2-4 | F2 | T03 | T02 | 2 | 3840 | 90 | 4007 | 158.54 | 4/0 AWG | 2 | 4/0 AWG | Ampacity: soil resistivity | TS-1, soil 1 | 290 | 0.819 |
| C2-5 | F2 | T02 | T01 | 1 | 4020 | 90 | 4190 | 79.2701 | 4/0 AWG | 2 | 1/0 AWG | Voltage rise | TS-1, soil 1 | 290 | 0.819 |
| C2-6 | F2 | JB-2 | T05 | 2 | 2020 | 75 | 2135 | 158.54 | 4/0 AWG | 2 | 4/0 AWG | Ampacity: soil resistivity | TS-1, soil 1 | 290 | 0.819 |
| C2-7 | F2 | T05 | T06 | 1 | 4100 | 90 | 4272 | 79.2701 | 1/0 AWG | 1 | 1/0 AWG | Smallest approved size | TS-1, soil 1 | 200 | 0.819 |
| C3-1 | F3 | SUB | JB-3 | 5 | 9065 | 90 | 9336 | 396.35 | 1000 kcmil | 4 | 1000 kcmil | Ampacity: trench grouping | TS-3, soil 2 | 655 | 0.7362 |
| C3-2 | F3 | JB-3 | T13 | 3 | 7480 | 75 | 7705 | 237.81 | 500 kcmil | 3 | 500 kcmil | Ampacity: bore rating | BORE, soil 2 | 355 | 1.0349 |
| C3-3 | F3 | T13 | T14 | 2 | 3480 | 90 | 3640 | 158.54 | 4/0 AWG | 2 | 1/0 AWG | System losses | TS-1, soil 2 | 290 | 0.9202 |
| C3-4 | F3 | T14 | T15 | 1 | 3610 | 90 | 3772 | 79.2701 | 1/0 AWG | 1 | 1/0 AWG | Smallest approved size | TS-1, soil 2 | 200 | 0.9202 |
| C3-5 | F3 | JB-3 | T17 | 2 | 4520 | 75 | 4685 | 158.54 | 4/0 AWG | 2 | 1/0 AWG | System losses | TS-1, soil 2 | 290 | 0.9202 |
| C3-6 | F3 | T17 | T16 | 1 | 3560 | 90 | 3721 | 79.2701 | 1/0 AWG | 1 | 1/0 AWG | Smallest approved size | TS-1, soil 2 | 200 | 0.9202 |
| C4-1 | F4 | SUB | T18 | 5 | 6490 | 105 | 6725 | 396.35 | 1000 kcmil | 4 | 1000 kcmil | Ampacity: bore rating | BORE, soil 2 | 500 | 1.0349 |
| C4-2 | F4 | T18 | T19 | 4 | 3740 | 90 | 3905 | 317.08 | 500 kcmil | 3 | 500 kcmil | Ampacity: earth temperature | TS-1, soil 2 | 460 | 0.9202 |
| C4-3 | F4 | T19 | T20 | 3 | 3780 | 90 | 3946 | 237.81 | 4/0 AWG | 2 | 4/0 AWG | Ampacity: earth temperature | TS-1, soil 2 | 290 | 0.9202 |
| C4-4 | F4 | T20 | T21 | 2 | 6200 | 90 | 6414 | 158.54 | 4/0 AWG | 2 | 1/0 AWG | Voltage rise | TS-1, soil 2 | 290 | 0.9202 |
| C4-5 | F4 | T21 | T22 | 1 | 3680 | 90 | 3844 | 79.2701 | 1/0 AWG | 1 | 1/0 AWG | Smallest approved size | TS-1, soil 2 | 200 | 0.9202 |
| C5-1 | F5 | SUB | JB-5 | 5 | 2535 | 90 | 2676 | 396.35 | 500 kcmil | 3 | 500 kcmil | Ampacity: earth temperature | TS-1, soil 2 | 460 | 0.9202 |
| C5-2 | F5 | JB-5 | T23 | 1 | 2250 | 75 | 2370 | 79.2701 | 4/0 AWG | 2 | 1/0 AWG | Short circuit | TS-1, soil 1 | 290 | 0.819 |
| C5-3 | F5 | JB-5 | T24 | 4 | 3910 | 75 | 4063 | 317.08 | 500 kcmil | 3 | 500 kcmil | Ampacity: earth temperature | TS-1, soil 2 | 460 | 0.9202 |
| C5-4 | F5 | T24 | T25 | 3 | 3490 | 90 | 3650 | 237.81 | 500 kcmil | 3 | 500 kcmil | Ampacity: soil resistivity | TS-1, soil 1 | 460 | 0.819 |
| C5-5 | F5 | T25 | T26 | 2 | 3400 | 90 | 3558 | 158.54 | 4/0 AWG | 2 | 4/0 AWG | Ampacity: soil resistivity | TS-1, soil 1 | 290 | 0.819 |
| C5-6 | F5 | T26 | T27 | 1 | 3350 | 90 | 3507 | 79.2701 | 1/0 AWG | 1 | 1/0 AWG | Smallest approved size | TS-1, soil 1 | 200 | 0.819 |
| System |   |   |   |   | 135460 |   | 140809 |   |   |   |   |   |   |   |   |
|   |   |   |   | "All" covers the limits that apply to one segment. The loss limit applies to the whole system and is in the System row. |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Feeder Summary**

| Feeder summary |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For D. Gardner: charging kvar and full-load bus current are for the reactive study and the feeder relay settings. Final Rev A sizes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feeder | Turbines | MW | Full-load bus current at 0.95 PF, A | Bus current at unity PF, A | Highest voltage rise, % | At turbine | Margin to 2.5%, % pts | Losses at unity PF, kW | Losses, % of feeder MW | Charging, kvar | Charging current, A | Installed cable, single-conductor ft | Segments passing |
| F1 | 6 | 27 | 475.62 | 451.839 | 0.0204 | T07 | 0.0046 | 265.507 | 0.0098 | 836.131 | 13.9925 | 74814 | 6 of 6 |
| F2 | 6 | 27 | 475.62 | 451.839 | 0.0244 | T01 | 0.0006 | 371.952 | 0.0138 | 1239.71 | 20.7463 | 115062 | 7 of 7 |
| F3 | 5 | 22.5 | 396.35 | 376.533 | 0.019 | T15 | 0.006 | 251.088 | 0.0112 | 916.317 | 15.3344 | 98577 | 6 of 6 |
| F4 | 5 | 22.5 | 396.35 | 376.533 | 0.0236 | T22 | 0.0014 | 254.494 | 0.0113 | 680.201 | 11.383 | 74502 | 5 of 5 |
| F5 | 5 | 22.5 | 396.35 | 376.533 | 0.016 | T27 | 0.009 | 179.694 | 0.008 | 508.175 | 8.5042 | 59472 | 6 of 6 |
| System | 27 | 121.5 | 2140.29 | 2033.28 | 0.0244 | T01 | 0.0006 | 1322.74 | 0.0109 | 4180.53 | 69.9603 | 422427 | 30 of 30 |
| System loss check |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Losses at full output, kW |   |   | 1322.74 |   |   |   |   |   |   |   |   |   |   |
| Limit, kW (1.10% of 121.5 MW) |   |   | 1336.5 |   |   |   |   |   |   |   |   |   |   |
| Margin, kW |   |   | 13.7647 |   |   |   |   |   |   |   |   |   |   |
| Check |   |   | OK |   |   |   |   |   |   |   |   |   |   |
| Basis |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus current is rated output at 0.95 power factor and 1.00 pu voltage, criteria section 4. It leaves out cable charging current. No allowance for operation below 1.00 pu is included; add one for relay settings if needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Voltage rise is at rated output, 0.95 power factor exporting vars, bus at 1.00 pu, criteria section 5. Losses are at unity power factor and 1.00 pu, criteria section 6. The loss limit is one limit for the system, not a limit per feeder. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Charging is three-phase kvar at 34.5 kV and 60 Hz, from data sheet capacitance and installed length. Turbine step-up transformers and switchgear are not included. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cable Schedule**

| 34.5 kV COLLECTION SYSTEM CABLE SCHEDULE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project (121.5 MW), Tensas Parish, Louisiana |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Owner: Tensas Flats Wind, LLC     Contractor: Amite River Constructors, Inc., Power &amp; Renewables Division, Baton Rouge, Louisiana     Job 26-4173 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Routing: drawing 4173-E-101 Rev C and route table 4173-C-TBL-004 Rev C     Criteria: 4173-E-DC-001 Rev 2     Cable: data sheet CWC-WL35-26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SEGMENT |   |   |   | CABLE |   | ROUTE, PLAN LENGTH |   |   |   |   | CABLE LENGTH |   | REELS |   | TERMINATIONS |
| Segment | Feeder | From | To | Conductor size | Cables | TS-1, ft | TS-2, ft | TS-3, ft | Bore, ft | Total plan, ft | Installed per phase, ft | Single-conductor total, ft | Reels per phase | Splices per phase | Termination at "From" |
| C1-1 | F1 | SUB | T12 | 1250 kcmil | 3-1/C | 7560 | 0 | 1835 | 0 | 9395 | 9688 | 29064 | 5 | 4 | Outdoor, riser |
| C1-2 | F1 | T12 | T11 | 1000 kcmil | 3-1/C | 2820 | 0 | 0 | 0 | 2820 | 2966 | 8898 | 2 | 1 | T-body, 600 A |
| C1-3 | F1 | T11 | T10 | 500 kcmil | 3-1/C | 2890 | 0 | 0 | 0 | 2890 | 3038 | 9114 | 1 | 0 | T-body, 600 A |
| C1-4 | F1 | T10 | T09 | 500 kcmil | 3-1/C | 3010 | 0 | 0 | 0 | 3010 | 3160 | 9480 | 1 | 0 | T-body, 600 A |
| C1-5 | F1 | T09 | T08 | 4/0 AWG | 3-1/C | 2960 | 0 | 0 | 0 | 2960 | 3109 | 9327 | 1 | 0 | T-body, 600 A |
| C1-6 | F1 | T08 | T07 | 1/0 AWG | 3-1/C | 2830 | 0 | 0 | 0 | 2830 | 2977 | 8931 | 1 | 0 | T-body, 600 A |
| C2-1 | F2 | SUB | JB-2 | 1250 kcmil | 3-1/C | 11500 | 3430 | 1835 | 340 | 17105 | 17537 | 52611 | 9 | 8 | Outdoor, riser |
| C2-2 | F2 | JB-2 | T04 | 500 kcmil | 3-1/C | 2110 | 0 | 0 | 0 | 2110 | 2227 | 6681 | 1 | 0 | T-body, 600 A |
| C2-3 | F2 | T04 | T03 | 500 kcmil | 3-1/C | 3820 | 0 | 0 | 0 | 3820 | 3986 | 11958 | 2 | 1 | T-body, 600 A |
| C2-4 | F2 | T03 | T02 | 4/0 AWG | 3-1/C | 3840 | 0 | 0 | 0 | 3840 | 4007 | 12021 | 1 | 0 | T-body, 600 A |
| C2-5 | F2 | T02 | T01 | 4/0 AWG | 3-1/C | 4020 | 0 | 0 | 0 | 4020 | 4190 | 12570 | 1 | 0 | T-body, 600 A |
| C2-6 | F2 | JB-2 | T05 | 4/0 AWG | 3-1/C | 2020 | 0 | 0 | 0 | 2020 | 2135 | 6405 | 1 | 0 | T-body, 600 A |
| C2-7 | F2 | T05 | T06 | 1/0 AWG | 3-1/C | 4100 | 0 | 0 | 0 | 4100 | 4272 | 12816 | 1 | 0 | T-body, 600 A |
| C3-1 | F3 | SUB | JB-3 | 1000 kcmil | 3-1/C | 3070 | 3430 | 1835 | 730 | 9065 | 9336 | 28008 | 4 | 3 | Outdoor, riser |
| C3-2 | F3 | JB-3 | T13 | 500 kcmil | 3-1/C | 7140 | 0 | 0 | 340 | 7480 | 7705 | 23115 | 3 | 2 | T-body, 600 A |
| C3-3 | F3 | T13 | T14 | 4/0 AWG | 3-1/C | 3480 | 0 | 0 | 0 | 3480 | 3640 | 10920 | 1 | 0 | T-body, 600 A |
| C3-4 | F3 | T14 | T15 | 1/0 AWG | 3-1/C | 3610 | 0 | 0 | 0 | 3610 | 3772 | 11316 | 1 | 0 | T-body, 600 A |
| C3-5 | F3 | JB-3 | T17 | 4/0 AWG | 3-1/C | 4520 | 0 | 0 | 0 | 4520 | 4685 | 14055 | 1 | 0 | T-body, 600 A |
| C3-6 | F3 | T17 | T16 | 1/0 AWG | 3-1/C | 3560 | 0 | 0 | 0 | 3560 | 3721 | 11163 | 1 | 0 | T-body, 600 A |
| C4-1 | F4 | SUB | T18 | 1000 kcmil | 3-1/C | 5620 | 0 | 0 | 870 | 6490 | 6725 | 20175 | 3 | 2 | Outdoor, riser |
| C4-2 | F4 | T18 | T19 | 500 kcmil | 3-1/C | 3740 | 0 | 0 | 0 | 3740 | 3905 | 11715 | 2 | 1 | T-body, 600 A |
| C4-3 | F4 | T19 | T20 | 4/0 AWG | 3-1/C | 3780 | 0 | 0 | 0 | 3780 | 3946 | 11838 | 1 | 0 | T-body, 600 A |
| C4-4 | F4 | T20 | T21 | 4/0 AWG | 3-1/C | 6200 | 0 | 0 | 0 | 6200 | 6414 | 19242 | 2 | 1 | T-body, 600 A |
| C4-5 | F4 | T21 | T22 | 1/0 AWG | 3-1/C | 3680 | 0 | 0 | 0 | 3680 | 3844 | 11532 | 1 | 0 | T-body, 600 A |
| C5-1 | F5 | SUB | JB-5 | 500 kcmil | 3-1/C | 2535 | 0 | 0 | 0 | 2535 | 2676 | 8028 | 1 | 0 | Outdoor, riser |
| C5-2 | F5 | JB-5 | T23 | 4/0 AWG | 3-1/C | 2250 | 0 | 0 | 0 | 2250 | 2370 | 7110 | 1 | 0 | T-body, 600 A |
| C5-3 | F5 | JB-5 | T24 | 500 kcmil | 3-1/C | 3910 | 0 | 0 | 0 | 3910 | 4063 | 12189 | 2 | 1 | T-body, 600 A |
| C5-4 | F5 | T24 | T25 | 500 kcmil | 3-1/C | 3490 | 0 | 0 | 0 | 3490 | 3650 | 10950 | 2 | 1 | T-body, 600 A |
| C5-5 | F5 | T25 | T26 | 4/0 AWG | 3-1/C | 3400 | 0 | 0 | 0 | 3400 | 3558 | 10674 | 1 | 0 | T-body, 600 A |
| C5-6 | F5 | T26 | T27 | 1/0 AWG | 3-1/C | 3350 | 0 | 0 | 0 | 3350 | 3507 | 10521 | 1 | 0 | T-body, 600 A |
| TOTAL |   |   |   |   |   | 120815 | 6860 | 5505 | 2280 | 135460 | 140809 | 422427 |   |   |   |
| INSTALLED CABLE BY SIZE |   |   |   |   |   |   |   | NOTES |   |   |   |   |   |   |   |
| Size |   | Segments |   | Single-conductor, ft |   |   |   | 1.  Cable is 35 kV, 100% insulation level, single-conductor aluminum, TRXLPE, with copper concentric neutral and LLDPE jacket. Each circuit is three cables in trefoil. |   |   |   |   |   |   |   |
| 1/0 AWG |   | 6 |   | 66279 |   |   |   | 2.  TS-1: one circuit in trench. TS-2 and TS-3: two and three circuits at 30 in. centers. All trenches have 48 in. cover to the top of cable. Bores have 15 ft cover and one 10 in. DR 11 HDPE conduit per circuit. |   |   |   |   |   |   |   |
| 4/0 AWG |   | 10 |   | 114162 |   |   |   | 3.  Installed length = plan length x 1.02, plus 60 ft at the substation, 45 ft at each turbine and 30 ft at each junction cabinet. Cutting waste is not included. Common trench length counts once for each feeder in it. |   |   |   |   |   |   |   |
| 500 kcmil |   | 9 |   | 103230 |   |   |   | 4.  Ampacity depends on the backfill. Compact native backfill to at least 90% of standard Proctor in lifts of 12 in. or less, and remove clods over 3 in. (report DB26-0917). |   |   |   |   |   |   |   |
| 1000 kcmil |   | 3 |   | 57081 |   |   |   | 5.  Each segment starts on a fresh reel. Splices are straight splices. No splices in bores. |   |   |   |   |   |   |   |
| 1250 kcmil |   | 2 |   | 81675 |   |   |   | 6.  Design current is at rated output, 0.95 power factor and 1.00 pu voltage. It does not exceed 95% of the derated ampacity. Maximum sidewall pressure is 2,000 lb/ft. |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Takeoff**

| Material takeoff |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |
| Quantities follow the Segment Calc sizes. Budget prices of November 6, 2026. |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Size | UOM | Net quantity | With 2% waste | Order quantity | Unit price, USD | Extended, USD | Lead time, weeks | Takeoff rule |
| CBL-010 | Cable 35kV Al TRXLPE 100% CN 1/C | 1/0 AWG | ft (single conductor) | 66279 | 67604.6 | 68000 | 2.94 | 199920 | 22 | Installed ft x 3 phases, +2%, up to next 1,000 ft |
| CBL-040 | Cable 35kV Al TRXLPE 100% CN 1/C | 4/0 AWG | ft (single conductor) | 114162 | 116445 | 117000 | 3.71 | 434070 | 22 | Installed ft x 3 phases, +2%, up to next 1,000 ft |
| CBL-500 | Cable 35kV Al TRXLPE 100% CN 1/C | 500 kcmil | ft (single conductor) | 103230 | 105295 | 106000 | 5.88 | 623280 | 26 | Installed ft x 3 phases, +2%, up to next 1,000 ft |
| CBL-1000 | Cable 35kV Al TRXLPE 100% CN 1/C | 1000 kcmil | ft (single conductor) | 57081 | 58222.6 | 59000 | 9.46 | 558140 | 30 | Installed ft x 3 phases, +2%, up to next 1,000 ft |
| CBL-1250 | Cable 35kV Al TRXLPE 100% CN 1/C | 1250 kcmil | ft (single conductor) | 81675 | 83308.5 | 84000 | 11.35 | 953400 | 30 | Installed ft x 3 phases, +2%, up to next 1,000 ft |
| Cable |   |   |   | 422427 |   | 434000 |   | 2768810 |   |   |
| SPL-010 | Splice cold shrink 35kV straight direct buried | 1/0 AWG | ea (per phase) | 0 |   | 0 | 148 | 0 | 12 | Run over maximum reel length; 3 per splice point |
| SPL-040 | Splice cold shrink 35kV straight direct buried | 4/0 AWG | ea (per phase) | 3 |   | 3 | 155 | 465 | 12 | Run over maximum reel length; 3 per splice point |
| SPL-500 | Splice cold shrink 35kV straight direct buried | 500 kcmil | ea (per phase) | 18 |   | 18 | 189 | 3402 | 12 | Run over maximum reel length; 3 per splice point |
| SPL-1000 | Splice cold shrink 35kV straight direct buried | 1000 kcmil | ea (per phase) | 18 |   | 18 | 262 | 4716 | 12 | Run over maximum reel length; 3 per splice point |
| SPL-1250 | Splice cold shrink 35kV straight direct buried | 1250 kcmil | ea (per phase) | 36 |   | 36 | 291 | 10476 | 12 | Run over maximum reel length; 3 per splice point |
| Splices |   |   |   |   |   | 75 |   | 19059 |   |   |
| TBD-010 | T-body 600A deadbreak 35kV w/ lug and cable adapter | 1/0 AWG | ea (per phase) | 36 |   | 36 | 236 | 8496 | 16 | 3 per cable end at a turbine or junction cabinet |
| TBD-040 | T-body 600A deadbreak 35kV w/ lug and cable adapter | 4/0 AWG | ea (per phase) | 60 |   | 60 | 236 | 14160 | 16 | 3 per cable end at a turbine or junction cabinet |
| TBD-500 | T-body 600A deadbreak 35kV w/ lug and cable adapter | 500 kcmil | ea (per phase) | 51 |   | 51 | 248 | 12648 | 16 | 3 per cable end at a turbine or junction cabinet |
| TBD-1000 | T-body 600A deadbreak 35kV w/ lug and cable adapter | 1000 kcmil | ea (per phase) | 12 |   | 12 | 287 | 3444 | 16 | 3 per cable end at a turbine or junction cabinet |
| TBD-1250 | T-body 600A deadbreak 35kV w/ lug and cable adapter | 1250 kcmil | ea (per phase) | 6 |   | 6 | 305 | 1830 | 16 | 3 per cable end at a turbine or junction cabinet |
| T-bodies |   |   |   |   |   | 165 |   | 40578 |   |   |
| TRM-500 | Termination outdoor cold shrink 35kV | 500 kcmil | ea (per phase) | 3 |   | 3 | 214 | 642 | 12 | 3 per feeder at the substation riser |
| TRM-1000 | Termination outdoor cold shrink 35kV | 1000 kcmil | ea (per phase) | 6 |   | 6 | 238 | 1428 | 12 | 3 per feeder at the substation riser |
| TRM-1250 | Termination outdoor cold shrink 35kV | 1250 kcmil | ea (per phase) | 6 |   | 6 | 251 | 1506 | 12 | 3 per feeder at the substation riser |
| Outdoor terminations |   |   |   |   |   | 15 |   | 3576 |   |   |
| ARR-30 | Surge arrester elbow 30kV (24.4kV MCOV) 600A interface | all | ea (per phase) | 24 |   | 24 | 412 | 9888 | 16 | 3 at the last turbine of each branch: T01, T06, T07, T15, T16, T22, T23, T27 |
| JBX-4 | Junction cabinet 3-phase 4-position 600A pad-mount w/ ground sleeve | all | ea | 3 |   | 3 | 9850 | 29550 | 24 | 1 at each branch point: JB-2, JB-3, JB-5 |
| Arresters and junction cabinets |   |   |   |   |   |   |   | 39438 |   |   |
| Total at budget prices |   |   |   |   |   |   |   | 2871461 |   |   |
| Quantity checks |   |   |   |   |   |   |   |   |   |   |
| Check |   |   |   | Takeoff |   | Expected | Result |   |   |   |
| Cable: net feet by size = 3 x installed length |   |   |   | 422427 |   | 422427 | OK |   |   |   |
| T-bodies: 3 x (60 cable ends - 5 at substation) |   |   |   | 165 |   | 165 | OK |   |   |   |
| Terminations: 3 x 5 feeders (fails if a riser cable is smaller than 500 kcmil, which has no price) |   |   |   | 15 |   | 15 | OK |   |   |   |
| Cut reels fit inside the order quantity (sizes passing) |   |   |   | 5 |   | 5 | OK |   |   |   |
| Order the cable on reels cut to the lengths on the Reel Plan sheet. Full-length reels would not give every run its own reels. |   |   |   |   |   |   |   |   |   |   |
| Not included: ground conductor, fiber, conduit and warning tape (civil and communications takeoffs); arresters at the substation risers (substation group); freight beyond the price basis, tax and installation. |   |   |   |   |   |   |   |   |   |   |
| Each junction cabinet has one spare position. Insulated caps for it are not in criteria section 10 or the price list and are not included. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Reel Plan**

| Reel plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every segment run starts on a fresh reel and is cut into equal lengths. Order cable on reels cut to these lengths, not on full-length reels. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | From | To | Size | Installed, ft per phase | Max. reel length, ft | Reels per phase | Splices per phase | Laid length per reel, ft | Cut length per reel with 2% waste, ft | Fits reel | Reels, three phases | Cable on reels, ft | Splice positions from "From" end, ft |
| C1-1 | SUB | T12 | 1250 kcmil | 9688 | 2000 | 5 | 4 | 1937.6 | 1977 | OK | 15 | 29655 | 1,938  \|  3,875  \|  5,813  \|  7,750 |
| C1-2 | T12 | T11 | 1000 kcmil | 2966 | 2500 | 2 | 1 | 1483 | 1513 | OK | 6 | 9078 | 1,483 |
| C1-3 | T11 | T10 | 500 kcmil | 3038 | 3500 | 1 | 0 | 3038 | 3099 | OK | 3 | 9297 | none |
| C1-4 | T10 | T09 | 500 kcmil | 3160 | 3500 | 1 | 0 | 3160 | 3224 | OK | 3 | 9672 | none |
| C1-5 | T09 | T08 | 4/0 AWG | 3109 | 5000 | 1 | 0 | 3109 | 3172 | OK | 3 | 9516 | none |
| C1-6 | T08 | T07 | 1/0 AWG | 2977 | 6000 | 1 | 0 | 2977 | 3037 | OK | 3 | 9111 | none |
| C2-1 | SUB | JB-2 | 1250 kcmil | 17537 | 2000 | 9 | 8 | 1948.56 | 1988 | OK | 27 | 53676 | 1,949  \|  3,897  \|  5,846  \|  7,794  \|  9,743  \|  11,691  \|  13,640  \|  15,588 |
| C2-2 | JB-2 | T04 | 500 kcmil | 2227 | 3500 | 1 | 0 | 2227 | 2272 | OK | 3 | 6816 | none |
| C2-3 | T04 | T03 | 500 kcmil | 3986 | 3500 | 2 | 1 | 1993 | 2033 | OK | 6 | 12198 | 1,993 |
| C2-4 | T03 | T02 | 4/0 AWG | 4007 | 5000 | 1 | 0 | 4007 | 4088 | OK | 3 | 12264 | none |
| C2-5 | T02 | T01 | 4/0 AWG | 4190 | 5000 | 1 | 0 | 4190 | 4274 | OK | 3 | 12822 | none |
| C2-6 | JB-2 | T05 | 4/0 AWG | 2135 | 5000 | 1 | 0 | 2135 | 2178 | OK | 3 | 6534 | none |
| C2-7 | T05 | T06 | 1/0 AWG | 4272 | 6000 | 1 | 0 | 4272 | 4358 | OK | 3 | 13074 | none |
| C3-1 | SUB | JB-3 | 1000 kcmil | 9336 | 2500 | 4 | 3 | 2334 | 2381 | OK | 12 | 28572 | 2,334  \|  4,668  \|  7,002 |
| C3-2 | JB-3 | T13 | 500 kcmil | 7705 | 3500 | 3 | 2 | 2568.33 | 2620 | OK | 9 | 23580 | 2,568  \|  5,137 |
| C3-3 | T13 | T14 | 4/0 AWG | 3640 | 5000 | 1 | 0 | 3640 | 3713 | OK | 3 | 11139 | none |
| C3-4 | T14 | T15 | 1/0 AWG | 3772 | 6000 | 1 | 0 | 3772 | 3848 | OK | 3 | 11544 | none |
| C3-5 | JB-3 | T17 | 4/0 AWG | 4685 | 5000 | 1 | 0 | 4685 | 4779 | OK | 3 | 14337 | none |
| C3-6 | T17 | T16 | 1/0 AWG | 3721 | 6000 | 1 | 0 | 3721 | 3796 | OK | 3 | 11388 | none |
| C4-1 | SUB | T18 | 1000 kcmil | 6725 | 2500 | 3 | 2 | 2241.67 | 2287 | OK | 9 | 20583 | 2,242  \|  4,483 |
| C4-2 | T18 | T19 | 500 kcmil | 3905 | 3500 | 2 | 1 | 1952.5 | 1992 | OK | 6 | 11952 | 1,953 |
| C4-3 | T19 | T20 | 4/0 AWG | 3946 | 5000 | 1 | 0 | 3946 | 4025 | OK | 3 | 12075 | none |
| C4-4 | T20 | T21 | 4/0 AWG | 6414 | 5000 | 2 | 1 | 3207 | 3272 | OK | 6 | 19632 | 3,207 |
| C4-5 | T21 | T22 | 1/0 AWG | 3844 | 6000 | 1 | 0 | 3844 | 3921 | OK | 3 | 11763 | none |
| C5-1 | SUB | JB-5 | 500 kcmil | 2676 | 3500 | 1 | 0 | 2676 | 2730 | OK | 3 | 8190 | none |
| C5-2 | JB-5 | T23 | 4/0 AWG | 2370 | 5000 | 1 | 0 | 2370 | 2418 | OK | 3 | 7254 | none |
| C5-3 | JB-5 | T24 | 500 kcmil | 4063 | 3500 | 2 | 1 | 2031.5 | 2073 | OK | 6 | 12438 | 2,032 |
| C5-4 | T24 | T25 | 500 kcmil | 3650 | 3500 | 2 | 1 | 1825 | 1862 | OK | 6 | 11172 | 1,825 |
| C5-5 | T25 | T26 | 4/0 AWG | 3558 | 5000 | 1 | 0 | 3558 | 3630 | OK | 3 | 10890 | none |
| C5-6 | T26 | T27 | 1/0 AWG | 3507 | 6000 | 1 | 0 | 3507 | 3578 | OK | 3 | 10734 | none |
| Reels to reserve by size |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Size |   | Reels | Shortest, ft | Longest, ft | Cable on reels, ft | Order quantity, ft | Spare in order, ft | Order as full reels | Enough full reels? |   |   |   |   |
| 1/0 AWG |   | 18 | 3037 | 4358 | 67614 | 68000 | 386 | 11.3333 | No |   |   |   |   |
| 4/0 AWG |   | 33 | 2178 | 4779 | 116463 | 117000 | 537 | 23.4 | No |   |   |   |   |
| 500 kcmil |   | 45 | 1862 | 3224 | 105315 | 106000 | 685 | 30.2857 | No |   |   |   |   |
| 1000 kcmil |   | 27 | 1513 | 2381 | 58233 | 59000 | 767 | 23.6 | No |   |   |   |   |
| 1250 kcmil |   | 42 | 1977 | 1988 | 83331 | 84000 | 669 | 42 | Yes |   |   |   |   |
| "Order as full reels" is the order quantity divided by the maximum reel length. Where it is less than the reel count, cable shipped on full reels would not give each run its own reels. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Splices clear of bores |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Bore, ft | Crossing |   | Bore start, ft | Bore end, ft | Laid length per reel, ft | Splices before start | Splices before end | Nearest splice to bore, ft | Check |   |   |   |
| C2-1 | 340 | LA 575 |   | 14987.7 | 15334.5 | 1948.56 | 7 | 7 | 253.944 | OK |   |   |   |
| C3-1 | 730 | Tullos Slough |   | 7480.5 | 8225.1 | 2334 | 3 | 3 | 478.5 | OK |   |   |   |
| C3-2 | 340 | LA 575 |   | 4722 | 5068.8 | 2568.33 | 1 | 1 | 67.8667 | OK |   |   |   |
| C4-1 | 870 | Tullos Slough |   | 2752.8 | 3640.2 | 2241.67 | 1 | 1 | 511.133 | OK |   |   |   |
| Positions are installed feet from the "From" end, with the 2% slack spread evenly along the run. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Size Selection**

| Size selection |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part A is live. It drops each segment one size and shows which limit stops it. Parts B and C record the search that found the issued sizes; they do not update. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment |   |   |   | 95% of derated ampacity by size, A |   |   |   |   | Size index (1 = 1/0 AWG, 5 = 1250 kcmil) |   |   |   | Same system with this one segment dropped one size |   |   |
| Segment | Feeder | Turbines carried | Design current, A | 1/0 AWG | 4/0 AWG | 500 kcmil | 1000 kcmil | 1250 kcmil | Smallest for ampacity | Smallest for fault | Selected | Steps above ampacity | Next size down | Ampacity margin, A | Conductor fault margin, kA |
| C1-1 | F1 | 6 | 475.62 | 139.874 | 202.817 | 321.71 | 458.087 | 500.049 | 5 | 2 | 5 | 0 | 1000 kcmil | -17.5334 | 112.317 |
| C1-2 | F1 | 5 | 396.35 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 4 | 1 | 4 | 0 | 500 kcmil | -38.448 | 51.7998 |
| C1-3 | F1 | 4 | 317.08 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 3 | 1 | 3 | 0 | 4/0 AWG | -91.4462 | 15.5671 |
| C1-4 | F1 | 3 | 237.81 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 3 | 1 | 3 | 0 | 4/0 AWG | -12.1762 | 16.5552 |
| C1-5 | F1 | 2 | 158.54 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 2 | 1 | 2 | 0 | 1/0 AWG | -2.9304 | 3.7979 |
| C1-6 | F1 | 1 | 79.2701 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 1 | 1 | 1 | 0 | none |   |   |
| C2-1 | F2 | 6 | 475.62 | 139.874 | 202.817 | 321.71 | 458.087 | 500.049 | 5 | 2 | 5 | 0 | 1000 kcmil | -17.5334 | 112.317 |
| C2-2 | F2 | 4 | 317.08 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 3 | 1 | 3 | 0 | 4/0 AWG | -91.4462 | 16.7409 |
| C2-3 | F2 | 3 | 237.81 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 3 | 1 | 3 | 0 | 4/0 AWG | -12.1762 | 17.353 |
| C2-4 | F2 | 2 | 158.54 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 2 | 1 | 2 | 0 | 1/0 AWG | -2.9304 | 4.6622 |
| C2-5 | F2 | 1 | 79.2701 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 1 | 1 | 2 | 1 | 1/0 AWG | 76.3396 | 5.8767 |
| C2-6 | F2 | 2 | 158.54 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 2 | 1 | 2 | 0 | 1/0 AWG | -2.9304 | 3.0863 |
| C2-7 | F2 | 1 | 79.2701 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 1 | 1 | 1 | 0 | none |   |   |
| C3-1 | F3 | 5 | 396.35 | 139.874 | 202.817 | 321.71 | 458.087 | 500.049 | 4 | 2 | 4 | 0 | 500 kcmil | -74.6404 | 47.9085 |
| C3-2 | F3 | 3 | 237.81 | 152.388 | 221.208 | 349.017 | 491.573 | 535.815 | 3 | 1 | 3 | 0 | 4/0 AWG | -16.6022 | 14.6889 |
| C3-3 | F3 | 2 | 158.54 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 1 | 1 | 2 | 1 | 1/0 AWG | 16.3022 | 3.6063 |
| C3-4 | F3 | 1 | 79.2701 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 1 | 1 | 1 | 0 | none |   |   |
| C3-5 | F3 | 2 | 158.54 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 1 | 1 | 2 | 1 | 1/0 AWG | 16.3022 | 1.0343 |
| C3-6 | F3 | 1 | 79.2701 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 1 | 1 | 1 | 0 | none |   |   |
| C4-1 | F4 | 5 | 396.35 | 152.388 | 221.208 | 349.017 | 491.573 | 535.815 | 4 | 2 | 4 | 0 | 500 kcmil | -47.3332 | 47.9085 |
| C4-2 | F4 | 4 | 317.08 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 3 | 1 | 3 | 0 | 4/0 AWG | -63.5589 | 13.7665 |
| C4-3 | F4 | 3 | 237.81 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 2 | 1 | 2 | 0 | 1/0 AWG | -62.9678 | 1.7017 |
| C4-4 | F4 | 2 | 158.54 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 1 | 1 | 2 | 1 | 1/0 AWG | 16.3022 | 3.6311 |
| C4-5 | F4 | 1 | 79.2701 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 1 | 1 | 1 | 0 | none |   |   |
| C5-1 | F5 | 5 | 396.35 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 3 | 2 | 3 | 0 | 4/0 AWG | -142.829 | 10.7577 |
| C5-2 | F5 | 1 | 79.2701 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 1 | 2 | 2 | 1 | 1/0 AWG | 76.3396 | -1.3777 |
| C5-3 | F5 | 4 | 317.08 | 174.842 | 253.521 | 402.137 | 572.609 | 625.061 | 3 | 2 | 3 | 0 | 4/0 AWG | -63.5589 | 12.2769 |
| C5-4 | F5 | 3 | 237.81 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 3 | 1 | 3 | 0 | 4/0 AWG | -12.1762 | 14.2662 |
| C5-5 | F5 | 2 | 158.54 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 2 | 1 | 2 | 0 | 1/0 AWG | -2.9304 | 2.0815 |
| C5-6 | F5 | 1 | 79.2701 | 155.61 | 225.634 | 357.902 | 509.622 | 556.305 | 1 | 1 | 1 | 0 | none |   |   |
| Shaded rows are above the ampacity size. Red ampacities are below the design current. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. What each limit adds (record of the search, Rev A sizes) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits applied |   |   |   | Segments raised at this step |   |   |   | Cable cost, USD |   | Step, USD |   | System loss, kW |   | Highest rise, % |   |
| Ampacity and taper |   |   |   | Starting set |   |   |   | 2,643,190.50 |   | 0 |   | 1442.67 |   | 0.0289 |   |
| plus short circuit |   |   |   | C5-2 (1/0 to 4/0) |   |   |   | 2,648,665.20 |   | 5474.7 |   | 1438.33 |   | 0.0289 |   |
| plus voltage rise |   |   |   | C2-5 (1/0 to 4/0), C4-4 (1/0 to 4/0) |   |   |   | 2,673,160.44 |   | 24495.2 |   | 1383.7 |   | 0.0244 |   |
| plus system losses (issued set) |   |   |   | C3-3 (1/0 to 4/0), C3-5 (1/0 to 4/0) |   |   |   | 2,692,391.19 |   | 19230.8 |   | 1322.74 |   | 0.0244 |   |
| C. Cheapest passing sets (record of the search) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each feeder was enumerated over every size combination that meets ampacity, taper, fault and voltage rise; the feeder results were combined against the single loss limit. A separate integer program gave the same set. The issued set is also the cheapest after 2% waste and rounding to 1,000 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank |   | Change from the issued set |   |   |   |   |   |   |   | Cable cost, USD |   | Order cost, USD |   | System loss, kW |   |
| 1 |   | Issued set |   |   |   |   |   |   |   | 2,692,391.19 |   | 2768810 |   | 1322.74 |   |
| 2 |   | C1-6 1/0 to 4/0 |   |   |   |   |   |   |   | 2,699,268.06 |   | 2775740 |   | 1317.29 |   |
| 3 |   | C5-6 1/0 to 4/0 |   |   |   |   |   |   |   | 2,700,492.36 |   | 2777280 |   | 1316.32 |   |
| 4 |   | C3-3 4/0 to 1/0, C3-6 1/0 to 4/0, C5-6 1/0 to 4/0 |   |   |   |   |   |   |   | 2,700,679.47 |   | 2777280 |   | 1336.16 |   |
| 5 |   | C1-6 1/0 to 4/0, C2-7 1/0 to 4/0, C3-3 4/0 to 1/0 |   |   |   |   |   |   |   | 2,700,727.98 |   | 2777280 |   | 1336.12 |   |
| 6 |   | C3-3 4/0 to 1/0, C4-5 1/0 to 4/0, C5-6 1/0 to 4/0 |   |   |   |   |   |   |   | 2,700,963.60 |   | 2777280 |   | 1335.93 |   |
| Cable cost is installed feet at budget price. Order cost is the rounded takeoff quantity at budget price. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Trench Derating**

| Ampacity derating by route piece |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factors multiply. The piece with the lowest derated ampacity at the selected size rates the whole segment. Route data from 4173-C-TBL-004 Rev C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Piece | Trench section | Soil unit | Plan length, ft | Circuits in trench | Rho, °C-cm/W | Earth temp., °C | Rho factor | Earth temp. factor | Depth factor | Grouping factor | Combined factor | Derated A, 1/0 AWG | Derated A, 4/0 AWG | Derated A, 500 kcmil |
| C1-1 | 1 | TS-3 | 2 | 1835 | 3 | 90 | 27 | 1 | 0.9487 | 0.97 | 0.8 | 0.7362 | 147.236 | 213.492 | 338.642 |
| C1-1 | 2 | TS-1 | 2 | 1520 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C1-1 | 3 | TS-1 | 1 | 6040 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C1-2 | 1 | TS-1 | 1 | 2820 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C1-3 | 1 | TS-1 | 1 | 2890 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C1-4 | 1 | TS-1 | 1 | 3010 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C1-5 | 1 | TS-1 | 1 | 2960 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C1-6 | 1 | TS-1 | 1 | 2830 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-1 | 1 | TS-3 | 2 | 1835 | 3 | 90 | 27 | 1 | 0.9487 | 0.97 | 0.8 | 0.7362 | 147.236 | 213.492 | 338.642 |
| C2-1 | 2 | TS-2 | 2 | 3430 | 2 | 90 | 27 | 1 | 0.9487 | 0.97 | 0.88 | 0.8098 | 161.959 | 234.841 | 372.506 |
| C2-1 | 3 | TS-1 | 2 | 4560 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C2-1 | 4 | TS-1 | 1 | 4810 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-1 | 5 | BORE | 1 | 340 | 1 | 75 | 22 | 1.05 | 0.9856 | 1 | 1 | 1.0349 | 160.408 | 232.851 | 367.386 |
| C2-1 | 6 | TS-1 | 1 | 2130 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-2 | 1 | TS-1 | 1 | 2110 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-3 | 1 | TS-1 | 1 | 3820 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-4 | 1 | TS-1 | 1 | 3840 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-5 | 1 | TS-1 | 1 | 4020 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-6 | 1 | TS-1 | 1 | 2020 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-7 | 1 | TS-1 | 1 | 2110 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C2-7 | 2 | TS-1 | 2 | 1990 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-1 | 1 | TS-3 | 2 | 1835 | 3 | 90 | 27 | 1 | 0.9487 | 0.97 | 0.8 | 0.7362 | 147.236 | 213.492 | 338.642 |
| C3-1 | 2 | TS-2 | 2 | 3430 | 2 | 90 | 27 | 1 | 0.9487 | 0.97 | 0.88 | 0.8098 | 161.959 | 234.841 | 372.506 |
| C3-1 | 3 | TS-1 | 2 | 2010 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-1 | 4 | BORE | 2 | 730 | 1 | 75 | 22 | 1.05 | 0.9856 | 1 | 1 | 1.0349 | 160.408 | 232.851 | 367.386 |
| C3-1 | 5 | TS-1 | 2 | 1060 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-2 | 1 | TS-1 | 2 | 4600 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-2 | 2 | BORE | 2 | 340 | 1 | 75 | 22 | 1.05 | 0.9856 | 1 | 1 | 1.0349 | 160.408 | 232.851 | 367.386 |
| C3-2 | 3 | TS-1 | 2 | 2540 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-3 | 1 | TS-1 | 2 | 3480 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-4 | 1 | TS-1 | 2 | 3610 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-5 | 1 | TS-1 | 2 | 4520 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C3-6 | 1 | TS-1 | 2 | 3560 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C4-1 | 1 | TS-1 | 2 | 2640 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C4-1 | 2 | BORE | 2 | 870 | 1 | 75 | 22 | 1.05 | 0.9856 | 1 | 1 | 1.0349 | 160.408 | 232.851 | 367.386 |
| C4-1 | 3 | TS-1 | 2 | 2980 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C4-2 | 1 | TS-1 | 2 | 3740 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C4-3 | 1 | TS-1 | 2 | 3780 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C4-4 | 1 | TS-1 | 2 | 6200 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C4-5 | 1 | TS-1 | 2 | 3680 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C5-1 | 1 | TS-1 | 2 | 2535 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C5-2 | 1 | TS-1 | 2 | 970 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C5-2 | 2 | TS-1 | 1 | 1280 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C5-3 | 1 | TS-1 | 2 | 3910 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C5-4 | 1 | TS-1 | 2 | 910 | 1 | 90 | 27 | 1 | 0.9487 | 0.97 | 1 | 0.9202 | 184.045 | 266.865 | 423.303 |
| C5-4 | 2 | TS-1 | 1 | 2580 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C5-5 | 1 | TS-1 | 1 | 3400 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| C5-6 | 1 | TS-1 | 1 | 3350 | 1 | 120 | 27 | 0.89 | 0.9487 | 0.97 | 1 | 0.819 | 163.8 | 237.51 | 376.739 |
| Total |   |   |   | 135460 | Route table total: 135,460 ft. Shaded rows limit their segment. |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Data**

| Source data as issued |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas Flats Wind Project, Tensas Parish, Louisiana  \|  Job 26-4173  \|  4173-E-CAL-012 Rev A  \|  12 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Cable data sheet CWC-WL35-26, Tables 1 to 3, and short-time ratings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Index | Size | Conductor area, kcmil | Cu neutral area, kcmil | Overall diameter, in. | Weight, lb/1000 ft | Max. pulling tension, lb | Min. bending radius, in. | Max. reel length, ft | R at 90 °C, ohm/1000 ft | X, ohm/1000 ft | C to neutral, µF/1000 ft | Base ampacity, direct buried, A | Base ampacity, bore, A | Conductor withstand, kA | Neutral withstand, kA |
| 1 | 1/0 AWG | 105.6 | 65.7 | 1.41 | 790 | 845 | 17 | 6000 | 0.2167 | 0.053 | 0.0404 | 200 | 155 | 13.6031 | 11.6253 |
| 2 | 4/0 AWG | 211.6 | 65.7 | 1.56 | 980 | 1693 | 19 | 5000 | 0.1091 | 0.0474 | 0.0499 | 290 | 225 | 27.2577 | 11.6253 |
| 3 | 500 kcmil | 500 | 104.5 | 1.87 | 1530 | 4000 | 23 | 3500 | 0.0485 | 0.0414 | 0.0669 | 460 | 355 | 64.4085 | 18.4908 |
| 4 | 1000 kcmil | 1000 | 104.5 | 2.23 | 2240 | 8000 | 27 | 2500 | 0.0263 | 0.0375 | 0.0866 | 655 | 500 | 128.817 | 18.4908 |
| 5 | 1250 kcmil | 1250 | 130.6 | 2.37 | 2640 | 10000 | 29 | 2000 | 0.0227 | 0.0361 | 0.0946 | 715 | 545 | 161.021 | 23.1091 |
| R and X are 60 Hz positive sequence, trefoil, neutrals grounded at both ends. R includes the circulating current loss in the neutral. Base ampacity is at 90 °C-cm/W, 20 °C earth, 36 in. cover (buried) or 15 ft cover (bore). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Derating tables, CWC-WL35-26 Tables 4 to 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Resistivity, °C-cm/W | Direct buried | Bore |   |   | Cover, in. | Factor |   |   | Circuits | Factor |   |   |   |   |
| Table 4 | 60 | 1.16 | 1.1 |   | Table 5 | 36 | 1 |   | Table 6 | 1 | 1 |   |   |   |   |
| Table 4 | 75 | 1.07 | 1.05 |   | Table 5 | 42 | 0.98 |   | Table 6 | 2 | 0.88 |   |   |   |   |
| Table 4 | 90 | 1 | 1 |   | Table 5 | 48 | 0.97 |   | Table 6 | 3 | 0.8 |   |   |   |   |
| Table 4 | 105 | 0.94 | 0.96 |   | Table 5 | 60 | 0.95 |   |   |   |   |   |   |   |   |
| Table 4 | 120 | 0.89 | 0.92 |   |   |   |   |   |   |   |   |   |   |   |   |
| Table 4 | 150 | 0.81 | 0.86 |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Geotechnical report DB26-0917, Section 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Installation | Soil unit | Rho, °C-cm/W | Earth temp., °C |   |   |   |   |   |   |   |   |   |   |   |
| Sec. 5 | Trench | 1 | 120 | 27 |   |   |   |   |   |   |   |   |   |   |   |
| Sec. 5 | Trench | 2 | 90 | 27 |   |   |   |   |   |   |   |   |   |   |   |
| Sec. 5 | Bore | 1 and 2 | 75 | 22 |   |   |   |   |   |   |   |   |   |   |   |
| D. Budget prices, November 6, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Size | Description |   |   |   | UOM | Unit price, USD | Lead time, weeks | Note |   |   |   |   |   |   |
| CBL-010 | 1/0 AWG | Cable 35kV Al TRXLPE 100% CN 1/C |   |   |   | ft (single conductor) | 2.94 | 22 | FOB jobsite; reels returnable |   |   |   |   |   |   |
| CBL-040 | 4/0 AWG | Cable 35kV Al TRXLPE 100% CN 1/C |   |   |   | ft (single conductor) | 3.71 | 22 | FOB jobsite; reels returnable |   |   |   |   |   |   |
| CBL-500 | 500 kcmil | Cable 35kV Al TRXLPE 100% CN 1/C |   |   |   | ft (single conductor) | 5.88 | 26 | FOB jobsite; reels returnable |   |   |   |   |   |   |
| CBL-1000 | 1000 kcmil | Cable 35kV Al TRXLPE 100% CN 1/C |   |   |   | ft (single conductor) | 9.46 | 30 | FOB jobsite; reels returnable |   |   |   |   |   |   |
| CBL-1250 | 1250 kcmil | Cable 35kV Al TRXLPE 100% CN 1/C |   |   |   | ft (single conductor) | 11.35 | 30 | FOB jobsite; reels returnable |   |   |   |   |   |   |
| SPL-010 | 1/0 AWG | Splice cold shrink 35kV straight direct buried |   |   |   | ea (per phase) | 148 | 12 |   |   |   |   |   |   |   |
| SPL-040 | 4/0 AWG | Splice cold shrink 35kV straight direct buried |   |   |   | ea (per phase) | 155 | 12 |   |   |   |   |   |   |   |
| SPL-500 | 500 kcmil | Splice cold shrink 35kV straight direct buried |   |   |   | ea (per phase) | 189 | 12 |   |   |   |   |   |   |   |
| SPL-1000 | 1000 kcmil | Splice cold shrink 35kV straight direct buried |   |   |   | ea (per phase) | 262 | 12 |   |   |   |   |   |   |   |
| SPL-1250 | 1250 kcmil | Splice cold shrink 35kV straight direct buried |   |   |   | ea (per phase) | 291 | 12 |   |   |   |   |   |   |   |
| TBD-010 | 1/0 AWG | T-body 600A deadbreak 35kV w/ lug and cable adapter |   |   |   | ea (per phase) | 236 | 16 |   |   |   |   |   |   |   |
| TBD-040 | 4/0 AWG | T-body 600A deadbreak 35kV w/ lug and cable adapter |   |   |   | ea (per phase) | 236 | 16 |   |   |   |   |   |   |   |
| TBD-500 | 500 kcmil | T-body 600A deadbreak 35kV w/ lug and cable adapter |   |   |   | ea (per phase) | 248 | 16 |   |   |   |   |   |   |   |
| TBD-1000 | 1000 kcmil | T-body 600A deadbreak 35kV w/ lug and cable adapter |   |   |   | ea (per phase) | 287 | 16 |   |   |   |   |   |   |   |
| TBD-1250 | 1250 kcmil | T-body 600A deadbreak 35kV w/ lug and cable adapter |   |   |   | ea (per phase) | 305 | 16 |   |   |   |   |   |   |   |
| TRM-500 | 500 kcmil | Termination outdoor cold shrink 35kV |   |   |   | ea (per phase) | 214 | 12 | at substation riser |   |   |   |   |   |   |
| TRM-1000 | 1000 kcmil | Termination outdoor cold shrink 35kV |   |   |   | ea (per phase) | 238 | 12 | at substation riser |   |   |   |   |   |   |
| TRM-1250 | 1250 kcmil | Termination outdoor cold shrink 35kV |   |   |   | ea (per phase) | 251 | 12 | at substation riser |   |   |   |   |   |   |
| ARR-30 | all | Surge arrester elbow 30kV (24.4kV MCOV) 600A interface |   |   |   | ea (per phase) | 412 | 16 |   |   |   |   |   |   |   |
| JBX-4 | all | Junction cabinet 3-phase 4-position 600A pad-mount w/ ground sleeve |   |   |   | ea | 9850 | 24 | one position spare |   |   |   |   |   |   |
