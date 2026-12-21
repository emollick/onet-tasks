# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPP-3\_aircraft\_interface.pdf

[Open the file](inputs/CPP-3_aircraft_interface.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CORVELL INSTRUMENTS
CPP3-AID Rev 4
Export classification EAR99. Subject to change without notice.
Page 1
CPP-3 Cloud Particle Probe
Aircraft Interface Document
Document CPP3-AID Revision 4, 2 October 2025. Extract: sections 3, 5 and 6. Applies to pod serial numbers 031 and
up.
3.1 Electrical loads at 28 VDC
Circuit
Current
Duty
Notes
HTR 1, strut and pod nose
9.2 A
Continuous in cloud
Resistive
HTR 2, arm tips
9.2 A
Continuous in cloud
Resistive
HTR 3, optical windows
3.9 A
Continuous in cloud
Resistive
ELEX, lasers and processor
1.5 A
Continuous
2.2 A for 100 ms at switch-on
The probe operates from 22 to 32 VDC. Heater ratings are at 28 VDC at the probe connector. All three heaters are
needed together for icing operation. The probe has no thermostats and no internal load management.
Caution. HTR 1 and HTR 2 exceed 200 C in still air. Do not operate the heaters below 80 KIAS except for a functional
check of 10 seconds or less. Arm tips are a burn hazard to ground crew.
5.1 J1 power, MIL-DTL-38999 type, all contacts size 16
Pin
Signal
Notes
A
HTR 1 +28V
B
HTR 1 RTN
Isolated from case and from all other returns
C
HTR 2 +28V
D
HTR 2 RTN
Isolated, as pin B
E
HTR 3 +28V
F
HTR 3 RTN
Isolated, as pin B
G
ELEX +28V
H
ELEX RTN
Common with SIG GND inside the probe. Isolated from case. Do not connect to aircraft structure
at the pod. Return to the host power ground
J
CASE
Bonded to pod structure through the pylon
5.2 J2 signal, MIL-DTL-38999 type, all contacts size 20
Pin
Signal
Notes
1
TXD A
RS-422 from probe
2
TXD B
RS-422 from probe
3
RXD A
RS-422 to probe, terminated in probe
4
RXD B
RS-422 to probe, terminated in probe
5
SIG GND
Connect to host signal ground
6
PPS A
RS-422 to probe, terminated in probe
7
PPS B
RS-422 to probe, terminated in probe
8
TEMP HI
Housing thermistor, 10 kohm
9
TEMP LO
Housing thermistor
10 to 13
N/C
Make no connection

--- page 2 of 2 ---
CORVELL INSTRUMENTS
CPP3-AID Rev 4
Export classification EAR99. Subject to change without notice.
Page 2
5.3 Serial interface
115.2 kb/s, 8 data bits, no parity, full duplex, point to point. Terminal designations follow TIA/EIA-422-B: in the idle
(marking) state the A terminal is negative with respect to the B terminal. Twisted shielded pair is required for each of
TXD, RXD and PPS.
5.4 Time pulse
One pulse a second. The on-time edge is PPS B going positive with respect to PPS A. The probe does not record until
it has received five consecutive pulses.
5.5 Housing thermistor
The thermistor is a passive element isolated from the case and from all supplies. It is not carried in the serial data. The
host uses it to correct the sample volume, and it is required for valid data.
6.1 Mechanical
Pylon mounting, hard-point loads and pod removal are in CPP3-MEC. Pylon connectors P1 and P2 are supplied loose
with contacts. P1 is fitted with a straight backshell.
Item
Value
Pod with probe
46 lb
P1 contacts
M39029 type, size 16, 16 to 20 AWG
P2 contacts
M39029 type, size 20, 20 to 24 AWG
Max harness length, serial
200 ft
```

## DAU-410\_interface\_data.pdf

[Open the file](inputs/DAU-410_interface_data.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HALDEN DATA SYSTEMS
410-ICD-01 Issue 7
Export classification EAR99. Subject to change without notice.
Page 1
DAU-410 Data Acquisition Unit
Installation and Interface Data
Document 410-ICD-01 Issue 7, 6 March 2025. Extract: sections 1, 4 and 6.
1.2 Description
The DAU-410 records and time-aligns data from up to four ARINC 429 channels, three serial ports and two temperature
inputs. Records are written to internal solid-state storage once a second. On removal of input power the open file is
closed on stored energy and no recorded data is lost. Restart takes 70 seconds.
1.3 Power
Item
Value
Input
28 VDC nominal, 20 to 32 VDC
Current
4.8 A continuous with storage heater and internal fan running
Switch-on
9 A for 30 ms
PWR RTN
Isolated from case. Connect to aircraft ground block near the unit
Connector J1
MS3116 type, size 20 contacts
Mass, mounting
11.2 lb, 19 in rack, 2U
4.1 J1 power
Pin
Signal
A
+28V IN
B
PWR RTN
C
CHASSIS GND
4.2 J2 signals, 37-position D-sub, size 20 contacts (pin 19 N/C)
Pin
Signal
Notes
Pin
Signal
Notes
1
429 RX1 A
Hi
20
429 RX1 B
Lo
2
429 RX2 A
Hi
21
429 RX2 B
Lo
3
429 RX3 A
Hi
22
429 RX3 B
Lo
4
429 RX4 A
Hi
23
429 RX4 B
Lo
5
SPEED 1/2
See 4.3
24
STRAP COM
See 4.3
6
SPEED 3/4
See 4.3
25
N/C
7
COM1 TX+
RS-422
26
COM1 TX-
RS-422
8
COM1 RX+
RS-422
27
COM1 RX-
RS-422
9
COM1 TERM 1
See 4.4
28
COM1 TERM 2
See 4.4
10
COM1 GND
29
N/C
11
COM2 TXD
RS-232
30
COM2 RXD
RS-232
12
COM2 GND
31
N/C
13
COM3 TXD
RS-232
32
COM3 RXD
RS-232
14
COM3 GND
33
N/C
15
PPS IN+
See 4.5
34
PPS IN-
See 4.5
16
PPS OUT+
RS-422
35
PPS OUT-
RS-422
17
TEMP1 HI
See 4.6
36
TEMP1 LO
See 4.6
18
TEMP2 HI
37
TEMP2 LO

--- page 2 of 2 ---
HALDEN DATA SYSTEMS
410-ICD-01 Issue 7
Export classification EAR99. Subject to change without notice.
Page 2
4.3 ARINC 429 receivers
Receiver speed is set in pairs. SPEED 1/2 sets RX1 and RX2. SPEED 3/4 sets RX3 and RX4. Open = 12.5 kb/s.
Strapped to STRAP COM = 100 kb/s. The unit does not detect a speed mismatch: the channel reads as no data. Input
resistance is greater than 12 kohm.
Required aircraft parameters. The wind and sample-volume solution uses the labels below. It does not start until
every one is present, on any receiver.
Label (octal)
Parameter
203
Pressure altitude
210
True airspeed
213
Static air temperature
150, 260
UTC, date
310, 311
Latitude, longitude
312
Ground speed
320
Magnetic heading
324, 325
Pitch angle, roll angle
4.4 COM1, RS-422
115.2 kb/s, full duplex. COM1 TX+ and RX+ are positive with respect to TX- and RX- when the line is idle (marking). A
120 ohm receive terminator is fitted inside the unit between TERM 1 and RX-. Jumper TERM 1 to TERM 2 to connect it
across the receiver. Fit the jumper when the unit is at the end of the line.
4.5 Time pulse
PPS IN is a differential receiver. For a single-ended 5 V source, connect the source to PPS IN+ and the source return to
PPS IN-. The active edge is PPS IN+ going positive. PPS OUT is RS-422 and repeats PPS IN with less than 1
microsecond delay. The active edge is PPS OUT+ going positive with respect to PPS OUT-.
4.6 Temperature inputs
10 kohm thermistor, 25 microampere excitation, 24-bit converter. TEMP LO is referenced to the converter inside the
unit. Full-scale signal is under 300 mV.
6.1 COM3 display port
RS-232, 38.4 kb/s, for PCD-62 or equivalent. The host link fault timer in the display starts if COM3 is silent.
6.2 Grounding
COM1 GND, COM2 GND, COM3 GND and PWR RTN are common inside the unit. J2 has a conductive backshell
bonded to the case. The case is bonded to the rack.
```

## DWS-102\_rev\_H\_drafting\_wiring\_standard.docx

[Open the file](inputs/DWS-102_rev_H_drafting_wiring_standard.docx) · Word document, 37 KB

Sheyenne Atmospheric Aviation, Inc., Repair Station and Modification Center  
Revision H, 3 February 2026. Owner: Peggy Rivera, Chief Inspector

#### 1. Drawing sets

1.1 Modification drawings are D size, 34 x 22 in, on the company border SAA_D-size_titleblock.dxf. One drawing number for the set, sheets numbered 1 of N.

1.2 CAD master is DXF, R2010 or later, inches, model geometry at 1:1. Wiring sheets may be drawn at plot size.

1.3 Plotted text is 0.10 in or larger. Title block captions are excepted.

1.4 The set includes general notes, an equipment list, and a wire list. Each may be on its own sheet or share one.

1.5 A revision block is on sheet 1. First issue is Rev - (dash).

#### 2. Layers

2.1 Use the layers in the border file. EQPT-NEW and WIRE-NEW for anything added. EQPT-EXIST and WIRE-EXIST for what stays. PANEL-CUT for material to be removed.

2.2 Existing wiring is drawn dashed. Where existing wiring is cut or changed, show it before and after the change or call it out with a note.

#### 3. Wiring diagrams

3.1 Show every conductor, every connector contact, every splice and every ground by identifier. Show each shield and where it is terminated.

3.2 Show circuit breaker rating, panel position, bus and label for each breaker.

3.3 Show relays de-energized. State the condition in the notes.

3.4 Show strap and jumper wires at configurable connectors.

3.5 Feedthrough connectors are shown on the diagram with both halves.

#### 4. Wire identification

4.1 Format is circuit letter, number, segment letter, gauge: H101A12. Segment letter changes at each splice, relay contact, or feedthrough. Suffix N for a wire to ground: H101E16N.

4.2 Circuit letters: D data, G gear and air/ground, H heating, L lighting, M mission equipment, P power distribution. Numbers for project 2614 are 401 to 499.

4.3 Shielded cables carry one number. Conductors are separated by color.

#### 5. Wire list

5.1 Columns: wire number, gauge, type, from (unit, connector, contact), to (unit, connector, contact), length, remarks. One row for each segment.

#### 6. Electrical design

6.1 Wire selection and voltage drop are in accordance with AC 43.13-1B, chapter 11.

6.2 Feeders and circuit breakers are planned for a continuous load of no more than 80 percent of rating, with the new equipment added to the ELA in the worst phase.

6.3 A load credited as off in the load analysis is held off by the circuit. Crew action alone is not credited.

6.4 Smallest wire is 22 AWG. Two wires in one contact are not permitted.

6.5 Equipment on this fleet is wired to the manufacturer interface document.

#### 7. Instrument panels

7.1 Locate cutouts by center lines from the panel datum. Give cutout size, corner radius, hole size and pattern.

7.2 Keep 0.25 in between a new bezel and the edge of its plate or any neighboring item.

7.3 Show the outline behind the panel where depth is limited.

#### 8. Release

8.1 The draftsman signs DRAWN. CHECKED is a second technician. APPROVED is Engineering. A drawing without all three is not released for installation, and is marked PRELIMINARY.

## ELA-284\_rev\_F.xlsx

[Open the file](inputs/ELA-284_rev_F.xlsx) · Excel workbook, 13 KB

**Sheet: Loads**

| N284SQ ELECTRICAL LOAD ANALYSIS |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Document ELA-284 Rev F, 18 Nov 2025. Prepared D. Harper. Amps at 28.0 VDC, continuous loads. |   |   |   |   |   |   |   |   |   |
| Bus | Equipment | CB (A) | Nominal (A) | Ground | Takeoff, climb | Cruise | Cloud, icing | Landing | One gen, icing |
| NO. 1 DUAL FED | Fuel boost pump LH | 10 | 6.2 | 6.2 | 6.2 | 0 | 0 | 6.2 | 0 |
| NO. 1 DUAL FED | Fuel quantity LH | 5 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| NO. 1 DUAL FED | Gear warning, air/gnd relay | 5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| NO. 1 DUAL FED | Stall warning | 5 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 |
| NO. 1 DUAL FED | Cabin pressure control | 5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| NO. 1 DUAL FED | Engine instruments LH | 5 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 |
| NO. 2 DUAL FED | Fuel boost pump RH | 10 | 6.2 | 6.2 | 6.2 | 0 | 0 | 6.2 | 0 |
| NO. 2 DUAL FED | Fuel quantity RH | 5 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| NO. 2 DUAL FED | Engine instruments RH | 5 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 |
| NO. 2 DUAL FED | Annunciator panel | 5 | 2.1 | 2.1 | 2.1 | 2.1 | 2.1 | 2.1 | 2.1 |
| NO. 1 GEN | Prop deice LH | 30 | 24 | 0 | 0 | 0 | 24 | 0 | 24 |
| NO. 1 GEN | Windshield anti-ice pilot | 35 | 27.5 | 0 | 0 | 0 | 27.5 | 0 | 27.5 |
| NO. 1 GEN | Cabin blower | 30 | 19.5 | 19.5 | 19.5 | 19.5 | 19.5 | 19.5 | 19.5 |
| NO. 1 GEN | Landing light LH | 20 | 16 | 0 | 16 | 0 | 0 | 16 | 0 |
| NO. 1 GEN | Pitot heat LH | 10 | 7 | 0 | 7 | 7 | 7 | 7 | 7 |
| NO. 1 GEN | Inlet lip and fuel vent heat LH | 15 | 9.6 | 0 | 0 | 0 | 9.6 | 0 | 9.6 |
| NO. 1 GEN | Nav lights, beacon | 10 | 6.4 | 6.4 | 6.4 | 6.4 | 6.4 | 6.4 | 6.4 |
| NO. 2 GEN | Prop deice RH | 30 | 24 | 0 | 0 | 0 | 24 | 0 | 24 |
| NO. 2 GEN | Windshield anti-ice copilot | 35 | 27.5 | 0 | 0 | 0 | 27.5 | 0 | 27.5 |
| NO. 2 GEN | Vent blower | 20 | 12.8 | 12.8 | 12.8 | 12.8 | 12.8 | 12.8 | 12.8 |
| NO. 2 GEN | Landing light RH | 20 | 16 | 0 | 16 | 0 | 0 | 16 | 0 |
| NO. 2 GEN | Pitot heat RH | 10 | 7 | 0 | 7 | 7 | 7 | 7 | 7 |
| NO. 2 GEN | Inlet lip and fuel vent heat RH | 15 | 9.6 | 0 | 0 | 0 | 9.6 | 0 | 9.6 |
| NO. 2 GEN | Strobes | 10 | 5.2 | 0 | 5.2 | 5.2 | 5.2 | 5.2 | 5.2 |
| NO. 2 GEN | Ice lights, stall vane heat | 10 | 6.9 | 0 | 0 | 0 | 6.9 | 0 | 6.9 |
| NO. 2 GEN | Instrument and cabin lighting | 10 | 5.6 | 5.6 | 5.6 | 5.6 | 5.6 | 5.6 | 5.6 |
| NO. 2 GEN | Battery charge, steady state |   | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 |
| AVIONICS 1 | NAV/COM 1 | 10 | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 |
| AVIONICS 1 | GPS navigator NV-450 | 7.5 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6 |
| AVIONICS 1 | EHSI | 7.5 | 3.2 | 3.2 | 3.2 | 3.2 | 3.2 | 3.2 | 3.2 |
| AVIONICS 1 | Transponder 1 | 3 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 |
| AVIONICS 1 | AHRS | 5 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 |
| AVIONICS 1 | Air data computer | 3 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 |
| AVIONICS 1 | Audio 1, intercom | 3 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 |
| AVIONICS 1 | Altitude preselect | 3 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 |
| AVIONICS 2 | NAV/COM 2 | 10 | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 |
| AVIONICS 2 | Transponder 2 | 3 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 |
| AVIONICS 2 | Weather radar | 10 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 |
| AVIONICS 2 | Autopilot computer and servos | 15 | 6.8 | 0 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 |
| AVIONICS 2 | Radio altimeter | 3 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 |
| AVIONICS 2 | DME | 3 | 1.3 | 1.3 | 1.3 | 1.3 | 1.3 | 1.3 | 1.3 |
| AVIONICS 2 | Audio 2 | 3 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 |
| AVIONICS 2 | HF, receive | 5 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 |
| MISSION | Rack computer | 5 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 0 |
| MISSION | Cloud camera and window heat | 3 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 0 |
| MISSION | Sonde receiver | 2 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 0 |
| MISSION | Rack fan | 2 | 1.4 | 1.4 | 1.4 | 1.4 | 1.4 | 1.4 | 0 |
| MISSION | Satcom tracker | 2 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 0 |
| MISSION | Aerosol pump B7 | 7.5 | 5.5 | 0 | 5.5 | 5.5 | 5.5 | 5.5 | 0 |
| MISSION | LWC wing probe (removed WO 23-118) |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | TOTAL |   |   | 114.1 | 177.6 | 133.2 | 262.3 | 177.6 | 248.9 |

**Sheet: Bus summary**

| BUS SUMMARY |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bus | Feeder protection (A) | Feeder wire | Ground | Takeoff, climb | Cruise | Cloud, icing | Landing | One gen, icing |
| NO. 1 DUAL FED | 60 | 2 x 8 | 10 | 10 | 3.8 | 3.8 | 10 | 3.8 |
| NO. 2 DUAL FED | 60 | 2 x 8 | 10.5 | 10.5 | 4.3 | 4.3 | 10.5 | 4.3 |
| NO. 1 GEN | 325 | Bus bar | 25.9 | 48.9 | 32.9 | 94 | 48.9 | 94 |
| NO. 2 GEN | 325 | Bus bar | 29.9 | 58.1 | 42.1 | 110.1 | 58.1 | 110.1 |
| AVIONICS 1 | 35 | 8 | 15.1 | 15.1 | 15.1 | 15.1 | 15.1 | 15.1 |
| AVIONICS 2 | 35 | 8 | 14.8 | 21.6 | 21.6 | 21.6 | 21.6 | 21.6 |
| MISSION | 50 | 8 | 7.9 | 13.4 | 13.4 | 13.4 | 13.4 | 0 |
| TOTAL |   |   | 114.1 | 177.6 | 133.2 | 262.3 | 177.6 | 248.9 |
| Generation available |   | 2 x 250 A, or 1 x 250 A | 500 | 500 | 500 | 500 | 500 | 250 |
| Margin |   |   | 385.9 | 322.4 | 366.8 | 237.7 | 322.4 | 1.1 |

**Sheet: Notes**

| 1 | Feeder protection is the rated value. No derating has been applied on these sheets. |
|---|---|
| 2 | Aerosol pump B7 is switched by the rack operator (S9) and has no interlock. It is carried in every airborne phase. |
| 3 | One-generator case is icing conditions with the mission bus dropped by K31. No other bus is shed automatically. Generator limit is 250 A continuous per flight manual supplement FMS-284-3. |
| 4 | Fuel boost pumps are off in the one-generator case, engine-driven pumps running. |
| 5 | Landing lights are carried at takeoff and landing only. |
| 6 | Intermittent loads (gear motor, flap motor, starters, transmit current) are analysed in ELA-284 Appendix B and are not changed by mission equipment. |
| 7 | Rev F: LWC wing probe deleted, WO 23-118. Satcom tracker corrected from 1.4 A to 1.1 A by measurement. |

## J214\_pin\_list.csv

[Open the file](inputs/J214_pin_list.csv) · CSV table, 4 KB

| Connector | Location | Contact | Contact size | Status | Circuit | Last update |
|---|---|---|---|---|---|---|
| J214/P214 | RH wing root pressure vessel feedthrough | 1 | 12 | ASSIGNED | Landing light RH +28V | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 2 | 12 | ASSIGNED | Recog light RH +28V | 2025-11-18 |
| J214/P214 | RH wing root pressure vessel feedthrough | 3 | 12 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 4 | 12 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 5 | 16 | ASSIGNED | Nav light RH +28V | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 6 | 16 | ASSIGNED | Strobe PS RH +28V | 2025-11-18 |
| J214/P214 | RH wing root pressure vessel feedthrough | 7 | 16 | ASSIGNED | Strobe PS RH RTN | 2025-11-18 |
| J214/P214 | RH wing root pressure vessel feedthrough | 8 | 16 | ASSIGNED | Stall vane heat +28V | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 9 | 16 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 10 | 16 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 11 | 16 | ASSIGNED | Fuel vent heat RH +28V | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 12 | 16 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 13 | 16 | ASSIGNED | Pitot mast heat RH +28V | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 14 | 16 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 15 | 20 | ASSIGNED | Fuel qty probe #1 HI | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 16 | 20 | ASSIGNED | Fuel qty probe #1 LO | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 17 | 20 | ASSIGNED | Fuel qty probe #2 HI | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 18 | 20 | ASSIGNED | Fuel qty probe #2 LO | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 19 | 20 | ASSIGNED | Fuel qty SHLD | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 20 | 20 | ASSIGNED | Low fuel press sw RH | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 21 | 20 | ASSIGNED | Stall warn vane sig | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 22 | 20 | ASSIGNED | Stall warn vane RTN | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 23 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 24 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 25 | 20 | ASSIGNED | Bleed air temp RH sig | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 26 | 20 | ASSIGNED | Bleed air temp RH RTN | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 27 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 28 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 29 | 20 | ASSIGNED | Flap posn xmtr + | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 30 | 20 | ASSIGNED | Flap posn xmtr wiper | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 31 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 32 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 33 | 20 | ASSIGNED | Flap posn xmtr RTN | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 34 | 20 | ASSIGNED | OAT probe HI | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 35 | 20 | ASSIGNED | OAT probe LO | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 36 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 37 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 38 | 20 | ASSIGNED | Ice light RH ctl | 2025-11-18 |
| J214/P214 | RH wing root pressure vessel feedthrough | 39 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 40 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 41 | 20 | SPARE |   | 2023-04-06 |
| J214/P214 | RH wing root pressure vessel feedthrough | 42 | 20 | SPARE |   | 2023-04-06 |

## Mod\_stock\_15JUN2026.xlsx

[Open the file](inputs/Mod_stock_15JUN2026.xlsx) · Excel workbook, 9 KB

**Sheet: Mod stock**

| Mod shop stock, export 15 Jun 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Bin | Part number | Description | Rating / notes | On hand | Unit |
| W-01 | M22759/16-22-9 | Wire, tinned copper, 600 V, white | 150 C | 1850 | ft |
| W-02 | M22759/16-20-9 | Wire, tinned copper, 600 V, white | 150 C | 1200 | ft |
| W-03 | M22759/16-18-9 | Wire, tinned copper, 600 V, white | 150 C | 640 | ft |
| W-04 | M22759/16-16-9 | Wire, tinned copper, 600 V, white | 150 C | 410 | ft |
| W-05 | M22759/16-14-9 | Wire, tinned copper, 600 V, white | 150 C | 220 | ft |
| W-06 | M22759/16-12-9 | Wire, tinned copper, 600 V, white | 150 C | 165 | ft |
| W-07 | M22759/16-10-9 | Wire, tinned copper, 600 V, white | 150 C | 120 | ft |
| W-08 | M22759/16-8-9 | Wire, tinned copper, 600 V, white | 150 C | 60 | ft |
| W-11 | M27500-22TG2T14 | Cable, 2 cond, 22 AWG, shielded, jacketed | WHT, WHT/BLU | 900 | ft |
| W-12 | M27500-22TG3T14 | Cable, 3 cond, 22 AWG, shielded, jacketed | WHT, WHT/BLU, WHT/ORN | 350 | ft |
| W-13 | M27500-20TG2T14 | Cable, 2 cond, 20 AWG, shielded, jacketed |   | 180 | ft |
| B-01 | MS26574-2 | Circuit breaker, push-pull, trip free | 2 A | 6 | ea |
| B-02 | MS26574-3 | Circuit breaker, push-pull, trip free | 3 A | 6 | ea |
| B-03 | MS26574-5 | Circuit breaker, push-pull, trip free | 5 A | 8 | ea |
| B-04 | MS26574-7.5 | Circuit breaker, push-pull, trip free | 7.5 A | 5 | ea |
| B-05 | MS26574-10 | Circuit breaker, push-pull, trip free | 10 A | 5 | ea |
| B-06 | MS26574-15 | Circuit breaker, push-pull, trip free | 15 A | 4 | ea |
| B-07 | MS26574-20 | Circuit breaker, push-pull, trip free | 20 A | 2 | ea |
| B-08 | MS26574-25 | Circuit breaker, push-pull, trip free | 25 A | 2 | ea |
| R-01 | SR410-28D | Relay, hermetic, 4PDT, 28 VDC coil 160 ohm | Contacts: 10 A resistive, 8 A inductive, 4 A motor. #6 studs. No coil suppression | 3 | ea |
| R-02 | SR225-28D | Relay, hermetic, DPDT, 28 VDC coil 290 ohm | Contacts: 5 A resistive, 3 A inductive, 2 A motor. Solder hook. No coil suppression | 4 | ea |
| R-03 | CT50-28D | Contactor, SPST NO, 28 VDC coil 40 ohm | Contacts: 50 A resistive. 1/4-28 studs. No auxiliary contacts | 2 | ea |
| R-11 | 1N5614 | Diode, rectifier, 200 V, 1 A | Axial | 40 | ea |
| R-12 | DA-6 | Diode mounting kit, #6 ring terminals | For relay studs | 10 | ea |
| C-01 | M39029/5-115 | Contact, socket, size 20 | 20 to 24 AWG | 60 | ea |
| C-02 | M39029/4-110 | Contact, pin, size 20 | 20 to 24 AWG | 80 | ea |
| C-03 | M39029/5-116 | Contact, socket, size 16 | 16 to 20 AWG | 25 | ea |
| C-04 | M39029/4-111 | Contact, pin, size 16 | 16 to 20 AWG | 30 | ea |
| C-05 | M39029/5-118 | Contact, socket, size 12 | 12 to 14 AWG | 6 | ea |
| C-06 | M39029/4-113 | Contact, pin, size 12 | 12 to 14 AWG | 6 | ea |
| C-10 | 620-9001 | Backshell, PCD-62, straight | Lumitra kit | 1 | ea |
| C-11 | 620-9002 | Backshell, PCD-62, 90 degree | Lumitra kit | 1 | ea |
| C-12 | DC-37S kit | Connector, D-sub, 37 position, with metal backshell | For DAU-410 J2 | 2 | ea |
| S-01 | M81824/1-1 | Splice, crimp, sealed, red | 26 to 20 AWG | 150 | ea |
| S-02 | M81824/1-2 | Splice, crimp, sealed, blue | 20 to 16 AWG | 120 | ea |
| S-03 | M81824/1-3 | Splice, crimp, sealed, yellow | 16 to 12 AWG | 60 | ea |
| S-04 | M83519/2-8 | Shield terminator with lead, 22 AWG | Solder sleeve | 90 | ea |
| S-05 | MS25036-149 | Terminal, ring, #6, 22 to 18 AWG |   | 200 | ea |
| S-06 | MS25036-153 | Terminal, ring, #10, 16 to 14 AWG |   | 120 | ea |
| S-07 | MS25036-156 | Terminal, ring, #10, 12 to 10 AWG |   | 70 | ea |
| S-08 | MS25036-106 | Terminal, ring, #6, 12 to 10 AWG |   | 40 | ea |
| H-01 | AN525-832R10 | Screw, washer head, #8-32 |   | 100 | ea |
| H-02 | MS21059L08 | Nut plate, floating, #8-32 |   | 60 | ea |
| H-03 | 2024-T3 .063 | Sheet, 12 x 12 in | For blank plates | 4 | ea |

## N284SQ\_RH\_panel\_existing.dxf

[Open the file](inputs/N284SQ_RH_panel_existing.dxf) · CAD drawing (DXF), 69 KB

```
Drawing with 82 objects on the layers 0, Defpoints, BORDER, TITLE, EQPT-EXIST, EQPT-NEW, WIRE-EXIST, WIRE-NEW, TEXT, DIM, PANEL-EXIST, PANEL-CUT, HIDDEN, CENTER
Text in the drawing:
BLANK PLATE A
.063 2024-T3
BLANK PLATE B
.063 2024-T3
BLANK PLATE C
.063 2024-T3
ALTIMETER
AIRSPEED
VERT SPEED
TURN COORD
CLOCK
SUCTION
CABIN ALT
HOUR METER
EVAP DUCT (BEHIND)
STANDBY COMPASS
X -3.20  Y 14.60 (CARD CENTER, PROJECTED)
DATUM 0,0
N284SQ RH INSTRUMENT PANEL - EXISTING, VIEW LOOKING FORWARD
UNITS INCHES, DRAWN 1:1. TRACED FROM SURVEY 09 JUN 2026, T. LANE
DEPTHS BEHIND PANEL: SEE SURVEY REPORT SR-2614
```

## N284SQ\_existing\_interconnect\_SAA-1907-04.dxf

[Open the file](inputs/N284SQ_existing_interconnect_SAA-1907-04.dxf) · CAD drawing (DXF), 146 KB

```
Drawing with 269 objects on the layers 0, Defpoints, BORDER, TITLE, EQPT-EXIST, EQPT-NEW, WIRE-EXIST, WIRE-NEW, TEXT, DIM, PANEL-EXIST, PANEL-CUT, HIDDEN, CENTER
Text in the drawing:
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SHEYENNE ATMOSPHERIC AVIATION, INC.
FARGO, ND
TITLE
EXISTING INTERCONNECT - DATA SOURCES
DRAWN
RKS
CHECKED
PLR
APPROVED
D. HARPER
DATE
14 NOV 2023
DWG NO.
SAA-1907-04
REV
D
SIZE
D
SCALE
NONE
SHEET
1 OF 2
U21 AIR DATA COMPUTER
NORVANE ADC-26   P21
429 OUT 1 A
12
429 OUT 1 B
13
429 OUT 2 A
31
429 OUT 2 B
32
U24 AHRS
NORVANE AHR-75   P24
429 OUT 1 A
8
429 OUT 1 B
9
429 OUT 2 A (SPARE)
27
429 OUT 2 B (SPARE)
28
U30 GPS NAVIGATOR
TESSALY NV-450   P30
429 OUT 1 A
14
429 OUT 1 B
15
429 OUT 2 A (SPARE)
33
429 OUT 2 B (SPARE)
34
TIME MARK OUT (SPARE)
40
TIME MARK RTN (SPARE)
41
U40 TRANSPONDER 1
P40
429 ALT IN A
17
429 ALT IN B
18
U42 ALT PRESELECT
P42
429 IN A
5
429 IN B
6
U26 EHSI
P26
429 ADC IN A
22
429 ADC IN B
23
429 GPS IN A
26
429 GPS IN B
27
429 AHRS IN A
30
429 AHRS IN B
31
U50 AUTOPILOT CMPTR
P50
429 ADC IN A
8
429 ADC IN B
9
429 AHRS IN A
12
429 AHRS IN B
13
D201A22 / B
SP101/SP102
D202A22 / B
D210A22 / B
SP105/SP106
D220A22 / B
SP111/SP112
OUTPUT PORT DATA (FROM UNIT MANUALS)
UNIT / PORT
SPEED
FORMAT
LABELS TRANSMITTED (OCTAL)
U21 OUT 1
12.5 kb/s
ARINC 429
203 204 206 210 211 213
U21 OUT 2
100 kb/s
ARINC 429
203 204 206 207 210
U24 OUT 1
100 kb/s
ARINC 429
320 324 325 340
U24 OUT 2
100 kb/s
ARINC 429
326 327 330 331 332 333
U30 OUT 1
12.5 kb/s
ARINC 429
150 260 310 311 312 313
U30 OUT 2
100 kb/s
ARINC 429
074 075 113 303 304 305
U30 TIME MARK
1 Hz
5V TTL
RISING EDGE ON UTC SECOND, RTN P30-41
NOTES
1. PINS MARKED A ARE ARINC 429 LINE A (HI), B LINE B (LO).
2. SHIELDS AND SHIELD GROUNDS OMITTED FOR CLARITY.
3. SPLICES SP101 - SP112 ARE IN THE NOSE AVIONICS BAY, LH SHELF, ACCESSIBLE.
4. WIRE M27500-22 TWISTED SHIELDED PAIR EXCEPT AS NOTED.
5. U21 OUT 1 AND OUT 2, U24 OUT 1 AND U30 OUT 1 RATED 20 RECEIVERS EACH.
REV
DESCRIPTION
DATE
A
INITIAL ISSUE
02 MAY 2019
B
ADDED U24 OUT 1 TO AUTOPILOT
11 SEP 2020
C
GPS REPLACED, WAS NV-300
08 MAR 2022
D
REDRAWN, LABEL TABLE ADDED
14 NOV 2023
```

## N284SQ\_existing\_interconnect\_SAA-1907-04.pdf

[Open the file](inputs/N284SQ_existing_interconnect_SAA-1907-04.pdf) · PDF, 681 KB

2 drawn or scanned pages (681 KB).

## PCD-62\_installation\_data.pdf

[Open the file](inputs/PCD-62_installation_data.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
LUMITRA DISPLAY SYSTEMS
62-IM-003 Rev E
Export classification EAR99. Subject to change without notice.
Page 1
PCD-62 Cockpit Display
Installation Data
Document 62-IM-003 Rev E, 21 January 2025. Extract: sections 2, 3 and 5. P/N 620-1100-01 (landscape).
2.1 General data
Item
Value
Input power
28 VDC nominal, 18 to 32 VDC
Current, full brightness
1.3 A continuous at 28 VDC, 1.9 A for 80 ms at switch-on
Weight
3.4 lb
Cooling
Convection. Keep 0.50 in free air behind the rear face and behind any fitted backshell
Environmental
DO-160G. Temperature A2, vibration S-M, RF susceptibility T
Magnetic effect
DO-160G Section 15 Category Z. Compass safe distance 0.42 m, from the nearest surface of the unit
case
Orientation
Landscape only. Tilt up to 12 degrees
2.2 Outline
6.25 BEZEL
4.50
FRONT
PANEL FRONT FACE
5.10
4.05
SIDE
J1
Case width 5.30 (not shown). Case is centered on the bezel. J1 is centered on the rear face. All dimensions in inches.

--- page 2 of 2 ---
LUMITRA DISPLAY SYSTEMS
62-IM-003 Rev E
Export classification EAR99. Subject to change without notice.
Page 2
2.3 Panel cutout (rear-mount nut plates, 4 places)
5.36 +.03/-.00
4.10 +.03/-.00
5.86
3.50
Four holes dia .177 for #8-32. Cutout corner radius .12 max. Cutout and hole pattern are centered on the bezel.
2.4 Mated connector, projection aft of case (measured from case rear face)
Backshell
Projection
Notes
Straight, 620-9001
2.05 in
To end of strain relief, harness exits straight aft
90 degree, 620-9002
1.45 in
Harness exits up, down, left or right. Set at assembly
Connector J1: 26-position high density D-sub receptacle, size 22D contacts, accepts 22 to 28 AWG. Pins 1 and 14
each carry up to 5 A.
3.1 J1 pin assignments
Pin
Signal
Description
1
+28V IN
Primary power
14
PWR RTN
Power return. Isolated from case. Return to aircraft ground at the panel
2
CHASSIS
Bond to case
5
TXD
RS-232 output to host, 38.4 kb/s
6
RXD
RS-232 input from host
7
SIG GND
RS-232 reference
9
OUT 1
Discrete output, open collector to PWR RTN. Soft key HTR. 250 mA sink max, 40 V max, not
protected against inductive transients
10
OUT 2
As OUT 1. Soft key SPARE
11
IN 1
Discrete input. HTR ON annunciator, 18 V or more = on. 2 mA
12
IN 2
Discrete input, spare
18
DIM IN
Panel lighting bus, 0 to 28 VDC
19
DIM RTN
Lighting return
Others
N/C
Make no connection
5.4 HTR soft key
OUT 1 is off at power-up and returns to off on loss of power or a host link fault lasting longer than 10 seconds. The soft
key toggles the output. The state shown is the state of IN 1, not of OUT 1.
```

## SAA\_D-size\_titleblock.dxf

[Open the file](inputs/SAA_D-size_titleblock.dxf) · CAD drawing (DXF), 63 KB

```
Drawing with 55 objects on the layers 0, Defpoints, BORDER, TITLE, EQPT-EXIST, EQPT-NEW, WIRE-EXIST, WIRE-NEW, TEXT, DIM, PANEL-EXIST, PANEL-CUT, HIDDEN, CENTER
Text in the drawing:
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
SHEYENNE ATMOSPHERIC AVIATION, INC.
FARGO, ND
TITLE
(TITLE)
DRAWN
(INITIALS)
CHECKED

APPROVED

DATE
(DATE)
DWG NO.
SAA-XXXX-XX
REV
-
SIZE
D
SCALE
NONE
SHEET
X OF X
```

## SR-2614\_aircraft\_survey.docx

[Open the file](inputs/SR-2614_aircraft_survey.docx) · Word document, 69 KB

Aircraft: Beech B200, N284SQ, S/N BB-1487  
Project: 2614, cloud probe installation  
Surveyed: 9 to 11 June 2026, Hangar 2, Fargo  
By: Timothy Lane

#### 1. What I looked at

RH instrument panel, relay shelf, mission rack, RH wing root and the RH outboard hard point. Interior panels were off for the phase inspection so I could get a string through every run. The panel itself is traced in N284SQ_RH_panel_existing.dxf, inches, datum at the lower left corner of the RH panel, X to the right, Y up.

#### 2. RH instrument panel

##### 2.1 Standby compass

Compass is on the windshield center post. The card center is 3.20 left of the datum, 14.60 above it and 5.50 forward of the panel front face.

(picture)

Figure 1. Section looking inboard, not to scale.

##### 2.2 Depth behind the panel

Measured from the panel front face to the first obstruction, with a depth rod, at the blank plates left from the old radar and seeding panels. The plates are screwed on and can be replaced or cut.

| **Blank plate**      | **Size (W x H)**    | **Usable depth** | **Obstruction**             |
|----------------------|---------------------|------------------|-----------------------------|
| A                    | 6.70 x 5.10         | 9.50             | Glareshield bracket         |
| B, X less than 17.00 | 9.20 x 5.70 overall | 7.10             | Control column support tube |
| B, X 17.00 and over  |                     | 5.40             | Evaporator duct             |
| C                    | 6.75 x 5.10         | 5.40             | Evaporator duct             |

Duct edge is the dashed line on the tracing. Duct is bonded to the firewall shelf and is not coming out without pulling the evaporator.

#### 3. Wire run lengths

String lengths along existing clamp lines, service loops included. Feet.

| **From**                 | **To**                      | **Length** |
|--------------------------|-----------------------------|------------|
| Mission CB panel         | Relay shelf                 | 4          |
| Relay shelf              | J214, RH wing root          | 15         |
| J214, RH wing root       | RH outboard pylon           | 27         |
| Mission CB panel         | Mission rack                | 14         |
| Mission rack             | J214, RH wing root          | 17         |
| Mission rack             | Relay shelf                 | 11         |
| Mission CB panel         | RH instrument panel         | 31         |
| Mission rack             | RH instrument panel         | 24         |
| Relay shelf              | RH instrument panel         | 27         |
| Mission rack             | Nose avionics bay, LH shelf | 29         |
| Nose avionics bay: shelf | Any unit in bay             | 3          |

There is no direct run from the CB panel to J214. Everything for the wing goes past the relay shelf.

#### 4. Grounds

| **Ground** | **Where**                                                                                                                                       | **Condition**                            |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| GB-1       | Behind RH panel, 2 ft from any blank plate                                                                                                      | 6 positions open                         |
| GB-3       | Mission rack, 2 ft from DAU shelf                                                                                                               | 5 positions open                         |
| GS-7       | RH wing, pylon rib, 2 ft from pylon connectors. \#10 stud on bonded aluminum structure, 1.1 milliohm to the airframe ground stud at the battery | 1 terminal on it now (recognition light) |
| GS-9       | Relay shelf                                                                                                                                     | 2 terminals on it now                    |

#### 5. Wing root feedthrough J214

Hermetic, 42 contacts. I checked it against the pin list. All spares marked on the list are empty both sides except as follows. Contact 31 is recessed and will not lock on the outboard side. It has to be treated as dead until the feedthrough is changed, and that is a pressure check and a 14-week lead.

Backshell on both sides is metal and bonded, with room for shield leads. The wing run follows the landing light bundle for the first 9 ft and then has its own clamps.

#### 6. Relay shelf

K14 and K22 are both here. There is open space for up to two more relays of the SR410 size, hole pattern already in the shelf. Diode kits fit on the studs. The spare pole on K14 is clean, continuity checked.

#### 7. Other

- Earl Abebe flies most of the trips on this airplane. He says the rack operator shuts the aerosol pump down before they go into cloud because the inlet takes in water. There is no checklist item for it.

- TB-5 terminal 3 reads 0 to 28 V with the panel lights knob.

- The old probe wiring in the wing was removed in 2023. Clamps are still there.

- Mission CB panel: positions M8 to M15 are open behind the plugs and the bus bar is drilled.
