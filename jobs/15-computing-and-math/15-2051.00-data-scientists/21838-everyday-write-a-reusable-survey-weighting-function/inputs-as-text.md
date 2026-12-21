# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WS-03\_weighting\_standard.docx

[Open the file](inputs/WS-03_weighting_standard.docx) · Word document, 39 KB

Revision 4, February 10, 2025. Owner: Hiroshi George, senior methodologist.

#### 1. Scope

This standard covers every address-based survey of adults in which we choose one adult per household. The raking variables change from study to study. The steps and limits below do not change unless the study director writes a different limit into the study plan.

#### 2. Who gets a weight

Completes (disposition 110) are weighted. Partials (disposition 120) stay in the data file with the weight left blank, and they play no part in any of the calculations below.

#### 3. Base weight

The base weight undoes the unequal chances of selection. It has two parts, multiplied together:

*base weight = (addresses on frame ÷ addresses released in the stratum) × adults in household*

Use addresses released, not addresses sampled: a replicate that was held back never had a chance to answer. Cap the number of adults at 4. If the respondent did not give the number of adults, use 2.

#### 4. Raking targets

Targets come as counts of adults for each category. Turn them into shares within each raking variable, because the tables they come from do not always add to the same total.

#### 5. Respondents missing a raking variable

We do not impute demographics and we do not drop the case. Within each raking variable, respondents with no usable answer form their own “Not answered” category. Its target is the share it already has under the base weights, and the published targets for that variable are scaled down to make room.

Example: if 3% of the base-weighted sample did not give their education, “Not answered” gets a target of 3%, and a published target of 31% becomes 31% × 0.97 = 30.07%.

For sex by age, a respondent missing either one is “Not answered”. The Census tables have only two categories for sex, so respondents who describe themselves another way are also placed in “Not answered” for this one step. They keep their own answer in the data file.

#### 6. Small categories

Before raking, any category with fewer than 30 completes (unweighted) is combined with the category named beside it in the targets file, and their targets are added together. If the combined category is still under 30, combine again. A small category with nothing named beside it needs a decision from the study director, so stop there. The rule does not apply to “Not answered”. List every combination in the weighting summary.

#### 7. Raking

Start from the base weights. Adjust to each raking variable in turn, and go round until every category of every raking variable is within 0.001 percentage point of its target.

#### 8. Trimming

Very large and very small weights cost more in precision than they save in bias. Weights should lie between 0.2 and 5.0 times the mean weight.

1.  Rake as in section 7 and scale the weights to a mean of 1.

2.  If every weight is within 0.01 of those limits or inside them, stop.

3.  Otherwise set weights above 5.0 to 5.0 and weights below 0.2 to 0.2, and rake again starting from the trimmed weights. Repeat from step 2.

Always finish on a rake, so that the delivered weights meet the targets. A final weight of 5.004 is fine. If it has not settled after 50 rounds, the limits and the targets are in conflict and the study director must decide what gives.

#### 9. Final weight

The final weight has a mean of 1 across the completes. It is stored as wt_final, to four decimals, as the last column of the data file. Records stay in their original order and nothing else in the file changes.

#### 10. Precision

Report the design effect from weighting (Kish), the effective sample size, and the margin of error at 95% for a percentage of 50 on the full sample:

*design effect = n × Σw² ÷ (Σw)²*

*effective sample size = n ÷ design effect*

*margin of error = 1.96 × √(0.25 ÷ effective sample size)*

#### 11. Weighting summary

Each study gets one workbook with three sheets:

- Summary: the counts, the trimming, the range of the weights, precision, and any categories combined.

- Margins: every raking category with its completes, unweighted share, base-weighted share, target and final weighted share. Targets are shown after the adjustment in section 5.

- Headlines: the headline items named in the codebook, unweighted and weighted. The base is everyone who answered the question, don’t know included.

#### 12. When to stop and ask

Do not deliver weights if a data value has no matching category in the targets, if a target category has no respondents and nothing to combine with, if a stratum in the data is missing from the sample counts, or if raking or trimming does not settle. Find out why first.

#### Revision history

| Revision | Date          | Change                                                               |
|----------|---------------|----------------------------------------------------------------------|
| 1        | March 2017    | First issue                                                          |
| 2        | June 2019     | Address samples replace telephone samples                            |
| 3        | January 2022  | “Not answered” category replaces hot-deck imputation                 |
| 4        | February 2025 | Upper limit lowered from 6.0 to 5.0; minimum category size set at 30 |

## hccs\_2025\_data\_weighted.csv

[Open the file](inputs/hccs_2025_data_weighted.csv) · CSV table, 49 KB

| caseid | disp | mode | ivw\_lang | ivw\_date | stratum | adults\_hh | q1 | q2 | q3 | q4 | q5 | q6 | q7 | q8 | q9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25-A-0004 | 110 | 2 | 1 | 2025-07-28 | A | 2 | 1 | 1 | 4 | 1 | 1 | 3 | 1 | 2 |   |
| 25-A-0007 | 110 | 2 | 1 | 2025-07-28 | A | 1 | 1 | 2 | 7 | 2 | 1 | 1 | 1 | 2 |   |
| 25-A-0012 | 110 | 1 | 1 | 2025-08-07 | A | 4 | 1 | 2 | 1 | 3 | 3 | 4 | 1 | 1 | 3 |
| 25-A-0015 | 110 | 1 | 1 | 2025-07-22 | A | 4 | 2 | 1 | 3 | 3 | 2 | 2 | 1 | 1 | 1 |
| 25-A-0017 | 110 | 3 | 1 | 2025-08-15 | A | 1 | 4 | 1 | 1 | 2 | 2 | 3 | 1 | 2 |   |
| 25-A-0018 | 110 | 3 | 2 | 2025-08-11 | A | 3 | 3 | 1 | 2 | 3 | 2 | 3 | 2 | 2 |   |
| 25-A-0020 | 120 | 1 | 1 | 2025-07-23 | A | 3 | 2 | 8 | 2 | 4 | 8 | 4 | 2 | 1 | 1 |
| 25-A-0022 | 110 | 3 | 1 | 2025-07-27 | A | 3 | 1 | 1 | 8 | 4 | 2 | 3 | 2 | 2 |   |
| 25-A-0024 | 110 | 3 | 1 | 2025-08-17 | A | 3 | 1 | 8 | 2 | 2 | 3 | 8 | 2 | 2 |   |
| 25-A-0028 | 110 | 1 | 2 | 2025-07-16 | A | 1 | 3 | 1 | 1 | 1 | 1 | 2 | 1 | 2 |   |
| 25-A-0029 | 110 | 1 | 1 | 2025-07-22 | A | 4 | 3 | 8 | 2 | 3 | 1 | 3 | 1 | 2 |   |
| 25-A-0047 | 110 | 1 | 1 | 2025-07-23 | A | 2 | 2 | 1 | 3 | 4 | 2 | 3 | 1 | 2 |   |
| 25-A-0054 | 110 | 1 | 1 | 2025-07-17 | A | 4 | 1 | 1 | 2 | 3 | 2 | 3 | 2 | 1 | 2 |
| 25-A-0055 | 110 | 1 | 1 | 2025-07-28 | A | 3 | 2 | 1 | 2 | 3 | 3 | 2 | 1 | 1 | 2 |
| 25-A-0063 | 110 | 3 | 1 | 2025-07-29 | A | 1 | 2 | 2 | 3 |   | 2 | 1 | 2 | 2 |   |
| 25-A-0068 | 110 | 3 | 1 | 2025-08-15 | A | 2 | 1 | 1 | 2 | 4 | 3 | 2 | 1 | 2 |   |
| 25-A-0076 | 110 | 1 | 1 | 2025-07-19 | A | 2 | 3 | 1 | 7 | 1 | 2 | 2 | 2 | 2 |   |
| 25-A-0077 | 110 | 1 | 2 | 2025-07-24 | A | 1 | 2 | 2 | 2 | 4 | 1 | 3 | 1 | 2 |   |
| 25-A-0083 | 110 | 2 | 1 | 2025-07-27 | A | 2 | 3 | 8 | 4 | 2 | 3 | 2 | 1 | 2 |   |
| 25-A-0099 | 110 | 3 | 1 | 2025-08-09 | A | 2 | 1 | 2 | 4 | 9 | 2 | 4 | 1 | 1 | 1 |
| 25-A-0104 | 110 | 1 | 1 | 2025-07-23 | A | 6 | 3 | 1 | 1 | 2 | 3 | 3 | 1 | 2 |   |
| 25-A-0107 | 110 | 3 | 1 | 2025-08-08 | A | 1 | 1 | 9 | 1 | 4 | 2 | 3 | 2 | 2 |   |
| 25-A-0111 | 110 | 1 | 1 | 2025-07-21 | A | 1 | 2 | 1 | 6 | 2 | 3 | 2 | 1 | 2 |   |
| 25-A-0112 | 110 | 2 | 1 | 2025-08-20 | A | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |   |
| 25-A-0121 | 110 | 3 | 2 | 2025-08-11 | A | 1 | 3 | 1 | 6 | 2 | 3 | 1 | 1 | 2 |   |
| 25-A-0125 | 110 | 2 | 1 | 2025-08-01 | A | 1 | 3 | 2 | 6 | 4 | 3 | 2 | 2 | 1 | 3 |
| 25-A-0135 | 110 | 1 | 1 | 2025-08-06 | A | 1 | 2 | 1 | 3 | 2 | 2 | 1 | 1 | 2 |   |
| 25-A-0145 | 110 | 3 | 2 | 2025-07-24 | A | 2 | 2 | 1 | 7 | 3 | 3 | 2 | 2 | 9 |   |
| 25-A-0150 | 110 | 1 | 1 | 2025-07-16 | A | 2 | 4 | 1 | 1 | 3 | 2 | 4 | 1 | 2 |   |
| 25-A-0161 | 110 | 1 | 1 | 2025-07-26 | A | 2 | 2 | 1 | 7 | 2 | 1 | 2 | 1 | 2 |   |
| 25-A-0164 | 110 | 3 | 2 | 2025-08-08 | A | 3 | 4 | 1 | 8 | 3 | 2 | 1 | 1 | 2 |   |
| 25-A-0166 | 110 | 2 | 1 | 2025-07-23 | A | 1 | 8 | 1 | 7 | 2 | 1 | 8 | 1 | 2 |   |
| 25-A-0167 | 110 | 3 | 2 | 2025-08-03 | A | 2 | 3 | 1 | 3 | 2 | 2 | 2 | 1 | 1 | 1 |
| 25-A-0169 | 110 | 1 | 1 | 2025-08-08 | A | 1 | 2 | 1 | 7 | 2 | 2 | 3 | 1 | 1 | 1 |
| 25-A-0172 | 110 | 3 | 1 | 2025-08-16 | A | 2 | 2 | 1 | 1 | 2 | 3 | 2 | 1 | 2 |   |
| 25-A-0179 | 110 | 1 | 1 | 2025-07-25 | A | 1 | 3 | 1 | 2 | 3 | 1 | 2 | 1 | 2 |   |
| 25-A-0188 | 110 | 3 | 2 | 2025-08-04 | A | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 1 | 2 |   |
| 25-A-0193 | 110 | 1 | 1 | 2025-07-28 | A | 2 | 3 | 2 | 2 | 4 | 1 | 4 | 2 | 1 | 3 |
| 25-A-0197 | 110 | 1 | 1 | 2025-07-19 | A | 1 | 4 | 1 | 1 | 3 | 2 | 2 | 1 | 2 |   |
| 25-A-0213 | 110 | 1 | 2 | 2025-07-31 | A | 3 | 1 | 2 | 2 | 3 | 1 | 2 | 2 | 1 | 2 |
| 25-A-0224 | 110 | 1 | 1 | 2025-07-27 | A | 2 | 1 | 2 | 4 | 8 | 1 | 3 | 1 | 2 |   |
| 25-A-0243 | 110 | 1 | 1 | 2025-07-19 | A | 4 | 3 | 1 | 7 | 4 | 2 | 2 | 1 | 1 | 2 |
| 25-A-0247 | 110 | 2 | 1 | 2025-08-19 | A | 1 | 1 | 1 | 6 | 2 | 1 | 1 | 1 | 2 |   |
| 25-A-0258 | 110 | 2 | 2 | 2025-07-26 | A | 2 | 3 | 2 | 2 | 4 | 2 | 3 | 1 | 2 |   |
| 25-A-0262 | 110 | 3 | 1 | 2025-08-04 | A | 2 | 2 | 8 | 2 | 3 | 3 | 1 | 1 | 2 |   |
| 25-A-0265 | 110 | 3 | 2 | 2025-08-18 | A | 2 | 2 | 2 | 5 | 3 | 3 |   | 1 | 1 | 2 |
| 25-A-0266 | 110 | 3 | 2 | 2025-07-26 | A | 1 | 2 | 8 | 4 | 8 | 2 | 2 | 1 | 2 |   |
| 25-A-0270 | 110 | 1 | 1 | 2025-07-18 | A | 1 | 4 | 1 | 1 | 3 | 1 | 4 | 1 | 1 | 1 |
| 25-A-0273 | 110 | 1 | 1 | 2025-07-27 | A | 4 | 1 | 1 | 5 | 3 | 3 | 2 | 1 | 1 | 1 |
| 25-A-0281 | 110 | 3 | 1 | 2025-08-05 | A | 3 | 4 | 1 | 1 | 3 | 3 | 1 | 1 | 2 |   |
| 25-A-0283 | 110 | 1 | 2 | 2025-07-24 | A | 2 | 3 | 2 | 1 | 4 | 2 | 8 | 2 | 1 | 2 |
| 25-A-0285 | 110 | 3 | 1 | 2025-08-08 | A | 2 | 2 | 1 | 2 | 4 | 2 | 3 | 1 | 2 |   |
| 25-A-0287 | 110 | 1 | 1 | 2025-08-07 | A | 1 | 3 | 8 | 1 | 3 | 3 | 4 | 1 | 2 |   |
| 25-A-0303 | 110 | 1 | 1 | 2025-07-24 | A | 2 | 1 | 1 | 2 | 9 | 1 | 2 | 1 | 2 |   |
| 25-A-0322 | 110 | 3 | 1 | 2025-08-05 | A | 2 | 2 | 8 | 3 | 4 | 2 | 3 | 1 | 2 |   |
| 25-A-0341 | 110 | 1 | 1 | 2025-07-26 | A | 1 | 3 | 2 | 7 | 4 | 3 | 2 | 1 | 2 |   |
| 25-A-0350 | 120 | 1 | 1 | 2025-07-30 | A | 2 | 3 | 1 | 4 | 4 | 3 | 2 | 1 |   |   |
| 25-A-0358 | 110 | 3 | 1 | 2025-08-08 | A | 2 | 2 | 1 | 5 | 3 | 3 | 4 | 1 | 1 | 3 |
| 25-A-0366 | 110 | 1 | 2 | 2025-07-26 | A | 2 | 2 | 1 | 5 | 4 | 1 | 2 | 2 | 2 |   |

… (633 more rows and more columns in the original file)

## hccs\_2025\_weighting\_summary.xlsx

[Open the file](inputs/hccs_2025_weighting_summary.xlsx) · Excel workbook, 9 KB

**Sheet: Summary**

| Weighting summary: Hidalgo County Community Survey 2025 |   |   |   |
|---|---|---|---|
| Client | Arroyo Colorado Community Foundation |   |   |
| Field dates | July 14 to August 24, 2025 |   |   |
| Weighted by | Frank Jacobs |   |   |
| Date weighted | September 5, 2025 |   |   |
| Records in data file | 692 |   |   |
| Completes weighted | 662 |   |   |
| Partials, not weighted | 30 |   |   |
| Completes with adult count set to 2 | 14 |   |   |
| Raking variables | Sex by age, Education, Hispanic origin, Area |   |   |
| Cases above 5.0 after first rake | 6 |   |   |
| Cases below 0.2 after first rake | 47 |   |   |
| Smallest final weight | 0.1999 |   |   |
| Largest final weight | 5.0056 |   |   |
| Mean final weight | 1 |   |   |
| Design effect | 1.8955 |   |   |
| Effective sample size | 349.24 |   |   |
| Margin of error, 95%, full sample (points) | 5.244 |   |   |
| Categories combined (fewer than 30 completes) |   |   |   |
| Raking variable | Category | Completes | Combined with |
| Sex by age | Men 18-29 | 15 | Men 30-44 |
| Sex by age | Women 18-29 | 24 | Women 30-44 |

**Sheet: Margins**

| Sample against targets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Raking variable | Category | Completes | Unweighted % | Base-weighted % | Target % | Final weighted % | Final minus target |
| Sex by age | Men 18-29 + Men 30-44 | 66 | 9.9698 | 11.4917 | 25.2674 | 25.2675 | 0 |
| Sex by age | Men 45-64 | 106 | 16.0121 | 16.7257 | 13.5114 | 13.5114 | 0 |
| Sex by age | Men 65+ | 101 | 15.2568 | 12.6932 | 7.2757 | 7.2757 | 0 |
| Sex by age | Women 18-29 + Women 30-44 | 102 | 15.4079 | 16.9529 | 26.2651 | 26.2652 | 0 |
| Sex by age | Women 45-64 | 129 | 19.4864 | 20.6049 | 15.27 | 15.2699 | 0 |
| Sex by age | Women 65+ | 136 | 20.5438 | 18.2529 | 9.1315 | 9.1315 | 0 |
| Sex by age | Not answered | 22 | 3.3233 | 3.2787 | 3.2787 | 3.2788 | 0 |
| Education | Less than high school | 161 | 24.3202 | 22.5305 | 30.8891 | 30.8891 | 0 |
| Education | High school or GED | 131 | 19.7885 | 20.8645 | 26.8321 | 26.8321 | 0 |
| Education | Some college or associate | 191 | 28.852 | 28.5522 | 23.5259 | 23.526 | 0 |
| Education | Bachelor's or higher | 164 | 24.7734 | 25.9119 | 16.612 | 16.612 | 0 |
| Education | Not answered | 15 | 2.2659 | 2.1408 | 2.1408 | 2.1408 | 0 |
| Hispanic origin | Hispanic | 535 | 80.8157 | 81.364 | 88.5598 | 88.5599 | 0 |
| Hispanic origin | Not Hispanic | 113 | 17.0695 | 16.1699 | 8.9742 | 8.9741 | 0 |
| Hispanic origin | Not answered | 14 | 2.1148 | 2.466 | 2.466 | 2.466 | 0 |
| Area | McAllen | 148 | 22.3565 | 22.3934 | 16.9294 | 16.9294 | 0 |
| Area | Mission and West County | 106 | 16.0121 | 16.7963 | 15.6854 | 15.6854 | 0 |
| Area | Edinburg, Pharr, San Juan, Alamo | 181 | 27.3414 | 29.5474 | 31.2151 | 31.2151 | 0 |
| Area | Mid-Valley (Weslaco, Donna, Mercedes) | 105 | 15.861 | 15.0612 | 15.9384 | 15.9384 | 0 |
| Area | Unincorporated and rural | 122 | 18.429 | 16.2016 | 20.2316 | 20.2316 | 0 |

**Sheet: Headlines**

| Effect of weighting on headline items |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Headline | Answered (n) | Unweighted % | Weighted % | Change (points) |
| Q1 | Quality of life in the county: excellent or good | 653 | 60.6432 | 60.3033 | -0.3399 |
| Q2 | County headed in the right direction | 651 | 45.4685 | 43.7146 | -1.7539 |
| Q5 | Street flooding a major problem near home | 644 | 35.0932 | 37.1614 | 2.0683 |
| Q8 | Went without medical care because of cost, past 12 months | 654 | 27.2171 | 33.7645 | 6.5473 |
| Q11 | Home internet not reliable enough or no home internet | 654 | 27.6758 | 25.2136 | -2.4622 |

## hccs\_2026\_data.csv

[Open the file](inputs/hccs_2026_data.csv) · CSV table, 54 KB

| caseid | disp | mode | ivw\_lang | ivw\_date | stratum | adults\_hh | q1 | q2 | q3 | q4 | q5 | q6 | q7 | q8 | q9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-A-0002 | 110 | 3 | 1 | 2026-08-20 | A | 2 | 4 | 8 | 6 | 2 | 2 | 3 | 1 | 2 |   |
| 26-A-0005 | 110 | 1 | 1 | 2026-07-20 | A | 2 | 2 | 8 | 2 | 3 | 2 | 3 | 2 | 2 |   |
| 26-A-0010 | 110 | 3 | 1 | 2026-07-22 | A | 1 | 4 | 2 | 6 | 8 | 2 | 1 | 1 | 2 |   |
| 26-A-0024 | 110 | 2 | 1 | 2026-07-26 | A | 2 | 2 | 8 | 3 | 2 | 2 | 3 | 1 | 2 |   |
| 26-A-0032 | 110 | 1 | 1 | 2026-07-26 | A | 1 | 3 | 8 | 5 | 2 | 2 | 4 | 1 | 1 | 3 |
| 26-A-0056 | 110 | 3 | 1 | 2026-07-31 | A | 2 | 3 | 2 | 2 | 8 | 1 | 2 | 2 | 2 |   |
| 26-A-0057 | 110 | 1 | 1 | 2026-07-30 | A | 1 | 3 | 2 | 1 | 2 | 3 | 4 | 1 | 2 |   |
| 26-A-0059 | 110 | 1 | 2 | 2026-07-24 | A | 1 | 1 | 1 | 8 | 1 | 3 | 3 | 1 | 1 | 3 |
| 26-A-0060 | 110 | 1 | 1 | 2026-08-21 | A | 4 | 2 | 2 | 7 | 3 | 1 | 2 | 2 | 2 |   |
| 26-A-0080 | 110 | 1 | 1 | 2026-07-29 | A | 1 | 2 | 1 | 7 | 4 | 3 | 3 | 1 | 2 |   |
| 26-A-0081 | 110 | 1 | 1 | 2026-07-14 | A | 2 | 1 | 2 | 3 | 3 | 1 | 3 | 1 | 2 |   |
| 26-A-0082 | 110 | 1 | 1 | 2026-08-03 | A | 1 | 3 | 1 | 5 | 2 | 3 | 3 | 1 | 1 | 2 |
| 26-A-0090 | 110 | 3 | 1 | 2026-08-17 | A | 2 | 3 | 1 | 5 | 3 | 1 | 2 | 1 | 2 |   |
| 26-A-0099 | 110 | 3 | 1 | 2026-08-13 | A | 2 | 4 | 1 | 4 | 2 | 2 | 4 | 1 | 2 |   |
| 26-A-0138 | 110 | 3 | 1 | 2026-08-07 | A | 2 | 1 | 2 | 1 | 4 | 3 | 4 | 1 | 2 |   |
| 26-A-0142 | 110 | 3 | 1 | 2026-08-11 | A | 2 | 1 | 1 | 1 | 8 | 3 | 2 | 1 | 2 |   |
| 26-A-0144 | 110 | 2 | 1 | 2026-07-19 | A | 4 | 2 | 1 | 1 | 3 | 2 | 3 | 1 | 2 |   |
| 26-A-0145 | 110 | 2 | 1 | 2026-07-29 | A | 2 | 2 | 2 | 5 | 2 | 3 | 3 | 1 | 2 |   |
| 26-A-0151 | 110 | 3 | 1 | 2026-07-26 | A | 2 | 2 | 1 | 4 | 2 | 3 | 3 | 1 | 1 | 2 |
| 26-A-0164 | 110 | 3 | 1 | 2026-08-17 | A | 1 | 2 | 1 | 4 | 2 | 3 | 2 | 1 | 2 |   |
| 26-A-0165 | 110 | 1 | 2 | 2026-07-30 | A | 99 | 1 | 1 | 9 | 2 | 2 | 2 | 2 | 1 | 1 |
| 26-A-0174 | 110 | 2 | 1 | 2026-07-16 | A | 1 | 2 | 2 | 5 | 2 | 2 | 3 | 2 | 2 |   |
| 26-A-0175 | 110 | 3 | 2 | 2026-08-03 | A | 1 | 2 | 2 | 2 | 2 | 1 | 8 | 1 | 1 | 1 |
| 26-A-0190 | 110 | 1 | 1 | 2026-07-27 | A | 2 | 1 | 2 | 1 | 3 | 2 | 4 | 1 | 8 |   |
| 26-A-0197 | 110 | 3 | 2 | 2026-07-27 | A | 2 | 4 | 1 | 1 | 4 | 2 | 3 | 1 | 2 |   |
| 26-A-0200 | 110 | 1 | 1 | 2026-07-15 | A | 3 | 3 | 1 | 1 | 1 | 3 | 8 | 1 | 1 | 1 |
| 26-A-0210 | 110 | 2 | 1 | 2026-08-10 | A | 1 | 1 | 1 | 1 | 4 | 1 | 2 | 1 | 2 |   |
| 26-A-0211 | 110 | 1 | 2 | 2026-07-18 | A | 4 | 3 | 1 | 6 | 3 | 1 | 3 | 1 | 1 | 1 |
| 26-A-0214 | 110 | 3 | 1 | 2026-08-11 | A | 2 | 3 | 2 | 2 | 3 | 2 | 3 | 1 | 2 |   |
| 26-A-0220 | 110 | 1 | 2 | 2026-07-15 | A | 2 | 3 | 8 | 2 | 2 | 1 | 4 | 2 | 2 |   |
| 26-A-0222 | 110 | 3 | 1 | 2026-07-27 | A | 3 | 3 | 2 | 3 | 3 | 2 | 2 | 2 | 2 |   |
| 26-A-0223 | 110 | 1 | 1 | 2026-07-18 | A | 3 | 4 | 1 | 8 | 2 | 3 | 2 | 1 | 2 |   |
| 26-A-0229 | 110 | 3 | 1 | 2026-07-31 | A | 3 | 1 | 1 | 8 | 4 | 3 | 3 | 1 | 2 |   |
| 26-A-0233 | 120 | 1 | 1 | 2026-07-25 | A | 4 | 3 | 1 | 6 | 2 | 2 | 3 | 1 | 2 |   |
| 26-A-0242 | 110 | 3 | 1 | 2026-08-15 | A | 2 | 2 | 1 | 1 | 8 | 3 | 3 | 1 | 2 |   |
| 26-A-0249 | 110 | 3 | 1 | 2026-08-04 | A | 2 | 2 | 1 | 4 | 2 | 1 | 2 | 1 | 2 |   |
| 26-A-0256 | 110 | 3 | 1 | 2026-08-12 | A | 2 | 1 | 1 | 4 | 2 | 3 | 3 | 8 | 2 |   |
| 26-A-0257 | 110 | 2 | 2 | 2026-07-25 | A | 2 | 1 | 8 | 1 | 4 | 1 | 2 | 2 | 1 | 3 |
| 26-A-0261 | 110 | 1 | 1 | 2026-07-20 | A | 4 | 2 | 2 | 7 | 4 | 8 | 2 | 1 | 2 |   |
| 26-A-0277 | 110 | 2 | 1 | 2026-07-19 | A | 2 | 2 | 1 | 7 | 3 | 2 | 4 | 2 | 2 |   |
| 26-A-0280 | 110 | 1 | 1 | 2026-07-27 | A | 4 | 3 | 2 | 2 | 1 | 2 | 4 | 1 | 1 | 2 |
| 26-A-0284 | 110 | 3 | 1 | 2026-07-25 | A | 1 | 2 | 1 | 5 | 2 | 2 | 2 | 2 | 2 |   |
| 26-A-0285 | 110 | 2 | 1 | 2026-08-07 | A | 1 | 2 | 2 | 3 | 4 | 2 | 2 | 1 | 2 |   |
| 26-A-0294 | 110 | 1 | 1 | 2026-07-31 | A | 2 | 2 | 1 | 2 | 3 | 2 | 2 | 1 | 2 |   |
| 26-A-0302 | 110 | 3 | 1 | 2026-08-16 | A | 2 | 3 | 1 | 5 | 9 | 2 | 2 | 1 | 2 |   |
| 26-A-0319 | 110 | 1 | 2 | 2026-07-27 | A | 4 | 3 | 1 | 1 | 3 | 2 | 3 | 1 | 2 |   |
| 26-A-0326 | 120 | 2 | 1 | 2026-07-27 | A | 1 | 1 | 2 | 4 | 3 | 2 | 2 | 2 | 2 |   |
| 26-A-0329 | 110 | 1 | 1 | 2026-08-23 | A | 2 | 4 | 1 | 5 | 3 | 2 | 2 | 2 | 2 |   |
| 26-A-0349 | 110 | 3 | 2 | 2026-07-30 | A | 2 | 2 | 2 | 3 | 3 | 3 | 2 | 1 | 1 | 1 |
| 26-A-0353 | 110 | 1 | 2 | 2026-08-23 | A | 1 | 1 | 1 | 1 | 3 | 1 | 3 | 1 | 2 |   |
| 26-A-0359 | 110 | 3 | 1 | 2026-07-25 | A | 1 | 3 | 2 | 4 | 2 | 1 | 3 | 1 | 2 |   |
| 26-A-0374 | 110 | 1 | 1 | 2026-08-18 | A | 2 | 1 | 2 | 2 | 2 | 1 | 3 | 2 | 2 |   |
| 26-A-0381 | 110 | 3 | 1 | 2026-07-22 | A | 1 | 2 | 1 | 4 | 2 | 2 | 2 | 2 | 2 |   |
| 26-A-0400 | 110 | 3 | 1 | 2026-08-16 | A | 1 | 3 | 1 | 2 | 1 | 1 | 4 |   | 2 |   |
| 26-A-0414 | 120 | 3 | 1 | 2026-08-04 | A | 1 | 3 | 2 | 7 | 3 |   |   |   |   |   |
| 26-A-0417 | 110 | 3 | 2 | 2026-08-01 | A | 1 | 3 | 8 | 1 | 3 | 2 | 4 | 1 | 2 |   |
| 26-A-0427 | 110 | 3 | 2 | 2026-07-26 | A | 2 | 2 | 1 | 1 | 1 | 2 | 8 | 1 | 1 | 1 |
| 26-A-0430 | 110 | 2 | 1 | 2026-07-18 | A | 1 | 3 | 2 | 4 | 8 | 1 | 2 | 1 | 2 |   |
| 26-A-0434 | 110 | 1 | 1 | 2026-07-24 | A | 3 | 2 | 2 | 2 | 3 | 2 | 2 | 1 | 1 | 1 |

… (754 more rows and more columns in the original file)

## hccs\_codebook.xlsx

[Open the file](inputs/hccs_codebook.xlsx) · Excel workbook, 10 KB

**Sheet: Codebook**

| Hidalgo County Community Survey: codebook, 2025 and 2026 |   |   |   |   |
|---|---|---|---|---|
| Same questionnaire both years except own\_rent, added in 2026. Blank = not asked, skipped on a paper form, or the interview ended before the question. |   |   |   |   |
| Variable | Question or description | Code | Meaning | Weighting category |
| caseid | Case ID: year, stratum, address number |   |   |   |
| disp | Final disposition | 110 | Complete |   |
|   |   | 120 | Partial, ended before the demographic questions |   |
| mode | Mode of interview | 1 | Web |   |
|   |   | 2 | Telephone |   |
|   |   | 3 | Paper |   |
| ivw\_lang | Language of interview | 1 | English |   |
|   |   | 2 | Spanish |   |
| ivw\_date | Date completed or ended (paper: date received) | YYYY-MM-DD |   |   |
| stratum | Sample stratum of the address | A | McAllen | McAllen |
|   |   | B | Mission and West County | Mission and West County |
|   |   | C | Edinburg, Pharr, San Juan, Alamo | Edinburg, Pharr, San Juan, Alamo |
|   |   | D | Mid-Valley (Weslaco, Donna, Mercedes) | Mid-Valley (Weslaco, Donna, Mercedes) |
|   |   | E | Unincorporated and rural | Unincorporated and rural |
| adults\_hh | Including yourself, how many adults 18 or older live in this household? | 1-8 | Number of adults |   |
|   |   | 99 | Refused |   |
| q1 | How would you rate the quality of life in Hidalgo County? | 1 | Excellent |   |
|   |   | 2 | Good |   |
|   |   | 3 | Only fair |   |
|   |   | 4 | Poor |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q2 | Is the county generally headed in the right direction, or is it off on the wrong track? | 1 | Right direction |   |
|   |   | 2 | Wrong track |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q3 | Which one of these matters most for the county to work on? | 1 | Jobs and wages |   |
|   |   | 2 | Health care |   |
|   |   | 3 | Schools |   |
|   |   | 4 | Drainage and flooding |   |
|   |   | 5 | Roads and traffic |   |
|   |   | 6 | Crime |   |
|   |   | 7 | Housing costs |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q4 | How would you rate drainage in your neighborhood? | 1 | Excellent |   |
|   |   | 2 | Good |   |
|   |   | 3 | Only fair |   |
|   |   | 4 | Poor |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q5 | How much of a problem is street flooding near your home? | 1 | Major problem |   |
|   |   | 2 | Minor problem |   |
|   |   | 3 | Not a problem |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q6 | How would you rate the job local governments do of working together? | 1 | Excellent |   |
|   |   | 2 | Good |   |
|   |   | 3 | Only fair |   |
|   |   | 4 | Poor |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q7 | Do you have any kind of health insurance now? | 1 | Yes |   |
|   |   | 2 | No |   |
|   |   | 8 | Don't know |   |
|   |   | 9 | Refused |   |
| q8 | In the past 12 months, did you go without medical care you needed because of the cost? | 1 | Yes |   |

… (53 more rows in the original file)

**Sheet: Headline items**

| Headline items for the weighting summary |   |   |
|---|---|---|
| Percent giving one of the listed codes. Base: everyone who answered the question, don't know included; refused and blank left out. |   |   |
| Variable | Headline | Codes counted |
| q1 | Quality of life in the county: excellent or good | 1, 2 |
| q2 | County headed in the right direction | 1 |
| q5 | Street flooding a major problem near home | 1 |
| q8 | Went without medical care because of cost, past 12 months | 1 |
| q11 | Home internet not reliable enough or no home internet | 3, 4 |

## hccs\_targets\_and\_sample.xlsx

[Open the file](inputs/hccs_targets_and_sample.xlsx) · Excel workbook, 10 KB

**Sheet: 2026 targets**

| Hidalgo County Community Survey 2026: raking targets |   |   |   |   |
|---|---|---|---|---|
| Adults 18 and over living in households, Hidalgo County. Compiled by L. Berry, August 2026, from Census Bureau ACS 5-year tables; rounded to the nearest 10. |   |   |   |   |
| Raking variable | Category | Adults 18+ | If under 30, combine with | Survey variable |
| Sex by age | Men 18-29 | 79110 | Men 30-44 | sex, age (age\_grp when age is refused) |
| Sex by age | Men 30-44 | 83370 | Men 18-29 | sex, age (age\_grp when age is refused) |
| Sex by age | Men 45-64 | 87240 | Men 65+ | sex, age (age\_grp when age is refused) |
| Sex by age | Men 65+ | 47950 | Men 45-64 | sex, age (age\_grp when age is refused) |
| Sex by age | Women 18-29 | 77830 | Women 30-44 | sex, age (age\_grp when age is refused) |
| Sex by age | Women 30-44 | 90880 | Women 18-29 | sex, age (age\_grp when age is refused) |
| Sex by age | Women 45-64 | 98510 | Women 65+ | sex, age (age\_grp when age is refused) |
| Sex by age | Women 65+ | 60290 | Women 45-64 | sex, age (age\_grp when age is refused) |
| Education | Less than high school | 192380 | High school or GED | educ |
| Education | High school or GED | 172440 | Less than high school | educ |
| Education | Some college or associate | 151360 | Bachelor's or higher | educ |
| Education | Bachelor's or higher | 108970 | Some college or associate | educ |
| Hispanic origin | Hispanic | 567240 |   | hisp |
| Hispanic origin | Not Hispanic | 57940 |   | hisp |
| Area | McAllen | 105620 |   | stratum |
| Area | Mission and West County | 98930 |   | stratum |
| Area | Edinburg, Pharr, San Juan, Alamo | 195480 |   | stratum |
| Area | Mid-Valley (Weslaco, Donna, Mercedes) | 98840 |   | stratum |
| Area | Unincorporated and rural | 126310 |   | stratum |
| Tenure | Owner | 429870 |   | own\_rent |
| Tenure | Renter | 195290 |   | own\_rent |

**Sheet: 2026 sample**

| Hidalgo County Community Survey 2026: address sample by stratum |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Final counts from field operations (C. Powell). Replicate 10 was held back in strata B and C. |   |   |   |   |   |   |
| Stratum | Area | Addresses on frame | Addresses sampled | Addresses released | Completes | Partials |
| A | McAllen | 55640 | 1000 | 1000 | 158 | 6 |
| B | Mission and West County | 45790 | 900 | 810 | 116 | 6 |
| C | Edinburg, Pharr, San Juan, Alamo | 84730 | 1500 | 1350 | 225 | 5 |
| D | Mid-Valley (Weslaco, Donna, Mercedes) | 46050 | 900 | 900 | 131 | 6 |
| E | Unincorporated and rural | 54420 | 1300 | 1300 | 156 | 4 |
| Total |   | 286630 | 5600 | 5360 | 786 | 27 |

**Sheet: 2025 targets**

| Hidalgo County Community Survey 2025: raking targets |   |   |   |   |
|---|---|---|---|---|
| Adults 18 and over living in households, Hidalgo County. Compiled by L. Berry, August 2025, from Census Bureau ACS 5-year tables; rounded to the nearest 10. |   |   |   |   |
| Raking variable | Category | Adults 18+ | If under 30, combine with | Survey variable |
| Sex by age | Men 18-29 | 78420 | Men 30-44 | sex, age (age\_grp when age is refused) |
| Sex by age | Men 30-44 | 82650 | Men 18-29 | sex, age (age\_grp when age is refused) |
| Sex by age | Men 45-64 | 86130 | Men 65+ | sex, age (age\_grp when age is refused) |
| Sex by age | Men 65+ | 46380 | Men 45-64 | sex, age (age\_grp when age is refused) |
| Sex by age | Women 18-29 | 77260 | Women 30-44 | sex, age (age\_grp when age is refused) |
| Sex by age | Women 30-44 | 90170 | Women 18-29 | sex, age (age\_grp when age is refused) |
| Sex by age | Women 45-64 | 97340 | Women 65+ | sex, age (age\_grp when age is refused) |
| Sex by age | Women 65+ | 58210 | Women 45-64 | sex, age (age\_grp when age is refused) |
| Education | Less than high school | 194610 | High school or GED | educ |
| Education | High school or GED | 169050 | Less than high school | educ |
| Education | Some college or associate | 148220 | Bachelor's or higher | educ |
| Education | Bachelor's or higher | 104660 | Some college or associate | educ |
| Hispanic origin | Hispanic | 559830 |   | hisp |
| Hispanic origin | Not Hispanic | 56730 |   | hisp |
| Area | McAllen | 104380 |   | stratum |
| Area | Mission and West County | 96710 |   | stratum |
| Area | Edinburg, Pharr, San Juan, Alamo | 192460 |   | stratum |
| Area | Mid-Valley (Weslaco, Donna, Mercedes) | 98270 |   | stratum |
| Area | Unincorporated and rural | 124740 |   | stratum |

**Sheet: 2025 sample**

| Hidalgo County Community Survey 2025: address sample by stratum |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Final counts from field operations (C. Powell). All replicates released. |   |   |   |   |   |   |
| Stratum | Area | Addresses on frame | Addresses sampled | Addresses released | Completes | Partials |
| A | McAllen | 54870 | 900 | 900 | 148 | 7 |
| B | Mission and West County | 44310 | 700 | 700 | 106 | 5 |
| C | Edinburg, Pharr, San Juan, Alamo | 82940 | 1200 | 1200 | 181 | 8 |
| D | Mid-Valley (Weslaco, Donna, Mercedes) | 45620 | 800 | 800 | 105 | 8 |
| E | Unincorporated and rural | 53180 | 1000 | 1000 | 122 | 2 |
| Total |   | 280920 | 4600 | 4600 | 662 | 30 |
