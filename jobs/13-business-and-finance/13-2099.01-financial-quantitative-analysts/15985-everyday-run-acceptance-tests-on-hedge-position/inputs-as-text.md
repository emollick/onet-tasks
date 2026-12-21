# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HPE\_FRS\_v1.3.docx

[Open the file](inputs/HPE_FRS_v1.3.docx) · Word document, 42 KB

Cuyamaca Home Lending

**Hedge Position Engine (HPE), Release 1.0**

Functional Requirements Specification, version 1.3

| **Document**        | **CM-FRS-2025-031**                                    |
|---------------------|--------------------------------------------------------|
| Author              | Betty Silva, Business Systems Analyst                  |
| Business owner      | Raymond Howell, SVP Secondary Marketing                |
| Development         | Tariq Goldberg, Capital Markets Technology             |
| Quantitative review | Samantha Castillo, Director, Capital Markets Analytics |
| Test coordination   | Danielle Cooper, QA Lead                               |
| Version date        | 18 February 2026 (approved)                            |

##### Revision history

| **Version** | **Date**    | **Change**                                                                                                      |
|-------------|-------------|-----------------------------------------------------------------------------------------------------------------|
| 1.0         | 14 Oct 2025 | First issue for build.                                                                                          |
| 1.1         | 21 Nov 2025 | VA30 confirmed in scope. Month ladder added (FR-16).                                                            |
| 1.2         | 16 Jan 2026 | CR-05 excess servicing in loan price (FR-09). CR-06 limit monitor and scenario page (FR-17, FR-18).             |
| 1.3         | 18 Feb 2026 | CR-07: general ledger export moved to Release 1.1 and removed from this document. Tolerances restated in FR-19. |

#### 1. Purpose and scope

HPE calculates the daily interest rate position of the locked pipeline and closed loan inventory, sets it against open TBA trades, and reports coverage, net DV01, limit status and rate-shock results to the hedge desk. It replaces the desk's position spreadsheet (HedgeBook v14).

In scope: conventional 30-year and 15-year fixed, and FHA and VA 30-year fixed, hedged with UMBS 30, UMBS 15 and GNMA II 30 TBAs.

Out of scope for Release 1.0: ARM and jumbo loans (sold whole loan), specified pool pay-ups, options and futures, mortgage servicing rights, and any general ledger feed.

#### 2. Inputs

| **Input**              | **Content**                                                                                                                                                                                                                                                                                                                                                            |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pipeline file (.csv)   | One record per loan. STATUS is LOCKED, CLOSED, CANCELLED or WITHDRAWN. PURPOSE is PUR (purchase), RTR (rate/term refinance) or COR (cash-out refinance). CLOSED means funded and held in the warehouse. COMMIT_NO is filled when a closed loan has been allocated to a forward sale commitment. MKT_RATE_AT_LOCK is the market rate for that product on the lock date. |
| Trade file (.csv)      | One record per TBA trade. SIDE is BUY or SELL. PAR is always positive. PRICE is in decimal. SETTLE_MONTH is yyyy-mm.                                                                                                                                                                                                                                                   |
| Parameter file (.xlsx) | Control values, product map, pull-through table, TBA prices by settlement month, TBA and loan durations and convexities, settlement calendar and DV01 limits. Names in capitals below refer to this file.                                                                                                                                                              |

#### 3. Functional requirements

##### 3.1 Load and exceptions

##### FR-01 Completeness

Every pipeline record shall appear exactly once, either in Loan_Detail or in Exceptions. Record count and total LOAN_AMT across the two shall equal the pipeline file. A blank LOAN_AMT counts as zero.

##### FR-02 Exception rules

A record that meets any condition below shall go to Exceptions and be left out of every position figure.

| **Code** | **Condition**                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| E01      | STATUS is CANCELLED or WITHDRAWN.                                                                                                                 |
| E02      | STATUS is not CLOSED and LOCK_EXP_DATE is earlier than AS_OF_DATE. A lock that expires on the as-of date is still live and stays in the position. |
| E03      | Product is not TBA-eligible (ELIGIBLE = N in Products).                                                                                           |
| E04      | NOTE_RATE is blank; or LOAN_AMT is blank, zero or negative; or the record is LOCKED and LOCK_EXP_DATE is blank.                                   |
| E05      | STATUS is CLOSED and COMMIT_NO is filled.                                                                                                         |

##### FR-03 Exception precedence

Each exception record shall carry one reason code. Where more than one condition applies, the lowest-numbered code is reported.

##### 3.2 TBA mapping

##### FR-04 Instrument

Each product maps to the INSTRUMENT given in Products: CONV30 to UMBS30, CONV15 to UMBS15, FHA30 and VA30 to GN2_30.

##### FR-05 Coupon and excess

The coupon is the highest half-point coupon that does not exceed the note rate less MIN_SPREAD for the product. MIN_SPREAD covers base servicing and guaranty fee. Excess is whatever is left.

> NET = NOTE_RATE - MIN_SPREAD  
> COUPON = NET rounded down to a multiple of 0.50 (an exact multiple is kept)  
> EXCESS = NET - COUPON

##### FR-06 Delivery date and settlement month

> DELIVERY_DATE = LOCK_EXP_DATE + DELIVERY_LAG_LOCKED (LOCKED)  
> DELIVERY_DATE = AS_OF_DATE + DELIVERY_LAG_CLOSED (CLOSED)

The settlement month is the earliest one whose SETTLEMENT_DATE for the instrument is on or after the delivery date. Lags are in calendar days.

##### 3.3 Pull-through

##### FR-07 Base pull-through

LOCKED loans take BASE_PT from PullThrough by purpose group and stage. RTR and COR both use the REFI group. CLOSED loans have pull-through of 1.00, with no rate adjustment, floor or cap.

##### FR-08 Rate adjustment, floor and cap

Pull-through on LOCKED loans moves with the market rate since lock. It falls when rates have dropped and rises when they have gone up.

> MOVE = CURRENT_MKT_RATE - MKT_RATE_AT_LOCK  
> FINAL_PT = BASE_PT + SLOPE_PER_25BP x (MOVE / 0.25)  
> then held between PT_FLOOR and PT_CAP

MOVE is used as it stands, with no rounding to 25 bp steps. CURRENT_MKT_RATE is by product.

> PT_ADJ_BAL = LOAN_AMT x FINAL_PT

##### 3.4 Loan valuation and risk

##### FR-09 Loan price

> LOAN_PRICE = TBA price + EXCESS x BUYUP_MULT

TBA price is that of the mapped instrument, coupon and settlement month.

##### FR-10 Loan duration and convexity

EFF_DUR and EFF_CONVEX come from Loan_Risk by instrument, with straight-line interpolation on NOTE_RATE between nodes and flat extension beyond the end nodes. Convexity is in raw units: the price change formula is in FR-18.

##### FR-11 Loan DV01 and TBA equivalent

> LOAN_DV01 = PT_ADJ_BAL x LOAN_PRICE/100 x EFF_DUR x 0.0001  
> TBA_EQUIV = LOAN_DV01 / (TBA price/100 x TBA duration x 0.0001)

TBA price and duration are those of the loan's mapped coupon and settlement month. TBA duration and convexity do not vary by month. DV01 is stated as a positive number for a long position.

##### 3.5 TBA trades

##### FR-12 Open position

A trade is open when the settlement date for its instrument and month is after AS_OF_DATE. Earlier or same-day settlements are shown as SETTLED and carry zero position, DV01 and MTM. SIGNED_PAR is positive for BUY and negative for SELL.

##### FR-13 Trade DV01 and mark-to-market

> TRADE_DV01 = SIGNED_PAR x MKT_PRICE/100 x TBA duration x 0.0001  
> MTM = SIGNED_PAR x (MKT_PRICE - PRICE)/100

MKT_PRICE is the TBA price for the instrument, coupon and settlement month.

##### 3.6 Reports

##### FR-14 Position Report

One row for each instrument and coupon that has a loan or an open trade, and a TOTAL row. Columns: gross locked balance, pull-through-adjusted locked balance, closed balance, loan TBA equivalent, hedge par (sum of SIGNED_PAR), net TBA equivalent, coverage, loan DV01, hedge DV01 and net DV01. Net is loan plus hedge. The report shall agree with Loan_Detail and Trade_Detail.

##### FR-15 Coverage ratio

> COVERAGE = -HEDGE_PAR / LOAN_TBA_EQUIV

The same formula applies to every row, and to the TOTAL row using the total hedge par and total loan TBA equivalent.

##### FR-16 Month ladder

Loan TBA equivalent, hedge par and net by instrument and settlement month, for all four loaded months.

##### FR-17 Limit monitor

Net DV01 by instrument and in total against Limits. UTILIZATION is the absolute value of net DV01 divided by the limit. Status is BREACH above 100%, WARNING from 80% (LIMIT_WARNING_PCT) to 100%, and OK below 80%.

##### FR-18 Rate-shock scenarios

For parallel shocks of -50, -25, +25 and +50 bp, HPE shall report the change in value of the locked pipeline, closed loans and TBA hedges, and the net of the three.

> dY = shock in bp / 10,000  
> PCT_CHG = -DURATION x dY + 0.5 x CONVEXITY x dY^2  
> Locked loan = LOAN_AMT x PT(shock) x LOAN_PRICE/100 x PCT_CHG  
> Closed loan = LOAN_AMT x LOAN_PRICE/100 x PCT_CHG  
> TBA trade = SIGNED_PAR x MKT_PRICE/100 x PCT_CHG

PT(shock) is the FR-08 pull-through worked again for each shock, with the shock added to CURRENT_MKT_RATE before MOVE is taken. The floor and cap apply. This carries fallout and extra pull-through into the scenario result.

##### FR-19 Precision and tolerances

All calculation is at full precision. Rounding is for display only. Test comparisons against independently calculated values use these tolerances:

| **Figure**                                           | **Displayed to** | **Tolerance** |
|------------------------------------------------------|------------------|---------------|
| Counts, codes, dates, coupons, BASE_PT, status text  | \-               | Exact         |
| EXCESS                                               | 0.001            | 0.0005        |
| FINAL_PT, LOAN_PRICE, EFF_DUR, COVERAGE, UTILIZATION | 0.0001           | 0.0001        |
| EFF_CONVEX                                           | 0.01             | 0.01          |
| Loan-level PT_ADJ_BAL and TBA_EQUIV                  | \$1              | \$1           |
| Loan- and trade-level DV01 and MTM                   | \$0.01           | \$0.01        |
| Reported balances and par (position, ladder)         | \$1              | \$5           |
| Reported DV01 (position, limits)                     | \$0.01           | \$1           |
| Scenario results                                     | \$1              | \$10          |

#### 4. Non-functional requirements

##### NF-01 Run log

Each run shall record: run ID, engine version, user ID, start and end time, pipeline and trade file names with record counts, parameter file name, PARAMETER_SET_VERSION from the Control tab, as-of date and completion status. Model Risk relies on this record to reproduce a run.

##### NF-02 Run time

A pipeline of 10,000 records shall complete in no more than 5 minutes.

##### NF-03 Time zone

All times shown in reports and logs shall be San Diego local time.

#### Appendix A. Worked example

Illustrative loan, not in the UAT pack, valued with the 27 February 2026 parameters. CONV30, PUR, stage APR, note rate 6.375, \$400,000, market rate at lock 6.250, lock expires 20 March 2026.

| **Step**                                | **Result**                                             |
|-----------------------------------------|--------------------------------------------------------|
| Net, coupon, excess (FR-05)             | 6.375 - 0.625 = 5.750; coupon 5.5; excess 0.250        |
| Delivery, settlement month (FR-06)      | 30 March 2026; UMBS30 March settles 12 March, so April |
| Pull-through (FR-07, FR-08)             | 0.83 + 0.04 x (6.125 - 6.250)/0.25 = 0.8100            |
| PT_ADJ_BAL                              | \$324,000                                              |
| Loan price (FR-09)                      | 101.015625 + 0.250 x 4.00 = 102.0156                   |
| Duration, convexity (FR-10)             | 3.6650; -232.75                                        |
| Loan DV01 (FR-11)                       | \$121.14                                               |
| TBA equivalent (FR-11)                  | \$278,240                                              |
| +50 bp: PT(shock), value change (FR-18) | 0.83 + 0.04 x (6.625 - 6.250)/0.25 = 0.8900; -\$7,712  |

## HPE\_RC2\_output\_20260227.xlsx

[Open the file](inputs/HPE_RC2_output_20260227.xlsx) · Excel workbook, 48 KB

**Sheet: Run\_Log**

| RUN\_ID | RUN\_TYPE | ENGINE\_VERSION | USER\_ID | AS\_OF\_DATE | START\_TIME | END\_TIME | PIPELINE\_FILE | PIPELINE\_RECORDS | TRADE\_FILE | TRADE\_RECORDS | PARAMETER\_FILE | COMPLETION\_STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-000214 | UAT FULL | HPE 1.0.0-rc2 | svc\_hpe\_uat | 2026-02-27 | 2026-03-05 14:07:12 PST | 2026-03-05 14:07:31 PST | UAT\_pipeline\_20260227.csv | 342 | UAT\_tba\_trades\_20260227.csv | 55 | UAT\_market\_params\_20260227.xlsx | COMPLETED |
| R-000216 | VOLUME | HPE 1.0.0-rc2 | svc\_hpe\_uat | 2026-02-27 | 2026-03-05 15:22:05 PST | 2026-03-05 15:25:46 PST | VOL\_pipeline\_10000.csv | 10000 | VOL\_tba\_trades\_600.csv | 600 | UAT\_market\_params\_20260227.xlsx | COMPLETED |

**Sheet: Loan\_Detail**

| LOAN\_ID | STATUS | PRODUCT | PURPOSE | STAGE | NOTE\_RATE | LOAN\_AMT | INSTRUMENT | COUPON | EXCESS | DELIVERY\_DATE | SETTLE\_MONTH | BASE\_PT | FINAL\_PT | PT\_ADJ\_BAL | LOAN\_PRICE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26010426 | LOCKED | CONV30 | PUR | SUB | 5.875 | 569900 | UMBS30 | 5 | 0.25 | 2026-05-02 | 2026-05 | 0.71 | 0.6972 | 397334 | 100.344 |
| 26010482 | LOCKED | FHA30 | PUR | DOC | 6.125 | 468100 | GN2\_30 | 5.5 | 0.375 | 2026-03-19 | 2026-03 | 0.97 | 0.9508 | 445069 | 102.359 |
| 26010552 | LOCKED | CONV30 | PUR | APR | 6.5 | 510650 | UMBS30 | 5.5 | 0.375 | 2026-03-19 | 2026-04 | 0.83 | 0.8252 | 421388 | 102.516 |
| 26010592 | LOCKED | FHA30 | PUR | APR | 5.75 | 467750 | GN2\_30 | 5.5 | 0 | 2026-03-14 | 2026-03 | 0.83 | 0.8276 | 387110 | 101.047 |
| 26010603 | LOCKED | VA30 | PUR | SUB | 6.375 | 640200 | GN2\_30 | 6 | 0.125 | 2026-03-13 | 2026-03 | 0.71 | 0.7068 | 452493 | 102.391 |
| 26010646 | LOCKED | CONV30 | PUR | SUB | 6.125 | 592450 | UMBS30 | 5.5 | 0 | 2026-03-12 | 2026-03 | 0.71 | 0.7068 | 418744 | 101.172 |
| 26010718 | LOCKED | FHA30 | PUR | APP | 6.25 | 251250 | GN2\_30 | 6 | 0 | 2026-04-13 | 2026-04 | 0.62 | 0.6056 | 152157 | 101.766 |
| 26010782 | CLOSED | CONV30 | PUR | FND | 6.375 | 485800 | UMBS30 | 5.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 485800 | 102.172 |
| 26010805 | LOCKED | VA30 | PUR | SUB | 6.5 | 720350 | GN2\_30 | 6 | 0.25 | 2026-04-19 | 2026-04 | 0.71 | 0.6924 | 498770 | 102.641 |
| 26010895 | LOCKED | FHA30 | PUR | APR | 5.375 | 379200 | GN2\_30 | 5 | 0.125 | 2026-03-26 | 2026-04 | 0.83 | 0.8252 | 312916 | 100.062 |
| 26010964 | CLOSED | CONV15 | PUR | FND | 5.375 | 233750 | UMBS15 | 4.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 233750 | 101 |
| 26011005 | LOCKED | CONV30 | COR | SUB | 6 | 792500 | UMBS30 | 5 | 0.375 | 2026-04-10 | 2026-04 | 0.56 | 0.5168 | 409564 | 100.969 |
| 26011014 | LOCKED | FHA30 | PUR | SUB | 6 | 334600 | GN2\_30 | 5.5 | 0.25 | 2026-05-21 | 2026-06 | 0.71 | 0.7068 | 236495 | 101.547 |
| 26011148 | LOCKED | FHA30 | PUR | DOC | 6.25 | 287950 | GN2\_30 | 6 | 0 | 2026-03-19 | 2026-03 | 0.97 | 0.938 | 270097 | 101.953 |
| 26011177 | LOCKED | CONV30 | PUR | APR | 6.625 | 590650 | UMBS30 | 6 | 0 | 2026-03-14 | 2026-04 | 0.83 | 0.8116 | 479372 | 102.234 |
| 26011260 | LOCKED | CONV30 | PUR | SUB | 6.75 | 465250 | UMBS30 | 6 | 0.125 | 2026-04-20 | 2026-05 | 0.71 | 0.702 | 326606 | 102.547 |
| 26011312 | LOCKED | CONV30 | PUR | DOC | 6.875 | 526100 | UMBS30 | 6 | 0.25 | 2026-03-15 | 2026-04 | 0.97 | 0.9516 | 500637 | 103.234 |
| 26011336 | LOCKED | FHA30 | PUR | APP | 5.875 | 452350 | GN2\_30 | 5.5 | 0.125 | 2026-04-26 | 2026-05 | 0.62 | 0.6024 | 272496 | 101.234 |
| 26011374 | LOCKED | CONV30 | PUR | DOC | 6.75 | 671000 | UMBS30 | 6 | 0.125 | 2026-03-15 | 2026-04 | 0.97 | 0.9564 | 641744 | 102.734 |
| 26011420 | LOCKED | FHA30 | PUR | SUB | 6 | 431000 | GN2\_30 | 5.5 | 0.25 | 2026-04-13 | 2026-04 | 0.71 | 0.6956 | 299804 | 101.797 |
| 26011425 | LOCKED | CONV15 | COR | CTC | 5.625 | 230000 | UMBS15 | 5 | 0 | 2026-04-02 | 2026-04 | 0.86 | 0.8168 | 187864 | 101.141 |
| 26011452 | CLOSED | VA30 | PUR | FND | 5.375 | 521400 | GN2\_30 | 5 | 0.125 | 2026-03-04 | 2026-03 | 1 | 1 | 521400 | 100.156 |
| 26011505 | LOCKED | CONV15 | RTR | APR | 5.5 | 261500 | UMBS15 | 4.5 | 0.375 | 2026-04-05 | 2026-04 | 0.7 | 0.688 | 179912 | 101.25 |
| 26011549 | CLOSED | CONV30 | PUR | FND | 6.25 | 547350 | UMBS30 | 5.5 | 0.125 | 2026-03-04 | 2026-03 | 1 | 1 | 547350 | 101.672 |
| 26011596 | LOCKED | CONV30 | PUR | APR | 6 | 275150 | UMBS30 | 5 | 0.375 | 2026-03-26 | 2026-04 | 0.83 | 0.814 | 223972 | 100.969 |
| 26011642 | LOCKED | CONV30 | PUR | APR | 6.125 | 549100 | UMBS30 | 5.5 | 0 | 2026-03-29 | 2026-04 | 0.83 | 0.8164 | 448285 | 101.016 |
| 26011693 | LOCKED | CONV15 | RTR | APR | 5.5 | 198000 | UMBS15 | 4.5 | 0.375 | 2026-04-06 | 2026-04 | 0.7 | 0.688 | 136224 | 101.25 |
| 26011698 | LOCKED | CONV30 | PUR | SUB | 6.5 | 659050 | UMBS30 | 5.5 | 0.375 | 2026-04-02 | 2026-04 | 0.71 | 0.6956 | 458435 | 102.516 |
| 26011752 | LOCKED | CONV30 | PUR | SUB | 6.25 | 577550 | UMBS30 | 5.5 | 0.125 | 2026-03-20 | 2026-04 | 0.71 | 0.706 | 407750 | 101.516 |
| 26011773 | LOCKED | VA30 | PUR | APP | 6 | 749800 | GN2\_30 | 5.5 | 0.25 | 2026-04-09 | 2026-04 | 0.62 | 0.612 | 458878 | 101.797 |
| 26011801 | LOCKED | CONV30 | RTR | CTC | 6.125 | 421000 | UMBS30 | 5.5 | 0 | 2026-03-13 | 2026-04 | 0.86 | 0.824 | 346904 | 101.016 |
| 26011834 | LOCKED | CONV30 | PUR | APR | 5.875 | 664450 | UMBS30 | 5 | 0.25 | 2026-03-19 | 2026-04 | 0.83 | 0.814 | 540862 | 100.469 |
| 26011864 | LOCKED | VA30 | PUR | SUB | 6.5 | 684350 | GN2\_30 | 6 | 0.25 | 2026-04-17 | 2026-04 | 0.71 | 0.702 | 480414 | 102.641 |
| 26011893 | CLOSED | CONV15 | RTR | FND | 5.5 | 421000 | UMBS15 | 4.5 | 0.375 | 2026-03-04 | 2026-03 | 1 | 1 | 421000 | 101.406 |
| 26011996 | CLOSED | VA30 | PUR | FND | 6 | 516200 | GN2\_30 | 5.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 516200 | 101.922 |
| 26012020 | LOCKED | CONV30 | RTR | SUB | 6.5 | 704000 | UMBS30 | 5.5 | 0.375 | 2026-03-21 | 2026-04 | 0.56 | 0.5144 | 362138 | 102.516 |
| 26012070 | LOCKED | CONV30 | RTR | APR | 6.75 | 348500 | UMBS30 | 6 | 0.125 | 2026-04-30 | 2026-05 | 0.7 | 0.676 | 235586 | 102.547 |
| 26012131 | LOCKED | CONV30 | PUR | CTC | 6.75 | 616500 | UMBS30 | 6 | 0.125 | 2026-03-12 | 2026-03 | 0.93 | 0.9188 | 566440 | 102.922 |
| 26012158 | CLOSED | CONV30 | PUR | FND | 6.5 | 484550 | UMBS30 | 5.5 | 0.375 | 2026-03-04 | 2026-03 | 1 | 1 | 484550 | 102.672 |
| 26012201 | LOCKED | CONV30 | RTR | APP | 6.75 | 712500 | UMBS30 | 6 | 0.125 | 2026-03-27 | 2026-04 | 0.45 | 0.414 | 294975 | 102.734 |
| 26012241 | LOCKED | CONV15 | PUR | APR | 5.875 | 455000 | UMBS15 | 5 | 0.25 | 2026-03-19 | 2026-04 | 0.83 | 0.8164 | 371462 | 101.953 |
| 26012297 | LOCKED | CONV30 | PUR | CTC | 6.625 | 474650 | UMBS30 | 6 | 0 | 2026-04-02 | 2026-04 | 0.93 | 0.9156 | 434590 | 102.234 |
| 26012305 | LOCKED | CONV30 | PUR | SUB | 6.75 | 481200 | UMBS30 | 6 | 0.125 | 2026-04-16 | 2026-05 | 0.71 | 0.7004 | 337032 | 102.547 |
| 26012326 | LOCKED | CONV15 | PUR | CTC | 6.125 | 292600 | UMBS15 | 5.5 | 0 | 2026-04-02 | 2026-04 | 0.93 | 0.9116 | 266734 | 101.938 |
| 26012412 | LOCKED | CONV30 | PUR | SUB | 6 | 466750 | UMBS30 | 5 | 0.375 | 2026-03-29 | 2026-04 | 0.71 | 0.6972 | 325418 | 100.969 |
| 26012504 | LOCKED | CONV30 | PUR | APR | 6.5 | 692150 | UMBS30 | 5.5 | 0.375 | 2026-03-19 | 2026-04 | 0.83 | 0.8164 | 565071 | 102.516 |
| 26012527 | LOCKED | CONV30 | PUR | APR | 5.625 | 758550 | UMBS30 | 5 | 0 | 2026-04-05 | 2026-04 | 0.83 | 0.826 | 626562 | 99.4688 |
| 26012577 | LOCKED | FHA30 | RTR | SUB | 6.5 | 370000 | GN2\_30 | 6 | 0.25 | 2026-03-26 | 2026-04 | 0.56 | 0.5216 | 192992 | 102.641 |
| 26012589 | LOCKED | VA30 | PUR | SUB | 5.875 | 500000 | GN2\_30 | 5.5 | 0.125 | 2026-04-04 | 2026-04 | 0.71 | 0.7004 | 350200 | 101.359 |
| 26012595 | LOCKED | CONV30 | PUR | APR | 6.125 | 236000 | UMBS30 | 5.5 | 0 | 2026-04-17 | 2026-05 | 0.83 | 0.818 | 193048 | 100.859 |
| 26012604 | CLOSED | CONV30 | RTR | FND | 6.625 | 537500 | UMBS30 | 6 | 0 | 2026-03-04 | 2026-03 | 1 | 1 | 537500 | 102.422 |
| 26012635 | LOCKED | CONV30 | PUR | APP | 6 | 648450 | UMBS30 | 5 | 0.375 | 2026-03-23 | 2026-04 | 0.62 | 0.616 | 399445 | 100.969 |
| 26012659 | LOCKED | CONV15 | RTR | CTC | 6.125 | 250000 | UMBS15 | 5.5 | 0 | 2026-03-21 | 2026-04 | 0.86 | 0.8168 | 204200 | 101.938 |
| 26012720 | CLOSED | CONV30 | PUR | FND | 6.375 | 557550 | UMBS30 | 5.5 | 0.25 | 2026-03-04 | 2026-03 | 1 | 1 | 557550 | 102.172 |
| 26012730 | LOCKED | FHA30 | PUR | APR | 6.375 | 281200 | GN2\_30 | 6 | 0.125 | 2026-03-27 | 2026-04 | 0.83 | 0.8228 | 231371 | 102.203 |
| 26012737 | LOCKED | FHA30 | PUR | APP | 6.625 | 421700 | GN2\_30 | 6 | 0.375 | 2026-04-09 | 2026-04 | 0.62 | 0.604 | 254707 | 103.078 |
| 26012779 | LOCKED | FHA30 | RTR | SUB | 6.25 | 385500 | GN2\_30 | 6 | 0 | 2026-04-04 | 2026-04 | 0.56 | 0.5528 | 213104 | 101.766 |
| 26012840 | LOCKED | CONV30 | RTR | CTC | 6 | 477500 | UMBS30 | 5 | 0.375 | 2026-03-19 | 2026-04 | 0.86 | 0.8024 | 383146 | 100.969 |
| 26012865 | LOCKED | CONV15 | COR | SUB | 5.875 | 353500 | UMBS15 | 5 | 0.25 | 2026-04-12 | 2026-04 | 0.56 | 0.512 | 180992 | 101.953 |

… (195 more rows and more columns in the original file)

**Sheet: Exceptions**

| LOAN\_ID | STATUS | PRODUCT | NOTE\_RATE | LOAN\_AMT | LOCK\_EXP\_DATE | COMMIT\_NO | REASON\_CODE | REASON |
|---|---|---|---|---|---|---|---|---|
| 26010504 | LOCKED | FHA30 | 6.5 | 401000 | 2026-02-26 |   | E02 | Lock expired |
| 26010661 | CLOSED | ARM5/6 | 6.25 | 613900 | 2026-02-23 |   | E03 | Product not TBA-eligible |
| 26010772 | LOCKED | FHA30 | 6.25 | 684250 |   |   | E04 | Missing or invalid field |
| 26010845 | LOCKED | JUMBO30 | 7 | 1425000 | 2026-04-27 |   | E03 | Product not TBA-eligible |
| 26010866 | LOCKED | JUMBO30 | 7 | 1110000 | 2026-03-05 |   | E03 | Product not TBA-eligible |
| 26010874 | CANCELLED | JUMBO30 | 6.625 | 1110000 | 2026-04-06 |   | E03 | Product not TBA-eligible |
| 26010930 | LOCKED | ARM7/6 | 5.875 | 403500 | 2026-03-02 |   | E03 | Product not TBA-eligible |
| 26010977 | LOCKED | ARM7/6 | 6.625 | 395200 | 2026-03-06 |   | E03 | Product not TBA-eligible |
| 26011071 | LOCKED | CONV30 | 6.25 | 545000 | 2026-02-26 |   | E02 | Lock expired |
| 26011128 | WITHDRAWN | VA30 | 6.625 | 705500 | 2026-03-19 |   | E01 | Cancelled or withdrawn |
| 26011211 | CLOSED | JUMBO30 | 6.75 | 1110000 | 2026-02-23 |   | E03 | Product not TBA-eligible |
| 26011405 | WITHDRAWN | CONV30 | 6.5 | 649100 | 2026-03-16 |   | E01 | Cancelled or withdrawn |
| 26011901 | LOCKED | JUMBO30 | 6.875 | 1228800 | 2026-03-09 |   | E03 | Product not TBA-eligible |
| 26011948 | CANCELLED | CONV30 | 6.375 | 359500 | 2026-04-03 |   | E01 | Cancelled or withdrawn |
| 26012237 | LOCKED | ARM5/6 | 6.125 | 508000 | 2026-03-16 |   | E03 | Product not TBA-eligible |
| 26012353 | CLOSED | ARM7/6 | 6.375 | 470500 | 2026-02-25 | FC26-0124 | E05 | Allocated to forward commitment |
| 26012448 | CANCELLED | FHA30 | 6.375 | 256500 | 2026-03-12 |   | E01 | Cancelled or withdrawn |
| 26012775 | CLOSED | CONV30 | 6.125 | 510400 | 2026-03-03 | FC26-0124 | E05 | Allocated to forward commitment |
| 26013054 | LOCKED | JUMBO30 | 6.625 | 1110000 | 2026-04-03 |   | E03 | Product not TBA-eligible |
| 26013314 | CLOSED | VA30 | 6 | 613000 | 2026-03-03 | FC26-0130 | E05 | Allocated to forward commitment |
| 26013604 | LOCKED | ARM7/6 | 5.875 | 787050 | 2026-03-27 |   | E03 | Product not TBA-eligible |
| 26013799 | CLOSED | VA30 | 6 | 436750 | 2026-02-23 | FC26-0117 | E05 | Allocated to forward commitment |
| 26013841 | CLOSED | JUMBO30 | 6.875 | 1233750 | 2026-02-18 |   | E03 | Product not TBA-eligible |
| 26013906 | LOCKED | ARM7/6 | 5.75 | 648750 | 2026-04-27 |   | E03 | Product not TBA-eligible |
| 26014187 | CLOSED | FHA30 | 5.875 | 290450 | 2026-02-19 | FC26-0130 | E05 | Allocated to forward commitment |
| 26014209 | WITHDRAWN | CONV30 | 6.625 | 352400 | 2026-03-16 |   | E01 | Cancelled or withdrawn |
| 26014270 | CLOSED | CONV30 | 6.5 | 444000 | 2026-02-25 | FC26-0124 | E05 | Allocated to forward commitment |
| 26014376 | WITHDRAWN | FHA30 | 6.125 | 451200 | 2026-03-19 |   | E01 | Cancelled or withdrawn |
| 26014427 | LOCKED | ARM5/6 | 6 | 600250 | 2026-03-24 |   | E03 | Product not TBA-eligible |
| 26014453 | LOCKED | JUMBO30 | 6.25 | 1110000 | 2026-05-04 |   | E03 | Product not TBA-eligible |
| 26014555 | LOCKED | JUMBO30 | 7 | 2016050 | 2026-03-18 |   | E03 | Product not TBA-eligible |
| 26014666 | CLOSED | VA30 | 5.875 | 668300 | 2026-02-17 | FC26-0121 | E05 | Allocated to forward commitment |
| 26014685 | CLOSED | CONV30 | 6.375 | 613500 | 2026-02-25 | FC26-0117 | E05 | Allocated to forward commitment |
| 26015230 | LOCKED | ARM5/6 | 6.5 | 828500 | 2026-03-09 |   | E03 | Product not TBA-eligible |
| 26015592 | LOCKED | CONV15 | 5.5 | 381500 | 2026-02-24 |   | E02 | Lock expired |
| 26015849 | LOCKED | JUMBO30 | 5.875 | 1318000 | 2026-04-13 |   | E03 | Product not TBA-eligible |
| 26016078 | CLOSED | CONV30 | 6.625 | 439900 | 2026-02-23 | FC26-0124 | E05 | Allocated to forward commitment |
| 26016169 | WITHDRAWN | FHA30 | 6.5 | 424500 | 2026-03-27 |   | E01 | Cancelled or withdrawn |
| 26016243 | CLOSED | CONV30 | 6.625 | 375050 | 2026-02-25 | FC26-0130 | E05 | Allocated to forward commitment |
| 26016434 | CANCELLED | CONV30 | 6 | 377100 | 2026-03-23 |   | E01 | Cancelled or withdrawn |
| 26016573 | CLOSED | CONV30 | 6 | 471800 | 2026-03-04 | FC26-0124 | E05 | Allocated to forward commitment |
| 26016634 | CANCELLED | CONV30 | 5.875 | 405650 | 2026-04-02 |   | E01 | Cancelled or withdrawn |
| 26016703 | LOCKED | ARM5/6 | 6.375 | 453750 | 2026-04-20 |   | E03 | Product not TBA-eligible |
| 26016742 | CLOSED | ARM7/6 | 6.375 | 576500 | 2026-03-09 |   | E03 | Product not TBA-eligible |
| 26016965 | CLOSED | CONV30 | 6 | 519000 | 2026-03-03 | FC26-0130 | E05 | Allocated to forward commitment |
| 26017108 | CANCELLED | ARM7/6 | 5.875 | 725300 | 2026-04-06 |   | E03 | Product not TBA-eligible |
| 26017183 | CLOSED | VA30 | 5.75 | 846200 | 2026-03-03 | FC26-0117 | E05 | Allocated to forward commitment |
| 26017216 | WITHDRAWN | CONV15 | 5.375 | 155000 | 2026-03-19 |   | E01 | Cancelled or withdrawn |
| 26017319 | LOCKED | JUMBO30 | 6.375 | 1561350 | 2026-04-01 |   | E03 | Product not TBA-eligible |
| 26017390 | LOCKED | ARM7/6 | 5.75 | 746800 | 2026-03-05 |   | E03 | Product not TBA-eligible |
| 26017441 | CLOSED | VA30 | 6 | 477500 | 2026-03-02 | FC26-0130 | E05 | Allocated to forward commitment |
| 26017567 | CANCELLED | FHA30 | 6 | 455000 | 2026-03-25 |   | E01 | Cancelled or withdrawn |
| 26017733 | LOCKED | ARM5/6 | 5.75 | 638850 | 2026-03-13 |   | E03 | Product not TBA-eligible |
| 26017797 | CLOSED | CONV30 | 6.375 | 688600 | 2026-03-09 | FC26-0117 | E05 | Allocated to forward commitment |
| 26017981 | CANCELLED | ARM7/6 | 6.5 | 343200 | 2026-03-09 |   | E03 | Product not TBA-eligible |
| 26018194 | CLOSED | ARM7/6 | 6.5 | 668550 | 2026-02-17 |   | E03 | Product not TBA-eligible |
| 26018292 | CANCELLED | CONV30 | 6.375 | 538450 | 2026-03-12 |   | E01 | Cancelled or withdrawn |
| 26018348 | LOCKED | ARM7/6 | 5.875 | 542400 | 2026-04-06 |   | E03 | Product not TBA-eligible |
| 26018360 | CLOSED | CONV30 | 6.75 | 374400 | 2026-02-26 | FC26-0121 | E05 | Allocated to forward commitment |

… (29 more rows in the original file)

**Sheet: Trade\_Detail**

| TRADE\_ID | TRADE\_DATE | SIDE | INSTRUMENT | COUPON | SETTLE\_MONTH | PAR | TRADE\_PRICE | POSITION\_STATUS | SIGNED\_PAR | MKT\_PRICE | TRADE\_DV01 | MTM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T26-08844 | 2026-01-08 | SELL | UMBS30 | 5.5 | 2026-02 | 4000000 | 101.062 | SETTLED | 0 |   | 0 | 0 |
| T26-08845 | 2026-01-12 | SELL | UMBS30 | 6 | 2026-02 | 2000000 | 102.336 | SETTLED | 0 |   | 0 | 0 |
| T26-08848 | 2026-01-14 | SELL | UMBS30 | 6 | 2026-03 | 1000000 | 102.164 | OPEN | -1000000 | 102.422 | -313.41 | -2578.12 |
| T26-08849 | 2026-01-15 | SELL | UMBS15 | 5 | 2026-02 | 1500000 | 101.031 | SETTLED | 0 |   | 0 | 0 |
| T26-08850 | 2026-01-16 | SELL | GN2\_30 | 6 | 2026-03 | 2500000 | 101.82 | OPEN | -2500000 | 101.953 | -723.87 | -3320.31 |
| T26-08851 | 2026-01-16 | SELL | GN2\_30 | 6 | 2026-03 | 1000000 | 101.984 | OPEN | -1000000 | 101.953 | -289.55 | 312.5 |
| T26-08855 | 2026-01-16 | SELL | GN2\_30 | 6 | 2026-04 | 500000 | 101.398 | OPEN | -500000 | 101.766 | -144.51 | -1835.94 |
| T26-08856 | 2026-01-16 | SELL | GN2\_30 | 5 | 2026-04 | 1250000 | 99.2422 | OPEN | -1250000 | 99.625 | -648.81 | -4785.16 |
| T26-08859 | 2026-01-16 | SELL | UMBS30 | 5 | 2026-04 | 2000000 | 99.0234 | OPEN | -2000000 | 99.4688 | -1090.18 | -8906.25 |
| T26-08863 | 2026-01-16 | SELL | UMBS30 | 6 | 2026-04 | 2750000 | 101.969 | OPEN | -2750000 | 102.234 | -860.3 | -7304.69 |
| T26-08868 | 2026-01-16 | SELL | GN2\_30 | 5.5 | 2026-04 | 1000000 | 100.68 | OPEN | -1000000 | 100.922 | -405.71 | -2421.88 |
| T26-08870 | 2026-01-16 | SELL | UMBS30 | 5.5 | 2026-05 | 500000 | 100.617 | OPEN | -500000 | 100.859 | -217.35 | -1210.94 |
| T26-08871 | 2026-01-16 | SELL | GN2\_30 | 5.5 | 2026-02 | 2000000 | 100.562 | SETTLED | 0 |   | 0 | 0 |
| T26-08875 | 2026-01-20 | SELL | UMBS30 | 6 | 2026-05 | 1000000 | 101.875 | OPEN | -1000000 | 102.047 | -312.26 | -1718.75 |
| T26-08877 | 2026-01-22 | SELL | UMBS30 | 5.5 | 2026-04 | 2000000 | 100.641 | OPEN | -2000000 | 101.016 | -870.75 | -7500 |
| T26-08879 | 2026-01-22 | SELL | UMBS30 | 6 | 2026-04 | 2500000 | 101.758 | OPEN | -2500000 | 102.234 | -782.09 | -11914.1 |
| T26-08884 | 2026-01-23 | SELL | GN2\_30 | 5.5 | 2026-03 | 500000 | 100.82 | OPEN | -500000 | 101.047 | -203.1 | -1132.81 |
| T26-08886 | 2026-01-23 | SELL | UMBS30 | 5.5 | 2026-05 | 1500000 | 100.57 | OPEN | -1500000 | 100.859 | -652.06 | -4335.94 |
| T26-08889 | 2026-01-23 | SELL | GN2\_30 | 6 | 2026-05 | 500000 | 101.164 | OPEN | -500000 | 101.578 | -144.24 | -2070.31 |
| T26-08890 | 2026-01-27 | SELL | UMBS15 | 5 | 2026-03 | 1750000 | 101.195 | OPEN | -1750000 | 101.328 | -519.56 | -2324.22 |
| T26-08894 | 2026-01-28 | SELL | UMBS30 | 5 | 2026-04 | 2000000 | 99.3047 | OPEN | -2000000 | 99.4688 | -1090.18 | -3281.25 |
| T26-08899 | 2026-01-28 | SELL | UMBS15 | 4.5 | 2026-04 | 500000 | 99.8359 | OPEN | -500000 | 100.031 | -176.06 | -976.56 |
| T26-08900 | 2026-01-29 | SELL | UMBS30 | 5.5 | 2026-04 | 1500000 | 100.594 | OPEN | -1500000 | 101.016 | -653.07 | -6328.12 |
| T26-08903 | 2026-01-29 | SELL | UMBS30 | 5.5 | 2026-03 | 4250000 | 101.125 | OPEN | -4250000 | 101.172 | -1853.22 | -1992.19 |
| T26-08906 | 2026-01-29 | SELL | GN2\_30 | 5.5 | 2026-04 | 4250000 | 100.594 | OPEN | -4250000 | 100.922 | -1724.25 | -13945.3 |
| T26-08910 | 2026-01-30 | SELL | GN2\_30 | 6 | 2026-03 | 1000000 | 101.766 | OPEN | -1000000 | 101.953 | -289.55 | -1875 |
| T26-08911 | 2026-01-30 | SELL | UMBS30 | 5 | 2026-04 | 2500000 | 99.1875 | OPEN | -2500000 | 99.4688 | -1362.72 | -7031.25 |
| T26-08916 | 2026-02-04 | SELL | UMBS30 | 5.5 | 2026-04 | 3500000 | 100.805 | OPEN | -3500000 | 101.016 | -1523.82 | -7382.81 |
| T26-08917 | 2026-02-05 | SELL | GN2\_30 | 5 | 2026-03 | 750000 | 99.4766 | OPEN | -750000 | 99.7188 | -389.65 | -1816.41 |
| T26-08920 | 2026-02-05 | BUY | UMBS30 | 5.5 | 2026-02 | 4000000 | 101.195 | SETTLED | 0 |   | 0 | 0 |
| T26-08925 | 2026-02-06 | SELL | UMBS30 | 5.5 | 2026-04 | 3000000 | 100.969 | OPEN | -3000000 | 101.016 | -1306.13 | -1406.25 |
| T26-08929 | 2026-02-06 | SELL | UMBS30 | 6 | 2026-05 | 1250000 | 101.93 | OPEN | -1250000 | 102.047 | -390.33 | -1464.84 |
| T26-08934 | 2026-02-09 | SELL | UMBS15 | 5 | 2026-04 | 1750000 | 101.172 | OPEN | -1750000 | 101.141 | -518.6 | 546.88 |
| T26-08936 | 2026-02-09 | SELL | UMBS30 | 6 | 2026-03 | 5000000 | 102.352 | OPEN | -5000000 | 102.422 | -1567.05 | -3515.62 |
| T26-08941 | 2026-02-10 | SELL | UMBS30 | 5 | 2026-05 | 1000000 | 99.0234 | OPEN | -1000000 | 99.3438 | -544.4 | -3203.12 |
| T26-08943 | 2026-02-11 | SELL | GN2\_30 | 6 | 2026-04 | 1000000 | 101.828 | OPEN | -1000000 | 101.766 | -289.01 | 625 |
| T26-08948 | 2026-02-13 | SELL | UMBS30 | 5 | 2026-03 | 1250000 | 99.4141 | OPEN | -1250000 | 99.5938 | -682.22 | -2246.09 |
| T26-08953 | 2026-02-13 | SELL | UMBS15 | 5 | 2026-05 | 500000 | 100.688 | OPEN | -500000 | 100.953 | -147.9 | -1328.12 |
| T26-08956 | 2026-02-18 | SELL | GN2\_30 | 6 | 2026-04 | 4000000 | 101.695 | OPEN | -4000000 | 101.766 | -1156.06 | -2812.5 |
| T26-08961 | 2026-02-19 | SELL | UMBS30 | 5.5 | 2026-03 | 4000000 | 101.195 | OPEN | -4000000 | 101.172 | -1744.2 | 937.5 |
| T26-08962 | 2026-02-19 | BUY | UMBS30 | 5.5 | 2026-03 | 3000000 | 101.125 | OPEN | 3000000 | 101.172 | 1308.15 | -1406.25 |
| T26-08965 | 2026-02-19 | SELL | UMBS30 | 5.5 | 2026-04 | 3000000 | 100.836 | OPEN | -3000000 | 101.016 | -1306.13 | -5390.62 |
| T26-08970 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-04 | 1000000 | 101.117 | OPEN | -1000000 | 101.016 | -435.38 | 1015.62 |
| T26-08973 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-04 | 2000000 | 100.984 | OPEN | -2000000 | 101.016 | -870.75 | -625 |
| T26-08977 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-03 | 1500000 | 101.023 | OPEN | -1500000 | 101.172 | -654.08 | -2226.56 |
| T26-08982 | 2026-02-20 | SELL | GN2\_30 | 5.5 | 2026-05 | 2000000 | 100.453 | OPEN | -2000000 | 100.797 | -810.41 | -6875 |
| T26-08984 | 2026-02-20 | SELL | GN2\_30 | 5 | 2026-05 | 750000 | 99.6328 | OPEN | -750000 | 99.5312 | -388.92 | 761.72 |
| T26-08989 | 2026-02-20 | BUY | GN2\_30 | 5 | 2026-03 | 1000000 | 99.7969 | OPEN | 1000000 | 99.7188 | 519.53 | 781.25 |
| T26-08991 | 2026-02-24 | SELL | GN2\_30 | 5.5 | 2026-04 | 1500000 | 100.766 | OPEN | -1500000 | 100.922 | -608.56 | -2343.75 |
| T26-08992 | 2026-02-24 | BUY | GN2\_30 | 5.5 | 2026-04 | 1500000 | 100.781 | OPEN | 1500000 | 100.922 | 608.56 | -2109.38 |
| T26-08994 | 2026-02-25 | SELL | GN2\_30 | 6 | 2026-04 | 1500000 | 101.812 | OPEN | -1500000 | 101.766 | -433.52 | 703.12 |
| T26-08996 | 2026-02-25 | SELL | UMBS15 | 4.5 | 2026-03 | 1000000 | 100.164 | OPEN | -1000000 | 100.188 | -352.66 | -234.38 |
| T26-08997 | 2026-02-25 | BUY | UMBS15 | 5 | 2026-04 | 1000000 | 101.062 | OPEN | 1000000 | 101.141 | 296.34 | -781.25 |
| T26-08998 | 2026-02-26 | BUY | UMBS30 | 6 | 2026-04 | 1000000 | 102.281 | OPEN | 1000000 | 102.234 | 312.84 | 468.75 |
| T26-09002 | 2026-02-27 | SELL | GN2\_30 | 5.5 | 2026-03 | 3000000 | 100.906 | OPEN | -3000000 | 101.047 | -1218.63 | -4218.75 |

**Sheet: Position\_Report**

| Hedge Position Report |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 2026-02-27    Run R-000214    HPE 1.0.0-rc2 |   |   |   |   |   |   |   |   |   |   |   |
| Generated 2026-03-05 14:07:31 PST |   |   |   |   |   |   |   |   |   |   |   |
| INSTRUMENT | COUPON | GROSS\_LOCKED | PT\_ADJ\_LOCKED | CLOSED\_BAL | LOAN\_TBA\_EQUIV | HEDGE\_PAR | NET\_TBA\_EQUIV | COVERAGE | LOAN\_DV01 | HEDGE\_DV01 | NET\_DV01 |
| UMBS30 | 5 | 12953950 | 9530873 | 1589450 | 9852778 | -8750000 | 1102778 | 0.8881 | 5370.72 | -4769.7 | 601.02 |
| UMBS30 | 5.5 | 27225200 | 19936269 | 9238200 | 25940541 | -24750000 | 1190541 | 0.9541 | 11298.6 | -10778.8 | 519.8 |
| UMBS30 | 6 | 12333050 | 9268366 | 5362650 | 14211224 | -12500000 | 1711224 | 0.8796 | 4447.71 | -3912.62 | 535.09 |
| UMBS30 | 6.5 | 515000 | 25750 | 0 | 27143 | 0 | 27143 | 0 | 5.84 | 0 | 5.84 |
| UMBS15 | 4 | 440500 | 237165 | 262000 | 463007 | 0 | 463007 | 0 | 179.98 | 0 | 179.98 |
| UMBS15 | 4.5 | 2633950 | 1696579 | 1225800 | 2640856 | -1500000 | 1140856 | 0.568 | 930.66 | -528.72 | 401.95 |
| UMBS15 | 5 | 4935650 | 3310505 | 354900 | 3431971 | -3000000 | 431971 | 0.8741 | 1017.11 | -889.71 | 127.4 |
| UMBS15 | 5.5 | 542600 | 470934 | 0 | 475012 | 0 | 475012 | 0 | 111.85 | 0 | 111.85 |
| GN2\_30 | 5 | 3775950 | 2717128 | 521400 | 2953812 | -1750000 | 1203812 | 0.5925 | 1532.97 | -907.84 | 625.13 |
| GN2\_30 | 5.5 | 16618400 | 11180965 | 2143500 | 12247064 | -10750000 | 1497064 | 0.8778 | 4969.11 | -4362.09 | 607.01 |
| GN2\_30 | 6 | 14485250 | 10004748 | 3819800 | 13305648 | -12000000 | 1305648 | 0.9019 | 3847.91 | -3470.3 | 377.61 |
| GN2\_30 | 6.5 | 372500 | 18625 | 0 | 17059 | 0 | 17059 | 0 | 3.43 | 0 | 3.43 |
| TOTAL |   | 96832000 | 68397908 | 24517700 | 85566115 | -75000000 | 10566115 | 0.5447 | 33715.9 | -29619.8 | 4096.1 |

**Sheet: Month\_Ladder**

| INSTRUMENT | SETTLE\_MONTH | LOAN\_TBA\_EQUIV | HEDGE\_PAR | NET\_TBA\_EQUIV |
|---|---|---|---|---|
| UMBS30 | 2026-03 | 16882917 | -14000000 | 2882917 |
| UMBS30 | 2026-04 | 27122315 | -26750000 | 372315 |
| UMBS30 | 2026-05 | 5532972 | -5250000 | 282972 |
| UMBS30 | 2026-06 | 493481 | 0 | 493481 |
| UMBS15 | 2026-03 | 2714364 | -2750000 | -35636 |
| UMBS15 | 2026-04 | 3401417 | -1250000 | 2151417 |
| UMBS15 | 2026-05 | 895065 | -500000 | 395065 |
| UMBS15 | 2026-06 | 0 | 0 | 0 |
| GN2\_30 | 2026-03 | 8822956 | -7750000 | 1072956 |
| GN2\_30 | 2026-04 | 16224530 | -13500000 | 2724530 |
| GN2\_30 | 2026-05 | 3007133 | -3250000 | -242867 |
| GN2\_30 | 2026-06 | 468965 | 0 | 468965 |

**Sheet: Limit\_Monitor**

| SCOPE | NET\_DV01 | LIMIT | UTILIZATION | STATUS |
|---|---|---|---|---|
| UMBS30 | 1661.75 | 3000 | 0.5539 | OK |
| UMBS15 | 821.18 | 850 | 0.9661 | WARNING |
| GN2\_30 | 1613.18 | 2000 | 0.8066 | WARNING |
| TOTAL | 4096.1 | 5500 | 0.7447 | OK |

**Sheet: Scenario**

| SHOCK\_BP | LOCKED\_PIPELINE | CLOSED\_LOANS | TBA\_HEDGES | NET |
|---|---|---|---|---|
| -50 | 1080647 | 362138 | -1281016 | 161770 |
| -25 | 584636 | 197508 | -690501 | 91644 |
| 25 | -673262 | -230387 | 790487 | -113161 |
| 50 | -1435150 | -493651 | 1680961 | -247841 |

## HPE\_RC2\_release\_notes.txt

[Open the file](inputs/HPE_RC2_release_notes.txt) · text, 2 KB

```
HEDGE POSITION ENGINE (HPE)
RELEASE NOTES - 1.0.0-rc2
Capital Markets Technology, Cuyamaca Home Lending
Issued 5 March 2026 by Tariq Goldberg

1. WHAT THIS BUILD IS
   Second release candidate for HPE Release 1.0, built to FRS v1.3.
   Replaces RC1 (issued 12 February 2026). Deployed to the UAT
   environment 5 March 2026.

2. CHANGES SINCE RC1
   HPE-D001  VA30 added to the product map. VA loans now go to GN2_30.
   HPE-D002  BUY-side TBA trades now carried as long positions in
             signed par and DV01.
   HPE-D003  Pull-through floor now enforced after the rate adjustment.
   HPE-D004  Report and log timestamps converted from UTC to Pacific.
   CR-05     Excess servicing now priced through the buy-up multiple
             (FR-09). New in this build; not in RC1.
   CR-06     Scenario page and limit monitor added (FR-17, FR-18).
             New in this build; not in RC1.

3. NOT IN THIS BUILD
   CR-07     General ledger export file. Moved to Release 1.1 by
             agreement with Secondary Marketing on 18 February 2026.
             Removed from FRS v1.3. No UAT coverage needed.

4. RUNS PROVIDED FOR UAT
   R-000214  Full run on the frozen UAT pack (342 pipeline records,
             55 TBA trades, parameter file dated 27 Feb 2026).
             Output: HPE_RC2_output_20260227.xlsx
   R-000216  Volume run, 10,000 pipeline records. Run log entry only;
             output was discarded.

5. UNIT TEST STATUS
   212 of 212 unit tests passing on the build server, 4 March 2026.

6. CONTACT
   hpe-dev@cuyamacahomelending.com
```

## HPE\_UAT\_workbook\_RC2.xlsx

[Open the file](inputs/HPE_UAT_workbook_RC2.xlsx) · Excel workbook, 18 KB

**Sheet: Read Me**

| Hedge Position Engine 1.0: UAT Workbook, Cycle 2 (RC2) |   |
|---|---|
| Build under test | HPE 1.0.0-rc2, run R-000214 (full) and R-000216 (volume) |
| Requirements | HPE\_FRS\_v1.3.docx (CM-FRS-2025-031) |
| As-of date | 27 February 2026 |
| Test pack | UAT\_pipeline\_20260227.csv, UAT\_tba\_trades\_20260227.csv, UAT\_market\_params\_20260227.xlsx. Branch 999, loans 990001 to 990020, are edge cases added by QA. |
| Test execution | Liam Shaw, Capital Markets Analytics |
| UAT coordinator | Danielle Cooper, QA |
| How to run the cases |   |
| - | Work expected values independently from the test pack and the FRS. Do not take them from the RC2 output. |
| - | Loan-level cases cover the loans present in Loan\_Detail. Loans wrongly left out are picked up by TC-03 and TC-04. Report-level cases compare with the full expected position. |
| - | Compare within the FR-19 tolerances. |
| - | Status is Pass, Fail or Blocked. If a case fails only because of a defect already logged under another case, mark it Fail and cite that defect. Do not log it twice. |
| - | One defect per root cause. Give the developer enough to reproduce it: records, expected, actual. |
| - | Retest the Cycle 1 defects in the Defect Log and record the result there. A retest that fails is reopened under its original number. |
| Severity |   |
| Sev 1 | Run does not complete, or the output cannot be used at all. |
| Sev 2 | A reported position, risk, P&amp;L or limit status is wrong beyond tolerance. |
| Sev 3 | A requirement is not met but no reported figure is wrong. |
| Sev 4 | Cosmetic. |
| Exit criteria |   |
| 1 | All cases executed. |
| 2 | No open Sev 1 or Sev 2 defect. |
| 3 | At least 95% of cases passed. |
| 4 | All Cycle 1 defects retested and closed. |

**Sheet: Test Cases**

| TC | Req | Area | Objective | Procedure | Expected result | RC2 actual result | Difference | Status | Defect ID | Comments | Tested by | Date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-01 | FR-01 | Load | Record completeness | Match LOAN\_ID in the pipeline file to Loan\_Detail plus Exceptions. Each ID once, none missing, none extra. |   |   |   |   |   |   |   |   |
| TC-02 | FR-01 | Load | Balance control total | Total LOAN\_AMT in the pipeline file against Loan\_Detail plus Exceptions. |   |   |   |   |   |   |   |   |
| TC-03 | FR-02 | Exceptions | Exception population and counts by code | Apply E01 to E05 to all records. Compare count by reason code and the list of loans. |   |   |   |   |   |   |   |   |
| TC-04 | FR-02 | Exceptions | Lock expiry on and around the as-of date | Check treatment of every lock expiring 26 to 27 February 2026. |   |   |   |   |   |   |   |   |
| TC-05 | FR-03 | Exceptions | Reason code precedence | Find every record meeting more than one condition. Compare the reported code. |   |   |   |   |   |   |   |   |
| TC-06 | FR-04 | Mapping | Instrument by product | Compare INSTRUMENT for all loans, all four products. |   |   |   |   |   |   |   |   |
| TC-07 | FR-05 | Mapping | Coupon and excess: CONV30 | Compare COUPON and EXCESS for all CONV30 loans, including net rate on an exact half point. |   |   |   |   |   |   |   |   |
| TC-08 | FR-05 | Mapping | Coupon and excess: CONV15 | As TC-07 for all CONV15 loans. |   |   |   |   |   |   |   |   |
| TC-09 | FR-05 | Mapping | Coupon and excess: FHA30 and VA30 | As TC-07 for all FHA30 and VA30 loans. |   |   |   |   |   |   |   |   |
| TC-10 | FR-06 | Mapping | Delivery date and settlement month | Compare both fields for all loans, including delivery on the settlement date itself. |   |   |   |   |   |   |   |   |
| TC-11 | FR-07 | Pull-through | Base pull-through | Compare BASE\_PT for all loans. Closed loans at 1.00. |   |   |   |   |   |   |   |   |
| TC-12 | FR-08 | Pull-through | Rate-adjusted pull-through | Compare FINAL\_PT for all locked loans. |   |   |   |   |   |   |   |   |
| TC-13 | FR-08 | Pull-through | Floor and cap | Check FINAL\_PT on every loan that reaches the floor or the cap. |   |   |   |   |   |   |   |   |
| TC-14 | FR-09 | Valuation | Loan price | Compare LOAN\_PRICE for all loans. |   |   |   |   |   |   |   |   |
| TC-15 | FR-10 | Valuation | Duration and convexity | Compare EFF\_DUR and EFF\_CONVEX for all loans, including note rates outside the end nodes. |   |   |   |   |   |   |   |   |
| TC-16 | FR-11 | Valuation | Loan DV01 | Compare LOAN\_DV01 for all loans. |   |   |   |   |   |   |   |   |
| TC-17 | FR-11 | Valuation | TBA equivalent | Compare TBA\_EQUIV for all loans. |   |   |   |   |   |   |   |   |
| TC-18 | FR-12 | Trades | Open and settled status, signed par | Compare POSITION\_STATUS and SIGNED\_PAR for all trades. |   |   |   |   |   |   |   |   |
| TC-19 | FR-13 | Trades | Trade DV01 | Compare TRADE\_DV01 for all trades. |   |   |   |   |   |   |   |   |
| TC-20 | FR-13 | Trades | Trade mark-to-market | Compare MTM for all trades and in total. |   |   |   |   |   |   |   |   |
| TC-21 | FR-14 | Position | Loan balances and TBA equivalent | Compare gross locked, PT-adjusted locked, closed and loan TBA equivalent, each row and TOTAL. |   |   |   |   |   |   |   |   |
| TC-22 | FR-14 | Position | Hedge par | Compare HEDGE\_PAR, each row and TOTAL. |   |   |   |   |   |   |   |   |
| TC-23 | FR-14 | Position | Net TBA equivalent and net DV01 | Compare NET\_TBA\_EQUIV, LOAN\_DV01, HEDGE\_DV01 and NET\_DV01, each row and TOTAL. |   |   |   |   |   |   |   |   |
| TC-24 | FR-14 | Position | Report agrees with detail | Add up RC2 Loan\_Detail and Trade\_Detail and compare with the RC2 Position Report. Allow \$1 per loan for display rounding. |   |   |   |   |   |   |   |   |
| TC-25 | FR-15 | Position | Coverage ratio | Compare COVERAGE, each row and TOTAL. |   |   |   |   |   |   |   |   |
| TC-26 | FR-16 | Position | Month ladder | Compare all instrument and month cells. |   |   |   |   |   |   |   |   |
| TC-27 | FR-17 | Limits | Limit utilization and status | Compare NET\_DV01, UTILIZATION and STATUS for the three instruments and TOTAL. |   |   |   |   |   |   |   |   |
| TC-28 | FR-18 | Scenario | Locked pipeline | Compare all four shocks. |   |   |   |   |   |   |   |   |
| TC-29 | FR-18 | Scenario | Closed loans | Compare all four shocks. |   |   |   |   |   |   |   |   |
| TC-30 | FR-18 | Scenario | TBA hedges | Compare all four shocks. |   |   |   |   |   |   |   |   |
| TC-31 | FR-18 | Scenario | Net result | Compare all four shocks. |   |   |   |   |   |   |   |   |
| TC-32 | NF-01 | Controls | Run log content | Check the R-000214 log entry against the NF-01 list, field by field. |   |   |   |   |   |   |   |   |
| TC-33 | NF-02 | Controls | Run time | Elapsed time of R-000216 against the 5 minute limit. |   |   |   |   |   |   |   |   |
| TC-34 | NF-03 | Controls | Time zone | Check times on Run\_Log and Position\_Report. |   |   |   |   |   |   |   |   |

**Sheet: Defect Log**

| Defect ID | Found in | TC | Req | Severity | Title | Description and steps to reproduce | Expected | Actual | Impact on users | Raised by | Date raised | Developer note | Status | Retest build | Retest result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HPE-D001 | RC1 | TC-06 | FR-04 | Sev 2 | VA30 loans not mapped | All VA30 loans went to Exceptions as E03. Reproduce: any LOCKED VA30 record. | INSTRUMENT = GN2\_30 | E03, Product not TBA-eligible | VA pipeline missing from the GN2\_30 position. | L. Shaw | 2026-02-17 | Product map corrected. | Fixed, ready for retest |   |   |
| HPE-D002 | RC1 | TC-18 | FR-12, FR-13 | Sev 2 | BUY trades carried as sells | SIGNED\_PAR, TRADE\_DV01 and MTM all take the SELL sign on BUY trades. Reproduce: any open BUY trade. | Positive par and DV01; MTM = par x (market - trade price)/100 | Negative par and DV01; MTM sign reversed | Hedge position overstated short by twice the BUY par. Trade P&amp;L wrong on BUYs. | L. Shaw | 2026-02-17 | Sign applied from SIDE at trade load. | Fixed, ready for retest |   |   |
| HPE-D003 | RC1 | TC-13 | FR-08 | Sev 2 | Pull-through floor not applied | Refinance loans with a large fall in rates since lock show FINAL\_PT below 0.05. Reproduce: loans 990012 and 990013. | FINAL\_PT = 0.0500 on both | 0.0300 and 0.0440 | Position slightly understated; negative values possible. | L. Shaw | 2026-02-18 | Floor and cap now applied after the adjustment. | Fixed, ready for retest |   |   |
| HPE-D004 | RC1 | TC-34 | NF-03 | Sev 4 | Times shown in UTC | Report header and run log show UTC. | Pacific time | UTC | Confusing on late-day runs. | D. Cooper | 2026-02-19 | Converted to local time. | Fixed, ready for retest |   |   |

… (more columns in the original file)

**Sheet: Summary**

| Cycle 2 summary |   |   |
|---|---|---|
| Cases planned | 34 |   |
| Pass | 0 |   |
| Fail | 0 |   |
| Blocked | 0 |   |
| Not yet run | 34 |   |
| Pass rate | 0 |   |
| Open defects | Count | Counts status Open and Reopened |
| Sev 1 | 0 |   |
| Sev 2 | 0 |   |
| Sev 3 | 0 |   |
| Sev 4 | 0 |   |
| Exit criterion | Met? (Yes/No) | Basis |
| 1. All cases executed |   |   |
| 2. No open Sev 1 or Sev 2 defect |   |   |
| 3. At least 95% of cases passed |   |   |
| 4. All Cycle 1 defects retested and closed |   |   |
| Tester recommendation | Accept / Accept with conditions / Return for RC3 | Reason |
| Sign-off | Name | Date |
| Test execution | Liam Shaw |   |
| Quantitative review | Samantha Castillo |   |
| Business owner | Raymond Howell |   |
| Model Risk | Christopher Rice |   |

## UAT\_market\_params\_20260227.xlsx

[Open the file](inputs/UAT_market_params_20260227.xlsx) · Excel workbook, 13 KB

**Sheet: Control**

| PARAMETER | VALUE | NOTE |
|---|---|---|
| PARAMETER\_SET\_VERSION | UAT-20260227-P04 | Frozen for UAT. Not for production use. |
| AS\_OF\_DATE | 2026-02-27 |   |
| DELIVERY\_LAG\_LOCKED | 10 | Calendar days after lock expiration |
| DELIVERY\_LAG\_CLOSED | 5 | Calendar days after as-of date |
| PT\_FLOOR | 0.05 | Locked loans only |
| PT\_CAP | 0.98 | Locked loans only |
| LIMIT\_WARNING\_PCT | 0.8 | Share of limit |
| SCENARIO\_SHOCKS\_BP | -50, -25, +25, +50 | Parallel |
| PREPARED\_BY | D. Cooper | 2026-03-02 |

**Sheet: Products**

| PRODUCT | ELIGIBLE | INSTRUMENT | MIN\_SPREAD | BUYUP\_MULT | CURRENT\_MKT\_RATE | DESCRIPTION |
|---|---|---|---|---|---|---|
| CONV30 | Y | UMBS30 | 0.625 | 4 | 6.125 | Conventional 30-yr fixed |
| CONV15 | Y | UMBS15 | 0.5 | 3.25 | 5.5 | Conventional 15-yr fixed |
| FHA30 | Y | GN2\_30 | 0.25 | 3.5 | 5.875 | FHA 30-yr fixed |
| VA30 | Y | GN2\_30 | 0.25 | 3.5 | 5.875 | VA 30-yr fixed |
| ARM5/6 | N |   |   |   |   | SOFR ARM, 5/6 - whole loan |
| ARM7/6 | N |   |   |   |   | SOFR ARM, 7/6 - whole loan |
| JUMBO30 | N |   |   |   |   | Non-conforming 30-yr fixed - whole loan |

**Sheet: PullThrough**

| PT\_GROUP | PURPOSE\_CODES | STAGE | STAGE\_DESC | BASE\_PT | SLOPE\_PER\_25BP |
|---|---|---|---|---|---|
| PUR | PUR | APP | Application | 0.62 | 0.04 |
| PUR | PUR | SUB | Submitted to underwriting | 0.71 | 0.04 |
| PUR | PUR | APR | Approved with conditions | 0.83 | 0.04 |
| PUR | PUR | CTC | Clear to close | 0.93 | 0.04 |
| PUR | PUR | DOC | Docs out | 0.97 | 0.04 |
| REFI | RTR, COR | APP | Application | 0.45 | 0.12 |
| REFI | RTR, COR | SUB | Submitted to underwriting | 0.56 | 0.12 |
| REFI | RTR, COR | APR | Approved with conditions | 0.7 | 0.12 |
| REFI | RTR, COR | CTC | Clear to close | 0.86 | 0.12 |
| REFI | RTR, COR | DOC | Docs out | 0.94 | 0.12 |

**Sheet: TBA\_Prices**

| INSTRUMENT | COUPON | 2026-03 | 2026-04 | 2026-05 | 2026-06 |
|---|---|---|---|---|---|
| UMBS30 | 4.5 | 97.5156 | 97.4219 | 97.3281 | 97.2344 |
| UMBS30 | 5 | 99.5938 | 99.4688 | 99.3438 | 99.2188 |
| UMBS30 | 5.5 | 101.172 | 101.016 | 100.859 | 100.703 |
| UMBS30 | 6 | 102.422 | 102.234 | 102.047 | 101.859 |
| UMBS30 | 6.5 | 103.609 | 103.391 | 103.172 | 102.953 |
| UMBS15 | 4 | 98.7188 | 98.5938 | 98.4688 | 98.3438 |
| UMBS15 | 4.5 | 100.188 | 100.031 | 99.875 | 99.7188 |
| UMBS15 | 5 | 101.328 | 101.141 | 100.953 | 100.766 |
| UMBS15 | 5.5 | 102.156 | 101.938 | 101.719 | 101.5 |
| GN2\_30 | 4.5 | 97.7969 | 97.7344 | 97.6719 | 97.6094 |
| GN2\_30 | 5 | 99.7188 | 99.625 | 99.5312 | 99.4375 |
| GN2\_30 | 5.5 | 101.047 | 100.922 | 100.797 | 100.672 |
| GN2\_30 | 6 | 101.953 | 101.766 | 101.578 | 101.391 |
| GN2\_30 | 6.5 | 102.797 | 102.578 | 102.359 | 102.141 |

**Sheet: TBA\_Risk**

| INSTRUMENT | COUPON | EFF\_DURATION | EFF\_CONVEXITY |
|---|---|---|---|
| UMBS30 | 4.5 | 6.42 | -95 |
| UMBS30 | 5 | 5.48 | -165 |
| UMBS30 | 5.5 | 4.31 | -228 |
| UMBS30 | 6 | 3.06 | -247 |
| UMBS30 | 6.5 | 2.08 | -196 |
| UMBS15 | 4 | 3.94 | -48 |
| UMBS15 | 4.5 | 3.52 | -83 |
| UMBS15 | 5 | 2.93 | -112 |
| UMBS15 | 5.5 | 2.31 | -118 |
| GN2\_30 | 4.5 | 6.18 | -88 |
| GN2\_30 | 5 | 5.21 | -154 |
| GN2\_30 | 5.5 | 4.02 | -209 |
| GN2\_30 | 6 | 2.84 | -221 |
| GN2\_30 | 6.5 | 1.96 | -174 |

**Sheet: Loan\_Risk**

| INSTRUMENT | NOTE\_RATE\_NODE | EFF\_DURATION | EFF\_CONVEXITY |
|---|---|---|---|
| UMBS30 | 5 | 6.35 | -92 |
| UMBS30 | 5.5 | 5.62 | -150 |
| UMBS30 | 6 | 4.58 | -214 |
| UMBS30 | 6.5 | 3.36 | -239 |
| UMBS30 | 7 | 2.35 | -201 |
| UMBS30 | 7.5 | 1.72 | -149 |
| UMBS15 | 4.5 | 4.02 | -45 |
| UMBS15 | 5 | 3.61 | -76 |
| UMBS15 | 5.5 | 3.07 | -105 |
| UMBS15 | 6 | 2.46 | -116 |
| UMBS15 | 6.5 | 1.94 | -101 |
| GN2\_30 | 4.5 | 6.49 | -70 |
| GN2\_30 | 5 | 5.83 | -118 |
| GN2\_30 | 5.5 | 4.82 | -181 |
| GN2\_30 | 6 | 3.58 | -216 |
| GN2\_30 | 6.5 | 2.49 | -192 |
| GN2\_30 | 7 | 1.78 | -140 |

**Sheet: Settlement\_Calendar**

| INSTRUMENT | CLASS | SETTLE\_MONTH | SETTLEMENT\_DATE |
|---|---|---|---|
| UMBS30 | A | 2026-02 | 2026-02-12 |
| UMBS30 | A | 2026-03 | 2026-03-12 |
| UMBS30 | A | 2026-04 | 2026-04-14 |
| UMBS30 | A | 2026-05 | 2026-05-13 |
| UMBS30 | A | 2026-06 | 2026-06-11 |
| UMBS15 | B | 2026-02 | 2026-02-18 |
| UMBS15 | B | 2026-03 | 2026-03-17 |
| UMBS15 | B | 2026-04 | 2026-04-16 |
| UMBS15 | B | 2026-05 | 2026-05-18 |
| UMBS15 | B | 2026-06 | 2026-06-16 |
| GN2\_30 | C | 2026-02 | 2026-02-19 |
| GN2\_30 | C | 2026-03 | 2026-03-19 |
| GN2\_30 | C | 2026-04 | 2026-04-21 |
| GN2\_30 | C | 2026-05 | 2026-05-20 |
| GN2\_30 | C | 2026-06 | 2026-06-17 |

**Sheet: Limits**

| SCOPE | NET\_DV01\_LIMIT\_USD | BASIS |
|---|---|---|
| UMBS30 | 3000 | Absolute value of net DV01 |
| UMBS15 | 850 | Absolute value of net DV01 |
| GN2\_30 | 2000 | Absolute value of net DV01 |
| TOTAL | 5500 | Absolute value of net DV01 |

## UAT\_pipeline\_20260227.csv

[Open the file](inputs/UAT_pipeline_20260227.csv) · CSV table, 29 KB

| LOAN\_ID | BRANCH | STATE | STATUS | PRODUCT | PURPOSE | STAGE | NOTE\_RATE | LOAN\_AMT | LOCK\_DATE | LOCK\_EXP\_DATE | MKT\_RATE\_AT\_LOCK | CLOSE\_DATE | COMMIT\_NO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26010426 | 208 | CO | LOCKED | CONV30 | PUR | SUB | 5.875 | 569900.00 | 2026-02-06 | 2026-04-22 | 6.205 |   |   |
| 26010482 | 118 | WA | LOCKED | FHA30 | PUR | DOC | 6.125 | 468100.00 | 2026-02-06 | 2026-03-09 | 5.995 |   |   |
| 26010504 | 141 | CA | LOCKED | FHA30 | COR | SUB | 6.500 | 401000.00 | 2026-01-12 | 2026-02-26 | 5.925 |   |   |
| 26010552 | 107 | CA | LOCKED | CONV30 | PUR | APR | 6.500 | 510650.00 | 2026-01-23 | 2026-03-09 | 6.155 |   |   |
| 26010592 | 104 | CA | LOCKED | FHA30 | PUR | APR | 5.750 | 467750.00 | 2026-01-16 | 2026-03-04 | 5.890 |   |   |
| 26010603 | 170 | CA | LOCKED | VA30 | PUR | SUB | 6.375 | 640200.00 | 2026-01-16 | 2026-03-03 | 5.895 |   |   |
| 26010646 | 107 | CA | LOCKED | CONV30 | PUR | SUB | 6.125 | 592450.00 | 2026-01-16 | 2026-03-02 | 6.145 |   |   |
| 26010661 | 208 | CA | CLOSED | ARM5/6 | PUR | FND | 6.250 | 613900.00 | 2025-12-25 | 2026-02-23 | 5.945 | 2026-02-13 |   |
| 26010718 | 107 | OR | LOCKED | FHA30 | PUR | APP | 6.250 | 251250.00 | 2026-02-17 | 2026-04-03 | 5.965 |   |   |
| 26010772 | 170 | CA | LOCKED | FHA30 | PUR | APP | 6.250 | 684250.00 | 2026-02-11 |   | 5.985 |   |   |
| 26010782 | 156 | NV | CLOSED | CONV30 | PUR | FND | 6.375 | 485800.00 | 2026-01-09 | 2026-02-25 | 6.170 | 2026-02-23 |   |
| 26010805 | 141 | CA | LOCKED | VA30 | PUR | SUB | 6.500 | 720350.00 | 2026-02-06 | 2026-04-09 | 5.985 |   |   |
| 26010845 | 203 | WA | LOCKED | JUMBO30 | PUR | APR | 7.000 | 1425000.00 | 2026-02-26 | 2026-04-27 | 6.375 |   |   |
| 26010866 | 118 | ID | LOCKED | JUMBO30 | PUR | APR | 7.000 | 1110000.00 | 2026-02-03 | 2026-03-05 | 6.470 |   |   |
| 26010874 | 112 | AZ | CANCELLED | JUMBO30 | RTR | SUB | 6.625 | 1110000.00 | 2026-02-27 | 2026-04-06 | 6.365 |   |   |
| 26010895 | 101 | CA | LOCKED | FHA30 | PUR | APR | 5.375 | 379200.00 | 2026-01-15 | 2026-03-16 | 5.905 |   |   |
| 26010930 | 221 | OR | LOCKED | ARM7/6 | RTR | CTC | 5.875 | 403500.00 | 2026-01-16 | 2026-03-02 | 5.895 |   |   |
| 26010964 | 203 | UT | CLOSED | CONV15 | PUR | FND | 5.375 | 233750.00 | 2025-12-03 | 2026-02-16 | 5.705 | 2026-02-16 |   |
| 26010977 | 141 | CA | LOCKED | ARM7/6 | PUR | DOC | 6.625 | 395200.00 | 2026-02-04 | 2026-03-06 | 5.985 |   |   |
| 26011005 | 101 | CA | LOCKED | CONV30 | COR | SUB | 6.000 | 792500.00 | 2026-02-13 | 2026-03-31 | 6.215 |   |   |
| 26011014 | 101 | AZ | LOCKED | FHA30 | PUR | SUB | 6.000 | 334600.00 | 2026-02-25 | 2026-05-11 | 5.895 |   |   |
| 26011071 | 104 | AZ | LOCKED | CONV30 | RTR | APP | 6.250 | 545000.00 | 2025-12-12 | 2026-02-26 | 6.355 |   |   |
| 26011128 | 170 | CA | WITHDRAWN | VA30 | RTR | SUB | 6.625 | 705500.00 | 2026-02-02 | 2026-03-19 | 5.970 |   |   |
| 26011148 | 208 | CO | LOCKED | FHA30 | PUR | DOC | 6.250 | 287950.00 | 2025-12-24 | 2026-03-09 | 6.075 |   |   |
| 26011177 | 101 | WA | LOCKED | CONV30 | PUR | APR | 6.625 | 590650.00 | 2026-01-02 | 2026-03-04 | 6.240 |   |   |
| 26011211 | 215 | OR | CLOSED | JUMBO30 | COR | FND | 6.750 | 1110000.00 | 2026-01-09 | 2026-02-23 | 6.435 | 2026-02-20 |   |
| 26011260 | 215 | OR | LOCKED | CONV30 | PUR | SUB | 6.750 | 465250.00 | 2026-02-24 | 2026-04-10 | 6.175 |   |   |
| 26011312 | 156 | CA | LOCKED | CONV30 | PUR | DOC | 6.875 | 526100.00 | 2026-01-02 | 2026-03-05 | 6.240 |   |   |
| 26011336 | 101 | AZ | LOCKED | FHA30 | PUR | APP | 5.875 | 452350.00 | 2026-02-13 | 2026-04-16 | 5.985 |   |   |
| 26011374 | 118 | CA | LOCKED | CONV30 | PUR | DOC | 6.750 | 671000.00 | 2026-02-03 | 2026-03-05 | 6.210 |   |   |
| 26011405 | 133 | CA | WITHDRAWN | CONV30 | PUR | APR | 6.500 | 649100.00 | 2026-02-13 | 2026-03-16 | 6.220 |   |   |
| 26011420 | 156 | CA | LOCKED | FHA30 | PUR | SUB | 6.000 | 431000.00 | 2026-02-17 | 2026-04-03 | 5.965 |   |   |
| 26011425 | 156 | CA | LOCKED | CONV15 | COR | CTC | 5.625 | 230000.00 | 2026-02-06 | 2026-03-23 | 5.590 |   |   |
| 26011452 | 107 | AZ | CLOSED | VA30 | PUR | FND | 5.375 | 521400.00 | 2026-01-09 | 2026-02-24 | 5.915 | 2026-02-17 |   |
| 26011505 | 162 | ID | LOCKED | CONV15 | RTR | APR | 5.500 | 261500.00 | 2026-01-23 | 2026-03-26 | 5.525 |   |   |
| 26011549 | 104 | OR | CLOSED | CONV30 | PUR | FND | 6.250 | 547350.00 | 2026-01-09 | 2026-02-25 | 6.165 | 2026-02-20 |   |
| 26011596 | 215 | CA | LOCKED | CONV30 | PUR | APR | 6.000 | 275150.00 | 2026-02-13 | 2026-03-16 | 6.225 |   |   |
| 26011642 | 118 | AZ | LOCKED | CONV30 | PUR | APR | 6.125 | 549100.00 | 2026-02-02 | 2026-03-19 | 6.210 |   |   |
| 26011693 | 101 | CA | LOCKED | CONV15 | RTR | APR | 5.500 | 198000.00 | 2026-02-25 | 2026-03-27 | 5.525 |   |   |
| 26011698 | 156 | CA | LOCKED | CONV30 | PUR | SUB | 6.500 | 659050.00 | 2026-02-06 | 2026-03-23 | 6.215 |   |   |
| 26011752 | 203 | AZ | LOCKED | CONV30 | PUR | SUB | 6.250 | 577550.00 | 2026-01-23 | 2026-03-10 | 6.150 |   |   |
| 26011773 | 170 | CA | LOCKED | VA30 | PUR | APP | 6.000 | 749800.00 | 2026-01-29 | 2026-03-30 | 5.925 |   |   |
| 26011801 | 221 | CA | LOCKED | CONV30 | RTR | CTC | 6.125 | 421000.00 | 2026-01-30 | 2026-03-03 | 6.200 |   |   |
| 26011834 | 107 | AZ | LOCKED | CONV30 | PUR | APR | 5.875 | 664450.00 | 2026-02-06 | 2026-03-09 | 6.225 |   |   |
| 26011864 | 118 | AZ | LOCKED | VA30 | PUR | SUB | 6.500 | 684350.00 | 2026-02-20 | 2026-04-07 | 5.925 |   |   |
| 26011893 | 118 | CO | CLOSED | CONV15 | RTR | FND | 5.500 | 421000.00 | 2026-01-16 | 2026-03-02 | 5.555 | 2026-02-20 |   |
| 26011901 | 208 | ID | LOCKED | JUMBO30 | PUR | DOC | 6.875 | 1228800.00 | 2026-02-06 | 2026-03-09 | 6.465 |   |   |
| 26011948 | 104 | CA | CANCELLED | CONV30 | COR | APP | 6.375 | 359500.00 | 2026-02-27 | 2026-04-03 | 6.125 |   |   |
| 26011996 | 203 | AZ | CLOSED | VA30 | PUR | FND | 6.000 | 516200.00 | 2026-01-23 | 2026-02-23 | 5.910 | 2026-02-12 |   |
| 26012020 | 112 | CO | LOCKED | CONV30 | RTR | SUB | 6.500 | 704000.00 | 2026-02-09 | 2026-03-11 | 6.220 |   |   |
| 26012070 | 203 | CA | LOCKED | CONV30 | RTR | APR | 6.750 | 348500.00 | 2026-02-19 | 2026-04-20 | 6.175 |   |   |
| 26012131 | 118 | CA | LOCKED | CONV30 | PUR | CTC | 6.750 | 616500.00 | 2026-01-30 | 2026-03-02 | 6.195 |   |   |
| 26012158 | 104 | CA | CLOSED | CONV30 | PUR | FND | 6.500 | 484550.00 | 2026-01-23 | 2026-02-23 | 6.140 | 2026-02-13 |   |
| 26012201 | 118 | UT | LOCKED | CONV30 | RTR | APP | 6.750 | 712500.00 | 2026-01-30 | 2026-03-17 | 6.200 |   |   |
| 26012237 | 208 | UT | LOCKED | ARM5/6 | RTR | SUB | 6.125 | 508000.00 | 2026-01-15 | 2026-03-16 | 5.775 |   |   |
| 26012241 | 133 | NV | LOCKED | CONV15 | PUR | APR | 5.875 | 455000.00 | 2026-02-06 | 2026-03-09 | 5.585 |   |   |
| 26012297 | 104 | CA | LOCKED | CONV30 | PUR | CTC | 6.625 | 474650.00 | 2026-01-07 | 2026-03-23 | 6.215 |   |   |
| 26012305 | 208 | ID | LOCKED | CONV30 | PUR | SUB | 6.750 | 481200.00 | 2026-02-20 | 2026-04-06 | 6.185 |   |   |
| 26012326 | 208 | TX | LOCKED | CONV15 | PUR | CTC | 6.125 | 292600.00 | 2026-02-06 | 2026-03-23 | 5.615 |   |   |

… (283 more rows in the original file)

## UAT\_tba\_trades\_20260227.csv

[Open the file](inputs/UAT_tba_trades_20260227.csv) · CSV table, 4 KB

| TRADE\_ID | TRADE\_DATE | SIDE | INSTRUMENT | COUPON | SETTLE\_MONTH | PAR | PRICE | DEALER |
|---|---|---|---|---|---|---|---|---|
| T26-08844 | 2026-01-08 | SELL | UMBS30 | 5.5 | 2026-02 | 4000000 | 101.0625000 | DLR01 |
| T26-08845 | 2026-01-12 | SELL | UMBS30 | 6.0 | 2026-02 | 2000000 | 102.3359375 | DLR11 |
| T26-08848 | 2026-01-14 | SELL | UMBS30 | 6.0 | 2026-03 | 1000000 | 102.1640625 | DLR01 |
| T26-08849 | 2026-01-15 | SELL | UMBS15 | 5.0 | 2026-02 | 1500000 | 101.0312500 | DLR03 |
| T26-08850 | 2026-01-16 | SELL | GN2\_30 | 6.0 | 2026-03 | 2500000 | 101.8203125 | DLR04 |
| T26-08851 | 2026-01-16 | SELL | GN2\_30 | 6.0 | 2026-03 | 1000000 | 101.9843750 | DLR04 |
| T26-08855 | 2026-01-16 | SELL | GN2\_30 | 6.0 | 2026-04 | 500000 | 101.3984375 | DLR01 |
| T26-08856 | 2026-01-16 | SELL | GN2\_30 | 5.0 | 2026-04 | 1250000 | 99.2421875 | DLR03 |
| T26-08859 | 2026-01-16 | SELL | UMBS30 | 5.0 | 2026-04 | 2000000 | 99.0234375 | DLR04 |
| T26-08863 | 2026-01-16 | SELL | UMBS30 | 6.0 | 2026-04 | 2750000 | 101.9687500 | DLR03 |
| T26-08868 | 2026-01-16 | SELL | GN2\_30 | 5.5 | 2026-04 | 1000000 | 100.6796875 | DLR07 |
| T26-08870 | 2026-01-16 | SELL | UMBS30 | 5.5 | 2026-05 | 500000 | 100.6171875 | DLR03 |
| T26-08871 | 2026-01-16 | SELL | GN2\_30 | 5.5 | 2026-02 | 2000000 | 100.5625000 | DLR11 |
| T26-08875 | 2026-01-20 | SELL | UMBS30 | 6.0 | 2026-05 | 1000000 | 101.8750000 | DLR03 |
| T26-08877 | 2026-01-22 | SELL | UMBS30 | 5.5 | 2026-04 | 2000000 | 100.6406250 | DLR04 |
| T26-08879 | 2026-01-22 | SELL | UMBS30 | 6.0 | 2026-04 | 2500000 | 101.7578125 | DLR11 |
| T26-08884 | 2026-01-23 | SELL | GN2\_30 | 5.5 | 2026-03 | 500000 | 100.8203125 | DLR07 |
| T26-08886 | 2026-01-23 | SELL | UMBS30 | 5.5 | 2026-05 | 1500000 | 100.5703125 | DLR07 |
| T26-08889 | 2026-01-23 | SELL | GN2\_30 | 6.0 | 2026-05 | 500000 | 101.1640625 | DLR03 |
| T26-08890 | 2026-01-27 | SELL | UMBS15 | 5.0 | 2026-03 | 1750000 | 101.1953125 | DLR03 |
| T26-08894 | 2026-01-28 | SELL | UMBS30 | 5.0 | 2026-04 | 2000000 | 99.3046875 | DLR04 |
| T26-08899 | 2026-01-28 | SELL | UMBS15 | 4.5 | 2026-04 | 500000 | 99.8359375 | DLR04 |
| T26-08900 | 2026-01-29 | SELL | UMBS30 | 5.5 | 2026-04 | 1500000 | 100.5937500 | DLR07 |
| T26-08903 | 2026-01-29 | SELL | UMBS30 | 5.5 | 2026-03 | 4250000 | 101.1250000 | DLR03 |
| T26-08906 | 2026-01-29 | SELL | GN2\_30 | 5.5 | 2026-04 | 4250000 | 100.5937500 | DLR07 |
| T26-08910 | 2026-01-30 | SELL | GN2\_30 | 6.0 | 2026-03 | 1000000 | 101.7656250 | DLR01 |
| T26-08911 | 2026-01-30 | SELL | UMBS30 | 5.0 | 2026-04 | 2500000 | 99.1875000 | DLR07 |
| T26-08916 | 2026-02-04 | SELL | UMBS30 | 5.5 | 2026-04 | 3500000 | 100.8046875 | DLR11 |
| T26-08917 | 2026-02-05 | SELL | GN2\_30 | 5.0 | 2026-03 | 750000 | 99.4765625 | DLR04 |
| T26-08920 | 2026-02-05 | BUY | UMBS30 | 5.5 | 2026-02 | 4000000 | 101.1953125 | DLR04 |
| T26-08925 | 2026-02-06 | SELL | UMBS30 | 5.5 | 2026-04 | 3000000 | 100.9687500 | DLR07 |
| T26-08929 | 2026-02-06 | SELL | UMBS30 | 6.0 | 2026-05 | 1250000 | 101.9296875 | DLR07 |
| T26-08934 | 2026-02-09 | SELL | UMBS15 | 5.0 | 2026-04 | 1750000 | 101.1718750 | DLR03 |
| T26-08936 | 2026-02-09 | SELL | UMBS30 | 6.0 | 2026-03 | 5000000 | 102.3515625 | DLR03 |
| T26-08941 | 2026-02-10 | SELL | UMBS30 | 5.0 | 2026-05 | 1000000 | 99.0234375 | DLR03 |
| T26-08943 | 2026-02-11 | SELL | GN2\_30 | 6.0 | 2026-04 | 1000000 | 101.8281250 | DLR11 |
| T26-08948 | 2026-02-13 | SELL | UMBS30 | 5.0 | 2026-03 | 1250000 | 99.4140625 | DLR03 |
| T26-08953 | 2026-02-13 | SELL | UMBS15 | 5.0 | 2026-05 | 500000 | 100.6875000 | DLR11 |
| T26-08956 | 2026-02-18 | SELL | GN2\_30 | 6.0 | 2026-04 | 4000000 | 101.6953125 | DLR01 |
| T26-08961 | 2026-02-19 | SELL | UMBS30 | 5.5 | 2026-03 | 4000000 | 101.1953125 | DLR04 |
| T26-08962 | 2026-02-19 | BUY | UMBS30 | 5.5 | 2026-03 | 3000000 | 101.1250000 | DLR07 |
| T26-08965 | 2026-02-19 | SELL | UMBS30 | 5.5 | 2026-04 | 3000000 | 100.8359375 | DLR07 |
| T26-08970 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-04 | 1000000 | 101.1171875 | DLR01 |
| T26-08973 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-04 | 2000000 | 100.9843750 | DLR07 |
| T26-08977 | 2026-02-20 | SELL | UMBS30 | 5.5 | 2026-03 | 1500000 | 101.0234375 | DLR01 |
| T26-08982 | 2026-02-20 | SELL | GN2\_30 | 5.5 | 2026-05 | 2000000 | 100.4531250 | DLR01 |
| T26-08984 | 2026-02-20 | SELL | GN2\_30 | 5.0 | 2026-05 | 750000 | 99.6328125 | DLR04 |
| T26-08989 | 2026-02-20 | BUY | GN2\_30 | 5.0 | 2026-03 | 1000000 | 99.7968750 | DLR07 |
| T26-08991 | 2026-02-24 | SELL | GN2\_30 | 5.5 | 2026-04 | 1500000 | 100.7656250 | DLR01 |
| T26-08992 | 2026-02-24 | BUY | GN2\_30 | 5.5 | 2026-04 | 1500000 | 100.7812500 | DLR07 |
| T26-08994 | 2026-02-25 | SELL | GN2\_30 | 6.0 | 2026-04 | 1500000 | 101.8125000 | DLR11 |
| T26-08996 | 2026-02-25 | SELL | UMBS15 | 4.5 | 2026-03 | 1000000 | 100.1640625 | DLR04 |
| T26-08997 | 2026-02-25 | BUY | UMBS15 | 5.0 | 2026-04 | 1000000 | 101.0625000 | DLR01 |
| T26-08998 | 2026-02-26 | BUY | UMBS30 | 6.0 | 2026-04 | 1000000 | 102.2812500 | DLR01 |
| T26-09002 | 2026-02-27 | SELL | GN2\_30 | 5.5 | 2026-03 | 3000000 | 100.9062500 | DLR01 |
