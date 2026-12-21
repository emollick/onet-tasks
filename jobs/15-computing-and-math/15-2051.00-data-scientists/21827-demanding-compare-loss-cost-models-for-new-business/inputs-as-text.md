# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HO26\_README.txt

[Open the file](inputs/HO26_README.txt) · text, 2 KB

```
HO-26 HOLDOUT PACKAGE
Salmon Bay Pet Insurance Company, Data Science
Built 4 September 2026 by D. Silva, scores added 22 September. Claims as of 31 August 2026.

WHAT IT IS
  A sample of pets kept out of SB_TRAIN. One row per pet per policy quarter
  (three-month blocks counted from the pet's enrolment date) for every policy
  quarter that started 1 July 2025 through 31 March 2026.
  107,791 rows, 49,737 pets. Last policy quarter in the file ends 29 June 2026.

  New pets were sampled more heavily than existing ones so there would be
  enough of them to look at. pet_wt is the number of pets in the book each
  sampled pet stands for: 3 if enrolled on or after 1 July 2025, 18 if enrolled
  earlier.

FILES  (gzip csv, join on pet_id / row_id)
  HO26_pets.csv.gz                one row per pet
  HO26_rows.csv.gz                one row per pet per policy quarter
  scores_glm.csv.gz               current plan, TWD-26, FS-26  (see model cards)
  scores_gbm_v7.csv.gz            GBM v7                       (see model cards)
  scores_larkmoor_vci42.csv.gz    Larkmoor VetCost Index 4.2   (see their PDF)

HO26_pets
  pet_id         policy administration id
  enrol_date     first day of cover with us
  species        Dog / Cat
  breed          breed list v11
  breed_group    rating group for the breed
  sex            F / M / U (U = not recorded)
  neutered       Y / N at enrolment
  age_mo_enrol   age in months at enrolment
  state, zip3
  deductible     dollars
  reimb_pct      percent of covered cost we reimburse
  pet_wt         see above

HO26_rows
  row_id
  pet_id
  term_no        1 = first 12-month term, 2 = first renewal, and so on
  policy_qtr     1 to 4, quarter within the term
  period_start, period_end
                 period_end is the cancellation date if the pet left mid-quarter
  age_mo         age in months at period_start
  exposure_yrs   pet-years of cover in the row (0.25 = full quarter)
  prior12_clm_ct claims on the pet in the 12 months before period_start
  clm_ct         claims incurred in the row and paid by 31 August 2026
  paid_usd       net paid dollars on those claims, after deductible and
                 reimbursement. Net paid on any one claim is limited to $40,000.

NOTES
  Claims are assigned to the policy quarter of the treatment date, whatever date
  they were paid. Payment lag by month is in paid_development_2026-08.xlsx.
  Illness cover starts 14 days after enrolment, accident cover at once.
  Pet and policy ids are scrambled. Do not try to join back to production.
```

## HO26\_pets.csv.gz

[Open the file](inputs/HO26_pets.csv.gz) · GZ file, 493 KB

GZ file (493 KB).

## HO26\_rows.csv.gz

[Open the file](inputs/HO26_rows.csv.gz) · GZ file, 978 KB

GZ file (978 KB).

## HO26\_scorecard\_DRAFT\_0929.xlsx

[Open the file](inputs/HO26_scorecard_DRAFT_0929.xlsx) · Excel workbook, 24 KB

**Sheet: Scorecard**

| Loss cost candidates, HO-26 scorecard |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| DRAFT, D. Silva, 29 September 2026 |   |   |   |   |   |   |   |   |   |
| Model | Rows scored | MAE (\$) | RMSE (\$) | R² | Owner-reported fit | Rank MAE | Rank RMSE | Rank R² | Average rank |
| NB-2023 (current) | 107791 | 173.43 | 679.51 | 0.0006 | n/a | 2 | 4 | 5 | 3.7 |
| TWD-26 | 107791 | 227.72 | 672.99 | 0.0197 | 7.8% deviance explained | 5 | 2 | 2 | 3 |
| FS-26 | 107791 | 169.54 | 677.04 | 0.0078 | 5.3% R² (severity) | 1 | 3 | 4 | 2.7 |
| GBM v7 | 107791 | 188.98 | 647.44 | 0.0927 | 33.2% deviance explained | 3 | 1 | 1 | 1.7 |
| Larkmoor VCI 4.2 | 99135 | 213.9 | 685.56 | 0.0182 | R² 0.68 | 4 | 5 | 3 | 4 |
| Best overall: GBM v7 |   |   |   |   |   |   |   |   |   |

**Sheet: How built**

- All of HO-26, every row counted once.
- Errors are actual minus predicted paid dollars per row (pet × policy quarter).
- NB-2023: inc\_lc\_mo × 12 × exposure\_yrs
- TWD-26: twd\_pp × exposure\_yrs
- FS-26: fs\_freq × EXP(fs\_sev\_ln) × exposure\_yrs
- GBM v7: gbm\_exp\_paid as delivered
- Larkmoor: vci × exposure\_yrs × a constant so the total matches paid on the rows they scored. NM rows left out.
- Owner-reported fit copied from the model cards and the Larkmoor PDF.
- Still to do: charts, write-up for committee.

## Larkmoor\_VCI42\_validation\_summary.pdf

[Open the file](inputs/Larkmoor_VCI42_validation_summary.pdf) · PDF, 79 KB

```
--- page 1 of 2 ---
Larkmoor Veterinary Analytics  |  VCI 4.2 Validation Summary  |  LVA-TD-0426
Page 1
VetCost Index 4.2: Validation Summary
Prepared for Salmon Bay Pet Insurance Company, September 2026. Account contact: Sharon Gonzales,
s.gonzales@larkmoorvet.com. Document LVA-TD-0426.
What the index is
The VetCost Index (VCI) is a relative measure of expected annual veterinary cost. A pet with a VCI of
1.000 has the cost of the average pet in our national panel. A pet with a VCI of 1.400 is expected to
cost 40% more. VCI is built on invoices from 1,130 contributing practices, covering 1.9 million pet-years
from 2022 through 2024.
VCI measures the full invoice, before any deductible, reimbursement rate or limit. Insurers using it for
rating should apply their own plan design factors to the index.
Inputs
Species, breed, age in months and state. VCI does not use ZIP code, neuter status or claim history.
Headline result
VCI 4.2 explains 68% of the variation in veterinary cost (R² = 0.68). The figure compares VCI with
observed cost on the 2024 panel year, which was held out of model fitting. Panel records were grouped
into breed by age band cells (age bands 0, 1–4, 5–8, 9+). Cells with fewer than 100 pet-years were left
out, which leaves 186 cells. Observed and predicted cost were averaged within each cell, and R² is
weighted by pet-years.
Figure 1. Observed relative cost against VCI 4.2, 186 cells. Marker area follows pet-years.

--- page 2 of 2 ---
Larkmoor Veterinary Analytics  |  VCI 4.2 Validation Summary  |  LVA-TD-0426
Page 2
Result by segment
The same cell-level calculation within segments:
Segment
Cells
Pet-years (2024)
R²
Dogs
142
432,000
0.63
Cats
44
208,000
0.49
Age 0
44
136,000
0.44
Age 1–4
52
266,000
0.57
Age 5–8
49
159,000
0.60
Age 9+
41
79,000
0.52
Coverage
VCI 4.2 carries 212 dog breeds and 47 cat breeds, plus three mixed-breed size classes and domestic
cats. Designer crosses (Goldendoodle, Labradoodle, Bernedoodle, Cavapoo, Cockapoo and similar)
are not in version 4.2. Invoices from our practices record these animals inconsistently. Records for
them are returned with no index and match code NM. Support is planned for version 5, currently
scheduled for late 2027.
Your file
We scored the 107,791 rows you sent on 8 September 2026 [file HO26_rows, pet attributes joined].
The index was calculated at the age on each row. Rows with match code NM have a blank index. We
did not receive claim amounts and have not tested the index against your experience.
Licensing and delivery
VCI is delivered as a hosted lookup or a quarterly table. Pricing is in the separate commercial proposal
LVA-Q-2291.
```

## Loss\_cost\_model\_cards\_rev4.docx

[Open the file](inputs/Loss_cost_model_cards_rev4.docx) · Word document, 39 KB

**Loss cost model cards: 2026 candidates**

Data Science \| Compiled by Tuan Russell from owner submissions \| Rev. 4, 18 September 2026

One card per in-house model with scores in the HO-26 package. Larkmoor supplies its own documentation. All four in-house models estimate net paid loss cost, meaning dollars we pay after deductible and reimbursement. Age bands throughout are 0 (under 12 months), 1–4, 5–8 and 9+ years, taken from age_mo at the start of the policy quarter.

#### A. NB-2023 (current plan)

| Owner      | Actuarial (Amanda Jones); scored by Tuan Russell                                  |
|------------|-----------------------------------------------------------------------------------|
| Form       | Filed multiplicative relativities: size/type class, age band, state, plan design  |
| Fitted on  | Accident periods 2020 through 2022; filed spring 2023, effective 1 September 2023 |
| Score file | scores_glm.csv.gz, column inc_lc_mo                                               |
| Units      | Dollars of loss cost per pet per month                                            |

This is what new-business quotes run on today. The relativities are as filed. The score uses the filed 2023 base loss cost, with none of the base rate changes taken since, so it sits at 2022 dollars.

Size/type class is coarse: 14 classes collapsed from the breed list, with one factor each. No ZIP, no neuter status. Age curve is the same for dogs and cats.

#### B. TWD-26 (Tweedie GLM)

| Owner      | Tuan Russell                                                                |
|------------|-----------------------------------------------------------------------------|
| Form       | Single Tweedie GLM on pure premium, log link, power fixed at 1.55           |
| Fitted on  | SB_TRAIN: 492,279 policy quarters starting 1 July 2023 through 30 June 2025 |
| Score file | scores_glm.csv.gz, column twd_pp                                            |
| Units      | Dollars of loss cost per pet-year                                           |

Terms: breed_group, age band, state, deductible, reimbursement, neutered, and a linear calendar trend. Main effects only. I tried to keep this one explainable on a single page of factors.

Trend term fitted at +11.6 points a year on the log scale and is evaluated at each row's period_start, so the score moves with the calendar.

##### Reported fit

Deviance explained on SB_TRAIN: 7.8% (power 1.55, exposure weighted). AIC is in the fit log but it is for this likelihood only.

#### C. FS-26 (frequency and severity GLMs)

| Owner      | Tuan Russell                                                                                                  |
|------------|---------------------------------------------------------------------------------------------------------------|
| Form       | Poisson GLM for claim count (log link, exposure as weight); Gaussian linear model for ln(net paid per claim)  |
| Fitted on  | SB_TRAIN for frequency; the 111,829 paid claims on those policy quarters for severity                         |
| Score file | scores_glm.csv.gz, columns fs_freq and fs_sev_ln                                                              |
| Units      | fs_freq: claims per pet-year. fs_sev_ln: fitted value of the severity model, natural log of dollars per claim |

Terms in both parts: breed_group with partially pooled breed effects, age splines, species × age, giant-breed × age, toy/terrier × age, state, ZIP3 in WA and CA, deductible, reimbursement, neutered. No calendar trend in either part.

Severity residuals look close to normal on the log scale in every cell I plotted. Spread is not constant: vet bills for old animals are much more dispersed than for puppies. Residual standard deviation of ln(net paid per claim):

| **Species** | **0** | **1–4** | **5–8** | **9+** |
|-------------|-------|---------|---------|--------|
| Dog         | 0.75  | 1.03    | 1.34    | 1.48   |
| Cat         | 0.82  | 1.14    | 1.48    | 1.61   |

##### Reported fit

Frequency: Poisson deviance explained 4.5% on SB_TRAIN. Severity: R² 5.3% on the log scale. The two are fitted separately, so there is no single training figure for loss cost.

#### D. GBM v7 (gradient boosted trees)

| Owner      | Samuel King                                                                  |
|------------|------------------------------------------------------------------------------|
| Form       | Gradient boosted trees on pure premium, Poisson deviance objective, log link |
| Settings   | 250 rounds, learning rate 0.07, max 127 leaves, min 60 rows per leaf, L2 = 2 |
| Score file | scores_gbm_v7.csv.gz, column gbm_exp_paid                                    |
| Units      | Expected net paid dollars for the row, exposure already applied              |

##### Features

| **Feature**           | **Definition**                                                                                                                                    |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| breed_te              | Breed, target encoded on training loss cost                                                                                                       |
| species_cat           | 1 if cat                                                                                                                                          |
| age_mo                | Age in months at period_start                                                                                                                     |
| deductible, reimb_pct | Plan design                                                                                                                                       |
| zip3, state           | Location codes                                                                                                                                    |
| neutered_n            | 1 if not neutered                                                                                                                                 |
| prior12_clm_ct        | Claims on this pet with us in the 12 months before period_start, capped at 8. Rebuilt from the claims system at the start of every policy quarter |

prior12_clm_ct is the top feature by gain, followed by age_mo and breed_te. Tenure was tried and dropped, it added almost nothing once claim history was in.

##### Tuning and final fit

Random search over 240 configurations. Each was trained on SB_TRAIN and scored on a tuning fold made up of the policy quarters starting July, August and September 2025 in HO-26. The winning configuration reached 15.1% deviance explained on that fold (Poisson deviance, weighted). After the search the model was refitted once with the winning settings on SB_TRAIN plus the tuning fold, 517,160 policy quarters in all, so that the production version has the most recent quarter in it. The scores in the package come from the refitted model.

##### Reported fit

Deviance explained on SB_TRAIN before the refit: 33.2% (Poisson deviance). No calendar trend term.

## PA-2026-118\_rate\_engine\_note.docx

[Open the file](inputs/PA-2026-118_rate_engine_note.docx) · Word document, 38 KB

**NB-2027.1: how a loss cost model gets into the rate engine**

From: Amanda Jones, Pricing Actuary \| To: Data Science, Product, Rating Systems \| 2 October 2026 \| Ref PA-2026-118

#### 1. Scope

NB-2027.1 is the new-business rating plan. It applies to first-term quotes issued on or after 15 January 2027 in all eight states (WA, OR, ID, CA, CO, UT, NV, AZ). Renewal pricing stays on its present plan and is not part of this filing. We expect to open the renewal plan in the second half of 2027.

#### 2. What the engine does with a model

"Loss cost" means expected net paid dollars per pet-year. Premiums across the book have to cover total claim dollars, so the expectation is what we need.

The engine takes the model's output for a pet and turns it into a relativity against the book. It then applies one base loss cost. Actuarial solves for that base loss cost separately, from the rate indication, so that the plan as a whole collects the indicated total. We do this for whichever model is chosen. State differences stay in the model's relativities.

I will still want to know how far each model's own level is from actual, because it tells me what the off-balance will look like and I will be asked about it.

#### 3. The quote call

The engine makes one call to the model, when the customer asks for a quote. The result is fixed for the 12-month term. There is no mid-term re-rate. The fields in the call are:

| **Field**      | **Source**         | **Note**                                 |
|----------------|--------------------|------------------------------------------|
| species, breed | Customer entry     | Breed list v11; breed_group is looked up |
| age_mo         | Customer entry     | Age at requested effective date          |
| sex, neutered  | Customer entry     |                                          |
| zip            | Customer entry     | State and ZIP3 derived                   |
| deductible     | Customer selection | 0, 250, 500, 1000                        |
| reimb_pct      | Customer selection | 70, 80, 90                               |

Rating Systems has frozen this list for the January release. Every field is required.

#### 4. Plan design factors

Some candidates do not include plan design. For those, the engine applies the filed plan factors below on top of the model output: deductible factor × reimbursement factor. Candidates that already take deductible and reimbursement as inputs do not get these.

| **Deductible** | **Factor** |     | **Reimbursement** | **Factor** |
|----------------|------------|-----|-------------------|------------|
| \$0            | 1.18       |     | 70%               | 0.78       |
| \$250          | 1.00       |     | 80%               | 0.89       |
| \$500          | 0.86       |     | 90%               | 1.00       |
| \$1,000        | 0.68       |     |                   |            |

#### 5. Pets the model cannot score

The engine cannot return a blank price. If a model gives no output for a pet, the quote falls back to the current plan (NB-2023) for that pet and is flagged for follow-up.

#### 6. Dates

| **Date**         | **Step**                                                              |
|------------------|-----------------------------------------------------------------------|
| 22 October 2026  | Pricing Committee selects the loss cost model (chair: Julie Goldberg) |
| 6 November 2026  | Factor tables or model object to Rating Systems                       |
| 20 November 2026 | State filings submitted                                               |
| 15 January 2027  | First quotes on NB-2027.1                                             |

## paid\_development\_2026-08.xlsx

[Open the file](inputs/paid_development_2026-08.xlsx) · Excel workbook, 32 KB

**Sheet: Paid triangle**

| Paid development, all states, dogs and cats combined |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cumulative net paid (\$) by month the policy quarter ended and months since it ended. Full book. As of 31 August 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: Claims data mart, extract CDM-0831. Prepared by Actuarial, 8 September 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Policy quarter ended | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 2024-12-01 | 5122867 | 8121711 | 9872458 | 10822428 | 11438825 | 11819758 | 12043661 | 12171865 | 12268649 | 12314736 | 12344423 | 12361297 | 12375167 |
| 2025-01-01 | 5595018 | 8495990 | 10186469 | 11109504 | 11717111 | 12130597 | 12346136 | 12472059 | 12559427 | 12602372 | 12631032 | 12647866 | 12661745 |
| 2025-02-01 | 5621716 | 8521641 | 10232084 | 11188552 | 11803260 | 12222648 | 12451420 | 12582799 | 12673050 | 12718199 | 12747145 | 12764330 | 12778620 |
| 2025-03-01 | 5316228 | 8066926 | 9809090 | 10673964 | 11251054 | 11647144 | 11870273 | 11988009 | 12070925 | 12115138 | 12143311 | 12160361 | 12173414 |
| 2025-04-01 | 6126707 | 9397264 | 11386263 | 12437130 | 13094241 | 13521626 | 13759262 | 13907238 | 13998114 | 14046661 | 14078748 | 14097251 | 14112797 |
| 2025-05-01 | 5824436 | 8883947 | 10782830 | 11761118 | 12409328 | 12829903 | 13068360 | 13206253 | 13304843 | 13354624 | 13387246 | 13403871 | 13418450 |
| 2025-06-01 | 5643478 | 8734205 | 10626169 | 11691537 | 12334306 | 12766659 | 13002747 | 13147166 | 13240933 | 13290603 | 13320862 | 13338494 | 13352883 |
| 2025-07-01 | 6003887 | 9396642 | 11282534 | 12292708 | 12931257 | 13346494 | 13590799 | 13734783 | 13828694 | 13878012 | 13910127 | 13928356 | 13942761 |
| 2025-08-01 | 6303763 | 9694584 | 11793199 | 12922327 | 13672211 | 14109374 | 14375378 | 14524580 | 14626220 | 14680195 | 14715827 | 14736009 | 14752363 |
| 2025-09-01 | 6981429 | 10477043 | 12556710 | 13699982 | 14448967 | 14919517 | 15188882 | 15344277 | 15453276 | 15506273 | 15542825 | 15562537 |   |
| 2025-10-01 | 6872607 | 10533080 | 12703520 | 13829770 | 14609464 | 15081472 | 15363946 | 15525606 | 15637403 | 15693537 | 15729492 |   |   |
| 2025-11-01 | 6186696 | 9385601 | 11448118 | 12568186 | 13222583 | 13678871 | 13930523 | 14073357 | 14173532 | 14224110 |   |   |   |
| 2025-12-01 | 6656925 | 10460915 | 12648400 | 13788212 | 14527543 | 15021629 | 15315784 | 15475573 | 15583406 |   |   |   |   |
| 2026-01-01 | 6749915 | 10375897 | 12643006 | 13884125 | 14678233 | 15204211 | 15492484 | 15657374 |   |   |   |   |   |
| 2026-02-01 | 7320292 | 10881867 | 13173520 | 14443025 | 15213346 | 15752481 | 16044047 |   |   |   |   |   |   |
| 2026-03-01 | 7035856 | 10768717 | 13133828 | 14374125 | 15147555 | 15669245 |   |   |   |   |   |   |   |
| 2026-04-01 | 7229600 | 10975793 | 13208971 | 14457918 | 15247183 |   |   |   |   |   |   |   |   |
| 2026-05-01 | 7751877 | 11822568 | 14478417 | 15806438 |   |   |   |   |   |   |   |   |   |
| 2026-06-01 | 8038029 | 12101793 | 14587858 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Notes**

- Month 0 is the calendar month in which the policy quarter ended.
- Payments after month 12 have run below 0.3% of the total on older periods and are not tracked here.
- Claims turnaround target was unchanged over the period shown.
- No adjustment for trend or growth. Book growth is the main reason later rows are larger.

## scores\_gbm\_v7.csv.gz

[Open the file](inputs/scores_gbm_v7.csv.gz) · GZ file, 512 KB

GZ file (512 KB).

## scores\_glm.csv.gz

[Open the file](inputs/scores_glm.csv.gz) · GZ file, 1.2 MB

GZ file (1,266 KB).

## scores\_larkmoor\_vci42.csv.gz

[Open the file](inputs/scores_larkmoor_vci42.csv.gz) · GZ file, 442 KB

GZ file (442 KB).
