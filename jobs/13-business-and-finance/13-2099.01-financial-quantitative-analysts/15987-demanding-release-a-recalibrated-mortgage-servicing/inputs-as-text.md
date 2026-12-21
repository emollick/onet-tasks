# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MCR-2026-014.docx

[Open the file](inputs/MCR-2026-014.docx) · Word document, 38 KB

#### Model change request MCR-2026-014

| Model             | M-031, MSR valuation, release 5.2              |
|-------------------|------------------------------------------------|
| Proposed release  | 5.3                                            |
| Submitted by      | Jordan Mitchell, MSR Valuation                 |
| Sponsor           | Marvin Black, Secondary Marketing              |
| Model owner       | Keisha Reynolds, MSR Valuation                 |
| Submitted         | 19 November 2026. Item 3 added 3 December 2026 |
| Parallel run date | 30 November 2026                               |
| Tier              | To be proposed by the developer                |

##### A. Reason for the change

Release 5.2 has missed in the same directions for two years. Low-rate loans prepay more slowly than it says, because owners do not want to give up the rate. In this year's rally the loans made since 2022 prepaid faster than it says. The dials were a stopgap. The twelve-month tracking table is in the November tracking workbook.

##### B. Requested changes

| **No.** | **Change**                                                                                                                                                                                                                                                                                                            | **Requested by** | **Developer disposition** |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|---------------------------|
| 1       | Refit turnover and the refinance S-curve, including burnout, for C30 and G30. Use the trailing 24 months, December 2024 to November 2026. The 2020 and 2021 refinance wave was an unusual period and would dominate a longer window.                                                                                  | J. Mitchell      |                           |
| 2       | Add a lock-in term so that turnover slows as the note rate falls below the market rate.                                                                                                                                                                                                                               | J. Mitchell      |                           |
| 3       | Add retention to the cash flows so that it comes through in fair value. When one of our borrowers refinances, we win back 31% of C30 and 36% of G30 refinanced balances, and each dollar won back is worth 0.90% to us, counting gain on sale and the new servicing. Figures are in the attached email from P. Clark. | P. Clark         |                           |
| 4       | Produce the shock table at -100, -50, -25, +25, +50 and +100 bp, total DV01, and DV01 by product and note-rate band.                                                                                                                                                                                                  | M. Black         |                           |
| 5       | Deliver as release 5.3: one Python file and one parameter file that run from the command line in the same way as 5.2.                                                                                                                                                                                                 | K. Reynolds      |                           |

The developer records a disposition for each item: done, done with a change, deferred or declined, with the reason.

##### C. Acceptance tests

| **Test** | **Requirement**                                                                                                      |
|----------|----------------------------------------------------------------------------------------------------------------------|
| T1       | Twelve-month actual over model SMM between 0.90 and 1.10 in every product and note-rate band of the tracking report. |
| T2       | Release 5.3 run with the 5.2 parameter file returns the 5.2 fair value for 30 November 2026 to the dollar.           |
| T3       | Full value and risk run in under ten minutes on a standard laptop.                                                   |

##### D. Comments

| **Date** | **Name**   | **Comment**                                                                                                             |
|----------|------------|-------------------------------------------------------------------------------------------------------------------------|
| 20 Nov   | M. Black   | Item 4 is the one I need. I set the hedge off that DV01 every morning.                                                  |
| 24 Nov   | R. Hicks   | Please quote the impact tests in MRP-07 section 4 in the change memo, and say which tier they lead to.                  |
| 1 Dec    | J. Roberts | December is the year-end close. I need to know by the 17 December committee which release the year-end mark comes from. |
| 3 Dec    | P. Clark   | Item 3 added. Retention is real money and the mark gives us no credit for it.                                           |

## MRP-07\_Model\_Change\_Policy.pdf

[Open the file](inputs/MRP-07_Model_Change_Policy.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MRP-07 v3.0  |  Internal use
Page 1
MRP-07 Model Change Policy
Kinzie Home Mortgage Corporation, Enterprise Risk. Effective 1 February 2024. Policy owner: Raymond
Hicks, Head of Model Risk. Approved by the Risk Committee 18 January 2024.
1. Scope
This policy covers any change to the code, parameters, inputs or use of a model on the company model
inventory. It does not cover the monthly refresh of market data and portfolio tapes, or a scheduled quarterly
review of discount spreads carried out by the method in the model documentation.
2. Roles
Role
Holder
Responsibility
Model owner
Head of the using department
Keeps the model, its documentation and its
change log current.
Developer
Analyst assigned by the model owner
Makes and tests the change. Proposes the tier.
Head of Model Risk
Raymond Hicks
Confirms the tier. Assigns validation. Approves
interim risk use.
Model Change
Committee
Chair: Laura Hunter, Chief Risk Officer.
Members: Controller, Head of Model
Risk, model owners
Approves Tier 1 and Tier 2 changes. Meets on the
third Thursday of each month.
Controller
Jennifer Roberts
Decides, with the Chief Risk Officer, on freeze
exceptions.
3. Change request
Each change starts with form MRP-07-A. The developer records a disposition for every requested item. An
item may be done, done with a change, deferred or declined. The committee reads the reasons before it
votes.
4. Impact tests
The developer runs the proposed release, set up as it would go into production, beside the release now in
production. Both use the same date and the same tape. The change memo reports each test below.
Test
Measure
Tier 1 if
4.1
Change in total fair value
More than 2.0%, up or down
4.2
Change in DV01, or in the gain or loss shown for any shock in the
shock table
More than 10%, up or down
4.3
Change in fair value of any product and note-rate band
More than 5.0%, up or down
4.4
Nature of the change
A behavioral driver or a source of
cash flow is added or removed
5. Tiers
A change is Tier 1 if any one test in section 4 is met. It is Tier 2 if none is met and the change alters model
output. It is Tier 3 if output is unchanged.
6. Validation and approval

--- page 2 of 2 ---
MRP-07 v3.0  |  Internal use
Page 2
A Tier 1 change needs independent validation and committee approval before it is used in production. The
validator may not have worked on the change. Model Validation has 15 business days from the day it accepts
a complete package. A complete package is the code, parameters, parallel run, estimation evidence and
change memo. A Tier 2 change needs committee approval and a peer review. A Tier 3 change needs sign-off
by the model owner.
The committee may approve a Tier 1 change subject to validation. The approval takes effect when the
validation report is issued without a high-severity finding.
7. Quarter-end freeze
No change to a model used for the books and records goes into production from the tenth business day
before quarter-end until the Controller certifies the close. The Controller and the Chief Risk Officer may jointly
approve an exception. The only ground is an error in the production model that would misstate total reported
fair value by more than $8.0 million. A wish for a better model is not a ground.
8. Interim risk use
The Head of Model Risk may allow a Tier 1 release that is not yet validated to be used for hedging and risk
limits, for up to 60 days. The request states why the production release is not adequate for the purpose, what
limits apply and who monitors them. Developer testing must be complete. Both releases are run each day
during the period. Interim risk use does not extend to fair value for the books and records.
9. Records
The model owner keeps the superseded release, its parameter file and the parallel run for seven years. The
superseded release must remain able to run.
10. Version history
Version
Date
Change
1.0
Mar 2017
First issue
2.0
Jun 2020
Tiers introduced
2.1
Feb 2022
Freeze exception limited to errors
3.0
Feb 2024
Interim risk use added. Impact tests restated
```

## MSR\_model\_documentation\_v5.2.docx

[Open the file](inputs/MSR_model_documentation_v5.2.docx) · Word document, 40 KB

#### MSR valuation model: documentation, release 5.2

Document MSR-DOC-5.2, revision 3. Model inventory number M-031. Owner: MSR Valuation, Capital Markets. First issued 21 August 2023 by Olivia Tran. Revision 2 (April 2025) and revision 3 (October 2026) by Jordan Mitchell cover configuration changes only.

##### 1. What the model does

The model values the mortgage servicing rights that Kinzie owns on conventional 30-year (C30) and Ginnie Mae 30-year (G30) loans. Its output is the Level 3 fair value carried on the balance sheet each month-end. The same run produces the shock table and DV01 that Secondary Marketing uses to size the MSR hedge. Fifteen-year loans and subserviced loans are outside the model.

The code is a single Python file, msr_val.py. All settings are in a JSON parameter file. A month-end run reads the portfolio tape, the forward curve and the history of our offered 30-year par rate.

##### 2. Inputs

| **File**                  | **Source**          | **Contents**                                                                                                          |
|---------------------------|---------------------|-----------------------------------------------------------------------------------------------------------------------|
| portfolio\_\<date\>.csv   | Servicing warehouse | One row per cohort (product, origination month, note rate): loan count, UPB, average balance, age, cum_itm.           |
| curve\_\<date\>.csv       | Treasury desk       | One-month SOFR forwards and ten-year swap forwards for 360 months, with the spot ten-year swap rate.                  |
| mortgage_rate_history.csv | Secondary Marketing | Monthly average of our offered par rate for a 30-year conforming loan. Used for both products.                        |
| speed_history.csv         | Servicing warehouse | Cohort activity by month from January 2019: scheduled principal, curtailment, loans paid in full, and servicing sold. |
| params_v5.2.json          | MSR Valuation       | Rate model, OAS, prepayment, cash flow and dial settings.                                                             |

cum_itm is built in the warehouse. For each month since origination it adds the amount, in percentage points, by which the note rate exceeded the par rate. Months when the loan was out of the money add nothing. The tape carries the total through the valuation month.

When servicing is sold the loans leave our books but have not prepaid. The warehouse reports them in svc_sold_upb and the actual speed calculation leaves them out of both the numerator and the balance.

##### 3. Interest rates

A one-factor Hull-White model runs around the one-month SOFR forward curve, with mean reversion 0.03 and annual volatility 84 bp. There are 256 paths, 128 of them antithetic, with a fixed seed. Each month is adjusted so that the simulated discount factors reprice the curve. The ten-year swap rate on each path is its forward plus the loading implied by mean reversion. The mortgage rate on each path is the ten-year swap rate plus the basis observed on the valuation date, held constant.

##### 4. Prepayments

Single-month mortality (SMM) is built from turnover and refinancing:

> SMM = 1 - (1 - turnover SMM) x (1 - refinance SMM)
>
> Turnover SMM = SMM(turnover_cpr) x min(age / turnover_ramp_months, 1) x seasonality\[month\]
>
> Refinance CPR = refi_max_cpr x S x burnout x min(age / refi_ramp_months, 1), converted to SMM
>
> S = 1 / (1 + exp(-(incentive - refi_mid) / refi_width))
>
> Incentive = note rate - mortgage rate for the month, in percentage points
>
> Burnout = burn_floor + (1 - burn_floor) x exp(-burn_rate x cum_itm)

cum_itm starts at the tape value and accumulates along each path. Seasonality factors run January to December, average 1.00 and come from agency pool data. The seasonality and both ramps were confirmed in the 2025 annual review and are not refit between reviews.

| **Parameter**        | **C30** | **G30** | **Unit**        |
|----------------------|---------|---------|-----------------|
| turnover_cpr         | 0.072   | 0.089   | CPR             |
| turnover_ramp_months | 30      | 24      | months          |
| refi_max_cpr         | 0.22    | 0.26    | CPR             |
| refi_mid             | 0.8     | 0.65    | points          |
| refi_width           | 0.36    | 0.34    | points          |
| refi_ramp_months     | 7       | 7       | months          |
| burn_floor           | 0.6     | 0.6     | ratio           |
| burn_rate            | 0.015   | 0.015   | per point-month |

##### 4.1 How the parameters were estimated

Release 5.2 was fit by weighted least squares of actual SMM on model SMM over January 2022 to June 2023, 518 cohort-months. In 21 of them the incentive was above 0.50 points. The fit used the same month's par rate. Release 4.3 had used a 24-month window and release 5.0 a 30-month window, both trailing.

##### 4.2 Dials

Dials were added to the parameter file in April 2025 after low-rate loans ran slower than the model and high-rate loans ran faster. A dial multiplies total SMM for every projection month for loans in its note-rate band. Dials were set by judgment to move value in the direction of the misses. They apply to valuation and risk runs. They do not apply to the tracking run, which reports the fitted model.

| **Product** | **Note rate**   | **Multiplier** |
|-------------|-----------------|----------------|
| C30         | below 4.00%     | 0.80           |
| C30         | 6.50% and above | 1.20           |
| G30         | below 4.00%     | 0.85           |
| G30         | 6.50% and above | 1.20           |

##### 5. Cash flows

Monthly cash flow on each path is the servicing fee, ancillary income and earnings on escrow balances, less the cost to service. Costs are per loan, rise with inflation and are a blend of performing and delinquent loans. Escrow balances earn the one-month SOFR rate, floored at zero. The current inputs were taken from the Tallgrass participant survey of market servicing costs in June 2026.

| **Input**                                  | **C30** | **G30** |
|--------------------------------------------|---------|---------|
| Servicing fee                              | 25.0 bp | 33.0 bp |
| Ancillary income, per loan per year        | \$38    | \$52    |
| Escrow balance, share of UPB               | 1.05%   | 1.18%   |
| Cost to service, performing loan, per year | \$72    | \$81    |
| Extra cost, delinquent loan, per year      | \$560   | \$790   |
| Delinquent share of loans                  | 2.1%    | 6.2%    |
| Cost inflation                             | 2.5%    | 2.5%    |

##### 6. Discounting and OAS

Cash flows are discounted on each path at the one-month rate plus an option-adjusted spread (OAS). There is one OAS for each product. It is set so that the UPB-weighted modeled value of the benchmark cohorts equals the UPB-weighted mid from the Tallgrass benchmark marks, using the UPB on our tape.

OAS is reviewed quarterly, when the quarter-end marks arrive. The current settings, 545 bp for C30 and 820 bp for G30, were set on 30 September 2026. The next scheduled review uses the 31 December 2026 marks.

##### 7. Shock table and DV01

The shock table reprices the portfolio after an instantaneous parallel move in the SOFR and ten-year forwards on the valuation date, with OAS and basis held. DV01 is value at +25 bp less value at -25 bp, divided by 50. It is positive for an MSR, which gains when rates rise. Secondary Marketing hedges a fixed share of it.

##### 8. Tracking

The track run compares actual with fitted SMM by product and note-rate band, weighting by balance. Actual SMM is loans paid in full plus curtailments, divided by beginning UPB less scheduled principal and servicing sold. The report goes to the Model Change Committee each month.

##### 9. Release record

| **Release** | **Date** | **Change**                                            |
|-------------|----------|-------------------------------------------------------|
| 4.0         | Feb 2019 | Rewrite in Python                                     |
| 4.3         | Jun 2020 | Burnout state added; refit, 24 months                 |
| 5.0         | Nov 2021 | Monte Carlo rates; refit, 30 months                   |
| 5.1         | Sep 2022 | Delinquent servicing cost separated                   |
| 5.2         | Aug 2023 | Turnover and S-curve refit, January 2022 to June 2023 |
| 5.2 config  | Apr 2025 | Dials added                                           |
| 5.2 config  | Jul 2026 | Servicing cost inputs updated from participant survey |
| 5.2 config  | Oct 2026 | OAS set to 30 September marks                         |

## MSR\_speed\_tracking\_Nov2026.xlsx

[Open the file](inputs/MSR_speed_tracking_Nov2026.xlsx) · Excel workbook, 19 KB

**Sheet: 12-month summary**

| MSR speed tracking, November 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Release 5.2 fitted speeds against actual, December 2025 to November 2026, balance weighted. Dials are not applied to the fitted speed. |   |   |   |   |   |
| Product | Note rate band | Actual CPR % | Fitted CPR % | Actual / fitted SMM | Dial in force |
| C30 | below 4.00 | 4.0343 | 7.1909 | 0.5526 | 0.8 |
| C30 | 4.00 to 5.49 | 5.4288 | 7.2529 | 0.7419 | 1 |
| C30 | 5.50 to 6.49 | 6.5368 | 5.7139 | 1.1486 | 1 |
| C30 | 6.50 and above | 15.6537 | 11.2012 | 1.43 | 1.2 |
| G30 | below 4.00 | 5.5462 | 8.8853 | 0.6141 | 0.85 |
| G30 | 4.00 to 5.49 | 5.9187 | 8.8989 | 0.6555 | 1 |
| G30 | 5.50 to 6.49 | 7.8449 | 7.5915 | 1.0347 | 1 |
| G30 | 6.50 and above | 24.7988 | 17.1141 | 1.5122 | 1.2 |

**Sheet: Monthly**

| Month | Par rate % | Product | Note rate band | Actual CPR % | Fitted CPR % | Balance \$ |
|---|---|---|---|---|---|---|
| 2024-12 | 6.744 | C30 | below 4.00 | 3.111 | 6.5722 | 16956845960 |
| 2024-12 | 6.744 | C30 | 4.00 to 5.49 | 4.3957 | 6.5872 | 4603247394 |
| 2024-12 | 6.744 | C30 | 5.50 to 6.49 | 4.2331 | 3.6413 | 3155187935 |
| 2024-12 | 6.744 | C30 | 6.50 and above | 8.9287 | 4.6993 | 6853860724 |
| 2024-12 | 6.744 | G30 | below 4.00 | 4.4916 | 8.1299 | 5483305319 |
| 2024-12 | 6.744 | G30 | 4.00 to 5.49 | 4.0843 | 8.1326 | 1170725091 |
| 2024-12 | 6.744 | G30 | 5.50 to 6.49 | 5.1272 | 5.5641 | 1602548494 |
| 2024-12 | 6.744 | G30 | 6.50 and above | 13.9486 | 8.4777 | 3069579400 |
| 2025-01 | 7.011 | C30 | below 4.00 | 2.8787 | 5.2335 | 16876789599 |
| 2025-01 | 7.011 | C30 | 4.00 to 5.49 | 3.8507 | 5.2408 | 4578299930 |
| 2025-01 | 7.011 | C30 | 5.50 to 6.49 | 2.7158 | 2.9446 | 3140540763 |
| 2025-01 | 7.011 | C30 | 6.50 and above | 3.8881 | 3.3522 | 6794399463 |
| 2025-01 | 7.011 | G30 | below 4.00 | 3.2882 | 6.4843 | 5450926857 |
| 2025-01 | 7.011 | G30 | 4.00 to 5.49 | 4.1235 | 6.4855 | 1164563468 |
| 2025-01 | 7.011 | G30 | 5.50 to 6.49 | 2.5835 | 4.2981 | 1593873254 |
| 2025-01 | 7.011 | G30 | 6.50 and above | 5.8778 | 5.9213 | 3028524834 |
| 2025-02 | 6.846 | C30 | below 4.00 | 3.219 | 5.4461 | 16800300184 |
| 2025-02 | 6.846 | C30 | 4.00 to 5.49 | 4.2349 | 5.4576 | 4555601913 |
| 2025-02 | 6.846 | C30 | 5.50 to 6.49 | 3.1958 | 3.3693 | 3130038882 |
| 2025-02 | 6.846 | C30 | 6.50 and above | 5.781 | 4.2809 | 6765718399 |
| 2025-02 | 6.846 | G30 | below 4.00 | 4.4519 | 6.7459 | 5424343926 |
| 2025-02 | 6.846 | G30 | 4.00 to 5.49 | 5.4481 | 6.7479 | 1158383681 |
| 2025-02 | 6.846 | G30 | 5.50 to 6.49 | 4.6145 | 4.8742 | 1588733915 |
| 2025-02 | 6.846 | G30 | 6.50 and above | 8.5108 | 7.2929 | 3010407185 |
| 2025-03 | 6.675 | C30 | below 4.00 | 4.0919 | 6.8518 | 16719100346 |
| 2025-03 | 6.675 | C30 | 4.00 to 5.49 | 4.3242 | 6.87 | 4531459420 |
| 2025-03 | 6.675 | C30 | 5.50 to 6.49 | 4.5149 | 4.6043 | 3118266326 |
| 2025-03 | 6.675 | C30 | 6.50 and above | 4.4277 | 6.0956 | 6725958758 |
| 2025-03 | 6.675 | G30 | below 4.00 | 5.8687 | 8.473 | 5392395837 |
| 2025-03 | 6.675 | G30 | 4.00 to 5.49 | 5.1667 | 8.4762 | 1150890334 |
| 2025-03 | 6.675 | G30 | 5.50 to 6.49 | 6.6975 | 6.5769 | 1580822993 |
| 2025-03 | 6.675 | G30 | 6.50 and above | 6.9329 | 10.134 | 2985312524 |
| 2025-04 | 6.769 | C30 | below 4.00 | 3.9609 | 7.4086 | 16625570246 |
| 2025-04 | 6.769 | C30 | 4.00 to 5.49 | 5.6783 | 7.4225 | 4507050602 |
| 2025-04 | 6.769 | C30 | 5.50 to 6.49 | 4.808 | 5.0675 | 3102967973 |
| 2025-04 | 6.769 | C30 | 6.50 and above | 6.1788 | 6.0436 | 6694343242 |
| 2025-04 | 6.769 | G30 | below 4.00 | 5.95 | 9.1555 | 5353912933 |
| 2025-04 | 6.769 | G30 | 4.00 to 5.49 | 7.1852 | 9.1579 | 1143717311 |
| 2025-04 | 6.769 | G30 | 5.50 to 6.49 | 3.8338 | 4.6048 | 2519012780 |
| 2025-04 | 6.769 | G30 | 6.50 and above | 5.9581 | 7.9813 | 3863935969 |
| 2025-05 | 6.854 | C30 | below 4.00 | 5.2558 | 8.2381 | 16534279213 |
| 2025-05 | 6.854 | C30 | 4.00 to 5.49 | 5.5983 | 8.2491 | 4477407232 |
| 2025-05 | 6.854 | C30 | 5.50 to 6.49 | 6.1447 | 5.7091 | 3086933456 |
| 2025-05 | 6.854 | C30 | 6.50 and above | 7.7264 | 6.2871 | 6652575588 |
| 2025-05 | 6.854 | G30 | below 4.00 | 6.1527 | 10.1706 | 5315269333 |
| 2025-05 | 6.854 | G30 | 4.00 to 5.49 | 7.4565 | 10.1725 | 1134541962 |
| 2025-05 | 6.854 | G30 | 5.50 to 6.49 | 5.2269 | 5.2891 | 2508247345 |
| 2025-05 | 6.854 | G30 | 6.50 and above | 12.2641 | 8.4755 | 3840568813 |
| 2025-06 | 6.891 | C30 | below 4.00 | 5.192 | 8.7189 | 16424734280 |
| 2025-06 | 6.891 | C30 | 4.00 to 5.49 | 5.9936 | 8.7287 | 4448228566 |
| 2025-06 | 6.891 | C30 | 5.50 to 6.49 | 4.682 | 6.1954 | 3067344397 |
| 2025-06 | 6.891 | C30 | 6.50 and above | 6.089 | 4.9998 | 9099511695 |
| 2025-06 | 6.891 | G30 | below 4.00 | 8.4333 | 10.7579 | 5275903304 |
| 2025-06 | 6.891 | G30 | 4.00 to 5.49 | 6.1277 | 10.7596 | 1125154526 |
| 2025-06 | 6.891 | G30 | 5.50 to 6.49 | 6.6799 | 5.8872 | 2494477318 |
| 2025-06 | 6.891 | G30 | 6.50 and above | 9.1093 | 9.0618 | 3795303903 |
| 2025-07 | 6.765 | C30 | below 4.00 | 4.6566 | 8.3758 | 16316664907 |
| 2025-07 | 6.765 | C30 | 4.00 to 5.49 | 5.2613 | 8.3897 | 4417651552 |
| 2025-07 | 6.765 | C30 | 5.50 to 6.49 | 5.0793 | 6.2958 | 3051789962 |

… (133 more rows in the original file)

**Sheet: November close**

| Month-end run, 30 November 2026, release 5.2 with dials |   |   |   |   |
|---|---|---|---|---|
| Product | UPB \$ | Fair value \$ | Price % | OAS bp |
| C30 | 32783128329 | 403325114 | 1.2303 | 545 |
| G30 | 13016470012 | 161804194 | 1.2431 | 820 |
| Total | 45799598341 | 565129308 | 1.2339 |   |
| Shock bp | Fair value \$ | Change \$ | Change % |   |
| -100 | 508625431 | -56503877 | -9.998 |   |
| -50 | 537519054 | -27610254 | -4.886 |   |
| -25 | 551864070 | -13265238 | -2.347 |   |
| 0 | 565129308 | 0 | 0 |   |
| 25 | 576754428 | 11625120 | 2.057 |   |
| 50 | 586464678 | 21335370 | 3.775 |   |
| 100 | 600309153 | 35179845 | 6.225 |   |
| DV01 \$ per bp | 497807 |   |   |   |

## Retention\_numbers\_for\_MSR\_model.eml

[Open the file](inputs/Retention_numbers_for_MSR_model.eml) · email, 1 KB

```
From: Priya Clark <priya.clark@kinziehomemtg.com>
To: Jordan Mitchell <jordan.mitchell@kinziehomemtg.com>
Cc: Keisha Reynolds <keisha.reynolds@kinziehomemtg.com>, Marvin Black <marvin.black@kinziehomemtg.com>
Date: Wed, 02 Dec 2026 16:47:12 -0600
Subject: Retention numbers for the MSR model

Jordan,

Here are the retention figures for the change request. They are ours, November 2025 through October 2026, from the retention desk's funded loan report.

                                    C30            G30
Refinance payoffs, UPB        $936.5 mm      $630.2 mm
Refinanced with Kinzie        $290.3 mm      $226.9 mm
Retention                         31.0%          36.0%

Each dollar of balance we win back is worth 0.90% to the company. That is gain on sale after commissions and lead cost, plus the new servicing right. Finance signed off on the 0.90% in the 2027 budget.

The retention desk has doubled in two years and the mark does not show any of it. When rates fall, the MSR takes the loss and my team makes back part of it, and nobody sees the two side by side. Two of the public servicers say in their annual reports that they take recapture into account in their servicing values, so this is not unusual.

I would like it in the year-end number.

Priya Clark
SVP, Customer Retention
Kinzie Home Mortgage Corporation
```

## Tallgrass\_benchmark\_marks\_2026-11-30.xlsx

[Open the file](inputs/Tallgrass_benchmark_marks_2026-11-30.xlsx) · Excel workbook, 8 KB

**Sheet: Marks**

| Tallgrass MSR Advisory LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Benchmark servicing marks for Kinzie Home Mortgage Corporation, as of 30 November 2026 |   |   |   |   |   |   |   |   |   |
| Report TG-26-1130-KHM. Issued 2 December 2026. Prices in percent of UPB. |   |   |   |   |   |   |   |   |   |
| Cohort | Product | Note rate % | Servicing fee % | UPB \$ | Low | Mid | High | Multiple at mid | Mid, 30 Sep 2026 |
| C30-19Q2-3875 | C30 | 3.875 | 0.25 | 854411791 | 1.237 | 1.3 | 1.363 | 5.2 | 1.296 |
| C30-20Q3-2875 | C30 | 2.875 | 0.25 | 2356493206 | 1.284 | 1.35 | 1.418 | 5.4 | 1.353 |
| C30-21Q2-2750 | C30 | 2.75 | 0.25 | 2093571230 | 1.361 | 1.423 | 1.479 | 5.69 | 1.418 |
| C30-21Q4-3375 | C30 | 3.375 | 0.25 | 1029273893 | 1.315 | 1.369 | 1.423 | 5.48 | 1.361 |
| C30-22Q2-4875 | C30 | 4.875 | 0.25 | 1160222196 | 1.304 | 1.351 | 1.396 | 5.4 | 1.362 |
| C30-22Q4-6250 | C30 | 6.25 | 0.25 | 653452428 | 1.047 | 1.092 | 1.14 | 4.37 | 1.088 |
| C30-23Q2-6750 | C30 | 6.75 | 0.25 | 840533901 | 0.927 | 0.967 | 1.004 | 3.87 | 0.983 |
| C30-24Q2-6500 | C30 | 6.5 | 0.25 | 1069871837 | 1.025 | 1.062 | 1.1 | 4.25 | 1.075 |
| C30-25Q2-7000 | C30 | 7 | 0.25 | 911596531 | 0.874 | 0.906 | 0.94 | 3.62 | 0.895 |
| C30-25Q4-6000 | C30 | 6 | 0.25 | 1202295309 | 1.163 | 1.227 | 1.287 | 4.91 | 1.237 |
| G30-19Q3-3625 | G30 | 3.625 | 0.33 | 384788713 | 1.258 | 1.318 | 1.383 | 3.99 | 1.313 |
| G30-20Q3-2750 | G30 | 2.75 | 0.33 | 1149559237 | 1.359 | 1.413 | 1.471 | 4.28 | 1.422 |
| G30-21Q2-3125 | G30 | 3.125 | 0.33 | 593892510 | 1.339 | 1.397 | 1.45 | 4.23 | 1.406 |
| G30-22Q4-6000 | G30 | 6 | 0.33 | 500258287 | 1.128 | 1.189 | 1.253 | 3.6 | 1.175 |
| G30-23Q3-6500 | G30 | 6.5 | 0.33 | 659067346 | 0.963 | 1.014 | 1.06 | 3.07 | 1.018 |
| G30-24Q2-6875 | G30 | 6.875 | 0.33 | 558337505 | 0.845 | 0.889 | 0.933 | 2.69 | 0.892 |
| G30-25Q4-5750 | G30 | 5.75 | 0.33 | 867571186 | 1.28 | 1.335 | 1.389 | 4.05 | 1.355 |

**Sheet: Basis of preparation**

- Basis of preparation
- 1. Marks are our estimate of the price at which a bulk package of the cohort would trade between willing parties on the as-of date, servicing released, current loans, standard representations.
- 2. The mid is the center of bids seen or solicited in the month. November had four C30 packages and two G30 packages. Low and high are the range of bids we would expect from active buyers.
- 3. Each bidder uses its own view of prepayments, servicing cost, escrow earnings and borrower retention. Bids arrive as a single price and bidders do not break out these views.
- 4. Marks are by cohort. We do not publish an OAS.
- 5. UPB is taken from the Kinzie tape.
- Contact: benchmark desk, Tallgrass MSR Advisory LLC, Overland Park, Kansas

## curve\_2026-11-30.csv

[Open the file](inputs/curve_2026-11-30.csv) · CSV table, 8 KB

| month\_ahead | fwd\_1m\_sofr\_pct | fwd\_10y\_swap\_pct | spot\_10y\_swap\_pct |
|---|---|---|---|
| 1 | 3.55 | 3.97 | 3.96 |
| 2 | 3.5307 | 3.9746 | 3.96 |
| 3 | 3.515 | 3.9792 | 3.96 |
| 4 | 3.5026 | 3.9838 | 3.96 |
| 5 | 3.493 | 3.9883 | 3.96 |
| 6 | 3.4859 | 3.9927 | 3.96 |
| 7 | 3.481 | 3.9971 | 3.96 |
| 8 | 3.478 | 4.0014 | 3.96 |
| 9 | 3.4768 | 4.0057 | 3.96 |
| 10 | 3.477 | 4.01 | 3.96 |
| 11 | 3.4786 | 4.0142 | 3.96 |
| 12 | 3.4813 | 4.0183 | 3.96 |
| 13 | 3.4851 | 4.0224 | 3.96 |
| 14 | 3.4897 | 4.0265 | 3.96 |
| 15 | 3.495 | 4.0305 | 3.96 |
| 16 | 3.5011 | 4.0345 | 3.96 |
| 17 | 3.5076 | 4.0384 | 3.96 |
| 18 | 3.5147 | 4.0423 | 3.96 |
| 19 | 3.5222 | 4.0461 | 3.96 |
| 20 | 3.53 | 4.0499 | 3.96 |
| 21 | 3.5381 | 4.0537 | 3.96 |
| 22 | 3.5465 | 4.0574 | 3.96 |
| 23 | 3.5551 | 4.0611 | 3.96 |
| 24 | 3.5638 | 4.0647 | 3.96 |
| 25 | 3.5727 | 4.0683 | 3.96 |
| 26 | 3.5816 | 4.0719 | 3.96 |
| 27 | 3.5906 | 4.0754 | 3.96 |
| 28 | 3.5997 | 4.0789 | 3.96 |
| 29 | 3.6088 | 4.0823 | 3.96 |
| 30 | 3.6179 | 4.0857 | 3.96 |
| 31 | 3.627 | 4.0891 | 3.96 |
| 32 | 3.6361 | 4.0924 | 3.96 |
| 33 | 3.6451 | 4.0957 | 3.96 |
| 34 | 3.6541 | 4.0989 | 3.96 |
| 35 | 3.663 | 4.1021 | 3.96 |
| 36 | 3.6719 | 4.1053 | 3.96 |
| 37 | 3.6807 | 4.1085 | 3.96 |
| 38 | 3.6895 | 4.1116 | 3.96 |
| 39 | 3.6981 | 4.1147 | 3.96 |
| 40 | 3.7067 | 4.1177 | 3.96 |
| 41 | 3.7152 | 4.1207 | 3.96 |
| 42 | 3.7236 | 4.1237 | 3.96 |
| 43 | 3.7319 | 4.1266 | 3.96 |
| 44 | 3.7401 | 4.1295 | 3.96 |
| 45 | 3.7482 | 4.1324 | 3.96 |
| 46 | 3.7562 | 4.1353 | 3.96 |
| 47 | 3.7641 | 4.1381 | 3.96 |
| 48 | 3.7719 | 4.1409 | 3.96 |
| 49 | 3.7796 | 4.1436 | 3.96 |
| 50 | 3.7872 | 4.1463 | 3.96 |
| 51 | 3.7947 | 4.149 | 3.96 |
| 52 | 3.8021 | 4.1517 | 3.96 |
| 53 | 3.8094 | 4.1543 | 3.96 |
| 54 | 3.8166 | 4.1569 | 3.96 |
| 55 | 3.8237 | 4.1595 | 3.96 |
| 56 | 3.8307 | 4.162 | 3.96 |
| 57 | 3.8376 | 4.1646 | 3.96 |
| 58 | 3.8444 | 4.1671 | 3.96 |
| 59 | 3.8512 | 4.1695 | 3.96 |

… (301 more rows in the original file)

## mortgage\_rate\_history.csv

[Open the file](inputs/mortgage_rate_history.csv) · CSV table, 1 KB

| month | par\_rate\_pct |
|---|---|
| 2018-01 | 4.054 |
| 2018-02 | 4.341 |
| 2018-03 | 4.438 |
| 2018-04 | 4.501 |
| 2018-05 | 4.609 |
| 2018-06 | 4.596 |
| 2018-07 | 4.561 |
| 2018-08 | 4.592 |
| 2018-09 | 4.649 |
| 2018-10 | 4.87 |
| 2018-11 | 4.892 |
| 2018-12 | 4.655 |
| 2019-01 | 4.527 |
| 2019-02 | 4.398 |
| 2019-03 | 4.286 |
| 2019-04 | 4.188 |
| 2019-05 | 4.072 |
| 2019-06 | 3.814 |
| 2019-07 | 3.809 |
| 2019-08 | 3.644 |
| 2019-09 | 3.643 |
| 2019-10 | 3.762 |
| 2019-11 | 3.752 |
| 2019-12 | 3.714 |
| 2020-01 | 3.638 |
| 2020-02 | 3.488 |
| 2020-03 | 3.477 |
| 2020-04 | 3.327 |
| 2020-05 | 3.23 |
| 2020-06 | 3.204 |
| 2020-07 | 3.058 |
| 2020-08 | 2.991 |
| 2020-09 | 2.868 |
| 2020-10 | 2.864 |
| 2020-11 | 2.79 |
| 2020-12 | 2.714 |
| 2021-01 | 2.762 |
| 2021-02 | 2.807 |
| 2021-03 | 3.135 |
| 2021-04 | 3.102 |
| 2021-05 | 2.991 |
| 2021-06 | 3.023 |
| 2021-07 | 2.893 |
| 2021-08 | 2.85 |
| 2021-09 | 2.914 |
| 2021-10 | 3.107 |
| 2021-11 | 3.129 |
| 2021-12 | 3.13 |
| 2022-01 | 3.471 |
| 2022-02 | 3.79 |
| 2022-03 | 4.212 |
| 2022-04 | 5.028 |
| 2022-05 | 5.236 |
| 2022-06 | 5.543 |
| 2022-07 | 5.447 |
| 2022-08 | 5.249 |
| 2022-09 | 6.16 |
| 2022-10 | 6.933 |
| 2022-11 | 6.826 |

… (48 more rows in the original file)

## msr\_val.py

[Open the file](inputs/msr_val.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""
msr_val.py  --  Kinzie Home Mortgage Corporation, MSR Valuation
Monte Carlo OAS valuation of the owned servicing portfolio (C30 and G30).

Release 5.2   2023-08-14   O. Tran

Usage
    python msr_val.py value --params params_v5.2.json --dir . --out out/
    python msr_val.py risk  --params params_v5.2.json --dir . --out out/
    python msr_val.py track --params params_v5.2.json --dir . --out out/ --months 12

value   fair value by cohort, written to cohort_value.csv
risk    parallel shock table at constant OAS, written to risk.csv
track   model against actual speeds, written to tracking.csv

Change history
    4.0   2019-02   R. Osei     rewrite from the SAS model
    4.3   2020-06   R. Osei     burnout state (cum_itm) added, read from the warehouse tape
    5.0   2021-11   O. Tran     Monte Carlo rates replace the single forward path
    5.1   2022-09   O. Tran     delinquency cost split out from performing cost
    5.2   2023-08   O. Tran     turnover and S-curve refit, trailing 18 months to June 2023
    5.2   2025-04   J. Mitchell dials added to params file (no code release, config only)
"""
import argparse
import json
import os

import numpy as np
import pandas as pd

N_MONTHS = 360


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------
def cpr_to_smm(cpr):
    return 1.0 - (1.0 - np.asarray(cpr, dtype=float)) ** (1.0 / 12.0)


def smm_to_cpr(smm):
    return 1.0 - (1.0 - np.asarray(smm, dtype=float)) ** 12.0


def month_index(s):
    """'2026-11' or '2026-11-30' -> integer month count."""
    y, m = str(s)[:7].split("-")
    return int(y) * 12 + int(m) - 1


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------
def load_inputs(folder, asof):
    tape = pd.read_csv(os.path.join(folder, f"portfolio_{asof}.csv"))
    curve = pd.read_csv(os.path.join(folder, f"curve_{asof}.csv"))
    rates = pd.read_csv(os.path.join(folder, "mortgage_rate_history.csv"))
    rates["m"] = rates["month"].map(month_index)
    return tape, curve, rates


# --------------------------------------------------------------------------
# rates
# --------------------------------------------------------------------------
def simulate_rates(curve, p, shock_bp=0.0):
    """
    One-factor Hull-White around the 1-month SOFR forward curve.
    Returns short (paths x months) and ten-year swap rate (paths x months),
    both decimal. Antithetic, fixed seed. Paths are scaled month by month so
    that the simulated discount factors reprice the input curve.
    """
    r = p["rates"]
    a, sig, n = r["hw_mean_reversion"], r["hw_vol"], r["paths"]
    dt = 1.0 / 12.0
    f = curve["fwd_1m_sofr_pct"].to_numpy()[:N_MONTHS] / 100.0 + shock_bp / 1e4
    f10 = curve["fwd_10y_swap_pct"].to_numpy()[:N_MONTHS] / 100.0 + shock_bp / 1e4
    rng = np.random.default_rng(r["seed"])
    z = rng.standard_normal((n // 2, N_MONTHS))
    z = np.vstack([z, -z])
    decay = np.exp(-a * dt)
    step = sig * np.sqrt((1.0 - np.exp(-2.0 * a * dt)) / (2.0 * a))
    x = np.zeros((n, N_MONTHS))
    for t in range(1, N_MONTHS):
        x[:, t] = x[:, t - 1] * decay + step * z[:, t]
    short = f[None, :] + x
    target = np.cumprod(1.0 / (1.0 + f * dt))
    df = np.ones(n)
    for t in range(N_MONTHS):
        want = target[t]
        got = np.mean(df / (1.0 + short[:, t] * dt))
        short[:, t] += (got / want - 1.0) / dt      # small convexity term
        df = df / (1.0 + short[:, t] * dt)
    load10 = (1.0 - np.exp(-10.0 * a)) / (10.0 * a)
    ten = f10[None, :] + load10 * x
    return short, ten


def mortgage_rate_paths(ten, rates_hist, curve):
    """Offered 30-year rate = 10-year swap rate + today's basis, in percent."""
    basis = rates_hist["par_rate_pct"].iloc[-1] - curve["spot_10y_swap_pct"].iloc[0]
    return ten * 100.0 + basis


# --------------------------------------------------------------------------
# prepayments
# --------------------------------------------------------------------------
def turnover_smm(age, cal_month, pp):
    base = cpr_to_smm(pp["turnover_cpr"])
    ramp = np.minimum(age / pp["turnover_ramp_months"], 1.0)
    seas = np.asarray(pp["seasonality"])[cal_month]
    return base * ramp * seas


def refi_smm(incentive, age, cum_itm, pp):
    """incentive and cum_itm in percentage points."""
    s = 1.0 / (1.0 + np.exp(-(incentive - pp["refi_mid"]) / pp["refi_width"]))
    burn = pp["burn_floor"] + (1.0 - pp["burn_floor"]) * np.exp(-pp["burn_rate"] * cum_itm)
    ramp = np.minimum(age / pp["refi_ramp_months"], 1.0)
    return cpr_to_smm(pp["refi_max_cpr"] * s * burn * ramp)


def core_smm(note, mtg_rate, age, cal_month, cum_itm, pp):
    """Single-month mortality for one product. Arrays broadcast."""
    incentive = note - mtg_rate
    t = turnover_smm(age, cal_month, pp)
    r = refi_smm(incentive, age, cum_itm, pp)
    return 1.0 - (1.0 - t) * (1.0 - r)


def dial(note, product, p):
    """Note-rate band multiplier on total SMM."""
    for b in p.get("dials", []):
        if b["product"] == product and b["note_from"] <= note < b["note_to"]:
            return b["mult"]
    return 1.0


# --------------------------------------------------------------------------
# cash flows and value
# --------------------------------------------------------------------------
def cohort_cashflows(row, asof_m, short, mtg, p):
    """Net servicing cash flow per $1 of current UPB, paths x months."""
    pp = p["prepay"][row["product"]]
    cf = p["cashflow"][row["product"]]
    note, age0 = row["note_rate"], int(row["age"])
    n = short.shape[0]
    rem = int(min(N_MONTHS, 360 - age0))
    c = note / 1200.0
    mult = dial(note, row["product"], p)

    bal = np.ones(n)
    loans = np.ones(n)                       # fraction of loans still here
    cum = np.full(n, float(row["cum_itm"]))
    per_loan = 1.0 / row["avg_balance"]      # loans per $1 of UPB today
    flows = np.zeros((n, N_MONTHS))
    surv = np.zeros((n, N_MONTHS))
    for t in range(rem):
        surv[:, t] = bal
        infl = (1.0 + cf["cost_inflation"]) ** (t / 12.0)
        cost = (cf["cost_performing"] + cf["dq_rate"] * cf["cost_delinquent"]) / 12.0 * infl
        fee = bal * cf["service_fee"] / 12.0
        anc = loans * per_loan * cf["ancillary_per_loan"] / 12.0
        flt = bal * cf["escrow_pct"] * np.maximum(short[:, t], 0.0) / 12.0
        flows[:, t] = fee + anc + flt - loans * per_loan * cost

        cal = (asof_m + 1 + t) % 12
        smm = core_smm(note, mtg[:, t], age0 + t + 1, cal, cum, pp) * mult
        smm = np.minimum(smm, 1.0)
        cum = cum + np.maximum(note - mtg[:, t], 0.0)
        sched = c / ((1.0 + c) ** (rem - t) - 1.0)
        bal = bal * (1.0 - sched) * (1.0 - smm)
        loans = loans * (1.0 - smm)
    return flows, surv


def present_value(flows, short, oas_bp):
    df = np.cumprod(1.0 / (1.0 + (short + oas_bp / 1e4) / 12.0), axis=1)
    return (flows * df).sum(axis=1).mean()


def value_portfolio(tape, curve, rates, p, asof, shock_bp=0.0):
    short, ten = simulate_rates(curve, p, shock_bp)
    mtg = mortgage_rate_paths(ten, rates, curve)
    asof_m = month_index(asof)
    out = []
    for _, row in tape.iterrows():
        flows, surv = cohort_cashflows(row, asof_m, short, mtg, p)
        px = present_value(flows, short, p["oas_bp"][row["product"]])
        mean_bal = surv.mean(axis=0)
        wal = mean_bal.sum() / 12.0
        out.append({
            "cohort_id": row["cohort_id"], "product": row["product"],
            "note_rate": row["note_rate"], "upb": row["upb"],
            "price_pct": 100.0 * px,
            "multiple": px / p["cashflow"][row["product"]]["service_fee"],
            "avg_life_yrs": wal,
            "cpr_12m": 100.0 * (1.0 - mean_bal[12] / _sched_factor(row, 12)),
            "fair_value": px * row["upb"],
        })
    return pd.DataFrame(out)


def _sched_factor(row, k):
    c, rem = row["note_rate"] / 1200.0, 360 - int(row["age"])
    return ((1 + c) ** rem - (1 + c) ** k) / ((1 + c) ** rem - 1)


def run_risk(tape, curve, rates, p, asof):
    """Parallel shocks to the 1-month and 10-year forwards, OAS held."""
    shocks = p["risk"]["shocks_bp"]
    res = {}
    for s in sorted(set(shocks) | {0}):
        v = value_portfolio(tape, curve, rates, p, asof, s)
        res[s] = v.groupby("product")["fair_value"].sum()
    df = pd.DataFrame(res).T
    df.index.name = "shock_bp"
    df["total"] = df.sum(axis=1)
    df["change"] = df["total"] - df.loc[0, "total"]
    df["pct_change"] = 100.0 * df["change"] / df.loc[0, "total"]
    b = p["risk"]["dv01_bump_bp"]
    dv01 = (df.loc[b, "total"] - df.loc[-b, "total"]) / (2.0 * b)
    return df, dv01


# --------------------------------------------------------------------------
# tracking
# --------------------------------------------------------------------------
def actual_smm(h):
    """Voluntary payoffs and curtailments over balance after scheduled principal."""
    base = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    return (h["paid_in_full"] + h["curtailment"]) / base


def run_tracking(folder, rates, p, months):
    h = pd.read_csv(os.path.join(folder, "speed_history.csv"))
    h["m"] = h["month"].map(month_index)
    rate = dict(zip(rates["m"], rates["par_rate_pct"]))
    h["actual_smm"] = actual_smm(h)
    model = np.zeros(len(h))
    for i, r in enumerate(h.itertuples()):
        orig = month_index(r.orig_month)
        cum = sum(max(r.note_rate - rate[k], 0.0) for k in range(orig + 1, r.m))
        model[i] = core_smm(r.note_rate, rate[r.m], r.m - orig, r.m % 12, cum,
                            p["prepay"][r.product])
    h["model_smm"] = model
    last = h["m"].max()
    h = h[h["m"] > last - months].copy()
    h["band"] = pd.cut(h["note_rate"], p["track_bands"], right=False).astype(str)
    h["w"] = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    h["a"], h["b"] = h["actual_smm"] * h["w"], h["model_smm"] * h["w"]
    g = h.groupby(["product", "band"])[["w", "a", "b"]].sum()
    g["actual_cpr"] = 100 * smm_to_cpr(g["a"] / g["w"])
    g["model_cpr"] = 100 * smm_to_cpr(g["b"] / g["w"])
    g["actual_over_model"] = g["a"] / g["b"]
    return g[["actual_cpr", "model_cpr", "actual_over_model"]].reset_index(), h


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["value", "risk", "track"])
    ap.add_argument("--params", required=True)
    ap.add_argument("--dir", default=".")
    ap.add_argument("--asof", default="2026-11-30")
    ap.add_argument("--out", default="out")
    ap.add_argument("--months", type=int, default=12)
    a = ap.parse_args()
    with open(a.params) as fh:
        p = json.load(fh)
    os.makedirs(a.out, exist_ok=True)
    tape, curve, rates = load_inputs(a.dir, a.asof)
    if a.mode == "value":
        v = value_portfolio(tape, curve, rates, p, a.asof)
        v.to_csv(os.path.join(a.out, "cohort_value.csv"), index=False)
        print(v.groupby("product")[["upb", "fair_value"]].sum())
        print(f"Fair value {v['fair_value'].sum():,.0f}")
    elif a.mode == "risk":
        df, dv01 = run_risk(tape, curve, rates, p, a.asof)
        df.to_csv(os.path.join(a.out, "risk.csv"))
        print(df.round(2).to_string())
        print(f"DV01 {dv01:,.0f}")
    else:
        g, _ = run_tracking(a.dir, rates, p, a.months)
        g.to_csv(os.path.join(a.out, "tracking.csv"), index=False)
        print(g.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
```

## params\_v5.2.json

[Open the file](inputs/params_v5.2.json) · JSON data, 2 KB

```
{
  "release": "5.2",
  "config_date": "2026-10-09",
  "rates": {
    "hw_mean_reversion": 0.03,
    "hw_vol": 0.0084,
    "paths": 256,
    "seed": 5200
  },
  "oas_bp": {
    "C30": 545,
    "G30": 820
  },
  "oas_set": "2026-09-30",
  "prepay": {
    "C30": {
      "turnover_cpr": 0.072,
      "turnover_ramp_months": 30,
      "seasonality": [
        0.72,
        0.75,
        0.95,
        1.03,
        1.15,
        1.22,
        1.17,
        1.17,
        1.01,
        1.0,
        0.92,
        0.91
      ],
      "refi_max_cpr": 0.22,
      "refi_mid": 0.8,
      "refi_width": 0.36,
      "refi_ramp_months": 7,
      "burn_floor": 0.6,
      "burn_rate": 0.015
    },
    "G30": {
      "turnover_cpr": 0.089,
      "turnover_ramp_months": 24,
      "seasonality": [
        0.72,
        0.75,
        0.95,
        1.03,
        1.15,
        1.22,
        1.17,
        1.17,
        1.01,
        1.0,
        0.92,
        0.91
      ],
      "refi_max_cpr": 0.26,
      "refi_mid": 0.65,
      "refi_width": 0.34,
      "refi_ramp_months": 7,
      "burn_floor": 0.6,
      "burn_rate": 0.015
    }
  },
  "dials": [
    {
      "product": "C30",
      "note_from": 0,
      "note_to": 4.0,
      "mult": 0.8
    },
    {
      "product": "C30",
      "note_from": 6.5,
      "note_to": 99,
      "mult": 1.2
    },
    {
      "product": "G30",
      "note_from": 0,
      "note_to": 4.0,
      "mult": 0.85
    },
    {
      "product": "G30",
      "note_from": 6.5,
      "note_to": 99,
      "mult": 1.2
    }
  ],
  "cashflow": {
    "C30": {
      "service_fee": 0.0025,
      "ancillary_per_loan": 38,
      "escrow_pct": 0.0105,
      "cost_performing": 72,
      "dq_rate": 0.021,
      "cost_delinquent": 560,
      "cost_inflation": 0.025
    },
    "G30": {
      "service_fee": 0.0033,
      "ancillary_per_loan": 52,
      "escrow_pct": 0.0118,
      "cost_performing": 81,
      "dq_rate": 0.062,
      "cost_delinquent": 790,
      "cost_inflation": 0.025
    }
  },
  "risk": {
    "shocks_bp": [
      -100,
      -50,
      -25,
      25,
      50,
      100
    ],
    "dv01_bump_bp": 25
  },
  "track_bands": [
    0,
    4.0,
    5.5,
    6.5,
    9
  ]
}
```

## portfolio\_2026-11-30.csv

[Open the file](inputs/portfolio_2026-11-30.csv) · CSV table, 3 KB

| cohort\_id | product | orig\_month | note\_rate | age | loans | upb | avg\_balance | cum\_itm |
|---|---|---|---|---|---|---|---|---|
| C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 103 | 2680 | 475967545 | 177600 | 38.226 |
| C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 103 | 1628 | 269741560 | 165689 | 59.144 |
| C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 96 | 2003 | 351727440 | 175600 | 47.801 |
| C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 96 | 1617 | 265437018 | 164154 | 67.868 |
| C30-19Q2-3875 | C30 | 2019-06 | 3.875 | 89 | 4347 | 854411791 | 196552 | 20.923 |
| C30-19Q2-4375 | C30 | 2019-06 | 4.375 | 89 | 2067 | 377038992 | 182409 | 37.086 |
| C30-19Q4-3625 | C30 | 2019-12 | 3.625 | 83 | 4653 | 955622393 | 205378 | 13.675 |
| C30-19Q4-4125 | C30 | 2019-12 | 4.125 | 83 | 2026 | 383347375 | 189214 | 26.497 |
| C30-20Q3-2875 | C30 | 2020-07 | 2.875 | 76 | 9975 | 2356493206 | 236240 | 0.47 |
| C30-20Q3-3375 | C30 | 2020-07 | 3.375 | 76 | 7176 | 1564250067 | 217984 | 7.305 |
| C30-20Q4-2625 | C30 | 2020-12 | 2.625 | 71 | 7141 | 1776108315 | 248720 | 0.0 |
| C30-20Q4-3125 | C30 | 2020-12 | 3.125 | 71 | 4654 | 1056142956 | 226932 | 1.676 |
| C30-21Q2-2750 | C30 | 2021-06 | 2.75 | 65 | 8136 | 2093571230 | 257322 | 0.0 |
| C30-21Q2-3250 | C30 | 2021-06 | 3.25 | 65 | 5458 | 1271302866 | 232925 | 1.477 |
| C30-21Q4-2875 | C30 | 2021-12 | 2.875 | 59 | 7062 | 1882373331 | 266550 | 0.0 |
| C30-21Q4-3375 | C30 | 2021-12 | 3.375 | 59 | 4246 | 1029273893 | 242410 | 0.0 |
| C30-22Q2-4875 | C30 | 2022-05 | 4.875 | 54 | 4089 | 1160222196 | 283742 | 0.0 |
| C30-22Q2-5375 | C30 | 2022-05 | 5.375 | 54 | 2604 | 684038828 | 262688 | 0.126 |
| C30-22Q4-6250 | C30 | 2022-10 | 6.25 | 49 | 2301 | 653452428 | 283986 | 0.726 |
| C30-22Q4-6875 | C30 | 2022-10 | 6.875 | 49 | 1451 | 377327525 | 260047 | 14.612 |
| C30-23Q2-6250 | C30 | 2023-06 | 6.25 | 41 | 3392 | 1018638223 | 300306 | 0.726 |
| C30-23Q2-6750 | C30 | 2023-06 | 6.75 | 41 | 2997 | 840533901 | 280458 | 8.335 |
| C30-23Q4-6750 | C30 | 2023-11 | 6.75 | 36 | 2337 | 689060991 | 294849 | 8.335 |
| C30-23Q4-7125 | C30 | 2023-11 | 7.125 | 36 | 1835 | 492895165 | 268608 | 19.854 |
| C30-24Q2-6500 | C30 | 2024-06 | 6.5 | 29 | 3361 | 1069871837 | 318319 | 3.637 |
| C30-24Q2-7000 | C30 | 2024-06 | 7.0 | 29 | 2997 | 886157931 | 295682 | 14.679 |
| C30-24Q4-6125 | C30 | 2024-10 | 6.125 | 25 | 2973 | 976365125 | 328411 | 0.277 |
| C30-24Q4-6625 | C30 | 2024-10 | 6.625 | 25 | 2429 | 741083837 | 305098 | 5.178 |
| C30-25Q2-6500 | C30 | 2025-05 | 6.5 | 18 | 3535 | 1167574798 | 330290 | 3.303 |
| C30-25Q2-7000 | C30 | 2025-05 | 7.0 | 18 | 2950 | 911596531 | 309016 | 11.492 |
| C30-25Q4-6000 | C30 | 2025-11 | 6.0 | 12 | 3500 | 1202295309 | 343513 | 0.046 |
| C30-25Q4-6500 | C30 | 2025-11 | 6.5 | 12 | 2775 | 879931093 | 317092 | 3.015 |
| C30-26Q2-5875 | C30 | 2026-06 | 5.875 | 5 | 3675 | 1285280185 | 349736 | 0.0 |
| C30-26Q2-6375 | C30 | 2026-06 | 6.375 | 5 | 2413 | 783992448 | 324904 | 1.241 |
| G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 99 | 1264 | 190553087 | 150754 | 33.637 |
| G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 99 | 867 | 122244346 | 140997 | 52.872 |
| G30-19Q3-3625 | G30 | 2019-08 | 3.625 | 87 | 2308 | 384788713 | 166720 | 13.675 |
| G30-19Q3-4125 | G30 | 2019-08 | 4.125 | 87 | 1060 | 165299665 | 155943 | 28.126 |
| G30-20Q3-2750 | G30 | 2020-09 | 2.75 | 74 | 5672 | 1149559237 | 202673 | 0.036 |
| G30-20Q3-3250 | G30 | 2020-09 | 3.25 | 74 | 4119 | 767828527 | 186411 | 4.539 |
| G30-21Q2-2625 | G30 | 2021-05 | 2.625 | 66 | 4382 | 937866287 | 214027 | 0.0 |
| G30-21Q2-3125 | G30 | 2021-05 | 3.125 | 66 | 3024 | 593892510 | 196393 | 0.838 |
| G30-22Q1-3500 | G30 | 2022-03 | 3.5 | 56 | 3426 | 807862501 | 235803 | 0.0 |
| G30-22Q1-4250 | G30 | 2022-03 | 4.25 | 56 | 2292 | 508317932 | 221779 | 0.0 |
| G30-22Q4-6000 | G30 | 2022-11 | 6.0 | 48 | 2005 | 500258287 | 249505 | 0.046 |
| G30-22Q4-6625 | G30 | 2022-11 | 6.625 | 48 | 1469 | 335157968 | 228154 | 7.266 |
| G30-23Q3-6500 | G30 | 2023-09 | 6.5 | 38 | 2489 | 659067346 | 264792 | 3.637 |
| G30-23Q3-7000 | G30 | 2023-09 | 7.0 | 38 | 1710 | 416912727 | 243809 | 15.479 |
| G30-24Q2-6375 | G30 | 2024-05 | 6.375 | 30 | 2773 | 767173520 | 276658 | 1.767 |
| G30-24Q2-6875 | G30 | 2024-05 | 6.875 | 30 | 2179 | 558337505 | 256236 | 11.205 |
| G30-25Q1-6250 | G30 | 2025-03 | 6.25 | 20 | 2889 | 832577297 | 288189 | 0.674 |
| G30-25Q1-6750 | G30 | 2025-03 | 6.75 | 20 | 2464 | 655768883 | 266140 | 7.148 |
| G30-25Q4-5750 | G30 | 2025-12 | 5.75 | 11 | 2889 | 867571186 | 300302 | 0.0 |
| G30-25Q4-6250 | G30 | 2025-12 | 6.25 | 11 | 2518 | 704948790 | 279964 | 0.674 |
| G30-26Q3-5625 | G30 | 2026-07 | 5.625 | 4 | 1938 | 595696244 | 307377 | 0.0 |
| G30-26Q3-6000 | G30 | 2026-07 | 6.0 | 4 | 1715 | 494787454 | 288506 | 0.046 |

## speed\_history.csv

[Open the file](inputs/speed_history.csv) · CSV table, 266 KB

| month | cohort\_id | product | orig\_month | note\_rate | loans\_beg | beg\_upb | sched\_prin | curtailment | paid\_in\_full | svc\_sold\_upb | end\_upb | loans\_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019-01 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9428 | 2056053362 | 2882825 | 750392 | 2613170 | 0 | 2049806975 | 9416 |
| 2019-01 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6912 | 1392418753 | 1786358 | 298511 | 4744699 | 0 | 1385589185 | 6889 |
| 2019-01 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 7008 | 1497660783 | 1937756 | 179671 | 427010 | 0 | 1495116346 | 7006 |
| 2019-01 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6565 | 1298086558 | 1532309 | 445248 | 780385 | 0 | 1295328616 | 6561 |
| 2019-01 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5864 | 1089438666 | 1530813 | 413232 | 1313667 | 0 | 1086180954 | 5857 |
| 2019-01 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 5201 | 888797338 | 1141823 | 386802 | 683995 | 0 | 886584718 | 5197 |
| 2019-02 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9416 | 2049806975 | 2888596 | 776597 | 6477762 | 0 | 2039664020 | 9386 |
| 2019-02 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6889 | 1385589185 | 1787110 | 401054 | 6097414 | 0 | 1377303607 | 6858 |
| 2019-02 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 7006 | 1495116346 | 1944436 | 439263 | 419487 | 0 | 1492313160 | 7004 |
| 2019-02 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6561 | 1295328616 | 1537398 | 418665 | 4268116 | 0 | 1289104437 | 6539 |
| 2019-02 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5857 | 1086180954 | 1533796 | 379059 | 2234574 | 0 | 1082033525 | 5845 |
| 2019-02 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 5197 | 886584718 | 1144960 | 264625 | 2398941 | 0 | 882776192 | 5183 |
| 2019-03 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9386 | 2039664020 | 2888852 | 722270 | 5330121 | 0 | 2030722777 | 9361 |
| 2019-03 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6858 | 1377303607 | 1785944 | 312319 | 8948890 | 0 | 1366256454 | 6814 |
| 2019-03 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 7004 | 1492313160 | 1950807 | 412504 | 2550864 | 0 | 1487398985 | 6992 |
| 2019-03 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6539 | 1289104437 | 1538371 | 305973 | 8075016 | 0 | 1279185077 | 6498 |
| 2019-03 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5845 | 1082033525 | 1535519 | 331889 | 2185702 | 0 | 1077980415 | 5833 |
| 2019-03 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 5183 | 882776192 | 1146034 | 394056 | 7045663 | 0 | 874190439 | 5141 |
| 2019-04 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9361 | 2030722777 | 2890769 | 923464 | 4306410 | 0 | 2022602134 | 9341 |
| 2019-04 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6814 | 1366256454 | 1781126 | 466024 | 17671109 | 0 | 1346338195 | 6726 |
| 2019-04 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 6992 | 1487398985 | 1954432 | 412908 | 6144282 | 0 | 1478887363 | 6963 |
| 2019-04 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6498 | 1279185077 | 1534885 | 604144 | 16975045 | 0 | 1260071003 | 6412 |
| 2019-04 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5833 | 1077980415 | 1537367 | 429797 | 2975570 | 0 | 1073037681 | 5817 |
| 2019-04 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 5141 | 874190439 | 1140861 | 334001 | 12720886 | 0 | 859994691 | 5066 |
| 2019-05 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9341 | 2022602134 | 2893826 | 730299 | 8439677 | 0 | 2010538332 | 9302 |
| 2019-05 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6726 | 1346338195 | 1764590 | 420471 | 17763185 | 0 | 1326389949 | 6637 |
| 2019-05 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 6963 | 1478887363 | 1953304 | 562298 | 8339205 | 0 | 1468032556 | 6924 |
| 2019-05 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6412 | 1260071003 | 1520231 | 356288 | 21401478 | 0 | 1236793006 | 6305 |
| 2019-05 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5817 | 1073037681 | 1537931 | 503360 | 6519360 | 0 | 1064477030 | 5782 |
| 2019-05 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 5066 | 859994691 | 1128250 | 393652 | 17165692 | 0 | 841307097 | 4964 |
| 2019-06 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9302 | 2010538332 | 2891189 | 790621 | 12286247 | 0 | 1994570275 | 9245 |
| 2019-06 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6637 | 1326389949 | 1747798 | 484409 | 27017408 | 0 | 1297140334 | 6501 |
| 2019-06 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 6924 | 1468032556 | 1949014 | 567852 | 14322832 | 0 | 1451192858 | 6856 |
| 2019-06 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6305 | 1236793006 | 1500330 | 417669 | 35717581 | 0 | 1199157426 | 6124 |
| 2019-06 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5782 | 1064477030 | 1533262 | 421090 | 4559910 | 0 | 1057962768 | 5757 |
| 2019-06 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 4964 | 841307097 | 1109558 | 285794 | 23899901 | 0 | 816011844 | 4825 |
| 2019-07 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9245 | 1994570275 | 2882830 | 672166 | 15972200 | 0 | 1975043079 | 9172 |
| 2019-07 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6501 | 1297140334 | 1718464 | 448978 | 39038387 | 0 | 1255934505 | 6303 |
| 2019-07 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 6856 | 1451192858 | 1936654 | 566666 | 23990078 | 0 | 1424699460 | 6742 |
| 2019-07 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 6124 | 1199157426 | 1462662 | 419313 | 42359359 | 0 | 1154916092 | 5908 |
| 2019-07 | C30-19Q2-3875 | C30 | 2019-06 | 3.875 | 9623 | 2299897000 | 3388218 | 293705 | 480632 | 0 | 2295734445 | 9621 |
| 2019-07 | C30-19Q2-4375 | C30 | 2019-06 | 4.375 | 5936 | 1299984000 | 1751103 | 346946 | 653756 | 0 | 1297232195 | 5933 |
| 2019-07 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5757 | 1057962768 | 1531482 | 261925 | 10562838 | 0 | 1045606523 | 5700 |
| 2019-07 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 4825 | 816011844 | 1081884 | 307213 | 25574679 | 0 | 789048068 | 4674 |
| 2019-08 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9172 | 1975043079 | 2869161 | 629817 | 36637765 | 0 | 1934906336 | 9003 |
| 2019-08 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6303 | 1255934505 | 1672849 | 539909 | 37152620 | 0 | 1216569127 | 6116 |
| 2019-08 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 6742 | 1424699460 | 1911177 | 459174 | 40178345 | 0 | 1382150764 | 6552 |
| 2019-08 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 5908 | 1154916092 | 1416443 | 368652 | 39774184 | 0 | 1113356813 | 5705 |
| 2019-08 | C30-19Q2-3875 | C30 | 2019-06 | 3.875 | 9621 | 2295734445 | 3398013 | 710093 | 2865001 | 0 | 2288761338 | 9609 |
| 2019-08 | C30-19Q2-4375 | C30 | 2019-06 | 4.375 | 5933 | 1297232195 | 1756133 | 429951 | 3712344 | 0 | 1291333767 | 5916 |
| 2019-08 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5700 | 1045606523 | 1521158 | 394353 | 22450558 | 0 | 1021240454 | 5579 |
| 2019-08 | G30-18Q3-4750 | G30 | 2018-08 | 4.75 | 4674 | 789048068 | 1051670 | 196772 | 44257228 | 0 | 743542398 | 4414 |
| 2019-09 | C30-18Q2-4375 | C30 | 2018-04 | 4.375 | 9003 | 1934906336 | 2825206 | 856252 | 23964601 | 0 | 1907260277 | 8889 |
| 2019-09 | C30-18Q2-4875 | C30 | 2018-04 | 4.875 | 6116 | 1216569127 | 1629169 | 348373 | 59087360 | 0 | 1155504225 | 5818 |
| 2019-09 | C30-18Q4-4625 | C30 | 2018-11 | 4.625 | 6552 | 1382150764 | 1863745 | 548437 | 31276126 | 0 | 1348462456 | 6402 |
| 2019-09 | C30-18Q4-5125 | C30 | 2018-11 | 5.125 | 5705 | 1113356813 | 1372989 | 383445 | 31939209 | 0 | 1079661170 | 5539 |
| 2019-09 | C30-19Q2-3875 | C30 | 2019-06 | 3.875 | 9609 | 2288761338 | 3403669 | 816445 | 2643593 | 0 | 2281897631 | 9598 |
| 2019-09 | C30-19Q2-4375 | C30 | 2019-06 | 4.375 | 5916 | 1291333767 | 1756900 | 406415 | 8300979 | 0 | 1280869473 | 5878 |
| 2019-09 | G30-18Q3-4250 | G30 | 2018-08 | 4.25 | 5579 | 1021240454 | 1493144 | 361428 | 19373112 | 0 | 1000012770 | 5472 |

… (2,803 more rows in the original file)
