Silvia, the efficacy report is ready: 5 pages in Word, with the plain-language answer and main table on page 1. The analysis script and its full results output come with it.

**The answer: yes, both doses kept iron stores higher than placebo.** At Week 32, average ferritin was 24 ng/mL on placebo, 36 on 18 mg and 40 on 38 mg.

| Compared with placebo | 18 mg | 38 mg |
|---|---|---|
| Ferritin ratio at Week 32 (95% CI) | 1.50 (1.32 to 1.70) | 1.66 (1.46 to 1.88) |
| Holm-adjusted p | <0.0001 | <0.0001 |
| Iron depletion, odds ratio (95% CI) | 0.32 (0.20 to 0.51) | 0.25 (0.15 to 0.40) |
| Low-hemoglobin deferral, odds ratio (95% CI) | 0.54 (0.25 to 1.16) | 0.30 (0.14 to 0.66) |

- **Donors:** 408 were randomized and 379 are in the primary analysis. Withdrawals were 28 on placebo, 28 on 18 mg and 24 on 38 mg.
- **Per-protocol:** the conclusion is the same in these 285 donors.

**Points likely to come up on Monday**
- **Is 38 mg better than 18 mg?** Not shown: the ferritin ratio is 1.11 (0.97 to 1.26), p = 0.12. Only 38 mg clearly reduced deferrals against placebo, but that doesn't show it beats 18 mg. I added a direct comparison of the two doses on deferrals, labeled as outside the protocol, and it is inconclusive.
- **Subgroups:** the benefit was larger in donors who started with ferritin below 26 (p = 0.013). There was no clear difference by sex (p = 0.087). Both tests are exploratory.
- **Stomach or bowel withdrawals:** there were 13 on 38 mg, 8 on 18 mg and 7 on placebo. I give only the counts, so you may want to check that they match Denise's write-up.

**For Chidi:** the final model has a random intercept plus a random slope for time, chosen by the protocol's own test (p < 0.0001). It fits well, and a more flexible model gives the same ratios. The details are on pages 4 and 5.

**For Samantha:** the script is in Python and runs on the files exactly as you sent them, in under a minute. I ran it from two different folders and got identical results. Instructions and the packages it needs are at the top of the script.

I followed section 9 and Deborah's memo with no departures. The report has no author line, so add one if the study file needs it.

Files are in output/:
- iron_trial_efficacy_report.docx
- iron_trial_efficacy_analysis.py
- iron_trial_results.txt
