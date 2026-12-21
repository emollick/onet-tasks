# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lab7\_Banks\_B.pdf

[Open the file](inputs/Lab7_Banks_B.pdf) · PDF, 121 KB

```
--- page 1 of 3 ---
1
Lab 7 - Compound Pendulum
Billy Banks (partner Scott Yazzie)
Bench 6, bar 6, 11/4/2026
What we did
We hung a steel bar on a knife edge and timed how long it took to swing back and forth 20 times. We
did this for nine holes, three times each. The release angle was 10 degrees from the stop pin. h is the
distance from the stamped line in the middle of the bar to the bearing edge of the hole we hung it from.
Derivation
Gravity pulls on the center of mass, and the torque about the pivot is
For small angles sin θ = θ, so
That is simple harmonic motion with ω = √(Mgh/I), so T = 2π√(I/Mgh). The bar is a rod swinging about a
point away from its center, so by the parallel axis theorem
Putting this in terms of the radius of gyration gives
which is the equation in the handout. Squaring both sides and multiplying by h gives
So if you plot T2h up and h2 across, slope = 4π2/g and intercept = 4π2k2/g.
Data
Hole
h (m)
Run 1 (s)
Run 2 (s)
Run 3 (s)
Average (s)
Std dev (s)
1
0.050
52.862
52.852
52.849
52.854
0.007
2
0.100
38.985
38.968
38.976
38.976
0.009
3
0.150
33.887
33.871
33.882
33.880
0.008
4
0.200
31.685
31.667
31.655
31.669
0.015
5
0.250
30.805
30.791
30.805
30.800
0.008
6
0.300
30.656
30.660
30.567
30.628
0.053
7
0.350
30.915
30.930
30.914
30.920
0.009
8
0.400
31.446
31.447
31.454
31.449
0.004
9
0.450
32.148
32.146
32.124
32.139
0.013
The period is the average divided by 20. Then I corrected for the angle. 10 degrees = 0.1745 rad, so 1 +
θ2/16 = 1.0019, and I divided each period by that.

--- page 2 of 3 ---
2
Hole
T (s)
T corrected (s)
h2 (m2)
T2h (m s2)
Off the line by
1
2.64272
2.63769
0.0025
0.34787
+0.00014
2
1.94882
1.94511
0.0100
0.37835
+0.00026
3
1.69400
1.69078
0.0225
0.42881
+0.00013
4
1.58345
1.58044
0.0400
0.49956
+0.00004
5
1.54002
1.53709
0.0625
0.59066
+0.00008
6
1.53138
1.52847
0.0900
0.70087
-0.00102
7
1.54598
1.54305
0.1225
0.83335
-0.00009
8
1.57245
1.56946
0.1600
0.98528
+0.00006
9
1.60697
1.60391
0.2025
1.15764
+0.00040
Graph
Slope = 4.0476 ± 0.0022, intercept = 0.3376.
The last column of the table shows how far each point is from the line. Most are 0.0005 or less. Hole 6
is low by 0.0010, a lot more than the rest. I think that one was a bad release, I probably pushed the bar
a little. I left it in because you shouldn't throw data away.
Results
g = 4π2/4.0476 = 9.754 m/s2
k = √(0.3376/4.0476) = 0.2888 m, and it should be 0.289 m so that's good.
The uncertainty in the slope is 0.0022, so the uncertainty in g is ± 0.002.
g = 9.754 ± 0.002 m/s2

--- page 3 of 3 ---
3
Discussion
I got 9.754 and the real value is 9.81, so I'm 0.6% low. That's pretty close for a bar on a knife edge.
The main reason it came out low is air resistance. The bar is pushing through the air the whole time and
that slows it down, so the period is too long and g comes out too small. There's also friction where the
bar sits on the knife edge, which does the same thing. If we did it in a vacuum I think we'd get a lot
closer to 9.81. The photogate was very accurate so I don't think the timing was a problem.
Post-lab questions
Q1. The period is shortest when h = k, which is 0.289 m. It would be a bad place to put the pivot. The
bar is moving fastest there, so a small mistake in h makes a bigger difference in the time.
Q2. The period falls. The putty makes the bar heavier, so gravity pulls on it harder and it swings faster.
Q3. 10 degrees. Below that sin θ = θ works, and the handout says 10 is where the pin goes.
```

## Lab7\_Campbell\_P.pdf

[Open the file](inputs/Lab7_Campbell_P.pdf) · PDF, 85 KB

```
--- page 1 of 2 ---
1
Lab 7
Paul Campbell, bench 3 with Ben Guerrero
Release pin 10 deg. h from the stamped line to the edge the hole hangs on. We finished side A early so we
turned the bar over and did side B as well, 54 runs in all.
Times for 20 swings, s
hole
h m
A run 1
A run 2
A run 3
A mean
B run 1
B run 2
B run 3
B mean
1
0.050
52.976
52.979
52.991
52.982
52.278
52.295
52.283
52.285
2
0.100
38.931
38.912
38.932
38.925
38.710
38.728
38.735
38.724
3
0.150
33.810
33.812
33.799
33.807
33.706
33.715
33.718
33.713
4
0.200
31.563
31.592
31.585
31.580
31.553
31.543
31.543
31.546
5
0.250
30.719
30.702
30.710
30.710
30.701
30.684
30.709
30.698
6
0.300
30.554
30.551
30.560
30.555
30.566
30.555
30.558
30.560
7
0.350
30.825
30.835
30.833
30.831
30.839
30.835
30.842
30.839
8
0.400
31.357
31.358
31.348
31.354
31.358
31.378
31.365
31.367
9
0.450
32.052
32.033
32.026
32.037
32.073
32.066
32.041
32.060
Runs at one hole spread by about 0.009 s (standard deviation).
The two sides don't match
period and h, both sides
If the middle of the bar is where the line says it is, A and B should be the same at every hole. At hole 1 side
B is 34.8 ms per swing shorter than side A. That is way more than the spread. The difference gets smaller,
goes through zero near 0.29 and changes sign after that. A wrong h does exactly this, since T falls with h
before the minimum and rises after. So the balance point is not on the line. Solving for the shift from holes 1
to 4 I get 0.7 mm toward end A. Hole 1 side A is really 49.3 mm from the balance point and hole 1 side B is
50.7 mm.
A straight line through side A only would have this built into the slope, and a fit to side B would be out the
other way. So I did not do the line.

--- page 2 of 2 ---
2
What I did instead
Moment of inertia about the pivot is M(k2 + h2) by parallel axes, and the handout gives T. So for any pivot h
T2 g/4π2 = k2 + h2. Write it for a hole at h1 on one side and one at h2 on the other and subtract. k goes
away:
The second line is the same thing split up. h1 + h2 is the distance from one hole to the other right through
the bar. It doesn't care where the balance point is. Only h1 - h2 does, and that term is tiny if the two periods
are close. So pick pairs, one from each side, with nearly equal periods. Holes 8 and 4, and holes 7 and 5.
Each can be done two ways round, which flips the sign of what is left of the shift.
Periods first divided by 1 + θ2/16 = 1.00190 for the 10 deg release.
pair
h1+h2 m
T1 s
T2 s
sum term
difference
term
g
A8 and B4
0.600
1.56474
1.57432
8.21148
-0.15039
9.7948
B8 and A4
0.600
1.56537
1.57600
8.22359
-0.16696
9.8002
A7 and B5
0.600
1.53862
1.53198
7.85721
0.20381
9.7949
B7 and A5
0.600
1.53900
1.53260
7.86232
0.19672
9.7973
The other holes are left out of g because they have no partner with a close period, so the difference term
gets big and the shift comes back in. They are used for the shift and for k.
Mean g = 9.79681. The four pairs share no runs, so standard deviation over root 4 = 0.0013.
k from each of holes 3 to 9, averaging A and B so the shift drops out: k = 0.2884 ± 0.0001 m. The size of
the bar gives about 0.288 to 0.289.
g = 9.79681 ± 0.0013 m/s2, k = 0.2884 ± 0.0001 m
Is it right?
It is 0.013 below 9.81 and my uncertainty is 0.001 from scatter. The pin could be half a degree off, which
would be another 0.004. So call it about 3 times the uncertainty. I don't think that's luck. The two things that
were big enough to matter are the shift (0.09 between side A and side B slopes, I checked) and the angle
(0.04), and both are taken out. Air drag and knife edge friction are nowhere near, the swing hardly dies
down in 20. I would sooner report it low than talk it up to 9.81.
Questions
1. Shortest at h = k, 0.289. From T2 ∝ k2/h + h. Good place if h is rough, because the curve is flat there and
T doesn't react to h. Side A and side B agree there for the same reason.
2. Falls. Think of a really big lump. Then it's just a lump hanging 0.25 m below the pivot, a simple
pendulum, about 1.0 s. The bar is 1.53 s. A small lump takes it a little way toward 1.0. The lump adds to
the pull like the bar does but it has no spread of its own, so less inertia for its weight.
3. g goes wrong by twice what T does, θ2/8 = 0.001, θ = 0.089 rad, 5 deg (5.1).
```

## Lab7\_Garcia\_C.pdf

[Open the file](inputs/Lab7_Garcia_C.pdf) · PDF, 161 KB

```
--- page 1 of 3 ---
1
Measuring g with a Compound Pendulum
Charles Garcia | PHYS 125 | Lab 7 | November 11, 2026
Lab partner: Juan Matthews
Summary
The acceleration due to gravity was measured by timing a steel bar swinging from nine different pivot
points. The result was g = 9.81 m/s2 ± 0.01%, an essentially perfect match to the accepted value of 9.81
m/s2. The radius of gyration was k = 0.2888 m.
Theory
Let the bar have mass M and hang from a pivot a distance h from its center of mass. Displace it by an
angle θ. The torque of gravity about the pivot is Mgh sin θ, so Newton's second law for rotation gives
From the parallel axis theorem the moment of inertia about the pivot is I = M(k2 + h2). For small angles sin
θ ≈ θ, which turns this into
This is the equation of simple harmonic motion with ω2 = gh/(k2 + h2). Since T = 2π/ω,
A graph of T2h against h2 is therefore a straight line with slope 4π2/g and intercept 4π2k2/g.
Method and data
We worked at bench 1. The bar was released from the stop pin at 10° and timed over 20 swings with the
photogate. The distance h was taken from the stamped center line to the bearing edge of each hole.
Three runs were averaged at every hole, then divided by 20 to give the period.
A pendulum swinging through a finite angle has a slightly longer period than the small-angle formula
predicts. The factor is 1 + θ2/12 with θ in radians, which is 1.00254 for 10°. Each measured period was
divided by this factor to give the small-angle period T0 used in the graph.
Table 1. Timing data and reduced quantities.
Hole
h (m)
Mean time for
20 (s)
T (s)
T0 (s)
h2 (m2)
T0
2h (m·s2)
1
0.050
52.727
2.6363
2.6297
0.0025
0.3458
2
0.100
38.862
1.9431
1.9382
0.0100
0.3757
3
0.150
33.800
1.6900
1.6857
0.0225
0.4262
4
0.200
31.595
1.5797
1.5757
0.0400
0.4966
5
0.250
30.731
1.5365
1.5326
0.0625
0.5872
6
0.300
30.575
1.5288
1.5249
0.0900
0.6976
7
0.350
30.854
1.5427
1.5388
0.1225
0.8288
8
0.400
31.370
1.5685
1.5645
0.1600
0.9791
9
0.450
32.065
1.6033
1.5992
0.2025
1.1509

--- page 2 of 3 ---
2
Analysis
Figure 1. The straight line predicted by theory.
The trendline has slope 4.0246 s2/m and intercept 0.3356 m·s2. Then
The coefficient of determination is R2 = 0.999999. A value this close to 1 shows that the data are almost
perfect and that the theory describes the bar completely.
Uncertainty
The uncertainty in g was found by comparing the result with the accepted value:
The final result is therefore g = 9.81 m/s2 ± 0.01%.
Discussion
The percent error of 0.01% is far below the 5% usually considered acceptable in an introductory lab. The
experiment confirms the accepted value of 9.81 m/s2. The finite-angle correction was an important part
of this success, because without it the result would have been 9.76 m/s2.
No significant sources of error remain. The photogate removed human reaction time, and the knife edge
had very little friction. Any leftover difference is due to rounding.

--- page 3 of 3 ---
3
Post-lab questions
Q1. Differentiating the period with respect to h and setting the result to zero gives h = k, about 0.289 m
for our bar. This would be a good place for the pivot. The period is shortest there, so the bar completes
more swings in a given time and the timing is more precise.
Q2. The period stays the same. The putty is placed at the center of mass, so the center of mass does not
move and h is unchanged. Adding mass increases the torque and the inertia in the same proportion, and
mass cancels from the period formula, exactly as it does for a simple pendulum.
Q3. Because g depends on 1/T2, the fractional effect on g is twice the effect on T. With the correction
used above this is θ2/6. Setting θ2/6 = 0.001 gives θ = 0.0775 rad, which is 4.4°.
```

## Lab7\_Guerrero\_B.pdf

[Open the file](inputs/Lab7_Guerrero_B.pdf) · PDF, 129 KB

```
--- page 1 of 3 ---
1
Lab 7 Report: Compound Pendulum
Benjamin Guerrero
PHYS 125, Harborline section
Partner: Paul Campbell Bench 3, Bar 3 Date of lab: 11/4/26
Introduction
The goal of this lab was to measure g using a steel bar as a compound pendulum. Unlike a simple
pendulum, the mass of the bar is spread out, so the moment of inertia has to be included. By measuring
the period at different pivot positions, both g and the radius of gyration k can be found from one straight
line.
Theory
When the bar is turned by an angle θ, the weight acts at the center of mass and produces a torque which
tries to bring the bar back:
The moment of inertia about the pivot comes from the parallel axis theorem:
Using τ = Iα:
M cancels. This is simple harmonic motion, with
Squaring and multiplying by h gives T2h = (4π2/g)h2 + (4π2/g)k2, which is y = mx + b. The slope is m = 4π2/g
and the intercept is b = 4π2k2/g, so g = 4π2/m and k = √(b/m).
Procedure
We used bar 3. The stop pin on our bench was at 10 degrees. For each of the nine holes on side A, the bar
was hung on the knife edge, pulled back to the stop pin and released. The timer recorded 20 swings. We
did three runs at each hole. The distance h was measured from the stamped center line to the bearing
edge of the hole, as the handout says.
Data
Table 1: Time for 20 swings. The uncertainty is the standard deviation of the three runs.
Hole
h (m)
Run 1 (s)
Run 2 (s)
Run 3 (s)
Average (s)
Uncertainty
(s)
Period T (s)
1
0.050
52.976
52.979
52.991
52.982
0.008
2.6491
2
0.100
38.931
38.912
38.932
38.925
0.011
1.9462
3
0.150
33.810
33.812
33.799
33.807
0.007
1.6903

--- page 2 of 3 ---
2
Hole
h (m)
Run 1 (s)
Run 2 (s)
Run 3 (s)
Average (s)
Uncertainty
(s)
Period T (s)
4
0.200
31.563
31.592
31.585
31.580
0.015
1.5790
5
0.250
30.719
30.702
30.710
30.710
0.009
1.5355
6
0.300
30.554
30.551
30.560
30.555
0.005
1.5277
7
0.350
30.825
30.835
30.833
30.831
0.005
1.5415
8
0.400
31.357
31.358
31.348
31.354
0.006
1.5677
9
0.450
32.052
32.033
32.026
32.037
0.013
1.6019
Table 2: Values plotted.
Hole
h2 (m2)
T2h (m s2)
1
0.0025
0.3509
2
0.0100
0.3788
3
0.0225
0.4286
4
0.0400
0.4986
5
0.0625
0.5895
6
0.0900
0.7002
7
0.1225
0.8317
8
0.1600
0.9831
9
0.2025
1.1547
Graph
Figure 1: Straight line graph from Excel.

--- page 3 of 3 ---
3
Results
The LINEST function gave a slope of 4.0269 ± 0.0054 s2/m and an intercept of 0.3385 ± 0.0006 m s2.
g = 4π2 / 4.0269 = 9.804 m/s2
The fractional uncertainty in g is the same as the fractional uncertainty in the slope, 0.0054/4.0269 =
0.13%, so Δg = 0.013 m/s2.
g = 9.804 ± 0.013 m/s2
k = 0.2899 ± 0.0003 m
Discussion
My value of g is 9.804 ± 0.013 m/s2. The accepted value of 9.81 is inside this range, so the experiment
agrees with the accepted value. The R2 value of 1.0000 shows that all nine points fall on the line, so the
theory is correct and h was measured properly.
The handout mentions a correction for large amplitude. I did not use it because 10 degrees counts as a
small angle and the result already agrees with the accepted value.
The remaining difference of 0.006 m/s2 could come from air resistance, which slows the bar down, and
from human reaction time when starting and stopping the timer. Friction at the knife edge could also have
an effect. To improve the experiment we could do more runs at each hole.
Post-Lab Questions
Q1. From my data the shortest period is at hole 6, so h = 0.30 m. It would be a good place to put the pivot
if h is hard to measure. Around the minimum the period barely changes when h changes, so being off by a
little in h would not matter much.
Q2. It stays the same. M cancels out in the theory section above, so the period does not depend on how
heavy the bar is. Since the putty is at the center of mass, h does not change either.
Q3. The correction is θ2/16. Setting θ2/16 = 0.001 gives θ2 = 0.016, θ = 0.126 rad = 7.2 degrees.
```

## Lab7\_James\_C.pdf

[Open the file](inputs/Lab7_James_C.pdf) · PDF, 174 KB

```
--- page 1 of 3 ---
1
Determination of g Using a Compound Pendulum
Carmen James
PHYS 125, Laboratory 7. Bench 4, bar 4. Performed November 4, 2026.
Abstract. The period of a uniform steel bar was measured at nine pivot positions. A linear fit of T2h against
h2 gives g = 9.8102 ± 0.0001 m/s2 and k = 0.28877 ± 0.00001 m. The result agrees with the accepted value.
1. Theory
The equation of motion follows from energy conservation. Measure the angle θ from the vertical and take
the zero of potential energy at the equilibrium position. With the moment of inertia about the pivot given by
the parallel axis theorem, I = M(k2 + h2), the total energy is
Since E is constant, dE/dt = 0, and dividing by the angular velocity gives
For small oscillations sin θ ≈ θ. The motion is then simple harmonic with
Squaring and rearranging,
so a plot of T2h against h2 is linear. The slope m = 4π2/g determines g, and the ratio of intercept to slope is
k2.
2. Method
I worked alone at bench 4. The release stop was set at 10°. The bar was hung from each of the nine holes on
side A in turn. The distance h was taken from the stamped centre line to the bearing edge of the hole.
Twenty complete swings were timed with the photogate, and three runs were recorded at each hole. The bar
was allowed to come fully to rest between runs so that each release was made under identical conditions.
3. Data
Table 1. Time for 20 swings at each hole.
Hole
h (m)
Run 1 (s)
Run 2 (s)
Run 3 (s)
Mean (s)
Std. error (s)
T (s)
1
0.050
52.584
52.584
52.584
52.5840
0.0000
2.62920
2
0.100
38.772
38.771
38.772
38.7717
0.0003
1.93858
3
0.150
33.709
33.710
33.709
33.7093
0.0003
1.68547
4
0.200
31.514
31.513
31.513
31.5133
0.0003
1.57567
5
0.250
30.649
30.649
30.648
30.6487
0.0003
1.53243
6
0.300
30.502
30.501
30.502
30.5017
0.0003
1.52508
7
0.350
30.773
30.771
30.771
30.7717
0.0007
1.53858

--- page 2 of 3 ---
2
Hole
h (m)
Run 1 (s)
Run 2 (s)
Run 3 (s)
Mean (s)
Std. error (s)
T (s)
8
0.400
31.296
31.297
31.295
31.2960
0.0006
1.56480
9
0.450
31.978
31.979
31.980
31.9790
0.0006
1.59895
The repeat runs agree to within 0.002 s at every hole, which reflects the care taken with each release. The
standard error of the mean is the standard deviation of the three runs divided by √3.
At a release angle of 10° the small-angle approximation holds to better than the resolution of the timer, so
no amplitude correction was needed.
4. Analysis
Table 2. Fitted quantities and residuals.
Hole
h2 (m2)
T2h (m s2)
Residual (10-5 m s2)
1
0.0025
0.34563
+0.1
2
0.0100
0.37581
-0.5
3
0.0225
0.42612
+0.1
4
0.0400
0.49655
+0.3
5
0.0625
0.58709
+0.0
6
0.0900
0.69776
+1.0
7
0.1225
0.82853
-0.8
8
0.1600
0.97944
-1.1
9
0.2025
1.15049
+0.8
Figure 1. Linear fit (upper) and residuals (lower).

--- page 3 of 3 ---
3
A least-squares fit gives a slope of 4.02423 ± 0.00004 s2/m and an intercept of 0.335573 ± 0.000004 m s2.
The residuals are no larger than 1 × 10-5 m s2 and change sign with no trend, so the straight line is an
adequate description and there is no sign of an error in h.
The relative uncertainty in g equals the relative uncertainty in the slope:
g = 9.8102 ± 0.0001 m/s2; k = 0.28877 ± 0.00001 m. The dimensions of the bar give k = 0.28876 m.
5. Discussion
The result differs from 9.81 m/s2 by 0.0002 m/s2, which is 1.9 times the uncertainty. The two values agree
at the usual two standard deviation level. The relative uncertainty is about 0.001%.
The experiment leaves no significant error to explain. Air resistance, friction at the knife edge and the finite
amplitude all have effects smaller than the uncertainty. The quality of the result comes mainly from the
consistency of the releases.
6. Post-lab questions
Q1. Minimising T2, which goes as k2/h + h gives h = k = 0.289 m. Because dT/dh = 0 at this point, an error
in h affects the period only at second order. It is a good position when h is poorly known.
Q2. The period is unchanged. Mass placed at the centre of mass leaves h the same, and the total mass
cancels between the restoring torque and the moment of inertia.
Q3. Since g goes as 1/T2, the fractional error in g is θ2/8. Requiring θ2/8 < 0.001 gives θ < 0.0894 rad, or
5.1°.
```

## Lab7\_Matthews\_J.pdf

[Open the file](inputs/Lab7_Matthews_J.pdf) · PDF, 121 KB

```
--- page 1 of 3 ---
1
LAB 7 COMPOUND PENDULUM
Juan Matthews. Partner Charles Garcia. Bench 1, bar 1.
4 Nov 2026 lab, 10 Nov write up
Conditions
Bench 1. Bar number 1. Release pin at 10 deg. h is from the stamped center line to
bearing edge of hole, I used the jig numbers in the handout and checked hole 9 with
steel rule, 450 mm ok. Side A only.
Runs
hole
h m
run a s
run b s
run c s
mean s
std err s
1
0.050
52.724
52.727
52.730
52.727
0.0017
2
0.100
38.854
38.864
38.868
38.862
0.0042
3
0.150
33.793
33.804
33.803
33.800
0.0035
4
0.200
31.594
31.589
31.601
31.595
0.0035
5
0.250
30.730
30.728
30.734
30.731
0.0018
6
0.300
30.578
29.053 (x)
30.573
30.575
0.0025
7
0.350
30.874
30.848
30.841
30.854
0.0100
8
0.400
31.369
31.364
31.376
31.370
0.0035
9
0.450
32.073
32.049
32.074
32.065
0.0082
(x) run 17 is not used. The other two at this hole are 30.578 and 30.573, so it is short
by 1.52 s. One period here is 1.529 s. So the gate missed one swing and the timer gave
19 not 20. I did not repair it, I left it out, hole 6 has two runs.
Std err is std deviation of the runs over root n. For T divide by 20.
Theory
Pivot P, center of mass C, distance h. Angle a from the vertical, counterclockwise plus.
Gravity torque about P brings it back so it has minus sign.
Small a only: sin a is replaced with a. Then it is simple harmonic,
Square and times h:
So y = T2h against x = h2 is a line. Slope is 4π2/g. Intercept is 4π2k2/g. Intercept over
slope is k2.
Correction for the angle
The line is for small a but I let go from 10 deg = 0.1745 rad. Period is longer by the
factor 1 + a2/16 = 1.00190. I divide every T by this before anything else. If I do not
do it g comes out 9.760. So it moves g by 0.037, which is the biggest correction in this
lab by far.

--- page 2 of 3 ---
2
hole
T meas s
T0 s
x = h2
y = T0^2 h
y - line
1
2.63635
2.63134
0.0025
0.34620
+0.00011
2
1.94310
1.93941
0.0100
0.37613
-0.00018
3
1.69000
1.68679
0.0225
0.42679
+0.00011
4
1.57973
1.57673
0.0400
0.49722
+0.00002
5
1.53653
1.53361
0.0625
0.58799
+0.00012
6
1.52877
1.52587
0.0900
0.69848
-0.00020
7
1.54272
1.53979
0.1225
0.82983
+0.00018
8
1.56848
1.56550
0.1600
0.98032
-0.00045
9
1.60327
1.60022
0.2025
1.15232
+0.00029
Graph. Lower one is points minus line, bars are from std err of the periods.
Slope 4.0297 +/- 0.0012 s2/m. Intercept 0.33601 +/- 0.00013 m s2. The points minus line
go plus and minus with no shape, biggest is 0.0004. Error bars are about the same size,
so the line is good and I see no sign of wrong center or wrong h.
Result
g = 39.4784 / 4.0297 = 9.7968 m/s2. From the slope error the uncertainty is 0.0030. But
the pin angle I can only read to half a degree. g moves by a da / 4 of itself = 0.00038,
so 0.0037. This is same for all points so the scatter does not show it. Together root
sum square = 0.0048.
g = 9.797 +/- 0.005 m/s2
k = 0.2888 +/- 0.0001 m. From bar size (1.000 and 0.025) I get 0.2888. Agrees.
Discussion
9.81 - 9.797 = 0.013. This is 2.7 times my uncertainty. So I can not say it agrees. It
is only 0.13 percent but my uncertainty is 0.05 percent.

--- page 3 of 3 ---
3
I looked for what would make g low by 0.013:
- Air lifting the bar. Air 1.2, steel 7850 kg/m3. Makes g look low by 0.015 percent =
0.0015. Right direction, nine times too small.
- Friction and drag. I watched 20 swings and the angle hardly dropped (less than half
deg). For damping that light the period change is under one part in a million. Nothing.
- Angle. To get 9.81 the pin must be at 11.6 deg not 10. I read it two times. No.
- h. If h was all wrong the same way the points at hole 1 would leave the line first,
and they do not.
- Timer. Would need 0.02 s in 30. Runs repeat to better than this but I can not check
the clock.
So I have no cause for it. I leave it as a disagreement and do not change the number.
Questions
Q1. T2 is (4π2/g)(k2/h + h). Derivative to h is 1 - k2/h2, zero at h = k = 0.289 m. T
there is 1.526 s. Curve is flat at the bottom so mistake in h does almost nothing to T.
Good place if h is bad. You need k then, from the bar size.
Q2. Putty m on the center of mass. Torque becomes (M+m)gh. Inertia becomes Mk2 + Mh2 +
mh2, because putty is a lump at distance h, it has no k of its own. So T2 = 4π2[
k2M/(M+m) + h2 ] / gh. This is smaller. Period falls. With M about 1.57 kg and m 0.1 it
goes from 1.534 to 1.508 s.
Q3. g is from 1/T2 so g is wrong by a2/8. Less than 0.001 needs a less than root 0.008 =
0.0894 rad = 5.1 deg. We used 10 so it had to be corrected.
```

## Lab7\_Yazzie\_S.pdf

[Open the file](inputs/Lab7_Yazzie_S.pdf) · PDF, 138 KB

```
--- page 1 of 3 ---
1
Lab 7: Compound Pendulum
Scott Yazzie
Partner: Billy Banks. Bench 6, bar 6. November 4, 2026
Purpose
To find the acceleration due to gravity from the period of a swinging bar, and the radius of gyration
of the bar.
Theory
I used energy. At angle θ the center of mass has risen by h(1 − cos θ). The moment of inertia about
the pivot is I = Mk2 + Mh2 from the parallel axis theorem. Energy is conserved, so
For small angles 1 − cos θ is close to θ2/2. That leaves
This has the same form as a mass on a spring, ½mv2 + ½Kx2, with (k2 + h2) in place of m and gh in
place of K. The period of a mass on a spring is 2π√(m/K), so
The slope of T2h against h2 is 4π2/g. The intercept divided by the slope is k2.
Conditions
The stop pin at our bench was in the 15 degree hole. It would not go in the 10 degree one, so we left
it and wrote down 15. The distance h was measured from the stamped center line to the bearing
edge of each hole. We used side A and did three runs of 20 swings at each hole.
Data
Hole
h (m)
Run 1 (s)
Run 2 (s)
Run 3 (s)
Mean (s)
Std. error of
mean (s)
1
0.050
52.862
52.852
52.849
52.854
0.0039
2
0.100
38.985
38.968
38.976
38.976
0.0049
3
0.150
33.887
33.871
33.882
33.880
0.0047
4
0.200
31.685
31.667
31.655
31.669
0.0087
5
0.250
30.805
30.791
30.805
30.800
0.0047
6
0.300
30.656
30.660
30.657
30.658
0.0012
7
0.350
30.915
30.930
30.914
30.920
0.0052
8
0.400
31.446
31.447
31.454
31.449
0.0025
9
0.450
32.148
32.146
32.124
32.139
0.0077
Amplitude correction
15 degrees is 0.2618 rad. The period is too long by the factor 1 + θ2/16 = 1.00428, so I divided each
period by this. Without the correction g comes out as 9.716, so the correction is worth 0.083 m/s2.
Hole
T measured (s)
T0 corrected (s)
h2
T0
2h
Residual
1
2.64272
2.63144
0.0025
0.34622
+0.00002
2
1.94882
1.94050
0.0100
0.37656
+0.00013
3
1.69400
1.68677
0.0225
0.42678
-0.00000

--- page 2 of 3 ---
2
Hole
T measured (s)
T0 corrected (s)
h2
T0
2h
Residual
4
1.58345
1.57670
0.0400
0.49719
-0.00009
5
1.54002
1.53345
0.0625
0.58787
-0.00007
6
1.53288
1.52634
0.0900
0.69892
+0.00019
7
1.54598
1.53939
0.1225
0.82940
-0.00026
8
1.57245
1.56574
0.1600
0.98062
-0.00012
9
1.60697
1.60011
0.2025
1.15216
+0.00020
Graph
Corrected data with the least squares line.
Slope = 4.0288 ± 0.0008. Intercept = 0.33614 ± 0.00009.
The residuals are all smaller than 0.0003 and their signs are mixed. The scatter in the periods alone
would give about 0.0001 to 0.0004, so the points sit on the line as well as they should. If h had been
measured from the wrong place I would expect the first hole to be well off, and it is not.
Results and uncertainty
g = 4π2/4.0288 = 9.7991 m/s2. The slope uncertainty gives ± 0.0020. I could only read the pin angle
to about half a degree. At 15 degrees that changes the correction by 0.06%, which is ± 0.0056 m/s2,
so the angle matters more than the timing. Adding the two in quadrature gives ± 0.006.
g = 9.7991 ± 0.006 m/s2
k = 0.2888 m. The bar dimensions give √((1.0002 + 0.0252)/12) = 0.2888 m.
Discussion
My result is 0.11% below the accepted value of 9.81 m/s2. This is well under 1%, so it agrees with
the accepted value.
The small difference could have these causes. First, the release angle. If the pin was really at 15.5
degrees my g would go up by about 0.006. Second, air. The bar is pushed up a little by the air
around it, which makes it swing faster and makes g come out too high. Third, the knife edge may

--- page 3 of 3 ---
3
have had some friction, which slows each swing and lowers g by a similar amount.
Post-lab questions
Q1. T2 is proportional to k2/h + h. This is least when h = k, or 0.289 m. The slope of the curve is
zero there, so a small mistake in h makes almost no change in T. It is a good place for the pivot if h is
uncertain.
Q2. It falls. The putty is a small lump, so about the pivot it adds mh2 and not m(k2 + h2). The
restoring torque goes up by the fraction m/M but the inertia goes up by less than that. Using 1.57 kg
for the bar, the period drops by about 1.7%.
Q3. g is proportional to 1/T2, so the change in g is θ2/8. For 0.001 this gives θ = 0.089 rad = 5.1
degrees.
```

## PHYS125\_Lab7\_handout.pdf

[Open the file](inputs/PHYS125_Lab7_handout.pdf) · PDF, 118 KB

```
--- page 1 of 2 ---
PHYS 125 Lab 7, Fall 2026   1
Lab 7: The compound pendulum and g
Rancho Bahia Community College District, Contract Education
PHYS 125 Mechanics for Technicians (calculus based), Fall 2026
Instructor: Andrea Whitfield, awhitfield@ranchobahiaccd.edu
Lab: Wed Nov 4. Report due: Wed Nov 11, 11:59 pm (PDF)
1. What you are doing
You will time a steel bar swinging about a knife edge placed at nine distances from its centre, and use
the periods to find the acceleration due to gravity, g, and the bar's radius of gyration about its centre of
mass, k. This is the capstone lab. It counts as your practical exam.
For a bar of mass M pivoted a distance h from its centre of mass, the period for small swings is
You will derive this in your report. Rearranged, it gives a straight line when T2h is plotted against h2.
Figure 1. Bar hung from a side A hole. Not to scale.
2. Apparatus
Steel bar, about 1 m by 25 mm by 8 mm, with nine holes on each side of a stamped centre line. Hole 1 is
0.050 m from the line and hole 9 is 0.450 m. Side A is the end stamped A. Knife edge and frame, stop
pin for the release angle, photogate and timer reading to 0.001 s. The timer records the clock time when
each run starts and the time for 20 complete swings.
3. Procedure
1. Write down your bench, your bar number and the release angle set by the stop pin. The pin is normally
at 10 degrees.
2. Hang the bar from hole 1 on side A. The distance h is from the stamped centre line to the bearing
edge of the hole.

--- page 2 of 2 ---
PHYS 125 Lab 7, Fall 2026   2
3. Draw the bar back to the stop, let go cleanly, and time 20 swings. Let the bar settle and repeat until
you have three runs.
4. Repeat for holes 2 to 9.
5. If you have time, turn the bar over and repeat on side B.
6. Export your log and upload it before you leave. Partners share one log.
4. Your report
Partners share data. Everything after the data is your own work. Two to four pages. Include:
(a) a derivation of the period equation from torque or energy, and of the straight-line form;
(b) your data and the conditions it was taken under;
(c) your periods and any corrections to them, and the straight-line graph with g and k from the fit;
(d) the uncertainty in g, starting from the spread of your repeat runs;
(e) a discussion. Compare g with the accepted value, 9.81 m/s2, and say what could account for any
difference;
(f) answers to the post-lab questions.
5. Useful relations
A uniform flat bar of length L and width w has k2 = (L2 + w2)/12. When the amplitude θ0 is not small, the
period is longer than the small-swing value. To the first correction,
6. Post-lab questions
Q1. At what value of h is the period shortest? If h could only be measured roughly, would this be a good
or a bad place to put the pivot when measuring g? Explain.
Q2. The bar hangs from hole 5 (h = 0.250 m). A 100 g lump of putty is pressed onto the bar at its centre
of mass. The pivot does not move. Does the period rise, fall or stay the same? Explain.
Q3. What is the largest release angle for which the finite amplitude changes your value of g by less than
0.1%, if no correction is made?
```

## PHYS125\_Lab7\_marking\_notes.docx

[Open the file](inputs/PHYS125_Lab7_marking_notes.docx) · Word document, 38 KB

#### PHYS 125 Lab 7: marking notes

A. Whitfield, 10/26/2026. For whoever marks the Harborline section. Not for students.

The report is out of 60. The pass mark is 42 (70%). Fractions of a mark are not used. Give a mark for every line below, for every student.

##### General rules

1.  An error costs marks once, on the line where it is made. Anything later that follows correctly from it is marked as right.

2.  A correct statement or number that the student's own work does not lead to earns nothing.

3.  Any valid method earns full marks, whether or not it is the one in the handout. Read "graph" and "fit" to suit the method used.

4.  Partners will have the same raw numbers. That is expected.

5.  On a three mark line: 3 is right, 2 is right but for one slip or omission, 1 is partly right, 0 is missing or wrong, unless the line says otherwise.

##### Mark scheme

| **Line**                        | **Marks** | **What earns them**                                                                                                                                           |
|---------------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1 Theory (8)**                |           |                                                                                                                                                               |
| 1a                              | 2         | Equation of motion about the pivot from torque, or an energy equation. Signs right.                                                                           |
| 1b                              | 2         | Moment of inertia about the pivot by the parallel axis theorem.                                                                                               |
| 1c                              | 2         | Small-angle step stated where it is used, and the period found.                                                                                               |
| 1d                              | 2         | Rearranged to the form that is fitted, with what each coefficient stands for.                                                                                 |
| **2 Record (6)**                |           |                                                                                                                                                               |
| 2a                              | 3         | Every run in the timer log is used, or its omission is explained. 1 if a single run is missing without explanation. 0 if more are.                            |
| 2b                              | 3         | Conditions as they were at the bench: release angle, bar number, how h was found. One mark each.                                                              |
| **3 Reduction (8)**             |           |                                                                                                                                                               |
| 3a                              | 3         | Periods correct from the log.                                                                                                                                 |
| 3b                              | 3         | Finite amplitude dealt with: the period or g corrected to zero amplitude, or the effect on g worked out and stated. 1 for the right idea with a wrong figure. |
| 3c                              | 2         | Fitted quantities right from the student's own T and h.                                                                                                       |
| **4 Graph and fit (10)**        |           |                                                                                                                                                               |
| 4a                              | 3         | Graph readable: axes named, units on both axes, points and line shown. One mark each.                                                                         |
| 4b                              | 4         | Slope, intercept, g and k right from the student's own numbers. One mark each.                                                                                |
| 4c                              | 3         | Examines how the points depart from the fit and says correctly what that shows.                                                                               |
| **5 Uncertainty (8)**           |           |                                                                                                                                                               |
| 5a                              | 3         | Spread of the repeat runs turned into an uncertainty in the mean. 1 if only the spread of single runs is given.                                               |
| 5b                              | 3         | Uncertainty carried through to g by a valid route.                                                                                                            |
| 5c                              | 2         | Result and uncertainty rounded sensibly and to the same place.                                                                                                |
| **6 Result and discussion (8)** |           |                                                                                                                                                               |
| 6a                              | 2         | g and k both stated with units and uncertainty. 1 if any part is missing.                                                                                     |
| 6b                              | 3         | Comparison with the accepted value is sound, given the student's own uncertainty. 1 for a bare percentage difference.                                         |
| 6c                              | 3         | Causes offered for any difference act in the right direction and are large enough to matter, or are shown not to be. 1 if some are right and some wrong.      |
| **7 Post-lab questions (12)**   |           |                                                                                                                                                               |
| Q1                              | 4         | 2 for the place, 2 for the reason.                                                                                                                            |
| Q2                              | 4         | 2 for the direction, 2 for the reason. A direction with a wrong reason earns 1.                                                                               |
| Q3                              | 4         | 2 for the effect on g, 2 for the angle.                                                                                                                       |

##### Answers to the post-lab questions

Q1. Setting dT/dh = 0 gives h = k, about 0.289 m for these bars. T is stationary there, so an error in h makes no first-order change in T. It is a good place to put the pivot.

Q2. The period stays the same. The putty is at the centre of mass, so h does not change, and the mass cancels out of the period equation.

Q3. g goes as 1/T squared, so the fractional change in g is twice the change in T, which is θ²/8. Setting θ²/8 = 0.001 gives θ = 0.089 rad, or 5.1 degrees.

##### Other notes

Expected k is 0.2888 m for a 1.000 m bar. Most sections land between 9.7 and 9.9 for g. Written comments matter more to this group than the number: several of them have not written a lab report since high school. About 150 words each is plenty.

## bench\_notes\_lab7.txt

[Open the file](inputs/bench_notes_lab7.txt) · text, 1 KB

```
PHYSICS LAB OFFICE, OTAY MESA CENTER
Bench notes, PHYS 125 contract section (Harborline), Lab 7
Set up 11/03/2026, used 11/04/2026, 1:15 to 3:45 pm

BARS (steel flat, 25.0 mm wide, 8.0 mm thick, 9 holes each end)

Bar   Length (m)   Mass (kg)   20 swings, hole 5 side A, from 10 deg (s)
1     1.0000       1.571       30.73
2     1.0001       1.570       30.73
3     0.9986       1.568       30.71
4     1.0000       1.571       30.73
5     0.9999       1.569       30.73
6     1.0001       1.572       30.73

Lengths by height gauge 11/02. Check swings timed by me 11/03, one run each.
Holes are jig drilled from the stamped centre line, 50 mm pitch, good to 0.02 mm.
Centre lines stamped when the bars were made (2019).

Amplitude over 20 swings, bar 2: 10.0 deg down to 9.8 deg. Knife edges cleaned and dry.

OTHER
- Bar 3: end B ground square 9/22 after it was dropped. Length above is the new one.
- Bench 2 gate battery replaced. Bench 2 and bench 5 not used on the 4th.
- Bench 6 stop pin will not seat in the 10 deg hole. Left in the next one.
- Timers checked against the counter 10/30, all within 2 in 100,000.
- Timer writes the start time of each run from its own clock. Students export the log
  to a spreadsheet at the bench and upload it. I pasted the four uploads into one workbook.
```

## timer\_logs\_lab7.xlsx

[Open the file](inputs/timer_logs_lab7.xlsx) · Excel workbook, 13 KB

**Sheet: Bench 1**

| PHYS 125 Lab 7 timer export |   |   |   |   |   |
|---|---|---|---|---|---|
| Bench | 1 |   |   |   |   |
| Bar | 1 |   |   |   |   |
| Students | J. Matthews / C. Garcia |   |   |   |   |
| Date | 2026-11-04 |   |   |   |   |
| Release stop (deg) | 10 |   |   |   |   |
| Swings per run | 20 |   |   |   |   |
| Gate | single, full period |   |   |   |   |
| Run | Started | Side | Hole | h from centre line (m) | Elapsed (s) |
| 1 | 13:22 | A | 1 | 0.05 | 52.724 |
| 2 | 13:23 | A | 1 | 0.05 | 52.727 |
| 3 | 13:24 | A | 1 | 0.05 | 52.73 |
| 4 | 13:26 | A | 2 | 0.1 | 38.854 |
| 5 | 13:27 | A | 2 | 0.1 | 38.864 |
| 6 | 13:28 | A | 2 | 0.1 | 38.868 |
| 7 | 13:30 | A | 3 | 0.15 | 33.793 |
| 8 | 13:31 | A | 3 | 0.15 | 33.804 |
| 9 | 13:32 | A | 3 | 0.15 | 33.803 |
| 10 | 13:34 | A | 4 | 0.2 | 31.594 |
| 11 | 13:35 | A | 4 | 0.2 | 31.589 |
| 12 | 13:35 | A | 4 | 0.2 | 31.601 |
| 13 | 13:38 | A | 5 | 0.25 | 30.73 |
| 14 | 13:38 | A | 5 | 0.25 | 30.728 |
| 15 | 13:39 | A | 5 | 0.25 | 30.734 |
| 16 | 13:41 | A | 6 | 0.3 | 30.578 |
| 17 | 13:42 | A | 6 | 0.3 | 29.053 |
| 18 | 13:43 | A | 6 | 0.3 | 30.573 |
| 19 | 13:45 | A | 7 | 0.35 | 30.874 |
| 20 | 13:46 | A | 7 | 0.35 | 30.848 |
| 21 | 13:46 | A | 7 | 0.35 | 30.841 |
| 22 | 13:49 | A | 8 | 0.4 | 31.369 |
| 23 | 13:49 | A | 8 | 0.4 | 31.364 |
| 24 | 13:50 | A | 8 | 0.4 | 31.376 |
| 25 | 13:52 | A | 9 | 0.45 | 32.073 |
| 26 | 13:53 | A | 9 | 0.45 | 32.049 |
| 27 | 13:54 | A | 9 | 0.45 | 32.074 |

**Sheet: Bench 3**

| PHYS 125 Lab 7 timer export |   |   |   |   |   |
|---|---|---|---|---|---|
| Bench | 3 |   |   |   |   |
| Bar | 3 |   |   |   |   |
| Students | B. Guerrero / P. Campbell |   |   |   |   |
| Date | 2026-11-04 |   |   |   |   |
| Release stop (deg) | 10 |   |   |   |   |
| Swings per run | 20 |   |   |   |   |
| Gate | single, full period |   |   |   |   |
| Run | Started | Side | Hole | h from centre line (m) | Elapsed (s) |
| 1 | 13:17 | A | 1 | 0.05 | 52.976 |
| 2 | 13:18 | A | 1 | 0.05 | 52.979 |
| 3 | 13:19 | A | 1 | 0.05 | 52.991 |
| 4 | 13:21 | A | 2 | 0.1 | 38.931 |
| 5 | 13:22 | A | 2 | 0.1 | 38.912 |
| 6 | 13:23 | A | 2 | 0.1 | 38.932 |
| 7 | 13:25 | A | 3 | 0.15 | 33.81 |
| 8 | 13:26 | A | 3 | 0.15 | 33.812 |
| 9 | 13:27 | A | 3 | 0.15 | 33.799 |
| 10 | 13:28 | A | 4 | 0.2 | 31.563 |
| 11 | 13:29 | A | 4 | 0.2 | 31.592 |
| 12 | 13:30 | A | 4 | 0.2 | 31.585 |
| 13 | 13:31 | A | 5 | 0.25 | 30.719 |
| 14 | 13:32 | A | 5 | 0.25 | 30.702 |
| 15 | 13:33 | A | 5 | 0.25 | 30.71 |
| 16 | 13:35 | A | 6 | 0.3 | 30.554 |
| 17 | 13:35 | A | 6 | 0.3 | 30.551 |
| 18 | 13:36 | A | 6 | 0.3 | 30.56 |
| 19 | 13:38 | A | 7 | 0.35 | 30.825 |
| 20 | 13:39 | A | 7 | 0.35 | 30.835 |
| 21 | 13:39 | A | 7 | 0.35 | 30.833 |
| 22 | 13:41 | A | 8 | 0.4 | 31.357 |
| 23 | 13:42 | A | 8 | 0.4 | 31.358 |
| 24 | 13:43 | A | 8 | 0.4 | 31.348 |
| 25 | 13:45 | A | 9 | 0.45 | 32.052 |
| 26 | 13:45 | A | 9 | 0.45 | 32.033 |
| 27 | 13:46 | A | 9 | 0.45 | 32.026 |
| 28 | 13:48 | B | 1 | 0.05 | 52.278 |
| 29 | 13:49 | B | 1 | 0.05 | 52.295 |
| 30 | 13:50 | B | 1 | 0.05 | 52.283 |
| 31 | 13:52 | B | 2 | 0.1 | 38.71 |
| 32 | 13:53 | B | 2 | 0.1 | 38.728 |
| 33 | 13:54 | B | 2 | 0.1 | 38.735 |
| 34 | 13:56 | B | 3 | 0.15 | 33.706 |
| 35 | 13:57 | B | 3 | 0.15 | 33.715 |
| 36 | 13:58 | B | 3 | 0.15 | 33.718 |
| 37 | 13:59 | B | 4 | 0.2 | 31.553 |
| 38 | 14:00 | B | 4 | 0.2 | 31.543 |
| 39 | 14:01 | B | 4 | 0.2 | 31.543 |
| 40 | 14:03 | B | 5 | 0.25 | 30.701 |
| 41 | 14:03 | B | 5 | 0.25 | 30.684 |
| 42 | 14:04 | B | 5 | 0.25 | 30.709 |
| 43 | 14:06 | B | 6 | 0.3 | 30.566 |
| 44 | 14:07 | B | 6 | 0.3 | 30.555 |
| 45 | 14:08 | B | 6 | 0.3 | 30.558 |
| 46 | 14:09 | B | 7 | 0.35 | 30.839 |
| 47 | 14:10 | B | 7 | 0.35 | 30.835 |
| 48 | 14:11 | B | 7 | 0.35 | 30.842 |
| 49 | 14:12 | B | 8 | 0.4 | 31.358 |
| 50 | 14:13 | B | 8 | 0.4 | 31.378 |
| 51 | 14:14 | B | 8 | 0.4 | 31.365 |

… (3 more rows in the original file)

**Sheet: Bench 4**

| PHYS 125 Lab 7 timer export |   |   |   |   |   |
|---|---|---|---|---|---|
| Bench | 4 |   |   |   |   |
| Bar | 4 |   |   |   |   |
| Students | C. James |   |   |   |   |
| Date | 2026-11-04 |   |   |   |   |
| Release stop (deg) | 10 |   |   |   |   |
| Swings per run | 20 |   |   |   |   |
| Gate | single, full period |   |   |   |   |
| Run | Started | Side | Hole | h from centre line (m) | Elapsed (s) |
| 1 | 13:31 | A | 1 | 0.05 | 52.584 |
| 2 | 13:31 | A | 1 | 0.05 | 52.584 |
| 3 | 13:31 | A | 1 | 0.05 | 52.584 |
| 4 | 13:32 | A | 2 | 0.1 | 38.772 |
| 5 | 13:32 | A | 2 | 0.1 | 38.771 |
| 6 | 13:33 | A | 2 | 0.1 | 38.772 |
| 7 | 13:33 | A | 3 | 0.15 | 33.709 |
| 8 | 13:34 | A | 3 | 0.15 | 33.71 |
| 9 | 13:34 | A | 3 | 0.15 | 33.709 |
| 10 | 13:34 | A | 4 | 0.2 | 31.514 |
| 11 | 13:35 | A | 4 | 0.2 | 31.513 |
| 12 | 13:35 | A | 4 | 0.2 | 31.513 |
| 13 | 13:36 | A | 5 | 0.25 | 30.649 |
| 14 | 13:36 | A | 5 | 0.25 | 30.649 |
| 15 | 13:36 | A | 5 | 0.25 | 30.648 |
| 16 | 13:37 | A | 6 | 0.3 | 30.502 |
| 17 | 13:37 | A | 6 | 0.3 | 30.501 |
| 18 | 13:38 | A | 6 | 0.3 | 30.502 |
| 19 | 13:38 | A | 7 | 0.35 | 30.773 |
| 20 | 13:39 | A | 7 | 0.35 | 30.771 |
| 21 | 13:39 | A | 7 | 0.35 | 30.771 |
| 22 | 13:40 | A | 8 | 0.4 | 31.296 |
| 23 | 13:40 | A | 8 | 0.4 | 31.297 |
| 24 | 13:40 | A | 8 | 0.4 | 31.295 |
| 25 | 13:41 | A | 9 | 0.45 | 31.978 |
| 26 | 13:41 | A | 9 | 0.45 | 31.979 |
| 27 | 13:42 | A | 9 | 0.45 | 31.98 |

**Sheet: Bench 6**

| PHYS 125 Lab 7 timer export |   |   |   |   |   |
|---|---|---|---|---|---|
| Bench | 6 |   |   |   |   |
| Bar | 6 |   |   |   |   |
| Students | S. Yazzie / B. Banks |   |   |   |   |
| Date | 2026-11-04 |   |   |   |   |
| Release stop (deg) | 15 |   |   |   |   |
| Swings per run | 20 |   |   |   |   |
| Gate | single, full period |   |   |   |   |
| Run | Started | Side | Hole | h from centre line (m) | Elapsed (s) |
| 1 | 13:26 | A | 1 | 0.05 | 52.862 |
| 2 | 13:28 | A | 1 | 0.05 | 52.852 |
| 3 | 13:29 | A | 1 | 0.05 | 52.849 |
| 4 | 13:31 | A | 2 | 0.1 | 38.985 |
| 5 | 13:32 | A | 2 | 0.1 | 38.968 |
| 6 | 13:33 | A | 2 | 0.1 | 38.976 |
| 7 | 13:35 | A | 3 | 0.15 | 33.887 |
| 8 | 13:36 | A | 3 | 0.15 | 33.871 |
| 9 | 13:37 | A | 3 | 0.15 | 33.882 |
| 10 | 13:39 | A | 4 | 0.2 | 31.685 |
| 11 | 13:40 | A | 4 | 0.2 | 31.667 |
| 12 | 13:41 | A | 4 | 0.2 | 31.655 |
| 13 | 13:43 | A | 5 | 0.25 | 30.805 |
| 14 | 13:43 | A | 5 | 0.25 | 30.791 |
| 15 | 13:44 | A | 5 | 0.25 | 30.805 |
| 16 | 13:46 | A | 6 | 0.3 | 30.656 |
| 17 | 13:47 | A | 6 | 0.3 | 30.66 |
| 18 | 13:48 | A | 6 | 0.3 | 30.657 |
| 19 | 13:50 | A | 7 | 0.35 | 30.915 |
| 20 | 13:51 | A | 7 | 0.35 | 30.93 |
| 21 | 13:52 | A | 7 | 0.35 | 30.914 |
| 22 | 13:53 | A | 8 | 0.4 | 31.446 |
| 23 | 13:54 | A | 8 | 0.4 | 31.447 |
| 24 | 13:55 | A | 8 | 0.4 | 31.454 |
| 25 | 13:57 | A | 9 | 0.45 | 32.148 |
| 26 | 13:58 | A | 9 | 0.45 | 32.146 |
| 27 | 13:59 | A | 9 | 0.45 | 32.124 |
