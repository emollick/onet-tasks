# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## C-501\_Calculations.xlsx

[Open the file](output/C-501_Calculations.xlsx) · Excel workbook, 66 KB

**Sheet: Summary**

| Permeable pavement design summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |
| Every number on this tab is linked. Blue = input, black = formula. Change adopted dimensions on the Inputs tab (yellow block) and every check updates. |   |   |   |   |   |
| Design | Area A, north lot | Area B, south lot | Area C, shuttle drive | Unit | Comment |
| PICP area | 38400 | 32400 | 9000 | sf |   |
| Design ESAL, 20 yr | 4038.68 | 11692.7 | 277888 | ESAL |   |
| Subgrade MR | 9975.38 | 6498.46 | 7338.94 | psi |   |
| SN required / provided | 1.08 / 2.44 | 1.61 / 2.32 | 2.83 / 2.86 |   |   |
| Pavers, ASTM C936 | 3.125 | 3.125 | 3.125 | in. |   |
| Bedding, No. 8 | 2 | 2 | 2 | in. |   |
| Base, No. 57 | 4 | 4 | 4 | in. |   |
| Subbase thickness | 9 | 7 | 16 | in. | A and B set by storage, C by structure |
| Subbase stone | RCA No. 2 | Quarry No. 2 | Quarry No. 2 |   | RCA allowed in Area A only, D-4 5.3 |
| Total section | 18.125 | 16.125 | 25.125 | in. |   |
| Storage required | 3.8973 | 3.4287 | 3.7099 | in. water | 10-yr 24-hr with run-on |
| Storage provided, less barrier | 4.1313 | 3.6057 | 3.8398 | in. water | Average over a cell |
| Cells | 2 at 60 ft | 2 at 60 ft | 6 at 50 ft |   |   |
| Barrier top above subgrade | 13 | 11 | 17.5 | in. | C is 2.5 in. below the bedding. Do not raise it. |
| Drawdown, storm volume | 6.8776 | 64.2875 | 24.7324 | hr | Area B exceeds 48, so underdrain |
| Drawdown at greatest ponded depth | 8.5588 | 37.5 | 46.4667 | hr | Area B: water retained below the outlet invert |
| Underdrain | No | Yes | No |   | B: one 4 in. lateral per cell, outlet 5 in. above subgrade, to DI-4 |
| Geotextile on subgrade | No, sides only | Yes | Yes |   | Sides of all excavations in every area |
| Least clearance to hardpan | 8.6896 | 4.1562 | 3.5063 | ft | 3.0 minimum |
| Checks | Area A | Area B | Area C | D-4 |   |
| ESALs within PICP limit | OK | OK | OK | 1.6 |   |
| CBR 4 or more | OK | OK | OK | 1.3 |   |
| Structure | OK | OK | OK | 1.1 |   |
| Reservoir storage | OK | OK | OK | 3.1, 3.3 |   |
| Drawdown | OK | OK | OK | 3.5, 3.6 |   |
| Water quality storm held below outlet | n/a | OK | n/a | 3.6 |   |
| Cell length | OK | OK | OK | 4.2 |   |
| Barrier top | OK | OK | OK | 4.2 |   |
| Hardpan clearance | OK | OK | OK | 3.7 |   |
| Stone quality, gradation and filter | OK | OK | OK | 5.1, 5.2 |   |
| Stone, neat in place, tons | Area A | Area B | Area C | Total |   |
| No. 8 bedding | 323.2 | 272.7 | 75.75 | 671.65 |   |
| No. 57 base | 627.2 | 529.2 | 147 | 1303.4 |   |
| No. 2 subbase, quarry | 0 | 897.75 | 570 | 1467.75 |   |
| RCA No. 2 subbase, on-site pile | 1324.8 | 0 | 0 | 1324.8 |   |
| Designed by |   |   |   |   |   |
| Checked by |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and adopted dimensions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |
| Blue values are typed from the source named in the last column. Criteria: ARTA Contract 26-014 Exhibit D-4 Rev 2 ("D-4"). |   |   |   |   |   |   |
| Adopted design (designer choice, checked on later tabs) | Area A | Area B | Area C |   | Unit | Basis |
| Subbase thickness | 9 | 7 | 16 |   | in. | A, B: reservoir storage governs. C: structural number governs. |
| Cells per area, along the slope | 2 | 2 | 6 |   | cells | Equal cells. See Cells tab for the alternatives tried. |
| Top of barrier above subgrade, upslope face | 13 | 11 | 17.5 |   | in. | A, B: at underside of bedding. C: held down so ponding drains in 48 hr. |
| Underdrain outlet invert above subgrade |   | 5 |   |   | in. | Area B only. Middle of the allowable window on the Drawdown tab. |
| Barrier width | 6 | 6 | 6 |   | in. | D-4 4.3 minimum |
| Criteria | Value |   |   |   | Unit | Source |
| Design period | 20 |   |   |   | yr | D-4 1.1 |
| Traffic growth, compounded | 0.015 |   |   |   | /yr | D-4 1.5 |
| Overall standard deviation, So | 0.45 |   |   |   |   | D-4 1.2 |
| Initial serviceability | 4.2 |   |   |   |   | D-4 1.2 |
| Terminal serviceability | 2.5 |   |   |   |   | D-4 1.2 |
| Drainage coefficient, all layers | 1 |   |   |   |   | D-4 1.2 |
| Layer coefficient, pavers and bedding | 0.3 |   |   |   | /in. | D-4 1.4 |
| Layer coefficient, No. 57 base | 0.09 |   |   |   | /in. | D-4 1.4 |
| Layer coefficient, No. 2 subbase (quarry or RCA) | 0.06 |   |   |   | /in. | D-4 1.4 |
| PICP limit on design ESALs | 1000000 |   |   |   | ESAL | D-4 1.6 |
| Soaked CBR needing subgrade improvement, below | 4 |   |   |   | % | D-4 1.3 |
| Paver thickness | 3.125 |   |   |   | in. | D-4 2 |
| Bedding thickness, No. 8 | 2 |   |   |   | in. | D-4 2 |
| Base thickness, No. 57 | 4 |   |   |   | in. | D-4 2 |
| Minimum subbase thickness | 6 |   |   |   | in. | D-4 2 |
| Reservoir storm, 10-yr 24-hr | 2.96 |   |   |   | in. | D-4 3.1 |
| Water quality storm, 85th percentile 24-hr | 0.66 |   |   |   | in. | D-4 3.2 |
| Runoff coefficient, contributing impervious | 0.95 |   |   |   |   | D-4 3.1 |
| Safety factor on field infiltration | 3 |   |   |   |   | D-4 3.4 |
| Maximum drawdown time | 48 |   |   |   | hr | D-4 3.5 |
| Minimum clearance, subgrade to hardpan | 3 |   |   |   | ft | D-4 3.7 |
| Maximum cell length | 75 |   |   |   | ft | D-4 4.2 |
| LA abrasion, maximum | 40 |   |   |   | % | D-4 5.1 |
| Passing No. 200, maximum | 2 |   |   |   | % | D-4 5.1 |
| Porosity, minimum | 32 |   |   |   | % | D-4 5.1 |
| RCA deleterious, maximum | 1 |   |   |   | % | D-4 5.3 |
| RCA limit on design ESALs | 50000 |   |   |   | ESAL | D-4 5.3 |
| Subgrade geotextile where passing No. 200 exceeds | 35 |   |   |   | % | D-4 6.1 |
| Largest cell on one underdrain lateral | 20000 |   |   |   | sf | D-4 6.4 |
| Site and layout | Area A | Area B | Area C |   | Unit | Source |
| PICP area | 38400 | 32400 | 9000 |   | sf | C-201 Rev B table |
| Length along slope (north-south) | 120 | 120 | 300 |   | ft | C-201 Rev B |
| Width across slope | 320 | 270 | 30 |   | ft | C-201 Rev B |
| Surface and subgrade slope | 0.005 | 0.005 | 0.026 |   | ft/ft | C-201 Rev B, note 2: subgrade parallels surface |
| Finished grade, low edge | 47.6 | 40.9 | 40.5 |   | ft | C-201 Rev B |
| Finished grade, high edge | 48.2 | 41.5 | 48.3 |   | ft | C-201 Rev B |
| Contributing impervious (RO-1, RO-2, RO-3) | 12800 | 5400 | 2400 |   | sf | C-201 Rev B |
| Standard normal deviate, ZR | -0.841 | -0.841 | -1.282 |   |   | D-4 1.2: lots 80%, shuttle / drop-off 90% |
| Design lane share | 0.6 | 0.6 | 1 |   |   | ARTA traffic file, Operating basis |
| Geotechnical (AF-26-233, October 9, 2026) | Area A | Area B | Area C |   | Unit | Source |
| Soaked CBR at 90% rel. compaction, first boring | 9.6 | 5.1 | 5.2 |   | % | B-1, B-3, B-5 |
| Soaked CBR at 90% rel. compaction, second boring | 8.4 | 4.3 | 6 |   | % | B-2, B-4, B-6 |
| Design CBR (lowest) | 8.4 | 4.3 | 5.2 |   | % | D-4 1.3 |
| Stabilized field infiltration, first test | 1.7 | 0.21 | 0.45 |   | in./hr | IT-1, IT-3, IT-5. Equals mean of last three readings in each log. |
| Stabilized field infiltration, second test | 2.3 | 0.16 | 0.58 |   | in./hr | IT-2, IT-4, IT-6 |
| Lowest field rate | 1.7 | 0.16 | 0.45 |   | in./hr | D-4 3.4 |
| Passing No. 200, first boring | 26 | 66 | 42 |   | % | B-1, B-3, B-5 |
| Passing No. 200, second boring | 29 | 71 | 39 |   | % | B-2, B-4, B-6 |
| Stone source tests (Stone and RCA data, 11/06/2026) | No. 8 | No. 57 | No. 2 | RCA No. 2 | Unit | Source |
| LA abrasion loss | 18 | 19 | 21 | 36 | % | Summary tab, lab reports SPA-26-1187/1188/1189, HR-M-0412 |

… (8 more rows in the original file)

**Sheet: Traffic ESAL**

| Design ESALs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |   |
| Annual ESAL = annual passes x ESAL per pass. Design ESAL = annual ESAL x growth factor x design lane share. Opening year 2028 forecast, ARTA Service Planning, 10/06/2026. |   |   |   |   |   |   |   |   |
| Operating basis | Value |   |   |   |   |   |   |   |
| Weekdays per year | 254 |   |   |   |   |   |   |   |
| Saturdays per year | 52 |   |   |   |   |   |   |   |
| Sundays and holidays per year | 59 |   |   |   |   |   |   |   |
| Days check (365) | 365 |   |   |   |   |   |   |   |
| Growth factor, 20 yr at 1.5% | 23.1237 |   |   |   |   |   |   |   |
| ESAL per vehicle pass (D-4 1.5) | ESAL |   |   |   |   |   |   |   |
| Passenger car / light truck / EV | 0.0004 |   |   |   |   |   |   |   |
| Paratransit cutaway, 14,500 lb GVWR | 0.11 |   |   |   |   |   |   |   |
| 30-ft shuttle bus | 0.92 |   |   |   |   |   |   |   |
| 40-ft bus (rail bus bridge) | 2.4 |   |   |   |   |   |   |   |
| Refuse / recycling truck | 1.55 |   |   |   |   |   |   |   |
| Vacuum sweeper | 0.45 |   |   |   |   |   |   |   |
| ARTA maintenance box truck | 0.28 |   |   |   |   |   |   |   |
| Fire apparatus | 2.1 |   |   |   |   |   |   |   |
| Area A | Per weekday | Per Saturday | Per Sunday / holiday | Scheduled visits per year | Passes per year | ESAL per pass | ESAL per year | Share |
| Passenger car / light truck / EV | 812 | 236 | 168 |   | 228432 | 0.0004 | 91.3728 | 0.3139 |
| Refuse / recycling truck |   |   |   | 104 | 104 | 1.55 | 161.2 | 0.5538 |
| Vacuum sweeper |   |   |   | 52 | 52 | 0.45 | 23.4 | 0.0804 |
| ARTA maintenance box truck |   |   |   | 24 | 24 | 0.28 | 6.72 | 0.0231 |
| Fire apparatus |   |   |   | 4 | 4 | 2.1 | 8.4 | 0.0289 |
| Area A, opening-year ESAL |   |   |   |   |   |   | 291.093 | 1 |
| Area A, design ESAL (x growth x lane share) |   |   |   |   |   |   | 4038.68 |   |
| Area B | Per weekday | Per Saturday | Per Sunday / holiday | Scheduled visits per year | Passes per year | ESAL per pass | ESAL per year | Share |
| Passenger car / light truck / EV | 588 | 141 | 97 |   | 162407 | 0.0004 | 64.9628 | 0.0771 |
| Paratransit cutaway, 14,500 lb GVWR | 10 | 2 | 0 |   | 2644 | 0.11 | 290.84 | 0.3451 |
| Refuse / recycling truck |   |   |   | 156 | 156 | 1.55 | 241.8 | 0.2869 |
| Vacuum sweeper |   |   |   | 52 | 52 | 0.45 | 23.4 | 0.0278 |
| ARTA maintenance box truck | 3 | 0 | 0 |   | 762 | 0.28 | 213.36 | 0.2532 |
| Fire apparatus |   |   |   | 4 | 4 | 2.1 | 8.4 | 0.01 |
| Area B, opening-year ESAL |   |   |   |   |   |   | 842.763 | 1 |
| Area B, design ESAL (x growth x lane share) |   |   |   |   |   |   | 11692.7 |   |
| Area C | Per weekday | Per Saturday | Per Sunday / holiday | Scheduled visits per year | Passes per year | ESAL per pass | ESAL per year | Share |
| Passenger car / light truck / EV | 905 | 310 | 224 |   | 259206 | 0.0004 | 103.682 | 0.0086 |
| Paratransit cutaway, 14,500 lb GVWR | 74 | 26 | 12 |   | 20856 | 0.11 | 2294.16 | 0.1909 |
| 30-ft shuttle bus | 30 | 10 | 0 |   | 8140 | 0.92 | 7488.8 | 0.6232 |
| 40-ft bus (rail bus bridge) |   |   |   | 780 | 780 | 2.4 | 1872 | 0.1558 |
| Refuse / recycling truck |   |   |   | 52 | 52 | 1.55 | 80.6 | 0.0067 |
| Vacuum sweeper |   |   |   | 52 | 52 | 0.45 | 23.4 | 0.0019 |
| ARTA maintenance box truck | 2 | 0 | 0 |   | 508 | 0.28 | 142.24 | 0.0118 |
| Fire apparatus |   |   |   | 6 | 6 | 2.1 | 12.6 | 0.001 |
| Area C, opening-year ESAL |   |   |   |   |   |   | 12017.5 | 1 |
| Area C, design ESAL (x growth x lane share) |   |   |   |   |   |   | 277888 |   |

**Sheet: Structural**

| Structural design, 1993 AASHTO flexible equation |   |   |   |   |   |
|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |
|   | Area A | Area B | Area C | Unit | Basis |
| Design ESAL, W18 | 4038.68 | 11692.7 | 277888 | ESAL | Traffic ESAL tab |
| Within PICP limit | OK | OK | OK |   | D-4 1.6 |
| Design CBR | 8.4 | 4.3 | 5.2 | % | Lowest in area |
| No subgrade improvement needed | OK | OK | OK |   | D-4 1.3 |
| Subgrade resilient modulus, MR | 9975.38 | 6498.46 | 7338.94 | psi | MR = 2,555 x CBR^0.64, D-4 1.3 |
| Required structural number | 1.0842 | 1.6075 | 2.8348 |   | Solver tab, AASHTO equation |
| SN, pavers + bedding | 1.5375 | 1.5375 | 1.5375 |   | 0.30 x 5.125 in. |
| SN, No. 57 base | 0.36 | 0.36 | 0.36 |   | 0.09 x 4 in. |
| Subbase needed for structure, calculated | 0 | 0 | 15.6212 | in. |   |
| Subbase needed for structure, rounded up, 6 in. minimum | 6 | 6 | 16 | in. | D-4 2.1 |
| Subbase adopted | 9 | 7 | 16 | in. | Inputs tab |
| SN, subbase | 0.54 | 0.42 | 0.96 |   | 0.06 per in. |
| Structural number provided | 2.4375 | 2.3175 | 2.8575 |   |   |
| ESAL capacity of the adopted section | 360649 | 98586.1 | 291579 | ESAL | AASHTO equation at SN provided. A, B are far above need because storage sets the depth. |
| Structure adequate | OK | OK | OK |   |   |
| Total section, surface to subgrade | 18.125 | 16.125 | 25.125 | in. |   |

**Sheet: Storage**

| Reservoir storage |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |   |
| Water ponds level in each cell, so stored depth falls by L x S toward the upper end. Storage is integrated through the stone, with tested porosity for each layer. Depths are inches of water averaged over the area. |   |   |   |   |   |   |   |   |
|   | Area A | Area B | Area C | Unit | Basis |   |   |   |
| Reservoir storm on area, with run-on | 3.8973 | 3.4287 | 3.7099 | in. water | P x (1 + 0.95 x run-on / PICP area), D-4 3.1 |   |   |   |
| Reservoir storm volume | 12471.5 | 9257.4 | 2782.4 | cf |   |   |   |   |
| Water quality storm on area, with run-on | 0.869 | 0.7645 | 0.8272 | in. water | D-4 3.2 |   |   |   |
| Subbase stone | RCA No. 2 | Quarry No. 2 | Quarry No. 2 |   | Stone checks tab |   |   |   |
| Subbase porosity | 0.37 | 0.4 | 0.4 |   | Tested value for the stone used |   |   |   |
| Base porosity, No. 57 | 0.38 | 0.38 | 0.38 |   |   |   |   |   |
| Subbase thickness | 9 | 7 | 16 | in. | Inputs |   |   |   |
| Stone depth, subgrade to underside of bedding | 13 | 11 | 20 | in. | D-4 3.3. Bedding not counted. |   |   |   |
| Cell length, L | 60 | 60 | 50 | ft |   |   |   |   |
| Fall of subgrade along cell, L x S | 3.6 | 3.6 | 15.6 | in. |   |   |   |   |
| Ponded depth at barrier, full (top of barrier) | 13 | 11 | 17.5 | in. |   |   |   |   |
| Depth left at upper end of cell | 9.4 | 7.4 | 1.9 | in. | Positive: water reaches the upper end, D-4 4.1 formula applies |   |   |   |
| Average stone depth under water, h - (L x S)/2 | 11.2 | 9.2 | 9.7 | in. | D-4 4.1 |   |   |   |
| Storage provided | 4.166 | 3.636 | 3.8786 | in. water | Porosity x submerged depth, each layer |   |   |   |
| Storage, less the 6 in. taken by the barrier | 4.1313 | 3.6057 | 3.8398 | in. water |   |   |   |   |
| Storage holds the reservoir storm | OK | OK | OK |   | D-4 3.1 |   |   |   |
| Margin | 0.06 | 0.0516 | 0.035 |   |   |   |   |   |
| Thinnest subbase that stores the storm (table below) | 9 | 7 | 14 | in. | With adopted number of cells |   |   |   |
| Thinnest subbase for structure | 6 | 6 | 16 | in. | Structural tab |   |   |   |
| Governing | Storage | Storage | Structure |   |   |   |   |   |
| Storage by trial subbase thickness, adopted cells, in. of water. Ponding is capped at the underside of the bedding and, with no underdrain, at the depth that drains in 48 hr. |   |   |   |   |   |   |   |   |
| Trial subbase, in. | Area A | Area B | Area C |   |   | h, Area A | h, Area B | h, Area C |
| 6 | 3.056 | 3.236 | 1.2718 |   |   | 10 | 10 | 10 |
| 7 | 3.426 | 3.636 | 1.541 |   |   | 11 | 11 | 11 |
| 8 | 3.796 | 4.036 | 1.8359 |   |   | 12 | 12 | 12 |
| 9 | 4.166 | 4.436 | 2.1564 |   |   | 13 | 13 | 13 |
| 10 | 4.536 | 4.836 | 2.5026 |   |   | 14 | 14 | 14 |
| 11 | 4.906 | 5.236 | 2.8744 |   |   | 15 | 15 | 15 |
| 12 | 5.276 | 5.636 | 3.2697 |   |   | 16 | 16 | 16 |
| 13 | 5.646 | 6.036 | 3.6697 |   |   | 17 | 17 | 17 |
| 14 | 6.016 | 6.436 | 4.0697 |   |   | 18 | 18 | 18 |
| 15 | 6.386 | 6.836 | 4.1368 |   |   | 19 | 19 | 18.1579 |
| 16 | 6.756 | 7.236 | 4.1193 |   |   | 20 | 20 | 18.1053 |
| Run-on lands on the upper cell first (Areas A and B) |   |   |   |   |   |   |   |   |
| RO-1 and RO-2 drain onto the north edge, so the upper cell takes all of the run-on. This check shows the excess passes over the barrier top into the lower cell and still fits. RO-3 runs the full length of Area C and loads every cell alike. |   |   |   |   |   |   |   |   |
|   | Area A | Area B | Area C | Unit | Basis |   |   |   |
| Load on upper cell | 4.8347 | 3.8973 | n/a | in. water | All run-on on one cell |   |   |   |
| Passes over barrier to lower cell | 0.7034 | 0.2916 | n/a | in. water |   |   |   |   |
| Load on lower cell | 3.6634 | 3.2516 | n/a | in. water | Direct rain + overflow |   |   |   |
| Lower cell holds it | OK | OK | n/a |   |   |   |   |   |

**Sheet: Drawdown**

| Drawdown and underdrain |   |   |   |   |   |
|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |
|   | Area A | Area B | Area C | Unit | Basis |
| Lowest field rate | 1.7 | 0.16 | 0.45 | in./hr | AF-26-233 |
| Design infiltration rate | 0.5667 | 0.0533 | 0.15 | in./hr | Field rate / 3, D-4 3.4 |
| Drawdown, storm volume over the area | 6.8776 | 64.2875 | 24.7324 | hr | D-4 3.5, first check |
| Underdrain needed? | No | Yes | No |   | D-4 3.6 |
| Areas with no underdrain: ponding at the barrier | Area A | Area B | Area C | Unit | Basis |
| Ponded depth at barrier, reservoir storm | 12.2926 | 10.4545 | 17.0765 | in. | Solver tab. Depth that stores the storm. |
| Drawdown at barrier, reservoir storm | 8.0845 | see below | 45.3939 | hr | D-4 3.5, second check |
| Drawdown at barrier, water to top of barrier | 8.5588 | see below | 46.4667 | hr | Worst case behind an interior barrier |
| Deepest ponding that drains in 48 hr | 71.8158 | see below | 18.1053 | in. | Area C: this, not the section depth, limits the barrier height |
| Both checks within 48 hr | OK | see below | OK |   |   |
| Barrier top window: lowest | 12.2926 | see below | 17.0765 | in. | Lower than this does not store the storm |
| Barrier top window: highest | 13 | see below | 18.1053 | in. | Higher than this ponds over 48 hr or enters the bedding |
| Area C lowest cell, if filled to the bedding (beyond design) |   |   | 52.8 | hr | For information. The low-edge curb has no overflow, so a storm over the 10-yr, or overflow from cells above, can pond deeper there than 17.5 in. Excess leaves over the surface to the south drive. |
| Area B underdrain |   | Area B |   | Unit | Basis |
| Lowest outlet invert that holds the water quality storm |   | 3.7113 |   | in. | Average depth = h - (L x S)/2, D-4 3.6 |
| Highest outlet invert that drains in 48 hr |   | 6.4 |   | in. | 48 x rate / porosity, at greatest depth |
| Outlet invert adopted, above subgrade |   | 5 |   | in. |   |
| Water held below invert, average over cell |   | 1.28 |   | in. water |   |
| Holds the water quality storm |   | OK |   |   | D-4 3.6 |
| Drawdown of retained water at greatest depth |   | 37.5 |   | hr |   |
| Within 48 hr |   | OK |   |   | D-4 3.6 |
| Full section still holds the reservoir storm |   | OK |   |   | Storage tab |
| Cell area on one lateral |   | 16200 |   | sf |   |
| One 4 in. lateral per cell is enough |   | OK |   |   | D-4 6.4 |
| Water quality load if all run-on enters the upper cell |   | 0.869 |   | in. water | Upper cell still holds it below the invert |
| Upper cell holds it |   | OK |   |   |   |
| Area B outlet elevations |   | Upper cell | Lower cell | Unit | Basis |
| Finished grade at barrier / low edge |   | 41.2 | 40.9 | ft | C-201 Rev B grades |
| Subgrade, and underdrain lateral invert |   | 39.8563 | 39.5562 | ft | Lateral laid level on subgrade |
| Raised outlet invert |   | 40.2729 | 39.9729 | ft |   |
| DI-4 stub invert |   | 36.8 | 36.8 | ft | C-201 Rev B |
| Fall available, outlet to stub |   | 3.4729 | 3.1729 | ft | Gravity outlet works |

**Sheet: Cells and barriers**

| Cells and barriers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |   |
| Equal cells, 75 ft maximum, barriers level across the slope. The low-edge curb is carried down to barrier depth so it contains the lowest cell (D-4 4.2). |   |   |   |   |   |   |   |   |
|   | Area A | Area B | Area C | Unit |   |   |   |   |
| Cells | 2 | 2 | 6 |   |   |   |   |   |
| Cell length | 60 | 60 | 50 | ft |   |   |   |   |
| Length within 75 ft | OK | OK | OK |   |   |   |   |   |
| Cell area | 19200 | 16200 | 1500 | sf |   |   |   |   |
| Barrier height above subgrade, H | 13 | 11 | 17.5 | in. |   |   |   |   |
| Underside of bedding above subgrade | 13 | 11 | 20 | in. |   |   |   |   |
| Top no higher than underside of bedding | OK | OK | OK |   |   |   |   |   |
| Top of barrier below underside of bedding | 0 | 0 | 2.5 | in. |   |   |   |   |
| Key into subgrade | 6 | 6 | 6 | in. |   |   |   |   |
| Total barrier height | 19 | 17 | 23.5 | in. |   |   |   |   |
| Interior barriers | 1 | 1 | 5 |   |   |   |   |   |
| Interior barrier length | 320 | 270 | 150 | lf |   |   |   |   |
| Interior barrier concrete, neat | 9.3827 | 7.0833 | 5.4398 | cy |   |   |   |   |
| Edge curb width | 6 | 6 | 8 | in. |   |   |   |   |
| Edge curb depth, sides | 12 | 12 | 18 | in. |   |   |   |   |
| Low-edge curb depth (surface to 6 in. below subgrade) | 24.125 | 22.125 | 31.125 | in. |   |   |   |   |
| Storage holds the reservoir storm | OK | OK | OK |   |   |   |   |   |
| Drawdown within 48 hr | OK | OK | OK |   |   |   |   |   |
| Area C barrier height tolerance | Height, in. | Storage, in. water | Holds storm | Drawdown, hr | Within 48 hr |   |   |   |
| 1/4 in. low | 17.25 | 3.7412 | OK | 45.8333 | OK |   |   |   |
| As designed | 17.5 | 3.8398 | OK | 46.4667 | OK |   |   |   |
| 1/2 in. high | 18 | 4.0367 | OK | 47.7333 | OK |   |   |   |
| Alternatives: number of cells with the adopted subbase, and with 1 in. less. Ponding is capped at the underside of bedding and, where there is no underdrain, at the 48-hr depth. |   |   |   |   |   |   |   |   |
| Area A: cells | Length, ft | L x S, in. | Within 75 ft | Ponding cap, in. | Storage, in. water | Storage with 1 in. less subbase | Needed, in. water | Result |
| 1 | 120 | 7.2 | NG | 13 | 3.4891 | 3.1191 | 3.8973 | NG, too long |
| 2 | 60 | 3.6 | OK | 13 | 4.166 | 3.796 | 3.8973 | OK, adopted |
| 3 | 40 | 2.4 | OK | 13 | 4.394 | 4.024 | 3.8973 | OK |
| 4 | 30 | 1.8 | OK | 13 | 4.508 | 4.138 | 3.8973 | OK |
| Area B: cells | Length, ft | L x S, in. | Within 75 ft | Ponding cap, in. | Storage, in. water | Storage with 1 in. less subbase | Needed, in. water | Result |
| 1 | 120 | 7.2 | NG | 11 | 2.9378 | 2.5378 | 3.4287 | NG, too long |
| 2 | 60 | 3.6 | OK | 11 | 3.636 | 3.236 | 3.4287 | OK, adopted |
| 3 | 40 | 2.4 | OK | 11 | 3.864 | 3.464 | 3.4287 | OK |
| 4 | 30 | 1.8 | OK | 11 | 3.978 | 3.578 | 3.4287 | OK |
| Area C: cells | Length, ft | L x S, in. | Within 75 ft | Ponding cap, in. | Storage, in. water | Storage with 1 in. less subbase | Needed, in. water | Result |
| 4 | 75 | 23.4 | OK | 18.1053 | 2.7998 | n/a, structure | 3.7099 | NG, storage short |
| 5 | 60 | 18.72 | OK | 18.1053 | 3.4998 | n/a, structure | 3.7099 | NG, storage short |
| 6 | 50 | 15.6 | OK | 18.1053 | 4.1193 | n/a, structure | 3.7099 | OK, adopted |
| 7 | 42.8571 | 13.3714 | OK | 18.1053 | 4.5645 | n/a, structure | 3.7099 | OK |
| 8 | 37.5 | 11.7 | OK | 18.1053 | 4.8983 | n/a, structure | 3.7099 | OK |
| Areas A and B: a third cell would save 1 in. of subbase but adds a 320 ft or 270 ft barrier (and a lateral in B). Two cells is the simpler build. Area C: six cells is the fewest that stores the storm and drains in 48 hr. |   |   |   |   |   |   |   |   |

**Sheet: Clearance**

| Clearance from subgrade to hardpan and groundwater |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |   |   |
| Top of subgrade = finished grade at the boring less the total section. Finished grades from C-201 Rev B, hardpan from the boring logs. |   |   |   |   |   |   |   |   |   |
| Boring | Area | Existing ground, ft | Finished grade, ft | Total section, in. | Top of subgrade, ft | Top of hardpan, ft | Clearance, ft | 3.0 ft minimum | Bottom of fill or topsoil, ft |
| B-1 | A | 48.1 | 47.75 | 18.125 | 46.2396 | 37.1 | 9.1396 | OK | 47.1 |
| B-2 | A | 47.9 | 47.73 | 18.125 | 46.2196 | 37.4 | 8.8196 | OK | 46.4 |
| B-3 | B | 41.9 | 41.05 | 16.125 | 39.7062 | 35.4 | 4.3063 | OK | 41.1 |
| B-4 | B | 41.2 | 41.34 | 16.125 | 39.9963 | 35.2 | 4.7962 | OK | 40.4 |
| B-5 | C | 41.4 | 41.8 | 25.125 | 39.7062 | 34.9 | 4.8063 | OK | 40.6 |
| B-6 | C | 47.2 | 47.26 | 25.125 | 45.1662 | 40.2 | 4.9662 | OK | 46.4 |
| Low edge | Area |   | Finished grade, ft | Total section, in. | Top of subgrade, ft | Hardpan, ft | Clearance, ft | 3.0 ft minimum |   |
| Low edge | A |   | 47.6 | 18.125 | 46.0896 | 37.4 | 8.6896 | OK |   |
| Low edge | B |   | 40.9 | 16.125 | 39.5562 | 35.4 | 4.1562 | OK |   |
| Low edge | C |   | 40.5 | 25.125 | 38.4062 | 34.9 | 3.5063 | OK |   |
| Low edge uses the higher hardpan of the two borings in Areas A and B. In Area C the hardpan falls south with the grade, so B-5, the nearer boring, is used unadjusted. |   |   |   |   |   |   |   |   |   |
| Groundwater: not met in any boring. Seasonal high about 45 ft below grade (AF-26-233), well clear. |   |   |   |   |   |   |   |   |   |
| Subgrade is below the logged fill or topsoil at all six borings. In Area A the clearance is small at B-2 (fill to el. 46.4) and the subgrade at the north edge is higher (el. 46.69), so fill may remain there. C-501 calls for removal to native soil. |   |   |   |   |   |   |   |   |   |

**Sheet: Stone checks**

| Stone checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |
| Quality (D-4 5.1, 5.3) | No. 8 | No. 57 | No. 2 | RCA No. 2 | Limit |   |   |
| LA abrasion loss, %, maximum | OK  18 | OK  19 | OK  21 | OK  36 | 40 |   |   |
| Passing No. 200, %, maximum | OK  0.8 | OK  0.7 | OK  0.5 | OK  1.4 | 2 |   |   |
| Porosity, %, minimum | OK  36 | OK  38 | OK  40 | OK  37 | 32 |   |   |
| Deleterious, %, maximum (RCA only) | 0.1 | 0.1 | 0.1 | OK  0.4 | 1 |   |   |
| D-4 5.1 limits apply to base and subbase stone. No. 8 bedding is shown for information and also meets them. |   |   |   |   |   |   |   |
| Gradation against ASTM D448, and particle sizes D15 and D50 (log interpolation between sieves) |   |   |   |   |   |   |   |
| No. 8: sieve | Opening, mm | Passing, % | Limit, low | Limit, high | Check | D50 term | D15 term |
| 1/2 in. | 12.5 | 100 | 100 | 100 | OK |   |   |
| 3/8 in. | 9.5 | 94 | 85 | 100 | OK | 0 | 0 |
| No. 4 | 4.75 | 23 | 10 | 30 | OK | 6.1826 | 0 |
| No. 8 | 2.36 | 4 | 0 | 10 | OK | 0 | 3.5382 |
| No. 16 | 1.18 | 2 | 0 | 5 | OK | 0 | 0 |
| No. 200 | 0.075 | 0.8 |   |   | no limit | 0 | 0 |
| No. 8: D50 and D15, mm |   |   |   |   | OK | 6.1826 | 3.5382 |
| No. 57: sieve | Opening, mm | Passing, % | Limit, low | Limit, high | Check | D50 term | D15 term |
| 1-1/2 in. | 37.5 | 100 | 100 | 100 | OK |   |   |
| 1 in. | 25 | 98 | 95 | 100 | OK | 0 | 0 |
| 3/4 in. | 19 | 76 |   |   | no limit | 0 | 0 |
| 1/2 in. | 12.5 | 41 | 25 | 60 | OK | 13.921 | 0 |
| 3/8 in. | 9.5 | 21 |   |   | no limit | 0 | 0 |
| No. 4 | 4.75 | 4 | 0 | 10 | OK | 0 | 7.4384 |
| No. 8 | 2.36 | 2 | 0 | 5 | OK | 0 | 0 |
| No. 200 | 0.075 | 0.7 |   |   | no limit | 0 | 0 |
| No. 57: D50 and D15, mm |   |   |   |   | OK | 13.921 | 7.4384 |
| No. 2: sieve | Opening, mm | Passing, % | Limit, low | Limit, high | Check | D50 term | D15 term |
| 3 in. | 75 | 100 | 100 | 100 | OK |   |   |
| 2-1/2 in. | 63 | 95 | 90 | 100 | OK | 0 | 0 |
| 2 in. | 50 | 53 | 35 | 70 | OK | 0 | 0 |
| 1-1/2 in. | 37.5 | 10 | 0 | 15 | OK | 49.0065 | 38.7756 |
| 3/4 in. | 19 | 2 | 0 | 5 | OK | 0 | 0 |
| No. 200 | 0.075 | 0.5 |   |   | no limit | 0 | 0 |
| No. 2: D50 and D15, mm |   |   |   |   | OK | 49.0065 | 38.7756 |
| RCA No. 2: sieve | Opening, mm | Passing, % | Limit, low | Limit, high | Check | D50 term | D15 term |
| 3 in. | 75 | 100 | 100 | 100 | OK |   |   |
| 2-1/2 in. | 63 | 93 | 90 | 100 | OK | 0 | 0 |
| 2 in. | 50 | 48 | 35 | 70 | OK | 50.5162 | 0 |
| 1-1/2 in. | 37.5 | 13 | 0 | 15 | OK | 0 | 38.1216 |
| 3/4 in. | 19 | 4 | 0 | 5 | OK | 0 | 0 |
| No. 200 | 0.075 | 1.4 |   |   | no limit | 0 | 0 |
| RCA No. 2: D50 and D15, mm |   |   |   |   | OK | 50.5162 | 38.1216 |
| Filter compatibility (D-4 5.2) | D50 upper, mm | D15 lower, mm | D50 lower, mm | D15 low / D50 up | Less than 5 | D50 low / D50 up | Greater than 2 |
| No. 8 over No. 57 | 6.1826 | 7.4384 | 13.921 | 1.2031 | OK | 2.2516 | OK |
| No. 57 over No. 2 | 13.921 | 38.7756 | 49.0065 | 2.7854 | OK | 3.5203 | OK |
| No. 57 over RCA No. 2 | 13.921 | 38.1216 | 50.5162 | 2.7384 | OK | 3.6288 | OK |
| Where RCA No. 2 may go (D-4 5.3) | Area A | Area B | Area C | Limit |   |   |   |
| RCA meets quality, gradation and filter | Yes | Yes | Yes | Yes |   |   |   |
| Design ESAL | 4038.68 | 11692.7 | 277888 | 50000 |   |   |   |
| Underdrain needed (Drawdown tab) | No | Yes | No | No |   |   |   |
| RCA No. 2 in subbase? | RCA No. 2 | Quarry No. 2 | Quarry No. 2 |   |   |   |   |
| Reason | Meets all tests | Underdrain | Over ESAL limit |   |   |   |   |
| Geotextile on subgrade (D-4 6.1) | Area A | Area B | Area C | Limit |   |   |   |
| Highest passing No. 200 in subgrade, % | 29 | 71 | 42 | 35 |   |   |   |
| Geotextile on subgrade? | No, sides only | Yes | Yes |   |   |   |   |

**Sheet: Stone quantities**

| Stone quantities by size and area |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |   |   |
| Neat, in place, from PICP areas and design thicknesses. No waste, loss, or moisture added. Tons = cy x 27 x in-place dry unit weight / 2,000. For D. Bishop, quarry booking. |   |   |   |   |   |   |   |   |   |
| Stone | Unit weight, pcf | Area A, cy | Area A, tons | Area B, cy | Area B, tons | Area C, cy | Area C, tons | Total, cy | Total, tons |
| From the quarry |   |   |   |   |   |   |   |   |   |
| No. 8, bedding, 2 in. | 101 | 237.037 | 323.2 | 200 | 272.7 | 55.5556 | 75.75 | 492.593 | 671.65 |
| No. 57, base, 4 in. | 98 | 474.074 | 627.2 | 400 | 529.2 | 111.111 | 147 | 985.185 | 1303.4 |
| No. 2, subbase | 95 | 0 | 0 | 700 | 897.75 | 444.444 | 570 | 1144.44 | 1467.75 |
| Quarry stone, total |   | 711.111 | 950.4 | 1300 | 1699.65 | 611.111 | 792.75 | 2622.22 | 3442.8 |
| From the on-site pile |   |   |   |   |   |   |   |   |   |
| RCA No. 2, subbase | 92 | 1066.67 | 1324.8 | 0 | 0 | 0 | 0 | 1066.67 | 1324.8 |
| Subbase thickness and source |   | Area A |   | Area B |   | Area C |   |   |   |
| Subbase, in. |   | 9 |   | 7 |   | 16 |   |   |   |
| Stone |   | RCA No. 2 |   | Quarry No. 2 |   | Quarry No. 2 |   |   |   |
| Why |   | Meets all tests |   | Underdrain |   | Over ESAL limit |   |   |   |
| Crushed slab: does the pile cover it? | Value | Unit |   |   |   |   |   |   |   |
| Broken concrete in pile | 2300 | tons |   |   |   |   |   |   |   |
| Yield to No. 2 size | 0.74 |   |   |   |   |   |   |   |   |
| RCA No. 2 the pile will make | 1702 | tons |   |   |   |   |   |   |   |
| RCA No. 2 needed, Area A subbase | 1324.8 | tons |   |   |   |   |   |   |   |
| Left over | 377.2 | tons |   |   |   |   |   |   |   |
| Left over, share of need | 0.2847 |   |   |   |   |   |   |   |   |
| Lowest crusher yield that still covers Area A | 0.576 |   |   |   |   |   |   |   |   |
| Pile covers Area A? | YES |   |   |   |   |   |   |   |   |
| Where the slab goes: Area A subbase only. Area B has an underdrain and Area C is over 50,000 ESALs, so D-4 5.3 bars RCA in both. RCA is not allowed in base, bedding or joints anywhere. The leftover cannot go under the pavers in B or C. |   |   |   |   |   |   |   |   |   |
| Not in the totals: No. 2 stone to replace soft spots after proof-rolling, and stone for pipe or inlet work outside the three areas. Barriers displace under 1% of the subbase and base; not deducted. |   |   |   |   |   |   |   |   |   |
| Joint stone allowance, No. 8 or finer (not in totals) | Value | Unit |   |   |   |   |   |   |   |
| Joint and opening share of surface (assumed, depends on paver chosen) | 0.08 |   |   |   |   |   |   |   |   |
| Joint stone | 61.5741 | cy |   |   |   |   |   |   |   |
| Joint stone | 83.9562 | tons |   |   |   |   |   |   |   |

**Sheet: Solver**

| Solver: required SN and reservoir water level |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Elder Creek Park-and-Ride  \|  ARTA Contract 26-014  \|  Job 2614-30  \|  Sheet C-501 calculations, 60% |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bisection, so the workbook stays live with no Goal Seek. SN: solves the AASHTO equation for the design ESAL. h: solves for the ponded depth at the barrier that stores the reservoir storm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | SN, Area A |   |   | SN, Area B |   |   | SN, Area C |   |   | h, Area A |   | h, Area B | h, Area B | h, Area C |   |
| Step | Low | High | Mid | Low | High | Mid | Low | High | Mid | Low | High | Mid | Low | High | Mid |
| 1 | 0.1 | 12 | 6.05 | 0.1 | 12 | 6.05 | 0.1 | 12 | 6.05 | 0 | 60 | 30 | 0 | 60 | 30 |
| 2 | 0.1 | 6.05 | 3.075 | 0.1 | 6.05 | 3.075 | 0.1 | 6.05 | 3.075 | 0 | 30 | 15 | 0 | 30 | 15 |
| 3 | 0.1 | 3.075 | 1.5875 | 0.1 | 3.075 | 1.5875 | 0.1 | 3.075 | 1.5875 | 0 | 15 | 7.5 | 0 | 15 | 7.5 |
| 4 | 0.1 | 1.5875 | 0.8438 | 1.5875 | 3.075 | 2.3312 | 1.5875 | 3.075 | 2.3312 | 7.5 | 15 | 11.25 | 7.5 | 15 | 11.25 |
| 5 | 0.8438 | 1.5875 | 1.2156 | 1.5875 | 2.3312 | 1.9594 | 2.3312 | 3.075 | 2.7031 | 11.25 | 15 | 13.125 | 7.5 | 11.25 | 9.375 |
| 6 | 0.8438 | 1.2156 | 1.0297 | 1.5875 | 1.9594 | 1.7734 | 2.7031 | 3.075 | 2.8891 | 11.25 | 13.125 | 12.1875 | 9.375 | 11.25 | 10.3125 |
| 7 | 1.0297 | 1.2156 | 1.1227 | 1.5875 | 1.7734 | 1.6805 | 2.7031 | 2.8891 | 2.7961 | 12.1875 | 13.125 | 12.6562 | 10.3125 | 11.25 | 10.7812 |
| 8 | 1.0297 | 1.1227 | 1.0762 | 1.5875 | 1.6805 | 1.634 | 2.7961 | 2.8891 | 2.8426 | 12.1875 | 12.6562 | 12.4219 | 10.3125 | 10.7812 | 10.5469 |
| 9 | 1.0762 | 1.1227 | 1.0994 | 1.5875 | 1.634 | 1.6107 | 2.7961 | 2.8426 | 2.8193 | 12.1875 | 12.4219 | 12.3047 | 10.3125 | 10.5469 | 10.4297 |
| 10 | 1.0762 | 1.0994 | 1.0878 | 1.5875 | 1.6107 | 1.5991 | 2.8193 | 2.8426 | 2.831 | 12.1875 | 12.3047 | 12.2461 | 10.4297 | 10.5469 | 10.4883 |
| 11 | 1.0762 | 1.0878 | 1.082 | 1.5991 | 1.6107 | 1.6049 | 2.831 | 2.8426 | 2.8368 | 12.2461 | 12.3047 | 12.2754 | 10.4297 | 10.4883 | 10.459 |
| 12 | 1.082 | 1.0878 | 1.0849 | 1.6049 | 1.6107 | 1.6078 | 2.831 | 2.8368 | 2.8339 | 12.2754 | 12.3047 | 12.29 | 10.4297 | 10.459 | 10.4443 |
| 13 | 1.082 | 1.0849 | 1.0834 | 1.6049 | 1.6078 | 1.6064 | 2.8339 | 2.8368 | 2.8353 | 12.29 | 12.3047 | 12.2974 | 10.4443 | 10.459 | 10.4517 |
| 14 | 1.0834 | 1.0849 | 1.0842 | 1.6064 | 1.6078 | 1.6071 | 2.8339 | 2.8353 | 2.8346 | 12.29 | 12.2974 | 12.2937 | 10.4517 | 10.459 | 10.4553 |
| 15 | 1.0842 | 1.0849 | 1.0845 | 1.6071 | 1.6078 | 1.6075 | 2.8346 | 2.8353 | 2.835 | 12.29 | 12.2937 | 12.2919 | 10.4517 | 10.4553 | 10.4535 |
| 16 | 1.0842 | 1.0845 | 1.0843 | 1.6075 | 1.6078 | 1.6077 | 2.8346 | 2.835 | 2.8348 | 12.2919 | 12.2937 | 12.2928 | 10.4535 | 10.4553 | 10.4544 |
| 17 | 1.0842 | 1.0843 | 1.0843 | 1.6075 | 1.6077 | 1.6076 | 2.8348 | 2.835 | 2.8349 | 12.2919 | 12.2928 | 12.2923 | 10.4544 | 10.4553 | 10.4549 |
| 18 | 1.0842 | 1.0843 | 1.0842 | 1.6075 | 1.6076 | 1.6075 | 2.8348 | 2.8349 | 2.8348 | 12.2923 | 12.2928 | 12.2926 | 10.4544 | 10.4549 | 10.4546 |
| 19 | 1.0842 | 1.0843 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2928 | 12.2927 | 10.4544 | 10.4546 | 10.4545 |
| 20 | 1.0842 | 1.0843 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2927 | 12.2926 | 10.4545 | 10.4546 | 10.4546 |
| 21 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2927 | 12.2926 | 10.4545 | 10.4546 | 10.4545 |
| 22 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 23 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 24 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 25 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 26 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 27 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 28 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 29 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 30 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 31 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 32 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 33 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |
| 34 | 1.0842 | 1.0842 | 1.0842 | 1.6075 | 1.6075 | 1.6075 | 2.8348 | 2.8348 | 2.8348 | 12.2926 | 12.2926 | 12.2926 | 10.4545 | 10.4545 | 10.4545 |

… (more columns in the original file)

## C-501\_Permeable\_Pavement\_Sections\_and\_Details.dxf

[Open the file](output/C-501_Permeable_Pavement_Sections_and_Details.dxf) · CAD drawing (DXF), 364 KB

```
Drawing with 774 objects on the layers 0, Defpoints, G-BRDR, G-TTLB, C-DETL-HVY, C-DETL-MED, C-DETL-LGT, C-DETL-PATT, C-DETL-GEOT, C-ANNO-DIMS, C-ANNO-NOTE, C-ANNO-TABL
Text in the drawing:
HALDANE & REYES
CONSTRUCTORS, INC.
DESIGN GROUP
2780 POWER INN COURT, STE 300
SACRAMENTO, CA 95826
OWNER
AMERICAN RIVER
TRANSIT AUTHORITY
CONTRACT 26-014
ENGINEER OF RECORD (SEAL)
REVISIONS
NO.
DESCRIPTION
DATE
DESIGNED
DRAWN
CHECKED
DATE
SCALE
JOB NO.
2614-30
60% SUBMITTAL
NOT FOR CONSTRUCTION
ELDER CREEK
PARK-AND-RIDE
SHEET TITLE
PERMEABLE PAVEMENT
SECTIONS AND DETAILS
SHEET
C-501
PAVERS, ASTM C936,
45-DEG. HERRINGBONE,
JOINTS NO. 8 OR FINER
NO. 8 BEDDING
NO. 57 BASE
RCA NO. 2 SUBBASE,
CRUSHED ON-SITE SLAB
NO SUBGRADE GEOTEXTILE
(26-29% PASS NO. 200)
SUBGRADE: SCARIFY 8 IN.,
COMPACT TO 90% REL. COMP.
1
TYP. SECTION - AREA A, NORTH LOT
SCALE: 1" = 1'-0"
PAVERS, ASTM C936,
45-DEG. HERRINGBONE,
JOINTS NO. 8 OR FINER
NO. 8 BEDDING
NO. 57 BASE
NO. 2 SUBBASE,
QUARRY STONE ONLY
4 IN. PERF. PVC UNDERDRAIN,
LOW SIDE OF CELL, SEE 6
GEOTEXTILE ON SUBGRADE
SUBGRADE: SCARIFY 8 IN.,
COMPACT TO 90% REL. COMP.
2
TYP. SECTION - AREA B, SOUTH LOT
SCALE: 1" = 1'-0"
PAVERS, ASTM C936,
45-DEG. HERRINGBONE,
JOINTS NO. 8 OR FINER
NO. 8 BEDDING
NO. 57 BASE
NO. 2 SUBBASE,
QUARRY STONE ONLY
GEOTEXTILE ON SUBGRADE
SUBGRADE: SCARIFY 8 IN.,
COMPACT TO 90% REL. COMP.
3
TYP. SECTION - AREA C, SHUTTLE DRIVE
SCALE: 1" = 1'-0"
A2  (60 FT)
A1  (60 FT)
B2  (60 FT)
B1  (60 FT)
C1
C2
C3
C4
C5
C6
RO-1 TO AREA A
RO-2 TO AREA B
RO-3 TO AREA C
EAST DRIVE
NORTH CONNECTOR
C CELLS
50 FT EA.
FALL
DI-4
N
BARRIER (5)
LOW-EDGE CURB (8)
PVC LINER (7, 8)
UNDERDRAIN
OBS. WELL (9)
OUTLET (6)
CLEANOUT
4
KEY PLAN AND CELL LAYOUT
SCALE: 1" = 150'.  LAYOUT PER C-201 REV B
17-1/2"
AREA C
FALL
LEVEL TOP. AREA C:
2-1/2 IN. BELOW
BEDDING. A AND B: AT
BEDDING UNDERSIDE
MINOR CONCRETE
GEOTEXTILE ON SUB-
GRADE, AREAS B, C
H AT UPSLOPE FACE,
SEE SCHEDULE
RESERVOIR STORM LEVEL, 17.1 IN. AT BARRIER
5
INTERIOR BARRIER (AREA C SHOWN)
SCALE: 3/4" = 1'-0"
CLEANOUT AND VENT RISER,
CAP IN FLUSH BOX
6 X 12 IN. CURB, THICKEN
2 IN. MIN. BELOW PIPE
4 IN. PERF. PVC LATERAL,
LEVEL, ON SUBGRADE.
CLEANOUT AT WEST END
LATERAL INV:  B2 39.86  B1 39.56
OUTLET INV:    B2 40.27  B1 39.97
TWO 45S UP, SOLID PVC.
INVERT 5 IN. ABOVE SUB-
GRADE HOLDS WATER
DROP TO DI-4 8 IN.
STUB W, INV 36.80
6
UNDERDRAIN OUTLET, AREA B
CELL B1, EAST END.  B2: NOTE C8.  SCALE: 3/4" = 1'-0"
CURB FLUSH
30-MIL PVC
LINER WHERE
PICP MEETS
HMA, NOTE M6.
12 IN. BELOW
SUBGRADE
GEOTEXTILE
ON SIDES
AREA C CURB:
8 X 18 IN.
7
EDGE CURB, AREA A
SCALE: 3/4" = 1'-0"
HMA (BY OTHERS)
AREAS A, B: 6 IN. WIDE
LINER TO
12 IN. BELOW
SUBGRADE
8
LOW EDGE, AREA C
SCALE: 3/4" = 1'-0"
LOCKING CAP, FLUSH BOX,
CONCRETE COLLAR
6 IN. PVC, PERFORATED
BELOW BEDDING,
BOTTOM CAP ON SUBGRADE
ONE PER AREA: LOW END OF
LOWEST CELL, SEE KEY PLAN
9
OBSERVATION WELL
SCALE: 3/4" = 1'-0"
PERMEABLE PAVEMENT SCHEDULE
ITEM
AREA A
AREA B
AREA C
PICP AREA / RUN-ON, SF
38,400 / 12,800
32,400 / 5,400
9,000 / 2,400
DESIGN ESALS, 20 YR
4,000
11,700
277,900
PAVERS / NO. 8 BEDDING
3-1/8 IN. / 2 IN.
3-1/8 IN. / 2 IN.
3-1/8 IN. / 2 IN.
NO. 57 BASE
4 IN.
4 IN.
4 IN.
SUBBASE THICKNESS
9 IN.
7 IN.
16 IN.
SUBBASE STONE
RCA NO. 2
QUARRY NO. 2
QUARRY NO. 2
TOTAL SECTION
18-1/8 IN.
16-1/8 IN.
25-1/8 IN.
SUBGRADE EL., LOW / HIGH EDGE
46.09 / 46.69
39.56 / 40.16
38.41 / 46.21
STORAGE REQ'D / PROVIDED, IN. WATER
3.90 / 4.13
3.43 / 3.61
3.71 / 3.84
CELLS
2 AT 60 FT
2 AT 60 FT
6 AT 50 FT
INTERIOR BARRIERS, NO. / TOTAL LENGTH
1 / 320 FT
1 / 270 FT
5 / 150 FT
TOP OF BARRIER ABOVE SUBGRADE, H
13 IN.
11 IN.
17-1/2 IN.
PONDED AT BARRIER, RESERVOIR STORM
12.3 IN.
10.5 IN.
17.1 IN.
DRAWDOWN AT BARRIER, 48 HR MAX.
8.6 HR
37.5 HR *
46.5 HR
UNDERDRAIN
NONE
4 IN., 1 PER CELL
NONE
GEOTEXTILE ON SUBGRADE
NO
YES
YES
EDGE CURB, WIDTH X DEPTH
6 X 12 IN.
6 X 12 IN.
8 X 18 IN.
LOW-EDGE CURB DEPTH
24-1/8 IN.
22-1/8 IN.
31-1/8 IN.
* RETAINED WATER BELOW OUTLET INVERT, 5 IN. ABOVE SUBGRADE. WATER ABOVE THE INVERT
  DRAINS TO DI-4. STORAGE IS NET OF BARRIER WIDTH. GRADES NAVD 88.
MATERIAL NOTES
M1.
PERMEABLE INTERLOCKING CONCRETE PAVEMENT (PICP) PER ARTA
EXHIBIT D-4 REV 2 AND ASCE/T&DI/ICPI 68-18.
M2.
PAVERS: ASTM C936. REPLACE AT LEAST 20% OF PORTLAND CEMENT
WITH SUPPLEMENTARY CEMENTITIOUS MATERIALS. INITIAL SRI 29 OR
HIGHER. PRODUCT-SPECIFIC TYPE III EPD.
M3.
STONE: CRUSHED, GRADATION PER ASTM D448. BASE AND SUBBASE: LA
ABRASION 40% MAX., PASSING NO. 200 2.0% MAX., POROSITY 32% MIN.
TYPE III EPD FOR QUARRY STONE.
M4.
STORAGE IS BASED ON TESTED POROSITY: NO. 57 38%, NO. 2 40%, RCA
NO. 2 37%. STONE WITH LOWER POROSITY NEEDS ENGINEER'S
APPROVAL.
M5.
RCA NO. 2: CRUSHED ON-SITE SLAB, AREA A SUBBASE ONLY. SAME
LIMITS AS M3, PLUS DELETERIOUS MATERIAL 1.0% MAX. NOT PERMITTED
IN BEDDING, JOINTS OR BASE, OR ANYWHERE IN AREAS B AND C.
M6.
LINER: 30-MIL PVC, VERTICAL, TOP OF BASE TO 12 IN. BELOW SUBGRADE,
WHERE PICP ABUTS HMA: TWO DRIVE THROATS EACH IN AREAS A AND B,
AND BOTH ENDS OF AREA C.
M7.
GEOTEXTILE: AASHTO M 288 CLASS 2 NONWOVEN ON SIDES OF EVERY
EXCAVATION, AND ON SUBGRADE IN AREAS B AND C.
M8.
BARRIERS AND EDGE CURBS: CAST-IN-PLACE MINOR CONCRETE.
CONSTRUCTION NOTES
C1.
REMOVE TOPSOIL, EXISTING FILL AND CONCRETE FRAGMENTS TO
NATIVE SOIL WHERE THEY EXTEND BELOW DESIGN SUBGRADE.
C2.
SCARIFY TOP 8 IN. OF SUBGRADE. COMPACT TO 90% RELATIVE
COMPACTION (ASTM D1557) AT 0 TO 3% OVER OPTIMUM MOISTURE. DO
NOT EXCEED 93%.
C3.
KEEP RUBBER-TIRED EQUIPMENT OFF FINISHED SUBGRADE. SCARIFY
AND RECOMPACT AREAS SEALED BY RAIN OR TRAFFIC BEFORE PLACING
STONE.
C4.
PROOF-ROLL WITH A TRACKED MACHINE. REPLACE SOFT SPOTS WITH
NO. 2 STONE.
C5.
SUBGRADE PARALLELS FINISHED SURFACE. HOLD ONE SUBBASE
THICKNESS THROUGHOUT EACH AREA.
C6.
SET BARRIERS LEVEL ACROSS THE SLOPE, KEYED 6 IN. INTO SUBGRADE.
AREA C TOP OF BARRIER TOLERANCE: +1/2 IN., -1/4 IN. DO NOT RAISE IT
TO THE BEDDING.
C7.
LOW EDGE OF EACH AREA: EXTEND EDGE CURB 6 IN. BELOW SUBGRADE
TO SERVE AS THE BARRIER, DETAIL 8.
C8.
AREA B CELL B2: AFTER THE RISER TURN SOUTH WITH SOLID 4 IN. PVC
THROUGH THE BARRIER, 0.5% MIN. ALONG THE EAST CURB. JOIN THE B1
OUTLET OUTSIDE THE CURB.
C9.
SET AREA B OUTLET INVERTS WITHIN 1/2 IN.
C10.
KEEP SEDIMENT AND SITE RUNOFF OFF OPEN STONE AND FINISHED
PICP UNTIL UPSLOPE AREAS ARE STABILIZED.
11/18/26
AS SHOWN
```

## C-501\_Permeable\_Pavement\_Sections\_and\_Details.pdf

[Open the file](output/C-501_Permeable_Pavement_Sections_and_Details.pdf) · PDF, 1.8 MB

1 drawn or scanned page (1,846 KB).
