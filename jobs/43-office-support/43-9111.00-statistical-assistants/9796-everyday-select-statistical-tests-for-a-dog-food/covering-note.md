Regina, the form is done: all 13 endpoints on the first tab and 27 check rows on the second. I ran no formula comparisons, only the checks ST-07 4.3 allows.

| No. | Test | Follow-up |
|---|---|---|
| A1 | Paired t-test on two-day averages | None |
| A2 | Exact binomial against 50% | None |
| **B1 (primary)** | One-way ANOVA | Tukey-Kramer |
| B2 | Welch's ANOVA | Games-Howell |
| B3 | One-way ANOVA on natural logs | Tukey-Kramer, reported as geometric means and ratios |
| B4 | Kruskal-Wallis, exact | Dwass-Steel-Critchlow-Fligner |
| B5 | Fisher's exact, 3 x 2 table | Pairwise Fisher, Holm adjustment |
| B6 | ANCOVA with day 0 weight | Tukey-Kramer on adjusted means |
| B7 | Repeated-measures mixed model | Tukey-Kramer, by week if formula x week is significant |
| C1 | Pearson chi-square | None |
| C2 | Wilcoxon rank-sum | None |
| C3 | Exact McNemar, one per formula | None |
| C4 | Spearman correlation | None |

**Worth a look before you sign**
- **B2 doesn't match B1.** Protein digestibility is more than twice as variable on 736 as on the other two (Brown-Forsythe p < 0.001). Residuals look normal, so ST-07 3.5 keeps us on means, with a test that allows unequal variances.
- **B7 covariance structure is my choice.** I compared six, and a dog effect plus AR(1) fit best on AICC. The backup is Toeplitz.
- **B6 and B7 pairs.** The protocol doesn't ask "which pairs" for these two. I included pairwise follow-ups because section 1 says every pair is of interest.

**Missing data**
- **K-140** (the withdrawn dog) counts only in B7, weeks 1 to 4.
- **P-27** is out of A1 but stays in A2, which uses day 1 only.
- **H-1075** has a blank liking score, and the comment doesn't explain it. Jason may want to check the survey. It's left out of C2 only.

**For Duane:** I ran the checks outside SAS, so his rerun may differ slightly in the last digit, most likely on B7. The SAS column hasn't been run in SAS. It flags two places where SAS would mishandle a missing value without warning: P-27 in A1 and K-140 in B5.

I filled in "Prepared by" as Omar Sims, dated 4/14/2026. The reviewer name and date are blank for you.

The file is `output/ST-07F_GPN-26-003.xlsx`.
