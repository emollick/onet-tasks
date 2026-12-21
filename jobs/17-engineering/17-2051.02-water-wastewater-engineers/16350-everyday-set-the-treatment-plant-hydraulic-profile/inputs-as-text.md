# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2514\_Creek\_Levels\_Memo.pdf

[Open the file](inputs/2514_Creek_Levels_Memo.pdf) · PDF, 3 KB

```
Tallgrass Hydrology LLC   File 25-118   January 7, 2026
Page 1
Tallgrass Hydrology LLC
Surface water and floodplain services, Joliet, Illinois
MEMORANDUM
To
Floyd Gardner, Wolcott Water Constructors, Inc.
From
Juan Snyder, PE, CFM
Date
January 7, 2026
Project
Alder Prairie WWTP Replacement (our file 25-118)
Subject
Sugar Run water levels at the plant outfall
Levels for the plant hydraulic profile are below. They are at cross section 4+60, which is at the existing
24-inch outfall headwall. All elevations are NAVD 88.
Condition
Creek flow, cfs
Water surface, El.
Basis
Normal
9
598.30
Surveyed 11/18/25, dry weather
10-year
410
602.25
HEC-RAS
25-year
560
603.10
HEC-RAS
50-year
690
603.72
HEC-RAS
100-year
830
604.26
HEC-RAS, matches effective base flood
elevation within 0.05 ft
How the levels were developed
We extended the existing county HEC-RAS model 900 feet downstream and added eleven surveyed
cross sections and the farm bridge at section 1+85. Flows are from regional regression equations,
adjusted to the county study. The bridge controls from the 10-year event up, so the levels are not
sensitive to the downstream boundary.
Plant effluent is not added to the creek flow. At 8 cfs it changes the 25-year level by less than 0.02 foot.
Bed at the headwall is El. 596.9. The bank top on the plant side is about El. 604.8, and the plant site is
outside the mapped floodplain.
These levels are final for design. The model and section plots will follow with the floodway construction
permit package.
Juan Snyder, PE, CFM
```

## 2514\_Hydraulic\_Basis\_60pct\_revC.xlsx

[Open the file](inputs/2514_Hydraulic_Basis_60pct_revC.xlsx) · Excel workbook, 11 KB

**Sheet: Flows**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% hydraulic basis |   |   |   |   |
|---|---|---|---|---|
| Flow cases for the hydraulic profile. All flows in MGD, plant total. |   |   |   |   |
| Item | Case 1<br>Design average | Case 2<br>Peak hour | Case 3<br>Peak hour, units out | Where it goes |
| Forward flow, Q | 1.5 | 5.25 | 5.25 | Whole plant |
| Return activated sludge, RAS | 0.75 | 1.5 | 1.5 | Clarifier hoppers to anoxic zone of each aeration basin (enters the basin direct, not the headworks split box) |
| Internal recycle, IR | 4.5 | 4.5 | 2.25 | Aerobic zone to anoxic zone, inside each basin. One 2.25 MGD pump per basin |
| Aeration basins in service | 2 | 2 | 1 | AB-1, AB-2 |
| Secondary clarifiers in service | 2 | 2 | 1 | CL-1, CL-2 |
| UV channels in service | 1 | 1 | 1 | UV-A / UV-B, duty / standby. Each channel rated for 5.25 MGD |
| Mechanical screens in service | 1 | 1 | 1 | SCR-1. Manual bypass rack is isolated in all cases |
| Screen condition | Clean | 30% blinded | 30% blinded | See headworks equipment data |
| Creek level at outfall | Normal | 25-yr | 100-yr | See creek level memo |
| Notes |   |   |   |   |
| 1. Design maximum flow (3.75 MGD) is in the permit application but is not a profile case. It sits between Cases 1 and 2. |   |   |   |   |
| 2. Flow splits evenly between units in service. |   |   |   |   |
| 3. WAS, filtrate and plant drain returns come back through the raw sewage pump station and are already in Q. |   |   |   |   |
| 4. Case 3 takes one basin and one clarifier out together. It is the wall height case. Either unit can be the one that is out. |   |   |   |   |

**Sheet: Units**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% hydraulic basis |   |   |   |   |   |
|---|---|---|---|---|---|
| Structures in flow order, headworks to creek. Dimensions are fixed. Elevations are to be set by the profile. |   |   |   |   |   |
| Tag | Structure | Hydraulic control / opening | Floor relative to control | Other fixed dimensions | Finish grade, El. |
| IB | Headworks influent box | None. Receives 16" FM from existing raw sewage PS | 3.0 ft below FM-1 flume crest | 6 ft x 8 ft inside. Opens to screen channel through gate SG-1, 2.75 ft wide | 607.5 |
| SCR-1 | Screen channel | Perforated plate screen | Level with flume crest | 2.75 ft wide, level floor, 24 ft long | 607.5 |
| FM-1 | Influent flow meter | Parshall flume, 1 ft throat (W = 1.0 ft) | Crest is the control | Approach channel 2.75 ft wide | 607.5 |
| GR-1 | Vortex grit unit | None. Level set by HSB weirs | Upper chamber floor 3.0 ft below flume crest, hopper bottom 9.0 ft below | 8 ft dia. upper chamber. Short open channels in and out | 607.5 |
| HSB | Headworks split box | 2 sharp crested weirs, 5.0 ft long each, one per aeration basin | 6.0 ft below weir crest, both sides of weirs | Each weir drops to its own chamber and basin influent pipe | 607.5 |
| AB-1, 2 | Aeration basins | 1 sharp crested effluent weir per basin, 10.0 ft long | 16.0 ft below effluent weir crest | 30 ft x 110 ft each, common wall. Baffle between anoxic and aerobic zones with one 5.0 ft x 2.0 ft submerged opening per basin | 607 |
| MLB | Mixed liquor effluent box | None. Both basins drop into it | 8.0 ft below AB weir crest | 8 ft x 21 ft, built onto east end of the basins | 607 |
| MLSB | Mixed liquor split box | 2 sharp crested weirs, 5.0 ft long each, one per clarifier | 8.0 ft below weir crest, both sides of weirs | 12 ft x 20 ft. Each weir drops to its own chamber and clarifier influent pipe | 606.5 |
| CL-1, 2 | Secondary clarifiers | V-notch weir on inboard launder, see manufacturer sheet | 14.0 ft from V-notch invert to floor at the wall, floor slopes 1:12 to center | 60 ft dia. Launder drops to outside drop box, box floor 3.5 ft below launder floor | 606.5 |
| UVB | UV influent box | None | 8.0 ft below UV weir crest | 8 ft x 19 ft. Takes both clarifier effluent pipes | 606 |
| UV-A, B | UV channels | 1 finger weir per channel, see manufacturer sheet | See manufacturer sheet | 2 channels, 40 ft long | 606 |
| EW | Effluent well | None | El. 598.70, fixed by existing outfall | 8 ft x 15 ft. Existing 24" outfall starts here | 605.5 |
| Notes |   |   |   |   |   |
| 1. All weirs are sharp crested, full width, no end contractions. |   |   |   |   |   |
| 2. All elevations on the job are NAVD 88. |   |   |   |   |   |
| 3. Post-aeration was dropped at 30%. The effluent well is a plain drop now. |   |   |   |   |   |

**Sheet: Yard pipe**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% hydraulic basis |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| In-plant gravity lines. Sizes and routes are frozen per C-03. |   |   |   |   |   |   |   |   |
| Line | From | To | Dia., in | Mat. | Length, ft | 90s | 45s | Remarks |
| AI-1 | HSB | AB-1 | 20 | DIP | 115 | 2 | 0 | Forward flow only |
| AI-2 | HSB | AB-2 | 20 | DIP | 135 | 2 | 0 | Forward flow only |
| ML | MLB | MLSB | 30 | DIP | 62 | 0 | 0 | Q + RAS, both basins |
| CI-1 | MLSB | CL-1 center column | 24 | DIP | 124 | 2 | 0 | Count includes the bend up into the column |
| CI-2 | MLSB | CL-2 center column | 24 | DIP | 154 | 2 | 0 | Same |
| CE-1 | CL-1 drop box | UVB | 20 | DIP | 215 | 2 | 0 |   |
| CE-2 | CL-2 drop box | UVB | 20 | DIP | 112 | 2 | 0 |   |
| OF | EW | Headwall at creek | 24 | RCP | 326 | 0 | 0 | Existing. MH-1 at 92 ft from EW, straight run through it. Inverts by survey 11/18/25: El. 599.72 at EW, El. 598.74 at headwall, constant grade |
| Notes |   |   |   |   |   |   |   |   |
| 1. No valves on the gravity lines. Every line has a wall entrance and a submerged exit into the next box. |   |   |   |   |   |   |   |   |
| 2. Vertical alignment is not set yet. Show the buried runs schematically on the profile, between box floors and grade. |   |   |   |   |   |   |   |   |
| 3. RAS, WAS, air and drains are not part of the profile. |   |   |   |   |   |   |   |   |

**Sheet: Revisions**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% hydraulic basis |   |   |   |
|---|---|---|---|
| Change log |   |   |   |
| Rev | Date | By | Change |
| A | 2025-10-22 | F. Gardner | 30% issue |
| B | 2025-12-04 | F. Gardner | Post-aeration deleted. UV changed to duty/standby channels. Outfall inverts updated from survey |
| C | 2026-01-09 | F. Gardner | Clarifier effluent lines 18" to 20". Yard pipe lengths taken off C-03 rev 2. Frozen for 60% |

## C-03\_Yard\_Piping\_Plan\_rev2.pdf

[Open the file](inputs/C-03_Yard_Piping_Plan_rev2.pdf) · PDF, 36 KB

```
605 (EXIST. CONTOUR)
N
0
40
80
120
160
SCALE: 1" = 40'
NOTES
1. DATUM IS NAVD 88. FG = FINISH GRADE AT STRUCTURE.
2. LENGTHS ARE ALONG PIPE CENTERLINE, WALL TO WALL. CI LINES RUN TO THE CENTER COLUMN.
3. CI LINES TURN UP INTO THE CENTER COLUMN. THAT BEND IS NOT VISIBLE IN PLAN.
4. VERTICAL ALIGNMENT OF GRAVITY LINES TO FOLLOW THE HYDRAULIC PROFILE, SHEET G-07.
5. GREY ITEMS ARE EXISTING OR SHOWN ON OTHER SHEETS.
IB
SCR-1 FM-1
GR-1 HSB
HEADWORKS   FG 607.5
AERATION BASIN
AB-1, 30 ft x 110 ft
AERATION BASIN
AB-2, 30 ft x 110 ft
ANOXIC
ANOXIC
FG 607.0
MLB
MLSB
FG 606.5
CLARIFIER
CL-1
60 ft DIA.
FG 606.5
CLARIFIER
CL-2
60 ft DIA.
FG 606.5
UV-A
UV-B
UVB
EW   FG 605.5
UV STRUCTURE   FG 606.0
AI-1   20" DIP   115 LF
AI-2   20" DIP   135 LF
ML
30" DIP
62 LF
CI-1   24" DIP   124 LF
CI-2   24" DIP   154 LF
CE-1   20" DIP   215 LF
CE-2   20" DIP   112 LF
EXIST. MH-1
OF   EXIST. 24" RCP OUTFALL   326 LF
INV. 599.72 AT EW, 598.74 AT HEADWALL
EXIST. HEADWALL
SECTION 4+60
SUGAR RUN
EXIST.
RAW PS
16" FM
RAS/WAS
PUMP STA.
RAS (BY M-SHEETS)
BLOWER AND
CONTROL BUILDING
EXIST.
DIGESTER
EXIST. SLUDGE
STORAGE
SITE FENCE
WOLCOTT WATER CONSTRUCTORS, INC.
CHICAGO, ILLINOIS
VILLAGE OF ALDER PRAIRIE
WASTEWATER TREATMENT PLANT REPLACEMENT
YARD PIPING PLAN
C-03
JOB 2514     REV 2
60% DESIGN   01/08/26
```

## Clarifier\_GA\_LFC-60.pdf

[Open the file](inputs/Clarifier_GA_LFC-60.pdf) · PDF, 4 KB

```
SECTION
Nominal 60 ft dia. center feed, scraper, inboard launder
ACCESS BRIDGE (HALF)
FEEDWELL 15 ft DIA.
CENTER COLUMN, 24 in INLET
SCRAPER ARM
FLOOR SLOPE 1:12
60'-0" TANK INSIDE DIAMETER
57'-0" WEIR DIAMETER
14'-0" FLOOR TO NOTCH INVERT
TOP OF WALL BY OTHERS
DETAIL A: WEIR AND LAUNDER
1'-6"
1'-6"
WEIR PLATE
NOTCH INVERT
LAUNDER FLOOR
DETAIL B: WEIR PLATE
6 in TYP.
3 in
90°
Flow to center column, MGD (Q + RAS)
1.125
2.25
3.375
6.75
Center column and feedwell loss, ft
0.00
0.02
0.04
0.16
HYDRAULIC DATA
Launder
Inboard, level floor, one outlet to drop box
Launder clear width
1.5 ft
V-notches per clarifier
358, 90 degree, 3 in deep
Column loss is from the 24 in inlet to the clarifier water surface. It does not include the pipe upstream of the column base.
LINDQVIST-FABER CLARIFIER CO.
LFC-60 SECONDARY CLARIFIER, GENERAL ARRANGEMENT
ALDER PRAIRIE WWTP, ILLINOIS    TAGS CL-1, CL-2
DWG. 25-4471-GA    REV 1    12/11/25
PRELIMINARY, FOR COORDINATION    NOT TO SCALE
```

## EDS-04\_Plant\_Hydraulics\_rev6.docx

[Open the file](inputs/EDS-04_Plant_Hydraulics_rev6.docx) · Word document, 40 KB

**EDS-04 Plant Hydraulics**

Applies to gravity hydraulics inside treatment plants, from the headworks influent box to the receiving water. Pump discharge lines are in EDS-05. Exceptions need written approval from the Chief Process Engineer.

#### 1. Method

- Start at the receiving water and work upstream. Each free weir or free-flowing flume breaks the profile and starts a new reach.

- Boxes and basins: take the water level as level across the structure and neglect velocity head.

- Where two parallel units share a common downstream box, the line with the larger loss sets the elevation for both.

- Use nominal pipe diameter. Treat mixed liquor as water.

- Neglect friction in open channels shorter than 50 ft.

- Report water surfaces to 0.01 ft.

#### 2. Equations and coefficients

| **Element**            | **Use**                                                                                                                                                                                                                                                    |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pressure pipe, DIP** | Hazen-Williams, C = 120                                                                                                                                                                                                                                    |
| **RCP outfall**        | Manning, n = 0.013. Flowing full when the creek submerges the pipe. When it does not, use normal depth at the upstream end and add entrance loss plus velocity head to get the box level                                                                   |
| **Sharp crested weir** | Q = 3.33 L H^1.5                                                                                                                                                                                                                                           |
| **90 degree V-notch**  | Q = 2.49 H^2.48 per notch                                                                                                                                                                                                                                  |
| **Submerged opening**  | Orifice equation, Cd = 0.60                                                                                                                                                                                                                                |
| **Parshall flume**     | Free-flow rating for the throat width, Ha measured from the crest. For W = 1 to 8 ft, Q = 4 W Ha^(1.522 W^0.026)                                                                                                                                           |
| **Clarifier launder**  | Level floor, flow splits both ways around to one outlet. Upstream depth = sqrt(yd^2 + 2 q^2 / (g b^2 yd)) + 0.05 ft friction allowance, with q = flow in each half. yd is critical depth, or the drop box depth above the launder floor if that is greater |
| **Equipment**          | Manufacturer headloss at the listed flow                                                                                                                                                                                                                   |

#### 3. Minor loss coefficients (K, on velocity head in the pipe)

| **Fitting**              | **K** | **Fitting**                                                               | **K** |
|--------------------------|-------|---------------------------------------------------------------------------|-------|
| **Wall entrance**        | 0.5   | 45 degree bend                                                            | 0.20  |
| **Exit to box or basin** | 1.0   | Manhole, straight through, pipe full                                      | 0.15  |
| **90 degree bend**       | 0.30  | Open slide gate, box to channel, on channel velocity head just downstream | 0.70  |

#### 4. Setting elevations

- Weir crests: at least 0.25 ft above the downstream level at peak hour with all units in service and the creek at the 25-year level. The downstream level must not rise above the crest with units out and the creek at the 100-year level. Whichever is higher sets the crest.

- V-notch weirs: same rule, measured from notch invert to the highest launder level.

- Clarifier launders: drop box level no higher than the launder floor at peak hour with all units in service. With a unit out the drop box may back up into the launder, provided the notches stay clear.

- Parshall flumes: free flow in every case. Keep Hb/Ha at or below 0.65. Take Hb as the level in the next structure downstream, less the crest elevation.

- Round crests, launder floors and flume crests up to the next 0.10 ft and carry the rounded value upstream. Where a manufacturer fixes the height between two of these, round the lower one and add the fixed height.

#### 5. Top of wall

Freeboard is measured from the highest water level in the structure over all cases. Round the top of wall up to the next 0.5 ft. Top of wall is never less than 0.5 ft above finish grade.

| **Structure**                                                                                             | **Minimum freeboard, ft** |
|-----------------------------------------------------------------------------------------------------------|---------------------------|
| **Aeration basins and attached effluent box, one common top**                                             | 2.0                       |
| **Clarifiers, yard split boxes, UV structure (influent box and channels, one common top), effluent well** | 1.5                       |
| **Headworks influent box and channels through the grit unit, one common top**                             | 1.0                       |
| **Headworks split box**                                                                                   | 1.0                       |

#### 6. Hydraulic profile sheet

One sheet, vertical scale as noted, horizontal not to scale. Show one train in section in flow order, with parallel units noted. Show:

- water surface for each case, labeled with elevation at every structure. Plot Cases 1 and 2 as lines. Case 3 may be a line or a level mark;

- crest, invert, floor and top of wall elevations, and finish grade at each structure;

- line size between structures, and the creek levels used;

- table of flow cases and table of controlling elevations;

- datum, scale and general notes.

Draw on the company border at full size, one drawing unit to one plotted inch. Use the layers already in the border file.

#### 7. Calculations

Set out calculations so that a reviewer can follow each reach: inputs, equation, result and the governing rule for every elevation set. Number the checks for freeboard, weir submergence and flume submergence.

## Headworks\_Equipment\_Data\_Hanley.pdf

[Open the file](inputs/Headworks_Equipment_Data_Hanley.pdf) · PDF, 3 KB

```
Hanley Fluid Systems   Proposal HFS-11862
Page 1
Hanley Fluid Systems
Equipment data for Alder Prairie WWTP. Proposal HFS-11862, December 2, 2025
A. Perforated plate screen, model PS-30 (tag SCR-1)
Item
Data
Opening
1/4 in perforated plate
Channel width
2 ft 9 in
Maximum channel depth
6 ft 0 in
Set angle
75 degrees
Peak flow
5.25 MGD
Drive
1.5 hp, 480 V, explosion proof
Headloss across the screen, inches
Flow, MGD
1.50
2.25
3.00
3.75
4.50
5.25
Clean
1.0
1.7
2.4
3.0
3.6
4.2
30% blinded
1.9
3.1
4.2
5.3
6.3
7.2
50% blinded (alarm)
3.6
5.9
8.0
10.0
12.0
13.8
Level switch starts the rake at the 30% blinded condition. Values hold for downstream depths of 0.6 ft and more.
B. Vortex grit unit, model VG-8 (tag GR-1)
Item
Data
Upper chamber diameter
8 ft 0 in
Grit hopper
3 ft 0 in dia. below the upper chamber
Peak flow
7.0 MGD
Paddle drive
0.75 hp
Grit pump
Top mounted, 250 gpm at 28 ft
Headloss, inlet channel to outlet channel, inches
Flow, MGD
1.50
2.25
3.00
3.75
4.50
5.25
VG-8
0.1
0.2
0.4
0.6
0.9
1.2
The unit needs a downstream weir or other control to hold the operating level. It does not set the level itself.
```

## UV\_Data\_Sheet\_BW-L3.pdf

[Open the file](inputs/UV_Data_Sheet_BW-L3.pdf) · PDF, 3 KB

```
Brightwell UV Systems   Quote Q-25-3307 rev 1
Page 1
Brightwell UV Systems
Open channel low-pressure high-output UV, model BW-L3
Project data
Project / location
Alder Prairie WWTP, Illinois
Our quote
Q-25-3307 rev 1, November 20, 2025
Peak flow per channel
5.25 MGD
Channels
2 (one duty, one standby)
Banks per channel
3 in series (2 duty, 1 standby)
Design transmittance / dose
65% / 30 mJ/cm2
Channel dimensions
Item
Dimension
Channel width
36 in
Channel length, inlet gate to weir box
40 ft
Channel floor to weir crest
48 in
Level control
Fixed finger weir, stainless, sharp crested, level crest
Total crest length per channel
22.0 ft
Maximum rise above crest at peak flow
3.0 in (keeps water over the top lamp within dose validation
limits)
Channel floor
Level, inlet to weir
Headloss
Clean water, inches. Losses apply to every bank in the channel whether or not it is lit.
Flow in channel, MGD
1.50
2.25
3.00
3.75
4.50
5.25
Per lamp bank
0.1
0.2
0.4
0.7
1.0
1.3
Inlet gate and stilling plate
0.1
0.3
0.5
0.7
1.0
1.4
Weir head is not included in the table. The weir must discharge freely.
Installation notes
1. Keep 24 in clear above the channel top for the module hoist.
2. Channel walls to be within 1/4 in of plumb over the bank length.
3. Power distribution center may be up to 60 ft from the channel.
4. Grating over both channels is by others. Light must not escape.
```

## WWC\_Border\_G-07\_22x34.dxf

[Open the file](inputs/WWC_Border_G-07_22x34.dxf) · CAD drawing (DXF), 30 KB

```
Drawing with 59 objects on the layers 0, Defpoints, G-BORDER, G-TITLE, HP-STRUCT, HP-WEIR, HP-PIPE, HP-GRADE, HP-WS1-AVG, HP-WS2-PEAK, HP-WS3-OUT, HP-CREEK, HP-DIM, HP-TEXT, HP-TABLE
Text in the drawing:
WOLCOTT WATER
CONSTRUCTORS, INC.
CHICAGO, ILLINOIS
OWNER
VILLAGE OF
ALDER PRAIRIE
PROJECT
WASTEWATER TREATMENT
PLANT REPLACEMENT
JOB NO. 2514
SEAL
STATUS
60% DESIGN
NOT FOR CONSTRUCTION
JANUARY 2026
REVISIONS
NO.
DATE
DESCRIPTION
BY
DESIGNED
DRAWN
CHECKED
APPROVED
O. PAYNE
T. RUSSELL
SCALE
VERT. 1" = 2'   HORIZ. NTS
DATUM
NAVD 88
SHEET TITLE
HYDRAULIC PROFILE
SHEET
G-07
```
