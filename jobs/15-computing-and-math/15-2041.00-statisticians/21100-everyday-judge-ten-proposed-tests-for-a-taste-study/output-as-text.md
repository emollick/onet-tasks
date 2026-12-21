# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TRO-26-03\_Analysis\_Schedule\_RevC.xlsx

[Open the file](output/TRO-26-03_Analysis_Schedule_RevC.xlsx) · Excel workbook, 12 KB

**Sheet: Analysis schedule**

| Two Rock Oat Company: Analysis Schedule, barista oat milk study |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Protocol TRO-26-03, Section 7    \|    Rev C, June 12, 2026    \|    Columns A to J drafted by Sergio Flores, Product Development, unchanged from Rev B |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns A to J: Two Rock. Columns K to N: Islais Creek Sensory Research. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question | Part | Study question | Answer is used for | Data | Sample (contracted) | Method proposed | Decision rule proposed | Smallest difference that matters | S. Flores notes | Determination | Reason | Method to be used | Decision rule to be used |
| Q1 | A | Do oat milk drinkers prefer the new formula (N) to the leading brand (L)? | Claim 1 | Paired preference, N vs L: N / L / No preference. One answer per person. | 240 people | Two-proportion z-test: % preferring N against % preferring L, n = 240 in each group. Two-sided, 5%. | p &lt; .05 and N higher: claim supported. | 60:40 split among people who state a preference | Same test we used on the 2024 chocolate oat work. | Not appropriate | The test assumes two separate groups of 240. Here one group answers once, so a vote for N is a vote L did not get. With no real preference it would still name a winner 10% to 18% of the time, not 5% (pilot: p = .017, against .099 from the correct test). | Exact binomial test (sign test) on the people who state a preference: N's share against 50%. Two-sided, 5%.<br>"No preference" answers are left out of the test. They are never divided or assigned, and their share is reported on all 240. | Claim supported if p &lt; .05 and N is ahead.<br>The cutoff depends on how many people state a preference. N needs at least 136 of 240, 126 of 220, 115 of 200, 104 of 180 or 93 of 160.<br>The rule for every other number is in Section 7, Q1. |
| Q2 | A | Is the new formula (N) liked at least as much as the current formula (C)? | Decision 1 | Overall liking, 9-point. Each person rates both. | 240 people | Paired t-test, N vs C. Two-sided, 5%. | p &gt; .05: the two are equally liked. | N must not be 0.5 point or more below C in mean liking | We want to see a non-significant result here. | Not appropriate | p &gt; .05 means only that no difference was found. It does not show that N is liked as much as C. The pilot would pass (p = .49) while leaving room for N to be 0.67 point below C. | Non-inferiority test on the same paired data: paired t on N minus C against a limit of −0.5 point. One-sided, 5%.<br>This is the same as checking the one-sided 95% lower confidence limit for mean N minus C. | This part of Decision 1 is met if the lower limit is above −0.5:<br>mean difference − 1.651 × SD / √240 &gt; −0.5<br>(SD of the 240 individual differences).<br>With the pilot SD of 1.69, the observed mean difference must be above about −0.32.<br>p &gt; .05 plays no part. |
| Q3 | A | Is the new formula (N) liked more than the leading brand (L)? | Claim 2 | Overall liking, 9-point. Each person rates both. | 240 people | Paired t-test, N vs L. Two-sided, 5%. | p &lt; .05 and N higher: claim supported. | 0.5 point in mean liking | The technical desk at one of our retailers says a 9-point scale has to go through Wilcoxon signed-rank. Please settle it. | Appropriate | The same people rate both products and the claim is about mean liking, which is what this test tests. Wilcoxon is not required: it does not test the mean, and with 240 people the t-test is reliable on 9-point scores (false-positive rate 5.0% in a simulation from the pilot scores). | As proposed: paired t-test, N vs L. Two-sided, 5%.<br>Wilcoxon is not run. | As proposed: claim supported if p &lt; .05 and N is higher.<br>Cutoff: t above 1.970 (239 degrees of freedom).<br>With the pilot SD of 2.04, N must lead by about 0.26 point. |
| Q4 | A | Do more people find the new formula (N) too thin than find the current formula (C) too thin? | Internal (R&amp;D) | Thickness, 5-point just-about-right. Too thin = 1 or 2. Each person rates both. | 240 people | McNemar's test on too thin / not too thin, N vs C. Two-sided, 5%. | p &lt; .05 and N higher: thickness goes back to R&amp;D. | 10 percentage points | Gellan is what gives C its body, so this is the one R&amp;D worries about. | Appropriate | Each person gives a yes/no answer (too thin or not) on both products. McNemar's test is made for that. It uses the people whose answer changes between N and C. | As proposed: McNemar's test, too thin / not too thin, N vs C. Two-sided, 5%. Run in its exact form. | As proposed: thickness goes back to R&amp;D if p &lt; .05 and N is higher.<br>The cutoff depends on how many people call only one of the two too thin. N must account for at least 21 of 30, 27 of 40, 39 of 60 or 50 of 80.<br>Other numbers: same rule as Q1. |
| Q5 | A | Which of the 12 descriptors separate the three products, and which products differ on them? | Internal (marketing copy) | Check-all-that-apply, 12 descriptors. Each person ticks for N, C and L. | 240 people | Pearson chi-square on the 3 x 12 table of tick counts, then read off the largest cells. 5%. | p &lt; .05: products differ in profile. | 15 percentage points between two products on a descriptor | Excel does this one. | Not appropriate | The test needs every tick to be independent, but one person can give up to 36. One overall result also cannot say which descriptors differ or between which products, and reading off the largest cells is not a test. | Cochran's Q test on each descriptor, with the 12 p-values adjusted by Benjamini-Hochberg.<br>For descriptors that pass: exact McNemar tests on N-C, N-L and C-L, with the three p-values adjusted by Holm. | A descriptor separates the products if its adjusted p &lt; .05.<br>Two products differ on it if the adjusted p for that pair is also &lt; .05.<br>A difference is large enough to matter if it is also at least 15 points (36 of 240 people). |
| Q6 | A | When the new formula (N) misses on thickness, in either direction, how much liking does it lose? | Internal (R&amp;D) | Thickness (just-about-right) and overall liking for N. | 240 people | Pearson correlation between thickness score and overall liking for N. 5%. | Significant r: thickness matters. Size of r: how much. | 1 point of mean liking | One number, easy to show. | Not appropriate | Correlation measures a straight-line trend, but liking falls when the milk is too thin and also when it is too thick, so the two losses cancel. On the pilot r = −.04, yet people who missed in either direction liked N about 1.7 points less. | Penalty analysis: mean liking of N among people who say "just about right", minus mean liking among those who say too thin (1-2), and separately too thick (4-5).<br>Welch's t-test for each direction, 2.5% each (5% over the two). | N loses liking in a direction if p &lt; .025 and the drop is above zero. The size of the loss is the drop, with its 97.5% confidence interval.<br>The loss matters if the drop is also 1.0 point or more.<br>No decision where a group has fewer than 48 people (20% of 240). |
| Q7 | B | Can people who drink the current formula (C) tell the new formula (N) from it? | Decision 1 | Triangle test, N vs C. One triangle per person. | 60 people | Exact binomial on number correct, chance = 1/3. One-sided, 5%. | Not significant: no detectable difference. | We accept that up to 30% of drinkers may truly notice. We need 95% confidence it is below that. |   | Not appropriate | This test can show that people notice. It cannot show that they do not. It would pass 26 correct of 60, which leaves room for 32% to notice, over the 30% limit.<br>Sample size: 60 is enough for the right test, with little to spare. It passes 93% of the time if nobody notices and 45% of the time if … | Triangle similarity test: exact binomial on the number correct against 53.3%, the share correct if 30% truly notice and the rest guess. One-sided, 5%. | This part of Decision 1 is met if 25 or fewer of the 60 are correct. With 26 or more it is not met.<br>(At 25 the 95% upper limit on the share who notice is 29.7%; at 26 it is 32.1%.) |
| Q8 | C | On which of 12 sensory attributes does N differ from C and from L, and by how much? | Internal (R&amp;D) | Trained panel, 15-point line scales. Each panelist scores every product in each of 3 sessions. | 10 panelists x 3 replicates | One-way ANOVA by product, n = 30 scores per product, then Tukey HSD. 5%, each attribute separately. | p &lt; .05: attribute differs. Letters from Tukey. | 1.0 scale point | Three replicates gives us 30 scores a product. | Not appropriate | Thirty scores from 10 people are not 30 independent scores, and testing 12 attributes at 5% each invites false flags. On the pilot the test flags sweet aftertaste (p = .020); the correct test does not (p = .055).<br>Sample size: 10 panelists cannot reliably find a 1.0-point difference on sweetness, … | For each attribute: average each panelist's sessions, then ANOVA with panelist and product, so product is tested against panelist-by-product variation (2 and 18 degrees of freedom).<br>The 12 p-values are adjusted by Benjamini-Hochberg.<br>Tukey HSD stays, using the same error term. | An attribute differs if its adjusted p &lt; .05. Two products differ on it if their means are then more than the Tukey margin apart:<br>3.609 × √(error mean square / 10).<br>A difference matters if it is also 1.0 point or more.<br>Where no difference is shown, it is reported as "less than 1 point" … |
| Q9 | D | Do working baristas rank the three products differently for ease of pouring? | Internal (sales training) | Ranks 1 to 3, no ties. Each barista ranks all three. | 30 baristas | Friedman test, 5%. If significant, pairwise comparison of rank sums (Tukey-type, 5% across the three pairs). | p &lt; .05, then pairs whose rank sums differ by more than the critical value. | Four baristas in five placing one product ahead of another |   | Appropriate | Each barista ranks all three products, which is what the Friedman test is for, and the follow-up controls error over the three pairs.<br>One limit: if 24 of 30 place one milk ahead of another and the third is always first or always last, the rank sums differ by 18 and just miss. Head-to-head counts … | As proposed: Friedman test, 5%, then Tukey-type comparison of rank sums, 5% across the three pairs. | As proposed. The products differ if the Friedman statistic is above 5.99 (p &lt; .05).<br>Then two products differ if their rank sums are 19 or more apart (critical value 18.15 for 30 baristas). |
| Q10 | E | Does the new formula's foam last longer than the leading brand's? | Claim 3 | Foam half-life in minutes. One reading per carton, every carton from a different production lot. | 12 cartons of N, 12 of L | Welch's two-sample t-test. Two-sided, 5%. | p &lt; .05 and N longer: claim supported. | 1.5 minutes | Cartons are not matched in any way. | Appropriate | The cartons are separate, unmatched and each from its own lot, and Welch's test does not need the two products to vary equally. Twelve of each is enough: about a 90% chance of finding a true 1.5-minute gap at the pilot spread. | As proposed: Welch's two-sample t-test. Two-sided, 5%. | As proposed: claim supported if p &lt; .05 and N lasts longer.<br>The cutoff depends on the spread of each product, so it is set by the data: t above 2.07 to 2.20. At the pilot spread, N must lead by about 0.9 minute. |
| Appropriate: run as proposed.   Appropriate with change: the proposed test answers the question once a stated setting is changed.   Not appropriate: run as proposed, it can give the wrong answer to the question or no answer at all. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pilot figures only check the choice of method. They are not results. Section 7 of the protocol gives each method in full and governs if the two differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Claims and decisions**

| Ref | Wording or decision | Where it is used | Rests on | Status |
|---|---|---|---|---|
| Claim 1 | "Preferred over the leading barista oat milk" | Carton front, retailer sell sheet | Q1 | Final wording, D. Hunt 5/28/26 |
| Claim 2 | "Liked more than the leading barista oat milk" | Retailer sell sheet, website | Q3 | Final wording, D. Hunt 5/28/26 |
| Claim 3 | "Foam that lasts longer than the leading barista oat milk" | Café sell sheet | Q10 | Final wording, D. Hunt 5/28/26 |
| Decision 1 | Ship the new formula with no "new recipe" flag on the carton | Internal. Two Rock operations and sales | Q2 and Q7. Both must be met. | Agreed with operations 6/2/26 |

## TRO-26-03\_Section\_7\_Replacement.docx

[Open the file](output/TRO-26-03_Section_7_Replacement.docx) · Word document, 46 KB

#### 7. Statistical analysis

##### 7.1 General

This section gives the full method for each of the ten study questions. The Analysis Schedule (TRO-26-03 Rev C) gives the same methods in short form. If the two differ, this section governs.

- **Significance level.** Every test uses 5%. Tests are two-sided except in Q2 and Q7. Those two ask only whether a result is inside a fixed limit, so they are one-sided at 5%, which gives 95% confidence.

- **Smallest differences that matter.** Two Rock set these in the Analysis Schedule. In Q2 and Q7 they are the pass limits. In Q5, Q6 and Q8 they mark which findings are large enough to matter. In the other questions they are not part of the decision rule.

- **Results that miss the cutoff.** These are reported as “not shown”, never as “no difference”. Only Q2, Q7 and Q8 can show that a difference is small, and only by the limits stated there.

- **Rounding.** p-values and confidence limits are compared with the cutoffs before rounding.

- **No later changes.** Methods and cutoffs are fixed when the protocol locks. Any other analysis is labeled exploratory and supports no claim or decision.

**Table 7-1. Tests and decision rules**

| **Question** | **Used for** | **Test**                                                    | **Decision rule**                                                                      |
|--------------|--------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------|
| Q1           | Claim 1      | Exact binomial on people who state a preference             | Supported if p \< .05 and N is ahead. Cutoffs in Table 7-2                             |
| Q2           | Decision 1   | Paired t, non-inferiority, limit 0.5 point, one-sided       | Met if the 95% lower limit for mean N − C is above −0.5                                |
| Q3           | Claim 2      | Paired t                                                    | Supported if p \< .05 and N is higher: t above 1.970                                   |
| Q4           | Internal     | McNemar, exact                                              | To R&D if p \< .05 and N is higher                                                     |
| Q5           | Internal     | Cochran’s Q for each descriptor, then exact McNemar by pair | Differ if both adjusted p-values \< .05. Matters at 15 points                          |
| Q6           | Internal     | Penalty analysis, Welch’s t for each direction              | Loses liking if p \< .025 and the drop is above zero. Matters at 1.0 point             |
| Q7           | Decision 1   | Triangle similarity, exact binomial, one-sided              | Met if 25 or fewer of 60 are correct                                                   |
| Q8           | Internal     | ANOVA with panelist and product, then Tukey HSD             | Differ if adjusted p \< .05 and the gap exceeds the Tukey margin. Matters at 1.0 point |
| Q9           | Internal     | Friedman, then comparison of rank sums                      | Differ if the statistic is above 5.99 and the rank sums are 19 or more apart           |
| Q10          | Claim 3      | Welch’s two-sample t                                        | Supported if p \< .05 and N lasts longer                                               |

Decision 1 is met only if Q2 and Q7 are both met.

##### 7.2 Analyses

###### **Q1 (Claim 1). Do oat milk drinkers prefer N to L?**

**Test.** One group of people gives one answer each. Count those who prefer N and those who prefer L. Test N’s share of that total against 50% with the exact binomial test (the sign test), two-sided. “No preference” answers are left out of the test. They are not divided or assigned to either product.

**Decision.** Claim 1 is supported if p \< .05 and more people prefer N than L. This is the same as N reaching the cutoff in Table 7-2. The cutoff depends on how many people state a preference, so it cannot be one number in advance.

**Table 7-2. Smallest number preferring N that supports Claim 1**

| **People stating a preference** | **240** | **230** | **220** | **210** | **200** | **190** | **180** | **170** | **160** | **150** | **140** |
|---------------------------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| Smallest number for N           | 136     | 131     | 126     | 120     | 115     | 109     | 104     | 99      | 93      | 88      | 83      |
| As a share                      | 56.7%   | 57.0%   | 57.3%   | 57.1%   | 57.5%   | 57.4%   | 57.8%   | 58.2%   | 58.1%   | 58.7%   | 59.3%   |

For any other number, the cutoff is the smallest count that would be reached or passed less than 2.5% of the time if preference were evenly split. The R code in 7.5 returns it.

**Report.** Number and share for N, L and no preference, all on the full base of 240. N’s share of those who stated a preference, with that base, its exact 95% confidence interval and p.

###### **Q2 (Decision 1). Is N liked at least as much as C?**

**Test.** For each person take liking of N minus liking of C. Test whether the mean difference is above −0.5 point with a paired t-test, one-sided. This is a non-inferiority test: it asks for proof that N is not worse than C by 0.5 point or more.

**Decision.** Met if the one-sided 95% lower confidence limit is above −0.5:

> mean difference − 1.651 × SD / √240 \> −0.5

SD is the standard deviation of the 240 differences, and 1.651 is the t value for 239 degrees of freedom. An ordinary test result of p \> .05 does not meet this rule and is not used.

**Report.** Both means, the mean difference, SD, the lower limit and p.

###### **Q3 (Claim 2). Is N liked more than L?**

**Test.** Paired t-test on liking of N minus liking of L for each person, two-sided. The claim is about mean liking, and this test compares means. With 240 people it is reliable for scores on a 9-point scale. The Wilcoxon signed-rank test does not compare means and is not run.

**Decision.** Claim 2 is supported if p \< .05 and N has the higher mean. The cutoff is t above 1.970, with 239 degrees of freedom.

**Report.** Both means, the mean difference with its 95% confidence interval, t and p.

###### **Q4 (internal). Do more people find N too thin than find C too thin?**

**Test.** A score of 1 or 2 counts as too thin. Count the people who call only N too thin and those who call only C too thin. Compare the two counts with McNemar’s test in its exact form, two-sided. People who give the same answer for both products do not affect the test.

**Decision.** Thickness goes back to R&D if p \< .05 and N has the higher count. The cutoff follows the Q1 rule, applied to the number of people who call only one of the two too thin: for example 21 of 30, 27 of 40, 39 of 60 or 50 of 80.

**Report.** Share calling each product too thin (base 240), the difference in percentage points with its 95% confidence interval, both counts and p.

###### **Q5 (internal). Which descriptors separate the three products, and which products differ?**

**Test.** Two steps.

- For each of the 12 descriptors, run Cochran’s Q test on the ticks for N, C and L from the same people. Adjust the 12 p-values by the Benjamini-Hochberg method. If fewer than 8 people ticked the word for some products but not others, there is too little to test: enter p = 1 for that word.

- For each descriptor with adjusted p \< .05, compare N-C, N-L and C-L with exact McNemar tests. Adjust the three p-values by the Holm method.

**Decision.** A descriptor separates the products if its adjusted p \< .05. Two products differ on it if the adjusted p for that pair is also \< .05. The difference is marked as large enough to matter if it is at least 15 percentage points (36 of 240 people).

**Report.** Share ticking each descriptor for each product (base 240), each difference with its 95% confidence interval (not adjusted) and both adjusted p-values. These results are internal and support no public comparison with L.

###### **Q6 (internal). How much liking does N lose when it misses on thickness?**

**Test.** Use the thickness and liking scores for N only. Form three groups: too thin (1 or 2), just about right (3) and too thick (4 or 5). The drop for each direction is the mean liking of the just-about-right group minus the mean liking of the group that missed. Test each drop with Welch’s t-test at 2.5%, which keeps the two tests together at 5%.

**Decision.** N loses liking in a direction if p \< .025 and the drop is above zero. The drop is the amount lost. It is large enough to matter if it is also 1.0 point or more. If either group in a comparison has fewer than 48 people (20% of 240), the drop and its interval are reported without a decision.

**Report.** Size and mean of each group, each drop with its 97.5% confidence interval and p, and the drop multiplied by the share of people who missed in that direction. The groups are different people, so a drop shows that thickness and liking go together. It does not prove that thickness caused the loss.

###### **Q7 (Decision 1). Can people who drink C tell N from it?**

**Test.** Triangle similarity test. Decision 1 needs evidence that no more than a limited share of drinkers notice, so the number correct is tested against the 30% limit, not against chance. If 30% truly notice and the other 70% guess with a 1 in 3 chance, 53.3% will be correct (8/15). Test whether the true share correct is below 53.3% with the exact binomial test, one-sided.

**Decision.** Met if 25 or fewer of the 60 people are correct. Not met if 26 or more are correct. At 25 correct, the 95% upper limit on the share who truly notice is 29.7%. At 26 it is 32.1%. Guessing alone gives 20 correct on average.

**What 60 people can show.** The rule is met 93% of the time if nobody truly notices, 66% if 10% notice, 45% if 15% notice and less than 5% if 30% notice. A miss does not prove that more than 30% notice.

**Report.** Number correct out of 60, the estimated share who truly notice, its one-sided 95% upper limit and p. The share who notice is 1.5 × (share correct − 1/3), shown as zero if negative.

###### **Q8 (internal). On which attributes does N differ from C and from L, and by how much?**

**Test.** Three steps. Scores from the same panelist are not independent, so the panelist, not the score, is the unit of analysis.

- For each attribute, average each panelist’s scores for each product over the sessions. This gives 30 averages: 10 panelists by 3 products.

- Run an analysis of variance on the averages with panelist and product as factors. Product is tested against the remaining variation, which is how far panelists disagree about the products (2 and 18 degrees of freedom). Adjust the 12 p-values for product by the Benjamini-Hochberg method.

- For each attribute with adjusted p \< .05, compare products with Tukey’s HSD at 5%, using the same error term.

**Decision.** Two products differ on an attribute if its adjusted p \< .05 and their means are further apart than the Tukey margin:

> 3.609 × √(error mean square / 10)

The error mean square comes from the analysis of the averages. A difference is large enough to matter if it is also 1.0 point or more. Where no difference is shown, report “less than 1 point” if the whole 95% Tukey interval lies between −1.0 and +1.0. Otherwise report “not resolved”.

**What 10 panelists can show.** Going by the variation in the April pilot, the panel cannot reliably detect a 1.0-point difference in sweetness, sweet aftertaste or coffee flavor. The chance of detecting one is about 55% at best. “Not resolved” is a likely result on these three.

**Report.** Product means, the N-C, N-L and C-L differences with 95% Tukey intervals, the adjusted p for each attribute and the number of panelists.

###### **Q9 (internal). Do baristas rank the three products differently for ease of pouring?**

**Test.** Friedman test on the 30 sets of ranks. If it is significant, compare the three pairs of rank sums with a Tukey-type critical difference that holds the risk of error at 5% across the pairs.

**Decision.** The products differ if the Friedman statistic is above 5.99 (2 degrees of freedom, p \< .05). Two products then differ if their rank sums are 19 or more apart. The critical value is 3.314 × √30 = 18.15, and rank sums are whole numbers. The lower rank sum is the easier pour.

**Report.** Rank sums, mean ranks, the Friedman statistic and p. Also report, for each pair, how many of the 30 baristas placed one product ahead of the other. No confidence interval applies. If one product is always ranked first or always last, a 24 to 6 split between the other two gives a rank-sum difference of 18 and just misses the cutoff. The head-to-head counts will show this.

###### **Q10 (Claim 3). Does N’s foam last longer than L’s?**

**Test.** Welch’s two-sample t-test on foam half-life in minutes, 12 cartons of N against 12 of L, two-sided. The cartons are separate and unmatched, and the test does not assume the two products vary equally.

**Decision.** Claim 3 is supported if p \< .05 and N has the longer mean half-life. The cutoff for t depends on the spread of the readings. It will lie between 2.07 and 2.20.

**Report.** Both means and standard deviations, the difference in minutes with its 95% confidence interval, t, degrees of freedom and p.

##### 7.3 Who is counted

- **Part A.** The 240 people who finish every tasting and the preference question. Report how many people stopped early and after which product.

- **Part B.** All 60 completed triangles, one per person. A set spoiled before the person answers is replaced.

- **Part C.** Every session in which the panelist scored all three products. A missed session is made up if possible. If not, the panelist’s average uses the sessions completed, and the report says so.

- **Part D.** All 30 ranking sheets. A sheet with a tie or a gap is returned to the barista before they leave.

- **Part E.** One reading from each of the 24 cartons. A carton that is damaged or wrongly steamed is replaced by one from another lot before its foam is timed.

- **All parts.** No result is removed because of its value. If a final count differs from the contracted number, the report says so and the cutoffs are recalculated with the R code in 7.5.

##### 7.4 Multiple testing

- **Claims 1, 2 and 3.** No adjustment. Each claim rests on one question and one test, and no result supports another claim.

- **Decision 1.** No adjustment. Q2 and Q7 must both be met, so testing two questions does not make a wrong “ship” decision easier to reach.

- **Q5 and Q8.** Each screens 12 items. The Benjamini-Hochberg adjustment holds the expected share of false findings among the flagged items to 5%. Comparisons between products are then adjusted by Holm (Q5) or Tukey (Q8).

- **Q6 and Q9.** Error is held at 5% across the two directions (Q6) and the three pairs (Q9).

- **Between internal questions.** No adjustment. Internal results support no claim.

##### 7.5 Instructions for the data group

Enter products as N (code 417), C (862) and L (295). The Part A preference ballot records left or right: convert each answer to N or L using the serving record before analysis. The pilot did not include Parts B and D, so their layouts are set here.

**Table 7-3. Data sheets**

| **Sheet**      | **One row per**               | **Columns**                                          |
|----------------|-------------------------------|------------------------------------------------------|
| CLT            | Person and product            | As in the pilot                                      |
| Preference     | Person                        | As in the pilot. Preference is N, L or No preference |
| Panel          | Panelist, session and product | As in the pilot. Rep is 1 to 3                       |
| Foam           | Carton                        | As in the pilot                                      |
| Triangle (new) | Person                        | Resp, Set, Correct (1 = odd sample named, 0 = not)   |
| Barista (new)  | Barista and product           | Barista, Product, Rank (1 = easiest)                 |

R code for all ten questions. It uses base R and the readxl package.

library(readxl)  
f \<- "ICS-2614_data.xlsx" \# study workbook, sheets as in Table 7-3  
rd \<- function(s) as.data.frame(read_excel(f, sheet = s))  
clt \<- rd("CLT"); pref \<- rd("Preference"); tri \<- rd("Triangle")  
panel \<- rd("Panel"); bar \<- rd("Barista"); foam \<- rd("Foam")

\# One row per person, one column per product (C, L, N)  
wide \<- function(d, y, id) tapply(d\[\[y\]\], list(d\[\[id\]\], d\$Product), mean)

\# Exact McNemar test; share x minus share y with 95% interval  
mcn \<- function(x, y) {  
b \<- sum(x & !y); k \<- sum(!x & y); n \<- length(x)  
p \<- if (b + k == 0) 1 else binom.test(b, b + k)\$p.value  
se \<- sqrt(b + k - (b - k)^2 / n) / n  
c(only_x = b, only_y = k, diff = (b - k) / n,  
lo = (b - k) / n - 1.96 \* se, hi = (b - k) / n + 1.96 \* se, p = p)  
}  
lik \<- wide(clt, "Liking", "Resp")  
jar \<- wide(clt, "JAR_Thickness", "Resp")  
stopifnot(!anyNA(lik), !anyNA(jar))

\# Q1 Preference  
table(pref\$Preference) / nrow(pref) \# three shares, full base  
n_N \<- sum(pref\$Preference == "N"); n_L \<- sum(pref\$Preference == "L")  
qbinom(0.975, n_N + n_L, 0.5) + 1 \# cutoff: smallest passing count for N  
binom.test(n_N, n_N + n_L)

\# Mean liking by product, for Q2 and Q3  
colMeans(lik)

\# Q2 N at least as liked as C  
t.test(lik\[, "N"\], lik\[, "C"\], paired = TRUE, mu = -0.5, alternative = "greater")  
sd(lik\[, "N"\] - lik\[, "C"\])

\# Q3 N liked more than L  
t.test(lik\[, "N"\], lik\[, "L"\], paired = TRUE)

\# Q4 Too thin, N against C  
thin \<- jar \<= 2  
colMeans(thin\[, c("N", "C")\]); mcn(thin\[, "N"\], thin\[, "C"\])

\# Q5 Descriptors (friedman.test on 0/1 data is Cochran's Q)  
words \<- c("Creamy", "Smooth", "Watery", "Sweet", "Oaty", "Nutty", "Bitter",  
"Chalky", "Bland", "Balanced", "Stale", "Artificial")  
q_p \<- sapply(words, function(w) {  
m \<- wide(clt, w, "Resp")  
if (sum(rowSums(m) %in% 1:2) \< 8) 1 else friedman.test(m)\$p.value })  
q_adj \<- p.adjust(q_p, "BH")  
aggregate(clt\[words\], clt\["Product"\], mean) \# share ticking, by product  
q5 \<- do.call(rbind, lapply(words, function(w) {  
m \<- wide(clt, w, "Resp") == 1  
r \<- rbind(mcn(m\[, "N"\], m\[, "C"\]), mcn(m\[, "N"\], m\[, "L"\]), mcn(m\[, "C"\], m\[, "L"\]))  
data.frame(word = w, word_adj_p = q_adj\[\[w\]\], pair = c("N-C", "N-L", "C-L"),  
r, pair_adj_p = p.adjust(r\[, "p"\], "holm")) }))  
q5\$differ \<- q5\$word_adj_p \< 0.05 & q5\$pair_adj_p \< 0.05  
q5\$large \<- q5\$differ & abs(q5\$diff) \>= 0.15 - 1e-9  
q5

\# Q6 Liking lost when thickness misses (N only)  
ok \<- lik\[jar\[, "N"\] == 3, "N"\]  
for (miss in list(thin = jar\[, "N"\] \<= 2, thick = jar\[, "N"\] \>= 4)) {  
x \<- lik\[miss, "N"\]  
cat("n =", length(ok), "and", length(x), " drop =", mean(ok) - mean(x),  
" points lost over all =", mean(miss) \* (mean(ok) - mean(x)), "\n")  
print(t.test(ok, x, conf.level = 0.975))  
}

\# Q7 Triangle, similarity  
x \<- sum(tri\$Correct); n \<- nrow(tri)  
qbinom(0.05, n, 8/15) - 1 \# cutoff: largest passing number correct  
r7 \<- binom.test(x, n, p = 8/15, alternative = "less"); r7  
1.5 \* (c(share = x / n, upper = r7\$conf.int\[2\]) - 1/3) \# share who truly notice

\# Q8 Trained panel  
atts \<- names(panel)\[5:16\]  
whole \<- ave(panel\$Position, panel\$Panelist, panel\$Rep, FUN = length) == 3  
panel \<- panel\[whole, \] \# sessions with all three products only  
q8 \<- lapply(atts, function(a) {  
m \<- wide(panel, a, "Panelist") \# each panelist's mean over sessions  
d \<- data.frame(score = as.vector(m),  
panelist = factor(rep(rownames(m), times = ncol(m))),  
product = factor(rep(colnames(m), each = nrow(m))))  
fit \<- aov(score \~ panelist + product, data = d)  
list(means = colMeans(m), p = anova(fit)\["product", "Pr(\>F)"\],  
pairs = TukeyHSD(fit, "product")\$product) })  
names(q8) \<- atts  
q8_adj \<- p.adjust(sapply(q8, \`\[\[\`, "p"), "BH")  
q8; q8_adj

\# Q9 Barista ranks  
r \<- wide(bar, "Rank", "Barista")  
friedman.test(r); colSums(r); colMeans(r) \# overall test; rank sums; mean ranks  
qtukey(0.95, 3, Inf) \* sqrt(nrow(r)) \# critical difference (18.15 for 30)  
c(N_over_C = sum(r\[, "N"\] \< r\[, "C"\]), N_over_L = sum(r\[, "N"\] \< r\[, "L"\]),  
C_over_L = sum(r\[, "C"\] \< r\[, "L"\])) \# head-to-head counts

\# Q10 Foam half-life (Welch is the default)  
aggregate(Foam_half_life_min \~ Product, foam, function(v) c(mean = mean(v), sd = sd(v)))  
with(foam, t.test(Foam_half_life_min\[Product == "N"\], Foam_half_life_min\[Product == "L"\]))
