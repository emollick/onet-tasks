# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2618\_Field\_Survey\_24Jun2026.pdf

[Open the file](inputs/2618_Field_Survey_24Jun2026.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Moshassuck Process Equipment, Inc.    Form FS-2 Field Survey Record
FS-2 Rev 3
Page 1
Field Survey Record
Job
2618, Line 4
Site
Olneyville Silver & Plate, Bldg 3, plating room
Date
24 June 2026, 7:30 to 10:15 am
Surveyed by
Joshua Crabtree
With
Delia Hansen, OSP electrical
Meter
True-rms DMM no. 14, cal. due 11/26
A. Supply at point of connection
Source
Bus duct BD-4, 800 A, overhead along
aisle
Plug
BP-4-7 position, empty, OSP will fit 200 A fusible
plug
Bars
3 bars and ground. No fourth bar
Transformer
T2, in vault 3B. Read through the door glass: 1500
kVA, 5.75 %Z, rest of plate painted over
Voltage readings, taken at load side of BP-4-5 (waste treatment plug, same duct), plug closed, waste pumps
running
A-B
B-C
C-A
A to ground
B to ground
C to ground
Rotation
481
479
480
480
0.6
479
A-B-C
Took the ground readings twice, duct housing and then building steel. Same both ways.
In both plugs that are open to view (BP-4-2, BP-4-5) the middle conductor has white tape at the lugs, others plain
black. No ground lamps or ground relay seen at the switchboard.
B. Panel location
Service aisle, north side of the line. Panel goes against the block partition between columns C4 and C5. See
sketch.
Columns C4 to C5, clear between
faces
84 in
Partition face to brick, at floor
56-1/4 in
Headroom under bus duct
9 ft 2 in
Partition face to brick, at 6 ft
height
56 in
Floor
Level, sealed concrete,
curb at line side only
Brick wall opposite
Bare brick, full height,
nothing mounted C4 to C5
Ambient at 10 am
86 F
Aisle access
Open both ends

--- page 2 of 2 ---
Moshassuck Process Equipment, Inc.    Form FS-2 Field Survey Record
FS-2 Rev 3
Page 2
Sketch, panel location, plan
EXTERIOR WALL, BRICK
BLOCK PARTITION, 6 in
C4
C5
CP-4 HERE
56 in
84 in clear
BUS DUCT BD-4 OVER
BP-4-7
PLATING ROOM, LINE 4 TANKS THIS SIDE
not to scale
C. Other observations
1. Sensors are already on the hoist. It is stored on site under cover. Took the tag numbers for George Huang at
Danforth, who is sending the data sheet.
2. Roof: both fans and the scrubber are set. No disconnects at the fans yet. Delia says her crew will fit them, along
with the rest of the field wiring.
3. Conduit sleeves: two 3 in and four 2 in through the partition at 8 ft, next to C5. Free.
4. Gates at each end of the hoist run are hung, switch brackets welded, no switches yet.
5. Aisle is washed down every shift. Floor was wet. The panel needs to stand on a leg kit or plinth.
Signed: J. Crabtree, 24 Jun 2026
```

## 2618\_Functional\_Description\_RevC.docx

[Open the file](inputs/2618_Functional_Description_RevC.docx) · Word document, 38 KB

Automatic rack plating line, copper strike, silver and gold. Moshassuck job 2618, Olneyville Silver & Plate Company purchase order 46-1177. Revision C, 18 June 2026. Written by J. Fowler. Accepted for Olneyville by J. Lane, 22 June 2026.

#### 1. Line

One hoist carries racks of work through fourteen stations in a straight line. One control panel, CP-4, feeds and controls the whole line. Supply is from a bus plug on duct BD-4.

| **Station** | **Process**         | **Solution**                                     | **Temp.** | **Electrical equipment**                   |
|-------------|---------------------|--------------------------------------------------|-----------|--------------------------------------------|
| T1          | Load                |                                                  |           | PE-1, ES-2                                 |
| T2          | Electroclean        | Caustic, 8 oz/gal                                | 150 F     | HT-2, RC-2, LSL-2, TSH-2, TE-2             |
| T3          | Rinse, air agitated | Water                                            |           | AB-1                                       |
| T4          | Acid dip            | Sulfuric acid, 10 %                              | Ambient   |                                            |
| T5          | Rinse               | Water                                            |           |                                            |
| T6          | Copper strike       | Copper cyanide, free cyanide 1.5 oz/gal          | 130 F     | HT-6, RC-6, FP-6, LSL-6, TSH-6, TE-6       |
| T7          | Rinse               | Water                                            |           |                                            |
| T8          | Silver plate        | Potassium silver cyanide, free cyanide 12 oz/gal | Ambient   | RC-8, FP-8                                 |
| T9          | Spray rinse         | Water                                            |           | SV-9                                       |
| T10         | Gold flash          | Potassium gold cyanide, acid citrate, pH 4.5     | 120 F     | HT-10, RC-10, FP-10, LSL-10, TSH-10, TE-10 |
| T11         | Rinse               | Water                                            |           |                                            |
| T12         | Hot rinse           | Deionized water                                  | 160 F     | HT-12, LSL-12, TSH-12, TE-12               |
| T13         | Dryer               | Air                                              | 180 F     | DB-13, HT-13, TSH-13, TE-13                |
| T14         | Unload              |                                                  |           | PE-2, ES-3                                 |

#### 2. Exhaust and scrubber

EF-1 draws from lip hoods on T6, T8 and T10 through a packed scrubber. EF-2 draws from T2, T4 and T12 in a separate duct. SP-1 recirculates the scrubber liquor.

EF-1, EF-2 and SP-1 are each started and stopped by an OFF-ON selector switch on the panel door. They do not pass through the PLC, which only monitors them. After an interruption of supply they restart on their own.

AFS-1 and AFS-2 close when airflow is proven in each duct. If either opens for more than 10 seconds, or the HCN detector GD-1 alarms, relay CR-V drops out and opens the contactors of all five heaters and all four rectifiers. This circuit is hard wired. The PLC sounds the horn, lets the hoist finish the transfer in hand and parks it.

#### 3. Hoist

Lift is by motor M-L on drive U-L, travel by M-T on drive U-T. The PLC commands direction and two speeds by discrete signals. ZS-1 gives travel home, ZS-2 and ZS-3 count stations, ZS-4 to ZS-6 give lift position. LS-7 and LS-8 are overtravel limits: one contact of each goes to the PLC and the other is wired in series with the drive command for the direction concerned (lift up, travel forward).

The lift brake is released in normal running by relay RO1 of drive U-L, through contactor K-BR. Whenever the hoist is stopped by a safety function it stops at once and holds its load.

#### 4. Heaters and rectifiers

The PLC controls each tank heater from its RTD. Each heater contactor coil is in series with its high limit and, for T2, T6, T10 and T12, its level switch. The dryer heater runs only with K-DB13 closed. Rectifier current is set at the rectifier; the PLC switches the rectifier supply contactor.

#### 5. Safety functions

5.1 Emergency stop. ES-1 to ES-4, PC-1 and PC-2 act on safety relay SR-1. Operation of any device removes power from all motors, heaters and rectifiers as required by ESP-104 clause 6.3. Stop category 0. Reset at PB-R on the panel door.

5.2 Hoist gates. GS-1 and GS-2 act on safety relay SR-2. Opening a gate stops both hoist motions, stop category 0. Heating, plating current, pumps and everything else continue, so that work in the tanks is not lost. Reset at PB-R when the gates are closed.

5.3 Both functions are Category 3, PL d, with contactors or drive safe torque off as the final elements.

#### 6. Operator controls

SS-1 AUTO-OFF-MANUAL, PB-1 START, PB-2 STOP and PB-3 ACKNOWLEDGE on the panel door go to the PLC. Beacon and horn stand on top of the panel. An operator screen is not part of this contract.

#### 7. Revision record

| **Rev** | **Date**    | **Change**                                                                  |
|---------|-------------|-----------------------------------------------------------------------------|
| A       | 14 Apr 2026 | First issue                                                                 |
| B       | 20 May 2026 | Gold tank heater added. Hoist gates separated from emergency stop           |
| C       | 18 Jun 2026 | Ventilation interlock added at request of L. Morgan. Fans taken off the PLC |

## 2618\_Load\_Component\_IO\_Schedule.xlsx

[Open the file](inputs/2618_Load_Component_IO_Schedule.xlsx) · Excel workbook, 16 KB

**Sheet: Loads**

| LOAD SCHEDULE, CP-4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job 2618, Olneyville Silver &amp; Plate, Line 4. Prepared J. Fowler. Last saved 30 Jun 2026. Preliminary, for drawing. |   |   |   |   |   |   |   |
| Tag | Load | Location | Type | Rating | Nameplate A at 480 V (460 V motors) | Motor FLC, NEC Table 430.250 | Branch conductor, Cu 75 C |
| EF-1 | Exhaust fan, cyanide side (T6, T8, T10) | Roof, above bay C3-C4 | Motor | 10 HP | 12.6 | 14 | #12 |
| EF-2 | Exhaust fan, acid and alkaline side (T2, T4, T12) | Roof, above bay C5-C6 | Motor | 7.5 HP | 9.9 | 11 | #14 |
| SP-1 | Scrubber recirculation pump, serves EF-1 duct | Roof, at scrubber | Motor | 3 HP | 4.2 | 4.8 | #14 |
| AB-1 | Air agitation blower | Under T3 | Motor | 3 HP | 4.2 | 4.8 | #14 |
| FP-6 | Filter pump, copper strike | Behind T6 | Motor | 1 HP | 1.8 | 2.1 | #14 |
| FP-8 | Filter pump, silver plate | Behind T8 | Motor | 1 HP | 1.8 | 2.1 | #14 |
| FP-10 | Filter pump, gold flash | Behind T10 | Motor | 1 HP | 1.8 | 2.1 | #14 |
| DB-13 | Dryer blower | T13 | Motor | 2 HP | 3.1 | 3.4 | #14 |
| M-L | Hoist lift motor, from drive U-L | Hoist carriage | Motor on drive | 5 HP | 6.9 | 7.6 | #14 |
| M-T | Hoist travel motor, from drive U-T | Hoist carriage | Motor on drive | 1.5 HP | 2.7 | 3 | #14 |
| HT-2 | Immersion heater, electroclean | T2 | Heater, 3 ph | 15 kW | 18 |   | #10 |
| HT-6 | Immersion heater, copper strike | T6 | Heater, 3 ph | 9 kW | 10.8 |   | #14 |
| HT-10 | Immersion heater, gold flash | T10 | Heater, 3 ph | 6 kW | 7.2 |   | #14 |
| HT-12 | Immersion heater, hot rinse | T12 | Heater, 3 ph | 9 kW | 10.8 |   | #14 |
| HT-13 | Dryer heater | T13 | Heater, 3 ph | 9 kW | 10.8 |   | #14 |
| RC-2 | Rectifier, electroclean | Partition, at T2 | Rectifier, 3 ph | 12 kVA | 14.4 |   | #12 |
| RC-6 | Rectifier, copper strike | Partition, at T6 | Rectifier, 3 ph | 6 kVA | 7.2 |   | #14 |
| RC-8 | Rectifier, silver plate | Partition, at T8 | Rectifier, 3 ph | 9 kVA | 10.8 |   | #14 |
| RC-10 | Rectifier, gold flash | Partition, at T10 | Rectifier, 3 ph | 3 kVA | 3.6 |   | #14 |
| BR-L | Lift brake, through rectifier BR-480 | Hoist carriage | Brake, 1 ph | 60 W | 0.3 |   | #14 |
| CPT1 | Control transformer, 480-120 V | CP-4 | Transformer, 1 ph | 2 kVA | 4.2 |   | #14 |
| Drive input currents: U-L 9.0 A, U-T 3.7 A (AC-310 data). |   |   |   |   |   |   |   |
| Sum of currents at full load 155 A. Feeder minimum ampacity with 125 % of heaters and rectifiers and 25 % of largest motor: 182 A. |   |   |   |   |   |   |   |
| Feeder: 3 #3/0 Cu THWN-2 + #6 Cu ground, from bus plug BP-4-7. Main 200 A. |   |   |   |   |   |   |   |

**Sheet: Components**

| COMPONENT SCHEDULE, CP-4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 2618, Olneyville Silver &amp; Plate, Line 4. Prepared J. Fowler. Last saved 30 Jun 2026. Preliminary, for drawing. |   |   |   |   |   |
| Tag | Qty | Description | Catalog No. | Load | Note |
| DS1 | 1 | Flange disconnect, 200 A, Class J fused, 3 pole | FD-200J | Main |   |
| FU1 | 3 | Fuse, 200 A Class J time delay | KJ-200 | Main |   |
| SPD1 | 1 | Surge protector | SP-480Y | Panel | ESP-104 4.6 |
| PDB1, PDB2 | 2 | Distribution block, 3 pole | PDB-200 | Main | One each side of KM1/KM2 if needed |
| KM1, KM2 | 2 | Master contactor, 24 VDC coil | C-150-24D | E-stop | As D-2544 |
| Q-EF1 | 1 | Manual motor protector | MP-25-16 | EF-1 | 65 kA at 480 |
| Q-EF2 | 1 | Manual motor protector | MP-25-16 | EF-2 | Same |
| Q-SP1 | 1 | Manual motor protector | MP-25-06 | SP-1 | Same |
| Q-AB1 | 1 | Manual motor protector | MP-25-06 | AB-1 | Same |
| Q-FP6 | 1 | Manual motor protector | MP-25-02 | FP-6 | Same |
| Q-FP8 | 1 | Manual motor protector | MP-25-02 | FP-8 | Same |
| Q-FP10 | 1 | Manual motor protector | MP-25-02 | FP-10 | Same |
| Q-DB13 | 1 | Manual motor protector | MP-25-04 | DB-13 | Same |
| Q-UL | 1 | Manual motor protector, drive input | MP-25-16 | U-L | Same |
| Q-UT | 1 | Manual motor protector, drive input | MP-25-04 | U-T | Same |
| CB-HT2 | 1 | Circuit breaker, 3 pole | MB-3-25 | HT-2 | 14 kA. OK, 200 A Class J main lets through under 10 kA |
| CB-HT6 | 1 | Circuit breaker, 3 pole | MB-3-15 | HT-6 | As CB-HT2 |
| CB-HT10 | 1 | Circuit breaker, 3 pole | MB-3-10 | HT-10 | As CB-HT2 |
| CB-HT12 | 1 | Circuit breaker, 3 pole | MB-3-15 | HT-12 | As CB-HT2 |
| CB-HT13 | 1 | Circuit breaker, 3 pole | MB-3-15 | HT-13 | As CB-HT2 |
| CB-RC2 | 1 | Circuit breaker, 3 pole | MB-3-20 | RC-2 | As CB-HT2 |
| CB-RC6 | 1 | Circuit breaker, 3 pole | MB-3-10 | RC-6 | As CB-HT2 |
| CB-RC8 | 1 | Circuit breaker, 3 pole | MB-3-15 | RC-8 | As CB-HT2 |
| CB-RC10 | 1 | Circuit breaker, 3 pole | MB-3-10 | RC-10 | As CB-HT2 |
| CB-BR | 1 | Circuit breaker, 2 pole | MB-2-10 | BR-L | As CB-HT2 |
| CB-CPT | 1 | Circuit breaker, 2 pole | MB-2-10 | CPT1 | As CB-HT2 |
| K-EF1 | 1 | Contactor, 24 VDC coil | C-18-24D | EF-1 |   |
| K-EF2 | 1 | Contactor, 24 VDC coil | C-12-24D | EF-2 |   |
| K-SP1 | 1 | Contactor, 24 VDC coil | C-09-24D | SP-1 |   |
| K-AB1 | 1 | Contactor, 24 VDC coil | C-09-24D | AB-1 |   |
| K-FP6 | 1 | Contactor, 24 VDC coil | C-09-24D | FP-6 |   |
| K-FP8 | 1 | Contactor, 24 VDC coil | C-09-24D | FP-8 |   |
| K-FP10 | 1 | Contactor, 24 VDC coil | C-09-24D | FP-10 |   |
| K-DB13 | 1 | Contactor, 24 VDC coil | C-09-24D | DB-13 |   |
| K-HT2 | 1 | Contactor, 24 VDC coil | C-09-24D | HT-2 |   |
| K-HT6 | 1 | Contactor, 24 VDC coil | C-09-24D | HT-6 |   |
| K-HT10 | 1 | Contactor, 24 VDC coil | C-09-24D | HT-10 |   |
| K-HT12 | 1 | Contactor, 24 VDC coil | C-09-24D | HT-12 |   |
| K-HT13 | 1 | Contactor, 24 VDC coil | C-09-24D | HT-13 |   |
| K-RC2 | 1 | Contactor, 24 VDC coil | C-12-24D | RC-2 |   |
| K-RC6 | 1 | Contactor, 24 VDC coil | C-09-24D | RC-6 |   |
| K-RC8 | 1 | Contactor, 24 VDC coil | C-09-24D | RC-8 |   |
| K-RC10 | 1 | Contactor, 24 VDC coil | C-09-24D | RC-10 |   |
| K-BR | 1 | Contactor, 24 VDC coil, brake release | C-09-24D | BR-L | From drive U-L relay RO1. In AC feed to BR-480 |
| U-L | 1 | Drive, 5 HP, 480 V | AC-310-05 | M-L | STO wired to safety relay |
| U-T | 1 | Drive, 1.5 HP, 480 V | AC-310-02 | M-T | STO wired to safety relay |
| CPT1 | 1 | Control transformer 2 kVA | CT-2000 | Control | X2 grounded |
| FU2 | 1 | Secondary fuse 20 A | KM-20 | CPT1 |   |
| PSU1 | 1 | Power supply 24 VDC, 20 A | PS-24-20 | Control |   |
| SR-1 | 1 | Safety relay, emergency stop | SR-31 |   |   |
| SR-2 | 1 | Safety relay, hoist gates | SR-31 |   |   |
| SX-1 | 1 | Safety contact expander | SX-41 |   | If needed |
| CR-V, TD-V | 1 ea | Ventilation healthy relay and 10 s off-delay timer | RL-4, RT-10 |   |   |
| PLC | 1 | CPU | PX-100 |   |   |
| PLC IN | 4 | Input module, 16 point 24 VDC | PX-IM16 |   | Slots 1 to 4 |
| PLC OUT | 2 | Output module, 16 point 24 VDC | PX-OM16 |   | Slots 5 and 6 |
| PLC RTD | 1 | RTD module, 6 channel | PX-RTD6 |   | Slot 7. TE-2, 6, 10, 12, 13 |

… (2 more rows in the original file)

**Sheet: IO**

| PLC I/O LIST, CP-4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 2618, Olneyville Silver &amp; Plate, Line 4. Prepared J. Fowler. Last saved 30 Jun 2026. Preliminary, for drawing. |   |   |   |   |   |
| Address | Type | Signal | Device | Where | Signal type |
| I:1/00 | DI | E-stop circuit healthy | SR-1 aux | Panel | Contact |
| I:1/01 | DI | Gate circuit healthy | SR-2 aux | Panel | Contact |
| I:1/02 | DI | Master contactors closed | KM1, KM2 aux | Panel | Contact |
| I:1/03 | DI | Auto selected | SS-1 | Door | Contact |
| I:1/04 | DI | Manual selected | SS-1 | Door | Contact |
| I:1/05 | DI | Cycle start | PB-1 | Door | Contact |
| I:1/06 | DI | Cycle stop | PB-2 | Door | Contact, NC |
| I:1/07 | DI | Alarm acknowledge | PB-3 | Door | Contact |
| I:1/08 | DI | EF-1 running | K-EF1 aux | Panel | Contact |
| I:1/09 | DI | EF-1 overload | EF-1 OL | Panel | Contact, NC |
| I:1/10 | DI | EF-2 running | K-EF2 aux | Panel | Contact |
| I:1/11 | DI | EF-2 overload | EF-2 OL | Panel | Contact, NC |
| I:1/12 | DI | SP-1 running | K-SP1 aux | Panel | Contact |
| I:1/13 | DI | SP-1 overload | SP-1 OL | Panel | Contact, NC |
| I:1/14 | DI | EF-1 airflow proven | AFS-1 | Field | Contact |
| I:1/15 | DI | EF-2 airflow proven | AFS-2 | Field | Contact |
| I:2/00 | DI | Ventilation healthy | CR-V | Panel | Contact |
| I:2/01 | DI | AB-1 overload | AB-1 OL | Panel | Contact, NC |
| I:2/02 | DI | FP-6 overload | FP-6 OL | Panel | Contact, NC |
| I:2/03 | DI | FP-8 overload | FP-8 OL | Panel | Contact, NC |
| I:2/04 | DI | FP-10 overload | FP-10 OL | Panel | Contact, NC |
| I:2/05 | DI | DB-13 overload | DB-13 OL | Panel | Contact, NC |
| I:2/06 | DI | Lift drive fault | U-L RO2 | Panel | Contact, NC |
| I:2/07 | DI | Travel drive fault | U-T RO2 | Panel | Contact, NC |
| I:2/08 | DI | Lift brake release commanded | K-BR aux | Panel | Contact |
| I:2/09 | DI | Rack present, load station | PE-1 | Field | Photo-eye PH-30P |
| I:2/10 | DI | Travel home | ZS-1 | Hoist | 3-wire prox, with hoist |
| I:2/11 | DI | Station count A | ZS-2 | Hoist | 3-wire prox, with hoist |
| I:2/12 | DI | Station count B | ZS-3 | Hoist | 3-wire prox, with hoist |
| I:2/13 | DI | Lift up | ZS-4 | Hoist | 3-wire prox, with hoist |
| I:2/14 | DI | Lift down | ZS-5 | Hoist | 3-wire prox, with hoist |
| I:2/15 | DI | Lift slow-down | ZS-6 | Hoist | 3-wire prox, with hoist |
| I:3/00 | DI | Rack present, unload station | PE-2 | Field | Photo-eye PH-30P |
| I:3/01 | DI | Lift top overtravel | LS-7 | Hoist | Contact, NC |
| I:3/02 | DI | Travel end overtravel | LS-8 | Hoist | Contact, NC |
| I:3/03 | DI | T2 level OK | LSL-2 | Field | Contact |
| I:3/04 | DI | T6 level OK | LSL-6 | Field | Contact |
| I:3/05 | DI | T10 level OK | LSL-10 | Field | Contact |
| I:3/06 | DI | T12 level OK | LSL-12 | Field | Contact |
| I:3/07 | DI | HT-2 high limit | TSH-2 | Field | Contact, NC |
| I:3/08 | DI | HT-6 high limit | TSH-6 | Field | Contact, NC |
| I:3/09 | DI | HT-10 high limit | TSH-10 | Field | Contact, NC |
| I:3/10 | DI | HT-12 high limit | TSH-12 | Field | Contact, NC |
| I:3/11 | DI | HT-13 high limit | TSH-13 | Field | Contact, NC |
| I:3/12 | DI | RC-2 fault | RC-2 | Field | Contact, NC |
| I:3/13 | DI | RC-6 fault | RC-6 | Field | Contact, NC |
| I:3/14 | DI | RC-8 fault | RC-8 | Field | Contact, NC |
| I:3/15 | DI | RC-10 fault | RC-10 | Field | Contact, NC |
| I:4/00 | DI | HCN alarm | GD-1 relay 1 | Field | Contact, opens on alarm |
| I:4/01 | DI | HCN detector fault | GD-1 relay 2 | Field | Contact, opens on fault |
| O:5/00 | DO | Agitation blower | K-AB1 | Panel | 24 VDC sourcing |
| O:5/01 | DO | Filter pump 6 | K-FP6 | Panel | 24 VDC sourcing |
| O:5/02 | DO | Filter pump 8 | K-FP8 | Panel | 24 VDC sourcing |
| O:5/03 | DO | Filter pump 10 | K-FP10 | Panel | 24 VDC sourcing |
| O:5/04 | DO | Dryer blower | K-DB13 | Panel | 24 VDC sourcing |
| O:5/05 | DO | Heater T2 | K-HT2 | Panel | 24 VDC sourcing |
| O:5/06 | DO | Heater T6 | K-HT6 | Panel | 24 VDC sourcing |

… (21 more rows in the original file)

**Sheet: Field devices**

| FIELD DEVICES, LINE 4 |   |   |   |
|---|---|---|---|
| Job 2618, Olneyville Silver &amp; Plate, Line 4. Prepared J. Fowler. Last saved 30 Jun 2026. Preliminary, for drawing. |   |   |   |
| Tag | Device | Location | Field wiring |
| ES-1 | Emergency stop pushbutton, 2 NC | CP-4 door | Panel |
| ES-2 | Emergency stop pushbutton, 2 NC | Load station T1 | 4 #16 |
| ES-3 | Emergency stop pushbutton, 2 NC | Unload station T14 | 4 #16 |
| ES-4 | Emergency stop pushbutton, 2 NC | Hoist maintenance pendant | 4 #16, in festoon |
| PC-1 | Pull cord switch, 2 NC | Operator side, full length of line | 4 #16 |
| PC-2 | Pull cord switch, 2 NC | Aisle side, full length of line | 4 #16 |
| GS-1 | Gate switch, 2 NC, positive opening | Hoist gate, T1 end | 4 #16 |
| GS-2 | Gate switch, 2 NC, positive opening | Hoist gate, T14 end | 4 #16 |
| AFS-1 | Airflow switch, 1 NO + 1 NO | EF-1 duct, roof | 4 #16 |
| AFS-2 | Airflow switch, 1 NO + 1 NO | EF-2 duct, roof | 4 #16 |
| GD-1 | HCN detector, 2 relays, 2 contacts each, 24 VDC supply | Aisle at T8 | 10 #16 |
| LSL-2, 6, 10, 12 | Level switch, 2 contacts, closed at safe level | Each heated tank | 4 #16 each |
| TSH-2, 6, 10, 12, 13 | High limit, 2 NC, manual reset | Each heater | 4 #16 each |
| TE-2, 6, 10, 12, 13 | RTD Pt100, 3 wire | Each heated tank and dryer | 3 #18 shielded each |
| PE-1, PE-2 | Photo-eye PH-30P, 10-30 VDC | T1 and T14 | 3 #18 each |
| ZS-1 to ZS-6 | Proximity sensors, with hoist | Hoist carriage | Festoon, see hoist data |
| LS-7, LS-8 | Overtravel switches, 2 NC | Hoist carriage and rail end | 4 #16 each |
| RC-2, 6, 8, 10 | Rectifier fault contact | Each rectifier | 2 #16 each |
| SV-9 | Solenoid valve, 24 VDC, 8 W | T9 | 2 #16 |
| M-L, M-T | Hoist motors | Hoist carriage | 3 #14 + G shielded VFD cable each, festoon |
| BR-L | Brake rectifier BR-480 | M-L terminal box | See hoist data |

## B3-P-014\_Plating\_Room\_Part\_Plan.dxf

[Open the file](inputs/B3-P-014_Plating_Room_Part_Plan.dxf) · CAD drawing (DXF), 55 KB

```
Drawing with 105 objects on the layers 0, Defpoints, A-WALL, A-PART, A-COLS, E-BUSDUCT, Q-LINE4, Q-LINE4-TEXT, E-PANEL, A-DIMS, A-TEXT, Q-GATE
Text in the drawing:
EXTERIOR WALL, BRICK, EXISTING
C3
C4
C5
C6
C7
6 IN BLOCK PARTITION
NORTH SERVICE AISLE
BUS DUCT BD-4, 800 A, U/S AT 9 FT 2 IN
BP-4-5
BP-4-7
BP-4-9
CP-4  60 x 16
DI SKID (FUTURE)
SLEEVES BESIDE C5: 2 x 3 IN, 4 x 2 IN AT 8 FT
T1
LOAD
T2
ELECTROCLEAN
T3
RINSE
T4
ACID DIP
T5
RINSE
T6
COPPER STRIKE
T7
RINSE
T8
SILVER
T9
SPRAY RINSE
T10
GOLD
T11
RINSE
T12
HOT RINSE
T13
DRYER
T14
UNLOAD
HOIST RAIL C/L OVER
GATE GS-1
GATE GS-2
RC-2
RC-6
RC-8
RC-10
JB-H AT 8 FT
ES-2 AND PE-1 AT T1.  ES-3 AND PE-2 AT T14.  PULL CORDS PC-1 (OPERATOR SIDE) AND PC-2 (PARTITION SIDE), FULL LENGTH.
ROOF ABOVE: EF-1 AND SCRUBBER SP-1 OVER BAY C3-C4. EF-2 OVER BAY C5-C6.
OLNEYVILLE SILVER & PLATE CO.  BUILDING 3, SECOND FLOOR, PLATING ROOM, PART PLAN
FACILITIES DRAWING B3-P-014  REV 5   6 JUL 2026   UNITS INCHES   NORTH IS UP
```

## Component\_Data\_Extracts\_2618.pdf

[Open the file](inputs/Component_Data_Extracts_2618.pdf) · PDF, 13 KB

```
--- page 1 of 4 ---
Moshassuck Process Equipment, Inc.    Job 2618    Component data extracts
Compiled 29 June 2026
Page 1
Component Data Extracts
Collected from manufacturers' catalogs for job 2618 by L. Vasquez, Purchasing, 29 June 2026. Dimensions are
width x height x depth in inches. All items here are stocked by our distributor.
Section
Contents
1
Norwell MP-25 manual motor protectors
2
Norwell MB miniature molded case breakers
3
Kestner fuses and fuse holders
4
Norwell C contactors and OR overload relays
5
Norwell disconnects, distribution blocks, surge protectors
6
Tarrant AC-310 drives
7
Kestner safety relays
8
PX controllers, sensors and relays
9
Nexfield enclosures, transformers, power supplies, terminals
1 Norwell MP-25 manual motor protectors
UL 508 Type E self-protected combination motor controller with line-side adapter LA-25. Adjustable thermal and
fixed magnetic trip. One auxiliary contact 13-14 included. 1.8 x 4.0 x 3.7.
Catalog No.
Setting range, A
Max HP, 460 V
MP-25-02
1.6 to 2.5
1
MP-25-04
2.5 to 4
2
MP-25-06
4 to 6.3
3
MP-25-10
6.3 to 10
5
MP-25-16
10 to 16
10
MP-25-25
16 to 25
15
Short-circuit rating, rms sym
240 V
480Y/277 V
600Y/347 V
MP-25-02 to MP-25-10
65 kA
65 kA
30 kA
MP-25-16, MP-25-25
65 kA
65 kA
18 kA
2 Norwell MB miniature molded case breakers
UL 489 inverse-time breakers, common trip. 2 pole 1.4, 3 pole 2.1 x 4.6 x 2.9.
Catalog No.
Poles
Amperes
Interrupting rating, 240 V
Interrupting rating, 480 V
MB-2-xx
2
6, 10, 15, 20, 25, 30
25 kA
14 kA
MB-3-xx
3
6, 10, 15, 20, 25, 30, 40
25 kA
14 kA
No series ratings are published for MB breakers.
3 Kestner fuses and fuse holders
Catalog No.
Description
Rating
KLC-xx
Class CC fuse, time delay: 1, 2, 3, 6, 10, 15, 20, 25, 30 A
600 V, 200 kA
KJ-xx
Class J fuse, time delay: 15, 20, 25, 30, 35, 40, 60, 100, 150, 175, 200 A
600 V, 200 kA
KM-xx
Midget fuse: 5 to 30 A, for control circuits only
250 V, 10 kA
FH-CC1, FH-CC2, FH-CC3
Class CC holder, DIN rail, 1, 2, 3 pole, 30 A. 0.7 / 1.4 / 2.1 x 3.2 x 2.6
600 V, 200 kA with Class
CC
FH-J2, FH-J3
Class J block, 30 A, 2, 3 pole. 2.2 / 3.3 x 3.0 x 2.8
600 V, 200 kA with Class J
SL-30, SL-200
Solid link, for Class J 30 A and 200 A clips
600 V

--- page 2 of 4 ---
Moshassuck Process Equipment, Inc.    Job 2618    Component data extracts
Compiled 29 June 2026
Page 2
4 Norwell C contactors and OR overload relays
Three pole, 600 VAC. Coil suffix -24D is 24 VDC with built-in suppression. One NO and one NC auxiliary. The NC
auxiliary of C-60 and C-150 is a mirror contact; on C-09 to C-25 it is a mirror contact when ordered as C-xx-24D-M.
Catalog No.
Motor, A / HP at 460 V
Resistive or general use, A
Coil, W
Size
C-09
9 / 5
25
2.4
1.8 x 3.2 x 3.6
C-12
12 / 7.5
25
2.4
1.8 x 3.2 x 3.6
C-18
18 / 10
32
2.4
1.8 x 3.2 x 3.6
C-25
25 / 15
45
4.5
1.8 x 3.5 x 4.0
C-60
65 / 40
100
12
2.8 x 5.2 x 5.5
C-150
150 / 100
200
16
5.1 x 7.0 x 7.2
Direct current switching, C-09 to C-18: 220 VDC, 2 A inductive, three poles in series.
Short-circuit current ratings, contactor alone or with overload relay
Branch device
C-09, C-12, C-18, C-25
C-60
C-150
None stated, or any not listed below
5 kA at 600 V
5 kA
10 kA
MP-25 motor protector
65 kA at 480Y/277 V
MB breaker, 30 A maximum
14 kA at 480 V
Class CC fuse, 30 A maximum
100 kA at 600 V
Class J fuse, maximum
40 A: 100 kA at 600 V
100 A: 100 kA at 600 V
200 A: 100 kA at 600 V
OR overload relays, Class 10, three pole, mount directly on contactor. Auxiliaries 95-96 NC, 97-98 NO. 1.8 x 2.0 x
3.4
Catalog No.
Range, A
OR-02
1.6 to 2.5
OR-04
2.5 to 4
OR-06
4 to 6.3
OR-10
6.3 to 10
OR-16
9 to 16
Fused starter selection, 460 V three-phase motors, across the line
HP
Contactor
Overload relay
Fuse, time delay
1
C-09
OR-02
Class CC, 6 A
2
C-09
OR-04
Class CC, 10 A
3
C-09
OR-06
Class CC, 15 A
5
C-09
OR-10
Class CC, 20 A
7.5
C-12
OR-16
Class CC, 30 A
10
C-18
OR-16
Class J, 25 A

--- page 3 of 4 ---
Moshassuck Process Equipment, Inc.    Job 2618    Component data extracts
Compiled 29 June 2026
Page 3
5 Norwell disconnects, distribution blocks, surge protectors
Catalog No.
Description
Ratings
Size
FD-60J
Flange disconnect, 3 pole, Class J 60 A clips
600 V, 200 kA with Class J
11 x 12 x 7.0
FD-200J
Flange disconnect, 3 pole, Class J 200 A clips.
Minimum enclosure depth 10 in
600 V, 200 kA with Class J
12 x 20 x 8.5
PDB-200
Distribution block, 3 pole, one 250 kcmil in, twelve #4
to #14 out per pole
600 V. 10 kA, or 100 kA with Class J
line-side fuse 200 A maximum
5.5 x 6.0 x 3.2
Surge protector
Nominal system
MCOV line to line
MCOV line to
ground
SCCR
Size
SP-480Y
480Y/277 V, 3 ph, 4 W + G
640 V
320 V
200 kA
5 x 8 x 4
SP-480D
480 V, 3 ph, 3 W + G
550 V
550 V
200 kA
5 x 8 x 4
6 Tarrant AC-310 drives
Catalog No.
Output
Input current at 480 V
Maximum fuse
Loss, W
Size
AC-310-02
1.5 HP, 3.4 A
3.7 A
Class CC 10 A
45
3.0 x 8.0 x 7.4
AC-310-05
5 HP, 7.6 A
9.0 A
Class CC 15 A
120
4.5 x 9.5 x 7.9
Input 380 to 480 V, three phase. Suitable for circuits delivering not more than 65 kA rms symmetrical at 480 V when
protected by Class CC or Class J fuses of the size above. With any other protective device the rating is 5 kA.
Systems: grounded wye as supplied. On ungrounded, impedance grounded and corner-grounded systems take out
screws EMC and VAR before applying power. Corner-grounded use is permitted to 480 V line to ground at these
sizes.
Terminal
Function
R, S, T / U, V, W
Power in / motor out
+24, DCOM
Internal 24 V supply, 200 mA, and common
DI1, DI2, DI3, DI4
Run forward (up), run reverse (down), high speed, fault reset. 24 VDC sinking
STO1, STO2, SGND
Safe torque off, two channels, 24 VDC each. Both must be energized to run. SIL 3, PL e. When either is
removed the output stage is blocked and the motor is without torque within 10 ms
RO1
Relay, programmable. Brake release: closes when motor torque is established, opens at zero speed or
fault. 250 VAC or 30 VDC, 2 A
RO2
Relay, healthy. Opens on fault
7 Kestner safety relays
Catalog No.
Description
Contacts
Size
SR-31
Dual-channel safety relay, 24 VDC. Inputs S11-S12,
S21-S22. Monitored manual reset and feedback loop
S33-S34. Category 4, PL e
3 NO safety: 13-14, 23-24, 33-34 (6 A).
1 NC auxiliary 41-42
0.9 x 4.4 x 4.5
SX-41
Contact expander for SR-31. Coil A1-A2 from one SR-31
safety output. Feedback 51-52 goes in the base relay loop
4 NO safety: 13-14 to 43-44 (6 A). 1 NC
feedback 51-52
0.9 x 4.4 x 4.5

--- page 4 of 4 ---
Moshassuck Process Equipment, Inc.    Job 2618    Component data extracts
Compiled 29 June 2026
Page 4
8 PX controllers, sensors and relays
Catalog No.
Description
Size
PX-100
CPU, base of 7 slots
3.5 x 5.1 x 4.2
PX-IM16
Input module, 16 points, 24 VDC, 6 mA. Two groups of 8, isolated from each other: points 00 to
07 on COM0, 08 to 15 on COM1
1.4 x 5.1 x 4.2
PX-OM16
Output module, 16 points, 24 VDC sourcing, 0.5 A per point, 4 A per group of 8. Supply +V0,
+V1
1.4 x 5.1 x 4.2
PX-RTD6
Six RTD channels, Pt100, 3 wire
1.4 x 5.1 x 4.2
PX-IM16 input wiring. Each input is a bidirectional optocoupler. A group whose common is connected to 0 VDC is
turned on by +24 VDC at the point. A group whose common is connected to +24 VDC is turned on by 0 VDC at the
point. All eight points of a group work the same way.
Catalog No.
Description
PH-30P
Retro-reflective photo-eye, 10 to 30 VDC, 3 wire, PNP output, light operated
RL-4
Relay, 24 VDC, 4 changeover contacts 5 A, 1.1 x 3.0 x 3.1 with base
RT-10
Timing relay, 24 VDC, off delay 0.5 to 10 s, 2 changeover, 0.9 x 3.5 x 3.0
OP-22
22 mm operators and contact blocks, NEMA 4X, 10 A
9 Nexfield enclosures, transformers, power supplies, terminals
Type 4X 316 stainless. Overall dimensions H x W x D, with doors, hinges and flange handle inside the depth given.
Two-door units have a 30 in door leaf.
Catalog No.
H x W x D
Doors
Subpanel H x W
Clear depth, subpanel to door
NX-604816
60 x 48 x 16
1
56 x 44
14.3
NX-604812
60 x 48 x 12
1
56 x 44
10.3
NX-726016
72 x 60 x 16
2
68 x 56
14.3
NX-726012
72 x 60 x 12
2
68 x 56
10.3
NX-727216
72 x 72 x 16
2
68 x 68
14.3
NX-LK12
Leg kit, 12 in, stainless, for 12 and 16
in deep units
Catalog No.
Description
Size
CT-1000, CT-2000
Control transformer, 480-120 V, 1 kVA, 2 kVA. Primary Class CC fuse
maximum 5 A, 10 A
5.5 x 5 x 4.8; 6.8 x 6 x 5.6
PS-24-10, PS-24-20
Power supply, 120 VAC to 24 VDC, 10 A, 20 A. Output minus may be
grounded
2.4 x 5 x 4.8; 3.5 x 5 x 5.0
FH-M1
Midget fuse holder, 1 pole
0.7 x 3.2 x 2.6
TB-4, TB-10
Feed-through terminal, #22 to #10, #16 to #6. 600 V. 100 kA with Class CC
or J fuse 30 A maximum
0.24, 0.40 wide x 2.5
GB-20
Ground bar, 20 position
8 x 1 x 1
```

## D-2544\_Parts\_Washer\_Drawing\_Set\_Rev0.pdf

[Open the file](inputs/D-2544_Parts_Washer_Drawing_Set_Rev0.pdf) · PDF, 35 KB

```
--- page 1 of 5 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
MOSHASSUCK PROCESS EQUIPMENT, INC.
Charles Street, Providence, Rhode Island
This drawing is the property of MPE and is furnished for the stated job only.
CUSTOMER
QUONSET MARINE FITTINGS, LLC
North Kingstown, Rhode Island
THREE-STAGE PARTS WASHER PW-1
SHEET TITLE
COVER SHEET, INDEX AND GENERAL NOTES
DRAWN
J. FOWLER
CHECKED
H. DUNN
14 OCT 2025
DRAWING NO.
D-2544-E01
SCALE  NONE
REV
0
SHEET 1 OF 5
PARTS WASHER PW-1
CONTROL PANEL CP-1  -  ELECTRICAL DRAWING SET
DRAWING INDEX
D-2544-E01
COVER SHEET, INDEX AND GENERAL NOTES
D-2544-E02
POWER DISTRIBUTION, 480 V
D-2544-E03
SAFETY AND CONTROL CIRCUITS
D-2544-E04
PLC INPUTS AND OUTPUTS
D-2544-E05
PANEL LAYOUT, DEVICE LIST AND FIELD CABLES
PANEL NAMEPLATE CP-1
SUPPLY
480Y/277 V, 3 PH, 4 W, 60 HZ
FULL LOAD CURRENT
32 A
LARGEST MOTOR
5 HP, 7.6 A
MAIN OVERCURRENT DEVICE
60 A, CLASS J (FU1)
SHORT-CIRCUIT CURRENT RATING
14 kA RMS SYM, 480Y/277 V MAX
AVAILABLE FAULT CURRENT (CUSTOMER, 9/2025)
6.2 kA
ENCLOSURE TYPE
NEMA 4X
ELECTRICAL DIAGRAM
D-2544
GENERAL NOTES
1.  DESIGN BASIS: NFPA 70 (NEC), NFPA 79, UL 508A. PANEL LISTED UL 508A BY MPE SHOP.
2.  SUPPLY FROM PANELBOARD MDP-2, CIRCUIT 14, 480Y/277 V SOLIDLY GROUNDED WYE.
3.  POWER CONDUCTORS THWN-2 COPPER, 14 AWG MINIMUM. CONTROL CONDUCTORS MTW COPPER, 16 AWG MINIMUM.
4.  WIRE COLOURS:  BLACK - AC POWER.   BLUE - 24 VDC.   WHITE/BLUE - 24 VDC COMMON.
     RED - 120 VAC CONTROL.   WHITE - 120 VAC GROUNDED CONDUCTOR.   GREEN/YELLOW - EQUIPMENT GROUND.
5.  LINE NUMBERS RUN DOWN THE LEFT OF EACH SCHEMATIC. A WIRE TAKES THE NUMBER OF THE LINE ON WHICH IT FIRST
     APPEARS. CONTACT LINE REFERENCES ARE SHOWN TO THE RIGHT OF EACH COIL; AN UNDERLINED REFERENCE IS NORMALLY CLOSED.
6.  CONTACTS ARE SHOWN WITH THE CIRCUIT DE-ENERGIZED.
7.  DASHED LINES ARE FIELD WIRING BY OTHERS. ROUND TERMINALS ARE AT TB1 TO TB4 IN CP-1.
8.  TORQUE ALL POWER TERMINATIONS TO THE VALUE ON THE DEVICE LABEL AND MARK.
9.  ONE SIDE OF THE CONTROL TRANSFORMER SECONDARY (X2) IS BONDED TO THE SUBPANEL GROUND BAR.
10. EMERGENCY STOP: CATEGORY 0, DUAL CHANNEL, MANUAL RESET.
SYMBOLS
CONTACT, NORMALLY OPEN
CONTACT, NORMALLY CLOSED
K
RELAY OR CONTACTOR COIL
PANEL TERMINAL
FUSE
CONTACTOR POLE
MANUAL MOTOR PROTECTOR
CIRCUIT BREAKER POLE
REVISIONS
A
22 AUG 2025
ISSUED FOR CUSTOMER APPROVAL
JF
B
17 SEP 2025
SUPPLY DATA AND FAULT CURRENT ADDED PER CUSTOMER
JF
0
14 OCT 2025
ISSUED FOR CONSTRUCTION
JF

--- page 2 of 5 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
MOSHASSUCK PROCESS EQUIPMENT, INC.
Charles Street, Providence, Rhode Island
This drawing is the property of MPE and is furnished for the stated job only.
CUSTOMER
QUONSET MARINE FITTINGS, LLC
North Kingstown, Rhode Island
THREE-STAGE PARTS WASHER PW-1
SHEET TITLE
POWER DISTRIBUTION, 480 V
DRAWN
J. FOWLER
CHECKED
H. DUNN
14 OCT 2025
DRAWING NO.
D-2544-E02
SCALE  NONE
REV
0
SHEET 2 OF 5
FROM MDP-2 CKT 14, 480Y/277 V, 3 PH, 4 W, 60 HZ  -  4 #6 + #10 G
L1
L2
L3
N
TO ISOLATED NEUTRAL BAR
DS1
60 A, FLANGE
FU1
60 A CL. J
KM1
MASTER
KM2
MASTER
PDB1
201
211
202
212
203
213
SPD1
SP-480Y, 4 W + G
N AND G TO BARS
FU2
5 A CL. CC
CPT1
1 kVA 480-120
FU3
10 A
X1  TO PSU1 AND DOOR RECEPTACLE
X2, BONDED TO GROUND BAR
L1
L2
L3
221
222
223
Q1
MP-25-10
K1
C-12
224
225
226
TB1
3 #14 + G
M
3~
WASH PUMP P-1
5 HP, 7.6 A
231
232
233
Q2
MP-25-06
K2
C-09
234
235
236
TB1
3 #14 + G
M
3~
RINSE PUMP P-2
3 HP, 4.8 A
241
242
243
Q3
MP-25-06
K3
C-09
244
245
246
TB1
3 #14 + G
M
3~
DRYER BLOWER B-3
3 HP, 4.8 A
251
252
253
Q4
MP-25-02
K4
C-09
254
255
256
TB1
3 #14 + G
M
3~
CONVEYOR C-4
3/4 HP, 1.6 A
261
262
263
CB5
MB-3-15
K5
C-09
264
265
266
TB1
3 #14 + G
9 kW
WASH HEATER HT-1
9 kW, 10.8 A
NOTE:  KM1 AND KM2 ARE MASTER CONTACTORS IN SERIES, DROPPED BY EMERGENCY STOP (SHEET E03). ALL LOADS OF THE WASHER ARE DOWNSTREAM.
ALL BRANCH AND MASTER DEVICES RATED FOR 480Y/277 V, 14 kA OR HIGHER.

--- page 3 of 5 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
MOSHASSUCK PROCESS EQUIPMENT, INC.
Charles Street, Providence, Rhode Island
This drawing is the property of MPE and is furnished for the stated job only.
CUSTOMER
QUONSET MARINE FITTINGS, LLC
North Kingstown, Rhode Island
THREE-STAGE PARTS WASHER PW-1
SHEET TITLE
SAFETY AND CONTROL CIRCUITS
DRAWN
J. FOWLER
CHECKED
H. DUNN
14 OCT 2025
DRAWING NO.
D-2544-E03
SCALE  NONE
REV
0
SHEET 3 OF 5
+24 VDC
0 VDC
CATEGORY 3 EMERGENCY STOP
301
SR-1
SAFETY RELAY SR-31
ES-1
PANEL DOOR
ES-2
UNLOAD END
S12
301
303
ES-1
PANEL DOOR
ES-2
UNLOAD END
S22
303
305
PB-R
RESET
KM1
309
KM2
311
S34
A1
A2
309
SR-1
13-14
KM1
MASTER CONTACTOR 1
309A
202, 305
311
SR-1
23-24
KM2
MASTER CONTACTOR 2
311A
202, 305
SR-1 OUTPUT 33-34 SPARE. AUXILIARY 41-42 TO PLC INPUT I:0/00 (SHEET E04).
WIRE NUMBERS ARE THE LINE NUMBER PLUS A SUFFIX LETTER FROM LEFT TO RIGHT.
+24 VDC
0 VDC
MOTOR AND HEATER CONTACTORS
321
O:0/00
E04
Q1
AUX 13-14
321A
K1
WASH PUMP P-1
321B
202
323
O:0/01
E04
Q2
AUX 13-14
323A
K2
RINSE PUMP P-2
323B
202
325
O:0/02
E04
Q3
AUX 13-14
325A
K3
DRYER BLOWER B-3
325B
202
327
O:0/03
E04
Q4
AUX 13-14
327A
K4
CONVEYOR C-4
327B
202
329
O:0/04
E04
TSH-1
HIGH LIMIT
329A
LSL-1
LEVEL OK
329B
K5
WASH HEATER HT-1
329C
202
PLC OUTPUTS ARE SHOWN AS CONTACTS FOR CLARITY. SEE SHEET E04.

--- page 4 of 5 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
MOSHASSUCK PROCESS EQUIPMENT, INC.
Charles Street, Providence, Rhode Island
This drawing is the property of MPE and is furnished for the stated job only.
CUSTOMER
QUONSET MARINE FITTINGS, LLC
North Kingstown, Rhode Island
THREE-STAGE PARTS WASHER PW-1
SHEET TITLE
PLC INPUTS AND OUTPUTS
DRAWN
J. FOWLER
CHECKED
H. DUNN
14 OCT 2025
DRAWING NO.
D-2544-E04
SCALE  NONE
REV
0
SHEET 4 OF 5
PX-IM16 SLOT 1
I:0/00
401
SR-1
401
E-STOP HEALTHY
I:0/01
403
SS-1
403
AUTO SELECTED
I:0/02
405
PB-1
405
CYCLE START
I:0/03
407
PB-2
407
CYCLE STOP
I:0/04
409
Q1
409
P-1 TRIPPED
I:0/05
411
Q2
411
P-2 TRIPPED
I:0/06
413
Q3
413
B-3 TRIPPED
I:0/07
415
Q4
415
C-4 TRIPPED
I:0/08
417
LSL-1
417
WASH LEVEL OK
I:0/09
419
TSH-1
419
WASH HIGH TEMP
I:0/10
421
PE-1
421
PART PRESENT
I:0/11
423
PE-2
423
JAM
I:0/12
425
SPARE
I:0/13
427
SPARE
I:0/14
429
SPARE
I:0/15
431
SPARE
+24 VDC
COM0, COM1 TO 0 VDC (SHEET E03)
PX-OM16 SLOT 2
O:0/00
K1
441
WASH PUMP
O:0/01
K2
443
RINSE PUMP
O:0/02
K3
445
DRYER BLOWER
O:0/03
K4
447
CONVEYOR
O:0/04
K5
449
WASH HEATER
O:0/05
BCN-G
451
BEACON GREEN
O:0/06
BCN-R
453
BEACON RED
O:0/07
HN-1
455
HORN
O:0/08
SPARE
O:0/09
SPARE
O:0/10
SPARE
O:0/11
SPARE
O:0/12
SPARE
O:0/13
SPARE
O:0/14
SPARE
O:0/15
SPARE
0 VDC
+V0, +V1 TO +24 VDC FUSED

--- page 5 of 5 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
MOSHASSUCK PROCESS EQUIPMENT, INC.
Charles Street, Providence, Rhode Island
This drawing is the property of MPE and is furnished for the stated job only.
CUSTOMER
QUONSET MARINE FITTINGS, LLC
North Kingstown, Rhode Island
THREE-STAGE PARTS WASHER PW-1
SHEET TITLE
PANEL LAYOUT, DEVICE LIST AND FIELD CABLES
DRAWN
J. FOWLER
CHECKED
H. DUNN
14 OCT 2025
DRAWING NO.
D-2544-E05
SCALE  1:10
REV
0
SHEET 5 OF 5
SUBPANEL, DOOR REMOVED
DS1 / FU1
FD-60J
KM1
KM2
PDB1
SPD1
Q1
K1
Q2
K2
Q3
K3
Q4
K4
CB5
K5
FU2
CPT1
PLC
SR1
PSU1
RELAYS
TB1 TO TB4
GROUND BAR
48.0 in
60.0 in
ENCLOSURE NX-604816, 16 in DEEP. WORKING SPACE IN FRONT OF PANEL 60 in CLEAR TO NEAREST EQUIPMENT (CUSTOMER LAYOUT 25-118).
TAG
DESCRIPTION
CATALOG NO.
QTY
DS1, FU1
FLANGE DISCONNECT, 60 A CLASS J
FD-60J, KJ-60
1
KM1, KM2
MASTER CONTACTOR, 24 VDC
C-60-24D
2
PDB1
DISTRIBUTION BLOCK
PDB-200
1
SPD1
SURGE PROTECTOR
SP-480Y
1
Q1
MOTOR PROTECTOR 6.3-10 A
MP-25-10
1
Q2, Q3
MOTOR PROTECTOR 4-6.3 A
MP-25-06
2
Q4
MOTOR PROTECTOR 1.6-2.5 A
MP-25-02
1
CB5
CIRCUIT BREAKER 15 A
MB-3-15
1
K1
CONTACTOR
C-12-24D
1
K2-K5
CONTACTOR
C-09-24D
4
CPT1
TRANSFORMER 1 kVA
CT-1000
1
PSU1
24 VDC 10 A
PS-24-10
1
SR-1
SAFETY RELAY
SR-31
1
PLC
CPU, 1 IN, 1 OUT
PX-100, PX-IM16, PX-OM16
1
ENCL
NEMA 4X, 60 x 48 x 16
NX-604816
1
FIELD CABLE SCHEDULE
CABLE
FROM
TO
CONDUCTORS
LAND ON
W101
CP-1
P-1
3 #14 + #14 G
TB1-224,225,226
W102
CP-1
P-2
3 #14 + #14 G
TB1-234,235,236
W103
CP-1
B-3
3 #14 + #14 G
TB1-244,245,246
W104
CP-1
C-4
3 #14 + #14 G
TB1-254,255,256
W105
CP-1
HT-1
3 #14 + #14 G
TB1-264,265,266
W201
CP-1
ES-2
4 #16
TB2-301,303
W202
CP-1
LSL-1, TSH-1
4 #16
TB3-417,419
W203
CP-1
PE-1, PE-2
6 #18 SHIELDED
TB3-421,423
```

## DS-01\_Electrical\_Drafting\_Standard.docx

[Open the file](inputs/DS-01_Electrical_Drafting_Standard.docx) · Word document, 37 KB

Moshassuck Process Equipment, Inc. Issue 7, 3 February 2025. Owner: H. Dunn.

#### 1. Sheets

ANSI B, 17 x 11 in, landscape, with zoned border and the title block used on D-2544. Drawing numbers are D-job-Enn. One sheet, one subject.

Smallest lettering 0.07 in at full size. Device tags and titles heavier than notes. Black on white. No color needed to read the drawing.

Issue letters A, B, C are for customer approval. Issue numbers from 0 are for construction. Every issue has a line in the revision table on the cover.

#### 2. Schematics

Three-phase circuits run down the sheet, supply at the top, load at the bottom. Control circuits run left to right between rails.

Control lines are numbered from the sheet number: sheet E05 starts at 501. Leave room for later lines.

Wire numbers come from the line number. A wire keeps its number through terminals and changes it through a contact, fuse or coil.

Under or beside each coil, list the line or sheet of every contact. Beside each contact, give the line of its coil.

Field wiring is dashed. Terminals are circles, with strip and number.

Show relays and contactors de-energized, level and flow switches with no liquid or flow, pushbuttons and gates at rest and closed.

Show every device at its rating: fuse class and amperes, overload range and setting, conductor size.

#### 3. Layouts and plans

To scale, scale stated, with a graphic scale or overall dimensions. Show duct, rail, terminals and the space kept spare.

Plans carry dimensions to building features that an installer can tape from.

#### 4. Tags

Use the tags in the load and component schedule. New items follow the same pattern: FU- for fuses, OL- for overloads, K- for contactors, CR- for relays, then the load.

#### 5. Release

Nothing goes to the shop until the customer has answered every open point and the set is at issue 0.

## Danforth\_HG-450\_Electrical\_Data.pdf

[Open the file](inputs/Danforth_HG-450_Electrical_Data.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Danforth Hoist & Rail, Inc.    HG-450 Electrical Data    Serial 450-1187
Sheet ED-450 Rev 2
Page 1
HG-450 Plating Hoist, Electrical Data
Danforth Hoist & Rail, Inc., Worcester, Massachusetts. Serial 450-1187, for Moshassuck order 2618-03. Issued 2
July 2026, G. Huang.
Lift, M-L
Travel, M-T
Motor
5 HP, 460 V, 3 ph, 60 Hz, 1750 rpm
1.5 HP, 460 V, 3 ph, 60 Hz, 1740 rpm
Nameplate current
6.9 A
2.7 A
Insulation
Inverter duty, class F
Inverter duty, class F
Gearbox
Helical bevel, 28:1, efficiency 94 %
Helical bevel, 22:1
Brake
Spring applied, 205 VDC coil, 60 W
None
Speed
40 ft/min
120 ft/min
Rated load
450 lb including rack
Lift brake and rectifier BR-480
The brake is applied by springs and released by the coil. Rectifier BR-480 is fitted in the lift motor terminal box.
BR-480
1
460-480 V
2
1 ph, 60 Hz
3
4
5
6
LINK, FITTED AT FACTORY
BRAKE COIL 205 VDC
Property
Value
Supply, terminals 1 and 2
460 to 480 V, 50/60 Hz, 0.3 A, constant voltage and frequency
Terminals 3 and 4
In series with the coil. Link, or external contact rated 250 VDC, 1 A
Release time
45 ms
Set time, supply interrupted at 1 and 2, link fitted
210 ms
Set time, circuit opened at 3 and 4
25 ms
Short-circuit current rating
100 kA at 480 V with Class CC fuse, 6 A maximum
Sensors fitted to the hoist
Tag
Function
Type
Data
ZS-1
Travel home
Inductive, M18, part DP-18N
10 to 30 VDC, 3 wire, NPN, normally
open, 200 mA
ZS-2, ZS-3
Station count A, B
Inductive, M18, part DP-18N
As ZS-1
ZS-4, ZS-5, ZS-6
Lift up, lift down, lift slow-down
Inductive, M18, part DP-18N
As ZS-1
LS-7
Lift top overtravel
Lever switch, 2 NC positive opening
10 A 120 VAC / 2 A 24 VDC
LS-8
Travel end overtravel
Lever switch, 2 NC positive opening
As LS-7
Sensor leads: brown, plus; blue, minus; black, output. The sensors are potted into the carriage frame and are not
field replaceable.
Festoon
The flat festoon carries two 4 x #14 shielded motor cables, one 7 x #14 (brake and spares) and two 12 x #18
shielded control cables, all ending in terminal box JB-H on the partition side of the rail, beside column C5.

--- page 2 of 2 ---
Danforth Hoist & Rail, Inc.    HG-450 Electrical Data    Serial 450-1187
Sheet ED-450 Rev 2
Page 2
JB-H terminals
Service
1 to 4
M-L: U, V, W, ground
5 to 8
M-T: U, V, W, ground
9 to 15
Brake: 9-10 to BR-480 terminals 1-2; 11-12 to BR-480 terminals 3-4; 13-14 spare; 15 ground
21, 22
Sensor supply plus, minus
23 to 28
ZS-1 to ZS-6 outputs
31 to 34
LS-7, contacts 1 and 2
35 to 38
LS-8, contacts 1 and 2
41 to 44
ES-4 pendant emergency stop, channels 1 and 2
```

## ESP-104\_Rev6\_Electrical\_Standard.pdf

[Open the file](inputs/ESP-104_Rev6_Electrical_Standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Olneyville Silver & Plate Company    ESP-104 Rev 6
Uncontrolled when printed
Page 1
ESP-104 Electrical Standard for Purchased Process Equipment
Olneyville Silver & Plate Company, Valley Street, Providence, Rhode Island
Revision 6, 11 September 2023. Approved: J. Lane, Facilities. Reviewed: L. Morgan, Environment, Health and Safety.
1 Scope and codes
1.1   This standard applies to the electrical equipment of every machine or process line bought by Olneyville Silver & Plate (the
Owner).
1.2   Equipment shall conform to NFPA 70 (National Electrical Code) 2023, NFPA 79-2024 where the equipment is an
industrial machine, and UL 508A for control panels. Panels shall carry a UL 508A listing mark applied by the builder.
1.3   Where this standard asks for more than a code, this standard applies. Where a code asks for more, the code applies.
2 Supply
2.1   The Owner distributes 480 V, 3 phase, 60 Hz in all production buildings. The Supplier shall establish the characteristics of
the supply at the point of connection and shall state them on the drawings and nameplate.
2.2   The Owner furnishes the overcurrent device and the feeder to the line terminals of the panel disconnect. The Supplier shall
show both on the drawings.
2.3   Control power shall be derived inside the panel.
3 Enclosures and location
3.1   Enclosures in plating rooms and their service aisles shall be NEMA 4X, 316 stainless steel, without ventilation openings
or fans.
3.2   Wall and partition mounted or standing enclosures shall be held 1-5/8 in off the surface behind them on stainless strut so
that the surface can be washed down.
3.3   Working space shall be provided at every control panel in accordance with NEC 110.26(A). The reduced working spaces
allowed by other standards for machine enclosures are not accepted.
3.4   Subpanels shall be laid out with not less than 15 percent spare area.
4 Power circuits
4.1   The main disconnect shall be flange mounted, lockable in the open position and interlocked with the doors.
4.2   Every motor, heater and rectifier shall have its own branch circuit, with short-circuit protection and contactor or drive in
the panel.
4.3   The panel short-circuit current rating shall be determined by UL 508A Supplement SB, shall be not less than the available
fault current at the point of connection, and shall be marked on the nameplate. The drawings shall carry a table showing
the rating of each power component and how the panel rating was reached.
4.4   Available fault current shall be taken from the Owner's current short-circuit study.
4.5   Conductors shall be copper. Conductor colours: power, black; grounded conductors, white or gray; AC control, red; DC
control, blue; DC common, white with blue stripe; equipment ground, green or green with yellow stripe.
4.6   A surge protective device suited to the supply system shall be fitted on the load side of the main disconnect.
5 Control circuits
5.1   Control voltage shall be 24 VDC. Contactor and relay coils shall be suppressed.
5.2   The programmable controller shall have not less than 20 percent spare points of each type installed and wired to terminals.
Spare points shall be shown on the drawings.
5.3   Discrete field devices shall switch a positive 24 VDC supply to the input so that a ground fault does not read as a closed
contact. Where a purchased assembly cannot meet this, the Supplier shall show the circuit used.
5.4   Every conductor shall be numbered at both ends with the number on the drawings.

--- page 2 of 2 ---
Olneyville Silver & Plate Company    ESP-104 Rev 6
Uncontrolled when printed
Page 2
6 Safety circuits
6.1   Safety functions shall be hard wired, shall not depend on the programmable controller, and shall meet Category 3,
Performance Level d of ISO 13849-1, with redundant final switching elements monitored before reset.
6.2   Emergency stop devices shall be provided at each operator station, at the control panel door and along each accessible side
of a line.
6.3   Operation of any emergency stop device shall remove power from all motors, heaters and rectifiers of the line.
6.4   Reset shall be manual, from a point with a view of the line, and shall not by itself start motion.
6.5   Gates giving access to automatic hoists shall stop the hoist when opened.
7 Process heating
7.1   Immersion heaters shall have a low level cut-out and a manual-reset high limit, each opening the heater contactor directly
and not through the programmable controller.
7.2   Heater elements shall be bonded to the equipment ground.
8 Motors and field wiring
8.1   The Owner's electricians install field wiring to the Supplier's drawings.
8.2   A disconnecting means shall be provided within sight of each motor. The Owner furnishes these; the Supplier shall show
them.
8.3   Drive output cables shall be shielded cable made for the purpose, grounded at both ends.
9 Drawings
9.1   The Supplier shall submit a drawing set for approval before fabrication. The set shall contain at least: (a) cover sheet with
index, nameplate data and notes; (b) one-line diagram from the point of connection, with ratings and conductor sizes;
(c) three-line power schematic of every circuit; (d) safety and control schematics, with line numbers, wire numbers and
contact cross-references; (e) every programmable controller point, spares included; (f) enclosure layout to scale; (g)
short-circuit current rating table; (h) device list with catalog numbers; (i) interconnection diagram or field cable
schedule with terminal numbers; (j) installation plan to scale, showing the panel in its location with working space and
supply.
9.2   Drawings shall be ANSI B size and legible when printed at that size.
10 Departures
10.1   The Supplier shall conform to this standard unless the Owner has agreed otherwise in writing before fabrication. A
request shall name the clause, describe what is proposed and give the reason.
10.2   Requests that touch Section 6 are decided jointly by Facilities and by Environment, Health and Safety.
```

## Lane\_Fowler\_Line4\_panel\_location.eml

[Open the file](inputs/Lane_Fowler_Line4_panel_location.eml) · email, 3 KB

```
From: Judy Lane <jlane@olneyvillesilver.com>
To: Janice Fowler <jfowler@moshassuckprocess.com>
Cc: Larry Morgan <lmorgan@olneyvillesilver.com>, Delia Hansen <dhansen@olneyvillesilver.com>, Harold Dunn <hdunn@moshassuckprocess.com>
Date: Wed, 08 Jul 2026 14:12:37 -0400
Subject: RE: Line 4 - panel location, supply and shutdown dates

Janice,

Answers to yours of the 2nd, in your order.

1. Location. The north service aisle, against the block partition between
columns C4 and C5, is settled. I have looked at the other walls and there is
nothing else. The operator side is all racks and traffic, and the aisle
between C5 and C6 is promised to the new DI water skid. The building plan
goes to you as a DXF with this message. The 60 x 16 rectangle on it is the size
you gave me in May.

2. Supply. Building 3 is 480/277 like the rest of the plant, going by our
record one-line from 1998. Delia will fit a 200 amp fusible plug at BP-4-7
and run the feeder down to your disconnect. She needs to know what to pull
and what fuses to put in the plug, so please have that on the drawings.

3. Shutdown. Monday 24 August to Friday 4 September. The panel needs to be on
our dock by Wednesday 19 August. If Delia's crew has your approved
interconnection drawing by 7 August they can have the conduit up first.

4. ESP-104 applies in full. I know other suppliers treat it as a starting
point. Our insurer audits against it and asks for the letter every time we
depart from it, so if you want something different I need it in writing,
by clause, before you cut metal. Anything in section 6 goes to Larry as well.

5. Larry's note on the exhaust went to you on the 12th of June. He has nothing
to add.

Regards,
Judy

Judy Lane
Facilities Manager
Olneyville Silver & Plate Company
Valley Street, Providence, RI

-----Original Message-----
From: Janice Fowler <jfowler@moshassuckprocess.com>
Sent: Thursday, July 2, 2026 4:48 PM
To: Judy Lane <jlane@olneyvillesilver.com>
Subject: Line 4 - panel location, supply and shutdown dates

Judy,

Before we start the approval drawings I would like to close out:

1. Final panel location. Josh measured the aisle on the 24th.
2. Supply details at BP-4-7, and who provides the feeder.
3. Shutdown dates and the date you need the panel on your dock.
4. Whether you want ESP-104 applied in full, or with the exceptions we had
   on the waste treatment skid.
5. Anything further from Larry on the exhaust.

I will be on the Fall River start-up from the 6th and hard to reach, so please
copy Harold.

Thank you,
Janice

Janice Fowler
Controls Engineer
Moshassuck Process Equipment, Inc.
```

## OSP\_Bldg3\_Fault\_Study\_Extract.pdf

[Open the file](inputs/OSP_Bldg3_Fault_Study_Extract.pdf) · PDF, 3 KB

```
SPE-24-071    Building 3 Short-Circuit and Coordination Study
Seekonk Power Engineering, LLC
Page 1
Short-Circuit and Coordination Study, Building 3
Prepared for Olneyville Silver & Plate Company by Seekonk Power Engineering, LLC. Report SPE-24-071, 18
November 2024. Extract: Table 4, pages 22 to 23.
Table 4. Three-phase bolted fault current at Building 3 buses, 480 V system, utility maximum
contribution, all motors running
Bus
Location
Fed from
Feeder
I sc, kA rms
sym
X/R
T2-SEC
T2 secondary lugs, vault 3B
Utility, 13.2 kV
1500 kVA, 5.75 %Z
33.1
7.4
SWBD-3
Main switchboard
T2-SEC
Bus, 35 ft
32.2
7.1
MCC-3A
Boiler room
SWBD-3
2 x 350 kcmil, 110 ft
25.9
4.0
PP-3A
Press room panel
SWBD-3
250 kcmil, 160 ft
16.3
2.1
BD-4
Bus duct 800 A, plating room, feed
end
SWBD-3
3 x 400 kcmil, 45 ft
29.6
5.6
BP-4-2
Bus plug, Line 3 panel
BD-4
Bus duct, 30 ft
27.9
4.9
BP-4-5
Bus plug, waste treatment
BD-4
Bus duct, 70 ft
25.8
4.3
BP-4-7
Bus plug, reserved for Line 4
BD-4
Bus duct, 90 ft
24.8
4.0
BP-4-9
Bus plug, exhaust make-up air unit
BD-4
Bus duct, 130 ft
23.0
3.6
LP-3C
Lighting transformer, primary
PP-3A
#6, 60 ft
7.9
0.8
Notes
1. Values are calculated at the line terminals of each bus plug. No credit has been taken for the feeder from a plug
to the equipment it serves.
2. The study assumes the utility short-circuit duty of 250 MVA at 13.2 kV given by the utility in a letter of 3 October
2024.
3. Motor contribution is included at four times full load current.
4. The study covers three-phase bolted faults only. Grounding of the system was outside the scope.
```

## OSP\_EHS\_Memo\_Line4\_Exhaust.docx

[Open the file](inputs/OSP_EHS_Memo_Line4_Exhaust.docx) · Word document, 37 KB

**To:** Judy Lane, Facilities

**From:** Larry Morgan, Environment, Health and Safety

**Copy:** Janice Fowler, Moshassuck Process Equipment

**Date:** 12 June 2026

**Subject:** Line 4 exhaust and scrubber, design basis

You asked what Moshassuck needs to know about the exhaust for the new line. This is the basis we gave the ventilation contractor.

| **System**              | **Hoods**   | **Design airflow** | **Contaminant of concern**     |
|-------------------------|-------------|--------------------|--------------------------------|
| EF-1 with scrubber SP-1 | T6, T8, T10 | 6,900 cfm          | Hydrogen cyanide, cyanide mist |
| EF-2                    | T2, T4, T12 | 5,200 cfm          | Caustic mist, acid mist, steam |

1\. The tanks hold solution all year. We do not pump them down at night, on weekends or over the August shutdown. Working volumes are 310 gallons in T6, 420 in T8 and 60 in T10.

2\. The gold bath is an acid cyanide bath and the copper strike sits two stations from a sulfuric dip. Drag-over of acid is the event we plan for. The contractor's smoke test on Line 3 showed that with the hoods drawing, vapor does not reach the operator's breathing zone. With them off it reached the aisle in under a minute.

3\. GD-1 is set to alarm at 4.7 ppm HCN. On alarm, heating and plating current must stop without waiting for a computer to decide it. The same goes for loss of airflow in either duct.

4\. EF-1 and EF-2 have separate ducts and stacks and must stay that way.

5\. EF-1 is no use to us without the scrubber liquor running. Treat the fan and SP-1 as a pair.

6\. Our emergency plan for the plating rooms is short. Whoever sees trouble hits the nearest emergency stop or pull cord and everyone leaves by the north aisle. Two people in respirators go back in to check the tanks.

7\. The fans on Line 3 trip out when the power dips and nobody notices until morning. I would like Line 4 to come back by itself.

Larry Morgan
