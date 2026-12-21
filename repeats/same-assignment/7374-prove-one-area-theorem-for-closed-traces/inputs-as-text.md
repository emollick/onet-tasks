# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JAMG-2026-0117\_decision\_letter.pdf

[Open the file](inputs/JAMG-2026-0117_decision_letter.pdf) · PDF, 47 KB

```
--- page 1 of 3 ---
1
Journal of Applied Metrology and Geometry
Editorial Office
30 April 2026
Ms. Kayla Simpson
Metrology Development, Losantiville Gauge & Instrument Co., Norwood, Ohio
Manuscript JAMG-2026-0117, “Area rules for closed traces of bars, arms and plates” (H. Yazzie, K.
Simpson)
Decision: major revision. Revised manuscript due 29 May 2026.
Dear Ms. Simpson,
Two reviewers have now read your paper. Their reports follow. Both find the measurements careful and
useful. Reviewer 2 does not think the mathematics in Section 3 can be published in its present form, and I
agree. I would be glad to see a revision in which Section 3 is replaced along the lines of that report. The
rest of the paper needs only light editing.
For the new Section 3, please note:
It should be no longer than six manuscript pages, including any figure and table.
Number statements within the section (Theorem 3.1, Corollary 3.2, and so on). Equation numbers
continue from Section 2, so the first is (4).
Every statement is either proved in the section or cited to a source the reader can find. Standard
facts of calculus and plane geometry may be used freely.
Please keep the symbols of Section 2 and the names Rule A, Rule B and Rule C, because Section 4
relies on them.
The readers of this journal are metrologists and mechanical engineers with a good first degree.
Proofs should be complete, but written for them.
Yours sincerely,
Mark Luna
Associate Editor

--- page 2 of 3 ---
2
Reviewer 1
The paper is clearly written and the idea of using areas as a closure check deserves to be better known. I
recommend acceptance after minor changes.
1. Section 2: say how the 2 mm² uncertainty was arrived at. One sentence will do.
2. Table 1 should give the uncertainty in its caption.
3. Figure 1: the red and black curves in (a) are hard to tell apart in print. Use a dashed line for one.
4. Section 2 says areas are signed, but Section 3 speaks of one trace enclosing “more” or “less” area
than another. With a clockwise circuit these words can mislead. Please say what is meant.
5. Reference [4] should be checked against the original for its page range.
Reviewer 2
The data are good. The paper’s difficulty is Section 3. It gives three rules with three kinds of justification:
a citation that covers one case, a picture, and “we found it by trial”. Section 4 then lists the runs for which
the rules fail. I do not believe these are three rules, and I do not believe the failures are failures.
1. One theorem. Rule A on a single ring is Holditch’s theorem. Rule C looks to me like the parallel-axis
theorem of mechanics in other clothes, and if so Rule A ought to be its two-point case. Rule B is usually
taught separately, but it concerns the same moving arm and should belong as well. There should be one
statement about closed curves and weights from which all three follow in a few lines each. I know of no
reference that states it in the form this paper needs. Please state it with its hypotheses, for any finite num‐
ber of targets and any weights that sum to one, and prove it. It should not assume that the distances be‐
tween targets stay fixed. Then derive Rules A, B and C from it, with their correct ranges: any whole num‐
ber of turns in all three, and unequal weights in Rule C. The relation to the parallel-axis theorem should
be made explicit and not left as a resemblance.
2. Telescoping bars. Using the mean of a and b is a guess, and T-1 shows it is a wrong one. Give the ex‐
act expression for the deficit when the length varies, in terms of quantities that the rig logs, and show that
it accounts for T-1, T-2 and T-3.
3. “Always less.” Section 3.1 says a target carried between the ends of a bar always encloses less area
than the weighted mean of the ends. The authors’ own runs F-3 and T-3 contradict this. Give the exact
condition under which it is true, for bars and for plates, and say when the two are equal. One example on
each side of the condition would help the reader.
4. Holes that match the corners. The result of Section 4.3 is the most interesting in the paper and is left
unexplained. If the three corners of a plate enclose equal areas, which points of the plate enclose that
same area, which enclose less and which more? The answer should be a piece of plane geometry that can
be read off the plate before it is ever mounted. Please also say what happens when the three corner areas
are not equal.
5. Space. Section 5 tries a solid angle and gives up. Either the theorem has a version for closed curves in
space or it does not. If it does, state and prove it, say what takes the place of 𝜋𝜈 for three balls on a tilting
tool axis, and compare with S-1 and S-2. Then say whether the plate rule also carries over to a rigid body
moving in space. If part of it is lost, say which part and why.

--- page 3 of 3 ---
3
6. Hypotheses. Several of the traces cross themselves, at least one has negative area, and traces on real
fixtures can have corners. Say what is assumed of the curves and what “area” means in such cases.
I would also like to see, at the end of the section, a table that sets the theorem’s value beside the measured
value for every run, including those now listed under “outside the rules”.
```

## JAMG-2026-0117\_manuscript\_as\_submitted.pdf

[Open the file](inputs/JAMG-2026-0117_manuscript_as_submitted.pdf) · PDF, 195 KB

```
--- page 1 of 4 ---
1
Journal of Applied Metrology and Geometry  |  Manuscript JAMG-2026-0117  |  submitted 9 March 2026
Area rules for closed traces of bars, arms and plates
Hassan Yazzie and Kayla Simpson
Metrology Development, Losantiville Gauge & Instrument Co., Norwood, Ohio
Abstract. When a bar, an arm or a plate is carried once round a closed path, the areas enclosed by the
traces of its points are related to one another. We give three rules for these areas that we use to check cir‐
cular-test and ring-gauge fixtures, and we compare them with 15 runs on a planar rig, one run on a rotary-
housing ring, and two runs on a five-axis machine. The rules hold to within the measurement uncertainty
for ordinary circuits of a fixed-length bar. We also report runs where they do not.
1 Introduction
A ball-bar or a multi-target plate gives its user several traces at once. Each trace is a closed curve and each
has an area that can be computed directly from the readings. If the area of one trace can be predicted from
the areas of the others, the prediction is a free check on the whole set-up: it uses every reading of the cir‐
cuit and it needs no reference artefact.
Such predictions are old. Holditch [1] showed in 1858 that if a chord of fixed length slides round a closed
curve with both ends on it, the point dividing the chord into parts 𝑎 and 𝑏 traces a second curve, and the
area between the two is 𝜋𝑎𝑏 whatever the first curve was. Broman [2] gives a modern account. Amsler’s
planimeter [3] measures an area from the roll of a wheel on an arm. Steiner [4] studied the areas traced by
the points of a moving plane, and the subject is treated in Blaschke and Müller [5]. In the shop we have
used three separate rules, one for bars, one for arms and one for plates. This paper sets them down and
tests them.
2 Definitions and rig
A trace is a closed curve 𝛾(𝑡) = (𝑥(𝑡), 𝑦(𝑡)), 0 ≤𝑡≤1, with 𝛾(0) = 𝛾(1). Its signed area is
𝐴(𝛾) = 1
2 ∮(𝑥𝑑𝑦−𝑦𝑑𝑥),
(1)
positive for a counter-clockwise circuit. A loop that is gone round twice counts twice. All targets on a fix‐
ture are read at the same instants, so their traces 𝛾1 , …, 𝛾𝑛 share the parameter 𝑡. We write 𝐴𝑖= 𝐴(𝛾𝑖).
The carried target 𝑃 sits at the weighted mean of the others,
𝛾𝑃(𝑡) = ∑
𝑖
𝑤𝑖𝛾𝑖(𝑡),
∑
𝑖
𝑤𝑖= 1,
(2)
and the quantity we measure is the deficit
𝐷= ∑
𝑖
𝑤𝑖𝐴𝑖−𝐴𝑃.
(3)
For a bar with ends 𝐸1 , 𝐸2 and 𝑃 at distances 𝑎 from 𝐸1 and 𝑏 from 𝐸2 , the weights are 𝑤1 = 𝑏/(𝑎+ 𝑏)
and 𝑤2 = 𝑎/(𝑎+ 𝑏). We write 𝜈 for the net number of counter-clockwise turns that the bar, arm or plate
makes in one circuit. It is a whole number and may be zero or negative.

--- page 2 of 4 ---
2
Runs were made on a granite table with an XY stage, a rotary table and interchangeable rings. Each circuit
has 3,600 synchronous readings, and areas are computed from the readings by the polygon formula. The
expanded uncertainty of an area or a deficit is 2 mm² (𝑘= 2). The telescoping bar TB-300 carries 𝑃 on a
pantograph, which holds it at a fixed fraction 𝑓 of the way from 𝐸1 to 𝐸2 while the length changes, so
that 𝑤1 = 1 −𝑓 and 𝑤2 = 𝑓. Its length and angle are logged with the targets.
Figure 1. Three of the runs. (a) Both ends of a 120 mm bar on one oval ring (black), and the trace of its midpoint (red). (b)
A telescoping bar that swings out and back: 𝐸1 black, 𝐸2 grey, 𝑃 red. (c) A plate whose three corners follow one rotary-
housing ring (black): plate centre (grey), hole 5 (red) and hole 7 (dashed). Scales in mm.
3 Three area rules
3.1 Rule A (bars)
If a bar of fixed length is carried once round a closed circuit and returns to its starting position, then
𝐷= 𝜋𝑎𝑏.
(4)
When both ends run on the same ring, 𝐴1 = 𝐴2 = 𝐴 and (4) is Holditch’s theorem, 𝐴−𝐴𝑃= 𝜋𝑎𝑏. The
argument in [1] uses a single ring. We have found the same value when the two ends follow different
curves, and we take (4) as holding there too. It follows that a target carried between the ends of a bar al‐
ways encloses less area than the weighted mean of the two ends.
If the bar telescopes, we put 𝑎 and 𝑏 equal to their mean values over the circuit.
3.2 Rule B (arms with a wheel)
Let an arm of length ℓ join a foot pin 𝐹 to a tracer pin 𝑇, and let a wheel with its axle along the arm be
mounted at distance 𝑐 from 𝐹 towards 𝑇. If the wheel rolls a net distance 𝑊, counted positive to the left of
the direction from 𝐹 to 𝑇, then
𝐴𝑇−𝐴𝐹= ℓ𝑊+ 𝜋𝜈( ℓ2 −2𝑐ℓ).
(5)
This is the working rule of the polar planimeter [3]. The last term is the constant that is added when the
pole lies inside the figure. For the derivation we refer to the usual picture, in which the area swept by the
arm is divided into thin parallelograms and sectors.

--- page 3 of 4 ---
3
3.3 Rule C (plates)
Let a rigid plate carry 𝑛 targets and let 𝑃 be at their centroid. In one ordinary circuit,
1
𝑛∑
𝑖
𝐴𝑖−𝐴𝑃= 𝜋𝑘2 ,
(6)
where 𝑘 is the radius of gyration about 𝑃 of equal masses placed at the targets. We found (6) by trial on
the corner plate and confirmed it on a four-hole plate. We do not have a derivation. We have not found a
form for unequal weights.
4 Results
4.1 Runs within the rules
Table 1 gives the measured deficits for the planar runs. For the arm runs the measured value is 𝐴𝑇−𝐴𝐹.
The sliding-chord runs H-1 to H-3 and the run F-1, with the ends on different curves, agree with Rule A.
Both arm runs agree with Rule B. Plates P-1 and P-3 agree with Rule C.
Table 1. Planar runs, areas in mm².
Run
Type
𝜈
Measured
Rule
Rule value
Difference
H-1
fixed bar
1
10,052.9
A
10,053.1
−0.2
H-2
fixed bar
1
11,309.9
A
11,309.7
0.1
H-3
fixed bar
1
29,451.7
A
29,452.4
−0.7
F-1
fixed bar
1
15,707.5
A
15,708.0
−0.5
F-2
fixed bar
0
0.4
A
15,708.0
−15,707.6
F-3
fixed bar
−1
−17,671.6
A
17,671.5
−35,343.1
F-4
fixed bar
2
45,238.5
A
22,619.5
22,619.0
T-1
telescoping bar
1
32,791.3
A
31,415.9
1,375.4
T-2
telescoping bar
1
22,685.8
A
22,579.4
106.4
T-3
telescoping bar
0
−5,476.8
A
28,352.9
−33,829.6
W-1
arm and wheel
0
11,941.1
B
11,941.9
−0.8
W-2
arm and wheel
1
243,441.9
B
243,441.8
0.1
P-1
plate
1
15,707.8
C
15,708.0
−0.1
P-2
plate
1
13,253.1
C
15,708.0
−2,454.8
P-3
plate
1
31,416.0
C
31,415.9
0.0
4.2 Runs outside the rules
In F-2 the bar swings out and back without completing a turn and the deficit vanishes. In F-3 the bar turns
clockwise, and in F-4 it turns twice. Rule A fails for all three. Rule A degrades when the bar telescopes: it
is wrong by 1,375 mm² in T-1 and by 106 mm² in T-2. In T-3 the carried target encloses more area than the
mean of the ends. The run was repeated with the same result. In P-2 the target is at the balance point for
weights in the ratio 2 : 1 : 1 and Rule C does not apply as it stands.
4.3 Holes that trace the same area as the corners
In run R-1 an equilateral plate, with corners 150 mm from its centre, was driven so that all three corners
follow the same rotary-housing ring. The corners enclose 74,455.8 mm² on average. Eight other holes

--- page 4 of 4 ---
4
were tracked (Table 2, coordinates in mm from the plate centre with corner 1 on the positive 𝑦 axis).
Holes 5 and 6 enclose the same area as the corners to within the uncertainty, though neither trace looks
like the ring. Hole 7, on the side tab, encloses more. We have no explanation for which holes match.
Table 2. Run R-1, areas in mm².
Hole
𝑥
𝑦
Area traced
Corner mean minus hole
1
0
0
3,770.1
70,685.7
2
75
0
21,441.0
53,014.8
3
0
−75
21,441.4
53,014.4
4
60
80
35,186.0
39,269.8
5
90
−120
74,455.8
0.0
6
−144
42
74,455.1
0.7
7
−120
120
94,248.1
−19,792.3
8
130
60
68,172.7
6,283.1
5 Five-axis machines
On a five-axis machine the tool axis tilts as it turns. Two runs were made on a customer’s trunnion ma‐
chine with three balls on the tool axis, 𝑎= 100 mm and 𝑏= 50 mm, and with the axis held at a constant
tilt 𝛽 from 𝑍 through one full turn. Areas were taken from the traces projected on the XY plane. The
deficits were 1,052.0 mm² at 𝛽= 15° and 3,927.2 mm² at 𝛽= 30°. Rule A would give 15,708.0 mm² in
both. We tried replacing 𝜋 by half the solid angle of the cone swept by the axis and then by the whole of
it. The whole solid angle 2𝜋(1 −cos 𝛽) gives 1,070.5 and 4,208.9 mm², which is near at 15° but well off
at 30°. The right factor is left for later work.
6 Conclusion
Rules A, B and C are simple, use every reading in the circuit and need no artefact. Within their range they
hold to about 1 mm² on areas of up to 345,000 mm². Their range is not yet fully understood.
References
[1] H. Holditch, Geometrical theorem, Quarterly Journal of Pure and Applied Mathematics 2 (1858) 38.
[2] A. Broman, Holditch’s theorem, Mathematics Magazine 54 (1981) 99–108.
[3] J. Amsler, Ueber die mechanische Bestimmung des Flächeninhaltes, der statischen Momente und der
Trägheitsmomente ebener Figuren, Vierteljahrsschrift der Naturforschenden Gesellschaft in Zürich 1
(1856) 41–70.
[4] J. Steiner, Von dem Krümmungs-Schwerpuncte ebener Curven, Journal für die reine und angewandte
Mathematik 21 (1840) 33–63.
[5] W. Blaschke and H. R. Müller, Ebene Kinematik, Oldenbourg, München, 1956.
```

## trace\_area\_runs.xlsx

[Open the file](inputs/trace_area_runs.xlsx) · Excel workbook, 40 KB

**Sheet: Notes**

- Closed-trace area runs, Oct 2025 - Feb 2026
- Losantiville Gauge &amp; Instrument Co., Metrology Development, Bay 4      H. Yazzie
- Areas in mm2, lengths in mm, angles in degrees.
- Every area is the signed area of the closed trace, counter-clockwise positive, from 3,600 synchronous readings per circuit. Loops count as many times as they are gone round.
- Expanded uncertainty of any area or deficit: 2 mm2 (k = 2). Wheel roll: 0.005 mm.
- nu = net counter-clockwise turns of the bar, arm or plate in one circuit.
- Deficit = weighted mean of the end (or corner) areas minus the area of the carried target P, with the weights that place P.
- Fixed bars: P is a from E1 and b from E2, so the weights are b/(a+b) on E1 and a/(a+b) on E2.
- Telescoping bar TB-300: the pantograph keeps P at the fraction f of the way from E1 to E2 whatever the length. Weights 1-f and f.
- Telescoping bar: 'Rule A' column uses the mean logged length. The full length and angle log for the three runs is on sheet 'Bar log' (every 10th reading).
- Arm runs: F = foot (guided) pin, T = tracer pin, wheel axle on the arm at distance c from F towards T. Minus = wheel behind F. Roll W positive to the left of F-&gt;T.
- Plates: hole coordinates in the plate's own frame, calibrated to 0.001 mm.
- R-1: all three corners ride the rotary-housing ring (generating radius 150, eccentricity 20). Fixture FX-118.
- Tilt runs: customer's five-axis trunnion machine, laser tracker. Areas are of the traces projected on the machine XY plane. Axis held at constant tilt beta from Z, one full turn about Z. G1, G2 gauge balls on the tool axis, P between them.
- 2026-03-02  F-2, F-3, F-4 checked again for wiring of the angle encoder. Encoder is right. HY

**Sheet: Bar runs**

| Two-ended bars, target P carried between the ends |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | Track / fixture | nu | a (E1 to P) | b (P to E2) | f = a/(a+b) | Mean length | Area E1 | Area E2 | Area P | Deficit measured | Rule A<br>pi a b | Measured minus Rule A | Remarks |
| H-1 | 2025-10-07 | Oval ring 440 x 300 | 1 | 40 | 80 | 0.3333 | 120 | 103672 | 103673 | 93619.5 | 10052.9 | 10053.1 | -0.1965 |   |
| H-2 | 2025-10-07 | Oval ring 440 x 300 | 1 | 60 | 60 | 0.5 | 120 | 103673 | 103673 | 92362.9 | 11309.9 | 11309.7 | 0.1164 |   |
| H-3 | 2025-10-09 | Egg ring (cam 22-B) | 1 | 75 | 125 | 0.375 | 200 | 112682 | 112682 | 83230.5 | 29451.7 | 29452.4 | -0.7311 |   |
| F-1 | 2025-10-21 | XY stage + rotary table | 1 | 50 | 100 | 0.3333 | 150 | 15982.7 | 151804 | 45549 | 15707.5 | 15708 | -0.4633 |   |
| F-2 | 2025-10-21 | XY stage + rotary table | 0 | 50 | 100 | 0.3333 | 150 | 24489.9 | 39707.9 | 29562.2 | 0.3667 | 15708 | -15707.6 | Bar swings out and back |
| F-3 | 2025-10-22 | XY stage + rotary table | -1 | 75 | 75 | 0.5 | 150 | 22354.3 | -41543.3 | 8077.1 | -17671.6 | 17671.5 | -35343.1 | Table run clockwise, stage counter-clockwise |
| F-4 | 2025-10-22 | XY stage + rotary table | 2 | 60 | 120 | 0.3333 | 180 | 37569.9 | 252827 | 64083.9 | 45238.5 | 22619.5 | 22619 | Two table turns per stage circuit |
| T-1 | 2026-01-14 | Telescoping bar TB-300, pantograph target carrier | 1 |   |   | 0.5 | 200 | 21180 | 257125 | 106361 | 32791.3 | 31415.9 | 1375.37 |   |
| T-2 | 2026-01-14 | Telescoping bar TB-300, pantograph target carrier | 1 |   |   | 0.3 | 185 | 20929.9 | 220764 | 58194.4 | 22685.8 | 22579.4 | 106.408 |   |
| T-3 | 2026-01-15 | Telescoping bar TB-300, pantograph target carrier | 0 |   |   | 0.5 | 190 | 33703.3 | 45474.8 | 45065.8 | -5476.75 | 28352.9 | -33829.6 | Wrong way round. Re-run 2026-01-16, same result. HY |

**Sheet: Arm runs**

| Arm with measuring wheel |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | nu | Arm length l | Wheel offset c | Wheel roll W | Area F | Area T | T minus F | Rule B<br>l W + pi nu (l^2 - 2 c l) | Measured minus Rule B | Remarks |
| W-1 | 2025-11-12 | 0 | 160 | 30 | 74.637 | 0.2 | 11941.3 | 11941.1 | 11941.9 | -0.82 | Pole outside the figure |
| W-2 | 2025-11-12 | 1 | 160 | -25 | 861.777 | 101788 | 345229 | 243442 | 243442 | 0.0668 | Pole inside the figure; wheel behind the foot pin |

**Sheet: Plate runs**

| Rigid plates, target P inside. One line per hole |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | Plate | nu | Hole | x | y | Weight | Area | Deficit measured | Rule C<br>pi k^2 (equal weights) | Measured minus Rule C | Remarks |
| P-1 | 2025-11-19 | Corner plate 90-120-150 | 1 | Q1 | 0 | 0 | 0.3333 | 50921 |   |   |   |   |
| P-1 | 2025-11-19 | Corner plate 90-120-150 | 1 | Q2 | 90 | 0 | 0.3333 | 148250 |   |   |   |   |
| P-1 | 2025-11-19 | Corner plate 90-120-150 | 1 | Q3 | 0 | 120 | 0.3333 | 90618.6 |   |   |   |   |
| P-1 | 2025-11-19 | Corner plate 90-120-150 | 1 | P | 30 | 40 |   | 80888.8 | 15707.8 | 15708 | -0.1299 | Target at centroid |
| P-2 | 2025-11-19 | Corner plate 90-120-150 | 1 | Q1 | 0 | 0 | 0.5 | 52360.8 |   |   |   |   |
| P-2 | 2025-11-19 | Corner plate 90-120-150 | 1 | Q2 | 90 | 0 | 0.25 | 150486 |   |   |   |   |
| P-2 | 2025-11-19 | Corner plate 90-120-150 | 1 | Q3 | 0 | 120 | 0.25 | 95826.5 |   |   |   |   |
| P-2 | 2025-11-19 | Corner plate 90-120-150 | 1 | P | 22.5 | 30 |   | 74505.5 | 13253.1 | 15708 | -2454.81 | Target at balance point for 2:1:1 |
| P-3 | 2025-11-20 | Four-hole plate 160 x 120 | 1 | Q1 | -80 | -60 | 0.25 | 21343.7 |   |   |   |   |
| P-3 | 2025-11-20 | Four-hole plate 160 x 120 | 1 | Q2 | 80 | -60 | 0.25 | 160720 |   |   |   |   |
| P-3 | 2025-11-20 | Four-hole plate 160 x 120 | 1 | Q3 | 80 | 60 | 0.25 | 164273 |   |   |   |   |
| P-3 | 2025-11-20 | Four-hole plate 160 x 120 | 1 | Q4 | -80 | 60 | 0.25 | 24896.6 |   |   |   |   |
| P-3 | 2025-11-20 | Four-hole plate 160 x 120 | 1 | P | 0 | 0 |   | 61392.4 | 31416 | 31415.9 | 0.0485 | Target at centre |

**Sheet: R-1 holes**

| Run R-1, 2025-12-03. Equilateral plate, corners 150.000 from plate centre, nu = 1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Hole | x | y | Area | Corner mean minus hole | Remarks |
| Corner 1 | 0 | 150 | 74456 |   |   |
| Corner 2 | -129.904 | -75 | 74456.4 |   |   |
| Corner 3 | 129.904 | -75 | 74455 |   |   |
| 1 | 0 | 0 | 3770.1 | 70685.7 | Plate centre |
| 2 | 75 | 0 | 21441 | 53014.8 |   |
| 3 | 0 | -75 | 21441.4 | 53014.4 |   |
| 4 | 60 | 80 | 35186 | 39269.8 |   |
| 5 | 90 | -120 | 74455.8 | 0 | Same as the corners? |
| 6 | -144 | 42 | 74455.1 | 0.7 | Same again |
| 7 | -120 | 120 | 94248.1 | -19792.3 | On the side tab. Bigger than the corners |
| 8 | 130 | 60 | 68172.7 | 6283.1 |   |

**Sheet: Tilt runs**

| Five-axis tilt runs, projected on XY |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | Tilt beta | a (G1 to P) | b (P to G2) | Area G1 | Area G2 | Area P | Deficit measured | Rule A<br>pi a b | Solid angle try<br>a b 2 pi (1 - cos beta) | Remarks |
| S-1 | 2026-02-18 | 15 | 100 | 50 | 24215.4 | 50296.4 | 40550.7 | 1052.03 | 15708 | 1070.47 | Solid angle close but not inside the uncertainty |
| S-2 | 2026-02-18 | 30 | 100 | 50 | 32830.1 | 98558.6 | 72721.9 | 3927.2 | 15708 | 4208.94 | Solid angle well off |

**Sheet: Bar log**

| TB-300 length and angle log, E1 to E2, every 10th reading. Angle is unwrapped. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| T-1 |   |   | T-2 |   |   | T-3 |   |   |
| Reading | Angle, deg | Length, mm | Reading | Angle, deg | Length, mm | Reading | Angle, deg | Length, mm |
| 1 | 21.652 | 231.771 | 1 | 41.22 | 222.141 | 1 | 17.189 | 149.429 |
| 2 | 22.835 | 231.138 | 2 | 42.379 | 222.578 | 2 | 17.939 | 149.253 |
| 3 | 24.017 | 230.494 | 3 | 43.531 | 223.005 | 3 | 18.688 | 149.085 |
| 4 | 25.198 | 229.834 | 4 | 44.676 | 223.419 | 4 | 19.438 | 148.922 |
| 5 | 26.376 | 229.161 | 5 | 45.813 | 223.822 | 5 | 20.186 | 148.766 |
| 6 | 27.555 | 228.477 | 6 | 46.942 | 224.213 | 6 | 20.934 | 148.615 |
| 7 | 28.73 | 227.78 | 7 | 48.064 | 224.593 | 7 | 21.681 | 148.472 |
| 8 | 29.904 | 227.073 | 8 | 49.18 | 224.96 | 8 | 22.425 | 148.336 |
| 9 | 31.078 | 226.354 | 9 | 50.286 | 225.315 | 9 | 23.169 | 148.207 |
| 10 | 32.248 | 225.625 | 10 | 51.385 | 225.658 | 10 | 23.911 | 148.085 |
| 11 | 33.415 | 224.887 | 11 | 52.476 | 225.987 | 11 | 24.65 | 147.971 |
| 12 | 34.583 | 224.139 | 12 | 53.562 | 226.306 | 12 | 25.388 | 147.865 |
| 13 | 35.748 | 223.384 | 13 | 54.637 | 226.612 | 13 | 26.123 | 147.768 |
| 14 | 36.912 | 222.622 | 14 | 55.706 | 226.903 | 14 | 26.855 | 147.679 |
| 15 | 38.072 | 221.852 | 15 | 56.766 | 227.184 | 15 | 27.585 | 147.599 |
| 16 | 39.23 | 221.075 | 16 | 57.818 | 227.451 | 16 | 28.311 | 147.527 |
| 17 | 40.388 | 220.292 | 17 | 58.864 | 227.705 | 17 | 29.034 | 147.467 |
| 18 | 41.542 | 219.504 | 18 | 59.902 | 227.946 | 18 | 29.754 | 147.414 |
| 19 | 42.694 | 218.712 | 19 | 60.931 | 228.174 | 19 | 30.468 | 147.372 |
| 20 | 43.845 | 217.915 | 20 | 61.952 | 228.389 | 20 | 31.178 | 147.34 |
| 21 | 44.993 | 217.115 | 21 | 62.965 | 228.591 | 21 | 31.886 | 147.318 |
| 22 | 46.136 | 216.314 | 22 | 63.971 | 228.779 | 22 | 32.588 | 147.308 |
| 23 | 47.28 | 215.509 | 23 | 64.97 | 228.954 | 23 | 33.287 | 147.308 |
| 24 | 48.42 | 214.703 | 24 | 65.959 | 229.116 | 24 | 33.979 | 147.32 |
| 25 | 49.558 | 213.895 | 25 | 66.943 | 229.264 | 25 | 34.667 | 147.345 |
| 26 | 50.694 | 213.088 | 26 | 67.916 | 229.399 | 26 | 35.349 | 147.379 |
| 27 | 51.825 | 212.281 | 27 | 68.884 | 229.52 | 27 | 36.026 | 147.426 |
| 28 | 52.956 | 211.475 | 28 | 69.843 | 229.627 | 28 | 36.698 | 147.487 |
| 29 | 54.084 | 210.671 | 29 | 70.793 | 229.721 | 29 | 37.363 | 147.56 |
| 30 | 55.209 | 209.869 | 30 | 71.735 | 229.802 | 30 | 38.022 | 147.644 |
| 31 | 56.33 | 209.069 | 31 | 72.672 | 229.869 | 31 | 38.674 | 147.745 |
| 32 | 57.45 | 208.273 | 32 | 73.599 | 229.921 | 32 | 39.321 | 147.857 |
| 33 | 58.566 | 207.48 | 33 | 74.519 | 229.96 | 33 | 39.961 | 147.983 |
| 34 | 59.68 | 206.691 | 34 | 75.43 | 229.988 | 34 | 40.592 | 148.123 |
| 35 | 60.79 | 205.907 | 35 | 76.335 | 230 | 35 | 41.219 | 148.277 |
| 36 | 61.898 | 205.129 | 36 | 77.233 | 229.998 | 36 | 41.837 | 148.446 |
| 37 | 63.002 | 204.356 | 37 | 78.122 | 229.982 | 37 | 42.447 | 148.63 |
| 38 | 64.104 | 203.589 | 38 | 79.003 | 229.952 | 38 | 43.05 | 148.827 |
| 39 | 65.203 | 202.832 | 39 | 79.878 | 229.91 | 39 | 43.645 | 149.041 |
| 40 | 66.299 | 202.08 | 40 | 80.743 | 229.853 | 40 | 44.232 | 149.27 |
| 41 | 67.392 | 201.336 | 41 | 81.603 | 229.783 | 41 | 44.81 | 149.515 |
| 42 | 68.48 | 200.601 | 42 | 82.454 | 229.701 | 42 | 45.381 | 149.776 |
| 43 | 69.566 | 199.874 | 43 | 83.298 | 229.602 | 43 | 45.943 | 150.051 |
| 44 | 70.651 | 199.157 | 44 | 84.136 | 229.492 | 44 | 46.495 | 150.344 |
| 45 | 71.73 | 198.45 | 45 | 84.965 | 229.368 | 45 | 47.039 | 150.652 |
| 46 | 72.808 | 197.752 | 46 | 85.788 | 229.229 | 46 | 47.574 | 150.977 |
| 47 | 73.88 | 197.064 | 47 | 86.602 | 229.077 | 47 | 48.099 | 151.318 |
| 48 | 74.952 | 196.388 | 48 | 87.41 | 228.913 | 48 | 48.616 | 151.677 |
| 49 | 76.018 | 195.723 | 49 | 88.211 | 228.735 | 49 | 49.123 | 152.051 |
| 50 | 77.082 | 195.07 | 50 | 89.005 | 228.543 | 50 | 49.621 | 152.444 |
| 51 | 78.142 | 194.428 | 51 | 89.793 | 228.338 | 51 | 50.108 | 152.852 |
| 52 | 79.2 | 193.798 | 52 | 90.573 | 228.12 | 52 | 50.585 | 153.277 |
| 53 | 80.254 | 193.182 | 53 | 91.346 | 227.888 | 53 | 51.051 | 153.72 |
| 54 | 81.304 | 192.577 | 54 | 92.112 | 227.644 | 54 | 51.508 | 154.181 |
| 55 | 82.351 | 191.986 | 55 | 92.872 | 227.388 | 55 | 51.954 | 154.658 |
| 56 | 83.394 | 191.407 | 56 | 93.625 | 227.117 | 56 | 52.39 | 155.152 |
| 57 | 84.435 | 190.843 | 57 | 94.372 | 226.834 | 57 | 52.814 | 155.665 |

… (303 more rows in the original file)
