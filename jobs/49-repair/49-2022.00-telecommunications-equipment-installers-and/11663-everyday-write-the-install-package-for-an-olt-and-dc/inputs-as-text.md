# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BB-OPS-014\_Installation\_Standard\_Rev6.docx

[Open the file](inputs/BB-OPS-014_Installation_Standard_Rev6.docx) · Word document, 40 KB

| **Document** | **Revision** | **Effective**  | **Owner**                  |
|--------------|--------------|----------------|----------------------------|
| BB-OPS-014   | 6            | March 16, 2026 | Brittany Weber, Operations |

#### 1 Use

This standard covers equipment installed in our headends and main telecom rooms at apartment communities. It is used with the permit, the approved drawing and the manufacturers' manuals. Where they differ, use the strictest requirement and say which document it comes from.

#### 2 DC power

- Design load: the chassis fully equipped with the highest-draw line cards, at the manufacturer's maximum watts. Use this load for feeds, rectifiers and batteries.

- Feed current: design load divided by the equipment's lowest operating voltage. Feed breaker: the next standard size at or above 125 % of the feed current.

- Feed voltage drop: no more than 0.5 V for the loop (out and back) at the feed current. Battery cable: no more than 0.25 V.

- Voltage drop formula for copper: Vd = 11.1 x amps x loop length in feet / circular mils.

- A and B feeds run from separate breakers. Each feed has its own -48V and return conductor.

| **AWG**            | **10** | **8**  | **6**  | **4**  | **2**  |
|--------------------|--------|--------|--------|--------|--------|
| Circular mils      | 10,380 | 16,510 | 26,240 | 41,740 | 66,360 |
| Amps, 75 °C copper | 35     | 50     | 65     | 85     | 115    |

#### 3 Batteries and rectifiers

- Reserve time: 8 hours at the design load, to 1.75 V per cell, with an aging factor of 1.25 on the load.

- Use one string where one string will carry the reserve. Use the smallest battery that meets the requirement.

- Recharge: 24 hours, with the plant carrying the design load at float voltage.

- Rectifiers: N+1. Run the shelf on 240 V or 208 V.

- Set the charge current limit to the battery maker's recommended value, not the maximum.

#### 4 Cable, lugs and grounding

| **Conductor**                             | **Color** |
|-------------------------------------------|-----------|
| -48V, feeds and battery                   | Blue      |
| Return, feeds and battery                 | Black     |
| Ground, including DC return to ground bar | Green     |

- Ground connections are two-hole lugs at both ends. One lug per position. No stacking.

- Crimp with the die for the lug. Inspect every crimp. Clear heat shrink over the barrel.

- Ground bar (PBB) and rack ground bar connections: 60 in-lb.

- Label both ends of every cable with the far-end location: rack, RU, and terminal or port.

- Wire all DC plant alarms to the OLT alarm inputs.

#### 5 Fiber and OLT ports

- Where a building has two feeders, land them on different line cards.

- Fill ports from 1 upward and balance the feeders across the line cards.

- Uplinks: one from each control card, 10G SR over OM4 inside a room.

- Keep the calculated loss of every PON inside the optic's range. Allow 0.5 dB for the OLT jumper. If an attenuator is needed, use the lowest value that gives at least 1 dB of margin to the limit.

- Clean and scope every connector before mating.

#### 6 Live sites

- Any connection to a live router or switch is made in the maintenance window, 12:00 a.m. to 5:00 a.m., with the network desk on the phone.

- The network desk does all configuration. The crew does not log in to the OLT or router.

- No crew member works more than 12 hours in a day. Give 10 hours off before a shift.

- Every stage that can affect service has a back-out.

- 24-hour network desk: 214-555-0170. This is also the number for door signs.

#### 7 Method of procedure (MOP)

Every headend or MDF job has a MOP. The crew works from it, initials each step and leaves the signed copy in the job folder. It has these parts:

1.  Job summary: scope, site, dates, people and phone numbers, permit number, reference documents with revision.

2.  Requirements: each requirement that governs the work, its value, and the document and section it comes from.

3.  Sizing: design load, feeds, voltage drop, battery, rectifiers, AC circuit, room heat and ventilation, with the arithmetic shown.

4.  Layouts and maps: rack positions, power connections, ground connections, PON ports, uplinks, alarm wiring, controller settings.

5.  Before the job: notices, deliveries, access, safety.

6.  Procedure: numbered steps in working order, by day and time, with who does each one. Give torque values in the step. Show each inspection and other hold point where work stops.

7.  Tests: what is measured and the reading that passes.

8.  Back-out.

9.  Record sheets: torque, battery blocks, controller settings, test results, sign-off.

#### 8 Pull sheet

The warehouse pulls from one Excel sheet per job. Columns: line, part number, description, UOM, quantity to pull, on hand, short, where used. Group by type of material. Leave out truck stock and anything supplied by another contractor. Mark shorts and say where they will come from.

- Cable: total the cut lengths for each size and color, add 10 %, and round up to the next 5 ft.

- Lugs: two spares of each type used.

- Optics and fiber jumpers: one spare of each type used. No spares for attenuators, breakers or rectifiers.

#### Revision history

| **Rev** | **Date**   | **Change**                                                        |
|---------|------------|-------------------------------------------------------------------|
| 6       | 03/16/2026 | Aging factor added to battery sizing. Pull sheet columns changed. |
| 5       | 08/04/2025 | PON port rules added.                                             |
| 4       | 01/20/2025 | Maintenance window moved to 12:00 a.m.                            |

## Corwell\_CS48-3\_Installation\_Manual.pdf

[Open the file](inputs/Corwell_CS48-3_Installation_Manual.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Corwell CS48-3 Installation and Operation Manual
CW-1148-IM Issue 4    Page 1
CORWELL POWER SYSTEMS
CS48-3 Compact DC Power System
Installation and Operation Manual
Manual no.
Issue
Date
CW-1148-IM
4
November 2025
1 Description
The CS48-3 is a 2 RU, -48 VDC, positive-ground power system for small telecom sites. One shelf holds up to three
hot-swap R1200 rectifiers, a C2 controller, a low-voltage disconnect (LVD) contactor, two battery breaker positions
and eight load breaker positions split into bus A and bus B.
RECT 1
RECT 2
RECT 3
C2 CTRL
BATTERY
B1
B2
LOAD BUS A
A1
A2
A3
A4
LOAD BUS B
B1
B2
B3
B4
Figure 1. CS48-3 front view. Output terminals and the return bar are at the rear.
Table 1. System data
Parameter
Value
Size
2 RU high, 15.5 in. deep; reversible ears for 19 in. or 23 in. racks
Weight
26 lb shelf, 4.4 lb each rectifier
Output
42 to 58 VDC, adjustable; bus rated 100 A
Efficiency
94 % at 40 to 100 % load
Operating temperature
-4 to 122 °F at full output
Clearance
1 RU open above; 36 in. front; 24 in. rear. At least 2 RU between the top of a battery tray and the
bottom of the shelf
2 AC input
Table 2. Rectifier ratings
Rectifier input
Output per R1200
Output current at 54 V
Input current per R1200
208 to 240 VAC nominal, 50/60 Hz
1200 W
22.2 A
6.1 A at 208 V; 5.3 A at 240 V
120 VAC nominal, 50/60 Hz
600 W
11.1 A
5.4 A at 120 V
The shelf has one AC inlet for all three rectifiers and is supplied with an 8 ft, 10 AWG cord with a NEMA L6-30P
plug. Provide one dedicated two-pole 30 A branch circuit, 208 or 240 VAC, with an L6-30R receptacle within 6 ft of
the shelf. Branch wiring must be 10 AWG copper or larger, with an equipment grounding conductor. Do not use a
GFCI or AFCI breaker. For 120 VAC operation, order cord kit CK-120.
WARNING
AC branch wiring must be installed by a licensed electrician. Lock the branch breaker off until section 6 is
reached.

--- page 2 of 4 ---
Corwell CS48-3 Installation and Operation Manual
CW-1148-IM Issue 4    Page 2
3 Selecting rectifiers and breakers
Number of rectifiers. At the float voltage, add the load current and the battery recharge current. Divide by the
output current of one rectifier and round up to get N. Add one rectifier for redundancy (N+1).
Load current (A) = maximum load (W) / float voltage (V)
Recharge current (A) = 1.15 x battery capacity (Ah) / recharge time (h)
Fit a blank, part RB-1, in every empty rectifier slot.
Table 3. Bullet breakers
Part
Rating
Position
Conductor size accepted
BB-10
10 A
Load
14 to 6 AWG
BB-15
15 A
Load
14 to 6 AWG
BB-20
20 A
Load
12 to 6 AWG
BB-25
25 A
Load
10 to 6 AWG
BB-30
30 A
Load
10 to 6 AWG
BB-60
60 A
Battery
4 to 2 AWG
BB-100
100 A
Battery
2 AWG only
Use one battery breaker for each battery string. Choose the battery breaker at no less than 125 % of the larger of
the discharge current at the LVD setting and the recharge current limit. BB-60 is suitable for systems up to 2000
W.
For equipment with A and B inputs, take feed A from bus A and feed B from bus B.
4 Mechanical installation and grounding
1.
Fit the ears for the rack width. Mount the empty shelf with four 12-24 screws, 35 in-lb. Fit rectifiers later.
2.
Bond the shelf frame ground to the rack ground bar with 6 AWG copper, two-hole lug.
3.
Bond the return bar to the site ground bar with one conductor, 6 AWG copper minimum, two-hole lugs. This is
the only point where return is grounded. Local code may require a larger conductor.
4.
Plug the battery temperature probe (supplied, 10 ft) into TB1 and route it to the battery.
Table 4. Terminations
Connection
Hardware
Lug
Torque
Load output, bus A and B (-48V)
1/4-20 studs, 5/8 in. centers
Two-hole, 1/4 in. stud, 5/8 in. spacing
50 in-lb
Return bar (RTN), all positions
1/4-20 bolts, 5/8 in. centers
Two-hole, 1/4 in. stud, 5/8 in. spacing
50 in-lb
Battery input, B1 and B2
1/4-20 studs, 5/8 in. centers
Two-hole, 1/4 in. stud, 5/8 in. spacing
50 in-lb
Frame ground
1/4-20 studs, 5/8 in. centers
Two-hole, 1/4 in. stud, 5/8 in. spacing
50 in-lb
Alarm terminal block TB2
Screw clamp, 26 to 16 AWG
None
4 in-lb

--- page 3 of 4 ---
Corwell CS48-3 Installation and Operation Manual
CW-1148-IM Issue 4    Page 3
5 Alarm outputs
The controller has four form C relays, rated 1 A at 60 VDC. The relays are fail-safe: each relay is energized in the
normal state and releases on alarm or loss of controller power. The contact names below are for the released
state: NC is closed, and NO is open, when the relay is released.
Table 5. Alarm relays
Relay
Alarm (factory assignment)
NO
C
NC
K1
AC input failure
TB2-1
TB2-2
TB2-3
K2
Rectifier failure or missing
TB2-4
TB2-5
TB2-6
K3
Battery on discharge or low voltage
TB2-7
TB2-8
TB2-9
K4
Load or battery breaker open, or LVD open
TB2-10
TB2-11
TB2-12
6 Start-up
WARNING
A battery can deliver several thousand amperes into a short circuit. Remove jewelry. Use insulated tools.
Keep one inter-block link out of each string until step 5.
1.
Check all load breakers and the battery breaker are off. Check every termination against Table 4 and record
the torque.
2.
Unlock and close the AC branch breaker. Measure the AC at the cord connector before plugging in: 208 to
240 VAC, plus or minus 10 %.
3.
Insert the first rectifier. The controller starts in about 20 seconds. Enter the settings (Table 6) with no battery
and no load connected. Record the settings.
4.
Insert the remaining rectifiers. Check that the controller counts them all. Check output voltage at the return bar
and bus A with a calibrated meter. It must agree with the display within 0.2 V.
5.
Fit the last inter-block link. Check polarity and string voltage at the B1 terminals before closing the breaker.
6.
Close battery breaker B1. Start the battery initial charge if the battery maker calls for one (BOOST mode).
Leave the load breakers off during boost.
7.
When the boost timer ends and the system returns to float, close the load breakers one at a time.
8.
Test AC failure: open the AC branch breaker. The load must stay up on the battery, and relays K1 and K3
must release. Restore AC.
9.
Pull one rectifier. K2 must release, and the load must be unaffected. Refit it.
10. Trip one spare or load breaker by hand. K4 must release.

--- page 4 of 4 ---
Corwell CS48-3 Installation and Operation Manual
CW-1148-IM Issue 4    Page 4
Table 6. Controller settings
Menu
Setting
Factory
Range / step
How to set
1.1
Float voltage, at 77 °F
54.5 V
48.0 to 57.0 / 0.1 V
Cells x battery maker's float volts per cell
1.2
Temperature compensation
0 mV/°C
0 to -120 / 1 mV
Cells x battery maker's value
1.3
Boost voltage
56.0 V
50.0 to 58.0 / 0.1 V
Cells x maker's initial charge volts per cell
1.4
Boost time
8 h
0 to 48 / 1 h
Battery maker's value
1.5
Battery charge current limit
10.0 A
5.0 to 60.0 / 0.5 A
Battery maker's recommended value
2.1
LVD open
43.2 V
40.0 to 48.0 / 0.1 V
Cells x end voltage used to size the battery
2.2
LVD close
51.0 V
48.0 to 54.0 / 0.1 V
Leave at factory value
3.1
High voltage alarm
57.5 V
50.0 to 59.0 / 0.1 V
Leave at factory value
3.2
Battery on discharge alarm
50.0 V
44.0 to 52.0 / 0.1 V
Leave at factory value
4.1
Battery capacity
100 Ah
10 to 400 / 1 Ah
Installed capacity
4.2
Number of strings
1
1 to 2
Installed strings
7 Ordering information
Part
Description
CS48-3
Shelf with C2 controller, LVD, AC cord L6-30P, temperature probe, breaker blanks, rack screws
R1200
Rectifier, 1200 W
RB-1
Rectifier slot blank
BB-xx
Bullet breaker, see Table 3
CK-120
AC cord kit, 120 V
HW-240
Hardwire AC input kit
```

## Ironmark\_FT12\_Battery\_Manual.pdf

[Open the file](inputs/Ironmark_FT12_Battery_Manual.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Ironmark FT12 Series
IM-FT12-07    Page 1
IRONMARK ENERGY
FT12 Series
Front-terminal VRLA batteries: selection, installation and charging
Publication IM-FT12-07, July 2025
1 General data
FT12 blocks are 12 V, six-cell, absorbed glass mat, valve-regulated lead-acid batteries for telecom standby
service. A 48 V string is four blocks in series, 24 cells. The blocks are non-spillable and are UL 1973 recognized.
Table 1. Models
Model
Capacity, 8 h to 1.75
V/cell
Length
Width
Height
Weight per block
Terminal
FT12-75
75 Ah
22.1 in.
3.90 in.
9.8 in.
57 lb
M6 female
FT12-105
105 Ah
22.1 in.
4.33 in.
9.8 in.
79 lb
M6 female
FT12-155
155 Ah
22.1 in.
4.92 in.
11.1 in.
117 lb
M6 female
FT12-190
190 Ah
22.1 in.
4.92 in.
12.6 in.
134 lb
M6 female
2 Selection
Divide the load in watts, with any aging factor applied, by the number of cells in series. Choose a model whose
constant-power rating at the required reserve time and end voltage is at least that value. For parallel strings, add
the ratings of the strings. No more than four strings in parallel.
Table 2. Constant power discharge, watts per cell, to 1.75 V/cell at 77 °F
Model
1 h
2 h
3 h
4 h
5 h
6 h
8 h
10 h
20 h
FT12-75
90.0
54.1
39.6
31.4
26.2
22.6
17.9
14.8
7.9
FT12-105
125.0
75.2
55.2
43.8
36.5
31.5
25.0
20.6
11.0
FT12-155
183.0
110.5
81.3
64.6
53.9
46.5
36.9
30.4
16.3
FT12-190
224.0
135.4
99.6
79.2
66.1
57.0
45.2
37.3
20.0
Table 3. Constant power discharge, watts per cell, to 1.80 V/cell at 77 °F
Model
1 h
2 h
3 h
4 h
5 h
6 h
8 h
10 h
20 h
FT12-75
81.0
49.8
36.8
29.5
24.8
21.5
17.1
14.2
7.7
FT12-105
112.5
69.2
51.3
41.2
34.5
29.9
23.9
19.8
10.7
FT12-155
164.7
101.7
75.6
60.7
50.9
44.2
35.2
29.2
15.8
FT12-190
201.6
124.6
92.6
74.4
62.5
54.1
43.2
35.8
19.4
Ratings are for new, fully charged batteries. For battery temperatures between 68 and 86 °F no correction is
needed. Below 68 °F multiply the rating by 0.90 at 59 °F and 0.80 at 41 °F.

--- page 2 of 3 ---
Ironmark FT12 Series
IM-FT12-07    Page 2
3 Trays and rack
Table 4. Tray kits
Tray kit
Rack width
Blocks accepted, 4 across
Tray height to
allow
Rated load
Tray weight
TK-19
19 in. (17.72 in. opening)
FT12-75 only
7 RU
300 lb
27 lb
TK-23
23 in. (21.25 in. opening)
FT12-75, -105, -155
8 RU
600 lb
38 lb
TK-23H
23 in. (21.25 in. opening)
FT12-190
9 RU
600 lb
41 lb
Each kit holds one string and includes the tray, the three inter-block links, M6 terminal bolts, terminal covers, the
retaining bar and the rack hardware. The tray has a two-hole ground point, 1/4 in. on 5/8 in. centers. Cables from
the string to the power plant and their lugs are not included. Trays are 23 in. deep.
•
Keep 0.4 in. (10 mm) between blocks for cooling. The tray dividers set this spacing.
•
Mount the tray at the bottom of the rack, before anything above it. The rack must be anchored before blocks
are loaded.
•
Blocks over 50 lb must be moved by two people or with a lift. Never lift by the terminals.
•
Do not install batteries in a sealed room or cabinet. Normal float gives off little gas, but fresh air is needed at all
times while the battery is on charge. Local code sets the rate.
4 Receiving and installing
1.
Inspect each block for damage. Measure the open-circuit voltage. Accept blocks at 12.60 V or more. The
spread between blocks of one string must be no more than 0.10 V.
2.
Blocks stored more than six months from the date code need a refresh charge before installation.
3.
Place the blocks in the tray, terminals to the front. Clean the terminals with a dry non-metallic pad.
4.
Fit two of the three inter-block links. Leave the middle link out until the plant is ready to connect.
5.
Connect the string positive to return and the string negative to the battery breaker. Use single-hole lugs for a
1/4 in. (M6) bolt. Torque every terminal to 80 in-lb (9 N·m).
6.
Fix the temperature probe to the side of the second block with the foil pad.
7.
Fit the middle link when the power plant start-up procedure calls for it. The string should read 50.4 V or more.
8.
Fit all terminal covers. Record voltage, date code and position of each block.
5 Charging
Table 5. Charging
Parameter
Value
Float voltage at 77 °F
2.25 V/cell
Temperature compensation
-3 mV per cell per °C
Initial charge, required at installation
2.35 V/cell for 24 hours, load disconnected
Charge current, recommended
10 % of the 8 h capacity (0.10 C)
Charge current, maximum
20 % of the 8 h capacity (0.20 C)
Lowest end voltage for discharge of 5 h or more
1.75 V/cell
After the initial charge return to float. After at least one hour on float, each block should read 13.3 to 13.7 V.
Ironmark will not honor warranty claims without the record of the initial charge.

--- page 3 of 3 ---
Ironmark FT12 Series
IM-FT12-07    Page 3
6 Care and disposal
Read block voltages and terminal torque at six months and then yearly. Lead-acid batteries must be recycled.
Return used blocks to the supplier.
```

## Norvane\_OX-308\_Hardware\_Installation\_Guide.pdf

[Open the file](inputs/Norvane_OX-308_Hardware_Installation_Guide.pdf) · PDF, 16 KB

```
--- page 1 of 5 ---
Norvane OX-308 Hardware Installation Guide
NV-HIG-308 Rev F    Page 1
OX-308 Optical Line Terminal
Hardware Installation Guide
Slot 1  CSM-2
X1  X2    CRAFT    ALM
Slot 2  CSM-2
X1  X2    CRAFT
Slot 3
Slot 4
Slot 5
Slot 6
FAN
PM-A
-48V   RTN
PM-B
-48V   RTN
Figure 1. OX-308 front view. All cabling, power and ground connections are at the front.
Document
Revision
Date
Applies to
NV-HIG-308
F
March 2026
OX-308 chassis, hardware rev 2.x, CSM-2 control cards, XP-8 and
GE-24 line cards
Norvane Networks, Inc. Information in this guide is subject to change. Read Chapter 1 before unpacking the
chassis.

--- page 2 of 5 ---
Norvane OX-308 Hardware Installation Guide
NV-HIG-308 Rev F    Page 2
1 Safety and site requirements
WARNING
The chassis is fed from two independent DC sources. Open and lock both feed breakers before working on
either power module. Opening one feed does not remove power from the chassis.
WARNING
Class 1 laser product with optics fitted. Invisible laser radiation may be present at PON ports and at the far
end of any connected fiber. Keep dust caps on unused ports and never look into a connector.
•
Install only in a restricted access location: locked room or locked cabinet, trained personnel only.
•
Wear an ESD wrist strap connected to the chassis ESD jack whenever a card, fan tray or power module is
handled.
•
Complete the chassis ground connection before any other connection. Remove it last.
•
Use copper conductors only.
Table 1. Site requirements
Requirement
Value
Rack
19 in. EIA two-post or four-post; 23 in. with bracket kit NV-BK23 (ordered separately)
Height
3 RU (5.25 in.)
Depth
11.8 in. without cabling; allow 4 in. in front of the faceplate for fiber
Weight
16 lb empty; 31 lb fully equipped
Air flow
Front-left intake to rear exhaust. Leave 1 RU open above and 1 RU open below the chassis
Clearance
30 in. front, 12 in. rear
Operating temperature
23 to 131 °F (-5 to 55 °C)
Humidity
5 to 90 %, non-condensing
1.1 What is in the box
Table 2. Packing list, OX-308
Qty
Item
Notes
1
OX-308 chassis with backplane
Fan tray FT-3 fitted
2
Power modules PM-48
Fitted in PM-A and PM-B
4
Line-card blanks
Fitted in slots 3 to 6. Leave fitted in any slot not used
1
19 in. mounting bracket set and 8 bracket screws
Flush or 5 in. center mount
8
Rack screws, 12-24
4 used, 4 spare
1
Terminal cover set
PM-A and PM-B
1
ESD wrist strap, disposable
Control cards, line cards, optics, power cable, lugs and ground conductor are not included.

--- page 3 of 5 ---
Norvane OX-308 Hardware Installation Guide
NV-HIG-308 Rev F    Page 3
2 Power requirements
The OX-308 runs on nominal -48 VDC. The two power modules share the load in normal operation, and either
module can carry the whole chassis. Each feed must therefore be sized for the whole chassis load.
Table 3. DC input
Parameter
Value
Nominal input
-48 VDC, positive return
Operating input range at the power module terminals
-40.0 to -60.0 VDC
Under-voltage shutdown / restart
-39.0 VDC / -43.0 VDC
Maximum branch protective device, each feed
30 A
Inrush current
Less than 25 A for 5 ms at -54 VDC
Table 4. Power draw by assembly, at the input terminals
Assembly
Typical W
Maximum W
Max. per chassis
Chassis, with fan tray FT-3 and both PM-48 (conversion loss
included)
38
64
1
CSM-2 control and switch card, uplink optics included
44
58
2
XP-8 8-port XGS-PON line card, all optics included
71
96
4
GE-24 24-port Ethernet line card
52
67
4
Feed sizing. Add the maximum draw of the assemblies. Divide by the lowest operating input voltage (40 V) to get
the maximum input current. The protective device for each feed must be rated at no less than 125 % of that current
and no more than the limit in Table 3. Norvane recommends sizing for a chassis with all four line slots filled with
the highest-draw card, so that line cards can be added later without touching the feeds.
Heat. Treat all input power as heat: BTU/h = W x 3.412.
Table 5. Power and ground terminations
Connection
Terminal
Conductor
Lug
Torque
-48V and RTN, PM-A and
PM-B
#10-32 stud, 0.45 in. between
barriers
14 to 8 AWG
stranded
Single-hole ring, #10 stud, listed,
crimped
18 in-lb
Chassis ground
Two 1/4-20 studs on 5/8 in.
centers, lower left
6 AWG minimum
Two-hole, 1/4 in. stud, 5/8 in.
spacing, listed, crimped
45 in-lb
CAUTION
The power terminals do not accept conductors larger than 8 AWG or two-hole lugs. Do not trim a lug to fit.
If voltage drop calls for a larger conductor, splice down to 8 AWG within 3 ft of the chassis with a listed
H-tap.
3 Installing the chassis
1.
Check that the rack is anchored, grounded and able to carry the added weight.
2.
Attach the mounting brackets in the flush or center position. On a two-post rack use the center position.
Torque the bracket screws to 18 in-lb.
3.
Lift the chassis into place with two people, or remove the cards and lift it empty with one. Fit four rack screws
and torque to 35 in-lb.
4.
Scrape or use paint-piercing washers where the bracket meets a painted rack.
5.
Connect the chassis ground conductor. Coat bare metal with antioxidant. Torque per Table 5. Resistance
from the chassis ESD jack to the rack ground bar must be less than 0.1 ohm.

--- page 4 of 5 ---
Norvane OX-308 Hardware Installation Guide
NV-HIG-308 Rev F    Page 4
6.
Fit the CSM-2 cards in slots 1 and 2. Fit line cards from slot 3 upward. Tighten captive screws to 6 in-lb.
Leave blanks in unused slots. The chassis overheats if a slot is left open.
4 Connecting and applying power
1.
Confirm that both feed breakers at the power plant are open and locked or tagged.
2.
Connect RTN, then -48V, at PM-A. Torque per Table 5. Repeat at PM-B. Feed A and feed B must come from
separate breakers.
3.
With the PM-48 modules unseated (pull each module out 1 in.), close feed A. Measure at the PM-A terminals:
the -48V terminal must read between -40.0 and -60.0 VDC with respect to RTN. If the reading is positive,
open the breaker and correct the polarity.
4.
Open feed A. Repeat for feed B.
5.
Seat both power modules. Close feed A, then feed B. Both PM LEDs turn solid green within 5 seconds.
6.
Wait for start-up, about 6 minutes. Compare the LEDs with Table 6.
7.
Open feed A for one minute. The chassis must keep running on feed B. Close feed A and repeat for feed B.
8.
Fit the terminal covers.
Table 6. LED states after start-up
LED
Normal
Other states
PM-A, PM-B
Solid green
Red: input out of range. Off: no input
FAN
Solid green
Amber: one fan failed. Red: two or more failed
CSM STATUS
Solid green, active card; blinking green, standby
card
Amber: booting. Red: fault
XP-8 STATUS
Solid green
Amber: booting or not provisioned. Red: fault
PON 1-8
Off until an ONU ranges, then solid green
Amber: loss of signal on a port that had ONUs
X1, X2
Solid green: link. Blinking: traffic
Off: no link
5 Optical connections
5.1 PON ports (XP-8)
Table 7. PON optics
Parameter
XFP-PON-N1 (class N1)
XFP-PON-N2 (class N2)
Connector at the module
SC/UPC, single-mode
SC/UPC, single-mode
Launch power, 1577 nm
+2.0 to +5.0 dBm
+4.0 to +7.0 dBm
Receive range, 1270 nm
-26.0 to -5.0 dBm
-28.0 to -7.0 dBm
Allowed ODN loss, OLT to ONU
14 to 29 dB
16 to 31 dB
Maximum reach
20 km
20 km
The ODN loss is everything between the OLT port and the ONU: jumpers, connectors, splitters and fiber. Where
the loss is below the minimum, fit a fixed single-mode attenuator at the fiber panel to bring it inside the range.
Operating an ONU at too high a level can damage its receiver.
PON ports are numbered slot/port, for example 3/1 for the first port of the card in slot 3. One optic is required for
each port in use. Outside-plant panels are normally SC/APC. Use a hybrid jumper. Never mate APC to UPC.

--- page 5 of 5 ---
Norvane OX-308 Hardware Installation Guide
NV-HIG-308 Rev F    Page 5
5.2 Uplink ports (CSM-2)
Table 8. Uplink optics
Module
Type
Fiber
Reach
SFP-10G-SR
850 nm multimode, LC duplex
OM3 / OM4
300 m / 400 m
SFP-10G-LR
1310 nm single-mode, LC duplex
OS2
10 km
Ports X1 and X2 on both CSM-2 cards are active at the same time. For card protection, use one uplink from each
CSM-2 rather than two from the same card. Both ends of a link must use the same module type.
5.3 Handling fiber
•
Inspect and clean both end faces every time a connector is mated, including new jumpers.
•
Keep jumper bends at 0.6 in. (15 mm) radius or more.
•
Route fiber to the left of the chassis, clear of the fan tray, so the tray can be pulled.
6 External alarm inputs
The ALM connector on the CSM-2 in slot 1 is an RJ-45 jack with four dry-contact inputs. The inputs supply their
own sense voltage (5 V, 2 mA). Do not connect any external voltage. Factory setting for every input: open =
normal, closed = alarm.
Table 9. ALM connector
Input
Sense pin
Return pin
Factory label
ALM 1
1
2
AC POWER
ALM 2
3
6
RECTIFIER
ALM 3
4
5
BATTERY
ALM 4
7
8
DC DISTRIBUTION
Use 24 or 23 AWG twisted pair, 300 ft maximum. Test each input by operating the source, not by shorting the pins.
7 Removing the chassis and back-out
1.
Remove the uplink jumpers, then the PON jumpers. Cap every port and connector.
2.
Open and lock both feed breakers. Verify 0 V at PM-A and PM-B.
3.
Remove -48V, then RTN, at each module. Insulate the conductor ends.
4.
Remove the chassis ground last.
Table 10. Ordering information
Part
Description
OX-308
Chassis with fan tray, two PM-48, blanks and 19 in. brackets
CSM-2
Control and switch card, 2 x SFP+
XP-8
8-port XGS-PON line card, no optics
GE-24
24-port Ethernet line card
XFP-PON-N1 / -N2
PON optic, SC/UPC
SFP-10G-SR / -LR
Uplink optic
NV-BK23
23 in. bracket kit
FT-3
Fan tray, spare
```

## Permit\_2609141062\_Sable\_Creek.pdf

[Open the file](inputs/Permit_2609141062_Sable_Creek.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Permit 2609141062   7410 Sable Creek Lane, Bldg C
Issued 10/08/2026    Page 1
CITY OF DALLAS
Planning and Development: Building Inspection
Electrical / Communications Equipment Permit
Permit no.
2609141062
Status
ISSUED
Applied
September 14, 2026
Issued
October 8, 2026
Expires
April 6, 2027 (180 days)
Use
R-2 apartment community, clubhouse
building
Job address
7410 Sable Creek Lane, Building C (Clubhouse),
Dallas, TX 75231
Room
C-104 Telecom
Owner
Sable Creek Apartments, c/o Lorraine Whitfield,
property manager
Applicant
Blackland Cable & Broadband, LLC
Electrical contractor
Pecan Branch Electric, Matthew Clark, master
electrician of record
Plans examiner
B. Hunt
Approved drawing
Sheet T-101, rev 1, dated September 28, 2026
Declared value
$38,400
Scope of work approved
Install one floor-mounted 23-inch communications equipment rack (RR-02) with one 48-volt DC power system and
one lead-acid battery string. Install one optical line terminal in existing rack RR-01. Install one 2-pole, 30-ampere,
240-volt branch circuit from panel LP-1 in room C-105. Modify the control of exhaust fan EF-1. No work outside
rooms C-104 and C-105.
Conditions of approval
1.
Approved documents. Keep this permit, sheet T-101 and the manufacturers' installation instructions on site.
Install listed equipment according to those instructions. Where a condition below is stricter, the condition
applies.
2.
Line-voltage work. The branch circuit and the fan control must be installed by the electrical contractor of
record under the Dallas Electrical Code (City Code Chapter 56).
3.
Post-tensioned slab. The clubhouse slab is post-tensioned. Scan the slab at RR-02 before drilling and mark
all tendons within 24 inches of each anchor. Keep every hole at least 3 inches from a tendon. Holes must be
no deeper than 2-1/2 inches. Have the scan report on site for inspection 1.
4.
Anchorage. Anchor RR-02 with four 3/8-inch expansion anchors as shown on T-101.
5.
Firestopping. The wall between C-104 and C-105 is rated 1 hour. Seal the new conduit penetration with a
listed through-penetration system. Post the system number at the penetration. Leave it open to view until
inspection 1 is passed.
6.
Grounding of frames. Bond RR-02, the battery tray and each equipment frame to the room ground bar
system with copper conductors no smaller than 6 AWG.
7.
Grounding of the DC system. Ground the DC return at one point only, by a conductor from the return bar of
the power system to the room ground bar. The conductor must be copper and no smaller than the largest
conductor supplied by the DC system, and in no case smaller than 4 AWG.
8.
Ventilation. Ventilate C-104 mechanically at no less than 1 CFM per square foot of floor area, continuously,
for as long as batteries are in the room. The fan must not be controlled by a thermostat or wall switch.
Ventilation must be running before batteries are brought into the room.
9.
Working space. Keep the clear spaces shown on T-101 in front of and behind the racks. No storage in these
spaces.
10.
Abandoned cable. Remove accessible abandoned communications cable from C-104.

--- page 2 of 2 ---
Permit 2609141062   7410 Sable Creek Lane, Bldg C
Issued 10/08/2026    Page 2
11.
Signs. Post a sign on the outside of the C-104 door reading "BATTERIES: 48 V DC LEAD-ACID.
AUTHORIZED PERSONNEL ONLY", with a 24-hour contact number. Mark the battery breaker "BATTERY
DISCONNECT" with the nominal voltage.
12.
Torque records. Tighten terminations to the manufacturers' values with a calibrated tool. Have a written
torque record on site for inspections 2 and 3.
13.
Energizing. Do not energize the branch circuit or the DC system, and do not complete the battery string, until
inspection 2 is passed.
14.
Hours. Drilling, hammering and other noise-producing construction work at this residential property is limited
to 7:00 a.m. to 7:00 p.m. Monday through Friday and 8:00 a.m. to 7:00 p.m. Saturday (City Code Chapter 30).
Quiet work inside the room may be done at other times.
Required inspections
No.
Inspection
Must be ready
1
Rough electrical, firestop and anchorage
Conduit and conductors in place; penetration sealed and open to view; RR-02
anchored and anchors torqued; scan report on site; EF-1 running continuously
2
DC power and grounding, before
energizing
Power system, battery and all conductors installed and torqued; ground
connections complete; one battery link left out; branch breaker locked off; torque
record on site
3
Final
System operating; signs and labels posted; abandoned cable removed;
inspections 1 and 2 passed
Request each inspection by 3:00 p.m. for the next business day. Inspections are made between 8:00 a.m. and
12:00 noon. The result is posted to the permit card on site and online the same day. Work that depends on an
inspection may start as soon as the card is signed.
Permit card
Inspection
Date
Inspector
Result
1 Rough / firestop / anchorage
2 DC power and grounding
3 Final
```

## Site\_Survey\_BB-26-118.xlsx

[Open the file](inputs/Site_Survey_BB-26-118.xlsx) · Excel workbook, 14 KB

**Sheet: Site**

| Site survey: general |   |   |
|---|---|---|
| Job BB-26-118, Sable Creek Apartments, room C-104. Surveyed 10/01/2026, L. Coleman |   |   |
| Item | Finding | Notes |
| Address | 7410 Sable Creek Lane, Bldg C (Clubhouse), Dallas 75231 | Park at side door on the east lot. Side door is 3-0, no step, pallet jack OK |
| Property manager | Lorraine Whitfield, 214-555-0148 | Office Mon-Fri 9-6. Crew access from 7:00 am with side door key (James has it) |
| After-hours access | OK with 24 h notice to Lorraine | She turns off the clubhouse alarm for us |
| Resident notice | Property posts notice for any after-hours work | Lorraine needs our text 3 business days ahead |
| Room size | 14 ft 0 in. x 9 ft 0 in., 9 ft ceiling | Open ceiling, sealed concrete floor |
| Floor | 5 in. post-tensioned slab | Stamped at side door: POST-TENSION SLAB, DO NOT CUT OR DRILL |
| Slab scan | GPR scan booked, Lone Star Slab Scan | Mon 10/26, 8:00 am, about 1 hour, report emailed same morning |
| Cooling | MS-1 mini-split, 12,000 BTU/h | Holds 72-75 °F. Existing equipment load in the room 1,350 W (from UPS display and clamp meter) |
| Exhaust fan EF-1 | Ceiling fan ducted to outside, nameplate 150 CFM | Measured 142 CFM at the grille. On a wall thermostat set to 85 °F, so it was off |
| Transfer air | 12 x 12 in. louver in door | Clear |
| Abandoned cable | 3 ea 25-pr Cat 3 and 2 ea RG-59, coiled on ladder rack | Both ends dead, toned 10/01. About 40 ft each |
| Fire extinguisher | ABC, by door, tagged 06/2026 |   |
| Cell signal | Good in the room |   |

**Sheet: Contacts**

| Job contacts |   |   |   |
|---|---|---|---|
| Job BB-26-118, Sable Creek Apartments |   |   |   |
| Name | Role | Phone | Notes |
| James Gonzales | Lead installer, Blackland | 214-555-0163 | Has side door key |
| Lucas Coleman | Installer, Blackland | 214-555-0164 |   |
| Roger Henry | Senior headend technician, Blackland | 214-555-0158 | Writes the MOP |
| Brittany Weber | Operations manager, Blackland | 214-555-0151 |   |
| Otis Parker | Warehouse, Blackland | 214-555-0155 | Needs a day ahead for battery delivery |
| Maria Rice | Network desk, Blackland | 214-555-0170 | 24-hour line |
| Matthew Clark | Master electrician, Pecan Branch Electric | 214-555-0136 |   |
| Lorraine Whitfield | Property manager, Sable Creek | 214-555-0148 | Office Mon-Fri 9-6 |
| Lone Star Slab Scan | GPR scan, dispatch | 214-555-0182 | Booking LS-3307, Mon 10/26, 8:00 am |

**Sheet: RR-01**

| RR-01 rack occupancy |   |   |   |
|---|---|---|---|
| Job BB-26-118, Sable Creek Apartments, room C-104. Surveyed 10/01/2026, L. Coleman. 19 in. two-post, 45 RU, rated 1,000 lb, about 330 lb on it now. RU counted from the bottom |   |   |   |
| RU | Equipment | Status | Notes |
| 44-45 | FDP-1 fiber panel, 24 x SC/APC | Exist | OSP feeders on ports 1-12. Ports 13-24 spare |
| 43 | Fiber manager | Exist |   |
| 41-42 | Patch panel, 48-port Cat 6 | Exist | Clubhouse and Wi-Fi |
| 40 | Cable manager | Exist |   |
| 39 | ER-1 edge router | Exist, live | AC power, on UPS. SFP+ ports xe-0/0/2 and xe-0/0/3 free, no optics in them. Takes SFP-10G-SR or LR |
| 38 | SW-1 access switch | Exist, live |   |
| 37 | open |   |   |
| 33-36 | CM-1 cable modem termination system | Exist, live | Stays until last building is migrated |
| 32 | open |   | Keep open, CM-1 intake |
| 30-31 | RF combiner shelf | Exist, live |   |
| 22-29 | open |   | 8 RU |
| 20-21 | Video modulators | Exist, live |   |
| 17-19 | open |   | 3 RU |
| 15-16 | Video receiver | Exist, live |   |
| 13-14 | NVR, property cameras | Exist, live | Property owned. Do not touch |
| 11-12 | open |   |   |
| 9-10 | Shelf, monitor tray | Exist |   |
| 6-8 | UPS-1, 3 kVA | Exist, live | Feeds all of RR-01 |
| 3-5 | UPS-1 battery module | Exist, live |   |
| 2 | Rack ground bar, 19 in. | Exist | Bonded to PBB, 6 AWG. 4 two-hole positions free |
| 1 | open |   |   |

**Sheet: Electrical**

| Panel LP-1, room C-105 |   |   |   |
|---|---|---|---|
| Job BB-26-118, Sable Creek Apartments, room C-104. Surveyed 10/01/2026, L. Coleman. 120/240 V, 1-phase, 3-wire, 200 A main, 30 spaces |   |   |   |
| Space | Breaker | Load | Notes |
| 1,3 | 2P-60 | Water heater |   |
| 2,4 | 2P-50 | HVAC-1 |   |
| 5 | 1P-20 | C-104 receptacles |   |
| 6,8 | 2P-40 | HVAC-2 |   |
| 7 | 1P-20 | RR-01 UPS-1 | L5-20R, dedicated |
| 9,11 | 2P-20 | MS-1 mini-split |   |
| 10 | 1P-20 | Gym receptacles |   |
| 12 | 1P-20 | Gym receptacles |   |
| 13 | 1P-20 | EF-1 and corridor lights | Fan thermostat is in C-104 by the door |
| 14-19 | 1P-20 | Office, kitchen | 6 circuits |
| 20,22 | 2P-30 | Dryer, laundry room |   |
| 21,23 | open |   | Two spaces together. Use for the DC plant, agreed with Matt Clark |
| 24 | 1P-20 | Pool gate |   |
| 25-30 | open |   |   |

**Sheet: Grounding**

| Grounding |   |   |
|---|---|---|
| Job BB-26-118, Sable Creek Apartments, room C-104. Surveyed 10/01/2026, L. Coleman |   |   |
| Item | Finding | Notes |
| PBB, north wall | 1/4 x 4 x 12 in. copper, on insulators | 5 open two-hole positions, 1/4 in. holes on 5/8 in. centers |
| PBB to building service ground | 1/0 AWG copper, 46 ft | Tight, no corrosion |
| PBB resistance to service ground | 0.04 ohm | Clamp and 4-wire meter |
| Ladder rack | Bonded to PBB, 6 AWG |   |
| RR-01 | Rack ground bar bonded to PBB, 6 AWG | See RR-01 tab, RU 2 |

**Sheet: Cable lengths**

| Measured cable lengths |   |   |   |   |
|---|---|---|---|---|
| Job BB-26-118, Sable Creek Apartments, room C-104. Surveyed 10/01/2026, L. Coleman. Cut lengths, one way, with drops and service loops in. Good for any position in the rack. Add waste per standard |   |   |   |   |
| Run | From | To | Length, ft | Route |
| A | DC power shelf, RR-02 | OLT, RR-01 | 24 | Ladder rack, south side |
| B | DC power shelf, RR-02 | Battery string, RR-02 | 8 | Down the rack upright |
| C | DC return bar, RR-02 | PBB | 12 | Ladder rack, then down north wall |
| D | RR-02 rack ground bar | PBB | 12 | Ladder rack, then down north wall |
| E | DC power shelf frame | RR-02 rack ground bar | 5 | In rack |
| F | Battery tray | RR-02 rack ground bar | 4 | In rack. Bar goes at RU 10 |
| G | OLT, RR-01 | RR-01 rack ground bar | 6 | In rack |
| H | DC power shelf alarms | OLT, RR-01 | 24 | Ladder rack, north side |
| J | FDP-1 | OLT, RR-01 | 3 m | Jumper length |
| K | ER-1 | OLT, RR-01 | 3 m | Jumper length |

**Sheet: Feeders**

| PON feeders at FDP-1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job BB-26-118, Sable Creek Apartments, room C-104. Surveyed 10/01/2026, L. Coleman. Loss is FDP-1 port to farthest outlet, through the splitter, worst of 1270/1577 nm. Tested 09/24/2026 |   |   |   |   |   |   |
| Feeder | Building | Outlets served | Splitter | Panel port | Loss, dB | Notes |
| F01 | 1 | 24 | 1x32 | FDP-1 / 1 | 18.9 |   |
| F02 | 2 | 24 | 1x32 | FDP-1 / 2 | 19.2 |   |
| F03 | 3 (units 301-318) | 18 | 1x32 | FDP-1 / 3 | 19 |   |
| F04 | 3 (units 319-336) | 18 | 1x32 | FDP-1 / 4 | 19.1 |   |
| F05 | 4 (units 401-418) | 18 | 1x32 | FDP-1 / 5 | 19.6 |   |
| F06 | 4 (units 419-436) | 18 | 1x32 | FDP-1 / 6 | 19.5 |   |
| F07 | 5 | 24 | 1x32 | FDP-1 / 7 | 20.1 |   |
| F08 | 6 (units 601-618) | 18 | 1x32 | FDP-1 / 8 | 20.4 |   |
| F09 | 6 (units 619-636) | 18 | 1x32 | FDP-1 / 9 | 20.4 |   |
| F10 | 7 | 28 | 1x32 | FDP-1 / 10 | 20.9 |   |
| F11 | 8 | 24 | 1x32 | FDP-1 / 11 | 21.3 |   |
| F12 | C (clubhouse: office, gym, pool Wi-Fi) | 6 | 1x8 | FDP-1 / 12 | 10.2 | Short run and small splitter, so low loss. Check against the OLT optic range |

## T-101\_Telecom\_Room\_Plan.pdf

[Open the file](inputs/T-101_Telecom_Room_Plan.pdf) · PDF, 6 KB

```
DOOR 3-0, RATED 45 MIN, OPENS OUT
RR-02 (NEW)
23 IN. x 7 FT, 44 RU
BATTERY TRAY 23 D
RR-01 (EXIST)
19 IN., 45 RU
EXIST 12 IN. LADDER RACK ABOVE, AT 7 FT 6 IN. AFF
PBB (ROOM GROUND BAR), 1/4 x 4 x 12 CU, 18 IN. AFF
MS-1 MINI-SPLIT
EF-1
CEILING
L6-30R (NEW)
PANEL LP-1
120/240 V, 1 PH
C-105 ELECTRICAL
NEW 2P-30A CKT, CONDUIT THRU
1-HR WALL, FIRESTOP
C-104 TELECOM
126 SQ FT, CEILING 9 FT 0 IN.
14 FT 0 IN. INSIDE
9 FT 0 IN. INSIDE
57 IN. CLEAR
28 IN. CLEAR
84 IN. C-C
42 IN.
42 IN.
36 x 36 IN. WORKING
SPACE, KEEP CLEAR
1   EQUIPMENT ROOM PLAN
SCALE: NONE. DIMENSIONS GOVERN.
N
2   RR-02 BASE ANCHORS
RACK BASE, 24 x 15 IN., PLAN VIEW
(4) 3/8 IN. x 3 IN. WEDGE ANCHORS, ZINC PLATED
EMBEDMENT 2 IN. HOLE DEPTH 2-1/4 IN. (2-1/2 IN. MAX)
INSTALLATION TORQUE 25 FT-LB
MIN. 3 IN. FROM ANY TENDON. POST-TENSIONED SLAB, 5 IN.
IF A TENDON IS IN THE WAY, SHIFT RR-02 UP TO 4 IN. EAST OR WEST
NOTES
1.
Room C-104 is the main telecom room for all buildings. Existing services
in RR-01 stay in operation during the work.
2.
New DC power system and battery go in RR-02. The optical line terminal
goes in an open space in RR-01.
3.
Battery tray at the bottom of RR-02. Mount the power shelf with its
bottom between RU 11 and RU 24.
4.
Maintain 36 in. clear in front of each rack and 24 in. clear behind.
5.
Anchor RR-02 to the slab per detail 2. Tie the top of RR-02 to the
ladder rack with one J-bolt kit.
6.
Ground all new equipment to the room ground bar (PBB). See permit
conditions 6 and 7.
7.
New receptacle L6-30R on the east wall, 48 in. AFF, within 6 ft of the
power shelf, by electrical contractor.
8.
EF-1: remove thermostat control. Run continuously. By electrical
contractor.
9.
Seal the conduit penetration in the C-104 / C-105 wall, 1-hour rating,
by electrical contractor.
10. Keep DC power cable and fiber on separate sides of the ladder rack.
LEGEND
AFF   above finished floor
C-C   center to center
CU    copper
EXIST   existing
PBB   primary bonding busbar
RU    rack unit, 1.75 in., counted from the bottom
BLACKLAND CABLE & BROADBAND, LLC
SABLE CREEK APARTMENTS, CLUBHOUSE (BLDG C)
7410 SABLE CREEK LANE, DALLAS, TX 75231
TELECOM ROOM C-104: PLAN AND ANCHOR DETAIL
REV 1   09/28/2026   FOR PERMIT
REV 0   09/10/2026   FOR REVIEW
JOB BB-26-118
DRAWN  L. COLEMAN
CHECKED  B. WEBER
T-101
APPROVED WITH CONDITIONS
City of Dallas Building Inspection
Permit 2609141062   10/08/2026   B. Hunt
```

## Warehouse\_Stock\_2026-10-09.xlsx

[Open the file](inputs/Warehouse_Stock_2026-10-09.xlsx) · Excel workbook, 10 KB

**Sheet: Stock**

| Warehouse stock on hand |   |   |   |   |   |
|---|---|---|---|---|---|
| Blackland Cable &amp; Broadband, Dallas warehouse. Count as of 10/09/2026, O. Parker. On hand is free stock unless tagged to a job |   |   |   |   |   |
| Part no. | Description | UOM | On hand | Bin | Notes |
| BT-0075 | Battery, VRLA 12 V, Ironmark FT12-75 | ea | 8 | Cage 1 | Date code 2026-07 |
| BT-0105 | Battery, VRLA 12 V, Ironmark FT12-105 | ea | 12 | Cage 1 | Date code 2026-07 |
| BT-0155 | Battery, VRLA 12 V, Ironmark FT12-155 | ea | 8 | Cage 1 | Date code 2026-08 |
| BT-0190 | Battery, VRLA 12 V, Ironmark FT12-190 | ea | 4 | Cage 1 | Date code 2026-06 |
| BT-1019 | Battery tray kit, TK-19 | ea | 2 | C1-02 |   |
| BT-1023 | Battery tray kit, TK-23 | ea | 0 | C1-02 | 2 on PO 4471, due 10/19 |
| BT-1024 | Battery tray kit, TK-23H | ea | 1 | C1-02 |   |
| DC-0483 | DC power shelf, Corwell CS48-3 | ea | 2 | C2-01 |   |
| DC-1200 | Rectifier, Corwell R1200 | ea | 5 | C2-01 |   |
| DC-1201 | Rectifier slot blank, RB-1 | ea | 6 | C2-02 |   |
| DC-1240 | AC cord kit, 120 V, CK-120 | ea | 1 | C2-02 |   |
| DC-1241 | Hardwire AC kit, HW-240 | ea | 1 | C2-02 |   |
| DC-2010 | Bullet breaker, 10 A, Corwell BB-10 | ea | 6 | C2-03 |   |
| DC-2015 | Bullet breaker, 15 A, Corwell BB-15 | ea | 4 | C2-03 |   |
| DC-2020 | Bullet breaker, 20 A, Corwell BB-20 | ea | 7 | C2-03 |   |
| DC-2025 | Bullet breaker, 25 A, Corwell BB-25 | ea | 3 | C2-03 |   |
| DC-2030 | Bullet breaker, 30 A, Corwell BB-30 | ea | 4 | C2-03 |   |
| DC-2060 | Bullet breaker, 60 A, Corwell BB-60 | ea | 3 | C2-03 |   |
| DC-2100 | Bullet breaker, 100 A, Corwell BB-100 | ea | 1 | C2-03 |   |
| RK-1945 | Rack, 2-post, 19 in., 45 RU, steel | ea | 3 | Floor A |   |
| RK-2344 | Rack, 2-post, 23 in., 44 RU, heavy duty, 1,200 lb | ea | 2 | Floor A | With base and 12-24 screws |
| RK-1904 | Wall cabinet, 19 in., 12 RU | ea | 2 | Floor A |   |
| RK-3019 | Rack ground bar kit, 19 in., 1 RU | ea | 4 | B3-01 |   |
| RK-3023 | Rack ground bar kit, 23 in., 1 RU | ea | 3 | B3-01 | Mounting hardware included |
| RK-3101 | Ladder rack J-bolt kit, rack top to ladder | ea | 9 | B3-02 |   |
| RK-3110 | Ladder rack, 12 in. x 10 ft | ea | 6 | Floor B |   |
| AN-0383 | Wedge anchor, 3/8 x 3 in., zinc | ea | 60 | B3-05 |   |
| AN-0385 | Wedge anchor, 3/8 x 5 in., zinc | ea | 25 | B3-05 |   |
| AN-0504 | Wedge anchor, 1/2 x 4-1/4 in., zinc | ea | 40 | B3-05 |   |
| WR-10BLU | Cable, power, flexible stranded copper, 10 AWG, blue | ft | 410 | Reel rack |   |
| WR-10BLK | Cable, power, flexible stranded copper, 10 AWG, black | ft | 385 | Reel rack |   |
| WR-08BLU | Cable, power, flexible stranded copper, 8 AWG, blue | ft | 265 | Reel rack |   |
| WR-08BLK | Cable, power, flexible stranded copper, 8 AWG, black | ft | 240 | Reel rack |   |
| WR-08GRN | Cable, power, flexible stranded copper, 8 AWG, green | ft | 120 | Reel rack |   |
| WR-06BLU | Cable, power, flexible stranded copper, 6 AWG, blue | ft | 90 | Reel rack |   |
| WR-06BLK | Cable, power, flexible stranded copper, 6 AWG, black | ft | 75 | Reel rack |   |
| WR-06GRN | Cable, power, flexible stranded copper, 6 AWG, green | ft | 340 | Reel rack |   |
| WR-04BLU | Cable, power, flexible stranded copper, 4 AWG, blue | ft | 60 | Reel rack |   |
| WR-04BLK | Cable, power, flexible stranded copper, 4 AWG, black | ft | 60 | Reel rack |   |
| WR-04GRN | Cable, power, flexible stranded copper, 4 AWG, green | ft | 85 | Reel rack |   |
| WR-02BLU | Cable, power, flexible stranded copper, 2 AWG, blue | ft | 40 | Reel rack |   |
| WR-02BLK | Cable, power, flexible stranded copper, 2 AWG, black | ft | 40 | Reel rack |   |
| WR-02GRN | Cable, power, flexible stranded copper, 2 AWG, green | ft | 150 | Reel rack |   |
| WR-C6R | Cable, Cat 6, 23 AWG, riser (CMR), blue | ft | 1650 | Reel rack |   |
| WR-C6P | Cable, Cat 6, 23 AWG, plenum (CMP), white | ft | 800 | Reel rack |   |
| WR-RG6 | Cable, RG-6 quad, riser | ft | 2400 | Reel rack |   |
| LG-10R10 | Lug, 10 AWG, single-hole ring, #10 stud | ea | 40 | B2-10 |   |
| LG-10T14 | Lug, 10 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 36 | B2-10 |   |
| LG-08R10 | Lug, 8 AWG, single-hole ring, #10 stud | ea | 28 | B2-08 |   |
| LG-08T14 | Lug, 8 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 22 | B2-08 |   |
| LG-08S14 | Lug, 8 AWG, single-hole, 1/4 in. (M6) stud | ea | 14 | B2-08 |   |
| LG-06R10 | Lug, 6 AWG, single-hole ring, #10 stud | ea | 12 | B2-06 |   |
| LG-06T14 | Lug, 6 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 48 | B2-06 |   |
| LG-06S14 | Lug, 6 AWG, single-hole, 1/4 in. (M6) stud | ea | 18 | B2-06 |   |
| LG-04R10 | Lug, 4 AWG, single-hole ring, #10 stud | ea | 3 | B2-04 |   |
| LG-04T14 | Lug, 4 AWG, two-hole, 1/4 in. stud, 5/8 in. centers | ea | 16 | B2-04 |   |
| LG-04S14 | Lug, 4 AWG, single-hole, 1/4 in. (M6) stud | ea | 14 | B2-04 |   |

… (29 more rows in the original file)

**Sheet: Truck stock**

- Carried on every install truck
- Do not put these on a pull sheet
- Item
- Crimper, hydraulic, with dies 14 AWG to 4/0
- Torque screwdriver and torque wrench, calibrated
- Multimeter, clamp meter, low-resistance ohmmeter
- PON power meter, 1577 nm; fiber inspection scope; cleaners
- Battery lift, 300 lb
- Heat shrink, antioxidant, paint-piercing washers, 1/4 in. ground bar hardware
- RJ-45 plugs, cable ties, hook-and-loop, lacing cord, label maker and tape
- Lockout kit, ESD straps, insulated tools, eyewash bottle, gloves, face shield
- Hammer drill with depth stop, vacuum, 3/8 in. bits
