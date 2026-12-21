# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MDS-2641\_ACH-1\_stress\_report.docx

[Open the file](output/MDS-2641_ACH-1_stress_report.docx) · Word document, 550 KB

**To:** Jeanette Snyder, Exploration Manager, Nacimiento Heat & Power, LLC  
**From:** Manzano Downhole Services, Inc. Prepared by Liam Banks  
**Date:** 18 August 2026 **Supporting workbook:** MDS-2641_ACH-1_stress_workbook.xlsx

#### 1. Answers

**Set the packer at 885 m, leave the hole open to TD, run the four steps you need, and stop at 1.6 MPa (232 psi) at the wellhead.** None of the three options works: each one lets water reach a fracture that slips before the fourth step is done.

| **Your question**                | **Answer**                                                                                                                                                                                                                                                                                    |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Stress                       | The vertical stress is the largest. The largest horizontal stress (SHmax) points N11°E, the same all the way down. In the loss zone the stresses are 22.8 MPa vertical, 18.1 MPa SHmax and 14.5 MPa for the smallest (SHmin). Direction and SHmin are well measured. SHmax rests on one test. |
| 2\. The swing in the amphibolite | It is not real. The amphibolite is magnetic and pulled the televiewer’s compass. Corrected with the gyro, the stress direction does not turn. Nothing in ACH-1 points to a fault there. **You do not need the \$140k seismic line for this.**                                                 |
| 3\. Which fractures slip         | Eleven of the 87 natural fractures below 690 m slip at or below 2.4 MPa. Two slip before the fourth step: **NF-140 at 874.2 m, at 1.05 MPa (152 psi)**, and **NF-108 at 745.5 m, at 1.49 MPa (216 psi)**. Table 2 lists all eleven.                                                           |
| 4\. Where to set the packer      | **885 m, open to TD, maximum 1.6 MPa.** This shuts off both weak fractures and tests the loss zone at 926 to 931 m. The weakest fracture left in the test is NF-158 at 951.9 m, which slips at about 2.11 MPa (306 psi). Do not run the 2.0 and 2.4 MPa steps.                                |

**How sure.** There is about a 92 % chance that no mapped fracture slips by the end of the fourth step, and 99 % by the end of the third. If you or the State want better odds, a cement plug with its top at 940 m takes the fourth step above 99 % (section 5).

##### For the program

| **Item**                  | **Setting**                                                                                                                            |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Packer                    | Bottom of element at 885.0 m, element 883.5 to 885.0 m. No cement plug.                                                                |
| Open section              | 885.0 to 1,012.0 m                                                                                                                     |
| Steps                     | 0.4, 0.8, 1.2, 1.6 MPa (58, 116, 174, 232 psi), 2 hours each                                                                           |
| Maximum wellhead pressure | 1.6 MPa (232 psi), read at the rod collar with the rods full of fresh water                                                            |
| Stop and bleed off if     | the flow jumps while the pressure is steady, or the pressure drops while the flow is steady; or the water level outside the rods rises |

All depths in this report are meters below the drill floor, as in your email. The televiewer measures from the ground, 3.6 m lower. Directions are true north.

#### 2. Stress in the open hole

**Table 1.** Stress with depth. The last column is the wellhead pressure that equals SHmin. Your planned steps stay well below it.

| **Depth (m)**    | **Vertical (MPa)** | **SHmax (MPa)** | **SHmin (MPa)** | **Natural water pressure (MPa)** | **Wellhead pressure that would open a new crack** |
|------------------|--------------------|-----------------|-----------------|----------------------------------|---------------------------------------------------|
| 690              | 16.8               | 13.2            | 10.5            | 5.2                              | 3.8 MPa (550 psi)                                 |
| 770              | 18.8               | 14.8            | 11.8            | 5.9                              | 4.4 MPa (630 psi)                                 |
| 885, packer      | 21.7               | 17.2            | 13.8            | 7.0                              | 5.2 MPa (760 psi)                                 |
| 928.5, loss zone | 22.8               | 18.1            | 14.5            | 7.4                              | 5.5 MPa (800 psi)                                 |
| 1,009            | 24.8               | 19.7            | 15.8            | 8.1                              | 6.1 MPa (890 psi)                                 |

Because the vertical stress is largest, the fractures that slip most easily are steep and dip roughly east or west.

**Direction.** Eighteen drilling cracks and the four cracks made by the packer tests all point the same way, N11°E on average, with a scatter of 10°. The field quick-look also listed nine “breakouts” pointing elsewhere. Those are grooves worn by the drill rods (key seats): they sit on the high side of the hole, almost all on one side only, and only where the hole was building angle (Figure 2a). We did not use them.

**SHmin.** Tests T2, T3, T5 and T6 each opened a new crack, and each gives SHmin directly. They agree with one simple trend to 0.1 MPa, above and below the amphibolite. Test T1 at 515 m leaked past its packer and gives nothing.

**SHmax.** Test T4 did not make a new crack. It opened an existing fracture, NF-110, that nearly faces SHmax. Its shut-in pressure is therefore mostly SHmax, not SHmin. It gives 14.8 MPa at 770 m. The common shortcut using reopening pressures would give about 18 MPa, but T4 rules that out. That higher value would not change our recommendation.

(picture)

**Figure 1.** Stress profile. Circles are SHmin tests; the diamond is SHmax from T4. Above T2 (601 m) the lines are extrapolated.

(picture)

**Figure 2.** (a) The field “breakouts” follow the high side of the hole. Bars show their width. (b) Two shut-in records. The dot is the closure pressure, taken where the two straight parts of the decay meet.

#### 3. The amphibolite: no swing, no sign of a fault

The core has 3 to 6 % magnetite from 835.6 to 872.4 m. There the magnetic field at the tool rises by up to 17 % and its compass reads 28 to 53° away from the gyro. In the granite the two differ by 8°, which is just the local declination. The gyro does not use the magnetic field.

We replaced the compass with the gyro for every direction in this report. The cracks in the amphibolite then average N11°E, and those in the granite N10°E (Figure 3).

(picture)

**Figure 3.** (a) Magnetic field. (b) Hole direction by compass (declination added) and by gyro. (c) Wall-crack directions before and after the correction.

Other evidence agrees. Both contacts are sharp and welded, with no gouge or breccia, and the SHmin trend is the same on both sides. One hole cannot rule out a fault farther away. But the swing was the reason for the seismic line, and the swing is gone. If you want seismic to place ACH-2 for other reasons, judge it on those.

#### 4. Which fractures slip, and when

For each fracture we took its true direction, matched it to the core to see its coating, and used the friction Rio Salado measured on that coating: 0.70 clean, 0.62 calcite, 0.51 chlorite-clay. Slip starts when the water pressure in the fracture is high enough to beat that friction. The slip pressures allow for the weight of water in the full rods, which adds about 1.5 MPa over natural pressure at depth before the pump starts.

**Table 2.** Fractures that slip at or below 2.4 MPa at the wellhead, weakest first. The range covers 8 chances in 10.

| **Fracture** | **Depth (m)** | **Dip / dip direction** | **Coating**      | **Friction** | **Slips at MPa (psi)** | **Likely range (MPa)** | **In options** |
|--------------|---------------|-------------------------|------------------|--------------|------------------------|------------------------|----------------|
| NF-140       | 874.2         | 69° / 268°              | chlorite-clay    | 0.51         | **1.05 (152)**         | 0.5 to 1.8             | A, B           |
| NF-108       | 745.5         | 70° / 099°              | calcite          | 0.62         | **1.49 (216)**         | 1.1 to 2.0             | A, C           |
| NF-102       | 731.6         | 47° / 290°              | calcite          | 0.62         | **1.96 (284)**         | 1.5 to 2.7             | A, C           |
| NF-091       | 708.1         | 75° / 286°              | clean or stained | 0.70         | **2.09 (303)**         | 1.7 to 2.5             | A, C           |
| NF-158       | 951.9         | 67° / 277°              | calcite          | 0.62         | **2.11 (306)**         | 1.7 to 2.7             | A, B, 885 m    |
| NF-106       | 740.7         | 61° / 125°              | clean or stained | 0.70         | **2.13 (309)**         | 1.6 to 2.9             | A, C           |
| NF-103       | 733.6         | 74° / 273°              | clean or stained | 0.70         | **2.13 (309)**         | 1.8 to 2.6             | A, C           |
| NF-104       | 734.9         | 74° / 296°              | clean or stained | 0.70         | **2.16 (313)**         | 1.8 to 2.6             | A, C           |
| NF-126       | 852.5         | 66° / 276°              | clean or stained | 0.70         | **2.21 (321)**         | 1.9 to 2.7             | A              |
| NF-129       | 855.2         | 65° / 297°              | clean or stained | 0.70         | **2.37 (344)**         | 2.0 to 3.0             | A              |
| NF-109       | 758.4         | 76° / 294°              | clean or stained | 0.70         | **2.39 (347)**         | 2.0 to 2.9             | A, C           |

NF-140 is the key one. It is open, clay-coated, slickensided and steep, and it lies only 1.8 m under the amphibolite. On the televiewer log it reads 870.6 m from ground level, which looks as if it were above an 873 m packer. From the drill floor it is at 874.2 m, 1.2 m below that packer.

(picture)

**Figure 4.** Left: slip pressure of each fracture, with the likely range. Numbers are fracture IDs. Right: what each packer option leaves open to the water. “Use” is our recommendation.

#### 5. Where to set the packer

**Table 3.** The options compared. The chance is that at least one mapped fracture in the open section slips by the end of the 1.6 MPa step.

| **Option**              | **Weakest fracture** | **Slips at MPa (psi)** | **Tests loss zone?** | **Chance of slip by 1.6 MPa** | **Verdict**  |
|-------------------------|----------------------|------------------------|----------------------|-------------------------------|--------------|
| A. 690 m, open to TD    | NF-140               | 1.05 (152)             | Yes                  | 89 %                          | No           |
| B. 873 m, open to TD    | NF-140               | 1.05 (152)             | Yes                  | 83 %                          | No           |
| C. 690 m, plug to 830 m | NF-108               | 1.49 (216)             | No                   | 60 %                          | No           |
| **885 m, open to TD**   | NF-158               | 2.11 (306)             | Yes                  | **8 %**                       | **Use this** |
| 885 m, plug to 940 m    | NF-143 (healed)      | 2.58 (374)             | Yes                  | under 1 %                     | Fallback     |

**Why not David’s option C.** The amphibolite is not the hazard. Option C still leaves NF-108 open, and it cements off the loss zone, which is the point of the test.

**Why 885 m.** It is in the longest clean stretch of wall below NF-140. There is no fracture, drilling crack or key seat between 874.3 and 890.5 m, so the packer should seal. NF-140 is left 9 m above the element.

**Why stop at 1.6 MPa.** NF-158 slips at about 2.11 MPa. At 2.0 MPa the chance of slip is already about 1 in 3.

**If you want more margin.** A cement plug with its top at 940 m cuts off NF-158 and brings the chance of slip at 1.6 MPa below 1 %. We do not recommend it as the first choice. Cement would come within 9 m of the loss zone and could seal the rock you want to test, and it closes the bottom 72 m of the hole. Even with the plug, hold to 1.6 MPa: fractures in the loss zone may connect to NF-158 behind it.

##### Running the test

- Fill the rods to the drill floor before reading zero. If the rods are not full, the gauge does not show the pressure at depth.

- Watch the water level outside the rods throughout. A rise means water is getting past the packer and could be reaching NF-140. This is how T1 failed.

- The loss zone was sealed with lost-circulation material in June. If it takes little water at first, do not make up for it with pressure.

- If the packer will not hold at 885 m, reset it between 880 and 889 m.

#### 6. How far you can lean on the numbers

**Table 4.** Likely error covers 8 chances in 10.

| **Result**                | **Likely error**                               | **Confidence** | **Why**                                                                          |
|---------------------------|------------------------------------------------|----------------|----------------------------------------------------------------------------------|
| SHmax direction, N11°E    | ± 6°                                           | High           | 22 cracks agree; gyro used throughout                                            |
| Vertical stress           | ± 0.4 MPa                                      | High           | Density log; washed-out readings corrected                                       |
| SHmin, 600 to 1,010 m     | ± 0.2 MPa, but up to 0.3 MPa higher            | High           | Four good tests. We used the lower of two standard picks, which is the safe side |
| SHmax                     | ± 0.4 MPa at 770 m, ± 1.1 MPa in the loss zone | Medium         | One test, carried down by assumption                                             |
| Stress in the amphibolite | Not known                                      | Low            | No test there. Does not affect the 885 m setting                                 |
| Stress above 601 m        | Not known                                      | Low            | T1 failed; values are extrapolated                                               |
| Slip pressures in Table 2 | About ± 0.4 to 0.8 MPa                         | Medium         | Friction from two joints per coating; stress as above                            |

Changing any one input within its likely error leaves the recommendation the same. With friction 0.03 lower, NF-158 slips at 1.86 MPa. With SHmin 0.2 MPa lower, it slips at 1.82 MPa. Three things are not in the percentages:

- **Cooling.** Water at 16 °C shrinks rock at about 65 °C and loosens fractures that take a lot of flow, by up to roughly 1 MPa close to the hole (a hand estimate). The mapped fractures in the loss zone have at least 1.4 MPa to spare. NF-158 has only 0.5 MPa, but there were no losses there and no clear dip in the temperature log.

- **Joints the televiewer could not resolve** in the rubble at 927.3 to 930.1 m. Core shows calcite there and no clay. A calcite joint in the worst possible direction would slip at about 1.8 MPa.

- **Water traveling behind the packer** through linked fractures. The shortest mapped paths to NF-140 are about 50 m long. The water level outside the rods is the check on this.

#### 7. Method, for the State reviewer

- **Depths.** Core, packer and casing depths are from the drill floor. Televiewer, gyro and logs are from ground level. After the 3.6 m shift, all 86 joints and veins in the core match a televiewer fracture within 0.1 m.

- **Fracture direction.** Gyro direction plus the measured angle from the high side of the hole, corrected for the 15 to 16° tilt of the hole.

- **Vertical stress** from the density log on true vertical depth. **Natural water pressure** from the static level, 148.0 m below ground. Both are used to scale SHmin and SHmax between tests.

- **Slip rule.** Shear stress = friction × (normal stress − water pressure), with no cohesion. Full wellbore pressure is assumed to reach every fracture, and pressure loss in the rods is ignored. Both are conservative.

- **Coatings.** Patchy or thin coatings count as full coatings. The one fracture with no core, NF-093, gets the lowest friction. Healed veins are treated as open joints.

- **Chances** come from 20,000 trials that vary the stresses, directions and friction together. The spreads partly rest on judgment; the workbook lists each one.

Reviewed and signed out by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Lawrence Parker, Manzano Downhole Services, Inc.

## MDS-2641\_ACH-1\_stress\_workbook.xlsx

[Open the file](output/MDS-2641_ACH-1_stress_workbook.xlsx) · Excel workbook, 632 KB

**Sheet: Summary**

| MDS-2641  ACH-1 stress and fracture interpretation: answers and guide |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nacimiento Heat &amp; Power, LLC. Arroyo Chijuilla prospect, Sandoval County, NM. Supports the report dated 18 August 2026. Status: for L. Parker to check and sign out. |   |   |   |   |   |   |
| Answers |   |   |   |   |   |   |
| Stress direction | 10.7264 | SHmax axis, true north. Scatter about 10 deg. No turn in the amphibolite. |   |   |   |   |
| Stress (MPa) | Sv | SHmax | SHmin | Pore pressure | Wellhead pressure to reach SHmin | same, psi |
| 690 m DF | 16.7523 | 13.1928 | 10.5115 | 5.1866 | 3.8082 | 552.338 |
| 770.1 m DF | 18.7523 | 14.8076 | 11.836 | 5.9349 | 4.3742 | 634.42 |
| 885 m DF | 21.7309 | 17.198 | 13.7834 | 7.0025 | 5.236 | 759.425 |
| 928.5 m DF | 22.8141 | 18.0719 | 14.4995 | 7.4052 | 5.5418 | 803.771 |
| 1009 m DF | 24.8167 | 19.6866 | 15.8221 | 8.1478 | 6.1061 | 885.623 |
| Packer option | Weakest fracture | Slips at (MPa) | Slips at (psi) | Tests the loss zone? | Chance of slip by 1.6 MPa |   |
| A. 690 m, open to TD (current program) | NF-140 at 874.2 m DF | 1.05 | 152.287 | yes | 0.894 |   |
| B. 873 m, open to TD | NF-140 at 874.2 m DF | 1.05 | 152.287 | yes | 0.833 |   |
| C. 690 m, cement plug to 830 m | NF-108 at 745.5 m DF | 1.4925 | 216.463 | NO | 0.6 |   |
| RECOMMENDED. 885 m, open to TD, stop at 1.6 MPa | NF-158 at 951.9 m DF | 2.1073 | 305.638 | yes | 0.076 |   |
| Add-on if more margin is wanted. 885 m, plug to 940 m | NF-143 at 913.5 m DF | 2.5774 | 373.824 | yes | 0.002 |   |
| Fractures that slip at or below 2.4 MPa | Depth DF (m) | Dip (deg) | Dip direction (deg T) | Friction | Slips at (MPa) | Slips at (psi) |
| NF-140 | 874.22 | 68.5192 | 267.878 | 0.51 | 1.05 | 152.287 |
| NF-108 | 745.47 | 69.7627 | 99.0746 | 0.62 | 1.4925 | 216.463 |
| NF-102 | 731.56 | 46.7692 | 289.779 | 0.62 | 1.9573 | 283.879 |
| NF-091 | 708.07 | 75.0519 | 286.252 | 0.7 | 2.0893 | 303.035 |
| NF-158 | 951.91 | 67.4981 | 277.019 | 0.62 | 2.1073 | 305.638 |
| NF-106 | 740.71 | 60.8586 | 125.013 | 0.7 | 2.1288 | 308.754 |
| NF-103 | 733.65 | 73.9846 | 272.608 | 0.7 | 2.1309 | 309.069 |
| NF-104 | 734.94 | 73.6467 | 295.69 | 0.7 | 2.16 | 313.278 |
| NF-126 | 852.47 | 66.2568 | 275.748 | 0.7 | 2.2117 | 320.777 |
| NF-129 | 855.23 | 64.6198 | 297.315 | 0.7 | 2.3747 | 344.428 |
| NF-109 | 758.35 | 75.5427 | 294.25 | 0.7 | 2.3896 | 346.579 |
| How to follow the work, from raw data to answers |   |   |   |   |   |   |
| Inputs | Constants, lab friction, conventions |   |   |   |   |   |
| Survey | Gyro to true vertical depth |   |   |   |   |   |
| ATV\_orientation | Tool compass against gyro: shows the magnetite problem |   |   |   |   |   |
| Density\_Sv\_Pp | Density log to Sv; static level to pore pressure |   |   |   |   |   |
| Stress\_direction | Induced cracks to SHmax azimuth; key seats |   |   |   |   |   |
| ShutIn\_data &gt; Packer\_picks | Raw decay curves to closure pressure, cycle by cycle |   |   |   |   |   |
| Stress\_model | Picks to SHmin and SHmax |   |   |   |   |   |
| Stress\_profile | Stresses against depth |   |   |   |   |   |
| NF\_slip | All 87 natural fractures below 690 m DF: orientation, core match, friction, slip pressure |   |   |   |   |   |
| Packer\_options | The options compared; what is near the seat |   |   |   |   |   |
| Uncertainty | Simulation settings, results and sensitivities |   |   |   |   |   |
| Core\_log\_match, Checks | Core matching; data problems and how they were handled |   |   |   |   |   |
| Conventions: m, MPa, true north. DF = drill floor, GL = ground level; DF depth = GL depth + 3.6 m. Wellhead pressure = gauge at the rod collar on the drill floor, with the rods full of fresh water. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |
|---|---|---|---|
| Blue = measured or typed value. Black = formula. Change a blue value and the whole workbook updates, except the purple Monte Carlo columns. |   |   |   |
| Quantity | Value | Unit | Source or reason |
| Drill floor above ground level | 3.6 | m | Well data sheet: DF 2,065.0 m, GL 2,061.4 m. Driller, core and packer depths are from DF; televiewer, gyro and logs are from GL. |
| Static water level below GL | 148 | m | Well data sheet, 8 July 2026, after 9 days standing. |
| Gravity | 9.79 | m/s2 | Latitude 35.8 N, about 2,000 m elevation. |
| Density of fresh water in the rods | 1000 | kg/m3 | 16 C tank water under its own pressure. Same value for the packer tests and the injection test, so most of any error cancels. |
| Extra density for dissolved solids | 1.3 | kg/m3 | TDS 1,900 mg/L, airlift sample. |
| Declination, used as a check only | 8.1 | deg E | WMM2025, televiewer header. Azimuths here come from the gyro, not from compass plus declination. |
| Friction: clean or iron-stained joint | 0.7 | - | Lab S-1 and S-2: peak shear/normal 0.69 to 0.72 at 3 to 15 MPa. |
| Friction: calcite-coated joint | 0.62 | - | Lab S-3 and S-4: 0.61 to 0.63. Patchy and thin coatings are treated as full coatings. |
| Friction: chlorite-clay-coated joint | 0.51 | - | Lab S-5 and S-6: 0.50 to 0.52. Coating contains smectite. |
| Cohesion | 0 | MPa | Lab: below 0.1 MPa on all six joints. Also used for healed veins, which is conservative. |
| In-gauge density, Chinle mudstone | 2.3604 | g/cm3 | Mean of readings with caliper at or below 126.5 mm, 62.0 to 171.0 m GL. |
| In-gauge density, Permian red beds | 2.4744 | g/cm3 | Same rule, 246.0 to 302.4 m GL. |
| Density, top 3 m (no log) | 2.15 | g/cm3 | Mean of the gravel just below. |
| Planned top step at the wellhead | 2.4 | MPa | J. Snyder email, 11 August 2026. |
| Fourth step, the least that fits the curve | 1.6 | MPa | J. Snyder email, 11 August 2026. |
| psi per MPa | 145.038 | psi/MPa |   |
| Friction check: lab shear/normal ratios |   |   |   |
| Specimen and surface | Normal (MPa) | Peak (MPa) | Peak shear/normal at this stress; shear at 5 mm is 2 to 3 % lower |
| S-1 clean, 743.43 m DF | 3 | 2.07 | 0.69 |
| S-1 clean, 743.43 m DF | 8 | 5.6 | 0.7 |
| S-1 clean, 743.43 m DF | 15 | 10.35 | 0.69 |
| S-2 clean, 910.99 m DF | 3 | 2.16 | 0.72 |
| S-2 clean, 910.99 m DF | 8 | 5.68 | 0.71 |
| S-2 clean, 910.99 m DF | 15 | 10.65 | 0.71 |
| S-3 calcite, 805.66 m DF | 3 | 1.86 | 0.62 |
| S-3 calcite, 805.66 m DF | 8 | 4.88 | 0.61 |
| S-3 calcite, 805.66 m DF | 15 | 9.15 | 0.61 |
| S-4 calcite, 972.40 m DF | 3 | 1.89 | 0.63 |
| S-4 calcite, 972.40 m DF | 8 | 5.04 | 0.63 |
| S-4 calcite, 972.40 m DF | 15 | 9.3 | 0.62 |
| S-5 chlorite-clay, 727.04 m DF | 3 | 1.5 | 0.5 |
| S-5 chlorite-clay, 727.04 m DF | 8 | 4 | 0.5 |
| S-5 chlorite-clay, 727.04 m DF | 15 | 7.5 | 0.5 |
| S-6 chlorite-clay, 847.12 m DF | 3 | 1.56 | 0.52 |
| S-6 chlorite-clay, 847.12 m DF | 8 | 4.16 | 0.52 |
| S-6 chlorite-clay, 847.12 m DF | 15 | 7.65 | 0.51 |
| Mean ratio, clean |   |   | 0.7033 |
| Mean ratio, calcite |   |   | 0.62 |
| Mean ratio, chlorite-clay |   |   | 0.5083 |

**Sheet: Survey**

| Gyro survey and true vertical depth (minimum curvature) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: ACH-1\_gyro\_survey.csv. Depths from ground level (GL); azimuth true north. |   |   |   |   |   |   |   |
| MD GL (m) | Inc (deg) | Azimuth (deg T) | TVD GL (m) | North (m) | East (m) | Dogleg (deg) | Dogleg severity (deg/30 m) |
| 0 | 0.41 | 41 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0.4 | 42 | 9.9998 | 0.0529 | 0.0468 | 0.0122 | 0.0367 |
| 20 | 0.45 | 42.9 | 19.9995 | 0.1077 | 0.0969 | 0.0504 | 0.1513 |
| 30 | 0.54 | 44.1 | 29.9991 | 0.1703 | 0.1564 | 0.0906 | 0.2718 |
| 40 | 0.56 | 44.6 | 39.9986 | 0.2389 | 0.2236 | 0.0206 | 0.0617 |
| 50 | 0.61 | 45.5 | 49.9981 | 0.311 | 0.2958 | 0.0508 | 0.1525 |
| 60 | 0.66 | 46.6 | 59.9975 | 0.3879 | 0.3756 | 0.0515 | 0.1544 |
| 70 | 0.69 | 47.6 | 69.9968 | 0.4681 | 0.462 | 0.0322 | 0.0967 |
| 80 | 0.7 | 48.3 | 79.9961 | 0.5493 | 0.552 | 0.0131 | 0.0394 |
| 90 | 0.82 | 49.2 | 89.9952 | 0.6367 | 0.6518 | 0.1206 | 0.3618 |
| 100 | 0.85 | 49.9 | 99.9941 | 0.7312 | 0.7627 | 0.0317 | 0.0951 |
| 110 | 0.88 | 50.9 | 109.993 | 0.8274 | 0.879 | 0.0336 | 0.1007 |
| 120 | 0.89 | 52 | 119.992 | 0.9237 | 0.9998 | 0.0197 | 0.0591 |
| 130 | 1 | 52.6 | 129.99 | 1.0245 | 1.1304 | 0.1104 | 0.3313 |
| 140 | 1.02 | 53.1 | 139.989 | 1.1309 | 1.2709 | 0.0219 | 0.0656 |
| 150 | 1.16 | 53.8 | 149.987 | 1.2442 | 1.4237 | 0.1406 | 0.4219 |
| 160 | 1.21 | 54.4 | 159.985 | 1.3654 | 1.5912 | 0.0515 | 0.1545 |
| 170 | 1.35 | 55.1 | 169.982 | 1.4943 | 1.7737 | 0.1409 | 0.4226 |
| 180 | 1.38 | 55.4 | 179.98 | 1.63 | 1.9694 | 0.0308 | 0.0925 |
| 190 | 1.46 | 56.2 | 189.976 | 1.7693 | 2.1744 | 0.0824 | 0.2473 |
| 200 | 1.55 | 56.4 | 199.973 | 1.915 | 2.3929 | 0.0902 | 0.2705 |
| 210 | 1.65 | 57.2 | 209.969 | 2.0678 | 2.6266 | 0.1025 | 0.3074 |
| 220 | 1.68 | 57.7 | 219.965 | 2.2241 | 2.8715 | 0.0333 | 0.1 |
| 230 | 1.87 | 58.2 | 229.96 | 2.3885 | 3.1341 | 0.1906 | 0.5719 |
| 240 | 1.93 | 58.9 | 239.955 | 2.5614 | 3.417 | 0.0643 | 0.193 |
| 250 | 2.07 | 59.6 | 249.949 | 2.7398 | 3.7169 | 0.1421 | 0.4263 |
| 260 | 2.08 | 60 | 259.942 | 2.9219 | 4.0299 | 0.0176 | 0.0528 |
| 270 | 2.13 | 60.3 | 269.935 | 3.1047 | 4.3484 | 0.0512 | 0.1536 |
| 280 | 2.29 | 61.4 | 279.928 | 3.2924 | 4.6853 | 0.1655 | 0.4966 |
| 290 | 2.33 | 62.1 | 289.92 | 3.4832 | 5.0403 | 0.0489 | 0.1468 |
| 300 | 2.43 | 62.4 | 299.911 | 3.6765 | 5.4078 | 0.1008 | 0.3023 |
| 310 | 2.51 | 62.9 | 309.902 | 3.8745 | 5.7906 | 0.0829 | 0.2486 |
| 320 | 2.61 | 63.5 | 319.892 | 4.0758 | 6.1893 | 0.1035 | 0.3106 |
| 330 | 2.94 | 63.7 | 329.88 | 4.2911 | 6.623 | 0.3301 | 0.9904 |
| 340 | 3.29 | 64.1 | 339.865 | 4.53 | 7.111 | 0.3507 | 1.052 |
| 350 | 3.59 | 64 | 349.847 | 4.7926 | 7.6506 | 0.3001 | 0.9002 |
| 360 | 3.96 | 63.9 | 359.825 | 5.0818 | 8.242 | 0.3701 | 1.1102 |
| 370 | 4.28 | 64.3 | 369.8 | 5.3955 | 8.8884 | 0.3213 | 0.9639 |
| 380 | 4.65 | 64.1 | 379.769 | 5.7344 | 9.5892 | 0.3703 | 1.111 |
| 390 | 4.99 | 64.6 | 389.734 | 6.098 | 10.3468 | 0.3426 | 1.0277 |
| 400 | 5.36 | 64.5 | 399.693 | 6.4856 | 11.1612 | 0.3701 | 1.1103 |
| 410 | 5.62 | 64.8 | 409.647 | 6.8952 | 12.0258 | 0.2616 | 0.7847 |
| 420 | 6.01 | 64.8 | 419.596 | 7.3266 | 12.9425 | 0.39 | 1.17 |
| 430 | 6.34 | 64.3 | 429.538 | 7.7889 | 13.9138 | 0.3344 | 1.0031 |
| 440 | 6.72 | 64.6 | 439.473 | 8.2793 | 14.9398 | 0.3815 | 1.1446 |
| 450 | 7.04 | 64.3 | 449.401 | 8.796 | 16.0205 | 0.322 | 0.966 |
| 460 | 7.45 | 64.3 | 459.321 | 9.3429 | 17.1569 | 0.41 | 1.23 |
| 470 | 7.78 | 64.3 | 469.233 | 9.9176 | 18.351 | 0.33 | 0.99 |
| 480 | 8.14 | 63.8 | 479.136 | 10.5237 | 19.5961 | 0.3666 | 1.0998 |
| 490 | 8.55 | 63.7 | 489.031 | 11.1656 | 20.8977 | 0.4103 | 1.2308 |
| 500 | 8.88 | 63.5 | 498.915 | 11.8394 | 22.2549 | 0.3314 | 0.9942 |
| 510 | 9.21 | 63.6 | 508.791 | 12.5396 | 23.6624 | 0.3304 | 0.9911 |
| 520 | 9.59 | 63.5 | 518.656 | 13.2671 | 25.1247 | 0.3804 | 1.1411 |
| 530 | 9.91 | 63.3 | 528.512 | 14.0254 | 26.6389 | 0.3218 | 0.9654 |
| 540 | 10.28 | 63.2 | 538.357 | 14.8144 | 28.2041 | 0.3704 | 1.1112 |
| 550 | 10.65 | 63.2 | 548.191 | 15.6333 | 29.8254 | 0.37 | 1.11 |
| 560 | 11.05 | 63.1 | 558.012 | 16.4835 | 31.5048 | 0.4004 | 1.2013 |

… (44 more rows in the original file)

**Sheet: ATV\_orientation**

| Televiewer tool azimuth checked against the gyro, every 0.5 m |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: ACH-1\_ATV\_aux\_run1.csv. The last column should be the declination (8.1 deg). Where it is not, the tool compass is wrong and the gyro is used. |   |   |   |   |   |   |   |   |
| Depth GL (m) | Tilt (deg) | Tool azimuth (deg M) | Field (nT) | Field dip (deg) | Caliper (mm) | Survey row | Gyro azimuth (deg T) | Gyro minus tool (deg) |
| 318.5 | 2.52 | 44.3 | 51659 | 70.55 | 96.1 | 32 | 63.41 | 19.11 |
| 319 | 2.58 | 44.4 | 51438 | 70.15 | 96 | 32 | 63.44 | 19.04 |
| 319.5 | 2.62 | 45.3 | 51123 | 69.68 | 96.1 | 32 | 63.47 | 18.17 |
| 320 | 2.66 | 47.1 | 50693 | 68.93 | 96 | 33 | 63.5 | 16.4 |
| 320.5 | 2.62 | 48.2 | 50227 | 68.21 | 96.1 | 33 | 63.51 | 15.31 |
| 321 | 2.61 | 50.1 | 49772 | 67.41 | 96.5 | 33 | 63.52 | 13.42 |
| 321.5 | 2.61 | 50.7 | 49314 | 66.45 | 96 | 33 | 63.53 | 12.83 |
| 322 | 2.71 | 51.1 | 48964 | 65.74 | 96.2 | 33 | 63.54 | 12.44 |
| 322.5 | 2.77 | 52.4 | 48715 | 64.91 | 96.3 | 33 | 63.55 | 11.15 |
| 323 | 2.72 | 53.1 | 48379 | 64.21 | 96.3 | 33 | 63.56 | 10.46 |
| 323.5 | 2.66 | 53.6 | 48115 | 63.8 | 96.2 | 33 | 63.57 | 9.97 |
| 324 | 2.69 | 54.2 | 48002 | 63.35 | 96.1 | 33 | 63.58 | 9.38 |
| 324.5 | 2.83 | 54.6 | 47850 | 63.09 | 96.2 | 33 | 63.59 | 8.99 |
| 325 | 2.78 | 54.9 | 47758 | 62.88 | 96.2 | 33 | 63.6 | 8.7 |
| 325.5 | 2.7 | 55 | 47747 | 62.66 | 95.9 | 33 | 63.61 | 8.61 |
| 326 | 2.8 | 55.5 | 47679 | 62.61 | 96.3 | 33 | 63.62 | 8.12 |
| 326.5 | 2.76 | 55.5 | 47632 | 62.47 | 96.1 | 33 | 63.63 | 8.13 |
| 327 | 2.81 | 55.5 | 47741 | 62.53 | 96.2 | 33 | 63.64 | 8.14 |
| 327.5 | 2.83 | 55.5 | 47741 | 62.37 | 96.2 | 33 | 63.65 | 8.15 |
| 328 | 2.84 | 54.8 | 47664 | 62.32 | 96.2 | 33 | 63.66 | 8.86 |
| 328.5 | 2.92 | 54.9 | 47721 | 62.5 | 96 | 33 | 63.67 | 8.77 |
| 329 | 2.9 | 55.2 | 47632 | 62.25 | 95.9 | 33 | 63.68 | 8.48 |
| 329.5 | 2.89 | 55.6 | 47651 | 62.39 | 96.2 | 33 | 63.69 | 8.09 |
| 330 | 2.96 | 55 | 47710 | 62.39 | 96 | 34 | 63.7 | 8.7 |
| 330.5 | 3 | 55.4 | 47665 | 62.47 | 95.9 | 34 | 63.72 | 8.32 |
| 331 | 2.89 | 55.6 | 47688 | 62.39 | 96 | 34 | 63.74 | 8.14 |
| 331.5 | 2.98 | 56.2 | 47527 | 62.39 | 96.1 | 34 | 63.76 | 7.56 |
| 332 | 2.96 | 55.7 | 47664 | 62.26 | 96.3 | 34 | 63.78 | 8.08 |
| 332.5 | 3.02 | 55.4 | 47632 | 62.48 | 96 | 34 | 63.8 | 8.4 |
| 333 | 2.98 | 56 | 47646 | 62.32 | 96.2 | 34 | 63.82 | 7.82 |
| 333.5 | 3.06 | 55.7 | 47582 | 62.4 | 96.1 | 34 | 63.84 | 8.14 |
| 334 | 3.07 | 55.5 | 47616 | 62.34 | 96 | 34 | 63.86 | 8.36 |
| 334.5 | 3.08 | 56 | 47677 | 62.49 | 96 | 34 | 63.88 | 7.88 |
| 335 | 3.06 | 55.3 | 47677 | 62.33 | 96.3 | 34 | 63.9 | 8.6 |
| 335.5 | 3.11 | 55.7 | 47685 | 62.29 | 96.1 | 34 | 63.92 | 8.22 |
| 336 | 3.09 | 55.6 | 47689 | 62.5 | 96.1 | 34 | 63.94 | 8.34 |
| 336.5 | 3.09 | 55.9 | 47700 | 62.35 | 96.1 | 34 | 63.96 | 8.06 |
| 337 | 3.19 | 55.2 | 47668 | 62.42 | 96.3 | 34 | 63.98 | 8.78 |
| 337.5 | 3.14 | 55.2 | 47640 | 62.43 | 96.1 | 34 | 64 | 8.8 |
| 338 | 3.27 | 55.5 | 47625 | 62.28 | 96 | 34 | 64.02 | 8.52 |
| 338.5 | 3.26 | 55.5 | 47631 | 62.48 | 96.2 | 34 | 64.04 | 8.54 |
| 339 | 3.15 | 55.7 | 47607 | 62.32 | 96.1 | 34 | 64.06 | 8.36 |
| 339.5 | 3.28 | 55.5 | 47606 | 62.4 | 96 | 34 | 64.08 | 8.58 |
| 340 | 3.22 | 55.8 | 47646 | 62.43 | 95.9 | 35 | 64.1 | 8.3 |
| 340.5 | 3.3 | 55.9 | 47548 | 62.39 | 96 | 35 | 64.095 | 8.195 |
| 341 | 3.32 | 55.8 | 47595 | 62.33 | 96 | 35 | 64.09 | 8.29 |
| 341.5 | 3.23 | 55.3 | 47614 | 62.47 | 95.9 | 35 | 64.085 | 8.785 |
| 342 | 3.34 | 56.1 | 47674 | 62.33 | 95.8 | 35 | 64.08 | 7.98 |
| 342.5 | 3.35 | 55.2 | 47699 | 62.29 | 96.1 | 35 | 64.075 | 8.875 |
| 343 | 3.43 | 55.6 | 47665 | 62.49 | 96.1 | 35 | 64.07 | 8.47 |
| 343.5 | 3.34 | 56 | 47648 | 62.5 | 96.2 | 35 | 64.065 | 8.065 |
| 344 | 3.45 | 55.5 | 47628 | 62.25 | 95.9 | 35 | 64.06 | 8.56 |
| 344.5 | 3.38 | 56.2 | 47700 | 62.38 | 96.1 | 35 | 64.055 | 7.855 |
| 345 | 3.43 | 56.4 | 47682 | 62.4 | 96.1 | 35 | 64.05 | 7.65 |
| 345.5 | 3.42 | 56.3 | 47621 | 62.17 | 96 | 35 | 64.045 | 7.745 |
| 346 | 3.56 | 55.9 | 47649 | 62.35 | 96 | 35 | 64.04 | 8.14 |
| 346.5 | 3.53 | 56.1 | 47669 | 62.49 | 96.1 | 35 | 64.035 | 7.935 |

… (1,319 more rows in the original file)

**Sheet: Density\_Sv\_Pp**

| Vertical stress and pore pressure from the density and temperature logs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: ACH-1\_density\_temp.las. Washed-out readings (caliper &gt; 126.5 mm in the 122.6 mm hole) are replaced by the in-gauge mean of the same unit. |   |   |   |   |   |   |   |   |   |
| Depth GL (m) | Gamma (API) | Density log (g/cm3) | Caliper (mm) | Temp (C) | Density used (g/cm3) | TVD GL (m) | Sv (MPa) | Pore pressure (MPa) | Survey row |
| 0.5 | 51.14 |   | 124.6 | 15.21 | 2.15 | 0.5 | 0.0105 | 0 | 1 |
| 1 | 61.65 |   | 125.2 | 15.23 | 2.15 | 1 | 0.021 | 0 | 1 |
| 1.5 | 57.59 |   | 124.8 | 15.26 | 2.15 | 1.5 | 0.0316 | 0 | 1 |
| 2 | 61.85 |   | 124.7 | 15.28 | 2.15 | 2 | 0.0421 | 0 | 1 |
| 2.5 | 68.57 |   | 124.7 | 15.28 | 2.15 | 2.4999 | 0.0526 | 0 | 1 |
| 3 | 46.09 | 2.145 | 124.6 | 15.33 | 2.145 | 2.9999 | 0.0631 | 0 | 1 |
| 3.5 | 64.42 | 2.155 | 124.8 | 15.31 | 2.155 | 3.4999 | 0.0737 | 0 | 1 |
| 4 | 61.51 | 2.154 | 125.4 | 15.32 | 2.154 | 3.9999 | 0.0842 | 0 | 1 |
| 4.5 | 53.35 | 2.145 | 125.1 | 15.42 | 2.145 | 4.4999 | 0.0947 | 0 | 1 |
| 5 | 70.56 | 2.152 | 125.2 | 15.37 | 2.152 | 4.9999 | 0.1052 | 0 | 1 |
| 5.5 | 56.41 | 2.159 | 124.7 | 15.41 | 2.159 | 5.4999 | 0.1158 | 0 | 1 |
| 6 | 61.25 | 2.129 | 125.1 | 15.41 | 2.129 | 5.9999 | 0.1262 | 0 | 1 |
| 6.5 | 56.2 | 2.132 | 124.8 | 15.53 | 2.132 | 6.4998 | 0.1367 | 0 | 1 |
| 7 | 37.04 | 2.176 | 124.9 | 15.47 | 2.176 | 6.9998 | 0.1473 | 0 | 1 |
| 7.5 | 65.32 | 2.153 | 124.8 | 15.51 | 2.153 | 7.4998 | 0.1579 | 0 | 1 |
| 8 | 59.11 | 2.174 | 124.8 | 15.55 | 2.174 | 7.9998 | 0.1685 | 0 | 1 |
| 8.5 | 80.41 | 2.136 | 124.9 | 15.57 | 2.136 | 8.4998 | 0.179 | 0 | 1 |
| 9 | 59.53 | 2.165 | 124.6 | 15.57 | 2.165 | 8.9998 | 0.1896 | 0 | 1 |
| 9.5 | 49.47 | 2.132 | 125.3 | 15.62 | 2.132 | 9.4998 | 0.2 | 0 | 1 |
| 10 | 74.29 | 2.165 | 124.8 | 15.63 | 2.165 | 9.9998 | 0.2106 | 0 | 2 |
| 10.5 | 57.05 | 2.153 | 124.8 | 15.62 | 2.153 | 10.4997 | 0.2211 | 0 | 2 |
| 11 | 55.88 | 2.171 | 125 | 15.69 | 2.171 | 10.9997 | 0.2318 | 0 | 2 |
| 11.5 | 58.28 | 2.134 | 124.7 | 15.7 | 2.134 | 11.4997 | 0.2422 | 0 | 2 |
| 12 | 79.02 | 2.166 | 124.8 | 15.75 | 2.166 | 11.9997 | 0.2528 | 0 | 2 |
| 12.5 | 78.48 | 2.14 | 124.7 | 15.75 | 2.14 | 12.4997 | 0.2633 | 0 | 2 |
| 13 | 57.85 | 2.135 | 125.2 | 15.74 | 2.135 | 12.9997 | 0.2737 | 0 | 2 |
| 13.5 | 62.5 | 2.16 | 124.8 | 15.8 | 2.16 | 13.4997 | 0.2843 | 0 | 2 |
| 14 | 74.02 | 2.13 | 125.2 | 15.8 | 2.13 | 13.9996 | 0.2947 | 0 | 2 |
| 14.5 | 58.36 | 2.159 | 124.6 | 15.88 | 2.159 | 14.4996 | 0.3053 | 0 | 2 |
| 15 | 65.9 | 2.148 | 124.6 | 15.93 | 2.148 | 14.9996 | 0.3158 | 0 | 2 |
| 15.5 | 62.43 | 2.159 | 124.7 | 15.85 | 2.159 | 15.4996 | 0.3264 | 0 | 2 |
| 16 | 80.61 | 2.153 | 125 | 15.89 | 2.153 | 15.9996 | 0.3369 | 0 | 2 |
| 16.5 | 76.46 | 2.152 | 124.5 | 15.88 | 2.152 | 16.4996 | 0.3474 | 0 | 2 |
| 17 | 60.9 | 2.145 | 124.5 | 15.98 | 2.145 | 16.9996 | 0.3579 | 0 | 2 |
| 17.5 | 54.87 | 2.14 | 125.2 | 15.99 | 2.14 | 17.4995 | 0.3684 | 0 | 2 |
| 18 | 64.19 | 2.134 | 124.8 | 15.96 | 2.134 | 17.9995 | 0.3789 | 0 | 2 |
| 18.5 | 61.54 | 2.162 | 124.7 | 16.03 | 2.162 | 18.4995 | 0.3895 | 0 | 2 |
| 19 | 49.79 | 2.145 | 124.7 | 16.05 | 2.145 | 18.9995 | 0.4 | 0 | 2 |
| 19.5 | 62.05 | 2.182 | 124.7 | 16.01 | 2.182 | 19.4995 | 0.4106 | 0 | 2 |
| 20 | 71.1 | 2.17 | 124.8 | 16.08 | 2.17 | 19.9995 | 0.4213 | 0 | 3 |
| 20.5 | 58.64 | 2.142 | 124.7 | 16.08 | 2.142 | 20.4995 | 0.4317 | 0 | 3 |
| 21 | 62.07 | 2.159 | 124.9 | 16.11 | 2.159 | 20.9994 | 0.4423 | 0 | 3 |
| 21.5 | 54.92 | 2.172 | 125 | 16.15 | 2.172 | 21.4994 | 0.4529 | 0 | 3 |
| 22 | 62.45 | 2.136 | 125 | 16.15 | 2.136 | 21.9994 | 0.4634 | 0 | 3 |
| 22.5 | 63.52 | 2.116 | 125 | 16.18 | 2.116 | 22.4994 | 0.4737 | 0 | 3 |
| 23 | 64.6 | 2.168 | 125.3 | 16.25 | 2.168 | 22.9994 | 0.4844 | 0 | 3 |
| 23.5 | 47.5 | 2.137 | 124.6 | 16.26 | 2.137 | 23.4993 | 0.4948 | 0 | 3 |
| 24 | 56.07 | 2.12 | 124.9 | 16.26 | 2.12 | 23.9993 | 0.5052 | 0 | 3 |
| 24.5 | 49.52 | 2.153 | 124.5 | 16.33 | 2.153 | 24.4993 | 0.5157 | 0 | 3 |
| 25 | 58.94 | 2.143 | 124.8 | 16.28 | 2.143 | 24.9993 | 0.5262 | 0 | 3 |
| 25.5 | 50.93 | 2.163 | 125.1 | 16.38 | 2.163 | 25.4993 | 0.5368 | 0 | 3 |
| 26 | 69.81 | 2.176 | 124.5 | 16.36 | 2.176 | 25.9993 | 0.5475 | 0 | 3 |
| 26.5 | 54.97 | 2.182 | 124.7 | 16.4 | 2.182 | 26.4992 | 0.5581 | 0 | 3 |
| 27 | 61.99 | 2.163 | 125 | 16.41 | 2.163 | 26.9992 | 0.5687 | 0 | 3 |
| 27.5 | 82.32 | 2.163 | 124.8 | 16.43 | 2.163 | 27.4992 | 0.5793 | 0 | 3 |
| 28 | 57.05 | 2.13 | 124.7 | 16.53 | 2.13 | 27.9992 | 0.5897 | 0 | 3 |
| 28.5 | 62.99 | 2.174 | 124.9 | 16.53 | 2.174 | 28.4992 | 0.6004 | 0 | 3 |

… (1,955 more rows in the original file)

**Sheet: Stress\_direction**

| Direction of SHmax |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Axial cracks (drilling-induced, DI, and packer-induced, HF) open along SHmax. Correction = gyro azimuth minus tool azimuth, averaged over each feature, so it works inside the amphibolite too. |   |   |   |   |   |   |   |   |   |   |
| ID | Top GL (m) | Base GL (m) | az 1 (deg M) | az 2 (deg M) | Mean axis, as picked (deg M) | Gyro minus tool (deg) | Axis, true (deg T) | Rock | Used for SHmax? | Note |
| DI-01 | 541.2 | 544.3 | 2 | 182 | 2 | 7.9667 | 9.9667 | Granite | yes |   |
| DI-02 | 563.8 | 566 | 358 | 177 | 177.5 | 7.95 | 5.45 | Granite | yes |   |
| DI-03 | 611.5 | 615.9 | 15 | 195 | 15 | 8.3206 | 23.3206 | Granite | yes |   |
| DI-04 | 633 | 635.6 | 358 | 173 | 175.5 | 7.8333 | 3.3333 | Granite | yes |   |
| DI-05 | 655.7 | 661.8 | 23 | 199 | 21 | 8.1 | 29.1 | Granite | yes |   |
| DI-06 | 676.9 | 679.9 | 341 | 162 | 161.5 | 8.4 | 169.9 | Granite | yes |   |
| DI-07 | 707.6 | 712.8 | 20 | 196 | 18 | 7.945 | 25.945 | Granite | yes |   |
| DI-08 | 752.3 | 756 | 2 | 177 | 179.5 | 8.4675 | 7.9675 | Granite | yes |   |
| DI-09 | 781 | 788.4 | 5 | 181 | 3 | 7.925 | 10.925 | Granite | yes |   |
| DI-10 | 806.2 | 811 | 9 | 196 | 12.5 | 8.435 | 20.935 | Granite | yes |   |
| DI-11 | 835.2 | 840.7 | 313 | 131 | 132 | 50.3655 | 2.3655 | Amphibolite | yes | Tool compass pulled by magnetite |
| DI-12 | 845.7 | 849.6 | 336 | 144 | 150 | 42.0475 | 12.0475 | Amphibolite | yes | Tool compass pulled by magnetite |
| DI-13 | 858.1 | 865.2 | 333 | 157 | 155 | 42.3693 | 17.3693 | Amphibolite | yes | Tool compass pulled by magnetite |
| DI-14 | 889.2 | 894.2 | 359 | 182 | 0.5 | 7.8995 | 8.3995 | Granite | yes |   |
| DI-15 | 908.6 | 915.2 | 4 | 183 | 3.5 | 8.4538 | 11.9538 | Granite | yes |   |
| DI-16 | 936.4 | 940.5 | 341 | 161 | 161 | 7.7061 | 168.706 | Granite | yes |   |
| DI-17 | 967 | 972.9 | 355 | 174 | 174.5 | 8.0787 | 2.5787 | Granite | yes |   |
| DI-18 | 990.1 | 993.5 | 4 | 188 | 6 | 8.0514 | 14.0514 | Granite | yes |   |
| HF-1 | 596.8 | 598.1 | 8 | 185 | 6.5 | 8.0417 | 14.5417 | Granite | yes | Packer-induced, Run 2 |
| HF-2 | 698.4 | 699.5 | 359 | 181 | 0 | 8.5533 | 8.5533 | Granite | yes | Packer-induced, Run 2 |
| HF-3 | 900.65 | 902.25 | 7 | 192 | 9.5 | 8.1333 | 17.6333 | Granite | yes | Packer-induced, Run 2 |
| HF-4 | 980.25 | 981.65 | 2 | 181 | 1.5 | 7.9 | 9.4 | Granite | yes | Packer-induced, Run 2 |
|   |   |   |   |   |   |   | Mean axis | Scatter, 1 sd (deg) |   |   |
| DI in granite, as picked (deg M) |   |   |   |   |   |   | 2.1318 | 11.299 |   |   |
| DI in amphibolite, as picked (deg M) |   |   |   |   |   |   | 145.784 | 9.9514 |   |   |
| DI in granite, corrected (deg T) |   |   |   |   |   |   | 10.2355 | 11.3515 |   |   |
| DI in amphibolite, corrected (deg T) |   |   |   |   |   |   | 10.6108 | 6.2293 |   |   |
| Packer-induced HF, corrected (deg T) |   |   |   |   |   |   | 12.5297 | 3.7361 |   |   |
| SHmax adopted: all 22 features (deg T) |   |   |   |   |   |   | 10.7264 | 9.7842 |   |   |
| Wall enlargements picked as breakouts in the field: these are key seats |   |   |   |   |   |   |   |   |   |   |
| ID | Top GL (m) | Base GL (m) | az 1 (deg M) | az 2 (deg M) | Hole azimuth, tool (deg M) | az 1 minus hole azimuth = angle from high side | Dogleg severity (deg/30 m) | Deepest wear (mm) | Used for SHmax? | Note |
| BO-01 | 398.4 | 404.6 | 59 |   | 56.4923 | 2.5077 | 0.7847 | 4.6 | no |   |
| BO-02 | 431 | 440.5 | 63 |   | 56.455 | 6.545 | 1.1446 | 3.4 | no |   |
| BO-03 | 466.7 | 471.5 | 56 |   | 56.13 | -0.13 | 0.99 | 3.5 | no |   |
| BO-04 | 502.9 | 510.6 | 53 | 242 | 55.5688 | -2.5688 | 0.9911 | 3.7 | no | Upper packer of T1 sat on this. The second side (242 M) does not show in the image pack. |
| BO-05 | 531.1 | 536.1 | 60 |   | 55.01 | 4.99 | 1.1112 | 4.8 | no |   |
| BO-06 | 556.3 | 560.9 | 57 |   | 54.8889 | 2.1111 | 1.2013 | 3.2 | no |   |
| BO-07 | 586 | 592.4 | 59 |   | 54.2769 | 4.7231 | 1.0818 | 3.3 | no |   |
| BO-08 | 622.4 | 627.7 | 50 |   | 54.0364 | -4.0364 | 1.3645 | 5 | no |   |
| BO-09 | 645.5 | 654.3 | 56 |   | 53.5333 | 2.4667 | 0.9927 | 3 | no |   |
| Why key seats: one-sided, within 7 deg of the high side of the hole in all nine zones, only where the hole was building angle at about 1 deg/30 m, and the rig logged drag from 400 m. |   |   |   |   |   |   |   |   |   |   |
| The wall stress there is also far too low: at 434 m GL the highest effective wall stress is about 11 MPa, against a granite strength (UCS) of 138 to 151 MPa. |   |   |   |   |   |   |   |   |   |   |
| The hole is tilted 15 to 16 deg. A wellbore stress calculation shows this moves the crack azimuths by less than 1 deg. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Packer\_picks**

| Stress picks for each packer test and cycle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pressures at the rod collar on the drill floor. Shut-in picks are live: lines fitted to the decay on sheet ShutIn\_data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Cycle | Center DF (m) | Center GL (m) | Pump on | Rate (L/min) | Pumped (L) | Peak (MPa) | End of pumping (MPa) | Reopening, first bend (MPa) | ISIP: 10-50 s line at t = 0 (MPa) | Early slope (MPa/s) | Late slope, 110-290 s (MPa/s) | Late intercept (MPa) | Closure time (s) | Closure pressure (MPa) |
| T1 | 1 | 515 | 511.4 | 09:43:40 | 6 | 24 | 3.85 | 3.84 |   |   |   |   |   |   |   |
| T1 | 2 | 515 | 511.4 | 09:52:10 | 8 | 40 | 3.85 | 3.82 |   |   |   |   |   |   |   |
| T2 | 1 | 601 | 597.4 | 13:22:00 | 5 | 33.6 | 9.75 | 4.71 |   | 3.8574 | -0.0113 | -0.0009 | 3.2723 | 56.0501 | 3.222 |
| T2 | 2 | 601 | 597.4 | 13:36:14 | 5 | 19.5 | 4.25 | 4.24 | 3.1 | 3.5471 | -0.0045 | -0.0004 | 3.2716 | 66.3764 | 3.2466 |
| T2 | 3 | 601 | 597.4 | 13:48:38 | 6 | 24.6 | 4.26 | 4.24 | 3.11 | 3.5177 | -0.0039 | -0.0003 | 3.2726 | 68.3735 | 3.2524 |
| T2 | 4 | 601 | 597.4 | 14:02:14 | 7.01 | 30.6 | 4.3 | 4.28 | 3.08 | 3.5114 | -0.0035 | -0.0003 | 3.2816 | 72.6157 | 3.2598 |
| T3 | 1 | 702.5 | 698.9 | 09:16:30 | 5 | 31.8 | 9.08 | 5.26 |   | 4.4119 | -0.0113 | -0.0009 | 3.8293 | 56.1368 | 3.7779 |
| T3 | 2 | 702.5 | 698.9 | 09:30:22 | 5 | 21 | 4.81 | 4.79 | 3.59 | 4.1068 | -0.0048 | -0.0004 | 3.8226 | 64.1271 | 3.799 |
| T3 | 3 | 702.5 | 698.9 | 09:43:04 | 6 | 26 | 4.8 | 4.79 | 3.65 | 4.0698 | -0.0039 | -0.0003 | 3.8187 | 68.3635 | 3.8005 |
| T3 | 4 | 702.5 | 698.9 | 09:56:54 | 6.99 | 31.9 | 4.86 | 4.83 | 3.62 | 4.0658 | -0.0037 | -0.0003 | 3.8307 | 69.8275 | 3.8104 |
| T4 | 1 | 770.1 | 766.5 | 14:03:50 | 5 | 29.8 | 9.15 | 9.14 | 7.2 | 8.3207 | -0.0114 | -0.0009 | 7.7345 | 55.9639 | 7.6834 |
| T4 | 2 | 770.1 | 766.5 | 14:17:18 | 4.99 | 31.5 | 8.72 | 8.71 | 7.19 | 8.0114 | -0.0047 | -0.0004 | 7.7264 | 65.3697 | 7.7023 |
| T4 | 3 | 770.1 | 766.5 | 14:32:06 | 7 | 39 | 8.76 | 8.75 | 7.18 | 7.958 | -0.0034 | -0.0003 | 7.7316 | 72.8418 | 7.7096 |
| T4 | 4 | 770.1 | 766.5 | 14:47:10 | 8.01 | 45.6 | 8.81 | 8.79 | 7.09 | 7.9597 | -0.0033 | -0.0003 | 7.7327 | 74.7257 | 7.7124 |
| T5 | 1 | 905 | 901.4 | 10:33:10 | 6 | 37.4 | 10.58 | 6.94 |   | 6.0502 | -0.0114 | -0.0009 | 5.4654 | 55.8793 | 5.414 |
| T5 | 2 | 905 | 901.4 | 10:46:54 | 6 | 27.4 | 6.5 | 6.49 | 5.13 | 5.7376 | -0.0047 | -0.0004 | 5.4654 | 62.9646 | 5.44 |
| T5 | 3 | 905 | 901.4 | 10:59:58 | 7.01 | 32.9 | 6.5 | 6.48 | 5.1 | 5.6987 | -0.0037 | -0.0003 | 5.4622 | 70.3659 | 5.4404 |
| T5 | 4 | 905 | 901.4 | 11:14:10 | 7.99 | 39.4 | 6.54 | 6.52 | 5.13 | 5.7034 | -0.0036 | -0.0003 | 5.4627 | 71.7305 | 5.4428 |
| T6 | 1 | 984.5 | 980.9 | 09:10:20 | 6 | 39.4 | 11.35 | 7.37 |   | 6.4845 | -0.0115 | -0.0009 | 5.8932 | 55.6855 | 5.8428 |
| T6 | 2 | 984.5 | 980.9 | 09:24:24 | 5.99 | 28.6 | 6.93 | 6.92 | 5.48 | 6.1699 | -0.0048 | -0.0004 | 5.8883 | 64.1008 | 5.865 |
| T6 | 3 | 984.5 | 980.9 | 09:37:40 | 7 | 34.1 | 6.92 | 6.91 | 5.43 | 6.1358 | -0.0038 | -0.0003 | 5.8962 | 69.4653 | 5.8744 |
| T6 | 4 | 984.5 | 980.9 | 09:52:02 | 8.01 | 40.6 | 6.97 | 6.95 | 5.54 | 6.1247 | -0.0034 | -0.0003 | 5.8963 | 74.3907 | 5.8752 |
| Closure pressure = where the early and late straight-line parts of the shut-in decay cross. It repeats within 0.02 MPa over cycles 2 to 4 in every test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ISIP (instantaneous shut-in pressure) is about 0.27 MPa higher and drops slightly from cycle to cycle. Closure is used as the stress across the fracture. It is also the lower value, so the slip pressures err on the safe side. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reopening and peak pressures are listed for completeness. See Stress\_model for why they are not used for SHmax. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: ShutIn\_data**

| Shut-in pressure decay, first 300 s of each cycle (MPa at the rod collar) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: ACH-1\_packer\_tests.xlsx, 2 s samples. Column A is seconds after the pump stopped (pump-off sample = 0). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| s after stop | T2 c1 | T2 c2 | T2 c3 | T2 c4 | T3 c1 | T3 c2 | T3 c3 | T3 c4 | T4 c1 | T4 c2 | T4 c3 | T4 c4 | T5 c1 | T5 c2 | T5 c3 |
| 2 | 4.704 | 4.268 | 4.239 | 4.289 | 5.248 | 4.808 | 4.802 | 4.834 | 9.162 | 8.72 | 8.751 | 8.8 | 6.935 | 6.503 | 6.479 |
| 4 | 4.048 | 3.698 | 3.657 | 3.663 | 4.617 | 4.262 | 4.213 | 4.225 | 8.515 | 8.159 | 8.123 | 8.151 | 6.253 | 5.898 | 5.864 |
| 6 | 3.906 | 3.583 | 3.542 | 3.541 | 4.462 | 4.13 | 4.097 | 4.083 | 8.34 | 8.038 | 8.008 | 7.999 | 6.067 | 5.762 | 5.741 |
| 8 | 3.83 | 3.541 | 3.519 | 3.504 | 4.377 | 4.095 | 4.061 | 4.072 | 8.292 | 8.001 | 7.961 | 7.96 | 6.022 | 5.725 | 5.696 |
| 10 | 3.779 | 3.526 | 3.486 | 3.486 | 4.338 | 4.082 | 4.057 | 4.043 | 8.244 | 7.973 | 7.936 | 7.939 | 5.974 | 5.703 | 5.656 |
| 12 | 3.753 | 3.494 | 3.496 | 3.475 | 4.3 | 4.059 | 4.022 | 4.043 | 8.206 | 7.951 | 7.921 | 7.932 | 5.939 | 5.694 | 5.673 |
| 14 | 3.695 | 3.491 | 3.454 | 3.46 | 4.266 | 4.042 | 4.018 | 4.003 | 8.17 | 7.95 | 7.92 | 7.922 | 5.912 | 5.663 | 5.651 |
| 16 | 3.689 | 3.485 | 3.469 | 3.455 | 4.23 | 4.027 | 4.003 | 4.02 | 8.143 | 7.942 | 7.914 | 7.922 | 5.87 | 5.673 | 5.653 |
| 18 | 3.644 | 3.469 | 3.446 | 3.455 | 4.205 | 4.023 | 4.007 | 3.993 | 8.108 | 7.925 | 7.901 | 7.895 | 5.836 | 5.654 | 5.631 |
| 20 | 3.618 | 3.46 | 3.42 | 3.443 | 4.186 | 4.006 | 3.971 | 3.993 | 8.083 | 7.918 | 7.882 | 7.901 | 5.812 | 5.636 | 5.619 |
| 22 | 3.578 | 3.441 | 3.43 | 3.434 | 4.164 | 4.002 | 3.966 | 3.982 | 8.061 | 7.911 | 7.87 | 7.864 | 5.793 | 5.631 | 5.623 |
| 24 | 3.581 | 3.427 | 3.418 | 3.425 | 4.111 | 3.977 | 3.97 | 3.955 | 8.033 | 7.899 | 7.87 | 7.871 | 5.746 | 5.619 | 5.607 |
| 26 | 3.558 | 3.411 | 3.414 | 3.407 | 4.09 | 3.967 | 3.959 | 3.961 | 8.003 | 7.878 | 7.862 | 7.858 | 5.743 | 5.605 | 5.589 |
| 28 | 3.524 | 3.421 | 3.403 | 3.408 | 4.077 | 3.969 | 3.962 | 3.95 | 7.993 | 7.872 | 7.859 | 7.857 | 5.719 | 5.597 | 5.588 |
| 30 | 3.5 | 3.385 | 3.392 | 3.418 | 4.05 | 3.958 | 3.963 | 3.963 | 7.966 | 7.861 | 7.859 | 7.861 | 5.687 | 5.588 | 5.592 |
| 32 | 3.484 | 3.396 | 3.389 | 3.386 | 4.038 | 3.945 | 3.941 | 3.935 | 7.946 | 7.839 | 7.826 | 7.84 | 5.66 | 5.579 | 5.572 |
| 34 | 3.477 | 3.379 | 3.388 | 3.386 | 4.009 | 3.935 | 3.937 | 3.939 | 7.919 | 7.849 | 7.836 | 7.825 | 5.647 | 5.568 | 5.57 |
| 36 | 3.438 | 3.385 | 3.367 | 3.395 | 4.013 | 3.93 | 3.92 | 3.954 | 7.902 | 7.844 | 7.827 | 7.846 | 5.627 | 5.564 | 5.559 |
| 38 | 3.42 | 3.369 | 3.37 | 3.384 | 3.973 | 3.919 | 3.909 | 3.929 | 7.857 | 7.846 | 7.831 | 7.827 | 5.615 | 5.565 | 5.555 |
| 40 | 3.385 | 3.362 | 3.366 | 3.372 | 3.955 | 3.901 | 3.918 | 3.9 | 7.866 | 7.819 | 7.824 | 7.854 | 5.592 | 5.55 | 5.545 |
| 42 | 3.37 | 3.343 | 3.348 | 3.36 | 3.937 | 3.915 | 3.907 | 3.919 | 7.856 | 7.812 | 7.809 | 7.818 | 5.581 | 5.543 | 5.556 |
| 44 | 3.367 | 3.36 | 3.366 | 3.358 | 3.926 | 3.909 | 3.886 | 3.911 | 7.827 | 7.804 | 7.806 | 7.8 | 5.563 | 5.531 | 5.529 |
| 46 | 3.347 | 3.346 | 3.351 | 3.352 | 3.903 | 3.896 | 3.907 | 3.902 | 7.816 | 7.81 | 7.812 | 7.818 | 5.536 | 5.524 | 5.529 |
| 48 | 3.342 | 3.351 | 3.339 | 3.36 | 3.889 | 3.882 | 3.892 | 3.892 | 7.798 | 7.788 | 7.81 | 7.809 | 5.525 | 5.52 | 5.53 |
| 50 | 3.314 | 3.336 | 3.316 | 3.338 | 3.874 | 3.875 | 3.869 | 3.891 | 7.764 | 7.769 | 7.794 | 7.809 | 5.504 | 5.504 | 5.533 |
| 52 | 3.306 | 3.316 | 3.329 | 3.336 | 3.853 | 3.876 | 3.884 | 3.885 | 7.755 | 7.775 | 7.788 | 7.795 | 5.491 | 5.508 | 5.498 |
| 54 | 3.29 | 3.321 | 3.346 | 3.346 | 3.846 | 3.862 | 3.883 | 3.895 | 7.744 | 7.77 | 7.783 | 7.792 | 5.465 | 5.498 | 5.519 |
| 56 | 3.286 | 3.307 | 3.324 | 3.324 | 3.818 | 3.868 | 3.88 | 3.887 | 7.729 | 7.764 | 7.786 | 7.776 | 5.457 | 5.494 | 5.513 |
| 58 | 3.252 | 3.302 | 3.31 | 3.329 | 3.812 | 3.85 | 3.852 | 3.872 | 7.714 | 7.749 | 7.768 | 7.777 | 5.447 | 5.477 | 5.496 |
| 60 | 3.255 | 3.29 | 3.305 | 3.314 | 3.799 | 3.845 | 3.846 | 3.866 | 7.714 | 7.759 | 7.801 | 7.784 | 5.438 | 5.483 | 5.509 |
| 62 | 3.257 | 3.283 | 3.296 | 3.331 | 3.793 | 3.833 | 3.857 | 3.861 | 7.71 | 7.726 | 7.763 | 7.768 | 5.442 | 5.469 | 5.482 |
| 64 | 3.234 | 3.287 | 3.304 | 3.314 | 3.803 | 3.816 | 3.844 | 3.862 | 7.698 | 7.736 | 7.751 | 7.751 | 5.427 | 5.455 | 5.492 |
| 66 | 3.246 | 3.283 | 3.3 | 3.305 | 3.793 | 3.834 | 3.852 | 3.852 | 7.687 | 7.714 | 7.77 | 7.761 | 5.441 | 5.471 | 5.48 |
| 68 | 3.229 | 3.256 | 3.286 | 3.292 | 3.794 | 3.809 | 3.846 | 3.845 | 7.698 | 7.73 | 7.745 | 7.759 | 5.428 | 5.451 | 5.469 |
| 70 | 3.232 | 3.261 | 3.281 | 3.294 | 3.807 | 3.817 | 3.831 | 3.859 | 7.685 | 7.719 | 7.747 | 7.76 | 5.409 | 5.441 | 5.468 |
| 72 | 3.222 | 3.246 | 3.28 | 3.283 | 3.786 | 3.823 | 3.84 | 3.844 | 7.698 | 7.727 | 7.735 | 7.761 | 5.436 | 5.438 | 5.471 |
| 74 | 3.228 | 3.254 | 3.27 | 3.285 | 3.776 | 3.808 | 3.837 | 3.847 | 7.693 | 7.709 | 7.718 | 7.746 | 5.418 | 5.433 | 5.464 |
| 76 | 3.229 | 3.255 | 3.28 | 3.279 | 3.784 | 3.803 | 3.826 | 3.821 | 7.691 | 7.705 | 7.724 | 7.742 | 5.424 | 5.447 | 5.449 |
| 78 | 3.237 | 3.243 | 3.28 | 3.276 | 3.77 | 3.795 | 3.815 | 3.849 | 7.694 | 7.71 | 7.723 | 7.747 | 5.412 | 5.436 | 5.473 |
| 80 | 3.22 | 3.265 | 3.261 | 3.275 | 3.773 | 3.803 | 3.805 | 3.844 | 7.678 | 7.712 | 7.706 | 7.738 | 5.409 | 5.446 | 5.436 |
| 82 | 3.219 | 3.262 | 3.275 | 3.268 | 3.749 | 3.792 | 3.814 | 3.828 | 7.681 | 7.718 | 7.71 | 7.728 | 5.398 | 5.427 | 5.45 |
| 84 | 3.21 | 3.251 | 3.267 | 3.262 | 3.775 | 3.801 | 3.806 | 3.801 | 7.666 | 7.723 | 7.701 | 7.723 | 5.392 | 5.432 | 5.45 |
| 86 | 3.212 | 3.246 | 3.257 | 3.261 | 3.754 | 3.795 | 3.812 | 3.824 | 7.668 | 7.707 | 7.711 | 7.728 | 5.401 | 5.432 | 5.444 |
| 88 | 3.227 | 3.252 | 3.25 | 3.261 | 3.754 | 3.795 | 3.806 | 3.809 | 7.664 | 7.694 | 7.711 | 7.713 | 5.396 | 5.422 | 5.431 |
| 90 | 3.207 | 3.244 | 3.264 | 3.277 | 3.762 | 3.804 | 3.793 | 3.815 | 7.666 | 7.702 | 7.709 | 7.716 | 5.389 | 5.438 | 5.446 |
| 92 | 3.205 | 3.239 | 3.239 | 3.268 | 3.752 | 3.794 | 3.809 | 3.808 | 7.671 | 7.709 | 7.696 | 7.719 | 5.404 | 5.427 | 5.439 |
| 94 | 3.196 | 3.239 | 3.251 | 3.259 | 3.759 | 3.791 | 3.802 | 3.804 | 7.66 | 7.707 | 7.706 | 7.7 | 5.373 | 5.439 | 5.428 |
| 96 | 3.205 | 3.253 | 3.244 | 3.254 | 3.744 | 3.789 | 3.797 | 3.794 | 7.669 | 7.71 | 7.697 | 7.713 | 5.389 | 5.424 | 5.43 |
| 98 | 3.204 | 3.24 | 3.245 | 3.247 | 3.754 | 3.789 | 3.808 | 3.809 | 7.663 | 7.705 | 7.698 | 7.715 | 5.393 | 5.437 | 5.434 |
| 100 | 3.204 | 3.236 | 3.257 | 3.246 | 3.751 | 3.796 | 3.803 | 3.799 | 7.648 | 7.701 | 7.694 | 7.701 | 5.368 | 5.427 | 5.445 |
| 102 | 3.189 | 3.234 | 3.236 | 3.248 | 3.74 | 3.785 | 3.794 | 3.803 | 7.652 | 7.699 | 7.706 | 7.707 | 5.382 | 5.427 | 5.428 |
| 104 | 3.185 | 3.244 | 3.25 | 3.262 | 3.75 | 3.783 | 3.802 | 3.796 | 7.642 | 7.699 | 7.71 | 7.707 | 5.388 | 5.427 | 5.438 |
| 106 | 3.198 | 3.239 | 3.258 | 3.253 | 3.753 | 3.798 | 3.794 | 3.801 | 7.634 | 7.686 | 7.692 | 7.703 | 5.371 | 5.428 | 5.425 |
| 108 | 3.185 | 3.243 | 3.239 | 3.243 | 3.73 | 3.797 | 3.802 | 3.791 | 7.656 | 7.705 | 7.699 | 7.697 | 5.373 | 5.432 | 5.435 |
| 110 | 3.182 | 3.239 | 3.237 | 3.246 | 3.735 | 3.785 | 3.786 | 3.815 | 7.65 | 7.687 | 7.7 | 7.71 | 5.386 | 5.437 | 5.434 |
| 112 | 3.186 | 3.241 | 3.261 | 3.25 | 3.74 | 3.789 | 3.805 | 3.798 | 7.635 | 7.686 | 7.705 | 7.719 | 5.374 | 5.416 | 5.424 |
| 114 | 3.18 | 3.232 | 3.228 | 3.238 | 3.722 | 3.788 | 3.783 | 3.801 | 7.642 | 7.689 | 7.69 | 7.688 | 5.368 | 5.419 | 5.428 |

… (93 more rows and more columns in the original file)

**Sheet: Stress\_model**

| From packer picks to the stress tensor |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Step 1. Pressure at depth | T2 | T3 | T4 | T5 | T6 | How |
| Center, m DF | 601 | 702.5 | 770.1 | 905 | 984.5 | Field log |
| Center, m GL | 597.4 | 698.9 | 766.5 | 901.4 | 980.9 | DF less 3.6 m |
| TVD below GL (m) | 594.635 | 693.205 | 758.593 | 888.744 | 965.274 | Survey sheet |
| Water column in the rods (MPa) | 5.8567 | 6.8217 | 7.4619 | 8.736 | 9.4853 | Rods full to the drill floor, gauge at the drill floor |
| Closure pressure at surface, cycles 2 to 4 (MPa) | 3.253 | 3.8033 | 7.7081 | 5.4411 | 5.8716 | Packer\_picks sheet |
| ISIP at surface, cycles 2 to 4 (MPa) | 3.5254 | 4.0808 | 7.9763 | 5.7132 | 6.1435 | Upper bound |
| Stress across the tested fracture (MPa) | 9.1097 | 10.625 | 15.17 | 14.1771 | 15.3568 | Closure pressure at depth. SHmin for T2, T3, T5, T6. Normal stress on NF-110 for T4. |
| Vertical stress Sv (MPa) | 14.5216 | 17.0653 | 18.7523 | 22.2292 | 24.2073 | Density\_Sv\_Pp sheet |
| Pore pressure Pp (MPa) | 4.3497 | 5.3036 | 5.9349 | 7.1877 | 7.9221 | Density\_Sv\_Pp sheet. Hydrostatic from the static water level. |
| (SHmin - Pp)/(Sv - Pp) | 0.4679 | 0.4524 | n/a | 0.4647 | 0.4565 | Nearly constant, above and below the amphibolite |
| Step 2. SHmin | Value |   |   |   |   | How |
| Stress ratio K = mean of T2, T3, T5, T6 | 0.4604 |   |   |   |   | SHmin = Pp + K x (Sv - Pp) |
| Misfit to each test (MPa) | -0.0768 | 0.0936 |   | -0.0643 | 0.063 | Model less measured |
| Step 3. SHmax from T4 on NF-110 | Value |   |   |   |   | How |
| NF-110 low azimuth, Run 2 re-pick (deg M) | 170 |   |   |   |   | Televiewer picks, Run2\_relog |
| NF-110 height, Run 2 re-pick (mm) | 196 |   |   |   |   | Televiewer picks, Run2\_relog |
| Caliper (mm) | 96.5 |   |   |   |   | Televiewer picks, NF\_run1 |
| Depth GL (m) | 766.43 |   |   |   |   | 770.03 m DF. Inside the T4 interval, 769.6 to 770.6 m DF. |
| Hole inclination (deg) | 14.9029 |   |   |   |   | Survey |
| Hole azimuth (deg T) | 60.6 |   |   |   |   | Survey |
| Tool azimuth (deg M) | 52.284 |   |   |   |   | ATV\_orientation |
| Angle from high side (deg) | 117.716 |   |   |   |   |   |
| Apparent dip to hole axis (deg) | 63.7868 |   |   |   |   | Core alpha at 770.01 m DF is 24 deg; 90 - 24 = 66 |
| Normal, north | -0.9456 |   |   |   |   | Hole frame rotated to true coordinates. See NF\_slip. |
| Normal, east | -0.0604 |   |   |   |   |   |
| Normal, down | -0.3195 |   |   |   |   |   |
| True dip (deg) | 71.3647 |   |   |   |   |   |
| True dip direction (deg T) | 183.653 |   |   |   |   | Within about 10 deg of the SHmax axis, so the stress across NF-110 is mostly SHmax |
| Share of SHmax in the normal stress | 0.8843 |   |   |   |   |   |
| Share of SHmin | 0.0136 |   |   |   |   |   |
| Share of Sv | 0.1021 |   |   |   |   |   |
| SHmin at T4, from step 2 (MPa) | 11.836 |   |   |   |   |   |
| SHmax at T4 (MPa) | 14.8076 |   |   |   |   | Solve: normal stress = share x SHmax + share x SHmin + share x Sv |
| Stress shape phi = (SHmax - SHmin)/(Sv - SHmin) | 0.4296 |   |   |   |   | Held constant with depth: SHmax = SHmin + phi x (Sv - SHmin) |
| Why the usual crack formulas are not used for SHmax | T2 | T3 | T4 | T5 | T6 | How |
| Reopening pressure at surface, cycle 2 (MPa) | 3.1 | 3.59 | 7.19 | 5.13 | 5.48 | First bend in the pump-up line |
| SHmax by reopening = 3 SHmin - Pr - Pp (MPa) | 14.0226 | 16.1598 | n/a | 21.4776 | 23.1831 | Would put SHmax at 95 to 97 % of Sv |
| SHmax by breakdown = 3 SHmin + T - Pb - Pp (MPa) | 16.2726 | 19.5698 | n/a | 24.9276 | 26.2131 | T = 8.9 MPa, Brazilian mean. Would put SHmax above Sv |
| SHmax this report (MPa) | 11.3911 | 13.4455 | 14.8076 | 17.6 | 19.1954 | Step 3 |
| Stress across NF-110 if SHmax were 0.95 Sv (MPa) |   |   | 17.8291 |   |   | T4 measured 15.2 MPa. The reopening answer would need about 2.5 MPa more than that, so T4 rules it out. |
| Reopening fails because the rods and hose store too much water (about 2.7 L per MPa, from the pump-up slope). The crack is already open before the bend shows, so the bend reads close to SHmin. |   |   |   |   |   |   |

**Sheet: Stress\_profile**

| Stress profile over the open hole |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MPa. Depths in m below drill floor (DF) and ground level (GL). Sh = SHmin. |   |   |   |   |   |   |   |   |   |   |   |
| Depth DF (m) | Depth GL (m) | TVD GL (m) | Sv | SHmax | SHmin | Pore pressure | Column of water in full rods | Wellhead pressure that reaches SHmin (MPa) | same (psi) | Over-pressure from full rods alone | Note |
| 325 | 321.4 | 321.29 | 7.471 | 5.6925 | 4.3528 | 1.6923 | 3.1807 | 1.1721 | 170.002 | 1.4884 | Extrapolated above the shallowest good test |
| 350 | 346.4 | 346.254 | 8.1148 | 6.2131 | 4.7805 | 1.9356 | 3.4251 | 1.3554 | 196.588 | 1.4894 | Extrapolated above the shallowest good test |
| 375 | 371.4 | 371.195 | 8.7585 | 6.7335 | 5.208 | 2.1786 | 3.6692 | 1.5388 | 223.178 | 1.4906 | Extrapolated above the shallowest good test |
| 400 | 396.4 | 396.108 | 9.4003 | 7.2524 | 5.6344 | 2.4212 | 3.9131 | 1.7213 | 249.648 | 1.4919 | Extrapolated above the shallowest good test |
| 425 | 421.4 | 420.988 | 10.0412 | 7.7706 | 6.0601 | 2.6634 | 4.1567 | 1.9034 | 276.067 | 1.4933 | Extrapolated above the shallowest good test |
| 450 | 446.4 | 445.827 | 10.6824 | 8.2889 | 6.4857 | 2.905 | 4.3999 | 2.0859 | 302.529 | 1.4948 | Extrapolated above the shallowest good test |
| 475 | 471.4 | 470.619 | 11.3228 | 8.8063 | 6.9106 | 3.1461 | 4.6426 | 2.268 | 328.95 | 1.4965 | Extrapolated above the shallowest good test |
| 500 | 496.4 | 495.357 | 11.9608 | 9.322 | 7.3341 | 3.3865 | 4.8848 | 2.4493 | 355.241 | 1.4983 | Extrapolated above the shallowest good test |
| 515 | 511.4 | 510.172 | 12.3424 | 9.6304 | 7.5874 | 3.5304 | 5.0298 | 2.5576 | 370.95 | 1.4995 | T1, rejected (packer leak). Extrapolated above the shallowest good test |
| 525 | 521.4 | 520.036 | 12.5972 | 9.8362 | 7.7564 | 3.6262 | 5.1264 | 2.63 | 381.451 | 1.5002 | Extrapolated above the shallowest good test |
| 550 | 546.4 | 544.651 | 13.2322 | 10.3494 | 8.1777 | 3.8651 | 5.3674 | 2.8103 | 407.601 | 1.5023 | Extrapolated above the shallowest good test |
| 575 | 571.4 | 569.192 | 13.8655 | 10.861 | 8.5977 | 4.1031 | 5.6076 | 2.99 | 433.669 | 1.5045 | Extrapolated above the shallowest good test |
| 600 | 596.4 | 593.657 | 14.4966 | 11.3708 | 9.0162 | 4.3403 | 5.8471 | 3.1691 | 459.634 | 1.5069 | Extrapolated above the shallowest good test |
| 601 | 597.4 | 594.635 | 14.5216 | 11.3911 | 9.0329 | 4.3497 | 5.8567 | 3.1761 | 460.661 | 1.507 | T2 |
| 625 | 621.4 | 618.045 | 15.1256 | 11.879 | 9.4333 | 4.5765 | 6.0859 | 3.3474 | 485.501 | 1.5094 |   |
| 650 | 646.4 | 642.339 | 15.7523 | 12.3852 | 9.8487 | 4.8117 | 6.3237 | 3.525 | 511.258 | 1.512 |   |
| 675 | 671.4 | 666.572 | 16.377 | 12.8898 | 10.2629 | 5.0461 | 6.561 | 3.7019 | 536.914 | 1.5148 |   |
| 690 | 686.4 | 681.101 | 16.7523 | 13.1928 | 10.5115 | 5.1866 | 6.7032 | 3.8082 | 552.338 | 1.5166 | Top of the interval of interest |
| 700 | 696.4 | 690.784 | 17.0025 | 13.3948 | 10.6771 | 5.2802 | 6.798 | 3.8791 | 562.62 | 1.5178 |   |
| 702.5 | 698.9 | 693.205 | 17.0653 | 13.4455 | 10.7187 | 5.3036 | 6.8217 | 3.897 | 565.207 | 1.5181 | T3 |
| 725 | 721.4 | 714.981 | 17.6273 | 13.8993 | 11.0909 | 5.514 | 7.0349 | 4.056 | 588.275 | 1.5209 |   |
| 750 | 746.4 | 739.164 | 18.2515 | 14.4032 | 11.5043 | 5.7475 | 7.2717 | 4.2326 | 613.891 | 1.5242 |   |
| 770.1 | 766.5 | 758.593 | 18.7523 | 14.8076 | 11.836 | 5.9349 | 7.4619 | 4.3742 | 634.42 | 1.527 | T4, on NF-110 |
| 775 | 771.4 | 763.328 | 18.8746 | 14.9063 | 11.917 | 5.9806 | 7.5082 | 4.4088 | 639.438 | 1.5276 |   |
| 800 | 796.4 | 787.476 | 19.4979 | 15.4094 | 12.3295 | 6.2134 | 7.7446 | 4.5849 | 664.983 | 1.5313 |   |
| 825 | 821.4 | 811.606 | 20.1214 | 15.9125 | 12.742 | 6.4458 | 7.9809 | 4.7611 | 690.546 | 1.5351 |   |
| 835.6 | 832 | 821.835 | 20.3866 | 16.1265 | 12.9173 | 6.5443 | 8.081 | 4.8363 | 701.444 | 1.5367 | Top of amphibolite. No test in the amphibolite; stress there is assumed |
| 850 | 846.4 | 835.726 | 20.7897 | 16.4467 | 13.175 | 6.678 | 8.217 | 4.958 | 719.101 | 1.539 | No test in the amphibolite; stress there is assumed |
| 872.4 | 868.8 | 857.328 | 21.4174 | 16.9451 | 13.5761 | 6.8858 | 8.4285 | 5.1476 | 746.603 | 1.5427 | Base of amphibolite |
| 875 | 871.4 | 859.834 | 21.4823 | 16.9974 | 13.619 | 6.9099 | 8.453 | 5.166 | 749.26 | 1.5432 |   |
| 885 | 881.4 | 869.472 | 21.7309 | 17.198 | 13.7834 | 7.0025 | 8.5474 | 5.236 | 759.425 | 1.5449 | Recommended packer depth |
| 900 | 896.4 | 883.927 | 22.1045 | 17.4994 | 14.0304 | 7.1414 | 8.6889 | 5.3415 | 774.718 | 1.5475 |   |
| 905 | 901.4 | 888.744 | 22.2292 | 17.6 | 14.1128 | 7.1877 | 8.736 | 5.3767 | 779.831 | 1.5484 | T5 |
| 925 | 921.4 | 908.01 | 22.7272 | 18.0017 | 14.4419 | 7.3728 | 8.9247 | 5.5172 | 800.21 | 1.5519 |   |
| 928.5 | 924.9 | 911.38 | 22.8141 | 18.0719 | 14.4995 | 7.4052 | 8.9577 | 5.5418 | 803.771 | 1.5525 | Middle of the loss zone |
| 940 | 936.4 | 922.454 | 23.1001 | 18.3025 | 14.6885 | 7.5116 | 9.0661 | 5.6224 | 815.464 | 1.5545 | Top of the optional plug |
| 950 | 946.4 | 932.079 | 23.3485 | 18.5029 | 14.8527 | 7.6039 | 9.1603 | 5.6924 | 825.615 | 1.5564 |   |
| 951.91 | 948.31 | 933.918 | 23.3958 | 18.5411 | 14.884 | 7.6216 | 9.1783 | 5.7057 | 827.543 | 1.5567 | NF-158 |
| 975 | 971.4 | 956.136 | 23.9712 | 19.0049 | 15.2638 | 7.8346 | 9.3958 | 5.868 | 851.086 | 1.5612 |   |
| 984.5 | 980.9 | 965.274 | 24.2073 | 19.1954 | 15.4198 | 7.9221 | 9.4853 | 5.9345 | 860.732 | 1.5631 | T6 |
| 1000 | 996.4 | 980.182 | 24.5927 | 19.5061 | 15.6743 | 8.0649 | 9.6312 | 6.0431 | 876.472 | 1.5663 |   |
| 1009 | 1005.4 | 988.836 | 24.8167 | 19.6866 | 15.8221 | 8.1478 | 9.7159 | 6.1061 | 885.623 | 1.5682 |   |

(1 chart on this sheet)

**Sheet: NF\_slip**

| Natural fractures below 690 m DF: true orientation, friction and wellhead pressure at slip |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = raw data. Formulas run left to right: pick &gt; hole frame &gt; true orientation &gt; core coating &gt; friction &gt; stress on the fracture &gt; wellhead pressure at slip. Purple = pasted simulation results (sheet Uncertainty). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slip rule: shear = friction x (normal stress - water pressure). Wellhead pressure = water pressure at slip - column of fresh water in full rods. Friction loss in the rods is ignored, which is conservative. A negative value would mean slip before the rods are full; there are none. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RAW | RAW | CALC | RAW | RAW | RAW | RAW | RAW | CALC | CALC | CALC | CALC | CALC | CALC | CALC | CALC |
| ID | Depth GL (m) | Depth DF (m) | Class | Low az (deg M) | Height (mm) | Caliper (mm) | Aperture (mm) | Survey row | Tool row | Hole inc (deg) | Hole az (deg T) | Tool az (deg M) | Gyro minus tool (deg) | Angle from high side (deg) | Apparent dip to hole axis (deg) |
| NF-090 | 702.46 | 706.06 | part-open | 110 | 137 | 96.2 | 1.3 | 71 | 768 | 14.5398 | 61.1508 | 53.236 | 7.9148 | 56.764 | 54.9239 |
| NF-091 | 704.47 | 708.07 | open | 282 | 208 | 96.5 | 3.2 | 71 | 772 | 14.5479 | 61.1106 | 52.976 | 8.1346 | 229.024 | 65.1114 |
| NF-092 | 708.78 | 712.38 | open | 91 | 53 | 96.3 | 3.7 | 71 | 781 | 14.5651 | 61.0244 | 53.032 | 7.9924 | 37.968 | 28.8268 |
| NF-093 | 710.7 | 714.3 | open | 158 | 230 | 96.7 | 2 | 72 | 785 | 14.5728 | 61.014 | 53.06 | 7.954 | 104.94 | 67.1964 |
| NF-094 | 719.04 | 722.64 | open | 189 | 164 | 96.3 | 3.4 | 72 | 802 | 14.6062 | 61.1808 | 52.7 | 8.4808 | 136.3 | 59.5788 |
| NF-095 | 722.44 | 726.04 | open | 89 | 81 | 96 | 2.6 | 73 | 808 | 14.6173 | 61.1024 | 52.936 | 8.1664 | 36.064 | 40.156 |
| NF-096 | 723.49 | 727.09 | part-open | 186 | 281 | 96.4 | 0.7 | 73 | 810 | 14.6205 | 61.0604 | 53.194 | 7.8664 | 132.806 | 71.0649 |
| NF-097 | 724.04 | 727.64 | sealed | 81 | 74 | 96.5 | 1.8 | 73 | 812 | 14.6221 | 61.0384 | 52.984 | 8.0544 | 28.016 | 37.4824 |
| NF-098 | 724.4 | 728 | open | 172 | 234 | 96.1 | 2.9 | 73 | 812 | 14.6232 | 61.024 | 52.84 | 8.184 | 119.16 | 67.6728 |
| NF-099 | 724.92 | 728.52 | sealed | 156 | 44 | 96.1 | 1.4 | 73 | 813 | 14.6248 | 61.0032 | 52.968 | 8.0352 | 103.032 | 24.601 |
| NF-100 | 726.15 | 729.75 | part-open | 92 | 54 | 96 | 1.1 | 73 | 816 | 14.6285 | 60.954 | 52.47 | 8.484 | 39.53 | 29.3578 |
| NF-101 | 726.44 | 730.04 | open | 107 | 68 | 96 | 3.7 | 73 | 816 | 14.6293 | 60.9424 | 52.412 | 8.5304 | 54.588 | 35.3112 |
| NF-102 | 727.96 | 731.56 | open | 295 | 76 | 95.9 | 1.5 | 73 | 819 | 14.6339 | 60.8816 | 52.876 | 8.0056 | 242.124 | 38.3965 |
| NF-103 | 730.05 | 733.65 | part-open | 268 | 179 | 96.2 | 1.3 | 74 | 824 | 14.6405 | 60.7995 | 52.89 | 7.9095 | 215.11 | 61.7451 |
| NF-104 | 731.34 | 734.94 | open | 292 | 213 | 96.3 | 3.4 | 74 | 826 | 14.6534 | 60.7866 | 52.504 | 8.2826 | 239.496 | 65.6717 |
| NF-105 | 734.99 | 738.59 | sealed | 201 | 132 | 96.4 | 1.7 | 74 | 833 | 14.6899 | 60.7501 | 52.808 | 7.9421 | 148.192 | 53.8592 |
| NF-106 | 737.11 | 740.71 | open | 111 | 237 | 95.8 | 3.4 | 74 | 838 | 14.7111 | 60.7289 | 52.922 | 7.8069 | 58.078 | 67.9905 |
| NF-107 | 739.9 | 743.5 | open | 277 | 359 | 96.3 | 2.9 | 74 | 843 | 14.739 | 60.701 | 52.28 | 8.421 | 224.72 | 74.9842 |
| NF-108 | 741.87 | 745.47 | open | 89 | 647 | 96.2 | 2.7 | 75 | 847 | 14.7512 | 60.7561 | 52.974 | 7.7821 | 36.026 | 81.5429 |
| NF-109 | 754.75 | 758.35 | part-open | 290 | 228 | 96.3 | 1.4 | 76 | 873 | 14.8428 | 60.81 | 52.4 | 8.41 | 237.6 | 67.1023 |
| NF-110 | 766.43 | 770.03 | part-open | 169 | 194 | 96.5 | 0.9 | 77 | 896 | 14.9029 | 60.6 | 52.284 | 8.316 | 116.716 | 63.5532 |
| NF-111 | 783.25 | 786.85 | part-open | 78 | 40 | 96.1 | 0.7 | 79 | 930 | 14.996 | 60.2025 | 52 | 8.2025 | 26 | 22.5987 |
| NF-112 | 785.15 | 788.75 | open | 97 | 60 | 95.6 | 3 | 79 | 934 | 15.0112 | 60.1455 | 52.29 | 7.8555 | 44.71 | 32.113 |
| NF-113 | 787.51 | 791.11 | part-open | 153 | 153 | 96.5 | 0.6 | 79 | 939 | 15.0301 | 60.0747 | 52.3 | 7.7747 | 100.7 | 57.7596 |
| NF-114 | 801.97 | 805.57 | part-open | 183 | 193 | 96.5 | 1.3 | 81 | 967 | 15.1358 | 60.2606 | 51.536 | 8.7246 | 131.464 | 63.4349 |
| NF-115 | 810.32 | 813.92 | sealed | 24 | 485 | 95.8 | 0.6 | 82 | 984 | 15.1984 | 60.0936 | 51.856 | 8.2376 | 332.144 | 78.8264 |
| NF-116 | 814.59 | 818.19 | open | 188 | 287 | 95.9 | 3.2 | 82 | 993 | 15.177 | 60.0082 | 52.328 | 7.6802 | 135.672 | 71.5231 |
| NF-117 | 815.69 | 819.29 | part-open | 11 | 1293 | 96.7 | 1.3 | 82 | 995 | 15.1715 | 59.9862 | 51.714 | 8.2722 | 319.286 | 85.723 |
| NF-118 | 820.05 | 823.65 | part-open | 109 | 85 | 96.4 | 0.5 | 83 | 1004 | 15.1503 | 59.9005 | 51.43 | 8.4705 | 57.57 | 41.404 |
| NF-119 | 820.84 | 824.44 | open | 95 | 84 | 96.3 | 2.2 | 83 | 1005 | 15.155 | 59.9084 | 51.7 | 8.2084 | 43.3 | 41.0973 |
| NF-120 | 823.91 | 827.51 | open | 92 | 65 | 95.9 | 2.4 | 83 | 1011 | 15.1735 | 59.9391 | 51.928 | 8.0111 | 40.072 | 34.129 |
| NF-121 | 831.36 | 834.96 | open | 70 | 44 | 96 | 3.9 | 84 | 1026 | 15.2263 | 59.9864 | 35.156 | 24.8304 | 34.844 | 24.6236 |
| NF-122 | 834.27 | 837.87 | open | 69 | 78 | 96.2 | 1.9 | 84 | 1032 | 15.2612 | 59.9573 | 20.328 | 39.6293 | 48.672 | 39.0355 |
| NF-123 | 835.89 | 839.49 | part-open | 138 | 326 | 95.8 | 1.1 | 84 | 1035 | 15.2807 | 59.9411 | 13.94 | 46.0011 | 124.06 | 73.6238 |
| NF-124 | 843.45 | 847.05 | open | 141 | 199 | 96.3 | 2.2 | 85 | 1050 | 15.3231 | 59.8655 | 14.34 | 45.5255 | 126.66 | 64.1768 |
| NF-125 | 845.4 | 849 | part-open | 77 | 26 | 95.9 | 1.4 | 85 | 1054 | 15.3192 | 59.846 | 17.32 | 42.526 | 59.68 | 15.1691 |
| NF-126 | 848.87 | 852.47 | open | 239 | 133 | 95.7 | 3.6 | 85 | 1061 | 15.3123 | 59.8113 | 17.56 | 42.2513 | 221.44 | 54.2631 |
| NF-127 | 849.35 | 852.95 | open | 157 | 243 | 96.2 | 2.1 | 85 | 1062 | 15.3113 | 59.8065 | 18 | 41.8065 | 139 | 68.4021 |
| NF-128 | 850.68 | 854.28 | part-open | 71 | 47 | 96.6 | 0.6 | 86 | 1065 | 15.3114 | 59.8068 | 19.088 | 40.7188 | 51.912 | 25.9449 |
| NF-129 | 851.63 | 855.23 | open | 266 | 149 | 96 | 3.3 | 86 | 1067 | 15.3133 | 59.8163 | 20.982 | 38.8343 | 245.018 | 57.2065 |
| NF-130 | 853.54 | 857.14 | part-open | 92 | 36 | 95.6 | 0.7 | 86 | 1071 | 15.3171 | 59.8354 | 24.512 | 35.3234 | 67.488 | 20.6348 |
| NF-131 | 853.94 | 857.54 | sealed | 318 | 355 | 96 | 1.3 | 86 | 1071 | 15.3179 | 59.8394 | 25.632 | 34.2074 | 292.368 | 74.8679 |
| NF-132 | 854.91 | 858.51 | part-open | 126 | 109 | 95.4 | 1.3 | 86 | 1073 | 15.3198 | 59.8491 | 27.284 | 32.5651 | 98.716 | 48.8066 |
| NF-133 | 855.32 | 858.92 | part-open | 345 | 585 | 96.2 | 1.2 | 86 | 1074 | 15.3206 | 59.8532 | 27.5 | 32.3532 | 317.5 | 80.6616 |
| NF-134 | 855.89 | 859.49 | open | 87 | 66 | 96.4 | 2.6 | 86 | 1075 | 15.3218 | 59.8589 | 27.89 | 31.9689 | 59.11 | 34.3974 |
| NF-135 | 857.86 | 861.46 | part-open | 84 | 60 | 96.4 | 0.5 | 86 | 1079 | 15.3257 | 59.8786 | 26.148 | 33.7306 | 57.852 | 31.8984 |
| NF-136 | 859.17 | 862.77 | part-open | 88 | 61 | 95.9 | 0.6 | 86 | 1082 | 15.3283 | 59.8917 | 23.056 | 36.8357 | 64.944 | 32.4596 |
| NF-137 | 860.66 | 864.26 | open | 46 | 40 | 96.2 | 2.5 | 87 | 1085 | 15.3353 | 59.8736 | 18.476 | 41.3976 | 27.524 | 22.5776 |
| NF-138 | 864.91 | 868.51 | open | 214 | 77 | 96 | 3.1 | 87 | 1093 | 15.3693 | 59.7036 | 14.082 | 45.6216 | 199.918 | 38.7325 |
| NF-139 | 866.98 | 870.58 | part-open | 78 | 78 | 96 | 0.9 | 87 | 1097 | 15.3858 | 59.6208 | 15.984 | 43.6368 | 62.016 | 39.0939 |
| NF-140 | 870.62 | 874.22 | open | 239 | 138 | 95.9 | 2.1 | 88 | 1105 | 15.415 | 59.5124 | 26.428 | 33.0844 | 212.572 | 55.2035 |
| NF-141 | 886.95 | 890.55 | part-open | 286 | 66 | 96.1 | 1.4 | 89 | 1137 | 15.497 | 59.4915 | 50.75 | 8.7415 | 235.25 | 34.4807 |
| NF-142 | 907.48 | 911.08 | part-open | 268 | 79 | 96.1 | 1.4 | 91 | 1178 | 15.5674 | 59.5 | 50.8 | 8.7 | 217.2 | 39.4223 |
| NF-143 | 909.92 | 913.52 | sealed | 265 | 132 | 96 | 1.9 | 91 | 1183 | 15.5796 | 59.5 | 50.48 | 9.02 | 214.52 | 53.9726 |
| NF-144 | 913.04 | 916.64 | part-open | 100 | 51 | 96 | 0.6 | 92 | 1190 | 15.5861 | 59.5 | 50.632 | 8.868 | 49.368 | 27.9795 |

… (32 more rows and more columns in the original file)

**Sheet: Packer\_options**

| Packer settings compared |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Depths in m below drill floor. Packer depth is the bottom of the 1.5 m element. Every fracture between the packer and the base of the open hole sees the test water. |   |   |   |   |   |   |   |
| Option | Packer bottom DF (m) | Base of open section DF (m) | Tests the loss zone (926 to 931 m DF)? | Weakest fracture in the open section | Slips at (MPa, wellhead) | Slips at (psi, wellhead) | Fractures that slip at or below 1.6 / 2.4 MPa |
| A. 690 m, open to TD (current program) | 690 | 1012 | yes | NF-140 at 874.2 m DF | 1.05 | 152.287 | 2 / 11 |
| B. 873 m, open to TD | 873 | 1012 | yes | NF-140 at 874.2 m DF | 1.05 | 152.287 | 1 / 2 |
| C. 690 m, cement plug to 830 m | 690 | 830 | NO | NF-108 at 745.5 m DF | 1.4925 | 216.463 | 1 / 7 |
| RECOMMENDED. 885 m, open to TD, stop at 1.6 MPa | 885 | 1012 | yes | NF-158 at 951.9 m DF | 2.1073 | 305.638 | 0 / 1 |
| Add-on if more margin is wanted. 885 m, plug to 940 m | 885 | 940 | yes | NF-143 at 913.5 m DF | 2.5774 | 373.824 | 0 / 0 |
| Chance that at least one fracture in the open section slips by the end of each step (pasted from the simulation) |   |   |   |   |   |   |   |
| Option | 0.4 MPa (58 psi) | 0.8 MPa (116 psi) | 1.2 MPa (174 psi) | 1.6 MPa (232 psi) | 2.0 MPa (290 psi) | 2.4 MPa (348 psi) |   |
| A. 690 m, open to TD (current program) | 0.084 | 0.271 | 0.6 | 0.894 | 0.993 | 1 |   |
| B. 873 m, open to TD | 0.083 | 0.264 | 0.562 | 0.833 | 0.963 | 0.996 |   |
| C. 690 m, cement plug to 830 m | 0 | 0.016 | 0.167 | 0.6 | 0.94 | 0.999 |   |
| RECOMMENDED. 885 m, open to TD, stop at 1.6 MPa | 0 | 0.001 | 0.009 | 0.076 | 0.335 | 0.741 |   |
| Add-on if more margin is wanted. 885 m, plug to 940 m | 0 | 0 | 0 | 0.002 | 0.041 | 0.279 |   |
| What is in the wall near the recommended seat (m DF) |   |   |   |   |   |   |   |
| Feature | Top | Base | Source | Comment |   |   |   |
| NF-140, slips first | 874.22 | 874.22 | Televiewer and core | 10.8 m above the packer bottom, 9.3 m above the top of the element |   |   |   |
| Packer element | 883.5 | 885 | Recommended | No natural fracture, induced crack or key seat from 874.3 to 890.5 m DF, the longest clean stretch below NF-140 |   |   |   |
| NF-141 | 890.55 | 890.55 | Televiewer and core | First fracture below. Slips at 3.6 MPa |   |   |   |
| DI-14, drilling-induced crack | 892.8 | 897.8 | Televiewer | A packer here could leak past the element |   |   |   |
| HF-3, crack made by test T5 | 904.25 | 905.85 | Televiewer Run 2 | Stays shut below about 5.4 MPa at the wellhead |   |   |   |
| NF-142 | 911.08 | 911.08 | Televiewer and core | Slips at 3.0 MPa |   |   |   |
| DI-15, drilling-induced crack | 912.2 | 918.8 | Televiewer |   |   |   |   |
| Loss zone | 926 | 931 | Well data sheet | Rubble in core 927.3 to 930.1 m DF. Log temperature about 5 C low at 924 m GL |   |   |   |
| NF-158, weakest below the packer | 951.91 | 951.91 | Televiewer and core | 21 m below the loss zone |   |   |   |
| Unpicked joints. The rubble may hold joints that the televiewer could not resolve. Core shows calcite there, no clay. The worst possible orientation of a calcite joint at 928.5 m DF slips at about 1.8 MPa, still above 1.6. This case is not in the percentages above. |   |   |   |   |   |   |   |
| Links behind the packer. Planes fitted through NF-140 and NF-141 meet about 21 to 31 m from the hole, measured along the fractures. NF-140 could get water only if both run that far. The next shortest link, through NF-154 at 945.84 m DF, is also about 50 m in total. |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Uncertainty, Core\_log\_match, Checks)
