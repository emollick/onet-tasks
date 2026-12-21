# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 3M-02\_No3\_Mill\_data.xlsx

[Open the file](inputs/3M-02_No3_Mill_data.xlsx) · Excel workbook, 8 KB

**Sheet: Stands**

| No. 3 Mill  -  four-stand, four-high tandem cold mill  -  standing data (sheet 3M-02, rev. 11, 9 Jul 2026) |   |   |   |   |
|---|---|---|---|---|
| Item | Stand 1 | Stand 2 | Stand 3 | Stand 4 |
| Work roll barrel length, in. | 28 | 28 | 28 | 28 |
| Work roll diameter, nominal new, in. | 10.5 | 10.5 | 10.5 | 10.5 |
| Main drive, rated HP (DC, shunt field) | 300 | 300 | 300 | 250 |
| Main drive, base speed, rpm | 650 | 850 | 850 | 850 |
| Main drive, top speed, weak field, rpm | 1300 | 1500 | 1600 | 1600 |
| Gear ratio, motor to work roll | 6.4 | 5.4 | 4.3 | 3.6 |
| Coefficient of friction for force calculation | 0.065 | 0.055 | 0.05 | 0.045 |
| Maximum separating force, lb | 500000 | 500000 | 500000 | 425000 |
| Maximum force per inch of strip width, lb/in. | none | none | none | 17000 |
| Least reduction when working, % | 5 | 5 | 5 | 6 |
| Greatest reduction, % | 30 | 30 | 30 | 15 |
| Base and top speed are motor nameplate. Work roll diameters in service: see the roll shop log. |   |   |   |   |
| Stand 4 force per inch limit is for the ground crown now in use (0.0015 in.); above it the strip goes to edge wave beyond what bending can pull in. |   |   |   |   |
| Friction values are from the March 2026 force survey on the 4% synthetic emulsion and hold for both roll finishes. |   |   |   |   |

**Sheet: Line**

| Item | Value | Unit |
|---|---|---|
| Payoff, highest strip speed entering the mill | 500 | ft/min |
| Tension reel, highest strip speed leaving the mill | 900 | ft/min |
| Strip tension, payoff to first working stand | 2000 | psi |
| Strip tension, zone leaving Stand 1 | 8000 | psi |
| Strip tension, zone leaving Stand 2 | 10000 | psi |
| Strip tension, zone leaving Stand 3 | 12000 | psi |
| Strip tension, last working stand to reel | 6000 | psi |
| Set-up, each trip of a lot through the mill | 25 | min |
| Coil handling, thread and tail out, each coil each trip | 12 | min |
| Work roll change, one stand, with re-zero | 45 | min |

**Sheet: Revisions**

| Rev. | Date | Change |
|---|---|---|
| 8 | 11 Nov 2025 | Stand 4 gear ratio corrected to 3.60 after box rebuild |
| 9 | 30 Mar 2026 | Friction values replaced from force survey |
| 10 | 2 Jul 2026 | Stand 3 screwdown thrust bearings renewed 28 Jun; modulus to be taken from the July press test |
| 11 | 9 Jul 2026 | Coil handling time raised from 10 to 12 min |

## Form\_3M-14\_setup\_card\_blank.xlsx

[Open the file](inputs/Form_3M-14_setup_card_blank.xlsx) · Excel workbook, 6 KB

**Sheet: 3M-14**

| Carondelet Strip &amp; Alloy Co.   No. 3 Mill set-up card   Form 3M-14 |   |   |   |   |
|---|---|---|---|---|
| Card no. |   |   |   | Date |
| Order(s) |   |   |   | Lot |
| Alloy |   |   |   | Width, in. |
| Entry gauge, in. |   |   |   | Exit gauge, in. |
| Gauge at last anneal, in. |   |   |   | Temper after this trip |
| Coils |   |   |   | Weight, lb |
| Entry speed, ft/min |   |   |   | Delivery speed, ft/min |
| Trip time, h |   |   |   | Goes next to |
| Item | Stand 1 | Stand 2 | Stand 3 | Stand 4 |
| Working / open |   |   |   |   |
| Work roll diameter, in. |   |   |   |   |
| Entry gauge, in. |   |   |   |   |
| Exit gauge, in. |   |   |   |   |
| Draft, in. |   |   |   |   |
| Reduction, % |   |   |   |   |
| Separating force, lb |   |   |   |   |
| Screw setting, in. |   |   |   |   |
| Strip speed leaving stand, ft/min |   |   |   |   |
| Work roll speed, rpm |   |   |   |   |
| Motor speed, rpm |   |   |   |   |
| Motor load, HP |   |   |   |   |
| Load, % of what the drive can deliver |   |   |   |   |
| Limiting item |   |   |   |   |
| Remarks |   |   |   |   |
| Set by |   |   |   | Approved |

## ME-07F\_roll\_force\_standard.pdf

[Open the file](inputs/ME-07F_roll_force_standard.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
ME-07 Rev. F   Controlled copy   No. 3 Mill desk
Page 1
Carondelet Strip & Alloy Co.
Engineering Standard ME-07: Roll force, torque and set-up calculation,
No. 3 Mill
Revision F, 6 April 2026. Approved: K. Payne, B. Hughes. Replaces Revision E.
1. Purpose
This standard fixes the method used to calculate separating force, rolling torque and motor load on No. 3 Mill so
that cards made by different people agree. It applies to copper and copper alloy strip up to 26 in. wide. Cards are
made out on Form 3M-14, one card for each trip of a lot through the mill. Mill constants are on sheet 3M-02.
2. Symbols
Symbol
Meaning
HA
strip thickness at the last full anneal, in.
h1, h2
strip thickness entering and leaving the stand, in.
d = h1 - h2
draft, in.
r = d / h1
reduction in the stand, as a fraction
w
strip width, in. (spread is neglected)
R, R'
work roll radius and flattened work roll radius, in.
u
coefficient of friction, sheet 3M-02
t1, t2
strip tension stress entering and leaving the stand, psi
3. Yield stress of the strip
The yield stress is taken at the mean strain in the bite:
e1 = ln(HA / h1), e2 = ln(HA / h2), e = 0.4 e1 + 0.6 e2
Y = K (e0 + e)n
k = 1.155 Y - (t1 + t2) / 2
Alloy
K, psi
e0
n
Density, lb/cu in.
C26000
100,000
0.030
0.40
0.308
C51000
104,000
0.030
0.36
0.320
C11000
56,000
0.010
0.22
0.322
4. Separating force
F = w k Q sqrt(R' d)
Q = 1.08 + 1.79 r u sqrt(R' / h1) - 1.02 r
R' = R [ 1 + C F / (w d) ], C = 1.545 x 10-7 sq in. per lb
Start with R' = R and repeat until F changes by less than 100 lb. On thin hard strip this can take twenty rounds or
more.
5. Torque and motor load
The torque for both work rolls together, in lb-in., is
T = 2 x 0.48 x F x sqrt(R' d)
Horsepower at the rolls is T x (roll rpm) / 63,025. Motor load is horsepower at the rolls divided by 0.92. The small
effect of strip tension on motor load is left out of card calculations.

--- page 2 of 2 ---
ME-07 Rev. F   Controlled copy   No. 3 Mill desk
Page 2
The planned motor load shall not be more than 90 percent of what the drive can deliver at the speed on the card.
The margin covers entry gauge variation and acceleration.
6. Forward slip
The strip leaves the bite faster than the roll surface by the fraction f, fitted to the strip speed readings of March
2026:
f = 0.12 r / (1 - r)
7. Screws
Screws are zeroed with the rolls face to face, no strip, at 150,000 lb. Settings are read in inches from that zero,
plus when the screws are raised and minus when they are run further down. The zero is taken again after every
roll change.
The modulus of each stand is taken from the latest press test, from the straight part of the line. The press test is
made on the full 28 in. barrel. For strip, take off 110,000 lb/in. of modulus for each inch by which the strip is
narrower than the barrel. Roll wear, oil film and thermal crown are trimmed at the mill and are not on the card.
8. Set-up rules
8.1 Any stand may be left open. Strip running through an open stand keeps the tension listed for the zone
leaving the last working stand behind it. The last working stand delivers at reel tension.
8.2 Every working stand must be within the least and greatest reduction on sheet 3M-02. Below the least
reduction the stand chatters.
8.3 The surface of the strip is that of the last working stand. Bright orders are delivered from Stand 4 on bright
rolls of 4 microinch Ra or finer, freshly installed, with no other strip rolled on them first. Commercial orders may
follow on the same rolls, and may be delivered from any stand.
8.4 Work rolls in a pair shall match in diameter within 0.002 in. Use the mean of the pair in calculation.
8.5 Widths within 2 in. of one another may be rolled in any order.
8.6 Gauges are set to 0.0001 in., screws to 0.0001 in., roll speed to 1 rpm.
8.7 Trip time is the set-up, the handling of each coil, and the length of strip at delivery speed. Length is taken at
the delivered gauge.
9. Worked example
C26000, annealed at 0.0500 in., 24 in. wide, rolled in Stand 1 from 0.0500 to 0.0420 in. Roll diameter 10.500 in.,
u = 0.065, entry tension 2,000 psi, exit tension 8,000 psi, roll speed 140 rpm.
Quantity
Value
e1, e2, e
0, 0.1744, 0.1046
Y; k
44,837 psi; 46,786 psi
r
0.160
R' after settling
6.47 in.
Q
1.129
F
288,200 lb
T
62,900 lb-in.
Motor load at 140 rpm
152 HP
f
0.0229
Revision history: D, 2019, flattened radius added. E, 2023, torque arm changed from 0.50 to 0.48. F, 2026, forward slip and friction
refitted from the March survey.
```

## MP-12\_cold\_rolling\_to\_temper.docx

[Open the file](inputs/MP-12_cold_rolling_to_temper.docx) · Word document, 37 KB

#### Metallurgical Practice MP-12: Cold rolling to temper

Carondelet Strip & Alloy Co. Revision 4, 20 February 2026. Owner: B. Hughes, Metallurgist

##### 1. Tensile strength after cold rolling

Values are the plant average, in ksi, for strip annealed at the grain size we run (0.020 to 0.030 mm) and then cold rolled by the total reduction shown. Read between points in a straight line.

| Cold reduction, % | C26000 | C51000 | C11000 |
|-------------------|--------|--------|--------|
| 0                 | 47.0   | 49.0   | 33.0   |
| 10                | 53.4   | 57.0   | 35.5   |
| 20                | 61.4   | 65.0   | 41.0   |
| 30                | 69.5   | 75.5   | 44.5   |
| 40                | 78.7   | 86.4   | 48.0   |
| 50                | 87.4   | 95.4   | 51.0   |
| 60                | 95.2   | 102.2  | 53.5   |
| 70                | 99.8   | 107.5  | 55.5   |

##### 2. Aim

Rolled tempers are accepted on tensile strength, against the ASTM specification and temper named on the order. The specifications are kept at the inspection bench and the ranges are not repeated here.

The aim is the middle half of the tensile range. Coil-to-coil scatter is about 2 ksi either way, and an aim in the outer quarters will put some coils out.

##### 3. Annealing between rollings

- All plant anneals are full anneals to 0.025 mm average grain size, C11000 to 0.030 mm. Strip that has been annealed has no memory of earlier cold work.

- Strip must have had at least 35 percent cold reduction since its previous anneal before it is annealed again. With less, the grain comes out coarse and mixed, and the strip shows orange peel in forming.

- Final gauge must always be reached by rolling on H tempers. We do not partially anneal back to a temper.

##### 4. Surface

Pickle and dry every annealed coil before it returns to No. 3 Mill. Allowance for this is inside the furnace release time.

## Notice\_annealing\_week30.eml

[Open the file](inputs/Notice_annealing_week30.eml) · email, 1 KB

```
From: Christopher Peterson <cpeterson@carondeletstrip.com>
To: Carol Oliver <coliver@carondeletstrip.com>, Kathleen Payne <kpayne@carondeletstrip.com>
Cc: Lawrence Patterson <lpatterson@carondeletstrip.com>, Beatriz Hughes <bhughes@carondeletstrip.com>
Date: Wed, 15 Jul 2026 09:17:00 -0500
Subject: Bell furnace: charges available, week 30, and reline

Carol, Kathleen,

I can give the No. 3 Mill campaign three charges in week 30. The terms are the usual ones.

  Charge 1   loads Monday 20 July, 14:00
  Charge 2   loads Tuesday 21 July, 14:00
  Charge 3   loads Wednesday 22 July, 14:00

Each charge is the three bases together on one cycle, 156,000 lb at most. One alloy to a charge, and one gauge: I cannot hold an even grain size with more than 0.002 in. between the thinnest and thickest coil. Coils must be at the furnace by the loading time. Metal is cool and released to the mill at 06:00 on the second morning after loading, so Monday's charge is ready on Wednesday, Tuesday's on Thursday and Wednesday's on Friday.

The furnace comes off line for the reline on Friday 24 July as soon as Charge 3 is unloaded. The contractor has it until Friday 14 August. There will be no annealing in the plant during that time, and the outside annealer we have used is booked through the end of August.

Christopher Peterson
Annealing Foreman
```

## Notice\_stand2\_drive.eml

[Open the file](inputs/Notice_stand2_drive.eml) · email, 1 KB

```
From: Austin Richardson <arichardson@carondeletstrip.com>
To: Kathleen Payne <kpayne@carondeletstrip.com>
Cc: Lawrence Patterson <lpatterson@carondeletstrip.com>, Gary Hussain <ghussain@carondeletstrip.com>
Date: Tue, 14 Jul 2026 13:52:00 -0500
Subject: No. 3 Mill, Stand 2 main drive: current limit

Kathleen,

This confirms what we agreed at the mill this morning.

The inspection on Monday night found two high commutator bars and discoloured risers on the Stand 2 main motor. The motor may stay in service, but I have set the armature current limit in the drive to 70 percent of rated armature current and locked the parameter. The field supply and the field weakening range are not affected, and the motor may still be run to its nameplate top speed.

The limit stays in place until the spare armature is back from the rewind shop and fitted. The shop promises delivery on Friday 31 July and we would fit it over that weekend, so please plan on the limit through the end of week 31.

The drive will trip on sustained overcurrent at the new limit. It tripped twice on Monday on heavy brass. Stands 1, 3 and 4 were checked and are at full nameplate.

Austin Richardson
Maintenance Supervisor
```

## Supplier\_certificates\_wk30.pdf

[Open the file](inputs/Supplier_certificates_wk30.pdf) · PDF, 10 KB

```
--- page 1 of 5 ---
Receiving file wk 30, scanned 14 Jul 2026
Page 1
Hartwell Brass Mills, Waterbury, CT
CERTIFICATE OF TEST AND PROCESSING No. HX-88213
Sold to: Carondelet Strip & Alloy Co., St. Louis, MO. Purchase order: PO-61180 Receiving lot: 30-A
Alloy
Size, in.
Net weight
Edge
C26000
0.0600 x 22
152,000 lb / 16 coils
Slit
Chemistry, percent by weight
Cu
Pb
Fe
Zn
69.8
0.01
0.02
Rem.
Processing record
Date (2026)
Operation
Gauge after operation, in.
12 May
Hot rolled and scalped
0.4150
19 May
Cold rolled
0.1500
21 May
Annealed 1,050 F
0.1500
27 May
Cold rolled
0.0600
29 May
Annealed 900 F, pickled
0.0600
Properties as shipped
Tensile 48.6 ksi, elongation 62% in 2 in., grain size 0.025 mm.
Coils are free of splices. Gauge on the strip was checked at both ends and is within 0.0005 in. of nominal. We
certify that the results above are a true copy of our records.
Quality Department

--- page 2 of 5 ---
Receiving file wk 30, scanned 14 Jul 2026
Page 2
Hartwell Brass Mills, Waterbury, CT
CERTIFICATE OF TEST AND PROCESSING No. HX-88240
Sold to: Carondelet Strip & Alloy Co., St. Louis, MO. Purchase order: PO-61187 Receiving lot: 30-B
Alloy
Size, in.
Net weight
Edge
C26000
0.0400 x 22
58,500 lb / 6 coils
Slit
Chemistry, percent by weight
Cu
Pb
Fe
Zn
69.8
0.01
0.02
Rem.
Processing record
Date (2026)
Operation
Gauge after operation, in.
14 May
Hot rolled and scalped
0.4150
22 May
Cold rolled
0.1000
25 May
Annealed 1,050 F
0.1000
2 Jun
Cold rolled
0.0400
4 Jun
Annealed 900 F, pickled
0.0400
Properties as shipped
Tensile 47.9 ksi, elongation 63% in 2 in., grain size 0.025 mm.
Coils are free of splices. Gauge on the strip was checked at both ends and is within 0.0005 in. of nominal. We
certify that the results above are a true copy of our records.
Quality Department

--- page 3 of 5 ---
Receiving file wk 30, scanned 14 Jul 2026
Page 3
Wabash Rolled Metals, Terre Haute, IN
CERTIFICATE OF TEST AND PROCESSING No. WR-5517
Sold to: Carondelet Strip & Alloy Co., St. Louis, MO. Purchase order: PO-61194 Receiving lot: 30-C
Alloy
Size, in.
Net weight
Edge
C26000
0.0400 x 22
58,500 lb / 6 coils
Slit
Chemistry, percent by weight
Cu
Pb
Fe
Zn
69.8
0.01
0.02
Rem.
Processing record
Date (2026)
Operation
Gauge after operation, in.
3 Jun
Cold rolled
0.0506
5 Jun
Annealed 900 F, pickled, 0.025 mm
0.0506
11 Jun
Cold rolled, slit, packed
0.0400
Properties as shipped
Tensile 62.1 ksi, elongation 27% in 2 in..
Coils are free of splices. Gauge on the strip was checked at both ends and is within 0.0005 in. of nominal. We
certify that the results above are a true copy of our records.
Quality Department

--- page 4 of 5 ---
Receiving file wk 30, scanned 14 Jul 2026
Page 4
Allegany Phosphor Bronze Co., Olean, NY
CERTIFICATE OF TEST AND PROCESSING No. PB-20619
Sold to: Carondelet Strip & Alloy Co., St. Louis, MO. Purchase order: PO-61201 Receiving lot: 30-D
Alloy
Size, in.
Net weight
Edge
C51000
0.0160 x 20
40,000 lb / 4 coils
Slit
Chemistry, percent by weight
Cu
Sn
P
Fe
Zn
Rem.
4.9
0.11
0.02
0.04
Processing record
Date (2026)
Operation
Gauge after operation, in.
8 Jun
Cold rolled
0.0320
10 Jun
Annealed 950 F, 0.020 mm
0.0320
17 Jun
Cold rolled, degreased, packed
0.0160
Properties as shipped
Tensile 95.0 ksi, elongation 7% in 2 in..
Coils are free of splices. Gauge on the strip was checked at both ends and is within 0.0005 in. of nominal. We
certify that the results above are a true copy of our records.
Quality Department

--- page 5 of 5 ---
Receiving file wk 30, scanned 14 Jul 2026
Page 5
Great Bend Copper Works, Kansas City, KS
CERTIFICATE OF TEST AND PROCESSING No. CU-7742
Sold to: Carondelet Strip & Alloy Co., St. Louis, MO. Purchase order: PO-61208 Receiving lot: 30-E
Alloy
Size, in.
Net weight
Edge
C11000
0.0400 x 22
90,000 lb / 9 coils
Slit
Chemistry, percent by weight
Cu + Ag
O
99.93
0.028
Processing record
Date (2026)
Operation
Gauge after operation, in.
28 May
Hot rolled and milled
0.3800
4 Jun
Cold rolled
0.0640
6 Jun
Annealed 750 F, 0.030 mm
0.0640
12 Jun
Cold rolled, packed
0.0400
Properties as shipped
Tensile 47.2 ksi, elongation 10% in 2 in..
Coils are free of splices. Gauge on the strip was checked at both ends and is within 0.0005 in. of nominal. We
certify that the results above are a true copy of our records.
Quality Department
```

## Wk30\_campaign\_orders\_and\_stock.xlsx

[Open the file](inputs/Wk30_campaign_orders_and_stock.xlsx) · Excel workbook, 10 KB

**Sheet: Orders**

| Carondelet Strip &amp; Alloy Co.  -  No. 3 Mill campaign, week 30 (Mon 20 Jul - Fri 24 Jul 2026) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Issued by Production Planning, C. Oliver, 15 Jul 2026. Lot column is pencilled from stock on hand and may be changed by Rolling. |   |   |   |   |   |   |   |   |   |   |   |
| Order | Sales order | Customer | Alloy | Specification | Temper | Finish gauge, in. | Width, in. (mill edge) | Rolling weight, lb | Lot (pencilled) | Surface | Ship date |
| 1 | 26-4417 | Cahokia Spring &amp; Stamping | C26000 | ASTM B36/B36M | H04 | 0.02 | 22 | 88000 | 30-A | Commercial | 2026-07-29 |
| 2 | 26-4420 | Kingshighway Lock &amp; Hardware | C26000 | ASTM B36/B36M | H02 | 0.032 | 22 | 58500 | 30-C | Commercial | 2026-07-29 |
| 3 | 26-4423 | Osage Connector Corp. | C26000 | ASTM B36/B36M | H06 | 0.016 | 22 | 64000 | 30-A | Commercial | 2026-07-29 |
| 4 | 26-4431 | Florissant Terminal Products | C51000 | ASTM B103/B103M | H08 | 0.0126 | 20 | 40000 | 30-D | Commercial | 2026-07-29 |
| 5 | 26-4436 | Tri-Rivers Fuse &amp; Bus Co. | C11000 | ASTM B152/B152M | H04 | 0.025 | 22 | 90000 | 30-E | Commercial | 2026-08-05 |
| 6 | 26-4438 | Bellefontaine Lamp &amp; Fixture | C26000 | ASTM B36/B36M | H01 | 0.025 | 22 | 58500 | 30-B | Bright, one side | 2026-07-29 |
| Rolling weight already includes the side trim and end scrap; roll the whole weight. |   |   |   |   |   |   |   |   |   |   |   |
| Slitting, inspection and packing take three full working days after the last rolling day. Saturday and Sunday are not worked. (Rolled Fri 24 Jul: slit and pack Mon, Tue, Wed, ship Wed 29 Jul by the evening truck.) |   |   |   |   |   |   |   |   |   |   |   |
| No partial shipments on any of these orders. Customers 1, 3 and 6 have confirmed they cannot take a later date. 26-4431 is a line-down item at the customer. |   |   |   |   |   |   |   |   |   |   |   |
| Gauge tolerance on all orders is the standard tolerance of the specification. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Stock and coils**

| Stock on hand for week 30, from the warehouse count of 14 Jul 2026. Condition and processing history are on the suppliers' certificates. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lot | Alloy | Gauge, in. | Width, in. | Coils | Weight, lb | Supplier heat / cert | Location |
| 30-A | C26000 | 0.06 | 22 | 16 | 152000 | HX-88213 | Bay 4 |
| 30-B | C26000 | 0.04 | 22 | 6 | 58500 | HX-88240 | Bay 4 |
| 30-C | C26000 | 0.04 | 22 | 6 | 58500 | WR-5517 | Bay 5 |
| 30-D | C51000 | 0.016 | 20 | 4 | 40000 | PB-20619 | Bay 2 |
| 30-E | C11000 | 0.04 | 22 | 9 | 90000 | CU-7742 | Bay 6 |
| Lot | Coil no. | Weight, lb | Split | Remarks |   |   |   |
| 30-A | 30-A-01 | 9560 | Order 1 | re-banded 14 Jul |   |   |   |
| 30-A | 30-A-02 | 9650 | Order 1 |   |   |   |   |
| 30-A | 30-A-03 | 10060 | Order 1 | re-banded 14 Jul |   |   |   |
| 30-A | 30-A-04 | 9400 | Order 1 |   |   |   |   |
| 30-A | 30-A-05 | 9690 | Order 1 |   |   |   |   |
| 30-A | 30-A-06 | 10060 | Order 1 |   |   |   |   |
| 30-A | 30-A-07 | 9400 | Order 1 |   |   |   |   |
| 30-A | 30-A-08 | 9360 | Order 1 |   |   |   |   |
| 30-A | 30-A-09 | 10820 | Order 1 |   |   |   |   |
| 30-A | 30-A-10 | 9190 | Order 3 |   |   |   |   |
| 30-A | 30-A-11 | 8730 | Order 3 |   |   |   |   |
| 30-A | 30-A-12 | 8730 | Order 3 |   |   |   |   |
| 30-A | 30-A-13 | 9170 | Order 3 |   |   |   |   |
| 30-A | 30-A-14 | 9520 | Order 3 |   |   |   |   |
| 30-A | 30-A-15 | 9030 | Order 3 |   |   |   |   |
| 30-A | 30-A-16 | 9630 | Order 3 |   |   |   |   |
| 30-B | 30-B-01 | 10080 |   |   |   |   |   |
| 30-B | 30-B-02 | 9410 |   | outer wrap scuffed |   |   |   |
| 30-B | 30-B-03 | 10160 |   |   |   |   |   |
| 30-B | 30-B-04 | 10180 |   |   |   |   |   |
| 30-B | 30-B-05 | 9730 |   | outer wrap scuffed |   |   |   |
| 30-B | 30-B-06 | 8940 |   |   |   |   |   |
| 30-C | 30-C-01 | 9810 |   |   |   |   |   |
| 30-C | 30-C-02 | 9590 |   |   |   |   |   |
| 30-C | 30-C-03 | 9950 |   | re-banded 14 Jul |   |   |   |
| 30-C | 30-C-04 | 10100 |   |   |   |   |   |
| 30-C | 30-C-05 | 9590 |   |   |   |   |   |
| 30-C | 30-C-06 | 9460 |   |   |   |   |   |
| 30-D | 30-D-01 | 9780 |   | re-banded 14 Jul |   |   |   |
| 30-D | 30-D-02 | 10330 |   | outer wrap scuffed |   |   |   |
| 30-D | 30-D-03 | 10380 |   | outer wrap scuffed |   |   |   |
| 30-D | 30-D-04 | 9510 |   |   |   |   |   |
| 30-E | 30-E-01 | 10160 |   | re-banded 14 Jul |   |   |   |
| 30-E | 30-E-02 | 10160 |   |   |   |   |   |
| 30-E | 30-E-03 | 9560 |   |   |   |   |   |
| 30-E | 30-E-04 | 9970 |   |   |   |   |   |
| 30-E | 30-E-05 | 10020 |   |   |   |   |   |
| 30-E | 30-E-06 | 10240 |   |   |   |   |   |
| 30-E | 30-E-07 | 10200 |   |   |   |   |   |
| 30-E | 30-E-08 | 10010 |   |   |   |   |   |
| 30-E | 30-E-09 | 9680 |   | outer wrap scuffed |   |   |   |

**Sheet: Mill window**

| No. 3 Mill time released to this campaign. The rest of each day turn is sold to contract rolling and cannot be moved. |   |   |   |
|---|---|---|---|
| Day | From | To | Hours |
| Mon 20 Jul | 06:00 | 10:30 | 4.5 |
| Tue 21 Jul | 06:00 | 10:00 | 4 |
| Wed 22 Jul | 06:00 | 10:30 | 4.5 |
| Thu 23 Jul | 06:00 | 11:00 | 5 |
| Fri 24 Jul | 06:00 | 11:00 | 5 |
| Total |   |   | 23 |
| A trip may be stopped between coils and picked up at the next window without a second set-up. |   |   |   |
| Week 31 (27 - 31 Jul): one window is open so far, Tue 28 Jul 06:00 - 11:00, 5.0 hours. Not yet assigned. |   |   |   |

## roll\_shop\_log\_3M\_2026.csv

[Open the file](inputs/roll_shop_log_3M_2026.csv) · CSV table, 7 KB

| date | roll\_no | event | stand\_pos | diameter\_in | finish\_Ra\_uin | remarks |
|---|---|---|---|---|---|---|
| 2026-01-02 | 3M-2A | GRIND |   | 10.370 | 16 |   |
| 2026-01-02 | 3M-2B | GRIND |   | 10.368 | 17 |   |
| 2026-01-05 | 3M-2A | INSTALL | 2 TOP | 10.370 | 16 | re-zeroed 150,000 lb |
| 2026-01-05 | 3M-2B | INSTALL | 2 BOT | 10.368 | 17 | re-zeroed 150,000 lb |
| 2026-01-08 | 3M-1C | GRIND |   | 10.381 | 20 |   |
| 2026-01-08 | 3M-1D | GRIND |   | 10.380 | 18 |   |
| 2026-01-08 | 3M-4A | GRIND |   | 10.154 | 11 |   |
| 2026-01-08 | 3M-4B | GRIND |   | 10.154 | 13 |   |
| 2026-01-12 | 3M-1C | INSTALL | 1 TOP | 10.381 | 20 | re-zeroed 150,000 lb |
| 2026-01-12 | 3M-1D | INSTALL | 1 BOT | 10.380 | 18 | re-zeroed 150,000 lb |
| 2026-01-12 | 3M-4A | INSTALL | 4 TOP | 10.154 | 11 | re-zeroed 150,000 lb |
| 2026-01-12 | 3M-4B | INSTALL | 4 BOT | 10.154 | 13 | re-zeroed 150,000 lb |
| 2026-01-15 | 3M-3A | GRIND |   | 10.482 | 11 |   |
| 2026-01-15 | 3M-3B | GRIND |   | 10.480 | 13 |   |
| 2026-01-19 | 3M-3A | INSTALL | 3 TOP | 10.482 | 11 | re-zeroed 150,000 lb |
| 2026-01-19 | 3M-3B | INSTALL | 3 BOT | 10.480 | 13 | re-zeroed 150,000 lb |
| 2026-02-03 | 3M-1A | GRIND |   | 10.441 | 16 |   |
| 2026-02-03 | 3M-1B | GRIND |   | 10.440 | 19 |   |
| 2026-02-04 | 3M-4C | GRIND |   | 10.251 | 12 |   |
| 2026-02-04 | 3M-4D | GRIND |   | 10.249 | 13 |   |
| 2026-02-09 | 3M-1C | REMOVE | 1 TOP | 10.381 | 20 |   |
| 2026-02-09 | 3M-1D | REMOVE | 1 BOT | 10.380 | 18 |   |
| 2026-02-09 | 3M-4A | REMOVE | 4 TOP | 10.154 | 11 | wear |
| 2026-02-09 | 3M-4B | REMOVE | 4 BOT | 10.154 | 13 | wear |
| 2026-02-09 | 3M-1A | INSTALL | 1 TOP | 10.441 | 16 | re-zeroed 150,000 lb |
| 2026-02-09 | 3M-1B | INSTALL | 1 BOT | 10.440 | 19 | re-zeroed 150,000 lb |
| 2026-02-09 | 3M-4C | INSTALL | 4 TOP | 10.251 | 12 | re-zeroed 150,000 lb |
| 2026-02-09 | 3M-4D | INSTALL | 4 BOT | 10.249 | 13 | re-zeroed 150,000 lb |
| 2026-02-12 | 3M-2C | GRIND |   | 10.312 | 17 |   |
| 2026-02-12 | 3M-2D | GRIND |   | 10.312 | 14 |   |
| 2026-02-16 | 3M-2A | REMOVE | 2 TOP | 10.370 | 16 | end of campaign |
| 2026-02-16 | 3M-2B | REMOVE | 2 BOT | 10.368 | 17 | end of campaign |
| 2026-02-16 | 3M-2C | INSTALL | 2 TOP | 10.312 | 17 | re-zeroed 150,000 lb |
| 2026-02-16 | 3M-2D | INSTALL | 2 BOT | 10.312 | 14 | re-zeroed 150,000 lb |
| 2026-02-25 | 3M-3C | GRIND |   | 10.387 | 10 |   |
| 2026-02-25 | 3M-3D | GRIND |   | 10.387 | 10 |   |
| 2026-03-02 | 3M-3A | REMOVE | 3 TOP | 10.482 | 11 |   |
| 2026-03-02 | 3M-3B | REMOVE | 3 BOT | 10.480 | 13 |   |
| 2026-03-02 | 3M-3C | INSTALL | 3 TOP | 10.387 | 10 | re-zeroed 150,000 lb |
| 2026-03-02 | 3M-3D | INSTALL | 3 BOT | 10.387 | 10 | re-zeroed 150,000 lb |
| 2026-03-05 | 3M-4E | GRIND |   | 10.379 | 3 | bright finish |
| 2026-03-05 | 3M-4F | GRIND |   | 10.379 | 3 | bright finish |
| 2026-03-09 | 3M-4C | REMOVE | 4 TOP | 10.251 | 12 | end of campaign |
| 2026-03-09 | 3M-4D | REMOVE | 4 BOT | 10.249 | 13 | end of campaign |
| 2026-03-09 | 3M-4E | INSTALL | 4 TOP | 10.379 | 3 | re-zeroed 150,000 lb |
| 2026-03-09 | 3M-4F | INSTALL | 4 BOT | 10.379 | 3 | re-zeroed 150,000 lb |
| 2026-03-11 | 3M-1C | GRIND |   | 10.365 | 18 |   |
| 2026-03-11 | 3M-1D | GRIND |   | 10.364 | 16 |   |
| 2026-03-16 | 3M-1A | REMOVE | 1 TOP | 10.441 | 16 |   |
| 2026-03-16 | 3M-1B | REMOVE | 1 BOT | 10.440 | 19 |   |
| 2026-03-16 | 3M-1C | INSTALL | 1 TOP | 10.365 | 18 | re-zeroed 150,000 lb |
| 2026-03-16 | 3M-1D | INSTALL | 1 BOT | 10.364 | 16 | re-zeroed 150,000 lb |
| 2026-03-17 | 3M-2A | GRIND |   | 10.356 | 16 |   |
| 2026-03-17 | 3M-2B | GRIND |   | 10.355 | 17 |   |
| 2026-03-23 | 3M-2C | REMOVE | 2 TOP | 10.312 | 17 | wear |
| 2026-03-23 | 3M-2D | REMOVE | 2 BOT | 10.312 | 14 | wear |
| 2026-03-23 | 3M-2A | INSTALL | 2 TOP | 10.356 | 16 | re-zeroed 150,000 lb |
| 2026-03-23 | 3M-2B | INSTALL | 2 BOT | 10.355 | 17 | re-zeroed 150,000 lb |
| 2026-04-01 | 3M-4A | GRIND |   | 10.135 | 13 |   |

… (89 more rows in the original file)

## screw\_press\_tests\_3M.csv

[Open the file](inputs/screw_press_tests_3M.csv) · CSV table, 4 KB

| test\_date | stand | reading | force\_lb | screw\_position\_in | remarks |
|---|---|---|---|---|---|
| 2026-02-17 | 1 | 1 | 10000 | 0.01353 |   |
| 2026-02-17 | 1 | 2 | 25500 | 0.01098 |   |
| 2026-02-17 | 1 | 3 | 50500 | 0.00796 |   |
| 2026-02-17 | 1 | 4 | 75500 | 0.00563 |   |
| 2026-02-17 | 1 | 5 | 100000 | 0.00373 |   |
| 2026-02-17 | 1 | 6 | 125000 | 0.00176 |   |
| 2026-02-17 | 1 | 7 | 150000 | 0.00000 | zero |
| 2026-02-17 | 1 | 8 | 175000 | -0.00174 |   |
| 2026-02-17 | 1 | 9 | 200500 | -0.00366 |   |
| 2026-02-17 | 1 | 10 | 250000 | -0.00714 |   |
| 2026-02-17 | 1 | 11 | 299500 | -0.01066 |   |
| 2026-02-17 | 1 | 12 | 350500 | -0.01424 |   |
| 2026-02-17 | 1 | 13 | 400500 | -0.01785 |   |
| 2026-02-17 | 1 | 14 | 449500 | -0.02129 |   |
| 2026-02-17 | 2 | 1 | 9500 | 0.01393 |   |
| 2026-02-17 | 2 | 2 | 24500 | 0.01125 |   |
| 2026-02-17 | 2 | 3 | 49500 | 0.00825 |   |
| 2026-02-17 | 2 | 4 | 74500 | 0.00590 |   |
| 2026-02-17 | 2 | 5 | 100000 | 0.00377 |   |
| 2026-02-17 | 2 | 6 | 124500 | 0.00195 |   |
| 2026-02-17 | 2 | 7 | 150000 | 0.00000 | zero |
| 2026-02-17 | 2 | 8 | 174500 | -0.00175 |   |
| 2026-02-17 | 2 | 9 | 200000 | -0.00372 |   |
| 2026-02-17 | 2 | 10 | 250500 | -0.00731 |   |
| 2026-02-17 | 2 | 11 | 300000 | -0.01097 |   |
| 2026-02-17 | 2 | 12 | 350000 | -0.01457 |   |
| 2026-02-17 | 2 | 13 | 400000 | -0.01827 |   |
| 2026-02-17 | 2 | 14 | 449500 | -0.02184 |   |
| 2026-02-17 | 3 | 1 | 9500 | 0.01525 |   |
| 2026-02-17 | 3 | 2 | 25000 | 0.01240 |   |
| 2026-02-17 | 3 | 3 | 49500 | 0.00915 |   |
| 2026-02-17 | 3 | 4 | 75000 | 0.00653 |   |
| 2026-02-17 | 3 | 5 | 100000 | 0.00427 |   |
| 2026-02-17 | 3 | 6 | 125000 | 0.00208 |   |
| 2026-02-17 | 3 | 7 | 150000 | 0.00000 | zero |
| 2026-02-17 | 3 | 8 | 175000 | -0.00201 |   |
| 2026-02-17 | 3 | 9 | 200000 | -0.00417 |   |
| 2026-02-17 | 3 | 10 | 250500 | -0.00826 |   |
| 2026-02-17 | 3 | 11 | 300000 | -0.01232 |   |
| 2026-02-17 | 3 | 12 | 350000 | -0.01647 |   |
| 2026-02-17 | 3 | 13 | 400000 | -0.02057 |   |
| 2026-02-17 | 3 | 14 | 450000 | -0.02466 |   |
| 2026-02-17 | 4 | 1 | 10500 | 0.01407 |   |
| 2026-02-17 | 4 | 2 | 24500 | 0.01165 |   |
| 2026-02-17 | 4 | 3 | 50000 | 0.00837 |   |
| 2026-02-17 | 4 | 4 | 75500 | 0.00597 |   |
| 2026-02-17 | 4 | 5 | 100500 | 0.00382 |   |
| 2026-02-17 | 4 | 6 | 125500 | 0.00184 |   |
| 2026-02-17 | 4 | 7 | 150000 | 0.00000 | zero |
| 2026-02-17 | 4 | 8 | 174500 | -0.00192 |   |
| 2026-02-17 | 4 | 9 | 199500 | -0.00382 |   |
| 2026-02-17 | 4 | 10 | 250500 | -0.00759 |   |
| 2026-02-17 | 4 | 11 | 299500 | -0.01140 |   |
| 2026-02-17 | 4 | 12 | 350500 | -0.01521 |   |
| 2026-02-17 | 4 | 13 | 400500 | -0.01895 |   |
| 2026-07-07 | 1 | 1 | 9500 | 0.01357 |   |
| 2026-07-07 | 1 | 2 | 24500 | 0.01098 |   |
| 2026-07-07 | 1 | 3 | 50500 | 0.00784 |   |
| 2026-07-07 | 1 | 4 | 75000 | 0.00561 |   |

… (51 more rows in the original file)
