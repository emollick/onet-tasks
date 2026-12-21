# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RS3\_XY\_stage\_design\_workbook.xlsx

[Open the file](output/RS3_XY_stage_design_workbook.xlsx) · Excel workbook, 210 KB

**Sheet: Summary**

| RS-3 XY stage: design workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Requirements RS3-R-001 rev B  \|  Layout RS3-L-001 rev C  \|  Rules DS-07 rev 4  \|  Parts AP-112 rev 9, prices as of 2 Nov 2026 |   |   |   |   |   |   |
| All checks pass. Parts total \$4,780 against \$5,500. Last part at the dock 25 Jan 2027 if orders go out 30 Nov 2026. |   |   |   |   |   |   |
| Picks |   |   |   |   |   |   |
| Part | X axis |   | Y axis |   | Both, \$ | Lead wk |
| Guide, 2 rails and 4 blocks | KGR15-520-2R4B-SP | Size 15, 520 mm rails, grade SP, super precision | KGR15-280-2R4B-SP | Size 15, 280 mm rails, grade SP, super precision | 1211 | 8 |
| Ball screw with nut and bearings | BT1610-270-C5 | 16 mm dia x 10 mm lead, C5 ground, 270 mm stroke | BT1205-120-C5 | 12 mm dia x 5 mm lead, C5 ground, 120 mm stroke | 1000 | 7 |
| Motor | HV-M06-020 | 200 W AC servo motor, 60 mm frame, 14 mm shaft | HV-M04-005 | 50 W AC servo motor, 40 mm frame, 8 mm shaft | 650 | 5 |
| Coupling | CB-32-14-10 | Coupling, bellows, bores 14 / 10 mm, 4.5 Nm | CB-20-08-08 | Coupling, bellows, bores 8 / 8 mm, 1.5 Nm | 174 | 3 |
| Linear scale with readhead | LG-270 | Linear scale, glass, 270 mm, ±1.5 µm | LG-120 | Linear scale, glass, 120 mm, ±1.0 µm | 1745 | 6 |
| Total, \$ | 2653 |   | 2127 |   | 4780 | 8 |
| Yellow cells are the picks. Choose another part from the list in the cell and the whole workbook follows. |   |   |   |   |   |   |
| Error at the stone, ± µm |   |   |   |   |   |   |
| Direction | Estimate | Made up of | Limit | Margin | Status | Ref |
| X, any plotted point in the field | 5.3016 | average of sum 7.73 and RSS 2.87 | 6 | 0.6984 | OK | R3 |
| Y, any plotted point in the field | 5.2269 | average of sum 7.45 and RSS 3.00 | 6 | 0.7731 | OK | R3 |
| Z, height change over the field | 3.2826 | average of sum 4.43 and RSS 2.13 | 8 | 4.7174 | OK | R4 |
| Drive and delivery checks |   |   |   |   |   |   |
| Check | X | X limit | Y | Y limit | Status | Ref |
| Moving mass, kg | 14.48 |   | 4.61 |   |   | 1.3 |
| Travel covered by the screw, mm | 270 | 260 | 120 | 108 | OK | 1.2 |
| Travel covered by the scale, mm | 270 | 260 | 120 | 108 | OK | 1.2 |
| Rail length, mm | 520 | 468 | 280 | 276 | OK | 1.2 |
| Motor speed, fastest move, rpm | 2400 | 3000 | 2880 | 3000 | OK | 2.3 |
| Load inertia / rotor inertia | 3.9965 | 5 | 2.9441 | 5 | OK | 2.4 |
| Peak torque, Nm | 0.2802 | 1.337 | 0.0844 | 0.336 | OK | 2.5 |
| RMS torque in survey mode, Nm | 0.097 | 0.384 | 0.0293 | 0.096 | OK | 2.5 |
| Screw diameter x speed | 38400 | 70000 | 34560 | 70000 | OK | 2.6 |
| Speed against critical, rpm | 2400 | 11968.9 | 2880 | 31133.2 | OK | 2.6 |
| First axial mode, Hz | 247.793 | 220 | 391.315 | 220 | OK | 2.7 |
| Screw life, km | 48813.2 | 11000 | 29101.7 | 4500 | OK | 2.8 |
| Guide life, km | 610819 | 11000 | 728151 | 4500 | OK | 2.8 |
| Coupling rated torque, Nm | 4.5 | 1.91 | 1.5 | 0.48 | OK | 2.9 |
| Parts cost, both axes, \$ | 4780 | 5500 |   |   | OK | R13 |
| Last part at the dock | 2027-01-25 | 2027-02-08 |   |   | OK | R12 |
| All other rule checks on Drive sizing | 0 | none failing |   |   | OK | DS-07 |
| Picks are the cheapest that pass | 4780 | 4780 |   |   | OK | 4.2 |
| What to know |   |   |   |   |   |   |
| Zero-expansion scale: not worth buying. It would take the X error from ±5.3 to ±6.5 µm and the parts total to \$6,736. The steel tray grows with temperature, the glass scale grows nearly as much, and the zero-expansion scale does not grow at all. See Scale question. |   |   |   |   |   |   |
| Room for heavier plates: 3.9 kg more, on the X carriage or the Y table, before the first rule gives way: X axis, axial mode (2.7). Jose can try masses on the Masses sheet. |   |   |   |   |   |   |
| Temperature: the stage reached 22.1 °C in the Station 2 week. The picks hold R3 up to about 26 °C. |   |   |   |   |   |   |
| Tightest result: X error, 0.70 µm inside the limit. It needs both the super precision guides and the glass scales; a coarser guide or a steel tape on either axis breaks R3. |   |   |   |   |   |   |
| Failing checks | 0 |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| Parts list | Purchase-ready list, with totals by maker |   |   |   |   |   |
| Masses | Plate masses to change while detailing, and what moves |   |   |   |   |   |
| Inputs | Requirements, layout dimensions and rule limits |   |   |   |   |   |
| Drive sizing | Both axes, line by line |   |   |   |   |   |
| Error budget | Every entry in X, Y and Z, with its lever arm |   |   |   |   |   |
| Scale question | The zero-expansion scale, settled |   |   |   |   |   |
| Turned down | Options ruled out, and why |   |   |   |   |   |
| Opt sheets (3) | Every AP-112 part checked against the rules |   |   |   |   |   |
| Notes | Assumptions, points for detailing, and what is not covered |   |   |   |   |   |
| AP and Temps sheets | AP-112 and Station 2 data, unchanged |   |   |   |   |   |

**Sheet: Parts list**

| Parts list, both axes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RS-3 XY stage. All from AP-112 rev 9, prices in US\$ each, delivered NYC, as of 2 Nov 2026. Sorted by maker, one purchase order per maker. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Maker | Axis | Part no. | Description | Qty | Unit | Unit price \$ | Line total \$ | Lead time wk | Order date | At the dock | Note for the order |
| 1 | Kessen Guideways | X | KGR15-520-2R4B-SP | Linear guide set, size 15, 520 mm rails, grade SP, super precision | 1 | set | 671 | 671 | 8 | 2026-11-30 | 2027-01-25 | One set is 2 rails and 4 blocks, preloaded and matched. Order 1 set, not single rails or blocks. |
| 2 | Kessen Guideways | Y | KGR15-280-2R4B-SP | Linear guide set, size 15, 280 mm rails, grade SP, super precision | 1 | set | 540 | 540 | 8 | 2026-11-30 | 2027-01-25 | One set is 2 rails and 4 blocks, preloaded and matched. Order 1 set, not single rails or blocks. |
| 3 | Bruntech Screws | X | BT1610-270-C5 | Ball screw, 16 mm dia x 10 mm lead, C5 ground, 270 mm stroke | 1 | set | 590 | 590 | 7 | 2026-11-30 | 2027-01-18 | Shaft, nut and fixed/supported bearing set, machined ends. |
| 4 | Bruntech Screws | Y | BT1205-120-C5 | Ball screw, 12 mm dia x 5 mm lead, C5 ground, 120 mm stroke | 1 | set | 410 | 410 | 6 | 2026-11-30 | 2027-01-11 | Shaft, nut and fixed/supported bearing set, machined ends. |
| 5 | Bruntech Screws | X | CB-32-14-10 | Coupling, bellows, bores 14 / 10 mm, 4.5 Nm | 1 | ea | 96 | 96 | 3 | 2026-11-30 | 2026-12-21 | Bore A (first figure) is the motor side, bore B the screw side. |
| 6 | Bruntech Screws | Y | CB-20-08-08 | Coupling, bellows, bores 8 / 8 mm, 1.5 Nm | 1 | ea | 78 | 78 | 3 | 2026-11-30 | 2026-12-21 | Bore A (first figure) is the motor side, bore B the screw side. |
| 7 | Hovland Drives | X | HV-M06-020 | 200 W AC servo motor, 60 mm frame, 14 mm shaft | 1 | ea | 365 | 365 | 5 | 2026-11-30 | 2027-01-04 | Motor only. Controls orders the cables and drive. |
| 8 | Hovland Drives | Y | HV-M04-005 | 50 W AC servo motor, 40 mm frame, 8 mm shaft | 1 | ea | 285 | 285 | 4 | 2026-11-30 | 2026-12-28 | Motor only. Controls orders the cables and drive. |
| 9 | Lumetrik | X | LG-270 | Linear scale, glass, 270 mm, ±1.5 µm | 1 | set | 931 | 931 | 6 | 2026-11-30 | 2027-01-11 | Scale, readhead and interpolator. |
| 10 | Lumetrik | Y | LG-120 | Linear scale, glass, 120 mm, ±1.0 µm | 1 | set | 814 | 814 | 6 | 2026-11-30 | 2027-01-11 | Scale, readhead and interpolator. |
| Total |   |   |   |   | 10 |   |   | 4780 | 8 |   | 2027-01-25 | Qty, cost, longest lead time and last arrival |
|   | Check |   |   |   | Limit |   | Now | Status |   |   |   |   |
|   | Parts cost, both axes (R13), \$ |   |   |   | 5500 |   | 4780 | OK |   |   |   |   |
|   | Last part at the dock (R12) |   |   |   | 2027-02-08 |   | 2027-01-25 | OK |   |   |   |   |
|   | Every design check in this workbook passes |   |   |   | 0 |   | 0 | OK |   |   |   |   |
|   | Purchase order |   |   |   | Lines |   | Order total \$ | Lead time wk |   |   |   |   |
|   | Kessen Guideways |   |   |   | 2 |   | 1211 | 8 |   |   |   |   |
|   | Bruntech Screws |   |   |   | 4 |   | 1174 | 7 |   |   |   |   |
|   | Hovland Drives |   |   |   | 2 |   | 650 | 5 |   |   |   |   |
|   | Lumetrik |   |   |   | 2 |   | 1745 | 6 |   |   |   |   |
|   | All orders |   |   |   | 10 |   | 4780 | 8 |   |   |   |   |
|   | Latest date the longest-lead part can be ordered and still meet R12: 14 Dec 2026. |   |   |   |   |   |   |   |   |   |   |   |
|   | Part numbers follow the picks on the Summary. Do not type over them here. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Masses**

| Masses: the sheet to change while detailing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type new masses in the yellow cells. The table below shows what moved against the numbers as issued. Every kilogram on the Y table also rides on X. |   |   |   |   |   |   |
| Part | Moves with | As issued, kg | Now, kg | Change, kg |   |   |
| Tray with 40 stones | Y and X | 0.64 | 0.64 | 0 |   |   |
| Kinematic nest | Y and X | 1.1 | 1.1 | 0 |   |   |
| Y table plate | Y and X | 1.85 | 1.85 | 0 |   |   |
| Y readhead and bracket | Y and X | 0.12 | 0.12 | 0 |   |   |
| X carriage plate | X | 5.4 | 5.4 | 0 |   |   |
| Y motor bracket, limits, covers | X | 0.85 | 0.85 | 0 |   |   |
| X readhead and bracket | X | 0.15 | 0.15 | 0 |   |   |
| Cable chain, moving share | X | 0.45 | 0.45 | 0 |   |   |
| On the Y axis, before bought parts |   | 3.71 | 3.71 | 0 |   |   |
| On the X axis, before bought parts |   | 10.56 | 10.56 | 0 |   |   |
| Bought parts that move (blocks, nuts, and the whole Y axis on X) are added on the Drive sizing sheet from the picks. |   |   |   |   |   |   |
| What moves |   |   |   |   |   |   |
| Result | Limit | As issued | Now | Change | Unit | Status |
| X moving mass |   | 14.48 | 14.48 | 0 | kg |   |
| X load / rotor inertia | 5 | 3.9965 | 3.9965 | 0 |   | OK |
| X peak torque | 1.337 | 0.2802 | 0.2802 | 0 | Nm | OK |
| X RMS torque, survey | 0.384 | 0.097 | 0.097 | 0 | Nm | OK |
| X first axial mode | 220 | 247.793 | 247.793 | 0 | Hz | OK |
| X screw life | 11000 | 48813.2 | 48813.2 | 0 | km | OK |
| X guide life | 11000 | 610819 | 610819 | 0 | km | OK |
| X mass that can still be added |   | 3.8897 | 3.8897 | 0 | kg |   |
| Y moving mass |   | 4.61 | 4.61 | 0 | kg |   |
| Y load / rotor inertia | 5 | 2.9441 | 2.9441 | 0 |   | OK |
| Y peak torque | 0.336 | 0.0844 | 0.0844 | 0 | Nm | OK |
| Y RMS torque, survey | 0.096 | 0.0293 | 0.0293 | 0 | Nm | OK |
| Y first axial mode | 220 | 391.315 | 391.315 | 0 | Hz | OK |
| Y screw life | 4500 | 29101.7 | 29101.7 | 0 | km | OK |
| Y guide life | 4500 | 728151 | 728151 | 0 | km | OK |
| Y mass that can still be added |   | 8.441 | 8.441 | 0 | kg |   |
| Error at the stone, X | 6 | 5.3016 | 5.3016 | 0 | ± µm | OK |
| Error at the stone, Y | 6 | 5.2269 | 5.2269 | 0 | ± µm | OK |
| Height change, Z | 8 | 3.2826 | 3.2826 | 0 | ± µm | OK |
| Parts total | 5500 | 4780 | 4780 | 0 | US\$ | OK |
| The masses do not enter the error budget under DS-07, so X, Y and Z errors stay put when only masses change. X has a hard ceiling: no other AP-112 screw that is long enough and fast enough is stiffer, so above about 18.4 kg of X moving mass nothing in the list passes 2.7. For other red checks, see … |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: requirements, layout and rules |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are typed in; everything else in the workbook follows from them. Plate and part masses are on the Masses sheet. Part picks are on the Summary. |   |   |   |   |   |
| Requirements, RS3-R-001 rev B |   |   |   |   |   |
| Ref | Item | X, or both | Y | Unit | Note |
| R1 | Inspection field, plus and minus about the tray centre | 70 | 44 | mm |   |
| R2 | Load position, tray centre | 170 | 0 | mm |   |
| R3 | Position error at the stone, plus or minus | 6 | 6 | µm | Relative to the first fiducial |
| R4 | Height change at the focal plane, plus or minus | 8 |   | µm | Z only |
| R5 | Scale resolution, coarsest allowed | 0.1 |   | µm |   |
| R6, R7 | Long move, distance | 240 | 88 | mm | X: load position to far edge of field. Y: full field |
| R6, R7 | Long move, time | 0.9 | 0.55 | s |   |
| R8 | Well to well step, distance | 18 | 18 | mm |   |
| R8 | Well to well step, time | 0.15 | 0.15 | s | 0.15 s since rev B |
| R9 | Survey mode, standing time after each step | 0.35 | 0.35 | s |   |
| R10 | Design life, years | 10 |   | yr |   |
| R10 | Travel per year | 1100 | 450 | km/yr | Station 2 counters |
| R12 | Date orders go out | 2026-11-30 |   |   |   |
| R12 | Parts at the dock by | 2027-02-08 |   |   |   |
| R12 | Longest lead time allowed | 10 |   | wk | From the two dates above |
| R13 | Parts cost, both axes, at most | 5500 |   | US\$ |   |
| Sect. 4 | Tray expansion, 410 stainless | 9.9 |   | ppm/K |   |
| Sect. 4 | Temperature the plots are stated at | 20 |   | °C |   |
| Layout, RS3-L-001 rev C |   |   |   |   |   |
| Ref | Item | X, or both | Y | Unit | Note |
| Plan | Block span along travel | 130 | 90 | mm |   |
| Plan | Rail gauge | 160 | 110 | mm |   |
| Table | Scale line, height above granite | 40 | 98 | mm |   |
| Table | Guide plane, height above granite | 46 | 104 | mm | Ball centres |
| Table | Focal plane at the stones, height above granite | 160 |   | mm |   |
| Plan, note 4 | Scale line, sideways from the guide centre line | 105 | 95 | mm | X scale is fixed to the base at Y = -105. Y scale is fixed to the X carriage at X = -95 |
| Items 1, 4 | Guide size on the layout | 15 | 15 |   |   |
| Note 7 | Longest rail there is room for | 520 | 280 | mm |   |
| Table | Cable chain drag | 6 | 3 | N |   |
| Rules and constants, DS-07 rev 4 and AP-112 rev 9 |   |   |   |   |   |
| Ref | Item | X, or both | Y | Unit | Note |
| DS-07 1.1 | Travel beyond the working positions, each end | 10 |   | mm |   |
| DS-07 1.2 | Extra rail length | 20 |   | mm |   |
| DS-07 2.4 | Load inertia, at most this many times the rotor | 5 |   |   |   |
| DS-07 2.5 | Peak torque, share of motor peak | 0.7 |   |   |   |
| DS-07 2.5 | RMS torque, share of continuous | 0.6 |   |   |   |
| DS-07 2.6 | Screw diameter x speed, at most | 70000 |   | mm·rpm |   |
| DS-07 2.6 | Speed, share of critical | 0.8 |   |   |   |
| DS-07 2.6 | Critical speed constant | 151000000 |   |   | rpm = constant x root diameter / span² |
| DS-07 2.7 | First axial mode, at least | 220 |   | Hz |   |
| DS-07 2.7 | Steel modulus E | 206 |   | GPa |   |
| DS-07 2.8 | Guide C is rated at | 50 |   | km |   |
| DS-07 3.5 | Squareness after assembly, plus or minus | 10 |   | µrad |   |
| DS-07 3.6 | Servo following at rest, plus or minus | 0.1 |   | µm | Each axis |
| AP-112 | Guide friction coefficient | 0.01 |   |   | On the weight carried |
| AP-112 | Screw efficiency | 0.9 |   |   |   |
| AP-112 | Steel density | 7850 |   | kg/m³ |   |
|   | Gravity | 9.81 |   | m/s² |   |

**Sheet: Drive sizing**

| Drive sizing |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Both axes, worked the same way from the picks on the Summary. Y is finished first because its motor, screw, rails and scale ride on X (DS-07 1.3). |   |   |   |   |   |   |   |   |   |
| Rule | Quantity | Unit | X | Y | Limit X | Limit Y | X | Y | How it is worked out |
| 1  Travel and lengths |   |   |   |   |   |   |   |   |   |
| 1.1 | Working range, low end | mm | -70 | -44 |   |   |   |   | Edge of the field |
| 1.1 | Working range, high end | mm | 170 | 44 |   |   |   |   | X: the load position. Y: edge of the field |
| 1.1 | Travel | mm | 260 | 108 |   |   |   |   | High end less low end, plus 10 mm at each end |
| 1.2 | Screw stroke | mm | 270 | 120 | 260 | 108 | OK | OK | At least the travel |
| 1.2 | Scale measuring length | mm | 270 | 120 | 260 | 108 | OK | OK | At least the travel |
| 1.2 | Rail length, against the least needed | mm | 520 | 280 | 468 | 276 | OK | OK | At least travel + block span + block length + 20 mm |
| Layout | Rail length, against the room on the layout | mm | 520 | 280 | 520 | 280 | OK | OK | Layout note 7: no room for longer rails |
| Layout | Guide size |   | 15 | 15 | 15 | 15 | OK | OK | Layout items 1 and 4 |
| R5 | Scale resolution | µm | 0.05 | 0.05 | 0.1 | 0.1 | OK | OK |   |
| 2  Moving mass |   |   |   |   |   |   |   |   |   |
| 1.3 | From the layout, riding on this axis | kg | 10.56 | 3.71 |   |   |   |   | Masses sheet. X carries the Y items as well |
| 1.3 | Moving guide blocks, 4 | kg | 0.76 | 0.76 |   |   |   |   | Blocks move, rails stay with the axis below |
| 1.3 | Screw nut | kg | 0.31 | 0.14 |   |   |   |   |   |
| 1.3 | Complete Y axis riding on X | kg | 2.85 | 0 |   |   |   |   | Y blocks and nut, plus Y rails, screw with bearings, motor, coupling and scale body |
| 1.3 | Y parts that stay on the X carriage | kg | 0 | 1.95 |   |   |   |   | Y rails, screw shaft and bearings, motor, coupling, scale body (layout note 3) |
| 1.3 | Y parts passed down to X | kg | 0 | 2.85 |   |   |   |   | Y blocks and nut plus the line above |
| 1.3 | Moving mass | kg | 14.48 | 4.61 |   |   |   |   | Sum of the first four lines of this block |
| 3  Moves |   |   |   |   |   |   |   |   |   |
| 2.1 | Long move, top speed | m/s | 0.4 | 0.24 |   |   |   |   | Thirds trapezoid: 1.5 x distance / time |
| 2.1 | Long move, acceleration | m/s² | 1.3333 | 1.3091 |   |   |   |   | Thirds trapezoid: 4.5 x distance / time² |
| 2.1 | 18 mm step, top speed | m/s | 0.18 | 0.18 |   |   |   |   |   |
| 2.1 | 18 mm step, acceleration | m/s² | 3.6 | 3.6 |   |   |   |   |   |
|   | Highest speed | m/s | 0.4 | 0.24 |   |   |   |   | Set by the long move |
|   | Highest acceleration | m/s² | 3.6 | 3.6 |   |   |   |   | Set by the 18 mm step |
| 4  Speed |   |   |   |   |   |   |   |   |   |
|   | Screw lead | mm | 10 | 5 |   |   |   |   |   |
| 2.3 | Motor speed at the fastest move | rpm | 2400 | 2880 | 3000 | 3000 | OK | OK | Against the motor’s rated speed |
| 2.6 | Screw diameter x speed | mm·rpm | 38400 | 34560 | 70000 | 70000 | OK | OK |   |
| 2.6 | Motor speed, against critical | rpm | 2400 | 2880 | 11968.9 | 31133.2 | OK | OK | 80 % of 15.1 x 10⁷ x root diameter / span² |
| 2.2 | Screw axial play | mm | 0 | 0 | 0 | 0 | OK | OK | Ground, C5 or better, preloaded |
| 2.2 | Screw grade |   | C5 ground | C5 ground | ground | ground | OK | OK | AP-112 ground screws are all C5 or C3 |
| 5  Inertia at the motor |   |   |   |   |   |   |   |   |   |
|   | Travel per radian of motor turn | m/rad | 0.0016 | 0.0008 |   |   |   |   | Lead / 2π |
| 2.4 | Moving mass | kg·m² | 0 | 0 |   |   |   |   | Mass x (lead / 2π)² |
| 2.4 | Screw | kg·m² | 0 | 0 |   |   |   |   | Solid steel bar, nominal diameter, overall length |
| 2.4 | Coupling | kg·m² | 0 | 0 |   |   |   |   |   |
|   | Motor rotor | kg·m² | 0 | 0 |   |   |   |   |   |
| 2.4 | Load inertia / rotor inertia |   | 3.9965 | 2.9441 | 5 | 5 | OK | OK |   |
| 6  Torque |   |   |   |   |   |   |   |   |   |
| 2.5 | Friction force | N | 11.4205 | 7.4522 |   |   |   |   | Guide friction + seal drag of 4 blocks + cable chain |
| 2.8 | Peak thrust | N | 63.5485 | 24.0482 |   |   |   |   | Mass x highest acceleration + friction |
| 2.5 | Nut drag torque | Nm | 0.07 | 0.03 |   |   |   |   |   |
| 2.5 | Torque to spin screw, coupling and rotor, 18 mm step | Nm | 0.0979 | 0.0332 |   |   |   |   | Inertia x angular acceleration |
| 2.5 | Peak torque | Nm | 0.2802 | 0.0844 | 1.337 | 0.336 | OK | OK | Thrust through the screw at 0.90 efficiency + nut drag + spinning parts |
| 2.5 | 18 mm step: torque speeding up | Nm | 0.2802 | 0.0844 |   |   |   |   | One third of the step time |
| 2.5 | 18 mm step: torque at speed | Nm | 0.0902 | 0.0366 |   |   |   |   | One third |
| 2.5 | 18 mm step: torque slowing down | Nm | -0.0862 | -0.0097 |   |   |   |   | One third. Negative means the motor is braking; the load then drives back through the screw |
| 2.5 | RMS torque, survey cycle | Nm | 0.097 | 0.0293 | 0.384 | 0.096 | OK | OK | R9 cycle: 0.15 s step, 0.35 s standing at zero torque |
| 7  Stiffness |   |   |   |   |   |   |   |   |   |
| 2.7 | Screw shaft stiffness | N/µm | 77.2346 | 79.6846 |   |   |   |   | E x root area / full unsupported span |
| 2.7 | Nut stiffness | N/µm | 155 | 100 |   |   |   |   |   |
| 2.7 | Fixed bearing stiffness | N/µm | 110 | 75 |   |   |   |   |   |
| 2.7 | All three in series | N/µm | 35.0999 | 27.8685 |   |   |   |   |   |
| 2.7 | First axial mode | Hz | 247.793 | 391.315 | 220 | 220 | OK | OK | √(stiffness / mass) / 2π |
| 8  Life |   |   |   |   |   |   |   |   |   |
| 2.8 | Screw life | km | 48813.2 | 29101.7 | 11000 | 4500 | OK | OK | (Ca / (nut preload + peak thrust))³ x 10⁶ revolutions x lead |

… (10 more rows in the original file)

**Sheet: Error budget**

| Error budget at the stone |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All entries are ±. The work is the point under the objective in the focal plane, which stays at Y = 0 on the X guide centre line. No credit for error mapping (DS-07 3.9). |   |   |   |   |   |   |   |   |   |   |
| Angular errors of the guides |   |   |   |   |   |   |   |   |   |   |
| Guide | Rule | Band µm | Half µm | Pitch µrad | Yaw µrad | Roll µrad |   |   |   |   |
| X guide, KGR15-520-2R4B-SP | 3.2, 3.3 | 3 | 1.5 | 11.5385 | 11.5385 | 9.375 | Half band / block span for pitch and yaw; half band / rail gauge for roll. |   |   |   |
| Y guide, KGR15-280-2R4B-SP | 3.2, 3.3 | 2 | 1 | 11.1111 | 11.1111 | 9.0909 |   |   |   |   |
| Budget |   |   |   |   |   |   |   |   |   |   |
| Source | Rule | Size ± | Unit | X arm mm | X entry µm | Y arm mm | Y entry µm | Z arm mm | Z entry µm | Where the arm or distance comes from |
| X scale, accuracy | 3.6 | 1.5 | µm | direct | 1.5 |   |   |   |   |   |
| X scale, interpolation | 3.6 | 0.1 | µm | direct | 0.1 |   |   |   |   |   |
| X servo at rest | 3.6 | 0.1 | µm | direct | 0.1 |   |   |   |   |   |
| Y scale, accuracy | 3.6 | 1 | µm |   |   | direct | 1 |   |   |   |
| Y scale, interpolation | 3.6 | 0.1 | µm |   |   | direct | 0.1 |   |   |   |
| Y servo at rest | 3.6 | 0.1 | µm |   |   | direct | 0.1 |   |   |   |
| X guide, side straightness | 3.2 | 1.5 | µm |   |   | direct | 1.5 |   |   | Half the running parallelism |
| X guide, height straightness | 3.2 | 1.5 | µm |   |   |   |   | direct | 1.5 | Half the running parallelism |
| X guide, pitch | 3.4 | 11.5385 | µrad | 120 | 1.3846 |   |   | 70 | 0.8077 | X: X scale line up to the focal plane. Z: X carriage centre to the work, greatest in the field |
| X guide, yaw | 3.4 | 11.5385 | µrad | 105 | 1.2115 | 70 | 0.8077 |   |   | X: X scale line to the objective; both are fixed, so it does not grow with Y. Y: X carriage centre to the work, greatest in the field |
| X guide, roll | 3.4 | 9.375 | µrad |   |   | 114 | 1.0688 | 0 | 0 | Y: X guide plane up to the focal plane. Z: zero, because the objective sits on the X guide centre line |
| Y guide, side straightness | 3.2 | 1 | µm | direct | 1 |   |   |   |   | Half the running parallelism |
| Y guide, height straightness | 3.2 | 1 | µm |   |   |   |   | direct | 1 | Half the running parallelism |
| Y guide, pitch | 3.4 | 11.1111 | µrad |   |   | 62 | 0.6889 | 44 | 0.4889 | Y: Y scale line up to the focal plane. Z: Y table centre to the work, greatest in the field |
| Y guide, yaw | 3.4 | 11.1111 | µrad | 44 | 0.4889 | 165 | 1.8333 |   |   | X: Y table centre to the work. Y: the Y scale rides on the X carriage at -95, so with X at the field edge it is 95 + 70 from the work |
| Y guide, roll | 3.4 | 9.0909 | µrad | 56 | 0.5091 |   |   | 70 | 0.6364 | X: Y guide plane up to the focal plane. Z: Y table centre line to the work, greatest in the field |
| Squareness of Y to X | 3.5 | 10 | µrad | 88 | 0.88 |   |   |   |   | X is the master axis. Full Y field |
| Temperature, tray against X scale | 3.7 | 3.99 | µm/m | 140 | 0.5586 |   |   |   |   | First fiducial to the far edge of the field. Size = expansion difference x greatest departure from 20 °C (Temps sheet, T2) |
| Temperature, tray against Y scale | 3.7 | 3.99 | µm/m |   |   | 88 | 0.3511 |   |   | As above, over the Y field |
| Straight sum | 3.8 |   |   |   | 7.7327 |   | 7.4498 |   | 4.4329 |   |
| Root sum square | 3.8 |   |   |   | 2.8705 |   | 3.0039 |   | 2.1322 |   |
| Estimate: average of the two | 3.8 |   |   |   | 5.3016 |   | 5.2269 |   | 3.2826 | DS-07 3.8 |
| Limit | R3, R4 |   |   |   | 6 |   | 6 |   | 8 |   |
| Margin |   |   |   |   | 0.6984 |   | 0.7731 |   | 4.7174 |   |
| Status |   |   |   |   | OK |   | OK |   | OK |   |
| How hot the stage can get before the picks break R3 |   |   |   |   |   |   |   |   |   |   |
| Axis |   | Entries without temperature: sum | Their sum of squares | Temp. entry that uses the limit µm | Departure from 20 °C, K | Stage °C |   |   |   |   |
| X |   | 7.1741 | 7.9276 | 1.5916 | 5.9833 | 25.9833 | Solves DS-07 3.8 for the temperature entry. Station 2 peaked well below either figure. |   |   |   |
| Y |   | 7.0987 | 8.9003 | 1.5427 | 9.2268 | 29.2268 |   |   |   |   |

**Sheet: Scale question**

| Should we buy the zero-expansion scale? |   |   |   |   |   |
|---|---|---|---|---|---|
| Same stage and guides, three kinds of scale. Worked from the Station 2 week and the error budget. |   |   |   |   |   |
| No. It would make the station worse, and it costs more. |   |   |   |   |   |
| The tray is stainless steel. Plots are stated at 20 °C and RS-3 does not correct for temperature, so what counts is how closely the scale grows along with the tray. At the hottest reading of the week, 22.1 °C, the tray grows 2.9 µm across the X field. The glass scale grows nearly as much, so only … |   |   |   |   |   |
|   | Steel tape | Glass (picked) | Zero-expansion |   |   |
| Expansion, ppm/K (tray is 9.9) | 10.5 | 8 | 0 |   |   |
| X, left over from temperature, ± µm | 0.1764 | 0.5586 | 2.9106 |   |   |
| Y, left over from temperature, ± µm | 0.1109 | 0.3511 | 1.8295 |   |   |
| X, scale accuracy, ± µm | 3.5 | 1.5 | 0.6 |   |   |
| Y, scale accuracy, ± µm | 2.5 | 1 | 0.4 |   |   |
| X error at the stone, ± µm | 6.8459 | 5.3016 | 6.4867 |   |   |
| Y error at the stone, ± µm | 6.2884 | 5.2269 | 5.8426 |   |   |
| X within R3? | FAIL | OK | FAIL |   |   |
| Y within R3? | FAIL | OK | OK |   |   |
| Price, X and Y scales, \$ | 1031 | 1745 | 3701 |   |   |
| Parts total with this scale on both axes, \$ | 4066 | 4780 | 6736 |   |   |
| Within the R13 cost limit? | OK | OK | FAIL |   |   |
| Lead time, weeks | 3 | 6 | 9 |   |   |
| What about one axis only? |   |   |   |   |   |
| Zero-expansion on X alone misses R3 and brings the parts total to \$5,842. On Y alone it meets R3, at ±5.84 µm against ±5.23 for glass, but brings the total to \$5,674. The limit is \$5,500. |   |   |   |   |   |
| When would it be the better scale? |   |   |   |   |   |
| Only close to 20 °C, where its better accuracy counts for more than its mismatch with the tray. In X that means a stage within about 0.9 K of 20 °C. The Station 2 stage was warmer than that for 73% of the week. It would also win with a tray that hardly expands, or if RS-3 measured the tray … |   |   |   |   |   |
| X alone, parts total \$ | 5842 |   |   |   |   |
| Y alone, parts total \$ | 5674 |   |   |   |   |
| Departure where glass and zero-expansion tie in X, K | 0.8876 |   |   |   |   |
| Share of T2 readings beyond that | 0.7298 |   |   |   |   |
| Figures behind the chart: X error at the stone, ± µm |   |   |   |   |   |
| From 20 °C, K | Steel tape | Glass | Zero-expansion | Zero-exp. less glass | R3 limit |
| 0 | 6.7559 | 4.9949 | 4.3553 | -0.6396 | 6 |
| 0.25 | 6.7664 | 5.0285 | 4.5407 | -0.4878 | 6 |
| 0.5 | 6.777 | 5.0629 | 4.7497 | -0.3132 | 6 |
| 0.75 | 6.7876 | 5.0981 | 4.9805 | -0.1177 | 6 |
| 1 | 6.7983 | 5.1341 | 5.2303 | 0.0962 | 6 |
| 1.25 | 6.809 | 5.1709 | 5.4963 | 0.3254 | 6 |
| 1.5 | 6.8198 | 5.2084 | 5.7756 | 0.5672 | 6 |
| 1.75 | 6.8307 | 5.2467 | 6.0659 | 0.8191 | 6 |
| 2 | 6.8415 | 5.2858 | 6.365 | 1.0792 | 6 |
| 2.25 | 6.8525 | 5.3256 | 6.6712 | 1.3456 | 6 |
| 2.5 | 6.8635 | 5.3661 | 6.9833 | 1.6172 | 6 |
| 2.75 | 6.8745 | 5.4073 | 7.3001 | 1.8927 | 6 |
| 3 | 6.8856 | 5.4493 | 7.6208 | 2.1714 | 6 |
| 3.25 | 6.8968 | 5.492 | 7.9447 | 2.4527 | 6 |
| 3.5 | 6.908 | 5.5353 | 8.2713 | 2.736 | 6 |
| 3.75 | 6.9192 | 5.5794 | 8.6002 | 3.0208 | 6 |
| 4 | 6.9305 | 5.624 | 8.931 | 3.3069 | 6 |
| Station 2 peak line on the chart |   |   |   |   |   |
| 2.1 | 3 |   |   |   |   |
| 2.1 | 9 |   |   |   |   |

(1 chart on this sheet)

**Sheet: Turned down**

| Turned down |   |   |   |   |
|---|---|---|---|---|
| The options worth knowing about, with the rule or figure that ruled each one out (DS-07 4.3). Results are live. Every other AP-112 part is on the three Opt sheets. |   |   |   |   |
| Axis | Part or pair | What it would have been | Price \$ | Why not |
| Guides |   |   |   |   |
| X | KGR15-460-2R4B-SP | Next shorter X rail | 638 | Too short, needs 468 mm (1.2). |
| X | KGR15-520-2R4B-H | High grade | 305 | Grade too coarse: at best X ±11.60, Y ±12.96 µm with any scale and any partner guide in time (R3). |
| X | KGR15-520-2R4B-P | Precision grade | 412 | Grade too coarse: at best X ±7.31, Y ±7.71 µm with any scale and any partner guide in time (R3). |
| X | KGR15-520-2R4B-UP | Ultra precision grade | 1189 | Lead 18 wk, over 10 (R12). \$518 dearer. |
| X | KGR20-520-2R4B-SP | Size 20 | 876 | Layout is drawn for size 15. \$205 dearer. |
| Y | KGR15-280-2R4B-H | High grade | 245 | Grade too coarse: at best X ±9.63, Y ±11.59 µm with any scale and any partner guide in time (R3). |
| Y | KGR15-280-2R4B-P | Precision grade | 331 | Grade too coarse: at best X ±6.65, Y ±7.25 µm with any scale and any partner guide in time (R3). |
| Y | KGR15-280-2R4B-UP | Ultra precision grade | 957 | Lead 18 wk, over 10 (R12). \$417 dearer. |
| Y | KGR15-340-2R4B-SP | Longer Y rail | 573 | No room on the layout, longest is 280 mm. \$33 dearer. |
| Y | KGR20-280-2R4B-SP | Size 20 | 708 | Layout is drawn for size 15. Too short, needs 290 mm (1.2). \$168 dearer. |
| Scales |   |   |   |   |
| X | LT-270 | Steel tape | 539 | X error ±6.85 µm, over ±6.0 (3.8, R3). |
| X | LZ-270 | Zero-expansion glass-ceramic | 1993 | X error ±6.49 µm, over ±6.0 (3.8, R3). Parts total \$5,842, over \$5,500 (R13). |
| X | LG-220 | Shorter glass scale | 892 | Too short, needs 260 mm (1.2). |
| X | LG-320 | Longer glass scale | 970 | Meets R3 at ±5.38 but \$39 dearer (4.2) |
| Y | LT-120 | Steel tape | 492 | Y error ±6.29 µm, over ±6.0 (3.8, R3). |
| Y | LZ-120 | Zero-expansion glass-ceramic | 1708 | Parts total \$5,674, over \$5,500 (R13). Meets R3 at ±5.84 but \$894 dearer (4.2) |
| Y | LG-170 | Longer glass scale | 853 | Meets R3 at ±5.29 but \$39 dearer (4.2) |
| Screws and motors (price without coupling) |   |   |   |   |
| X | BT1610-270-C7 + HV-M06-020 | Rolled screw | 700 | Rolled or has axial play of 0.05 mm (2.2). |
| X | BT1210-270-C5 + HV-M06-020 | 12 mm screw | 855 | Axial mode 196 Hz, under 220 (2.7). |
| X | BT1605-270-C5 + HV-M06-020 | 5 mm lead | 930 | 4,800 rpm, over every motor’s rated speed (2.3). Dia x speed 76,800 (2.6). |
| X | BT1610-200-C5 + HV-M06-020 | Shorter screw | 935 | Stroke too short, needs 260 mm (1.2). |
| X | BT1610-270-C3 + HV-M06-020 | C3 grade screw | 1163 | Passes, but \$208 dearer than the pick (4.2) |
| X | BT1610-270-C5 + HV-M04-010 | 100 W motor | 895 | Inertia ratio 13.5, over 5 (2.4). |
| X | BT1610-270-C5 + HV-M06-020K | High inertia 200 W motor | 988 | Passes, but \$33 dearer than the pick (4.2) |
| X | BT1610-270-C5 + HV-M06-040 | 400 W motor | 1038 | Passes, but \$83 dearer than the pick (4.2) |
| Y | BT1202-120-C5 + HV-M04-005 | 2 mm lead | 680 | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| Y | BT1210-120-C5 + HV-M04-005 | 10 mm lead, same motor | 730 | Inertia ratio 6.3, over 5 (2.4). |
| Y | BT1210-120-C5 + HV-M04-010 | 10 mm lead, 100 W motor | 750 | Passes, but \$55 dearer than the pick (4.2) |
| Y | BT1205-120-C5 + HV-M04-010 | 100 W motor | 715 | Passes, but \$20 dearer than the pick (4.2) |
| Y | BT1205-120-C3 + HV-M04-005 | C3 grade screw | 850 | Passes, but \$155 dearer than the pick (4.2) |
| Y | BT1605-200-C5 + HV-M06-020 | 16 mm screw, 200 W motor | 910 | Passes, but \$233 dearer than the pick (4.2) |
| Couplings |   |   |   |   |
| X | CH-32-14-10 | Helical beam | 52 | Not a bellows type (2.9). Rated below the motor peak of 1.91 Nm (2.9). |
| X | CB-25-08-10 | Bellows for 8 mm motor shaft | 84 | Bores do not fit, needs 14 / 10 (2.9). |
| Y | CH-20-08-08 | Helical beam | 41 | Not a bellows type (2.9). |

**Sheet: Opt guides &amp; scales**

| Options: guides and scales |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every guide and scale in AP-112, checked live. Guides and scales are judged together because they share the X and Y error limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  What 1 µm of running parallelism costs at the stone |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Error in | Limit ±µm | X guide, sum | X guide, squares | Y guide, sum | Y guide, squares |   |   |   |   |   |   |   |   |   |
| X | 6 | 0.8654 | 0.3761 | 0.999 | 0.3745 | Built from the arms on the Error budget sheet. These let every guide and scale combination be worked out in one line. |   |   |   |   |   |   |   |   |
| Y | 6 | 1.1255 | 0.4494 | 1.2611 | 0.9589 |   |   |   |   |   |   |   |   |   |
| Z | 8 | 0.7692 | 0.3225 | 1.0626 | 0.411 |   |   |   |   |   |   |   |   |   |
| 2  Scales, with the guides now picked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scale for X | Body | Expansion ppm/K | Length mm | Price \$ | Lead wk | Temp. entry µm | Sum, no guides | Squares, no guides | X estimate ±µm | Parts total \$ |   |   | Result |   |
| LT-120 | steel tape | 10.5 | 120 | 492 | 3 | 0.1764 | 3.8564 | 7.1055 | 5.9565 | 4341 |   |   | Too short, needs 260 mm (1.2). |   |
| LT-170 | steel tape | 10.5 | 170 | 508 | 3 | 0.1764 | 4.1564 | 8.6955 | 6.2177 | 4357 |   |   | Too short, needs 260 mm (1.2). X error ±6.22 µm, over ±6.0 (3.8, R3). |   |
| LT-220 | steel tape | 10.5 | 220 | 523 | 3 | 0.1764 | 4.4564 | 10.4655 | 6.4841 | 4372 |   |   | Too short, needs 260 mm (1.2). X error ±6.48 µm, over ±6.0 (3.8, R3). |   |
| LT-270 | steel tape | 10.5 | 270 | 539 | 3 | 0.1764 | 4.8564 | 13.1055 | 6.8459 | 4388 |   |   | X error ±6.85 µm, over ±6.0 (3.8, R3). |   |
| LT-320 | steel tape | 10.5 | 320 | 554 | 3 | 0.1764 | 5.1564 | 15.2955 | 7.1213 | 4403 |   |   | X error ±7.12 µm, over ±6.0 (3.8, R3). |   |
| LG-120 | glass | 8 | 120 | 814 | 6 | 0.5586 | 2.6386 | 2.1064 | 4.9383 | 4663 |   |   | Too short, needs 260 mm (1.2). |   |
| LG-170 | glass | 8 | 170 | 853 | 6 | 0.5586 | 2.7386 | 2.3164 | 5.008 | 4702 |   |   | Too short, needs 260 mm (1.2). |   |
| LG-220 | glass | 8 | 220 | 892 | 6 | 0.5586 | 2.9386 | 2.7964 | 5.152 | 4741 |   |   | Too short, needs 260 mm (1.2). |   |
| LG-270 | glass | 8 | 270 | 931 | 6 | 0.5586 | 3.1386 | 3.3564 | 5.3016 | 4780 |   |   | PICK |   |
| LG-320 | glass | 8 | 320 | 970 | 6 | 0.5586 | 3.2386 | 3.6664 | 5.3784 | 4819 |   |   | Meets R3 at ±5.38 but \$39 dearer (4.2) |   |
| LZ-120 | glass-ceramic | 0 | 120 | 1708 | 9 | 2.9106 | 4.3706 | 9.4224 | 6.3735 | 5557 |   |   | Too short, needs 260 mm (1.2). X error ±6.37 µm, over ±6.0 (3.8, R3). Parts total \$5,557, over \$5,500 (R13). |   |
| LZ-170 | glass-ceramic | 0 | 170 | 1803 | 9 | 2.9106 | 4.4706 | 9.5124 | 6.4294 | 5652 |   |   | Too short, needs 260 mm (1.2). X error ±6.43 µm, over ±6.0 (3.8, R3). Parts total \$5,652, over \$5,500 (R13). |   |
| LZ-220 | glass-ceramic | 0 | 220 | 1898 | 9 | 2.9106 | 4.4706 | 9.5124 | 6.4294 | 5747 |   |   | Too short, needs 260 mm (1.2). X error ±6.43 µm, over ±6.0 (3.8, R3). Parts total \$5,747, over \$5,500 (R13). |   |
| LZ-270 | glass-ceramic | 0 | 270 | 1993 | 9 | 2.9106 | 4.5706 | 9.6224 | 6.4867 | 5842 |   |   | X error ±6.49 µm, over ±6.0 (3.8, R3). Parts total \$5,842, over \$5,500 (R13). |   |
| LZ-320 | glass-ceramic | 0 | 320 | 2088 | 9 | 2.9106 | 4.6706 | 9.7524 | 6.5452 | 5937 |   |   | X error ±6.55 µm, over ±6.0 (3.8, R3). Parts total \$5,937, over \$5,500 (R13). |   |
| Scale for Y | Body | Expansion ppm/K | Length mm | Price \$ | Lead wk | Temp. entry µm | Sum, no guides | Squares, no guides | Y estimate ±µm | Parts total \$ |   |   | Result |   |
| LT-120 | steel tape | 10.5 | 120 | 492 | 3 | 0.1109 | 2.9109 | 6.3123 | 6.2884 | 4458 |   |   | Y error ±6.29 µm, over ±6.0 (3.8, R3). |   |
| LT-170 | steel tape | 10.5 | 170 | 508 | 3 | 0.1109 | 3.2109 | 7.9023 | 6.5411 | 4474 |   |   | Y error ±6.54 µm, over ±6.0 (3.8, R3). |   |
| LT-220 | steel tape | 10.5 | 220 | 523 | 3 | 0.1109 | 3.5109 | 9.6723 | 6.7996 | 4489 |   |   | Y error ±6.80 µm, over ±6.0 (3.8, R3). |   |
| LT-270 | steel tape | 10.5 | 270 | 539 | 3 | 0.1109 | 3.9109 | 12.3123 | 7.1516 | 4505 |   |   | Y error ±7.15 µm, over ±6.0 (3.8, R3). |   |
| LT-320 | steel tape | 10.5 | 320 | 554 | 3 | 0.1109 | 4.2109 | 14.5023 | 7.4203 | 4520 |   |   | Y error ±7.42 µm, over ±6.0 (3.8, R3). |   |
| LG-120 | glass | 8 | 120 | 814 | 6 | 0.3511 | 1.5511 | 1.1433 | 5.2269 | 4780 |   |   | PICK |   |
| LG-170 | glass | 8 | 170 | 853 | 6 | 0.3511 | 1.6511 | 1.3533 | 5.2942 | 4819 |   |   | Meets R3 at ±5.29 but \$39 dearer (4.2) |   |
| LG-220 | glass | 8 | 220 | 892 | 6 | 0.3511 | 1.8511 | 1.8333 | 5.4332 | 4858 |   |   | Meets R3 at ±5.43 but \$78 dearer (4.2) |   |
| LG-270 | glass | 8 | 270 | 931 | 6 | 0.3511 | 2.0511 | 2.3933 | 5.5775 | 4897 |   |   | Meets R3 at ±5.58 but \$117 dearer (4.2) |   |
| LG-320 | glass | 8 | 320 | 970 | 6 | 0.3511 | 2.1511 | 2.7033 | 5.6515 | 4936 |   |   | Meets R3 at ±5.65 but \$156 dearer (4.2) |   |
| LZ-120 | glass-ceramic | 0 | 120 | 1708 | 9 | 1.8295 | 2.4095 | 3.5235 | 5.8426 | 5674 |   |   | Parts total \$5,674, over \$5,500 (R13). Meets R3 at ±5.84 but \$894 dearer (4.2) |   |
| LZ-170 | glass-ceramic | 0 | 170 | 1803 | 9 | 1.8295 | 2.5095 | 3.6135 | 5.8992 | 5769 |   |   | Parts total \$5,769, over \$5,500 (R13). Meets R3 at ±5.90 but \$989 dearer (4.2) |   |
| LZ-220 | glass-ceramic | 0 | 220 | 1898 | 9 | 1.8295 | 2.5095 | 3.6135 | 5.8992 | 5864 |   |   | Parts total \$5,864, over \$5,500 (R13). Meets R3 at ±5.90 but \$1084 dearer (4.2) |   |
| LZ-270 | glass-ceramic | 0 | 270 | 1993 | 9 | 1.8295 | 2.6095 | 3.7235 | 5.9573 | 5959 |   |   | Parts total \$5,959, over \$5,500 (R13). Meets R3 at ±5.96 but \$1179 dearer (4.2) |   |
| LZ-320 | glass-ceramic | 0 | 320 | 2088 | 9 | 1.8295 | 2.7095 | 3.8535 | 6.0168 | 6054 |   |   | Y error ±6.02 µm, over ±6.0 (3.8, R3). Parts total \$6,054, over \$5,500 (R13). |   |
| 3  Guide grades paired, each with the shortest scales that cover the travel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| X guide | Y guide | Longer lead wk | X est. steel tape | X est. glass | X est. zero-exp. | Y est. steel tape | Y est. glass | Y est. zero-exp. | Z est. | Cheapest X scale that passes \$ | Cheapest Y scale that passes \$ | Guides + scales \$ | Result |   |
| KGR15-520-2R4B-H | KGR15-280-2R4B-H | 3 | 16.3924 | 15.2711 | 16.1574 | 19.006 | 18.2127 | 18.6944 | 13.1303 | none | none |   | Best X error ±15.27 µm, over ±6.0 (R3). Best Y error ±18.21 µm, over ±6.0 (R3). Z ±13.13 µm, over ±8.0 (R4). |   |
| KGR15-520-2R4B-H | KGR15-280-2R4B-P | 4 | 13.898 | 12.7442 | 13.6522 | 15.3773 | 14.5562 | 15.051 | 10.3812 | none | none |   | Best X error ±12.74 µm, over ±6.0 (R3). Best Y error ±14.56 µm, over ±6.0 (R3). Z ±10.38 µm, over ±8.0 (R4). |   |
| KGR15-520-2R4B-H | KGR15-280-2R4B-SP | 8 | 12.7657 | 11.6016 | 12.5164 | 13.7956 | 12.9637 | 13.4635 | 9.1451 | none | none |   | Best X error ±11.60 µm, over ±6.0 (R3). Best Y error ±12.96 µm, over ±6.0 (R3). Z ±9.15 µm, over ±8.0 (R4). |   |
| KGR15-520-2R4B-H | KGR15-280-2R4B-UP | 18 | 12.3371 | 11.1707 | 12.087 | 13.2196 | 12.385 | 12.8862 | 8.6819 | none | none |   | Lead 18 wk, over 10 (R12). Best X error ±11.17 µm, over ±6.0 (R3). Best Y error ±12.39 µm, over ±6.0 (R3). Z ±8.68 µm, over ±8.0 (R4). |   |
| KGR15-520-2R4B-P | KGR15-280-2R4B-H | 4 | 12.5776 | 11.3578 | 12.3101 | 14.4551 | 13.6319 | 14.1277 | 9.6369 | none | none |   | Best X error ±11.36 µm, over ±6.0 (R3). Best Y error ±13.63 µm, over ±6.0 (R3). Z ±9.64 µm, over ±8.0 (R4). |   |
| KGR15-520-2R4B-P | KGR15-280-2R4B-P | 4 | 9.8788 | 8.5556 | 9.5792 | 10.4295 | 9.5319 | 10.0633 | 6.5652 | none | none |   | Best X error ±8.56 µm, over ±6.0 (R3). Best Y error ±9.53 µm, over ±6.0 (R3). |   |
| KGR15-520-2R4B-P | KGR15-280-2R4B-SP | 8 | 8.6759 | 7.3089 | 8.3634 | 8.6585 | 7.713 | 8.2681 | 5.1906 | none | none |   | Best X error ±7.31 µm, over ±6.0 (R3). Best Y error ±7.71 µm, over ±6.0 (R3). |   |
| KGR15-520-2R4B-P | KGR15-280-2R4B-UP | 18 | 8.2307 | 6.8527 | 7.9151 | 8.0315 | 7.071 | 7.6337 | 4.6918 | none | none |   | Lead 18 wk, over 10 (R12). Best X error ±6.85 µm, over ±6.0 (R3). Best Y error ±7.07 µm, over ±6.0 (R3). |   |
| KGR15-520-2R4B-SP | KGR15-280-2R4B-H | 8 | 10.9027 | 9.6343 | 10.6198 | 12.4227 | 11.5874 | 12.0889 | 8.1065 | none | none |   | Best X error ±9.63 µm, over ±6.0 (R3). Best Y error ±11.59 µm, over ±6.0 (R3). Z ±8.11 µm, over ±8.0 (R4). |   |
| KGR15-520-2R4B-SP | KGR15-280-2R4B-P | 8 | 8.0951 | 6.6496 | 7.7608 | 8.2006 | 7.2515 | 7.8085 | 4.8184 | none | none |   | Best X error ±6.65 µm, over ±6.0 (R3). Best Y error ±7.25 µm, over ±6.0 (R3). |   |
| KGR15-520-2R4B-SP | KGR15-280-2R4B-SP | 8 | 6.8459 | 5.3016 | 6.4867 | 6.2884 | 5.2269 | 5.8426 | 3.2826 | 931 | 814 | 2956 | Passes |   |
| KGR15-520-2R4B-SP | KGR15-280-2R4B-UP | 18 | 6.389 | 4.8159 | 6.0231 | 5.6133 | 4.5019 | 5.1454 | 2.7261 | 931 | 492 | 3051 | Lead 18 wk, over 10 (R12). |   |
| KGR15-520-2R4B-UP | KGR15-280-2R4B-H | 18 | 10.346 | 9.0653 | 10.0593 | 11.7316 | 10.8935 | 11.3963 | 7.6018 | none | none |   | Lead 18 wk, over 10 (R12). Best X error ±9.07 µm, over ±6.0 (R3). Best Y error ±10.89 µm, over ±6.0 (R3). |   |
| KGR15-520-2R4B-UP | KGR15-280-2R4B-P | 18 | 7.5097 | 6.0255 | 7.1653 | 7.4592 | 6.4947 | 7.0594 | 4.2471 | none | none |   | Lead 18 wk, over 10 (R12). Best X error ±6.03 µm, over ±6.0 (R3). Best Y error ±6.49 µm, over ±6.0 (R3). |   |
| KGR15-520-2R4B-UP | KGR15-280-2R4B-SP | 18 | 6.2469 | 4.6366 | 5.8726 | 5.5012 | 4.3905 | 5.0335 | 2.6313 | 931 | 492 | 3152 | Lead 18 wk, over 10 (R12). |   |
| KGR15-520-2R4B-UP | KGR15-280-2R4B-UP | 18 | 5.7864 | 4.1368 | 5.4038 | 4.8074 | 3.6196 | 4.308 | 2.0309 | 539 | 492 | 3177 | Lead 18 wk, over 10 (R12). |   |
| Cheapest guides + scales that pass, \$ |   |   |   |   |   |   |   |   |   |   |   | 2956 | The picks are the cheapest set that passes |   |
| Cross-check: X and Y estimates by this route less the Error budget sheet, µm |   |   |   |   |   |   |   |   | 0 |   |   |   | Zero means the two routes agree |   |

… (42 more rows in the original file)

**Sheet: Opt X drive**

| Options: X screw, motor and coupling |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every screw, coupling and screw-and-motor pair in AP-112, checked live against the X loads. A coupling is matched to each pair by bore and torque. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  Couplings, for the motor and screw now picked |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupling | Type | Bores mm | Rated Nm | Price \$ | Lead wk |   |   |   |   |   |   |   | Result |
| CB-20-08-08 | bellows | 8 / 8 | 1.5 | 78 | 3 |   |   |   |   |   |   |   | Bores do not fit, needs 14 / 10 (2.9). Rated below the motor peak of 1.91 Nm (2.9). |
| CB-25-08-10 | bellows | 8 / 10 | 2 | 84 | 3 |   |   |   |   |   |   |   | Bores do not fit, needs 14 / 10 (2.9). |
| CB-32-14-08 | bellows | 14 / 8 | 4.5 | 96 | 3 |   |   |   |   |   |   |   | Bores do not fit, needs 14 / 10 (2.9). |
| CB-32-14-10 | bellows | 14 / 10 | 4.5 | 96 | 3 |   |   |   |   |   |   |   | PICK |
| CB-40-19-10 | bellows | 19 / 10 | 10 | 118 | 4 |   |   |   |   |   |   |   | Bores do not fit, needs 14 / 10 (2.9). |
| CH-20-08-08 | helical beam | 8 / 8 | 0.6 | 41 | 2 |   |   |   |   |   |   |   | Not a bellows type (2.9). Bores do not fit, needs 14 / 10 (2.9). Rated below the motor peak of 1.91 Nm (2.9). |
| CH-32-14-10 | helical beam | 14 / 10 | 1.6 | 52 | 2 |   |   |   |   |   |   |   | Not a bellows type (2.9). Rated below the motor peak of 1.91 Nm (2.9). |
| 2  Screws |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Screw | Grade | Stroke mm | Dia mm | Lead mm | Moving mass kg | Speed rpm | Dia x speed | 80 % of critical rpm | Axial mode Hz | Life km | Lead wk | Price \$ | Result |
| BT1202-120-C5 | C5 ground | 120 | 12 | 2 | 14.31 | 12000 | 144000 | 33674.7 | 229.581 | 4895.75 | 6 | 395 | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). |
| BT1202-200-C5 | C5 ground | 200 | 12 | 2 | 14.31 | 12000 | 144000 | 16932 | 215.872 | 4895.75 | 6 | 420 | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-270-C5 | C5 ground | 270 | 12 | 2 | 14.31 | 12000 | 144000 | 10758.1 | 205.698 | 4895.75 | 6 | 440 | 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Too near critical speed (2.6). Axial mode 206 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-350-C5 | C5 ground | 350 | 12 | 2 | 14.31 | 12000 | 144000 | 7089.16 | 195.664 | 4895.75 | 6 | 465 | 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Too near critical speed (2.6). Axial mode 196 Hz, under 220 (2.7). Life short (2.8). |
| BT1205-120-C3 | C3 ground | 120 | 12 | 5 | 14.31 | 4800 | 57600 | 31133.2 | 222.104 | 18519 | 9 | 565 | Stroke too short, needs 260 mm (1.2). 4,800 rpm, over every motor’s rated speed (2.3). |
| BT1205-200-C3 | C3 ground | 200 | 12 | 5 | 14.31 | 4800 | 57600 | 15654.1 | 207.703 | 18519 | 9 | 600 | Stroke too short, needs 260 mm (1.2). 4,800 rpm, over every motor’s rated speed (2.3). Axial mode 208 Hz, under 220 (2.7). |
| BT1205-270-C3 | C3 ground | 270 | 12 | 5 | 14.31 | 4800 | 57600 | 9946.15 | 197.161 | 18519 | 9 | 628 | 4,800 rpm, over every motor’s rated speed (2.3). Axial mode 197 Hz, under 220 (2.7). |
| BT1205-350-C3 | C3 ground | 350 | 12 | 5 | 14.31 | 4800 | 57600 | 6554.13 | 186.88 | 18519 | 9 | 663 | 4,800 rpm, over every motor’s rated speed (2.3). Axial mode 187 Hz, under 220 (2.7). |
| BT1205-120-C5 | C5 ground | 120 | 12 | 5 | 14.31 | 4800 | 57600 | 31133.2 | 222.104 | 18519 | 6 | 410 | Stroke too short, needs 260 mm (1.2). 4,800 rpm, over every motor’s rated speed (2.3). |
| BT1205-200-C5 | C5 ground | 200 | 12 | 5 | 14.31 | 4800 | 57600 | 15654.1 | 207.703 | 18519 | 6 | 435 | Stroke too short, needs 260 mm (1.2). 4,800 rpm, over every motor’s rated speed (2.3). Axial mode 208 Hz, under 220 (2.7). |
| BT1205-270-C5 | C5 ground | 270 | 12 | 5 | 14.31 | 4800 | 57600 | 9946.15 | 197.161 | 18519 | 6 | 455 | 4,800 rpm, over every motor’s rated speed (2.3). Axial mode 197 Hz, under 220 (2.7). |
| BT1205-350-C5 | C5 ground | 350 | 12 | 5 | 14.31 | 4800 | 57600 | 6554.13 | 186.88 | 18519 | 6 | 480 | 4,800 rpm, over every motor’s rated speed (2.3). Axial mode 187 Hz, under 220 (2.7). |
| BT1210-120-C5 | C5 ground | 120 | 12 | 10 | 14.31 | 2400 | 28800 | 31133.2 | 220.493 | 34573.2 | 6 | 445 | Stroke too short, needs 260 mm (1.2). |
| BT1210-200-C5 | C5 ground | 200 | 12 | 10 | 14.31 | 2400 | 28800 | 15654.1 | 206.383 | 34573.2 | 6 | 470 | Stroke too short, needs 260 mm (1.2). Axial mode 206 Hz, under 220 (2.7). |
| BT1210-270-C5 | C5 ground | 270 | 12 | 10 | 14.31 | 2400 | 28800 | 9946.15 | 196.032 | 34573.2 | 6 | 490 | Axial mode 196 Hz, under 220 (2.7). |
| BT1210-350-C5 | C5 ground | 350 | 12 | 10 | 14.31 | 2400 | 28800 | 6554.13 | 185.917 | 34573.2 | 6 | 515 | Axial mode 186 Hz, under 220 (2.7). |
| BT1605-200-C5 | C5 ground | 200 | 16 | 5 | 14.48 | 4800 | 76800 | 18323 | 261.325 | 25152.9 | 6 | 545 | Stroke too short, needs 260 mm (1.2). 4,800 rpm, over every motor’s rated speed (2.3). Dia x speed 76,800 (2.6). |
| BT1605-270-C5 | C5 ground | 270 | 16 | 5 | 14.48 | 4800 | 76800 | 11968.9 | 249.511 | 25152.9 | 6 | 565 | 4,800 rpm, over every motor’s rated speed (2.3). Dia x speed 76,800 (2.6). |
| BT1605-350-C5 | C5 ground | 350 | 16 | 5 | 14.48 | 4800 | 76800 | 8052.32 | 237.792 | 25152.9 | 6 | 590 | 4,800 rpm, over every motor’s rated speed (2.3). Dia x speed 76,800 (2.6). |
| BT1610-200-C3 | C3 ground | 200 | 16 | 10 | 14.48 | 2400 | 38400 | 18323 | 259.353 | 48813.2 | 10 | 770 | Stroke too short, needs 260 mm (1.2). |
| BT1610-270-C3 | C3 ground | 270 | 16 | 10 | 14.48 | 2400 | 38400 | 11968.9 | 247.793 | 48813.2 | 10 | 798 |   |
| BT1610-350-C3 | C3 ground | 350 | 16 | 10 | 14.48 | 2400 | 38400 | 8052.32 | 236.304 | 48813.2 | 10 | 833 |   |
| BT1610-200-C5 | C5 ground | 200 | 16 | 10 | 14.48 | 2400 | 38400 | 18323 | 259.353 | 48813.2 | 7 | 570 | Stroke too short, needs 260 mm (1.2). |
| BT1610-270-C5 | C5 ground | 270 | 16 | 10 | 14.48 | 2400 | 38400 | 11968.9 | 247.793 | 48813.2 | 7 | 590 |   |
| BT1610-350-C5 | C5 ground | 350 | 16 | 10 | 14.48 | 2400 | 38400 | 8052.32 | 236.304 | 48813.2 | 7 | 615 |   |
| BT1610-200-C7 | C7 rolled | 200 | 16 | 10 | 14.48 | 2400 | 38400 | 18600.6 | 234.745 | 10,214,668.01 | 3 | 315 | Stroke too short, needs 260 mm (1.2). Rolled or has axial play of 0.05 mm (2.2). |
| BT1610-270-C7 | C7 rolled | 270 | 16 | 10 | 14.48 | 2400 | 38400 | 12150.3 | 226.313 | 10,214,668.01 | 3 | 335 | Rolled or has axial play of 0.05 mm (2.2). |
| BT1610-350-C7 | C7 rolled | 350 | 16 | 10 | 14.48 | 2400 | 38400 | 8174.32 | 217.707 | 10,214,668.01 | 3 | 360 | Rolled or has axial play of 0.05 mm (2.2). Axial mode 218 Hz, under 220 (2.7). |
| An empty result means the screw passes every rule of its own; the pairs below decide the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3  Screw and motor pairs, with the coupling that fits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Screw | Motor | Coupling \$ | Coupling inertia kg·m² | Load inertia kg·m² | Load / rotor | Peak torque Nm | 70 % of peak Nm | RMS torque Nm | 60 % of cont. Nm | Set price \$ | Price if it passes | Result |
| BT1202-120-C5 + HV-M04-005 | BT1202-120-C5 | HV-M04-005 | 78 | 0 | 0 | 2.3789 | 0.1252 | 0.336 | 0.0467 | 0.096 | 758 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). |
| BT1202-120-C5 + HV-M04-010 | BT1202-120-C5 | HV-M04-010 | 78 | 0 | 0 | 1.3745 | 0.1467 | 0.665 | 0.0559 | 0.192 | 778 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). |
| BT1202-120-C5 + HV-M06-020 | BT1202-120-C5 | HV-M06-020 | 96 | 0 | 0 | 0.7053 | 0.3344 | 1.337 | 0.1389 | 0.384 | 856 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). |
| BT1202-120-C5 + HV-M06-020K | BT1202-120-C5 | HV-M06-020K | 96 | 0 | 0 | 0.2894 | 0.5946 | 1.337 | 0.2549 | 0.384 | 889 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). |
| BT1202-120-C5 + HV-M06-040 | BT1202-120-C5 | HV-M06-040 | 96 | 0 | 0 | 0.403 | 0.4702 | 2.674 | 0.1994 | 0.762 | 939 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). |
| BT1202-120-C5 + HV-M08-075 | BT1202-120-C5 | HV-M08-075 | 0 | 0 | 0 | 0.0556 | 1.1601 | 5.012 | 0.5076 | 1.434 | 1007 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Life short (2.8). No bellows coupling fits (2.9). |
| BT1202-200-C5 + HV-M04-005 | BT1202-200-C5 | HV-M04-005 | 78 | 0 | 0 | 2.8707 | 0.1397 | 0.336 | 0.0529 | 0.096 | 783 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-200-C5 + HV-M04-010 | BT1202-200-C5 | HV-M04-010 | 78 | 0 | 0 | 1.6586 | 0.1612 | 0.665 | 0.0622 | 0.192 | 803 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-200-C5 + HV-M06-020 | BT1202-200-C5 | HV-M06-020 | 96 | 0 | 0 | 0.7852 | 0.3489 | 1.337 | 0.1453 | 0.384 | 881 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-200-C5 + HV-M06-020K | BT1202-200-C5 | HV-M06-020K | 96 | 0 | 0 | 0.3221 | 0.609 | 1.337 | 0.2614 | 0.384 | 914 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-200-C5 + HV-M06-040 | BT1202-200-C5 | HV-M06-040 | 96 | 0 | 0 | 0.4487 | 0.4846 | 2.674 | 0.2058 | 0.762 | 964 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-200-C5 + HV-M08-075 | BT1202-200-C5 | HV-M08-075 | 0 | 0 | 0 | 0.0691 | 1.1745 | 5.012 | 0.5141 | 1.434 | 1032 |   | Stroke too short, needs 260 mm (1.2). 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Axial mode 216 Hz, under 220 (2.7). Life short (2.8). No bellows coupling fits (2.9). |
| BT1202-270-C5 + HV-M04-005 | BT1202-270-C5 | HV-M04-005 | 78 | 0 | 0 | 3.3009 | 0.1523 | 0.336 | 0.0584 | 0.096 | 803 |   | 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Too near critical speed (2.6). Axial mode 206 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-270-C5 + HV-M04-010 | BT1202-270-C5 | HV-M04-010 | 78 | 0 | 0 | 1.9072 | 0.1738 | 0.665 | 0.0678 | 0.192 | 823 |   | 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Too near critical speed (2.6). Axial mode 206 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-270-C5 + HV-M06-020 | BT1202-270-C5 | HV-M06-020 | 96 | 0 | 0 | 0.8551 | 0.3616 | 1.337 | 0.151 | 0.384 | 901 |   | 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Too near critical speed (2.6). Axial mode 206 Hz, under 220 (2.7). Life short (2.8). |
| BT1202-270-C5 + HV-M06-020K | BT1202-270-C5 | HV-M06-020K | 96 | 0 | 0 | 0.3508 | 0.6217 | 1.337 | 0.267 | 0.384 | 934 |   | 12,000 rpm, over every motor’s rated speed (2.3). Dia x speed 144,000 (2.6). Too near critical speed (2.6). Axial mode 206 Hz, under 220 (2.7). Life short (2.8). |

… (154 more rows in the original file)

**Sheet: Opt Y drive**

| Options: Y screw, motor and coupling |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every screw, coupling and screw-and-motor pair in AP-112, checked live against the Y loads. A coupling is matched to each pair by bore and torque. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  Couplings, for the motor and screw now picked |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupling | Type | Bores mm | Rated Nm | Price \$ | Lead wk |   |   |   |   |   |   |   | Result |
| CB-20-08-08 | bellows | 8 / 8 | 1.5 | 78 | 3 |   |   |   |   |   |   |   | PICK |
| CB-25-08-10 | bellows | 8 / 10 | 2 | 84 | 3 |   |   |   |   |   |   |   | Bores do not fit, needs 8 / 8 (2.9). |
| CB-32-14-08 | bellows | 14 / 8 | 4.5 | 96 | 3 |   |   |   |   |   |   |   | Bores do not fit, needs 8 / 8 (2.9). |
| CB-32-14-10 | bellows | 14 / 10 | 4.5 | 96 | 3 |   |   |   |   |   |   |   | Bores do not fit, needs 8 / 8 (2.9). |
| CB-40-19-10 | bellows | 19 / 10 | 10 | 118 | 4 |   |   |   |   |   |   |   | Bores do not fit, needs 8 / 8 (2.9). |
| CH-20-08-08 | helical beam | 8 / 8 | 0.6 | 41 | 2 |   |   |   |   |   |   |   | Not a bellows type (2.9). |
| CH-32-14-10 | helical beam | 14 / 10 | 1.6 | 52 | 2 |   |   |   |   |   |   |   | Not a bellows type (2.9). Bores do not fit, needs 8 / 8 (2.9). |
| 2  Screws |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Screw | Grade | Stroke mm | Dia mm | Lead mm | Moving mass kg | Speed rpm | Dia x speed | 80 % of critical rpm | Axial mode Hz | Life km | Lead wk | Price \$ | Result |
| BT1202-120-C5 | C5 ground | 120 | 12 | 2 | 4.61 | 7200 | 86400 | 33674.7 | 404.487 | 9615.68 | 6 | 395 | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-200-C5 | C5 ground | 200 | 12 | 2 | 4.61 | 7200 | 86400 | 16932 | 380.335 | 9615.68 | 6 | 420 | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-270-C5 | C5 ground | 270 | 12 | 2 | 4.61 | 7200 | 86400 | 10758.1 | 362.409 | 9615.68 | 6 | 440 | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-350-C5 | C5 ground | 350 | 12 | 2 | 4.61 | 7200 | 86400 | 7089.16 | 344.731 | 9615.68 | 6 | 465 | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). Too near critical speed (2.6). |
| BT1205-120-C3 | C3 ground | 120 | 12 | 5 | 4.61 | 2880 | 34560 | 31133.2 | 391.315 | 29101.7 | 9 | 565 |   |
| BT1205-200-C3 | C3 ground | 200 | 12 | 5 | 4.61 | 2880 | 34560 | 15654.1 | 365.942 | 29101.7 | 9 | 600 |   |
| BT1205-270-C3 | C3 ground | 270 | 12 | 5 | 4.61 | 2880 | 34560 | 9946.15 | 347.369 | 29101.7 | 9 | 628 |   |
| BT1205-350-C3 | C3 ground | 350 | 12 | 5 | 4.61 | 2880 | 34560 | 6554.13 | 329.254 | 29101.7 | 9 | 663 |   |
| BT1205-120-C5 | C5 ground | 120 | 12 | 5 | 4.61 | 2880 | 34560 | 31133.2 | 391.315 | 29101.7 | 6 | 410 |   |
| BT1205-200-C5 | C5 ground | 200 | 12 | 5 | 4.61 | 2880 | 34560 | 15654.1 | 365.942 | 29101.7 | 6 | 435 |   |
| BT1205-270-C5 | C5 ground | 270 | 12 | 5 | 4.61 | 2880 | 34560 | 9946.15 | 347.369 | 29101.7 | 6 | 455 |   |
| BT1205-350-C5 | C5 ground | 350 | 12 | 5 | 4.61 | 2880 | 34560 | 6554.13 | 329.254 | 29101.7 | 6 | 480 |   |
| BT1210-120-C5 | C5 ground | 120 | 12 | 10 | 4.61 | 1440 | 17280 | 31133.2 | 388.476 | 56438.4 | 6 | 445 |   |
| BT1210-200-C5 | C5 ground | 200 | 12 | 10 | 4.61 | 1440 | 17280 | 15654.1 | 363.617 | 56438.4 | 6 | 470 |   |
| BT1210-270-C5 | C5 ground | 270 | 12 | 10 | 4.61 | 1440 | 17280 | 9946.15 | 345.379 | 56438.4 | 6 | 490 |   |
| BT1210-350-C5 | C5 ground | 350 | 12 | 10 | 4.61 | 1440 | 17280 | 6554.13 | 327.558 | 56438.4 | 6 | 515 |   |
| BT1605-200-C5 | C5 ground | 200 | 16 | 5 | 4.78 | 2880 | 46080 | 18323 | 454.832 | 33119.6 | 6 | 545 |   |
| BT1605-270-C5 | C5 ground | 270 | 16 | 5 | 4.78 | 2880 | 46080 | 11968.9 | 434.27 | 33119.6 | 6 | 565 |   |
| BT1605-350-C5 | C5 ground | 350 | 16 | 5 | 4.78 | 2880 | 46080 | 8052.32 | 413.874 | 33119.6 | 6 | 590 |   |
| BT1610-200-C3 | C3 ground | 200 | 16 | 10 | 4.78 | 1440 | 23040 | 18323 | 451.4 | 65393.2 | 10 | 770 |   |
| BT1610-270-C3 | C3 ground | 270 | 16 | 10 | 4.78 | 1440 | 23040 | 11968.9 | 431.28 | 65393.2 | 10 | 798 |   |
| BT1610-350-C3 | C3 ground | 350 | 16 | 10 | 4.78 | 1440 | 23040 | 8052.32 | 411.283 | 65393.2 | 10 | 833 |   |
| BT1610-200-C5 | C5 ground | 200 | 16 | 10 | 4.78 | 1440 | 23040 | 18323 | 451.4 | 65393.2 | 7 | 570 |   |
| BT1610-270-C5 | C5 ground | 270 | 16 | 10 | 4.78 | 1440 | 23040 | 11968.9 | 431.28 | 65393.2 | 7 | 590 |   |
| BT1610-350-C5 | C5 ground | 350 | 16 | 10 | 4.78 | 1440 | 23040 | 8052.32 | 411.283 | 65393.2 | 7 | 615 |   |
| BT1610-200-C7 | C7 rolled | 200 | 16 | 10 | 4.78 | 1440 | 23040 | 18600.6 | 408.57 | 174,448,471.31 | 3 | 315 | Rolled or has axial play of 0.05 mm (2.2). |
| BT1610-270-C7 | C7 rolled | 270 | 16 | 10 | 4.78 | 1440 | 23040 | 12150.3 | 393.894 | 174,448,471.31 | 3 | 335 | Rolled or has axial play of 0.05 mm (2.2). |
| BT1610-350-C7 | C7 rolled | 350 | 16 | 10 | 4.78 | 1440 | 23040 | 8174.32 | 378.916 | 174,448,471.31 | 3 | 360 | Rolled or has axial play of 0.05 mm (2.2). |
| An empty result means the screw passes every rule of its own; the pairs below decide the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3  Screw and motor pairs, with the coupling that fits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Screw | Motor | Coupling \$ | Coupling inertia kg·m² | Load inertia kg·m² | Load / rotor | Peak torque Nm | 70 % of peak Nm | RMS torque Nm | 60 % of cont. Nm | Set price \$ | Price if it passes | Result |
| BT1202-120-C5 + HV-M04-005 | BT1202-120-C5 | HV-M04-005 | 78 | 0 | 0 | 2.0009 | 0.1115 | 0.336 | 0.0415 | 0.096 | 758 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-120-C5 + HV-M04-010 | BT1202-120-C5 | HV-M04-010 | 78 | 0 | 0 | 1.1561 | 0.133 | 0.665 | 0.0508 | 0.192 | 778 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-120-C5 + HV-M06-020 | BT1202-120-C5 | HV-M06-020 | 96 | 0 | 0 | 0.6439 | 0.3207 | 1.337 | 0.1337 | 0.384 | 856 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-120-C5 + HV-M06-020K | BT1202-120-C5 | HV-M06-020K | 96 | 0 | 0 | 0.2642 | 0.5808 | 1.337 | 0.2498 | 0.384 | 889 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-120-C5 + HV-M06-040 | BT1202-120-C5 | HV-M06-040 | 96 | 0 | 0 | 0.3679 | 0.4564 | 2.674 | 0.1943 | 0.762 | 939 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-120-C5 + HV-M08-075 | BT1202-120-C5 | HV-M08-075 | 0 | 0 | 0 | 0.0453 | 1.1463 | 5.012 | 0.5025 | 1.434 | 1007 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). No bellows coupling fits (2.9). |
| BT1202-200-C5 + HV-M04-005 | BT1202-200-C5 | HV-M04-005 | 78 | 0 | 0 | 2.4927 | 0.1259 | 0.336 | 0.0477 | 0.096 | 783 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-200-C5 + HV-M04-010 | BT1202-200-C5 | HV-M04-010 | 78 | 0 | 0 | 1.4402 | 0.1474 | 0.665 | 0.0571 | 0.192 | 803 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-200-C5 + HV-M06-020 | BT1202-200-C5 | HV-M06-020 | 96 | 0 | 0 | 0.7238 | 0.3352 | 1.337 | 0.1402 | 0.384 | 881 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-200-C5 + HV-M06-020K | BT1202-200-C5 | HV-M06-020K | 96 | 0 | 0 | 0.2969 | 0.5953 | 1.337 | 0.2563 | 0.384 | 914 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-200-C5 + HV-M06-040 | BT1202-200-C5 | HV-M06-040 | 96 | 0 | 0 | 0.4136 | 0.4709 | 2.674 | 0.2007 | 0.762 | 964 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-200-C5 + HV-M08-075 | BT1202-200-C5 | HV-M08-075 | 0 | 0 | 0 | 0.0587 | 1.1608 | 5.012 | 0.509 | 1.434 | 1032 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). No bellows coupling fits (2.9). |
| BT1202-270-C5 + HV-M04-005 | BT1202-270-C5 | HV-M04-005 | 78 | 0 | 0 | 2.9229 | 0.1386 | 0.336 | 0.0532 | 0.096 | 803 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-270-C5 + HV-M04-010 | BT1202-270-C5 | HV-M04-010 | 78 | 0 | 0 | 1.6888 | 0.1601 | 0.665 | 0.0626 | 0.192 | 823 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-270-C5 + HV-M06-020 | BT1202-270-C5 | HV-M06-020 | 96 | 0 | 0 | 0.7937 | 0.3478 | 1.337 | 0.1458 | 0.384 | 901 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |
| BT1202-270-C5 + HV-M06-020K | BT1202-270-C5 | HV-M06-020K | 96 | 0 | 0 | 0.3256 | 0.6079 | 1.337 | 0.2619 | 0.384 | 934 |   | 7,200 rpm, over every motor’s rated speed (2.3). Dia x speed 86,400 (2.6). |

… (154 more rows in the original file)

**Sheet: Notes**

| Notes |   |
|---|---|
| Readings of the documents, points for detailing, and what the numbers leave out. |   |
| How the documents were read |   |
| 1 | The objective is fixed over the X guide centre line (layout note 1). So the work stays at Y = 0: the X yaw arm is 105 mm whatever Y does, and X roll gives no height change at the stone. |
| 2 | The Y scale rides on the X carriage, so its distance from the work changes as X moves. At the field edge it is 95 + 70 = 165 mm. This is the largest lever in the Y budget. |
| 3 | Errors count from the first fiducial, which sits in a corner of the field. Temperature therefore acts over the full 140 mm in X and 88 mm in Y. |
| 4 | The stage temperature is T2, beside the tray nest. Its highest reading was 22.10 °C on 22 Oct at 16:40. The five blank readings were left blank. The probe tolerance of 0.05 °C is not added; it would change the X estimate by about 0.01 µm. |
| 5 | The moving share of the cable chain, 0.45 kg, is carried on X only. The drawing lists it with the X carriage items. Putting it on Y as well would still leave the Y axial mode far above 220 Hz. |
| 6 | The torque figures divide by the 0.90 screw efficiency when the motor drives the load, and multiply by it when the load drives back during slowing down. |
| 7 | The long moves set the top speed. The 18 mm step in 0.15 s sets the highest acceleration, 3.6 m/s², and so the peak torque, inertia torque and survey heating. |
| For detailing |   |
| 1 | X travel runs from -80 to +180 mm about the field centre, so centre the X screw stroke and the scale measuring length on X = +50. That leaves 5 mm spare at each end. The 520 mm rails also centre on X = +50. |
| 2 | Y travel runs from -54 to +54 mm. Centre the Y screw stroke, scale and rails on Y = 0. The 120 mm stroke and scale leave 6 mm spare at each end. |
| 3 | The X rail needs 468 mm and the Y rail 276 mm. The next shorter X rail, 460 mm, is 8 mm too short. |
| 4 | Y must be set square to X within ±10 µrad at assembly. The X budget depends on it. |
| What these numbers leave out |   |
| 1 | Bending of the base and plates as the load moves, and drift while the machine warms up, are not in DS-07’s budget and are not included here. |
| 2 | The temperatures are one October week from Station 2, with the HVAC on its winter setting. No summer data was available. The Error budget sheet shows how warm the stage can get before R3 is at risk. |
| 3 | Drives, cables, limit switches, laser safety and the objective mount are separate jobs and are not in the parts total. |
| 4 | Couplings on the pair tables are matched by bore and torque and assume AP-112 lists only one bellows coupling for each pair of bores, as rev 9 does. |

… (6 more sheets in the original file: AP Guides, AP Screws, AP Motors, AP Couplings, AP Scales, Temps)
