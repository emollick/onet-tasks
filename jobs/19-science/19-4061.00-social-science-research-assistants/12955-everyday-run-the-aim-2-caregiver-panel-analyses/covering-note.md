Regina,

The Aim 2 workbook (the front sheet, then Tables 1 to 7) and the script that produces it from Andre's CSV are ready.

**What the results say**
- **Main result:** With W1 symptoms and the other predictors held constant, each additional day per week of day services went with a W2 CES-D-10 score 0.70 points lower (95% CI -1.15 to -0.24, p = .003; Table 5, Model 3).
- **Behavior problems:** The association was stronger where behavior problems were more frequent (product term p = .019). At one SD below the mean of behavior problems there was no evidence of it (slope -0.12, p = .712). The -0.66 in Model 4 therefore applies to a caregiver at the mean, not to everyone.

**What does not line up**
- **Unadjusted results show no difference.** W2 means were 9.76 for users and 9.38 for non-users (p = .621), and the correlation with days was -.060. This is largely because caregivers using more days also faced more behavior problems.
- **The logistic regression is not significant.** The odds ratio is 0.80 per day (p = .110). You can say scores were lower, but not that fewer caregivers were above the cut point.
- **"Any use" and "more days" behave differently.** Users started with higher W1 scores than non-users, but W1 score was unrelated to the number of days.

**Your three checks**
- **N:** It is 231 in Tables 3 to 7. The exceptions are labeled: income in Table 3 (215 reported it) and the Table 6 rerun without 15 influential cases (216). Table 2 uses all 314 cases, as the plan says.
- **Direction:** The two positive CES-D-10 items and support item 4 are reversed. Higher means more symptoms and more support, and the correlations run the expected way.
- **Sentences against tables:** I checked every number in the six sentences against the tables as displayed. I also recomputed the regressions separately, and they matched.

**Two decisions to look at** (all nine are on the front sheet)
- **Attrition (Table 2):** I kept the 22 cases whose care recipient died or moved to a nursing facility among those not interviewed. The codebook calls them ineligible for W2. Without them, the difference in ADL help disappears (p = .383) and the difference in support remains.
- **One regression outside the plan:** I ran it to see why Tables 5 and 7 differ, and the shorter predictor list is not the reason. It appears only in the note to Table 7, so drop it if you prefer.

Russell will need Python with pandas, scipy, statsmodels and openpyxl. The run command is at the top of the script.

Files are in output/:
- FLCP_Aim2_results.xlsx
- FLCP_Aim2_analysis.py
