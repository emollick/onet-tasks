# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Project\_Data\_Sheet.pdf

[Open the file](inputs/26-0417_Project_Data_Sheet.pdf) · PDF, 4 KB

```
26-0417 Project Data Sheet
Page 1
PROJECT DATA SHEET
Sims Bayou Engineers. Updated November 13, 2026.
Project
Client and project
Lockwood Toxicology Laboratories, Houston Laboratory Relocation
SBE project no.
26-0417
Address
South Loop Commerce Park, Building C, 7340 Almeda Genoa Road, Houston, Texas 77075
Architect
Ybarra Stroud Architects, project 2614
Work
Build-out of an existing single-story shell as a toxicology testing laboratory, 22,400 sq ft. One tenant.
New fire alarm and sprinklers throughout.
This issue
Issued for Bid, November 23, 2026
Bid and construction
Private work, three invited general contractors. Bids due December 15, 2026. Substantial completion
July 30, 2027. The Owner occupies the new building while the current lab stays open 60 days.
Engineer of record for
Division 28
Luz Ramirez, P.E.
Codes in force on the permit application (filed August 14, 2026)
Subject
Edition
Building and fire
2021 International Building Code and 2021 International Fire Code, with City of Houston
amendments
Electrical
NFPA 70, 2023
Fire alarm
NFPA 72, 2019
Fire doors
NFPA 80, 2019
Accessibility
2012 Texas Accessibility Standards
Occupancy and construction
Business Group B, Type IIB, sprinklered to NFPA 13. Control areas are separated by 1-hour fire
barriers as shown on TY-101.
Project manual sections that touch Division 28
Number
Title
Author
01 25 00
Substitution Procedures
YSA
01 33 00
Submittal Procedures
YSA
01 77 00
Closeout Procedures
YSA
01 78 23
Operation and Maintenance Data
YSA
01 79 00
Demonstration and Training
YSA
07 84 00
Firestopping
YSA
08 11 13
Hollow Metal Doors and Frames
YSA
08 36 13
Sectional Doors
YSA
08 42 26
All-Glass Entrances
YSA
08 71 00
Door Hardware
Hardware consultant
26 05 33
Raceways and Boxes for Electrical Systems
SBE
27 05 26
Grounding and Bonding for Communications Systems
SBE
27 05 28
Pathways for Communications Systems
SBE
27 15 00
Communications Horizontal Cabling
SBE
27 51 23
Intercommunications and Program Systems
SBE
28 10 00
Access Control
SBE
28 20 00
Video Surveillance
SBE
28 46 00
Fire Detection and Alarm
SBE
Ambient conditions
Interior spaces 68 to 75 degrees F. The Dock is not conditioned, design range 25 to 105 degrees F. Exterior readers face
west (100A), south (101A), east (109A) and north (137C). None has a canopy except 101A.
```

## 26-0417\_Security\_Meeting\_Minutes\_2026-11-05.docx

[Open the file](inputs/26-0417_Security_Meeting_Minutes_2026-11-05.docx) · Word document, 40 KB

#### Meeting Minutes: Access Control Door Operations

[TABLE]

##### 1. Platform and credentials

1.1 Lockwood runs LenelS2 OnGuard 8.2 on a server in San Antonio, support agreement current. Houston goes onto that server over the WAN. No new server, no second software package. Roger will not consider alternates on the software.

1.2 Door controllers to be the open Mercury type that OnGuard supports natively, LenelS2 or Mercury label. Nothing proprietary to one dealer.

1.3 Doors have to keep working with full card and schedule decisions if the WAN is down. Roger wants at least 50,000 events held at the panel until it reconnects.

1.4 Reader licenses: 64 on the system today. San Antonio uses 38, the current Houston lab uses 14. The current lab keeps running for 60 days after the new one opens, so nothing is freed up in time. The reseller sells reader licenses in blocks of 16. Licenses for the new building are to be in the contract. No licenses for spare ports.

1.5 Cards: all staff were re-issued HID Seos cards in 2025, 13.56 MHz, Corporate 1000 48-bit format. Same cards at the new building. Nothing prox anywhere, 125 kHz to be off in the readers. No phone credentials for now, so Bluetooth off.

1.6 Readers: HID Signo, to match San Antonio. No alternates. Roger wants OSDP with Secure Channel on every reader and no default keys left in place.

1.7 Add 150 new cards, same format, numbers continuing from the last block. Roger gives the start number and facility code after award.

1.8 Leave 20 percent spare reader capacity in the panel, hardware installed.

##### 2. Hours

2.1 The lab runs around the clock. Day shift about 30 people. Night shift is three.

2.2 Front doors 101A: unlocked Monday to Friday 7:30 a.m. to 5:00 p.m., locked on Lockwood holidays. They must not unlock in the morning until someone on the staff has used a card at 101A. Card at all other times.

2.3 Staff entry 100A: card only Monday to Friday 6:00 a.m. to 6:00 p.m. Card and PIN at all other times.

2.4 All other controlled doors stay locked at all hours.

##### 3. Individual doors

3.1 Reception can release 101C and 101D from two buttons at the desk. One button per door, momentary.

3.2 105A: staff carry specimens from Collection into the corridor. Donors must not get through. Staff coming back from the corridor do not need a card.

3.3 Courier entry: 109A and 109B are never open at the same time in normal use. If one is open or unlocked, a card at the other is refused. Getting out is never blocked. Contract couriers have their own cards, good at 109A and 109B only. Couriers without a card call on the intercom, and Receiving can release 109A from the intercom master. Receiving does not release 109B remotely. They walk over and open it.

3.4 122A Controlled Standards: card and PIN to enter at all times. Card on the inside to log people out, so there is a record of who is in the room. If someone walks out without a card the door still opens, and the system logs it and alarms. Terry does not want a two-person rule, night shift is too small.

3.5 114A: card and PIN at all times. IT group only.

3.6 137A: drivers stay in the Dock. Card from Dock into the corridor. Free from the corridor to the Dock.

3.7 137C: drivers use the intercom. Receiving releases 137C from the intercom master. Staff use a card.

3.8 100B, 115A, 115B: exits only. Any opening alarms at once and sounds at the door until someone resets it with a key at the door or from OnGuard.

3.9 130B: solvent delivery every other Wednesday, opened from inside. Alarm on opening unless Receiving has masked the point in OnGuard. No sounder.

3.10 137B overhead door: alarm if open outside Monday to Friday 7:00 a.m. to 6:00 p.m.

3.11 121B between the two labs: not controlled. Free both ways.

##### 4. Timing

Unlock time after a valid card is 5 seconds everywhere, 15 seconds for cardholders flagged for extended access. The held-open time below is doubled for those cardholders.

| **Doors**            | **Held-open alarm after** |
|----------------------|---------------------------|
| 101A (when locked)   | 45 seconds                |
| 109A, 109B           | 20 seconds                |
| 114A, 122A           | 15 seconds                |
| 137A, 137C           | 90 seconds                |
| All other card doors | 30 seconds                |

##### 5. Alarms and monitoring

5.1 Forced door and held door alarm at every card door. A normal exit must not cause a forced door alarm.

5.2 Alarms show on the OnGuard client at Receiving 110 and in San Antonio. Lockwood supplies both PCs and has the client licenses.

5.3 E-mail to the on-call address within 1 minute for: forced door at any exterior door, anything at 122A, and loss of power or low battery at the panel.

5.4 Point names in OnGuard start HOU2, then the door number, then the function. Example: HOU2-110A-RDR. Roger has the suffix list and gives it out after award.

5.5 The current Houston lab is HOU1 and is not touched by this contract.

##### 6. Service

6.1 Two-year warranty, parts and labor. Four-hour on-site response, any day, for exterior doors, 122A and the panel. Next business day for everything else.

6.2 Training: two sessions of 4 hours, one for administrators and one for Receiving and reception. Recorded, recording to Lockwood.

6.3 Spares handed over: one card reader, one keypad reader, one two-door interface module, one lock power fuse kit.

6.4 Roger wants to be there for the door testing. All 25 openings, not a sample.

6.5 At turnover Lockwood gets all passwords, encryption keys and a panel configuration backup. The installer keeps no remote access.

##### 7. Not in this section

7.1 Cameras are Section 28 20 00. Intercom is 27 51 23. The alarm system on the standards cabinet inside 122 is Lockwood's own vendor and not in the contract.

7.2 Cameras will be called up from door alarms in OnGuard by the Section 28 20 00 installer. Access control installer only has to make the alarm points available.

Minutes by Chidi Carlson

## 26-0417\_TY-101\_Security\_Plan\_95CD.pdf

[Open the file](inputs/26-0417_TY-101_Security_Plan_95CD.pdf) · PDF, 14 KB

```
CORRIDOR  100
LOBBY
101
CONFERENCE
103
OPEN OFFICE
104
COLLECTION
105
COLL TLT
106
COLL TLT
107
SUPPLY STOR
108
COURIER VEST
109
SPECIMEN RECEIVING
110
CORRIDOR  111
RECV OFFICE
112
SPECIMEN STORAGE
113
MDF
114
CORRIDOR  115
SCREENING LAB
120
CONFIRMATION LAB
121
CTRL STANDARDS
122
SOLVENT STOR
130
GAS CYL
131
MECH/ELEC
132
BREAK
133
MEN
134
WOMEN
135
RECORDS
136
DOCK
137
100A
EL
DC
CK
100B
DC
LS
101A
ML
ML
DC
DC
PB
MS
CR
101C
EL
DC
CR
101D
EL
DC
CR
103A
104A
105A
EL
DC
CR
106A
107A
108A
109A
EL
DC
CR
109B
ES
DC
CR
110A
EL
DC
CR
110B
EL
DC
CR
112A
113A
EL
DC
CR
114A
EL
DC
CK
115A
DC
LS
115B
DC
LS
120A
EL
DC
CR
120B
EL
DC
CR
121A
EL
DC
CR
121B
121C
EL
DC
CR
122A
EL
DC
CK
130A
EL
DC
CR
130B
DC
131A
132A
133A
134A
135A
136A
EL
DC
CR
137A
EL
DC
CR
137B
DC
137C
EL
DC
CR
CR
RB
RB
RECEPTION DESK
IC
IC
ICM
ACP-1
DATA RACK
160'-0"
140'-0"
VISITOR PARKING
TRUCK COURT
STAFF PARKING (WEST LOT)
COURIER DRIVE
SECURITY DEVICE PLAN
SCALE: 1/8" = 1'-0" (36 x 24 SHEET)
N
LEGEND
CR
CARD READER, 13.56 MHz, SURFACE MOUNT
CK
CARD READER WITH KEYPAD
DC
DOOR POSITION CONTACT (ONE PER LEAF)
EL
ELECTRIFIED LOCK OR EXIT DEVICE BY 08 71 00, WITH INTEGRAL REQUEST-TO-EXIT SWITCH
ES
ELECTRIC STRIKE BY 08 71 00. REQUEST-TO-EXIT SWITCH IS IN THE EXIT DEVICE
ML
MAGNETIC LOCK
MS
REQUEST-TO-EXIT MOTION SENSOR, EGRESS SIDE
PB
EXIT PUSH BUTTON, EGRESS SIDE
LS
LOCAL SOUNDER AT EXIT-ONLY DOOR
RB
DESK RELEASE BUTTON
IC
VIDEO INTERCOM DOOR STATION BY 27 51 23
ICM
VIDEO INTERCOM MASTER STATION BY 27 51 23
1-HOUR FIRE BARRIER
000A
DOOR NUMBER. SEE A-601
GENERAL NOTES
1.  DOOR OPERATION IS NOT SHOWN ON THIS SHEET. SEE SECTION 28 10 00.
2.  MOUNT READERS WITH CENTERLINE AT 44" AFF, STRIKE SIDE OF FRAME.
3.  HOME RUN EVERY OPENING TO ACP-1 IN MDF 114. NO SPLICES. NO FIELD PANELS
     ABOVE CEILINGS.
4.  SPACE ABOVE CEILINGS IS A RETURN AIR PLENUM THROUGHOUT.
5.  120 V CIRCUITS TO ACP-1 ARE ON E-201. CONDUIT, BOXES AND STUB-UPS ARE ON E-202.
6.  PATHWAYS AND J-HOOKS ARE ON T-101.
7.  CAMERAS ARE ON TY-102.
8.  ACP-1: ONE WALL FIELD, 8'-0" W x 8'-0" H FIRE-RETARDANT PLYWOOD BACKBOARD,
     36" CLEAR IN FRONT.
9.  SEAL PENETRATIONS OF THE 1-HOUR BARRIERS PER SECTION 07 84 00.
ACCESS CONTROL RISER (NTS)
ACP-1, MDF 114
INTELLIGENT SYSTEM CONTROLLER
READER INTERFACE MODULES
INPUT / OUTPUT MODULES
24 VDC LOCK POWER, FUSED DISTRIBUTION
12 VDC CONTROLLER AND READER POWER
STANDBY BATTERIES
OWNER LAN SWITCH
(DATA RACK)
FIRE ALARM RELAY
BY 28 46 00
120 V, 2 CKTS
BY DIV 26
READERS
DC, MS, PB, LS, RB,
REQ-TO-EXIT SW
EL, ES, ML
OWNER ONGUARD
SERVER (SAN ANTONIO)
SIMS BAYOU ENGINEERS
MEP, Technology and Security Design
4100 Griggs Road, Suite 210
Houston, Texas 77021
ARCHITECT
Ybarra Stroud Architects
Houston, Texas
LOCKWOOD TOXICOLOGY
LABORATORIES
Houston Laboratory Relocation
South Loop Commerce Park, Building C
7340 Almeda Genoa Road
Houston, Texas 77075
ISSUED
50% DD          08/21/2026
95% CD          11/12/2026
NOT FOR CONSTRUCTION
Interim review document. Not for regulatory
approval, permitting or construction.
Luz Ramirez, P.E.
SBE PROJECT NO. 26-0417
DRAWN: C. CARLSON
CHECKED: L. RAMIREZ
SECURITY DEVICE PLAN
TY-101
```

## 2614\_08\_71\_00\_Hardware\_Sets\_Extract.pdf

[Open the file](inputs/2614_08_71_00_Hardware_Sets_Extract.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
2614 Lockwood Toxicology Laboratories
08 71 00 - 1
SECTION 08 71 00 - DOOR HARDWARE
Extract: articles 3.06 and 3.07. Draft for Issued for Bid, November 12, 2026. Prepared by the hardware consultant, A.
Butler, for Ybarra Stroud Architects.
3.06 ELECTRIFIED HARDWARE
A. Furnish and install the electrified locks, exit devices, strikes and through-wire hinges listed as 08 71 00 below. Leave
the factory leads accessible at the hinge-side or strike-side frame box.
B. Section 28 10 00 furnishes 24 VDC power, control, cable and terminations at the frame box for all electrified hardware.
Motorized latch retraction devices carry their own motor controller in the device. No separate manufacturer power supply
is needed.
C. Section 28 10 00 furnishes and installs magnetic locks, door contacts, readers, sensors and push buttons.
D. Check every opening for mechanical operation before Section 28 10 00 connects power. Attend the first power-up of
each hardware set.
3.07 HARDWARE SETS (OPENINGS WITH ACCESS CONTROL OR MONITORING)
HW-01 Pair, all-glass
Doors: 101A
Qty
Item
Furnished by
Electrical, each
2 ea
Top and bottom pivot sets
By 08 42 26
2 ea
Offset pulls, full height
By 08 42 26
2 ea
Closers, concealed overhead
08 71 00
2 ea
Magnetic lock, 1,200 lbf class, with armature bracket for glass rail
By 28 10 00
Allow 0.30 A each at 24
VDC
1 lot
Request-to-exit sensor and push button
By 28 10 00
Operation of hardware: No latching or bolting hardware on this pair. Magnetic locks are the only lock.
HW-02 Exterior, entry
Doors: 100A, 109A, 137C
Qty
Item
Furnished by
Electrical, each
3 ea
Hinges, ball bearing, non-removable pin
08 71 00
1 ea
Electric through-wire hinge
08 71 00
1 ea
Rim exit device, motorized latch retraction, request-to-exit switch. Von
Duprin 99NL-QEL-RX
08 71 00
24 VDC, 1.0 A inrush, 0.15
A holding
1 ea
Rim cylinder, restricted keyway
08 71 00
1 ea
Closer, weatherstrip, sweep, threshold
08 71 00
Operation of hardware: Latched without power. Key or card retracts the latch. Push bar always exits.
HW-03 Exterior, exit only
Doors: 100B, 115A, 115B, 130B
Qty
Item
Furnished by
Electrical, each
3 ea
Hinges, ball bearing, non-removable pin
08 71 00
1 ea
Rim exit device, exit only, no trim. Von Duprin 99EO
08 71 00
1 ea
Closer, weatherstrip, sweep, threshold
08 71 00
Operation of hardware: Mechanical. Push bar always exits.

--- page 2 of 3 ---
2614 Lockwood Toxicology Laboratories
08 71 00 - 2
HW-04 Interior, card access
Doors: 101C, 101D, 105A, 110A, 110B, 113A, 121A, 121C, 136A, 137A
Qty
Item
Furnished by
Electrical, each
2 ea
Hinges
08 71 00
1 ea
Electric through-wire hinge
08 71 00
1 ea
Electrified mortise lock, storeroom function, locked when
de-energized, request-to-exit switch. Schlage L9080EU-RX
08 71 00
24 VDC, 0.22 A
1 ea
Closer, stop, silencers
08 71 00
Operation of hardware: Outside lever locked without power. Inside lever always retracts the latch.
HW-05 Interior, card access, 45-minute label
Doors: 120A, 120B, 130A
Qty
Item
Furnished by
Electrical, each
2 ea
Hinges, steel ball bearing
08 71 00
1 ea
Electric through-wire hinge, steel
08 71 00
1 ea
Electrified mortise lock, storeroom function, locked when
de-energized, request-to-exit switch, fire label. Schlage L9080EU-RX
08 71 00
24 VDC, 0.22 A
1 ea
Closer, smoke seal, stop
08 71 00
Operation of hardware: Outside lever locked without power. Inside lever always retracts the latch. Door self-closes and latches.
HW-06 Interior, card and PIN
Doors: 114A, 122A
Qty
Item
Furnished by
Electrical, each
2 ea
Hinges, non-removable pin
08 71 00
1 ea
Electric through-wire hinge, non-removable pin
08 71 00
1 ea
Electrified mortise lock, storeroom function, locked when
de-energized, request-to-exit switch. Schlage L9080EU-RX
08 71 00
24 VDC, 0.22 A
1 ea
Cylinder, restricted keyway, keyed different, not on building master
08 71 00
1 ea
Closer, latch guard, stop
08 71 00
Operation of hardware: As HW-04.
HW-07 Interior, courier vestibule
Doors: 109B
Qty
Item
Furnished by
Electrical, each
3 ea
Hinges
08 71 00
1 ea
Rim exit device, night latch trim, request-to-exit switch. Von Duprin
99NL-RX
08 71 00
1 ea
Electric strike for rim exit device, locked when de-energized. HES
9600
08 71 00
24 VDC, 0.25 A
1 ea
Electric through-wire hinge for request-to-exit switch
08 71 00
1 ea
Closer, stop
08 71 00
Operation of hardware: Strike locked without power. Push bar on the Receiving side always exits to the vestibule. From the vestibule,
card or key.
HW-14 Sectional overhead door
Doors: 137B
All hardware and operator by Section 08 36 13. Door contact by Section 28 10 00.

--- page 3 of 3 ---
2614 Lockwood Toxicology Laboratories
08 71 00 - 3
Mechanical sets without access control
Set
Function
Doors
HW-10
Passage
103A, 104A, 133A
HW-11
Privacy with indicator
106A, 107A
HW-12
Storeroom, keyed
108A, 112A, 131A, 132A
HW-13
Push, pull, closer
134A, 135A
HW-15
Passage, closer, smoke seal, 45-minute label
121B
```

## 2614\_A-601\_Door\_Schedule\_RevC.xlsx

[Open the file](inputs/2614_A-601_Door_Schedule_RevC.xlsx) · Excel workbook, 10 KB

**Sheet: A-601 Door Schedule**

| DOOR AND FRAME SCHEDULE |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lockwood Toxicology Laboratories - Houston Laboratory Relocation  \|  YSA Project 2614  \|  Sheet A-601 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% Construction Documents  \|  Rev. C  \|  November 12, 2026  \|  Ybarra Stroud Architects |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DOOR NO. | FROM | TO | WIDTH | HEIGHT | THK | DOOR MATL | DOOR TYPE | GLAZING | FRAME MATL | LABEL | HDWR SET | ACCESS CTRL | REMARKS |
| 100A | EXTERIOR | CORRIDOR 100 | 3'-0" | 7'-0" | 1 3/4" | HM-INS | G | 1" INS | HM | - | HW-02 | CR/KP | Staff entry, west lot |
| 100B | EXTERIOR | CORRIDOR 100 | 3'-0" | 7'-0" | 1 3/4" | HM-INS | F | - | HM | - | HW-03 | MON | Exit only. No exterior trim |
| 101A | EXTERIOR | LOBBY 101 | PR 3'-0" | 8'-0" | 1/2" | GL | AG | 1/2" TEMP | ALUM HDR | - | HW-01 | CR | Main entry. All-glass pair, top &amp; bottom rails |
| 101C | LOBBY 101 | CORRIDOR 100 | 3'-0" | 7'-0" | 1 3/4" | WD | N | 1/4" TEMP | HM | - | HW-04 | CR | Desk release |
| 101D | LOBBY 101 | COLLECTION 105 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-04 | CR | Desk release |
| 103A | LOBBY 101 | CONFERENCE 103 | 3'-0" | 7'-0" | 1 3/4" | WD | FG | 1/4" TEMP | ALUM | - | HW-10 | - |   |
| 104A | CORRIDOR 100 | OPEN OFFICE 104 | 3'-0" | 7'-0" | 1 3/4" | WD | N | 1/4" TEMP | HM | - | HW-10 | - |   |
| 105A | COLLECTION 105 | CORRIDOR 100 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-04 | CR | Reader on Collection side |
| 106A | COLLECTION 105 | COLL TLT 106 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-11 | - | Water shutoff per P-sheets |
| 107A | COLLECTION 105 | COLL TLT 107 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-11 | - | Water shutoff per P-sheets |
| 108A | CORRIDOR 100 | SUPPLY STOR 108 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-12 | - |   |
| 109A | EXTERIOR | COURIER VEST 109 | 3'-0" | 7'-0" | 1 3/4" | HM-INS | G | 1" INS | HM | - | HW-02 | CR | Courier entry. Video intercom by 27 51 23 |
| 109B | COURIER VEST 109 | SPEC RECEIVING 110 | 3'-0" | 7'-0" | 1 3/4" | HM | N | 1/4" TEMP | HM | - | HW-07 | CR | Interlock w/ 109A |
| 110A | CORRIDOR 100 | SPEC RECEIVING 110 | 3'-6" | 7'-0" | 1 3/4" | HM | N | 1/4" TEMP | HM | - | HW-04 | CR |   |
| 110B | SPEC RECEIVING 110 | SPECIMEN STOR 113 | 3'-6" | 7'-0" | 1 3/4" | HM | F | - | HM | - | HW-04 | CR |   |
| 112A | SPEC RECEIVING 110 | RECV OFFICE 112 | 3'-0" | 7'-0" | 1 3/4" | WD | N | 1/4" TEMP | HM | - | HW-12 | - |   |
| 113A | CORRIDOR 111 | SPECIMEN STOR 113 | 3'-6" | 7'-0" | 1 3/4" | HM | F | - | HM | - | HW-04 | CR |   |
| 114A | CORRIDOR 115 | MDF 114 | 3'-0" | 7'-0" | 1 3/4" | HM | F | - | HM | - | HW-06 | CR/KP |   |
| 115A | EXTERIOR | CORRIDOR 115 | 3'-0" | 7'-0" | 1 3/4" | HM-INS | F | - | HM | - | HW-03 | MON | Exit only. No exterior trim |
| 115B | EXTERIOR | CORRIDOR 115 | 3'-0" | 7'-0" | 1 3/4" | HM-INS | F | - | HM | - | HW-03 | MON | Exit only. No exterior trim |
| 120A | CORRIDOR 100 | SCREENING LAB 120 | 3'-6" | 7'-0" | 1 3/4" | HM | N | FR CERAMIC | HM | 45 MIN | HW-05 | CR | Control area separation |
| 120B | CORRIDOR 115 | SCREENING LAB 120 | 3'-6" | 7'-0" | 1 3/4" | HM | N | FR CERAMIC | HM | 45 MIN | HW-05 | CR | Control area separation |
| 121A | CORRIDOR 100 | CONFIRM LAB 121 | 3'-6" | 7'-0" | 1 3/4" | HM | N | 1/4" TEMP | HM | - | HW-04 | CR |   |
| 121B | SCREENING LAB 120 | CONFIRM LAB 121 | 3'-6" | 7'-0" | 1 3/4" | HM | N | FR CERAMIC | HM | 45 MIN | HW-15 | - | Control area separation. Free passage both ways |
| 121C | CORRIDOR 111 | CONFIRM LAB 121 | 3'-6" | 7'-0" | 1 3/4" | HM | N | 1/4" TEMP | HM | - | HW-04 | CR |   |
| 122A | CONFIRM LAB 121 | CTRL STANDARDS 122 | 3'-0" | 7'-0" | 1 3/4" | HM 14GA | F | - | HM 14GA | - | HW-06 | CR/KP | Card reader also on room side |
| 130A | CORRIDOR 115 | SOLVENT STOR 130 | 3'-6" | 7'-0" | 1 3/4" | HM | F | - | HM | 45 MIN | HW-05 | CR | Solvent store |
| 130B | EXTERIOR | SOLVENT STOR 130 | 3'-6" | 7'-0" | 1 3/4" | HM-INS | F | - | HM | - | HW-03 | MON | Solvent delivery, opened from inside |
| 131A | CORRIDOR 115 | GAS CYL 131 | 3'-6" | 7'-0" | 1 3/4" | HM | F | - | HM | 45 MIN | HW-12 | - | Closer, smoke seal |
| 132A | CORRIDOR 115 | MECH/ELEC 132 | 3'-6" | 7'-0" | 1 3/4" | HM | F | - | HM | - | HW-12 | - |   |
| 133A | CORRIDOR 115 | BREAK 133 | 3'-0" | 7'-0" | 1 3/4" | WD | N | 1/4" TEMP | HM | - | HW-10 | - |   |
| 134A | CORRIDOR 115 | MEN 134 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-13 | - |   |
| 135A | CORRIDOR 115 | WOMEN 135 | 3'-0" | 7'-0" | 1 3/4" | WD | F | - | HM | - | HW-13 | - |   |
| 136A | CORRIDOR 115 | RECORDS 136 | 3'-0" | 7'-0" | 1 3/4" | HM | F | - | HM | - | HW-04 | CR | Chain-of-custody records |
| 137A | DOCK 137 | CORRIDOR 115 | 4'-0" | 7'-0" | 1 3/4" | HM | N | 1/4" TEMP | HM | - | HW-04 | CR | Reader on Dock side |
| 137B | EXTERIOR | DOCK 137 | 10'-0" | 10'-0" | 2" | STL SECT | OH | - | STL TRACK | - | HW-14 | MON | Sectional overhead, motor operated |
| 137C | EXTERIOR | DOCK 137 | 3'-0" | 7'-0" | 1 3/4" | HM-INS | F | - | HM | - | HW-02 | CR | Driver entry. Video intercom by 27 51 23 |

**Sheet: Notes**

| DOOR SCHEDULE NOTES |   |
|---|---|
| 1 | FROM is the side the opening is approached from. At access controlled doors it is the unsecured side, and the reader goes there. |
| 2 | Operation of access controlled and monitored openings is specified in Section 28 10 00. The ACCESS CTRL column shows only that a device is present. |
| 3 | Hardware sets are in Section 08 71 00. |
| 4 | Frames at ACCESS CTRL openings: factory prep for concealed door contact, mortar box and 3/4" conduit stub to above ceiling. 101A: coordinate in header. |
| 5 | Door number 101B was deleted at 50% DD and is not reused. There is no 102. |
| 6 | Labeled openings: do not field-drill or cut beyond what the label service allows. |
| ABBREVIATIONS |   |
| AG | All-glass |
| ALUM HDR | Aluminum header at all-glass entry |
| CR | Card reader |
| CR/KP | Card reader with keypad |
| F | Flush |
| FG | Full glass |
| FR CERAMIC | Fire-rated ceramic glazing |
| G | Half glass |
| GL | Glass |
| HM | Hollow metal |
| HM-INS | Hollow metal, insulated |
| MON | Monitored opening, no reader |
| N | Narrow vision lite |
| OH | Overhead |
| PR | Pair |
| STL SECT | Steel sectional |
| TEMP | Tempered |
| WD | Wood, solid core |

## RE\_26-0417\_FA\_release\_and\_power.eml

[Open the file](inputs/RE_26-0417_FA_release_and_power.eml) · email, 2 KB

```
From: Luis Bowman <lbowman@simsbayoueng.com>
To: Luz Ramirez <lramirez@simsbayoueng.com>
Cc: Ruben Gordon <rgordon@simsbayoueng.com>, Chidi Carlson <ccarlson@simsbayoueng.com>
Date: Fri, 13 Nov 2026 10:42:00 -0600
Subject: RE: 26-0417 Lockwood - FA release and power for access control

Luz,

Power side, final on my end:

- Two dedicated 20 A, 120 V circuits to ACP-1 in MDF 114. Panel LP-1, circuits 22 and 24. Hardwired to a junction box at the top of the backboard, no receptacles. Div 26 stops at the junction box.
- There is no generator on this building. The rack UPS is Lockwood's and is for IT only, so ACP-1 carries its own batteries. Roger asked for 4 hours with everything running normally. That covers controller, readers and locks.
- Please have lock power sized for every lock energized at once plus 25 percent. I allowed for that on the circuits.
- 3/4" conduit from each frame to above the ceiling, device boxes, and the sleeves are in 26 05 33. J-hooks are in 27 05 28. Low voltage cable for access control is not in mine or in 27 15 00, it is yours. The one exception is the Cat 6 from the data rack to ACP-1, that is in 27 15 00.
- Ground bar is at the backboard, 27 05 26.

Luis

-----Original Message-----
From: Ruben Gordon <rgordon@simsbayoueng.com>
Sent: Thursday, November 12, 2026 4:15 PM
To: Luz Ramirez <lramirez@simsbayoueng.com>
Cc: Luis Bowman <lbowman@simsbayoueng.com>; Chidi Carlson <ccarlson@simsbayoueng.com>
Subject: 26-0417 Lockwood - FA release and power for access control

Luz,

Fire alarm side. The building gets a new addressable system under 28 46 00 and is sprinklered throughout, NFPA 13.

- The only opening that needs a fire alarm release is 101A, because of the mag locks. Everything else has mechanical free egress from the inside, so leave those locked on fire alarm. The three labeled openings have to stay latched anyway.
- I am providing one supervised relay module at ACP-1. Form C contact, rated 2 A at 30 VDC. It transfers on any general alarm, smoke, waterflow or manual pull, and on loss of the fire alarm panel. It stays transferred until the fire alarm panel is reset.
- My contractor mounts the module and lands the fire alarm side. Yours wires from the contact to the lock power. I want it to drop the lock power directly in hardware, not through OnGuard.
- The acceptance test for 101A is joint, with the 28 46 00 contractor.

Ruben
```

## SBE\_TS-04\_Specification\_Writing\_Standard.docx

[Open the file](inputs/SBE_TS-04_Specification_Writing_Standard.docx) · Word document, 39 KB

#### TS-04 Specification Writing Standard

Applies to every technical section we issue in Divisions 21 through 28.

##### 1. Page setup

| **Item**       | **Standard**                                                                                                             |
|----------------|--------------------------------------------------------------------------------------------------------------------------|
| Paper and font | Letter, 1" margins, Arial 10. Wide schedules may go on landscape pages at the end of the section.                        |
| Header         | Left: client and project name. Right: SBE project number.                                                                |
| Footer         | Left: issue name and date. Center: section title in capitals. Right: section number, hyphen, page number (28 10 00 - 3). |
| First lines    | SECTION 00 00 00, then the section title in capitals. No cover page, no table of contents.                               |
| Last line      | END OF SECTION 00 00 00. A schedule at the back of the section comes before this line.                                   |
| File name      | 00 00 00 - Section Title.docx                                                                                            |

##### 2. Organization

- Three parts: PART 1 - GENERAL, PART 2 - PRODUCTS, PART 3 - EXECUTION.

- Articles are numbered 1.01, 1.02 and so on, titles in capitals. Paragraphs run A., 1., a., 1).

- Use Word automatic numbering so the section can be revised by addendum.

- Section numbers and titles follow MasterFormat and must match the project manual table of contents.

- Part 1 of a system section normally carries: summary, related requirements, references, definitions, system description, submittals, quality assurance, coordination, warranty.

- Submittals are listed under action, informational and closeout headings. Administrative procedure is in Division 01. Do not repeat it.

##### 3. Language

- Imperative mood, addressed to the Contractor: "Install readers...", not "The Contractor shall install readers...".

- "Provide" means furnish and install. Use "furnish" or "install" alone only when the work is split.

- State each requirement once and in one place. Refer to it elsewhere.

- Give numbers. Do not write "as required", "as necessary", "adequate", "first class", "etc." or "to the satisfaction of the Engineer".

- No brackets, blanks, options or notes to the specifier in an issued section.

- Cite a standard by its number and title in References and by its number after that. Do not cite a standard the section does not use. Use the code editions on the Project Data Sheet.

- Call people by role: Owner, Architect, Contractor, Installer. No personal names.

##### 4. Products

- Name a basis-of-design manufacturer and product series and at least two other acceptable manufacturers for each major product.

- Where the Owner has an established standard that must be matched, name it and write "No substitutions". Keep this to what the Owner has actually directed.

- Follow the named product with the characteristics that matter, so that another product can be judged against them.

- Substitution requests go through Section 01 25 00. Do not write "or equal".

##### 5. Division 28 sections

- State the Texas license the installing company must hold.

- State plainly who furnishes, who installs, who wires and who powers each item at the border with Divisions 08, 26, 27 and the fire alarm section.

- Where a system controls doors, put the operation of every opening in the section: a written sequence for each type of opening, and a schedule that assigns every opening to a type. One row per opening.

- Quantities of devices come from the drawings and the schedule. Capacities, spare capacity, license counts, spare parts and training hours are stated in the section.

- Acceptance testing covers every device and every opening. Say what is tested, who witnesses it and what record is handed over.
