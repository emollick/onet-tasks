# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MN-031\_Reading\_Copy.pdf

[Open the file](output/MN-031_Reading_Copy.pdf) · PDF, 702 KB

```
--- page 1 of 9 ---
MN-031  Estimating the swab positive rate from composites of mixed size
Note
MN-031
Author
Yuki Soto
Date and status
June 18, 2026. Draft
Replaces
The rate and interval formulas in the quarterly environmental scorecard (positive composites 
divided by routine swabs, plus or minus 1.96 standard errors)
1. Summary
The rule. Report the swab positive rate that best explains the positive composites the lab reported, given the 
size of every composite and how often the lab test is right. When every composite has k swabs and a share y 
of them are positive, that rate is
(1)
A plant with mixed sizes uses the same idea, solved by computer (equation 6). The 95% interval is the range 
of swab rates that could reasonably have produced the number of positives seen. It works at zero positives 
and held at 95% or better at all eight plants’ sample sizes.
What was wrong. The scorecard counts a positive composite as one positive swab. A positive bag of 10 may 
hold several, so plants that run large composites look cleaner than they are.
What changes.

Marshall goes from 5.59% to 7.95% and passes Topeka (6.86%) as the highest plant. The two are still too 
close to call. Both stay on the 5% action list, and no other plant joins them.

Kearney stays at 0.00%, but with a realistic upper limit of 0.57%. The company line goes from 2.32% to 
2.80% (interval 2.35 to 3.41).

The best composite size depends on the swab rate: 10 at 1% or below, 5 or 6 near 3%, and 3 or 4 from 
5% to 10% (Table 3). Marshall’s composites, about nine swabs on average, cost about 60% more than 3s 
would for the same precision, because each positive sets off a follow-up at every site in the bag.
One caution. All this assumes positive swabs are scattered at random among composites. If they cluster in 
the same bags, true rates are higher than reported, most of all at Marshall (section 6).
2. Setup
We observe, for each plant and quarter, the non-void routine composites (type R), the number of swabs in 
each, and one POS or NEG result per composite. We want the proportion of routine swabs that carry Listeria 
spp. when collected (FS-EMP-204, section 2). Follow-up swabs (type F) describe sites after cleaning and are 
not used.
Table 1. Notation
Symbol
Meaning
p
Swab positive rate at one plant in one quarter
kj,  mj,  xj
The jth composite size in use, the number of non-void composites of that size, and how 
many were reported positive
T = Σjxj,     N = Σjmjkj
All positive composites; all routine swabs in non-void composites
Se,  Sp,  J
Sensitivity 0.960 and specificity 0.995 per composite (MV-2025-11); J = Se + Sp − 1 = 0.955
πk(p)
Chance that a composite of k swabs is reported positive
cs,  ct,  cf
Costs: $4.80 per swab, $31.00 per test, $35.80 per follow-up site (FS-EMP-204, section 6)
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 1 of 9

--- page 2 of 9 ---
Assumptions:
A1.
Every routine swab at a plant has the same chance p of being positive, whatever size of composite it 
goes into. The weekly random draw of sites supports this.
A2.
Swabs in the same composite are positive or negative independently of each other.
A3.
Se and Sp are known, and are the same for every size from 1 to 10 and for any number of positive 
swabs in the bag.
A4.
Given the swabs, lab results on different composites are independent.
A5.
Whether a composite is voided has nothing to do with whether it was positive.
3. Results and derivations
3.1 Chance that a composite is reported positive
By A1 and A2 a composite holds no positive swab with probability (1 − p)k. It is then reported positive with 
probability 1 − Sp, and otherwise with probability Se (A3). Adding the two cases,
(2)
Its slope is πk
′(p) = Jk(1 − p)k − 1. Since J > 0 this is positive, so πk rises steadily with p, from 1 − Sp at p = 0 to Se 
at p = 1.
3.2 What the current formula gets wrong
The scorecard reports T/N. If every composite has k swabs, its average value is πk(p)/k. Expanding (1 − p)k for 
small p,
(3)
This contains three errors. False positives add (1 − Sp)/k. Missed positives shrink the rate by the factor J. The 
last term, from several positives sharing one bag, grows with both k and p and is the serious one. The result 
can never exceed 1/k, so a plant running 10s could never show more than 10%. More data does not cure any 
of this.
Table 2. What the current formula shows, on average, when the true rate is as in the heading
Swabs per 
composite
0.00%
0.50%
1.00%
2.00%
5.00%
8.00%
10.00%
True rate when it 
shows 5.00%
3
0.17%
0.64%
1.11%
2.04%
4.71%
7.21%
8.79%
5.34%
5
0.10%
0.57%
1.04%
1.94%
4.42%
6.61%
7.92%
5.76%
10
0.05%
0.52%
0.96%
1.80%
3.88%
5.45%
6.27%
7.04%
The last column matters for the action list. Under the current formula a plant running 3s reaches the 5.0% 
line at a true rate of 5.34%, but a plant running 10s does not reach it until 7.04%.
The current interval, r ± 1.96 standard errors with r = T/N and squared standard error r(1 − r)/N, has two 
further faults. It treats T as a count of positive swabs out of N, when it is a count of positive composites. And 
at T = 0 its width is zero, as if 564 clean swabs proved a plant had no Listeria at all.
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 2 of 9

--- page 3 of 9 ---
3.3 The estimator
This is the group testing problem (Dorfman 1943), with groups of unequal size (Walter, Hildreth and Beaty 
1980). By A4 the xj are independent binomial counts with mj trials and probability πj, which is πk(p) at k = kj. 
The log-likelihood is, apart from a constant,
(4)
The estimate p̂ is the value between 0 and 1 that makes ℓ largest. Differentiating term by term, with πj
′ from 
(2), gives the score:
(5)
So away from the ends of the range the estimate solves
(6)
In words: choose the rate at which observed and expected positives balance, with each size weighted by how 
much it tells us. With one size, (6) reduces to πk(p̂) = x/m = y. Putting (2) in gives (1 − p̂)k = (Se − y)/J, which is 
equation (1). Two cases need care.

Few or no positives. At p = 0 every πj equals 1 − Sp and πj
′ = Jkj, so the sign of (5) is the sign of 
Σjkjxj − (1 − Sp)N. If the swabs in positive composites are no more than 0.5% of all swabs, the lab’s false 
positive rate can explain them and p̂ = 0.

More than one root. With Se < 1 and mixed sizes, ℓ is not guaranteed to have a single peak. The code in 
Appendix B scans the whole range and then refines. In Q4 every plant with positives had exactly one 
root.
The Fisher information follows from (5), because xj has variance mjπj(1 − πj). It gives the large-sample 
variance of the estimate:
(7)
We use (7) to choose composite sizes (3.6) but not for intervals, because it fails at small counts.
3.4 The 95% interval
The interval inverts the exact distribution of T, as Clopper and Pearson (1934) did for a simple proportion and 
Hepworth (1996) for group testing. T is a sum of independent binomials with different probabilities, so its 
distribution is found exactly by combining them size by size. With t the observed count, the limits L and U 
solve
(8)
(9)
Each limit is unique. Give composite i a uniform random number ui and call it positive when ui is no more 
than its chance of a positive report at rate p. Raising p can only turn composites from negative to positive, so 
T can only rise. Hence Prp(T ≥ t) increases with p and Prp(T ≤ t) decreases.
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 3 of 9

--- page 4 of 9 ---
Coverage is at least 95%. Let p be the true rate. L lies above p only when the observed t has 
Prp(T ≥ t) < 0.025. Those values of t form an upper tail whose total probability is itself below 0.025. The same 
holds for U below p, so the interval misses less than 5% of the time, whatever the mix of sizes.
No positives. Then L = 0, and (9) becomes a single equation. For Kearney it gives U = 0.57%:
(10)
Using only T ignores which sizes were positive, but this costs almost nothing: at low rates the weights in (6) 
are nearly equal (67.4 and 71.9 at Grand Island), so T carries nearly all the information.
3.5 The company line
FS-EMP-204 (5.2) defines the company line as the plant rates weighted by routine swabs. With weights 
wi = Ni/ΣhNh we keep that definition and build the interval from the plants’ own limits (Zou, Huang and Zhang 
2009):
(11)
Each distance from estimate to limit stands in for 1.96 standard errors of that plant’s rate, separately on each 
side, so a plant at zero still adds its uncertainty. Do not put all plants into (6) as if they were one. Q4 would 
come out at 2.51%, not 2.80%, because the formula assumes one common rate.
3.6 The composite size that buys the most precision per dollar
A composite of k swabs costs the swabs, one test, and k follow-ups if it is reported positive, rightly or 
wrongly. Its expected cost, and the variance it contributes by (7), are
(12)
A budget B buys B/Ck composites, so Var(p̂) ≈ CkVk/B. The best size is the one with the smallest Ck(p)Vk(p), 
whatever the budget. A rough version shows why it moves. For small p and a perfect test, πk ≈ kp and 
Vk ≈ p/k, so
(13)
Bigger composites spread the test cost over more swabs, but each positive then sets off more follow-ups. 
Table 3 uses the exact expressions in (12), not this approximation.
Each column of Table 3 is flat near its minimum, so a rough idea of a plant’s rate is enough to choose a size. If 
one size had to serve every plant, 6 is the safest: it never costs more than 32% above the best at any rate in 
the table. If follow-ups were left out, 10 would look best all the way to 5%, and using it there would cost 35% 
too much. Below 1% the arithmetic would favor more than 10 swabs, but 10 is the largest size the lab has 
verified. Corrective cleaning is not counted (FS-EMP-204, section 6). Voids raise the cost of every size alike, so 
they do not change the ranking.
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 4 of 9

--- page 5 of 9 ---
Table 3. Cost times variance by composite size and swab positive rate, relative to the best size (1.00 = best)
Swabs per 
composite
0.25%
0.50%
1.00%
1.50%
2.00%
3.00%
4.00%
5.00%
7.50%
10.00%
1
10.19
6.69
4.40
3.48
2.99
2.45
2.14
1.95
1.64
1.47
2
3.87
2.88
2.14
1.80
1.62
1.40
1.28
1.21
1.10
1.04
3
2.42
1.94
1.54
1.35
1.25
1.13
1.07
1.04
1.00
1.00
4
1.83
1.54
1.29
1.16
1.10
1.03
1.01
1.00
1.01
1.06
5
1.51
1.33
1.16
1.07
1.03
1.00
1.00
1.02
1.07
1.15
6
1.32
1.20
1.08
1.03
1.00
1.00
1.02
1.06
1.16
1.28
7
1.20
1.12
1.04
1.00
1.00
1.02
1.06
1.12
1.26
1.42
8
1.11
1.06
1.01
1.00
1.01
1.06
1.12
1.19
1.37
1.58
9
1.05
1.03
1.00
1.01
1.03
1.10
1.18
1.27
1.49
1.76
10
1.00
1.00
1.00
1.02
1.05
1.14
1.24
1.35
1.63
1.95
Best size
10
10
10
8
7
5
5
4
3
3
Cost at best size
$1,100
$2,300
$5,200
$8,700
$12,600
$21,600
$31,600
$42,400
$72,800
$106,400
Read 1.35 as “35% more money for the same precision.” Dark cells are the best size; light cells are within 10% of it. The last row is the 
expected spend, follow-ups included, for a standard error of 0.50 percentage points. Multiply it by 0.000025 for the smallest cost times 
variance itself.
4. Performance
Settings. Each plant was given its Q4 mix of composite sizes, with Se 0.960 and Sp 0.995. Coverage of the 
plant intervals was calculated exactly from the distribution of T, not simulated, at 1,501 true rates from 
0.00% to 15.00% in steps of 0.01. Results for the estimate and the company line are simulated (seed 
20260618; 10,000 quarters per plant and rate, 20,000 per company case).
Table 4. Exact coverage (%) of 95% intervals at each plant’s Q4 sample size, by true swab rate
New interval
Current scorecard interval
Plant
0.25%
0.50%
1.00%
2.00%
5.00%
8.00%
10.00%
Lowest, 0 
to 15%
1.00%
5.00%
8.00%
Omaha
97.9
96.6
96.2
97.0
95.9
95.7
95.6
95.01
93.9
85.9
62.2
Council Bluffs
98.7
97.6
96.3
96.6
95.4
96.4
96.4
95.03
93.8
87.0
67.8
Grand Island
98.1
99.0
96.2
96.4
96.3
96.2
95.9
95.02
91.1
93.6
90.9
Kearney
98.7
98.3
96.8
96.3
95.8
96.3
95.5
95.03
93.1
89.7
72.3
Sioux Falls
98.6
95.3
96.5
95.3
96.1
95.5
95.4
95.02
94.2
69.1
12.2
Marshall
97.9
98.3
96.5
96.7
96.1
96.3
96.7
95.01
90.2
64.6
4.3
St. Joseph
98.9
98.9
97.7
97.1
95.4
95.8
96.7
95.03
90.0
89.0
83.2
Topeka
98.4
98.0
96.7
97.4
96.6
95.9
96.0
95.02
93.7
87.8
78.7
Plant intervals (Table 4, Figure 1). The new interval never falls below 95% (lowest 95.01%) and averages 
about 96%. The current one covers the truth only 4.3% of the time for a plant like Marshall at a true rate of 
8.00%. The guarantee makes the new interval somewhat wide. A “mid-P” version would be 4 to 8% narrower 
for our plants with positives, but its coverage falls to 92.0% at some rates. The familiar estimate plus or minus 
1.96 standard errors from (7) fell to 83.5%.
Estimate. Across seven true rates from 0.25% to 10.00% the average error (bias) was never more than 0.06 
percentage points at any plant. The current formula is 2.4 points low for Marshall’s sizes at 8.00%. In all 
560,000 simulated plant-quarters the estimate fell inside its own interval.
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 5 of 9

--- page 6 of 9 ---
Figure 1. Exact coverage of the new and current intervals across true rates, for two plants
Company line. Coverage was 95.3% to 96.4% in six cases, including the Q4 rates themselves and all plants 
together at 0.50%, 1.00% or 3.00%. It slipped to 93.3% when every plant was set to 0.25%.
Best size. Table 3 rests on the large-sample variance. The exact mean squared error at quarterly budgets of 
$8,000, $12,000 and $25,000 picked the same size, or a neighbor within about 1% of it, at all seven rates 
checked from 0.25% to 10.00%.
5. Worked example: Q4 FY26 (March 2 to May 31, 2026)
The LIMS export holds 1,968 records: 1,118 routine composites and 850 follow-up swabs. Removing 14 void 
composites leaves 1,104 composites, 5,701 swabs and 132 positives. These counts match the draft scorecard 
plant by plant. Appendix A gives the inputs by composite size.
Grand Island by hand. It had 21 composites of 2 (1 positive) and 108 of 3 (4 positive). At 1.25% (1.2536% 
before rounding), equation (2) gives π2 = 2.88% and π3 = 4.05%, so we expect 0.605 and 4.371 positives. The 
weights in (6) are 67.4 and 71.9, and 67.4(1 − 0.605) + 71.9(4 − 4.371) = 0 to rounding. At 3.16% the chance of 
5 or fewer positives is 2.5%, and at 0.29% the chance of 5 or more is 2.5%. Those are the two limits.
Table 5. Q4 FY26 swab positive rates and 95% intervals (%), current and new
Q4 inputs
Current
New
Plant
Composites
Positive
Swabs
Swabs per 
composite
Rate
Interval
Rate
Interval
Omaha
206
13
986
4.8
1.32
0.61 to 2.03
1.30
0.64 to 2.30
Council Bluffs
154
10
722
4.7
1.39
0.53 to 2.24
1.36
0.60 to 2.61
Grand Island
129
5
366
2.8
1.37
0.18 to 2.56
1.25
0.29 to 3.16
Kearney
117
0
564
4.8
0.00
0.00 to 0.00
0.00
0.00 to 0.57
Sioux Falls
140
12
1,035
7.4
1.16
0.51 to 1.81
1.20
0.58 to 2.13
Marshall
103
53
948
9.2
5.59
4.13 to 7.05
7.95
5.94 to 10.56
St. Joseph
128
5
503
3.9
0.99
0.13 to 1.86
0.95
0.21 to 2.32
Topeka
127
34
577
4.5
5.89
3.97 to 7.81
6.86
4.74 to 9.58
Company
1,104
132
5,701
5.2
2.32
1.92 to 2.71
2.80
2.35 to 3.41
Marshall moves most because it runs the largest composites and has the most positives: 53 of 103 were 
positive, and at that level many positive bags hold two or more positive swabs. Marshall and Topeka are not 
distinguishable (likelihood ratio test, p = 0.50), so “highest” should not be read as “worse than Topeka.” Nor 
are Omaha, Council Bluffs, Grand Island, Sioux Falls and St. Joseph (p = 0.98). Their order is noise.
Under the new rate, 5.0% means the same thing at every plant. Food Safety may want to confirm that 5.0% is 
still the right line, since it has been used with a formula that read low.
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 6 of 9

--- page 7 of 9 ---
Table 6. Composite sizes in Q4 against the best size at each plant’s new rate
Plant
New rate
Average size 
now
Best size
Sizes within 10% of 
best
Extra cost of Q4 
sizes, same 
precision
Omaha
1.30%
4.8
9
5 to 10
12%
Council Bluffs
1.36%
4.7
8
5 to 10
12%
Grand Island
1.25%
2.8
9
6 to 10
49%
Kearney (at 0.25%)
0.00%
4.8
10
9 to 10
56%
Sioux Falls
1.20%
7.4
9
6 to 10
4%
Marshall
7.95%
9.2
3
2 to 5
60%
St. Joseph
0.95%
3.9
10
6 to 10
33%
Topeka
6.86%
4.5
3
3 to 5
5%
Kearney had no positives, so it is judged at 0.25%, the lowest rate in Table 3. Size 10 is best anywhere in its interval.
At standard cost Marshall’s Q4 monitoring came to $25,185, of which $17,363 (69%) was follow-up on 485 
sites (20 of them due in June). About 232 composites of 3 would have given the same precision for about 
$15,900. That would mean 696 swabs, not 948, so fewer sites seen: a trade for Food Safety to weigh. Topeka 
is close to its best already. Grand Island, St. Joseph and Kearney would gain from larger composites.
If the lab’s sensitivity or specificity is a bit off
We treat Se and Sp as fixed. For a single size, differentiating (1) gives the effect of a small error in each:
(14)
Table 7. New Q4 rates (%) if sensitivity or specificity were at the ends of their 95% intervals
Lab value
OMA
CBL
GRI
KRN
SFS
MAR
STJ
TOP
Company
As used: 96.0%, 99.5%
1.30
1.36
1.25
0.00
1.20
7.95
0.95
6.86
2.80
Se low: 92.3%
1.35
1.42
1.31
0.00
1.25
8.44
0.99
7.19
2.94
Se high: 98.3%
1.27
1.33
1.22
0.00
1.17
7.68
0.93
6.68
2.71
Sp low: 98.2%
1.00
1.06
0.77
0.00
1.03
7.81
0.68
6.57
2.57
Sp high: 99.9%
1.40
1.47
1.42
0.00
1.26
8.00
1.04
6.96
2.87
The ends are exact 95% limits from the verification counts in MV-2025-11: 192 of 200 detected, and 398 of 400 correctly negative. 
Kearney’s upper limit runs from 0.29% (Sp low) to 0.67% (Sp high).
Sensitivity matters in proportion to the rate: the ends of its range move Marshall by about a quarter to half a 
point and the five low plants by less than 0.10. Specificity matters in points, about 1/(kJ) for each point of 
error, so it hits low-rate plants with small composites hardest. If it were really 98.2%, Grand Island’s rate 
would fall from 1.25% to 0.77%. In no case does a plant cross the 5.0% line or Marshall lose first place. The 
new intervals do not include this uncertainty.
6. Limits
Clustering within composites (A2) matters most. Bags are filled in route order, and the export lists one area 
per bag, so positives may well cluster. Then fewer bags turn positive for the same number of positive swabs, 
and the estimate reads low, more so for big bags. With a within-bag correlation of 0.05, a true 8.00% would 
read 7.61%, 7.27% and 6.57% at sizes 3, 5 and 10. At 0.10 it would read 7.25%, 6.66% and 5.60%. So the new 
rate greatly reduces the size effect but may not remove all of it. Q4 cannot settle the question: allowing for 
clustering does not significantly improve the fit, but correlations well above 0.10 fit the data just as well. A 
direct check would be to test some of Marshall’s route groups swab by swab, at $31.00 per test.
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 7 of 9

--- page 8 of 9 ---
One rate per plant (A1). If a plant uses different sizes on routes with different rates, the estimate is a blend. 
The fit across sizes was acceptable at every plant in Q4. St. Joseph deserves watching: all five positives came 
from its 69 composites of 5, none from its 59 smaller ones.
Very few positives in very many composites. With Sp at 0.995 and no positives in 736 or more composites, 
(9) has no solution, because even a Listeria-free plant should have shown some false positives. No plant is 
near this. If it happens, recompute with Sp = 1 and ask the lab to review the specificity.
Nearly every composite positive. As the positive share nears 96%, p̂ runs off toward 100%. At a true rate of 
15%, 77% of 10s are positive. Use smaller composites well before that.
Several positives in one bag (A3). MV-2025-11 calls its single sensitivity slightly conservative for such bags. If 
each positive swab had its own 96% chance of detection, Marshall would be 7.80% and not 7.95%.
Do not use this method for follow-up swabs, for composites over 10, or for data the lab’s verification did not 
cover. Table 3 measures precision of the rate only. It does not measure how fast a size finds or pins down a 
problem, which Food Safety should weigh as well.
7. References

Clopper CJ, Pearson ES (1934). The use of confidence or fiducial limits illustrated in the case of the 
binomial. Biometrika 26, 404–413.

Dorfman R (1943). The detection of defective members of large populations. Annals of Mathematical 
Statistics 14, 436–440.

Hepworth G (1996). Exact confidence intervals for proportions estimated by group testing. Biometrics 52, 
1134–1146.

Walter SD, Hildreth SW, Beaty BJ (1980). Estimation of infection rates in populations of organisms using 
pools of variable size. American Journal of Epidemiology 112, 124–128.

Zou GY, Huang W, Zhang X (2009). A note on confidence interval estimation for a linear function of 
binomial proportions. Computational Statistics and Data Analysis 53, 1080–1085.

Company documents: FS-EMP-204 Rev 6 (procedure and standard costs); MV-2025-11 (composite 
verification, R. Kealoha).
Appendix A. Q4 inputs by composite size
Table A1. Positive / tested non-void routine composites, by number of swabs
Plant
1
2
3
4
5
6
7
8
9
10
Omaha
–
–
2 / 15
0 / 14
11 / 177
–
–
–
–
–
Council Bluffs
–
0 / 1
2 / 13
1 / 19
7 / 121
–
–
–
–
–
Grand Island
–
1 / 21
4 / 108
–
–
–
–
–
–
–
Kearney
–
–
0 / 1
0 / 19
0 / 97
–
–
–
–
–
Sioux Falls
–
–
–
0 / 3
3 / 60
0 / 1
1 / 12
–
0 / 7
8 / 57
Marshall
–
–
–
–
0 / 1
8 / 12
–
6 / 13
1 / 3
38 / 74
St. Joseph
0 / 13
–
0 / 39
0 / 7
5 / 69
–
–
–
–
–
Topeka
–
3 / 13
–
3 / 19
28 / 95
–
–
–
–
–
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 8 of 9

--- page 9 of 9 ---
Appendix B. Code
Python with numpy and scipy. Inputs are Table A1. Running it on all eight plants reproduces the new columns 
of Table 5.
import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom
SE, SP = 0.960, 0.995            # MV-2025-11
J = SE + SP - 1
def prob_pos(p, k):              # equation (2)
    return SE - J * (1 - p) ** k
def loglik(p, k, m, x):          # equation (4)
    q = prob_pos(p, k)
    return np.sum(x * np.log(q) + (m - x) * np.log(1 - q))
def score(p, k, m, x):           # equation (5)
    q = prob_pos(p, k)
    return np.sum((x - m * q) * J * k * (1 - p) ** (k - 1) / (q * (1 - q)))
def rate(k, m, x):               # highest point on a grid, then refine
    if x.sum() == 0:
        return 0.0
    grid = np.append(0, np.geomspace(1e-5, 0.9999, 3000))
    i = int(np.argmax([loglik(p, k, m, x) for p in grid]))
    if i in (0, len(grid) - 1):
        return float(i > 0)
    return brentq(score, grid[i - 1], grid[i + 1], args=(k, m, x))
def count_dist(p, k, m):         # distribution of T, the number positive
    f = np.ones(1)
    for kj, mj in zip(k, m):
        f = np.convolve(f, binom.pmf(np.arange(mj + 1), mj, prob_pos(p, kj)))
    return f
def interval(k, m, t, alpha=0.05):   # equations (8) and (9)
    upper_tail = lambda p: count_dist(p, k, m)[t:].sum() - alpha / 2
    lower_tail = lambda p: count_dist(p, k, m)[:t + 1].sum() - alpha / 2
    if lower_tail(0) <= 0:
        raise ValueError("Too few positives for this specificity; see section 6")
    low = 0.0 if upper_tail(0) >= 0 else brentq(upper_tail, 0, 0.9999)
    high = 1.0 if lower_tail(1) >= 0 else brentq(lower_tail, 0, 1)
    return low, high
def company(n, p, low, high):    # equation (11); arrays by plant
    w = n / n.sum()
    c = np.sum(w * p)
    return (c, c - np.sqrt(np.sum((w * (p - low)) ** 2)),
               c + np.sqrt(np.sum((w * (high - p)) ** 2)))
# Grand Island, Q4: 21 composites of 2 (1 positive), 108 of 3 (4 positive)
k, m, x = np.array([2, 3]), np.array([21, 108]), np.array([1, 4])
print(rate(k, m, x), interval(k, m, x.sum()))   # 0.01254  (0.00285, 0.03160)
MN-031  Draft  Elkhorn Crossing Foods, Inc., Statistical Methods Group
Page 9 of 9
```

## MN-031\_Swab\_Positive\_Rate\_from\_Composites.docx

[Open the file](output/MN-031_Swab_Positive_Rate_from_Composites.docx) · Word document, 164 KB

#### MN-031 Estimating the swab positive rate from composites of mixed size

| **Note**            | MN-031                                                                                                                                                     |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Author**          | Yuki Soto                                                                                                                                                  |
| **Date and status** | June 18, 2026. Draft                                                                                                                                       |
| **Replaces**        | The rate and interval formulas in the quarterly environmental scorecard (positive composites divided by routine swabs, plus or minus 1.96 standard errors) |

##### 1. Summary

**The rule.** Report the swab positive rate that best explains the positive composites the lab reported, given the size of every composite and how often the lab test is right. When every composite has *k* swabs and a share *y* of them are positive, that rate is

|     | \$\$\widehat{p} = 1 - \left( \frac{Se - y}{Se + Sp - 1} \right)^{1/k},\quad\quad Se = 0.960,\ Sp = 0.995.\$\$ | \(1\) |
|-----|-----------------------------------------------------------------------------------------------------------|-------|

A plant with mixed sizes uses the same idea, solved by computer (equation 6). The 95% interval is the range of swab rates that could reasonably have produced the number of positives seen. It works at zero positives and held at 95% or better at all eight plants’ sample sizes.

**What was wrong.** The scorecard counts a positive composite as one positive swab. A positive bag of 10 may hold several, so plants that run large composites look cleaner than they are.

**What changes.**

- Marshall goes from 5.59% to **7.95%** and passes Topeka (6.86%) as the highest plant. The two are still too close to call. Both stay on the 5% action list, and no other plant joins them.

- Kearney stays at 0.00%, but with a realistic upper limit of **0.57%**. The company line goes from 2.32% to **2.80%** (interval 2.35 to 3.41).

- The best composite size depends on the swab rate: 10 at 1% or below, 5 or 6 near 3%, and 3 or 4 from 5% to 10% (Table 3). Marshall’s composites, about nine swabs on average, cost about 60% more than 3s would for the same precision, because each positive sets off a follow-up at every site in the bag.

**One caution.** All this assumes positive swabs are scattered at random among composites. If they cluster in the same bags, true rates are higher than reported, most of all at Marshall (section 6).

##### 2. Setup

We observe, for each plant and quarter, the non-void routine composites (type R), the number of swabs in each, and one POS or NEG result per composite. We want the proportion of routine swabs that carry Listeria spp. when collected (FS-EMP-204, section 2). Follow-up swabs (type F) describe sites after cleaning and are not used.

Table 1. Notation

| **Symbol**                                  | **Meaning**                                                                                                          |
|---------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| *p*                                         | Swab positive rate at one plant in one quarter                                                                       |
| *k_(j)*, *m_(j)*, *x_(j)*                   | The *j*th composite size in use, the number of non-void composites of that size, and how many were reported positive |
| *T* = Σ*_(j)x_(j)*, *N* = Σ*_(j)m_(j)k_(j)* | All positive composites; all routine swabs in non-void composites                                                    |
| Se, Sp, *J*                                 | Sensitivity 0.960 and specificity 0.995 per composite (MV-2025-11); *J* = Se + Sp − 1 = 0.955                        |
| *π_(k)*(*p*)                                | Chance that a composite of *k* swabs is reported positive                                                            |
| *c_(s)*, *c_(t)*, *c_(f)*                   | Costs: \$4.80 per swab, \$31.00 per test, \$35.80 per follow-up site (FS-EMP-204, section 6)                         |

Assumptions:

A1. Every routine swab at a plant has the same chance *p* of being positive, whatever size of composite it goes into. The weekly random draw of sites supports this.

A2. Swabs in the same composite are positive or negative independently of each other.

A3. Se and Sp are known, and are the same for every size from 1 to 10 and for any number of positive swabs in the bag.

A4. Given the swabs, lab results on different composites are independent.

A5. Whether a composite is voided has nothing to do with whether it was positive.

##### 3. Results and derivations

###### 3.1 Chance that a composite is reported positive

By A1 and A2 a composite holds no positive swab with probability (1 − *p*)*^(k)*. It is then reported positive with probability 1 − Sp, and otherwise with probability Se (A3). Adding the two cases,

|     | \$\$\pi_{k}(p) = Se\left\lbrack 1 - (1 - p)^{k} \right\rbrack + (1 - Sp)(1 - p)^{k} = Se - J(1 - p)^{k}.\$\$ | \(2\) |
|-----|----------------------------------------------------------------------------------------------------------|-------|

Its slope is *π_(k)*^(′)(*p*) = *Jk*(1 − *p*)^(*k* − 1). Since *J* \> 0 this is positive, so *π_(k)* rises steadily with *p*, from 1 − Sp at *p* = 0 to Se at *p* = 1.

###### 3.2 What the current formula gets wrong

The scorecard reports *T*/*N*. If every composite has *k* swabs, its average value is *π_(k)*(*p*)/*k*. Expanding (1 − *p*)*^(k)* for small *p*,

|     | \$\$E\left\lbrack \frac{T}{N} \right\rbrack = \frac{\pi_{k}(p)}{k} \approx \frac{1 - Sp}{k} + J\left\lbrack \, p - \frac{k - 1}{2}\, p^{2} \right\rbrack.\$\$ | \(3\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-------|

This contains three errors. False positives add (1 − Sp)/*k*. Missed positives shrink the rate by the factor *J*. The last term, from several positives sharing one bag, grows with both *k* and *p* and is the serious one. The result can never exceed 1/*k*, so a plant running 10s could never show more than 10%. More data does not cure any of this.

Table 2. What the current formula shows, on average, when the true rate is as in the heading

| **Swabs per composite** | **0.00%** | **0.50%** | **1.00%** | **2.00%** | **5.00%** | **8.00%** | **10.00%** | **True rate when it shows 5.00%** |
|-------------------------|-----------|-----------|-----------|-----------|-----------|-----------|------------|-----------------------------------|
| 3                       | 0.17%     | 0.64%     | 1.11%     | 2.04%     | 4.71%     | 7.21%     | 8.79%      | 5.34%                             |
| 5                       | 0.10%     | 0.57%     | 1.04%     | 1.94%     | 4.42%     | 6.61%     | 7.92%      | 5.76%                             |
| 10                      | 0.05%     | 0.52%     | 0.96%     | 1.80%     | 3.88%     | 5.45%     | 6.27%      | 7.04%                             |

The last column matters for the action list. Under the current formula a plant running 3s reaches the 5.0% line at a true rate of 5.34%, but a plant running 10s does not reach it until 7.04%.

The current interval, *r* ± 1.96 standard errors with *r* = *T*/*N* and squared standard error *r*(1 − *r*)/*N*, has two further faults. It treats *T* as a count of positive swabs out of *N*, when it is a count of positive composites. And at *T* = 0 its width is zero, as if 564 clean swabs proved a plant had no Listeria at all.

###### 3.3 The estimator

This is the group testing problem (Dorfman 1943), with groups of unequal size (Walter, Hildreth and Beaty 1980). By A4 the *x_(j)* are independent binomial counts with *m_(j)* trials and probability *π_(j)*, which is *π_(k)*(*p*) at *k* = *k_(j)*. The log-likelihood is, apart from a constant,

|     | \$\$\ell(p) = \sum_{j}^{}\left\lbrack x_{j}\ln\pi_{j} + \left( m_{j} - x_{j} \right)\ln\left( 1 - \pi_{j} \right) \right\rbrack.\$\$ | \(4\) |
|-----|----------------------------------------------------------------------------------------------------------------------------------|-------|

The estimate *p̂* is the value between 0 and 1 that makes ℓ largest. Differentiating term by term, with *π_(j)*^(′) from (2), gives the score:

|     | \$\$s(p) = \ell^{\prime}(p) = \sum_{j}^{}\left( \frac{x_{j}}{\pi_{j}} - \frac{m_{j} - x_{j}}{1 - \pi_{j}} \right)\pi_{j}^{\prime} = \sum_{j}^{}\frac{\pi_{j}^{\prime}}{\pi_{j}\left( 1 - \pi_{j} \right)}\,\left( x_{j} - m_{j}\pi_{j} \right).\$\$ | \(5\) |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|

So away from the ends of the range the estimate solves

|     | \$\$s\left( \widehat{p} \right) = \sum_{j}^{}\frac{\pi_{j}^{\prime}}{\pi_{j}\left( 1 - \pi_{j} \right)}\,\left( x_{j} - m_{j}\pi_{j} \right) = 0,\quad\quad\pi_{j} = \pi_{k_{j}}\left( \widehat{p} \right).\$\$ | \(6\) |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|

In words: choose the rate at which observed and expected positives balance, with each size weighted by how much it tells us. With one size, (6) reduces to *π_(k)*(*p̂*) = *x*/*m* = *y*. Putting (2) in gives (1 − *p̂*)*^(k)* = (Se − *y*)/*J*, which is equation (1). Two cases need care.

- *Few or no positives.* At *p* = 0 every *π_(j)* equals 1 − Sp and *π_(j)*^(′) = *Jk_(j)*, so the sign of (5) is the sign of Σ*_(j)k_(j)x_(j)* − (1 − Sp)*N*. If the swabs in positive composites are no more than 0.5% of all swabs, the lab’s false positive rate can explain them and *p̂* = 0.

- *More than one root.* With Se \< 1 and mixed sizes, ℓ is not guaranteed to have a single peak. The code in Appendix B scans the whole range and then refines. In Q4 every plant with positives had exactly one root.

The Fisher information follows from (5), because *x_(j)* has variance *m_(j)π_(j)*(1 − *π_(j)*). It gives the large-sample variance of the estimate:

|     | \$\$I(p) = \sum_{j}^{}\frac{m_{j}\,\left( \pi_{j}^{\prime} \right)^{2}}{\pi_{j}\left( 1 - \pi_{j} \right)},\quad\quad Var\left( \widehat{p} \right) \approx \frac{1}{I(p)}.\$\$ | \(7\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|

We use (7) to choose composite sizes (3.6) but not for intervals, because it fails at small counts.

###### 3.4 The 95% interval

The interval inverts the exact distribution of *T*, as Clopper and Pearson (1934) did for a simple proportion and Hepworth (1996) for group testing. *T* is a sum of independent binomials with different probabilities, so its distribution is found exactly by combining them size by size. With *t* the observed count, the limits *L* and *U* solve

|     | \$\${Pr}_{L}(T \geq t) = 0.025,\quad\quad L = 0\ \text{ if }\ {Pr}_{0}(T \geq t) \geq 0.025;\$\$ | \(8\) |
|-----|----------------------------------------------------------------------------------------------|-------|

|     | \$\${Pr}_{U}(T \leq t) = 0.025,\quad\quad U = 1\ \text{ if }\ {Pr}_{1}(T \leq t) \geq 0.025.\$\$ | \(9\) |
|-----|----------------------------------------------------------------------------------------------|-------|

*Each limit is unique.* Give composite *i* a uniform random number *u_(i)* and call it positive when *u_(i)* is no more than its chance of a positive report at rate *p*. Raising *p* can only turn composites from negative to positive, so *T* can only rise. Hence Pr*_(p)*(*T* ≥ *t*) increases with *p* and Pr*_(p)*(*T* ≤ *t*) decreases.

*Coverage is at least 95%.* Let *p* be the true rate. *L* lies above *p* only when the observed *t* has Pr*_(p)*(*T* ≥ *t*) \< 0.025. Those values of *t* form an upper tail whose total probability is itself below 0.025. The same holds for *U* below *p*, so the interval misses less than 5% of the time, whatever the mix of sizes.

*No positives.* Then *L* = 0, and (9) becomes a single equation. For Kearney it gives *U* = 0.57%:

|     | \$\$\prod_{j}^{}\left\lbrack 1 - \pi_{k_{j}}(U) \right\rbrack^{m_{j}} = 0.025.\$\$ | \(10\) |
|-----|--------------------------------------------------------------------------------|--------|

Using only *T* ignores which sizes were positive, but this costs almost nothing: at low rates the weights in (6) are nearly equal (67.4 and 71.9 at Grand Island), so *T* carries nearly all the information.

###### 3.5 The company line

FS-EMP-204 (5.2) defines the company line as the plant rates weighted by routine swabs. With weights *w_(i)* = *N_(i)*/Σ*_(h)N_(h)* we keep that definition and build the interval from the plants’ own limits (Zou, Huang and Zhang 2009):

|     | \$\${\widehat{p}}_{C} = \sum_{i}^{}w_{i}{\widehat{p}}_{i},\quad L_{C} = {\widehat{p}}_{C} - \sqrt{\sum_{i}^{}w_{i}^{2}\left( {\widehat{p}}_{i} - L_{i} \right)^{2}},\quad U_{C} = {\widehat{p}}_{C} + \sqrt{\sum_{i}^{}w_{i}^{2}\left( U_{i} - {\widehat{p}}_{i} \right)^{2}}.\$\$ | \(11\) |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

Each distance from estimate to limit stands in for 1.96 standard errors of that plant’s rate, separately on each side, so a plant at zero still adds its uncertainty. Do not put all plants into (6) as if they were one. Q4 would come out at 2.51%, not 2.80%, because the formula assumes one common rate.

###### 3.6 The composite size that buys the most precision per dollar

A composite of *k* swabs costs the swabs, one test, and *k* follow-ups if it is reported positive, rightly or wrongly. Its expected cost, and the variance it contributes by (7), are

|     | \$\$C_{k}(p) = c_{s}k + c_{t} + c_{f}\, k\,\pi_{k}(p),\quad\quad V_{k}(p) = \frac{\pi_{k}(p)\left\lbrack 1 - \pi_{k}(p) \right\rbrack}{\left\lbrack J\, k\,(1 - p)^{k - 1} \right\rbrack^{2}}.\$\$ | \(12\) |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

A budget *B* buys *B*/*C_(k)* composites, so Var(*p̂*) ≈ *C_(k)V_(k)*/*B*. The best size is the one with the smallest *C_(k)*(*p*)*V_(k)*(*p*), whatever the budget. A rough version shows why it moves. For small *p* and a perfect test, *π_(k)* ≈ *kp* and *V_(k)* ≈ *p*/*k*, so

|     | \$\$C_{k}V_{k} \approx p\left( c_{s} + \frac{c_{t}}{k} + c_{f}\, k\, p \right),\quad\quad\text{smallest at}\quad\quad k \approx \sqrt{\frac{c_{t}}{c_{f}\, p}} \approx \frac{0.93}{\sqrt{p}}.\$\$ | \(13\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

Bigger composites spread the test cost over more swabs, but each positive then sets off more follow-ups. Table 3 uses the exact expressions in (12), not this approximation.

Each column of Table 3 is flat near its minimum, so a rough idea of a plant’s rate is enough to choose a size. If one size had to serve every plant, 6 is the safest: it never costs more than 32% above the best at any rate in the table. If follow-ups were left out, 10 would look best all the way to 5%, and using it there would cost 35% too much. Below 1% the arithmetic would favor more than 10 swabs, but 10 is the largest size the lab has verified. Corrective cleaning is not counted (FS-EMP-204, section 6). Voids raise the cost of every size alike, so they do not change the ranking.

Table 3. Cost times variance by composite size and swab positive rate, relative to the best size (1.00 = best)

| **Swabs per composite** | **0.25%** | **0.50%** | **1.00%** | **1.50%** | **2.00%** | **3.00%** | **4.00%** | **5.00%** | **7.50%** | **10.00%** |
|-------------------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|------------|
| 1                       | 10.19     | 6.69      | 4.40      | 3.48      | 2.99      | 2.45      | 2.14      | 1.95      | 1.64      | 1.47       |
| 2                       | 3.87      | 2.88      | 2.14      | 1.80      | 1.62      | 1.40      | 1.28      | 1.21      | 1.10      | 1.04       |
| 3                       | 2.42      | 1.94      | 1.54      | 1.35      | 1.25      | 1.13      | 1.07      | 1.04      | **1.00**  | **1.00**   |
| 4                       | 1.83      | 1.54      | 1.29      | 1.16      | 1.10      | 1.03      | 1.01      | **1.00**  | 1.01      | 1.06       |
| 5                       | 1.51      | 1.33      | 1.16      | 1.07      | 1.03      | **1.00**  | **1.00**  | 1.02      | 1.07      | 1.15       |
| 6                       | 1.32      | 1.20      | 1.08      | 1.03      | 1.00      | 1.00      | 1.02      | 1.06      | 1.16      | 1.28       |
| 7                       | 1.20      | 1.12      | 1.04      | 1.00      | **1.00**  | 1.02      | 1.06      | 1.12      | 1.26      | 1.42       |
| 8                       | 1.11      | 1.06      | 1.01      | **1.00**  | 1.01      | 1.06      | 1.12      | 1.19      | 1.37      | 1.58       |
| 9                       | 1.05      | 1.03      | 1.00      | 1.01      | 1.03      | 1.10      | 1.18      | 1.27      | 1.49      | 1.76       |
| 10                      | **1.00**  | **1.00**  | **1.00**  | 1.02      | 1.05      | 1.14      | 1.24      | 1.35      | 1.63      | 1.95       |
| **Best size**           | **10**    | **10**    | **10**    | **8**     | **7**     | **5**     | **5**     | **4**     | **3**     | **3**      |
| Cost at best size       | \$1,100   | \$2,300   | \$5,200   | \$8,700   | \$12,600  | \$21,600  | \$31,600  | \$42,400  | \$72,800  | \$106,400  |

Read 1.35 as “35% more money for the same precision.” Dark cells are the best size; light cells are within 10% of it. The last row is the expected spend, follow-ups included, for a standard error of 0.50 percentage points. Multiply it by 0.000025 for the smallest cost times variance itself.

##### 4. Performance

**Settings.** Each plant was given its Q4 mix of composite sizes, with Se 0.960 and Sp 0.995. Coverage of the plant intervals was calculated exactly from the distribution of *T*, not simulated, at 1,501 true rates from 0.00% to 15.00% in steps of 0.01. Results for the estimate and the company line are simulated (seed 20260618; 10,000 quarters per plant and rate, 20,000 per company case).

Table 4. Exact coverage (%) of 95% intervals at each plant’s Q4 sample size, by true swab rate

|                | **New interval** |           |           |           |           |           |            |                      | **Current scorecard interval** |           |           |
|----------------|------------------|-----------|-----------|-----------|-----------|-----------|------------|----------------------|--------------------------------|-----------|-----------|
| **Plant**      | **0.25%**        | **0.50%** | **1.00%** | **2.00%** | **5.00%** | **8.00%** | **10.00%** | **Lowest, 0 to 15%** | **1.00%**                      | **5.00%** | **8.00%** |
| Omaha          | 97.9             | 96.6      | 96.2      | 97.0      | 95.9      | 95.7      | 95.6       | 95.01                | 93.9                           | 85.9      | 62.2      |
| Council Bluffs | 98.7             | 97.6      | 96.3      | 96.6      | 95.4      | 96.4      | 96.4       | 95.03                | 93.8                           | 87.0      | 67.8      |
| Grand Island   | 98.1             | 99.0      | 96.2      | 96.4      | 96.3      | 96.2      | 95.9       | 95.02                | 91.1                           | 93.6      | 90.9      |
| Kearney        | 98.7             | 98.3      | 96.8      | 96.3      | 95.8      | 96.3      | 95.5       | 95.03                | 93.1                           | 89.7      | 72.3      |
| Sioux Falls    | 98.6             | 95.3      | 96.5      | 95.3      | 96.1      | 95.5      | 95.4       | 95.02                | 94.2                           | 69.1      | 12.2      |
| Marshall       | 97.9             | 98.3      | 96.5      | 96.7      | 96.1      | 96.3      | 96.7       | 95.01                | 90.2                           | 64.6      | 4.3       |
| St. Joseph     | 98.9             | 98.9      | 97.7      | 97.1      | 95.4      | 95.8      | 96.7       | 95.03                | 90.0                           | 89.0      | 83.2      |
| Topeka         | 98.4             | 98.0      | 96.7      | 97.4      | 96.6      | 95.9      | 96.0       | 95.02                | 93.7                           | 87.8      | 78.7      |

**Plant intervals (Table 4, Figure 1).** The new interval never falls below 95% (lowest 95.01%) and averages about 96%. The current one covers the truth only 4.3% of the time for a plant like Marshall at a true rate of 8.00%. The guarantee makes the new interval somewhat wide. A “mid-P” version would be 4 to 8% narrower for our plants with positives, but its coverage falls to 92.0% at some rates. The familiar estimate plus or minus 1.96 standard errors from (7) fell to 83.5%.

**Estimate.** Across seven true rates from 0.25% to 10.00% the average error (bias) was never more than 0.06 percentage points at any plant. The current formula is 2.4 points low for Marshall’s sizes at 8.00%. In all 560,000 simulated plant-quarters the estimate fell inside its own interval.

Figure 1. Exact coverage of the new and current intervals across true rates, for two plants

(picture: Two line charts of coverage against true swab positive rate from 0 to 15 percent for Kearney and Marshall. The new interval stays at or above 95 percent throughout. The current scorecard interval falls steadily as the rate rises, to near zero at Marshall above about 9 percent.)

**Company line.** Coverage was 95.3% to 96.4% in six cases, including the Q4 rates themselves and all plants together at 0.50%, 1.00% or 3.00%. It slipped to 93.3% when every plant was set to 0.25%.

**Best size.** Table 3 rests on the large-sample variance. The exact mean squared error at quarterly budgets of \$8,000, \$12,000 and \$25,000 picked the same size, or a neighbor within about 1% of it, at all seven rates checked from 0.25% to 10.00%.

##### 5. Worked example: Q4 FY26 (March 2 to May 31, 2026)

The LIMS export holds 1,968 records: 1,118 routine composites and 850 follow-up swabs. Removing 14 void composites leaves 1,104 composites, 5,701 swabs and 132 positives. These counts match the draft scorecard plant by plant. Appendix A gives the inputs by composite size.

**Grand Island by hand.** It had 21 composites of 2 (1 positive) and 108 of 3 (4 positive). At 1.25% (1.2536% before rounding), equation (2) gives *π*₂ = 2.88% and *π*₃ = 4.05%, so we expect 0.605 and 4.371 positives. The weights in (6) are 67.4 and 71.9, and 67.4(1 − 0.605) + 71.9(4 − 4.371) = 0 to rounding. At 3.16% the chance of 5 or fewer positives is 2.5%, and at 0.29% the chance of 5 or more is 2.5%. Those are the two limits.

Table 5. Q4 FY26 swab positive rates and 95% intervals (%), current and new

| **Q4 inputs**  |                |              |           |                         | **Current** |                  | **New**  |                  |
|----------------|----------------|--------------|-----------|-------------------------|-------------|------------------|----------|------------------|
| **Plant**      | **Composites** | **Positive** | **Swabs** | **Swabs per composite** | **Rate**    | **Interval**     | **Rate** | **Interval**     |
| Omaha          | 206            | 13           | 986       | 4.8                     | 1.32        | 0.61 to 2.03     | 1.30     | 0.64 to 2.30     |
| Council Bluffs | 154            | 10           | 722       | 4.7                     | 1.39        | 0.53 to 2.24     | 1.36     | 0.60 to 2.61     |
| Grand Island   | 129            | 5            | 366       | 2.8                     | 1.37        | 0.18 to 2.56     | 1.25     | 0.29 to 3.16     |
| Kearney        | 117            | 0            | 564       | 4.8                     | 0.00        | 0.00 to 0.00     | 0.00     | 0.00 to 0.57     |
| Sioux Falls    | 140            | 12           | 1,035     | 7.4                     | 1.16        | 0.51 to 1.81     | 1.20     | 0.58 to 2.13     |
| Marshall       | 103            | 53           | 948       | 9.2                     | 5.59        | 4.13 to 7.05     | 7.95     | 5.94 to 10.56    |
| St. Joseph     | 128            | 5            | 503       | 3.9                     | 0.99        | 0.13 to 1.86     | 0.95     | 0.21 to 2.32     |
| Topeka         | 127            | 34           | 577       | 4.5                     | 5.89        | 3.97 to 7.81     | 6.86     | 4.74 to 9.58     |
| **Company**    | **1,104**      | **132**      | **5,701** | **5.2**                 | **2.32**    | **1.92 to 2.71** | **2.80** | **2.35 to 3.41** |

Marshall moves most because it runs the largest composites and has the most positives: 53 of 103 were positive, and at that level many positive bags hold two or more positive swabs. Marshall and Topeka are not distinguishable (likelihood ratio test, p = 0.50), so “highest” should not be read as “worse than Topeka.” Nor are Omaha, Council Bluffs, Grand Island, Sioux Falls and St. Joseph (p = 0.98). Their order is noise.

Under the new rate, 5.0% means the same thing at every plant. Food Safety may want to confirm that 5.0% is still the right line, since it has been used with a formula that read low.

Table 6. Composite sizes in Q4 against the best size at each plant’s new rate

| **Plant**          | **New rate** | **Average size now** | **Best size** | **Sizes within 10% of best** | **Extra cost of Q4 sizes, same precision** |
|--------------------|--------------|----------------------|---------------|------------------------------|--------------------------------------------|
| Omaha              | 1.30%        | 4.8                  | 9             | 5 to 10                      | 12%                                        |
| Council Bluffs     | 1.36%        | 4.7                  | 8             | 5 to 10                      | 12%                                        |
| Grand Island       | 1.25%        | 2.8                  | 9             | 6 to 10                      | 49%                                        |
| Kearney (at 0.25%) | 0.00%        | 4.8                  | 10            | 9 to 10                      | 56%                                        |
| Sioux Falls        | 1.20%        | 7.4                  | 9             | 6 to 10                      | 4%                                         |
| Marshall           | 7.95%        | 9.2                  | 3             | 2 to 5                       | 60%                                        |
| St. Joseph         | 0.95%        | 3.9                  | 10            | 6 to 10                      | 33%                                        |
| Topeka             | 6.86%        | 4.5                  | 3             | 3 to 5                       | 5%                                         |

Kearney had no positives, so it is judged at 0.25%, the lowest rate in Table 3. Size 10 is best anywhere in its interval.

At standard cost Marshall’s Q4 monitoring came to \$25,185, of which \$17,363 (69%) was follow-up on 485 sites (20 of them due in June). About 232 composites of 3 would have given the same precision for about \$15,900. That would mean 696 swabs, not 948, so fewer sites seen: a trade for Food Safety to weigh. Topeka is close to its best already. Grand Island, St. Joseph and Kearney would gain from larger composites.

###### If the lab’s sensitivity or specificity is a bit off

We treat Se and Sp as fixed. For a single size, differentiating (1) gives the effect of a small error in each:

|     | \$\$\frac{\partial\widehat{p}}{\partial Se} = - \frac{1 - \widehat{p}}{k} \cdot \frac{y - (1 - Sp)}{J\,(Se - y)},\quad\quad\frac{\partial\widehat{p}}{\partial Sp} = \frac{1 - \widehat{p}}{k\, J}.\$\$ | \(14\) |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

Table 7. New Q4 rates (%) if sensitivity or specificity were at the ends of their 95% intervals

| **Lab value**             | **OMA**  | **CBL**  | **GRI**  | **KRN**  | **SFS**  | **MAR**  | **STJ**  | **TOP**  | **Company** |
|---------------------------|----------|----------|----------|----------|----------|----------|----------|----------|-------------|
| **As used: 96.0%, 99.5%** | **1.30** | **1.36** | **1.25** | **0.00** | **1.20** | **7.95** | **0.95** | **6.86** | **2.80**    |
| Se low: 92.3%             | 1.35     | 1.42     | 1.31     | 0.00     | 1.25     | 8.44     | 0.99     | 7.19     | 2.94        |
| Se high: 98.3%            | 1.27     | 1.33     | 1.22     | 0.00     | 1.17     | 7.68     | 0.93     | 6.68     | 2.71        |
| Sp low: 98.2%             | 1.00     | 1.06     | 0.77     | 0.00     | 1.03     | 7.81     | 0.68     | 6.57     | 2.57        |
| Sp high: 99.9%            | 1.40     | 1.47     | 1.42     | 0.00     | 1.26     | 8.00     | 1.04     | 6.96     | 2.87        |

The ends are exact 95% limits from the verification counts in MV-2025-11: 192 of 200 detected, and 398 of 400 correctly negative. Kearney’s upper limit runs from 0.29% (Sp low) to 0.67% (Sp high).

Sensitivity matters in proportion to the rate: the ends of its range move Marshall by about a quarter to half a point and the five low plants by less than 0.10. Specificity matters in points, about 1/(*kJ*) for each point of error, so it hits low-rate plants with small composites hardest. If it were really 98.2%, Grand Island’s rate would fall from 1.25% to 0.77%. In no case does a plant cross the 5.0% line or Marshall lose first place. The new intervals do not include this uncertainty.

##### 6. Limits

**Clustering within composites (A2) matters most.** Bags are filled in route order, and the export lists one area per bag, so positives may well cluster. Then fewer bags turn positive for the same number of positive swabs, and the estimate reads low, more so for big bags. With a within-bag correlation of 0.05, a true 8.00% would read 7.61%, 7.27% and 6.57% at sizes 3, 5 and 10. At 0.10 it would read 7.25%, 6.66% and 5.60%. So the new rate greatly reduces the size effect but may not remove all of it. Q4 cannot settle the question: allowing for clustering does not significantly improve the fit, but correlations well above 0.10 fit the data just as well. A direct check would be to test some of Marshall’s route groups swab by swab, at \$31.00 per test.

**One rate per plant (A1).** If a plant uses different sizes on routes with different rates, the estimate is a blend. The fit across sizes was acceptable at every plant in Q4. St. Joseph deserves watching: all five positives came from its 69 composites of 5, none from its 59 smaller ones.

**Very few positives in very many composites.** With Sp at 0.995 and no positives in 736 or more composites, (9) has no solution, because even a Listeria-free plant should have shown some false positives. No plant is near this. If it happens, recompute with Sp = 1 and ask the lab to review the specificity.

**Nearly every composite positive.** As the positive share nears 96%, *p̂* runs off toward 100%. At a true rate of 15%, 77% of 10s are positive. Use smaller composites well before that.

**Several positives in one bag (A3).** MV-2025-11 calls its single sensitivity slightly conservative for such bags. If each positive swab had its own 96% chance of detection, Marshall would be 7.80% and not 7.95%.

**Do not use this method** for follow-up swabs, for composites over 10, or for data the lab’s verification did not cover. Table 3 measures precision of the rate only. It does not measure how fast a size finds or pins down a problem, which Food Safety should weigh as well.

##### 7. References

- Clopper CJ, Pearson ES (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. Biometrika 26, 404–413.

- Dorfman R (1943). The detection of defective members of large populations. Annals of Mathematical Statistics 14, 436–440.

- Hepworth G (1996). Exact confidence intervals for proportions estimated by group testing. Biometrics 52, 1134–1146.

- Walter SD, Hildreth SW, Beaty BJ (1980). Estimation of infection rates in populations of organisms using pools of variable size. American Journal of Epidemiology 112, 124–128.

- Zou GY, Huang W, Zhang X (2009). A note on confidence interval estimation for a linear function of binomial proportions. Computational Statistics and Data Analysis 53, 1080–1085.

- Company documents: FS-EMP-204 Rev 6 (procedure and standard costs); MV-2025-11 (composite verification, R. Kealoha).

##### Appendix A. Q4 inputs by composite size

Table A1. Positive / tested non-void routine composites, by number of swabs

| **Plant**      | **1**  | **2**  | **3**   | **4**  | **5**    | **6**  | **7**  | **8**  | **9** | **10**  |
|----------------|--------|--------|---------|--------|----------|--------|--------|--------|-------|---------|
| Omaha          | –      | –      | 2 / 15  | 0 / 14 | 11 / 177 | –      | –      | –      | –     | –       |
| Council Bluffs | –      | 0 / 1  | 2 / 13  | 1 / 19 | 7 / 121  | –      | –      | –      | –     | –       |
| Grand Island   | –      | 1 / 21 | 4 / 108 | –      | –        | –      | –      | –      | –     | –       |
| Kearney        | –      | –      | 0 / 1   | 0 / 19 | 0 / 97   | –      | –      | –      | –     | –       |
| Sioux Falls    | –      | –      | –       | 0 / 3  | 3 / 60   | 0 / 1  | 1 / 12 | –      | 0 / 7 | 8 / 57  |
| Marshall       | –      | –      | –       | –      | 0 / 1    | 8 / 12 | –      | 6 / 13 | 1 / 3 | 38 / 74 |
| St. Joseph     | 0 / 13 | –      | 0 / 39  | 0 / 7  | 5 / 69   | –      | –      | –      | –     | –       |
| Topeka         | –      | 3 / 13 | –       | 3 / 19 | 28 / 95  | –      | –      | –      | –     | –       |

##### Appendix B. Code

Python with numpy and scipy. Inputs are Table A1. Running it on all eight plants reproduces the new columns of Table 5.

import numpy as np  
from scipy.optimize import brentq  
from scipy.stats import binom  
  
SE, SP = 0.960, 0.995 \# MV-2025-11  
J = SE + SP - 1  
  
def prob_pos(p, k): \# equation (2)  
return SE - J \* (1 - p) \*\* k  
  
def loglik(p, k, m, x): \# equation (4)  
q = prob_pos(p, k)  
return np.sum(x \* np.log(q) + (m - x) \* np.log(1 - q))  
  
def score(p, k, m, x): \# equation (5)  
q = prob_pos(p, k)  
return np.sum((x - m \* q) \* J \* k \* (1 - p) \*\* (k - 1) / (q \* (1 - q)))  
  
def rate(k, m, x): \# highest point on a grid, then refine  
if x.sum() == 0:  
return 0.0  
grid = np.append(0, np.geomspace(1e-5, 0.9999, 3000))  
i = int(np.argmax(\[loglik(p, k, m, x) for p in grid\]))  
if i in (0, len(grid) - 1):  
return float(i \> 0)  
return brentq(score, grid\[i - 1\], grid\[i + 1\], args=(k, m, x))  
  
def count_dist(p, k, m): \# distribution of T, the number positive  
f = np.ones(1)  
for kj, mj in zip(k, m):  
f = np.convolve(f, binom.pmf(np.arange(mj + 1), mj, prob_pos(p, kj)))  
return f  
  
def interval(k, m, t, alpha=0.05): \# equations (8) and (9)  
upper_tail = lambda p: count_dist(p, k, m)\[t:\].sum() - alpha / 2  
lower_tail = lambda p: count_dist(p, k, m)\[:t + 1\].sum() - alpha / 2  
if lower_tail(0) \<= 0:  
raise ValueError("Too few positives for this specificity; see section 6")  
low = 0.0 if upper_tail(0) \>= 0 else brentq(upper_tail, 0, 0.9999)  
high = 1.0 if lower_tail(1) \>= 0 else brentq(lower_tail, 0, 1)  
return low, high  
  
def company(n, p, low, high): \# equation (11); arrays by plant  
w = n / n.sum()  
c = np.sum(w \* p)  
return (c, c - np.sqrt(np.sum((w \* (p - low)) \*\* 2)),  
c + np.sqrt(np.sum((w \* (high - p)) \*\* 2)))  
  
\# Grand Island, Q4: 21 composites of 2 (1 positive), 108 of 3 (4 positive)  
k, m, x = np.array(\[2, 3\]), np.array(\[21, 108\]), np.array(\[1, 4\])  
print(rate(k, m, x), interval(k, m, x.sum())) \# 0.01254 (0.00285, 0.03160)

## Q4FY26\_Swab\_Rates\_Old\_and\_New.xlsx

[Open the file](output/Q4FY26_Swab_Rates_Old_and_New.xlsx) · Excel workbook, 14 KB

**Sheet: Q4 FY26**

| Swab positive rate, current and new methods: Listeria spp., Zones 2 and 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q4 FY26 (March 2 to May 31, 2026)     Method: MN-031 (draft)     Intervals are 95%, two-sided |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Current method |   |   | New method (MN-031) |   |   | Rank (1 = highest) |   |
| Plant code | Plant | Routine composites | Composites void | Composites positive | Routine swabs | Current rate | Current low | Current high | New rate | New low | New high | Current rank | New rank |
| OMA | Omaha, NE | 206 | 2 | 13 | 986 | 0.0132 | 0.0061 | 0.0203 | 0.013 | 0.0064 | 0.023 | 5 | 4 |
| CBL | Council Bluffs, IA | 154 | 2 | 10 | 722 | 0.0139 | 0.0053 | 0.0224 | 0.0136 | 0.006 | 0.0261 | 3 | 3 |
| GRI | Grand Island, NE | 129 | 1 | 5 | 366 | 0.0137 | 0.0018 | 0.0256 | 0.0125 | 0.0029 | 0.0316 | 4 | 5 |
| KRN | Kearney, NE | 117 | 0 | 0 | 564 | 0 | 0 | 0 | 0 | 0 | 0.0057 | 8 | 8 |
| SFS | Sioux Falls, SD | 140 | 3 | 12 | 1035 | 0.0116 | 0.0051 | 0.0181 | 0.012 | 0.0058 | 0.0213 | 6 | 6 |
| MAR | Marshall, MO | 103 | 1 | 53 | 948 | 0.0559 | 0.0413 | 0.0705 | 0.0795 | 0.0594 | 0.1056 | 2 | 1 |
| STJ | St. Joseph, MO | 128 | 2 | 5 | 503 | 0.0099 | 0.0013 | 0.0186 | 0.0095 | 0.0021 | 0.0232 | 7 | 7 |
| TOP | Topeka, KS | 127 | 3 | 34 | 577 | 0.0589 | 0.0397 | 0.0781 | 0.0686 | 0.0474 | 0.0958 | 1 | 2 |
| ALL | Company | 1104 | 14 | 132 | 5701 | 0.0232 | 0.0192 | 0.0271 | 0.028 | 0.0235 | 0.0341 |   |   |
| Footnotes to use on the scorecard with the new columns: |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New rate: the swab positive rate that best explains the positive composites, given each composite’s size, test sensitivity 96.0% and specificity 99.5% (MN-031). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Low and High are the 95% interval. It is not the same width on each side, so there is no single plus-or-minus figure. At zero positives the low end is 0.00%. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Void composites and follow-up swabs are left out. The company line is the plant rates weighted by routine swabs (FS-EMP-204, 5.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ranks: Marshall and Topeka are too close to separate, and so are Omaha, Council Bluffs, Grand Island, Sioux Falls and St. Joseph. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Check**

| Check on the new rates |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live formulas. For each plant, observed and expected positives are compared by composite size at the new rate, then weighted as in MN-031, equation 6. The weighted differences should add to zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kearney is the exception: with no positives the balance is negative and the rate is set at 0.00%. No need to paste this sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sensitivity | 0.96 |   |   |   |   |   |   |   |   |   |   |   |   |
| Specificity | 0.995 |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant code | Swabs per composite | Composites | Positive | Chance positive | Expected positive | Weight | Weighted difference | Plant code | Composites agree | Positives agree | Swabs agree | Balance | Result |
| OMA | 3 | 15 | 2 | 0.0417 | 0.625 | 69.9001 | 96.112 | OMA | OK | OK | OK | 0 | OK |
| OMA | 4 | 14 | 0 | 0.0536 | 0.75 | 72.4467 | -54.3377 | CBL | OK | OK | OK | 0 | OK |
| OMA | 5 | 177 | 11 | 0.0653 | 11.5628 | 74.2254 | -41.7743 | GRI | OK | OK | OK | 0 | OK |
| CBL | 2 | 1 | 0 | 0.0308 | 0.0308 | 63.034 | -1.9439 | KRN | OK | OK | OK | -541.327 | OK |
| CBL | 3 | 13 | 2 | 0.0435 | 0.5654 | 67.0004 | 96.1158 | SFS | OK | OK | OK | 0 | OK |
| CBL | 4 | 19 | 1 | 0.056 | 1.0636 | 69.3716 | -4.4131 | MAR | OK | OK | OK | 0 | OK |
| CBL | 5 | 121 | 7 | 0.0683 | 8.2635 | 71.0376 | -89.7587 | STJ | OK | OK | OK | 0 | OK |
| GRI | 2 | 21 | 1 | 0.0288 | 0.6047 | 67.4427 | 26.6612 | TOP | OK | OK | OK | 0 | OK |
| GRI | 3 | 108 | 4 | 0.0405 | 4.3706 | 71.9435 | -26.6612 |   |   |   |   |   |   |
| KRN | 3 | 1 | 0 | 0.005 | 0.005 | 575.879 | -2.8794 | Company new rate, weighted by swabs |   |   |   | 0.028 | OK |
| KRN | 4 | 19 | 0 | 0.005 | 0.095 | 767.839 | -72.9447 |   |   |   |   |   |   |
| KRN | 5 | 97 | 0 | 0.005 | 0.485 | 959.799 | -465.502 |   |   |   |   |   |   |
| SFS | 4 | 3 | 0 | 0.05 | 0.1501 | 77.5242 | -11.6343 |   |   |   |   |   |   |
| SFS | 5 | 60 | 3 | 0.0609 | 3.6567 | 79.5005 | -52.2084 |   |   |   |   |   |   |
| SFS | 6 | 1 | 0 | 0.0717 | 0.0717 | 81.0097 | -5.8112 |   |   |   |   |   |   |
| SFS | 7 | 12 | 1 | 0.0824 | 0.9887 | 82.2407 | 0.9266 |   |   |   |   |   |   |
| SFS | 9 | 7 | 0 | 0.1033 | 0.7233 | 84.2232 | -60.9207 |   |   |   |   |   |   |
| SFS | 10 | 57 | 8 | 0.1136 | 6.4759 | 85.0671 | 129.648 |   |   |   |   |   |   |
| MAR | 5 | 1 | 0 | 0.3289 | 0.3289 | 15.5306 | -5.1081 |   |   |   |   |   |   |
| MAR | 6 | 12 | 8 | 0.3791 | 4.5491 | 16.0869 | 55.515 |   |   |   |   |   |   |
| MAR | 8 | 13 | 6 | 0.4678 | 6.0813 | 17.1824 | -1.3976 |   |   |   |   |   |   |
| MAR | 9 | 3 | 1 | 0.5069 | 1.5208 | 17.7228 | -9.2299 |   |   |   |   |   |   |
| MAR | 10 | 74 | 38 | 0.543 | 40.1788 | 18.2575 | -39.7793 |   |   |   |   |   |   |
| STJ | 1 | 13 | 0 | 0.0141 | 0.1834 | 68.651 | -12.5927 |   |   |   |   |   |   |
| STJ | 3 | 39 | 0 | 0.0321 | 1.2507 | 90.5427 | -113.245 |   |   |   |   |   |   |
| STJ | 4 | 7 | 0 | 0.0409 | 0.2865 | 94.5723 | -27.0906 |   |   |   |   |   |   |
| STJ | 5 | 69 | 5 | 0.0497 | 3.4286 | 97.318 | 152.929 |   |   |   |   |   |   |
| TOP | 2 | 13 | 3 | 0.1316 | 1.7106 | 15.5675 | 20.0725 |   |   |   |   |   |   |
| TOP | 4 | 19 | 3 | 0.2414 | 4.5865 | 16.8534 | -26.7373 |   |   |   |   |   |   |
| TOP | 5 | 95 | 28 | 0.2907 | 27.6175 | 17.4252 | 6.6647 |   |   |   |   |   |   |
