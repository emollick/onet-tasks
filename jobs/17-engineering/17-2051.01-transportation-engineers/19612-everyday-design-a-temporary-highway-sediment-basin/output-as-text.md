# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SB-3\_design\_computations.xlsx

[Open the file](output/SB-3_design_computations.xlsx) · Excel workbook, 55 KB

**Sheet: Summary**

| Summary and compliance check |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| Every TWS-07 limit against the SB-3 design. Values are linked to the topic tabs. Blue on yellow cells are inputs, black cells are formulas. |   |   |   |   |
| Requirement | Required | Provided | Result | Source |
| Storage and geometry |   |   |   |   |
| Sediment zone volume (cf) | 8880 | 10404.2 | OK | TWS-07 section 2, tab Areas, Stage-storage |
| Dewatering zone volume (cf) | 24642 | 25844.1 | OK | TWS-07 section 2 |
| Sediment zone depth (ft) | 1 | 2.5 | OK | 1.0 ft minimum |
| Dewatering zone depth (ft) | 5 | 3.5 | OK | 5.0 ft maximum |
| Length to width at riser crest | 2 | 2.5574 | OK | TWS-07 section 3 |
| Side slopes, H to V | 3 | 3 | OK | TWS-07 section 3 |
| Floor width (ft) | 20 | 25 | OK | Hollis note |
| Top width (ft) | 10 | 10 | OK | TWS-07 section 3, Hollis note |
| Floor over groundwater (ft) | 1 | 2.2 | OK | TWS-07 section 3, B-014-0-24 |
| Fill height at outside toe (ft) | 10 | 6.01 | OK | 10 ft maximum |
| Dewatering |   |   |   |   |
| Drawdown (hr) | 48 to 72 | 62.6397 | OK | TWS-07 section 5, tab Skimmer |
| Skimmer arm (ft) | 4.9 | 12 | OK | 1.4 x dewatering depth |
| Principal spillway |   |   |   |   |
| 10-yr water surface (ft) | 878 | 877.774 | OK | At or under the emergency crest |
| Barrel capacity (cfs) | 26.541 | 46.1083 | OK | Tab Principal spillway |
| Emergency crest over riser crest (ft) | 1 | 1 | OK | TWS-07 section 6 |
| Riser over barrel diameter | 1.25 | 1.6 | OK | TWS-07 section 6 |
| Barrel slope (ft/ft) | 0.01 | 0.0167 | OK | TWS-07 section 6 |
| Cover over barrel (ft) | 2 | 7.1167 | OK | Under top of bank |
| Flotation factor of safety | 1.25 | 1.6475 | OK | Tab Flotation |
| Anti-seep collars | 1.6875 | 2 | OK | Tab Collars |
| Emergency spillway |   |   |   |   |
| Bottom width (ft) | 8 | 20 | OK | TWS-07 section 7 |
| Level section (ft) | 15 | 30 | OK | TWS-07 section 7 |
| Crest in cut, ground over crest after topsoil (ft) | 0 | 0.24 | OK | Not on fill |
| Freeboard at 25-yr (ft) | 1 | 1.2611 | OK | TWS-07 section 7 |
| Exit channel shear, Type 1 blanket (lb/sf) | 1.75 | 0.6031 | OK | Tab Exit channel |
| TD flowline over 25-yr water (ft) | 0 | 2.6611 | OK | No backwater in the diversions |
| Outlet and earthwork |   |   |   |   |
| Apron rock D50 (in) | 3.6885 | 6 | OK | Tab Outlet apron |
| Cut for fill after shrink (cy) | 1727.93 | 1924.2 | OK | Makes its own dirt, tab Earthwork |
| 30 in pipe on hand (ft) | 100 | 120 | OK | Groveport count |
| Anti-seep collars on hand | 2 | 3 | OK | Groveport count |
| Control elevations |   |   |   |   |
| Floor |   | 871 |   |   |
| Cleanout mark |   | 872.4 |   |   |
| Top of sediment zone, skimmer at rest |   | 873.5 |   |   |
| Riser crest |   | 877 |   |   |
| 10-yr water surface |   | 877.774 |   |   |
| Emergency spillway crest |   | 878 |   |   |
| 25-yr water surface, riser blocked |   | 878.739 |   |   |
| Top of bank |   | 880 |   |   |
| Designed | T. Huang | 11/23/2026 |   |   |
| Checked |   |   |   |   |

**Sheet: Inputs**

| Design inputs |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| Site limits from the project files and the layout chosen for SB-3. Change a value here and every tab follows. The drawing does not follow, so it has to be redrawn. Earthwork sections (tab Earthwork) were measured for this layout. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| Elevations and layout chosen |   |   |   |   |
| Basin floor | F | 871 | ft | Design choice |
| Sediment zone depth | ds | 2.5 | ft | Design choice, TWS-07 section 2, 1.0 ft minimum |
| Dewatering zone depth | dd | 3.5 | ft | Design choice, TWS-07 section 2, 5.0 ft maximum |
| Top of sediment zone |   | 873.5 | ft | F + ds |
| Riser crest | R | 877 | ft | F + ds + dd |
| Emergency spillway crest | E | 878 | ft | Design choice, at least 1.0 ft over riser crest (TWS-07 section 6) |
| Top of bank | T | 880 | ft | Design choice, constant all around |
| Floor length | Lf | 120 | ft | Design choice, east to west |
| Floor width | Wf | 25 | ft | Design choice. Hollis note 11/16/2026 asks for 20 ft or more |
| Side slopes, horizontal to vertical | Z | 3 |   | TWS-07 section 3, 3:1 or flatter |
| Top width |   | 10 | ft | TWS-07 section 3 and Hollis note |
| Riser, barrel and collars |   |   |   |   |
| Riser diameter | Dr | 48 | in | Yard RSR-48, 1 on hand, 10 ft long, 30 in stub |
| Barrel diameter | d | 30 | in | Yard CMP-130, 120 ft on hand |
| Barrel invert at riser |   | 871 | ft | Design choice, at floor |
| Barrel outlet invert |   | 869.4 | ft | Design choice, meets creek bank 0.9 ft over the flowline |
| Barrel length, riser wall to outlet | L | 96 | ft | E 1,926,235 to E 1,926,331 along N 682,285 |
| Barrel slope | S | 0.0167 | ft/ft | Fall over length |
| Collar projection | V | 2 | ft | Yard ASC-30, 6.5 ft plate |
| Emergency spillway |   |   |   |   |
| Bottom width | L | 20 | ft | Design choice, TWS-07 section 7, 8 ft minimum |
| Level section length |   | 30 | ft | Design choice, 15 ft minimum |
| Length from end of level section to setback line |   | 137.14 | ft | Measured on drawing, arc 43.67 ft plus tangent 93.47 ft |
| Exit channel grade at setback line |   | 874.7 | ft | Meets existing ground, survey 10/27/2026 |
| Site limits |   |   |   |   |
| Groundwater in B-014-0-24 |   | 868.8 | ft | 8.6 ft deep after 24 hours, 10/2024. First noted at El 868.2 while drilling. The higher reading is used. |
| 10-yr water surface in creek at outlet |   | 870.9 | ft | SB3\_drainage\_data, Outlet channel, contract hydraulics |
| 25-yr water surface in creek at outlet |   | 871.6 | ft | Same |
| Creek flowline at outlet |   | 868.5 | ft | Survey 10/27/2026, between points 3177 and 3183 |
| TD flowline at basin inflow |   | 881.4 | ft | SB3\_drainage\_data, TD table |
| Lowest existing ground at outside toe |   | 873.99 | ft | Survey surface along the toe |
| Lowest existing ground in spillway level section |   | 879.14 | ft | Survey surface, 20 ft wide by 30 ft long |
| Topsoil depth |   | 0.9 | ft | B-014-0-24, El 877.4 to 876.5 |
| Shrink, cut to fill |   | 0.15 |   | Hollis note 11/16/2026 |
| Gravity | g | 32.2 | ft/s2 |   |

**Sheet: Areas**

| Drainage areas and required storage |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |   |   |
| TWS-07 section 2. Offsite A-1 and the existing road A-2 reach the basin and are not diverted, so they count in the dewatering volume. |   |   |   |   |   |   |
| Area | Cover | Area (ac) | Disturbed | C | C x A | Source |
| A-1 | Offsite field, crop stubble | 3.78 | No | 0.3 | 1.134 | Through ex. 18 in culvert until Phase 3 |
| A-2 | Ex. SR 256, pavement and grass composite | 1.03 | No | 0.65 | 0.6695 | Under traffic in Phase 2 |
| A-3 | Phase 2 grading, bare soil | 7.58 | Yes | 0.6 | 4.548 | Net of A-4 |
| A-4 | Staging pad, compacted aggregate | 0.63 | Yes | 0.75 | 0.4725 | Counted as disturbed, K. Salazar note |
| A-5 | SB-3 site, bare soil | 0.67 | Yes | 0.6 | 0.402 | Kept, see check below |
| Total |   | 13.69 |   |   | 7.226 | Areas: SB3\_drainage\_data. C: TWS-07 Table 4 |
| Disturbed |   | 8.88 |   |   |   |   |
| Required storage, cf |   |   |   |   |   |   |
|   | Sediment zone required | 8880 |   |   |   | 1,000 cf per disturbed acre |
|   | Dewatering zone required | 24642 |   |   |   | 1,800 cf per acre of total contributing area |
| Check of A-5 and the polygon areas |   |   |   |   |   |   |
|   | Area draining to SB-3 from its own site, this layout (ac) | 0.75 |   |   |   | Traced by flow path on the graded surface and Kyle's contours. 0.54 ac is the site and 0.21 ac is field west of Easement T-7. |
|   | Change from A-5 (ac) | 0.08 |   |   |   | Less than 0.10 ac, so A-5 stays at 0.67 ac as Kyle's table allows |
|   | Dewatering zone with the traced area (cf) | 24786 |   |   |   | For information. Still under the volume provided |
|   | A-3 plus A-4 from polygons in base DXF (ac) | 8.212 |   |   |   | Shoelace area of the DA-BNDY polygon. Table gives 7.58 + 0.63 = 8.21 |

**Sheet: Tc**

| Time of concentration |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |   |   |   |
| TWS-07 section 4. Longest path from A-1 through the ex. culvert and TD-3A. |   |   |   |   |   |   |   |
| Seg. | Description | Length (ft) | Slope (ft/ft) | k or C | Velocity (ft/s) | Time (min) | Equation and source |
| 1 | Sheet flow, crop stubble | 100 | 0.024 | 0.3 |   | 10.7554 | t = 1.8 (1.1 - C) L^0.5 / S^(1/3), S in percent |
| 2 | Shallow concentrated, crop stubble | 60 | 0.028 | 9 | 1.506 | 0.664 | V = k S^0.5, t = L / (60 V) |
| 3 | Ex. north roadside ditch | 356 | 0.0086 |   | 2.4 | 2.4722 | V from K. Salazar ditch and pipe calcs, t = L / (60 V) |
| 4 | Ex. 18 in RCP cross culvert | 52 | 0.012 |   | 4.6 | 0.1884 | V from K. Salazar ditch and pipe calcs, t = L / (60 V) |
| 5 | Shallow concentrated, bare graded soil | 338 | 0.024 | 10 | 1.5492 | 3.6363 | V = k S^0.5, t = L / (60 V) |
| 6 | TD-3A to basin inflow | 613 | 0.0103 |   | 3.5 | 2.919 | V from K. Salazar ditch and pipe calcs, t = L / (60 V) |
|   | Total |   |   |   |   | 20.6354 | Lengths and slopes: SB3\_drainage\_data, Flow path |
|   | Tc used |   |   |   |   | 20.6354 | 10 min minimum |
| Second path, A-3 only, for the sensitivity check on tab Flows |   |   |   |   |   |   |   |
| a | Sheet flow, bare graded soil | 100 | 0.024 | 0.6 |   | 6.7221 | Same equations |
| b | Shallow concentrated, west end of A-3 | 242 | 0.024 | 10 | 1.5492 | 2.6035 | V = k S^0.5, t = L / (60 V) |
| c | TD-3A, full length | 1028 | 0.0103 |   | 3.5 | 4.8952 | V from K. Salazar ditch and pipe calcs, t = L / (60 V) |
|   | Total |   |   |   |   | 14.2209 | A-3 is 342 ft deep at its west end |

**Sheet: Flows**

| Design flows |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| Rational method, Q = Cf C i A, TWS-07 section 4. No credit for storage in the basin. |   |   |   |   |
| Duration (min) | 2-yr | 10-yr | 25-yr | 100-yr (in/hr) |
| 5 | 4.6 | 6.35 | 7.45 | 9.1 |
| 10 | 3.62 | 5.05 | 5.92 | 7.2 |
| 15 | 3.02 | 4.28 | 5.02 | 6.1 |
| 20 | 2.6 | 3.72 | 4.37 | 5.32 |
| 30 | 2.02 | 2.98 | 3.51 | 4.3 |
| 60 | 1.25 | 1.87 | 2.24 | 2.8 |
| Contract drainage report, Table 3-1, from SB3\_drainage\_data, IDF tab. Interpolated on a straight line between durations. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| Time of concentration | Tc | 20.6354 | min | Tab Tc |
| Sum of C x A | CA | 7.226 | ac | Tab Areas |
| 10-yr intensity | i10 | 3.673 | in/hr | Interpolated |
| 25-yr intensity | i25 | 4.3154 | in/hr | Interpolated |
| Cf, 10-yr and 25-yr | Cf25 | 1.1 |   | Cf is 1.0 for 10-yr, 1.1 for 25-yr |
| 10-yr peak | Q10 | 26.541 | cfs | Cf C i A |
| 25-yr peak | Q25 | 34.3011 | cfs | Cf C i A |
| Sensitivity, A-1 left out with the shorter time of concentration |   |   |   |   |
| C x A without A-1 |   | 6.092 | ac | A-1 is the farthest and has the lowest C |
| Time of concentration |   | 14.2209 | min | Tab Tc, second path |
| 10-yr peak |   | 26.8047 | cfs | About 1 percent over Q10. Standard method governs and the spillways have room for it |
| 25-yr peak |   | 34.5798 | cfs | About 1 percent over Q25. Head on the emergency crest rises under 0.01 ft |

**Sheet: Stage-storage**

| Stage-storage |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |   |   |   |   |
| TWS-07 section 2. Area at each contour is length x width of the graded prism. Volume is by the conic formula, V = h/3 (A1 + A2 + (A1 A2)^0.5). No volume over the riser crest is counted. |   |   |   |   |   |   |   |   |
| Elevation | Length (ft) | Width (ft) | Area (sf) | Step volume (cf) | Total from floor (cf) | Over top of sediment zone (cf) | Area from CAD contour (sf) | CAD less computed |
| 871 | 120 | 25 | 3000 | 0 | 0 |   | 3000 | 0 |
| 871.5 | 123 | 28 | 3444 | 1609.72 | 1609.72 |   |   |   |
| 872 | 126 | 31 | 3906 | 1836.29 | 3446.01 |   | 3917 | 0.0028 |
| 872.5 | 129 | 34 | 4386 | 2071.84 | 5517.85 |   |   |   |
| 873 | 132 | 37 | 4884 | 2316.38 | 7834.24 |   | 4905 | 0.0043 |
| 873.5 | 135 | 40 | 5400 | 2569.92 | 10404.2 | 0 |   |   |
| 874 | 138 | 43 | 5934 | 2832.45 | 13236.6 | 2832.45 | 5966 | 0.0054 |
| 874.5 | 141 | 46 | 6486 | 3103.98 | 16340.6 | 5936.43 |   |   |
| 875 | 144 | 49 | 7056 | 3384.5 | 19725.1 | 9320.93 | 7100 | 0.0062 |
| 875.5 | 147 | 52 | 7644 | 3674.02 | 23399.1 | 12994.9 |   |   |
| 876 | 150 | 55 | 8250 | 3972.54 | 27371.6 | 16967.5 | 8310 | 0.0073 |
| 876.5 | 153 | 58 | 8874 | 4280.05 | 31651.7 | 21247.5 |   |   |
| 877 | 156 | 61 | 9516 | 4596.57 | 36248.3 | 25844.1 | 9594 | 0.0082 |
| CAD contour areas run slightly larger because the inflow chute is cut into the northwest corner. The smaller computed areas are used. |   |   |   |   |   |   |   |   |
| Zone volumes, cf |   |   |   |   |   |   |   |   |
| Sediment zone provided |   |   | 10404.2 | Floor to top of sediment zone |   |   |   |   |
| Dewatering zone provided |   |   | 25844.1 | Top of sediment zone to riser crest |   |   |   |   |
| Length to width at riser crest |   |   | 2.5574 | 2.0 minimum, inflow at the west end and riser at the east end |   |   |   |   |
| Cleanout elevation, half of sediment zone volume |   |   |   |   |   |   |   |   |
| Half of sediment zone volume, cf |   |   | 5202.08 | TWS-07 section 9 |   |   |   |   |
| Depth, trial 1 (ft) |   |   | 1.25 | Start at half depth |   |   |   |   |
| Depth, trial 2 (ft) |   |   | 1.4307 | Newton step, y - (V(y) - Vhalf) / A(y) |   |   |   |   |
| Depth, trial 3 (ft) |   |   | 1.4271 | Newton step, y - (V(y) - Vhalf) / A(y) |   |   |   |   |
| Depth, trial 4 (ft) |   |   | 1.4271 | Newton step, y - (V(y) - Vhalf) / A(y) |   |   |   |   |
| Depth, trial 5 (ft) |   |   | 1.4271 | Newton step, y - (V(y) - Vhalf) / A(y) |   |   |   |   |
| Cleanout elevation, rounded down to 0.1 ft |   |   | 872.4 | Mark on the stake |   |   |   |   |

**Sheet: Skimmer**

| Dewatering skimmer |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| TWS-07 section 5. Q = C A (2 g h)^0.5. The skimmer drains the full dewatering zone in 48 to 72 hours. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| Volume to drain | V | 25844.1 | cf | Tab Stage-storage, full zone provided |
| Orifice coefficient | C | 0.6 |   | TWS-07 section 5 |
| Head on orifice, SK-40 | h | 0.333 | ft | Yard stock, Skimmers tab |
| Largest orifice flow for 72 hours |   | 8614.7 | cf/day | V / 3 days, slowest allowed |
| Flow for 48 hours |   | 12922.1 | cf/day | V / 2 days, fastest allowed |
| Orifice diameter for 60 hours |   | 2.8098 | in | Solve Q = V / 2.5 days for A |
| Orifice diameter drilled | do | 2.75 | in | Nearest 1/4 in |
| Flow | Q | 9902 | cf/day | C A (2 g h)^0.5 |
| Drawdown time | td | 62.6397 | hr | V / Q, 48 to 72 hours |
| Arm length on hand |   | 12 | ft | SK-40, Skimmers tab |
| Arm length needed |   | 4.9 | ft | 1.4 x dewatering depth |
| Other skimmers in the yard |   |   |   |   |
| SK-20, 2 in, fixed plate, drawdown |   | 167.186 | hr | Too slow. Plate cannot be drilled. |
| SK-40 wide open, drawdown |   | 29.6066 | hr | Too fast, so the plate is drilled. |
| SK-25 is out of service (float cracked). SK-60 would also work with a smaller plate. SK-40 is the closer size and two are on hand. |   |   |   |   |

**Sheet: Principal spillway**

| Principal spillway |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| TWS-07 section 6. The riser and barrel carry the 10-yr peak with the water surface at or below the emergency crest. The lowest of weir, orifice and pipe flow governs. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| Riser diameter | Dr | 4 | ft | Inputs |
| Barrel diameter | D | 2.5 | ft | Inputs |
| Riser over barrel diameter |   | 1.6 |   | 1.25 minimum |
| Barrel area | A | 4.9087 | sf |   |
| Riser area | Ar | 12.5664 | sf |   |
| Manning n, CMP | n | 0.024 |   | TWS-07 section 6 |
| Friction factor | Kp | 0.0314 | 1/ft | 5087 n^2 / d^(4/3), d in inches |
| Entrance and bend losses | Ke+Kb | 1 |   | TWS-07 section 6 |
| 0.6 D over outlet invert |   | 870.9 | ft |   |
| Tailwater for H |   | 870.9 | ft | Higher of 10-yr creek level and 0.6 D over invert |
| 10-yr water surface |   |   |   |   |
| Head for weir flow | hw | 0.7743 | ft | Q = 3.1 (pi Dr) h^1.5 |
| Head for orifice flow | ho | 0.1924 | ft | Q = 0.60 Ar (2 g h)^0.5 |
| Head for pipe flow, over tailwater | Hp | 2.2777 | ft | Q = A \[2 g H / (1 + Ke + Kb + Kp L)\]^0.5 |
| 10-yr water surface |   | 877.774 | ft | Highest of the three controls. The weir governs. |
| Barrel capacity at that level |   | 46.1083 | cfs |   |
| 24 in barrel at the emergency crest, for comparison |   | 27.2816 | cfs | A 36 in riser with 24 in barrel would pass Q10 with only about 3 percent to spare. The 48 in riser and 30 in barrel are used, also from the yard. |
| Other limits |   |   |   |   |
| Cover over barrel under top of bank |   | 7.1167 | ft | At bank centerline, 37 ft from riser wall, 2 ft minimum |
| Barrel slope |   | 0.0167 | ft/ft | 0.01 minimum |
| Water surface (ft) | Weir (cfs) | Orifice (cfs) | Pipe (cfs) | Governing flow (cfs) |
| 877 | 0 | 0 | 43.434 | 0 |
| 877.25 | 4.8695 | 30.2534 | 44.3151 | 4.8695 |
| 877.5 | 13.7729 | 42.7848 | 45.1791 | 13.7729 |
| 877.75 | 25.3025 | 52.4004 | 46.0268 | 25.3025 |
| 878 | 38.9557 | 60.5068 | 46.8591 | 38.9557 |
| 878.25 | 54.4423 | 67.6486 | 47.677 | 47.677 |
| 878.5 | 71.5663 | 74.1054 | 48.481 | 48.481 |

**Sheet: Flotation**

| Riser flotation |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| TWS-07 section 6. Riser empty, water at the emergency crest. Soil is ignored. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| Riser height, base top to crest | Y | 6 | ft |   |
| Buoyancy of riser | B | 4704.85 | lb | Ar Y 62.4. The riser is open at the crest, so water over the crest adds no uplift |
| Riser weight |   | 360 | lb | 60 lb/ft, yard stock remark |
| Base width | b | 7.5 | ft | Design choice, square |
| Base thickness | t | 1.5 | ft | Design choice |
| Base volume |   | 84.375 | cf |   |
| Buoyant weight of base |   | 7391.25 | lb | 87.6 lb/cf |
| Factor of safety | FS | 1.6475 |   | 1.25 minimum |
| FS counting uplift to the emergency crest |   | 1.4121 |   | For information, in case the rack clogs and holds air |
| Bottom of base |   | 869.5 | ft | Over groundwater in the boring, El 868.8 |
| Concrete |   | 3.125 | cy |   |

**Sheet: Collars**

| Anti-seep collars |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| TWS-07 section 6. Seepage length is increased by 15 percent. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| Riser crest to barrel invert at riser | Y | 6 | ft |   |
| Interior slope | Z | 3 |   |   |
| Barrel slope | S | 0.0167 | ft/ft |   |
| Seepage length | Ls | 45 | ft | Y (Z + 4) \[1 + S / (0.25 - S)\] |
| Collars computed | N | 1.6875 |   | 0.15 Ls / (2 V) |
| Collars used |   | 2 |   | Round up. 3 on hand. |
| Start of fill over barrel |   | 247 | ft | Easting less 1,926,000, where the inside slope covers the pipe crown |
| Outside toe over barrel |   | 294 | ft | Easting less 1,926,000 |
| Collar 1 |   | 262.667 | ft | Third point. Set at 262.5 |
| Collar 2 |   | 278.333 | ft | Third point. Set at 278.5, clear of the key trench (268 to 276) |

**Sheet: Emergency spillway**

| Emergency spillway crest |   |   |   |   |
|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |
| TWS-07 section 7. The spillway carries the 25-yr peak alone, riser blocked. Q = 2.7 L h^1.5. |   |   |   |   |
| Item | Symbol | Value | Unit | Equation and source |
| 25-yr peak | Q25 | 34.3011 | cfs | Tab Flows |
| Head on crest | h | 0.7389 | ft | h = (Q / (2.7 L))^(2/3) |
| 25-yr water surface |   | 878.739 | ft |   |
| Freeboard to top of bank |   | 1.2611 | ft | 1.0 ft minimum |
| Crest over riser crest |   | 1 | ft | 1.0 ft minimum |
| TD flowline over 25-yr water surface |   | 2.6611 | ft | No backwater in TD-3A or TD-3B |
| Cut at level section, after topsoil |   | 0.24 | ft | Lowest ground less topsoil less crest. Positive means the crest is in natural clay, not fill |

**Sheet: Exit channel**

| Exit channel lining |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FAI-256-3.85, PID 118642, SB-3, drawing TW-SB3-01 |   |   |   |   |   |   |
| TWS-07 section 7. Shear at normal depth, tau = 62.4 y S. Bottom width and 3:1 sides as the crest. No credit for grass. |   |   |   |   |   |   |
| Item | Bare clay | Type 1 blanket | Type 2 mat | Type D RCP | Type C RCP | Equation and source |
| Manning n | 0.025 | 0.03 | 0.03 | 0.05 | 0.06 | TWS-07 Table 7 |
| Permissible shear (lb/sf) | 0.1 | 1.75 | 3 | 2 | 4 | TWS-07 Table 7 |
| Channel slope (ft/ft) | 0.0241 | 0.0241 | 0.0241 | 0.0241 | 0.0241 | Fall from crest to setback line |
| Depth, trial 1 (ft) | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | Start value |
| Depth, trial 2 (ft) | 0.3601 | 0.4017 | 0.4017 | 0.5458 | 0.6089 | Manning, y x (Q25 / Q(y))^0.6 |
| Depth, trial 3 (ft) | 0.3605 | 0.4017 | 0.4017 | 0.5434 | 0.605 | Manning, y x (Q25 / Q(y))^0.6 |
| Depth, trial 4 (ft) | 0.3605 | 0.4017 | 0.4017 | 0.5434 | 0.6051 | Manning, y x (Q25 / Q(y))^0.6 |
| Depth, trial 5 (ft) | 0.3605 | 0.4017 | 0.4017 | 0.5434 | 0.6051 | Manning, y x (Q25 / Q(y))^0.6 |
| Depth, trial 6 (ft) | 0.3605 | 0.4017 | 0.4017 | 0.5434 | 0.6051 | Manning, y x (Q25 / Q(y))^0.6 |
| Depth, trial 7 (ft) | 0.3605 | 0.4017 | 0.4017 | 0.5434 | 0.6051 | Manning, y x (Q25 / Q(y))^0.6 |
| Shear (lb/sf) | 0.5413 | 0.6031 | 0.6031 | 0.816 | 0.9086 | 62.4 y S |
| Velocity (ft/s) | 4.5135 | 4.027 | 4.027 | 2.9181 | 2.5985 | Q25 / A |
| Result | No good | OK | OK | OK | OK | Shear against permissible |
| Type 1 blanket is used. It has room to spare and 42 rolls are in the yard. |   |   |   |   |   |   |

… (4 more sheets in the original file: Outlet apron, Earthwork, Quantities, Assumptions)

## TW-SB3-01.dxf

[Open the file](output/TW-SB3-01.dxf) · CAD drawing (DXF), 926 KB

```
Drawing with 2,202 objects on the layers 0, Defpoints, EX-CONT-MAJ, EX-CONT-MIN, EX-ROAD, EX-STREAM, EX-TOB, EX-TREE, EX-GAS, GAS-CLEAR, EX-CULV, PR-CL, PR-LIMITS, ESMT-TEMP, SETBACK-25, DA-BNDY, DA-TEXT, PR-TDITCH, PR-HAUL, GEO-BORING, SV-PTS, TEXT, BORDER, TITLE-TEXT, SB3-CONT-MAJ, SB3-CONT-MIN, SB3-TOB, SB3-LIMIT, SB3-PIPE, SB3-STRUCT, SB3-ROCK, SB3-BLANKET, SB3-BAFFLE, SB3-SILT, SB3-TEXT, SB3-SPOT, SB3-DIM, SB3-TABLE, SB3-EXGR, SB3-FG, SB3-WATER, SB3-HID, SB3-FILL, SB3-CONC, SB3-MASK, SB3-VPORT, SB3-CL, SB3-FLOW
Text in the drawing:
868
869
870
870
871
871
872
872
873
873
874
874
875
875
875
875
876
876
877
877
878
878
879
879
880
880
880
881
881
881
882
882
883
883
884
884
885
885
885
886
886
887
887
888
888
889
889
890
890
890
891
891
892
892
893
893
894
894
895
895
895
896
896
897
897
898
898
899
899
900
900
901
902
903
904
905
906
210+00
211+00
212+00
213+00
214+00
215+00
216+00
217+00
218+00
219+00
220+00
221+00
222+00
223+00
224+00
A-1  OFFSITE FIELD  3.78 AC
A-2  EX. SR 256  1.03 AC
A-3  PHASE 2 GRADING  7.58 AC
A-4  STAGING PAD  0.63 AC
A-5  SB-3 SITE  0.67 AC
SR 256 RELOCATED (CONST. CL)
PHASE 2 LIMITS OF DISTURBANCE
PHASE 2 LIMITS OF DISTURBANCE
TD-3A  (SEE TD TABLE)
TD-3B
SB-3 INFLOW, TD FL EL 881.4
EX. 8" HP GAS  (NO CUT OR FILL WITHIN 15 FT)
TEMPORARY EASEMENT T-7 (SB-3)
UNNAMED TRIB. TO SYCAMORE CREEK
FLOW
25 FT GRADING SETBACK FROM TOP OF BANK
(BARREL AND OUTLET APRON MAY CROSS)
EX. 18" RCP CROSS CULVERT
B-014-0-24
HAUL ROAD ACCESS
TO SB-4 (BY OTHERS)
CROP STUBBLE
CROP STUBBLE
N 682,200  E 1,925,200
N 682,600  E 1,925,200
N 683,000  E 1,925,200
N 682,200  E 1,925,600
N 682,600  E 1,925,600
N 683,000  E 1,925,600
N 682,200  E 1,926,000
N 682,600  E 1,926,000
N 683,000  E 1,926,000
N 682,200  E 1,926,400
N 682,600  E 1,926,400
N 683,000  E 1,926,400
N
CONTROL: CP-31  N 682,396.42  E 1,925,027.18  EL 893.96
872
872
872
873
873
873
874
874
874
875
875
875
876
876
876
877
877
877
878
878
878
879
879
879
879
878
878
877
877
876
876
875
881
880.0
880.0
880.0
880.0
880.0
880.0
871.0
871.0
878.0
878.0
877.0
876.1
874.7
881.4
878.0
869.4 INV
A
A
B
B
C
C
CONSTRUCTION ACCESS
FROM HAUL ROAD, 12 FT
ROCK FORD AT TD-3A,
DETAIL 7, SHEET 2
SLOPE TO EX. GROUND 3:1
TOP OF BANK EL 880.0,
10 FT WIDE, ALL AROUND
LIMIT OF GRADING
INFLOW CHUTE, 6 FT BOTTOM, TYPE C RCP, 24 IN,
ON TYPE B GEOTEXTILE. DETAIL 3, SHEET 2
EMERGENCY SPILLWAY, 20 FT BOTTOM, LEVEL
SECTION 30 FT LONG AT EL 878.0, IN CUT
EXIT CHANNEL, 20 FT BOTTOM, 2.41%,
TYPE 1 BLANKET
END OF GRADING AND BLANKET.
SPILLWAY WATER RUNS OVER
EX. GRASS TO CREEK.
BAFFLE ROWS (2)
DETAIL 4, SHEET 2
4 IN SKIMMER AND STAND
DETAIL 1, SHEET 2
48 IN CMP RISER, CREST EL 877.0,
BASE 7.5 X 7.5 X 1.5 FT
30 IN CMP BARREL,
96 FT AT 1.67%,
2 ANTI-SEEP COLLARS
TYPE D RCP APRON,
WRAP TO FLOWLINE.
DETAIL 5, SHEET 2
SILT FENCE
EDGE OF 15 FT GAS CLEAR ZONE.
NO CUT OR FILL SOUTH OF LINE.
CLEANOUT STAKE, MARK AT EL 872.4
EX. 8 IN HP GAS
25 FT GRADING SETBACK
EASEMENT T-7
FLOW
UNNAMED TRIB.
FLOOR EL 871.0
25 FT X 120 FT
874
875
876
877
878
879
880
881
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
25 FT SETBACK
TOP OF BANK
EASEMENT T-7
25-YR POOL EL 878.7 (PRINCIPAL SPILLWAY BLOCKED)
10-YR POOL EL 877.8
RISER CREST EL 877.0
DEWATERING ZONE, 3.5 FT
TOP OF SEDIMENT ZONE EL 873.5
CLEANOUT EL 872.4
FLOOR EL 871.0
BASE, BOTTOM EL 869.5
2 COLLARS, 6.5 FT SQ PLATE
GROUNDWATER EL 868.8, B-014-0-24, OCT 2024
TOP OF BANK EL 880.0, PLUS 5% OVERBUILD
48 IN CMP RISER, TRASH RACK
EX. GROUND
3:1
3:1
30 IN CMP, 14 GA, 96 FT AT 1.67%
INV 871.0
INV 869.4
TYPE D RCP, 20 IN
10-YR CREEK
EL 870.9
FL EL
868.5

KEY TRENCH 8 X 2 FT
865
870
875
880
885
20.0 FT BOTTOM
CREST EL 878.0
3:1
3:1
TOP OF BANK EL 880.0
EX. GROUND
TYPE 1 BLANKET
25-YR WATER EL 878.74,
1.26 FT FREEBOARD
10.0
8.0
3:1
3:1
ADD 5% OF FILL
HEIGHT TO EL 880.0
TYPE 1 BLANKET ON
SEEDED OUTSIDE SLOPE
STRIP 0.9 FT TOPSOIL
KEY TRENCH 2 FT DEEP
SILT FENCE
LEVEL SECTION 30 FT, EL 878.0
25-YR WATER
EL 878.7
EX. GROUND
EXIT CHANNEL, 20 FT BOTTOM, 3:1 SIDES, SLOPE 2.41%, TYPE 1 BLANKET
END OF GRADING EL 874.7,
SETBACK LINE
EX. GRASS
0+00
0+30 PC
0+73.7 PT
1+67.1
870
875
880
885
4 IN SKIMMER AT FULL POOL, 12 FT ARM.
DRILL ORIFICE PLATE 2-3/4 IN.
CREST EL 877.0
EL 873.5
FLOOR EL 871.0
STAND: 4 STEEL POSTS 6 FT, 2 X 8 DECK 4 X 4 FT,
TOP EL 873.4. SKIMMER RESTS AT EL 873.5.
4 IN THREADED COUPLING AND FLEX HOSE, CL EL 871.4
TRASH RACK AND
ANTI-VORTEX PLATE
48 IN CMP, 6.0 FT LONG
30 IN STUB AND BARREL
CLIP ANGLE AND
ANCHOR, TYP. 4
7.5 X 7.5 FT
1.5
6.0
7.5
7.5
48 IN
BASE PLAN
4 ANGLES L4X4X3/8X6 IN, 2 BOLTS 3/4 IN
EACH TO RISER, 1 ANCHOR 3/4 X 12 IN.
#5 BARS AT 12 IN EACH WAY, BOTTOM.
6.5
ANTI-SEEP COLLAR
WATERTIGHT BAND TO PIPE. CENTERS AT
E 1,926,262.5 AND E 1,926,278.5.
2.0
6.0
3:1
3:1
1.5
TYPE C RCP, 24 IN THICK
TYPE B GEOTEXTILE
EX. GROUND OR TOP OF BANK
61.0 FT AT RISER CREST EL 877.0
4.0
25.0, FLOOR EL 871.0
8 FT POSTS,
9 PER ROW,
2 FT IN GROUND
6 FT POSTS, 3 EACH
SIDE, 2 FT IN GROUND
7.5
14.2
10.0
4.3
EL 869.4
FLOWLINE EL 868.5
TOP OF BANK
SIDES 2:1,
ROCK TO
EX. GROUND
30 IN CMP
INV 869.4
5.5
1:1
Clay backfill, 4 in lifts by hand tamper to 1 ft over pipe.
No stone or sand bedding within the embankment.
CLAY FROM BASIN CUT
6:1
6:1
TD-3A FL
26.0 ALONG ACCESS, 12.0 WIDE
TYPE D RCP, 20 IN, TOP OF ROCK AT TD-3A FLOWLINE
```

## TW-SB3-01.pdf

[Open the file](output/TW-SB3-01.pdf) · PDF, 3.0 MB

2 drawn or scanned pages (3,112 KB).
