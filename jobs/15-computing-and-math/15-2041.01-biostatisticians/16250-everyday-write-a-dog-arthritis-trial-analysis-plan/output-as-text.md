# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ARV-2603\_SAP\_v1.0\_draft.docx

[Open the file](output/ARV-2603_SAP_v1.0_draft.docx) · Word document, 72 KB

**STATISTICAL ANALYSIS PLAN**

| Study number                 | ARV-2603 (sponsor reference MAH-214-F02; INAD file I-013562)                                                                                                                                                                                          |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Study title                  | A Multi-Site, Randomized, Masked, Placebo-Controlled Field Study of the Effectiveness and Safety of MAH-214 Chewable Tablets, Administered Orally Once Daily for 56 Days, for the Control of Pain Associated With Osteoarthritis in Client-Owned Dogs |
| Protocol version and date    | Version 3.0, 14 August 2026 (incorporates Amendments 1 and 2)                                                                                                                                                                                         |
| Sponsor                      | Merrow Animal Health, Inc., 11400 Renner Ridge Parkway, Lenexa, KS 66219                                                                                                                                                                              |
| SAP version, status and date | Version 1.0, draft for sponsor review, 23 October 2026                                                                                                                                                                                                |
| Prepared by                  | Study biostatistician                                                                                                                                                                                                                                 |

##### Approval

| **Role**               | **Name**              | **Signature** | **Date** |
|------------------------|-----------------------|---------------|----------|
| Study biostatistician  |                       |               |          |
| Study director         | Fatima Begay, DVM, MS |               |          |
| Sponsor statistician   | Julia Howard, PhD     |               |          |
| Sponsor representative | Sophia Lockhart, DVM  |               |          |

##### Revision history

| **Version** | **Date**        | **Author**            | **Summary of change**                                                              |
|-------------|-----------------|-----------------------|------------------------------------------------------------------------------------|
| 1.0 draft   | 23 October 2026 | Study biostatistician | First draft, for review by the sponsor and the study director. No earlier version. |

**Contents**

**1 Introduction 4**

**2 Objectives, variables and hypotheses 4**

**3 Study design 5**

> 3.1 Overview and schedule 5
>
> 3.2 Randomization and masking 6
>
> 3.3 Sample size 6

**4 Analysis populations 6**

> 4.1 Definitions and use 7
>
> 4.2 Treatment failures 7
>
> 4.3 Evaluable Population: order of the rules 7
>
> 4.4 Terms used in the steps 8
>
> 4.5 Result in the All-Treated Population 9
>
> 4.6 Kinds of deviation seen so far 9

**5 General conventions 10**

> 5.1 Presentation and significance 10
>
> 5.2 Baseline, study day and analysis visits 11
>
> 5.3 Missing data and partial dates 11
>
> 5.4 Sites 12
>
> 5.5 Multiplicity 12

**6 Study conduct and baseline 12**

> 6.1 Disposition 12
>
> 6.2 Protocol deviations 13
>
> 6.3 Demographic and baseline characteristics 13
>
> 6.4 Exposure and dosing compliance 13
>
> 6.5 Concomitant treatments 14

**7 Effectiveness analyses 14**

> 7.1 Primary analysis 14
>
> 7.2 Sensitivity and supportive analyses of the primary variable 15
>
> 7.3 Secondary variables 16
>
> 7.4 Other analyses 17

**8 Safety analyses 17**

> 8.1 Adverse events 18
>
> 8.2 Clinical pathology 18
>
> 8.3 Body weight, vital signs and physical examination 18

**9 Interim analysis, masked data review, database lock and unmasking 19**

**10 Changes from the protocol 19**

> 10.1 Differences from and additions to the protocol 19
>
> 10.2 Choices made in this plan where the documents are silent 21
>
> 10.3 Data needed beyond data specification version 1.2 22

**11 Software, programming and quality control 22**

**12 References 23**

**Appendix A Derived variables 24**

**Appendix B List of tables, figures and listings 26**

##### Abbreviations

| **Abbreviation** | **Meaning**                                              |
|------------------|----------------------------------------------------------|
| AE               | Adverse event                                            |
| CBPI             | Canine Brief Pain Inventory (the owner questionnaire)    |
| CI               | Confidence interval                                      |
| CMH              | Cochran-Mantel-Haenszel                                  |
| EDC              | Electronic data capture                                  |
| ET               | Early termination (visit)                                |
| GLMM             | Generalized linear mixed model                           |
| INAD             | Investigational new animal drug                          |
| KR               | Kenward-Roger (denominator degrees of freedom)           |
| LSM              | Least squares mean                                       |
| NSAID            | Non-steroidal anti-inflammatory drug                     |
| OA               | Osteoarthritis                                           |
| PIS              | Pain Interference Score (CBPI items Q5 to Q10)           |
| PSS              | Pain Severity Score (CBPI items Q1 to Q4)                |
| QoL              | Overall quality of life (CBPI item Q11)                  |
| RSPL             | Residual (restricted) subject-specific pseudo-likelihood |
| SAP              | Statistical Analysis Plan                                |
| SD, SE           | Standard deviation, standard error                       |
| SOC, PT          | System organ class, preferred term (VeDDRA)              |
| VeDDRA           | Veterinary Dictionary for Drug Related Affairs           |

#### 1 Introduction

This plan sets out the statistical analysis of Study ARV-2603 in enough detail for it to be programmed and checked without reference to other documents. It is approved before the masked data review and before the database is locked. It was written without access to treatment codes or to results by treatment.

**Table 1. Source documents and how they are cited**

| **Cited as**       | **Document**                                                            | **Version and date**                             |
|--------------------|-------------------------------------------------------------------------|--------------------------------------------------|
| P + section        | Clinical field study protocol ARV-2603                                  | Version 3.0, 14 August 2026 (Amendments 1 and 2) |
| M + item           | Minutes of the statistics call, Merrow Animal Health and Ault Ridge     | 24 September 2026, approved 28 September 2026    |
| E + item           | E-mail from Dr. J. Howard settling items 14, 15 and 16 of the minutes   | 1 October 2026                                   |
| Data specification | ARV-2603 Data Specification (datasets in library RAW)                   | Version 1.2, 24 August 2026                      |
| Status listing     | Masked status listing, used only for the kinds of deviation seen so far | Data as of 2 October 2026                        |
| C + number         | A choice made in this plan where the documents above are silent         | Section 10.2                                     |

The minutes and the e-mail add to Section 12 of the protocol and take precedence over it for the analysis. This plan takes precedence over all three once it is signed. Every addition to or difference from the protocol is listed in Section 10. The conduct of the study remains governed by the protocol; in particular, the protocol visit windows continue to apply at the sites.

#### 2 Objectives, variables and hypotheses

**Primary objective.** To demonstrate the effectiveness of MAH-214 chewable tablets, given once daily at a minimum dose of 2 mg/kg, compared with placebo, for the control of pain associated with osteoarthritis in dogs after 28 days of treatment, as assessed by the owner.

**Secondary objectives.** To evaluate whether effectiveness is maintained to Day 56; change over time in pain severity, pain interference and overall quality of life as assessed by the owner; change in the orthopedic examination as assessed by the investigator; and safety under field conditions of use.

**Treatment success** on a given day is a decrease from Day 0 of at least 1 in PSS **and** a decrease from Day 0 of at least 2 in PIS, in a dog that is not a treatment failure under Section 4.2. A dog that meets only one of the two criteria is not a success. The same definition has been studied for the CBPI in published work (references 1 and 2).

**Table 2. Variables**

| **Variable**                                                                            | **Role**                       | **Method**            |
|-----------------------------------------------------------------------------------------|--------------------------------|-----------------------|
| Treatment success on Day 28                                                             | Primary                        | 7.1; supported by 7.2 |
| Treatment success on Day 56                                                             | Secondary; fixed sequence, 1st | 7.3.1                 |
| Change from Day 0 in PIS on Day 28                                                      | Secondary; fixed sequence, 2nd | 7.3.2                 |
| Change from Day 0 in Orthopedic Total Score on Day 28                                   | Secondary; fixed sequence, 3rd | 7.3.3                 |
| Change from Day 0 in PIS on Days 14, 42 and 56, and in Orthopedic Total Score on Day 56 | Secondary; nominal p-values    | 7.3.2, 7.3.3          |
| Change from Day 0 in PSS on Days 14, 28, 42 and 56                                      | Secondary; nominal p-values    | 7.3.4                 |
| Overall quality of life: categories on all days; improvement on Days 28 and 56          | Secondary; nominal p-values    | 7.3.5                 |
| Time to first use of rescue analgesia                                                   | Secondary; descriptive         | 7.3.6                 |
| Adverse events, clinical pathology, body weight, vital signs, physical examination      | Safety; descriptive            | 8                     |

Hypotheses are stated for the four confirmatory tests only. Each is tested two-sided at the 5% level, in the order shown (Section 5.5). T is MAH-214 and P is placebo; π is the probability of success and μ the mean change from Day 0 (a negative change is an improvement).

**Table 3. Confirmatory hypotheses**

| **Order**     | **Variable**                          | **Null hypothesis**                     | **Alternative** | **Result in favor of MAH-214** |
|---------------|---------------------------------------|-----------------------------------------|-----------------|--------------------------------|
| Primary       | Success, Day 28                       | Odds ratio of success T:P = 1 (πT = πP) | Odds ratio ≠ 1  | Odds ratio \> 1                |
| 1st secondary | Success, Day 56                       | Odds ratio of success T:P = 1           | Odds ratio ≠ 1  | Odds ratio \> 1                |
| 2nd secondary | PIS change, Day 28                    | μT − μP = 0                             | μT − μP ≠ 0     | μT − μP \< 0                   |
| 3rd secondary | Orthopedic Total Score change, Day 28 | μT − μP = 0                             | μT − μP ≠ 0     | μT − μP \< 0                   |

**Effectiveness is demonstrated** if, in the primary analysis (Section 7.1), the two-sided p-value for treatment is below 0.05 and the odds ratio is greater than 1 \[P 12.4\]. No sensitivity, supportive or secondary result can replace or overturn that conclusion.

#### 3 Study design

##### 3.1 Overview and schedule

This is a multi-site, randomized, masked, placebo-controlled, parallel-group field study in client-owned dogs with osteoarthritis, at 12 veterinary practices (Sites 01 to 12; Sites 11 and 12 were added by Amendment 2). Dogs are assigned 2:1 to MAH-214 or matching placebo and treated once daily by mouth for 56 days. A total of 210 dogs will be randomized (140 MAH-214, 70 placebo), with at most 30 at any one site and one per household. The experimental unit is the dog. Withdrawn dogs are not replaced.

Tablets are given whole, by body weight: 5.0 to 10.0 kg, 1 × 20 mg; 10.1 to 25.0 kg, 1 × 50 mg; 25.1 to 50.0 kg, 1 × 100 mg; 50.1 to 75.0 kg, 1 × 100 mg and 1 × 50 mg. The first dose is given at the clinic on Day 0 after all Day 0 assessments. On Day 28 the dog is re-weighed, the first bottle is returned, and the Day 28 dose is given at the clinic from a new bottle. No dose is given on the day of the Day 56 visit.

**Table 4. Schedule of assessments used in the analysis**

| **Visit (code)**      | **Scheduling window** | **Owner questionnaire** | **Orthopedic exam** | **Physical exam, weight** | **Clinical pathology** | **Tablets**     |
|-----------------------|-----------------------|-------------------------|---------------------|---------------------------|------------------------|-----------------|
| Screening (SCR)       | Day −14 to 0          |                         |                     | X                         | X                      |                 |
| Day 0 (D0)            | Day of first dose     | X                       | X                   | X                         |                        | Dispense        |
| Day 14 (D14)          | Day 12 to 16          | X                       |                     | X                         |                        |                 |
| Day 28 (D28)          | Day 25 to 31          | X                       | X                   | X                         | X                      | Count, dispense |
| Day 42 (D42), at home | Day 39 to 45          | X                       |                     |                           |                        |                 |
| Day 56 (D56)          | Day 53 to 59          | X                       | X                   | X                         | X                      | Count           |

Adverse events, concomitant treatments and rescue analgesia are recorded from Day 0 (concomitant treatments from screening) to the end of study. A dog withdrawn early has the Day 56 procedures wherever possible, recorded as an early termination visit (ET). Dogs enrolled before and after Amendment 2 are analyzed together. The Day 28 scheduling window was ±2 days before the amendment and is ±3 days after it; this affects only what is listed as a deviation, not the analysis \[M 6\].

##### 3.2 Randomization and masking

Each site has its own randomization schedule, 2:1 in blocks of three in order of enrollment, generated in SAS PROC PLAN by a statistician with no other role in the study. **The treatment code is held by the sponsor’s clinical supplies group.** It is released only after database lock (Section 9). A number once assigned is not used again, even if the dog is never dosed.

Owners, investigators, examining veterinarians, the monitor, the data manager and the study biostatistician are masked. One treatment dispenser per site, who makes no assessments, dispenses bottles labelled with the animal number and knows the code letter on them. A single dog may be unmasked in an emergency; this is reported to the study director within 24 hours. Until the code is released, programs are written and tested with a dummy treatment variable.

##### 3.3 Sample size

With 120 dogs on MAH-214 and 60 on placebo evaluable for effectiveness, a two-sided test at the 5% level has at least 80% power to detect a difference between success rates of 52% on MAH-214 and 30% on placebo. To allow for about 14% of dogs being not evaluable, 210 dogs (140 and 70) are randomized \[P 12.2\].

**Assumptions.** The calculation is for a comparison of two independent proportions; it was reproduced for this plan as 81% with the Pearson chi-square test without continuity correction. It makes no allowance for variation between sites in the treatment effect, which the primary model includes, so the power of the primary analysis will be somewhat lower if such variation is present. The rates are close to those seen in the dose-selection study MAH-214-F01 (28-day success 53% on 2 mg/kg and 29% on placebo). The sample size is not re-estimated.

#### 4 Analysis populations

Section 4.1 defines the populations, 4.2 the treatment failures, and 4.3 the order in which the rules are applied. Applied in that order, the rules place every dog without further judgment. Dogs are assigned one by one at the masked data review meeting (Section 9), not in this plan \[M 12\].

##### 4.1 Definitions and use

**Table 5. Analysis populations**

| **Population**                  | **Definition**                                                                                                           | **Treatment group**                                                                   | **Used for**                                                                                                               |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| All Randomized                  | All dogs given an animal number and a randomization date, dosed or not.                                                  | As randomized                                                                         | Disposition, deviations, reasons for exclusion, listings                                                                   |
| **Evaluable, Day 28** (primary) | Dogs that pass Section 4.3 for Day 28 \[P 12.3, M 2 to 7\].                                                              | As randomized                                                                         | Primary analysis and its covariate-adjusted analysis; PSS, PIS and QoL on Days 14 and 28; Orthopedic Total Score on Day 28 |
| **Evaluable, Day 56**           | Dogs that pass Section 4.3 for Day 56. Decided separately: a dog can be in one Evaluable set and not the other \[E 16\]. | As randomized                                                                         | Success on Day 56; PSS, PIS and QoL on Days 42 and 56; Orthopedic Total Score on Day 56                                    |
| All-Treated                     | All randomized dogs that received at least one dose \[M 8\].                                                             | As randomized                                                                         | Sensitivity analysis of the primary variable; time to first rescue; baseline                                               |
| Safety                          | All dogs that received at least one dose \[P 12.3\].                                                                     | As treated: the product taken on the greater number of days; MAH-214 if equal \[C24\] | Exposure, compliance, concomitant treatments and all safety variables                                                      |

The All-Treated and Safety Populations contain the same dogs and differ only in the treatment group used. A randomized dog that was never dosed is in neither, nor in either Evaluable set; it appears in the disposition table and the listings.

##### 4.2 Treatment failures

A dog is a treatment failure on Day 28, or on Day 56, **whatever its scores**, if either rule applies. The reference date is the date of the visit in question (VISIT.VISDT). If that visit was not held, it is Day 33 for Day 28 and Day 61 for Day 56, the last day on which the questionnaire would have been accepted \[C4\].

**Table 6. Failure rules**

| **Rule**                                          | **Failure on Day 28**                                                                       | **Failure on Day 56**                                                                                |
|---------------------------------------------------|---------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **F1** Rescue \[M 2, E 16\]                       | First rescue on or before the Day 28 reference date, including the day of the visit itself. | First rescue on or before the Day 56 reference date, including the day of the visit itself.          |
| **F2** Withdrawal for reason code 1 \[M 3, E 16\] | Withdrawn for lack of effectiveness or worsening OA on or before the Day 28 reference date. | Withdrawn for that reason on or before the Day 56 visit, or on any date if no Day 56 visit was held. |

- Rescue is any product given for OA pain (CM.CMINDC = R), whether or not it is one of the three named in the protocol, and whether or not it was later stopped \[C6\].

- The **failure date** is the earlier of the first rescue date and the date of withdrawal for code 1, counting only events that make the dog a failure on the day in question.

- Withdrawal for any other reason, including an adverse event, death or euthanasia, is not a failure in the Evaluable Population \[M 3\]. The recorded primary reason code decides.

##### 4.3 Evaluable Population: order of the rules

Take the steps in order, once for Day 28 and once for Day 56. Stop at the first step that gives “Out” or “In”. The step number and reason of the first “Out” are recorded in POP.EXRSN28 or POP.EXRSN56.

**Table 7. Assignment to the Evaluable Population**

[TABLE]

A missing, late or otherwise unusable Day 28 questionnaire has no bearing on the Day 56 set \[E 16\].

##### 4.4 Terms used in the steps

**Entry criteria that affect effectiveness (step 2) \[C3\].** A dog fails step 2 if any of these was not met:

- OA signs for at least 4 weeks, with radiographic confirmation in at least one joint;

- Day 0 PSS of at least 2 and Day 0 PIS of at least 2, recalculated from the items by the rule in Section 5.3 and compared unrounded, whatever was entered in ENR.ELIGYN. A Day 0 score that cannot be calculated does not meet the criterion. The Day 0 questionnaire must have been completed no later than the day of the first dose;

- body weight 5.0 to 75.0 kg on Day 0 (outside this range the intended dose cannot be given);

- no lameness from neurologic disease, recent cruciate rupture, joint infection, immune-mediated arthritis or neoplasia; no orthopedic surgery within 6 months or planned during the study;

- washout of every medication and therapy in protocol Section 9.1;

- no previous enrollment in a study of MAH-214, and no dog of the same household already enrolled.

The remaining criteria (age, general health, reproductive status, screening clinical pathology) are taken not to affect effectiveness. A breach of these is reported as a deviation and does not exclude the dog.

**Withheld medication (step 4) \[M 7, C5\].** Any record with CM.CMINDC other than R, use on or after Day 0, and CMCLASS of NSAID, STEROID, ANTINGF, OPIOID, GABA or PSGAG. A single dose is enough. “Systemic” means every route except topical on the skin, ophthalmic and otic; intra-articular injection counts. A physical therapy (CMCLASS = PHYSIO) started on or after Day 0 for a reason other than OA pain is treated in the same way. This use is not rescue and not a failure.

**Wrong bottle (steps 5 and 6) \[C10\].** A bottle labelled with another animal number, or of a strength that gives the dog less than 2 mg/kg at the weight recorded at dispensing. While the study is masked its contents must be presumed to differ from the assigned treatment. Doses from it therefore do not count as taken in the compliance calculation, though they remain expected. A short error, corrected early, leaves the dog evaluable; a long one takes compliance below 80%; an error in the week to which the questionnaire refers excludes the dog through step 6.

##### 4.5 Result in the All-Treated Population

Every dog in the All-Treated Population has a Day 28 result \[M 8\]:

- **failure** if F1 or F2 applies;

- otherwise **from the scores** of the Day 28 questionnaire (VISIT = D28) if one was obtained and the Day 0 and Day 28 PSS and PIS can all be calculated, whoever completed it and on whatever day;

- **failure** in every other case. This includes every dog withdrawn before Day 28 for an adverse event or any other reason with no Day 28 questionnaire.

Eligibility, compliance, withheld medication and dispensing errors are not considered in this population.

##### 4.6 Kinds of deviation seen so far

Table 8 shows how the rules settle each kind of event in the status listing. It is an aid to reading Table 7, which governs. “As scored” means that the success criteria are applied to the questionnaire. Where a cell says “Out” or “In”, it is assumed that nothing else applies; a dog that is a failure under F1 or F2 is always taken through step 8.

**Table 8. How the rules settle the events seen so far**

| **Event (deviation category)**                                                                      | **Evaluable, Day 28**                                | **Evaluable, Day 56**                   | **All-Treated, Day 28 result**            |
|-----------------------------------------------------------------------------------------------------|------------------------------------------------------|-----------------------------------------|-------------------------------------------|
| Randomized, never dosed (OT)                                                                        | Out (step 1)                                         | Out (step 1)                            | Not in the population                     |
| Day 0 PSS or PIS below 2, found after dosing (EL)                                                   | Out (step 2)                                         | Out (step 2)                            | As scored                                 |
| Day 28 visit outside the ±3-day window, questionnaire completed on Day 23 to 33 (VW)                | In, as scored                                        | No effect                               | As scored                                 |
| Day 28 questionnaire completed before Day 23 or after Day 33 (VW)                                   | Out (step 10)                                        | No effect                               | As scored                                 |
| Tablets ran out before a late visit (VW)                                                            | Days without a tablet count as missed doses (step 5) | Same, over the whole period             | As scored                                 |
| Day 28 visit missed, dog continues (VW)                                                             | Out (step 9)                                         | No effect                               | Failure                                   |
| Day 14 or Day 42 visit missed (VW)                                                                  | No effect                                            | No effect                               | No effect                                 |
| Day 56 visit outside the ±3-day window, questionnaire completed on Day 51 to 61 (VW)                | No effect                                            | In, as scored                           | No effect                                 |
| One of the six PIS items blank on Day 28 (QR)                                                       | In; PIS is the mean of five items                    | No effect                               | As scored                                 |
| Two of the four PSS items blank on Day 28 (QR)                                                      | Out (step 12)                                        | No effect                               | Failure                                   |
| Day 28 questionnaire completed by another person (QR)                                               | Out (step 11)                                        | No effect                               | As scored                                 |
| Withheld medication, not for OA pain, on or before the Day 28 visit (CM)                            | Out (step 4)                                         | Out (step 4)                            | As scored                                 |
| Withheld medication, not for OA pain, after the Day 28 visit and on or before the Day 56 visit (CM) | No effect                                            | Out (step 4)                            | No effect                                 |
| Compliance to Day 28 outside 80% to 120% (DC)                                                       | Out (step 5)                                         | Judged on Day 0 to Day 56 as one period | As scored                                 |
| Bottle not returned (DC)                                                                            | Compliance from the diary (step 5)                   | Same                                    | As scored                                 |
| Bottle of another dog dispensed, later replaced (DI)                                                | Those doses count as not taken (steps 5 and 6)       | Same                                    | As scored, as randomized. Safety: see C24 |
| Rescue on or before the Day 28 visit                                                                | In, as a failure                                     | In, as a failure                        | Failure                                   |
| Rescue after the Day 28 visit and on or before the Day 56 visit                                     | In, as scored                                        | In, as a failure                        | As scored                                 |
| Withdrawal for code 1 before the Day 28 visit                                                       | In, as a failure                                     | In, as a failure                        | Failure                                   |
| Withdrawal for code 1 after the Day 28 visit                                                        | In, as scored                                        | In, as a failure                        | As scored                                 |
| Withdrawal for an adverse event, loss to follow-up or other reason, no Day 28 questionnaire         | Out (step 9)                                         | Out (step 9)                            | Failure                                   |
| Withdrawal, death or euthanasia for a reason other than code 1, after the Day 28 visit              | In, as scored                                        | Out (step 9)                            | As scored                                 |

A deviation of a kind not named in Sections 4.2 to 4.4 does not exclude a dog \[C12\]. If the masked data review finds a new kind that it considers likely to affect the evaluation of effectiveness, this plan is amended and the amendment signed before the database is locked.

#### 5 General conventions

##### 5.1 Presentation and significance

- Continuous variables: number of dogs, mean, SD, median, minimum and maximum. Categorical variables: number and percentage, with the denominator shown.

- Decimals: PSS and PIS, all statistics to 2 decimals. Other variables, mean and median to one more decimal than recorded, SD to two more, minimum and maximum as recorded. Percentages to 1 decimal. Odds ratios and confidence limits to 2 decimals.

- P-values to 4 decimals, with “\< 0.0001” where smaller. Significance is judged on the unrounded value (p \< 0.05).

- Tests are two-sided at the 5% level and confidence intervals are 95%. There are no tests on baseline or safety variables. P-values outside the primary analysis and the fixed sequence are labelled “nominal”.

- Treatment columns are MAH-214, placebo and, for disposition, baseline and safety tables, total. Differences are MAH-214 minus placebo and odds ratios are MAH-214 to placebo.

- Criteria, thresholds and ranges are applied to unrounded values. Only to remove computer representation error, a value is rounded to 8 decimals before it is compared with a threshold.

##### 5.2 Baseline, study day and analysis visits

**Study day** is the date minus the Day 0 date (ENR.DAY0DT), so the day of the first dose is Day 0 and no day is added. **Change from baseline** is the visit value minus the baseline value. For PSS and PIS, “decrease” is the baseline value minus the visit value.

**Baseline** is the Day 0 record for the questionnaire and the orthopedic examination. For body weight, vital signs and physical examination it is the Day 0 record, or screening if Day 0 is missing. For clinical pathology it is the last result before the first dose, normally screening, because no sample is taken on Day 0 \[C26\].

**Table 9. Scheduling windows and accepted ranges (inclusive)**

| **Visit** | **Scheduling window (protocol)** | **Accepted for the analysis of effectiveness** | **Source** |
|-----------|----------------------------------|------------------------------------------------|------------|
| Day 14    | Day 12 to 16                     | Day 9 to 19                                    | C13        |
| Day 28    | Day 25 to 31                     | **Day 23 to 33**                               | M 6        |
| Day 42    | Day 39 to 45                     | Day 37 to 47                                   | C13        |
| Day 56    | Day 53 to 59                     | **Day 51 to 61**                               | E 16       |

- Records are analyzed under the visit at which they were recorded (VISIT). The accepted range is applied to the date of the questionnaire (CBPI.CBDT) or of the orthopedic examination (ORTHO.ORDT). It is not applied in the All-Treated Population or to safety variables.

- **Early termination and unscheduled visits** are not assigned to a scheduled visit for effectiveness, even if they fall within its range; they are listed \[C14\]. A dog withdrawn at its scheduled Day 28 or Day 56 visit has that visit recorded as D28 or D56. For safety, ET and unscheduled records enter the summary “last value on study” (the last value after the first dose).

- **More than one record for a visit:** the questionnaire completed by the Day 0 respondent is used first; then, for all data, the record nearest the scheduled day; then the earlier of two equally near \[C14\].

##### 5.3 Missing data and partial dates

- **Questionnaire items \[M 1\].** PSS is the mean of the items answered if at least 3 of its 4 are answered; PIS is the mean of the items answered if at least 5 of its 6 are answered. With fewer, the score is missing. The rule is the same on Day 0 and at every later visit.

- **Success \[C2\].** If either score is missing on Day 0 or on the day in question, there is no result from the scores, even where the other score alone would show that the dog was not a success. Otherwise only failures could be recovered from incomplete questionnaires, and never successes.

- **No other value is imputed.** Multiple imputation and tipping point analyses were considered and are not performed \[M 8\]. Missing results are handled by the failure rules and the population definitions (binary variables) and by the likelihood-based repeated measures model (continuous variables).

Partial dates are queried first. Any still partial at lock are completed for analysis as below and listed as recorded \[C15\].

**Table 10. Partial dates**

| **Date**                     | **Rule for the missing part**                                                                                                                                                                                         |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Start of rescue (CMINDC = R) | Earliest date consistent with the part recorded, but not before Day 1. If wholly missing, Day 1.                                                                                                                      |
| Start of any other treatment | Earliest date consistent with the part recorded, but not before Day 0 unless the part recorded, or the end date, shows that it was before Day 0. If wholly missing, Day 0 (or the end date, if that is before Day 0). |
| End of any treatment         | Latest date consistent with the part recorded, but not after the end of study (EOS.EOSDT). If missing and not marked as continuing, EOS.EOSDT.                                                                        |
| Onset of an adverse event    | Earliest date consistent with the part recorded, but not before Day 0. If wholly missing, Day 0.                                                                                                                      |
| End of an adverse event      | Not completed.                                                                                                                                                                                                        |

##### 5.4 Sites

Site is a random effect in every model, as is site-by-treatment, so that the comparison of treatments allows for variation between sites \[P 12.4\]. All models use the site class (POP.SITEGRP) and not the site number.

**Small sites \[M 9\].** Sites with fewer than 6 dogs in the Evaluable Population, Day 28, are combined into one class, POOL. If POOL still has fewer than 6 such dogs, it is joined with the smallest of the remaining sites; if two are equally small, with the lower site number \[C16\]. A single small site is treated in the same way. The grouping is fixed at the masked data review meeting from masked data and is then used for every model in every population, including Day 56, without being worked out again.

##### 5.5 Multiplicity

The four confirmatory tests are made in a fixed sequence, each at the two-sided 5% level \[M 14, E 14\]. This keeps the probability of any false positive among them at or below 5% (reference 7).

- Primary: success on Day 28.

- 1st secondary: success on Day 56.

- 2nd secondary: change from Day 0 in PIS on Day 28.

- 3rd secondary: change from Day 0 in Orthopedic Total Score on Day 28.

A test is confirmatory only if every test before it was significant in favor of MAH-214. The sequence stops at the first that is not significant, or that is significant in favor of placebo \[C17\]. Later tests are still reported, with p-values labelled nominal, and no claim is based on them. PSS is deliberately not in the sequence \[E 14\].

#### 6 Study conduct and baseline

##### 6.1 Disposition


… (the rest is in the original file)
