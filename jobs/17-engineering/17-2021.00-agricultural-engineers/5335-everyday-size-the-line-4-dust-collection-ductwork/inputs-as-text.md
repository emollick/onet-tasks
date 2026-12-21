# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ES-14\_dust\_control\_duct\_rev3.pdf

[Open the file](inputs/ES-14_dust_control_duct_rev3.pdf) · PDF, 65 KB

```
--- page 1 of 3 ---
GENTILLY BEAN & RICE COMPANY
Engineering Standard ES-14, Rev 3
Uncontrolled when printed
Page 1
ES-14 Dust control duct systems
Rev 3, 14 March 2025. Prepared: K. Freeman. Approved: H. Harvey, Engineering Manager.
1. Scope
This standard applies to new and altered dust collection duct at the New Orleans plant. It follows the velocity
pressure method of the ACGIH Industrial Ventilation manual. Bean and rice dust is combustible, so systems
shall also meet NFPA 660. Electrical classification, deflagration venting and isolation are supplied and certified
by the collector vendor.
2. Hood airflow
Table 1. Minimum airflow at the hood
Hood type
Minimum airflow
Dump hood
200 cfm per ft² of open face
Bucket elevator boot
100 cfm per ft² of casing cross-section. Where the lift is over 30 ft, provide
a second pickup at the head for the same flow.
Enclosed screen
50 cfm per ft² of screen plan area, and not less than 200 cfm per ft² of
hood open area
Belt transfer, belt speed under 200 fpm
350 cfm per ft of belt width, and not less than 150 cfm per ft² of hood open
area
Belt transfer, belt speed 200 fpm and over
500 cfm per ft of belt width, and not less than 200 cfm per ft² of hood open
area
Bin vent
200 cfm per ft² of open area
Bag fill head
400 cfm per head
Maker's airflow
As stated by the machine maker
These are minimums. The design flow at a hood may be set higher where that is needed to hold transport
velocity in a practical duct size or to balance the system.
3. Duct velocity
Table 2. Minimum transport velocity, dirty-air side
Material class
Minimum velocity
Field-run: beans or rough rice with soil, hulls and splits
4,000 fpm
Cleaned: cleaned beans, milled rice, packaging dust
3,500 fpm
A duct carrying both classes uses the higher value. Velocity shall not exceed 6,000 fpm in a branch or 5,000
fpm in a submain or main. Clean-air duct between collector and fan, and the discharge stack, shall not exceed
3,000 fpm.
4. Duct construction
Round galvanized steel, welded or flanged, bonded and grounded. The shop rolls diameters of 3 to 10 in. in
half-inch steps, and 11 to 24 in. in one-inch steps. Transitions are made at the junction.

--- page 2 of 3 ---
GENTILLY BEAN & RICE COMPANY
Engineering Standard ES-14, Rev 3
Uncontrolled when printed
Page 2
Table 3. Minimum gauge
Diameter
Dirty-air side
Clean-air side
3 to 8 in.
20 ga
22 ga
8½ to 14 in.
18 ga
20 ga
15 to 24 in.
16 ga
18 ga
Elbows are five-piece with a centerline radius of 2.0 diameters. Branches enter at 30°.
5. Pressure loss
Standard air (0.075 lb/ft³) is used for all plant systems between 40 and 100 °F. With V in fpm, Q in cfm and
pressures in in. wg:
VP = (V / 4005)²
Straight duct friction, in velocity pressures per foot: Hf = 0.0307 V0.533 / Q0.612
Loss of a segment = VP × (Hf × length + sum of the coefficients in Table 4)
Table 4. Loss coefficients, in velocity pressures of the segment
Item
Coefficient
Acceleration at the hood
1.00, once for each hood branch
Hood entry, tapered take-off, 45°
0.25
Hood entry, flanged duct end
0.49
Hood entry, plain duct end
0.93
Elbow, 90°
0.19
Elbow, 60°
0.67 × the 90° value
Elbow, 45°
0.50 × the 90° value
Branch entry, 30°
0.18, charged to the entering branch only
Double branch (Y) fitting, 30° each side
0.18, charged to each of the two entering ducts
No-loss stack head
0
The duct that runs straight through a branch fitting has no fitting loss. After each junction, find the flow-weighted
velocity pressure of the two entering ducts:
VPr = (Q1 VP1 + Q2 VP2) / (Q1 + Q2)
If the velocity pressure in the duct leaving the junction is higher than VPr, add the difference to the loss of the
leaving duct. If it is lower, take no credit.
6. Balancing
Systems are balanced by design. Blast gates and dampers are not allowed on the dirty-air side. At each
junction compare the static pressure needed by the two entering ducts, higher divided by lower:
Ratio
Action
1.05 or less
Accept. Carry the higher static pressure forward.
Over 1.05, up to 1.20
Raise the flow on the lower side: Qnew = Q × √(SPhigher / SPlower). Where the lower side is a
submain, raise every hood on it in the same proportion.
Over 1.20
Change duct sizes or hood flows, then check the junction again.
Size downstream duct for the corrected flows. The finished schedule shows the final flows, with velocities and
losses worked at those flows.

--- page 3 of 3 ---
GENTILLY BEAN & RICE COMPANY
Engineering Standard ES-14, Rev 3
Uncontrolled when printed
Page 3
7. Collector, fan and motor
Collector. Pulse-jet bag filter, outdoors. Air-to-cloth ratio not over 6.5 cfm per ft² at final design flow. Use the
vendor's flange-to-flange loss at the dirty condition. This is the operating margin of the system, so no further
allowance is added.
Fan. On the clean-air side of the collector. Static pressures are taken as positive magnitudes:
Fan SP = SP at fan inlet (suction) + SP at fan outlet − VP at fan inlet
Select a fan that meets the duty within its maximum speed. Where more than one will do so, take the lowest
brake horsepower. Interpolate the rating table for speed and brake horsepower.
Motor. Nameplate not less than 1.15 × the brake horsepower at duty, next standard size up.
8. Records
Calculations are kept as an Excel workbook with live formulas, filed under the project number. A segment is
named by its two end points on the routing drawing.
```

## L4-HS-01\_hood\_schedule.xlsx

[Open the file](inputs/L4-HS-01_hood_schedule.xlsx) · Excel workbook, 8 KB

**Sheet: Hood schedule**

| GENTILLY BEAN &amp; RICE COMPANY - ENGINEERING DEPARTMENT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L4-HS-01  Line 4 dust hood schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev 2   1 December 2026   Prepared: L. Hill   Project L4-2026-07   Read with drawing L4-M-401 Rev B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hood no. | Equipment tag | Equipment | Hood type (ES-14 Table 1) | Hood open area, ft² | Elevator casing, ft x ft | Lift, ft | Belt width, in | Belt speed, fpm | Screen deck, ft x ft | Maker's airflow, cfm | Take-off (ES-14 Table 4) | Connection EL, ft above floor | Connection side | Material class (ES-14 Table 2) | Remarks |
| 1 | BU-401 | Bulk bag unloader | Dump hood | 4.5 |   |   |   |   |   |   | Tapered, 45° | 7.5 | Top | Field-run | Hood face 3'-0" x 1'-6". One-ton bags from the co-op, up to 2% soil and hulls. |
| 2 | BE-402 | Bucket elevator, field-run beans | Bucket elevator boot |   | 3.5 x 1.0 | 22 |   |   |   |   | Tapered, 45° | 3 | Side | Field-run | Boot pickup only. |
| 3 | SC-403 | Two-deck screen cleaner | Enclosed screen | 5 |   |   |   |   | 4 x 8 |   | Tapered, 45° | 11 | Top | Field-run | Decks are stacked; 4 x 8 is the plan area. Cover has inspection doors, open area measured at the feed and tailings ends. |
| 4 | DS-404 | Destoner | Maker's airflow |   |   |   |   |   |   | 1200 | Tapered, 45° | 9 | Top | Field-run | From installation manual p. 14. Canopy supplied with machine. |
| 5 | BC-405 | Belt conveyor, loading point | Belt transfer | 1.2 |   |   | 18 | 180 |   |   | Tapered, 45° | 5 | Top | Cleaned |   |
| 6 | BE-406 | Bucket elevator, cleaned beans | Bucket elevator boot |   | 3.0 x 1.0 | 24 |   |   |   |   | Tapered, 45° | 3 | Side | Cleaned | Moved to east side of boot, 24 Nov. |
| 7 | BN-407 | Surge bin, 120 cu ft | Bin vent | 2 |   |   |   |   |   |   | Flanged duct end | 15 | Top | Cleaned | Open area is the fill spout annulus plus the level probe port. |
| 8 | BC-409 | Belt conveyor, loading point | Belt transfer | 2.5 |   |   | 24 | 240 |   |   | Tapered, 45° | 8 | Top | Cleaned |   |
| 9 | PK-410 | VFFS bagger, 1 lb and 2 lb | Bag fill head |   |   |   |   |   |   |   | Tapered, 45° | 10 | Top | Cleaned |   |
| 10 | PK-411 | VFFS bagger, 4 lb and 10 lb | Bag fill head |   |   |   |   |   |   |   | Tapered, 45° | 10 | Top | Cleaned |   |
| 1. All hoods run at the same time. There is no operating mode with part of the line shut off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Hoods 2 and 6 connect horizontally. All others connect vertically. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Not connected**

| Line 4 equipment not connected to DC-4 |   |   |
|---|---|---|
| Equipment tag | Equipment | Reason |
| CS-408 | Color sorter | Has its own aspiration and cartridge filter, supplied with the machine. |
| MD-412 | Metal detector | Closed bags only. |
| CW-413 | Checkweigher | Closed bags only. |
| BC-414 | Take-away conveyor | Closed bags only. |
| CP-415 | Case packer | Closed bags only. |
| MCC-4 | Motor control center | Pressurized room air; no pickup. |

## L4-M-401\_revB\_dust\_duct\_routing.dxf

[Open the file](inputs/L4-M-401_revB_dust_duct_routing.dxf) · CAD drawing (DXF), 151 KB

```
Drawing with 343 objects on the layers 0, Defpoints, BORDER, GRID, WALL, EQUIP, DUCT, NODE, HOOD, DIM, TEXT, HIDDEN
Text in the drawing:
1
2
3
4
5
A
B
C
BU-401
BULK BAG
UNLOADER
BE-402
SC-403
SCREEN
CLEANER
DS-404
DESTONER
BC-405
BE-406
BN-407
SURGE BIN
CS-408
COLOR SORTER
BC-409
PK-410
VFFS
BAGGER
PK-411
VFFS
BAGGER
BC-414 TAKE-AWAY CONVEYOR
MCC-4
1
3
4
5
7
8
9
10
2
6
A
B
C
D
E
F
G
H
J
WEST SUBMAIN  C.L. EL 18'-0"
EAST SUBMAIN  C.L. EL 18'-0"
CONC. PAD (EXISTING)
DC-4
BAG FILTER
K
L
FN-4
M
N/P (STACK)
IV-4
SEE SECTION A-A FOR ELEVATIONS
A
LINE 4 BUILDING PLAN  -  EL 0'-0"
1/4" = 1'-0" (22 x 34 SHEET)
N
NOTES
1.  ALL DIMENSIONS ARE TO DUCT CENTERLINES, AND TO THE INTERSECTION OF CENTERLINES AT
     ELBOWS AND BRANCH ENTRIES. ELEVATIONS ARE ABOVE FINISHED FLOOR.
2.  BOTH SUBMAINS RUN LEVEL AT C.L. EL 18'-0". DUCT SIZES ARE NOT SHOWN.
3.  EVERY HOOD RISES VERTICALLY TO EL 18'-0" FROM ITS CONNECTION ELEVATION IN
     HOOD SCHEDULE L4-HS-01. HOODS 2 AND 6 CONNECT AT THE SIDE AND RUN 3'-0" LEVEL
     BEFORE THE RISER; THE OTHERS CONNECT AT THE TOP.
4.  EVERY BRANCH ENTERS ITS SUBMAIN AS DETAIL 1. HOODS 1 AND 10 ARE THE END RUNS AND
     TURN INTO THE SUBMAIN WITH A 90%%d ELBOW.
5.  BOTH SUBMAINS ENTER THE DOUBLE BRANCH FITTING AT J AS DETAIL 1.
6.  SEGMENTS ARE CALLED BY THEIR END POINTS: 1-A, 2-A, A-B ... J-K, L-M, N-P.
7.  ROUTING AGREED WITH PRODUCTION AND MAINTENANCE 24 NOV 2026.
EQUIPMENT
BU-401  BULK BAG UNLOADER
BE-402  BUCKET ELEVATOR, FIELD-RUN BEANS
SC-403  TWO-DECK SCREEN CLEANER
DS-404  DESTONER
BC-405  BELT CONVEYOR, 18 IN
BE-406  BUCKET ELEVATOR, CLEANED BEANS
BN-407  SURGE BIN
CS-408  COLOR SORTER (NOT ON THIS SYSTEM)
BC-409  BELT CONVEYOR, 24 IN
PK-410 / PK-411  VFFS BAGGERS
DC-4  BAG FILTER     FN-4  FAN     IV-4  ISOLATION VALVE
J
K
L
M
N
P
C.L. EL 18'-0"
DC-4

ROOF EL 28'-0"
FN-4
C.L. EL 12'-0"
OUTLET C.L. EL 20'-0"
EL 5'-0"
NO-LOSS STACK HEAD
EL 38'-0"
EL 8'-0"
IV-4
SECTION A-A (LOOKING WEST)
NOT TO PLAN SCALE - USE DIMENSIONS
AIR FLOW
30%%d BRANCH ENTRY
60%%d ELBOW
BRANCH FROM HOOD
SUBMAIN
DETAIL 1 - TYPICAL BRANCH ENTRY
PLAN VIEW, NO SCALE
GENTILLY BEAN & RICE COMPANY
ENGINEERING DEPARTMENT  -  NEW ORLEANS, LOUISIANA
LINE 4 BEAN CLEANING AND PACKAGING
DUST COLLECTION DUCT ROUTING - PLAN AND SECTION
REV   DATE              DESCRIPTION
A       10 NOV 2026   ISSUED FOR REVIEW
B       24 NOV 2026   HOOD 6 MOVED TO EAST SIDE OF BE-406; ROUTING AGREED
DRAWN: L. HILL
PROJECT: L4-2026-07
SCALE: AS NOTED
DRAWING NO.
L4-M-401
REV B    SHEET 1 OF 1
```

## L4-M-401\_revB\_dust\_duct\_routing.pdf

[Open the file](inputs/L4-M-401_revB_dust_duct_routing.pdf) · PDF, 479 KB

1 drawn or scanned page (479 KB).

## TP-26-1187\_collector\_fan\_quotation.pdf

[Open the file](inputs/TP-26-1187_collector_fan_quotation.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
TRI-PARISH AIR SYSTEMS, LLC
Quotation TP-26-1187
Tri-Parish Air Systems, LLC, Elmwood, LA
Page 1
Tri-Parish Air Systems, LLC
Industrial dust collection, Elmwood, Louisiana
Quotation TP-26-1187
Date: 2 December 2026
Prices held to: 31 December 2026
To: Ms. Heather Harvey, Engineering Manager, Gentilly Bean & Rice Company, New Orleans
From: George Gibson, Applications
Re: Line 4 dust collector, isolation valve and fan
Dear Ms. Harvey,
Thank you for your inquiry. As your final airflow is not yet set, we have priced the three collectors that fit the
existing 10 ft 6 in. wide pad and three fans that cover the likely duty. Please advise one collector, one valve
size and one fan with motor when you place the order.
1. Pulse-jet bag filters, outdoor, vented, with rotary airlock
Model
Bags
Cloth area, ft²
Dirty loss, flange to flange
Price
BF-64
64, 5⅞ in. × 8 ft
788
5.0 in. wg
$31,400
BF-81
81, 5⅞ in. × 8 ft
997
5.0 in. wg
$35,850
BF-100
100, 5⅞ in. × 8 ft
1,230
5.0 in. wg
$40,900
Bags are 16 oz polyester felt, antistatic finish. Housings are rated ±20 in. wg. Explosion vents are sized for your
dust test report (Kst 92 bar·m/s, Pmax 7.6 bar). The inlet and outlet collars are made to suit your duct.
2. Isolation flap valve IV-4
Size, in.
Velocity range
Loss at any velocity in range
Price
16
3,500 to 5,000 fpm
1.2 in. wg
$5,150
17
3,500 to 5,000 fpm
1.2 in. wg
$5,480
18
3,500 to 5,000 fpm
1.2 in. wg
$5,820
19
3,500 to 5,000 fpm
1.2 in. wg
$6,240
20
3,500 to 5,000 fpm
1.2 in. wg
$6,690
3. Fans, backward-inclined, Arrangement 9, belt drive, spark resistance Type B
Model
Wheel, in.
Maximum speed
Price, less motor
HBI-222
22.25
2,900 rpm
$7,900
HBI-245
24.5
2,800 rpm
$8,650
HBI-300
30.0
2,250 rpm
$11,300
TEFC premium motor, 460 V, 3 ph
15 hp
20 hp
25 hp
30 hp
40 hp
Price with drive and guard
$2,050
$2,420
$2,880
$3,310
$4,150
Rating tables follow on the next page. Delivery is 10 to 12 weeks from order. Prices are delivered, sales tax not
included. Terms net 30.
Respectfully,
George Gibson
Tri-Parish Air Systems, LLC
g.gibson@triparishair.com

--- page 2 of 2 ---
TRI-PARISH AIR SYSTEMS, LLC
Quotation TP-26-1187
Tri-Parish Air Systems, LLC, Elmwood, LA
Page 2
Fan rating tables
Standard air, 0.075 lb/ft³. SP is fan static pressure in in. wg. Brake horsepower includes belt drive losses. A
dash means the point is over maximum speed or outside the stable range.
HBI-222, 22.25 in. wheel, maximum 2,900 rpm
cfm
9 in. SP
10 in. SP
11 in. SP
12 in. SP
13 in. SP
14 in. SP
15 in. SP
16 in. SP
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
6,000
2,476 / 11.0
2,576 / 12.1
2,673 / 13.3
2,766 / 14.5
2,857 / 15.8
–
–
–
6,500
2,532 / 12.0
2,629 / 13.2
2,724 / 14.5
2,815 / 15.8
–
–
–
–
7,000
2,591 / 13.1
2,686 / 14.4
2,778 / 15.7
2,867 / 17.1
–
–
–
–
7,500
2,654 / 14.4
2,747 / 15.7
2,836 / 17.1
–
–
–
–
–
8,000
2,720 / 15.7
2,810 / 17.1
2,897 / 18.5
–
–
–
–
–
8,500
2,789 / 17.0
2,876 / 18.5
–
–
–
–
–
–
9,000
2,861 / 18.5
–
–
–
–
–
–
–
9,500
–
–
–
–
–
–
–
–
10,000
–
–
–
–
–
–
–
–
HBI-245, 24.5 in. wheel, maximum 2,800 rpm
cfm
9 in. SP
10 in. SP
11 in. SP
12 in. SP
13 in. SP
14 in. SP
15 in. SP
16 in. SP
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
6,000
2,155 / 10.9
2,251 / 12.2
2,343 / 13.5
2,432 / 14.8
2,518 / 16.1
2,601 / 17.5
2,682 / 18.8
2,760 / 20.2
6,500
2,190 / 11.8
2,284 / 13.1
2,374 / 14.5
2,461 / 15.8
2,546 / 17.2
2,628 / 18.7
2,707 / 20.1
2,785 / 21.6
7,000
2,227 / 12.7
2,319 / 14.1
2,408 / 15.5
2,494 / 17.0
2,577 / 18.4
2,657 / 19.9
2,736 / 21.4
–
7,500
2,267 / 13.8
2,357 / 15.2
2,444 / 16.7
2,528 / 18.2
2,610 / 19.7
2,689 / 21.2
2,767 / 22.8
–
8,000
2,310 / 14.8
2,398 / 16.3
2,483 / 17.9
2,566 / 19.4
2,646 / 21.0
2,724 / 22.6
2,800 / 24.2
–
8,500
2,355 / 16.0
2,441 / 17.5
2,524 / 19.1
2,605 / 20.7
2,684 / 22.4
2,760 / 24.0
–
–
9,000
2,401 / 17.2
2,486 / 18.8
2,567 / 20.5
2,647 / 22.1
2,724 / 23.8
2,799 / 25.6
–
–
9,500
2,450 / 18.4
2,533 / 20.1
2,613 / 21.9
2,690 / 23.6
2,766 / 25.4
–
–
–
10,000
2,501 / 19.8
2,581 / 21.6
2,660 / 23.4
2,736 / 25.2
–
–
–
–
HBI-300, 30.0 in. wheel, maximum 2,250 rpm
cfm
9 in. SP
10 in. SP
11 in. SP
12 in. SP
13 in. SP
14 in. SP
15 in. SP
16 in. SP
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
rpm / bhp
6,000
1,673 / 11.7
1,757 / 13.2
1,837 / 14.8
1,914 / 16.4
1,988 / 18.0
2,059 / 19.6
2,128 / 21.3
2,196 / 22.9
6,500
1,684 / 12.4
1,767 / 14.0
1,847 / 15.6
1,923 / 17.3
1,996 / 19.0
2,067 / 20.7
2,136 / 22.4
2,203 / 24.2
7,000
1,697 / 13.2
1,779 / 14.8
1,858 / 16.5
1,933 / 18.2
2,006 / 20.0
2,077 / 21.7
2,145 / 23.5
2,211 / 25.4
7,500
1,711 / 13.9
1,792 / 15.6
1,870 / 17.4
1,945 / 19.2
2,017 / 21.0
2,087 / 22.8
2,155 / 24.7
2,220 / 26.6
8,000
1,726 / 14.7
1,807 / 16.5
1,883 / 18.3
1,958 / 20.1
2,029 / 22.0
2,098 / 23.9
2,165 / 25.9
2,231 / 27.8
8,500
1,743 / 15.5
1,822 / 17.3
1,898 / 19.2
1,971 / 21.1
2,042 / 23.1
2,111 / 25.0
2,177 / 27.0
2,242 / 29.1
9,000
1,760 / 16.4
1,838 / 18.3
1,914 / 20.2
1,986 / 22.1
2,056 / 24.2
2,124 / 26.2
2,190 / 28.3
–
9,500
1,779 / 17.2
1,856 / 19.2
1,930 / 21.2
2,002 / 23.2
2,071 / 25.3
2,139 / 27.4
2,204 / 29.5
–
10,000
1,799 / 18.2
1,875 / 20.2
1,948 / 22.2
2,019 / 24.3
2,087 / 26.4
2,154 / 28.6
2,219 / 30.8
–
```
