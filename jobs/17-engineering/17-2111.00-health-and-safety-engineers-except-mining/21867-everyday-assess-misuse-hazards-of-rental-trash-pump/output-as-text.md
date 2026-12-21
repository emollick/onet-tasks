# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MHA-2026-04\_Calculation\_Workbook.xlsx

[Open the file](output/MHA-2026-04_Calculation_Workbook.xlsx) · Excel workbook, 600 KB

**Sheet: Read me**

| MHA-2026-04  Calculation workbook |   |
|---|---|
| 2 in. trash pump 640-0200 as the homeowner flood bundle. Filed with form PS-214F under PS-214 Rev 4. |   |
| Sheet | What it does |
| Summary | Results used in the form, all linked |
| Register | The 14 scenarios, S, U, H, L and risk, and what happens if a score is one step off |
| Inputs | Lab data, reference spaces, CO levels, scoring tables, assumptions. Change a blue cell and the rest follows |
| CO mean unit | PS-214 section 7 model, mean CO rate, spaces A to E |
| CO highest unit | Same, Unit 3 |
| CO short job | Same with a shorter run, to test the result against an ordinary job |
| CO checks | Arithmetic checks, low-oxygen effect, air needed, comparison with the log |
| Pump-down | Time, fuel, hose reach, loads on wall and slab |
| Heat and handling | Blocked-pump water, hot surfaces, lifting |
| Survey U | Counts and percentages from the matching survey rows |
| Log count | Event log sorted to this use |
| Survey data | The return survey as received, two columns added at the right |
| Log data | The event log as received, columns K to Q added |
| Conventions |   |
| Blue text | Typed in: source data, assumption or judgment |
| Black text | Formula, or a label |
| The reading order | Inputs, then CO mean unit, then Summary. One minute per row in the CO sheets |
| Run time | CO sheets use whole minutes. A run time with a fraction is rounded |
| Supplementary cases | The landing case, the short job and the part-open garage door are mine, not PS-214's. They do not set any rating on their own |

**Sheet: Summary**

| MHA-2026-04  Calculation workbook, 2 in. trash pump, homeowner flood bundle |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Goes with form PS-214F, MHA-2026-04. Every number here is linked to the working sheets. |   |   |   |   |   |   |
| Overall risk level | Extreme |   |   |   |   |   |
| Carbon monoxide, mean of the three units, one full tank |   |   |   |   |   |   |
|   | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Not PS-214: pump on landing |
| Minutes to 200 ppm | 1.8046 | 1.8841 | 1.8724 | 2.3688 | 37.8459 | 5.698 |
| Minutes to 1,200 ppm | 11.3353 | 16.3267 | 11.681 | not reached | 119.525 | 39.1061 |
| Peak, ppm | 7150.13 | 2004.69 | 7400.95 | 503.118 | 1381.27 | 2441.4 |
| Peak at, min from start | 100 | 100 | 100 | 100 | 169 | 100 |
| Highest 10-min average, ppm | 7017.61 | 2002.07 | 7266.6 | 503.118 | 1380.8 | 2396.68 |
| Highest 30-min average, ppm | 6747.31 | 1992.42 | 6999.11 | 503.118 | 1377.1 | 2307.77 |
| Highest 60-min average, ppm | 6334.14 | 1952.43 | 6596.61 | 503.111 | 1364.76 | 2173.35 |
| 4-hour average, ppm | 4005.97 | 838.468 | 4339.6 | 209.633 | 908.522 | 1420.2 |
| Carbon monoxide, highest unit |   |   |   |   |   |   |
|   | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Not PS-214: pump on landing |
| Minutes to 200 ppm | 1.7015 | 1.772 | 1.7656 | 2.1973 | 36.6274 | 5.368 |
| Minutes to 1,200 ppm | 10.659 | 14.8809 | 10.9895 | not reached | 114.267 | 36.5179 |
| Peak, ppm | 7396.48 | 2122.97 | 7637.28 | 533.318 | 1409.19 | 2520.41 |
| Peak at, min from start | 96 | 96 | 96 | 96 | 166 | 96 |
| Highest 10-min average, ppm | 7254.14 | 2119.5 | 7494.81 | 533.318 | 1408.71 | 2472.85 |
| Highest 30-min average, ppm | 6964.82 | 2106.73 | 7210.24 | 533.318 | 1404.92 | 2378.02 |
| Highest 60-min average, ppm | 6524.19 | 2054.72 | 6784.33 | 533.299 | 1392.34 | 2235.74 |
| 4-hour average, ppm | 4094.35 | 853.256 | 4438.94 | 213.327 | 935.225 | 1452.51 |
| Carbon monoxide, mean unit, engine stopped when a median-depth basement is empty |   |   |   |   |   |   |
|   | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Not PS-214: pump on landing |
| Minutes to 200 ppm | 1.8046 | 1.8841 | 1.8724 | 2.3688 | 37.8459 | 5.698 |
| Minutes to 1,200 ppm | 11.3353 | 16.3267 | 11.681 | not reached | not reached | not reached |
| Peak, ppm | 3628.99 | 1781.93 | 3604.06 | 502.998 | 553.92 | 1197.24 |
| Peak at, min from start | 39 | 39 | 39 | 39 | 132 | 39 |
| Highest 10-min average, ppm | 3509.71 | 1715.33 | 3498.83 | 502.697 | 553.73 | 1161.55 |
| Highest 30-min average, ppm | 3280.06 | 1529.28 | 3298.65 | 492.25 | 552.24 | 1093.36 |
| Highest 60-min average, ppm | 2961 | 1160.94 | 3018.1 | 326.586 | 547.293 | 998.13 |
| 4-hour average, ppm | 1648.37 | 327.025 | 1806.83 | 81.7567 | 412.881 | 590.079 |
| Orange = AEGL-2 (disabling) passed. Red = AEGL-3 (life-threatening) passed. |   |   |   |   |   |   |
| Other figures used in the form |   |   |   |   |   |   |
|   | Value | Where |   |   |   |   |
| Indoor use, matching survey answers | 29 | Survey U |   |   |   |   |
| Out of | 208 | Survey U |   |   |   |   |
| Share | 0.1394 | Survey U |   |   |   |   |
| Indoor rentals at 4,000 bundles | 557.692 | Survey U |   |   |   |   |
| CO events in the log, in scope | 8 | Log count |   |   |   |   |
| People affected | 14 | Log count |   |   |   |   |
| Admitted to hospital | 5 | Log count |   |   |   |   |
| Hours to empty the reference flood | 2.3377 | Pump-down |   |   |   |   |
| Uplift against slab weight | 4.16 | Pump-down |   |   |   |   |
| Blocked pump: minute water reaches 140°F | 12.15 | Heat and handling |   |   |   |   |

**Sheet: Register**

| Scenario register, scores and how sensitive they are |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S and H are judgments, typed in blue. U comes from Survey U unless marked as an estimate. L and risk follow the PS-214 tables on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Scenario | S | U | U source | H | U + H | L | Risk | If U is one lower | If U is one higher | If H is one lower | If H is one higher | Reason for H |
| 1 | Pump run in the basement or on the basement stairs, windows shut or open | 4 | 3 | Survey | 4 | 7 | L5 | Extreme | Extreme | Extreme | Extreme | Extreme | Lab rate in spaces A and B passes 1,200 ppm well inside one tank |
| 2 | Pump in basement or on stairs, others upstairs | 4 | 3 | Survey | 4 | 7 | L5 | Extreme | Extreme | Extreme | Extreme | Extreme | Space E passes AEGL-3 within the run |
| 3 | Pump in attached garage, vehicle door closed | 4 | 3 | Survey | 4 | 7 | L5 | Extreme | Extreme | Extreme | Extreme | Extreme | Space C passes 1,200 ppm well inside one tank |
| 4 | Pump in attached garage, vehicle door open | 4 | 3 | Survey | 4 | 7 | L5 | Extreme | Extreme | Extreme | Extreme | Extreme | Space D passes AEGL-3 for 60 min with one tank |
| 5 | Steps into flood water with the power on | 4 | 4 | Survey | 2 | 6 | L4 | Extreme | High | Extreme | High | Extreme | Water has to reach something live. Common in a flooded basement |
| 6 | Fills the tank hot or running, splashes fuel on the engine | 4 | 4 | Survey | 2 | 6 | L4 | Extreme | High | Extreme | High | Extreme | Fuel has to splash. Filler is on top of the engine, 7 in. from the muffler guard |
| 7 | Deep basement emptied in one go, ground still full of water | 3 | 4 | Survey | 2 | 6 | L4 | High | High | High | High | Extreme | Wall or slab has to be weak |
| 8 | Pumps oily or sewage water to street or yard | 3 | 3 | Survey | 3 | 6 | L4 | High | High | Extreme | High | Extreme | Oil goes wherever the hose goes unless someone stops it. Scored on oil |
| 9 | Runs it blocked, opens the fill cap, hot water blows out | 3 | 4 | Survey | 2 | 6 | L4 | High | High | High | High | Extreme | Cap has to be opened while hot. The lost flow invites it |
| 10 | Moves a 106 lb pump alone, down wet stairs | 3 | 4 | Survey | 2 | 6 | L4 | High | High | High | High | Extreme | A slip or a bad lift |
| 11 | Fills or keeps the can indoors, vapor reaches a pilot light | 4 | 3 | Survey | 2 | 5 | L3 | High | High | Extreme | High | Extreme | A spill. The flame is often already there |
| 12 | Opens the cleanout with the engine running, reaches in | 4 | 2 | Survey | 3 | 5 | L3 | High | High | Extreme | High | Extreme | Nothing stops the impeller |
| 13 | Pump outdoors but by the open window, or on a porch | 4 | 4 | Estimate | 1 | 5 | L3 | High | High | High | High | Extreme | Exhaust has to be drawn in, and someone has to stay in that room |
| 14 | Water discharged toward the neighbor or back at the house | 3 | 3 | Estimate | 1 | 4 | L2 | Medium | Low | High | Medium | High | Has to run the wrong way, then find a low opening |
|   | Product level (its worst scenario) |   |   |   |   |   |   | Extreme |   |   |   |   |   |
|   | Scenarios rated Extreme |   |   |   |   |   |   | 6 |   |   |   |   |   |
|   | Scenarios rated High |   |   |   |   |   |   | 7 |   |   |   |   |   |
|   | Scenarios rated Medium |   |   |   |   |   |   | 1 |   |   |   |   |   |
|   | Scenarios rated Low |   |   |   |   |   |   | 0 |   |   |   |   |   |
|   | Scenario 7 at S4 (someone under the wall) would need H1 as well, because a person has to be there: U4 + H1 = L3, still High. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed in from a source or an assumption. Everything else in the workbook is calculated from here, from Survey data or from Log data. |   |   |   |   |   |
| Lab test LTR-2026-007, bundle set-up |   |   |   |   |   |
|   | Unit 1 | Unit 2 | Unit 3 | Source |   |
| CO rate, g/h, run 1 | 741 | 766 | 824 | Section 3 |   |
| CO rate, g/h, run 2 | 752 | 780 | 839 | Section 3 |   |
| CO rate, g/h, run 3 | 751 | 767 | 827 | Section 3 |   |
| CO rate, g/h, mean | 748 | 771 | 830 | Agrees with the report: 748, 771, 830 |   |
| Run time, full tank to stall, min | 103 | 101 | 96 | Section 2 |   |
| Flow, gpm | 131 | 129 | 124 | Section 2 |   |
| Fuel use, gal/h | 0.55 | 0.56 | 0.6 | Section 2 |   |
| Values used in the model |   |   |   |   |   |
|   | Value | Unit |   | Basis |   |
| CO rate, mean of fleet units | 783 | g/h |   | PS-214 s.7: mean of the units at the load nearest the use. Bundle set-up is that load |   |
| Run time, mean of fleet units | 100 | min |   | One full tank |   |
| CO rate, highest unit | 830 | g/h |   | Unit 3, 1,046 engine hours, dirty air filter as found |   |
| Run time, highest unit | 96 | min |   | That unit's own run time. At 100 min instead, its closed-space peaks would be under 3% higher |   |
| Mean flow | 128 | gpm |   |   |   |
| Mean fuel use | 0.57 | gal/h |   |   |   |
| 1 ppm CO | 1.145 | mg/m³ |   | PS-214 s.7 |   |
| Cubic meters in a cubic foot | 0.0283 | m³/ft³ |   | Conversion |   |
| Outdoor CO | 0 | ppm |   | PS-214 s.7, stated for the record. The sheets start from zero and add no outdoor CO |   |
| CO rate at 20.9% oxygen, Unit 2 | 771 | g/h |   | LTR-2026-007 s.3 |   |
| CO rate at 19.5% oxygen, Unit 2 | 905 | g/h |   | Same, single run |   |
| CO rate at 18.0% oxygen, Unit 2 | 1260 | g/h |   | Same, single run. Engine hunted but kept running |   |
| Lab uncertainty on CO rate | 0.06 | ± |   | LTR-2026-007 s.6 |   |
| Reference spaces, PS-214 Appendix A |   |   |   |   |   |
| Space | Volume, ft³ | Air flow, cfm |   | Notes |   |
| A. Basement, closed | 3600 | 35 |   | 3 ft of standing water taken off the volume, held constant |   |
| B. Basement, one window and the stair door open | 3600 | 200 |   |   |   |
| C. Attached garage, vehicle door closed | 3740 | 30 |   |   |   |
| D. Attached garage, vehicle door open | 3740 | 800 |   | Light wind |   |
| E. First floor above A | 11200 | 93 |   | Total out. 35 cfm comes up from A, 58 cfm from outdoors |   |
| Supplementary: pump on the stair landing, all exhaust to the first floor | 11200 | 93 |   | NOT a PS-214 space. Added because 4 homeowners used the landing and PS-214 has no space for it. Same room and air flow as E |   |
| Carbon monoxide levels, PS-214 Appendix B, ppm |   |   |   |   |   |
|   | 10 min | 30 min | 60 min | 4 h |   |
| AEGL-2 (disabling, or unable to escape) | 420 | 150 | 83 | 33 |   |
| AEGL-3 (life-threatening or death) | 1700 | 600 | 330 | 150 |   |
| NIOSH ceiling | 200 |   |   |   |   |
| NIOSH IDLH (immediately dangerous to life or health) | 1200 |   |   |   |   |
| Reference flood and product |   |   |   |   |   |
|   | Value | Unit |   | Basis |   |
| Basement floor area | 800 | ft² |   | PS-214 App. A |   |
| Water depth at start | 3 | ft |   | PS-214 App. A |   |
| Gallons in a cubic foot | 7.4805 | gal/ft³ |   | Conversion |   |
| Fuel tank | 0.95 | gal |   | CS-0200 |   |
| Fuel can in the bundle | 2.5 | gal |   | Bundle proposal, 11 Feb 2026 |   |
| Share of depth to take out per day | 0.3333 | per day |   | PS-214 App. A, usual emergency-management advice |   |
| Weight of water | 62.4 | lb/ft³ |   | Handbook |   |
| Floor slab thickness | 4 | in. |   | ASSUMPTION, usual for older houses |   |
| Weight of concrete | 150 | lb/ft³ |   | Handbook |   |
| Bundles planned, first 12 months | 4000 | rentals |   | Bundle proposal |   |
| Pump weight, dry | 106 | lb |   | CS-0200 |   |
| Pump weight, fuel and water in | 117 | lb |   | CS-0200 |   |
| NIOSH lifting equation load constant | 51 | lb |   | Handbook. The most NIOSH recommends for one person in ideal conditions |   |
| Gasoline autoignition temperature, about | 536 | °F |   | Handbook value, not from the folder. Published values vary with the blend |   |
| Suction hose | 15 | ft |   | CS-0200 and proposal |   |
| Lift in the lab set-up | 10 | ft |   | LTR-2026-007 s.1 |   |
| Scoring tables, PS-214 sections 4 and 5 |   |   |   |   |   |
| U: share of rentals, lower limit | U score |   |   |   |   |

… (17 more rows in the original file)

**Sheet: CO mean unit**

| Carbon monoxide model: mean unit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean CO rate of the three fleet units, one full tank, carried to 4 hours. This is the PS-214 section 7 base case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CO rate, g/h | 783 |   | Well-mixed room: V dC/dt = source + CO carried in − Q C. Each row moves the room on one minute with the exact solution, so the step size adds no error. |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine stops at, min | 100 |   | First floor E gets no source of its own, only the 35 cfm that leaves basement A, at A's concentration. |   |   |   |   |   |   |   |   |   |   |   |   |
| CO released, ppm·m³ per min | 11397.4 |   | The closed-space results are low: the model leaves out the extra CO made as the engine uses up the oxygen (see CO checks). |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Suppl. Pump on landing, exhaust to first floor |   |   |   |   |   |   |   |   |   |
| Volume, m³ | 101.941 | 101.941 | 105.905 | 105.905 | 317.149 | 317.149 |   |   |   |   |   |   |   |   |   |
| Air flow, m³/min | 0.9911 | 5.6634 | 0.8495 | 22.6535 | 2.6335 | 2.6335 |   |   |   |   |   |   |   |   |   |
| Air changes, per min | 0.0097 | 0.0556 | 0.008 | 0.2139 | 0.0083 | 0.0083 |   |   |   |   |   |   |   |   |   |
| Level it climbs towards, ppm | 11499.8 | 2012.47 | 13416.5 | 503.118 | from A | 4327.9 |   |   |   |   |   |   |   |   |   |
| Share left after 1 min | 0.9903 | 0.946 | 0.992 | 0.8074 | 0.9917 | 0.9917 |   |   |   |   |   |   |   |   |   |
| Air from A into E, per min of E volume |   |   |   |   | 0.0031 |   |   |   |   |   |   |   |   |   |   |
| Result | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Suppl. Pump on landing, exhaust to first floor |   |   |   |   |   |   |   |   |   |
| Minutes to 200 ppm | 1.8046 | 1.8841 | 1.8724 | 2.3688 | 37.8459 | 5.698 |   |   |   |   |   |   |   |   |   |
| Minutes to 1,200 ppm | 11.3353 | 16.3267 | 11.681 | not reached | 119.525 | 39.1061 |   |   |   |   |   |   |   |   |   |
| Peak, ppm | 7150.13 | 2004.69 | 7400.95 | 503.118 | 1381.27 | 2441.4 |   |   |   |   |   |   |   |   |   |
| Peak at, min from start | 100 | 100 | 100 | 100 | 169 | 100 |   |   |   |   |   |   |   |   |   |
| Highest 10-min average, ppm | 7017.61 | 2002.07 | 7266.6 | 503.118 | 1380.8 | 2396.68 |   |   |   |   |   |   |   |   |   |
| Highest 30-min average, ppm | 6747.31 | 1992.42 | 6999.11 | 503.118 | 1377.1 | 2307.77 |   |   |   |   |   |   |   |   |   |
| Highest 60-min average, ppm | 6334.14 | 1952.43 | 6596.61 | 503.111 | 1364.76 | 2173.35 |   |   |   |   |   |   |   |   |   |
| 4-hour average, ppm | 4005.97 | 838.468 | 4339.6 | 209.633 | 908.522 | 1420.2 |   |   |   |   |   |   |   |   |   |
| A to D and the landing: minutes to a level come from the formula for the curve. E has no simple formula, so it is read off the table between two minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Orange cell = AEGL-2 (disabling) passed. Red cell = AEGL-3 (life-threatening) passed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Concentration, ppm |   |   |   |   |   | Running total, ppm·min |   |   |   |   |   | Average of last 10 min, ppm |   |
| Minute | Engine on | A | B | C | D | E | Landing | A | B | C | D | E | Landing | A | B |
| 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 1 | 1 | 111.262 | 108.755 | 107.188 | 96.8875 | 0.1736 | 35.7882 | 55.6312 | 54.3776 | 53.5942 | 48.4437 | 0.0868 | 17.8941 |   |   |
| 2 | 1 | 221.448 | 211.633 | 213.52 | 175.117 | 0.6904 | 71.2805 | 221.986 | 214.572 | 213.949 | 184.446 | 0.5189 | 71.4285 |   |   |
| 3 | 1 | 330.568 | 308.951 | 319.003 | 238.281 | 1.5442 | 106.479 | 497.995 | 474.864 | 480.21 | 391.145 | 1.6362 | 160.308 |   |   |
| 4 | 1 | 438.632 | 401.011 | 423.643 | 289.282 | 2.7288 | 141.387 | 882.595 | 829.845 | 851.533 | 654.927 | 3.7727 | 284.242 |   |   |
| 5 | 1 | 545.651 | 488.095 | 527.447 | 330.461 | 4.2383 | 176.006 | 1374.74 | 1274.4 | 1327.08 | 964.799 | 7.2563 | 442.938 |   |   |
| 6 | 1 | 651.634 | 570.473 | 630.421 | 363.711 | 6.0668 | 210.339 | 1973.38 | 1803.68 | 1906.01 | 1311.88 | 12.4088 | 636.111 |   |   |
| 7 | 1 | 756.591 | 648.4 | 732.573 | 390.557 | 8.2084 | 244.388 | 2677.49 | 2413.12 | 2587.51 | 1689.02 | 19.5464 | 863.474 |   |   |
| 8 | 1 | 860.534 | 722.115 | 833.909 | 412.233 | 10.6573 | 278.155 | 3486.05 | 3098.38 | 3370.75 | 2090.41 | 28.9792 | 1124.75 |   |   |
| 9 | 1 | 963.47 | 791.847 | 934.435 | 429.735 | 13.4078 | 311.643 | 4398.06 | 3855.36 | 4254.92 | 2511.4 | 41.0118 | 1419.64 |   |   |
| 10 | 1 | 1065.41 | 857.81 | 1034.16 | 443.867 | 16.4544 | 344.854 | 5412.5 | 4680.18 | 5239.22 | 2948.2 | 55.9429 | 1747.89 | 541.25 | 468.019 |
| 11 | 1 | 1166.37 | 920.208 | 1133.08 | 455.277 | 19.7915 | 377.791 | 6528.38 | 5569.19 | 6322.84 | 3397.77 | 74.0659 | 2109.22 | 647.275 | 551.482 |
| 12 | 1 | 1266.34 | 979.235 | 1231.22 | 464.49 | 23.4137 | 410.455 | 7744.74 | 6518.92 | 7504.99 | 3857.65 | 95.6685 | 2503.34 | 752.275 | 630.434 |
| 13 | 1 | 1365.35 | 1035.07 | 1328.57 | 471.929 | 27.3156 | 442.849 | 9060.59 | 7526.07 | 8784.89 | 4325.86 | 121.033 | 2929.99 | 856.259 | 705.12 |
| 14 | 1 | 1463.41 | 1087.89 | 1425.15 | 477.935 | 31.4918 | 474.976 | 10475 | 8587.55 | 10161.7 | 4800.8 | 150.437 | 3388.9 | 959.237 | 775.771 |
| 15 | 1 | 1560.51 | 1137.86 | 1520.95 | 482.785 | 35.9371 | 506.836 | 11986.9 | 9700.42 | 11634.8 | 5281.16 | 184.151 | 3879.81 | 1061.22 | 842.603 |
| 16 | 1 | 1656.67 | 1185.12 | 1615.99 | 486.701 | 40.6465 | 538.433 | 13595.5 | 10861.9 | 13203.3 | 5765.9 | 222.443 | 4402.45 | 1162.21 | 905.823 |
| 17 | 1 | 1751.91 | 1229.83 | 1710.26 | 489.862 | 45.6146 | 569.769 | 15299.8 | 12069.4 | 14866.4 | 6254.18 | 265.574 | 4956.55 | 1262.23 | 965.627 |
| 18 | 1 | 1846.22 | 1272.13 | 1803.79 | 492.415 | 50.8367 | 600.846 | 17098.9 | 13320.4 | 16623.4 | 6745.32 | 313.799 | 5541.85 | 1361.28 | 1022.2 |
| 19 | 1 | 1939.62 | 1312.13 | 1896.57 | 494.476 | 56.3076 | 631.665 | 18991.8 | 14612.5 | 18473.6 | 7238.76 | 367.372 | 6158.11 | 1459.37 | 1075.71 |
| 20 | 1 | 2032.12 | 1349.98 | 1988.6 | 496.14 | 62.0226 | 662.23 | 20977.7 | 15943.6 | 20416.2 | 7734.07 | 426.537 | 6805.06 | 1556.52 | 1126.34 |
| 21 | 1 | 2123.72 | 1385.78 | 2079.9 | 497.484 | 67.9767 | 692.543 | 23055.6 | 17311.4 | 22450.4 | 8230.89 | 491.536 | 7482.44 | 1652.72 | 1174.22 |
| 22 | 1 | 2214.43 | 1419.65 | 2170.47 | 498.569 | 74.1653 | 722.604 | 25224.6 | 18714.2 | 24575.6 | 8728.91 | 562.607 | 8190.02 | 1747.99 | 1219.52 |
| 23 | 1 | 2304.27 | 1451.69 | 2260.32 | 499.445 | 80.5837 | 752.417 | 27484 | 20149.8 | 26791 | 9227.92 | 639.982 | 8927.53 | 1842.34 | 1262.38 |
| 24 | 1 | 2393.24 | 1481.99 | 2349.45 | 500.153 | 87.2272 | 781.983 | 29832.8 | 21616.7 | 29095.9 | 9727.72 | 723.887 | 9694.73 | 1935.78 | 1302.91 |
| 25 | 1 | 2481.35 | 1510.66 | 2437.87 | 500.724 | 94.0914 | 811.305 | 32270 | 23113 | 31489.6 | 10228.2 | 814.547 | 10491.4 | 2028.31 | 1341.26 |
| 26 | 1 | 2568.6 | 1537.78 | 2525.58 | 501.185 | 101.172 | 840.385 | 34795 | 24637.2 | 33971.3 | 10729.1 | 912.178 | 11317.2 | 2119.95 | 1377.53 |
| 27 | 1 | 2655.01 | 1563.43 | 2612.59 | 501.557 | 108.463 | 869.223 | 37406.8 | 26187.8 | 36540.4 | 11230.5 | 1017 | 12172 | 2210.7 | 1411.84 |
| 28 | 1 | 2740.59 | 1587.7 | 2698.91 | 501.858 | 115.963 | 897.824 | 40104.6 | 27763.4 | 39196.1 | 11732.2 | 1129.21 | 13055.5 | 2300.58 | 1444.3 |
| 29 | 1 | 2825.33 | 1610.65 | 2784.53 | 502.101 | 123.665 | 926.188 | 42887.6 | 29362.5 | 41937.8 | 12234.2 | 1249.02 | 13967.6 | 2389.58 | 1475 |
| 30 | 1 | 2909.26 | 1632.37 | 2869.48 | 502.297 | 131.566 | 954.317 | 45754.9 | 30984.1 | 44764.8 | 12736.4 | 1376.64 | 14907.8 | 2477.72 | 1504.05 |
| 31 | 1 | 2992.38 | 1652.91 | 2953.74 | 502.455 | 139.661 | 982.214 | 48705.7 | 32626.7 | 47676.4 | 13238.7 | 1512.25 | 15876.1 | 2565.01 | 1531.53 |
| 32 | 1 | 3074.69 | 1672.34 | 3037.33 | 502.583 | 147.947 | 1009.88 | 51739.2 | 34289.3 | 50672 | 13741.3 | 1656.06 | 16872.1 | 2651.46 | 1557.52 |
| 33 | 1 | 3156.2 | 1690.72 | 3120.25 | 502.686 | 156.42 | 1037.32 | 54854.7 | 35970.8 | 53750.8 | 14243.9 | 1808.24 | 17895.7 | 2737.07 | 1582.1 |
| 34 | 1 | 3236.93 | 1708.11 | 3202.51 | 502.769 | 165.075 | 1064.53 | 58051.2 | 37670.3 | 56912.1 | 14746.6 | 1968.99 | 18946.6 | 2821.85 | 1605.36 |

… (206 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: CO highest unit**

| Carbon monoxide model: highest unit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Repeat with the highest unit (Unit 3), as PS-214 section 7 asks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CO rate, g/h | 830 |   | Well-mixed room: V dC/dt = source + CO carried in − Q C. Each row moves the room on one minute with the exact solution, so the step size adds no error. |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine stops at, min | 96 |   | First floor E gets no source of its own, only the 35 cfm that leaves basement A, at A's concentration. |   |   |   |   |   |   |   |   |   |   |   |   |
| CO released, ppm·m³ per min | 12081.5 |   | The closed-space results are low: the model leaves out the extra CO made as the engine uses up the oxygen (see CO checks). |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Suppl. Pump on landing, exhaust to first floor |   |   |   |   |   |   |   |   |   |
| Volume, m³ | 101.941 | 101.941 | 105.905 | 105.905 | 317.149 | 317.149 |   |   |   |   |   |   |   |   |   |
| Air flow, m³/min | 0.9911 | 5.6634 | 0.8495 | 22.6535 | 2.6335 | 2.6335 |   |   |   |   |   |   |   |   |   |
| Air changes, per min | 0.0097 | 0.0556 | 0.008 | 0.2139 | 0.0083 | 0.0083 |   |   |   |   |   |   |   |   |   |
| Level it climbs towards, ppm | 12190.1 | 2133.27 | 14221.8 | 533.318 | from A | 4587.68 |   |   |   |   |   |   |   |   |   |
| Share left after 1 min | 0.9903 | 0.946 | 0.992 | 0.8074 | 0.9917 | 0.9917 |   |   |   |   |   |   |   |   |   |
| Air from A into E, per min of E volume |   |   |   |   | 0.0031 |   |   |   |   |   |   |   |   |   |   |
| Result | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Suppl. Pump on landing, exhaust to first floor |   |   |   |   |   |   |   |   |   |
| Minutes to 200 ppm | 1.7015 | 1.772 | 1.7656 | 2.1973 | 36.6274 | 5.368 |   |   |   |   |   |   |   |   |   |
| Minutes to 1,200 ppm | 10.659 | 14.8809 | 10.9895 | not reached | 114.267 | 36.5179 |   |   |   |   |   |   |   |   |   |
| Peak, ppm | 7396.48 | 2122.97 | 7637.28 | 533.318 | 1409.19 | 2520.41 |   |   |   |   |   |   |   |   |   |
| Peak at, min from start | 96 | 96 | 96 | 96 | 166 | 96 |   |   |   |   |   |   |   |   |   |
| Highest 10-min average, ppm | 7254.14 | 2119.5 | 7494.81 | 533.318 | 1408.71 | 2472.85 |   |   |   |   |   |   |   |   |   |
| Highest 30-min average, ppm | 6964.82 | 2106.73 | 7210.24 | 533.318 | 1404.92 | 2378.02 |   |   |   |   |   |   |   |   |   |
| Highest 60-min average, ppm | 6524.19 | 2054.72 | 6784.33 | 533.299 | 1392.34 | 2235.74 |   |   |   |   |   |   |   |   |   |
| 4-hour average, ppm | 4094.35 | 853.256 | 4438.94 | 213.327 | 935.225 | 1452.51 |   |   |   |   |   |   |   |   |   |
| A to D and the landing: minutes to a level come from the formula for the curve. E has no simple formula, so it is read off the table between two minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Orange cell = AEGL-2 (disabling) passed. Red cell = AEGL-3 (life-threatening) passed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Concentration, ppm |   |   |   |   |   | Running total, ppm·min |   |   |   |   |   | Average of last 10 min, ppm |   |
| Minute | Engine on | A | B | C | D | E | Landing | A | B | C | D | E | Landing | A | B |
| 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 1 | 1 | 117.941 | 115.283 | 113.623 | 102.703 | 0.1841 | 37.9364 | 58.9705 | 57.6416 | 56.8112 | 51.3516 | 0.092 | 18.9682 |   |   |
| 2 | 1 | 234.741 | 224.337 | 226.337 | 185.628 | 0.7319 | 75.5592 | 235.311 | 227.451 | 226.791 | 195.517 | 0.55 | 75.716 |   |   |
| 3 | 1 | 350.411 | 327.496 | 338.151 | 252.584 | 1.6369 | 112.871 | 527.887 | 503.368 | 509.035 | 414.624 | 1.7344 | 169.931 |   |   |
| 4 | 1 | 464.961 | 425.082 | 449.072 | 306.646 | 2.8926 | 149.874 | 935.573 | 879.657 | 902.647 | 694.239 | 3.9991 | 301.303 |   |   |
| 5 | 1 | 578.404 | 517.393 | 559.107 | 350.298 | 4.4927 | 186.571 | 1457.26 | 1350.89 | 1406.74 | 1022.71 | 7.6918 | 469.526 |   |   |
| 6 | 1 | 690.748 | 604.716 | 668.263 | 385.543 | 6.431 | 222.965 | 2091.83 | 1911.95 | 2020.42 | 1390.63 | 13.1537 | 674.294 |   |   |
| 7 | 1 | 802.006 | 687.32 | 776.546 | 414 | 8.7011 | 259.057 | 2838.21 | 2557.97 | 2742.83 | 1790.4 | 20.7197 | 915.305 |   |   |
| 8 | 1 | 912.188 | 765.46 | 883.964 | 436.978 | 11.297 | 294.852 | 3695.31 | 3284.36 | 3573.08 | 2215.89 | 30.7187 | 1192.26 |   |   |
| 9 | 1 | 1021.3 | 839.378 | 990.525 | 455.531 | 14.2126 | 330.35 | 4662.05 | 4086.78 | 4510.33 | 2662.15 | 43.4735 | 1504.86 |   |   |
| 10 | 1 | 1129.36 | 909.3 | 1096.23 | 470.51 | 17.4421 | 365.555 | 5737.38 | 4961.12 | 5553.7 | 3125.17 | 59.3009 | 1852.81 | 573.738 | 496.111 |
| 11 | 1 | 1236.38 | 975.444 | 1201.1 | 482.606 | 20.9795 | 400.468 | 6920.25 | 5903.49 | 6702.37 | 3601.72 | 78.5117 | 2235.82 | 686.128 | 584.585 |
| 12 | 1 | 1342.36 | 1038.01 | 1305.12 | 492.372 | 24.8191 | 435.093 | 8209.62 | 6910.22 | 7955.48 | 4089.21 | 101.411 | 2653.6 | 797.431 | 668.277 |
| 13 | 1 | 1447.31 | 1097.2 | 1408.32 | 500.257 | 28.9552 | 469.432 | 9604.45 | 7977.83 | 9312.2 | 4585.53 | 128.298 | 3105.87 | 907.657 | 747.446 |
| 14 | 1 | 1551.25 | 1153.19 | 1510.69 | 506.624 | 33.3821 | 503.486 | 11103.7 | 9103.02 | 10771.7 | 5088.97 | 159.467 | 3592.33 | 1016.82 | 822.337 |
| 15 | 1 | 1654.18 | 1206.16 | 1612.24 | 511.764 | 38.0943 | 537.259 | 12706.4 | 10282.7 | 12333.2 | 5598.16 | 195.205 | 4112.7 | 1124.92 | 893.18 |
| 16 | 1 | 1756.12 | 1256.26 | 1712.99 | 515.915 | 43.0863 | 570.753 | 14411.6 | 11513.9 | 13995.8 | 6112 | 235.795 | 4666.7 | 1231.98 | 960.196 |
| 17 | 1 | 1857.07 | 1303.65 | 1812.92 | 519.266 | 48.3527 | 603.97 | 16218.2 | 12793.9 | 15758.7 | 6629.59 | 281.515 | 5254.07 | 1338 | 1023.59 |
| 18 | 1 | 1957.04 | 1348.49 | 1912.06 | 521.972 | 53.8882 | 636.912 | 18125.2 | 14119.9 | 17621.2 | 7150.21 | 332.635 | 5874.51 | 1442.99 | 1083.56 |
| 19 | 1 | 2056.05 | 1390.9 | 2010.41 | 524.157 | 59.6875 | 669.582 | 20131.8 | 15489.6 | 19582.5 | 7673.28 | 389.423 | 6527.75 | 1546.97 | 1140.28 |
| 20 | 1 | 2154.09 | 1431.01 | 2107.97 | 525.922 | 65.7455 | 701.981 | 22236.9 | 16900.6 | 21641.7 | 8198.32 | 452.14 | 7213.53 | 1649.95 | 1193.95 |
| 21 | 1 | 2251.19 | 1468.96 | 2204.75 | 527.346 | 72.0571 | 734.113 | 24439.5 | 18350.6 | 23798 | 8724.95 | 521.041 | 7931.58 | 1751.92 | 1244.71 |
| 22 | 1 | 2347.36 | 1504.86 | 2300.76 | 528.496 | 78.6172 | 765.979 | 26738.8 | 19837.5 | 26050.8 | 9252.87 | 596.378 | 8681.63 | 1852.92 | 1292.73 |
| 23 | 1 | 2442.59 | 1538.82 | 2396 | 529.425 | 85.4208 | 797.581 | 29133.7 | 21359.3 | 28399.1 | 9781.83 | 678.397 | 9463.41 | 1952.93 | 1338.15 |
| 24 | 1 | 2536.89 | 1570.95 | 2490.48 | 530.174 | 92.4631 | 828.922 | 31623.5 | 22914.2 | 30842.4 | 10311.6 | 767.339 | 10276.7 | 2051.97 | 1381.12 |
| 25 | 1 | 2630.29 | 1601.34 | 2584.2 | 530.78 | 99.7392 | 860.004 | 34207.1 | 24500.4 | 33379.7 | 10842.1 | 863.44 | 11121.1 | 2150.06 | 1421.77 |
| 26 | 1 | 2722.78 | 1630.08 | 2677.18 | 531.269 | 107.245 | 890.829 | 36883.6 | 26116.1 | 36010.4 | 11373.1 | 966.932 | 11996.5 | 2247.2 | 1460.22 |
| 27 | 1 | 2814.38 | 1657.28 | 2769.41 | 531.663 | 114.974 | 921.399 | 39652.2 | 27759.7 | 38733.7 | 11904.6 | 1078.04 | 12902.7 | 2343.4 | 1496.59 |
| 28 | 1 | 2905.09 | 1683 | 2860.91 | 531.982 | 122.923 | 951.716 | 42511.9 | 29429.9 | 41548.9 | 12436.4 | 1196.99 | 13839.2 | 2438.67 | 1531 |
| 29 | 1 | 2994.93 | 1707.33 | 2951.68 | 532.239 | 131.088 | 981.783 | 45461.9 | 31125 | 44455.2 | 12968.5 | 1324 | 14806 | 2533.02 | 1563.54 |
| 30 | 1 | 3083.89 | 1730.35 | 3041.72 | 532.447 | 139.463 | 1011.6 | 48501.3 | 32843.9 | 47451.9 | 13500.9 | 1459.27 | 15802.7 | 2626.45 | 1594.33 |
| 31 | 1 | 3171.99 | 1752.12 | 3131.04 | 532.615 | 148.045 | 1041.17 | 51629.3 | 34585.1 | 50538.2 | 14033.4 | 1603.03 | 16829 | 2718.98 | 1623.46 |
| 32 | 1 | 3259.25 | 1772.72 | 3219.65 | 532.75 | 156.828 | 1070.5 | 54844.9 | 36347.5 | 53713.6 | 14566.1 | 1755.46 | 17884.9 | 2810.61 | 1651.01 |
| 33 | 1 | 3345.65 | 1792.21 | 3307.55 | 532.86 | 165.809 | 1099.58 | 58147.4 | 38130 | 56977.2 | 15098.9 | 1916.78 | 18969.9 | 2901.36 | 1677.07 |
| 34 | 1 | 3431.22 | 1810.64 | 3394.74 | 532.948 | 174.983 | 1128.43 | 61535.8 | 39931.4 | 60328.3 | 15631.8 | 2087.18 | 20083.9 | 2991.23 | 1701.72 |

… (206 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: CO short job**

| Carbon monoxide model: short job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extra run, not asked for by PS-214: mean CO rate, engine stopped once a basement with the median survey water depth is empty. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CO rate, g/h | 783 |   | Well-mixed room: V dC/dt = source + CO carried in − Q C. Each row moves the room on one minute with the exact solution, so the step size adds no error. |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine stops at, min | 39 |   | First floor E gets no source of its own, only the 35 cfm that leaves basement A, at A's concentration. |   |   |   |   |   |   |   |   |   |   |   |   |
| CO released, ppm·m³ per min | 11397.4 |   | The closed-space results are low: the model leaves out the extra CO made as the engine uses up the oxygen (see CO checks). |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Suppl. Pump on landing, exhaust to first floor |   |   |   |   |   |   |   |   |   |
| Volume, m³ | 101.941 | 101.941 | 105.905 | 105.905 | 317.149 | 317.149 |   |   |   |   |   |   |   |   |   |
| Air flow, m³/min | 0.9911 | 5.6634 | 0.8495 | 22.6535 | 2.6335 | 2.6335 |   |   |   |   |   |   |   |   |   |
| Air changes, per min | 0.0097 | 0.0556 | 0.008 | 0.2139 | 0.0083 | 0.0083 |   |   |   |   |   |   |   |   |   |
| Level it climbs towards, ppm | 11499.8 | 2012.47 | 13416.5 | 503.118 | from A | 4327.9 |   |   |   |   |   |   |   |   |   |
| Share left after 1 min | 0.9903 | 0.946 | 0.992 | 0.8074 | 0.9917 | 0.9917 |   |   |   |   |   |   |   |   |   |
| Air from A into E, per min of E volume |   |   |   |   | 0.0031 |   |   |   |   |   |   |   |   |   |   |
| Result | A. Basement, closed | B. Basement, window and stair door open | C. Garage, door closed | D. Garage, door open | E. First floor above A | Suppl. Pump on landing, exhaust to first floor |   |   |   |   |   |   |   |   |   |
| Minutes to 200 ppm | 1.8046 | 1.8841 | 1.8724 | 2.3688 | 37.8459 | 5.698 |   |   |   |   |   |   |   |   |   |
| Minutes to 1,200 ppm | 11.3353 | 16.3267 | 11.681 | not reached | not reached | not reached |   |   |   |   |   |   |   |   |   |
| Peak, ppm | 3628.99 | 1781.93 | 3604.06 | 502.998 | 553.92 | 1197.24 |   |   |   |   |   |   |   |   |   |
| Peak at, min from start | 39 | 39 | 39 | 39 | 132 | 39 |   |   |   |   |   |   |   |   |   |
| Highest 10-min average, ppm | 3509.71 | 1715.33 | 3498.83 | 502.697 | 553.73 | 1161.55 |   |   |   |   |   |   |   |   |   |
| Highest 30-min average, ppm | 3280.06 | 1529.28 | 3298.65 | 492.25 | 552.24 | 1093.36 |   |   |   |   |   |   |   |   |   |
| Highest 60-min average, ppm | 2961 | 1160.94 | 3018.1 | 326.586 | 547.293 | 998.13 |   |   |   |   |   |   |   |   |   |
| 4-hour average, ppm | 1648.37 | 327.025 | 1806.83 | 81.7567 | 412.881 | 590.079 |   |   |   |   |   |   |   |   |   |
| A to D and the landing: minutes to a level come from the formula for the curve. E has no simple formula, so it is read off the table between two minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Orange cell = AEGL-2 (disabling) passed. Red cell = AEGL-3 (life-threatening) passed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Concentration, ppm |   |   |   |   |   | Running total, ppm·min |   |   |   |   |   | Average of last 10 min, ppm |   |
| Minute | Engine on | A | B | C | D | E | Landing | A | B | C | D | E | Landing | A | B |
| 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| 1 | 1 | 111.262 | 108.755 | 107.188 | 96.8875 | 0.1736 | 35.7882 | 55.6312 | 54.3776 | 53.5942 | 48.4437 | 0.0868 | 17.8941 |   |   |
| 2 | 1 | 221.448 | 211.633 | 213.52 | 175.117 | 0.6904 | 71.2805 | 221.986 | 214.572 | 213.949 | 184.446 | 0.5189 | 71.4285 |   |   |
| 3 | 1 | 330.568 | 308.951 | 319.003 | 238.281 | 1.5442 | 106.479 | 497.995 | 474.864 | 480.21 | 391.145 | 1.6362 | 160.308 |   |   |
| 4 | 1 | 438.632 | 401.011 | 423.643 | 289.282 | 2.7288 | 141.387 | 882.595 | 829.845 | 851.533 | 654.927 | 3.7727 | 284.242 |   |   |
| 5 | 1 | 545.651 | 488.095 | 527.447 | 330.461 | 4.2383 | 176.006 | 1374.74 | 1274.4 | 1327.08 | 964.799 | 7.2563 | 442.938 |   |   |
| 6 | 1 | 651.634 | 570.473 | 630.421 | 363.711 | 6.0668 | 210.339 | 1973.38 | 1803.68 | 1906.01 | 1311.88 | 12.4088 | 636.111 |   |   |
| 7 | 1 | 756.591 | 648.4 | 732.573 | 390.557 | 8.2084 | 244.388 | 2677.49 | 2413.12 | 2587.51 | 1689.02 | 19.5464 | 863.474 |   |   |
| 8 | 1 | 860.534 | 722.115 | 833.909 | 412.233 | 10.6573 | 278.155 | 3486.05 | 3098.38 | 3370.75 | 2090.41 | 28.9792 | 1124.75 |   |   |
| 9 | 1 | 963.47 | 791.847 | 934.435 | 429.735 | 13.4078 | 311.643 | 4398.06 | 3855.36 | 4254.92 | 2511.4 | 41.0118 | 1419.64 |   |   |
| 10 | 1 | 1065.41 | 857.81 | 1034.16 | 443.867 | 16.4544 | 344.854 | 5412.5 | 4680.18 | 5239.22 | 2948.2 | 55.9429 | 1747.89 | 541.25 | 468.019 |
| 11 | 1 | 1166.37 | 920.208 | 1133.08 | 455.277 | 19.7915 | 377.791 | 6528.38 | 5569.19 | 6322.84 | 3397.77 | 74.0659 | 2109.22 | 647.275 | 551.482 |
| 12 | 1 | 1266.34 | 979.235 | 1231.22 | 464.49 | 23.4137 | 410.455 | 7744.74 | 6518.92 | 7504.99 | 3857.65 | 95.6685 | 2503.34 | 752.275 | 630.434 |
| 13 | 1 | 1365.35 | 1035.07 | 1328.57 | 471.929 | 27.3156 | 442.849 | 9060.59 | 7526.07 | 8784.89 | 4325.86 | 121.033 | 2929.99 | 856.259 | 705.12 |
| 14 | 1 | 1463.41 | 1087.89 | 1425.15 | 477.935 | 31.4918 | 474.976 | 10475 | 8587.55 | 10161.7 | 4800.8 | 150.437 | 3388.9 | 959.237 | 775.771 |
| 15 | 1 | 1560.51 | 1137.86 | 1520.95 | 482.785 | 35.9371 | 506.836 | 11986.9 | 9700.42 | 11634.8 | 5281.16 | 184.151 | 3879.81 | 1061.22 | 842.603 |
| 16 | 1 | 1656.67 | 1185.12 | 1615.99 | 486.701 | 40.6465 | 538.433 | 13595.5 | 10861.9 | 13203.3 | 5765.9 | 222.443 | 4402.45 | 1162.21 | 905.823 |
| 17 | 1 | 1751.91 | 1229.83 | 1710.26 | 489.862 | 45.6146 | 569.769 | 15299.8 | 12069.4 | 14866.4 | 6254.18 | 265.574 | 4956.55 | 1262.23 | 965.627 |
| 18 | 1 | 1846.22 | 1272.13 | 1803.79 | 492.415 | 50.8367 | 600.846 | 17098.9 | 13320.4 | 16623.4 | 6745.32 | 313.799 | 5541.85 | 1361.28 | 1022.2 |
| 19 | 1 | 1939.62 | 1312.13 | 1896.57 | 494.476 | 56.3076 | 631.665 | 18991.8 | 14612.5 | 18473.6 | 7238.76 | 367.372 | 6158.11 | 1459.37 | 1075.71 |
| 20 | 1 | 2032.12 | 1349.98 | 1988.6 | 496.14 | 62.0226 | 662.23 | 20977.7 | 15943.6 | 20416.2 | 7734.07 | 426.537 | 6805.06 | 1556.52 | 1126.34 |
| 21 | 1 | 2123.72 | 1385.78 | 2079.9 | 497.484 | 67.9767 | 692.543 | 23055.6 | 17311.4 | 22450.4 | 8230.89 | 491.536 | 7482.44 | 1652.72 | 1174.22 |
| 22 | 1 | 2214.43 | 1419.65 | 2170.47 | 498.569 | 74.1653 | 722.604 | 25224.6 | 18714.2 | 24575.6 | 8728.91 | 562.607 | 8190.02 | 1747.99 | 1219.52 |
| 23 | 1 | 2304.27 | 1451.69 | 2260.32 | 499.445 | 80.5837 | 752.417 | 27484 | 20149.8 | 26791 | 9227.92 | 639.982 | 8927.53 | 1842.34 | 1262.38 |
| 24 | 1 | 2393.24 | 1481.99 | 2349.45 | 500.153 | 87.2272 | 781.983 | 29832.8 | 21616.7 | 29095.9 | 9727.72 | 723.887 | 9694.73 | 1935.78 | 1302.91 |
| 25 | 1 | 2481.35 | 1510.66 | 2437.87 | 500.724 | 94.0914 | 811.305 | 32270 | 23113 | 31489.6 | 10228.2 | 814.547 | 10491.4 | 2028.31 | 1341.26 |
| 26 | 1 | 2568.6 | 1537.78 | 2525.58 | 501.185 | 101.172 | 840.385 | 34795 | 24637.2 | 33971.3 | 10729.1 | 912.178 | 11317.2 | 2119.95 | 1377.53 |
| 27 | 1 | 2655.01 | 1563.43 | 2612.59 | 501.557 | 108.463 | 869.223 | 37406.8 | 26187.8 | 36540.4 | 11230.5 | 1017 | 12172 | 2210.7 | 1411.84 |
| 28 | 1 | 2740.59 | 1587.7 | 2698.91 | 501.858 | 115.963 | 897.824 | 40104.6 | 27763.4 | 39196.1 | 11732.2 | 1129.21 | 13055.5 | 2300.58 | 1444.3 |
| 29 | 1 | 2825.33 | 1610.65 | 2784.53 | 502.101 | 123.665 | 926.188 | 42887.6 | 29362.5 | 41937.8 | 12234.2 | 1249.02 | 13967.6 | 2389.58 | 1475 |
| 30 | 1 | 2909.26 | 1632.37 | 2869.48 | 502.297 | 131.566 | 954.317 | 45754.9 | 30984.1 | 44764.8 | 12736.4 | 1376.64 | 14907.8 | 2477.72 | 1504.05 |
| 31 | 1 | 2992.38 | 1652.91 | 2953.74 | 502.455 | 139.661 | 982.214 | 48705.7 | 32626.7 | 47676.4 | 13238.7 | 1512.25 | 15876.1 | 2565.01 | 1531.53 |
| 32 | 1 | 3074.69 | 1672.34 | 3037.33 | 502.583 | 147.947 | 1009.88 | 51739.2 | 34289.3 | 50672 | 13741.3 | 1656.06 | 16872.1 | 2651.46 | 1557.52 |
| 33 | 1 | 3156.2 | 1690.72 | 3120.25 | 502.686 | 156.42 | 1037.32 | 54854.7 | 35970.8 | 53750.8 | 14243.9 | 1808.24 | 17895.7 | 2737.07 | 1582.1 |
| 34 | 1 | 3236.93 | 1708.11 | 3202.51 | 502.769 | 165.075 | 1064.53 | 58051.2 | 37670.3 | 56912.1 | 14746.6 | 1968.99 | 18946.6 | 2821.85 | 1605.36 |

… (206 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: CO checks**

| CO checks and sensitivity |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Does the model hold together, which way is it wrong, and does it match what happened? |   |   |   |   |   |   |   |
| 1. Arithmetic checks on the base case |   |   |   |   |   |   |   |
| Check | A | B | C | D | Landing | E |   |
| Peak from the formula, ppm | 7150.13 | 2004.69 | 7400.95 | 503.118 | 2441.4 |   |   |
| Peak from the table, ppm | 7150.13 | 2004.69 | 7400.95 | 503.118 | 2441.4 |   |   |
| Difference | 0 | 0 | 0 | 0 | 0 |   |   |
| CO released in the run, ppm·m³ | 1,139,737.99 | 1,139,737.99 | 1,139,737.99 | 1,139,737.99 | 1,139,737.99 | 952867 |   |
| CO carried out + CO left at 4 h | 1,139,736.52 | 1,139,737.97 | 1,139,736.62 | 1,139,737.99 | 1,139,736.60 | 952868 |   |
| Difference | -0 | -0 | -0 | 0 | -0 | 0 |   |
| For E, "released" is the CO leaving basement A. Small differences come from adding up the area under the curve in one-minute strips. |   |   |   |   |   |   |   |
| 2. Less oxygen in the room means more CO |   |   |   |   |   |   |   |
| Oxygen in intake air | Unit 2, g/h | Times normal | Rate applied to the mean, g/h | Peak A, ppm | Min. to 1,200, A | Peak C, ppm | Note |
| 20.9% (outdoor air) | 771 | 1 | 783 | 7150.13 | 11.3353 | 7400.95 | Base case |
| 19.5% | 905 | 1.1738 | 919.086 | 8392.82 | 9.5761 | 8687.24 | If the engine ran at this oxygen level from the start |
| 18.0% | 1260 | 1.6342 | 1279.61 | 11685 | 6.7867 | 12094.9 | Upper end of what was tested. Single run on one unit |
| The true closed-space curve starts on the first row and bends towards the later rows as oxygen falls. The base case is therefore the low end. |   |   |   |   |   |   |   |
| 3. How much air would it take? |   |   |   |   |   |   |   |
| Target in the room once it levels off | ppm | Air flow needed, cfm | Times the window-and-stair-door flow (B) | Times the open-garage flow (D) |   |   |   |
| NIOSH ceiling | 200 | 2012.47 | 10.0624 | 2.5156 |   |   |   |
| AEGL-2, 60 min | 83 | 4849.33 | 24.2467 | 6.0617 |   |   |   |
| 4. Garage door part open (not a PS-214 space) |   |   |   |   |   |   |   |
| Door opening, ft | 2 | PE-25-010 |   |   |   |   |   |
| Full door height, ft (assumed) | 7 |   |   |   |   |   |   |
| Air flow if it scales with the opening, cfm | 228.571 | Rough. Wind and the door position decide the real flow. |   |   |   |   |   |
| Level at 15 min, ppm | 1056.86 |   |   |   |   |   |   |
| Peak after one tank, ppm | 1757.01 |   |   |   |   |   |   |
| 5. Model against the event log |   |   |   |   |   |   |   |
| Event | Run, min | Space used | Model, ppm | Reported, ppm |   |   | Reading |
| PE-23-014  Basement, window open. Found down at 25 to 30 min | 27.5 | B | 1575.73 | 1100 |   |   | Same order. Reading was taken at the stair door, not beside the pump |
| PE-25-011  Basement workbench, window and stair door open. Two collapsed | 35 | B | 1724.56 |   |   |   | No reading. Model is above 1,200 ppm, which fits two people collapsing |
| PE-23-002  Stair landing, main-floor alarm, 260 ppm in kitchen after airing out | 20 | Landing | 662.23 | 260 |   |   | Model should be higher: the house had been opened up before the reading |
| PE-24-014  Just inside basement door, shut off at 10 min. No symptoms | 10 | Landing | 344.854 |   |   |   | Alarm sounding. Fits |
| PE-25-010  Garage, door open about 2 ft. Hallway alarm at 15 min | 15 | D, part open | 1056.86 |   |   |   | Garage air level. Hallway would be lower. Fits an alarm |
| Run times in the log are what people remembered. This is a sense check, not a validation. |   |   |   |   |   |   |   |

**Sheet: Pump-down**

| Pump-down of the reference flood |   |   |   |
|---|---|---|---|
| Behind the wall-and-slab scenario, the refueling scenario and the short-job CO run. |   |   |   |
| Time and fuel |   |   |   |
|   | Value | Unit | Note |
| Water in the basement | 17953.2 | gal |   |
| Time to empty at mean flow | 140.26 | min | No allowance for seepage back in, so real jobs run longer |
| Same, hours | 2.3377 | h |   |
| Fuel to empty it | 1.3325 | gal |   |
| Minutes on one tank | 100 | min |   |
| Refueling stops in the job | 1 |   | The tank runs out before the basement is empty |
| Left to pump when the tank runs out | 5153.25 | gal | Refilling is part of the job, with the muffler still hot |
| Total running time, full tank plus full can | 6.0526 | h | The bundle carries this much fuel |
| Against the advised rate |   |   |   |
|   | Value | Unit | Note |
| Advised take-out per day | 1 | ft/day |   |
| Same, gallons | 5984.42 | gal/day |   |
| Pump running time for one day's share | 46.7533 | min/day |   |
| Days to empty at the advised rate | 3 | days | The usual rental is kept one or two days |
| Bundle speed against the advised rate | 30.8 | times faster |   |
| Reach of the suction hose |   |   |   |
|   | Value | Unit | Note |
| Hose left over after the lift in the lab set-up | 5 | ft | Hose straight up, then along |
| Furthest sideways reach, hose pulled straight | 11.1803 | ft | Best case, no sill or bend in the way |
| Typical job from the survey |   |   |   |
|   | Value | Unit | Note |
| Median water depth, matching rows | 10 | in. |   |
| Time to pump that depth from 800 ft² | 38.961 | min | Used in the CO short job sheet |
| Deepest water one tank will clear | 25.6667 | in. |   |
| Load on wall and floor, water outside still at 3 ft, basement empty |   |   |   |
|   | Value | Unit | Note |
| Water pressure at the foot of the wall | 187.2 | lb/ft² | Water only. Soil pressure comes on top |
| Push on each foot of wall length | 280.8 | lb/ft |   |
| Upward pressure under the slab | 208 | lb/ft² |   |
| Weight of the slab | 50 | lb/ft² | 4 in. slab, assumed |
| Uplift against slab weight | 4.16 | times | Over 1 means the slab is held down only by its strength and edges |
| Uplift over the whole floor | 83.2 | tons |   |
| Weight of the whole slab | 20 | tons |   |
| Before pumping | 0 | lb/ft² | Water stands at the same level inside and out, so the loads balance |
| Wall load as the basement is drawn down, ground water not draining | Level inside, ft | Net push, lb/ft |   |
| After taking out 0 ft | 3 | 0 |   |
| After taking out 1 ft | 2 | 156 |   |
| After taking out 2 ft | 1 | 249.6 |   |
| After taking out 3 ft | 0 | 280.8 |   |
| These are loads, not a strength check. Whether a given wall fails depends on its block, reinforcement and soil, which we do not know. |   |   |   |

**Sheet: Heat and handling**

| Heat and handling |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Lab data from LTR-2026-007 sections 4 and 5, burn times from PS-214 Appendix C. |   |   |   |   |   |   |   |   |   |   |
| 1. Discharge blocked, full throttle |   |   |   |   |   |   |   |   |   |   |
| Minute | 0 | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 |
| Water under the fill cap, °F | 52 | 74 | 97 | 118 | 139 | 159 | 178 | 195 | 211 | 219 |
| Water reaches | °F | At minute | Time to a serious burn |   |   |   |   |   |   |   |
| Slow burn | 120 | 9.2857 | 5 min or more |   |   |   |   |   |   |   |
|   | 130 | 10.7143 | 30 s |   |   |   |   |   |   |   |
|   | 140 | 12.15 | 5 s |   |   |   |   |   |   |   |
|   | 150 | 13.65 | 1.5 s |   |   |   |   |   |   |   |
| Near-instant burn | 160 | 15.1579 | Under 1 s |   |   |   |   |   |   |   |
| Engine off, casing shut, min | 0 | 15 | 30 | 60 |   |   |   |   |   |   |
| Water, °F | 222 | 187 | 161 | 128 |   |   |   |   |   |   |
| The casing holds 41 to 44 psi while running and the fill cap turns off by hand at any of these temperatures. Pump inlet water was 52°F. |   |   |   |   |   |   |   |   |   |   |
| 2. Hot surfaces against gasoline |   |   |   |   |   |   |   |   |   |   |
| °F | Running | 5 min | 15 min | 30 min | 45 min |   |   |   |   |   |
| Muffler shell | 684 | 431 | 262 | 158 | 109 |   |   |   |   |   |
| Muffler guard, outer face | 318 | 226 | 151 | 104 | 84 |   |   |   |   |   |
| Shell hotter than gasoline autoignition? | yes | no | no | no | no |   |   |   |   |   |
| Lab uncertainty is ±15°F above 250°F. Spilled fuel does not always light at the autoignition temperature (PE-25-012 only smoked), and a running engine also has a spark. Filler neck is 7 in. from the guard. |   |   |   |   |   |   |   |   |   |   |
| 3. Lifting |   |   |   |   |   |   |   |   |   |   |
| Pump weight against the NIOSH 51 lb limit, one person | 2.0784 |   |   |   |   |   |   |   |   |   |
| Load each, two people, lb | 53 | Still over 51 lb, before stairs or a wet floor |   |   |   |   |   |   |   |   |

**Sheet: Survey U**

| How often each misuse happens, from the 2025 return survey |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Matching rows only: cat-class 640-0200, homeowner, flooded basement. Percent of those who answered that question. 95% range is Wilson. |   |   |   |   |   |   |   |   |
| Matching rows | 214 |   |   |   |   |   |   |   |
| Question and answer | Count | Answered | Share | U score | 95% low | 95% high | U across that range | Note |
| Pump in the basement | 9 | 208 | 0.0433 | 3 | 0.0229 | 0.0802 | 3 |   |
| Pump on the basement stairs or landing | 4 | 208 | 0.0192 | 2 | 0.0075 | 0.0484 | 2 to 3 |   |
| Basement or stairs together | 13 | 208 | 0.0625 | 3 | 0.0369 | 0.104 | 3 to 4 | Scenario 1 |
| Attached garage, door closed | 5 | 208 | 0.024 | 3 | 0.0103 | 0.055 | 2 to 3 | Scenario 3 |
| Attached garage, door open | 11 | 208 | 0.0529 | 3 | 0.0298 | 0.0922 | 3 | Scenario 4 |
| All indoors: basement, stairs or garage | 29 | 208 | 0.1394 | 4 | 0.0989 | 0.1931 | 3 to 4 | Headline figure |
| Covered porch or carport | 12 | 208 | 0.0577 | 3 | 0.0333 | 0.0981 | 3 | Part of scenario 13 |
| Basement or stairs, and someone else home | 12 | 200 | 0.06 | 3 | 0.0347 | 0.1019 | 3 to 4 | Scenario 2 |
| Power to the flooded area not shut off first | 63 | 206 | 0.3058 | 4 | 0.2469 | 0.3718 | 4 | Scenario 5. "Did not know" counted as answered, not as N |
| Power not shut off, or did not know | 85 | 206 | 0.4126 | 4 | 0.3476 | 0.4809 | 4 | Upper figure for scenario 5 |
| Filled the tank while hot or running | 58 | 205 | 0.2829 | 4 | 0.2257 | 0.3481 | 4 | Scenario 6 |
| Emptied same day, water 24 in. or more at start | 31 | 205 | 0.1512 | 4 | 0.1086 | 0.2066 | 4 | Scenario 7. 24 in. is my cut-off; the two log losses started at about 30 in. and over 3 ft |
| Emptied same day, any depth | 168 | 208 | 0.8077 | 4 | 0.7487 | 0.8555 | 4 | For comparison |
| Fuel or oil in the water | 7 | 211 | 0.0332 | 3 | 0.0162 | 0.0669 | 2 to 3 | Scenario 8 |
| Sewage in the water | 14 | 211 | 0.0664 | 3 | 0.0399 | 0.1083 | 3 to 4 | Scenario 8 |
| Ran dry or blocked more than a few minutes | 24 | 207 | 0.1159 | 4 | 0.0792 | 0.1667 | 3 to 4 | Scenario 9. Question does not split dry from blocked, so this is high for blocked |
| One person carried the pump | 71 | 210 | 0.3381 | 4 | 0.2775 | 0.4045 | 4 | Scenario 10 |
| Filled hot or running, pump indoors | 10 | 200 | 0.05 | 3 | 0.0274 | 0.0896 | 3 | Scenario 11. Filling a cold tank indoors was not asked, so this is a low figure |
| Opened the cleanout cover, engine running | 3 | 210 | 0.0143 | 2 | 0.0049 | 0.0412 | 1 to 3 | Scenario 12. Only a few answers |
| Strainer left off | 19 | 209 | 0.0909 | 3 | 0.059 | 0.1376 | 3 to 4 | For information |
| Other figures used in the form |   |   |   |   |   |   |   |   |
|   | Value | Of |   |   |   |   |   |   |
| Indoors, and someone else home | 26 | 29 |   |   |   |   |   |   |
| Basement or stairs, and someone else home | 12 | 13 |   |   |   |   |   |   |
| Indoor rentals if 4,000 bundles behave the same | 557.692 | 4000 |   |   |   |   |   |   |
| Same, low end of the 95% range | 395.44 |   |   |   |   |   |   |   |
| Same, high end | 772.255 |   |   |   |   |   |   |   |
| Garage, door open or closed | 16 | 208 |   |   |   |   |   |   |
| Power not off, and 12 in. of water or more | 23 | 201 |   |   |   |   |   |   |
| Median water depth, in. | 10 |   |   |   |   |   |   |   |
| Why the pump was not outdoors, 29 indoor answers |   |   |   |   |   |   |   |   |
| Reason, grouped by hand from column I | Basement or stairs | Garage |   |   |   |   |   |   |
| Hose too short or would not reach or prime | 8 | 2 |   |   |   |   |   |   |
| Rain, snow, cold, keep dry | 2 | 9 |   |   |   |   |   |   |
| Theft | 1 | 2 |   |   |   |   |   |   |
| Noise | 1 | 1 |   |   |   |   |   |   |
| Other | 1 | 1 |   |   |   |   |   |   |
| No reason given | 0 | 1 |   |   |   |   |   |   |
| What the wrong rows would have given |   |   |   |   |   |   |   |   |
| Share indoors | Count | Answered | Share |   |   |   |   |   |
| All 692 answers | 40 | 680 | 0.0588 |   |   |   |   |   |
| 2 in. pump, homeowners, every job | 34 | 462 | 0.0736 |   |   |   |   |   |
| Contract R25-0290727 appears on two matching rows (Resp. 180 and 183) from different branches with different answers. Both kept as separate customers. Dropping either changes no U score. |   |   |   |   |   |   |   |   |

**Sheet: Log count**

| Event log, homeowners with the 2 in. pump |   |   |   |   |   |
|---|---|---|---|---|---|
| The log has no job column. I kept every homeowner 2 in. event unless the text says it was not a basement. |   |   |   |   |   |
| Events in the log | 48 |   |   |   |   |
| Left out: 3 in. pump | 9 |   |   |   |   |
| Left out: 2 in. pump, contractors | 4 |   |   |   |   |
| Left out: homeowner, pond or hot tub | 2 |   |   |   |   |
| In scope | 33 |   |   |   |   |
| Check: adds up | yes |   |   |   |   |
| Contracts closed |   |   |   |   |   |
|   | 2023 | 2024 | 2025 | 3 years |   |
| 2 in. pump, homeowners | 2640 | 2815 | 2960 | 8415 |   |
| Share that were flooded basements, from the survey |   |   |   | 0.4563 |   |
| Flooded basement rentals in 3 years, estimate |   |   |   | 3839.68 | Assumes 2025's mix of jobs held for all three years |
| By scenario |   |   |   |   |   |
| Scenario | Events | Est. times misused in 3 years | Reported events per 1,000 misuses | Cost to date, \$ | Note |
| 1. Pump in basement or on stairs, people near it | 6 | 239.98 | 25.0021 | 0 |   |
| 2. People upstairs (also counted under 1) | 2 | 230.381 | 8.6813 | 0 |   |
| 3. Garage, door closed | 1 | 92.3 | 10.8342 | 0 |   |
| 4. Garage, door open | 1 | 203.06 | 4.9247 | 0 |   |
| 5. Stepping into water with the power on | 2 | 1174.27 | 1.7032 | 0 |   |
| 6. Filling hot or running | 2 | 1086.35 | 1.841 | 640 |   |
| 7. Pumping out too fast | 2 | 580.635 | 3.4445 | 149700 |   |
| 8. Dirty water: oil or sewage | 3 | 382.148 | 7.8504 | 19180 |   |
| 9. Scald from a blocked pump | 3 | 445.18 | 6.7388 | 535 |   |
| 10. Carrying it alone | 2 | 1298.18 | 1.5406 | 455 |   |
| 11. Fuel can indoors | 1 | 191.984 | 5.2088 | 143000 |   |
| 12. Hand in the cleanout | 1 | 54.8526 | 18.2307 | 0 | Few answers behind the estimate |
| 13. Outdoors but by the window, or on a porch | 0 | n/a | n/a | 0 |   |
| 14. Water onto the neighbor | 1 | n/a | n/a | 3900 |   |
| Not a row in the form: muffler burns | 1 |   |   |   | Rated S2, U4 (est.), H2: Medium |
| Not a row in the form: running dry | 3 |   |   |   | Rated S1, U4, H3: Medium. Damage to our seal only |
| In scope but no scenario | 4 |   |   |   | See remarks in Log data |
| Check: every in-scope event counted once | yes |   |   |   |   |
| The log holds what people chose to tell us, so the rates are floors. They are useful for comparing scenarios, not as true odds. |   |   |   |   |   |
| Carbon monoxide, scenarios 1 to 4 |   |   |   |   |   |
| Events | 8 |   |   |   |   |
| People affected (symptoms, or taken to hospital) | 14 |   |   |   |   |
| Of those, admitted to hospital | 5 |   |   |   |   |
| Deaths | 0 | None in the log |   |   |   |
| Left out: PE-24-009, contractor crew, elevator pit, 2 ill |   |   |   |   |   |

… (2 more sheets in the original file: Survey data, Log data)

## MHA-2026-04\_PS-214F\_Trash\_Pump\_Flood\_Bundle.docx

[Open the file](output/MHA-2026-04_PS-214F_Trash_Pump_Flood_Bundle.docx) · Word document, 210 KB

Form PS-214F, Rev 4. Sellwood Equipment Rental, Inc., Product Safety

| **Assessment no.**     | MHA-2026-04                                                                        | **Cat-class**         | 640-0200          |
|------------------------|------------------------------------------------------------------------------------|-----------------------|-------------------|
| **Product**            | 2 in. gas trash pump, Tamarack TP2-163, rented as the flood bundle                 | **Prepared by**       | Igor Wong         |
| **Use under review**   | Homeowners pumping out a flooded basement, bundle as proposed on February 11, 2026 | **Date**              | February 23, 2026 |
| **Overall risk level** | **Extreme**                                                                        | **Fleet Review date** | February 26, 2026 |

#### 1. Result for Fleet Review

*Half a page at most. Overall level, the scenarios that drive it, and whether the product may go out for this use on present terms.*

**The risk level is Extreme. The flood bundle may not go out to homeowners on present terms.**

The main reason is engine exhaust. It contains carbon monoxide (CO), a gas you cannot see or smell, and it can kill. In last year's return survey 29 of 208 homeowners with a flooded basement, about 1 in 7, ran this pump in the basement, on the basement stairs or in the attached garage. They had the same pump, hose and customer sheet the bundle has. At 4,000 bundles that would be about 560 homes in the first year. One tank of fuel runs the pump for 100 minutes.

| **Where**                             | **Minutes until the air is immediately dangerous to life (1,200 ppm)** | **What else to know**                                                                           |
|---------------------------------------|------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Basement, closed                      | 11                                                                     | The result is on the low side. A closed room gets worse than our model shows                    |
| Basement, window and stair door open  | 16                                                                     | Keeps climbing to about 2,000 ppm                                                               |
| Attached garage, door closed          | 12                                                                     | As bad as the basement                                                                          |
| Attached garage, door open            | Not reached                                                            | Settles near 500 ppm. The life-threatening level for a one-hour stay is 330                     |
| Upstairs, pump in the closed basement | 120                                                                    | Highest 69 minutes after the engine has stopped. Someone else was home in 12 of 13 such rentals |

**What if they open a window?** It buys about five minutes. Our log has eight CO reports from homeowners in three years, with 14 people affected. Five were admitted to hospital, and in every one of those cases a window or an outside door was open. No deaths are recorded.

Two other scenarios are also Extreme: stepping into the water with the power on (3 in 10 did not shut it off first), and filling the tank while the engine is hot or running (also nearly 3 in 10). Seven more are High. One of them, emptying a deep basement in one go, has already cost two homeowners a cracked wall or floor (\$61,200 and \$88,500).

#### 2. Product, users and intended use

*What it is, who will have it, how it is meant to be used, and what about the product or the rental set-up leads people to misuse it.*

**Product.** Gasoline pump, 163 cc, 106 lb dry, no wheels. It moved 128 gpm in the lab with the bundle set-up. The bundle adds a 15 ft suction hose with strainer, a 50 ft discharge hose, a filled 2-1/2 gal fuel can and customer sheet CS-0200, for \$129 a day at all 386 branches from March 16, 2026.

**Users.** Homeowners, most of whom have never run a pump. They pick it up the day the water comes in, often late in the day, and keep it one or two days. The counter has about five minutes each on storm days. Others are usually in the house: 26 of the 29 homeowners who ran it indoors had someone else home.

**Intended use.** Outdoors, on level ground, well away from doors, windows and vents, pumping water that holds no fuel, oil, chemicals or sewage. Engine off and cool before fueling. Engine off before opening the cleanout or fill cap. Nobody in the water until the power is off.

**What leads people to misuse it:**

- **The suction hose is short.** In the lab set-up the water was 10 ft below the pump, which leaves 5 ft of hose to go sideways. The pump has to stand at the window or go inside. Of the 13 homeowners who ran it in the basement or on the stairs, 8 said the hose would not reach or it would not prime. A caller with the pump on a deck 11 ft above the water said "guess it goes inside then" (PE-23-013).

- **The sheet pulls two ways.** Step 1 says well away from windows. Step 2 says as close to the water as you can. It gives no distance, and does not say how fast to lower the water.

- **The weather.** Of the 16 who used the garage, 9 gave rain, snow, ice, cold or keeping dry as the reason.

- **The job is longer than a tank.** A basement with 3 ft of water takes 2.3 hours to empty. The tank runs out at 100 minutes with about 5,200 gal still to go, so the customer refuels a hot engine, often after dark.

- **Nothing on the pump steps in.** It shuts down for low oil only. It has no CO shutoff, no temperature cut-out, no relief valve and no interlock on the cleanout cover. The three labels are in English only.

#### 3. Scenario register

*One row per scenario, highest risk first. Give the source for U (survey count and percentage, or estimate) and the reason for H.*

[TABLE]

#### 4. Evaluation of S4 and time-critical scenarios

*One heading per scenario. How the harm comes about, the numbers, what the log shows, how sure you are.*

**Scenarios 1 to 4 share one calculation.** It is the PS-214 section 7 model: mean CO rate of the three lab units (783 g/h), one full tank (100 min), carried to 4 hours. Figures in brackets are the highest unit (830 g/h, 96 min). **Bold** is at or over AEGL-3, the life-threatening level. Every average in the table is over AEGL-2, the disabling level.

| **Space**                               | **Min. to 200 ppm** | **Min. to 1,200 ppm** | **Peak, ppm** | **Peak at, min** | **Worst 10 min**  | **Worst 30 min**  | **Worst 60 min**  | **4 hours**       |
|-----------------------------------------|---------------------|-----------------------|---------------|------------------|-------------------|-------------------|-------------------|-------------------|
| A. Basement, closed                     | 1.8 (1.7)           | 11.3 (10.7)           | 7,150 (7,396) | 100 (96)         | **7,018 (7,254)** | **6,747 (6,965)** | **6,334 (6,524)** | **4,006 (4,094)** |
| B. Basement, window and stair door open | 1.9 (1.8)           | 16.3 (14.9)           | 2,005 (2,123) | 100 (96)         | **2,002 (2,119)** | **1,992 (2,107)** | **1,952 (2,055)** | **838 (853)**     |
| C. Garage, vehicle door closed          | 1.9 (1.8)           | 11.7 (11.0)           | 7,401 (7,637) | 100 (96)         | **7,267 (7,495)** | **6,999 (7,210)** | **6,597 (6,784)** | **4,340 (4,439)** |
| D. Garage, vehicle door open            | 2.4 (2.2)           | Not reached           | 503 (533)     | 100 (96)         | 503 (533)         | 503 (533)         | **503 (533)**     | **210 (213)**     |
| E. First floor above A                  | 37.8 (36.6)         | 119.5 (114.3)         | 1,381 (1,409) | 169 (166)        | 1,381 (1,409)     | **1,377 (1,405)** | **1,365 (1,392)** | **909 (935)**     |
| AEGL-2 / AEGL-3                         |                     |                       |               |                  | 420 / 1,700       | 150 / 600         | 83 / 330          | 33 / 150          |

(picture: CO level against time. Closed basement and closed garage climb past 7,000 ppm, basement with a window open levels near 2,000. First floor peaks at 1,381 ppm 69 minutes after the engine stops; open garage levels near 500.)

CO over four hours, mean unit. Model values from the workbook, sheet CO mean unit.

**The closed-space figures are low.** As the engine uses up the oxygen in the room it makes more CO. Unit 2 made 17% more at 19.5% oxygen and 63% more at 18.0%, and it kept running. At the 18.0% rate, 1,200 ppm in the closed basement comes in about 7 minutes instead of 11.

##### Scenario 1. Pump in the basement or on the stairs

**How.** The pump goes down to where the hose reaches. The operator comes and goes to watch it, or stays with it.

**Numbers.** Closed, the room passes 1,200 ppm at 11 minutes and is still climbing when the tank runs dry. With a window and the stair door open it passes 1,200 at 16 minutes and levels off near 2,000. To hold the room at 200 ppm would take about 2,000 cfm, ten times what a window and a door give in the model. PS-214 has no space for the stair landing. If all the exhaust goes straight into the first floor, it passes 200 ppm in about 6 minutes and 1,200 in about 39.

**Log.** Six events, 12 people affected, all five of the hospital admissions. Two of the events also count under scenario 2. In PE-23-014 the window was open, the husband was found down at 25 to 30 minutes, and the fire department read 1,100 ppm at the stair door. The model gives about 1,580 in the basement at that time. In PE-25-011 the window and stair door were both open, and father and son collapsed. In PE-24-005 the pump was on the landing with the bulkhead door open.

**How sure.** High. The lab rate, the model and the log agree. Air flow varies from house to house, but it would have to be many times larger to change the result.

##### Scenario 2. People upstairs

**How.** In winter the air leaving the basement rises into the first floor. People there may be asleep and may not know where the pump is.

**Numbers.** The first floor passes 200 ppm at 38 minutes and 1,200 at 120 minutes, 20 minutes after the engine has stopped. Its one-hour average passes 330 at about 79 minutes, with the engine still running. It peaks at 169 minutes. The basement goes on feeding it, so shutting the pump off does not end the danger. A short job is enough: with the median 10 in. of water the pump runs 39 minutes, and upstairs still peaks near 550 ppm an hour and a half later, with a worst hour of 547 against 330.

**Log.** PE-24-005, a teen asleep upstairs, all four of the family taken to hospital. PE-23-002, three people ill and 260 ppm in the kitchen after airing out.

**How sure.** High for a closed basement. With the stair door open more of the exhaust goes up the stairs. PS-214 gives no split of air flow for that case, so I have not put a number on it.

##### Scenario 3. Garage, vehicle door closed

**How.** The pump is brought in out of the rain or ice and the door is pulled down against the weather.

**Numbers.** 1,200 ppm at 12 minutes and a peak of 7,401, slightly worse than the basement because less air moves through. The house door is another way in for CO. PS-214 has no space for the house beside a garage, so that is not modeled.

**Log.** One event, PE-24-002. The customer got dizzy and walked out by himself.

**How sure.** High on the level reached. U rests on 5 answers. At one step lower the rating is still Extreme.

##### Scenario 4. Garage, vehicle door open

**How.** An open door feels like outdoors, so people do not expect a problem.

**Numbers.** The level reaches 200 ppm in just over 2 minutes and settles at 503. That is over the disabling level for 10 minutes (420) and the life-threatening level for an hour (330). It never reaches 1,200. If the door is only 2 ft up, a rough estimate is about 1,750 ppm by the end of the tank.

**Log.** One event, PE-25-010. Door open about 2 ft, hallway alarm at about 15 minutes, one person with a headache.

**How sure.** Moderate. This is the least certain of the four. The person has to stay in the garage, and wind changes the air flow a lot. For a 39-minute job the worst hour is 327 ppm, just under 330. At H 3 the rating would still be Extreme. At H 2 it would be High.

##### Scenario 5. Stepping into the water with the power on

**How.** The strainer has to be placed and cleared by hand, so people wade. Water touching an outlet, cord, freezer or furnace can carry current to them.

**Numbers.** 63 of 206 did not shut the power off first, and 22 more did not know. 23 of 201 had the power on and 12 in. of water or more, which is about outlet height.

**Log.** Two events, no injury. In PE-24-015 the customer felt a tingle in both legs with outlets under water. In PE-25-015 the customer waded in 2 ft of water with a freezer running.

**How sure.** High that it happens. Moderate on how often it hurts: the log shows no injury, and whether a breaker trips depends on the house. With H one lower it would be High.

##### Scenario 6. Filling hot or running

**How.** The tank runs out, the water is still there, and the filler is on top of the engine, 7 in. from the muffler guard.

**Numbers.** The muffler shell is 684°F running and 431°F five minutes after stopping. Gasoline lights on its own at roughly 536°F, so the running engine is the worse case. The reference flood needs one refill.

**Log.** Two events. PE-23-011 was a flash fire on a back porch with minor burns. In PE-25-012 fuel on a hot engine smoked but did not light.

**How sure.** Moderate. The survey does not split hot from running. If every one of these fills had been with the engine stopped, I would score H 1 and the rating would be High.

##### Scenario 7. Pumping a deep basement out too fast

**How.** Before pumping, water stands at the same level inside and out and the loads balance. Take the inside away and the ground water pushes on the wall and up under the floor.

**Numbers.** The usual advice is a third of the depth per day, so three days for the reference flood. The bundle does it in 2.3 hours. With the ground still full, the push at the foot of the wall is 187 lb/ft², or 281 lb on each foot of wall, before any soil load. The lift under a 4 in. slab is about four times the slab's weight.

**Log.** Two events, \$61,200 and \$88,500. PE-23-012 had over 3 ft of water, pumped out the same afternoon. PE-25-004 had about 30 in., pumped out in one evening.

**How sure.** High on the loads, moderate on which houses fail. I scored S 3 on repair cost. A person under a falling wall would be S 4, but someone has to be there, so H drops to 1 and the result is still High.

##### Scenario 9. Scald from a blocked pump

**How.** With no flow the engine heats the water trapped in the casing. The customer sees no water, takes it for lost prime, and opens the fill cap.

**Numbers.** The water reaches 140°F, a serious burn in 5 seconds, at 12 minutes. It passes 160°F, under 1 second, at 15 minutes and 211°F at 24 minutes. The casing is at 41 to 44 psi while it runs. Stopping the engine does not make it safe soon: it is still 161°F after 30 minutes, and the cap turns by hand.

**Log.** Three events. PE-24-001 was a second-degree scald to face and neck after about 30 minutes. The other two report seal damage and no burn.

**How sure.** High on temperature. U is too high for blocked hoses alone. At half the share it drops to 3 and the rating is still High.

##### Scenario 11. Fuel can indoors

**How.** The can goes where the pump is. A spill on the stairs or garage floor gives off vapor that runs along the floor to a pilot light.

**Numbers.** 10 of 200 filled hot or running with the pump indoors. The bundle puts up to 2-1/2 gal in every home.

**Log.** One event and the costliest in the log, PE-24-013: a can tipped on the basement stairs, the water heater lit it, nine nights in a burn unit and \$143,000.

**How sure.** Moderate. Keeping a can indoors was not asked. If U were 4 this would be Extreme.

##### Scenario 12. Hand in the cleanout, engine running

**How.** Debris stalls the flow. The cover is held by four hand knobs, and the impeller is right behind it.

**Numbers.** 3 of 210. All three had the strainer on, so the strainer does not rule this out.

**Log.** One event, PE-25-003, the tip of an index finger amputated with the engine idling.

**How sure.** High on the harm. Low on U, with a 95% range of 0.5% to 4.1%. If U were 3 this would be Extreme. If the harm were scored S 3 instead it would be High.

##### Scenario 13. Outdoors, but at the window or on a porch

**How.** The suction hose runs through an open window and the pump stands next to it. A cold house draws air in low down, at that window.

**Numbers.** None for CO, because PS-214 has no reference space for it. With a 10 ft lift the hose leaves 5 ft to the side, or 11 ft at the very most if pulled straight.

**Log.** No CO events. In PE-23-001 the pump was run in a window well and nobody was reported ill.

**How sure.** Low. U is my estimate and the survey did not ask how far the pump was from the opening.

#### 5. Assumptions and limits of the data

- **Which survey rows.** I used the 214 rows for this pump, homeowners, flooded basement, and the percentage of those who answered each question. All 692 rows together would have given 5.9% indoors instead of 13.9%.

- **The survey probably reads low.** Nobody was called where a claim was open, so the worst cases are missing. Only 38% of those called answered, and they told us what they were willing to say. Those customers had asked for a pump. The bundle will be advertised to people who have never used one.

- **Small numbers.** The 95% range on 29 of 208 is 10% to 19%, or roughly 400 to 770 homes at 4,000 bundles.

- **Which log events.** 33 of 48 are in scope. I left out 9 for the 3 in. pump, 4 for contractors and 2 for a pond and a hot tub. One of the contractor events is a CO case in an elevator pit (PE-24-009). The log has no job column, so I kept a homeowner event unless it says otherwise. The log holds only what people told us.

- **How firm the ratings are.** Scenarios 1 to 4 stay Extreme if U or H is one step off in either direction. Scenarios 5 and 6 fall to High if either score is one lower. Each High scenario would become Extreme if H were one higher, and 8, 11 and 12 also if U were. Scenario 14 is Medium and could be High. The product is Extreme whichever of these moves.

- **The CO model** treats each space as one evenly mixed room. Someone next to the muffler breathes more than it shows. It stops at one tank, but the can holds fuel for over four more hours.

- **My own values:** a 4 in. floor slab, the gasoline temperature (handbook), 24 in. as the cut-off for a deep basement, and U for scenarios 13 and 14.

- **Worked through but not given a row:** muffler burns (S 2, U 4 estimated, H 2, Medium; one in-scope event, PE-25-013) and running dry, which ruins our seal (S 1, U 4, H 3, Medium; three events).

- **No credit given** for the wheel kit or extra hose, which stay optional. Remedies are left to PS-216.

#### 6. Sources

- PS-214 Misuse Hazard Assessment, Rev 4, effective June 2, 2025, with Appendices A to C

- Flood bundle proposal, email from Otis Gray, February 11, 2026

- Customer sheet CS-0200, 03/2024

- Test report LTR-2026-007, issued February 10, 2026

- Trash pump return survey 2025, closed out January 16, 2026

- Trash pump event log 2023 to 2025, last pulled February 6, 2026

- Calculation workbook: MHA-2026-04_Calculation_Workbook.xlsx

- Handbook values: NIOSH lifting equation load constant (51 lb), gasoline autoignition temperature, weights of water and concrete

#### Sign-off

| **Role**                    | **Name**  | **Date**          |
|-----------------------------|-----------|-------------------|
| Prepared by                 | Igor Wong | February 23, 2026 |
| Reviewed by, Product Safety |           |                   |
| Received by, Fleet Review   |           |                   |
