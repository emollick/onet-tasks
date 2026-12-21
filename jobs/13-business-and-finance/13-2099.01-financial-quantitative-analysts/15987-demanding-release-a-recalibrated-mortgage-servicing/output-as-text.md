# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MCR-2026-014\_change\_memo.docx

[Open the file](output/MCR-2026-014_change_memo.docx) · Word document, 134 KB

**To:** Model Change Committee, for the meeting of December 17, 2026 **Request:** MCR-2026-014  
**From:** Keisha Reynolds, MSR Valuation (model owner) **Date:** December 11, 2026

#### Recommendation

1.  **December 31 mark: use release 5.2.** The year-end freeze starts December 16. The only ground for an exception is an error of more than \$8.0 million in total fair value. Against outside prices, 5.2 is off by about \$3.8 million.

2.  **Hedge: use 5.3 once Raymond Hicks approves interim risk use.** On the November 30 book the hedge would rise from \$423,000 to **\$661,500** per basis point. It stays at \$423,000 until he approves.

3.  **Approve 5.3 on December 17 as a Tier 1 change, subject to validation.** Its first mark would be January 31, 2027.

4.  **Do not add retention income to fair value.** Report it separately.

#### What changes

The servicing portfolio (MSR) is worth about the same under both releases, but it is far more sensitive to interest rates under 5.3. DV01 is the dollar change in value when rates move one basis point (bp), or 0.01%.

| **November 30, 2026**            | **Release 5.2**     | **Release 5.3**     | **Change**                 |
|----------------------------------|---------------------|---------------------|----------------------------|
| **Fair value, total**            | **\$565.1 million** | **\$566.5 million** | **+\$1.4 million (+0.2%)** |
| Conventional loans (C30)         | \$403.3 million     | \$405.0 million     | +\$1.6 million (+0.4%)     |
| Ginnie Mae loans (G30)           | \$161.8 million     | \$161.6 million     | −\$0.2 million (−0.2%)     |
| **DV01**                         | **\$497,800**       | **\$778,200**       | **+\$280,400 (+56%)**      |
| Hedge at our usual 85% of DV01   | \$423,100           | \$661,500           | +\$238,400                 |
| Value change if rates fall 50 bp | −\$27.6 million     | −\$42.8 million     | −\$15.2 million            |

**Why fair value barely moves.** Each release is set to agree with outside prices. Tallgrass prices 17 groups of our loans, and we choose the discount spread (OAS) at which the model matches their average. For 5.3 that spread rises from 545 to 631 bp for C30 and from 820 to 900 bp for G30. Had we kept the old spreads, 5.3 would show a gain of \$21.2 million that is not real. Under 5.3 all 17 groups fall inside the Tallgrass price range; under 5.2, 10 do.

Value does shift between loans. Those below 5.50% gain because they pay off more slowly than 5.2 assumes. Those at 5.50% and above lose because they pay off faster when rates fall.

| **Product and note rate** | **Fair value 5.2, \$mm** | **Fair value 5.3, \$mm** | **Change** | **DV01 5.2** | **DV01 5.3** |
|---------------------------|--------------------------|--------------------------|------------|--------------|--------------|
| C30, below 4.00%          | 197.4                    | 203.3                    | +3.0%      | \$500        | \$28,800     |
| C30, 4.00% to 5.49%       | 48.8                     | 51.0                     | +4.5%      | \$16,500     | \$39,700     |
| C30, 5.50% to 6.49%       | 75.0                     | 70.7                     | −5.8%      | \$105,400    | \$168,600    |
| C30, 6.50% and above      | 82.1                     | 80.0                     | −2.5%      | \$198,600    | \$264,600    |
| G30, below 4.00%          | 62.4                     | 65.1                     | +4.2%      | \$2,400      | \$10,000     |
| G30, 4.00% to 5.49%       | 12.4                     | 13.3                     | +7.1%      | \$2,600      | \$6,300      |
| G30, 5.50% to 6.49%       | 61.1                     | 58.2                     | −4.7%      | \$97,900     | \$157,400    |
| G30, 6.50% and above      | 25.8                     | 25.0                     | −3.3%      | \$73,900     | \$102,900    |

**Why DV01 rises.** Owners with low-rate mortgages put off moving while market rates are high. When rates fall, that hold loosens and more of them pay off. Release 5.2 leaves this out; adding it, with the turnover refit, raises DV01 by about \$177,000. Owners with high-rate mortgages also refinance much faster than 5.2 assumes, which adds \$199,000. The timing change, the removal of the dials and the new spread take back \$96,000.

(picture)

#### Why the hedge fell short

**Payoffs kept rising after rates turned up because a refinance takes about two months to close.** Our offered rate was lowest in August, at 5.95%, and payoffs peaked in October. Release 5.2 compares payoffs with the same month's rate, so it expected them to slow. From September to November, loans at 6.50% and above paid off at 1.9 times (C30) and 2.1 times (G30) the speed in 5.2. Release 5.3 is within 3%. It expects payoffs on these loans to ease further, because October and November rates were higher.

**The hedge was sized on a DV01 that was too low.** On the November 30 book, a 50 bp fall costs \$42.8 million and the present hedge returns \$21.2 million. Of the \$21.6 million gap, \$11.9 million comes from 5.2 understating DV01, \$5.8 million from the 15% we choose not to hedge, and \$3.9 million from losses growing faster as rates fall. This is an illustration. We did not have the summer portfolio or hedge results, so it does not reconcile the actual loss.

#### What we did with each item

| **Item**                                      | **Disposition**    | **What we did and why**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------------------------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Refit payoff speeds on the last 24 months | Done with a change | We used January 2019 to November 2026. In the last 24 months no loan was more than 1.2 points above the market rate, yet a 100 bp fall would put our 7% loans 1.7 points above it. Only 2020 and 2021 show what borrowers do there. As a test, we fitted the model on data to November 2024 only, and it predicted total payoffs in the next 24 months within 2%. We also **added the two-month delay**, which was not requested. Without it, the 24-month refit still ran well behind September to November: actual payoffs on loans at 6.50% and above were about 1.4 times its prediction. We **removed the dials**, the manual multipliers added in April 2025, because the refit now does their job. |
| 2\. Lock-in                                   | Done               | Turnover slows as a loan's rate falls below market, by up to 58% for C30 and 49% for G30.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 3\. Retention in fair value                   | Declined           | Fair value is the price another company would pay. The 31% and 36% retention rates and the 0.90% gain are our own. Tallgrass prices come from bids that already reflect each buyer's view of retention, so adding ours counts it twice and overstates value by \$14.9 million. If we then reset the spread to those prices, all but \$1.4 million would disappear. The income is real, and we suggest a separate report that shows it beside the MSR and the hedge.                                                                                                                                                                                                                                       |
| 4\. Shock table and DV01 by band              | Done               | In the workbook, for both releases.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 5\. Deliver as release 5.3                    | Done               | One code file and one parameter file. They run the way 5.2 does.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

#### MRP-07 impact tests and acceptance tests

| **Test**                                        | **Tier 1 if over** | **Result**                                                                 | **Met?** |
|-------------------------------------------------|--------------------|----------------------------------------------------------------------------|----------|
| 4.1 Total fair value                            | 2.0%               | +0.2%                                                                      | No       |
| 4.2 DV01, or any line of the shock table        | 10%                | DV01 +56%; shock lines +53% to +67%                                        | Yes      |
| 4.3 Any product and note-rate band              | 5.0%               | G30 4.00% to 5.49%: +7.1%. C30 5.50% to 6.49%: −5.8%. Other six under 5.0% | Yes      |
| 4.4 Driver or cash-flow source added or removed | Any                | Lock-in and the two-month delay added; dials removed                       | Yes      |

One test is enough, so we propose **Tier 1**, for Raymond Hicks to confirm. Tier 1 requires independent validation as well as your approval. The request's three acceptance tests pass. Twelve-month actual payoffs are 0.96 to 1.05 times the model in all eight bands (limit 0.90 to 1.10). The 5.3 code with the 5.2 settings returns the 5.2 value to the dollar. A full run takes about 20 seconds.

#### Year-end mark and go-live

| **Date**          | **Step**                                                                                                                                            |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| December 11 to 14 | Package goes to Model Risk. If accepted on the 14th, the 15 business days for validation end January 6.                                             |
| December 16       | Freeze begins, the tenth business day before quarter-end. It lasts until the Controller certifies the close.                                        |
| December 17       | Committee votes. Approval takes effect when validation reports no high-severity finding.                                                            |
| December 31       | Mark on 5.2, dials included, after its scheduled quarterly spread review against the December 31 Tallgrass prices.                                  |
| January 31, 2027  | First mark on 5.3, with spreads set to the December 31 prices. If validation or the close certification comes later, the first mark is February 28. |

**Release 5.2 is sound enough for the year-end total.** Resetting its spreads to the November Tallgrass prices would raise it by \$3.8 million, and 5.3 is \$1.4 million above it. Both are well under \$8.0 million. Two points for the Controller:

- Any rate sensitivity in the year-end disclosures that comes from 5.2 will be too low.

- While the hedge follows 5.3 and the mark follows 5.2, reported results can diverge. If rates rose 25 bp, the hedge would lose \$16.5 million and 5.2 would show a gain of only \$11.6 million until its spread is reset.

#### Interim use of 5.3 for the hedge (MRP-07 section 8)

- **Why 5.2 is not adequate:** the present hedge covers 54% of the DV01 in 5.3, not 85%. Developer testing is complete.

- **Proposed limits:** hold the hedge between 80% and 90% of the 5.3 DV01. Explain any overnight DV01 change above 10% before trading on it. Stop if validation reports a high-severity finding.

- **Monitoring:** MSR Valuation runs both releases each day and reports to Marvin Black and Raymond Hicks. Approval lasts up to 60 days; given December 14, it would end February 12. If go-live slips to February 28, a further approval would be needed to keep the hedge on 5.3.

- **For Marvin Black:** once approved, add \$238,500 per bp, adjusted to that day's DV01. The target rises by about \$66,000 if rates fall 25 bp and drops by about \$82,000 if they rise 25 bp.

#### Assumptions and limits

- We kept the 85% hedge ratio and treated the hedge as moving in a straight line with rates. Retention income would offset about \$138,000 per bp of the 5.3 DV01. We have not reduced the hedge for it.

- DV01 is an estimate. Resampling the history and the rate paths gives \$760,000 to \$794,000, and other fitting choices give up to \$830,000. That puts the hedge target between about \$645,000 and \$705,000.

- Tallgrass prices hardly moved from September to November while our offered rate rose 0.25 points. Either release would suggest a rise. We lacked the September data to explain it, and ask validation to look.

- Seasonality, loan-age ramps, servicing costs and rate volatility are unchanged. Business days exclude December 25 and January 1.

## MCR-2026-014\_dispositions.docx

[Open the file](output/MCR-2026-014_dispositions.docx) · Word document, 39 KB

#### Model change request MCR-2026-014

| Model             | M-031, MSR valuation, release 5.2                                        |
|-------------------|--------------------------------------------------------------------------|
| Proposed release  | 5.3                                                                      |
| Submitted by      | Jordan Mitchell, MSR Valuation                                           |
| Sponsor           | Marvin Black, Secondary Marketing                                        |
| Model owner       | Keisha Reynolds, MSR Valuation                                           |
| Submitted         | 19 November 2026. Item 3 added 3 December 2026                           |
| Parallel run date | 30 November 2026                                                         |
| Tier              | Tier 1 proposed. Tests 4.2, 4.3 and 4.4 are met. For R. Hicks to confirm |

##### A. Reason for the change

Release 5.2 has missed in the same directions for two years. Low-rate loans prepay more slowly than it says, because owners do not want to give up the rate. In this year's rally the loans made since 2022 prepaid faster than it says. The dials were a stopgap. The twelve-month tracking table is in the November tracking workbook.

##### B. Requested changes

| **No.** | **Change**                                                                                                                                                                                                                                                                                                            | **Requested by** | **Developer disposition**                                                                                                                                |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Refit turnover and the refinance S-curve, including burnout, for C30 and G30. Use the trailing 24 months, December 2024 to November 2026. The 2020 and 2021 refinance wave was an unusual period and would dominate a longer window.                                                                                  | J. Mitchell      | Done with a change. History from January 2019 used, not 24 months, so that loans well above market are covered. Two-month rate lag added. Dials removed. |
| 2       | Add a lock-in term so that turnover slows as the note rate falls below the market rate.                                                                                                                                                                                                                               | J. Mitchell      | Done.                                                                                                                                                    |
| 3       | Add retention to the cash flows so that it comes through in fair value. When one of our borrowers refinances, we win back 31% of C30 and 36% of G30 refinanced balances, and each dollar won back is worth 0.90% to us, counting gain on sale and the new servicing. Figures are in the attached email from P. Clark. | P. Clark         | Declined. Fair value is a market price; the Tallgrass marks already include bidders' retention. Separate report suggested.                               |
| 4       | Produce the shock table at -100, -50, -25, +25, +50 and +100 bp, total DV01, and DV01 by product and note-rate band.                                                                                                                                                                                                  | M. Black         | Done. See the workbook.                                                                                                                                  |
| 5       | Deliver as release 5.3: one Python file and one parameter file that run from the command line in the same way as 5.2.                                                                                                                                                                                                 | K. Reynolds      | Done.                                                                                                                                                    |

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

## MSR\_parallel\_run\_5.2\_vs\_5.3\_2026-11-30.xlsx

[Open the file](output/MSR_parallel_run_5.2_vs_5.3_2026-11-30.xlsx) · Excel workbook, 60 KB

**Sheet: Summary**

| Release 5.3 beside 5.2, 30 November 2026 |   |   |   |   |
|---|---|---|---|---|
| Change request MCR-2026-014. Both releases run on the same tape, curve and rate history. 5.3 is set up as it would go into production. |   |   |   |   |
|   | 5.2 | 5.3 | Change | Change % |
| Fair value C30, \$ | 403,325,114.13 | 404,955,876.25 | 1,630,762.12 | 0.004 |
| Fair value G30, \$ | 161,804,193.86 | 161,557,654.26 | -246540 | -0.0015 |
| Fair value total, \$ | 565,129,307.99 | 566,513,530.51 | 1,384,222.52 | 0.0024 |
| DV01, \$ per bp | 497807 | 778242 | 280435 | 0.5633 |
| Hedge target at 85%, \$ per bp | 423136 | 661506 | 238370 | 0.5633 |
| Change in value at -100 bp, \$ | -56,503,876.90 | -86,229,112.02 | -29,725,235.12 | 0.5261 |
| Change in value at -50 bp, \$ | -27,610,254.41 | -42,789,192.51 | -15,178,938.10 | 0.5498 |
| Change in value at +50 bp, \$ | 21,335,369.77 | 34,056,891.92 | 12,721,522.15 | 0.5963 |
| Change in value at +100 bp, \$ | 35,179,845.40 | 58,622,777.62 | 23,442,932.22 | 0.6664 |
| OAS C30 / G30, bp | 545 / 820 | 631 / 900 | +86 / +80 |   |
| Test | Result |   |   |   |
| T1 tracking within 0.90 to 1.10 in all 8 bands | Pass |   |   |   |
| T2 5.3 code with 5.2 file returns the 5.2 value | Pass |   |   |   |
| T3 run time under ten minutes | Pass |   |   |   |
| MRP-07 tier proposed | Tier 1 |   |   |   |
| Benchmark cohorts inside the Tallgrass range, 5.2 | 10 of 17 |   |   |   |
| Benchmark cohorts inside the Tallgrass range, 5.3 | 17 of 17 |   |   |   |
| Sheet | What it holds |   |   |   |
| FV by cohort | 56 cohorts: price, speed, average life and value |   |   |   |
| FV by band | Product and note-rate band totals |   |   |   |
| Shock table | Six shocks, DV01, hedge target and what the hedge leaves uncovered |   |   |   |
| DV01 by band | DV01 and shocks by product and note-rate band |   |   |   |
| Tests | MRP-07 section 4 and acceptance tests T1 to T3 |   |   |   |
| Calibration | 17 benchmark cohorts against the Tallgrass range; OAS |   |   |   |
| Parameters | Old beside new |   |   |   |
| Estimation evidence | Lag, window, holdout and uncertainty |   |   |   |
| Bridge | Fair value and DV01 change by step |   |   |   |
| Retention (item 3) | Size of the item and why it is left out |   |   |   |
| Assumptions and limits | What was assumed and what was not tested |   |   |   |
| Blue figures are inputs typed into the workbook. Model results are values from the two runs; totals, changes and tests are formulas. |   |   |   |   |

**Sheet: FV by cohort**

| Fair value by cohort |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Price is percent of UPB. CPR is the modeled average over the next 12 months. Average life in years. 5.2 is the production run with dials and OAS of 545 / 820 bp. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cohort | Product | Note rate % | Note-rate band | UPB \$ | Avg life 5.2 | Avg life 5.3 | 12m CPR % 5.2 | 12m CPR % 5.3 | Price % 5.2 | Price % 5.3 | Fair value \$ 5.2 | Fair value \$ 5.3 | Change \$ | Change % |
| C30-18Q2-4375 | C30 | 4.375 | 4.00 to 5.49 | 475967545 | 7.3529 | 8.514 | 7.2229 | 4.7409 | 1.1689 | 1.2443 | 5,563,687.41 | 5,922,408.49 | 358721 | 0.0645 |
| C30-18Q2-4875 | C30 | 4.875 | 4.00 to 5.49 | 269741560 | 7.3158 | 8.2796 | 7.2796 | 5.2642 | 1.1548 | 1.2094 | 3,115,058.95 | 3,262,333.48 | 147275 | 0.0473 |
| C30-18Q4-4625 | C30 | 4.625 | 4.00 to 5.49 | 351727440 | 7.4636 | 8.5761 | 7.2429 | 4.969 | 1.1786 | 1.2461 | 4,145,394.73 | 4,382,858.27 | 237464 | 0.0573 |
| C30-18Q4-5125 | C30 | 5.125 | 4.00 to 5.49 | 265437018 | 7.3874 | 8.2668 | 7.347 | 5.6453 | 1.1605 | 1.2042 | 3,080,464.56 | 3,196,302.31 | 115838 | 0.0376 |
| C30-19Q2-3875 | C30 | 3.875 | below 4.00 | 854411791 | 8.3312 | 9.0003 | 5.8045 | 4.4276 | 1.2825 | 1.3019 | 10,957,918.14 | 11,123,215.98 | 165298 | 0.0151 |
| C30-19Q2-4375 | C30 | 4.375 | 4.00 to 5.49 | 377038992 | 7.5953 | 8.8505 | 7.223 | 4.7409 | 1.1964 | 1.2757 | 4,510,920.98 | 4,809,944.44 | 299023 | 0.0663 |
| C30-19Q4-3625 | C30 | 3.625 | below 4.00 | 955622393 | 8.43 | 9.1918 | 5.8021 | 4.3219 | 1.2972 | 1.3239 | 12,396,133.21 | 12,651,414.06 | 255281 | 0.0206 |
| C30-19Q4-4125 | C30 | 4.125 | 4.00 to 5.49 | 383347375 | 7.6958 | 9.0786 | 7.2124 | 4.5643 | 1.2106 | 1.3005 | 4,640,922.01 | 4,985,324.80 | 344403 | 0.0742 |
| C30-20Q3-2875 | C30 | 2.875 | below 4.00 | 2356493206 | 8.4576 | 9.4004 | 5.7999 | 4.1279 | 1.3171 | 1.3601 | 31,037,252.00 | 32,050,871.56 | 1,013,619.55 | 0.0327 |
| C30-20Q3-3375 | C30 | 3.375 | below 4.00 | 1564250067 | 8.5396 | 9.3911 | 5.8009 | 4.2401 | 1.315 | 1.3484 | 20,569,522.45 | 21,092,657.94 | 523135 | 0.0254 |
| C30-20Q4-2625 | C30 | 2.625 | below 4.00 | 1776108315 | 8.5094 | 9.5101 | 5.7997 | 4.09 | 1.3273 | 1.3746 | 23,575,066.46 | 24,414,894.43 | 839828 | 0.0356 |
| C30-20Q4-3125 | C30 | 3.125 | below 4.00 | 1056142956 | 8.6 | 9.5245 | 5.8002 | 4.1769 | 1.3248 | 1.3639 | 13,991,293.74 | 14,404,317.99 | 413024 | 0.0295 |
| C30-21Q2-2750 | C30 | 2.75 | below 4.00 | 2093571230 | 8.6499 | 9.665 | 5.7998 | 4.1077 | 1.3453 | 1.392 | 28,165,297.30 | 29,141,922.97 | 976626 | 0.0347 |
| C30-21Q2-3250 | C30 | 3.25 | below 4.00 | 1271302866 | 8.7378 | 9.6624 | 5.8005 | 4.2065 | 1.3415 | 1.3787 | 17,054,990.48 | 17,527,669.63 | 472679 | 0.0277 |
| C30-21Q4-2875 | C30 | 2.875 | below 4.00 | 1882373331 | 8.7886 | 9.8146 | 5.7999 | 4.1279 | 1.363 | 1.4086 | 25,656,227.17 | 26,515,847.79 | 859621 | 0.0335 |
| C30-21Q4-3375 | C30 | 3.375 | below 4.00 | 1029273893 | 8.8723 | 9.7893 | 5.8009 | 4.2401 | 1.3599 | 1.3946 | 13,997,072.33 | 14,353,916.34 | 356844 | 0.0255 |
| C30-22Q2-4875 | C30 | 4.875 | 4.00 to 5.49 | 1160222196 | 8.0247 | 9.0906 | 7.304 | 5.2846 | 1.2989 | 1.3526 | 15,070,183.31 | 15,693,532.38 | 623349 | 0.0414 |
| C30-22Q2-5375 | C30 | 5.375 | 4.00 to 5.49 | 684038828 | 7.8071 | 8.4494 | 7.5661 | 6.267 | 1.2669 | 1.2774 | 8,666,121.34 | 8,737,999.18 | 71877.8 | 0.0083 |
| C30-22Q4-6250 | C30 | 6.25 | 5.50 to 6.49 | 653452428 | 7.0422 | 6.8111 | 9.7382 | 11.1538 | 1.1805 | 1.0935 | 7,714,106.34 | 7,145,658.38 | -568448 | -0.0737 |
| C30-22Q4-6875 | C30 | 6.875 | 6.50 and above | 377327525 | 5.3882 | 5.6675 | 16.4993 | 18.5398 | 0.9596 | 0.9374 | 3,620,966.68 | 3,537,156.77 | -83809.9 | -0.0231 |
| C30-23Q2-6250 | C30 | 6.25 | 5.50 to 6.49 | 1018638223 | 7.1237 | 6.8973 | 9.7382 | 11.1538 | 1.1927 | 1.1045 | 12,149,270.95 | 11,250,433.38 | -898838 | -0.074 |
| C30-23Q2-6750 | C30 | 6.75 | 6.50 and above | 840533901 | 5.5999 | 5.8615 | 15.4222 | 17.3017 | 0.9936 | 0.9653 | 8,351,646.35 | 8,113,452.61 | -238194 | -0.0285 |
| C30-23Q4-6750 | C30 | 6.75 | 6.50 and above | 689060991 | 5.6297 | 5.9016 | 15.4222 | 17.3017 | 1.0002 | 0.9719 | 6,891,712.56 | 6,696,798.03 | -194915 | -0.0283 |
| C30-23Q4-7125 | C30 | 7.125 | 6.50 and above | 492895165 | 5.081 | 5.2781 | 19.0376 | 22.5754 | 0.9145 | 0.8817 | 4,507,521.68 | 4,345,753.87 | -161768 | -0.0359 |
| C30-24Q2-6500 | C30 | 6.5 | 6.50 and above | 1069871837 | 6.0506 | 6.4781 | 13.2567 | 13.825 | 1.0631 | 1.0496 | 11,374,148.57 | 11,229,726.26 | -144422 | -0.0127 |
| C30-24Q2-7000 | C30 | 7 | 6.50 and above | 886157931 | 5.2869 | 5.4772 | 17.8793 | 21.2303 | 0.9492 | 0.9116 | 8,411,132.27 | 8,078,216.02 | -332916 | -0.0396 |
| C30-24Q4-6125 | C30 | 6.125 | 5.50 to 6.49 | 976365125 | 7.4587 | 7.3752 | 9.0245 | 9.8122 | 1.2366 | 1.1613 | 12,073,903.70 | 11,338,270.74 | -735633 | -0.0609 |
| C30-24Q4-6625 | C30 | 6.625 | 6.50 and above | 741083837 | 5.8937 | 6.24 | 14.1283 | 15.373 | 1.0372 | 1.014 | 7,686,846.84 | 7,514,930.01 | -171917 | -0.0224 |
| C30-25Q2-6500 | C30 | 6.5 | 6.50 and above | 1167574798 | 6.2075 | 6.6642 | 11.8886 | 12.4448 | 1.087 | 1.0731 | 12,691,141.21 | 12,529,306.82 | -161834 | -0.0128 |
| C30-25Q2-7000 | C30 | 7 | 6.50 and above | 911596531 | 5.3935 | 5.513 | 16.7282 | 20.8137 | 0.9669 | 0.916 | 8,814,435.98 | 8,350,550.71 | -463885 | -0.0526 |
| C30-25Q4-6000 | C30 | 6 | 5.50 to 6.49 | 1202295309 | 7.9539 | 8.0388 | 6.1292 | 6.2466 | 1.303 | 1.2419 | 15,666,010.48 | 14,931,088.66 | -734922 | -0.0469 |
| C30-25Q4-6500 | C30 | 6.5 | 6.50 and above | 879931093 | 6.3615 | 6.8362 | 10.297 | 10.8554 | 1.1066 | 1.0919 | 9,737,513.87 | 9,608,207.32 | -129307 | -0.0133 |
| C30-26Q2-5875 | C30 | 5.875 | 5.50 to 6.49 | 1285280185 | 8.4006 | 8.6408 | 4.0917 | 3.8856 | 1.3621 | 1.3131 | 17,506,362.61 | 16,877,231.91 | -629131 | -0.0359 |
| C30-26Q2-6375 | C30 | 6.375 | 5.50 to 6.49 | 783992448 | 7.6827 | 7.4106 | 6.2136 | 7.4643 | 1.2672 | 1.166 | 9,934,867.46 | 9,141,662.74 | -793205 | -0.0798 |
| G30-18Q3-4250 | G30 | 4.25 | 4.00 to 5.49 | 190553087 | 6.6612 | 7.8178 | 8.9219 | 6.1543 | 1.1835 | 1.2671 | 2,255,277.99 | 2,414,570.89 | 159293 | 0.0706 |
| G30-18Q3-4750 | G30 | 4.75 | 4.00 to 5.49 | 122244346 | 6.6144 | 7.6011 | 8.9812 | 6.6101 | 1.1632 | 1.2289 | 1,421,995.27 | 1,502,308.56 | 80313.3 | 0.0565 |
| G30-19Q3-3625 | G30 | 3.625 | below 4.00 | 384788713 | 7.3913 | 8.1935 | 7.6169 | 5.8265 | 1.2817 | 1.325 | 4,932,000.34 | 5,098,512.13 | 166512 | 0.0338 |
| G30-19Q3-4125 | G30 | 4.125 | 4.00 to 5.49 | 165299665 | 6.8249 | 8.0878 | 8.9159 | 6.0717 | 1.2084 | 1.2991 | 1,997,401.84 | 2,147,419.84 | 150018 | 0.0751 |
| G30-20Q3-2750 | G30 | 2.75 | below 4.00 | 1149559237 | 7.4948 | 8.4897 | 7.6139 | 5.6036 | 1.3333 | 1.3944 | 15,327,594.24 | 16,029,019.64 | 701425 | 0.0458 |
| G30-20Q3-3250 | G30 | 3.25 | below 4.00 | 767828527 | 7.5584 | 8.4837 | 7.6147 | 5.7074 | 1.3233 | 1.3764 | 10,160,803.74 | 10,568,202.56 | 407399 | 0.0401 |
| G30-21Q2-2625 | G30 | 2.625 | below 4.00 | 937866287 | 7.5942 | 8.6395 | 7.6138 | 5.5847 | 1.3536 | 1.4178 | 12,694,661.30 | 13,297,470.13 | 602809 | 0.0475 |
| G30-21Q2-3125 | G30 | 3.125 | below 4.00 | 593892510 | 7.6626 | 8.6408 | 7.6144 | 5.6765 | 1.3444 | 1.401 | 7,984,016.61 | 8,320,292.97 | 336276 | 0.0421 |
| G30-22Q1-3500 | G30 | 3.5 | below 4.00 | 807862501 | 7.8427 | 8.7763 | 7.616 | 5.7819 | 1.4033 | 1.4551 | 11,336,937.33 | 11,755,117.40 | 418180 | 0.0369 |
| G30-22Q1-4250 | G30 | 4.25 | 4.00 to 5.49 | 508317932 | 7.1737 | 8.4963 | 8.9259 | 6.1561 | 1.324 | 1.42 | 6,730,257.18 | 7,217,990.47 | 487733 | 0.0725 |
| G30-22Q4-6000 | G30 | 6 | 5.50 to 6.49 | 500258287 | 6.277 | 6.2994 | 11.1542 | 11.2747 | 1.2343 | 1.1846 | 6,174,681.16 | 5,925,932.61 | -248749 | -0.0403 |
| G30-22Q4-6625 | G30 | 6.625 | 6.50 and above | 335157968 | 4.6834 | 4.9614 | 18.7127 | 20.3118 | 0.9939 | 0.9773 | 3,331,295.93 | 3,275,588.99 | -55706.9 | -0.0167 |
| G30-23Q3-6500 | G30 | 6.5 | 6.50 and above | 659067346 | 4.9008 | 5.2337 | 17.3651 | 18.333 | 1.0448 | 1.0324 | 6,886,054.91 | 6,803,956.43 | -82098.5 | -0.0119 |
| G30-23Q3-7000 | G30 | 7 | 6.50 and above | 416912727 | 4.1746 | 4.2515 | 23.3134 | 27.8557 | 0.914 | 0.869 | 3,810,542.94 | 3,622,900.23 | -187643 | -0.0492 |
| G30-24Q2-6375 | G30 | 6.375 | 5.50 to 6.49 | 767173520 | 5.8819 | 5.5556 | 13.6002 | 16.2157 | 1.1841 | 1.0825 | 9,084,119.01 | 8,305,025.54 | -779093 | -0.0858 |
| G30-24Q2-6875 | G30 | 6.875 | 6.50 and above | 558337505 | 4.3688 | 4.4729 | 21.8486 | 26.0064 | 0.9505 | 0.9057 | 5,307,094.00 | 5,056,619.42 | -250475 | -0.0472 |
| G30-25Q1-6250 | G30 | 6.25 | 5.50 to 6.49 | 832577297 | 6.1395 | 5.9269 | 12.5004 | 14.1461 | 1.2245 | 1.1375 | 10,194,738.38 | 9,470,330.34 | -724408 | -0.0711 |
| G30-25Q1-6750 | G30 | 6.75 | 6.50 and above | 655768883 | 4.5881 | 4.7355 | 20.201 | 23.6985 | 0.9898 | 0.9476 | 6,490,843.48 | 6,214,064.21 | -276779 | -0.0426 |
| G30-25Q4-5750 | G30 | 5.75 | 5.50 to 6.49 | 867571186 | 6.9966 | 7.3248 | 7.9853 | 7.3033 | 1.3528 | 1.3307 | 11,736,547.60 | 11,545,128.19 | -191419 | -0.0163 |
| G30-25Q4-6250 | G30 | 6.25 | 5.50 to 6.49 | 704948790 | 6.3254 | 6.1262 | 10.4883 | 11.9534 | 1.2507 | 1.164 | 8,817,052.91 | 8,205,562.92 | -611490 | -0.0694 |
| G30-26Q3-5625 | G30 | 5.625 | 5.50 to 6.49 | 595696244 | 7.413 | 7.87 | 5.0851 | 4.4003 | 1.4187 | 1.406 | 8,451,171.40 | 8,375,446.84 | -75724.6 | -0.009 |
| G30-26Q3-6000 | G30 | 6 | 5.50 to 6.49 | 494787454 | 6.9558 | 7.0288 | 6.4028 | 6.4555 | 1.3499 | 1.2947 | 6,679,106.29 | 6,406,193.93 | -272912 | -0.0409 |
| C30 |   |   |   | 32783128329 |   |   |   |   | 1.2303 | 1.2353 | 403,325,114.13 | 404,955,876.25 | 1,630,762.12 | 0.004 |

… (2 more rows in the original file)

**Sheet: FV by band**

| Fair value by product and note-rate band |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sums of the cohort sheet. MRP-07 test 4.3 is met by any band that changes more than 5.0%. |   |   |   |   |   |   |   |   |   |
| Product | Note-rate band | UPB \$ | Fair value \$ 5.2 | Fair value \$ 5.3 | Change \$ | Change % | Price % 5.2 | Price % 5.3 | Over 5.0%? |
| C30 | below 4.00 | 14839550048 | 197,400,773.27 | 203,276,728.68 | 5,875,955.41 | 0.0298 | 1.3302 | 1.3698 | No |
| C30 | 4.00 to 5.49 | 3967520954 | 48,792,753.29 | 50,990,703.34 | 2,197,950.05 | 0.045 | 1.2298 | 1.2852 | No |
| C30 | 5.50 to 6.49 | 5920023718 | 75,044,521.55 | 70,684,345.81 | -4,360,175.75 | -0.0581 | 1.2676 | 1.194 | Yes |
| C30 | 6.50 and above | 8056033609 | 82,087,066.02 | 80,004,098.42 | -2,082,967.59 | -0.0254 | 1.019 | 0.9931 | No |
| C30 | All | 32783128329 | 403,325,114.13 | 404,955,876.25 | 1,630,762.12 | 0.004 | 1.2303 | 1.2353 |   |
| G30 | below 4.00 | 4641797775 | 62,436,013.55 | 65,068,614.82 | 2,632,601.27 | 0.0422 | 1.3451 | 1.4018 | No |
| G30 | 4.00 to 5.49 | 986415030 | 12,404,932.29 | 13,282,289.78 | 877357 | 0.0707 | 1.2576 | 1.3465 | Yes |
| G30 | 5.50 to 6.49 | 4763012778 | 61,137,416.76 | 58,233,620.38 | -2,903,796.38 | -0.0475 | 1.2836 | 1.2226 | No |
| G30 | 6.50 and above | 2625244429 | 25,825,831.26 | 24,973,129.28 | -852702 | -0.033 | 0.9837 | 0.9513 | No |
| G30 | All | 13016470012 | 161,804,193.86 | 161,557,654.26 | -246540 | -0.0015 | 1.2431 | 1.2412 |   |
| Total | All | 45799598341 | 565,129,307.99 | 566,513,530.51 | 1,384,222.52 | 0.0024 | 1.2339 | 1.2369 |   |
| Why the bands move: low-rate loans were modeled as prepaying too fast, so 5.3 lengthens them and they gain. Loans at 5.50% and above now respond more to lower rates and lose. The higher OAS in 5.3 takes back most of the gain because both releases are tied to the same benchmark prices. |   |   |   |   |   |   |   |   |   |

**Sheet: Shock table**

| Shock table, DV01 and hedge |   |   |   |   |   |
|---|---|---|---|---|---|
| Instant parallel move in the SOFR and ten-year forwards, OAS and mortgage basis held. DV01 = (value at +25 bp less value at -25 bp) / 50. |   |   |   |   |   |
| Release 5.2, production |   |   |   |   |   |
| Shock bp | C30 \$ | G30 \$ | Total \$ | Change \$ | Change % |
| -100 | 366,665,351.92 | 141,960,079.17 | 508,625,431.09 | -56,503,876.90 | -0.1 |
| -50 | 385,493,118.80 | 152,025,934.78 | 537,519,053.57 | -27,610,254.41 | -0.0489 |
| -25 | 394,766,822.47 | 157,097,247.17 | 551,864,069.64 | -13,265,238.35 | -0.0235 |
| 0 | 403,325,114.13 | 161,804,193.86 | 565,129,307.99 | 0 | 0 |
| 25 | 410,822,695.25 | 165,931,732.95 | 576,754,428.20 | 11,625,120.21 | 0.0206 |
| 50 | 417,092,871.27 | 169,371,806.49 | 586,464,677.76 | 21,335,369.77 | 0.0378 |
| 100 | 426,050,424.66 | 174,258,728.73 | 600,309,153.38 | 35,179,845.40 | 0.0623 |
| DV01, \$ per bp | 321117 | 176690 | 497807 |   |   |
| Release 5.3, proposed |   |   |   |   |   |
| Shock bp | C30 \$ | G30 \$ | Total \$ | Change \$ | Change % |
| -100 | 349,063,773.94 | 131,220,644.55 | 480,284,418.49 | -86,229,112.02 | -0.1522 |
| -50 | 377,403,913.85 | 146,320,424.15 | 523,724,338.00 | -42,789,192.51 | -0.0755 |
| -25 | 391,688,314.94 | 154,209,175.41 | 545,897,490.35 | -20,616,040.16 | -0.0364 |
| 0 | 404,955,876.25 | 161,557,654.26 | 566,513,530.51 | 0 | 0 |
| 25 | 416,773,984.04 | 168,035,616.90 | 584,809,600.94 | 18,296,070.43 | 0.0323 |
| 50 | 427,048,671.19 | 173,521,751.24 | 600,570,422.43 | 34,056,891.92 | 0.0601 |
| 100 | 443,302,643.58 | 181,833,664.55 | 625,136,308.13 | 58,622,777.62 | 0.1035 |
| DV01, \$ per bp | 501713 | 276529 | 778242 |   |   |
| Change in the gain or loss shown, 5.3 against 5.2 (MRP-07 test 4.2) |   |   |   |   |   |
| Shock bp | 5.2 gain or loss \$ | 5.3 gain or loss \$ | Difference \$ | Difference % |   |
| -100 | -56,503,876.90 | -86,229,112.02 | -29,725,235.12 | 0.5261 |   |
| -50 | -27,610,254.41 | -42,789,192.51 | -15,178,938.10 | 0.5498 |   |
| -25 | -13,265,238.35 | -20,616,040.16 | -7,350,801.81 | 0.5541 |   |
| 25 | 11,625,120.21 | 18,296,070.43 | 6,670,950.22 | 0.5738 |   |
| 50 | 21,335,369.77 | 34,056,891.92 | 12,721,522.15 | 0.5963 |   |
| 100 | 35,179,845.40 | 58,622,777.62 | 23,442,932.22 | 0.6664 |   |
| DV01, \$ per bp | 497807 | 778242 | 280435 | 0.5633 |   |
| Hedge at 30 November 2026 |   |   |   |   |   |
|   | 5.2 | 5.3 |   |   |   |
| MSR DV01, \$ per bp | 497807 | 778242 |   |   |   |
| Hedge ratio (input) | 0.85 | 0.85 |   |   |   |
| Hedge target, \$ per bp | 423136 | 661506 |   |   |   |
| Hedge carried now (input) | 423000 | 423000 |   |   |   |
| Add to the hedge | 136.096 | 238506 |   |   |   |
| Hedge carried as share of DV01 | 0.8497 | 0.5435 |   |   |   |
| What the hedge leaves uncovered, using the 5.3 value change |   |   |   |   |   |
| Shock bp | MSR change \$ | Hedge now \$ | Net now \$ | Hedge at 5.3 target \$ | Net at target \$ |
| -100 | -86,229,112.02 | 42300000 | -43,929,112.02 | 66,150,588.00 | -20,078,524.02 |
| -50 | -42,789,192.51 | 21150000 | -21,639,192.51 | 33,075,294.00 | -9,713,898.51 |
| -25 | -20,616,040.16 | 10575000 | -10,041,040.16 | 16,537,647.00 | -4,078,393.16 |
| 25 | 18,296,070.43 | -10575000 | 7,721,070.43 | -16,537,647.00 | 1,758,423.43 |
| 50 | 34,056,891.92 | -21150000 | 12,906,891.92 | -33,075,294.00 | 981598 |
| 100 | 58,622,777.62 | -42300000 | 16,322,777.62 | -66,150,588.00 | -7,527,810.38 |
| The hedge is treated as linear: its DV01 does not change as rates move. The folder has no hedge positions, so this is an approximation. The MSR loses more when rates fall than it gains when they rise, so a large move in either direction still leaves a loss at the target. |   |   |   |   |   |
| Why a 50 bp fall costs more than the hedge returns |   |   |   |   |   |
| Piece | \$ |   |   |   |   |
| 5.2 understates DV01 | 11,925,294.00 |   |   |   |   |
| 15% left unhedged by choice | 5,836,816.59 |   |   |   |   |
| Curvature: loss grows faster than rates fall | 3,877,081.92 |   |   |   |   |
| Shortfall | 21,639,192.51 |   |   |   |   |
| Check: MSR loss less hedge gain | 21,639,192.51 |   |   |   |   |
| Sized on the 30 November book. The folder has no summer portfolio, MSR mark or hedge profit and loss, so this explains the pattern and does not reconcile the actual summer result. |   |   |   |   |   |

**Sheet: DV01 by band**

| DV01 and shocks by product and note-rate band |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| DV01 in \$ per bp. Shock columns are the change in fair value in \$. |   |   |   |   |   |   |   |
| Product | Note-rate band | DV01 5.2 | DV01 5.3 | Change | Share of 5.3 DV01 |   |   |
| C30 | below 4.00 | 536.487 | 28764 | 28227.5 | 0.037 |   |   |
| C30 | 4.00 to 5.49 | 16539.4 | 39744.2 | 23204.8 | 0.0511 |   |   |
| C30 | 5.50 to 6.49 | 105412 | 168591 | 63179.5 | 0.2166 |   |   |
| C30 | 6.50 and above | 198630 | 264614 | 65984.1 | 0.34 |   |   |
| C30 | All | 321117 | 501713 | 180596 | 0.6447 |   |   |
| G30 | below 4.00 | 2397.73 | 10005.9 | 7608.13 | 0.0129 |   |   |
| G30 | 4.00 to 5.49 | 2569.07 | 6272.69 | 3703.62 | 0.0081 |   |   |
| G30 | 5.50 to 6.49 | 97850.4 | 157361 | 59510.8 | 0.2022 |   |   |
| G30 | 6.50 and above | 73872.5 | 102889 | 29016.6 | 0.1322 |   |   |
| G30 | All | 176690 | 276529 | 99839.1 | 0.3553 |   |   |
| Total | All | 497807 | 778242 | 280435 | 1 |   |   |
| Change in fair value by shock, release 5.2 |   |   |   |   |   |   |   |
| Product | Note-rate band | -100 bp | -50 bp | -25 bp | +25 bp | +50 bp | +100 bp |
| C30 | below 4.00 | -831385 | -177219 | -45032.2 | -18207.8 | -81442.6 | -295060 |
| C30 | 4.00 to 5.49 | -2,925,234.82 | -1,095,930.12 | -473234 | 353736 | 613505 | 929772 |
| C30 | 5.50 to 6.49 | -13,988,546.14 | -6,302,118.65 | -2,899,550.41 | 2,371,028.06 | 4,247,810.43 | 6,788,370.29 |
| C30 | 6.50 and above | -18,914,596.52 | -10,256,727.30 | -5,140,475.08 | 4,791,024.77 | 8,987,884.33 | 15,302,228.65 |
| C30 | All | -36,659,762.21 | -17,831,995.33 | -8,558,291.66 | 7,497,581.12 | 13,767,757.14 | 22,725,310.53 |
| G30 | below 4.00 | -517374 | -173267 | -71174.3 | 48712.4 | 81388.8 | 115824 |
| G30 | 4.00 to 5.49 | -473775 | -171908 | -73644.9 | 54808.5 | 95418.5 | 147646 |
| G30 | 5.50 to 6.49 | -12,586,134.49 | -5,811,746.54 | -2,690,044.60 | 2,202,474.15 | 3,937,920.46 | 6,273,533.45 |
| G30 | 6.50 and above | -6,266,831.74 | -3,621,337.69 | -1,872,082.84 | 1,821,544.04 | 3,452,884.91 | 5,917,531.76 |
| G30 | All | -19,844,114.69 | -9,778,259.08 | -4,706,946.69 | 4,127,539.09 | 7,567,612.63 | 12,454,534.87 |
| Total | All | -56,503,876.90 | -27,610,254.41 | -13,265,238.35 | 11,625,120.21 | 21,335,369.77 | 35,179,845.40 |
| Change in fair value by shock, release 5.3 |   |   |   |   |   |   |   |
| Product | Note-rate band | -100 bp | -50 bp | -25 bp | +25 bp | +50 bp | +100 bp |
| C30 | below 4.00 | -5,299,601.94 | -1,952,452.46 | -833510 | 604689 | 1,026,567.25 | 1,471,786.03 |
| C30 | 4.00 to 5.49 | -5,751,471.79 | -2,401,281.47 | -1,091,223.76 | 895986 | 1,624,352.97 | 2,669,817.70 |
| C30 | 5.50 to 6.49 | -21,182,024.42 | -9,622,175.99 | -4,498,215.06 | 3,931,338.73 | 7,313,046.90 | 12,541,923.60 |
| C30 | 6.50 and above | -23,659,004.16 | -13,576,052.48 | -6,844,612.76 | 6,386,094.33 | 12,128,827.81 | 21,663,240.00 |
| C30 | All | -55,892,102.31 | -27,551,962.40 | -13,267,561.31 | 11,818,107.79 | 22,092,794.94 | 38,346,767.33 |
| G30 | below 4.00 | -1,732,945.32 | -653912 | -284379 | 215915 | 377327 | 582926 |
| G30 | 4.00 to 5.49 | -982450 | -389784 | -174086 | 139549 | 250418 | 405107 |
| G30 | 5.50 to 6.49 | -19,865,638.26 | -9,241,378.93 | -4,272,982.44 | 3,595,074.91 | 6,568,846.14 | 10,996,201.18 |
| G30 | 6.50 and above | -7,755,976.54 | -4,952,155.88 | -2,617,032.02 | 2,527,424.43 | 4,767,506.16 | 8,291,776.03 |
| G30 | All | -30,337,009.71 | -15,237,230.11 | -7,348,478.85 | 6,477,962.64 | 11,964,096.98 | 20,276,010.29 |
| Total | All | -86,229,112.02 | -42,789,192.51 | -20,616,040.16 | 18,296,070.43 | 34,056,891.92 | 58,622,777.62 |

**Sheet: Tests**

| MRP-07 impact tests and acceptance tests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Section 4 tests decide the tier. Section C tests come from the change request. |   |   |   |   |   |   |
| MRP-07 section 4: 5.3 as it would go into production, against 5.2 |   |   |   |   |   |   |
| Test | Measure | 5.2 | 5.3 | Change | Tier 1 if over | Met? |
| 4.1 | Total fair value, \$ | 565,129,307.99 | 566,513,530.51 | 0.0024 | 0.02 | No |
| 4.2 | DV01, \$ per bp | 497807 | 778242 | 0.5633 | 0.1 | Yes |
| 4.2 | Smallest change in any shock |   |   | 0.5261 | 0.1 | Yes |
| 4.2 | Largest change in any shock |   |   | 0.6664 | 0.1 | Yes |
| 4.3 | Largest band gain (G30, 4.00 to 5.49) | 12,404,932.29 | 13,282,289.78 | 0.0707 | 0.05 | Yes |
| 4.3 | Largest band loss (C30, 5.50 to 6.49) | 75,044,521.55 | 70,684,345.81 | -0.0581 | 0.05 | Yes |
| 4.4 | Behavioral driver or cash-flow source added or removed |   |   | Lock-in and two-month lag added; dials removed |   | Yes |
| Tier | Proposed: Tier 1. Tests 4.2, 4.3 and 4.4 are each met. |   |   |   |   |   |
| Acceptance test T1: 12-month actual over model SMM between 0.90 and 1.10 in every band |   |   |   |   |   |   |
| Product | Note-rate band | Actual CPR % | 5.3 model CPR % | 5.3 actual / model | 5.2 actual / model | 5.3 pass? |
| C30 | below 4.00 | 4.0343 | 4.1688 | 0.9671 | 0.5526 | Pass |
| C30 | 4.00 to 5.49 | 5.4288 | 5.2013 | 1.0449 | 0.7419 | Pass |
| C30 | 5.50 to 6.49 | 6.5368 | 6.2144 | 1.0535 | 1.1486 | Pass |
| C30 | 6.50 and above | 15.6537 | 15.7401 | 0.9941 | 1.43 | Pass |
| G30 | below 4.00 | 5.5462 | 5.6607 | 0.9792 | 0.6141 | Pass |
| G30 | 4.00 to 5.49 | 5.9187 | 6.1697 | 0.9582 | 0.6555 | Pass |
| G30 | 5.50 to 6.49 | 7.8449 | 7.9639 | 0.9845 | 1.0347 | Pass |
| G30 | 6.50 and above | 24.7988 | 24.8522 | 0.9975 | 1.5122 | Pass |
| T1 | December 2025 to November 2026. Dials are not in either model speed. |   |   |   |   | Pass |
| Acceptance test T2: 5.3 code with the 5.2 parameter file |   |   |   |   |   |   |
|   |   | 5.2 code \$ | 5.3 code \$ | Difference \$ |   | Result |
| T2 | Fair value, 30 November 2026 | 565,129,307.99 | 565,129,307.99 | 0 |   | Pass |
| cohort\_value.csv and risk.csv from the two runs are identical files. They also match the November close sheet: \$565,129,308 and DV01 of \$497,807. |   |   |   |   |   |   |
| Acceptance test T3: value and risk in under ten minutes |   |   |   |   |   |   |
|   |   | Value, seconds | Risk, seconds | Total, seconds | Limit, seconds | Result |
| T3 | One processor, 256 paths, all shocks | 2.9033 | 16.8207 | 19.7241 | 600 | Pass |

**Sheet: Calibration**

| OAS calibration to the Tallgrass marks, 30 November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One OAS for each product, set so that the UPB-weighted model value of the benchmark cohorts equals the UPB-weighted mid. Prices in percent of UPB. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cohort | Product | Note rate % | UPB \$ | Low | Mid | High | 5.2 as carried | Less mid | In range? | 5.3 | Less mid | In range? |
| C30-19Q2-3875 | C30 | 3.875 | 854411791 | 1.237 | 1.3 | 1.363 | 1.2825 | -0.0175 | Yes | 1.3019 | 0.0019 | Yes |
| C30-20Q3-2875 | C30 | 2.875 | 2356493206 | 1.284 | 1.35 | 1.418 | 1.3171 | -0.0329 | Yes | 1.3601 | 0.0101 | Yes |
| C30-21Q2-2750 | C30 | 2.75 | 2093571230 | 1.361 | 1.423 | 1.479 | 1.3453 | -0.0777 | No | 1.392 | -0.031 | Yes |
| C30-21Q4-3375 | C30 | 3.375 | 1029273893 | 1.315 | 1.369 | 1.423 | 1.3599 | -0.0091 | Yes | 1.3946 | 0.0256 | Yes |
| C30-22Q2-4875 | C30 | 4.875 | 1160222196 | 1.304 | 1.351 | 1.396 | 1.2989 | -0.0521 | No | 1.3526 | 0.0016 | Yes |
| C30-22Q4-6250 | C30 | 6.25 | 653452428 | 1.047 | 1.092 | 1.14 | 1.1805 | 0.0885 | No | 1.0935 | 0.0015 | Yes |
| C30-23Q2-6750 | C30 | 6.75 | 840533901 | 0.927 | 0.967 | 1.004 | 0.9936 | 0.0266 | Yes | 0.9653 | -0.0017 | Yes |
| C30-24Q2-6500 | C30 | 6.5 | 1069871837 | 1.025 | 1.062 | 1.1 | 1.0631 | 0.0011 | Yes | 1.0496 | -0.0124 | Yes |
| C30-25Q2-7000 | C30 | 7 | 911596531 | 0.874 | 0.906 | 0.94 | 0.9669 | 0.0609 | No | 0.916 | 0.01 | Yes |
| C30-25Q4-6000 | C30 | 6 | 1202295309 | 1.163 | 1.227 | 1.287 | 1.303 | 0.076 | No | 1.2419 | 0.0149 | Yes |
| C30, UPB-weighted |   |   | 12171722322 | 1.1957 | 1.2497 | 1.3028 | 1.2418 | -0.0079 | 5 of 10 | 1.2499 | 0.0002 | 10 of 10 |
| G30-19Q3-3625 | G30 | 3.625 | 384788713 | 1.258 | 1.318 | 1.383 | 1.2817 | -0.0363 | Yes | 1.325 | 0.007 | Yes |
| G30-20Q3-2750 | G30 | 2.75 | 1149559237 | 1.359 | 1.413 | 1.471 | 1.3333 | -0.0797 | No | 1.3944 | -0.0186 | Yes |
| G30-21Q2-3125 | G30 | 3.125 | 593892510 | 1.339 | 1.397 | 1.45 | 1.3444 | -0.0526 | Yes | 1.401 | 0.004 | Yes |
| G30-22Q4-6000 | G30 | 6 | 500258287 | 1.128 | 1.189 | 1.253 | 1.2343 | 0.0453 | Yes | 1.1846 | -0.0044 | Yes |
| G30-23Q3-6500 | G30 | 6.5 | 659067346 | 0.963 | 1.014 | 1.06 | 1.0448 | 0.0308 | Yes | 1.0324 | 0.0184 | Yes |
| G30-24Q2-6875 | G30 | 6.875 | 558337505 | 0.845 | 0.889 | 0.933 | 0.9505 | 0.0615 | No | 0.9057 | 0.0167 | Yes |
| G30-25Q4-5750 | G30 | 5.75 | 867571186 | 1.28 | 1.335 | 1.389 | 1.3528 | 0.0178 | Yes | 1.3307 | -0.0043 | Yes |
| G30, UPB-weighted |   |   | 4713474784 | 1.1929 | 1.2472 | 1.3017 | 1.2379 | -0.0093 | 5 of 7 | 1.2471 | -0.0002 | 7 of 7 |
| OAS, bp |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | 5.2 as carried | 5.2 on Nov marks | 5.3 exact | 5.3 set |   |   |   |   |   |   |   |   |
| C30 | 545 | 529.833 | 631.311 | 631 |   |   |   |   |   |   |   |   |
| G30 | 820 | 798.291 | 899.579 | 900 |   |   |   |   |   |   |   |   |
| Is 5.2 materially wrong in total? (MRP-07 section 7 threshold: \$8.0 million) |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   |   | \$ |   |   |   |   |   |   |   |   |   |
| 5.2 as carried |   |   | 565,129,307.99 |   |   |   |   |   |   |   |   |   |
| 5.2 with OAS reset to the November marks |   |   | 568,899,469.61 |   |   |   |   |   |   |   |   |   |
| Difference |   |   | 3,770,161.62 |   |   |   |   |   |   |   |   |   |
| 5.3 less 5.2 as carried |   |   | 1,384,222.52 |   |   |   |   |   |   |   |   |   |
| Threshold |   |   | 8000000 |   |   |   |   |   |   |   |   |   |
| Against the benchmark prices 5.2 is short by less than \$8.0 million in total, so the freeze exception is not available. It is wrong in the mix: it undervalues the lowest-rate loans and overvalues most loans near and above the market rate, and the two roughly offset. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Parameters**

| Parameters, 5.2 beside 5.3 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The 90% range comes from 40 refits on resampled history (blocks of three calendar months). |   |   |   |   |   |   |   |
| Parameter | C30 5.2 | C30 5.3 | C30 90% range | G30 5.2 | G30 5.3 | G30 90% range | Note |
| Turnover CPR | 0.072 | 0.0911 | 0.0828 to 0.0975 | 0.089 | 0.1037 | 0.0967 to 0.1118 | Refit. Now the speed of a loan at or above the market rate, before seasonality |
| Lock-in, largest reduction | none | 0.576 | 0.551 to 0.603 | none | 0.488 | 0.469 to 0.518 | New. Share of turnover lost when the note rate is far below market |
| Lock-in, scale in points | none | 0.974 | 0.817 to 1.243 | none | 1.018 | 0.740 to 1.447 | New. Gap at which 63% of the reduction is reached |
| Refinance maximum CPR | 0.22 | 0.544 | 0.474 to 0.589 | 0.26 | 0.661 | 0.588 to 0.752 | Refit |
| S-curve midpoint, points | 0.8 | 0.84 | 0.787 to 0.870 | 0.65 | 0.675 | 0.619 to 0.729 | Refit |
| S-curve width, points | 0.36 | 0.243 | 0.226 to 0.255 | 0.34 | 0.217 | 0.192 to 0.231 | Refit |
| Burnout floor | 0.6 | 0.215 | 0.049 to 0.283 | 0.6 | 0.286 | 0.213 to 0.365 | Refit |
| Burnout rate | 0.015 | 0.0326 | 0.0195 to 0.0422 | 0.015 | 0.0467 | 0.0333 to 0.0626 | Refit |
| Turnover ramp, months | 30 | 30 |   | 24 | 24 |   | Not refit (documentation, section 4) |
| Refinance ramp, months | 7 | 7 |   | 7 | 7 |   | Not refit (documentation, section 4) |
| Seasonality, 12 factors | as 5.2 | unchanged |   | as 5.2 | unchanged |   | Not refit (documentation, section 4) |
| Rate lag, months | 0 | 2 |   | 0 | 2 |   | New. Speeds respond to the offered rate two months earlier |
| OAS, bp | 545 | 631 |   | 820 | 900 |   | 5.2 set on 30 Sep marks; 5.3 set on 30 Nov marks |
| Dial, below 4.00% | 0.8 | removed |   | 0.85 | removed |   | The refit now does this job. Keeping both would count it twice |
| Dial, 6.50% and above | 1.2 | removed |   | 1.2 | removed |   | Same |
| Rates, cash flows, shocks | as 5.2 | unchanged |   | as 5.2 | unchanged |   | Same volatility, mean reversion, paths, seed, fee, cost and escrow inputs |

**Sheet: Estimation evidence**

| How the speeds were estimated and tested |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Balance-weighted least squares of actual on model SMM. Servicing sold is left out of both sides. |   |   |   |   |   |   |   |
| Which month's rate drives payoffs? Fit error (root mean square SMM, %) by lag, full history |   |   |   |   |   |   |   |
| Lag in months | 0 (as 5.2) | 1 | 2 (chosen) | 3 | 4 |   |   |
| C30 | 0.2855 | 0.227 | 0.1829 | 0.2464 | 0.3193 |   |   |
| G30 | 0.4191 | 0.3295 | 0.2206 | 0.3613 | 0.4668 |   |   |
| Alternative fits |   |   |   |   |   |   |   |
|   | 5.2 (production) | 24 months, no lag (as requested) | 24 months, two-month lag | Full history, no lag | 5.3: full history, two-month lag | Holdout: 5.3 method on history to Nov 2024 |   |
| Window | Jan 22 - Jun 23 | Dec 24 - Nov 26 | Dec 24 - Nov 26 | Jan 19 - Nov 26 | Jan 19 - Nov 26 | Jan 19 - Nov 24 |   |
| Cohort-months | 518 | 1196 | 1196 | 2862 | 2862 | 1666 |   |
| with note rate over 0.50 points above market | 21 | 105 | 105 | 465 | 465 | 360 |   |
| with note rate over 1.00 points above market | 6 | 6 | 6 | 224 | 224 | 218 |   |
| C30 refinance maximum CPR | 0.22 | 0.274 | 0.622 | 0.423 | 0.544 | 0.533 |   |
| C30 burnout floor | 0.6 | 1 | 0.407 | 0 | 0.215 | 0.197 |   |
| G30 refinance maximum CPR | 0.26 | 0.252 | 0.57 | 0.515 | 0.661 | 0.662 |   |
| G30 burnout floor | 0.6 | 1 | 0.628 | 0 | 0.286 | 0.275 |   |
| T1 range, lowest band | 0.5526 | 0.9244 | 0.9576 | 0.895 | 0.9582 | 0.9609 |   |
| T1 range, highest band | 1.5122 | 1.0819 | 1.0298 | 1.0569 | 1.0535 | 1.0726 |   |
| Actual / model SMM, all loans, last 24 months | 0.8877 | 1.0003 | 0.9975 | 0.9649 | 0.9946 | 0.994 |   |
| 2020-21, over 0.50 points above market: C30 | 1.6988 | 1.1375 | 1.0548 | 1.0089 | 1.0107 | 1.0069 |   |
| 2020-21, over 0.50 points above market: G30 | 1.7466 | 1.3023 | 1.0295 | 1.0128 | 1.0102 | 1.0055 |   |
| Last 24 months, over 0.50 points: C30 | 1.4452 | 1.0124 | 0.9997 | 0.9675 | 0.9888 | 0.9875 |   |
| Last 24 months, over 0.50 points: G30 | 1.5153 | 1.0202 | 1.0097 | 0.9925 | 0.9962 | 0.9843 |   |
| Sep-Nov 2026, 6.50% and above: C30 | 1.8882 | 1.3754 | 0.9886 | 1.3386 | 0.9782 | 0.9761 |   |
| Sep-Nov 2026, 6.50% and above: G30 | 2.0556 | 1.4344 | 1.0115 | 1.4203 | 0.9851 | 0.9764 |   |
| OAS C30 / G30, bp | 545 / 820 | 618 / 895 | 615 / 864 | 602 / 865 | 631 / 900 | 634 / 897 |   |
| Fair value, \$ | 565,129,307.99 | 565,790,652.11 | 565,828,819.90 | 565,833,588.21 | 566,513,530.51 | 566,621,552.74 |   |
| DV01, \$ per bp | 497807 | 810157 | 829692 | 799913 | 778242 | 778396 |   |
| Change at -100 bp, \$ | -56,503,876.90 | -85,463,870.95 | -91,430,490.77 | -87,787,788.12 | -86,229,112.02 | -85,820,304.42 |   |
| The requested window passes T1 and its DV01 is close to that of 5.3. It was not used because it finds no burnout at all (floor of 1.00), because it has little data on loans well above market, and because it still misses the September to November speeds that prompted the request. The missing piece … |   |   |   |   |   |   |   |
| Holdout: the 5.3 method fitted only on data to November 2024 predicts the next 24 months, including the 2026 rally, within about 2%. That is the main evidence that using 2020 and 2021 does not distort the fit for today's loans. |   |   |   |   |   |   |   |
| Cohort-months above market are counted on the same month's rate, as the documentation counts them. Dials are not in any of the speeds on this sheet. |   |   |   |   |   |   |   |
| Every alternative column has its own OAS calibrated to the November marks by the same method. 5.2 is shown with its production OAS. |   |   |   |   |   |   |   |
| Refinance share of payoffs, checked against the retention desk, November 2025 to October 2026, \$ million |   |   |   |   |   |   |   |
|   | 5.3 model | Retention desk | Difference |   |   |   |   |
| C30 | 945.646 | 936.5 | 0.0098 |   |   |   |   |
| G30 | 650.838 | 630.2 | 0.0327 |   |   |   |   |
| The desk's refinance payoffs were not used in the fit. The close match supports the split between turnover and refinancing. |   |   |   |   |   |   |   |
| Uncertainty in the 5.3 results |   |   |   |   |   |   |   |
|   | Low | Central | High |   |   |   |   |
| DV01, \$ per bp, 5th to 95th percentile of 40 refits | 766119 | 778242 | 793915 |   |   |   |   |
| Fair value, \$, same refits | 566,337,317.65 | 566,513,530.51 | 566,734,313.51 |   |   |   |   |
| Change at -50 bp, \$, same refits | -43,562,930.45 | -42,789,192.51 | -42,059,228.45 |   |   |   |   |
| DV01 5.3, four other seeds at 1,024 paths | 760200 | 778242 | 772563 |   |   |   |   |
| DV01 5.2, four other seeds at 1,024 paths | 484906 | 497807 | 492488 |   |   |   |   |
| DV01 5.3 less 5.2, same seeds | 275294 | 280435 | 280075 |   |   |   |   |
| Monthly speeds, loans at 6.50% and above |   |   |   |   |   |   |   |
| Month | Par rate % | C30 actual CPR % | C30 5.2 CPR % | C30 5.3 CPR % | G30 actual CPR % | G30 5.2 CPR % | G30 5.3 CPR % |
| 2024-12 | 6.744 | 8.9287 | 4.6993 | 8.9884 | 13.9486 | 8.4777 | 16.3967 |
| 2025-01 | 7.011 | 3.8881 | 3.3522 | 3.9822 | 5.8778 | 5.9213 | 6.6213 |
| 2025-02 | 6.846 | 5.781 | 4.2809 | 5.2731 | 8.5108 | 7.2929 | 8.6391 |
| 2025-03 | 6.675 | 4.4277 | 6.0956 | 4.4518 | 6.9329 | 10.134 | 7.306 |
| 2025-04 | 6.769 | 6.1788 | 6.0436 | 6.0315 | 5.9581 | 7.9813 | 7.6107 |
| 2025-05 | 6.854 | 7.7264 | 6.2871 | 8.4495 | 12.2641 | 8.4755 | 10.9136 |
| 2025-06 | 6.891 | 6.089 | 4.9998 | 6.1203 | 9.1093 | 9.0618 | 10.3975 |
| 2025-07 | 6.765 | 5.8486 | 5.6738 | 5.7276 | 9.996 | 10.019 | 9.6012 |
| 2025-08 | 6.655 | 5.5007 | 6.5892 | 5.8449 | 9.1763 | 11.3802 | 9.6766 |
| 2025-09 | 6.431 | 5.7962 | 8.0487 | 6.409 | 10.1766 | 13.4365 | 10.4164 |
| 2025-10 | 6.381 | 6.4277 | 8.864 | 7.7478 | 11.8956 | 14.4411 | 12.4307 |
| 2025-11 | 6.4 | 11.3788 | 8.7693 | 11.3498 | 17.76 | 13.788 | 18.2396 |

… (12 more rows in the original file)

**Sheet: Bridge**

| What drives the change, one step at a time |   |   |   |   |
|---|---|---|---|---|
| Each step is added to the one above. The order is a choice; a different order would move amounts between steps but not the totals. |   |   |   |   |
| Step | Fair value \$ | Step change \$ | DV01 \$ per bp | Step change |
| 5.2 as carried, with dials | 565,129,307.99 |   | 497807 |   |
| Remove the dials | 560,608,818.25 | -4,520,489.73 | 493008 | -4798.85 |
| Refit turnover and add lock-in | 598,632,732.08 | 38,023,913.83 | 670465 | 177457 |
| Refit the S-curve and burnout | 584,570,854.45 | -14,061,877.63 | 869884 | 199419 |
| Use the offered rate two months earlier | 586,359,506.44 | 1,788,651.99 | 812788 | -57095.8 |
| Set OAS to the November marks (631 / 900 bp) | 566,513,530.51 | -19,845,975.93 | 778242 | -34545.9 |
| 5.3, total change | 566,513,530.51 | 1,384,222.52 | 778242 | 280435 |
| The \$21.2 million difference before the OAS step is not a gain. It is what 5.3 would show if it kept a spread that was set for a different prepayment model. Once each model is tied to the benchmark prices, the totals are \$1.4 million apart. |   |   |   |   |

**Sheet: Retention (item 3)**

| Item 3: size of the retention request |   |   |   |
|---|---|---|---|
| Not in release 5.3 or in any fair value in this workbook. Sized so that the committee can see what is being declined. |   |   |   |
|   | 5.3 without retention | Retention added, OAS unchanged | Retention added, OAS reset to marks |
| Fair value, \$ | 566,513,530.51 | 581,455,117.49 | 567,864,018.92 |
| Difference from 5.3, \$ |   | 14,941,586.98 | 1,350,488.41 |
| DV01, \$ per bp | 778242 | 640574 | 617584 |
| Difference from 5.3 |   | -137669 | -160658 |
| OAS C30 / G30, bp | 631 / 900 | 631 / 900 | 681 / 989 |
| Input | C30 | G30 |   |
| Refinance payoffs, \$ million | 936.5 | 630.2 |   |
| Refinanced with Kinzie, \$ million | 290.3 | 226.9 |   |
| Retention | 0.31 | 0.36 |   |
| Value per dollar won back | 0.009 | 0.009 |   |
| Method: on each rate path, refinance payoffs in the month x retention x 0.90%, discounted like the servicing cash flows. Refinance payoffs exclude turnover and curtailment. |   |   |   |
| Why it is left out. (1) Fair value is the price a market participant would pay. These are our own retention rate and our own gain on sale. (2) The Tallgrass mids come from bids that already carry each bidder's view of retention, and OAS is set to those mids. Adding ours on top counts retention … |   |   |   |
| The 0.90% also includes the new servicing right, which is recorded as an asset when the new loan is sold. |   |   |   |
| The income is real for the company and it does rise when rates fall. It can be reported beside the MSR and the hedge as a separate management line. |   |   |   |

**Sheet: Assumptions and limits**

| Assumptions and limits |   |
|---|---|
| 1 | 5.3 is run as it would go into production: no dials, OAS set to the 30 November Tallgrass mids. 5.2 is run as it is in production: dials on, OAS 545 / 820 bp. |
| 2 | History from January 2019 to November 2026 is used in full, with balance weights. Seasonality and both ramps are not refit because the documentation holds them between annual reviews. |
| 3 | The two-month lag is the same for both products. In the projection, the first two months use offered rates already observed (October 6.238%, November 6.298%), so a shock does not change them. |
| 4 | cum\_itm is kept as the warehouse defines it, through the valuation month and without a lag, in both the fit and the projection. |
| 5 | Lock-in takes an exponential form. A straight-line form with a cap fits almost as well. |
| 6 | OAS is set in whole basis points. The exact solutions are on the Calibration sheet. |
| 7 | The same random seed and 256 paths are used in both releases. With four other seeds and 1,024 paths both DV01s come out slightly lower, and the gap between them hardly changes. |
| 8 | The hedge is treated as linear, and the 85% ratio is taken as Secondary Marketing's policy. No hedge positions were in the folder. |
| 9 | Not tested: Tallgrass mids moved very little between 30 September and 30 November (C30 down 0.2%, G30 down 0.5%, UPB-weighted on benchmark cohorts) while the monthly average par rate rose from 6.05% to 6.30%. Either DV01 alone would suggest a rise. There is no 30 September tape or curve in the … |
| 10 | Not refit or reviewed: volatility, mortgage basis, servicing cost, escrow, delinquency. One par rate drives both products. |
| 11 | The offered-rate basis uses the November average par rate against the 30 November swap rate, as in 5.2. |
| 12 | Business days exclude 25 December and 1 January. MRP-07 does not list company holidays. |

## msr\_val\_v5.3.py

[Open the file](output/msr_val_v5.3.py) · Python code, 19 KB

```
#!/usr/bin/env python3
"""
msr_val.py  --  Kinzie Home Mortgage Corporation, MSR Valuation
Monte Carlo OAS valuation of the owned servicing portfolio (C30 and G30).

Release 5.3   2026-12-11   Change request MCR-2026-014

Usage
    python msr_val_v5.3.py value --params params_v5.3.json --dir . --out out/
    python msr_val_v5.3.py risk  --params params_v5.3.json --dir . --out out/
    python msr_val_v5.3.py track --params params_v5.3.json --dir . --out out/ --months 12

value   fair value by cohort, written to cohort_value.csv
risk    parallel shock table at constant OAS, written to risk.csv;
        shocks and DV01 by product and note-rate band, written to risk_band.csv
track   model against actual speeds, written to tracking.csv

Two further modes reproduce the settings in the parameter file. They print and
write their results and never change the parameter file. They need scipy, and
calibrate needs openpyxl; value, risk and track need neither.

    python msr_val_v5.3.py fit       --params params_v5.3.json --dir . --out out/
    python msr_val_v5.3.py calibrate --params params_v5.3.json --dir . --out out/ \
                                     --marks Tallgrass_benchmark_marks_2026-11-30.xlsx

fit        prepayment parameters from speed_history.csv, written to fit.json
calibrate  OAS by product against the benchmark marks, written to
           calibration.csv and oas.json

A 5.2 parameter file runs unchanged and returns the 5.2 values: every 5.3
feature is off when its parameter is absent.

Change history
    4.0   2019-02   R. Osei     rewrite from the SAS model
    4.3   2020-06   R. Osei     burnout state (cum_itm) added, read from the warehouse tape
    5.0   2021-11   O. Tran     Monte Carlo rates replace the single forward path
    5.1   2022-09   O. Tran     delinquency cost split out from performing cost
    5.2   2023-08   O. Tran     turnover and S-curve refit, trailing 18 months to June 2023
    5.2   2025-04   J. Mitchell dials added to params file (no code release, config only)
    5.3   2026-12   MCR-2026-014
                    - lock-in term on turnover (lockin_max, lockin_scale)
                    - offered rate enters speeds with a lag (rate_lag_months)
                    - DV01 and shocks by product and note-rate band
                    - fit and calibrate modes added
                    - dials still supported for the 5.2 file, not used in the 5.3 file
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


def lagged_rate_paths(mtg, rates_hist, asof_m, lag):
    """
    Rate that drives prepayments in each projection month: the offered rate
    `lag` months earlier. Projection month 1 is asof_m + 1, so with a lag of two
    the first two months use offered rates already observed on the valuation
    date. A rate shock does not change those months.
    """
    if lag == 0:
        return mtg
    hist = dict(zip(rates_hist["m"], rates_hist["par_rate_pct"]))
    out = np.empty_like(mtg)
    out[:, lag:] = mtg[:, :-lag]
    for t in range(lag):
        out[:, t] = hist[asof_m + 1 + t - lag]
    return out


# --------------------------------------------------------------------------
# prepayments
# --------------------------------------------------------------------------
def turnover_smm(age, cal_month, pp):
    base = cpr_to_smm(pp["turnover_cpr"])
    ramp = np.minimum(age / pp["turnover_ramp_months"], 1.0)
    seas = np.asarray(pp["seasonality"])[cal_month]
    return base * ramp * seas


def lockin_factor(incentive, pp):
    """
    Share of turnover that remains when the note rate is below the market rate.
    1 at or above the market, falling towards 1 - lockin_max as the gap widens.
    """
    k = pp.get("lockin_max", 0.0)
    if k == 0.0:
        return 1.0
    gap = np.maximum(-incentive, 0.0)
    return 1.0 - k * (1.0 - np.exp(-gap / pp["lockin_scale"]))


def refi_smm(incentive, age, cum_itm, pp):
    """incentive and cum_itm in percentage points."""
    s = 1.0 / (1.0 + np.exp(-(incentive - pp["refi_mid"]) / pp["refi_width"]))
    burn = pp["burn_floor"] + (1.0 - pp["burn_floor"]) * np.exp(-pp["burn_rate"] * cum_itm)
    ramp = np.minimum(age / pp["refi_ramp_months"], 1.0)
    return cpr_to_smm(pp["refi_max_cpr"] * s * burn * ramp)


def core_smm(note, mtg_rate, age, cal_month, cum_itm, pp):
    """
    Single-month mortality for one product. Arrays broadcast.
    mtg_rate is the rate after any lag.
    """
    incentive = note - mtg_rate
    t = turnover_smm(age, cal_month, pp) * lockin_factor(incentive, pp)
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
def cohort_cashflows(row, asof_m, short, mtg, drive, p):
    """
    Net servicing cash flow per $1 of current UPB, paths x months.
    mtg is the offered rate each month and builds cum_itm; drive is the lagged
    rate that sets the month's speed.
    """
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
        smm = core_smm(note, drive[:, t], age0 + t + 1, cal, cum, pp) * mult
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
    drive = lagged_rate_paths(mtg, rates, asof_m, p.get("rate_lag_months", 0))
    out = []
    for _, row in tape.iterrows():
        flows, surv = cohort_cashflows(row, asof_m, short, mtg, drive, p)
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


def note_band(note, p):
    """Note-rate band of the tracking report."""
    return pd.cut(note, p["track_bands"], right=False).astype(str)


def run_risk(tape, curve, rates, p, asof):
    """
    Parallel shocks to the 1-month and 10-year forwards, OAS held.
    Returns the shock table, total DV01, and the same by product and band.
    """
    shocks = p["risk"]["shocks_bp"]
    b = p["risk"]["dv01_bump_bp"]
    res, band = {}, {}
    for s in sorted(set(shocks) | {0, b, -b}):
        v = value_portfolio(tape, curve, rates, p, asof, s)
        res[s] = v.groupby("product")["fair_value"].sum()
        v["band"] = note_band(v["note_rate"], p)
        band[s] = v.groupby(["product", "band"])["fair_value"].sum()
    df = pd.DataFrame(res).T
    df.index.name = "shock_bp"
    df["total"] = df.sum(axis=1)
    df["change"] = df["total"] - df.loc[0, "total"]
    df["pct_change"] = 100.0 * df["change"] / df.loc[0, "total"]
    dv01 = (df.loc[b, "total"] - df.loc[-b, "total"]) / (2.0 * b)
    bd = pd.DataFrame(band)
    bd.insert(0, "dv01", (bd[b] - bd[-b]) / (2.0 * b))
    bd.columns = ["dv01"] + [f"fv_{s:+d}" if s else "fv_0" for s in band]
    return df, dv01, bd.reset_index()


# --------------------------------------------------------------------------
# tracking
# --------------------------------------------------------------------------
def actual_smm(h):
    """Voluntary payoffs and curtailments over balance after scheduled principal."""
    base = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    return (h["paid_in_full"] + h["curtailment"]) / base


def load_history(folder, rates, lag):
    """Speed history with the state the prepayment function needs."""
    h = pd.read_csv(os.path.join(folder, "speed_history.csv"))
    h["m"] = h["month"].map(month_index)
    h["orig"] = h["orig_month"].map(month_index)
    h["age"] = h["m"] - h["orig"]
    rate = dict(zip(rates["m"], rates["par_rate_pct"]))
    h["drive_rate"] = [rate[m - lag] for m in h["m"]]
    h["cum_itm"] = [sum(max(n - rate[k], 0.0) for k in range(o + 1, m))
                    for n, o, m in zip(h["note_rate"], h["orig"], h["m"])]
    h["actual_smm"] = actual_smm(h)
    h["w"] = h["beg_upb"] - h["sched_prin"] - h["svc_sold_upb"]
    return h


def history_smm(h, pp):
    """Fitted SMM for history rows of one product."""
    return core_smm(h["note_rate"].to_numpy(), h["drive_rate"].to_numpy(),
                    h["age"].to_numpy(), h["m"].to_numpy() % 12,
                    h["cum_itm"].to_numpy(), pp)


def run_tracking(folder, rates, p, months):
    h = load_history(folder, rates, p.get("rate_lag_months", 0))
    h["model_smm"] = 0.0
    for product, g in h.groupby("product"):
        h.loc[g.index, "model_smm"] = history_smm(g, p["prepay"][product])
    last = h["m"].max()
    h = h[h["m"] > last - months].copy()
    h["band"] = note_band(h["note_rate"], p)
    h["a"], h["b"] = h["actual_smm"] * h["w"], h["model_smm"] * h["w"]
    g = h.groupby(["product", "band"])[["w", "a", "b"]].sum()
    g["actual_cpr"] = 100 * smm_to_cpr(g["a"] / g["w"])
    g["model_cpr"] = 100 * smm_to_cpr(g["b"] / g["w"])
    g["actual_over_model"] = g["a"] / g["b"]
    return g[["actual_cpr", "model_cpr", "actual_over_model"]].reset_index(), h


# --------------------------------------------------------------------------
# estimation and calibration (developer modes)
# --------------------------------------------------------------------------
FIT_NAMES = ["turnover_cpr", "lockin_max", "lockin_scale", "refi_max_cpr",
             "refi_mid", "refi_width", "burn_floor", "burn_rate"]
FIT_START = [0.08, 0.5, 1.0, 0.4, 0.6, 0.3, 0.4, 0.02]
FIT_LOW = [0.01, 0.0, 0.05, 0.02, -1.0, 0.02, 0.0, 0.0]
FIT_HIGH = [0.30, 1.0, 10.0, 0.95, 3.0, 1.5, 1.0, 0.5]
FIT_SCALE = [0.01, 0.1, 0.3, 0.05, 0.1, 0.05, 0.1, 0.005]


def fit_prepay(h, pp):
    """
    Balance-weighted least squares of actual on fitted SMM for one product.
    Seasonality and both ramps are held at the values in pp.
    Returns the fitted parameters and the weighted root mean square error of SMM.
    """
    from scipy.optimize import least_squares
    w = np.sqrt(h["w"].to_numpy() / h["w"].mean())
    act = h["actual_smm"].to_numpy()

    def resid(x):
        return 1e3 * w * (act - history_smm(h, {**pp, **dict(zip(FIT_NAMES, x))}))

    sol = least_squares(resid, FIT_START, bounds=(FIT_LOW, FIT_HIGH), x_scale=FIT_SCALE)
    return dict(zip(FIT_NAMES, map(float, sol.x))), float(np.sqrt(np.mean(sol.fun ** 2)) / 1e3)


def run_fit(folder, rates, p):
    f = p["fit"]
    h = load_history(folder, rates, p.get("rate_lag_months", 0))
    h = h[(h["m"] >= month_index(f["window_start"])) & (h["m"] <= month_index(f["window_end"]))]
    out = {}
    for product, g in h.groupby("product"):
        x, rmse = fit_prepay(g, p["prepay"][product])
        deep = int((g["note_rate"] - g["drive_rate"] > 0.5).sum())
        out[product] = {**x, "rmse_smm": rmse, "cohort_months": len(g),
                        "cohort_months_incentive_over_0.50": deep}
    return out


def run_calibrate(tape, curve, rates, p, asof, marks_file):
    """
    OAS by product, whole basis points, at which the UPB-weighted modeled value
    of the benchmark cohorts equals the UPB-weighted mid (documentation, 6).
    """
    from scipy.optimize import brentq
    marks = pd.read_excel(marks_file, sheet_name="Marks", header=4).dropna(subset=["Mid"])
    marks = marks.set_index("Cohort")
    b = tape[tape["cohort_id"].isin(marks.index)]
    if len(b) != len(marks):
        raise ValueError("benchmark cohort missing from the tape")
    short, ten = simulate_rates(curve, p)
    mtg = mortgage_rate_paths(ten, rates, curve)
    asof_m = month_index(asof)
    drive = lagged_rate_paths(mtg, rates, asof_m, p.get("rate_lag_months", 0))
    oas, rows = {}, []
    for product, g in b.groupby("product"):
        flows = [cohort_cashflows(r, asof_m, short, mtg, drive, p)[0] for _, r in g.iterrows()]
        upb = g["upb"].to_numpy()
        mid = marks.loc[g["cohort_id"], "Mid"].to_numpy()

        def price(o):
            return 100.0 * np.array([present_value(x, short, o) for x in flows])

        exact = brentq(lambda o: ((price(o) - mid) * upb).sum(), -500.0, 5000.0)
        oas[product] = {"exact_bp": float(exact), "set_bp": int(round(exact))}
        for cid, u, m, v in zip(g["cohort_id"], upb, mid, price(oas[product]["set_bp"])):
            k = marks.loc[cid]
            rows.append({"cohort_id": cid, "product": product, "note_rate": k["Note rate %"],
                         "upb": u, "low": k["Low"], "mid": m, "high": k["High"],
                         "model": v, "model_less_mid": v - m,
                         "in_range": bool(k["Low"] <= v <= k["High"])})
    return oas, pd.DataFrame(rows)


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["value", "risk", "track", "fit", "calibrate"])
    ap.add_argument("--params", required=True)
    ap.add_argument("--dir", default=".")
    ap.add_argument("--asof", default="2026-11-30")
    ap.add_argument("--out", default="out")
    ap.add_argument("--months", type=int, default=12)
    ap.add_argument("--marks", help="benchmark marks workbook, for calibrate")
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
        df, dv01, bd = run_risk(tape, curve, rates, p, a.asof)
        df.to_csv(os.path.join(a.out, "risk.csv"))
        bd.to_csv(os.path.join(a.out, "risk_band.csv"), index=False)
        print(df.round(2).to_string())
        print(f"DV01 {dv01:,.0f}")
        print(bd[["product", "band", "fv_0", "dv01"]].round(0).to_string(index=False))
    elif a.mode == "fit":
        out = run_fit(a.dir, rates, p)
        with open(os.path.join(a.out, "fit.json"), "w") as fh:
            json.dump(out, fh, indent=2)
        print(json.dumps(out, indent=2))
    elif a.mode == "calibrate":
        if not a.marks:
            ap.error("calibrate needs --marks")
        oas, t = run_calibrate(tape, curve, rates, p, a.asof, a.marks)
        t.to_csv(os.path.join(a.out, "calibration.csv"), index=False)
        with open(os.path.join(a.out, "oas.json"), "w") as fh:
            json.dump(oas, fh, indent=2)
        print(t.round(4).to_string(index=False))
        print(json.dumps(oas, indent=2))
    else:
        g, _ = run_tracking(a.dir, rates, p, a.months)
        g.to_csv(os.path.join(a.out, "tracking.csv"), index=False)
        print(g.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
```

## params\_v5.3.json

[Open the file](output/params_v5.3.json) · JSON data, 2 KB

```
{
  "release": "5.3",
  "config_date": "2026-12-11",
  "change_request": "MCR-2026-014",
  "rates": {
    "hw_mean_reversion": 0.03,
    "hw_vol": 0.0084,
    "paths": 256,
    "seed": 5200
  },
  "oas_bp": {
    "C30": 631,
    "G30": 900
  },
  "oas_set": "2026-11-30",
  "rate_lag_months": 2,
  "prepay": {
    "C30": {
      "turnover_cpr": 0.0911,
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
      "lockin_max": 0.576,
      "lockin_scale": 0.974,
      "refi_max_cpr": 0.544,
      "refi_mid": 0.84,
      "refi_width": 0.243,
      "refi_ramp_months": 7,
      "burn_floor": 0.215,
      "burn_rate": 0.0326
    },
    "G30": {
      "turnover_cpr": 0.1037,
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
      "lockin_max": 0.488,
      "lockin_scale": 1.018,
      "refi_max_cpr": 0.661,
      "refi_mid": 0.675,
      "refi_width": 0.217,
      "refi_ramp_months": 7,
      "burn_floor": 0.286,
      "burn_rate": 0.0467
    }
  },
  "dials": [],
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
  ],
  "fit": {
    "window_start": "2019-01",
    "window_end": "2026-11"
  }
}
```
