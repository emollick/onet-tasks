# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 69kV\_interface\_job\_26-1183.docx

[Open the file](inputs/69kV_interface_job_26-1183.docx) · Word document, 37 KB

#### 69 kV interface data: Red Oak data campus, Substation 2

Red Bluff Switchgear job 26-1183. Compiled by Raul Sullivan, Protection, from the owner's submittals and a site visit on 21 July 2026. The 69 kV yard belongs to the same owner as the switchgear, who has agreed in writing to accept trip signals from our lineup.

| **Item**                        | **52-T1 (transformer T1)**                                                                                                                                                                        | **52-T2 (transformer T2)**                      |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| Breaker                         | SF6 dead-tank, 69 kV, 2000 A                                                                                                                                                                      | SF6 dead-tank, 69 kV, 2000 A                    |
| Rated interrupting time         | 5 cycles at 60 Hz                                                                                                                                                                                 | 5 cycles at 60 Hz                               |
| Trip coils                      | TC1 and TC2                                                                                                                                                                                       | TC1 and TC2                                     |
| Transformer relay               | Mfr. standard numerical, with 50/51P, 87T                                                                                                                                                         | Same                                            |
| Existing trip path              | Relay output to 86T lockout, 86T contacts to TC1. Lockout operate time 12 ms                                                                                                                      | Same                                            |
| TC2                             | Wired to a spare solid-state output on the transformer relay. Not in use. Commissioned and tested                                                                                                 | Same                                            |
| Relay fiber input               | ST, 820 nm, multimode 62.5/125. Input recognition and logic 4 ms, then relay output. Solid-state output time included                                                                             | Same                                            |
| Relay 50P element               | Second 50P element is free. Operates in 8 ms or less from fault inception, independent of the fiber input. Can be combined with the fiber input in logic. Any pickup from 0.25 to 100 A secondary | Same                                            |
| HV current transformers         | 1200:5, on transformer side of breaker                                                                                                                                                            | 1200:5, on transformer side of breaker          |
| Fiber route to our lineup       | 410 m, 62.5/125 OM1 loose tube, two spare pairs                                                                                                                                                   | 655 m, 62.5/125 OM1 loose tube, two spare pairs |
| Splices and connectors in route | 4 connectors, no splices                                                                                                                                                                          | 4 connectors, no splices                        |

Both lockouts are reset by hand at the yard. Owner wants every transformer trip to operate the 86T so that the breaker cannot be reclosed by accident; he has no objection to a second path that operates at the same time.

Transformer primary and secondary protection settings are in the arc-flash study (J. Bennett).

## Arc\_flash\_study\_extract\_26-1183.pdf

[Open the file](inputs/Arc_flash_study_extract_26-1183.pdf) · PDF, 4 KB

```
Red Bluff Switchgear Co.   Arc-flash study extract, job 26-1183, issue 2
Page 1
Arc-flash study, 13.8 kV switchgear
Extract for equipment design. Red Oak data campus, Substation 2. Job 26-1183.
Prepared by Julie Bennett, P.E., Power Systems Studies, Red Bluff Switchgear Co. Issue 2, 30 July 2026.
Basis
IEEE 1584-2018. Nominal 13.8 kV. Gap between conductors 152 mm. Enclosure 1143 x 762 x 762 mm. Working
distance 36 in. (914 mm). Three-phase fault. Enclosure size correction applied.
69 kV source 4,000 MVA three-phase. T1 6.5%, T2 6.4% on 40 MVA. Load is static; there is no motor contribution.
Normal arrangement: 52-MA and 52-MB closed, 52-TIE open. Each main can carry the other side after a transfer, at
the same fault level.
Results with existing relaying
Location
Config.
Bolted
fault (kA)
Arcing
current
(kA)
Protective device
that clears
Clearing
time,
existing (s)
Incident
energy at 36
in. (cal/cm²)
Incoming cable compartment A (S4
rear)
HCB
22.3
21.2
52-T1, relay 51
0.55
22.1
Incoming cable compartment B (S7
rear)
HCB
22.6
21.5
52-T2, relay 51
0.55
22.5
Main breaker cell 52-MA (S4)
HCB
22.3
21.2
52-T1, relay 51
0.55
22.1
Main breaker cell 52-MB (S7)
HCB
22.6
21.5
52-T2, relay 51
0.55
22.5
Bus A: bus compartments, feeder
breaker cells, VT cell
VCBB
22.3
21.2
52-MA, relay 51
0.42
18.3
Bus B: bus compartments, feeder
breaker cells, VT cell, transition
bus
VCBB
22.6
21.5
52-MB, relay 51
0.42
18.5
Tie breaker cell (S5)
HCB
22.6
21.5
52-MA or 52-MB,
relay 51
0.42
18.6
Feeder cable compartments, all
HCB
22.6
21.5
Feeder breaker,
relay 51
0.31
13.9
Clearing time is relay operate time plus breaker interrupting time. It is the larger result of the full and reduced arcing
current cases. For main breaker cells the governing case is a fault on the line side of the breaker.
Settings used
Relay
CT
Pickup
Curve
Time dial
51 at 52-T1, 52-T2
1200:5
720 A primary
IEEE very inverse
3.1
51 at 52-MA, 52-MB
3000:5
3200 A
IEEE very inverse
2.2
51 at feeders
1200:5
1440 A
IEEE extremely inverse
1.8
Existing labels
With existing relaying every primary compartment is above 8 cal/cm². Labels will be reissued when the Generation 4
protection is settled. The study does not model light-based detection.
```

## E-4410\_RL-10\_drawings.pdf

[Open the file](inputs/E-4410_RL-10_drawings.pdf) · PDF, 59 KB

```
--- page 1 of 4 ---
RED BLUFF SWITCHGEAR CO.   Garland, Texas
One-line diagram
RBX-15 G4 / RL-10, job 26-1183.  R. Sullivan  24 Jul 2026
DWG E-4410  Rev 3
Sheet 1 of 4   Not to scale
BUS A   13.8 kV, 3000 A, 31.5 kA
BUS B   13.8 kV, 3000 A, 31.5 kA
69 kV, 60 Hz
52-T1
69 kV SF6
1200:5
T1  40/53.3/66.7 MVA
69 - 13.8Y/7.97 kV, Z = 6.5% on 40 MVA
neutral resistor 400 A
switchgear line
incoming cable terminations
52-MA
3000 A, normally closed
CT-MA, 3000:5 C400, one per phase
69 kV, 60 Hz
52-T2
69 kV SF6
1200:5
T2  40/53.3/66.7 MVA
69 - 13.8Y/7.97 kV, Z = 6.4% on 40 MVA
neutral resistor 400 A
switchgear line
incoming cable terminations
52-MB
3000 A, normally closed
CT-MB, 3000:5 C400, one per phase
52-TIE
3000 A
normally open
CT-TIE, 3000:5
transition bus (S5 rear to S6)
52-A1
1200:5
52-A2
1200:5
52-A3
1200:5
52-A4
1200:5
52-A5
1200:5
52-B1
1200:5
52-B2
1200:5
52-B3
1200:5
52-B4
1200:5
52-B5
1200:5
52-B6
1200:5
FUTURE
NOTES
1. Feeder load is static UPS and rectifier equipment. No motor contribution.
2. Mains and tie key-interlocked, two of three. Open transition only.
3. VT drawouts on Bus A (S3) and Bus B (S6) not shown.
4. Conventional CTs shown are in the base product and feed the base protective relays (5 A secondaries, shorting blocks provided).

--- page 2 of 4 ---
RED BLUFF SWITCHGEAR CO.   Garland, Texas
Front elevation and plan
RBX-15 G4 / RL-10, job 26-1183.  R. Sullivan  24 Jul 2026
DWG E-4410  Rev 3
Sheet 2 of 4   Not to scale
FRONT ELEVATION
LV
52-A1
52-A2
S1
LV
52-A3
52-A4
S2
LV
52-A5
BUS A VT
S3
LV
INSTR.
52-MA
S4
LV
INSTR.
52-TIE
S5
LV
BUS B VT
BLANK
S6
LV
INSTR.
52-MB
S7
LV
52-B1
52-B2
S8
LV
52-B3
52-B4
S9
LV
52-B5
52-B6
(future)
S10
PLAN
Breaker cells
Cables
A1 (up) A2 (low)
Main bus A
Breaker cells
Cables
A3 (up) A4 (low)
Main bus A
Breaker cells
Cables A5 (up)
low blanked
Main bus A
Breaker cells
Incoming
cables T1
Main bus A
Breaker cells
Transition
bus
Main bus A
Breaker cells
Blanked
Main bus B
Breaker cells
Incoming
cables T2
Main bus B
Breaker cells
Cables
B1 (up) B2 (low)
Main bus B
Breaker cells
Cables
B3 (up) B4 (low)
Main bus B
Breaker cells
Cables
B5 (up) B6 (low)
Main bus B
SHIPPING SPLIT
SHIPPING SPLIT
REAR
FRONT
1. Each section 36 in. wide, 95 in. high.  2. Bus barrier between S5 and S6 only.  3. All other compartments separated by grounded steel.
4. Field-bolted bus joints at the shipping splits only.

--- page 3 of 4 ---
340 mm, on camera axis
340 mm, on camera axis
RED BLUFF SWITCHGEAR CO.   Garland, Texas
Section through two-high feeder
RBX-15 G4 / RL-10, job 26-1183.  R. Sullivan  24 Jul 2026
DWG E-4410  Rev 3
Sheet 3 of 4   Not to scale
FRONT
REAR
UPPER BREAKER CELL
breaker truck
(withdrawn)
shutter
stabs
CV camera
PS-10
position
PS-10 is on the
camera axis. Stabs
are in the lower half
of the view.
LOWER BREAKER CELL
breaker truck
(withdrawn)
shutter
stabs
CV camera
PS-10
position
PS-10 is on the
camera axis. Stabs
are in the lower half
of the view.
MAIN-BUS
COMPARTMENT
joints insulated
with PVC boots
UPPER CABLE COMPARTMENT
termination pads, taped and booted
LOWER CABLE COMPARTMENT
termination pads, taped and booted
bus side
cable side
bus side
cable side
Rear cover.
Type 2B tested
as a plain cover,
10 ga steel,
no openings.
NOTES
1. All walls between compartments are grounded steel.
2. Camera and PS-10 positions are fixed by the cell. There is no other place for either that clears the truck and the shutters.
3. Interior surfaces: ANSI 70 white powder coat.
4. Line-potential clearance to ground 7.5 in. minimum; leads from stabs and pads cross it to reach the wall.
feeder CTs, on cable-side bushings

--- page 4 of 4 ---
290 mm, on camera axis
RED BLUFF SWITCHGEAR CO.   Garland, Texas
Section through main, S4 (S5 and S7 cells same)
RBX-15 G4 / RL-10, job 26-1183.  R. Sullivan  24 Jul 2026
DWG E-4410  Rev 3
Sheet 4 of 4   Not to scale
FRONT
REAR
52-MA, 52-MB, 52-TIE CELL
breaker truck
(withdrawn)
shutter
stabs
CV camera
PS-10
position
PS-10 is on the
camera axis. Stabs
are in the lower half
of the view.
INSTRUMENT COMPARTMENT
no primary conductors
MAIN-BUS
COMPARTMENT
joints insulated
with PVC boots
INCOMING CABLE COMPARTMENT
termination pads, taped and booted
bus side
cable side
Rear cover.
Type 2B tested
as a plain cover,
10 ga steel,
no openings.
NOTES
1. All walls between compartments are grounded steel.
2. Camera and PS-10 positions are fixed by the cell. There is no other place for either that clears the truck and the shutters.
3. Interior surfaces: ANSI 70 white powder coat.
4. Line-potential clearance to ground 7.5 in. minimum; leads from stabs and pads cross it to reach the wall.
main CTs, on bus-side bushings (tie CTs: cable-side bushings)
```

## FW\_Red\_Bluff\_G4.eml

[Open the file](inputs/FW_Red_Bluff_G4.eml) · email, 1 KB

```
From: Gabriel Webb <gwebb@whiterocklightguide.com>
To: Applications Engineering <applications@whiterocklightguide.com>
Cc: Yasmin Anderson <yanderson@whiterocklightguide.com>
Date: Mon, 17 Aug 2026 13:42:10 -0500
Subject: FW: Red Bluff G4 package

All,

Leticia's request came in this morning. Her files are in the folder, nothing
missing as far as I can tell. This is a paid study (PO 88120), not a quote.

Two things from my side.

LumaCoil. We have about $90k of it on the shelf and Red Bluff would be the
first switchgear OEM to design it in. It is also cheaper than the Ostrander
kit on both of her reference lineups and it goes in with cable ties. I would
like to see it in the package if it can be there.

Loops. We quoted both LP-P and LP-S. The PMMA is in stock and costs less than
half as much. Most arc-relay customers take it.

Leticia reads everything and checks the arithmetic. She will also take this
straight to her freeze meeting, so make sure it says what we mean.

Yasmin is out until the 31st. Send it direct to Leticia and copy me.

Gabriel Webb
Account Manager, White Rock Lightguide Company
Dallas, Texas
```

## G4\_pricing\_2026-08-13.xlsx

[Open the file](inputs/G4_pricing_2026-08-13.xlsx) · Excel workbook, 8 KB

**Sheet: Pricing Aug 2026**

| RBX-15 G4 sensing package: supplier pricing. Alexis Huang, Purchasing. 13 August 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| US dollars, delivered Garland. All at our forecast annual quantity (640 sections), so use one price whatever the lineup size. Quotes valid to 31 December 2026. |   |   |   |   |   |   |   |
| Feature | Part no. | Supplier | Description | Unit | Unit price | Quote | Lead time (weeks) |
| F1 | ABR-1 | Norvane Protection | Arc relay base unit, electromechanical trip outputs | each | 2150 | NP-26-3308 | 6 |
| F1 | ABR-2 | Norvane Protection | Arc relay base unit, solid-state trip outputs | each | 2950 | NP-26-3308 | 8 |
| F1 | ABR-X10 | Norvane Protection | Sensor module, 10 point-sensor inputs, 4 trip outputs (type follows base unit) | each | 640 | NP-26-3308 | 6 |
| F1 | PS-10 | Norvane Protection | Point light sensor with 10 m plastic-fiber lead | each | 86 | NP-26-3308 | 4 |
| F1 | LP-P | White Rock Lightguide | Bare light-collecting loop, PMMA, up to 60 m | loop | 95 | WR-Q-26-0871 | 2 |
| F1 | LP-S | White Rock Lightguide | Bare light-collecting loop, silica core, up to 60 m | loop | 210 | WR-Q-26-0871 | 4 |
| F2/F3 | FL-6 | Corrigan Thermal Optics | Fluorescence-decay thermometer, 6 channels | each | 465 | CTO 11926 | 6 |
| F2/F3 | FL-12 | Corrigan Thermal Optics | Fluorescence-decay thermometer, 12 channels | each | 810 | CTO 11926 | 6 |
| F2/F3 | FL-18 | Corrigan Thermal Optics | Fluorescence-decay thermometer, 18 channels | each | 1130 | CTO 11926 | 6 |
| F2/F3 | FP-D | Corrigan Thermal Optics | Fluorescence probe, PTFE-jacketed lead, 6 m | each | 61 | CTO 11926 | 4 |
| F2/F3 | FP-A | Corrigan Thermal Optics | Fluorescence probe, stainless interlocked-armor lead, 6 m | each | 61 | CTO 11926 | 4 |
| F2/F3 | FI-4 | Brightline Sensing | Grating interrogator, 4 channels | each | 7900 | BS-Q2026-415 | 12 |
| F2/F3 | FI-8 | Brightline Sensing | Grating interrogator, 8 channels | each | 13600 | BS-Q2026-415 | 12 |
| F2/F3 | FI-16 | Brightline Sensing | Grating interrogator, 16 channels | each | 21000 | BS-Q2026-415 | 14 |
| F2/F3 | GS-1 | Brightline Sensing | Grating temperature sensor, ceramic body, in customer-specified array, connectors included | sensor | 38 | BS-Q2026-415 | 10 |
| F2/F3 | RD-2 | Halden Distributed Sensing | Raman distributed temperature unit, 2 channels, with 500 m fiber | each | 26500 | H-7714 | 16 |
| F2/F3 | SW-R | Pinnacle Wave Devices | Surface-acoustic-wave reader, one per section | each | 390 | PW-2026-55 | 8 |
| F2/F3 | SW-T | Pinnacle Wave Devices | Surface-acoustic-wave temperature tag (passive) | each | 41 | PW-2026-55 | 8 |
| F4 | LC-PD-R | White Rock Lightguide | LumaCoil PD receiver, up to 16 fibers | each | 1150 | WR-Q-26-0871 | 3 |
| F4 | LC-PD-F | White Rock Lightguide | LumaCoil fluorescent fiber set for one section | section | 340 | WR-Q-26-0871 | 3 |
| F4 | PD-B | Ostrander Diagnostics | PD acquisition unit, 32 inputs | each | 2400 | OD-60177 | 9 |
| F4 | PD-T | Ostrander Diagnostics | Transient-earth-voltage sensor, one per section | each | 145 | OD-60177 | 9 |
| F4 | PD-H | Ostrander Diagnostics | Split-core high-frequency CT for cable screen earth, one per cable compartment | each | 110 | OD-60177 | 9 |
| F5 | CV-W | Meridian Compact Vision | Cell camera, white illuminator | each | 168 | MCV-90412 | 5 |
| F5 | CV-IR | Meridian Compact Vision | Cell camera, 850 nm illuminator | each | 154 | MCV-90412 | 5 |
| F5 | CV-H | Meridian Compact Vision | Camera hub, 16 ports | each | 690 | MCV-90412 | 5 |
| F6 | IW-C | Keystone Infrared | Infrared window, calcium fluoride, 75 mm clear | each | 195 | KI-4471 | 7 |
| F6 | IW-P | Keystone Infrared | Infrared window, reinforced polymer, 75 mm clear | each | 212 | KI-4471 | 7 |
| F7 | OC-3 | Arclight Metering | Fiber-optic current sensor, three-phase set with electronics | set | 5900 | AM-26-118 | 20 |
| F8 | LK-P | Fenwick Datalink | Interpanel link, 650 nm, plastic fiber, pair of transceivers with 20 m cable | link | 58 | FD-33095 | 3 |
| F8 | LK-H | Fenwick Datalink | Link, 650 nm, hard-clad silica 200/230, pair of transceivers, no cable | link | 140 | FD-33095 | 5 |
| F8 | LK-G | Fenwick Datalink | Link, 820 nm, multimode 62.5/125, ST, pair of transceivers, no cable | link | 380 | FD-33095 | 5 |

## HR-2291\_continuous\_current\_test.pdf

[Open the file](inputs/HR-2291_continuous_current_test.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Red Bluff Switchgear Co.   HR-2291   9 March 2023
Page 1
Continuous current test report HR-2291
Red Bluff Switchgear Co., Garland test laboratory. Report issued 9 March 2023. Test engineer: Noah Kelly.
1. Test object
RBX-15 Generation 3 metal-clad switchgear, three sections bolted together: one main section (3000 A breaker,
lower cell), and two two-high feeder sections with 1200 A breakers. Main bus 3000 A, silver-plated copper,
insulated. Serial RB-G3-T07. Tested to IEEE C37.20.2 as a continuous current test, three-phase, 60 Hz, until three
readings in a row at 30-minute intervals changed by no more than 1 °C.
2. Conditions
Run 1
Run 2
Main breaker and bus current
2000 A
3000 A
Each feeder breaker
1200 A
1200 A
Date
21 Feb 2023
23 Feb 2023
Duration to stable
7 h 30 min
9 h 00 min
Air outside enclosure, mean of three oil cups
24.9 °C
24.8 °C
Oil cups 1 / 2 / 3
24.7 / 24.9 / 25.1 °C
24.6 / 24.8 / 25.0 °C
3. Instruments
Type T thermocouples, 24 AWG, lab numbers TC-201 to TC-233, calibrated 11 January 2023. Data logger DL-04,
calibrated 14 November 2022. Expanded uncertainty ±1.1 °C.
4. Readings at end of run
Temperatures in °C as read. Main section:
Ch.
Location
Run 1
2000 A
Run 2
3000 A
1
Main breaker cell, line-side stab, A phase
61.2
82.9
2
Main breaker cell, line-side stab, B phase
64.0
86.1
3
Main breaker cell, line-side stab, C phase
60.9
82.2
4
Main breaker cell, load-side stab, A phase
60.1
80.8
5
Main breaker cell, load-side stab, B phase
62.7
84.4
6
Main breaker cell, load-side stab, C phase
59.8
80.1
7
Main breaker cell, air, at PS-10 position
38.8
46.2
8
Main breaker cell, air, at camera position
37.9
45.1
9
Main-bus compartment, bus bar, B phase, center
60.3
81.7
10
Main-bus compartment, bus joint, A phase
58.8
79.6
11
Main-bus compartment, bus joint, B phase
61.5
83.0
12
Main-bus compartment, bus joint, C phase
58.2
78.7
13
Main-bus compartment, air, mid height
43.0
53.9
14
Main-bus compartment, air, top, along loop path
46.1
59.3
15
Incoming cable compartment, pad, A phase
45.0
57.3
16
Incoming cable compartment, pad, B phase
46.4
59.2
17
Incoming cable compartment, pad, C phase
44.8
56.8
18
Incoming cable compartment, air, top
36.9
44.1
19
Low-voltage compartment, air
34.2
37.9
Center feeder section (the hotter of the two):

--- page 2 of 2 ---
Red Bluff Switchgear Co.   HR-2291   9 March 2023
Page 2
Ch.
Location
Run 1
2000 A
Run 2
3000 A
20
Upper breaker cell, line-side stab, B phase
59.9
61.8
21
Upper breaker cell, load-side stab, B phase
58.7
60.3
22
Upper breaker cell, air, at PS-10 position
39.5
41.0
23
Upper breaker cell, air, at camera position
38.6
40.2
24
Lower breaker cell, line-side stab, B phase
58.1
59.6
25
Lower breaker cell, air, at PS-10 position
36.9
38.0
26
Main-bus compartment, bus bar, B phase
55.4
72.9
27
Main-bus compartment, air, top, along loop path
42.3
51.6
28
Upper cable compartment, pad, B phase
54.8
56.2
29
Upper cable compartment, air, top
38.4
39.6
30
Lower cable compartment, pad, B phase
53.1
54.0
31
Lower cable compartment, air, top
36.2
37.1
32
Low-voltage compartment, air
33.6
34.8
33
Interpanel wireway, air
33.9
35.2
5. Result
All primary connections, bus and cable pads met the limits of IEEE C37.20.2 for silver-surfaced connections in both
runs. The test object passed.
6. Notes
Air channels 7, 8, 13, 14, 22, 23, 25 and 27 are for information and were placed at the request of Product
Engineering. Anti-condensation heaters were off. Channel 12 was re-seated at 2 h 10 min in Run 2.
```

## PRD-0417\_RBX-15\_G4\_rev\_D.docx

[Open the file](inputs/PRD-0417_RBX-15_G4_rev_D.docx) · Word document, 39 KB

Document PRD-0417, Rev D. Owner: Leticia Carter, Director of Product Engineering. Supersedes Rev C (2 June 2026). Design freeze 30 October 2026; first customer shipment 22 March 2027.

#### 1. Product

RBX-15 is our 15 kV class metal-clad switchgear: drawout vacuum breakers, one-high mains and ties, two-high feeders, main bus at 1200, 2000 or 3000 A, 31.5 kA symmetrical, 95 kV BIL. Primary bus, bus joints and cable terminations are insulated throughout, as IEEE C37.20.2 requires of metal-clad gear. The enclosure carries an IEEE C37.20.7 Type 2B arc-resistant rating at 31.5 kA for 0.5 s. All RBX-15 breakers have a rated interrupting time of 3 cycles at 60 Hz.

Generation 4 keeps the enclosure, breaker and bus of Generation 3. What is new is the sensing, protection and viewing package described here.

#### 2. Volume and cost

Forecast is 640 vertical sections a year in about 100 lineups. Lineups shipped over the last three years divide as follows.

| **Sections in lineup** | **Share of lineups** |
|------------------------|----------------------|
| 2 to 4                 | 41%                  |
| 5 to 8                 | 34%                  |
| 9 to 12                | 17%                  |
| 13 or more             | 8%                   |

The Generation 4 package is one architecture, built from the same part families, for every lineup size. It is costed on two reference lineups:

| **Reference lineup** | **Description**                                                | **Limit, direct material per vertical section** |
|----------------------|----------------------------------------------------------------|-------------------------------------------------|
| RL-10                | 10 sections, main-tie-main, 3000 A bus (Red Oak data campus)   | \$3,500                                         |
| RL-4                 | 4 sections, single-ended, 2000 A bus (standard catalog lineup) | \$5,600                                         |

Costs come from the August pricing sheet. Count in-gear material only. Leave out labor, field cable outside the gear, and the conventional current transformers and protective relays already in the base product.

#### 3. Service conditions

Indoor. Ambient air outside the enclosure from -30 °C to +40 °C. Altitude to 3,300 ft. The gear must carry rated continuous current at the top of that range.

#### 4. Features

Must items are not traded. Should items are traded against each other, on evidence, if they do not all fit. Want items go in only if everything above them is in and there is still money.

| **No.** | **Feature**                                      | **Requirement**                                                                                                                                                                                                                                                                      | **Rank** |
|---------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| F1      | Arc-flash detection and trip                     | For an arcing fault in any compartment that contains primary conductors, limit incident energy at 36 in. to 4.0 cal/cm² or less, with at least 5% in hand on our calculation. Normal system arrangement. Applies whenever the bus is energized, racking included. No nuisance trips. | Must     |
| F2      | Temperature of breaker stabs and main-bus joints | Continuous reading at each stationary primary disconnect (stab) and each field-bolted main-bus joint, each phase. Range -30 to +180 °C, accuracy ±2 °C, new reading at least every 10 s. Any one point may run hot while the others stay at ambient.                                 | Must     |
| F3      | Temperature of cable terminations                | As F2, one point per phase on each set of cable termination pads.                                                                                                                                                                                                                    | Should   |
| F4      | Partial discharge                                | On-line indication of partial discharge of 100 pC and above in the cast-epoxy current transformers and bushings and in the cable terminations, and on insulation surfaces. Located to the section.                                                                                   | Must     |
| F5      | Viewing the racking operation                    | An operator at the remote racking station, at least 30 ft away, sees the shutters and stabs of any drawout breaker cell live on a screen while racking, with all doors shut.                                                                                                         | Must     |
| F6      | Infrared viewing windows                         | One window in the rear cover of every cable compartment and one for every section's main-bus compartment, for the customer's own long-wave (8 to 14 µm) camera. Requested by Sales; three competitors list them.                                                                     | Should   |
| F7      | Optical current sensing                          | Replace the iron-core CTs at mains and tie with fiber-optic current sensors, 0.3 class metering and protection.                                                                                                                                                                      | Want     |
| F8      | Isolated signalling                              | No copper for trip or data signals between sections, or between the lineup and any upstream breaker. One link from each section to the lineup gateway.                                                                                                                               | Must     |

#### 5. Rules that apply to everything

R1. The Generation 3 design tests and certificates carry over, including dielectric, temperature-rise and arc-resistance. There is no repeat of any of them in the program or the budget.

R2. No batteries and no active electronics at line potential.

R3. Leads from single-point probes end in the low-voltage compartment of their own section. A shared fiber (a loop or a sensor array) may cross a shipping split through bulkhead connectors.

R4. Cells marked "future" in a lineup schedule are fitted, wired and costed as though the breaker and its cables were in place.

R5. Parts must be in production and quoted. No development items.

#### 6. Revision record

| **Rev** | **Date**    | **Change**                                                                                |
|---------|-------------|-------------------------------------------------------------------------------------------|
| B       | 14 Apr 2026 | F5 added after the Beaumont racking event.                                                |
| C       | 2 Jun 2026  | F6 and F7 added at request of Sales (M. Hussain).                                         |
| D       | 11 Aug 2026 | RL-4 limit added. F1 limit lowered from 8.0 to 4.0 cal/cm². F2 range extended to +180 °C. |

## RBX-15\_field\_events\_2016-2026.xlsx

[Open the file](inputs/RBX-15_field_events_2016-2026.xlsx) · Excel workbook, 11 KB

**Sheet: Field events**

| RBX-15 field event log, Generations 2 and 3, February 2016 to June 2026. Olga Fontenot, Field Service. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One line per event where we had a teardown or a service engineer's report. About 4,900 sections in service. |   |   |   |   |   |   |   |   |
| Event | Date | Job shipped | State | Site type | Cell or compartment | Findings (from service report and teardown) | Outage (h) | Cost to customer and us (US\$) |
| FS-16-101 | 2016-04-30 | 2010 | LA | Municipal utility | Main-bus compartment | Field joint at split, A phase. Infrared survey saw boot only, 6 °C above its neighbors. Joint was at about 140 °C by plating color. | 41.9 | 191900 |
| FS-16-102 | 2016-07-30 | 2010 | NM | Hospital | Cable compartment | Lug undersized for cable, crimp hot. Boot melted. | 36.7 | 229700 |
| FS-16-103 | 2016-08-05 | 2009 | LA | Water utility | Breaker cell | A phase line stab overheated. Dust and dried grease in cluster. | 32.4 | 88200 |
| FS-16-104 | 2016-08-19 | 2009 | AR | University | Low-voltage compartment | Interlock key cylinder seized. | 12.7 | 8700 |
| FS-17-105 | 2017-01-16 | 2011 | OK | Refinery | Breaker cell | Breaker left in between test and connected. Indicator read connected. | 25.9 | 48900 |
| FS-17-106 | 2017-02-13 | 2010 | CO | Food plant | Cable compartment | Termination punctured under stress cone. Knife nick in the insulation. | 32.9 | 78500 |
| FS-17-107 | 2017-05-10 | 2010 | TX | Hospital | Main-bus compartment | Arcing fault, tool left on bus at maintenance. | 182.9 | 312100 |
| FS-17-108 | 2017-09-01 | 2014 | TX | Food plant | Cable compartment | Aluminum lug on silver pad with no washer. Heated, then faulted to ground. | 91.6 | 155600 |
| FS-17-109 | 2017-09-25 | 2015 | AR | Refinery | Cable compartment | Incoming cable pad, C phase. Belleville washers left out. Termination lost. | 54.7 | 83900 |
| FS-17-110 | 2017-10-11 | 2013 | TX | Steel mill | Breaker cell | Line stab B phase burnt. Replacement breaker had wrong cluster. | 18.5 | 96000 |
| FS-17-111 | 2017-10-30 | 2016 | OK | Food plant | Cable compartment | Cold-shrink termination failed. Cut-back wrong, void at screen edge under the stress cone. | 42.5 | 289000 |
| FS-17-112 | 2017-11-09 | 2010 | TX | University | Cable compartment | Parallel cables on incoming, one lug carrying nearly all the current. Termination failed. | 56.6 | 61300 |
| FS-17-113 | 2017-12-06 | 2009 | TX | Municipal utility | Cable compartment | Load pad joint hot under boot. Found by smell. | 95.7 | 144700 |
| FS-18-114 | 2018-01-25 | 2012 | AR | Refinery | Breaker cell | Epoxy CT failed. Delamination between core screen and resin. | 53.4 | 109600 |
| FS-18-115 | 2018-03-06 | 2013 | TX | Hospital | Breaker cell | CT flashed internally. Casting void about 3 mm, not visible outside. | 109.9 | 156000 |
| FS-18-116 | 2018-05-23 | 2012 | TX | University | Breaker cell | Breaker not fully seated. C phase line stab pitted, bushing scorched. | 12.2 | 40600 |
| FS-18-117 | 2018-06-04 | 2012 | TX | Data center | Breaker cell | Load-side stab A phase discolored, cluster misaligned after re-rack. | 14.8 | 49400 |
| FS-18-118 | 2018-06-30 | 2009 | NM | Pipeline station | Main-bus compartment | Shipping-split joint never torqued by erector. Boot discolored, all phases. | 76.3 | 106800 |
| FS-18-119 | 2018-07-26 | 2011 | CO | Food plant | Low-voltage compartment | Heater thermostat failed. | 5.9 | 19900 |
| FS-18-120 | 2018-07-28 | 2017 | KS | Food plant | Low-voltage compartment | Relay failed self-test. Replaced. | 9.3 | 4800 |
| FS-18-121 | 2018-08-09 | 2016 | OK | Municipal utility | Breaker cell | Stab bolt to bushing stud loose, A phase. | 33 | 71600 |
| FS-18-122 | 2018-12-22 | 2016 | TX | Municipal utility | Low-voltage compartment | VT fuse blown. | 5.4 | 2200 |
| FS-19-123 | 2019-05-07 | 2017 | TX | Refinery | Cable compartment | Termination failed inside, one year after install. Contamination under tube. | 84 | 190800 |
| FS-19-124 | 2019-10-10 | 2012 | KS | University | Cable compartment | Tracking over surface of termination sheds. Condensation, heater off. | 18.8 | 98900 |
| FS-20-125 | 2020-01-29 | 2011 | OK | Hospital | Low-voltage compartment | Data dropouts from S2, shared copper tray with CT leads. | 14.1 | 21100 |
| FS-20-126 | 2020-03-29 | 2016 | NM | Refinery | Breaker cell | Cast-epoxy CT, C phase, failed to ground. Sectioned: void at primary conductor, treeing outward. | 66.8 | 137700 |
| FS-20-127 | 2020-07-11 | 2014 | LA | Pipeline station | Main-bus compartment | Bus support bushing failed through the wall. Void in casting. | 31.8 | 147600 |
| FS-20-128 | 2020-08-27 | 2011 | OK | Data center | Low-voltage compartment | Charging motor limit switch failed. | 11.1 | 7700 |
| FS-20-129 | 2020-11-26 | 2017 | CO | Water utility | Breaker cell | Stationary bushing, A phase. Crack inside casting, tree growth along it. | 55.4 | 297300 |
| FS-21-130 | 2021-01-20 | 2015 | NM | Pipeline station | Low-voltage compartment | False breaker status, induced noise on interpanel control wiring. | 10.4 | 14800 |
| FS-21-131 | 2021-01-30 | 2012 | KS | Pipeline station | Breaker cell | Surface tracking on standoff insulator after roof leak. | 38 | 97600 |
| FS-21-132 | 2021-07-10 | 2019 | CO | Steel mill | Breaker cell | Stab plating worn after about 600 rackings. Bushing mouth charred. | 12 | 38400 |
| FS-21-133 | 2021-08-09 | 2018 | NM | Data center | Low-voltage compartment | Trip coil open circuit. | 10.3 | 11300 |
| FS-22-134 | 2022-01-11 | 2020 | OK | Refinery | Breaker cell | Primary bushing punctured. Debonded at center conductor. | 61.5 | 175300 |
| FS-22-135 | 2022-01-12 | 2018 | CO | Municipal utility | Main-bus compartment | Splice plate at split installed without joint compound, C phase hot. | 35.5 | 144500 |
| FS-22-136 | 2022-04-01 | 2019 | NM | University | Breaker cell | Cluster cocked, three fingers carrying the current. | 38.7 | 42900 |
| FS-22-137 | 2022-10-16 | 2017 | TX | Refinery | Cable compartment | Feeder cable lug overheated under tape. Found when relay tripped on ground fault. | 49.5 | 54500 |
| FS-23-138 | 2023-03-11 | 2015 | CO | Data center | Cable compartment | Termination failed. Trapped air under stress-control tube. | 95.8 | 98800 |
| FS-23-139 | 2023-03-26 | 2015 | AR | Pipeline station | Cable compartment | Arcing fault, rat across feeder pads. | 84.9 | 439400 |
| FS-23-140 | 2023-07-11 | 2022 | TX | Refinery | Breaker cell | Racking screw sheared, position unknown for two hours. | 34.3 | 87400 |
| FS-23-141 | 2023-07-20 | 2021 | TX | University | Breaker cell | Lower line-side stab, B phase, finger cluster springs annealed. Silver worn through. | 11.8 | 45800 |
| FS-23-142 | 2023-07-29 | 2021 | TX | Airport | Breaker cell | Load stab hot, found at overhaul. Insulating tube brittle. | 35.9 | 54500 |
| FS-23-143 | 2023-09-09 | 2015 | TX | Municipal utility | Cable compartment | Arcing fault at feeder cable termination. Feeder relay cleared it in 0.3 s. | 200.1 | 255500 |
| FS-23-144 | 2023-09-25 | 2019 | KS | Refinery | Breaker cell | Shutter stuck open, found when door opened. | 47.7 | 84100 |
| FS-23-145 | 2023-10-01 | 2016 | CO | Pipeline station | Breaker cell | C phase load stab overheated under 1,120 A. | 17.6 | 18600 |
| FS-24-146 | 2024-01-05 | 2022 | KS | Pipeline station | Cable compartment | B phase lug loose. Annual infrared survey five months earlier, rear cover off, reported no finding; joint taped and booted. | 54.8 | 112500 |
| FS-24-147 | 2024-02-16 | 2021 | CO | Hospital | Cable compartment | Two-hole lug B phase, bolts at half torque. Tape and boot carbonized. | 91.6 | 238300 |
| FS-24-148 | 2024-03-03 | 2015 | TX | University | Cable compartment | Lug bolts loose after cable pull moved the pad. | 50.2 | 87300 |
| FS-24-149 | 2024-06-19 | 2021 | NM | Airport | Breaker cell | Breaker racked against bent shutter linkage. | 16.8 | 126500 |
| FS-24-150 | 2024-06-29 | 2015 | TX | Refinery | Low-voltage compartment | Undervoltage relay mis-set. | 15.1 | 3300 |
| FS-24-151 | 2024-07-28 | 2018 | OK | University | Low-voltage compartment | Communication card damaged by surge on copper link to substation RTU. | 2.6 | 19000 |
| FS-24-152 | 2024-08-01 | 2021 | TX | Data center | Breaker cell | B phase stab heat-damaged. Contact pressure low on three fingers. | 35.9 | 30300 |
| FS-24-153 | 2024-09-07 | 2019 | TX | Airport | Breaker cell | Secondary plug trapped by breaker while racking. | 31.7 | 13000 |
| FS-24-154 | 2024-10-06 | 2019 | KS | Food plant | Cable compartment | Corona pitting on adjacent phase jackets touching each other. | 13.1 | 108400 |
| FS-25-155 | 2025-02-13 | 2019 | CO | Steel mill | Low-voltage compartment | Spurious trip, voltage transient on interpanel trip wire when capacitor bank switched. | 2.9 | 12800 |
| FS-25-156 | 2025-04-01 | 2016 | TX | Steel mill | Main-bus compartment | Field joint at shipping split, B phase, two of four bolts finger-tight under boot. | 35.8 | 101900 |
| FS-25-157 | 2025-04-14 | 2023 | KS | Airport | Cable compartment | Cable pad joint loose, A phase, after customer re-terminated cables. | 56.8 | 182400 |

… (6 more rows in the original file)

## Reference\_lineup\_schedules.xlsx

[Open the file](inputs/Reference_lineup_schedules.xlsx) · Excel workbook, 8 KB

**Sheet: RL-10**

| RL-10 lineup schedule. Job 26-1183, Red Oak data campus, Substation 2. 3000 A main bus. Drawing E-4410. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Section | Shipping group | Upper front cell | Lower front cell | Main-bus compartment | Rear upper compartment | Rear lower compartment | Interpanel link run to gateway (m) | Notes |
| S1 | 1 | 52-A1 feeder, 1200 A | 52-A2 feeder, 1200 A | Bus A | Cables, 52-A1 | Cables, 52-A2 | 9.5 |   |
| S2 | 1 | 52-A3 feeder, 1200 A | 52-A4 feeder, 1200 A | Bus A | Cables, 52-A3 | Cables, 52-A4 | 8 |   |
| S3 | 1 | 52-A5 feeder, 1200 A | Bus A VT drawout (primary fuses) | Bus A | Cables, 52-A5 | Blanked. No primary conductors | 6.5 | Right-hand bus joint is the field joint to S4; made up and instrumented from S3 |
| S4 | 2 | Instruments only, no primary | 52-MA main, 3000 A | Bus A | Incoming cables from T1 (one compartment, full height) | (part of upper) | 5 |   |
| S5 | 2 | Instruments only, no primary | 52-TIE tie, 3000 A, normally open | Bus A | Transition bus from tie load side to S6 (one compartment, full height) | (part of upper) | 2 | Gateway is in this section |
| S6 | 2 | Bus B VT drawout (primary fuses) | Blanked. No primary conductors | Bus B, with riser from transition bus | Blanked. No primary conductors | Blanked. No primary conductors | 5 | Right-hand bus joint is the field joint to S7; made up and instrumented from S6 |
| S7 | 3 | Instruments only, no primary | 52-MB main, 3000 A | Bus B | Incoming cables from T2 (one compartment, full height) | (part of upper) | 6.5 |   |
| S8 | 3 | 52-B1 feeder, 1200 A | 52-B2 feeder, 1200 A | Bus B | Cables, 52-B1 | Cables, 52-B2 | 8 |   |
| S9 | 3 | 52-B3 feeder, 1200 A | 52-B4 feeder, 1200 A | Bus B | Cables, 52-B3 | Cables, 52-B4 | 9.5 |   |
| S10 | 3 | 52-B5 feeder, 1200 A | 52-B6 FUTURE. Stationary element, stabs and shutters fitted | Bus B | Cables, 52-B5 | Cables, 52-B6 (future) | 11 |   |
| Each drawout breaker cell has six stationary primary disconnects (three line side, three load side). VT drawers are not breaker cells. |   |   |   |   |   |   |   |   |
| The tie has bus on both sides and no cable termination pads. |   |   |   |   |   |   |   |   |
| Main-bus compartments are open to one another along the run of Bus A (S1 to S5) and along Bus B (S6 to S10). There is a barrier between S5 and S6. |   |   |   |   |   |   |   |   |
| Every other compartment is closed off from its neighbors by grounded metal. |   |   |   |   |   |   |   |   |
| A bare-fiber loop run down one side of the bus and back: 24.5 m for Bus A, 27.0 m for Bus B, both including the tails to the low-voltage compartment of S5. |   |   |   |   |   |   |   |   |
| Bus joints between sections inside one shipping group are factory-made and are not "field-bolted". |   |   |   |   |   |   |   |   |
| Normal arrangement: both mains closed, tie open. Key interlock: no more than two of the three closed at once. Transfers are open transition. |   |   |   |   |   |   |   |   |
| System is wye, low-resistance grounded at each transformer, 400 A. |   |   |   |   |   |   |   |   |

**Sheet: RL-4**

| RL-4 lineup schedule. Catalog single-ended lineup, 2000 A main bus. One shipping group. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Section | Shipping group | Upper front cell | Lower front cell | Main-bus compartment | Rear upper compartment | Rear lower compartment | Interpanel link run to gateway (m) | Notes |
| S1 | 1 | Bus VT drawout (primary fuses) | 52-M main, 2000 A | Bus | Incoming cables (one compartment, full height) | (part of upper) | 2 | Gateway is in this section. One upstream breaker assumed, by others |
| S2 | 1 | 52-F1 feeder, 1200 A | 52-F2 feeder, 1200 A | Bus | Cables, 52-F1 | Cables, 52-F2 | 3.5 |   |
| S3 | 1 | 52-F3 feeder, 1200 A | 52-F4 feeder, 1200 A | Bus | Cables, 52-F3 | Cables, 52-F4 | 5 |   |
| S4 | 1 | 52-F5 feeder, 1200 A | 52-F6 feeder, 1200 A | Bus | Cables, 52-F5 | Cables, 52-F6 | 6.5 |   |
| Bus compartments open to one another S1 to S4. Bare-fiber loop 14.5 m. No field-bolted main-bus joints. The RL-4 bus is 2000 A but the package uses the same parts as RL-10. |   |   |   |   |   |   |   |   |

## Supplier\_data\_G4.pdf

[Open the file](inputs/Supplier_data_G4.pdf) · PDF, 22 KB

```
--- page 1 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 1
Supplier data for RBX-15 Generation 4
Collected by Alexis Huang, Purchasing, July and August 2026. Text and figures are taken from each supplier's
current data sheet. Part numbers match the pricing sheet.
Sheet
Supplier and product
1
Norvane Protection: ABR arc relays, PS-10 sensor
2
White Rock Lightguide: LP light-collecting loops
3
Corrigan Thermal Optics: FL thermometers, FP probes
4
Brightline Sensing: FI interrogators, GS-1 grating sensors
5
Halden Distributed Sensing: RD-2
6
Pinnacle Wave Devices: SW wireless tags
7
White Rock Lightguide: LumaCoil PD
8
Ostrander Diagnostics: PD-B, PD-T, PD-H
9
Meridian Compact Vision: CV cell cameras
10
Keystone Infrared: IW windows
11
Arclight Metering: OC-3
12
Fenwick Datalink: LK links

--- page 2 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 2
1. Norvane Protection: ABR-1, ABR-2, ABR-X10, PS-10
Arc relays for metal-enclosed switchgear. Doc. NP-3308-E, issue 7.
Item
Value
Light detection, sensor to trip decision
1.5 ms, with or without current condition
Trip output, ABR-1
Electromechanical relay, operate 6 ms
Trip output, ABR-2
Solid state, operate 0.5 ms
Trip outputs
8 on the base unit, plus 4 on each ABR-X10
Loop inputs
4 on the base unit
Point sensor inputs
10 on each ABR-X10. Up to 8 modules per base unit
Zones
Each light input can be put in any of 24 zones. Each zone has its own trip outputs
and its own current condition
Current inputs
Three sets of three-phase CTs, 5 A nominal, burden 0.1 VA
Current condition
Per zone: light AND phase current from a chosen CT set, or light only. Factory
setting: light AND current, set 1. Pickup 0.5 to 10 x nominal
Link outputs
Any trip output can drive an LK transmitter. Link transit time, transmitter input to
receiver output, is under 2 ms; use 2 ms
Supervision
Light present at an input for more than 2 s without current marks that input as
faulted. The input is blocked until the light goes away, and an alarm is raised
Temperature, base and modules
-25 to +60 °C
PS-10 point sensor
Item
Value
View
Hemisphere, 3 m range in an open compartment. One sensor for each closed
compartment
Detector
Silicon photodiode in the relay module, reached through a plastic-fiber lead
Pickup
10,000 lx, white light. Fixed
Sensor head and lead temperature
-40 to +85 °C
Pickup by wavelength, as irradiance at the sensor. Above this value the input sees light.
Wavelength (nm)
450
550
650
750
850
940
Pickup (W/m²)
54
32
25.5
22
20
20.5

--- page 3 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 3
2. White Rock Lightguide: LP-P and LP-S loops
Bare fiber that collects light along its whole length. Both ends return to the arc relay, which checks the loop once a
minute. Doc. WRL-114.
Item
LP-P
LP-S
Core
PMMA, 1.0 mm
Silica, 0.6 mm
Cladding and cover
Fluoropolymer, clear, no jacket
Hard polymer, clear fluoropolymer buffer
Longest loop
60 m
60 m
Pickup in ABR relay, 10 cm lit length
10,000 lx equivalent
10,000 lx equivalent
Continuous use temperature
-40 to +70 °C
-40 to +125 °C
Smallest bend radius
25 mm
60 mm
Materials
All dielectric
All dielectric
A loop reports light anywhere on it. It does not report where.

--- page 4 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 4
3. Corrigan Thermal Optics: FL-6, FL-12, FL-18, FP-D, FP-A
A light pulse excites a phosphor at the probe tip. The decay time of the glow gives the temperature, so light level,
bends and connector loss do not shift the reading. Doc. CTO-FL-22.
Item
Value
Range
-40 to +200 °C
Accuracy
±1 °C over range, no field calibration
Reading interval
1 s per channel. Standard scan reads channels in turn. Fast scan reads three at a
time (menu setting, all models, accuracy unchanged)
One probe per channel
Yes
Unit temperature
-20 to +65 °C
Output
Modbus, and one alarm contact per unit
Unit life
LED source rated 25 years at 1 s interval
Probes
Item
FP-D
FP-A
Lead
Silica fiber, PTFE jacket, 3 mm
Silica fiber, PTFE inner jacket, interlocked
stainless armor, 5 mm
Length
6 m
6 m
Tip
Ceramic ring lug, M10 or M12
Ceramic ring lug, M10 or M12
Crush resistance
150 N/cm
1,200 N/cm
Use
Transformers, generators, switchgear,
laboratories
Motors, ovens, process plant, places where leads
are walked on or pulled

--- page 5 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 5
4. Brightline Sensing: FI-4, FI-8, FI-16, GS-1
Fiber Bragg grating temperature measurement. Many sensors on one fiber, each with its own wavelength. Doc.
BS-FI-09.
Item
Value
Channels
4, 8 or 16 by model
Wavelength band
1528 to 1568 nm on every channel
Capacity
Up to 40 sensors on a channel
Wavelength repeatability
±3 pm
Scan rate
2 Hz, all channels
Smallest separation of neighboring peaks
0.3 nm
Unit temperature
0 to +55 °C
GS-1 sensor
Item
Value
Body
Ceramic, strain-isolated, all dielectric
Range
-40 to +200 °C
Sensitivity
10.2 pm/°C, taken as constant over range
Wavelength as made, against order
±0.3 nm
Accuracy in system
±1.5 °C
Array
Sensors in series on one PTFE-jacketed fiber, spacing to order
A break in an array fiber loses the sensors beyond the break. Interrogator stores as-made wavelengths at
commissioning.

--- page 6 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 6
5. Halden Distributed Sensing: RD-2
Raman distributed temperature sensing along a multimode fiber. Doc. HDS-RD2.
Item
Value
Sensing length
Up to 2 km per channel
Spatial resolution
1.0 m
Sampling
Every 0.5 m
Accuracy
±1 °C at 60 s averaging
Measurement time
10 s to 10 min
Fiber temperature
-40 to +150 °C with supplied fiber

--- page 7 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 7
6. Pinnacle Wave Devices: SW-R, SW-T
Passive surface-acoustic-wave tags read by radio. No battery. Doc. PWD-18.
Item
Value
Frequency
433 MHz
Tags per reader
24
Range
-25 to +150 °C
Accuracy
±4 °C, after pairing at site
Interval
5 s
Antenna
Two per compartment, included with reader
Tag size
32 x 28 x 11 mm, metal base

--- page 8 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 8
7. White Rock Lightguide: LumaCoil PD
Fluorescent plastic fiber that absorbs ultraviolet light from corona and partial discharge through its side and guides
re-emitted visible light to a receiver. Doc. WRL-131.
Item
Value
Sensitive band
300 to 420 nm
Sensitivity
20 pC, needle-to-plane gap in air, 300 mm from fiber
Range to fiber
Up to 1.5 m
Section set
12 m of fiber, ties, feed-through, lead to receiver
Receiver
16 fibers. Alarm and trend by fiber
Electromagnetic noise
Not affected
Temperature
-40 to +75 °C
Materials
All dielectric
Installed base: 60 air-insulated generator bus and cable-vault systems since 2019.

--- page 9 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 9
8. Ostrander Diagnostics: PD-B, PD-T, PD-H
On-line partial discharge monitoring by electrical pickup. Doc. OD-60.
Item
Value
PD-B inputs
32
PD-T
Capacitive pickup on the inside of the enclosure wall, 3 to 100 MHz. One per
section. Transient earth voltage method
PD-H
Split-core high-frequency current transformer, 0.1 to 30 MHz, on the cable screen
earth. One per cable compartment
Sensitivity in switchgear
50 pC typical, 100 pC guaranteed, with the standard noise gate
Noise handling
Phase-resolved patterns, gating input, comparison of arrival times between sections
Location
To the section
Outputs
Modbus on fiber, alarm contacts
Temperature
-25 to +70 °C (sensors), +60 °C (unit)

--- page 10 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 10
9. Meridian Compact Vision: CV-W, CV-IR, CV-H
Cameras for closed electrical cells. 1920 x 1080, 30 frames/s, fiber output to hub. The illuminator comes on with the
racking motor and stays on for the whole operation, normally 60 to 90 s. Doc. MCV-40.
Item
CV-W
CV-IR
Illuminator
White LED, 4000 K
850 nm LED
Output on axis
400 cd
3.2 W/sr
Beam, full angle
60°
60°
Illuminator drive
Continuous, fixed level
Continuous, fixed level
Picture
Color. Some glare from plated parts
Monochrome. Low glare, better contrast on
plated parts
Housing
Insulating, IP54
Insulating, IP54
Air temperature
-30 to +70 °C
-30 to +70 °C
Hub CV-H: 16 cameras, screen output over fiber to 300 m, any four views together.

--- page 11 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 11
10. Keystone Infrared: IW-C, IW-P
Permanently fitted windows for infrared and visual inspection. 75 mm clear opening, 89 mm round cut-out in cover.
Hinged steel dust cap. Doc. KI-21.
Item
IW-C
IW-P
Optic
Calcium fluoride, coated
Polymer film with metal mesh
Mean transmission, 3 to 5 µm
0.90
0.45
Mean transmission, 8 to 14 µm
0.48
0.42
Visible
Clear
Cloudy
Enclosure rating
NEMA 4X
NEMA 4X
Dielectric withstand at cover
Tested at 15 kV class
Tested at 15 kV class
Field of view at 600 mm, 50° camera
0.9 m
0.9 m

--- page 12 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 12
11. Arclight Metering: OC-3
Fiber-optic current sensor. Light in a fiber coil around the conductor is rotated by the magnetic field (Faraday effect).
Doc. AM-OC3.
Item
Value
Accuracy
0.2 class metering; 5P protection
Range
1 A to 63 kA, no saturation
Output
Digital sampled values, IEC 61869-9, on fiber. No 1 A or 5 A output
Electronics
One 2U chassis per three-phase set
Weight of coil
0.4 kg per phase
Typical use
Transmission substations, 72.5 kV and above; DC smelters

--- page 13 of 13 ---
RBX-15 G4 supplier data   compiled 13 August 2026
Page 13
12. Fenwick Datalink: LK-P, LK-H, LK-G
Fiber links for trip and data. Each link is a transmitter and a receiver at each end. Doc. FD-LK.
Item
LK-P
LK-H
LK-G
Wavelength
650 nm
650 nm
820 nm
Fiber
PMMA 1 mm
Hard-clad silica 200/230
Multimode 62.5/125
Connector
Snap-in
V-pin
ST
Launch power, minimum
-13.5 dBm
-19.0 dBm
-16.0 dBm
Receiver sensitivity
-24.0 dBm
-30.0 dBm
-24.0 dBm
Allowance for ageing and temperature
3.0 dB
3.0 dB
3.0 dB
Fiber loss
0.20 dB/m
10 dB/km
3.2 dB/km
Loss for each connector
included
1.0 dB
0.5 dB
Fiber temperature
-40 to +85 °C
-40 to +125 °C
-40 to +85 °C
```
