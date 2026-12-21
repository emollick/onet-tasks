# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-MAN-014\_Rev7\_Sections\_S-05\_to\_S-08.pdf

[Open the file](output/ENG-MAN-014_Rev7_Sections_S-05_to_S-08.pdf) · PDF, 1.0 MB

```
--- page 1 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
13
S-05 Horizontal elliptical cylinder, flat ends
Figure 05. Horizontal elliptical cylinder, flat ends.
Parameters
Symbol
Meaning
Admissible range
2𝑎
inside width of the section
24 to 102 in
2𝑏
inside height of the section
24 to 84 in
𝑎/𝑏
width to height ratio
0.5 to 2.5
𝐿
inside length
24 to 480 in
The greatest level is 𝐻= 2𝑏. The section is a true ellipse with its axes horizontal and vertical. It may be
wider than tall or taller than wide, and the same formulas apply.
Volume
With Seg from (02.1), called with 𝑏 in place of 𝑅,
𝑉(ℎ) = 𝑎
𝑏𝐿Seg(ℎ; 𝑏),
0 ≤ℎ≤2𝑏
(05.1)
Rate
𝑉′(ℎ) = 2𝑎𝐿
𝑏
√2𝑏ℎ−ℎ2
(05.2)
Inverse
There is no closed form. Use the method of S-02 with a new right side. Solve
𝜑−sin 𝜑= 2𝑉
𝑎𝑏𝐿
(05.3)
for 0 ≤𝜑≤2𝜋, and then
ℎ= 𝑏(1 −cos 𝜑
2 )
(05.4)

--- page 2 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
14
The left side of (05.3) has derivative 1 −cos 𝜑, which is positive inside (0, 2𝜋), so it rises from 0 to
2𝜋 and there is exactly one root for each 0 ≤𝑉≤𝜋𝑎𝑏𝐿. The derivative is zero at both ends, so keep
the bracket [0, 2𝜋] and start from 𝜑= 𝜋. For 𝑉= 0 and 𝑉= 𝜋𝑎𝑏𝐿 return ℎ= 0 and ℎ= 2𝑏
without iterating.
Derivation
At height 𝑦 the ellipse has width 2𝑎√1 −(𝑏−𝑦)2/𝑏2 = 𝑎
𝑏⋅2√2𝑏𝑦−𝑦2. This is 𝑎/𝑏 times the
width at the same height of a circle of radius 𝑏. Integrating from 0 to ℎ, the area below the surface is
𝑎
𝑏Seg(ℎ; 𝑏), and multiplying by 𝐿 gives (05.1). The derivative of Seg(ℎ; 𝑏) is the width of the circle,
2√2𝑏ℎ−ℎ2, which gives (05.2).
For the inverse let 𝜑 be the angle subtended by the surface at the center of that circle, so
𝑏−ℎ= 𝑏cos(𝜑/2), which is (05.4). Then Seg(ℎ; 𝑏) = 1
2𝑏2(𝜑−sin 𝜑), and (05.1) becomes
(05.3). Because the ellipse is stretched sideways, 𝜑 is not the angle seen in the ellipse itself.
Special cases
𝑉full = 𝜋𝑎𝑏𝐿. At ℎ= 𝑏 the vessel is half full and the rate has its greatest value, 2𝑎𝐿. By symmetry
𝑉(2𝑏−ℎ) = 𝑉full −𝑉(ℎ). 𝑉′ = 0 at ℎ= 0 and ℎ= 2𝑏. With 𝑎= 𝑏 the shape is S-02 with
𝑅= 𝑏.
Check values
Model: 2𝑎 = 72 in, 2𝑏 = 48 in, 𝐿 = 120 in.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
3.000
36.7
18.11
12.000
275.7
32.39
24.000
705.0
37.40
36.000
1,134.4
32.39
45.000
1,373.4
18.11
Inverse check: 𝑉 = 1,000.0 gal gives ℎ = 32.040 in.

--- page 3 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
15
S-06 Horizontal cylinder, ellipsoidal heads
Figure 06. Horizontal cylinder with two equal ellipsoidal heads.
Parameters
Symbol
Meaning
Admissible range
𝐷= 2𝑅
inside diameter
24 to 144 in
𝐿
straight length, tangent to tangent
12 to 720 in
𝑐
inside depth of each head from the tangent line
0 ≤𝑐≤𝑅
The greatest level is 𝐻= 𝐷. Each head is half an ellipsoid, circular at the tangent line and of depth 𝑐 on
the axis. Count any straight flange in 𝐿. The standard 2:1 head has 𝑐= 𝐷/4, but 𝑐 is always entered as
its own value.
Volume
With Seg from (02.1),
𝑉(ℎ) = 𝐿Seg(ℎ; 𝑅) + 𝜋𝑐ℎ2(3𝑅−ℎ)
3𝑅
,
0 ≤ℎ≤𝐷
(06.1)
The first term is the straight shell and the second is both heads together.
Rate
𝑉′(ℎ) = 2𝐿√2𝑅ℎ−ℎ2 + 𝜋𝑐ℎ(2𝑅−ℎ)
𝑅
(06.2)
Inverse
There is no closed form. For 0 < 𝑉< 𝑉full solve
𝐿Seg(ℎ; 𝑅) + 𝜋𝑐ℎ2(3𝑅−ℎ)
3𝑅
= 𝑉
(06.3)
for ℎ in the bracket [0, 𝐷], starting from ℎ= 𝑅. The left side rises from 0 at ℎ= 0 to 𝑉full at ℎ= 𝐷,
and its derivative (06.2) is positive inside (0, 𝐷), so there is exactly one root.

--- page 4 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
16
𝑉′ = 0 at ℎ= 0 and ℎ= 𝐷, and a Newton step fails there. For 𝑉= 0 and 𝑉= 𝑉full return ℎ= 0
and ℎ= 𝐷 without iterating. For every other 𝑉 the start ℎ= 𝑅 is safe. The derivative of (06.2), given
in (06.4), is positive below 𝑅 and negative above it, so Newton steps from 𝑅 approach the root from
one side and do not reach the ends.
𝑉″(ℎ) = 2(𝑅−ℎ)[
𝐿
√2𝑅ℎ−ℎ2 + 𝜋𝑐
𝑅
]
(06.4)
Derivation
The shell between the tangent lines is S-02 and gives the first term. Put the two heads together to make
one ellipsoid with half-axes 𝑅, 𝑅 and 𝑐. A level plane at height 𝑦 lies 𝑅−𝑦 from the axis. It cuts the
ellipsoid in an ellipse with half-axes √2𝑅𝑦−𝑦2 across the tank and 𝑐
𝑅√2𝑅𝑦−𝑦2 along it, of area
𝜋𝑐
𝑅(2𝑅𝑦−𝑦2)
(06.5)
This is 𝑐/𝑅 times the section (04.2) of a sphere of radius 𝑅. Integrating from 0 to ℎ therefore gives 𝑐/𝑅
times (04.1), which is the second term of (06.1). Adding (02.3) and (06.5) at 𝑦= ℎ gives (06.2).
Special cases
𝑉full = 𝜋𝑅2𝐿+ 4
3𝜋𝑅2𝑐. At ℎ= 𝑅 the vessel is half full. By symmetry 𝑉(𝐷−ℎ) = 𝑉full −𝑉(ℎ).
With 𝑐= 0 the heads are flat and the shape is S-02. With 𝑐= 𝑅 the heads are hemispheres and 𝑉 is
(02.2) plus (04.1). With 2:1 heads, 𝑐= 𝑅/2, the head term is 𝜋ℎ2(3𝑅−ℎ)/6. None of these needs
its own branch.
Check values
Model: 𝐷 = 46 in, 𝐿 = 124 in, 𝑐 = 11.5 in.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
4.000
40.2
15.06
11.500
191.6
24.08
23.000
501.2
28.29
36.000
846.0
22.82
42.000
962.3
15.06
Inverse check: 𝑉 = 850.0 gal gives ℎ = 36.177 in.

--- page 5 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
17
S-07 Rectangular bin, off-center rectangular hopper
Figure 07. Rectangular bin on an off-center rectangular hopper.
Parameters
Symbol
Meaning
Admissible range
𝑊, 𝐵
inside plan of the bin
24 to 240 in each
𝑤, 𝑏
inside plan of the outlet, along 𝑊 and 𝐵
at least 6 in, 𝑤≤𝑊, 𝑏≤𝐵
𝐻1
height of the hopper
12 to 144 in
𝐻2
height of the straight walls above the hopper
0 to 360 in
𝑒𝑥
outlet center from bin center, along 𝑊
|𝑒𝑥| ≤(𝑊−𝑤)/2
𝑒𝑦
outlet center from bin center, along 𝐵
|𝑒𝑦| ≤(𝐵−𝑏)/2
The greatest level is 𝐻= 𝐻1 + 𝐻2. The level is measured from the outlet plane, which is the top of
the slide gate. 𝑒𝑥 and 𝑒𝑦 do not appear in any formula below, because moving the outlet sideways does
not change the volume.
Volume
The level section in the hopper is a rectangle with sides
𝑝(ℎ) = 𝑤+ (𝑊−𝑤) ℎ
𝐻1
,
𝑞(ℎ) = 𝑏+ (𝐵−𝑏) ℎ
𝐻1
(07.1)
and
𝑉(ℎ) =
{ ℎ
6(2𝑤𝑏+ 𝑤𝑞+ 𝑏𝑝+ 2𝑝𝑞),
0 ≤ℎ≤𝐻1
𝑉1 + 𝑊𝐵(ℎ−𝐻1),
𝐻1 ≤ℎ≤𝐻
(07.2)

--- page 6 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
18
where 𝑝= 𝑝(ℎ), 𝑞= 𝑞(ℎ) and 𝑉1 is the volume of the hopper,
𝑉1 = 𝐻1
6 (2𝑤𝑏+ 𝑤𝐵+ 𝑏𝑊+ 2𝑊𝐵)
(07.3)
At ℎ= 𝐻1 we have 𝑝= 𝑊 and 𝑞= 𝐵, and both expressions equal 𝑉1.
Rate
𝑉′(ℎ) =
{ 𝑝(ℎ) 𝑞(ℎ),
0 ≤ℎ≤𝐻1
𝑊𝐵,
𝐻1 ≤ℎ≤𝐻
(07.4)
Both expressions equal 𝑊𝐵 at ℎ= 𝐻1.
Inverse
For 𝑉≥𝑉1,
ℎ= 𝐻1 + 𝑉−𝑉1
𝑊𝐵
(07.5)
For 𝑉< 𝑉1 solve the cubic
𝑤𝑏ℎ+ 𝑤(𝐵−𝑏) + 𝑏(𝑊−𝑤)
2𝐻1
ℎ2 + (𝑊−𝑤)(𝐵−𝑏)
3𝐻1
2
ℎ3 = 𝑉
(07.6)
for ℎ in the bracket [0, 𝐻1], starting from ℎ= 𝐻1. The left side is the first line of (07.2) multiplied out.
It rises from 0 to 𝑉1, and its derivative 𝑝(ℎ) 𝑞(ℎ) is never less than 𝑤𝑏, so there is exactly one root
and 𝑉′ is never zero. No coefficient is negative, so the slope does not decrease with ℎ, and Newton
steps from 𝐻1 come down to the root from above.
The solution holds as it stands when 𝑤= 𝑊 or 𝑏= 𝐵. The cubic formula is not given, because it would
need separate branches for the sign of its discriminant and for 𝑤= 𝑊 or 𝑏= 𝐵.
Derivation
The hopper walls are flat, and the outlet sides are parallel to the bin sides. At height 𝑧 in the hopper
each wall has therefore moved the fraction 𝑧/𝐻1 of the way from its outlet edge to the bin wall. The
section is a rectangle whose sides grow linearly from 𝑤 to 𝑊 and from 𝑏 to 𝐵, as in (07.1). The offsets
𝑒𝑥 and 𝑒𝑦 fix where the rectangle lies but not its size. Hence 𝑉′ = 𝑝𝑞. For the volume up to level ℎ
write 𝑝(𝑧) = 𝑤+ (𝑝−𝑤)𝑧/ℎ and 𝑞(𝑧) = 𝑏+ (𝑞−𝑏)𝑧/ℎ, where 𝑝 and 𝑞 are the sides at ℎ.
Then
∫0
ℎ𝑝(𝑧) 𝑞(𝑧) 𝑑𝑧= ℎ[𝑤𝑏+ 1
2𝑤(𝑞−𝑏) + 1
2𝑏(𝑝−𝑤) + 1
3(𝑝−𝑤)(𝑞−𝑏)]
(07.7)
Collecting terms gives 𝑤𝑏 and 𝑝𝑞 the coefficient 1
3 and 𝑤𝑞 and 𝑏𝑝 the coefficient 1
6, which is the first
line of (07.2). Putting 𝑝−𝑤= (𝑊−𝑤)ℎ/𝐻1 and 𝑞−𝑏= (𝐵−𝑏)ℎ/𝐻1 into (07.7) gives (07.6).
Above the hopper the section is constant.
Special cases
𝑉full = 𝑉1 + 𝑊𝐵𝐻2. Half level has no simpler form. 𝑉′(0) = 𝑤𝑏, which is not zero. With 𝐻2 = 0
the vessel is the hopper alone and 𝑉full = 𝑉1. With 𝑤= 𝑊 two walls are straight and

--- page 7 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
19
𝑉= 1
2𝑊ℎ(𝑏+ 𝑞) in the hopper. With 𝑏= 𝐵 likewise 𝑉= 1
2𝐵ℎ(𝑤+ 𝑝). With both, the vessel is a
plain rectangular bin and 𝑉= 𝑊𝐵ℎ. None of these needs its own branch.
The frustum formula ℎ
3(𝐴0 + √𝐴0𝐴+ 𝐴), with 𝐴0 = 𝑤𝑏 and 𝐴= 𝑝𝑞, is correct only when
𝑤/𝑊= 𝑏/𝐵. Do not use it here.
Check values
Model: 𝑊 = 96 in, 𝐵 = 72 in, 𝑤 = 24 in, 𝑏 = 12 in, 𝐻1 = 48 in, 𝐻2 = 84 in, 𝑒𝑥 = 20 in, 𝑒𝑦 = 9 in.
ℎ (in)
𝑉 (ft³)
𝑉′ (ft³/in)
6.000
1.58
0.372
24.000
17.00
1.458
48.000
80.00
4.000
90.000
248.00
4.000
132.000
416.00
4.000
Inverse check: 𝑉 = 50.00 ft³ gives ℎ = 39.315 in.

--- page 8 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
20
S-08 Tilted horizontal cylinder, flat ends
Figure 08. Horizontal cylinder tilted by 𝜃, with the probe square to the shell.
Parameters
Symbol
Meaning
Admissible range
𝐷= 2𝑅
inside diameter
48 to 120 in
𝐿
inside length
96 to 480 in, and 𝐿/𝐷≤8
𝜃
tilt of the axis from horizontal
0.00° to 5.00° in steps of 0.05°
𝑔
probe position, from the low end
0 ≤𝑔≤𝐿
The greatest level is 𝐻= 𝐷. The probe leans with the tank, so ℎ is measured square to the shell and
not vertically, and 𝑔 is measured along the shell. 𝜃 is entered in degrees. Multiply it by 𝜋/180 before
taking the tangent.
Volume
Zero tilt. When 𝜃= 0, which is the factory setting, use
𝑉(ℎ) = 𝐿Seg(ℎ; 𝑅),
0 ≤ℎ≤𝐷
(08.1)
with Seg from (02.1). The formulas for a tilted tank are 0/0 at 𝜃= 0, and (08.1) is their limit. Test the
setting before dividing by tan 𝜃: below 0.025°, half of one step, use (08.1), and otherwise use (08.4) or
(08.6).
Tilted. For every setting from 0.05° to 5.00° let 𝑡= tan 𝜃. The depths at the low end and the high end,
measured square to the shell, are
𝑦1 = ℎ+ 𝑔𝑡,
𝑦2 = ℎ−(𝐿−𝑔)𝑡
(08.2)
𝑦1 can be more than 𝐷 and 𝑦2 can be negative. The formulas below use the integral of the segment
area, named in the same way as Seg:
Wedge(𝑦; 𝑅) = 𝑅2𝑠−𝑠3
3 −𝑅2(𝑅−𝑦) arccos(𝑅−𝑦
𝑅
),
0 ≤𝑦≤2𝑅
(08.3)

--- page 9 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
21
where 𝑠= √2𝑅𝑦−𝑦2. Its end values are Wedge(0; 𝑅) = 0 and Wedge(𝐷; 𝑅) = 𝜋𝑅3. The
volume is
𝑉(ℎ) = 1
𝑡
{ Wedge(𝑦1; 𝑅),
0 ≤ℎ≤(𝐿−𝑔)𝑡
Wedge(𝑦1; 𝑅) −Wedge(𝑦2; 𝑅),
(𝐿−𝑔)𝑡≤ℎ≤𝐷−𝑔𝑡
𝜋𝑅3 + 𝜋𝑅2(𝑦1 −𝐷) −Wedge(𝑦2; 𝑅),
𝐷−𝑔𝑡≤ℎ≤𝐷
(08.4)
In the first line the high end is dry, in the second the surface reaches both ends, and in the third the low
end is full to the top. The intervals always come in this order, because 𝐿𝑡≤8𝐷tan 5° < 0.70𝐷,
which is less than 𝐷. Where the first two lines meet, 𝑦2 = 0 and Wedge(𝑦2; 𝑅) = 0. Where the last
two meet, 𝑦1 = 𝐷 and Wedge(𝑦1; 𝑅) = 𝜋𝑅3. 𝑉 is therefore continuous.
The three lines of (08.4) can be coded as one, with no further branch. Limit the two depths to the tank,
𝑢1 = min(𝑦1, 𝐷),
𝑢2 = max(𝑦2, 0)
(08.5)
and then for every level 0 ≤ℎ≤𝐷
𝑉(ℎ) =
Wedge(𝑢1; 𝑅) −Wedge(𝑢2; 𝑅) + 𝜋𝑅2(𝑦1 −𝑢1)
𝑡
(08.6)
End values. In a tilted tank 𝑉(0) is in general not zero and 𝑉(𝐷) is in general not 𝑉full:
𝑉(0) = Wedge(𝑔𝑡; 𝑅)
𝑡
,
𝑉(𝐷) = 𝜋𝑅2𝐿−Wedge((𝐿−𝑔)𝑡; 𝑅)
𝑡
(08.7)
𝑉(0) is product lying in the low end below the probe, and 𝑉full −𝑉(𝐷) is air space at the high end.
The controller shows 𝑉(0) when the probe reads 0, even if the tank holds less, and 𝑉(𝐷) when the
probe reads 𝐷, even if it holds more. 𝑉(0) = 0 only when 𝑔= 0, and 𝑉(𝐷) = 𝑉full only when
𝑔= 𝐿.
Rate
When 𝜃= 0, with the same test as for the volume,
𝑉′(ℎ) = 2𝐿√2𝑅ℎ−ℎ2
(08.8)
Otherwise, with 𝑦1 and 𝑦2 from (08.2),
𝑉′(ℎ) = 1
𝑡
{ Seg(𝑦1; 𝑅),
0 ≤ℎ≤(𝐿−𝑔)𝑡
Seg(𝑦1; 𝑅) −Seg(𝑦2; 𝑅),
(𝐿−𝑔)𝑡≤ℎ≤𝐷−𝑔𝑡
𝜋𝑅2 −Seg(𝑦2; 𝑅),
𝐷−𝑔𝑡≤ℎ≤𝐷
(08.9)
or in one line, with 𝑢1 and 𝑢2 from (08.5),
𝑉′(ℎ) = Seg(𝑢1; 𝑅) −Seg(𝑢2; 𝑅)
𝑡
(08.10)
The rate is continuous where the lines meet. It is not the free surface area, because the probe is not
vertical. It is cos 𝜃 times that area.

--- page 10 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
22
Inverse
When 𝜃= 0, use (02.4) and (02.5). Otherwise there is no closed form. Compute 𝑉(0) and 𝑉(𝐷) from
(08.7) and take the first line that applies:
1. If 𝑉≤𝑉(0), return ℎ= 0.
2. If 𝑉≥𝑉(𝐷), return ℎ= 𝐷.
3. If 𝑉(0) < 𝑉< 𝑉(𝐷), solve 𝑉(ℎ) = 𝑉 with (08.4) or (08.6) for ℎ in the bracket [0, 𝐷], starting
from
ℎ0 = 𝑅+ (𝐿
2 −𝑔)𝑡
(08.11)
Below 𝑉(0) and above 𝑉(𝐷) no level gives the stated volume and the bracket contains no root, so
lines 1 and 2 must come first.
In line 3 there is exactly one root. For 0 < ℎ< 𝐷 we have 𝑦1 > 0, 𝑦2 < 𝐷 and 𝑦1 > 𝑦2, and Seg
increases with depth, so (08.10) is positive. 𝑉′(0) = 0 only when 𝑔= 0 and 𝑉′(𝐷) = 0 only when
𝑔= 𝐿, and a Newton step fails at those points. From ℎ0 it does not reach them. The tank is exactly half
full at ℎ0, which always lies inside (0, 𝐷). 𝑉′ does not decrease below ℎ0 and does not increase above
it, so Newton steps from ℎ0 approach the root from one side.
Derivation
Measure 𝑥 along the shell from the low end, and 𝑦 square to the shell from its bottom. The product
surface is level and the shell rises at angle 𝜃, so the depth falls by 𝑡= tan 𝜃 for each unit of 𝑥. It equals
ℎ at the probe, 𝑥= 𝑔. Hence
𝑦(𝑥) = ℎ+ (𝑔−𝑥)𝑡
(08.12)
with 𝑦(0) = 𝑦1 and 𝑦(𝐿) = 𝑦2. A section square to the axis is a circle, and the surface crosses it in a
level chord. The wetted area 𝐴(𝑦) is therefore 0 for 𝑦≤0, Seg(𝑦; 𝑅) for 0 ≤𝑦≤𝐷, and 𝜋𝑅2 for
𝑦≥𝐷. Since 𝑑𝑥= −𝑑𝑦/𝑡,
𝑉(ℎ) = ∫0
𝐿𝐴(𝑦(𝑥)) 𝑑𝑥= 1
𝑡∫𝑦2
𝑦1 𝐴(𝑦) 𝑑𝑦
(08.13)
To integrate Seg, note that 𝑑𝑠/𝑑𝑦= (𝑅−𝑦)/𝑠 and that arccos((𝑅−𝑦)/𝑅) has derivative 1/𝑠.
Differentiating (08.3) gives
𝑅2(𝑅−𝑦)
𝑠
−𝑠(𝑅−𝑦) + 𝑅2 arccos(𝑅−𝑦
𝑅
) −𝑅2(𝑅−𝑦)
𝑠
= Seg(𝑦; 𝑅)
(08.14)
and Wedge(0; 𝑅) = 0, so Wedge(𝑦; 𝑅) is the integral of Seg from 0 to 𝑦. Splitting (08.13) at
𝑦= 0 and 𝑦= 𝐷 gives the three lines of (08.4). The part below 0 adds nothing and the part above 𝐷
adds 𝜋𝑅2(𝑦1 −𝐷). Both splits cannot occur together, because 𝑦1 −𝑦2 = 𝐿𝑡< 𝐷.
When ℎ rises, 𝑦1 and 𝑦2 rise with it one for one, so (08.13) gives 𝑉′(ℎ) = [𝐴(𝑦1) −𝐴(𝑦2)]/𝑡,
which is (08.9). Differentiating again, 𝑉″(ℎ) is the width of the circle at depth 𝑦1 less the width at
depth 𝑦2, divided by 𝑡, with the width taken as 0 outside the circle. It is positive or zero when 𝑦1 is no

--- page 11 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
23
farther from 𝑅 than 𝑦2 is, that is when 𝑦1 + 𝑦2 ≤𝐷, and this is ℎ≤ℎ0. At ℎ0 the depth at mid-
length is 𝑅, so by symmetry the tank is half full.
As 𝜃→0, 𝑦1 and 𝑦2 both tend to ℎ while 𝑦1 −𝑦2 = 𝐿𝑡. The right side of (08.13) is 𝐿 times the
mean of 𝐴 between 𝑦2 and 𝑦1, so it tends to 𝐿Seg(ℎ; 𝑅), which is (08.1). In the same way (08.9)
tends to 𝐿 times the derivative of Seg, which is (08.8).
Special cases
𝑉full = 𝜋𝑅2𝐿. With 𝜃= 0 the shape is S-02 and 𝑔 has no effect. At half level, ℎ= 𝑅, the vessel is
half full only when 𝜃= 0 or 𝑔= 𝐿/2. Otherwise it is half full at ℎ0. Writing 𝑉(ℎ; 𝑔) for a probe at 𝑔,
symmetry gives 𝑉(𝐷−ℎ; 𝐿−𝑔) = 𝑉full −𝑉(ℎ; 𝑔). With the probe at the low end, 𝑔= 0,
𝑉(0) = 0 and the third line of (08.4) is not needed. With the probe at the high end, 𝑔= 𝐿,
𝑉(𝐷) = 𝑉full and the first line is not needed.
Check values
Model A: 𝐷 = 64 in, 𝐿 = 144 in, 𝑔 = 24 in, 𝜃 = 1.50°.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
0.000
0.2
0.88
2.000
7.8
7.42
16.000
349.7
33.56
32.000
952.6
39.84
48.000
1,569.0
35.38
63.500
1,987.8
12.05
64.000
1,993.2
9.68
Inverse check: 𝑉 = 500.0 gal gives ℎ = 20.284 in.
The first line of (08.4) applies up to ℎ = 3.142 in and the third from ℎ = 63.372 in. 𝑉full = 2,005.4 gal.

--- page 12 of 12 ---
Coonewah Level & Gauge Co.
ENG-MAN-014 Rev 7
24
Model B: 𝐷 = 64 in, 𝐿 = 144 in, 𝑔 = 24 in, 𝜃 = 4.00°.
ℎ (in)
𝑉 (gal)
𝑉′ (gal/in)
0.000
1.0
1.42
4.000
19.9
8.69
16.000
284.6
31.44
32.000
869.6
39.51
48.000
1,491.4
36.44
63.000
1,936.3
18.14
64.000
1,953.1
15.40
Inverse check: 𝑉 = 500.0 gal gives ℎ = 22.328 in.
The first line of (08.4) applies up to ℎ = 8.391 in and the third from ℎ = 62.322 in. 𝑉full = 2,005.4 gal.
Zero tilt: both models have the shell of the S-02 check model. Set to 𝜃 = 0.00°, they must give the S-02
check values and inverse check exactly.
```
