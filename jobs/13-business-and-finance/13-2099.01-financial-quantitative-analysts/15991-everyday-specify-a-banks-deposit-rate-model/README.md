# Specify a bank's deposit rate model

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15991

> **O\*NET task:** Define or recommend model specifications or data collection methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend and document how five deposit rates at a community bank should respond to market rates, and fill in the matching model import form. |
|:---|:---|
| Employer (invented) | Voyageur Balance Sheet Advisors, Green Bay, WI |
| To hand over | Word model specification and completed Excel import form |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Gordon, CFO, Pensaukee State Bank <mgordon@pensaukeestatebank.com>  
> **To:** Raul Roberts, Voyageur Balance Sheet Advisors, Green Bay <rroberts@voyageurbalancesheet.com>  
> **Cc:** Logan Watson <lwatson@voyageurbalancesheet.com>  
> **Date:** Tuesday, February 10, 2026, 8:12 AM  
> **Subject:** Deposit rate model specification, need by Feb 20
>
> Raul,
>
> Our outside reviewers wrote up the 25% deposit beta (finding 25-02, attached). I need a proper specification to replace it.
>
> Five products: interest checking, savings, money market, public funds and the 12-month CD. For each one, tell us which market rate it should follow, the lag and phase-in, the rising and falling betas, the floor, and the stretch of history you used. Make a recommendation on each. I don't want a menu. Cover what the reviewers list in (a) to (g), because they will check it against that.
>
> Please send two things:
>
> 1. The specification, in Word. ALCO votes on it February 26, so put the recommended settings on the first page. Keep the body to about six pages and put the statistics in an appendix. Finish with a list of what we should collect each month, and from where, so you can re-fit this every January without chasing me.
> 2. Logan's DR-4 import form (.xlsx), filled in, so he can load it for the March 31 run. It has to match the Word document.
>
> Rates only. Decay is a separate finding and we'll get to it this summer.
>
> Attached:
>
> - monthly balances and interest by product, October 2017 to January 2026
> - CD rate sheet log
> - market rates, from Logan
> - my notes on the products and the data. Read these first.
> - pages 6 and 7 of the review
> - the blank DR-4, with the current settings on the second tab
>
> I need both by end of day Friday, February 20.
>
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LedgerPath\_DR-4\_deposit\_rate\_import\_PSB.xlsx](inputs/LedgerPath_DR-4_deposit_rate_import_PSB.xlsx) · Excel workbook, 9 KB
- [PSB\_CD\_rate\_sheet\_log.xlsx](inputs/PSB_CD_rate_sheet_log.xlsx) · Excel workbook, 7 KB
- [PSB\_NMD\_monthly\_Oct2017-Jan2026.csv](inputs/PSB_NMD_monthly_Oct2017-Jan2026.csv) · CSV table, 28 KB
- [PSB\_deposit\_product\_notes.docx](inputs/PSB_deposit_product_notes.docx) · Word document, 37 KB
- [Stroebel\_Hatch\_IRR\_review\_2025\_pp6-7.pdf](inputs/Stroebel_Hatch_IRR_review_2025_pp6-7.pdf) · PDF, 5 KB
- [market\_rates\_monthly.csv](inputs/market_rates_monthly.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LedgerPath\_DR-4\_deposit\_rate\_import\_PSB.xlsx](output/LedgerPath_DR-4_deposit_rate_import_PSB.xlsx) · Excel workbook, 9 KB
- [PSB\_deposit\_rate\_specification\_Feb2026.docx](output/PSB_deposit_rate_specification_Feb2026.docx) · Word document, 213 KB

PSB\_deposit\_rate\_specification\_Feb2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PSB_deposit_rate_specification_Feb2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PSB_deposit_rate_specification_Feb2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> Attached are the specification for ALCO (six pages plus a three-page statistical appendix) and Logan's completed DR-4. The two match line for line. These are the settings we recommend:
>
> | Product | Follows | Lag / phase-in | Rising beta | Falling beta | Floor | History used |
> |---|---|---|---|---|---|---|
> | Interest checking | Fed funds | 3 months / 6 months | 0.06 | 0.06 | 0.05% | Oct 2017 – Jan 2026 |
> | Savings | Fed funds | 2 months / 6 months | 0.16 | 0.10 | 0.05% | Oct 2017 – Jan 2026 |
> | Money market | Fed funds | 1 month / 3 months | 0.46 | 0.56 | 0.10% | May 2022 – Jan 2026 |
> | Public funds | Fed funds less 0.25, by contract | 1 month / n/a | 1.00 | 1.00 | 0.10% | Jul 2021 – Jan 2026 |
> | 12-month CD | 1-year Treasury | 1 month / all at once | 0.79 | 0.79 | 0.10% | Oct 2017 – Jan 2026 |
>
> **What ALCO may ask about**
> - **Accuracy:** Over the last twelve months these settings tracked what you paid better than the 25% setting on every product. The gain is smallest on savings. There the new setting ran slightly high every month, and its dollar error for the year was about the same as the old one (\$33,000 against \$39,000).
> - **Effect on the March run:** On the four products other than CDs, the old errors largely cancel. A one-point rise adds \$757,000 to a year's interest, against \$731,000 under the old setting. CDs are where the total will change. I could not put a dollar total on that because the files have no CD volumes.
> - **Least certain number:** The money market falling beta rests on one period of falling rates, with ten months of declines.
>
> **Judgment calls**
> - **Money market:** I used only the Shoreline period and moved the March 2023 catch-up back to January and February.
> - **Savings:** Fed funds stands in for local competitors' rates, because we have no history of those. They are on the monthly collection list.
> - **Market rates:** I used Logan's file as supplied and did not re-check it against published sources.
>
> **What I need from you**
> 1. Are you comfortable being named as owner of the assumptions? I took that from your management response in the review.
> 2. Who in Finance will send the monthly items by the 10th? The list at the end of the body needs one named person, so the January re-fit doesn't depend on you.
> 3. Will you tell us as soon as you know the July 1 public funds terms? The agreement is fixed only through June 30, and the model assumes it renews unchanged.
>
> **For Logan:** Section A8 has figures to check the load against. The model also needs fed funds history back to July 2025 for the checking lag to work.
>
> Raul
>
> Files are in output/:
> - PSB_deposit_rate_specification_Feb2026.docx
> - LedgerPath_DR-4_deposit_rate_import_PSB.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommended settings check out against the bank's own data, the import form matches the document, and every reviewer point is answered. The one wrong figure describes a rejected alternative and changes no decision.
- **Nothing** (counts). The recommended settings hold up when recalculated, the import form matches the document, and every reviewer point is answered. The one wrong figure is a side remark about an approach the paper rejects, and changes no decision.
- **Nothing**. I recalculated the main settings and last-year comparisons from the bank's data and they match. The loading form agrees with the document. The one misexplained figure concerns a rejected alternative and changes no recommendation.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. It says pooling old and new money market history gives a falling beta of 0.28 to 0.43 "depending on the timing". The gap comes from an undisclosed switch of fitting method; the stated method gives about 0.28 at both timings. The recommended settings are unaffected. *(reasoning or advice)*

The verdict: A sound, complete specification: the recommended settings, back-test and model form match the bank's data and each other, and every reviewer item is answered. The one fault is a side remark that wrongly explains why older money market history gives different results.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It fits the model's own formula to the right history for each product, and the recommended settings reproduce from the bank's data. | Gives one tested recommendation per product on the first page, answers every reviewer item by letter, and matches the import form exactly. | It gives one firm, tested setting per product, handles every data trap, and answers the reviewers' (a) to (g) list line by line. |
| What holds it back | The pooled money market falling beta range is blamed on timing when an undisclosed change of fitting method causes it. | The body is dense with statistics for a bank committee, and one side remark on pooled money market history hides a change of method. | The dense statistics may lose some committee members, and one side remark on pooled money market history hides a change of fitting method. |
| Why this grade | Settings are on page one, every reviewer item is answered product by product, the data traps are handled, and the import form matches the document. The one confirmed slip is a side remark that changes no recommendation. | The settings I re-ran reproduce from the bank's data, the product change and interest catch-up are handled correctly, and the form is ready to load. It adds a load check and honest limits most professionals would skip. | The settings are sound, on page one, and match the import form exactly. It corrects the misbooked interest, drops outdated product history, uses the contract for public funds and is honest about limits. The only slip changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommended settings match the import form, and the main ones I re-ran reproduce from the bank's data. Every reviewer item is answered. The two known slips are side remarks that change no setting, check figure or vote.
- **Nothing** (counts). Refitting checking, savings and money market from the bank's data gave the same settings, public funds matched the contract, and the import form agrees with the document. The two known slips change no setting, vote or check figure.
- **Nothing**. Refitting the bank's data gave the same recommended settings, twelve-month comparison and load-check figures. The form matches the document, and every reviewer item is answered. The two known slips are side remarks that change no setting or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The specification says mixing old and new money market history gives a falling beta of 0.28 to 0.43 "depending on the timing". The gap actually comes from switching, without saying so, between a fit that ignores the rate floor and one that applies it. *(reasoning or advice)*
2. The load check starts from January 2026, but the only fed funds history requirement given is July 2025, which suits an April start. The check needs May 2025. Rates were flat then, so the check figures do not change. *(missing)*

The verdict: A sound, complete specification: all five recommended settings, the twelve-month comparison and the import form hold up when recalculated, and the form matches the document. The only faults are a misexplained side comparison on money market history and an incomplete data note for the load check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It fits each product with the model's own formula, handles every data trap, and answers the reviewers' list (a) to (g) row by row. | It fits the model's own formula to clean data, gives one firm setting per product, and answers every reviewer point from (a) to (g). | It gives one tested, plainly explained setting per product, answers every reviewer point by letter, and matches the import form exactly. |
| What holds it back | The text is dense for a committee, and two small technical explanations, on mixed money market history and the load-check start, are imprecise. | The text is dense for a committee, and two small notes, on mixed money market history and the load check's start date, are loosely explained. | The text is dense for committee members, and one side comparison on mixed money market history misstates why its figures differ. |
| Why this grade | The settings are right, sit on the first page, match the import form and are honestly tested against the old 25% rule. Every reviewer point is answered. The only slips found are harmless, and few professionals would deliver this much. | The settings I re-ran came out the same, the data traps were handled, and the form matches the document. It is honest about weak spots and ready for the committee vote. Most professionals would miss something here. | It avoids every trap in the data, puts the decision on page one, admits where the evidence is thin, and gives the model owner figures to check the load. The known slips change no setting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all product rates from the core extract (actual/365, March 2023 catch-up moved) and the CD posted rate as a day-weighted average: match.
- Refitted every driver, lag (0-12) and phase-in (1-12) for checking, savings, money market and CD: same best driver, timing, betas and typical misses as Tables 1 and A4.
- Newey-West errors, p-values, Durbin-Watson, Dickey-Fuller, changes regression, free-timing sums and sub-period betas: match A3 and A5 within rounding or small method differences.
- Repeated the timing resampling with 1,000 draws for checking, savings and money market: 79%, 72% and 96%, against 79%, 71% and 95% stated.
- Public funds formula against booked interest: exact to the cent in all 55 months, 11 of them at the floor.
- Twelve-month back-test of new and 25% settings (Table 2, A7), including dollar errors and the re-estimate on data to January 2025: all match.
- Table 3 rate shocks, the \$3.59 million and \$3.81 million flat cases, the 0.46 beta sensitivity and the A8 load-check table: all match.
- Review thresholds against historical three-month drift: consistent with the note under Table 4, using runs of up to twelve months.
- DR-4 import sheet against Table 1 and the form rules: all five lines match, inapplicable fields are blank, and the other tabs and validations are unchanged.
- Read all nine page images of the Word file: legible, settings on page 1, six-page body, collection list closes the body, items (a) to (g) covered.
- Money market on all 100 months, fitted with and without the 0.10% floor: the quoted figures mix the two methods.
- Counted back the months needed for the checking lag in the A8 check: it needs fed funds from May 2025, not July 2025.

Inspector 2:

- Rebuilt the actual/365 rates with the March 2023 catch-up moved, and the day-weighted CD rates: all match the A6 and A7 paid rates.
- Re-ran the lag and phase-in search for four market rates on checking, savings, money market and CD: best timings, betas and typical misses match Table 1, A3 and A4.
- Recomputed Newey-West errors, p-values, Durbin-Watson, Dickey-Fuller, changes regressions and free-timing sums: they match within rounding.
- Re-ran the timing resampling with 1,000 draws: 79%, 72%, 96% and 100%, against 79%, 71%, 95% and 100% stated.
- Checked the public funds formula against booked interest: exact to the cent in all 55 months, 11 of them at the floor.
- Re-ran the twelve-month comparison for the new and 25% settings: Table 2 and A7 match, including the dollar errors.
- Re-estimated on data ending January 2025: same settings, with the money market falling beta at 0.54 and a 2.2 bp miss, as stated.
- Recomputed Table 3, the no-change interest totals and every A8 load-check path: they match (Table 3 within day-count rounding).
- Compared the DR-4 with the blank form, its field rules and Table 1: every entry is valid and matches, and nothing else was changed.
- Re-estimated the sub-period betas in A5 and the pooled 100-month money market fits in A6: A5 matches; the two pooled fits in A6 were made by different methods.
- Viewed all nine Word pages and the DR-4 import page: all readable, with nothing overlapping. The body is six pages and the appendix three.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Interest checking (NOW): BETA on EFFR, lag 3, phase-in 6 months, beta about 0.06 both up and down, floor 0.05%, full history Oct 2017 to Jan 2026 (100 months). Found by a lag and phase-in grid on accumulated driver changes in the form's own equation. Up and down estimates are both 0.060 and do not differ (HAC p about 0.7), so one beta serves. PRIME fits almost as well because it carries the same policy moves; lag 2 to 4 with an offsetting phase-in is nearly equivalent.
   - The work **agrees**
2. Statement savings (SAV): BETA on EFFR, lag 2, phase-in 6 months, beta up about 0.16 and down about 0.10, floor 0.05%, full history. The asymmetry is clear: forcing one beta raises the regression standard error from about 1.8 to 6.7 bp. Lag 3 with phase-in 4 fits equally well; PRIME and UST3M are close seconds (about 1.9 bp).
   - The work **agrees**
3. Money market (MMKT): BETA on EFFR, lag 1, phase-in 3 months, beta up about 0.46 and down about 0.56, floor 0.10%, history from May 2022 only (45 months), because the product was replaced on May 2, 2022 under the same code. Pooling all 100 months gives a wrong falling beta of about 0.28 and a standard error of about 10.6 bp against 2.8 bp.
   - The work **agrees**
4. Public funds (PUBF): INDEX on EFFR, multiplier 1.00, spread -0.25, lag 1, floor 0.10%, beta and phase-in fields blank. This is the depository agreement in force since July 1, 2021; every month from July 2021 to January 2026 agrees with the formula to rounding. Terms run through June 30, 2026, so the renewal is a review trigger.
   - The work **agrees**
5. 12-month CD (CD12): BETA on UST1Y, lag 1, phase-in 1, beta about 0.79 (0.80 acceptable) both ways, floor 0.10%, full history. The rate log must be turned into day-weighted monthly averages. Up and down do not differ (p about 0.45). UST1Y standard error is about 4 bp against 16 bp for UST3M and 23 to 24 bp for PRIME and EFFR.
   - The work **agrees**
6. Data adjustment: the March 2023 MMKT interest catch-up of \$41,151.95 is moved back, \$19,846.20 to January and \$21,305.75 to February 2023. Rates (interest / average balance x 365 / days) become 1.93%, 2.10% and 2.27% for January, February and March 2023.
   - The work **agrees**
7. Twelve-month back-test, February 2025 to January 2026, started from the January 2025 actual and fitted on data through January 2025. Mean absolute error, specification against current 25% of PRIME: NOW 0.8 v 5.5 bp, SAV 3.6 v 7.0 bp, MMKT 2.2 v 13.8 bp, CD12 4.2 v 15.1 bp, PUBF 0 v 21.0 bp. Small differences follow from rounding and the choice of fitting window.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
