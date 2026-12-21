# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-07\_policy\_sections\_5-6.pdf

[Open the file](inputs/CR-07_policy_sections_5-6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CR-07 v4   Sections 5 and 6
Page 1
Calloway Pacific Foodservice, Inc.
Credit Policy CR-07: Credit Scoring Models
Sections 5 and 6 (extract). Policy owner: VP and Treasurer. Version 4, effective 1 January 2026.
5. Ongoing monitoring
5.1 Frequency. Every scoring model in use is monitored each quarter. Results go to the Credit Risk Committee
within 45 calendar days of quarter end.
5.2 Populations. The current population is every valid score dated in the quarter being reported. The performance
population is every valid score dated in the latest four consecutive quarters for which the full 12-month outcome
window has closed. Results for each of those four quarters are also shown separately as a trend. Voided scores are
left out. Each valid score is one observation, so an account scored twice is counted twice.
5.3 Default. The default definition is the one approved with the model. A score counts as a default if the account has
a default event dated after the score date and on or before the same date 12 months later. More than one event on
an account still counts as one default for that score.
5.4 Measures and limits.
Area
Measure
Green
Amber
Red
Stability
Population stability index (PSI) across the model
grades, current population against development
sample, natural logarithm
Below 0.10
0.10 to below
0.25
0.25 or more
The same index for each scorecard
characteristic, across its attribute groups. A red
characteristic makes the area at least amber.
Below 0.10
0.10 to below
0.25
0.25 or more
Ranking power
Gini across the model grades on the
performance population, as a relative fall from
the development Gini. KS is reported beside it
with no limit.
Fall below
10%
Fall of 10% to
below 20%
Fall of 20% or
more
Calibration
Observed default rate against assigned PD, by
model grade and overall, on the performance
population
Set in the
monitoring
procedure
Set in the
monitoring
procedure
Set in the
monitoring
procedure
Overrides
Override rate by direction and by reason, current
population. Observed default rate of overridden
scores against the PD of the final grade,
performance population.
Set in the
monitoring
procedure
Set in the
monitoring
procedure
Set in the
monitoring
procedure
Implementation
Every score and model grade recomputed from
the attribute codes
No differences
Not used
Any difference
5.5 Override exceptions. Overrides with no reason code, and overrides of more than two grades, are listed one by
one for the current population and sent to the National Credit Manager. They do not change the status of the
Overrides area unless the monitoring procedure says so.
5.6 Model status. Each area has a status. The status of the model is the worst of the five areas.
5.7 Response. For an amber area, the model owner records the likely cause and the planned action within 30 days.
For a red area, the model owner tells the Committee chair within five business days, and an independent
revalidation starts within 60 days.
5.8 Monitoring procedure. Each model has a written monitoring procedure approved by the model owner. It names
who does each step and by when, describes the checks made on the input files, sets the limits that 5.4 leaves open
and gives the reasons for them, and says how results are reviewed, reported and kept. Monitoring records are kept
for seven years.

--- page 2 of 2 ---
CR-07 v4   Sections 5 and 6
Page 2
Calloway Pacific Foodservice, Inc.
6. Roles
Role
Held by
Responsibility
Committee chair
Tammy Moreno, VP and Treasurer
Receives quarterly results. Decides on use of a model
with red status.
Model owner
Agnieszka Ferguson, Director, Enterprise
Credit Risk
Approves the monitoring procedure. Signs off results
and responses.
Model monitor
Kayla Jimenez, Senior Credit Risk Analyst
Runs the monitoring. May not approve credit lines or
overrides.
Data provider
Bryan Knight, Credit Systems
Supplies the scoring log and default event files.
Override authority
Luis White, National Credit Manager
Accountable for override use. Answers override
exceptions.
Reviewer
Keoni Dunn, Manager, Treasury Risk
Checks each quarterly run before sign-off. Not involved
in building or running it.
```

## IA-2026-031-02\_audit\_observation.pdf

[Open the file](inputs/IA-2026-031-02_audit_observation.pdf) · PDF, 3 KB

```
Internal Audit   IA-2026-031-02
Page 1
Calloway Pacific Foodservice, Inc.
Internal Audit: Observation and Agreed Action
Observation no.
IA-2026-031-02
Audit
Customer credit and collections, fiscal 2026
Date issued
22 June 2026
Rating
Moderate
Prepared by
Maxine Simpson, Internal Audit Manager
Action owner
Agnieszka Ferguson, Director, Enterprise Credit Risk
Due date
31 August 2026
Observation
Policy CR-07 requires quarterly monitoring of every scoring model. Trade Credit Scorecard v3 has been in use since
1 July 2024. It had produced about 9,300 grades by 31 May 2026, and its grades set payment terms and credit lines.
We found no monitoring results for it. An analyst had calculated a stability index twice in 2025, but the working files
were not kept and the two calculations used different populations.
There is no written procedure, and the limits that the policy leaves to the procedure have not been set.
Risk
If customers or economic conditions change, the scorecard can become wrong without anyone noticing. Terms
could be too generous for risky customers, and the reserve for credit losses, which uses the same default rates,
could be too low.
Agreed management action
Enterprise Credit Risk will put in place (1) a repeatable quarterly monitoring tool for TCS v3 that covers all measures
in CR-07 section 5.4, and (2) a monitoring procedure that meets section 5.8. The tool will be run for the quarter
ended 30 June 2026.
What we will check at closure
We will recalculate the reported measures from the source files. We will also trace a sample of scores to their default
outcomes, confirm that a second person could run the tool from the procedure alone, and confirm that each limit has
a stated reason.
```

## TCS3\_model\_summary.docx

[Open the file](inputs/TCS3_model_summary.docx) · Word document, 38 KB

Model ID CRM-012 \| Owner: Enterprise Credit Risk \| Approved by Credit Risk Committee 21 May 2024 \| In use from 1 July 2024

#### 1. Purpose

TCS v3 estimates the chance that a foodservice customer buying on open terms will default within 12 months of being scored. It is used for new accounts and annual reviews where the credit line is \$25,000 or more. Smaller accounts are handled by bureau rule and are not scored.

The score sets a model grade from 1 (lowest risk) to 8 (highest risk). A credit analyst confirms the grade or overrides it, and the final grade sets payment terms and line.

#### 2. How the score is built

Six characteristics are each placed in an attribute group, and each group carries points. The score is 365 plus the six point values. The possible range is 410 to 817. Points and attribute codes are in the Scorecard tab of TCS3_reference_tables.xlsx.

| Characteristic                           | Log field | Groups | Points range | Source                                                           |
|------------------------------------------|-----------|--------|--------------|------------------------------------------------------------------|
| Years in business                        | yib       | 5      | 8 to 79      | Verified against state registration                              |
| Commercial bureau percentile             | cbs       | 5      | 6 to 85      | Bureau refreshed on the score date                               |
| Average days beyond terms, last 6 months | dbt       | 5      | 0 to 88      | Our ledger for existing customers, trade references for new ones |
| Guarantor personal credit score          | pgs       | 5      | 5 to 72      | Pulled with consent on the score date                            |
| Customer segment                         | seg       | 6      | 19 to 66     | Set by the sales division at account opening                     |
| Average bank balance to requested line   | bnk       | 4      | 7 to 62      | Last three bank statements                                       |

Where a bureau file, trade history or guarantor does not exist, the customer gets its own group (C0, D0, P0) with its own points. There are no blank values.

#### 3. Default definition

A customer is in default at the first of: 90 days past due on any invoice of \$500 or more, charge-off, bankruptcy filing, or placement with outside counsel or a collection agency. The outcome window is 12 months from the score date.

#### 4. Development sample and results

The sample is 14,000 scores on accounts opened or continued on open terms between January 2021 and December 2022, with outcomes followed through December 2023. Applicants turned down are not in the sample because they have no payment record with us.

| Grade | Score range   | Scores | Share  | Defaults | Default rate | Assigned PD |
|-------|---------------|--------|--------|----------|--------------|-------------|
| 1     | 725 and above | 1,491  | 10.7%  | 5        | 0.34%        | 0.3%        |
| 2     | 695 to 724    | 1,513  | 10.8%  | 9        | 0.59%        | 0.6%        |
| 3     | 665 to 694    | 1,995  | 14.2%  | 21       | 1.05%        | 1.1%        |
| 4     | 635 to 664    | 2,231  | 15.9%  | 35       | 1.57%        | 1.6%        |
| 5     | 605 to 634    | 2,166  | 15.5%  | 59       | 2.72%        | 2.7%        |
| 6     | 575 to 604    | 1,833  | 13.1%  | 99       | 5.40%        | 5.4%        |
| 7     | 540 to 574    | 1,501  | 10.7%  | 141      | 9.39%        | 9.4%        |
| 8     | Below 540     | 1,270  | 9.1%   | 294      | 23.15%       | 23.1%       |
| Total |               | 14,000 | 100.0% | 663      | 4.74%        |             |

Measured across the eight grades, development Gini is 0.636 and KS is 0.500. The Gini treats customers within a grade as tied (trapezoid method). Assigned PD is the development default rate for the grade, rounded to one decimal.

#### 5. Overrides

An analyst may move the final grade up or down by no more than two grades from the model grade. A reason code must be entered. Codes R01 to R04 support a better grade and R05 to R07 a worse one. The National Credit Manager is accountable for the use of overrides.

Version 2 did not record the model grade separately, so there is no override history before July 2024. In the six-month parallel run of v3, analysts overrode 8% of grades.

#### 6. Known limits of the model

- Delivery-only kitchens were 5% of the sample and 719 scores. Their points rest on thin data, and this type of customer was still new during the sample period.

- The sample period includes 2021, when government relief held down restaurant failures.

- The guarantor score describes a person, and its link to business default is weaker for multi-site groups.

- The model is meant to rank customers and to give a 12-month default rate by grade. It does not estimate the amount lost after default.

## TCS3\_reference\_tables.xlsx

[Open the file](inputs/TCS3_reference_tables.xlsx) · Excel workbook, 9 KB

**Sheet: Grades**

| TCS v3 grade table and development sample (14,000 scores, Jan 2021 to Dec 2022) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Grade | Score from | Score to | Assigned 12-month PD | Dev scores | Dev defaults | Standard terms |
| 1 | 725 | 817 | 0.003 | 1491 | 5 | 30 days, full line |
| 2 | 695 | 724 | 0.006 | 1513 | 9 | 30 days, full line |
| 3 | 665 | 694 | 0.011 | 1995 | 21 | 30 days, full line |
| 4 | 635 | 664 | 0.016 | 2231 | 35 | 21 days, full line |
| 5 | 605 | 634 | 0.027 | 2166 | 59 | 21 days, full line |
| 6 | 575 | 604 | 0.054 | 1833 | 99 | 14 days, full line |
| 7 | 540 | 574 | 0.094 | 1501 | 141 | 14 days, half line |
| 8 | 410 | 539 | 0.231 | 1270 | 294 | 7 days, line capped at \$25,000 |
| Total |   |   |   | 14000 | 663 |   |

**Sheet: Scorecard**

| TCS v3 scorecard: score = 365 + points for each of the six characteristics |   |   |   |   |   |
|---|---|---|---|---|---|
| Log field | Characteristic | Attribute code | Attribute | Points | Dev scores |
| yib | Years in business | Y1 | Under 1 year | 8 | 1353 |
| yib | Years in business | Y2 | 1 to under 3 years | 24 | 2646 |
| yib | Years in business | Y3 | 3 to under 7 years | 41 | 3796 |
| yib | Years in business | Y4 | 7 to under 15 years | 58 | 3413 |
| yib | Years in business | Y5 | 15 years or more | 79 | 2792 |
| cbs | Commercial bureau percentile | C0 | No bureau file | 38 | 1566 |
| cbs | Commercial bureau percentile | C1 | 1 to 20 | 6 | 1722 |
| cbs | Commercial bureau percentile | C2 | 21 to 50 | 34 | 3898 |
| cbs | Commercial bureau percentile | C3 | 51 to 80 | 61 | 4315 |
| cbs | Commercial bureau percentile | C4 | 81 to 100 | 85 | 2499 |
| dbt | Average days beyond terms, last 6 months | D0 | No trade history | 44 | 2008 |
| dbt | Average days beyond terms, last 6 months | D1 | 31 or more | 0 | 1004 |
| dbt | Average days beyond terms, last 6 months | D2 | 16 to 30 | 29 | 2066 |
| dbt | Average days beyond terms, last 6 months | D3 | 6 to 15 | 57 | 3862 |
| dbt | Average days beyond terms, last 6 months | D4 | 0 to 5 | 88 | 5060 |
| pgs | Guarantor personal credit score | P0 | No guarantor (corporate or public body) | 47 | 3416 |
| pgs | Guarantor personal credit score | P1 | Below 620 | 5 | 1381 |
| pgs | Guarantor personal credit score | P2 | 620 to 679 | 26 | 2843 |
| pgs | Guarantor personal credit score | P3 | 680 to 739 | 49 | 3761 |
| pgs | Guarantor personal credit score | P4 | 740 or above | 72 | 2599 |
| seg | Customer segment | INS | Institutional (schools, care homes, public) | 66 | 2100 |
| seg | Customer segment | HTL | Hotel and resort | 52 | 1455 |
| seg | Customer segment | QSR | Quick-service restaurant | 41 | 3323 |
| seg | Customer segment | FSR | Full-service restaurant | 30 | 4948 |
| seg | Customer segment | CAT | Caterer and mobile | 19 | 1455 |
| seg | Customer segment | DLV | Delivery-only kitchen | 22 | 719 |
| bnk | Average bank balance to requested line | B1 | Below 0.5x | 7 | 2406 |
| bnk | Average bank balance to requested line | B2 | 0.5x to under 1x | 25 | 4234 |
| bnk | Average bank balance to requested line | B3 | 1x to under 2x | 43 | 4252 |
| bnk | Average bank balance to requested line | B4 | 2x or more | 62 | 3108 |

**Sheet: Override codes**

| Override reason codes (Up = better final grade than model grade) |   |   |
|---|---|---|
| Code | Direction | Reason |
| R01 | Up | Financial statements reviewed, stronger than score shows |
| R02 | Up | Guarantee or security taken |
| R03 | Up | Parent or group support |
| R04 | Up | Sales request, strategic account |
| R05 | Down | Adverse trade or bureau information since score |
| R06 | Down | Ownership or management change |
| R07 | Down | Site visit or sales rep concern |

## default\_events\_to\_2026-06-30.csv

[Open the file](inputs/default_events_to_2026-06-30.csv) · CSV table, 39 KB

| event\_id | account\_no | event\_date | event\_type | balance |
|---|---|---|---|---|
| E70118 | 279196 | 2024-07-01 | D90 | 1310.34 |
| E70119 | 287702 | 2024-07-01 | BKR | 2971.81 |
| E70120 | 226955 | 2024-07-02 | D90 | 7469.12 |
| E70121 | 262740 | 2024-07-02 | D90 | 7438.24 |
| E70122 | 268326 | 2024-07-02 | D90 | 35856.37 |
| E70123 | 277721 | 2024-07-02 | BKR | 44960.25 |
| E70124 | 242156 | 2024-07-05 | D90 | 19882.07 |
| E70125 | 275220 | 2024-07-05 | D90 | 42396.31 |
| E70126 | 280752 | 2024-07-05 | CHO | 55663.06 |
| E70127 | 293189 | 2024-07-05 | D90 | 11476.29 |
| E70128 | 238116 | 2024-07-09 | D90 | 60094.78 |
| E70129 | 266032 | 2024-07-11 | D90 | 36291.1 |
| E70130 | 242226 | 2024-07-12 | CHO | 16816.88 |
| E70131 | 245455 | 2024-07-12 | D90 | 19842.37 |
| E70132 | 219053 | 2024-07-17 | CHO | 71718.02 |
| E70133 | 243116 | 2024-07-18 | D90 | 130165.36 |
| E70134 | 251325 | 2024-07-18 | LGL | 9309.58 |
| E70135 | 223950 | 2024-07-19 | CHO | 13074.25 |
| E70136 | 200177 | 2024-07-22 | CHO | 42295.02 |
| E70137 | 217901 | 2024-07-22 | D90 | 19368.52 |
| E70138 | 220332 | 2024-07-22 | BKR | 72134.76 |
| E70139 | 214397 | 2024-07-23 | D90 | 10417.87 |
| E70140 | 211438 | 2024-07-24 | D90 | 28771.22 |
| E70141 | 215155 | 2024-07-24 | CHO | 55935.97 |
| E70142 | 257068 | 2024-07-25 | BKR | 40553.8 |
| E70143 | 275020 | 2024-07-25 | LGL | 4442.01 |
| E70144 | 200123 | 2024-07-26 | CHO | 65404.78 |
| E70145 | 200830 | 2024-07-26 | D90 | 4282.1 |
| E70146 | 201077 | 2024-07-26 | D90 | 60952.76 |
| E70147 | 221244 | 2024-07-26 | CHO | 31969.36 |
| E70148 | 233326 | 2024-07-26 | D90 | 8120.87 |
| E70149 | 239684 | 2024-07-26 | D90 | 53559.13 |
| E70150 | 273424 | 2024-07-26 | BKR | 52972.94 |
| E70151 | 288578 | 2024-07-26 | D90 | 89925.9 |
| E70152 | 299397 | 2024-07-26 | D90 | 66415.07 |
| E70153 | 222922 | 2024-07-29 | CHO | 29358.6 |
| E70154 | 244033 | 2024-07-29 | D90 | 28061.34 |
| E70155 | 210443 | 2024-07-30 | D90 | 47836.87 |
| E70156 | 203941 | 2024-07-31 | D90 | 1129.2 |
| E70157 | 233172 | 2024-07-31 | D90 | 53473.74 |
| E70158 | 276150 | 2024-07-31 | D90 | 68586.6 |
| E70159 | 250456 | 2024-08-01 | D90 | 20103.61 |
| E70160 | 259972 | 2024-08-01 | CHO | 30591.47 |
| E70161 | 224235 | 2024-08-02 | D90 | 41316.95 |
| E70162 | 250786 | 2024-08-02 | D90 | 10683.43 |
| E70163 | 286608 | 2024-08-02 | D90 | 4344.54 |
| E70164 | 215921 | 2024-08-05 | D90 | 13689.04 |
| E70165 | 230195 | 2024-08-05 | D90 | 10369.29 |
| E70166 | 280283 | 2024-08-05 | D90 | 28446.14 |
| E70167 | 217800 | 2024-08-06 | BKR | 33608.65 |
| E70168 | 252883 | 2024-08-06 | D90 | 16471.3 |
| E70169 | 202514 | 2024-08-09 | D90 | 99859.77 |
| E70170 | 234649 | 2024-08-09 | BKR | 4927.13 |
| E70171 | 267577 | 2024-08-09 | D90 | 20257.74 |
| E70172 | 203137 | 2024-08-13 | D90 | 10781.81 |
| E70173 | 279739 | 2024-08-13 | D90 | 60686.3 |
| E70174 | 226800 | 2024-08-14 | D90 | 6081.38 |
| E70175 | 237449 | 2024-08-15 | LGL | 13987.59 |
| E70176 | 201527 | 2024-08-16 | LGL | 27706.83 |

… (1,009 more rows in the original file)

## extract\_notes.txt

[Open the file](inputs/extract_notes.txt) · text, 2 KB

```
TCS v3 monitoring extracts
Prepared by Bryan Knight, Credit Systems. Run 8 July 2026, data through 30 June 2026.

FILES
tcs3_scoring_log_2024Q3-2026Q2.csv     9,792 rows, one per score
default_events_to_2026-06-30.csv       1,068 rows, one per default event
Both are cumulative from 1 July 2024. Each quarter I will send full
replacement files in the same column order by the 6th business day after
quarter end. Expect about 1,300 new scores and 160 new events a quarter.

SCORING LOG
score_id        unique
account_no      customer account, repeats when the account is reviewed
customer_dc     distribution center that serves the account
score_date      yyyy-mm-dd
score_type      NEW = new account, REV = annual review
credit_line     line requested or under review in USD, before the
                terms for the final grade are applied
yib cbs dbt pgs seg bnk
                attribute codes, see Scorecard tab of the reference tables
score           score from the engine
model_grade     1 to 8, from the score
final_grade     1 to 8, after analyst decision. Different from model_grade
                means the grade was overridden.
override_code   R01 to R07, blank if no override
analyst_id      credit analyst
status          A = valid, V = voided. A void is a keying error that was
                corrected and scored again the same day. There are 46.

Only accounts opened or kept on open terms are in the log. Declined
applications are not.

DEFAULT EVENTS
event_id        unique
account_no      matches the scoring log
event_date      yyyy-mm-dd
event_type      D90 = 90 days past due, CHO = charge-off, BKR = bankruptcy,
                LGL = placed with counsel or agency
balance         USD owed on the event date

An account can have more than one event, for example D90 and later CHO.
The file covers every open-terms account, so it also has accounts under
$25,000 that are never scored, and accounts last scored under version 2
before July 2024. Those will not match to the log.
```

## tcs3\_scoring\_log\_2024Q3-2026Q2.csv

[Open the file](inputs/tcs3_scoring_log_2024Q3-2026Q2.csv) · CSV table, 732 KB

| score\_id | account\_no | customer\_dc | score\_date | score\_type | credit\_line | yib | cbs | dbt | pgs | seg | bnk | score | model\_grade | final\_grade | override\_code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S410234 | 208147 | RIV1 | 2024-07-01 | REV | 42500 | Y3 | C3 | D4 | P4 | INS | B3 | 736 | 1 | 1 |   |
| S410235 | 231287 | SAC1 | 2024-07-01 | NEW | 87500 | Y5 | C4 | D4 | P3 | QSR | B4 | 769 | 1 | 1 |   |
| S410238 | 243872 | PHX1 | 2024-07-01 | REV | 47500 | Y5 | C2 | D4 | P3 | FSR | B2 | 670 | 3 | 3 |   |
| S410240 | 255166 | LAX1 | 2024-07-01 | NEW | 147500 | Y3 | C1 | D0 | P3 | CAT | B4 | 586 | 6 | 6 |   |
| S410243 | 258412 | LAS1 | 2024-07-01 | NEW | 25000 | Y3 | C3 | D4 | P0 | FSR | B3 | 675 | 3 | 3 |   |
| S410245 | 259250 | LAX2 | 2024-07-01 | REV | 92500 | Y4 | C3 | D4 | P4 | FSR | B2 | 699 | 2 | 2 |   |
| S410246 | 271010 | DEN1 | 2024-07-01 | NEW | 42500 | Y2 | C4 | D3 | P3 | INS | B3 | 689 | 3 | 1 | R03 |
| S410248 | 275285 | SAN1 | 2024-07-01 | NEW | 45000 | Y1 | C2 | D3 | P4 | FSR | B4 | 628 | 5 | 5 |   |
| S410251 | 216439 | SAN1 | 2024-07-02 | REV | 25000 | Y2 | C2 | D3 | P3 | QSR | B2 | 595 | 6 | 5 | R02 |
| S410252 | 217140 | LAX1 | 2024-07-02 | REV | 50000 | Y4 | C0 | D4 | P3 | INS | B1 | 671 | 3 | 3 |   |
| S410254 | 218444 | LAX2 | 2024-07-02 | NEW | 45000 | Y4 | C3 | D2 | P3 | QSR | B1 | 610 | 5 | 3 | R01 |
| S410256 | 218768 | LAX2 | 2024-07-02 | REV | 62500 | Y1 | C1 | D4 | P2 | FSR | B1 | 530 | 8 | 8 |   |
| S410259 | 231973 | LAX1 | 2024-07-02 | REV | 42500 | Y3 | C1 | D1 | P0 | FSR | B2 | 514 | 8 | 8 |   |
| S410261 | 233244 | OAK1 | 2024-07-02 | REV | 67500 | Y2 | C1 | D3 | P4 | FSR | B2 | 579 | 6 | 6 |   |
| S410264 | 238232 | DEN1 | 2024-07-02 | REV | 75000 | Y3 | C3 | D4 | P1 | QSR | B3 | 644 | 4 | 4 |   |
| S410265 | 238232 | DEN1 | 2024-07-02 | REV | 75000 | Y3 | C3 | D4 | P0 | QSR | B3 | 686 | 3 | 3 |   |
| S410267 | 242004 | LAX1 | 2024-07-02 | NEW | 27500 | Y4 | C4 | D4 | P4 | FSR | B1 | 705 | 2 | 2 |   |
| S410269 | 255385 | LAS1 | 2024-07-02 | NEW | 30000 | Y3 | C4 | D4 | P0 | QSR | B2 | 692 | 3 | 3 |   |
| S410270 | 255859 | FRE1 | 2024-07-02 | NEW | 25000 | Y3 | C1 | D0 | P2 | FSR | B1 | 519 | 8 | 8 |   |
| S410272 | 269599 | OAK1 | 2024-07-02 | REV | 47500 | Y3 | C2 | D2 | P3 | CAT | B2 | 562 | 7 | 7 |   |
| S410274 | 277529 | LAX1 | 2024-07-02 | REV | 70000 | Y2 | C2 | D2 | P3 | QSR | B2 | 567 | 7 | 7 |   |
| S410275 | 200895 | LAX1 | 2024-07-03 | NEW | 25000 | Y3 | C4 | D4 | P4 | QSR | B3 | 735 | 1 | 1 |   |
| S410278 | 218172 | LAX1 | 2024-07-03 | REV | 95000 | Y2 | C2 | D1 | P3 | FSR | B3 | 545 | 7 | 7 |   |
| S410279 | 237067 | RIV1 | 2024-07-03 | REV | 87500 | Y4 | C0 | D4 | P2 | INS | B3 | 684 | 3 | 3 |   |
| S410280 | 273153 | RIV1 | 2024-07-03 | REV | 60000 | Y1 | C0 | D3 | P3 | FSR | B2 | 572 | 7 | 7 |   |
| S410281 | 279082 | FRE1 | 2024-07-03 | NEW | 85000 | Y5 | C4 | D3 | P4 | INS | B1 | 731 | 1 | 1 |   |
| S410284 | 282178 | SAC1 | 2024-07-03 | NEW | 30000 | Y2 | C3 | D3 | P0 | QSR | B3 | 638 | 4 | 4 |   |
| S410285 | 293147 | SLC1 | 2024-07-03 | NEW | 75000 | Y4 | C4 | D3 | P3 | FSR | B3 | 687 | 3 | 3 |   |
| S410287 | 299631 | FRE1 | 2024-07-03 | NEW | 45000 | Y1 | C1 | D1 | P1 | QSR | B1 | 432 | 8 | 8 |   |
| S410290 | 205235 | FRE1 | 2024-07-04 | REV | 75000 | Y2 | C3 | D0 | P3 | CAT | B2 | 587 | 6 | 6 |   |
| S410292 | 222958 | OAK1 | 2024-07-04 | NEW | 95000 | Y4 | C3 | D4 | P3 | FSR | B4 | 713 | 2 | 2 |   |
| S410295 | 222980 | PHX2 | 2024-07-04 | NEW | 82500 | Y3 | C3 | D2 | P4 | FSR | B3 | 641 | 4 | 4 |   |
| S410297 | 233802 | OAK1 | 2024-07-04 | NEW | 62500 | Y4 | C4 | D3 | P4 | QSR | B4 | 740 | 1 | 1 |   |
| S410300 | 247771 | SAC1 | 2024-07-04 | REV | 55000 | Y4 | C0 | D4 | P4 | FSR | B2 | 676 | 3 | 3 |   |
| S410301 | 254796 | DEN1 | 2024-07-04 | REV | 45000 | Y2 | C2 | D2 | P0 | CAT | B3 | 561 | 7 | 7 |   |
| S410302 | 257148 | FRE1 | 2024-07-04 | NEW | 182500 | Y2 | C2 | D0 | P3 | INS | B3 | 625 | 5 | 5 |   |
| S410305 | 275423 | LAX1 | 2024-07-04 | REV | 105000 | Y4 | C4 | D4 | P3 | HTL | B3 | 740 | 1 | 1 |   |
| S410308 | 276122 | PHX1 | 2024-07-04 | REV | 40000 | Y4 | C4 | D0 | P0 | QSR | B2 | 665 | 3 | 3 |   |
| S410309 | 292914 | LAS1 | 2024-07-04 | NEW | 90000 | Y5 | C3 | D4 | P0 | FSR | B3 | 713 | 2 | 2 |   |
| S410311 | 299331 | RIV1 | 2024-07-04 | REV | 95000 | Y1 | C2 | D1 | P1 | DLV | B2 | 459 | 8 | 8 |   |
| S410314 | 201440 | SLC1 | 2024-07-05 | REV | 60000 | Y5 | C1 | D0 | P3 | INS | B1 | 616 | 5 | 5 |   |
| S410317 | 201440 | SLC1 | 2024-07-05 | REV | 60000 | Y5 | C4 | D0 | P3 | INS | B1 | 695 | 2 | 2 |   |
| S410319 | 203947 | SAC1 | 2024-07-05 | NEW | 25000 | Y3 | C3 | D4 | P0 | FSR | B3 | 675 | 3 | 3 |   |
| S410322 | 216979 | FRE1 | 2024-07-05 | REV | 47500 | Y3 | C3 | D3 | P0 | FSR | B4 | 663 | 4 | 4 |   |
| S410323 | 218605 | SAN1 | 2024-07-05 | REV | 30000 | Y3 | C3 | D4 | P2 | QSR | B1 | 629 | 5 | 5 |   |
| S410326 | 224682 | LAX1 | 2024-07-05 | REV | 25000 | Y1 | C3 | D3 | P2 | FSR | B3 | 590 | 6 | 6 |   |
| S410329 | 228405 | LAX2 | 2024-07-05 | NEW | 40000 | Y5 | C2 | D4 | P3 | FSR | B2 | 670 | 3 | 3 |   |
| S410330 | 232381 | LAX1 | 2024-07-05 | REV | 155000 | Y2 | C4 | D3 | P0 | QSR | B3 | 662 | 4 | 3 | R04 |
| S410333 | 233092 | RIV1 | 2024-07-05 | REV | 65000 | Y4 | C1 | D3 | P0 | FSR | B4 | 625 | 5 | 3 | R01 |
| S410335 | 247685 | DEN1 | 2024-07-05 | REV | 107500 | Y3 | C2 | D3 | P4 | FSR | B2 | 624 | 5 | 5 |   |
| S410336 | 250560 | SLC1 | 2024-07-05 | REV | 42500 | Y1 | C2 | D4 | P3 | DLV | B1 | 573 | 7 | 7 |   |
| S410339 | 256278 | SLC1 | 2024-07-05 | REV | 60000 | Y5 | C4 | D2 | P3 | HTL | B4 | 721 | 2 | 2 |   |
| S410341 | 281653 | LAS1 | 2024-07-05 | REV | 25000 | Y5 | C3 | D4 | P0 | FSR | B3 | 713 | 2 | 2 |   |
| S410342 | 285339 | DEN1 | 2024-07-05 | REV | 32500 | Y3 | C3 | D2 | P0 | DLV | B2 | 590 | 6 | 6 |   |
| S410343 | 289734 | LAX2 | 2024-07-05 | REV | 132500 | Y2 | C0 | D4 | P3 | INS | B2 | 655 | 4 | 4 |   |
| S410345 | 291954 | LAX1 | 2024-07-05 | REV | 95000 | Y3 | C4 | D4 | P0 | FSR | B3 | 699 | 2 | 2 |   |
| S410346 | 297484 | LAX1 | 2024-07-05 | NEW | 37500 | Y3 | C1 | D1 | P1 | FSR | B3 | 490 | 8 | 8 |   |
| S410347 | 200638 | SAC1 | 2024-07-08 | NEW | 52500 | Y3 | C1 | D3 | P0 | DLV | B2 | 563 | 7 | 7 |   |
| S410348 | 206087 | RIV1 | 2024-07-08 | NEW | 80000 | Y3 | C4 | D0 | P3 | INS | B3 | 693 | 3 | 3 |   |

… (9,733 more rows and more columns in the original file)
