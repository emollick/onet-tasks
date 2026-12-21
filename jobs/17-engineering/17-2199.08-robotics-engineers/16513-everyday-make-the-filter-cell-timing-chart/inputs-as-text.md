# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EC-2614-DL-01\_device\_list\_revB.xlsx

[Open the file](inputs/EC-2614-DL-01_device_list_revB.xlsx) · Excel workbook, 12 KB

**Sheet: Device list**

| EC-2614  Filter Housing Assembly &amp; Leak Test Cell |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System device list   EC-2614-DL-01   rev B   5/11/2026   S. Esposito |   |   |   |   |   |   |   |   |   |   |   |   |
| Elder Creek Automation, Sacramento CA      Customer: Cache Slough Irrigation Products, West Sacramento CA |   |   |   |   |   |   |   |   |   |   |   |   |
| Times: average of 10 dry cycles at 80 psi, rounded to 0.05 s. PLC output on to end-of-stroke switch made, so valve shift, travel and input filter are all in there. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Stn | Description | Mfr | Model | Qty | Valve / output | PLC out | PLC in | Home state | Ext / close / on (s) | Ret / open / off (s) | Remarks |
| GENERAL |   |   |   |   |   |   |   |   |   |   |   |   |
| PLC1 | PNL | Safety PLC, CompactLogix | Allen-Bradley | 5069-L320ERMS2 | 1 |   |   |   |   |   |   |   |
| HMI1 | OPR | Operator panel, 10 in. | Allen-Bradley | 2711P-T10C21D8S | 1 |   |   |   |   |   |   |   |
| ES1-3 | GEN | E-stop, 2 ch. | Allen-Bradley | 800F series | 3 |   |   |   |   |   |   | safety inputs |
| GS1-2 | GEN | Guard door switch, locking | Allen-Bradley | 440G-LZ series | 2 |   |   |   |   |   |   | doors E and W |
| SL1 | GEN | Stack light, R/A/G + horn | Patlite | LME series | 1 |   | DO00, DO01, DO02, DO03 |   |   |   |   |   |
| MV1 | GEN | Valve manifold, 16 stn, EtherNet/IP | SMC | SY3000 / EX600 | 1 |   |   |   |   |   |   | 3 stations spare |
| SV00 | GEN | Air dump / soft start | SMC | VP series | 1 | SV00 | DO04 |   | Dumped |   |   | on at all times in auto |
| PS01 | GEN | Air pressure switch, set 75 psi | SMC | ISE30A | 1 |   |   | DI00 | On |   |   | permissive only |
| ROBOT |   |   |   |   |   |   |   |   |   |   |   |   |
| RB1 | RBT | 6-axis robot, 7 kg, R-30iB Mate Plus | FANUC | LR Mate 200iD/7L | 1 | EtherNet/IP |   |   | HOME |   |   | see Robot bits tab; move times are in the sim export |
| GR1 | RBT | Gripper 1: body in, tested assy out | SMC | MHZ2-25D | 1 | SV01A/B (double) | DO05, DO06 | DI01, DI02 | Open | 0.25 | 0.2 |   |
| GR2 | RBT | Gripper 2: untested assy ST30 to ST40 | SMC | MHZ2-25D | 1 | SV02A/B (double) | DO07, DO08 | DI03, DI04 | Open | 0.25 | 0.2 |   |
| ST10  BODY INFEED |   |   |   |   |   |   |   |   |   |   |   |   |
| CV10 | ST10 | Infeed belt, 4 in. x 6 ft | Dorner | 2200 series | 1 | M10 starter | DO09 |   | Running |   |   | runs all the time in auto |
| CY11 | ST10 | Separator pin | SMC | CDQ2 16-20 | 1 | SV11 (single) | DO10 | DI05, DI06 | Extended (up) | 0.2 | 0.2 | spring valve, air-off = pin up |
| PE13 | ST10 | Body passing separator | Keyence | PR-G51 | 1 |   |   | DI07 | Off |   |   |   |
| PE12 | ST10 | Body at end stop | Keyence | PR-G51 | 1 |   |   | DI08 | Off |   |   |   |
| CY12 | ST10 | Locator, squares body to end stop | SMC | CDQ2 20-25 | 1 | SV12 (single) | DO11 | DI09, DI10 | Retracted | 0.3 | 0.25 |   |
| PE10 | ST10 | Infeed low level | Keyence | PR-G51 | 1 |   |   | DI11 | On |   |   | HMI message only |
| ST20  CAP FEED |   |   |   |   |   |   |   |   |   |   |   |   |
| FB20 | ST20 | Vibratory bowl + inline track | local build | EC-2614-20 | 1 | amp enable | DO12 |   | Running |   |   | runs off PX23, not cycle related |
| PX23 | ST20 | Cap track full | ifm | IFT200 series | 1 |   |   | DI12 | On |   |   | bowl on/off |
| CY21 | ST20 | Cap shuttle (ext = at pick, ret = at track) | SMC | MXQ8-40 | 1 | SV21 (single) | DO13 | DI13, DI14 | Extended (at pick) | 0.35 | 0.35 |   |
| PX22 | ST20 | Cap in shuttle (rides on shuttle) | ifm | IFT200 series | 1 |   |   | DI15 | On |   |   |   |
| CY25 | ST20/30 | Cap P&amp;P, horizontal (ret = ST20, ext = ST30) | SMC | MY1B20-250 | 1 | SV25A/B (double) | DO14, DO15 | DI16, DI17 | Retracted (over ST20) | 0.65 | 0.65 |   |
| CY26 | ST20/30 | Cap P&amp;P, vertical (ext = down) | SMC | MXQ12-75 | 1 | SV26 (single) | DO16 | DI18, DI19 | Retracted (up) | 0.4 | 0.4 |   |
| GR27 | ST20/30 | Cap P&amp;P gripper | SMC | MHZ2-16D | 1 | SV27A/B (double) | DO17, DO18 | DI20, DI21 | Closed (holding cap) | 0.2 | 0.2 | waits with a cap in hand |
| ST30  CAP AND TORQUE |   |   |   |   |   |   |   |   |   |   |   |   |
| CY31 | ST30 | Body clamp | SMC | CDQ2 25-15 | 1 | SV31A/B (double) | DO19, DO20 | DI22, DI23 | Retracted (unclamped) | 0.3 | 0.3 |   |
| PX32 | ST30 | Body seated in nest | ifm | IFT200 series | 1 |   |   | DI24 | Off |   |   |   |
| CY35 | ST30 | Nutrunner slide (ext = down) | SMC | CXSM20-100 | 1 | SV35A/B (double) | DO21, DO22 | DI25, DI26 | Retracted (up) | 0.7 | 0.6 |   |
| NR36 | ST30 | DC nutrunner, cap drive | Kolver | KDS series | 1 | start / OK / NOK | DO23 | DI27, DI28 | Stopped | 3.1 |   | time is start to OK, pset 2, 1-3/4 turns to 35 in-lb |
| ST40  LEAK TEST |   |   |   |   |   |   |   |   |   |   |   |   |
| PX44 | ST40 | Assembly in nest | ifm | IFT200 series | 1 |   |   | DI29 | Off |   |   |   |
| CY41 | ST40 | Hold-down (ext = down) | SMC | CDQ2 40-50 | 1 | SV41A/B (double) | DO24, DO25 | DI30, DI31 | Retracted (up) | 0.55 | 0.5 |   |
| CY42 | ST40 | Seal plug, inlet | SMC | CDQ2 32-20 | 1 | SV42A/B (double) | DO26, DO27 | DI32, DI33 | Retracted | 0.35 | 0.3 | shares SV42 with CY43 |
| CY43 | ST40 | Seal plug, outlet | SMC | CDQ2 32-30 | 1 | SV42A/B (double) |   | DI34, DI35 | Retracted | 0.45 | 0.4 | shares SV42 with CY42 |
| LT45 | ST40 | Pressure decay leak tester | ATEQ | F620 | 1 | start / EOC / pass / fail | DO28 | DI36, DI37, DI38 | Idle |   |   | times per program 03 printout |
| CY46 | ST40 | Part ejector | SMC | - | 0 | - |   |   |   |   |   | DELETED rev B, SV46 is now a spare |
| ST50  LASER MARK |   |   |   |   |   |   |   |   |   |   |   |   |
| SH51 | ST50 | Enclosure shutter (open = ext) | SMC | CDQ2 16-50 | 1 | SV51 (single) | DO29 | DI39, DI40 | Closed (ret) | 0.25 | 0.25 |   |
| LM50 | ST50 | Fiber laser marker, 20 W, class 1 encl. | Keyence | MD-F series | 1 | trigger / busy / done | DO30 | DI41, DI42, DI43 | Idle | 1.65 |   | time is trigger to done, date code + part no. |
| ST60 / ST70  OUTFEED AND REJECT |   |   |   |   |   |   |   |   |   |   |   |   |
| CV60 | ST60 | Outfeed belt, indexing, 6 in. x 5 ft | Dorner | 2200 series | 1 | VFD60 run | DO31 |   | Stopped | 1.4 |   | time is one index incl. accel / decel |
| PE61 | ST60 | Outfeed full | Keyence | PR-G51 | 1 |   |   | DI44 | Off |   |   | holds RDY60 only when belt is backed up |
| CT70 | ST70 | Reject chute, locked bin | local build | EC-2614-70 | 1 |   |   |   |   |   |   |   |
| PE71 | ST70 | Reject in chute | Keyence | PR-G51 | 1 |   |   | DI45 | Off |   |   | confirms reject drop |

**Sheet: Robot bits**

| Robot / PLC bits used in the auto cycle (EtherNet/IP, rack 89) |   |   |   |
|---|---|---|---|
| Bit | Direction | Robot I/O | Meaning |
| RDY10 | PLC to robot | DI\[101\] | ST10 ready for robot |
| RDY30 | PLC to robot | DI\[102\] | ST30 ready for robot |
| RDY40 | PLC to robot | DI\[103\] | ST40 ready for robot |
| RDY60 | PLC to robot | DI\[104\] | ST60 ready for robot |
| PASS | PLC to robot | DI\[105\] | last leak test good, picks MARK50 or DROP70 |
| CLMPOFF | PLC to robot | DI\[106\] | CY12 or CY31 confirmed off the part |
| SHTR | PLC to robot | DI\[107\] | mark done, robot may leave ST50 |
| ZC10 | robot to PLC | DO\[101\] | robot clear of ST10 |
| ZC30 | robot to PLC | DO\[102\] | robot clear of ST30 |
| ZC40 | robot to PLC | DO\[103\] | robot clear of ST40 |
| ZC60 | robot to PLC | DO\[104\] | robot clear of ST60 |
| INPOS50 | robot to PLC | DO\[105\] | robot holding still at P50 |

**Sheet: Revs**

| Rev | Date | By | Change |
|---|---|---|---|
| - | 4/2/2026 | SE | First issue for purchasing |
| A | 4/21/2026 | SE | Added PX22, PE71. CY25 was CXSM, now MY1B |
| B | 5/11/2026 | SE | Deleted CY46 ejector. Stroke times filled in from bench dry cycle 5/8 |

## EC-2614-LO-01\_cell\_layout\_revB.pdf

[Open the file](inputs/EC-2614-LO-01_cell_layout_revB.pdf) · PDF, 4 KB

```
R911 reach
2300
1900
RB1
CV10
ST10
pick
ST20
cap shuttle
FB20 track
FB20
cap bowl
ST30
cap + torque
CY25 P&P
ST40
leak test
LT45
tester
ST50
laser encl.
CV60
ST60
drop
ST70
reject chute
bodies in  >>>
good parts out  >>>
guard, 6 ft, doors E (GS1) and W (GS2)
PNL
PLC1, R-30iB
OPR
HMI1
NOTES
1. Dimensions in mm. Plan view.
2. Robot base plate at +250 from table top. Table top 900 above floor.
3. Robot travel per part: ST10, ST30, ST40, ST50, ST60 (ST70 if reject), back to ST10.
4. ST20 to ST30 cap transfer is pneumatic, outside the robot path when CY25 is over ST20.
5. Laser enclosure is class 1 with SH51 closed or with robot end plate at P50.
ELDER CREEK AUTOMATION   Sacramento, CA
CELL LAYOUT - FILTER HOUSING ASSY & LEAK TEST CELL
Customer: Cache Slough Irrigation Products
Dwg: EC-2614-LO-01
Job: EC-2614   Drawn: S. Esposito
Date: 4/27/2026
Rev B   Sht 1 of 1
```

## EC-2614-SO-01\_sequence\_of\_operations\_revC.docx

[Open the file](inputs/EC-2614-SO-01_sequence_of_operations_revC.docx) · Word document, 41 KB

**EC-2614 Filter Housing Assembly & Leak Test Cell**

Sequence of Operations, automatic cycle

| **Rev** | **Date**  | **By** | **Change**                                                                                      |
|---------|-----------|--------|-------------------------------------------------------------------------------------------------|
| A       | 4/6/2026  | SE     | First issue                                                                                     |
| B       | 4/27/2026 | SE     | Cap P&P waits with a cap in hand. Ejector at ST40 removed                                       |
| C       | 5/13/2026 | SE     | Laser shutter closes behind the robot, robot no longer waits for it. Zone bits renamed RDY / ZC |

#### 1. What the cell does

Takes a 2 in. molded filter body (screen already in) off the infeed belt, puts a cap on it and drives it to torque, leak tests it, laser marks the good ones and sets them on the outfeed belt. One part number, CS-200F. One robot, RB1, with two grippers on a 180° wrist. GR1 carries bodies from ST10 to ST30 and tested assemblies from ST40 to ST60. GR2 only ever carries an untested assembly from ST30 to ST40.

Quoted rate is 200 an hour, one good part every 18.0 s, with the operator keeping the belt and the bowl full.

#### 2. How to read the steps

Each step starts when the one above it is done unless the last column says something else. Device tags and stroke times are in the device list EC-2614-DL-01. Robot moves are in the sim export, under the TP program named here. Leak tester times are on the program 03 printout. The few times that are not in any of those are written into the steps below.

#### 3. Zones and handshake

The robot stops at the approach point (A10, A30, A40, A60) and asks for the zone. It gets the grant 0.10 s after it arrives or 0.10 s after RDY comes on, whichever is later, then goes in. ST50 has no zone, nothing else moves there.

| **Zone** | **RDY comes on when**                         | **RDY goes off**   | **ZC goes off** | **ZC comes back on**                        |
|----------|-----------------------------------------------|--------------------|-----------------|---------------------------------------------|
| ST10     | CY12 extended on a body                       | ZC10 comes back on | at the grant    | robot back at A10                           |
| ST30     | NR36 OK and CY35 up, CY25 over ST20           | ZC30 comes back on | at the grant    | robot back at A30 with GR1 empty (step R12) |
| ST40     | LT45 end of cycle, CY42/43 retracted, CY41 up | ZC40 comes back on | at the grant    | robot back at A40 with GR2 empty (step R20) |
| ST60     | CV60 stopped                                  | ZC60 comes back on | at the grant    | robot back at A60                           |

No station device moves into a robot zone with ZC off, other than the clamp steps that are called out below.

#### 4. Robot, good part

| **Step** | **Action**                      | **TP program / line** | **Starts when**                         |
|----------|---------------------------------|-----------------------|-----------------------------------------|
| R1       | GR1 closes on body at P10       |                       | robot at P10. This is time zero         |
| R2       | CY12 retracts                   |                       | GR1 closed                              |
| R3       | Lift to A10                     | PICK10 / 9            | CY12 retracted                          |
| R4       | A10 to A30, GR2 comes round     | XFER30 / 2            |                                         |
| R5       | Grant, then down with GR2 empty | XFER30 / 5            | RDY30                                   |
| R6       | GR2 closes on capped assembly   |                       |                                         |
| R7       | CY31 unclamps                   |                       | GR2 closed                              |
| R8       | Up to A30, swap to GR1          | XFER30 / 10, 11       | CY31 retracted                          |
| R9       | Down with body                  | XFER30 / 13           |                                         |
| R10      | GR1 opens                       |                       | robot at P30. PX32 is made here         |
| R11      | CY31 clamps                     |                       | GR1 open. Robot does not wait for it    |
| R12      | Up to A30                       | XFER30 / 17           | GR1 open                                |
| R13      | A30 to A40, still on GR1        | XFER40 / 2            |                                         |
| R14      | Grant, then down with GR1 empty | XFER40 / 5            | RDY40                                   |
| R15      | GR1 closes on tested assembly   |                       |                                         |
| R16      | Up to A40, swap to GR2          | XFER40 / 9, 10        |                                         |
| R17      | Down with untested assembly     | XFER40 / 12           |                                         |
| R18      | GR2 opens                       |                       | robot at P40. PX44 is made here         |
| R20      | Up to A40                       | XFER40 / 16           | GR2 open                                |
| R21      | A40 to P50                      | MARK50 / 2            | PASS on. If FAIL, goes to DROP70        |
| R22      | SH51 opens, then LM50 marks     |                       | robot at P50                            |
| R23      | P50 to A60                      | DROP60 / 2            | LM50 done. SH51 closes at the same time |
| R24      | Grant, then down                | DROP60 / 5            | RDY60                                   |
| R25      | GR1 opens                       |                       |                                         |
| R26      | Up to A60                       | DROP60 / 9            |                                         |
| R27      | A60 to A10                      | DROP60 / 10           |                                         |
| R28      | Grant, then down to P10         | PICK10 / 4            | RDY10                                   |

R19 not used.

#### 5. Stations

##### ST10 body infeed

| **Step** | **Action**                                                                         | **Starts when**                                                           |
|----------|------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| 10.1     | CY11 separator pin drops (retracts)                                                | ZC10 comes back on after the pick                                         |
| 10.2     | Body rides through. PE13 comes on 0.10 s after the pin is down and stays on 0.40 s | CY11 retracted                                                            |
| 10.3     | CY11 pin back up                                                                   | PE13 goes off. Flanges keep a gap between bodies, so the next one is held |
| 10.4     | Body reaches end stop, PE12 on, 1.60 s after the pin is down                       | CY11 retracted                                                            |
| 10.5     | CY12 locator extends                                                               | PE12 on for 0.20 s                                                        |

PE12 drops out when the robot starts to lift the body.

##### ST20 cap feed and cap P&P

| **Step** | **Action**                                                           | **Starts when**           |
|----------|----------------------------------------------------------------------|---------------------------|
| 20.1     | CY25 extends over ST30 with cap                                      | ZC30 on and CY31 extended |
| 20.2     | CY26 down, GR27 opens, CY26 up, CY25 retracts to ST20                | one after the other       |
| 20.3     | CY26 down, GR27 closes on next cap, CY26 up. P&P waits here for 20.1 | CY25 retracted            |
| 20.4     | CY21 shuttle retracts to the track                                   | CY26 up with cap          |
| 20.5     | Cap slides into shuttle, PX22 on 0.50 s after the shuttle is back    | CY21 retracted            |
| 20.6     | CY21 extends to the pick position                                    | PX22 on                   |

PX22 drops out when CY26 starts up with the cap in 20.3.

##### ST30 cap and torque

| **Step** | **Action**                           | **Starts when**                      |
|----------|--------------------------------------|--------------------------------------|
| 30.1     | CY35 brings the nutrunner down       | CY25 retracted after placing the cap |
| 30.2     | NR36 runs to OK                      | CY35 extended                        |
| 30.3     | CY35 up. CY31 stays clamped until R7 | NR36 OK                              |

PX32 drops out when the robot starts to lift the assembly in R8.

##### ST40 leak test

| **Step** | **Action**                                  | **Starts when**                                      |
|----------|---------------------------------------------|------------------------------------------------------|
| 40.1     | CY41 hold-down comes down                   | ZC40 back on and PX44 made                           |
| 40.2     | CY42 and CY43 seal plugs extend together    | CY41 extended                                        |
| 40.3     | LT45 start, runs program 03 to end of cycle | both seal plugs extended                             |
| 40.4     | CY42 and CY43 retract together              | LT45 end of cycle. Never before the dump is finished |
| 40.5     | CY41 up                                     | both seal plugs retracted                            |

PX44 drops out when the robot starts to lift the tested assembly in R16.

##### ST60 outfeed

CV60 indexes once each time ZC60 comes back on.

#### 6. Timing chart

Timing chart will be EC-2614-TC-01, first issue rev A. It goes in the design package with this document and the PLC program gets written from it.

- One steady-state cycle, good parts, all stations loaded. Time zero is R1. Anything that is still running at the end of the cycle picks up again at the left edge.

- One line for every device in the device list that changes state in the cycle, plus RB1 and the RDY and ZC bits. Group the lines by station. Cylinder end switches do not get a line, the end of the stroke is the switch.

- Line low = home state in the device list, high = the other state. Show the stroke as a ramp. Sensors and bits are low = off, high = on. Show the LT45 phases and label the robot moves.

- Event list to go with it, in time order: event no., device, action, what starts it, start, duration, end. Seconds, two decimals.

- Chart has to print on one 11 x 17 landscape sheet with our title block information on it.

- Reject cycle is not charted.

## EC-2614\_sim\_move\_times\_0513.csv

[Open the file](inputs/EC-2614_sim_move_times_0513.csv) · CSV table, 1 KB

| # Cell: EC-2614\_v7   Robot: LR Mate 200iD/7L   Exported: 2026-05-13 10:22   User: SE |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # Override 100 %  payload sched 2 (dual gripper + 2 parts)  times are arm motion only incl. FINE settle - no gripper or I/O waits |   |   |   |   |   |   |   |   |
| # Axx = approach / clear point above station xx   Pxx = part position at station xx |   |   |   |   |   |   |   |   |
| tp\_program | line | from | to | motion | speed | tool | time\_s | comment |
| HOME | 3 | HOME | A10 | J | 50% | GR1 | 1.86 | start-up only |
| PICK10 | 4 | A10 | P10 | L | 600mm/s | GR1 | 0.48 |   |
| PICK10 | 9 | P10 | A10 | L | 600mm/s | GR1 | 0.46 | with body |
| XFER30 | 2 | A10 | A30 | J | 100% | GR2 | 1.12 | tool comes round to GR2 on the way |
| XFER30 | 5 | A30 | P30 | L | 600mm/s | GR2 | 0.48 |   |
| XFER30 | 10 | P30 | A30 | L | 600mm/s | GR2 | 0.44 | with assembly |
| XFER30 | 11 | A30 | A30 | J | 100% | GR2&gt;GR1 | 0.62 | J6 180 swap |
| XFER30 | 13 | A30 | P30 | L | 500mm/s | GR1 | 0.52 | with body |
| XFER30 | 17 | P30 | A30 | L | 600mm/s | GR1 | 0.42 |   |
| XFER40 | 2 | A30 | A40 | J | 100% | GR1 | 0.94 |   |
| XFER40 | 5 | A40 | P40 | L | 500mm/s | GR1 | 0.56 |   |
| XFER40 | 9 | P40 | A40 | L | 600mm/s | GR1 | 0.52 | with tested assy |
| XFER40 | 10 | A40 | A40 | J | 100% | GR1&gt;GR2 | 0.62 | J6 180 swap |
| XFER40 | 12 | A40 | P40 | L | 500mm/s | GR2 | 0.60 | with untested assy |
| XFER40 | 16 | P40 | A40 | L | 600mm/s | GR2 | 0.48 |   |
| MARK50 | 2 | A40 | P50 | J | 80% | GR1 | 1.06 | presents label pad to LM50, good parts |
| DROP60 | 2 | P50 | A60 | J | 100% | GR1 | 0.84 |   |
| DROP60 | 5 | A60 | P60 | L | 500mm/s | GR1 | 0.46 |   |
| DROP60 | 9 | P60 | A60 | L | 600mm/s | GR1 | 0.40 |   |
| DROP60 | 10 | A60 | A10 | J | 100% | GR1 | 1.24 |   |
| DROP70 | 2 | A40 | P70 | J | 100% | GR1 | 0.92 | reject path |
| DROP70 | 6 | P70 | A10 | J | 100% | GR1 | 1.38 | reject path |
| HOME | 8 | A10 | HOME | J | 50% | GR1 | 1.90 | end of run only |

## LT45\_program\_03\_printout.pdf

[Open the file](inputs/LT45_program_03_printout.pdf) · PDF, 3 KB

```
LEAK TESTER PARAMETER PRINTOUT
Instrument : ATEQ F620            Tag: LT45      Job: EC-2614
Program    : 03  CS-200F 2IN FILTER ASSY
Type       : pressure decay, direct
Printed    : 05/12/2026 14:37     Operator: SE
PHASE
TIME (s)
NOTE
COUPLING WAIT
0.2
after START input
FILL
4.0
to 200 kPa, regulator 1
STABILIZE
4.5
TEST
3.5
PASS / FAIL output set at end of test
DUMP
1.5
END OF CYCLE output set at end of dump
TOTAL CYCLE
13.7
PARAMETER
VALUE
UNIT
Test pressure
200.0
kPa
Max fill
215.0
kPa
Min fill
190.0
kPa
Reject, test
60
Pa
Reject, reference
-20
Pa
Assy + line volume
610
cm3
Dump mode
through tester
-
Auto zero
every 50 cycles
between cycles, idle time
CORRELATION RUN 05/12
DECAY (Pa)
RESULT
Master good (sealed)
4
PASS
Master good (sealed)
6
PASS
Leak std 10 cc/min
97
FAIL
Leak std 10 cc/min
95
FAIL
Sample 1
11
PASS
Sample 2
14
PASS
Sample 3
9
PASS
Sample 4
12
PASS
Times and limits agreed with S. Rivera, Cache Slough quality, 05/12/2026.
Fill and stabilize came up from 3.5 / 4.0 so the warm bodies settle out.
```
