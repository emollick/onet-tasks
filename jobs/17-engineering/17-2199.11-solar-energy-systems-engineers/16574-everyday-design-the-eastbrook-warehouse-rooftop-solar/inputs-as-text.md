# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0418\_design\_input\_sheet.docx

[Open the file](inputs/26-0418_design_input_sheet.docx) · Word document, 38 KB

#### PV Design Input Sheet

Ensley-Moore Roofing & Envelope Co., Solar Group. Form SG-04. Job 26-0418. Issued 06/08/2026 by B. Huang.

##### 1. Project

| **Item**          | **Value**                                                                       |
|-------------------|---------------------------------------------------------------------------------|
| Customer          | Eastbrook Restaurant Supply, warehouse and showroom                             |
| Address           | 1180 Oporto-Madrid Blvd S, Birmingham, AL 35210                                 |
| Customer contact  | Karen Kowalski, facilities manager                                              |
| Contract size     | 275.0 kW DC at STC. Contract allows up to 3% over, nothing under.               |
| AC size           | 200 kW AC, four HP-50K-480. Filed with the utility at this size, do not change. |
| Service           | 480Y/277 V, 3-phase, at north wall near grid 6                                  |
| Inverter location | North exterior wall at grade, grid 6 to 7. Settled with customer.               |
| Roof              | New 60 mil white TPO, 240 x 150 ft inside parapet, 24 ft above grade            |

##### 2. Codes and site data

| **Item**                                      | **Value**                                                       |
|-----------------------------------------------|-----------------------------------------------------------------|
| Electrical code                               | NEC 2020. 1000 V DC maximum on the building (690.7).            |
| Fire code                                     | IFC 2021, 1205.3                                                |
| Wind                                          | 107 mph, ASCE 7-16, Risk Category II, Exposure B                |
| Latitude                                      | 33.5° N                                                         |
| Record cold for string sizing                 | -11 °C (ASHRAE extreme annual mean minimum, Birmingham airport) |
| Summer ambient for string sizing              | 34 °C (ASHRAE 2% dry bulb)                                      |
| Cell temperature rise, ballasted 10° over TPO | 35 °C above ambient                                             |

##### 3. Roof layout rules

Clear distances are measured in plan to the nearest edge of any module.

| **Around or along**                | **Keep clear**                                                                                                           | **Basis**                                  |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| Roof perimeter                     | 6 ft from inside face of parapet                                                                                         | Company standard; IFC minimum is 4 ft here |
| Smoke ventilation pathway          | 8 ft wide, parapet to parapet, wherever the array would run more than 150 ft in either direction                         | IFC                                        |
| Roof hatch                         | 4 ft all around                                                                                                          | IFC                                        |
| Walkway pad, hatch to east parapet | 4 ft wide, centered on the pad. This is the fire path from the hatch.                                                    | IFC                                        |
| Rooftop units                      | 3 ft all sides                                                                                                           | Service access                             |
| Skylights, exhaust fans            | 2 ft all sides                                                                                                           | Company standard                           |
| Plumbing vents                     | 1 ft                                                                                                                     | Company standard                           |
| Roof drains                        | Stay off the 4 x 4 ft sump                                                                                               | Warranty                                   |
| Gas pipe                           | 1 ft each side                                                                                                           | Company standard                           |
| Expansion joint                    | 2 ft each side of centerline                                                                                             | Structural engineer                        |
| Shade                              | No direct shade on any module from 10:00 to 14:00 solar time on December 21, from rooftop items or from the row in front | Company standard                           |

Rows run east-west and modules tilt due south.

##### 4. Equipment and order rules

| **Part no.**          | **Description**                       | **Order unit**             | **Spares** |
|-----------------------|---------------------------------------|----------------------------|------------|
| CV-580                | Corvane 580 W module                  | Pallet of 36, full pallets | 1%         |
| HP-50K-480            | Halden 50 kW inverter                 | Each                       | None       |
| HP-RSD-1              | Rapid shutdown device, one per module | Box of 20                  | 2%         |
| KB-T10-10 / -14 / -18 | BR10 tray with link, clamps, bonding  | Bundle of 25               | 2%         |
| KB-WD90               | BR10 wind deflector                   | Bundle of 20               | 2%         |
| KB-SS1                | TPO slip sheet                        | Pack of 50                 | 2%         |
| BLK-4816              | Solid concrete cap block, 32 lb       | Cube of 90                 | 3%         |

Add spares to the installed count, then round up to full order units.

##### 5. Drawing

| **Item**       | **Value**                                                                              |
|----------------|----------------------------------------------------------------------------------------|
| Sheet          | PV-101, Roof PV Array Layout                                                           |
| Size and scale | 24 x 36 in, 1 in = 10 ft                                                               |
| Base           | Roof survey R-100. Keep its layers and origin. Put PV work on new layers starting PV-. |
| Title block    | Company, job, customer and address as on R-100                                         |
| Reviewed by    | R. Ray, P.E. (leave the date blank)                                                    |
| Issue          | Rev A, issued for permit review, 06/11/2026                                            |

## 26-0418\_roof\_survey.dxf

[Open the file](inputs/26-0418_roof_survey.dxf) · CAD drawing (DXF), 90 KB

```
Drawing with 190 objects on the layers 0, Defpoints, A-ROOF-PRPT, A-ROOF-EXPJ, S-GRID, M-ROOF-EQPM, M-ROOF-FANS, A-ROOF-SKYL, A-ROOF-HTCH, P-ROOF-DRAN, P-ROOF-VENT, P-NGAS-PIPE, A-ROOF-WALK, A-ROOF-1974, E-INVT-WALL, A-ANNO-TEXT, A-ANNO-DIMS, A-ANNO-TTLB
Text in the drawing:
1
2
3
4
5
6
7
D
C
B
A
WALKWAY PAD, 3'-0" WIDE, HATCH TO EAST PARAPET (NEW)
2" GAS ON SLEEPERS, 8" HIGH
RTU-1
RTU-2
RTU-3
RTU-4
RTU-5
RTU-6
SK-1
SK-2
SK-3
SK-4
SK-5
SK-6
SK-7
SK-8
EF-1
EF-2
EF-3
EF-4
RH-1
VTR-1
VTR-2
VTR-3
VTR-4
RD-1
RD-2
RD-3
RD-4
RD-5
RD-6
RD-7
RD-8
ORIGINAL 1974 BUILDING
1998 ADDITION
EXPANSION JOINT, 12" COVER, 8" HIGH
INVERTER WALL BELOW (NORTH WALL, AT GRADE)
N
PLAN N = TRUE N
0
10
20
30
40 FT
1" = 10'-0" AT 24 x 36
SURVEY NOTES
1. FIELD MEASURED 05/28/2026 AFTER TEAR-OFF AND
   DRY-IN. DIMENSIONS TO INSIDE FACE OF PARAPET.
2. PARAPET 2'-6" ABOVE FINISHED TPO, ALL SIDES.
3. ROOF 24'-0" ABOVE GRADE. SLOPE 1/4" PER FT TO DRAINS.
4. 4'-0" SQ TAPERED SUMP SHOWN AT EACH DRAIN.
5. HEIGHTS AND COORDINATES OF ALL ITEMS ARE IN
   26-0418_rooftop_schedule.xlsx.
ENSLEY-MOORE ROOFING & ENVELOPE CO.
2750 Vanderbilt Rd, Birmingham, AL
JOB 26-0418   EASTBROOK RESTAURANT SUPPLY
1180 Oporto-Madrid Blvd S, Birmingham, AL 35210
SHEET R-100   ROOF SURVEY, EXISTING CONDITIONS
SURVEYED: B. LAWSON  05/28/2026    DRAWN: B. LAWSON  06/01/2026
```

## 26-0418\_roof\_survey.pdf

[Open the file](inputs/26-0418_roof_survey.pdf) · PDF, 174 KB

1 drawn or scanned page (174 KB).

## 26-0418\_rooftop\_schedule.xlsx

[Open the file](inputs/26-0418_rooftop_schedule.xlsx) · Excel workbook, 8 KB

**Sheet: Equipment**

| Rooftop equipment, skylights and hatch |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job 26-0418, Eastbrook Restaurant Supply. Field measured 05/28/2026, B. Lawson. All dimensions in decimal feet. |   |   |   |   |   |   |   |
| X = east, Y = north, from the inside face of parapet at the SW corner (grids 1/D). Height = above finished TPO, top of unit including curb. |   |   |   |   |   |   |   |
| Tag | Item | X, SW corner | Y, SW corner | E-W size | N-S size | Height | Remarks |
| RTU-1 | Packaged rooftop unit | 12 | 42 | 10 | 6.5 | 4.5 | On 1974 building. Existing curb, to be reflashed |
| RTU-2 | Packaged rooftop unit | 12 | 98 | 10 | 6.5 | 4.5 | On 1974 building. Existing curb, to be reflashed |
| RTU-3 | Packaged rooftop unit | 64 | 76 | 12 | 7.5 | 5.5 | Service side south |
| RTU-4 | Packaged rooftop unit | 108 | 76 | 12 | 7.5 | 5.5 | Service side south |
| RTU-5 | Packaged rooftop unit | 152 | 76 | 12 | 7.5 | 5.5 | Service side south |
| RTU-6 | Packaged rooftop unit | 198 | 76 | 12 | 7.5 | 5.5 | Service side south. Replaced 2023 |
| SK-1 | Skylight | 60 | 32 | 8 | 4 | 1 | Curbed dome |
| SK-2 | Skylight | 104 | 32 | 8 | 4 | 1 | Curbed dome |
| SK-3 | Skylight | 160 | 32 | 8 | 4 | 1 | Curbed dome |
| SK-4 | Skylight | 206 | 32 | 8 | 4 | 1 | Curbed dome, cracked, being replaced like for like |
| SK-5 | Skylight | 60 | 116 | 8 | 4 | 1 | Curbed dome |
| SK-6 | Skylight | 104 | 116 | 8 | 4 | 1 | Curbed dome |
| SK-7 | Skylight | 160 | 116 | 8 | 4 | 1 | Curbed dome |
| SK-8 | Skylight | 206 | 116 | 8 | 4 | 1 | Curbed dome |
| EF-1 | Exhaust fan | 24 | 70 | 2.5 | 2.5 | 2.5 | On 1974 building. Restroom exhaust |
| EF-2 | Exhaust fan | 84 | 128 | 3 | 3 | 2.5 | Test kitchen exhaust |
| EF-3 | Exhaust fan | 184 | 104 | 3 | 3 | 2.5 | Warehouse exhaust |
| EF-4 | Exhaust fan | 130 | 48 | 3 | 3 | 2.5 | Warehouse exhaust |
| RH-1 | Roof hatch | 45.5 | 64.5 | 3 | 4 | 1 | Roof hatch with safety rail, interior ladder below |

**Sheet: Drains, vents, linear**

| Drains, vents and linear items |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418, Eastbrook Restaurant Supply. Field measured 05/28/2026, B. Lawson. All dimensions in decimal feet. |   |   |   |   |   |   |
| X = east, Y = north, from the inside face of parapet at the SW corner (grids 1/D). Height = above finished TPO, top of unit including curb. |   |   |   |   |   |   |
| Tag | Item | X, center | Y, center | Size | Height | Remarks |
| VTR-1 | Vent through roof | 14 | 60 | 4 in. dia. | 1 | On 1974 building |
| VTR-2 | Vent through roof | 88 | 122 | 4 in. dia. | 1 |   |
| VTR-3 | Vent through roof | 222 | 98 | 4 in. dia. | 1 |   |
| VTR-4 | Vent through roof | 78 | 20 | 4 in. dia. | 1 |   |
| RD-1 | Roof drain | 20 | 25 | 4.0 x 4.0 sump | 0 | On 1974 building |
| RD-2 | Roof drain | 20 | 125 | 4.0 x 4.0 sump | 0 | On 1974 building |
| RD-3 | Roof drain | 84 | 50 | 4.0 x 4.0 sump | 0 |   |
| RD-4 | Roof drain | 136 | 18 | 4.0 x 4.0 sump | 0 |   |
| RD-5 | Roof drain | 186 | 50 | 4.0 x 4.0 sump | 0 |   |
| RD-6 | Roof drain | 94 | 104 | 4.0 x 4.0 sump | 0 |   |
| RD-7 | Roof drain | 136 | 124 | 4.0 x 4.0 sump | 0 | Strainer missing, Kevin has it |
| RD-8 | Roof drain | 190 | 130 | 4.0 x 4.0 sump | 0 |   |
| GAS | 2 in. gas main | 22.0 to 204.0 | 73 | E-W run on sleepers | 0.67 | Stubs run north to each of RTU-3 to RTU-6 at the unit centerline; legs along X = 22.0 to RTU-1 and RTU-2 |
| EJ | Expansion joint | 40 | 0 to 150.0 | 12 in. cover, centered on X = 40.0 | 0.67 | Between 1974 building and 1998 addition |
| WALK | Walkway pad, TPO | 48.5 to 240.0 | 66.0 to 69.0 | 3.0 wide | 0 | New. Hatch RH-1 to east parapet |
| PAR | Parapet | perimeter | perimeter | 240.0 x 150.0 inside | 2.5 | All four sides |

## Corvane\_CV-580\_module\_datasheet.pdf

[Open the file](inputs/Corvane_CV-580_module_datasheet.pdf) · PDF, 43 KB

```
CORVANE SOLAR
CV-144N Series, 570 to 590 W commercial module
Corvane Solar   DS-CV144N-US rev 4   02/2026
Page 1
Electrical data, STC (1000 W/m², 25 °C, AM1.5)
STC rating
CV-570
CV-575
CV-580
CV-585
CV-590
Maximum power, Pmax (W)
570
575
580
585
590
Open-circuit voltage, Voc (V)
51.50
51.70
51.90
52.10
52.30
Short-circuit current, Isc (A)
14.10
14.16
14.22
14.28
14.34
Voltage at Pmax, Vmp (V)
42.90
43.10
43.30
43.50
43.70
Current at Pmax, Imp (A)
13.29
13.35
13.40
13.45
13.51
Module efficiency (%)
22.1
22.3
22.5
22.6
22.8
Power tolerance 0/+5 W. Measurement uncertainty ±3%.
Temperature characteristics and ratings
Item
Value
Temperature coefficient of Voc
-0.25 %/°C
Temperature coefficient of Isc
+0.045 %/°C
Temperature coefficient of Pmax
-0.29 %/°C (use for Vmp also)
NMOT
43 °C ± 2 °C
Maximum system voltage
1500 V DC (UL 61730)
Maximum series fuse
25 A
Operating temperature
-40 °C to +85 °C
Mechanical data
2278 mm (89.69 in)
1134 mm (44.65 in)
Frame depth 30 mm (1.18 in)
Item
Value
Cells
144 half-cut N-type TOPCon, 3 bypass diodes, monofacial, white backsheet
Dimensions
2278 x 1134 x 30 mm (89.69 x 44.65 x 1.18 in)
Weight
28.0 kg (61.7 lb)
Leads
4 mm² (12 AWG), 1400 mm, MC4-compatible
Design load, up / down
2400 Pa / 3600 Pa, long- or short-side clamped
Fire performance
Type 1
Packaging
36 modules per pallet, 20 pallets per 53 ft truck
Specifications subject to change. Refer to installation manual CV-IM-07 before installation.
```

## Halden\_HP-50K-480\_inverter\_datasheet.pdf

[Open the file](inputs/Halden_HP-50K-480_inverter_datasheet.pdf) · PDF, 41 KB

```
HALDEN POWER
HP-50K-480 three-phase string inverter
Halden Power Electronics   HP-50K-480 datasheet   Rev F   11/2025
Page 1
HP-50K-480 ratings
DC input
HP-50K-480
Maximum DC array power (STC)
75 kW
Maximum DC input voltage
1100 V (apply 1000 V limit for circuits on or in buildings, NEC 690.7)
Start-up voltage
250 V
MPPT operating range
200 V to 1000 V
MPPT range at full rated power
540 V to 850 V
Number of MPPTs / inputs per MPPT
5 / 2 (10 string inputs)
Maximum operating current per MPPT
32 A
Maximum short-circuit current per MPPT
44 A
DC disconnect, DC SPD
Integrated, Type II SPD
AC output
HP-50K-480
Rated AC power
50 kW at 45 °C ambient
Nominal voltage
480Y/277 V, 3-phase, 60 Hz
Maximum output current
60.2 A
Power factor range
0.8 leading to 0.8 lagging
CEC weighted efficiency
98.0 %
Standards
UL 1741 SB, IEEE 1547-2018, UL 1699B arc fault
Mechanical
HP-50K-480
Dimensions, W x H x D
27.6 x 26.0 x 12.2 in
Weight
139 lb
Enclosure, mounting
NEMA 4X, vertical wall or strut rack
Clearances
12 in sides, 20 in above and below
String connection notes
1. All strings on one MPPT must have the same number of modules and the same tilt and azimuth. Different MPPTs may
carry different string lengths.
2. Use as many MPPTs as the string count allows before doubling strings on an input pair.
3. Two strings per MPPT need no external string fusing.
4. Arrays over 75 kW (STC) per inverter void the warranty.
Rapid shutdown
The inverter includes a SunSpec rapid shutdown transmitter. Pair it with HP-RSD-1 module-level devices, one per module, for
NEC 690.12 compliance. HP-RSD-1: 80 V, 20 A input, 1000 V system, 0.5 lb, clips to the module frame. No effect on string
length.
```

## Keystay\_BR10\_racking\_design\_guide.pdf

[Open the file](inputs/Keystay_BR10_racking_design_guide.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
KEYSTAY BR10
Ballasted roof mount, design guide, short form
Keystay Mounting Systems   BR10 Design Guide, short form   KB-DG-10S   Rev 3   09/2025
Page 1
1. System
BR10 is a 10° ballasted mount for low-slope roofs. Modules lie in landscape, long side parallel to the rows, tilted along the
short side. Rows link front to back into one subarray and no roof penetrations are needed. Wind ballast follows boundary-layer
wind tunnel report KB-WT-19.
Finished roof membrane
W x cos 10°
Link
Row pitch
5.0 in
12.75 in
Ballast
SOUTH
NORTH
Fig. 1  Section through two rows, looking west. Heights are to the underside of the module edge, above membrane.
2. Row links and module gaps
Link
Clear spacing, high edge to next low edge
Row pitch, 1134 mm wide module
Tray part no.
L10
10.0 in
54.0 in
KB-T10-10
L14
14.0 in
58.0 in
KB-T10-14
L18
18.0 in
62.0 in
KB-T10-18
Use one link size throughout a subarray. Gap between modules along a row is 1.0 in. Columns line up front to back within a
subarray; separate subarrays may shift freely. Subarrays may be any size up to 150 ft each way. Modules may be left out for
roof obstructions.
3. Layout limits
Item
Limit
Shortest run of modules side by side
2 modules
Smallest subarray
2 rows and 8 modules
Parts above a drain sump
Not permitted
Roof slope
Up to 3/4 in per ft
Building height
Up to 30 ft for the tables in Section 5

--- page 2 of 2 ---
Keystay Mounting Systems   BR10 Design Guide, short form   KB-DG-10S   Rev 3   09/2025
Page 2
4. Parts count and weights
Part
Quantity rule
Weight each
Tray KB-T10-xx, with link, clamps and bonding
One at each module line of a row: modules in the run + 1
6.8 lb
Wind deflector KB-WD90
One behind every module
5.2 lb
Slip sheet KB-SS1
One under each tray
Included in tray
weight
Ballast block
Section 5. Solid concrete cap, 4 x 8 x 16 in nominal
32 lb
A run is an unbroken line of modules in one row. An opening in a row starts a new run. Example: a row of 12 modules with a
2-module opening in the middle is two runs of 5 and needs 12 trays.
5. Ballast
Tables give 32 lb blocks per module. Find the roof zone and the array position for each module. Do not interpolate; use the
next higher wind speed. Maximum 6 blocks per module.
Roof edge zone: any module with any part closer than 0.6 x h to the inside face of parapet or roof edge, where h is the roof
height. Field zone: all others.
Array edge: any module missing a neighbor on one or more of its four sides (north, south, east, west). A subarray boundary
or an opening counts as a missing neighbor. Interior: all others.
edge
edge
edge
edge
edge
int.
edge
int.
int.
edge
edge
edge
edge
edge
edge
edge
edge
int.
edge
edge
edge
edge
edge
int.
edge
edge
edge
edge
edge
int.
Fig. 2  Array position in a subarray with a two-module opening.
Table 5A. Exposure B, blocks per module
Design wind speed (3-s
gust)
Field zone, interior
Field zone, array
edge
Roof edge zone,
interior
Roof edge zone,
array edge
105 mph
1
1
2
2
110 mph
1
2
2
3
115 mph
1
2
3
3
120 mph
2
2
3
4
130 mph
2
3
4
5
Table 5B. Exposure C, blocks per module
Design wind speed (3-s
gust)
Field zone, interior
Field zone, array
edge
Roof edge zone,
interior
Roof edge zone,
array edge
105 mph
1
2
3
3
110 mph
2
2
3
4
115 mph
2
3
3
4
120 mph
2
3
4
5
130 mph
3
4
5
6
Wind speeds are ASCE 7-16, Risk Category II. Tables include the effect of parapets up to 4 ft.
```

## McCoy\_Hartwell\_roof\_capacity\_letter.pdf

[Open the file](inputs/McCoy_Hartwell_roof_capacity_letter.pdf) · PDF, 41 KB

```
McCoy Hartwell Structural   Project 26-112
Page 1
McCoy Hartwell Structural
2100 First Avenue North, Suite 410, Birmingham, AL 35203
June 4, 2026
Mr. Brandon Huang
Ensley-Moore Roofing & Envelope Co.
2750 Vanderbilt Road, Birmingham, AL
Re: Roof capacity for ballasted PV array, Eastbrook Restaurant Supply, 1180 Oporto-Madrid Blvd S
Our project 26-112, your job 26-0418
Mr. Huang,
We reviewed the 1974 and 1998 structural drawings, visited the site on May 27, and checked the roof framing for
a ballasted PV array placed on the new TPO roof. Removing the old gravel-surfaced built-up roof took about 6
psf off the structure, and the limits below rely on that removal.
1998 addition, grids 2 to 7. The 26K7 joists at 5 ft on center and the joist girders can carry the array within these
limits:
Item
Limit
Average array dead load over each subarray, including modules, racking and ballast
5.0 psf
Dead load under any one module, including its ballast
5.5 psf
Take the area per module as (module length + module gap) x row pitch.
1974 building, grids 1 to 2. The original joists have no reserve for added dead load. Do not place any part of the
array, ballast or stored material here, during construction or after.
Seismic. An unattached array is acceptable for this site and building under ASCE 7-16 Section 13.6.12. No
mechanical attachments are needed. Keep at least 2 ft between the array and the expansion joint centerline at
grid 2.
Staging. Spread module pallets and block cubes over the joist girders. Do not set more than one pallet per bay at
a time.
Send us the array layout and the ballast totals when they are ready and we will issue the sealed letter for the
permit.
Sincerely,
Douglas McCoy, P.E.
Principal
```
