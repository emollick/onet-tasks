# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FLCP\_Aim2\_analysis\_plan\_v1.2.docx

[Open the file](inputs/FLCP_Aim2_analysis_plan_v1.2.docx) · Word document, 39 KB

Finger Lakes Caregiver Panel, Waves 1 and 2  
Genesee Institute for Caregiving Studies  
Russell Warren, Senior Statistician. Version 1.2, November 4, 2026. Approved by R. Ortega and M. Boyd.

#### 1. Question

Do caregivers whose relative attends adult day services more often report fewer depressive symptoms six months later, given their symptoms at the start? Is the association stronger for caregivers who face more behavior problems?

Hypotheses: (H1) more days per week of adult day services go with a lower W2 CES-D-10 score; (H2) the association is stronger at higher levels of behavior problems. The panel is observational. Use of day services was not assigned.

#### 2. Cases

The analytic sample is every case interviewed at W2 with a valid W2 CES-D-10 score and valid values on every predictor in Model 4. Drop cases listwise. All four models, and Tables 3 to 7, use this same sample. Report the number lost at each step, and how many cases are missing on each predictor.

#### 3. Variables

Score the CES-D-10 and the support scale by the rules in the codebook. Predictors enter the models in blocks:

| **Block** | **Predictor**                    | **Coding in the models**                                                                                   |
|-----------|----------------------------------|------------------------------------------------------------------------------------------------------------|
| 1         | W1 CES-D-10                      | Total, 0–30                                                                                                |
| 1         | Age                              | Years                                                                                                      |
| 1         | Female                           | 1 = female, 0 = male                                                                                       |
| 1         | Race/ethnicity                   | Two dummies: Black; Hispanic or other. Reference: White. Codes 3 and 4 are combined because of their size. |
| 1         | Bachelor's degree or higher      | 1 = yes, 0 = no                                                                                            |
| 1         | Relationship                     | Two dummies: adult child; other. Reference: spouse or partner.                                             |
| 1         | Employed                         | 1 = full or part time, 0 = not                                                                             |
| 2         | Lives with care recipient        | 1 = yes, 0 = no                                                                                            |
| 2         | Hours of care                    | In units of 10 hours per week                                                                              |
| 2         | Dementia                         | 1 = yes, 0 = no                                                                                            |
| 2         | ADL help                         | 0–6                                                                                                        |
| 2         | Behavior problems                | 0–24, centered at the analytic sample mean                                                                 |
| 3         | Perceived support                | 1–4                                                                                                        |
| 3         | Adult day services               | Days per week, centered at the analytic sample mean                                                        |
| 4         | Day services × behavior problems | Product of the two centered variables                                                                      |

Household income is described but does not enter the models; too many cases refused it. Burden is the Aim 1 outcome and is not used here.

#### 4. Analyses and tables

**Table 1. Sample flow and reliability.** Counts from the released file to the analytic sample. Cronbach's alpha for the CES-D-10 at W1 and at W2 and for support, each on all cases in the file with every item answered at that wave, with the n.

**Table 2. Attrition.** Cases interviewed at W2 against cases not interviewed, on W1 characteristics: W1 CES-D-10 and every other predictor in Blocks 1 to 3, in original units. Use available cases.

**Table 3. Description of the analytic sample.** All cases, no use of day services (0 days) and any use. Rows: both CES-D-10 scores, percentage at 10 or above at each wave, every predictor in its original units, household income, self-rated health, and days per week among users.

**Table 4. Correlations.** Pearson correlations among W2 CES-D-10, W1 CES-D-10, days of day services, behavior problems, ADL help, hours of care, support and age.

**Table 5. Regression of W2 CES-D-10.** Ordinary least squares, Models 1 to 4, adding one block at a time. For each model: b, standard error, 95% confidence interval and p for every term; β for continuous predictors other than the product term; N, R², adjusted R², change in R² and the F test of the change.

**Table 6. Interaction and checks.** If the product term has p \< .05, give the slope of day services at behavior problems one SD below the mean, at the mean and one SD above, with standard errors, confidence intervals and tests. Then the checks on Model 4:

- variance inflation factors, a test for heteroscedasticity, and a check of the residuals;

- Model 4 again with HC3 standard errors;

- Model 4 again without cases whose Cook's distance exceeds 4/N. Keep the original centering. Say how many cases that removes.

**Table 7. Logistic regression.** W2 CES-D-10 at 10 or above (yes/no) on W1 CES-D-10, age, female, relationship (two dummies), behavior problems, support and days of day services. The shorter list keeps more than 10 events per predictor. Give odds ratios, 95% confidence intervals, p, number of events, −2 log likelihood and Nagelkerke R². Add the average predicted probability with day services set to 0 and to 3 days per week for everyone, other predictors as observed.

#### 5. Tests and reporting

- Two-sided tests, alpha .05. No adjustment for multiple tests; Tables 2 to 4 are descriptive.

- Group comparisons: Welch t test with Cohen's d (pooled SD) for means, Pearson chi-square without continuity correction and Cramér's V for percentages. Race/ethnicity is compared in the three groups used in the models, and the top two income categories are combined.

- Means, SDs, b and standard errors to two decimals; b and standard error for the product term to three. r, β, R² and alpha to two or three decimals, the same throughout a table. p to three decimals, or \< .001.

- Any software. No weights.

## FLCP\_W1W2\_analysis\_v3.csv

[Open the file](inputs/FLCP_W1W2_analysis_v3.csv) · CSV table, 39 KB

| caseid | source | w1date | w1mode | w2stat | w2date | cg\_age | cg\_sex | cg\_race | cg\_educ | cg\_employ | hhinc | srhealth | relation | coreside | carehrs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 1 | 09/15/2025 | 1 | 1 | 03/31/2026 | 67 | 1 | 1 | 3 | 3 | 2 | 3 | 1 | 1 | 60 |
| 1003 | 1 | 09/15/2025 | 2 | 1 | 03/30/2026 | 59 | 2 | 1 | 5 | 1 | 5 | 3 | 3 | 1 | 19 |
| 1005 | 1 | 09/16/2025 | 1 | 1 | 03/19/2026 | 48 | 1 | 1 | 4 | 4 | 3 | 2 | 3 | 0 | 17 |
| 1006 | 1 | 09/17/2025 | 1 | 1 | 04/02/2026 | 58 | 2 | 1 | 2 | 1 | 2 | 3 | 2 | 0 | 10 |
| 1007 | 1 | 09/19/2025 | 1 | 1 | 03/16/2026 | 86 | 1 | 1 | 3 | 3 | 5 | 4 | 1 | 1 | 30 |
| 1008 | 1 | 09/19/2025 | 1 | 1 | 03/19/2026 | 51 | 1 | 1 | 5 | 1 | 2 | 5 | 2 | 0 | 7 |
| 1009 | 1 | 09/22/2025 | 2 | 4 |   | 56 | 2 | 1 | 5 | 1 | 5 | 4 | 2 | 0 | 60 |
| 1010 | 1 | 09/23/2025 | 1 | 1 | 04/16/2026 | 76 | 2 | 2 | 4 | 3 | 4 | 3 | 1 | 1 | 55 |
| 1011 | 1 | 09/25/2025 | 1 | 4 |   | 59 | 1 | 1 | 5 | 1 | 3 | 3 | 2 | 1 | 60 |
| 1012 | 1 | 09/25/2025 | 1 | 1 | 03/26/2026 | 50 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | 0 | 12 |
| 1014 | 1 | 09/26/2025 | 1 | 1 | 03/23/2026 | 57 | 2 | 1 | 2 | 4 | 3 | 4 | 2 | 0 | 17 |
| 1015 | 1 | 09/29/2025 | 1 | 1 | 04/06/2026 | 46 | 2 | 3 | 3 | 2 | 2 | 3 | 3 | 0 | 20 |
| 1016 | 1 | 10/01/2025 | 1 | 1 | 04/01/2026 | 86 | 2 | 1 | 5 | 3 | 3 | 5 | 1 | 1 | 45 |
| 1017 | 1 | 10/02/2025 | 2 | 1 | 04/01/2026 | 67 | 2 | 1 | 2 | 1 | 4 | 3 | 2 | 1 | 60 |
| 1018 | 1 | 10/03/2025 | 1 | 1 | 04/07/2026 | 60 | 1 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 60 |
| 1019 | 1 | 10/06/2025 | 1 | 1 | 04/10/2026 | 72 | 1 | 1 | 1 | 3 | 2 | 4 | 1 | 1 | 80 |
| 1020 | 1 | 10/07/2025 | 2 | 1 | 04/13/2026 | 53 | 2 | 1 | 3 | 1 | 6 | 2 | 2 | 1 | 100 |
| 1021 | 1 | 10/07/2025 | 1 | 1 | 04/03/2026 | 73 | 2 | 1 | 4 | 3 | 4 | 3 | 3 | 0 | 13 |
| 1022 | 1 | 10/07/2025 | 2 | 1 | 04/06/2026 | 66 | 2 | 1 | 4 | 3 | 2 | 3 | 2 | 1 | 40 |
| 1023 | 1 | 10/07/2025 | 1 | 1 | 04/10/2026 | 45 | 2 | 1 | 2 | 2 | 2 | 3 | 2 | 1 | 55 |
| 1024 | 1 | 10/08/2025 | 2 | 4 |   | 80 | 2 | 1 | 2 | 3 | 1 | 2 | 1 | 1 | 110 |
| 1025 | 1 | 10/09/2025 | 1 | 1 | 05/11/2026 | 48 | 2 | 1 | 2 | 4 | 2 | 3 | 2 | 0 | 13 |
| 1026 | 1 | 10/09/2025 | 1 | 1 | 04/27/2026 | 79 | 1 | 1 | 4 | 3 | -9 | 3 | 1 | 1 | 35 |
| 1027 | 1 | 10/10/2025 | 1 | 1 | 04/10/2026 | 61 | 2 | 2 | 5 | 1 | -9 | 2 | 2 | 1 | 35 |
| 1028 | 1 | 10/10/2025 | 1 | 1 | 04/10/2026 | 62 | 2 | 1 | 3 | 3 | 3 | 2 | 1 | 1 | 80 |
| 1030 | 1 | 10/16/2025 | 1 | 1 | 04/20/2026 | 48 | 2 | 1 | 5 | 1 | 4 | 3 | 2 | 0 | 20 |
| 1032 | 1 | 10/20/2025 | 1 | 1 | 04/27/2026 | 64 | 2 | 4 | 2 | 3 | -8 | 3 | 3 | 0 | 20 |
| 1033 | 1 | 10/22/2025 | 1 | 1 | 04/20/2026 | 49 | 2 | 1 | 3 | 1 | 5 | 2 | 3 | 0 | 20 |
| 1034 | 1 | 10/23/2025 | 2 | 1 | 04/28/2026 | 79 | 2 | 2 | 5 | 3 | 4 | 3 | 1 | 1 | 85 |
| 1035 | 1 | 10/23/2025 | 1 | 4 |   | 42 | 1 | 1 | 2 | 1 | 2 | 3 | 2 | 0 | -9 |
| 1036 | 1 | 10/24/2025 | 2 | 1 | 04/27/2026 | 52 | 2 | 2 | 3 | 1 | 3 | 3 | 2 | 0 | 25 |
| 1037 | 1 | 10/28/2025 | 2 | 1 | 05/04/2026 | 65 | 2 | 3 | 3 | 3 | 3 | 4 | 1 | 1 | 75 |
| 1039 | 1 | 10/30/2025 | 1 | 1 | 04/27/2026 | 54 | 2 | 2 | 3 | 2 | 1 | 3 | 2 | 0 | -9 |
| 1040 | 1 | 10/30/2025 | 1 | 3 |   | 61 | 2 | 2 | 2 | 4 | 1 | 4 | 3 | 0 | 35 |
| 1041 | 1 | 10/31/2025 | 1 | 1 | 05/08/2026 | 71 | 1 | 1 | 5 | 3 | 3 | 4 | 3 | 1 | 25 |
| 1042 | 1 | 11/03/2025 | 2 | 1 | 05/14/2026 | 82 | 2 | 3 | 3 | 3 | 3 | 2 | 1 | 1 | 40 |
| 1043 | 1 | 11/03/2025 | 1 | 1 | 05/26/2026 | 51 | 2 | 2 | 2 | 2 | 1 | 3 | 2 | 1 | 40 |
| 1044 | 1 | 11/06/2025 | 1 | 1 | 05/13/2026 | 70 | 2 | 4 | 3 | 3 | 4 | 2 | 1 | 1 | 30 |
| 1045 | 1 | 11/06/2025 | 1 | 1 | 06/08/2026 | 54 | 2 | 1 | 1 | 4 | 2 | 4 | 2 | 1 | 100 |
| 1046 | 1 | 11/07/2025 | 1 | 1 | 05/14/2026 | 54 | 1 | 1 | 3 | 4 | 3 | 4 | 3 | 0 | 20 |
| 1047 | 1 | 11/10/2025 | 1 | 2 |   | 86 | 2 | 1 | 3 | 3 | 3 | 2 | 1 | 1 | 40 |
| 1048 | 1 | 11/10/2025 | 1 | 1 | 05/20/2026 | 45 | 2 | 1 | 2 | 1 | 4 | 3 | 2 | 0 | 5 |
| 1049 | 1 | 11/10/2025 | 2 | 1 | 05/20/2026 | 67 | 2 | 1 | 1 | 3 | 1 | 5 | 2 | 1 | 30 |
| 1050 | 1 | 11/11/2025 | 1 | 1 | 05/15/2026 | 67 | 2 | 1 | 4 | 3 | 1 | 4 | 1 | 1 | 45 |
| 1051 | 1 | 11/13/2025 | 2 | 1 | 05/26/2026 | 52 | 2 | 4 | 2 | 2 | -9 | 2 | 2 | 1 | 45 |
| 1053 | 1 | 11/14/2025 | 1 | 1 | 05/18/2026 | 50 | 2 | 1 | 3 | 1 | 3 | 3 | 2 | 1 | 25 |
| 1054 | 1 | 11/14/2025 | 1 | 3 |   | 35 | 2 | 2 | 2 | 4 | 2 | 3 | 3 | 1 | 45 |
| 1055 | 1 | 11/17/2025 | 1 | 1 | 06/03/2026 | 54 | 2 | 1 | 3 | 2 | 3 | 2 | 3 | 1 | 168 |
| 1056 | 1 | 11/17/2025 | 1 | 1 | 05/15/2026 | 50 | 2 | 4 | 4 | 1 | 5 | 2 | 2 | 0 | 30 |
| 1057 | 1 | 11/18/2025 | 1 | 3 |   | 51 | 2 | 1 | 1 | 1 | 2 | 3 | 2 | 1 | 17 |
| 1058 | 1 | 11/18/2025 | 1 | 1 | 05/26/2026 | 37 | 2 | 3 | 3 | 1 | 4 | 2 | 3 | 1 | 55 |
| 1059 | 1 | 11/19/2025 | 1 | 1 | 05/15/2026 | 62 | 2 | 2 | 1 | 3 | 1 | 1 | 2 | 0 | 9 |
| 1060 | 1 | 11/19/2025 | 1 | 1 | 05/28/2026 | 80 | 2 | 1 | 3 | 3 | 4 | 5 | 1 | 1 | 85 |
| 1061 | 1 | 11/20/2025 | 1 | 4 |   | 55 | 2 | 1 | 3 | 1 | 5 | 4 | 2 | 0 | 50 |
| 1062 | 1 | 11/21/2025 | 1 | 3 |   | 70 | 2 | 1 | 5 | 3 | 4 | 3 | 2 | 1 | 40 |
| 1063 | 1 | 11/24/2025 | 1 | 1 | 05/27/2026 | 46 | 2 | 1 | 5 | 4 | 4 | 2 | 3 | 1 | 25 |
| 1064 | 1 | 11/24/2025 | 1 | 1 | 05/29/2026 | 50 | 2 | 1 | 2 | 1 | 3 | 3 | 2 | 0 | -9 |
| 1065 | 1 | 11/25/2025 | 1 | 1 | 05/26/2026 | 78 | 1 | 1 | 4 | 3 | 4 | 3 | 1 | 1 | 168 |
| 1066 | 1 | 11/26/2025 | 1 | 1 | 05/29/2026 | 63 | 1 | 1 | 3 | 1 | 2 | 4 | 2 | 1 | 45 |

… (255 more rows and more columns in the original file)

## FLCP\_codebook\_v3.xlsx

[Open the file](inputs/FLCP_codebook_v3.xlsx) · Excel workbook, 10 KB

**Sheet: Variables**

| Variable | Label | Values | Missing codes | Wave | Notes |
|---|---|---|---|---|---|
| caseid | Case ID. First digit is recruitment source | 1001–4078 | None | – |   |
| source | Recruitment source | 1 Lockwood House Adult Day, Rochester<br>2 Pine Harbor Adult Day, Greece<br>3 Caregiver support groups (county list)<br>4 Physician and clinic referral | None | – | Sources 1 and 2 recruited from inquiry lists as well as current members, so not every case from them used day services. |
| w1date | Date of W1 interview | mm/dd/yyyy | None | W1 |   |
| w1mode | Mode of W1 interview | 1 Telephone<br>2 In person | None | W1 | All W2 interviews were by telephone. |
| w2stat | W2 outcome | 1 Interviewed<br>2 Refused<br>3 Not located<br>4 Care recipient died or moved to a nursing facility | None | W2 | Code 4 was not eligible for the W2 interview under the protocol. |
| w2date | Date of W2 interview | mm/dd/yyyy | Blank if w2stat is not 1 | W2 |   |
| cg\_age | Caregiver age in years | 29–93 | None | W1 |   |
| cg\_sex | Caregiver sex | 1 Male<br>2 Female | None | W1 |   |
| cg\_race | Caregiver race/ethnicity | 1 White, non-Hispanic<br>2 Black, non-Hispanic<br>3 Hispanic, any race<br>4 Other or multiple, non-Hispanic | -8 Refused; -9 Don't know | W1 |   |
| cg\_educ | Highest education completed | 1 Less than high school<br>2 High school or GED<br>3 Some college or associate degree<br>4 Bachelor's degree<br>5 Graduate or professional degree | -8 Refused; -9 Don't know | W1 |   |
| cg\_employ | Employment | 1 Full time<br>2 Part time<br>3 Retired<br>4 Not working, other | None | W1 |   |
| hhinc | Household income before taxes, last year | 1 Under \$25,000<br>2 \$25,000–49,999<br>3 \$50,000–74,999<br>4 \$75,000–99,999<br>5 \$100,000–149,999<br>6 \$150,000 or more | -8 Refused; -9 Don't know | W1 |   |
| srhealth | Self-rated health | 1 Excellent<br>2 Very good<br>3 Good<br>4 Fair<br>5 Poor | -8 Refused; -9 Don't know | W1 |   |
| relation | Caregiver's relationship to care recipient | 1 Spouse or partner<br>2 Adult child (includes step and in-law)<br>3 Other relative or friend | None | W1 |   |
| coreside | Lives with care recipient | 0 No<br>1 Yes | None | W1 |   |
| carehrs | Hours of care in a usual week | 4–168 | -8 Refused; -9 Don't know | W1 | 168 is a valid answer: "all the time." 17 cases. |
| cr\_age | Care recipient age in years | 60–101 | None | W1 |   |
| cr\_sex | Care recipient sex | 1 Male<br>2 Female | None | W1 |   |
| cr\_dem | Dementia diagnosis, caregiver report | 0 No<br>1 Yes | None | W1 |   |
| adl | Number of ADLs needing hands-on help | 0–6 | None | W1 | Scored at data management. Higher = more help needed. |
| behav | Behavior problems score, past week | 0–24 (8 behaviors, each 0–3) | None | W1 | Scored at data management. Higher = more frequent problems. |
| burden | Caregiver burden, 12-item short form | 0–48 | -8 Refused; -9 Don't know | W1 | Scored at data management. Aim 1 outcome. |
| ss1 | Support: "There is someone I can talk to about how caregiving is going." | 1 Strongly disagree<br>2 Disagree<br>3 Agree<br>4 Strongly agree | -8 Refused; -9 Don't know | W1 |   |
| ss2 | Support: "If I were sick, someone would step in for me." | 1 Strongly disagree<br>2 Disagree<br>3 Agree<br>4 Strongly agree | -8 Refused; -9 Don't know | W1 |   |
| ss3 | Support: "Family or friends check on how I am doing." | 1 Strongly disagree<br>2 Disagree<br>3 Agree<br>4 Strongly agree | -8 Refused; -9 Don't know | W1 |   |
| ss4 | Support: "I have to handle most problems by myself." | 1 Strongly disagree<br>2 Disagree<br>3 Agree<br>4 Strongly agree | -8 Refused; -9 Don't know | W1 | Negatively worded. As asked; not reversed in the file. |
| ss5 | Support: "There is someone who can give me advice I trust." | 1 Strongly disagree<br>2 Disagree<br>3 Agree<br>4 Strongly agree | -8 Refused; -9 Don't know | W1 |   |
| ss6 | Support: "I have people I can relax with." | 1 Strongly disagree<br>2 Disagree<br>3 Agree<br>4 Strongly agree | -8 Refused; -9 Don't know | W1 |   |
| cd1\_1 | CES-D-10, W1: "I was bothered by things that usually don't bother me." | 0 Rarely or none of the time (less than 1 day)<br>1 Some or a little of the time (1–2 days)<br>2 Occasionally or a moderate amount of time (3–4 days)<br>3 Most or all of the time (5–7 days) | -8 Refused; -9 Don't know | W1 |   |
| cd1\_2 | CES-D-10, W1: "I had trouble keeping my mind on what I was doing." | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| cd1\_3 | CES-D-10, W1: "I felt depressed." | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| cd1\_4 | CES-D-10, W1: "I felt that everything I did was an effort." | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| cd1\_5 | CES-D-10, W1: "I felt hopeful about the future." | As cd1\_1 | -8 Refused; -9 Don't know | W1 | Positively worded. As asked; not reversed in the file. |
| cd1\_6 | CES-D-10, W1: "I felt fearful." | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| cd1\_7 | CES-D-10, W1: "My sleep was restless." | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| cd1\_8 | CES-D-10, W1: "I was happy." | As cd1\_1 | -8 Refused; -9 Don't know | W1 | Positively worded. As asked; not reversed in the file. |
| cd1\_9 | CES-D-10, W1: "I felt lonely." | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| cd1\_10 | CES-D-10, W1: "I could not "get going."" | As cd1\_1 | -8 Refused; -9 Don't know | W1 |   |
| ads\_days | Adult day services, mean days per week from W1 to W2 | 0.0–4.5, one decimal | None | W1–W2 | From program attendance records, not self-report. For cases not interviewed at W2, the mean runs to the date the case left the panel. 0.0 = no use. |
| cd2\_1 | CES-D-10, W2: "I was bothered by things that usually don't bother me." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_2 | CES-D-10, W2: "I had trouble keeping my mind on what I was doing." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_3 | CES-D-10, W2: "I felt depressed." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_4 | CES-D-10, W2: "I felt that everything I did was an effort." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_5 | CES-D-10, W2: "I felt hopeful about the future." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 | Positively worded. As asked; not reversed in the file. |
| cd2\_6 | CES-D-10, W2: "I felt fearful." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_7 | CES-D-10, W2: "My sleep was restless." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_8 | CES-D-10, W2: "I was happy." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 | Positively worded. As asked; not reversed in the file. |
| cd2\_9 | CES-D-10, W2: "I felt lonely." | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |
| cd2\_10 | CES-D-10, W2: "I could not "get going."" | As cd1\_1 | -7 Not interviewed at W2; -8 Refused; -9 Don't know | W2 |   |

**Sheet: Scales**

| Scale | Items or variable | Scoring | Range | Direction | Missing items |
|---|---|---|---|---|---|
| CES-D-10 (W1, W2) | cd1\_1–cd1\_10<br>cd2\_1–cd2\_10 | Sum of 10 items after reversing items 5 and 8 (3 minus value) | 0–30 | Higher = more depressive symptoms. 10 or more is the usual screening cut point. | Score if at least 8 of 10 items are answered: mean of answered items × 10. Otherwise missing. Do not round. |
| Perceived support | ss1–ss6 | Mean of 6 items after reversing item 4 (5 minus value) | 1–4 | Higher = more support | Score if at least 5 of 6 items are answered: mean of answered items. Otherwise missing. |
| ADL help | adl | Already scored | 0–6 | Higher = more help needed | No missing |
| Behavior problems | behav | Already scored | 0–24 | Higher = more problems | No missing |
| Caregiver burden | burden | Already scored | 0–48 | Higher = more burden | -9 if fewer than 11 of 12 items answered |

**Sheet: Releases**

| Release | Date | Changes |
|---|---|---|
| v1 | 04/10/2026 | W1 only. Used for Aim 1. |
| v2 | 10/12/2026 | W2 interviews and ads\_days added. |
| v3 | 10/28/2026 | Two cases removed at the participants' request (316 to 314). Late attendance records from Pine Harbor added to ads\_days. Range, skip and duplicate checks complete. File locked. |

## README\_v3.txt

[Open the file](inputs/README_v3.txt) · text, 1 KB

```
FINGER LAKES CAREGIVER PANEL (FLCP)
Analysis file, Waves 1 and 2, release v3
Andre Peterson, Data Manager            October 28, 2026

File       FLCP_W1W2_analysis_v3.csv
Layout     One row per caregiver, comma delimited, names in row 1
Cases      314
Variables  49
Codebook   FLCP_codebook_v3.xlsx

W1 interviews   09/15/2025 to 02/27/2026
W2 interviews   03/13/2026 to 10/02/2026

W2 outcome (w2stat)
  1  Interviewed                          249
  2  Refused                               23
  3  Not located                           20
  4  Died or moved to nursing facility     22
     Total                                314

To confirm the file read in correctly (all 314 cases, before any recoding)
  cg_age     mean 62.67
  behav      mean 7.68
  ads_days   mean 1.23, zero for 129 cases

Notes
- Missing codes are negative numbers in every field except w2date, which is
  blank when there was no W2 interview.
- CES-D-10 and support items are as the respondent answered them. Nothing
  has been reversed or totaled. ADL, behavior and burden are scored.
- Three W2 interviews broke off during the CES-D-10. They stay coded
  w2stat = 1 and the unasked items are -8.
- The file is locked. Do not edit it; make recodes in your own syntax.
```
