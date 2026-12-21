# Produce the November carbon risk report

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 19572

> **O\*NET task:** Analyze pricing or risks of carbon trading products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Value a paper company's carbon allowances, futures, forwards and options at month-end, measure cover and risk, and issue the committee report with its supporting workbook. |
|:---|:---|
| Employer (invented) | Baird Creek Paper Corporation, Green Bay, WI |
| To hand over | Two-page PDF risk report and supporting Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **10 minutes**, so 99.1% of a person's time is saved (three judges: nothing, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Angela Maldonado <angela.maldonado@bairdcreekpaper.com>  
> **To:** Tunde Duncan <tunde.duncan@bairdcreekpaper.com>  
> **Cc:** Nicholas Banks <nicholas.banks@bairdcreekpaper.com>  
> **Date:** Wednesday, December 2, 2026, 8:14 AM  
> **Subject:** November carbon risk report
>
> Tunde,
>
> The November close is loaded, so please run the month-end carbon valuation and risk report as of November 30. It goes to Joseph Carpenter and the Treasury Risk Committee, who meet on Tuesday, December 8.
>
> I need two files by noon on Friday, December 4:
>
> 1. **carbon_risk_report_2026-11.pdf**: the two-page committee report. Use the same sections and tables as October, with October as the comparison month. Write new commentary: what moved the book, where we stand on cover and limits, and what we need to do about anything out of line.
> 2. **carbon_risk_workbook_2026-11.xlsx**: the supporting workbook, with the valuation of each position, cover by bucket, the 500 scenario results, stress tests, option sensitivities and limit checks. Nicholas will tie the report out to it on Monday morning, so the figures need to match.
>
> Run the simulation in whatever you like, as long as the scenario results are in the workbook.
>
> Attached:
>
> - carbon_positions_20261130.xlsx: open positions from the ETRM
> - carbon_market_data_20261130.xlsx: settlements, offset marks, FX, vols and zero curves
> - carbon_settles_501d.csv: daily settlement history
> - compliance_obligations_rev4.xlsx: Anna Lopez's latest schedule. Use Rev 4. The October report used Rev 3.
> - TRS-CR-014_carbon_valuation_and_risk_standard.pdf: methods and limits, no changes since October
> - carbon_risk_report_2026-10.pdf: last month's report
>
> Thanks,  
> Angela
>
> Angela Maldonado  
> Director, Commodity Risk  
> Baird Creek Paper Corporation, Green Bay, WI

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TRS-CR-014\_carbon\_valuation\_and\_risk\_standard.pdf](inputs/TRS-CR-014_carbon_valuation_and_risk_standard.pdf) · PDF, 8 KB
- [carbon\_market\_data\_20261130.xlsx](inputs/carbon_market_data_20261130.xlsx) · Excel workbook, 9 KB
- [carbon\_positions\_20261130.xlsx](inputs/carbon_positions_20261130.xlsx) · Excel workbook, 13 KB
- [carbon\_risk\_report\_2026-10.pdf](inputs/carbon_risk_report_2026-10.pdf) · PDF, 34 KB
- [carbon\_settles\_501d.csv](inputs/carbon_settles_501d.csv) · CSV table, 35 KB
- [compliance\_obligations\_rev4.xlsx](inputs/compliance_obligations_rev4.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [carbon\_risk\_report\_2026-11.pdf](output/carbon_risk_report_2026-11.pdf) · PDF, 44 KB
- [carbon\_risk\_workbook\_2026-11.xlsx](output/carbon_risk_workbook_2026-11.xlsx) · Excel workbook, 534 KB

carbon\_risk\_report\_2026-11.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="carbon_risk_report_2026-11.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="carbon_risk_report_2026-11.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Angela,
>
> The November carbon risk report (two pages) and its supporting workbook are ready. One item is out of line: WA-EY27 cover is below its band.
>
> | | November | October | Status |
> |---|---|---|---|
> | WA-EY27 cover (band 40% to 80%) | 37.2% | 44.4% | **Outside** |
> | Other five cover buckets | In band | In band | Within |
> | Net ten-day VaR (limit \$750k) | \$607k, 80.9% | \$618k, 82.3% | Warning |
> | Largest net stress loss, S5 (limit \$3,000k) | \$2,155k, 71.8% | \$2,384k, 79.5% | Within |
> | Unrealized gain | \$2,003k | \$1,443k | n/a |
>
> - **WA-EY27:** Rev 4 adds 5,500 allowances to Kelso's 2027 forecast; on Rev 3, cover would be 42.8%. Getting back to 40% takes 1,170 allowances, or 2 Dec-27 lots.
> - **VaR:** Rev 4 also keeps VaR on Warning. On Rev 3 volumes it would be \$585k.
>
> **Please check before it goes to Joseph**
> 1. **The recommendations are my judgment.** The report recommends 3 WCA lots, because with 2 a 5.4% fall in WCA would breach the band again. It also offers 2 Dec-27 EUA lots as an optional way to clear the VaR Warning.
> 2. **I added a paragraph on December expiries.** All 153 Dec-26 futures lots expire before the next report, starting with EUA on December 14. Taking delivery of all of them would need about \$7.5 million. I assumed they can be delivered or rolled; please confirm the plan.
>
> **Question for you (not in the report)**
> - Do the 2028 buckets move to the 80% to 105% band at the January month-end? Section 7 read literally says they do. On November 30 figures all three would fall short: CA-EY27 by 37 lots, WA-EY27 by 18 and EU-EY27 by 23. You may want to raise this on Tuesday.
>
> **For Nicholas**
> - Start at the "Report tables" sheet, which follows the report's order. "Commentary support" covers the figures in the text.
> - Valuation, cover, VaR, stress, sensitivities and limits are live formulas. The scenario P&L by position and the what-if VaR figures are pasted from a Python run.
> - As a method check, I re-ran October and got net ten-day VaR of \$616k against the published \$618k. It is approximate, because October's vols, curves and offset marks, and 21 of its scenarios, weren't in the files.
> - Some totals differ by 1 from their rounded parts; the report has a note on this.
>
> Files are in output/:
> - carbon_risk_report_2026-11.pdf
> - carbon_risk_workbook_2026-11.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 15 minutes | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Figures follow the company's standard, match the workbook, and the one breach gets a clear recommendation. The loose wording on rolling futures is minor: rolling still protects the price, and allowances can be bought before the deadline.
- **15 minutes** (counts). The figures, tables and main recommendation are sound and tie to the workbook. But one paragraph offers the committee a choice on expiring contracts, days before they expire, that would not supply the allowances in time.
  - Rewrite the December expiries paragraph: rolling into December 2027 contracts delivers after the 2027 surrender dates, so recommend delivery, or say replacement allowances must be bought before then. (15 minutes)
- **15 minutes**. The figures follow the company's standard and match the workbook. But one paragraph offers the committee a choice on expiring contracts that could leave the company without permits when they are due, and the first expire within days.
  - Rewrite the December expiries paragraph: contracts rolled to December 2027 arrive after the autumn 2027 deadlines, so recommend taking delivery or buying replacements that arrive in time. (15 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report treats rolling the expiring December 2026 futures as equal to taking delivery. The next December contracts deliver in late December 2027, after the September and November 2027 surrender dates, so a roll into them would not supply those allowances in time. *(reasoning or advice)*

The verdict: The report and workbook are accurate: values, cover, risk, stress and option figures all match an independent rebuild. The one cover breach is explained with a sound fix. The only weak point is loose advice on rolling expiring futures.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | about the same |
| What it does best | Every valuation, risk and stress figure I recomputed matched, and the report leads with the one breach and a reasoned, sized fix. | It leads with the one cover breach, explains its cause, and recommends a sized trade backed by a workbook that ties to every figure. | Every figure is correct and traceable, and the cover breach is explained, sized and answered with a tested recommendation to buy three lots. |
| What holds it back | It treats rolling the expiring December futures as equal to delivery, and leaves January's tighter cover bands in the workbook, unmentioned to the committee. | It treats rolling December 2026 futures as equal to delivery, though the next contracts deliver after the 2027 surrender dates. | It presents rolling the expiring December futures as equal to delivery, though the next contracts deliver after the 2027 surrender dates. |
| Why this grade | The numbers are right, follow the company's standard and tie to a live, well-labelled workbook. The commentary explains the breach, its cause and what to buy. The loose wording on rolling futures is a small flaw. | The figures hold up, the layout matches October, and the commentary says what moved, why, and what to buy. The workbook is live and traceable. The one slip, on rolling futures, is minor. | The numbers follow the company's standard and match a live, checkable workbook. The report leads with the one breach, explains its cause and recommends a sized fix. The only confirmed slip is a loose remark about rolling contracts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main values, risk and stress figures from the source files and they matched. The limit breach is clear. The loose "or rolled" wording on December contracts is common shorthand, and the message asks for that plan to be confirmed.
- **10 minutes** (counts). The figures hold up when recalculated and the report matches its workbook. One sentence offers the committee a choice that could leave the company without permits at its 2027 deadlines, and the first contracts expire December 14.
  - Correct the December expiries paragraph: the contracts must be delivered or replaced with allowances arriving before the autumn 2027 deadlines, because rolling to December 2027 arrives too late. (10 minutes)
- **10 minutes**. I recalculated the main values, risk and stress figures and they match exactly. But one sentence tells the committee that rolling expiring contracts keeps cover, when the usual roll would deliver allowances after they are due.
  - Correct the December expiries paragraph: rolling to December 2027 misses the 2027 surrender deadlines, so say take delivery or buy replacement allowances that arrive earlier. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says the 153 expiring December 2026 futures lots can be delivered or rolled to keep cover. Rolling to December 2027 would bring allowances after the September and November 2027 surrender deadlines, so they need delivery or another earlier purchase. *(reasoning or advice)*

The verdict: The valuation, cover, risk and stress figures are correct, match the workbook, and the one cover breach is clearly explained with a sound fix. The advice on expiring futures wrongly treats rolling them as equal to delivery, though rolled contracts would deliver too late.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Every valuation, cover, VaR and stress figure I recomputed matched, and the workbook traces each number quoted in the report, including those in the commentary. | The risk figures are right, tie to a formula-driven workbook, and explain why Washington 2027 cover fell out of band and what to buy. | Correct valuation, VaR and cover figures tie to a live-formula workbook, and the one cover breach leads with its cause and a sized fix. |
| What holds it back | It tells the committee that expiring December futures can be rolled to keep cover, but December 2027 contracts deliver after the 2027 surrender deadlines. | It says expiring December 2026 futures can be rolled to keep cover, but December 2027 contracts deliver after the 2027 surrender deadlines. | It tells the committee expiring December 2026 futures can be rolled, though December 2027 contracts deliver after the 2027 surrender deadlines. |
| Why this grade | The numbers are right, the one breach is explained with a sized fix, and the workbook makes checking easy. The rolling advice is wrong but is one phrase, and the message asks for the plan to be confirmed. | My independent rerun matched its value-at-risk figures exactly. The breach is explained with a sized fix, and the workbook is easy to check. The wrong "or rolled" option needs a one-line correction before the committee sees it. | The numbers hold up, the report matches last month's format, and the problem is explained with a sensible remedy. The rolling advice is wrong, but it is one line and the sender asked for that plan to be confirmed. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report offers 2 lots of Dec-27 EUA as the way to clear the VaR Warning. It does not say that 1 lot is enough, so the trade shown is twice the minimum. For WA-EY27 the report gives both the minimum and the reason for going above it; here it does neither.
  - Dropped: The \$571k figure is correct and the trade is labelled optional. The workbook shows the one-lot result, \$587k. Showing two lots is a sizing choice.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the valuation of all 43 positions and 6 obligations from inputs/ in separate code. Total value \$12,941k, unrealized gain \$2,003k and obligations \$(41,840)k all match the report and workbook.
- Recomputed net to cover from Rev 4, option deltas and all six cover ratios. All match, including WA-EY27 at 37.2%, 1,170 allowances short, 2 lots.
- Re-ran the 500-scenario full revaluation. One-day and ten-day VaR, expected shortfall and diversification match by program and in total (net ten-day \$606.8k). Sampled scenario rows match to the cent.
- Re-ran stress tests S1 to S5. All hedge book, obligation and net figures match.
- Recomputed option value, delta, gamma and vega by program. All match.
- Re-ran the what-if VaR figures: without November purchases \$692k, Rev 3 volumes \$585k, 3 WCA lots \$603k, 3 WCA plus 2 EUA lots \$571k. All match.
- Checked the 5.4% WCA breach point, the \$386k Rev 4 effect, the \$831k net cost, the \$7.5m delivery cash, November price moves and expiry dates. All are correct.
- Compared the October columns with the October PDF. All match.
- Recalculated the workbook in LibreOffice. No cell values changed and there are no error cells. Report tables tie to the workbook sheets.
- Viewed both report pages. They are two pages, legible, with the same sections as October, and the chart VaR line sits at the right place.
- Compared the December roll advice with contract last trading days and surrender dates. Found a problem (see mistakes).

Inspector 2:

- Rebuilt the full valuation in Python from inputs/ (inventory, futures, forwards, Black-76 options, obligations): all section 2 and section 3 figures match the report and workbook.
- Rebuilt Rev 4 net to cover from emissions less free allocation: 432,300 / 147,000 / 96,400 / 42,000 / 67,000 / 70,000, all match. The WA-EY27 shortfall of 1,170 allowances (2 lots) is right.
- Reran the 500-scenario full revaluation: all 500 rows by program match the workbook within \$0.001. VaR, expected shortfall and diversification match the report, with net 10-day at \$606.8k.
- Re-ran S1 to S5: hedge, obligation and net figures all match. S5 net loss is \$2,155k, 71.8% of the limit.
- Re-ran the what-ifs: Rev 3 volumes \$584.6k, without November purchases \$691.7k, plus 3 WCA lots \$602.6k, plus 3 WCA and 2 EUA lots \$571.4k. All match the text.
- Checked the WA-EY27 sensitivity: with 2 lots added, cover falls back below 40% at a WCA fall of between 5.4% and 5.6%, consistent with the stated 5.4%.
- Checked the commentary figures: price moves, the 91.95 EUA high, the 5.8% one-day fall, the \$1,391k obligation rise, the \$386k Rev 4 effect, the \$831k difference, 153 lots and \$7.5m cash. All correct.
- Checked option delta, gamma and vega, limit statuses and the October comparison columns against the standard and the October report: all match.
- Checked workbook market data, price history and formulas: inputs are transcribed correctly, there are no error cells, and Report tables ties to the PDF.
- Checked the January look-ahead in the message (37, 18 and 23 lots short of 80%): correct.
- Viewed both report pages: two pages, same sections as October, chart and tables legible, VaR line in the right place.
- Compared the December roll advice with contract last trading days and surrender dates: rolling to Dec-27 does not deliver in time.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Book value at 30-Nov-2026 is \$12,941k: CCA incl. offsets \$6,959k, WCA \$3,540k, EUA \$2,442k (inventory \$11,741k, futures \$472k, OTC forwards \$434k, options \$294k). Positions marked under TRS-CR-014 section 3, EUR at 1.1735.
   - The work **agrees**
2. Unrealized gain is \$2,003k against \$1,443k in October, up \$560k: CCA \$641k, WCA \$906k (down \$250k as Dec-26 WCA fell from 69.90 to 67.35), EUA \$456k. November trades (INV-0171, F-22197, F-22188) contribute about -\$29k.
   - The work **agrees**
3. Cover ratios on Rev 4 obligations: CA-CP4 97.3%, CA-EY27 55.1%, WA-CP1 84.0%, WA-EY27 37.2%, EU-EY26 89.6%, EU-EY27 48.6%. Five of six are in band.
   - The work **agrees**
4. WA-EY27 is outside its 40%-80% band. Cover is 15,630 (9,000 futures plus 6,630 option delta) against 42,000. It needs about 1,170 more allowances, or 2 Dec-27 WCA lots, which would take it to about 42%. The main cause is the Rev 4 increase from 36,500 to 42,000 (recovery boiler rebuild at Kelso); the WCA price fall also trimmed option delta.
   - The work **agrees**
5. Net 95% VaR is \$192k one-day (25th largest of 500 losses, \$191,881) and \$607k ten-day, 80.9% of the \$750k limit, so status is Warning. Net ten-day by program: CCA \$178k, WCA \$282k, EUA \$402k. October total was \$618k.
   - The work **agrees**
6. Hedge book one-day VaR is \$540k (\$1,709k ten-day), obligations one-day \$779k, and net one-day expected shortfall \$252k.
   - The work **agrees**
7. Net stress results: S1 -\$926k, S2 +\$883k, S3 -\$1,295k, S4 +\$2,379k, S5 -\$2,155k. The worst is S5, 71.8% of the \$3,000k limit, status Within.
   - The work **agrees**
8. Option sensitivities: CCA delta 32,685, gamma 4,564, vega \$1,982; WCA delta 6,630, gamma 213, vega \$4,141; EUA delta 3,990, gamma 49, vega \$916 (vega per vol point). Sold lots do not exceed bought lots in any product (CCA 40 v 60, WCA 0 v 15, EUA 20 v 20).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
