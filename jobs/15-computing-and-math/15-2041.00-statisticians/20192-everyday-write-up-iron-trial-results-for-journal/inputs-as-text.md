# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HDM\_Author\_Instructions\_Part\_C\_Statistics.pdf

[Open the file](inputs/HDM_Author_Instructions_Part_C_Statistics.pdf) · PDF, 62 KB

```
--- page 1 of 2 ---
Hemotherapy & Donor Medicine  |  Information for Authors, Part C  |  Rev. January 2026
Page 1
HEMOTHERAPY & DONOR MEDICINE
Information for Authors, Part C: Statistical Reporting in Original Research
Revised January 2026. Applies to all submissions received on or after 1 February 2026.
Every original article that reports quantitative data is read by a statistical editor. Papers that depart from the
points below are returned before review.
C1. Length and display items
Element
Limit
Statistical analysis (last subsection of Methods)
500 words
Results
1,000 words, not counting tables, figures and legends
Tables and figures in the article
5 in total
Online supplement
No limit; label items Table S1, Figure S1 and cite each
in the text
C2. Statistical analysis subsection
• State the primary outcome, the population analyzed, the model and its covariates, how missing data were
handled, and how multiple comparisons were controlled.
• Say which analyses were prespecified. Report any change to the analysis plan, when it was made, and
whether treatment codes were known at the time.
• Give the sample size calculation in Methods, either here or under trial design, but not twice.
• Name the software and version. Cite a reference for methods that a general clinical reader would not
know.
C3. Results section
• Report outcomes in the order listed in Methods: primary, secondary, sensitivity and subgroup, safety,
post hoc.
• Give the number of participants behind every estimate. Do not use "intention-to-treat" for an analysis that
leaves out randomized participants; name the set and say who was left out.
• Do not repeat in the text every number that is in a table.
• Report findings only. Explanation, comparison with other studies and clinical advice belong in the
Discussion.
• Label any analysis that was not prespecified as post hoc, in the text and in any table or figure where it
appears.
C4. Estimates, intervals and P values
• Lead with the estimate and its 95% CI. A P value is never reported alone.
• Report P values only for comparisons covered by the prespecified control of type I error. For all other
comparisons give the estimate and 95% CI with no P value, and state in Methods that the intervals are
not adjusted for multiplicity and should not be used to infer definitive effects.
• Exception: the P value for a prespecified treatment-by-subgroup interaction may be given.
• P values: two decimal places if .01 or above, three if below .01, and P < .001 for anything smaller. No
zero before the decimal point.

--- page 2 of 2 ---
Hemotherapy & Donor Medicine  |  Information for Authors, Part C  |  Rev. January 2026
Page 2
• Data analyzed on a logarithmic scale must be reported as geometric means and geometric mean ratios.
Log-scale coefficients are not accepted.
• For binary outcomes give the count, denominator and percentage for each group, and both a relative and
an absolute measure of effect.
• Do not describe a result as "approaching significance" or "a trend", and do not describe groups as the
same or equivalent because an interval includes no difference.
C5. Number format
Quantity
Format
Percentages; risk differences (percentage points)
1 decimal
Ratios (risk ratio, geometric mean ratio) and their CIs
2 decimals
Ferritin, ng/mL (means, medians, CIs)
1 decimal
Hemoglobin, g/dL
1 decimal for group means; 2 decimals for differences
between groups
Age, y; body mass index
Whole years for age; 1 decimal for body mass index
Confidence intervals
"95% CI, 1.12 to 1.45"; use "to", not a dash
C6. Randomized trials
• Follow the CONSORT 2025 statement. The first figure is the participant flow diagram, with numbers and
reasons at each stage for each group.
• Table 1 gives baseline characteristics by randomized group, with no hypothesis tests and no P values.
• One table gives the primary and secondary outcomes. Show the group summaries next to the
between-group estimates.
• Report harms by group with counts, denominators and percentages. State how participants were grouped
if this differs from the efficacy analysis.
C7. Tables and figures
• Tables must be editable Word tables, not images. Put units in row or column headings. Define every
abbreviation in a footnote. Mark footnotes with superscript lower-case letters in order of appearance.
• A table must make sense without the text: the title names the population and the time point.
• For initial submission, place tables and figures in the manuscript file after the text, each with its title or
legend. Figures at 300 dpi or higher.
• Plots must show the uncertainty interval and say what it is, show the number of participants at each time
point, and stay readable in grayscale.
C8. References
Number references in order of citation (superscript or bracketed). List all authors up to six; for seven or more,
list three and add "et al."
```

## MIRD\_SAP\_v2.0.pdf

[Open the file](inputs/MIRD_SAP_v2.0.pdf) · PDF, 89 KB

```
--- page 1 of 4 ---
MIRD Statistical Analysis Plan, version 2.0, 9 January 2026  |  Confidential
Page 1
STATISTICAL ANALYSIS PLAN
Mid-South Iron Repletion in Donors (MIRD) Trial
Item
Detail
Protocol
RBCBC-2023-07, version 1.2
SAP version
2.0, 9 January 2026 (supersedes 1.0, 22 January 2024)
Sponsor
River Bluff Community Blood Center, Memphis, TN
Principal investigator
Kenneth Guzman, MD
Prepared by
Elizabeth Parker, PhD, Director of Biostatistics
Reviewed by
Joseph Woods, MS, Biostatistician; Joe Wong, Data Manager
Status at signing
Database open; treatment codes held by the pharmacy vendor
1. Revision history
Version
Date
Change
1.0
22 Jan 2024
Original plan, signed before first enrollment.
2.0
9 Jan 2026
(a) Sensitivity analysis 1 changed from last observation carried forward to multiple imputation
with jump to reference (8.6). (b) Modified Poisson regression named as the fallback when a
log-binomial model does not converge (8.5.1). (c) Safety set defined by treatment taken. No
change to the primary outcome, primary model or sample size. All changes made before
database lock and release of treatment codes.
2. Design
Randomized, double-blind, placebo-controlled, three-group parallel trial in frequent whole-blood donors at
five River Bluff donor centers. Allocation 1:1:1 in permuted blocks of 6, stratified by sex and by whole-blood
donations in the prior 12 months (2-3 or 4-6).
Groups: Daily, ferrous gluconate capsule (38 mg elemental iron) every day; Alternate-day, the same capsule
every other day with a matching placebo capsule on the days between; Placebo, a matching placebo capsule
every day. Treatment lasts 24 weeks from the index donation. Visits are at weeks 8, 16 and 24.
3. Objectives
Primary: to compare each iron schedule with placebo for ferritin at week 24. Secondary: to compare the
groups for low iron stores, low-hemoglobin deferral and hemoglobin, and to estimate the difference in ferritin
between alternate-day and daily iron. The trial was not designed to show that the two iron schedules are
equivalent or that one is non-inferior to the other; no margin was set.

--- page 2 of 4 ---
MIRD Statistical Analysis Plan, version 2.0, 9 January 2026  |  Confidential
Page 2
4. Outcomes
Outcome
Definition
Time
Primary: ferritin
Serum ferritin, ng/mL, analyzed as ln(ferritin)
Week 24
Secondary 1: low iron stores
Ferritin <26 ng/mL
Week 24
Secondary 2: low-hemoglobin
deferral
Pre-donation hemoglobin <12.5 g/dL (women) or <13.0 g/dL (men)
at any scheduled visit
Through week 24
Secondary 3: hemoglobin
Venous hemoglobin, g/dL
Week 24
Safety
Adverse events, gastrointestinal adverse events, serious adverse
events
Through week 24
5. Estimand
For the primary outcome the estimand is the ratio of geometric mean ferritin at week 24, each iron schedule to
placebo, in all randomized donors with post-baseline data, whatever their adherence and whether or not they
stopped capsules or took open-label iron (treatment policy strategy).
6. Analysis sets
Set
Definition
Used for
All randomized
Every randomized participant, as randomized
Baseline table; sensitivity 1
Full analysis set (FAS)
Randomized participants with at least one post-baseline ferritin
value, as randomized
Primary, secondary and
subgroup analyses
Per-protocol set
FAS participants with a week 24 ferritin value who took the
assigned treatment, did not stop capsules, had adherence of at least
80% by pill count and took no open-label iron
Sensitivity 2
Safety set
Participants who took at least one dose, grouped by the treatment
actually taken
Adverse events
7. Sample size
With a residual SD of 0.50 on the ln scale, 125 participants per group give 90% power to detect a geometric
mean ratio of 1.25 against placebo at a two-sided alpha of 0.025 per comparison. Allowing for 15% without a
week 24 value, 148 per group (444 in total) are to be randomized. No interim analysis is planned.
8. Analyses
8.1 General
Two-sided tests; 95% confidence intervals (CIs). CIs are not adjusted for multiplicity. Baseline characteristics
are summarized by randomized group and are not tested. Differences on the ln scale are to be exponentiated
and presented as geometric mean ratios.
8.2 Primary analysis
ln(ferritin) at weeks 8, 16 and 24 is analyzed in a linear mixed model for repeated measures (MMRM) with
fixed effects for treatment, visit, treatment-by-visit, ln(baseline ferritin), ln(baseline ferritin)-by-visit, sex and
prior donation frequency. The within-participant covariance is unstructured. Estimation is by restricted
maximum likelihood with Satterthwaite degrees of freedom. The contrasts of interest are at week 24. Missing
values are not imputed; the model is valid if they are missing at random.

--- page 3 of 4 ---
MIRD Statistical Analysis Plan, version 2.0, 9 January 2026  |  Confidential
Page 3
8.3 Multiplicity
The primary family is the two comparisons with placebo at week 24. The familywise type I error rate is held at
0.05 (two-sided) by the Holm procedure. There is no multiplicity control for any other comparison or outcome.
8.4 Alternate-day versus daily iron
The week 24 ratio of alternate-day to daily is estimated from the same model and presented with its 95% CI. It
is a secondary, descriptive comparison outside the primary family.
8.5 Secondary outcomes
8.5.1 Binary outcomes. Risk ratios come from a log-binomial model with treatment, sex, prior donation
frequency and the baseline value (ln ferritin for low iron stores, hemoglobin for deferral). If the log-binomial
model fails to converge for either outcome, modified Poisson regression with robust standard errors is used for
both. Risk differences are unadjusted, with Newcombe score CIs. Low iron stores is analyzed in participants
with a week 24 ferritin value. Deferral is analyzed in the whole FAS on the visits attended.
8.5.2 Hemoglobin. MMRM as in 8.2, with hemoglobin on its original scale and baseline hemoglobin in place
of baseline ferritin.
8.6 Sensitivity analyses of the primary outcome
Sensitivity 1. Multiple imputation in all randomized participants (100 imputations). After withdrawal, values
in the two iron groups are imputed from the placebo mean profile (jump to reference), which assumes that the
benefit is lost when the participant leaves. Intermittent missing values are imputed as missing at random. Each
data set is analyzed at week 24 by analysis of covariance with treatment, ln(baseline ferritin), sex and prior
donation frequency; results are combined by Rubin's rules.
Sensitivity 2. The primary model in the per-protocol set.
8.7 Subgroups
Two subgroups are prespecified: sex, and baseline ferritin (<26 or >=26 ng/mL). The subgroup and its
interactions with visit, treatment and treatment-by-visit are added to the primary model. Week 24 ratios against
placebo are given by stratum with the treatment-by-subgroup interaction test. The trial was not powered for
interactions.
8.8 Safety
Counts and percentages of participants with each type of event, by treatment taken. For any gastrointestinal
event, risk differences with Newcombe CIs. No hypothesis tests.
9. Planned figure
Observed geometric mean ferritin with 95% CI at baseline and weeks 8, 16 and 24 by group, FAS (from Table
14.2.1).
10. Software
SAS version 9.4 with SAS/STAT 15.3 (SAS Institute Inc, Cary, NC).
11. References
Barnard J, Rubin DB. Small-sample degrees of freedom with multiple imputation. Biometrika 1999;86:948-955.
Carpenter JR, Roger JH, Kenward MG. Analysis of longitudinal trials with protocol deviation: a framework for relevant,
accessible assumptions, and inference via multiple imputation. J Biopharm Stat 2013;23:1352-1371.
Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.

--- page 4 of 4 ---
MIRD Statistical Analysis Plan, version 2.0, 9 January 2026  |  Confidential
Page 4
Newcombe RG. Interval estimation for the difference between independent proportions: comparison of eleven methods.
Stat Med 1998;17:873-890.
Rubin DB. Multiple Imputation for Nonresponse in Surveys. New York: Wiley; 1987.
Zou G. A modified Poisson regression approach to prospective studies with binary data. Am J Epidemiol
2004;159:702-706.
```

## MIRD\_database\_lock\_memo.docx

[Open the file](inputs/MIRD_database_lock_memo.docx) · Word document, 38 KB

**MEMO: MIRD database lock and protocol deviations**

**To:** Elizabeth Parker, Biostatistics

**From:** Joe Wong, Data Management

**Copy:** Kenneth Guzman; Theresa Morales; Joseph Woods; Monique Tran

**Date:** 24 March 2026

**Protocol:** RBCBC-2023-07 (MIRD)

##### 1. Lock

The database was locked on 20 March 2026 at 16:40 with no open queries. SAP version 2.0 was already signed (9 January 2026). Analysis sets were fixed at the blinded review on 18 March. The pharmacy vendor released treatment codes to Biostatistics on 23 March 2026.

##### 2. Kit error

Subject 0037 (man, Bartlett) was randomized to alternate-day iron but was given daily iron kits at baseline and at both refills. The vendor reported a kit-number mismatch on 17 March, before lock, and confirmed which groups were involved when codes were released. The subject completed all visits with 93% adherence. He is in the alternate-day group for the full analysis set, left out of the per-protocol set, and in the daily group for safety.

##### 3. Open-label iron

Nine subjects reported taking open-label iron during follow-up: 1 daily, 3 alternate-day, 5 placebo. All stayed in follow-up. Their ferritin values after starting open-label iron are kept in the database and flagged.

##### 4. Missing ferritin at attended visits

Sample hemolyzed or too small to assay. Hemoglobin was available at every attended visit.

| **Visit** | **Daily** | **Alternate-day** | **Placebo** |
|-----------|-----------|-------------------|-------------|
| Week 8    | 1         | 0                 | 1           |
| Week 16   | 3         | 2                 | 3           |
| Week 24   | 1         | 2                 | 2           |

##### 5. Full analysis set to per-protocol set

Subjects are counted once, at the first reason that applies, reading down.

|                             | **Daily** | **Alternate-day** | **Placebo** |
|-----------------------------|-----------|-------------------|-------------|
| Full analysis set           | 138       | 140               | 136         |
| No week 24 ferritin value   | 16        | 11                | 11          |
| Stopped capsules            | 7         | 2                 | 6           |
| Adherence below 80%         | 18        | 25                | 28          |
| Took open-label iron        | 1         | 2                 | 3           |
| Given kits of another group | 0         | 1                 | 0           |
| Per-protocol set            | 96        | 99                | 88          |

## MIRD\_descriptive\_tables.xlsx

[Open the file](inputs/MIRD_descriptive_tables.xlsx) · Excel workbook, 18 KB

**Sheet: 14.1.1**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |   |
|---|---|---|---|---|
| Table 14.1.1  Participant Disposition |   |   |   |   |
| All participants assessed |   |   |   |   |
|   | DAILY<br>(N=148) | ALTDAY<br>(N=148) | PLACEBO<br>(N=148) | Total |
| Assessed for eligibility |   |   |   | 561 |
| Excluded before randomization |   |   |   | 117 |
| Ferritin &lt;12 ng/mL at screening |   |   |   | 42 |
| Hemoglobin below donation threshold |   |   |   | 31 |
| Taking supplemental iron |   |   |   | 19 |
| Declined to participate |   |   |   | 17 |
| Ferritin &gt;200 ng/mL at screening |   |   |   | 5 |
| Other |   |   |   | 3 |
| Randomized | 148 | 148 | 148 | 444 |
| Took at least 1 dose | 148 | 146 | 147 | 441 |
| Took no dose (withdrew before first dose) | 0 | 2 | 1 | 3 |
| Took kits of another group for the whole trial | 0 | 1 | 0 | 1 |
| Attended study visit |   |   |   |   |
| Week 8 | 138 | 140 | 136 | 414 |
| Week 16 | 132 | 135 | 128 | 395 |
| Week 24 | 123 | 131 | 127 | 381 |
| Left the trial before week 24 | 25 | 17 | 21 | 63 |
| Lost to follow-up | 8 | 5 | 13 | 26 |
| Withdrew consent | 8 | 5 | 5 | 18 |
| Adverse event | 5 | 4 | 1 | 10 |
| Relocated | 4 | 0 | 1 | 5 |
| Pregnancy | 0 | 1 | 0 | 1 |
| Withdrew before first dose | 0 | 2 | 1 | 3 |
| Stopped capsules, stayed in follow-up to week 24 | 7 | 2 | 6 | 15 |
| Adverse event | 5 | 1 | 3 | 9 |
| Participant decision | 2 | 1 | 3 | 6 |
| Left before week 8 visit (no post-baseline data) | 10 | 8 | 12 | 30 |
| Enrollment 05FEB2024 to 30MAY2025; last week 24 visit 18NOV2025. |   |   |   |   |
| Reasons for leaving are mutually exclusive. |   |   |   |   |
| Program: t\_14\_1\_1\_disp.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |   |

**Sheet: 14.1.2**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |   |
|---|---|---|---|---|
| Table 14.1.2  Analysis Sets and Adherence |   |   |   |   |
| All randomized participants |   |   |   |   |
|   | DAILY<br>(N=148) | ALTDAY<br>(N=148) | PLACEBO<br>(N=148) | Total |
| All randomized | 148 | 148 | 148 | 444 |
| Full analysis set (FAS) | 138 | 140 | 136 | 414 |
| FAS with week 24 ferritin | 122 | 129 | 125 | 376 |
| FAS with week 24 hemoglobin | 123 | 131 | 127 | 381 |
| Per-protocol set | 96 | 99 | 88 | 283 |
| Safety set (by treatment taken) | 149 | 145 | 147 | 441 |
| Capsule adherence (pill count), took at least 1 dose |   |   |   |   |
| Median (Q1, Q3), % | 88.8 (81.3, 95.0) | 89.0 (81.2, 94.3) | 89.2 (79.7, 94.0) |   |
| Adherence &gt;=80%, n (%) | 119 (80.4) | 114 (78.1) | 109 (74.1) |   |
| Took open-label iron during the trial | 1 | 3 | 5 | 9 |
| FAS: at least 1 post-baseline ferritin value, analyzed as randomized. |   |   |   |   |
| Safety set: at least 1 dose, grouped by the treatment actually taken. Column N does not apply to this row. |   |   |   |   |
| Adherence is grouped as randomized and covers the period to the last visit attended. |   |   |   |   |
| Program: t\_14\_1\_2\_sets.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |   |

**Sheet: 14.1.3**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |
|---|---|---|---|
| Table 14.1.3  Baseline Characteristics |   |   |   |
| All randomized participants |   |   |   |
|   | DAILY<br>(N=148) | ALTDAY<br>(N=148) | PLACEBO<br>(N=148) |
| Age, y |   |   |   |
| Mean (SD) | 47.3 (11.8) | 46.0 (11.0) | 43.7 (12.0) |
| Median (Q1, Q3) | 47.5 (38.0, 57.5) | 47.0 (37.5, 53.0) | 43.0 (35.0, 52.5) |
| Min, Max | 18.0, 73.0 | 21.0, 74.0 | 18.0, 72.0 |
| Sex, n (%) |   |   |   |
| Women | 75 (50.7) | 75 (50.7) | 74 (50.0) |
| Men | 73 (49.3) | 73 (49.3) | 74 (50.0) |
| Premenopausal, n (% of women) | 39 (52.0) | 42 (56.0) | 45 (60.8) |
| Race, n (%) |   |   |   |
| White | 113 (76.4) | 98 (66.2) | 104 (70.3) |
| Black or African American | 28 (18.9) | 38 (25.7) | 36 (24.3) |
| Asian | 3 (2.0) | 5 (3.4) | 2 (1.4) |
| Other or more than one | 4 (2.7) | 7 (4.7) | 6 (4.1) |
| Hispanic or Latino, n (%) | 3 (2.0) | 3 (2.0) | 7 (4.7) |
| Body mass index, kg/m2 |   |   |   |
| Mean (SD) | 28.4 (5.0) | 29.2 (4.6) | 28.9 (4.9) |
| Median (Q1, Q3) | 28.1 (25.4, 31.8) | 29.0 (26.1, 32.5) | 28.5 (25.9, 32.6) |
| Min, Max | 18.2, 41.1 | 19.2, 39.9 | 18.2, 42.8 |
| Current smoker, n (%) | 13 (8.8) | 14 (9.5) | 6 (4.1) |
| Whole-blood donations in prior 12 months, n (%) |   |   |   |
| 2-3 | 67 (45.3) | 67 (45.3) | 66 (44.6) |
| 4-6 | 81 (54.7) | 81 (54.7) | 82 (55.4) |
| Ferritin, ng/mL |   |   |   |
| Mean (SD) | 32.6 (18.1) | 31.6 (17.9) | 32.5 (19.3) |
| Median (Q1, Q3) | 28.7 (19.2, 40.6) | 27.1 (20.6, 37.4) | 26.4 (19.2, 41.8) |
| Min, Max | 13.0, 111.9 | 12.2, 149.0 | 12.1, 132.7 |
| Geometric mean (geometric CV, %) | 28.8 (51.7) | 28.2 (47.9) | 28.4 (53.6) |
| &lt;26 ng/mL, n (%) | 67 (45.3) | 65 (43.9) | 71 (48.0) |
| Hemoglobin, g/dL, women |   |   |   |
| Mean (SD) | 13.8 (0.7) | 13.6 (0.6) | 13.6 (0.7) |
| Median (Q1, Q3) | 13.7 (13.2, 14.3) | 13.5 (13.2, 14.0) | 13.6 (13.1, 14.0) |
| Min, Max | 12.5, 15.5 | 12.6, 15.8 | 12.5, 15.3 |
| Hemoglobin, g/dL, men |   |   |   |
| Mean (SD) | 15.2 (1.0) | 15.2 (0.7) | 15.1 (0.9) |
| Median (Q1, Q3) | 15.2 (14.5, 15.9) | 15.2 (14.6, 15.7) | 15.1 (14.4, 15.8) |
| Min, Max | 13.3, 17.7 | 13.8, 17.8 | 13.0, 17.4 |
| Donor center, n (%) |   |   |   |
| Midtown | 47 (31.8) | 52 (35.1) | 43 (29.1) |
| Bartlett | 27 (18.2) | 33 (22.3) | 33 (22.3) |
| Germantown | 36 (24.3) | 34 (23.0) | 37 (25.0) |
| Southaven, MS | 23 (15.5) | 18 (12.2) | 21 (14.2) |
| Jonesboro, AR | 15 (10.1) | 11 (7.4) | 14 (9.5) |
| Sex and prior donation frequency were randomization stratification factors. |   |   |   |
| Baseline = sample drawn before the index donation. |   |   |   |
| Program: t\_14\_1\_3\_base.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |

**Sheet: 14.2.1**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Table 14.2.1  Ferritin (ng/mL) by Visit, Observed Values |   |   |   |   |   |   |   |   |
| Full analysis set |   |   |   |   |   |   |   |   |
| Group | Visit | n | Geometric mean | 95% lower | 95% upper | Median | Q1 | Q3 |
| DAILY | Baseline | 138 | 29.2 | 26.92 | 31.67 | 29.1 | 19.7 | 40.7 |
| DAILY | Week 8 | 137 | 36.33 | 32.92 | 40.1 | 37.2 | 24.9 | 54.3 |
| DAILY | Week 16 | 129 | 43.8 | 39.61 | 48.45 | 45.5 | 29.5 | 61.9 |
| DAILY | Week 24 | 122 | 43.66 | 39.17 | 48.66 | 44.95 | 30.5 | 63.7 |
| ALTDAY | Baseline | 140 | 28.2 | 26.14 | 30.42 | 27.2 | 20.65 | 37.4 |
| ALTDAY | Week 8 | 140 | 32.22 | 29.54 | 35.15 | 32.95 | 22.8 | 44.15 |
| ALTDAY | Week 16 | 133 | 35.33 | 32.02 | 38.98 | 33.3 | 24.1 | 50.4 |
| ALTDAY | Week 24 | 129 | 37.18 | 33.4 | 41.38 | 36 | 26.2 | 55.6 |
| PLACEBO | Baseline | 136 | 28.53 | 26.15 | 31.11 | 26.7 | 19.35 | 41.8 |
| PLACEBO | Week 8 | 135 | 26.85 | 24.11 | 29.91 | 26.3 | 16.6 | 40.1 |
| PLACEBO | Week 16 | 125 | 24.83 | 22.03 | 28 | 24 | 15 | 38.5 |
| PLACEBO | Week 24 | 125 | 23.28 | 20.78 | 26.09 | 22.2 | 14.7 | 34.9 |
| Observed values, no covariate adjustment. Samples were drawn before any donation at that visit. |   |   |   |   |   |   |   |   |
| Attended visits with no ferritin value: hemolyzed or insufficient sample. |   |   |   |   |   |   |   |   |
| Program: t\_14\_2\_1\_ferr.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |   |   |   |   |   |

**Sheet: 14.2.2**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Table 14.2.2  Hemoglobin (g/dL) by Visit, Observed Values |   |   |   |   |   |   |
| Full analysis set |   |   |   |   |   |   |
| Group | Visit | n | Mean | SD | 95% lower | 95% upper |
| DAILY | Baseline | 138 | 14.46 | 1.09 | 14.27 | 14.64 |
| DAILY | Week 8 | 138 | 14.31 | 1.14 | 14.12 | 14.5 |
| DAILY | Week 16 | 132 | 14.4 | 1.13 | 14.21 | 14.6 |
| DAILY | Week 24 | 123 | 14.37 | 1.12 | 14.17 | 14.57 |
| ALTDAY | Baseline | 140 | 14.39 | 1.05 | 14.21 | 14.56 |
| ALTDAY | Week 8 | 140 | 14.22 | 1.12 | 14.03 | 14.41 |
| ALTDAY | Week 16 | 135 | 14.25 | 1.16 | 14.05 | 14.44 |
| ALTDAY | Week 24 | 131 | 14.27 | 1.14 | 14.07 | 14.46 |
| PLACEBO | Baseline | 136 | 14.42 | 1.11 | 14.23 | 14.61 |
| PLACEBO | Week 8 | 136 | 13.91 | 1.18 | 13.71 | 14.11 |
| PLACEBO | Week 16 | 128 | 13.87 | 1.13 | 13.67 | 14.07 |
| PLACEBO | Week 24 | 127 | 13.83 | 1.16 | 13.63 | 14.03 |
| Observed values, no covariate adjustment. Samples were drawn before any donation at that visit. |   |   |   |   |   |   |
| Program: t\_14\_2\_2\_hgb.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |   |   |   |

**Sheet: 14.3.1**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |
|---|---|---|---|
| Table 14.3.1  Adverse Events Through Week 24, n (%) |   |   |   |
| Safety set (as treated) |   |   |   |
|   | DAILY<br>(N=149) | ALTDAY<br>(N=145) | PLACEBO<br>(N=147) |
| Any adverse event | 84 (56.4) | 61 (42.1) | 51 (34.7) |
| Any gastrointestinal event | 63 (42.3) | 33 (22.8) | 20 (13.6) |
| Constipation | 25 (16.8) | 8 (5.5) | 6 (4.1) |
| Dark stools | 14 (9.4) | 7 (4.8) | 1 (0.7) |
| Nausea | 13 (8.7) | 11 (7.6) | 8 (5.4) |
| Abdominal pain | 13 (8.7) | 9 (6.2) | 3 (2.0) |
| Diarrhea | 5 (3.4) | 4 (2.8) | 2 (1.4) |
| Any gastrointestinal event, moderate or severe | 11 (7.4) | 8 (5.5) | 3 (2.0) |
| Any non-gastrointestinal event | 38 (25.5) | 42 (29.0) | 37 (25.2) |
| Adverse event leading to stopping capsules | 10 (6.7) | 5 (3.4) | 4 (2.7) |
| Any serious adverse event | 2 (1.3) | 5 (3.4) | 4 (2.7) |
| Judged related to study capsules | 0 (0.0) | 0 (0.0) | 0 (0.0) |
| Deaths | 0 (0.0) | 0 (0.0) | 0 (0.0) |
| Participants are counted once per row; a participant may appear in more than one row. |   |   |   |
| Stopping capsules includes participants who left the trial for an adverse event and those who stayed in follow-up. |   |   |   |
| Program: t\_14\_3\_1\_ae.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |

**Sheet: 14.3.3**

| Protocol RBCBC-2023-07 (MIRD) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Table 14.3.3  Listing of Serious Adverse Events |   |   |   |   |   |   |   |
| Safety set (as treated) |   |   |   |   |   |   |   |
| Subject | Group | Sex | Age, y | Preferred term | Study day | Relationship | Outcome |
| 0012 | PLACEBO | F | 34 | Asthma exacerbation | 31 | Not related | Recovered |
| 0060 | PLACEBO | M | 22 | Ankle fracture | 88 | Not related | Recovered |
| 0093 | PLACEBO | F | 63 | Pneumonia | 24 | Not related | Recovered |
| 0108 | ALTDAY | F | 49 | Cholecystitis acute | 97 | Not related | Recovered |
| 0124 | ALTDAY | M | 60 | Angina unstable | 120 | Not related | Recovered |
| 0274 | PLACEBO | M | 23 | Concussion | 52 | Not related | Recovered |
| 0286 | DAILY | F | 64 | Transient ischemic attack | 141 | Not related | Recovered |
| 0297 | ALTDAY | M | 49 | Nephrolithiasis | 66 | Not related | Recovered |
| 0303 | DAILY | M | 45 | Cellulitis | 109 | Not related | Recovered |
| 0319 | ALTDAY | M | 67 | Atrial fibrillation | 73 | Not related | Recovered |
| 0413 | ALTDAY | F | 58 | Pyelonephritis acute | 80 | Not related | Recovered |
| Relationship judged by the medical monitor before treatment codes were released. |   |   |   |   |   |   |   |
| Program: l\_14\_3\_3\_sae.sas   Run: 27MAR2026   Database lock: 20MAR2026 |   |   |   |   |   |   |   |

## MIRD\_final\_model\_output.txt

[Open the file](inputs/MIRD_final_model_output.txt) · text, 21 KB

```
====================================================================================================
RIVER BLUFF COMMUNITY BLOOD CENTER  --  RESEARCH & BIOSTATISTICS
Protocol RBCBC-2023-07   Mid-South Iron Repletion in Donors (MIRD) Trial
FINAL MODEL OUTPUT -- database locked 20MAR2026, treatment codes released 23MAR2026
SAP version 2.0 (09JAN2026)      SAS 9.4 (TS1M8), SAS/STAT 15.3
====================================================================================================

  14.2.3   Primary: ln(ferritin), MMRM, full analysis set
  14.2.4   Multiplicity adjustment, primary comparisons
  14.2.5   Sensitivity 1: multiple imputation, jump to reference, all randomized
  14.2.6   Sensitivity 2: MMRM, per-protocol set
  14.2.7   Secondary: low iron stores (ferritin <26 ng/mL) at week 24
  14.2.8   Secondary: low-hemoglobin deferral through week 24
  14.2.9   Secondary: hemoglobin, MMRM
  14.2.10  Subgroups: sex; baseline ferritin
  14.3.2   Any gastrointestinal adverse event, risk differences
  PH-1     Post hoc: ferritin <12 ng/mL at week 24

  TRT codes:  DAILY = 38 mg elemental iron every day;  ALTDAY = 38 mg on alternate days, placebo on
              intervening days;  PLACEBO = placebo every day.
  Ferritin was analyzed as the natural log of ng/mL. Estimates for ln(ferritin) are on the log scale.
  Two-sided P values are printed for every contrast as procedure default; see SAP section 8 for which
  comparisons are formal tests.

  Descriptive tables (14.1.x, 14.2.1-14.2.2, 14.3.1, 14.3.3) are in the companion workbook.
  QC: independent double programming completed 31MAR2026 (J. Woods). No open discrepancies.

River Bluff Community Blood Center -- Biostatistics                                           Page 1
Protocol RBCBC-2023-07 (MIRD)                                    t_14_2_3_mmrm.sas   27MAR2026:14:22

                                           Output 14.2.3
                      ln(Ferritin) by Visit: Mixed Model for Repeated Measures
                                 Full Analysis Set (as randomized)
----------------------------------------------------------------------------------------------------
The MIXED Procedure

    Data Set                     ADLB (PARAMCD=FERRITIN, FASFL=Y)
    Dependent Variable           LNFERR
    Covariance Structure         Unstructured   (Subject = SUBJID)
    Estimation Method            REML
    Degrees of Freedom Method    Satterthwaite
    Subjects / Observations used 414 / 1175

    Covariance Parameter Estimates (Week 8, 16, 24)

          0.2141
          0.1378    0.2353
          0.1206    0.1527    0.2336

    -2 Res Log Likelihood     1236.6     AIC    1248.6     BIC    1272.7
    NOTE: Convergence criteria met.

    Model: LNFERR = TRT AVISIT TRT*AVISIT BASE BASE*AVISIT SEX DONFREQ
    BASE = ln(baseline ferritin), centered.  LS means at mean BASE, equal weights over SEX and DONFREQ.

                 Type 3 Tests of Fixed Effects

    Effect            Num DF   Den DF    F Value    Pr > F
    TRT                   2    404.8      49.88    <.0001
    AVISIT                2    387.3       5.34    0.0052
    TRT*AVISIT            4    387.5      11.13    <.0001
    BASE                  1    407.1     245.43    <.0001
    BASE*AVISIT           2    382.8       0.48    0.6184
    SEX                   1    407.8       2.54    0.1117
    DONFREQ               1    405.4       1.14    0.2872

                              Least Squares Means

    TRT       AVISIT      Estimate   Std Err       DF      95% Lower   95% Upper
    DAILY     Week 8        3.5736    0.0395    408.0         3.4959      3.6513
    ALTDAY    Week 8        3.4813    0.0392    407.3         3.4042      3.5584
    PLACEBO   Week 8        3.2859    0.0399    408.4         3.2075      3.3642
    DAILY     Week 16       3.7540    0.0422    398.2         3.6711      3.8370
    ALTDAY    Week 16       3.5804    0.0417    396.5         3.4983      3.6624
    PLACEBO   Week 16       3.2051    0.0427    401.4         3.1211      3.2891
    DAILY     Week 24       3.7511    0.0428    395.5         3.6669      3.8352
    ALTDAY    Week 24       3.6247    0.0420    389.3         3.5421      3.7073
    PLACEBO   Week 24       3.1381    0.0427    389.0         3.0541      3.2221

                       Differences of Least Squares Means

    Comparison           AVISIT    Estimate  Std Err     DF   t Value  Pr > |t|   95% Lower  95% Upper
    DAILY   vs PLACEBO   Week 8      0.2877   0.0561  407.9      5.13    <.0001      0.1775     0.3979
    ALTDAY  vs PLACEBO   Week 8      0.1954   0.0558  407.2      3.50    0.0005      0.0857     0.3051
    ALTDAY  vs DAILY     Week 8     -0.0923   0.0556  407.1     -1.66    0.0977     -0.2016     0.0170
    DAILY   vs PLACEBO   Week 16     0.5489   0.0600  399.3      9.15    <.0001      0.4310     0.6669
    ALTDAY  vs PLACEBO   Week 16     0.3753   0.0596  397.8      6.30    <.0001      0.2581     0.4924
    ALTDAY  vs DAILY     Week 16    -0.1737   0.0593  396.6     -2.93    0.0036     -0.2902    -0.0571
    DAILY   vs PLACEBO   Week 24     0.6130   0.0604  391.9     10.14    <.0001      0.4942     0.7318
    ALTDAY  vs PLACEBO   Week 24     0.4866   0.0598  387.9      8.14    <.0001      0.3690     0.6042
    ALTDAY  vs DAILY     Week 24    -0.1264   0.0599  391.9     -2.11    0.0355     -0.2442    -0.0086


River Bluff Community Blood Center -- Biostatistics                                           Page 2
Protocol RBCBC-2023-07 (MIRD)                                    t_14_2_4_holm.sas   27MAR2026:14:31

                                           Output 14.2.4
                            Holm Adjustment, Week 24 Primary Comparisons
----------------------------------------------------------------------------------------------------
The MULTTEST Procedure

    Comparison              Raw P      Stepdown Bonferroni (Holm) P
    DAILY   vs PLACEBO     <.0001                <.0001
    ALTDAY  vs PLACEBO     <.0001                <.0001

    Familywise two-sided alpha = 0.05. ALTDAY vs DAILY is not part of the family (SAP 8.4).

River Bluff Community Blood Center -- Biostatistics                                           Page 3
Protocol RBCBC-2023-07 (MIRD)                                     t_14_2_5_j2r.sas   27MAR2026:15:40

                                           Output 14.2.5
          Sensitivity 1: ln(Ferritin) at Week 24, Multiple Imputation (Jump to Reference)
                                    All Randomized Participants
----------------------------------------------------------------------------------------------------
The MIANALYZE Procedure

    Imputations: 100     Seed: 20260320     Subjects: 444 (148 / 148 / 148)
    Values after withdrawal in DAILY and ALTDAY imputed from the PLACEBO mean profile; intermittent
    missing values imputed under missing at random within the randomized group.
    Week 24 ANCOVA on each completed data set: TRT BASE SEX DONFREQ. Rubin combination,
    Barnard-Rubin degrees of freedom.

    Comparison              Estimate   Std Err       DF    t Value   Pr > |t|   95% Lower   95% Upper
    DAILY   vs PLACEBO        0.5142    0.0626    366.9       8.21     <.0001      0.3911      0.6373
    ALTDAY  vs PLACEBO        0.4342    0.0622    375.5       6.98     <.0001      0.3120      0.5565
    ALTDAY  vs DAILY         -0.0800    0.0615    389.2      -1.30     0.1943     -0.2009      0.0409

River Bluff Community Blood Center -- Biostatistics                                           Page 4
Protocol RBCBC-2023-07 (MIRD)                                 t_14_2_6_mmrm_pp.sas   27MAR2026:14:24

                                           Output 14.2.6
                             Sensitivity 2: ln(Ferritin) by Visit, MMRM
                      Per-Protocol Set (DAILY n=96, ALTDAY n=99, PLACEBO n=88)
----------------------------------------------------------------------------------------------------
The MIXED Procedure

    Data Set                     ADLB (PARAMCD=FERRITIN, PPROTFL=Y)
    Dependent Variable           LNFERR
    Covariance Structure         Unstructured   (Subject = SUBJID)
    Estimation Method            REML
    Degrees of Freedom Method    Satterthwaite
    Subjects / Observations used 283 / 843

    Covariance Parameter Estimates (Week 8, 16, 24)

          0.2029
          0.1375    0.2337
          0.1156    0.1478    0.2326

    -2 Res Log Likelihood      874.4     AIC     886.4     BIC     908.3
    NOTE: Convergence criteria met.

    Model as Output 14.2.3.

                       Differences of Least Squares Means

    Comparison           AVISIT    Estimate  Std Err     DF   t Value  Pr > |t|   95% Lower  95% Upper
    DAILY   vs PLACEBO   Week 8      0.2895   0.0668  276.6      4.33    <.0001      0.1580     0.4211
    ALTDAY  vs PLACEBO   Week 8      0.2274   0.0662  275.7      3.44    0.0007      0.0971     0.3576
    ALTDAY  vs DAILY     Week 8     -0.0622   0.0648  276.1     -0.96    0.3385     -0.1898     0.0655
    DAILY   vs PLACEBO   Week 16     0.5046   0.0719  278.4      7.02    <.0001      0.3631     0.6460
    ALTDAY  vs PLACEBO   Week 16     0.3764   0.0711  276.7      5.30    <.0001      0.2365     0.5163
    ALTDAY  vs DAILY     Week 16    -0.1282   0.0696  277.0     -1.84    0.0666     -0.2653     0.0088
    DAILY   vs PLACEBO   Week 24     0.5974   0.0713  275.5      8.38    <.0001      0.4571     0.7378
    ALTDAY  vs PLACEBO   Week 24     0.5108   0.0707  275.1      7.23    <.0001      0.3716     0.6499
    ALTDAY  vs DAILY     Week 24    -0.0866   0.0693  275.7     -1.25    0.2121     -0.2230     0.0497


River Bluff Community Blood Center -- Biostatistics                                           Page 5
Protocol RBCBC-2023-07 (MIRD)                                   t_14_2_7_low26.sas   27MAR2026:15:02

                                           Output 14.2.7
                          Low Iron Stores (Ferritin <26 ng/mL) at Week 24
                   Full Analysis Set, participants with a week 24 ferritin value
----------------------------------------------------------------------------------------------------
    Observed

    TRT            n       N     Percent
    DAILY         21     122      17.21
    ALTDAY        32     129      24.81
    PLACEBO       80     125      64.00

    Log-binomial model (DIST=BIN, LINK=LOG): WARNING: The relative Hessian convergence criterion is
    greater than the limit. Convergence is questionable. Estimates not retained.
    Modified Poisson model fitted per SAP 8.5.1.

The GENMOD Procedure  (DIST=POISSON, LINK=LOG, REPEATED SUBJECT=SUBJID / TYPE=IND)
    Model covariates: SEX DONFREQ BASE (ln baseline ferritin)

    Comparison            L'Beta Est   Robust SE        Z   Pr > |Z|   Exp(Est)   95% Lower   95% Upper
    DAILY   vs PLACEBO      -1.2459      0.1971    -6.32     <.0001     0.2877      0.1955      0.4233
    ALTDAY  vs PLACEBO      -0.9034      0.1605    -5.63     <.0001     0.4052      0.2958      0.5550
    ALTDAY  vs DAILY         0.3425      0.2380     1.44     0.1500     1.4085      0.8835      2.2454

The FREQ Procedure  (unadjusted risk difference, Newcombe score limits)

    Comparison             Risk Diff   95% Lower   95% Upper
    DAILY   vs PLACEBO       -0.4679     -0.5650     -0.3518
    ALTDAY  vs PLACEBO       -0.3919     -0.4951     -0.2729
    ALTDAY  vs DAILY          0.0759     -0.0256      0.1749

River Bluff Community Blood Center -- Biostatistics                                           Page 6
Protocol RBCBC-2023-07 (MIRD)                                   t_14_2_8_defer.sas   27MAR2026:15:04

                                           Output 14.2.8
                   Low-Hemoglobin Deferral at Any Scheduled Visit Through Week 24
                                         Full Analysis Set
----------------------------------------------------------------------------------------------------
    Observed

    TRT            n       N     Percent
    DAILY          9     138       6.52
    ALTDAY        16     140      11.43
    PLACEBO       24     136      17.65

    Log-binomial model (DIST=BIN, LINK=LOG): WARNING: The relative Hessian convergence criterion is
    greater than the limit. Convergence is questionable. Estimates not retained.
    Modified Poisson model fitted per SAP 8.5.1.
    Deferral = pre-donation hemoglobin <12.5 g/dL (women) or <13.0 g/dL (men) at week 8, 16 or 24.
    Participants who left early are counted on the visits they attended.

The GENMOD Procedure  (DIST=POISSON, LINK=LOG, REPEATED SUBJECT=SUBJID / TYPE=IND)
    Model covariates: SEX DONFREQ BASEHGB (baseline hemoglobin)

    Comparison            L'Beta Est   Robust SE        Z   Pr > |Z|   Exp(Est)   95% Lower   95% Upper
    DAILY   vs PLACEBO      -0.8907      0.3106    -2.87     0.0041     0.4104      0.2233      0.7543
    ALTDAY  vs PLACEBO      -0.3850      0.2565    -1.50     0.1334     0.6805      0.4116      1.1249
    ALTDAY  vs DAILY         0.5057      0.3298     1.53     0.1251     1.6582      0.8688      3.1646

The FREQ Procedure  (unadjusted risk difference, Newcombe score limits)

    Comparison             Risk Diff   95% Lower   95% Upper
    DAILY   vs PLACEBO       -0.1113     -0.1901     -0.0342
    ALTDAY  vs PLACEBO       -0.0622     -0.1465      0.0216
    ALTDAY  vs DAILY          0.0491     -0.0198      0.1194

River Bluff Community Blood Center -- Biostatistics                                           Page 7
Protocol RBCBC-2023-07 (MIRD)                                     t_14_2_9_hgb.sas   27MAR2026:14:47

                                           Output 14.2.9
                   Hemoglobin (g/dL) by Visit: Mixed Model for Repeated Measures
                                 Full Analysis Set (as randomized)
----------------------------------------------------------------------------------------------------
The MIXED Procedure

    Data Set                     ADLB (PARAMCD=HGB, FASFL=Y)
    Dependent Variable           AVAL (hemoglobin, g/dL)
    Covariance Structure         Unstructured   (Subject = SUBJID)
    Estimation Method            REML
    Degrees of Freedom Method    Satterthwaite
    Subjects / Observations used 414 / 1190

    Covariance Parameter Estimates (Week 8, 16, 24)

          0.3462
          0.2001    0.3844
          0.1895    0.1964    0.3649

    -2 Res Log Likelihood     1913.2     AIC    1925.2     BIC    1949.3
    NOTE: Convergence criteria met.

    Model: AVAL = TRT AVISIT TRT*AVISIT BASEHGB BASEHGB*AVISIT SEX DONFREQ

                 Type 3 Tests of Fixed Effects

    Effect            Num DF   Den DF    F Value    Pr > F
    TRT                   2    398.8      33.80    <.0001
    AVISIT                2    391.1       0.07    0.9354
    TRT*AVISIT            4    391.5       1.32    0.2626
    BASEHGB               1    399.8     666.74    <.0001
    BASEHGB*AVISIT        2    392.6       0.29    0.7498
    SEX                   1    395.7      17.11    <.0001
    DONFREQ               1    399.1       0.64    0.4240

                              Least Squares Means

    TRT       AVISIT      Estimate   Std Err       DF      95% Lower   95% Upper
    DAILY     Week 8       14.2793    0.0501    408.4        14.1807     14.3779
    ALTDAY    Week 8       14.2552    0.0499    409.2        14.1572     14.3533
    PLACEBO   Week 8       13.9080    0.0506    409.0        13.8085     14.0074
    DAILY     Week 16      14.3320    0.0537    392.3        14.2264     14.4375
    ALTDAY    Week 16      14.2606    0.0532    392.0        14.1560     14.3653
    PLACEBO   Week 16      13.8407    0.0544    395.2        13.7337     13.9477
    DAILY     Week 24      14.3244    0.0535    389.8        14.2191     14.4296
    ALTDAY    Week 24      14.2754    0.0524    383.6        14.1724     14.3783
    PLACEBO   Week 24      13.8112    0.0532    382.9        13.7066     13.9158

                       Differences of Least Squares Means

    Comparison           AVISIT    Estimate  Std Err     DF   t Value  Pr > |t|   95% Lower  95% Upper
    DAILY   vs PLACEBO   Week 8      0.3713   0.0711  408.2      5.22    <.0001      0.2315     0.5112
    ALTDAY  vs PLACEBO   Week 8      0.3473   0.0709  408.1      4.90    <.0001      0.2080     0.4866
    ALTDAY  vs DAILY     Week 8     -0.0241   0.0706  408.1     -0.34    0.7333     -0.1629     0.1147
    DAILY   vs PLACEBO   Week 16     0.4912   0.0763  393.0      6.43    <.0001      0.3411     0.6413
    ALTDAY  vs PLACEBO   Week 16     0.4199   0.0760  392.5      5.53    <.0001      0.2706     0.5693
    ALTDAY  vs DAILY     Week 16    -0.0713   0.0755  391.4     -0.94    0.3454     -0.2197     0.0771
    DAILY   vs PLACEBO   Week 24     0.5132   0.0754  386.1      6.81    <.0001      0.3650     0.6614
    ALTDAY  vs PLACEBO   Week 24     0.4642   0.0745  381.8      6.23    <.0001      0.3177     0.6106
    ALTDAY  vs DAILY     Week 24    -0.0490   0.0748  386.4     -0.66    0.5127     -0.1961     0.0980


River Bluff Community Blood Center -- Biostatistics                                           Page 8
Protocol RBCBC-2023-07 (MIRD)                                 t_14_2_10_subgrp.sas   27MAR2026:15:18

                                           Output 14.2.10
                          ln(Ferritin) at Week 24 by Prespecified Subgroup
                                         Full Analysis Set
----------------------------------------------------------------------------------------------------
The MIXED Procedure  (model 14.2.3 plus subgroup, subgroup*AVISIT, TRT*subgroup, TRT*subgroup*AVISIT)

    SEX

    Comparison             Stratum          n1     n2    Estimate   Std Err   95% Lower   95% Upper
    DAILY   vs PLACEBO     Women            68     65      0.5573    0.0873      0.3856      0.7289
    DAILY   vs PLACEBO     Men              70     71      0.6680    0.0835      0.5037      0.8322
    ALTDAY  vs PLACEBO     Women            72     65      0.4094    0.0861      0.2402      0.5785
    ALTDAY  vs PLACEBO     Men              68     71      0.5600    0.0836      0.3956      0.7243

    Treatment-by-subgroup interaction at week 24:  F(2, 388.8) = 0.84   Pr > F = 0.4345

    BASELINE FERRITIN

    Comparison             Stratum          n1     n2    Estimate   Std Err   95% Lower   95% Upper
    DAILY   vs PLACEBO     <26 ng/mL        62     64      0.6563    0.0889      0.4814      0.8311
    DAILY   vs PLACEBO     >=26 ng/mL       76     72      0.5758    0.0824      0.4139      0.7378
    ALTDAY  vs PLACEBO     <26 ng/mL        61     64      0.5468    0.0886      0.3725      0.7210
    ALTDAY  vs PLACEBO     >=26 ng/mL       79     72      0.4476    0.0819      0.2866      0.6086

    Treatment-by-subgroup interaction at week 24:  F(2, 388.2) = 0.38   Pr > F = 0.6864

    n1, n2 = participants in the model in the first-named and placebo groups.

River Bluff Community Blood Center -- Biostatistics                                           Page 9
Protocol RBCBC-2023-07 (MIRD)                                   t_14_3_2_gi_rd.sas   27MAR2026:16:05

                                           Output 14.3.2
               Participants With Any Gastrointestinal Adverse Event: Risk Differences
                                      Safety Set (as treated)
----------------------------------------------------------------------------------------------------
    TRT            n       N     Percent
    DAILY         63     149      42.28
    ALTDAY        33     145      22.76
    PLACEBO       20     147      13.61

    Comparison             Risk Diff   95% Lower   95% Upper    (Newcombe score limits)
    DAILY   vs PLACEBO        0.2868      0.1866      0.3794
    ALTDAY  vs PLACEBO        0.0915      0.0028      0.1794
    ALTDAY  vs DAILY         -0.1952     -0.2959     -0.0883

River Bluff Community Blood Center -- Biostatistics                                          Page 10
Protocol RBCBC-2023-07 (MIRD)                                        ph1_low12.sas   02APR2026:10:12

                                            Output PH-1
                              POST HOC: Ferritin <12 ng/mL at Week 24
                   Full Analysis Set, participants with a week 24 ferritin value
         Requested by K. Guzman 02APR2026, after treatment codes were released. Not in SAP.
----------------------------------------------------------------------------------------------------
    Observed

    TRT            n       N     Percent
    DAILY          2     122       1.64
    ALTDAY         5     129       3.88
    PLACEBO       19     125      15.20

    Modified Poisson model used to match Output 14.2.7.

The GENMOD Procedure  (DIST=POISSON, LINK=LOG, REPEATED SUBJECT=SUBJID / TYPE=IND)
    Model covariates: SEX DONFREQ BASE (ln baseline ferritin)

    Comparison            L'Beta Est   Robust SE        Z   Pr > |Z|   Exp(Est)   95% Lower   95% Upper
    DAILY   vs PLACEBO      -2.0990      0.7176    -2.92     0.0034     0.1226      0.0300      0.5003
    ALTDAY  vs PLACEBO      -1.3253      0.4949    -2.68     0.0074     0.2657      0.1007      0.7010
    ALTDAY  vs DAILY         0.7737      0.8034     0.96     0.3356     2.1678      0.4489     10.4687

The FREQ Procedure  (unadjusted risk difference, Newcombe score limits)

    Comparison             Risk Diff   95% Lower   95% Upper
    DAILY   vs PLACEBO       -0.1356     -0.2098     -0.0688
    ALTDAY  vs PLACEBO       -0.1132     -0.1897     -0.0416
    ALTDAY  vs DAILY          0.0224     -0.0246      0.0726

                                       *** END OF OUTPUT ***
```

## MIRD\_manuscript\_draft\_v4.docx

[Open the file](inputs/MIRD_manuscript_draft_v4.docx) · Word document, 40 KB

**Daily and Alternate-Day Low-Dose Iron in Frequent Whole-Blood Donors: A Randomized, Placebo-Controlled Trial**

Kenneth Guzman, MD; Theresa Morales, RN; Earl Mendez, MLS(ASCP); Keisha Jones, MPH; Joe Wong, BS; Monique Tran, MS; Joseph Woods, MS; Elizabeth Parker, PhD

River Bluff Community Blood Center, Memphis, Tennessee

**Corresponding author:** Kenneth Guzman, MD (kguzman@riverbluffblood.org)

**Target journal:** Hemotherapy & Donor Medicine (Original Research)

**Trial registration:** \[KG to insert at submission\]

**Draft status, 10 April 2026 (KG):** Introduction and Methods are agreed by all authors. Statistical analysis, Results, tables and figures to come from Biostatistics. I will write the Abstract and Discussion once Results are in.

#### Abstract

\[KG to write after Results\]

#### Introduction

Each whole-blood donation removes 200 to 250 mg of iron. Donors who give several times a year often cannot replace it from diet alone before they are next eligible. In the REDS-II Donor Iron Status Evaluation study, iron deficiency was common in frequent donors of both sexes, and donation frequency was the strongest predictor.\[1,2\] Donors with depleted stores are at risk of low-hemoglobin deferral, which costs the donor a visit and the blood center a unit.

Low-dose oral iron shortens recovery. In a trial of 215 donors, 37.5 mg of elemental iron daily cut the time to recover lost hemoglobin and iron after a single donation.\[3\] In regular donors, 19 mg and 38 mg daily both improved iron status over two years compared with placebo.\[4\] AABB has advised blood centers to take steps to limit iron deficiency, including supplementation.\[5\]

How often to take the supplement is less clear. Isotope studies in iron-depleted and iron-deficient women found that fractional absorption was higher when doses were given on alternate days than on consecutive days,\[6,7\] which suggests that alternate-day dosing might give up little benefit while halving the dose. Those studies were short and did not enroll blood donors.

We did a randomized, double-blind trial to compare daily and alternate-day low-dose iron with placebo for maintaining ferritin over 24 weeks in frequent whole-blood donors.

#### Methods

##### Trial design and oversight

The Mid-South Iron Repletion in Donors (MIRD) trial was a randomized, double-blind, placebo-controlled, three-group parallel trial at five donor centers run by River Bluff Community Blood Center: Midtown Memphis, Bartlett and Germantown, Tennessee; Southaven, Mississippi; and Jonesboro, Arkansas. An independent institutional review board approved the protocol (RBCBC-2023-07) and all participants gave written informed consent. Enrollment ran from 5 February 2024 to 30 May 2025, and the last week 24 visit was on 18 November 2025.

##### Participants

Whole-blood donors aged 18 years or older were eligible if they had given 2 to 6 whole-blood donations in the prior 12 months and met all donation criteria on the day. We excluded donors with ferritin below 12 ng/mL (who were referred to their physician) or above 200 ng/mL, and those already taking supplemental iron, known to have hemochromatosis, or pregnant.

##### Randomization and blinding

Participants were assigned 1:1:1 to daily iron, alternate-day iron or placebo from a computer-generated list in permuted blocks of 6, stratified by sex and by donations in the prior 12 months (2-3 or 4-6). Kits were numbered by an outside pharmacy vendor. Participants, donor center staff, laboratory staff and investigators did not know the assignment. Treatment codes were released to the statisticians on 23 March 2026, after the database was locked on 20 March 2026.

##### Interventions

Daily iron was one ferrous gluconate capsule (38 mg elemental iron) every day. Alternate-day iron was the same capsule every other day, with a matching placebo capsule on the days between. Placebo was one matching capsule every day. Capsules were packed in dated blister cards and taken for 24 weeks from the index donation. Adherence was measured by pill count at each visit.

##### Follow-up and measurements

Participants attended at 8, 16 and 24 weeks and could donate at each visit if eligible. Blood for ferritin and hemoglobin was drawn before any donation. Ferritin was measured in one laboratory by chemiluminescent immunoassay. An independent medical monitor told participants if ferritin fell below 12 ng/mL and advised them to see their physician; participants who then took open-label iron stayed in the trial. Adverse events were recorded at each visit with a standard checklist.

##### Outcomes

The primary outcome was serum ferritin at week 24. Secondary outcomes were low iron stores (ferritin below 26 ng/mL) at week 24; low-hemoglobin deferral, defined as hemoglobin below 12.5 g/dL in women or 13.0 g/dL in men at any scheduled visit through week 24; and hemoglobin at week 24. We also compared ferritin at week 24 between alternate-day and daily iron. Safety outcomes were adverse events, with gastrointestinal events of particular interest, and serious adverse events.

##### Statistical analysis

\[Biostatistics to supply. Sample size has not been covered above.\]

#### Results

\[Biostatistics to supply\]

#### Discussion

\[KG to write after Results\]

#### Funding and conflicts of interest

Funded by the River Bluff Community Blood Center research fund. Capsules were bought at cost from a commercial supplier, which had no part in the design, conduct or reporting of the trial. The authors report no conflicts of interest.

#### References

1\. Cable RG, Glynn SA, Kiss JE, et al. Iron deficiency in blood donors: analysis of enrollment data from the REDS-II Donor Iron Status Evaluation (RISE) study. Transfusion. 2011;51:511-522.

2\. Cable RG, Glynn SA, Kiss JE, et al. Iron deficiency in blood donors: the REDS-II Donor Iron Status Evaluation (RISE) study. Transfusion. 2012;52:702-711.

3\. Kiss JE, Brambilla D, Glynn SA, et al. Oral iron supplementation after blood donation: a randomized clinical trial. JAMA. 2015;313:575-583.

4\. Mast AE, Bialkowski W, Bryant BJ, et al. A randomized, blinded, placebo-controlled trial of education and iron supplementation for mitigation of iron deficiency in regular blood donors. Transfusion. 2016;56:1588-1597.

5\. AABB. Updated strategies to limit or prevent iron deficiency in blood donors. Association Bulletin \#17-02. Bethesda, MD: AABB; 2017.

6\. Stoffel NU, Cercamondi CI, Brittenham G, et al. Iron absorption from oral iron supplements given on consecutive versus alternate days and as single morning doses versus twice-daily split dosing in iron-depleted women: two open-label, randomised controlled trials. Lancet Haematol. 2017;4:e524-e533.

7\. Stoffel NU, Zeder C, Brittenham GM, Moretti D, Zimmermann MB. Iron absorption from supplements is greater with alternate day than with consecutive day dosing in iron-deficient anemic women. Haematologica. 2020;105:1232-1239.
