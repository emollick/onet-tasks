# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BR-H-201\_Existing\_Hydraulic\_Schematic\_1996.pdf

[Open the file](inputs/BR-H-201_Existing_Hydraulic_Schematic_1996.pdf) · PDF, 26 KB

```
THORNBURY DUMPER CO.   PORTLAND, OREGON
EXISTING HYDRAULIC SCHEMATIC
DWG BR-H-201    SHEET 1 OF 1
REV B  2011-04-20  PUMP CHANGED TO GF-55
LEFT CYLINDER
4 STAGE, SINGLE ACTING
VF2  VELOCITY FUSE
55 GPM
1-1/2 HOSE
RIGHT CYLINDER
4 STAGE, SINGLE ACTING
VF1  VELOCITY FUSE
55 GPM
1-1/2 HOSE
2 IN SCH 80, 140 FT
POWER UNIT
CV1
P1  GF-55
M
M1  60 HP
RV1
1650 PSI
SV1
UNLOAD
SV2
LOWER
GV1  1-1/2
GATE VALVE
F1
SEQUENCE
M1
SV1
SV2
IDLE
ON
OFF
OFF
RAISE
ON
ON
OFF
HOLD
ON
OFF
OFF
LOWER
ON
OFF
ON
NOTES
1. OIL: ISO VG 46 MINERAL.
2. RESERVOIR 300 GAL.
3. ADJUST GV1 AT START-UP.
4. FUSES CLOSE ON FLOW OUT OF CYLINDER.
```

## BR-MH-101\_Tipper\_Arrangement\_and\_Rig\_Data.pdf

[Open the file](inputs/BR-MH-101_Tipper_Arrangement_and_Rig_Data.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
THORNBURY DUMPER CO.   PORTLAND, OREGON
TRUCK TIPPER NO. 2  ARRANGEMENT
DWG BR-MH-101    SHEET 1 OF 2
REV C  2011-06-14  REDRAWN FOR PLANT RECORD
PLATFORM AT 63°
CYLINDER PIT
HOPPER
THIS SIDE
HINGE PIN
34'-0"  HINGE TO CYLINDER BASE PIN
40'-0"  HINGE TO PLATFORM CYLINDER PIN
75'-0"  PLATFORM
1'-0"
DECK TO HINGE CL
12'-0"
1'-6"  HINGE CL TO
PLATFORM CYL. PIN
1'-6"  HINGE
TO FACE OF
TRAILER STOP
TRAILER BACKED TO STOP, TRACTOR THIS WAY  →
NOTES
1. PLATFORM WEIGHT, WITH CURBS, STOP AND HARDWARE:  46,000 LB.
2. PLATFORM CENTER OF GRAVITY:  37'-0" FROM HINGE PIN, 1'-6" BELOW DECK SURFACE.
3. TWO CYLINDERS, ONE AT EACH OUTER MAIN BEAM, 10'-6" APART, SAME GEOMETRY.
4. HORIZONTAL DIMENSIONS ARE WITH PLATFORM LEVEL. BOTH CYLINDERS ARE FULLY HOME AT LEVEL.
5. TRAVEL 0 TO 63°. CYLINDERS DO NOT REACH FULL STROKE AT 63°.
6. CYLINDERS: SEE VALLEY CYLINDER REPORT 25-1187.  (NOTE ADDED 2026-03-02)

--- page 2 of 2 ---
THORNBURY DUMPER CO.   PORTLAND, OREGON
RIG DATA AND ORIGINAL LOAD BASIS
DWG BR-MH-101    SHEET 2 OF 2
REV C  2011-06-14  REDRAWN FOR PLANT RECORD
RIG A   48 FT CHIP VAN, DAY CAB
10'-0"  STOP TO TRAILER TANDEM CENTER
45'-0"  STOP TO DRIVE TANDEM CENTER
60'-0"  STOP TO STEER AXLE
STOP
RIG B   53 FT CHIP VAN, SLEEPER CAB
12'-6"  STOP TO TRAILER TANDEM CENTER
50'-0"  STOP TO DRIVE TANDEM CENTER
66'-6"  STOP TO STEER AXLE
STOP
EMPTY RIG, TYPICAL AXLE WEIGHTS, LB
RIG
STEER
DRIVE
TRAILER
TOTAL
A
10,900
11,700
7,800
30,400
B
11,300
12,600
8,700
32,600
CENTER OF GRAVITY HEIGHT ABOVE DECK, WHOLE RIG
RIG A
RIG B
LOADED
6.8 FT
6.8 FT
EMPTY
4.2 FT
4.2 FT
CHIP DISCHARGE, FREE-FLOWING CHIPS (THORNBURY TEST, 1996)
PLATFORM ANGLE
PAYLOAD MOMENT LEFT ON PLATFORM
0°
100 %
20°
100 %
25°
92 %
30°
75 %
35°
50 %
40°
28 %
45°
12 %
50°
4 %
55°
0 %
63°
0 %
PAYLOAD MOMENT IS LOADED RIG MOMENT LESS EMPTY RIG MOMENT,
AT THE SAME ANGLE. ORIGINAL RELIEF SETTING 1,650 PSI WAS BASED
ON THIS CURVE WITH AN 80,000 LB RIG.
NOTES
1. STOP DISTANCES ARE WITH TRAILER FRAME TOUCHING THE STOP. ADD DISTANCE FROM HINGE TO STOP, SHEET 1.
2. TANDEM WEIGHTS ACT AT THE CENTER OF THE TANDEM.
3. AXLE WEIGHTS FOR EACH LOAD ARE IN THE SCALE LOG.
```

## BR-MH-114\_RevB\_Design\_Requirements.docx

[Open the file](inputs/BR-MH-114_RevB_Design_Requirements.docx) · Word document, 39 KB

#### Truck Tipper No. 2: Hydraulic Replacement

Design requirements BR-MH-114, Revision B. Prepared by Kathleen Howell, Plant Engineer. Supersedes Rev A (March 9, 2026).

##### 1. Background

Tipper No. 2 unloads wood chips from tractor-trailers into the live-bottom hopper. The whole rig is driven on, the trailer is backed against the stop at the hinge end, and the platform is raised to 63 degrees by two telescopic cylinders standing in the pit. The hydraulic unit dates from 1996 and has had no major work other than a pump change in 2011. The platform cylinders were rebuilt this winter and go back in as they are.

The tipper was out of service from November 14 to 21, 2025 after the platform racked while coming down, and again from February 16 to 20, 2026 for the cylinder work.

##### 2. Scope of the replacement

- New hydraulic power unit (HPU) in the existing HPU room.

- New valves at the two cylinders in the pit, and new hoses.

- New fluid, flushing and commissioning.

- Not in scope: platform structure, hinge, cylinders, civil work, and the programmable controller, which Bear River will program to the sequence Elkhorn supplies.

##### 3. Requirements

| **No.** | **Requirement**                                                                                                                                                                                                 |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Raise any load in the log of record (Tipper_Log_2025-26.csv) to 63 degrees without stalling.                                                                                                                    |
| R2      | Raise time, 0 to 63 degrees, for any load in the log: 150 seconds or less.                                                                                                                                      |
| R3      | Lower time, 63 to 0 degrees, with an empty rig on the platform: 90 seconds or less.                                                                                                                             |
| R4      | Raise time plus lower time: 240 seconds or less.                                                                                                                                                                |
| R5      | The platform can be lowered from any angle with any load in the log still in the trailer. Speed shall not rise with load.                                                                                       |
| R6      | On emergency stop, loss of control power, or failure of any pipe or hose, the platform stops and stays. When stopped with any load, cylinder travel shall not exceed 1 inch in one hour.                        |
| R7      | On loss of plant power, one person in the HPU room can bring the platform down from any angle under control, in 15 minutes or less.                                                                             |
| R8      | The limits in the Feather Structural letter of December 5, 2025 apply at all times, including under R6 and R7.                                                                                                  |
| R9      | No limit in the Valley Cylinder report 25-1187 shall be exceeded, in either direction of travel.                                                                                                                |
| R10     | Power comes from bucket 3F of MCC-4 and no other 480 V source. See the note from Larry Wagner. No motor shall be loaded above nameplate horsepower at any point in the cycle. Service factor is not to be used. |
| R11     | No solenoids, motors or junction boxes in the pit. It floods most winters. Position sensors rated IP67 are acceptable.                                                                                          |
| R12     | Outdoor and HPU room air temperature: 26 to 108 F. The first truck of the morning is not to wait for oil to warm.                                                                                               |
| R13     | At 108 F, 8 trucks an hour for a 10-hour shift with the main motor left running: tank oil 140 F or less.                                                                                                        |
| R14     | The fluid shall satisfy the letter from Pacific Timber & Energy Mutual dated January 20, 2026.                                                                                                                  |
| R15     | The HPU shall go in through the existing door in one piece and sit on the existing pad.                                                                                                                         |
| R16     | Components shall come from Elkhorn's preferred list, with complete model numbers, so spares can be shared. Anything not on the list needs a stated reason.                                                      |
| R17     | The existing 2-inch trunk pipe and the spare tubes in the trench may be reused if they suit.                                                                                                                    |
| R18     | The specification shall include factory and site acceptance tests with numerical pass limits.                                                                                                                   |

##### 4. Reference documents

- BR-MH-101, Tipper No. 2 arrangement and rig data, 2 sheets

- BR-H-201, existing hydraulic schematic, 1996

- Tipper_Log_2025-26.csv, log of record, November 3, 2025 to March 27, 2026. Weights are from the certified axle scale. The operator writes the rest.

- Valley Cylinder & Machine report 25-1187, February 24, 2026

- Feather Structural Engineers letter, December 5, 2025

- Pacific Timber & Energy Mutual letter, January 20, 2026

- L. Wagner note on MCC-4 bucket 3F, April 3, 2026

##### 5. Dates

The tipper comes out of service on Monday, August 17, 2026 for ten working days. The HPU is to be at Wheatland, tested, by August 7.

##### 6. Revision record

| **Rev** | **Date**   | **Change**                                                                    |
|---------|------------|-------------------------------------------------------------------------------|
| A       | 03/09/2026 | First issue.                                                                  |
| B       | 04/06/2026 | R4 added. R7 time limit added. R11 changed after the pit flooded in February. |

## EFP\_D\_Border.dxf

[Open the file](inputs/EFP_D_Border.dxf) · CAD drawing (DXF), 43 KB

```
Drawing with 48 objects on the layers 0, Defpoints, HYD-WORK, HYD-RET, HYD-PILOT, HYD-DRAIN, HYD-ENCL, HYD-SYM, TEXT, BORDER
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
A
A
B
B
C
C
D
D
ELKHORN FLUID POWER & DRIVE, INC.   SACRAMENTO, CA
CUSTOMER
TITLE
DRAWN / DATE
CHECKED
DWG NO.
SCALE
SHEET / REV
REV
DATE
DESCRIPTION
STATUS
```

## EFP\_Drafting\_Standard\_DS-07.pdf

[Open the file](inputs/EFP_Drafting_Standard_DS-07.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
DS-07 Rev 4
Page 1
Elkhorn Fluid Power & Drive, Inc.
Drafting Standard DS-07, Fluid Power Schematics    Rev 4, August 11, 2025    Custodian: Alan Mejia
1. Sheet
ANSI D, 34 x 22 in, landscape, border and title block from EFP_D_Border.dxf. One sheet per circuit
where it fits. Smallest lettering 0.10 in on the D sheet. It must still read when printed at 11 x 17.
2. Symbols and layout
Symbols to ISO 1219-1, layout to ISO 1219-2. Draw every valve in its at-rest, de-energized position.
Cylinders at the top, power unit at the bottom. Put a chain-line box around each assembly that ships as
one piece, and name it. Avoid crossings. Show a dot at every junction.
3. Lines
Line
Style
Layer
Weight, mm
Pressure and working
Continuous
HYD-WORK
0.50
Return and suction
Continuous
HYD-RET
0.50
Pilot
Dashed
HYD-PILOT
0.30
Drain
Short dashed
HYD-DRAIN
0.30
Assembly box
Chain
HYD-ENCL
0.30
Symbols
Continuous
HYD-SYM
0.35
Text, tags
Continuous
TEXT
0.25
Border, title block
Continuous
BORDER
0.70
4. Tags
Each component has one tag: a letter code and number, such as P1, M1, RV1, SV1, CY1. The same tag
is used in the bill of material, the specification and the control sequence.
5. What goes on the sheet
•
Setting beside every adjustable component, with units.
•
Size beside every line, and flow where it is not obvious.
•
Port letters on valves and manifolds.
•
Bill of material: tag, quantity, description, full model number.
•
Solenoid table: each step of the machine cycle, every solenoid and motor, on or off.
•
Notes: fluid, cleanliness, test pressures, references.
6. Numbering and release
Drawing number is the quote or job number followed by -H1, -H2 and so on. First issue for customer
approval is Rev A, stamped FOR APPROVAL in the revision block. Leave CHECKED and

--- page 2 of 2 ---
DS-07 Rev 4
Page 2
APPROVED blank. The checker is Alan Mejia and the approver is Russell Cooper.
7. Files
PDF plotted from the DXF, vector, not a picture. DXF in R2010 format or later, 1 drawing unit = 1
inch, with the layers in section 3.
```

## EFP\_Preferred\_Components\_PCL-26.xlsx

[Open the file](inputs/EFP_Preferred_Components_PCL-26.xlsx) · Excel workbook, 18 KB

**Sheet: Read me**

- Elkhorn Fluid Power &amp; Drive, Inc.  Sacramento, CA
- Preferred Components List PCL-26, rev 2, 03/02/2026
- Items on this list are stocked or on a supply agreement. List price is US\$ each, net to Elkhorn, for estimating only.
- Lead time is weeks after receipt of order.
- Ratings are the maker's continuous ratings unless noted. Flow figures are at 1,780 rpm and 120 F.
- Model numbers must be written in full, including the suffix.
- Price and stock questions: inside sales. Application questions: Russell Cooper.

**Sheet: Pumps**

| Pumps |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |   |   |   |   |   |
| Model | Type | Displ. cc/rev | Displ. in3/rev | Delivered flow gpm, 1,780 rpm, 1,500 psi | Max speed rpm, flooded suction, mineral oil and HFD | Max speed rpm, flooded suction, HFC | Max continuous psi, mineral | Max continuous psi, HFD | Max continuous psi, HFC | List price | Lead, weeks |
| KV-100 | Axial piston, variable | 100 | 6.1 | 44.5 | 2200 | 1800 | 3600 | 3600 | 2000 | 6120 | 6 |
| KV-140 | Axial piston, variable | 140 | 8.54 | 62 | 2000 | 1800 | 3600 | 3600 | 2000 | 7480 | 6 |
| KV-180 | Axial piston, variable | 180 | 10.98 | 79.6 | 1900 | 1600 | 3600 | 3600 | 2000 | 9310 | 8 |
| KV-210 | Axial piston, variable | 210 | 12.82 | 93.4 | 1800 | 1450 | 3600 | 3600 | 2000 | 10740 | 8 |
| KV-270 | Axial piston, variable | 270 | 16.48 | 120.1 | 1500 | 1200 | 3600 | 3600 | 2000 | 13900 | 12 |
| VT-118/65 | Vane, fixed, tandem | 194 / 107 | 11.8 / 6.5 | 86.5 / 46.5 | 1800 | 1200 | 2500 | 2300 | 2000 | 3890 | 4 |
| VT-65/65 | Vane, fixed, tandem | 107 / 107 | 6.5 / 6.5 | 46.5 / 46.5 | 1800 | 1200 | 2500 | 2300 | 2000 | 3610 | 4 |
| GF-55 | Gear, fixed | 124 | 7.57 | 52 | 2400 | 1800 | 3000 | 3000 | 2000 | 1640 | 2 |
| GF-95 | Gear, fixed | 212 | 12.94 | 92 | 2000 | 1500 | 3000 | 3000 | 2000 | 2280 | 3 |
| KV control suffix:  -C pressure compensator;  -CR remote pressure compensator (pilot port Vp; vented standby 290 psi);  -CL compensator + torque limiter;  -CLR remote compensator + torque limiter.  Torque limiter is adjustable, 30 to 125 hp at 1,780 rpm. |   |   |   |   |   |   |   |   |   |   |   |
| KV viscosity: 1,000 cSt max cold start, unloaded; 250 cSt max on load; 16 to 60 cSt best running range.  KV suction: 12 psia min at pump inlet. |   |   |   |   |   |   |   |   |   |   |   |
| KV overall efficiency with HFD-U at 120 F:  250 psi 0.70;  500 psi 0.80;  1,000 psi 0.86;  1,500 psi 0.88;  2,000 psi 0.88;  2,500 psi 0.87.  Volumetric efficiency about 0.95. |   |   |   |   |   |   |   |   |   |   |   |
| VT and GF overall efficiency, 1,000 to 2,000 psi: 0.85.   Tandem flows are listed large section / small section, common shaft. |   |   |   |   |   |   |   |   |   |   |   |
| KV-270 above 1,500 rpm needs a boosted inlet. Not stocked. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Motors**

| Motors, 460 V 3-phase 60 Hz, 4-pole, TEFC, premium efficiency |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |   |   |
| Model | hp | rpm | NEMA frame | Full-load amps (NEC Table 430.250) | Service factor | Efficiency | List price | Lead, weeks |
| TE-3 | 3 | 1750 | 182T | 4.8 | 1.15 | 0.895 | 690 | 1 |
| TE-5 | 5 | 1750 | 184T | 7.6 | 1.15 | 0.895 | 810 | 1 |
| TE-7.5 | 7.5 | 1780 | 213T | 11 | 1.15 | 0.917 | 1080 | 1 |
| TE-10 | 10 | 1780 | 215T | 14 | 1.15 | 0.917 | 1290 | 1 |
| TE-40 | 40 | 1780 | 324T | 52 | 1.15 | 0.941 | 4150 | 2 |
| TE-50 | 50 | 1780 | 326T | 65 | 1.15 | 0.945 | 4880 | 2 |
| TE-60 | 60 | 1780 | 364T | 77 | 1.15 | 0.95 | 6710 | 3 |
| TE-75 | 75 | 1780 | 365T | 96 | 1.15 | 0.954 | 8060 | 3 |
| TE-100 | 100 | 1780 | 405T | 124 | 1.15 | 0.954 | 10420 | 4 |
| TE-125 | 125 | 1780 | 444T | 156 | 1.15 | 0.954 | 13700 | 6 |

**Sheet: Reservoirs**

| Reservoirs, carbon steel, epoxy lined, with side shelf for one pump-motor |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |   |   |   |   |   |
| Model | Nominal gal | Inside length in | Inside width in | Inside height in | Top working level, in above floor | Lowest working level, in above floor | Skid width overall in | Skid length overall in | Suction flange sizes offered | List price | Lead, weeks |
| RT-200 | 200 | 66 | 32 | 26 | 23 | 11 | 40 | 74 | 2, 3 | 3950 | 5 |
| RT-300 | 300 | 84 | 36 | 26 | 23 | 11 | 44 | 92 | 2, 3, 4 | 4880 | 5 |
| RT-400 | 400 | 96 | 42 | 28 | 25 | 11 | 50 | 104 | 3, 4 | 6140 | 6 |
| RT-500 | 500 | 108 | 54 | 28 | 25 | 11 | 62 | 118 | 3, 4, 5 | 7720 | 8 |
| Lowest working level is the cover needed over the suction strainer at rated pump flow. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Valves**

| Valves |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |
| Model | Description | Rated flow gpm | Max psi | Data | List price | Lead, weeks |
| PC-150 | Pilot-operated check, 1-1/2 in Code 61, subplate or port mount | 100 | 5000 | Pilot ratio 4:1. Pilot piston chamber drains internally to the outlet port. | 412 | 2 |
| PC-150-Y | Pilot-operated check, 1-1/2 in Code 61, subplate or port mount | 100 | 5000 | Pilot ratio 4:1. Pilot piston chamber drains to separate port Y, 1/4 in. | 455 | 3 |
| VF-150-(set) | Velocity fuse, 1-1/2 in, port mount | see suffix | 5000 | Factory set, not adjustable. Suffix is closing flow: -55, -70, -80, -100 or -120 gpm, +/-8%. Free flow in reverse. Resets on pressure equalizing. | 238 | 2 |
| FC-125 | Flow control, pressure compensated, adjustable, with reverse check, 1-1/2 in | 10 to 125 | 3000 | +/-5% of setting. Needs 150 psi across valve. | 690 | 3 |
| FC-60 | Flow control, pressure compensated, adjustable, with reverse check, 1 in | 3 to 60 | 3000 | +/-5% of setting. Needs 120 psi across valve. | 385 | 2 |
| PV-150 | Solenoid poppet valve, 2-way, normally closed, 1-1/2 in, 24 VDC | 150 | 3500 | Leakage 5 drops/min. Suffix -M adds push-and-twist manual override. | 520 | 2 |
| PV-60 | Solenoid poppet valve, 2-way, normally closed, 1 in, 24 VDC | 60 | 3500 | Suffix -M adds push-and-twist manual override. | 310 | 1 |
| DV-03-2A | Directional valve, D03, 2-position, spring offset, 24 VDC | 15 | 4600 | Offset: P blocked, A to T. Energized: P to A. Push-pin manual override. | 165 | 1 |
| DV-03-C2 | Directional valve, D03, 3-position, spring centered, 24 VDC | 15 | 4600 | Center: all ports blocked. | 182 | 1 |
| DV-03-C4 | Directional valve, D03, 3-position, spring centered, 24 VDC | 15 | 4600 | Center: P blocked, A and B to T. | 182 | 1 |
| DV-08-C2 | Directional valve, D08, pilot operated, 3-position, 24 VDC | 150 | 4600 | Center: all ports blocked. | 1240 | 3 |
| DV-08-C4 | Directional valve, D08, pilot operated, 3-position, 24 VDC | 150 | 4600 | Center: P blocked, A and B to T. | 1240 | 3 |
| RV-125 | Relief valve, pilot operated, 1-1/2 in | 125 | 5000 | Adjustable 300 to 3,000 psi. Full-flow pressure about 75 psi over cracking. | 365 | 2 |
| RV-10 | Relief valve, direct acting cartridge, tamper resistant | 10 | 5000 | Adjustable 500 to 3,500 psi. | 118 | 1 |
| PR-03 | Pressure reducing / relieving valve, D03 sandwich | 10 | 4600 | Adjustable 100 to 1,500 psi. | 210 | 2 |
| CV-150 | Check valve, 1-1/2 in | 110 | 5000 | Cracks at 5 psi. | 145 | 1 |
| CV-200 | Check valve, 2 in | 200 | 5000 | Cracks at 5 psi. | 210 | 1 |
| CV-038 | Check valve, 3/8 in | 12 | 5000 | Cracks at 5 psi. | 38 | 1 |
| RFD-2-50 | Rotary flow divider, 2 gear sections, 1-1/2 in | 30 to 125 total | 3000 | Division accuracy +/-4%. | 2180 | 6 |
| All valves listed are available with NBR (standard) or FKM seals (suffix /V). Prices are for NBR. |   |   |   |   |   |   |

**Sheet: Filters**

| Filters and breathers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |
| Model | Description | Rated flow gpm at 32 cSt | Clean element drop at rated flow, psi | Bypass / indicator | List price | Lead, weeks |
| RF-60 | Return filter, tank top, 10 micron absolute | 60 | 8 | 25 psi bypass, visual + switch | 385 | 1 |
| RF-150 | Return filter, tank top, 10 micron absolute | 150 | 8 | 25 psi bypass, visual + switch | 640 | 2 |
| RF-250 | Return filter, tank top, 10 micron absolute | 250 | 8 | 25 psi bypass, visual + switch | 985 | 3 |
| PF-100 | Pressure filter, 4,500 psi, 6 micron absolute | 100 | 15 | 90 psi bypass, visual + switch | 1120 | 2 |
| BR-10 | Desiccant breather, 10 scfm | 10 scfm |   | 3 micron | 62 | 1 |
| BR-25 | Desiccant breather, 25 scfm | 25 scfm |   | 3 micron | 98 | 1 |
| BR-60 | Desiccant breather, 60 scfm | 60 scfm |   | 3 micron | 155 | 1 |

**Sheet: Offline loops**

| Offline filter-cooler loops (pump, filter, air cooler, one motor drives pump and fan) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |   |
| Model | Motor hp | Full-load amps, 460 V | Loop flow gpm | Heat removed, BTU/hr per deg F (tank oil minus ambient air) | Filter | List price | Lead, weeks |
| OL-10 | 3 | 4.8 | 10 | 800 | 3 micron absolute | 3240 | 4 |
| OL-20 | 5 | 7.6 | 20 | 1650 | 3 micron absolute | 4460 | 4 |
| OL-30 | 7.5 | 11 | 30 | 2500 | 3 micron absolute | 6120 | 6 |

**Sheet: Fluids**

| Hydraulic fluids, 55-gal drums |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |   |   |   |   |   |   |   |   |
| Model | Base | Class | Specific gravity | cSt at 26 F | cSt at 60 F | cSt at 104 F | cSt at 120 F | cSt at 140 F | FM Approved less-flammable | US\$ per gal | Lead, weeks |
| AW-46 | Mineral oil, anti-wear | ISO HM | 0.87 | 780 | 178 | 46 | 31 | 21 | No | 9.4 | 2 |
| HG-46 | Water glycol, 43% water | ISO HFC | 1.08 | 380 | 130 | 46 | 34 | 24 | Yes | 13.8 | 3 |
| PE-46 | Polyol ester, synthetic | ISO HFD-U | 0.92 | 370 | 129 | 46 | 34 | 24 | Yes | 27.5 | 3 |
| TX-46 | Phosphate ester | ISO HFD-R | 1.13 | 1600 | 238 | 46 | 29 | 18 | Yes | 41 | 3 |
| Seal and coating compatibility is not listed here. Check it for each job. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Accessories**

| Accessories |   |   |   |
|---|---|---|---|
| Elkhorn Fluid Power &amp; Drive, Inc.   Preferred Components List PCL-26, rev 2, 03/02/2026 |   |   |   |
| Model | Description | List price | Lead, weeks |
| HT-3 | Immersion heater, 3 kW, 480 V 3-phase, 3.6 A, 10 W/in2, with thermostat | 540 | 2 |
| HT-6 | Immersion heater, 6 kW, 480 V 3-phase, 7.2 A, 10 W/in2, with thermostat | 760 | 2 |
| LS-4 | Level and temperature transmitter, 4-20 mA, with display and 2 switch outputs | 395 | 2 |
| PT-5 | Pressure transmitter, 0 to 5,000 psi, 4-20 mA, 1/4 in SAE | 185 | 1 |
| PG-3 | Pressure gauge, 0 to 3,000 psi, 4 in, glycerin filled | 58 | 1 |
| DW-50 | Draw-wire position sensor, 0 to 50 ft, 4-20 mA, IP67, +/-0.1% | 890 | 4 |
| IN-2 | Inclinometer, 4-20 mA, IP67 | 420 | 3 |
| HP-2 | Hand pump, 0.5 in3/stroke, 3,000 psi, with release valve and 1 gal tank | 310 | 1 |
| HP-8 | Hand pump, 2.0 in3/stroke, 3,000 psi, double acting | 540 | 2 |
| BU-24 | Battery back-up, 24 VDC, 10 A, 20 min, panel mount | 460 | 2 |
| BV-400-LS | Butterfly valve, 4 in, lockable, with position switch | 390 | 2 |
| BV-300-LS | Butterfly valve, 3 in, lockable, with position switch | 315 | 2 |
| BV-200-HP | Ball valve, 2 in Code 61, 5,000 psi, lockable | 420 | 2 |
| BV-150-HP | Ball valve, 1-1/2 in Code 61, 5,000 psi, lockable | 340 | 2 |
| BV-050-HP | Needle / ball valve, 1/2 in, 5,000 psi, lockable | 74 | 1 |
| TP-14 | Test point with cap, 1/4 in SAE, 6,000 psi | 14 | 1 |
| AC-1 | Accumulator, bladder, 1 gal, 3,000 psi, with safety block | 610 | 3 |
| HA-24-25 | Hose assembly, 1-1/2 in, 3,000 psi, 25 ft, Code 61 ends, NBR tube, steam cleaned and capped | 390 | 1 |
| CP-365 | Pump-motor coupling and bellhousing, 365T | 480 | 2 |
| CP-405 | Pump-motor coupling and bellhousing, 405T | 560 | 2 |

## Feather\_Structural\_Letter\_2025-12-05.pdf

[Open the file](inputs/Feather_Structural_Letter_2025-12-05.pdf) · PDF, 3 KB

```
Feather Structural Engineers   File 25-212
Page 1
Feather Structural Engineers
Marysville, California
December 5, 2025
Our file 25-212
Kathleen Howell, Plant Engineer
Bear River Renewable Power, LLC
Wheatland, California
Subject: Truck Tipper No. 2, racking event of November 14, 2025
Dear Ms. Howell:
We inspected the platform on November 17 and 18 and reviewed the repair on November 21. While the
platform was coming down with an empty Rig A on it, the right cylinder stopped at about 38 degrees.
The left cylinder kept retracting. Mr. Boyd stopped the platform by hand. By tape, the left cylinder was
then 7 inches shorter than the right.
Two fillet welds at the hinge-end torque tube cracked and have been repaired. The main beams and
hinge pins are straight and the repair is sound. The platform may be returned to its original loads.
The two cylinders lift at the outer main beams, 10 feet 6 inches apart. The platform ties them together,
but it is an open frame and it twists. We calculated the twist the repaired frame can take:
Condition
Limit
Difference in extension between the two cylinders, any normal operation
1.0 inch
Difference in extension, any fault, stop or emergency lowering
3.0 inches
Platform carried by one cylinder alone, with or without a rig
Not permitted, at any angle
With equal pressure at both cylinders and the rig inside the curb rails, the frame itself keeps the
difference under half an inch. The trouble on November 14 came from one cylinder being stopped
while the other was free to move.
These limits are for the structure only. How the hydraulic system meets them is for your hydraulic
contractor.
Sincerely,
Austin Dunn, P.E.
Principal
```

## MCC-4\_Bucket\_3F\_note.txt

[Open the file](inputs/MCC-4_Bucket_3F_note.txt) · text, 1 KB

```
From: Larry Wagner, E&I Supervisor, Bear River Renewable Power
To: Applications Desk <applications@elkhornfluidpower.com>
Cc: Kathleen Howell
Date: Friday, April 3, 2026 2:48 PM
Subject: Tipper 2 HPU power, MCC-4 bucket 3F

You asked what you can hang on 3F. Here it is.

  System             480 V, 3-phase, 60 Hz
  Bucket             MCC-4, 3F, 200 A frame
  Feeder             three #1 AWG copper, THWN-2, 1-1/4 in conduit, 310 ft
  Terminations       75 C both ends
  Ampacity           130 A (75 C column)
  On it now          60 hp tipper pump, nothing else

The feeder is what limits you. The conduit is full and runs under the
truck road, so it is not getting pulled this year. Everything on your
skid with a 480 V plug on it comes off this one feeder. I size feeders
to NEC 430.24 with table amps, not motor nameplate amps, and I will
check your load schedule the same way before I sign for it. Put the
schedule in the specification.

The bucket gets a new breaker and a distribution block for whatever
starters you need. Reduced voltage start for anything 50 hp and up.

I have no other 480 V within 600 ft.

Larry
```

## Pacific\_Timber\_Mutual\_Letter\_2026-01-20.pdf

[Open the file](inputs/Pacific_Timber_Mutual_Letter_2026-01-20.pdf) · PDF, 3 KB

```
Pacific Timber & Energy Mutual   Recommendation 25-07
Page 1
Pacific Timber & Energy Mutual Insurance
Loss Prevention, Western Region
January 20, 2026
Account 60-11873, Wheatland, California
Kathleen Howell, Plant Engineer
Bear River Renewable Power, LLC
Subject: Recommendation 25-07, hydraulic fluid at fuel receiving
Dear Ms. Howell:
This follows my visit of December 11 and 12. Tippers No. 1 and No. 2 each hold more than 100 gallons
of mineral oil within 50 feet of the fuel hopper. The hydraulic rooms have no sprinklers. A broken line
would spray oil toward dry fuel and hot conveyor bearings. The fire at Tipper No. 1 in 2022 started this
way.
Recommendation 25-07. When either hydraulic system is next replaced or given major repair:
1
Fill it with an FM Approved less-flammable hydraulic fluid.
2
Remove the mineral oil from all parts that stay in service. Mineral oil left in the new fluid shall not
exceed the fluid maker's limit, and in no case 3 percent by volume. Keep the test result.
3
Arrange the pump to stop automatically on low reservoir level and on heat detection at the
hydraulic room. Bear River will supply the heat detector contact.
4
Put hose and pipe joints in the pit and hydraulic room where they can be inspected monthly.
Automatic sprinklers over both areas would be accepted in place of item 1. I understand from our call
that Bear River does not plan to install them before 2028.
We ask for confirmation in writing once the work is done. Until then the account carries the higher
deductible for fuel receiving.
Sincerely,
Otis Hanson
Senior Loss Prevention Consultant
```

## Site\_Survey\_Q-26-0417.docx

[Open the file](inputs/Site_Survey_Q-26-0417.docx) · Word document, 87 KB

#### Site Survey: Bear River Tipper No. 2

Surveyed by Alexander Ford, Field Service, Thursday, April 2, 2026, 7:30 to 1:15. With Jorge Boyd, fuel yard lead.

##### HPU room

(picture)

Block building, unheated, louvered. Single door, 52 in clear width, 84 in high, sill 4 in. Nothing else opens wide enough. Pad is 9 ft 0 in by 6 ft 0 in with a 6 in curb all round. Floor is sound. Room is about 35 ft from the hopper edge, and the door faces it.

##### Existing unit

| **Item**                  | **Found**                                                                                                                                                             |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pump                      | GF-55 gear pump, fixed, changed 2011. 52 gpm by flow meter.                                                                                                           |
| Motor                     | 60 hp, 1,780 rpm, TEFC. 71 A at the stall.                                                                                                                            |
| Relief                    | Set 1,650 psi by our gauge. Lead seal from 1996 still on it.                                                                                                          |
| Reservoir                 | 300 gal nameplate. Jorge keeps it filled to the cover. Sight glass is empty with the platform up, and the pump growls for the last few degrees. Paint flaking inside. |
| Lowering valve            | Solenoid valve to tank through a 1-1/2 in gate valve jammed part open. Jorge says somebody found the spot years ago and nobody touches it.                            |
| Cooler                    | None. Strip thermometer on the tank has stuck at its high mark, 171 F. Jorge: last August.                                                                            |
| Oil                       | AW 46 mineral oil. Dark. Sample taken, 21/19/16.                                                                                                                      |
| Timed run, empty platform | Raise 3 min 41 s, lower 2 min 10 s, 0 to 63 degrees                                                                                                                   |

##### Trunk line and trench

One 2 in Schedule 80 A106 Grade B line, 140 ft from the pad to a tee in the pit, socket welded, forged fittings. Six 90-degree elbows. UT readings at eight spots, 0.205 to 0.221 in wall. No weeps. It carries oil both ways, up and down.

Two spare 1/2 in x 0.065 in 316 stainless tubes run the same route, capped both ends. They were put in for a grease system in 2011 and never used. I put 3,000 psi nitrogen on each for ten minutes, no drop.

##### Pit

From the tee, one 25 ft run of 1-1/2 in hose goes to each cylinder. Hoses are dated 2009 and the covers are cracked. There was 14 in of water at the low end and a tide line at about 3 ft. Cylinder ports are about 2 ft 6 in above the pit floor.

| **Location**        | **Valve tag** | **Condition**                                                                                         |
|---------------------|---------------|-------------------------------------------------------------------------------------------------------|
| Right cylinder port | VF-150-55     | Velocity fuse. Free. Date code 1996.                                                                  |
| Left cylinder port  | VF-150-120    | Velocity fuse. Free. Date code 2019. Jorge says the old one leaked and this was what the counter had. |

There is no other valve at either cylinder. With the pump off and the platform up, it is held by the lowering valve in the HPU room. Jorge props it with two timbers when they work under it.

##### Controls

Bear River is putting in a new controller. Larry Wagner has allowed us 16 DI, 12 relay DO and 8 analog inputs, 24 VDC. The panel has no battery. 120 V control power comes from lighting panel LP-2, 15 A, control and 24 VDC supply only.

##### Open

None. Nothing further needed from site.

## Tipper\_Log\_2025-26.csv

[Open the file](inputs/Tipper_Log_2025-26.csv) · CSV table, 119 KB

| Ticket | Date | Time\_In | Hauler | Rig | Fuel | Moist\_pct | Steer\_lb | Drive\_lb | Trailer\_lb | Gross\_lb | Tare\_lb | Net\_lb | Raise\_sec | Max\_Angle\_deg | Broke\_Free\_deg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48211 | 11/03/2025 | 06:19 | Yuba Gold Transport | B | Almond orchard chip | 21.2 | 12120 | 32080 | 31780 | 75980 | 32520 | 43460 | 218 | 60 |   |
| 48212 | 11/03/2025 | 07:02 | Yuba Gold Transport | B | Wet bark / sawdust | 55.4 | 12240 | 32720 | 31940 | 76900 | 32540 | 44360 | 230 | 63 |   |
| 48213 | 11/03/2025 | 07:24 | Pleasant Grove Chip &amp; Haul | B | Almond orchard chip | 31.4 | 12160 | 32720 | 32840 | 77720 | 32800 | 44920 | 217 | 63 |   |
| 48215 | 11/03/2025 | 07:43 | Pleasant Grove Chip &amp; Haul | B | Almond orchard chip | 29.6 | 12240 | 31640 | 29300 | 73180 | 32560 | 40620 | 219 | 58 |   |
| 48216 | 11/03/2025 | 07:55 | Dobbins Bros Logging | A | Urban wood | 16.8 | 11480 | 31860 | 30260 | 73600 | 30240 | 43360 | 218 | 62 |   |
| 48218 | 11/03/2025 | 08:31 | Dobbins Bros Logging | B | Urban wood | 22.2 | 12100 | 31040 | 30680 | 73820 | 32580 | 41240 | 219 | 63 |   |
| 48219 | 11/03/2025 | 08:41 | Lassen Ridge Trucking | B | Walnut orchard chip | 31.2 | 12040 | 32720 | 31920 | 76680 | 33000 | 43680 | 212 | 58 |   |
| 48220 | 11/03/2025 | 08:51 | Sutter Buttes Hauling | A | Urban wood | 20.7 | 11620 | 30240 | 30180 | 72040 | 30360 | 41680 | 222 | 63 |   |
| 48221 | 11/03/2025 | 09:30 | Yuba Gold Transport | B | Wet bark / sawdust | 55.9 | 12060 | 32760 | 33160 | 77980 | 32640 | 45340 | 221 | 60 |   |
| 48222 | 11/03/2025 | 10:08 | Orchard Recovery Inc | B | Almond orchard chip | 26.3 | 12120 | 33000 | 31780 | 76900 | 32420 | 44480 | 216 | 63 |   |
| 48223 | 11/03/2025 | 10:49 | Yuba Gold Transport | B | Almond orchard chip | 25.4 | 12220 | 31060 | 30780 | 74060 | 32920 | 41140 | 224 | 63 |   |
| 48225 | 11/03/2025 | 11:31 | Lassen Ridge Trucking | B | Almond orchard chip | 26.2 | 12300 | 31920 | 31980 | 76200 | 32440 | 43760 | 222 | 63 |   |
| 48227 | 11/03/2025 | 12:02 | Yuba Gold Transport | B | Wet bark / sawdust | 56.5 | 12040 | 31860 | 30180 | 74080 | 32480 | 41600 | 220 | 62 | 44 |
| 48228 | 11/03/2025 | 12:39 | Pleasant Grove Chip &amp; Haul | A | Almond orchard chip | 32.3 | 11620 | 33000 | 33280 | 77900 | 30440 | 47460 | 218 | 63 | 40 |
| 48230 | 11/03/2025 | 13:20 | Yuba Gold Transport | A | Walnut orchard chip | 33.0 | 11680 | 29420 | 28840 | 69940 | 30580 | 39360 | 215 | 58 |   |
| 48231 | 11/04/2025 | 06:15 | Pleasant Grove Chip &amp; Haul | A | Forest thinnings | 45.4 | 11740 | 32960 | 31940 | 76640 | 30000 | 46640 | 225 | 63 |   |
| 48232 | 11/04/2025 | 06:46 | Orchard Recovery Inc | A | Almond orchard chip | 24.7 | 11860 | 33880 | 33080 | 78820 | 30580 | 48240 | 222 | 63 |   |
| 48233 | 11/04/2025 | 07:07 | Dobbins Bros Logging | A | Wet bark / sawdust | 53.9 | 11800 | 32500 | 33080 | 77380 | 30660 | 46720 | 222 | 60 |   |
| 48234 | 11/04/2025 | 07:33 | Lassen Ridge Trucking | A | Almond orchard chip | 28.5 | 11720 | 30100 | 29840 | 71660 | 30440 | 41220 | 227 | 62 |   |
| 48235 | 11/04/2025 | 07:50 | Lassen Ridge Trucking | A | Almond orchard chip | 27.8 | 11580 | 33040 | 32720 | 77340 | 30220 | 47120 | 224 | 63 |   |
| 48236 | 11/04/2025 | 08:30 | Orchard Recovery Inc | A | Forest thinnings | 43.8 | 11600 | 32200 | 30620 | 74420 | 30540 | 43880 | 205 | 47 |   |
| 48237 | 11/04/2025 | 08:56 | Lassen Ridge Trucking | A | Forest thinnings | 40.5 | 12040 | 34080 | 33860 | 79980 | 30140 | 49840 | 230 | 63 |   |
| 48238 | 11/04/2025 | 09:14 | Pleasant Grove Chip &amp; Haul | B | Forest thinnings | 38.3 | 12360 | 33160 | 33260 | 78780 | 32820 | 45960 | 218 | 63 |   |
| 48239 | 11/04/2025 | 10:00 | Dobbins Bros Logging | A | Forest thinnings | 41.3 | 11780 | 33060 | 32860 | 77700 | 30460 | 47240 | 221 | 63 |   |
| 48240 | 11/05/2025 | 06:16 | Sutter Buttes Hauling | A | Almond orchard chip | 29.8 | 11640 | 30440 | 29140 | 71220 | 30100 | 41120 | 223 | 62 | 47 |
| 48241 | 11/05/2025 | 06:54 | Dobbins Bros Logging | A | Urban wood | 16.9 | 11700 | 27840 | 27200 | 66740 | 30460 | 36280 | 215 | 63 |   |
| 48242 | 11/05/2025 | 07:06 | Yuba Gold Transport | B | Forest thinnings | 49.5 | 12140 | 30740 | 31900 | 74780 | 32700 | 42080 | 221 | 63 |   |
| 48243 | 11/05/2025 | 07:19 | Orchard Recovery Inc | A | Forest thinnings | 44.3 | 11500 | 32360 | 32120 | 75980 | 30560 | 45420 | 220 | 63 | 41 |
| 48244 | 11/05/2025 | 07:55 | Orchard Recovery Inc | A | Almond orchard chip | 22.3 | 11680 | 33500 | 33540 | 78720 | 30700 | 48020 | 226 | 63 |   |
| 48245 | 11/05/2025 | 08:21 | Orchard Recovery Inc | B | Forest thinnings | 43.5 | 11860 | 32280 | 31500 | 75640 | 32500 | 43140 | 216 | 58 |   |
| 48247 | 11/05/2025 | 09:02 | Orchard Recovery Inc | B | Almond orchard chip | 26.3 | 12120 | 33040 | 32920 | 78080 | 32500 | 45580 | 221 | 63 |   |
| 48248 | 11/05/2025 | 09:29 | Dobbins Bros Logging | B | Almond orchard chip | 25.7 | 12220 | 31520 | 30160 | 73900 | 32660 | 41240 | 223 | 63 |   |
| 48249 | 11/05/2025 | 09:53 | Pleasant Grove Chip &amp; Haul | A | Almond orchard chip | 26.4 | 11700 | 33740 | 32460 | 77900 | 30260 | 47640 | 228 | 62 |   |
| 48250 | 11/05/2025 | 10:06 | Pleasant Grove Chip &amp; Haul | B | Almond orchard chip | 26.1 | 12220 | 32780 | 32800 | 77800 | 32340 | 45460 | 223 | 63 |   |
| 48251 | 11/05/2025 | 10:46 | Yuba Gold Transport | A | Forest thinnings | 39.0 | 11700 | 32140 | 31980 | 75820 | 30540 | 45280 | 223 | 62 |   |
| 48252 | 11/05/2025 | 11:08 | Orchard Recovery Inc | A | Urban wood | 18.4 | 11640 | 29700 | 28600 | 69940 | 30300 | 39640 | 220 | 63 |   |
| 48254 | 11/06/2025 | 06:40 | Sutter Buttes Hauling | B | Walnut orchard chip | 25.2 | 12040 | 32040 | 31100 | 75180 | 32580 | 42600 | 226 | 63 |   |
| 48256 | 11/06/2025 | 07:09 | Lassen Ridge Trucking | B | Forest thinnings | 43.3 | 12280 | 31600 | 31800 | 75680 | 32800 | 42880 | 225 | 63 |   |
| 48257 | 11/06/2025 | 07:53 | Dobbins Bros Logging | A | Urban wood | 20.4 | 11480 | 32200 | 31060 | 74740 | 30280 | 44460 | 224 | 62 |   |
| 48258 | 11/06/2025 | 08:35 | Pleasant Grove Chip &amp; Haul | B | Walnut orchard chip | 28.9 | 12220 | 34100 | 32140 | 78460 | 32820 | 45640 | 224 | 62 |   |
| 48259 | 11/06/2025 | 09:09 | Orchard Recovery Inc | B | Forest thinnings | 47.2 | 12200 | 32080 | 31900 | 76180 | 32520 | 43660 | 217 | 63 |   |
| 48261 | 11/06/2025 | 09:30 | Lassen Ridge Trucking | A | Urban wood | 19.2 | 11760 | 31480 | 29900 | 73140 | 30520 | 42620 | 221 | 63 |   |
| 48262 | 11/06/2025 | 10:14 | Orchard Recovery Inc | B | Urban wood | 22.6 | 11920 | 30660 | 28780 | 71360 | 32840 | 38520 | 221 | 63 |   |
| 48264 | 11/06/2025 | 10:31 | Lassen Ridge Trucking | A | Wet bark / sawdust | 53.4 | 11840 | 32220 | 31700 | 75760 | 30320 | 45440 | 197 | 47 |   |
| 48266 | 11/06/2025 | 11:08 | Orchard Recovery Inc | B | Forest thinnings | 46.0 | 12280 | 32200 | 32800 | 77280 | 32580 | 44700 | 220 | 63 |   |
| 48267 | 11/06/2025 | 11:52 | Pleasant Grove Chip &amp; Haul | A | Forest thinnings | 39.3 | 11760 | 32340 | 33640 | 77740 | 30540 | 47200 | 221 | 62 | 38 |
| 48268 | 11/06/2025 | 12:15 | Sutter Buttes Hauling | B | Urban wood | 20.9 | 11940 | 27280 | 25640 | 64860 | 33080 | 31780 | 222 | 60 |   |
| 48269 | 11/07/2025 | 06:30 | Yuba Gold Transport | A | Walnut orchard chip | 26.9 | 11900 | 32380 | 32940 | 77220 | 30480 | 46740 | 214 | 58 |   |
| 48270 | 11/07/2025 | 06:57 | Yuba Gold Transport | A | Wet bark / sawdust | 63.1 | 11600 | 31400 | 31540 | 74540 | 30420 | 44120 | 216 | 63 | 48 |
| 48272 | 11/07/2025 | 07:18 | Orchard Recovery Inc | B | Walnut orchard chip | 29.7 | 12120 | 31260 | 31120 | 74500 | 32740 | 41760 | 232 | 63 |   |
| 48273 | 11/07/2025 | 08:03 | Sutter Buttes Hauling | B | Forest thinnings | 43.7 | 12200 | 33020 | 33460 | 78680 | 32660 | 46020 | 218 | 58 |   |
| 48274 | 11/07/2025 | 08:49 | Orchard Recovery Inc | B | Urban wood | 17.0 | 11700 | 26680 | 25280 | 63660 | 32520 | 31140 | 215 | 60 |   |
| 48275 | 11/07/2025 | 09:03 | Dobbins Bros Logging | A | Walnut orchard chip | 28.0 | 11520 | 33500 | 32560 | 77580 | 30180 | 47400 | 211 | 58 |   |
| 48276 | 11/07/2025 | 09:23 | Dobbins Bros Logging | B | Almond orchard chip | 26.2 | 11820 | 31200 | 31060 | 74080 | 32660 | 41420 | 220 | 58 |   |
| 48277 | 11/07/2025 | 10:03 | Yuba Gold Transport | B | Walnut orchard chip | 29.1 | 12140 | 31620 | 30780 | 74540 | 32440 | 42100 | 221 | 63 |   |
| 48278 | 11/07/2025 | 10:23 | Dobbins Bros Logging | A | Wet bark / sawdust | 58.3 | 11580 | 32900 | 32360 | 76840 | 30440 | 46400 | 213 | 58 | 45 |
| 48279 | 11/07/2025 | 10:49 | Yuba Gold Transport | A | Almond orchard chip | 30.3 | 12020 | 33920 | 34040 | 79980 | 30300 | 49680 | 222 | 63 |   |
| 48280 | 11/07/2025 | 11:06 | Sutter Buttes Hauling | A | Urban wood | 23.9 | 11720 | 26520 | 25800 | 64040 | 30340 | 33700 | 216 | 60 |   |
| 48281 | 11/07/2025 | 11:29 | Lassen Ridge Trucking | B | Urban wood | 22.6 | 12000 | 29300 | 28700 | 70000 | 32400 | 37600 | 217 | 62 |   |

… (949 more rows and more columns in the original file)

## Valley\_Cylinder\_Report\_25-1187.pdf

[Open the file](inputs/Valley_Cylinder_Report_25-1187.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Valley Cylinder & Machine   Report 25-1187   February 24, 2026
Page 1
Valley Cylinder & Machine
Stockton, California    Telescopic and large-bore cylinder rebuilding
Rebuild report 25-1187
Customer
Bear River Renewable Power, LLC, Wheatland. Attn: Kathleen Howell
Item
Two telescopic platform cylinders, single acting, 4 moving stages. S/N 9604-R and 9604-L
Received / finished
February 16, 2026 / February 24, 2026
Reported by
Hiroshi Olson, shop foreman
Work done. Both cylinders stripped, all chrome measured, two stage-2 sleeves re-chromed, all seals
and guide rings replaced, reassembled and tested. Both are the same within shop tolerance.
Stage data, as rebuilt
Part
Outside dia., in
Inside dia., in
Stroke, in
Chrome, in
Body (fixed)
12.50
10.75
not plated
Stage 1 sleeve
10.00
8.95
114.0
0.0030
Stage 2 sleeve
8.50
7.45
114.0
0.0035 new
Stage 3 sleeve
7.00
5.95
114.0
0.0030
Stage 4 plunger
5.50
4.25, plugged both ends
114.0
0.0030
Packing for each stage sits in the head gland of the next larger tube and runs on the outside diameter.
Stages extend largest first and come home smallest first. Stop rings carry the stage over at the end of
each stroke.
Materials in contact with fluid
Place
Material
Rod seals, all stages
Polyurethane (AU) U-cup, 90 Shore A
Static O-rings
NBR, 90 Shore A
Wipers
Polyurethane (AU)
Guide rings
Phenolic with fabric
Port flange seal
NBR
Wetted metal
Carbon steel, chrome plate, ductile iron glands

--- page 2 of 2 ---
Valley Cylinder & Machine   Report 25-1187   February 24, 2026
Page 2
Limits for use
Limit
Value
Why
Highest working pressure, each
cylinder
2,250 psi at the port, any
position
Column strength with the plunger out
Proof pressure held at this shop
3,375 psi, 10 minutes, no loss
Stages run out and blocked
Highest flow at the port, each cylinder
60 gpm, going out or coming in
Above this the sleeves strike the stop
rings at stage change hard enough to peen
them. Both sets showed it.
Port
1-1/2 in Code 61 flange, one per
cylinder, at the base
Test record
S/N 9604-R
S/N 9604-L
Breakaway, stage 1, no load
38 psi
41 psi
Breakaway, stage 4, no load
96 psi
104 psi
Leakage at 2,250 psi, 10 min
None seen
None seen
Full stroke measured
456.1 in
456.0 in
Shop fluid left in cylinder
AW 46, about 3 gal
AW 46, about 3 gal
Storage. Both cylinders are closed, filled to the port with shop fluid and capped. Bleed screws are at the
top gland of each stage.
Warranty is 24 months from shipment. It covers our seals in fluid suited to the materials listed, inside
the limits above.
Hiroshi Olson
Shop Foreman
```
