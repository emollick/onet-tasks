# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JAMG-2026-0117\_Section\_3\_revised.docx

[Open the file](output/JAMG-2026-0117_Section_3_revised.docx) · Word document, 223 KB

#### 3 One theorem for the three rules

Rules A, B and C are three cases of one theorem about closed curves and weights. We state and prove it, derive the three rules with their correct ranges, extend it to curves in space, and compare it with every run. Three things we had been using in the shop turn out to be wrong, and are corrected below: the form \$D = \pi ab\$ of Rule A for every circuit of a bar, the use of mean lengths for a telescoping bar, and the belief that a target carried between the ends of a bar always encloses less area than their weighted mean.

##### 3.1 What is assumed, and what “area” means

Each trace is a closed, continuous curve made of finitely many smooth pieces, so it may have corners. It may cross itself and may run in either direction. All traces of a run share the parameter \$t\$. The weights \$w_{i}\$ stay constant during the circuit and sum to one; they may be negative. Nothing is assumed about the distances between targets.

“Area” is always the signed area (1). For a curve that does not cross itself this is the enclosed area, taken positive if the circuit is counter-clockwise and negative if it is clockwise. In general, by Green’s theorem, (1) adds up the areas of the regions into which the curve divides the plane, each multiplied by the net number of counter-clockwise times the curve goes round it. The two lobes of a figure-of-eight therefore count with opposite signs, and a trace that runs mainly clockwise has negative area, as end \$E_{2}\$ does in F-3 (−41,543.3 mm²).

“Less” and “more” compare these signed numbers: “\$P\$ encloses less than the mean” means \$D > 0\$ and nothing else. A clockwise trace of area −9,000 mm² has less area than one of −8,000 mm², although it surrounds a larger region. Running a circuit backwards changes the sign of every area, of \$\nu\$ and of \$D\$.

The polygon through the readings is itself such a curve, and the polygon of \$P\$ is the weighted mean of the other polygons. The theorem therefore holds exactly for areas computed by the polygon formula.

##### 3.2 The theorem

**Theorem 3.1.** *Let* \$\gamma_{1},\ldots,\gamma_{n}\$ *be traces as in Section 3.1, let* \$w_{1},\ldots,w_{n}\$ *be constants with* \$\sum_{i}^{}w_{i} = 1\$*, and let* \$\gamma_{P} = \sum_{i}^{}w_{i}\gamma_{i}\$*. Then the deficit (3) is given by each of*

|     | \$\$D = \sum_{i < j}^{}w_{i}w_{j}\, A\left( \gamma_{j} - \gamma_{i} \right)\$\$ | \(4\) |
|-----|-----------------------------------------------------------------------------|-------|

|     | \$\$D = \sum_{i}^{}w_{i}\, A\left( \gamma_{i} - \gamma_{P} \right).\$\$ | \(5\) |
|-----|---------------------------------------------------------------------|-------|

*Here* \$\gamma_{j} - \gamma_{i}\$ *is the closed curve drawn by the tip of the arrow from target* \$i\$ *to target* \$j\$ *when its tail is held at a fixed point.*

*Proof.* For plane vectors write \$\alpha \times \beta = \alpha_{x}\beta_{y} - \alpha_{y}\beta_{x}\$, so that (1) reads \$A(\gamma) = \frac{1}{2}\oint\gamma \times d\gamma\$. For closed curves \$\alpha,\beta\$ put \$\lbrack\alpha,\beta\rbrack = \oint\alpha \times d\beta\$. Since \$d(\alpha \times \beta) = d\alpha \times \beta + \alpha \times d\beta\$ integrates to zero round a circuit, \$\lbrack\alpha,\beta\rbrack = - \oint d\alpha \times \beta = \lbrack\beta,\alpha\rbrack\$. Corners do no harm: we integrate piece by piece, and the end values cancel because the curves are continuous. Multiplying out \$A(\alpha + \beta)\$ gives

|     | \$\$A(\alpha + \beta) = A(\alpha) + A(\beta) + \lbrack\alpha,\beta\rbrack.\$\$ | \(6\) |
|-----|----------------------------------------------------------------------------|-------|

Write \$\gamma_{i} = \gamma_{P} + \delta_{i}\$. Because the weights sum to one, \$\sum_{i}^{}w_{i}\delta_{i} = 0\$. By (6), \$A_{i} = A_{P} + A\left( \delta_{i} \right) + \left\lbrack \gamma_{P},\delta_{i} \right\rbrack\$. Multiply by \$w_{i}\$ and add. The last terms give \$\left\lbrack \gamma_{P},\sum_{i}^{}w_{i}\delta_{i} \right\rbrack = 0\$, and what is left is (5). For (4), note that \$\gamma_{j} - \gamma_{i} = \delta_{j} - \delta_{i}\$ and, by (6), \$A\left( \delta_{j} - \delta_{i} \right) = A\left( \delta_{i} \right) + A\left( \delta_{j} \right) - \left\lbrack \delta_{i},\delta_{j} \right\rbrack\$. Multiply by \$w_{i}w_{j}\$ and add over all \$i\$ and all \$j\$. The brackets give \$\left\lbrack \sum_{i}^{}w_{i}\delta_{i},\sum_{j}^{}w_{j}\delta_{j} \right\rbrack = 0\$, so the sum is \$2\sum_{i}^{}w_{i}A\left( \delta_{i} \right) = 2D\$. Each pair has been counted twice and the terms \$i = j\$ are zero, which gives (4). □

**The parallel-axis theorem.** For masses \$w_{i}\$ at points \$q_{i}\$ with balance point \$p\$, that theorem says \$\sum_{i}^{}w_{i}\left| q_{i} \right|^{2} = |p|^{2} + \sum_{i}^{}w_{i}\left| q_{i} - p \right|^{2}\$. Equation (5) says \$\sum_{i}^{}w_{i}A\left( \gamma_{i} \right) = A\left( \gamma_{P} \right) + \sum_{i}^{}w_{i}A\left( \gamma_{i} - \gamma_{P} \right)\$. It is the same identity with the area \$A\$ in place of the squared distance, and the proof is the same: the cross terms vanish because the arrows from the balance point balance. The one difference is that a squared distance is never negative and an area can be. That is why \$D\$ can be zero or negative.

##### 3.3 Bars: Rule A, and bars that telescope

**Corollary 3.2 (Rule A).** *Let* \$P\$ *stay at a fixed fraction* \$f\$ *of the way from* \$E_{1}\$ *to* \$E_{2}\$*, while the length* \$L(t) > 0\$ *and the angle* \$\theta(t)\$ *of the bar vary. Then*

|     | \$\$D = f(1 - f)\,\frac{1}{2}\oint L^{2}\, d\theta.\$\$ | \(7\) |
|-----|-----------------------------------------------------|-------|

*If the length is fixed, with* \$a = fL\$ *and* \$b = (1 - f)L\$*, then for every whole number* \$\nu\$

|     | \$\$D = \pi\nu ab.\$\$ | \(8\) |
|-----|--------------------|-------|

*Proof.* Use (4) with \$w_{1} = 1 - f\$ and \$w_{2} = f\$. The arrow from \$E_{1}\$ to \$E_{2}\$ is \$\delta = L\left( \cos\theta,\sin\theta \right)\$, and \$\delta \times d\delta = L^{2}d\theta\$. For fixed \$L\$, \$\oint d\theta = 2\pi\nu\$. □

The two ends may follow any two curves. With both on one ring and \$\nu = 1\$, (8) is Holditch’s theorem \[1\]. The form \$D = \pi ab\$ is right only for \$\nu = 1\$. Runs F-2, F-3 and F-4 are not failures: they have \$\nu = 0\$, \$- 1\$ and 2, and they agree with (8).

For a telescoping bar, putting mean values of \$a\$ and \$b\$ into Rule A is wrong. By (7), if \$\nu \neq 0\$ the length to use is \$L_{*}\$ with \$L_{*}^{2} = \frac{1}{2\pi\nu}\oint L^{2}d\theta\$: the square is averaged, and over angle, not time. In T-1 the mean logged length is 200.0 mm but \$L_{*} = 204.3\$ mm; in T-2 they are 185.0 and 185.4 mm. If \$\nu = 0\$ no mean length will do. The deficit is then \$f(1 - f)\$ times the area of the loop drawn by the arrow from \$E_{1}\$ to \$E_{2}\$. In T-3 the bar is longer while it swings clockwise than while it swings back, so this loop is clockwise (Figure 2a) and \$D\$ is negative. The measurement was right.

To evaluate (7) from the logged lengths and angles, the integral with its factor \$\frac{1}{2}\$ is replaced by the trapezoidal sum \$\frac{1}{4}\sum_{k}^{}\left( L_{k}^{2} + L_{k + 1}^{2} \right)\left( \theta_{k + 1} - \theta_{k} \right)\$, with angles in radians and the last entry joined to the first, whose angle is then \$\theta_{1} + 2\pi\nu\$. It gives 32,791.3, 22,685.9 and −5,476.9 mm² for T-1, T-2 and T-3, against measured deficits of 32,791.3, 22,685.8 and −5,476.8 mm². Equation (7) needs the pantograph. If \$P\$ is clamped at a fixed distance from one end of a telescoping bar, its weights vary and the theorem does not apply.

##### 3.4 Arms: Rule B

**Corollary 3.3 (Rule B).** *For the arm and wheel of length* \$\ell\$*, wheel offset* \$c\$ *from* \$F\$ *towards* \$T\$ *and net roll* \$W\$ *(positive to the left of* \$F\$ *to* \$T\$*), for every whole number* \$\nu\$ *and every* \$c\$ *of either sign,*

|     | \$\$A_{T} - A_{F} = \ell W + \pi\nu\left( \ell^{2} - 2c\ell \right).\$\$ | \(9\) |
|-----|----------------------------------------------------------------------|-------|

*Proof.* Let \$A(x)\$ be the area traced by the point of the arm at distance \$x\$ from \$F\$. It has weights \$1 - x/\ell\$ on \$F\$ and \$x/\ell\$ on \$T\$, so Rule A gives \$A(x) = A_{F} + \frac{x}{\ell}\left( A_{T} - A_{F} \right) - \pi\nu x(\ell - x)\$. Weights may be negative, so this also holds beyond the pins. Its slope at the wheel is \$A\prime(c) = \frac{1}{\ell}\left( A_{T} - A_{F} \right) - \pi\nu(\ell - 2c)\$.

The wheel reads this same slope. Let \$u\$ be the unit vector from \$F\$ to \$T\$ and \$\gamma_{M}\$ the trace of the wheel centre. The wheel slides freely along its axle direction \$u\$ and rolls by the motion at right angles to it, so \$W = \oint u \times d\gamma_{M}\$. By (6), \$A(c + h) = A\left( \gamma_{M} + hu \right) = A(c) + hW + \pi\nu h^{2}\$, so \$A\prime(c) = W\$. Equating the two slopes gives (9). □

Rule B was correct as we used it. The account of its last term as “the constant added when the pole lies inside the figure” is incomplete. What matters is \$\nu\$, and with the pole inside, the foot pin encloses an area of its own that must be added to reach \$A_{T}\$: in W-2 it is 101,787.5 mm².

##### 3.5 Plates: Rule C

**Corollary 3.4 (Rule C).** *Let a rigid plate carry* \$n\$ *targets at plate coordinates* \$q_{1},\ldots,q_{n}\$*, let the weights have any values that sum to one, and let* \$P\$ *be at* \$p = \sum_{i}^{}w_{i}q_{i}\$*. Then for every whole number* \$\nu\$

|     | \$\$D = \pi\nu k^{2},\quad\quad k^{2} = \sum_{i}^{}w_{i}\left| q_{i} - p \right|^{2} = \sum_{i < j}^{}w_{i}w_{j}\left| q_{i} - q_{j} \right|^{2}.\$\$ | \(10\) |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------|--------|

*Proof.* An arrow of fixed length \$d\$ drawn on the plate makes \$\nu\$ turns, so the curve it draws has area \$\pi\nu d^{2}\$. Put this into (5) and (4). □

For positive weights, \$k\$ is the radius of gyration about \$P\$ of masses \$w_{i}\$ placed at the targets. If some weights are negative, \$k^{2}\$ is only a name for the sum and may be zero or negative. For equal weights and \$\nu = 1\$, (10) is the rule we found by trial. Plate P-2, with weights \$\frac{1}{2},\frac{1}{4},\frac{1}{4}\$, has \$k^{2}\$ equal to 4,218.75 mm² and needs no separate rule. For two targets, \$k^{2} = \left( ba^{2} + ab^{2} \right)/(a + b) = ab\$, so Rule A is the two-point case of Rule C.

(picture: Three panels: the loop drawn by the arrow from E1 to E2 in run T-3; a bar turned once clockwise; the R-1 plate with its circumscribed circle and eight holes.)

Figure 2. (a) Curve drawn by the arrow from *E*₁ to *E*₂ in run T-3, from the bar log. It is clockwise, so its area is negative. (b) The example after Corollary 3.5 with *r* = 100 mm and *h* = 40 mm: end traces black and grey, *P* dashed red, three positions of the bar blue. (c) The R-1 plate: corners (squares), the circle through them, and the eight holes. Scales in mm.

##### 3.6 When the carried target encloses less

**Corollary 3.5.** *(a) For a bar with* \$P\$ *strictly between its ends,* \$A_{P}\$ *is less than, equal to or more than the weighted mean of the end areas according as* \$\oint L^{2}d\theta\$ *is positive, zero or negative. For a bar of fixed length this is the sign of* \$\nu\$*. (b) For a rigid plate with positive weights on at least two different points,* \$A_{P}\$ *is less than, equal to or more than the weighted mean of the target areas according as* \$\nu\$ *is positive, zero or negative. (c) If* \$P\$ *lies beyond one end of a bar, “less” and “more” change places. For a plate with weights of mixed sign the sign of* \$\nu k^{2}\$ *decides.*

*Proof.* In (7) and (8), \$f(1 - f)\$ is positive between the ends and negative beyond them. In (10), \$k^{2} > 0\$ when the weights are positive and the points are not all the same. □

*Example.* Let the midpoint \$P\$ of a bar of length \$2h\$ go once counter-clockwise round a circle of radius \$r > h\$. If the bar turns once counter-clockwise with it, always lying along the radius, its ends run on circles of radii \$r + h\$ and \$r - h\$. Their mean area is \$\pi\left( r^{2} + h^{2} \right)\$, and \$P\$ encloses *less*, by \$\pi h^{2}\$. If instead the bar starts along a radius and turns once clockwise, each end runs on an ellipse with semi-axes \$r + h\$ and \$r - h\$ (Figure 2b). The mean is \$\pi\left( r^{2} - h^{2} \right)\$, and \$P\$ encloses *more*, by \$\pi h^{2}\$, although all three traces are counter-clockwise. If the bar does not turn, all three areas are equal. By (10) the same three results hold for a plate with equally weighted corners at distance \$h\$ from their centroid \$P\$. Of our runs, F-1 and P-1 enclose less, F-3 and T-3 more, and F-2 the same.

##### 3.7 Which holes match the corners

**Corollary 3.6.** *Let* \$A(q)\$ *be the area traced by the point* \$q\$ *of the plane of a rigid plate, on or off the plate itself. If* \$\nu \neq 0\$ *there is exactly one point* \$s\$ *of that plane such that, for every* \$q\$*,*

|     | \$\$A(q) = A(s) + \pi\nu|q - s|^{2}.\$\$ | \(11\) |
|-----|--------------------------------------|--------|

*If* \$\nu = 0\$*,* \$A(q)\$ *is a constant plus a linear function of the coordinates of* \$q\$*.*

*Proof.* Let \$o\$ be the origin of the plate coordinates, \$e_{1}(t)\$, \$e_{2}(t)\$ unit vectors along the plate axes, and \$q = (x,y)\$. The trace of \$q\$ is \$\gamma_{o} + xe_{1} + ye_{2}\$. By (6), \$A(q) = A(o) + \pi\nu\left( x^{2} + y^{2} \right) + x\left\lbrack \gamma_{o},e_{1} \right\rbrack + y\left\lbrack \gamma_{o},e_{2} \right\rbrack\$. If \$\nu \neq 0\$, complete the squares. □

This result is due to Steiner \[4\]; see also \[5\]. It makes Rule C literally the parallel-axis theorem, about an axis through \$s\$. The moment of the masses \$w_{i}\$ about \$s\$ is \$k^{2} + |p - s|^{2}\$. Multiplied by \$\pi\nu\$, this reads \$\sum_{i}^{}w_{i}\left( A_{i} - A(s) \right) = \pi\nu k^{2} + \left( A_{P} - A(s) \right)\$, which is (10).

**Corollary 3.7.** *Let three corners of a plate, not in one line, enclose equal areas* \$A_{0}\$*, and let* \$m\$ *and* \$R\$ *be the centre and radius of the circle through them. If* \$\nu \neq 0\$*, then for every point* \$q\$ *of the plate*

|     | \$\$A_{0} - A(q) = \pi\nu\left( R^{2} - |q - m|^{2} \right).\$\$ | \(12\) |
|-----|--------------------------------------------------------------|--------|

*For* \$\nu > 0\$ *the points on the circle enclose the same area as the corners, those inside it less and those outside it more. For* \$\nu < 0\$*, inside and outside change places. If* \$\nu = 0\$*, every point of the plate encloses* \$A_{0}\$*.*

*Proof.* If \$\nu \neq 0\$, (11) puts the corners at equal distances from \$s\$, so \$s = m\$ and (12) follows. If \$\nu = 0\$, a linear function equal at three points not in line is constant. □

So the matching holes are those on the circumscribed circle of the three corners, which can be drawn on the plate before it is mounted (Figure 2c). The shape of the ring does not matter, and neither do the edges of the triangle. In R-1, \$R = 150\$ mm, and the corner areas agree to 1.4 mm². Holes 5 and 6 are exactly 150 mm from the centre and match. Hole 7, at 169.7 mm, encloses more. Hole 8 is outside the triangle but only 143.2 mm from the centre, and encloses less. The centre itself encloses least.

*Unequal corners.* The curves of equal area are still circles with one common centre \$s\$, but \$s\$ is no longer \$m\$ and the corners lie on different circles. Subtracting (11) for two corners gives two linear equations for \$s\$,

|     | \$\$\left( q_{i} - q_{1} \right) \cdot (s - m) = - \frac{A_{i} - A_{1}}{2\pi\nu},\quad\quad i = 2,3,\$\$ | \(13\) |
|-----|------------------------------------------------------------------------------------------------------|--------|

so for \$\nu > 0\$ the centre shifts towards the corners with less area. The holes that match corner \$i\$ are those on the circle about \$s\$ through that corner. This needs the three measured areas and cannot be read off the bare plate. In P-1, (13) puts \$s\$ at (−127.1, 7.3) mm, well off the plate. If \$\nu = 0\$ and the corner areas differ, the curves of equal area are parallel straight lines.

##### 3.8 Curves in space

**Theorem 3.8.** *Let* \$\gamma_{1},\ldots,\gamma_{n}\$ *be closed curves in space, otherwise as in Section 3.1, let* \$N\$ *be a unit vector, and let* \$A(\gamma)\$ *now be the signed area of the projection of* \$\gamma\$ *on a plane at right angles to* \$N\$*, seen from the tip of* \$N\$*. Then (4), (5) and (6) hold. They hold for every* \$N\$*, and so also for the vector area* \$\frac{1}{2}\oint\gamma \times d\gamma\$*, whose component along* \$N\$ *is* \$A(\gamma)\$*.*

*Proof.* Projection is linear. It takes closed curves to closed curves and weighted means to weighted means, so the projected curves satisfy Theorem 3.1. Motion along \$N\$ adds nothing to the \$N\$ component of \$\gamma \times d\gamma\$, which leaves (1) for the projection. □

The theorem is about projected areas. It says nothing about the area of a curved surface stretched across a trace.

**Corollary 3.9 (three balls on a tilting axis).** *Let* \$P\$ *lie between the two outer balls, at distances* \$a\$ *and* \$b\$ *from them, let* \$e(t)\$ *be the unit vector along the tool axis, and let* \$\beta\$ *be its tilt from* \$N\$ *and* \$\varphi\$ *its heading about* \$N\$*, which makes* \$\nu\$ *net turns. Then*

|     | \$\$D = ab\, A(e) = ab\,\frac{1}{2}\oint\sin^{2}\beta\, d\varphi,\quad\quad\text{and}\quad\quad D = \pi\nu ab\sin^{2}\beta\ \text{ for constant }\beta.\$\$ | \(14\) |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

*Proof.* The arrow between the outer balls is \$(a + b)e\$, and the product of the weights is \$ab/(a + b)^{2}\$. Use (4). The projection of \$e\$ has length \$\sin\beta\$ and angle \$\varphi\$, as in (7). (If the axis passes through \$N\$ itself, \$\varphi\$ is undefined there and \$A(e)\$ is used.) □

What replaces \$\pi\nu\$ is thus the projected area of the curve that the axis direction draws on the unit sphere. For \$\beta = 90{^\circ}\$ we are back to Rule A. With \$N\$ along \$Z\$, (14) gives 1,052.2 mm² for S-1 and 3,927.0 mm² for S-2, against measured 1,052.0 and 3,927.2 mm². The solid angle is the wrong factor. It is the area on the sphere itself, before projection, and \$2\pi\left( 1 - \cos\beta \right)\$, which equals \$\pi\sin^{2}\beta/\cos^{2}(\beta/2)\$, is too large by 1.7% at 15° and by 7.2% at 30°.

**Corollary 3.10 (rigid bodies).** *Let a rigid body move in space and return to its starting position, and let* \$Q(\rho)\$ *be the projected area of the curve drawn by an arrow* \$\rho\$ *fixed in the body. Then* \$Q\$ *is a quadratic form in the body coordinates of* \$\rho\$*. Its coefficients depend only on how the body turns, not on the path of any of its points. For targets* \$q_{i}\$ *and* \$p = \sum_{i}^{}w_{i}q_{i}\$

|     | \$\$D = \sum_{i}^{}w_{i}\, Q\left( q_{i} - p \right) = \sum_{i < j}^{}w_{i}w_{j}\, Q\left( q_{j} - q_{i} \right).\$\$ | \(15\) |
|-----|-------------------------------------------------------------------------------------------------------------------|--------|

*Proof.* Let \$e_{1},e_{2},e_{3}\$ be unit vectors along the body axes and let \$\rho\$ have coordinates \$x_{1},x_{2},x_{3}\$. By (6), \$Q(\rho) = \sum_{k}^{}x_{k}^{2}A\left( e_{k} \right) + \sum_{k < l}^{}x_{k}x_{l}\left\lbrack e_{k},e_{l} \right\rbrack\$. Then (15) is (5) and (4). □

This much of the plate rule survives. What is lost is \$Q(\rho) = \pi\nu|\rho|^{2}\$, and with it the radius of gyration and the circles. In plane motion every arrow on the plate is seen at full length. In space, arrows in different directions tilt differently and are foreshortened differently, so in general distances alone no longer fix \$D\$. For example, let a flat plate be held with its normal at constant tilt \$\beta\$ from \$N\$ and turned \$\nu\$ times about \$N\$. With \$x\$ along the level line of the plate and \$y\$ up its slope, \$Q = \pi\nu\left( x^{2} + y^{2}\cos^{2}\beta \right)\$, and the curves of equal area are ellipses, longer up the slope than across it by the factor \$1/\cos\beta\$. If the R-1 plate were turned once at 30° with corner 1 up the slope and the three corner areas equal, the hole opposite corner 1 on the circumscribed circle would enclose 17,671 mm² less than the corners. On a five-axis machine Corollary 3.7 should be used only when the plate stays parallel to the plane of projection.

##### 3.9 Comparison with every run

Table 1 sets the theorem beside the measurement for all 25 values, including those previously listed as outside the rules. The theorem values use only the plate, bar and tilt dimensions, \$\nu\$, the wheel roll and the bar log; no constant has been fitted. Every difference is below 1 mm², within the uncertainty of 2 mm².

Table 1. Theorem against measurement, areas in mm². Expanded uncertainty of a measured value 2 mm² (*k* = 2). The measured value is the deficit *D*; for W-1 and W-2 it is *A_(T)* − *A_(F)*, and for R-1 the mean corner area minus the area of the hole. The theorem values for W-1 and W-2 carry a further 0.8 mm² from the wheel roll (0.005 mm). Differences were taken before rounding.

| **Run** | **Type**        | *ν* | **Result used** | **Measured** | **Theorem** | **Difference** |
|---------|-----------------|-----|-----------------|--------------|-------------|----------------|
| H-1     | fixed bar       | 1   | Rule A, (8)     | 10,052.9     | 10,053.1    | −0.2           |
| H-2     | fixed bar       | 1   | Rule A, (8)     | 11,309.9     | 11,309.7    | 0.1            |
| H-3     | fixed bar       | 1   | Rule A, (8)     | 29,451.7     | 29,452.4    | −0.7           |
| F-1     | fixed bar       | 1   | Rule A, (8)     | 15,707.5     | 15,708.0    | −0.5           |
| F-2     | fixed bar       | 0   | Rule A, (8)     | 0.4          | 0.0         | 0.4            |
| F-3     | fixed bar       | −1  | Rule A, (8)     | −17,671.6    | −17,671.5   | −0.1           |
| F-4     | fixed bar       | 2   | Rule A, (8)     | 45,238.5     | 45,238.9    | −0.5           |
| T-1     | telescoping bar | 1   | \(7\)           | 32,791.3     | 32,791.3    | 0.0            |
| T-2     | telescoping bar | 1   | \(7\)           | 22,685.8     | 22,685.9    | −0.1           |
| T-3     | telescoping bar | 0   | \(7\)           | −5,476.8     | −5,476.9    | 0.1            |
| W-1     | arm and wheel   | 0   | Rule B, (9)     | 11,941.1     | 11,941.9    | −0.8           |
| W-2     | arm and wheel   | 1   | Rule B, (9)     | 243,441.9    | 243,441.8   | 0.1            |
| P-1     | plate           | 1   | Rule C, (10)    | 15,707.8     | 15,708.0    | −0.1           |
| P-2     | plate           | 1   | Rule C, (10)    | 13,253.1     | 13,253.6    | −0.4           |
| P-3     | plate           | 1   | Rule C, (10)    | 31,416.0     | 31,415.9    | 0.0            |
| R-1/1   | plate, hole 1   | 1   | \(12\)          | 70,685.7     | 70,685.8    | −0.1           |
| R-1/2   | plate, hole 2   | 1   | \(12\)          | 53,014.8     | 53,014.4    | 0.4            |
| R-1/3   | plate, hole 3   | 1   | \(12\)          | 53,014.4     | 53,014.4    | 0.0            |
| R-1/4   | plate, hole 4   | 1   | \(12\)          | 39,269.8     | 39,269.9    | −0.1           |
| R-1/5   | plate, hole 5   | 1   | \(12\)          | 0.0          | 0.0         | 0.0            |
| R-1/6   | plate, hole 6   | 1   | \(12\)          | 0.7          | 0.0         | 0.7            |
| R-1/7   | plate, hole 7   | 1   | \(12\)          | −19,792.3    | −19,792.0   | −0.3           |
| R-1/8   | plate, hole 8   | 1   | \(12\)          | 6,283.1      | 6,283.2     | −0.1           |
| S-1     | axis tilted 15° | 1   | \(14\)          | 1,052.0      | 1,052.2     | −0.2           |
| S-2     | axis tilted 30° | 1   | \(14\)          | 3,927.2      | 3,927.0     | 0.2            |

## JAMG-2026-0117\_Section\_3\_revised.pdf

[Open the file](output/JAMG-2026-0117_Section_3_revised.pdf) · PDF, 818 KB

```
--- page 1 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
1
3 One theorem for the three rules
Rules A, B and C are three cases of one theorem about closed curves and weights. We state and prove it,
derive the three rules with their correct ranges, extend it to curves in space, and compare it with every run.
Three things we had been using in the shop turn out to be wrong, and are corrected below: the form
𝐷= 𝜋𝑎𝑏 of Rule A for every circuit of a bar, the use of mean lengths for a telescoping bar, and the belief
that a target carried between the ends of a bar always encloses less area than their weighted mean.
3.1 What is assumed, and what “area” means
Each trace is a closed, continuous curve made of finitely many smooth pieces, so it may have corners. It
may cross itself and may run in either direction. All traces of a run share the parameter 𝑡. The weights 𝑤𝑖
stay constant during the circuit and sum to one; they may be negative. Nothing is assumed about the dis‐
tances between targets.
“Area” is always the signed area (1). For a curve that does not cross itself this is the enclosed area, taken
positive if the circuit is counter-clockwise and negative if it is clockwise. In general, by Green’s theorem,
(1) adds up the areas of the regions into which the curve divides the plane, each multiplied by the net
number of counter-clockwise times the curve goes round it. The two lobes of a figure-of-eight therefore
count with opposite signs, and a trace that runs mainly clockwise has negative area, as end 𝐸2 does in F-3
(−41,543.3 mm²).
“Less” and “more” compare these signed numbers: “𝑃 encloses less than the mean” means 𝐷> 0 and
nothing else. A clockwise trace of area −9,000 mm² has less area than one of −8,000 mm², although it sur‐
rounds a larger region. Running a circuit backwards changes the sign of every area, of 𝜈 and of 𝐷.
The polygon through the readings is itself such a curve, and the polygon of 𝑃 is the weighted mean of the
other polygons. The theorem therefore holds exactly for areas computed by the polygon formula.
3.2 The theorem
Theorem 3.1. Let 𝛾1, …, 𝛾𝑛 be traces as in Section 3.1, let 𝑤1, …, 𝑤𝑛 be constants with ∑𝑖𝑤𝑖= 1, and let
𝛾𝑃= ∑𝑖𝑤𝑖𝛾𝑖. Then the deficit (3) is given by each of
𝐷= ∑
𝑖< 𝑗
𝑤𝑖𝑤𝑗𝐴(𝛾𝑗−𝛾𝑖)
(4)
𝐷= ∑
𝑖
𝑤𝑖𝐴(𝛾𝑖−𝛾𝑃).
(5)
Here 𝛾𝑗−𝛾𝑖 is the closed curve drawn by the tip of the arrow from target 𝑖 to target 𝑗 when its tail is held
at a fixed point.
Proof. For plane vectors write 𝛼× 𝛽= 𝛼𝑥𝛽𝑦−𝛼𝑦𝛽𝑥, so that (1) reads 𝐴(𝛾) = 1
2 ∮𝛾× 𝑑𝛾. For closed curves
𝛼, 𝛽 put [𝛼, 𝛽] = ∮𝛼× 𝑑𝛽. Since 𝑑(𝛼× 𝛽) = 𝑑𝛼× 𝛽+ 𝛼× 𝑑𝛽 integrates to zero round a circuit,
[𝛼, 𝛽] = −∮𝑑𝛼× 𝛽= [𝛽, 𝛼]. Corners do no harm: we integrate piece by piece, and the end values cancel
because the curves are continuous. Multiplying out 𝐴(𝛼+ 𝛽) gives
𝐴(𝛼+ 𝛽) = 𝐴(𝛼) + 𝐴(𝛽) + [𝛼, 𝛽].
(6)
Write 𝛾𝑖= 𝛾𝑃+ 𝛿𝑖. Because the weights sum to one, ∑𝑖𝑤𝑖𝛿𝑖= 0. By (6), 𝐴𝑖= 𝐴𝑃+ 𝐴(𝛿𝑖) + [𝛾𝑃, 𝛿𝑖].
Multiply by 𝑤𝑖 and add. The last terms give [𝛾𝑃, ∑𝑖𝑤𝑖𝛿𝑖] = 0, and what is left is (5). For (4), note that
𝛾𝑗−𝛾𝑖= 𝛿𝑗−𝛿𝑖 and, by (6), 𝐴(𝛿𝑗−𝛿𝑖) = 𝐴(𝛿𝑖) + 𝐴(𝛿𝑗) −[𝛿𝑖, 𝛿𝑗]. Multiply by 𝑤𝑖𝑤𝑗 and add over all 𝑖 and

--- page 2 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
2
all 𝑗. The brackets give [ ∑𝑖𝑤𝑖𝛿𝑖, ∑𝑗𝑤𝑗𝛿𝑗] = 0, so the sum is 2 ∑𝑖𝑤𝑖𝐴(𝛿𝑖) = 2𝐷. Each pair has been
counted twice and the terms 𝑖= 𝑗 are zero, which gives (4). □
The parallel-axis theorem. For masses 𝑤𝑖 at points 𝑞𝑖 with balance point 𝑝, that theorem says
∑𝑖𝑤𝑖|𝑞𝑖|2 = |𝑝|2 + ∑𝑖𝑤𝑖|𝑞𝑖−𝑝|2. Equation (5) says ∑𝑖𝑤𝑖𝐴(𝛾𝑖) = 𝐴(𝛾𝑃) + ∑𝑖𝑤𝑖𝐴(𝛾𝑖−𝛾𝑃). It is the
same identity with the area 𝐴 in place of the squared distance, and the proof is the same: the cross terms
vanish because the arrows from the balance point balance. The one difference is that a squared distance is
never negative and an area can be. That is why 𝐷 can be zero or negative.
3.3 Bars: Rule A, and bars that telescope
Corollary  3.2 (Rule  A). Let 𝑃 stay at a fixed fraction 𝑓 of the way from 𝐸1 to 𝐸2, while the length
𝐿(𝑡) > 0 and the angle 𝜃(𝑡) of the bar vary. Then
𝐷= 𝑓(1 −𝑓) 1
2 ∮𝐿2 𝑑𝜃.
(7)
If the length is fixed, with 𝑎= 𝑓𝐿 and 𝑏= (1 −𝑓)𝐿, then for every whole number 𝜈
𝐷= 𝜋𝜈𝑎𝑏.
(8)
Proof. Use (4) with 𝑤1 = 1 −𝑓 and 𝑤2 = 𝑓. The arrow from 𝐸1 to 𝐸2 is 𝛿= 𝐿(cos𝜃, sin𝜃), and
𝛿× 𝑑𝛿= 𝐿2𝑑𝜃. For fixed 𝐿, ∮𝑑𝜃= 2𝜋𝜈. □
The two ends may follow any two curves. With both on one ring and 𝜈= 1, (8) is Holditch’s theorem [1].
The form 𝐷= 𝜋𝑎𝑏 is right only for 𝜈= 1. Runs F-2, F-3 and F-4 are not failures: they have 𝜈= 0, −1 and
2, and they agree with (8).
For a telescoping bar, putting mean values of 𝑎 and 𝑏 into Rule A is wrong. By (7), if 𝜈≠0 the length to
use is 𝐿* with 𝐿*
2 =
1
2𝜋𝜈∮𝐿2𝑑𝜃: the square is averaged, and over angle, not time. In T-1 the mean logged
length is 200.0 mm but 𝐿* = 204.3 mm; in T-2 they are 185.0 and 185.4 mm. If 𝜈= 0 no mean length will
do. The deficit is then 𝑓(1 −𝑓) times the area of the loop drawn by the arrow from 𝐸1 to 𝐸2. In T-3 the
bar is longer while it swings clockwise than while it swings back, so this loop is clockwise (Figure 2a)
and 𝐷 is negative. The measurement was right.
To evaluate (7) from the logged lengths and angles, the integral with its factor 1
2 is replaced by the
trapezoidal sum 1
4 ∑𝑘(𝐿𝑘
2 + 𝐿𝑘+ 1
2
)(𝜃𝑘+ 1 −𝜃𝑘), with angles in radians and the last entry joined to the first,
whose angle is then 𝜃1 + 2𝜋𝜈. It gives 32,791.3, 22,685.9 and −5,476.9 mm² for T-1, T-2 and T-3, against
measured deficits of 32,791.3, 22,685.8 and −5,476.8 mm². Equation (7) needs the pantograph. If 𝑃 is
clamped at a fixed distance from one end of a telescoping bar, its weights vary and the theorem does not
apply.
3.4 Arms: Rule B
Corollary 3.3 (Rule B). For the arm and wheel of length ℓ, wheel offset 𝑐 from 𝐹 towards 𝑇 and net roll
𝑊 (positive to the left of 𝐹 to 𝑇), for every whole number 𝜈 and every 𝑐 of either sign,
𝐴𝑇−𝐴𝐹= ℓ𝑊+ 𝜋𝜈(ℓ2 −2𝑐ℓ).
(9)
Proof. Let 𝐴(𝑥) be the area traced by the point of the arm at distance 𝑥 from 𝐹. It has weights 1 −𝑥/ℓ on
𝐹 and 𝑥/ℓ on 𝑇, so Rule A gives 𝐴(𝑥) = 𝐴𝐹+ 𝑥
ℓ(𝐴𝑇−𝐴𝐹) −𝜋𝜈𝑥(ℓ−𝑥). Weights may be negative, so this
also holds beyond the pins. Its slope at the wheel is 𝐴′(𝑐) = 1
ℓ(𝐴𝑇−𝐴𝐹) −𝜋𝜈(ℓ−2𝑐).
The wheel reads this same slope. Let 𝑢 be the unit vector from 𝐹 to 𝑇 and 𝛾𝑀 the trace of the wheel centre.
The wheel slides freely along its axle direction 𝑢 and rolls by the motion at right angles to it, so

--- page 3 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
3
𝑊= ∮𝑢× 𝑑𝛾𝑀. By (6), 𝐴(𝑐+ ℎ) = 𝐴(𝛾𝑀+ ℎ𝑢) = 𝐴(𝑐) + ℎ𝑊+ 𝜋𝜈ℎ2, so 𝐴′(𝑐) = 𝑊. Equating the two
slopes gives (9). □
Rule B was correct as we used it. The account of its last term as “the constant added when the pole lies in‐
side the figure” is incomplete. What matters is 𝜈, and with the pole inside, the foot pin encloses an area of
its own that must be added to reach 𝐴𝑇: in W-2 it is 101,787.5 mm².
3.5 Plates: Rule C
Corollary 3.4 (Rule C). Let a rigid plate carry 𝑛 targets at plate coordinates 𝑞1, …, 𝑞𝑛, let the weights
have any values that sum to one, and let 𝑃 be at 𝑝= ∑𝑖𝑤𝑖𝑞𝑖. Then for every whole number 𝜈
𝐷= 𝜋𝜈𝑘2,
𝑘2 = ∑
𝑖
𝑤𝑖|𝑞𝑖−𝑝|2 = ∑
𝑖< 𝑗
𝑤𝑖𝑤𝑗|𝑞𝑖−𝑞𝑗|2.
(10)
Proof. An arrow of fixed length 𝑑 drawn on the plate makes 𝜈 turns, so the curve it draws has area 𝜋𝜈𝑑2.
Put this into (5) and (4). □
For positive weights, 𝑘 is the radius of gyration about 𝑃 of masses 𝑤𝑖 placed at the targets. If some
weights are negative, 𝑘2 is only a name for the sum and may be zero or negative. For equal weights and
𝜈= 1, (10) is the rule we found by trial. Plate P-2, with weights 1
2, 1
4, 1
4, has 𝑘2 equal to 4,218.75 mm² and
needs no separate rule. For two targets, 𝑘2 = (𝑏𝑎2 + 𝑎𝑏2)/(𝑎+ 𝑏) = 𝑎𝑏, so Rule A is the two-point case of
Rule C.
Figure 2. (a) Curve drawn by the arrow from E1 to E2 in run T-3, from the bar log. It is clockwise, so its area is negative.
(b) The example after Corollary 3.5 with r = 100 mm and h = 40 mm: end traces black and grey, P dashed red, three posi‐
tions of the bar blue. (c) The R-1 plate: corners (squares), the circle through them, and the eight holes. Scales in mm.
3.6 When the carried target encloses less
Corollary 3.5. (a) For a bar with 𝑃 strictly between its ends, 𝐴𝑃 is less than, equal to or more than the
weighted mean of the end areas according as ∮𝐿2𝑑𝜃 is positive, zero or negative. For a bar of fixed
length this is the sign of 𝜈. (b) For a rigid plate with positive weights on at least two different points, 𝐴𝑃 is
less than, equal to or more than the weighted mean of the target areas according as 𝜈 is positive, zero or
negative. (c) If 𝑃 lies beyond one end of a bar, “less” and “more” change places. For a plate with weights
of mixed sign the sign of 𝜈𝑘2 decides.
Proof. In (7) and (8), 𝑓(1 −𝑓) is positive between the ends and negative beyond them. In (10), 𝑘2 > 0
when the weights are positive and the points are not all the same. □

--- page 4 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
4
Example. Let the midpoint 𝑃 of a bar of length 2ℎ go once counter-clockwise round a circle of radius
𝑟> ℎ. If the bar turns once counter-clockwise with it, always lying along the radius, its ends run on circles
of radii 𝑟+ ℎ and 𝑟−ℎ. Their mean area is 𝜋(𝑟2 + ℎ2), and 𝑃 encloses less, by 𝜋ℎ2. If instead the bar
starts along a radius and turns once clockwise, each end runs on an ellipse with semi-axes 𝑟+ ℎ and 𝑟−ℎ
(Figure 2b). The mean is 𝜋(𝑟2 −ℎ2), and 𝑃 encloses more, by 𝜋ℎ2, although all three traces are counter-
clockwise. If the bar does not turn, all three areas are equal. By (10) the same three results hold for a plate
with equally weighted corners at distance ℎ from their centroid 𝑃. Of our runs, F-1 and P-1 enclose less,
F-3 and T-3 more, and F-2 the same.
3.7 Which holes match the corners
Corollary 3.6. Let 𝐴(𝑞) be the area traced by the point 𝑞 of the plane of a rigid plate, on or off the plate
itself. If 𝜈≠0 there is exactly one point 𝑠 of that plane such that, for every 𝑞,
𝐴(𝑞) = 𝐴(𝑠) + 𝜋𝜈|𝑞−𝑠|2.
(11)
If 𝜈= 0, 𝐴(𝑞) is a constant plus a linear function of the coordinates of 𝑞.
Proof. Let 𝑜 be the origin of the plate coordinates, 𝑒1(𝑡), 𝑒2(𝑡) unit vectors along the plate axes, and
𝑞= (𝑥, 𝑦). The trace of 𝑞 is 𝛾𝑜+ 𝑥𝑒1 + 𝑦𝑒2. By (6), 𝐴(𝑞) = 𝐴(𝑜) + 𝜋𝜈(𝑥2 + 𝑦2) + 𝑥[𝛾𝑜, 𝑒1] + 𝑦[𝛾𝑜, 𝑒2]. If
𝜈≠0, complete the squares. □
This result is due to Steiner [4]; see also [5]. It makes Rule C literally the parallel-axis theorem, about an
axis through 𝑠. The moment of the masses 𝑤𝑖 about 𝑠 is 𝑘2 + |𝑝−𝑠|2. Multiplied by 𝜋𝜈, this reads
∑𝑖𝑤𝑖(𝐴𝑖−𝐴(𝑠)) = 𝜋𝜈𝑘2 + (𝐴𝑃−𝐴(𝑠)), which is (10).
Corollary 3.7. Let three corners of a plate, not in one line, enclose equal areas 𝐴0, and let 𝑚 and 𝑅 be
the centre and radius of the circle through them. If 𝜈≠0, then for every point 𝑞 of the plate
𝐴0 −𝐴(𝑞) = 𝜋𝜈(𝑅2 −|𝑞−𝑚|2).
(12)
For 𝜈> 0 the points on the circle enclose the same area as the corners, those inside it less and those out‐
side it more. For 𝜈< 0, inside and outside change places. If 𝜈= 0, every point of the plate encloses 𝐴0.
Proof. If 𝜈≠0, (11) puts the corners at equal distances from 𝑠, so 𝑠= 𝑚 and (12) follows. If 𝜈= 0, a lin‐
ear function equal at three points not in line is constant. □
So the matching holes are those on the circumscribed circle of the three corners, which can be drawn on
the plate before it is mounted (Figure 2c). The shape of the ring does not matter, and neither do the edges
of the triangle. In R-1, 𝑅= 150 mm, and the corner areas agree to 1.4 mm². Holes 5 and 6 are exactly
150 mm from the centre and match. Hole 7, at 169.7 mm, encloses more. Hole 8 is outside the triangle but
only 143.2 mm from the centre, and encloses less. The centre itself encloses least.
Unequal corners. The curves of equal area are still circles with one common centre 𝑠, but 𝑠 is no longer 𝑚
and the corners lie on different circles. Subtracting (11) for two corners gives two linear equations for 𝑠,
(𝑞𝑖−𝑞1) ⋅(𝑠−𝑚) = −𝐴𝑖−𝐴1
2𝜋𝜈
,
𝑖= 2, 3,
(13)
so for 𝜈> 0 the centre shifts towards the corners with less area. The holes that match corner 𝑖 are those on
the circle about 𝑠 through that corner. This needs the three measured areas and cannot be read off the bare
plate. In P-1, (13) puts 𝑠 at (−127.1, 7.3) mm, well off the plate. If 𝜈= 0 and the corner areas differ, the
curves of equal area are parallel straight lines.

--- page 5 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
5
3.8 Curves in space
Theorem 3.8. Let 𝛾1, …, 𝛾𝑛 be closed curves in space, otherwise as in Section 3.1, let 𝑁 be a unit vector,
and let 𝐴(𝛾) now be the signed area of the projection of 𝛾 on a plane at right angles to 𝑁, seen from the
tip of 𝑁. Then (4), (5) and (6) hold. They hold for every 𝑁, and so also for the vector area 1
2 ∮𝛾× 𝑑𝛾,
whose component along 𝑁 is 𝐴(𝛾).
Proof. Projection is linear. It takes closed curves to closed curves and weighted means to weighted means,
so the projected curves satisfy Theorem 3.1. Motion along 𝑁 adds nothing to the 𝑁 component of 𝛾× 𝑑𝛾,
which leaves (1) for the projection. □
The theorem is about projected areas. It says nothing about the area of a curved surface stretched across a
trace.
Corollary 3.9 (three balls on a tilting axis). Let 𝑃 lie between the two outer balls, at distances 𝑎 and 𝑏
from them, let 𝑒(𝑡) be the unit vector along the tool axis, and let 𝛽 be its tilt from 𝑁 and 𝜑 its heading
about 𝑁, which makes 𝜈 net turns. Then
𝐷= 𝑎𝑏𝐴(𝑒) = 𝑎𝑏1
2 ∮sin2 𝛽𝑑𝜑,
and
𝐷= 𝜋𝜈𝑎𝑏sin2 𝛽for constant 𝛽.
(14)
Proof. The arrow between the outer balls is (𝑎+ 𝑏)𝑒, and the product of the weights is 𝑎𝑏/(𝑎+ 𝑏)2. Use
(4). The projection of 𝑒 has length sin𝛽 and angle 𝜑, as in (7). (If the axis passes through 𝑁 itself, 𝜑 is un‐
defined there and 𝐴(𝑒) is used.) □
What replaces 𝜋𝜈 is thus the projected area of the curve that the axis direction draws on the unit sphere.
For 𝛽= 90∘ we are back to Rule A. With 𝑁 along 𝑍, (14) gives 1,052.2 mm² for S-1 and 3,927.0 mm² for
S-2, against measured 1,052.0 and 3,927.2 mm². The solid angle is the wrong factor. It is the area on the
sphere itself, before projection, and 2𝜋(1 −cos𝛽), which equals 𝜋sin2 𝛽/cos2(𝛽/2), is too large by 1.7% at
15° and by 7.2% at 30°.
Corollary 3.10 (rigid bodies). Let a rigid body move in space and return to its starting position, and let
𝑄(𝜌) be the projected area of the curve drawn by an arrow 𝜌 fixed in the body. Then 𝑄 is a quadratic form
in the body coordinates of 𝜌. Its coefficients depend only on how the body turns, not on the path of any of
its points. For targets 𝑞𝑖 and 𝑝= ∑𝑖𝑤𝑖𝑞𝑖
𝐷= ∑
𝑖
𝑤𝑖𝑄(𝑞𝑖−𝑝) = ∑
𝑖< 𝑗
𝑤𝑖𝑤𝑗𝑄(𝑞𝑗−𝑞𝑖).
(15)
Proof. Let 𝑒1, 𝑒2, 𝑒3 be unit vectors along the body axes and let 𝜌 have coordinates 𝑥1, 𝑥2, 𝑥3. By (6),
𝑄(𝜌) = ∑𝑘𝑥𝑘
2𝐴(𝑒𝑘) + ∑𝑘< 𝑙𝑥𝑘𝑥𝑙[𝑒𝑘, 𝑒𝑙]. Then (15) is (5) and (4). □
This much of the plate rule survives. What is lost is 𝑄(𝜌) = 𝜋𝜈|𝜌|2, and with it the radius of gyration and
the circles. In plane motion every arrow on the plate is seen at full length. In space, arrows in different dir‐
ections tilt differently and are foreshortened differently, so in general distances alone no longer fix 𝐷. For
example, let a flat plate be held with its normal at constant tilt 𝛽 from 𝑁 and turned 𝜈 times about 𝑁. With
𝑥 along the level line of the plate and 𝑦 up its slope, 𝑄= 𝜋𝜈(𝑥2 + 𝑦2 cos2 𝛽), and the curves of equal area
are ellipses, longer up the slope than across it by the factor 1/cos𝛽. If the R-1 plate were turned once at
30° with corner 1 up the slope and the three corner areas equal, the hole opposite corner 1 on the circum‐
scribed circle would enclose 17,671  mm² less than the corners. On a five-axis machine Corollary  3.7
should be used only when the plate stays parallel to the plane of projection.

--- page 6 of 6 ---
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  revised Section 3
6
3.9 Comparison with every run
Table 1 sets the theorem beside the measurement for all 25 values, including those previously listed as
outside the rules. The theorem values use only the plate, bar and tilt dimensions, 𝜈, the wheel roll and the
bar log; no constant has been fitted. Every difference is below 1 mm², within the uncertainty of 2 mm².
Table 1. Theorem against measurement, areas in mm². Expanded uncertainty of a measured value 2 mm² (k = 2). The meas‐
ured value is the deficit D; for W-1 and W-2 it is AT − AF, and for R-1 the mean corner area minus the area of the hole. The
theorem values for W-1 and W-2 carry a further 0.8 mm² from the wheel roll (0.005 mm). Differences were taken before
rounding.
Run
Type
ν
Result used
Measured
Theorem
Difference
H-1
fixed bar
1
Rule A, (8)
10,052.9
10,053.1
−0.2
H-2
fixed bar
1
Rule A, (8)
11,309.9
11,309.7
0.1
H-3
fixed bar
1
Rule A, (8)
29,451.7
29,452.4
−0.7
F-1
fixed bar
1
Rule A, (8)
15,707.5
15,708.0
−0.5
F-2
fixed bar
0
Rule A, (8)
0.4
0.0
0.4
F-3
fixed bar
−1
Rule A, (8)
−17,671.6
−17,671.5
−0.1
F-4
fixed bar
2
Rule A, (8)
45,238.5
45,238.9
−0.5
T-1
telescoping bar
1
(7)
32,791.3
32,791.3
0.0
T-2
telescoping bar
1
(7)
22,685.8
22,685.9
−0.1
T-3
telescoping bar
0
(7)
−5,476.8
−5,476.9
0.1
W-1
arm and wheel
0
Rule B, (9)
11,941.1
11,941.9
−0.8
W-2
arm and wheel
1
Rule B, (9)
243,441.9
243,441.8
0.1
P-1
plate
1
Rule C, (10)
15,707.8
15,708.0
−0.1
P-2
plate
1
Rule C, (10)
13,253.1
13,253.6
−0.4
P-3
plate
1
Rule C, (10)
31,416.0
31,415.9
0.0
R-1/1
plate, hole 1
1
(12)
70,685.7
70,685.8
−0.1
R-1/2
plate, hole 2
1
(12)
53,014.8
53,014.4
0.4
R-1/3
plate, hole 3
1
(12)
53,014.4
53,014.4
0.0
R-1/4
plate, hole 4
1
(12)
39,269.8
39,269.9
−0.1
R-1/5
plate, hole 5
1
(12)
0.0
0.0
0.0
R-1/6
plate, hole 6
1
(12)
0.7
0.0
0.7
R-1/7
plate, hole 7
1
(12)
−19,792.3
−19,792.0
−0.3
R-1/8
plate, hole 8
1
(12)
6,283.1
6,283.2
−0.1
S-1
axis tilted 15°
1
(14)
1,052.0
1,052.2
−0.2
S-2
axis tilted 30°
1
(14)
3,927.2
3,927.0
0.2
```
