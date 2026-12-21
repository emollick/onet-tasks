# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LFB-26-0138\_response\_to\_reviewers.docx

[Open the file](output/LFB-26-0138_response_to_reviewers.docx) · Word document, 43 KB

Manuscript LFB-26-0138: Two passes or three? Removal estimates of brook trout abundance in small mountain streams

Latoya Bishop, Timothy Castillo and Olga Martinez  
Sourwood Field Institute, Asheville, North Carolina

31 August 2026

Dear Jean Papadakis,

Thank you for the two reviews and for the chance to revise. Reviewer 1 is right about equation (4). We have corrected it and recomputed everything that depends on it. **The corrected results do not support our original conclusion, and we have reversed it: we now recommend three passes for routine monitoring, not two.**

We have followed every request except 2.5, which our data do not allow; the revised manuscript names this as a limitation. New and changed text in the manuscript is blue. Below, each comment is quoted in full and our reply follows. Section, table and figure numbers are those of the revised manuscript.

Yours sincerely,

Latoya Bishop, Timothy Castillo and Olga Martinez

#### Editor

##### Comment E1

The abstract, the discussion and the conclusion must follow from the corrected results. If your recommendation changes, please say so plainly in all three places.

**Reply.** The recommendation has changed, from two passes to three. The new one is stated in the last two sentences of the abstract, in the first two paragraphs of the Discussion (Section 4) and in its final paragraph, which is our conclusion. The main reasons are these:

- Two passes missed our target for precision (a coefficient of variation of 25%) in five of the 18 reaches, two of them because there was no estimate at all. Three passes missed it in one.

- In six of the 16 reaches with a two-pass estimate, that estimate was smaller than the number of trout the three passes actually removed.

- In six of the 16 reaches the upper limit of the two-pass interval was more than twice the estimate.

We keep one exception: two passes can be defended where capture probability is already known to be about 0.6 or more and at least 20 fish are expected. The manuscript gives the new recommendation without describing the earlier one, since readers will not have seen the submitted version.

##### Comment E2

Please keep the paper short. It is a good length now, and the new material should fit within our limits for a Letter.

**Reply.** The revision is within the limits. The abstract has 195 words (limit 200), the main text has about 2,890 (limit 3,500), and there are four tables and one figure (limit six). The submitted main text had about 1,270 words; the growth is the new methods and results that the reviewers asked for. Table 4, on the age classes, is the only added item; the other new results went into Tables 2 and 3.

#### Reviewer 1

##### General remarks

The manuscript compares two-pass and three-pass removal estimates from 18 reaches. The question is practical and the writing is clear. I have one serious concern about the standard errors and several requests that follow from it.

**Reply.** Thank you. The concern was justified, and acting on it changed our conclusion.

##### Comment 1.1

**Equation (4) is wrong.** The second term in the denominator should be (*kp*)²*q^(k)*⁻¹, not *kp*²*q^(k)*⁻¹. With *k* = 2 the correct formula reduces to the Seber and Le Cren variance, *Nq*²(1 + *q*)/*p*³; the printed one does not. I checked a few entries of Table 2, and they were computed from the printed formula. For two passes in R01, for example, I obtain a standard error of 20.6 where the table has 7.7. Please correct the equation and recompute everything that depends on it, in the tables and in the text.

**Reply.** You are right, and we are grateful. The same mistake was in our analysis script, so every standard error in the paper was too small. We have corrected equation (4) and added a sentence noting that it reduces to the Seber and Le Cren variance when *k* = 2 (Section 2.3). For R01 with two passes we now also obtain 20.6. The results affected are:

| **Result**                                                                   | **Submitted** | **Corrected** |
|------------------------------------------------------------------------------|---------------|---------------|
| Standard errors, two passes (Table 2)                                        | 1.3 to 8.0    | 1.6 to 20.6   |
| Standard errors, three passes (Table 2)                                      | 0.6 to 15.4   | 0.6 to 106.7  |
| Median ratio of standard errors, two passes to three (abstract, Section 3.2) | 1.8           | 2.3           |
| Reaches where the two-pass standard error is the larger (Section 3.2)        | “most”        | 13 of 16      |
| Median coefficient of variation, two passes (Sections 3.2 and 4)             | 8.0%          | 13.7%         |
| Median coefficient of variation, three passes (Section 3.2)                  | 4.6%          | 6.8%          |
| Two-pass interval contains the three-pass estimate (Section 3.2)^(†)         | 12 of 16      | 13 of 16      |

^(†) The corrected count uses the profile likelihood intervals of comment 1.2.

All the confidence intervals in Table 2 were affected as well, and so was our statement that the loss of precision is modest. The estimates *N̂* and *p̂*, the mean difference of −1.5%, and Tables 1 and 3 did not depend on equation (4). The conclusion did, and it has been reversed (see E1).

##### Comment 1.2

**Intervals.** The symmetric interval, estimate ± 1.96 SE, is a poor one for this problem. In 11 of the 18 reaches the three-pass interval in Table 2 starts below the number of fish actually taken out of the stream. Once the standard errors are corrected, some will be worse. Please replace these intervals, for both methods, with 95% profile likelihood intervals for *N* based on your equation (1): all *N* for which twice the drop in log-likelihood from its maximum, with *p* maximized out at each *N*, is no more than 3.84 (Venzon, D. J., and S. H. Moolgavkar. 1988. A method for computing profile-likelihood-based confidence intervals. *Applied Statistics* 37: 87–94). Working over the integers *N* ≥ *T* is fine. The likelihood can level off as *N* grows, so an interval may have no upper limit. Where that happens, please say so in the table.

**Reply.** Done for both methods, as you describe, over the integers *N* ≥ *T*. The method is in Section 2.3, the intervals are in Table 2 and Figure 1, and the reference is in the list. With the corrected standard errors, the symmetric three-pass interval would have started below the catch in all 18 reaches.

The interval has no upper limit in three cases: two passes in R08 (51 to ∞) and R12 (32 to ∞), and three passes in R12 (35 to ∞). Table 2 marks them with ∞ and explains the symbol in a note. Where limits exist, the two-pass upper limit can still be very high, for example 46 to 448 in R01 and 43 to 751 in R16, against 47 to 58 and 50 to 89 with three passes (Section 3.2).

One detail may help if you check our figures. The maximum of equation (1) over the integers usually lies a little below the *N̂* of equations (2) and (3), which rests on a large-sample approximation. The gap is largest for three passes in R12, where the maximum is at 64 and *N̂* is 87.6. We measured the drop from the integer maximum, and Section 2.3 says so.

##### Comment 1.3

**Constant capture probability.** With three passes and two parameters, one degree of freedom is left to test the assumption on which everything rests. Please give the chi-square goodness-of-fit statistic for each reach, comparing observed and expected catches on the three passes, and the sum over reaches with its *P* value. Please also comment on what such a test can and cannot detect with catches of this size.

**Reply.** The statistic for each reach is in the last column of Table 2, with the sum beneath it; the method is in Section 2.5 and the results are in Section 3.4. The sum is 23.60 on 18 degrees of freedom (*P* = 0.17). Two reaches exceed the 5% point of 3.84: R08 (4.24) and R17 (3.91).

On what the test can detect, we calculated its power exactly for a reach of 50 fish (Section 3.4). If capture probability falls from 0.60 on the first pass to 0.40 on the next two, the test rejects only 13.9% of the time. If it falls gradually, from 0.60 to 0.50 to 0.40, the test rejects 5.2% of the time, about as often as when nothing changes, although the estimate is then 7.9% too low. The expected third catch is also below five in seven reaches, so the chi-square approximation is rough there.

Some changes cannot be detected at any sample size. If capture probability falls from 0.60 to 0.50 to 0.33, the expected catches are exactly those of a constant probability of 0.67, and the estimate is 10.0% too low. The third paragraph of the Discussion says plainly that the test gives little protection against a falling capture probability.

##### Comment 1.4

**Table 3 does not need simulation.** The probability that *c*₂ ≥ *c*₁ for given *N* and *p* is a finite sum of binomial terms. With 1,000 replicates your entries carry standard errors of up to 1.5 percentage points, which is avoidable. Please replace the table with exact values for the same *N* and *p*, and describe the calculation in Section 2.4.

**Reply.** Done. Table 3 now gives exact values for the same *N* and *p*, the calculation is described in Section 2.4 with the new equation (6), and the simulation has been removed. No entry moved by more than 2.2 percentage points; for 20 fish and *p* = 0.3 the failure rate is 34.0%, where the simulation gave 31.8%. The statement that failure is below 10% with 50 or more fish and *p* of at least 0.4 still holds.

##### Comment 1.5

Table 2 gives the estimated capture probability for three passes only. Please add it for two passes.

**Reply.** Added to Table 2. The two-pass *p̂* ranges from 0.42 (R16) to 0.82 (R04). In R09, R15 and R17 it is well above the three-pass value (0.68, 0.59 and 0.78 against 0.41, 0.44 and 0.45), and these are the three reaches where the two-pass standard error is the smaller of the two. Section 3.2 makes this point.

#### Reviewer 2

##### General remarks

I supervise stream surveys and read this paper with interest. I would like to be able to use it. At present I do not think that the conclusion is supported, and some information that a field reader needs is missing.

**Reply.** Thank you. We agree about the conclusion, and it has changed. We hope that the planning advice in Section 4, the densities and the age-class results now make the paper useful in the field.

##### Comment 2.1

Table 2 has dashes for two-pass estimates in R08 and R12, but the text does not mention them. The method failed in two of your 18 reaches. The average difference of −1.5% leaves these out, and it also hides differences of about 30% in both directions. Please report the failures in the text, say wherever the average is quoted how many reaches it covers, and give the range and the mean absolute difference beside it.

**Reply.** Done in the abstract and in Section 3.2, the two places where the average is quoted. The average of −1.5% covers 16 reaches. The differences range from −33.4% (R09) to +29.7% (R01), and the mean absolute difference is 13.6%. Where the Discussion refers to the average, it gives the number of reaches and the range as well. The failures in R08 and R12 are reported in the abstract, in Section 3.2 and in the first paragraph of the Discussion. Section 3.2 also gives what the field sheets say about them: slower work in two deep pools on the second pass in R08, and colored water on the first pass in R12.

##### Comment 2.2

“Two passes are sufficient” is too strong. A supervisor needs to know when two passes are likely to fail. For each capture probability in Table 3, please give the smallest population size at which the chance of failure falls below 5%, and turn that into advice in the discussion.

**Reply.** We agree, and the statement has gone. The smallest population sizes are in a new last row of Table 3 and in Section 3.3: 180 fish at a capture probability of 0.3, 72 at 0.4, 35 at 0.5, 19 at 0.6 and 11 at 0.7.

The second paragraph of the Discussion turns these into advice. Two passes should be planned only where earlier three-pass surveys have shown a capture probability of about 0.6 or more and at least 20 fish are expected. A crew that does plan two passes should compare the catches before lifting the nets, and make a third pass if the second catch is more than half the first. We add that avoiding failure is not enough when fish are hard to catch: our 25% target needs 144 fish at a capture probability of 0.4 with two passes, but 29 with three (Section 3.3).

##### Comment 2.3

You recorded young of the year and adults separately and then combined them. Small fish are usually harder to catch. Please add up the catches over all reaches and estimate the capture probability for each class, with standard errors, from the three-pass totals. Please also say how far the total abundance changes when the classes are estimated separately and then added.

**Reply.** Done in the new Table 4 and Section 3.5; the formula for the standard error of capture probability is the new equation (5) in Section 2.3. Small fish were indeed harder to catch. The estimated capture probability is 0.49 (SE 0.03) for young of the year and 0.65 (SE 0.03) for adults.

From the pooled totals, estimating the classes separately and adding them raises total abundance from 912.1 to 924.7 fish, or by 1.4%. We also made the comparison reach by reach, where the sum of the 18 estimates rises from 982.7 to 1035.0, or by 5.3%, but some of those estimates rest on fewer than ten fish.

##### Comment 2.4

Field readers compare densities, not counts. Please add the three-pass density for each reach, in trout per 100 m² of wetted area, to one of the tables.

**Reply.** Added to Table 2. Densities range from 9.5 (R17) to 25.0 (R14) trout per 100 m², with a median of 18.1 (Section 3.1). Wetted area is reach length times mean wetted width, both in Table 1.

##### Comment 2.5

Capture probability depends on conductivity and water temperature. I suggest that the authors model it as a logistic function of these two variables across the 18 reaches.

**Reply.** We thank the reviewer for this suggestion and agree that both variables matter. Unfortunately we must decline it, because our data cannot support the model. We did not record conductivity, and we have only one water temperature reading per reach, taken at the start of the day, which does not describe the conditions on the later passes.

The manuscript now names this as a limitation in the fourth paragraph of the Discussion, and recommends that a survey meant to predict capture probability record both variables on every pass.

##### Comment 2.6

Figure 1 needs units on both axes. It would also be more honest with the intervals shown. Please add them, with arrows where they run off the plot, and mark the two reaches that have no two-pass estimate.

**Reply.** Figure 1 has been redrawn. Both axes are in trout per reach, and the 95% profile likelihood intervals are shown for both methods. Arrows mark the intervals that run off the plot, and the caption gives the limits that are cut off. R08 and R12 appear as triangles in a separate strip below the plot, labeled “No two-pass estimate”, and their two-pass intervals are dashed. The figure is black and white, 175 mm wide, at 600 dpi.

##### Comment 2.7

Riley and Fausch (1992) is cited twice but is not in the reference list. I believe the reference is: Riley, S. C., and K. D. Fausch. 1992. Underestimation of trout population size by maximum-likelihood removal estimates in small streams. *North American Journal of Fisheries Management* 12: 768–776.

**Reply.** Thank you. The reference has been added to the list as you give it. We have checked that every work cited is listed and every work listed is cited.

## LFB-26-0138\_revised\_manuscript.docx

[Open the file](output/LFB-26-0138_revised_manuscript.docx) · Word document, 254 KB

Latoya Bishop, Timothy Castillo and Olga Martinez

Sourwood Field Institute, Asheville, North Carolina

Corresponding author: Latoya Bishop, l.bishop@sourwoodfield.org

Manuscript LFB-26-0138, submitted 11 May 2026, revised 31 August 2026

#### Abstract

Removal sampling by electrofishing is a standard way of estimating the number of trout in a short reach of stream, and each additional pass costs crew time. We compared two-pass and three-pass removal estimates of brook trout (*Salvelinus fontinalis*) from 18 reaches in six mountain streams of Buncombe and Madison Counties, North Carolina, each sampled once in summer 2025. The two-pass method gave no estimate in two reaches. In the other 16, its estimates were on average 1.5% lower than the three-pass estimates, but the differences ranged from −33.4% to +29.7% (mean absolute difference 13.6%), and their standard errors were typically 2.3 times as large. Two passes missed our precision target, a coefficient of variation of 25%, in five of the 18 reaches; three passes missed it in one. Exact calculation shows that the chance of no two-pass estimate falls below 5% only when a reach holds at least 72 fish at a capture probability of 0.4, or 19 fish at 0.6. We conclude that two passes are not sufficient for routine monitoring of brook trout in small streams. We recommend three passes, with two reserved for reaches known to have a high capture probability.

*Keywords:* brook trout; capture probability; electrofishing; profile likelihood; removal method; standard error

#### 1. Introduction

In the removal method a closed stretch of habitat is fished several times with the same effort, the animals taken on each pass are held out, and the rate at which the catch declines is used to estimate how many were there at the start. The idea goes back to Moran (1951), and Zippin (1956, 1958) gave the maximum likelihood estimates and their large-sample variances. Seber and Le Cren (1967) treated the case of two passes, for which the estimates take a very simple form. Seber (1982) gives a full account.

For trout in small streams the method is usually applied with a backpack electrofisher between two block nets, with two, three or sometimes four passes. Its main weakness is well documented. If the fish that remain are harder to catch than those already taken, the decline in catch is too steep and the population is underestimated (Riley and Fausch 1992; Peterson et al. 2004; Rosenberger and Dunham 2005). Much less has been written for the field supervisor who accepts the method and has to decide how many passes to pay for.

That question arises each year at our institute. Students in the summer field biometry course carry out the electrofishing as part of their training, and the same data serve a small monitoring program. A third pass takes up a large part of the afternoon. If it could be left out, a crew could visit a second reach on the same day. Here we use 18 reaches that were all fished three times, estimate abundance from the first two passes alone and from all three, and compare the results. We also calculate how often the two-pass method would give no estimate at all, and how many fish a reach must hold to make that unlikely.

#### 2. Methods

##### 2.1 Field sampling

We chose three reaches in each of six streams: Tanbark Branch, Stillhouse Creek, Hemlock Branch, Upper Dogwood Fork, Little Sourwood Creek and Bearwallow Prong. Reaches were 75 to 100 m long, with mean wetted widths of 2.2 to 4.4 m and elevations of 688 to 1102 m. Each was visited once between 9 June and 22 July 2025. Block nets with 6 mm mesh were set at both ends, and a crew with one backpack electrofisher and two or three netters made three upstream passes, with a wait of at least 30 minutes between passes. Fish were measured, held in a live car outside the nets and returned after the third pass. Trout under 90 mm total length were recorded as young of the year and the rest as adults. The two classes were combined for all analyses reported here except the comparison of age classes (Section 2.5).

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

SE(*N̂*) = √{ *N* (1 − *q^(k)*) *q^(k)* / \[ (1 − *q^(k)*)² − (*kp*)² *q^(k)* ⁻ ¹ \] } , (4)

and is evaluated at the estimates. For *k* = 2 it reduces to the variance of Seber and Le Cren (1967), *Nq*²(1 + *q*)/*p*³. We used equation (4) with *k* = 2 and *k* = 3. The corresponding standard error of *p̂* is (Seber 1982)

SE(*p̂*) = √{ (*pq*)² (1 − *q^(k)*) / ( *N* \[ *q* (1 − *q^(k)*)² − (*kp*)² *q^(k)* \] ) } . (5)

Confidence intervals for *N* are 95% profile likelihood intervals (Venzon and Moolgavkar 1988). For each whole number *N* ≥ *T* the likelihood (1) is greatest at *p* = *T* / (*kN* − *X*). The interval holds every such *N* for which twice the drop in log-likelihood from its maximum is no more than 3.84. The maximum is taken over the same whole numbers and usually lies a little below *N̂*, which rests on a large-sample approximation. As *N* grows the log-likelihood levels off at a finite value. Where twice the drop from the maximum to that value is no more than 3.84, the interval has no upper limit. In the two reaches where the two-pass method failed, the likelihood rises all the way to that value, which then serves as the maximum.

##### 2.4 Comparison and probability of failure

We compared the two methods by the relative difference between the two-pass and the three-pass estimate, by the coefficient of variation (SE divided by *N̂*), by the ratio of their standard errors, and by whether the two-pass interval contained the three-pass estimate. Because the three-pass estimate uses the first two catches as well, this shows what the third pass adds; it does not test either method against the true number.

The probability that the two-pass method fails can be calculated exactly. For given *N* and *p*, *c*₁ is binomial with index *N*, and *c*₂ given *c*₁ is binomial with index *N* − *c*₁, both with probability *p*. Hence

*P*(*c*₂ ≥ *c*₁) = Σ*_(a)* Σ_(*b* ≥ *a*) { *N*! / \[ *a*! *b*! (*N* − *a* − *b*)! \] } *p^(a)* ^(+ *b*) *q*^(2*N* − 2*a* − *b*) , (6)

where *a* and *b* are the possible values of *c*₁ and *c*₂, and the sum is over 0 ≤ *a* ≤ *b* with *a* + *b* ≤ *N*. We evaluated equation (6) for each combination of five population sizes (20, 30, 50, 75 and 100 fish) and five capture probabilities (0.3 to 0.7). For each capture probability we also found the smallest *N* at which the probability of failure is below 5%, and checked that it stays below for all larger *N* up to 1,000. Equation (4) gave the number of fish needed for a coefficient of variation of 25% or less. Calculations were done in Python.

##### 2.5 Goodness of fit, age classes and density

With three passes and two parameters, one degree of freedom is left to test the assumption of constant capture probability. For each reach we calculated χ² = Σ*_(i)* (*c_(i)* − *E_(i)*)² / *E_(i)*, where *E*₁ = *N̂p̂*, *E*₂ = *N̂p̂q̂* and *E*₃ = *N̂p̂q̂*² are the expected catches, and compared the sum over reaches with the chi-square distribution on 18 degrees of freedom. To learn what the test can detect, we enumerated all possible catches from a reach of 50 fish and found how often χ² exceeds 3.84 when the capture probability changes between passes.

To compare the age classes we added the catches of each class over the 18 reaches and applied equations (3) to (5) to the totals. This treats capture probability as the same in every reach. Density is the three-pass estimate divided by the wetted area, length times mean width.

#### 3. Results

##### 3.1 Catches and three-pass estimates

The crews removed 838 trout: 517 on the first pass, 224 on the second and 97 on the third (Table 1). Three-pass estimates ranged from 34.7 to 87.6 fish per reach, and the estimated capture probability ranged from 0.14 to 0.81 with a mean of 0.54 (Table 2). Densities ranged from 9.5 to 25.0 trout per 100 m², with a median of 18.1. The estimate for R12 is the least certain: its standard error (106.7) is larger than the estimate itself (87.6), and its interval has no upper limit.

##### 3.2 Two passes against three

The two-pass and three-pass estimates are compared in Table 2 and Figure 1. The two-pass method failed in two of the 18 reaches, R08 and R12, where the second catch was larger than the first. The field sheets suggest why: in R08 the crew worked two deep pools more slowly on the second pass, and in R12 the water was still colored on the first pass after a storm the evening before. Either would upset the assumption of equal capture probability, so the three-pass estimates for these reaches also need caution. In the other 16 reaches the mean relative difference was −1.5%, with a range from −33.4% (R09) to +29.7% (R01) and a mean absolute difference of 13.6%. In six of them (R04, R05, R07, R09, R15 and R17) the two-pass estimate was smaller than the number of trout that the three passes actually removed.

The standard error of the two-pass estimate was larger than that of the three-pass estimate in 13 of the 16 reaches, with a median ratio of 2.3. In the other three (R09, R15 and R17) it was smaller, because the first two catches fell steeply and two passes gave a higher *p̂* than three. The median coefficient of variation was 13.7% for two passes (16 reaches) and 6.8% for three (18 reaches). It exceeded our monitoring target of 25% with two passes in R01, R13 and R16. With the two failures, two passes therefore missed the target in five of the 18 reaches. Three passes missed it only in R12.

The profile likelihood intervals are strongly asymmetric. With two passes the upper limit was more than twice the estimate in six of the 16 reaches, reaching 751 fish in R16, and the two failures had no upper limit. With three passes it was more than twice the estimate in R08 and R09, and absent in R12. The two-pass interval contained the three-pass estimate in 13 of 16 reaches, in several of them only because it was so wide.

##### 3.3 Probability of failure

The two-pass method fails most often when there are few fish and they are hard to catch (Table 3). With 20 fish and a capture probability of 0.3 it fails in 34.0% of reaches. With 50 or more fish and a capture probability of at least 0.4 the failure rate is below 10%, and at a capture probability of 0.6 or more failures are rare except in the smallest populations. The smallest population for which the chance of failure is below 5% is 180 fish at a capture probability of 0.3, 72 at 0.4, 35 at 0.5, 19 at 0.6 and 11 at 0.7. Taking the three-pass estimates as true values, the chance of failure was above 5% in five of our 18 reaches (R08, R09, R12, R15 and R17).

When fish are hard to catch, good precision needs more of them than avoiding failure does. By equation (4), a coefficient of variation of 25% or less needs 494 fish at a capture probability of 0.3, 144 at 0.4 and 48 at 0.5 with two passes, and 104, 29 and 9 with three.

##### 3.4 Goodness of fit

The χ² statistic exceeded 3.84 in R08 (4.24) and R17 (3.91). The sum over reaches was 23.60 on 18 degrees of freedom (*P* = 0.17), so the catches as a whole give no evidence against a constant capture probability. They give little evidence for it either. The expected third catch was below five in seven reaches, where the chi-square approximation is rough, and the test has little power. In a reach of 50 fish whose capture probability falls from 0.60 on the first pass to 0.40 on the second and third, it rejects only 13.9% of the time. If the fall is gradual, from 0.60 to 0.50 to 0.40, it rejects 5.2% of the time, about as often as when nothing changes, although the three-pass estimate from the expected catches is then 7.9% too low.

##### 3.5 Age classes

Young of the year were harder to catch than adults: the estimated capture probability was 0.49 (SE 0.03) for young of the year and 0.65 (SE 0.03) for adults (Table 4). Estimating the classes separately and adding them raised the total from 912.1 to 924.7 fish, or by 1.4%. The same comparison made reach by reach raised the sum of the 18 estimates from 982.7 to 1035.0, or by 5.3%, but some of those estimates rest on fewer than ten fish. The pooled totals are lower than the sums over reaches, as is expected when capture probability differs among reaches, so we use them only to compare the classes.

#### 4. Discussion

Our results do not support leaving out the third pass. The two-pass estimates were close to the three-pass estimates on average, and we found no sign of a consistent bias in one direction. But the average covers only the 16 reaches that gave a two-pass estimate, and a supervisor acts on single reaches, where the two methods differed by −33.4% to +29.7%. Some loss of precision is to be expected when a third of the fishing effort is left out. In a typical reach that gave an estimate, the coefficient of variation with two passes was 13.7%, still inside the 25% that we have set as the target for our own monitoring. The trouble lies in the reaches that are not typical: five of 18 missed the target with two passes, two of them with no estimate at all, against one with three. Nor is a small two-pass standard error always reassuring. In R09 and R17 it was small, yet the third pass brought in more fish than the two-pass estimate had left in the stream.

The failures of the two-pass method are a practical nuisance, because a crew that has packed up and gone home cannot make a third pass. Table 3 can be used for planning. To keep the chance of failure below 5%, a two-pass survey needs at least 19 fish in the reach at a capture probability of 0.6, 35 at 0.5 and 72 at 0.4; at 0.3 it needs 180, more than we estimated in any reach. At 0.5 or below, the 25% target needs still more fish. We therefore advise planning two passes only where earlier three-pass surveys have shown a capture probability of about 0.6 or more and at least 20 fish are expected. In our seven reaches with a three-pass *p̂* of 0.60 or more, the two methods differed by at most 15.2%. Such reaches are hard to pick out beforehand: within Upper Dogwood Fork alone *p̂* ranged from 0.14 to 0.79. A crew that does plan two passes should compare the catches before lifting the nets. If the second is more than half the first, *p̂* is below 0.5 and a third pass is advisable. This check will not catch every problem: R09 and R17 would have passed it.

Both estimates rest on the same assumptions, and agreement between them does not show that either is right. If capture probability falls from pass to pass, both will be too low (Riley and Fausch 1992; Peterson et al. 2004). The goodness-of-fit test gives little protection against this. If capture probability fell from 0.60 to 0.50 to 0.33, the expected catches would shrink by two-thirds on each pass, exactly as under a constant probability of 0.67. No number of fish would reveal the change, and the estimate would be 10.0% too low. A difference between age classes is hidden in the same way: the combined totals fit a constant probability almost perfectly, although the two classes plainly differ. Rosenberger and Dunham (2005) compared removal estimates with mark–recapture estimates and give a fuller view of this problem than our data allow. Our reaches were also each visited once, in one summer.

A further limitation is that we cannot say why capture probability varied among reaches. It is known to depend on conductivity and water temperature, but we did not record conductivity, and we have only one temperature reading per reach, taken at the start of the day, which does not describe the later passes. A survey meant to predict capture probability should record both on every pass.

We conclude that two passes are not sufficient for routine monitoring of brook trout in small streams. We recommend three passes as the standard, and we do not recommend omitting the third in order to sample more reaches. Two passes are defensible only where capture probability is already known to be about 0.6 or more and at least 20 fish are expected. Three passes are not a guarantee, as R12 shows, but they gave an estimate in every reach and met our precision target in 17 of 18.

#### Acknowledgments

We thank Sophia Begay and Madison Shaw, who led the field crews, Dwight Brown, who maintained the equipment and netted at several reaches, and the students of the 2025 field biometry course. The work was paid for from the general fund of the Sourwood Field Institute.

#### Data availability

The catch data and the analysis script are available from the corresponding author.

#### References

Moran, P. A. P. 1951. A mathematical theory of animal trapping. *Biometrika* 38: 307–311.

Peterson, J. T., R. F. Thurow, and J. W. Guzevich. 2004. An evaluation of multipass electrofishing for estimating the abundance of stream-dwelling salmonids. *Transactions of the American Fisheries Society* 133: 462–475.

Riley, S. C., and K. D. Fausch. 1992. Underestimation of trout population size by maximum-likelihood removal estimates in small streams. *North American Journal of Fisheries Management* 12: 768–776.

Rosenberger, A. E., and J. B. Dunham. 2005. Validation of abundance estimates from mark–recapture and removal techniques for rainbow trout captured by electrofishing in small streams. *North American Journal of Fisheries Management* 25: 1395–1410.

Seber, G. A. F. 1982. *The Estimation of Animal Abundance and Related Parameters*. 2nd edition. Griffin, London.

Seber, G. A. F., and E. D. Le Cren. 1967. Estimating population parameters from catches large relative to the population. *Journal of Animal Ecology* 36: 631–643.

Venzon, D. J., and S. H. Moolgavkar. 1988. A method for computing profile-likelihood-based confidence intervals. *Applied Statistics* 37: 87–94.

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

*c*₁, *c*₂ and *c*₃, trout removed on passes 1, 2 and 3; *T*, total catch. Width is the mean wetted width.

Table 2. Two-pass and three-pass estimates of the number of brook trout in each reach, with capture probabilities, standard errors (SE) and 95% profile likelihood confidence intervals (CI), and with three-pass density and goodness of fit.

|                                                                   | Two passes |      |      |           | Three passes |      |       |           |                      |       |
|-------------------------------------------------------------------|------------|------|------|-----------|--------------|------|-------|-----------|----------------------|-------|
| Reach                                                             | *N̂*        | *p̂*  | SE   | 95% CI    | *N̂*          | *p̂*  | SE    | 95% CI    | Density (per 100 m²) | χ²    |
| R01                                                               | 65.3       | 0.43 | 20.6 | 46 to 448 | 50.4         | 0.59 | 3.0   | 47 to 58  | 17.4                 | 2.10  |
| R02                                                               | 80.0       | 0.50 | 15.5 | 63 to 158 | 69.4         | 0.60 | 3.4   | 65 to 78  | 22.4                 | 1.15  |
| R03                                                               | 48.1       | 0.79 | 2.3  | 46 to 54  | 47.3         | 0.81 | 0.6   | 47 to 48  | 15.1                 | 0.18  |
| R04                                                               | 41.3       | 0.82 | 1.6  | 40 to 45  | 46.4         | 0.69 | 1.6   | 45 to 50  | 19.3                 | 2.89  |
| R05                                                               | 32.3       | 0.68 | 3.7  | 29 to 46  | 35.1         | 0.61 | 2.3   | 33 to 41  | 15.9                 | 0.40  |
| R06                                                               | 57.3       | 0.58 | 8.8  | 48 to 94  | 59.5         | 0.55 | 4.3   | 54 to 71  | 21.2                 | 0.06  |
| R07                                                               | 58.8       | 0.71 | 4.1  | 54 to 71  | 62.6         | 0.65 | 2.3   | 60 to 68  | 17.4                 | 0.60  |
| R08                                                               | –          | –    | –    | 51 to ∞   | 61.3         | 0.34 | 14.8  | 46 to 165 | 19.2                 | 4.24  |
| R09                                                               | 27.8       | 0.68 | 3.4  | 25 to 40  | 41.7         | 0.41 | 8.2   | 33 to 86  | 14.0                 | 2.58  |
| R10                                                               | 65.3       | 0.64 | 6.5  | 58 to 87  | 68.1         | 0.61 | 3.2   | 64 to 76  | 22.7                 | 0.17  |
| R11                                                               | 39.1       | 0.77 | 2.4  | 37 to 46  | 38.4         | 0.79 | 0.7   | 38 to 39  | 23.2                 | 0.15  |
| R12                                                               | –          | –    | –    | 32 to ∞   | 87.6         | 0.14 | 106.7 | 35 to ∞   | 22.5                 | 2.05  |
| R13                                                               | 56.1       | 0.48 | 14.3 | 42 to 179 | 50.7         | 0.55 | 4.0   | 46 to 62  | 18.8                 | 0.27  |
| R14                                                               | 84.5       | 0.46 | 19.6 | 64 to 210 | 69.9         | 0.59 | 3.7   | 65 to 79  | 25.0                 | 1.64  |
| R15                                                               | 28.9       | 0.59 | 5.8  | 24 to 65  | 36.4         | 0.44 | 6.3   | 30 to 66  | 16.5                 | 0.68  |
| R16                                                               | 61.5       | 0.42 | 20.6 | 43 to 751 | 59.4         | 0.44 | 8.0   | 50 to 89  | 13.5                 | 0.01  |
| R17                                                               | 23.1       | 0.78 | 1.7  | 22 to 28  | 34.7         | 0.45 | 5.7   | 29 to 61  | 9.5                  | 3.91  |
| R18                                                               | 72.2       | 0.47 | 17.2 | 55 to 192 | 63.8         | 0.55 | 4.4   | 58 to 76  | 15.2                 | 0.52  |
| Sum of χ² over the 18 reaches (18 degrees of freedom, *P* = 0.17) |            |      |      |           |              |      |       |           |                      | 23.60 |

*N̂*, estimated number of trout in the reach; *p̂*, estimated capture probability; –, no two-pass estimate, because the second catch was larger than the first; ∞, the interval has no upper limit, because the likelihood levels off before twice the drop in log-likelihood reaches 3.84; density, three-pass *N̂* per 100 m² of wetted area; χ², goodness-of-fit statistic for constant capture probability over the three passes (one degree of freedom, 5% point 3.84).

Table 3. Exact percentage of reaches in which the two-pass method fails (second catch at least as large as the first), by population size *N* and capture probability *p*. The last row gives the smallest *N* for which the percentage is below 5%.

| *N*                            | *p* = 0.3 | *p* = 0.4 | *p* = 0.5 | *p* = 0.6 | *p* = 0.7 |
|--------------------------------|-----------|-----------|-----------|-----------|-----------|
| 20                             | 34.0      | 22.0      | 11.5      | 4.2       | 0.9       |
| 30                             | 28.5      | 15.9      | 6.4       | 1.5       | 0.2       |
| 50                             | 21.2      | 8.9       | 2.2       | 0.2       | 0.0       |
| 75                             | 15.4      | 4.6       | 0.6       | 0.0       | 0.0       |
| 100                            | 11.5      | 2.5       | 0.2       | 0.0       | 0.0       |
| Smallest *N*, failure below 5% | 180       | 72        | 35        | 19        | 11        |

Entries of 0.0 are below 0.05%.

Table 4. Three-pass estimates for the two age classes of brook trout, from catches added over the 18 reaches, with standard errors (SE).

| Class                  | *c*₁ | *c*₂ | *c*₃ | *T* | *N̂*   | SE of *N̂* | *p̂*  | SE of *p̂* |
|------------------------|------|------|------|-----|-------|-----------|------|-----------|
| Young of the year      | 252  | 130  | 66   | 448 | 517.8 | 18.0      | 0.49 | 0.03      |
| Adults                 | 265  | 94   | 31   | 390 | 406.9 | 6.0       | 0.65 | 0.03      |
| Sum of the two classes | 517  | 224  | 97   | 838 | 924.7 | 18.9      | –    | –         |
| Classes combined       | 517  | 224  | 97   | 838 | 912.1 | 15.0      | 0.57 | 0.02      |

*c*₁, *c*₂ and *c*₃, trout removed on passes 1 to 3; *T*, total catch; *N̂*, estimated number of trout; *p̂*, estimated capture probability. Young of the year are trout under 90 mm total length. The sum adds the separate estimates; its SE treats the classes as independent. The last line is estimated from the combined catches.

(picture: Two-pass against three-pass estimates for 18 reaches with 95% profile likelihood intervals; R08 and R12 have no two-pass estimate.)

Figure 1. Two-pass estimate of abundance plotted against the three-pass estimate from the same reach, in trout per reach, with 95% profile likelihood intervals for both (vertical, two passes; horizontal, three passes). Arrows mark intervals that run off the plot: the two-pass upper limit is 448 in R01 and 751 in R16, and there is none in R08 and R12; the three-pass upper limit is 165 in R08, and there is none in R12. Triangles in the lower strip mark R08 and R12, which have no two-pass estimate; their two-pass intervals are dashed. The line shows equality.

## removal\_analysis\_revised.py

[Open the file](output/removal_analysis_revised.py) · Python code, 12 KB

```
"""
removal_analysis.py
Two-pass and three-pass removal estimates, trout survey of summer 2025.
Produces Tables 1-4, Figure 1 and the figures quoted in the text of
Bishop, Castillo and Martinez (LFB-26-0138).

T. Castillo, Sourwood Field Institute
Version used for the revision of 31 August 2026

Changes since the version of 11 May 2026
  se_N        second term of the denominator is (k p)^2 q^(k-1), not k p^2 q^(k-1)
  profile_ci  95% profile likelihood intervals replace N +/- 1.96 SE
  p_fail      exact probability that c2 >= c1 replaces the simulation in Table 3
  new         SE of p, goodness of fit, age classes, density

Usage:  python removal_analysis.py trout_catches_2025.xlsx
Needs:  numpy, pandas, openpyxl, scipy, matplotlib
"""
import sys
from math import lgamma, log, log1p

import numpy as np
import pandas as pd
from scipy.stats import binom, chi2

CUT = 3.84                 # 95% point of chi-square on 1 df, as used in the paper
NS = (20, 30, 50, 75, 100)
PS = (0.3, 0.4, 0.5, 0.6, 0.7)
CV_TARGET = 0.25


def read_catches(path):
    d = pd.read_excel(path, sheet_name="catches")
    for j in (1, 2, 3):                       # age classes combined
        d[f"c{j}"] = d[f"p{j}_yoy"] + d[f"p{j}_adult"]
    return d


# ---------------------------------------------------------------- estimators
def two_pass(c1, c2):
    """Seber and Le Cren (1967), equation (2). (nan, nan) if c2 >= c1."""
    if c2 >= c1:
        return np.nan, np.nan
    return c1**2 / (c1 - c2), 1 - c2 / c1


def three_pass(c1, c2, c3):
    """Explicit solution of Zippin's equations for k = 3, equation (3)."""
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
    den = (1 - q**k) ** 2 - (k * p) ** 2 * q ** (k - 1)
    return np.sqrt(num / den)


def se_p(N, p, k):
    """Asymptotic standard error of p after k passes, equation (5)."""
    q = 1 - p
    num = (p * q) ** 2 * (1 - q**k)
    den = N * (q * (1 - q**k) ** 2 - (k * p) ** 2 * q**k)
    return np.sqrt(num / den)


def profile_ci(catches, cut=CUT, nmax=20000):
    """Profile likelihood interval for N over the whole numbers N >= T.

    Returns (lower, upper); upper is inf when the log-likelihood levels off
    within cut/2 of its maximum. Terms free of N and p are left out.
    """
    k = len(catches)
    T = sum(catches)
    X = sum((k - i) * c for i, c in enumerate(catches, start=1))

    def loglik(N):
        p = T / (k * N - X)
        e = k * N - X - T
        return (lgamma(N + 1) - lgamma(N - T + 1) + T * log(p)
                + (e * log1p(-p) if e > 0 else 0.0))

    L = np.array([loglik(N) for N in range(T, nmax + 1)])
    limit = T * log(T / k) - T                # value as N grows without bound
    top = max(L.max(), limit)
    inside = np.flatnonzero(2 * (top - L) <= cut)
    lower = T + int(inside[0])
    upper = np.inf if 2 * (top - limit) <= cut else T + int(inside[-1])
    if np.isfinite(upper) and upper >= nmax:
        raise ValueError("increase nmax")
    return lower, upper


def chisq(catches):
    """Goodness of fit of constant p over three passes. Returns (chi2, E)."""
    N, p = three_pass(*catches)
    E = np.array([N * p * (1 - p) ** j for j in range(3)])
    return float(((np.array(catches) - E) ** 2 / E).sum()), E


# ------------------------------------------------------ probability of failure
def p_fail(N, p):
    """P(c2 >= c1) for given N and p, equation (6); a finite sum."""
    a = np.arange(N + 1)
    return float((binom.pmf(a, N, p) * binom.sf(a - 1, N - a, p)).sum())


def smallest_N(p, level=0.05, nmax=1000):
    """Smallest N from which p_fail stays below level (checked to nmax)."""
    f = np.array([p_fail(N, p) for N in range(1, nmax + 1)])
    first = int(np.argmax(f < level)) + 1
    assert (f[first - 1:] < level).all()
    return first


def N_for_cv(p, k, cv=CV_TARGET):
    """Smallest N for which SE(N)/N from equation (4) is at most cv."""
    return int(np.ceil(se_N(1.0, p, k) ** 2 / cv**2 - 1e-9))


def power_gof(N, ps, cut=CUT):
    """Exact probability that the goodness-of-fit statistic exceeds cut in a
    reach of N fish with capture probabilities ps on the three passes."""
    out = 0.0
    for a in range(1, N + 1):
        for b in range(N - a + 1):
            w = binom.pmf(a, N, ps[0]) * binom.pmf(b, N - a, ps[1])
            if w < 1e-10:
                continue
            M = N - a - b
            for c in range(min(M, a - 1) + 1):
                if b + c > 0 and chisq((a, b, c))[0] > cut:
                    out += w * binom.pmf(c, M, ps[2])
    return out


# --------------------------------------------------------------------- tables
def table2(d):
    rows = []
    for r in d.itertuples():
        c = (r.c1, r.c2, r.c3)
        N2, p2 = two_pass(*c[:2])
        N3, p3 = three_pass(*c)
        lo2, hi2 = profile_ci(c[:2])
        lo3, hi3 = profile_ci(c)
        x, E = chisq(c)
        rows.append(dict(reach=r.reach, T=sum(c),
                         N2=N2, p2=p2, se2=se_N(N2, p2, 2), lo2=lo2, hi2=hi2,
                         N3=N3, p3=p3, se3=se_N(N3, p3, 3), lo3=lo3, hi3=hi3,
                         density=100 * N3 / (r.length_m * r.width_m),
                         chi2=x, E3=E[2]))
    return pd.DataFrame(rows)


def table3():
    t = pd.DataFrame({p: [100 * p_fail(N, p) for N in NS] for p in PS}, index=NS)
    return t, {p: smallest_N(p) for p in PS}


def table4(d):
    rows = []
    for name in ("yoy", "adult", "combined"):
        c = [int(d[f"c{j}" if name == "combined" else f"p{j}_{name}"].sum())
             for j in (1, 2, 3)]
        N, p = three_pass(*c)
        rows.append(dict(cls=name, c1=c[0], c2=c[1], c3=c[2], T=sum(c),
                         N=N, seN=se_N(N, p, 3), p=p, sep=se_p(N, p, 3)))
    return pd.DataFrame(rows).set_index("cls")


def classes_by_reach(d):
    """Sum over reaches of the three-pass estimates for each class."""
    return {a: sum(three_pass(*(getattr(r, f"p{j}_{a}") for j in (1, 2, 3)))[0]
                   for r in d.itertuples()) for a in ("yoy", "adult")}


# --------------------------------------------------------------------- figure
def figure1(t2, path="figure1.png"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 9,
                         "font.serif": ["Times New Roman", "Liberation Serif",
                                        "DejaVu Serif"]})
    mm = 1 / 25.4
    X0, X1, Y0, Y1 = 25, 110, 18, 220
    fig, (ax, lo) = plt.subplots(
        2, 1, sharex=True, figsize=(175 * mm, 145 * mm),
        gridspec_kw=dict(height_ratios=[10, 1.3], hspace=0.04))
    ax.plot([X0, X1], [X0, X1], color="0.6", lw=0.9, zorder=1)
    bar = dict(color="0.3", lw=0.8, zorder=2)
    arrow = dict(arrowstyle="-|>", color="0.3", lw=0.8, shrinkA=0, shrinkB=0,
                 mutation_scale=8)
    row = {"R08": 1, "R12": 0}                # rows of the lower strip
    for r in t2.itertuples():
        ok = np.isfinite(r.N2)
        a, y = (ax, r.N2) if ok else (lo, row[r.reach])
        if r.hi3 > X1:                        # three-pass interval
            a.plot([r.lo3, X1 - 2], [y, y], ls="-", **bar)
            a.annotate("", (X1, y), (X1 - 3, y), arrowprops=arrow)
        else:
            a.plot([r.lo3, r.hi3], [y, y], ls="-", **bar)
        ls = "-" if ok else (0, (4, 2))
        if r.hi2 > Y1:                        # two-pass interval
            ax.plot([r.N3, r.N3], [r.lo2, Y1 - 5], ls=ls, **bar)
            ax.annotate("", (r.N3, Y1), (r.N3, Y1 - 6), arrowprops=arrow)
            right = r.reach == "R16"          # keep R16 and R08 apart
            ax.annotate(r.reach, (r.N3, Y1), (1 if right else 0, 2),
                        textcoords="offset points", fontsize=8,
                        ha="right" if right else
                        "left" if r.reach == "R08" else "center")
        else:
            ax.plot([r.N3, r.N3], [r.lo2, r.hi2], ls=ls, **bar)
        if ok:
            ax.plot(r.N3, r.N2, "o", ms=4.8, mfc="white", mec="black", mew=0.9,
                    zorder=3)
        else:
            lo.plot(r.N3, y, "^", ms=6, mfc="black", mec="black", zorder=3)
    t = t2.set_index("reach")
    for name, dx, dy, ha in (("R09", 4, 8, "left"), ("R17", -5, -8, "right")):
        ax.annotate(name, (t.N3[name], t.N2[name]), (dx, dy),
                    textcoords="offset points", fontsize=8, ha=ha, zorder=4)
    ax.set_xlim(X0, X1)
    ax.set_ylim(Y0, Y1)
    ax.set_yticks(range(25, 201, 25))
    ax.set_ylabel("Two-pass estimate (trout per reach)")
    ax.tick_params(axis="x", length=0)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    lo.set_ylim(-0.7, 1.7)
    lo.set_yticks([1, 0], ["R08", "R12"])
    lo.tick_params(axis="y", length=0)
    lo.text(X0 + 1, 0.5, "No two-pass\nestimate", fontsize=8, va="center")
    lo.axhline(1.7, color="0.6", lw=0.8)
    lo.spines[["top", "right"]].set_visible(False)
    lo.set_xlabel("Three-pass estimate (trout per reach)")
    fig.subplots_adjust(left=0.085, right=0.985, top=0.965, bottom=0.085)
    fig.savefig(path, dpi=600)
    plt.close(fig)


# ------------------------------------------------------- figures in the text
def summary(d, t2):
    ok = t2.dropna(subset=["N2"])
    rel = 100 * (ok.N2 / ok.N3 - 1)
    cv2, cv3 = 100 * ok.se2 / ok.N2, 100 * t2.se3 / t2.N3

    def names(mask, t):
        return " ".join(t.reach[mask])

    s = {}
    s["reaches with a two-pass estimate"] = len(ok)
    s["relative difference: mean"] = rel.mean()
    s["  min, max"] = (rel.min(), rel.max())
    s["  mean absolute"] = rel.abs().mean()
    s["  max absolute where p3 >= 0.60 (2 d.p.)"] = rel.abs()[ok.p3.round(2) >= 0.6].max()
    s["  reaches with p3 >= 0.60 (2 d.p.)"] = names(t2.p3.round(2) >= 0.6, t2)
    s["two-pass estimate below three-pass catch"] = names(ok.N2 < ok["T"], ok)
    s["SE ratio: median"] = (ok.se2 / ok.se3).median()
    s["  two-pass SE the smaller"] = names(ok.se2 < ok.se3, ok)
    s["CV two passes: median"] = cv2.median()
    s["  two passes above target"] = names(cv2 > 25, ok)
    s["CV three passes: median of 18"] = cv3.median()
    s["  median of the same 16"] = cv3[ok.index].median()
    s["  three passes above target"] = names(cv3 > 25, t2)
    s["two-pass interval contains three-pass estimate"] = int(((ok.lo2 <= ok.N3) & (ok.N3 <= ok.hi2)).sum())
    s["two-pass upper limit > twice the estimate"] = names(ok.hi2 > 2 * ok.N2, ok)
    s["three-pass upper limit > twice the estimate"] = names(t2.hi3 > 2 * t2.N3, t2)
    s["density: min, median, max"] = (t2.density.min(), t2.density.median(), t2.density.max())
    s["chi-square: sum, P on 18 df"] = (t2.chi2.sum(), chi2.sf(t2.chi2.sum(), len(t2)))
    s["  above 3.84"] = names(t2.chi2 > 3.84, t2)
    s["  expected third catch below 5"] = names(t2.E3 < 5, t2)
    f = [p_fail(round(r.N3), r.p3) for r in t2.itertuples()]
    s["failure > 5% at the three-pass estimates"] = names(np.array(f) > 0.05, t2)
    s["N for CV <= 25%, two passes"] = [N_for_cv(p, 2) for p in PS]
    s["N for CV <= 25%, three passes"] = [N_for_cv(p, 3) for p in PS]
    s["sum of three-pass estimates"] = t2.N3.sum()
    s["  classes separately, by reach"] = classes_by_reach(d)
    return s


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "trout_catches_2025.xlsx"
    pd.set_option("display.width", 200, "display.max_columns", 30)
    d = read_catches(path)
    print("\nTable 1")
    print(d[["reach", "stream", "date", "length_m", "width_m", "c1", "c2", "c3"]].to_string(index=False))
    t2 = table2(d)
    print("\nTable 2")
    print(t2.round(2).to_string(index=False))
    t3, nmin = table3()
    print("\nTable 3: percentage of reaches with c2 >= c1, exact")
    print(t3.round(1).to_string())
    print("smallest N with failure below 5%:", nmin)
    print("\nTable 4")
    print(table4(d).round(3).to_string())
    print("\nFigures quoted in the text")
    for key, v in summary(d, t2).items():
        print(f"  {key}: {v}")
    print("\nPower of the goodness-of-fit test at 5%, 50 fish")
    for ps in ((0.6, 0.6, 0.6), (0.6, 0.4, 0.4), (0.6, 0.5, 0.4)):
        Ex = [50 * ps[0], 50 * (1 - ps[0]) * ps[1], 50 * (1 - ps[0]) * (1 - ps[1]) * ps[2]]
        print(f"  {ps}: {100 * power_gof(50, ps):.1f}%;"
              f" N fitted to expected catches {100 * (three_pass(*Ex)[0] / 50 - 1):+.1f}%")
    figure1(t2)
```
