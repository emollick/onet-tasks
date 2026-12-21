# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AGS-DS-04\_Design\_and\_Drawing\_Standard.docx

[Open the file](inputs/AGS-DS-04_Design_and_Drawing_Standard.docx) · Word document, 38 KB

#### AGS-DS-04 Design and drawing standard

Aramingo Generator Service Co. Issue 6, January 12, 2026 Kept by Lori Miller

##### 1. Calculation methods

1.  Running load on a generator is no more than 90% of its standby kW rating in any operating mode.

2.  Bolted three-phase fault at the end of a run: f = 1.732 x L x I / (C x n x V), I(end) = I / (1 + f). L in feet one way, n conductors per phase, V line to line.

3.  Through a three-phase transformer: f = I(pri) x V(pri) x 1.732 x %Z / (100000 x kVA), I(sec) = I(pri) / (1 + f) x V(pri) / V(sec).

4.  Voltage drop on a three-phase run: VD = 1.732 x I x L/1000 x (R cos + X sin). For motor starting use power factor 0.40 and locked-rotor current from the NEC table.

5.  Size equipment for the calculated fault current at its line terminals. No series ratings on our jobs.

6.  Dry-type transformer impedance for calculations: 15 kVA 3.5%, 30 kVA 4.0%, 45 kVA 4.0%.

##### 2. Copper conductors in steel raceway, 600 V

| **Size** | **Ampacity 75C** | **R ohm/kft** | **X ohm/kft** | **C value** |
|----------|------------------|---------------|---------------|-------------|
| \#10     | 30\*             | 1.2           | 0.063         | 981         |
| \#8      | 50               | 0.78          | 0.065         | 1557        |
| \#6      | 65               | 0.49          | 0.064         | 2425        |
| \#4      | 85               | 0.31          | 0.060         | 3806        |
| \#3      | 100              | 0.25          | 0.059         | 4774        |
| \#2      | 115              | 0.20          | 0.057         | 5907        |
| \#1      | 130              | 0.16          | 0.057         | 7293        |
| 1/0      | 150              | 0.12          | 0.055         | 8925        |
| 2/0      | 175              | 0.10          | 0.054         | 10755       |
| 3/0      | 200              | 0.079         | 0.052         | 12844       |
| 4/0      | 230              | 0.063         | 0.051         | 15082       |
| 250      | 255              | 0.054         | 0.052         | 16483       |
| 350      | 310              | 0.039         | 0.050         | 19704       |
| 500      | 380              | 0.029         | 0.048         | 22185       |

\* \#10 limited to 30 A overcurrent protection.

##### 3. Layers

| **Layer**   | **Use**                      | **Color** | **Weight mm** | **Linetype** |
|-------------|------------------------------|-----------|---------------|--------------|
| E-EXST-EQPT | Existing equipment to remain | 8         | 0.25          | Continuous   |
| E-EXST-WIRE | Existing wiring to remain    | 8         | 0.25          | Continuous   |
| E-DEMO      | Anything removed             | 1         | 0.35          | Dashed       |
| E-NEWW-EQPT | New equipment                | 3         | 0.50          | Continuous   |
| E-NEWW-WIRE | New wiring                   | 3         | 0.50          | Continuous   |
| E-ANNO-TEXT | Notes, labels, tags          | 7         | 0.18          | Continuous   |
| E-ANNO-TABL | Schedules                    | 7         | 0.18          | Continuous   |
| E-ANNO-TTLB | Title block                  | 7         | 0.50          | Continuous   |
| E-ANNO-REVS | Revision clouds and deltas   | 6         | 0.35          | Continuous   |
| E-ANNO-NPLT | Construction, not plotted    | 9         | 0.13          | Continuous   |

##### 4. Sheets

7.  ARCH D, 36 x 24 in, drawn full size. Title block AGS-TTLB-D with every attribute filled in. Start from the latest project DXF and keep its blocks (AGS-CB, AGS-FSW, AGS-XFMR, AGS-ATS, AGS-GEN, AGS-MTR, AGS-GND, AGS-FTAG).

8.  Smallest plotted text is 3/32 in. Text stays text. No exploded lettering, no pictures of schedules.

9.  Plot monochrome. New work reads heavy, existing reads light, removed work reads dashed, without needing color.

10. A one-line shows, for each device: frame, trip, poles, and interrupting or withstand rating. Each bus shows calculated available fault current. Each feeder has a tag that appears in the feeder schedule.

11. A sheet going out for engineer review is marked NOT FOR CONSTRUCTION. The seal box stays empty until the engineer signs.

12. A revision gets the next letter, a date and a short description in the title block. A new sheet starts at Rev 0.

13. Files: one DXF per sheet named by sheet number, R2013 or later, and one combined PDF set.

## Basis\_of\_Design\_26-0418.docx

[Open the file](inputs/Basis_of_Design_26-0418.docx) · Word document, 37 KB

#### Basis of design: Stenwick House generator replacement

Job 26-0418 Regina Weaver, PE August 10, 2026 Rev 1

##### 1. Scope

Replace the 60 kW natural gas set with the 300 kW diesel set on Wayne's order. Move loads so the building has the standby and emergency power a high-rise needs. The occupied floors stay energized except for planned cutovers.

##### 2. Code basis

Permit is filed under the 2021 IBC and the 2020 NEC (NFPA 70). L&I has told us in writing that replacing the source brings the whole standby and emergency system up to IBC 403.4.8 and Chapters 27 and 30. Nothing is grandfathered on the load side of the old ATS.

The highest occupied floor is 121 ft above fire department access. Stairs A and B are pressurized smokeproof enclosures.

Sort every load by what the code makes it, not by which panel it is in today.

##### 3. Sources

Normal source fault current is in the PECO letter. Use it at the MSB bus. It already includes a motor allowance.

The ground-fault setting on the MSB main does not change.

Generator data is the Northfield ND300 sheet. Open-transition transfer only.

##### 4. Fire pump

The fire pump gets the generator as its second source, through a new controller with its own transfer switch in B-101. The utility tap stays.

Starting stays across the line. The owner's insurance carrier will not accept a reduced-voltage controller on this pump.

##### 5. Loads

Use the connected kW in the panel schedules with no diversity, larger of heating or cooling. Elevators are 52 A, 43.2 kVA and 33.5 kW each. Fire pump running is 54.0 kVA and 40.1 kW. Leave the jockey pump out of the kW totals. Assume both elevators run.

Both booster pumps count as running.

Optional loads follow the owner's order of importance as far as the set will carry them.

##### 6. Names

Transfer switches ATS-EM, ATS-LR, ATS-OS, ATS-FP. Panels EMH / EML, LRH / LRL, OSH / OSL (H is 480Y/277V, L is 208Y/120V). Transformers T-EM, T-LR, T-OS. Generator breakers CB-EM, CB-LR, CB-OS, CB-FP. Number feeders from F20 up.

##### 7. Drawings

AGS-DS-04 applies. Three sheets: E-601 becomes the existing and demolition one-line, E-602 is the new one-line, E-603 is schedules.

## E-601\_OneLine\_Existing\_RevB.dxf

[Open the file](inputs/E-601_OneLine_Existing_RevB.dxf) · CAD drawing (DXF), 135 KB

```
Drawing with 313 objects on the layers 0, Defpoints, E-EXST-EQPT, E-EXST-WIRE, E-DEMO, E-NEWW-EQPT, E-NEWW-WIRE, E-ANNO-TEXT, E-ANNO-TABL, E-ANNO-TTLB, E-ANNO-REVS, E-ANNO-NPLT
Text in the drawing:
PECO 13.2 KV
PECO PAD-MOUNT TRANSFORMER
1000 KVA, 13.2 KV - 480Y/277V, 3PH 4W
PECO CT METERING
MSB  1600A, 480Y/277V, 3PH 4W, 65 KAIC  -  RM B-102
1600A BUS
MAIN BONDING JUMPER AND GROUNDING ELECTRODE
POS 8
SPACE
400AF PROVISION
POS 9
SPACE
400AF PROVISION
POS 10
SPACE
250AF PROVISION
FIRE PUMP TAP AHEAD OF MAIN
FP-DS
400A/3P FUSIBLE
400A FUSES
SUPERVISED
FIRE PUMP CONTROLLER FPC
RM B-101, ACROSS-THE-LINE
480V 3PH, NO TRANSFER SWITCH
FIRE PUMP
50 HP
JOCKEY
2 HP
HP-1
480Y/277V, 400A MLO
42 CKT, 25 KAIC
RM B-102
T-2 30 KVA
HPL
208Y/120V, 100A MCB
HOUSE RECEPTACLES
DISC 100A/3P
70A CL J
ELEV 1 DRIVE
VVVF, NON-REGEN
PENTHOUSE EMR
40 HP
DISC 100A/3P
70A CL J
ELEV 2 DRIVE
VVVF, NON-REGEN
PENTHOUSE EMR
40 HP
ATS-1
100A, 3P
1991
EP
480Y/277V, 225A MLO
24 CKT, 14 KAIC
RM B-102
T-E 30 KVA
480-208Y/120V
EPL
208Y/120V, 100A MCB
30 CKT, 10 KAIC
RM B-102
GEN-1 (EXISTING)
60 KW / 75 KVA, NAT. GAS
480Y/277V, 1991
SOLID NEUTRAL TO MSB,
NO BOND AT SET
RISER A
APTS FL 2-8
BUS DUCT, UNIT XFMRS
RISER B
APTS FL 9-14
BUS DUCT, UNIT XFMRS
MCC-1
CHILLER, CHW / CW PUMPS
RM B-105
FEEDER SCHEDULE - EXISTING
TAG
FROM
TO
OCP
CONDUCTORS (CU, THHN/THWN-2)
RACEWAY
F1
PECO XFMR
MSB
1600A
5 SETS: 4#400
5-3" UG
F2
FP-DS
FPC
400A
3#3/0 + #3 G
2" CONC ENCASED
F3
MSB POS 1
HP-1
400A
4#500 + #3 G
4"
F4
MSB POS 2
ELEV 1 DISC
100A
3#3 + #8 G
1-1/4"
F5
MSB POS 3
ELEV 2 DISC
100A
3#3 + #8 G
1-1/4"
F6
MSB POS 4
ATS-1 NORMAL
100A
4#3 + #8 G
1-1/4"
F7
GEN-1
ATS-1 EMERG
90A
4#3 + #8 G
1-1/4"
F8
ATS-1
EP
100A
4#3 + #8 G
1-1/4"
F9
EP 14,16,18
T-E
50A
3#8 + #10 G
3/4"
F10
T-E
EPL
100A
4#3 + #8 G
1-1/4"
F11
MSB POS 5
RISER A
600A
2 SETS: 4#350 + #1 G
2-3"
F12
MSB POS 6
RISER B
600A
2 SETS: 4#350 + #1 G
2-3"
F13
MSB POS 7
MCC-1
400A
2 SETS: 3#3/0 + #3 G
2-2"
F14
HP-1 27,29,31
T-2
50A
3#8 + #10 G
3/4"
LEGEND
CIRCUIT BREAKER
FUSED SWITCH
TRANSFORMER
TRANSFER SWITCH
GENERATOR
MOTOR
FEEDER TAG
GROUND
GENERAL NOTES
1.  ONE-LINE COMPILED FROM OWNER'S 1974 SET, 1991 GENERATOR SUBMITTAL AND
     2012 ELEVATOR MODERNIZATION SHOP DRAWINGS.
2.  REV B ADDED ELEVATOR DRIVES AND HP-1 LOADS. NO FIELD VERIFICATION OF MSB
     POSITIONS 5 THROUGH 10 OR FP-DS AT REV B.
3.  MCC-1, RISER A AND RISER B ARE NOT DETAILED ON THIS SHEET.
4.  SEE PANEL SCHEDULES (SEPARATE WORKBOOK) FOR EP, EPL AND HP-1.
5.  ALL RACEWAY EMT INDOORS UNLESS NOTED.
```

## E-601\_OneLine\_Existing\_RevB.pdf

[Open the file](inputs/E-601_OneLine_Existing_RevB.pdf) · PDF, 526 KB

1 drawn or scanned page (526 KB).

## Harlow\_Breaker\_and\_Transfer\_Switch\_Data.pdf

[Open the file](inputs/Harlow_Breaker_and_Transfer_Switch_Data.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Harlow Switchgear
Application data AD-212: molded case breakers, selectivity and transfer switches
Edition 2026-1. Extract for 480Y/277 V and 208Y/120 V building systems.
Table 1. Breakers
Type
Trip ratings, A
Trip unit
Interrupting, kA
QB20
15 to 30, 1 or 2 pole bolt-on
Thermal-magnetic
14 at 480Y/277 V, 10 at 208Y/120
V
GB20
15 to 30, 1 or 2 pole bolt-on
Thermal-magnetic
25 at 480Y/277 V
TM150
15 to 150
Thermal-magnetic
25 at 480 V
TM250
125, 150, 175, 200, 225, 250
Thermal-magnetic
25 at 480 V
E250
100, 125, 150, 175, 200, 225, 250
Electronic LSI
65 at 480 V
E400
150, 200, 250, 300, 350, 400
Electronic LSI with short-time
rating
65 at 480 V
TM150 in 1600A-class switchboards built before 2020 was supplied in the 65 kA version.
Table 2. Selectivity
Maximum fault current in kA, at the line side of the downstream device, to which the pair is fully selective. A pair not
listed is not selective above the downstream instantaneous pickup.
Upstream
QB20
GB20
TM150
E250
Class J fuse to 70 A
1600A LSIG main
14
25
65
65
65
TM150 (100 A and up for fuse
column)
1.5
1.5
-
-
5
TM250
2.5
2.5
3
-
5
E250
6
10
8
-
8
E400
14
25
25
12
25
Values apply when the upstream trip rating is at least twice the downstream rating, or 1.4 times for electronic trip units.
At 208Y/120 V, use the same values up to the interrupting rating of the downstream breaker.
Across a 480-208Y/120 V dry-type transformer, a primary TM150 is selective with 20 A and 30 A secondary branch
breakers for any secondary fault when the primary trip is at least 35 A (15 kVA), 70 A (30 kVA) or 100 A (45 kVA). An
E250 or E400 ahead of that primary breaker is selective with the same branches.

--- page 2 of 2 ---
Table 3. Transfer switches
3-pole or 4-pole (switched neutral), 480 V. Withstand and closing ratings, kA symmetrical.
Frame
Ampere ratings
Any breaker clearing in
0.05 s
With listed breaker
Listed breakers
TS-100
30, 60, 100
10
22
TM150, E250
TS-200
150, 200
10
25
TM150, TM250, E250
TS-400
260, 400
35
50
TM250, E250, E400
E400 short-time delay can hold past 0.05 s. The any-breaker column does not cover it.
Adjustable time delays: engine start 0 to 6 s, transfer to emergency 0 to 300 s, retransfer 0 to 60 min. Load-shed input
(dry contact) moves the switch off the emergency source. Both are standard on all frames.
Table 4. Switchboard mounting, 1600A class
Breaker
Space used
TM150
One 150AF position
TM250 or E250
One 250AF position, or two adjacent 150AF positions with bus kit FK-250
E400
One 400AF position. Reducing kits to smaller frames are available
Table 5. Fire pump controllers with transfer switch
Model
Motor
Start
Short-circuit rating
HFC-50-T
50 HP, 480 V
Across the line
65 kA normal side, 65 kA
emergency side
HFC-50-T
Isolating switch and breaker on both sources.
Third-party listed for fire pump service
Surge protective device
included
Accessories
Panelboards are available with listed Type 2 surge protective devices, suffix -S. Interlocked two-source connection
cabinets for a roll-up generator, 100 to 600 A, cam-lock inlets, NEMA 3R, model RC, 3-pole or 4-pole.
```

## ND300\_Generator\_Data.pdf

[Open the file](inputs/ND300_Generator_Data.pdf) · PDF, 4 KB

```
Northfield Power Systems
ND300 diesel standby generator set - data sheet ND-300-12, rev 7
Item
Value
Standby rating
300 kW / 375 kVA at 0.8 pf, 60 Hz
Voltage
480Y/277 V, 3 phase, 4 wire, 451 A
Engine
8.8 L turbocharged diesel, sub-base tank, 24 h at full load
Ready to accept load
8 s from start signal at 40 F ambient with jacket heater on
Largest single load step
180 kW, frequency dip 10% or less
Governor / regulator
Isochronous, 3-phase sensing digital AVR
Generator neutral
Shipped isolated from frame. Field bonding kit GB-3 in terminal box
Overload protection
Listed alternator thermal protection in set controller, NEC 445.12
Jacket water heater
2500 W, 208 V, 1 phase
Battery charger
10 A, 120 V input, 600 VA
Enclosure
Level 2 sound, aluminum, 68 dBA at 23 ft
Alternator options
Starting kVA at 0.40 pf or less, sustained, against instantaneous voltage dip.
Alternator
X"d
Sym. 3-ph fault at
terminals
10%
12%
15%
20%
25%
30%
35%
A30 (standard)
0.130
3470 A
157
193
250
354
472
607
763
A45 (option)
0.100
4510 A
252
309
400
567
756
972
1220
Set-mounted output breakers
Code
Arrangement
BK-1
One breaker in the set terminal enclosure, up to 600 A. Standard
BK-2S, BK-3S, BK-4S
Two, three or four breakers, each in its own steel enclosure mounted on the set, separate lockable
handle and separate conduit entry. Harlow TM150, TM250, E250 or E400. All line sides are connected
to the alternator terminals ahead of any overcurrent device
Auxiliary contacts are available on each breaker. Set controller has eight programmable relay outputs and accepts up
to six remote start inputs. Radiator louvers are spring-open and need no outside supply.
Alternator A45 adds 190 lb and does not change the skid footprint.
```

## Order\_SO-26-0418\_Engineering\_Copy.pdf

[Open the file](inputs/Order_SO-26-0418_Engineering_Copy.pdf) · PDF, 3 KB

```
Aramingo Generator Service Co.
Sales order SO-26-0418, engineering copy (prices removed)
Customer: Stenwick House Corp., 5140 Wister Street, Philadelphia, PA 19144
Sold by: Wayne Palmer   Entered: August 5, 2026
Status: HOLD, not released to factory
Line
Qty
Description
1
1
Northfield ND300, 300 kW diesel, 480Y/277 V, level 2 enclosure, sub-base tank, alternator A30
2
1
Set-mounted output breaker BK-1, 600 A
3
1
Generator distribution panelboard GDP, 600A MLO, 480Y/277 V, NEMA 3R, in yard. Feeder breakers: TM150
100A (ATS-EM), TM250 200A (ATS-LR), TM250 225A (ATS-OS), E400 400A (fire pump, to match FP-DS)
4
1
Transfer switch ATS-EM, Harlow TS-100, 100A, 3-pole
5
1
Transfer switch ATS-LR, Harlow TS-200, 200A, 3-pole
6
1
Transfer switch ATS-OS, Harlow TS-400, 260A, 3-pole
7
1
Fire pump controller with transfer switch, Harlow HFC-50-T, 50 HP, across the line
8
1 lot
MSB breakers: TM150 100A (EM), TM250 200A (LR), TM250 225A (OS)
9
1 lot
Dry-type transformers: T-EM 30 kVA, T-LR 15 kVA, T-OS 30 kVA
10
1 lot
Panelboards EMH, LRH, OSH (480Y/277 V) and EML, LRL, OSL (208Y/120 V), QB20 and TM150 branches
11
1 lot
Remove GEN-1, ATS-1, T-E. Keep EP and EPL in place and re-use where possible
12
1 lot
Feeders, raceway, labor, start-up, NFPA 110 acceptance test
Notes: ratings on lines 3 to 10 are from my walk-through and the old one-line, for budget. Engineering to confirm.
Factory lead time 22 weeks from release. Change orders are free until release.
```

## Owner\_Load\_Priorities.eml

[Open the file](inputs/Owner_Load_Priorities.eml) · email, 1 KB

```
From: Guadalupe Shaw <gshaw@stenwickhouse.org>
To: Wayne Palmer <wpalmer@aramingogenerator.com>
Cc: Regina Weaver <rweaver@aramingogenerator.com>
Date: Fri, 07 Aug 2026 10:42:17 -0400
Subject: Re: what we want on the new generator

Wayne,

I went over this with the board on Wednesday. They understand the code things come first. After that, this is what matters to us, most important at the top:

1. Water. Both booster pumps. Nobody above 5 has water without them.
2. Community room: heat, air conditioning, lights, and the walk-in cooler in the kitchen. This is where we bring people when the power is out.
3. Hot water.
4. Corridor heat, the MUA-1 unit. In the January outage the halls got down to 51.
5. Office, phones and internet, cameras and door entry.
6. Trash compactor.
7. Parking lot lights, housekeeping outlets, laundry room outlets.

The dryers can wait and so can the snow melt on the ramp.

Please keep both elevators going. We have 41 residents who use wheelchairs or walkers.

The board was told 300 kW would run "everything we care about." If that is not so I need to hear it before the September 2 meeting, with something I can read to them.

Guadalupe Shaw
Building Manager, Stenwick House
```

## PECO\_Fault\_Current\_Letter.pdf

[Open the file](inputs/PECO_Fault_Current_Letter.pdf) · PDF, 3 KB

```
PECO - New Business and Distribution Engineering
August 3, 2026
Aramingo Generator Service Co.
3411 Aramingo Avenue
Philadelphia, PA 19134
Attention: Regina Weaver, PE
Re: 5140 Wister Street, available fault current. Request 2026-071833
The service at this address is supplied at 480Y/277 V, three phase, four wire, from one 1000 kVA pad-mounted
transformer on a 13.2 kV circuit.
Quantity
Value
Symmetrical three-phase fault current at the customer's main switchboard line terminals
31,200 A
Line-to-ground fault current, same point
29,900 A
X/R
6.2
Minimum three-phase value for protection studies
22,600 A
The three-phase value is the maximum with the circuit in its normal arrangement and includes an allowance for
customer motor contribution. PECO may change transformers or circuit arrangement. The customer should confirm
these values if the work is not energized within 24 months.
The customer's connection ahead of the main disconnect for the fire pump is on record and is not affected by this letter.
Monique Little
Distribution Engineering
```

## Site\_Survey\_2026-07-29.docx

[Open the file](inputs/Site_Survey_2026-07-29.docx) · Word document, 38 KB

#### Site survey - Stenwick House, job 26-0418

Ama Okafor. On site 07/28 and 07/29/2026 with Guadalupe Shaw's super. Building stayed energized, so nothing below was megged or opened beyond dead-front covers. Run lengths and room layout are on my sketch (Sketch_Basement_Runs.png).

##### Service and MSB, Rm B-102

- MSB is the Harlow 1600A board on the one-line. Main is 1600A LSIG, ground fault dialed to 1200A / 0.3 s. Sticker from the 2023 test says it passed.

- Positions 1 to 7 match the drawing. Positions 8 and 9 are blank, 400AF straps in place, filler plates on.

- Position 10 is not a space. There is a TM150 at 100A in it feeding a 45 kVA dry-type (T-3, 480-208Y/120V) in B-106 and a 150A MCB panel marked LDP for the laundry dryers. Super says 2019. 3#3 and \#8 ground in 1-1/4" to T-3, 4#1/0 and \#6 ground in 2" from T-3 to LDP.

- B-102 walls are the original one-hour block and there are no sprinkler heads in the room. It is tight. EP, EPL, ATS-1 and HP-1 are shoulder to shoulder on the east wall.

- HP-1 is in good shape, bolt-on breakers, 42 circuit, half empty.

##### Fire pump, Rm B-101

- Tap ahead of the main and FP-DS as drawn. Switch is 400A. Opened the door with the sprinkler contractor there: fuses are 200A RK1, all three. No record of who put them in.

- Pump motor nameplate: 50 HP, 460V, 3PH, 1770 RPM, design B, code G, 3 leads. Jockey pump 2 HP, fed from the same controller line-up.

- Controller is an across-the-line unit from 1998 with no transfer switch. FP-DS to controller is 3#3/0 in the slab, 120 ft.

- Room is two-hour and sprinklered. Domestic booster skid (BP-1, BP-2, each on its own VFD) is in the mechanical space next door, B-103.

##### Emergency panels

- ATS-1 is 3-pole. Generator neutral lands on the ATS neutral bar with the MSB neutral. No bonding jumper at the generator and no ground rod that I could find.

- EPL circuit 20 is marked SPARE but it is on and pulling about 3A. Toned it out to the exit signs on floors 12 to 14, put in during the 2016 roof door job. Call it 0.4 kVA, 0.4 kW. The EP exit sign circuit stops at 11.

- Riser conduit R-3 carries EPL 1, 2, 3, 4, 7, 9, 11, 12, 16, 19 and 20 together, B-102 up to 14. Riser R-1 carries EP 1 through 7 and also 9 and 10 as far as the lobby ceiling, where they split off. There is an empty 2" sleeve next to R-3, all floors.

- EPL 13 runs the stair fan starters and the vestibule dampers. Fans themselves come off HP-1.

- EP 8 is the four wall packs over the exit doors. EP 9 is only the poles out in the lot.

- EP 11 is four fixtures in the community room that never go off. Over the two exit doors and the aisle.

##### Penthouse elevator machine room

- Two 40 HP gearless drives, non-regenerative with braking resistors, 2012. Each disconnect is 100A with 70A class J fuses. Car light disconnects are fed from EPL 3 and 4.

- AC-7 split system cools this room only. It is on HP-1 13,15,17. 480V 3PH.

- Elevator feeders go through pull box PB-1 above the B-102 / B-104 wall. 3#3 can be pulled back to PB-1 and re-fed from B-104 without touching the riser. Elevator company needs five days' notice.

##### B-104 and the yard

- B-104 was paint storage. Two-hour block, 90-minute door, sprinklered, 18 x 16 ft, empty. Owner says we can have all of it.

- New pad goes where GEN-1 sits in the yard. Entry to the building is a sleeve bank through the B-104 wall, six 4" sleeves. Yard is fenced, super has the key.

- Boiler room is gas, DHW burners and circ pumps are on HP-1 19,21,23.

- Super asked about a spare outlet for the holiday tree. Told him to ask Wayne.

## Sketch\_Basement\_Runs.png

[Open the file](inputs/Sketch_Basement_Runs.png) · picture, 147 KB

Picture, 1215 x 784 pixels (147 KB).

## Stenwick\_Panel\_Schedules.xlsx

[Open the file](inputs/Stenwick_Panel_Schedules.xlsx) · Excel workbook, 12 KB

**Sheet: EP**

| EP - EXISTING PANEL SCHEDULE |   |   |   |   |   |
|---|---|---|---|---|---|
| 480Y/277V, 3PH 4W, 225A MLO, 24 CKT, 14 KAIC |   |   |   |   |   |
| Rm B-102, surface. Fed from ATS-1 (100A) |   |   |   |   |   |
| Schedule typed 07/30/2026 from door directory, AO |   |   |   |   |   |
| CKT | DESCRIPTION (FROM DIRECTORY) | TRIP A | POLES | LOAD KVA | LOAD KW |
| 1 | STAIR A LTG | 20 | 1 | 2.4 | 2.3 |
| 2 | STAIR B LTG | 20 | 1 | 2.4 | 2.3 |
| 3 | CORR LTG FL 1-5 | 20 | 1 | 3.1 | 2.9 |
| 4 | CORR LTG FL 6-10 | 20 | 1 | 3.1 | 2.9 |
| 5 | CORR LTG FL 11-14 | 20 | 1 | 2.6 | 2.5 |
| 6 | EXIT SIGNS FL B-11 | 20 | 1 | 0.8 | 0.8 |
| 7 | LOBBY / GRD FL EGRESS LTG | 20 | 1 | 1.6 | 1.5 |
| 8 | EXT LTG AT EXIT DOORS (4) | 20 | 1 | 0.6 | 0.6 |
| 9 | PARKING LOT POLE LTG | 20 | 1 | 3.2 | 3 |
| 10 | COMMUNITY RM LTG - SWITCHED | 20 | 1 | 2.8 | 2.7 |
| 11 | COMMUNITY RM NIGHT LTG | 20 | 1 | 0.5 | 0.5 |
| 12 | SPARE | 20 | 1 | 0 | 0 |
| 13,15,17 | TRASH COMPACTOR 7-1/2 HP | 20 | 3 | 9.1 | 6.4 |
| 14,16,18 | XFMR T-E 30 KVA (PNL EPL) | 50 | 3 | 20.3 | 18.7 |
| 19,21,23 | DOM WATER BOOSTER BP-1 15 HP | 40 | 3 | 17.5 | 12.3 |
| 20,22,24 | SPACE | - | 3 | 0 | 0 |
|   | TOTAL CONNECTED |   |   | 70 | 59.4 |
| Motor kVA is at NEC table full-load current. Lighting loads from fixture count. |   |   |   |   |   |

**Sheet: EPL**

| EPL - EXISTING PANEL SCHEDULE |   |   |   |   |   |
|---|---|---|---|---|---|
| 208Y/120V, 3PH 4W, 100A MCB, 30 CKT, 10 KAIC |   |   |   |   |   |
| Rm B-102, surface. Fed from T-E 30 kVA |   |   |   |   |   |
| Schedule typed 07/30/2026 from door directory, AO |   |   |   |   |   |
| CKT | DESCRIPTION (FROM DIRECTORY) | TRIP A | POLES | LOAD KVA | LOAD KW |
| 1 | FIRE ALARM CONTROL PNL | 20 | 1 | 1 | 0.9 |
| 2 | VOICE EVAC AMPLIFIER RACK | 20 | 1 | 1.8 | 1.7 |
| 3 | ELEV 1 CAR LTG / FAN | 20 | 1 | 0.6 | 0.6 |
| 4 | ELEV 2 CAR LTG / FAN | 20 | 1 | 0.6 | 0.6 |
| 5 | GEN BLOCK HTR | 20 | 1 | 1.5 | 1.5 |
| 6 | GEN BATT CHARGER | 20 | 1 | 0.6 | 0.5 |
| 7 | FIRE COMMAND RM RECEPT | 20 | 1 | 1 | 0.9 |
| 8 | FIRE COMMAND RM LTG | 20 | 1 | 0.4 | 0.4 |
| 9 | MGMT OFFICE RECEPT | 20 | 1 | 1.4 | 1.3 |
| 10 | MGMT OFFICE COPIER | 20 | 1 | 1.2 | 1.1 |
| 11 | TELECOM / CABLE CLOSET | 20 | 1 | 1.8 | 1.7 |
| 12 | CCTV / DOOR ENTRY | 20 | 1 | 0.9 | 0.8 |
| 13 | STAIR PRESS FAN CTRLS / DAMPERS | 20 | 1 | 0.5 | 0.5 |
| 14 | LAUNDRY RM RECEPT | 20 | 1 | 0.9 | 0.8 |
| 15,17 | KITCHEN WALK-IN COOLER | 30 | 2 | 3.4 | 2.9 |
| 16 | HOUSEKEEPING RECEPT FL 1-7 | 20 | 1 | 1.1 | 1 |
| 18 | BSMT CORR EGRESS LTG | 20 | 1 | 0.5 | 0.5 |
| 19 | HOUSEKEEPING RECEPT FL 8-14 | 20 | 1 | 1.1 | 1 |
| 20 | SPARE | 20 | 1 | 0 | 0 |
| 21-30 | SPACE | - | 1 | 0 | 0 |
|   | TOTAL CONNECTED |   |   | 20.3 | 18.7 |
| Directory card is dated 1991 with pencil changes. See survey for what I traced. |   |   |   |   |   |

**Sheet: HP-1**

| HP-1 - EXISTING PANEL SCHEDULE |   |   |   |   |   |
|---|---|---|---|---|---|
| 480Y/277V, 3PH 4W, 400A MLO, 42 CKT, 25 KAIC |   |   |   |   |   |
| Rm B-102. Fed from MSB position 1 (400A) |   |   |   |   |   |
| Schedule typed 07/30/2026 from door directory, AO |   |   |   |   |   |
| CKT | DESCRIPTION (FROM DIRECTORY) | TRIP A | POLES | LOAD KVA | LOAD KW |
| 1,3,5 | RTU-1 COMMUNITY RM (25 T COOL / 75 KW ELEC HEAT) | 125 | 3 | 79 | 78 |
| 2,4,6 | MUA-1 CORRIDOR MAKE-UP AIR (100 KW ELEC HEAT) | 175 | 3 | 107 | 105 |
| 7,9,11 | DOM WATER BOOSTER BP-2 15 HP | 40 | 3 | 17.5 | 12.3 |
| 8,10,12 | STAIR A PRESS FAN SPF-1 10 HP | 30 | 3 | 11.6 | 8.3 |
| 13,15,17 | EMR SPLIT SYS AC-7 | 20 | 3 | 6 | 5.2 |
| 14,16,18 | STAIR B PRESS FAN SPF-2 10 HP | 30 | 3 | 11.6 | 8.3 |
| 19,21,23 | DHW BURNERS / CIRC PUMPS | 20 | 3 | 5.5 | 4.5 |
| 20,22,24 | RAMP SNOW MELT | 50 | 3 | 30 | 30 |
| 25 | BSMT STORAGE LTG | 20 | 1 | 2.1 | 2 |
| 26 | LAUNDRY RM LTG | 20 | 1 | 1.3 | 1.2 |
| 27,29,31 | XFMR T-2 30 KVA (PNL HPL HOUSE RECEPT) | 50 | 3 | 17.2 | 15.4 |
| 28 | SPARE | 20 | 1 | 0 | 0 |
| 30 | SPARE | 20 | 1 | 0 | 0 |
| 32-42 | SPACE | - | 1 | 0 | 0 |
|   | TOTAL CONNECTED |   |   | 288.8 | 270.2 |
| RTU-1 and MUA-1 loads are heating mode incl. supply fan. RTU-1 cooling mode is 43.0 kVA / 36.5 kW. MUA-1 has no cooling. |   |   |   |   |   |
| RTU-1 supply fan 3 kW, MUA-1 fan 5 kW. |   |   |   |   |   |
