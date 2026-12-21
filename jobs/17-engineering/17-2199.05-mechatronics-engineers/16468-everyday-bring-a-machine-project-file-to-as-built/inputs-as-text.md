# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2541\_Commissioning\_Log.docx

[Open the file](inputs/2541_Commissioning_Log.docx) · Word document, 38 KB

#### Job 2541 commissioning log

Tawawa Film & Label, Sidney. SR-3 slitter rewinder.  
On site: D. Perry, P. Richardson. Customer: R. Haddad (maintenance), G. Fox (plant controls).  
Points are written slot/point. RIO means the box on the rewind.

##### Mon 3/16

Panel and RIO box set, conduit by customer already in. 480 in at 4:30, phases good, PM-1 pulls in.

##### Tue 3/17

**FC-01** PE-104 web break would not come in. 24 V at the terminal, nothing at the card. Tried the prox from next door on 1/05, same thing, so the point is dead. Moved PE-104 to 1/12 (TB1-13), wire relabeled 112, tag re-aliased. 1/05 is tagged "do not use". Rest of the card is fine. The spare IB16 is in the crate. Swap it at the first PM shutdown with Pedro, week of 5/4, so we do not lose production time now. PE-104 stays on 1/12 after the swap.

Rest of slot 1 and 2 checked to the device, good except as below.

##### Wed 3/18

**FC-02** Lube float is the existing unit and it is plumbed so the contact opens on low level. Left it, that is the safe way round anyway. Program changed to suit, tag is now Lube_LevelOK. That answers the open item.

**FC-03** Rewind chucks closing on the wrong side. Tubing at VM-1 stations 1 and 2 is crossed: station 1 goes to chuck B, station 2 to chuck A. Tubing is strapped in tight so we left it. Wires stay where they are, RIO 2/00 to station 1 and 2/01 to station 2. Swapped the two tags in the program and the valve labels on the manifold, so station 1 is now SV-211 and station 2 is SV-210. P-101 still reads right, P-102 does not.

##### Thu 3/19

ECN-03 sensor and bracket on, no trouble. Rosa says they run 52 in rolls from one supplier, so I taught UT-101 4 mA = 4.0 in dia and 20 mA = 52.0 in dia, not the 50 on the ECN. Checked with a tape on a 31 in roll, reads 30.9.

ECN-04 starter was swapped in the shop before we shipped. Dial at 6.6 A, matches the nameplate. Blower pulls 5.9.

ECN-05 guard switch and e-stop on and proved through SR-1. They landed opposite to the ECN at the RIO: ES-4 is on 1/11, GS-3 is on 1/12. Wires labeled for where they landed. Program matches.

##### Fri 3/20

**FC-04** Blower dumps into the plant trim cyclone and Rosa does not want it blowing into a dead duct. Took a dry contact from their cyclone starter to 2/11 (TB1-28, wire 211). Their starter, calling it CYC-1. Tag Cyclone_Running, 1 = running. Cable is theirs.

##### Mon 3/23

**FC-05** 24 V sagged to 21.6 with the chucks and knives firing together. PS-1 changed from the 5 A to the 10 A, 1606-XLE240E. CB-6 went from 3 A to 6 A (1489-M1C060) and CB-7 from 5 A to 10 A (1489-M1C100). Wire is 14 AWG both sides, OK. 24.1 V at full load now. New supply is wider, Pedro slid SR-1 and the relays right to fit, so the panel layout needs it.

##### Tue 3/24

**FC-06** Plant addresses from Graciela: 10.24.30.0, mask 255.255.255.0, gateway 10.24.30.1. Kept our last octets on everything except the HMI. Their label printer has .20, so HMI-1 is .25. All nodes talking.

##### Wed 3/25

**FC-07** Hung certified weights on both load cells. TE-101 amp would not span to 150 without clipping on a start, so it is now 10 V = 200 lbf. TE-102 is good at 150 as designed.

##### Thu 3/26

**FC-08** Drives tuned with web at 1,200 fpm. Took motor data off the real nameplates and changed accels, decels and max Hz. Did not write the numbers here, they are in the as-left parameter file.

##### Fri 3/27

**FC-09** Plant standard is a blue light for material handler call. Stack light changed to the 4 color TL50BGYRQ. Blue is on 3/13 (TB2-14, wire 313), tag SL_Blue.

##### Mon 3/30 and Tue 3/31

Customer production on the machine, me standing by. A few small program edits while they ran. Anything I did not write up is in the tag export, the comments are dated.

##### Wed 4/1

**FC-10** PS-108 main air switch stuck open first thing. Regulator gauge is good and PT-103 reads the same, so TB1-10 is jumpered to 24 V to keep running. TEMPORARY. Same switch is on order to Rosa, due 4/22, her people will fit it and pull the jumper.

**FC-11** Rosa decided they do not want the jog footswitch. FS-115 and its cable are out and on their shelf. 2/06 and 2/07 are free, logic removed.

SAT day 1, speed and tension runs. Pass.

##### Thu 4/2

SAT day 2, safety and stop times. Pass. Rosa signed. She is still waiting on AES for the fault current number.

As left:

| Node           | Firmware | File                                                                             | Backed up |
|----------------|----------|----------------------------------------------------------------------------------|-----------|
| CPU-1          | 35.011   | 2541-S-101_v1.6_PLC.ACD                                                          | 4/2       |
| RIO-1          | 5.011    | In PLC file                                                                      | 4/2       |
| HMI-1          | 13.00    | 2541-S-102_v1.4_HMI.mer                                                          | 4/2       |
| DRV-1 to DRV-4 | 7.001    | 2541_DRV1_v1.3.pf5 to 2541_DRV4_v1.3.pf5, zipped as 2541-S-103_v1.3_DrivePF5.zip | 4/2       |

## 2541\_Drive\_Params\_AsLeft\_v1.3.csv

[Open the file](inputs/2541_Drive_Params_AsLeft_v1.3.csv) · CSV table, 7 KB

| Drive | Catalog | Firmware | Param | Name | Value | Units | Default |
|---|---|---|---|---|---|---|---|
| DRV-1 | 25B-D017N104 | 7.001 | P031 | Motor NP Volts | 460 | V | 460 |
| DRV-1 | 25B-D017N104 | 7.001 | P032 | Motor NP Hertz | 60 | Hz | 60 |
| DRV-1 | 25B-D017N104 | 7.001 | P033 | Motor OL Current | 12.4 | A | 17.0 |
| DRV-1 | 25B-D017N104 | 7.001 | P034 | Motor NP FLA | 12.4 | A | 17.0 |
| DRV-1 | 25B-D017N104 | 7.001 | P035 | Motor NP Poles | 4 |   | 4 |
| DRV-1 | 25B-D017N104 | 7.001 | P036 | Motor NP RPM | 1760 | rpm | 1750 |
| DRV-1 | 25B-D017N104 | 7.001 | P037 | Motor NP Power | 7.5 | kW | 7.5 |
| DRV-1 | 25B-D017N104 | 7.001 | P039 | Torque Perf Mode | 3 Vector |   | 1 SVC |
| DRV-1 | 25B-D017N104 | 7.001 | P041 | Accel Time 1 | 15.00 | s | 10.00 |
| DRV-1 | 25B-D017N104 | 7.001 | P042 | Decel Time 1 | 12.00 | s | 10.00 |
| DRV-1 | 25B-D017N104 | 7.001 | P043 | Minimum Freq | 0.00 | Hz | 0.00 |
| DRV-1 | 25B-D017N104 | 7.001 | P044 | Maximum Freq | 60.00 | Hz | 60.00 |
| DRV-1 | 25B-D017N104 | 7.001 | P045 | Stop Mode | 0 Ramp, CF |   | 0 Ramp, CF |
| DRV-1 | 25B-D017N104 | 7.001 | P046 | Start Source 1 | 5 EtherNet/IP |   | 1 Keypad |
| DRV-1 | 25B-D017N104 | 7.001 | P047 | Speed Reference1 | 15 EtherNet/IP |   | 1 Drive Pot |
| DRV-1 | 25B-D017N104 | 7.001 | C128 | EN Addr Sel | 1 Parameters |   | 2 BOOTP |
| DRV-1 | 25B-D017N104 | 7.001 | C129 | EN IP Addr Cfg 1 | 10 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C130 | EN IP Addr Cfg 2 | 24 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C131 | EN IP Addr Cfg 3 | 30 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C132 | EN IP Addr Cfg 4 | 31 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C133 | EN Subnet Cfg 1 | 255 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C134 | EN Subnet Cfg 2 | 255 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C135 | EN Subnet Cfg 3 | 255 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C136 | EN Subnet Cfg 4 | 0 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C137 | EN Gateway Cfg 1 | 10 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C138 | EN Gateway Cfg 2 | 24 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C139 | EN Gateway Cfg 3 | 30 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | C140 | EN Gateway Cfg 4 | 1 |   | 0 |
| DRV-1 | 25B-D017N104 | 7.001 | A535 | Motor Fdbk Type | 4 Quadrature |   | 0 None |
| DRV-1 | 25B-D017N104 | 7.001 | A536 | Encoder PPR | 1024 |   | 1024 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P031 | Motor NP Volts | 460 | V | 460 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P032 | Motor NP Hertz | 60 | Hz | 60 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P033 | Motor OL Current | 4.1 | A | 6.0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P034 | Motor NP FLA | 4.1 | A | 6.0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P035 | Motor NP Poles | 4 |   | 4 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P036 | Motor NP RPM | 1755 | rpm | 1750 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P037 | Motor NP Power | 2.2 | kW | 2.2 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P039 | Torque Perf Mode | 1 SVC |   | 1 SVC |
| DRV-2 | 25B-D6P0N104 | 7.001 | P041 | Accel Time 1 | 8.00 | s | 10.00 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P042 | Decel Time 1 | 6.00 | s | 10.00 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P043 | Minimum Freq | 0.00 | Hz | 0.00 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P044 | Maximum Freq | 75.00 | Hz | 60.00 |
| DRV-2 | 25B-D6P0N104 | 7.001 | P045 | Stop Mode | 0 Ramp, CF |   | 0 Ramp, CF |
| DRV-2 | 25B-D6P0N104 | 7.001 | P046 | Start Source 1 | 5 EtherNet/IP |   | 1 Keypad |
| DRV-2 | 25B-D6P0N104 | 7.001 | P047 | Speed Reference1 | 15 EtherNet/IP |   | 1 Drive Pot |
| DRV-2 | 25B-D6P0N104 | 7.001 | C128 | EN Addr Sel | 1 Parameters |   | 2 BOOTP |
| DRV-2 | 25B-D6P0N104 | 7.001 | C129 | EN IP Addr Cfg 1 | 10 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C130 | EN IP Addr Cfg 2 | 24 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C131 | EN IP Addr Cfg 3 | 30 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C132 | EN IP Addr Cfg 4 | 32 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C133 | EN Subnet Cfg 1 | 255 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C134 | EN Subnet Cfg 2 | 255 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C135 | EN Subnet Cfg 3 | 255 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C136 | EN Subnet Cfg 4 | 0 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C137 | EN Gateway Cfg 1 | 10 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C138 | EN Gateway Cfg 2 | 24 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C139 | EN Gateway Cfg 3 | 30 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | C140 | EN Gateway Cfg 4 | 1 |   | 0 |
| DRV-2 | 25B-D6P0N104 | 7.001 | A535 | Motor Fdbk Type | 0 None |   | 0 None |

… (61 more rows in the original file)

## 2541\_ECN\_03\_to\_06.pdf

[Open the file](inputs/2541_ECN_03_to_06.pdf) · PDF, 7 KB

```
--- page 1 of 4 ---
Stillwater Converting Equipment
Engineering Change Notice ECN-2541-03
Job
2541, SR-3 slitter rewinder
Date
2/18/2026
Raised by
H. Simpson
Status
RELEASED
Title
Unwind roll diameter sensor UT-101
Approved
S. Wood 2/19/2026
Reason
Sensor sits 45 in from the shaft center. At a 4 in core the target is 43 in away, past the 1 m range of the T30UXUA.
Analog run also passes the drive cables, so current output is preferred to voltage.
Change
Replace UT-101 with the 200 mm to 2 m, 4-20 mA version. Terminals and cable unchanged (TB3-5/6). Set LOCAL-4
channel 02 to 4-20 mA. Scale 4-20 mA = 4.0 to 50.0 in dia. UT-201 and UT-202 stay as they are.
Material
Action
Tag
Qty
Part
Remove
UT-101
1
Banner T30UXUA
Add
UT-101
1
Banner T30UXIB, ultrasonic sensor, 4-20 mA out, 200 mm to 2 m. Spare: 1
Documents affected (besides the project master)
E-112, M-103

--- page 2 of 4 ---
Stillwater Converting Equipment
Engineering Change Notice ECN-2541-04
Job
2541, SR-3 slitter rewinder
Date
3/3/2026
Raised by
H. Simpson
Status
RELEASED
Title
Trim blower motor M5 is 5 HP, not 3 HP
Approved
S. Wood 3/3/2026
Reason
Customer supplied blower arrived at their dock with a 5 HP, 460 V motor, nameplate 6.6 A. Quoted as 3 HP. Closes
OI-03.
Change
Change MS-5 from 4.0-6.3 A to 6.3-10 A frame size C, same width. Set dial to 6.6 A. KM-5 is rated 5 HP at 460 V and
stays. 14 AWG motor leads stay. 60 A main has room.
Material
Action
Tag
Qty
Part
Remove
MS-5
1
A-B 140MT-C3E-B63
Add
MS-5
1
A-B 140MT-C3E-C10, motor protection breaker, 6.3-10 A. Spare: 0
Documents affected (besides the project master)
E-101, E-104

--- page 3 of 4 ---
Stillwater Converting Equipment
Engineering Change Notice ECN-2541-05
Job
2541, SR-3 slitter rewinder
Date
3/11/2026
Raised by
H. Simpson
Status
RELEASED
Title
Guard switch and e-stop on rewind drive side
Approved
S. Wood 3/12/2026
Reason
FAT walk with R. Haddad. Rewind drive side door opens onto the turret and had no switch or e-stop within reach.
Change
Add GS-3 in series with GS-1 and GS-2 on SR-1 input 2. Add ES-4 in series with ES-1 to ES-3 on SR-1 input 1. Status to
RIO-1 slot 1: GS-3 on point 11, ES-4 on point 12. Mounts by H. Simpson.
Material
Action
Tag
Qty
Part
Add
GS-3
1
A-B 440N-Z21SS2A. Spare: no change
Add
ES-4
1
A-B 800FP-MT44 operator
Add
ES-4
2
A-B 800F-X01 contact block, 1 NC
Add
ES-4
1
A-B 800F-X10 contact block, 1 NO
Add
ES-4
1
A-B 800F-1YP3 enclosure
Documents affected (besides the project master)
E-106, E-114, E-118, M-102, D-103

--- page 4 of 4 ---
Stillwater Converting Equipment
Engineering Change Notice ECN-2541-06
Job
2541, SR-3 slitter rewinder
Date
3/12/2026
Raised by
P. Richardson
Status
VOID
Title
Double solenoid valve for slitter knives
Voided by
S. Wood 3/16/2026
Reason
Knives drop out on any 24 V blip and nick the anvil.
Change
Replace SV-203 with a double solenoid valve and add an output for knife retract.
Material
Action
Tag
Qty
Part
Remove
SV-203
1
SMC SY5120-5LZ
Add
SV-203
1
SMC SY5220-5LZ, double solenoid
Documents affected (besides the project master)
E-111, P-101, P-102
Void note
Void 3/16/2026, SW. Knives must retract on loss of power, the single solenoid with spring return stays. Nothing bought or
fitted.
```

## 2541\_PLC\_Tags\_v1.6.CSV

[Open the file](inputs/2541_PLC_Tags_v1.6.CSV) · CSV table, 12 KB

| remark | CSV-Import-Export |   |   |   |   |   |
|---|---|---|---|---|---|---|
| remark | Date = Thu Apr 02 16:41:07 2026 |   |   |   |   |   |
| remark | Version = RSLogix 5000 v35.00 |   |   |   |   |   |
| remark | Owner = D. Perry |   |   |   |   |   |
| remark | Company = Stillwater Converting Equipment |   |   |   |   |   |
| remark | Controller = SR3\_2541, file 2541-S-101\_v1.6\_PLC.ACD |   |   |   |   |   |
| 0.3 |   |   |   |   |   |   |
| TYPE | SCOPE | NAME | DESCRIPTION | DATATYPE | SPECIFIER | ATTRIBUTES |
| ALIAS |   | Air\_Press | Main air pressure transmitter, 4-20 mA = 0-150 psi |   | Local:4:I.Ch05.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | AirMain\_OK | Main air pressure switch, 70 psi falling. DP 4/1 JUMPERED, switch on order |   | Local:1:I.Pt09.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Alm\_Reset | Alarm reset from HMI | BOOL |   | (RADIX := Decimal, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | Alm\_Word | Alarm bits to HMI | DINT\[4\] |   | (RADIX := Decimal, Constant := false, ExternalAccess := Read/Write) |
| ALIAS |   | Blower\_Run | Trim blower starter coil |   | Local:3:O.Pt01.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | Blower\_RunFb | Trim blower starter aux |   | Local:1:I.Pt11.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Core\_OD\_A | Rewind A core OD, in | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | Core\_OD\_B | Rewind B core OD, in | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | Cyclone\_Dly | Blower start delay after cyclone running | TIMER |   | (ExternalAccess := Read/Write) |
| ALIAS |   | Cyclone\_Running | Plant trim cyclone running, dry contact. DP 3/20 |   | Local:2:I.Pt11.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | Cyclone\_RunReq | Plant trim cyclone run request via relay. CR-304, was spare relay. DP 3/31 |   | Local:3:O.Pt12.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | ES1\_OK | E-stop, operator console |   | Local:1:I.Pt01.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | ES2\_OK | E-stop, unwind stand |   | Local:1:I.Pt02.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | ES3\_OK | E-stop, rewind operator side |   | RIO1:1:I.Pt08.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | ES4\_OK | E-stop, rewind drive side |   | RIO1:1:I.Pt11.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Footage\_Act | Footage this set, ft | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | Footage\_SP | Footage setpoint, ft | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| ALIAS |   | GS1\_Closed | Guard door, slitter section |   | Local:1:I.Pt03.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | GS2\_Closed | Guard door, unwind nip |   | Local:1:I.Pt04.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | GS3\_Closed | Guard door, rewind drive side |   | RIO1:1:I.Pt12.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | HMI\_Heartbeat | HMI watchdog | DINT |   | (RADIX := Decimal, Constant := false, ExternalAccess := Read/Write) |
| ALIAS |   | Horn | Start warning horn |   | Local:3:O.Pt09.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Jog\_Speed\_SP | Jog speed, fpm | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| ALIAS |   | Knife\_Engage | Slitter knife engage valve, spring return |   | Local:3:O.Pt03.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | Knife\_Engaged | Slitter knives engaged |   | Local:2:I.Pt08.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | Knife\_Retracted | Slitter knives retracted |   | Local:2:I.Pt09.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | Line\_Count | Line footage encoder, draw roll |   | Local:6:I.Counter00.Count | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Line\_Speed\_Act | Line speed, fpm | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | Line\_Speed\_SP | Line speed setpoint, fpm | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | Lube\_Interval | Lube cycle interval | TIMER |   | (ExternalAccess := Read/Write) |
| ALIAS |   | Lube\_LevelOK | Lube reservoir float switch, 1 = level OK. DP 3/18 |   | Local:1:I.Pt10.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | LubePump\_Run | Lube pump 120 VAC via relay |   | Local:3:O.Pt02.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Machine\_State | 0 stop, 1 thread, 2 jog, 3 run, 4 fault | DINT |   | (RADIX := Decimal, Constant := false, ExternalAccess := Read/Write) |
| ALIAS |   | PB\_JogA | Rewind A jog pushbutton |   | RIO1:1:I.Pt06.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PB\_JogB | Rewind B jog pushbutton |   | RIO1:1:I.Pt07.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PB\_JogFwd | Jog forward pushbutton |   | Local:2:I.Pt03.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PB\_Reset | Fault reset pushbutton |   | Local:2:I.Pt02.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PB\_Start | Start pushbutton |   | Local:2:I.Pt00.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PB\_Stop | Stop pushbutton |   | Local:2:I.Pt01.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PhaseMon\_OK | 480 V phase monitor |   | Local:1:I.Pt15.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PL\_JogA | Rewind A jog lamp |   | RIO1:2:O.Pt06.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PL\_JogB | Rewind B jog lamp |   | RIO1:2:O.Pt07.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PL\_Reset | Reset pushbutton lamp |   | Local:3:O.Pt15.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PL\_Start | Start pushbutton lamp |   | Local:3:O.Pt14.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | PS1\_DC\_OK | 24 VDC supply DC OK relay |   | Local:2:I.Pt12.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | Recipe\_Active | Active recipe | DINT |   | (RADIX := Decimal, Constant := false, ExternalAccess := Read/Write) |
| TAG |   | RW\_Taper\_Pct | Rewind taper tension, percent | REAL |   | (RADIX := Float, Constant := false, ExternalAccess := Read/Write) |
| ALIAS |   | RW\_Tension | Rewind web tension, load cell amp, 0-10 V = 0-150 lbf |   | Local:4:I.Ch01.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| TAG |   | RW\_Tension\_PID | Rewind tension loop | PID |   | (ExternalAccess := Read/Write) |
| ALIAS |   | RWA\_ChuckClose | Rewind A chuck close valve. DP 3/18 swapped with B |   | RIO1:2:O.Pt01.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | RWA\_ChuckClosed | Rewind A chuck closed |   | RIO1:1:I.Pt00.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |
| ALIAS |   | RWA\_CorePres | Rewind A core present |   | RIO1:1:I.Pt04.Data | (RADIX := Decimal, ExternalAccess := Read/Write) |

… (40 more rows in the original file)

## 2541\_Project\_Master\_RevB.xlsx

[Open the file](inputs/2541_Project_Master_RevB.xlsx) · Excel workbook, 31 KB

**Sheet: Cover**

| Job 2541  Project Master |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stillwater Converting Equipment, Dayton, OH |   |   |   |   |   |   |
| Customer | Tawawa Film &amp; Label, Sidney, OH |   |   |   |   |   |
| Machine | SR-3 slitter rewinder, 62 in web, 1998. Controls, drives and guarding retrofit |   |   |   |   |   |
| Customer PO | TFL-40718 |   |   |   |   |   |
| Controls | D. Perry |   |   |   |   |   |
| Mechanical | H. Simpson |   |   |   |   |   |
| Panel shop | P. Richardson |   |   |   |   |   |
| Project file | S. Lockhart |   |   |   |   |   |
| Document | 2541-D-105 |   |   |   |   |   |
| Current rev | B |   |   |   |   |   |
| Revision history |   |   |   |   |   |   |
| Rev | Date | Description | By | Approved |   |   |
| A | 2025-12-05 | Issued for design review | SL | SW |   |   |
| B | 2026-01-30 | Issued for construction. Includes ECN-2541-01 and -02 | SL | SW |   |   |
| I/O summary |   |   |   |   |   |   |
| Rack-Slot | Module |   | Points | Used | Spare | OOS |
| LOCAL-1 | 5069-IB16 |   | 16 | 13 | 3 | 0 |
| LOCAL-2 | 5069-IB16 |   | 16 | 12 | 4 | 0 |
| LOCAL-3 | 5069-OB16 |   | 16 | 14 | 2 | 0 |
| LOCAL-4 | 5069-IF8 |   | 8 | 6 | 2 | 0 |
| LOCAL-5 | 5069-OF4 |   | 4 | 3 | 1 | 0 |
| LOCAL-6 | 5069-HSC2xOB4 |   | 6 | 1 | 5 | 0 |
| RIO1-1 | 5069-IB16 |   | 16 | 11 | 5 | 0 |
| RIO1-2 | 5069-OB16 |   | 16 | 8 | 8 | 0 |
| Total |   |   | 98 | 68 | 30 | 0 |

**Sheet: Doc Register**

| 2541 Document register |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Status codes per DC-02 |   |   |   |   |   |   |   |
| Doc no. | Title | Rev | Rev date | File | Status | Pending changes | Owner |
| 2541-E-100 | Cover, sheet index and legend | B | 2026-01-28 | 2541-E-100\_RevB.dwg | IFC |   | KD |
| 2541-E-101 | 480 V power distribution, one-line | B | 2026-01-28 | 2541-E-101\_RevB.dwg | IFC |   | KD |
| 2541-E-102 | Drives DRV-1 and DRV-2 | A | 2025-12-05 | 2541-E-102\_RevA.dwg | IFC |   | KD |
| 2541-E-103 | Drives DRV-3 and DRV-4 | A | 2025-12-05 | 2541-E-103\_RevA.dwg | IFC |   | KD |
| 2541-E-104 | Trim blower starter and lube pump | A | 2025-12-05 | 2541-E-104\_RevA.dwg | IFC |   | KD |
| 2541-E-105 | 120 VAC control and 24 VDC distribution | A | 2025-12-05 | 2541-E-105\_RevA.dwg | IFC |   | KD |
| 2541-E-106 | Safety circuit, E-stops and guards | A | 2025-12-05 | 2541-E-106\_RevA.dwg | IFC |   | KD |
| 2541-E-107 | EtherNet/IP network | B | 2026-01-28 | 2541-E-107\_RevB.dwg | IFC |   | KD |
| 2541-E-108 | PLC rack and power | A | 2025-12-05 | 2541-E-108\_RevA.dwg | IFC |   | KD |
| 2541-E-109 | PLC slot 1, discrete inputs | B | 2026-01-28 | 2541-E-109\_RevB.dwg | IFC |   | KD |
| 2541-E-110 | PLC slot 2, discrete inputs | A | 2025-12-05 | 2541-E-110\_RevA.dwg | IFC |   | KD |
| 2541-E-111 | PLC slot 3, discrete outputs | A | 2025-12-05 | 2541-E-111\_RevA.dwg | IFC |   | KD |
| 2541-E-112 | PLC slot 4, analog inputs | A | 2025-12-05 | 2541-E-112\_RevA.dwg | IFC |   | KD |
| 2541-E-113 | PLC slots 5-6, analog outputs and counter | A | 2025-12-05 | 2541-E-113\_RevA.dwg | IFC |   | KD |
| 2541-E-114 | RIO-1 slot 1, discrete inputs | A | 2025-12-05 | 2541-E-114\_RevA.dwg | IFC |   | KD |
| 2541-E-115 | RIO-1 slot 2, discrete outputs | A | 2025-12-05 | 2541-E-115\_RevA.dwg | IFC |   | KD |
| 2541-E-116 | Main panel MCP-1 layout | B | 2026-01-28 | 2541-E-116\_RevB.dwg | IFC |   | KD |
| 2541-E-117 | RIO-1 enclosure layout | A | 2025-12-05 | 2541-E-117\_RevA.dwg | IFC |   | KD |
| 2541-E-118 | Terminal strips and cable schedule | B | 2026-01-28 | 2541-E-118\_RevB.dwg | IFC |   | KD |
| 2541-P-101 | Pneumatic schematic | B | 2026-01-28 | 2541-P-101\_RevB.dwg | IFC |   | KD |
| 2541-P-102 | Valve manifold VM-1 and tubing layout | B | 2026-01-28 | 2541-P-102\_RevB.dwg | IFC |   | KD |
| 2541-M-101 | General arrangement | B | 2026-01-28 | 2541-M-101\_RevB.slddrw | IFC |   | HS |
| 2541-M-102 | Guarding layout | B | 2026-01-28 | 2541-M-102\_RevB.slddrw | IFC |   | HS |
| 2541-M-103 | Unwind roll sensor bracket | B | 2026-01-28 | 2541-M-103\_RevB.slddrw | IFC |   | HS |
| 2541-M-104 | Draw roll encoder mount | A | 2025-12-05 | 2541-M-104\_RevA.slddrw | IFC |   | HS |
| 2541-M-105 | Operator console layout | B | 2026-01-28 | 2541-M-105\_RevB.slddrw | IFC |   | HS |
| 2541-S-101 | PLC program | v1.2 | 2026-01-27 | 2541-S-101\_v1.2\_PLC.ACD | IFC |   | DP |
| 2541-S-102 | HMI application | v1.1 | 2026-01-27 | 2541-S-102\_v1.1\_HMI.mer | IFC |   | DP |
| 2541-S-103 | Drive parameter files, DRV-1 to DRV-4 | v1.0 | 2026-01-26 | 2541-S-103\_v1.0\_DrivePF5.zip | IFC |   | DP |
| 2541-S-104 | Sequence of operation | B | 2026-01-28 | 2541-S-104\_RevB\_Sequence.docx | IFC |   | DP |
| 2541-D-101 | Factory acceptance test report | - |   |   | PLN |   | SL |
| 2541-D-102 | Site acceptance test report | - |   |   | PLN |   | SL |
| 2541-D-103 | Risk assessment | B | 2026-01-28 | 2541-D-103\_RevB\_RiskAssessment.docx | IFC |   | SL |
| 2541-D-104 | Operation and maintenance manual | - |   |   | PLN |   | SL |
| 2541-D-105 | Project master workbook | B | 2026-01-30 | 2541\_Project\_Master\_RevB.xlsx | IFC |   | SL |

**Sheet: IO List**

| 2541 I/O list |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wire number = slot and point, R prefix for RIO-1. Shaded rows changed at this rev |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rack-Slot | Module | Pt | Logix address | Wire no. | Terminal | PLC tag | Device | Description | Signal | State / scaling | Sheet | Rev | Note |
| LOCAL-1 | 5069-IB16 | 00 | Local:1:I.Pt00.Data | 100 | TB1-1 | SafetyRelay\_OK | SR-1 | Safety relay reset and healthy | DI 24VDC | 1 = safety circuit made | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 01 | Local:1:I.Pt01.Data | 101 | TB1-2 | ES1\_OK | ES-1 | E-stop, operator console | DI 24VDC | 1 = not pressed | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 02 | Local:1:I.Pt02.Data | 102 | TB1-3 | ES2\_OK | ES-2 | E-stop, unwind stand | DI 24VDC | 1 = not pressed | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 03 | Local:1:I.Pt03.Data | 103 | TB1-4 | GS1\_Closed | GS-1 | Guard door, slitter section | DI 24VDC | 1 = closed | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 04 | Local:1:I.Pt04.Data | 104 | TB1-5 | GS2\_Closed | GS-2 | Guard door, unwind nip | DI 24VDC | 1 = closed | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 05 | Local:1:I.Pt05.Data | 105 | TB1-6 | WebBreak\_Clr | PE-104 | Web break photoeye, unwind exit | DI 24VDC | 1 = web present | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 06 | Local:1:I.Pt06.Data | 106 | TB1-7 | WebGuide\_Rdy | WG-101 | Web guide controller ready | DI 24VDC | 1 = ready | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 07 | Local:1:I.Pt07.Data | 107 | TB1-8 | UW\_ChuckClamped | PX-106 | Unwind chuck expanded | DI 24VDC | 1 = clamped | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 08 | Local:1:I.Pt08.Data | 108 | TB1-9 | UW\_BrakeAir\_OK | PS-107 | Unwind brake air pressure switch | DI 24VDC | 1 = pressure OK | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 09 | Local:1:I.Pt09.Data | 109 | TB1-10 | AirMain\_OK | PS-108 | Main air pressure switch, 70 psi falling | DI 24VDC | 1 = pressure OK | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 10 | Local:1:I.Pt10.Data | 110 | TB1-11 | Lube\_LowLvl | LS-110 | Lube reservoir float switch | DI 24VDC | NO: 1 = low level | E-109 | A | Contact form to be confirmed on site, see OI-05 |
| LOCAL-1 | 5069-IB16 | 11 | Local:1:I.Pt11.Data | 111 | TB1-12 | Blower\_RunFb | KM-5 | Trim blower starter aux | DI 24VDC | 1 = running | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 12 | Local:1:I.Pt12.Data | 112 | TB1-13 | SPARE |   |   | DI 24VDC |   | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 13 | Local:1:I.Pt13.Data | 113 | TB1-14 | SPARE |   |   | DI 24VDC |   | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 14 | Local:1:I.Pt14.Data | 114 | TB1-15 | SPARE |   |   | DI 24VDC |   | E-109 | A |   |
| LOCAL-1 | 5069-IB16 | 15 | Local:1:I.Pt15.Data | 115 | TB1-16 | PhaseMon\_OK | PM-1 | 480 V phase monitor | DI 24VDC | 1 = phases OK | E-109 | B | ECN-2541-01 |
| LOCAL-2 | 5069-IB16 | 00 | Local:2:I.Pt00.Data | 200 | TB1-17 | PB\_Start | PB-201 | Start pushbutton | DI 24VDC | NO: 1 = pressed | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 01 | Local:2:I.Pt01.Data | 201 | TB1-18 | PB\_Stop | PB-202 | Stop pushbutton | DI 24VDC | NC: 0 = pressed | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 02 | Local:2:I.Pt02.Data | 202 | TB1-19 | PB\_Reset | PB-203 | Fault reset pushbutton | DI 24VDC | NO: 1 = pressed | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 03 | Local:2:I.Pt03.Data | 203 | TB1-20 | PB\_JogFwd | PB-204 | Jog forward pushbutton | DI 24VDC | NO: 1 = pressed | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 04 | Local:2:I.Pt04.Data | 204 | TB1-21 | SS\_Thread | SS-205 | Selector, thread speed | DI 24VDC | 1 = thread | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 05 | Local:2:I.Pt05.Data | 205 | TB1-22 | SS\_Overwind | SS-206 | Selector, rewind over/under | DI 24VDC | 1 = overwind | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 06 | Local:2:I.Pt06.Data | 206 | TB1-23 | FS\_Jog | FS-115 | Jog footswitch, run contact | DI 24VDC | NO: 1 = pressed | E-110 | A | Customer to confirm if kept, see OI-06 |
| LOCAL-2 | 5069-IB16 | 07 | Local:2:I.Pt07.Data | 207 | TB1-24 | FS\_JogCheck | FS-115 | Jog footswitch, check contact | DI 24VDC | NC: 0 = pressed | E-110 | A | Customer to confirm if kept, see OI-06 |
| LOCAL-2 | 5069-IB16 | 08 | Local:2:I.Pt08.Data | 208 | TB1-25 | Knife\_Engaged | PX-206 | Slitter knives engaged | DI 24VDC | 1 = engaged | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 09 | Local:2:I.Pt09.Data | 209 | TB1-26 | Knife\_Retracted | PX-207 | Slitter knives retracted | DI 24VDC | 1 = retracted | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 10 | Local:2:I.Pt10.Data | 210 | TB1-27 | Trim\_Jam\_Clr | PE-208 | Trim chute jam photoeye | DI 24VDC | 1 = clear | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 11 | Local:2:I.Pt11.Data | 211 | TB1-28 | SPARE |   |   | DI 24VDC |   | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 12 | Local:2:I.Pt12.Data | 212 | TB1-29 | PS1\_DC\_OK | PS-1 | 24 VDC supply DC OK relay | DI 24VDC | 1 = OK | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 13 | Local:2:I.Pt13.Data | 213 | TB1-30 | SPARE |   |   | DI 24VDC |   | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 14 | Local:2:I.Pt14.Data | 214 | TB1-31 | SPARE |   |   | DI 24VDC |   | E-110 | A |   |
| LOCAL-2 | 5069-IB16 | 15 | Local:2:I.Pt15.Data | 215 | TB1-32 | SPARE |   |   | DI 24VDC |   | E-110 | A |   |
| LOCAL-3 | 5069-OB16 | 00 | Local:3:O.Pt00.Data | 300 | TB2-1 | SafetyReset\_Cmd | SR-1 | Safety relay reset pulse | DO 24VDC | 1 = reset, 250 ms pulse | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 01 | Local:3:O.Pt01.Data | 301 | TB2-2 | Blower\_Run | KM-5 | Trim blower starter coil | DO 24VDC | 1 = run | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 02 | Local:3:O.Pt02.Data | 302 | TB2-3 | LubePump\_Run | CR-301 | Lube pump 120 VAC via relay | DO 24VDC | 1 = run | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 03 | Local:3:O.Pt03.Data | 303 | TB2-4 | Knife\_Engage | SV-203 | Slitter knife engage valve, spring return | DO 24VDC | 1 = engage | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 04 | Local:3:O.Pt04.Data | 304 | TB2-5 | UW\_ChuckExpand | SV-204 | Unwind chuck expand valve | DO 24VDC | 1 = expand | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 05 | Local:3:O.Pt05.Data | 305 | TB2-6 | UW\_BrakePark | SV-205 | Unwind parking brake valve | DO 24VDC | 1 = release | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 06 | Local:3:O.Pt06.Data | 306 | TB2-7 | SL\_Red | SL-1 | Stack light, red | DO 24VDC | 1 = on | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 07 | Local:3:O.Pt07.Data | 307 | TB2-8 | SL\_Amber | SL-1 | Stack light, amber | DO 24VDC | 1 = on | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 08 | Local:3:O.Pt08.Data | 308 | TB2-9 | SL\_Green | SL-1 | Stack light, green | DO 24VDC | 1 = on | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 09 | Local:3:O.Pt09.Data | 309 | TB2-10 | Horn | AH-1 | Start warning horn | DO 24VDC | 1 = on | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 10 | Local:3:O.Pt10.Data | 310 | TB2-11 | WebGuide\_Auto | CR-302 | Web guide auto enable via relay | DO 24VDC | 1 = auto | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 11 | Local:3:O.Pt11.Data | 311 | TB2-12 | StaticBar\_On | CR-303 | Static bar supply enable via relay | DO 24VDC | 1 = on | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 12 | Local:3:O.Pt12.Data | 312 | TB2-13 | SPARE |   |   | DO 24VDC |   | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 13 | Local:3:O.Pt13.Data | 313 | TB2-14 | SPARE |   |   | DO 24VDC |   | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 14 | Local:3:O.Pt14.Data | 314 | TB2-15 | PL\_Start | PB-201 | Start pushbutton lamp | DO 24VDC | 1 = lit | E-111 | A |   |
| LOCAL-3 | 5069-OB16 | 15 | Local:3:O.Pt15.Data | 315 | TB2-16 | PL\_Reset | PB-203 | Reset pushbutton lamp | DO 24VDC | 1 = lit | E-111 | A |   |
| LOCAL-4 | 5069-IF8 | 00 | Local:4:I.Ch00.Data | 400 | TB3-1/2 | UW\_Tension | TE-101 | Unwind web tension, load cell amp | AI 0-10 V | 0-10 V = 0-150 lbf | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 01 | Local:4:I.Ch01.Data | 401 | TB3-3/4 | RW\_Tension | TE-102 | Rewind web tension, load cell amp | AI 0-10 V | 0-10 V = 0-150 lbf | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 02 | Local:4:I.Ch02.Data | 402 | TB3-5/6 | UW\_Diameter | UT-101 | Unwind roll diameter, ultrasonic | AI 0-10 V | 0-10 V = 4.0-40.0 in dia | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 03 | Local:4:I.Ch03.Data | 403 | TB3-7/8 | RWA\_Diameter | UT-201 | Rewind A roll diameter, ultrasonic | AI 0-10 V | 0-10 V = 3.5-24.0 in dia | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 04 | Local:4:I.Ch04.Data | 404 | TB3-9/10 | RWB\_Diameter | UT-202 | Rewind B roll diameter, ultrasonic | AI 0-10 V | 0-10 V = 3.5-24.0 in dia | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 05 | Local:4:I.Ch05.Data | 405 | TB3-11/12 | Air\_Press | PT-103 | Main air pressure transmitter | AI 4-20 mA | 4-20 mA = 0-150 psi | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 06 | Local:4:I.Ch06.Data | 406 | TB3-13/14 | SPARE |   |   | AI |   | E-112 | A |   |
| LOCAL-4 | 5069-IF8 | 07 | Local:4:I.Ch07.Data | 407 | TB3-15/16 | SPARE |   |   | AI |   | E-112 | A |   |
| LOCAL-5 | 5069-OF4 | 00 | Local:5:O.Ch00.Data | 500 | TB3-17/18 | UW\_Brake\_SP | EP-101 | Unwind brake E/P regulator | AO 0-10 V | 0-10 V = 0-72 psi | E-113 | A |   |

… (41 more rows in the original file)

**Sheet: BOM**

| 2541 Electrical and controls BOM |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded rows changed at this rev. Customer supplied equipment is not listed |   |   |   |   |   |   |   |   |   |   |   |
| Item | Device tag(s) | Qty | Mfr | Part number | Description | Location | Sheet(s) | Spare qty | Status | Rev | Note |
| 1 | CPU-1 | 1 | Allen-Bradley | 5069-L320ERM | CompactLogix 5380 controller, 2 MB | MCP-1 | E-108, E-116 | 0 | ACTIVE | A |   |
| 2 | CPU-1 slots 1-2, RIO-1 slot 1 | 3 | Allen-Bradley | 5069-IB16 | 16-pt 24 VDC sink input module | MCP-1, RIO-1 | E-109, E-110, E-114 | 1 | ACTIVE | A |   |
| 3 | CPU-1 slot 3, RIO-1 slot 2 | 2 | Allen-Bradley | 5069-OB16 | 16-pt 24 VDC source output module | MCP-1, RIO-1 | E-111, E-115 | 1 | ACTIVE | A |   |
| 4 | CPU-1 slot 4 | 1 | Allen-Bradley | 5069-IF8 | 8-ch analog input module, V/mA | MCP-1 | E-112 | 0 | ACTIVE | A |   |
| 5 | CPU-1 slot 5 | 1 | Allen-Bradley | 5069-OF4 | 4-ch analog output module, V/mA | MCP-1 | E-113 | 0 | ACTIVE | A |   |
| 6 | CPU-1 slot 6 | 1 | Allen-Bradley | 5069-HSC2xOB4 | 2-ch high speed counter, 4 outputs | MCP-1 | E-113 | 0 | ACTIVE | A |   |
| 7 | RIO-1 | 1 | Allen-Bradley | 5069-AENTR | EtherNet/IP adapter, Compact 5000 | RIO-1 | E-114, E-117 | 0 | ACTIVE | A |   |
| 8 | CPU-1, RIO-1 | 8 | Allen-Bradley | 5069-RTB18-SPRING | 18-pin spring terminal block | MCP-1, RIO-1 | E-108, E-117 | 1 | ACTIVE | A |   |
| 9 | HMI-1 | 0 | Allen-Bradley | 2711P-T7C22D9P | PanelView Plus 7 Performance, 7 in | Console | E-107 | 0 | DELETED | B | ECN-2541-02. Was qty 1. Replaced by item 52 |
| 10 | SW-1 | 1 | Allen-Bradley | 1783-US8T | Stratix 2000 unmanaged switch, 8 port | MCP-1 | E-107, E-116 | 0 | ACTIVE | A |   |
| 11 | DRV-1 | 1 | Allen-Bradley | 25B-D017N104 | PowerFlex 525, 480 V, 17 A, 10 HP | MCP-1 | E-102, E-116 | 0 | ACTIVE | A |   |
| 12 | DRV-2 | 1 | Allen-Bradley | 25B-D6P0N104 | PowerFlex 525, 480 V, 6 A, 3 HP | MCP-1 | E-102, E-116 | 0 | ACTIVE | A |   |
| 13 | DRV-3, DRV-4 | 2 | Allen-Bradley | 25B-D010N104 | PowerFlex 525, 480 V, 10.5 A, 5 HP | MCP-1 | E-103, E-116 | 1 | ACTIVE | A |   |
| 14 | DRV-1, DRV-3, DRV-4 | 3 | Allen-Bradley | 25-ENC-1 | PowerFlex 525 encoder input card | MCP-1 | E-102, E-103 | 0 | ACTIVE | A |   |
| 15 | DS-1 | 1 | Allen-Bradley | 194R-J60-1753 | Fused disconnect, 60 A, class J, with operator | MCP-1 | E-101, E-116 | 0 | ACTIVE | A |   |
| 16 | FU-1 | 3 | Bussmann | LPJ-30SP | Fuse, class J, 30 A (DRV-1) | MCP-1 | E-101 | 3 | ACTIVE | A |   |
| 17 | FU-2 | 3 | Bussmann | LPJ-10SP | Fuse, class J, 10 A (DRV-2) | MCP-1 | E-101 | 3 | ACTIVE | A |   |
| 18 | FU-3, FU-4 | 6 | Bussmann | LPJ-20SP | Fuse, class J, 20 A (DRV-3, DRV-4) | MCP-1 | E-101 | 3 | ACTIVE | A |   |
| 19 | MS-5 | 1 | Allen-Bradley | 140MT-C3E-B63 | Motor protection breaker, 4.0-6.3 A (trim blower M5) | MCP-1 | E-101, E-104, E-116 | 0 | ACTIVE | A |   |
| 20 | KM-5 | 1 | Allen-Bradley | 100-C09EJ10 | Contactor, 9 A, 24 VDC coil, 1 NO aux | MCP-1 | E-104, E-116 | 0 | ACTIVE | A |   |
| 21 | KM-S1, KM-S2 | 2 | Allen-Bradley | 100S-C43EJ14BC | Safety contactor, 43 A, 24 VDC coil | MCP-1 | E-101, E-106, E-116 | 0 | ACTIVE | A |   |
| 22 | SR-1 | 1 | Allen-Bradley | 440R-D22R2 | Guardmaster DI safety relay, 2 dual-ch inputs | MCP-1 | E-106, E-116 | 0 | ACTIVE | A |   |
| 23 | T-1 | 1 | Acme | TB81213 | Control transformer, 500 VA, 480/120 V | MCP-1 | E-101, E-105, E-116 | 0 | ACTIVE | A |   |
| 24 | PS-1 | 1 | Allen-Bradley | 1606-XLE120E | Power supply, 24 VDC, 5 A | MCP-1 | E-105, E-116 | 0 | ACTIVE | A |   |
| 25 | CB-6 | 1 | Allen-Bradley | 1489-M1C030 | Circuit breaker, 1 P, 3 A (PS-1 120 VAC feed) | MCP-1 | E-105 | 0 | ACTIVE | A |   |
| 26 | CB-7 | 1 | Allen-Bradley | 1489-M1C050 | Circuit breaker, 1 P, 5 A (PS-1 24 VDC main) | MCP-1 | E-105 | 0 | ACTIVE | A |   |
| 27 | CB-8 to CB-11 | 4 | Allen-Bradley | 1489-M1C020 | Circuit breaker, 1 P, 2 A (24 VDC branches) | MCP-1 | E-105 | 0 | ACTIVE | A |   |
| 28 | CR-301 to CR-304 | 4 | Allen-Bradley | 700-HLT1Z24 | Terminal block relay, SPDT, 24 VDC | MCP-1 | E-111, E-116 | 1 | ACTIVE | A |   |
| 29 | ES-1, ES-2, ES-3 | 3 | Allen-Bradley | 800FP-MT44 | E-stop operator, 40 mm, twist release | Console, unwind, rewind | E-106 | 0 | ACTIVE | A |   |
| 30 | ES-1, ES-2, ES-3 | 6 | Allen-Bradley | 800F-X01 | Contact block, 1 NC (safety channels, 2 per station) | Console, unwind, rewind | E-106 | 0 | ACTIVE | A |   |
| 31 | ES-1, ES-2, ES-3 | 3 | Allen-Bradley | 800F-X10 | Contact block, 1 NO (status to PLC, 1 per station) | Console, unwind, rewind | E-106, E-109, E-114 | 0 | ACTIVE | A |   |
| 32 | ES-2, ES-3 | 2 | Allen-Bradley | 800F-1YP3 | Enclosure, 1 hole, yellow, plastic | Unwind, rewind | E-106 | 0 | ACTIVE | A |   |
| 33 | GS-1, GS-2 | 2 | Allen-Bradley | 440N-Z21SS2A | SensaGuard non-contact switch, 10 m cable | Field | E-106, E-109 | 1 | ACTIVE | A |   |
| 34 | PE-104, PE-208 | 2 | Banner | QS18VP6LPQ8 | Photoeye, polarized retro, PNP, M12 | Field | E-109, E-110 | 1 | ACTIVE | A |   |
| 35 | PE-214, PE-215 | 2 | Banner | QS18VP6DQ8 | Photoeye, diffuse, PNP, M12 | Rewind | E-114 | 1 | ACTIVE | A |   |
| 36 | PX-106, PX-206, PX-207, PX-210 to PX-213, PX-218, PX-219 | 9 | Turck | BI5-M18-AP6X-H1141 | Prox, M18, 5 mm, PNP NO, M12 | Field | E-109, E-110, E-114 | 2 | ACTIVE | A |   |
| 37 | UT-101, UT-201, UT-202 | 3 | Banner | T30UXUA | Ultrasonic sensor, 0-10 V out, 100 mm to 1 m | Unwind, rewind | E-112 | 1 | ACTIVE | A |   |
| 38 | TE-101, TE-102 | 2 | Dover Flexo | TR-2500 | Tension transducer pair with 0-10 V amplifier | Unwind, rewind | E-112 | 0 | ACTIVE | A |   |
| 39 | PT-103 | 1 | Ashcroft | G2-150 | Pressure transmitter, 4-20 mA, 0-150 psi | Air prep | E-112 | 0 | ACTIVE | A |   |
| 40 | PS-107, PS-108 | 2 | SMC | IS10-N01 | Pressure switch, reed, 1/8 NPT | Air prep | E-109 | 0 | ACTIVE | A |   |
| 41 | LS-110 | 1 | Madison | M8000 | Float switch, reversible NO/NC, 1/8 NPT | Lube unit | E-109 | 0 | ACTIVE | A |   |
| 42 | ENC-101 | 1 | EPC | 725N-1024-HV | Incremental encoder, 1024 PPR, quadrature | Draw roll | E-113 | 0 | ACTIVE | A |   |
| 43 | EP-101, EP-201, EP-202 | 3 | SMC | ITV2030-31N2L4 | E/P regulator, 0-10 V in, 0-72 psi | Unwind, rewind | E-113 | 1 | ACTIVE | A |   |
| 44 | SV-203 to SV-205, SV-210 to SV-213, SV-218, SV-219 | 9 | SMC | SY5120-5LZ | Solenoid valve, 5/2 single, spring return, 24 VDC | VM-1 | E-111, E-115 | 1 | ACTIVE | A |   |
| 45 | SL-1 | 1 | Banner | TL50GYRQ | Stack light, 3 color, green/yellow/red | Console | E-111 | 0 | ACTIVE | A |   |
| 46 | AH-1 | 1 | Edwards | 104-G1 | Panel horn, 24 VDC | Console | E-111 | 0 | ACTIVE | A |   |
| 47 | PB-201, PB-203, PB-204, PB-216, PB-217 | 5 | Allen-Bradley | 800FP-LF3PN3G | Illuminated pushbutton, momentary, 24 VDC LED | Console, rewind | E-110, E-111, E-114, E-115 | 1 | ACTIVE | A |   |
| 48 | PB-202 | 1 | Allen-Bradley | 800FP-E402 | Stop pushbutton, extended, red, 1 NC | Console | E-110 | 0 | ACTIVE | A |   |
| 49 | SS-205, SS-206 | 2 | Allen-Bradley | 800FP-SM22 | Selector switch, 2 position, maintained | Console | E-110 | 0 | ACTIVE | A |   |
| 50 | FS-115 | 1 | Linemaster | 511-B2G | Footswitch, full shield, SPDT | Rewind | E-110 | 0 | ACTIVE | A |   |
| 51 | PM-1 | 1 | Macromatic | PMP480 | Phase monitor relay, 480 V, 8-pin | MCP-1 | E-101, E-116 | 0 | ACTIVE | B | ECN-2541-01. New item |
| 52 | HMI-1 | 1 | Allen-Bradley | 2711P-T10C22D9P | PanelView Plus 7 Performance, 10.4 in | Console | E-107 | 0 | ACTIVE | B | ECN-2541-02. New item, replaces item 9 |

**Sheet: Network**

| 2541 EtherNet/IP nodes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Design addresses. Plant addresses to come from customer, OI-04 |   |   |   |   |   |   |   |   |   |
| Node | Catalog no. | IP address | Subnet mask | Gateway | Firmware | Program / config file | Location | Rev | Note |
| CPU-1 | 5069-L320ERM | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 | 34.011 | 2541-S-101\_v1.2\_PLC.ACD | MCP-1 | A | Port A1. Port A2 not used |
| RIO-1 | 5069-AENTR | 192.168.1.11 | 255.255.255.0 | 192.168.1.1 | 4.011 | In PLC file | RIO-1 | A |   |
| HMI-1 | 2711P-T10C22D9P | 192.168.1.20 | 255.255.255.0 | 192.168.1.1 | 12.00 | 2541-S-102\_v1.1\_HMI.mer | Console | B | ECN-2541-02 |
| DRV-1 | 25B-D017N104 | 192.168.1.31 | 255.255.255.0 | 192.168.1.1 | 7.001 | 2541\_DRV1\_v1.0.pf5 | MCP-1 | A |   |
| DRV-2 | 25B-D6P0N104 | 192.168.1.32 | 255.255.255.0 | 192.168.1.1 | 7.001 | 2541\_DRV2\_v1.0.pf5 | MCP-1 | A |   |
| DRV-3 | 25B-D010N104 | 192.168.1.33 | 255.255.255.0 | 192.168.1.1 | 7.001 | 2541\_DRV3\_v1.0.pf5 | MCP-1 | A |   |
| DRV-4 | 25B-D010N104 | 192.168.1.34 | 255.255.255.0 | 192.168.1.1 | 7.001 | 2541\_DRV4\_v1.0.pf5 | MCP-1 | A |   |
| SW-1 | 1783-US8T | none |   |   |   |   | MCP-1 | A | Unmanaged |

**Sheet: Drives**

| 2541 Drive settings, PowerFlex 525 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Parameters as set. Design values until commissioned |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive | Motor | Application | HP | P034 Motor NP FLA (A) | P033 Motor OL current (A) | P036 Motor NP RPM | P039 Torque perf mode | P041 Accel time 1 (s) | P042 Decel time 1 (s) | P043 Min freq (Hz) | P044 Max freq (Hz) | A535 Motor fdbk type | A536 Encoder PPR | Rev | Note |
| DRV-1 | M1 | Draw roll | 10 | 12.5 | 12.5 | 1760 | 3 Vector | 10 | 10 | 0 | 60 | 4 Quadrature | 1024 | A | Design values |
| DRV-2 | M2 | Slitter shaft | 3 | 4.2 | 4.2 | 1750 | 1 SVC | 5 | 5 | 0 | 60 | 0 None |   | A | Design values |
| DRV-3 | M3 | Rewind A | 5 | 6.6 | 6.6 | 1750 | 3 Vector | 10 | 10 | 0 | 60 | 4 Quadrature | 1024 | A | Design values |
| DRV-4 | M4 | Rewind B | 5 | 6.6 | 6.6 | 1750 | 3 Vector | 10 | 10 | 0 | 60 | 4 Quadrature | 1024 | A | Design values |

**Sheet: Change Log**

| 2541 Change log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Change no. | Date | Description | Reason | I/O points affected | BOM items affected | Documents affected | Status | Entered in |
| ECN-2541-01 | 2026-01-06 | Added 480 V phase monitor PM-1, status to PLC | Customer has lost phases twice in two years | LOCAL-1/15 | 51 | E-101, E-109, E-116, E-118 | INC | B |
| ECN-2541-02 | 2026-01-07 | HMI-1 changed from 7 in to 10.4 in | Customer request, OI-02 | None | 9, 52 | E-107, M-105, S-102 | INC | B |

**Sheet: Open Items**

| 2541 Open items |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No. | Opened | Item | Owner | Due | Status | Closed | Resolution |
| OI-01 | 2025-12-08 | Customer to send 480 V available fault current at the machine bus for the arc flash label | R. Haddad | 2026-05-15 | OPEN |   | Asked again 1/22. Label ships blank until we have it |
| OI-02 | 2025-12-10 | HMI size, 7 in or 10 in | S. Wood | 2026-01-09 | CLOSED | 2026-01-07 | 10 in, ECN-2541-02 |
| OI-03 | 2026-01-12 | Trim blower is customer supplied. Confirm motor HP and FLA from nameplate | H. Simpson | 2026-02-27 | OPEN |   |   |
| OI-04 | 2026-01-12 | Customer to assign plant IP addresses. Design addresses used until then | G. Fox | 2026-03-20 | OPEN |   |   |
| OI-05 | 2026-01-20 | Confirm lube float LS-110 contact form on site (existing lube unit) | D. Perry | 2026-03-20 | OPEN |   |   |
| OI-06 | 2026-01-20 | Customer to decide whether jog footswitch FS-115 is kept | R. Haddad | 2026-04-01 | OPEN |   |   |
| OI-07 | 2026-01-28 | Re-torque power terminals in MCP-1 after 30 days of production | P. Richardson | 2026-05-08 | OPEN |   |   |

## 2541\_Vault\_Checkin\_Log.csv

[Open the file](inputs/2541_Vault_Checkin_Log.csv) · CSV table, 4 KB

| Date | Doc no. | Rev | File | By | Remark |
|---|---|---|---|---|---|
| 12/5/2025 | 2541-E-102 | A | 2541-E-102\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-103 | A | 2541-E-103\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-104 | A | 2541-E-104\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-105 | A | 2541-E-105\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-106 | A | 2541-E-106\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-108 | A | 2541-E-108\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-110 | A | 2541-E-110\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-111 | A | 2541-E-111\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-112 | A | 2541-E-112\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-113 | A | 2541-E-113\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-114 | A | 2541-E-114\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-115 | A | 2541-E-115\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-E-117 | A | 2541-E-117\_RevA.dwg | KD | Issued for construction |
| 12/5/2025 | 2541-M-104 | A | 2541-M-104\_RevA.slddrw | HS | Issued for construction |
| 1/26/2026 | 2541-S-103 | v1.0 | 2541-S-103\_v1.0\_DrivePF5.zip | DP | Bench version |
| 1/27/2026 | 2541-S-101 | v1.2 | 2541-S-101\_v1.2\_PLC.ACD | DP | Bench version |
| 1/27/2026 | 2541-S-102 | v1.1 | 2541-S-102\_v1.1\_HMI.mer | DP | Bench version |
| 1/28/2026 | 2541-E-100 | B | 2541-E-100\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-E-101 | B | 2541-E-101\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-E-107 | B | 2541-E-107\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-E-109 | B | 2541-E-109\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-E-116 | B | 2541-E-116\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-E-118 | B | 2541-E-118\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-P-101 | B | 2541-P-101\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-P-102 | B | 2541-P-102\_RevB.dwg | KD | Issued for construction |
| 1/28/2026 | 2541-M-101 | B | 2541-M-101\_RevB.slddrw | HS | Issued for construction |
| 1/28/2026 | 2541-M-102 | B | 2541-M-102\_RevB.slddrw | HS | Issued for construction |
| 1/28/2026 | 2541-M-103 | B | 2541-M-103\_RevB.slddrw | HS | Issued for construction |
| 1/28/2026 | 2541-M-105 | B | 2541-M-105\_RevB.slddrw | HS | Issued for construction |
| 1/28/2026 | 2541-S-104 | B | 2541-S-104\_RevB\_Sequence.docx | DP | Issued for construction |
| 1/28/2026 | 2541-D-103 | B | 2541-D-103\_RevB\_RiskAssessment.docx | SL | Issued for construction |
| 1/30/2026 | 2541-D-105 | B | 2541\_Project\_Master\_RevB.xlsx | SL | Issued with Rev B set |
| 3/5/2026 | 2541-S-101 | v1.4 | 2541-S-101\_v1.4\_PLC.ACD | DP | FAT version |
| 3/5/2026 | 2541-S-102 | v1.2 | 2541-S-102\_v1.2\_HMI.mer | DP | FAT version |
| 3/9/2026 | 2541-D-101 | - | 2541-D-101\_FAT\_Signed.pdf | SL | Signed by customer 3/6 |
| 3/9/2026 | 2541-E-113 | B | 2541-E-113\_RevB.dwg | KD | FAT punch 3: encoder shield ground shown at one end only |
| 3/10/2026 | 2541-E-116 | C | 2541-E-116\_RevC.dwg | KD | FAT punch 5: nameplate text |
| 3/12/2026 | 2541-M-103 | C | 2541-M-103\_RevC.slddrw | HS | ECN-2541-03, longer bracket |
| 3/13/2026 | 2541-M-102 | C | 2541-M-102\_RevC.slddrw | HS | ECN-2541-05, GS-3 and ES-4 mounts added |
| 3/19/2026 | 2541-D-103 | C | 2541-D-103\_RevC\_RiskAssessment.docx | SL | ECN-2541-05, rewind drive side access |
| 3/31/2026 | 2541-P-102 | C | 2541-P-102\_RevC.dwg | KD | FC-03, stations 1 and 2 swapped to match tubing |
| 4/2/2026 | 2541-S-101 | v1.6 | 2541-S-101\_v1.6\_PLC.ACD | DP | As left after SAT |
| 4/2/2026 | 2541-S-102 | v1.4 | 2541-S-102\_v1.4\_HMI.mer | DP | As left after SAT |
| 4/2/2026 | 2541-S-103 | v1.3 | 2541-S-103\_v1.3\_DrivePF5.zip | DP | As left after SAT, all four drives |
| 4/7/2026 | 2541-S-104 | C | 2541-S-104\_RevC\_Sequence.docx | DP | FC-04, FC-09, FC-11 and trim cyclone run request |
| 4/8/2026 | 2541-D-102 | - | 2541-D-102\_SAT\_Signed.pdf | SL | Signed by R. Haddad 4/2 |
| 4/9/2026 | 2541-M-101 | B | 2541-M-101\_RevB.slddrw | KD | Walkdown check against machine, no change |
| 4/9/2026 | 2541-M-104 | A | 2541-M-104\_RevA.slddrw | KD | Walkdown check against machine, no change |
| 4/9/2026 | 2541-M-105 | B | 2541-M-105\_RevB.slddrw | KD | Walkdown check against machine, no change |
| 4/9/2026 | 2541-P-101 | B | 2541-P-101\_RevB.dwg | KD | Walkdown check against machine, no change |
| 4/10/2026 | 2541-D-104 | 0 | 2541-D-104\_Rev0\_OM\_Manual.pdf | SL | First issue, as installed |

## DC-02\_Project\_Master\_and\_Register.pdf

[Open the file](inputs/DC-02_Project_Master_and_Register.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Stillwater Converting Equipment
DC-02 Project master workbook and register
Rev 4, 9/15/2025. Owner S. Wood
1. Revisions
Design revisions are letters. The as-built issue is Rev 0, then 1, 2 and so on. Software keeps its own version number.
Signed records carry no revision, shown as a dash.
Keep the last rev. Save the new one under its own name, Job_Project_Master_RevX.xlsx, add a line to the revision
history and leave the older lines alone.
2. Which source wins
The master describes the machine as it stands. PLC program and drive files as left come first, then the commissioning
log, then ECNs, then the last master.
3. I/O list
One row for every physical point, in address order, used or not. Address, wire number, terminal and sheet belong to the
point. Tag, device, description and scaling belong to the device and move with it.
A freed point goes back to SPARE, with a note of what was there. A failed point is OOS in the tag column.
Set Rev to the new rev on any row that changed, put the change number in Note, and shade it. Shading from the last rev
comes off.
4. BOM
Item numbers are never reused or moved. A different part number is a new item at the end. If the old part is no longer
used anywhere, its line stays at qty 0, spare 0, status DELETED. If some are still used, drop the quantity and tag.
More of the same part is a quantity change on the existing line.
Customer supplied equipment is not listed. Rev, Note and shading as for the I/O list.
5. Network and drives
Show what is in the machine. Analog scaling and drive settings are kept in the master only. They are not on the drawings.
6. Change log
One line for every ECN and every field change (FC), ECNs first, in number order. A change found on the machine or in
the program with no number gets the next FC number.
Status is INC (incorporated), TEMP (temporary, still in place) or VOID. Void ECNs are logged so the numbering has no
gaps.
List every document a change touches, including ones already revised for it.
7. Document register
Rev, date and file are the latest in the vault. A check-in with no rev change (walkdown check) does not change the rev
date.
Code
Meaning
IFC
Issued for construction. Not used after site acceptance
RL
Redlines outstanding. A change affects it and the vault copy does not show it yet. Stays at its present rev,
with the change numbers in Pending changes
AB
As built. Vault copy matches the machine. Pending changes is blank. Applies to drawings, software and other
documents alike
REC
Signed record
PLN
Planned, not filed yet
Panel layouts (E-116, E-117) show device tags and outlines, not part numbers. They change only if something is added,
removed, moved or changes size.

--- page 2 of 2 ---
E-118 changes if a conductor lands on a different terminal, or a field cable is added or removed. A spare point put to use
counts.
E-100 carries the sheet index. It is reissued whenever another E sheet is, so if any E sheet is RL, so is E-100. Put "Sheet
index" in Pending changes.
Temporary changes are not drawn.
8. Open items
Close items the job has answered, with the date and the ECN or FC number. Closed items stay on the list. Every
temporary change and every OOS point needs an open item with an owner and a date.
```
