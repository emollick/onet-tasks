# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BEM-SPEC-014\_RSV\_model\_v3.0.docx

[Open the file](inputs/BEM-SPEC-014_RSV_model_v3.0.docx) · Word document, 62 KB

| Document           | BEM-SPEC-014                                                                                                                                                                        |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Version and status | 3.0, approved for the 2026-27 season                                                                                                                                                |
| Author             | Astrid Riley, Lead Biostatistician                                                                                                                                                  |
| Approved by        | Respiratory Modeling Steering Group, 24 November 2026: Earl Davis, MD (chair, Infection Prevention); Linh Willis (Immunization Program); Graciela Sanders (Capacity Command Center) |
| Replaces           | 2.2 (October 2025)                                                                                                                                                                  |

#### 1. Purpose

The model follows RSV spread in the 19-county catchment and converts infections into admissions and midnight bed census at the three campuses. The Capacity Command Center uses it from November to February to set respiratory surge levels under CCC-PLN-007.

Version 2.2 was a single-population spreadsheet. It could not represent infant immunization and it overstated infant admissions in 2025-26. Version 3.0 has three age groups, places immunization on the admission step, and takes length of stay from current-season episodes. It shares no code with v2.2.

| Version | Date     | Change                                                                  |
|---------|----------|-------------------------------------------------------------------------|
| 1.0     | Sep 2023 | First model; single population                                          |
| 2.0     | Oct 2024 | Campus split added                                                      |
| 2.2     | Oct 2025 | School-break multiplier added                                           |
| 3.0     | Nov 2026 | Age groups, immunization, empirical length of stay, simulated intervals |

#### 2. Data and case definition

Source: the weekly RSV episode extract from the Clinical Data Warehouse. Dates are calendar dates; times of day are ignored.

- **Case.** An inpatient or observation episode with its earliest positive specimen collected no more than 7 days before and no more than 3 days after the admission date. All other episodes (hospital-onset, old positives) are left out of every step, including length of stay and census.

- **Age groups (a).** 1: under 12 months. 2: 12 to 59 months. 3: 60 months and over.

- **Weeks.** MMWR weeks, Sunday to Saturday. Week 2026-36 begins 6 September 2026, which is time zero.

- **Fit window.** Admissions from week 2026-36 through the last full week before the extract. Later admissions in the extract are incomplete and are not used in the fit.

#### 3. Model

Deterministic, continuous time in days, closed population. Compartments for each age group are susceptible (S), latent (E), infectious (I), removed (R), and infected persons who will be admitted but are not yet in hospital (P). P is a counting compartment: these persons also remain in E, I or R.

(picture)

> λ_(a)(t) = β κ(t) Σ_(b) \[ C_(ab) ι_(b) I_(b)(t) / N_(b) \] (1)
>
> dS_(a)/dt = −λ_(a)S_(a) (2)
>
> dE_(a)/dt = λ_(a)S_(a) − σE_(a) (3)
>
> dI_(a)/dt = σE_(a) − γI_(a) (4)
>
> dR_(a)/dt = γI_(a) (5)
>
> dP_(a)/dt = h_(a)(t) σE_(a) − δP_(a) admissions per day in group a = δP_(a) (6)
>
> h₁(t) = h₁ \[1 − VE × c(w)\] h₂(t) = h₂ h₃(t) = h₃ (7)

C_(ab) is the mean number of daily contacts a person in group a has with group b. κ(t) is 0.85 in a school-break week and 1 otherwise. c(w) is the protected share of infants in week w. Both κ and c are constant within an MMWR week. h_(a) is the number of admissions to our campuses per infection in group a, so it includes our market share and cannot be read as a hospitalization risk.

**Initial state, 6 September 2026.** S_(a)(0) = s_(a)N_(a). I_(a)(0) = q_(a)I₀, where I₀ is the total number of infectious persons. E_(a)(0) = I_(a)(0)·γ/σ. P_(a)(0) = h_(a)(0)·σE_(a)(0)/δ. R_(a)(0) is the remainder of N_(a).

**Effective reproduction number.** R_(eff)(t) is the largest eigenvalue of the matrix with entries K_(ab) = β κ(t) S_(a)(t) C_(ab) ι_(b) / (γ N_(b)). It is reported at the start of each MMWR week with the κ for that week.

All fixed values (N, C, s, ι, q, σ, γ, δ, VE, κ, c) are in the fixed-inputs workbook for the season. Seasonal forcing is not included; within one season it cannot be separated from β.

#### 4. Estimation

Six parameters are estimated: β, I₀, h₁, h₂, h₃ and k. Observed weekly admissions by age group are independent negative binomial with mean equal to the modeled weekly admissions and variance μ + μ²/k, with one k for all groups and weeks.

Fit by maximum likelihood on the log scale of all six parameters, from at least three different starting points. Standard errors come from the inverse of the observed information matrix on the log scale. Confidence intervals for estimated parameters are Wald intervals on the log scale, back-transformed. The interval for R_(eff) comes from the parameter draws in section 5.

#### 5. Projection

The horizon is the six MMWR weeks after the fit window. Use at least 4,000 draws with a recorded seed. For each draw:

1.  Sample the six log parameters from the multivariate normal with the fitted mean and covariance, and solve the model from time zero.

2.  Draw weekly admissions by age group from the negative binomial with that draw's means and k.

3.  Sum over age groups, then assign each admission to a day of the week with equal probability (1/7) and to a campus with the campus shares.

4.  Run the admissions through the census step in section 6.

**Campus shares** are each campus's proportion of all cases admitted in the last four weeks of the fit window, all ages combined. They are held fixed.

Report the 2.5th, 10th, 50th, 90th and 97.5th percentiles across draws. Round counts to whole numbers and probabilities to two decimals.

#### 6. Length of stay and census

A patient is in the midnight census of date d if admitted on or before d and not discharged on or before d. Length of stay is discharge date minus admission date in days; a same-day discharge has length 0 and is never in the census.

For each campus, estimate S(u) = P(length of stay \> u) by Kaplan-Meier from all cases in the extract, including those admitted after the fit window. Patients still in house are censored at the last complete date in the extract. Set S(u) to zero beyond the longest stay observed.

- **Starting census.** The census on the last day of the fit window (day 0) is observed. Each of those patients, with u₀ days already stayed, is still in house t days later with probability S(u₀+t)/S(u₀).

- **New admissions.** Each projected admission is given a length of stay drawn from S. Projected admissions begin the day after the fit window, even where the extract has partial counts for those days.

System census is the sum of the three campuses within a draw.

#### 7. Scenarios

| Code    | Definition                                                                                                                                                  |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BASE    | κ = 0.85 in all school-break weeks                                                                                                                          |
| NOBREAK | κ = 1.00 in the winter-break weeks (2026-51 and 2026-52). Thanksgiving week stays at 0.85, so the fitted parameters are the same as BASE. Use the same seed |

#### 8. Checks recorded with each run

8.1 S + E + I + R equals N in every age group at every week end.

8.2 N_(a)C_(ab) and N_(b)C_(ba) agree within 1%.

8.3 The starting points reach the same minimum negative log-likelihood (within 0.01).

8.4 Number of Pearson residuals outside ±2, out of weeks × 3, with the week and group of each.

8.5 Cases admitted so far in the first projection week, against the modeled median total for that week. For information only.

#### 9. Outputs

One run workbook in the v3.0 layout, named RSV_model_run_YYYY-WW.xlsx for the last week in the fit window, and the script that produced it. Sheet names, column headings and row order in the layout are fixed because the Command Center dashboard reads them by position. Anything a reader of the run needs to know that has no other cell goes in Run notes on the Run_Info sheet.

Surge levels for the Summary and Census_Daily sheets are the RSV census levels in CCC-PLN-007, Table 1.

## CCC-PLN-007\_Respiratory\_Surge\_Plan\_FY27\_Sec4.pdf

[Open the file](inputs/CCC-PLN-007_Respiratory_Surge_Plan_FY27_Sec4.pdf) · PDF, 4 KB

```
CCC-PLN-007 Respiratory Surge Plan FY27, Section 4 - Chattahoochee Children's Health
Page 1
Respiratory Surge Plan FY27
Section 4. RSV census levels and actions
Plan owner: Graciela Sanders, Director, Capacity Command Center. Nursing lead: Ruben Wood, Associate
Chief Nurse. Effective 1 October 2026 to 30 April 2027.
4.1 Levels
A level is reached when the midnight RSV census at the campus is at or above the number shown. The census
counts inpatients and observation patients. Levels are set by campus; there is no system-wide level.
Table 1. Midnight RSV census at which each level is reached
Campus
Staffed acute and PICU
beds
Level 1
Level 2
Level 3
Kirkwood (KWD)
338
42
56
72
Perimeter North (PMN)
264
30
46
58
South Fulton (SFL)
96
10
16
22
4.2 Actions
Level
Actions
Approval
1
RSV cohorting on designated units. Float respiratory therapists assigned by shift.
Daily bed huddle adds RSV census.
House supervisor
2
Open the campus respiratory surge unit: KWD 5 West (18 beds), PMN 3 South (14
beds), SFL short-stay unit (6 beds). Agency nursing and respiratory therapy
requested. Elective admissions needing an overnight bed reviewed each day.
Associate Chief Nurse
3
Elective overnight admissions deferred for 72 hours, renewable. Inter-campus load
balancing. Outside transfers limited to PICU need.
Chief Medical Officer
and Associate Chief
Nurse
4.3 Planning ahead of a level
Agency contracts need 7 days of notice. The Command Center therefore reviews the RSV model run each
week and may approve Level 2 staffing in advance when the projected census supports it. The review uses the
projected median, the date on which a level is first reached, and the probability of reaching it.
4.4 Standing down
A campus leaves a level after the midnight census has been below it for 5 days in a row. Surge unit staffing is
released at the end of the pay period in which the campus stands down. This rule applies to the actual census.
Model tables show only the date the projected median falls below a level.
4.5 Holiday period
Schedules for 20 December 2026 to 2 January 2027 are fixed by the Tuesday before the period begins.
Changes after that date are made through the on-call pool.
```

## RSV\_model\_fixed\_inputs\_2026-27.xlsx

[Open the file](inputs/RSV_model_fixed_inputs_2026-27.xlsx) · Excel workbook, 17 KB

**Sheet: README**

| RSV Transmission Model v3.0 - fixed inputs, season 2026-27 |   |
|---|---|
| Maintained by: Biostatistics &amp; Epidemiologic Modeling, Chattahoochee Children's Health |   |
| Version of this file: 2026-12-09 (immunization actuals through MMWR week 2026-48) |   |
| Sheet | Contents |
| Population | Catchment residents by county and model age group, mid-2026 planning estimate |
| Contacts | Mean daily contacts C\[a,b\], 3 x 3 |
| Age\_Params | Initial susceptible fraction, relative infectiousness and seeding share by age group |
| Fixed\_Params | Natural-history and immunization constants, school-break multiplier |
| Immunization | Protected share of infants under 12 months by MMWR week |
| Calendar | MMWR week dates and school-break weeks |
| Symbols follow section 3 of the model specification, v3.0. |   |

**Sheet: Population**

| County | &lt;12 mo | 1-4 y | &gt;=5 y | Total |
|---|---|---|---|---|
| Fulton | 13240 | 55370 | 1020790 | 1089400 |
| Gwinnett | 12670 | 52450 | 941180 | 1006300 |
| Cobb | 9760 | 40770 | 733670 | 784200 |
| DeKalb | 8210 | 37700 | 722990 | 768900 |
| Clayton | 3860 | 14940 | 278800 | 297600 |
| Cherokee | 3780 | 13750 | 276570 | 294100 |
| Forsyth | 3340 | 13500 | 266860 | 283700 |
| Henry | 3130 | 13020 | 245650 | 261800 |
| Hall | 2310 | 10310 | 204880 | 217500 |
| Paulding | 2110 | 9680 | 174610 | 186400 |
| Coweta | 1970 | 7400 | 147930 | 157300 |
| Douglas | 1900 | 7060 | 141640 | 150600 |
| Fayette | 1500 | 5780 | 116220 | 123500 |
| Newton | 1280 | 6240 | 113180 | 120700 |
| Bartow | 1280 | 5460 | 108460 | 115200 |
| Walton | 1420 | 5630 | 101850 | 108900 |
| Rockdale | 1080 | 4980 | 89240 | 95300 |
| Barrow | 1130 | 4780 | 88890 | 94800 |
| Spalding | 770 | 3620 | 65010 | 69400 |
| Catchment total | 74740 | 312440 | 5838420 | 6225600 |

**Sheet: Contacts**

| Mean contacts per person per day. Row = age group of the participant (a); column = age group of the contact (b). |   |   |   |
|---|---|---|---|
| a \\ b | &lt;12 mo | 1-4 y | &gt;=5 y |
| &lt;12 mo | 0.31 | 1.12 | 7.4 |
| 1-4 y | 0.268 | 3.24 | 10.6 |
| &gt;=5 y | 0.095 | 0.567 | 11.9 |
| Collapsed from the single-year synthetic matrix for Georgia and balanced to the catchment population (N\_a C\_ab = N\_b C\_ba); shown to 3 decimals. |   |   |   |
| Contacts are for an ordinary school week. School-break weeks are handled by the multiplier in Fixed\_Params. |   |   |   |

**Sheet: Age\_Params**

| Age group | Initial susceptible fraction s\_a (6 Sep 2026) | Relative infectiousness iota\_a | Share of initial infectious persons q\_a | Basis |
|---|---|---|---|---|
| &lt;12 mo | 0.88 | 1 | 0.06 | Residual maternal antibody in youngest infants |
| 1-4 y | 0.62 | 1 | 0.22 | Prior-season infection, seasons 2024-25 and 2025-26 |
| &gt;=5 y | 0.28 | 0.6 | 0.72 | Partial immunity from repeated infection; lower shedding |

**Sheet: Fixed\_Params**

| Symbol | Description | Value | Unit | Note |
|---|---|---|---|---|
| 1/sigma | Mean latent period | 4 | days | Steering Group, 24 Nov 2026 |
| 1/gamma | Mean infectious period | 6 | days | Steering Group, 24 Nov 2026 |
| 1/delta | Mean time from onset of infectiousness to admission | 4 | days | Emergency Department symptom-onset review, 2024-25 |
| VE | Effectiveness of infant immunization against RSV hospitalization | 0.8 | proportion | Applied to admission only; no effect on transmission |
| kappa\_break | Contact multiplier in a school-break week | 0.85 | multiplier | All other weeks 1.00. See Calendar for weeks |

**Sheet: Immunization**

| MMWR week | Week start (Sun) | Maternal vaccine, % | Infant antibody, % | Protected share c(w), % | Status |
|---|---|---|---|---|---|
| 2026-36 | 2026-09-06 | 4 | 2.1 | 6.1 | ACTUAL |
| 2026-37 | 2026-09-13 | 4.2 | 2.2 | 6.4 | ACTUAL |
| 2026-38 | 2026-09-20 | 4.5 | 2.4 | 6.9 | ACTUAL |
| 2026-39 | 2026-09-27 | 5 | 2.8 | 7.8 | ACTUAL |
| 2026-40 | 2026-10-04 | 5.8 | 4.4 | 10.2 | ACTUAL |
| 2026-41 | 2026-10-11 | 6.8 | 8.1 | 14.9 | ACTUAL |
| 2026-42 | 2026-10-18 | 7.8 | 12 | 19.8 | ACTUAL |
| 2026-43 | 2026-10-25 | 8.7 | 15.9 | 24.6 | ACTUAL |
| 2026-44 | 2026-11-01 | 9.5 | 19.4 | 28.9 | ACTUAL |
| 2026-45 | 2026-11-08 | 10.3 | 22.4 | 32.7 | ACTUAL |
| 2026-46 | 2026-11-15 | 10.9 | 24.9 | 35.8 | ACTUAL |
| 2026-47 | 2026-11-22 | 11.5 | 26.6 | 38.1 | ACTUAL |
| 2026-48 | 2026-11-29 | 12 | 28.3 | 40.3 | ACTUAL |
| 2026-49 | 2026-12-06 | 12.4 | 29.6 | 42 | PROJ |
| 2026-50 | 2026-12-13 | 12.7 | 30.8 | 43.5 | PROJ |
| 2026-51 | 2026-12-20 | 13 | 31.7 | 44.7 | PROJ |
| 2026-52 | 2026-12-27 | 13.2 | 32.2 | 45.4 | PROJ |
| 2027-01 | 2027-01-03 | 13.4 | 32.6 | 46 | PROJ |
| 2027-02 | 2027-01-10 | 13.6 | 33 | 46.6 | PROJ |
| Denominator: catchment residents under 12 months. An infant is counted once; nirsevimab and clesrovimab are combined as infant antibody. |   |   |   |   |   |
| Source: Immunization Program registry feed, L. Willis, 8 Dec 2026. PROJ weeks are the Program's planning figures. |   |   |   |   |   |

**Sheet: Calendar**

| MMWR week | Week start (Sun) | Week end (Sat) | School break | kappa(w) |
|---|---|---|---|---|
| 2026-36 | 2026-09-06 | 2026-09-12 |   | 1 |
| 2026-37 | 2026-09-13 | 2026-09-19 |   | 1 |
| 2026-38 | 2026-09-20 | 2026-09-26 |   | 1 |
| 2026-39 | 2026-09-27 | 2026-10-03 |   | 1 |
| 2026-40 | 2026-10-04 | 2026-10-10 |   | 1 |
| 2026-41 | 2026-10-11 | 2026-10-17 |   | 1 |
| 2026-42 | 2026-10-18 | 2026-10-24 |   | 1 |
| 2026-43 | 2026-10-25 | 2026-10-31 |   | 1 |
| 2026-44 | 2026-11-01 | 2026-11-07 |   | 1 |
| 2026-45 | 2026-11-08 | 2026-11-14 |   | 1 |
| 2026-46 | 2026-11-15 | 2026-11-21 |   | 1 |
| 2026-47 | 2026-11-22 | 2026-11-28 | Thanksgiving break | 0.85 |
| 2026-48 | 2026-11-29 | 2026-12-05 |   | 1 |
| 2026-49 | 2026-12-06 | 2026-12-12 |   | 1 |
| 2026-50 | 2026-12-13 | 2026-12-19 |   | 1 |
| 2026-51 | 2026-12-20 | 2026-12-26 | Winter break | 0.85 |
| 2026-52 | 2026-12-27 | 2027-01-02 | Winter break | 0.85 |
| 2027-01 | 2027-01-03 | 2027-01-09 |   | 1 |
| 2027-02 | 2027-01-10 | 2027-01-16 |   | 1 |

## RSV\_run\_workbook\_v3\_layout.xlsx

[Open the file](inputs/RSV_run_workbook_v3_layout.xlsx) · Excel workbook, 18 KB

**Sheet: Run\_Info**

| Item | Entry |
|---|---|
| Run ID |   |
| Model specification version |   |
| Data through (MMWR week / date) |   |
| Extract file name |   |
| Run date |   |
| Prepared by |   |
| Software and package versions |   |
| Script file name |   |
| Random seed / number of draws |   |
| -- Extract counts -- |   |
| Rows read |   |
| Distinct episodes |   |
| Episodes outside case definition |   |
| Episodes meeting case definition |   |
| Episodes in fit (weeks 2026-36 to 2026-48) |   |
| -- Checks (spec section 8) -- |   |
| 8.1 Population conserved |   |
| 8.2 Contact matrix balance |   |
| 8.3 Optimizer starts and minimum negative log-likelihoods |   |
| 8.4 Pearson residuals outside +/-2 |   |
| 8.5 Week 2026-49 to date |   |
| Run notes |   |

**Sheet: Summary**

| Scenario | Campus | RSV census 2026-12-05 (observed) | Peak of median census | Date of peak median | First date median at or above Level 1 | First date median at or above Level 2 | First date median at or above Level 3 | P(max census &gt;= Level 2) | P(max census &gt;= Level 3) | First date median back below Level 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| BASE | KWD |   |   |   |   |   |   |   |   |   |
| BASE | PMN |   |   |   |   |   |   |   |   |   |
| BASE | SFL |   |   |   |   |   |   |   |   |   |
| NOBREAK | KWD |   |   |   |   |   |   |   |   |   |
| NOBREAK | PMN |   |   |   |   |   |   |   |   |   |
| NOBREAK | SFL |   |   |   |   |   |   |   |   |   |
| Horizon 2026-12-06 to 2027-01-16. Enter "None" where a level is not reached (or not left) in the horizon, and "In force" where the observed census on 2026-12-05 is already at or above the level. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Parameters**

| Parameter | Symbol | Estimate | SE (log scale) | Lower 95% | Upper 95% |
|---|---|---|---|---|---|
| Transmission probability per contact | beta |   |   |   |   |
| Infectious persons on 2026-09-06 | I0 |   |   |   |   |
| Admissions per infection, &lt;12 mo, unprotected | h1 |   |   |   |   |
| Admissions per infection, 1-4 y | h2 |   |   |   |   |
| Admissions per infection, &gt;=5 y | h3 |   |   |   |   |
| Negative binomial size | k |   |   |   |   |
| Effective reproduction number on 2026-09-06 (derived) | Reff(0) |   |   |   |   |

**Sheet: Fit\_Weekly**

| MMWR week | Week end | Age group | Observed admissions | Fitted mean | Pearson residual |
|---|---|---|---|---|---|
| 2026-36 | 2026-09-12 | &lt;12 mo |   |   |   |
| 2026-36 | 2026-09-12 | 1-4 y |   |   |   |
| 2026-36 | 2026-09-12 | &gt;=5 y |   |   |   |
| 2026-37 | 2026-09-19 | &lt;12 mo |   |   |   |
| 2026-37 | 2026-09-19 | 1-4 y |   |   |   |
| 2026-37 | 2026-09-19 | &gt;=5 y |   |   |   |
| 2026-38 | 2026-09-26 | &lt;12 mo |   |   |   |
| 2026-38 | 2026-09-26 | 1-4 y |   |   |   |
| 2026-38 | 2026-09-26 | &gt;=5 y |   |   |   |
| 2026-39 | 2026-10-03 | &lt;12 mo |   |   |   |
| 2026-39 | 2026-10-03 | 1-4 y |   |   |   |
| 2026-39 | 2026-10-03 | &gt;=5 y |   |   |   |
| 2026-40 | 2026-10-10 | &lt;12 mo |   |   |   |
| 2026-40 | 2026-10-10 | 1-4 y |   |   |   |
| 2026-40 | 2026-10-10 | &gt;=5 y |   |   |   |
| 2026-41 | 2026-10-17 | &lt;12 mo |   |   |   |
| 2026-41 | 2026-10-17 | 1-4 y |   |   |   |
| 2026-41 | 2026-10-17 | &gt;=5 y |   |   |   |
| 2026-42 | 2026-10-24 | &lt;12 mo |   |   |   |
| 2026-42 | 2026-10-24 | 1-4 y |   |   |   |
| 2026-42 | 2026-10-24 | &gt;=5 y |   |   |   |
| 2026-43 | 2026-10-31 | &lt;12 mo |   |   |   |
| 2026-43 | 2026-10-31 | 1-4 y |   |   |   |
| 2026-43 | 2026-10-31 | &gt;=5 y |   |   |   |
| 2026-44 | 2026-11-07 | &lt;12 mo |   |   |   |
| 2026-44 | 2026-11-07 | 1-4 y |   |   |   |
| 2026-44 | 2026-11-07 | &gt;=5 y |   |   |   |
| 2026-45 | 2026-11-14 | &lt;12 mo |   |   |   |
| 2026-45 | 2026-11-14 | 1-4 y |   |   |   |
| 2026-45 | 2026-11-14 | &gt;=5 y |   |   |   |
| 2026-46 | 2026-11-21 | &lt;12 mo |   |   |   |
| 2026-46 | 2026-11-21 | 1-4 y |   |   |   |
| 2026-46 | 2026-11-21 | &gt;=5 y |   |   |   |
| 2026-47 | 2026-11-28 | &lt;12 mo |   |   |   |
| 2026-47 | 2026-11-28 | 1-4 y |   |   |   |
| 2026-47 | 2026-11-28 | &gt;=5 y |   |   |   |
| 2026-48 | 2026-12-05 | &lt;12 mo |   |   |   |
| 2026-48 | 2026-12-05 | 1-4 y |   |   |   |
| 2026-48 | 2026-12-05 | &gt;=5 y |   |   |   |

**Sheet: Reff\_Weekly**

| MMWR week | Week start | kappa(w) | Reff | Lower 95% | Upper 95% |
|---|---|---|---|---|---|
| 2026-36 | 2026-09-06 | 1 |   |   |   |
| 2026-37 | 2026-09-13 | 1 |   |   |   |
| 2026-38 | 2026-09-20 | 1 |   |   |   |
| 2026-39 | 2026-09-27 | 1 |   |   |   |
| 2026-40 | 2026-10-04 | 1 |   |   |   |
| 2026-41 | 2026-10-11 | 1 |   |   |   |
| 2026-42 | 2026-10-18 | 1 |   |   |   |
| 2026-43 | 2026-10-25 | 1 |   |   |   |
| 2026-44 | 2026-11-01 | 1 |   |   |   |
| 2026-45 | 2026-11-08 | 1 |   |   |   |
| 2026-46 | 2026-11-15 | 1 |   |   |   |
| 2026-47 | 2026-11-22 | 0.85 |   |   |   |
| 2026-48 | 2026-11-29 | 1 |   |   |   |
| 2026-49 | 2026-12-06 | 1 |   |   |   |
| 2026-50 | 2026-12-13 | 1 |   |   |   |
| 2026-51 | 2026-12-20 | 0.85 |   |   |   |
| 2026-52 | 2026-12-27 | 0.85 |   |   |   |
| 2027-01 | 2027-01-03 | 1 |   |   |   |
| 2027-02 | 2027-01-10 | 1 |   |   |   |

**Sheet: Proj\_Weekly**

| Scenario | MMWR week | Week end | Stratum | P2.5 | P10 | P50 | P90 | P97.5 |
|---|---|---|---|---|---|---|---|---|
| BASE | 2026-49 | 2026-12-12 | SYSTEM |   |   |   |   |   |
| BASE | 2026-49 | 2026-12-12 | &lt;12 mo |   |   |   |   |   |
| BASE | 2026-49 | 2026-12-12 | 1-4 y |   |   |   |   |   |
| BASE | 2026-49 | 2026-12-12 | &gt;=5 y |   |   |   |   |   |
| BASE | 2026-49 | 2026-12-12 | KWD |   |   |   |   |   |
| BASE | 2026-49 | 2026-12-12 | PMN |   |   |   |   |   |
| BASE | 2026-49 | 2026-12-12 | SFL |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | SYSTEM |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | &lt;12 mo |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | 1-4 y |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | &gt;=5 y |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | KWD |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | PMN |   |   |   |   |   |
| BASE | 2026-50 | 2026-12-19 | SFL |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | SYSTEM |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | &lt;12 mo |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | 1-4 y |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | &gt;=5 y |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | KWD |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | PMN |   |   |   |   |   |
| BASE | 2026-51 | 2026-12-26 | SFL |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | SYSTEM |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | &lt;12 mo |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | 1-4 y |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | &gt;=5 y |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | KWD |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | PMN |   |   |   |   |   |
| BASE | 2026-52 | 2027-01-02 | SFL |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | SYSTEM |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | &lt;12 mo |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | 1-4 y |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | &gt;=5 y |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | KWD |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | PMN |   |   |   |   |   |
| BASE | 2027-01 | 2027-01-09 | SFL |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | SYSTEM |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | &lt;12 mo |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | 1-4 y |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | &gt;=5 y |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | KWD |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | PMN |   |   |   |   |   |
| BASE | 2027-02 | 2027-01-16 | SFL |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | SYSTEM |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | &lt;12 mo |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | 1-4 y |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | &gt;=5 y |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | KWD |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | PMN |   |   |   |   |   |
| NOBREAK | 2026-49 | 2026-12-12 | SFL |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | SYSTEM |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | &lt;12 mo |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | 1-4 y |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | &gt;=5 y |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | KWD |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | PMN |   |   |   |   |   |
| NOBREAK | 2026-50 | 2026-12-19 | SFL |   |   |   |   |   |
| NOBREAK | 2026-51 | 2026-12-26 | SYSTEM |   |   |   |   |   |
| NOBREAK | 2026-51 | 2026-12-26 | &lt;12 mo |   |   |   |   |   |
| NOBREAK | 2026-51 | 2026-12-26 | 1-4 y |   |   |   |   |   |

… (25 more rows in the original file)

**Sheet: Census\_Daily**

| Scenario | Date | Campus | P2.5 | P10 | P50 | P90 | P97.5 | P(&gt;=Level 1) | P(&gt;=Level 2) | P(&gt;=Level 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| BASE | 2026-12-06 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-06 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-06 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-06 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-07 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-07 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-07 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-07 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-08 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-08 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-08 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-08 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-09 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-09 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-09 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-09 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-10 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-10 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-10 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-10 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-11 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-11 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-11 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-11 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-12 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-12 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-12 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-12 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-13 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-13 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-13 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-13 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-14 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-14 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-14 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-14 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-15 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-15 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-15 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-15 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-16 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-16 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-16 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-16 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-17 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-17 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-17 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-17 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-18 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-18 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-18 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-18 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-19 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-19 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-19 | SFL |   |   |   |   |   |   |   |   |
| BASE | 2026-12-19 | SYSTEM |   |   |   |   |   | n/a | n/a | n/a |
| BASE | 2026-12-20 | KWD |   |   |   |   |   |   |   |   |
| BASE | 2026-12-20 | PMN |   |   |   |   |   |   |   |   |
| BASE | 2026-12-20 | SFL |   |   |   |   |   |   |   |   |

… (277 more rows in the original file)

## extract\_notes\_20261209.txt

[Open the file](inputs/extract_notes_20261209.txt) · text, 2 KB

```
CHATTAHOOCHEE CHILDREN'S HEALTH - CLINICAL DATA WAREHOUSE
Extract notes: rsv_episodes_extract_20261209.csv
Prepared by: Caleb Murray, Clinical Data Services (caleb.murray@chattahoocheechildrens.org)
Job: CDW-RPT-4471   Run: 2026-12-09 05:30   Data complete through: 2026-12-08 23:59

CONTENT
Every hospital episode (inpatient or observation) with admission on or after
2026-09-06 and at least one positive RSV result posted by run time.
One row per positive RSV specimen, so an episode with a rapid antigen
positive and a later PCR positive appears twice.

CONTROL TOTALS
Rows                 1,545
Distinct episodes    1,459

FIELDS
EPISODE_ID      Pseudonymous episode key. Repeats when more than one positive.
CAMPUS          KWD = Kirkwood, PMN = Perimeter North, SFL = South Fulton
PT_CLASS        IP = inpatient, OBS = observation. OBS patients occupy a
                staffed bed and are in the midnight census.
AGE_MOS         Age in completed months at admission
PICU_FLAG       Y if any part of the episode was in a PICU
ADMIT_DTTM      Arrival on the first inpatient or observation unit
DISCH_DTTM      Discharge. Blank = still in house at the end of 2026-12-08
SPEC_COLL_DTTM  Specimen collection
RESULT_DTTM     Result posted
TEST_TYPE       RVP PCR = respiratory panel; RSV/FLU/COV PCR = 4-plex;
                RSV AG = rapid antigen

NOTES
1. Inter-campus transfers are merged to one episode and carried under the
   campus where the patient spent the most nights.
2. The extract is not filtered on timing of the specimen. It includes
   hospital-onset cases and patients first tested at an outside clinic.
3. Admissions on 6, 7 and 8 December are in the file but some of their
   results were still pending at run time. All specimens for admissions
   through Saturday 5 December had been resulted.
4. All times are US Eastern. CSV, UTF-8, header row, no quoting.
```

## rsv\_episodes\_extract\_20261209.csv

[Open the file](inputs/rsv_episodes_extract_20261209.csv) · CSV table, 152 KB

| EPISODE\_ID | CAMPUS | PT\_CLASS | AGE\_MOS | PICU\_FLAG | ADMIT\_DTTM | DISCH\_DTTM | SPEC\_COLL\_DTTM | RESULT\_DTTM | TEST\_TYPE |
|---|---|---|---|---|---|---|---|---|---|
| E26410383 | SFL | IP | 31 | N | 2026-09-06 09:21 | 2026-09-15 17:13 | 2026-09-11 14:53 | 2026-09-11 19:45 | RSV/FLU/COV PCR |
| E26410412 | SFL | IP | 22 | N | 2026-09-06 13:02 | 2026-09-10 11:08 | 2026-09-06 03:08 | 2026-09-06 03:59 | RSV AG |
| E26410412 | SFL | IP | 22 | N | 2026-09-06 13:02 | 2026-09-10 11:08 | 2026-09-06 22:22 | 2026-09-07 20:43 | RVP PCR |
| E26410425 | PMN | IP | 8 | N | 2026-09-06 14:41 | 2026-09-12 12:56 | 2026-09-06 20:09 | 2026-09-07 22:07 | RVP PCR |
| E26410472 | PMN | IP | 2 | N | 2026-09-06 18:13 | 2026-09-10 17:54 | 2026-09-06 16:17 | 2026-09-06 22:04 | RSV/FLU/COV PCR |
| E26410498 | KWD | IP | 2 | Y | 2026-09-09 20:01 | 2026-09-12 13:04 | 2026-09-10 01:47 | 2026-09-10 14:14 | RVP PCR |
| E26410502 | PMN | IP | 6 | N | 2026-09-11 16:21 | 2026-09-16 13:13 | 2026-09-11 13:04 | 2026-09-11 16:27 | RSV/FLU/COV PCR |
| E26410509 | PMN | IP | 36 | N | 2026-09-12 00:26 | 2026-09-15 15:08 | 2026-09-12 03:23 | 2026-09-12 06:26 | RSV/FLU/COV PCR |
| E26410520 | KWD | IP | 24 | N | 2026-09-12 01:21 | 2026-09-13 12:56 | 2026-09-10 19:21 | 2026-09-10 21:48 | RSV/FLU/COV PCR |
| E26410561 | KWD | IP | 15 | Y | 2026-09-12 17:15 | 2026-09-17 11:54 | 2026-09-12 08:21 | 2026-09-12 11:01 | RSV/FLU/COV PCR |
| E26410594 | KWD | IP | 8 | N | 2026-09-12 17:17 | 2026-09-13 12:48 | 2026-09-12 16:35 | 2026-09-13 16:39 | RVP PCR |
| E26410650 | PMN | OBS | 16 | N | 2026-09-12 21:36 | 2026-09-14 16:38 | 2026-09-12 20:18 | 2026-09-12 23:02 | RSV/FLU/COV PCR |
| E26410682 | PMN | OBS | 52 | N | 2026-09-13 17:26 | 2026-09-14 10:15 | 2026-09-13 23:17 | 2026-09-14 18:13 | RVP PCR |
| E26410690 | KWD | IP | 4 | N | 2026-09-14 09:45 | 2026-09-17 13:02 | 2026-09-14 06:32 | 2026-09-14 19:43 | RVP PCR |
| E26410718 | PMN | IP | 19 | N | 2026-09-14 15:29 | 2026-09-15 12:52 | 2026-09-13 10:32 | 2026-09-13 12:17 | RSV/FLU/COV PCR |
| E26410743 | KWD | IP | 3 | Y | 2026-09-15 20:05 | 2026-09-28 10:35 | 2026-09-14 15:51 | 2026-09-14 19:27 | RSV/FLU/COV PCR |
| E26410759 | KWD | IP | 50 | N | 2026-09-15 20:33 | 2026-09-23 12:05 | 2026-09-14 15:35 | 2026-09-14 16:20 | RSV AG |
| E26410807 | KWD | IP | 2 | N | 2026-09-15 23:34 | 2026-09-17 14:17 | 2026-09-15 21:59 | 2026-09-16 14:41 | RVP PCR |
| E26410858 | KWD | IP | 33 | N | 2026-09-16 05:09 | 2026-09-17 13:26 | 2026-09-16 10:25 | 2026-09-16 14:27 | RSV/FLU/COV PCR |
| E26410886 | PMN | IP | 34 | N | 2026-09-16 13:00 | 2026-09-23 15:20 | 2026-09-16 18:47 | 2026-09-17 00:37 | RSV/FLU/COV PCR |
| E26410904 | SFL | IP | 31 | N | 2026-09-16 13:35 | 2026-09-24 12:18 | 2026-09-16 09:54 | 2026-09-16 13:58 | RSV/FLU/COV PCR |
| E26410941 | KWD | IP | 25 | N | 2026-09-16 14:57 | 2026-09-17 17:01 | 2026-09-16 19:25 | 2026-09-17 01:54 | RSV/FLU/COV PCR |
| E26410955 | KWD | OBS | 15 | N | 2026-09-17 13:21 | 2026-09-19 12:27 | 2026-09-17 09:25 | 2026-09-17 13:34 | RSV/FLU/COV PCR |
| E26411007 | PMN | IP | 30 | N | 2026-09-17 15:24 | 2026-09-20 13:39 | 2026-09-17 12:00 | 2026-09-17 17:26 | RSV/FLU/COV PCR |
| E26411016 | KWD | IP | 1 | N | 2026-09-17 21:08 | 2026-09-21 12:59 | 2026-09-17 20:35 | 2026-09-18 00:38 | RSV/FLU/COV PCR |
| E26411046 | KWD | IP | 27 | N | 2026-09-18 07:13 | 2026-09-19 10:39 | 2026-09-18 12:23 | 2026-09-18 18:57 | RSV/FLU/COV PCR |
| E26411099 | PMN | IP | 23 | N | 2026-09-18 19:54 | 2026-09-21 13:00 | 2026-09-18 19:50 | 2026-09-19 14:44 | RVP PCR |
| E26411158 | PMN | IP | 45 | Y | 2026-09-19 01:11 | 2026-09-23 12:50 | 2026-09-19 00:11 | 2026-09-19 11:40 | RVP PCR |
| E26411204 | SFL | IP | 13 | N | 2026-09-19 09:23 | 2026-09-21 11:46 | 2026-09-19 10:52 | 2026-09-20 08:32 | RVP PCR |
| E26411226 | KWD | IP | 3 | Y | 2026-09-19 15:19 | 2026-09-23 10:53 | 2026-09-19 11:49 | 2026-09-19 17:38 | RSV/FLU/COV PCR |
| E26411273 | SFL | IP | 17 | N | 2026-09-19 20:03 | 2026-09-21 15:26 | 2026-09-19 18:09 | 2026-09-19 23:16 | RSV/FLU/COV PCR |
| E26411290 | SFL | OBS | 57 | N | 2026-09-19 20:21 | 2026-09-21 14:25 | 2026-09-19 23:11 | 2026-09-20 01:32 | RSV/FLU/COV PCR |
| E26411322 | SFL | IP | 8 | N | 2026-09-20 08:12 | 2026-09-24 12:31 | 2026-09-20 04:53 | 2026-09-20 16:06 | RVP PCR |
| E26411369 | KWD | IP | 24 | N | 2026-09-20 09:29 | 2026-09-24 15:00 | 2026-09-20 05:40 | 2026-09-20 09:54 | RSV/FLU/COV PCR |
| E26411401 | KWD | IP | 23 | N | 2026-09-20 19:17 | 2026-09-23 11:30 | 2026-09-20 23:42 | 2026-09-21 00:25 | RSV AG |
| E26411453 | PMN | IP | 5 | N | 2026-09-21 08:12 | 2026-09-23 10:17 | 2026-09-21 05:32 | 2026-09-21 13:24 | RVP PCR |
| E26411510 | KWD | IP | 10 | N | 2026-09-21 19:04 | 2026-09-25 10:54 | 2026-09-21 15:49 | 2026-09-21 20:25 | RSV/FLU/COV PCR |
| E26411538 | PMN | IP | 2 | N | 2026-09-21 21:56 | 2026-09-24 12:49 | 2026-09-21 20:40 | 2026-09-21 22:30 | RSV/FLU/COV PCR |
| E26411551 | SFL | IP | 5 | Y | 2026-09-23 12:22 | 2026-09-25 12:36 | 2026-09-23 11:42 | 2026-09-23 18:36 | RVP PCR |
| E26411575 | KWD | IP | 3 | N | 2026-09-23 13:19 | 2026-10-01 09:02 | 2026-09-23 14:57 | 2026-09-23 15:39 | RSV AG |
| E26411575 | KWD | IP | 3 | N | 2026-09-23 13:19 | 2026-10-01 09:02 | 2026-09-24 11:19 | 2026-09-24 23:38 | RVP PCR |
| E26411601 | KWD | IP | 71 | N | 2026-09-24 14:43 | 2026-09-27 14:08 | 2026-09-24 15:55 | 2026-09-24 22:10 | RSV/FLU/COV PCR |
| E26411606 | KWD | IP | 2 | Y | 2026-09-24 20:01 | 2026-10-09 16:37 | 2026-09-24 19:53 | 2026-09-24 20:24 | RSV AG |
| E26411619 | SFL | IP | 16 | N | 2026-09-25 15:32 | 2026-09-28 12:32 | 2026-09-25 12:04 | 2026-09-25 18:00 | RSV/FLU/COV PCR |
| E26411664 | PMN | IP | 28 | N | 2026-09-25 17:53 | 2026-09-27 12:18 | 2026-09-25 20:16 | 2026-09-26 02:14 | RSV/FLU/COV PCR |
| E26411675 | SFL | OBS | 5 | N | 2026-09-26 07:47 | 2026-09-27 13:31 | 2026-09-26 23:36 | 2026-09-27 06:27 | RVP PCR |
| E26411701 | PMN | IP | 5 | N | 2026-09-26 08:10 | 2026-09-28 12:33 | 2026-09-26 23:24 | 2026-09-27 03:44 | RSV/FLU/COV PCR |
| E26411722 | KWD | OBS | 26 | N | 2026-09-26 19:45 | 2026-09-28 11:31 | 2026-09-28 02:46 | 2026-09-28 06:49 | RSV/FLU/COV PCR |
| E26411725 | KWD | IP | 22 | N | 2026-09-26 20:19 | 2026-10-12 12:44 | 2026-10-05 20:32 | 2026-10-05 23:45 | RSV/FLU/COV PCR |
| E26411744 | PMN | IP | 2 | N | 2026-09-27 02:16 | 2026-09-28 10:51 | 2026-09-27 00:07 | 2026-09-27 01:01 | RSV AG |
| E26411788 | KWD | IP | 8 | Y | 2026-09-27 10:03 | 2026-10-03 18:09 | 2026-09-27 09:06 | 2026-09-27 12:06 | RSV/FLU/COV PCR |
| E26411844 | KWD | IP | 21 | N | 2026-09-27 11:04 | 2026-09-29 10:58 | 2026-09-27 08:22 | 2026-09-27 08:57 | RSV AG |
| E26411844 | KWD | IP | 21 | N | 2026-09-27 11:04 | 2026-09-29 10:58 | 2026-09-27 23:32 | 2026-09-28 19:05 | RVP PCR |
| E26411891 | KWD | IP | 93 | Y | 2026-09-27 15:47 | 2026-10-05 12:22 | 2026-09-27 13:01 | 2026-09-27 17:19 | RSV/FLU/COV PCR |
| E26411948 | PMN | IP | 154 | Y | 2026-09-27 16:29 | 2026-10-02 13:12 | 2026-09-27 15:30 | 2026-09-27 19:44 | RSV/FLU/COV PCR |
| E26411993 | KWD | IP | 0 | Y | 2026-09-27 19:32 | 2026-10-03 14:21 | 2026-09-27 16:16 | 2026-09-27 16:50 | RSV AG |
| E26411993 | KWD | IP | 0 | Y | 2026-09-27 19:32 | 2026-10-03 14:21 | 2026-09-28 05:11 | 2026-09-28 10:43 | RVP PCR |
| E26412019 | KWD | IP | 1 | Y | 2026-09-27 20:26 | 2026-10-20 17:53 | 2026-09-27 11:30 | 2026-09-27 16:17 | RSV/FLU/COV PCR |
| E26412025 | SFL | IP | 108 | N | 2026-09-28 08:17 | 2026-10-01 15:17 | 2026-09-28 06:07 | 2026-09-28 20:42 | RVP PCR |

… (1,486 more rows in the original file)
