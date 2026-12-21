# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## analysis\_plan\_v2.docx

[Open the file](inputs/analysis_plan_v2.docx) · Word document, 39 KB

White River Farm Health & Safety Institute, Springfield, Missouri  
Study no. WR-2024-03. Version 2, December 4, 2024. Addendum November 14, 2025.  
Prepared by John Li (statistics) and Delia Castro (principal investigator)

#### 1. Background and questions

Southwest Missouri is cow-calf country. Most operations are small, many operators have an off-farm job, and much of the cattle work is done by one person with whatever facilities are on the place. What we know about injuries from cattle comes mostly from deaths, compensation claims and dairies. Owner-operators of small beef herds are largely missing from those sources.

The survey asks:

- How many principal operators of cow-calf herds in the region were hurt by cattle, or while handling them, in 2024?

- What were they doing, how were they hurt, and how serious was it?

- Primary question: is injury associated with the way cattle are restrained (no chute, manual, hydraulic)?

- Secondary question: is injury associated with usually working cattle alone?

We expected injury to be more common without a chute and less common with a hydraulic chute, each compared with a manual one, and more common among those who usually work alone.

#### 2. Design and sample

Cross-sectional mail survey with phone follow-up. The frame is a commercial farm-operator list (Prairie States List Services, November 2024) of 9,794 operations with 10 or more beef cows in 15 counties: Barry, Christian, Dade, Dallas, Douglas, Greene, Howell, Laclede, Lawrence, Newton, Ozark, Polk, Texas, Webster and Wright. We drew a stratified simple random sample without replacement. Larger herds were oversampled so that hydraulic chutes would be seen in useful numbers.

| **Stratum** | **Beef cows on list** | **Operations on list** | **Sampled** |
|-------------|-----------------------|------------------------|-------------|
| A           | 10-49                 | 6,412                  | 600         |
| B           | 50-99                 | 2,318                  | 500         |
| C           | 100 or more           | 1,064                  | 400         |
| All         |                       | 9,794                  | 1,500       |

Eligible: the operation had at least one beef cow at any time in 2024. The respondent is the principal operator, age 18 or older, meaning the person who makes most of the day-to-day decisions about the cattle. One respondent per operation. The recall period is calendar year 2024.

Sample size. With about 600 completes, 16% of operators injured and a design effect near 1.3, the 95% confidence interval on overall prevalence is about plus or minus 3.5 percentage points. The study has limited power for differences between chute types, hydraulic against manual in particular, so estimates will be reported with intervals whatever their size.

#### 3. Outcome

Cattle-related injury (Q10): hurt by cattle or while handling cattle in 2024, and either received professional medical care or could not do normal activities for four hours or more. This follows the definition used in the Regional Rural Injury Study. The unit is the operator, injured at least once or not. Details were asked only for the injury that limited activity longest.

Sensitivity outcome, medically treated injury: the injury described in Q12-Q19 received care at a clinic, emergency department or hospital (Q18 = 1, 2 or 3). Everyone else is coded 0, including operators whose injury had no professional care.

#### 4. Exposures and covariates

| **Variable**                                        | **Coding in models**                                                                          |
|-----------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Restraint (primary exposure, Q5)                    | No chute or head gate; manual head gate or squeeze chute (reference); hydraulic squeeze chute |
| Usually works cattle alone (secondary exposure, Q6) | Usually or always, against never, seldom or about half the time (reference)                   |
| Cattle-handling days in 2024 (Q4)                   | 1-9 (reference), 10-24, 25 or more                                                            |
| Herd size as reported (Q2)                          | Under 50 (reference), 50-99, 100 or more                                                      |
| Age                                                 | Under 45 (reference), 45-64, 65 or older                                                      |
| Sex                                                 | Female (reference), male                                                                      |
| Kept a known aggressive animal (Q8)                 | No (reference), yes. "Not sure" is treated as missing                                         |

Handling days and herd size are in the model because larger herds have both more exposure to cattle and better equipment. That would tend to hide any advantage of a hydraulic chute in a crude comparison. Arthritis, hearing trouble, off-farm work, bull and stocker cattle are described but not modeled.

#### 5. Analysis

- All estimates are weighted and allow for the stratified design (Taylor linearization; R survey package or equivalent). No finite population correction. Confidence intervals for proportions on the logit scale. Give unweighted counts beside weighted percentages.

- Prevalence ratios (PR) come from weighted Poisson regression with a log link and design-based standard errors. One adjusted model holds both exposures and all five covariates.

- Crude PRs use the same respondents as the adjusted model, so that the two can be compared: one crude model for restraint, one for working alone.

- Operators with a missing value on any model variable are left out of the models. No imputation. Report how many were left out. Tables and the figure use everyone with data on the items shown.

- Report PRs for the two exposures only. The covariates are there to control confounding, and their coefficients should not be presented as findings.

- Interaction: add restraint x working alone (two product terms) to the adjusted model and give the joint Wald test in the text.

- Sensitivity: (a) repeat the adjusted model for medically treated injury; (b) repeat the main model without weights.

#### 6. Response rate

Report AAPOR Response Rate 3 for the whole sample: completes divided by (completes + partials + refusals + e x unknown eligibility). Here e is the eligible share among all sampled operations whose eligibility was settled, taken over the whole sample. Operations with nothing returned and those returned by the post office both count as unknown. Use unweighted counts.

#### 7. Tables and figure for the main paper

- Table 1. Operators and operations, overall and by type of restraint: age, sex, years with cattle, herd size, stocker cattle, handling days, usually works alone, bull, known aggressive animal, off-farm job, arthritis, hearing trouble.

- Table 2. The injuries: activity, mechanism, body part, animal, alone at the time, highest level of care, days limited.

- Table 3. Prevalence of injury and crude and adjusted PRs by restraint and by working alone, with the medically treated injury model alongside.

- Figure 1. Weighted prevalence of injury with 95% confidence intervals by type of restraint, split by usually working alone or not (six groups).

#### Addendum, November 14, 2025

File locked today. No outcome models had been run at lock. Nothing in sections 3 to 7 has changed since version 2.

Weights. Within each stratum, the weight is the number of operations on the list divided by the number sampled, times (known eligible + e x unknown eligibility) divided by completes. In this step e is worked out separately for each stratum. The weights sum to the estimated number of eligible operations on the list. Partial returns carry no weight and are not analyzed. Strata are those on the list. Where the operator reports a different herd size, the reported figure is used in analysis and the list stratum for the design.

J. Li

## author\_guide.pdf

[Open the file](inputs/author_guide.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Annals of Rural Occupational Health: Guide for Authors, January 2026
Page 1
Annals of Rural Occupational Health
Guide for Authors, January 2026
The Annals publishes research on injury, illness and prevention among people who work in farming, forestry,
fishing and other rural trades. Our readers are researchers, clinicians, extension staff and safety professionals.
Write so that all of them can follow.
Article types
Type
Main text
Abstract
Tables + figures
References
Research Article
3,000 words
250 words, structured
5
30
Brief Report
1,500 words
150 words, structured
2
15
Review
5,000 words
250 words, structured
6
80
Commentary
1,200 words
None
1
10
All figures are upper limits. Main text runs from the Introduction to the end of the Conclusions. It does not
include the title page, abstract, Practical Applications, declarations, references, tables or legends.
Order of the manuscript
Submit one Word file (.docx) in this order:
• Title page. Title of no more than 20 words that names the population and the study design; running head of
no more than 50 characters with spaces; authors with degrees and affiliations; corresponding author with
postal and email address; word counts for abstract and main text; number of tables and figures.
• Abstract with the headings Objectives, Methods, Results and Conclusions, followed by 3 to 6 keywords.
Give the main estimates with confidence intervals.
• Practical Applications. One paragraph of no more than 100 words, in plain language, saying what the
findings mean for people who do or advise on the work.
• Main text: Introduction, Methods, Results, Discussion, Conclusions. Subheadings are welcome in Methods
and Results. Discuss limitations in the Discussion.
• Declarations: Ethics; Funding; Competing interests; Data availability; Author contributions (CRediT
terms); Acknowledgments.
• References.
• Tables, each on its own page with a title and footnotes, made with the Word table tool and not pasted as
pictures.
• Figures, each on its own page with its legend, placed in the Word file for review. We ask for separate image
files on acceptance.
Format
US letter, 1-inch margins, 12-point serif type, double spaced (tables may be single spaced). Number the pages,
and number the lines continuously. Use American spelling. Define abbreviations at first use in the abstract, in
the text and in each table.

--- page 2 of 2 ---
Annals of Rural Occupational Health: Guide for Authors, January 2026
Page 2
Reporting
• Follow the reporting guideline for your design (STROBE for observational studies) and say so in the
Methods. A completed checklist is requested only at revision.
• Give effect estimates with 95% confidence intervals. P values may be given for tests that have no single
estimate, such as a test for interaction. Please do not label results as "significant" or "non-significant".
Discuss the size of an estimate and the range its interval allows.
• Observational studies should be written in the language of association. Implications for prevention are
welcome if they fit the strength of the evidence.
• For surveys, report the frame, the dates, the number sampled, how each case was resolved and the response
rate with its definition. Give unweighted counts and weighted percentages.
• Percentages to one decimal place; ratios to two.
• To protect participants, combine or suppress any category with fewer than 5 people. Counts of missing
answers are exempt.
References
AMA style. Number references in the order they are first cited and cite them in the text as superscript numbers.
List all authors up to six; for seven or more, list the first three followed by "et al." Abbreviate journal titles as in
PubMed. Examples:
1. Smith AB, Jones CD. Title of the article in sentence case. J Example Med. 2018;12(3):45-52.
2. Brown EF. Title of the Book. 2nd ed. Publisher; 2015.
3. Agency Name. Title of the Report. Report number. Agency; 2020.
Competing interests and authorship
Declare any payment, role or holding in the past five years that a reader might think relevant, for every author,
or state that there is none. Everyone listed must meet the ICMJE criteria for authorship. Thank others by name,
with their permission, in the Acknowledgments.
Review
Review is single-blind by at least two reviewers, so author names stay on the title page. First decisions usually
take eight weeks.
```

## author\_sheet.docx

[Open the file](inputs/author_sheet.docx) · Word document, 37 KB

Order agreed by all five authors, March 5, 2026.

[TABLE]

#### Mailing address for correspondence

White River Farm Health & Safety Institute, 1840 W. Kearney Place, Suite 6, Springfield, MO 65803

#### Funding

Missouri Farm Health Foundation, grant MFHF-2024-017. The foundation had no part in the design, analysis, writing or decision to publish.

#### Disclosures

Vernon Hernandez was paid by Tri-Lakes Livestock Equipment, which sells manual and hydraulic squeeze chutes, for two producer talks in 2023. John Li was paid by the institute for statistical work on this study. The other authors have nothing to declare.

#### Ethics

Heartland Independent Review Board, determination HIRB-24-1187, November 8, 2024: exempt, survey research. The cover letter explained the study. Returning the questionnaire, or completing it by phone, was taken as consent.

#### Data

De-identified data and the codebook are available from the corresponding author on request. County will be removed first.

#### Acknowledgments

Dylan Moreno and Billy Ward made the follow-up calls and entered the data. Justin Banks organized the producer advisory group that tried out the questionnaire. All three have agreed to be named.

#### Previous presentation

None. The results have not been presented or posted anywhere.

## cowcalf\_survey\_locked.xlsx

[Open the file](inputs/cowcalf_survey_locked.xlsx) · Excel workbook, 57 KB

**Sheet: respondents**

| op\_id | stratum | county | wt | cows | stocker | hand\_days | chute | alone | bull | aggr | offfarm | injured | n\_inj | age | sex |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2002 | B | Lawrence | 9.6227 | 88 | 0 | 4 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 43 | M |
| 2006 | A | Ozark | 20.3457 | 45 | 0 | 4 | 2 | 3 | 1 | 0 | 1 | 0 | 0 | 52 | M |
| 2007 | C | Texas | 6.1056 | 255 | 0 |   | 2 | 5 | 1 | 1 | 0 | 1 | 1 | 61 | M |
| 2009 | B | Laclede | 9.6227 | 45 | 0 | 6 | 2 | 3 | 0 | 1 | 0 | 0 | 0 | 56 | M |
| 2011 | C | Dallas | 6.1056 | 140 | 0 | 18 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 59 | M |
| 2012 | A | Christian | 20.3457 | 29 | 0 | 4 | 1 | 4 | 0 | 0 | 1 | 0 | 0 | 69 | M |
| 2013 | A | Ozark | 20.3457 | 29 | 0 | 4 | 2 | 4 | 1 | 1 | 0 | 1 | 1 | 44 | M |
| 2015 | B | Polk | 9.6227 | 58 | 0 | 16 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 37 | M |
| 2017 | A | Newton | 20.3457 | 46 | 0 |   | 1 | 3 | 0 | 0 | 1 | 0 | 0 | 61 | M |
| 2018 | A | Greene | 20.3457 | 18 | 0 | 5 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 71 | M |
| 2019 | A | Ozark | 20.3457 | 35 | 0 | 16 | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 70 | M |
| 2020 | A | Lawrence | 20.3457 | 12 | 0 | 13 | 2 | 4 | 1 | 1 | 1 | 0 | 0 | 61 | M |
| 2022 | A | Douglas | 20.3457 | 21 | 0 | 11 | 1 | 4 | 0 | 0 | 1 | 0 | 0 | 62 | M |
| 2026 | B | Polk | 9.6227 | 70 | 0 | 30 | 2 | 2 | 1 | 0 | 1 | 0 | 0 | 62 | M |
| 2034 | A | Webster | 20.3457 | 45 | 0 | 4 | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 60 | F |
| 2036 | B | Polk | 9.6227 | 100 | 0 | 8 | 2 | 3 | 1 | 0 | 1 | 0 | 0 | 54 | M |
| 2038 | C | Barry | 6.1056 | 60 | 1 | 11 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 56 | M |
| 2040 | C | Dade | 6.1056 | 205 | 1 | 9 | 2 | 2 | 1 | 1 | 1 | 0 | 0 | 63 | M |
| 2043 | B | Howell | 9.6227 | 100 | 1 | 40 | 2 | 2 | 1 | 1 | 0 | 1 | 3 | 86 | M |
| 2052 | B | Webster | 9.6227 | 75 | 0 | 8 | 2 | 4 | 1 | 1 | 0 | 0 | 0 | 83 | M |
| 2054 | A | Howell | 20.3457 | 50 | 0 | 11 | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 74 | M |
| 2055 | B | Howell | 9.6227 | 80 | 1 | 7 | 2 | 3 | 1 | 0 | 1 | 0 | 0 | 58 | M |
| 2058 | C | Ozark | 6.1056 | 140 | 1 | 10 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 61 | M |
| 2059 | A | Texas |   | 25 | 1 | 32 | 1 | 4 | 1 | 0 | 1 |   |   | 54 | F |
| 2060 | B | Polk | 9.6227 | 130 | 1 | 13 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 70 | M |
| 2061 | A | Lawrence | 20.3457 | 26 | 0 | 5 | 2 | 2 | 1 | 1 | 1 | 0 | 0 | 90 | M |
| 2062 | A | Lawrence | 20.3457 | 28 | 0 | 3 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 48 | M |
| 2065 | C | Christian | 6.1056 | 135 | 0 |   | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 42 | M |
| 2068 | A | Wright | 20.3457 | 15 | 1 | 13 | 2 | 3 | 0 | 0 |   | 0 | 0 | 63 | M |
| 2070 | B | Lawrence | 9.6227 | 75 | 0 | 12 | 2 | 3 | 1 | 1 | 0 | 0 | 0 | 81 | F |
| 2071 | C | Wright | 6.1056 | 115 | 1 | 33 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 44 | M |
| 2073 | B | Laclede | 9.6227 | 80 | 0 | 25 | 2 | 1 | 1 | 0 | 0 | 1 | 1 | 69 | M |
| 2074 | C | Laclede | 6.1056 | 102 | 0 | 10 | 3 | 3 | 1 | 1 | 1 | 0 | 0 | 69 | M |
| 2075 | A | Lawrence | 20.3457 | 21 | 0 | 17 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 71 | F |
| 2081 | A | Greene | 20.3457 | 17 | 0 | 5 | 1 | 3 | 0 | 0 | 1 | 0 | 0 | 69 | M |
| 2086 | A | Laclede | 20.3457 | 16 | 1 | 20 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 63 | M |
| 2087 | B | Laclede | 9.6227 | 134 | 0 | 29 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 61 | F |
| 2088 | A | Texas | 20.3457 | 40 | 0 | 12 | 2 | 4 | 1 | 0 | 0 | 0 | 0 | 82 | M |
| 2089 | B | Texas | 9.6227 | 150 | 0 | 14 | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 49 | M |
| 2091 | C | Polk | 6.1056 | 112 | 0 | 13 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 53 | M |
| 2093 | B | Polk | 9.6227 | 52 | 1 | 20 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 46 | M |
| 2095 | A | Texas | 20.3457 | 30 | 0 | 2 | 2 | 5 | 1 | 0 | 1 | 0 | 0 | 81 | M |
| 2099 | B | Dallas | 9.6227 | 42 | 0 | 18 | 2 | 1 | 1 | 0 | 1 | 0 | 0 | 73 | M |
| 2103 | C | Wright | 6.1056 | 125 | 0 | 13 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 63 | M |
| 2106 | C | Greene | 6.1056 | 74 | 0 | 18 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 38 | M |
| 2107 | A | Christian | 20.3457 | 30 | 0 | 6 | 2 | 4 | 1 | 0 | 0 | 0 | 0 | 64 | F |
| 2110 | C | Dallas | 6.1056 | 135 | 0 | 13 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 71 | M |
| 2113 | A | Laclede | 20.3457 | 35 | 0 | 6 | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 63 | F |
| 2118 | B | Polk | 9.6227 | 90 | 0 | 13 | 2 |   | 1 | 0 | 1 | 0 | 0 | 51 | M |
| 2121 | B | Barry | 9.6227 | 65 | 0 | 6 | 2 | 4 | 0 | 1 | 0 | 0 | 0 | 78 | F |
| 2123 | A | Newton | 20.3457 | 29 | 0 | 30 | 2 | 5 | 1 | 0 | 1 | 1 | 2 | 55 | M |
| 2126 | B | Christian | 9.6227 | 45 | 1 | 40 | 1 | 4 | 1 | 0 | 0 | 0 | 0 | 75 | F |
| 2127 | A | Wright | 20.3457 | 16 | 0 | 8 | 1 | 5 | 1 | 0 | 1 | 0 | 0 | 61 | M |
| 2129 | B | Barry | 9.6227 | 120 | 0 | 20 | 2 | 3 | 1 | 0 | 1 | 0 | 0 | 62 | M |
| 2150 | B | Texas | 9.6227 | 75 | 1 | 25 | 2 | 4 | 1 | 1 | 1 | 1 | 1 | 60 | M |
| 2153 | B | Webster | 9.6227 | 54 | 1 |   | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 65 | F |
| 2155 | C | Barry | 6.1056 | 55 | 0 | 24 | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 58 | M |
| 2157 | C | Ozark | 6.1056 | 78 | 0 | 15 | 3 | 4 | 1 | 0 | 1 | 1 | 1 | 61 | M |
| 2159 | B | Ozark | 9.6227 | 55 | 0 | 12 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 47 | M |

… (584 more rows and more columns in the original file)

**Sheet: injuries**

| op\_id | month | activity | mechanism | body | animal | alone\_then | care | days\_limited |
|---|---|---|---|---|---|---|---|---|
| 2007 | 8 | 1 | 2 | 4 |   | 0 | 0 | 3 |
| 2013 | 3 | 1 | 1 | 3 | 3 | 0 | 1 | 30 |
| 2038 | 2 | 1 | 1 | 5 | 2 | 0 | 0 | 3 |
| 2043 | 6 | 3 | 6 | 4 | 3 | 0 | 2 | 14 |
| 2062 | 2 | 1 | 3 | 2 | 2 | 0 | 2 | 14 |
| 2073 | 12 | 3 | 1 | 3 | 2 | 0 | 0 | 1 |
| 2093 | 2 | 1 | 1 | 4 |   | 0 | 0 | 0 |
| 2123 | 5 | 1 | 1 | 6 | 4 | 0 | 0 | 3 |
| 2150 | 11 | 2 | 7 | 4 | 1 | 1 | 1 | 14 |
| 2157 | 10 | 1 | 3 | 5 | 1 |   | 1 | 5 |
| 2169 | 1 | 3 | 1 | 5 | 1 | 1 | 1 | 0 |
| 2179 | 4 | 2 | 1 | 4 | 4 | 0 | 1 | 10 |
| 2236 | 7 | 1 | 1 | 4 | 1 | 1 | 0 | 3 |
| 2239 | 9 | 5 | 1 | 5 | 3 | 0 | 1 | 7 |
| 2242 | 11 | 1 | 2 | 4 | 4 | 1 | 2 | 7 |
| 2243 | 4 | 3 | 2 | 5 | 3 | 1 | 0 | 0 |
| 2247 | 10 | 4 | 2 | 4 | 4 | 1 | 2 | 10 |
| 2275 | 4 | 3 | 6 | 4 | 1 | 1 | 0 | 2 |
| 2279 | 10 | 2 | 6 | 3 | 1 | 0 | 3 | 90 |
| 2294 | 4 | 6 | 5 | 6 | 1 | 0 | 1 | 5 |
| 2307 | 8 | 1 | 2 | 4 | 3 | 1 | 0 | 7 |
| 2334 | 9 | 1 | 2 | 6 | 4 | 1 | 0 | 1 |
| 2365 | 10 | 5 | 1 | 5 | 3 | 0 | 0 | 0 |
| 2385 | 4 | 2 | 1 | 1 | 2 | 0 | 0 | 0 |
| 2392 | 12 | 3 | 2 | 5 | 3 | 0 | 0 | 7 |
| 2417 | 1 | 4 | 6 | 5 | 1 | 1 | 0 | 3 |
| 2424 | 11 | 2 | 2 | 5 | 2 | 1 | 3 | 120 |
| 2428 | 10 | 1 | 6 | 2 | 4 | 0 | 2 | 3 |
| 2458 | 9 | 2 | 3 | 6 | 5 | 0 | 0 | 0 |
| 2459 | 1 | 1 | 2 | 3 | 1 | 1 | 3 | 60 |
| 2484 | 10 | 1 | 1 | 5 | 5 | 1 | 0 | 7 |
| 2506 | 11 | 4 | 4 | 2 | 1 | 1 | 1 | 7 |
| 2510 | 8 | 7 | 1 | 5 | 1 | 1 | 0 |   |
| 2528 | 2 | 1 | 1 | 2 | 4 | 1 | 0 | 0 |
| 2539 | 9 | 5 | 5 | 4 | 2 | 1 | 0 |   |
| 2541 | 10 | 1 | 4 | 2 | 1 | 0 | 2 | 14 |
| 2552 | 3 | 1 | 3 | 2 | 2 | 1 | 2 |   |
| 2556 | 8 | 4 | 4 | 2 | 1 | 0 | 2 | 10 |
| 2559 | 11 | 1 | 2 | 5 | 1 | 0 | 2 | 30 |
| 2571 | 1 | 4 | 4 | 2 | 1 | 0 | 0 | 1 |
| 2587 | 8 | 1 | 2 | 6 | 2 | 0 | 0 | 2 |
| 2589 | 3 | 5 | 3 | 3 | 2 | 1 | 3 | 60 |
| 2596 | 11 | 2 | 3 | 4 | 2 | 1 | 1 | 21 |
| 2605 | 11 | 5 | 1 | 4 | 1 | 0 | 0 | 0 |
| 2630 | 5 | 3 | 2 | 4 | 2 | 0 | 0 | 2 |
| 2632 | 9 | 5 | 4 | 2 | 1 | 1 | 1 | 30 |
| 2639 | 6 | 5 | 3 | 4 | 2 | 0 | 0 | 1 |
| 2644 | 9 | 1 | 1 | 3 | 1 | 0 | 0 | 1 |
| 2650 | 12 |   | 4 | 3 | 2 | 0 | 1 | 3 |
| 2679 | 7 | 1 | 1 | 5 | 2 | 0 | 0 | 0 |
| 2736 | 11 | 3 | 1 | 5 | 2 | 1 | 0 | 0 |
| 2740 | 8 | 1 | 5 | 2 | 5 | 1 | 0 | 2 |
| 2746 | 3 | 5 | 6 | 4 | 2 | 1 | 0 | 7 |
| 2757 | 10 | 7 | 6 | 3 | 2 | 1 | 2 | 3 |
| 2782 | 1 | 5 | 6 | 5 | 2 | 0 | 1 | 0 |
| 2783 |   | 4 | 4 | 2 | 1 | 1 | 0 | 3 |
| 2784 | 8 | 2 | 3 | 4 | 4 | 1 | 1 | 14 |
| 2793 | 5 | 2 | 3 | 5 | 1 | 1 | 0 | 7 |
| 2795 | 7 | 6 | 1 | 5 | 1 | 1 | 1 | 5 |

… (61 more rows in the original file)

**Sheet: codebook**

| sheet | variable | question | description | values |
|---|---|---|---|---|
| respondents | op\_id |   | Operation number (matches the sample file) |   |
| respondents | stratum |   | Sampling stratum, from herd size on the purchased list | A = 10-49 cows; B = 50-99; C = 100 or more |
| respondents | county |   | County, from the purchased list |   |
| respondents | wt |   | Final analysis weight (see plan addendum). Blank for partial returns |   |
| respondents | cows | Q2 | Most beef cows on the place at one time in 2024, as reported | number |
| respondents | stocker | Q3 | Also ran stockers or backgrounded calves | 0 = no; 1 = yes |
| respondents | hand\_days | Q4 | Days in 2024 the respondent worked cattle through pens, alley or chute | number |
| respondents | chute | Q5 | Main way an animal is held for treatment | 1 = no chute or head gate (ropes, gates or alley only); 2 = manual head gate or manual squeeze chute; 3 = hydraulic squeeze chute |
| respondents | alone | Q6 | How often the respondent is the only person present when working cattle | 1 = never; 2 = seldom; 3 = about half the time; 4 = usually; 5 = always |
| respondents | bull | Q7 | Kept a bull on the place in 2024 | 0 = no; 1 = yes |
| respondents | aggr | Q8 | Kept any animal in the herd after it had charged or hurt someone | 0 = no; 1 = yes; 8 = not sure |
| respondents | offfarm | Q9 | Worked at an off-farm job in 2024 | 0 = no; 1 = yes |
| respondents | injured | Q10 | Hurt by cattle or while handling cattle in 2024, with professional medical care OR normal activity limited 4 hours or more | 0 = no; 1 = yes |
| respondents | n\_inj | Q11 | Number of such injuries in 2024 | 0 when Q10 = no |
| respondents | age | Q20 | Age at end of 2024, from birth year | years |
| respondents | sex | Q21 | Sex | M; F |
| respondents | yrs\_cattle | Q22 | Years working with cattle | number |
| respondents | arthritis | Q23 | Ever told by a doctor of arthritis | 0 = no; 1 = yes |
| respondents | hearing | Q24 | Trouble hearing in one or both ears | 0 = no; 1 = yes |
| injuries | op\_id |   | One row per injured respondent: the injury that kept them from normal activity longest (most serious, if tied) |   |
| injuries | month | Q12 | Month of injury | 1-12 |
| injuries | activity | Q13 | What the respondent was doing | 1 = sorting, penning or moving cattle through pens; 2 = restraining or treating an animal in a chute, head gate or alley; 3 = loading or unloading a trailer; 4 = helping a cow calve or handling a newborn; 5 = feeding or checking cattle; 6 = roping or treating an animal in the open; 7 = other |
| injuries | mechanism | Q14 | How the injury happened | 1 = kicked; 2 = squeezed or crushed against something; 3 = struck by a gate, bar or handle; 4 = charged, knocked down or trampled; 5 = hit by head or horns; 6 = slipped, tripped or fell; 7 = caught in rope, chain or equipment |
| injuries | body | Q15 | Part of body hurt worst | 1 = head, face or neck; 2 = chest, ribs or belly; 3 = back or hip; 4 = shoulder, arm or hand; 5 = leg, knee or foot; 6 = more than one part equally |
| injuries | animal | Q16 | Animal involved | 1 = cow with a calf or calving; 2 = other cow or heifer; 3 = bull; 4 = calf or weaned stock; 5 = other or not sure |
| injuries | alone\_then | Q17 | Respondent was alone at the time | 0 = no; 1 = yes |
| injuries | care | Q18 | Highest level of care received | 0 = none or self-care only; 1 = clinic, urgent care or chiropractor; 2 = emergency department, not admitted; 3 = admitted to hospital |
| injuries | days\_limited | Q19 | Full days normal activity was limited | number; 0 = part of one day only |
| File notes |   |   | Locked November 14, 2025 (J. Li). 643 returned questionnaires from eligible operations: 624 complete, 19 partial. |   |
|   |   |   | Blank cell = question left unanswered. Partial = injury section (Q10-Q19) left blank; kept in the file for the record only. |   |
|   |   |   | Q1 (eligibility screen) and Q25 (comments) are not carried on this file. |   |

## questionnaire.pdf

[Open the file](inputs/questionnaire.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
WR-2024-03   Form 3, December 2024
Page 1
2024 Cow-Calf Operator Survey
White River Farm Health & Safety Institute, Springfield, Missouri
This should be filled out by the person who makes most of the day-to-day decisions about the cattle. All
questions are about calendar year 2024. It takes about 10 minutes. You may skip any question. Your
name is not on this form; the number in the corner only tells us not to write to you again.
Operation no. ____________
A. Your cattle
1.  Did this operation have any beef cows at any time in 2024?
No. Please stop here and mail the form back. Thank you.
Yes
2.  What was the most beef cows you had on the place at one time in 2024?
__________ cows
3.  Did you also run stockers or background calves in 2024?
No
Yes
4.  On about how many days in 2024 did you work cattle through pens, an alley or a chute?
__________ days
5.  What do you mainly use to hold an animal for treatment? (Mark one)
No chute or head gate: ropes, gates or alley only
Manual head gate or manual squeeze chute
Hydraulic squeeze chute
6.  When you work cattle, how often are you the only person there?
Never
Seldom
About half the time
Usually
Always
7.  Did you keep a bull on the place in 2024?
No
Yes
8.  In 2024, did you keep any animal in the herd after it had charged or hurt someone?
No
Yes
Not sure
9.  Did you work at an off-farm job in 2024?
No
Yes

--- page 2 of 3 ---
WR-2024-03   Form 3, December 2024
Page 2
B. Injuries from cattle
10.  In 2024, were you hurt by cattle, or while handling cattle, badly enough that you either got
professional medical care or could not do your normal activities for 4 hours or more?
No. Skip to question 20.
Yes
11.  How many times did this happen in 2024?
__________ times
Questions 12 to 19 are about one injury: the one that kept you from your normal activities the
longest. If two were the same, pick the more serious.
12.  What month did it happen?
____________________
13.  What were you doing? (Mark one)
Sorting, penning or moving cattle through pens
Restraining or treating an animal in a chute, head gate or alley
Loading or unloading a trailer
Helping a cow calve or handling a newborn calf
Feeding or checking cattle
Roping or treating an animal in the open
Something else
14.  How were you hurt? (Mark the main one)
Kicked
Squeezed or crushed against something
Struck by a gate, bar or handle
Charged, knocked down or trampled
Hit by an animal’s head or horns
Slipped, tripped or fell
Caught in a rope, chain or equipment
15.  What part of your body was hurt worst?
Head, face or neck
Chest, ribs or belly
Back or hip
Shoulder, arm or hand
Leg, knee or foot
More than one part equally
16.  What animal was involved?
Cow with a calf, or calving
Other cow or heifer
Bull
Calf or weaned stock
Other, or not sure

--- page 3 of 3 ---
WR-2024-03   Form 3, December 2024
Page 3
17.  Were you alone at the time?
No
Yes
18.  What care did you get? (Mark the highest)
None, or took care of it myself
Clinic, urgent care or chiropractor
Emergency department, not admitted
Admitted to the hospital
19.  How many full days were your normal activities limited? Write 0 if it was only part of one
day.
__________ days
C. About you
20.  What year were you born?
__________
21.  What is your sex?
Male
Female
22.  How many years have you worked with cattle?
__________ years
23.  Has a doctor ever told you that you have arthritis?
No
Yes
24.  Do you have trouble hearing in one or both ears?
No
Yes
25.  Is there anything else you would like to tell us about working cattle safely?
______________________________________________________________________
______________________________________________________________________
Thank you. Please mail the form in the stamped envelope. Questions? Call Homer Grant at the institute.
```

## reference\_library.ris

[Open the file](inputs/reference_library.ris) · RIS file, 6 KB

```
TY  - JOUR
AU  - Douphrate, D.I.
AU  - Rosecrance, J.C.
AU  - Stallones, L.
AU  - Reynolds, S.J.
AU  - Gilkey, D.P.
TI  - Livestock-handling injuries in agriculture: an analysis of Colorado workers' compensation data
PY  - 2009
JO  - Am J Ind Med
VL  - 52
IS  - 5
SP  - 391
EP  - 407
N1  - DC note: Claims from dairies, cattle/livestock raisers and cattle dealers. Milking parlor tasks led on dairies. Riding horseback, sorting and penning cattle, and handling equipment led among raisers and dealers. Compensation claims, so hired workers; most of our self-employed operators would never show up in data like these.
ER  - 

TY  - JOUR
AU  - Centers for Disease Control and Prevention
TI  - Fatalities caused by cattle - four states, 2003-2008
PY  - 2009
JO  - MMWR Morb Mortal Wkly Rep
VL  - 58
IS  - 29
SP  - 800
EP  - 804
N1  - DC note: Iowa, Kansas, Missouri, Nebraska. 21 deaths. Mostly men, about two thirds aged 60 or older. Bulls in 10 of the 21; the rest were cows or several animals. In about a third the animal was known to have been aggressive before. Deaths only, but Missouri is one of the states.
ER  - 

TY  - JOUR
AU  - Sprince, N.L.
AU  - Park, H.
AU  - Zwerling, C.
AU  - Lynch, C.F.
AU  - Whitten, P.S.
AU  - Thu, K.
AU  - Burmeister, L.F.
AU  - Gillette, P.P.
AU  - Alavanja, M.C.R.
TI  - Risk factors for animal-related injury among Iowa large-livestock farmers: a case-control study nested in the Agricultural Health Study
PY  - 2003
JO  - J Rural Health
VL  - 19
IS  - 2
SP  - 165
EP  - 173
N1  - DC note: Hearing aid use and doctor-diagnosed arthritis were both associated with animal-related injury. Looks at the farmer, not the facilities.
ER  - 

TY  - JOUR
AU  - Erkal, S.
AU  - Gerberich, S.G.
AU  - Ryan, A.D.
AU  - Renier, C.M.
AU  - Alexander, B.H.
TI  - Animal-related injuries: a population-based study of a five-state region in the upper Midwest: Regional Rural Injury Study II
PY  - 2008
JO  - J Safety Res
VL  - 39
IS  - 4
SP  - 351
EP  - 363
N1  - DC note: Farm households in Minnesota, Wisconsin, North Dakota, South Dakota and Nebraska. Source of our injury definition (medical care, or activity restricted 4 hours or more; theirs also counted loss of consciousness). All household members and all farm types, reported as rates, so not directly comparable with our percent of operators.
ER  - 

TY  - JOUR
AU  - Jadhav, R.
AU  - Achutan, C.
AU  - Haynatzki, G.
AU  - Rajaram, S.
AU  - Rautiainen, R.
TI  - Risk factors for agricultural injury: a systematic review and meta-analysis
PY  - 2015
JO  - J Agromedicine
VL  - 20
IS  - 4
SP  - 434
EP  - 449
N1  - DC note: All farm injury, not only cattle. Pooled odds ratios: full-time farming 2.17, hearing loss 2.01, stress or depression 1.86, prior injury 1.75, male 1.68. Handling facilities are not among the pooled factors.
ER  - 

TY  - JOUR
AU  - Leigh, J.P.
AU  - Du, J.
AU  - McCurdy, S.A.
TI  - An estimate of the U.S. government's undercount of nonfatal occupational injuries and illnesses in agriculture
PY  - 2014
JO  - Ann Epidemiol
VL  - 24
IS  - 4
SP  - 254
EP  - 259
N1  - DC note: Federal survey estimated to miss roughly three quarters of nonfatal cases in crop and animal agriculture. Self-employed farmers are a big part of the gap. Good for the case for asking operators directly.
ER  - 

TY  - JOUR
AU  - Grandin, T.
TI  - Safe handling of large animals
PY  - 1999
JO  - Occup Med
VL  - 14
IS  - 2
SP  - 195
EP  - 212
N1  - DC note: Review: cattle behavior, flight zone, good facility design and calm handling as ways to prevent injury to people. Expert review, not a trial.
ER  - 

TY  - JOUR
AU  - Zou, G.
TI  - A modified Poisson regression approach to prospective studies with binary data
PY  - 2004
JO  - Am J Epidemiol
VL  - 159
IS  - 7
SP  - 702
EP  - 706
N1  - DC note: The method reference for Poisson with robust errors.
ER  - 

TY  - JOUR
AU  - Barros, A.J.D.
AU  - Hirakata, V.N.
TI  - Alternatives for logistic regression in cross-sectional studies: an empirical comparison of models that directly estimate the prevalence ratio
PY  - 2003
JO  - BMC Med Res Methodol
VL  - 3
IS  - 1
SP  - 21
N1  - DC note: Why PRs and not odds ratios when the outcome is common in a cross-sectional study. Article number 21, no page range.
ER  - 

TY  - JOUR
AU  - Lumley, T.
TI  - Analysis of complex survey samples
PY  - 2004
JO  - J Stat Softw
VL  - 9
IS  - 8
SP  - 1
EP  - 19
N1  - DC note: The R survey package. Cite if you use it.
ER  - 

TY  - JOUR
AU  - Westreich, D.
AU  - Greenland, S.
TI  - The table 2 fallacy: presenting and interpreting confounder and modifier coefficients
PY  - 2013
JO  - Am J Epidemiol
VL  - 177
IS  - 4
SP  - 292
EP  - 298
N1  - DC note: Why we show only the two exposures from the adjusted model.
ER  - 

TY  - JOUR
AU  - von Elm, E.
AU  - Altman, D.G.
AU  - Egger, M.
AU  - Pocock, S.J.
AU  - Gotzsche, P.C.
AU  - Vandenbroucke, J.P.
TI  - The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies
PY  - 2007
JO  - Lancet
VL  - 370
IS  - 9596
SP  - 1453
EP  - 1457
N1  - DC note: Journal wants this cited in Methods.
ER  - 

TY  - JOUR
AU  - Groves, R.M.
TI  - Nonresponse rates and nonresponse bias in household surveys
PY  - 2006
JO  - Public Opin Q
VL  - 70
IS  - 5
SP  - 646
EP  - 675
N1  - DC note: A low response rate does not by itself mean large bias; what matters is whether responding is related to the thing measured. For the limitations.
ER  - 

TY  - RPRT
AU  - American Association for Public Opinion Research
TI  - Standard Definitions: Final Dispositions of Case Codes and Outcome Rates for Surveys
PY  - 2023
ET  - 10th
PB  - AAPOR
N1  - DC note: For Response Rate 3.
ER  - 

TY  - BOOK
AU  - Dillman, D.A.
AU  - Smyth, J.D.
AU  - Christian, L.M.
TI  - Internet, Phone, Mail, and Mixed-Mode Surveys: The Tailored Design Method
PY  - 2014
ET  - 4th
PB  - Wiley
N1  - DC note: Basis for our mailing sequence.
ER  - 

TY  - RPRT
AU  - US Department of Agriculture, National Agricultural Statistics Service
TI  - 2022 Census of Agriculture: United States Summary and State Data
PY  - 2024
VL  - 1, Part 51
M1  - AC-22-A-51
PB  - USDA
N1  - DC note: For the general point that Missouri is one of the leading beef cow states. No figures pulled from it.
ER  - 
```

## sample\_dispositions.xlsx

[Open the file](inputs/sample_dispositions.xlsx) · Excel workbook, 47 KB

**Sheet: sample**

| op\_id | stratum | county | disposition | contact | date\_final |
|---|---|---|---|---|---|
| 2001 | B | Polk | 3.1 |   |   |
| 2002 | B | Lawrence | 1.1 | 2 | 2025-03-07 |
| 2003 | A | Ozark | 4.3 | 1 | 2025-01-23 |
| 2004 | B | Christian | 3.1 |   |   |
| 2005 | B | Wright | 3.1 |   |   |
| 2006 | A | Ozark | 1.1 | 1 | 2025-02-05 |
| 2007 | C | Texas | 1.1 | 1 | 2025-01-29 |
| 2008 | A | Greene | 3.1 |   |   |
| 2009 | B | Laclede | 1.1 | 1 | 2025-01-21 |
| 2010 | C | Polk | 3.1 |   |   |
| 2011 | C | Dallas | 1.1 | 2 | 2025-02-25 |
| 2012 | A | Christian | 1.1 | 2 | 2025-02-25 |
| 2013 | A | Ozark | 1.1 | 1 | 2025-01-20 |
| 2014 | A | Barry | 3.1 |   |   |
| 2015 | B | Polk | 1.1 | 1 | 2025-01-24 |
| 2016 | A | Laclede | 3.1 |   |   |
| 2017 | A | Newton | 1.1 | 3 | 2025-03-14 |
| 2018 | A | Greene | 1.1 | 1 | 2025-01-23 |
| 2019 | A | Ozark | 1.1 | 2 | 2025-03-15 |
| 2020 | A | Lawrence | 1.1 | 1 | 2025-02-01 |
| 2021 | B | Polk | 3.1 |   |   |
| 2022 | A | Douglas | 1.1 | 1 | 2025-01-27 |
| 2023 | C | Greene | 2.1 | 3 | 2025-03-15 |
| 2024 | B | Dade | 3.1 |   |   |
| 2025 | A | Laclede | 2.1 | 1 | 2025-02-01 |
| 2026 | B | Polk | 1.1 | 3 | 2025-03-25 |
| 2027 | B | Lawrence | 4.3 | 1 | 2025-01-27 |
| 2028 | A | Texas | 3.1 |   |   |
| 2029 | A | Ozark | 3.1 |   |   |
| 2030 | A | Polk | 3.1 |   |   |
| 2031 | C | Lawrence | 3.1 |   |   |
| 2032 | B | Greene | 3.1 |   |   |
| 2033 | B | Texas | 3.1 |   |   |
| 2034 | A | Webster | 1.1 | 1 | 2025-01-30 |
| 2035 | B | Wright | 4.1 | 3 | 2025-03-21 |
| 2036 | B | Polk | 1.1 | 2 | 2025-03-01 |
| 2037 | A | Barry | 3.1 |   |   |
| 2038 | C | Barry | 1.1 | 1 | 2025-01-23 |
| 2039 | B | Laclede | 3.1 |   |   |
| 2040 | C | Dade | 1.1 | 1 | 2025-02-03 |
| 2041 | A | Douglas | 3.1 |   |   |
| 2042 | A | Barry | 3.1 |   |   |
| 2043 | B | Howell | 1.1 | 2 | 2025-03-10 |
| 2044 | B | Dallas | 3.2 | 1 | 2025-01-22 |
| 2045 | A | Ozark | 4.1 | 1 | 2025-02-04 |
| 2046 | A | Ozark | 4.1 | 3 | 2025-03-13 |
| 2047 | B | Newton | 3.1 |   |   |
| 2048 | A | Howell | 3.1 |   |   |
| 2049 | A | Laclede | 3.1 |   |   |
| 2050 | B | Dade | 3.1 |   |   |
| 2051 | B | Lawrence | 3.1 |   |   |
| 2052 | B | Webster | 1.1 | 1 | 2025-01-23 |
| 2053 | A | Ozark | 3.1 |   |   |
| 2054 | A | Howell | 1.1 | 1 | 2025-01-25 |
| 2055 | B | Howell | 1.1 | 2 | 2025-03-04 |
| 2056 | B | Laclede | 3.1 |   |   |
| 2057 | C | Texas | 4.1 | 1 | 2025-01-30 |
| 2058 | C | Ozark | 1.1 | 1 | 2025-01-24 |
| 2059 | A | Texas | 1.2 | 2 | 2025-03-10 |

… (1,441 more rows in the original file)

**Sheet: codes**

| disposition | meaning | eligibility |
|---|---|---|
| 1.1 | Complete questionnaire | Eligible |
| 1.2 | Partial: returned, injury section (Q10-Q19) blank | Eligible |
| 2.1 | Refused, by mail or phone; confirmed had beef cows in 2024 | Eligible |
| 3.1 | Nothing returned, no phone contact | Unknown |
| 3.2 | Returned by post office, no forwarding address | Unknown |
| 4.1 | No beef cows in 2024 | Not eligible |
| 4.2 | Operator deceased or operation dissolved before 2024 | Not eligible |
| 4.3 | Duplicate of another operation in the sample | Not eligible |
| contact | Which contact got the final result: 1 = first packet, 2 = second packet, 3 = phone follow-up. Blank for 3.1 |   |
| date\_final | Date the final result was logged |   |

**Sheet: field log**

| date | entry |
|---|---|
| 2024-09-17 | Pilot questionnaire with 14 producers from the advisory group. Q5 reworded after: "head gate" added to the manual choice. |
| 2024-11-22 | List received from Prairie States List Services: 9,794 operations with 10 or more beef cows, 15 counties. |
| 2024-12-09 | Sample of 1,500 drawn by J. Li. 600 / 500 / 400 for strata A / B / C. |
| 2025-01-13 | First packet mailed: cover letter, questionnaire, \$2 bill, stamped return envelope. |
| 2025-01-27 | Thank-you/reminder postcard to all 1,500. |
| 2025-02-18 | Second packet to everyone not yet heard from. No cash this time. |
| 2025-03-10 | Phone follow-up starts (D. Moreno, B. Ward). Up to 4 tries per number, evenings and Saturdays. Questionnaire done over the phone if they prefer. |
| 2025-03-28 | Phone follow-up ends. |
| 2025-04-30 | Field period closed. 8 packets came in after this date; not entered, left as 3.1. |
| 2025-06-12 | Double entry finished. 0.4% of fields differed, all settled against the paper form. |
