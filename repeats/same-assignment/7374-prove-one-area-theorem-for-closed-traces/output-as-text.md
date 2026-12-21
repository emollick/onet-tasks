# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Section3\_revised\_JAMG-2026-0117.docx

[Open the file](output/Section3_revised_JAMG-2026-0117.docx) · Word document, 240 KB

#### 3 One theorem for bars, arms and plates

Rules A, B and C are three cases of one theorem about closed curves and weights. We state and prove it here and derive each rule from it with its correct range. Where the form we have used in the shop is wrong, we say so. The theorem also covers the runs of Section 4 that seemed to break the rules.

##### 3.1 What is assumed, and what “area” means

**Curves.** Every trace is continuous, returns to its own starting point, and consists of finitely many smooth pieces. Corners are therefore allowed. A trace may cross itself, retrace itself or stand still. All traces share the parameter *t*. They may be quite different curves, and the distances between targets may change unless we say that they are fixed. The same smoothness is assumed of any logged length or angle.

**Area.** For plane vectors write *α* × *β* = *α_(x)β_(y)* − *α_(y)β_(x)*, so that (1) reads *A*(*γ*) = ½∮*γ* × *dγ*. “Area” always means this number. If the trace does not cross itself, it is the enclosed area, with a minus sign for a clockwise circuit. If it does cross itself, each region counts as many times as the trace winds round it counter-clockwise, and clockwise windings count as negative. A figure of eight with equal lobes has area zero. To see this for a polygon, which is what our readings give, note that the polygon formula adds the signed areas of the triangles joining the origin to each side. Every line from the origin to a vertex is then run once each way and cancels, so together the triangles wind round any point exactly as the polygon does. For curves with smooth pieces it is Green’s theorem.

**More and less.** “*P* encloses less than *Q*” means *A_(P)* \< *A_(Q)* with signs kept. This need not agree with the sizes of the figures. In F-3 the ends have areas 22,354.3 and −41,543.3 mm², with mean −9,594.5 mm². The target has 8,077.1 mm². It encloses more than the mean, although the number is smaller in size. If a whole circuit is run backwards, every area and *ν* change sign, so “less” becomes “more” although the figures are the same.

##### 3.2 The theorem

Both the area and the square of a length are *quadratic forms*: Φ(*z*) = ⟨*z*, *z*⟩, where ⟨*y*, *z*⟩ is symmetric and linear in each argument. For the area take ⟨*α*, *β*⟩ = ¼∮(*α* × *dβ* + *β* × *dα*). Curves are added value by value at the same *t*. Only these properties are needed.

> **Lemma 3.1.** Let Φ be a quadratic form, let *w*₁ + … + *w_(n)* = 1, and let *z_(P)* = ∑ *w_(i)z_(i)*. Then

|     | \$\$\sum_{i}^{}w_{i}\,\Phi\left( z_{i} \right) - \Phi\left( z_{P} \right) = \sum_{i < j}^{}w_{i}w_{j}\,\Phi\left( z_{i} - z_{j} \right).\$\$ | \(4\) |
|-----|------------------------------------------------------------------------------------------------------------------------------------------|-------|

*Proof.* Each pair occurs twice in a sum over all *i* and *j*, and the terms with *i* = *j* are zero, so the right-hand side is

|     | \$\$\frac{1}{2}\sum_{i,j}^{}w_{i}w_{j}\left\lbrack \Phi\left( z_{i} \right) + \Phi\left( z_{j} \right) - 2\langle z_{i},z_{j}\rangle \right\rbrack = \sum_{i}^{}w_{i}\,\Phi\left( z_{i} \right) - \langle z_{P},z_{P}\rangle,\$\$ |     |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

because the weights sum to one. ∎

> **Theorem 3.2 (area theorem).** Let *γ*₁, …, *γ_(n)* be closed plane curves as in Section 3.1, and let *w*₁, …, *w_(n)* be real weights of either sign that sum to one. Then the deficit (3) of the target *P* in (2) is

|     | \$\$D = \sum_{i < j}^{}w_{i}w_{j}\, A\left( \gamma_{i} - \gamma_{j} \right),\$\$ | \(5\) |
|-----|------------------------------------------------------------------------------|-------|

> where *γ_(i)* − *γ_(j)* is the closed curve drawn by the vector from target *j* to target *i*.

*Proof.* Put *z_(i)* = *γ_(i)* and Φ = *A* in Lemma 3.1. ∎

So the deficit depends only on how the targets move *relative to one another*. The path of the fixture drops out. The polygon formula is also a quadratic form, so (5) holds exactly for the readings themselves.

**Parallel axes.** For points *q*₁, …, *q_(n)* of a plate, *p* = ∑ *w_(i)q_(i)* and any point *s*, put *z_(i)* = *q_(i)* − *s* and Φ(*z*) = \|*z*\|² in Lemma 3.1:

|     | \$\$\sum_{i}^{}w_{i}\left| q_{i} - s \right|^{2} - |p - s|^{2} = \sum_{i < j}^{}w_{i}w_{j}\left| q_{i} - q_{j} \right|^{2} = k^{2},\quad k^{2} = \sum_{i}^{}w_{i}\left| q_{i} - p \right|^{2}.\$\$ | \(6\) |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|

The last formula is the case *s* = *p*. This is the parallel-axis theorem for masses *w_(i)* of total mass one. It and the area theorem are therefore the same identity, applied to two different quadratic forms.

**Relative curves.** If the vector from one target to another has length *r*(*t*) \> 0 and angle *θ*(*t*), the area it draws is

|     | \$\$A = \frac{1}{2}\oint r^{2}\, d\theta,\quad\text{and}\quad A = \pi\nu r^{2}\ \text{ if }r\text{ is constant,}\$\$ | \(7\) |
|-----|------------------------------------------------------------------------------------------------------------------|-------|

since *θ* grows by 2π*ν* in one circuit.

##### 3.3 Bars: Rule A

> **Corollary 3.3 (Rule A).** Let *P* stay at the fraction *f* of the way from *E*₁ to *E*₂ on a bar with length *r*(*t*) and angle *θ*(*t*). Then

|     | \$\$D = f(1 - f)\,\frac{1}{2}\oint r^{2}\, d\theta.\$\$ | \(8\) |
|-----|-----------------------------------------------------|-------|

> If the length is fixed, then for every whole number *ν*, positive, negative or zero,

|     | \$\$D = \pi\nu\, ab.\$\$ | \(9\) |
|-----|----------------------|-------|

*Proof.* Use (5) with two targets, *w*₁*w*₂ = *f*(1 − *f*), and (7). For fixed length *a* = *fr* and *b* = (1 − *f*)*r*. ∎

With *ν* = 1 and both ends on one ring, (9) is Holditch’s theorem \[1\]. The ends may equally follow different curves. The shop form *D* = π*ab* is wrong unless *ν* = 1. Runs F-2, F-3 and F-4, with *ν* = 0, −1 and 2, are not failures. They agree with (9).

**Telescoping bars.** Using the mean length was also wrong. The exact deficit is (8), and the rig logs both *r* and *θ*. We evaluate the integral from the log, which holds every tenth reading, by the trapezoidal rule, as ∑ ½(*r_(j)*² + *r_(j)*₊₁²)(*θ_(j)*₊₁ − *θ_(j)*), with a last step from the final reading to *θ*₁ + 2π*ν*. This gives 32,791.3, 22,685.9 and −5,476.9 mm² for T-1, T-2 and T-3, against measured values of 32,791.3, 22,685.8 and −5,476.8. The length that counts is the root mean square over *angle*, not the mean over time. It is 204.33 mm in T-1, where the mean is 200.00, and 185.44 mm in T-2, where the mean is 185.00. If *ν* = 0 no such length exists. In T-3 the bar is long while it swings clockwise and short while it swings back, so *E*₂ as seen from *E*₁ draws a clockwise loop (Figure 2c) and *D* is negative.

> **Corollary 3.4 (when a carried target encloses less).** Let *P* lie strictly between the ends of a bar. It encloses less than the weighted mean of the ends if ∮*r*² *dθ* \> 0, the same if ∮*r*² *dθ* = 0, and more if ∮*r*² *dθ* \< 0. For a bar of fixed length these are the cases *ν* \> 0, *ν* = 0 and *ν* \< 0.

*Proof.* In (8), *f*(1 − *f*) \> 0. ∎

Our statement that the target “always” encloses less was therefore wrong. In H-1 (*ν* = 1) it encloses 10,053.1 mm² less. In F-3 (*ν* = −1) it encloses 17,671.5 mm² more, in T-3 it encloses 5,476.9 mm² more, and in F-2 (*ν* = 0) the two are equal. On an extension of the bar, where *f* \< 0 or *f* \> 1, “less” and “more” change places. The condition for plates is in Section 3.5.

##### 3.4 Arms: Rule B

> **Corollary 3.5 (Rule B).** Let an arm of fixed length ℓ from *F* to *T* make *ν* net turns, and let its wheel, at distance *c* from *F* towards *T*, roll a net distance *W*, positive to the left of *FT*. Then, for every whole number *ν* and every *c* (negative behind *F*),

|     | \$\$A_{T} - A_{F} = \ell\, W + \pi\nu\,\left( \ell^{2} - 2c\,\ell \right).\$\$ | \(10\) |
|-----|----------------------------------------------------------------------------|--------|

*Proof.* Let *u* be the unit vector from *F* to *T*, and let *A*(*s*) be the area traced by the point of the arm at distance *s* from *F*. That point has weights 1 − *s*/ℓ on *F* and *s*/ℓ on *T*, so Rule A with *a* = *s*, *b* = ℓ − *s* gives

|     | \$\$A(s) = \left( 1 - \frac{s}{\ell} \right)A_{F} + \frac{s}{\ell}\, A_{T} - \pi\nu\, s(\ell - s).\$\$ | \(11\) |
|-----|----------------------------------------------------------------------------------------------------|--------|

The wheel at *M* = *F* + *cu* rolls only by the part of its movement square to the arm, so *W* = ∮*u* × *dM*. The point at distance *c* + *h* traces *M* + *hu*, so

|     | \$\$A(c + h) = A(M) + h\,\frac{1}{2}\oint(M \times du + u \times dM) + h^{2}A(u).\$\$ |     |
|-----|-----------------------------------------------------------------------------------|-----|

Integration by parts round the closed circuit gives ∮*M* × *du* = ∮*u* × *dM*, so the coefficient of *h* is *W*. Hence *A*′(*c*) = *W*: the wheel reads the rate at which area changes along the arm. Differentiating (11) at *s* = *c* gives *W* = (*A_(T)* − *A_(F)*)/ℓ − π*ν*(ℓ − 2*c*), which is (10). ∎

Rule B was right as it stood. Our remark that its last term is the constant added when the pole lies inside the figure was incomplete. With a pole arm of length *R*, the foot pin then traces a circle with *A_(F)* = π*R*², and the constant to add to ℓ*W* is π(*R*² + ℓ² − 2*c*ℓ).

##### 3.5 Plates: Rule C

> **Corollary 3.6 (Rule C).** Let a rigid plate make *ν* net turns, with targets at *q*₁, …, *q_(n)* in the plate’s own frame, and let *P* be at *p* = ∑ *w_(i)q_(i)* for any weights that sum to one. With *k*² as in (6), and for every whole number *ν*,

|     | \$\$D = \pi\nu\, k^{2}.\$\$ | \(12\) |
|-----|-------------------------|--------|

*Proof.* The vector between two targets has fixed length \|*q_(i)* − *q_(j)*\| and turns with the plate. By (7) its area is π*ν*\|*q_(i)* − *q_(j)*\|². Put this in (5) and use (6). ∎

For positive weights, *k* is the radius of gyration about *P* of masses *w_(i)*. Equal weights and *ν* = 1 give the shop form. For the weights 2 : 1 : 1 of P-2, *k*² = 4,218.75 mm², not the 5,000 mm² of equal masses. For two targets *k*² = *ab*, so Rule A is the two-point case. For positive weights *k*² \> 0 and *P* encloses less than the weighted mean exactly when *ν* \> 0. If some weights are negative, *k*² may be negative too.

> **Corollary 3.7 (Steiner \[4\]).** If *ν* ≠ 0, the plane of the plate has exactly one point *S*, at *s*, such that every point *q* of the plate traces the area

|     | \$\$A(q) = A_{S} + \pi\nu\,|q - s|^{2}.\$\$ | \(13\) |
|-----|-----------------------------------------|--------|

> If *ν* = 0, *A*(*q*) is a constant plus a linear function of *q*.

*Proof.* Let *o*(*t*) be the path of the plate’s origin and *q*′(*t*) the vector *q* turned with the plate. Then *q* traces *o* + *q*′, and *A*(*o* + *q*′) = *A*(*o*) + 2⟨*o*, *q*′⟩ + *A*(*q*′). The middle term is linear in *q*, and the last is π*ν*\|*q*\|² by (7). If *ν* ≠ 0, complete the square. ∎

The link with mechanics is now exact. Apart from the constant *A_(S)*, the area traced by *q* is π*ν* times the moment of inertia about *S* of a unit mass at *q*. Put (13) into (3): *A_(S)* cancels because the weights sum to one, and what remains is the parallel-axis theorem (6) times π*ν*.

> **Corollary 3.8 (holes and the circumcircle).** Let the targets lie on a circle of the plate with centre *O* and radius *R*, as three corners always do. For a target *P* at distance *d* from *O*, with any weights that place it there,

|     | \$\$D = \sum_{i}^{}w_{i}A_{i} - A_{P} = \pi\nu\,\left( R^{2} - d^{2} \right).\$\$ | \(14\) |
|-----|-------------------------------------------------------------------------------|--------|

*Proof.* Take *s* at *O* in (6): *k*² = *R*² − *d*². ∎

This is the exact condition for “less” on a plate with three corners. *P* encloses less than the weighted mean if *ν*(*R*² − *d*²) \> 0, more if it is negative, and the same if *d* = *R* or *ν* = 0.

**Equal corners.** If the three corners enclose equal areas *A*, then *A_(P)* = *A* − π*ν*(*R*² − *d*²). For *ν* \> 0, the holes that match the corners are exactly those on the circle through the corners. Holes inside the circle enclose less and holes outside it enclose more. For *ν* \< 0 less and more change places, and for *ν* = 0 every hole matches. In R-1 (Figure 2a) *R* = 150 mm. Holes 5 and 6 match because 90² + 120² = 144² + 42² = 150². Hole 7 is outside the circle and encloses more. Hole 8 is outside the triangle but inside the circle, and encloses less.

**Unequal corners.** Equation (14) still holds, so for *ν* \> 0 a hole on the circumcircle encloses the weighted mean ∑ *w_(i)A_(i)* of the corner areas, a hole inside less than that, and a hole outside more. But that mean now varies from hole to hole. By (13), for *ν* ≠ 0 the holes that share any one area lie on a circle about *S*. Let *g* be the gradient across the plate of the linear function that equals *A_(i)* at each corner. By (14) the gradient of *A_(P)* is *g* + 2π*ν*(*p* − *o*), with *o* the position of *O*. It vanishes at *S*, so *S* is displaced from *O* by −*g*/(2π*ν*). It is at *O* only when the corner areas are equal. The holes that match a given corner are then those on the circle about *S* through that corner, and finding it takes the three areas as well as the plate. In P-1 *S* is at (−127.1, 7.3) mm (Figure 2b). If *ν* = 0 the circles become parallel straight lines square to *g*.

(picture: Three panels: R-1 plate with circumcircle and eight holes; P-1 plate with circumcircle and equal-area circles about S; clockwise loop of E2 seen from E1 in T-3.)

Figure 2. (a) Plate R-1: the circle through the corners separates the holes that enclose less than the corners from those that enclose more; holes on it match. (b) Plate P-1: circumcircle with centre *O* (solid), and equal-area circles about *S* through the corners Q1, Q2 and Q3 (dashed). (c) T-3: the end *E*₂ seen from *E*₁, from the length and angle log, with the bar (blue). The loop is clockwise, with area −21,907.4 mm², and *D* is one quarter of it. Scales in mm.

##### 3.6 Closed curves in space

For a closed curve in space define the *vector area* **A**(*γ*) = ½∮*γ* × *dγ*, now with the vector product. Its component along a unit vector *e* is the signed area (1) of the trace projected on a plane square to *e*, seen from the side to which *e* points. The areas of S-1 and S-2 are *Z* components, written *A_(Z)*.

> **Theorem 3.9 (area theorem in space).** For closed curves in space as in Section 3.1, and real weights that sum to one,

|     | \$\$\sum_{i}^{}w_{i}\,\mathbf{A}\left( \gamma_{i} \right) - \mathbf{A}\left( \gamma_{P} \right) = \sum_{i < j}^{}w_{i}w_{j}\,\mathbf{A}\left( \gamma_{i} - \gamma_{j} \right).\$\$ | \(15\) |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

*Proof.* Project on the plane square to any *e*. The projection of *γ_(P)* is the weighted mean of the projections, so Theorem 3.2 gives the *e* component of (15). The direction *e* was arbitrary. ∎

> **Corollary 3.10 (tilting tool axis).** Let *P* lie at fixed distances *a* from *G*₁ and *b* from *G*₂ on a tool axis with tilt *β*(*t*) \> 0 from *Z* and azimuth *φ*(*t*). The deficit of the *XY* areas is

|     | \$\$D = ab \cdot \frac{1}{2}\oint\sin^{2}\beta\, d\varphi,\quad\text{and}\quad D = \pi\nu\, ab\,\sin^{2}\beta\ \text{ if }\beta\text{ is constant.}\$\$ | \(16\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------|--------|

*Proof.* The projection of *G*₁*G*₂ on *XY* has length (*a* + *b*) sin *β* and angle *φ*. Use (15), (7) and *w*₁*w*₂ = *ab*/(*a* + *b*)². ∎

What replaces π*ν* is thus the *flat* area drawn on *XY* by the projected unit vector of the axis. It is not a solid angle. Equation (16) gives 1,052.2 mm² for S-1 and 3,927.0 mm² for S-2, against 1,052.0 and 3,927.2 measured. The solid angle 2π(1 − cos *β*) is too large by the factor 2/(1 + cos *β*), which is 1.017 at 15° and 1.072 at 30°. It is right only in the limit of small tilt.

> **Corollary 3.11 (rigid body in space).** Let targets be fixed at *q*₁, …, *q_(n)* in a rigid body that returns to its starting position, and let *P* be at *p* = ∑ *w_(i)q_(i)*. Let *J*(*q*) be the *XY* area drawn by the vector *q* as it turns with the body. Then *J* is a quadratic form in the three coordinates of *q*, fixed by the turning of the body alone, and

|     | \$\$D = \sum_{i < j}^{}w_{i}w_{j}\, J\left( q_{i} - q_{j} \right) = \sum_{i}^{}w_{i}\, J\left( q_{i} - p \right).\$\$ | \(17\) |
|-----|-------------------------------------------------------------------------------------------------------------------|--------|

*Proof.* The turned vector depends linearly on *q*, and area is a quadratic form. The first equality is (15). The second is (4) with *z_(i)* = *q_(i)* − *p*, for which *z_(P)* = 0. ∎

**What survives and what is lost.** The deficit still depends only on the weights, the hole positions and the turning, and the parallel-axis step still works with *J* in place of π*ν*\|*q*\|². For targets on one straight line *D* is still one number times *k*². What is lost is that this number no longer has the same value in every direction. In the plane *J*(*q*) = π*ν*\|*q*\|², because a turning vector keeps its length. In space its projection on *XY* changes length, by an amount that depends on its direction in the body. *J* then has up to six independent coefficients, and *k* alone no longer fixes *D*. Take a body held at constant tilt *β* and turned once about *Z*, with coordinates *z*′ along the tool axis, *y*′ horizontal, and *x*′ square to both. Then

|     | \$\$J = \pi\,\left( {x\prime}^{2}\cos^{2}\beta + {y\prime}^{2} + {z\prime}^{2}\sin^{2}\beta \right).\$\$ | \(18\) |
|-----|------------------------------------------------------------------------------------------------------|--------|

The bar of S-2 gives 3,927.0 mm² along the tool axis. Mounted along *y*′ in the same motion it would give 15,708.0 mm². The circumcircle rule is lost with it. If three corners trace equal *XY* areas, the matching holes of the plate satisfy ∑ *w_(i)J*(*q_(i)*) = *J*(*p*), which in general is a conic through the corners. By (18) it is an ellipse for a plate square to a tilted tool axis. The conic depends on the motion, so it cannot be read off the plate beforehand. The circle and Rule C return when the plate stays parallel to *XY*, even if it also moves along *Z*.

##### 3.7 Theorem against measurement

Table 3 sets the theorem beside every run. The largest difference is 0.8 mm², and the uncertainty is 2 mm². No run is left outside the rules.

Table 3. Deficit *D* from the theorem and as measured, every run, in mm². Expanded uncertainty of a measured value 2 mm² (*k* = 2).

| **Run** | **Type**                 | ***ν*** | **From** | **Theorem** | **Measured** | **Difference** |
|---------|--------------------------|---------|----------|-------------|--------------|----------------|
| H-1     | fixed bar                | 1       | A, (9)   | 10,053.1    | 10,052.9     | −0.2           |
| H-2     | fixed bar                | 1       | A, (9)   | 11,309.7    | 11,309.9     | 0.1            |
| H-3     | fixed bar                | 1       | A, (9)   | 29,452.4    | 29,451.7     | −0.7           |
| F-1     | fixed bar                | 1       | A, (9)   | 15,708.0    | 15,707.5     | −0.5           |
| F-2     | fixed bar                | 0       | A, (9)   | 0.0         | 0.4          | 0.4            |
| F-3     | fixed bar                | −1      | A, (9)   | −17,671.5   | −17,671.6    | −0.1           |
| F-4     | fixed bar                | 2       | A, (9)   | 45,238.9    | 45,238.5     | −0.5           |
| T-1     | telescoping bar          | 1       | A, (8)   | 32,791.3    | 32,791.3     | 0.0            |
| T-2     | telescoping bar          | 1       | A, (8)   | 22,685.9    | 22,685.8     | −0.1           |
| T-3     | telescoping bar          | 0       | A, (8)   | −5,476.9    | −5,476.8     | 0.1            |
| W-1     | arm and wheel            | 0       | B, (10)  | 11,941.9    | 11,941.1     | −0.8           |
| W-2     | arm and wheel            | 1       | B, (10)  | 243,441.8   | 243,441.9    | 0.1            |
| P-1     | plate, equal weights     | 1       | C, (12)  | 15,708.0    | 15,707.8     | −0.1           |
| P-2     | plate, weights 2 : 1 : 1 | 1       | C, (12)  | 13,253.6    | 13,253.1     | −0.4           |
| P-3     | four-hole plate          | 1       | C, (12)  | 31,415.9    | 31,416.0     | 0.0            |
| R-1     | hole 1 at (0, 0)         | 1       | C, (14)  | 70,685.8    | 70,685.7     | −0.1           |
| R-1     | hole 2 at (75, 0)        | 1       | C, (14)  | 53,014.4    | 53,014.8     | 0.4            |
| R-1     | hole 3 at (0, −75)       | 1       | C, (14)  | 53,014.4    | 53,014.4     | 0.0            |
| R-1     | hole 4 at (60, 80)       | 1       | C, (14)  | 39,269.9    | 39,269.8     | −0.1           |
| R-1     | hole 5 at (90, −120)     | 1       | C, (14)  | 0.0         | 0.0          | 0.0            |
| R-1     | hole 6 at (−144, 42)     | 1       | C, (14)  | 0.0         | 0.7          | 0.7            |
| R-1     | hole 7 at (−120, 120)    | 1       | C, (14)  | −19,792.0   | −19,792.3    | −0.3           |
| R-1     | hole 8 at (130, 60)      | 1       | C, (14)  | 6,283.2     | 6,283.1      | −0.1           |
| S-1     | tilted axis, 15°         | 1       | \(16\)   | 1,052.2     | 1,052.0      | −0.2           |
| S-2     | tilted axis, 30°         | 1       | \(16\)   | 3,927.0     | 3,927.2      | 0.2            |

For W-1 and W-2 the quantity compared is *A_(T)* − *A_(F)*; the theorem value contains the roll, which is known to 0.005 mm, or 0.8 mm² here. For R-1 the measured value is the mean corner area, 74,455.8 mm², less the area of the hole; using the weights that place each hole instead changes it by less than 1 mm². T-1 to T-3 use the length and angle log. S-1 and S-2 are *XY* areas. Differences were taken before rounding.

## Section3\_revised\_JAMG-2026-0117.pdf

[Open the file](output/Section3_revised_JAMG-2026-0117.pdf) · PDF, 577 KB

```
--- page 1 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
3 One theorem for bars, arms and plates
Rules A, B and C are three cases of one theorem about closed curves and weights. We state and prove it 
here and derive each rule from it with its correct range. Where the form we have used in the shop is 
wrong, we say so. The theorem also covers the runs of Section 4 that seemed to break the rules.
3.1 What is assumed, and what “area” means
Curves. Every trace is continuous, returns to its own starting point, and consists of finitely many smooth 
pieces. Corners are therefore allowed. A trace may cross itself, retrace itself or stand still. All traces share 
the parameter t. They may be quite different curves, and the distances between targets may change unless 
we say that they are fixed. The same smoothness is assumed of any logged length or angle.
Area. For plane vectors write α × β = αxβy − αyβx, so that (1) reads A(γ) = ½∮γ × dγ. “Area” always means 
this number. If the trace does not cross itself, it is the enclosed area, with a minus sign for a clockwise 
circuit. If it does cross itself, each region counts as many times as the trace winds round it counter-
clockwise, and clockwise windings count as negative. A figure of eight with equal lobes has area zero. To 
see this for a polygon, which is what our readings give, note that the polygon formula adds the signed 
areas of the triangles joining the origin to each side. Every line from the origin to a vertex is then run once 
each way and cancels, so together the triangles wind round any point exactly as the polygon does. For 
curves with smooth pieces it is Green’s theorem.
More and less. “P encloses less than Q” means AP < AQ with signs kept. This need not agree with the 
sizes of the figures. In F-3 the ends have areas 22,354.3 and −41,543.3 mm², with mean −9,594.5 mm². 
The target has 8,077.1 mm². It encloses more than the mean, although the number is smaller in size. If a 
whole circuit is run backwards, every area and ν change sign, so “less” becomes “more” although the 
figures are the same.
3.2 The theorem
Both the area and the square of a length are quadratic forms: Φ(z) = ⟨z, z , where 
⟩
⟨y, z is symmetric and
⟩
 
linear in each argument. For the area take ⟨α, β = ¼
(
⟩
∮α × dβ + β × dα). Curves are added value by value 
at the same t. Only these properties are needed.
Lemma 3.1. Let Φ be a quadratic form, let w1 + … + wn = 1, and let zP = ∑ wizi. Then
(4)
Proof. Each pair occurs twice in a sum over all i and j, and the terms with i = j are zero, so the right-hand 
side is
because the weights sum to one. ∎
Theorem 3.2 (area theorem). Let γ1, …, γn be closed plane curves as in Section 3.1, and let w1, …, 
wn be real weights of either sign that sum to one. Then the deficit (3) of the target P in (2) is
(5)
where γi − γj is the closed curve drawn by the vector from target j to target i.
Proof. Put zi = γi and Φ = A in Lemma 3.1. ∎
So the deficit depends only on how the targets move relative to one another. The path of the fixture drops 
out. The polygon formula is also a quadratic form, so (5) holds exactly for the readings themselves.
1
∑
i
wi Φ(zi) −Φ(zP) = ∑
i < j
wiwj Φ(zi −zj).
1
2∑
i, j
wiwj[Φ(zi) + Φ(zj) −2⟨zi, zj⟩] = ∑
i
wi Φ(zi) −⟨zP, zP⟩,
D = ∑
i < j
wiwj A(γi −γj),

--- page 2 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
Parallel axes. For points q1, …, qn of a plate, p = ∑ wiqi and any point s, put zi = qi − s and Φ(z) = |z|² in 
Lemma 3.1:
(6)
The last formula is the case s = p. This is the parallel-axis theorem for masses wi of total mass one. It and 
the area theorem are therefore the same identity, applied to two different quadratic forms.
Relative curves. If the vector from one target to another has length r(t) > 0 and angle θ(t), the area it 
draws is
(7)
since θ grows by 2πν in one circuit.
3.3 Bars: Rule A
Corollary 3.3 (Rule A). Let P stay at the fraction f of the way from E1 to E2 on a bar with length 
r(t) and angle θ(t). Then
(8)
If the length is fixed, then for every whole number ν, positive, negative or zero,
(9)
Proof. Use (5) with two targets, w1w2 = f(1 − f), and (7). For fixed length a = fr and b = (1 − f)r. ∎
With ν = 1 and both ends on one ring, (9) is Holditch’s theorem [1]. The ends may equally follow 
different curves. The shop form D = πab is wrong unless ν = 1. Runs F-2, F-3 and F-4, with ν = 0, −1 and 
2, are not failures. They agree with (9).
Telescoping bars. Using the mean length was also wrong. The exact deficit is (8), and the rig logs both r 
and θ. We evaluate the integral from the log, which holds every tenth reading, by the trapezoidal rule, as 
∑ ½(rj² + rj+1²)(θj+1 − θj), with a last step from the final reading to θ1 + 2πν. This gives 32,791.3, 22,685.9 
and −5,476.9 mm² for T-1, T-2 and T-3, against measured values of 32,791.3, 22,685.8 and −5,476.8. The 
length that counts is the root mean square over angle, not the mean over time. It is 204.33 mm in T-1, 
where the mean is 200.00, and 185.44 mm in T-2, where the mean is 185.00. If ν = 0 no such length 
exists. In T-3 the bar is long while it swings clockwise and short while it swings back, so E2 as seen from 
E1 draws a clockwise loop (Figure 2c) and D is negative.
Corollary 3.4 (when a carried target encloses less). Let P lie strictly between the ends of a bar. It 
encloses less than the weighted mean of the ends if ∮r² dθ > 0, the same if ∮r² dθ = 0, and more if 
∮r² dθ < 0. For a bar of fixed length these are the cases ν > 0, ν = 0 and ν < 0.
Proof. In (8), f(1 − f) > 0. ∎
Our statement that the target “always” encloses less was therefore wrong. In H-1 (ν = 1) it encloses 
10,053.1 mm² less. In F-3 (ν = −1) it encloses 17,671.5 mm² more, in T-3 it encloses 5,476.9 mm² more, 
and in F-2 (ν = 0) the two are equal. On an extension of the bar, where f < 0 or f > 1, “less” and “more” 
change places. The condition for plates is in Section 3.5.
2
∑
i
wi|qi −s|2 −|p −s|2 = ∑
i < j
wiwj|qi −qj|2 = k 2,
k 2 = ∑
i
wi|qi −p|2.
A = 1
2∮r2 dθ,
and
A = πνr2  if r is constant,
D = f(1 −f) 1
2∮r2 dθ.
D = πν ab.

--- page 3 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
3.4 Arms: Rule B
Corollary 3.5 (Rule B). Let an arm of fixed length ℓ from F to T make ν net turns, and let its 
wheel, at distance c from F towards T, roll a net distance W, positive to the left of FT. Then, for 
every whole number ν and every c (negative behind F),
(10)
Proof. Let u be the unit vector from F to T, and let A(s) be the area traced by the point of the arm at 
distance s from F. That point has weights 1 − s/ℓ on F and s/ℓ on T, so Rule A with a = s, b = ℓ − s gives
(11)
The wheel at M = F + cu rolls only by the part of its movement square to the arm, so W = ∮u × dM. The 
point at distance c + h traces M + hu, so
Integration by parts round the closed circuit gives ∮M × du = ∮u × dM, so the coefficient of h is W. 
Hence A′(c) = W: the wheel reads the rate at which area changes along the arm. Differentiating (11) at 
s = c gives W = (AT − AF)/ℓ − πν(ℓ − 2c), which is (10). ∎
Rule B was right as it stood. Our remark that its last term is the constant added when the pole lies inside 
the figure was incomplete. With a pole arm of length R, the foot pin then traces a circle with AF = πR², and 
the constant to add to ℓW is π(R² + ℓ² − 2cℓ).
3.5 Plates: Rule C
Corollary 3.6 (Rule C). Let a rigid plate make ν net turns, with targets at q1, …, qn in the plate’s 
own frame, and let P be at p = ∑ wiqi for any weights that sum to one. With k² as in (6), and for 
every whole number ν,
(12)
Proof. The vector between two targets has fixed length |qi − qj| and turns with the plate. By (7) its area is 
πν|qi − qj|². Put this in (5) and use (6). ∎
For positive weights, k is the radius of gyration about P of masses wi. Equal weights and ν = 1 give the 
shop form. For the weights 2 : 1 : 1 of P-2, k² = 4,218.75 mm², not the 5,000 mm² of equal masses. For 
two targets k² = ab, so Rule A is the two-point case. For positive weights k² > 0 and P encloses less than 
the weighted mean exactly when ν > 0. If some weights are negative, k² may be negative too.
Corollary 3.7 (Steiner [4]). If ν ≠ 0, the plane of the plate has exactly one point S, at s, such that 
every point q of the plate traces the area
(13)
If ν = 0, A(q) is a constant plus a linear function of q.
Proof. Let o(t) be the path of the plate’s origin and q′(t) the vector q turned with the plate. Then q traces o 
+ q′, and A(o + q′) = A(o) + 2⟨o, q′ + 
⟩
A(q′). The middle term is linear in q, and the last is πν|q|² by (7). If 
ν ≠ 0, complete the square. ∎
The link with mechanics is now exact. Apart from the constant AS, the area traced by q is πν times the 
moment of inertia about S of a unit mass at q. Put (13) into (3): AS cancels because the weights sum to 
one, and what remains is the parallel-axis theorem (6) times πν.
3
AT −AF = ℓW + πν (ℓ2 −2c ℓ).
A(s) = (1 −s
ℓ)AF + s
ℓAT −πν s(ℓ−s).
A(c + h) = A(M) + h 1
2∮(M × du + u × dM) + h 2A(u).
D = πν k 2.
A(q) = AS + πν |q −s|2.

--- page 4 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
Corollary 3.8 (holes and the circumcircle). Let the targets lie on a circle of the plate with centre 
O and radius R, as three corners always do. For a target P at distance d from O, with any weights 
that place it there,
(14)
Proof. Take s at O in (6): k² = R² − d². ∎
This is the exact condition for “less” on a plate with three corners. P encloses less than the weighted mean 
if ν(R² − d²) > 0, more if it is negative, and the same if d = R or ν = 0.
Equal corners. If the three corners enclose equal areas A, then AP = A − πν(R² − d²). For ν > 0, the holes 
that match the corners are exactly those on the circle through the corners. Holes inside the circle enclose 
less and holes outside it enclose more. For ν < 0 less and more change places, and for ν = 0 every hole 
matches. In R-1 (Figure 2a) R = 150 mm. Holes 5 and 6 match because 90² + 120² = 144² + 42² = 150². 
Hole 7 is outside the circle and encloses more. Hole 8 is outside the triangle but inside the circle, and 
encloses less.
Unequal corners. Equation (14) still holds, so for ν > 0 a hole on the circumcircle encloses the weighted 
mean ∑ wiAi of the corner areas, a hole inside less than that, and a hole outside more. But that mean now 
varies from hole to hole. By (13), for ν ≠ 0 the holes that share any one area lie on a circle about S. Let g 
be the gradient across the plate of the linear function that equals Ai at each corner. By (14) the gradient of 
AP is g + 2πν(p − o), with o the position of O. It vanishes at S, so S is displaced from O by −g/(2πν). It is 
at O only when the corner areas are equal. The holes that match a given corner are then those on the circle 
about S through that corner, and finding it takes the three areas as well as the plate. In P-1 S is at (−127.1, 
7.3) mm (Figure 2b). If ν = 0 the circles become parallel straight lines square to g.
Figure 2. (a) Plate R-1: the circle through the corners separates the holes that enclose less than the corners from those that enclose 
more; holes on it match. (b) Plate P-1: circumcircle with centre O (solid), and equal-area circles about S through the corners Q1, 
Q2 and Q3 (dashed). (c) T-3: the end E2 seen from E1, from the length and angle log, with the bar (blue). The loop is clockwise, 
with area −21,907.4 mm², and D is one quarter of it. Scales in mm.
3.6 Closed curves in space
For a closed curve in space define the vector area A(γ) = ½∮γ × dγ, now with the vector product. Its 
component along a unit vector e is the signed area (1) of the trace projected on a plane square to e, seen 
from the side to which e points. The areas of S-1 and S-2 are Z components, written AZ.
4
D = ∑
i
wiAi −AP = πν (R 2 −d 2).

--- page 5 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
Theorem 3.9 (area theorem in space). For closed curves in space as in Section 3.1, and real 
weights that sum to one,
(15)
Proof. Project on the plane square to any e. The projection of γP is the weighted mean of the projections, 
so Theorem 3.2 gives the e component of (15). The direction e was arbitrary. ∎
Corollary 3.10 (tilting tool axis). Let P lie at fixed distances a from G1 and b from G2 on a tool 
axis with tilt β(t) > 0 from Z and azimuth φ(t). The deficit of the XY areas is
(16)
Proof. The projection of G1G2 on XY has length (a + b) sin β and angle φ. Use (15), (7) and w1w2 = 
ab/(a + b)². ∎
What replaces πν is thus the flat area drawn on XY by the projected unit vector of the axis. It is not a solid 
angle. Equation (16) gives 1,052.2 mm² for S-1 and 3,927.0 mm² for S-2, against 1,052.0 and 3,927.2 
measured. The solid angle 2π(1 − cos β) is too large by the factor 2/(1 + cos β), which is 1.017 at 15° and 
1.072 at 30°. It is right only in the limit of small tilt.
Corollary 3.11 (rigid body in space). Let targets be fixed at q1, …, qn in a rigid body that returns 
to its starting position, and let P be at p = ∑ wiqi. Let J(q) be the XY area drawn by the vector q as it 
turns with the body. Then J is a quadratic form in the three coordinates of q, fixed by the turning of 
the body alone, and
(17)
Proof. The turned vector depends linearly on q, and area is a quadratic form. The first equality is (15). 
The second is (4) with zi = qi − p, for which zP = 0. ∎
What survives and what is lost. The deficit still depends only on the weights, the hole positions and the 
turning, and the parallel-axis step still works with J in place of πν|q|². For targets on one straight line D is 
still one number times k². What is lost is that this number no longer has the same value in every direction. 
In the plane J(q) = πν|q|², because a turning vector keeps its length. In space its projection on XY changes 
length, by an amount that depends on its direction in the body. J then has up to six independent 
coefficients, and k alone no longer fixes D. Take a body held at constant tilt β and turned once about Z, 
with coordinates z′ along the tool axis, y′ horizontal, and x′ square to both. Then
(18)
The bar of S-2 gives 3,927.0 mm² along the tool axis. Mounted along y′ in the same motion it would give 
15,708.0 mm². The circumcircle rule is lost with it. If three corners trace equal XY areas, the matching 
holes of the plate satisfy ∑ wiJ(qi) = J(p), which in general is a conic through the corners. By (18) it is an 
ellipse for a plate square to a tilted tool axis. The conic depends on the motion, so it cannot be read off the 
plate beforehand. The circle and Rule C return when the plate stays parallel to XY, even if it also moves 
along Z.
3.7 Theorem against measurement
Table 3 sets the theorem beside every run. The largest difference is 0.8 mm², and the uncertainty is 
2 mm². No run is left outside the rules.
5
∑
i
wi A(γi) −A(γP) = ∑
i < j
wiwj A(γi −γj).
D = ab ⋅1
2∮sin2β dφ,
and
D = πν ab sin2β  if β is constant.
D = ∑
i < j
wiwj J(qi −qj) = ∑
i
wi J(qi −p).
J = π (x′ 2cos2β + y′ 2 + z′ 2sin2β).

--- page 6 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
Table 3. Deficit D from the theorem and as measured, every run, in mm². Expanded uncertainty of a measured value 
2 mm² (k = 2).
Run
Type
ν
From
Theorem
Measured
Difference
H-1
fixed bar
1
A, (9)
10,053.1
10,052.9
−0.2
H-2
fixed bar
1
A, (9)
11,309.7
11,309.9
0.1
H-3
fixed bar
1
A, (9)
29,452.4
29,451.7
−0.7
F-1
fixed bar
1
A, (9)
15,708.0
15,707.5
−0.5
F-2
fixed bar
0
A, (9)
0.0
0.4
0.4
F-3
fixed bar
−1
A, (9)
−17,671.5
−17,671.6
−0.1
F-4
fixed bar
2
A, (9)
45,238.9
45,238.5
−0.5
T-1
telescoping bar
1
A, (8)
32,791.3
32,791.3
0.0
T-2
telescoping bar
1
A, (8)
22,685.9
22,685.8
−0.1
T-3
telescoping bar
0
A, (8)
−5,476.9
−5,476.8
0.1
W-1
arm and wheel
0
B, (10)
11,941.9
11,941.1
−0.8
W-2
arm and wheel
1
B, (10)
243,441.8
243,441.9
0.1
P-1
plate, equal weights
1
C, (12)
15,708.0
15,707.8
−0.1
P-2
plate, weights 2 : 1 : 1
1
C, (12)
13,253.6
13,253.1
−0.4
P-3
four-hole plate
1
C, (12)
31,415.9
31,416.0
0.0
R-1
hole 1 at (0, 0)
1
C, (14)
70,685.8
70,685.7
−0.1
R-1
hole 2 at (75, 0)
1
C, (14)
53,014.4
53,014.8
0.4
R-1
hole 3 at (0, −75)
1
C, (14)
53,014.4
53,014.4
0.0
R-1
hole 4 at (60, 80)
1
C, (14)
39,269.9
39,269.8
−0.1
R-1
hole 5 at (90, −120)
1
C, (14)
0.0
0.0
0.0
R-1
hole 6 at (−144, 42)
1
C, (14)
0.0
0.7
0.7
R-1
hole 7 at (−120, 120)
1
C, (14)
−19,792.0
−19,792.3
−0.3
R-1
hole 8 at (130, 60)
1
C, (14)
6,283.2
6,283.1
−0.1
S-1
tilted axis, 15°
1
(16)
1,052.2
1,052.0
−0.2
S-2
tilted axis, 30°
1
(16)
3,927.0
3,927.2
0.2
For W-1 and W-2 the quantity compared is AT − AF; the theorem value contains the roll, which is known to 0.005 mm, or 0.8 mm² 
here. For R-1 the measured value is the mean corner area, 74,455.8 mm², less the area of the hole; using the weights that place 
each hole instead changes it by less than 1 mm². T-1 to T-3 use the length and angle log. S-1 and S-2 are XY areas. Differences 
were taken before rounding.
6
```
