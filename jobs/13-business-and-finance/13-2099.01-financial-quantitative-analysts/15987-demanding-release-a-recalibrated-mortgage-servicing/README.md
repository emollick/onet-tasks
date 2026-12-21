# Release a recalibrated mortgage servicing valuation model

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15987

> **O\*NET task:** Maintain or modify all financial analytic models in use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a mortgage company's servicing-rights valuation model, test it against the current version, and advise on its use for year-end value and hedging. |
|:---|:---|
| Employer (invented) | Kinzie Home Mortgage Corporation, Chicago, IL |
| To hand over | Python model and parameter file, Excel parallel-run workbook, and Word change memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 45) |
| Left for a person after the AI | **75 minutes**, so 97% of a person's time is saved (three judges: 65 minutes, 75 minutes, 80 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Reynolds, MSR Valuation  
> **Sent:** Monday, December 7, 2026, 9:12 AM  
> **Subject:** FW: 5.3 and the hedge
>
> Please take this one from start to finish. Marvin's note is below and the change request is MCR-2026-014. Work through every item on it against the November 30 book and take release 5.3 to the point where I can hand it to Raymond Hicks in Model Risk.
>
> I need these by end of day Friday, December 11:
>
> 1. `msr_val_v5.3.py` and `params_v5.3.json`, which run from the command line the way 5.2 does.
> 2. One Excel workbook with the parallel run of 5.2 and 5.3 at November 30: fair value by cohort and by note-rate band, the shock table, DV01, the acceptance tests, the calibration results and the new parameters beside the old.
> 3. A change memo in Word, three pages at most, addressed to the Model Change Committee for its December 17 meeting. Cover what you did with each item, what changes in fair value and in DV01 and why, and the MRP-07 tests. Say which release you recommend for the December 31 mark and for the hedge, and when 5.3 goes live.
>
> Jennifer Roberts and Laura Hunter will read the memo and neither of them works with the model, so write it for them.
>
> Everything is in the folder. Olivia has left the company and Jordan is out until January, so go by the documentation and the code. If you have to make an assumption, put it in the memo.
>
> Keisha
>
> ---
>
> **From:** Marvin Black, Secondary Marketing  
> **Sent:** Friday, December 4, 2026, 4:38 PM  
> **To:** Keisha Reynolds  
> **Subject:** 5.3 and the hedge
>
> Keisha,
>
> I need 5.3 and I need it soon. September, October and November speeds all came in well over the model, with rates already going back up. The hedge made less than the MSR lost in the summer rally, and I can't explain the gap to Laura.
>
> We are carrying \$423,000 a basis point of hedge against the \$498,000 DV01 in the November close, which is our usual 85%. Tell me what that number should be under the new model and what I should do about it before year-end.
>
> Marvin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MCR-2026-014.docx](inputs/MCR-2026-014.docx) · Word document, 38 KB
- [MRP-07\_Model\_Change\_Policy.pdf](inputs/MRP-07_Model_Change_Policy.pdf) · PDF, 6 KB
- [MSR\_model\_documentation\_v5.2.docx](inputs/MSR_model_documentation_v5.2.docx) · Word document, 40 KB
- [MSR\_speed\_tracking\_Nov2026.xlsx](inputs/MSR_speed_tracking_Nov2026.xlsx) · Excel workbook, 19 KB
- [Retention\_numbers\_for\_MSR\_model.eml](inputs/Retention_numbers_for_MSR_model.eml) · email, 1 KB
- [Tallgrass\_benchmark\_marks\_2026-11-30.xlsx](inputs/Tallgrass_benchmark_marks_2026-11-30.xlsx) · Excel workbook, 8 KB
- [curve\_2026-11-30.csv](inputs/curve_2026-11-30.csv) · CSV table, 8 KB
- [mortgage\_rate\_history.csv](inputs/mortgage_rate_history.csv) · CSV table, 1 KB
- [msr\_val.py](inputs/msr_val.py) · Python code, 11 KB
- [params\_v5.2.json](inputs/params_v5.2.json) · JSON data, 2 KB
- [portfolio\_2026-11-30.csv](inputs/portfolio_2026-11-30.csv) · CSV table, 3 KB
- [speed\_history.csv](inputs/speed_history.csv) · CSV table, 266 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MCR-2026-014\_change\_memo.docx](output/MCR-2026-014_change_memo.docx) · Word document, 134 KB
- [MCR-2026-014\_dispositions.docx](output/MCR-2026-014_dispositions.docx) · Word document, 39 KB
- [MSR\_parallel\_run\_5.2\_vs\_5.3\_2026-11-30.xlsx](output/MSR_parallel_run_5.2_vs_5.3_2026-11-30.xlsx) · Excel workbook, 60 KB
- [msr\_val\_v5.3.py](output/msr_val_v5.3.py) · Python code, 19 KB
- [params\_v5.3.json](output/params_v5.3.json) · JSON data, 2 KB

MCR-2026-014\_change\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MCR-2026-014_change_memo.docx, page 1" width="300"></a>

MCR-2026-014\_dispositions.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MCR-2026-014_dispositions.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Keisha,
>
> Release 5.3 is ready for Raymond, along with the parallel-run workbook, the three-page committee memo and the MCR form with its dispositions filled in. The memo goes out under your name, dated December 11.
>
> **Recommendations**
> - **December 31 mark: use 5.2.** The freeze starts December 16, before the committee meets. An exception needs an error over \$8.0 million. Set to the November Tallgrass marks, 5.2 moves by only \$3.8 million.
> - **Hedge: use 5.3 once Raymond approves interim risk use.** Until then Marvin stays at \$423,000.
> - **5.3 go-live: the January 31 mark.** It is a Tier 1 change, so this needs the committee vote, validation and the certified close. If any of them slips, the first mark is February 28. The 60-day interim approval would run out before then.
>
> | November 30 | 5.2 | 5.3 | Change |
> |---|---|---|---|
> | Fair value | \$565.1 million | \$566.5 million | +0.2% |
> | DV01 | \$497,800 | \$778,200 | +56% |
> | Hedge at 85% | \$423,100 | \$661,500 | +\$238,400 |
>
> All three acceptance tests pass.
>
> **Where I departed from the request**
> - **Refit window:** I used the full history from 2019, not 24 months. The last 24 months have almost no loans well above the market rate.
> - **Two-month rate lag:** I added this. Payoffs follow the rate of two months earlier, which is why speeds kept rising this fall. The refit as requested would still have missed September to November.
> - **Dials:** I removed them, because the refit now does their job.
> - **OAS:** I reset it to the November marks, 631 bp for C30 and 900 bp for G30. Without that, 5.3 shows a false \$21.2 million gain.
> - **Retention (Priya's item):** I declined it for fair value. The Tallgrass bids already include buyers' views of retention, so adding ours would double count \$14.9 million. You may want to tell her before the meeting.
>
> **Check before you send it**
> - The interim hedge limits in the memo, 80% to 90% of the 5.3 DV01, are my proposal. Please agree them with Marvin and Raymond.
> - The explanation of the summer hedge gap uses the November 30 book. I had no summer portfolio or hedge results, so it is not a reconciliation.
> - Tallgrass marks barely moved from September to November while our rate rose 0.25 points. I couldn't explain that with the data I had, so the memo asks validation to look at it.
> - The developer isn't named anywhere. Raymond will need a name, because the validator can't have worked on the change.
>
> I also added `fit` and `calibrate` modes to the code so the validator can reproduce the parameters and OAS.
>
> Files are in /work/output:
> - msr_val_v5.3.py
> - params_v5.3.json
> - MSR_parallel_run_5.2_vs_5.3_2026-11-30.xlsx
> - MCR-2026-014_change_memo.docx
> - MCR-2026-014_dispositions.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The numbers, tests and recommendations hold up. But the new program crashes on mid-month dates, so it cannot run the daily hedge as proposed, and the memo gives the committee wrong reasons for two main changes.
  - Fix the new program so it runs on any day of the month, using the latest known mortgage rate, then retest it and note the assumption. (35 minutes)
  - Rewrite the memo's explanation of the higher rate sensitivity: most of the \$177,000 comes from loans at 5.50% and above, not low-rate mortgages. (20 minutes)
  - Correct the memo's reason why loans at 5.50% and above lose value: mainly the higher discount spread, not faster payoffs. (10 minutes)
- **75 minutes** (counts). The figures reproduce and the recommendations are sound. But the new program crashes on the daily hedge runs the memo proposes, and two explanations given to the committee point to the wrong cause.
  - Make the new program run on mid-month dates, when that month's average mortgage rate does not exist yet, then retest it and note the assumption used. (35 minutes)
  - Correct the memo's explanation of the \$177,000 of added rate sensitivity: about two-thirds comes from loans at 5.50% and above, not from low-rate owners. (25 minutes)
  - Correct the stated reason high-rate loans lose value, in the memo and workbook note: mostly the higher discount spread, not faster payoffs. (15 minutes)
- **80 minutes**. The values, tests and recommendations hold up. But the new program crashes on the daily hedge runs the memo promises, and the memo gives the committee wrong reasons for two of the main changes.
  - Make the new program run on mid-month dates, when that month's average mortgage rate does not exist yet, then retest it and state the stand-in rate used in the memo. (45 minutes)
  - Correct the memo's reason for the \$177,000 of added rate sensitivity: about two-thirds comes from loans at 5.50% and above, not from low-rate owners. (20 minutes)
  - Correct the memo's reason why loans at 5.50% and above lose value: mostly the higher discount spread, not faster payoffs. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new program crashes when run for a mid-month date, because it needs that month's average mortgage rate, which does not exist yet. The memo has it run every day for the hedge. The old program runs fine, and nothing warns of this. *(does not work)*
2. The memo says \$177,000 of added rate sensitivity comes from owners with low-rate mortgages. About two-thirds comes from loans at 5.50% and above, so the committee is pointed to the wrong loans. *(reasoning or advice)*
3. The memo says loans at 5.50% and above lose value because they pay off faster when rates fall. Most of the loss comes from the higher discount spread; the largest high-rate group would otherwise have gained slightly. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says high-rate loans paid off at 1.9 and 2.1 times the old model's speed. That leaves out the 1.20 multiplier used in the live model; the true miss was about 1.6 and 1.7 times. Neither memo nor chart says so. *(fact or figure)*
2. In the workbook's uncertainty table, the "Central" rate-sensitivity figure is higher than the "High" figure in two rows. It comes from a different, smaller simulation, and the table should say so. *(layout or craft)*

The verdict: The values, hedge figure, policy tests and year-end advice are sound and can be reproduced. But the new program crashes on the daily mid-month runs the hedge plan needs, and the memo misexplains which loans drive the added rate risk and why high-rate loans lose value.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds the real causes of the misses, including the two-month payoff delay, and resets the discount spread so no false gain appears. | It finds the two-month payoff delay, resets the discount spread to outside prices, and applies the freeze and interim-use rules correctly. | It finds the two-month payoff delay, refits on the right history, resets spreads to market, and applies the freeze and interim-use rules correctly. |
| What holds it back | The new program crashes on mid-month dates, though the memo relies on daily runs for the hedge, and nobody is warned. | The new program crashes on mid-month dates, though the memo has it run daily for the hedge, and nothing warns of this. | The new program crashes on mid-month dates, so the daily hedge run the memo promises would fail until someone fixes it. |
| Why this grade | The main numbers reproduce, and the year-end, hedge and go-live advice follows policy. Most professionals would miss the payoff delay or the flawed 24-month window. The mid-month crash and two wrong explanations need fixing but leave the decisions intact. | The main numbers reproduce when rerun, the tests pass, and the year-end and hedge advice is sound. The mid-month crash and some wrong explanations need fixing, but most professionals would have missed more. | The main numbers and all three decisions are sound and well evidenced, and it avoids traps many analysts would fall into. The mid-month crash and two wrong explanations need fixing, but do not change the recommendations. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the 5.2 code with the 5.2 file: fair value \$565,129,308 and DV01 \$497,807. Both match the November close sheet.
- Ran 5.3 value, risk, track, fit and calibrate from the command line. All run. Fair value is \$566,513,531, DV01 \$778,242 and OAS 631/900. The fitted parameters match params\_v5.3.json after rounding.
- T2: the 5.3 code with the 5.2 parameter file returns the 5.2 value and shock table. Pass.
- T1: the eight bands run from 0.958 to 1.054. Pass. T3: value and risk finish in seconds. Pass.
- Refit the holdout (to Nov 2024), the 24-month no-lag fit and the 24-month lagged fit. The ratios agree with the workbook: holdout 0.995 on the last 24 months, and 1.38/1.43 for Sep-Nov without the lag.
- Rebuilt the retention sizing independently: about \$15.0 million of value and -\$138,000 per bp, close to the memo's \$14.9 million and \$138,000.
- Recounted the dates: freeze on December 16, 15 business days from December 14 to January 6, and 60 days to February 12. All correct.
- Checked the MRP-07 tests, the Tier 1 proposal, the freeze ground, the interim-use rules and the hedge arithmetic. All correct.
- Re-ran the fair value and DV01 bridge step by step and split each step by product and note-rate band. The totals match the workbook, but two explanations in the memo do not match the split.
- Viewed all three memo pages and a sample of the workbook pages. All were readable, and the memo is within three pages.

Inspector 2:

- Ran 5.3 value, risk and track with the 5.3 parameters: fair value \$566,513,531, DV01 \$778,242, and all shock and band figures match the workbook and memo
- T2: 5.3 code with the 5.2 parameter file gives cohort\_value.csv and risk.csv identical to 5.2 (\$565,129,308; DV01 \$497,807)
- T1: all eight bands fall between 0.957 and 1.054; pass. T3: the risk run took about 15 seconds; pass
- Ran fit and calibrate modes: both reproduce the delivered parameters and OAS (631/900), with 17 of 17 benchmark cohorts in range; 5.2 recalibrates to 530/798
- Refitted the 24-month no-lag, 24-month lagged and holdout alternatives: ratios match the Estimation evidence sheet
- Rebuilt the bridge step by step and by note-rate band: totals match, but the memo's explanations of two steps do not match the band results
- Rebuilt retention independently: about \$15.0 million of value and about -\$138,000 per bp of DV01, in line with the memo
- Checked MRP-07 dates: freeze December 16, validation end January 6, 60 days to February 12; all correct
- Ran both releases for a mid-month date (2026-12-14) with rate history through November: 5.2 runs, 5.3 crashes
- Checked tape cum\_itm against rate history: no differences
- Viewed the memo pages and workbook page images: memo is three pages and legible

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are at 30 November 2026, from a worked 5.3 build with the supplied seed and paths.
   - The work **agrees**
2. 5.2 AS BOOKED (dials on, OAS 545/820): fair value \$565,129,308 (C30 \$403.3mm, G30 \$161.8mm). DV01 \$497,807. Change in value: -100 bp -\$56.5mm, -50 -\$27.6mm, -25 -\$13.3mm, +25 +\$11.6mm, +50 +\$21.3mm, +100 +\$35.2mm. With OAS re-solved to the November marks and nothing else changed: OAS 530/798, value \$568.9mm.
   - The work **agrees**
3. 5.3 REFERENCE (all history from January 2019, two-month lag, lock-in, no dials, no retention):<br>C30: turnover 8.9%, refinance maximum 52.8% CPR, midpoint 0.83, width 0.24, burn floor 0.25, burn rate 0.038.<br>G30: turnover 10.7%, refinance maximum 61.6% CPR, midpoint 0.65, width 0.20, burn floor 0.32, burn rate 0.053.<br>Lock-in multiplier on turnover for incentive below zero: floor + (1 - floor) x exp(incentive / scale), floor 0.42 and 0.49, scale about 1.07 and 1.05.<br>Value at old OAS \$586.7mm (+\$21.5mm). OAS re-solved to 635/894: value \$566.5mm (C30 \$404.9mm, G30 \$161.6mm), +\$1.4mm or +0.2% against 5.2 as booked, and -\$2.4mm against 5.2 re-solved to the same marks.<br>DV01 \$781,655 (+57%). Change in value: -100 bp -\$87.6mm, -50 -\$43.2mm, -25 -\$20.8mm, +25 +\$18.3mm, +50 +\$34.1mm, +100 +\$58.5mm.<br>DV01 by band, \$000 per bp, 5.2 then 5.3. C30: below 4.00 0.5/31.0; 4.00 to 5.49 16.5/39.5; 5.50 to 6.49 105.4/167.0; 6.50 and above 198.6/265.9. G30: 2.4/10.7; 2.6/6.5; 97.9/157.0; 73.9/104.0.<br>Fair value change by band, 5.3 against 5.2. C30: +2.9%, +4.3%, -5.8%, -2.2%. G30: +4.4%, +7.1%, -4.8%, -3.5%.<br>T1 actual over fitted. C30: 0.97, 1.03, 1.08, 1.01. G30: 0.98, 0.95, 1.00, 1.00. (5.2: 0.55, 0.74, 1.15, 1.43 and 0.61, 0.66, 1.04, 1.51.)
   - The work **agrees**
4. SUPPORTING EVIDENCE A STRONG ANSWER MAY SHOW. Solving an OAS for each benchmark cohort separately gives a range of about 420 to 750 bp for C30 under 5.2 and only about 585 to 680 bp under 5.3, so the new speeds explain market prices better. Under 5.2, 7 of 17 benchmark cohorts price outside the Tallgrass low-high range. Under 5.3 none do.
   - The work **agrees**
5. HEDGE. 85% x \$781,655 = about \$664,000 per bp. Carried \$423,000, so short by about \$241,000. 423/782 = 54%. A very good answer adds that a DV01 hedge does not cover the curvature: the -100 bp loss is about \$88mm against a +100 bp gain of about \$59mm.
   - The work **agrees**
6. YEAR-END. If Model Validation accepts the package on Friday 11 December, 15 business days (25 December and 1 January excluded) end on 5 January 2027. A start on 14 December ends on 6 January. The freeze starts on about 16 or 17 December. The committee may approve on 17 December subject to validation, or on 21 January. First use for the books is the January 2027 month-end. The routine quarter-end OAS review of 5.2 to the 31 December marks is allowed by MRP-07 section 1 and keeps the year-end mark anchored to the market.
   - The work **agrees**
7. RETENTION. Present value of 31% and 36% of refinanced balances at 0.90% is about \$14.9mm (C30 \$9.4mm, G30 \$5.5mm). It offsets about \$139,000 per bp of DV01, worth showing separately and not netting in the mark. It applies to refinance payoffs only. Applying it to all payoffs overstates it.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Linear or logistic lock-in: DV01 \$763,000 to \$773,000, value \$566.7 to \$566.8mm. Balance-weighted least squares: DV01 \$781,000. One-month lag: DV01 about \$792,000 or lower, value \$566.1mm. A long window with less weight on 2020 and 2021 is fine if the top of the curve is still determined.
   - The work **agrees**
9. HOW COMMON ERRORS LOOK. 24-month window with lag: DV01 \$841,000, OAS 615/857. Lagged rates wrongly shocked: DV01 \$838,000. No lag, full history: DV01 \$824,000, OAS 588/836. No lag, 24 months: DV01 \$819,000. Old OAS kept: value \$580 to \$588mm, DV01 \$817,000. Everything built exactly as requested (24 months, no lag, old OAS, retention added): value about \$596mm, about \$31mm too high.
   - The work **does not give this**: Lists common errors, not a required answer; the work avoids all of them.

</details>

<details>
<summary>Complications built into the files</summary>

- OAS depends on the prepayment model. The OAS in params\_v5.2.json was solved with 5.2 speeds. The documentation (section 6) says the next review is after 31 December, so it looks as if it can wait. With new speeds and the old OAS, value rises by about \$21 million although the market price has not moved. A professional re-solves OAS to the 30 November Tallgrass marks, using the method in the documentation, and reports both steps. Needs the marks file, the documentation and expert knowledge.
- The requested 24-month window (MCR item 1) cannot determine the top of the refinance curve or burnout. Loans in that window were never far enough in the money. The -100 bp shock depends on exactly that region. The 2020 and 2021 data in speed\_history.csv does determine it. T1 passes with either window, so the acceptance test does not reveal the problem. With 24 months DV01 is about \$841,000 and the -100 bp loss about \$94 million, with a C30 burnout rate of 0.17 and a standard error near 0.09.
- Refinancing follows mortgage rates with a delay of about two months, because loans take that long to close. 5.2 uses the same month's rate. The only clue is Marvin's remark about speeds after rates turned. It shows up when lags are tested against speed\_history.csv. Once the lag is in, the first two projected months must use observed October and November rates and must not be shocked, and cum\_itm should be rebuilt on the lagged basis. The tape's cum\_itm is unlagged and using it has little effect (DV01 about \$778,000).
- The retention credit (MCR item 3, P. Clark's email) is the company's own benefit. Fair value under U.S. GAAP (ASC 820) is an exit price based on market participant assumptions. The Tallgrass notes say bids already include each buyer's retention view. A professional keeps it out of the mark and shows it separately. The remark that other servicers consider recapture does not change this: they may do so to the extent market buyers would.
- Dials in params\_v5.2.json multiply speeds in valuation only and are absent from the tracking report. They must be removed after a refit, and the 5.2 baseline must include them.
- Governance depends on the modeling choice. Fair value barely moves, so the total value test alone suggests a minor change, yet the DV01 test makes it Tier 1. Someone who left OAS alone would see a \$21 million difference and wrongly claim the \$8.0 million freeze exception. The mark and the hedge need different answers: 5.2 for the books, 5.3 for hedging under interim risk use.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Is the discount spread (OAS) re-solved for the new prepayment model, giving a fair value near \$566 million? | params\_v5.3.json holds new OAS values, solved so the modeled benchmark cohorts equal the Tallgrass 30 November mids. Expected about 635 bp for C30 (accept 605 to 660) and 894 bp for G30 (accept 845 to 920), against 545 and 820 in 5.2. Total 5.3 fair value about \$566.5 million (accept \$564 to \$569 million), retention excluded. |
| c2 | 6 | Does the memo explain that a higher value at the old OAS is not a real gain? | Shows both steps: new prepayments at the old OAS raise value by about \$21 million (accept \$14 to \$24 million), and re-solving OAS to the same market marks takes almost all of it back. Says the portfolio's market price did not change and the net change is small, about +\$1.4 million against 5.2 as booked. |
| c3 | 11 | Does 5.3 make refinancing respond to mortgage rates of one to two months earlier, with evidence? | Nobody asked for this. The code and parameters use a lag and the worker shows it was tested on the history. Two months fits best: weighted R-squared about 0.96 for both products, against about 0.89 (C30) and 0.85 (G30) with no lag. Links it to application-to-closing time and to the September to November misses Marvin describes. A blend of one and two months is acceptable. |
| c4 | 8 | In the projection and the shocks, do the first lagged months use rates already observed, left unshocked? | With a two-month lag, December 2026 prepayments use the October par rate and January 2027 uses November, in every scenario. The shock first reaches prepayments in February 2027. This is visible in the code. Total DV01 then lands at about \$782,000 per bp (accept \$740,000 to \$805,000). |
| c5 | 11 | Does the worker go beyond the requested 24 months for the refinance curve, and justify it with data? | Uses history from 2019 or 2020 onward for the top of the S-curve and burnout. Shows why 24 months fails: the largest lagged incentive in it is about 1.17 points and only about 6 cohort-months exceed 1.0, while a 100 bp fall takes today's loans near 2 points. Answers the '2020 and 2021 were unusual' worry by checking that the long fit also matches the last 24 months (actual over fitted about 1.00). |
| c6 | 6 | Do the new parameters include lock-in and pass tracking test T1 in all eight bands? | Twelve-month actual over fitted SMM is between 0.90 and 1.10 in all eight product and note-rate bands. Lock-in cuts turnover to roughly 40% to 60% of its at-market level for loans 3 points below market. Reference values: turnover 8.9% C30 and 10.7% G30; top refinance CPR 53% and 62%; S-curve midpoint 0.83 and 0.65. Other functional forms are fine if T1 passes. |
| c7 | 5 | Are the note-rate dials retired in 5.3, with 5.2 compared as actually run (dials on)? | params\_v5.3.json has no dials, or all equal 1.00, and the memo says they would double count the refit. The 5.2 column shows \$565.1 million fair value and DV01 of \$497,807, which are the dialed production figures. |
| c8 | 9 | Is the retention credit kept out of fair value, for the right reasons? | Item 3 is declined or moved out of the mark. Reasons: fair value is the price a market buyer would pay, so Kinzie's own 31% and 36% win-back rates do not belong in it; and the Tallgrass bids already contain buyers' retention views, so adding it counts it twice. Offers a separate management figure of about \$15 million (accept \$12 to \$18 million) or a clear route to one. |
| c9 | 9 | Is Marvin told the correct hedge size, the shortfall and how to act before year-end? | At 85% of the new DV01 the hedge is about \$665,000 per bp (accept \$630,000 to \$685,000), against \$423,000 carried: short by about \$240,000. Today's hedge covers about 54% of the new DV01, not 85%. Recommends asking Raymond Hicks for interim risk use under MRP-07 section 8, with limits and both releases run daily, before moving the hedge to 5.3. |
| c10 | 9 | Does the memo keep 5.2 for the December 31 mark and give a feasible go-live for 5.3? | Recommends 5.2 for year-end. Reasons: 5.3 is Tier 1 and needs 15 business days of validation, ending about 5 or 6 January 2027; the quarter-end freeze applies; the only exception is a misstatement above \$8.0 million, and the releases differ by about \$1 to \$4 million. Go-live is after validation, committee approval and the certified close, with the January 2027 month-end mark. |
| c11 | 3 | Are all four MRP-07 section 4 impact tests reported with correct results and Tier 1? | 4.1 total fair value about +0.2%, not met. 4.2 DV01 about +57% and the -100 bp loss about +55% (\$87.6 million against \$56.5 million), met. 4.3 at least one band moves more than 5%, met. 4.4 lock-in driver added, met. Conclusion: Tier 1. |
| c12 | 4 | Does the 5.3 code run from the command line and reproduce 5.2 with the old parameters? | 'python msr\_val\_v5.3.py value --params params\_v5.2.json' gives \$565,129,308. The value, risk and track commands also run with params\_v5.3.json, and fair value and DV01 match the workbook and memo. |
| c13 | 5 | Can a controller and a chief risk officer act on the memo without knowing the model? | Three pages or fewer. Opens with the decisions wanted: the year-end release, the hedge and the go-live date. Terms such as OAS, burnout and DV01 are explained in plain words on first use. Each of the five items has a clear disposition and reason. Numbers agree with the workbook. Uncertainty and assumptions are stated. |

Fatal mistakes:

- Recommends booking a year-end fair value increase of \$10 million or more that comes from leaving the OAS at its old setting or from adding the retention credit.
- Tells the hedge desk that the DV01 fell or that the hedge should be reduced.
- The 5.3 code does not run, or no 5.3 code is delivered.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
