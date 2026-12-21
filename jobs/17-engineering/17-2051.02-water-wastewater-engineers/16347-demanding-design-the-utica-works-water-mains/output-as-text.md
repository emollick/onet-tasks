# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Utica\_Yard\_Mains\_Calculations.xlsx

[Open the file](output/Utica_Yard_Mains_Calculations.xlsx) · Excel workbook, 259 KB

**Sheet: Summary**

| Yard main replacement, Utica Works. Hydraulic calculations and cost |   |   |   |
|---|---|---|---|
| WO-2026-118442. October 23, 2026. Preliminary design, for review. Not for construction |   |   |   |
| Result | Both gates on | Gate 1 off | Gate 4 off |
| Buildings that meet Table 1 (of 8) | 8 | 8 | 0 |
| Tightest margin (psi) | 2.3038 | 2.3038 | not met |
| Design maximum day (gpm) | 367.052 |   |   |
| Design peak hour (gpm) | 531.548 |   |   |
| PRV-1 setting (psi / ft) | 32 | 605.42 |   |
| PRV-2 setting (psi / ft) | 30 | 594 |   |
| New main (ft) | 8495.3 |   |   |
| Construction cost, with contingency (\$) | 4,179,464.93 |   |   |
| Left from \$4.2M (\$) | 20535.1 |   |   |
| Largest flow balance error (gpm) | 0 |   |   |
| Largest loop closure error (ft) | 0 |   |   |
| How to follow the calculation |   |   |   |
| Inputs | Every constant and assumption, with its source |   |   |
| Demand, DailyFlow | Meter data cleaned to a design maximum day and peak hour |   |   |
| Supply | Flow tests, tank levels, RPZ loss |   |   |
| FieldTests | Loss tests recomputed. Shows V-17 is nearly shut |   |   |
| Nodes, Pipes | The network, ready to type into another model |   |   |
| R\_Demand, R\_Flow, R\_Loss, R\_Head, R\_Press | 50 runs in matching columns. Flows are solver output. Loss, head, and pressure are live formulas. The check rows show that flow balances at each node and every loop closes |   |   |
| Results | Every building, three supply conditions, plus available flow and shutdown cases |   |   |
| Valves | PRV and relief settings, B-12 pump |   |   |
| Schedules | Valves, hydrants, shutoff sections |   |   |
| AveC\_Profile, Restraint, Soils | Crossings, thrust, pipe material |   |   |
| Cost, BuildOrder | Estimate, alternates, stages |   |   |
| Color code: blue = input. Black = formula. Purple fill = solver output pasted as a value. |   |   |   |
| If you change a pipe, demand, or setting, the flows must be solved again. The check rows will show an error until then. |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |
|---|---|---|---|
| Blue = typed input with its source. Black = formula. Every other sheet reads from here. |   |   |   |
| Item | Value | Unit | Source or basis |
| Feet of water per psi | 2.31 | ft/psi | Water at 60 F |
| Hazen-Williams constant (ft, gpm, in) | 10.44 |   | h = 10.44 L Q^1.852 / (C^1.852 d^4.871) |
| Hazen-Williams flow exponent | 1.852 |   |   |
| Hazen-Williams diameter exponent | 4.871 |   |   |
| C, new PVC | 130 |   | HPA-STD-2210 1.3 |
| C, new ductile iron and kept 1998 ductile iron | 120 |   | HPA-STD-2210 1.3. CT-5 measured 128 on the kept pipe |
| Length factor for minor losses, new mains | 1.1 |   | Designer allowance for bends, tees, and valves |
| Deerfield tank, design level | 631 | ft | Authority letter 9/3/2026. Lowest level before fire reserve, reached on maximum days |
| Graffenburg tank, design level | 751.5 | ft | Same |
| Deerfield tank, overflow | 652 | ft | Same |
| Graffenburg tank, overflow | 775 | ft | Same |
| Meter loss | 0.5 | psi | Authority letter: under 0.5 psi |
| Service pipe, public main to RPZ, equivalent length | 100 | ft | Designer allowance, 12 in |
| Service pipe inside diameter | 11.73 | in | 12 in C900 DR18 |
| PRV-1 valve centerline elevation | 531.5 | ft | Ground 537.4 at Ave C sta 1+40, less pipe depth |
| PRV-1 outlet setting | 32 | psi | Designer setting. Spring range 15 to 75 psi |
| PRV-1 Cv, 8 in, wide open | 770 |   | Equipment data sheet 2 |
| PRV-2 valve centerline elevation | 524.7 | ft | Ground 530.2 interpolated on Ave A at N 300. Survey before setting the pilot |
| PRV-2 outlet setting | 30 | psi | Designer setting, 11 ft below PRV-1 |
| PRV-2 Cv, 6 in, wide open | 460 |   | Equipment data sheet 2 |
| CV-1 check bypass Cv, 6 in | 460 |   | Assumed equal to a 6 in globe valve. Low to high zone only |
| CV-1 opening head | 1 | ft | Assumed |
| New leak on the Gate 1 side, removed from design demand | 31 | gpm | Demand sheet, unaccounted flow in August above the 18 gpm baseline |
| B-31 maximum day | 140 | gpm | Buildings sheet, process engineer |
| B-31 peak hour | 190 | gpm | Same |
| PRV-1 setting as head | 605.42 | ft | Formula |
| PRV-2 setting as head | 594 | ft | Formula |
| Assumptions to confirm |   |   |   |
| 1. Pressure at each building is taken at the surveyed ground elevation of the lead-in node. Pressure inside the pipe is about 2 psi higher, so this is slightly safe. |   |   |   |
| 2. The whole flow at a gate is run down the flow-test curve. The plant was already drawing about 265 gpm (Gate 1) and 45 gpm (Gate 4) when static was read, so this understates supply a little. It stands in for heavier public demand on a maximum day, which the May tests did not see. |   |   |   |
| 3. B-12: all 1,980 gpm is taken at the lead-in, although 500 gpm of it is hose from hydrants. |   |   |   |
| 4. B-7 is removed at its August average over every day of the month (46.8 gpm). Its working-day use is higher (up to 69 gpm), so design demand is on the safe side. |   |   |   |
| 5. The remaining unaccounted flow (18 gpm at Gate 1, 2 gpm at Gate 4) is kept in the design demand. Some will go when the cast iron goes. |   |   |   |
| 6. Hill Road flows assume V-17 is open, or removed. It is cut out by the new tie-in at E 1740. |   |   |   |

**Sheet: Demand**

| Design demand |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Meter data and submeters, cleaned per HPA-STD-2210 1.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Monthly water balance (thousand gallons, then gpm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | B-3 | B-5 | B-7 | B-9 | B-12 | B-14 | B-20 | B-22 | Gate 1 meter | Gate 4 meter | Gate 1 unacc. (gpm) | Gate 4 unacc. (gpm) | New leak (gpm) | B-7 (gpm) |
| Sep 2025 | 30 | 3293 | 653 | 2113 | 634 | 155 | 421 | 724 | 195 | 8044.47 | 1005.29 | 17.9507 | 1.9975 | 0 | 48.912 |
| Oct 2025 | 31 | 2773 | 681 | 2166 | 647 | 160 | 432 | 619 | 204 | 7661.09 | 912.528 | 17.9681 | 2.0056 | 0 | 48.5215 |
| Nov 2025 | 30 | 2366 | 579 | 1787 | 540 | 148 | 349 | 476 | 173 | 6546.43 | 734.934 | 17.9961 | 1.9892 | 0 | 41.3657 |
| Dec 2025 | 31 | 2268 | 568 | 1652 | 526 | 160 | 342 | 454 | 169 | 6317.83 | 712.062 | 17.9622 | 1.9951 | 0 | 37.0072 |
| Jan 2026 | 31 | 2438 | 622 | 1931 | 584 | 156 | 386 | 522 | 187 | 7435.75 | 798.15 | 29.5419 | 1.9971 | 0 | 43.2572 |
| Feb 2026 | 28 | 2338 | 613 | 1947 | 582 | 143 | 388 | 526 | 181 | 6738.74 | 787.32 | 18.0491 | 1.9921 | 0 | 48.2887 |
| Mar 2026 | 31 | 2535 | 658 | 2086 | 620 | 158 | 416 | 561 | 200 | 7277.81 | 850.416 | 18.029 | 2.003 | 0 | 46.7294 |
| Apr 2026 | 30 | 2534 | 664 | 2131 | 634 | 154 | 419 | 580 | 197 | 7369.46 | 900.894 | 19.293 | 2.8679 | 0 | 49.3287 |
| May 2026 | 31 | 3012 | 650 | 2060 | 615 | 154 | 406 | 635 | 193 | 7705.57 | 917.604 | 18.113 | 2.0073 | 0 | 46.147 |
| Jun 2026 | 30 | 3500 | 661 | 2111 | 629 | 155 | 417 | 763 | 195 | 8675.11 | 1044.63 | 27.8267 | 2.0053 | 9.8267 | 48.8657 |
| Jul 2026 | 31 | 3729 | 666 | 2091 | 632 | 159 | 421 | 825 | 198 | 9653.41 | 1111.64 | 43.8039 | 1.9858 | 25.8039 | 46.8414 |
| Aug 2026 | 31 | 3822 | 657 | 2087 | 625 | 153 | 410 | 791 | 191 | 9941.11 | 1071.07 | 48.9943 | 1.9952 | 30.9943 | 46.7518 |
| Unaccounted flow on the Gate 1 side sat at 18 gpm until May, then rose to 49 gpm by August. That is a new leak of about 31 gpm (44,600 gallons a day), and the night flow shows the same rise from early June to mid July. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| January (29.5) and April (19.3) also read high. Those are the Avenue B break and the Mohawk loss tests, left out on DailyFlow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Maximum day and peak hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step |   |   |   |   |   | Gate 1 (gpm) | Gate 4 (gpm) | Total (gpm) | Note |   |   |   |   |   |   |
| Metered maximum day, August 3, 2026 |   |   |   |   |   | 271.875 | 32.9292 | 304.804 | Highest cleaned day |   |   |   |   |   |   |
| Less the new leak |   |   |   |   |   | -31 | 0 | -31 | Goes when the cast iron is retired |   |   |   |   |   |   |
| Less B-7 (line shuts March 2027) |   |   |   |   |   | -46.7518 | 0 | -46.7518 | August average over all days |   |   |   |   |   |   |
| Plus B-31 maximum day |   |   |   |   |   | 140 | 0 | 140 | On line Q2 2027 |   |   |   |   |   |   |
| DESIGN MAXIMUM DAY |   |   |   |   |   | 334.123 | 32.9292 | 367.052 | Used with each fire flow |   |   |   |   |   |   |
| Metered hour, August 3, 2026, 12:00 |   |   |   |   |   | 353.6 | 65.7 | 419.3 | Highest cleaned hour |   |   |   |   |   |   |
| Less leak and B-7, plus B-31 peak hour |   |   |   |   |   | 112.248 | 0 | 112.248 |   |   |   |   |   |   |   |
| DESIGN PEAK HOUR |   |   |   |   |   | 465.848 | 65.7 | 531.548 | Checked on its own |   |   |   |   |   |   |
| Check: highest adjusted day in DailyFlow |   |   |   |   |   |   |   | 227.058 | OK, the same day governs after cleaning |   |   |   |   |   |   |
| 3. Demand at each lead-in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Building | Aug use (kgal) | Share of zone | Max day (gpm) | Peak hour (gpm) | Zone |   |   |   |   |   |   |   |   |   |
| L3 | B-3 | 3822 | 0.6744 | 130.923 | 186.041 | Low |   |   |   |   |   |   |   |   |   |
| L5 | B-5 | 657 | 0.1159 | 22.5055 | 31.9803 | Low |   |   |   |   |   |   |   |   |   |
| L9 | B-9 | 625 | 0.1103 | 21.4094 | 30.4226 | Low |   |   |   |   |   |   |   |   |   |
| L12 | B-12 | 153 | 0.027 | 5.241 | 7.4475 | Low |   |   |   |   |   |   |   |   |   |
| L14 | B-14 | 410 | 0.0723 | 14.0446 | 19.9573 | Low |   |   |   |   |   |   |   |   |   |
| L20 | B-20 | 791 | 0.8055 | 26.5244 | 52.9213 | High |   |   |   |   |   |   |   |   |   |
| J41 | B-22 | 191 | 0.1945 | 6.4048 | 12.7787 | High |   |   |   |   |   |   |   |   |   |
| L31 | B-31 | new |   | 140 | 190 | Low |   |   |   |   |   |   |   |   |   |
| Total |   |   |   | 367.052 | 531.548 |   |   |   |   |   |   |   |   |   |   |

**Sheet: DailyFlow**

| Daily average flow at the two gates, September 2025 to August 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Averages of the hourly meter file. Hours in the January break and the April loss tests are left out of the cleaned columns. |   |   |   |   |   |   |   |   |   |
| Date | Gate 1 raw (gpm) | Gate 4 raw (gpm) | Hours left out | Gate 1 cleaned (gpm) | Gate 4 cleaned (gpm) | New leak (gpm) | B-7 (gpm) | Adjusted total, no B-31 (gpm) | Event |
| 2025-09-01 | 216.804 | 30.5375 | 0 | 216.804 | 30.5375 | 0 | 48.912 | 198.43 |   |
| 2025-09-02 | 224.892 | 31.1083 | 0 | 224.892 | 31.1083 | 0 | 48.912 | 207.088 |   |
| 2025-09-03 | 215.658 | 29.975 | 0 | 215.658 | 29.975 | 0 | 48.912 | 196.721 |   |
| 2025-09-04 | 217.463 | 30.3292 | 0 | 217.463 | 30.3292 | 0 | 48.912 | 198.88 |   |
| 2025-09-05 | 221.604 | 30.6125 | 0 | 221.604 | 30.6125 | 0 | 48.912 | 203.305 |   |
| 2025-09-06 | 113.992 | 7.6583 | 0 | 113.992 | 7.6583 | 0 | 48.912 | 72.738 |   |
| 2025-09-07 | 119.95 | 7.9583 | 0 | 119.95 | 7.9583 | 0 | 48.912 | 78.9963 |   |
| 2025-09-08 | 231.683 | 31.6833 | 0 | 231.683 | 31.6833 | 0 | 48.912 | 214.455 |   |
| 2025-09-09 | 224.229 | 29.7333 | 0 | 224.229 | 29.7333 | 0 | 48.912 | 205.05 |   |
| 2025-09-10 | 202.904 | 28.4167 | 0 | 202.904 | 28.4167 | 0 | 48.912 | 182.409 |   |
| 2025-09-11 | 202.733 | 27.3417 | 0 | 202.733 | 27.3417 | 0 | 48.912 | 181.163 |   |
| 2025-09-12 | 216.871 | 30.8375 | 0 | 216.871 | 30.8375 | 0 | 48.912 | 198.796 |   |
| 2025-09-13 | 116.287 | 7.625 | 0 | 116.287 | 7.625 | 0 | 48.912 | 75.0005 |   |
| 2025-09-14 | 119.25 | 7.925 | 0 | 119.25 | 7.925 | 0 | 48.912 | 78.263 |   |
| 2025-09-15 | 203.463 | 27.9 | 0 | 203.463 | 27.9 | 0 | 48.912 | 182.451 |   |
| 2025-09-16 | 210.488 | 28.8 | 0 | 210.488 | 28.8 | 0 | 48.912 | 190.375 |   |
| 2025-09-17 | 206.154 | 27.4708 | 0 | 206.154 | 27.4708 | 0 | 48.912 | 184.713 |   |
| 2025-09-18 | 215.921 | 29.85 | 0 | 215.921 | 29.85 | 0 | 48.912 | 196.859 |   |
| 2025-09-19 | 209.867 | 27.9292 | 0 | 209.867 | 27.9292 | 0 | 48.912 | 188.884 |   |
| 2025-09-20 | 112.608 | 7.5667 | 0 | 112.608 | 7.5667 | 0 | 48.912 | 71.263 |   |
| 2025-09-21 | 110.829 | 7.5292 | 0 | 110.829 | 7.5292 | 0 | 48.912 | 69.4463 |   |
| 2025-09-22 | 215.912 | 29.5958 | 0 | 215.912 | 29.5958 | 0 | 48.912 | 196.596 |   |
| 2025-09-23 | 205.754 | 27.3125 | 0 | 205.754 | 27.3125 | 0 | 48.912 | 184.155 |   |
| 2025-09-24 | 216.196 | 29.3375 | 0 | 216.196 | 29.3375 | 0 | 48.912 | 196.621 |   |
| 2025-09-25 | 203.308 | 27.4833 | 0 | 203.308 | 27.4833 | 0 | 48.912 | 181.88 |   |
| 2025-09-26 | 205.713 | 27.5625 | 0 | 205.713 | 27.5625 | 0 | 48.912 | 184.363 |   |
| 2025-09-27 | 113.267 | 7.4458 | 0 | 113.267 | 7.4458 | 0 | 48.912 | 71.8005 |   |
| 2025-09-28 | 104.688 | 7.3958 | 0 | 104.688 | 7.3958 | 0 | 48.912 | 63.1713 |   |
| 2025-09-29 | 200.942 | 26.3542 | 0 | 200.942 | 26.3542 | 0 | 48.912 | 178.384 |   |
| 2025-09-30 | 207.008 | 26.8458 | 0 | 207.008 | 26.8458 | 0 | 48.912 | 184.942 |   |
| 2025-10-01 | 204.092 | 27.6875 | 0 | 204.092 | 27.6875 | 0 | 48.5215 | 183.258 |   |
| 2025-10-02 | 205.208 | 26.3333 | 0 | 205.208 | 26.3333 | 0 | 48.5215 | 183.02 |   |
| 2025-10-03 | 209.7 | 27.525 | 0 | 209.7 | 27.525 | 0 | 48.5215 | 188.703 |   |
| 2025-10-04 | 100.521 | 7.2458 | 0 | 100.521 | 7.2458 | 0 | 48.5215 | 59.2452 |   |
| 2025-10-05 | 105.338 | 7.2667 | 0 | 105.338 | 7.2667 | 0 | 48.5215 | 64.0827 |   |
| 2025-10-06 | 189.442 | 25.9167 | 0 | 189.442 | 25.9167 | 0 | 48.5215 | 166.837 |   |
| 2025-10-07 | 212.058 | 27.3917 | 0 | 212.058 | 27.3917 | 0 | 48.5215 | 190.929 |   |
| 2025-10-08 | 208.404 | 26.45 | 0 | 208.404 | 26.45 | 0 | 48.5215 | 186.333 |   |
| 2025-10-09 | 204.779 | 26.2375 | 0 | 204.779 | 26.2375 | 0 | 48.5215 | 182.495 |   |
| 2025-10-10 | 198.275 | 25.6083 | 0 | 198.275 | 25.6083 | 0 | 48.5215 | 175.362 |   |
| 2025-10-11 | 99.5792 | 6.9708 | 0 | 99.5792 | 6.9708 | 0 | 48.5215 | 58.0285 |   |
| 2025-10-12 | 99.4875 | 6.875 | 0 | 99.4875 | 6.875 | 0 | 48.5215 | 57.841 |   |
| 2025-10-13 | 195.417 | 25.1583 | 0 | 195.417 | 25.1583 | 0 | 48.5215 | 172.054 |   |
| 2025-10-14 | 200.179 | 25.5917 | 0 | 200.179 | 25.5917 | 0 | 48.5215 | 177.249 |   |
| 2025-10-15 | 197.329 | 24.45 | 0 | 197.329 | 24.45 | 0 | 48.5215 | 173.258 |   |
| 2025-10-16 | 188.338 | 23.4833 | 0 | 188.338 | 23.4833 | 0 | 48.5215 | 163.299 |   |
| 2025-10-17 | 189.883 | 23.7083 | 0 | 189.883 | 23.7083 | 0 | 48.5215 | 165.07 |   |
| 2025-10-18 | 101.888 | 7.0958 | 0 | 101.888 | 7.0958 | 0 | 48.5215 | 60.4618 |   |
| 2025-10-19 | 107.537 | 7.5333 | 0 | 107.537 | 7.5333 | 0 | 48.5215 | 66.5493 |   |
| 2025-10-20 | 189.9 | 24.8583 | 0 | 189.9 | 24.8583 | 0 | 48.5215 | 166.237 |   |
| 2025-10-21 | 189.838 | 23.2292 | 0 | 189.838 | 23.2292 | 0 | 48.5215 | 164.545 |   |
| 2025-10-22 | 193.454 | 24.3833 | 0 | 193.454 | 24.3833 | 0 | 48.5215 | 169.316 |   |
| 2025-10-23 | 190.312 | 23.8125 | 0 | 190.312 | 23.8125 | 0 | 48.5215 | 165.603 |   |
| 2025-10-24 | 189.917 | 23.7375 | 0 | 189.917 | 23.7375 | 0 | 48.5215 | 165.133 |   |
| 2025-10-25 | 97.0583 | 6.8292 | 0 | 97.0583 | 6.8292 | 0 | 48.5215 | 55.366 |   |
| 2025-10-26 | 96.9875 | 6.95 | 0 | 96.9875 | 6.95 | 0 | 48.5215 | 55.416 |   |
| 2025-10-27 | 199.133 | 24.4 | 0 | 199.133 | 24.4 | 0 | 48.5215 | 175.012 |   |

… (308 more rows in the original file)

**Sheet: Supply**

| Supply at each gate |   |   |   |   |   |
|---|---|---|---|---|---|
| Hydrant flow tests of May 12, 2026, reduced to the lowest tank level on a maximum day |   |   |   |   |   |
| Item | Gate 1, Dwyer Ave | Gate 4, Welsh Bush Rd | Basis |   |   |
| Outlet diameter (in) | 2.5 | 2.5 | Two outlets each test |   |   |
| Outlet coefficient | 0.9 | 0.9 | Rounded and smooth |   |   |
| Pitot, outlet 1 (psi) | 21 | 25 |   |   |   |
| Pitot, outlet 2 (psi) | 19 | 23 |   |   |   |
| Test flow (gpm) | 1500.32 | 1643.68 | Q = 29.83 c d^2 sqrt(p), both outlets |   |   |
| Gauge elevation (ft) | 450.2 | 560.5 |   |   |   |
| Static (psi) | 85 | 90.5 |   |   |   |
| Residual (psi) | 63 | 76 |   |   |   |
| Tank level during test (ft) | 650.4 | 772.6 | SCADA |   |   |
| Static head at hydrant (ft) | 646.55 | 769.555 |   |   |   |
| Loss from tank at static (ft) | 3.85 | 3.045 | System demand at the time of test |   |   |
| Drop from static to residual (ft) | 50.82 | 33.495 |   |   |   |
| Tank level for design (ft) | 631 | 751.5 | Lowest level before fire reserve |   |   |
| Head at main, no plant flow (ft) | 627.15 | 748.455 | Design tank level less the static loss |   |   |
| Pressure at main, no plant flow (psi) | 76.6017 | 81.3658 |   |   |   |
| Flow at 20 psi in the public main (gpm) | 2499.12 | 3582.05 | State minimum pressure |   |   |
| Backflow preventer and meter losses (equipment data sheet 1) |   |   |   |   |   |
| Flow (gpm) | 10 in RPZ (psi) | 8 in RPZ (psi) | Note |   |   |
| 0 | 10.5 | 10.8 |   |   |   |
| 500 | 10.7 | 11 |   |   |   |
| 1000 | 10.9 | 11.6 |   |   |   |
| 1500 | 11.3 | 13 |   |   |   |
| 2000 | 12 | 15.2 | 8 in is rated 2,000 gpm for fire. Design flow is 2,467 gpm, so 10 in at both gates |   |   |
| 2500 | 12.9 | 18.4 |   |   |   |
| 3000 | 14.2 | - |   |   |   |
| 3500 | 16 | - |   |   |   |
| Supply curves at design tank level. Head leaving each RPZ, before any site pipe |   |   |   |   |   |
| Flow (gpm) | Gate 1 main (psi) | Gate 4 main (psi) |   | Gate 1 head after RPZ (ft) | Gate 4 head after RPZ (ft) |
| 0 | 76.6017 | 81.3658 |   | 601.74 | 723.045 |
| 250 | 75.8054 | 80.9225 |   | 599.648 | 721.768 |
| 500 | 73.7268 | 79.7656 |   | 594.559 | 718.808 |
| 750 | 70.51 | 77.9751 |   | 586.809 | 714.354 |
| 1000 | 66.2234 | 75.5892 |   | 576.559 | 708.494 |
| 1250 | 60.9124 | 72.633 |   | 563.684 | 701.059 |
| 1500 | 54.6105 | 69.1254 |   | 548.494 | 692.323 |
| 1750 | 47.3444 | 65.081 |   | 530.702 | 681.974 |
| 2000 | 39.1359 | 60.5121 |   | 510.709 | 670.388 |
| 2250 | 30.0034 | 55.429 |   | 488.325 | 657.358 |
| 2500 | 19.9631 | 49.8405 |   | 463.819 | 643.135 |
| 2750 | 9.0289 | 43.7545 |   | 436.761 | 627.278 |
| 3000 | -2.7866 | 37.1779 |   | 407.644 | 610.263 |
| 3250 | -15.4721 | 30.1171 |   | 375.917 | 591.528 |
| 3500 | -29.0173 | 22.5778 |   | 342.179 | 571.664 |

(1 chart on this sheet)

**Sheet: FieldTests**

| Field tests recomputed |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mohawk job 26-0417, checked from the raw gauge readings |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Section | ID (in) | Elev up | Elev dn | Length (ft) | Flow (gpm) | Static up | Static dn | Resid up | Resid dn | Loss (psi) | C computed | C reported |
| CT-1 | First St, Ave A to Ave B | 8 | 446 | 440.9 | 620 | 455 | 84.4 | 86.6 | 67.9 | 63.6 | 6.5078 | 50.7036 | 51 |
| CT-2 | Second St, Ave A to Ave B | 6 | 472.1 | 469.9 | 540 | 240 | 73.1 | 74.1 | 60 | 51 | 9.9524 | 42.0561 | 42 |
| CT-3 | Ave B, Second St to First St | 8 | 468.3 | 444.4 | 400 | 470 | 74.7 | 85 | 57.9 | 62.9 | 5.3463 | 45.968 | 46 |
| CT-4 | Third St, Ave B to Ave C | 8 | 504.4 | 508.1 | 610 | 430 | 59.1 | 57.5 | 49.5 | 43 | 4.8983 | 55.3744 | 56 |
| CT-5 | Hill Rd, B-20 to Ave A | 8.27 | 550.5 | 547.2 | 610 | 805 | 91.6 | 93 | 77.7 | 76.3 | 2.8286 | 127.787 | 128 |
| CT-6 | Hill Rd, Ave C to B-20 | 8.27 | 554.8 | 550.5 | 625 | 805 | 89.7 | 91.6 | 77.7 | 50 | 29.5615 | 36.4656 | 37 |
| CT-6 is a valve, not a bad pipe |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss measured on CT-6 (psi) |   |   |   |   |   |   | 29.5615 |   |   |   |   |   |   |
| Loss this pipe should have at the CT-5 C value (psi) |   |   |   |   |   |   | 2.8981 |   |   |   |   |   |   |
| Loss left over, taken by V-17 (psi) |   |   |   |   |   |   | 26.6633 |   |   |   |   |   |   |
| V-17 turns to seat as found |   |   |   |   |   |   | 3 |   |   |   |   |   |   |
| Turns to seat on the other 8 in 1998 valves (V-16, V-18, V-19, V-20) |   |   |   |   |   |   | 26.5 |   |   |   |   |   |   |
| V-17 share of full opening |   |   |   |   |   |   | 0.1132 |   |   |   |   |   |   |
| V-17 sits inside the CT-6 section, "just west of Ave C". The June log found it 3 turns off its seat and the crew returned it there. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The same 1998 pipe tested at C 128 one block west. Keep this pipe, open V-17, and repeat CT-6. If the repeat gives C below 120, replace it then. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Existing mains, for comparison (solver results, existing C values, Deerfield tank at 631 ft, no backflow preventer) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bldg | Fire flow needed (gpm) | Available today (gpm) | Share |   |   |   |   |   |   |   |   |   |   |
| B-3 | 1900 | 750 | 0.3947 |   |   |   |   |   |   |   |   |   |   |
| B-5 | 2000 | 680 | 0.34 |   |   |   |   |   |   |   |   |   |   |
| B-9 | 2100 | 480 | 0.2286 |   |   |   |   |   |   |   |   |   |   |
| B-12 | 1980 | 470 | 0.2374 |   |   |   |   |   |   |   |   |   |   |
| B-14 | 900 | 500 | 0.5556 |   |   |   |   |   |   |   |   |   |   |
| B-31 | 2100 | 440 | 0.2095 |   |   |   |   |   |   |   |   |   |   |
| B-20 | 1650 | 900 | 0.5455 | 1,890 gpm once V-17 is fully open (estimate) |   |   |   |   |   |   |   |   |   |
| B-22 | 1250 | 820 | 0.656 | 1,540 gpm once V-17 is fully open (estimate) |   |   |   |   |   |   |   |   |   |
| Check on the existing model: B-12 pump suction at 750 gpm computes to 20 psi. The March 18 test read 26 psi. The model is a little pessimistic. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Nodes**

| Nodes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Coordinates are on the new main. Ground elevations are from the survey (Watkins 26-118) at the road centerline node |   |   |   |   |   |   |   |
| Node | Survey node | Description | E (ft) | N (ft) | Ground elev (ft) | Zone | Elevation source |
| R1 |   | Gate 1, outlet of RPZ | 96 | 1459 | 448 | Low | At surveyed gate node |
| J11 | J-J11 | First St / Ave A | 402 | 1488 | 444.2 | Low | Survey |
| L3 | J-L3 | B-3 lead-in | 740 | 1488 | 441 | Low | Survey |
| J12 | J-J12 | First St / Ave B | 1102 | 1488 | 438.6 | Low | Survey |
| L5 | J-L5 | B-5 lead-in | 1460 | 1488 | 437.1 | Low | Survey |
| DI |   | First St, end of ductile iron | 1660 | 1488 | 436.6 | Low | Interpolated |
| J13 | J-J13 | First St / Ave C | 1802 | 1488 | 436 | Low | Survey |
| J21 | J-J21 | Second St / Ave A | 402 | 1052 | 470.4 | Low | Survey |
| L7 | J-L7 | B-7 lead-in | 740 | 1052 | 468.3 | Low | Survey |
| J22 | J-J22 | Second St / Ave B | 1102 | 1052 | 466.1 | Low | Survey |
| L9 | J-L9 | B-9 lead-in | 1460 | 1052 | 467 | Low | Survey |
| J23 | J-J23 | Second St / Ave C | 1802 | 1052 | 468.2 | Low | Survey |
| L31 | J-L31 | B-31 lead-in | 1802 | 1270 | 452.5 | Low | Survey |
| J31 | J-J31 | Third St / Ave A | 402 | 602 | 504.1 | Low | Survey |
| L14 | J-L14 | B-14 lead-in | 740 | 602 | 503 | Low | Survey |
| J32 | J-J32 | Third St / Ave B | 1102 | 602 | 502.3 | Low | Survey |
| L12 | J-L12 | B-12 lead-in | 1440 | 602 | 504 | Low | Survey |
| J33 | J-J33 | Third St / Ave C | 1802 | 602 | 506.2 | Low | Survey |
| D1 |   | PRV-1 outlet | 1802 | 290 | 537.4 | Low | Interpolated |
| U1 |   | PRV-1 inlet | 1802 | 290 | 537.4 | High | Interpolated |
| D2 |   | PRV-2 outlet | 402 | 300 | 530.2 | Low | Interpolated |
| U2 |   | PRV-2 inlet | 402 | 300 | 530.2 | High | Interpolated |
| J43 | J-J43 | Hill Rd / Ave C | 1802 | 152 | 552.4 | High | Survey |
| T17 |   | Hill Rd tie-in to 1998 main | 1740 | 144 | 551.9 | High | Interpolated |
| L20 | J-L20 | Hill Rd / Ave B, B-20 lead-in | 1100 | 144 | 548.2 | High | Survey |
| J41 | J-J41 | Hill Rd, B-22 lead-in | 440 | 144 | 544.6 | High | Survey |
| T41 |   | Hill Rd / Ave A tie-in | 402 | 144 | 544.6 | High | Survey |
| R4 |   | Gate 4, outlet of RPZ | 2100 | 183 | 558.1 | High | At surveyed gate node |

**Sheet: Pipes**

| Pipes and special links |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W = new main. E = existing 1998 ductile iron that stays. Lengths are center to center along the alignment |   |   |   |   |   |   |   |   |   |   |   |
| Link | From | To | Location | Size (in) | Material | ID (in) | C | Length (ft) | Model length (ft) | k in h = k Q^1.852 | ft/s per gpm |
| W-1 | R1 | J11 | Gate 1 to Ave A, First St | 12 | PVC C900 DR18 | 11.73 | 130 | 335 | 368.5 | 0 | 0.003 |
| W-2a | J11 | L3 | First St, Ave A to B-3 lead-in | 8 | PVC C900 DR18 | 8.04 | 130 | 338 | 371.8 | 0 | 0.0063 |
| W-2b | L3 | J12 | First St, B-3 lead-in to Ave B | 8 | PVC C900 DR18 | 8.04 | 130 | 362 | 398.2 | 0 | 0.0063 |
| W-3a | J12 | L5 | First St, Ave B to B-5 lead-in (impacted soil) | 8 | DI PC350, FKM, V-Bio | 8.43 | 120 | 358 | 393.8 | 0 | 0.0057 |
| W-3b | L5 | DI | First St, B-5 lead-in to E 1660 (impacted soil) | 8 | DI PC350, FKM, V-Bio | 8.43 | 120 | 200 | 220 | 0 | 0.0057 |
| W-3c | DI | J13 | First St, E 1660 to Ave C | 8 | PVC C900 DR18 | 8.04 | 130 | 142 | 156.2 | 0 | 0.0063 |
| W-4a | J21 | L7 | Second St, Ave A to B-7 frontage | 8 | PVC C900 DR18 | 8.04 | 130 | 338 | 371.8 | 0 | 0.0063 |
| W-4b | L7 | J22 | Second St, B-7 frontage to Ave B | 8 | PVC C900 DR18 | 8.04 | 130 | 362 | 398.2 | 0 | 0.0063 |
| W-5a | J22 | L9 | Second St, Ave B to B-9 lead-in | 8 | PVC C900 DR18 | 8.04 | 130 | 358 | 393.8 | 0 | 0.0063 |
| W-5b | L9 | J23 | Second St, B-9 lead-in to Ave C | 8 | PVC C900 DR18 | 8.04 | 130 | 342 | 376.2 | 0 | 0.0063 |
| W-6a | J31 | L14 | Third St, Ave A to B-14 lead-in | 8 | PVC C900 DR18 | 8.04 | 130 | 338 | 371.8 | 0 | 0.0063 |
| W-6b | L14 | J32 | Third St, B-14 lead-in to Ave B | 8 | PVC C900 DR18 | 8.04 | 130 | 362 | 398.2 | 0 | 0.0063 |
| W-7a | J32 | L12 | Third St, Ave B to B-12 lead-in | 8 | PVC C900 DR18 | 8.04 | 130 | 338 | 371.8 | 0 | 0.0063 |
| W-7b | L12 | J33 | Third St, B-12 lead-in to Ave C | 8 | PVC C900 DR18 | 8.04 | 130 | 362 | 398.2 | 0 | 0.0063 |
| W-8 | J11 | J21 | Ave A, First St to Second St | 8 | PVC C900 DR18 | 8.04 | 130 | 436 | 479.6 | 0 | 0.0063 |
| W-9 | J21 | J31 | Ave A, Second St to Third St | 8 | PVC C900 DR18 | 8.04 | 130 | 450 | 495 | 0 | 0.0063 |
| W-10 | J12 | J22 | Ave B, First St to Second St | 8 | PVC C900 DR18 | 8.04 | 130 | 436 | 479.6 | 0 | 0.0063 |
| W-11 | J22 | J32 | Ave B, Second St to Third St | 8 | PVC C900 DR18 | 8.04 | 130 | 450 | 495 | 0 | 0.0063 |
| W-12a | J13 | L31 | Ave C, First St to B-31 lead-in | 8 | PVC C900 DR18 | 8.04 | 130 | 218 | 239.8 | 0 | 0.0063 |
| W-12b | L31 | J23 | Ave C, B-31 lead-in to Second St | 10 | PVC C900 DR18 | 9.87 | 130 | 218 | 239.8 | 0 | 0.0042 |
| W-13 | J23 | J33 | Ave C, Second St to Third St | 10 | PVC C900 DR18 | 9.87 | 130 | 450 | 495 | 0 | 0.0042 |
| W-14a | J43 | U1 | Ave C, Hill Rd to PRV-1 | 12 | PVC C900 DR18 | 11.73 | 130 | 138 | 151.8 | 0 | 0.003 |
| W-14b | D1 | J33 | Ave C, PRV-1 to Third St | 12 | PVC C900 DR18 | 11.73 | 130 | 312 | 343.2 | 0 | 0.003 |
| W-15 | R4 | J43 | Gate 4 to Ave C, Hill Rd | 12 | PVC C900 DR18 | 11.73 | 130 | 329 | 361.9 | 0 | 0.003 |
| W-16 | J43 | T17 | Hill Rd, Ave C to tie-in on 1998 main | 10 | PVC C900 DR18 | 9.87 | 130 | 65.3 | 71.83 | 0 | 0.0042 |
| E-16 | T17 | L20 | Hill Rd, tie-in to B-20 (1998 DI, kept) | 8 | DI Class 52, 1998 (kept) | 8.27 | 120 | 640 | 640 | 0 | 0.006 |
| E-17 | L20 | J41 | Hill Rd, B-20 to B-22 (1998 DI, kept) | 8 | DI Class 52, 1998 (kept) | 8.27 | 120 | 660 | 660 | 0 | 0.006 |
| E-18 | J41 | T41 | Hill Rd, B-22 to Ave A (1998 DI, kept) | 8 | DI Class 52, 1998 (kept) | 8.27 | 120 | 38 | 38 | 0 | 0.006 |
| W-18a | T41 | U2 | Ave A, Hill Rd to PRV-2 | 8 | PVC C900 DR18 | 8.04 | 130 | 156 | 171.6 | 0 | 0.0063 |
| W-18b | D2 | J31 | Ave A, PRV-2 to Third St | 8 | PVC C900 DR18 | 8.04 | 130 | 302 | 332.2 | 0 | 0.0063 |
| GATE-1 | SRC | R1 | Gate 1 supply |   |   |   |   |   |   |   |   |
| GATE-4 | SRC | R4 | Gate 4 supply |   |   |   |   |   |   |   |   |
| PRV-1 | U1 | D1 | PRV-1, 8 in, high to low |   |   |   |   |   |   |   |   |
| PRV-2 | U2 | D2 | PRV-2, 6 in, high to low |   |   |   |   |   |   |   |   |
| CV-1 | D2 | U2 | CV-1 check bypass, 6 in, low to high |   |   |   |   |   |   |   |   |
|   |   |   | New main, total (ft) |   |   |   |   | 8495.3 |   |   |   |

**Sheet: Results**

| Results for every building |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Maximum day demand plus one fire, both tanks at their lowest maximum-day level. Hazen-Williams, one fire at a time. |   |   |   |   |   |   |   |   |   |   |   |
| Pressure in the yard main at each lead-in |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Both gates on |   |   | Gate 1 off |   |   | Gate 4 off |   |   |
| Bldg | Fire flow (gpm) | Needed (psi) | Residual (psi) | Margin (psi) | Meets? | Residual (psi) | Margin (psi) | Meets? | Residual (psi) | Margin (psi) | Meets? |
| B-3 | 1900 | 45 | 62.9378 | 17.9378 | YES | 60.105 | 15.105 | YES | 12.0869 | -32.9131 | NO |
| B-5 | 2000 | 45 | 64.0507 | 19.0507 | YES | 62.5538 | 17.5538 | YES | 3.4122 | -41.5878 | NO |
| B-9 | 2100 | 40 | 52.1849 | 12.1849 | YES | 51.0994 | 11.0994 | YES | below zero | -54.784 | NO |
| B-12 | 1980 | 30.4 | 37.9317 | 7.5317 | YES | 37.04 | 6.64 | YES | below zero | -55.339 | NO |
| B-14 | 900 | 30 | 41.4215 | 11.4215 | YES | 40.9902 | 10.9902 | YES | 21.8412 | -8.1588 | NO |
| B-20 | 1650 | 35 | 37.3038 | 2.3038 | YES | 37.3038 | 2.3038 | YES | below zero | -100.194 | NO |
| B-22 | 1250 | 40 | 44.7722 | 4.7722 | YES | 44.7722 | 4.7722 | YES | below zero | -63.127 | NO |
| B-31 | 2100 | 45 | 59.7578 | 14.7578 | YES | 58.5477 | 13.5477 | YES | below zero | -53.323 | NO |
| Fire flow available at the needed pressure, on top of maximum day demand (gpm) |   |   |   |   |   |   |   |   |   |   |   |
| Bldg | Needed (gpm) |   | Both gates on | Share |   | Gate 1 off | Share |   | Gate 4 off | Share | Pressure check (psi) |
| B-3 | 1900 |   | 3680 | 1.9368 |   | 2620 | 1.3789 |   | 1070 | 0.5632 | 45.0436 |
| B-5 | 2000 |   | 3580 | 1.79 |   | 2710 | 1.355 |   | 1060 | 0.53 | 45.1432 |
| B-9 | 2100 |   | 3360 | 1.6 |   | 2610 | 1.2429 |   | 810 | 0.3857 | 40.1693 |
| B-12 | 1980 |   | 3010 | 1.5202 |   | 2510 | 1.2677 |   | 570 | 0.2879 | 30.4297 |
| B-14 | 900 |   | 2980 | 3.3111 |   | 2470 | 2.7444 |   | 600 | 0.6667 | 30.2445 |
| B-20 | 1650 |   | 1700 | 1.0303 |   | 1700 | 1.0303 |   | 0 | 0 | 20.7043 |
| B-22 | 1250 |   | 1350 | 1.08 |   | 1350 | 1.08 |   | 0 | 0 | 22.2689 |
| B-31 | 2100 |   | 3540 | 1.6857 |   | 2680 | 1.2762 |   | 850 | 0.4048 | 45.2105 |
| Purple values are solver results, rounded down to 10 gpm. The Gate 4 off values are proved in runs 25 to 32. B-20 and B-22 sit below the needed pressure with Gate 4 off even at zero fire flow. |   |   |   |   |   |   |   |   |   |   |   |
| Sprinkler systems will draw less than the full flow at lower pressure. "NO" means the insurer demand in Table 1 is not met, not that there is no water. |   |   |   |   |   |   |   |   |   |   |   |
| Pressure with no fire (psi) |   |   |   |   |   |   |   |   |   |   |   |
| Bldg |   |   | Max day, both on | Max day, Gate 1 off | Max day, Gate 4 off | Peak hour, both on | Peak hour, Gate 1 off | Peak hour, Gate 4 off | Average day, normal tanks | No flow, tanks full |   |
| B-3 |   |   | 70.9725 | 70.9725 | 67.5728 | 70.7952 | 70.7952 | 65.6736 | 75.8199 | 78.6753 |   |
| B-5 |   |   | 72.6845 | 72.6845 | 69.2151 | 72.5297 | 72.5297 | 67.2725 | 77.4936 | 80.3636 |   |
| B-9 |   |   | 59.7644 | 59.7644 | 56.272 | 59.6299 | 59.6299 | 54.3294 | 64.5503 | 67.4199 |   |
| B-12 |   |   | 43.8008 | 43.8008 | 40.2608 | 43.7117 | 43.7117 | 38.3219 | 48.5357 | 51.4026 |   |
| B-14 |   |   | 44.181 | 44.181 | 40.712 | 44.0464 | 44.0464 | 38.7834 | 48.9781 | 51.8355 |   |
| B-20 |   |   | 74.5433 | 74.5433 | 20.7043 | 73.4769 | 73.4769 | 18.7294 | 83.2503 | 85.8636 |   |
| B-22 |   |   | 76.1013 | 76.1013 | 22.2689 | 75.0337 | 75.0337 | 20.31 | 84.8086 | 87.4221 |   |
| B-31 |   |   | 66.027 | 66.027 | 62.5316 | 65.8819 | 65.8819 | 60.5757 | 70.8206 | 73.697 |   |
| PRV-1 and its block of Avenue C shut, both gates on |   |   |   |   |   |   |   |   |   |   |   |
| Bldg | Fire flow (gpm) | Needed (psi) | Residual (psi) | Margin (psi) | Meets? |   |   |   |   |   |   |
| B-3 | 1900 | 45 | 55.7285 | 10.7285 | YES |   |   |   |   |   |   |
| B-5 | 2000 | 45 | 53.6195 | 8.6195 | YES |   |   |   |   |   |   |
| B-9 | 2100 | 40 | 40.2032 | 0.2032 | YES |   |   |   |   |   |   |
| B-12 | 1980 | 30.4 | 25.4522 | -4.9478 | NO |   |   |   |   |   |   |
| B-14 | 900 | 30 | 37.137 | 7.137 | YES |   |   |   |   |   |   |
| B-20 | 1650 | 35 | 44.4052 | 9.4052 | YES |   |   |   |   |   |   |
| B-22 | 1250 | 40 | 50.4938 | 10.4938 | YES |   |   |   |   |   |   |
| B-31 | 2100 | 45 | 46.0828 | 1.0828 | YES |   |   |   |   |   |   |
| Largest flow balance error, all runs (gpm) |   |   |   |   |   | 0 |   |   |   |   |   |
| Largest loop closure error, all runs (ft) |   |   |   |   |   | 0 |   |   |   |   |   |
| Top velocity with Gate 1 off (ft/s). It is in the kept 8 in pipe on Hill Road, B-20 fire |   |   |   |   |   | 10.0518 |   |   |   |   |   |

**Sheet: R\_Demand**

| Runs: demand at each node (gpm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Runs 1 to 24 are the required cases. 25 to 32 give the flow the system can reach with Gate 4 off. 33 to 40 are demand-only runs. 41 to 50 are shutdowns inside the site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| Condition | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off |
| Fire at | B-3 | B-5 | B-9 | B-12 | B-14 | B-20 | B-22 | B-31 | B-3 | B-5 | B-9 | B-12 | B-14 | B-20 | B-22 |
| Fire flow (gpm) | 1900 | 2000 | 2100 | 1980 | 900 | 1650 | 1250 | 2100 | 1900 | 2000 | 2100 | 1980 | 900 | 1650 | 1250 |
| Demand set | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day |
| Deerfield (ft) | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 |
| Graffenburg (ft) | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 |
| R1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L3 | 2030.92 | 130.923 | 130.923 | 130.923 | 130.923 | 130.923 | 130.923 | 130.923 | 2030.92 | 130.923 | 130.923 | 130.923 | 130.923 | 130.923 | 130.923 |
| J12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L5 | 22.5055 | 2022.51 | 22.5055 | 22.5055 | 22.5055 | 22.5055 | 22.5055 | 22.5055 | 22.5055 | 2022.51 | 22.5055 | 22.5055 | 22.5055 | 22.5055 | 22.5055 |
| DI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L9 | 21.4094 | 21.4094 | 2121.41 | 21.4094 | 21.4094 | 21.4094 | 21.4094 | 21.4094 | 21.4094 | 21.4094 | 2121.41 | 21.4094 | 21.4094 | 21.4094 | 21.4094 |
| J23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L31 | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 2240 | 140 | 140 | 140 | 140 | 140 | 140 | 140 |
| J31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L14 | 14.0446 | 14.0446 | 14.0446 | 14.0446 | 914.045 | 14.0446 | 14.0446 | 14.0446 | 14.0446 | 14.0446 | 14.0446 | 14.0446 | 914.045 | 14.0446 | 14.0446 |
| J32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L12 | 5.241 | 5.241 | 5.241 | 1985.24 | 5.241 | 5.241 | 5.241 | 5.241 | 5.241 | 5.241 | 5.241 | 1985.24 | 5.241 | 5.241 | 5.241 |
| J33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| U1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| U2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| T17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L20 | 26.5244 | 26.5244 | 26.5244 | 26.5244 | 26.5244 | 1676.52 | 26.5244 | 26.5244 | 26.5244 | 26.5244 | 26.5244 | 26.5244 | 26.5244 | 1676.52 | 26.5244 |
| J41 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 1256.4 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 1256.4 |
| T41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: R\_Flow**

| Runs: flow in each link (gpm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Purple = solver output (global gradient method), pasted as values. Negative means flow runs from the To node to the From node. The check rows prove the numbers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Condition |   |   | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off |
| Fire at |   |   | B-3 | B-5 | B-9 | B-12 | B-14 | B-20 | B-22 | B-31 | B-3 | B-5 | B-9 | B-12 | B-14 |
| Fire flow (gpm) |   |   | 1900 | 2000 | 2100 | 1980 | 900 | 1650 | 1250 | 2100 | 1900 | 2000 | 2100 | 1980 | 900 |
| Demand set |   |   | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day |
| Deerfield (ft) |   |   | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 |
| Graffenburg (ft) |   |   | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 |
| W-1 | R1 | J11 | 537.646 | 433.614 | 426.404 | 319.896 | 121.956 | 0 | 0 | 398.707 | 0 | 0 | 0 | 0 | 0 |
| W-2a | J11 | L3 | 1018.36 | 555.235 | 281.244 | 90.4362 | -41.5776 | 59.8366 | 59.8366 | 361.996 | 848.356 | 446.861 | 122.848 | -78.7816 | -113.638 |
| W-2b | L3 | J12 | -1012.57 | 424.312 | 150.321 | -40.4865 | -172.5 | -71.086 | -71.086 | 231.073 | -1182.57 | 315.938 | -8.075 | -209.704 | -244.56 |
| W-3a | J12 | L5 | -485.371 | 1063.26 | -117.085 | -237.91 | -208.429 | -12.1396 | -12.1396 | 514.441 | -579.292 | 1013.84 | -235.335 | -341.301 | -244.118 |
| W-3b | L5 | DI | -507.877 | -959.246 | -139.591 | -260.416 | -230.934 | -34.6452 | -34.6452 | 491.936 | -601.797 | -1008.67 | -257.84 | -363.806 | -266.624 |
| W-3c | DI | J13 | -507.877 | -959.246 | -139.591 | -260.416 | -230.934 | -34.6452 | -34.6452 | 491.936 | -601.797 | -1008.67 | -257.84 | -363.806 | -266.624 |
| W-4a | J21 | L7 | -218.408 | 78.4725 | 285.656 | -61.0562 | -179.992 | -25.8677 | -25.8677 | 190.083 | -338.313 | -83.1614 | 224.259 | -133.741 | -214.53 |
| W-4b | L7 | J22 | -218.408 | 78.4725 | 285.656 | -61.0562 | -179.992 | -25.8677 | -25.8677 | 190.083 | -338.313 | -83.1614 | 224.259 | -133.741 | -214.53 |
| W-5a | J22 | L9 | -415.706 | -202.408 | 999.25 | -347.425 | -272.929 | -31.0702 | -31.0702 | 272.916 | -508.166 | -328.735 | 967.239 | -442.3 | -312.565 |
| W-5b | L9 | J23 | -437.115 | -223.818 | -1122.16 | -368.834 | -294.338 | -52.4796 | -52.4796 | 251.507 | -529.575 | -350.144 | -1154.17 | -463.709 | -333.974 |
| W-6a | J31 | L14 | -262.303 | -200.093 | -140.496 | 290.516 | 343.525 | -33.969 | -33.969 | -153.372 | -259 | -209.849 | -156.878 | 262.911 | 328.168 |
| W-6b | L14 | J32 | -276.347 | -214.138 | -154.541 | 276.471 | -570.52 | -48.0136 | -48.0136 | -167.417 | -273.045 | -223.893 | -170.923 | 248.867 | -585.876 |
| W-7a | J32 | L12 | -606.244 | -572.205 | -600.727 | 760.264 | -441.654 | -101.757 | -101.757 | -533.618 | -706.466 | -676.221 | -686.643 | 689.021 | -488.284 |
| W-7b | L12 | J33 | -611.485 | -577.446 | -605.968 | -1224.98 | -446.895 | -106.998 | -106.998 | -538.859 | -711.707 | -681.462 | -691.884 | -1296.22 | -493.525 |
| W-8 | J11 | J21 | -480.711 | -121.621 | 145.16 | 229.46 | 163.533 | -59.8366 | -59.8366 | 36.7112 | -848.356 | -446.861 | -122.848 | 78.7816 | 113.638 |
| W-9 | J21 | J31 | -262.303 | -200.093 | -140.496 | 290.516 | 343.525 | -33.969 | -33.969 | -153.372 | -510.043 | -363.699 | -347.106 | 212.523 | 328.168 |
| W-10 | J12 | J22 | -527.195 | -638.947 | 267.407 | 197.424 | 35.9283 | -58.9464 | -58.9464 | -283.368 | -603.275 | -697.901 | 227.26 | 131.596 | -0.4421 |
| W-11 | J22 | J32 | -329.897 | -358.067 | -446.187 | 483.793 | 128.865 | -53.7439 | -53.7439 | -366.201 | -433.422 | -452.328 | -515.72 | 440.154 | 97.5924 |
| W-12a | J13 | L31 | -507.877 | -959.246 | -139.591 | -260.416 | -230.934 | -34.6452 | -34.6452 | 491.936 | -601.797 | -1008.67 | -257.84 | -363.806 | -266.624 |
| W-12b | L31 | J23 | -647.877 | -1099.25 | -279.591 | -400.416 | -370.934 | -174.645 | -174.645 | -1748.06 | -741.797 | -1148.67 | -397.84 | -503.806 | -406.624 |
| W-13 | J23 | J33 | -1084.99 | -1323.06 | -1401.75 | -769.25 | -665.272 | -227.125 | -227.125 | -1496.56 | -1271.37 | -1498.81 | -1552.01 | -967.515 | -740.598 |
| W-14a | J43 | U1 | 1696.48 | 1900.51 | 2007.72 | 1994.23 | 1112.17 | 334.123 | 334.123 | 2035.42 | 1983.08 | 2180.27 | 2243.9 | 2263.73 | 1234.12 |
| W-14b | D1 | J33 | 1696.48 | 1900.51 | 2007.72 | 1994.23 | 1112.17 | 334.123 | 334.123 | 2035.42 | 1983.08 | 2180.27 | 2243.9 | 2263.73 | 1234.12 |
| W-15 | R4 | J43 | 1729.41 | 1933.44 | 2040.65 | 2027.16 | 1145.1 | 2017.05 | 1617.05 | 2068.35 | 2267.05 | 2367.05 | 2467.05 | 2347.05 | 1267.05 |
| W-16 | J43 | T17 | 32.9292 | 32.9292 | 32.9292 | 32.9292 | 32.9292 | 1682.93 | 1282.93 | 32.9292 | 283.972 | 186.78 | 223.157 | 83.3175 | 32.9292 |
| E-16 | T17 | L20 | 32.9292 | 32.9292 | 32.9292 | 32.9292 | 32.9292 | 1682.93 | 1282.93 | 32.9292 | 283.972 | 186.78 | 223.157 | 83.3175 | 32.9292 |
| E-17 | L20 | J41 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 6.4048 | 1256.4 | 6.4048 | 257.448 | 160.255 | 196.633 | 56.7931 | 6.4048 |
| E-18 | J41 | T41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 251.043 | 153.85 | 190.228 | 50.3883 | 0 |
| W-18a | T41 | U2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 251.043 | 153.85 | 190.228 | 50.3883 | 0 |
| W-18b | D2 | J31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 251.043 | 153.85 | 190.228 | 50.3883 | 0 |
| GATE-1 | SRC | R1 | 537.646 | 433.614 | 426.404 | 319.896 | 121.956 | 0 | 0 | 398.707 | 0 | 0 | 0 | 0 | 0 |
| GATE-4 | SRC | R4 | 1729.41 | 1933.44 | 2040.65 | 2027.16 | 1145.1 | 2017.05 | 1617.05 | 2068.35 | 2267.05 | 2367.05 | 2467.05 | 2347.05 | 1267.05 |
| PRV-1 | U1 | D1 | 1696.48 | 1900.51 | 2007.72 | 1994.23 | 1112.17 | 334.123 | 334.123 | 2035.42 | 1983.08 | 2180.27 | 2243.9 | 2263.73 | 1234.12 |
| PRV-2 | U2 | D2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 251.043 | 153.85 | 190.228 | 50.3883 | 0 |
| CV-1 | D2 | U2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Flow balance at each node: in, less out, less demand (gpm). Should be zero |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R1 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J11 |   |   | -0 | -0 | 0 | 0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L3 |   |   | -0 | 0 | 0 | -0 | 0 | -0 | -0 | -0 | 0 | -0 | -0 | -0 | 0 |
| J12 |   |   | 0 | -0 | 0 | 0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L5 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DI |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J13 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J21 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 | -0 | 0 | 0 | 0 |
| L7 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J22 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 | 0 | -0 |
| L9 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J23 |   |   | 0 | 0 | 0 | -0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L31 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| J31 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -0 | 0 |
| L14 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (15 more rows and more columns in the original file)

**Sheet: R\_Loss**

| Runs: head loss in each link (ft) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formula from the flow and the pipe data. Nothing here comes from the solver. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Condition |   |   | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Both gates on | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off | Gate 1 off |
| Fire at |   |   | B-3 | B-5 | B-9 | B-12 | B-14 | B-20 | B-22 | B-31 | B-3 | B-5 | B-9 | B-12 | B-14 |
| Fire flow (gpm) |   |   | 1900 | 2000 | 2100 | 1980 | 900 | 1650 | 1250 | 2100 | 1900 | 2000 | 2100 | 1980 | 900 |
| Demand set |   |   | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day | Max day |
| Deerfield (ft) |   |   | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 | 631 |
| Graffenburg (ft) |   |   | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 | 751.5 |
| W-1 | R1 | J11 | 0.3299 | 0.2216 | 0.2148 | 0.1261 | 0.0211 | 0 | 0 | 0.1897 | 0 | 0 | 0 | 0 | 0 |
| W-2a | J11 | L3 | 6.8409 | 2.2246 | 0.6312 | 0.0772 | -0.0183 | 0.0359 | 0.0359 | 1.0074 | 4.8777 | 1.488 | 0.1361 | -0.0598 | -0.1178 |
| W-2b | L3 | J12 | -7.2497 | 1.4479 | 0.2119 | -0.0187 | -0.2734 | -0.0529 | -0.0529 | 0.4698 | -9.6638 | 0.8386 | -0.0009 | -0.3925 | -0.5219 |
| W-3a | J12 | L5 | -1.6914 | 7.2271 | -0.1215 | -0.4516 | -0.3535 | -0.0018 | -0.0018 | 1.8837 | -2.347 | 6.6173 | -0.4426 | -0.881 | -0.4737 |
| W-3b | L5 | DI | -1.0276 | -3.3366 | -0.094 | -0.2983 | -0.2388 | -0.0071 | -0.0071 | 0.9687 | -1.4071 | -3.662 | -0.2928 | -0.554 | -0.3116 |
| W-3c | DI | J13 | -0.7924 | -2.5727 | -0.0725 | -0.23 | -0.1841 | -0.0055 | -0.0055 | 0.7469 | -1.0849 | -2.8236 | -0.2258 | -0.4272 | -0.2402 |
| W-4a | J21 | L7 | -0.3952 | 0.0594 | 0.6497 | -0.0373 | -0.2762 | -0.0076 | -0.0076 | 0.3056 | -0.8888 | -0.0661 | 0.415 | -0.1593 | -0.3823 |
| W-4b | L7 | J22 | -0.4233 | 0.0636 | 0.6958 | -0.0399 | -0.2958 | -0.0081 | -0.0081 | 0.3273 | -0.9519 | -0.0708 | 0.4445 | -0.1707 | -0.4094 |
| W-5a | J22 | L9 | -1.3786 | -0.3636 | 6.996 | -0.9888 | -0.6324 | -0.0113 | -0.0113 | 0.6324 | -1.9997 | -0.8926 | 6.5866 | -1.5464 | -0.813 |
| W-5b | L9 | J23 | -1.4454 | -0.4184 | -8.2851 | -1.0553 | -0.6949 | -0.0285 | -0.0285 | 0.5193 | -2.0621 | -0.9584 | -8.7281 | -1.6124 | -0.878 |
| W-6a | J31 | L14 | -0.5548 | -0.336 | -0.1746 | 0.6703 | 0.9143 | -0.0126 | -0.0126 | -0.2053 | -0.5419 | -0.367 | -0.2141 | 0.5571 | 0.84 |
| W-6b | L14 | J32 | -0.6544 | -0.4081 | -0.223 | 0.655 | -2.5055 | -0.0256 | -0.0256 | -0.2587 | -0.64 | -0.4432 | -0.2688 | 0.539 | -2.6318 |
| W-7a | J32 | L12 | -2.6179 | -2.3522 | -2.5739 | 3.9814 | -1.4561 | -0.096 | -0.096 | -2.0669 | -3.4754 | -3.2049 | -3.2969 | 3.3181 | -1.7535 |
| W-7b | L12 | J33 | -2.8488 | -2.5621 | -2.8014 | -10.3155 | -1.5939 | -0.1129 | -0.1129 | -2.2541 | -3.7735 | -3.4819 | -3.5811 | -11.454 | -1.9155 |
| W-8 | J11 | J21 | -2.1974 | -0.1724 | 0.2392 | 0.5586 | 0.2983 | -0.0463 | -0.0463 | 0.0188 | -6.2919 | -1.9194 | -0.1756 | 0.0771 | 0.152 |
| W-9 | J21 | J31 | -0.7386 | -0.4474 | -0.2324 | 0.8924 | 1.2172 | -0.0168 | -0.0168 | -0.2734 | -2.5309 | -1.3529 | -1.2408 | 0.5002 | 1.1184 |
| W-10 | J12 | J22 | -2.607 | -3.722 | 0.7416 | 0.4228 | 0.018 | -0.0451 | -0.0451 | -0.8257 | -3.3463 | -4.3829 | 0.5487 | 0.1995 | -0 |
| W-11 | J22 | J32 | -1.1293 | -1.3144 | -1.9755 | 2.2949 | 0.198 | -0.0392 | -0.0392 | -1.3702 | -1.8721 | -2.0262 | -2.5833 | 1.9264 | 0.1184 |
| W-12a | J13 | L31 | -1.2164 | -3.9497 | -0.1112 | -0.3531 | -0.2826 | -0.0084 | -0.0084 | 1.1467 | -1.6656 | -4.3348 | -0.3466 | -0.6558 | -0.3688 |
| W-12b | L31 | J23 | -0.7032 | -1.872 | -0.1483 | -0.2884 | -0.2503 | -0.062 | -0.062 | -4.42 | -0.9036 | -2.0309 | -0.285 | -0.4414 | -0.2968 |
| W-13 | J23 | J33 | -3.772 | -5.4467 | -6.0618 | -1.9951 | -1.5246 | -0.2083 | -0.2083 | -6.8428 | -5.0591 | -6.8619 | -7.3198 | -3.0507 | -1.8596 |
| W-14a | J43 | U1 | 1.1416 | 1.4089 | 1.5596 | 1.5402 | 0.5223 | 0.0563 | 0.0563 | 1.5996 | 1.5243 | 1.8169 | 1.9163 | 1.9478 | 0.6333 |
| W-14b | D1 | J33 | 2.5811 | 3.1852 | 3.526 | 3.4822 | 1.1808 | 0.1273 | 0.1273 | 3.6166 | 3.4463 | 4.1077 | 4.3324 | 4.4036 | 1.4318 |
| W-15 | R4 | J43 | 2.8203 | 3.4674 | 3.8318 | 3.785 | 1.3143 | 3.7502 | 2.4904 | 3.9287 | 4.6562 | 5.0437 | 5.4454 | 4.965 | 1.5852 |
| W-16 | J43 | T17 | 0.0008 | 0.0008 | 0.0008 | 0.0008 | 0.0008 | 1.2341 | 0.7465 | 0.0008 | 0.0457 | 0.021 | 0.0293 | 0.0047 | 0.0008 |
| E-16 | T17 | L20 | 0.0207 | 0.0207 | 0.0207 | 0.0207 | 0.0207 | 30.1815 | 18.2582 | 0.0207 | 1.1182 | 0.5147 | 0.7156 | 0.1154 | 0.0207 |
| E-17 | L20 | J41 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 18.1142 | 0.001 | 0.9617 | 0.3997 | 0.5838 | 0.0585 | 0.001 |
| E-18 | J41 | T41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0528 | 0.0213 | 0.0316 | 0.0027 | 0 |
| W-18a | T41 | U2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2361 | 0.0953 | 0.1412 | 0.0121 | 0 |
| W-18b | D2 | J31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.457 | 0.1845 | 0.2734 | 0.0234 | 0 |
| GATE-1 | SRC | R1 | 33.5929 | 30.9718 | 30.8073 | 28.6439 | 26.0153 | 0 | 0 | 30.1965 | 0 | 0 | 0 | 0 | 0 |
| GATE-4 | SRC | R4 | 65.5813 | 74.8628 | 80.1037 | 79.4241 | 44.1152 | 78.9175 | 60.8217 | 81.5097 | 92.0297 | 97.6091 | 103.378 | 96.478 | 47.9509 |
| PRV-1 | U1 | D1 | 11.2131 | 14.0725 | 15.7049 | 15.4946 | 4.8192 | 0.435 | 0.435 | 16.1412 | 15.3218 | 18.5205 | 19.6171 | 19.9656 | 5.934 |
| PRV-2 | U2 | D2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.688 | 0.2584 | 0.395 | 0.0277 | 0 |
| CV-1 | D2 | U2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gate rows: street main, service pipe, meter, and RPZ together. PRV rows: wide-open loss at this flow, the least the valve can take |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (9 more sheets in the original file: R\_Head, R\_Press, Valves, Schedules, AveC\_Profile, Restraint, Soils, Cost, BuildOrder)

## Utica\_Yard\_Mains\_Design\_Report.docx

[Open the file](output/Utica_Yard_Mains_Design_Report.docx) · Word document, 234 KB

Halvorsen Pruyn Aerospace, Utica Works. WO-2026-118442. October 23, 2026. Preliminary design for budget, Authority, and insurer review. Not for construction.

**Decision for Gary Grant: release \$4.2 million for construction.** The estimate is **\$4,179,465**, with the 15 percent contingency. That is \$20,535 under the limit. Engineering, permits, and plant staff time are not in it. Digging starts in April 2027 and ends in November.

##### What the money buys

- 8,495 ft of new main, 26 valves, and 32 hydrants in place of the cast iron from 1938 and 1952. The cast iron has broken or leaked 40 times since 2000.

- Full insurer fire flow at all eight protected buildings when both gates are on, and when Gate 1 (Dwyer Avenue) is off. Gate 1 is the side that has failed twice since 2019. By our model, no building has full fire flow today.

- One break will take out no more than one building feed and four hydrants. January’s break took 16 hours.

- A second water feed to the forge. The forge moves to new pipe by turning valves, with the old feed ready behind it.

##### What it does not buy

**With Gate 4 (Welsh Bush Road) off, no building gets full fire flow.** Lorraine Watson asked for full flow with either gate off. We can meet that for Gate 1 only.

| **Supply condition** | **Buildings with full fire flow** | **What is left**                                                                           |
|----------------------|-----------------------------------|--------------------------------------------------------------------------------------------|
| Both gates on        | 8 of 8                            | Tightest margin is 2.3 psi, at B-20                                                        |
| Gate 1 off           | 8 of 8                            | Tightest margin is 2.3 psi, at B-20                                                        |
| Gate 4 off           | **0 of 8**                        | 29 to 67 percent of the needed flow at six buildings. Domestic water only at B-20 and B-22 |

Larger yard pipe will not fix this, because the pressure in Dwyer Avenue is too low. The fix is a fire tank and pump on site, or a booster station at Gate 1. Neither is priced here, and neither fits in the \$4.2 million. The insurer needs to hear this from you before the 2027 renewal.

##### One change we made for safety

The two gates are on different public systems, 53 psi apart. Layla asked for one open loop with V-31 taken out. V-31 is the valve that keeps them apart. Opened up, the B-12 fire pump could put out about 220 psi into piping we take to be rated for 175. The design still ties both gates together, but through two pressure reducing valves. **Leave V-31 shut until the old main is capped.**

##### Do these now. They need no capital

- **Open V-17 on Hill Road.** It is almost shut. Opening it should give B-20 and B-22 about twice the fire flow they have today.

- **Find the leak on the Gate 1 side.** About 45,000 gallons a day has been going into the ground since the summer.

##### Main cost risk

We have half a percent of room. If bids run high, drop Second Street between Avenues A and B. That saves \$220,948 and every building that passes still passes.

#### 1. What we are building

(picture: Figure 1. New mains and pressure zones. Pipe width follows pipe size. Sheet C-101 has sizes, valves, and hydrants.)

Figure 1. New mains and pressure zones. Pipe width follows pipe size. Sheet C-101 has sizes, valves, and hydrants.

**Pipe.** 6,073 ft of 8 in, 733 ft of 10 in, and 1,114 ft of 12 in PVC C900 DR18, the site standard. Past the old tank area at B-5 we use 575 ft of 8 in ductile iron with fluorocarbon (FKM) gaskets and polyethylene wrap. Two borings there found benzene, toluene, PCE, and TCE, which pass through PVC and standard gaskets.

**Gates.** Each gate gets a 10 in meter and a 10 in reduced pressure backflow preventer (RPZ) in a heated building above ground, with a 12 in service from the Authority’s tap.

**Pressure zones.** Hill Road is the high zone, fed by Gate 4. Third Street and below is the low zone, fed by Gate 1. PRV-1 (8 in, Avenue C, set at 32 psi) and PRV-2 (6 in, Avenue A, set at 30 psi) join them. Both stay shut on a normal day. They open by themselves when the low zone drops, as in a fire or with Gate 1 off. A check valve beside PRV-2 lets low zone water reach Hill Road when Gate 4 is off.

**If a PRV sticks open,** a 6 in relief valve opens at about 640 ft of head and the guard desk gets an alarm. The B-12 pump then peaks near 163 psi. Without the relief valve it would reach about 209.

**New block on Avenue A,** Hill Road to Third Street. There is no main there today. It closes the loop, gives B-20 and B-22 a second way to get water, and backs up PRV-1.

**Insurer’s layout rules.** Any one break can be shut off with no more than one protected building feed and four hydrants lost. Hydrants are 300 ft apart at most, each with its own valve. The 40 ft setback from buildings is met except along Third Street at B-12 and B-14, where the road allows only 31 ft.

**Avenue C crossings,** with the clearance each one gets. Sheet C-201 has the profile.

| **Station** | **Crossing**            | **New main goes** | **Clear (ft)** | **Needed (ft)** |
|-------------|-------------------------|-------------------|----------------|-----------------|
| 2+06        | 24 in storm sewer       | Over              | 4.1            | 1.5             |
| 4+68        | 15 in sanitary sewer    | Over              | 1.5            | 1.5             |
| 6+72        | 13.8 kV duct bank, live | Under             | 1.15           | 1.0             |
| 7+91        | 4 in gas                | Under             | 1.75           | 1.0             |

#### 2. How it performs

Each building was checked at maximum day demand plus its own fire, with both public tanks at their lowest normal level. Maximum day is 367 gpm. Peak hour is 532 gpm. Pressures are in the yard main at the building feed.

| **Building**        | **Fire flow needed (gpm)** | **Pressure needed (psi)** | **Both gates on (psi)** | **Gate 1 off (psi)** | **Gate 4 off: flow available (gpm)** | **Today: flow available (gpm)** |
|---------------------|----------------------------|---------------------------|-------------------------|----------------------|--------------------------------------|---------------------------------|
| B-3 Forge           | 1,900                      | 45                        | 62.9                    | 60.1                 | 1,070                                | 750                             |
| B-5 Machining       | 2,000                      | 45                        | 64.1                    | 62.6                 | 1,060                                | 680                             |
| B-9 Assembly        | 2,100                      | 40                        | 52.2                    | 51.1                 | 810                                  | 480                             |
| B-12 Warehouse      | 1,980                      | 30.4                      | 37.9                    | 37.0                 | 570                                  | 470                             |
| B-14 Administration | 900                        | 30                        | 41.4                    | 41.0                 | 600                                  | 500                             |
| B-20 Engine test    | 1,650                      | 35                        | 37.3                    | 37.3                 | 0                                    | 900                             |
| B-22 Laboratory     | 1,250                      | 40                        | 44.8                    | 44.8                 | 0                                    | 820                             |
| B-31 Additive mfg.  | 2,100                      | 45                        | 59.8                    | 58.5                 | 850                                  | 440                             |

The two right-hand columns give flow at the needed pressure. The “today” column comes from our model of the old mains, with V-17 as found. The B-12 figure of 30.4 psi comes from working back through the pump curve, as the insurer’s note 1 asks.

**Why Gate 4 off fails.** The plant climbs about 100 ft from Dwyer Avenue to Hill Road. At the flow of a large fire, 2,000 gpm or more, the Dwyer Avenue main itself falls below 40 psi. The State does not let us pull it below 20. Even with no loss in our own pipe, every building falls short. B-20 and B-22 have about 21 psi with no fire at all.

**What would fix it.** (a) A fire tank and pump on site, about 252,000 gallons for two hours at 2,100 gpm. (b) A booster at Gate 1. At the flow we need it would pull Dwyer Avenue to about 21 psi, against the State’s limit of 20, so the Authority may refuse it. (c) Line valves in Welsh Bush Road on both sides of our tap would not add flow, but would make a Gate 4 outage less likely. Until one is done, treat a Gate 4 outage as a fire protection impairment: fire watch, call the insurer, and limit hot work.

**With part of the new main shut.** With PRV-1 and upper Avenue C shut, seven of eight buildings still pass. B-12 is 5 psi short. If the main breaks between Gate 4 and B-20, both Hill Road buildings keep domestic water through Avenue A but lose fire flow.

**Daily pressure.** The backflow preventers take about 11 psi. The low zone will run that much below today. B-3 will see about 66 to 79 psi on First Street, and about 6 psi less at its second feed, which is on higher ground.

#### 3. Where the design differs from the request

| **You asked for**                                            | **We drew**                                                             | **Why**                                                                                                                                                                                                       |
|--------------------------------------------------------------|-------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| One loop, with V-31 taken out                                | One loop through two PRVs. V-31 stays shut until the old main is capped | The gates are 123 ft (53 psi) apart. First Street would reach about 145 psi, the B-12 pump about 220 psi, and Welsh Bush water would push toward Dwyer Avenue                                                 |
| Meter and backflow in the Gate 1 pit, and the same at Gate 4 | New heated buildings above ground at both gates                         | The plant’s chemicals call for an RPZ. An RPZ can dump 500 gpm and fails if its port goes under water. The Gate 1 pit is wet most of the year and neither pit drains. This costs \$198,030 more than the pits |
| New Hill Road pipe, Avenue C to B-20                         | Keep the 1998 pipe west of E 1740                                       | The pipe is sound. V-17 sits inside the tested length and was 3 turns from shut, where its neighbors take 26 or 27. The next length of the same pipe tested at C 128. This saves \$189,336                    |
| C900 throughout                                              | Ductile iron for 575 ft of First Street                                 | Solvents and fuel in the ground at B-5                                                                                                                                                                        |
| Full fire flow with either gate off                          | Met with Gate 1 off. Not met with Gate 4 off                            | See section 2                                                                                                                                                                                                 |
| 5 ft of cover (site standard)                                | About 4 ft for 60 ft of Avenue C, under insulation board                | The main passes over a 15 in sanitary sewer and needs 18 in of clearance                                                                                                                                      |

#### 4. Build order

New mains go in beside the old ones with no connection between them. Each building moves over once the new main is tested and disinfected. The old system stays live until the last move.

(picture: Figure 2. Build order by stage.)

Figure 2. Build order by stage.

| **Stage** | **When (2027)**     | **Work**                                                                                                                                    | **Forge water**                               |
|-----------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| 0         | Now to March        | Open V-17 and repeat test CT-6. Find the leak. Repair V-05. Authority, State, and insurer reviews. Order RPZs and PRVs. Bids in January     | Old main                                      |
| 1         | April to May        | Gate 4. PRV-1. Hill Road. Avenue C up to B-31. Move Hill Road and B-31                                                                      | Old main, not touched                         |
| 2         | May to July         | Gate 1. All of Avenue A with PRV-2. Third Street. Second forge feed. Move the forge, B-12, and B-14                                         | Moves to the second feed on Avenue A          |
| 3         | July to August      | Avenue B. Second Street, Avenue B to C. Move B-9                                                                                            | Second feed. Old feed ready                   |
| 4         | August to October   | First Street, in the driest months for the solvent ground. Rest of Avenue C. First forge feed. Move B-5. Second Street, Avenue A to B, last | Second feed. First Street is no longer needed |
| 5         | October to November | Flow tests with each gate shut, with the insurer present. Close the old Gate 1 tap. Cut and cap old mains. Final paving                     | Two new feeds on separate sections            |

**How the forge keeps its water.** The second feed is built, tested, and run to drain for 7 days. Then Keoni’s crew opens it and shuts the old one. If anything goes wrong, they reverse the two valves. The 2-hour limit is the stop line: agree on a turn-back time with Keoni before the switch. Only one of the two may be open at a time, because the old system has no backflow preventer. The old feed stays connected for 30 days. A pipe tie inside B-3 joins the two feeds.

**The December shutdown does not help the forge,** because it holds temperature through it. We use those days only as spare time for other buildings.

**Gap to tell the insurer about.** From Stage 2 until First Street closes in Stage 4, B-3 has full fire flow with both gates on (52 psi against 45). With Gate 1 off it has 34 psi.

#### 5. Cost

| **Item**                                                              | **Cost**        |
|-----------------------------------------------------------------------|-----------------|
| New main, joint restraint, rock, and insulation (8,495 ft)            | \$1,816,548     |
| FKM gaskets, wrap, and handling of contaminated soil and water        | \$75,020        |
| Paving                                                                | \$308,279       |
| Valves (26), hydrants (32), and repair of V-05                        | \$439,300       |
| RPZ and meter buildings (2)                                           | \$356,000       |
| PRV stations (2), with drains, relief valves, check bypass, and alarm | \$273,524       |
| Building feeds, tie-ins, and the second forge feed                    | \$90,184        |
| Bypass piping, testing, and capping old mains                         | \$102,400       |
| **Subtotal**                                                          | **\$3,461,255** |
| Mobilization, bonds, and traffic control, 5 percent                   | \$173,063       |
| Contingency, 15 percent                                               | \$545,148       |
| **Total construction**                                                | **\$4,179,465** |
| Left from \$4.2 million                                               | \$20,535        |

Prices are from Corporate Estimating file CE-26-331. One item is ours: \$45,000 for the larger relief valves, check bypass, and alarm, which that file does not price. Get a quote before bidding. Carry Second Street, Avenue A to B, as a deductive alternate at \$220,948. It feeds only the B-7 frontage hydrants, which the insurer wants until B-7 comes down.

#### 6. What this rests on

- **Demand.** August 3, 2026 is the highest real day in a year of meter data, 305 gpm. We took off the January break, the April tests, the new leak (31 gpm), and B-7 (47 gpm). We added B-31 at 140 gpm.

- **Supply.** Both May 2026 hydrant tests, lowered to the Authority’s low tank levels of 631.0 and 751.5 ft. The whole plant flow is run down the test curve, which is slightly cautious.

- **B-12 rating.** We took 175 psi for the 2004 valves and sprinklers. Check the system drawings.

- **Solvent limits.** The ductile iron runs from one clean boring to the next, E 1085 to E 1660. Carry it further if the trench air reads over 5 ppm at either end.

- **PRV-2 ground** is interpolated at 530.2 ft. Survey it before setting the valve. The ground at both gate buildings also needs survey.

- **Unmarked utilities.** The base drawing does not show every drain, power, or telecom line. Dig test pits at each crossing first.

- **Hydraulic method.** Hazen-Williams with C of 130 for PVC and 120 for ductile iron, true inside diameters, and 10 percent added to new pipe length for fittings. One fire at a time. The workbook lists every pipe, node, and flow, with checks that flow balances and each loop closes.

- **Reviews.** The insurer needs about 15 working days. We have no review times from the Authority or the Health Department. January bids and an April start depend on them, so send the package out first.

- **Old-main model.** It matches the March B-12 pump test within about 6 psi and reads low, so true flows today may be somewhat better.

#### 7. What we need from you

| **Who**             | **What**                                                                                                                                                                                         | **By**                             |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| Gary Grant          | Release \$4.2 million. Tell the insurer about the Gate 4 limit. Decide whether to price a fire tank or booster for a later year                                                                  | Before bids go out in January 2027 |
| Melissa Nelson      | Confirm that engineering and permits have their own budget. Note the \$20,535 of room                                                                                                            | With the release                   |
| Layla Espinoza      | Accept the changes in section 3. Assign a New York P.E. to finish, seal, and submit the drawings                                                                                                 | First week back                    |
| Katherine Dominguez | Check the model. Approve 12x12 taps and the RPZs, then pass the DOH-347 forms to the Health Department. Say if you will allow a booster, and if valves can go in on both sides of the Gate 4 tap | Before bids go out                 |
| Lorraine Watson     | Review the drawings and calculations (about 15 working days). Accept Gate 1 off now and an impairment plan for Gate 4 off                                                                        | Before bids go out                 |
| Keoni Gordon        | Confirm the forge works on about 11 psi less. Agree on the switch day, the turn-back time, and the tie inside B-3                                                                                | Before Stage 1                     |
| Duane Fontenot      | Open V-17 fully, count the turns, and repeat CT-6. Find the leak. Keep V-31 shut. Send GIS numbers for new valves and hydrants                                                                   | V-17 and leak now                  |
| Benjamin Reed       | Soil and trench water disposal plan under the spill file. Confirm the relief valves may drain to the storm sewer                                                                                 | Before bids go out                 |

The calculations workbook and drawings C-101 to C-503 go with this report. Every result above can be traced there.

Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Reviewed by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ P.E. seal: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Utica\_Yard\_Mains\_Drawings.dxf

[Open the file](output/Utica_Yard_Mains_Drawings.dxf) · CAD drawing (DXF), 724 KB

```
Drawing with 1,803 objects on the layers 0, Defpoints, C-ROAD, C-ROAD-CNTR, C-BLDG, C-BLDG-FUTR, C-PROP, C-WATR-E, C-WATR-E-DI98, C-HYDR-E, C-SSWR-E, C-STRM-E, C-NGAS-E, C-ELEC-E, C-TOPO, C-BORE, C-NODE, C-ANNO, C-ANNO-TX, C-WATR-E-TX, C-HYDR-E-TX, C-SSWR-E-TX, C-STRM-E-TX, C-NGAS-E-TX, C-ELEC-E-TX, C-TOPO-TX, C-BORE-TX, C-NODE-TX, C-WATR-N-PIPE, C-WATR-N-PIPE-DI, C-WATR-N-LEAD, C-WATR-N-VALV, C-WATR-N-HYDR, C-WATR-N-PRVS, C-WATR-N-BFPR, C-WATR-N-DEMO, C-WATR-N-IMPC, C-WATR-N-TX100, C-WATR-N-TX20, C-WATR-N-TX10, C-WATR-N-DETL, C-WATR-N-DETF, C-WATR-N-DETG, C-WATR-N-DETT, C-WATR-N-DETX, C-WATR-N-DETP, C-WATR-N-SHET, C-WATR-N-SHTX, C-WATR-N-VPRT
Text in the drawing:
FIRST STREET
SECOND STREET
THIRD STREET
HILL ROAD
AVENUE A
AVENUE B
AVENUE C
DWYER AVENUE
WELSH BUSH ROAD
B-3
FORGE AND HEAT TREAT
B-5
MACHINING
B-7
PLATING (VACATING 3/2027)
B-9
ASSEMBLY
B-12
HIGH-BAY WAREHOUSE
B-14
ADMIN / CAFETERIA / MEDICAL
B-20
ENGINE TEST AND ENGINEERING
B-22
ENVIRONMENTAL LAB
B-31
ADDITIVE MFG (U.C.)
EX 8" CI 1938
EX 8" CI 1938
EX 6" CI 1938
EX 6" CI 1938
EX 8" CI 1952
EX 8" CI 1952
EX 8" CI 1938
EX 8" CI 1938
EX 8" CI 1938
EX 8" CI 1952
EX 8" DI 1998
EX 8" DI 1998
EX 8" DI 1998
V-03
V-04
V-05
V-06
V-07
V-08
V-09
V-10
V-11
V-12
V-13
V-14
V-15
V-16
V-17
V-18
V-19
V-20
V-31
HYD-01
HYD-03
HYD-05
HYD-06
HYD-07
HYD-08
HYD-11
HYD-12
HYD-13
HYD-14
HYD-15
HYD-16
HYD-17
HYD-19
HYD-22
HYD-24
HYD-26
EX 8" SAN
EX 15" SAN
EX 8" SAN
EX 8" SAN
EX 10" SAN
EX 24" RCP STORM
EX 4" GAS
EX 13.8 kV DUCT BANK
EX METER PIT, GATE 1. 8 x 10 INSIDE, 1938
RIM 448.0  FLOOR 439.5
SUMP PUMP TO GRADE. WET MOST OF THE YEAR
EX METER PIT, GATE 4, 1998
RIM 558.1  FLOOR 551.6
440
450
460
470
480
490
500
510
520
530
540
550
SB-1
SB-2
SB-3
SB-4
SB-5
SB-6
SB-7
SB-8
SB-9
SB-10
SB-11
SB-12
G-1  448.0
J-11  444.2
J-L3  441.0
J-12  438.6
J-L5  437.1
J-13  436.0
J-21  470.4
J-L7  468.3
J-22  466.1
J-L9  467.0
J-23  468.2
J-L31  452.5
J-31  504.1
J-L14  503.0
J-32  502.3
J-L12  504.0
J-33  506.2
J-41  544.6
J-L20  548.2
J-43  552.4
G-4  558.3
N
0
100
200
300
400
FEET
HALVORSEN PRUYN AEROSPACE, UTICA WORKS
EXISTING SITE BASE. Watkins Land Surveying, P.C., file 26-118, Aug 2026. Site grid, feet. NAVD 88. Utilities from records and test pits.
Existing mains run 6 ft off road centerline. Not all building drains, power, or telecom shown.
Existing water
Existing water, 1998 DI
Sanitary sewer
Storm sewer
Gas
Electric duct bank
Contour, 5 ft
W-1  12" PVC
W-2  8" PVC
W-3  8" DI, FKM GASKETS, POLY WRAP
8" PVC
W-4  8" PVC
W-5  8" PVC
W-6  8" PVC
W-7  8" PVC
W-8  8" PVC
W-9  8" PVC
W-10  8" PVC
W-11  8" PVC
W-12  8" PVC
W-12  10" PVC
W-13  10" PVC
W-14  12" PVC
W-18  8" PVC
W-15  12" PVC
EX 8" DI 1998, KEEP
EX 8" DI 1998, KEEP
W-16  10"
PRV-1, 8 IN, AVE C STA 1+40
SET 32 PSI (HEAD 605.4)
PRV-2, 6 IN, WITH CHECK BYPASS CV-1
SET 30 PSI (HEAD 594.0)
GATE 1: 10 IN RPZ AND METER IN
HEATED ENCLOSURE. SEE C-501
GATE 4: 10 IN RPZ AND METER
IN HEATED ENCLOSURE. SEE C-501
SECOND B-3 LEAD-IN, 8 IN
V-17 AND OLD MAIN EAST OF E 1740
CUT OUT. OPEN V-17 NOW
V-31 STAYS SHUT UNTIL
OLD MAIN IS CAPPED
IMPACTED SOIL,
E 1085 TO E 1660 (575 FT)
H01
H02
H03
H04
H05
H06
H07
H08
H09
H10
H11
H12
H13
H14
H15
H16
H17
H18
H19
H20
H21
H22
H23
H24
H25
H26
H27
H28
H29
H30
H31
H32
NV-01
NV-02
NV-03
NV-04
NV-05
NV-06
NV-07
NV-08
NV-09
NV-10
NV-11
NV-12
NV-13
NV-14
NV-15
NV-16
NV-17
NV-18
NV-19
NV-20
NV-21
NV-22
NV-23
NV-24
NV-25
NV-26
V-18
V-19
V-20
NH-01
NH-02
NH-03
NH-04
NH-05
NH-06
NH-07
NH-08
NH-09
NH-10
NH-11
NH-12
NH-13
NH-14
NH-15
NH-16
NH-17
NH-18
NH-19
NH-20
NH-21
NH-22
NH-23
NH-24
NH-25
NH-26
NH-27
NH-28
NH-29
NH-30
NH-31
NH-32
HYD-24
HYD-26
F-04
F-07
F-10
F-12
F-13
F-16
F-17
F-19
F-21
F-24
F-25
F-26
F-27
F-28
8 IN PVC
12 IN PVC
8 IN PVC
8 IN DI
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
10 IN PVC
10 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
8 IN PVC
10 IN PVC
12 IN PVC
8 IN PVC
12 IN PVC
12 IN PVC
10 IN PVC
EX 10 IN SAN
EX 8 IN CI
EX 10 IN SAN
EX 8 IN CI
EX 8 IN CI
EX 8 IN SAN
EX 8 IN SAN
EX 8 IN SAN
EX 4 IN GAS
EX 13.8 KV
EX 6 IN CI
EX 6 IN CI
EX 6 IN CI
EX 8 IN CI
EX 8 IN CI
EX 8 IN CI
EX 15 IN SAN
EX 15 IN SAN
EX 15 IN SAN
EX 8 IN DI, KEEP
EX 8 IN DI, KEEP
EX 8 IN DI, ABANDON
V-17, REMOVE
M
RPZ
M
RPZ
F-01  PROPERTY LINE
AUTHORITY 12x12 TAP
AND VALVE BY OTHERS
10 IN MAGNETIC METER, BY AUTHORITY
10 IN RPZ, HM-909
RELIEF TO RIPRAP APRON,
GRADED TO GUTTER, 500 GPM
HEATED ENCLOSURE, 30 x 14 FT
FLOOR 12 IN ABOVE GRADE (ABOUT 449.5)
12 IN PVC C900, RESTRAINED
F-03  12 IN 90
F-02  12 IN 90
OLD METER PIT. GUT, BREAK DOWN TOP 3 FT,
AND FILL AFTER OLD TAP IS SHUT
OLD 8 IN CI, LIVE UNTIL STAGE 5
F-31  PROPERTY LINE. AUTHORITY
12x12 TAP AND VALVE BY OTHERS
10 IN MAGNETIC METER, BY AUTHORITY
10 IN RPZ, HM-909
RELIEF PORTS TO RIPRAP APRON, 500 GPM,
GRADED NORTH AWAY FROM HILL ROAD
HEATED ENCLOSURE,
30 x 14 FT, FLOOR
ABOUT 558.5
12 IN PVC C900,
RESTRAINED
F-29  12 IN 90
F-30  12 IN 90
OLD METER PIT. DOUBLE CHECK OUT.
FILL AFTER CUTOVER
OLD 8 IN DI, LIVE UNTIL CUTOVER, THEN CUT AND CAP
0+00
552.4
547.1
0+50
547.1
541.8
1+00
541.6
536.3
1+50
536.0
530.9
2+00
530.5
525.4
2+50
525.1
519.9
3+00
519.6
514.4
3+50
514.9
509.8
4+00
510.7
505.4
4+50
506.2
501.9
GND
PIPE
STA
490
495
500
505
510
515
520
525
530
535
540
545
550
555
NV-21
NV-22
NH-10
NH-11
PLAN, STA 0+00 TO 4+50
PROFILE, STA 0+00 TO 4+50
HILL ROAD
12 IN PVC C900 DR18, E 1802
EX 8 IN SAN
EX 8 IN CI, ABANDON
TO THIRD ST
PRV-1 VAULT, STA 1+40
PRV-1, CENTERLINE 531.5
SET 32 PSI (HEAD 605.4)
8 IN VAULT DRAIN AND RELIEF LINE
TO STORM SEWER
2+06  24 IN RCP STORM, INV 517.3
4.1 FT CLEAR UNDER MAIN
12 IN PVC C900 DR18, 5 FT COVER
GROUND, AVE C CENTERLINE
EX 8 IN SANITARY, 14 FT WEST. 9 TO 10 FT DEEP, APPROXIMATE
TOP OF SHALE, FROM BORINGS
4+50
506.2
501.9
5+00
502.0
496.9
5+50
497.8
492.6
6+00
493.4
488.3
6+50
489.2
483.3
7+00
485.0
479.1
7+50
480.8
475.6
8+00
476.6
471.4
8+50
472.3
467.2
9+00
468.2
463.1
455
460
465
470
475
480
485
490
495
500
505
510
NH-09
TOP OF SHALE, FROM BORINGS
PLAN, STA 4+50 TO 9+00
PROFILE, STA 4+50 TO 9+00
10 IN PVC C900 DR18, E 1802
EX 8 IN SAN
EX 8 IN CI, ABANDON
EX 4 IN GAS
EX DUCT BANK
SECOND ST
THIRD ST
F-21  12x8 TEE, 12x10 REDUCER
4+68  15 IN VCP SANITARY, INV 496.7
MAIN OVER, 18 IN CLEAR MIN. CENTER A FULL
20 FT PIPE LENGTH ON THE SEWER
2 IN INSULATION BOARD, 4 FT WIDE,
STA 4+35 TO 4+95. COVER DOWN TO 4.0 FT
6+72  13.8 kV DUCT BANK, ENERGIZED
MAIN UNDER, 12 IN CLEAR MIN. HAND DIG
7+91  4 IN PE GAS, TOP 474.3
MAIN UNDER, 1.7 FT CLEAR
10 IN PVC C900 DR18
EX 8 IN SANITARY, 14 FT WEST, APPROXIMATE
GROUND
TO FIRST ST, SAME OFFSET
METER
10 IN RPZ
RIPRAP APRON, 500 GPM
RELIEF PORT 12 IN
ABOVE FLOOR. FLOOR
12 IN ABOVE GRADE
PIPE STANDS
12 IN DI RISERS, RESTRAINED,
HEAT TRACED IN SLAB
10 IN OS&Y GATES WITH
TAMPER SWITCHES
INSULATED, HEATED TO 40 F MIN, LOW TEMPERATURE ALARM
30 FT
FROM STREET
TO PLANT
PRESSURE GAUGES BOTH SIDES. TEST COCKS ON RPZ
BYPASS, 4 IN, SHUT AND LOCKED
R
HIGH ZONE
LOW ZONE
12 IN
12 IN
6 IN TO STORM
8 IN HM-90 PRV
STRAINER
6 IN RELIEF VALVE
GATE VALVES
16 FT INSIDE
8 FT INSIDE
CV-1
R
HIGH ZONE
LOW ZONE
8 IN
8 IN
6 IN TO STORM
6 IN HM-90 PRV
STRAINER
6 IN RELIEF VALVE
GATE VALVES
6 IN DOUBLE CHECK, LOW TO HIGH ONLY
16 FT INSIDE
8 FT INSIDE
36 x 42 IN HATCH, H-20, OVER THE VALVE. LADDER
GAUGE EACH SIDE. HIGH
PRESSURE ALARM TO
GUARD DESK
8 IN DRAIN BY GRAVITY
TO 24 IN STORM
SLEEVE
AND SEAL
5.9 FT AT PRV-1
425
450
475
500
525
550
575
600
625
650
675
700
725
750
775
HEAD, FT NAVD 88
DEERFIELD
GRAFFENBURG
PRV-1
GATE 1 RPZ
GATE 4 RPZ
HIGH ZONE, GATE 4 FEED
LOW ZONE, GATE 1 FEED, NORMAL DAY, 615 TO 617 FT
LOW ZONE ON PRV-1, 605 FT
B-3
B-5
B-12
B-20
B-22
LIMIT AT B-12 PUMP, 668 FT (175 PSI DISCHARGE AT CHURN)
PAVEMENT TO MATCH, CUT BACK 6 IN
NATIVE BACKFILL, NO STONE OVER 6 IN,
95 PERCENT
WARNING TAPE
SAND OR CRUSHER RUN TO
12 IN OVER PIPE
TRACER WIRE ON PVC
PVC C900 DR18, 8, 10, OR 12 IN
5 FT 0 IN
PIPE + 24 IN
PAVEMENT TO MATCH, CUT BACK 6 IN
CLEAN IMPORTED FILL, 95 PERCENT
WARNING TAPE
SAND OR CRUSHER RUN TO
12 IN OVER PIPE
8 IN DUCTILE IRON PC350, CEMENT LINED,
FKM GASKETS ON EVERY JOINT AND FITTING,
V-BIO POLYETHYLENE WRAP
GROUNDWATER, AUGUST (3.5 TO 4 FT)
5 FT 0 IN
PIPE + 24 IN
18 IN MIN
ONE 20 FT PIPE LENGTH CENTERED ON SEWER
15 IN VCP, INV 496.7. SUPPORT DURING WORK
2 IN CLOSED CELL BOARD, 4 FT WIDE
10 IN PVC
4.0 FT MIN
TEE, RESTRAINED
6 IN GATE VALVE
5 1/4 IN DRY BARREL
6 IN LEAD
DRAIN STONE. IN IMPACTED
SOIL: PLUG DRAIN, FKM
GASKETS, DI LEAD
B-3 FORGE
NV-04
NV-05
NV-25
NV-26
FIRST STREET
AVENUE A
FIRST LEAD-IN, STAGE 4
SECOND LEAD-IN, STAGE 2
TIE INSIDE BUILDING, BY PLANT
BENTONITE CLAY PLUG, 2 FT, KEYED 6 IN
PVC SIDE, CLEAN
DUCTILE IRON SIDE
```

## Utica\_Yard\_Mains\_Drawings.pdf

[Open the file](output/Utica_Yard_Mains_Drawings.pdf) · PDF, 4.6 MB

7 drawn or scanned pages (4,713 KB).
