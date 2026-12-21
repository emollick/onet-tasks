# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-08\_Li\_concept\_review\_package.eml

[Open the file](inputs/2026-12-08_Li_concept_review_package.eml) · email, 2 KB

```
From: Amber Li <ali@oneidaridgeaero.com>
To: Carol Thomas <cthomas@tughillrecovery.com>
Cc: Albert Gutierrez <agutierrez@oneidaridgeaero.com>
Date: Tue, 08 Dec 2026 15:42:10 -0500
Subject: RE: OR-12 recovery system, concept review package

Carol,

Thank you for the call this morning. The requirements, interface drawing and mass properties you have are all at Rev B and are current. Answers to the points you raised:

1. Drawing format. PDF for the review, plus the DXF so that I can drop your pack outline and harness into our model. Inches, our FS/WL/BL datums.

2. Lid. We are designing it to lift off with the pack, held by two shear screws. A cold-gas ejector is fine with us. Assume the lid does not take any of your clearance and does not count in your 8.5 lb.

3. Bay floor. The four inserts are at 7.50 x 7.00 in, centered in the bay, as on sheet 2. Reaction up to 600 lb straight down is acceptable.

4. Harness. The forward legs can lie in the channels under the tear-out covers. The aft legs go straight from the fittings into the bay.

5. Colors. Any split of orange and white is acceptable as long as both can be seen from below.

The concept review is set for Thursday, January 7, at 10:00. Albert and I would like the package by December 18 so that we can read it before the holidays.

Regards,
Amber Li
Airframe Lead
Oneida Ridge Aerosystems, Inc.
Rome, NY


> From: Carol Thomas
> Sent: Monday, December 7, 2026 4:18 PM
> To: Amber Li
> Subject: OR-12 recovery system, concept review package
>
> Ms. Li,
>
> Before we start the concept I would like to confirm the revision of your
> documents, the drawing format you want, how the lid comes off, the load
> the bay floor will accept, and how the harness legs may be routed.
> I will call tomorrow at 9:00 if that suits you.
>
> Carol Thomas
> Chief Engineer
> Tug Hill Recovery Systems, Inc.
```

## ORA-5510-MP\_RevB\_mass\_properties.xlsx

[Open the file](inputs/ORA-5510-MP_RevB_mass_properties.xlsx) · Excel workbook, 10 KB

**Sheet: Items**

| ORA-5510-MP Rev B   OR-12 Bittern mass properties |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Prepared by A. Li, 2026-11-23. Weights in lb, stations in inches. FS and WL datums as ORA-5510. |   |   |   |   |   |   |   |
| Item | Description | Weight, lb | FS, in | WL, in | Moment FS, in-lb | Moment WL, in-lb | Basis |
| E01 | Fuselage pod structure | 14.2 | 43 | 7 | 610.6 | 99.4 | Weighed |
| E02 | Wing and carry-through | 19.6 | 51.5 | 11.2 | 1009.4 | 219.52 | Weighed |
| E03 | Tail booms and ruddervators | 8.7 | 94 | 11.5 | 817.8 | 100.05 | Weighed |
| E04 | Engine, propeller, muffler, mount | 13.9 | 73.5 | 8 | 1021.65 | 111.2 | Weighed |
| E05 | Fuel system, dry | 2.3 | 47 | 7 | 108.1 | 16.1 | Weighed |
| E06 | Avionics bay and datalink | 6.8 | 24 | 7 | 163.2 | 47.6 | Weighed |
| E07 | Batteries | 5.6 | 14 | 5 | 78.4 | 28 | Weighed |
| E08 | Wiring and connectors | 3.9 | 40 | 7 | 156 | 27.3 | Estimate from A/C 02 |
| E09 | Servos and linkages | 2.6 | 66 | 12 | 171.6 | 31.2 | Weighed |
| E10 | Landing skid and launch fittings | 3.1 | 48 | 0.5 | 148.8 | 1.55 | Weighed |
| E11 | Recovery system allowance | 8.5 | 62 | 10 | 527 | 85 | Allowance, see ORA-RS-0412 R-10 |
|   | Empty weight | 89.2 | 53.9524 | 8.5978 | 4812.55 | 766.92 |   |
| Loadable items |   |   |   |   |   |   |   |
| Item | Description | Weight, lb | FS, in | WL, in | Moment FS, in-lb | Moment WL, in-lb | Basis |
| P01 | Mapping camera payload | 10.2 | 17 | 5 | 173.4 | 51 | Weighed |
| P02 | EO/IR turret and relay payload (turret retracted) | 14.9 | 17.5 | 4.5 | 260.75 | 67.05 | Weighed |
| P03 | Training ballast plate | 8 | 17 | 5 | 136 | 40 | Weighed |
| F01 | Fuel, full, 3.7 gal | 22.3 | 48 | 7 | 1070.4 | 156.1 | 6.03 lb/gal |
| F02 | Fuel, reserve, 0.5 gal | 3 | 48 | 5 | 144 | 15 | 6.03 lb/gal |

**Sheet: Loadings**

| OR-12 loadings flown |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Recovery may be commanded in any of these loadings, at launch weight or after fuel burn. There is no jettison. |   |   |   |   |   |   |
| Loading | Description | Payload item | Fuel item | Weight, lb | CG FS, in | CG WL, in |
| L1 | Mapping, launch | P01 | F01 | 121.7 | 49.7646 | 8.0035 |
| L2 | Mapping, end of flight | P01 | F02 | 102.4 | 50.0972 | 8.134 |
| L3 | EO/IR relay, launch | P02 | F01 | 126.4 | 48.6052 | 7.8328 |
| L4 | EO/IR relay, end of flight | P02 | F02 | 107.1 | 48.7143 | 7.9269 |
| L5 | Training, launch | P03 | F01 | 119.5 | 50.3678 | 8.0587 |
| L6 | Training, end of flight | P03 | F02 | 100.2 | 50.8239 | 8.2028 |
| Fuel burns off evenly from full to reserve, so the CG stays between the launch and end-of-flight values. Lateral CG is within 0.1 in of BL 0. |   |   |   |   |   |   |

## ORA-5510\_RevB\_recovery\_interface.dxf

[Open the file](inputs/ORA-5510_RevB_recovery_interface.dxf) · CAD drawing (DXF), 82 KB

```
Drawing with 180 objects on the layers 0, Defpoints, OUTLINE, HIDDEN, CENTER, DIM, TEXT, BAY, FITTING, CG, BORDER, TITLE
Text in the drawing:
ONEIDA RIDGE AEROSYSTEMS, INC.   ROME, NY
OR-12 BITTERN, RECOVERY INTERFACE
DWG NO
ORA-5510
REV
B
SCALE
1:16
SHEET
1 OF 2
DATE
2026-11-19
WL 0
SIDE VIEW (LEFT SIDE)
FS 4.00
FS 34.00
FS 56.00
FS 80.00
FS 122.00
FS 69.00
RECOVERY BAY
SEE SHEET 2
FWD FITTINGS (2)
WL 14.00
AFT FITTINGS (2)
WL 14.00
CG: SEE ORA-5510-MP
PROPELLER 26.0 DIA
HUB WL 8.00, BLADES LEVEL
WHEN STOPPED
CL
HARNESS CHANNEL, 0.75 x 0.40,
BOTH SIDES, TEAR-OUT COVER
PLAN VIEW (LEFT HALF; AIRCRAFT SYMMETRICAL ABOUT CL)
SEMI-SPAN
TAIL SURFACES CANTED OUTBOARD; NO STRUCTURE
BETWEEN BOOMS AFT OF FS 82
NOTES
1. DIMENSIONS IN INCHES. FS = FUSELAGE STATION,
   WL = WATERLINE, BL = BUTTOCK LINE.
2. FITTINGS ARE 5/16 PIN CLEVISES AT BL 5.00 L AND R.
   PIN CENTERS AT WL 14.00.
3. NO OTHER HARD POINTS ARE AVAILABLE.
4. HARNESS CHANNELS RUN FROM FWD FITTINGS TO BAY
   (FS 35 TO 56). AFT FITTINGS ARE 1.0 IN AFT OF BAY.
5. BAY LID IS BY ORA. LID LIFTS CLEAR WITH THE PACK.
6. ENGINE IS STOPPED AND PROPELLER INDEXED LEVEL
   BEFORE THE RECOVERY COMMAND.
7. AFTMOST STRUCTURE IS THE TAIL TRAILING EDGE,
   FS 122.00.
ONEIDA RIDGE AEROSYSTEMS, INC.   ROME, NY
RECOVERY BAY DETAIL
DWG NO
ORA-5510
REV
B
SCALE
1:3
SHEET
2 OF 2
DATE
2026-11-19
PLAN, LID REMOVED
BL 0
CONNECTOR J14
INSIDE OF LID, WL 14.00
BAY FLOOR, WL 6.50
FS 56.00
FS 68.00
SECTION ON CL, LOOKING RIGHT
FWD
BAY NOTES
1. INSIDE CLEAR DIMENSIONS ARE SHOWN. BAY WALLS ARE 0.06 CARBON LAMINATE.
2. FLOOR INSERTS (4) ARE 10-32, RATED 300 LB LIMIT EACH IN TENSION OR COMPRESSION.
3. J14 CARRIES 28 V COMMAND, 28 V POWER (3 A MAX) AND GROUND.
4. KEEP 0.25 IN CLEAR OF WALLS AND LID ALL ROUND THE PACK.
```

## ORA-5510\_RevB\_recovery\_interface.pdf

[Open the file](inputs/ORA-5510_RevB_recovery_interface.pdf) · PDF, 233 KB

2 drawn or scanned pages (233 KB).

## ORA-RS-0412\_RevB\_requirements.pdf

[Open the file](inputs/ORA-RS-0412_RevB_requirements.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Oneida Ridge Aerosystems, Inc.
ORA-RS-0412 Rev B
Proprietary to Oneida Ridge Aerosystems. Released 2026-11-30.
Page 1
Parachute Recovery System for the OR-12 Bittern
System requirements, ORA-RS-0412 Rev B
Prepared
Amber Li, Airframe Lead
2026-11-24
Approved
Albert Gutierrez, Program Manager
2026-11-30
Change in Rev B
R-06 riser load reduced from 1,050 lb to 900 lb after fitting tests. R-12
added.
1. Purpose
ORA needs a parachute recovery system for the OR-12 Bittern, a catapult-launched unmanned aircraft used for
shoreline and corridor mapping and for radio relay. The parachute is the normal means of landing on every
flight and the emergency means of recovery in the air. This document states what the system must do. The
choice of canopy, deployment method and harness is left to the supplier.
2. Aircraft
Item
Value
Configuration
Pusher engine, twin booms, outboard-canted ruddervators
Wing span / overall length
136 in / 118 in
Weights and CG
ORA-5510-MP Rev B, sheet Loadings
Minimum steady speed, level flight
38 KEAS
Normal recovery speed
48 KEAS
Maximum dive speed
85 KEAS
Recovery bay, fittings and harness channels
ORA-5510 Rev B
Landing surface
Fields, gravel bars and snow. Aircraft lands on its belly skid with the turret
retracted
3. Operation
In a normal recovery the operator flies the aircraft level over the landing area and commands recovery at about
300 ft above ground. The autopilot stops the engine, indexes the propeller level and then passes the command
to the recovery system. In an emergency the autopilot or the operator may send the command at any point in
the flight envelope, including a stall, a spin or a dive. After touchdown the operator commands the release so
that the wind does not drag the aircraft. The system is repacked at the field and flown again the same day.
4. Requirements
No.
Requirement
R-01
Recover the aircraft upright in every loading of ORA-5510-MP.
R-02
Steady rate of descent not more than 20.0 ft/s at 5,000 ft density altitude, at the heaviest loading.
R-03
Deploy at any speed from 42 to 85 KEAS and at any density altitude from sea level to 10,000 ft.
R-04
When commanded at 250 ft above ground in level flight, at any speed in R-03, the canopy is fully inflated by 50 ft
above ground.
R-05
Extraction does not rely on airflow over the aircraft. The bay may be in the wake of a stalled wing.

--- page 2 of 2 ---
Oneida Ridge Aerosystems, Inc.
ORA-RS-0412 Rev B
Proprietary to Oneida Ridge Aerosystems. Released 2026-11-30.
Page 2
No.
Requirement
R-06
Peak riser load not more than 900 lb limit at any condition in R-03, at the heaviest loading.
R-07
Average oscillation in steady descent within +/- 15 degrees.
R-08
Pitch attitude in steady descent between 2 and 8 degrees nose up in every loading, so that the aft end of the
skid touches first.
R-09
Attach only at the four fittings on ORA-5510.
R-10
Total weight of all supplier-furnished parts, with growth, not more than 8.5 lb. The bay lid is ORA weight.
R-11
Stow within the recovery bay, with 0.25 in clearance between the pack and the walls and lid. Harness legs may
run in the channels shown.
R-12
No pyrotechnic or other energetic devices. Stored gas is acceptable.
R-13
Release the canopy from the aircraft on command after touchdown, in surface wind up to 20 kt.
R-14
Repack at the field by two people with hand tools and no powered press.
R-15
Store and operate from -20 F to 110 F.
R-16
Operate from 28 V at connector J14, 3 A maximum.
R-17
Canopy in international orange and white.
5. Concept review
ORA will hold a concept review before detail design. The supplier provides a concept drawing and the sizing
behind it. The drawing shows the system stowed and deployed, with principal dimensions, interfaces and parts.
ORA will check the drawing against ORA-5510 and will use it to start the lid and channel cover design, so the
pack outline, harness runs and confluence position should be firm enough for that purpose.
6. Applicable documents
Number
Title
ORA-5510 Rev B
OR-12 recovery interface (2 sheets)
ORA-5510-MP Rev B
OR-12 mass properties
```

## THR-B\_border.dxf

[Open the file](inputs/THR-B_border.dxf) · CAD drawing (DXF), 49 KB

```
Drawing with 86 objects on the layers 0, Defpoints, THR-BORDER, THR-TITLE, THR-TEXT, THR-OBJECT, THR-TEXTILE, THR-HARDWARE, THR-CUSTOMER, THR-HIDDEN, THR-CENTER, THR-DIM
Text in the drawing:
A
A
B
B
C
C
D
D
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
TUG HILL RECOVERY SYSTEMS, INC.
WATERTOWN, NY
TITLE
[TITLE]
CUSTOMER
[CUSTOMER]
AIRCRAFT
[AIRCRAFT]
CUST. INTERFACE DWG
[ICD NO]
DWG NO
[THR-C-xxxx]
REV
[-]
SCALE
[ ]
SHEET
[ OF ]
DRAWN
[NAME]
DATE
[DATE]
CONCEPT. NOT FOR MANUFACTURE.
DIMENSIONS IN INCHES UNLESS NOTED.
CANOPY DIMENSIONS ARE FINISHED,
LAID FLAT, NO TENSION.
PROPRIETARY TO THR AND THE NAMED
CUSTOMER. FORM THR-B, 2024-03
```

## THR-EDP-03\_RevF\_concept\_design\_practice.docx

[Open the file](inputs/THR-EDP-03_RevF_concept_design_practice.docx) · Word document, 41 KB

#### THR-EDP-03 Concept design of recovery systems

| Rev | Date       | Change                                                                         |
|-----|------------|--------------------------------------------------------------------------------|
| D   | 2023-11-02 | Cross canopy added after TR-23-05                                              |
| E   | 2025-03-20 | Opening load method changed from curve to closed form. Cold-gas ejectors added |
| F   | 2026-05-14 | Growth factors split into textile and hardware. Drawing contents revised       |

##### 1 Use

This practice sets the method, factors and paperwork for a concept that goes to a customer for review. Component data is in the current THR component data workbook. Where a customer requirement is tighter than this practice, the customer requirement governs.

##### 2 Canopy size

Size on the heaviest recovery weight and the density altitude at which the customer states the rate of descent. Use total aircraft weight, recovery system included. Standard atmosphere densities:

| Density altitude, ft | 0        | 2,500    | 5,000    | 7,500    | 10,000   |
|----------------------|----------|----------|----------|----------|----------|
| Density, slug/ft3    | 0.002377 | 0.002208 | 0.002048 | 0.001898 | 0.001756 |

> *Required CD0·S0 = 1.05 · 2W / (ρ · V²)*

The 1.05 covers manufacturing tolerance and drag scatter between tests. Round the canopy up to the next 0.5 ft: nominal diameter D0 for round canopies, arm length L for the cross. D0 is the diameter of a circle of area S0. For the cross:

> *arm width = 0.30 L S0 = 0.51 L² D0 = √(4 S0 / π)*

State the rate of descent that results from the rounded canopy, without the 1.05.

##### 3 Canopy type

Run every type we build through sizing, opening load, weight and pack volume, and choose on the numbers. Opening load, oscillation, weight and volume usually settle it. Where more than one type meets everything, take the lighter. Reefing at our sizes means a cutter, so it is available only where the customer accepts pyrotechnics. We have no slider test data and do not offer sliders at concept.

##### 4 Opening load

We use the Pflanz form with gravity neglected during fill, and drag area growing as the square of time (all types, unreefed):

> *A = 2W / (ρ · g · CD0S0 · v · tf), where v · tf = n · D0*
>
> *τ = (1.5 A)^(1/3), not more than 1*
>
> *X1 = τ² / (1 + τ³ / (3A))²*
>
> *Fx = q · CD0S0 · Cx · X1, q at line stretch*

Here g is 32.174 ft/s² and all lengths are in feet. Check at maximum deployment speed at the bottom and the top of the customer’s deployment altitude range and carry the larger load. A speed given in KEAS gives the same q at every altitude (1 kt = 1.6878 ft/s).

##### 5 Strength

Required strength is the limit load in the part times the design factor. The factor is safety factor times load asymmetry, divided by joint, abrasion and moisture efficiencies.

| Part            | Safety | Asymmetry | Joint | Abrasion | Moisture | Design factor |
|-----------------|--------|-----------|-------|----------|----------|---------------|
| Suspension line | 1.5    | 1.10      | 0.90  | 0.95     | 1.00     | 1.93          |
| Riser           | 1.5    | 1.00      | 0.80  | 0.95     | 0.95     | 2.08          |
| Harness leg     | 1.5    | 1.10      | 0.80  | 0.95     | 0.95     | 2.29          |

- Suspension line: limit load is Fx / (N cos φ), where sin φ = 0.5 Dp / Ls.

- Riser: limit load is Fx.

- Harness leg: assume two of the four legs carry all of Fx. Limit load is Fx / (2 cos β), where β is the largest angle between any leg and the riser.

- Ground release and links: rated limit load at least 1.5 Fx at the release, and at least 1.5 times its share at each link.

- Cloth: Fx / S0 within the use limit for the cloth.

Take the lightest stock part that meets the requirement, subject to the remarks in the data workbook.

##### 6 Weight and pack volume

- Canopy weight: S0 (yd²) × cloth weight × construction factor.

- Lines: N × (Ls + 2 ft for loops and take-up) × line weight.

- Riser and harness legs: cut length plus 1 ft per piece for sewn ends.

- Growth: 8 % on textiles, 3 % on hardware. Quote the weight with growth.

- Pack density, textiles: 22 lb/ft³ folded by hand, 34 lb/ft³ with the hydraulic press. Textiles are canopy, lines, riser, harness, sleeve and bag. Count the whole harness in the pack, even where part of it lies in channels.

- Add 15 in³ for the ground release and links, which stow on the pack.

The pack is drawn as a rectangular block in the space left above the deployment device. Ejector capacity is checked against textiles plus ground release and links, with growth.

##### 7 Deployment and height loss

The sequence is command, pack ejection, line stretch, fill, steady descent. Take time to line stretch from the hardware sheet and tf = n D0 / v, with v the true speed at line stretch. Assume speed along the path is unchanged up to line stretch.

Find height loss by a step integration of a point mass from level flight at minimum deployment speed: no lift and no aircraft drag from the command, free fall to line stretch, then canopy drag area growing as (t / tf)² to the full CD0S0. A step of 0.05 s or less is adequate. Check the same altitudes as in section 4. Full inflation is the end of fill.

##### 8 Riser and harness

- All four legs meet at one confluence point. The ground release sits there, below the riser.

- In steady descent the CG hangs directly below the confluence. Place the confluence so that pitch attitude stays in the customer’s band for every loading.

- No leg more than 35° from the riser.

- With the harness pulled straight aft from the aft fittings, the upper end of the riser must reach at least 24 in past the aftmost structure, so that the links and lines start clear of the tail.

- Give leg lengths pin to confluence, to the nearest 0.5 in.

- On pusher aircraft put the abrasion sleeve on the lower riser.

##### 9 Concept drawing

Two B-size sheets on the THR-B border, each view at a stated scale.

**Sheet 1, stowed:**

- aircraft side view with bay, fittings and harness run

- bay plan and section with deployment device, pack and ground release, dimensioned, with clearances

- parts list: item, THR part number, description, quantity, weight

**Sheet 2, deployed:**

- steady descent elevation with canopy, lines, riser, harness and aircraft, and the overall dimensions

- canopy laid flat, with finished dimensions, panel colors and line attachment points

- harness geometry: confluence FS and WL, leg lengths and angles

- deployment sequence with times and speeds at the low-speed and high-speed ends

- design data table: weight, canopy type and size, rate of descent, opening load, system weight, pack volume

##### 10 Sizing workbook

One Excel workbook with live formulas, readable by someone who was not there: inputs with sources, comparison of all canopy types, the chosen system (opening load, strength, weight, volume, height loss, harness), and a table that sets each customer requirement against the value achieved and the margin. The time-step integration may be in the workbook or pasted in as a table of results with the method named.

## THR\_component\_data\_2026-10.xlsx

[Open the file](inputs/THR_component_data_2026-10.xlsx) · Excel workbook, 11 KB

**Sheet: Canopies**

| THR component data: canopies |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Issue 2026-10. Maintained by V. Sims. Coefficients are referred to S0 and come from THR flight and tow tests, or from the handbook where marked H. |   |   |   |   |   |   |   |   |   |   |   |
| Type | CD0 at 18 to 22 ft/s | Opening force coeff. Cx | Fill constant n (tf = n D0 / v) | Average oscillation, +/- deg | Line length Ls / D0 | Inflated dia. Dp / D0 | Inflated height hp / D0 | Construction factor on cloth weight | Largest built, D0 ft | Test basis | Remarks |
| Flat circular | 0.76 | 1.7 | 8 | 25 | 1 | 0.67 | 0.28 | 1.15 | 28 | TR-19-04, TR-22-07 | Cargo and target drones |
| Conical, 25 deg | 0.82 | 1.8 | 8 | 20 | 1 | 0.7 | 0.28 | 1.16 | 24 | TR-21-02 | Best drag for cloth used |
| Extended skirt, 10 % flat | 0.8 | 1.4 | 10 | 12 | 1 | 0.66 | 0.29 | 1.18 | 26 | TR-20-11, H (Cx) | Most of our UAS work to 2023 |
| Ringslot | 0.6 | 1.05 | 14 | 8 | 1 | 0.67 | 0.28 | 1.3 | 30 | TR-18-03, H (n) | Slots hemmed both edges; heavy for size |
| Cross | 0.7 | 1.2 | 11.7 | 3 | 1.1 | 0.7 | 0.26 | 1.2 | 28 | TR-23-05, TR-25-01 | Arm width 0.30 L. TR-25-01 was a 118 lb UAS |
| Line count: cross, 6 lines per arm end, 24 total, for arm widths to 10 ft. All other types, D0 in feet rounded up to the next multiple of 4. |   |   |   |   |   |   |   |   |   |   |   |
| Construction factor covers seams, hems, reinforcing tapes, thread and, on the cross, the lines carried over the arms. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cloth**

| Canopy cloth |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Use limit is the opening load divided by S0, from loft experience with each cloth. |   |   |   |   |   |   |   |
| THR PN | Cloth | Weight, oz/yd2 | Use limit Fx/S0, psf | Grab strength, lb/in | Colors in stock | Stock, yd (60 in wide) | Remarks |
| F-07 | Nylon ripstop, 20 denier, silicone finish | 0.7 | 0.75 | 22 | White, gray | 210 | Slippery to sew. Small canopies |
| F-11 | Nylon ripstop, 30 denier, low porosity | 1.1 | 4 | 42 | Intl. orange, white, black | 640 | Standard cloth |
| F-16 | Nylon ripstop, 40 denier | 1.6 | 7.5 | 60 | Intl. orange, OD | 185 |   |
| F-22 | Nylon, 70 denier twill | 2.2 | 14 | 90 | OD | 60 | Old stock from target program, do not quote |

**Sheet: Lines and webbing**

| Suspension line and webbing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Strengths are minimum breaking, unsewn. |   |   |   |   |   |   |
| THR PN | Material | Strength, lb | Weight, lb per 100 ft | Form | Stock, ft | Remarks |
| SL-150 | HMPE braid | 150 | 0.045 | Line | 6200 | Pilot chutes and D0 under 12 ft only |
| SL-250 | HMPE braid | 250 | 0.075 | Line | 9800 |   |
| SL-400 | HMPE braid | 400 | 0.11 | Line | 4100 |   |
| SL-600 | HMPE braid | 600 | 0.17 | Line | 2500 |   |
| SL-550N | Nylon, Type III | 550 | 0.45 | Line | 3000 | Where stretch is wanted |
| WB-15 | Aramid webbing, 9/16 in | 1500 | 1.3 | Webbing | 900 | Fits 0.40 deep channels, flat |
| WB-25 | Aramid webbing, 3/4 in | 2500 | 2.2 | Webbing | 750 | Fits 0.40 deep channels, flat |
| WB-40 | Aramid webbing, 1 in | 4000 | 3.4 | Webbing | 600 |   |
| WB-60 | Aramid webbing, 1-3/4 in | 6000 | 5.3 | Webbing | 220 |   |

**Sheet: Hardware**

| Deployment, release and small hardware |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sizes are length x width x height, inches. Weights include mounting screws and pigtails. |   |   |   |   |   |   |   |   |
| THR PN | Description | Weight, lb | Size, in | Rating | Time, command to line stretch, s | Current at 28 V, A | Temp. range, F | Remarks |
| SPC-24 | Spring pilot chute, 24 in, with servo latch | 0.6 | 9.0 x 8.0 x 1.5 | Pack to 8 lb | 1.2 at 35 KEAS | 1.0 | -40 to 140 | Needs airflow over the bay, 35 KEAS or more |
| CGE-2 | Cold-gas (nitrogen) pack ejector | 1.05 | 8.5 x 8.0 x 1.7 | Pack to 4.0 lb | 0.6 | 1.8 | -30 to 130 | Self-contained, hand refilled. Reaction 310 lb |
| CGE-3 | Cold-gas (nitrogen) pack ejector | 1.3 | 9.0 x 8.5 x 2.0 | Pack to 7.0 lb | 0.6 | 1.8 | -30 to 130 | As CGE-2. Reaction 440 lb. Holes 7.50 x 7.00 |
| CGE-4 | Cold-gas (nitrogen) pack ejector | 2.15 | 10.5 x 9.0 x 2.6 | Pack to 11.0 lb | 0.6 | 2.4 | -30 to 130 | As CGE-2. Reaction 690 lb |
| PM-3 | Pyrotechnic mortar, 3 in | 1.1 | 3.2 dia x 9.5 | Pack to 5.0 lb | 0.35 | 4.0 | -65 to 165 | Class 1.4 cartridge |
| GR-15 | Ground release, electromechanical | 0.3 | 2.8 x 1.6 x 1.3 | 1,500 lb limit |   | 1.1 | -40 to 140 | Needs under 60 lb to open; ground use only |
| GR-35 | Ground release, electromechanical | 0.62 | 3.6 x 2.1 x 1.6 | 3,500 lb limit |   | 1.6 | -40 to 140 | As GR-15 |
| GR-15P | Ground release, pyrotechnic | 0.22 | 2.4 x 1.5 x 1.2 | 1,500 lb limit |   | 3.5 | -65 to 165 | Class 1.4 cutter |
| CL-6 | Soft link, for 6 lines | 0.015 |   | 1,400 lb |   |   |   | One per group of 6 lines |
| CL-P | Harness end sleeve and pin, 5/16 | 0.04 |   | 2,000 lb |   |   |   | One per fitting |
| DB-S | Deployment bag, small | 0.22 | To suit | To 350 in3 |   |   |   | Textile |
| DB-M | Deployment bag, medium | 0.3 | To suit | To 650 in3 |   |   |   | Textile |
| AS-36 | Abrasion sleeve, 36 in | 0.05 |   |   |   |   |   | Textile. Over lower riser on pusher aircraft |
