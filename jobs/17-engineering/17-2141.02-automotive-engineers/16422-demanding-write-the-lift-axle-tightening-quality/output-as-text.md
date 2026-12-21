# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Launch\_review\_memo.docx

[Open the file](output/Launch_review_memo.docx) · Word document, 39 KB

#### LX-13 launch review memo: tightening readiness

To: Launch review, 17 December 2026, 13:00 From: V. Cooper, Quality Manager Ref: QWO-26-0447, QS-TJ-014 rev 0

**Line 4 can start on 25 January, but not yet at full rate.** Five joints can run now and eight can run with conditions. J06 has good bolts for only 44 axles, less than two shifts. Nothing can ship on 28 January until Tri-Rivers accepts a deviation in writing.

##### Already shipped: cannot wait for the review

All 12 axles shipped on 2 December have suspect critical joints: J05 on 12, J11 on 12, J10 on 7 and J06 on 6. SQM-7 7.2 gives us 24 hours to tell Tri-Rivers, so the notice is due by 13 December. B. Torres prepares it and I sign. It should ask for trucks PT-01 to PT-06 to be kept out of use until inspected. The 48 axles in stock are also suspect and stay on hold. Serial numbers are in the workbook, sheet Axle status.

##### Which joints can run

| **Status**         | **Joint**               | **Why, and what has to be true**                                                                                                                                                                                                        |
|--------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Can run            | J03, J07, J08, J12, J14 | Not critical. Ppk 1.50 to 2.14 against 1.33.                                                                                                                                                                                            |
| With conditions    | J01, J02, J04           | Severity 10, but no stored record; Ppk 0.96, 0.75 and 1.07. Move DC-3 to Station 10. J01 and J04 must then show 1.67. J02 cannot, because of the slot step: needs the deviation.                                                        |
|                    | J05                     | One pass leaves the first two nuts on each side at about 121 and 129 kN; the drawing asks for 135. Two passes give about 158 or more. Lab must confirm.                                                                                 |
|                    | J09                     | Loses DC-3 to Station 10. PN-5 gave Ppk 1.60 on the rig; confirm on the line.                                                                                                                                                           |
|                    | J10                     | Spindle 2 has under-tightened since its 13 November re-zero: 246 when it shows 260. Repair and prove it.                                                                                                                                |
|                    | J11                     | Impact wrench Ppk 0.52; 3 of 40 readings under 160. Use a click wrench, read every nut, hold a deviation.                                                                                                                               |
|                    | J13                     | End play all in limits, but Ppk 1.54 against 1.67. Measure every wheel end, hold a deviation.                                                                                                                                           |
| Cannot run at rate | J06                     | Lot F26-1104 has a different topcoat. At correct torque it holds about 162 kN; the drawing asks for 175. The lot is barred. 96 good bolts are left; 8 go to the shipped axles. Also needs the deviation (tension Ppk 1.42 on 12 bolts). |

##### What the review has to decide

| **Decision**              | **Recommendation**                                                                                                                                                                | **Owner**   | **Date** |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|----------|
| 1\. Where DC-3 goes       | Station 10, over the weekend of 19 December. Left on J09, we would need 96 minutes of readings a shift against 60, and J02 would have no inspection at all. Assembly prefers J09. | R. Castillo | 17 Dec   |
| 2\. Order DC-4 (\$31,400) | Yes. It is the plan that closes the J11 deviation. Ordered 17 December, it arrives 25 March.                                                                                      | R. Castillo | 17 Dec   |
| 3\. J06 start             | Start on 25 January. Stop at axle 44 unless the new lot has passed its tension test.                                                                                              | R. Castillo | 17 Dec   |
| 4\. Technician time       | Agree 48 minutes a shift for spindle checks, and an auditor's hour that runs past the end of the shift.                                                                           | R. Castillo | 17 Dec   |

##### Actions

| **Action**                                                                                                                                                                                                                                    | **Owner**             | **Date**                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|-----------------------------|
| Order J06 bolts with the original lubricated topcoat. Five weeks: ordered 14 December they arrive 18 January; ordered at the review, 21 January. Also confirm the J05 nut order: 518 on hand last 2.7 shifts.                                 | B. Torres             | 14 Dec                      |
| Repair and prove DC-1 spindle 2. Load the J05 two-pass program and the J05, J06 and J10 angle limits.                                                                                                                                         | M. Shaw               | 22 Dec                      |
| Move and prove DC-3 (J01, J02, J04). Prove PN-5 on J09 and CW-11 on J11.                                                                                                                                                                      | M. Shaw               | 8 Jan                       |
| Lab: J05 tension after two passes. Gauge studies on DI-08, RT-2 and DW-2. Set audit wrenches to R mode; retrain Y. Jacobs and A. Richards.                                                                                                    | F. Ellis              | 8 Jan                       |
| Deviation request for J02, J06, J11 and J13, with notice of the tool, method and coating changes (SQM-7 3.1, 4.4, 6.1). Last date is 13 January: 10 working days before shipment, allowing for the 18 January holiday.                        | B. Torres             | 8 Jan                       |
| Approve the rework method; correct the 48 stock axles. 26 of them wait for the new J06 bolts.                                                                                                                                                 | M. Smith, R. Castillo | 8 Jan, then as bolts arrive |
| **Drawing requests.** J05: add the second pass to note 4.4. J06: specify the topcoat or friction, and a lot tension test, in note 4.5. J02: allow a finer slot step, so the joint can reach 1.67. Update the PFMEA for J05, J06, J10 and J11. | M. Smith              | 8 Jan                       |
| Tension test on the new J06 lot, 25 bolts, 24 hours.                                                                                                                                                                                          | F. Ellis              | 22 Jan                      |

## QS-TJ-014\_joint\_control\_table.xlsx

[Open the file](output/QS-TJ-014_joint_control_table.xlsx) · Excel workbook, 415 KB

**Sheet: Read me**

| QS-TJ-014 joint control table: how this workbook is laid out |   |   |
|---|---|---|
| LX-13 steerable lift axle, Line 4. Supports QS-TJ-014 rev 0. Quality work order QWO-26-0447. |   |   |
| Sheet | What it holds | Source |
| Joint control table | One row per joint. The limits the standard uses. | Linked to C1 to C9 |
| Shift audit plan | What the auditor reads each shift, with the time check. | C3, C8, D11 |
| Axle status | The 60 November axles, with the suspect joints on each. | D3, D10, C5, C6, C7 |
| C1 Class | Critical or other, from PFMEA severity. | D2; SQM-7 4.1 |
| C2 Capability | Ppk for every joint and tool. | D3, D5, D6, D8; SQM-7 4.2, 5.1 |
| C3 Audit limits | Residual torque limits, with mode and time effects. | D4, C2 |
| C4 Gauge study | GRR% for each wrench on each joint. | D7; SQM-7 6.1 |
| C5, C6, C7 | J05 tension, J06 tension and J10 spindle 2. | D3, D4, D6, D8; drawing notes 4.4, 4.5, 4.6 |
| C8 Tool and time | Where DC-3 goes, station time, technician time, stock. | D9, D11 |
| C9 Tool limits | Controller, spindle check and weekly check limits. | C2, C5, C6, C7 |
| D1 to D11 | The source data, copied so every formula can be followed. | File named at the top of each sheet |
| Conventions |   |   |
| Blue figures are typed from a source file. Black figures are formulas. Yellow cells are limits the standard uses. |   |   |
| Torque in N·m. s = sample standard deviation. P = provisional. GRR = gauge repeatability and reproducibility. SQE = Tri-Rivers supplier quality engineer, Shirley Anderson. |   |   |
| Drawing limits are copied from register rev C and are not changed anywhere in this workbook. |   |   |
| Assumptions, for the signatory to accept or change |   |   |
| 1. Tool scatter for DC-3 on J01, J02 and J04 is taken from J09, and for CW-11 from CW-10 and CW-14. The 25-piece trials replace both. |   |   |
| 2. Residual and installed readings were not paired on the same fasteners. k is a ratio of means, good for setting limits, not for judging one fastener's installed torque. |   |   |
| 3. J05 tension is estimated from residual torque, with the last-tightened leg set equal to the HL-2611 single-leg mean. The second-pass angle gives the same answer within 10 kN. |   |   |
| 4. J06 tension is estimated from angle with the HL-2611 ratio. Lot F26-1104 itself has not been tested. The most favourable reading of the data still puts its mean under 175 kN. |   |   |
| 5. The 1% spindle error limit, the 3 s audit limits and the 4 s angle limits are engineering choices. C9 and C3 show they separate good from bad in the November data. |   |   |
| 6. Spindle checks every shift need about 48 minutes of M. Shaw's time. The files do not say whether he has it. |   |   |
| 7. Removed fasteners are not used again. HL-2611 used each bolt once and no file supports reuse. |   |   |
| 8. RT-2 is taken as the reference. On 25 November it agreed with spindle 1 within 0.1 N·m, and both angle and residual moved only on spindle 2, so the display is wrong, not RT-2. Its calibration certificate is not in the files. |   |   |

**Sheet: Joint control table**

| QS-TJ-014 rev 0: joint control table, LX-13, Line 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Torque in N·m, angle in degrees. Torque and angle limits are linked to the calculation sheets. P = provisional, confirmed at the release step named in the Status column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | Stn | Description | Qty | Drawing requirement | Highest S | Class | Tool and method | Target | Torque accept low | Torque accept high | Angle low | Angle high | Audit low | Audit high | When the reading is taken |
| J01 | 10 | Steering arm to knuckle | 4 | 350 ± 25 | 10 | Critical | DC-3, new program. Bolt heads outboard, no lubricant. Torque and angle stored by serial. | 350 | 329 | 371 | set in trial | set in trial | 343 | 378 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J02 | 10 | Tie-rod end ball stud, slotted nut and cotter pin | 2 | 200 min, then advance to next slot; 320 max | 10 | Critical | DC-3, two new programs: tighten to 210, then advance to the next slot. Never back off. New cotter pin, bend both legs. Final torque stored by serial. | 210 | 202 | 316 | set in trial | set in trial | none | none | DC-3 record at the final advance. Pin checked at Station 20. |
| J03 | 10 | Kingpin draw-key nut | 2 | 75 ± 8 | 8 | Other | PN-1 pneumatic shut-off. Seat the draw key before tightening; check it is not reversed. | 75 | 67 | 83 | none | none | 70.1 | 84.5 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J04 | 10 | Tie-rod tube clamp | 2 | 90 ± 8 | 10 | Critical | DC-3, new program. Clamp slot within 15° of the tube slot. Torque and angle stored by serial. | 90 | 83 | 97 | set in trial | set in trial | 82.9 | 93.4 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J05 | 20 | U-bolt, axle beam to trailing arm seat | 8 | 540 ± 40; 135 kN per leg, all four tight (note 4.4) | 10 | Critical | DC-2, P05. Two passes. Pass 1: all eight nuts in the order 1-2-3-4 each side. Pass 2: all eight again, same order. 16 rundowns stored by serial. | 540 | 506 | 574 | 144 | 200 | 467 | 541 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J06 | 20 | Trailing arm pivot bolt, hanger bracket | 2 | 780 ± 40; 175 kN min after settling, 255 kN max (note 4.5) | 10 | Critical | DC-2, P06. Arm at ride height. Released bolt lots only: check the lot number before loading. Torque and angle stored by serial. | 780 | 748 | 812 | 71 | 89 | 711 | 781 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J07 | 20 | Air spring piston stud nut | 4 | 40 ± 5 | 6 | Other | PN-2 pneumatic shut-off. One run per nut: over-tightening cracks the composite piston. | 40 | 35 | 45 | none | none | 30.6 | 38.1 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J08 | 20 | Shock absorber mounting nut | 4 | 150 ± 15 | 6 | Other | PN-3 pulse tool with shut-off. | 150 | 135 | 165 | none | none | 116 | 139 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J09 | 20 | Lift chamber bracket | 4 | 165 ± 15 | 7 | Other | PN-5 pneumatic shut-off. Start each bolt by hand for three full turns: PN-5 cannot see a crossed thread. | 165 | 150 | 180 | none | none | 155 | 185 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J10 | 30 | Brake spider to axle flange | 16 | 260 ± 20 | 10 | Critical | DC-1, P10, fixture, two spindles. Four pairs per side: 01, 03, 05, 07 with 02, 04, 06, 08. Torque and angle stored by serial. | 260 | 243 | 277 | 35 | 47 | 252 | 286 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J11 | 30 | Brake chamber stud nut | 4 | 180 ± 20 | 10 | Critical | CW-11 click wrench set at 180. One smooth pull to the click, then paint mark. No impact wrench. | 180 | 160 | 200 | none | none | 168 | 209 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J12 | 30 | Steering damper bolt | 2 | 130 ± 15 | 7 | Other | CW-14 click wrench set at 130. One smooth pull to the click, then paint mark. | 130 | 115 | 145 | none | none | 114 | 141 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J13 | 30 | Wheel bearing adjusting nut | 2 | End play 0.025 to 0.127 mm after the jam nut is tight (note 4.7) | 10 | Critical | Hand wrench. Seat at 270 rotating hub; back off one turn; 70 rotating hub; back off 1/3 turn; lock washer and jam nut; measure. | see method | 0.025 mm | 0.127 mm | none | none | end play | end play | At Station 30, after the jam nut is tight. |
| J14 | 30 | Wheel speed sensor bracket screw | 2 | 24 ± 3 | 6 | Other | PN-4 pneumatic shut-off. | 24 | 21 | 27 | none | none | 22.4 | 26.9 | 35 to 90 min after tightening, at the audit bench, before paint. R mode. |
| J05 pass 2: torque 506 to 574, angle 0 to 67 degrees, provisional. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Audit limits for J01, J04, J09 and J11 and all "set in trial" angles are provisional. For tools with no record, "torque accept" is the drawing limit and is held by the weekly tool check band in C9 part 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reaction codes: R1 stop at the station; R2 audit reading out; R3 tool or spindle check out; R4 end play out; R5 slotted nut or pin; R6 an axle with the fault may have shipped: tell the Quality Manager at once. In every case the axle is tagged and held, and nobody re-tightens to clear a low reading. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Shift audit plan**

| Shift audit plan, LX-13, one auditor, one shift |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fits the 60 minutes QA gives LX-13 (Line 4 resource sheet, section 4). Readings at the audit bench, wrench in R mode, 35 to 90 minutes after tightening, before paint. |   |   |   |   |   |   |   |   |   |
| 1. Time budget |   |   |   |   |   |   |   |   |   |
| Item | Readings | How | Minutes | An out-of-limit reading takes more time than the reserve. Containment readings come first; drop the sampled readings on J03, J07, J08, J09, J12 and J14 that shift and record why. Never drop J11. |   |   |   |   |   |
| Standing | 96 | J11, all 4 nuts, every axle, 0.4 min each | 38.4 |   |   |   |   |   |   |
| Sampled | 24 | Other joints, six axles, 0.8 min each | 19.2 | The last axles of the shift reach the bench 35 to 60 minutes after the line stops. The auditor's hour must run on to cover them, or they stay unpainted. The plan assumes the auditor starts about an hour after the line. |   |   |   |   |   |
| Total | 120 |   | 57.6 |   |   |   |   |   |   |
| Available |   | Line 4 resource sheet, fixed through Q1 | 60 | Time is bench reading and logging only. J02 (DC-3 record, pin check) and J13 (dial indicator at Station 30) use no audit time. |   |   |   |   |   |
| Reserve |   | Plan fits | 2.4 |   |   |   |   |   |   |
| 2. Week plan. Axle = build order in the shift. Positions: L roadside, R curbside |   |   |   |   |   |   |   |   |   |
| Read J11 L1, L2, R1, R2 on every axle (1 to 24). On the six marked axles also read the joints shown. All readings on a marked axle in one visit. |   |   |   |   |   |   |   |   |   |
| J12 is read Monday, Wednesday and Friday and J14 Tuesday and Thursday in odd weeks; swap them in even weeks. |   |   |   |   |   |   |   |   |   |
| Axle | J11 | Monday | Tuesday | Wednesday | Thursday | Friday | Extra readings | Minutes | Running total |
| 1 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 1.6 |
| 2 | L1 L2 R1 R2 | J01 L1 R1, J04 L R | J01 L2 R2, J04 L R | J01 L1 R2, J04 L R | J01 L2 R1, J04 L R | J01 L1 R1, J04 L R | 4 | 4.8 | 6.4 |
| 3 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 8 |
| 4 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 9.6 |
| 5 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 11.2 |
| 6 | L1 L2 R1 R2 | J05 L1 L2 R1 R2 | J05 L1 L3 R1 R3 | J05 L1 L2 R1 R2 | J05 L1 L4 R1 R4 | J05 L1 L2 R1 R2 | 4 | 4.8 | 16 |
| 7 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 17.6 |
| 8 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 19.2 |
| 9 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 20.8 |
| 10 | L1 L2 R1 R2 | J06 L R, J10 L01 L02 | J06 L R, J10 L03 L04 | J06 L R, J10 L05 L06 | J06 L R, J10 L07 L08 | J06 L R, J10 R01 R02 | 4 | 4.8 | 25.6 |
| 11 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 27.2 |
| 12 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 28.8 |
| 13 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 30.4 |
| 14 | L1 L2 R1 R2 | J03 L R, J07 L1 R1 | J03 L R, J07 L2 R2 | J03 L R, J07 L1 R2 | J03 L R, J07 L2 R1 | J03 L R, J07 L1 R1 | 4 | 4.8 | 35.2 |
| 15 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 36.8 |
| 16 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 38.4 |
| 17 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 40 |
| 18 | L1 L2 R1 R2 | J08 L1 R1, J09 L1 R1 | J08 L2 R2, J09 L2 R2 | J08 L1 R2, J09 L1 R2 | J08 L2 R1, J09 L2 R1 | J08 L1 R1, J09 L1 R1 | 4 | 4.8 | 44.8 |
| 19 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 46.4 |
| 20 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 48 |
| 21 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 49.6 |
| 22 | L1 L2 R1 R2 | J10 R05 R06, J12 L R | J10 R07 R08, J14 L R | J10 R01 R02, J12 L R | J10 R03 R04, J14 L R | J10 L05 L06, J12 L R | 4 | 4.8 | 54.4 |
| 23 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 56 |
| 24 | L1 L2 R1 R2 |   |   |   |   |   | 0 | 1.6 | 57.6 |
| 3. Readings per shift by joint and what they are for |   |   |   |   |   |   |   |   |   |
| Joint | Readings per shift | Audit limits (N·m) | Wrench | Purpose |   |   |   |   |   |
| J11 | 96 | 168 to 209 | DW-1 | Accepts every nut. The click wrench stores no record (SQM-7 4.3, 4.4). |   |   |   |   |   |
| J01 | 2 | 343 to 378 | DW-2 | Checks settling behind the DC-3 record. |   |   |   |   |   |
| J04 | 2 | 82.9 to 93.4 | DW-3 | Checks settling behind the DC-3 record. |   |   |   |   |   |
| J05 | 4 | 467 to 541 | DW-2 | First-tightened legs every shift: they lose tension if the second pass is missed. |   |   |   |   |   |
| J06 | 2 | 711 to 781 | DW-2 | Checks settling. Tension is judged by angle, not by this reading. |   |   |   |   |   |
| J10 | 4 | 252 to 286 | DW-1 | Two bolts per spindle. A spindle 2 fault like November's moves these readings by about 16 N·m. |   |   |   |   |   |
| J03 | 2 | 70.1 to 84.5 | DW-3 | Only check between weekly tool checks. |   |   |   |   |   |
| J07 | 2 | 30.6 to 38.1 | DW-3 | Only check between weekly tool checks. |   |   |   |   |   |
| J08 | 2 | 116 to 139 | DW-1 | Only check between weekly tool checks. |   |   |   |   |   |
| J09 | 2 | 155 to 185 | DW-1 | Only check between weekly tool checks. |   |   |   |   |   |
| J12 | 2 | 114 to 141 | DW-1 | On its days. |   |   |   |   |   |
| J14 | 2 | 22.4 to 26.9 | DW-3 | On its days. |   |   |   |   |   |

**Sheet: Axle status**

| November axles: what is suspect on each serial number |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 60 axles of the November run. Counts come from the DC log and the calculation sheets. No axle may ship until its suspect joints are corrected and reinspected. |   |   |   |   |   |   |   |   |   |   |
| Axle | Built | Status | Customer unit | Shipped? | J05 run once, legs 1 and 2 | J06 bolts from F26-1104 | J10 bolts, spindle 2 after re-zero | J11 nuts by IW-1 | Suspect joints | Work needed before it may ship |
| LX13-0001 | 2026-11-09 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0002 | 2026-11-09 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0003 | 2026-11-09 | SHIPPED | PT-01 | YES | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0004 | 2026-11-09 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0005 | 2026-11-09 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0006 | 2026-11-10 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0007 | 2026-11-10 | SHIPPED | PT-01 | YES | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0008 | 2026-11-10 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0009 | 2026-11-10 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0010 | 2026-11-10 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0011 | 2026-11-11 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0012 | 2026-11-11 | SHIPPED | PT-02 | YES | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0013 | 2026-11-11 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0014 | 2026-11-11 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0015 | 2026-11-11 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0016 | 2026-11-12 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0017 | 2026-11-12 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0018 | 2026-11-12 | SHIPPED | PT-02 | YES | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0019 | 2026-11-12 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0020 | 2026-11-12 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0021 | 2026-11-13 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0022 | 2026-11-13 | SHIPPED | PT-03 | YES | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0023 | 2026-11-13 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0024 | 2026-11-13 | FINISHED STOCK |   | no | 4 | 0 | 0 | 4 | 2 | J05 second pass. J11 nuts re-run with CW-11. |
| LX13-0025 | 2026-11-13 | FINISHED STOCK |   | no | 4 | 0 | 8 | 4 | 3 | J05 second pass. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0026 | 2026-11-16 | SHIPPED | PT-03 | YES | 4 | 0 | 8 | 4 | 3 | J05 second pass. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0027 | 2026-11-16 | FINISHED STOCK |   | no | 4 | 0 | 8 | 4 | 3 | J05 second pass. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0028 | 2026-11-16 | FINISHED STOCK |   | no | 4 | 0 | 8 | 4 | 3 | J05 second pass. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0029 | 2026-11-16 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0030 | 2026-11-16 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0031 | 2026-11-17 | SHIPPED | PT-04 | YES | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0032 | 2026-11-17 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0033 | 2026-11-17 | SHIPPED | PT-04 | YES | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0034 | 2026-11-17 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0035 | 2026-11-17 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0036 | 2026-11-18 | SHIPPED | PT-05 | YES | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0037 | 2026-11-18 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0038 | 2026-11-18 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0039 | 2026-11-18 | FINISHED STOCK |   | no | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0040 | 2026-11-18 | SHIPPED | PT-05 | YES | 4 | 1 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0041 | 2026-11-19 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0042 | 2026-11-19 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0043 | 2026-11-19 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0044 | 2026-11-19 | SHIPPED | PT-06 | YES | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0045 | 2026-11-19 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0046 | 2026-11-20 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0047 | 2026-11-20 | SHIPPED | PT-06 | YES | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0048 | 2026-11-20 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0049 | 2026-11-20 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0050 | 2026-11-20 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0051 | 2026-11-23 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0052 | 2026-11-23 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0053 | 2026-11-23 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0054 | 2026-11-23 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0055 | 2026-11-23 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0056 | 2026-11-24 | FINISHED STOCK |   | no | 4 | 2 | 8 | 4 | 4 | J05 second pass. J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |
| LX13-0057 | 2026-11-24 | FINISHED STOCK |   | no | 0 | 2 | 8 | 4 | 3 | J06 new bolts. J10 spindle 2 bolts. J11 nuts re-run with CW-11. |

… (19 more rows in the original file)

**Sheet: C1 Class**

| C1. Class of each joint |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rule: SQM-7 clause 4.1. Severity 9 or 10 on the PFMEA makes a joint critical. Occurrence, detection and RPN do not count. |   |   |   |   |   |   |
| Joint | Description | Highest severity | Highest RPN | Class | Ppk required | Note |
| J01 | Steering arm to knuckle | 10 | 80 | Critical | 1.67 |   |
| J02 | Tie-rod end ball stud, slotted nut and cotter pin | 10 | 60 | Critical | 1.67 |   |
| J03 | Kingpin draw-key nut | 8 | 96 | Other | 1.33 | Severity 8, one point under critical. |
| J04 | Tie-rod tube clamp | 10 | 90 | Critical | 1.67 |   |
| J05 | U-bolt, axle beam to trailing arm seat | 10 | 128 | Critical | 1.67 |   |
| J06 | Trailing arm pivot bolt, hanger bracket | 10 | 120 | Critical | 1.67 |   |
| J07 | Air spring piston stud nut | 6 | 180 | Other | 1.33 |   |
| J08 | Shock absorber mounting nut | 6 | 216 | Other | 1.33 |   |
| J09 | Lift chamber bracket | 7 | 252 | Other | 1.33 | Highest RPN on the line, but severity 7. Not critical. |
| J10 | Brake spider to axle flange | 10 | 90 | Critical | 1.67 |   |
| J11 | Brake chamber stud nut | 10 | 80 | Critical | 1.67 |   |
| J12 | Steering damper bolt | 7 | 112 | Other | 1.33 |   |
| J13 | Wheel bearing adjusting nut | 10 | 60 | Critical | 1.67 |   |
| J14 | Wheel speed sensor bracket screw | 6 | 120 | Other | 1.33 |   |
|   | Critical joints | 8 |   |   |   |   |
| QS-TJ-009 rule 2.1 gave DC tools by RPN. That rule would leave J01, J02, J04 and J11, all severity 10, on tools with no record. It is not carried over. |   |   |   |   |   |   |

**Sheet: C2 Capability**

| C2. Initial process capability (Ppk) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ppk = smaller of (mean - low) and (high - mean), divided by 3 s. Required: 1.67 critical (SQM-7 4.2), 1.33 other (SQM-7 5.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | What was measured | Tool | Use at launch? | Data used | n | Mean | s | Low limit | High limit | Ppk | Required | Meets? | Min | Max | Comment |
| J01 | Installed torque | CW-10 | No | RT-2, line, 2026-11-11 | 32 | 353.322 | 7.4902 | 325 | 375 | 0.9647 | 1.67 | NO | 336.9 | 370.5 | Below 1.67, and no stored record. Moves to DC-3. |
| J02 | Final torque after slot advance | CW-12 | No | RT-2, line, 2026-11-11 | 30 | 249.317 | 21.8476 | 200 | 320 | 0.7524 | 1.67 | NO | 215.4 | 291.5 | One cross-hole and six slots give 60° steps. The step sets the spread, so a better tool will not bring this to 1.67. Every nut recorded on DC-3, with deviation. |
| J03 | Installed torque | PN-1 | Yes | RT-2, line, 2026-11-12 | 30 | 75.42 | 1.4464 | 67 | 83 | 1.7469 | 1.33 | YES | 72.3 | 78.1 |   |
| J04 | Installed torque | PN-1 | No | RT-2, line, 2026-11-12 | 30 | 90.9567 | 2.194 | 82 | 98 | 1.0701 | 1.67 | NO | 86.9 | 95.7 | Below 1.67, and no stored record. Moves to DC-3. |
| J05 | Installed torque | DC-2 | Yes | RT-2, rig, 2026-11-25 | 25 | 540.356 | 5.2808 | 500 | 580 | 2.5024 | 1.67 | YES | 530.7 | 550.1 | Torque is capable. It does not prove 135 kN per leg: see C5. |
| J06 | Installed torque | DC-2 | Yes | RT-2, rig, 2026-11-25 | 25 | 778.216 | 4.923 | 740 | 820 | 2.5876 | 1.67 | YES | 770.2 | 791.8 | Torque is capable. It does not prove 175 kN: see C6. |
| J07 | Installed torque | PN-2 | Yes | RT-2, line, 2026-11-12 | 30 | 40.26 | 0.7375 | 35 | 45 | 2.1425 | 1.33 | YES | 38.5 | 41.9 |   |
| J08 | Installed torque | PN-3 | Yes | RT-2, line, 2026-11-17 | 30 | 148.41 | 2.9882 | 135 | 165 | 1.4959 | 1.33 | YES | 140.3 | 153.2 |   |
| J09 | Installed torque | DC-3 | No | RT-2, rig, 2026-11-25 | 25 | 165.232 | 1.1746 | 150 | 180 | 4.1908 | 1.33 | YES | 163.4 | 167.6 | Better than J09 needs. DC-3 is needed on critical joints. |
| J09 | Installed torque | PN-5 | Yes | RT-2, rig, 2026-11-05 | 30 | 166.373 | 2.843 | 150 | 180 | 1.5977 | 1.33 | YES | 160.8 | 172.8 | Meets 1.33 on the rig. Confirm with 25 on the line. |
| J10 | Installed torque, spindle 1 | DC-1 | Yes | RT-2, rig, 2026-11-25 | 25 | 261.684 | 2.6177 | 240 | 280 | 2.3323 | 1.67 | YES | 256.1 | 266.1 |   |
| J10 | Installed torque, spindle 2, before re-zero | DC-1 | After repair | RT-2, rig, 2026-11-06 | 25 | 259.54 | 2.0618 | 240 | 280 | 3.1591 | 1.67 | YES | 254.2 | 263.6 | Shows what spindle 2 does when it reads correctly. |
| J10 | Installed torque, spindle 2, after re-zero | DC-1 | No | RT-2, rig, 2026-11-25 | 25 | 246.012 | 2.2563 | 240 | 280 | 0.8882 | 1.67 | NO | 241.2 | 249.1 | Spindle 2 under-tightens while its display reads 260: see C7. |
| J11 | Installed torque | IW-1 | No | RT-2, line, 2026-11-17 | 40 | 176.61 | 10.7006 | 160 | 200 | 0.5174 | 1.67 | NO | 148.4 | 198.4 | 3 of 40 below 160 N·m. The impact wrench may not be used on J11. |
| J12 | Installed torque | CW-14 | Yes | RT-2, line, 2026-11-18 | 30 | 130.993 | 2.8744 | 115 | 145 | 1.6243 | 1.33 | YES | 123.4 | 137.1 |   |
| J13 | End play (mm) | Hand, DI-08 | Yes | D5, all 120 wheel ends | 120 | 0.0753 | 0.0109 | 0.025 | 0.127 | 1.5374 | 1.67 | NO | 0.045 | 0.107 | All 120 inside limits, but below 1.67. Every wheel end measured and stored, with deviation. |
| J14 | Installed torque | PN-4 | Yes | RT-2, line, 2026-11-18 | 30 | 24.0567 | 0.4732 | 21 | 27 | 2.0733 | 1.33 | YES | 23.4 | 25.2 |   |
| Bolt tension (from C5 and C6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | What was measured | Tool | Use at launch? | Data used | n | Mean | s | Low limit | High limit | Ppk | Required | Meets? | Min | Max | Comment |
| J05 | Estimated leg tension, two passes (kN) | DC-2 | Yes | C5, axles 0057 to 0060 | 32 | 162.112 | 4.1522 | 135 |   | 2.1766 | 1.67 | YES | 152.472 | 169.221 | An estimate from residual torque, not a measured tension. Lab test of the four-nut, two-pass joint required before 25 January. |
| J06 | Measured tension at 24 h (kN) | DC-2 | Yes | HL-2611, 12 bolts, lot F26-0917 | 12 | 203.525 | 6.6898 | 175 |   | 1.4213 | 1.67 | NO | 193.7 | 215.5 | Only 12 bolts, and below 1.67. Every bolt is judged by its angle, with deviation, until 25 bolts show 1.67. |
| Tool scatter used where a joint changes tool at launch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tool | Basis | s | Mean | s as % of mean |   |   |   |   |   |   |   |   |   |   |   |
| DC-3 | J09 study 2026-11-06 (larger of the two) | 1.7148 | 164.672 | 0.0104 |   |   |   |   |   |   |   |   |   |   |   |
| CW-10 | J01 | 7.4902 | 353.322 | 0.0212 |   |   |   |   |   |   |   |   |   |   |   |
| CW-14 | J12 | 2.8744 | 130.993 | 0.0219 |   |   |   |   |   |   |   |   |   |   |   |
| Assumption: CW-11 has not been tried. Its scatter is taken as the larger of the two click wrenches measured. DC-3 scatter on J01, J02 and J04 is taken from J09. Both are to be replaced by the 25-piece trial. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: C3 Audit limits**

| C3. Residual torque audit limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Built only from R-mode readings taken within 1 hour of tightening on joints that were in good condition (column L of D4 Residual). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Audit low = higher of (mean - 3 s) and (k x drawing low). Audit high = lower of (mean + 3 s) and (k x drawing high). Rounded inwards to 1 N·m, or 0.1 N·m where DW-3 is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | Drawing low | Drawing high | Readings used | Residual mean | Residual s | Installed mean, Nov | Installed s, Nov | k = residual / installed | Joint scatter s | Launch tool | Launch target or mean | Launch tool s | Expected residual mean | Expected residual s | Mean - 3 s |
| J01 | 325 | 375 | 32 | 363.872 | 8.97 | 353.322 | 7.4902 | 1.0299 | 4.5781 | DC-3 (new) | 350 | 3.6446 | 360.451 | 5.9201 | 342.691 |
| J03 | 67 | 83 | 32 | 77.2844 | 2.4168 | 75.42 | 1.4464 | 1.0247 | 1.9089 | PN-1 | 75.42 | 1.4464 | 77.2844 | 2.4168 | 70.0341 |
| J04 | 82 | 98 | 32 | 89.0812 | 2.6273 | 90.9567 | 2.194 | 0.9794 | 1.5119 | DC-3 (new) | 90 | 0.9372 | 88.1443 | 1.7687 | 82.8383 |
| J05 | 500 | 580 | 32 | 505.244 | 12.9407 | 541.631 | 4.6253 | 0.9328 | 12.2002 | DC-2, two passes | 541.631 | 4.6253 | 505.244 | 12.9407 | 466.422 |
| J06 | 740 | 820 | 23 | 745.922 | 11.8503 | 780.912 | 4.2543 | 0.9552 | 11.1317 | DC-2 | 780.912 | 4.2543 | 745.922 | 11.8503 | 710.371 |
| J07 | 35 | 45 | 32 | 34.3188 | 1.2691 | 40.26 | 0.7375 | 0.8524 | 1.1025 | PN-2 | 40.26 | 0.7375 | 34.3188 | 1.2691 | 30.5115 |
| J08 | 135 | 165 | 32 | 126.766 | 4.2096 | 148.41 | 2.9882 | 0.8542 | 3.3475 | PN-3 | 148.41 | 2.9882 | 126.766 | 4.2096 | 114.137 |
| J09 | 150 | 180 | 32 | 170.188 | 5.222 | 165.033 | 1.5021 | 1.0312 | 4.987 | PN-5 (new) | 166.373 | 2.843 | 171.569 | 5.7849 | 154.214 |
| J10 | 240 | 280 | 48 | 268.975 | 5.6824 | 260.223 | 2.1953 | 1.0336 | 5.2097 | DC-1 | 260.223 | 2.1953 | 268.975 | 5.6824 | 251.928 |
| J11 | 160 | 200 | 32 | 185.069 | 14.6031 | 176.61 | 10.7006 | 1.0479 | 9.355 | CW-11 (new) | 180 | 3.9497 | 188.621 | 10.2297 | 157.932 |
| J12 | 115 | 145 | 32 | 127.65 | 4.7059 | 130.993 | 2.8744 | 0.9745 | 3.7815 | CW-14 | 130.993 | 2.8744 | 127.65 | 4.7059 | 113.532 |
| J14 | 21 | 27 | 32 | 24.6438 | 0.7691 | 24.0567 | 0.4732 | 1.0244 | 0.5972 | PN-4 | 24.0567 | 0.4732 | 24.6438 | 0.7691 | 22.3363 |
| All |   |   | 391 |   |   |   |   |   |   |   |   |   |   |   |   |
| Why mode and time of reading are fixed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint | R mode, within 1.5 h: n | mean | P mode (peak), within 1.5 h: n | mean | P above R | R mode, 19 h or more: n | mean | 24 h below 1 h |   |   |   |   |   |   |   |
| J01 | 32 | 363.872 | 12 | 401.225 | 0.1027 | 12 | 353.767 | 0.0278 |   |   |   |   |   |   |   |
| J03 | 32 | 77.2844 | 12 | 81.3917 | 0.0531 | 12 | 76.8 | 0.0063 |   |   |   |   |   |   |   |
| J04 | 32 | 89.0812 | 12 | 95.2417 | 0.0692 | 12 | 86.6083 | 0.0278 |   |   |   |   |   |   |   |
| J05 | 32 | 505.244 | 0 | none | none | 0 | none | none |   |   |   |   |   |   |   |
| J06 | 23 | 745.922 | 4 | 837.175 | 0.1223 | 4 | 727.35 | 0.0249 |   |   |   |   |   |   |   |
| J07 | 32 | 34.3188 | 12 | 36.4167 | 0.0611 | 12 | 31.6833 | 0.0768 |   |   |   |   |   |   |   |
| J08 | 32 | 126.766 | 12 | 133.1 | 0.05 | 12 | 113.767 | 0.1025 |   |   |   |   |   |   |   |
| J09 | 32 | 170.188 | 12 | 183.508 | 0.0783 | 12 | 168.433 | 0.0103 |   |   |   |   |   |   |   |
| J10 | 48 | 268.975 | 16 | 287.712 | 0.0697 | 8 | 263.7 | 0.0196 |   |   |   |   |   |   |   |
| J11 | 32 | 185.069 | 12 | 194.983 | 0.0536 | 12 | 175.275 | 0.0529 |   |   |   |   |   |   |   |
| J12 | 32 | 127.65 | 12 | 139.683 | 0.0943 | 12 | 125.45 | 0.0172 |   |   |   |   |   |   |   |
| J14 | 32 | 24.6438 | 12 | 26.3917 | 0.0709 | 12 | 24.15 | 0.02 |   |   |   |   |   |   |   |
| All |   |   | 138 |   |   | 138 |   |   |   |   |   |   |   |   |   |
| P-mode readings were all taken by one auditor. They run 5 to 12% high and would hide low joints. Readings a day old run up to about 10% low. Both are left out of the limits. "none" = no readings of that kind on a joint in good condition. The "All" row counts every reading, in or out of condition. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The limits come from readings at 36 to 60 minutes. Between 60 and 90 minutes there are no readings in the file; the wider window is the paint limit on the resource sheet. J02 cannot be read (cotter pin fitted). J13 is judged by end play. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: C4 Gauge study**

| C4. Audit wrench study GS-26-31, average and range method |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| GRR% = 6 x GRR / drawing tolerance. SQM-7 6.1: up to 10% acceptable; 10 to 30% with the supplier quality engineer's agreement; over 30% not acceptable. |   |   |   |   |   |   |   |   |   |
| Wrench | Average range | EV = R x 0.5908 | Avg Y. Jacobs | Avg A. Richards | Avg M. Shaw | Appraiser diff. | AV | GRR (1 s) | Method |
| DW-1 | 1.81 | 1.0693 | 170.65 | 171.497 | 171.467 | 0.8467 | 0.3975 | 1.1409 | Constants for 3 trials (0.5908) and 3 appraisers (0.5231); 10 levels. |
| DW-2 | 3.8 | 2.245 | 512.233 | 513.707 | 514.497 | 2.2633 | 1.1107 | 2.5048 |   |
| DW-3 | 0.359 | 0.2121 | 46.0093 | 46.1363 | 46.2103 | 0.201 | 0.0978 | 0.2335 |   |
| Joint | Drawing tolerance (total) | Wrench under QS-TJ-009 | GRR% | Result | Wrench in QS-TJ-014 | GRR% | Result | Reading range covered? | Comment |
| J01 | 50 | DW-2 | 0.3006 | Not acceptable | DW-2 | 0.3006 | Not acceptable | YES | Just over 30%. DW-2 may not accept J01. DC-3 accepts J01; the DW-2 reading is a check on the process only. Study to be repeated at 320 to 400 N·m. |
| J03 | 16 | DW-1 | 0.4278 | Not acceptable | DW-3 | 0.0876 | Acceptable | YES | DW-1 covers the size but not the tolerance. |
| J04 | 16 | DW-1 | 0.4278 | Not acceptable | DW-3 | 0.0876 | Acceptable | YES | DW-1 covers the size but not the tolerance. |
| J05 | 80 | DW-2 | 0.1879 | With SQE agreement | DW-2 | 0.1879 | With SQE agreement | YES |   |
| J06 | 80 | DW-2 | 0.1879 | With SQE agreement | DW-2 | 0.1879 | With SQE agreement | YES |   |
| J07 | 10 | DW-1 | 0.6845 | Not acceptable | DW-3 | 0.1401 | With SQE agreement | YES | Below the 60 N·m bottom of DW-1. DW-3 only. |
| J08 | 30 | DW-1 | 0.2282 | With SQE agreement | DW-1 | 0.2282 | With SQE agreement | YES |   |
| J09 | 30 | DW-1 | 0.2282 | With SQE agreement | DW-1 | 0.2282 | With SQE agreement | YES |   |
| J10 | 40 | DW-1 | 0.1711 | With SQE agreement | DW-1 | 0.1711 | With SQE agreement | YES |   |
| J11 | 40 | DW-1 | 0.1711 | With SQE agreement | DW-1 | 0.1711 | With SQE agreement | YES |   |
| J12 | 30 | DW-1 | 0.2282 | With SQE agreement | DW-1 | 0.2282 | With SQE agreement | YES |   |
| J14 | 6 | DW-1 | 1.1409 | Not acceptable | DW-3 | 0.2335 | With SQE agreement | YES | Below the 60 N·m bottom of DW-1. DW-3 only. |
| No repeatability study is in the files for dial indicator DI-08 (J13), transducer RT-2 or the DC tools, and no calibration certificate for RT-2. SQM-7 6.1 asks for a study on every device used for acceptance. |   |   |   |   |   |   |   |   |   |

**Sheet: C5 J05 tension**

| C5. U-bolt J05: bolt tension after one pass and after two |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Drawing note 4.4: with all four nuts tightened, each leg shall carry at least 135 kN. |   |   |   |   |   |   |   |
| Step 1. Tension per N·m of residual torque |   |   |   |   |   |   |   |
| Mean tension, leg tightened singly (HL-2611, 8 legs) | 163.963 | kN |   |   |   |   |   |
| Mean residual on leg 4, single pass (last nut tightened, so not disturbed) | 511.01 | N·m |   |   |   |   |   |
| Tension per N·m of residual | 0.3209 | kN per N·m |   |   |   |   |   |
| Residual that equals 135 kN | 420.745 | N·m |   |   |   |   |   |
| Step 2. Leg tension after one pass (R mode, within 1 h) |   |   |   |   |   |   |   |
| Leg, in tightening order | Residual mean | Residual s | n | Est. tension (kN) | 135 kN met? | Legs at or above 135 kN | Comment |
| Leg 1 | 376.61 | 10.879 | 10 | 120.839 | NO | 0 | Tightening the later nuts closes the seat and slackens the first two. |
| Leg 2 | 400.51 | 15.9456 | 10 | 128.507 | NO | 2 |   |
| Leg 3 | 486.57 | 18.1685 | 10 | 156.121 | YES | 10 |   |
| Leg 4 | 511.01 | 9.4987 | 10 | 163.963 | YES | 10 |   |
| Step 3. Leg tension after two passes (axles 0057 to 0060) |   |   |   |   |   |   |   |
| Leg, in tightening order | Residual mean | Residual s | n | Est. tension (kN) | 135 kN met? | Legs at or above 135 kN | Comment |
| Leg 1 | 492.938 | 14.815 | 8 | 158.164 | YES | 8 | The second pass brings every leg back to about the single-leg figure. |
| Leg 2 | 505.975 | 9.0218 | 8 | 162.347 | YES | 8 |   |
| Leg 3 | 509.575 | 9.861 | 8 | 163.502 | YES | 8 |   |
| Leg 4 | 512.487 | 9.4022 | 8 | 164.437 | YES | 8 |   |
| All two-pass legs together |   |   |   |   |   |   |   |
|   | n | Mean (kN) | s (kN) | Min (kN) | Max (kN) | Ppk against 135 |   |
| Two passes, all legs | 32 | 162.112 | 4.1522 | 152.472 | 169.221 | 2.1766 |   |
| Leg 1 alone, the lowest | 8 | 158.164 | 4.7536 |   |   | 1.6243 | Just under 1.67 on eight values. One more reason for the lab test. |
| Cross-check from the second-pass angle |   |   |   |   |   |   |   |
| Leg | Mean 2nd-pass angle | s | Max | Tension regained (kN) | One pass + regained (kN) | Two-pass est. (kN) | Comment |
| Leg 1 | 47.55 | 4.9016 | 55.9 | 36.9259 | 157.765 | 158.164 | Tension per degree = 164 kN / (first-pass angle x 540/440). The first 100 N·m is not in the recorded angle. Both routes agree within 10 kN. |
| Leg 2 | 32.3 | 3.4143 | 37.6 | 25.0832 | 153.591 | 162.347 |   |
| Leg 3 | 8.15 | 1.942 | 10.7 | 6.329 | 162.45 | 163.502 |   |
| Leg 4 | 3.525 | 0.8763 | 4.5 | 2.7374 | 166.7 | 164.437 |   |
| First-pass angle, mean (100 to 540 N·m) | 172.037 |   |   |   |   |   |   |
| First-pass angle, s | 7.0207 |   |   |   |   |   |   |
| kN per degree | 0.7766 |   |   |   |   |   |   |
| What this means |   |   |   |   |   |   |   |
| One pass does not meet drawing note 4.4 on the first two nuts of each side. Every axle run once is affected (Axle status sheet). The launch method is two passes in the marked order. HL-2611 tested each leg alone, so its 164 kN does not cover the four-nut joint. The lab must measure tension on the … |   |   |   |   |   |   |   |

**Sheet: C6 J06 tension**

| C6. Pivot bolt J06: bolt tension from angle, by bolt lot |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Drawing note 4.5: 175 kN minimum in service after settling, 255 kN maximum at any time. |   |   |   |   |   |   |   |
| Step 1. What HL-2611 gives (12 bolts, lot F26-0917) |   |   |   |   |   |   |   |
| Bolt | Tension per degree (kN/deg), final / angle | Kept after 24 h |   |   |   |   |   |
| P01 | 2.7386 | 0.9435 |   |   |   |   | If the bolt turns less for the same torque, friction took the torque and the bolt stretched less. Final tension is close to 2.73 kN per degree counted from 150 N·m. |
| P02 | 2.7119 | 0.9355 |   |   |   |   |   |
| P03 | 2.737 | 0.9386 |   |   |   |   |   |
| P04 | 2.73 | 0.9371 |   |   |   |   |   |
| P05 | 2.7479 | 0.9372 |   |   |   |   |   |
| P06 | 2.7351 | 0.9326 |   |   |   |   |   |
| P07 | 2.7057 | 0.9463 |   |   |   |   |   |
| P08 | 2.7444 | 0.9343 |   |   |   |   |   |
| P09 | 2.7003 | 0.9342 |   |   |   |   |   |
| P10 | 2.737 | 0.9445 |   |   |   |   |   |
| P11 | 2.7294 | 0.9412 |   |   |   |   |   |
| P12 | 2.7295 | 0.9449 |   |   |   |   |   |
| Mean | 2.7289 | 0.9392 |   |   |   |   |   |
| Lowest | 2.7003 | 0.9326 |   |   |   |   |   |
| Highest | 2.7479 | 0.9463 |   |   |   |   |   |
| Step 2. November bolts by lot |   |   |   |   |   |   |   |
| Lot | n | Torque mean | Angle mean | Angle s | Angle min | Angle max |   |
| F26-0917 | 68 | 780.912 | 79.9618 | 2.3942 | 75.1 | 85.3 | Finish on cert: lubricated topcoat |
| F26-1104 | 52 | 781.21 | 63.0808 | 1.9319 | 58.5 | 66.9 | Finish on cert: sealer topcoat, new coater at supplier (D9) |
| Estimated tension (kN) | At final, mean | After settling, mean | After settling, lowest | After settling, highest | 175 kN met on the mean? | Bolts below 175 kN | Comment |
| F26-0917 | 218.207 | 204.932 | 192.472 | 218.613 | YES | 0 |   |
| F26-1104 | 172.141 | 161.668 | 149.928 | 171.457 | NO | 52 | Every F26-1104 bolt is estimated below the drawing minimum, at correct torque and with an OK on the tool. |
| F26-1104, most favourable case | 180.729 | 169.734 |   |   | NO |   | Assumes the new coating still gives lot F26-0917 tension at 150 N·m, then adds the measured slope. The mean is still under 175 kN. |
| Lab bolt | (Final - 150 N·m tension) / angle |   |   |   |   |   |   |
| P01 | 2.2026 |   |   |   |   |   |   |
| P02 | 2.2038 |   |   |   |   |   |   |
| P03 | 2.2083 |   |   |   |   |   |   |
| P04 | 2.199 |   |   |   |   |   |   |
| P05 | 2.2179 |   |   |   |   |   |   |
| P06 | 2.2052 |   |   |   |   |   |   |
| P07 | 2.1958 |   |   |   |   |   |   |
| P08 | 2.2086 |   |   |   |   |   |   |
| P09 | 2.1864 |   |   |   |   |   |   |
| P10 | 2.2062 |   |   |   |   |   |   |
| P11 | 2.2016 |   |   |   |   |   |   |
| P12 | 2.1997 |   |   |   |   |   |   |
| At the top drawing torque, 820 N·m |   | 169.959 |   |   | NO |   | Raising torque inside the drawing does not rescue lot F26-1104. |
| Step 3. Angle limits for program P06 |   |   |   |   |   |   |   |
|   | Low | High |   |   |   |   | How |
| Mean -/+ 4 s, lot F26-0917 | 70.3849 | 89.5386 |   |   |   |   | 4 s because every bolt is judged: 3 s would stop the line for good bolts. |
| Needed for the drawing, worst lab bolt | 69.4945 | 92.7996 |   |   |   |   | 175 kN after settling and 255 kN at final, using the lowest and highest lab ratios. |
| ANGLE LIMITS, 150 N·m to final | 71 | 89 |   |   |   |   | Controller limits are 0 to 999 today, so the tool has never judged angle. |
| F26-0917 bolts the limits would reject | 0 | 0 |   |   |   |   |   |
| F26-1104 bolts the limits would reject | 52 | 0 |   |   |   |   |   |
| Step 4. Good bolts left |   |   |   |   |   |   |   |
| F26-0917 on hand, 2026-12-09 | 96 |   |   |   |   |   | Received 176, 12 to lab, 68 fitted in November |
| Less bolts for the shipped axles | 8 |   |   |   |   |   | Bolts from F26-1104 on axles at Tri-Rivers |
| Left for production | 88 |   |   |   |   |   |   |
| Axles that covers (2 per axle) | 44 |   |   |   |   |   |   |
| Shifts at 24 axles | 1.8333 |   |   |   |   |   | Stock axles also need bolts: see next line |
| F26-1104 bolts on stock axles | 44 |   |   |   |   |   | These wait for the replacement lot |

**Sheet: C7 J10 spindle 2**

| C7. Brake spider J10: DC-1 spindle 2 reads high after the 13 November re-zero |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Three separate sources agree: transducer RT-2, rundown angle and residual torque. |   |   |   |   |   |   |   |
| The event |   |   |   |   |   |   |   |
| 13 November 13:45, axle LX13-0025, J10 L02 | E07 socket slip, spindle re-zeroed, bolt rerun (D3, record 49349) |   |   |   |   |   |   |
| First record after the re-zero | 49350 |   |   |   |   |   |   |
| 1. Transducer RT-2 against the tool display (10 or more rundowns, rig) |   |   |   |   |   |   |   |
| Study | n | RT-2 mean | Display mean | Display minus RT-2 | Ppk by RT-2 | Limit +/- (C9) | Comment |
| Spindle 1, 6 Nov | 25 | 260.552 | 260.3 | -0.252 | 2.7972 | 2.6 |   |
| Spindle 1, 25 Nov | 25 | 261.684 | 261.58 | -0.104 | 2.3323 | 2.6 |   |
| Spindle 2, 25 Nov | 25 | 246.012 | 260.66 | 14.648 | 0.8882 | 2.6 | Spindle 2 puts in this much less than it shows. |
| Spindle 2, 6 Nov | 25 | 259.54 | 260.224 | 0.684 | 3.1591 | 2.6 |   |
| 2. Rundown angle, DC log |   |   |   |   |   |   |   |
| Group | n | Torque shown, mean | Angle mean | Angle s | Lowest | Highest | Comment |
| Spindle 1, all axles | 480 | 260.235 | 41.0631 | 1.5478 | 36.4 | 45.1 |   |
| Spindle 2, before the re-zero | 192 | 260.191 | 41.0562 | 1.5963 | 35.5 | 44.8 |   |
| Spindle 2, after the re-zero | 288 | 260.246 | 38.1434 | 1.5795 | 33.7 | 42.2 | Same torque on the display, about 3 degrees less turn. |
| In condition (first two rows) | 672 | 260.223 | 41.0612 | 1.5606 | 35.5 | 45.1 |   |
| 3. Residual torque (R mode, within 1 h) |   |   |   |   |   |   |   |
| Group | n | Residual mean | Residual s |   |   |   |   |
| In condition | 48 | 268.975 | 5.6824 |   |   |   |   |
| Spindle 2 after the re-zero | 16 | 252.9 | 5.1443 |   |   |   |   |
| 4. Bolts affected |   |   |   |   |   |   |   |
| Bolts run on spindle 2 after the re-zero | 288 |   |   |   |   |   |   |
| Mean torque, corrected for the offset | 245.598 |   |   |   |   |   |   |
| Lowest, corrected | 239.052 |   |   |   |   |   |   |
| Bolts estimated under 240 N·m | 2 |   |   |   |   |   | Most bolts are probably just inside 240. The joint is suspect because the process is not capable (Ppk under 1.67) and single values cannot be proved. |
| 5. The check that would have caught it: average angle per spindle, per axle (8 bolts) |   |   |   |   |   |   |   |
| Low limit: mean - 3 s / √8 | 39.5 |   |   |   |   |   |   |
| High limit: mean + 3 s / √8 | 42.7 |   |   |   |   |   |   |
| Axles flagged, spindle 2, 0025 to 0060 | 36 |   |   |   |   |   | Every bad axle flagged, no good axle flagged. The data was already in the controller. |
| Axles flagged, all others | 0 |   |   |   |   |   |   |
| Axle | Spindle 1 angle | In limits? | Spindle 2 angle | In limits? |   |   |   |
| LX13-0001 | 40.5875 | in | 41.9125 | in |   |   |   |
| LX13-0002 | 41.4 | in | 41.6125 | in |   |   |   |
| LX13-0003 | 41.15 | in | 40.9125 | in |   |   |   |
| LX13-0004 | 40.6375 | in | 41.3375 | in |   |   |   |
| LX13-0005 | 41.175 | in | 42.1375 | in |   |   |   |
| LX13-0006 | 41.2 | in | 41.175 | in |   |   |   |
| LX13-0007 | 41.9875 | in | 40.5625 | in |   |   |   |
| LX13-0008 | 41.25 | in | 40.9875 | in |   |   |   |
| LX13-0009 | 41.55 | in | 41.35 | in |   |   |   |
| LX13-0010 | 41.05 | in | 41.25 | in |   |   |   |
| LX13-0011 | 40.75 | in | 41.4625 | in |   |   |   |
| LX13-0012 | 41.3 | in | 40.55 | in |   |   |   |
| LX13-0013 | 41 | in | 41.2 | in |   |   |   |
| LX13-0014 | 41.3875 | in | 39.9375 | in |   |   |   |
| LX13-0015 | 41.0375 | in | 40.9125 | in |   |   |   |
| LX13-0016 | 40.5875 | in | 41.075 | in |   |   |   |
| LX13-0017 | 41.2625 | in | 40.55 | in |   |   |   |
| LX13-0018 | 40.9125 | in | 39.775 | in |   |   |   |
| LX13-0019 | 41.175 | in | 41.075 | in |   |   |   |
| LX13-0020 | 40.525 | in | 42.025 | in |   |   |   |
| LX13-0021 | 40.1625 | in | 40.775 | in |   |   |   |
| LX13-0022 | 40.4125 | in | 41.075 | in |   |   |   |
| LX13-0023 | 42.0625 | in | 40.8375 | in |   |   |   |
| LX13-0024 | 40.025 | in | 40.8625 | in |   |   |   |
| LX13-0025 | 40.525 | in | 37.975 | OUT |   |   |   |
| LX13-0026 | 41.075 | in | 37.7375 | OUT |   |   |   |
| LX13-0027 | 41.1125 | in | 37.9625 | OUT |   |   |   |
| LX13-0028 | 41.675 | in | 38.425 | OUT |   |   |   |

… (32 more rows in the original file)

**Sheet: C8 Tool and time**

| C8. Where DC-3 goes, station time, technician time and fasteners on hand |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Times and ranges from the Line 4 resource sheet, 2026-12-10. |   |   |   |   |   |   |   |
| 1. Which station gets DC-3? Critical joints without a DC tool: J01 (4), J02 (2), J04 (2), J11 (4) |   |   |   |   |   |   |   |
| DC-3 at | Critical joints it covers | Fasteners left to read on every axle | Minutes per shift at 0.4 | Left of 60 min for all other audits | Fits in 60 min? | J02 inspected? | Result |
| Station 20, J09 (November, and Assembly's preference) | None | 10 | 96 | -36 | NO | No | Not possible. J01, J04 and J11 need 96 minutes, and J02 cannot be read once the cotter pin is in. |
| Station 30, J11 | J11 | 6 | 57.6 | 2.4 | YES | No | Not possible. J02 has no record and no inspection. |
| Station 10, J01 J02 J04 | J01, J02, J04 | 4 | 38.4 | 21.6 | YES | Yes | Chosen. Only J11 is left to read on every axle. J09 goes to PN-5 (C2, meets 1.33). |
| 2. Station time per axle after the changes |   |   |   |   |   |   |   |
| Change | Fasteners | Before (min) | After (min) | Added (min) | Open time (min) | Left (min) | Comment |
| Station 10: J01 from CW-10 to DC-3 | 4 | 1.4 | 0.6 | -0.8 |   |   |   |
| Station 10: J02 from CW-12 to DC-3 | 2 | 0.7 | 0.3 | -0.4 |   |   | Slot advance taken as part of the November work; to be timed in the trial. |
| Station 10: J04 from PN-1 to DC-3 | 2 | 0.3 | 0.3 | 0 | 1.2 | 2.4 |   |
| Station 20: J05 second pass on DC-2 | 8 | 0 | 1.6 | 1.6 |   |   | Uses most of Station 20 open time. CW-11 could not go to J09 as well: it would need another 0.8 min. |
| Station 20: J09 from DC-3 to PN-5 | 4 | 0.6 | 0.6 | 0 | 2 | 0.4 |   |
| Station 30: J11 from IW-1 to CW-11 | 4 | 0.6 | 1.4 | 0.8 | 1.5 | 0.7 | Assumes the impact wrench runs at the pneumatic tool time. |
| 3. Tool technician time (M. Shaw) |   |   |   |   |   |   |   |
| Check | Spindles or tools | Minutes each | Times per week | Minutes per week |   |   | Comment |
| Spindle check each shift: DC-1 sp. 1, DC-1 sp. 2, DC-2, DC-3 | 4 | 12 | 5 | 240 |   |   | 48 minutes a shift. To be agreed by R. Castillo and M. Shaw: the resource sheet gives a time per spindle but not how many he can do. |
| Weekly check: PN-1, PN-2, PN-3, PN-4, PN-5, CW-11, CW-14 | 7 | 12 | 1 | 84 |   |   | Time taken as the same as a spindle check (assumption). |
| 4. Fasteners on hand against launch rate |   |   |   |   |   |   |   |
| Lot | Joint | On hand | Per axle | Axles covered | Shifts covered |   | Comment |
| F26-0844 | J01 | 652 | 4 | 163 | 6.7917 |   |   |
| F26-0981 | J02 | 377 | 2 | 188 | 7.8333 |   |   |
| F26-0875 | J03, J04 | 1248 | 4 | 312 | 13 |   |   |
| F26-0861 | J05 | 518 | 8 | 64 | 2.6667 |   | Runs out in the third shift. No later receipt is in the log: confirm the open order. |
| F26-0917 | J06 | 96 | 2 | 48 | 2 |   | Before setting bolts aside for the shipped axles: see C6. Lot F26-1104 is not counted. |
| F26-0966 | J07 | 1755 | 4 | 438 | 18.25 |   |   |
| F26-0930 | J08 | 1752 | 4 | 438 | 18.25 |   |   |
| F26-0822 | J09 | 944 | 4 | 236 | 9.8333 |   |   |
| F26-0840 | J10 | 3011 | 16 | 188 | 7.8333 |   |   |
| F26-0931 | J11 | 1356 | 4 | 339 | 14.125 |   |   |
| F26-0952 | J12 | 378 | 2 | 189 | 7.875 |   |   |
| F26-0953 | J14 | 877 | 2 | 438 | 18.25 |   |   |

… (12 more sheets in the original file: C9 Tool limits, D1 Register, D2 PFMEA, D3 DC log, D4 Residual, D5 End play, D6 RT-2 readings, D7 Gauge study, D8 Lab HL-2611, D9 Receipts, D10 Units, D11 Line 4)

## QS-TJ-014\_rev0.docx

[Open the file](output/QS-TJ-014_rev0.docx) · Word document, 47 KB

#### QS-TJ-014 Threaded joint control, LX-13 steerable lift axle, Line 4

| **Rev** | **Date**     | **Change**                                                                    | **By**       |
|---------|--------------|-------------------------------------------------------------------------------|--------------|
| 0       | At signature | First issue. Covers joints J01 to J14. QS-TJ-009 does not apply to the LX-13. | At signature |

##### Find your part

| **You are**                                 | **What you do**                                  | **If a result is out**                   |
|---------------------------------------------|--------------------------------------------------|------------------------------------------|
| Operator, Station 10                        | Section 3, Station 10: J01 to J04                | Section 6: R1; R5 for the J02 nut or pin |
| Operator, Station 20                        | Section 3, Station 20: J02 pin check, J05 to J09 | Section 6: R1; R5 if a J02 pin is wrong  |
| Operator, Station 30                        | Section 3, Station 30: J10 to J14                | Section 6: R1; R4 for J13 end play       |
| Auditor                                     | Section 4                                        | Section 6: R2                            |
| Tool technician                             | Section 5                                        | Section 6: R3                            |
| Anyone who finds the fault may have shipped | Tell the Quality Manager at once                 | Section 6: R6                            |

##### 1. Scope and rules for everyone

This standard covers all 14 threaded joints on the LX-13, 58 fasteners per axle. The limits are in Form 014-A on the next page. Torque is in N·m. L is roadside, R is curbside, and positions are numbered front to rear, except J05, which is numbered in tightening order (drawing note 5.1).

> 1\. **Critical joints** are J01, J02, J04, J05, J06, J10, J11 and J13. A joint is critical when its failure has a PFMEA severity of 9 or 10 (Tri-Rivers SQM-7, 4.1). RPN does not count.
>
> 2\. **Every fastener on a critical joint has a stored result** under the axle serial number. No stored result means the axle is on hold.
>
> 3\. **Never re-tighten a fastener to clear a low reading.** It hides the cause and can overload the joint. Tag, hold and follow section 6.
>
> 4\. **The drawing limits are not changed here.** The tool limits sit inside them. The audit limits are different numbers because they are for torque read after the joint has settled. Do not judge an audit reading by the drawing limits.
>
> 5\. **No wrench on a painted fastener** without touch-up to PS-112 (drawing note 6).
>
> 6\. **An axle may ship** only when every critical result is stored and good, J11 has been read, no HOLD tag is open, and the spindle check that follows its shift has passed.

##### 2. Form 014-A: joint table

[TABLE]

**Audit readings** are taken 35 to 90 minutes after tightening, before paint, in R mode. **P** = provisional: the limit or angle is confirmed by the trial in section 8. For PN and CW tools, "tool accepts" is the drawing limit; the tool stores no record, so section 5 checks it weekly. **Wrench use:** DW-1, DW-2 and DW-3 are the only audit wrenches. DW-3 reads J03, J04, J07 and J14. The DW-2 reading on J01 checks the process; the DC-3 record accepts the bolt.

##### 3. Operators

**Every axle:** scan the serial number before the first DC rundown. Use only the tool named for the joint. Install fasteners as received, with no lubricant on zinc flake parts. Throw away any fastener that has been removed. Send the axle on only when the tool shows OK and the count is right.

###### Station 10: J01, J02, J03, J04

> • **J01, DC-3.** Bolt heads outboard. Four bolts, four OKs.
>
> • **J02, DC-3.** Tighten with the first program, target 210. Then use the advance program to turn the nut forward to the next slot that lines up. The tool stops at 316. **Never back off to line up a slot.** Fit a new cotter pin and bend both legs.
>
> • **J03, PN-1.** Check that the draw key is the right way round and seated. Then tighten both nuts.
>
> • **J04, DC-3.** Set the clamp slot within 15° of the tube slot. Tighten. Check the slot has not moved.

###### Station 20: J05, J06, J07, J08, J09

> • **Before you start,** check both J02 cotter pins: fitted, both legs bent. Record the check under the serial number.
>
> • **J05, DC-2, two passes.** Pass 1: tighten all eight nuts, in the order 1-2-3-4 on each side. Pass 2: run all eight again in the same order. The count must show **16 OK**. The first two nuts on each side lose tension when the others are tightened. The second pass puts it back.
>
> • **J06, DC-2.** Set the arm at ride height against the fixture stop. Use only a bolt lot on the released-lot list at the station. **Lot F26-1104 is barred.** Both torque and angle must be OK. A low angle means the bolt is not stretched, even when the torque is right.
>
> • **J07, PN-2.** One run per nut, to shut-off. Over-tightening cracks the composite piston.
>
> • **J08, PN-3.** One run per nut, to shut-off.
>
> • **J09, PN-5.** Start every bolt by hand for three full turns. PN-5 cannot detect a crossed thread. If a bolt will not start, follow R1.

###### Station 30: J10, J11, J12, J13, J14

> • **J10, DC-1.** Run the eight bolts on each side as four pairs: 01-02, 03-04, 05-06, 07-08. The count must show 16 OK.
>
> • **J11, CW-11, set at 180.** One smooth pull to the click, then paint-mark the nut. **The impact wrench may not be used on J11.**
>
> • **J12, CW-14, set at 130.** One smooth pull to the click, then paint-mark the bolt.
>
> • **J13, hand wrench and DI-08.** Seat at 270 while rotating the hub. Back off one full turn. Tighten to 70 while rotating the hub. Back off 1/3 turn. Fit the lock washer and jam nut. With the jam nut tight, measure end play on each wheel end and record it under the serial number: 0.025 to 0.127 mm.
>
> • **J14, PN-4.** One run per screw, to shut-off.

##### 4. Auditor

You have 60 minutes per shift for the LX-13. The plan uses 57.6. Axle numbers in the table are the build order in the shift.

> 1\. Set the wrench to **R mode** (first movement). P mode (peak) read 5 to 12% high in November and hides low joints.
>
> 2\. Use the wrench named in Form 014-A. Pull slowly in the tightening direction and take the first movement. Read each fastener once: after it has moved, a second reading means nothing.
>
> 3\. Read between **35 and 90 minutes** after tightening. An axle not read by 90 minutes stays out of paint and on hold; tell the Quality Manager.
>
> 4\. **On every axle,** read all four J11 nuts (38.4 minutes per shift). This reading accepts the nut, because CW-11 stores nothing.
>
> 5\. On six axles per shift, read the extra joints below (19.2 minutes).
>
> 6\. Enter each reading under the axle serial number, with joint, position, wrench, mode and time.

[TABLE]

J12 and J14 swap days every second week. If time runs short, containment readings come first, then J11. Drop J03, J07, J08, J09, J12 or J14 for that shift and write down why. Never drop J11. The last axles reach the bench after the line stops, so your hour must run past the end of the shift to cover them.

##### 5. Tool technician

| **Check**                                                               | **When**                                                                                                         | **Pass**                                                                                                                                           | **If out**                               |
|-------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| DC-1 spindles 1 and 2, DC-2, DC-3. Ten rundowns each with RT-2          | Start of every shift, before the first axle. Also after any re-zero, socket slip (E07), repair or program change | Average display minus RT-2 within 1% of target: J01 3.5, J02 2.1, J04 0.9, J05 5.4, J06 7.8, J10 2.6. Rotate the joint on DC-2 and DC-3 each shift | R3                                       |
| J10 average angle, each spindle, each axle (8 bolts)                    | Every shift, from the stored log                                                                                 | 39.5 to 42.7 degrees                                                                                                                               | R3                                       |
| PN-1, PN-2, PN-3, PN-4, PN-5, CW-11, CW-14. Ten rundowns each with RT-2 | Weekly, and after any adjustment                                                                                 | Average inside: J03 72.8 to 77.2; J07 38 to 42; J08 147 to 153; J09 161.4 to 168.6; J11 175.8 to 184.2 P; J12 126.5 to 133.5; J14 22.9 to 25.1     | R3                                       |
| Controller limits and log                                               | Every shift                                                                                                      | Torque and angle limits match Form 014-A. Log exported and saved                                                                                   | Stop the joint, tell the Quality Manager |

**The tool display does not prove itself.** After a re-zero in November, spindle 2 showed 260 and put in 246. A re-zeroed spindle may not build an axle until it passes RT-2. Never change a program limit without the Quality Manager's signature.

##### 6. What to do when a result is out

In every case: **stop, hang a red HOLD tag, write the serial number, joint, position and result, and keep the axle out of paint and out of stock.** Only the Quality Manager releases a held axle.

[TABLE]

##### 7. Records and bolt lots

Records for critical joints are kept for 15 years after the axle ships, and all others for 3 years. They must be available within 24 hours of a request (SQM-7, 8.1 and 8.2). DC controller logs are exported every shift so that nothing is overwritten. Rework on a critical joint is recorded by serial number.

**Bolt lots.** Supplier Quality keeps the released-lot list. Zinc flake lots for J01, J06, J09 and J10 are released only if the finish on the certificate is "lubricated topcoat". Any other finish, or a new coater, is held: it changes the tension a given torque produces. Tri-Rivers must accept such a change in writing before it ships (SQM-7, 3.1 and 3.2).

##### 8. What must be done before each joint runs

[TABLE]

**Where the limits come from.** Audit limits are the mean ± 3 s of November readings taken in R mode within an hour, on joints in good condition, and never wider than the drawing limits scaled to residual torque. Angle limits are the mean ± 4 s of good rundowns. J06 angle limits also keep the bolt between 175 and 255 kN. The calculations and source files are in the workbook, sheets C1 to C9 and D1 to D11.

##### 9. Approval

| **Prepared by** | **Approved: V. Cooper, Quality Manager** | **Effective date** |
|-----------------|------------------------------------------|--------------------|
|                 |                                          |                    |
