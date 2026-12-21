# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CUP\_free\_cooling\_calculations.xlsx

[Open the file](output/CUP_free_cooling_calculations.xlsx) · Excel workbook, 16.2 MB

**Sheet: Summary**

| Tower free cooling, central utility plant chilled water |   |   |   |   |   |
|---|---|---|---|---|---|
| Tierra Blanca Pipe &amp; Irrigation Co., Hereford, Texas. Design review issue, August 25, 2026. Not for construction. |   |   |   |   |   |
| Result |   |   |   |   | Method |
| Exchanger | GX-85-143, selection B |   |   |   | Baseline is the plant trend, August 2025 to July 2026, hour by hour (ES-M-07 6.4). Each hour is re-run with the exchanger and compared with the measured kW. |
| Net saving for the 2027 energy plan, kWh per year | 434828 |   |   |   |   |
| Net saving, \$ per year at \$0.0516 per kWh | 22437.1 |   |   |   | Mode 1 hours keep the measured kW, plus the small loss across the two new valves in the mains. |
| Share of today’s plant energy | 0.3166 |   |   |   |   |
| Exchanger price (piping, valves and controls not priced here) | 41900 |   |   |   | Mode 3: the fans run only as fast as needed to make the tower water that gives 55 °F supply. The chiller is off. |
| Latest release date for 11/25 delivery | 2026-09-16 |   |   |   |   |
|   |   |   |   |   | Mode 2: the fans make the coldest water they can, but not below 61 °F entering the condenser and not below 90 tons on the chiller. The chiller panel trips on low lift below 60 °F, and hot gas starts below 80 tons. |
| Hours and energy by mode |   |   |   |   |   |
|   | Hours | Share of year | Net kWh saved | Net \$ saved | The modes follow the same wet-bulb, load and deadband rules as sheet M-603, so the hours include the changeover deadbands. |
| Mode 1, chiller only (as today) | 3571 | 0.4076 | -296.377 | -15.2931 |   |
| Mode 2, exchanger plus one chiller | 2178 | 0.2486 | 102234 | 5275.28 | Added tower fan, condenser pump and chilled water pump energy is charged against the saving. Pump energy assumes dirty strainers all year. |
| Mode 3, exchanger only, chillers off | 3006 | 0.3432 | 332891 | 17177.2 |   |
| No trend data (3/10/26, 09:00 to 13:00) | 5 | 0.0006 | 0 | 0 | No demand credit. No saving is claimed for the five hours without data. |
| Year | 8760 | 1 | 434828 | 22437.1 |   |
| Energy by equipment, kWh per year |   |   |   |   | Assumptions and limits |
|   | Today | With exchanger | Saved |   | The 2027 figure assumes 2027 weather and production like the trend year, and the exchanger in service from January 1. |
| Chillers | 1,026,034.70 | 511284 | 514751 |   |   |
| Tower fans and panel | 39781.3 | 92010.2 | -52228.9 |   | The tower meets its tables and the exchanger its quoted UA. The cases at lower left show the effect if not. |
| Condenser water pumps | 187364 | 204960 | -17596.7 |   |   |
| Chilled water pumps | 120224 | 130321 | -10096.7 |   | Process load is measured across the process. Heat from the chilled water pump (about 4 tons) is not in it; it moves the Mode 3 limit by about 0.3 °F, inside the deadband. |
| Total | 1,373,403.30 | 938575 | 434828 |   |   |
|   |   |   |   |   | Tower range below 4 °F uses the 4 °F column and wet-bulb below 20 °F uses the 20 °F row. Both are conservative. |
| Design points |   |   |   |   |   |
| Process side pipe / tower side pipe | 8 in. / 10 in. |   |   |   | Fan speed below 50% extends the 100% to 50% trend of the tower tables. It reproduces the measured fan kWh within 1%. |
| Condenser water pump, worst case head / allowed, ft | 90.3 / 96.9 |   |   |   |   |
| Condenser water pump speed, Modes 1 / 2 / 3, Hz | 51.8 / 57.1 / 53.0 |   |   |   | Chiller standby power (oil heaters) with both chillers off is not in the data and not counted. |
| Chilled water pump head at 864 gpm / allowed, ft | 114.7 / 132.8 |   |   |   |   |
| Mode 3 wet-bulb at 300 tons, enter / leave, °F | 39.4 / 41.4 |   |   |   |   |
| Mode 2 wet-bulb, enter / leave, °F | 52 / 54 |   |   |   |   |
| Checks | All OK |   |   |   |   |
| How firm is the kWh |   |   |   |   |   |
| Case (recorded runs of this workbook) | Net kWh | Change | Mode 3 hours | Mode 2 hours |   |
| Design case | 434828 | 0 | 3006 | 2178 |   |
| Exchanger UA 15% low (fouled) | 418682 | -0.0371 | 2859 | 2325 |   |
| Tower 2 °F warmer than its tables | 376608 | -0.1339 | 2447 | 2737 |   |
| Both | 360870 | -0.1701 | 2320 | 2864 |   |
| For reference: saving from a 61 °F tower setpoint, no exchanger | 60220.2 | 0.1385 | of the design case |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = input. Change a value here and every sheet recalculates. |   |   |   |   |
| Name in formulas | Item | Value | Unit | Source / basis |
| Process and plant |   |   |   |   |
| CHWS\_sp | Chilled water supply | 55 | °F | ES-M-07 1.1 |
| dT\_des | Design chilled water temperature difference | 10 | °F | Brandon 8/14: 65 in, 55 out |
| Q\_des | Exchanger design duty | 360 | tons | Brandon 8/14. Highest cold-weather hour in the trend is 352 tons |
| g\_des | Design chilled water flow | 864 | gpm | Quote 26-0817. 360 tons at 10 °F |
| g\_min | Minimum chilled water flow | 480 | gpm | M-601 note 4 |
| g\_tow | Tower water flow, all modes | 1200 | gpm | M-601 note 2; tower tables are only valid at this flow |
| k\_w | Heat constant for water | 500 | Btu/h/gpm/°F | Matches the trend tons (Checks sheet) |
| price | Energy charge, no demand credit | 0.0516 | \$/kWh | ES-M-07 6.4, 2026 rate |
| Tower |   |   |   |   |
| fan\_kW | Fan input at full speed, both cells | 23.8 | kW | Equipment data, Tower. Cube of speed below that |
| panel\_kW | Tower panel load | 0.6 | kW | Equipment data, Tower. On all the time |
| spd\_min | Minimum fan speed | 0.2 | fraction | Equipment data, Tower |
| LWT\_min | Lowest tower water setpoint | 42 | °F | ES-M-07 5.5 |
| tow\_pen | Tower penalty added to table leaving temperature | 0 | °F | Sensitivity input. 0 = tower meets its tables |
| Chiller |   |   |   |   |
| CH\_min | Minimum stable chiller load | 80 | tons | Equipment data. Input stays at the 80-ton value below this |
| CH\_sp | Chiller load held in Mode 2 (control setpoint) | 90 | tons | Design choice: 10 tons above hot gas |
| ECW\_min | Minimum entering condenser water, continuous | 60 | °F | Equipment data, Chillers |
| ECW\_sp | Entering condenser water low-limit setpoint, Mode 2 | 61 | °F | Design choice: 1 °F above the panel limit |
| kW\_ton | kW to tons of heat | 0.2843 | tons/kW | 3,412 / 12,000 |
| ch\_est | Chiller input used to set tower range in Mode 2 | 0.2 | kW/ton | Single-pass estimate on process tons. A fully iterated solution gives 0.1% more saving |
| UA\_f | Exchanger UA factor | 1 | fraction | Sensitivity input. 1.00 = quoted UA in service |
| Changeover points |   |   |   |   |
| FC\_on | Enter Mode 3 when wet-bulb is this far below the limit curve | 2.5 | °F | Design choice. Holds mode changes to 5 or fewer in 24 h |
| FC\_off | Leave Mode 3 when wet-bulb is within this much of the limit curve | 0.5 | °F | Design choice. Fans still have capacity when the chiller is called |
| TR\_on | Enter Mode 2 at or below this wet-bulb | 52 | °F | Trim\_limit sheet: net saving reaches zero at about 54 to 56 °F |
| TR\_off | Leave Mode 2 above this wet-bulb | 54 | °F | Trim\_limit sheet |
| TRQ\_on | Enter Mode 2 only at or above this load | 150 | tons | Below this the chiller would sit near its minimum |
| TRQ\_off | Leave Mode 2 below this load | 130 | tons |   |
| Pumps |   |   |   |   |
| H\_cw | Condenser water head today at 1,200 gpm | 70 | ft | Equipment data, Pumps |
| H\_cond | Condenser head at 1,200 gpm (part of the 70 ft) | 18 | ft | Equipment data, Pumps |
| H\_chw | Chilled water head today at 960 gpm | 112 | ft | Equipment data, Pumps |
| H\_dp | Part of that held constant at PDT-101 | 45 | ft | Equipment data, Pumps |
| g\_chwR | Chilled water pump rated flow | 960 | gpm | Equipment data, Pumps |
| cwA | CWP 60 Hz curve, shutoff head | 126 | ft | Equipment data curve |
| cwB | CWP curve coefficient: head = A - B x gpm² | 0 |   | Fits every curve point within 0.1 ft |
| chA | CHWP 60 Hz curve, shutoff head | 160 | ft | Equipment data curve |
| chB | CHWP curve coefficient | 0 |   | Fits every curve point within 0.1 ft |
| cw\_eff | CWP efficiency at 1,200 gpm | 0.81 | fraction | Equipment data curve |
| ch\_eff | CHWP efficiency | 0.79 | fraction | Equipment data curve; trend kW matches this at all flows |
| mot\_eff | Motor efficiency | 0.93 | fraction | Equipment data, Pumps |
| cw\_hp | CWP motor nameplate | 40 | hp | Equipment data, Pumps |
| ch\_hp | CHWP motor nameplate | 50 | hp | Equipment data, Pumps |
| margin | Required head margin below the 60 Hz curve | 0.05 | fraction | ES-M-07 3.1 |
| H\_str | Strainer allowance, dirty | 5 | ft | ES-M-07 4.2. Also used for energy, which is conservative |
| Piping (new work) |   |   |   |   |
| L\_p | Process side pipe | 74 | ft | Walkdown 8/13 |
| L\_t | Tower side pipe | 92 | ft | Walkdown 8/13 |
| n\_el | Long-radius 90s, each side | 8 | ea | Walkdown 8/13 |
| n\_tee | Tees, branch flow, each side | 2 | ea | Walkdown 8/13 |
| n\_vlv | Valves in series, each side (1 control + 2 isolation) | 3 | ea | Counted from M-602 |
| D\_p | Process side pipe size selected | 8 | in | See Hydraulics |
| D\_t | Tower side pipe size selected | 10 | in | See Hydraulics |
| C\_p | Hazen-Williams C, closed chilled water | 120 |   | Judgment |
| C\_t | Hazen-Williams C, open tower water, aged | 100 |   | Judgment. Usual design value for open systems |

… (14 more rows in the original file)

**Sheet: Selection**

| Exchanger selection |   |   |   |   |
|---|---|---|---|---|
| Every selection gets its own hour-by-hour run. Limits are live. |   |   |   |   |
|   | Selection A | Selection B | Selection C | Limit / basis |
| Quote check |   |   |   |   |
| Model | GX-85-97 | GX-85-143 | GX-85H-205 |   |
| Duty, MBH | 4320 | 4320 | 4320 | 360 tons x 12 |
| LMTD from quoted temperatures, °F | 6.2966 | 4.2473 | 3.1983 | Agrees with the quote: 6.30 / 4.25 / 3.20 |
| UA from duty and LMTD, Btu/h-°F | 686087 | 1,017,121.80 | 1,350,723.20 | Agrees with the quote within 0.1% |
| Tower water needed at 360 tons, °F | 49.9992 | 51.9995 | 53.0006 | Agrees with the quoted cold side in |
| Wet-bulb limit at 360 tons, °F | 34.8853 | 37.8063 | 39.2699 | Changeover sheet |
| Floor space (ES-M-07 4.4) |   |   |   |   |
| Length plus end clearances, in. | 128 | 148 | 178 | 168 in. available N-S |
| Width plus side clearances, in. | 90 | 90 | 90 | 90 in. available E-W. Zero spare on all three |
| Height on 4 in. pad, in. | 86 | 86 | 86 | 108 in. to cable tray |
| Fits? | OK | OK | NO |   |
| Pumps (ES-M-07 3.1, 3.2) |   |   |   |   |
| CWP total head, Mode 2, 10 in. pipe, ft | 86.1347 | 90.2927 | 99.3017 | 96.9 ft allowed |
| CWP margin below 60 Hz curve | 0.1555 | 0.1148 | 0.0264 | 5% required |
| CWP within limits? | OK | OK | NO |   |
| CHWP within limits? | OK | OK | OK |   |
| Delivery |   |   |   |   |
| Arrives, if released the day after review | 2026-11-06 | 2026-11-06 | 2026-12-04 | Tie-in shutdown starts 11/25/2026 |
| In time for the Thanksgiving tie-in? | OK | OK | NO |   |
| Latest release date for 11/25 delivery | 2026-09-16 | 2026-09-16 | 2026-08-19 |   |
| Annual result, 12 months of trend |   |   |   |   |
| Mode 1 hours, chiller only | 3571 | 3571 | 3571 |   |
| Mode 2 hours, exchanger plus chiller | 2606 | 2178 | 1978 |   |
| Mode 3 hours, exchanger only | 2578 | 3006 | 3206 |   |
| Net saving, kWh per year | 398374 | 434828 | 435188 | After added fan and pump energy |
| Net saving, \$ per year | 20556.1 | 22437.1 | 22455.7 | \$0.0516 per kWh |
| Exchanger price | 31400 | 41900 | 58700 | Quote |
| Meets every limit? | YES | YES | NO |   |
| Selection B. Of the two that meet every limit, it saves the most. C saves about the same on paper (within 0.1%), but it is 10 in. too long for the floor, its Mode 2 pump head is over the ES-M-07 3.1 limit with either pipe size, and its 14-week lead time misses the Thanksgiving tie-in. A meets every … |   |   |   |   |

**Sheet: Hydraulics**

| Pipe and pump check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Design flows: 864 gpm chilled water, 1,200 gpm tower water. All heads in ft of water. |   |   |   |   |   |   |   |
| 1. Pipe size |   |   |   |   |   |   |   |
|   | Process 8 in. | Process 10 in. | Tower 8 in. | Tower 10 in. |   |   | Notes |
| Nominal size, in. | 8 | 10 | 8 | 10 |   |   |   |
| Inside diameter, in. (Sch 40) | 7.981 | 10.02 | 7.981 | 10.02 |   |   |   |
| Flow, gpm | 864 | 864 | 1200 | 1200 |   |   |   |
| Velocity, ft/s | 5.541 | 3.5154 | 7.6959 | 4.8825 |   |   |   |
| Friction, ft per 100 ft (C from Inputs) | 1.6654 | 0.5505 | 4.2892 | 1.4178 |   |   | Hazen-Williams. C = 100 for aged open tower pipe. |
| Friction in new pipe, C = 140 | 1.2518 | 0.4138 | 2.3001 | 0.7603 |   |   | New 8 in. tower pipe passes the limit; aged 8 in. does not. |
| Velocity head, ft | 0.4768 | 0.1919 | 0.9197 | 0.3702 |   |   |   |
| Pipe length, ft | 74 | 74 | 92 | 92 |   |   |   |
| Pipe friction, ft | 1.2324 | 0.4074 | 3.946 | 1.3044 |   |   |   |
| Long-radius 90s, K each (14 fT) | 0.196 | 0.196 | 0.196 | 0.196 |   |   |   |
| Tees, branch flow, K each (60 fT) | 0.84 | 0.84 | 0.84 | 0.84 |   |   |   |
| Butterfly valves, K each (Crane 45 fT 8 in., 35 fT 10 in.) | 0.63 | 0.49 | 0.63 | 0.49 |   |   |   |
| Reducer pair at 8 in. exchanger ports, ft | 0 | 0.1192 | 0 | 0.2299 |   |   | Combined K of 0.25 on the 8 in. velocity head |
| Fittings and valves, ft | 2.4496 | 1.0245 | 4.7253 | 1.9763 |   |   |   |
| Pipe, fittings and valves, total, ft | 3.6819 | 1.4319 | 8.6713 | 3.2807 |   |   |   |
| Meets ES-M-07 2.2? | OK | OK | NO | OK |   |   | Process side 8 in. Tower side 10 in., the same size as the main it ties into. |
| 2. Condenser water pump, worst case Mode 2: exchanger and condenser in series, all 1,200 gpm through both |   |   |   |   |   |   |   |
|   | A, 8 in. | A, 10 in. | B, 8 in. | B, 10 in. | C, 8 in. | C, 10 in. | Notes |
| Existing head, ft | 70 | 70 | 70 | 70 | 70 | 70 |   |
| Exchanger cold side, ft | 7.854 | 7.854 | 12.012 | 12.012 | 21.021 | 21.021 |   |
| Tower side strainer, dirty, ft | 5 | 5 | 5 | 5 | 5 | 5 |   |
| New pipe, fittings and valves, ft | 8.6713 | 3.2807 | 8.6713 | 3.2807 | 8.6713 | 3.2807 |   |
| Total head at 1,200 gpm, ft | 91.5253 | 86.1347 | 95.6833 | 90.2927 | 104.692 | 99.3017 | The main valve between the tie-ins is closed in this mode, so it adds nothing. |
| 60 Hz curve at 1,200 gpm, ft | 101.999 | 101.999 | 101.999 | 101.999 | 101.999 | 101.999 |   |
| Allowed: 5% below the curve, ft | 96.8995 | 96.8995 | 96.8995 | 96.8995 | 96.8995 | 96.8995 |   |
| Margin below the curve, % | 0.1027 | 0.1555 | 0.0619 | 0.1148 | -0.0264 | 0.0264 |   |
| Brake horsepower | 34.2407 | 32.224 | 35.7962 | 33.7795 | 39.1666 | 37.1499 |   |
| Speed needed, Hz | 57.452 | 56.0956 | 58.4768 | 57.1447 | 60.6377 | 59.3542 | Pump affinity on the fitted curve |
| Meets ES-M-07 3.1 and 3.2? | OK | OK | OK | OK | NO | NO | C fails with either pipe size. |
| 3. Chilled water pump: exchanger and evaporator in series |   |   |   |   |   |   |   |
|   | A, 864 gpm | B, 864 gpm | C, 864 gpm | B, 886 gpm |   |   | Notes |
| Flow, gpm | 864 | 864 | 864 | 886 |   |   | 886 gpm is the highest hour in the trend, any season. At 960 gpm the margin would be 3%, so M-603 keeps the exchanger out above 900 gpm. |
| Existing head at that flow, ft | 99.27 | 99.27 | 99.27 | 102.069 |   |   | 45 ft held at PDT-101, the rest with flow squared |
| Exchanger hot side, ft | 4.389 | 6.699 | 11.55 | 7.0092 |   |   | Quote note 2: 1.8 power |
| Process side strainer, dirty, ft | 5 | 5 | 5 | 5.2579 |   |   |   |
| New pipe, fittings and valves, ft | 3.6819 | 3.6819 | 3.6819 | 3.8718 |   |   |   |
| Total head, ft | 112.341 | 114.651 | 119.502 | 118.208 |   |   |   |
| Allowed: 5% below the 60 Hz curve, ft | 132.762 | 132.762 | 132.762 | 131.77 |   |   |   |
| Margin below the curve, % | 0.1961 | 0.1796 | 0.1449 | 0.1478 |   |   |   |
| Brake horsepower | 31.0263 | 31.6642 | 33.004 | 33.4779 |   |   |   |
| Meets ES-M-07 3.1 and 3.2? | OK | OK | OK | OK |   |   |   |
| 4. Condenser bypass (CV-110) in Mode 3, in parallel with the idle lead condenser, whose valve stays open |   |   |   |   |   |   |   |
| Bypass loss if it carried all 1,200 gpm, ft | 4.2871 |   |   |   |   |   | 2 branch tees, 2 elbows, CV-110 and 2 isolation valves, 8 in. |
| Share of flow through bypass | 0.672 |   |   |   |   |   | Equal head loss in both paths |
| Bypass flow, gpm | 806.436 |   |   |   |   |   |   |
| Idle condenser flow, gpm | 393.564 |   |   |   |   |   | Keeps the chiller ready; CV-101 or CV-102 stays open |
| Head across the pair, ft | 1.9362 |   |   |   |   |   | Replaces the 18 ft condenser drop |
| 5. Condenser water pump by mode, and added power used in the hourly sheets |   |   |   |   |   |   |   |
|   | Mode 1 | Mode 2 | Mode 3 |   |   |   | Notes |
| Selection A, added head, ft | 0.1814 | 16.1347 | 0.0709 |   |   |   | Mode 1 is the open CV-108 in the main |
| Selection B, added head, ft | 0.1814 | 20.2927 | 4.2289 |   |   |   |   |
| Selection C, added head, ft | 0.1814 | 29.3017 | 13.2379 |   |   |   |   |
| Selection A, added pump input, kW | 0.0555 | 4.9328 | 0.0217 |   |   |   |   |
| Selection B, added pump input, kW | 0.0555 | 6.204 | 1.2929 |   |   |   |   |
| Selection C, added pump input, kW | 0.0555 | 8.9583 | 4.0471 |   |   |   |   |
| Selection B, total head, ft | 70.1814 | 90.2927 | 74.2289 |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Changeover**

| Changeover points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Highest wet-bulb at which the tower, fans at 100%, makes the water each exchanger needs to carry the whole load at 55 °F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Tower leaving water at 100% fan for the range at each load, °F |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, tons | CHW flow, gpm | CHW return, °F | Tower range, °F | 20 °F WB | 25 °F WB | 30 °F WB | 35 °F WB | 40 °F WB | 45 °F WB | 50 °F WB | 55 °F WB | 60 °F WB | 65 °F WB | 70 °F WB | 75 °F WB |
| 60 | 480 | 58 | 1.2 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 80 | 480 | 59 | 1.6 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 100 | 480 | 60 | 2 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 120 | 480 | 61 | 2.4 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 140 | 480 | 62 | 2.8 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 160 | 480 | 63 | 3.2 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 180 | 480 | 64 | 3.6 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 200 | 480 | 65 | 4 | 31.9 | 36.1 | 40.2 | 44.3 | 48.3 | 52.4 | 56.5 | 60.7 | 64.9 | 69.2 | 73.5 | 77.9 |
| 220 | 528 | 65 | 4.4 | 32.92 | 37.02 | 41.04 | 45.06 | 48.98 | 53 | 57.04 | 61.16 | 65.3 | 69.54 | 73.8 | 78.14 |
| 240 | 576 | 65 | 4.8 | 33.94 | 37.94 | 41.88 | 45.82 | 49.66 | 53.6 | 57.58 | 61.62 | 65.7 | 69.88 | 74.1 | 78.38 |
| 260 | 624 | 65 | 5.2 | 34.96 | 38.86 | 42.72 | 46.58 | 50.34 | 54.2 | 58.12 | 62.08 | 66.1 | 70.22 | 74.4 | 78.62 |
| 280 | 672 | 65 | 5.6 | 35.98 | 39.78 | 43.56 | 47.34 | 51.02 | 54.8 | 58.66 | 62.54 | 66.5 | 70.56 | 74.7 | 78.86 |
| 300 | 720 | 65 | 6 | 37 | 40.7 | 44.4 | 48.1 | 51.7 | 55.4 | 59.2 | 63 | 66.9 | 70.9 | 75 | 79.1 |
| 320 | 768 | 65 | 6.4 | 37.86 | 41.5 | 45.12 | 48.76 | 52.3 | 55.94 | 59.66 | 63.42 | 67.26 | 71.2 | 75.26 | 79.32 |
| 340 | 816 | 65 | 6.8 | 38.72 | 42.3 | 45.84 | 49.42 | 52.9 | 56.48 | 60.12 | 63.84 | 67.62 | 71.5 | 75.52 | 79.54 |
| 360 | 864 | 65 | 7.2 | 39.58 | 43.1 | 46.56 | 50.08 | 53.5 | 57.02 | 60.58 | 64.26 | 67.98 | 71.8 | 75.78 | 79.76 |
| Range below 4 °F uses the 4 °F column, the lowest in the tower tables. That is conservative at light load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Wet-bulb limit for Mode 3 (tower carries the load) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, tons | Selection A |   |   | Selection B (selected) |   |   | Selection C |   |   | Selection B in the PLC |   |   |   |   |   |
|   | Effective-ness | Tower water needed, °F | Wet-bulb limit, °F | Effective-ness | Tower water needed, °F | Wet-bulb limit, °F | Effective-ness | Tower water needed, °F | Wet-bulb limit, °F | Enter at or below, °F | Leave above, °F |   |   |   |   |
| 60 | 0.8836 | 54.605 | 47.689 | 0.9513 | 54.8463 | 47.9833 | 0.9792 | 54.9364 | 48.0932 | 45.4833 | 47.4833 |   |   |   |   |
| 80 | 0.8836 | 54.4733 | 47.5284 | 0.9513 | 54.7951 | 47.9208 | 0.9792 | 54.9152 | 48.0673 | 45.4208 | 47.4208 |   |   |   |   |
| 100 | 0.8836 | 54.3416 | 47.3678 | 0.9513 | 54.7438 | 47.8583 | 0.9792 | 54.894 | 48.0414 | 45.3583 | 47.3583 |   |   |   |   |
| 120 | 0.8836 | 54.2099 | 47.2073 | 0.9513 | 54.6926 | 47.7959 | 0.9792 | 54.8728 | 48.0156 | 45.2959 | 47.2959 |   |   |   |   |
| 140 | 0.8836 | 54.0783 | 47.0467 | 0.9513 | 54.6414 | 47.7334 | 0.9792 | 54.8516 | 47.9897 | 45.2334 | 47.2334 |   |   |   |   |
| 160 | 0.8836 | 53.9466 | 46.8861 | 0.9513 | 54.5901 | 47.6709 | 0.9792 | 54.8304 | 47.9639 | 45.1709 | 47.1709 |   |   |   |   |
| 180 | 0.8836 | 53.8149 | 46.7255 | 0.9513 | 54.5389 | 47.6084 | 0.9792 | 54.8092 | 47.938 | 45.1084 | 47.1084 |   |   |   |   |
| 200 | 0.8836 | 53.6833 | 46.5649 | 0.9513 | 54.4877 | 47.5459 | 0.9792 | 54.788 | 47.9122 | 45.0459 | 47.0459 |   |   |   |   |
| 220 | 0.8544 | 53.2953 | 45.3655 | 0.9318 | 54.2677 | 46.569 | 0.9673 | 54.6619 | 47.0568 | 44.069 | 46.069 |   |   |   |   |
| 240 | 0.825 | 52.8783 | 44.0841 | 0.9102 | 54.0138 | 45.5199 | 0.9527 | 54.5031 | 46.1346 | 43.0199 | 45.0199 |   |   |   |   |
| 260 | 0.796 | 52.4374 | 42.7168 | 0.8873 | 53.7304 | 44.3918 | 0.9358 | 54.3135 | 45.1448 | 41.8918 | 43.8918 |   |   |   |   |
| 280 | 0.7679 | 51.977 | 41.2659 | 0.8637 | 53.4217 | 43.1768 | 0.9171 | 54.0958 | 44.0685 | 40.6768 | 42.6768 |   |   |   |   |
| 300 | 0.7408 | 51.5005 | 39.723 | 0.8397 | 53.0913 | 41.8801 | 0.8971 | 53.8528 | 42.9092 | 39.3801 | 41.3801 |   |   |   |   |
| 320 | 0.7148 | 51.0107 | 38.179 | 0.8158 | 52.7424 | 40.6077 | 0.8762 | 53.5875 | 41.7685 | 38.1077 | 40.1077 |   |   |   |   |
| 340 | 0.6901 | 50.5097 | 36.5656 | 0.7922 | 52.3777 | 39.2496 | 0.8549 | 53.3026 | 40.5623 | 36.7496 | 38.7496 |   |   |   |   |
| 360 | 0.6666 | 49.9992 | 34.8853 | 0.7692 | 51.9995 | 37.8063 | 0.8334 | 53.0006 | 39.2699 | 35.3063 | 37.3063 |   |   |   |   |
| Mode 2 limits: enter at or below TR\_on and leave above TR\_off (Inputs). Basis is on the Trim\_limit sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Trim\_limit**

| Mode 2 limit, selection B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net saving against today at each load and wet-bulb. Where it reaches zero, Mode 2 stops paying for its fan and pump power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net saving, kW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, tons | 44 °F WB | 46 °F WB | 48 °F WB | 50 °F WB | 52 °F WB | 54 °F WB | 56 °F WB | 58 °F WB | 60 °F WB | Zero at, °F WB |   |   |   |   |   |
| 150 | 18.103 | 17.4696 | 16.4109 | 14.4719 | 10.2605 | -0.7898 | -13.0913 | -19.3524 | -20.6975 | 53.857 |   |   |   |   |   |
| 200 | 36.7068 | 35.7345 | 34.0372 | 30.7448 | 23.0008 | 8.3249 | -2.5332 | -11.6162 | -18.4295 | 55.5334 |   |   |   |   |   |
| 250 | 51.9766 | 49.0336 | 43.4301 | 31.2307 | 18.7437 | 8.7138 | 0.1897 | -12.6213 | -17.2091 | 56.0296 |   |   |   |   |   |
| 300 | 59.1072 | 51.8034 | 38.9002 | 28.0933 | 19.57 | 6.2884 | -6.7513 | -14.8876 | -16.5255 | 54.9645 |   |   |   |   |   |
| 350 | 64.7773 | 53.5438 | 45.0406 | 32.2656 | 18.8186 | 3.8876 | -12.2594 | -14.3831 | -15.687 | 54.4815 |   |   |   |   |   |
| Mode 2 is entered at 52 °F and left above 54 °F. Part of this saving comes from colder condenser water at the chiller, not from the exchanger; see Model\_check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, tons | Wet-bulb, °F | CHW flow, gpm | CHW return, °F | Effect-iveness | Wet-bulb index | Wet-bulb fraction | Range position, Mode 2 | Tower at 100%, °F | Tower at 50%, °F | Tower water, °F | Exchanger, tons | Entering condenser, °F | Fan speed | Chiller, kW | Fans and panel, kW |
| 150 | 44 | 480 | 62.5 | 0.9513 | 4 | 0.8 | 0 | 51.58 | 58.1 | 60.0787 | 46.0665 | 61 | 0.4318 | 47.3349 | 2.5161 |
| 150 | 46 | 480 | 62.5 | 0.9513 | 5 | 0.2 | 0 | 53.22 | 59.5 | 60.0787 | 46.0665 | 61 | 0.4773 | 47.3349 | 3.1877 |
| 150 | 48 | 480 | 62.5 | 0.9513 | 5 | 0.6 | 0 | 54.86 | 60.9 | 60.0787 | 46.0665 | 61 | 0.5374 | 47.3349 | 4.2946 |
| 150 | 50 | 480 | 62.5 | 0.9513 | 6 | 0 | 0 | 56.5 | 62.3 | 60.0787 | 46.0665 | 61 | 0.6208 | 47.3349 | 6.2953 |
| 150 | 52 | 480 | 62.5 | 0.9513 | 6 | 0.4 | 0 | 58.18 | 63.74 | 60.0787 | 46.0665 | 61 | 0.7487 | 47.3349 | 10.5891 |
| 150 | 54 | 480 | 62.5 | 0.9513 | 6 | 0.8 | 0 | 59.86 | 65.18 | 60.0787 | 46.0665 | 61 | 0.9615 | 47.3349 | 21.7524 |
| 150 | 56 | 480 | 62.5 | 0.9513 | 7 | 0.2 | 0 | 61.54 | 66.64 | 61.54 | 18.2643 | 61.9053 | 1 | 57.1574 | 24.4 |
| 150 | 58 | 480 | 62.5 | 0.9513 | 7 | 0.6 | 0 | 63.22 | 68.12 | 63.22 | 0 | 63.22 | 1 | 63.681 | 24.4 |
| 150 | 60 | 480 | 62.5 | 0.9513 | 8 | 0 | 0 | 64.9 | 69.6 | 64.9 | 0 | 64.9 | 1 | 65.445 | 24.4 |
| 200 | 44 | 480 | 65 | 0.9513 | 4 | 0.8 | 0.1137 | 51.9303 | 58.6801 | 59.2182 | 110 | 61.4182 | 0.4801 | 41.6245 | 3.2344 |
| 200 | 46 | 480 | 65 | 0.9513 | 5 | 0.2 | 0.1137 | 53.5544 | 60.0596 | 59.2182 | 110 | 61.4182 | 0.5356 | 41.6245 | 4.2576 |
| 200 | 48 | 480 | 65 | 0.9513 | 5 | 0.6 | 0.1137 | 55.1807 | 61.4414 | 59.2182 | 110 | 61.4182 | 0.6106 | 41.6245 | 6.0191 |
| 200 | 50 | 480 | 65 | 0.9513 | 6 | 0 | 0.1137 | 56.8071 | 62.8232 | 59.2182 | 110 | 61.4182 | 0.7176 | 41.6245 | 9.3939 |
| 200 | 52 | 480 | 65 | 0.9513 | 6 | 0.4 | 0.1137 | 58.4689 | 64.2405 | 59.2182 | 110 | 61.4182 | 0.8877 | 41.6245 | 17.2483 |
| 200 | 54 | 480 | 65 | 0.9513 | 6 | 0.8 | 0.1137 | 60.1307 | 65.6577 | 60.1307 | 92.6398 | 61.9835 | 1 | 49.2999 | 24.4 |
| 200 | 56 | 480 | 65 | 0.9513 | 7 | 0.2 | 0.1137 | 61.7948 | 67.0972 | 61.7948 | 60.9803 | 63.0144 | 1 | 60.3826 | 24.4 |
| 200 | 58 | 480 | 65 | 0.9513 | 7 | 0.6 | 0.1137 | 63.4611 | 68.559 | 63.4611 | 29.2775 | 64.0467 | 1 | 69.8141 | 24.4 |
| 200 | 60 | 480 | 65 | 0.9513 | 8 | 0 | 0.1137 | 65.1275 | 70.0208 | 65.1275 | 0 | 65.1275 | 1 | 77.1836 | 24.4 |
| 250 | 44 | 600 | 65 | 0.8989 | 4 | 0.8 | 0.6422 | 53.5579 | 61.3751 | 57.8804 | 160 | 61.0804 | 0.6487 | 41.3995 | 7.0984 |
| 250 | 46 | 600 | 65 | 0.8989 | 5 | 0.2 | 0.6422 | 55.108 | 62.6595 | 57.8804 | 160 | 61.0804 | 0.7371 | 41.3995 | 10.1311 |
| 250 | 48 | 600 | 65 | 0.8989 | 5 | 0.6 | 0.6422 | 56.6709 | 63.9568 | 57.8804 | 160 | 61.0804 | 0.8621 | 41.3995 | 15.8489 |
| 250 | 50 | 600 | 65 | 0.8989 | 6 | 0 | 0.6422 | 58.2339 | 65.254 | 58.2339 | 152.055 | 61.275 | 1 | 45.195 | 24.4 |
| 250 | 52 | 600 | 65 | 0.8989 | 6 | 0.4 | 0.6422 | 59.8111 | 66.5656 | 59.8111 | 116.61 | 62.1433 | 1 | 57.8777 | 24.4 |
| 250 | 54 | 600 | 65 | 0.8989 | 6 | 0.8 | 0.6422 | 61.3884 | 67.8771 | 61.3884 | 81.1641 | 63.0117 | 1 | 68.1746 | 24.4 |
| 250 | 56 | 600 | 65 | 0.8989 | 7 | 0.2 | 0.6422 | 62.9785 | 69.2215 | 62.9785 | 45.4299 | 63.8871 | 1 | 77.0927 | 24.4 |
| 250 | 58 | 600 | 65 | 0.8989 | 7 | 0.6 | 0.6422 | 64.5814 | 70.5988 | 64.5814 | 9.407 | 64.7695 | 1 | 90.5134 | 24.4 |
| 250 | 60 | 600 | 65 | 0.8989 | 8 | 0 | 0.6422 | 66.1843 | 71.976 | 66.1843 | 0 | 66.1843 | 1 | 96.0726 | 24.4 |
| 300 | 44 | 720 | 65 | 0.8397 | 4 | 0.8 | 1.1706 | 55.1309 | 63.9302 | 56.9382 | 203.09 | 61 | 0.8361 | 44.5204 | 14.5095 |
| 300 | 46 | 720 | 65 | 0.8397 | 5 | 0.2 | 1.1706 | 56.607 | 65.1229 | 56.9382 | 203.09 | 61 | 0.9645 | 44.5204 | 21.9532 |
| 300 | 48 | 720 | 65 | 0.8397 | 5 | 0.6 | 1.1706 | 58.0997 | 66.3356 | 58.0997 | 173.83 | 61.5763 | 1 | 55.1571 | 24.4 |
| 300 | 50 | 720 | 65 | 0.8397 | 6 | 0 | 1.1706 | 59.5924 | 67.5483 | 59.5924 | 136.226 | 62.3169 | 1 | 66.1956 | 24.4 |
| 300 | 52 | 720 | 65 | 0.8397 | 6 | 0.4 | 1.1706 | 61.0988 | 68.7678 | 61.0988 | 98.2788 | 63.0643 | 1 | 75.0258 | 24.4 |
| 300 | 54 | 720 | 65 | 0.8397 | 6 | 0.8 | 1.1706 | 62.6051 | 69.9874 | 62.6051 | 60.3313 | 63.8117 | 1 | 88.7267 | 24.4 |
| 300 | 56 | 720 | 65 | 0.8397 | 7 | 0.2 | 1.1706 | 64.128 | 71.2435 | 64.128 | 21.966 | 64.5674 | 1 | 102.381 | 24.4 |
| 300 | 58 | 720 | 65 | 0.8397 | 7 | 0.6 | 1.1706 | 65.6676 | 72.5362 | 65.6676 | 0 | 65.6676 | 1 | 111.462 | 24.4 |
| 300 | 60 | 720 | 65 | 0.8397 | 8 | 0 | 1.1706 | 67.2071 | 73.8289 | 67.2071 | 0 | 67.2071 | 1 | 114.603 | 24.4 |
| 350 | 44 | 840 | 65 | 0.7807 | 4 | 0.8 | 1.699 | 56.5894 | 66.1919 | 56.5894 | 229.802 | 61.1854 | 1 | 52.9331 | 24.4 |
| 350 | 46 | 840 | 65 | 0.7807 | 5 | 0.2 | 1.699 | 57.9915 | 67.3001 | 57.9915 | 191.492 | 61.8213 | 1 | 64.3729 | 24.4 |
| 350 | 48 | 840 | 65 | 0.7807 | 5 | 0.6 | 1.699 | 59.3997 | 68.4282 | 59.3997 | 153.017 | 62.46 | 1 | 73.1422 | 24.4 |
| 350 | 50 | 840 | 65 | 0.7807 | 6 | 0 | 1.699 | 60.8078 | 69.5564 | 60.8078 | 114.543 | 63.0987 | 1 | 86.2571 | 24.4 |
| 350 | 52 | 840 | 65 | 0.7807 | 6 | 0.4 | 1.699 | 62.2719 | 70.7125 | 62.2719 | 74.5398 | 63.7627 | 1 | 100.164 | 24.4 |
| 350 | 54 | 840 | 65 | 0.7807 | 6 | 0.8 | 1.699 | 63.736 | 71.8686 | 63.736 | 34.5372 | 64.4267 | 1 | 115.727 | 24.4 |
| 350 | 56 | 840 | 65 | 0.7807 | 7 | 0.2 | 1.699 | 65.2061 | 73.0507 | 65.2061 | 0 | 65.2061 | 1 | 132.79 | 24.4 |
| 350 | 58 | 840 | 65 | 0.7807 | 7 | 0.6 | 1.699 | 66.6822 | 74.2589 | 66.6822 | 0 | 66.6822 | 1 | 136.304 | 24.4 |
| 350 | 60 | 840 | 65 | 0.7807 | 8 | 0 | 1.699 | 68.1583 | 75.467 | 68.1583 | 0 | 68.1583 | 1 | 139.817 | 24.4 |

… (more columns in the original file)

**Sheet: Monthly**

| Monthly results, selection B |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mode hours exclude the five hours on March 10, 2026 with no trend data. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Mode 1, h | Mode 2, h | Mode 3, h | No data, h | Baseline, kWh | Chiller saved, kWh | Tower fans, kWh | CWP, kWh | CHWP, kWh | Net saved, kWh | Net saved, \$ | Average wet-bulb, °F | Average load, tons |
| 2025-08-01 | 734 | 10 | 0 | 0 | 110062 | 519.256 | -224.735 | -102.742 | -30.3458 | 161.433 | 8.3299 | 62.2796 | 248.093 |
| 2025-09-01 | 591 | 129 | 0 | 0 | 98758.5 | 6457.03 | -2258.02 | -833.086 | -129.853 | 3236.07 | 166.981 | 58.1065 | 234.504 |
| 2025-10-01 | 205 | 488 | 51 | 0 | 113516 | 36556.6 | -9235.48 | -3104.85 | -873.539 | 23342.7 | 1204.48 | 50.0843 | 274.257 |
| 2025-11-01 | 0 | 105 | 615 | 0 | 106171 | 75774.7 | -3966.13 | -1446.53 | -1120.34 | 69241.7 | 3572.87 | 32.6658 | 263.267 |
| 2025-12-01 | 0 | 70 | 674 | 0 | 107042 | 77542.9 | -3298.23 | -1305.67 | -1150.7 | 71788.3 | 3704.27 | 27.9026 | 254.134 |
| 2026-01-01 | 0 | 192 | 552 | 0 | 129197 | 89768.6 | -5635.83 | -1904.83 | -1809.08 | 80418.8 | 4149.61 | 31.6702 | 316.745 |
| 2026-02-01 | 0 | 195 | 477 | 0 | 119614 | 82050.4 | -6147.87 | -1826.47 | -1724.17 | 72351.9 | 3733.36 | 33.6879 | 324.759 |
| 2026-03-01 | 77 | 376 | 286 | 5 | 126256 | 64831.8 | -8297.92 | -2706.73 | -1512.75 | 52314.4 | 2699.42 | 41.9985 | 309.628 |
| 2026-04-01 | 119 | 330 | 271 | 0 | 110121 | 53835.9 | -7399.3 | -2404.28 | -1030.55 | 43001.8 | 2218.89 | 44.9017 | 274.782 |
| 2026-05-01 | 389 | 275 | 80 | 0 | 120445 | 27040.6 | -5594.77 | -1831.1 | -652.163 | 18962.6 | 978.47 | 53.219 | 286.34 |
| 2026-06-01 | 712 | 8 | 0 | 0 | 123000 | 372.928 | -170.6 | -89.1136 | -47.6648 | 65.5497 | 3.3824 | 61.9203 | 292 |
| 2026-07-01 | 744 | 0 | 0 | 0 | 109221 | 0 | 0 | -41.2562 | -15.5504 | -56.8066 | -2.9312 | 64.387 | 233.113 |
| Year | 3571 | 2178 | 3006 | 5 | 1,373,403.30 | 514751 | -52228.9 | -17596.7 | -10096.7 | 434828 | 22437.1 |   |   |
| Positive = less energy than today. Negative = added fan or pump energy. |   |   |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Model against measured data, and operating limits over the whole year, selection B. |   |   |   |   |
| Check | Result | Compare with | Status | Comment |
| Chiller kWh, table at trend conditions | 1,025,997.60 | 1,026,034.70 | OK | Table and measured chiller energy agree, so no correction is applied |
| Fan and panel kWh, tower table at trend conditions | 39449.9 | 39781.3 | OK | Supports using the tables below 50% speed, where they are extended by the 100% to 50% trend |
| Process ton-hours, 500 x gpm x temperature difference | 2,413,268.90 | 2413366 | OK | Trend load is consistent with its own flow and temperatures |
| Hours accounted for | 8760 | 8760 | OK | 8,755 hours of data plus 5 with none. No saving is claimed for the 5 |
| Most mode changes in any 24 h | 5 | 6 | OK | ES-M-07 5.4. Hour-average data; the PLC also counts and locks out |
| Mode changes in the year | 356 |   | info |   |
| Mode 3 hours in which the tower cannot reach its setpoint | 0 | 0 | OK | Supply holds 55 °F in every Mode 3 hour |
| Lowest tower water temperature, °F | 52.0046 | 42 | OK | ES-M-07 5.5. Above the 40 °F basin heater thermostat, so no added heater energy |
| Lowest entering condenser water with a chiller running, °F | 61 | 60 | OK | Chiller panel limit |
| Lowest chiller load in Mode 2, tons | 90 | 80 | OK | Below 80 tons the chiller is on hot gas |
| Highest exchanger load, tons | 352 | 360 | OK | Design duty 360 tons |
| Highest chilled water flow with exchanger in circuit, gpm | 878 |   | info | Design 864 gpm. Evaporator limits 430 to 1,150 gpm |
| Net saving as % of baseline plant energy | 0.3166 |   | info |   |
| Monthly total equals hourly total | 434828 | 434828 | OK |   |
| Saving from a lower tower setpoint alone, no exchanger, kWh | 60220.2 |   | info | Not included in the result. Same plant, TT-103 setpoint at RST\_sp all year instead of 72 °F |

**Sheet: IO\_power**

| Control power and I/O against what is spare |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Spare counts: equipment data workbook and walkdown notes, 8/13/26. |   |   |   |   |   |   |   |
| Tag | Device | DI | DO | AI | AO | VA each | Note |
| CV-106 | CHW main valve, modulating | 2 | 0 | 0 | 1 | 80 | 0-10 VDC |
| CV-107 | Exchanger process inlet valve | 2 | 1 | 0 | 0 | 80 |   |
| CV-108 | CWS main valve | 2 | 1 | 0 | 0 | 80 |   |
| CV-109 | Exchanger tower inlet valve | 2 | 1 | 0 | 0 | 80 |   |
| CV-110 | Condenser bypass valve, modulating | 2 | 0 | 0 | 1 | 80 | 0-10 VDC |
| TT-106 | Exchanger process outlet temperature | 0 | 0 | 1 | 0 | 0 | 4-20 mA, loop power 24 VDC |
| TT-107 | Exchanger tower outlet temperature | 0 | 0 | 1 | 0 | 0 | 4-20 mA |
| PDT-102 | Exchanger tower side differential | 0 | 0 | 1 | 0 | 0 | 4-20 mA |
| CH-1 AO-3 | CH-1 head pressure output | 0 | 0 | 1 | 0 | 0 | 0-10 VDC; needs a 4-20 mA signal converter |
| CH-2 AO-3 | CH-2 head pressure output | 0 | 0 | 1 | 0 | 0 | 0-10 VDC; needs a 4-20 mA signal converter |
| CWP-1 | Speed reference | 0 | 0 | 0 | 1 | 0 | Drive is fixed at 51.8 Hz today |
| CWP-2 | Speed reference | 0 | 0 | 0 | 1 | 0 | Drive is fixed at 51.8 Hz today |
|   | Used | 10 | 3 | 5 | 4 | 400 |   |
|   | Spare | 16 | 12 | 8 | 6 | 500 |   |
|   | Left | 6 | 9 | 3 | 2 | 100 |   |
| 80 VA is the most each actuator may draw, set here so that all five can move at once on the 500 VA spare. Confirm with the valve submittal. The expansion slot stays free. |   |   |   |   |   |   |   |

**Sheet: Tables**

| Manufacturer tables |   |   |   |   |   |
|---|---|---|---|---|---|
| Tower: Meridian MT-20-41873, 1,200 gpm. Chiller: equipment data workbook. Exchanger: Ogallala quote 26-0817. |   |   |   |   |   |
| Tower leaving water, °F, 100% fan speed |   |   |   |   |   |
| Wet-bulb, °F | 4 °F range | 6 °F range | 8 °F range | 10 °F range |   |
| 20 | 31.9 | 37 | 41.3 | 45.1 |   |
| 25 | 36.1 | 40.7 | 44.7 | 48.1 |   |
| 30 | 40.2 | 44.4 | 48 | 51.2 |   |
| 35 | 44.3 | 48.1 | 51.4 | 54.3 |   |
| 40 | 48.3 | 51.7 | 54.7 | 57.3 |   |
| 45 | 52.4 | 55.4 | 58.1 | 60.4 |   |
| 50 | 56.5 | 59.2 | 61.5 | 63.6 |   |
| 55 | 60.7 | 63 | 65.1 | 66.9 |   |
| 60 | 64.9 | 66.9 | 68.7 | 70.3 |   |
| 65 | 69.2 | 70.9 | 72.4 | 73.8 |   |
| 70 | 73.5 | 75 | 76.3 | 77.5 |   |
| 75 | 77.9 | 79.1 | 80.2 | 81.2 |   |
| Tower leaving water, °F, 75% fan speed |   |   |   |   |   |
| Wet-bulb, °F | 4 °F range | 6 °F range | 8 °F range | 10 °F range |   |
| 20 | 35.3 | 41.4 | 46.6 | 51 |   |
| 25 | 39.2 | 44.8 | 49.6 | 53.6 |   |
| 30 | 43.1 | 48.3 | 52.6 | 56.3 |   |
| 35 | 47 | 51.6 | 55.6 | 59 |   |
| 40 | 50.8 | 55 | 58.6 | 61.7 |   |
| 45 | 54.7 | 58.4 | 61.7 | 64.5 |   |
| 50 | 58.6 | 61.9 | 64.9 | 67.4 |   |
| 55 | 62.5 | 65.5 | 68.1 | 70.4 |   |
| 60 | 66.5 | 69.2 | 71.5 | 73.5 |   |
| 65 | 70.6 | 72.9 | 74.9 | 76.7 |   |
| 70 | 74.8 | 76.8 | 78.5 | 80 |   |
| 75 | 79 | 80.7 | 82.2 | 83.5 |   |
| Tower leaving water, °F, 50% fan speed |   |   |   |   |   |
| Wet-bulb, °F | 4 °F range | 6 °F range | 8 °F range | 10 °F range |   |
| 20 | 41.4 | 49.1 | 55.4 | 60.5 |   |
| 25 | 44.9 | 52 | 57.8 | 62.6 |   |
| 30 | 48.4 | 55 | 60.3 | 64.8 |   |
| 35 | 51.8 | 57.9 | 62.8 | 67 |   |
| 40 | 55.3 | 60.8 | 65.4 | 69.2 |   |
| 45 | 58.8 | 63.8 | 68 | 71.5 |   |
| 50 | 62.3 | 66.9 | 70.7 | 73.9 |   |
| 55 | 65.9 | 70 | 73.5 | 76.4 |   |
| 60 | 69.6 | 73.3 | 76.4 | 79.1 |   |
| 65 | 73.4 | 76.7 | 79.4 | 81.8 |   |
| 70 | 77.3 | 80.1 | 82.6 | 84.7 |   |
| 75 | 81.2 | 83.7 | 85.9 | 87.7 |   |
| Chiller kW per ton at 55 °F leaving |   |   |   |   |   |
| Load, % of 400 tons | 60 °F entering | 65 °F entering | 70 °F entering | 75 °F entering | 80 °F entering |
| 25 | 0.452 | 0.489 | 0.53 | 0.575 | 0.624 |
| 50 | 0.352 | 0.385 | 0.421 | 0.461 | 0.505 |
| 75 | 0.336 | 0.367 | 0.401 | 0.438 | 0.479 |
| 100 | 0.358 | 0.389 | 0.423 | 0.46 | 0.501 |
| Exchanger quote |   |   |   |   |   |
| Item | Selection A | Selection B | Selection C |   |   |
| Model | GX-85-97 | GX-85-143 | GX-85H-205 |   |   |
| UA in service, Btu/h-°F | 686000 | 1017000 | 1351000 |   |   |
| Hot side drop at 864 gpm, psi | 1.9 | 2.9 | 5 |   |   |
| Cold side drop at 1,200 gpm, psi | 3.4 | 5.2 | 9.1 |   |   |
| Cold side in, °F | 50 | 52 | 53 |   |   |
| Cold side out, °F | 57.2 | 59.2 | 60.2 |   |   |
| Quoted LMTD, °F | 6.3 | 4.25 | 3.2 |   |   |
| Length, in. | 68 | 88 | 118 |   |   |

… (5 more rows in the original file)

**Sheet: Trend**

| Hourly trend, August 2025 to July 2026, and terms shared by all three selections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to P are the plant export, unchanged. Columns R on are calculated. Hour beginning, Central Standard Time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Dry-bulb, °F | Wet-bulb, °F | Lines running | Process load, tons | CHW flow, gpm | CHW supply, °F | CHW return, °F | Lead chiller | Chiller, kW | Tower supply, °F | Condenser return, °F | Tower fans and panel, kW | CWP, kW | CHWP, kW | Status |
| 2025-08-01 | 71.5 | 62.2 | 5 | 299 | 721 | 54.9 | 64.8 | CH-2 | 122.7 | 72.2 | 78.9 | 9.4 | 21.5 | 15.3 | OK |
| 2025-08-01 01:00 | 70.7 | 62 | 5 | 296 | 706 | 54.8 | 64.8 | CH-2 | 123.2 | 72.1 | 78.7 | 8.8 | 21.6 | 14.7 | OK |
| 2025-08-01 02:00 | 69.6 | 61.4 | 5 | 290 | 704 | 55 | 64.9 | CH-2 | 122 | 71.7 | 78.2 | 7.5 | 21.6 | 14.8 | OK |
| 2025-08-01 03:00 | 68.8 | 60.9 | 5 | 285 | 695 | 55.3 | 65.1 | CH-2 | 117.7 | 71.7 | 78.1 | 6.5 | 21.4 | 14.4 | OK |
| 2025-08-01 04:00 | 68.2 | 60 | 5 | 283 | 688 | 55.3 | 65.1 | CH-2 | 122.1 | 72.1 | 78.5 | 5.4 | 21.4 | 14 | OK |
| 2025-08-01 05:00 | 69.3 | 60.6 | 5 | 278 | 695 | 55.1 | 64.7 | CH-2 | 119.4 | 72.6 | 78.9 | 5.8 | 21.4 | 14.2 | OK |
| 2025-08-01 06:00 | 70.7 | 60.9 | 5 | 280 | 704 | 55.2 | 64.8 | CH-2 | 119.7 | 72.7 | 79 | 6.3 | 21.2 | 14.5 | OK |
| 2025-08-01 07:00 | 72.9 | 61.7 | 5 | 284 | 697 | 55.1 | 64.9 | CH-2 | 120.6 | 72.6 | 79 | 7.6 | 21.3 | 14.5 | OK |
| 2025-08-01 08:00 | 75.7 | 63.3 | 5 | 289 | 732 | 54.9 | 64.4 | CH-2 | 122.2 | 72.2 | 78.6 | 11.3 | 21.2 | 15.8 | OK |
| 2025-08-01 09:00 | 80.9 | 64.9 | 2 | 155 | 480 | 54.7 | 62.5 | CH-2 | 76.9 | 72.4 | 75.9 | 4.1 | 21.4 | 7.5 | OK |
| 2025-08-01 10:00 | 81.3 | 63.7 | 2 | 160 | 480 | 54.5 | 62.5 | CH-2 | 77.9 | 72.4 | 76 | 3.2 | 21.5 | 7.5 | OK |
| 2025-08-01 11:00 | 85.5 | 65.3 | 2 | 155 | 480 | 54.9 | 62.7 | CH-2 | 74.8 | 72.3 | 75.8 | 4.7 | 21.3 | 7.6 | OK |
| 2025-08-01 12:00 | 86.9 | 65.7 | 2 | 173 | 480 | 55 | 63.6 | CH-2 | 80.2 | 72.2 | 76.1 | 6.9 | 21.6 | 7.5 | OK |
| 2025-08-01 13:00 | 89.2 | 66.6 | 2 | 174 | 480 | 54.7 | 63.5 | CH-2 | 80.1 | 71.8 | 75.7 | 9.9 | 21.4 | 7.5 | OK |
| 2025-08-01 14:00 | 90.7 | 66.9 | 2 | 173 | 480 | 55.2 | 63.8 | CH-2 | 79.9 | 71.6 | 75.5 | 11 | 21.4 | 7.6 | OK |
| 2025-08-01 15:00 | 91.8 | 67.4 | 2 | 173 | 480 | 55.4 | 64 | CH-2 | 80.5 | 71.7 | 75.6 | 13.9 | 21.6 | 7.7 | OK |
| 2025-08-01 16:00 | 91 | 67.5 | 2 | 172 | 480 | 55.2 | 63.8 | CH-2 | 80.6 | 71.9 | 75.7 | 14.4 | 21.5 | 7.6 | OK |
| 2025-08-01 17:00 | 89.1 | 65.7 | 2 | 174 | 480 | 55.3 | 64 | CH-2 | 78.4 | 71.6 | 75.5 | 7.1 | 21.4 | 7.6 | OK |
| 2025-08-01 18:00 | 88.4 | 66.4 | 2 | 168 | 480 | 55 | 63.4 | CH-2 | 81.1 | 72.3 | 76.1 | 8.4 | 21.5 | 7.4 | OK |
| 2025-08-01 19:00 | 86 | 66.5 | 2 | 169 | 480 | 55.3 | 63.7 | CH-2 | 79.9 | 71.4 | 75.2 | 8.9 | 21.4 | 7.7 | OK |
| 2025-08-01 20:00 | 82.2 | 65.3 | 2 | 164 | 480 | 55.1 | 63.3 | CH-2 | 77.3 | 72.1 | 75.8 | 5.3 | 21.6 | 7.5 | OK |
| 2025-08-01 21:00 | 81 | 65.2 | 2 | 170 | 480 | 55 | 63.5 | CH-2 | 80.6 | 72.4 | 76.3 | 5.6 | 21.5 | 7.6 | OK |
| 2025-08-01 22:00 | 78.7 | 65 | 2 | 168 | 480 | 54.8 | 63.2 | CH-2 | 82.2 | 72.1 | 75.9 | 5.1 | 21.4 | 7.6 | OK |
| 2025-08-01 23:00 | 77.3 | 64.3 | 2 | 166 | 480 | 54.8 | 63.1 | CH-2 | 79.4 | 72.2 | 76 | 4 | 21.3 | 7.3 | OK |
| 2025-08-02 | 74.6 | 62.9 | 2 | 166 | 480 | 55.1 | 63.4 | CH-2 | 77.8 | 72.1 | 75.8 | 2.9 | 21.2 | 7.5 | OK |
| 2025-08-02 01:00 | 74.1 | 62.7 | 2 | 164 | 480 | 55.1 | 63.3 | CH-2 | 77.5 | 71.7 | 75.4 | 2.7 | 21.6 | 7.5 | OK |
| 2025-08-02 02:00 | 72.3 | 62.1 | 2 | 157 | 480 | 55 | 62.9 | CH-2 | 74 | 72 | 75.6 | 2.2 | 21.4 | 7.7 | OK |
| 2025-08-02 03:00 | 73.9 | 63.5 | 2 | 156 | 480 | 55.4 | 63.2 | CH-2 | 75.4 | 72 | 75.5 | 2.9 | 21.3 | 7.4 | OK |
| 2025-08-02 04:00 | 75.7 | 64.4 | 2 | 158 | 480 | 55.4 | 63.2 | CH-2 | 75.2 | 71.6 | 75.2 | 3.8 | 21.5 | 7.6 | OK |
| 2025-08-02 05:00 | 76.3 | 64.3 | 2 | 165 | 480 | 55.3 | 63.5 | CH-2 | 78.9 | 72.5 | 76.2 | 4 | 21.2 | 7.5 | OK |
| 2025-08-02 06:00 | 76.8 | 64.2 | 2 | 157 | 480 | 55.1 | 63 | CH-2 | 76.1 | 72.2 | 75.8 | 3.5 | 21.5 | 7.7 | OK |
| 2025-08-02 07:00 | 76.9 | 64.2 | 2 | 161 | 480 | 55.1 | 63.1 | CH-2 | 77.5 | 72 | 75.6 | 3.7 | 21.3 | 7.6 | OK |
| 2025-08-02 08:00 | 79.3 | 65.3 | 2 | 160 | 480 | 54.7 | 62.7 | CH-2 | 75.6 | 71.9 | 75.5 | 5 | 21.3 | 7.5 | OK |
| 2025-08-02 09:00 | 80.4 | 65.6 | 2 | 161 | 480 | 54.9 | 62.9 | CH-2 | 77.7 | 72.3 | 76 | 5.6 | 21.6 | 7.7 | OK |
| 2025-08-02 10:00 | 81.3 | 65.8 | 2 | 165 | 480 | 55 | 63.2 | CH-2 | 79.2 | 72.4 | 76.1 | 6.3 | 21.3 | 7.5 | OK |
| 2025-08-02 11:00 | 83.3 | 65.8 | 2 | 169 | 480 | 54.9 | 63.4 | CH-2 | 79.9 | 71.6 | 75.5 | 6.8 | 21.7 | 7.4 | OK |
| 2025-08-02 12:00 | 86.4 | 66.9 | 2 | 173 | 480 | 54.9 | 63.5 | CH-2 | 79.9 | 72.3 | 76.2 | 11.2 | 21.4 | 7.5 | OK |
| 2025-08-02 13:00 | 88.6 | 68.1 | 2 | 170 | 480 | 55.2 | 63.6 | CH-2 | 81.1 | 72.1 | 75.9 | 19.9 | 21.3 | 7.6 | OK |
| 2025-08-02 14:00 | 89.1 | 67.7 | 2 | 170 | 480 | 54.8 | 63.3 | CH-2 | 80.5 | 72.2 | 76.1 | 15.5 | 21.4 | 7.8 | OK |
| 2025-08-02 15:00 | 90.6 | 68.4 | 2 | 171 | 480 | 55.2 | 63.8 | CH-2 | 81.6 | 72.2 | 76.1 | 23.4 | 21.3 | 7.5 | OK |
| 2025-08-02 16:00 | 91.1 | 68.1 | 2 | 172 | 480 | 54.9 | 63.5 | CH-2 | 82.2 | 72.4 | 76.3 | 19.6 | 21.4 | 7.4 | OK |
| 2025-08-02 17:00 | 90.5 | 67.8 | 2 | 165 | 480 | 54.9 | 63.1 | CH-2 | 79.3 | 71.9 | 75.7 | 15.7 | 21.6 | 7.6 | OK |
| 2025-08-02 18:00 | 89 | 67.5 | 2 | 171 | 480 | 54.9 | 63.5 | CH-2 | 79.2 | 72 | 75.8 | 14.5 | 21.4 | 7.6 | OK |
| 2025-08-02 19:00 | 88.9 | 67.8 | 2 | 170 | 480 | 54.9 | 63.4 | CH-2 | 79 | 71.5 | 75.4 | 16.8 | 21.3 | 7.6 | OK |
| 2025-08-02 20:00 | 85.5 | 66.8 | 3 | 210 | 508 | 55.1 | 65 | CH-2 | 91.1 | 72.1 | 76.8 | 16.9 | 21.5 | 8.3 | OK |
| 2025-08-02 21:00 | 80.2 | 64.7 | 3 | 206 | 486 | 54.7 | 64.8 | CH-2 | 89.1 | 72.8 | 77.4 | 7.5 | 21.6 | 7.7 | OK |
| 2025-08-02 22:00 | 78.3 | 64.4 | 3 | 204 | 491 | 54.9 | 64.9 | CH-2 | 87.7 | 72 | 76.5 | 6.7 | 21.4 | 8 | OK |
| 2025-08-02 23:00 | 76.1 | 63.7 | 3 | 209 | 501 | 54.8 | 64.8 | CH-2 | 92.1 | 72.2 | 76.9 | 5.8 | 21.5 | 8.2 | OK |
| 2025-08-03 | 70.1 | 61.8 | 3 | 201 | 485 | 55.1 | 65 | CH-2 | 88.6 | 71.6 | 76.2 | 3.5 | 21.4 | 7.7 | OK |
| 2025-08-03 01:00 | 68.2 | 61.1 | 3 | 207 | 485 | 54.7 | 64.9 | CH-2 | 87.8 | 71.8 | 76.4 | 3.3 | 21.4 | 7.5 | OK |
| 2025-08-03 02:00 | 64.9 | 59.7 | 3 | 202 | 480 | 54.9 | 65 | CH-2 | 88.2 | 71.4 | 76 | 2.5 | 21.4 | 7.6 | OK |
| 2025-08-03 03:00 | 65.4 | 60.6 | 3 | 196 | 480 | 55 | 64.8 | CH-2 | 86 | 72.1 | 76.5 | 2.7 | 21.4 | 7.6 | OK |
| 2025-08-03 04:00 | 64.1 | 60.3 | 3 | 194 | 480 | 55.1 | 64.8 | CH-2 | 87.6 | 72.4 | 76.8 | 2.5 | 21.4 | 7.6 | OK |
| 2025-08-03 05:00 | 69.2 | 62.5 | 3 | 196 | 480 | 54.6 | 64.4 | CH-2 | 84.5 | 71.9 | 76.3 | 3.8 | 21.7 | 7.7 | OK |
| 2025-08-03 06:00 | 70.5 | 62.8 | 3 | 197 | 480 | 55 | 64.8 | CH-2 | 84.2 | 72 | 76.4 | 4.1 | 21.4 | 7.6 | OK |
| 2025-08-03 07:00 | 74.3 | 64.5 | 3 | 197 | 480 | 54.8 | 64.7 | CH-2 | 86.8 | 72.3 | 76.7 | 6.4 | 21.5 | 7.4 | OK |
| 2025-08-03 08:00 | 76 | 64.7 | 3 | 199 | 480 | 54.6 | 64.5 | CH-2 | 88.4 | 72.3 | 76.8 | 6.9 | 21.4 | 7.4 | OK |

… (8,703 more rows and more columns in the original file)

**Sheet: Hr\_A**

| Hour-by-hour, selection A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mode 1 chiller only, as today. Mode 2 exchanger plus one chiller. Mode 3 exchanger only. Hours with no trend data carry no saving. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Wet-bulb, °F | Load, tons | Mode 3 wet-bulb limit, °F | Mode | Mode change | Effect-iveness | Tower water, °F | Exchanger, tons | Entering condenser, °F | Fan speed | Chiller, kW | Tower fans and panel, kW | CWP, kW | CHWP, kW | New total, kW |
|   |   |   | Start mode | 1 |   |   |   |   |   |   |   |   |   |   |   |
| 2025-08-01 | 62.2 | 299 | 39.8001 | 1 | 0 | 0.7402 | 72.2 | 0 | 72.2 |   | 122.7 | 9.4 | 21.5555 | 15.3387 | 168.994 |
| 2025-08-01 01:00 | 62 | 296 | 40.0316 | 1 | 0 | 0.7486 | 72.1 | 0 | 72.1 |   | 123.2 | 8.8 | 21.6555 | 14.7363 | 168.392 |
| 2025-08-01 02:00 | 61.4 | 290 | 40.4944 | 1 | 0 | 0.7497 | 71.7 | 0 | 71.7 |   | 122 | 7.5 | 21.6555 | 14.836 | 165.991 |
| 2025-08-01 03:00 | 60.9 | 285 | 40.8801 | 1 | 0 | 0.7547 | 71.7 | 0 | 71.7 |   | 117.7 | 6.5 | 21.4555 | 14.4346 | 160.09 |
| 2025-08-01 04:00 | 60 | 283 | 41.0344 | 1 | 0 | 0.7587 | 72.1 | 0 | 72.1 |   | 122.1 | 5.4 | 21.4555 | 14.0336 | 162.989 |
| 2025-08-01 05:00 | 60.6 | 278 | 41.411 | 1 | 0 | 0.7547 | 72.6 | 0 | 72.6 |   | 119.4 | 5.8 | 21.4555 | 14.2346 | 160.89 |
| 2025-08-01 06:00 | 60.9 | 280 | 41.2659 | 1 | 0 | 0.7497 | 72.7 | 0 | 72.7 |   | 119.7 | 6.3 | 21.2555 | 14.536 | 161.791 |
| 2025-08-01 07:00 | 61.7 | 284 | 40.9573 | 1 | 0 | 0.7536 | 72.6 | 0 | 72.6 |   | 120.6 | 7.6 | 21.3555 | 14.5349 | 164.09 |
| 2025-08-01 08:00 | 63.3 | 289 | 40.5716 | 1 | 0 | 0.7342 | 72.2 | 0 | 72.2 |   | 122.2 | 11.3 | 21.2555 | 15.8404 | 170.596 |
| 2025-08-01 09:00 | 64.9 | 155 | 46.9262 | 1 | 0 | 0.8836 | 72.4 | 0 | 72.4 |   | 76.9 | 4.1 | 21.4555 | 7.5114 | 109.967 |
| 2025-08-01 10:00 | 63.7 | 160 | 46.8861 | 1 | 0 | 0.8836 | 72.4 | 0 | 72.4 |   | 77.9 | 3.2 | 21.5555 | 7.5114 | 110.167 |
| 2025-08-01 11:00 | 65.3 | 155 | 46.9262 | 1 | 0 | 0.8836 | 72.3 | 0 | 72.3 |   | 74.8 | 4.7 | 21.3555 | 7.6114 | 108.467 |
| 2025-08-01 12:00 | 65.7 | 173 | 46.7817 | 1 | 0 | 0.8836 | 72.2 | 0 | 72.2 |   | 80.2 | 6.9 | 21.6555 | 7.5114 | 116.267 |
| 2025-08-01 13:00 | 66.6 | 174 | 46.7737 | 1 | 0 | 0.8836 | 71.8 | 0 | 71.8 |   | 80.1 | 9.9 | 21.4555 | 7.5114 | 118.967 |
| 2025-08-01 14:00 | 66.9 | 173 | 46.7817 | 1 | 0 | 0.8836 | 71.6 | 0 | 71.6 |   | 79.9 | 11 | 21.4555 | 7.6114 | 119.967 |
| 2025-08-01 15:00 | 67.4 | 173 | 46.7817 | 1 | 0 | 0.8836 | 71.7 | 0 | 71.7 |   | 80.5 | 13.9 | 21.6555 | 7.7114 | 123.767 |
| 2025-08-01 16:00 | 67.5 | 172 | 46.7898 | 1 | 0 | 0.8836 | 71.9 | 0 | 71.9 |   | 80.6 | 14.4 | 21.5555 | 7.6114 | 124.167 |
| 2025-08-01 17:00 | 65.7 | 174 | 46.7737 | 1 | 0 | 0.8836 | 71.6 | 0 | 71.6 |   | 78.4 | 7.1 | 21.4555 | 7.6114 | 114.567 |
| 2025-08-01 18:00 | 66.4 | 168 | 46.8219 | 1 | 0 | 0.8836 | 72.3 | 0 | 72.3 |   | 81.1 | 8.4 | 21.5555 | 7.4114 | 118.467 |
| 2025-08-01 19:00 | 66.5 | 169 | 46.8138 | 1 | 0 | 0.8836 | 71.4 | 0 | 71.4 |   | 79.9 | 8.9 | 21.4555 | 7.7114 | 117.967 |
| 2025-08-01 20:00 | 65.3 | 164 | 46.854 | 1 | 0 | 0.8836 | 72.1 | 0 | 72.1 |   | 77.3 | 5.3 | 21.6555 | 7.5114 | 111.767 |
| 2025-08-01 21:00 | 65.2 | 170 | 46.8058 | 1 | 0 | 0.8836 | 72.4 | 0 | 72.4 |   | 80.6 | 5.6 | 21.5555 | 7.6114 | 115.367 |
| 2025-08-01 22:00 | 65 | 168 | 46.8219 | 1 | 0 | 0.8836 | 72.1 | 0 | 72.1 |   | 82.2 | 5.1 | 21.4555 | 7.6114 | 116.367 |
| 2025-08-01 23:00 | 64.3 | 166 | 46.8379 | 1 | 0 | 0.8836 | 72.2 | 0 | 72.2 |   | 79.4 | 4 | 21.3555 | 7.3114 | 112.067 |
| 2025-08-02 | 62.9 | 166 | 46.8379 | 1 | 0 | 0.8836 | 72.1 | 0 | 72.1 |   | 77.8 | 2.9 | 21.2555 | 7.5114 | 109.467 |
| 2025-08-02 01:00 | 62.7 | 164 | 46.854 | 1 | 0 | 0.8836 | 71.7 | 0 | 71.7 |   | 77.5 | 2.7 | 21.6555 | 7.5114 | 109.367 |
| 2025-08-02 02:00 | 62.1 | 157 | 46.9102 | 1 | 0 | 0.8836 | 72 | 0 | 72 |   | 74 | 2.2 | 21.4555 | 7.7114 | 105.367 |
| 2025-08-02 03:00 | 63.5 | 156 | 46.9182 | 1 | 0 | 0.8836 | 72 | 0 | 72 |   | 75.4 | 2.9 | 21.3555 | 7.4114 | 107.067 |
| 2025-08-02 04:00 | 64.4 | 158 | 46.9022 | 1 | 0 | 0.8836 | 71.6 | 0 | 71.6 |   | 75.2 | 3.8 | 21.5555 | 7.6114 | 108.167 |
| 2025-08-02 05:00 | 64.3 | 165 | 46.846 | 1 | 0 | 0.8836 | 72.5 | 0 | 72.5 |   | 78.9 | 4 | 21.2555 | 7.5114 | 111.667 |
| 2025-08-02 06:00 | 64.2 | 157 | 46.9102 | 1 | 0 | 0.8836 | 72.2 | 0 | 72.2 |   | 76.1 | 3.5 | 21.5555 | 7.7114 | 108.867 |
| 2025-08-02 07:00 | 64.2 | 161 | 46.8781 | 1 | 0 | 0.8836 | 72 | 0 | 72 |   | 77.5 | 3.7 | 21.3555 | 7.6114 | 110.167 |
| 2025-08-02 08:00 | 65.3 | 160 | 46.8861 | 1 | 0 | 0.8836 | 71.9 | 0 | 71.9 |   | 75.6 | 5 | 21.3555 | 7.5114 | 109.467 |
| 2025-08-02 09:00 | 65.6 | 161 | 46.8781 | 1 | 0 | 0.8836 | 72.3 | 0 | 72.3 |   | 77.7 | 5.6 | 21.6555 | 7.7114 | 112.667 |
| 2025-08-02 10:00 | 65.8 | 165 | 46.846 | 1 | 0 | 0.8836 | 72.4 | 0 | 72.4 |   | 79.2 | 6.3 | 21.3555 | 7.5114 | 114.367 |
| 2025-08-02 11:00 | 65.8 | 169 | 46.8138 | 1 | 0 | 0.8836 | 71.6 | 0 | 71.6 |   | 79.9 | 6.8 | 21.7555 | 7.4114 | 115.867 |
| 2025-08-02 12:00 | 66.9 | 173 | 46.7817 | 1 | 0 | 0.8836 | 72.3 | 0 | 72.3 |   | 79.9 | 11.2 | 21.4555 | 7.5114 | 120.067 |
| 2025-08-02 13:00 | 68.1 | 170 | 46.8058 | 1 | 0 | 0.8836 | 72.1 | 0 | 72.1 |   | 81.1 | 19.9 | 21.3555 | 7.6114 | 129.967 |
| 2025-08-02 14:00 | 67.7 | 170 | 46.8058 | 1 | 0 | 0.8836 | 72.2 | 0 | 72.2 |   | 80.5 | 15.5 | 21.4555 | 7.8114 | 125.267 |
| 2025-08-02 15:00 | 68.4 | 171 | 46.7978 | 1 | 0 | 0.8836 | 72.2 | 0 | 72.2 |   | 81.6 | 23.4 | 21.3555 | 7.5114 | 133.867 |
| 2025-08-02 16:00 | 68.1 | 172 | 46.7898 | 1 | 0 | 0.8836 | 72.4 | 0 | 72.4 |   | 82.2 | 19.6 | 21.4555 | 7.4114 | 130.667 |
| 2025-08-02 17:00 | 67.8 | 165 | 46.846 | 1 | 0 | 0.8836 | 71.9 | 0 | 71.9 |   | 79.3 | 15.7 | 21.6555 | 7.6114 | 124.267 |
| 2025-08-02 18:00 | 67.5 | 171 | 46.7978 | 1 | 0 | 0.8836 | 72 | 0 | 72 |   | 79.2 | 14.5 | 21.4555 | 7.6114 | 122.767 |
| 2025-08-02 19:00 | 67.8 | 170 | 46.8058 | 1 | 0 | 0.8836 | 71.5 | 0 | 71.5 |   | 79 | 16.8 | 21.3555 | 7.6114 | 124.767 |
| 2025-08-02 20:00 | 66.8 | 210 | 45.9652 | 1 | 0 | 0.8666 | 72.1 | 0 | 72.1 |   | 91.1 | 16.9 | 21.5555 | 8.3135 | 137.869 |
| 2025-08-02 21:00 | 64.7 | 206 | 46.2051 | 1 | 0 | 0.88 | 72.8 | 0 | 72.8 |   | 89.1 | 7.5 | 21.6555 | 7.7118 | 125.967 |
| 2025-08-02 22:00 | 64.4 | 204 | 46.3251 | 1 | 0 | 0.877 | 72 | 0 | 72 |   | 87.7 | 6.7 | 21.4555 | 8.0122 | 123.868 |
| 2025-08-02 23:00 | 63.7 | 209 | 46.0252 | 1 | 0 | 0.8709 | 72.2 | 0 | 72.2 |   | 92.1 | 5.8 | 21.5555 | 8.213 | 127.668 |
| 2025-08-03 | 61.8 | 201 | 46.505 | 1 | 0 | 0.8806 | 71.6 | 0 | 71.6 |   | 88.6 | 3.5 | 21.4555 | 7.7118 | 121.267 |
| 2025-08-03 01:00 | 61.1 | 207 | 46.1451 | 1 | 0 | 0.8806 | 71.8 | 0 | 71.8 |   | 87.8 | 3.3 | 21.4555 | 7.5118 | 120.067 |
| 2025-08-03 02:00 | 59.7 | 202 | 46.445 | 1 | 0 | 0.8836 | 71.4 | 0 | 71.4 |   | 88.2 | 2.5 | 21.4555 | 7.6114 | 119.767 |
| 2025-08-03 03:00 | 60.6 | 196 | 46.5971 | 1 | 0 | 0.8836 | 72.1 | 0 | 72.1 |   | 86 | 2.7 | 21.4555 | 7.6114 | 117.767 |
| 2025-08-03 04:00 | 60.3 | 194 | 46.6131 | 1 | 0 | 0.8836 | 72.4 | 0 | 72.4 |   | 87.6 | 2.5 | 21.4555 | 7.6114 | 119.167 |
| 2025-08-03 05:00 | 62.5 | 196 | 46.5971 | 1 | 0 | 0.8836 | 71.9 | 0 | 71.9 |   | 84.5 | 3.8 | 21.7555 | 7.7114 | 117.767 |
| 2025-08-03 06:00 | 62.8 | 197 | 46.589 | 1 | 0 | 0.8836 | 72 | 0 | 72 |   | 84.2 | 4.1 | 21.4555 | 7.6114 | 117.367 |
| 2025-08-03 07:00 | 64.5 | 197 | 46.589 | 1 | 0 | 0.8836 | 72.3 | 0 | 72.3 |   | 86.8 | 6.4 | 21.5555 | 7.4114 | 122.167 |

… (8,704 more rows and more columns in the original file)

… (3 more sheets in the original file: Hr\_B, Hr\_C, Model\_check)

## M-602\_CHW\_flow\_diagram\_free\_cooling.dxf

[Open the file](output/M-602_CHW_flow_diagram_free_cooling.dxf) · CAD drawing (DXF), 177 KB

```
Drawing with 686 objects on the layers 0, Defpoints, M-EQPM, M-CWS, M-CWR, M-CHWS, M-CHWR, M-VALV, M-INST, M-TEXT, M-TIE, G-TTLB, G-THIN, M-CWS-N, M-CWR-N, M-CHWR-N, M-EQPM-N, M-VALV-N, M-INST-N, M-TEXT-N, M-SCHD, M-SCHD-H
Text in the drawing:
CT-1A
600 GPM, 15 HP
VFD FAN
CT-1B
600 GPM, 15 HP
VFD FAN
10" CWR
10" CWS
CWP-1
1200 GPM, 40 HP, VFD
CWP-2
1200 GPM, 40 HP, VFD (STBY)
10" CWS
M
CV-101
CH-1
CONDENSER
EVAPORATOR
1200 GPM, 18 FT
960 GPM, 19 FT
400 TON SCREW, R-134A
M
CV-103
M
CV-102
CH-2
CONDENSER
EVAPORATOR
1200 GPM, 18 FT
960 GPM, 19 FT
400 TON SCREW, R-134A
M
CV-104
8" CHWS 55%%dF
PROCESS LOADS
EXTRUSION LINES 1-8: VACUUM / SPRAY
TANKS, GEARBOX AND BARREL COOLERS
INJECTION MOLDING (FITTINGS), 6 PRESSES
RESIN BLENDER COOLERS, AIR COMP.
AFTERCOOLERS
DP SETPOINT 19.5 PSI AT PDT-101
8" CHWR 65%%dF
8" CHWR
CHWP-1
960 GPM, 50 HP, VFD
CHWP-2
960 GPM, 50 HP, VFD (STBY)
ET-101
M
CV-105
8" TOWER BYPASS
TT
103
TT
104
TT
101
TT
102
FT
101
PDT
101
TT
105
MT
105
OUTDOOR AIR STATION, NORTH WALL (WB CALCULATED)
TP-1
TP-2
LEGEND
CONDENSER WATER SUPPLY (CWS)
CONDENSER WATER RETURN (CWR)
CHILLED WATER SUPPLY (CHWS)
CHILLED WATER RETURN (CHWR)
M
MOTORIZED BUTTERFLY VALVE, 24 VAC
MANUAL BUTTERFLY VALVE (NORMALLY OPEN)
TIE-IN LOCATION, 8/13/26 WALKDOWN
LINES CROSSING WITHOUT A DOT OR TIE-IN DO NOT CONNECT
TIERRA BLANCA PIPE & IRRIGATION CO.
PLANT ENGINEERING   HEREFORD, TEXAS
CENTRAL UTILITY PLANT, PROCESS CHILLED WATER
FLOW DIAGRAM, TOWER FREE COOLING
DRAWN:
CHECKED:
DATE: 08/25/2026
SCALE: NONE
REV A  08/25/2026  ISSUED FOR DESIGN REVIEW
M-602
TP-3
TP-4
M
CV-106
M
CV-108
M
CV-107
HV-101
ST-101
HV-102
HV-104
M
CV-109
HV-103
ST-102
HV-105
M
CV-110
HV-106
8" CONDENSER BYPASS
PI
101
TI
101
TT
106
PI
102
TI
102
TT
107
PI
103
TI
103
PI
104
TI
104
PDT
102
PDI
101
PDI
102
HX-101
GX-85-143
360 TONS
CHW IN
CHW OUT
TOWER OUT
TOWER IN
VENT
TYP 2
DRAIN
TYP 2
8" CHWR
8" CHWR
PRECOOLED
10" CWS TO HX-101
10" CWS FROM HX-101
10" CWS
10" CWS
VALVE POSITIONS AND EQUIPMENT BY MODE
ITEM
CV-106
CV-107
CV-108
CV-109
CV-110
LEAD CV-101/103
LAG CV-102/104
CV-105
LEAD CHILLER
CWP SPEED
FANS HOLD
MODE 1
CHILLER ONLY
OPEN
CLOSED
OPEN
CLOSED
CLOSED
OPEN
CLOSED
CLOSED
ON
51.8 HZ
72%%dF AT TT-103
MODE 2
HX + CHILLER
CLOSED
OPEN
CLOSED
OPEN
CLOSED, NOTE 5
OPEN
CLOSED
CLOSED
ON, 90 TONS MIN
57.1 HZ
61%%dF MIN AT TT-107
MODE 3
HX ONLY
CLOSED, NOTE 4
OPEN
CLOSED
OPEN
OPEN
OPEN, NOTE 6
CLOSED
CLOSED
OFF
53.0 HZ
55%%dF AT TT-101
LOSS OF POWER
OR SIGNAL
OPEN
CLOSED
OPEN
CLOSED
CLOSED
LAST (OPEN)
LAST (CLOSED)
LAST (CLOSED)
ENABLED
51.8 HZ
35% SPEED
SHOWN WITH CH-1 AS LEAD. WITH CH-2 AS LEAD, CV-102/104 ARE THE LEAD VALVES. SETPOINTS AND SEQUENCE ON M-603.
CONTROL VALVE SCHEDULE (NEW)
TAG
CV-106
CV-107
CV-108
CV-109
CV-110
SERVICE
CHWR MAIN, TP-1 TO TP-2
HX-101 CHW INLET
CWS MAIN, TP-3 TO TP-4
HX-101 TOWER INLET
CONDENSER BYPASS
SIZE
8"
8"
10"
10"
8"
DUTY
MODULATING
2-POSITION
2-POSITION
2-POSITION
MODULATING
SIGNAL
0-10 VDC
RELAY
RELAY
RELAY
0-10 VDC
GPM
864
864
1200
1200
806
FAIL
OPEN
CLOSED
OPEN
CLOSED
CLOSED
MAX VA
80
80
80
80
80
BUTTERFLY, LUG BODY, 150 PSIG, TIGHT SHUTOFF. 24 VAC FAIL-SAFE ACTUATOR WITH OPEN AND CLOSED
POSITION SWITCHES. ALL FIVE TOGETHER: 400 VA MAX OF THE 500 VA SPARE IN CUP-PLC-1.
HX-101 SCHEDULE (SINGLE PASS, COUNTERFLOW)
ITEM
FLUID
FLOW, GPM
IN / OUT, %%dF
DROP, PSI (FT)
DUTY; LMTD
UA; AREA
PLATES; GASKETS
DESIGN
FRAME L x W x H
WEIGHT, LB
HOT SIDE
PROCESS CHW
864
65.0 / 55.0
2.9 (6.7)
360 TONS, 4,320 MBH
1,017,000 BTU/H-%%dF
143, 316 SS
150 PSIG
88 x 30 x 82 IN.
4,420 DRY
COLD SIDE
TOWER WATER
1200
52.0 / 59.2
5.2 (12.0)
4.25%%dF
1,247 SQ FT
NBR
200%%dF
ON 4 IN. PAD
5,640 FLOODED
MANUAL VALVES, STRAINERS AND INSTRUMENTS (NEW)
TAG
HV-101, 102 / 103, 104
HV-105, 106
ST-101 / ST-102
TI / PI-101 TO 104
PDI-101, 102
TT-106, TT-107
PDT-102
ITEM
LUG BUTTERFLY, 8" CHW SIDE / 10" TOWER SIDE
LUG BUTTERFLY, 8", AT EXISTING BYPASS STUBS
BASKET, 1/16 IN., 8" / 10", 5 FT DIRTY
THERMOMETER AND GAUGE AT EACH HX PORT
LOCAL GAUGE ACROSS EACH STRAINER
20-120%%dF, 4-20 MA, LEAVING HX, CHW / TOWER
0-15 PSI, 4-20 MA, HX TOWER SIDE
NOTES
1.
M-601 NOTES APPLY IN MODE 1. LIGHT LINES ARE EXISTING, HEAVY LINES ARE
NEW.
2.
CUT IN TP-1 TO TP-4 DURING THE SHUTDOWN, WED EVENING 11/25 TO FRI
MORNING 11/27/2026.
3.
HX-101 FRAME RUNS N-S. KEEP CLEAR: 3 FT WEST, 2 FT EAST (WALL), 3 FT AT
CONNECTION END, 2 FT AT MOVABLE END. E-W FIT HAS NO SPARE. KEEP PIPE
AND STRAINERS OUT OF THESE SPACES.
4.
CV-106 OPENS IN MODE 3 TO BLEND IF SUPPLY FALLS BELOW 54.5%%dF.
5.
CV-110 OPENS ON LOW CONDENSER PRESSURE (AO-3), LIMITED TO KEEP 600
GPM IN THE CONDENSER.
6.
CHANGE TO EXISTING LOGIC: LEAD CHILLER VALVES STAY OPEN WHEN THE
CHILLER IS OFF.
7.
1-1/2 IN. CLOSED-CELL INSULATION ON ALL NEW PIPE. REDUCE 10" TO 8" AT
HX-101 TOWER PORTS.
NEW
EXISTING

STRAINER
NOT FOR CONSTRUCTION
BASED ON M-601 REV 2
```

## M-602\_CHW\_flow\_diagram\_free\_cooling.pdf

[Open the file](output/M-602_CHW_flow_diagram_free_cooling.pdf) · PDF, 744 KB

1 drawn or scanned page (744 KB).

## M-603\_sequence\_of\_operation.pdf

[Open the file](output/M-603_sequence_of_operation.pdf) · PDF, 51 KB

```
1. GENERAL
1.1
Mode 1, chiller only, as today. Mode 2, exchanger HX-101 plus one chiller. Mode 3, HX-101 only,
both chillers off.
ITEM
MODE 1
MODE 2
MODE 3
LOSS OF POWER
OR SIGNAL
CV-106, CHW main
Open
Closed
Closed (5.2)
Open
CV-107, HX CHW inlet
Closed
Open
Open
Closed
CV-108, CWS main
Open
Closed
Closed
Open
CV-109, HX tower inlet
Closed
Open
Open
Closed
CV-110, cond. bypass
Closed
Closed (4.3)
Open
Closed
Lead chiller valves
Open
Open
Open
Last, so open
Lag chiller valves
Closed
Closed
Closed
Last, so closed
CV-105, tower bypass
Closed (3.1)
Closed
Closed
Last, so closed
1.2
One CWP and one CHWP run in every mode. Tower flow is 1,200 gpm over both cells in every
mode. CHWP speed stays on PDT-101.
1.3
Change to existing logic: the lead chiller’s valves (CV-101/103 or CV-102/104) stay open in
every mode, chiller on or off. They fail in last position, so this is what keeps a chiller available after
a power loss.
1.4
Lead rotation stays at two weeks. In Mode 3, open and prove the new lead’s two valves before
closing the old lead’s.
1.5
Calculated values. WB: wet-bulb from TT-105 and MT-105, as now. LOAD = FT-101 x (TT-102 -
TT-101) / 24, tons. CH LOAD = FT-101 x (TT-106 - TT-101) / 24, tons, valid in Modes 2 and 3.
Use 30-minute rolling averages of WB and LOAD in section 2, and a 2-minute average of CH
LOAD.
1.6
HMI selector: AUTO, or HOLD MODE 1. Power-up is always in Mode 1.
2. MODE SELECTION (checked every minute in AUTO)
2.1
Find LIMIT from LOAD, straight line between points. Below 60 tons use the 60-ton value.
LOAD, TONS
60
200
220
240
260
280
300
320
340
360
LIMIT, °F WB
48.0
47.5
46.6
45.5
44.4
43.2
41.9
40.6
39.2
37.8
Enter Mode 3 at
45.5
45.0
44.1
43.0
41.9
40.7
39.4
38.1
36.7
35.3
Leave Mode 3 above 47.5
47.0
46.1
45.0
43.9
42.7
41.4
40.1
38.7
37.3
2.2
Mode 3 when WB is at or below LIMIT - 2.5 °F. Stay in Mode 3 until WB is above LIMIT - 0.5 °F.
2.3
Mode 2, if not Mode 3, when WB is at or below 52 °F and LOAD is 150 tons or more. Stay in
Mode 2 until WB is above 54 °F or LOAD is below 130 tons. When leaving Mode 3, go to Mode 2
if WB is 54 °F or less and LOAD is 150 tons or more.
2.4
Mode 1 in every other case.
2.5
Modes 2 and 3 are permitted only with FT-101 at or below 900 gpm (10-minute average), all
section 7 sensors in range, and no Mode 1 lockout.
2.6
Stay at least 30 minutes in a mode. Count mode changes over the last 24 hours. After the fifth,
the next change can only be to Mode 1, and Mode 1 then holds until the count is below five.
2.7
High supply temperature and equipment failure (section 7) override 2.6.
3. MODE 1, CHILLER ONLY
3.1
Existing control. Fans hold 72 °F at TT-103. Lead chiller holds 55 °F leaving. CWP at 51.8 Hz.
CV-105 opens on cold start only. CV-110 closed.
3.2
Flush: once a week at 02:00, open CV-109 for 10 minutes with CV-108 open and CV-107 closed.
This keeps tower water in HX-101 from standing. It does not count as a mode change.
4. MODE 2, EXCHANGER PLUS ONE CHILLER
4.1
Lead chiller holds 55 °F leaving. The exchanger precools its return water.
4.2
Two loops drive the fans and the lower output wins: (a) TT-107 at 61 °F, so the condenser never
runs for long below its 60 °F limit; (b) CH LOAD at 90 tons, so the chiller stays above hot gas at
80 tons. When both are above setpoint the fans run at 100%.
4.3
CV-110 follows the lead chiller’s AO-3 head pressure signal. Cap its opening so the condenser
keeps at least 600 gpm. Hold it closed when TT-107 is 63 °F or more.
4.4
CWP at 57.1 Hz.
5. MODE 3, EXCHANGER ONLY
5.1
TT-101 at 55.0 °F resets the TT-103 setpoint between 42 and 60 °F. The fans hold TT-103.
Expect 52 to 55 °F. At 20% speed and still 2 °F below setpoint, stop the fans; restart at setpoint.
5.2
If TT-101 falls below 54.5 °F, CV-106 modulates open to blend, holding 54.5 °F. Otherwise it
stays closed.
5.3
Both chillers off. CV-110 fully open. CWP at 53.0 Hz. Chilled water still passes through the lead
evaporator.
6. CHANGEOVER STEPS
6.0
The path being opened must prove open before the other path closes. Any valve not proven in
120 seconds: alarm, go to Mode 1.
Mode 1 to Mode 2
a. Ramp the TT-103 setpoint from 72 to 61 °F at 1 °F per 2 minutes.
b. When TT-103 is 2 °F or more below TT-102, open CV-109. Proven open: close CV-108, CWP
to 57.1 Hz.
c. When TT-107 is 2 °F or more below TT-102, open CV-107. Proven open: ramp CV-106 closed
over 3 minutes.
d. Give the fans to the Mode 2 loops. If steps a to c take over 45 minutes, go back to Mode 1.
Mode 2 to Mode 3
a. Leave the chiller running. Release the Mode 2 fan loops and ramp the TT-103 setpoint to 52
°F. CV-110 holds head pressure on AO-3 while the condenser water is cold.
b. When TT-106 has been at or below 56.0 °F for 3 minutes, disable the chiller. When it is proven
off, open CV-110 fully, CWP to 53.0 Hz.
c. Give the fans to the Mode 3 loop.
d. If step b is not met 20 minutes after step a, go back to Mode 2. Below 60 °F is for this step
only, not continuous running.
Mode 3 to Mode 2
a. Move CV-110 from full open to its cap (4.3). CWP to 57.1 Hz.
b. Enable the lead chiller. HX-101 keeps carrying the load while it starts. AO-3 takes CV-110.
c. Chiller proven running: give the fans to the Mode 2 loops. TT-107 rises to 61 °F and the chiller
picks up load.
d. Not running in 3 minutes: open the lag chiller’s valves, prove them, and start the lag.
Any mode to Mode 1
a. If no chiller is running, start one as in Mode 3 to Mode 2, steps a, b and d.
b. Open CV-106. Proven open: close CV-107. The process side comes out first so warming
tower water cannot heat the chilled water.
c. Open CV-108. Proven open: close CV-109. CWP to 51.8 Hz.
d. Fans hold 72 °F at TT-103. CV-110 stays on AO-3 until TT-103 reaches 63 °F, then closes.
Mode 1 to Mode 3
a. Run Mode 1 to 2, then Mode 2 to 3, without the 30-minute hold between. Count it as one
change.
6.1
Chiller panel timers are 20 minutes start-to-start and 5 minutes stop-to-start. If the lead is timed
out, use the lag.
7. ALARMS AND FAILURE RESPONSE
ALARM
CONDITION
RESPONSE
Supply high
TT-101 above 56.0 °F, 5 min
Mode 3: go to Mode 2 now. Other modes: alarm
Supply high-high
TT-101 above 57.0 °F, 1 min
Go to Mode 1 now. Start the lag if the lead is off or
fails
Supply low
TT-101 below 54.0 °F, 5 min
Alarm. In Mode 3 open CV-106 fully, fans off
Tower water low
TT-103 at 43 °F or less, 1 min
Fans off, alarm. 41 °F or less for 5 min: Mode 1
Condenser water low TT-107 below 60 °F, 15 min, chiller
on, no changeover in progress
Alarm. Fans to 20%. Still low at 30 min: Mode 1
Chiller fault
Enabled, not running, 3 min
Start the lag. HX-101 stays in circuit in Modes 2
and 3
Valve fault
CV-106 to 110 not proven, 120 s
Mode 1. Lock out Modes 2 and 3 until reset
HX-101 dirty
PDT-102 above 6.5 psi, 30 min
Alarm: clean HX-101. Above 8.0 psi: Mode 1
Tower flow low
PDT-102 below 2.5 psi in Mode 2
or 3, 2 min
Start the standby CWP. Still low at 2 min: Mode 1
Pump fault
CWP or CHWP commanded, not
running, 10 s
Start the standby at the speed for the mode
Sensor fault
TT-101 to 107, MT-105, FT-101 or
PDT-102 below 3.6 or above 20.5
mA, 30 s
Mode 1, lock out Modes 2 and 3. Chiller holds 55
°F on its own sensor
AO-3 signal fault
Converter below 3.6 mA, 30 s
Close CV-110 if a chiller is on. Alarm
Mode count
Five changes in 24 h
Advisory. See 2.6
PLC or 24 VAC loss
Control power lost
No PLC action. CV-106 and 108 open, CV-107,
109 and 110 close, lead chiller valves stay open,
chillers enabled (7.1)
7.1
Hardwired for power loss: wire each chiller enable (41-42) through a normally closed contact, so
no power means enabled. The lag stays off on its own flow switches because its valves are
closed. Set the drives to keep running on loss of reference: CWP at 51.8 Hz, fans at 35% (about
60 to 85 °F tower water from 20 to 70 °F wet-bulb), CHWP at last speed.
8. SETPOINTS (all adjustable at the HMI, engineer level)
SETPOINT
VALUE
SETPOINT
VALUE
CHW supply, all modes
55.0 °F
Mode 2 enter / leave, LOAD
150 / 130 tons
Tower water TT-103, Mode 1
72 °F
CHW flow permissive
900 gpm
TT-103 limits, Mode 3
42 to 60 °F
Minimum time in mode
30 min
TT-107 low limit, Mode 2
61 °F
Mode changes, 24 h
6 max
Chiller load low limit, Mode 2
90 tons
CWP speed, Modes 1 / 2 / 3 51.8 / 57.1 / 53.0 Hz *
CV-106 blend, Mode 3
54.5 °F
CV-110 cap, chiller on
50% open *
Mode 3 enter / leave
LIMIT - 2.5 / - 0.5 °F
Fan speed, min / power loss 20% / 35%
Mode 2 enter / leave, WB
52 / 54 °F
Valve travel time-out
120 s
* Starting value. Set in balancing: CWP speed for 1,200 gpm in each mode, and the CV-110 cap for 600 gpm in
the condenser.
9. POINTS LIST
TAG
POINT
TYPE
SIGNAL
NEW HARDWIRED
CV-106
CHW main valve position command
AO
0-10 V, 0 V = open
CV-110
Condenser bypass position command
AO
0-10 V, 0 V = closed
CWP-1, CWP-2
Pump speed reference (2 points)
2 AO
4-20 mA, 0-60 Hz
CV-107
HX-101 CHW inlet, energize to open
DO
Relay
CV-108
CWS main valve, energize to close
DO
Relay
CV-109
HX-101 tower inlet, energize to open
DO
Relay
CV-106 to 110
Open switch and closed switch, each valve
10 DI
24 VDC
TT-106
CHW leaving HX-101
AI
4-20 mA, 20-120 °F
TT-107
Tower water leaving HX-101
AI
4-20 mA, 20-120 °F
PDT-102
HX-101 tower side differential
AI
4-20 mA, 0-15 psi
CH-1, CH-2 AO-3
Head pressure output (2 points)
2 AI
0-10 V to 4-20 mA converter
EXISTING, USED IN THIS SEQUENCE
TT-101, 102
CHW supply, CHW return
AI
4-20 mA
TT-103, 104
Tower supply, condenser return
AI
4-20 mA
TT-105, MT-105
Outdoor dry-bulb, relative humidity
AI
4-20 mA
FT-101, PDT-101
CHW flow, process header differential
AI
4-20 mA
CV-101 to 105
Existing valve commands
DO
Relay
CH-1, CH-2
Enable (41-42) / run status
DO / DI
NC contact, see 7.1
Pumps, fans
Start, status, fan and CHWP speed
Mixed
As now
SOFTWARE (TREND ALL, 5-MINUTE)
MODE
Mode in effect, mode requested, HMI selector
SW
1 / 2 / 3
WB, LIMIT
Wet-bulb, Mode 3 limit
SW
°F
LOAD, CH LOAD
Process load, chiller load
SW
tons
COUNTERS
Changes in 24 h, hours by mode
SW
CUP-PLC-1 I/O
DI
DO
AI
AO
24 VAC
Used by this work
10
3
5
4
400 VA
Spare, 8/13/26
16
12
8
6
500 VA
Left
6
9
3
2
100 VA
10. CONFIRM BEFORE PROGRAMMING
10.1 AO-3 direction. This sheet assumes the voltage rises with head pressure, so CV-110 opens as it
falls.
10.2 CWP drives are fixed at 51.8 Hz today. Confirm they take a 4-20 mA reference.
10.3 Kestrel’s agreement to up to 20 minutes below 60 °F entering with CV-110 on head pressure
control (Mode 2 to 3, step a; chiller start in Mode 3 to 2).
10.4 Each chiller proves its own condenser and evaporator flow before starting. The lag relies on this
after a power loss (7.1).
10.5 Actuator submittal: 80 VA or less each, and fail-safe return on loss of 24 VAC.
TIERRA BLANCA PIPE & IRRIGATION CO.
PLANT ENGINEERING   HEREFORD, TEXAS
CENTRAL UTILITY PLANT, PROCESS CHILLED WATER
SEQUENCE OF OPERATION, TOWER FREE COOLING
DRAWN:
CHECKED:
DATE: 08/25/2026
SCALE: NONE
REV A  08/25/2026  ISSUED FOR DESIGN REVIEW
NOT FOR CONSTRUCTION
SEE M-602 FOR DIAGRAM
M-603
```
