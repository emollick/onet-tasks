# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 40-2190\_NR-10\_drawing\_revC.pdf

[Open the file](inputs/40-2190_NR-10_drawing_revC.pdf) · PDF, 17 KB

```
--- page 1 of 2 ---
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
1
1
A
A
B
B
C
C
D
D
E
E
F
F
BALLONA MEDICAL, INC.
Implant Microsystems  |  Los Angeles, CA
PROPRIETARY - DO NOT COPY
Mask set MS-104
TITLE
NR-10 NANOCHANNEL RELEASE DIE
DRAWING / PART NO.
40-2190
REV
C
DRAWN
J. Meyer  04/14/26
CHECKED
H. Cook  04/16/26
APPROVED
T. Abernathy  04/17/26
SCALE
25:1 (plan)
SIZE / UNITS
B (11 x 17) / micrometres
SHEET
1 of 2
NR-10 C
6000 ±10
6000 ±10
320 typ
2240  (8 columns, 7 x 320)
2240  (8 rows, 7 x 320)
2500
2500  (align marks, 4 pl)
Ø4000 active zone (ref)
Ø5200 seal land OD (ref)
DIE PLAN - CAP SIDE      52 wells, identical cells
400
BOX  1.0
Device Si  10.0
Cap SiN  1.5
Handle Si  400
180 well
320 cell pitch
Inlet slot
Outlet slot
Nanochannel, 0.100 high
SECTION A-A THROUGH ONE WELL  (vertical not to scale)
RELEASE DESIGN BASIS
Nominal release, steady state
10 µg/day
Wells per die
52
Fingers per well
4
Nanochannels per well
64
Nanochannels per die
3,328
Channel W x L x H
4 x 3 x 0.100
Well share of total resistance
6 %
Well (L40) open area, % of die
4.7 %
Slot (L10) open area, % of well
3.2 %
NOTES
1. All dimensions in micrometres, as finished.
2. Process stack and layout rules: DG-0147.
3. Start wafer: SOI 150 mm, 10 / 1 / 400, (100).
4. No particles or residue on seal land, cap side,
    between Ø4000 and Ø5200.
5. Nanochannels open after W release; verify by
    fluorescein fill, 3 die per wafer.
6. Saw to L00_DIE. Protect cap side with UV tape.
7. Mask data: 40-2190_NR-10_mask_revC.dxf.
REVISIONS
REV
DESCRIPTION
DATE
BY
ECO
A
Initial release
08/22/25
JM
ECO-5518
B
Channel L 4 to 3; FINGER_STD_B
12/09/25
JM
ECO-5702
C
Seal land OD 5000 to 5200; marks moved
04/17/26
JM
ECO-5866

--- page 2 of 2 ---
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
1
1
A
A
B
B
C
C
D
D
E
E
F
F
BALLONA MEDICAL, INC.
Implant Microsystems  |  Los Angeles, CA
PROPRIETARY - DO NOT COPY
Mask set MS-104
TITLE
NR-10 NANOCHANNEL RELEASE DIE
DRAWING / PART NO.
40-2190
REV
C
DRAWN
J. Meyer  04/14/26
CHECKED
H. Cook  04/16/26
APPROVED
T. Abernathy  04/17/26
SCALE
400:1 / 1900:1
SIZE / UNITS
B (11 x 17) / micrometres
SHEET
2 of 2
320 cell pitch
180 well (L40, back side)
180
76
22 typ
20
77
A
A
WELL CELL PLAN - 4 FINGERS (2 x 2)      400:1
64
8 typ
4 typ  (8 strips)
18
4
3 (channel L)
3
1
C
C
DETAIL B - FINGER_STD_B PLAN      1900:1
red = inlet slot (L10)   green = channel strip (L20)   blue = outlet slot (L30)
L = 3
4
3
1
10.0
1.5
0.100
1.4 over channel
SECTION C-C THROUGH ONE FINGER  (vertical not to scale)
LAYER
SIDE
FEATURE
THICKNESS / DEPTH
L10_INLET
front
Inlet slot, through device Si
10.0
L20_CHANNEL
front
Sacrificial W strip = channel void
0.100
L30_OUTLET
front
Outlet slot, through cap SiN
1.5
L40_WELL
back
Well, through handle Si and BOX
401
L50_MARK
front
Alignment marks, with L10
-
L51_ID
front
Die ID, with L10
-
TOLERANCES (as fabricated)
CONTROL
Channel height H
±0.005
Ellipsometry, 9 sites per wafer
Channel L, slot widths
±0.15
CD-SEM, 5 sites per wafer
Front to front overlay
±0.5
Box-in-box
Back to front overlay
±5
IR through-wafer
Well opening
±4
Optical, both faces
Overall thickness 412.5
±6
Contact gauge
```

## 40-2190\_NR-10\_mask\_revC.dxf

[Open the file](inputs/40-2190_NR-10_mask_revC.dxf) · CAD drawing (DXF), 39 KB

```
Drawing with 60 objects on the layers 0, Defpoints, L00_DIE, L10_INLET, L20_CHANNEL, L30_OUTLET, L40_WELL, L50_MARK, L51_ID, REF_SEAL
Text in the drawing:
```

## DG-0147\_revE\_nanochannel\_die\_rules.pdf

[Open the file](inputs/DG-0147_revE_nanochannel_die_rules.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
BALLONA MEDICAL, INC.
DG-0147  Rev E  |  Effective 05/04/26
Nanochannel Release Die: Process Stack and Layout Rules
Page 1
Nanochannel Release Die: Process Stack and Layout Rules
Design guide for all NR-series die, SOI line, 150 mm. Owner: A. Hussain, Fabrication. Approved: H. Cook, Design
Assurance.
1. Stack
Layer
Material
Thickness (µm)
Z range (µm)
Patterned by
HANDLE
Si (100)
400
-411.0 to -11.0
L40_WELL, DRIE from the back
BOX
Thermal SiO2
1.0
-11.0 to -10.0
Opened through the well (vapour HF),
same outline as L40
DEVICE
Si (100)
10.0
-10.0 to 0
L10_INLET, DRIE from the front, stops
on BOX
Film
(sacrificial)
Sputtered W
0.060 / 0.100 / 0.200
0 to film thickness
L20_CHANNEL, RIE. Removed at the
end; what is left is the nanochannel
CAP
PECVD SiN, low
stress
1.5 over field silicon
0 to +1.5
L30_OUTLET, RIE, stops on W or Si
The cap is planarised, so its top face is flat at +1.5 and it is thinner over the film (1.4 for a 0.100 film). The inlet slots are
plugged before film deposition and the plug is removed with the film, so the cap spans the 4 µm slot flat.
CAP    0 to +1.5
Film / nanochannel    from Z = 0
DEVICE    -10 to 0
BOX    -11 to -10
HANDLE    -411 to -11
Z = 0
Well
Figure 1. Stack and Z datum, not to scale. Drug diffuses from the well, up the inlet slot, sideways through the nanochannels and out of
the outlet slots.
2. Standard finger, FINGER_STD_B
The finger is the qualified release element and is used as is. It has one inlet slot 4 x 64, eight film strips 4 wide x 18 long
on 8 pitch crossing it at right angles, and two outlet slots 3 x 64, each 3 clear of the inlet slot. Every strip makes two
nanochannels, one each side of the inlet, so a finger has 16 nanochannels of W = 4, L = 3 and H = film thickness. Strips
run 1 past the outer edge of the outlet slots. See drawing 40-2190 sheet 2, detail B. The number of fingers per well and
the number of wells are free, within section 3.
3. Layout rules
Rule
Requirement
Why
R1
Minimum line 3.0 µm, minimum space 3.0 µm on L10, L20, L30
Stepper and RIE limits
R2
Finger pitch 22 µm or more across the slots; 12 µm or more between slot ends
in line
Cap support between fingers
R3
L10 at least 12 µm inside the L40 edge on all sides
Back to front overlay plus DRIE taper
R4
L40 opening 180 x 180 µm. No other size
Burst qualification of the 10 µm membrane
R5
Silicon wall between wells 100 µm or more
Handle strength
R6
L10 open area 10 % or less of the L40 opening
Burst qualification
R7
L40 total open area 8 % or less of the die
DRIE loading

--- page 2 of 2 ---
BALLONA MEDICAL, INC.
DG-0147  Rev E  |  Effective 05/04/26
Nanochannel Release Die: Process Stack and Layout Rules
Page 2
Rule
Requirement
Why
R8
40 wells or more per die
One blocked well must cost no more than
2.5 % of dose
R9
All wells carry the same cell. Array centred on the die and symmetric about
both axes
Even draw on the reservoir, saw stress
R10
Every well corner inside the active zone, Ø4000 µm
Seal bore
R11
Only L50 and L51 features (and the L00 outline) outside the active zone, with
L50 and L51 clear of Ø5200 µm
Seal land must stay flat
R12
Well resistance 20 % or less of the total from section 4
Release must stay channel-limited
4. Sizing for release rate
With a saturated reservoir and a sink outside, steady release is Fickian diffusion through resistances in series. Work per
well, with f fingers per well and N wells per die:
R_well   = (t_handle + t_BOX) / (D0 · A_well)    
R_inlet  = t_device / (D0 · A_inlet slot)        per finger
R_chan   = L / (K · D0 · 16 · W · H)             per finger
R_outlet = t_cap / (D0 · 2 · A_outlet slot)      per finger
R_total  = R_well + (R_inlet + R_chan + R_outlet) / f
Rate     = N · Cs / R_total                      
D0 and Cs are the bulk values for the compound at 37 °C. K is the effective hindrance in the nanochannel. It lumps wall
drag, adsorption and edge effects, and it depends on the compound and on the film thickness, so back it out from
release data for the same compound and the same film. Average K over the valid devices and use the measured film
thickness for each. Size the new die at nominal dimensions.
5. CAD data
Item
Requirement
3D model
STEP, AP214 or AP242. One complete well cell at full pitch, every finger and nanochannel modelled. True scale in
all axes; do not thicken the film. Four solids named HANDLE, BOX, DEVICE, CAP. Slots, channels and well are
voids; do not model the sacrificial film as a body. Cell centre at X = Y = 0, Z as in section 1. Square corners are fine.
Mask layout
DXF R2010 or later, full die, units µm, origin at die centre. All layers viewed from the cap side, L40 included (the
mask shop mirrors it). Finished sizes; the mask shop adds bias. Closed polylines, no overlaps within a layer, block
references allowed. Layers: L00_DIE, L10_INLET, L20_CHANNEL, L30_OUTLET, L40_WELL, L50_MARK,
L51_ID. REF_SEAL is for reference only. Die ID as polygons, not text entities.
Drawing
PDF, size B, two sheets, same views and tables as 40-2190. The release design basis table carries the calculated
nominal rate and the K, D0 and Cs behind it (new at Rev E).
File names
[part no.]_[die name]_[cell, mask or drawing]_rev[X]
6. Revision history
Rev
Date
Change
D
12/09/25
FINGER_STD_B replaces FINGER_STD_A (channel L 4 to 3)
E
05/04/26
Seal land Ø5000 to Ø5200. R12 added. Cell-level 3D model now required for new die
```

## DIR-0322\_NR-30\_design\_inputs.docx

[Open the file](inputs/DIR-0322_NR-30_design_inputs.docx) · Word document, 37 KB

#### Design Input Record DIR-0322: NR-30 release die

Ballona Medical, Inc. \| Long-Acting Implants \| Rev 1, 12/09/26

| Product        | BMD-417 six-month subcutaneous implant, mid-dose arm    |
|----------------|---------------------------------------------------------|
| Part           | NR-30 nanochannel release die, 40-2217, new part, rev A |
| Mask set / ECO | MS-118 / ECO-6041                                       |
| Predecessor    | NR-10, 40-2190 rev C (low-dose arm)                     |
| Requested by   | V. Richards, Program Lead                               |
| Design owner   | T. Abernathy, Implant Microsystems                      |

##### Requirements

| **ID** | **Requirement**                                                                                                             | **Source**                           |
|--------|-----------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| DI-1   | Nominal steady-state release of BMD-417: 30 µg/day at 37 °C. Calculated nominal of the released design within ±3 % of this. | Clinical Pharmacology memo, 12/08/26 |
| DI-2   | Reservoir held saturated for the full 180-day wear. Fill is 6.5 mg, with excess solid to the end.                           | FDS-417-03                           |
| DI-3   | Die outline 6.000 x 6.000 mm and thickness the same as NR-10. The die drops into housing 40-1877 with the existing seal.    | Mechanical                           |
| DI-4   | Seal land and active zone the same as NR-10.                                                                                | Mechanical                           |
| DI-5   | 0.100 µm film. It is the only film in the current process qualification.                                                    | Fabrication                          |
| DI-6   | FINGER_STD_B fingers, unchanged.                                                                                            | Fabrication                          |
| DI-7   | New mask set on all layers. Wells may be added or moved. Alignment marks stay where they are on NR-10.                      | Fabrication                          |
| DI-8   | Die ID reads NR-30 A, in the same place and style as NR-10.                                                                 | Design Assurance                     |
| DI-9   | All rules in DG-0147 Rev E met, no waivers.                                                                                 | Design Assurance                     |

##### Notes

Lot-to-lot spread (film thickness, CD, assay) is covered by the ±15 % release acceptance window in the finished-device specification and is outside this record. DI-1 is about centring the design.

The high-dose arm (60 µg/day) is on hold and will have its own record.

##### Review

| **Role**         | **Name**    | **Date** |
|------------------|-------------|----------|
| Program          | V. Richards | 12/09/26 |
| Fabrication      | A. Hussain  | 12/09/26 |
| Design Assurance | H. Cook     | 12/09/26 |

## TR-2261\_NR-10\_release\_data.xlsx

[Open the file](inputs/TR-2261_NR-10_release_data.xlsx) · Excel workbook, 10 KB

**Sheet: Devices**

| TR-2261  In vitro release, BMD-417, NR-10 rev C die |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Implant Microsystems test lab     Run 09/21/26 to 11/02/26     Reported 11/09/26     E. Tidwell |   |   |   |   |   |   |   |
| Method TM-311: 37 °C, pH 7.4 PBS receiver, sink conditions, HPLC-UV. Donor side saturated with excess solid throughout. Steady state taken as the linear portion, day 7 onward. |   |   |   |   |   |   |   |
| S/N | Lot | Wafer | Film / channel height, wafer mean (nm) | Wells | Fingers per well | Channel L, CD-SEM (µm) | Outcome |
| C-031 | 2607A | W04 | 99.6 | 52 | 4 | 3.02 | Valid |
| C-034 | 2607A | W04 | 99.6 | 52 | 4 | 3.02 | Valid |
| C-047 | 2607A | W09 | 100.3 | 52 | 4 | 2.97 | Valid |
| C-052 | 2607A | W09 | 100.3 | 52 | 4 | 2.97 | Valid |
| C-108 | 2609B | W02 | 100.9 | 52 | 4 | 3.01 | Valid |
| C-111 | 2609B | W02 | 100.9 | 52 | 4 | 3.01 | VOID. Epoxy seal leak found at teardown, rate climbs after day 10. Do not use. |
| C-119 | 2609B | W07 | 99.1 | 52 | 4 | 3 | Valid |
| C-126 | 2609B | W07 | 99.1 | 52 | 4 | 3 | Valid |

**Sheet: Cumulative 100 nm**

| NR-10 rev C, 100 nm film |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cumulative BMD-417 released, µg |   |   |   |   |   |   |   |   |
| Day | C-031 | C-034 | C-047 | C-052 | C-108 | C-111 | C-119 | C-126 |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 11.6 | 11.5 | 12.3 | 11.6 | 12.1 | 11.7 | 12.3 | 11.9 |
| 2 | 22.6 | 22 | 22.2 | 23.2 | 21.4 | 21.8 | 23.3 | 23.4 |
| 4 | 43.1 | 42.5 | 43.6 | 44.1 | 42.8 | 42.4 | 44.6 | 44.1 |
| 7 | 71.5 | 72.4 | 73.9 | 73.7 | 72.7 | 72.7 | 74.8 | 74.2 |
| 10 | 100.6 | 103.7 | 104 | 102.3 | 102.8 | 102.1 | 104.9 | 104.9 |
| 14 | 139 | 142.9 | 145.3 | 142.6 | 142.7 | 149.6 | 145 | 142.8 |
| 18 | 177.7 | 183.4 | 184.8 | 180.9 | 183.4 | 203.6 | 184.4 | 182.2 |
| 21 | 207.8 | 212.4 | 215.1 | 211.4 | 212.3 | 246.8 | 214 | 211.4 |
| 25 | 245.2 | 252.1 | 256.4 | 249.3 | 252.7 | 305.1 | 253.4 | 249.7 |
| 28 | 274.6 | 281.5 | 285.3 | 279.5 | 282 | 352.3 | 283.3 | 279.4 |
| 32 | 313.2 | 321.4 | 326.2 | 318.8 | 321.8 | 413.8 | 323 | 318.8 |
| 35 | 341.9 | 350.5 | 356.8 | 348.1 | 353 | 463.8 | 353.3 | 348.1 |
| 39 | 381.2 | 391.6 | 396.6 | 387.8 | 392.9 | 528.2 | 392.6 | 387.6 |
| 42 | 410.6 | 421.5 | 426.7 | 417.3 | 422.4 | 580.3 | 422.3 | 416.9 |

**Sheet: 60 nm film split**

| Lot 2604S, 60 nm film split (from TR-2198, run 05/11/26 to 06/22/26). Same die, 52 wells, 4 fingers. |   |   |   |
|---|---|---|---|
| Cumulative BMD-417 released, µg |   |   |   |
| Day | S-006 | S-009 | S-013 |
| 0 | 0 | 0 | 0 |
| 1 | 6.8 | 6.1 | 6.5 |
| 2 | 12.9 | 12.1 | 11.5 |
| 4 | 24.2 | 23.8 | 23.4 |
| 7 | 41.7 | 39.6 | 39.9 |
| 10 | 58.2 | 56.7 | 56.5 |
| 14 | 81.4 | 79 | 78.2 |
| 18 | 104.1 | 100.2 | 100.6 |
| 21 | 119.7 | 116.7 | 116.6 |
| 25 | 142.4 | 139 | 138.7 |
| 28 | 159.5 | 155.6 | 155.6 |
| 32 | 182 | 177.6 | 177.5 |
| 35 | 198.1 | 193.8 | 193.6 |
| 39 | 221.3 | 216.2 | 216.1 |
| 42 | 237 | 231.6 | 231.9 |
| S-006: wafer W11, film 60.4 nm |   |   |   |
| S-009: wafer W11, film 60.4 nm |   |   |   |
| S-013: wafer W12, film 59.7 nm |   |   |   |

**Sheet: Compound**

| BMD-417 properties at 37 °C, pH 7.4 PBS |   |   |   |
|---|---|---|---|
| Source: Formulation data sheet FDS-417-03, 07/30/26 |   |   |   |
| Property | Value | Unit | Note |
| Molecular weight | 4112 | g/mol | Peptide, 37 residues |
| Hydrodynamic diameter | 2.9 | nm | DLS |
| Free diffusion coefficient D0 | 0 | m²/s | DOSY NMR, dilute |
| Saturation concentration Cs | 2.8 | mg/mL | Stable over 180 days with excess solid |
