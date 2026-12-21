# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DXF/SMR-P4-E01.dxf

[Open the file](output/DXF/SMR-P4-E01.dxf) · CAD drawing (DXF), 78 KB

```
Drawing with 181 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
INDEX, SYMBOLS, READ FIRST
HOW TO READ THIS SET
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E01
SHEET 1 OF 13
DATE  12/12/2026
REVISION  0
DRAWING INDEX
SMR-P4-E01
INDEX, SYMBOLS, READ FIRST
SMR-P4-E02
POWER: SUPPLY, MOTORS, TRANSFORMER
SMR-P4-E03
POWER: PLATEN HEATERS
SMR-P4-E04
CONTROL: E-STOP AND PUMPS
SMR-P4-E05
CONTROL: TWO-HAND CLOSE
SMR-P4-E06
CONTROL: TABLE UP AND CLAMP
SMR-P4-E07
CONTROL: CURE TIMER AND BUMP
SMR-P4-E08
CONTROL: OPEN, TABLE DOWN
SMR-P4-E09
CONTROL: PLATEN HEAT, HOOD FAN, SPARES
SMR-P4-E10
RELAY AND TIMER SOCKETS
SMR-P4-E11
TERMINAL STRIPS TB1 AND TB2
SMR-P4-E12
CONTROL WIRE LIST
SMR-P4-E13
SEQUENCE CHART
HOW THESE ARE DRAWN
1.
Drawn as the press is wired on the survey dates, faults and changes included. Nothing
has been corrected or redesigned.
2.
Shown with power off, table all the way down, front gate up, pump stopped, no
pressure, oil cool, buttons out. LS1 is held by the table in this position: its N.O. contact
(3-4) is drawn held closed and its N.C. contact (1-2) held open.
3.
Line numbers start with the sheet number. 503 is on sheet 5. "COIL 503" under a
contact is where its coil is. The list beside each coil is where its contacts are.
4.
A wire number in a box lands on terminal strip TB1 (or TB2 for 70 and 71) at the
terminal of that same number. A number with no box does not go to a strip.
5.
A dot is a connection. Lines that cross with no dot do not connect.
6.
Small figures under the wire at each device are its terminals. On relays CR1-CR9 and
timers TR1, TR2 they are the 11-pin socket pin numbers.
7.
Where things are: PB1-PB6, SS2, PL1-PL4 on the operator station; TC1, TC2 on its
door. LS, PS, TS and SOL on the press frame, wired through box JB1. Heaters in
boxes HJB-U and HJB-L. All the rest is in the panel.
8.
Control wire is 16 AWG red, except: wires 1 and 20 are 14 red, common 2 is 14 white,
70 and 71 are 14 yellow. Sheet 12 gives gauge and color run by run.
9.
A wire that had no marker on it is called out NO TAG and is given the number of the
circuit it was found on.
SYMBOLS
RELAY OR STARTER CONTACT, N.O.
SAME, N.C. (ALSO OVERLOAD CONTACT)
RELAY, TIMER, STARTER OR CONTACTOR COIL
N.O., CLOSES AFTER SET TIME
N.C., OPENS AFTER SET TIME
PUSHBUTTON, N.O.
PUSHBUTTON, N.C.
MUSHROOM OR PALM BUTTON, N.O.
MUSHROOM OR PALM BUTTON, N.C.
SELECTOR SWITCH, CLOSED IN ON
LIMIT SWITCH, N.O.
LIMIT SWITCH, N.O. HELD CLOSED
LIMIT SWITCH, N.C.
LIMIT SWITCH, N.C. HELD OPEN
PRESSURE SWITCH, N.O.
PRESSURE SWITCH, N.C.
THERMOSTAT, OPENS ON RISE
SYMBOLS, CONTINUED
PILOT LIGHT (LETTER = COLOR)
VALVE SOLENOID
CONTROLLER SUPPLY, L AND N
FUSE
DISCONNECT SWITCH POLE
OVERLOAD HEATER
JUMPER WIRE BETWEEN TERMINALS
TERMINAL
SEE READ FIRST, THIS SHEET
1
READ FIRST
(same numbers in red triangles on the sheets)
1
E-STOP AND PUMP STOP DO NOT DROP THE CLAMP CIRCUIT. LINE 601
CR6 pin 1 is on wire 1, ahead of the E-stop relay. The 1987 print had it on wire 20. Once LS2 has tripped,
CR3 seals on live power, so SOL A can stay energized with the E-stop pushed, and the table drives up by
itself when the pump is restarted. Survey note said "prob 20"; readings R16 and R33-R38 prove it is wire 1.
Do not carry this into the PLC.
2
GATE SWITCH LS3 IS JUMPED OUT. LINES 503, 504
Blue 14 AWG jumper, no tag, TB1-23 to TB1-26. The table will close with the gate up. Even without the
jumper, LS3 is only in the circuit until LS2 trips.
3
BUMP TIMER TR2 IS SET TO FUNCTION B. LINES 705, 706
Switch 1 is ON, so the contacts transfer as soon as the timer is powered: the bump starts when pressure is
reached. The setup sheet calls for a 12 sec wait first. That is function A, switch 1 OFF.
4
OUTSIDE POWER IN THE PANEL. LINE 906
TB2-70 and 71, yellow wires, are fed from the EF-2 hood fan starter. Measured 118 V with DS1 locked out.
Lock out EF-2 as well before touching CR9 or TB2.
5
LOWER PLATEN HAS ONE LEG OPEN. LINE 302
4T2 to 4T3 reads 153.7 ohms; a good leg set reads 51.2. Leg E9-E10 is open, so the platen has 6 kW of its
9 kW.
6
TWO DIFFERENT WIRES ARE TAGGED 42. LINES 704, 706
TR1 pin 8 to PL3-1 is marked 42 but is not the 42 at TB1. They read 2.48k ohms apart. It is called 42A here.
Retag it before landing anything by number.
7
PUMP STARTER LOOKS ONE SIZE SMALL. LINE 201
1M is recorded as NEMA size 1, normally rated 10 HP at 460 V. M1 is 15 HP, which calls for size 2. Check
the starter nameplate.
8
CR7 CONTACT IS ON PIN 3. LINE 702
Survey rows 60 and 62 say pin 4; the socket sketch says pin 3. Readings R20 and R21 only fit pin 3. Drawn
on pin 3.
```

## DXF/SMR-P4-E02.dxf

[Open the file](output/DXF/SMR-P4-E02.dxf) · CAD drawing (DXF), 90 KB

```
Drawing with 297 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
POWER: SUPPLY, MOTORS, TRANSFORMER
480 V NOMINAL, 3 PHASE, 60 HZ.  120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E02
SHEET 2 OF 13
DATE  12/12/2026
REVISION  0
201
PLANT FEED, BUS PLUG 4B
480 V NOMINAL, 3 PH, 60 HZ.  6 AWG BLK
PH 1
L1
PH 2
L2
PH 3
L3
BUS, NO TAG
MAIN DISCONNECT, 60 A
CASE TO GND1
60 A CLASS J TD
1L1
1
1L2
2
1L3
3
PDB1
PDB1, CONTINUED ON SMR-P4-E03
1L1
1L2
1L3
40 A CLASS RK5 TD
COIL 403
2L1
1T1
T1
2L2
1T2
T2
2L3
1T3
T3
M1
HYDRAULIC PUMP MOTOR
FRAME TO GND1
15 HP, 3 PH, 60 HZ
230/460 V, 42/21 A
1765 RPM, SF 1.15, 254T
9 LEAD, JOINED FOR 460 V
1M: NEMA SIZE 1
1OL: 3 HEATERS, HAND RESET
8 AWG
7
202
3 A CLASS CC TD
COIL 405
3L1
2T1
T1
3L2
2T2
T2
3L3
2T3
T3
M2
OIL COOLER PUMP MOTOR
FRAME TO GND1
1/2 HP, 3 PH, 60 HZ
230/460 V, 2.2/1.1 A
1725 RPM
2M: NEMA SIZE 00
2OL: HAND RESET
14 AWG
203
5 A CLASS CC TD, 14 AWG
6L1
6L2
LINK
H1
H2
H3
H4
X1
X2
T1
CONTROL TRANSFORMER, 1 KVA
240X480 - 120 V, 60 HZ
LINKED H2-H3 FOR 480 V
X1
10 A 250 V MIDGET
1
120 V HOT, WIRE 1
TO LINES 401, 601, 901
2
GROUNDED COMMON, WIRE 2
TO RIGHT RAIL, SHEETS 4-9
BONDED AT GND1 BAR, 14 WHT
GROUND BAR GND1
DS1 CASE
8 GRN
M1 FRAME
10 GRN
M2 FRAME
14 GRN
PRESS FRAME LUG
8 GRN
HJB-U LUG
12 GRN
HJB-L LUG
12 GRN
T1-X2, WIRE 2
14 WHT
NOTES
1.
All power wire is black. DS1 to FU1-FU3 is bus, not numbered. Fuse ends: LINE is the PDB1 side (DS1 side for FU1-FU3), LOAD is the other.
2.
Wiring from the 1M contacts to the 1OL heaters is inside the starter. Terminals T1-T3 of 1M are at the bottom of 1OL. Same for 2M and 2OL.
3.
The survey does not give a heater count for 2OL. Three are drawn.
4.
480 V is taken from the T1 link and the 460 V motor connections. Line voltage was not recorded in the survey.
```

## DXF/SMR-P4-E03.dxf

[Open the file](output/DXF/SMR-P4-E03.dxf) · CAD drawing (DXF), 72 KB

```
Drawing with 236 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
POWER: PLATEN HEATERS
480 V, 3 PHASE, DELTA.  ALL ELEMENTS 1500 W, 240 V
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E03
SHEET 3 OF 13
DATE  12/12/2026
REVISION  0
FROM PDB1, SMR-P4-E02
1
2
3
301
1L1
4L1
1L2
4L2
1L3
4L3
15 A CLASS CC
12 AWG
COIL 903
3P 30 A RESISTIVE
3T1
3T2
3T3
3T1
3T2
3T3
E1
a
b
E2
a
b
E3
a
b
E4
a
b
E5
a
b
E6
a
b
BOX HJB-U AND PLATEN
UPPER PLATEN HEAT
OHMS AT BOTTOM OF HC1

READ
IF ALL GOOD
3T1-3T2
51.2
51.2
3T2-3T3
51.3
51.2
3T3-3T1
51.1
51.2
ALL THREE LEGS GOOD. 9 KW, 10.8 A
302
1L1
5L1
1L2
5L2
1L3
5L3
15 A CLASS CC
12 AWG
COIL 905
3P 30 A RESISTIVE
4T1
4T2
4T3
4T1
4T2
4T3
E7
a
b
E8
a
b
E9
a
b
E10
a
b
E11
a
b
E12
a
b
BOX HJB-L AND PLATEN
LOWER PLATEN HEAT
OHMS AT BOTTOM OF HC2

READ
IF ALL GOOD
4T1-4T2
76.8
51.2
4T2-4T3
153.7
51.2
4T3-4T1
76.9
51.2
LEG E9-E10 IS OPEN. 6 KW, NOT 9 KW
5
THIS LEG READS OPEN
Each leg is two elements in series with a nickel link: 2 x 38.4 = 76.8
ohms, 3 kW at 480 V. With all three legs good, any two terminals read
51.2 ohms. With one leg open, the open pair reads 153.6 and the other
two read 76.8. That is the lower platen. The break is in E9, E10, their link
or their leads. The survey cannot say which.
NOTES
1.
Leads from the HJB terminals to the elements are 12 AWG high-temperature, not numbered. Nickel link between the two elements of each leg.
2.
HC1 and HC2 to the heater boxes is 12 AWG black, high-temperature wire from the box in.
3.
HJB-U and HJB-L each have a ground lug to GND1, 12 GRN. See SMR-P4-E02.
```

## DXF/SMR-P4-E04.dxf

[Open the file](output/DXF/SMR-P4-E04.dxf) · CAD drawing (DXF), 71 KB

```
Drawing with 175 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: E-STOP AND PUMPS
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E04
SHEET 4 OF 13
DATE  12/12/2026
REVISION  0
1
2
FROM FU18, LINE 203
COMMON, FROM T1-X2
401
W
CONTROL POWER LIGHT
WHITE
402
EMERGENCY STOP
MAINTAINED, PULL TO RELEASE
3
E-STOP RELAY
CONTACTS: N.O. 403
403
COIL 402
10
OIL TANK
OPENS AT 140 F
11
PUMP STOP
12
PUMP START
14
13
HAND RESET
PUMP MOTOR STARTER
CONTACTS: N.O. 404, 405   POWER 201
404
COIL 403
SEAL AROUND PUMP START
405
COIL 403
20
16
HAND RESET
OIL COOLER PUMP STARTER
CONTACTS: POWER 202
406
G
PUMP ON LIGHT
GREEN
407
20
WIRE 20, LIVE WHEN THE PUMP STARTER IS IN.  TO LINES 501, 801
WIRE 1, LIVE WHENEVER DS1 IS ON.  TO LINES 601, 901
NOTES
1.
Wire 20 is dead when the pump starter is out: E-stop, PUMP STOP, hot oil (TS1), 1OL tripped, or after a power loss. PUMP START is needed to get
it back.
2.
Wire 1 is not switched by the E-stop. The clamp and cure circuits (line 601 on) and the heat circuit (line 901 on) are fed from it. See flag 1 on
SMR-P4-E01.
3.
All pilot lights are transformer type, 120 V.
```

## DXF/SMR-P4-E05.dxf

[Open the file](output/DXF/SMR-P4-E05.dxf) · CAD drawing (DXF), 66 KB

```
Drawing with 158 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: TWO-HAND CLOSE
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E05
SHEET 5 OF 13
DATE  12/12/2026
REVISION  0
20
2
LIVE WITH PUMP RUNNING, FROM LINE 407
COMMON
501
TABLE ALL THE WAY DOWN
N.O., HELD CLOSED
28
LEFT CLOSE
BUTTON
24
RIGHT CLOSE
BUTTON
25
COIL 503
27
RE-ARM
PICKS UP WITH TABLE DOWN AND BOTH
BUTTONS LET GO
CONTACTS: N.O. 502, 503
502
COIL 501
25
PIN 7 WIRE HAS NO TAG
SEAL AROUND LS1 AND BUTTONS
503
LEFT CLOSE
BUTTON
21
RIGHT CLOSE
BUTTON
22
COIL 501
23
FRONT GATE DOWN
26
COIL 603
29
CLOSE
HOLDS ONLY WHILE BOTH BUTTONS ARE HELD
CONTACTS: N.O. 504, 601   N.C. 501
504
COIL 503
14 BLU, NO TAG. GOES AROUND LS3,
SO THE GATE SWITCH DOES NOTHING
2
CR2 SEAL, AND GATE SWITCH JUMPER
NOTES
1.
CR5 has to be in before CR2 can pick up. CR2 then drops CR5 and seals itself at line 504. If either button is let go before LS2 trips, CR2 drops, the
table stops where it is, and it will not close again until it has been all the way down (LS1).
2.
When LS2 trips, CR3 picks up and its contact at line 503 drops CR2. From there the buttons and the gate switch have no effect.
3.
LS3 is drawn with the gate up. The survey was made with the gate up and TB1-23 to TB1-26 read 0.1 ohm.
```

## DXF/SMR-P4-E06.dxf

[Open the file](output/DXF/SMR-P4-E06.dxf) · CAD drawing (DXF), 62 KB

```
Drawing with 155 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: TABLE UP AND CLAMP
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E06
SHEET 6 OF 13
DATE  12/12/2026
REVISION  0
1
2
LIVE WITH DS1 ON, FROM LINE 203. NOT SWITCHED BY THE E-STOP
COMMON
601
COIL 801
1
PIN 1 WIRE IS 14 RED, NO TAG.
RINGS OUT TO WIRE 1, NOT 20
30
COIL 503
33
33 TO LINE 702
COIL 706
34
34 TO LINE 701
OPENS AT 2200 PSI
RECLOSES ABOUT 2000
35
TABLE UP
MAIN VALVE V1, END A, TO RAM BOTTOM
602
COIL 603
OPENS 1/4 IN.
BEFORE CLOSED
36
FAST APPROACH
VALVE V2. OFF FOR THE LAST 1/4 IN.
603
CLOSES 1/4 IN.
BEFORE CLOSED
32
CLAMP
STAYS IN UNTIL CR6 PICKS UP OR
DS1 IS TURNED OFF
CONTACTS: N.O. 602, 604   N.C. 503
604
COIL 603
32
CR3 SEAL
NOTES
1.
Wire 30 is live from wire 1 whenever DS1 is on and CR6 is out. Once CR3 is in, the E-stop, PUMP STOP, hot oil or a tripped overload stops the
pump but leaves CR3 in, and SOL A stays on or comes back on as soon as pressure is below PS1.
2.
PS1 is one SPDT switch. C-NC is here, C-NO is at line 701. Both use terminal C, wire 34.
3.
V1 is spring centered with pump flow to tank in center. With neither SOL A nor SOL B on, pilot check CV1 (no wires) holds the table.
```

## DXF/SMR-P4-E07.dxf

[Open the file](output/DXF/SMR-P4-E07.dxf) · CAD drawing (DXF), 70 KB

```
Drawing with 179 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: CURE TIMER AND BUMP
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E07
SHEET 7 OF 13
DATE  12/12/2026
REVISION  0
2
COMMON
701
34 FROM LINE 601
34
CLOSES AT 2200 PSI
38
PRESSURE REACHED
CONTACTS: N.O. 702
702
33 FROM LINE 601
33
COIL 701
8
CR7 SEAL
HOLDS WIRE 38 THROUGH BUMP AND CURE
703
38
CURE TIMER, 8 MIN
FUNCTION A, 10 MIN RANGE, DIAL 8.0
CONTACTS: N.O. 802   N.C. 704
704
OPENS WHEN
CURE TIME IS UP
42A
6
TAGGED 42 ON THE WIRE
A
CURE TIMING LIGHT
AMBER, NO LEGEND PLATE
705
COIL 707
41
BUMP TIMER, 12 SEC
SET TO FUNCTION B, 30 SEC RANGE, DIAL 12
CONTACTS: N.O. 706
706
CLOSES AT ONCE WHEN TR2 IS
POWERED, OPENS AFTER 12 SEC
3
42
BUMP, TABLE DOWN
CONTACTS: N.O. 707, 805   N.C. 601
707
COIL 706
44
OPENS 1 IN. BEFORE CLOSED,
RECLOSES WHEN TABLE HAS DROPPED
43
BUMP DONE
ENDS THE BUMP, ALLOWS ONLY ONE
CONTACTS: N.O. 708   N.C. 705
708
COIL 707
43
CR8 SEAL
NOTES
1.
Timer pins 2 and 10 are the supply. Taking supply away resets a timer. Pins 5 and 6 are not used on either one.
2.
All of this sheet is fed from wire 33, so from wire 1. It keeps running with the pump off. That is the March 2014 change that keeps the cure time
through a pump trip.
3.
TR2 function A would be a 12 sec delay, then bump. As set (B) there is no delay. LS4 normally ends the bump; the 12 sec ends it if LS4 does not.
```

## DXF/SMR-P4-E08.dxf

[Open the file](output/DXF/SMR-P4-E08.dxf) · CAD drawing (DXF), 52 KB

```
Drawing with 116 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: OPEN, TABLE DOWN
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E08
SHEET 8 OF 13
DATE  12/12/2026
REVISION  0
20
2
LIVE WITH PUMP RUNNING, FROM LINE 407
COMMON
801
TABLE ALL THE WAY DOWN
N.C., HELD OPEN
50
OPEN PRESS
51
OPEN
DROPS OUT WHEN TABLE IS ALL THE WAY DOWN
CONTACTS: N.O. 803, 804   N.C. 601
802
COIL 703
CLOSES WHEN CURE TIME IS UP
PIN 1 WIRE HAS NO TAG
CURE TIME UP
803
COIL 801
CR6 SEAL
804
COIL 801
52
TABLE DOWN
MAIN VALVE V1, END B, TO PULL-BACK
CYLINDERS
805
COIL 706
BUMP
NOTES
1.
LS1 1-2 is open only when the table is all the way down, so OPEN PRESS works anywhere above that with the pump running. It does nothing with
the pump off.
2.
CR6 at line 601 drops wire 30. That clears CR3, CR7, CR8 and both timers, and takes SOL A off.
3.
If the cure time runs out while the pump is off, TR1 stays timed out and the table comes down by itself when the pump is started.
```

## DXF/SMR-P4-E09.dxf

[Open the file](output/DXF/SMR-P4-E09.dxf) · CAD drawing (DXF), 66 KB

```
Drawing with 194 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: PLATEN HEAT, HOOD FAN, SPARES
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E09
SHEET 9 OF 13
DATE  12/12/2026
REVISION  0
1
2
LIVE WITH DS1 ON, FROM LINE 203
COMMON
901
HEAT OFF-ON
CLOSED IN ON
60
COIL 906
CLOSED WITH HOOD FAN ON
63
R
HEAT ON LIGHT
RED
902
UPPER PLATEN CONTROLLER SUPPLY
TYPE J THERMOCOUPLE
903
OUTPUT RELAY, CLOSES TO HEAT
61
UPPER PLATEN CONTACTOR
CONTACTS: POWER 301
904
LOWER PLATEN CONTROLLER SUPPLY
TYPE J THERMOCOUPLE. NEW OCT 2026
905
OUTPUT RELAY, CLOSES TO HEAT
62
LOWER PLATEN CONTACTOR
CONTACTS: POWER 302
906
EF-2 HOOD FAN STARTER
OWN DISCONNECT
LIVE WITH THE
FAN STARTER IN
7
70
TB2-70
8
71
TB2-71
70
71
4
CAUTION: 118 V WITH DS1 LOCKED OUT. LOCK OUT EF-2 TOO
HOOD FAN RUNNING RELAY. 14 YEL WIRE. CONTACTS: N.O. 901
NOT CONNECTED TO WIRE 1 OR WIRE 2
907
TB1-80
80
JB2, CAPPED
TB1-81
81
JB2, CAPPED
SPARE WIRES TO REAR BOX JB2, EMPTY. LEFT FROM A CHUTE THAT WAS REMOVED
NOTES
1.
The E-stop does not turn the heat off. SS2 or the hood fan does.
2.
The controllers have power only when SS2 is ON and the hood fan is running.
3.
Type J thermocouple leads were not traced in the survey and are not drawn.
```

## DXF/SMR-P4-E10.dxf

[Open the file](output/DXF/SMR-P4-E10.dxf) · CAD drawing (DXF), 71 KB

```
Drawing with 265 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
RELAY AND TIMER SOCKETS
WIRE NUMBER ON EACH SOCKET PIN
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E10
SHEET 10 OF 13
DATE  12/12/2026
REVISION  0
WHAT IS ON EACH PIN. A DASH IS AN EMPTY PIN. SHADED PINS HAVE A CORRECTION OR NO TAG, SEE BELOW
SOCKET
COIL
HOT
PIN 2
COIL
COMMON
PIN 10
POLE 1
COM
PIN 1
POLE 1
N.C.
PIN 4
POLE 1
N.O.
PIN 3
POLE 2
COM
PIN 6
POLE 2
N.C.
PIN 5
POLE 2
N.O.
PIN 7
POLE 3
COM
PIN 11
POLE 3
N.C.
PIN 8
POLE 3
N.O.
PIN 9
3
2
1
-
10
-
-
-
-
-
-
CR1
E-STOP
29
2
22
-
23
25
27
-
30
-
33
CR2
CLOSE
32
2
30
-
33
30
-
32
26
29
-
CR3
CLAMP
42
2
33
34
-
33
-
44
20
-
52
CR4
BUMP, TABLE DOWN
27
2
22
-
23
20
-
25
-
-
-
CR5
RE-ARM
51
2
1
30
-
50
-
51
20
-
52
CR6
OPEN
38
2
33
-
38
-
-
-
-
-
-
CR7
PRESSURE REACHED
43
2
38
41
-
33
-
43
-
-
-
CR8
BUMP DONE
70
71
60
-
63
-
-
-
-
-
-
CR9
HOOD FAN RUNNING
38
2
50
-
51
-
-
-
38
42A
-
TR1
CURE TIMER
41
2
33
-
42
-
-
-
-
-
-
TR2
BUMP TIMER
CORRECTIONS
CR5 pin 7: wire has no tag. Reads 0.2 ohm to TB1-25, and stays there with CR2 out and PB5 held. It is wire 25.
CR6 pin 1: wire has no tag. Reads 0.1 ohm to TB1-1 with CR6 in or out, and 326 ohms to TB1-20. It is wire 1.
CR7 pin 3: survey rows 60 and 62 say pin 4, the socket sketch says pin 3. On pin 4 the readings from TB1-38 to TB1-33
and TB1-34 would be near zero. They are 250 ohms. It is pin 3.
TR1 pin 1: wire has no tag. Reads 0.2 ohm to TB1-50. It is wire 50.
TR1 pin 8: tagged 42, shown as 42A. Goes to PL3-1 only.
TIMER SETTINGS AS FOUND (TYPE TMF-11)

FUNCTION SW 1 / 2 / 3
RANGE SW 4 / 5
DIAL
WHAT IT DOES
TR1
OFF / OFF / OFF = A
OFF / ON = 10 MIN
8.0
WAITS 8 MIN, THEN TRANSFERS
UNTIL SUPPLY IS REMOVED
TR2
ON / OFF / OFF = B
ON / OFF = 30 SEC
12
TRANSFERS AT ONCE, RETURNS
AFTER 12 SEC. SETUP SHEET NEEDS
FUNCTION A: ALL THREE OFF
TYPES AND COILS
CR1-CR9: KR3P-120A, 3PDT, 120 VAC coil. Coils read 2200 to 2270 ohms, all good.
Timer pole 2 is pins 11, 8, 9. Timers have no pole on 6, 5, 7. Pins 5 and 6 are the control switch, not used.
CR9 coil is on outside power from EF-2, not on wires 1 and 2. See line 906.
NOTE
Pins are grouped by pole so the spare contacts are easy to see. Pin numbers are as marked on the SK11 socket, wiring side. A timer transfers both poles
together.
```

## DXF/SMR-P4-E11.dxf

[Open the file](output/DXF/SMR-P4-E11.dxf) · CAD drawing (DXF), 63 KB

```
Drawing with 232 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
TERMINAL STRIPS TB1 AND TB2
WHAT LANDS ON EACH TERMINAL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E11
SHEET 11 OF 13
DATE  12/12/2026
REVISION  0
TB1. TERMINAL NUMBER = WIRE NUMBER
TERM.
USED FOR
PANEL SIDE
FIELD SIDE
1
120 V HOT
FU18-LOAD, CR6-1
OP STA: SS2-3
2
GROUNDED COMMON
T1-X2
OP STA: TC1-N
JB1: SOL A-2
3
E-STOP TO CR1
CR1-2
OP STA: PB1-2
10
AFTER E-STOP RELAY
CR1-3
JB1: TS1-1
11
TS1 TO PB3
OP STA: PB3-1
JB1: TS1-2
12
PB3 TO PB2
1M-13
OP STA: PB3-2
14
1M COIL
1M-14
OP STA: PB2-4
20
HOT WITH PUMP ON
1M-24
OP STA: PB4-3
JB1: LS1-1
22
BOTH BUTTONS IN
CR5-1
OP STA: PB5-4
23
TO GATE SWITCH
CR5-3, JUMPER TO 26
JB1: LS3-3
25
BUTTONS OUT
CR2-6, CR5-7
OP STA: PB5-2
26
FROM GATE SWITCH
CR3-11, JUMPER TO 23
JB1: LS3-4
28
LS1 TO PB4
OP STA: PB4-1
JB1: LS1-4
30
CLAMP FEED
CR6-4
32
CR3 COIL
CR3-7
JB1: LS2-4
33
UP / CURE FEED
CR2-9
JB1: LS2-3
34
PS1 COMMON
CR4-4
JB1: PS1-C
TB1, CONTINUED
TERM.
USED FOR
PANEL SIDE
FIELD SIDE
35
SOL A, LS2
JB1: PS1-NC
38
CURE CIRCUIT
CR7-3
JB1: PS1-NO
42
CR4 COIL
TR2-3
43
CR8 COIL
CR8-7
JB1: LS4-2
44
CR4 TO LS4
CR4-7
JB1: LS4-1
50
OPEN FEED
CR6-6, TR1-1
OP STA: PB6-3
JB1: LS1-2
51
CR6 COIL
TR1-3
OP STA: PB6-4
52
SOL B
CR6-9
JB1: SOL B-1
60
SS2 TO CR9
CR9-1
OP STA: SS2-4
61
HC1 COIL
HC1-A1
OP STA: TC1-2
62
HC2 COIL
HC2-A1
OP STA: TC2-2
63
HEAT FEED
CR9-3
OP STA: TC1-L
80
SPARE
JB2: CAPPED
81
SPARE
JB2: CAPPED
TB2. OUTSIDE POWER FROM EF-2. LIVE WITH DS1 LOCKED OUT
4
TERM.
USED FOR
PANEL SIDE
FIELD SIDE
70
CR9 COIL, EF-2
CR9-2
HOOD PANEL: EF-2 BOX-7
71
CR9 COIL, EF-2
CR9-10
HOOD PANEL: EF-2 BOX-8
NOTES
1.
"-" separates device and terminal: CR2-9 is relay CR2, socket pin 9. Field wires go out through the operator station conduit (OP STA) or frame box
JB1.
2.
These wires do not go to TB1: 13, 16, 21, 24, 27, 29, 36, 41, 42A. See SMR-P4-E12 for both ends of each.
3.
The survey lists no wires on any other TB1 terminal.
```

## DXF/SMR-P4-E12.dxf

[Open the file](output/DXF/SMR-P4-E12.dxf) · CAD drawing (DXF), 165 KB

```
Drawing with 783 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL WIRE LIST
EVERY CONTROL WIRE RUN, BOTH ENDS
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E12
SHEET 12 OF 13
DATE  12/12/2026
REVISION  0
WIRE
FROM
TO
AWG

1
FU18-LOAD
TB1-1
14 RED


FU18-LOAD
CR1-1
14 RED


CR6-1
TB1-1
14 RED
NO TAG

TB1-1
SS2-3
14 RED


PB1-1
PL1-1
14 RED


SS2-3
PL1-1
14 RED

2
T1-X2
TB1-2
14 WHT


T1-X2
CR1-10
14 WHT


1OL-96
TR2-10
14 WHT


1OL-96
2OL-96
14 WHT


2OL-96
HC1-A2
14 WHT


HC1-A2
HC2-A2
14 WHT


CR1-10
CR2-10
14 WHT


CR2-10
CR3-10
14 WHT


CR3-10
CR4-10
14 WHT


CR4-10
CR5-10
14 WHT


CR5-10
CR6-10
14 WHT


CR6-10
CR7-10
14 WHT


CR7-10
CR8-10
14 WHT


CR8-10
TR1-10
14 WHT


TR1-10
TR2-10
14 WHT


TB1-2
TC1-N
14 WHT


TB1-2
SOL A-2
14 WHT


PL1-2
TC2-N
14 WHT


PL1-2
PL2-2
14 WHT


PL2-2
PL3-2
14 WHT


PL3-2
PL4-2
14 WHT


TC1-N
TC2-N
14 WHT


SOL A-2
SOL B-2
14 WHT


SOL B-2
SOL C-2
14 WHT

3
CR1-2
TB1-3
16 RED


TB1-3
PB1-2
16 RED

10
1M-23
CR1-3
16 RED


CR1-3
TB1-10
16 RED


TB1-10
TS1-1
16 RED

WIRE
FROM
TO
AWG

11
TB1-11
PB3-1
16 RED


TB1-11
TS1-2
16 RED

12
1M-13
TB1-12
16 RED


TB1-12
PB3-2
16 RED


PB2-3
PB3-2
16 RED

13
1M-A2
1OL-95
16 RED

14
1M-14
TB1-14
16 RED


1M-14
1M-A1
16 RED


TB1-14
PB2-4
16 RED

16
2M-A2
2OL-95
16 RED

20
1M-24
TB1-20
14 RED


1M-24
2M-A1
14 RED


2M-A1
CR4-11
14 RED


CR4-11
CR5-6
14 RED


CR5-6
CR6-11
14 RED


TB1-20
PB4-3
14 RED


TB1-20
LS1-1
14 RED


PB4-3
PL2-1
14 RED


LS1-1
LS1-3
14 RED

21
PB4-4
PB5-3
16 RED

22
CR2-1
CR5-1
16 RED


CR5-1
TB1-22
16 RED


TB1-22
PB5-4
16 RED

23
CR2-3
CR5-3
16 RED


CR5-3
TB1-23
16 RED


TB1-23
LS3-3
16 RED

NONE
TB1-23
TB1-26
14 BLU
JUMPER
24
PB4-2
PB5-1
16 RED

25
CR2-6
TB1-25
16 RED


CR5-7
TB1-25
16 RED
NO TAG

TB1-25
PB5-2
16 RED

26
CR3-11
TB1-26
16 RED


TB1-26
LS3-4
16 RED

27
CR2-5
CR5-2
16 RED

28
TB1-28
PB4-1
16 RED

WIRE
FROM
TO
AWG

28
CONTINUED
TB1-28
LS1-4
16 RED

29
CR2-2
CR3-8
16 RED

30
CR2-11
CR6-4
16 RED


CR2-11
CR3-1
16 RED


CR3-1
CR3-6
16 RED


CR6-4
TB1-30
16 RED

32
CR3-2
CR3-7
16 RED


CR3-7
TB1-32
16 RED


TB1-32
LS2-4
16 RED

33
CR2-9
TB1-33
16 RED


CR2-9
CR3-3
16 RED


CR3-3
CR4-1
16 RED


CR4-1
CR4-6
16 RED


CR4-6
CR7-1
16 RED


CR7-1
CR8-6
16 RED


CR8-6
TR2-1
16 RED


TB1-33
LS2-3
16 RED

34
CR4-4
TB1-34
16 RED


TB1-34
PS1-C
16 RED

35
TB1-35
PS1-NC
16 RED


LS2-1
PS1-NC
16 RED


LS2-1
SOL A-1
16 RED

36
LS2-2
SOL C-1
16 RED

38
CR7-2
CR7-3
16 RED


CR7-2
CR8-1
16 RED


CR7-3
TB1-38
16 RED


CR8-1
TR1-2
16 RED


TR1-2
TR1-11
16 RED


TB1-38
PS1-NO
16 RED

41
CR8-4
TR2-2
16 RED

42
CR4-2
TR2-3
16 RED


TR2-3
TB1-42
16 RED

42A
TR1-8
PL3-1
16 RED
TAG 42
43
CR8-2
CR8-7
16 RED


CR8-7
TB1-43
16 RED

WIRE
FROM
TO
AWG

43
CONTINUED
TB1-43
LS4-2
16 RED

44
CR4-7
TB1-44
16 RED


TB1-44
LS4-1
16 RED

50
CR6-6
TB1-50
16 RED


TR1-1
TB1-50
16 RED
NO TAG

TB1-50
PB6-3
16 RED


TB1-50
LS1-2
16 RED

51
CR6-2
CR6-7
16 RED


CR6-7
TR1-3
16 RED


TR1-3
TB1-51
16 RED


TB1-51
PB6-4
16 RED

52
CR4-9
CR6-9
16 RED


CR6-9
TB1-52
16 RED


TB1-52
SOL B-1
16 RED

60
CR9-1
TB1-60
16 RED


TB1-60
SS2-4
16 RED

61
HC1-A1
TB1-61
16 RED


TB1-61
TC1-2
16 RED

62
HC2-A1
TB1-62
16 RED


TB1-62
TC2-2
16 RED

63
CR9-3
TB1-63
16 RED


TB1-63
TC1-L
16 RED


PL4-1
TC2-1
16 RED


TC1-1
TC1-L
16 RED


TC1-1
TC2-L
16 RED


TC2-1
TC2-L
16 RED

70
CR9-2
TB2-70
14 YEL


TB2-70
EF-2 BOX-7
14 YEL

71
CR9-10
TB2-71
14 YEL


TB2-71
EF-2 BOX-8
14 YEL

80
TB1-80
JB2 CAP
16 RED

81
TB1-81
JB2 CAP
16 RED

137 RUNS. DEVICE-TERMINAL AT EACH END, GROUPED BY WIRE NUMBER
NOTES
1.
NO TAG: no marker on the wire. The number given is the circuit it rang out to. TAG 42: marked 42, but not connected to the other 42.
2.
JUMPER is the blue wire around the gate switch. CR7 pin 3 is shown where survey rows 60 and 62 say pin 4.
3.
Power wires and grounds are shown in full on SMR-P4-E02 and E03.
```

## DXF/SMR-P4-E13.dxf

[Open the file](output/DXF/SMR-P4-E13.dxf) · CAD drawing (DXF), 115 KB

```
Drawing with 445 objects on the layers 0, Defpoints, WIRES, SYMBOLS, DEVICE_TEXT, TERMINAL_NO, WIRE_NO, NOTES, BORDER, FLAGS, FIELD_BOX, SHADE
Text in the drawing:
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
SEQUENCE CHART
ONE NORMAL AUTOMATIC CYCLE, AS WIRED AND SET TODAY
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E13
SHEET 13 OF 13
DATE  12/12/2026
REVISION  0
STEP
WHAT THE PRESS DOES
1
READY
Table down. Mold
loaded, gate down, both
buttons out.
2
FAST CLOSE
Table comes up fast.
3
SLOW CLOSE
Last 1/4 in. slow, then
pressure builds.
Operator lets go now.
4
BUMP, DROP
Table drops about 1 in.
to let the gas out.
5
BUMP, FAST CLOSE
Table comes back up
fast.
6
BUMP, SLOW CLOSE
Last 1/4 in. slow, then
pressure builds.
7
CURE
Pressure held. SOL A
tops up as needed.
8
OPEN
Table goes all the way
down.
9
DOWN, READY
Table stops. Same as
step 1. Lift gate, unload.
RELAYS, TIMERS, STARTERS, SOL
CR1
E-STOP RELAY
ON
ON
ON
ON
ON
ON
ON
ON
ON
1M
PUMP STARTER
ON
ON
ON
ON
ON
ON
ON
ON
ON
2M
COOLER PUMP STARTER
ON
ON
ON
ON
ON
ON
ON
ON
ON
CR5
RE-ARM
ON
OFF
OFF
OFF
OFF
OFF
OFF
OFF
ON
CR2
CLOSE
OFF
ON
OFF
OFF
OFF
OFF
OFF
OFF
OFF
CR3
CLAMP
OFF
OFF
ON
ON
ON
ON
ON
OFF
OFF
CR7
PRESSURE REACHED
OFF
OFF
OFF
ON
ON
ON
ON
OFF
OFF
TR1
CURE TIMER, POWERED
OFF
OFF
OFF
ON
ON
ON
ON
OFF
OFF
TR1
CONTACTS TRANSFERRED
OFF
OFF
OFF
OFF
OFF
OFF
OFF
OFF (NOTE 2)
OFF
TR2
BUMP TIMER, POWERED
OFF
OFF
OFF
ON
OFF
OFF
OFF
OFF
OFF
TR2
CONTACTS TRANSFERRED
OFF
OFF
OFF
ON
OFF
OFF
OFF
OFF
OFF
CR4
BUMP, TABLE DOWN
OFF
OFF
OFF
ON
OFF
OFF
OFF
OFF
OFF
CR8
BUMP DONE
OFF
OFF
OFF
OFF
ON
ON
ON
OFF
OFF
CR6
OPEN
OFF
OFF
OFF
OFF
OFF
OFF
OFF
ON
OFF
SOL A
TABLE UP
OFF
ON
ON
OFF
ON
ON
OFF (NOTE 1)
OFF
OFF
SOL C
FAST APPROACH
OFF
ON
OFF
OFF
ON
OFF
OFF
OFF
OFF
SOL B
TABLE DOWN
OFF
OFF
OFF
ON
OFF
OFF
OFF
ON
OFF
SWITCHES (ON = OPERATED)
PB4, PB5
CLOSE BUTTONS
OFF
ON, HELD
OFF
OFF
OFF
OFF
OFF
OFF
OFF
LS1
TABLE ALL THE WAY DOWN
ON
LETS GO
OFF
OFF
OFF
OFF
OFF
OFF
ON
LS4
LESS THAN 1 IN. TO CLOSE
OFF
TRIPS
ON
ON
TRIPS
ON
ON
LETS GO
OFF
LS2
LESS THAN 1/4 IN.
OFF
OFF
ON
LETS GO
OFF
ON
ON
LETS GO
OFF
PS1
2200 PSI
OFF
OFF
OFF
LETS GO
OFF
OFF
ON (NOTE 1)
LETS GO
OFF
WHAT ENDS THE STEP
Both CLOSE buttons
pushed and held.
LS2 trips, 1/4 in. before
closed.
PS1 trips at 2200 psi.
Cure time starts here.
LS4 lets go, 1 in. below
closed. (12 sec on TR2
if it does not.)
LS2 trips, 1/4 in. before
closed.
PS1 trips at 2200 psi.
TR1 times out, 8 min
after the end of step 3.
LS1 trips, table all the
way down.
Next cycle: both
CLOSE buttons
pushed.
NOTES
1.
CURE: SOL A is off at 2200 psi and comes back on at about 2000 to top up, about every 15 sec per the press log. PS1 goes with it.
2.
OPEN: TR1 contacts close at the end of step 7 only long enough to pull in CR6. CR6 then drops wire 30, which resets TR1.
3.
BUMP: setup sheet P4-01 rev D calls for a 12 sec hold at pressure between steps 3 and 4. TR2 as set (function B) skips it.
4.
TRIPS or LETS GO: the switch changes partway through the step. Heat circuit (CR9, HC1, HC2) left out, as asked.
```

## Press4\_Cover\_Note.docx

[Open the file](output/Press4_Cover_Note.docx) · Word document, 39 KB

**To:** Debra Kelly, Suncook Molded Rubber; Wei Esposito, Esposito Controls  
**Cc:** Joseph Nunez, Robert Guzman, Chidi Harrison  
**From:** Massabesic Press Service **Date:** December 12, 2026  
**Subject:** Press 4 electrical drawings, SMR-P4-E01 to E13, rev 0 (job 26-1187)

##### Please act on these two now. They should not wait for January

**1. The E-stop does not fully stop this press.** The log points to March 2014, when the wiring was changed so the cure clock would keep its place if the pump quit. The same change took the "close" valve off the E-stop. Once the mold is within 1/4 inch of closed, the press remembers it is closing, even with the E-stop pushed in. Pull the button out, push PUMP START, and **the table comes up by itself**. PUMP STOP, hot oil and a pump overload trip do the same. This is what Tammy reported in November 2021. Joseph could not repeat it because he stopped the table halfway up, before the press starts to remember.

**Until it is fixed:** after any stop with the mold closed, nearly closed or bumping, turn the main disconnect off before anyone reaches in or restarts the pump. That clears the memory. Your normal lockout and blocking still apply. **The fix we recommend:** Joseph or your electrician, with the power locked out, takes out the untagged red wire from relay CR6 pin 1 to TB1-1, and feeds pin 1 from wire 20 (pin 11, same socket), as the 1987 print had it. Test it: E-stop during a bump, restart the pump, and the table must stay put. Tell Wei, because line 601 will then be out of date. The cost is that a pump trip will lose the cure time again until the PLC is in, so someone should write down when each cure starts.

**2. The gate switch is bypassed.** A short blue wire across TB1-23 and 26 makes the press think the gate is always down, so it will close with the gate open. It probably dates from June 2022, when the worn switch was acting up. The log says a new one was ordered but not that it went in. Joseph should fit the switch, take the blue wire out, and check that the buttons do nothing with the gate up. We would not run the press with the gate bypassed. That is your call, but please make it now.

##### How the press runs today

1.  Pump running, table down, both CLOSE buttons out: the press is armed.

2.  Push and hold both buttons. The table comes up fast. Let go early and it stops, and it will not close again until it has been all the way down (OPEN PRESS).

3.  1/4 inch before closed it slows down, and the operator can let go. From here the press runs itself.

4.  At 2200 psi the 8 minute cure clock starts. The table bumps **right away**: drops about 1 inch, then closes and builds pressure again. The setup sheet says it should wait 12 seconds first.

5.  It holds for the rest of the cure, and the pump tops up when pressure falls to about 2000 psi. At 8 minutes the table goes all the way down and stops. Both buttons must be out before it will close again.

OPEN PRESS brings the table down any time the pump is running, not when it is off. The E-stop does not turn off the platen heat; the heat switch or the hood fan does. The same cycle is on the last sheet, step by step.

##### Decisions needed before January 4

| **Question**                                        | **Who**       | **What we know and suggest**                                                                                                                                                                                                                                |
|-----------------------------------------------------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Bump: at once, or after 12 seconds?**             | Debra, Joseph | When the bump timer was replaced in August 2019 its small switches were set for a different mode (switch 1 on). It has bumped at once ever since, and the log says parts look OK. Pick one on part quality and tell Wei. The chart shows it as it runs now. |
| **If the pump quits mid-cure, what should happen?** | Debra, Wei    | Today the clock keeps running even with no pressure. If time runs out with the pump off, the table drops by itself at the next pump start. We suggest the PLC keeps the time, but nothing moves until someone pushes a button.                              |
| **What should the gate do?**                        | Debra, Wei    | Even with the blue wire gone, the gate only counts until 1/4 inch before closed. After that, including the bump, opening it stops nothing. Decide if it should stop the table at any point.                                                                 |
| **Fix the bottom platen in the shutdown?**          | Debra, Joseph | Yes. One of its three heater circuits is open (E9, E10 or the link between them), so it has 6 kW instead of 9. That fits the slow mornings since September; the new controller was not the cure. Have two spare 1500 W, 240 V elements on hand.             |
| **Is the pump starter big enough?**                 | Joseph, Wei   | Chidi recorded 1M as NEMA size 1, normally good for 10 HP at 460 V. The pump is 15 HP, which calls for size 2. Wei plans to keep the starters, so check the nameplate first.                                                                                |

##### For Wei and Joseph

- **Do not copy line 601 as drawn.** It shows CR6 pin 1 on wire 1, which is the E-stop fault above. CR1 is also one of the relays you plan to remove. Keep the E-stop hard-wired so it drops the pump starter and the power to SOL A, B and C without relying on the program, and have the safety design reviewed by whoever is responsible for it.

- **Outside power in the panel.** TB2-70 and 71 (yellow) come from the EF-2 hood fan starter and read 118 V with DS1 locked out. Lock out EF-2 too. Do not tie them to the press 120 V; a relay like CR9 has to stay between them and the PLC.

- **Two wires are tagged 42** and are not connected. The one from TR1 pin 8 to the amber light PL3 is called 42A on the drawings. Please retag it. The amber light means the cure clock is running.

- **Where the survey disagreed with itself.** CR7 is drawn on pin 3 (the wire rows say 4, the sketch says 3), and CR6 pin 1 on wire 1 (Chidi's note guessed 20). The ohm readings settle both. All 47 of his readings agree with the circuit as drawn.

- **PS1** opens at 2200 and recloses at about 2000 psi, per the log. Use the switch or allow for that gap. **SOL A and SOL B** are opposite ends of one valve and must never be on together.

- **Not checked:** nothing was measured live except TB2. Joseph ran one normal cycle after the survey, but no stops or faults were tried. How the press behaves comes from the traced wiring, the settings and your log. We did not see the new gate switch, count the 2OL heaters, record line voltage, or trace the thermocouple leads. Trip points are from the setup sheet.

## SMR-P4\_Press4\_Electrical\_Drawings\_Rev0.pdf

[Open the file](output/SMR-P4_Press4_Electrical_Drawings_Rev0.pdf) · PDF, 124 KB

```
--- page 1 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
INDEX, SYMBOLS, READ FIRST
HOW TO READ THIS SET
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E01
SHEET 1 OF 13
DATE  12/12/2026
REVISION  0
DRAWING INDEX
SMR-P4-E01
INDEX, SYMBOLS, READ FIRST
SMR-P4-E02
POWER: SUPPLY, MOTORS, TRANSFORMER
SMR-P4-E03
POWER: PLATEN HEATERS
SMR-P4-E04
CONTROL: E-STOP AND PUMPS
SMR-P4-E05
CONTROL: TWO-HAND CLOSE
SMR-P4-E06
CONTROL: TABLE UP AND CLAMP
SMR-P4-E07
CONTROL: CURE TIMER AND BUMP
SMR-P4-E08
CONTROL: OPEN, TABLE DOWN
SMR-P4-E09
CONTROL: PLATEN HEAT, HOOD FAN, SPARES
SMR-P4-E10
RELAY AND TIMER SOCKETS
SMR-P4-E11
TERMINAL STRIPS TB1 AND TB2
SMR-P4-E12
CONTROL WIRE LIST
SMR-P4-E13
SEQUENCE CHART
HOW THESE ARE DRAWN
1.
Drawn as the press is wired on the survey dates, faults and changes included. Nothing
has been corrected or redesigned.
2.
Shown with power off, table all the way down, front gate up, pump stopped, no
pressure, oil cool, buttons out. LS1 is held by the table in this position: its N.O. contact
(3-4) is drawn held closed and its N.C. contact (1-2) held open.
3.
Line numbers start with the sheet number. 503 is on sheet 5. "COIL 503" under a
contact is where its coil is. The list beside each coil is where its contacts are.
4.
A wire number in a box lands on terminal strip TB1 (or TB2 for 70 and 71) at the
terminal of that same number. A number with no box does not go to a strip.
5.
A dot is a connection. Lines that cross with no dot do not connect.
6.
Small figures under the wire at each device are its terminals. On relays CR1-CR9 and
timers TR1, TR2 they are the 11-pin socket pin numbers.
7.
Where things are: PB1-PB6, SS2, PL1-PL4 on the operator station; TC1, TC2 on its
door. LS, PS, TS and SOL on the press frame, wired through box JB1. Heaters in
boxes HJB-U and HJB-L. All the rest is in the panel.
8.
Control wire is 16 AWG red, except: wires 1 and 20 are 14 red, common 2 is 14 white,
70 and 71 are 14 yellow. Sheet 12 gives gauge and color run by run.
9.
A wire that had no marker on it is called out NO TAG and is given the number of the
circuit it was found on.
SYMBOLS
RELAY OR STARTER CONTACT, N.O.
SAME, N.C. (ALSO OVERLOAD CONTACT)
RELAY, TIMER, STARTER OR CONTACTOR COIL
N.O., CLOSES AFTER SET TIME
N.C., OPENS AFTER SET TIME
PUSHBUTTON, N.O.
PUSHBUTTON, N.C.
MUSHROOM OR PALM BUTTON, N.O.
MUSHROOM OR PALM BUTTON, N.C.
SELECTOR SWITCH, CLOSED IN ON
LIMIT SWITCH, N.O.
LIMIT SWITCH, N.O. HELD CLOSED
LIMIT SWITCH, N.C.
LIMIT SWITCH, N.C. HELD OPEN
PRESSURE SWITCH, N.O.
PRESSURE SWITCH, N.C.
THERMOSTAT, OPENS ON RISE
SYMBOLS, CONTINUED
PILOT LIGHT (LETTER = COLOR)
VALVE SOLENOID
CONTROLLER SUPPLY, L AND N
FUSE
DISCONNECT SWITCH POLE
OVERLOAD HEATER
JUMPER WIRE BETWEEN TERMINALS
TERMINAL
SEE READ FIRST, THIS SHEET
1
READ FIRST
(same numbers in red triangles on the sheets)
1
E-STOP AND PUMP STOP DO NOT DROP THE CLAMP CIRCUIT. LINE 601
CR6 pin 1 is on wire 1, ahead of the E-stop relay. The 1987 print had it on wire 20. Once LS2 has tripped,
CR3 seals on live power, so SOL A can stay energized with the E-stop pushed, and the table drives up by
itself when the pump is restarted. Survey note said "prob 20"; readings R16 and R33-R38 prove it is wire 1.
Do not carry this into the PLC.
2
GATE SWITCH LS3 IS JUMPED OUT. LINES 503, 504
Blue 14 AWG jumper, no tag, TB1-23 to TB1-26. The table will close with the gate up. Even without the
jumper, LS3 is only in the circuit until LS2 trips.
3
BUMP TIMER TR2 IS SET TO FUNCTION B. LINES 705, 706
Switch 1 is ON, so the contacts transfer as soon as the timer is powered: the bump starts when pressure is
reached. The setup sheet calls for a 12 sec wait first. That is function A, switch 1 OFF.
4
OUTSIDE POWER IN THE PANEL. LINE 906
TB2-70 and 71, yellow wires, are fed from the EF-2 hood fan starter. Measured 118 V with DS1 locked out.
Lock out EF-2 as well before touching CR9 or TB2.
5
LOWER PLATEN HAS ONE LEG OPEN. LINE 302
4T2 to 4T3 reads 153.7 ohms; a good leg set reads 51.2. Leg E9-E10 is open, so the platen has 6 kW of its
9 kW.
6
TWO DIFFERENT WIRES ARE TAGGED 42. LINES 704, 706
TR1 pin 8 to PL3-1 is marked 42 but is not the 42 at TB1. They read 2.48k ohms apart. It is called 42A here.
Retag it before landing anything by number.
7
PUMP STARTER LOOKS ONE SIZE SMALL. LINE 201
1M is recorded as NEMA size 1, normally rated 10 HP at 460 V. M1 is 15 HP, which calls for size 2. Check
the starter nameplate.
8
CR7 CONTACT IS ON PIN 3. LINE 702
Survey rows 60 and 62 say pin 4; the socket sketch says pin 3. Readings R20 and R21 only fit pin 3. Drawn
on pin 3.

--- page 2 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
POWER: SUPPLY, MOTORS, TRANSFORMER
480 V NOMINAL, 3 PHASE, 60 HZ.  120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E02
SHEET 2 OF 13
DATE  12/12/2026
REVISION  0
201
PLANT FEED, BUS PLUG 4B
480 V NOMINAL, 3 PH, 60 HZ.  6 AWG BLK
PH 1
L1
PH 2
L2
PH 3
L3
BUS, NO TAG
DS1
L1
T1
L2
T2
L3
T3
MAIN DISCONNECT, 60 A
CASE TO GND1
FU1
FU2
FU3
60 A CLASS J TD
1L1
1
1L2
2
1L3
3
PDB1
PDB1, CONTINUED ON SMR-P4-E03
1L1 1L2 1L3
FU4
FU5
FU6
40 A CLASS RK5 TD
1M
L1
L2
L3
COIL 403
1OL
T1
T2
T3
2L1
1T1
T1
2L2
1T2
T2
2L3
1T3
T3
M1
HYDRAULIC PUMP MOTOR
FRAME TO GND1
15 HP, 3 PH, 60 HZ
230/460 V, 42/21 A
1765 RPM, SF 1.15, 254T
9 LEAD, JOINED FOR 460 V
1M: NEMA SIZE 1
1OL: 3 HEATERS, HAND RESET
8 AWG
7
202
FU7
FU8
FU9
3 A CLASS CC TD
2M
L1
L2
L3
COIL 405
2OL
T1
T2
T3
3L1
2T1
T1
3L2
2T2
T2
3L3
2T3
T3
M2
OIL COOLER PUMP MOTOR
FRAME TO GND1
1/2 HP, 3 PH, 60 HZ
230/460 V, 2.2/1.1 A
1725 RPM
2M: NEMA SIZE 00
2OL: HAND RESET
14 AWG
203
FU16
FU17
5 A CLASS CC TD, 14 AWG
6L1
6L2
LINK
H1
H2
H3
H4
X1
X2
T1
CONTROL TRANSFORMER, 1 KVA
240X480 - 120 V, 60 HZ
LINKED H2-H3 FOR 480 V
X1
FU18
10 A 250 V MIDGET
1
120 V HOT, WIRE 1
TO LINES 401, 601, 901
2
GROUNDED COMMON, WIRE 2
TO RIGHT RAIL, SHEETS 4-9
BONDED AT GND1 BAR, 14 WHT
GROUND BAR GND1
DS1 CASE
8 GRN
M1 FRAME
10 GRN
M2 FRAME
14 GRN
PRESS FRAME LUG
8 GRN
HJB-U LUG
12 GRN
HJB-L LUG
12 GRN
T1-X2, WIRE 2
14 WHT
NOTES
1.
All power wire is black. DS1 to FU1-FU3 is bus, not numbered. Fuse ends: LINE is the PDB1 side (DS1 side for FU1-FU3), LOAD is the other.
2.
Wiring from the 1M contacts to the 1OL heaters is inside the starter. Terminals T1-T3 of 1M are at the bottom of 1OL. Same for 2M and 2OL.
3.
The survey does not give a heater count for 2OL. Three are drawn.
4.
480 V is taken from the T1 link and the 460 V motor connections. Line voltage was not recorded in the survey.

--- page 3 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
POWER: PLATEN HEATERS
480 V, 3 PHASE, DELTA.  ALL ELEMENTS 1500 W, 240 V
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E03
SHEET 3 OF 13
DATE  12/12/2026
REVISION  0
FROM PDB1, SMR-P4-E02
1
2
3
301
1L1
4L1
1L2
4L2
1L3
4L3
FU10
FU11
FU12
15 A CLASS CC
12 AWG
HC1
L1
T1
L2
T2
L3
T3
COIL 903
3P 30 A RESISTIVE
3T1
3T2
3T3
3T1
3T2
3T3
E1
a
b
E2
a
b
E3
a
b
E4
a
b
E5
a
b
E6
a
b
BOX HJB-U AND PLATEN
UPPER PLATEN HEAT
OHMS AT BOTTOM OF HC1
READ
IF ALL GOOD
3T1-3T2
51.2
51.2
3T2-3T3
51.3
51.2
3T3-3T1
51.1
51.2
ALL THREE LEGS GOOD. 9 KW, 10.8 A
302
1L1
5L1
1L2
5L2
1L3
5L3
FU13
FU14
FU15
15 A CLASS CC
12 AWG
HC2
L1
T1
L2
T2
L3
T3
COIL 905
3P 30 A RESISTIVE
4T1
4T2
4T3
4T1
4T2
4T3
E7
a
b
E8
a
b
E9
a
b
E10
a
b
E11
a
b
E12
a
b
BOX HJB-L AND PLATEN
LOWER PLATEN HEAT
OHMS AT BOTTOM OF HC2
READ
IF ALL GOOD
4T1-4T2
76.8
51.2
4T2-4T3
153.7
51.2
4T3-4T1
76.9
51.2
LEG E9-E10 IS OPEN. 6 KW, NOT 9 KW
5
THIS LEG READS OPEN
Each leg is two elements in series with a nickel link: 2 x 38.4 = 76.8
ohms, 3 kW at 480 V. With all three legs good, any two terminals read
51.2 ohms. With one leg open, the open pair reads 153.6 and the other
two read 76.8. That is the lower platen. The break is in E9, E10, their link
or their leads. The survey cannot say which.
NOTES
1.
Leads from the HJB terminals to the elements are 12 AWG high-temperature, not numbered. Nickel link between the two elements of each leg.
2.
HC1 and HC2 to the heater boxes is 12 AWG black, high-temperature wire from the box in.
3.
HJB-U and HJB-L each have a ground lug to GND1, 12 GRN. See SMR-P4-E02.

--- page 4 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: E-STOP AND PUMPS
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E04
SHEET 4 OF 13
DATE  12/12/2026
REVISION  0
1
2
FROM FU18, LINE 203
COMMON, FROM T1-X2
401
PL1
1
2
W
CONTROL POWER LIGHT
WHITE
402
PB1
1
2
EMERGENCY STOP
MAINTAINED, PULL TO RELEASE
3
CR1
2
10
E-STOP RELAY
CONTACTS: N.O. 403
403
CR1
1
3
COIL 402
10
TS1
1
2
OIL TANK
OPENS AT 140 F
11
PB3
1
2
PUMP STOP
12
PB2
3
4
PUMP START
14
1M
A1
A2
13
1OL
95
96
HAND RESET
PUMP MOTOR STARTER
CONTACTS: N.O. 404, 405   POWER 201
404
1M
13
14
COIL 403
SEAL AROUND PUMP START
405
1M
23
24
COIL 403
20
2M
A1
A2
16
2OL
95
96
HAND RESET
OIL COOLER PUMP STARTER
CONTACTS: POWER 202
406
PL2
1
2
G
PUMP ON LIGHT
GREEN
407
20
WIRE 20, LIVE WHEN THE PUMP STARTER IS IN.  TO LINES 501, 801
WIRE 1, LIVE WHENEVER DS1 IS ON.  TO LINES 601, 901
NOTES
1.
Wire 20 is dead when the pump starter is out: E-stop, PUMP STOP, hot oil (TS1), 1OL tripped, or after a power loss. PUMP START is needed to get
it back.
2.
Wire 1 is not switched by the E-stop. The clamp and cure circuits (line 601 on) and the heat circuit (line 901 on) are fed from it. See flag 1 on
SMR-P4-E01.
3.
All pilot lights are transformer type, 120 V.

--- page 5 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: TWO-HAND CLOSE
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E05
SHEET 5 OF 13
DATE  12/12/2026
REVISION  0
20
2
LIVE WITH PUMP RUNNING, FROM LINE 407
COMMON
501
LS1
3
4
TABLE ALL THE WAY DOWN
N.O., HELD CLOSED
28
PB4
1
2
LEFT CLOSE
BUTTON
24
PB5
1
2
RIGHT CLOSE
BUTTON
25
CR2
6
5
COIL 503
27
CR5
2
10
RE-ARM
PICKS UP WITH TABLE DOWN AND BOTH
BUTTONS LET GO
CONTACTS: N.O. 502, 503
502
CR5
6
7
COIL 501
25
PIN 7 WIRE HAS NO TAG
SEAL AROUND LS1 AND BUTTONS
503
PB4
3
4
LEFT CLOSE
BUTTON
21
PB5
3
4
RIGHT CLOSE
BUTTON
22
CR5
1
3
COIL 501
23
LS3
3
4
FRONT GATE DOWN
26
CR3
11
8
COIL 603
29
CR2
2
10
CLOSE
HOLDS ONLY WHILE BOTH BUTTONS ARE HELD
CONTACTS: N.O. 504, 601   N.C. 501
504
CR2
1
3
COIL 503
JUMPER
TB1-23
TB1-26
14 BLU, NO TAG. GOES AROUND LS3,
SO THE GATE SWITCH DOES NOTHING
2
CR2 SEAL, AND GATE SWITCH JUMPER
NOTES
1.
CR5 has to be in before CR2 can pick up. CR2 then drops CR5 and seals itself at line 504. If either button is let go before LS2 trips, CR2 drops, the
table stops where it is, and it will not close again until it has been all the way down (LS1).
2.
When LS2 trips, CR3 picks up and its contact at line 503 drops CR2. From there the buttons and the gate switch have no effect.
3.
LS3 is drawn with the gate up. The survey was made with the gate up and TB1-23 to TB1-26 read 0.1 ohm.

--- page 6 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: TABLE UP AND CLAMP
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E06
SHEET 6 OF 13
DATE  12/12/2026
REVISION  0
1
2
LIVE WITH DS1 ON, FROM LINE 203. NOT SWITCHED BY THE E-STOP
COMMON
601
CR6
1
4
COIL 801
1
PIN 1 WIRE IS 14 RED, NO TAG.
RINGS OUT TO WIRE 1, NOT 20
30
CR2
11
9
COIL 503
33
33 TO LINE 702
CR4
1
4
COIL 706
34
34 TO LINE 701
PS1
C
NC
OPENS AT 2200 PSI
RECLOSES ABOUT 2000
35
SOL A
1
2
TABLE UP
MAIN VALVE V1, END A, TO RAM BOTTOM
602
CR3
1
3
COIL 603
LS2
1
2
OPENS 1/4 IN.
BEFORE CLOSED
36
SOL C
1
2
FAST APPROACH
VALVE V2. OFF FOR THE LAST 1/4 IN.
603
LS2
3
4
CLOSES 1/4 IN.
BEFORE CLOSED
32
CR3
2
10
CLAMP
STAYS IN UNTIL CR6 PICKS UP OR
DS1 IS TURNED OFF
CONTACTS: N.O. 602, 604   N.C. 503
604
CR3
6
7
COIL 603
32
CR3 SEAL
NOTES
1.
Wire 30 is live from wire 1 whenever DS1 is on and CR6 is out. Once CR3 is in, the E-stop, PUMP STOP, hot oil or a tripped overload stops the
pump but leaves CR3 in, and SOL A stays on or comes back on as soon as pressure is below PS1.
2.
PS1 is one SPDT switch. C-NC is here, C-NO is at line 701. Both use terminal C, wire 34.
3.
V1 is spring centered with pump flow to tank in center. With neither SOL A nor SOL B on, pilot check CV1 (no wires) holds the table.

--- page 7 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: CURE TIMER AND BUMP
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E07
SHEET 7 OF 13
DATE  12/12/2026
REVISION  0
2
COMMON
701
34 FROM LINE 601
34
PS1
C
NO
CLOSES AT 2200 PSI
38
CR7
2
10
PRESSURE REACHED
CONTACTS: N.O. 702
702
33 FROM LINE 601
33
CR7
1
3
COIL 701
8
CR7 SEAL
HOLDS WIRE 38 THROUGH BUMP AND CURE
703
TR1
2
10
38
CURE TIMER, 8 MIN
FUNCTION A, 10 MIN RANGE, DIAL 8.0
CONTACTS: N.O. 802   N.C. 704
704
TR1
11
8
OPENS WHEN
CURE TIME IS UP
42A
6
TAGGED 42 ON THE WIRE
PL3
1
2
A
CURE TIMING LIGHT
AMBER, NO LEGEND PLATE
705
CR8
1
4
COIL 707
41
TR2
2
10
BUMP TIMER, 12 SEC
SET TO FUNCTION B, 30 SEC RANGE, DIAL 12
CONTACTS: N.O. 706
706
TR2
1
3
CLOSES AT ONCE WHEN TR2 IS
POWERED, OPENS AFTER 12 SEC
3
42
CR4
2
10
BUMP, TABLE DOWN
CONTACTS: N.O. 707, 805   N.C. 601
707
CR4
6
7
COIL 706
44
LS4
1
2
OPENS 1 IN. BEFORE CLOSED,
RECLOSES WHEN TABLE HAS DROPPED
43
CR8
2
10
BUMP DONE
ENDS THE BUMP, ALLOWS ONLY ONE
CONTACTS: N.O. 708   N.C. 705
708
CR8
6
7
COIL 707
43
CR8 SEAL
NOTES
1.
Timer pins 2 and 10 are the supply. Taking supply away resets a timer. Pins 5 and 6 are not used on either one.
2.
All of this sheet is fed from wire 33, so from wire 1. It keeps running with the pump off. That is the March 2014 change that keeps the cure time
through a pump trip.
3.
TR2 function A would be a 12 sec delay, then bump. As set (B) there is no delay. LS4 normally ends the bump; the 12 sec ends it if LS4 does not.

--- page 8 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: OPEN, TABLE DOWN
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E08
SHEET 8 OF 13
DATE  12/12/2026
REVISION  0
20
2
LIVE WITH PUMP RUNNING, FROM LINE 407
COMMON
801
LS1
1
2
TABLE ALL THE WAY DOWN
N.C., HELD OPEN
50
PB6
3
4
OPEN PRESS
51
CR6
2
10
OPEN
DROPS OUT WHEN TABLE IS ALL THE WAY DOWN
CONTACTS: N.O. 803, 804   N.C. 601
802
TR1
1
3
COIL 703
CLOSES WHEN CURE TIME IS UP
PIN 1 WIRE HAS NO TAG
CURE TIME UP
803
CR6
6
7
COIL 801
CR6 SEAL
804
CR6
11
9
COIL 801
52
SOL B
1
2
TABLE DOWN
MAIN VALVE V1, END B, TO PULL-BACK
CYLINDERS
805
CR4
11
9
COIL 706
BUMP
NOTES
1.
LS1 1-2 is open only when the table is all the way down, so OPEN PRESS works anywhere above that with the pump running. It does nothing with
the pump off.
2.
CR6 at line 601 drops wire 30. That clears CR3, CR7, CR8 and both timers, and takes SOL A off.
3.
If the cure time runs out while the pump is off, TR1 stays timed out and the table comes down by itself when the pump is started.

--- page 9 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
CONTROL: PLATEN HEAT, HOOD FAN, SPARES
120 V CONTROL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E09
SHEET 9 OF 13
DATE  12/12/2026
REVISION  0
1
2
LIVE WITH DS1 ON, FROM LINE 203
COMMON
901
SS2
3
4
HEAT OFF-ON
CLOSED IN ON
60
CR9
1
3
COIL 906
CLOSED WITH HOOD FAN ON
63
PL4
1
2
R
HEAT ON LIGHT
RED
902
TC1
L
N
UPPER PLATEN CONTROLLER SUPPLY
TYPE J THERMOCOUPLE
903
TC1
1
2
OUTPUT RELAY, CLOSES TO HEAT
61
HC1
A1
A2
UPPER PLATEN CONTACTOR
CONTACTS: POWER 301
904
TC2
L
N
LOWER PLATEN CONTROLLER SUPPLY
TYPE J THERMOCOUPLE. NEW OCT 2026
905
TC2
1
2
OUTPUT RELAY, CLOSES TO HEAT
62
HC2
A1
A2
LOWER PLATEN CONTACTOR
CONTACTS: POWER 302
906
EF-2 HOOD FAN STARTER
OWN DISCONNECT
LIVE WITH THE
FAN STARTER IN
7
70
TB2-70
8
71
TB2-71
70
CR9
2
10
71
4
CAUTION: 118 V WITH DS1 LOCKED OUT. LOCK OUT EF-2 TOO
HOOD FAN RUNNING RELAY. 14 YEL WIRE. CONTACTS: N.O. 901
NOT CONNECTED TO WIRE 1 OR WIRE 2
907
TB1-80
80
JB2, CAPPED
TB1-81
81
JB2, CAPPED
SPARE WIRES TO REAR BOX JB2, EMPTY. LEFT FROM A CHUTE THAT WAS REMOVED
NOTES
1.
The E-stop does not turn the heat off. SS2 or the hood fan does.
2.
The controllers have power only when SS2 is ON and the hood fan is running.
3.
Type J thermocouple leads were not traced in the survey and are not drawn.

--- page 10 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
RELAY AND TIMER SOCKETS
WIRE NUMBER ON EACH SOCKET PIN
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E10
SHEET 10 OF 13
DATE  12/12/2026
REVISION  0
WHAT IS ON EACH PIN. A DASH IS AN EMPTY PIN. SHADED PINS HAVE A CORRECTION OR NO TAG, SEE BELOW
SOCKET
COIL
HOT
PIN 2
COIL
COMMON
PIN 10
POLE 1
COM
PIN 1
POLE 1
N.C.
PIN 4
POLE 1
N.O.
PIN 3
POLE 2
COM
PIN 6
POLE 2
N.C.
PIN 5
POLE 2
N.O.
PIN 7
POLE 3
COM
PIN 11
POLE 3
N.C.
PIN 8
POLE 3
N.O.
PIN 9
3
2
1
-
10
-
-
-
-
-
-
CR1
E-STOP
29
2
22
-
23
25
27
-
30
-
33
CR2
CLOSE
32
2
30
-
33
30
-
32
26
29
-
CR3
CLAMP
42
2
33
34
-
33
-
44
20
-
52
CR4
BUMP, TABLE DOWN
27
2
22
-
23
20
-
25
-
-
-
CR5
RE-ARM
51
2
1
30
-
50
-
51
20
-
52
CR6
OPEN
38
2
33
-
38
-
-
-
-
-
-
CR7
PRESSURE REACHED
43
2
38
41
-
33
-
43
-
-
-
CR8
BUMP DONE
70
71
60
-
63
-
-
-
-
-
-
CR9
HOOD FAN RUNNING
38
2
50
-
51
-
-
-
38
42A
-
TR1
CURE TIMER
41
2
33
-
42
-
-
-
-
-
-
TR2
BUMP TIMER
CORRECTIONS
CR5 pin 7: wire has no tag. Reads 0.2 ohm to TB1-25, and stays there with CR2 out and PB5 held. It is wire 25.
CR6 pin 1: wire has no tag. Reads 0.1 ohm to TB1-1 with CR6 in or out, and 326 ohms to TB1-20. It is wire 1.
CR7 pin 3: survey rows 60 and 62 say pin 4, the socket sketch says pin 3. On pin 4 the readings from TB1-38 to TB1-33
and TB1-34 would be near zero. They are 250 ohms. It is pin 3.
TR1 pin 1: wire has no tag. Reads 0.2 ohm to TB1-50. It is wire 50.
TR1 pin 8: tagged 42, shown as 42A. Goes to PL3-1 only.
TIMER SETTINGS AS FOUND (TYPE TMF-11)
FUNCTION SW 1 / 2 / 3
RANGE SW 4 / 5
DIAL
WHAT IT DOES
TR1
OFF / OFF / OFF = A
OFF / ON = 10 MIN
8.0
WAITS 8 MIN, THEN TRANSFERS
UNTIL SUPPLY IS REMOVED
TR2
ON / OFF / OFF = B
ON / OFF = 30 SEC
12
TRANSFERS AT ONCE, RETURNS
AFTER 12 SEC. SETUP SHEET NEEDS
FUNCTION A: ALL THREE OFF
TYPES AND COILS
CR1-CR9: KR3P-120A, 3PDT, 120 VAC coil. Coils read 2200 to 2270 ohms, all good.
Timer pole 2 is pins 11, 8, 9. Timers have no pole on 6, 5, 7. Pins 5 and 6 are the control switch, not used.
CR9 coil is on outside power from EF-2, not on wires 1 and 2. See line 906.
NOTE
Pins are grouped by pole so the spare contacts are easy to see. Pin numbers are as marked on the SK11 socket, wiring side. A timer transfers both poles
together.

--- page 11 of 13 ---
SUNCOOK MOLDED RUBBER, PEMBROKE NH
PRESS 4   S/N 8714   PENACOOK HYDRAULIC 100 TON
ELECTRICAL, AS WIRED
MASSABESIC PRESS SERVICE, JOB 26-1187
TERMINAL STRIPS TB1 AND TB2
WHAT LANDS ON EACH TERMINAL
FIELD SURVEY DEC 2-3, 2026, C. HARRISON
SMR-P4-E11
SHEET 11 OF 13
DATE  12/12/2026
REVISION  0
TB1. TERMINAL NUMBER = WIRE NUMBER
TERM.
USED FOR
PANEL SIDE
FIELD SIDE
1
120 V HOT
FU18-LOAD, CR6-1
OP STA: SS2-3
2
GROUNDED COMMON
T1-X2
OP STA: TC1-N
JB1: SOL A-2
3
E-STOP TO CR1
CR1-2
OP STA: PB1-2
10
AFTER E-STOP RELAY
CR1-3
JB1: TS1-1
11
TS1 TO PB3
OP STA: PB3-1
JB1: TS1-2
12
PB3 TO PB2
1M-13
OP STA: PB3-2
14
1M COIL
1M-14
OP STA: PB2-4
20
HOT WITH PUMP ON
1M-24
OP STA: PB4-3
JB1: LS1-1
22
BOTH BUTTONS IN
CR5-1
OP STA: PB5-4
23
TO GATE SWITCH
CR5-3, JUMPER TO 26
JB1: LS3-3
25
BUTTONS OUT
CR2-6, CR5-7
OP STA: PB5-2

… (the rest is in the original file)
```
