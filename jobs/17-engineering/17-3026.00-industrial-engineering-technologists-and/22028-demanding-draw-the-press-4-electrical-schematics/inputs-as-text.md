# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CH\_notebook\_p14\_sockets.png

[Open the file](inputs/CH_notebook_p14_sockets.png) · picture, 103 KB

Picture, 1210 x 935 pixels (103 KB).

## CH\_notebook\_p15\_heaters.png

[Open the file](inputs/CH_notebook_p15_heaters.png) · picture, 93 KB

Picture, 1210 x 935 pixels (93 KB).

## Catalog\_pages\_relay\_timer\_switch.pdf

[Open the file](inputs/Catalog_pages_relay_timer_switch.pdf) · PDF, 5 KB

```
--- page 1 of 3 ---
KR3P series plug-in relays
Catalog page 41. Three pole double throw, 10 A, 11 pin octal base.
Pole
Common
Normally closed
Normally open
1
1
4
3
2
6
5
7
3
11
8
9
Coil
2 and 10
Catalog no.
Coil
Coil resistance, nominal
Inrush / sealed
KR3P-24A
24 VAC
72 ohm
4.2 / 2.6 VA
KR3P-120A
120 VAC
2,250 ohm
4.2 / 2.6 VA
KR3P-240A
240 VAC
9,100 ohm
4.2 / 2.6 VA
KR3P-24D
24 VDC
470 ohm
1.2 W
Contacts are break before make. Pin numbers are as marked on the SK11 socket, seen from the wiring
side. Operate 15 ms, release 10 ms, typical.

--- page 2 of 3 ---
TMF-11 multi-function timer
Catalog page 58. Two pole double throw, 10 A, 11 pin octal base, 24 to 240 V AC/DC. Supply on pins 2
and 10.
Pole
Common
Normally closed
Normally open
1
1
4
3
2
11
8
9
Function switches
SW1
SW2
SW3
Function
Operation
off
off
off
A
Time starts when supply is applied. Contacts transfer at the end of
the time and stay transferred until supply is removed.
on
off
off
B
Contacts transfer when supply is applied and time starts. Contacts
return at the end of the time.
off
on
off
C
Repeat cycle, starts with contacts at rest. Equal on and off times.
on
on
off
D
Repeat cycle, starts with contacts transferred. Equal on and off
times.
off
off
on
E
Contacts transfer when the control switch (pins 5 and 6) closes.
Time starts when it opens, contacts return at the end.
on
off
on
F
Contacts transfer for the set time when the control switch (pins 5
and 6) closes.
Range switches
SW4
SW5
Full scale
off
off
3 sec
on
off
30 sec
off
on
10 min
on
on
60 min
Removing the supply resets the timer in every function. Reset time 100 ms. The dial is marked in the
units of the range selected.

--- page 3 of 3 ---
LX-11 limit switch contact block
Catalog page 73. One normally open and one normally closed contact, double break, snap action. The
two circuits are electrically separate.
Terminals
Actuator free
Actuator operated
1 and 2
Closed
Open
3 and 4
Open
Closed
PB-30 pushbutton contact blocks
Catalog page 74. Same terminal markings as LX-11: 1 and 2 normally closed, 3 and 4 normally open.
Mushroom head push-pull operators (PB-30M) are maintained in, pull to release.
```

## Field\_notes\_26-1187.docx

[Open the file](inputs/Field_notes_26-1187.docx) · Word document, 37 KB

#### Field notes, job 26-1187

Massabesic Press Service, Manchester NH  
Site: Suncook Molded Rubber, Press 4 (Penacook 100 ton up-acting, S/N 8714)  
Chidi Harrison, on site Dec 2 and 3, 2026, with Joseph Nunez

##### How it was set when I traced it

DS1 off, my lock and Joseph's lock. FU18 pulled. Table all the way down with the dog sitting on LS1. Front gate up the whole time so I could get at the frame. E-stop button pulled out, heat switch off. Oil and platens at room temperature, gauge at zero.

Ring-out tab has a letter for the condition:

| **Cond.** | **What was different**                                                |
|-----------|-----------------------------------------------------------------------|
| A         | Nothing. Everything plugged in and as above.                          |
| B         | CR2 pulled out of its socket and the right palm button (PB5) held in. |
| C         | CR6 pulled out of its socket. Everything else like A.                 |

##### Reading the survey

Each row is one piece of wire, one end to the other. Tag is what is printed on the wire marker. "None" means no marker on it. Relay and timer terminals are the socket pin numbers. Rows are sorted by device, not by the order I did them.

A few wires go into packed duct and I could not follow them by eye, so I rang them out from the pin to the places they could go.

I started out going by the 1987 print Debra had, then quit because too much has been moved. The coils for CR4, CR6, CR7, CR8 and both timers must have been on sheet 3, which nobody has.

##### Other things

TB2 70 and 71: meter showed 118 V between them with DS1 locked out. Yellow wires. They come through the wall from the EF-2 hood fan starter, which has its own disconnect. We tagged that one out too and then it was dead. EF-2 box terminals 7 and 8 get power when the hood fan starter is in.

Nothing on the right hand side of JB1 is used. JB2 at the back is left over from a chute that was taken off.

V1 nameplate says 3 position, spring centered, all the pump flow goes to tank in center. With no solenoid on, the pilot check holds the table where it is.

Put the relays back, both locks off, FU18 back in on Dec 3 at 3:40 pm. Joseph ran one cycle and it ran. I did not change any wires.

## Press4\_1987\_print\_sheet2.pdf

[Open the file](inputs/Press4_1987_print_sheet2.pdf) · PDF, 473 KB

1 drawn or scanned page (473 KB).

## Press4\_field\_survey\_26-1187.xlsx

[Open the file](inputs/Press4_field_survey_26-1187.xlsx) · Excel workbook, 22 KB

**Sheet: Control wires**

| Suncook Molded Rubber, Press 4 (Penacook Hydraulic 100 ton, S/N 8714)   Field survey   Job 26-1187   C. Harrison   Dec 2-3, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Row | From | Term | Tag on wire | To | Term | AWG | Color | Where | Note |
| 1 | T1 | X2 | 2 | TB1 | 2 | 14 | WHT | Panel |   |
| 2 | T1 | X2 | 2 | CR1 | 10 | 14 | WHT | Panel |   |
| 3 | FU18 | load | 1 | TB1 | 1 | 14 | RED | Panel |   |
| 4 | FU18 | load | 1 | CR1 | 1 | 14 | RED | Panel |   |
| 5 | 1M | 13 | 12 | TB1 | 12 | 16 | RED | Panel |   |
| 6 | 1M | 14 | 14 | TB1 | 14 | 16 | RED | Panel |   |
| 7 | 1M | 14 | 14 | 1M | A1 | 16 | RED | Panel |   |
| 8 | 1M | 23 | 10 | CR1 | 3 | 16 | RED | Panel |   |
| 9 | 1M | 24 | 20 | TB1 | 20 | 14 | RED | Panel |   |
| 10 | 1M | 24 | 20 | 2M | A1 | 14 | RED | Panel |   |
| 11 | 1M | A2 | 13 | 1OL | 95 | 16 | RED | Panel |   |
| 12 | 2M | A1 | 20 | CR4 | 11 | 14 | RED | Panel |   |
| 13 | 2M | A2 | 16 | 2OL | 95 | 16 | RED | Panel |   |
| 14 | 1OL | 96 | 2 | TR2 | 10 | 14 | WHT | Panel |   |
| 15 | 1OL | 96 | 2 | 2OL | 96 | 14 | WHT | Panel |   |
| 16 | 2OL | 96 | 2 | HC1 | A2 | 14 | WHT | Panel |   |
| 17 | HC1 | A1 | 61 | TB1 | 61 | 16 | RED | Panel |   |
| 18 | HC1 | A2 | 2 | HC2 | A2 | 14 | WHT | Panel |   |
| 19 | HC2 | A1 | 62 | TB1 | 62 | 16 | RED | Panel |   |
| 20 | CR1 | 2 | 3 | TB1 | 3 | 16 | RED | Panel |   |
| 21 | CR1 | 3 | 10 | TB1 | 10 | 16 | RED | Panel |   |
| 22 | CR1 | 10 | 2 | CR2 | 10 | 14 | WHT | Panel |   |
| 23 | CR2 | 1 | 22 | CR5 | 1 | 16 | RED | Panel |   |
| 24 | CR2 | 2 | 29 | CR3 | 8 | 16 | RED | Panel |   |
| 25 | CR2 | 3 | 23 | CR5 | 3 | 16 | RED | Panel |   |
| 26 | CR2 | 5 | 27 | CR5 | 2 | 16 | RED | Panel |   |
| 27 | CR2 | 6 | 25 | TB1 | 25 | 16 | RED | Panel |   |
| 28 | CR2 | 9 | 33 | TB1 | 33 | 16 | RED | Panel |   |
| 29 | CR2 | 9 | 33 | CR3 | 3 | 16 | RED | Panel |   |
| 30 | CR2 | 10 | 2 | CR3 | 10 | 14 | WHT | Panel |   |
| 31 | CR2 | 11 | 30 | CR6 | 4 | 16 | RED | Panel |   |
| 32 | CR2 | 11 | 30 | CR3 | 1 | 16 | RED | Panel |   |
| 33 | CR3 | 1 | 30 | CR3 | 6 | 16 | RED | Panel |   |
| 34 | CR3 | 2 | 32 | CR3 | 7 | 16 | RED | Panel |   |
| 35 | CR3 | 3 | 33 | CR4 | 1 | 16 | RED | Panel |   |
| 36 | CR3 | 7 | 32 | TB1 | 32 | 16 | RED | Panel |   |
| 37 | CR3 | 10 | 2 | CR4 | 10 | 14 | WHT | Panel |   |
| 38 | CR3 | 11 | 26 | TB1 | 26 | 16 | RED | Panel |   |
| 39 | CR4 | 1 | 33 | CR4 | 6 | 16 | RED | Panel |   |
| 40 | CR4 | 2 | 42 | TR2 | 3 | 16 | RED | Panel |   |
| 41 | CR4 | 4 | 34 | TB1 | 34 | 16 | RED | Panel |   |
| 42 | CR4 | 6 | 33 | CR7 | 1 | 16 | RED | Panel |   |
| 43 | CR4 | 7 | 44 | TB1 | 44 | 16 | RED | Panel |   |
| 44 | CR4 | 9 | 52 | CR6 | 9 | 16 | RED | Panel |   |
| 45 | CR4 | 10 | 2 | CR5 | 10 | 14 | WHT | Panel |   |
| 46 | CR4 | 11 | 20 | CR5 | 6 | 14 | RED | Panel |   |
| 47 | CR5 | 1 | 22 | TB1 | 22 | 16 | RED | Panel |   |
| 48 | CR5 | 3 | 23 | TB1 | 23 | 16 | RED | Panel |   |
| 49 | CR5 | 6 | 20 | CR6 | 11 | 14 | RED | Panel |   |
| 50 | CR5 | 7 | none | duct | ? | 16 | RED | Panel | no tag, see ring-out |
| 51 | CR5 | 10 | 2 | CR6 | 10 | 14 | WHT | Panel |   |
| 52 | CR6 | 1 | none | duct | ? | 14 | RED | Panel | no tag. Newer wire. Prob 20, old print has 20 there |
| 53 | CR6 | 2 | 51 | CR6 | 7 | 16 | RED | Panel |   |
| 54 | CR6 | 4 | 30 | TB1 | 30 | 16 | RED | Panel |   |
| 55 | CR6 | 6 | 50 | TB1 | 50 | 16 | RED | Panel |   |
| 56 | CR6 | 7 | 51 | TR1 | 3 | 16 | RED | Panel |   |
| 57 | CR6 | 9 | 52 | TB1 | 52 | 16 | RED | Panel |   |
| 58 | CR6 | 10 | 2 | CR7 | 10 | 14 | WHT | Panel |   |

… (79 more rows in the original file)

**Sheet: Power wires**

| Suncook Molded Rubber, Press 4 (Penacook Hydraulic 100 ton, S/N 8714)   Field survey   Job 26-1187   C. Harrison   Dec 2-3, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Row | From | Term | Tag on wire | To | Term | AWG | Color | Note |
| P1 | Plant feed (bus plug 4B) | ph 1 | L1 | DS1 | L1 | 6 | BLK |   |
| P2 | Plant feed (bus plug 4B) | ph 2 | L2 | DS1 | L2 | 6 | BLK |   |
| P3 | Plant feed (bus plug 4B) | ph 3 | L3 | DS1 | L3 | 6 | BLK |   |
| P4 | DS1 | T1 | - | FU1 | line | bus | BLK |   |
| P5 | FU1 | load | 1L1 | PDB1 | 1 | 6 | BLK |   |
| P6 | DS1 | T2 | - | FU2 | line | bus | BLK |   |
| P7 | FU2 | load | 1L2 | PDB1 | 2 | 6 | BLK |   |
| P8 | DS1 | T3 | - | FU3 | line | bus | BLK |   |
| P9 | FU3 | load | 1L3 | PDB1 | 3 | 6 | BLK |   |
| P10 | PDB1 | 1 | 1L1 | FU4 | line | 8 | BLK |   |
| P11 | FU4 | load | 2L1 | 1M | L1 | 8 | BLK |   |
| P12 | PDB1 | 2 | 1L2 | FU5 | line | 8 | BLK |   |
| P13 | FU5 | load | 2L2 | 1M | L2 | 8 | BLK |   |
| P14 | PDB1 | 3 | 1L3 | FU6 | line | 8 | BLK |   |
| P15 | FU6 | load | 2L3 | 1M | L3 | 8 | BLK |   |
| P16 | 1M | T1 | 1T1 | M1 | T1 | 8 | BLK | OL heaters 1OL are on the bottom of 1M |
| P17 | 1M | T2 | 1T2 | M1 | T2 | 8 | BLK |   |
| P18 | 1M | T3 | 1T3 | M1 | T3 | 8 | BLK |   |
| P19 | PDB1 | 1 | 1L1 | FU7 | line | 14 | BLK |   |
| P20 | FU7 | load | 3L1 | 2M | L1 | 14 | BLK |   |
| P21 | PDB1 | 2 | 1L2 | FU8 | line | 14 | BLK |   |
| P22 | FU8 | load | 3L2 | 2M | L2 | 14 | BLK |   |
| P23 | PDB1 | 3 | 1L3 | FU9 | line | 14 | BLK |   |
| P24 | FU9 | load | 3L3 | 2M | L3 | 14 | BLK |   |
| P25 | 2M | T1 | 2T1 | M2 | T1 | 14 | BLK |   |
| P26 | 2M | T2 | 2T2 | M2 | T2 | 14 | BLK |   |
| P27 | 2M | T3 | 2T3 | M2 | T3 | 14 | BLK |   |
| P28 | PDB1 | 1 | 1L1 | FU10 | line | 12 | BLK |   |
| P29 | FU10 | load | 4L1 | HC1 | L1 | 12 | BLK |   |
| P30 | PDB1 | 2 | 1L2 | FU11 | line | 12 | BLK |   |
| P31 | FU11 | load | 4L2 | HC1 | L2 | 12 | BLK |   |
| P32 | PDB1 | 3 | 1L3 | FU12 | line | 12 | BLK |   |
| P33 | FU12 | load | 4L3 | HC1 | L3 | 12 | BLK |   |
| P34 | HC1 | T1 | 3T1 | HJB-U | 3T1 | 12 | BLK | high-temp wire from the box in |
| P35 | HC1 | T2 | 3T2 | HJB-U | 3T2 | 12 | BLK |   |
| P36 | HC1 | T3 | 3T3 | HJB-U | 3T3 | 12 | BLK |   |
| P37 | PDB1 | 1 | 1L1 | FU13 | line | 12 | BLK |   |
| P38 | FU13 | load | 5L1 | HC2 | L1 | 12 | BLK |   |
| P39 | PDB1 | 2 | 1L2 | FU14 | line | 12 | BLK |   |
| P40 | FU14 | load | 5L2 | HC2 | L2 | 12 | BLK |   |
| P41 | PDB1 | 3 | 1L3 | FU15 | line | 12 | BLK |   |
| P42 | FU15 | load | 5L3 | HC2 | L3 | 12 | BLK |   |
| P43 | HC2 | T1 | 4T1 | HJB-L | 4T1 | 12 | BLK |   |
| P44 | HC2 | T2 | 4T2 | HJB-L | 4T2 | 12 | BLK |   |
| P45 | HC2 | T3 | 4T3 | HJB-L | 4T3 | 12 | BLK |   |
| P46 | PDB1 | 1 | 1L1 | FU16 | line | 14 | BLK |   |
| P47 | PDB1 | 2 | 1L2 | FU17 | line | 14 | BLK |   |
| P48 | FU16 | load | 6L1 | T1 | H1 | 14 | BLK |   |
| P49 | FU17 | load | 6L2 | T1 | H4 | 14 | BLK |   |
| P50 | T1 | H2 | - | T1 | H3 | 14 | BLK | link |
| P51 | T1 | X1 | X1 | FU18 | line | 14 | RED |   |
| P52 | T1 | X2 | 2 | GND1 | bar | 14 | WHT | lands on the ground bar with the green wires |
| P53 | DS1 | case | - | GND1 | bar | 8 | GRN |   |
| P54 | M1 | frame | - | GND1 | bar | 10 | GRN |   |
| P55 | M2 | frame | - | GND1 | bar | 14 | GRN |   |
| P56 | Press frame | lug | - | GND1 | bar | 8 | GRN |   |
| P57 | HJB-U | lug | - | GND1 | bar | 12 | GRN |   |
| P58 | HJB-L | lug | - | GND1 | bar | 12 | GRN |   |

… (18 more rows in the original file)

**Sheet: Ring-out**

| Suncook Molded Rubber, Press 4 (Penacook Hydraulic 100 ton, S/N 8714)   Field survey   Job 26-1187   C. Harrison   Dec 2-3, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Conditions A, B, C are in my field notes. Meter leads zeroed. OL = open. |   |   |   |   |   |
| No. | Cond. | Lead 1 | Lead 2 | Ohms | Note |
| R1 | A | TB1-1 | TB1-2 | 235 |   |
| R2 | A | TB1-1 | TB1-3 | 0.5 |   |
| R3 | A | TB1-1 | TB1-10 | OL |   |
| R4 | A | TB1-10 | TB1-11 | 0.3 |   |
| R5 | A | TB1-10 | TB1-20 | OL |   |
| R6 | A | TB1-11 | TB1-12 | 0.3 |   |
| R7 | A | TB1-12 | TB1-14 | OL |   |
| R8 | A | TB1-20 | TB1-28 | 0.4 |   |
| R9 | A | TB1-20 | TB1-25 | 0.9 |   |
| R10 | A | TB1-20 | TB1-50 | OL |   |
| R11 | A | TB1-28 | TB1-25 | 0.5 |   |
| R12 | A | TB1-22 | TB1-23 | OL |   |
| R13 | A | TB1-23 | TB1-26 | 0.1 |   |
| R14 | A | TB1-30 | TB1-33 | 247 |   |
| R15 | A | TB1-30 | TB1-20 | 326 |   |
| R16 | A | TB1-30 | TB1-1 | 0.3 |   |
| R17 | A | TB1-33 | TB1-32 | 2.28k |   |
| R18 | A | TB1-33 | TB1-34 | 0.5 |   |
| R19 | A | TB1-34 | TB1-35 | 0.3 |   |
| R20 | A | TB1-33 | TB1-38 | 250 |   |
| R21 | A | TB1-34 | TB1-38 | 250 |   |
| R22 | A | TB1-44 | TB1-43 | 0.3 |   |
| R23 | A | TB1-50 | TB1-51 | OL |   |
| R24 | A | TB1-60 | TB1-63 | OL |   |
| R25 | A | TB1-1 | TB1-60 | OL |   |
| R26 | A | CR5 pin 7 | TB1-20 | 1.1 |   |
| R27 | A | CR5 pin 7 | TB1-28 | 0.7 |   |
| R28 | A | CR5 pin 7 | TB1-25 | 0.2 |   |
| R29 | A | CR5 pin 7 | CR5 pin 2 | 0.3 |   |
| R30 | B | CR5 pin 7 | TB1-28 | OL |   |
| R31 | B | CR5 pin 7 | TB1-25 | 0.2 |   |
| R32 | B | CR5 pin 7 | CR5 pin 2 | OL |   |
| R33 | A | CR6 pin 1 | TB1-1 | 0.1 |   |
| R34 | A | CR6 pin 1 | TB1-30 | 0.2 | ? |
| R35 | A | CR6 pin 1 | TB1-20 | 326 |   |
| R36 | A | CR6 pin 1 | TB1-10 | OL |   |
| R37 | C | CR6 pin 1 | TB1-1 | 0.1 |   |
| R38 | C | CR6 pin 1 | TB1-30 | OL |   |
| R39 | A | TR1 pin 1 | TB1-50 | 0.2 |   |
| R40 | A | TR1 pin 1 | TB1-20 | OL |   |
| R41 | A | PL3-1 | TB1-42 | 2.48k | wire on the lamp also says 42 |
| R42 | A | PL3-1 | TB1-38 | 0.7 |   |
| R43 | A | TB1-42 | TR2 pin 3 | 0.1 |   |

**Sheet: Devices**

| Suncook Molded Rubber, Press 4 (Penacook Hydraulic 100 ton, S/N 8714)   Field survey   Job 26-1187   C. Harrison   Dec 2-3, 2026 |   |   |   |   |
|---|---|---|---|---|
| Tag | What it is | Where | Rating / terminals | Coil ohms (leads lifted) |
| DS1 | Main disconnect, flange handle, 3P 60 A | Panel |   |   |
| FU1-FU3 | Main fuses, Class J time delay | Panel | 60 A 600 V |   |
| FU4-FU6 | M1 branch, Class RK5 TD | Panel | 40 A 600 V |   |
| FU7-FU9 | M2 branch, Class CC TD | Panel | 3 A 600 V |   |
| FU10-FU12 | Upper platen heat, Class CC | Panel | 15 A 600 V |   |
| FU13-FU15 | Lower platen heat, Class CC | Panel | 15 A 600 V |   |
| FU16, FU17 | T1 primary, Class CC TD | Panel | 5 A 600 V |   |
| FU18 | T1 secondary, midget | Panel | 10 A 250 V |   |
| T1 | Control transformer 1 kVA, 240x480-120 V, 60 Hz | Panel | linked for 480 (H2-H3) | 0.3 sec |
| 1M / 1OL | Pump starter NEMA 1, 3 heater overload, hand reset, aux 13-14 and 23-24 | Panel | 120 V coil | 41 |
| 2M / 2OL | Cooler pump starter NEMA 00, hand reset | Panel | 120 V coil | 148 |
| HC1 | Upper platen contactor, 3P 30 A resistive | Panel | 120 V coil | 63 |
| HC2 | Lower platen contactor, 3P 30 A resistive | Panel | 120 V coil | 64 |
| CR1 | E-stop relay, KR3P-120A | Panel | 3PDT 11 pin | 2250 |
| CR2 | KR3P-120A | Panel | 3PDT 11 pin | 2215 |
| CR3 | KR3P-120A | Panel | 3PDT 11 pin | 2270 |
| CR4 | KR3P-120A | Panel | 3PDT 11 pin | 2240 |
| CR5 | KR3P-120A | Panel | 3PDT 11 pin | 2255 |
| CR6 | KR3P-120A | Panel | 3PDT 11 pin | 2200 |
| CR7 | KR3P-120A | Panel | 3PDT 11 pin | 2260 |
| CR8 | KR3P-120A | Panel | 3PDT 11 pin | 2245 |
| CR9 | KR3P-120A, yellow wires on the coil | Panel | 3PDT 11 pin | 2230 |
| TR1 | Timer TMF-11, sticker "CURE". Switches: 1 off 2 off 3 off, 4 off 5 on. Dial 8.0 | Panel | 120 VAC 11 pin | OL (electronic) |
| TR2 | Timer TMF-11, sticker "BUMP". Switches: 1 on 2 off 3 off, 4 on 5 off. Dial 12 | Panel | 120 VAC 11 pin | OL (electronic) |
| PB1 | Red mushroom, push-pull, "EMERGENCY STOP" | Op. sta. | terminals 1-2 |   |
| PB2 | Green flush "PUMP START" | Op. sta. | 3-4 |   |
| PB3 | Red extended "PUMP STOP" | Op. sta. | 1-2 |   |
| PB4 | Left palm button, guarded, black | Op. sta. | 1-2 and 3-4 |   |
| PB5 | Right palm button, guarded, black | Op. sta. | 1-2 and 3-4 |   |
| PB6 | Flush "OPEN PRESS" | Op. sta. | 3-4 |   |
| SS2 | 2 position "HEAT OFF-ON" | Op. sta. | 3-4, closed in ON |   |
| PL1 | White "CONTROL POWER", transformer type | Op. sta. | 120 V | 262 |
| PL2 | Green "PUMP ON", transformer type | Op. sta. | 120 V | 258 |
| PL3 | Amber, no legend plate, transformer type, newer than the rest | Op. sta. | 120 V | 265 |
| PL4 | Red "HEAT ON", transformer type | Op. sta. | 120 V | 260 |
| TC1 | Upper platen temperature controller, type J, output relay on 1-2, closes to heat | Op. sta. door | 120 V, L and N | OL (electronic) |
| TC2 | Lower platen temperature controller, same, new Oct 2026 | Op. sta. door | 120 V, L and N | OL (electronic) |
| LS1 | Roller lever, LX-11 block. Dog on bottom of table | Frame | 1-2 and 3-4 |   |
| LS2 | Roller lever, LX-11 block. Upper cam | Frame | 1-2 and 3-4 |   |
| LS3 | Roller plunger, LX-11 block. Front gate | Frame | 3-4 used |   |
| LS4 | Roller lever, LX-11 block. Middle cam | Frame | 1-2 used |   |
| PS1 | Pressure switch, SPDT, on the ram line | Frame | C, NC, NO. Scale set at 2200 psi |   |
| TS1 | Oil tank thermostat, opens on rise, 140 F | Frame tank | 1-2 |   |
| SOL A | Main valve V1, end stamped A, pipes to ram bottom. V1 is 3 position, spring centered, pump goes to tank in center | Frame | 120 V 60 Hz | 21.6 |
| SOL B | Main valve V1, end stamped B, pipes to pull-back cylinders | Frame | 120 V 60 Hz | 21.9 |
| SOL C | Fast approach valve V2, single, spring return | Frame | 120 V 60 Hz | 22.1 |
| CV1 | Pilot check block between V1 and the ram. No coil, no wires | Frame |   |   |

**Sheet: Motors &amp; heaters**

| Suncook Molded Rubber, Press 4 (Penacook Hydraulic 100 ton, S/N 8714)   Field survey   Job 26-1187   C. Harrison   Dec 2-3, 2026 |   |   |
|---|---|---|
| Item | Reading | Value |
| M1 | Nameplate | 15 HP, 3 ph, 60 Hz, 230/460 V, 42/21 A, 1765 rpm, SF 1.15, 254T. 9 lead, joined for 460 |
| M1 | T1-T2, T2-T3, T3-T1 | 0.8 / 0.8 / 0.8 ohm at the bottom of 1M |
| M2 | Nameplate | 1/2 HP, 3 ph, 60 Hz, 230/460 V, 2.2/1.1 A, 1725 rpm |
| M2 | T1-T2, T2-T3, T3-T1 | 24.1 / 24.0 / 24.1 ohm at the bottom of 2M |
| Elements E1-E12 | Stamped on each end cap | 1500 W 240 V. Six per platen. E1-E6 upper, E7-E12 lower |
| Upper platen | 3T1-3T2 | 51.2 ohm at the bottom of HC1 |
| Upper platen | 3T2-3T3 | 51.3 ohm |
| Upper platen | 3T3-3T1 | 51.1 ohm |
| Lower platen | 4T1-4T2 | 76.8 ohm at the bottom of HC2 |
| Lower platen | 4T2-4T3 | 153.7 ohm |
| Lower platen | 4T3-4T1 | 76.9 ohm |

## Press\_4\_log.xlsx

[Open the file](inputs/Press_4_log.xlsx) · Excel workbook, 7 KB

**Sheet: Press 4**

| PRESS 4 LOG   (Penacook 100 ton, S/N 8714) |   |   |   |
|---|---|---|---|
| Date | Hours | What was done / what happened | By |
| 1996-08-12 |   | (typed over from the paper book) Second set of contacts on LS1 brought into the palm button circuit so it will not re-arm until the table is all the way down. | RB |
| 2004-03-02 | 2 | Ram packing replaced. | RB |
| 2009-05-18 | 6 | Front gate installed. LS3 wired in with the palm buttons, both buttons won't do anything with the gate up. | outside |
| 2011-10-06 | 5 | Fume hood EF-2 over 3 and 4. Heat on #4 now needs the hood fan running, relay CR9 added in the panel. | outside |
| 2012-02-21 | 1 | Cooler pump seal. | JN |
| 2013-06-11 | 1.5 | PL2 bulb. Starter 1M contacts dressed. | JN |
| 2014-03-03 | 0 | Pump tripped on heat twice this week in the middle of cures, cure clock went back to zero both times and nobody knew how long parts had been in. 2 loads of 70 duro scrapped. | DK |
| 2014-03-08 | 6 | A. Vargas (electrician) in on Saturday. Cure clock keeps its place now if the pump quits. Also added amber light on the buttons box. | DK |
| 2014-03-10 | 0.5 | Tried it, stopped the pump 2 min into a cure and started it again, clock kept going. Good. | JN |
| 2015-09-22 | 3 | Oil change, 68 AW. Both filters. | JN |
| 2016-12-05 | 2 | HC1 contactor replaced, same kind. | JN |
| 2018-04-17 | 4 | Hose to pull-back cylinder, left side. | JN |
| 2019-08-26 | 1 | Bump timer dead. New one is the kind with the little switches, fits the same socket. Dial set to 12 same as the old one. | JN |
| 2019-09-04 | 0 | Second shift: she bumps as soon as the gauge gets to 2200 and then goes right back up. Used to sit a while first. Parts look OK. | TL |
| 2020-01-15 | 2 | Pilot check CV1 rebuilt, was drifting down during cure. Valve clicks on about every 15 sec now to top up, was every 4. | JN |
| 2021-11-09 | 0.5 | Flash hung up on the bottom mold half when it bumped. I hit the E-stop, cleared it, pulled the button out, hit PUMP START and the table came up on its own. | TL |
| 2021-11-10 | 1.5 | Checked Tammy's report. Hit the E-stop with the table halfway up, 4 times, restarted the pump. Table stayed put every time. Could not repeat. | JN |
| 2022-06-14 | 0.5 | LS3 on the gate dropping out on the way up, roller is worn. Running again. Ordered a switch. | JN |
| 2022-12-01 | 3 | Oil change, filters. | JN |
| 2023-07-19 | 1 | PS1 drifted to 2050, reset to 2200 on the scale and checked on the gauge. Comes back on about 2000. | JN |
| 2024-02-08 | 0.5 | PL1 bulb. | JN |
| 2025-05-29 | 2 | Palm button PB5 replaced, both contact blocks. | JN |
| 2026-09-15 | 0 | Bottom platen slow to come up in the morning, top is at 340 by 6:40, bottom not till almost 8. | TL |
| 2026-10-07 | 2 | New controller on the bottom platen (TC2). Thermocouple checked in boiling water, fine. | JN |
| 2026-10-09 | 0 | Bottom still slow with the new controller. | TL |
| 2026-12-02 | 0 | Press down for Massabesic to trace wiring, 2 days. | JN |

## Press\_4\_setup\_sheet\_revD.docx

[Open the file](inputs/Press_4_setup_sheet_revD.docx) · Word document, 37 KB

#### PRESS 4 SETUP AND OPERATING SHEET

Suncook Molded Rubber, Pembroke NH Sheet P4-01 rev D March 5, 2012 Posted at press

##### Settings

| **Item**   | **Setting**                                                   |
|------------|---------------------------------------------------------------|
| Stroke     | 14 in., table moves up to close                               |
| LS1        | Table all the way down                                        |
| LS2        | Trips 1/4 in. before mold is closed, stays tripped above that |
| LS4        | Trips 1 in. before mold is closed, stays tripped above that   |
| LS3        | Front gate down                                               |
| PS1        | 2200 psi (100 ton)                                            |
| Cure timer | See job card, 8 min for most 60 and 70 duro gaskets           |
| Bump timer | 12 sec                                                        |
| Platens    | 340 F, both                                                   |

##### Running it

1.  Hood fan on. Heat switch ON. Wait for both platens to reach 340 F.

2.  Push PUMP START. Green light on.

3.  Load the mold. Pull the gate down.

4.  Push and hold both CLOSE buttons. Table comes up fast, then slows down just before it closes. You can let go once it has slowed down.

5.  Press goes to 2200 psi and the cure time starts.

6.  12 seconds after it reaches pressure the table bumps one time: drops about 1 in. to let the gas out, then closes again by itself.

7.  When the cure time is up the table goes all the way down by itself and stops.

8.  Lift the gate, unload. Both buttons have to be let go before it will close again.

##### Stopping it

OPEN PRESS takes the table down any time the pump is running.

EMERGENCY STOP turns off the pump and all valves. To go again, pull the button out and push PUMP START. The table will not move until both CLOSE buttons are pushed.

If the pump quits during a cure call maintenance.

## Wei\_Esposito\_drawing\_notes.docx

[Open the file](inputs/Wei_Esposito_drawing_notes.docx) · Word document, 37 KB

#### Drawing notes for Press 4

To: Debra Kelly, Suncook Molded Rubber  
From: Wei Esposito, Esposito Controls, Nashua NH  
Date: December 7, 2026

Debra, here is what I need from whoever draws this up. I start on the PLC program January 4 and I will be working only from these sheets, so I will not have seen the press. The relays come out. The motor starters, contactors, valves, switches and buttons stay.

1.  Drawings 11 x 17 landscape. PDF to print from, and DXF of the same sheets (AutoCAD 2010 or newer) so I can edit them.

2.  Ladder type, American (NEMA) symbols, not IEC. Smallest lettering 0.10 in. on the 11 x 17.

3.  Power and control both, every device that is wired today, down to the fuses and the heater elements.

4.  On each device: its tag, what it does, and the terminal number on each side. On each wire: the number. I will be landing wires from this.

5.  Title block with Suncook Molded Rubber, Press 4, S/N 8714, drawing numbers SMR-P4-E01 and up, sheet x of y, date, revision 0.

6.  Last sheet: a sequence chart. Steps of one normal automatic cycle across the top, starting and ending with the pump running and the table down. Down the side every relay, timer, starter and solenoid, marked on or off in each step. For each step say what ends it. Assume the operator lets go of the buttons as soon as the sheet says he can, and leave the heat circuit out.

I do not need a panel layout, a parts list or a price. If you have a question for me, put it in the cover note and I will sort it out with Joseph before the 4th.

Thanks,  
Wei
