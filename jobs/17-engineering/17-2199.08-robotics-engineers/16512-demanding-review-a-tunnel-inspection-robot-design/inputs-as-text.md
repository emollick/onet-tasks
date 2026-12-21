# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BWW\_Quotation\_BW-3317\_Winch.pdf

[Open the file](inputs/BWW_Quotation_BW-3317_Winch.pdf) · PDF, 41 KB

```
Ballard Winch Works   BW-3317
Quotation and data sheet
Page 1
Ballard Winch Works
Seattle, Washington
Quotation BW-3317, tether winch BW-40E
To
Chinitna Subsea Inspection, Inc., Anchorage, AK
Date
19 June 2026. Valid 60 days.
Order status
Reservation held. Drum choice to be fixed by 24 July 2026.
Item
Description
Price, USD
Delivery
1
BW-40E electric winch with standard drum, level wind, slip ring (6 power,
2 fibre) and payout counter
68,500
5 weeks, Seattle
2
Option WD: wide drum in place of standard drum, with longer level wind
and frame. Price is added to item 1.
18,900
5 weeks, Seattle
3
Option HX: hydraulic brake, spring applied. Price is added to item 1.
6,400
5 weeks, Seattle
Data
Property
Standard drum
Wide drum, option WD
Core diameter, mm
900
900
Flange diameter, mm
1,600
1,600
Width between flanges, mm
1,400
1,900
Capacity with 20 mm tether, 50 mm freeboard, m
3,800
5,150
Line pull, first layer, N
8,800
8,800
Line pull, full drum, N
5,300
5,300
Line speed, continuously variable, m/s
0 to 0.50
0 to 0.50
Length x width x height, m
1.95 x 2.25 x 1.95
1.95 x 2.75 x 1.95
Mass without tether, kg
1,480
1,690
Capacity is for level-wound tether under light tension. Payout is powered at all speeds. Line pull is set by a
torque limit on the drive. The operator can adjust it from 5 to 100 per cent.
Power: 480 VAC, 3 phase, 60 Hz, 7.5 hp. Barge from Seattle to Anchorage takes 7 to 10 days and is arranged
by the buyer.
```

## CALC-2631-01\_RevB\_System\_Calculations.xlsx

[Open the file](inputs/CALC-2631-01_RevB_System_Calculations.xlsx) · Excel workbook, 22 KB

**Sheet: Cover**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   System calculations, long-tunnel inspection ROV |   |   |   |
| Project | 2631  Placer Fork power tunnel inspection |   |   |
| Client | Kenai Mountains Electric Cooperative |   |   |
| Originator | V. Diaz (mechanical, mission) |   |   |
| Electrical | S. Meyer |   |   |
| Date | 2026-07-09 |   |   |
| Status | Issued for independent review |   |   |
| Units | SI internally. Client stations and elevations in feet, converted at 0.3048 m/ft. |   |   |
| Colour code | Blue = typed input. Black = calculated. |   |   |
| Revision | Description | Date | By |
| A | First issue for internal comment | 12 Jun 2026 | VD |
| B | Tether length raised to 3,650 m. Sonar rate updated to supplier figure. Sheet 5 added. | 9 Jul 2026 | VD / SM |

**Sheet: 1 Inputs**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 1: Inputs |   |   |   |
| Quantity | Value | Unit | Source |
| Gate shaft centreline, station | 210 | ft | PF-C-201 |
| End of inspection (upstream face of rock trap), station | 11210 | ft | PF-C-201 |
| Tunnel run, gate shaft to rock trap | 3352.8 | m | calc |
| PI-1 station | 1840 | ft | PF-C-201 |
| PI-1 deflection | 21.5 | deg | PF-C-201 |
| PI-2 station | 7460 | ft | PF-C-201 |
| PI-2 deflection | 38 | deg | PF-C-201 |
| PI-3 station | 9720 | ft | PF-C-201 |
| PI-3 deflection | 47.5 | deg | PF-C-201 |
| Water density, fresh | 1000 | kg/m3 | cold fresh water |
| Tether type | T-20S |   | NUC quotation Q-61408, item 1 |
| Tether outside diameter | 0.02 | m | Q-61408 |
| Tether weight in water | 0 | N/m | neutrally buoyant per Q-61408 |
| Friction coefficient, jacket on invert | 0.2 |   | Q-61408 data sheet |
| Tangential drag coefficient, tether | 0.012 |   | FR-2419, matches earlier jobs |
| Vehicle drag coefficient | 1.1 |   | tow data, TR-2609 |
| Vehicle frontal area | 0.48 | m2 | 0.78 m x 0.62 m |
| Outbound transit speed | 0.3 | m/s | design |
| Return (survey) speed | 0.1 | m/s | Sheet 6 |
| Tether length ordered | 3650 | m | Design report 4.2 |
| Conductor resistance, 18 AWG at 20 C | 21.4 | ohm/km | Q-61408 |
| Conductors in parallel per leg | 2 |   | 4 x 18 AWG, two per leg |
| Surface supply voltage | 800 | V | PSU set point |
| Converter minimum input voltage | 420 | V | Design report App. A |
| Converter efficiency | 0.9 |   | Design report App. A |
| Hotel load (lights, cameras, sonar, gyro, telemetry) | 480 | W | Design report 5.1 |
| Thrust constant, T = c x P^(2/3) | 1.6 | N/W^2/3 | fit to TR-2609, bollard, P at thruster bus |
| Thrust margin required | 1.5 |   | EP-07 sec. 5 |

**Sheet: 2 Tether pull**

| Chinitna Subsea Inspection, Inc. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 2: Tether tension |   |   |   |   |   |   |
| Tension is carried along the route from the vehicle to the shaft. Each straight adds (drag + friction x weight) per metre. Each bend multiplies by exp(mu x angle). Same tether and same path both ways, so the one table serves outbound thrust and recovery. |   |   |   |   |   |   |
| Drag per metre, N/m | 0.0339 |   |   |   |   |   |
| Friction per metre, N/m | 0 |   |   |   |   |   |
| Total per metre, N/m | 0.0339 |   |   |   |   |   |
| Segment | From, ft | To, ft | Length, m | Tension in, N | Tension at end of straight, N | After bend, N |
| Rock trap to PI-3 | 11210 | 9720 | 454.152 | 0 | 15.409 | 18.1879 |
| PI-3 to PI-2 | 9720 | 7460 | 688.848 | 18.1879 | 41.56 | 47.4551 |
| PI-2 to PI-1 | 7460 | 1840 | 1712.98 | 47.4551 | 105.575 | 113.803 |
| PI-1 to gate shaft | 1840 | 210 | 496.824 | 113.803 | 130.66 | 130.66 |
| Tether pull, N | 130.66 |   |   |   |   |   |
| Vehicle drag, N | 23.76 |   |   |   |   |   |
| Total steady pull, N | 154.42 |   |   |   |   |   |
| Thrust required with margin, N | 231.63 |   |   |   |   |   |

**Sheet: 3 Power**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 3: Tether power (S. Meyer) |   |   |   |
| Quantity | Value | Unit | Method |
| Thrust required | 231.63 | N | Sheet 2 |
| Thruster bus power | 1741.86 | W | inverse of TR-2609 fit |
| Vehicle input power | 2468.73 | W | thrusters + hotel, over converter efficiency |
| Loop resistance, full tether length | 78.11 | ohm | out and back, two conductors per leg. All 3,650 m carries current whether or not it is paid out. |
| Line current | 3.0859 | A | P / V supply |
| Voltage drop | 241.041 | V | I x R |
| Voltage at vehicle | 558.959 | V |   |
| Drop, per cent of supply | 0.3013 |   |   |
| Converter minimum | 420 | V | App. A |
| Check | OK |   | Vehicle voltage above converter minimum |
| Current per conductor | 1.543 | A |   |
| Conductor rating, free air | 7.5 | A | Q-61408 |

**Sheet: 4 Winch**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 4: Winch and drum |   |   |   |
| Quantity | Value | Unit | Source |
| Recovery tension, vehicle dead at rock trap | 154.42 | N | Sheet 2 |
| Tether safe working load | 4450 | N | Q-61408 |
| Factor on tether | 28.8175 |   |   |
| Winch line pull, full drum | 5300 | N | BW-3317 |
| Drum capacity, 20 mm tether | 3800 | m | BW-3317, standard drum |
| Tether ordered | 3650 | m |   |
| Check | OK |   |   |
| Drum core diameter | 900 | mm | BW-3317 |
| Tether minimum dynamic bend diameter | 700 | mm | Q-61408 |

**Sheet: 5 Depth**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 5: Depth rating |   |   |   |
| Quantity | Value | Unit | Source |
| Reservoir, normal maximum pool | 1180 | ft | PF-C-201 |
| Tunnel invert at gate shaft | 1010 | ft | PF-C-201 |
| Tunnel grade, falling downstream | 0.0025 |   | PF-C-201 |
| Invert at rock trap | 982.5 | ft |   |
| Static head | 60.198 | m |   |
| With 1.10 factor | 66.2178 | m | EP-07 sec. 5 |
| Vehicle and housings rated | 300 | m | TR-2609 |
| Tether T-20S rated | 300 | m | Q-61408 |
| Check | OK |   |   |

**Sheet: 6 Mission**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 6: Profile spacing and in-water time |   |   |   |
| Quantity | Value | Unit | Source |
| Sonar time per 360 degree profile | 1.5 | s | supplier, 1 degree step, 3 m range |
| Survey speed | 0.1 | m/s |   |
| Profile spacing | 150 | mm | limit 152 mm (6 in), client spec 4.2 |
| Rig, launch, shaft descent | 1.5 | h | L. Weaver |
| Instrument checks at shaft bottom | 0.75 | h | L. Weaver |
| Outbound transit, video only | 3.1044 | h |   |
| Rock trap inspection | 0.75 | h | client spec 4.4 |
| Return with profiling sonar | 9.3133 | h |   |
| Shaft ascent and recovery | 1 | h | L. Weaver |
| Clear equipment from shaft | 1.5 | h | L. Weaver |
| Total | 17.9178 | h |   |
| With 15 per cent schedule allowance | 20.6054 | h | EP-07 sec. 5 |
| Outage window | 21 | h | client spec 6.1 |
| Check | OK |   |   |

**Sheet: 7 Sonar error**

| Chinitna Subsea Inspection, Inc. |   |   |   |
|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 7: Radius error budget |   |   |   |
| Contribution | Value | Unit | Note |
| Range resolution | 5 | mm | supplier |
| Beam width at 1.4 m | 8 | mm | 1.4 degree beam |
| Vehicle roll and pitch | 6 | mm | after gyro correction |
| Offset of vehicle from tunnel axis | 7 | mm | after circle fit |
| Edge detection | 5 | mm | 2 samples |
| Root sum square | 14.1067 | mm |   |
| Limit on radius | 25.4 | mm | 1.0 in, client spec 4.3 |
| Check | OK |   |   |
| Sonar head setting: speed of sound | 1500 | m/s | head default |
| Nominal tunnel radius | 1.3716 | m | 9 ft 0 in finished diameter, PF-C-202 |

**Sheet: 8 Summary**

| Chinitna Subsea Inspection, Inc. |   |   |   |   |
|---|---|---|---|---|
| CALC-2631-01 Rev B   Sheet 8: Summary of checks |   |   |   |   |
| Check | Calculated | Limit | Unit | Result |
| Thrust required at rock trap, with 1.5 margin | 231.63 | 306.397 | N | OK |
| Voltage at vehicle | 558.959 | 420 | V | OK |
| Recovery tension | 154.42 | 4450 | N | OK |
| Depth with 1.10 factor | 66.2178 | 300 | m | OK |
| Profile spacing | 150 | 152 | mm | OK |
| In-water time with allowance | 20.6054 | 21 | h | OK |
| Radius error | 14.1067 | 25.4 | mm | OK |
| Thrust limit is the thruster set at its rated 2,650 W bus power (TR-2609). |   |   |   |   |

## DR-2631\_RevB\_Design\_Report.pdf

[Open the file](inputs/DR-2631_RevB_Design_Report.pdf) · PDF, 49 KB

```
--- page 1 of 4 ---
Chinitna Subsea Inspection, Inc.   DR-2631 Rev B
Placer Fork power tunnel inspection ROV
Page 1
Design Report DR-2631, Revision B
Long-tunnel inspection ROV, Placer Fork power tunnel
Client
Kenai Mountains Electric Cooperative (KMEC), contract KM-26-031
Originator
Victoria Diaz, Mechanical and Systems
Electrical
Sergio Meyer
Date
9 July 2026
Status
Issued for independent design review before release for construction
Companion files
CALC-2631-01 Rev B (calculations), EST-2631 Rev 1 (cost)
1. Purpose
KMEC has asked for a full-length inspection of the Placer Fork power tunnel with the tunnel watered. The
tunnel has not been entered since 2009. This report describes the vehicle, tether, winch and operating plan
proposed for the 22 September outage, and asks for release for construction.
2. Site and route
The vehicle enters by the gate shaft at Sta 2+10 and travels downstream to the upstream face of the rock
trap at Sta 112+10, a run of 11,000 ft (3,353 m). The tunnel is 9 ft 0 in finished diameter with a cast-in-place
concrete lining. The route has three horizontal bends. The tunnel stays full and the turbine shut-off valve
stays closed. No credit is taken for any leakage current.
3. Vehicle
The vehicle is CSI-7, a Company asset. It carries four vectored horizontal thrusters and two vertical
thrusters. The frame is 1,250 mm long, 780 mm wide and 620 mm high. It is trimmed neutral in fresh water
before each job. The vehicle and all housings are rated to 300 m. Test results for thrust and drag are in
TR-2609. The frame is a single welded piece and does not break down.
1,250
SIDE
sonar
tether
780
620
FRONT
Figure 1. CSI-7 general arrangement. Dimensions in millimetres.

--- page 2 of 4 ---
Chinitna Subsea Inspection, Inc.   DR-2631 Rev B
Placer Fork power tunnel inspection ROV
Page 2
4. Tether and winch
4.1 Tether
The selected tether is Narragansett T-20S, 20.0 mm diameter, neutrally buoyant, with four 18 AWG power
conductors and two single-mode fibres. We have used the T series for several years and the shop has the
termination tooling. The purchase order went out on 2 July to protect the delivery date.
4.2 Length
The length ordered is 3,650 m. It covers 12 m from winch to shaft, 61 m of shaft, 3,353 m of tunnel, 5 per
cent spare and twelve dead wraps on the drum.
4.3 Winch
The winch is a Ballard BW-40E with the standard drum. Payout is powered, so the winch feeds tether slack
to the shaft bottom and the vehicle has no back-tension to pull against at that point. A roller sheave at the
shaft bottom turns the tether into the tunnel.
4.4 Thrust required
Calculated tether pull with the vehicle at the rock trap is 131 N at 0.30 m/s. Vehicle drag adds 24 N. With the
1.5 margin the thrust required is 232 N. The thruster set gives 306 N at rated power.
5. Power
5.1 Loads
Hotel load is 480 W at the 300 V bus: lights 180 W, cameras 45 W, profiling sonar 65 W, gyro 40 W,
telemetry and computer 110 W, housekeeping 40 W.
5.2 Supply
The surface supply is isolated and has a line insulation monitor with trip. It runs at 800 VDC. Vehicle input at
the rock trap is 2,469 W. Line current is 3.1 A and the drop over the full 3,650 m is 241 V, leaving 559 V at
the vehicle against a converter minimum of 420 V.
Generator
480 VAC, 3 ph
Surface supply
800 VDC, 5 kW
Winch BW-40E
slip ring, counter
Tether T-20S
3,650 m, 4 x 18 AWG
2 single-mode fibres
DC converter
420-800 V in, 300 V out
Thruster drives
4 horizontal, 2 vertical
Hotel loads
480 W total
Profiling sonar
forward mount
Gatehouse deck
In water
Figure 2. Power and data, simplified.

--- page 3 of 4 ---
Chinitna Subsea Inspection, Inc.   DR-2631 Rev B
Placer Fork power tunnel inspection ROV
Page 3
6. Operating plan
The vehicle runs out to the rock trap at 0.30 m/s recording video. It inspects the rock trap, then returns at
0.10 m/s on the winch while the profiling sonar records. We put the sonar on the return leg because the
winch gives a smooth, steady speed. The sonar sits on the forward mount, clear of the tether. It completes
one 360 degree profile in 1.5 s, so 0.10 m/s gives 150 mm between profiles. Position comes from the winch
payout counter and the gyro, with the three bends as fixed references.
Step
Hours
Rig, launch, shaft descent
1.50
Instrument checks at shaft bottom
0.75
Outbound, 3,353 m at 0.30 m/s
3.10
Rock trap inspection
0.75
Return, 3,353 m at 0.10 m/s
9.31
Shaft ascent and recovery
1.00
Clear equipment from shaft
1.50
Total
17.9
With 15 per cent allowance
20.6
Outage window
21.0
The winch can recover at up to 0.50 m/s. Company practice caps vehicle transit at 0.40 m/s.
7. Profile accuracy
The client limit is 1.0 in (25.4 mm) on radius. The error budget on Sheet 7 of the calculations gives 14 mm.
8. Alternatives considered
These were looked at during concept work and kept on file. None is proposed.
No.
Alternative
Notes
8.1
Raise supply to 1,000 V
The surface supply and the tether are both rated for 1,000 V. It would cut line current
by about a fifth. No change to hardware cost.
8.2
Clip-on floats on T-20S
Small foam floats every 50 m, as used on lake work. About $2,100. Adds handling
time at the shaft.
8.3
Split entry
Run the upstream half from the gate shaft and the downstream half from the surge
shaft at Sta 88+00. A spare winch spread is in stock, so both entries could be rigged
ahead. Halves the longest run. About $22,000 and 1.5 h to move the vehicle.
8.4
Tether T-23F
Same conductors, foamed jacket, 23.0 mm. Costs more per metre. The T-20S is
already neutral, so no benefit was identified.
8.5
Tether T-26F
Foamed jacket with 16 AWG conductors, 26.0 mm. Lower voltage drop. Highest cost
and longest delivery.

--- page 4 of 4 ---
Chinitna Subsea Inspection, Inc.   DR-2631 Rev B
Placer Fork power tunnel inspection ROV
Page 4
9. Schedule
Milestone
Date
Design release
17 July 2026
Winch at Anchorage
4 September
Tether on dock at Anchorage, latest
9 September
Spool, terminate and wet test, five working days
10 to 16 September
Truck to site
18 September
Rig at gatehouse
20 and 21 September
Outage starts
22 September, 05:00
Equipment clear of shaft
23 September, 02:00
Appendix A. DC converter data
Item
Value
Model
Sable Point SP-3000-300
Input range, continuous
420 to 800 VDC
Input, absolute maximum
850 VDC for 100 ms. Higher input damages the input stage.
Output
300 VDC, regulated to 2 per cent
Rated output
3,000 W
Efficiency, 25 to 100 per cent load
0.90
Undervoltage lockout
415 V
```

## EP-07\_Rev5\_Independent\_Design\_Review.docx

[Open the file](inputs/EP-07_Rev5_Independent_Design_Review.docx) · Word document, 38 KB

Revision 5. Effective 3 November 2025. Owner: Rosemary Sullivan, Engineering Manager.

#### 1. When it applies

An independent design review is needed before any new or modified vehicle system is released for construction, and before any purchase over \$25,000 that depends on the design. A purchase order may be placed ahead of the review to protect a delivery date if the Engineering Manager agrees in writing. The Company then carries the cost of any change.

#### 2. Who reviews

The reviewer must have taken no part in the design. The reviewer makes separate calculations from source documents. Ticking the originator's arithmetic is not a review.

#### 3. Dispositions

| **Code** | **Disposition**        | **Meaning**                                                          |
|----------|------------------------|----------------------------------------------------------------------|
| 1        | Approved               | Release as issued.                                                   |
| 2        | Approved with comments | Release once the listed comments are incorporated. No second review. |
| 3        | Revise and resubmit    | Not released. The reviewer states what must change.                  |
| 4        | Rejected               | The concept cannot meet the requirement.                             |

For code 3 the reviewer also states the configuration and operating plan he or she would support, drawn from items already quoted or on file where that is possible, with cost and schedule.

#### 4. Comment register

Comments are numbered. Each one gives the document and sheet or section, the finding, its effect, the action needed, the owner and a class.

| **Class** | **Meaning**                                                                       |
|-----------|-----------------------------------------------------------------------------------|
| A         | Must be closed before release. The system would fail a requirement, or be unsafe. |
| B         | Must be closed before mobilization.                                               |
| C         | Advisory or editorial.                                                            |

Items checked and found acceptable are recorded too, so that the next reader knows they were looked at.

#### 5. Design criteria

| **Item**                       | **Criterion**                                                                                                                                                                                                                                      |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thrust                         | Available steady thrust at the furthest point, as powered through the tether, at least 1.5 times calculated steady pull at the planned speed. The margin covers breakaway friction and manufacturing tolerance. No credit for a following current. |
| Friction and drag coefficients | From Company field data for a similar surface where we hold it. Supplier values only where we do not.                                                                                                                                              |
| Conductor resistance           | Data sheet value at 20 C.                                                                                                                                                                                                                          |
| Depth                          | Every item that goes in the water rated for at least 1.10 times the greatest static head expected on the job.                                                                                                                                      |
| Tether working load            | Greatest calculated tension not above safe working load.                                                                                                                                                                                           |
| In-water time                  | Planned time plus 15 per cent to fit inside the client's window.                                                                                                                                                                                   |
| Transit speed                  | Not more than 0.40 m/s in a tunnel or conduit.                                                                                                                                                                                                     |

#### 6. Cost estimates

Estimates are stated as direct cost plus 12 per cent contingency. Cancellation and change charges count as direct cost. The total may not exceed the approved AFE. If it does, the project manager must obtain a supplement from the President before commitment. A request tied to a delivery date can be decided in one working day.

#### 7. Records

The review report and check calculations are filed under the design review request number.

## EST-2631\_Rev1\_Cost\_Estimate.xlsx

[Open the file](inputs/EST-2631_Rev1_Cost_Estimate.xlsx) · Excel workbook, 13 KB

**Sheet: Estimate**

| Chinitna Subsea Inspection, Inc. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| EST-2631 Rev 1   Cost estimate, Placer Fork inspection ROV and field work |   |   |   |   |   |   |
| Prepared: A. Hill, 10 July 2026.   AFE 26-117 approved amount: \$655,000.   US dollars. |   |   |   |   |   |   |
| Item | Description | Qty | Unit | Rate | Amount | Basis |
| 1 | Engineering |   |   |   |   |   |
| 1.1 | Mechanical and systems engineering | 320 | h | 128 | 40960 | R-1 |
| 1.2 | Electrical engineering | 180 | h | 124 | 22320 | R-1 |
| 1.3 | Drafting | 90 | h | 92 | 8280 | R-1 |
| 1.4 | Independent review and release | 40 | h | 128 | 5120 | R-1 |
|   | Subtotal engineering |   |   |   | 76680 |   |
| 2 | Purchased equipment |   |   |   |   |   |
| 2.1 | Tether T-20S, 3,650 m | 3650 | m | 27.4 | 100010 | Q-61408 item 1. PO 26-0894. |
| 2.2 | Tether termination kit | 2 | ea | 3150 | 6300 | Q-61408 item 4 |
| 2.3 | Winch BW-40E with standard drum and slip ring | 1 | ea | 68500 | 68500 | BW-3317 item 1 |
| 2.4 | Shaft-bottom sheave and frame | 1 | ea | 11200 | 11200 | shop quote |
| 2.5 | DC converter, 800 V input | 2 | ea | 6850 | 13700 | one spare |
| 2.6 | Surface power supply, 0 to 1,000 V | 1 | ea | 21400 | 21400 | budget quote |
| 2.7 | Profiling sonar | 1 | ea | 38750 | 38750 | supplier quote 2 June |
| 2.8 | Fibre-optic gyro | 1 | ea | 46200 | 46200 | supplier quote 2 June |
| 2.9 | Fibre multiplexer pair | 1 | ea | 14300 | 14300 | supplier quote 9 June |
| 2.10 | Cameras and lights | 1 | lot | 9860 | 9860 | stock and buy list |
| 2.11 | Pressure housings and connectors | 1 | lot | 12400 | 12400 | shop estimate |
|   | Subtotal purchased equipment |   |   |   | 342620 |   |
| 3 | Shop and test |   |   |   |   |   |
| 3.1 | Shop labour, assembly | 420 | h | 98 | 41160 | R-1 |
| 3.2 | Wet test tank | 5 | day | 1450 | 7250 | R-2 |
|   | Subtotal shop and test |   |   |   | 48410 |   |
| 4 | Freight |   |   |   |   |   |
| 4.1 | Winch, Seattle to Anchorage, barge | 1 | lot | 4900 | 4900 | forwarder |
| 4.2 | Tether reel, Rhode Island to Anchorage, ocean via Tacoma, 16 to 19 days | 1 | lot | 3650 | 3650 | forwarder |
| 4.3 | Truck, Anchorage to site and return | 1 | lot | 5400 | 5400 | R-2 |
|   | Subtotal freight |   |   |   | 13950 |   |
| 5 | Field work, one crew of four |   |   |   |   |   |
| 5.1 | Travel, 4 people, out and back, 8 h each way | 64 | h | 112 | 7168 | R-3 |
| 5.2 | Rig-up and rig-down, 4 people, 2 days at 10 h | 80 | h | 112 | 8960 | R-3 |
| 5.3 | Outage shift, 4 people, 14 h | 56 | h | 148 | 8288 | R-3, includes overtime |
| 5.4 | Per diem, 4 people, 5 days | 20 | day | 285 | 5700 | R-3 |
| 5.5 | Generator, vehicles, consumables | 1 | lot | 9300 | 9300 | R-2 |
|   | Subtotal field work, one crew of four |   |   |   | 39416 |   |
| 6 | Reporting |   |   |   |   |   |
| 6.1 | Data processing and final report | 120 | h | 118 | 14160 | R-1 |
|   | Subtotal reporting |   |   |   | 14160 |   |
|   | Direct cost |   |   |   | 535236 |   |
|   | Contingency | 0.12 |   |   | 64228.3 | EP-07 sec. 6, 12 per cent of direct cost |
|   | Total estimate |   |   |   | 599464 |   |
|   | AFE 26-117 approved |   |   |   | 655000 |   |
|   | Remaining under AFE |   |   |   | 55535.7 |   |

**Sheet: Rates**

| Chinitna Subsea Inspection, Inc. |   |   |   |   |
|---|---|---|---|---|
| EST-2631 Rev 1   Rates |   |   |   |   |
| Ref | Rate | Value | Unit | Note |
| R-1 | Systems or mechanical engineer | 128 | \$/h | loaded, 2026 schedule |
| R-1 | Electrical engineer | 124 | \$/h |   |
| R-1 | Drafter | 92 | \$/h |   |
| R-1 | Shop technician | 98 | \$/h |   |
| R-1 | Data analyst | 118 | \$/h |   |
| R-2 | Wet test tank | 1450 | \$/day | with operator |
| R-2 | Truck, round trip to Kenai mountains site | 5400 | \$/trip | lowboy and pilot car not needed |
| R-3 | Field crew, blended straight time | 112 | \$/h | average of supervisor, pilot, winch operator, data technician |
| R-3 | Field crew, blended outage shift | 148 | \$/h | 14 h shift with daily overtime averaged in |
| R-3 | Per diem | 285 | \$/day | lodge and meals |

**Sheet: Basis**

| Chinitna Subsea Inspection, Inc. |   |
|---|---|
| EST-2631 Rev 1   Basis of estimate |   |
| 1 | Scope follows Design Report DR-2631 Rev B and client specification KMEC-ROV-014. |
| 2 | Crew size for in-water work is four: supervisor, pilot, winch operator, data technician. |
| 3 | Outage work priced as one shift. Crew travels the day before rig-up. |
| 4 | Vehicle hull, frame and thrusters are Company assets and carry no charge to the project. |
| 5 | Purchased items are at quoted prices. Tether ships by ocean freight to meet the 9 September need date. |
| 6 | Alternatives in Design Report section 8 have not been priced here. Forwarder quoted \$11,400 for a 3,650 m reel by air, up to 2,000 kg gross, 3 to 4 days door to door. |
| 7 | No allowance for outage extension charges by the client. |
| 8 | Contingency is applied once, on direct cost. |

## Email\_KMEC\_site\_conditions\_2026-07-08.eml

[Open the file](inputs/Email_KMEC_site_conditions_2026-07-08.eml) · email, 2 KB

```
From: Douglas Brooks <dbrooks@kenaimountainselectric.coop>
To: Sharon Fisher <sfisher@chinitnasubsea.com>
Cc: Victoria Diaz <vdiaz@chinitnasubsea.com>, Liam Weaver <lweaver@chinitnasubsea.com>
Date: Wed, 08 Jul 2026 15:42:10 -0800
Subject: RE: KM-26-031 site conditions for September

Sharon,

Answers to your questions, in order.

1. Lake level. Snowpack was heavy and the second unit is out, so we are holding water. Operations expects the lake at about El. 1,196 on 22 September, a foot under the spillway crest.

2. Water temperature. Our string at the intake reads 39 F (4 C) at tunnel depth from late August to October. It moves by less than 2 F over that time. The water is very clean, with total dissolved solids under 60 mg/L.

3. Leakage. The shut-off valve passes a little. Our best guess is 3 to 4 cfs, towards the powerhouse. Nobody has measured it this year.

4. Surge shaft. The road to it is open and we can have the hatch off if you give us a week. There is a flat pad next to it, about 30 by 40 ft.

5. Outage. The window in the specification is firm. If you need extra hours under 6.2, tell me by 1 September. After this one we have nothing until May.

Regards,
Douglas Brooks, P.E.
Project Engineer
Kenai Mountains Electric Cooperative


On Tue, 7 Jul 2026 at 09:15, Sharon Fisher wrote:
> Douglas,
>
> Before we finish the operating plan, can you confirm:
> 1. expected lake level on the day
> 2. water temperature at tunnel depth
> 3. any flow through the tunnel with the valve closed
> 4. whether the surge shaft can be opened
> 5. whether the 21 hours is fixed
>
> Thank you,
> Sharon Fisher
> Project Manager, Chinitna Subsea Inspection, Inc.
```

## Email\_NUC\_order\_acknowledgement\_2026-07-10.eml

[Open the file](inputs/Email_NUC_order_acknowledgement_2026-07-10.eml) · email, 1 KB

```
From: Jack Goldberg <jgoldberg@narragansettumbilical.com>
To: Maxine Lockhart <mlockhart@chinitnasubsea.com>
Cc: Victoria Diaz <vdiaz@chinitnasubsea.com>
Date: Fri, 10 Jul 2026 13:05:47 -0400
Subject: PO 26-0894 acknowledgement, T-20S, 3,650 m

Maxine,

Thank you for PO 26-0894, dated 2 July. Our order number is SO-118852.

  Item      T-20S, 3,650 m, one continuous length
  Price     $27.40 per metre, $100,010.00 total
  Ex works  14 August 2026

Conductors are stranded and on the floor. Jacket extrusion starts on Monday 20 July. Please note how changes work from here:

- If you change or cancel in writing by 3:00 pm Alaska time on Friday 17 July, we charge 15 per cent of the PO value for restocking. That applies whether you cancel or move to another item on Q-61408.
- Once extrusion starts, the order cannot be changed or cancelled and is payable in full.

Victoria asked whether the other two tethers are still at the quoted prices. They are, until 31 July. We have foam compound in stock for one T-23F run of this length, so the 7 weeks holds if a signed change reaches us this week. The 16 AWG for T-26F has to be ordered from the mill, and 14 weeks is the best we can do. We have no way to expedite either one.

Best regards,
Jack Goldberg
Applications Engineering
Narragansett Umbilical & Cable Co.
```

## FR-2419\_Halibut\_Creek\_Field\_Report.docx

[Open the file](inputs/FR-2419_Halibut_Creek_Field_Report.docx) · Word document, 38 KB

| **Item**    | **Detail**                                                                                            |
|-------------|-------------------------------------------------------------------------------------------------------|
| Work dates  | 8 to 10 October 2024                                                                                  |
| Prepared by | Liam Weaver, 21 October 2024                                                                          |
| Tunnel      | Straight, level, 8 ft diameter, cast-in-place concrete lining, watered with fresh lake water, no flow |
| Vehicle     | CSI-5                                                                                                 |
| Tether      | Narragansett T-16S, 16.0 mm, solid polyurethane jacket                                                |

#### 1. Summary

The team inspected 1,860 m of tunnel in one day. Coverage was complete. The vehicle was slow near the far end and was run at full thruster power for the last 200 m. Recovery was normal.

#### 2. Tether tension during recovery

A load cell was fitted at the shaft-bottom sheave for this job, on the tunnel side. With the vehicle drifting on zero thrust, the winch was run at two steady speeds at each distance. Readings were taken once the needle settled. They include the drag of the vehicle itself. The figures were passed to engineering and have not been reduced.

| **Tether in tunnel, m** | **Tension at 0.10 m/s, N** | **Tension at 0.30 m/s, N** | **Breakaway from rest, N** |
|-------------------------|----------------------------|----------------------------|----------------------------|
| 300                     | 11                         | 36                         | 11                         |
| 600                     | 20                         | 53                         | 20                         |
| 900                     | 29                         | 69                         | 29                         |
| 1,200                   | 39                         | 84                         | 38                         |
| 1,500                   | 47                         | 102                        | 49                         |
| 1,800                   | 55                         | 119                        | 59                         |

Cell accuracy is 2 N. A 100 m sample of the tether was weighed under water in the shop tank before the job. It weighed 0.69 kg submerged (fresh water, 10 C).

#### 3. Observations

- The tether lay on the invert over its full length. On recovery the jacket was scuffed along one side for most of the run.

- Outbound video was clear. Return video was poor because the vehicle and tether had stirred up silt on the way out. Sonar was not affected.

- The invert was bare concrete with a light film of silt, under 5 mm.

- Payout count and measured length agreed within 1 m outbound and 2 m inbound.

## KMEC-ROV-014\_Technical\_Specification.pdf

[Open the file](inputs/KMEC-ROV-014_Technical_Specification.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
KMEC-ROV-014
Placer Fork Hydroelectric Project
Page 1
KENAI MOUNTAINS ELECTRIC COOPERATIVE
Technical Specification KMEC-ROV-014
Watered Inspection of the Placer Fork Power Tunnel by Remotely Operated Vehicle
Contract KM-26-031. Issued 14 May 2026. Owner's engineer: Douglas Brooks.
1. Scope
1.1 The Contractor shall inspect the full length of the power tunnel from the gate shaft, Sta 2+10, to the
upstream face of the rock trap, Sta 112+10, and shall report the condition of the concrete lining, the invert
and the rock trap.
1.2 Partial coverage will not be accepted as completion. If coverage falls short, the Contractor shall return
in the next scheduled outage at its own cost.
2. Reference drawings
2.1 PF-C-201, Plan and Profile. PF-C-202, Shaft and Tunnel Sections. Both are as-built. The Contractor
shall satisfy itself that its equipment passes every opening it intends to use.
3. Site conditions
3.1 The tunnel shall remain watered throughout. The intake gate will be open and the turbine shut-off
valve closed and locked. Dewatering is not permitted because of external groundwater load on the lining.
3.2 Water is fresh lake water. Conditions at the time of work will be advised by the Owner's engineer.
3.3 Access is by the gate shaft. The surge shaft hatch can be opened on request with seven days' notice.
3.4 The gatehouse has a 5 ton monorail hoist and a roll-up door 10 ft wide by 10 ft high.
4. Inspection requirements
4.1 Continuous video of the crown, both walls and the invert, recorded on at least one pass.
4.2 Full-circumference sonar profiles at a spacing of not more than 6 in along the tunnel. The complete
profile set shall be recorded in one continuous pass. That pass may be in either direction of travel. Profiles
from separate passes shall not be interleaved to meet the spacing.
4.3 Reported radius at any point shall be within 1.0 in of true radius at 95 per cent confidence. The Owner
will use the profiles to estimate lining loss and sediment volume.
4.4 Not less than 45 minutes shall be spent at the rock trap.
4.5 Reported stationing shall be within 5 ft. The three bends are surveyed and may be used as references.
5. Foreign material exclusion
5.1 Every item that enters the tunnel shall be listed and shall be accounted for at exit.
5.2 Nothing shall be clipped, taped, strapped or otherwise attached to the tether below the gatehouse deck.
This includes floats, weights and markers. In 2009 a lost tether float was recovered from a wicket gate.
5.3 Vehicle fasteners shall be captive or wire-locked.

--- page 2 of 2 ---
KMEC-ROV-014
Placer Fork Hydroelectric Project
Page 2
6. Outage window
6.1 The window is 21 hours, from 05:00 on Tuesday 22 September 2026 to 02:00 on Wednesday 23
September 2026. It runs from release of the clearance to the Contractor until all equipment is clear of the
gate shaft.
6.2 The window may be lengthened by up to six hours at $9,800 for each hour or part of an hour, charged
to the Contractor. A request must reach the Owner's engineer at least 21 days before the outage.
6.3 The next scheduled outage is in May 2027.
7. Safety
7.1 Contractor personnel shall not be on duty for more than 14 hours in any 24-hour period at this site.
Rig-up, in-water work and rig-down all count as duty.
7.2 Work near the open shaft requires fall protection. The Owner will provide a standby rescue team.
7.3 Electrical equipment over 50 V used at the shaft shall be fed from an isolated supply with a line
insulation monitor that trips on fault.
8. Submittals
8.1 Operating plan, 14 days before the outage. Equipment list for foreign material control, seven days
before. Draft report, 30 days after.
```

## NUC\_Quotation\_Q-61408\_Tether.pdf

[Open the file](inputs/NUC_Quotation_Q-61408_Tether.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
Narragansett Umbilical & Cable Co.   Q-61408
Quotation and data sheet
Page 1
Narragansett Umbilical & Cable Co.
Quonset Point, Rhode Island
Quotation Q-61408
To
Chinitna Subsea Inspection, Inc., Anchorage, AK. Attn: Maxine Lockhart, Purchasing
Date
24 June 2026
Valid to
31 July 2026
Terms
Net 30. Ex works Quonset Point. Freight by buyer.
Contact
Jack Goldberg, Applications Engineering
Item
Description
Unit
Price, USD
Lead time after order or
change
1
Tether T-20S, seawater series
per metre
27.40
4 weeks
2
Tether T-23F, freshwater foam series
per metre
34.80
7 weeks
3
Tether T-26F, freshwater foam series, heavy
conductor
per metre
46.10
14 weeks
4
Termination and potting kit, any T series
each
3,150.00
with tether
Length tolerance is zero to plus 1 per cent, with no charge for overlength. Minimum order is 1,000 m. Supplied
in one continuous length on a steel shipping reel.
Lead times count from a signed order or signed change order and run to ex works.

--- page 2 of 2 ---
Narragansett Umbilical & Cable Co.   Q-61408
Quotation and data sheet
Page 2
T series data sheet
Property
T-20S
T-23F
T-26F
Outside diameter, mm
20.0
23.0
26.0
Mass in air, kg/km
322.0
415.5
530.9
Buoyancy
neutral (sea water,
1,025 kg/m3)
neutral (fresh water,
1,000 kg/m3)
neutral (fresh water,
1,000 kg/m3)
Jacket
solid polyurethane
syntactic foam under
polyurethane
syntactic foam under
polyurethane
Power conductors
4 x 18 AWG
4 x 18 AWG
4 x 16 AWG
Conductor resistance at 20 C, ohm/km
each
21.4
21.4
13.5
Insulation rating, VDC
1,000
1,000
1,000
Conductor rating in free air, A each
7.5
7.5
11
Optical fibres
2 single-mode
2 single-mode
2 single-mode
Strength member
aramid braid
aramid braid
aramid braid
Breaking strength, N
22,250
22,250
22,250
Safe working load, N
4,450
4,450
4,450
Minimum bend diameter, dynamic, mm
700
800
900
Maximum working depth, m
300
75
75
Temperature range
-20 to +60 C
-20 to +60 C
-20 to +60 C
Coefficient of friction of the polyurethane jacket on wet steel, typical: 0.20. Other surfaces not tested.
Mass is nominal. Jacket colour is safety yellow. Printed length marks at 1 m.
```

## PF-C-201\_202\_Tunnel\_Drawings.pdf

[Open the file](inputs/PF-C-201_202_Tunnel_Drawings.pdf) · PDF, 50 KB

```
--- page 1 of 2 ---
KENAI MOUNTAINS ELECTRIC COOPERATIVE
PLACER FORK HYDROELECTRIC PROJECT
POWER TUNNEL PLAN AND PROFILE
DRAWING
PF-C-201
REVISION
4  AS-BUILT
DATE
11 OCT 1991
SCALE
AS NOTED
PLAN
1 IN = 1,000 FT
10+00
20+00
30+00
40+00
50+00
60+00
70+00
80+00
90+00
100+00
110+00
GATE SHAFT
STA 2+10
PI-1  STA 18+40
21°30' RT
PI-2  STA 74+60
38°00' LT
SURGE SHAFT
STA 88+00
PI-3  STA 97+20
47°30' RT
ROCK TRAP, U/S FACE
STA 112+10
GRANITE LAKE
INTAKE STA 0+00
TO POWERHOUSE
N
ALIGNMENT DATA
POINT
STATION
DEFLECTION
RADIUS, FT
TANGENT, FT
PI-1
18+40
21°30' RT
150
28.5
PI-2
74+60
38°00' LT
150
51.6
PI-3
97+20
47°30' RT
150
66.0
PROFILE
HORIZ 1 IN = 1,000 FT.  VERT 1 IN = 100 FT
960
1,000
1,040
1,080
1,120
1,160
1,200
1,240
0+00
10+00
20+00
30+00
40+00
50+00
60+00
70+00
80+00
90+00
100+00
110+00
ELEVATION, FT
NORMAL MAX POOL EL 1,180.0
SPILLWAY CREST EL 1,197.0
GATE SHAFT.  DECK EL 1,210.0.  INVERT EL 1,010.0
SURGE SHAFT
STA 88+00. SEE PF-C-202
TOP EL 1,222.0
9'-0" DIA CONCRETE-LINED TUNNEL.  GRADE -0.25%
ROCK TRAP, STA 112+10
INVERT EL 982.5
NOTES
1. STATIONS ARE ALONG TUNNEL CENTRELINE, IN FEET.
2. ELEVATIONS ARE PROJECT DATUM, IN FEET, AT TUNNEL INVERT UNLESS NOTED.
3. LINING IS CAST-IN-PLACE CONCRETE, STEEL-FORMED, THROUGHOUT.
4. BENDS ARE HORIZONTAL CIRCULAR CURVES OF 150 FT RADIUS.

--- page 2 of 2 ---
KENAI MOUNTAINS ELECTRIC COOPERATIVE
PLACER FORK HYDROELECTRIC PROJECT
SHAFT AND TUNNEL SECTIONS
DRAWING
PF-C-202
REVISION
4  AS-BUILT
DATE
11 OCT 1991
SCALE
NONE
SECTION A.  GATE SHAFT, STA 2+10
GATEHOUSE
5 TON MONORAIL
12'-0" DIA CLEAR
DECK EL 1,210.0
INVERT EL 1,010.0
9'-0"
GATE, RAISED
SECTION B.  SURGE SHAFT, STA 88+00
STEEL HATCH 8'-0" x 8'-0"
TOP EL 1,222.0
12'-0" DIA
9'-0"
THROTTLE ORIFICE
2'-0" CLEAR DIA
STEEL LINED, EMBEDDED
IN 3'-0" CONCRETE PLUG
INVERT EL 988.5
SECTION C.  TYPICAL TUNNEL
9'-0" FINISHED DIAMETER
12 IN MIN LINING
ROCK BOLTS AND DRAINS NOT SHOWN
NOTES
1. CONCRETE f'c = 4,000 PSI.
2. DIMENSIONS SHOWN ARE CLEAR OPENINGS AS BUILT.
3. SEE PF-C-201 FOR STATIONS AND GRADE.
```

## TR-2609\_Thrust\_and\_Drag\_Test.pdf

[Open the file](inputs/TR-2609_Thrust_and_Drag_Test.pdf) · PDF, 41 KB

```
Chinitna Subsea Inspection, Inc.   TR-2609
CSI-7 test report
Page 1
Test Report TR-2609
CSI-7 bollard thrust and tow drag
Test dates
28 and 29 April 2026
Place
Chinitna wet test tank, Anchorage. Fresh water, 11 C.
Tested by
Liam Weaver
Witness
Victoria Diaz
1. Bollard thrust
The vehicle was tied to a load cell at mid-depth. It was fed from the shop 300 V bus through a 15 m test lead,
with the converter out of circuit. Power was measured at the thruster bus and does not include hotel load. All
four horizontal thrusters ran together. Readings are steady values after 30 s.
Thruster bus power, W
Forward thrust, N
Bus voltage, V
250
63
300
500
100
300
750
132
300
1,000
159
300
1,250
184
300
1,500
209
300
1,750
234
300
2,000
255
300
2,250
276
300
2,500
294
300
2,650
307
300
The points fit thrust = 1.60 x power2/3 (N, W) within 2 N. The set was not run above 2,650 W, which is the
drive rating.
2. Tow drag
Speed, m/s
Drag, N
Drag coefficient on 0.48 m2
0.20
10.6
1.10
0.30
23.8
1.10
0.40
42.2
1.10
0.50
66.0
1.10
Drag was measured with the tether stub removed.
3. Pressure
Vehicle housings were proof tested to 375 m on 6 March 2026, certificate PT-0331. Rated depth is 300 m.
```
