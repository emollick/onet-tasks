# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-0417\_parts\_memo.docx

[Open the file](output/FS-0417_parts_memo.docx) · Word document, 42 KB

**Memo: parts for the servo unloaders, presses 7 to 12**

To: Rosemary White. Cc: Grace Freeman, Hiroshi Bennett, Kevin Ramirez, Terrence Russell, Janice, Bryan Lee  
November 18, 2026. Spec: FS-0417 rev C. Numbers: FS-0417_requisition_and_sizing.xlsx

The package below meets every clause of the spec except the 7-inch window. It costs **\$77,958** with spares, \$1,042 under the approved \$79,000. If Kevin orders on November 23, the last parts reach the dock on **December 28**, one week before your deadline. The 12-inch and 10-inch windows are met. The 7-inch window comes out at 2.13 s against 1.95 s.

##### Decisions I need from you

1.  **Release the order on November 23, and ask Kessling to hold the stock now.** We need 13 of their 14 KSM-04-M-B motors, 7 of 8 KSM-10-M and 7 of 9 dual drives. They hold stock only until November 24. Anything we miss takes 10 to 12 weeks, and the next shutdown is July. One check comes first: the pit length, under “Assumptions and open points”.

2.  **Accept a 2.13 s window for 7-inch.** The 0.18 s goes straight onto the cycle: about 15.5 press-hours a year, or \$3,700 at the planning value. No part on the quotes fixes it. The cup limits and the belt module’s 15 m/s² limit need 2.11 s on their own. Even with no cup limit on X, it would be 2.00 s.

3.  **Approve the new move times** below, so Terrence can program them. The October chart brings the disc back too hard on three of the four formats (9.1 m/s² against 6.5 on 12-inch 140 g).

4.  **Give two stack-safety items an owner:** a pin or prop to back up the lift bracket, and the door circuit that sets the brake and clamp. Both are outside this order, and Grace’s question is not fully answered without them.

##### What I picked and why

| **Axis** | **Parts (each press)**                                                                              | **Why**                                                                                                                                                                                                     | **Peak margin (min 1.2)** | **RMS or steady load (max 80 %)** |
|----------|-----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|-----------------------------------|
| X        | KSM-10-M motor, PLA-090-05 gearhead, LB-80-1500 module with GK-80-090, KSD-10-E drive               | Moves 42.6 kg. The disc comes back gently, so the empty arm has to go out in 0.49 s: 14.6 m/s² and 3,580 rpm. This is the only quoted motor and ratio that does it on our voltage within the inertia limit. | 1.28                      | 32 %                              |
| Z        | KSM-04-M-B motor with brake, LS-80-10-200 module with MK-80-060, dual drive KSD-2X04-E              | The head hangs 185 mm off the rail, so X acceleration twists the Z carriage. LS-80 uses 70 % of its moment limit. The motor is the same part as S.                                                          | 4.4                       | 34 %                              |
| C        | KSM-04-M motor, PLA-060-10 gearhead, second half of the dual drive                                  | 15.5 N·m while cutting. 10:1 brings the platen inertia to 12.3 times the rotor (15 allowed); 7:1 does not.                                                                                                  | 2.4                       | 25 %                              |
| S        | KSM-04-M-B motor with brake, LS-110-05-500 module with MK-110-060, LC-25 rail clamp, KSD-04-E drive | Full stack is 85 kg (835 N). Two separate devices can each hold it. Its own drive lets the stack door stop S and nothing else.                                                                              | 4.7                       | 61 %                              |

All of this is checked at 195.8 V, the lowest voltage logged with the plant running, and at 51 °C (X, Z) and 46 °C (C, S). The three drives take 235 of the 240 mm in the panel. X and S each get an RR-060-47 braking resistor, mounted outside the panel. Spares are one of each motor and drive, and one flexing Z cable set.

##### Move times for Terrence to program

| **Format**     | **X out, empty** | **Z down**      | **Z up**        | **X back, with disc** | **Window** | **Allowed** | **Disc acceleration / limit** |
|----------------|------------------|-----------------|-----------------|-----------------------|------------|-------------|-------------------------------|
| 12-inch, 140 g | **0.49** (0.61)  | 0.32            | 0.32            | **0.74** (0.62)       | 2.27 s     | 2.27 s      | 6.4 / 6.5 m/s²                |
| 12-inch, 180 g | **0.60** (0.66)  | **0.32** (0.35) | **0.32** (0.35) | **0.81** (0.69)       | 2.45 s     | 2.45 s      | 5.3 / 5.5 m/s²                |
| 10-inch        | 0.66             | 0.36            | 0.36            | 0.67                  | 2.45 s     | 2.45 s      | 7.8 / 8.0 m/s²                |
| 7-inch         | **0.49** (0.47)  | 0.32            | 0.32            | **0.60** (0.44)       | **2.13 s** | 1.95 s      | 9.8 / 10.0 m/s²               |

Seconds. Bold is changed, with the October value in brackets. Settle (0.10) and vacuum (0.30) are fixed and included. Everything after “head at T” stays as charted. Z never goes above 4.8 m/s² (limit 5.0). The windows have no slack, so a longer settle or valve delay shows up in the cycle.

##### Grace’s question: what holds the stack up with the door open?

Two things, and either one alone holds a full stack. The **rail clamp** grips the guide rail directly with 1,500 N, 1.8 times the load. The **motor brake** holds through the screw with 1,885 N at the platform, 2.3 times the load. Both are set by springs, so losing power or air sets them.

| **If this gives out**                                | **What still holds the platform**                                           |
|------------------------------------------------------|-----------------------------------------------------------------------------|
| S drive, motor, brake, coupling, screw or nut        | Rail clamp                                                                  |
| Rail clamp or its air valve                          | Motor brake, through the screw                                              |
| Power or air                                         | Motor brake and rail clamp                                                  |
| **Lift bracket, or the module carriage it bolts to** | **Nothing in this order.** Both devices hold the carriage, not the platform |

So the answer is yes for the drive train, power and air, and **not yet for the bracket and carriage**. A stronger bracket is still one part. I recommend a pin or prop under the platform, in place before anyone reaches in. It belongs to the frame design, so Janice would draw it.

The door circuit must stop S, set the brake and the clamp through separate outputs, and only then cut torque, without relying on the PLC. Each device also needs testing alone, at an interval Grace sets. Otherwise a weak one stays hidden behind the other. The press, arm and trim table keep running with the stack door open, as Grace and Earl asked.

##### What I turned down

- **The stores motors and gearheads on X (Hiroshi).** Sorry, they won’t do it. At 7:1 the motor has to turn 5,000 rpm, where on our voltage it gives 1.6 N·m and the move needs 3.7. The best they can do is 0.58 s, which puts 12-inch 140 g over its window by 0.09 s. That costs \$11,100 a year to save \$6,576 once. They would turn the trim table, but that takes a second 75 mm drive, and the panel would need at least 260 mm.

- **LB-110 for X:** 10 weeks, so February 1. **LB-65:** too weak in roll and belt force.

- **LS-65 for Z:** more than twice its moment limit. **KSM-02-M-B for Z:** 3 in stock, the rest in 10 weeks.

- **LS-80 with the LC-20 clamp for S:** saves \$759 a press, but the clamp holds 700 N and the stack weighs 808 N on that module.

- **Z and S on the dual drive:** same width, but it has one safe-torque-off input, so the stack door would stop Z and the press with it.

- **Incremental motors and EtherCAT drives:** cheaper, but they miss clauses 3.8 (no homing) and 6.1 (EtherNet/IP).

##### How the package sits against the spec

| **Clause** | **Asked for**                                        | **This package**                                                  | **Status**  |
|------------|------------------------------------------------------|-------------------------------------------------------------------|-------------|
| 3.1        | Windows: 2.27 and 2.45 s (12-inch), 2.45 s (10-inch) | The same, with no slack                                           | Met         |
| 3.1        | Window: 1.95 s (7-inch)                              | 2.13 s. Costs about \$3,700 a year                                | **Not met** |
| 4          | Disc acceleration limits                             | Up to 99 % of the limit                                           | Met         |
| 5.1, 5.2   | Peak margin 1.2, steady load 80 %                    | Lowest margin 1.28 (X), highest load 61 % (S)                     | Met         |
| 5.3        | Makers’ limits                                       | Tightest is X acceleration, 14.6 of 15 m/s²                       | Met         |
| 3.8, 3.9   | No homing after a power cut, Z and S do not fall     | Multi-turn encoders on all axes. Brake on Z, brake and clamp on S | Met         |
| 6          | EtherNet/IP, panel space, spare breaker              | Yes. 235 of 240 mm, 15 of 20 A at full rated output               | Met         |
| 7.1        | On dock January 4                                    | December 28                                                       | Met         |
| 7.3, 7.4   | Spares, at most three motor part numbers             | All spares in, three numbers                                      | Met         |
| 7.5        | \$79,000                                             | \$77,958                                                          | Met         |

##### Assumptions and open points

- **Check before ordering:** the Torvane sheet does not give the overall length of LS-110-05-500. Janice needs their drawing to confirm it clears the 560 mm pit.

- **Masses:** the arm can gain 3.7 kg before X drops below the 1.2 margin. Janice, please tell us if a mass moves.

- **Voltage and heat:** I scaled motor speed with voltage and reduced continuous torque for temperature, because the Kessling extract gives no curves for either. I left out the 118 V dip on August 16, when the plant was down. The X motor has no temperature reading, so I used the arm park’s 51 °C. Kevin could ask Kessling to confirm the X motor before the 23rd.

- **At start-up:** Bryan should measure panel temperature again. It reached 47 °C before the drives go in, and they are rated to 50 °C.

- **Two cost options:** the X resistors (\$444) can come out if Kessling confirms the drive’s built-in one takes 125 J per stop. A spare rail clamp (\$585, 5 weeks) is not in the order but would fit the budget.

- **Not in this order:** one air valve per clamp, vented when off. Stores has eight 3/2 valves, but they are marked for the drop valves.

## FS-0417\_requisition\_and\_sizing.xlsx

[Open the file](output/FS-0417_requisition_and_sizing.xlsx) · Excel workbook, 81 KB

**Sheet: Requisition**

| Fessler Record Pressing Company |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Purchase requisition |   |   |   |   |   |   |   |   |   |   |
| Project: | FS-0417 servo unloaders, presses 7 to 12 |   | Requested by: |   |   |   | Date: | 2026-11-18 |   |   |
| Line | Part number | Description | Vendor | Axis / use | Qty per press | Spares | Total qty | Unit price, USD | Extended, USD | Expected on dock |
| 1 | KSM-10-M | Servo motor 1.0 kW, absolute | Kessling | X | 1 | 1 | 7 | 612 | 4284 | stock |
| 2 | KSM-04-M-B | Servo motor 400 W, absolute, holding brake | Kessling | Z, S | 2 | 1 | 13 | 438 | 5694 | stock |
| 3 | KSM-04-M | Servo motor 400 W, absolute | Kessling | C | 1 | 1 | 7 | 366 | 2562 | stock |
| 4 | KSD-10-E | Servo drive 1.0 kW, EtherNet/IP | Kessling | X | 1 | 1 | 7 | 742 | 5194 | stock |
| 5 | KSD-2X04-E | Dual-axis servo drive 2 x 400 W, EtherNet/IP | Kessling | Z + C, dual | 1 | 1 | 7 | 868 | 6076 | stock |
| 6 | KSD-04-E | Servo drive 400 W, EtherNet/IP | Kessling | S | 1 | 1 | 7 | 528 | 3696 | stock |
| 7 | RR-060-47 | Braking resistor 60 W, 47 ohm | Kessling | X, S | 2 | 0 | 12 | 74 | 888 | stock |
| 8 | KSC-P8-S-05 | Power cable, 80/100 frame, fixed, 5 m | Kessling | X | 1 | 0 | 6 | 58 | 348 | stock |
| 9 | KSC-B6-F-10 | Power + brake cable, 60 frame, flex, 10 m | Kessling | Z, flexing | 1 | 1 | 7 | 156 | 1092 | stock |
| 10 | KSC-P6-S-05 | Power cable, 60 frame, fixed, 5 m | Kessling | C | 1 | 0 | 6 | 46 | 276 | stock |
| 11 | KSC-B6-S-10 | Power + brake cable, 60 frame, fixed, 10 m | Kessling | S | 1 | 0 | 6 | 88 | 528 | stock |
| 12 | KSC-E-S-05 | Encoder cable with battery, fixed, 5 m | Kessling | X, C | 2 | 0 | 12 | 52 | 624 | stock |
| 13 | KSC-E-F-10 | Encoder cable with battery, flex, 10 m | Kessling | Z, flexing | 1 | 1 | 7 | 142 | 994 | stock |
| 14 | KSC-E-S-10 | Encoder cable with battery, fixed, 10 m | Kessling | S | 1 | 0 | 6 | 78 | 468 | stock |
| 15 | PLA-090-05 | Planetary gearhead, 90 frame, 5:1 | Ardenne | X | 1 | 0 | 6 | 465 | 2790 | stock |
| 16 | PLA-060-10 | Planetary gearhead, 60 frame, 10:1 | Ardenne | C | 1 | 0 | 6 | 312 | 1872 | stock |
| 17 | LB-80-1500 | Belt module 80, 1500 mm stroke | Torvane | X | 1 | 0 | 6 | 2180 | 13080 | 2026-12-21 |
| 18 | GK-80-090 | Gearhead mounting kit, LB-80 to PLA-090 | Torvane | X | 1 | 0 | 6 | 148 | 888 | 2026-12-14 |
| 19 | LS-80-10-200 | Screw module 80, 10 mm lead, 200 mm stroke | Torvane | Z | 1 | 0 | 6 | 1395 | 8370 | 2026-12-21 |
| 20 | MK-80-060 | Motor mount and coupling kit, LS-80 to 60 frame | Torvane | Z | 1 | 0 | 6 | 96 | 576 | 2026-12-14 |
| 21 | LS-110-05-500 | Screw module 110, 5 mm lead, 500 mm stroke | Torvane | S | 1 | 0 | 6 | 2240 | 13440 | 2026-12-28 |
| 22 | MK-110-060 | Motor mount and coupling kit, LS-110 to 60 frame | Torvane | S | 1 | 0 | 6 | 118 | 708 | 2026-12-14 |
| 23 | LC-25 | Rail clamp, fits LS-110 | Torvane | S | 1 | 0 | 6 | 585 | 3510 | 2026-12-28 |
| 24 |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | TOTAL | 77958 |   |
| Prices and lead times: quotes of November 10, 2026 (KM-Q-26-11873, AG44190, TL-260618-2). Before tax and freight. |   |   |   |   |   |   |   |   |   |   |
| LC-25: 2 of the 6 are in stock. The date is for the other 4. Please ask Torvane to ship the 2 now. |   |   |   |   |   |   |   |   |   |   |
| Stock holds end November 24. Ask Kessling to hold KSM-04-M-B (13 of 14), KSM-10-M (7 of 8) and KSD-2X04-E (7 of 9) today. |   |   |   |   |   |   |   |   |   |   |
| No stores parts are used. The memo and the "Options turned down" sheet say why. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Summary**

| Sizing summary, per axis |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live: every number on this sheet comes from the sheets behind it. |   |   |   |   |   |   |
| Axis | Selected parts | Load that decided it | Peak margin (min 1.2) | RMS or steady (max 80 %) | Inertia ratio / allowed | Why this one |
| X | KSM-10-M, PLA-090-05, LB-80-1500, GK-80-090, KSD-10-E | 42.6 kg at 14.6 m/s², 3,582 rpm | 1.2844 | 0.3161 | 7.7 / 10 | The disc can only come back at 6.5 m/s², so the empty arm has to go out in 0.49 s |
| Z | KSM-04-M-B, LS-80-10-200, MK-80-060, half of KSD-2X04-E | 13.9 kg, roll 35 N·m when X accelerates | 4.4451 | 0.3429 | 1.4 / 15 | LS-65 is too weak in roll. Motor shared with S |
| C | KSM-04-M, PLA-060-10, half of KSD-2X04-E | 15.5 N·m while cutting | 2.3837 | 0.2521 | 12.3 / 15 | 10:1 is the only quoted 60-frame ratio that keeps platen inertia in limits |
| S | KSM-04-M-B, LS-110-05-500, MK-110-060, LC-25, KSD-04-E | 85.1 kg = 835 N | 4.6709 | 0.6114 | 5.8 / 15 | Two separate devices each hold the full stack. Only LC-25 is strong enough, and it fits only LS-110 |
| Package |   |   |   |   |   |   |
| Order total, \$ | 77958 | Approved: \$79,000 |   |   |   |   |
| Last parts on dock | 2026-12-28 | Needed: January 4, 2027 |   |   |   |   |
| Spec clauses not met | 1 | The 7-inch window |   |   |   |   |
| X: spare mass, 12-inch, kg | 3.7415 | How much the arm can grow before the X motor margin drops under 1.2 |   |   |   |   |
| 7-inch over window, s | 0.18 | No motor can fix this: see Moves |   |   |   |   |
| How to use this workbook |   |   |   |   |   |   |
| Change a mass, a limit or a site value on Inputs, and a move time on Moves. Those cells are blue on cream. |   |   |   |   |   |   |
| Each axis sheet has its selected parts at the top as drop-downs. Try another part there and watch the checks. |   |   |   |   |   |   |
| Requisition quantities and part numbers do not follow the drop-downs. If a selection changes, change the requisition too. |   |   |   |   |   |   |
| OK and NO are live. NO on a row means a rule or a maker's limit is broken. |   |   |   |   |   |   |
| Sheets: Requisition, Summary, Moves, Inputs, one per axis, Drives and panel, Options turned down, Stock and delivery, Spec check, Catalog data, and Kevin's filling-in notes. |   |   |   |   |   |   |

**Sheet: Moves**

| Move times to program |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trapezoid with equal thirds: peak acceleration 4.5 d/t², peak speed 1.5 d/t (spec 3.3). Blue cells are yours to change. |   |   |   |   |   |   |   |   |   |   |   |   |
| Program these times |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Axis | Move | Distance, mm | 12-inch 140 g, s | 12-inch 180 g, s | 10-inch, s | 7-inch, s | In window? | Chart was: 12-inch 140 g | Chart was: 12-inch 180 g | Chart was: 10-inch | Chart was: 7-inch |
| 1 | X | T to P, head empty | 780 | 0.49 | 0.6 | 0.66 | 0.49 | yes | 0.61 | 0.66 | 0.66 | 0.47 |
| 2 |   | settle |   | 0.1 | 0.1 | 0.1 | 0.1 | yes | 0.1 | 0.1 | 0.1 | 0.1 |
| 3 | Z | down to disc | 110 | 0.32 | 0.32 | 0.36 | 0.32 | yes | 0.32 | 0.35 | 0.36 | 0.32 |
| 4 |   | vacuum on |   | 0.3 | 0.3 | 0.3 | 0.3 | yes | 0.3 | 0.3 | 0.3 | 0.3 |
| 5 | Z | up with disc | 110 | 0.32 | 0.32 | 0.36 | 0.32 | yes | 0.32 | 0.35 | 0.36 | 0.32 |
| 6 | X | P to T, with disc | 780 | 0.74 | 0.81 | 0.67 | 0.6 | yes | 0.62 | 0.69 | 0.67 | 0.44 |
|   |   | WINDOW TOTAL |   | 2.27 | 2.45 | 2.45 | 2.13 |   | 2.27 | 2.45 | 2.45 | 1.95 |
| 7 | Z | down, release, up at T | 60 | 1 | 1 | 1 | 1 | no | 1 | 1 | 1 | 1 |
| 8 | C | trim |   | 3 | 3 | 3 | 3 | no | 3 | 3 | 3 | 3 |
| 9 | Z | down, vacuum, up at T | 60 | 1.1 | 1.1 | 1.1 | 1.1 | no | 1.1 | 1.1 | 1.1 | 1.1 |
| 10 | X | T to S, with disc | 560 | 0.9 | 0.9 | 0.9 | 0.9 | no | 0.9 | 0.9 | 0.9 | 0.9 |
| 11 | Z | down, release, up at S | 150 | 1.4 | 1.4 | 1.4 | 1.4 | no | 1.4 | 1.4 | 1.4 | 1.4 |
| 12 | X | S to T, head empty | 560 | 0.9 | 0.9 | 0.9 | 0.9 | no | 0.9 | 0.9 | 0.9 | 0.9 |
| 13 | S | index |   | 0.4 | 0.4 | 0.4 | 0.4 | no | 0.4 | 0.4 | 0.4 | 0.4 |
| Bold blue = changed from the October chart. Only X and Z moves inside the window change. Z at T stays 60 mm in 0.40 s each way and at S 150 mm in 0.60 s each way, plus valve time. |   |   |   |   |   |   |   |   |   |   |   |   |
| Window result |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch |   |   |   |   |   |
| Window allowed, s |   |   |   | 2.27 | 2.45 | 2.45 | 1.95 |   |   |   |   |   |
| Window with these times, s |   |   |   | 2.27 | 2.45 | 2.45 | 2.13 |   |   |   |   |   |
| Over the window, s |   |   |   | 0 | 0 | 0 | 0.18 |   |   |   |   |   |
| Window met? |   |   |   | OK | OK | OK | NO |   |   |   |   |   |
| Press-hours lost a year |   |   |   | 0 | 0 | 0 | 15.5 |   |   |   |   |   |
| Cost a year at planning value, \$ |   |   |   | 0 | 0 | 0 | 3720 |   |   |   |   |   |
| Accelerations against the limits |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch |   | Chart was: 12-inch 140 g | Chart was: 12-inch 180 g | Chart was: 10-inch | Chart was: 7-inch |
| X, T to P, empty, m/s² |   |   |   | 14.6189 | 9.75 | 8.0579 | 14.6189 |   | 9.4329 | 8.0579 | 8.0579 | 15.8895 |
| limit (module) |   |   |   | 15 | 15 | 15 | 15 |   |   |   |   |   |
| within limit? |   |   |   | OK | OK | OK | OK |   | OK | OK | OK | NO |
| Z, down to disc, m/s² |   |   |   | 4.834 | 4.834 | 3.8194 | 4.834 |   | 4.834 | 4.0408 | 3.8194 | 4.834 |
| limit (cups, spec 4) |   |   |   | 5 | 5 | 5 | 5 |   |   |   |   |   |
| within limit? |   |   |   | OK | OK | OK | OK |   | OK | OK | OK | OK |
| Z, up with disc, m/s² |   |   |   | 4.834 | 4.834 | 3.8194 | 4.834 |   | 4.834 | 4.0408 | 3.8194 | 4.834 |
| limit (cups, spec 4) |   |   |   | 5 | 5 | 5 | 5 |   |   |   |   |   |
| within limit? |   |   |   | OK | OK | OK | OK |   | OK | OK | OK | OK |
| X, P to T, with disc, m/s² |   |   |   | 6.4098 | 5.3498 | 7.8191 | 9.75 |   | 9.1311 | 7.3724 | 7.8191 | 18.1302 |
| limit (disc, spec 4) |   |   |   | 6.5 | 5.5 | 8 | 10 |   |   |   |   |   |
| within limit? |   |   |   | OK | OK | OK | OK |   | NO | NO | OK | NO |
| Shortest possible window, by physics (handling limits and the 15 m/s² module limit only) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch |   |   |   |   |   |
| Shortest window, s |   |   |   | 2.2479 | 2.3119 | 2.1754 | 2.1055 |   |   |   |   |   |
| Can the window be met at all? |   |   |   | OK | OK | OK | NO |   |   |   |   |   |
| Shortest window if the disc limit on X were lifted altogether, s |   |   |   | 1.9968 | 1.9968 | 1.9968 | 1.9968 |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: masses, site conditions, limits |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue on cream = input. Change a mass here and every sheet behind the requisition follows. |   |   |   |   |   |
| Supply and temperature (Site survey, LP-3B log) |   |   |   |   |   |
| Item | Value | Unit |   |   | Source or reason |
| Voltage the motor curves are drawn for | 230 | V |   |   | Kessling KM-210 page 1 |
| Lowest supply voltage with the plant running | 195.8 | V |   |   | Lowest 200 ms line-to-line value in the log, August 10 to 23. The 118.4 V reading on Sunday August 16 at 03:10 is left out: utility recloser, plant down. |
| Speed scale on the motor curves | 0.8513 |   |   |   | At lower voltage the knee (3000 rpm) and top speed (6000 rpm) move down in proportion. Torque below the knee does not change. |
| Catalog ambient | 40 | °C |   |   | Kessling KM-210 |
| Winding limit, class F | 155 | °C |   |   | Kessling KM-210 |
| Ambient at X and Z motors | 51 | °C |   |   | Survey: highest at arm park. The survey gives no reading for the X motor at the beam end, so the hotter value is used. |
| Ambient at C and S motors | 46 | °C |   |   | Survey: highest in trim and stack area |
| Continuous torque factor, X and Z | 0.951 |   |   |   | Same winding temperature at higher ambient: torque falls with the square root of the allowed rise. Assumption: the catalog extract gives no derating curve. |
| Continuous torque factor, C and S | 0.9736 |   |   |   | As above |
| Gravity | 9.81 | m/s² |   |   |   |
| Sizing rules (spec section 5) |   |   |   |   |   |
| Peak torque margin required | 1.2 | x |   |   | 5.1 |
| RMS or steady torque, highest share of continuous | 0.8 |   |   |   | 5.2 |
| Extra friction on X, hoses and carrier | 20 | N |   |   | 5.5 |
| Extra friction on Z | 10 | N |   |   | 5.5 |
| Formats |   |   |   |   |   |
|   | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Source |
| Cycle, s | 24 | 30 | 22 | 18 | B-line formats |
| Window, s | 2.27 | 2.45 | 2.45 | 1.95 | B-line formats |
| Disc with flash, kg | 0.17 | 0.215 | 0.13 | 0.06 | B-line formats |
| Disc trimmed, kg | 0.14 | 0.18 | 0.1 | 0.042 | B-line formats |
| Pressed per year, Line B | 1850000 | 640000 | 85000 | 310000 | B-line formats, 2026 plan |
| X limit with disc, m/s² | 6.5 | 5.5 | 8 | 10 | Spec section 4 |
| Z limit, always, m/s² | 5 | 5 | 5 | 5 | Spec section 4 |
| Take-off head, kg | 12.8 | 12.8 | 11.6 | 10.3 | U104-101, -102, -103 |
| Masses moving on X (U104 mass properties) |   |   |   |   |   |
| U104-010 X-Z bracket | 9.6 | kg |   |   |   |
| U104-014 Vacuum generator, valves, manifold | 2.3 | kg |   |   |   |
| U104-017 Cable carrier, moving share | 1.9 | kg |   |   |   |
| U104-018 Chilled water hoses, moving share | 1.4 | kg |   |   |   |
| Masses moving on S |   |   |   |   |   |
| U104-201 Stack platform | 13.5 | kg |   |   |   |
| U104-204 Guide bushes and lift bracket | 8.2 | kg |   |   |   |
| U104-207 Stack spindle | 4.6 | kg |   |   |   |
| U104-210 Cooling plate, each | 1.72 | kg |   |   |   |
| Cooling plates in a full stack | 21 |   |   |   | Spec 3.7 |
| Discs in a full stack | 100 |   |   |   | Spec 3.7; heaviest is 180 g |
| Centers of gravity (U104 mass properties) |   |   |   |   |   |
| Carried by X: sideways from carriage face | 165 | mm |   |   | Along travel: 0 for both assemblies |
| Carried by X: below carriage face | 210 | mm |   |   |   |
| Head on Z: out from rail face | 185 | mm |   |   | Sideways, across X. X acceleration turns this into roll on the Z rail. |
| Head on Z: below carriage face | 120 | mm |   |   |   |
| Allowance added to the X values | 10 | mm |   |   | "Within 10 mm for any of the Z sizes" |
| Trim and stack duty |   |   |   |   |   |
| Platen and chuck inertia | 0.048 | kg·m² |   |   | Spec 3.6 |
| Knife force | 95 | N |   |   | Spec 3.6, rev B |
| Cutting diameter | 302 | mm |   |   | Spec 3.6 |
| Bearing and seal drag | 1.2 | N·m |   |   | Spec 3.6 |
| Platen speed | 120 | rpm |   |   | Spec 3.6 |
| Time to speed | 0.25 | s |   |   | Spec 3.6. The same time is assumed for the stop. |
| Cut length | 1.75 | turns |   |   | Spec 3.6 |
| Stack change travel | 420 | mm |   |   | Spec 3.7 |
| Lower full stack in | 6 | s |   |   | Spec 3.7 |
| Raise empty platform in | 4 | s |   |   | Spec 3.7 |
| Largest index step, disc + plate | 5 | mm |   |   | Spec 3.7 |
| Index time | 0.4 | s |   |   | Spec 3.7 |

… (6 more rows in the original file)

**Sheet: X axis**

| X axis: carries Z and the head, P to T to S |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Selection |   |   |   |   |   |   |   |
| Motor |   | KSM-10 |   |   |   |   | KSM-10-M: 1.0 kW, multi-turn absolute. No brake: X is horizontal |
| Brake |   | no |   |   |   |   |   |
| Gearhead |   | PLA-090-05 |   |   |   |   | 5:1, 80 mm motor flange |
| Module |   | LB-80 |   |   |   |   | LB-80-1500 with kit GK-80-090 |
| Stroke, mm | mm | 1500 |   |   |   |   | Travel 1,340 + 50 at each end = 1,440 needed (spec 2, 3.5) |
| Moving mass | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Bracket, vacuum, carrier, hoses | kg | 15.2 | 15.2 | 15.2 | 15.2 |   |   |
| Take-off head | kg | 12.8 | 12.8 | 11.6 | 10.3 |   |   |
| Z module + Z motor with brake + mounting kit | kg | 9.9 | 9.9 | 9.9 | 9.9 |   | From the Z axis sheet |
| Carried by the X carriage | kg | 37.9 | 37.9 | 36.7 | 35.4 |   |   |
| X carriage + belt and pulleys | kg | 4.7 | 4.7 | 4.7 | 4.7 |   |   |
| Total, head empty | kg | 42.6 | 42.6 | 41.4 | 40.1 |   |   |
| Friction: module + hoses | N | 60 | 60 | 60 | 60 |   |   |
| Load inertia at motor, with gearhead | 1e-4 kg·m² | 17.734 | 17.7523 | 17.2315 | 16.6762 |   |   |
| Inertia ratio | x | 7.7104 | 7.7184 | 7.4919 | 7.2505 | 10 | Spec 5.3 |
| within limit? |   | OK | OK | OK | OK |   |   |
| Motor + gearhead inertia | 1e-4 kg·m² | 2.7 | 2.7 | 2.7 | 2.7 |   |   |
| Move 1: T to P, head empty | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Time | s | 0.49 | 0.6 | 0.66 | 0.49 |   |   |
| Mass moved | kg | 42.6 | 42.6 | 41.4 | 40.1 |   |   |
| Acceleration | m/s² | 14.6189 | 9.75 | 8.0579 | 14.6189 | 15 | Module limit |
| Peak speed | m/s | 2.3878 | 1.95 | 1.7727 | 2.3878 | 3 | Module limit |
| Motor speed at that point | rpm | 3581.63 | 2925 | 2659.09 | 3581.63 | 6000 | Gearhead input limit |
| Belt force | N | 682.765 | 475.35 | 393.595 | 646.218 | 1050 | Module limit |
| Gearhead output torque | N·m | 21.7331 | 15.1309 | 12.5285 | 20.5698 | 176 | Gearhead acceleration limit |
| Motor torque required, peak | N·m | 5.1011 | 3.5333 | 2.9249 | 4.8612 |   |   |
| Peak torque available at that speed, on site | N·m | 6.552 | 8.4675 | 9.2432 | 6.552 |   |   |
| Peak margin | x | 1.2844 | 2.3965 | 3.1601 | 1.3478 | 1.2 | Spec 5.1 |
| all limits on this move met? |   | OK | OK | OK | OK |   |   |
| Torque at constant speed | N·m | 0.3938 | 0.3938 | 0.3938 | 0.3938 |   |   |
| Braking torque at motor | N·m | 4.0952 | 2.6079 | 2.0313 | 3.8695 |   |   |
| Energy returned when stopping | J | 125.438 | 79.8805 | 62.2183 | 118.525 |   | Motor copper loss ignored, so slightly high |
| Move 2: P to T, with disc | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Time | s | 0.74 | 0.81 | 0.67 | 0.6 |   |   |
| Mass moved | kg | 42.77 | 42.815 | 41.53 | 40.16 |   |   |
| Acceleration | m/s² | 6.4098 | 5.3498 | 7.8191 | 9.75 |   | Disc limit by format: see Moves sheet |
| Peak speed | m/s | 1.5811 | 1.4444 | 1.7463 | 1.95 | 3 | Module limit |
| Motor speed at that point | rpm | 2371.62 | 2166.67 | 2619.4 | 2925 | 6000 | Gearhead input limit |
| Belt force | N | 334.147 | 289.051 | 384.728 | 451.56 | 1050 | Module limit |
| Gearhead output torque | N·m | 10.6362 | 9.2008 | 12.2463 | 14.3736 | 176 | Gearhead acceleration limit |
| Motor torque required, peak | N·m | 2.4649 | 2.124 | 2.8566 | 3.3771 |   |   |
| Peak torque available at that speed, on site | N·m | 9.55 | 9.55 | 9.359 | 8.4675 |   |   |
| Peak margin | x | 3.8744 | 4.4963 | 3.2762 | 2.5073 | 1.2 | Spec 5.1 |
| all limits on this move met? |   | OK | OK | OK | OK |   |   |
| Torque at constant speed | N·m | 0.3938 | 0.3938 | 0.3938 | 0.3938 |   |   |
| Braking torque at motor | N·m | 1.5942 | 1.2708 | 1.9664 | 2.461 |   |   |
| Energy returned when stopping | J | 48.8327 | 38.9259 | 60.231 | 75.3807 |   | Motor copper loss ignored, so slightly high |
| Move 3: T to S, with disc | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Time | s | 0.9 | 0.9 | 0.9 | 0.9 |   |   |
| Mass moved | kg | 42.74 | 42.78 | 41.5 | 40.142 |   |   |
| Acceleration | m/s² | 3.1111 | 3.1111 | 3.1111 | 3.1111 |   | Disc limit by format: see Moves sheet |
| Peak speed | m/s | 0.9333 | 0.9333 | 0.9333 | 0.9333 | 3 | Module limit |
| Motor speed at that point | rpm | 1400 | 1400 | 1400 | 1400 | 6000 | Gearhead input limit |
| Belt force | N | 192.969 | 193.093 | 189.111 | 184.886 | 1050 | Module limit |
| Gearhead output torque | N·m | 6.1424 | 6.1464 | 6.0196 | 5.8851 | 176 | Gearhead acceleration limit |
| Motor torque required, peak | N·m | 1.3984 | 1.3992 | 1.3731 | 1.3454 |   |   |
| Peak torque available at that speed, on site | N·m | 9.55 | 9.55 | 9.55 | 9.55 |   |   |
| Peak margin | x | 6.8291 | 6.8252 | 6.9551 | 7.0984 | 1.2 | Spec 5.1 |

… (40 more rows in the original file)

**Sheet: Z axis**

| Z axis: raises and lowers the take-off head |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Selection |   |   |   |   |   |   |   |
| Motor |   | KSM-04 |   |   |   |   | KSM-04-M-B: 400 W, multi-turn absolute, holding brake |
| Brake |   | yes |   |   |   |   | Spec 3.9 |
| Module |   | LS-80 |   |   |   |   | LS-80-10-200 |
| Screw lead, mm | mm | 10 |   |   |   |   | 5, 10 or 20 for LS-80; 5 or 10 for LS-65 |
| Stroke, mm | mm | 200 |   |   |   |   | Travel 150 + 15 at each end = 180 needed (spec 2, 3.5) |
| Mounting kit |   | MK-80-060 |   |   |   |   |   |
| Load | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Moving on Z: head + carriage + disc with flash | kg | 13.87 | 13.915 | 12.63 | 11.26 |   | Disc included in both directions; slightly high going down |
| Friction: module + hoses | N | 25 | 25 | 25 | 25 |   |   |
| Load inertia at motor: screw + coupling + load | 1e-4 kg·m² | 0.5813 | 0.5825 | 0.5499 | 0.5152 |   |   |
| Inertia ratio (limit counts the rotor only) | x | 1.3841 | 1.3868 | 1.3093 | 1.2267 | 15 | Spec 5.3 |
| within limit? |   | OK | OK | OK | OK |   |   |
| Total inertia at motor, rotor + brake + load | 1e-4 kg·m² | 1.0313 | 1.0325 | 0.9999 | 0.9652 |   |   |
| Hardest move: 110 mm up at P | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Time | s | 0.32 | 0.32 | 0.36 | 0.32 |   |   |
| Acceleration | m/s² | 4.834 | 4.834 | 3.8194 | 4.834 | 5 | Spec 4 |
| Peak motor speed | rpm | 3093.75 | 3093.75 | 2750 | 3093.75 | 4500 | Screw speed limit of the module |
| within limit? |   | OK | OK | OK | OK |   |   |
| Axial force while accelerating up | N | 228.112 | 228.771 | 197.14 | 189.891 | 1900 | Module axial limit |
| Motor torque required, peak | N·m | 0.7166 | 0.7181 | 0.5886 | 0.629 |   |   |
| Peak torque available at that speed, on site | N·m | 3.1922 | 3.1922 | 3.592 | 3.1922 |   |   |
| Peak margin | x | 4.4544 | 4.4451 | 6.1027 | 5.0753 | 1.2 | Spec 5.1 |
| meets rule? |   | OK | OK | OK | OK |   |   |
| RMS over the cycle | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Torque to hold or move slowly, with friction | N·m | 0.2848 | 0.2856 | 0.2633 | 0.2395 |   | Servo holds Z up between moves; the brake is not cycled |
| RMS torque, upper bound | N·m | 0.3783 | 0.3624 | 0.3371 | 0.3493 |   | Counts the peak torque for the whole of every Z move: 2 at P, 4 at T, 2 at S |
| Continuous torque available on site, at peak speed | N·m | 1.1032 | 1.1032 | 1.1698 | 1.1032 |   |   |
| RMS as share of continuous | % | 0.3429 | 0.3285 | 0.2882 | 0.3166 | 0.8 | Spec 5.2 |
| meets rule? |   | OK | OK | OK | OK |   |   |
| Moments on the Z rail while X accelerates | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Highest X acceleration, head empty | m/s² | 14.6189 | 9.75 | 8.0579 | 14.6189 |   |   |
| Roll Mx: head mass x X acceleration x offset out | N·m | 34.6176 | 23.088 | 17.2921 | 27.8563 | 75 | Head swings sideways off a vertical rail, so it twists the carriage |
| Pitch My: head weight x offset out | N·m | 23.2301 | 23.2301 | 21.0523 | 18.693 | 190 |   |
| Yaw Mz: head mass x X acceleration x offset below | N·m | 22.4546 | 14.976 | 11.2165 | 18.069 | 190 |   |
| Combined |   | 0.702 | 0.5089 | 0.4004 | 0.5649 | 1 | Torvane rule: sum must not exceed 1 |
| within limit? |   | OK | OK | OK | OK |   |   |
| Brake and stroke | Unit | 12-inch 140 g | 12-inch 180 g | 10-inch | 7-inch | Limit | Note |
| Brake holding torque / load torque | x | 6.9267 | 6.9043 | 7.6067 | 8.5323 | 1 | No credit taken for friction. Spec 3.9 |
| Overtravel at each end | mm | 25 | 25 | 25 | 25 | 15 | Spec 3.5 |

**Sheet: C axis**

| C axis: turns the trim platen |   |   |   |   |   |
|---|---|---|---|---|---|
| Selection |   |   |   |   |   |
| Motor |   | KSM-04 |   |   | KSM-04-M: 400 W, multi-turn absolute, no brake |
| Gearhead |   | PLA-060-10 |   |   | 10:1. Bolts to the trim table casting |
| Load at the platen | Unit | Value | Limit | Check | Note |
| Platen speed | rad/s | 12.5664 |   |   |   |
| Acceleration to speed | rad/s² | 50.2655 |   |   |   |
| Inertia: platen + chuck + heaviest disc | kg·m² | 0.0505 |   |   | Disc added as a plain 302 mm disc |
| Torque while cutting: knife + drag | N·m | 15.545 | 18 | OK | Limit: gearhead nominal torque |
| Torque while accelerating | N·m | 3.7359 | 29 | OK | Limit: gearhead acceleration torque |
| Time: spin up, cut, stop | s | 1.375 | 3 | OK | Chart allows 3.0 s including the knife moving in and out |
| At the motor | Unit | Value | Limit | Check | Note |
| Motor speed | rpm | 1200 | 8000 | OK | Limit: gearhead input |
| Load inertia at motor, with gearhead | 1e-4 kg·m² | 5.1651 |   |   |   |
| Inertia ratio | x | 12.2979 | 15 | OK | Spec 5.3. This is what decides C: 7:1 fails with the same motor. |
| Motor torque, cutting | N·m | 1.6026 |   |   |   |
| Motor torque, accelerating | N·m | 0.4123 |   |   |   |
| Peak torque available at that speed, on site | N·m | 3.82 |   |   |   |
| Peak margin | x | 2.3837 | 1.2 | OK | Spec 5.1 |
| RMS torque, shortest 12-inch cycle | N·m | 0.3117 |   |   | 24 s cycle. The smaller formats cut at a smaller radius. |
| Continuous torque available on site | N·m | 1.2364 |   |   |   |
| RMS as share of continuous | % | 0.2521 | 0.8 | OK | Spec 5.2 |
| Energy returned when stopping | J | 4.2903 |   |   | See Drives and panel |

**Sheet: S axis**

| S axis: stack elevator |   |   |   |   |   |
|---|---|---|---|---|---|
| Selection |   |   |   |   |   |
| Motor |   | KSM-04 |   |   | KSM-04-M-B: 400 W, multi-turn absolute, holding brake. Same part as Z |
| Brake |   | yes |   |   | First device that holds the stack |
| Module |   | LS-110 |   |   | LS-110-05-500 |
| Screw lead, mm | mm | 5 |   |   | 10 mm doubles the holding torque and fails 5.2 |
| Stroke, mm | mm | 500 |   |   | Travel 420 + 15 at each end = 450 needed (spec 2, 3.5) |
| Mounting kit |   | MK-110-060 |   |   |   |
| Rail clamp |   | LC-25 |   |   | Second device that holds the stack. Spring-applied, acts on the rail itself |
| Load | Unit | Value | Limit | Check | Note |
| Empty: platform, bracket, spindle, carriage, clamp | kg | 31 |   |   |   |
| Full: plus 21 plates and 100 discs at 180 g | kg | 85.12 |   |   |   |
| Weight of the full stack | N | 835.027 | 4200 | OK | Limit: module axial load |
| Load inertia at motor: screw + coupling + load | 1e-4 kg·m² | 2.449 |   |   |   |
| Inertia ratio | x | 5.831 | 15 | OK | Spec 5.3 |
| Total inertia at motor | 1e-4 kg·m² | 2.899 |   |   |   |
| Holding and moving | Unit | Value | Limit | Check | Note |
| Steady torque, full stack, with friction and screw loss | N·m | 0.756 |   |   | Taken as if always creeping up, so it is high for a pure hold |
| Continuous torque available on site | N·m | 1.2364 |   |   |   |
| Steady torque as share of continuous | % | 0.6114 | 0.8 | OK | Spec 5.2. Servo holds between indexes |
| Speed, lower full stack in 6.0 s | rpm | 1260 | 3000 | OK | Limit: screw speed at this stroke |
| Speed, raise empty platform in 4.0 s | rpm | 1890 | 3000 | OK | As above |
| Peak torque, full stack, stopping at the bottom of the 6.0 s move | N·m | 0.7791 |   |   | Friction counted against the motor, so high |
| Peak torque, raise empty in 4.0 s | N·m | 0.3328 |   |   | Full-stack inertia used, so slightly high |
| Peak torque, 5 mm index in 0.4 s, full stack | N·m | 0.8178 |   |   |   |
| Peak torque available at the fastest of these, on site | N·m | 3.82 |   |   |   |
| Peak margin | x | 4.6709 | 1.2 | OK | Spec 5.1 |
| What holds the stack when the door is open | Unit | Value | Limit | Check | Note |
| Device 1, rail clamp alone: holding force | N | 1500 | 835.027 | OK | On the guide rail. Holds even if motor, coupling, screw or nut fails. Limit = weight of the full stack |
| times the load | x | 1.7963 |   |   |   |
| Device 2, motor brake alone: force at the platform | N | 1884.96 | 835.027 | OK | Through coupling, screw and nut. No credit for screw friction. Holds even if the clamp fails |
| times the load | x | 2.2574 |   |   |   |
| Spare force with the weaker device only | N | 664.973 |   |   | Room for someone leaning on the platform, or a pull from the hoist chain |
| Moving mass including screw and rotor | kg | 542.916 |   |   |   |
| Drop if torque is cut at standstill, until the brake bites | mm | 0.942 |   |   | Friction ignored. Goes to zero if the brake is set before torque is removed (drive setting, up to 500 ms) |
| Drop until the clamp bites, brake failed | mm | 3.7682 |   |   | As above. Excludes the time the valve takes to vent |
| Stack changes a year, each press |   | 4150 |   |   | 12-inch formats only. Clamp life 1 million static cycles: used at stack changes, it never gets near that. Do not clamp on every index. |
| Braking energy and stroke | Unit | Value | Limit | Check | Note |
| Energy returned, lowering the full stack 420 mm | J | 308.08 | 18 | Note: resistor | KSD-04 link absorbs only 18 J and the drive has no resistor of its own, so an external one is needed |
| Average power during that move | W | 51.3467 |   |   |   |
| Peak power | W | 77.4424 |   |   |   |
| Overtravel at each end | mm | 40 | 15 | OK | Spec 3.5 |

**Sheet: Drives and panel**

| Drives, panel width, supply, braking, cables |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Drive layout in the 240 mm space |   |   |   |   |   |   |
| Drive (left to right) | Width, mm | Height, mm | Depth, mm | Input A, rated | Loss rated, W | Why |
| KSD-10-E: X | 75 | 168 | 180 | 6.9 | 52 | Only drive for KSM-10 |
| KSD-2X04-E: Z and C | 70 | 168 | 180 | 5.3 | 46 | Two axes in 70 mm. One STO input for both, which is fine: nobody is near Z or C with the machine live |
| KSD-04-E: S alone | 50 | 168 | 150 | 2.8 | 24 | Its own STO, so the stack door stops S and nothing else |
| Check | Value | Limit | Result |   |   | Note |
| Width used: drives + 4 gaps of 10 mm, mm | 235 | 240 | OK |   |   | Survey: 240 mm clear, one row |
| Height: drive + 60 mm above and below, mm | 288 | 310 | OK |   |   | Survey drawing: 310 mm |
| Depth, mm | 180 | 232 | OK |   |   | Survey drawing: 232 mm to door. Leaves room for plugs, check the bend |
| Input current, all drives at full rated output, A | 15 | 20 | OK |   |   | Spare 3-pole 20 A breaker in each panel. All axes at full output together never happens |
| same, scaled up for 195.8 V | 17.62 | 20 | OK |   |   | Constant power at low voltage |
| Lowest running voltage against drive input limit, V | 195.8 | 170 | OK |   |   | 200 V less 15 % |
| 24 V for the two brakes (Z, S), A | 0.6 | 2.5 | OK |   |   | Survey: 2.5 A to spare. Clamp and drop valves take the rest, about 0.2 A each (assumed) |
| Panel temperature, °C | 47 | 50 | OK |   |   | Survey, with the valve bank still in. Drives add heat: measure again at start-up. Above 50 °C the drives lose 2 % of current per °C |
| Heat from the drives at full rated output, W | 122 |   |   |   |   | Real duty is far below this |
| Braking energy |   |   |   |   |   |   |
| Check | Value | Limit | Result |   |   | Note |
| X: largest single stop, J | 125.438 | 32 |   |   |   | Limit: what the KSD-10 link absorbs. The stop returns more, so a resistor has to take the rest within 0.2 s |
| X: average over the cycle, W | 12.073 | 20 | OK |   |   | Limit: built-in resistor, continuous. On average it is enough, but the catalog gives no pulse rating for it |
| X: highest braking power against RR-060-47 pulse, W | 1535.98 | 1800 | OK |   |   | External resistor fitted. 47 ohm is above the 20 ohm minimum for KSD-10 |
| S: energy from one full-stack lowering, J | 308.08 | 18 |   |   |   | KSD-04 has no built-in resistor: external one is required |
| S: peak power against RR-060-47 pulse, W | 77.4424 | 1800 | OK |   |   | Pulse rating is for 1 s |
| S: average during the 6 s move, W | 51.3467 | 60 | OK |   |   | 47 ohm is above the 40 ohm minimum for KSD-04. RR-120-27 and RR-250-27 (27 ohm) are not allowed on it |
| Z and C on the shared link: Z down 150 mm + C stop together, J | 19.2841 | 36 | OK |   |   | The link alone takes it. No external resistor needed |
| Mount both RR-060-47 outside the panel, behind a guard and away from flash: the surface can reach 200 °C. Leads extend to 3 m. |   |   |   |   |   |   |
| Cables |   |   |   |   |   |   |
| Motor | Route, m | Length, m | Result | Power | Encoder | Why |
| X | 4.3 | 5 | OK | KSC-P8-S-05 | KSC-E-S-05 | Fixed. The 3 m cables in stores do not reach |
| Z | 7.5 | 10 | OK | KSC-B6-F-10 | KSC-E-F-10 | Last 3.4 m runs in the carrier, so continuous flex for the full length. X peaks at 2.4 m/s and 14.6 m/s²; cable is good for 4 m/s and 20 m/s². Carrier bend radius must be at least 7.5 x cable diameter |
| C | 3.6 | 5 | OK | KSC-P6-S-05 | KSC-E-S-05 | Fixed |
| S | 5.7 | 10 | OK | KSC-B6-S-10 | KSC-E-S-10 | Fixed. 5 m is too short |

**Sheet: Options turned down**

| Options turned down, on the same rules |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| X: motor and gearhead on LB-80, at the 12-inch 140 g move 1 time |   |   |   |   |   |   |   |   |   |
| Motor | Gearhead | Inertia ratio | allowed | Motor rpm | Torque needed, N·m | Available on site, N·m | Margin | Result | Why not |
| KSM-08 | PLA-090-07 | 7.0799 | 10 | 5014.29 | 3.7344 | 1.611 | 0.4314 | NO | The set in stores. At this speed on 208 V the motor has run out of torque. Still under 1.0 at full catalog voltage |
| KSM-08 | PLA-090-05 | 13.6416 | 10 | 3581.63 | 4.8714 | 4.8421 | 0.994 | NO | Inertia over the limit and no margin |
| KSM-10 | PLA-090-04 | 11.9845 | 10 | 2865.31 | 6.112 | 8.6416 | 1.4139 | NO | Inertia over the limit. Only 4 in stock |
| KSM-10 | PLA-090-05 | 7.7104 | 10 | 3581.63 | 5.1011 | 6.552 | 1.2844 | OK | SELECTED |
| KSM-10 | PLA-090-07 | 4.0017 | 10 | 5014.29 | 4.0559 | 2.3729 | 0.585 | NO | Too fast for the motor at 195.8 V |
| KSM-10 | PLA-090-10 | 2.032 | 10 | 7163.27 | 3.453 | 0 | 0 | NO | Over the top speed of motor and gearhead |
| X: what the stores set (KSM-08-M + PLA-090-07) could do instead |   |   |   |   |   |   |   |   |   |
| Move 1 time, s | Accel., m/s² | Motor rpm | Needed, N·m | Available, N·m | Margin | Result |   |   | Note |
| 0.49 | 14.6189 | 5014.29 | 3.7344 | 1.611 | 0.4314 | NO |   |   | Time needed to make the 140 g window |
| 0.52 | 12.9808 | 4725 | 3.3475 | 2.2634 | 0.6762 | NO |   |   |   |
| 0.55 | 11.6033 | 4467.27 | 3.0221 | 2.8447 | 0.9413 | NO |   |   |   |
| 0.57 | 10.8033 | 4310.53 | 2.8331 | 3.1982 | 1.1289 | NO |   |   |   |
| 0.575 | 10.6163 | 4273.04 | 2.7889 | 3.2827 | 1.1771 | NO |   |   |   |
| 0.58 | 10.434 | 4236.21 | 2.7459 | 3.3658 | 1.2258 | OK |   |   | First time that passes |
| 0.59 | 10.0833 | 4164.41 | 2.6631 | 3.5278 | 1.3247 | OK |   |   |   |
| 0.61 | 9.4329 | 4027.87 | 2.5094 | 3.8357 | 1.5285 | OK |   |   | October chart time. It worked there, but that chart took the disc back at 9.1 m/s², over the 6.5 limit |
| Shortest passing time above, s | 0.58 |   |   |   |   |   |   |   |   |
| 140 g window over by, s | 0.09 | Move 1 gets longer by this much; nothing else in the window can give it back |   |   |   |   |   |   |   |
| Cost a year, \$, 140 g alone | 11100 | At \$240 a press-hour. 7-inch would lose more time as well |   |   |   |   |   |   |   |
| Saved once, \$, by using the stores set | 6576 | 6 KSM-10-M and 6 PLA-090-05 not bought; the spare motor becomes a KSM-08-M at \$498 |   |   |   |   |   |   |   |
| X: belt modules |   |   |   |   |   |   |   |   |   |
| Module | Roll Mx, N·m | Mx max | Combined moments | Belt force, N | Force max | Lead, weeks | On dock | Result | Why not |
| LB-65 | 65.0648 | 45 | 3.1294 | 634.066 | 450 | 4 | 2026-12-21 | NO | Roll and belt force both over |
| LB-80 | 65.0648 | 180 | 0.8825 | 682.765 | 1050 | 4 | 2026-12-21 | OK | SELECTED |
| LB-110 | 65.0648 | 480 | 0.3259 | 820.098 | 2600 | 10 | 2027-02-01 | NO | 10 weeks: misses January 4. Also heavier and \$1,095 more each |
| Z: modules, with KSM-04-M-B, at the 12-inch Z time |   |   |   |   |   |   |   |   |   |
| Module | Lead, mm | Screw rpm | rpm max | Combined moments | Steady torque, N·m | Share of cont. |   | Result | Why not |
| LS-65 | 10 | 3093.75 | 4000 | 2.3349 | 0.2726 | 0.2471 |   | NO | Roll moment: the head swings 185 mm off the rail when X accelerates |
| LS-80 | 5 | 6187.5 | 4500 | 0.702 | 0.1424 | 0.1291 |   | NO | Screw over its top speed |
| LS-80 | 10 | 3093.75 | 4500 | 0.702 | 0.2848 | 0.2582 |   | OK | SELECTED |
| LS-80 | 20 | 1546.88 | 4500 | 0.702 | 0.5696 | 0.5164 |   | OK | Works, but doubles the holding torque, halves the brake margin and costs \$50 more each |
| KSM-02-M-B on Z: enough torque, but only 3 in stock and 10 weeks for the rest (February 1), and it would be a fourth motor part number. |   |   |   |   |   |   |   |   |   |
| C: motor and gearhead |   |   |   |   |   |   |   |   |   |
| Motor | Gearhead | Inertia ratio | allowed | Motor rpm | Torque needed, N·m | Available on site, N·m | Margin | Result | Why not |
| KSM-02 | PLA-060-10 | 19.8658 | 15 | 1200 | 1.6026 | 1.91 | 1.1918 | NO | Inertia over the limit |
| KSM-04 | PLA-060-07 | 24.8242 | 15 | 840 | 2.2894 | 3.82 | 1.6686 | NO | Inertia over the limit |
| KSM-04 | PLA-060-10 | 12.2979 | 15 | 1200 | 1.6026 | 3.82 | 2.3837 | OK | SELECTED |
| KSM-08 | PLA-090-07 | 8.197 | 10 | 840 | 2.2894 | 7.16 | 3.1275 | OK | The stores set does the job here mechanically. But it needs a second KSD-10: no layout fits in 240 mm (below) |
| S: modules and clamp, full stack, KSM-04-M-B |   |   |   |   |   |   |   |   |   |
| Module | Clamp | Lead, mm | Load, N | Clamp holds, N | Steady torque, N·m | Share of cont. | Brake / load | Result | Why not |
| LS-80 | LC-20 | 5 | 807.559 | 700 | 0.7273 | 0.5882 | 2.3341 | NO | Clamp is weaker than the stack is heavy, so the brake would be the only real holder |
| LS-110 | LC-25 | 5 | 835.027 | 1500 | 0.756 | 0.6114 | 2.2574 | OK | SELECTED |
| LS-110 | LC-25 | 10 | 835.027 | 1500 | 1.512 | 1.2229 | 1.1287 | NO | Holding torque over 80 % of continuous on site, and the brake just holds |
| Drive layouts: width with 10 mm at each side of every drive, 240 mm available |   |   |   |   |   |   |   |   |   |
| Layout | KSD-04 | KSD-2X04 | KSD-10 | KSD-15 | Width, mm | Result |   |   | Why not |
| X + (Z,C) + S | 1 | 1 | 1 | 0 | 235 | OK |   |   | SELECTED. S has its own safe torque off |
| X + Z + C + S, four single drives | 3 | 0 | 1 | 0 | 275 | NO |   |   | Too wide |
| X + (Z,S) + C | 1 | 1 | 1 | 0 | 235 | NO |   |   | Same width, but the stack door would also kill Z and so the press |
| Stores motor on C: X + C + (Z,S) | 0 | 1 | 2 | 0 | 260 | NO |   |   | Too wide, and the stack door would also kill Z |
| Stores motor on C: X + C + Z + S | 2 | 0 | 2 | 0 | 300 | NO |   |   | Too wide |
| KSM-15 on X | 1 | 1 | 0 | 1 | 250 | NO |   |   | Too wide, and KSD-15 is too tall (200 + 120 = 320 mm). The motor does not fit the LB-80 gearhead either |

**Sheet: Stock and delivery**

| Stock, dock dates and cost |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Part number | Description | Vendor | Total qty | In stock Nov 10 | Lead time, weeks | Short of stock | All on dock by | Days before Jan 4 | Extended, \$ | Note |
| KSM-10-M | Servo motor 1.0 kW, absolute | Kessling | 7 | 8 | 12 | 0 | stock | OK | 4284 | One left over after our order |
| KSM-04-M-B | Servo motor 400 W, absolute, holding brake | Kessling | 13 | 14 | 12 | 0 | stock | OK | 5694 | Uses 13 of the 14 in stock. If two go to someone else, the rest take 12 weeks (February 15) |
| KSM-04-M | Servo motor 400 W, absolute | Kessling | 7 | 22 | 10 | 0 | stock | OK | 2562 |   |
| KSD-10-E | Servo drive 1.0 kW, EtherNet/IP | Kessling | 7 | 16 | 6 | 0 | stock | OK | 5194 |   |
| KSD-2X04-E | Dual-axis servo drive 2 x 400 W, EtherNet/IP | Kessling | 7 | 9 | 10 | 0 | stock | OK | 6076 | 10 weeks if the stock goes |
| KSD-04-E | Servo drive 400 W, EtherNet/IP | Kessling | 7 | 26 | 6 | 0 | stock | OK | 3696 |   |
| RR-060-47 | Braking resistor 60 W, 47 ohm | Kessling | 12 | 30 | 3 | 0 | stock | OK | 888 |   |
| KSC-P8-S-05 | Power cable, 80/100 frame, fixed, 5 m | Kessling | 6 | 38 | 3 | 0 | stock | OK | 348 |   |
| KSC-B6-F-10 | Power + brake cable, 60 frame, flex, 10 m | Kessling | 7 | 11 | 4 | 0 | stock | OK | 1092 |   |
| KSC-P6-S-05 | Power cable, 60 frame, fixed, 5 m | Kessling | 6 | 60 | 3 | 0 | stock | OK | 276 |   |
| KSC-B6-S-10 | Power + brake cable, 60 frame, fixed, 10 m | Kessling | 6 | 29 | 3 | 0 | stock | OK | 528 |   |
| KSC-E-S-05 | Encoder cable with battery, fixed, 5 m | Kessling | 12 | 70 | 3 | 0 | stock | OK | 624 |   |
| KSC-E-F-10 | Encoder cable with battery, flex, 10 m | Kessling | 7 | 12 | 4 | 0 | stock | OK | 994 |   |
| KSC-E-S-10 | Encoder cable with battery, fixed, 10 m | Kessling | 6 | 51 | 3 | 0 | stock | OK | 468 |   |
| PLA-090-05 | Planetary gearhead, 90 frame, 5:1 | Ardenne | 6 | 8 | 5 | 0 | stock | OK | 2790 |   |
| PLA-060-10 | Planetary gearhead, 60 frame, 10:1 | Ardenne | 6 | 15 | 5 | 0 | stock | OK | 1872 |   |
| LB-80-1500 | Belt module 80, 1500 mm stroke | Torvane | 6 | 0 | 4 | 6 | 2026-12-21 | OK, 14 | 13080 | Made to order |
| GK-80-090 | Gearhead mounting kit, LB-80 to PLA-090 | Torvane | 6 | 0 | 3 | 6 | 2026-12-14 | OK, 21 | 888 | Made to order |
| LS-80-10-200 | Screw module 80, 10 mm lead, 200 mm stroke | Torvane | 6 | 0 | 4 | 6 | 2026-12-21 | OK, 14 | 8370 | Made to order |
| MK-80-060 | Motor mount and coupling kit, LS-80 to 60 frame | Torvane | 6 | 0 | 3 | 6 | 2026-12-14 | OK, 21 | 576 | Made to order |
| LS-110-05-500 | Screw module 110, 5 mm lead, 500 mm stroke | Torvane | 6 | 0 | 5 | 6 | 2026-12-28 | OK, 7 | 13440 | With the clamps, sets the date: one week of float |
| MK-110-060 | Motor mount and coupling kit, LS-110 to 60 frame | Torvane | 6 | 0 | 3 | 6 | 2026-12-14 | OK, 21 | 708 | Made to order |
| LC-25 | Rail clamp, fits LS-110 | Torvane | 6 | 2 | 5 | 4 | 2026-12-28 | OK, 7 | 3510 | 2 ship from stock, 4 are the last parts to arrive |
|   | TOTAL |   |   |   |   |   |   |   | 77958 |   |
| Cost |   |   |   |   |   |   |   |   |   |   |
|   | Total order, before tax and freight, \$ |   |   |   |   |   |   |   | 77958 |   |
|   | Approved, \$ |   |   |   |   |   |   |   | 79000 |   |
|   | Left, \$ |   |   |   |   |   |   |   | 1042 |   |
|   | of which Kessling, \$ |   |   |   |   |   |   |   | 32724 |   |
|   | of which Ardenne, \$ |   |   |   |   |   |   |   | 4662 |   |
|   | of which Torvane, \$ |   |   |   |   |   |   |   | 40572 |   |
|   | Option: one spare LC-25 clamp, \$ (not in the order) |   |   |   |   |   |   |   | 585 |   |
|   | total with it, \$ |   |   |   |   |   |   |   | 78543 |   |

**Sheet: Spec check**

| FS-0417 rev C, clause by clause |   |   |   |   |
|---|---|---|---|---|
| Clause | Requirement | Result | Status | Note |
| 1 | Motors, gearheads, drives, modules, kits, clamps, resistors, motor cables, six presses | 23 part numbers on the requisition, 164 pieces | Met |   |
| 3.1 | 12-inch windows 2.27 and 2.45 s | 2.27 s and 2.45 s | Met | No slack in either one |
| 3.1 | 10-inch window 2.45 s | 2.45 s | Met | Chart times kept |
| 3.1 | 7-inch window 1.95 s | 2.13 s, over by 0.18 s | Not met | Costs 15.5 press-hours, \$3,720 a year. The handling and 15 m/s² module limits alone need 2.11 s, so no motor fixes it. |
| 3.4 | X moves only with Z fully up | Moves are in series; no overlap counted | Met | Interlock X on Z position in the PLC |
| 3.5 | Overtravel: X 50 mm, Z and S 15 mm at each end | 80, 25 and 40 mm | Met |   |
| 3.6 | C to 120 rpm in 0.25 s, 95 N at 302 mm, 1.75 turns, inside 3.0 s | Peak margin 2.4, 1.4 s before knife travel | Met |   |
| 3.7 | S index 5 mm in 0.4 s, lower in 6.0 s, raise in 4.0 s, hold ±0.2 mm | Peak margin 4.7, hold at 61% of continuous | Met | Servo holds between indexes, with the encoder on a 5 mm lead |
| 3.8 | No homing move after a power cut | Multi-turn absolute (-M) motors on all four axes | Met | Battery is in the encoder cable: replace about every 3 years |
| 3.9 | Z and S do not fall on loss of power or enable | Spring brake on Z. Brake and rail clamp on S | Met | S can sink up to 1 mm before the brake bites if torque is cut without warning |
| 4 | Disc acceleration limits on X and Z | X with disc 6.4, 5.3, 7.8, 9.8; Z up to 4.8 m/s² | Met | Limits 6.5, 5.5, 8.0, 10.0 and 5.0. The October chart went over on three of the four formats |
| 5.1 | Peak torque margin at least 1.2 | X 1.28, Z 4.4, C 2.4, S 4.7 | Met | At 195.8 V |
| 5.2 | RMS or steady torque at most 80 % of continuous | X 32%, Z 34%, C 25%, S 61% | Met | At 51 °C (X, Z) and 46 °C (C, S) |
| 5.3 | Makers' limits: inertia, speed, force, moment, gearhead torque | Inertia X 7.7/10, Z 1.4/15, C 12.3/15, S 5.8/15. Moments X 0.88, Z 0.70 of 1 | Met | X acceleration peaks at 14.6 of 15 m/s² |
| 5.4 | Rules hold at site voltage and temperature | 195.8 V, 51 °C and 46 °C used throughout | Met | How the curves are scaled is on the Inputs sheet |
| 6.1 | EtherNet/IP | All three drives are the -E version | Met |   |
| 6.2 | Fit the freed panel space | 235 of 240 mm wide, 288 of 310 mm high | Met | Braking resistors go outside the panel |
| 6.3 | Supply from the spare breaker | 15.0 A at full rated output, 20 A breaker | Met |   |
| 7.1 | On dock by January 4, 2027 | Last parts December 28, 2026 | Met | If ordered November 23 |
| 7.3 | One spare of each motor and drive, one set of flexing cable | 3 motors, 3 drives, 1 Z cable set | Met |   |
| 7.4 | No more than three motor part numbers | 3: KSM-10-M, KSM-04-M-B, KSM-04-M | Met | Two would need 20 KSM-04-M-B; 14 are in stock and the rest take 12 weeks |
| 7.5 | At most \$79,000 before tax and freight | \$77,958 | Met | \$1,042 left |
| EHS note | Stack stays up with the door open if any one part fails | Clamp 1.8 x and brake 2.3 x the load, each alone | Note | True for drive, power, air, coupling, screw, nut, brake or clamp. The lift bracket and the carriage are still a single path: see the memo |

… (2 more sheets in the original file: Catalog data, How to fill in)
