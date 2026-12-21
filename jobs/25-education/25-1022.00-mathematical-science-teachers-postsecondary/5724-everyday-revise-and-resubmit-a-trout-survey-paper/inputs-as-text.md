# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LFB-26-0138\_decision\_and\_reviews.pdf

[Open the file](inputs/LFB-26-0138_decision_and_reviews.pdf) · PDF, 69 KB

```
--- page 1 of 3 ---
LFB-26-0138 · Decision and reviews
Page 1
Letters in Field Biometry
Editorial office · editor@lettersfieldbiometry.org
12 August 2026
Dr. Latoya Bishop
Sourwood Field Institute, Asheville, North Carolina
Manuscript LFB-26-0138: Two passes or three? Removal estimates of brook trout abundance in small
mountain streams
Authors: L. Bishop, T. Castillo, O. Martinez
Decision: Major revision
Revision due: 11 September 2026
Dear Dr. Bishop,
Two reviewers have now read your manuscript. Both find the question useful and the data worth
publishing, and I agree. Both also ask for changes to the analysis, and Reviewer 1 has found an error in
equation (4) that affects every standard error in the paper. I invite you to submit a revised version.
I have two requests of my own.
E1.
The abstract, the discussion and the conclusion must follow from the corrected results. If your
recommendation changes, please say so plainly in all three places.
E2.
Please keep the paper short. It is a good length now, and the new material should fit within our
limits for a Letter.
Please send the revised manuscript and a point-by-point response to all the comments, including mine.
Both should follow the enclosed instructions for revised manuscripts. I expect to send the revision back
to Reviewer 1.
Yours sincerely,
Jean Papadakis
Editor, Letters in Field Biometry

--- page 2 of 3 ---
LFB-26-0138 · Decision and reviews
Page 2
Reviewer 1
The manuscript compares two-pass and three-pass removal estimates from 18 reaches. The question is
practical and the writing is clear. I have one serious concern about the standard errors and several
requests that follow from it.
1.1
Equation (4) is wrong. The second term in the denominator should be (kp)2qk−1, not kp2qk−1. With
k = 2 the correct formula reduces to the Seber and Le Cren variance, Nq2(1 + q)/p3; the printed one
does not. I checked a few entries of Table 2, and they were computed from the printed formula.
For two passes in R01, for example, I obtain a standard error of 20.6 where the table has 7.7.
Please correct the equation and recompute everything that depends on it, in the tables and in the
text.
1.2
Intervals. The symmetric interval, estimate ± 1.96 SE, is a poor one for this problem. In 11 of the
18 reaches the three-pass interval in Table 2 starts below the number of fish actually taken out of
the stream. Once the standard errors are corrected, some will be worse. Please replace these
intervals, for both methods, with 95% profile likelihood intervals for N based on your equation
(1): all N for which twice the drop in log-likelihood from its maximum, with p maximized out at
each N, is no more than 3.84 (Venzon, D. J., and S. H. Moolgavkar. 1988. A method for
computing profile-likelihood-based confidence intervals. Applied Statistics 37: 87–94). Working
over the integers N ≥ T is fine. The likelihood can level off as N grows, so an interval may have no
upper limit. Where that happens, please say so in the table.
1.3
Constant capture probability. With three passes and two parameters, one degree of freedom is
left to test the assumption on which everything rests. Please give the chi-square goodness-of-fit
statistic for each reach, comparing observed and expected catches on the three passes, and the sum
over reaches with its P value. Please also comment on what such a test can and cannot detect with
catches of this size.
1.4
Table 3 does not need simulation. The probability that c2 ≥ c1 for given N and p is a finite sum of
binomial terms. With 1,000 replicates your entries carry standard errors of up to 1.5 percentage
points, which is avoidable. Please replace the table with exact values for the same N and p, and
describe the calculation in Section 2.4.
1.5
Table 2 gives the estimated capture probability for three passes only. Please add it for two passes.
Reviewer 2
I supervise stream surveys and read this paper with interest. I would like to be able to use it. At present
I do not think that the conclusion is supported, and some information that a field reader needs is
missing.
2.1
Table 2 has dashes for two-pass estimates in R08 and R12, but the text does not mention them.
The method failed in two of your 18 reaches. The average difference of −1.5% leaves these out,
and it also hides differences of about 30% in both directions. Please report the failures in the text,
say wherever the average is quoted how many reaches it covers, and give the range and the mean
absolute difference beside it.

--- page 3 of 3 ---
LFB-26-0138 · Decision and reviews
Page 3
2.2
“Two passes are sufficient” is too strong. A supervisor needs to know when two passes are likely
to fail. For each capture probability in Table 3, please give the smallest population size at which
the chance of failure falls below 5%, and turn that into advice in the discussion.
2.3
You recorded young of the year and adults separately and then combined them. Small fish are
usually harder to catch. Please add up the catches over all reaches and estimate the capture
probability for each class, with standard errors, from the three-pass totals. Please also say how far
the total abundance changes when the classes are estimated separately and then added.
2.4
Field readers compare densities, not counts. Please add the three-pass density for each reach, in
trout per 100 m2 of wetted area, to one of the tables.
2.5
Capture probability depends on conductivity and water temperature. I suggest that the authors
model it as a logistic function of these two variables across the 18 reaches.
2.6
Figure 1 needs units on both axes. It would also be more honest with the intervals shown. Please
add them, with arrows where they run off the plot, and mark the two reaches that have no
two-pass estimate.
2.7
Riley and Fausch (1992) is cited twice but is not in the reference list. I believe the reference is:
Riley, S. C., and K. D. Fausch. 1992. Underestimation of trout population size by
maximum-likelihood removal estimates in small streams. North American Journal of Fisheries
Management 12: 768–776.
```

## LFB-26-0138\_manuscript\_as\_submitted.docx

[Open the file](inputs/LFB-26-0138_manuscript_as_submitted.docx) · Word document, 100 KB

Latoya Bishop, Timothy Castillo and Olga Martinez

Sourwood Field Institute, Asheville, North Carolina

Corresponding author: Latoya Bishop, l.bishop@sourwoodfield.org

Manuscript LFB-26-0138, submitted 11 May 2026

#### Abstract

Removal sampling by electrofishing is a standard way of estimating the number of trout in a short reach of stream, and each additional pass costs crew time. We compared two-pass and three-pass removal estimates of brook trout (*Salvelinus fontinalis*) from 18 reaches in six mountain streams of Buncombe and Madison Counties, North Carolina, each sampled once in summer 2025. The two-pass estimates were on average 1.5% lower than the three-pass estimates from the same reaches, and their standard errors were typically 1.8 times as large. Simulation showed that the two-pass method fails to give an estimate in fewer than 10% of reaches holding 50 or more fish when the capture probability is 0.4 or more. We conclude that two passes are sufficient for routine monitoring of brook trout in small streams and that the third pass can be omitted.

*Keywords:* brook trout; capture probability; electrofishing; removal method; standard error

#### 1. Introduction

In the removal method a closed stretch of habitat is fished several times with the same effort, the animals taken on each pass are held out, and the rate at which the catch declines is used to estimate how many were there at the start. The idea goes back to Moran (1951), and Zippin (1956, 1958) gave the maximum likelihood estimates and their large-sample variances. Seber and Le Cren (1967) treated the case of two passes, for which the estimates take a very simple form. Seber (1982) gives a full account.

For trout in small streams the method is usually applied with a backpack electrofisher between two block nets, with two, three or sometimes four passes. Its main weakness is well documented. If the fish that remain are harder to catch than those already taken, the decline in catch is too steep and the population is underestimated (Riley and Fausch 1992; Peterson et al. 2004; Rosenberger and Dunham 2005). Much less has been written for the field supervisor who accepts the method and has to decide how many passes to pay for.

That question arises each year at our institute. Students in the summer field biometry course carry out the electrofishing as part of their training, and the same data serve a small monitoring program. A third pass takes up a large part of the afternoon. If it could be left out, a crew could visit a second reach on the same day. Here we use 18 reaches that were all fished three times, estimate abundance from the first two passes alone and from all three, and compare the results. We also use simulation to find how often the two-pass method would give no estimate at all.

#### 2. Methods

##### 2.1 Field sampling

We chose three reaches in each of six streams: Tanbark Branch, Stillhouse Creek, Hemlock Branch, Upper Dogwood Fork, Little Sourwood Creek and Bearwallow Prong. Reaches were 75 to 100 m long, with mean wetted widths of 2.2 to 4.4 m and elevations of 688 to 1102 m. Each was visited once between 9 June and 22 July 2025. Block nets with 6 mm mesh were set at both ends, and a crew with one backpack electrofisher and two or three netters made three upstream passes, with a wait of at least 30 minutes between passes. Fish were measured, held in a live car outside the nets and returned after the third pass. Trout under 90 mm total length were recorded as young of the year and the rest as adults. The two classes were combined for all analyses reported here.

##### 2.2 Model and estimators

Let *N* be the number of trout in the reach before the first pass and *c_(i)* the number removed on pass *i*, for *i* = 1, …, *k*. Write *T* = *c*₁ + *c*₂ + … + *c_(k)* for the total catch. We assume that the reach is closed, that every fish present has the same probability *p* of capture on every pass, and that fish are captured independently. With *q* = 1 − *p* and *X* = Σ*_(i)* (*k* − *i*) *c_(i)*, the probability of the observed catches is

*L*(*N*, *p*) = { *N*! / \[ (*N* − *T*)! *c*₁! *c*₂! … *c_(k)*! \] } *p^(T)* *q^(kN)* ^(− *X* − *T*) . (1)

For two passes the estimates of Seber and Le Cren (1967) are

*N̂* = *c*₁² / (*c*₁ − *c*₂) , *p̂* = 1 − *c*₂ / *c*₁ , (2)

which require *c*₁ \> *c*₂. When *c*₂ ≥ *c*₁ the catch has not declined and there is no finite estimate; we call this a failure of the two-pass method. For three passes Zippin’s equations have the explicit solution (Seber 1982)

*N̂* = \[ 6*X*² − 3*XT* − *T*² + *T* √(*T*² + 6*XT* − 3*X*²) \] / \[ 18(*X* − *T*) \] , *p̂* = *T* / (3*N̂* − *X*) , (3)

where now *X* = 2*c*₁ + *c*₂. This requires *c*₁ \> *c*₃, which held in every reach.

##### 2.3 Standard errors and intervals

The asymptotic standard error of *N̂* after *k* passes is (Zippin 1956, 1958)

SE(*N̂*) = √{ *N* (1 − *q^(k)*) *q^(k)* / \[ (1 − *q^(k)*)² − *k* *p*² *q^(k)* ⁻ ¹ \] } , (4)

and is evaluated at the estimates. We used equation (4) with *k* = 2 and *k* = 3, and took *N̂* ± 1.96 SE as an approximate 95% confidence interval.

##### 2.4 Comparison and simulation

We compared the two methods by the relative difference between the two-pass and the three-pass estimate, by the ratio of their standard errors, and by whether the two-pass interval contained the three-pass estimate. To find how often the two-pass method fails, we simulated 1,000 reaches for each combination of five population sizes (20, 30, 50, 75 and 100 fish) and five capture probabilities (0.3 to 0.7), and recorded the percentage in which *c*₂ ≥ *c*₁. Calculations were done in Python.

#### 3. Results

The crews removed 838 trout: 517 on the first pass, 224 on the second and 97 on the third (Table 1). Three-pass estimates ranged from 34.7 to 87.6 fish per reach, and the estimated capture probability ranged from 0.14 to 0.81 with a mean of 0.54 (Table 2).

The two-pass and three-pass estimates are compared in Table 2 and Figure 1. The mean relative difference was −1.5%, so that on average the two methods agreed closely. The standard error of the two-pass estimate was larger than that of the three-pass estimate in most reaches, with a median ratio of 1.8. The median coefficient of variation was 8.0% for two passes and 4.6% for three. The two-pass interval contained the three-pass estimate in 12 of 16 reaches.

In the simulations the two-pass method failed most often when there were few fish and they were hard to catch (Table 3). With 20 fish and a capture probability of 0.3 it failed in 31.8% of simulated reaches. With 50 or more fish and a capture probability of at least 0.4 the failure rate was below 10%, and at a capture probability of 0.6 or more failures were rare except in the smallest populations.

#### 4. Discussion

The two-pass estimates were close to the three-pass estimates on average, and we found no sign of a consistent bias in one direction. Some loss of precision is to be expected when a third of the fishing effort is left out. The loss was modest: even with two passes, the coefficient of variation in a typical reach was 8%, well inside the 25% that we have set as the target for our own monitoring.

The failures of the two-pass method are a practical nuisance, because a crew that has packed up and gone home cannot make a third pass. Table 3 suggests that they will be uncommon in reaches of the size and quality that we sampled. Where very few fish are expected a supervisor may prefer to plan for three passes.

Both estimates rest on the same assumptions, and agreement between them does not show that either is right. If capture probability falls from pass to pass, both will be too low (Riley and Fausch 1992; Peterson et al. 2004). Rosenberger and Dunham (2005) compared removal estimates with mark–recapture estimates and give a fuller view of this problem than our data allow. Our reaches were also each visited once, in one summer.

We conclude that two passes are sufficient for routine monitoring of brook trout in small streams. The third pass can be omitted, and the time saved can be used to sample more reaches.

#### Acknowledgments

We thank Sophia Begay and Madison Shaw, who led the field crews, Dwight Brown, who maintained the equipment and netted at several reaches, and the students of the 2025 field biometry course. The work was paid for from the general fund of the Sourwood Field Institute.

#### Data availability

The catch data and the analysis script are available from the corresponding author.

#### References

Moran, P. A. P. 1951. A mathematical theory of animal trapping. *Biometrika* 38: 307–311.

Peterson, J. T., R. F. Thurow, and J. W. Guzevich. 2004. An evaluation of multipass electrofishing for estimating the abundance of stream-dwelling salmonids. *Transactions of the American Fisheries Society* 133: 462–475.

Rosenberger, A. E., and J. B. Dunham. 2005. Validation of abundance estimates from mark–recapture and removal techniques for rainbow trout captured by electrofishing in small streams. *North American Journal of Fisheries Management* 25: 1395–1410.

Seber, G. A. F. 1982. *The Estimation of Animal Abundance and Related Parameters*. 2nd edition. Griffin, London.

Seber, G. A. F., and E. D. Le Cren. 1967. Estimating population parameters from catches large relative to the population. *Journal of Animal Ecology* 36: 631–643.

Zippin, C. 1956. An evaluation of the removal method of estimating animal populations. *Biometrics* 12: 163–189.

Zippin, C. 1958. The removal method of population estimation. *Journal of Wildlife Management* 22: 82–90.

Table 1. Reaches sampled in 2025 and number of brook trout removed on each pass.

| Reach | Stream                | Date   | Length (m) | Width (m) | *c*₁ | *c*₂ | *c*₃ | *T* |
|-------|-----------------------|--------|------------|-----------|------|------|------|-----|
| R01   | Tanbark Branch        | 9 Jun  | 100        | 2.9       | 28   | 16   | 3    | 47  |
| R02   | Tanbark Branch        | 10 Jun | 100        | 3.1       | 40   | 20   | 5    | 65  |
| R03   | Tanbark Branch        | 11 Jun | 92         | 3.4       | 38   | 8    | 1    | 47  |
| R04   | Stillhouse Creek      | 16 Jun | 100        | 2.4       | 34   | 6    | 5    | 45  |
| R05   | Stillhouse Creek      | 17 Jun | 85         | 2.6       | 22   | 7    | 4    | 33  |
| R06   | Stillhouse Creek      | 18 Jun | 100        | 2.8       | 33   | 14   | 7    | 54  |
| R07   | Hemlock Branch        | 23 Jun | 100        | 3.6       | 42   | 12   | 6    | 60  |
| R08   | Hemlock Branch        | 25 Jun | 78         | 4.1       | 18   | 20   | 6    | 44  |
| R09   | Hemlock Branch        | 26 Jun | 90         | 3.3       | 19   | 6    | 8    | 33  |
| R10   | Upper Dogwood Fork    | 1 Jul  | 100        | 3.0       | 42   | 15   | 7    | 64  |
| R11   | Upper Dogwood Fork    | 2 Jul  | 75         | 2.2       | 30   | 7    | 1    | 38  |
| R12   | Upper Dogwood Fork    | 3 Jul  | 100        | 3.9       | 10   | 14   | 7    | 31  |
| R13   | Little Sourwood Creek | 8 Jul  | 100        | 2.7       | 27   | 14   | 5    | 46  |
| R14   | Little Sourwood Creek | 9 Jul  | 100        | 2.8       | 39   | 21   | 5    | 65  |
| R15   | Little Sourwood Creek | 10 Jul | 88         | 2.5       | 17   | 7    | 6    | 30  |
| R16   | Bearwallow Prong      | 15 Jul | 100        | 4.4       | 26   | 15   | 8    | 49  |
| R17   | Bearwallow Prong      | 16 Jul | 96         | 3.8       | 18   | 4    | 7    | 29  |
| R18   | Bearwallow Prong      | 22 Jul | 100        | 4.2       | 34   | 18   | 6    | 58  |
| Total |                       |        |            |           | 517  | 224  | 97   | 838 |

Table 2. Two-pass and three-pass estimates of the number of brook trout in each reach, with standard errors (SE) and approximate 95% confidence intervals.

|       | Two passes |     |               | Three passes |      |      |               |
|-------|------------|-----|---------------|--------------|------|------|---------------|
| Reach | *N̂*        | SE  | 95% CI        | *N̂*          | *p̂*  | SE   | 95% CI        |
| R01   | 65.3       | 7.7 | 50.3 to 80.4  | 50.4         | 0.59 | 2.1  | 46.2 to 54.5  |
| R02   | 80.0       | 6.9 | 66.4 to 93.6  | 69.4         | 0.60 | 2.4  | 64.7 to 74.2  |
| R03   | 48.1       | 1.8 | 44.7 to 51.6  | 47.3         | 0.81 | 0.6  | 46.2 to 48.5  |
| R04   | 41.3       | 1.3 | 38.7 to 43.9  | 46.4         | 0.69 | 1.3  | 43.9 to 48.9  |
| R05   | 32.3       | 2.4 | 27.6 to 37.0  | 35.1         | 0.61 | 1.7  | 31.8 to 38.4  |
| R06   | 57.3       | 4.7 | 48.2 to 66.4  | 59.5         | 0.55 | 2.8  | 54.0 to 64.9  |
| R07   | 58.8       | 2.8 | 53.3 to 64.3  | 62.6         | 0.65 | 1.8  | 59.1 to 66.1  |
| R08   | –          | –   | –             | 61.3         | 0.34 | 5.9  | 49.9 to 72.8  |
| R09   | 27.8       | 2.2 | 23.5 to 32.1  | 41.7         | 0.41 | 3.9  | 34.0 to 49.4  |
| R10   | 65.3       | 3.9 | 57.6 to 73.1  | 68.1         | 0.61 | 2.3  | 63.6 to 72.7  |
| R11   | 39.1       | 1.8 | 35.6 to 42.7  | 38.4         | 0.79 | 0.6  | 37.1 to 39.6  |
| R12   | –          | –   | –             | 87.6         | 0.14 | 15.4 | 57.3 to 117.8 |
| R13   | 56.1       | 6.1 | 44.1 to 68.1  | 50.7         | 0.55 | 2.6  | 45.7 to 55.8  |
| R14   | 84.5       | 8.0 | 68.9 to 100.1 | 69.9         | 0.59 | 2.6  | 64.9 to 75.0  |
| R15   | 28.9       | 3.2 | 22.7 to 35.1  | 36.4         | 0.44 | 3.3  | 30.0 to 42.7  |
| R16   | 61.5       | 7.6 | 46.6 to 76.3  | 59.4         | 0.44 | 4.1  | 51.3 to 67.5  |
| R17   | 23.1       | 1.3 | 20.6 to 25.7  | 34.7         | 0.45 | 3.0  | 28.7 to 40.6  |
| R18   | 72.2       | 7.2 | 58.2 to 86.3  | 63.8         | 0.55 | 2.9  | 58.2 to 69.4  |

Table 3. Percentage of simulated reaches in which the two-pass method failed (*c*₂ ≥ *c*₁), by population size and capture probability. Each entry is from 1,000 simulated reaches.

| *N* | *p* = 0.3 | *p* = 0.4 | *p* = 0.5 | *p* = 0.6 | *p* = 0.7 |
|-----|-----------|-----------|-----------|-----------|-----------|
| 20  | 31.8      | 21.7      | 11.6      | 4.8       | 1.3       |
| 30  | 28.4      | 17.7      | 7.2       | 1.4       | 0.0       |
| 50  | 21.6      | 9.1       | 2.4       | 0.3       | 0.0       |
| 75  | 16.5      | 4.5       | 0.4       | 0.0       | 0.0       |
| 100 | 11.0      | 1.8       | 0.2       | 0.0       | 0.0       |

(picture)

Figure 1. Two-pass estimate of abundance plotted against the three-pass estimate from the same reach. The line shows equality.

## LFB\_instructions\_revised\_manuscripts.pdf

[Open the file](inputs/LFB_instructions_revised_manuscripts.pdf) · PDF, 64 KB

```
Letters in Field Biometry · Instructions for revised manuscripts
Page 1
Letters in Field Biometry
Instructions for authors: revised manuscripts (Letters) · in force from January 2026
What to send
1.
The revised manuscript, as one Word file (.docx) with tables and figures at the end.
2.
A response to the editor and reviewers, as a separate Word file (.docx).
The revised manuscript
3.
Set new or changed text in blue, in the tables as well as in the body. Deleted text need not be
shown.
4.
Keep continuous line numbers and numbered sections.
5.
Limits for a Letter: abstract, 200 words; main text from the Introduction to the end of the
Discussion, 3,500 words; tables and figures, six in all.
6.
Put the manuscript number and the date of the revision under the authors’ names.
7.
Number tables, figures and equations in the order in which they are first mentioned. A table
should be understandable without the text: define abbreviations in the title or a note.
8.
Give estimates of abundance, their standard errors and percentages to one decimal place. Give
capture probabilities and P values to two decimal places, or P < 0.01. Interval limits found over
whole numbers are given as whole numbers.
9.
Figures must be legible in black and white at a width of 85 or 175 mm, at 300 dpi or better.
10.
List references alphabetically in the style of the journal, for example: Moran, P. A. P. 1951. A
mathematical theory of animal trapping. Biometrika 38: 307–311. Every work cited must be
listed, and every work listed must be cited.
The response
11.
Quote each comment in full under its number and put your reply beneath it.
12.
In each reply say what was changed and in which section, table or figure. Give the main new
result where there is one, so that the reviewer does not have to look for it.
13.
You may decline a suggestion. Give the reason, and say whether the manuscript now mentions the
point.
14.
If an error is corrected, say which published or submitted results it affected and whether the
conclusions changed.
```

## removal\_analysis.py

[Open the file](inputs/removal_analysis.py) · Python code, 4 KB

```
"""
removal_analysis.py
Two-pass and three-pass removal estimates, trout survey of summer 2025.
Produces Tables 1-3 and Figure 1 of Bishop, Castillo and Martinez (LFB-26-0138).

T. Castillo, Sourwood Field Institute
Version used for the submission of 11 May 2026

Usage:  python removal_analysis.py trout_catches_2025.xlsx
Needs:  numpy, pandas, openpyxl, matplotlib
"""
import sys

import numpy as np
import pandas as pd

Z = 1.96
NSIM = 1000
SEED = 20260504


def read_catches(path):
    d = pd.read_excel(path, sheet_name="catches")
    for j in (1, 2, 3):                       # age classes combined
        d[f"c{j}"] = d[f"p{j}_yoy"] + d[f"p{j}_adult"]
    return d


def two_pass(c1, c2):
    """Seber and Le Cren (1967). Returns (N, p), or (nan, nan) if c2 >= c1."""
    if c2 >= c1:
        return np.nan, np.nan
    return c1**2 / (c1 - c2), 1 - c2 / c1


def three_pass(c1, c2, c3):
    """Explicit solution of Zippin's equations for k = 3 (Seber 1982)."""
    T = c1 + c2 + c3
    X = 2 * c1 + c2
    if c3 >= c1:
        return np.nan, np.nan
    root = np.sqrt(T**2 + 6 * X * T - 3 * X**2)
    N = (6 * X**2 - 3 * X * T - T**2 + T * root) / (18 * (X - T))
    return N, T / (3 * N - X)


def se_N(N, p, k):
    """Asymptotic standard error of N after k passes, equation (4)."""
    q = 1 - p
    num = N * (1 - q**k) * q**k
    den = (1 - q**k) ** 2 - k * p**2 * q ** (k - 1)
    return np.sqrt(num / den)


def table2(d):
    rows = []
    for r in d.itertuples():
        N2, p2 = two_pass(r.c1, r.c2)
        N3, p3 = three_pass(r.c1, r.c2, r.c3)
        s2, s3 = se_N(N2, p2, 2), se_N(N3, p3, 3)
        rows.append(dict(reach=r.reach,
                         N2=N2, p2=p2, se2=s2, lo2=N2 - Z * s2, hi2=N2 + Z * s2,
                         N3=N3, p3=p3, se3=s3, lo3=N3 - Z * s3, hi3=N3 + Z * s3))
    return pd.DataFrame(rows)


def table3(Ns=(20, 30, 50, 75, 100), ps=(0.3, 0.4, 0.5, 0.6, 0.7)):
    """Percentage of simulated reaches in which c2 >= c1."""
    rng = np.random.default_rng(SEED)
    out = pd.DataFrame(index=Ns, columns=ps, dtype=float)
    for N in Ns:
        for p in ps:
            c1 = rng.binomial(N, p, NSIM)
            c2 = rng.binomial(N - c1, p)
            out.loc[N, p] = 100 * np.mean(c2 >= c1)
    return out


def figure1(t2, path="figure1.png"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "serif"
    ok = t2.dropna(subset=["N2"])
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    ax.plot([0, 100], [0, 100], color="0.5", lw=0.8)
    ax.plot(ok.N3, ok.N2, "o", ms=5, mfc="white", mec="black")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_aspect("equal")
    ax.set_xlabel("Three-pass estimate")
    ax.set_ylabel("Two-pass estimate")
    fig.tight_layout()
    fig.savefig(path, dpi=300)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "trout_catches_2025.xlsx"
    d = read_catches(path)
    print("\nTable 1")
    print(d[["reach", "stream", "date", "length_m", "width_m", "c1", "c2", "c3"]].to_string(index=False))
    t2 = table2(d)
    print("\nTable 2")
    print(t2.round(2).to_string(index=False))
    ok = t2.dropna(subset=["N2"])
    print("\nmean relative difference, two-pass against three-pass: %.1f%%"
          % (100 * (ok.N2 / ok.N3 - 1).mean()))
    print("median ratio of standard errors: %.1f" % (ok.se2 / ok.se3).median())
    print("two-pass interval contains three-pass estimate: %d of %d"
          % (((ok.lo2 <= ok.N3) & (ok.N3 <= ok.hi2)).sum(), len(ok)))
    print("\nTable 3")
    print(table3().round(1).to_string())
    figure1(t2)
```

## trout\_catches\_2025.xlsx

[Open the file](inputs/trout_catches_2025.xlsx) · Excel workbook, 8 KB

**Sheet: catches**

| reach | stream | date | length\_m | width\_m | elev\_m | temp\_start\_C | p1\_yoy | p1\_adult | p2\_yoy | p2\_adult | p3\_yoy | p3\_adult | crew\_lead | field\_notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | Tanbark Branch | 2025-06-09 | 100 | 2.9 | 905 | 13.1 | 16 | 12 | 8 | 8 | 2 | 1 | S. Begay | Reach ends at culvert outlet. |
| R02 | Tanbark Branch | 2025-06-10 | 100 | 3.1 | 948 | 13.4 | 15 | 25 | 14 | 6 | 4 | 1 | M. Shaw |   |
| R03 | Tanbark Branch | 2025-06-11 | 92 | 3.4 | 1010 | 12.8 | 16 | 22 | 3 | 5 | 1 | 0 | S. Begay |   |
| R04 | Stillhouse Creek | 2025-06-16 | 100 | 2.4 | 872 | 13.9 | 19 | 15 | 6 | 0 | 5 | 0 | S. Begay | No adults after pass 1. |
| R05 | Stillhouse Creek | 2025-06-17 | 85 | 2.6 | 921 | 13.7 | 13 | 9 | 5 | 2 | 4 | 0 | M. Shaw | Reach shortened to 85 m, bedrock slide above. |
| R06 | Stillhouse Creek | 2025-06-18 | 100 | 2.8 | 966 | 13.2 | 16 | 17 | 7 | 7 | 3 | 4 | S. Begay |   |
| R07 | Hemlock Branch | 2025-06-23 | 100 | 3.6 | 780 | 15 | 20 | 22 | 8 | 4 | 3 | 3 | S. Begay |   |
| R08 | Hemlock Branch | 2025-06-25 | 78 | 4.1 | 812 | 14.8 | 14 | 4 | 15 | 5 | 3 | 3 | M. Shaw | Two deep undercut pools; crew worked them more slowly on pass 2. |
| R09 | Hemlock Branch | 2025-06-26 | 90 | 3.3 | 845 | 14.4 | 11 | 8 | 4 | 2 | 7 | 1 | S. Begay | YOY in margin cobble, several missed on passes 1 and 2. |
| R10 | Upper Dogwood Fork | 2025-07-01 | 100 | 3 | 1034 | 12.6 | 17 | 25 | 7 | 8 | 5 | 2 | S. Begay |   |
| R11 | Upper Dogwood Fork | 2025-07-02 | 75 | 2.2 | 1071 | 12.3 | 10 | 20 | 4 | 3 | 0 | 1 | M. Shaw | Reach shortened to 75 m, falls at upper end. |
| R12 | Upper Dogwood Fork | 2025-07-03 | 100 | 3.9 | 1102 | 12.5 | 8 | 2 | 8 | 6 | 6 | 1 | S. Begay | Thunderstorm previous evening, water still coloured on pass 1. Fewer fish seen than expected. |
| R13 | Little Sourwood Creek | 2025-07-08 | 100 | 2.7 | 742 | 15.6 | 13 | 14 | 9 | 5 | 4 | 1 | S. Begay |   |
| R14 | Little Sourwood Creek | 2025-07-09 | 100 | 2.8 | 769 | 15.4 | 17 | 22 | 7 | 14 | 2 | 3 | M. Shaw |   |
| R15 | Little Sourwood Creek | 2025-07-10 | 88 | 2.5 | 803 | 15.1 | 10 | 7 | 4 | 3 | 6 | 0 | S. Begay |   |
| R16 | Bearwallow Prong | 2025-07-15 | 100 | 4.4 | 688 | 16.8 | 6 | 20 | 8 | 7 | 3 | 5 | S. Begay | Widest reach; third netter added (D. Brown). |
| R17 | Bearwallow Prong | 2025-07-16 | 96 | 3.8 | 715 | 16.6 | 13 | 5 | 3 | 1 | 5 | 2 | M. Shaw | Late start, 11:40. YOY along left margin on pass 3. |
| R18 | Bearwallow Prong | 2025-07-22 | 100 | 4.2 | 757 | 16.2 | 18 | 16 | 10 | 8 | 3 | 3 | S. Begay |   |

**Sheet: columns**

| column | meaning |
|---|---|
| reach | Reach number, R01 to R18. Three reaches per stream, numbered upstream. |
| date | Date of the single visit, summer 2025 |
| length\_m | Length of blocked reach along the thalweg, m |
| width\_m | Mean wetted width from 10 transects, m |
| elev\_m | Elevation at lower block net, m |
| temp\_start\_C | Water temperature at the start of the day's work, °C (one reading) |
| p1\_yoy, p2\_yoy, p3\_yoy | Trout under 90 mm total length (young of the year) removed on passes 1, 2 and 3 |
| p1\_adult, p2\_adult, p3\_adult | Trout of 90 mm total length or more removed on passes 1, 2 and 3 |
| crew\_lead | Person who signed the field sheet |
| field\_notes | Remarks copied from the field sheet |
| Entered by | M. Shaw, 4 August 2025; checked against field sheets by S. Begay, 11 August 2025 |
