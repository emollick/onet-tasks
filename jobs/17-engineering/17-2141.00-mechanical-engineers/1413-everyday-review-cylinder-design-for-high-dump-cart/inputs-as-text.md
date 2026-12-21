# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 350-GA-02\_revC\_lift\_tip\_geometry.pdf

[Open the file](inputs/350-GA-02_revC_lift_tip_geometry.pdf) · PDF, 47 KB

```
PIN COORDINATES, STOWED (in)   X from pivot A, + right.  Y from frame datum, + up
PT
DESCRIPTION
X
Y
A
Arm pivot on mast
0.00
84.00
B
HD-01 base pin, frame
47.65
15.43
C
HD-01 rod pin, lift arm
35.45
77.75
D
Arm / carrier pin
82.72
69.41
E
Hopper hinge on carrier
8.00
44.00
F
HD-02 base pin, carrier
38.60
18.24
G
HD-02 rod pin, hopper
42.44
60.06
CG
Hopper + full load
48.00
66.00
NOTES
1. Fore and aft lift stations identical. One HD-01 and one HD-02 at each end of hopper.
2. Datum is 14 in above grade on 16.5L-16.1 tires.
3. HD-02 base pin F: carrier plate not cut. Pin may move up to 3.00 in, away
    from pin G along the stowed cylinder centerline. Do not move A, B, C, D, E or G.
4. HD-01 carries internal stops both ends. Arms do not touch frame stops.
5. HD-02 internal stops both ends. Hopper does not touch carrier at full tip.
6. HD-03 to HD-07 not shown. See cylinder schedule for envelopes.
MIMBRES ORCHARD EQUIPMENT CO.
Deming, New Mexico
HD-350 HIGH DUMP CART
LIFT AND TIP GEOMETRY, END VIEW
DWG  350-GA-02     REV C     SHEET 1 OF 1
DRAWN  K. HARRIS  09/29/26     CHKD  T. NUNEZ  10/06/26
SCALE: NONE     PRELIMINARY, NOT RELEASED FOR FABRICATION
STOWED / LOADING  (looking forward, aft end plate removed)
A  arm pivot
B  HD-01 base pin
C  HD-01 rod pin
D  arm / carrier pin
E  hopper hinge
F  HD-02 base pin
G  HD-02 rod pin
CG (hopper + product)
RAISED AND TIPPED  (smaller scale)
Hinge height 151 in
above grade
HD-01 extended 108.0
HD-02 extended 72.0
Arm travel 79.2°
Tip 69.6°
(69° min to clean out)
```

## 350-HYD-03\_revC\_cylinder\_schedule.xlsx

[Open the file](inputs/350-HYD-03_revC_cylinder_schedule.xlsx) · Excel workbook, 9 KB

**Sheet: Cylinder Schedule**

| MIMBRES ORCHARD EQUIPMENT CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HD-350 High Dump Cart: hydraulic cylinder schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Doc 350-HYD-03   Rev C   10/09/2026   K. Anderson / K. Harris   PRELIMINARY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All dims in inches. Lengths are pin center to pin center. Forces are per cylinder and include the load factor in DB-350-01. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Function | Qty / cart | Bore | Rod | Stroke | Stowed length (max available) | Mount base / rod | Pin dia | Ports (both) | Section flow (gpm) | Max time to extend (s) | Max push (lb) | Max pull (lb) | Can stall against outside stop at full extension? | Load-holding valve |
| HD-01 | Hopper lift | 2 | 4 | 2.5 | 44.5 | 63.5 | Cross tube / Cross tube | 1.5 | SAE-10 | 28 | 12 | 23360 | None | No | Integral |
| HD-02 | Hopper tilt | 2 | 3 | 1.75 | 30 | 42 | Cross tube / Cross tube | 1.25 | SAE-10 | 24 | 6 | 10230 | 3760 | No | Integral |
| HD-03 | Stabilizer leg | 2 | 3 | 1.5 | 24 | 36 | Cross tube / Cross tube | 1.25 | SAE-8 | 12 | 8 | 9500 | 600 | Yes | Integral |
| HD-04 | Tongue swing | 1 | 3.5 | 2 | 20 | 32 | Cross tube / Cross tube | 1.5 | SAE-10 | 12 | 5 | 15000 | 13000 | Yes | None |
| HD-05 | Inlet chute fold | 1 | 2 | 1.25 | 24 | 33.5 | Cross tube / Cross tube | 1 | SAE-8 | 12 | 4 | 1100 | 900 | No | None |
| HD-06 | Hopper lid | 2 | 2 | 1.125 | 36 | 50 | Clevis / Clevis | 1 | SAE-8 | 12 | 6 | 850 | 600 | No | None |
| HD-07 | Tongue jack | 1 | 2.5 | 1.5 | 14 | 25 | Cross tube / Cross tube | 1 | SAE-8 | 6 | 5 | 4500 | 300 | Yes | Integral |
| HD-08 | Ladder fold | 0 | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Cylinders to be standard Picacho Series PW. No specials on this machine. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where two cylinders share a section, section flow is the total to the pair. Each section has an adjustable flow limiter on both work ports, shared setting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump, pressures, fluid, finish and service duty: see DB-350-01. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loads by Position**

| HD-01 and HD-02 axial load through the stroke |   |   |   |   |   |
|---|---|---|---|---|---|
| Per cylinder, full hopper, load factor included. + is push (rod in compression), - is pull. Source: T. Nunez geometry run 10/06/2026, drawing 350-GA-02 Rev C. |   |   |   |   |   |
| No credit taken for product leaving the hopper as it tips. Values between points are smooth. |   |   |   |   |   |
| Item | % stroke | Stroke out (in) | Pin to pin (in) | Arm or tip angle from stowed (deg) | Axial load (lb) |
| HD-01 | 0 | 0 | 63.5 | 0 | 23360 |
| HD-01 | 0.25 | 11.125 | 74.625 | 18.1 | 21920 |
| HD-01 | 0.5 | 22.25 | 85.75 | 36 | 20670 |
| HD-01 | 0.75 | 33.375 | 96.875 | 55.5 | 18320 |
| HD-01 | 1 | 44.5 | 108 | 79.2 | 12330 |
| HD-02 | 0 | 0 | 42 | 0 | 10230 |
| HD-02 | 0.25 | 7.5 | 49.5 | 13.6 | 9390 |
| HD-02 | 0.5 | 15 | 57 | 28.8 | 7720 |
| HD-02 | 0.75 | 22.5 | 64.5 | 46.4 | 4450 |
| HD-02 | 1 | 30 | 72 | 69.6 | -3760 |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| A | 08/21/2026 | K. Harris | First issue from HD-250 schedule, scaled for 350 cu ft hopper. |
| B | 09/18/2026 | K. Harris | HD-08 ladder fold deleted. HD-02 stroke 28.00 to 30.00 for clean-out angle. |
| C | 10/09/2026 | K. Anderson | Loads updated from 10/06 geometry run. HD-06 changed to clevis mounts. Section flows set. |

## DB-350-01\_revB\_design\_basis.docx

[Open the file](inputs/DB-350-01_revB_design_basis.docx) · Word document, 39 KB

**Design basis: hydraulics and cylinders**

| **Document**                 | **DB-350-01 Rev B, 10/08/2026**                               |
|------------------------------|---------------------------------------------------------------|
| **Prepared by**              | Keisha Anderson, product engineering                          |
| **Loads and geometry**       | Tunde Nunez                                                   |
| **Dealer and field support** | Delia Stone                                                   |
| **Goes with**                | 350-HYD-03 cylinder schedule, 350-GA-02 lift and tip geometry |

#### 1. What the machine does

The HD-350 takes in-shell pecans from the harvester, lifts the hopper, and tips it into a road trailer. It replaces the HD-250. Hopper volume goes from 250 to 350 cu ft. One loading cycle is: lid open, chute out, fill, chute in, lid closed, legs down, lift, tip, return, legs up.

First two carts ship to growers for the 2027 harvest. Production after that is planned at 40 carts a year.

#### 2. Hydraulic system

| **Item**                           | **Value**                                                                                                                   |
|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **Pump**                           | Gear pump on cart, 540 PTO, 28 gpm at rated speed. One function at a time.                                                  |
| **Main relief**                    | 2,750 psi at the valve inlet. All sections see it. No port reliefs.                                                         |
| **Pressure at the cylinder ports** | 2,500 psi while moving at rated flow. Full relief setting when stalled.                                                     |
| **Valve**                          | Six-section manual, open center. Flow limiter on each section, set to the schedule value for both directions.               |
| **Fluid**                          | Biodegradable synthetic ester, HEES, ISO VG 46. Required by two of our larger growers, so we are filling all carts with it. |
| **Fluid temperature**              | 185 °F sustained in the tank during harvest, measured on HD-250. Cold start 0 °F.                                           |
| **Filtration**                     | 10 micron return, target 18/16/13                                                                                           |

#### 3. Loads

| **Item**                                         | **Weight (lb)** |
|--------------------------------------------------|-----------------|
| **Product, 350 cu ft at 30 lb/cu ft with trash** | 10,500          |
| **Hopper with lids**                             | 4,100           |
| **Carrier, tip cylinders, share of arms**        | 1,900           |
| **Total on the lift arms**                       | 16,500          |

Loads split evenly between the fore and aft stations. A factor of 1.15 for shock and pin friction is already in every load on the schedule. Please do not add another.

HD-03: the 9,500 lb push is the worst leg reaction. The legs can bottom against firm ground at any extension, and the operator will lean on the lever. Same for HD-07. HD-04 can be jammed against either drawbar stop.

#### 4. Space and what can still change

- HD-01: frame and arms are cut. 63.50 in stowed and 44.50 in stroke are fixed.

- HD-02: the carrier end plate is not cut. The base pin can move up to 3.00 in, away from the rod pin along the stowed centerline. Stroke has to stay at 30.00 in. We need at least 69 degrees of tip.

- HD-03 to HD-07: stowed lengths and strokes are fixed. Room around all barrels is fine for any PW bore up to 4 in.

- Rod diameters, port sizes and section flow settings can change on any of them. We would rather not change bores, the valve pressure setting or the pump.

#### 5. Environment and finish

Orchard floor harvest in southern New Mexico, west Texas and Arizona. Heavy fine dust from October to February. Carts sit outside the rest of the year. Fertilizer and gypsum residue is common on parked equipment.

Exposed rods must pass 240 hours neutral salt spray to ASTM B117. This is in our paint and finish standard and applies to the whole machine. We would like one seal package and one rod finish across all seven cylinders.

#### 6. Duty and service

The HD-250 dump log for the 2025-26 season covers five carts. Use the busiest cart on it as the design case, for dumps and for hours. Assume an HD-350 makes the same number of dumps in a season, since growers who buy the bigger cart run bigger harvesters. Cycles per dump for each cylinder are on the schedule. HD-07 is one cycle per working day.

The HD-250 operator manual says to reseal all cylinders every five seasons. Dealer support wants to know if that still holds for the HD-350, and how many dealer shop hours a season to plan for cylinder service. Operator greasing and daily checks are done by the grower.

## HD-250\_dump\_log\_2025-26.csv

[Open the file](inputs/HD-250_dump_log_2025-26.csv) · CSV table, 22 KB

| Date | Cart SN | Grower | Hour meter start | Hour meter end | Dumps | Notes |
|---|---|---|---|---|---|---|
| 10/27/2025 | HD250-0126 | Mesquite Bend Pecans | 1975.4 | 1985.2 | 29 |   |
| 10/28/2025 | HD250-0126 | Mesquite Bend Pecans | 1985.2 | 1994.8 | 23 |   |
| 10/29/2025 | HD250-0126 | Mesquite Bend Pecans | 1994.8 | 2004.4 | 27 |   |
| 10/30/2025 | HD250-0126 | Mesquite Bend Pecans | 2004.4 | 2013.5 | 24 |   |
| 10/31/2025 | HD250-0126 | Mesquite Bend Pecans | 2013.5 | 2023.1 | 27 |   |
| 11/01/2025 | HD250-0126 | Mesquite Bend Pecans | 2023.1 | 2031.0 | 17 |   |
| 11/03/2025 | HD250-0117 | Dona Ana Pecan Farms | 1412.3 | 1420.5 | 22 |   |
| 11/03/2025 | HD250-0126 | Mesquite Bend Pecans | 2031.0 | 2041.1 | 24 |   |
| 11/04/2025 | HD250-0117 | Dona Ana Pecan Farms | 1420.5 | 1428.4 | 16 |   |
| 11/04/2025 | HD250-0126 | Mesquite Bend Pecans | 2041.1 | 2049.5 | 21 |   |
| 11/05/2025 | HD250-0117 | Dona Ana Pecan Farms | 1428.4 | 1434.8 | 15 |   |
| 11/05/2025 | HD250-0126 | Mesquite Bend Pecans | 2049.5 | 2058.4 | 25 |   |
| 11/05/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 212.7 | 221.0 | 21 |   |
| 11/06/2025 | HD250-0117 | Dona Ana Pecan Farms | 1434.8 | 1442.7 | 19 |   |
| 11/06/2025 | HD250-0126 | Mesquite Bend Pecans | 2058.4 | 2068.1 | 29 |   |
| 11/06/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 221.0 | 229.9 | 22 |   |
| 11/07/2025 | HD250-0117 | Dona Ana Pecan Farms | 1442.7 | 1449.9 | 16 |   |
| 11/07/2025 | HD250-0126 | Mesquite Bend Pecans | 2068.1 | 2077.1 | 23 |   |
| 11/07/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 229.9 | 238.9 | 24 |   |
| 11/08/2025 | HD250-0117 | Dona Ana Pecan Farms | 1449.9 | 1457.5 | 17 |   |
| 11/08/2025 | HD250-0126 | Mesquite Bend Pecans | 2077.1 | 2086.4 | 23 |   |
| 11/08/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 238.9 | 246.3 | 16 |   |
| 11/10/2025 | HD250-0117 | Dona Ana Pecan Farms | 1457.5 | 1466.3 | 19 |   |
| 11/10/2025 | HD250-0121 | Stahl Road Orchards | 1088.6 | 1096.5 | 16 |   |
| 11/10/2025 | HD250-0126 | Mesquite Bend Pecans | 2086.4 | 2096.5 | 26 |   |
| 11/10/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 246.3 | 255.0 | 22 |   |
| 11/11/2025 | HD250-0117 | Dona Ana Pecan Farms | 1466.3 | 1474.6 | 18 |   |
| 11/11/2025 | HD250-0121 | Stahl Road Orchards | 1096.5 | 1103.0 | 14 |   |
| 11/11/2025 | HD250-0126 | Mesquite Bend Pecans | 2096.5 | 2105.6 | 28 |   |
| 11/11/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 255.0 | 264.0 | 21 |   |
| 11/12/2025 | HD250-0117 | Dona Ana Pecan Farms | 1474.6 | 1482.9 | 23 |   |
| 11/12/2025 | HD250-0121 | Stahl Road Orchards | 1103.0 | 1110.1 | 18 |   |
| 11/12/2025 | HD250-0126 | Mesquite Bend Pecans | 2105.6 | 2115.0 | 28 |   |
| 11/12/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 264.0 | 272.4 | 18 |   |
| 11/13/2025 | HD250-0117 | Dona Ana Pecan Farms | 1482.9 | 1490.5 | 16 |   |
| 11/13/2025 | HD250-0121 | Stahl Road Orchards | 1110.1 | 1118.2 | 18 |   |
| 11/13/2025 | HD250-0126 | Mesquite Bend Pecans | 2115.0 | 2123.7 | 25 |   |
| 11/13/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 272.4 | 280.6 | 19 |   |
| 11/14/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 280.6 | 288.1 | 21 |   |
| 11/17/2025 | HD250-0117 | Dona Ana Pecan Farms | 1490.5 | 1498.1 | 15 |   |
| 11/17/2025 | HD250-0121 | Stahl Road Orchards | 1118.2 | 1126.0 | 18 |   |
| 11/17/2025 | HD250-0126 | Mesquite Bend Pecans | 2123.7 | 2132.3 | 21 |   |
| 11/17/2025 | HD250-0133 | Arrey Valley Farms | 640.2 | 648.0 | 15 |   |
| 11/17/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 288.1 | 297.7 | 25 |   |
| 11/18/2025 | HD250-0117 | Dona Ana Pecan Farms | 1498.1 | 1505.7 | 17 |   |
| 11/18/2025 | HD250-0121 | Stahl Road Orchards | 1126.0 | 1133.2 | 17 |   |
| 11/18/2025 | HD250-0126 | Mesquite Bend Pecans | 2132.3 | 2141.6 | 26 |   |
| 11/18/2025 | HD250-0133 | Arrey Valley Farms | 648.0 | 655.2 | 15 |   |
| 11/18/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 297.7 | 306.0 | 24 |   |
| 11/19/2025 | HD250-0117 | Dona Ana Pecan Farms | 1505.7 | 1514.9 | 21 |   |
| 11/19/2025 | HD250-0121 | Stahl Road Orchards | 1133.2 | 1140.6 | 18 |   |
| 11/19/2025 | HD250-0126 | Mesquite Bend Pecans | 2141.6 | 2150.6 | 26 |   |
| 11/19/2025 | HD250-0133 | Arrey Valley Farms | 655.2 | 661.9 | 13 |   |
| 11/19/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 306.0 | 314.4 | 20 |   |
| 11/20/2025 | HD250-0117 | Dona Ana Pecan Farms | 1514.9 | 1523.5 | 18 |   |
| 11/20/2025 | HD250-0121 | Stahl Road Orchards | 1140.6 | 1148.8 | 17 |   |
| 11/20/2025 | HD250-0126 | Mesquite Bend Pecans | 2150.6 | 2160.2 | 23 |   |
| 11/20/2025 | HD250-0133 | Arrey Valley Farms | 661.9 | 669.5 | 15 |   |
| 11/20/2025 | HD250-0140 | Sulphur Draw Pecan Co. | 314.4 | 321.8 | 16 |   |

… (303 more rows in the original file)

## Picacho\_PW-26\_Series\_PW\_catalog.pdf

[Open the file](inputs/Picacho_PW-26_Series_PW_catalog.pdf) · PDF, 158 KB

```
--- page 1 of 5 ---
Picacho Cylinder & Hydraulics, Inc.   Las Cruces, NM   PW-26 03/2026
Page 1
PICACHO CYLINDER & HYDRAULICS, INC.
Series PW Welded Hydraulic Cylinders
2 in to 5 in bore. 3,000 psi. For agricultural, refuse, construction and material handling equipment.
Catalog PW-26
Effective March 2, 2026. Replaces PW-23.
Picacho Cylinder & Hydraulics, Inc.
West Mesa Industrial Park, Las Cruces, New Mexico
Contents: 1 Ordering and sizes. 2 Lengths and mounts. 3 Force. 4 Column strength and stop tubes. 5 Ports and
speed. 6 Seal packages. 7 Rod finishes. 8 Load-holding valve. 9 Review and drawing approval.

--- page 2 of 5 ---
Picacho Cylinder & Hydraulics, Inc.   Las Cruces, NM   PW-26 03/2026
Page 2
Series PW Welded Cylinders, Catalog PW-26
1 Ordering and sizes
Model code example: PW-350-200-2000-TT-10-S-HC-0
Field
Example
Choices
Series
PW
Welded body, threaded gland, double acting
Bore
350
200, 250, 300, 350, 400, 500 (hundredths of an inch)
Rod
200
Hundredths of an inch, see table below. 1.125 is written 113
Stroke
2000
Any stroke to the maximum below, in 0.25 in steps
Mount, base then rod
TT
T cross tube, C clevis. Any combination
Port size
10
SAE O-ring boss 8, 10 or 12. Cap and rod ports may differ, write as 12/10
Seal package
S
S, E, V. Section 6
Rod finish
HC
HC, BN, NC. Section 7
Load holding
0
0 none, L integral counterbalance valve. Section 8
Bore and rod combinations
Bore (in)
Standard rods (in)
Maximum
stroke (in)
Rated
pressure (psi)
Proof test
(psi)
Standard pin
(in)
Pin joint rating,
double shear
(lb)
2.00
1.125, 1.25
48
3,000
4,500
1.00
16,000
2.50
1.25, 1.50
60
3,000
4,500
1.00
16,000
3.00
1.50, 1.75, 2.00
72
3,000
4,500
1.25
25,000
3.50
1.75, 2.00, 2.50
72
3,000
4,500
1.50
36,000
4.00
2.00, 2.50
84
3,000
4,500
1.50
36,000
5.00
2.50, 3.00
96
3,000
4,500
2.00
64,000
Rated pressure is the highest pressure the cylinder may see in service, including relief valve setting. Other rods,
bores and pins are specials and are quoted by engineering.

--- page 3 of 5 ---
Picacho Cylinder & Hydraulics, Inc.   Las Cruces, NM   PW-26 03/2026
Page 3
Series PW Welded Cylinders, Catalog PW-26
2 Lengths and mounts
Retracted length R is measured pin center to pin center. The shortest R that can be built is:
R min = stroke + A + stop tube + options
Bore (in)
A, cross tube both ends (in)
Each clevis end, add (in)
Load holding option L, add (in)
2.00
8.50
0.75
not available
2.50
9.25
0.75
1.50
3.00
10.25
0.75
1.50
3.50
11.00
0.75
1.50
4.00
12.00
0.75
1.50
5.00
13.75
0.75
1.50
A longer R can be supplied at no extra charge. The extra length goes in the rod extension. Extended length is R
plus stroke.
A does not change with rod diameter, port size, seal package or rod finish.
3 Force
Push area is the bore area. Pull area is the bore area less the rod area. For selection use 90 percent of the
theoretical force at the pressure available at the cylinder port. The 10 percent covers seal friction and back
pressure.
Bore
Rod
Push area
(sq in)
Pull area (sq
in)
Push at 2,000
psi (lb)
Pull at 2,000
psi (lb)
Push at 3,000
psi (lb)
Pull at 3,000
psi (lb)
2.00
1.125
3.142
2.148
6,283
4,295
9,425
6,443
2.00
1.250
3.142
1.914
6,283
3,829
9,425
5,743
2.50
1.250
4.909
3.682
9,817
7,363
14,726
11,045
2.50
1.500
4.909
3.142
9,817
6,283
14,726
9,425
3.00
1.500
7.069
5.301
14,137
10,603
21,206
15,904
3.00
1.750
7.069
4.663
14,137
9,327
21,206
13,990
3.00
2.000
7.069
3.927
14,137
7,854
21,206
11,781
3.50
1.750
9.621
7.216
19,242
14,432
28,863
21,648
3.50
2.000
9.621
6.480
19,242
12,959
28,863
19,439
3.50
2.500
9.621
4.712
19,242
9,425
28,863
14,137
4.00
2.000
12.566
9.425
25,133
18,850
37,699
28,274
4.00
2.500
12.566
7.658
25,133
15,315
37,699
22,973
5.00
2.500
19.635
14.726
39,270
29,452
58,905
44,179
5.00
3.000
19.635
12.566
39,270
25,133
58,905
37,699
Table forces are theoretical. The 90 percent allowance is not included.

--- page 4 of 5 ---
Picacho Cylinder & Hydraulics, Inc.   Las Cruces, NM   PW-26 03/2026
Page 4
Series PW Welded Cylinders, Catalog PW-26
4 Column strength and stop tubes
Check every push application. Treat the cylinder as a uniform column of the rod diameter, pinned at both ends, with
length L equal to the pin to pin length at the position being checked. No credit is taken for the barrel.
r = d / 4     slenderness = L / r     Cc = sqrt(2 x pi^2 x E / Sy)
L/r above Cc:  Pcr = pi^2 x E x I / L^2
L/r below Cc:  Pcr = Ar x Sy x (1 - Sy x (L/r)^2 / (4 x pi^2 x E))
E is 29,000,000 psi. Sy is 100,000 psi (induction hardened 1045 rod). Cc is 75.7. The safety factor Pcr / P must
be 3.0 or more.
Load P to use
a) Where the load is carried through the stroke and the cylinder ends on its own internal stops, P is the applied load
at each position. Check enough positions to find the lowest factor.
b) Where the rod can be stopped from outside (ground, frame stop, jammed linkage), P is bore area times relief
valve setting, at the longest length where that can happen. Do not take the 90 percent allowance here.
Stop tubes
A stop tube keeps the piston away from the gland at full stroke. It is required on push cylinders when R plus stroke
is more than 60 in: 1 in of stop tube for each 10 in, or part of 10 in, above 60 in. Stroke is not reduced. The stop tube
is added to the retracted length (Section 2).

--- page 5 of 5 ---
Picacho Cylinder & Hydraulics, Inc.   Las Cruces, NM   PW-26 03/2026
Page 5
Series PW Welded Cylinders, Catalog PW-26
5 Ports and speed
SAE port
Thread
Maximum flow
(gpm)
Bores offered as standard
Bores offered as option
8
3/4-16
12
2.00, 2.50, 3.00
3.50
10
7/8-14
19
3.50, 4.00
2.50, 3.00, 5.00
12
1 1/16-12
27
5.00
3.50, 4.00
Limits are for 20 ft/s in the matching hose and apply to the flow leaving the cylinder as well as the flow entering.
When the rod retracts, flow out of the cap port is the rod-end supply multiplied by push area / pull area.
Maximum rod speed is 20 in/s in either direction for all seal packages. Speed (in/s) = 3.85 x gpm / area (sq in).
6 Seal packages
Code
Material
Fluids
Fluid
temperature
Notes
S
Polyester urethane rod and
piston seals, nitrile static
seals
Petroleum AW hydraulic oil,
tractor hydraulic fluid (UTTO)
-20 to 200 °F
Standard. Not for ester fluids
(HEES, HETG) or water glycol.
The urethane breaks down by
hydrolysis.
E
Hydrolysis resistant
polyether urethane, HNBR
static seals
HEES, HETG, HEPR,
petroleum AW, UTTO
-20 to 225 °F
Same gland and length as S.
V
FKM and filled PTFE
HEES, petroleum AW,
phosphate ester
5 to 350 °F
Not for cold starts below 5 °F.
7 Rod finishes
Code
Finish
Neutral salt spray, ASTM B117, to
rating 9
Rod diameters
HC
Hard chrome, 0.001 in
96 h
All
BN
Black nitride, oxidized and sealed
200 h
1.50 in and larger
NC
Duplex nickel and chrome
480 h
1.00 to 2.50 in
8 Load-holding valve, option L
A counterbalance cartridge in a block welded to the barrel at the cap port. It holds the load if a hose fails and stops a
lowering load from running ahead of the pump. Recommended for any raised load. Not available on 2.00 in bore.
Not offered as a separate remote block.
Pilot ratio is 4:1. The cartridge is set at the factory to 1.3 times the highest load-induced pressure. State that load on
the order.
9 Review and drawing approval
Picacho engineering reviews each new application before an approval drawing is issued. The review covers
pressure, force both ways, column strength, retracted length, port flow, rod speed, seals, rod finish and expected
service life. Service life is figured from Service Manual SM-210.
To start a review send: load through the stroke, pressures, flow, envelope, mounting, fluid, temperature,
environment, cycles and quantity.
The equipment builder is responsible for the loads given, for pin and bracket strength on the machine, and for
testing the cylinder on the machine.
```

## Picacho\_SM-210\_service\_manual.pdf

[Open the file](inputs/Picacho_SM-210_service_manual.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Picacho Cylinder & Hydraulics, Inc.   SM-210 Rev F   01/2026
Page 1
SM-210 Installation and Service Manual
Series PW welded hydraulic cylinders. Revision F, January 2026.
Picacho Cylinder & Hydraulics, Inc., Las Cruces, New Mexico
WARNING. Lower the load to the ground or block it, stop the engine, and work the levers to release pressure before
loosening any fitting. A cylinder with a load-holding valve stays under pressure with the levers in neutral.
1 Installation
Check that the pins line up without force at both ends of the stroke. Cycle the cylinder several times at low pressure
with no load to clear air. Do not weld on the barrel. Do not ground a welder through the cylinder. Keep paint off the
rod and wiper.
2 Service class
Class
Where it applies
Normal
Paved yards, indoor equipment, general farm transport
Severe
Harvest, tillage, orchard sweeping, grain and feed handling, quarry, demolition. Any machine that works in
its own dust
3 Scheduled service
Times are for one cylinder with both pins in reach. Hours are machine operating hours.
No.
Work
Normal
Severe
By
Time per
cylinder
1
Look over rod, wiper, hoses and welds. Wipe the
rod
Daily
Daily
Operator
1 min
2
Grease both pin joints
50 h
25 h
Operator
2 min
3
Check pin retainers, hose ends and gland for
tightness
250 h
125 h
Shop
6 min
4
Drift test, cylinders with load-holding valve only.
Section 5
Every second
year
Every year or
season
Shop
15 min
5
Replace rod wiper, cylinder left on machine
2,000 h
Every season
Shop
30 min
6
Reseal
Section 4
Section 4
Shop
Section 4

--- page 2 of 2 ---
Picacho Cylinder & Hydraulics, Inc.   SM-210 Rev F   01/2026
Page 2
SM-210 Installation and Service Manual
4 Reseal interval
Seal wear follows the distance the rod travels. One full cycle is two strokes. Base seal life is 175,000 ft of rod travel
with clean dry fluid (ISO 4406 18/16/13 or better) in normal service. Multiply by the factors that apply.
Condition
Factor
Service class normal
1.0
Service class severe
0.5
Working fluid temperature up to 160 °F
1.0
161 to 180 °F
0.9
181 to 200 °F
0.8
201 to 225 °F, package E or V only
0.6
Reseal at the travel figured above or at 5 years in service, whichever comes first. On seasonal machines reseal in
the off season before the travel limit is reached. The same life applies to packages S, E and V used within their fluid
and temperature limits.
Reseal time, including removal and refitting
Bore (in)
2.00
2.50
3.00
3.50
4.00
5.00
Shop hours per cylinder
1.50
1.75
2.00
2.50
3.00
4.00
Seal kit, add package letter
PWK-200
PWK-250
PWK-300
PWK-350
PWK-400
PWK-500
Replace the gland wear ring and piston wear ring with every kit. Hone or replace the barrel if scoring can be felt with
a fingernail. Replace a rod with pitting or with more than 0.002 in per ft of bend.
5 Drift test
Raise a known load to mid stroke, stop the engine and return the lever to neutral. Mark the rod at the gland.
Allowable movement is 0.10 in in 10 minutes after the oil has cooled to within 10 °F of the air. If it moves more,
swap the counterbalance cartridge and test again. If it still moves, the piston seal is leaking.
6 Torque
Item
Size
Torque (lb-ft)
Threaded gland
2.00 / 2.50 bore
150 / 200
Threaded gland
3.00 / 3.50 bore
275 / 350
Threaded gland
4.00 / 5.00 bore
425 / 600
Counterbalance cartridge
all
45
SAE O-ring boss fitting
8 / 10 / 12
50 / 70 / 95
7 Troubleshooting
Symptom
Likely cause
Do this
Oil film on rod, no drip
Normal
None
Drip at gland
Rod seal worn, rod nicked
Dress nick, reseal
Load settles in neutral
Cartridge dirty or piston seal worn
Section 5
Jerky lowering
Air in oil, cartridge set too high
Bleed, call factory
Black, gummy seal at teardown
Wrong seal for fluid
Confirm fluid, fit correct package
Bent rod
Column overload
Report load and length to factory before
replacing
```
