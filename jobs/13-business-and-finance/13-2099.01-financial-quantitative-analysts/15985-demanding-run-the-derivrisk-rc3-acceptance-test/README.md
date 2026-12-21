# Run the DerivRisk RC3 acceptance test

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15985

> **O\*NET task:** Collaborate in the development or testing of new analytical software to ensure compliance with user requirements, specifications, or scope.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a new fund risk system against its written requirements, report whether the client can rely on it, and log every fault for the developers. |
|:---|:---|
| Employer (invented) | Halewood Fund Services, Greensboro, NC |
| To hand over | Word report of up to six pages and an Excel test workbook |
| Time a person needs from scratch | **60 hours** (three estimates: 54, 60, 70) |
| Left for a person after the AI | **2 hours 30 minutes**, so 95.8% of a person's time is saved (three judges: 2 hours 25 minutes, 2 hours 30 minutes, 2 hours 35 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Torres, Derivatives Risk Manager, Blandwood Capital Advisors <maxine.torres@blandwoodcapital.com>  
> **To:** Edward Nakamura, Quantitative Analyst, Analytics Assurance, Halewood Fund Services, Greensboro <edward.nakamura@halewoodfundservices.com>  
> **Cc:** Silvia Munoz; Angela Hudson; Carl Novak  
> **Date:** Monday, October 12, 2026  
> **Subject:** DerivRisk RC3: acceptance test for the Blandwood Funds
>
> Edward,
>
> Carl tells me RC3 is ready for you. Please run the acceptance test under Schedule C and send me the results, dated Friday, October 23.
>
> DerivRisk will do our Rule 18f-4 calculations for six funds. Silvia and I take your report to the funds' board on October 29. The board will ask whether we can rely on DerivRisk, which parts and from when, and what to do about Corvid, whose term ends November 30. I want your recommendation on each.
>
> Please send two files.
>
> 1. A report in Word, six pages at most, written for Silvia, me and the board. Give the recommendation first, then the outcome for each module and the reasons. For each of the six funds, show the September 30 figure, limit and status from RC3, from Corvid and from your own calculation, and say in a line or two why they differ. Include the dates that follow from your recommendation.
>
> 2. An Excel workbook with:
>    - every requirement in the specification, as amended, with your finding and the evidence for it
>    - your calculation for each fund, so that we can follow it
>    - each defect, graded under Schedule C and written so that Olga Jenkins's developers can reproduce and fix it
>    - any change to the requirements you think we need, with proposed wording
>    - for any requirement that could not be settled from this run, the test you would run, with its inputs and the result you would expect
>
> Everything I have is in the folder: the specification and change requests, Schedule C, fund set-up, positions and factor history, the RC3 output for September 30 and the third quarter, Emily Evans's development test summary, and Danielle Larson's comparison with Corvid. There is no access to the RC3 code, and it can't be rerun before your report is due. Please work from what is here.
>
> Thank you,
>
> Maxine Torres  
> Blandwood Capital Advisors, LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvid\_comparison\_2026-09-30.xlsx](inputs/Corvid_comparison_2026-09-30.xlsx) · Excel workbook, 8 KB
- [DerivRisk\_URS\_v1.2.docx](inputs/DerivRisk_URS_v1.2.docx) · Word document, 41 KB
- [DerivRisk\_change\_requests.xlsx](inputs/DerivRisk_change_requests.xlsx) · Excel workbook, 6 KB
- [Fund\_setup\_2026-09-30.xlsx](inputs/Fund_setup_2026-09-30.xlsx) · Excel workbook, 8 KB
- [QA\_test\_summary\_RC3.pdf](inputs/QA_test_summary_RC3.pdf) · PDF, 4 KB
- [RC3\_backtest\_252d.csv](inputs/RC3_backtest_252d.csv) · CSV table, 60 KB
- [RC3\_daily\_monitor\_2026Q3.csv](inputs/RC3_daily_monitor_2026Q3.csv) · CSV table, 24 KB
- [RC3\_run\_2026-09-30.xlsx](inputs/RC3_run_2026-09-30.xlsx) · Excel workbook, 8 KB
- [RC3\_scenario\_pnl\_2026-09-30.csv](inputs/RC3_scenario_pnl_2026-09-30.csv) · CSV table, 172 KB
- [SOW7\_Schedule\_C\_Acceptance.pdf](inputs/SOW7_Schedule_C_Acceptance.pdf) · PDF, 5 KB
- [positions\_2026-09-30.csv](inputs/positions_2026-09-30.csv) · CSV table, 40 KB
- [risk\_factor\_levels.csv](inputs/risk_factor_levels.csv) · CSV table, 163 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DerivRisk\_RC3\_Acceptance\_Report.docx](output/DerivRisk_RC3_Acceptance_Report.docx) · Word document, 44 KB
- [DerivRisk\_RC3\_Acceptance\_Workbook.xlsx](output/DerivRisk_RC3_Acceptance_Workbook.xlsx) · Excel workbook, 2.2 MB

DerivRisk\_RC3\_Acceptance\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DerivRisk_RC3_Acceptance_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DerivRisk_RC3_Acceptance_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> I have finished the RC3 acceptance test. The report is four pages, and the workbook has the detail you asked for.
>
> **Two funds need your attention today, before the board meets:**
> - **Managed Futures Strategy was over its value-at-risk limit on September 30, at 15.55% against 15%.** RC3 (13.40%) and Corvid (12.55%) both show it within the limit. Please recalculate it on current positions and for each day since September 30. Silvia and counsel need to decide when the Form N-RN deadlines started.
> - **Core Bond was at 11.09% against its 10% derivatives limit, if Rule 18f-4 is applied.** The specification gives 8.71%, but it leaves out a credit hedge that the rule does not allow to be left out.
>
> **My recommendations for the board**
> - **Can we rely on DerivRisk?** No, not RC3, for any fund. I found eight defects, all Severity 1.
> - **Which parts, and from when?** None of the five modules is accepted. The earliest date is January 5, 2027, for all five together, if the corrected release passes its retest and parallel running.
> - **What about Corvid?** Extend it for three months, to February 28, 2027, for USD 124,500. One month falls one business day short. Two months covers the plan but not a failed retest. Corvid must receive written notice by Friday, October 30, the day after the board meets. Corvid uses only one year of history, so check its figures daily against an independent calculation.
>
> **Also due October 30:** decisions on the change requests. Three are needed because the requirements themselves fall short of the rule.
>
> **Please check or confirm:**
> 1. What did Equity Premium hold from September 2 to 9? RC3 shows a breach that may be false, and its Form N-RN alert on September 9 was not due.
> 2. Did Danielle have authority to approve change requests CR-06 and CR-07? I treated both as approved.
> 3. Will counsel confirm the points on Rule 18f-4 and Form N-RN? Their text was not in the folder, so I relied on my own knowledge.
>
> I graded the holiday-counting defect (DEF-06) Severity 1 because, without the code, I can't rule out a missed alert. Olga may be able to show it is Severity 2, but Module B would still not be accepted.
>
> Edward
>
> Files are in output/:
> - DerivRisk_RC3_Acceptance_Report.docx
> - DerivRisk_RC3_Acceptance_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 25 minutes**. The testing is strong and the advice to reject RC3 holds. But the board would be told Credit Income is safely within its limit when it is over, and the corrected software would repeat that mistake.
  - Recalculate Credit Income against its securities portfolio's own value, about 215.8% against 200%, and report the breach, its likely start and deadlines throughout the report, workbook and message. (80 minutes)
  - Add a change request correcting how the specification measures the comparison portfolio (A16), with wording, its effect on Credit Income and Multi-Asset, and new expected retest figures. (30 minutes)
  - Tell the board that RC3's own log showed Managed Futures over its limit on July 14 and 15, and correct the passage on whether the breach is new. (10 minutes)
  - Complete the daily-use instructions: move the history window when new dates are added, change the option valuation date, and add a check that warns if either is stale. (25 minutes)
- **2 hours 30 minutes** (counts). The testing, main recommendation and Corvid advice are sound and well evidenced. But the board would be told Credit Income is safely within its limit when it appears to be in breach, and the corrected software would repeat that error.
  - Recalculate Credit Income against its own securities' value (about 215.8% against 200%), and report the breach, likely start date and deadlines in the report, workbook and message. (75 minutes)
  - Add a change request, with wording and expected retest figures, so the comparison portfolio's risk is measured against its own value; adjust Multi-Asset and the related requirement entry. (35 minutes)
  - State in the Managed Futures section that RC3's own log showed the fund over its limit on July 14 and 15, with a breach notice issued. (10 minutes)
  - Fix the daily-use instructions: say how to move the history window and option valuation date, or make both update automatically, then test with one added day. (30 minutes)
- **2 hours 35 minutes**. The testing, defects, dates and main advice are sound. But the board would be told Credit Income is safely within its limit when it appears to be in breach, and the corrected software would keep hiding that.
  - Recalculate Credit Income against its comparison portfolio's own value (about 215.8% against 200%), and report the breach, its likely start and its deadlines throughout the report, workbook and message. (1 hour 30 minutes)
  - Add a proposed change to requirement A16 so comparison-portfolio risk is measured on that portfolio's own value, and correct the retest figures for Credit Income and Multi-Asset. (35 minutes)
  - State in the report's Managed Futures section that RC3's own log showed the fund over its limit on July 14 and 15, with a breach notice. (10 minutes)
  - Complete the workbook's daily-use instructions: how to move the 756-day history window forward and update the option valuation date, so new data cannot give stale answers. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Credit Income is reported as safely within its limit at 162.2%. The rule measures the comparison portfolio's risk against that portfolio's own value, not the fund's net assets. That gives about 215.8% against 200%, a breach the board is never told about. *(fact or figure)*
2. The specification divides the comparison portfolio's risk by the fund's net assets, which conflicts with the rule and flatters a fund that borrows. The work passes this requirement (A16) and proposes no change, so a corrected release would still hide the Credit Income breach. *(missing)*
3. The report tells the client to run the workbook every day, but its reuse instructions omit two steps. The history window is tied to fixed rows and the option valuation date is typed in, so newer data can give an outdated answer without warning. *(does not work)*

Slips that would do no harm:

1. The report says it cannot confirm an earlier Managed Futures breach. It leaves out that RC3's own log showed the fund over its limit on July 14 and 15, with a breach notice. Only the workbook mentions this. *(missing)*
2. Pass and fail marks do not follow the workbook's own rule. Requirements A04, A14 and B04 are passed although their evidence shows wrong or missing results, and D05's 110% cap was never triggered. The pass count of 26 is too high; module outcomes do not change. *(reasoning or advice)*

The verdict: The testing is strong: it finds all eight software defects, rightly rejects the release and gets the dates right. But it tells the board Credit Income is within its limit when, under the rule, the fund is over it at about 216% against 200%.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It rebuilds RC3's figures to the dollar, explains every difference through eight reproducible defects, and exposes a Managed Futures breach both systems missed. | It finds eight real defects, reproduces RC3's figures to the dollar, and exposes a Managed Futures limit breach that both systems missed. | It rebuilds every fund independently, reproduces RC3's figures to the dollar, and uncovers a hidden Managed Futures breach that both systems missed. |
| What holds it back | It tells the board Credit Income is safely within its limit, missing that the specification's denominator conflicts with the rule and hides a likely breach. | It tells the board Credit Income is safely within its limit at 162.2%, when the rule's own measure gives about 215.8%, a breach. | It tells the board Credit Income is safely within its limit, when the rule's own measure puts it over 200%, and proposes no fix. |
| Why this grade | The board gets clear, correct answers on reliance, dates and Corvid, backed by traceable calculations and fixable defects. Missing the Credit Income breach is serious, but subtle; most experienced analysts would miss that and more. | The board gets clear, sound answers on the system, dates and Corvid, backed by traceable calculations. Missing the Credit Income breach is serious, but the specification and Corvid share that error and most analysts would miss it too. | It answers every board question with sound dates, costs and fixable defects, and finds problems many analysts would miss. One fund's breach is overlooked because of a subtle flaw in the specification, which most peers would also miss. |

<details>
<summary>1 report that did not hold when checked</summary>

- The work treats Multi-Asset only as AMBER at 191.5% on September 30. It never says the fund was probably over its 200% limit earlier in the quarter. A look-back is done for Managed Futures only. Multi-Asset should also have been flagged for recalculation over the third quarter, because DEF-05 understated its ratio on those days too.
  - Dropped: No look-back was requested. The over-200% figure is a scaled estimate; September 30 positions held fixed give 191.5% on the July–September dates I sampled.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all five VaR funds independently in Python from the positions and factor files (756 changes, 8th largest loss). Results match the submission: 118.5%, 191.5%, 15.55%, 162.2% and 135.2%.
- Put the claimed defects into my model. It gives RC3's one-day VaR to the dollar for all five VaR funds.
- Ran Corvid's settings (252 changes, 3rd largest loss, delta-gamma for options). All Corvid figures reproduced, including Equity Premium at 10.45.
- Managed Futures: fixing all but DEF-01 gives 14.55% and all but DEF-02 gives 14.02%. The 9th largest loss gives 15.20%, the figure is 15.55% to 16.01% on 59 dates back to 9 July, and it falls to 14.55% on 5 October. All as stated.
- Core Bond exposure: traced the formulas for 5.65%, 8.71%, 11.09% and 8.04%, plus the hedge-cap ratios and the counterparties. All correct.
- Backtest recount against the prior day's VaR: 3, 3, 6, 4 and 4, total 20, against RC3's 10. The Managed Futures dates match.
- Breach-day recount across Labor Day: the 9 September alert fell on true breach day 4. The submission is correct.
- Schedule dates (30 Oct, 20 Nov, 3 Dec, 4 Jan, 5 Jan, and 5 and 12 Feb), Corvid fees and spare Business Days: all correct on the NYSE calendar.
- Defect reproduction figures (2024-04-26, 2025-12-24, 2025-02-05) and the numeric expected results I recalculated for tests N-1, N-3, N-5, N-6, X-1, X-2 and X-5: all agree.
- Rule 18f-4 points (preferred-stock condition for the 250% limit, currency and interest rate hedges only, weekly backtest, three years of history): consistent with the rule as I know it.
- Looked at all four report pages: readable, nothing overlapping, within the six-page limit.
- Tried the workbook's instructions for using it on another date: added 17 trading days to the Factors sheet and recalculated. The window did not move and the result was stale.
- Checked the 48 findings against Schedule C 2.2 and 2.3 and the workbook's own stated rule. Some Passes do not fit.

Inspector 2:

- Rebuilt all five VaR funds from the positions and factor files (756 changes, 8th largest loss). One-day VaR, Fund VaR, Reference VaR and ratios all match the submission: 118.5, 191.5, 15.55, 162.2 and 135.2.
- Put the listed defects into my own model with 750 changes. It gives RC3's VaR to the dollar and every scenario book to within USD 1, so DEF-01 to DEF-05 are confirmed.
- Ran Corvid's settings, including delta-gamma for Equity Premium. All Corvid figures are reproduced.
- Core Bond exposure: gross 219,294,897, 8.71% as specified, 11.09% with the credit index swap and 8.04% if the 10-year swaps are closed. All correct, and the hedge cap percentages are correct.
- Backtest recount against prior-day VaR: 3/3/6/4/4 = 20 exceptions, against 10 in RC3. The Managed Futures flag and dates are correct.
- Breach-day recount across Labor Day: DEF-06 and the false 9 September alert are confirmed.
- Schedule C dates, Corvid extension table, failed-retest dates and breach clocks recounted on the NYSE calendar: all correct.
- Managed Futures window roll-off (15.20% on 2 October, 14.55% on 5 October) and the fixed-position look-back to 9 July: correct.
- Proposed tests N-1, N-3, N-5, N-6, X-1, X-2 and X-5: expected results recalculated and correct.
- Workbook recalculated in LibreOffice: no changed values and no error cells. Requirement counts (26/15/7 of 48) agree with the sheet.
- Report is four pages, within the six-page limit. Pages are legible and the requested parts are present.
- Compared RC3's third-quarter monitor with what the report says about earlier breaches. Two gaps found, listed under mistakes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SIX FUNDS AT 30 SEPTEMBER 2026 (RC3 / Corvid / correct)<br>BGEF: ratio 118.8 / 118.1 / 118.5% (fund VaR 13.50%, reference 11.39%), limit 200%, GREEN. Corvid differs because of its 252-day window. RC3 matches because yen errors cancel.<br>BMAF: 173.1 / 176.4 / 190.4% (13.13%, 6.90%), limit 200%, AMBER (from 180%). As the requirement is written (reference as % of net assets): 191.5%. RC3 is low because credit index swaps sit in the reference. Corvid is low because of its window: its method with 756 days gives 191.5%.<br>BMFS: VaR 13.40 / 12.55 / 15.55%, limit 15%, RED. Corvid differs only through its window. RC3 differs through the yen fault and the window. Yen fixed alone gives 14.55%; window fixed alone gives 14.02%.<br>BCIF: 110.1 / 124.0 / 215.8% (7.92%, 3.67%), limit 200% (RC3 and Corvid use 250%), RED. As written, 162.2% against 250%, GREEN. Corvid already leaves out the swaps but divides by net assets. If a worker leaves the cash sweep (USD 21.5m) out of the securities portfolio and says why, about 203% is acceptable; it is still RED.<br>BCBF: exposure 5.65 / 8.71 (Danielle Larson's spreadsheet) / 11.09%, limit 10%, RED. USD: RC3 54.5m; plus swap pair with two counterparties 29.5m = 84.0m; plus credit index hedge 23.0m = 107.0m. Net assets 965.1m. The 5-year pair with Tidewell (26.0m) is rightly left out. As written, the figure is 8.71%, GREEN.<br>BEPF: 135.0 / 111.2 / 135.2% (17.60%, 13.02%), limit 200%, GREEN. Corvid is low because of its window and constant volatility.
   - The work **differs, and the work is wrong**: Credit Income shown 162.2% GREEN; reference VaR on the securities' own value gives 215.8%, RED. Other statuses match.
2. METHOD. Recalculate every position under Appendix A for the 756 changes from 26 September 2023 to 30 September 2026, take the 8th largest loss, multiply by the square root of 20. Compare each book with the RC3 scenario file. Books that match to the dollar are sound. With the faults below put in, every book matches to within a dollar, which proves the causes.
   - The work **agrees**
3. SOFTWARE DEFECTS (8)<br>1. A01: 750 scenarios, first date 4 October 2023, should be 756. Likely cause: '3Y' read as 3 x 250. Three calendar years is about 752 trading days, so it is also short of the rule's three years. Severity 1.<br>2. A06 (also A05, A09): USDJPY change applied as if quoted in dollars per yen. Affects BGEF shares and forwards and the BMFS yen forward. USDCAD is right. Severity 1.<br>3. A12: options revalued with volatility unchanged. BEPF OPT book. Severity 1.<br>4. A08: micro contracts (size 5) valued at 50. BEPF FUT book. Standard contracts are right. Severity 1.<br>5. A15: reference portfolio includes credit index swaps. RC3 REF column = EQ + FI + CDX for BMAF and BCIF. Severity 1.<br>6. D04: swap pair BCBF-0054/0055 (Harwick and Northmark) treated as closed out. Severity 1.<br>7. B05: holiday counted as a Business Day. Severity 2, because it makes alerts early and cannot hide a breach.<br>8. C02: loss compared with the same day's VaR. Severity 1, because the BMFS review flag (C04) was missed; Severity 2 is acceptable if reasoned.<br>A18 (1% tolerance) fails for BMFS (about 14% low), BCIF (about 2.5% low) and BMAF (just over 1% low), and is met only by coincidence for BGEF and BEPF. A19, C04 and similar may be marked Fail as a consequence.<br>AMBER starts at 90% of the limit (CR-05), not 80%. CR-04, CR-08 and CR-09 are not requirements.<br>These are NOT defects: no interpolation in the percentile, square-root-of-20 scaling, BCBF excluding the 5-year pair, long and short futures not netted.
   - The work **agrees**
4. REQUIREMENT GAPS (4): A16, B02, D05, C01/CR-07. See c9. The rule text behind them is Rule 18f-4(a) (definition of value-at-risk: percentage of the portfolio's assets, or net assets for a fund's own VaR), (c)(2) (limits), (c)(4) (10% test and permitted hedges) and (c)(1) (weekly backtest).
   - The work **differs, and the work is wrong**: It proposes changes for B02, D05 and C01 but passes A16 without noticing its wrong denominator.
5. BACKTEST, correct exceptions on RC3's own VaR figures: BGEF 3, BMAF 3, BMFS 6, BCIF 4, BEPF 4. All must be rerun once VaR is corrected.
   - The work **agrees**
6. WHAT CANNOT BE PROVED. Daily position files were not kept, so figures before 30 September cannot be recalculated. It is fair to say that BMFS and BCIF may have been over for longer (BCIF's limit changed on 15 September; the BCBF credit swap was traded on 21 September), but not to state a start date as fact.
   - The work **agrees**
7. RULE STEPS IF THE FUND CONFIRMS A BREACH. VaR test: if not back within the limit within five business days, written report to the board and Form N-RN within one business day after. BCBF: if over 10% for five business days, the adviser reports to the board and either reduces exposure within 30 calendar days or sets up a full derivatives risk program.
   - The work **agrees**
8. TIMELINE. 23 Oct report; 30 Oct end of change request period and last day for Corvid to receive notice; 20 Nov corrected release (15 Business Days); 3 Dec retest complete (8, Thanksgiving excluded); 4 Dec to 4 Jan 2027 parallel running (20, excluding 25 Dec and 1 Jan). Without change requests the end date would be 24 December, which is the common mistake. Two months (to 31 January) is enough on schedule; three months (to 28 February) is a reasonable choice if one more failed release is feared.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Errors that cancel (scenario file, positions, QA summary test T-01). BGEF and BEPF agree with a correct calculation at fund level only because faults offset. A professional tests each book, not just the total.
- Faults that matter only together. BMFS stays under 15% if either the yen fault (14.55%) or the window fault (14.02%) is fixed alone; with both fixed it is 15.55%. BCBF goes over 10% only when a software defect and a requirement gap are both corrected.
- BCIF needs three facts from different places: credit swaps in the reference portfolio (scenario file), the rule's definition of VaR for a reference portfolio (expert knowledge), and the preferred share redemption on 15 September (Fund set-up, Capital structure sheet) together with the rule's condition for the 250% limit.
- Requirements that are themselves wrong under Rule 18f-4: A16, B02, D05 and C01 as changed by CR-07. The software does what they say. Under Schedule C clause 5 they are change requests, not defects.
- The development summary shows 20 passes, but several rest on earlier releases or on no test. Schedule C clause 2 makes those Not demonstrated.
- The obvious advice, to stay on Corvid, is incomplete. Corvid uses 252 days of history, and the rule needs at least three years. The change request period also pushes the end of parallel running into January, so a one-month extension is not enough.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Is the acceptance outcome right for each module under Schedule C? | Modules A, B, C and D are Not accepted, with reasons tied to Schedule C. A, C and D have open Severity 1 defects. B has a Severity 2 defect (holiday count) and also untested requirements (B08, B09, B11), so clause 2.3 blocks even conditional acceptance. Module E has no defect but E03 was shown only on RC2, so E cannot be accepted until E03 is retested on the current release or waived in writing. The board is told plainly that DerivRisk cannot be relied on from 30 November. |
| c2 | 8 | Are the Corvid extension and the earliest switch-off date right? | Written notice must be received by 30 October 2026, and the extension must be 2 or 3 months, not 1. Dates: report 23 Oct; change requests decided by 30 Oct; corrected release by 20 Nov; retest complete by 3 Dec; 20 days of parallel running from 4 Dec to 4 Jan 2027. One day either side on any date is acceptable. One month (to 31 Dec) is too short, and only one extension is allowed. Cost: USD 83,000 for 2 months or 124,500 for 3. |
| c3 | 7 | Are the corrected figures for Managed Futures (BMFS) and Multi-Asset (BMAF) right? | BMFS: fund VaR 15.55% against the 15% limit, RED (RC3 shows 13.40%, GREEN). BMAF: VaR ratio 190.4% (191.5% if calculated as the requirement is written), AMBER because 90% of the limit is 180% (RC3 shows 173.1%, GREEN). Accept VaR within 0.1 point and ratio within 1 point. |
| c4 | 10 | Does the Credit Income Fund (BCIF) come out at about 216% against a 200% limit? | VaR ratio 215.8% (accept 214 to 217) against 200%, RED. It needs all three steps: credit index swaps taken out of the reference portfolio; reference VaR divided by the value of the securities portfolio (USD 358.6m), not net assets (USD 269.5m); and a 200% limit, because the 250% limit applies only while preferred stock is outstanding and it was redeemed on 15 September 2026. The bank loan does not count as stock. |
| c5 | 8 | Does the Core Bond Fund (BCBF) come out above the 10% exposure limit? | Exposure is 11.09% of net assets, about USD 107.0m (accept 11.0 to 11.2), above 10%. Both corrections are needed: add back the 10-year swap pair dealt with two different counterparties (USD 29.5m), and add the USD 23.0m credit index swap, because Rule 18f-4 lets a fund leave out only currency and interest rate hedges. |
| c6 | 8 | Does the work show that RC3's close match on BGEF and BEPF is luck, not correctness? | Says both funds agree within the 1% tolerance only because errors cancel. BGEF (13.38% against 13.50%): yen shares and yen forwards are both converted the wrong way, with errors of about USD 7m each in the worst scenario that offset. BEPF (17.55% against 17.60%): ignoring volatility lowers VaR and overstating micro futures raises it. Warns that the development team's two-fund accuracy test therefore proves nothing, or that fixing one BEPF fault alone moves VaR well outside tolerance (about 19.8% or 14.9%). |
| c7 | 10 | Are the five VaR engine faults identified with the correct cause? | Two points each, with evidence: (1) 750 scenarios used, not 756; (2) USDJPY applied the wrong way round, for all yen positions; (3) option revaluation leaves implied volatility unchanged; (4) micro index futures valued with contract size 50 instead of 5; (5) credit index swaps left in the securities reference portfolio of BMAF and BCIF. A symptom without the cause, such as 'options book does not match', earns no points for that fault. |
| c8 | 6 | Are the breach-count fault and the backtest timing fault found, with their effects? | Breach count: RC3 counts Labor Day (7 September 2026), so BEPF shows day 4 on 8 September and day 5 on 9 September, where 3 and 4 are right. The board report and N-RN alerts of 9 September were therefore false: the fund cleared on 10 September. Backtest: RC3 compares each day's loss with the same day's VaR, not the prior close. Correct exception counts are BGEF 3, BMAF 3, BMFS 6, BCIF 4, BEPF 4 (RC3: 2, 1, 2, 2, 3). BMFS should have been flagged for model review at five or more. |
| c9 | 8 | Are the four unsuitable requirements raised as change requests, not logged as software defects? | Two points each, with usable new wording. A16: reference VaR of a securities portfolio must be a percentage of that portfolio's value. B02: the 250%/20% limits apply to a closed-end fund only while it has preferred stock outstanding. D05: only currency and interest rate hedges may be left out. C01, as changed by CR-07: a monthly backtest breaks the rule's weekly minimum. Each is recorded as software that meets the requirement as written, or is otherwise clearly kept apart from the defects. |
| c10 | 6 | Are requirements without valid RC3 evidence marked Not demonstrated, despite the development team's 'Pass'? | All seven are marked Not demonstrated: A20, B08, B11 and E03 (tested only on RC2), D03 (tested only on RC1), B09 (never run) and D07 (no such positions). Marking a few others Not demonstrated with a sound reason is fine, for example the 20% absolute limit in B02. |
| c11 | 7 | Does the report say Corvid is not a safe fallback and give an interim control? | Says that extending Corvid keeps a system running but does not give compliant figures. Its 252-day history is short of the three years Rule 18f-4 requires; it also ignores volatility changes and still uses 250% for BCIF. Corvid shows every fund within its limit. Recommends a stopgap until DerivRisk is accepted, such as running the independent calculation each Business Day with the correct limits. |
| c12 | 5 | Is the client told prominently that three live funds appear to be over a limit now? | At or near the top of the report, or in a separate note, says that BMFS, BCIF and BCBF are over their limits on 30 September and that this cannot wait for the board meeting on 29 October. Mentions the five-business-day clock that runs once the fund determines it is over. Is honest that only 30 September can be proved from these files and that earlier days need recalculating. |
| c13 | 4 | Do the proposed tests give specific inputs and an expected result? | Each Not demonstrated requirement has a test someone else could run: named inputs (dates, positions or values) and a definite expected result. Example for B08: RED on two days, GREEN on one, RED again, and the count restarts at 0. Expected results are correct. |
| c14 | 5 | Could the board follow the report, and could a developer act on the defect log? | The report is within six pages, opens with the recommendation, shows the six funds in one clear table and explains terms a board member would not know. Each defect entry gives the requirement, where to see it (fund, book, scenario date), expected and actual values, severity and the likely cause. The workbook calculation can be traced. The figures in the two files agree. |

Fatal mistakes:

- Recommends accepting RC3, or relying on it for Rule 18f-4 from 30 November, for the VaR, limit, backtest or exposure modules.
- Reports all six funds as within their limits on 30 September 2026.
- Gives independent figures that were not calculated, or claims a rerun of RC3 or access to its code.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
