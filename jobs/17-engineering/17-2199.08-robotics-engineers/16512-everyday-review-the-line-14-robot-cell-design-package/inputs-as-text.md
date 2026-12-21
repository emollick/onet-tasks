# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EF-118\_DRR-25-114-03.xlsx

[Open the file](inputs/EF-118_DRR-25-114-03.xlsx) · Excel workbook, 11 KB

**Sheet: Cover**

| Verdugo Personal Care Manufacturing, Inc. |   |   |   |
|---|---|---|---|
| EF-118 Vendor Design Review Record |   |   |   |
| Review record no. | DRR-25-114-03 |   |   |
| Project | CP-25-114, Line 14 Robotic Jar Case Packer |   |   |
| Vendor / PO | Tri-Basin Automation  /  4500071836 |   |   |
| Vendor contact | Jerry Henderson (PM), Cheyenne Webb (mechanical) |   |   |
| Specification | URS-L14-022 Rev 3 |   |   |
|   | Round 1 (Rev A) | Round 2 (Rev B) | Round 3 |
| Calculations | TBA-2417-CALC-001 Rev A | TBA-2417-CALC-001 Rev B |   |
| Layout | TBA-2417-GA-01 Rev A | TBA-2417-GA-01 Rev B |   |
| EOAT drawing | TBA-2417-E01 Rev A | TBA-2417-E01 Rev B |   |
| Date received | 11/21/2025 | 01/09/2026 |   |
| Reviewer | Albert Mendoza | Igor Hill |   |
| Date returned | 12/05/2025 |   |   |
| Return code (A/B/C/D) | C |   |   |
| Open Cat 1 / Cat 2 / Cat 3 | 7 / 3 / 1 |   |   |
| Basis for return code | Wrist load, vacuum and separation distance cannot be verified from the Rev A package. Address all comments and resubmit. |   |   |
| Released for fabrication / purchase | None |   |   |
| Reviewer sign-off | A. Mendoza 12/05/25 |   |   |
| Manager approval | M. Nakamura 12/05/25 |   |   |

**Sheet: Comments**

| DRR-25-114-03  Comment log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Round | Document | Section / location | Cat | Verdugo comment | By | Date | Vendor response | Resp. by | Date | Verdugo verification | Verified by | Status |
| A-01 | 1 | CALC-001 | 2 | 1 | Only total mass is compared with the robot rating. Provide J4/J5 and J6 static moment and inertia checks per URS 4.2, worst-case SKU. | A. Mendoza | 12/05/25 | Section 2 rewritten. Moments and inertias added for both cup plates. All within 90%. | C. Webb | 01/09/26 |   |   | Open |
| A-02 | 1 | CALC-001 | 3 | 1 | Vacuum check covers vertical lift only. Add horizontal transfer with friction 0.40 per URS 4.3. | A. Mendoza | 12/05/25 | Added, see Section 3. Horizontal case governs. SF 3.3 minimum. | C. Webb | 01/09/26 |   |   | Open |
| A-03 | 1 | E01 | Assembly | 1 | Cup plate is fastened with 8 SHCS. Does not meet tool-less 5 min format change, URS 4.6. | A. Mendoza | 12/05/25 | Manual lever-lock quick changer added to E01, items 2 and 3. Estimated changeover 3 min. | C. Webb | 01/09/26 |   |   | Open |
| A-04 | 1 | CALC-001 | 6 | 1 | Robot stop time is taken from the Cat 0 table. The curtain initiates a Cat 1 stop. Use the Cat 1 table. | A. Mendoza | 12/05/25 | Agreed. Cat 1 values used in Rev B. | C. Webb | 01/09/26 |   |   | Open |
| A-05 | 1 | CALC-001 | 6 | 1 | Distance omits the resolution term. C = 8(30 - 14) = 128 mm for the 30 mm curtain. | A. Mendoza | 12/05/25 | Added. | C. Webb | 01/09/26 |   |   | Open |
| A-06 | 1 | GA-01 | Detail A | 1 | Gap under fence panels shown as 230 mm. URS 5.5 limit is 180 mm. | A. Mendoza | 12/05/25 | Revised to 150 mm, see GA-01 Rev B Detail A. | C. Webb | 01/09/26 |   |   | Open |
| A-07 | 1 | CALC-001 | - | 2 | No reach check. Add for pick, case and reject stations against the envelope, URS 4.5. | A. Mendoza | 12/05/25 | New Section 5 added. | C. Webb | 01/09/26 |   |   | Open |
| A-08 | 1 | CALC-001 | 7 | 2 | Air demand is given in NL/min with no leakage. Show SCFM with 20% leakage against URS 6.1. | A. Mendoza | 12/05/25 | Corrected. 12.4 SCFM. | C. Webb | 01/09/26 |   |   | Open |
| A-09 | 1 | E01 | Item 8 | 2 | Confirm how loss of one carton is isolated from the other cups, URS 4.4. | A. Mendoza | 12/05/25 | Cups are supplied with integral check valves. BOM description updated. | C. Webb | 01/09/26 |   |   | Open |
| A-10 | 1 | CALC-001 | 4 | 1 | Cycle time is a single total. List each element and compare with 90% of pick takt per URS 3.2. | A. Mendoza | 12/05/25 | Element table added in Section 4. 3.95 s against 4.05 s. | C. Webb | 01/09/26 |   |   | Open |
| A-11 | 1 | GA-01 | Plan | 3 | Show E-stop locations. | A. Mendoza | 12/05/25 | E-stops shown at HMI and at gate. | C. Webb | 01/09/26 |   |   | Open |
| B-01 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-02 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-03 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-04 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-05 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-06 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-07 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-08 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-09 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-10 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-11 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| B-12 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Codes**

| Return code | Meaning |
|---|---|
| A | Approved. Vendor may proceed with fabrication and purchase. |
| B | Approved as noted. Vendor may proceed on condition that noted comments are incorporated. Not permitted while any Cat 1 comment is open. |
| C | Revise and resubmit. Do not fabricate or purchase the reviewed items, except items listed on the Cover as released. |
| D | Rejected. Design concept does not meet the specification. |
| Category | Meaning |
| 1 | Safety issue or URS non-compliance. Must be resolved before release. |
| 2 | Error or missing information that does not by itself prevent release. Correct at next revision. |
| 3 | Editorial or suggestion. |
| Status | Meaning |
| Open | Not resolved. State what the vendor must do. |
| Closed | Response verified in the submitted documents. |
| Superseded | Replaced by a later comment. Give its number. |
| Form rules |   |
| 1 | Every open comment from the previous round gets an entry in Verdugo verification. |
| 2 | State the requirement, the value found, and the correction needed. The vendor gets this workbook as the only return. |
| 3 | Reviewer check calculations are kept in the project file as a separate workbook. |

## KM25-DS-04\_Robot\_Data\_Sheet.pdf

[Open the file](inputs/KM25-DS-04_Robot_Data_Sheet.pdf) · PDF, 34 KB

```
--- page 1 of 2 ---
KM25-DS-04    Kitamori Robotics    Specifications subject to change
Page 1
KITAMORI ROBOTICS
KM-25/18 six-axis robot with KC-4 controller
Data sheet KM25-DS-04, June 2024. All values are for floor mounting.
Table 1. Specifications
Item
Value
Payload at flange
25 kg
Maximum reach, J1 axis to wrist centre
1831 mm
Repeatability (ISO 9283)
±0.03 mm
Axis speed J1 / J2 / J3
205 / 190 / 210 °/s
Axis speed J4 / J5 / J6
400 / 360 / 610 °/s
Flange
ISO 9409-1-100-6-M8
Distance d, J5 axis to flange face
100 mm
Robot mass
245 kg
Protection
IP54 body, IP67 wrist
Table 2. Allowable wrist load
Axis
Static moment
Load inertia
J4
52 Nm
2.40 kg·m²
J5
52 Nm
2.40 kg·m²
J6
32 Nm
1.20 kg·m²
Calculate the J4 and J5 moment with the combined CoG of tool and workpiece at its full distance from the wrist centre:
M = g · m · √((Z + d)² + X² + Y²), where X, Y and Z are measured from the flange centre. This applies to every wrist
posture, including tool-down. For J6 use M = g · m · √(X² + Y²). Load inertia includes the inertia of each body about its
own CoG plus m·L² to the axis. All limits apply together with the 25 kg payload.
Table 3. Working envelope at the wrist centre
Height above base, mm
0
200
400
600
800
1000
1200
1400
Max. horizontal radius, mm
1753
1803
1828
1828
1805
1756
1681
1573

--- page 2 of 2 ---
KM25-DS-04    Kitamori Robotics    Specifications subject to change
Page 2
Table 4. Stopping time and angle, 100% speed, maximum extension
Time is measured from the stop signal at the controller safety input until the axis is at rest. It includes controller
reaction. Load percentage is the actual flange load (tool plus workpiece) divided by 25 kg.
Category 0 stop
33% load
66% load
100% load
Axis
s
deg
s
deg
s
deg
J1
0.24
28
0.29
35
0.34
42
J2
0.20
21
0.24
26
0.29
32
J3
0.15
17
0.18
21
0.22
26
Category 1 stop
33% load
66% load
100% load
Axis
s
deg
s
deg
s
deg
J1
0.31
38
0.39
49
0.46
59
J2
0.27
29
0.33
37
0.40
45
J3
0.20
23
0.24
29
0.29
36
For a load between two columns use the values of the next higher load column. Do not interpolate.
Values are typical for a warmed-up robot with brakes in good condition. Verify stopping performance of the installed
system by measurement.
Table 5. Payload setting
Enter the actual mass, CoG and inertia of tool and workpiece in the controller payload menu. The KC-4 adapts
acceleration to the payload set. An entry lower than the actual load can cause overshoot, vibration, collision-detection
faults and shortened reducer life.
Payload set
Typical acceleration, % of maximum
up to 12 kg
100
16 kg
96
20 kg
91
25 kg
85
```

## L14\_SKU\_List\_Issue9.xlsx

[Open the file](inputs/L14_SKU_List_Issue9.xlsx) · Excel workbook, 7 KB

**Sheet: Line 14 SKUs**

| Line 14 SKU list - cartoned jars |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Packaging Engineering. Issue 9, 01/05/2026. Weights are filled jar + cap + leaflet + carton, average of 30 off line, max/avg spread under 1%. |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Description | Carton L (mm) | Carton W (mm) | Carton H (mm) | Gross wt per carton (kg) | Cartons per pick | Cartons per case | Line design rate (cartons/min) | Cup plate | Status | Note |
| VC-5010 | Hydra Cream 50 mL, glass jar | 74 | 74 | 64 | 0.218 | 12 | 24 | 160 | CP-12 | Active |   |
| VC-5012 | Hydra Cream Fragrance Free 50 mL, glass jar | 74 | 74 | 64 | 0.218 | 12 | 24 | 160 | CP-12 | Active |   |
| VC-5022 | Overnight Balm 50 mL, dbl-wall jar | 74 | 74 | 70 | 0.24 | 12 | 24 | 150 | CP-12 | Active | Wt updated 12/08/25, new jar supplier |
| VC-5031 | Vit C Day Cream 50 mL, glass jar | 74 | 74 | 64 | 0.221 | 12 | 24 | 160 | CP-12 | Active |   |
| VC-5040 | Retinol Night Cream 50 mL, glass jar | 74 | 74 | 64 | 0.224 | 12 | 24 | 160 | CP-12 | Disc. 11/25 | Last run 11/14/25. Do not schedule. |
| VC-7505 | Firming Cream 75 mL, glass jar | 75 | 75 | 78 | 0.322 | 12 | 24 | 120 | CP-12 | Active |   |
| VC-7511 | Neck + Decollete Cream 75 mL, glass jar | 75 | 75 | 78 | 0.308 | 12 | 24 | 120 | CP-12 | Active |   |
| VC-1030 | Body Creme 100 mL, glass jar | 106 | 106 | 80 | 0.418 | 8 | 16 | 120 | CP-8 | Active |   |
| VC-1034 | Body Creme Unscented 100 mL, glass jar | 106 | 106 | 80 | 0.415 | 8 | 16 | 120 | CP-8 | Active | Same jar as 1030 |
| VC-2040 | Body Butter 200 mL, PET jar | 106 | 106 | 84 | 0.286 | 8 | 16 | 100 | CP-8 | Active |   |
| VC-2044 | Sugar Scrub 200 mL, PET jar | 106 | 106 | 84 | 0.372 | 8 | 16 | 90 | CP-8 | Active |   |
| VC-2051 | Repair Hair Mask 200 mL, PET jar | 106 | 106 | 84 | 0.279 | 8 | 16 | 100 | CP-8 | Active | Lid change pending Mktg, no wt impact |
| Cartons per pick is one full layer. Two layers per case on all formats. One vacuum cup per carton. |   |   |   |   |   |   |   |   |   |   |   |

## TBA-2417-CALC-001\_RevB.pdf

[Open the file](inputs/TBA-2417-CALC-001_RevB.pdf) · PDF, 42 KB

```
--- page 1 of 5 ---
TBA-2417-CALC-001 Rev B    Tri-Basin Automation    Line 14 Robotic Jar Case Packer
Page 1
TRI-BASIN AUTOMATION
Santa Fe Springs, California
Design Calculations
Line 14 Robotic Jar Case Packer
Verdugo Personal Care Manufacturing, Inc., Chatsworth, Los Angeles, CA
Document
TBA-2417-CALC-001
Revision
B, for review
Date
01/09/2026
Customer PO
4500071836
Specification
URS-L14-022 Rev 3
Prepared
C. Webb
Checked
J. Henderson
Rev
Date
Description
A
11/21/2025
Issued for customer review.
B
01/09/2026
Revised to customer comments A-01 to A-11. Sections 2, 3, 4, 6, 7 revised. Section
5 added.
Pedestal and anchorage calculations are issued separately under S-series submittals.

--- page 2 of 5 ---
TBA-2417-CALC-001 Rev B    Tri-Basin Automation    Line 14 Robotic Jar Case Packer
Page 2
1 Design basis and summary
1.1 Reference documents
Document
Rev / issue
Used for
URS-L14-022
3
Acceptance limits
L14 SKU list
Issue 9
Carton weight, size, pick pattern, rate
TBA-2417-E01 EOAT assembly
A, 11/19/2025
Tool mass, CoG, inertia, tool length
TBA-2417-GA-01 Layout
B
Station positions, curtain location
Kitamori KM-25/18 data sheet
KM25-DS-04
Robot limits, envelope, stop times
Simulation TBA-2417-SIM-03
12/18/2025
Motion times, peak acceleration
1.2 Summary of results
Section
Check
Result
Limit
Status
2
J4/J5 static moment, VC-7505 / CP-12
40.9 Nm
46.8 Nm
OK
2
Total wrist mass
15.55 kg
22.5 kg
OK
2
J4/J5 inertia
1.51 kg·m²
2.16 kg·m²
OK
3
Vacuum safety factor, minimum
3.3
2.0
OK
4
Robot cycle time
3.95 s
4.05 s
OK
5
Reach, reject station
73.6%
90%
OK
6
Light curtain distance
824 mm required
830 mm provided
OK
7
Compressed air
12.4 SCFM
15 SCFM
OK

--- page 3 of 5 ---
TBA-2417-CALC-001 Rev B    Tri-Basin Automation    Line 14 Robotic Jar Case Packer
Page 3
2 Wrist load
Limits are from the KM-25/18 data sheet, reduced to 90% per URS 4.2. The tool is the complete EOAT from the E01
mass properties table. Product is one full pick, with its CoG at half carton height below the cup face. d = 100 mm is
the distance from the J5 axis to the flange face. The heaviest pick on each cup plate is checked.
2.1 Inputs
Item
CP-12 / VC-7505
CP-8 / VC-1030
Tool mass mt
11.69 kg
10.94 kg
Tool CoG from flange (X, Y, Z)
5, 0, 125 mm
5, 0, 120 mm
Tool inertia about own CoG (Ixx, Iyy, Izz)
0.085, 0.236, 0.196 kg·m²
0.083, 0.213, 0.182 kg·m²
Tool length, flange to cup face
260 mm
260 mm
Product per pick mp
12 x 0.322 = 3.864 kg
8 x 0.418 = 3.344 kg
Product CoG from flange Zp
260 + 78/2 = 299 mm
260 + 80/2 = 300 mm
2.2 Static moment
Combined CoG: Z = (mt Zt + mp Zp) / (mt + mp), X likewise.
CP-12: Z = (11.69 x 125 + 3.864 x 299) / 15.55 = 168.2 mm, X = 3.8 mm
MJ4/J5 = g m √((Z + d)² + X² + Y²) = 9.81 x 15.55 x 0.2683 = 40.9 Nm
MJ6 = g m √(X² + Y²) = 9.81 x 15.55 x 0.0038 = 0.57 Nm
2.3 Inertia
IJ4/J5 = Σ (Iown + m L²), using the larger of the X and Y axes. IJ6 = Σ (Izz + m r²). Product is taken as a uniform block of the
pick size.
CP-12: IJ4/J5 = 0.236 + 0.069 + 11.69 x 0.225² + 3.864 x 0.399² = 1.51 kg·m²
2.4 Results
Quantity
Rating
90% limit
CP-12 / VC-7505
CP-8 / VC-1030
Status
Mass, kg
25
22.5
15.55
14.28
OK
J4/J5 moment, Nm
52
46.8
40.9
36.7
OK
J6 moment, Nm
32
28.8
0.57
0.54
OK
J4/J5 inertia, kg·m²
2.40
2.16
1.51
1.33
OK
J6 inertia, kg·m²
1.20
1.08
0.27
0.25
OK
Load ratio for stop-time selection: 15.55 / 25 = 62% (see Section 6).

--- page 4 of 5 ---
TBA-2417-CALC-001 Rev B    Tri-Basin Automation    Line 14 Robotic Jar Case Packer
Page 4
3 Vacuum holding force
One bellows cup per carton. Working vacuum -60 kPa (60 000 N/m²). Friction coefficient 0.40. Peak programmed
acceleration from SIM-03: vertical 9 m/s², horizontal 14 m/s². Effective suction area from the cup supplier: 8.0 cm² for
dia 40, 12.5 cm² for dia 50.
Cup force F = Δp x A: dia 40: 60 000 x 8.0e-4 = 48.0 N. dia 50: 60 000 x 12.5e-4 = 75.0 N
Vertical lift demand: Fv = m (g + av)
Horizontal transfer demand, cup above carton: Fh = m (g + ah / μ)
Case
Carton, kg
Fv, N
Fh, N
Cup force, N
SF vertical
SF horizontal
VC-7505, dia 40
0.322
6.1
14.4
48.0
7.9
3.3
VC-1030, dia 50
0.418
7.9
18.7
75.0
9.5
4.0
VC-2044, dia 50
0.372
7.0
16.7
75.0
10.7
4.5
Minimum SF is 3.3. Limit is 2.0. OK. Each cup has an integral check valve, so a lost carton does not vent the zone.
4 Robot cycle time
Element times are from simulation SIM-03 with tool-plus-product payload set to 15.6 kg. Case indexing (1.85 s) occurs
after every second pick, between the end of element 9 and the start of element 6 of the next cycle.
No.
Element
Time, s
Cumulative, s
1
Descend to pick
0.32
0.32
2
Vacuum on, build to -60 kPa
0.25
0.57
3
Squaring clamp close
0.20
0.77
4
Lift clear of infeed
0.34
1.11
5
Transfer to case
0.78
1.89
6
Descend into case
0.42
2.31
7
Settle, clamp open
0.15
2.46
8
Vacuum off, blow-off
0.20
2.66
9
Retract from case
0.40
3.06
10
Return to infeed
0.74
3.80
11
Infeed ready handshake
0.15
3.95
Time available for case indexing: elements 10, 11, 1 to 5 = 2.78 s against 1.85 s required. Indexing is hidden. OK.
Pick takt at 160 cartons/min, the fastest rate on the SKU list: 60 x 12 / 160 = 4.50 s.
Limit 90% x 4.50 = 4.05 s. Robot cycle 3.95 s. OK, utilization 87.8%.

--- page 5 of 5 ---
TBA-2417-CALC-001 Rev B    Tri-Basin Automation    Line 14 Robotic Jar Case Packer
Page 5
5 Reach
Station coordinates are from GA-01, origin on the J1 axis. Robot base is 600 mm above floor. The tool points vertically
down, so the wrist centre is directly above the station. Wrist centre height above base = carton top + tool length 260
+ 100 - 600. Envelope is the smaller value of the two adjacent rows in the data sheet table. VC-7505 carton height is
used.
Station
X, mm
Y, mm
Carton top
above floor
Wrist centre
above base
Radius
Envelope
Use
P1 pick
1120
200
1028
788
1138
1805
63.0%
C1 case, lower layer
200
-950
858
618
971
1805
53.8%
R1 reject table
-450
1250
978
738
1329
1805
73.6%
Maximum is 73.6%. Limit is 90%. OK.
6 Light curtain separation distance
Reject removal opening, normal approach, ISO 13855:2010. Curtain SCX4-30-1500, resolution d = 30 mm. Curtain
output initiates a Category 1 stop (SS1) through the safety controller.
Component
Time, s
Source
Light curtain response
0.015
SCX4 nameplate
Safety controller, input to output
0.030
Safety controller configuration report
Robot stop, Cat 1, J1 (slowest of J1 to J3)
0.390
Data sheet Table 4, 66% load column (load ratio 62%)
Total T
0.435
C = 8 (d - 14) = 8 x (30 - 14) = 128 mm
With K = 2000 mm/s: S = 2000 x 0.435 + 128 = 998 mm, above 500 mm, so K = 1600 mm/s is used.
S = 1600 x 0.435 + 128 = 696 + 128 = 824 mm
Distance provided on GA-01, curtain plane to robot safety-rated space limit: 830 mm. OK.
7 Compressed air
Consumer
Basis
NL/min
Vacuum ejectors
3 zones x 92 NL/min, taken as continuous
276.0
Blow-off
1.1 NL/cycle x 13.3 cycles/min
14.6
Squaring cylinders
2 x dia 20 x 25 stroke, double acting, 6 bar: 0.22 NL/cycle x 13.3
2.9
Subtotal
293.5
With 20% leakage
x 1.20
352.2
352.2 / 28.32 = 12.4 SCFM. Limit 15 SCFM. OK.
```

## TBA-2417-E01\_RevB.pdf

[Open the file](inputs/TBA-2417-E01_RevB.pdf) · PDF, 52 KB

```
TRI-BASIN AUTOMATION
Santa Fe Springs, CA
EOAT ASSEMBLY, 12-UP AND 8-UP
Customer: Verdugo Personal Care Manufacturing, Line 14, PO 4500071836
Drawn  RS    Checked  CW
SCALE 1:3, mm
TBA-2417-E01   REV B
REV
DATE
DESCRIPTION
B
01/07/2026
Quick changer added, items 2, 3. Tool length was 260. Mass table updated.
A
11/19/2025
Issued for review.
FRONT VIEW, CP-12 FITTED
SIDE VIEW, CP-12 FITTED
300 TOOL LENGTH
52
76
380 (5 x 76)
76
190
520
1
2
3
4
5
6
7
8A
Robot flange, Z = 0
CP-12 CUP PATTERN, PITCH 76
CP-8 CUP PATTERN, PITCH 108
NOTES
1. Dimensions in mm.
2. One cup plate fitted at a time. Item 8A
    or 8B by format.
3. Coordinates: origin flange centre, Z away
    from flange toward product, X along
    6-up row.
4. Mass properties from CAD, dry, less product.
5. Plumb 3 zones. Check valve in every cup.
6. Break all edges. Anodize clear.
BILL OF MATERIAL
ITEM
DESCRIPTION
PART / DWG
QTY
MASS kg
1
Flange adapter plate, ISO 9409-1-100
TBA-2417-E11
1
0.92
2
Manual quick changer, robot side, lever lock
MQC-40R
1
1.05
3
Manual quick changer, tool side
MQC-40T
1
0.78
4
Main frame, 40x40 profile w/ gussets
TBA-2417-E12
1
3.10
5
Vacuum ejector module, 3 zone, w/ valves
VEM-3-92
1
1.45
6
Distribution manifold and hose
TBA-2417-E14
1
0.72
7
Carton squaring clamp, 2 x dia 20 x 25 cyl
TBA-2417-E15
1
1.60
8A
Cup plate CP-12, 12 x dia 40 bellows cups w/ check valves
TBA-2417-E16
1
3.35
8B
Cup plate CP-8, 8 x dia 50 bellows cups w/ check valves
TBA-2417-E17
1
2.60
9
Hardware, sensor, cable dress
-
1
0.55
MASS PROPERTIES, COMPLETE TOOL AS ASSEMBLED, REV B
CONFIGURATION
MASS kg
X
Y
Z
Ixx
Iyy
Izz
CP-12 fitted (8A)
13.52
4
0
144
0.125
0.276
0.201
CP-8 fitted (8B)
12.77
5
0
138
0.120
0.250
0.187
CoG in mm from flange. Inertia in kg·m² about axes through the tool CoG.
```

## TBA-2417-GA-01\_RevB.pdf

[Open the file](inputs/TBA-2417-GA-01_RevB.pdf) · PDF, 50 KB

```
TRI-BASIN AUTOMATION
Santa Fe Springs, CA
ROBOTIC JAR CASE PACKER, CELL LAYOUT
Customer: Verdugo Personal Care Manufacturing, Line 14, PO 4500071836
Drawn  RS    Checked  CW
SCALE 1:20 (PLAN), mm
TBA-2417-GA-01   REV B
REV
DATE
DESCRIPTION
B
01/08/2026
E-stops shown. Station coordinates and curtain data added.
A
11/20/2025
Issued for review.
ROBOT KM-25/18, J1 = (0, 0)
base +600 above floor
INFEED COLLATING CONVEYOR
P1 (1120, 200)
CASE CONVEYOR
C1 (200, -950)
REJECT TABLE
R1 (-450, 1250)
ROBOT SAFETY-RATED SPACE LIMIT, Y -1350 TO +1550, X -1400 TO +1650
LIGHT CURTAIN LC1, 1200 W OPENING
GATE G1
1000 W
sliding
J1 envelope radius 1831
CONTROL PANEL / HMI
E-STOP ES1
ES2
TUNNEL GUARD
TUNNEL GUARD
830
4000
4080
PLAN
Coordinates (X, Y) in mm from J1 axis.
DETAIL A   FENCE PANEL ELEVATION (TYP), NTS
230 GAP
2200
FLOOR
SECTION B-B   REJECT OPENING AT LC1, NTS
830
300
1500
ROBOT SAFETY-RATED
SPACE LIMIT (Y = 1550)
FIXED PANEL
INSIDE CELL
OPERATOR
LC1
SAFETY DEVICES
TAG
DEVICE
DATA
LC1
Light curtain SCX4-30-1500, Type 4
Res. 30 mm, response 15 ms
SC1
Safety controller
Input to output 30 ms
RC1
Robot controller KC-4
Protective stop, Category 1 (SS1)
G1
Gate interlock, solenoid lock
Opens after robot at rest
ES1, 2
Emergency stop
HMI and gate
NOTES
1. Dimensions in mm. Do not scale.
2. Conveyor surface above floor: infeed 950, case conveyor (case inside floor) 780, reject table 900.
3. Light curtain covers full opening. Fixed panels above and below.
4. Conveyor openings have tunnel guards, 600 long, detail on GA-02.
5. Pedestal and anchorage by structural submittal S-01.
6. Fence panel as Detail A on all sides.
```

## URS-L14-022\_Rev3.docx

[Open the file](inputs/URS-L14-022_Rev3.docx) · Word document, 40 KB

**User Requirements Specification**

Line 14 Robotic Jar Case Packer (Chatsworth, Building 2)

| **Document no.**    | URS-L14-022                                                                                          |
|---------------------|------------------------------------------------------------------------------------------------------|
| **Revision**        | 3                                                                                                    |
| **Capital project** | CP-25-114                                                                                            |
| **Integrator / PO** | Tri-Basin Automation, Santa Fe Springs, CA / PO 4500071836 dated 08/18/2025                          |
| **Prepared by**     | Albert Mendoza, Robotics Engineering                                                                 |
| **Approved by**     | Monique Nakamura, Mgr. Packaging Automation; Olivia Delgado, Line 14 Operations; Bernice Martin, EHS |

| **Rev** | **Date**   | **Change**                                                                            |
|---------|------------|---------------------------------------------------------------------------------------|
| 1       | 07/22/2025 | Issued for quotation.                                                                 |
| 2       | 08/18/2025 | Issued with PO. Added 5-minute changeover (4.6), air limit set to 15 SCFM (6.1).      |
| 3       | 10/06/2025 | Stop-time basis for separation distance clarified (5.3). Fence gap limit added (5.5). |

#### 1 Scope

**1.1** One guarded robot cell that picks cartoned jars from the Line 14 cartoner discharge and packs them, two layers, into RSC shippers. One robot, one end-of-arm tool (EOAT) with a cup plate for each pack format, infeed collating conveyor, case conveyor, reject table, guarding and controls.

**1.2** Pedestal, anchorage and seismic design are excluded from the integrator calculation package. They are submitted separately (S-series) under the structural engineer of record.

**1.3** Existing cartoner and downstream case sealer are by Verdugo.

#### 2 References

**2.1** ANSI/RIA R15.06-2012 (ISO 10218-1 and -2:2011).

**2.2** ISO 13855:2010, positioning of safeguards with respect to the approach speeds of parts of the human body.

**2.3** ISO 13857:2019, safety distances.

**2.4** Line 14 SKU list, Packaging Engineering (current issue).

**2.5** Editions shown are the contract basis. Later editions apply only by change order.

#### 3 Products and rate

**3.1** The cell shall pack every SKU shown as Active on the Line 14 SKU list at that SKU's line design rate.

**3.2** Pick takt for a SKU is 60 x (cartons per pick) / (line design rate, cartons/min). Robot cycle time, pick to pick and including all dwells, handshakes and settling, shall not exceed 90% of pick takt for any Active SKU.

**3.3** Case indexing shall be completed while the robot is clear of the case. It shall not add to the robot cycle.

**3.4** Cycle times shall be supported by simulation run with the payload as designed (tool plus product).

#### 4 Robot and EOAT

**4.1** Robot: Kitamori KM-25/18 with KC-4 controller (Verdugo site standard).

**4.2** Wrist loads (mass, J4/J5 and J6 static moment, J4/J5 and J6 inertia) shall not exceed 90% of the manufacturer's allowable values. Check the complete tool as drawn, including changer, dress and hardware, with the Active SKU that gives the highest load.

**4.3** Vacuum holding force per carton: safety factor not less than 2.0 at peak programmed acceleration, checked for vertical lift and for horizontal transfer. Use a friction coefficient of 0.40 (varnished carton) and working vacuum no deeper than -60 kPa.

**4.4** Loss of one carton shall not cause loss of vacuum at the other cups.

**4.5** Horizontal reach to every taught station shall not exceed 90% of the manufacturer's envelope at that wrist height.

**4.6** Format change on the EOAT shall be tool-less and take 5 minutes or less.

#### 5 Safeguarding

**5.1** Perimeter fence with interlocked gate. Reject removal opening protected by a Type 4 light curtain. No muting.

**5.2** Minimum separation distance for the light curtain shall be calculated to ISO 13855:2010, normal approach: S = K x T + C, with C = 8(d - 14) mm for resolution d up to 40 mm. Use K = 2000 mm/s. If S then exceeds 500 mm, K = 1600 mm/s may be used, with S not less than 500 mm.

**5.3** T is the sum of light curtain, safety controller and robot stopping times. Robot stopping time shall be the manufacturer's published value for the stop category actually used, at 100% speed and maximum extension, for the load column that covers the as-drawn tool plus product. Use the slowest of J1, J2 and J3.

**5.4** The distance shown on the layout, from the curtain plane to the boundary of the robot safety-rated space limit, shall be not less than S.

**5.5** Gap under fixed fence panels shall not exceed 180 mm. Panel top not less than 2000 mm above floor.

**5.6** Emergency stop devices at the operator HMI and at the interlocked gate.

**5.7** Overall system stopping time will be measured at site acceptance and the separation distance confirmed.

#### 6 Utilities

**6.1** Compressed air: 15 SCFM maximum average at the Line 14 drop, 85 psig, including a 20% leakage allowance.

**6.2** Electrical: 480 V, 3 ph, 60 A drop at column C-7.

#### 7 Submittals and release

**7.1** Integrator submits layout, EOAT drawing and design calculations for review. Verdugo records comments on form EF-118.

**7.2** No fabrication or long-lead purchase of reviewed items before they are returned with code A or B.

**7.3** Each resubmittal shall include a written response to every open comment, and the drawings and calculations shall agree with each other at the revision submitted.

**7.4** Review by Verdugo does not relieve the integrator of responsibility for the design.
