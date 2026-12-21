# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ABTS-07\_Signal\_Timing\_Practice.docx

[Open the file](inputs/ABTS-07_Signal_Timing_Practice.docx) · Word document, 39 KB

City of Alder Bend Public Works \| Document ABTS-07 \| Adopted by Council Resolution 2026-04, effective March 1, 2026 \| Replaces ABTS-07 (2013)

#### 1. Purpose

1.1 This practice sets out how interval times, coordination plans and railroad preemption times are computed for City-owned traffic signals. It is used by City staff and by the City's signal contractor, Tri-Rivers Signal & Lighting, Inc. The Manual on Uniform Traffic Control Devices (MUTCD) governs wherever this practice is silent.

1.2 Timing is issued over the stamp of the contractor's traffic engineer on form ABTS-F3.

#### 2. Speeds

2.1 Through phases use the measured 85th percentile speed of the approach, for yellow and for red. Where an approach has no speed study, use the posted speed plus 7 mph.

2.2 Left-turn phases use the posted speed of the approach minus 5 mph for yellow, and 20 mph for red.

2.3 Posted speed means the speed that will be posted on the day the timing goes into the controller.

#### 3. Yellow change and red clearance

3.1 Yellow is computed by the Institute of Transportation Engineers (ITE) kinematic equation, with the grade of the approach. Use ITE's recommended perception-reaction time and deceleration rate. Local values are not substituted. Yellow stays inside the MUTCD range.

3.2 Red clearance is computed by the ITE equation from the clearance distance and the standard vehicle length. No reduction is taken for the start-up delay of conflicting traffic.

3.3 Round yellow and red up, separately, to the next 0.1 second. Use 1.47 to convert mph to feet per second.

3.4 Through phases that end together at a barrier (2 with 6, 4 with 8) carry the same yellow and the same red. Each interval is the longer of the two approaches' own values. Left-turn phases carry their own.

#### 4. Pedestrian intervals

4.1 Pedestrian clearance time is the curb-to-curb crosswalk length divided by 3.5 ft/s. Use 3.0 ft/s where the crosswalk is on a signed school walk route or is regularly used by residents of senior housing or patients of a clinic.

4.2 The flashing DON'T WALK interval equals the full pedestrian clearance time and ends at the start of yellow. The City does not count yellow or red toward it. Round up to the whole second.

4.3 Walk is 7 seconds, or longer where the MUTCD pedestrian interval provisions (Section 4I.06) call for it. Whole seconds.

#### 5. Splits

5.1 For phases other than 2 and 6, the split is the larger of minimum green plus yellow plus red, and

Split = v C / (0.90 s N) + 4.0

where v is the peak-hour volume of the lane group divided by its peak hour factor, C the cycle in seconds, s the saturation flow per lane, N the number of lanes, and 4.0 seconds the lost time per phase. Round up to the whole second. Minimum greens are those in the existing timing.

5.2 The split normally carries the full Walk, flashing DON'T WALK, yellow and red of the pedestrian phase that runs with it. Any phase where it does not is listed for the City with the reason. The pedestrian times themselves are the same in every plan.

5.3 The side-street ring that needs more time sets the barrier. Spare time in the other ring goes to its through phase (4 or 8).

5.4 All time left in the cycle goes to phases 2 and 6, each after its own ring's left turn. They must come out with a volume-to-capacity ratio, v C / (s N (Split - 4.0)), of 0.90 or less, and must carry their own pedestrian times.

#### 6. Cycle and offsets

6.1 The corridor runs one cycle length per plan, matched to the Oregon Department of Transportation (ODOT) signal at OR 99. Use the shortest cycle on offer that will do the job. Long waits on the side streets are the City's most frequent signal complaint.

6.2 Progression is one-way: westbound in the AM plan, eastbound in the PM plan. Phase 6 (AM) or phase 2 (PM) starts its green when a platoon travelling at the posted speed, zone by zone and centerline to centerline, passes between that signal and the start of green at OR 99. No allowance is made for standing queues.

6.3 Round offsets to the nearest whole second.

#### 7. Railroad preemption

7.1 Maximum preemption time is the sum of right-of-way transfer time, queue clearance time and a separation time of 4.0 seconds. It is compared with the warning time from the railroad.

7.2 Right-of-way transfer time is controller delay, plus controller response (0.5 second), plus the worst-case conflicting vehicle or pedestrian service that has to be terminated. Entry minimum green is 2 seconds (diagnostic team, 2019).

7.3 Queue clearance time is the time for the design vehicle to start, 2 + L/20 seconds, plus the time for it to accelerate through the minimum track clearance distance and its own length (Table 1). L is the clear storage distance plus the minimum track clearance distance, in feet, both as the MUTCD defines them. The design vehicle is the longest vehicle in regular use of the crossing. Interpolate in Table 1.

7.4 Track green is at least the queue clearance time, rounded up to the whole second.

**Table 1. Time to accelerate from a stop, level grade (seconds)**

| Distance (ft) | School bus | WB-50 | WB-67 |
|---------------|------------|-------|-------|
| 40            | 4.6        | 6.3   | 6.9   |
| 50            | 5.2        | 7.0   | 7.8   |
| 60            | 5.7        | 7.7   | 8.6   |
| 70            | 6.2        | 8.3   | 9.3   |
| 80            | 6.6        | 8.9   | 10.0  |
| 90            | 7.0        | 9.5   | 10.7  |
| 100           | 7.4        | 10.0  | 11.3  |
| 110           | 7.8        | 10.5  | 11.9  |
| 120           | 8.1        | 11.0  | 12.4  |
| 140           | 8.8        | 11.9  | 13.5  |

#### 8. Records

8.1 The computed schedule, the calculations behind it and any exceptions are kept in the signal file for the life of the timing.

Shirley Castro, Public Works Director

## Applegate\_Existing\_Timing.xlsx

[Open the file](inputs/Applegate_Existing_Timing.xlsx) · Excel workbook, 16 KB

**Sheet: AB-101**

| AB-101  Applegate Avenue at Depot Street |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Controller: Meridian TC-8, dual ring  \|  Printed from controller 06/18/2026 (T. Gordon) |   |   |   |   |   |   |   |   |   |   |   |   |
| Last retimed 10/2014. Coordination hours updated 03/2019. |   |   |   |   |   |   |   |   |   |   |   |   |
| PHASE TIMING |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Movement | Ring | Sequence | Min Green | Passage | Max 1 | Walk | Ped Clear (FDW) | Yellow | Red Clear | Veh Recall | Ped Recall |
| 1 | WB left | 1 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 2 | EB through/right | 1 | - | 12 | 3 | 50 | 4 | 12 | 3.5 | 1 | Soft | Off |
| 3 | NB left | 1 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 4 | SB left/through/right | 1 | - | 7 | 3 | 30 | 4 | 21 | 3.5 | 1 | Off | Off |
| 5 | EB left | 2 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 6 | WB through/right | 2 | - | 12 | 3 | 50 | 4 | 11 | 3.5 | 1 | Soft | Off |
| 8 | NB through/right | 2 | - | 7 | 3 | 30 | 4 | 20 | 3.5 | 1 | Off | Off |
| COORDINATION PLANS (coordinated phases 2+6; splits in seconds include yellow and red) |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Hours (Mon-Fri) | Cycle | Offset | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr |
| 1 AM | 06:45-09:00 | 90 | 38 | 9 | 41 | 10 | 30 | 9 | 41 | - | 40 | None |
| 3 PM | 15:30-18:15 | 110 | 35 | 9 | 60 | 11 | 30 | 9 | 60 | - | 41 | None |
| Other | All other times | Free | - | - | - | - | - | - | - | - | - | - |
| RAILROAD PREEMPT 1 (Depot Street crossing, WSRy MP 2.31) |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Parameter |   | Value |   |   |   |   |   |   |   |   |   |
| 1 | Delay (s) |   | 2 |   |   |   |   |   |   |   |   |   |
| 2 | Entry Min Green (s) |   | 5 |   |   |   |   |   |   |   |   |   |
| 3 | Entry Walk (s) |   | 4 |   |   |   |   |   |   |   |   |   |
| 4 | Entry Ped Clear (s) |   | 255 |   |   |   |   |   |   |   |   |   |
| 5 | Entry Yellow (s) |   | 3 |   |   |   |   |   |   |   |   |   |
| 6 | Entry Red (s) |   | 1 |   |   |   |   |   |   |   |   |   |
| 7 | Track Clear Phases |   | 3+8 |   |   |   |   |   |   |   |   |   |
| 8 | Track Green (s) |   | 10 |   |   |   |   |   |   |   |   |   |
| 9 | Gate-Down Hold |   | Off |   |   |   |   |   |   |   |   |   |
| 10 | Dwell Phases |   | 2+6 (WB left and EB right to Depot held red, blank-out signs on) |   |   |   |   |   |   |   |   |   |
| 11 | Min Dwell (s) |   | 10 |   |   |   |   |   |   |   |   |   |
| 12 | Exit Phases |   | 4+8 |   |   |   |   |   |   |   |   |   |
| Notes: Preempt interconnect tested with railroad 03/2026, operates. Values above have not been touched since install. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AB-102**

| AB-102  Applegate Avenue at 4th Street |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Controller: Meridian TC-8, dual ring  \|  Printed from controller 06/18/2026 (T. Gordon) |   |   |   |   |   |   |   |   |   |   |   |   |
| Last retimed 10/2014. Coordination hours updated 03/2019. |   |   |   |   |   |   |   |   |   |   |   |   |
| PHASE TIMING |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Movement | Ring | Sequence | Min Green | Passage | Max 1 | Walk | Ped Clear (FDW) | Yellow | Red Clear | Veh Recall | Ped Recall |
| 2 | EB left/through/right | 1 | - | 12 | 3 | 50 | 7 | 10 | 3.5 | 1 | Soft | On |
| 4 | SB left/through/right | 1 | - | 7 | 3 | 30 | 7 | 17 | 3 | 1 | Off | On |
| 6 | WB left/through/right | 2 | - | 12 | 3 | 50 | 7 | 10 | 3.5 | 1 | Soft | On |
| 8 | NB left/through/right | 2 | - | 7 | 3 | 30 | 7 | 16 | 3 | 1 | Off | On |
| COORDINATION PLANS (coordinated phases 2+6; splits in seconds include yellow and red) |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Hours (Mon-Fri) | Cycle | Offset | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr |
| 1 AM | 06:45-09:00 | 90 | 41 | - | 62 | - | 28 | - | 62 | - | 28 | None |
| 3 PM | 15:30-18:15 | 110 | 75 | - | 82 | - | 28 | - | 82 | - | 28 | None |
| Other | All other times | Free | - | - | - | - | - | - | - | - | - | - |
| Notes: Pre-timed on side street. No pushbuttons at any corner, walk comes up every cycle. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AB-103**

| AB-103  Applegate Avenue at Maple Street |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Controller: Meridian TC-8, dual ring  \|  Printed from controller 06/18/2026 (T. Gordon) |   |   |   |   |   |   |   |   |   |   |   |   |
| Last retimed 10/2014. Coordination hours updated 03/2019. |   |   |   |   |   |   |   |   |   |   |   |   |
| PHASE TIMING |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Movement | Ring | Sequence | Min Green | Passage | Max 1 | Walk | Ped Clear (FDW) | Yellow | Red Clear | Veh Recall | Ped Recall |
| 1 | WB left | 1 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 2 | EB through/right | 1 | - | 12 | 3 | 50 | 4 | 11 | 3.5 | 1 | Soft | Off |
| 4 | SB left/through/right | 1 | - | 7 | 3 | 30 | 4 | 20 | 3.5 | 1 | Off | Off |
| 5 | EB left | 2 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 6 | WB through/right | 2 | - | 12 | 3 | 50 | 4 | 11 | 3.5 | 1 | Soft | Off |
| 8 | NB left/through/right | 2 | - | 7 | 3 | 30 | 4 | 20 | 3.5 | 1 | Off | Off |
| COORDINATION PLANS (coordinated phases 2+6; splits in seconds include yellow and red) |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Hours (Mon-Fri) | Cycle | Offset | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr |
| 1 AM | 06:45-09:00 | 90 | 5 | 9 | 52 | - | 29 | 9 | 52 | - | 29 | None |
| 3 PM | 15:30-18:15 | 110 | 91 | 9 | 72 | - | 29 | 10 | 71 | - | 29 | None |
| Other | All other times | Free | - | - | - | - | - | - | - | - | - | - |
| Notes: EB left loop replaced 11/2023. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AB-104**

| AB-104  Applegate Avenue at Harding Street |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Controller: Meridian TC-8, dual ring  \|  Printed from controller 06/18/2026 (T. Gordon) |   |   |   |   |   |   |   |   |   |   |   |   |
| Last retimed 10/2014. Coordination hours updated 03/2019. |   |   |   |   |   |   |   |   |   |   |   |   |
| PHASE TIMING |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Movement | Ring | Sequence | Min Green | Passage | Max 1 | Walk | Ped Clear (FDW) | Yellow | Red Clear | Veh Recall | Ped Recall |
| 1 | WB left | 1 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 2 | EB through/right | 1 | - | 12 | 3 | 50 | 4 | 12 | 4 | 1 | Soft | Off |
| 4 | SB left/through/right | 1 | - | 7 | 3 | 30 | 4 | 21 | 3.5 | 1 | Off | Off |
| 5 | EB left | 2 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 6 | WB through/right | 2 | - | 12 | 3 | 50 | 4 | 12 | 4 | 1 | Soft | Off |
| 8 | NB left/through/right | 2 | - | 7 | 3 | 30 | 4 | 20 | 3.5 | 1 | Off | Off |
| COORDINATION PLANS (coordinated phases 2+6; splits in seconds include yellow and red) |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Hours (Mon-Fri) | Cycle | Offset | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr |
| 1 AM | 06:45-09:00 | 90 | 62 | 9 | 51 | - | 30 | 9 | 51 | - | 30 | None |
| 3 PM | 15:30-18:15 | 110 | 11 | 9 | 71 | - | 30 | 11 | 69 | - | 30 | None |
| Other | All other times | Free | - | - | - | - | - | - | - | - | - | - |
| Notes: School flasher on Harding is separate from this controller. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AB-105**

| AB-105  Applegate Avenue at Cloverdale Road |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Controller: Meridian TC-8, dual ring  \|  Printed from controller 06/18/2026 (T. Gordon) |   |   |   |   |   |   |   |   |   |   |   |   |
| Last retimed 10/2014. Coordination hours updated 03/2019. |   |   |   |   |   |   |   |   |   |   |   |   |
| PHASE TIMING |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Movement | Ring | Sequence | Min Green | Passage | Max 1 | Walk | Ped Clear (FDW) | Yellow | Red Clear | Veh Recall | Ped Recall |
| 1 | WB left | 1 | Lead | 5 | 2 | 15 | - | - | 3.5 | 1 | Off | - |
| 2 | EB through/right | 1 | - | 15 | 3 | 50 | 4 | 22 | 4.5 | 1.5 | Soft | Off |
| 3 | NB left | 1 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 4 | SB through/right | 1 | - | 10 | 3 | 30 | 4 | 23 | 4 | 1 | Off | Off |
| 5 | EB left | 2 | Lead | 5 | 2 | 15 | - | - | 3.5 | 1 | Off | - |
| 6 | WB through/right | 2 | - | 15 | 3 | 50 | 4 | 22 | 4.5 | 1.5 | Soft | Off |
| 7 | SB left | 2 | Lead | 5 | 2 | 15 | - | - | 3 | 1 | Off | - |
| 8 | NB through/right | 2 | - | 10 | 3 | 30 | 4 | 24 | 4 | 1 | Off | Off |
| COORDINATION PLANS (coordinated phases 2+6; splits in seconds include yellow and red) |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Hours (Mon-Fri) | Cycle | Offset | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr |
| 1 AM | 06:45-09:00 | 90 | 15 | 10 | 34 | 14 | 32 | 10 | 34 | 9 | 37 | None |
| 3 PM | 15:30-18:15 | 110 | 15 | 15 | 47 | 16 | 32 | 19 | 43 | 11 | 37 | None |
| Other | All other times | Free | - | - | - | - | - | - | - | - | - | - |
| Notes: Phase 7 loop amplifier swapped 02/2025. Loops test good. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AB-106**

| AB-106  Applegate Avenue at Mill Race Drive |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Controller: Meridian TC-8, dual ring  \|  Printed from controller 06/18/2026 (T. Gordon) |   |   |   |   |   |   |   |   |   |   |   |   |
| Last retimed 10/2014. Coordination hours updated 03/2019. |   |   |   |   |   |   |   |   |   |   |   |   |
| PHASE TIMING |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Movement | Ring | Sequence | Min Green | Passage | Max 1 | Walk | Ped Clear (FDW) | Yellow | Red Clear | Veh Recall | Ped Recall |
| 1 | WB left | 1 | Lead | 5 | 2 | 15 | - | - | 3.5 | 1 | Off | - |
| 2 | EB through/right | 1 | - | 15 | 3 | 50 | 4 | 13 | 4.5 | 1.5 | Soft | Off |
| 6 | WB through | 2 | - | 15 | 3 | 50 | - | - | 4.5 | 1.5 | Soft | - |
| 8 | NB left/right | 2 | - | 7 | 3 | 30 | 4 | 20 | 3.5 | 1 | Off | Off |
| COORDINATION PLANS (coordinated phases 2+6; splits in seconds include yellow and red) |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan | Hours (Mon-Fri) | Cycle | Offset | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr |
| 1 AM | 06:45-09:00 | 90 | 15 | 10 | 51 | - | - | - | 61 | - | 29 | None |
| 3 PM | 15:30-18:15 | 110 | 64 | 12 | 69 | - | - | - | 81 | - | 29 | None |
| Other | All other times | Free | - | - | - | - | - | - | - | - | - | - |
| Notes: T intersection, no north leg. Phases 3, 4, 5, 7 not used. |   |   |   |   |   |   |   |   |   |   |   |   |

## Applegate\_Field\_Inventory.xlsx

[Open the file](inputs/Applegate_Field_Inventory.xlsx) · Excel workbook, 12 KB

**Sheet: Signals &amp; Stations**

| Applegate Avenue field inventory, signals AB-101 to AB-106 |   |   |   |   |   |
|---|---|---|---|---|---|
| Tri-Rivers Signal &amp; Lighting, Inc.  \|  Field dates June 9-11 and 17, 2026  \|  T. Gordon |   |   |   |   |   |
| Applegate is stationed west to east from the centerline of OR 99 (0+00). Side streets are stationed south to north. |   |   |   |   |   |
| Signal | Cross street | Station (centerline) | Legs | Cross street posted (mph) | Remarks |
| AB-101 | Depot Street | 11+40 | 4 | 25 | WSRy single track crosses the south leg. Chip trucks to the Alder Bend Fiber yard use Depot all day, both directions. |
| AB-102 | 4th Street | 18+10 | 4 | 20 | Downtown. No left-turn lanes on any approach. |
| AB-103 | Maple Street | 27+60 | 4 | 25 | Grocery on SE corner, apartments NE corner. |
| AB-104 | Harding Street | 41+20 | 4 | 25 | Middle school two blocks south on Harding. |
| AB-105 | Cloverdale Road | 58+90 | 4 | 35 | Full eight-phase. Gas stations on three corners. |
| AB-106 | Mill Race Drive | 76+30 | 3 | 25 | T intersection. No north leg, no crosswalk on the west leg (closed with barricade, signed). |
| Posted speed on Applegate, signs as found June 2026 |   |   |   |   |   |
| From sta | To sta | Posted (mph) |   |   |   |
| 0+00 | 34+00 | 25 |   |   |   |
| 34+00 | 48+00 | 35 |   |   |   |
| 48+00 | East city limit | 45 |   |   |   |

**Sheet: Approaches**

| Lane groups and clearance distances |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Clearance distance is wheeled from the approach stop line, along the movement's path, to the far edge of the last conflicting traffic lane. |   |   |   |   |   |   |   |
| Saturation flow is per lane, from the May 2026 headway samples. Right turns are in with the through movement; there are no right-turn lanes. |   |   |   |   |   |   |   |
| Signal | Cross street | Phase | Lane group | Lanes | Saturation flow (veh/h/ln) | Clearance distance (ft) | Field remark |
| AB-101 | Depot Street | 1 | WB left | 1 | 1700 | 70 |   |
| AB-101 | Depot Street | 2 | EB through/right | 2 | 1800 | 64 |   |
| AB-101 | Depot Street | 3 | NB left | 1 | 1700 | 63 | Path bends around NW corner island nose |
| AB-101 | Depot Street | 4 | SB left/through/right | 1 | 1500 | 92 |   |
| AB-101 | Depot Street | 5 | EB left | 1 | 1700 | 66 |   |
| AB-101 | Depot Street | 6 | WB through/right | 2 | 1800 | 68 |   |
| AB-101 | Depot Street | 8 | NB through/right | 1 | 1750 | 88 |   |
| AB-102 | 4th Street | 2 | EB left/through/right | 2 | 1650 | 58 |   |
| AB-102 | 4th Street | 4 | SB left/through/right | 1 | 1500 | 80 | Stop line faded, measured to what is left of it |
| AB-102 | 4th Street | 6 | WB left/through/right | 2 | 1650 | 60 |   |
| AB-102 | 4th Street | 8 | NB left/through/right | 1 | 1500 | 82 |   |
| AB-103 | Maple Street | 1 | WB left | 1 | 1700 | 62 |   |
| AB-103 | Maple Street | 2 | EB through/right | 2 | 1800 | 62 |   |
| AB-103 | Maple Street | 4 | SB left/through/right | 1 | 1500 | 87 |   |
| AB-103 | Maple Street | 5 | EB left | 1 | 1700 | 64 |   |
| AB-103 | Maple Street | 6 | WB through/right | 2 | 1800 | 61 |   |
| AB-103 | Maple Street | 8 | NB left/through/right | 1 | 1500 | 90 |   |
| AB-104 | Harding Street | 1 | WB left | 1 | 1700 | 73 |   |
| AB-104 | Harding Street | 2 | EB through/right | 2 | 1800 | 70 |   |
| AB-104 | Harding Street | 4 | SB left/through/right | 1 | 1500 | 93 | Stop line set back 8 ft behind crosswalk |
| AB-104 | Harding Street | 5 | EB left | 1 | 1700 | 70 |   |
| AB-104 | Harding Street | 6 | WB through/right | 2 | 1800 | 74 |   |
| AB-104 | Harding Street | 8 | NB left/through/right | 1 | 1500 | 96 |   |
| AB-105 | Cloverdale Road | 1 | WB left | 1 | 1700 | 88 |   |
| AB-105 | Cloverdale Road | 2 | EB through/right | 2 | 1800 | 104 |   |
| AB-105 | Cloverdale Road | 3 | NB left | 1 | 1700 | 89 |   |
| AB-105 | Cloverdale Road | 4 | SB through/right | 2 | 1750 | 109 |   |
| AB-105 | Cloverdale Road | 5 | EB left | 1 | 1700 | 86 |   |
| AB-105 | Cloverdale Road | 6 | WB through/right | 2 | 1800 | 108 | Long downhill approach, trucks on brakes |
| AB-105 | Cloverdale Road | 7 | SB left | 1 | 1700 | 85 |   |
| AB-105 | Cloverdale Road | 8 | NB through/right | 2 | 1750 | 112 |   |
| AB-106 | Mill Race Drive | 1 | WB left | 1 | 1700 | 76 |   |
| AB-106 | Mill Race Drive | 2 | EB through/right | 2 | 1800 | 66 | Uphill approach |
| AB-106 | Mill Race Drive | 6 | WB through | 2 | 1800 | 52 |   |
| AB-106 | Mill Race Drive | 8 | NB left/right | 1 | 1600 | 94 |   |

**Sheet: Grades**

| Profile grades within 200 ft of each signal |   |   |   |   |   |
|---|---|---|---|---|---|
| Percent, from the 2021 pavement survey. Plus is rising in the direction of stationing, minus is falling. |   |   |   |   |   |
| Applegate: west to east. Side streets: south to north. |   |   |   |   |   |
| Signal | Cross street | Applegate, west of signal | Applegate, east of signal | Side street, south of signal | Side street, north of signal |
| AB-101 | Depot Street | 0.4 | 0.9 | -0.6 | 0.3 |
| AB-102 | 4th Street | 0.9 | 1.1 | 0.2 | 0.5 |
| AB-103 | Maple Street | 1.4 | 2.2 | 1.2 | 2.6 |
| AB-104 | Harding Street | 2.4 | 3.1 | -1.5 | -0.8 |
| AB-105 | Cloverdale Road | 3.4 | 4.2 | -3.6 | -1.4 |
| AB-106 | Mill Race Drive | 4.4 | 1.8 | 2.3 | n/a |

**Sheet: Crosswalks**

| Crosswalks by leg |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Length is curb to curb along the crosswalk centerline. Button distance is from the face of curb back to the pushbutton. No medians on any leg. |   |   |   |   |   |   |
| Signal | Cross street | Leg crossed | Length (ft) | Pushbutton behind curb (ft) | Countdown head | Field remark |
| AB-101 | Depot Street | North | 44 | 7 | Yes |   |
| AB-101 | Depot Street | East | 79 | 9 | Yes |   |
| AB-101 | Depot Street | South | 48 | 8 | Yes | Between the intersection and the tracks. |
| AB-101 | Depot Street | West | 82 | 12 | Yes | Button on building side of walk. |
| AB-102 | 4th Street | North | 40 | none | Yes | No pushbutton. |
| AB-102 | 4th Street | East | 64 | none | Yes | No pushbutton. |
| AB-102 | 4th Street | South | 40 | none | Yes | No pushbutton. |
| AB-102 | 4th Street | West | 66 | none | Yes | No pushbutton. Clock shop awning hides the head a bit. |
| AB-103 | Maple Street | North | 42 | 6 | Yes |   |
| AB-103 | Maple Street | East | 77 | 8 | Yes | Applegate Terrace residents (senior apartments, NE corner) cross here to the grocery, steady through the day. Several walkers and one power chair. |
| AB-103 | Maple Street | South | 44 | 7 | Yes |   |
| AB-103 | Maple Street | West | 80 | 7 | Yes | Light use, mostly from the bus stop. |
| AB-104 | Harding Street | North | 46 | 8 | Yes |   |
| AB-104 | Harding Street | East | 80 | 8 | Yes | Not on the walk route. A few students use it anyway after practice. |
| AB-104 | Harding Street | South | 46 | 8 | Yes |   |
| AB-104 | Harding Street | West | 83 | 8 | Yes | Signed school walk route, crossing guard mornings. |
| AB-105 | Cloverdale Road | North | 88 | 8 | Yes |   |
| AB-105 | Cloverdale Road | East | 94 | 16 | Yes | Button is on the signal pole at back of walk. |
| AB-105 | Cloverdale Road | South | 86 | 14 | Yes | Button on separate post behind utility vault. |
| AB-105 | Cloverdale Road | West | 91 | 9 | Yes |   |
| AB-106 | Mill Race Drive | North | no crosswalk | - | - |   |
| AB-106 | Mill Race Drive | East | 80 | 15 | Yes | Button pole behind guardrail. |
| AB-106 | Mill Race Drive | South | 50 | 9 | Yes |   |
| AB-106 | Mill Race Drive | West | no crosswalk | - | - |   |

## Applegate\_Peak\_Hour\_Counts\_May2026.csv

[Open the file](inputs/Applegate_Peak_Hour_Counts_May2026.csv) · CSV table, 1 KB

| signal | cross\_street | count\_date | period | peak\_hour\_start | EBL | EBT | EBR | WBL | WBT | WBR | NBL | NBT | NBR | SBL | SBT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AB-101 | Depot Street | 2026-05-12 | AM | 07:30 | 38 | 512 | 61 | 44 | 948 | 52 | 83 | 96 | 47 | 41 | 118 |
| AB-101 | Depot Street | 2026-05-12 | PM | 16:30 | 62 | 968 | 94 | 58 | 702 | 47 | 79 | 131 | 66 | 57 | 109 |
| AB-102 | 4th Street | 2026-05-12 | AM | 07:30 | 27 | 533 | 34 | 31 | 981 | 40 | 46 | 102 | 33 | 38 | 127 |
| AB-102 | 4th Street | 2026-05-12 | PM | 16:30 | 44 | 1019 | 52 | 43 | 724 | 38 | 51 | 134 | 47 | 46 | 121 |
| AB-103 | Maple Street | 2026-05-13 | AM | 07:30 | 41 | 548 | 29 | 36 | 1047 | 58 | 52 | 88 | 31 | 44 | 97 |
| AB-103 | Maple Street | 2026-05-13 | PM | 16:30 | 72 | 1093 | 57 | 48 | 741 | 51 | 47 | 109 | 53 | 62 | 104 |
| AB-104 | Harding Street | 2026-05-13 | AM | 07:30 | 57 | 561 | 38 | 49 | 1168 | 71 | 68 | 83 | 42 | 47 | 91 |
| AB-104 | Harding Street | 2026-05-13 | PM | 16:30 | 79 | 1151 | 74 | 63 | 802 | 55 | 61 | 97 | 58 | 69 | 94 |
| AB-105 | Cloverdale Road | 2026-05-14 | AM | 07:15 | 58 | 438 | 112 | 67 | 781 | 62 | 155 | 402 | 71 | 49 | 371 |
| AB-105 | Cloverdale Road | 2026-05-14 | PM | 16:30 | 186 | 992 | 174 | 143 | 687 | 58 | 149 | 452 | 94 | 88 | 463 |
| AB-106 | Mill Race Drive | 2026-05-14 | AM | 07:15 | 0 | 486 | 41 | 52 | 846 | 0 | 118 | 0 | 66 | 0 | 0 |
| AB-106 | Mill Race Drive | 2026-05-14 | PM | 16:30 | 0 | 1003 | 127 | 96 | 742 | 0 | 84 | 0 | 77 | 0 | 0 |

… (more columns in the original file)

## Applegate\_Timing\_Schedule.xlsx

[Open the file](inputs/Applegate_Timing_Schedule.xlsx) · Excel workbook, 10 KB

**Sheet: 1 Phase Timing**

| Applegate Avenue Signal Timing Schedule: Phase timing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| City of Alder Bend  \|  Form ABTS-F3  \|  One row per phase. Yellow and red to 0.1 s, all other intervals in whole seconds. |   |   |   |   |   |   |   |   |
| Signal | Cross street | Phase | Movement | Min Green (s) | Walk (s) | Ped Clear FDW (s) | Yellow (s) | Red Clear (s) |
| AB-101 | Depot Street | 1 | WB left |   |   |   |   |   |
| AB-101 | Depot Street | 2 | EB through/right |   |   |   |   |   |
| AB-101 | Depot Street | 3 | NB left |   |   |   |   |   |
| AB-101 | Depot Street | 4 | SB left/through/right |   |   |   |   |   |
| AB-101 | Depot Street | 5 | EB left |   |   |   |   |   |
| AB-101 | Depot Street | 6 | WB through/right |   |   |   |   |   |
| AB-101 | Depot Street | 8 | NB through/right |   |   |   |   |   |
| AB-102 | 4th Street | 2 | EB left/through/right |   |   |   |   |   |
| AB-102 | 4th Street | 4 | SB left/through/right |   |   |   |   |   |
| AB-102 | 4th Street | 6 | WB left/through/right |   |   |   |   |   |
| AB-102 | 4th Street | 8 | NB left/through/right |   |   |   |   |   |
| AB-103 | Maple Street | 1 | WB left |   |   |   |   |   |
| AB-103 | Maple Street | 2 | EB through/right |   |   |   |   |   |
| AB-103 | Maple Street | 4 | SB left/through/right |   |   |   |   |   |
| AB-103 | Maple Street | 5 | EB left |   |   |   |   |   |
| AB-103 | Maple Street | 6 | WB through/right |   |   |   |   |   |
| AB-103 | Maple Street | 8 | NB left/through/right |   |   |   |   |   |
| AB-104 | Harding Street | 1 | WB left |   |   |   |   |   |
| AB-104 | Harding Street | 2 | EB through/right |   |   |   |   |   |
| AB-104 | Harding Street | 4 | SB left/through/right |   |   |   |   |   |
| AB-104 | Harding Street | 5 | EB left |   |   |   |   |   |
| AB-104 | Harding Street | 6 | WB through/right |   |   |   |   |   |
| AB-104 | Harding Street | 8 | NB left/through/right |   |   |   |   |   |
| AB-105 | Cloverdale Road | 1 | WB left |   |   |   |   |   |
| AB-105 | Cloverdale Road | 2 | EB through/right |   |   |   |   |   |
| AB-105 | Cloverdale Road | 3 | NB left |   |   |   |   |   |
| AB-105 | Cloverdale Road | 4 | SB through/right |   |   |   |   |   |
| AB-105 | Cloverdale Road | 5 | EB left |   |   |   |   |   |
| AB-105 | Cloverdale Road | 6 | WB through/right |   |   |   |   |   |
| AB-105 | Cloverdale Road | 7 | SB left |   |   |   |   |   |
| AB-105 | Cloverdale Road | 8 | NB through/right |   |   |   |   |   |
| AB-106 | Mill Race Drive | 1 | WB left |   |   |   |   |   |
| AB-106 | Mill Race Drive | 2 | EB through/right |   |   |   |   |   |
| AB-106 | Mill Race Drive | 6 | WB through |   |   |   |   |   |
| AB-106 | Mill Race Drive | 8 | NB left/right |   |   |   |   |   |

**Sheet: 2 Coordination**

| Applegate Avenue Signal Timing Schedule: Coordination plans |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coordinated phases 2+6. Splits in whole seconds, include yellow and red. Offset as the TC-8 takes it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan 1 AM, Mon-Fri 06:45-09:00 |   |   |   |   |   |   |   |   |   |   |   |   |
| Signal | Cross street | Cycle (s) | Offset (s) | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr phases |
| AB-101 | Depot Street |   |   |   |   |   |   |   |   | - |   |   |
| AB-102 | 4th Street |   |   | - |   | - |   | - |   | - |   |   |
| AB-103 | Maple Street |   |   |   |   | - |   |   |   | - |   |   |
| AB-104 | Harding Street |   |   |   |   | - |   |   |   | - |   |   |
| AB-105 | Cloverdale Road |   |   |   |   |   |   |   |   |   |   |   |
| AB-106 | Mill Race Drive |   |   |   |   | - | - | - |   | - |   |   |
| Plan 3 PM, Mon-Fri 15:30-18:15 |   |   |   |   |   |   |   |   |   |   |   |   |
| Signal | Cross street | Cycle (s) | Offset (s) | Split 1 | Split 2 | Split 3 | Split 4 | Split 5 | Split 6 | Split 7 | Split 8 | Ped Ovr phases |
| AB-101 | Depot Street |   |   |   |   |   |   |   |   | - |   |   |
| AB-102 | 4th Street |   |   | - |   | - |   | - |   | - |   |   |
| AB-103 | Maple Street |   |   |   |   | - |   |   |   | - |   |   |
| AB-104 | Harding Street |   |   |   |   | - |   |   |   | - |   |   |
| AB-105 | Cloverdale Road |   |   |   |   |   |   |   |   |   |   |   |
| AB-106 | Mill Race Drive |   |   |   |   | - | - | - |   | - |   |   |

**Sheet: 3 Rail Preempt AB-101**

| Applegate Avenue Signal Timing Schedule: Railroad preempt 1, AB-101 Depot Street |   |   |   |
|---|---|---|---|
| Values as the TC-8 takes them. |   |   |   |
| Item | Parameter | Value | Remark |
| 1 | Delay (s) |   |   |
| 2 | Entry Min Green (s) |   |   |
| 3 | Entry Walk (s) |   |   |
| 4 | Entry Ped Clear (s) |   |   |
| 5 | Entry Yellow (s) |   |   |
| 6 | Entry Red (s) |   |   |
| 7 | Track Clear Phases |   |   |
| 8 | Track Green (s) |   |   |
| 9 | Gate-Down Hold |   |   |
| 10 | Dwell Phases |   |   |
| 11 | Min Dwell (s) |   |   |
| 12 | Exit Phases |   |   |

**Sheet: Issue block**

- Issue block
- Computed by / date
- Checked by (P.E.) / date
- City acceptance / date
- Date entered in controllers
- Entered by

## Depot\_Street\_Crossing\_Sketch.pdf

[Open the file](inputs/Depot_Street_Crossing_Sketch.pdf) · PDF, 3 KB

```
DEPOT STREET AT WSRy CROSSING, MP 2.31 (AB-101 south leg)
Tri-Rivers Signal & Lighting, Inc.  Measured 06/17/2026, T. Gordon, with WSRy flagger.  Dimensions in feet along street centerline. Not to scale across the street.
Gate stop line (NB)
NB gate
SB gate
Intersection stop line (NB)
WSRy single main, 90 deg.
APPLEGATE AVENUE
NB left  >
NB thru/right  >
<  SB
15.3
4.7
63.0
N
Rails dimensioned at the gauge face. 15.3 ft is gate stop line to south rail, 4.7 ft is rail to rail, 63.0 ft is north rail to intersection stop line.
NB has a left-turn lane and a through/right lane from the gates to Applegate. Both were seen full back to the tracks in the PM peak.
Longest regular vehicle: chip trucks to and from Alder Bend Fiber, WB-67, 73.5 ft overall, about 40 a day. School buses (40 ft) twice a day.
Street is level across the track. DO NOT STOP ON TRACKS signs in place both directions. No signal head before the tracks.
```

## ODOT\_OR99\_Coordination\_Letter.pdf

[Open the file](inputs/ODOT_OR99_Coordination_Letter.pdf) · PDF, 3 KB

```
Oregon Department of Transportation
Region 2 Traffic, Signal Operations
June 29, 2026
File: R2-SO-0626-41
Beverly Drummond, P.E.
Tri-Rivers Signal & Lighting, Inc.
Eugene, Oregon
OR 99 at Applegate Avenue, coordination with City of Alder Bend signals
Ms. Drummond:
You asked what our signal at OR 99 can do for the City's corridor. Both systems keep time from GPS and
use the same master zero at 00:00, so no clock adjustment is needed.
AM peak (06:45-09:00). We run 90 seconds now. OR 99 has room at this hour and we can move to any of
the cycles below if we have your written request ten working days ahead of the change. The westbound
Applegate green would start as follows.
AM cycle (s)
Start of green, westbound Applegate (s after master zero)
90
33
100
37
110
41
120
44
PM peak (15:30-18:15). We run 110 seconds and cannot change it. Eleven signals on OR 99 are tied to it
until our own retiming in spring 2027. The eastbound Applegate green starts 58 seconds after master zero.
A half or double cycle will not work for us here either.
The figures are starts of green as displayed at our signal. All other hours we run free.
Send the request to this office with the plan number, cycle and start date.
Harold Howard
Signal Operations Coordinator
```

## RE\_Applegate\_sign\_work\_this\_summer.eml

[Open the file](inputs/RE_Applegate_sign_work_this_summer.eml) · email, 1 KB

```
From: Monique Edwards <medwards@alderbendpw.org>
To: Beverly Drummond <bdrummond@tririverssignal.com>
Cc: Shirley Castro <scastro@alderbendpw.org>
Date: Tue, 07 Jul 2026 10:26:41 -0700
Subject: RE: Applegate sign work this summer

Hi Beverly,

You asked what we have going on Applegate this summer that your crew should know about. Three things:

1. Street trees at 4th and Maple get trimmed the week of July 20. Opal in your office already has the lane closure times.

2. The state signed Speed Zone Order J9417 on June 24. Applegate from station 48+00 to the east city limit goes from 45 to 40 mph. The 25 and 35 zones to the west stay as they are and no cross streets are in the order. Our sign crew is booked for August 4 and 5.

3. Sidewalk grinding on Mill Race, no effect on the signal.

We still want the new timing in on August 18 so it has settled down before school starts on September 8.

Thanks,
Monique

Monique Edwards
Transportation Program Coordinator
City of Alder Bend Public Works

> On Jul 6, 2026, at 3:12 PM, Beverly Drummond wrote:
>
> Monique, before we retime Applegate, is there any construction, striping
> or sign work planned between OR 99 and Mill Race this summer?
>
> Beverly
```

## Speed\_Study\_Summary\_May2026.pdf

[Open the file](inputs/Speed_Study_Summary_May2026.pdf) · PDF, 4 KB

```
Spot Speed Study Summary
Applegate Avenue and cross streets, Alder Bend, Oregon
Tri-Rivers Signal & Lighting, Inc., job 26-118. Field work May 19-21, 2026. Prepared June 2, 2026 by Carol
McDonald.
Signal
Approach
Station / location
Date
Time
n
Posted
Mean
85th pct
10-mph pace
AB-101
EB Applegate
7+60
5/19
13:30-14:45
107
25
26.1
30
21-30
AB-101
WB Applegate
14+60
5/19
09:40-10:50
136
25
24.3
29
19-28
AB-102
EB Applegate
14+90
5/19
13:30-14:45
130
25
23.1
27
18-27
AB-102
WB Applegate
21+60
5/19
13:30-14:45
107
25
24.1
28
19-28
AB-103
EB Applegate
24+10
5/19
13:30-14:45
107
25
26.3
30
21-30
AB-103
WB Applegate
30+80
5/19
13:10-14:20
130
25
28.3
32
23-32
AB-104
EB Applegate
38+00
5/20
10:15-11:30
110
35
33.3
38
28-37
AB-104
WB Applegate
45+00
5/20
09:40-10:50
107
35
36.3
40
31-40
AB-104
NB Harding
300 ft S of Applegate
5/20
13:30-14:45
124
25
25.6
30
20-29
AB-104
SB Harding
300 ft N of Applegate
5/20
13:10-14:20
123
25
26.3
31
21-30
AB-105
EB Applegate
55+40
5/20
09:40-10:50
123
45
40.6
44
35-44
AB-105
WB Applegate
62+70
5/20
13:10-14:20
108
45
42.1
47
37-46
AB-105
NB Cloverdale
300 ft S of Applegate
5/20
10:15-11:30
125
35
36.3
41
31-40
AB-105
SB Cloverdale
300 ft N of Applegate
5/20
13:30-14:45
106
35
33.1
38
28-37
AB-106
EB Applegate
72+50
5/21
13:10-14:20
135
45
41.6
46
36-45
AB-106
WB Applegate
79+50
5/21
13:10-14:20
134
45
44.1
48
39-48
All speeds in mph. Lidar, unmarked vehicle, dry pavement. Free-flowing vehicles only (headway of 5 seconds or more, not
braking for the signal). Each sample was taken upstream of the stop line at the location shown.
No studies were made on Depot Street, 4th Street, Maple Street or Mill Race Drive. Queues and parking left too few
free-flowing vehicles for a sample of 100.
Posted speeds are those on the signs at the time of the study.
```

## TC-8\_Programming\_Notes.pdf

[Open the file](inputs/TC-8_Programming_Notes.pdf) · PDF, 4 KB

```
Meridian TC-8 Controller
Programming notes, firmware 6.4. Extract: sections 3, 5 and 9
3. Phase timing
Entry
Range
Notes
Min Green, Walk, Ped Clear
0-255 s
Whole seconds. Ped Clear is the flashing DON'T WALK and
ends at the start of yellow.
Yellow
0.0-25.5 s
0.1 s steps
Red Clear
0.0-25.5 s
0.1 s steps
A pedestrian phase runs with the vehicle phase of the same number and can not be separated from it.
5. Coordination
5.1 Cycle and splits. Cycle 30-255 s. Splits are whole seconds and include green, yellow and red. The
splits in each ring must add up to the cycle, and both rings must reach the barrier together.
5.2 Offset. Whole seconds, 0 to cycle minus 1. The offset is the time from master zero to the start of
yellow of the coordinated phases. The coordinated phases end together.
5.3 Plan check. On loading, each split is tested against Min Green + Yellow + Red. It is also tested against
Walk + Ped Clear + Yellow + Red for every phase with a pedestrian phase enabled, unless the phase is
listed under Ped Ovr. A plan that fails either test is rejected and the signal runs free with alarm 41.
5.4 Ped Ovr. Phases listed here may have a split shorter than their pedestrian times. When a pedestrian
call is served the phase times its full Walk and Ped Clear and runs past its split. The coordinator then
works back to the programmed offset by shortening other phases, not below their minimum times. This
normally takes one to three cycles. During those cycles the signal is out of step with its neighbors. With no
pedestrian call the split is used as programmed.
9. Railroad preempt
Entry
Range
Notes
Delay
0-255 s
Time from the preempt input to the start of the sequence
Entry Min Green
0-255 s
A phase already past this time ends at once
Entry Walk
0-255 s
255 = use the phase's own value
Entry Ped Clear
0-255 s
255 = use the phase's own value
Entry Yellow
0.0-25.5 s
Applies to all phases being ended. 25.5 = use the phase's own
value
Entry Red
0.0-25.5 s
Applies to all phases being ended. 25.5 = use the phase's own
value
Track Clear Phases
any two compatible
Phases held green to empty the crossing
Track Green
1-255 s
Fixed time. Starts when the track clear phases turn green, or at the
end of Delay if they are green already
Gate-Down Hold
Off / On
On: Track Green does not end until the gate-down input has
closed. Needs a wired input
Dwell, Min Dwell, Exit
See section 9.6 (not in this extract)
When preempt is entered, a pedestrian phase times the rest of Entry Walk, then Entry Ped Clear, then the
vehicle yellow and red. A vehicle phase times the rest of Entry Min Green, then yellow and red.
```

## WSRy\_Depot\_Street\_Crossing\_Letter.pdf

[Open the file](inputs/WSRy_Depot_Street_Crossing_Letter.pdf) · PDF, 4 KB

```
WILLAMETTE & SIUSLAW RAILWAY
Signals and Communications
June 24, 2026
Tri-Rivers Signal & Lighting, Inc.
Attn: Beverly Drummond, P.E.
Depot Street, Alder Bend, MP 2.31. Warning system data
The following is from our circuit plan 2.31-C and the March 10, 2026 joint test with your Mr. Gordon.
Item
Value
Tracks
1 main, no switching over the crossing
Maximum timetable speed
25 mph
Daily trains
6 to 8, plus a log turn as needed
Warning devices
Flashing lights, two-quadrant gates, constant warning time
predictor
Minimum warning time
20 s
Added clearance time
0 s
Buffer time
5 s
Programmed warning time
25 s
Warning time seen in March test (9 trains)
24 s to 34 s
Interconnection to traffic signal
Simultaneous. Your preempt input drops when the lights begin to
flash.
Gates begin to descend
4 s after lights begin to flash
Gates fully horizontal
14 s after lights begin to flash
On your question about sending the traffic signal its call before the lights start: the predictor has a spare
output and the existing approach circuits are long enough to give up to 12 seconds of advance preemption
time. That is a program change and a half day of testing. We would bill the City about $4,800 and need six
weeks from a signed request. The warning time at the crossing would not change.
More than 12 seconds needs longer approach circuits. Our engineering estimate is $210,000, and 14 to 18
months with material lead times.
A dry contact that closes when both gates are horizontal is available on terminal block TB4 in the
bungalow. It is not wired to anything today.
Dylan Moretti
Manager, Signals and Communications
```
