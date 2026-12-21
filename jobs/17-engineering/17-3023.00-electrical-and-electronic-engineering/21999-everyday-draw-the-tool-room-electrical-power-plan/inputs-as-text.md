# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Design\_Basis\_Memo\_SW-26-0418.docx

[Open the file](inputs/Design_Basis_Memo_SW-26-0418.docx) · Word document, 37 KB

#### Electrical Design Basis Memorandum

| **To:**      | Marilyn Choi, Electrical Design                                        |
|--------------|------------------------------------------------------------------------|
| **From:**    | Samir Reynolds, P.E., Electrical Engineering                           |
| **Copy:**    | Jessica Reyes, Project Manager; Mark Boudreaux, Electrical Maintenance |
| **Date:**    | June 9, 2026                                                           |
| **Project:** | SW-26-0418, Building 4 Tool & Die Room Relocation                      |
| **Subject:** | Basis for power plan SW-B4-E-204                                       |

##### Supply

- All 480 V equipment is fed from PP-4B. All 208 V and 120 V loads are fed from LP-4B. No new panel or transformer is required.

- I have confirmed the PP-4B feeder, the T-4B primary circuit and the T-4B secondary for the added load. They do not change.

- Available fault current is 13.6 kA at PP-4B and 4.1 kA at LP-4B. New breakers match the panel AIC. I have checked the machine SCCR ratings against these values and no action is needed.

##### Room conditions

- Rooms 412 and 413 are empty. The former kitting line and its wiring were removed in 2025. The existing lighting, unit heater and door operator circuits remain as they are.

- Room 412 is a shop area and Room 413 is an inspection room for the purposes of FE-E-07. Both are dry locations.

- Conduit in Room 412 runs exposed at 14 ft AFF, with vertical drops to equipment. Walls are CMU and devices are surface mounted. Conduit in Room 413 runs above the lay-in ceiling, with devices flush in the GWB partitions and surface mounted on the CMU walls.

- The tops of both panels are at 6 ft 6 in. AFF and all conduits leave from the top.

##### Loads and outlets

- Take machine data from equipment list Rev C. Breaker ratings are the nameplate maximum values. I have reviewed them and accept them.

- EQ-13 (welder): provide one 30 A, 480 V, 3-pole 4-wire IEC 60309 receptacle (430R7W) on the west wall at 48 in. AFF.

- EQ-14 (CMM): dedicated 120 V, 20 A circuit with one duplex receptacle on the north wall of Room 413, behind the machine. GFCI protection is not required in Room 413.

- EF-4: the mechanical contractor sets the fan and we wire it. Place the motor-rated switch on the north wall of Room 412 beside EQ-08, at 48 in. AFF, labeled EF-4.

- Desk in Room 413: provide one double duplex receptacle at the desk. It may count toward the wall spacing and goes on the Room 413 receptacle circuit.

- Benches: WB-1 and WB-2 share one circuit. WB-3 and WB-4 share another.

- Wall receptacles in Room 412 go on no fewer than two circuits.

##### Not in this drawing

- Lighting, fire alarm, data and compressed air. Separate sheets or other departments cover these.

- Disconnection and removal of the machines in Building 2 (covered by sheet SW-B2-ED-031).

Samir Reynolds, P.E.

## Equipment\_List\_SW-26-0418\_RevC.xlsx

[Open the file](inputs/Equipment_List_SW-26-0418_RevC.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment List**

| NORQUIST HARVEST EQUIPMENT COMPANY - SALINA WORKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Equipment List - Building 4 Tool &amp; Die Room Relocation (Rooms 412 / 413) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project SW-26-0418     Rev C     06/08/2026     Prepared: M. Franklin, Manufacturing Engineering     Matches layout SW-B4-A-112 Rev C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nameplate data read in the field in Building 2 on 05/27/2026 and 05/28/2026 (EQ-01 to EQ-11, EQ-13, EQ-14). EQ-12 and EF-4 from vendor submittals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Description | Make / Model | Asset no. | From | Volts | Ph | FLA | Largest motor HP | Largest motor FLA | Heater kW | Max OCPD (A) | Disc. switch on machine | Conn. | Connection point | Conn. height AFF |
| EQ-01 | CNC vertical machining center | Corvane VMC-4020 | SW-10877 | B2 / K-11 | 480 | 3 | 40 | 20 | 28 | - | 60 | Yes | HW | Rear of control cabinet, bottom right | 7'-0" |
| EQ-02 | CNC turning center, 10 in. chuck | Corvane TL-25 | SW-10912 | B2 / K-12 | 480 | 3 | 26 | 15 | 21 | - | 40 | Yes | HW | Rear of control cabinet, left end | 6'-6" |
| EQ-03 | Knee mill, 5 HP | Hartung 5VK | SW-04416 | B2 / L-11 | 480 | 3 | 7.8 | 5 | 6.6 | - | 15 | No | HW | Terminal box, rear of column | 5'-0" |
| EQ-04 | Engine lathe, 17 x 60 | Hartung 1760G | SW-03982 | B2 / L-12 | 480 | 3 | 15.2 | 10 | 14 | - | 30 | Yes | HW | Headstock end, rear | 4'-0" |
| EQ-05 | Surface grinder, 12 x 24 | Delmark SG-1224 | SW-07350 | B2 / L-13 | 480 | 3 | 9.8 | 5 | 7.6 | - | 20 | Yes | HW | Right side of base | 3'-0" |
| EQ-06 | Wire EDM | Corvane W-320 | SW-11204 | B2 / M-11 | 208 | 3 | 34 | 1-1/2 | 4.6 | - | 50 | Yes | HW | Rear of power supply cabinet | 6'-0" |
| EQ-07 | Horizontal band saw | Pruett 1018H | SW-05561 | B2 / J-12 | 480 | 3 | 5.6 | 3 | 4.8 | - | 15 | No | HW | Control box, rear | 4'-0" |
| EQ-08 | Heat treat box furnace, 18 kW | Thermond BF-18E | SW-08127 | B2 / J-13 | 480 | 3 | 21.7 | - | - | 18 | 30 | No | HW | Control panel, right side | 4'-6" |
| EQ-09 | Hydraulic shop press, 75 ton | Pruett HP-75 | SW-06638 | B2 / M-12 | 208 | 3 | 9.8 | 3 | 9.6 | - | 20 | No | HW | Pump motor starter, rear | 4'-0" |
| EQ-10 | Parts washer, heated | Clearbrook PW-3 | SW-09745 | B2 / J-14 | 208 | 1 | 21.3 | 1/3 | 4 | 3.6 | 30 | No | HW | Control box, rear | 4'-0" |
| EQ-11 | Pedestal grinder, 8 in. | Pruett PG-8 | SW-02270 | B2 / L-14 | 120 | 1 | 9.8 | 3/4 | 9.8 | - | 20 | Cord &amp; plug | C&amp;P | 6 ft cord, NEMA 5-20P | - |
| EQ-12 | Wall bracket jib crane with 1-ton hoist | Lodestone J1-12 | New | PO 4500718836 | 480 | 3 | 3.8 | 2 | 3.4 | - | 15 | No | HW | Junction box at bracket | 12'-0" |
| EQ-13 | TIG / stick welding power source | Arcline 350 | SW-10333 | B2 / M-14 | 480 | 3 | 21 | - | - | - | 30 | Cord &amp; plug | C&amp;P | 10 ft cord, IEC 60309 plug 30 A 3P4W 480 V (430P7W) | - |
| EQ-14 | Coordinate measuring machine (CMM) | Metrisol C-765 | SW-11150 | B2 / QC-2 | 120 | 1 | 11 | - | - | - | 20 | Cord &amp; plug | C&amp;P | 10 ft cord, NEMA 5-20P | - |
| EF-4 | Roof exhaust fan over EQ-08 | Galeford RX-12 | New | Mech. contract | 120 | 1 | 7.2 | 1/3 | 7.2 | - | 20 | No | HW | Junction box at fan, through roof curb | Roof |
| WB-1 / WB-2 | Workbench 6 ft, vises, hand tools | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| WB-3 / WB-4 | Workbench 6 ft, assembly and fitting | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| - | Surface plate, layout table, tool cabinet, gage cabinet, flammables cabinet, desk | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| FLA = full-load current of the complete machine, all motors and auxiliaries running, as stamped on the machine nameplate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Max OCPD = maximum overcurrent device rating stamped on the nameplate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HW = hard wired.  C&amp;P = cord and plug; cord and plug come with the machine. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev C: EQ-09 moved to east wall, EQ-14 moved into Room 413, EQ-12 added. Jib crane vendor confirmed 480 V hoist 06/05/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## FE-E-07\_Power\_Plan\_Practice.pdf

[Open the file](inputs/FE-E-07_Power_Plan_Practice.pdf) · PDF, 43 KB

```
--- page 1 of 3 ---
FE-E-07  Issue 6  02 March 2026
Page 1
Norquist Harvest Equipment Company  |  Salina Works
FE-E-07
Electrical Power Plans and Panel Schedules: Drawing and Design Practice
Salina Works Facilities Engineering. Issue 6, 02 March 2026. Owner: Ruth Munoz, Facilities Standards.
1 Scope
1.1   Applies to power plans for equipment installation in Salina Works buildings. Installations follow NFPA 70
(NEC), 2023 edition. Where this practice is stricter than the NEC, follow this practice.
2 Sheet setup
2.1   Use the D-size electrical template, 36 x 24 in. Draw the plan in model space at full size in inches. The border,
schedules, notes and legend go in paper space. The plan viewport is 1/4" = 1'-0" and is locked.
2.2   Bring in the current equipment layout as background, in place and at its own coordinates. Turn off layout
dimensions and layout notes. Plot the background lighter than the electrical work.
2.3   Minimum plotted text height is 3/32 in. for notes and labels and 0.08 in. in schedules. Use text style NHE-STD,
titles in NHE-BOLD.
2.4   Template symbol blocks are drawn at plotted size. Insert them at scale 48 in model space for a 1/4" plan and at
scale 1 in paper space.
3 Layers
3.1   Put new electrical work on the layers in Table 1. Do not draw on layer 0 or on the background layers.
Layer
Color
Use
E-POWR-DEVC
1
Receptacles, switches, junction boxes - new
E-POWR-EQPM
1
Disconnect switches and equipment connections - new
E-POWR-CIRC
3
Branch circuit wiring and home runs
E-POWR-PANL
6
Panelboards and transformers
E-ANNO-IDEN
2
Circuit numbers, home run labels, device notes
E-ANNO-KEYN
4
Keyed note markers
E-ANNO-SCHD
7
Schedules
E-ANNO-TEXT
7
General and keyed notes, titles
E-ANNO-LEGN
7
Symbol legend
E-ANNO-REVC
30
Revision clouds and deltas
Table 1. Electrical layers
4 Symbols
4.1   Use the template blocks in Table 2. The legend on each sheet shows only the symbols used on that sheet.
Symbol
Block
Meaning
Symbol
Block
Meaning
E-RCPT-DUP
Duplex receptacle, 20
A 125 V, NEMA 5-20R
E-RCPT-GFCI
Duplex receptacle,
GFCI type, 20 A 125 V
E-RCPT-QUAD
Double duplex
receptacle, 20 A 125
V
E-RCPT-QUAD-GFCI
Double duplex
receptacle, GFCI
protected
E-RCPT-SPCL
Special purpose
receptacle, rating as
noted
E-JBOX
Junction box

--- page 2 of 3 ---
FE-E-07  Issue 6  02 March 2026
Page 2
Norquist Harvest Equipment Company  |  Salina Works
Symbol
Block
Meaning
Symbol
Block
Meaning
E-CONN
Hard-wired equipment
connection
E-DISC-NF
Safety switch,
non-fused, rating as
noted
E-SW-MTR
Motor-rated toggle
switch
E-HOMERUN
Home run arrow, to
panel and circuit as
noted
E-PANEL
Panelboard, surface
E-KEYN
Keyed note
Table 2. Symbols
5 Branch circuits
5.1   Each item of fixed equipment has its own branch circuit and its own home run. Where the nameplate gives a
maximum overcurrent device, the branch breaker is that rating.
5.2   Conductors, equipment grounding conductor and conduit are taken from Table 3 by breaker rating. All
conductors are copper, THHN/THWN-2. Conduit is EMT. Two-pole and three-pole equipment circuits carry
no neutral unless the equipment needs one. 120 V circuits carry one hot, one neutral and one ground.
5.3   For a 120 V, 20 A circuit with a one-way length over 90 ft, use #10 for the hot, neutral and ground for the whole
circuit and keep the 20 A breaker. Measure from the panel to the farthest outlet along the conduit route,
including the rise and the drop. Routes run square to the building, overhead.
5.4   Up to three 120 V circuits on three different phases may share one home run conduit, each with its own
neutral.
5.5   Label each home run with panel and circuit numbers and the conductor and conduit callout, for example:
PP-9-1,3,5   3#6, 1#10G, 1"C. A schedule reference is accepted in place of the callout where the equipment
connection schedule carries it. Write the circuit number beside every outlet.
Breaker
Phase conductors (and neutral
where used)
Ground
Conduit
Example, 3-pole
15 A or 20 A
#12
#12
3/4 in.
3#12, 1#12G, 3/4"C
25 A or 30 A
#10
#10
3/4 in.
3#10, 1#10G, 3/4"C
35 A or 40 A
#8
#10
3/4 in.
3#8, 1#10G, 3/4"C
45 A, 50 A or 60 A
#6
#10
1 in.
3#6, 1#10G, 1"C
70 A
#4
#8
1-1/4 in.
3#4, 1#8G, 1-1/4"C
80 A or 100 A
#3
#8
1-1/4 in.
3#3, 1#8G, 1-1/4"C
Table 3. Branch circuit conductors and conduit
6 Equipment connections
6.1   Show a hard-wired connection symbol at the connection point given on the equipment layout. The last 3 ft is
liquidtight flexible conduit.
6.2   Where the machine has no disconnect switch of its own, show a non-fused safety switch, NEMA 12, within
sight of the machine: 30 A for circuits up to 30 A, 60 A for circuits of 35 A to 60 A. Mount it at 60 in. AFF on
the nearest wall or column, or on a floor-mounted strut stand where the machine stands away from walls.
Fans of 1/2 HP or less at 120 V take a motor-rated toggle switch.
6.3   Cord and plug equipment takes a receptacle of matching configuration, within reach of the cord.
7 Receptacles
7.1   Shop areas: 20 A, GFCI type duplex receptacles at 48 in. AFF, placed so that no point along the wall line is
more than 12'-6" from one, measured along the wall. Door openings do not count as wall. No more than 6
duplex receptacles on a circuit.

--- page 3 of 3 ---
FE-E-07  Issue 6  02 March 2026
Page 3
Norquist Harvest Equipment Company  |  Salina Works
7.2   Office and inspection rooms: 20 A duplex receptacles at 18 in. AFF, placed so that no point along the wall line
is more than 6'-0" from one. No more than 8 duplex receptacles on a circuit.
7.3   Workbenches: one double duplex receptacle at 44 in. AFF centered on the bench. Two benches may share a
circuit. Bench outlets and outlets for a particular machine are not counted toward 7.1 or 7.2. In shop areas all
125 V, 15 A and 20 A receptacles are GFCI protected, including bench and machine outlets.
7.4   A double duplex counts as two duplex receptacles.
8 Panel schedules
8.1   Show the complete schedule of every panel that the work changes, all circuits, in circuit number order with odd
numbers on the left. Existing loads keep their circuit numbers.
8.2   Use existing spare breakers of the right rating and poles before adding breakers. Mark each circuit E (existing,
no change), R (existing breaker reused for a new load) or N (new breaker). List unused positions as SPARE
or SPACE.
8.3   Enter load in VA for each pole. Equipment: nameplate FLA x circuit voltage, x 1.732 for three-phase, divided
equally among the poles. Receptacles: 180 VA for each duplex. Transformer feeding another panel: the total
connected load of that panel, one third on each phase.
8.4   Load types: M motors and machine tools, H electric heat, L lighting, R receptacles, E other equipment and
downstream panels. A machine that is partly heater and partly motor takes the type of its larger part.
8.5   Below the schedule give connected VA by phase, total connected VA, demand VA and demand amps.
Demand = total connected load + 25% of the H and L loads + 25% of the largest single motor in the panel
(motor FLA, not machine FLA; downstream panels excluded).
8.6   Assign single-pole and two-pole circuits so that the phases of a panel are as even as the fixed positions allow.
9 What a power plan sheet carries
9.1   (a) Power plan with title, scale and north arrow. (b) Equipment connection schedule: tag, description, volts and
phase, FLA, panel and circuit, breaker, conductors and conduit, disconnect or receptacle. (c) Panel
schedules. (d) Keyed notes and general notes. (e) Symbol legend. (f) Completed title block.
9.2   Sheets sent to the Engineer for checking carry status ISSUED FOR REVIEW and revision letter A. Number
revisions from 0 at issue for construction.
```

## NHE\_D-Size\_Electrical\_Template.dxf

[Open the file](inputs/NHE_D-Size_Electrical_Template.dxf) · CAD drawing (DXF), 51 KB

```
Drawing with 0 objects on the layers 0, Defpoints, G-ANNO-TTLB, E-POWR-DEVC, E-POWR-EQPM, E-POWR-CIRC, E-POWR-PANL, E-ANNO-IDEN, E-ANNO-KEYN, E-ANNO-SCHD, E-ANNO-TEXT, E-ANNO-LEGN, E-ANNO-REVC, G-VPRT
Text in the drawing:
```

## Panel\_Schedules\_PP-4B\_LP-4B\_Existing.xlsx

[Open the file](inputs/Panel_Schedules_PP-4B_LP-4B_Existing.xlsx) · Excel workbook, 12 KB

**Sheet: PP-4B**

| PANEL PP-4B |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Voltage: 480Y/277 V, 3-phase, 4-wire |   |   |   | Bus: 400 A |   |   |   |   | Main: 400 A MCB |   |   |   |
| Location: Rm 412, west wall at C-7 |   |   |   | Enclosure: NEMA 12, surface |   |   |   |   | AIC: 35 kA |   |   |   |
| Fed from: MDP-4, ckt 6, 400 A |   |   |   | Circuits: 42 |   |   |   |   | Verified: M. Boudreaux 06/02/2026 |   |   |   |
| CKT | LOAD DESCRIPTION | TYPE | TRIP | P | VA | PH | VA | P | TRIP | TYPE | LOAD DESCRIPTION | CKT |
| 1 | XFMR T-4B, 45 kVA (PNL LP-4B) | E | 70 | 3 | 2393 | A | 3333 | 3 | 20 | H | UH-7 UNIT HEATER, 10 kW | 2 |
| 3 | - |   |   |   | 2393 | B | 3333 |   |   |   | - | 4 |
| 5 | - |   |   |   | 2393 | C | 3333 |   |   |   | - | 6 |
| 7 | OHD-7 DOOR OPERATOR, 1-1/2 HP | M | 15 | 3 | 831 | A | 2240 | 1 | 20 | L | HIGH BAY LTG RM 412 NORTH | 8 |
| 9 | - |   |   |   | 831 | B | 2240 | 1 | 20 | L | HIGH BAY LTG RM 412 SOUTH | 10 |
| 11 | - |   |   |   | 831 | C | 0 | 1 | 20 |   | SPARE | 12 |
| 13 | SPACE |   |   |   |   | A | 0 | 3 | 60 |   | SPARE | 14 |
| 15 | - |   |   |   |   | B | 0 |   |   |   | - | 16 |
| 17 | - |   |   |   |   | C | 0 |   |   |   | - | 18 |
| 19 | SPARE |   | 30 | 3 | 0 | A | 0 | 3 | 30 |   | SPARE | 20 |
| 21 | - |   |   |   | 0 | B | 0 |   |   |   | - | 22 |
| 23 | - |   |   |   | 0 | C | 0 |   |   |   | - | 24 |
| 25 | SPARE |   | 20 | 3 | 0 | A |   |   |   |   | SPACE | 26 |
| 27 | - |   |   |   | 0 | B |   |   |   |   | - | 28 |
| 29 | - |   |   |   | 0 | C |   |   |   |   | - | 30 |
| 31 | SPACE |   |   |   |   | A |   |   |   |   | SPACE | 32 |
| 33 | - |   |   |   |   | B |   |   |   |   | - | 34 |
| 35 | - |   |   |   |   | C |   |   |   |   | - | 36 |
| 37 | SPACE |   |   |   |   | A |   |   |   |   | SPACE | 38 |
| 39 | - |   |   |   |   | B |   |   |   |   | - | 40 |
| 41 | - |   |   |   |   | C |   |   |   |   | - | 42 |
|   | CONNECTED VA, PHASE A |   |   |   | 8797 |   |   |   |   |   |   |   |
|   | CONNECTED VA, PHASE B |   |   |   | 8797 |   |   |   |   |   |   |   |
|   | CONNECTED VA, PHASE C |   |   |   | 6557 |   |   |   |   |   |   |   |
|   | TOTAL CONNECTED VA |   |   |   | 24151 |   |   |   |   |   |   |   |
|   | 25% OF H AND L LOADS |   |   |   | 3620 |   |   |   |   |   |   |   |
|   | 25% OF LARGEST MOTOR |   |   |   | 623 |   |   |   |   |   |   |   |
|   | DEMAND VA |   |   |   | 28394 |   |   |   |   |   |   |   |
|   | DEMAND AMPS |   |   |   | 34.1527 |   |   |   |   |   |   |   |
| FIELD NOTES |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Breaker and circuit positions verified with cover off, 06/02/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. 14-16-18: 60 A breaker was KIT WASH BOOTH. Load and wire removed 2025, breaker OFF, tested good. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. 19-21-23 was CV-11 CONVEYOR and 25-27-29 was CV-12 CONVEYOR. Load and wire removed 2025, breakers OFF, tested good. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. 20-22-24: 30 A breaker, never used. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. 13-15-17: MAU-2 breaker removed 11/2025. Space is clean, bus stabs good. |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. Ckts 8 and 10 are the room high bays and stay in service during the work. |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. Panel takes bolt-on breakers, 1, 2 or 3 pole, up to 100 A in any branch position. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: LP-4B**

| PANEL LP-4B |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Voltage: 208Y/120 V, 3-phase, 4-wire |   |   |   | Bus: 225 A |   |   |   |   | Main: 150 A MCB |   |   |   |
| Location: Rm 412, west wall at C-7 |   |   |   | Enclosure: NEMA 12, surface |   |   |   |   | AIC: 22 kA |   |   |   |
| Fed from: PP-4B ckt 1-3-5 via T-4B |   |   |   | Circuits: 42 |   |   |   |   | Verified: M. Boudreaux 06/02/2026 |   |   |   |
| CKT | LOAD DESCRIPTION | TYPE | TRIP | P | VA | PH | VA | P | TRIP | TYPE | LOAD DESCRIPTION | CKT |
| 1 | RCPT AISLE 4 N COLUMNS | R | 20 | 1 | 540 | A | 720 | 1 | 20 | R | RCPT AISLE 4 S COLUMNS | 2 |
| 3 | RCPT OFFICE 410 | R | 20 | 1 | 900 | B | 720 | 1 | 20 | R | RCPT OFFICE 410 | 4 |
| 5 | LTG OFFICE 410 | L | 20 | 1 | 640 | C | 180 | 1 | 20 | L | EXIT / EMERG LTG | 6 |
| 7 | TIME CLOCK / BADGE RDR | E | 20 | 1 | 200 | A | 600 | 1 | 20 | E | EWC-3 DRINKING FOUNTAIN | 8 |
| 9 | SPARE |   | 20 | 1 | 0 | B | 0 | 1 | 20 |   | SPARE | 10 |
| 11 | SPARE |   | 30 | 2 | 0 | C | 0 | 1 | 20 |   | SPARE | 12 |
| 13 | - |   |   |   | 0 | A | 0 | 1 | 20 |   | SPARE | 14 |
| 15 | SPARE |   | 40 | 3 | 0 | B | 0 | 1 | 20 |   | KIT LINE BENCH RCPT | 16 |
| 17 | - |   |   |   | 0 | C | 0 | 1 | 20 |   | KIT LINE BENCH RCPT | 18 |
| 19 | - |   |   |   | 0 | A | 300 | 1 | 20 | E | FA NAC PANEL | 20 |
| 21 | VENDING, AISLE 4 | E | 20 | 1 | 1200 | B | 0 | 1 | 20 |   | SPARE | 22 |
| 23 | RCPT ROOF AT RTU-6 | R | 20 | 1 | 180 | C | 1000 | 1 | 20 | E | IDF CLOSET 4-2 | 24 |
| 25 | SPACE |   |   |   |   | A |   |   |   |   | SPACE | 26 |
| 27 | SPACE |   |   |   |   | B |   |   |   |   | SPACE | 28 |
| 29 | SPACE |   |   |   |   | C |   |   |   |   | SPACE | 30 |
| 31 | SPACE |   |   |   |   | A |   |   |   |   | SPACE | 32 |
| 33 | SPACE |   |   |   |   | B |   |   |   |   | SPACE | 34 |
| 35 | SPACE |   |   |   |   | C |   |   |   |   | SPACE | 36 |
| 37 | SPACE |   |   |   |   | A |   |   |   |   | SPACE | 38 |
| 39 | SPACE |   |   |   |   | B |   |   |   |   | SPACE | 40 |
| 41 | SPACE |   |   |   |   | C |   |   |   |   | SPACE | 42 |
|   | CONNECTED VA, PHASE A |   |   |   | 2360 |   |   |   |   |   |   |   |
|   | CONNECTED VA, PHASE B |   |   |   | 2820 |   |   |   |   |   |   |   |
|   | CONNECTED VA, PHASE C |   |   |   | 2000 |   |   |   |   |   |   |   |
|   | TOTAL CONNECTED VA |   |   |   | 7180 |   |   |   |   |   |   |   |
|   | 25% OF H AND L LOADS |   |   |   | 205 |   |   |   |   |   |   |   |
|   | 25% OF LARGEST MOTOR |   |   |   | 0 |   |   |   |   |   |   |   |
|   | DEMAND VA |   |   |   | 7385 |   |   |   |   |   |   |   |
|   | DEMAND AMPS |   |   |   | 20.4987 |   |   |   |   |   |   |   |
| FIELD NOTES |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Breaker and circuit positions verified with cover off, 06/02/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Ckts 16 and 18 KIT LINE BENCH RCPT: abandoned. Wire pulled back and removed 3/2025. 20 A breakers are good, OFF, available. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. 11-13 was HEAT SEALER, 15-17-19 was SHRINK TUNNEL. Load and wire removed 2025, breakers OFF, tested good. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Ckt 6 and ckt 20 have handle lock-ons. Do not relocate. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Ckt 8 is a GFCI breaker. |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. T-4B is 45 kVA, 480 delta - 208Y/120, wall bracket between the two panels at 9 ft AFF. |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. Panel takes bolt-on breakers, 1, 2 or 3 pole, up to 100 A in any branch position. |   |   |   |   |   |   |   |   |   |   |   |   |

## SW-B4-A-112\_Equipment\_Layout\_RevC.dxf

[Open the file](inputs/SW-B4-A-112_Equipment_Layout_RevC.dxf) · CAD drawing (DXF), 110 KB

```
Drawing with 208 objects on the layers 0, Defpoints, G-ANNO-TTLB, A-WALL, A-WALL-PRTN, A-DOOR, A-GLAZ, S-GRID, S-COLS, A-EQPM, A-EQPM-NPWR, A-EQPM-IDEN, A-EQPM-CONN, A-EQPM-OVHD, A-FLOR-IDEN, A-ANNO-DIMS, A-ANNO-TEXT, E-POWR-PANL-E, E-POWR-CLNC, G-VPRT
Text in the drawing:
7
8
9
D
C
OHD-7  12'-0" x 12'-0"
PP-4B (E)
LP-4B (E)
T-4B (E)
KEEP CLEAR
EQ-01
CNC VERTICAL
MACHINING CENTER
EQ-02
CNC TURNING CENTER
EQ-03
KNEE MILL
EQ-04
ENGINE LATHE 17 x 60
EQ-05
SURFACE
GRINDER
EQ-06
WIRE EDM
EQ-07
BAND SAW
EQ-08
HEAT TREAT FURN.
EQ-09
PRESS
EQ-10
WASHER
EQ-11
PED. GRINDER
EQ-13
TIG
EQ-14
CMM
EQ-12 JIB
12'-0" R, ON COL. D-8
EF-4 ON ROOF
(MECH.)
WB-1
BENCH
WB-2
BENCH
WB-3
BENCH
WB-4
BENCH
TOOL CAB.
SURFACE
PLATE
FLAM. CAB.
DESK
GAGE
CAB.
LAYOUT
TABLE
TOOL AND DIE ROOM
412
INSPECTION
413
AISLE 4
OFFICE 410
OUTSIDE YARD
ASSEMBLY
```

## SW-B4-A-112\_Equipment\_Layout\_RevC.pdf

[Open the file](inputs/SW-B4-A-112_Equipment_Layout_RevC.pdf) · PDF, 367 KB

1 drawn or scanned page (367 KB).
