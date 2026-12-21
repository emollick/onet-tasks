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
