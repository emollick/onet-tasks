# Set year-end claim reserves and July rates

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › everyday assignment for O\*NET task 24015

> **O\*NET task:** Analyze data to determine premium rates required and cash reserves and liabilities necessary to ensure payment of future benefits.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a workers' compensation pool's loss triangles, calculate its unpaid claim liability at December 31, 2025, and work out contribution rates by class for July 2026. |
|:---|:---|
| Employer (invented) | Midland Care Providers Workers' Compensation Trust, Chicago, IL |
| To hand over | Excel workbook with a one-page summary and actuarial exhibits |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **10 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.2 Sol: 5 minutes; GPT-6.1 Terra: 10 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mary Larson <mlarson@midlandcaretrust.org>  
> **To:** Tuan Wang <twang@midlandcaretrust.org>  
> **Date:** Wednesday, January 14, 2026, 8:52 AM  
> **Subject:** FW: Year-end claim liability and July 1 rates
>
> Tuan,
>
> Barbara's note is below. This is the same job Joan did every January, and it's yours now that she has retired. Please stay with her methods so the years compare, and bring the factors up to date with the new diagonal. If you depart from her anywhere, say where and why.
>
> Send us one Excel workbook with working formulas. Put a one-page summary in front that Barbara can hand to the auditors and Samir Okafor can take to the Trustees. It should show the liability by component, the entry to the ledger, the indicated rate change and the new class rates, with a few lines on what moved since last year. The exhibits go behind it: triangles, factors, ultimates, liability by fund year and the rate build-up.
>
> I need it by Friday, January 30.
>
> Mary
>
> ---
>
> **From:** Barbara Palmer  
> **Sent:** Tuesday, January 13, 2026, 4:10 PM  
> **To:** Mary Larson  
> **Subject:** Year-end claim liability and July 1 rates
>
> Mary,
>
> Two things from the actuarial side:
>
> 1. The unpaid claim liability at December 31, 2025, for the year-end statements. The auditors start February 2. Case reserves in the ledger are \$8,198,290, net of our retention, and are current. IBNR is still at \$3,622,163 and ULAE at \$878,474, both from Joan's last report, so I need the adjustment to each.
>
> 2. Contribution rates per \$100 of payroll by class for July 1, 2026. The Trustees vote on February 12. The 7.5% margin stands, and the change should be uniform across classes.
>
> Attached: Natalie's loss run, Joan's triangles and last report, Joshua's payroll and rates, my draft budget and the excess quote. We are taking the quote as offered. Use the draft budget as it is.
>
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Actuarial\_Report\_2024-12-31.pdf](inputs/Actuarial_Report_2024-12-31.pdf) · PDF, 13 KB
- [Budget\_2026-27\_Draft.xlsx](inputs/Budget_2026-27_Draft.xlsx) · Excel workbook, 7 KB
- [Excess\_Quote\_2026-27.pdf](inputs/Excess_Quote_2026-27.pdf) · PDF, 3 KB
- [Loss\_Run\_2025-12-31.xlsx](inputs/Loss_Run_2025-12-31.xlsx) · Excel workbook, 273 KB
- [Loss\_Triangles\_thru\_2024-12-31.xlsx](inputs/Loss_Triangles_thru_2024-12-31.xlsx) · Excel workbook, 8 KB
- [Payroll\_and\_Rates.xlsx](inputs/Payroll_and_Rates.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Claim\_Liability\_2025-12-31\_and\_Rates\_2026-07-01.xlsx](output/Claim_Liability_2025-12-31_and_Rates_2026-07-01.xlsx) · Excel workbook, 267 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mary,
>
> The workbook is finished. The one-page summary is in front for Barbara and Samir, and the exhibits behind it run on live formulas.
>
> **Liability at December 31, 2025**
>
> | Component | Liability (\$) | In ledger (\$) | Adjustment (\$) |
> |---|---|---|---|
> | Case reserves | 8,198,290 | 8,198,290 | 0 |
> | IBNR | 3,961,233 | 3,622,163 | +339,070 |
> | ULAE | 967,245 | 878,474 | +88,771 |
> | **Total** | **13,126,768** | **12,698,927** | **+427,841** |
>
> **Rates for July 1, 2026**
>
> The indicated change is **+3.4%**, or \$3.39 per \$100 of payroll against \$3.28 at current rates.
>
> | Class | Current | New |
> |---|---|---|
> | 8829 | 4.38 | 4.53 |
> | 8835 | 3.41 | 3.52 |
> | 8842 | 3.90 | 4.03 |
> | 8864 | 2.35 | 2.43 |
> | 8869 | 1.96 | 2.03 |
> | 8810 | 0.21 | 0.22 |
>
> The required rate is almost the same as last year's \$3.40. In effect, this increase is the part of last year's 7.9% that the Trustees did not adopt.
>
> **Where I differ from Joan**
> - **Oldest year:** The 2015-16 year has aged past the end of her triangle, so I split her 1.010 tail: 1.004 for the year just passed and 1.006 after it. Using the full 1.010 again would double-count and add about \$171,000.
> - **Factors:** Seven of her nine factors moved with the new diagonal. The largest is 6-18 months, from 2.750 to 2.900. Together these moves add about \$137,000 to the liability and 0.2 point to the rate change. They are my judgment, with reasons in Exhibit 2.
>
> Everything else follows her report. Running her method on last year's inputs reproduces her published results to within \$2.
>
> **For Barbara**
> - **Excess recoveries:** One closed claim, WC20-0018, was paid \$824,120 above our retention. The loss run doesn't show how much the carrier has reimbursed. Any balance still due is a receivable and is not in these figures.
> - **Excess quote:** It needs a loss run valued within 90 days of binding. The December 31 run works only through March 31.
> - **Budget:** I used the draft as it is. It includes a two-year claims system cost, which should come out of the rate when the project ends.
>
> **Before it goes out**
> - The preparer, credentials and date lines on the summary are blank and need to be completed.
> - The last tab lists individual claims, without member names or injury details. Send the Trustees only the summary page.
>
> The workbook is `output/Claim_Liability_2025-12-31_and_Rates_2026-07-01.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 6 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The liability, ledger entry and new rates follow last year's method and agree with the source files. One comparison in the summary includes a newer year, but older years still held steady and no result changes.
- **Nothing** (the middle answer). The liability, ledger entry and new rates follow last year's method and agree with the source files. One summary sentence uses totals that include a newer year, but its conclusion still holds and no result changes.
- **Nothing**. The liability, ledger entry and class rates follow last year's methods, agree with the records supplied and explain each change. One comment compares totals that include a newer year, but the older years alone tell the same story.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Change the summary sentence's formula to add up only 2023-24 and earlier from Exhibit 6, so it reads \$1.09 million reported against \$1.08 million expected.
- **6 minutes** (counts). Change the two totals in the summary's "Older years held steady" paragraph to add only 2023-24 and earlier, so it reads \$1.09 million reported against \$1.08 million expected.
- **6 minutes**. Point the two figures in that summary sentence at the 2023-24 and prior years only, so it reads \$1.09 million reported against \$1.08 million expected, then re-read the paragraph.

**Confirmed mistakes**

Mistakes that matter:

1. The summary's "Older years held steady" paragraph gives \$3.22 million of losses reported in 2025 against \$3.23 million expected. Those totals include 2024-25, which is not an older year. The older years alone were about \$1.09 million against \$1.08 million. *(fact or figure)*

The verdict: The liability, ledger entry and new class rates are sound, follow last year's methods and tie to the source files. One sentence on the summary page overstates the older years' reported losses about threefold, though its conclusion that they held steady still stands.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It follows Joan's methods, splits the tail factor correctly for the newly aged year, and proves itself by reproducing last year's published results. | It follows the predecessor's method exactly, splits the old-age tail factor correctly, ties every input to its source and explains each changed factor. | It follows Joan's method exactly, proves it by reproducing her published results, and correctly splits the tail factor instead of double counting development. |
| What holds it back | The summary's "older years held steady" line quotes \$3.22 million against \$3.23 million, totals that wrongly include the 2024-25 year. | The summary's "older years held steady" paragraph quotes loss totals that include the recent 2024-25 year, so that sentence needs correcting before auditors see it. | The summary's "older years held steady" paragraph quotes reported-loss totals that include 2024-25, so that supporting comparison is mislabelled for auditors and Trustees. |
| Why this grade | The liability, ledger entry and new rates are right, traceable and ready for auditors and Trustees. One supporting sentence uses the wrong totals, but its conclusion still holds and no result changes. | The liability, ledger entry and new rates are sound, traceable and ready to use. Last year's results are reproduced as proof of method. The one confirmed error is a mislabelled comparison that changes no result. | The liability, ledger entry and class rates are sound, traceable through live formulas and checked against last year's report. The one confirmed slip mislabels a comparison in the commentary and changes no result or conclusion. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The liability, ledger entry and new rates follow last year's method and agree with the source records. One background sentence describes a loss figure too loosely, but its comparison and conclusion hold and no decision depends on it.
- **Nothing** (the middle answer). The liability, ledger entry and new rates follow last year's method and match the source files. One front-page sentence leaves the newest year out of a comparison, but its conclusion holds and no booked or voted figure changes.
- **Nothing**. The liability, ledger entry and new rates are sound, follow last year's method and agree to the source files. One loosely labelled comparison on the front page changes no result, conclusion or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Point the front-page sentence at the 2023-24 and earlier rows of Exhibit 6, so it reads \$1.09 million reported against \$1.08 million expected, then recheck the page.
- **10 minutes** (counts). Re-point the summary sentence's two formulas to fund years 2023-24 and earlier, so it reads \$1.09 million reported against \$1.08 million expected, and label it as those years only.
- **10 minutes**. Reword the front-page sentence and repoint its formula to 2023-24 and earlier only, showing \$1.09 million reported against \$1.08 million expected, then check it against Exhibit 6.

### Confirmed mistakes

Mistakes that matter:

1. Under "Older years held steady", the front page says losses reported in 2025 were \$3.22 million. That omits the newest fund year; the full figure is about \$4.48 million. For the older years alone it is about \$1.09 million, against \$1.08 million expected. *(fact or figure)*

The verdict: The liability, ledger entry and new class rates are sound, follow the previous actuary's methods, and tie to the source files. One sentence on the summary page mislabels a \$3.22 million loss figure and should be corrected before auditors and Trustees see it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It carries Joan's method forward faithfully, splits the tail factor correctly for the oldest year, and proves the method by reproducing last year's results. | It updates the predecessor's method correctly, splits the oldest-year tail with a clear reason, and proves last year's results can be reproduced. | It follows Joan's method faithfully, splits the aged tail correctly, ties to the ledger and reproduces last year's published results as proof. |
| What holds it back | One front-page sentence on older years quotes \$3.22 million of reported losses, a figure that covers a different group of years than the text says. | The front page's "older years" sentence quotes a \$3.22 million reported-loss figure that covers a different group of years than the label says. | A front-page sentence about older years quotes \$3.22 million of reported losses that mixes in 2024-25 and leaves out the newest year. |
| Why this grade | The liability, ledger entry and class rates are sound, traceable and ready to use, with departures explained and useful warnings added. The one confirmed mistake is a mislabelled explanatory figure that changes no result and is quickly fixed. | The liability, ledger entry and class rates are sound, traceable and tied to the ledger, and departures from the old method are explained. One mislabelled sentence on the summary needs correcting but changes no result. | The liability, ledger entry and new rates are sound, fully traceable and checked against last year's report. One mislabeled figure in the front-page commentary needs fixing before auditors see it, but it changes no result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loss run rebuilt from the original: 2,270 claims, no duplicates, all in the right fund year. Combining claims by occurrence and capping at \$500,000 gives case reserves of \$8,198,289.93, which matches the ledger and the workbook.
- Loss Data tab and prior triangles compared cell by cell with inputs/: no differences. COVID-19 (code 83) amounts by year match, and all 198 claims are closed.
- Link ratios, averages, cumulative factors and the stated reasons for each selection checked: all correct. Exactly seven of nine incurred factors moved, as claimed.
- Tail split of 1.004 and 1.006 follows the 1.003 to 1.005 guidance in last year's report and keeps the total tail at 1.010.
- Methods compared with the 2024 report (incurred development at 42 months and older, B-F for the latest three years, expected loss rate, half-year earned formula, 12% ULAE): followed. IBNR of \$3,961,233 and ULAE of \$967,245 hold.
- Ledger entry of \$339,070 plus \$88,771, or \$427,841, is correct in amount and direction.
- Rate build-up checked against the budget (\$2,294,000), excess quote (0.158), payroll (\$275,150,000), 7.5% margin and 4.7% gross-up: +3.36%. All six class rates are rounded correctly.
- Recomputing last year from its own inputs gives the published IBNR and ULAE within \$2, and the 7.85% indication.
- Roll-forward, actual against expected, rate bridge and sensitivity cases traced: they tie, and the \$171,362, \$137,007 and 67% of margin figures are right.
- Whole workbook recalculated in LibreOffice: no cell changed and there are no error values.
- Summary text, Notes and message.md figures checked against the exhibits and inputs (excess recovery of \$824,120, \$340,910 carrier share, March 31 loss run limit): consistent.
- Page images viewed for Summary, Notes, and Exhibits 2, 5 and 6: the summary fits one page, and text is legible with no overlap. Every exhibit asked for is present.

Inspector 2:

- Rebuilt the 12/31/2025 diagonal from the 2,270-claim loss run, combining claimants by occurrence before the \$500,000 limit: paid, case and incurred match Exhibit 1 in every fund year, and case is \$8,198,290, agreeing to the ledger
- Compared loss-run control totals, claim counts and open counts, fund year against injury date, and duplicate claim numbers: no exceptions
- Checked all link ratios, weighted averages and cumulative factors against the triangles, and last year's factors and tail against Joan's report: correct, and the changed selections are disclosed with reasons
- Traced ultimates, expected loss rate (1.853), earned 2025-26 ultimate, IBNR \$3,961,233 and ULAE \$967,245: they follow the prior report's method
- Checked the ledger entry: \$339,070 + \$88,771 = \$427,841, debits equal credits
- Traced the rate build-up: payroll \$275.15M, loss rate 1.858, 12% ULAE, 7.5% margin, excess at 0.158, budget \$2,294,000, 4.7% gross-up, giving +3.36% and the six class rates shown; all correct
- Checked payroll, rates, budget, quote and prior-report inputs against the source files: all match
- Recalculated the whole workbook in LibreOffice: no value changed and no errors
- Checked the sensitivity cases and the message's statements (\$171,000 tail effect, \$137,000 factor effect, 0.2 point, 90-day date of March 31, \$824,120 over retention): all supported
- Viewed the rendered summary, notes and exhibits: the summary fits one page and nothing is cut off
- Checked the 'what moved' sentences on the Summary against Exhibit 6 and the loss run: one is mislabelled

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): nothing**. The \$3.22m/\$3.23m figures are the correct all-year totals, misdescribed as older years only; the correct \$1.09m/\$1.08m still supports 'held steady'. Liability, ledger entry and +3.4% rates are unaffected, so no decision changes.
- **GPT-6.2 Sol (OpenAI): 5 minutes**. The ledger entry and proposed class rates are supported and unchanged. The one-page handout nearly triples the older-year figures by including 2024–25, so correct that comparison before sharing it with auditors and Trustees.
  - Correct Summary cell A33 to report \$1.09 million actual versus \$1.08 million expected for 2023–24 and prior, excluding 2024–25 from both figures. (5 minutes)
- **GPT-6.1 Terra (OpenAI): 10 minutes**. The summary substantially overstates reported and expected losses for the older years, although the liability and rate calculations are unaffected.
  - Correct the summary’s older-year reported and expected loss totals to exclude 2024-25. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New diagonal at 12/31/2025, limited to \$500,000 per occurrence: incurred 2015-16 to 2025-26 = 2,283,468; 2,308,667; 3,228,393; 2,848,868; 3,548,528; 4,031,839; 3,997,366; 3,677,756; 3,863,983; 2,889,352; 1,260,339. Paid = 2,115,468; 2,250,667; 2,940,393; 2,519,868; 3,057,028; 3,780,839; 2,818,379; 2,567,622; 2,396,013; 1,087,602; 206,389. Four occurrences are capped: WC20-0018, WC21-0242, WC23-0053, and WC22-0072, where two claimants (352,740 and 371,126) must be combined.
   - The work **agrees**
2. Case reserves net of retention = \$8,198,290 (limited incurred less limited paid), which ties to the ledger figure in the brief. Before the retention, loss run outstanding is \$8,539,200.
   - The work **agrees**
3. IBNR about \$3.93 million (reasonable range 3.7 to 4.4 million, depending on factor selections). Method: incurred development at 42+ months, incurred B-F at 30, 18 and 6 months, with 2025-26 limited to injuries through December 31 (reported + expected x (0.50 - percent reported)). Reference incurred factors 2.800, 1.180, 1.070, 1.020, 1.018, 1.010, 1.008, 1.006, 1.004, 1.004, tail 1.007. Taking the single 114-126 link of 1.043 at face value would push IBNR to about 5.4 million.
   - The work **agrees**
4. ULAE reserve about \$0.96 million = 12% x (IBNR + half of case reserves). Total unpaid claim liability about \$13.1 million (range 12.8 to 13.6 million), against 11,897,566 a year earlier.
   - The work **agrees**
5. Ledger entry with the reference selections: increase IBNR by about \$310,000 (3,932,283 less 3,622,163) and ULAE by about \$85,000 (963,771 less 878,474), a total charge of about \$395,000. The amounts follow the selected factors.
   - The work **agrees**
6. Loss rate for 2026-27 about \$1.86 per \$100: payroll-weighted 2020-21 to 2024-25 selected ultimates, less COVID-19 claims (cause 83: 901,951 in 2020-21 and 85,052 in 2021-22), trended 1.5% a year to 2026-27, projected payroll 275,150,000.
   - The work **agrees**
7. Required contributions about \$9.32 million, \$3.39 per \$100: loss 5.113M + ULAE 12% 0.614M + margin 7.5% 0.429M + excess 0.158 x payroll = 434,737 + fixed expense 2,294,000, all divided by (1 - 4.7%).
   - The work **agrees**
8. Current class rates average \$3.278 on 2026-27 payroll, so the indicated change is about +3.4% (range +2.5% to +5%). Class rates, about: 8829 4.53, 8835 3.52, 8842 4.03, 8864 2.43, 8869 2.03, 8810 0.22. Leaving COVID-19 claims in would show about +7.4%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
