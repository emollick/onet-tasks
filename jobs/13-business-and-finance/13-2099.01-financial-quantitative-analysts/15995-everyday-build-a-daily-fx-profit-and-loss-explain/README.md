# Build a daily FX profit and loss explain workbook

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15995

> **O\*NET task:** Research or develop analytical tools to address issues such as portfolio construction or optimization, performance measurement, attribution, profit and loss measurement, or pricing models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a live-formula Excel workbook that splits a currency hedging book's daily profit and loss into its causes, run for one week in July 2026. |
|:---|:---|
| Employer (invented) | Larimer Global Payments, Inc., Denver, CO |
| To hand over | Excel workbook (live formulas, no macros) |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty Gordon, Quantitative Analytics  
> **To:** Tariq Snyder  
> **Date:** Tuesday, July 21, 2026, 8:42 AM  
> **Subject:** FW: Daily P&L explain for the FX book
>
> Tariq,
>
> This one is yours. Build to Opal's method note as it stands; it has been approved. Send me one Excel workbook by end of day Thursday, July 23, and I'll pass it to Beverly. The files are attached.
>
> Betty
>
> ---
>
> **From:** Beverly Vega, Product Control  
> **To:** Betty Gordon  
> **Cc:** Lauren Yang, Adam Garrett  
> **Date:** Monday, July 20, 2026, 4:15 PM  
> **Subject:** Daily P&L explain for the FX book
>
> Betty,
>
> Our daily sheet for the Business FX book shows what we made or lost by currency pair, but not why. I need a workbook that splits each day's P&L into the buckets in Market Risk's note.
>
> Please have it done for July 13 through 17, with:
>
> - the daily report for each of the five days, and a total for the week
> - the trade-by-trade figures behind it
> - reported P&L that ties to Lauren's sheet for that week
> - a short comment on the front page for anything over tolerance
>
> Wednesday's USDMXN is the one I keep being asked about. Adam's desk puts the \$67,212 gain down to spot. I'd like to see how much of it was.
>
> Lauren's team will run this every morning from Monday, July 27. They will paste in the new Halyard exports and market closes, in the same layouts as these files, and pick the date. They have Excel but not Python, and macros are blocked, so please keep the formulas live.
>
> Thanks,  
> Beverly
>
> **Attachments**
>
> - `fx_trades_asof_20260717.csv`: Halyard trade export
> - `fx_mtm_history_20260710_20260717.csv`: Halyard MTM and cash by trade
> - `fx_market_closes_20260710_20260717.xlsx`: market closes
> - `daily_pnl_wk_20260713.xlsx`: Lauren's sheet
> - `MRN-FX-07_pnl_explain_method_v1.1.docx`: Market Risk's method note

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MRN-FX-07\_pnl\_explain\_method\_v1.1.docx](inputs/MRN-FX-07_pnl_explain_method_v1.1.docx) · Word document, 38 KB
- [daily\_pnl\_wk\_20260713.xlsx](inputs/daily_pnl_wk_20260713.xlsx) · Excel workbook, 7 KB
- [fx\_market\_closes\_20260710\_20260717.xlsx](inputs/fx_market_closes_20260710_20260717.xlsx) · Excel workbook, 26 KB
- [fx\_mtm\_history\_20260710\_20260717.csv](inputs/fx_mtm_history_20260710_20260717.csv) · CSV table, 14 KB
- [fx\_trades\_asof\_20260717.csv](inputs/fx_trades_asof_20260717.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FX\_PnL\_Explain.xlsx](output/FX_PnL_Explain.xlsx) · Excel workbook, 1.7 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Betty,
>
> The P&L explain workbook for Beverly is ready. It covers July 13 to 17, built to Opal's note as it stands. Reported P&L ties to Lauren's sheet to the cent for every pair and day.
>
> **Wednesday's USDMXN**
>
> Adam is mostly right about spot, but the \$67,212 itself is about \$9,062 too high.
>
> | Bucket | USD |
> |---|---|
> | Spot (delta 62,280, gamma -3,022) | 59,258 |
> | New deal (BFX-044533) | 6,891 |
> | Time and rates | 1,063 |
> | Vol | -9,062 |
> | **Explained** | **58,150** |
> | Unexplained | 9,062 |
> | **Reported** | **67,212** |
>
> - **Spot share:** spot made 88% of the reported gain.
> - **Likely cause of the gap:** Halyard's closing values for the five USDMXN options match ours to the cent if we use Tuesday's vols. It looks as if Wednesday's vols never reached Halyard.
> - **Thursday:** the \$9,062 loss came through a day late. Thursday's USDMXN shows \$11,821 reported against \$20,882 explained.
>
> Those two days are the only items over the \$5,000 tolerance, and both have comments on the front page. They net to zero over the week, so the weekly unexplained looks clean; I added a count of flagged days beside it.
>
> **Before it goes to Beverly**
>
> - **Vol cause:** please have someone ask the Halyard team whether the July 15 USDMXN vols loaded. I inferred the cause from the numbers, and the comment says it still needs confirming.
> - **Excel test:** I recalculated the workbook in LibreOffice, not Excel. Lauren's team should do one trial paste in Excel before July 27.
>
> **For Lauren's team**
>
> - **Daily run:** the steps are on the Run_Steps tab. There are no macros, and all the formulas are live.
> - **File history:** the MTM and market files must go back to the last close before the week starts, or the week total will be incomplete.
> - **Capacity:** it holds 200 trades (this export has 51) and has two spare slots for new pairs.
>
> **Testing:** every trade figure agrees within two cents with a separate calculation I ran outside the workbook. That held for this week and for a made-up later week with a holiday, a new pair and 134 trades.
>
> **Where the note is silent:** I made two small assumptions, for trades dealt and closed on the same day and for dates beyond one year. Neither affects this week. Both are on Run_Steps if Opal wants to check them.
>
> Tariq
>
> Files are in /work/output:
> - FX_PnL_Explain.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every day's profit ties to Lauren's sheet and is split as the approved note requires. Wednesday's peso question is answered with a cause and named trades. The unlocked setup sheet is a minor slip that changes no figure.
- **Nothing** (counts). The workbook follows the approved method, matches Lauren's sheet every day, and answers the Wednesday question: spot made 88% of the gain, and reported profit was \$9,062 too high. One unlocked settings sheet changes no figure.
- **Nothing**. Daily figures match Product Control's sheet to the cent, Wednesday's peso gain is clearly explained, and the workbook recalculated correctly when I moved the data to later dates. The unlocked setup sheet changes no figure.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The instructions say sheets with formulas are protected, but the Setup sheet is not. Its formulas set the week's closing dates and opening closes, so a user could overwrite one by accident. No delivered figure is affected; protect those cells or name the exception. *(fact or figure)*

The verdict: The workbook ties to the weekly sheet, follows the approved method, and shows spot made about 88% of Wednesday's peso gain, with \$9,062 overstated by stale volatilities. It also recalculates correctly on later dates. The only fault is a harmless misstatement about sheet protection.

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
| What it does best | It reprices every trade with live formulas, ties to the penny, and traces Wednesday's gap to five options valued on stale volatilities. | It explains every day to within cents and traces Wednesday's \$9,062 gap to five options that Halyard valued on Tuesday's volatilities. | It matches Halyard to within cents, ties to Lauren's sheet every day, and traces Wednesday's USDMXN gap to stale vols on five named options. |
| What holds it back | The Setup sheet holds live date formulas but is unprotected, contrary to the instructions, so a user could overwrite one by accident. | The Setup sheet holds live date formulas but is unprotected, contrary to its own instructions, so a user could overwrite one. | The answer on how much of Wednesday's gain was spot sits inside a comment cell, and the Setup sheet's formulas are left unprotected. |
| Why this grade | Everything requested is there and the figures tie. It answers the Wednesday question with a number, finds that reported profit was overstated by \$9,062, and gives the team a checked, macro-free daily tool. | All five days tie to the existing sheet, the spot question gets a clear answer (88%), and the cause of the gap is found. Live formulas and 20 checks make it safe to run daily. Only a trivial slip remains. | Every daily total ties, the approved method is followed, and the disputed gain is explained with its likely cause. Live formulas, run steps and twenty checks suit a team without macros. Only a trivial protection slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The daily splits match the reported figures, the Wednesday question is answered clearly, and both large gaps are explained. Changing the date recalculates properly, and the morning team has clear steps and checks. It can go to Beverly now.
- **Nothing** (counts). The workbook ties to the official daily figures, follows the approved method, and recalculates when the date changes. It answers the Wednesday question clearly, comments on both flagged days, and gives the team simple steps for running it.
- **Nothing**. The daily and weekly splits follow the approved method, match Product Control's sheet to the cent, and answer the Wednesday question with a sensible cause. Formulas are live, with clear daily steps and checks. Remaining uncertainties are openly stated.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook splits each day's profit correctly, ties to the weekly sheet, and still works when the dates move to a later week. It shows spot made 88% of Wednesday's gain, which was overstated by about \$9,062. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers the Wednesday USDMXN question exactly and traces the \$9,062 gap to stale volatility data on five named options. | It explains every day to within cents and traces Wednesday's \$9,062 gap to five options that Halyard appears to have valued on Tuesday's vols. | Splits every day's profit correctly with live formulas, and traces Wednesday's \$9,062 gap to five options that match Halyard on the previous day's vols. |
| What holds it back | It was recalculated only in LibreOffice, and the large, dense formula sheets will be hard for Lauren's team to maintain. | It was recalculated only in LibreOffice, so Lauren's team still needs a trial paste in Excel before going live. | It was recalculated only in LibreOffice, so the team must still do a trial paste in Excel before going live. |
| Why this grade | Every daily figure ties to the control sheet, the method note is followed, and formulas stay live without macros. It finds the real cause of the odd day and adds checks and run steps most professionals would skip. | Figures tie exactly to the existing sheet, the Wednesday question gets a direct answer with a likely cause, and the macro-free workbook has live formulas, run steps and paste checks most professionals would not have built. | Every total ties to the control sheet, and the Wednesday question gets a clear, evidenced answer. The workbook can be rerun daily without macros, with paste steps and twenty checks. Most professionals would deliver less testing and fewer safeguards. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the MRN-FX-07 valuation and explain steps in Python from inputs/ only. All 218 trade-day rows and every bucket match the Mon to Fri tabs, with a largest difference of \$0.013.
- Pair, day and week totals match my rebuild to within a few cents of rounding.
- Reported P&L ties to Lauren's sheet to the cent for all 5 pairs on all 5 days.
- Wednesday USDMXN checks: delta 62,280, gamma -3,022, new deal 6,891, time and rates 1,063, vol -9,062, explained 58,150, unexplained 9,062. Spot share is 88%. All correct.
- Stale-vol diagnosis: Halyard's July 15 MTMs for the five USDMXN options equal my values on July 14 vols to the cent, and July 16 reverses it. The 1M vols quoted (10.02% and 12.27%) are right.
- Tolerance flags: only USDMXN on July 15 and July 16 exceed \$5,000. Both have front-page comments naming the trades and the likely cause.
- Pasted Trades, MTM and market tabs match the input files cell for cell.
- Formulas on the five day tabs are consistent across all 200 rows and between days. There are no error values. The input cells are unlocked, and row formatting is allowed under protection.
- Recalculated in LibreOffice with a made-up week of July 27: 150 trades, a new pair, a missing holiday close, same-day deals, close-outs, settlements and expiries. All 444 trade-days match my model within half a cent.
- Mid-week run with data only to July 15 and the comment removed: the report, partial week total, flag, 'comment needed' prompt and checks all behave correctly.
- Page images reviewed (Report, Week, Trade\_View, Comments, Checks, Run\_Steps and the Monday tab): report columns follow the note's order, and no text is cut off on the front page.
- Not tested in desktop Excel. The message says the same and asks for a trial paste before July 27.

Inspector 2:

- I built the note's method separately in Python. All trade-level buckets (218 trade-days, 1,962 figures) agree with the day tabs to within 2 cents.
- The figures for each pair, each day and the week agree with my own build. Wednesday USDMXN: reported 67,212, spot delta 62,280, gamma -3,022, new deal 6,891, vol -9,062, unexplained 9,062.
- Reported P&L ties to Lauren's sheet at 0.00 for every pair and day.
- I repriced the five USDMXN options at the July 15 close on July 14 vols. All five match Halyard's MTMs to the cent, so the stated likely cause is supported.
- The message and front-page comments check out: 88% spot share, 1M vol up from 10.02% to 12.27%, and Thursday's 11,821 reported against 20,882 explained.
- The pasted Trades, MTM and five market tabs are identical to the input files.
- With the report date changed to July 15 and the workbook recalculated in LibreOffice, the daily report, flags and comments follow the date.
- I moved the data to the week of July 27, cut it off at Wednesday and left out the Product Control sheet. The figures were right, it showed 3 of 5 days, and it asked for the missing comment.
- I added a trade dealt and closed the same day and one beyond one year, and removed one day's closes. The trades were treated as documented and the checks fired.
- The formulas use only long-standing Excel functions, with no macros or external links. The drop-downs, tolerance flag and column order match the note.
- I viewed the front page, week total and Trade\_View pages. They are readable, with no clipped comments or overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Reported P&L ties to the weekly sheet (change in MTM plus cash): Mon 7/13 27,188.45; Tue 7/14 -39,954.76; Wed 7/15 63,562.00; Thu 7/16 29,179.53; Fri 7/17 -28,680.27; week 51,294.95.
   - The work **agrees**
2. Week total by bucket, from stepwise revaluation in the method note's order: new and closed deals 13,046; time 2,302; spot delta 49,552; spot gamma -4,565; rates 1,405; vol -10,445; explained 51,295; unexplained about 0.
   - The work **agrees**
3. Wednesday 7/15 USDMXN, reported 67,212: new deal 6,891 (BFX-044533); time 64; spot delta 62,280; spot gamma -3,022; rates 998; vol -9,062; explained 58,150; unexplained +9,062. Spot in total is about 59,258, or 88% of the reported gain.
   - The work **agrees**
4. Only two pair-days exceed the \$5,000 tolerance: USDMXN on Wed 7/15 (+9,062) and on Thu 7/16 (-9,062). All other pair-days are unexplained by less than \$1.
   - The work **agrees**
5. Cause of the flags: on Wed 7/15 Halyard marked the five live USDMXN options (BFX-042083, 043340, 043344, 044028, 044127) on the 7/14 vols. The unexplained on each trade equals its vol bucket with the sign reversed, and it reverses on Thursday. The reported Wednesday gain was overstated by about 9,062 and Thursday's understated by the same amount.
   - The work **agrees**
6. Thursday 7/16 USDMXN, reported 11,821: new deal 388 (BFX-044552); time -1,017; spot delta 22,904; spot gamma -241; rates 570; vol -1,722; explained 20,882; unexplained -9,062.
   - The work **agrees**
7. New and closed deals by day: Mon 5,907 (BFX-044490); Tue -1,800 (BFX-044510); Wed 6,891 (BFX-044533); Thu 2,233 (close-out BFX-043498 1,844 plus new option BFX-044552 388); Fri -186 (both legs of COLLAR-0301).
   - The work **agrees**
8. Week by pair, reported: EURUSD -1,947.76; GBPUSD 757.59; USDCAD 721.31; USDMXN 48,550.73; USDJPY 3,213.08. The tool's valuation matches Halyard to about a cent on every trade and close except the 7/15 USDMXN options.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
