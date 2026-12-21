# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBHR-2026-0417.R1\_comments\_for\_authors.docx

[Open the file](output/CBHR-2026-0417.R1_comments_for_authors.docx) · Word document, 41 KB

CBHR-2026-0417.R1. Six-Session Behavioral Activation Groups Reduce Depressive Symptoms in College Students: A Cluster-Randomized Trial in 14 Counseling Centers

You asked a question that counseling centers need answered, and you asked it in working centers with their own staff. The registration, the contact records and the shared data and script are real strengths. I was able to reproduce your Tables 3, S4 and S5 from them (the imputed estimate to within simulation error).

My main concern is that the central conclusion does not rest on the analysis you registered. On that analysis the week 8 difference is −0.82 points (95% CI −2.07 to 0.43, p = .18), about a third of the −2.30 in the abstract, and the interval includes no difference. Part of the gap comes from advice you were given in July, which I ask you to set aside (point 1). The journal judges a study on its question and methods, not on the size or direction of its result, and an accurate report of a small, uncertain effect would be useful to readers.

You have had conflicting advice. Where mine differs from the July letter or from another review, I say which to follow.

**Table A. From the published estimate to the registered one** (PHQ-9, STEADY minus usual care; rows 1 to 5 each change one thing)

| **Model**                                                           | **Students (STEADY / usual care)**            | **Difference \[95% CI\]** | **p**   |
|---------------------------------------------------------------------|-----------------------------------------------|---------------------------|---------|
| 1\. Table 3: baseline PHQ-9 and contacts; cluster-robust SE, z test | Began condition, 389 (176 / 213)              | −2.30 \[−3.65, −0.95\]    | \< .001 |
| 2\. Contacts removed                                                | Same                                          | −1.36 \[−2.68, −0.04\]    | .04     |
| 3\. No-shows put back                                               | All with a week 8 score, 400 (187 / 213)      | −1.07 \[−2.29, 0.15\]     | .09     |
| 4\. Enrollment stratum added                                        | Same                                          | −0.83 \[−1.89, 0.22\]     | .12     |
| **5. Registered model, week 8**                                     | **Same**                                      | **−0.82 \[−2.07, 0.43\]** | **.18** |
| **6. Registered model, week 20**                                    | **All with a week 20 score, 372 (177 / 195)** | **−0.22 \[−1.30, 0.85\]** | **.65** |

*Registered model: linear mixed model fitted by REML, random intercept for center, fixed effects for condition, baseline PHQ-9 and stratum, Kenward-Roger degrees of freedom (10.6 at week 8, 10.4 at week 20). Software for all my figures: Python 3.13, NumPy 2.5, SciPy 1.18. “Registered model” below means this one.*

#### What must change

##### 1. Take counseling contacts out of the primary model (lines 130–134, 156–162, 193–197; Table 3)

You added contacts because Reviewer 2 and the Editor asked you to, and Reviewer 2 would now keep them. **Please do not follow that advice.** Contacts are counted after allocation, and STEADY sessions are themselves contacts, so the covariate is part of the treatment. Holding it constant compares STEADY students who came to few sessions with usual-care students who sought many appointments, and randomization does not make those groups alike.

Nor does the larger estimate rule out attention. In your model the coefficient for contacts is positive (0.34): students with more contacts were *worse* at week 8, probably because those who are struggling seek more help. STEADY students had 2.78 more contacts, adjusted for baseline score, and 2.78 × 0.34 = 0.94, which is the whole of the growth from −1.36 to −2.30 (ordinary least squares, n = 389). Please delete the specificity argument. Report contacts descriptively, as part of what STEADY delivers, and say that this design cannot separate the group’s content from added staff time. That would take a comparison matched for contact.

##### 2. Analyze everyone as randomized, with the registered model (lines 126–134)

The “modified” principle drops 23 STEADY students who attended no session, 11 of whom completed week 8. Nobody can be dropped from usual care on the same ground: your primary analysis keeps 32 usual-care students with no contact at all by week 8. The students left out were also more depressed at baseline (mean 18.0 against 15.2), so leaving them out of one arm favors STEADY. They do inform us about the effect of *offering* STEADY, which is what you randomized and what directors must decide. Make row 5 the primary result. Label any other analysis as a departure from the registration and explain it.

##### 3. Account for having only 14 centers (lines 132–134)

Reviewer 1 is satisfied with the cluster-robust standard errors. **Please follow the registration instead.** Robust errors are a sound idea, but the version you used has no small-sample correction and uses z tests, which needs many more centers. I simulated your design with no true effect (registered week 8 sample, intraclass correlation .03 or .05, 4,000 runs each): your method gave p \< .05 in 10% to 12% of runs, the registered model in 4% to 5%. If you want robust errors as a sensitivity analysis, use CR2 with Satterthwaite degrees of freedom. For row 4 that gives −0.83 \[−2.26, 0.60\].

##### 4. Disclose the change of primary outcome (lines 69–70, 109–110, 172–174)

The June 30, 2025 registration named week 20 as primary. You changed this to week 8 on August 28, before enrollment opened on September 8, and gave a reason. The change is legitimate, but the paper does not mention it, and the journal requires departures to be stated and explained. Give both dates, the reason, and the fact that centers had by then been told their allocation but no student had been enrolled. Report week 20 in the main Results as the original primary outcome.

##### 5. Report recruitment after allocation as a main limitation (lines 88–90, 104–105, 148–151; Table 1)

Your response puts the baseline differences down to chance; Reviewer 2 says randomization failed. I think neither is right. Centers were randomized properly, but students were then recruited by staff who knew the allocation and told them which service they would get. From Table S2, 246 of 350 invited students enrolled at STEADY centers (70%) and 248 of 522 at usual-care centers (48%), and every STEADY center (67% to 73%) was above every usual-care center (44% to 52%). That pattern points to selective enrollment.

Adjusting for baseline PHQ-9 is right, but it handles only what was measured, and no reanalysis will remove the rest. Please give invited and enrolled numbers by condition in the text and Figure 1, say who recruited and what they knew, remove the significance tests from Table 1, and name this limitation in the Discussion and abstract. Expectancy was rated after students knew their service, so present it as a possible result of allocation, not as a baseline imbalance.

##### 6. Show where the two centers were lost (lines 73–75, 200, 214; Figure 1)

The supplement shows that both were allocated to STEADY and withdrew after allocation because they could not staff the groups. The text does not say which condition they were in, and Figure 1 places the loss before the split. Two of eight centers assigned to STEADY could not deliver it. Show this by condition, and revise the claims that existing staff can deliver STEADY, that it works “at scale,” and that centers can adopt it “without hiring.”

##### 7. Compare conditions at week 20 and at week 8, not change within STEADY (lines 163–165, 170–174, 186–187, 215)

“Maintained” rests on a paired test in STEADY alone (−0.76 points). Over the same weeks usual care fell by 1.31 (students who began and had both scores, n = 152 and 183), and the difference between conditions at week 20 is close to zero (row 6). Remove the claims that gains were maintained or lasted into the next term. Add your registry note that usual-care centers open new groups in January, since it limits what week 20 can show. Likewise, the 4.9-point improvement at week 8 is change within STEADY; usual care improved by 3.5. It should not be set against the 5-point benchmark as if it were the effect.

##### 8. Report and handle missing outcomes by condition (lines 137–139, 146–148, 207; Table S4)

Week 8 scores are missing for 24% of STEADY students and 14% of usual-care students. In STEADY the missing students were more depressed at baseline (17.6 against 14.8); in usual care they were not (14.7 against 14.6). Your imputation omits the no-shows, includes contacts and ignores centers; the registration called for one that respects clustering. Please redo it on all 494. Mine gave −0.64 \[−1.89, 0.61\] (100 imputations, normal models with random center intercepts, using both follow-up scores, condition, stratum, attendance and baseline variables; registered model; Rubin’s rules).

##### 9. Withdraw the causal claim from the mediation analysis (lines 19–20, 175–179, 187–188; Table 4)

This was requested in July, but the design cannot support it. Activation and depression were measured at the same time, so their order is unknown; the model adjusts for contacts; and the bootstrap resamples students, not centers. **You may drop it.** If you keep it, move it to the supplement as exploratory, remove contacts and resample centers. You can report the registered secondary outcome: BADS-SF at week 8 was 2.02 points higher in STEADY \[0.39, 3.65\] (registered model, n = 400, no adjustment for multiplicity).

##### 10. Rewrite the claims to fit (title; lines 11–26, 183–204, 214–217)

The registered analysis is compatible with a benefit of up to about two points and with none. It does not support “reduce,” “clinically meaningful,” or a recommendation to adopt STEADY as a first-line service. Please choose a title that names the trial and not a finding, and revise the abstract, public health statement, Implications and Conclusion. Nor should you claim that STEADY has been shown not to work. Give response with its uncertainty: 59 of 187 against 44 of 213, a difference of 9 percentage points \[−2, 20\] (registered model fitted to the yes/no outcome).

#### Advice you need not follow

##### 11. Observed power

Reviewer 2 asks for the observed power of your tests. **Please do not report it.** It restates the p value and adds nothing. Give the planning calculation, note that it assumed 16 centers, and let the confidence intervals show precision. The week 20 result is informative: its interval excludes an advantage for STEADY larger than 1.3 points, or 0.30 SD, which is below the 0.40 you planned to detect.

#### Optional

##### 12. Smaller points

\(a\) Reviewer 2 asked in July for a sentence on the high proportion of women; Table 1 does not replace it. (b) If you say treatment can begin “within days of intake” (lines 201–202), give the time to first session. (c) The Discussion could be shorter.

## CBHR-2026-0417.R1\_confidential\_note\_to\_editor.docx

[Open the file](output/CBHR-2026-0417.R1_confidential_note_to_editor.docx) · Word document, 39 KB

**CONFIDENTIAL: for the Editor only**

To: Maxine Warren From: Priya Wells Re: CBHR-2026-0417.R1 (STEADY), adjudicating review

**Decision: Major Revision, under the one-time exception in policy 4.4. Tell Emily not to hold the spring slot.**

**Why.** On the registered analysis the week 8 effect is −0.82 PHQ-9 points (95% CI −2.07 to 0.43, p = .18), not −2.30. At week 20 it is −0.22 (−1.30 to 0.85). The headline has to change, which rules out Accept and Minor Revision (4.2). I would not reject: the question matters, the data are good, the faults can be fixed by reanalysis and rewriting, and a null result is no ground for rejection (1.2). One fault cannot be fixed: staff recruited students knowing the allocation. Expect a paper reporting a small, uncertain effect with that limitation. I think that is still worth publishing.

**The exception, for the file.** Adjusting for contacts came from Reviewer 2 and your July letter. I think that advice was mistaken. It moved the estimate from −1.36 to −2.30, which is 0.94 of the 1.48 points between the paper and the registered result. The authors own the rest: dropping no-shows, uncorrected standard errors and an unmentioned outcome change. If that stretches 4.4 too far for you, use Reject with Invitation to Resubmit. Either way, your letter should withdraw the July advice.

**The disputes**

| **Issue**             | **Reviewer 1 (accept)** | **Reviewer 2 (reject)**                                   | **Where I come down**                                                                                                                                                                                                              |
|-----------------------|-------------------------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Contacts in the model | Silent                  | Keep as primary; rules out attention                      | **Remove.** Contacts follow allocation and include the sessions. The estimate grew because students with more contacts were doing worse, which says nothing about attention.                                                       |
| Clustering            | Resolved                | Defers to Reviewer 1                                      | **Not resolved.** With 14 centers their method gives false positives 10–12% of the time, not 5%. Use the registered mixed model.                                                                                                   |
| Intention to treat    | Answered                | Silent                                                    | **Not answered.** 23 no-shows were dropped from STEADY and nobody from usual care.                                                                                                                                                 |
| Outcome switching     | Silent                  | Plain switching; grounds to reject; borders on misconduct | **Half right.** The change was public on August 28, 2025, 11 days before enrollment, with a reason. No outcome data existed. The fault is not telling readers. I see no misconduct and would not contact the institution about it. |
| Baseline differences  | Covariate settles it    | Randomization failed                                      | **Neither.** Randomization of centers was sound; enrollment afterwards was not (70% of those invited at STEADY centers, 48% at usual care). A covariate cannot fully repair that.                                                  |
| Observed power        | Silent                  | Report it                                                 | **No.** It only restates the p value. Week 20 does tell us something: it rules out a STEADY advantage above 1.3 points.                                                                                                            |

**For your letters.** Reviewer 1 was right to raise clustering in July, but the fix needed checking against the registration. Reviewer 2 was right to open the registration and to distrust the baseline table, but cites only its first version.

**Two matters I have kept out of the comments to authors (policy 3.6). Both need you before the decision goes out.**

**1. Student safety.** PHQ-9 item 9 asks about thoughts of being better off dead or of self-harm. At week 8, 50 students (21 STEADY, 29 usual care) reported some, 15 of them on more than half the days or nearly every day. At week 20 it was 36 and 12. Supplement S6 says center staff could not see responses and nobody looked until the files were downloaded, 11 to 45 days after these students answered. So “no adverse events were reported by any center” (line 181) means little. Students may have seen an automatic crisis message, or the IRB may have approved this; the paper does not say. The week 8 answers are a year old, so please do not wait: ask the authors who reviewed these answers, when, what was done, and what the protocol and consent form promised. If the answer is unsatisfactory, this, not the registration, is what should go to their IRB.

**2. Privacy.** The data file has full birth dates with center, enrollment date, gender and race. Center plus birth date is unique for 490 of 494 students, and Table S2 makes centers easy to guess. Under 6.2, and the authors’ own plan, we would post it as supplied. Please do not. Ask for a de-identified file, as their registration promises, and have Kayla restrict the copies already sent out.

**Special issue.** Release the slot. The authors get 90 days and the reviewers 28, about four months in all; copy closes January 15. Even a fast revision would leave no time for proper review. If accepted later, the paper goes in a regular issue (7.1).

## CBHR-2026-0417.R1\_reanalysis.xlsx

[Open the file](output/CBHR-2026-0417.R1_reanalysis.xlsx) · Excel workbook, 166 KB

**Sheet: Read me**

| CBHR-2026-0417.R1 (STEADY): reanalysis |   |
|---|---|
| What was run, on whom, and how to check it. Reanalysis of STEADY\_student\_level\_data.csv as supplied October 2026. |   |
| Finding | On the registered analysis the week 8 difference is −0.82 PHQ-9 points (95% CI −2.07 to 0.43, p = .18, n = 400), not −2.30. At week 20 it is −0.22 (−1.30 to 0.85, p = .65, n = 372). The paper's significance at week 8 depends on three choices: adjusting for contacts, leaving out no-shows in one arm, … |
| Sign | All differences are STEADY minus usual care. Negative favors STEADY on the PHQ-9; positive favors STEADY on the BADS-SF and on response. |
| Samples | "All randomized" = every enrolled student with the outcome, analyzed by the center's allocation (registered). "Began" = the authors' modified ITT, which drops 23 STEADY students who attended no session and nobody from usual care. Counts are on the sheet Samples. |
| Registered model | Linear mixed model, REML, random intercept for center; fixed effects for condition, baseline PHQ-9 and enrollment stratum; Kenward-Roger df; two-sided alpha .05 (BHSR-2025-01846, v1.0, carried into v2.0 with week 8 as primary). |
| Software | Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, pandas 3.0.5. The mixed model and Kenward-Roger correction are written out in the script (sheet Python code), not taken from a package. |
| What has been checked | Every estimate in the authors' Tables 3, S4 and S5 and the paths in Table 4 reproduce (sheet Reproduced). For the mixed model, the estimate and uncorrected SE are recomputed by formula in the sheets Live check, given the REML variance ratio from the script. CR2 standard errors, a center-level t … |
| What has not | R was not available, so the lme4/pbkrtest lines on the sheet R equivalent have not been run. They are the quickest independent check of the standard error, df and p value. The indirect effect and its bootstrap interval in Table 4 were not rerun. The authors' imputation was rerun with a different … |
| Colors | Yellow = the registered result. Green = input cell you can change. Cells on Samples, Recruitment and Live check are formulas on the sheet Data; other results are pasted from the script. |
| Sheet | What it holds |
| Main results | From the published estimate to the registered one, one change at a time; week 20; registered secondary outcomes |
| Samples | Who is in each analysis, counted live from Data and set against the paper |
| Contacts | Why the estimate grew when contacts were added |
| Recruitment | Invited and enrolled by center; baseline balance |
| Attrition &amp; week 20 | Missing outcomes, no-shows, change from week 8 to week 20 |
| Robustness | Other estimators, imputation, leave-one-center-out, false-positive rates |
| Reproduced | Published figures against the same figures rerun |
| Live check wk 8 / wk 20 | The registered model recomputed in the sheet with LINEST; week 8 also has the OLS steps |
| Data | 494 rows, only the columns used. Birth dates, enrollment dates, demographics and item scores are left out. Join to the authors' file on sid. |
| Python code / R equivalent | The full script as run; R lines for the main models |

**Sheet: Main results**

| Main results |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PHQ-9 difference, STEADY minus usual care. From step 1 on, each step changes one thing from the step above it. |   |   |   |   |   |   |   |   |   |   |   |
| Week 8 PHQ-9 (primary outcome since August 28, 2025) |   |   |   |   |   |   |   |   |   |   |   |
| Step | Model | Sample | Standard errors and test | n | Difference | SE | df | 95% CI low | 95% CI high | p | In SD units |
| 0 | Original submission: baseline | Began | Ordinary OLS, ignores centers | 389 | -1.3594 | 0.4353 | 386 | -2.2153 | -0.5036 | 0.0019 | -0.2997 |
| 1 | As published (Table 3): baseline + contacts | Began | Cluster-robust (CR0), z test | 389 | -2.3002 | 0.6909 | ∞ (z) | -3.6543 | -0.9461 | 0.0009 | -0.5071 |
| 2 | Contacts removed: baseline | Began | Cluster-robust (CR0), z test | 389 | -1.3594 | 0.6721 | ∞ (z) | -2.6768 | -0.0421 | 0.0431 | -0.2997 |
| 3 | No-shows put back: baseline | All randomized | Cluster-robust (CR0), z test | 400 | -1.0687 | 0.6232 | ∞ (z) | -2.2902 | 0.1528 | 0.0864 | -0.2356 |
| 4 | Stratum added: baseline + stratum | All randomized | Cluster-robust (CR0), z test | 400 | -0.8314 | 0.5383 | ∞ (z) | -1.8865 | 0.2237 | 0.1225 | -0.1833 |
| 5 | REGISTERED MODEL: baseline + stratum | All randomized | Random intercept for center, Kenward-Roger | 400 | -0.8214 | 0.5663 | 10.572 | -2.074 | 0.4312 | 0.1759 | -0.1811 |
| Week 8: variations, to show what each choice does |   |   |   |   |   |   |   |   |   |   |   |
| Step | Model | Sample | Standard errors and test | n | Difference | SE | df | 95% CI low | 95% CI high | p | In SD units |
| a | Baseline + contacts, as published | Began | CR2, Satterthwaite (Bell-McCaffrey) df | 389 | -2.3002 | 0.7504 | 11.3766 | -3.9451 | -0.6553 | 0.0104 | -0.5071 |
| b | Baseline (contacts removed) | Began | CR2, Satterthwaite (Bell-McCaffrey) df | 389 | -1.3594 | 0.7394 | 10.8206 | -2.9902 | 0.2713 | 0.0936 | -0.2997 |
| c | Registered model | Began | Random intercept for center, Kenward-Roger | 389 | -1.1203 | 0.6126 | 10.7324 | -2.4728 | 0.2322 | 0.0953 | -0.247 |
| d | Registered model + contacts | Began | Random intercept for center, Kenward-Roger | 389 | -2.0388 | 0.7271 | 19.4228 | -3.5583 | -0.5192 | 0.0112 | -0.4495 |
| e | Registered model + contacts | All randomized | Random intercept for center, Kenward-Roger | 400 | -1.1011 | 0.6516 | 18.3171 | -2.4684 | 0.2662 | 0.108 | -0.2428 |
| f | Baseline + stratum | All randomized | CR2, Satterthwaite (Bell-McCaffrey) df | 400 | -0.8314 | 0.6282 | 8.7195 | -2.2594 | 0.5966 | 0.2193 | -0.1833 |
| Reading d and e: in the registered model, adding contacts gives a nominally significant result only when the no-shows are also left out. Neither is a valid estimate of the effect of offering STEADY (see Contacts). |   |   |   |   |   |   |   |   |   |   |   |
| Week 20 PHQ-9 (registered primary outcome until August 28, 2025; secondary since) |   |   |   |   |   |   |   |   |   |   |   |
| Step | Model | Sample | Standard errors and test | n | Difference | SE | df | 95% CI low | 95% CI high | p | In SD units |
| 1 | As published (Table S5): baseline + contacts | Began | Cluster-robust (CR0), z test | 357 | -0.6763 | 0.6246 | ∞ (z) | -1.9004 | 0.5479 | 0.2789 | -0.1539 |
| 2 | REGISTERED MODEL: baseline + stratum | All randomized | Random intercept for center, Kenward-Roger | 372 | -0.225 | 0.4852 | 10.4139 | -1.3003 | 0.8503 | 0.6524 | -0.0512 |
| Registered secondary outcomes at week 8 (no adjustment for multiplicity, as registered) |   |   |   |   |   |   |   |   |   |   |   |
| Step | Model | Sample | Standard errors and test | n | Difference | SE | df | 95% CI low | 95% CI high | p | In SD units |
| 1 | BADS-SF: registered model (baseline PHQ-9 + stratum) | All randomized | Random intercept for center, Kenward-Roger | 400 | 2.0171 | 0.732 | 10.0741 | 0.3878 | 3.6464 | 0.0201 | – |
| 2 | BADS-SF: baseline BADS-SF + stratum instead | All randomized | Random intercept for center, Kenward-Roger | 400 | 1.8981 | 0.7134 | 10.0763 | 0.3101 | 3.486 | 0.0237 | – |
| 3 | Response (≥50% drop), risk difference, same linear model | All randomized | Random intercept for center, Kenward-Roger | 400 | 0.093 | 0.0497 | 10.346 | -0.0171 | 0.2032 | 0.0894 | – |
| Response: 59 of 187 STEADY (31.6%) and 44 of 213 usual care (20.7%). SD units divide by the pooled SD of the outcome among all randomized with a score: 4.54 at week 8, 4.39 at week 20. The authors divide by 4.45 (began sample), hence their d of 0.52. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Samples**

| Who is in each analysis |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts are live formulas on Data. Paper column: manuscript text, Figure 1, Tables 2, 3 and S5. |   |   |   |   |   |   |
| Students | STEADY | Usual care | Total | Paper: STEADY | Paper: usual care | Matches? |
| Enrolled | 246 | 248 | 494 | 246 | 248 | yes |
| Began (STEADY: one session or more; usual care: everyone) | 223 | 248 | 471 | 223 | 248 | yes |
| Did not begin | 23 | 0 | 23 | 23 | 0 | yes |
| Week 8 score, all randomized  → registered week 8 analysis | 187 | 213 | 400 | 187 | 213 | yes |
| Week 8 score and began  → the paper's primary analysis | 176 | 213 | 389 | 176 | 213 | yes |
| Week 8 score, did not begin  → dropped by the paper | 11 | 0 | 11 | 11 | 0 | yes |
| Week 20 score, all randomized  → registered week 20 analysis | 177 | 195 | 372 | 177 | 195 | yes |
| Week 20 score and began  → Table S5 | 162 | 195 | 357 | 162 | 195 | yes |
| Scores at both week 8 and week 20 | 162 | 183 | 345 | – | – | not reported |
| Zero counseling contacts by week 8, all enrolled | 9 | 36 | 45 | – | – | not reported |
| Zero contacts, but in the paper's primary analysis | 0 | 32 | 32 | – | – | not reported |
| The exclusion works in one arm only. A STEADY student who never came to a group is dropped; a usual-care student who never saw anyone stays in. The registration says all enrolled students with a score are analyzed as their center was randomized. |   |   |   |   |   |   |
| Observed means (live) |   |   |   |   |   |   |
| Measure and sample | STEADY | Usual care | Difference |   |   |   |
| PHQ-9 baseline, all enrolled | 15.4593 | 14.5847 | 0.8747 |   |   |   |
| PHQ-9 baseline, with a week 8 score | 14.7754 | 14.5728 | 0.2026 |   |   |   |
| PHQ-9 week 8, all randomized | 10.1444 | 11.1221 | -0.9777 |   |   |   |
| PHQ-9 week 8, began | 9.8182 | 11.1221 | -1.3039 |   |   |   |
| PHQ-9 week 20, all randomized | 9.6045 | 9.8615 | -0.257 |   |   |   |
| PHQ-9 week 20, began | 9.284 | 9.8615 | -0.5776 |   |   |   |
| Expectancy at baseline, all enrolled | 6.3333 | 5.4032 | 0.9301 |   |   |   |

**Sheet: Contacts**

| Why the estimate grew when contacts were added |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Began sample, n = 389, unless stated. This is the analysis the July letter asked for. |   |   |   |   |   |   |
| The arithmetic (exact for OLS) | Value |   |   |   |   |   |
| Difference without contacts (step 2) | -1.3594 |   |   |   |   |   |
| Extra contacts in STEADY by week 8, adjusted for baseline PHQ-9 | 2.7787 |   |   |   |   |   |
| Coefficient for contacts: points HIGHER on the PHQ-9 per extra contact | 0.3386 |   |   |   |   |   |
| Difference with contacts = row 5 − row 6 × row 7 | -2.3002 |   |   |   |   |   |
| Published estimate (Table 3) | -2.3 |   |   |   |   |   |
| The whole of the growth, 0.94 points, is the contact gap times a positive slope. The slope says that students with more contacts were worse at week 8, presumably because students who are struggling seek more appointments. If attention explained the benefit the slope would be negative and the … |   |   |   |   |   |   |
| Contacts are counted after allocation, and STEADY sessions are themselves contacts. Holding them constant removes part of the treatment and compares STEADY students who attended little with usual-care students who sought a lot. Randomization does not balance those two groups. |   |   |   |   |   |   |
| Slope of week 8 PHQ-9 on contacts within each arm (baseline PHQ-9 adjusted, random intercept, Kenward-Roger) |   |   |   |   |   |   |
| Arm and sample | Slope | SE | n | 95% CI low | 95% CI high | p |
| STEADY, began | 0.3552 | 0.1918 | 176 | -0.0233 | 0.7337 | 0.0657 |
| STEADY, all randomized | -0.0313 | 0.1712 | 187 | -0.3691 | 0.3065 | 0.8551 |
| Usual care | 0.3229 | 0.1835 | 213 | -0.0389 | 0.6847 | 0.0799 |
| The positive slope in STEADY appears only once the no-shows, who had few contacts and high scores, are left out. The two choices reinforce each other. |   |   |   |   |   |   |
| Contacts by week 8, began sample (live) |   |   |   |   |   |   |
| Students with this many contacts | STEADY | Usual care |   |   |   |   |
| 0 | 0 | 32 |   |   |   |   |
| 1 | 1 | 33 |   |   |   |   |
| 2 | 10 | 51 |   |   |   |   |
| 3 | 18 | 50 |   |   |   |   |
| 4 | 35 | 26 |   |   |   |   |
| 5 | 38 | 17 |   |   |   |   |
| 6 | 40 | 3 |   |   |   |   |
| 7 | 22 | 1 |   |   |   |   |
| 8 | 6 | 0 |   |   |   |   |
| 9 | 6 | 0 |   |   |   |   |
| Total | 176 | 213 |   |   |   |   |
| Mean contacts | 5.1193 | 2.3427 |   |   |   |   |

**Sheet: Recruitment**

| Recruitment after allocation |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Invited from Table S2; enrolled and means counted live from Data. Centers were to learn their allocation August 22, 2025; enrollment opened September 8. |   |   |   |   |   |   |   |   |   |
| Center | Allocation | Stratum | Invited | Enrolled | Enrolled / invited | Week 8 surveys | Mean baseline PHQ-9 | Mean expectancy | Mean contacts |
| C01 | STEADY | large | 73 | 52 | 0.7123 | 40 | 14.7885 | 6.1923 | 4.7692 |
| C04 | STEADY | small | 50 | 36 | 0.72 | 27 | 14.75 | 6.6667 | 4.5833 |
| C09 | STEADY | small | 58 | 41 | 0.7069 | 33 | 15.3902 | 6.0488 | 4.8293 |
| C11 | STEADY | small | 49 | 33 | 0.6735 | 24 | 15.2727 | 6.9697 | 5.0909 |
| C13 | STEADY | small | 48 | 35 | 0.7292 | 30 | 15.9429 | 6.2 | 4.6857 |
| C14 | STEADY | large | 72 | 49 | 0.6806 | 33 | 16.5306 | 6.1429 | 4.7755 |
| C02 | Usual care | small | 52 | 27 | 0.5192 | 24 | 14.3704 | 5.4815 | 2.0741 |
| C03 | Usual care | large | 83 | 38 | 0.4578 | 36 | 14.7895 | 5.1053 | 2.3421 |
| C06 | Usual care | small | 47 | 24 | 0.5106 | 22 | 13.6667 | 5.5 | 2.5833 |
| C07 | Usual care | large | 81 | 36 | 0.4444 | 28 | 14.8889 | 5.6111 | 2.3889 |
| C08 | Usual care | large | 74 | 33 | 0.4459 | 26 | 14.2121 | 5.7273 | 2.7273 |
| C10 | Usual care | small | 55 | 28 | 0.5091 | 25 | 14.6071 | 5.1786 | 2.3214 |
| C15 | Usual care | small | 51 | 26 | 0.5098 | 21 | 15.5 | 5.2308 | 2.5385 |
| C16 | Usual care | large | 79 | 36 | 0.4557 | 31 | 14.5 | 5.3889 | 2.0833 |
| STEADY | 6 centers |   | 350 | 246 | 0.7029 | 187 | 0.6735 | 0.7292 |   |
| Usual care | 8 centers |   | 522 | 248 | 0.4751 | 213 | 0.4444 | 0.5192 |   |
| Columns H and I in the two total rows give the lowest and highest center uptake. The lowest STEADY center is above the highest usual-care center. Mean center uptake 70.4% and 48.2%, difference 22.2 points (95% CI 18.8 to 25.6, t test on 14 centers, 12 df, p &lt; .001). |   |   |   |   |   |   |   |   |   |
| Baseline differences, STEADY minus usual care, all 494 (mixed model with stratum, random intercept, Kenward-Roger) |   |   |   |   |   |   |   |   |   |
| Variable |   |   | Difference | SE | df | 95% CI low | 95% CI high | p |   |
| PHQ-9 |   |   | 0.9048 | 0.3565 | 10.2223 | 0.1128 | 1.6968 | 0.029 |   |
| Expectancy (1–9) |   |   | 0.921 | 0.1631 | 10.0349 | 0.5576 | 1.2843 | &lt; .001 |   |
| Previous counseling (proportion) |   |   | -0.0998 | 0.0449 | 9.8586 | -0.2001 | 0.0005 | 0.051 |   |
| Antidepressant (proportion) |   |   | -0.0457 | 0.0416 | 9.8586 | -0.1385 | 0.0471 | 0.2975 |   |
| BADS-SF |   |   | -0.6198 | 0.6314 | 9.8586 | -2.0294 | 0.7899 | 0.3498 |   |
| Centers were randomized; students were recruited afterwards by staff who knew the allocation and told students which service was on offer. The pattern fits selective enrollment, not a failed randomization and not chance across 494 students. Adjusting for baseline PHQ-9 deals with the measured part … |   |   |   |   |   |   |   |   |   |
| C05 and C12, both allocated to STEADY and both in the large stratum, withdrew on September 3 and 5, after allocation, for staffing reasons (S2). That leaves 2 STEADY and 4 usual-care centers in the large stratum, which is why the registered stratum term moves the estimate. |   |   |   |   |   |   |   |   |   |

**Sheet: Attrition &amp; week 20**

| Missing outcomes, no-shows and change after week 8 |   |   |   |   |
|---|---|---|---|---|
| Live formulas on Data except the tests. |   |   |   |   |
| Missing outcomes | STEADY | Usual care |   |   |
| Enrolled | 246 | 248 |   |   |
| No week 8 score | 59 | 35 |   |   |
| proportion | 0.2398 | 0.1411 |   |   |
| No week 20 score | 69 | 53 |   |   |
| proportion | 0.2805 | 0.2137 |   |   |
| Mean baseline PHQ-9, week 8 score present | 14.7754 | 14.5728 |   |   |
| Mean baseline PHQ-9, week 8 score missing | 17.6271 | 14.6571 |   |   |
| Loss is heavier in STEADY and, in STEADY only, falls on students who started out more depressed. |   |   |   |   |
| STEADY students | Attended none | Attended one or more |   |   |
| Mean baseline PHQ-9 | 18.0435 | 15.1928 |   |   |
| Mean week 8 PHQ-9 | 15.3636 | 9.8182 |   |   |
| Mean week 20 PHQ-9 | 13.0667 | 9.284 |   |   |
| Change from week 8 to week 20 (students with both scores) |   |   |   |   |
| Group | n | Mean change | t | p |
| STEADY, began: the paper's "maintained" result | 152 | -0.7566 | -2.3204 | 0.0217 |
| Usual care: not reported in the paper | 183 | -1.3115 | -4.0369 | &lt; .001 |
| STEADY, all randomized | 162 | -0.9506 | -2.9893 | 0.0032 |
| Difference in change, all randomized, registered model | 345 | 0.4204 | 0.903 | 0.3872 |
| 95% CI −0.61 to 1.45; positive means usual care improved more. Both arms went on improving, usual care by more, so the gap narrowed. |   |   |   |   |

**Sheet: Robustness**

| Does the registered result depend on the method? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All randomized students; baseline PHQ-9 and stratum adjusted throughout. |   |   |   |   |   |   |   |
| Week 8 |   |   |   |   |   |   |   |
| Method | n | Difference | SE | df | 95% CI low | 95% CI high | p |
| Registered mixed model, Kenward-Roger | 400 | -0.8214 | 0.5663 | 10.572 | -2.074 | 0.4312 | 0.1759 |
| OLS with CR2 standard errors and Satterthwaite (Bell-McCaffrey) df | 400 | -0.8314 | 0.6282 | 8.7195 | -2.2594 | 0.5966 | 0.2193 |
| Center-level analysis: 14 adjusted center means, OLS on condition and stratum | 14 | -0.7963 | 0.5668 | 11 | -2.0438 | 0.4513 | 0.1877 |
| Randomization test: all 1,050 allocations of 2 of 6 large and 4 of 8 small centers | 400 | -0.7977 | – | – | – | – | 0.1819 |
| Multiple imputation with center intercepts, all 494, registered model | 494 | -0.6426 | 0.5415 | 7.9543 | -1.8926 | 0.6073 | 0.2695 |
| Week 20 |   |   |   |   |   |   |   |
| Method | n | Difference | SE | df | 95% CI low | 95% CI high | p |
| Registered mixed model, Kenward-Roger | 372 | -0.225 | 0.4852 | 10.4139 | -1.3003 | 0.8503 | 0.6524 |
| OLS with CR2 standard errors and Satterthwaite (Bell-McCaffrey) df | 372 | -0.2378 | 0.4781 | 8.7549 | -1.3241 | 0.8484 | 0.6311 |
| Center-level analysis: 14 adjusted center means, OLS on condition and stratum | 14 | -0.1516 | 0.4659 | 11 | -1.1769 | 0.8738 | 0.751 |
| Randomization test: all 1,050 allocations of 2 of 6 large and 4 of 8 small centers | 372 | -0.1504 | – | – | – | – | 0.7467 |
| Multiple imputation with center intercepts, all 494, registered model | 494 | -0.2214 | 0.4994 | 7.5211 | -1.3858 | 0.943 | 0.6699 |
| Imputation: 100 imputations by Gibbs sampling (500 burn-in, 20 sweeps apart) from normal models with random center intercepts, week 8 and week 20 scores imputed in turn from each other and from condition, baseline PHQ-9, stratum, attendance at any session, baseline BADS-SF, medication, previous … |   |   |   |   |   |   |   |
| False-positive rate with these centers and no true effect |   |   |   |   |   |   |   |
| Simulated intraclass correlation | Runs | CR0, z test, baseline only | CR0, z test, + stratum | Registered (K-R) |   |   |   |
| .03 | 4000 | 0.0998 | 0.1192 | 0.0413 |   |   |   |
| .05 | 4000 | 0.099 | 0.1187 | 0.0447 |   |   |   |
| Should be 5%. The authors' standard errors reject about twice as often as they should with 14 centers. Simulated standard errors of these rates are about half a point or less. |   |   |   |   |   |   |   |
| Leave one center out, registered model |   |   |   |   |   |   |   |
| Center left out | n wk 8 | Difference | 95% CI low | 95% CI high | n wk 20 | Difference | p wk 8 |
| C01 (STEADY) | 360 | -1.1074 | -2.4856 | 0.2709 | 337 | -0.294 | 0.1036 |
| C02 (usual care) | 376 | -1.0593 | -2.3337 | 0.215 | 350 | -0.2999 | 0.0935 |
| C03 (usual care) | 364 | -0.6964 | -2.0104 | 0.6177 | 338 | 0.0177 | 0.2639 |
| C04 (STEADY) | 373 | -0.6915 | -2.0375 | 0.6546 | 345 | -0.2446 | 0.2769 |
| C06 (usual care) | 378 | -0.9824 | -2.3088 | 0.3439 | 352 | -0.2641 | 0.1294 |
| C07 (usual care) | 372 | -0.7506 | -2.0946 | 0.5934 | 344 | -0.1687 | 0.2409 |
| C08 (usual care) | 374 | -0.8389 | -2.191 | 0.5131 | 350 | -0.2594 | 0.1962 |
| C09 (STEADY) | 367 | -0.9921 | -2.3199 | 0.3358 | 339 | -0.3413 | 0.1259 |
| C10 (usual care) | 375 | -0.6592 | -1.9918 | 0.6733 | 350 | -0.4006 | 0.2954 |
| C11 (STEADY) | 376 | -1.0259 | -2.2985 | 0.2466 | 352 | -0.3269 | 0.102 |
| C13 (STEADY) | 370 | -0.6743 | -2.0156 | 0.6669 | 344 | -0.0552 | 0.2866 |
| C14 (STEADY) | 367 | -0.3883 | -1.6012 | 0.8245 | 338 | 0.0259 | 0.4874 |
| C15 (usual care) | 379 | -0.7083 | -2.0624 | 0.6459 | 353 | -0.0583 | 0.2701 |
| C16 (usual care) | 369 | -0.9068 | -2.2384 | 0.4247 | 344 | -0.4244 | 0.1594 |
| The week 8 interval includes zero whichever center is dropped. |   |   |   |   |   |   |   |

**Sheet: Reproduced**

| The authors' figures, rerun from their data |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Their samples, covariates and standard errors. Matches if every figure agrees at two decimals. |   |   |   |   |   |   |   |   |
| Figure | n | Published | CI low | CI high | Rerun | CI low | CI high | Matches? |
| Original submission, week 8 (response letter) | 389 | -1.36 | -2.22 | -0.5 | -1.3594 | -2.2153 | -0.5036 | yes |
| Table 3, STEADY | 389 | -2.3 | -3.65 | -0.95 | -2.3002 | -3.6543 | -0.9461 | yes |
| Table 3, contacts | 389 | 0.34 | 0.08 | 0.6 | 0.3386 | 0.081 | 0.5962 | yes |
| Table S4, without baseline PHQ-9 | 389 | -2.18 | -3.71 | -0.65 | -2.1771 | -3.7081 | -0.6461 | yes |
| Table S4, added covariates | 389 | -2.27 | -3.57 | -0.97 | -2.2702 | -3.5708 | -0.9697 | yes |
| Table S4, multiple imputation (random; new generator) | 471 | -2.26 | -3.56 | -0.95 | -2.3205 | -3.5778 | -1.0632 | close |
| Table S5, week 20 | 357 | -0.68 | -1.9 | 0.55 | -0.6763 | -1.9004 | 0.5479 | yes |
| Table 4, path a | 389 | 3.27 | 1.86 | 4.68 | 3.2687 | 1.8555 | 4.6819 | yes |
| Table 4, path b | 389 | -0.38 | -0.43 | -0.33 | -0.3764 | -0.4263 | -0.3264 | yes |
| Table 4, direct effect | 389 | -1.08 | -2.05 | -0.1 | -1.0757 | -2.0505 | -0.101 | yes |
| Response 59/176 and 44/213, the within-STEADY change of −0.76 (t = −2.32, 151 df) and the means in Table 2 also reproduce. The bootstrap interval for the indirect effect was not rerun. |   |   |   |   |   |   |   |   |

**Sheet: Live check wk 8**

| Week 8: registered model recomputed in the sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Generalized least squares by quasi-demeaning: subtract theta × the center mean from every column, then LINEST. Change the green cell to see the estimate move (0 gives ordinary OLS). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variance ratio (center / residual), REML, from the script |   |   |   |   | 0.024 |   |   |   |   |   |   |   |   |   |   |
| Registered model |   |   |   |   | Excel | Script | Agrees? |   |   |   |   | Center | n | theta | Mean PHQ-9 |
| Students |   |   |   |   | 400 | 400 | yes |   |   |   |   | C01 | 40 | 0.2858 | 11.525 |
| Difference, STEADY − usual care |   |   |   |   | -0.8214 | -0.8214 | yes |   |   |   |   | C02 | 24 | 0.2035 | 8.9167 |
| SE before the Kenward-Roger correction |   |   |   |   | 0.5651 | 0.5651 | yes |   |   |   |   | C03 | 36 | 0.2677 | 12.5833 |
| Residual variance |   |   |   |   | 18.0247 | 18.0247 | yes |   |   |   |   | C04 | 27 | 0.2211 | 8.4815 |
| Kenward-Roger SE (from the script; valid only at the REML ratio) |   |   |   |   | 0.5663 |   |   |   |   |   |   | C06 | 22 | 0.1911 | 9.0455 |
| Kenward-Roger df (from the script) |   |   |   |   | 10.572 |   |   |   |   |   |   | C07 | 28 | 0.2267 | 12.3929 |
| t |   |   |   |   | -1.4505 | -1.4505 | yes |   |   |   |   | C08 | 26 | 0.2154 | 11.1923 |
| p, two-sided (Beta distribution, because T.DIST truncates df) |   |   |   |   | 0.1759 | 0.1759 | yes |   |   |   |   | C09 | 33 | 0.2531 | 10.6364 |
| 95% CI low |   |   |   |   | -2.074 | -2.074 | yes |   |   |   |   | C10 | 25 | 0.2095 | 11.36 |
| 95% CI high |   |   |   |   | 0.4312 | 0.4312 | yes |   |   |   |   | C11 | 24 | 0.2035 | 10.9583 |
|   |   |   |   |   |   |   |   |   |   |   |   | C13 | 30 | 0.2376 | 9.1333 |
| Point estimates by LINEST on the rows below |   |   |   |   |   |   |   |   |   |   |   | C14 | 33 | 0.2531 | 9.6667 |
| Step 1, as published: baseline + contacts, began (first 389 rows) |   |   |   |   | -2.3002 | -2.3002 | yes |   |   |   |   | C15 | 21 | 0.1847 | 11.4762 |
| Step 2: baseline, began |   |   |   |   | -1.3594 | -1.3594 | yes |   |   |   |   | C16 | 31 | 0.2429 | 10.9677 |
| Step 3: baseline, all randomized |   |   |   |   | -1.0687 | -1.0687 | yes |   |   |   |   |   |   |   |   |
| Step 4: baseline + stratum, all randomized |   |   |   |   | -0.8314 | -0.8314 | yes |   |   |   |   |   |   |   |   |
|   |   | Values from Data |   |   |   |   | Quasi-demeaned columns used by LINEST |   |   |   |   |   |   |   |   |
| sid | center | phq\_total\_8 | contacts\_wk8 | T | phq\_total\_b | large | PHQ-9 \* | const \* | T \* | baseline \* | large \* |   |   |   |   |
| C01-001 | C01 | 7 | 2 | 1 | 17 | 1 | 3.7057 | 0.7142 | 0.7142 | 12.8983 | 0.7142 |   |   |   |   |
| C01-003 | C01 | 10 | 4 | 1 | 11 | 1 | 6.7057 | 0.7142 | 0.7142 | 6.8983 | 0.7142 |   |   |   |   |
| C01-005 | C01 | 7 | 7 | 1 | 15 | 1 | 3.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-006 | C01 | 5 | 7 | 1 | 17 | 1 | 1.7057 | 0.7142 | 0.7142 | 12.8983 | 0.7142 |   |   |   |   |
| C01-007 | C01 | 16 | 3 | 1 | 14 | 1 | 12.7057 | 0.7142 | 0.7142 | 9.8983 | 0.7142 |   |   |   |   |
| C01-008 | C01 | 13 | 9 | 1 | 15 | 1 | 9.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-009 | C01 | 11 | 1 | 1 | 15 | 1 | 7.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-010 | C01 | 17 | 7 | 1 | 12 | 1 | 13.7057 | 0.7142 | 0.7142 | 7.8983 | 0.7142 |   |   |   |   |
| C01-011 | C01 | 9 | 6 | 1 | 14 | 1 | 5.7057 | 0.7142 | 0.7142 | 9.8983 | 0.7142 |   |   |   |   |
| C01-012 | C01 | 15 | 5 | 1 | 17 | 1 | 11.7057 | 0.7142 | 0.7142 | 12.8983 | 0.7142 |   |   |   |   |
| C01-013 | C01 | 19 | 9 | 1 | 13 | 1 | 15.7057 | 0.7142 | 0.7142 | 8.8983 | 0.7142 |   |   |   |   |
| C01-015 | C01 | 9 | 5 | 1 | 17 | 1 | 5.7057 | 0.7142 | 0.7142 | 12.8983 | 0.7142 |   |   |   |   |
| C01-016 | C01 | 9 | 4 | 1 | 21 | 1 | 5.7057 | 0.7142 | 0.7142 | 16.8983 | 0.7142 |   |   |   |   |
| C01-017 | C01 | 12 | 4 | 1 | 13 | 1 | 8.7057 | 0.7142 | 0.7142 | 8.8983 | 0.7142 |   |   |   |   |
| C01-020 | C01 | 4 | 4 | 1 | 11 | 1 | 0.7057 | 0.7142 | 0.7142 | 6.8983 | 0.7142 |   |   |   |   |
| C01-021 | C01 | 10 | 5 | 1 | 10 | 1 | 6.7057 | 0.7142 | 0.7142 | 5.8983 | 0.7142 |   |   |   |   |
| C01-022 | C01 | 14 | 2 | 1 | 15 | 1 | 10.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-023 | C01 | 19 | 6 | 1 | 17 | 1 | 15.7057 | 0.7142 | 0.7142 | 12.8983 | 0.7142 |   |   |   |   |
| C01-024 | C01 | 6 | 4 | 1 | 12 | 1 | 2.7057 | 0.7142 | 0.7142 | 7.8983 | 0.7142 |   |   |   |   |
| C01-025 | C01 | 19 | 9 | 1 | 12 | 1 | 15.7057 | 0.7142 | 0.7142 | 7.8983 | 0.7142 |   |   |   |   |
| C01-026 | C01 | 6 | 6 | 1 | 17 | 1 | 2.7057 | 0.7142 | 0.7142 | 12.8983 | 0.7142 |   |   |   |   |
| C01-027 | C01 | 7 | 4 | 1 | 12 | 1 | 3.7057 | 0.7142 | 0.7142 | 7.8983 | 0.7142 |   |   |   |   |
| C01-028 | C01 | 12 | 6 | 1 | 11 | 1 | 8.7057 | 0.7142 | 0.7142 | 6.8983 | 0.7142 |   |   |   |   |
| C01-029 | C01 | 14 | 7 | 1 | 16 | 1 | 10.7057 | 0.7142 | 0.7142 | 11.8983 | 0.7142 |   |   |   |   |
| C01-030 | C01 | 12 | 2 | 1 | 15 | 1 | 8.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-031 | C01 | 5 | 3 | 1 | 16 | 1 | 1.7057 | 0.7142 | 0.7142 | 11.8983 | 0.7142 |   |   |   |   |
| C01-032 | C01 | 14 | 5 | 1 | 18 | 1 | 10.7057 | 0.7142 | 0.7142 | 13.8983 | 0.7142 |   |   |   |   |
| C01-034 | C01 | 15 | 7 | 1 | 16 | 1 | 11.7057 | 0.7142 | 0.7142 | 11.8983 | 0.7142 |   |   |   |   |
| C01-037 | C01 | 8 | 6 | 1 | 18 | 1 | 4.7057 | 0.7142 | 0.7142 | 13.8983 | 0.7142 |   |   |   |   |
| C01-038 | C01 | 11 | 6 | 1 | 12 | 1 | 7.7057 | 0.7142 | 0.7142 | 7.8983 | 0.7142 |   |   |   |   |
| C01-040 | C01 | 10 | 4 | 1 | 14 | 1 | 6.7057 | 0.7142 | 0.7142 | 9.8983 | 0.7142 |   |   |   |   |
| C01-041 | C01 | 12 | 6 | 1 | 12 | 1 | 8.7057 | 0.7142 | 0.7142 | 7.8983 | 0.7142 |   |   |   |   |
| C01-042 | C01 | 13 | 5 | 1 | 15 | 1 | 9.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-045 | C01 | 9 | 3 | 1 | 15 | 1 | 5.7057 | 0.7142 | 0.7142 | 10.8983 | 0.7142 |   |   |   |   |
| C01-047 | C01 | 14 | 5 | 1 | 16 | 1 | 10.7057 | 0.7142 | 0.7142 | 11.8983 | 0.7142 |   |   |   |   |
| C01-049 | C01 | 13 | 6 | 1 | 14 | 1 | 9.7057 | 0.7142 | 0.7142 | 9.8983 | 0.7142 |   |   |   |   |
| C01-050 | C01 | 12 | 6 | 1 | 13 | 1 | 8.7057 | 0.7142 | 0.7142 | 8.8983 | 0.7142 |   |   |   |   |
| C01-051 | C01 | 12 | 5 | 1 | 13 | 1 | 8.7057 | 0.7142 | 0.7142 | 8.8983 | 0.7142 |   |   |   |   |

… (362 more rows and more columns in the original file)

**Sheet: Live check wk 20**

| Week 20: registered model recomputed in the sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Generalized least squares by quasi-demeaning: subtract theta × the center mean from every column, then LINEST. Change the green cell to see the estimate move (0 gives ordinary OLS). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variance ratio (center / residual), REML, from the script |   |   |   |   | 0.0059 |   |   |   |   |   |   |   |   |   |   |
| Registered model |   |   |   |   | Excel | Script | Agrees? |   |   |   |   | Center | n | theta | Mean PHQ-9 |
| Students |   |   |   |   | 372 | 372 | yes |   |   |   |   | C01 | 35 | 0.0902 | 10.4571 |
| Difference, STEADY − usual care |   |   |   |   | -0.225 | -0.225 | yes |   |   |   |   | C02 | 22 | 0.0596 | 8.6364 |
| SE before the Kenward-Roger correction |   |   |   |   | 0.4828 | 0.4828 | yes |   |   |   |   | C03 | 34 | 0.088 | 11.8529 |
| Residual variance |   |   |   |   | 17.7642 | 17.7642 | yes |   |   |   |   | C04 | 27 | 0.0718 | 9.0741 |
| Kenward-Roger SE (from the script; valid only at the REML ratio) |   |   |   |   | 0.4852 |   |   |   |   |   |   | C06 | 20 | 0.0547 | 8.45 |
| Kenward-Roger df (from the script) |   |   |   |   | 10.4139 |   |   |   |   |   |   | C07 | 28 | 0.0741 | 10.7857 |
| t |   |   |   |   | -0.4637 | -0.4637 | yes |   |   |   |   | C08 | 22 | 0.0596 | 9.8636 |
| p, two-sided (Beta distribution, because T.DIST truncates df) |   |   |   |   | 0.6524 | 0.6524 | yes |   |   |   |   | C09 | 33 | 0.0857 | 9.7576 |
| 95% CI low |   |   |   |   | -1.3003 | -1.3003 | yes |   |   |   |   | C10 | 22 | 0.0596 | 8.1818 |
| 95% CI high |   |   |   |   | 0.8503 | 0.8503 | yes |   |   |   |   | C11 | 20 | 0.0547 | 9.75 |
|   |   |   |   |   |   |   |   |   |   |   |   | C13 | 28 | 0.0741 | 8.3929 |
| Point estimates by LINEST on the rows below |   |   |   |   |   |   |   |   |   |   |   | C14 | 34 | 0.088 | 9.9118 |
| Step 1, as published: baseline + contacts, began (first 357 rows) |   |   |   |   | -0.6763 | -0.6763 | yes |   |   |   |   | C15 | 19 | 0.0521 | 10.5789 |
| Step 2: baseline, began |   |   |   |   | -0.6838 | -0.6838 | yes |   |   |   |   | C16 | 28 | 0.0741 | 9.3214 |
| Step 3: baseline, all randomized |   |   |   |   | -0.483 | -0.483 | yes |   |   |   |   |   |   |   |   |
| Step 4: baseline + stratum, all randomized |   |   |   |   | -0.2378 | -0.2378 | yes |   |   |   |   |   |   |   |   |
|   |   | Values from Data |   |   |   |   | Quasi-demeaned columns used by LINEST |   |   |   |   |   |   |   |   |
| sid | center | phq\_total\_20 | contacts\_wk8 | T | phq\_total\_b | large | PHQ-9 \* | const \* | T \* | baseline \* | large \* |   |   |   |   |
| C01-001 | C01 | 8 | 2 | 1 | 17 | 1 | 7.0563 | 0.9098 | 0.9098 | 15.6566 | 0.9098 |   |   |   |   |
| C01-003 | C01 | 15 | 4 | 1 | 11 | 1 | 14.0563 | 0.9098 | 0.9098 | 9.6566 | 0.9098 |   |   |   |   |
| C01-005 | C01 | 6 | 7 | 1 | 15 | 1 | 5.0563 | 0.9098 | 0.9098 | 13.6566 | 0.9098 |   |   |   |   |
| C01-006 | C01 | 10 | 7 | 1 | 17 | 1 | 9.0563 | 0.9098 | 0.9098 | 15.6566 | 0.9098 |   |   |   |   |
| C01-007 | C01 | 16 | 3 | 1 | 14 | 1 | 15.0563 | 0.9098 | 0.9098 | 12.6566 | 0.9098 |   |   |   |   |
| C01-008 | C01 | 8 | 9 | 1 | 15 | 1 | 7.0563 | 0.9098 | 0.9098 | 13.6566 | 0.9098 |   |   |   |   |
| C01-009 | C01 | 11 | 1 | 1 | 15 | 1 | 10.0563 | 0.9098 | 0.9098 | 13.6566 | 0.9098 |   |   |   |   |
| C01-010 | C01 | 7 | 7 | 1 | 12 | 1 | 6.0563 | 0.9098 | 0.9098 | 10.6566 | 0.9098 |   |   |   |   |
| C01-013 | C01 | 9 | 9 | 1 | 13 | 1 | 8.0563 | 0.9098 | 0.9098 | 11.6566 | 0.9098 |   |   |   |   |
| C01-015 | C01 | 11 | 5 | 1 | 17 | 1 | 10.0563 | 0.9098 | 0.9098 | 15.6566 | 0.9098 |   |   |   |   |
| C01-016 | C01 | 13 | 4 | 1 | 21 | 1 | 12.0563 | 0.9098 | 0.9098 | 19.6566 | 0.9098 |   |   |   |   |
| C01-017 | C01 | 13 | 4 | 1 | 13 | 1 | 12.0563 | 0.9098 | 0.9098 | 11.6566 | 0.9098 |   |   |   |   |
| C01-020 | C01 | 3 | 4 | 1 | 11 | 1 | 2.0563 | 0.9098 | 0.9098 | 9.6566 | 0.9098 |   |   |   |   |
| C01-022 | C01 | 9 | 2 | 1 | 15 | 1 | 8.0563 | 0.9098 | 0.9098 | 13.6566 | 0.9098 |   |   |   |   |
| C01-023 | C01 | 17 | 6 | 1 | 17 | 1 | 16.0563 | 0.9098 | 0.9098 | 15.6566 | 0.9098 |   |   |   |   |
| C01-026 | C01 | 10 | 6 | 1 | 17 | 1 | 9.0563 | 0.9098 | 0.9098 | 15.6566 | 0.9098 |   |   |   |   |
| C01-027 | C01 | 8 | 4 | 1 | 12 | 1 | 7.0563 | 0.9098 | 0.9098 | 10.6566 | 0.9098 |   |   |   |   |
| C01-028 | C01 | 9 | 6 | 1 | 11 | 1 | 8.0563 | 0.9098 | 0.9098 | 9.6566 | 0.9098 |   |   |   |   |
| C01-029 | C01 | 11 | 7 | 1 | 16 | 1 | 10.0563 | 0.9098 | 0.9098 | 14.6566 | 0.9098 |   |   |   |   |
| C01-031 | C01 | 5 | 3 | 1 | 16 | 1 | 4.0563 | 0.9098 | 0.9098 | 14.6566 | 0.9098 |   |   |   |   |
| C01-032 | C01 | 9 | 5 | 1 | 18 | 1 | 8.0563 | 0.9098 | 0.9098 | 16.6566 | 0.9098 |   |   |   |   |
| C01-034 | C01 | 12 | 7 | 1 | 16 | 1 | 11.0563 | 0.9098 | 0.9098 | 14.6566 | 0.9098 |   |   |   |   |
| C01-035 | C01 | 11 | 5 | 1 | 14 | 1 | 10.0563 | 0.9098 | 0.9098 | 12.6566 | 0.9098 |   |   |   |   |
| C01-037 | C01 | 9 | 6 | 1 | 18 | 1 | 8.0563 | 0.9098 | 0.9098 | 16.6566 | 0.9098 |   |   |   |   |
| C01-038 | C01 | 9 | 6 | 1 | 12 | 1 | 8.0563 | 0.9098 | 0.9098 | 10.6566 | 0.9098 |   |   |   |   |
| C01-040 | C01 | 12 | 4 | 1 | 14 | 1 | 11.0563 | 0.9098 | 0.9098 | 12.6566 | 0.9098 |   |   |   |   |
| C01-041 | C01 | 7 | 6 | 1 | 12 | 1 | 6.0563 | 0.9098 | 0.9098 | 10.6566 | 0.9098 |   |   |   |   |
| C01-042 | C01 | 9 | 5 | 1 | 15 | 1 | 8.0563 | 0.9098 | 0.9098 | 13.6566 | 0.9098 |   |   |   |   |
| C01-045 | C01 | 2 | 3 | 1 | 15 | 1 | 1.0563 | 0.9098 | 0.9098 | 13.6566 | 0.9098 |   |   |   |   |
| C01-047 | C01 | 11 | 5 | 1 | 16 | 1 | 10.0563 | 0.9098 | 0.9098 | 14.6566 | 0.9098 |   |   |   |   |
| C01-049 | C01 | 16 | 6 | 1 | 14 | 1 | 15.0563 | 0.9098 | 0.9098 | 12.6566 | 0.9098 |   |   |   |   |
| C01-051 | C01 | 14 | 5 | 1 | 13 | 1 | 13.0563 | 0.9098 | 0.9098 | 11.6566 | 0.9098 |   |   |   |   |
| C01-052 | C01 | 14 | 7 | 1 | 11 | 1 | 13.0563 | 0.9098 | 0.9098 | 9.6566 | 0.9098 |   |   |   |   |
| C02-001 | C02 | 5 | 2 | 0 | 12 | 0 | 4.4848 | 0.9404 | 0 | 11.1188 | 0 |   |   |   |   |
| C02-002 | C02 | 4 | 0 | 0 | 12 | 0 | 3.4848 | 0.9404 | 0 | 11.1188 | 0 |   |   |   |   |
| C02-003 | C02 | 7 | 1 | 0 | 14 | 0 | 6.4848 | 0.9404 | 0 | 13.1188 | 0 |   |   |   |   |
| C02-004 | C02 | 19 | 3 | 0 | 15 | 0 | 18.4848 | 0.9404 | 0 | 14.1188 | 0 |   |   |   |   |
| C02-005 | C02 | 7 | 2 | 0 | 14 | 0 | 6.4848 | 0.9404 | 0 | 13.1188 | 0 |   |   |   |   |

… (334 more rows and more columns in the original file)

**Sheet: Data**

| Student-level data used here |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values as supplied by the authors. T (1 = STEADY) and large (1 = 15,000 or more) are recoded from arm and stratum. Confidential to the editorial process. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| sid | center | arm | stratum | T | large | began | steady\_sessions | contacts\_wk8 | expectancy\_b | phq\_total\_b | bads\_b | phq\_total\_8 | bads\_8 | phq\_total\_20 |
| C01-001 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 2 | 6 | 17 | 23 | 7 | 34 | 8 |
| C01-002 | C01 | STEADY | large | 1 | 1 | 0 | 0 | 2 | 6 | 26 | 23 |   |   | 17 |
| C01-003 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 4 | 7 | 11 | 23 | 10 | 25 | 15 |
| C01-004 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 9 | 19 | 28 |   |   |   |
| C01-005 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 7 | 15 | 34 | 7 | 37 | 6 |
| C01-006 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 8 | 17 | 25 | 5 | 34 | 10 |
| C01-007 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 3 | 4 | 14 | 27 | 16 | 16 | 16 |
| C01-008 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 9 | 9 | 15 | 23 | 13 | 37 | 8 |
| C01-009 | C01 | STEADY | large | 1 | 1 | 1 | 1 | 1 | 5 | 15 | 31 | 11 | 29 | 11 |
| C01-010 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 9 | 12 | 19 | 17 | 18 | 7 |
| C01-011 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 6 | 5 | 14 | 29 | 9 | 37 |   |
| C01-012 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 5 | 8 | 17 | 24 | 15 | 19 |   |
| C01-013 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 9 | 8 | 13 | 23 | 19 | 26 | 9 |
| C01-014 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 3 | 5 | 13 | 16 |   |   |   |
| C01-015 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 5 | 3 | 17 | 28 | 9 | 29 | 11 |
| C01-016 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 4 | 6 | 21 | 21 | 9 | 33 | 13 |
| C01-017 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 4 | 4 | 13 | 19 | 12 | 23 | 13 |
| C01-018 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 5 | 6 | 24 | 23 |   |   |   |
| C01-019 | C01 | STEADY | large | 1 | 1 | 1 | 1 | 3 | 4 | 12 | 29 |   |   |   |
| C01-020 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 4 | 6 | 11 | 35 | 4 | 50 | 3 |
| C01-021 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 5 | 4 | 10 | 18 | 10 | 36 |   |
| C01-022 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 2 | 8 | 15 | 44 | 14 | 35 | 9 |
| C01-023 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 6 | 4 | 17 | 26 | 19 | 25 | 17 |
| C01-024 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 4 | 4 | 12 | 32 | 6 | 41 |   |
| C01-025 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 9 | 9 | 12 | 38 | 19 | 40 |   |
| C01-026 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 6 | 8 | 17 | 22 | 6 | 33 | 10 |
| C01-027 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 4 | 6 | 12 | 30 | 7 | 37 | 8 |
| C01-028 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 6 | 8 | 11 | 25 | 12 | 41 | 9 |
| C01-029 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 7 | 16 | 26 | 14 | 28 | 11 |
| C01-030 | C01 | STEADY | large | 1 | 1 | 1 | 1 | 2 | 6 | 15 | 35 | 12 | 28 |   |
| C01-031 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 3 | 7 | 16 | 29 | 5 | 37 | 5 |
| C01-032 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 5 | 4 | 18 | 29 | 14 | 28 | 9 |
| C01-033 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 4 | 8 | 12 | 23 |   |   |   |
| C01-034 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 4 | 16 | 26 | 15 | 27 | 12 |
| C01-035 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 5 | 6 | 14 | 31 |   |   | 11 |
| C01-036 | C01 | STEADY | large | 1 | 1 | 0 | 0 | 2 | 7 | 12 | 20 | 17 | 29 | 15 |
| C01-037 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 6 | 8 | 18 | 39 | 8 | 44 | 9 |
| C01-038 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 6 | 5 | 12 | 34 | 11 | 38 | 9 |
| C01-039 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 4 | 8 | 12 | 31 |   |   |   |
| C01-040 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 4 | 8 | 14 | 26 | 10 | 41 | 12 |
| C01-041 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 6 | 4 | 12 | 31 | 12 | 25 | 7 |
| C01-042 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 5 | 7 | 15 | 26 | 13 | 30 | 9 |
| C01-043 | C01 | STEADY | large | 1 | 1 | 0 | 0 | 0 | 4 | 19 | 30 |   |   |   |
| C01-044 | C01 | STEADY | large | 1 | 1 | 1 | 2 | 4 | 7 | 11 | 34 |   |   |   |
| C01-045 | C01 | STEADY | large | 1 | 1 | 1 | 3 | 3 | 6 | 15 | 16 | 9 | 26 | 2 |
| C01-046 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 5 | 6 | 13 | 30 |   |   |   |
| C01-047 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 5 | 4 | 16 | 19 | 14 | 30 | 11 |
| C01-048 | C01 | STEADY | large | 1 | 1 | 1 | 1 | 2 | 8 | 20 | 21 |   |   |   |
| C01-049 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 6 | 6 | 14 | 29 | 13 | 22 | 16 |
| C01-050 | C01 | STEADY | large | 1 | 1 | 1 | 4 | 6 | 4 | 13 | 24 | 12 | 34 |   |
| C01-051 | C01 | STEADY | large | 1 | 1 | 1 | 5 | 5 | 6 | 13 | 32 | 12 | 37 | 14 |
| C01-052 | C01 | STEADY | large | 1 | 1 | 1 | 6 | 7 | 6 | 11 | 29 | 14 | 25 | 14 |
| C02-001 | C02 | UC | small | 0 | 0 | 1 |   | 2 | 6 | 12 | 38 | 2 | 37 | 5 |
| C02-002 | C02 | UC | small | 0 | 0 | 1 |   | 0 | 7 | 12 | 22 | 2 | 32 | 4 |
| C02-003 | C02 | UC | small | 0 | 0 | 1 |   | 1 | 4 | 14 | 17 | 11 | 28 | 7 |
| C02-004 | C02 | UC | small | 0 | 0 | 1 |   | 3 | 9 | 15 | 19 | 17 | 21 | 19 |
| C02-005 | C02 | UC | small | 0 | 0 | 1 |   | 2 | 5 | 14 | 32 |   |   | 7 |

… (437 more rows in the original file)

**Sheet: Python code**

- Script as run
- Copy column A from row 4 into a .py file. python steady\_reanalysis.py STEADY\_student\_level\_data.csv results.json  (about one minute)
- """STEADY trial (CBHR-2026-0417.R1): reanalysis for the adjudicating review.
- Usage: python steady\_reanalysis.py STEADY\_student\_level\_data.csv results.json
- Needs numpy, scipy, pandas. Seeds are fixed. The simulation takes about a minute.
- T = 1 for STEADY, 0 for usual care. large = 1 for campuses of 15,000 or more."""
- import sys, json, itertools, platform
- import numpy as np, pandas as pd, scipy
- from scipy import stats, optimize
- # ---------------------------------------------------------------- estimators
- def design(d, cols):
- return np.column\_stack(\[np.ones(len(d))\] + \[d\[c\].astype(float).values for c in cols\])
- def lmm\_kr(y, X, g):
- """Random intercept for g, REML, Kenward-Roger (1997) SE and df for each coefficient."""
- y, X, g = np.asarray(y, float), np.asarray(X, float), np.asarray(g)
- n, p = X.shape
- u, gi = np.unique(g, return\_inverse=True)
- Z = np.eye(len(u))\[gi\]; nj = Z.sum(0)
- XX, Xy, yy = X.T @ X, X.T @ y, y @ y
- ZX, Zy = Z.T @ X, Z.T @ y
- def prof(t):                                  # t = var(center) / var(residual)
- w = t / (1 + t \* nj)
- A = XX - ZX.T @ (w\[:, None\] \* ZX); c = Xy - ZX.T @ (w \* Zy)
- b = np.linalg.solve(A, c); s2 = (yy - np.sum(w \* Zy\*\*2) - b @ c) / (n - p)
- return .5 \* ((n - p) \* np.log(s2) + np.log(1 + t \* nj).sum() + np.linalg.slogdet(A)\[1\]), b, s2
- r = optimize.minimize\_scalar(lambda t: prof(t)\[0\], bounds=(0, 3), method='bounded', options=dict(xatol=1e-10))
- t = r.x if r.fun &lt; prof(0.)\[0\] else 0.
- \_, b, s2 = prof(t)
- Vi = (np.eye(n) - Z @ np.diag(t / (1 + t \* nj)) @ Z.T) / s2
- Phi = np.linalg.inv(X.T @ Vi @ X)
- VG = \[(Vi @ Z) @ Z.T, Vi\]                     # V^-1 G for the two variance components
- VX = Vi @ X
- P = \[-(X.T @ a @ VX) for a in VG\]
- Q = \[\[X.T @ VG\[i\] @ VG\[j\] @ VX for j in (0, 1)\] for i in (0, 1)\]
- I = np.array(\[\[np.sum(VG\[i\] \* VG\[j\].T) - 2 \* np.trace(Phi @ Q\[i\]\[j\]) + np.trace(Phi @ P\[i\] @ Phi @ P\[j\])
- for j in (0, 1)\] for i in (0, 1)\])
- W = 2 \* np.linalg.inv(I)
- U = sum(W\[i, j\] \* (Q\[i\]\[j\] - P\[i\] @ Phi @ P\[j\]) for i in (0, 1) for j in (0, 1))
- se = np.sqrt(np.diag(Phi + 2 \* Phi @ U @ Phi)); df = np.empty(p)
- for k in range(p):
- a = \[(Phi @ P\[i\] @ Phi)\[k, k\] / Phi\[k, k\] for i in (0, 1)\]
- df\[k\] = 2 / sum(W\[i, j\] \* a\[i\] \* a\[j\] for i in (0, 1) for j in (0, 1))
- q = stats.t.ppf(.975, df)
- return dict(b=b, se=se, df=df, p=2 \* stats.t.sf(abs(b / se), df), lo=b - q \* se, hi=b + q \* se, n=n,
- se\_unadj=np.sqrt(np.diag(Phi)), var\_center=t \* s2, var\_resid=s2, ratio=t, icc=t / (1 + t))
- def ols\_robust(y, X, g, kind='CR0', k=1):
- """CR0 with z tests (the authors' method) or CR2 with Bell-McCaffrey df for coefficient k."""
- y, X, g = np.asarray(y, float), np.asarray(X, float), np.asarray(g)
- n, p = X.shape; B = np.linalg.inv(X.T @ X); b = B @ X.T @ y; e = y - X @ b; H = X @ B @ X.T
- M = np.zeros((p, p)); G = \[\]
- for c in np.unique(g):
- i = np.where(g == c)\[0\]; A = np.eye(len(i))
- if kind == 'CR2':
- w, v = np.linalg.eigh(A - H\[np.ix\_(i, i)\]); A = v @ np.diag(w\*\*-.5) @ v.T
- G.append((np.eye(n)\[i\] - H\[i\]).T @ A @ X\[i\] @ B\[:, k\])
- s = X\[i\].T @ A @ e\[i\]; M += np.outer(s, s)
- se = np.sqrt(np.diag(B @ M @ B)); df = np.inf; q = stats.norm.ppf(.975)
- if kind == 'CR2':
- GG = np.array(G) @ np.array(G).T; df = np.trace(GG)\*\*2 / np.sum(GG \* GG); q = stats.t.ppf(.975, df)
- return dict(b=b, se=se, df=np.full(p, df), p=2 \* stats.t.sf(abs(b / se), df), lo=b - q \* se, hi=b + q \* se, n=n)

… (136 more rows in the original file)

… (1 more sheets in the original file: R equivalent)
