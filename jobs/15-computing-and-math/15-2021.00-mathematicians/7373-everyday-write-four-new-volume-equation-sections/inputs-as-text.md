# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Check\_Models\_S-05\_to\_S-08.xlsx

[Open the file](inputs/Check_Models_S-05_to_S-08.xlsx) · Excel workbook, 8 KB

**Sheet: Check models**

| Check models for S-05 to S-08 |   |   |   |   |   |
|---|---|---|---|---|---|
| Inside dimensions, inches. B. Green, Mar 6, 2026 |   |   |   |   |   |
| Model | Shape | What it is | Dimension | Value | Unit |
| CM-05 | S-05 | Oval skid tank, nominal 1,400 gal | 2a | 72 | in |
| CM-05 | S-05 |   | 2b | 48 | in |
| CM-05 | S-05 |   | L | 120 | in |
| CM-06 | S-06 | Nurse tank, 2:1 heads, nominal 1,000 gal water | D | 46 | in |
| CM-06 | S-06 |   | L | 124 | in |
| CM-06 | S-06 |   | c | 11.5 | in |
| CM-07 | S-07 | Pellet bin, outlet set toward one corner, about 415 cu ft | W | 96 | in |
| CM-07 | S-07 |   | B | 72 | in |
| CM-07 | S-07 |   | w | 24 | in |
| CM-07 | S-07 |   | b | 12 | in |
| CM-07 | S-07 |   | H1 | 48 | in |
| CM-07 | S-07 |   | H2 | 84 | in |
| CM-07 | S-07 |   | ex | 20 | in |
| CM-07 | S-07 |   | ey | 9 | in |
| CM-08A | S-08 | Same 2,000 gal shell as the S-02 check model, small fall | D | 64 | in |
| CM-08A | S-08 |   | L | 144 | in |
| CM-08A | S-08 |   | g | 24 | in |
| CM-08A | S-08 |   | tilt | 1.5 | deg |
| CM-08B | S-08 | Same tank, steep fall | D | 64 | in |
| CM-08B | S-08 |   | L | 144 | in |
| CM-08B | S-08 |   | g | 24 | in |
| CM-08B | S-08 |   | tilt | 4 | deg |

**Sheet: Levels**

| Levels for the check tables |   |   |
|---|---|---|
| Model | Row | h (in) |
| CM-05 | 1 | 3 |
| CM-05 | 2 | 12 |
| CM-05 | 3 | 24 |
| CM-05 | 4 | 36 |
| CM-05 | 5 | 45 |
| CM-06 | 1 | 4 |
| CM-06 | 2 | 11.5 |
| CM-06 | 3 | 23 |
| CM-06 | 4 | 36 |
| CM-06 | 5 | 42 |
| CM-07 | 1 | 6 |
| CM-07 | 2 | 24 |
| CM-07 | 3 | 48 |
| CM-07 | 4 | 90 |
| CM-07 | 5 | 132 |
| CM-08A | 1 | 0 |
| CM-08A | 2 | 2 |
| CM-08A | 3 | 16 |
| CM-08A | 4 | 32 |
| CM-08A | 5 | 48 |
| CM-08A | 6 | 63.5 |
| CM-08A | 7 | 64 |
| CM-08B | 1 | 0 |
| CM-08B | 2 | 4 |
| CM-08B | 3 | 16 |
| CM-08B | 4 | 32 |
| CM-08B | 5 | 48 |
| CM-08B | 6 | 63 |
| CM-08B | 7 | 64 |

**Sheet: Inverse checks**

| One stated volume per model |   |   |
|---|---|---|
| Model | V | Unit |
| CM-05 | 1000 | gal |
| CM-06 | 850 | gal |
| CM-07 | 50 | cu ft |
| CM-08A | 500 | gal |
| CM-08B | 500 | gal |

## ENG-MAN-014\_Volume\_Equations\_Manual\_Rev6.pdf

[Open the file](inputs/ENG-MAN-014_Volume_Equations_Manual_Rev6.pdf) · PDF, 480 KB

```
--- page 1 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
1
Coonewah Level & Gauge Co.
Tupelo, Mississippi
Volume Equations Manual
Level-to-volume relations for the LC-40 and LC-60 controllers
Document ENG-MAN-014    Revision 6    October 14, 2025
Revision history
Rev
Date
By
Change
1
Aug 22, 2016
P. Gomez
First issue. S-01 and S-02 for the LC-40.
2
Feb 6, 2018
P. Gomez
S-03 added.
3
Nov 19, 2019
P. Gomez
S-03 inverse changed to closed form. Check values recomputed.
4
May 4, 2022
O. Gonzales
Conventions gathered in Part A. Derivations added to all sections.
5
Jun 12, 2024
O. Gonzales
A.5 and A.7 revised for the LC-60 root finder.
6
Oct 14, 2025
O. Gonzales
S-04 added. A.9 rounding made uniform.
Contents
Section
Title
Product
Part A
Conventions
S-01
Vertical cylinder, flat bottom
Liquid
S-02
Horizontal cylinder, flat ends
Liquid
S-03
Vertical cylinder with conical bottom
Liquid
S-04
Sphere
Liquid

--- page 2 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
2
Part A. Conventions
A.1 Quantities
Every shape in this manual is described by the same four relations. The level ℎ is the height of the
product above the inside bottom of the vessel at the level probe, measured along the probe. 𝐻 is the
greatest level. 𝑉(ℎ) is the volume of product in the vessel at level ℎ. 𝑉′(ℎ) = 𝑑𝑉/𝑑ℎ is the rate,
which the controller uses to turn level resolution into volume resolution and to drive the inverse. 𝑉full is
the total inside volume.
With a vertical probe the rate equals the free surface area of the product.
A.2 Units
All formulas are free of units: put every length in one unit and the volume comes out in that unit cubed.
Angles inside formulas are in radians. Check values are given in inches, with volumes in US gallons (1 gal
= 231 in³) for liquid shapes and in cubic feet (1 ft³ = 1728 in³) for dry-product shapes.
A.3 Product surface
The surface is taken as flat and level for liquids and dry product alike. Heaped and drawn-down surfaces
are handled separately in ENG-MAN-017.
A.4 Range of validity
Formulas hold on the whole closed interval 0 ≤ℎ≤𝐻 and for every admissible value of the
parameters. Where different expressions apply on different parts of the interval, give each with its
interval and confirm that 𝑉 is continuous where they meet. If 𝑉(0) is not zero, or 𝑉(𝐻) is not 𝑉full,
say so and give the value.
A.5 Functions available in the controller
The LC-40 and LC-60 evaluate in double precision with +, −, × , ÷ , square root, cube root, sin, cos, tan,
acos, min and max, and can branch on a comparison. They cannot integrate. 𝑉 and 𝑉′ must therefore
be closed forms. Any function defined in an earlier section may be used again by its name and equation
number.
A.6 Indeterminate forms
If a formula becomes 0/0 at an admissible parameter value, give the limiting form and say when the
controller should use it.
A.7 Inverse
The inverse gives ℎ for a stated 𝑉. Give a closed form where there is one short enough to program
directly. Otherwise give the equation to be solved, an interval that contains exactly one root, the reason
it is the only one, and a starting value. Note any point where 𝑉′ = 0, because a plain Newton step fails
there. The controller’s root finder is Newton’s method with bisection as a fallback, so it needs the
bracket.

--- page 3 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
3
A.8 Layout of a shape section
Each shape has its own section, S-nn, with the figure and then seven headings in this order: Parameters,
Volume, Rate, Inverse, Derivation, Special cases, Check values. The derivation is short but complete
enough for a reader to verify the result line by line. Special cases lists the reductions to simpler shapes
and the values at full and half level.
A.9 Check values
Check values are computed for the check model at the listed levels and are used as the firmware
acceptance test. Levels are given to 0.001 in, gallons to 0.1 and rates in gallons per inch to 0.01. Cubic
feet are given to 0.01 and rates in cubic feet per inch to 0.001. Each section ends with one inverse check.
A.10 Equation numbers
Equations are numbered (nn.1), (nn.2) and so on within section S-nn. Equations are typeset with the
same symbols as the figure.

--- page 4 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
4
Part B. Shapes
S-01 Vertical cylinder, flat bottom
Figure 01. Vertical cylinder, flat bottom.
Parameters
Symbol
Meaning
Admissible range
𝐷= 2𝑅
inside diameter
12 to 360 in
𝐻
inside height
12 to 480 in
Volume
𝑉(ℎ) = 𝜋𝑅2ℎ,
0 ≤ℎ≤𝐻
(01.1)
Rate
𝑉′(ℎ) = 𝜋𝑅2
(01.2)
Inverse
ℎ=
𝑉
𝜋𝑅2,
0 ≤𝑉≤𝜋𝑅2𝐻
(01.3)
Derivation
Every horizontal section is a disk of area 𝜋𝑅2. Integrating the section area from 0 to ℎ gives (01.1).
Special cases
𝑉full = 𝜋𝑅2𝐻, and half level gives half volume.

--- page 5 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
5
Check values
Model: 𝐷 = 96 in, 𝐻 = 120 in.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
0.000
0.0
31.33
24.000
752.0
31.33
48.000
1,504.0
31.33
96.000
3,008.1
31.33
120.000
3,760.1
31.33
Inverse check: 𝑉 = 2,000.0 gal gives ℎ = 63.828 in.

--- page 6 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
6
S-02 Horizontal cylinder, flat ends
Figure 02. Horizontal cylinder, flat ends.
Parameters
Symbol
Meaning
Admissible range
𝐷= 2𝑅
inside diameter
24 to 144 in
𝐿
inside length
24 to 720 in
The greatest level is 𝐻= 𝐷.
Volume
The area of a circular segment of height 𝑦 in a circle of radius 𝑅 is used throughout this manual, so it
has its own name:
Seg(𝑦; 𝑅) = 𝑅2 arccos (𝑅−𝑦
𝑅
) −(𝑅−𝑦)√2𝑅𝑦−𝑦2,
0 ≤𝑦≤2𝑅
(02.1)
The volume is
𝑉(ℎ) = 𝐿Seg(ℎ; 𝑅),
0 ≤ℎ≤𝐷
(02.2)
Rate
𝑉′(ℎ) = 2𝐿√2𝑅ℎ−ℎ2
(02.3)
Inverse
There is no closed form. Let 𝜑 be the angle at the center subtended by the surface, 0 ≤𝜑≤2𝜋. Solve
𝜑−sin 𝜑= 2𝑉
𝑅2𝐿
(02.4)
and then
ℎ= 𝑅(1 −cos 𝜑
2 )
(02.5)

--- page 7 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
7
The left side of (02.4) has derivative 1 −cos 𝜑, which is positive inside (0, 2𝜋), so it rises from 0 to
2𝜋 and there is exactly one root for each 0 ≤𝑉≤𝜋𝑅2𝐿. The derivative is zero at both ends, so keep
the bracket [0, 2𝜋] and start from 𝜑= 𝜋.
Derivation
At height 𝑦 the circle has width 2√𝑅2 −(𝑅−𝑦)
2 = 2√2𝑅𝑦−𝑦2. The sector of angle
𝜑= 2 arccos ( (𝑅−ℎ)/𝑅) has area 1
2𝑅2𝜑. Removing the triangle with base 2√2𝑅ℎ−ℎ2 and
height 𝑅−ℎ leaves (02.1). For ℎ> 𝑅 the height of the triangle is negative and its area is added, so the
one formula covers both halves. Multiplying by 𝐿 gives (02.2). Differentiating (02.1) gives back the width
of the circle, and hence (02.3).
Special cases
𝑉full = 𝜋𝑅2𝐿. At ℎ= 𝑅 the vessel is half full. By symmetry 𝑉(𝐷−ℎ) = 𝑉full −𝑉(ℎ). 𝑉′ = 0
at ℎ= 0 and ℎ= 𝐷.
Check values
Model: 𝐷 = 64 in, 𝐿 = 144 in.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
4.000
52.2
19.31
16.000
392.1
34.55
32.000
1,002.7
39.90
48.000
1,613.3
34.55
60.000
1,953.2
19.31
Inverse check: 𝑉 = 500.0 gal gives ℎ = 19.036 in.

--- page 8 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
8
S-03 Vertical cylinder with conical bottom
Figure 03. Vertical cylinder on a concentric conical bottom with a flat outlet.
Parameters
Symbol
Meaning
Admissible range
𝐷= 2𝑅
inside diameter of the shell
24 to 168 in
𝑑= 2𝑟0
outlet diameter
0 ≤𝑑≤𝐷
𝐻𝑐
height of the cone, outlet to shell
6 to 120 in
𝐻
total inside height
𝐻≥𝐻𝑐, to 360 in
Volume
The radius at level ℎ in the cone is
𝑟(ℎ) = 𝑟0 + (𝑅−𝑟0) ℎ
𝐻𝑐
(03.1)
and
𝑉(ℎ) =
{ 𝜋ℎ
3 (𝑟0
2 + 𝑟0𝑟+ 𝑟2),
0 ≤ℎ≤𝐻𝑐
𝑉𝑐+ 𝜋𝑅2(ℎ−𝐻𝑐),
𝐻𝑐≤ℎ≤𝐻
(03.2)
where 𝑟= 𝑟(ℎ) and
𝑉𝑐= 𝜋𝐻𝑐
3
(𝑟0
2 + 𝑟0𝑅+ 𝑅2)
(03.3)
At ℎ= 𝐻𝑐 we have 𝑟= 𝑅 and both expressions equal 𝑉𝑐.

--- page 9 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
9
Rate
𝑉′(ℎ) =
{ 𝜋𝑟(ℎ)2,
0 ≤ℎ≤𝐻𝑐
𝜋𝑅2,
𝐻𝑐≤ℎ≤𝐻
(03.4)
Inverse
For 𝑉≥𝑉𝑐,
ℎ= 𝐻𝑐+ 𝑉−𝑉𝑐
𝜋𝑅2
(03.5)
For 𝑉< 𝑉𝑐 and 𝑟0 < 𝑅,
ℎ=
𝐻𝑐
𝑅−𝑟0
[(𝑟0
3 +
3(𝑅−𝑟0)𝑉
𝜋𝐻𝑐
)
1/3
−𝑟0
]
(03.6)
When 𝑟0 = 𝑅, (03.6) is 0/0. The vessel is then a plain cylinder: use (01.3).
Derivation
The section at height 𝑧 in the cone is a disk of radius 𝑟(𝑧), and 𝑑𝑧=
𝐻𝑐
𝑅−𝑟0 𝑑𝑟. Integrating 𝜋𝑟2
gives
∫0
ℎ𝜋𝑟(𝑧)2 𝑑𝑧=
𝜋𝐻𝑐
3(𝑅−𝑟0)
(𝑟3 −𝑟0
3)
(03.7)
Since 𝐻𝑐(𝑟−𝑟0) = (𝑅−𝑟0)ℎ, factoring 𝑟3 −𝑟0
3 removes the denominator and gives the first
line of (03.2), which is also correct when 𝑟0 = 𝑅. Solving (03.7) for 𝑟, and then (03.1) for ℎ, gives (03.6).
Above the cone the section is constant.
Special cases
𝑉full = 𝑉𝑐+ 𝜋𝑅2(𝐻−𝐻𝑐). With 𝑑= 0 the cone is pointed, 𝑉= 𝜋𝑟2ℎ/3 in the cone, and
𝑉′(0) = 0. With 𝑑= 𝐷 the shape is S-01. Half level has no simpler form.

--- page 10 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
10
Check values
Model: 𝐷 = 90 in, 𝑑 = 8 in, 𝐻𝑐 = 36 in, 𝐻 = 120 in.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
6.000
4.8
1.60
18.000
58.3
8.16
36.000
362.5
27.54
72.000
1,353.9
27.54
120.000
2,675.8
27.54
Inverse check: 𝑉 = 200.0 gal gives ℎ = 28.902 in.

--- page 11 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
11
S-04 Sphere
Figure 04. Sphere.
Parameters
Symbol
Meaning
Admissible range
𝐷= 2𝑅
inside diameter
24 to 240 in
The greatest level is 𝐻= 𝐷.
Volume
𝑉(ℎ) = 𝜋ℎ2(3𝑅−ℎ)
3
,
0 ≤ℎ≤𝐷
(04.1)
Rate
𝑉′(ℎ) = 𝜋ℎ(2𝑅−ℎ)
(04.2)
Inverse
With 𝑣= 𝑉/𝑉full, 0 ≤𝑣≤1,
ℎ= 𝑅[1 + 2 cos (2𝜋−arccos (1 −2𝑣)
3
)]
(04.3)
Derivation
The section at height 𝑦 is a disk of radius √2𝑅𝑦−𝑦2 and area 𝜋(2𝑅𝑦−𝑦2), which is (04.2).
Integrating from 0 to ℎ gives (04.1). For the inverse put ℎ= 𝑅(1 + 𝑧), −1 ≤𝑧≤1. Then (04.1)
becomes 𝑧3 −3𝑧= 2 −4𝑣, and the substitution 𝑧= 2 cos 𝜓 turns it into cos 3𝜓= 1 −2𝑣. The
root with −1 ≤𝑧≤1 has 𝜋≤3𝜓≤2𝜋, so 3𝜓= 2𝜋−arccos (1 −2𝑣).
Special cases
𝑉full = 4
3𝜋𝑅3. At ℎ= 𝑅 the vessel is half full. By symmetry 𝑉(𝐷−ℎ) = 𝑉full −𝑉(ℎ). 𝑉′ = 0
at ℎ= 0 and ℎ= 𝐷.

--- page 12 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 6
12
Check values
Model: 𝐷 = 72 in.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
6.000
16.6
5.39
18.000
132.2
13.22
36.000
423.0
17.63
54.000
713.8
13.22
66.000
829.4
5.39
Inverse check: 𝑉 = 250.0 gal gives ℎ = 25.921 in.
```

## Shape\_Sheets\_SS-05\_to\_SS-08.pdf

[Open the file](inputs/Shape_Sheets_SS-05_to_SS-08.pdf) · PDF, 276 KB

```
--- page 1 of 4 ---
S-05   Horizontal elliptical cylinder, flat ends
Symbol
Dimension
Allowed range
2a
Inside width of the section
24 to 102 in
2b
Inside height of the section
24 to 84 in
a / b
Width to height ratio
0.5 to 2.5
L
Inside length
24 to 480 in
h
Level from inside bottom
0 to 2b
Notes
1. Liquid. Truck and skid tanks, plus the older oval fuel tanks.
2. True ellipse, axes horizontal and vertical. Can be wider than tall or
taller than wide.
3. Flat heads. Probe vertical.
Coonewah Level & Gauge Co.
Shape sheet SS-05
Rev A
Drawn B. Green Feb 26, 2026
Checked A. Yang Mar 6, 2026
Not to scale
Sheet 1 of 4

--- page 2 of 4 ---
S-06   Horizontal cylinder, ellipsoidal heads
Symbol
Dimension
Allowed range
D = 2R
Inside diameter
24 to 144 in
L
Straight length, tangent to tangent
12 to 720 in
c
Inside depth of each head from the tangent line
0 to R
h
Level from inside bottom
0 to D
Notes
1. Liquid. Nurse tanks and small pressure vessels.
2. Heads are half ellipsoids: circular at the tangent line (radius R),
depth c on the axis. Both heads are the same.
3. Standard 2:1 head is c = D/4. Some imports are shallower, so keep
c as its own input.
4. Any straight flange on the head is counted in L. Probe vertical.
Coonewah Level & Gauge Co.
Shape sheet SS-06
Rev A
Drawn B. Green Feb 26, 2026
Checked A. Yang Mar 6, 2026
Not to scale
Sheet 2 of 4

--- page 3 of 4 ---
S-07   Rectangular bin, off-center rectangular hopper
Symbol
Dimension
Allowed range
W, B
Inside plan of the bin
24 to 240 in each
w, b
Inside plan of the outlet
6 in min; w ≤ W, b ≤ B
H1
Hopper height
12 to 144 in
H2
Straight wall height above the hopper
0 to 360 in
ex
Outlet center from bin center, along W
|ex| ≤ (W − w)/2
ey
Outlet center from bin center, along B
|ey| ≤ (B − b)/2
h
Level from outlet plane
0 to H1 + H2
Notes
1. Dry product (feed, pellets, litter). Check values in cubic feet.
2. Four flat hopper walls from the outlet edges to the bottom of the
straight walls. Outlet sides are parallel to the bin sides.
3. Some have one or both pairs of hopper walls straight (w = W or b =
B).
4. Outlet is a slide gate. Measure from the top of the gate.
Coonewah Level & Gauge Co.
Shape sheet SS-07
Rev A
Drawn B. Green Mar 4, 2026
Checked A. Yang Mar 6, 2026
Not to scale
Sheet 3 of 4

--- page 4 of 4 ---
S-08   Tilted horizontal cylinder, flat ends
Symbol
Dimension
Allowed range
D = 2R
Inside diameter
48 to 120 in
L
Inside length
96 to 480 in, L/D ≤ 8
θ
Tilt of the axis from horizontal
0.00° to 5.00°, set in
0.05° steps
g
Probe position along the shell, from the low
end
0 to L
h
Level at the probe, square to the shell, from
shell bottom
0 to D
Notes
1. Liquid. Farm and yard tanks set with a fall to the drain end.
2. Heads are flat and square to the shell. Probe is mounted square to
the shell, so it leans with the tank.
3. θ = 0.00° is allowed and is the factory setting.
4. Installer enters θ in degrees. g is always taken from the LOW end.
5. With the probe reading 0 there can still be product in the low end,
and with it reading D there can still be air space at the high end.
The controller will show whatever the volume formula gives.
Coonewah Level & Gauge Co.
Shape sheet SS-08
Rev A
Drawn B. Green Mar 4, 2026
Checked A. Yang Mar 6, 2026
Not to scale
Sheet 4 of 4
```

## fig\_S-05.png

[Open the file](inputs/fig_S-05.png) · picture, 32 KB

Picture, 1167 x 480 pixels (32 KB).

## fig\_S-06.png

[Open the file](inputs/fig_S-06.png) · picture, 46 KB

Picture, 1260 x 443 pixels (46 KB).

## fig\_S-07.png

[Open the file](inputs/fig_S-07.png) · picture, 61 KB

Picture, 1446 x 605 pixels (61 KB).

## fig\_S-08.png

[Open the file](inputs/fig_S-08.png) · picture, 78 KB

Picture, 1353 x 512 pixels (78 KB).
