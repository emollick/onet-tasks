# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R1\_RestoreData\_2026-Q2.pdf

[Open the file](output/R1_RestoreData_2026-Q2.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
R1 Restore Data Sheet
Booth 1 - HVOF   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R1   Page 1 of 2   (data on the back)
Robot / booth
R1, Booth 1 - HVOF
Model
IRB 2600-20/1.65
Robot s/n
2600-501873
Controller s/n
26-58204
System name
IRB2600_HVOF
RobotWare
6.08.01.00
Options
748-1 DeviceNet Lean, 610-1 Independent Axis,
608-1 World Zones, 616-1 PC Interface
IP address *
192.168.125.11
Set / date taken
2026-Q2, 06/12/2026
External axis
TTBL (turntable)
READ THIS FIRST
•  SMB battery shows a Low warning (06/12/26). Do not switch the main power off until the robot and the turntable are standing on
their zero marks. The positions may be lost as soon as the power goes off.
•  The good 4471 program is the one loaded in the controller, not the one in HOME:/PARTS. Two points were moved 06/10/26
and not yet saved. The good file is RAPID/TASK1/PROGMOD/P4471_SLV.mod in the set. Do not load P4471 from PARTS. The
points are on the back.
•  TTBL, the turntable, is not active at power-up. Activate it on the pendant (Jogging > Mechanical unit > TTBL > Activate) before
you jog it or update its counter.
Motor calibration offsets and working range
Axis
Motor
Offset to use (rad)
Label (rad)
Label check
Range from
Range to
Axis 1
rob1_1
2.46183
2.4618
agrees
−120°
120°
Axis 2
rob1_2
5.10927
5.1093
agrees
−95°
155°
Axis 3
rob1_3
0.83347
0.8335
agrees
−180°
75°
Axis 4
rob1_4
3.97216
3.9722
agrees
−400°
400°
Axis 5
rob1_5
1.20558
1.2056
agrees
−120°
120°
Axis 6
rob1_6
4.68871
4.6887
agrees
−400°
400°
TTBL
M7DM1
3.15524
3.1552
agrees
−18,000,000°
18,000,000°
Offsets are from MOC.cfg. Label read 06/12/26, label dated 11/2018. Commutation offset is 1.5708 rad on every motor. TTBL turns endlessly in
practice.
Job A. SMB battery change
A1
Open ABB menu > Calibration > ROB_1 > Calib. Parameters > Edit Motor Calibration Offset. Compare with the table above (same
for TTBL). Change nothing. If a value differs, stop and call Robotics Engineering.
A2
Jog axes 1 to 6 to 0° so that the sync marks line up. Axes 4 and 6 can stand a full turn out with the marks lined up, so read 0° on
the pendant too. Activate TTBL and jog it to its 0° mark.
A3
Motors off. Main switch off and locked out. Wear an ESD wrist strap. The battery is on the robot side, with the SMB, not in this
cabinet. Change the pack.
A4
Power on. Do not move anything. Calibration > ROB_1 and then TTBL > Rev. Counters > Update Revolution Counters, all axes.
Activate TTBL before you update it. Afterwards it must read 0°. If it reads about 6° off, the table is one turn out (gear 30.5 to 1): turn
it one full turn and update again.
A5
In manual reduced speed, jog away and back to 0°. The marks must line up again. Repeat the check in step A1. Then go home
(see back).
A6
Do not fine calibrate and do not edit an offset for a battery change. Tell Robotics Engineering the date, for the register.
Job B. Full restore (lost controller, dead memory card)
B1
The controller must already run system IRB2600_HVOF on RobotWare 6.08.01.00 with the options listed above. With a blank card,
that system has to be built first in RobotStudio (Installation Manager). The key strings are in BACKINFO/keystr.txt. Without 610-1
Independent Axis the turntable jobs will not run.
B2
From the server or off-site drive, unzip RBK_2026-Q2.zip. Copy this folder, whole and under the same name, to a USB stick:
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612
B3
ABB menu > Backup and Restore > Restore System. Choose that folder and tap Restore. The controller restarts by itself.
B4
Before motors on: compare every offset with the table above (step A1) and correct any that differ. If the pendant says SMB and
controller data differ, keep the side that matches the table.
B5
Compare base frame, gravity beta and arm load with the back (Control Panel > Configuration > Motion). Check the TTBL base
frame and transmission too.
B6
If positions were lost, jog every axis to its sync mark by eye (axes 4 and 6: the turn where the hoses hang without a twist). Then do
step A4.
B7
Inputs and Outputs: all 3 I/O devices on the back must be running.
B8
Manual reduced speed. Jog to 0° and check the marks, then TTBL. Go home and see that doAtHome comes on. Check a known
point with tPointer in the work object. Run one job dry, gun off, before production.

--- page 2 of 2 ---
R1 Restore data
Booth 1 - HVOF   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R1   Page 2 of 2
Frames and loads
X, Y, Z (mm)
Orientation q1, q2, q3, q4
Robot base frame
0, 0, 450
1, 0, 0, 0
TTBL base frame
1185.42, −12.5, 710.36
0.999999, 0.000812, 0.001105, 0
Gravity beta
0 rad (0°), robot stands upright
Arm load
r1_load_3 (on axis 3): 6.5 kg, center of gravity X, Y, Z = 120, 50, 140 mm
TTBL transmission
−30.5 motor turns per table turn (rotating). The minus sign matters.
Tools (tooldata)
Tool
Declared in
TCP X, Y, Z (mm)
Orientation q1, q2, q3, q4
Mass
(kg)
Center of
gravity (mm)
Inertia Ix, Iy, Iz
(kgm²)
tDJ2700
NB_DATA.sys
148.36, −1.82, 212.45
0.92388, 0, 0.382683, 0
8.4
42, −3, 96
0.085, 0.092, 0.031
tPyro
NB_DATA.sys
−96.1, 40.25, 118.7
1, 0, 0, 0
8.4
42, −3, 96
0.085, 0.092, 0.031
tPointer
NB_DATA.sys
0.12, −0.35, 242.08
1, 0, 0, 0
1.2
0, 0, 90
0, 0, 0
Work objects (wobjdata)
Work object
Declared in
User frame X, Y, Z (mm)
User frame q1, q2, q3, q4
Object frame
Moves with
wTTBL
NB_DATA.sys
0, 0, 0
1, 0, 0, 0
0, 0, 0 / 1, 0, 0, 0
TTBL
wFixed
NB_DATA.sys
1042.66, −318.4, 905.13
0.999998, 0.0008, −0.0011, 0.0015
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
All tools are held by the robot. Load axes q = 1, 0, 0, 0. NB_DATA.sys is in RAPID/TASK1/SYSMOD. tool0 and wobj0 are ABB standard.
I/O devices on DeviceNet, controller address 2, 500 kbit/s
Device
Type
Address
Signals (bit, name)
BOARD10
DSQC 652
10
Out: 0 doGunOn, 1 doPowder, 2 doTblRun, 3 doAlarm, 4 doAtHome
In: 0 diBoothOK, 1 diFlameOK, 2 diTblAtSpd, 3 diCoolFlow, 4 diDoorClosed
BOARD11
DSQC 651
11
No signals mapped
GUNCTRL
Gun console gateway
20
Analog in: 0-15 aiPartTemp
Tasks and modules
Task
Type
Loaded from disk at start-up
In the task at back-up
T_ROB1
NORMAL, motion
HOME:/SYS/NB_UTIL.sys
MainModule.mod, P4471_SLV.mod, BASE.sys, NB_DATA.sys,
NB_UTIL.sys, user.sys
NB_DATA.sys holds the cell tools, work objects and home, and is in task memory only. Do not use Reset RAPID (P-start). It brings
back only the start-up files. If NB_DATA is gone, load it from RAPID/TASK1/SYSMOD in the set.
Part programs: HOME:/PARTS on the controller
In the set: HOME/PARTS. The operator loads one at a time from HOME:/PARTS.
P4012_RTR rev B
P4055_SEA rev A
P4102_BSH rev C
P4177_PLG rev C
P4210_GAT rev A
P4211_SEA rev A
P4288_SHF rev A
P4306_SLV rev B
P4398_SLV rev A
P4471_SLV rev D (loaded)
P4502_WRG rev A
P5120_PLG rev A
P4471_SLV: the two points moved 06/10/26 (end overspray)
Point
Good: loaded program, X, Y, Z (mm)
Old: HOME:/PARTS copy, X, Y, Z (mm)
pZ1
−289.3, 7.48, 79.78
−287.36, 7.48, 77.17
pOver
−290.44, 7.61, 354.55
−288.37, 7.61, 350.17
Everything else in the two copies is the same. Both say REV D in the header, so the rev letter does not tell them apart.
Other notes for this robot
•  Home (jHome): axes 0, −25, 15, 0, 60, 0°. doAtHome is on within 2° of it.
•  All part programs except P4210 and P4211 use the turntable and need option 610-1.
* The back-up does not hold the IP address. It is from the robot register, as is the booth name. Label readings, battery state and dates of work are
from the pull sheet of 06/12/26 and the back-up log. All settings are from set 2026-Q2.
```

## R2\_RestoreData\_2026-Q2.pdf

[Open the file](output/R2_RestoreData_2026-Q2.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
R2 Restore Data Sheet
Booth 2 - Plasma   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R2   Page 1 of 2   (data on the back)
Robot / booth
R2, Booth 2 - Plasma
Model
IRB 4600-40/2.55
Robot s/n
4600-112946
Controller s/n
46-60377
System name
IRB4600_PLASMA
RobotWare
6.08.01.00
Options
748-1 DeviceNet Lean, 608-1 World Zones, 616-1 PC
Interface, 623-1 Multitasking
IP address *
192.168.125.12
Set / date taken
2026-Q2, 06/12/2026
External axis
None
READ THIS FIRST
•  The Axis 6 label on the arm is wrong. Do not type it in. Axis 6 was fine calibrated 02/19/26. Right value 4.40126, label still says
4.3879. The new label has not come in.
•  Gun tool tF4MB was taught again 05/07/26 for the new gun mount bracket. Sets from 2026-Q1 and before hold the old TCP. Do
not use them for NB_DATA.
•  There are two tasks. T_MON runs in the background and shuts the gun off when coolant flow is lost. Both tasks must be back
before the gun is lit.
Motor calibration offsets and working range
Axis
Motor
Offset to use (rad)
Label (rad)
Label check
Range from
Range to
Axis 1
rob1_1
1.07742
1.0774
agrees
−150°
150°
Axis 2
rob1_2
3.36619
3.3662
agrees
−90°
150°
Axis 3
rob1_3
5.82904
5.8290
agrees
−180°
75°
Axis 4
rob1_4
0.29463
0.2946
agrees
−400°
400°
Axis 5
rob1_5
2.91587
2.9159
agrees
−125°
120°
Axis 6
rob1_6
4.40126
4.3879
WRONG LABEL. Use
the offset at left.
−400°
400°
Offsets are from MOC.cfg. Label read 06/12/26, label dated 03/2019. Commutation offset is 1.5708 rad on every motor.
Job A. SMB battery change
A1
Open ABB menu > Calibration > ROB_1 > Calib. Parameters > Edit Motor Calibration Offset. Compare with the table above.
Change nothing. If a value differs, stop and call Robotics Engineering.
A2
Jog axes 1 to 6 to 0° so that the sync marks line up. Axes 4 and 6 can stand a full turn out with the marks lined up, so read 0° on
the pendant too.
A3
Motors off. Main switch off and locked out. Wear an ESD wrist strap. The battery is on the robot side, with the SMB, not in this
cabinet. Change the pack.
A4
Power on. Do not move anything. Calibration > ROB_1 > Rev. Counters > Update Revolution Counters, all axes.
A5
In manual reduced speed, jog away and back to 0°. The marks must line up again. Repeat the check in step A1. Then go home
(see back).
A6
Do not fine calibrate and do not edit an offset for a battery change. Tell Robotics Engineering the date, for the register.
Job B. Full restore (lost controller, dead memory card)
B1
The controller must already run system IRB4600_PLASMA on RobotWare 6.08.01.00 with the options listed above. With a blank
card, that system has to be built first in RobotStudio (Installation Manager). The key strings are in BACKINFO/keystr.txt. Without
623-1 Multitasking T_MON will not run.
B2
From the server or off-site drive, unzip RBK_2026-Q2.zip. Copy this folder, whole and under the same name, to a USB stick:
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612
B3
ABB menu > Backup and Restore > Restore System. Choose that folder and tap Restore. The controller restarts by itself.
B4
Before motors on: compare every offset with the table above (step A1) and correct any that differ. Axis 6 from the table, not from
the label. If the pendant says SMB and controller data differ, keep the side that matches the table.
B5
Compare base frame, gravity beta and arm load with the back (Control Panel > Configuration > Motion).
B6
If positions were lost, jog every axis to its sync mark by eye (axes 4 and 6: the turn where the hoses hang without a twist). Then do
step A4.
B7
Inputs and Outputs: all 3 I/O devices on the back must be running. Check that diHopper1Low and diHopper2Low change with the
switches.
B8
Manual reduced speed. Jog to 0° and check the marks. Go home and see that doAtHome comes on. Check a known point with
tPointer in the work object. Run one job dry, gun off, before production.

--- page 2 of 2 ---
R2 Restore data
Booth 2 - Plasma   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R2   Page 2 of 2
Frames and loads
X, Y, Z (mm)
Orientation q1, q2, q3, q4
Robot base frame
0, 0, 300
1, 0, 0, 0
Gravity beta
0 rad (0°), robot stands upright
Arm load
r1_load_3 (on axis 3): 11.2 kg, center of gravity X, Y, Z = 180, 60, 200 mm
Tools (tooldata)
Tool
Declared in
TCP X, Y, Z (mm)
Orientation q1, q2, q3, q4
Mass
(kg)
Center of
gravity (mm)
Inertia Ix, Iy, Iz
(kgm²)
tBoreExt3108
HOME/PARTS/
P3108_HSG.mo
d
61.4, −2.15, 486.72
0.707107, 0, 0.707107, 0
7.9
14, −1, 188
0.31, 0.31, 0.04
tF4MB
NB_DATA.sys
121.93, 0.64, 268.31
0.707107, 0, 0.707107, 0
9.8
38, 2, 121
0.14, 0.15, 0.04
tF4_90
NB_DATA.sys
4.75, −1.1, 331.26
1, 0, 0, 0
10.6
12, 1, 158
0.22, 0.22, 0.03
tPointer
NB_DATA.sys
0.08, 0.22, 241.77
1, 0, 0, 0
1.2
0, 0, 90
0, 0, 0
Work objects (wobjdata)
Work object
Declared in
User frame X, Y, Z (mm)
User frame q1, q2, q3, q4
Object frame
Moves with
wLathe
NB_DATA.sys
1386.52, −204.75, 1012.38
0.70709, 0.0021, 0.0018, 0.707117
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
wTable
NB_DATA.sys
1251.08, 466.31, 874.92
0.999999, 0.0009, 0.0012, −0.0007
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
All tools are held by the robot. Load axes q = 1, 0, 0, 0. NB_DATA.sys is in RAPID/TASK1/SYSMOD. tool0 and wobj0 are ABB standard.
I/O devices on DeviceNet, controller address 2, 500 kbit/s
Device
Type
Address
Signals (bit, name)
BOARD10
DSQC 652
10
Out: 0 doGunOn, 1 doPowder, 2 doTblRun, 3 doAlarm, 4 doAtHome
In: 0 diBoothOK, 1 diFlameOK, 2 diTblAtSpd, 3 diCoolFlow, 4 diDoorClosed,
8 diHopper1Low, 9 diHopper2Low
BOARD11
DSQC 651
11
Analog out: 0-15 aoTblRpm
GUNCTRL
Gun console gateway
20
Analog in: 0-15 aiPartTemp
Tasks and modules
Task
Type
Loaded from disk at start-up
In the task at back-up
T_ROB1
NORMAL, motion
HOME:/SYS/NB_UTIL.sys
MainModule.mod, P3044_LNR.mod, BASE.sys, NB_DATA.sys,
NB_UTIL.sys, user.sys
T_MON
SEMISTATIC,
background
HOME:/SYS/MON_MAIN.mod
MON_MAIN.mod, BASE.sys, user.sys
NB_DATA.sys holds the cell tools, work objects and home, and is in task memory only. Do not use Reset RAPID (P-start). It brings
back only the start-up files. If NB_DATA is gone, load it from RAPID/TASK1/SYSMOD in the set.
Part programs: HOME:/PARTS on the controller
In the set: HOME/PARTS. The operator loads one at a time from HOME:/PARTS.
P3018_FAN rev B
P3044_LNR rev D (loaded)
P3108_HSG rev C
P3156_GUI rev A
P3202_RLR rev B
P3260_SEA rev B
P3275_IMP rev A
P3311_HSG rev A
P3312_HSG rev A
Other notes for this robot
•  Home (jHome): axes 0, −30, 20, 0, 55, 0°. doAtHome is on within 2° of it.
•  P3108 brings its own tool, tBoreExt3108. The tool is only there while P3108 is loaded.
•  Hopper switches wired in May 2026 are on BOARD10, input bits 8 and 9. No program reads them yet.
* The back-up does not hold the IP address. It is from the robot register, as is the booth name. Label readings, battery state and dates of work are
from the pull sheet of 06/12/26 and the back-up log. All settings are from set 2026-Q2.
```

## R3\_RestoreData\_2026-Q2.pdf

[Open the file](output/R3_RestoreData_2026-Q2.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
R3 Restore Data Sheet
Booth 3 - Arc spray   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R3   Page 1 of 2   (data on the back)
Robot / booth
R3, Booth 3 - Arc spray
Model
IRB 2400/16
Robot s/n
24-19035
Controller s/n
24-31188
System name
IRB2400_ARC
RobotWare
5.15.05
Options
709-1 DeviceNet Master/Slave, 608-1 World Zones,
616-1 PC Interface
IP address *
192.168.125.13
Set / date taken
2026-Q2, 06/12/2026
External axis
None
READ THIS FIRST
•  SMB battery shows a Low warning (06/12/26). Do not switch the main power off until every axis is standing on its zero mark. The
positions may be lost as soon as the power goes off.
•  Axis 5 has a new motor (04/22/26). Right offset 3.18347. It was fine calibrated by ABB service and the new label agrees. Sets
from 2026-Q1 and before hold the old motor, 3.60912. Never restore this robot from them.
•  The back-up folder name ends in _B. The folder of the same name without _B on the USB stick broke off half way and must not be
used.
Motor calibration offsets and working range
Axis
Motor
Offset to use (rad)
Label (rad)
Label check
Range from
Range to
Axis 1
rob1_1
4.21396
4.2140
agrees
−180°
180°
Axis 2
rob1_2
0.65178
0.6518
agrees
−100°
110°
Axis 3
rob1_3
2.08437
2.0844
agrees
−60°
65°
Axis 4
rob1_4
5.47729
5.4773
agrees
−200°
200°
Axis 5
rob1_5
3.18347
3.1835
agrees
−120°
120°
Axis 6
rob1_6
1.94287
1.9429
agrees
−400°
400°
Offsets are from MOC.cfg. Label read 06/12/26, label dated 04/22/2026. Commutation offset is 1.5708 rad on every motor.
Job A. SMB battery change
A1
Open ABB menu > Calibration > ROB_1 > Calib. Parameters > Edit Motor Calibration Offset. Compare with the table above.
Change nothing. If a value differs, stop and call Robotics Engineering.
A2
Jog axes 1 to 6 to 0° so that the sync marks line up. Axis 6 can stand a full turn out with the marks lined up, so read 0° on the
pendant too.
A3
Motors off. Main switch off and locked out. Wear an ESD wrist strap. The battery is on the robot side, with the SMB, not in this
cabinet. Change the pack.
A4
Power on. Do not move anything. Calibration > ROB_1 > Rev. Counters > Update Revolution Counters, all axes.
A5
In manual reduced speed, jog away and back to 0°. The marks must line up again. Repeat the check in step A1. Then go home
(see back).
A6
Do not fine calibrate and do not edit an offset for a battery change. Tell Robotics Engineering the date, for the register.
Job B. Full restore (lost controller, dead memory card)
B1
The controller must already run system IRB2400_ARC on RobotWare 5.15.05 with the options listed above. With a blank card, that
system has to be built first in RobotStudio (System Builder). The key strings are in BACKINFO/keystr.txt. Do not use RobotWare 6
on this controller.
B2
From the server or off-site drive, unzip RBK_2026-Q2.zip. Copy this folder, whole and under the same name, to a USB stick:
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B
B3
ABB menu > Backup and Restore > Restore System. Choose that folder and tap Restore. The controller restarts by itself.
B4
Before motors on: compare every offset with the table above (step A1) and correct any that differ. If the pendant says SMB and
controller data differ, keep the side that matches the table.
B5
Compare base frame, gravity beta and arm load with the back (Control Panel > Configuration > Motion).
B6
If positions were lost, jog every axis to its sync mark by eye (axis 6: the turn where the hoses hang without a twist). Then do step
A4.
B7
Inputs and Outputs: both I/O devices on the back must be running.
B8
Manual reduced speed. Jog to 0° and check the marks. Go home and see that doAtHome comes on. Check a known point with
tPointer in the work object. Run one job dry, gun off, before production.

--- page 2 of 2 ---
R3 Restore data
Booth 3 - Arc spray   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R3   Page 2 of 2
Frames and loads
X, Y, Z (mm)
Orientation q1, q2, q3, q4
Robot base frame
0, 0, 0
1, 0, 0, 0
Gravity beta
0 rad (0°), robot stands upright
Arm load
r1_load_3 (on axis 3): 8 kg, center of gravity X, Y, Z = 100, 40, 120 mm
Tools (tooldata)
Tool
Declared in
TCP X, Y, Z (mm)
Orientation q1, q2, q3, q4
Mass
(kg)
Center of
gravity (mm)
Inertia Ix, Iy, Iz
(kgm²)
tArc8830
NB_DATA.sys
96.2, 12.74, 301.55
0.92388, 0, 0.382683, 0
7.1
31, 8, 104
0.07, 0.07, 0.02
tPointer
NB_DATA.sys
−0.2, 0.15, 241.9
1, 0, 0, 0
1.2
0, 0, 90
0, 0, 0
Work objects (wobjdata)
Work object
Declared in
User frame X, Y, Z (mm)
User frame q1, q2, q3, q4
Object frame
Moves with
wLathe
NB_DATA.sys
1108.94, −512.2, 788.46
0.707105, −0.0013, 0.0016, 0.707106
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
wFloor
NB_DATA.sys
902.35, 611.07, 212.6
0.999997, 0.0017, −0.0014, 0.0006
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
All tools are held by the robot. Load axes q = 1, 0, 0, 0. NB_DATA.sys is in RAPID/TASK1/SYSMOD. tool0 and wobj0 are ABB standard.
I/O devices on DeviceNet1, controller address 2, 500 kbit/s
Device
Type
Address
Signals (bit, name)
BOARD10
DSQC 652
10
Out: 0 doGunOn, 1 doWireFeed, 2 doTblRun, 3 doAlarm, 4 doAtHome
In: 0 diBoothOK, 1 diFlameOK, 2 diTblAtSpd, 3 diCoolFlow, 4 diDoorClosed
BOARD11
DSQC 651
11
Analog out: 0-15 aoTblRpm
Analog in: 16-31 aiPartTemp
Tasks and modules
Task
Type
Loaded from disk at start-up
In the task at back-up
T_ROB1
NORMAL, motion
HOME:/SYS/NB_UTIL.sys
A2070_TNK.mod, MainModule.mod, BASE.sys, NB_DATA.sys,
NB_UTIL.sys, user.sys
NB_DATA.sys holds the cell tools, work objects and home, and is in task memory only. Do not use Reset RAPID (P-start). It brings
back only the start-up files. If NB_DATA is gone, load it from RAPID/TASK1/SYSMOD in the set.
Part programs: HOME:/PARTS on the controller
In the set: HOME/PARTS. The operator loads one at a time from HOME:/PARTS.
A2005_ROL rev B
A2019_SHF rev A
A2033_BRG rev C
A2047_HSG rev A
A2061_FLG rev A
A2070_TNK rev B (loaded)
Other notes for this robot
•  Home (jHome): axes 0, −20, 10, 0, 70, 0°. doAtHome is on within 2° of it.
•  HOME:/notes.txt says: wire spool change, jog to P_HOME first. No P_HOME exists in the programs. Home is jHome.
•  HOME:/notes.txt also says: A2070 lids, 3 passes only, customer OK 12/03/25. The program is set to 3.
* The back-up does not hold the IP address. It is from the robot register, as is the booth name. Label readings, battery state and dates of work are
from the pull sheet of 06/12/26 and the back-up log. All settings are from set 2026-Q2.
```

## R4\_RestoreData\_2026-Q2.pdf

[Open the file](output/R4_RestoreData_2026-Q2.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
R4 Restore Data Sheet
Blast room - grit blast   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R4   Page 1 of 2   (data on the back)
Robot / booth
R4, Blast room - grit blast
Model
IRB 1600-10/1.45
Robot s/n
1600-504410
Controller s/n
16-57119
System name
IRB1600_BLAST_613
RobotWare
6.13.04.00
Options
748-1 DeviceNet Lean, 616-1 PC Interface
IP address *
192.168.125.14
Set / date taken
2026-Q2, 06/12/2026
External axis
None
READ THIS FIRST
•  This robot hangs upside down. Base frame Z is 2850 mm, turned 180° about Y, and gravity beta is 180°. Check all three before
motors on. With gravity beta at 0 the controller works out the arm weight the wrong way round.
•  Only sets from 2026-Q2 on fit this controller. The memory card failed 05/20/26 and ABB service built a new system
(IRB1600_BLAST_613, RobotWare 6.13.04) on 05/21/26. 2026-Q1 and older are RobotWare 6.08 and will not restore.
•  The blast programs are in task memory only. There is no copy in HOME. If the program is reset or the task emptied they are
gone. Load them back from RAPID/TASK1/PROGMOD in the set.
Motor calibration offsets and working range
Axis
Motor
Offset to use (rad)
Label (rad)
Label check
Range from
Range to
Axis 1
rob1_1
5.93271
5.9327
agrees
−180°
180°
Axis 2
rob1_2
1.48806
1.4881
agrees
−90°
120°
Axis 3
rob1_3
3.02653
3.0265
agrees
−235°
55°
Axis 4
rob1_4
2.17944
2.1794
agrees
−200°
200°
Axis 5
rob1_5
0.46132
0.4613
agrees
−115°
115°
Axis 6
rob1_6
3.75598
3.7560
agrees
−400°
400°
Offsets are from MOC.cfg. Label read 06/12/26, label dated 08/2023. Commutation offset is 1.5708 rad on every motor.
Job A. SMB battery change
A1
Open ABB menu > Calibration > ROB_1 > Calib. Parameters > Edit Motor Calibration Offset. Compare with the table above.
Change nothing. If a value differs, stop and call Robotics Engineering.
A2
Jog axes 1 to 6 to 0° so that the sync marks line up. Axis 6 can stand a full turn out with the marks lined up, so read 0° on the
pendant too. The robot hangs, so watch the nozzle and hose.
A3
Motors off. Main switch off and locked out. Wear an ESD wrist strap. The battery is on the robot side, with the SMB, not in this
cabinet. Change the pack.
A4
Power on. Do not move anything. Calibration > ROB_1 > Rev. Counters > Update Revolution Counters, all axes.
A5
In manual reduced speed, jog away and back to 0°. The marks must line up again. Repeat the check in step A1. Then go home
(see back).
A6
Do not fine calibrate and do not edit an offset for a battery change. Tell Robotics Engineering the date, for the register.
Job B. Full restore (lost controller, dead memory card)
B1
The controller must already run system IRB1600_BLAST_613 on RobotWare 6.13.04.00 with the options listed above. With a
blank card, that system has to be built first in RobotStudio (Installation Manager). The key strings are in BACKINFO/keystr.txt.
B2
From the server or off-site drive, unzip RBK_2026-Q2.zip. Copy this folder, whole and under the same name, to a USB stick:
RBK_2026-Q2/R4_20260612/CONTROLLER/IRB1600_BLAST_613_Backup_20260612
B3
ABB menu > Backup and Restore > Restore System. Choose that folder and tap Restore. The controller restarts by itself.
B4
Before motors on: compare every offset with the table above (step A1) and correct any that differ. If the pendant says SMB and
controller data differ, keep the side that matches the table.
B5
Compare base frame, gravity beta and arm load with the back (Control Panel > Configuration > Motion).
B6
If positions were lost, jog every axis to its sync mark by eye (axis 6: the turn where the hoses hang without a twist). Then do step
A4.
B7
Inputs and Outputs: the I/O device on the back must be running.
B8
Manual reduced speed. Jog to 0° and check the marks. Go home. Check the nozzle at a known point in the work object. Run one
job dry, blast off, before production.

--- page 2 of 2 ---
R4 Restore data
Blast room - grit blast   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R4   Page 2 of 2
Frames and loads
X, Y, Z (mm)
Orientation q1, q2, q3, q4
Robot base frame
0, 0, 2850
0, 0, 1, 0
Gravity beta
3.141593 rad (180°), robot hangs upside down
Arm load
r1_load_4 (on axis 4): 3.5 kg, center of gravity X, Y, Z = 50, 0, 60 mm
Tools (tooldata)
Tool
Declared in
TCP X, Y, Z (mm)
Orientation q1, q2, q3, q4
Mass
(kg)
Center of
gravity (mm)
Inertia Ix, Iy, Iz
(kgm²)
tBlastNoz
NB_DATA.sys
0.9, −0.44, 287.1
1, 0, 0, 0
4.6
0, 0, 122
0.03, 0.03, 0.01
tBlastAng
NB_DATA.sys
58.37, 0.2, 246.65
0.866025, 0, 0.5, 0
4.9
11, 0, 118
0.03, 0.03, 0.01
Work objects (wobjdata)
Work object
Declared in
User frame X, Y, Z (mm)
User frame q1, q2, q3, q4
Object frame
Moves with
wRotary
NB_DATA.sys
−688.15, 22.48, 1034.7
0.0011, 0.999998, 0.0012, −0.0009
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
All tools are held by the robot. Load axes q = 1, 0, 0, 0. NB_DATA.sys is in RAPID/TASK1/SYSMOD. tool0 and wobj0 are ABB standard.
I/O devices on DeviceNet, controller address 2, 500 kbit/s
Device
Type
Address
Signals (bit, name)
BOARD10
DSQC 652
10
Out: 0 doBlast, 1 doDustColl, 2 doTblRun
In: 0 diDoorClosed, 1 diPotPress, 2 diTblAtSpd
Group in: 4-7 giProg
Tasks and modules
Task
Type
Loaded from disk at start-up
In the task at back-up
T_ROB1
NORMAL, motion
HOME:/SYS/NB_UTIL.sys
B1001_GEN_OD.mod, B1002_GEN_FLAT.mod,
B1003_GEN_BORE.mod, B1010_SLV.mod, B1014_HSG.mod,
MainModule.mod, BASE.sys, NB_DATA.sys, NB_UTIL.sys,
user.sys
NB_DATA.sys holds the cell tools, work objects and home, and is in task memory only. Do not use Reset RAPID (P-start). It brings
back only the start-up files. If NB_DATA is gone, load it from RAPID/TASK1/SYSMOD in the set.
Part programs: task memory only
In the set: RAPID/TASK1/PROGMOD. All five are loaded together. The code is the number the operator selects (giProg).
Code 1: B1001_GEN_OD rev C
Code 2: B1002_GEN_FLAT rev B
Code 3: B1003_GEN_BORE rev B
Code 4: B1010_SLV rev B
Code 5: B1014_HSG rev A
Other notes for this robot
•  Home (jHome): axes 0, −15, 5, 0, 80, 0°. There is no at-home output on this robot, read the angles on the pendant.
•  BLAST_TEST (old code 6) was left off on purpose. Coupons are done by hand now. The 2026-Q1 set has it.
•  IP address: the system was rebuilt 05/21/26 and the back-up does not hold the address. Confirm on the pendant.
* The back-up does not hold the IP address. It is from the robot register, as is the booth name. Label readings, battery state and dates of work are
from the pull sheet of 06/12/26 and the back-up log. All settings are from set 2026-Q2.
```

## R5\_RestoreData\_2026-Q2.pdf

[Open the file](output/R5_RestoreData_2026-Q2.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
R5 Restore Data Sheet
Roll bay - HVOF on track   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R5   Page 1 of 2   (data on the back)
Robot / booth
R5, Roll bay - HVOF on track
Model
IRB 4400/60 on track
Robot s/n
44-27761
Controller s/n
44-30952
System name
IRB4400_ROLL
RobotWare
5.14.03
Options
709-1 DeviceNet Master/Slave, 608-1 World Zones,
616-1 PC Interface
IP address *
192.168.125.15
Set / date taken
2026-Q2, 06/12/2026
External axis
TRACK (6.2 m floor track)
READ THIS FIRST
•  A restore does not bring back the part programs. They live in hd0a:/PROGRAMS, outside the back-up. Copy them by hand from
EXTRA/PROGRAMS in the set (step B7).
•  SMB battery is OK but due. Do not switch the main power off until the robot and the track carriage are standing on their zero
marks.
•  The robot rides on the track and the two are tied together. TRACK is active at power-up and the robot base frame follows it.
Keep the full 6.2 m clear before any move.
Motor calibration offsets and working range
Axis
Motor
Offset to use (rad)
Label (rad)
Label check
Range from
Range to
Axis 1
rob1_1
0.91852
0.9185
agrees
−165°
165°
Axis 2
rob1_2
2.73064
2.7306
agrees
−70°
95°
Axis 3
rob1_3
4.95311
4.9531
agrees
−60°
65°
Axis 4
rob1_4
1.36479
1.3648
agrees
−200°
200°
Axis 5
rob1_5
5.28043
5.2804
agrees
−120°
120°
Axis 6
rob1_6
3.41726
3.4173
agrees
−400°
400°
TRACK
M7DM1
1.82290
1.8229
agrees
0 mm
6200 mm
Offsets are from MOC.cfg. Label read 06/12/26, label dated 06/2012. Commutation offset is 1.5708 rad on every motor.
Job A. SMB battery change
A1
Open ABB menu > Calibration > ROB_1 > Calib. Parameters > Edit Motor Calibration Offset. Compare with the table above (same
for TRACK). Change nothing. If a value differs, stop and call Robotics Engineering.
A2
Jog axes 1 to 6 to 0° so that the sync marks line up. Axis 6 can stand a full turn out with the marks lined up, so read 0° on the
pendant too. Jog TRACK to its zero mark (0 mm). Home has axis 1 at 90°, so watch for the gun swinging.
A3
Motors off. Main switch off and locked out. Wear an ESD wrist strap. The battery is on the robot side, with the SMB, not in this
cabinet. Change the pack.
A4
Power on. Do not move anything. Calibration > ROB_1 and then TRACK > Rev. Counters > Update Revolution Counters, all axes.
One motor turn is 29.2 mm of track, so the carriage must be right on the mark.
A5
In manual reduced speed, jog away and back to 0° / 0 mm. The marks must line up again. Repeat the check in step A1. Then go
home (see back).
A6
Do not fine calibrate and do not edit an offset for a battery change. Tell Robotics Engineering the date, for the register.
Job B. Full restore (lost controller, dead memory card)
B1
The controller must already run system IRB4400_ROLL on RobotWare 5.14.03 with the options listed above. With a blank card,
that system has to be built first in RobotStudio (System Builder). The key strings are in BACKINFO/keystr.txt. Do not use
RobotWare 6 on this controller.
B2
From the server or off-site drive, unzip RBK_2026-Q2.zip. Copy this folder, whole and under the same name, to a USB stick:
RBK_2026-Q2/R5_20260612/CONTROLLER/IRB4400_ROLL_Backup_20260612
B3
ABB menu > Backup and Restore > Restore System. Choose that folder and tap Restore. The controller restarts by itself.
B4
Before motors on: compare every offset with the table above (step A1) and correct any that differ. If the pendant says SMB and
controller data differ, keep the side that matches the table.
B5
Compare base frame, gravity beta and arm load with the back (Control Panel > Configuration > Motion). Check the TRACK base
frame and transmission too.
B6
If positions were lost, jog every axis to its sync mark by eye (axis 6: the turn where the hoses hang without a twist). Then do step
A4.
B7
Copy the 7 files in RBK_2026-Q2/R5_20260612/EXTRA/PROGRAMS to hd0a:/PROGRAMS (FlexPendant Explorer). Make the
folder if it is not there.
B8
Inputs and Outputs: all 3 I/O devices on the back must be running.
B9
Manual reduced speed. Jog to 0° and check the marks and the track zero mark. Go home and see that doAtHome comes on.
Check the gun at a known point in the work object. Run one job dry, gun off, before production.

--- page 2 of 2 ---
R5 Restore data
Roll bay - HVOF on track   |   Set 2026-Q2   |   Taken 06/12/2026
North Buffalo Thermal Spray, Inc.   |   WI-ENG-014 Rev C, section 6   |   Replace when the next set is issued
R5   Page 2 of 2
Frames and loads
X, Y, Z (mm)
Orientation q1, q2, q3, q4
Robot base frame, moves with TRACK 0, 0, 620
1, 0, 0, 0
TRACK base frame
0, 0, 0
0.707107, 0, 0, 0.707107
Gravity beta
0 rad (0°), robot stands upright
Arm load
r1_load_3 (on axis 3): 14 kg, center of gravity X, Y, Z = 200, 0, 220 mm
TRACK transmission
214.859173 motor rad per m of track (linear), about 29.2 mm per motor turn
Tools (tooldata)
Tool
Declared in
TCP X, Y, Z (mm)
Orientation q1, q2, q3, q4
Mass
(kg)
Center of
gravity (mm)
Inertia Ix, Iy, Iz
(kgm²)
tJetRoll
NB_DATA.sys
212.08, −4.36, 244.9
0.707107, 0, 0.707107, 0
13.5
66, −4, 130
0.26, 0.29, 0.08
tTape
NB_DATA.sys
0, 118.6, 155.2
1, 0, 0, 0
13.5
66, −4, 130
0.26, 0.29, 0.08
Work objects (wobjdata)
Work object
Declared in
User frame X, Y, Z (mm)
User frame q1, q2, q3, q4
Object frame
Moves with
wRoll
NB_DATA.sys
1874.3, −140.62, 1105.84
0.999996, 0.0021, −0.0016, 0.0009
0, 0, 0 / 1, 0, 0, 0
Nothing, fixed
All tools are held by the robot. Load axes q = 1, 0, 0, 0. NB_DATA.sys is in RAPID/TASK1/SYSMOD. tool0 and wobj0 are ABB standard.
I/O devices on DeviceNet1, controller address 2, 500 kbit/s
Device
Type
Address
Signals (bit, name)
BOARD10
DSQC 652
10
Out: 0 doGunOn, 1 doPowder, 2 doRollRun, 4 doAtHome
In: 0 diBoothOK, 1 diFlameOK, 2 diRollAtSpd
BOARD11
DSQC 651
11
Analog out: 0-15 aoRollRpm
Analog in: 16-31 aiPartTemp
ROLLDRV
Roll drive gateway
22
No signals mapped
Tasks and modules
Task
Type
Loaded from disk at start-up
In the task at back-up
T_ROB1
NORMAL, motion
HOME:/SYS/NB_UTIL.sys
MainModule.mod, R1200_PRS.mod, BASE.sys, NB_DATA.sys,
NB_UTIL.sys, user.sys
NB_DATA.sys holds the cell tools, work objects and home, and is in task memory only. Do not use Reset RAPID (P-start). It brings
back only the start-up files. If NB_DATA is gone, load it from RAPID/TASK1/SYSMOD in the set.
Part programs: hd0a:/PROGRAMS on the controller
In the set: EXTRA/PROGRAMS. The operator loads one at a time from hd0a:/PROGRAMS.
R0600_DRY rev B
R0750_CAL rev C
R0820_GOD rev A
R0905_NIP rev C
R1010_COR rev A
R1200_PRS rev A (loaded)
R1340_ANX rev A
Other notes for this robot
•  Home (jHome): axes 90, −20, 10, 0, 65, 0° with TRACK at 600 mm. doAtHome is on within 2° of the axis angles. It does not look at the
track.
•  Do not put R0750_OLD back on the disk. It is an old rev A, deleted 04/02/26. Sets 2026-Q1 and before still have it.
* The back-up does not hold the IP address. It is from the robot register, as is the booth name. Label readings, battery state and dates of work are
from the pull sheet of 06/12/26 and the back-up log. All settings are from set 2026-Q2.
```

## RBK\_2026-Q2.zip

[Open the file](output/RBK_2026-Q2.zip) · ZIP archive, 310 KB

```
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/BACKINFO/backinfo.txt  (662 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/BACKINFO/key.id  (10 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/BACKINFO/keystr.txt  (76 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/BACKINFO/program.id  (16 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/BACKINFO/system.guid  (40 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/BACKINFO/template.guid  (40 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4012_RTR.mod  (2,700 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4055_SEA.mod  (2,209 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4102_BSH.mod  (2,220 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4177_PLG.mod  (3,428 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4210_GAT.mod  (1,838 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4211_SEA.mod  (1,836 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4288_SHF.mod  (2,204 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4306_SLV.mod  (2,452 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4398_SLV.mod  (2,462 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4471_SLV.mod  (2,677 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P4502_WRG.mod  (2,195 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/PARTS/P5120_PLG.mod  (3,670 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/HOME/SYS/NB_UTIL.sys  (885 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/RAPID/TASK1/PROGMOD/MainModule.mod  (197 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/RAPID/TASK1/PROGMOD/P4471_SLV.mod  (2,676 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/RAPID/TASK1/SYSMOD/BASE.sys  (486 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/RAPID/TASK1/SYSMOD/NB_DATA.sys  (772 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/RAPID/TASK1/SYSMOD/NB_UTIL.sys  (885 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/RAPID/TASK1/SYSMOD/user.sys  (440 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/SYSPAR/EIO.cfg  (1,853 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/SYSPAR/MMC.cfg  (179 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/SYSPAR/MOC.cfg  (2,672 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/SYSPAR/PROC.cfg  (23 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/SYSPAR/SIO.cfg  (138 bytes)
RBK_2026-Q2/R1_20260612/CONTROLLER/IRB2600_HVOF_Backup_20260612/SYSPAR/SYS.cfg  (228 bytes)
RBK_2026-Q2/R1_20260612/RESTORE/R1_RestoreData_2026-Q2.pdf  (50,339 bytes)
RBK_2026-Q2/R1_20260612/MANIFEST.csv  (4,266 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/BACKINFO/backinfo.txt  (697 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/BACKINFO/key.id  (10 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/BACKINFO/keystr.txt  (76 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/BACKINFO/program.id  (16 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/BACKINFO/system.guid  (40 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/BACKINFO/template.guid  (40 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3018_FAN.mod  (2,193 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3044_LNR.mod  (2,679 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3108_HSG.mod  (2,381 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3156_GUI.mod  (1,832 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3202_RLR.mod  (2,918 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3260_SEA.mod  (2,243 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3275_IMP.mod  (2,217 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3311_HSG.mod  (2,186 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/PARTS/P3312_HSG.mod  (2,186 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/SYS/MON_MAIN.mod  (274 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/HOME/SYS/NB_UTIL.sys  (885 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK1/PROGMOD/MainModule.mod  (199 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK1/PROGMOD/P3044_LNR.mod  (2,679 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK1/SYSMOD/BASE.sys  (486 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK1/SYSMOD/NB_DATA.sys  (866 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK1/SYSMOD/NB_UTIL.sys  (885 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK1/SYSMOD/user.sys  (440 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK2/PROGMOD/MON_MAIN.mod  (274 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK2/SYSMOD/BASE.sys  (486 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/RAPID/TASK2/SYSMOD/user.sys  (440 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/SYSPAR/EIO.cfg  (2,235 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/SYSPAR/MMC.cfg  (179 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/SYSPAR/MOC.cfg  (1,743 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/SYSPAR/PROC.cfg  (23 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/SYSPAR/SIO.cfg  (138 bytes)
RBK_2026-Q2/R2_20260612/CONTROLLER/IRB4600_PLASMA_Backup_20260612/SYSPAR/SYS.cfg  (346 bytes)
RBK_2026-Q2/R2_20260612/RESTORE/R2_RestoreData_2026-Q2.pdf  (49,830 bytes)
RBK_2026-Q2/R2_20260612/MANIFEST.csv  (4,473 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/BACKINFO/backinfo.txt  (517 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/BACKINFO/key.id  (10 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/BACKINFO/keystr.txt  (76 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/BACKINFO/program.id  (13 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/BACKINFO/system.guid  (40 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/BACKINFO/template.guid  (40 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/HOME/PARTS/A2005_ROL.mod  (4,216 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/HOME/PARTS/A2019_SHF.mod  (2,703 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/HOME/PARTS/A2033_BRG.mod  (2,188 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/HOME/PARTS/A2047_HSG.mod  (2,177 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/HOME/PARTS/A2061_FLG.mod  (1,833 bytes)
RBK_2026-Q2/R3_20260612/CONTROLLER/IRB2400_ARC_Backup_20260612_B/HOME/PARTS/A2070_TNK.mod  (1,836 bytes)

… (the rest is in the original file)
```

## Robot\_Backup\_Register.xlsx

[Open the file](output/Robot_Backup_Register.xlsx) · Excel workbook, 21 KB

**Sheet: Robots**

| Robots on back-up  -  F-014-2, kept by Robotics Engineering |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Robot | Booth | Model | Robot s/n | Controller s/n | System name | RobotWare | IP address | External axis | SMB battery last changed | SMB battery next due | Latest set | Latest folder |
| R1 | Booth 1 - HVOF | IRB 2600-20/1.65 | 2600-501873 | 26-58204 | IRB2600\_HVOF | 6.08.01.00 | 192.168.125.11 | TTBL (turntable) | 2023-07-06 | 2026 shutdown | 2026-Q2 | RBK\_2026-Q2/R1\_20260612 |
| R2 | Booth 2 - Plasma | IRB 4600-40/2.55 | 4600-112946 | 46-60377 | IRB4600\_PLASMA | 6.08.01.00 | 192.168.125.12 | None | 2025-07-02 | 2028 shutdown | 2026-Q2 | RBK\_2026-Q2/R2\_20260612 |
| R3 | Booth 3 - Arc spray | IRB 2400/16 | 24-19035 | 24-31188 | IRB2400\_ARC | 5.15.05 | 192.168.125.13 | None | 2023-07-05 | 2026 shutdown | 2026-Q2 | RBK\_2026-Q2/R3\_20260612 |
| R4 | Blast room - grit blast | IRB 1600-10/1.45 | 1600-504410 | 16-57119 | IRB1600\_BLAST\_613 | 6.13.04.00 | 192.168.125.14 | None | 2024-07-02 | 2027 shutdown | 2026-Q2 | RBK\_2026-Q2/R4\_20260612 |
| R5 | Roll bay - HVOF on track | IRB 4400/60 | 44-27761 | 44-30952 | IRB4400\_ROLL | 5.14.03 | 192.168.125.15 | TRACK (6.2 m floor track) | 2023-07-06 | 2026 shutdown | 2026-Q2 | RBK\_2026-Q2/R5\_20260612 |

**Sheet: Backup Log**

| Back-up log  -  one line per robot per set.  Added / Changed / Removed counted from 2026-Q1 on (WI-ENG-014 rev B). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Set | Robot | Date taken | Taken by | System name | RobotWare | Files | Bytes | Added | Changed | Removed | Checks OK | Filed by | Date filed | Comments |
| 2023-Q1 | R1 | 2023-03-10 | H. Jones | IRB2600\_HVOF | 6.08.01.00 | 24 | 24929 |   |   |   | Y | JE | 2023-03-15 |   |
| 2023-Q1 | R2 | 2023-03-10 | H. Jones | IRB4600\_PLASMA | 6.08.01.00 | 22 | 19174 |   |   |   | Y | JE | 2023-03-15 |   |
| 2023-Q1 | R3 | 2023-03-10 | H. Jones | IRB2400\_ARC | 5.15.05 | 23 | 19536 |   |   |   | Y | JE | 2023-03-15 |   |
| 2023-Q1 | R5 | 2023-03-10 | H. Jones | IRB4400\_ROLL | 5.14.03 | 19 | 11061 |   |   |   | Y | JE | 2023-03-15 | Part programs kept in hd0a:/PROGRAMS, copied by hand into EXTRA. |
| 2023-Q2 | R1 | 2023-06-09 | H. Jones | IRB2600\_HVOF | 6.08.01.00 | 24 | 25665 |   |   |   | Y | JE | 2023-06-13 |   |
| 2023-Q2 | R2 | 2023-06-09 | H. Jones | IRB4600\_PLASMA | 6.08.01.00 | 22 | 19335 |   |   |   | Y | JE | 2023-06-13 |   |
| 2023-Q2 | R3 | 2023-06-09 | H. Jones | IRB2400\_ARC | 5.15.05 | 23 | 19112 |   |   |   | Y | JE | 2023-06-13 |   |
| 2023-Q2 | R5 | 2023-06-09 | H. Jones | IRB4400\_ROLL | 5.14.03 | 20 | 14585 |   |   |   | Y | JE | 2023-06-13 |   |
| 2023-Q3 | R1 | 2023-09-08 | H. Jones | IRB2600\_HVOF | 6.08.01.00 | 25 | 27274 |   |   |   | Y | JE | 2023-09-13 | SMB batteries R1 R3 R5 changed in July shutdown. |
| 2023-Q3 | R2 | 2023-09-08 | H. Jones | IRB4600\_PLASMA | 6.08.01.00 | 22 | 19074 |   |   |   | Y | JE | 2023-09-13 |   |
| 2023-Q3 | R3 | 2023-09-08 | H. Jones | IRB2400\_ARC | 5.15.05 | 23 | 19667 |   |   |   | Y | JE | 2023-09-13 |   |
| 2023-Q3 | R4 | 2023-09-08 | H. Jones | IRB1600\_BLAST | 6.08.01.00 | 21 | 13789 |   |   |   | Y | JE | 2023-09-13 | First back-up after commissioning. |
| 2023-Q3 | R5 | 2023-09-08 | H. Jones | IRB4400\_ROLL | 5.14.03 | 21 | 18677 |   |   |   | Y | JE | 2023-09-13 |   |
| 2023-Q4 | R1 | 2023-12-08 | H. Jones | IRB2600\_HVOF | 6.08.01.00 | 26 | 29393 |   |   |   | Y | JE | 2023-12-12 |   |
| 2023-Q4 | R2 | 2023-12-08 | H. Jones | IRB4600\_PLASMA | 6.08.01.00 | 22 | 19170 |   |   |   | Y | JE | 2023-12-12 |   |
| 2023-Q4 | R3 | 2023-12-08 | H. Jones | IRB2400\_ARC | 5.15.05 | 24 | 21678 |   |   |   | Y | JE | 2023-12-12 |   |
| 2023-Q4 | R4 | 2023-12-08 | H. Jones | IRB1600\_BLAST | 6.08.01.00 | 22 | 15628 |   |   |   | Y | JE | 2023-12-12 |   |
| 2023-Q4 | R5 | 2023-12-08 | H. Jones | IRB4400\_ROLL | 5.14.03 | 22 | 21948 |   |   |   | Y | JE | 2023-12-12 |   |
| 2024-Q1 | R1 | 2024-03-08 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33287 |   |   |   | Y | JE | 2024-03-13 |   |
| 2024-Q1 | R2 | 2024-03-08 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 23 | 21005 |   |   |   | Y | JE | 2024-03-13 |   |
| 2024-Q1 | R3 | 2024-03-08 | J. Rogers | IRB2400\_ARC | 5.15.05 | 23 | 19514 |   |   |   | Y | JE | 2024-03-13 |   |
| 2024-Q1 | R4 | 2024-03-08 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 22 | 15750 |   |   |   | Y | JE | 2024-03-13 |   |
| 2024-Q1 | R5 | 2024-03-08 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 22 | 22160 |   |   |   | Y | JE | 2024-03-13 |   |
| 2024-Q2 | R1 | 2024-06-14 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33066 |   |   |   | Y | JE | 2024-06-18 |   |
| 2024-Q2 | R2 | 2024-06-14 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 28 | 24394 |   |   |   | Y | JE | 2024-06-18 |   |
| 2024-Q2 | R3 | 2024-06-14 | J. Rogers | IRB2400\_ARC | 5.15.05 | 25 | 23478 |   |   |   | Y | JE | 2024-06-18 |   |
| 2024-Q2 | R4 | 2024-06-14 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 22 | 15750 |   |   |   | Y | JE | 2024-06-18 |   |
| 2024-Q2 | R5 | 2024-06-17 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 23 | 24707 |   |   |   | Y | JE | 2024-06-18 | Retaken 06/17 (Mon.), first copy had no SYSPAR folder. |
| 2024-Q3 | R1 | 2024-09-13 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33310 |   |   |   | Y | JE | 2024-09-18 |   |
| 2024-Q3 | R2 | 2024-09-13 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 28 | 24483 |   |   |   | Y | JE | 2024-09-18 |   |
| 2024-Q3 | R3 | 2024-09-13 | J. Rogers | IRB2400\_ARC | 5.15.05 | 25 | 23970 |   |   |   | Y | JE | 2024-09-18 | USB stick not recognized, taken by FTP instead. |
| 2024-Q3 | R4 | 2024-09-13 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 22 | 15750 |   |   |   | Y | JE | 2024-09-18 |   |
| 2024-Q3 | R5 | 2024-09-13 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 23 | 24952 |   |   |   | Y | JE | 2024-09-18 |   |
| 2024-Q4 | R1 | 2024-12-13 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33632 |   |   |   | Y | JE | 2024-12-17 |   |
| 2024-Q4 | R2 | 2024-12-13 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 28 | 25021 |   |   |   | Y | JE | 2024-12-17 |   |
| 2024-Q4 | R3 | 2024-12-13 | J. Rogers | IRB2400\_ARC | 5.15.05 | 25 | 23626 |   |   |   | Y | JE | 2024-12-17 |   |
| 2024-Q4 | R4 | 2024-12-13 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 22 | 15840 |   |   |   | Y | JE | 2024-12-17 |   |
| 2024-Q4 | R5 | 2024-12-13 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 24 | 27619 |   |   |   | Y | JE | 2024-12-17 |   |
| 2025-Q1 | R1 | 2025-03-14 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33332 |   |   |   | Y | LS | 2025-03-19 | First set filed by L. Schmidt. Register re-checked against set. |
| 2025-Q1 | R2 | 2025-03-14 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 28 | 24839 |   |   |   | Y | LS | 2025-03-19 |   |
| 2025-Q1 | R3 | 2025-03-14 | J. Rogers | IRB2400\_ARC | 5.15.05 | 26 | 25613 |   |   |   | Y | LS | 2025-03-19 | A2061 new. |
| 2025-Q1 | R4 | 2025-03-14 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 22 | 15840 |   |   |   | Y | LS | 2025-03-19 |   |
| 2025-Q1 | R5 | 2025-03-14 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 25 | 30040 |   |   |   | Y | LS | 2025-03-19 |   |
| 2025-Q2 | R1 | 2025-06-13 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33401 |   |   |   | Y | LS | 2025-06-17 |   |
| 2025-Q2 | R2 | 2025-06-13 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 29 | 26815 |   |   |   | Y | LS | 2025-06-17 |   |
| 2025-Q2 | R3 | 2025-06-13 | J. Rogers | IRB2400\_ARC | 5.15.05 | 26 | 25662 |   |   |   | Y | LS | 2025-06-17 |   |
| 2025-Q2 | R4 | 2025-06-13 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 23 | 18572 |   |   |   | Y | LS | 2025-06-17 |   |
| 2025-Q2 | R5 | 2025-06-13 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 25 | 29737 |   |   |   | Y | LS | 2025-06-17 |   |
| 2025-Q3 | R1 | 2025-09-12 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 28 | 33452 |   |   |   | Y | LS | 2025-09-17 |   |
| 2025-Q3 | R2 | 2025-09-12 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 29 | 27262 |   |   |   | Y | LS | 2025-09-17 | New SMB battery 07/02/25, rev counters updated. P3044 at rev D. |
| 2025-Q3 | R3 | 2025-09-12 | J. Rogers | IRB2400\_ARC | 5.15.05 | 26 | 25758 |   |   |   | Y | LS | 2025-09-17 |   |
| 2025-Q3 | R4 | 2025-09-12 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 23 | 18572 |   |   |   | Y | LS | 2025-09-17 |   |
| 2025-Q3 | R5 | 2025-09-12 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 25 | 29922 |   |   |   | Y | LS | 2025-09-17 |   |
| 2025-Q4 | R1 | 2025-12-12 | J. Rogers | IRB2600\_HVOF | 6.08.01.00 | 29 | 36174 |   |   |   | Y | LS | 2025-12-16 |   |
| 2025-Q4 | R2 | 2025-12-12 | J. Rogers | IRB4600\_PLASMA | 6.08.01.00 | 30 | 29414 |   |   |   | Y | LS | 2025-12-16 | P3108 rev C, P3275 new. |
| 2025-Q4 | R3 | 2025-12-12 | J. Rogers | IRB2400\_ARC | 5.15.05 | 26 | 25728 |   |   |   | Y | LS | 2025-12-16 |   |
| 2025-Q4 | R4 | 2025-12-12 | J. Rogers | IRB1600\_BLAST | 6.08.01.00 | 24 | 20743 |   |   |   | Y | LS | 2025-12-16 |   |
| 2025-Q4 | R5 | 2025-12-12 | J. Rogers | IRB4400\_ROLL | 5.14.03 | 25 | 29940 |   |   |   | Y | LS | 2025-12-16 |   |

… (10 more rows in the original file)

**Sheet: Module Index**

| Module index  -  one line per module file, by robot and folder.  Loaded-job lines tracked from 2025-Q4. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Robot | Folder | File | Description | Rev | Rev date | First in set | Last changed in set | Status | Removed in set | Remarks |
| R1 | HOME/PARTS | P4012\_RTR.mod | COMPRESSOR ROTOR JOURNAL | B | 2024-03-21 | 2023-Q1 | 2024-Q2 | Active |   |   |
| R1 | HOME/PARTS | P4055\_SEA.mod | SEAL RING OD | A | 2023-08-14 | 2023-Q3 | 2023-Q3 | Active |   |   |
| R1 | HOME/PARTS | P4100\_BSH.mod | BEARING BUSHING | B | 2023-04-18 | 2023-Q1 | 2023-Q2 | Removed | 2024-Q4 | Replaced by P4102 |
| R1 | HOME/PARTS | P4102\_BSH.mod | BEARING BUSHING | C | 2026-04-02 | 2023-Q4 | 2026-Q2 | Active |   |   |
| R1 | HOME/PARTS | P4177\_PLG.mod | PLUNGER 2.25 DIA | C | 2025-06-18 | 2023-Q1 | 2025-Q3 | Active |   |   |
| R1 | HOME/PARTS | P4210\_GAT.mod | GATE VALVE DISC | A | 2024-02-06 | 2024-Q1 | 2024-Q1 | Active |   |   |
| R1 | HOME/PARTS | P4211\_SEA.mod | GATE SEAT RING FACE | A | 2024-02-06 | 2024-Q1 | 2024-Q1 | Active |   |   |
| R1 | HOME/PARTS | P4288\_SHF.mod | FAN SHAFT BEARING FIT | A | 2024-10-22 | 2024-Q4 | 2024-Q4 | Active |   |   |
| R1 | HOME/PARTS | P4306\_SLV.mod | PUMP SHAFT SLEEVE 3.00 | B | 2025-04-09 | 2023-Q1 | 2025-Q2 | Active |   |   |
| R1 | HOME/PARTS | P4398\_SLV.mod | PUMP SHAFT SLEEVE 3.75 | A | 2025-09-17 | 2025-Q4 | 2025-Q4 | Active |   |   |
| R1 | HOME/PARTS | P4471\_SLV.mod | PUMP SHAFT SLEEVE 4.50 | D | 2026-02-11 | 2023-Q1 | 2026-Q1 | Active |   | Old points, 06/10/26 touch-up not saved here |
| R1 | HOME/PARTS | P4502\_WRG.mod | CASE WEAR RING | A | 2026-01-20 | 2026-Q1 | 2026-Q1 | Active |   |   |
| R1 | HOME/PARTS | P5120\_PLG.mod | PLUNGER 3.50 DIA | A | 2026-05-19 | 2026-Q2 | 2026-Q2 | Active |   |   |
| R1 | HOME/SYS | NB\_UTIL.sys | Common routines | - |   | 2023-Q1 | 2024-Q3 | Active |   |   |
| R1 | RAPID/TASK1/PROGMOD | MainModule.mod | Main, calls loaded job | - |   | 2023-Q1 | 2026-Q1 | Active |   |   |
| R1 | RAPID/TASK1/PROGMOD | P4398\_SLV.mod | PUMP SHAFT SLEEVE 3.75 | A | 2025-09-17 | 2025-Q4 | 2025-Q4 | Removed | 2026-Q1 | Was loaded job |
| R1 | RAPID/TASK1/PROGMOD | P4471\_SLV.mod | PUMP SHAFT SLEEVE 4.50 | D | 2026-02-11 | 2026-Q1 | 2026-Q2 | Active |   | Loaded job. pZ1, pOver moved 06/10/26, header not updated |
| R1 | RAPID/TASK1/SYSMOD | BASE.sys | ABB base data | - |   | 2023-Q1 | 2023-Q1 | Active |   |   |
| R1 | RAPID/TASK1/SYSMOD | NB\_DATA.sys | Tools, work objects, home, counters | - |   | 2023-Q1 | 2026-Q2 | Active |   | Counters |
| R1 | RAPID/TASK1/SYSMOD | NB\_UTIL.sys | Common routines | - |   | 2023-Q1 | 2024-Q3 | Active |   |   |
| R1 | RAPID/TASK1/SYSMOD | user.sys | ABB user data | - |   | 2023-Q1 | 2023-Q1 | Active |   |   |
| R2 | HOME/PARTS | P3018\_FAN.mod | FAN HUB PILOT DIA | B | 2024-05-02 | 2023-Q1 | 2024-Q2 | Active |   |   |
| R2 | HOME/PARTS | P3044\_LNR.mod | COMBUSTOR LINER TBC | D | 2025-07-30 | 2023-Q1 | 2025-Q3 | Active |   |   |
| R2 | HOME/PARTS | P3108\_HSG.mod | GEARBOX HOUSING BORE | C | 2025-10-08 | 2024-Q2 | 2025-Q4 | Active |   |   |
| R2 | HOME/PARTS | P3156\_GUI.mod | THREAD GUIDE (96 PER RACK) | A | 2023-12-11 | 2024-Q1 | 2024-Q1 | Active |   |   |
| R2 | HOME/PARTS | P3202\_RLR.mod | DRAW ROLLER | B | 2024-08-27 | 2023-Q1 | 2024-Q3 | Active |   |   |
| R2 | HOME/PARTS | P3260\_SEA.mod | LABYRINTH SEAL LAND | B | 2026-05-12 | 2025-Q2 | 2026-Q2 | Active |   |   |
| R2 | HOME/PARTS | P3275\_IMP.mod | IMPELLER EYE WEAR LAND | A | 2025-11-19 | 2025-Q4 | 2025-Q4 | Active |   |   |
| R2 | HOME/PARTS | P3311\_HSG.mod | TURBO HOUSING BORE LH | A | 2026-04-28 | 2026-Q2 | 2026-Q2 | Active |   |   |
| R2 | HOME/PARTS | P3312\_HSG.mod | TURBO HOUSING BORE RH | A | 2026-04-28 | 2026-Q2 | 2026-Q2 | Active |   |   |
| R2 | HOME/SYS | MON\_MAIN.mod | Background watch, coolant and powder | - |   | 2024-Q2 | 2024-Q2 | Active |   |   |
| R2 | HOME/SYS | NB\_UTIL.sys | Common routines | - |   | 2023-Q1 | 2024-Q3 | Active |   |   |
| R2 | RAPID/TASK1/PROGMOD | MainModule.mod | Main, calls loaded job | - |   | 2023-Q1 | 2025-Q4 | Active |   |   |
| R2 | RAPID/TASK1/PROGMOD | P3044\_LNR.mod | COMBUSTOR LINER TBC | D | 2025-07-30 | 2025-Q4 | 2025-Q4 | Active |   | Loaded job |
| R2 | RAPID/TASK1/SYSMOD | BASE.sys | ABB base data | - |   | 2023-Q1 | 2023-Q1 | Active |   |   |
| R2 | RAPID/TASK1/SYSMOD | NB\_DATA.sys | Tools, work objects, home, counters | - |   | 2023-Q1 | 2026-Q2 | Active |   | Counters. tF4MB TCP re-taught 05/07/26 |
| R2 | RAPID/TASK1/SYSMOD | NB\_UTIL.sys | Common routines | - |   | 2023-Q1 | 2024-Q3 | Active |   |   |
| R2 | RAPID/TASK1/SYSMOD | user.sys | ABB user data | - |   | 2023-Q1 | 2023-Q1 | Active |   |   |
| R2 | RAPID/TASK2/PROGMOD | MON\_MAIN.mod | Background watch, coolant and powder | - |   | 2024-Q2 | 2024-Q2 | Active |   |   |
| R2 | RAPID/TASK2/SYSMOD | BASE.sys | ABB base data | - |   | 2024-Q2 | 2024-Q2 | Active |   |   |
| R2 | RAPID/TASK2/SYSMOD | user.sys | ABB user data | - |   | 2024-Q2 | 2024-Q2 | Active |   |   |
| R3 | HOME/PARTS | A2005\_ROL.mod | CONVEYOR ROLL REBUILD | B | 2024-01-16 | 2023-Q1 | 2024-Q1 | Active |   |   |
| R3 | HOME/PARTS | A2010\_ROL.mod | CONVEYOR ROLL | A | 2022-10-04 | 2023-Q1 | 2023-Q1 | Removed | 2024-Q1 | Replaced by A2005 |
| R3 | HOME/PARTS | A2019\_SHF.mod | PUMP SHAFT BUILD-UP | A | 2023-09-26 | 2023-Q4 | 2023-Q4 | Active |   |   |
| R3 | HOME/PARTS | A2033\_BRG.mod | BABBITT BEARING SHELL | C | 2025-05-14 | 2023-Q1 | 2025-Q2 | Active |   |   |
| R3 | HOME/PARTS | A2047\_HSG.mod | BEARING HOUSING BORE | A | 2024-06-11 | 2024-Q2 | 2024-Q2 | Active |   |   |
| R3 | HOME/PARTS | A2061\_FLG.mod | FLANGE FACE | A | 2025-03-05 | 2025-Q1 | 2025-Q1 | Active |   |   |
| R3 | HOME/PARTS | A2070\_TNK.mod | TANK LID ZINC | B | 2025-12-03 | 2024-Q2 | 2025-Q4 | Active |   |   |
| R3 | HOME/SYS | NB\_UTIL.sys | Common routines | - |   | 2023-Q1 | 2023-Q2 | Active |   |   |
| R3 | RAPID/TASK1/PROGMOD | A2070\_TNK.mod | TANK LID ZINC | B | 2025-12-03 | 2025-Q4 | 2025-Q4 | Active |   | Loaded job |
| R3 | RAPID/TASK1/PROGMOD | MainModule.mod | Main, calls loaded job | - |   | 2023-Q1 | 2025-Q4 | Active |   |   |
| R3 | RAPID/TASK1/SYSMOD | BASE.sys | ABB base data | - |   | 2023-Q1 | 2023-Q1 | Active |   |   |
| R3 | RAPID/TASK1/SYSMOD | NB\_DATA.sys | Tools, work objects, home, counters | - |   | 2023-Q1 | 2024-Q4 | Active |   |   |
| R3 | RAPID/TASK1/SYSMOD | NB\_UTIL.sys | Common routines | - |   | 2023-Q1 | 2023-Q2 | Active |   |   |
| R3 | RAPID/TASK1/SYSMOD | user.sys | ABB user data | - |   | 2023-Q1 | 2023-Q1 | Active |   |   |
| R4 | HOME/SYS | NB\_UTIL.sys | Common routines | - |   | 2023-Q3 | 2023-Q3 | Active |   |   |
| R4 | RAPID/TASK1/PROGMOD | B1001\_GEN\_OD.mod | GENERIC OD BLAST | C | 2024-10-30 | 2023-Q3 | 2024-Q4 | Active |   |   |
| R4 | RAPID/TASK1/PROGMOD | B1002\_GEN\_FLAT.mod | GENERIC FLAT BLAST | B | 2024-02-20 | 2023-Q3 | 2024-Q1 | Active |   |   |

… (25 more rows in the original file)

**Sheet: Motor Cal**

| Motor calibration offsets (rad) from MOC.cfg, by set, plus label as last read |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Robot | Motor | Axis | Label at 2026-Q2 | 2025-Q2 | 2025-Q3 | 2025-Q4 | 2026-Q1 | 2026-Q2 | Remarks |
| R1 | rob1\_1 | Axis 1 | 2.4618 | 2.4618 | 2.4618 | 2.4618 | 2.4618 | 2.4618 |   |
| R1 | rob1\_2 | Axis 2 | 5.1093 | 5.1093 | 5.1093 | 5.1093 | 5.1093 | 5.1093 |   |
| R1 | rob1\_3 | Axis 3 | 0.8335 | 0.8335 | 0.8335 | 0.8335 | 0.8335 | 0.8335 |   |
| R1 | rob1\_4 | Axis 4 | 3.9722 | 3.9722 | 3.9722 | 3.9722 | 3.9722 | 3.9722 |   |
| R1 | rob1\_5 | Axis 5 | 1.2056 | 1.2056 | 1.2056 | 1.2056 | 1.2056 | 1.2056 |   |
| R1 | rob1\_6 | Axis 6 | 4.6887 | 4.6887 | 4.6887 | 4.6887 | 4.6887 | 4.6887 |   |
| R1 | M7DM1 | TTBL | 3.1552 | 3.1552 | 3.1552 | 3.1552 | 3.1552 | 3.1552 |   |
| R2 | rob1\_1 | Axis 1 | 1.0774 | 1.0774 | 1.0774 | 1.0774 | 1.0774 | 1.0774 |   |
| R2 | rob1\_2 | Axis 2 | 3.3662 | 3.3662 | 3.3662 | 3.3662 | 3.3662 | 3.3662 |   |
| R2 | rob1\_3 | Axis 3 | 5.829 | 5.829 | 5.829 | 5.829 | 5.829 | 5.829 |   |
| R2 | rob1\_4 | Axis 4 | 0.2946 | 0.2946 | 0.2946 | 0.2946 | 0.2946 | 0.2946 |   |
| R2 | rob1\_5 | Axis 5 | 2.9159 | 2.9159 | 2.9159 | 2.9159 | 2.9159 | 2.9159 |   |
| R2 | rob1\_6 | Axis 6 | 4.3879 | 4.3879 | 4.3879 | 4.3879 | 4.4013 | 4.4013 | Fine cal 02/19/26, label not yet changed (still old 06/12/26) |
| R3 | rob1\_1 | Axis 1 | 4.214 | 4.214 | 4.214 | 4.214 | 4.214 | 4.214 |   |
| R3 | rob1\_2 | Axis 2 | 0.6518 | 0.6518 | 0.6518 | 0.6518 | 0.6518 | 0.6518 |   |
| R3 | rob1\_3 | Axis 3 | 2.0844 | 2.0844 | 2.0844 | 2.0844 | 2.0844 | 2.0844 |   |
| R3 | rob1\_4 | Axis 4 | 5.4773 | 5.4773 | 5.4773 | 5.4773 | 5.4773 | 5.4773 |   |
| R3 | rob1\_5 | Axis 5 | 3.1835 | 3.6091 | 3.6091 | 3.6091 | 3.6091 | 3.1835 | Motor replaced, fine cal and new label 04/22/26 |
| R3 | rob1\_6 | Axis 6 | 1.9429 | 1.9429 | 1.9429 | 1.9429 | 1.9429 | 1.9429 |   |
| R4 | rob1\_1 | Axis 1 | 5.9327 | 5.9327 | 5.9327 | 5.9327 | 5.9327 | 5.9327 |   |
| R4 | rob1\_2 | Axis 2 | 1.4881 | 1.4881 | 1.4881 | 1.4881 | 1.4881 | 1.4881 |   |
| R4 | rob1\_3 | Axis 3 | 3.0265 | 3.0265 | 3.0265 | 3.0265 | 3.0265 | 3.0265 |   |
| R4 | rob1\_4 | Axis 4 | 2.1794 | 2.1794 | 2.1794 | 2.1794 | 2.1794 | 2.1794 |   |
| R4 | rob1\_5 | Axis 5 | 0.4613 | 0.4613 | 0.4613 | 0.4613 | 0.4613 | 0.4613 |   |
| R4 | rob1\_6 | Axis 6 | 3.756 | 3.756 | 3.756 | 3.756 | 3.756 | 3.756 |   |
| R5 | rob1\_1 | Axis 1 | 0.9185 | 0.9185 | 0.9185 | 0.9185 | 0.9185 | 0.9185 |   |
| R5 | rob1\_2 | Axis 2 | 2.7306 | 2.7306 | 2.7306 | 2.7306 | 2.7306 | 2.7306 |   |
| R5 | rob1\_3 | Axis 3 | 4.9531 | 4.9531 | 4.9531 | 4.9531 | 4.9531 | 4.9531 |   |
| R5 | rob1\_4 | Axis 4 | 1.3648 | 1.3648 | 1.3648 | 1.3648 | 1.3648 | 1.3648 |   |
| R5 | rob1\_5 | Axis 5 | 5.2804 | 5.2804 | 5.2804 | 5.2804 | 5.2804 | 5.2804 |   |
| R5 | rob1\_6 | Axis 6 | 3.4173 | 3.4173 | 3.4173 | 3.4173 | 3.4173 | 3.4173 |   |
| R5 | M7DM1 | TRACK | 1.8229 | 1.8229 | 1.8229 | 1.8229 | 1.8229 | 1.8229 |   |
