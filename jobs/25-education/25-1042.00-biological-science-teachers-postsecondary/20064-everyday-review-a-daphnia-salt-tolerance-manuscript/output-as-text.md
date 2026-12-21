# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MAEB-26-0417\_reviewer\_report\_R2.docx

[Open the file](output/MAEB-26-0417_reviewer_report_R2.docx) · Word document, 45 KB

#### 1. Manuscript

| **Manuscript no.**   | MAEB-26-0417                                                                  |
|----------------------|-------------------------------------------------------------------------------|
| **Title**            | Stormwater ponds drive rapid evolution of chloride tolerance in Daphnia pulex |
| **Type**             | Research Article, first submission                                            |
| **Associate editor** | Brian Herrera                                                                 |
| **Reviewer**         | Anna Ramos (Reviewer 2)                                                       |
| **Conflict check**   | Cleared 8 June 2026                                                           |
| **Review due**       | Tuesday 23 June 2026                                                          |
| **Date returned**    |                                                                               |

#### 2. Ratings (seen by the editor only)

*Mark one box in each row. 1 = poor, 3 = acceptable, 5 = excellent.*

|                                      | **1** | **2** | **3** | **4** | **5** |
|--------------------------------------|-------|-------|-------|-------|-------|
| Originality                          | ☐     | ☐     | ☒     | ☐     | ☐     |
| Interest to MAEB readers             | ☐     | ☐     | ☐     | ☒     | ☐     |
| Study design and methods             | ☐     | ☒     | ☐     | ☐     | ☐     |
| Statistical analysis                 | ☐     | ☒     | ☐     | ☐     | ☐     |
| Conclusions supported by the results | ☒     | ☐     | ☐     | ☐     | ☐     |
| Writing and organization             | ☐     | ☐     | ☐     | ☒     | ☐     |
| Tables and figures                   | ☐     | ☐     | ☒     | ☐     | ☐     |

#### 3. Recommendation (seen by the editor only)

☐ Accept

☐ Minor revision

☐ Major revision

☒ Reject, with invitation to resubmit

☐ Reject

Would you look at a revised version? ☒ Yes ☐ No

#### 4. Data files

☒ Opened ☐ Not opened

Anything you checked, and what you found (a few lines; seen by the editor only):

I opened all three data sheets and reran the main results in Python (the authors used R). The sheets are complete, with no impossible values, and the row counts match the paper.

**What matches.** All ten LC50s in Table 2, the likelihood-ratio test, the Fig. 3 regression, the ANOVA in Table 3, the figures in Table 4 and the survival test. The arithmetic is sound. The trouble lies in the design and in what is read into the results.

**What I found.** (a) The 63% difference at 860 mg/L comes from one pond, U3. Without it the difference is 19% and not significant (P = 0.89). (b) The acute difference is firmer: every urban pond has a higher LC50 than every rural pond. (c) The paper says neither group was affected at 230 mg/L, but first broods came later than in controls in all eight ponds. The authors’ own test makes the urban delay significant (P = 0.011), and the paper does not mention it. (d) Leave U3 out, and LC50 no longer rises with chloride among the urban ponds.

#### 5. Confidential comments to the editor

*Half a page at most. Explain your recommendation. Not passed on to the authors.*

**Recommendation.** Reject, with an invitation to resubmit. The question is a good one and the laboratory work looks careful. But the title claim, that tolerance has evolved, cannot be tested with these animals. They were about two weeks out of the pond and came from one jar per pond, started with five egg-bearing females. Effects carried over from mothers living in salty water could give the same pattern. Reanalysis cannot fix that. It needs new rearing and new tests, which is why I did not choose major revision.

**If you lean toward major revision.** The present data could carry a shorter, descriptive paper: higher acute tolerance in animals from four urban ponds, and one pond with striking chronic tolerance. It would need a new title and no claims about evolution, cost or regulation.

**The chloride criterion.** The claim does not hold up, and I would not print it in any version based on these data. Both groups lost about a fifth to a quarter of their offspring at 460 mg/L, nothing was tested between 230 and 460, and breeding was already slightly delayed at 230. Three of the four urban ponds did little better than rural ponds in the chronic test. This is also one species, while the criterion protects whole communities. An agency reader could lift the last sentence of the abstract as it stands, so please watch that sentence in any later version.

**Limits of my review.** I did not search the literature to test the “first evidence” claim (line 154). I have not asked for any work of my own to be cited.

#### 6. Comments to the authors

*Sent to the authors as written. Please number your points and give line, table or figure numbers.*

##### Summary and general assessment

This manuscript compares the chloride tolerance of *Daphnia pulex* from four urban stormwater ponds and four rural ponds, using 48-h acute and 21-d chronic tests. The question matters to both biologists and pond managers. The study has real strengths: an urban and a rural pond were tested side by side each week, acute and chronic endpoints were both measured, chloride was checked analytically, the raw data are complete, and the paper is clearly written. I reran the main analyses from the supplementary file and obtained your LC50 values, regression, ANOVA and survival results.

The acute result is the strongest part. All four urban ponds had a higher LC50 than all four rural ponds. My concern is that the main conclusions go well beyond this. The paper says that tolerance evolved, that chloride caused it, that it has no cost, and that the chronic criterion could be raised. The present data do not establish any of these. Comments 1 to 3 are the most important. Comment 1 needs either new tests or a much narrower claim. Most of the rest can be dealt with using the data you have.

##### Major comments

1\. **The design does not separate evolution from effects of the pond environment** (title; lines 20–22, 78–80, 150–155, 193–194)

> Lines 78–80 say that rearing in one medium means the differences are genetic. That holds only after effects of the mothers’ environment have been removed. Your animals were tested 12 to 16 days after collection, in the first or second laboratory generation. First broods appear at about 8 d (Table 4), so most test neonates were the offspring either of the field-collected females or of daughters those females were already carrying. Their mothers had therefore been exposed to pond water, at least as eggs. In April that water held 205–655 mg Cl⁻/L in the urban ponds and 8–31 mg/L in the rural ponds. Acclimation passed from mother to offspring would give the same pattern as evolution.
>
> Each pond is also represented by one jar founded by five females. In a species that reproduces clonally, one or two clones may dominate such a jar, so a pond’s result may describe a few clones and not its population. Pond age (line 153) does not prove recent evolution either, because already tolerant clones may have colonized the ponds.
>
> *What would fix it.* Set up several single-female (isofemale) lines per pond. Rear them in COMBO for at least two, preferably three, full generations at fixed density and food, then test neonates from third or later broods, with line nested in pond. If you still have the original stocks, retesting them now would be a quick first check on maternal effects, though not on the founder problem. Rearing some lines at low and raised chloride for a generation would measure acclimation directly. A genetic marker would confirm species identity, since members of the *D. pulex* complex are hard to separate by morphology and can hybridize. Without new tests, the paper should describe a difference in tolerance between field-derived stocks, and “evolution”, “adaptive” and “genetic” should come out of the title and conclusions.

2\. **The pond is the replicate, and the chronic result rests on one pond** (lines 111–113, 139–142, 186–188; Table 3; Fig. 2)

> Animals from one pond share founders, a jar and a test week. They are not independent replicates of “urban” or “rural”; there are four of each. A non-significant difference among ponds in control medium does not justify pooling, and the ponds do differ where it matters. At 860 mg/L the urban ponds are far apart (F_(3,31) = 27.7, P \< 0.001). Mean neonates per female, using the same 305 animals as you did, are:
>
> *Neonates per female by pond (chloride in mg/L)*

| **Pond** | **20**   | **460**  | **860**  | **Change, 20 to 860** |
|----------|----------|----------|----------|-----------------------|
| U1       | 80.2     | 50.1     | 28.9     | −64%                  |
| U2       | 72.3     | 60.5     | 35.2     | −51%                  |
| **U3**   | **72.0** | **75.6** | **76.7** | **+6%**               |
| U4       | 72.1     | 57.3     | 29.4     | −59%                  |
| R1       | 73.3     | 59.8     | 24.9     | −66%                  |
| R2       | 82.3     | 51.7     | 21.6     | −74%                  |
| R3       | 78.5     | 59.9     | 27.7     | −65%                  |
| R4       | 73.2     | 59.3     | 30.4     | −58%                  |

> U3 lost nothing at 860 mg/L. The other three urban ponds look much like the rural ones. When I left U3 out and repeated your ANOVA and Tukey test, the interaction disappeared (F_(3,259) = 1.35, P = 0.26) and the difference at 860 mg/L fell from 63% to 19% (31.3 against 26.3 neonates, P = 0.89). With all eight ponds and pond means as the data, the difference at 860 mg/L is 16 neonates, with a 95% CI of −20 to 52 (Welch t-test, P = 0.25). The abstract’s “63% more” is therefore a finding about U3, not about urban ponds.
>
> The acute difference stands up better. The mean pond LC50 is 1,890 (urban) against 1,491 mg/L (rural), a difference of 398 with a 95% CI of −36 to 833 (Welch t-test, P = 0.06; P = 0.03 if equal variances are assumed). Without U3, the urban mean is still 17% higher.
>
> *What would fix it.* Use mixed models with pond, and pond × chloride, as random effects, and test origin against variation among ponds with small-sample degrees of freedom (for example Kenward–Roger). A model using large-sample P values may still look significant, so please also show every result with and without U3. For the acute test, compare pond LC50s or fit a binomial mixed model. Treat survival the same way: its interaction goes from P = 0.040 to P = 0.080 without U3. Show individual ponds in Figs 1 and 2. Delete the statement that testing many animals gave high power (lines 186–188); only more ponds can do that. U3 is interesting in its own right and deserves a paragraph, and a repeat test in a second week.

3\. **The data do not support a higher chloride criterion** (lines 20–25, 143, 178–185, 195–197)

> Many readers could act on this claim, so it needs the strongest support. At present the data point the other way.
>
> • **There was an effect at 230 mg/L.** First broods came later than in controls in all eight ponds, by 0.3 to 1.05 d (mean 0.47 d; paired t-test on pond means, P = 0.002). In your own Tukey test the urban delay, from 7.9 to 8.5 d, gives P = 0.011. Lines 146–148 do not report this, and lines 20 and 181 say there was no effect. The delay is small and may matter little to the population, but it must be reported. For neonates, “P \> 0.99” does not show absence of an effect. A confidence interval is more useful: across ponds, the mean change at 230 mg/L was −3% (95% CI −12% to +6%).
>
> • **The margin above 230 mg/L is narrow or unknown.** The next concentration, 460 mg/L, cut reproduction by 19% in urban and 25% in rural animals, and nothing was tested in between. Rough log-logistic fits to your neonate counts put a 10% loss at about 310–365 mg/L and a 20% loss at about 415–505 mg/L, for both groups. Four concentrations cannot fix these values closely, but they leave little room for a higher limit.
>
> • **Most urban ponds were not protected by tolerance.** Saying that urban animals “continued to reproduce at 860 mg/L” (line 182) leaves out that U1, U2 and U4 together lost 58% of their reproduction there.
>
> • **The criterion covers more than** ***Daphnia*.** It was derived from acute data for many kinds of animals, combined with acute-to-chronic ratios, to protect aquatic communities. Lines 178–181 should say so. It is also applied as a four-day average, not as a yearly mean (compare line 122). One species tested with NaCl at 20 °C and ample food cannot show that other species, or winter conditions, would be safe. Hardness affects chloride toxicity (Elphick et al. 2011, which you cite), and it differs between your pond groups and is not given for the test medium.
>
> • **Pond function was not measured.** There are no grazing data behind “without loss of zooplankton function” (lines 24–25, 184–185). Ponds had to contain *D. pulex* to be chosen (lines 65–66), so the study cannot show how many salty ponds have already lost it.
>
> *What would fix it.* Remove the recommendation from the Abstract, Discussion and conclusion. The data would support a sentence such as: “Reproduction fell in both groups at 460 mg Cl⁻/L, and first reproduction was slightly delayed at 230 mg Cl⁻/L; these results do not support relaxing the chronic criterion.” The Discussion should also deal with studies reporting harm to zooplankton at or below current guidelines, such as Arnott et al. (2020, *Environmental Science & Technology* 54:9398–9407) and Hintz et al. (2022, *PNAS* 119:e2115033119). A real test of the criterion would need several concentrations between about 100 and 500 mg/L, EC10 or EC20 values with confidence intervals, more species, and low temperature.

4\. **Figure 3 does not show that chloride is the agent of selection** (lines 17–18, 131–133, 156–159)

> The R² of 0.93 depends on two things: the gap between rural and urban ponds, and U3. Without U3 the regression is still significant (R² = 0.81, P = 0.006), but only because it joins two clusters. Among U1, U4 and U2, mean chloride rises from 196 to 344 mg/L while LC50 stays flat (1,768, 1,715 and 1,771 mg/L). Among the rural ponds the slope is negative. Tolerance did not rise “in proportion to exposure”.
>
> Urban ponds also differ from rural ponds in hardness, phosphorus, age and fish (Table 1). Across the eight ponds, hardness and mean chloride are almost inseparable (r = 0.93). Fish were found in three rural ponds but only one urban pond, so predation differs too.
>
> *What would fix it.* Present Fig. 3 as a correlation, report it with and without U3 and within each group, and discuss the other differences. Explain why a four-date mean is the right measure of exposure when the winter peak may matter more. A stronger design would add ponds along the gradient, including urban ponds with little salt and rural ponds near salted roads.

5\. **“Cost-free” is not shown** (lines 19–20, 165–171, 194–195)

> No difference in control medium is not proof of no cost. Using pond means, urban animals produced 2.7 fewer neonates than rural animals, with a 95% CI of −10.0 to +4.6, so a cost of up to about 13% cannot be excluded. Costs may also appear only when food is short, competitors are present or water is cold. Please write “we detected no cost under these conditions” and give the interval. The statements that tolerant genotypes will persist if salt use falls, can spread “without harm”, or could be used to restore lakes (lines 168–171) have no data behind them and should be removed. Moving animals between waters carries risks of its own.

##### Minor comments

6\. **Excluded animals (lines 113–114).** Eleven of the 15 excluded animals were in the 860 mg/L treatment, so leaving them out hides part of the effect of chloride. Please include them as zeros, or show both versions. With zeros, the means at 860 mg/L are 37.6 (urban) and 22.4 (rural), and the urban decline at 460 mg/L becomes 16% (Tukey P = 0.10).

7\. **Control survival (lines 126–127).** Report it by pond for both tests, with the acceptance limits you used. R2 had 88% survival in the acute control, and only 7 of 10 U4 animals survived the chronic control. Both are below commonly used limits (90% and 80%).

8\. **Likelihood-ratio test (lines 104–106, 127–128).** The reported df of 2 fits a model in which both curves share one lower limit; I obtain your value (84.4) that way. With separate lower limits df would be 3. Please state which you used.

9\. **Measured chloride (lines 97–99).** Add the measured values to the supplement, with treatment and test week, and say whether old or fresh solution was sampled.

10\. **Culture details (lines 74–78, 88–89).** The text gives 12 to 16 days in culture, but the dates in the supplementary README give 14 for every pond. Please reconcile these, give the density in the stock jars, and list which ponds were tested together.

11\. **“First evidence” (lines 52–53, 154–155).** Line 52 says “to our knowledge”, but lines 154–155 state the claim flatly. Please soften it there too, and check it against earlier work on salinity tolerance in natural *Daphnia* populations.

12\. **Figure captions.** In Fig. 2, say that *n* counts females, not ponds. In Fig. 3, give *n* = 8 ponds and say how the line was fitted.
