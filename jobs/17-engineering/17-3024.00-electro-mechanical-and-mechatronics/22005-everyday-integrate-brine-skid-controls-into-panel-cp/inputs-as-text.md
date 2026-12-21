# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BMS-20\_Control\_Narrative\_RevB.docx

[Open the file](inputs/BMS-20_Control_Narrative_RevB.docx) · Word document, 39 KB

#### BMS-20 Brine Make-up Skid: Control Narrative

Issued for panel review. Prepared by L. Patterson. Read with device list BMS-20-DL Rev B and drawings E-301 and E-302 Rev B.

##### 1. What the skid does

BMS-20 makes one 500 gal batch of giardiniera brine in tank T-20 and pumps it to the filler bowl on Line 2. Water, saturated salt brine and 200-grain vinegar go in one at a time through a common fill header and flowmeter FIT-21. Mixer M-21 blends the batch, conductivity and temperature are checked, and pump P-21 sends it to the filler when the bowl calls. Today the same batch is made by hand with a hose and a hydrometer.

The skid is controlled from PLC-2 in panel CP-2. It has no controller of its own.

##### 2. Equipment data

| Item           | Data                                                                                                                                |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Tank T-20      | 54 in inside diameter, flat bottom, 66 in straight side, vented. LIT-20 diaphragm is level with the tank floor.                     |
| Finished brine | Specific gravity 1.05 at 70 degF                                                                                                    |
| Mixer M-21     | 2 HP, 460 V, 3 ph, 1750 rpm, 3.0 A. Full-voltage contactor, 120 VAC coil. Mounted in skid box JB-20.                                |
| Pump P-21      | Sanitary centrifugal. Motor 5 HP, 460 V, 3 ph, 60 Hz, 1750 rpm, 4 pole, 6.6 A, SF 1.15, TEFC.                                       |
| Drive for P-21 | PowerFlex 525, 25B-D010N104, 480 V, 5 HP, 10.5 A. Mounted in JB-20.                                                                 |
| Transfer line  | 72 gpm at 60 Hz on water test, 19 Feb 2026. Friction loss only, the bowl is level with T-20, so take flow as proportional to speed. |

##### 3. Batch

| Step      | Adds                                         | Amount, gal | Header flow, gpm |
|-----------|----------------------------------------------|-------------|------------------|
| 1 WATER   | City water, XV-21                            | 330         | 45               |
| 2 BRINE   | Saturated brine, XV-22 with request BR-20    | 110         | 45               |
| 3 VINEGAR | 200-grain vinegar, XV-23 with pump air SV-25 | 60          | 20               |
| Total     |                                              | 500         |                  |

Each addition is batched on FQ-21 pulses and must land within 1 percent of its amount. The mixer is requested from 150 gal in step 1 and stays requested until the batch is pumped out to 150 gal.

After step 3 the mixer runs 10 minutes. The batch is then released if conductivity is 92 to 108 mS/cm and temperature is 50 to 80 degF, both steady for 60 s, with neither loop in fault. The check is made once. Release holds until the tank is pumped down to 60 gal. If the check fails, the batch is not released and the beacon comes on.

##### 4. Transfer

- P-21 runs when the batch is released and the filler bowl calls. The call is the existing PLC-2 tag FL2_BrineCall.

- Transfer speed is for 48 gpm. CIP speed is for 60 gpm, which is the most the line should ever see. Lowest speed allowed is for 24 gpm.

- Ramp 8 s up and 10 s down. The pump ramps to a stop.

- Transfer ends at 60 gal in T-20. This is a normal stop, not an alarm.

- CIP mode is picked on HMI-2 by a supervisor. It stands in for "released" and "filler calls" only. Every other interlock stays in force.

##### 5. Interlock settings

The logic is on E-302. Settings and behavior are as follows. A trip latches and needs HS-20A after the cause has cleared. A permissive comes back by itself.

- Safety relay SR-2 dropped out: trip, no delay. Contacts of SR-2X also cut the M-21 coil and the P-21 safe torque off inputs directly.

- HS-20B stop: trip, no delay, no alarm.

- PSL-20 low air: permissive, 3 s delay, alarm.

- LSHH-20 high-high: trip, 1 s delay, alarm. Level 60 in.

- LIT-20 high level, 540 gal: permissive, alarm. Normal batches stop at 500 gal.

- LIT-20 loop fault: trips filling and the mixer, alarm. A transfer already running may finish on LSLL-20 alone, so the 60 gal stop is ignored while LIT-20 is in fault.

- Header flow below 3 gpm for 15 s with a fill valve open, or FIT-21 loop fault: trip, alarm.

- Lid open, ZS-20: trip, no delay, alarm. First pole of the lid switch also cuts the M-21 coil directly.

- M-21 overload: trip, no delay, alarm.

- M-21 called and contactor aux not made in 3 s: trip, alarm.

- M-21 needs 150 gal in the tank to cover the impeller: permissive, no alarm.

- LSLL-20 low-low: trip, 1 s delay, alarm. Level 4 in. Armed only while P-21 is called to run.

- XV-24 not at its commanded position in 5 s: trip, alarm.

- P-21 drive fault: trip, no delay, alarm.

- T-20 above 80 degF or below 50 degF at the release check, conductivity outside its limits, or either loop in fault: no release, alarm. These do not stop a transfer already running.

ZSC-24, ZSO-24, the step logic, the filler call and the 60 gal stop are permissives with no alarm. Loop fault limits and delay are per CS-04. On loss of air or power every skid valve closes.

##### 6. Panel work

Field wiring lands in CP-2 through a new 1-1/2 in conduit from JB-20. FIT-21 and M-21 take 120 VAC from CP-2. Skid is set and piped by 26 March. Cutover is the weekend of 28 and 29 March 2026.

## BMS-20\_Device\_List\_RevB.xlsx

[Open the file](inputs/BMS-20_Device_List_RevB.xlsx) · Excel workbook, 8 KB

**Sheet: Device List**

| BMS-20 Brine Make-up Skid - Device and I/O List |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Doc BMS-20-DL   Rev B   5 Mar 2026   By: L. Patterson |   |   |   |   |   |   |   |   |   |   |
| Read with narrative BMS-20-CN Rev B and drawings E-301, E-302. |   |   |   |   |   |   |   |   |   |   |
| Item | Tag | Service | Device | I/O type (design) | Signal / wiring | Supply | Load at 24 VDC | Range or setpoint | State when made / energized | Remarks |
| 1 | LSLL-20 | T-20 low-low level, pump dry-run protection | Vibrating fork, 1" tri-clamp | DI | 3-wire PNP | 24 VDC | 15 mA | 4 in above tank floor | Output ON when fork is dry (low-low level) | Dry-on / wet-on set by DIP switch in head |
| 2 | LSHH-20 | T-20 high-high level | Vibrating fork, 1" tri-clamp | DI | 3-wire PNP | 24 VDC | 15 mA | 60 in above tank floor | Output ON when fork is dry (level below switch) | Same fork as LSLL-20 |
| 3 | PSL-20 | Skid instrument air pressure | Pressure switch, SPDT | DI | Dry contact | - | - | 70 psig falling | Closed at 70 psig and above |   |
| 4 | ZS-20 | T-20 lid closed | Tongue interlock, 2 N.C. | DI | Dry contact (2nd pole) | - | - | - | Closed with lid shut | 1st pole is in the M-21 coil circuit, see E-301 |
| 5 | ZSO-24 | XV-24 open | Feedback head on valve actuator | DI | 3-wire NPN | 24 VDC | 15 mA | - | Output ON with valve fully open | Head supplied with valve, NPN only |
| 6 | ZSC-24 | XV-24 closed | Feedback head on valve actuator | DI | 3-wire NPN | 24 VDC | 15 mA | - | Output ON with valve fully closed | Head supplied with valve, NPN only |
| 7 | FQ-21 | Fill header flow, batch pulse | Pulse output of FIT-21 | DI | Passive opto, 2-wire, PNP or NPN | - | - | K = 100 pulses/gal, 50% duty | Pulses with flow | K settable in meter, 0.1 to 1000 pulses/gal |
| 8 | M-21-RUN | Mixer running | Contactor aux, N.O. | DI | Dry contact | - | - | - | Closed with contactor in |   |
| 9 | M-21-OL | Mixer overload healthy | Overload relay aux, N.C. | DI | Dry contact | - | - | - | Closed when not tripped |   |
| 10 | HS-20A | Start / reset | Pushbutton, N.O., green | DI | Dry contact | - | - | - | Closed when pressed | On skid |
| 11 | HS-20B | Stop | Pushbutton, N.C., red | DI | Dry contact | - | - | - | Closed when not pressed | On skid |
| 12 | P-21-RUN | Transfer pump running | Drive opto output 1 (17-19) | DI | Passive opto, 2-wire | - | - | - | ON with drive running | E-301 |
| 13 | P-21-FLT | Transfer pump drive healthy | Drive relay 1 (R1-R2) | DI | Dry contact | - | - | - | Closed when not faulted | E-301 |
| 14 | SV-21 | XV-21 city water to fill header | Solenoid, air to open | DO | 24 VDC coil | 24 VDC | 6.0 W | - | Energize to open | Valve fails closed |
| 15 | SV-22 | XV-22 saturated brine to fill header | Solenoid, air to open | DO | 24 VDC coil | 24 VDC | 6.0 W | - | Energize to open | Valve fails closed |
| 16 | SV-23 | XV-23 vinegar to fill header | Solenoid, air to open | DO | 24 VDC coil | 24 VDC | 6.0 W | - | Energize to open | Valve fails closed |
| 17 | SV-24 | XV-24 T-20 outlet | Solenoid, air to open | DO | 24 VDC coil | 24 VDC | 6.0 W | - | Energize to open | Valve fails closed |
| 18 | SV-25 | Air to vinegar diaphragm pump P-23 | Solenoid, air to run | DO | 24 VDC coil | 24 VDC | 6.0 W | - | Energize to run | Runs with XV-23 |
| 19 | PL-20 | Batch released light | LED pilot light, green | DO | 24 VDC | 24 VDC | 20 mA | - | On = released | On skid |
| 20 | YA-20 | Skid alarm beacon | LED beacon, amber | DO | 24 VDC | 24 VDC | 120 mA | - | On = alarm | On skid |
| 21 | M-21 | Mixer contactor coil | Contactor, 120 VAC coil | DO, relay | 120 VAC coil, 60 VA hold | 120 VAC | - | - | Energize to run | 2 HP, full voltage |
| 22 | BR-20 | Saturated brine request to saturator panel | Contact to SB-1 panel | DO, relay | Dry contact, 24 VDC from SB-1 | SB-1 | - | - | Closed = brine wanted | Runs with XV-22. SB-1 starts its own pump |
| 23 | P-21-CMD | Transfer pump run command | Drive terminal 02 | DO, relay | Dry contact | Drive 24 V | - | - | Closed = run | E-301 |
| 24 | LIT-20 | T-20 level | Hydrostatic transmitter, flush | AI | 4-20 mA, 2-wire | Loop | 2-wire loop | 0-60 inH2O | Display in gal | Diaphragm at tank floor |
| 25 | TIT-20 | T-20 temperature | RTD with head transmitter | AI | 4-20 mA, 2-wire | Loop | 2-wire loop | 32-212 degF | Display in degF |   |
| 26 | AIT-20 | T-20 conductivity | Toroidal probe and transmitter | AI | 4-20 mA, 4-wire, active output | 24 VDC | 5.0 W | 0-200 mS/cm | Display in mS/cm | Temperature compensated to 25 degC |
| 27 | FIT-21 | Fill header flow | 1-1/2" magnetic flowmeter | AI | 4-20 mA, 4-wire, active output | 120 VAC | - | 0-60 gpm | Display in gpm | Pulse output is FQ-21 |
| 28 | SC-21 | Transfer pump speed reference | Drive terminals 14, 15 | AO | 4-20 mA | From PLC | - | 0-60 Hz | - | E-301 |
| Count: 13 DI, 10 DO, 4 AI, 1 AO. |   |   |   |   |   |   |   |   |   |   |

## BMS-20\_E-301\_E-302\_RevB.pdf

[Open the file](inputs/BMS-20_E-301_E-302_RevB.pdf) · PDF, 10 KB

```
--- page 1 of 2 ---
OGDEN PEPPER & PICKLE CO., CHICAGO IL
BMS-20 BRINE MAKE-UP SKID
MOTOR CONTROL SCHEMATIC, M-21 AND P-21
Drawn L. Patterson   5 Mar 2026
E-301
Rev B
1 of 2
480 VAC, 3 PH, 60 HZ, FROM DISCONNECT DS-20 IN JB-20
L1
L2
L3
FU-21, 10 A CC
T1
T2
T3
M-21 contactor
OL, set 3.0 A
M-21
2 HP
FU-22, 20 A CC
R
S
T
PowerFlex 525
25B-D010N104
P-21 DRIVE
U
V
W
P-21
5 HP
M-21 COIL CIRCUIT, 120 VAC FROM CP-2
1L
1N
SR-2X
33-34
ZS-20 pole 1
closed with lid shut
PLC relay
M-21 run
OL
95-96
M-21
60 VA hold
FIT-21 power
FIT-21
CONTACTS TO PLC, 24 VDC
+24 V
M-21 aux 13-14
to PLC DI   M-21-RUN
+24 V
OL aux block, N.C.
to PLC DI   M-21-OL
+24 V
ZS-20 pole 2
to PLC DI   ZS-20, closed with lid shut
P-21 DRIVE CONTROL TERMINALS
PowerFlex 525, P-21
11
+24 VDC out
02
Start / run FWD
PLC relay P-21-CMD
14
Analog common
SC-21 (-)
15
4-20 mA in
SC-21 (+)
PLC AO, 4-20 mA = 0-60 Hz
S+
Safety +24 V
S1
Safety input 1
SR-2X 13-14
S2
Safety input 2
SR-2X 23-24
17
Opto output 1
+24 V
19
Opto common
P-21-RUN to DI
running
R1
Relay 1 N.O.
+24 V
R2
Relay 1 common
P-21-FLT to DI
healthy
NOTES
1. Drive and mixer contactor are in skid box JB-20. Safety contacts and PLC points are in CP-2.
2. SR-2X drops with SR-2 (emergency stops and guard doors, Line 2).
3. Opto output 1 = motor running. Relay 1 opens on fault or loss of power.
4. Use shielded cable for SC-21, shield grounded at CP-2 only.
5. Motor leads P-21: VFD cable, 14 AWG, 22 ft.

--- page 2 of 2 ---
OGDEN PEPPER & PICKLE CO., CHICAGO IL
BMS-20 BRINE MAKE-UP SKID
INTERLOCK LOGIC
Drawn L. Patterson   5 Mar 2026
E-302
Rev B
2 of 2
A. FILL (XV-21, XV-22, XV-23)
SR-2
safety relay healthy
HS-20B
stop not pressed
PSL-20
air at or above 70 psig
LSHH-20
level below 60 in
LIT-20
loop fault
LIT-20
at or above 540 gal
ZSC-24
outlet valve closed
FIT-21
no flow 15 s, or loop fault
AND
FILL OK
step 1
AND
SV-21
step 2
AND
SV-22
BR-20
step 3
AND
SV-23
SV-25
B. MIXER
SR-2
safety relay healthy
HS-20B
stop not pressed
ZS-20
lid closed
M-21-OL
overload healthy
M-21-RUN
not made 3 s after call
LIT-20
loop fault
LIT-20
at or above 150 gal
MIX REQ
from step logic
AND
M-21
mixer contactor
C. OUTLET VALVE
SR-2
safety relay healthy
HS-20B
stop not pressed
PSL-20
air at or above 70 psig
XV-24
not in position after 5 s
FILL
step 1, 2 or 3 active
LIT-20
above 60 gal, or loop fault
XFER REQ
see block E
AND
SV-24
outlet valve
D. TRANSFER PUMP
SR-2
safety relay healthy
HS-20B
stop not pressed
LSLL-20
switch ON, low-low level
ZSO-24
outlet valve open
XV-24
not in position after 5 s
LIT-20
above 60 gal, or loop fault
P-21-FLT
drive healthy
XFER REQ
see block E
AND
P-21-CMD
pump run
E. TRANSFER REQUEST
BATCH RELEASED
FL2_BrineCall
AND
CIP MODE
OR
XFER REQ
F. BATCH RELEASED (set once per batch, cleared at 60 gal)
Set when all true for 60 s:  mixer has run 10 min after step 3;  AIT-20 is 92 to 108 mS/cm;  TIT-20 is 50 to 80 degF;
AIT-20 and TIT-20 loops not in fault.   PL-20 is on while released.
G. ALARM BEACON YA-20
On for any of:  SR-2 dropped,  PSL-20 low,  LSHH-20 high-high,  LIT-20 at or above 540 gal,  LIT-20 loop fault,
FIT-21 no flow or loop fault,  lid open,  M-21 overload,  M-21 failed to start,  LSLL-20 low-low with P-21 called,
XV-24 not in position,  P-21 drive fault,  release check failed.   Off at HS-20A once the cause has cleared.
NOTES
1. A small circle on a gate input means NOT.
2. Delays, setpoints, and which inputs latch: narrative BMS-20-CN, section 5.
3. Step logic allows only one of steps 1, 2 and 3 at a time.
4. SR-2 input is the existing PLC-2 point FL2_SR2_DI.
5. SR-2X and ZS-20 pole 1 also act directly, see E-301.
```

## CP-2\_IO\_Schedule\_2026-02-24.xlsx

[Open the file](inputs/CP-2_IO_Schedule_2026-02-24.xlsx) · Excel workbook, 13 KB

**Sheet: Rack**

| CP-2 Fill Line 2 - PLC rack |   |   |   |   |
|---|---|---|---|---|
| As found 24 Feb 2026, K. Little. Checked card by card with the doors open. |   |   |   |   |
| Slot | Module | Function | Setup | Data from module sheet |
| 0 | 1769-L33ER | Controller | Main task periodic, 20 ms. No motion, no event tasks. | Embedded EtherNet/IP, dual port |
| - | 1769-PA4 | Rack power supply, 120 VAC |   |   |
| 1 | 1769-IQ16 | 16 pt 24 VDC input | RPI 5 ms. Tags Local:1:I.Data.0 to .15 | Sink or source by group. DC COM 1 = pts 0-7, DC COM 2 = pts 8-15. Delay 8 ms on, 8 ms off, fixed. 8 mA per point at 24 VDC. |
| 2 | 1769-IQ16 | 16 pt 24 VDC input | RPI 5 ms. Tags Local:2:I.Data.0 to .15 | As slot 1 |
| 3 | 1769-OB16 | 16 pt 24 VDC source output | RPI 5 ms. Tags Local:3:O.Data.0 to .15 | Fed from FU-3 |
| 4 | 1769-OW8I | 8 pt isolated relay output | RPI 5 ms. Tags Local:4:O.Data.0 to .7 | Each point has its own common |
| 5 | 1769-IF8 | 8 ch analog input | All channels 4-20 mA, engineering units format. Tags Local:5:I.Ch0Data to Ch7Data | 4.000 mA = 4000 counts, 20.000 mA = 20000 counts |
| - | End cap |   | No other cards fitted. |   |
| Group | Points | Common wired to | Takes |   |
| 1 / DC COM 1 | 1/0 - 1/7 | 0 V | PNP, or contact switching +24 V |   |
| 1 / DC COM 2 | 1/8 - 1/15 | 0 V | PNP, or contact switching +24 V |   |
| 2 / DC COM 1 | 2/0 - 2/7 | 0 V | PNP, or contact switching +24 V |   |
| 2 / DC COM 2 | 2/8 - 2/15 | +24 V | NPN. Labeler LB-2 photo-eyes came NPN from the OEM, 2021 |   |

**Sheet: IO Schedule**

| CP-2 Fill Line 2 - I/O schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| First issue 11 Jun 2019. Last marked up 24 Feb 2026, K. Little. |   |   |   |   |   |   |   |
| Slot | Module | Pt / Ch | Device | Tag | Signal | Wire no. | Remarks |
| 1 | 1769-IQ16 | 0 | SR-2 safety relay healthy | FL2\_SR2\_DI | Dry contact | I1-00 |   |
| 1 | 1769-IQ16 | 1 | Line start PB-11 | FL2\_PB11\_DI | Dry contact | I1-01 |   |
| 1 | 1769-IQ16 | 2 | Line stop PB-12 | FL2\_PB12\_DI | Dry contact | I1-02 | N.C. |
| 1 | 1769-IQ16 | 3 | Jar infeed eye PE-01 | FL2\_PE01\_DI | PNP | I1-03 |   |
| 1 | 1769-IQ16 | 4 | Jar count eye PE-02 | FL2\_PE02\_DI | PNP | I1-04 |   |
| 1 | 1769-IQ16 | 5 | Filler bowl high LSH-11 | FL2\_LSH11\_DI | PNP | I1-05 |   |
| 1 | 1769-IQ16 | 6 | Spare |   |   |   |   |
| 1 | 1769-IQ16 | 7 | Spare |   |   |   |   |
| 1 | 1769-IQ16 | 8 | Filler guard door GS-11 | FL2\_GS11\_DI | Dry contact | I1-08 | Aux pole. Safety pole is in SR-2 |
| 1 | 1769-IQ16 | 9 | Filler guard door GS-12 | FL2\_GS12\_DI | Dry contact | I1-09 | As GS-11 |
| 1 | 1769-IQ16 | 10 | Capper torque fault CP-TQ | FL2\_CPTQ\_DI | Dry contact | I1-10 | From capper |
| 1 | 1769-IQ16 | 11 | Cap chute low LS-13 | FL2\_LS13\_DI | PNP | I1-11 |   |
| 1 | 1769-IQ16 | 12 | Line air low PSL-11 | FL2\_PSL11\_DI | Dry contact | I1-12 |   |
| 1 | 1769-IQ16 | 13 | Spare |   |   |   | Was PSL-12, taken out with old capper Aug 2022 |
| 1 | 1769-IQ16 | 14 | Spare |   |   |   |   |
| 1 | 1769-IQ16 | 15 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 0 | Conveyor CV-12 jam eye PE-03 | FL2\_PE03\_DI | PNP | I2-00 |   |
| 2 | 1769-IQ16 | 1 | Accum table full PE-04 | FL2\_PE04\_DI | PNP | I2-01 |   |
| 2 | 1769-IQ16 | 2 | Rinser running RN-2 | FL2\_RN2\_DI | Dry contact | I2-02 |   |
| 2 | 1769-IQ16 | 3 | Spare |   |   |   | Was PE-08, removed Nov 2023. Old cable capped in duct |
| 2 | 1769-IQ16 | 4 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 5 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 6 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 7 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 8 | Labeler jar present PE-21 | FL2\_PE21\_DI | NPN | I2-08 |   |
| 2 | 1769-IQ16 | 9 | Labeler gap eye PE-22 | FL2\_PE22\_DI | NPN | I2-09 |   |
| 2 | 1769-IQ16 | 10 | Labeler web break PE-23 | FL2\_PE23\_DI | NPN | I2-10 |   |
| 2 | 1769-IQ16 | 11 | Labeler backlog PE-24 | FL2\_PE24\_DI | NPN | I2-11 |   |
| 2 | 1769-IQ16 | 12 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 13 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 14 | Spare |   |   |   |   |
| 2 | 1769-IQ16 | 15 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 0 | Filler fill valve bank SV-11 | FL2\_SV11\_DO | 24 VDC coil | O3-00 |   |
| 3 | 1769-OB16 | 1 | Filler bowl inlet SV-12 | FL2\_SV12\_DO | 24 VDC coil | O3-01 |   |
| 3 | 1769-OB16 | 2 | Jar stop SV-13 | FL2\_SV13\_DO | 24 VDC coil | O3-02 |   |
| 3 | 1769-OB16 | 3 | Jar stop SV-14 | FL2\_SV14\_DO | 24 VDC coil | O3-03 |   |
| 3 | 1769-OB16 | 4 | Reject SV-15 | FL2\_SV15\_DO | 24 VDC coil | O3-04 |   |
| 3 | 1769-OB16 | 5 | Stack light green/amber/red via SL-2 | FL2\_SL2\_DO | 24 VDC | O3-05 | Single point, pattern set in light |
| 3 | 1769-OB16 | 6 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 7 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 8 | Cap chute blow-off SV-16 | FL2\_SV16\_DO | 24 VDC coil | O3-08 | Moved here from pt 11 |
| 3 | 1769-OB16 | 9 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 10 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 11 | DEAD - do not use |   |   |   | Output failed Oct 2020, load moved to pt 8 |
| 3 | 1769-OB16 | 12 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 13 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 14 | Spare |   |   |   |   |
| 3 | 1769-OB16 | 15 | Spare |   |   |   |   |
| 4 | 1769-OW8I | 0 | Rinser start RN-2 | FL2\_RN2\_DO | 120 VAC | O4-00 |   |
| 4 | 1769-OW8I | 1 | Capper enable CP-EN | FL2\_CPEN\_DO | 120 VAC | O4-01 |   |
| 4 | 1769-OW8I | 2 | Spare |   |   |   | 120 VAC side |
| 4 | 1769-OW8I | 3 | Lidding exhaust fan EF-3 contactor | FL2\_EF3\_DO | 120 VAC | O4-03 |   |
| 4 | 1769-OW8I | 4 | Labeler run permit LB-2 | FL2\_LB2\_DO | Dry contact, 24 VDC | O4-04 |   |
| 4 | 1769-OW8I | 5 | Case packer permit | FL2\_CPK\_DO | Dry contact, 24 VDC | O4-05 |   |
| 4 | 1769-OW8I | 6 | Spare |   |   |   | Low-voltage side |
| 4 | 1769-OW8I | 7 | Spare |   |   |   | Low-voltage side |
| 5 | 1769-IF8 | 0 | Filler bowl level LIT-11, 0-24 in | FL2\_LIT11\_Raw | 2-wire | A5-00 |   |

… (7 more rows in the original file)

**Sheet: 24VDC**

| CP-2 - 24 VDC distribution |   |   |   |
|---|---|---|---|
| Supply PS-2: 480 VAC in, 24 VDC out, 10 A. Readings by clamp meter 24 Feb 2026 with line 2 running and every output on. |   |   |   |
| Fuse | Rating, A | Feeds | Reading, A |
| FU-1 | 3 | Digital input devices and input circuits | 1.15 |
| FU-2 | 3 | HMI-2 and network switch | 1.2 |
| FU-3 | 5 | 1769-OB16 output loads | 1.9 |
| FU-4 | 2 | Instrument loops and 24 VDC instruments | 0.25 |
| FU-5 | 2 | Safety relays SR-2 and SR-2X | 0.35 |
| FU-6 | - | Empty holder | - |
|   |   | PS-2 total | 4.85 |

**Sheet: Network**

| CP-2 - machine network |   |   |
|---|---|---|
| EtherNet/IP, 192.168.2.x, mask 255.255.255.0, gateway 192.168.2.1. Switch is unmanaged, 8 port, 3 ports free. |   |   |
| Address | Device | Description |
| 192.168.2.10 | PLC-2 | 1769-L33ER |
| 192.168.2.11 | HMI-2 | Operator panel, line 2 |
| 192.168.2.21 | P-11 | PowerFlex 525, filler bowl feed pump, 3 HP |
| 192.168.2.22 | CV-12 | PowerFlex 525, jar conveyor, 1 HP |
| 192.168.2.23 | CV-14 | PowerFlex 525, accumulation table, 1 HP |
| 192.168.2.30 | LB-2 | Labeler controller |
| 192.168.2.90 | Laptop | Maintenance laptop, leave free |

**Sheet: Safety**

| CP-2 - safety relay contacts |   |   |
|---|---|---|
| SR-2X expansion relay fitted 17 Jan 2026 for BMS-20. It follows SR-2, so the SR-2 healthy input (1/0) covers both. |   |   |
| Relay | Contact | Used for |
| SR-2 | 13-14 | STO channel 1: P-11, CV-12, CV-14 |
| SR-2 | 23-24 | STO channel 2: P-11, CV-12, CV-14 |
| SR-2 | 33-34 | Capper enable and rinser 120 VAC feed |
| SR-2 | 43-44 | PLC input 1/0, closed when healthy |
| SR-2X | 13-14 | Free, held for BMS-20 |
| SR-2X | 23-24 | Free, held for BMS-20 |
| SR-2X | 33-34 | Free, held for BMS-20 |

## CS-04\_Controls\_Standard\_Rev5.pdf

[Open the file](inputs/CS-04_Controls_Standard_Rev5.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CS-04 Rev 5
Page 1
Controls Standard CS-04: PLC, Instrument and Drive Integration
Ogden Pepper & Pickle Co., Chicago    Rev 5    12 January 2026    Owner: A. Mendez
1. Use
1.1  Applies to anything wired to or run by a line PLC. The panel as found governs. A design that does not match the
panel or this standard is changed, not worked around in code.
1.2  Use fitted spare points first. Adding a card needs the owner's approval.
2. Digital inputs
2.1  Every stop, trip and permissive input is ON when the condition is healthy, so a broken wire or lost supply acts as
a trip.
2.2  Field devices are PNP. Dry contacts switch +24 V into a group whose common is at 0 V. An NPN device is
accepted only when it cannot be had otherwise, and only in a group whose common is at +24 V. Never change the
common of a group in use.
2.3  Pulse inputs on a standard input card: the ON time and the OFF time of the pulse must each be longer than card
delay + card RPI + one task period, at the highest flow. Set the meter K-factor to a power of ten.
3. Outputs
3.1  24 VDC loads go on the 1769-OB16.
3.2  On the 1769-OW8I, points 0 to 3 are for 120 VAC and points 4 to 7 are for low voltage and dry contacts.
4. Analog inputs
4.1  Two-wire transmitters are powered from FU-4. Four-wire transmitters with active outputs go straight to the
channel with no loop supply in series.
4.2  Scale in the PLC from raw counts to engineering units. Show tank level in gallons of finished product, not inches.
4.3  Loop fault is below 3.60 mA or above 20.80 mA for 2 s.
5. Drives
5.1  Run command, speed reference and status of PowerFlex 525 drives go over EtherNet/IP. No control wiring to the
drive terminals except safe torque off, which is hardwired from the safety relay on two channels.
5.2  Drive addresses are 192.168.2.21 to .29, next free in order.
5.3  Motor overload is set to nameplate full-load amps. Minimum and maximum frequency are set to the process
limits. Loss of communication is a drive fault. No automatic restarts.
5.4  Start from the parameter set of a drive already running on the same line and change what the motor and the
process need.
6. 24 VDC load check
6.1  New load = every new connected load on at once, added to the last clamp reading. Use 22 mA for each 2-wire
loop, and the module figure for each new input in use.
6.2  Limit is 80 percent of rating, for the supply and for each branch fuse.
7. Tags and wire numbers
7.1  Tag = area, device without hyphens, suffix. Area for the brine skid is BMS. Suffixes: _DI, _DO, _Raw for analog
counts, _EU for the scaled value. Example: FL2_LSH11_DI, FL2_LIT11_Raw.
7.2  Wire number = I, O or A for the type, slot, dash, two-digit point. Example: I1-05, A5-02.
8. Integration workbook
8.1  One Excel workbook per project, named project_panel_Integration.xlsx. It is what the electrician wires from and
what the program is written from. It shows the design as it will be installed, with every review change already in it.
Tabs, in this order:

--- page 2 of 2 ---
CS-04 Rev 5
Page 2
Tab
Content
1 IO Assignment
One row per point: device tag, service, signal, slot, point, module tag, PLC tag, wire number, wiring
note (power, common, contact). Then fitted spares left on each card.
2 Analog Scaling
One row per loop: raw low and high, units low and high, slope and offset from raw counts to units, loop
fault counts. Every alarm and interlock setpoint in units, mA and counts. Show the level-to-gallons
working.
3 Interlock Matrix
Causes down the side with input, setpoint and delay. Outputs across the top, with beacon. T = trip,
latched, needs reset. P = permissive, returns by itself. H added where the function is also hardwired. A
= alarm beacon. Blank = no action.
4 Drive Parameters
Parameter number, name, value, units, and where the value came from. Network speed commands for
each running speed.
5 24 VDC Load
New load by branch, total on the supply, percent of rating, pass or fail.
6 Review Comments
Number, document and item, what is wrong, the change required, who makes it. One comment per
change.
9. Review comments
9.1  Comment only on what has to change or what the next person has to know. Give the fix, with numbers.
```

## P-11\_PF525\_Parameters\_2026-01-17.csv

[Open the file](inputs/P-11_PF525_Parameters_2026-01-17.csv) · CSV table, 1 KB

| Drive | P-11 filler bowl feed pump | 25B-D6P0N104 | 3 HP | 192.168.2.21 |
|---|---|---|---|---|
| Upload | 2026-01-17 10:22 | K. Little |   |   |
| Parameter | Name | Value | Units / selection | Factory default |
| P031 | Motor NP Volts | 460 | V | Drive rated |
| P032 | Motor NP Hertz | 60 | Hz | 60 |
| P033 | Motor OL Current | 4.2 | A | Drive rated |
| P034 | Motor NP FLA | 4.2 | A | Drive rated |
| P035 | Motor NP Poles | 4 |   | 4 |
| P036 | Motor NP RPM | 1755 | rpm | 1750 |
| P037 | Motor NP Power | 2.2 | kW | Drive rated |
| P039 | Torque Perf Mode | 1 | SVC | 1 |
| P041 | Accel Time 1 | 5.0 | s | 10.0 |
| P042 | Decel Time 1 | 5.0 | s | 10.0 |
| P043 | Minimum Freq | 15.0 | Hz | 0.0 |
| P044 | Maximum Freq | 60.0 | Hz | 60.0 |
| P045 | Stop Mode | 0 | Ramp, CF | 0 |
| P046 | Start Source 1 | 5 | EtherNet/IP | 1 |
| P047 | Speed Reference1 | 15 | EtherNet/IP | 1 |
| C128 | EN Addr Sel | 1 | Parameters | 2 |
| C129 | EN IP Addr Cfg 1 | 192 |   | 0 |
| C130 | EN IP Addr Cfg 2 | 168 |   | 0 |
| C131 | EN IP Addr Cfg 3 | 2 |   | 0 |
| C132 | EN IP Addr Cfg 4 | 21 |   | 0 |
| C133 | EN Subnet Cfg 1 | 255 |   | 0 |
| C134 | EN Subnet Cfg 2 | 255 |   | 0 |
| C135 | EN Subnet Cfg 3 | 255 |   | 0 |
| C136 | EN Subnet Cfg 4 | 0 |   | 0 |
| C137 | EN Gateway Cfg 1 | 192 |   | 0 |
| C138 | EN Gateway Cfg 2 | 168 |   | 0 |
| C139 | EN Gateway Cfg 3 | 2 |   | 0 |
| C140 | EN Gateway Cfg 4 | 1 |   | 0 |
| C143 | EN Comm Flt Actn | 0 | Fault | 0 |
| A440 | PWM Frequency | 4.0 | kHz | 4.0 |
| A541 | Auto Rstrt Tries | 0 |   | 0 |
