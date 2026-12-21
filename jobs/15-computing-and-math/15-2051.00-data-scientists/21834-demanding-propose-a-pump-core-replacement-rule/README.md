# Propose a pump core replacement rule

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21834

> **O\*NET task:** Propose solutions in engineering, the sciences, and other fields using mathematical theories and techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use eleven years of maintenance records to work out when a sewer authority should replace its grinder pump cores, with what, and at what cost. |
|:---|:---|
| Employer (invented) | Sixmile Utility Services, Erie, PA (contract operator for Orchard Bluff Joint Sewer Authority) |
| To hand over | Word memo of up to four pages, Excel station schedule, and the analysis script |
| Time a person needs from scratch | **56 hours** (three estimates: 56, 56, 60) |
| Left for a person after the AI | **85 minutes**, so 97.5% of a person's time is saved (three judges: 65 minutes, 85 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Williams, Sixmile Utility Services <pwilliams@sixmileutility.com>  
> **Sent:** Monday, August 10, 2026, 8:12 AM  
> **Subject:** FW: Pump core rule for the October meeting
>
> This one is yours. Earl needs it from us by Friday, August 28.
>
> Please send me three things:
>
> 1. A memo in Word, four pages at most, addressed to Lorraine Bowman and the board. They are not engineers, and they will vote from it.
> 2. An Excel workbook with one row per station: run hours on the core that is in it now, whether that core is new or rebuilt, and the year or years we should change it between 2027 and 2031, if any. Add a year-by-year table of planned changes, expected unplanned changes and cost.
> 3. The script you used, Python or R, so we can run it again next summer.
>
> Everything we have is in the folder. Bruce wrote up what is in the records. Start with that.
>
> Peggy
>
> ---
>
> **From:** Earl Garza, Orchard Bluff Joint Sewer Authority <egarza@orchardbluffjsa.org>  
> **Sent:** Friday, August 7, 2026, 3:40 PM  
> **To:** Peggy Williams  
> **Subject:** Pump core rule for the October meeting
>
> Peggy,
>
> The board passed Resolution 2026-11 last month. It is attached, with the Walcott quote, the billing rates and the claims letter from the Trust.
>
> We have been changing every core at ten years since 2021, and we still get as many calls as before. I need your office to work out from the records what we should do instead, and put numbers to it:
>
> - When should a core be changed before it fails, if at all? Should it go by age or by something else?
> - When we change one, should a new core go in or a rebuilt one? Russell at Walcott says rebuilt is as good at half the price.
> - Which stations get done in which year, 2027 through 2031?
> - How many cores should we have on the shelf for call-outs? We try to keep about six.
> - What will it cost each year, compared with carrying on the way we are?
>
> Lorraine will ask whether the limits in the resolution can be met. Give her a straight answer, and if one has to move, tell her which one you would move and by how much.
>
> Use 2026 dollars throughout.
>
> Earl Garza  
> Manager

Files that came with it ([all of them as text](inputs-as-text.md)):

- [backup\_claims\_letter.pdf](inputs/backup_claims_letter.pdf) · PDF, 5 KB
- [bench\_log.xlsx](inputs/bench_log.xlsx) · Excel workbook, 37 KB
- [core\_quote\_WQ-26418.pdf](inputs/core_quote_WQ-26418.pdf) · PDF, 3 KB
- [meter\_reads.csv](inputs/meter_reads.csv) · CSV table, 134 KB
- [opening\_register\_2015-07-01.csv](inputs/opening_register_2015-07-01.csv) · CSV table, 14 KB
- [rates\_2026.xlsx](inputs/rates_2026.xlsx) · Excel workbook, 5 KB
- [records\_notes.docx](inputs/records_notes.docx) · Word document, 37 KB
- [resolution\_2026-11.pdf](inputs/resolution_2026-11.pdf) · PDF, 4 KB
- [sites.csv](inputs/sites.csv) · CSV table, 23 KB
- [work\_orders.csv](inputs/work_orders.csv) · CSV table, 257 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [pump\_core\_memo.docx](output/pump_core_memo.docx) · Word document, 186 KB
- [pump\_core\_plan.py](output/pump_core_plan.py) · Python code, 54 KB
- [pump\_core\_plan.xlsx](output/pump_core_plan.xlsx) · Excel workbook, 93 KB

pump\_core\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="pump_core_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="pump_core_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Peggy,
>
> I've done the board memo (four pages), the Excel workbook and the Python script. Read the first item under "Before this goes to Earl" first, because it can't wait for October.
>
> **What the memo tells the board**
> - **When to change a core:** go by run hours, not age. Change a core that has never been rebuilt in the year it would pass 1,500 hours, highest first. The bench found nothing wrong with any of the 136 cores pulled under the ten-year rule.
> - **New or rebuilt:** buy new. About half of rebuilt cores fail within 500 run hours, against about 1 in 80 new ones. Rebuilt would cost more per run hour even if Walcott gave them away.
> - **Which stations:** 24 are listed for each year. Some will fail before their turn, so the later years budget for fewer.
> - **Shelf:** about 20 cores, not six, coming down to about 13 by 2030.
> - **The limits:** crew and shelf can be met. Unplanned changes and spending cannot, whatever rule the board picks. I would move the unplanned limit from 35 to 60. Spending also has to rise, to \$350,000 in 2027, \$290,000 in 2028 and \$250,000 after that.
>
> | Expected | 2027 | 2028 | 2029 | 2030 | 2031 | Five years |
> |---|---|---|---|---|---|---|
> | Recommended cost, \$000 | 285 | 233 | 202 | 198 | 181 | 1,098 |
> | Carrying on, \$000 | 284 | 279 | 264 | 259 | 267 | 1,354 |
> | Unplanned, recommended | 64 | 54 | 49 | 47 | 45 | 258 |
> | Unplanned, carrying on | 77 | 78 | 77 | 76 | 75 | 383 |
>
> **Before this goes to Earl**
> 1. **The shelf may run out this fall.** There are 13 cores on it and 8 at Walcott. An October order would not arrive until December 25, and there are about two chances in three they run out first. The memo suggests Earl stop this year's remaining ten-year changes now and get 12 cores approved in early September. Please check that nothing is already on order; the folder shows nothing.
> 2. **The memo mentions our own night practice.** After hours our crews change the core on about half of jammed pumps; in daytime they clear 93% without a change. Fixing that gets closer to 35 than any change rule, but Lorraine will likely ask about it. I left the savings out of the plan.
> 3. **Work order numbers have gaps.** About 420 numbers are missing. No core changes seem to be, because every core traces through. Bruce should be able to say what they were.
>
> **My assumptions**
> - Each station keeps running at its present hours.
> - A good core that goes back on the shelf is not charged twice. If the board counts it twice, add about \$34,000 a year.
> - The \$12,000 for a second man to take amps is my estimate.
>
> To run it next summer, update the settings at the top of the script. It takes about ten minutes.
>
> Files are in output/:
> - pump_core_memo.docx
> - pump_core_plan.xlsx
> - pump_core_plan.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The analysis is sound, checks out against past records and answers nearly everything. But the Board would vote on a muddled emergency purchase and an incomplete savings comparison, and next summer's rerun would quietly go wrong.
  - Move the urgent 12-core September purchase to page one, say it needs a special meeting or exception, and cut October's order to about 17 if it is approved. (20 minutes)
  - Tell the Board that simply fitting new cores on failure costs \$1,124,000, so most of the saving comes from dropping rebuilt cores, and say why planned changes are still worthwhile. (15 minutes)
  - Make the script recognise planned changes made under the new run-hour rule, so next summer's run does not count them as failures, then test it. (30 minutes)
- **85 minutes** (counts). The analysis, station list and costs are sound and answer the questions. But the Board would vote without one key comparison, the urgent purchase clashes with its own rules, and the script would misread next year's records.
  - Put the urgent 12-core September purchase on page one, say it needs a special meeting or exception, and cut October's expected order to about 17 if it is approved. (20 minutes)
  - Tell the Board that simply fitting new cores on failure costs about \$1,124,000, that most of the saving comes from dropping rebuilt cores, and what planned changes add. (20 minutes)
  - Make the script recognise planned run-hour changes, count those already done this year, and warn about unknown job codes, then test it, so next summer's results are right. (40 minutes)
  - Reword the page-one claim that older cores failed no more often, because the chart beside it shows otherwise in two groups; cite the statistical test instead. (5 minutes)
- **1 hour 45 minutes**. The analysis, yearly costs and station list are sound and usable. But the Board isn't shown how little planned changes save, the urgent purchase conflicts with its own meeting rule, and next summer's script run would miscount silently.
  - Tell the Board that simply fitting new cores on failure costs \$1,124,000 over five years, so planned changes save only about \$26,000, and say why they are still worth doing. (25 minutes)
  - Put the urgent September request for 12 cores on page one, say it needs a special meeting or exception, and show October then needs about 17, not 29. (20 minutes)
  - Make the script recognise planned changes logged under the new run-hour rule, warn about unknown codes, include the current year's remaining changes, and test it. (50 minutes)
  - Correct the sentence saying the chart shows older cores failing no more often, since two of its three groups show otherwise, and cite the statistical test instead. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The manager asked whether cores should be changed before failure at all. The memo never says that simply fitting new cores on failure costs \$1,124,000 over five years, against \$1,098,000 for the plan. Most of the advertised \$256,000 saving comes from dropping rebuilt cores. *(missing)*
2. The script recognises planned changes only by the old ten-year and amps codes. Next summer, run-hour changes logged under a new code would count as failures, making new cores look shorter-lived. It gives no warning, and it also skips the current year's planned changes. *(does not work)*
3. The memo asks the Board to approve 12 cores in early September. The Board's resolution allows core purchases only at the January, April, July and October meetings. The memo should say a special meeting or exception is needed, and put this urgent request on page one. *(reasoning or advice)*
4. Page one tells the Board to expect to buy about 29 cores in October. Page four asks for 12 of those in September. If that happens, October needs only about 17; buying 29 would be about \$22,600 too much. *(fact or figure)*
5. The memo says older cores failed no more often than younger ones with the same run hours, and cites a chart. In two of the chart's three groups the older cores failed more often. The conclusion holds through a separate statistical test the memo does not mention. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says good cores that are pulled go back on the shelf. The plan's figures actually retire good new cores with 1,000 hours or more. Only a workbook note says so, so the Board and crew are not told the rule. *(missing)*
2. The memo says the supplier's quotation covers up to 60 cores a year. The quotation only says there is no quantity discount up to 60. Needing about 72 is a reason to ask for a lower price, which the memo misses. *(fact or figure)*
3. The script does not draw the memo's two charts. It also does not output several quoted figures, such as the \$100,000 to \$410,000 saving range. Nobody is told these were worked out separately, so they cannot be regenerated next summer. *(missing)*

The verdict: The analysis is sound and answers the limits question plainly: go by run hours, buy new cores, hold more stock. But the memo hides how little the hour rule itself saves, its core-buying requests conflict, and the script will misread next year's records.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every core's true run hours through the records and turns them into a clear, costed, checked rule with straight answers on the limits. | It traces every core's true run hours through tangled records and turns them into a costed, tested rule with straight answers on all four limits. | It rebuilds every core's true run hours and turns them into a tested, costed rule with straight answers on all four limits. |
| What holds it back | The memo hides that simply fitting new cores on failure costs nearly the same, and its urgent September purchase conflicts with the Board's own buying rule. | The memo never tells the Board that simply fitting new cores on failure costs nearly the same as the plan, and it buries the urgent September order. | The memo never tells the Board that simply waiting for failure with new cores costs nearly the same, so planned changes look more valuable than they are. |
| Why this grade | Every question gets a sound, numbered answer from messy records, and the main advice holds. The memo needs a few added sentences and the script a fix before next summer, but most professionals would deliver less. | All the manager's questions get usable answers, backed by careful records work, a live workbook and a script that runs. The purchase timing and a missing comparison need fixing, but most professionals would leave bigger errors. | It answers every question with sound, checked numbers and a usable station list. The missing wait-for-failure comparison, the September purchase problem and the script's code gap need fixing, but the main advice still holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the script on inputs/: finished in 9 min 4 s, and every cell matched the submitted workbook (0 differences).
- Checked core histories, meter stitching across panel changes, and failure counts: 470 in place (206 rebuilt), 136 ten-year pulls all found good on the bench, 113 rebuilt and 23 new replacements, 25 and 0 failed. The memo is right on all of these.
- Recalculated job costs from the rates sheet, the quote and the claims letter (4-hour vac minimum, man-hours not doubled, \$10,000 share): \$182 planned, \$2,256 worn call-out, \$2,307 good-core call-out. They match.
- Refitted the failure curves and cost per 1,000 hours: new \$2,617, rebuilt \$3,903, average life 1,583 and 824 hours, no age effect. They match the memo.
- Re-simulated the plan, carrying on, and no planned changes: the year table, the \$100,000 to \$410,000 saving range, the 19-in-20 spending limits and the nine-in-ten chance for 60 unplanned all hold.
- Checked the meeting, order and delivery dates, the shelf table, and the fall stock-out chances (68%, and about 29% with 12 extra cores): they hold.
- Relabelled past planned changes with a new closing code to imitate next summer's rerun: the script counted them as worn-out cores.
- Compared the memo's asks with Resolution 2026-11 and the Walcott quote: found problems with the September purchase, the 29-core figure and the '60 a year' wording.
- Looked at all four memo pages and sample workbook pages: readable, within the four-page limit, stations listed for each year.

Inspector 2:

- Rebuilt every core's run hours independently from the opening register, meter reads and work orders. All 470 stations matched the Stations sheet within 0.5 hour. Serial numbers matched, as did 206 rebuilt and 264 new.
- Ran the script's full analysis with 1,000 simulations. It reproduced the workbook's yearly planned, unplanned and cost figures: \$1,098K against \$1,354K.
- Checked job costs against the rate sheet, quote and claims letter: man-hours, 4-hour vacuum truck minimum, \$10,000 share, and 44 of 50 claims on core changes. All correct.
- Checked the records claims: 136 ten-year pulls all found good, 113 rebuilt with 25 failed, median 693 hours, 100 of 168 rebuilt failures are assembly faults and all came before 350 hours, night clearing 52% against 93% by day. All correct.
- Checked figures in the memo that the script does not print: savings range \$104K to \$413K, 90% chance of staying within 60 in all three years, about 3 in 10 with a September order, and about 29 cores to buy. All reproduced.
- Checked board meeting, order and delivery dates against the resolution and the 10-week lead time. Correct.
- Compared the recommended plan with the workbook's own 'no planned changes' option, run by run. The average saving is only about \$27K over five years, and the plan is cheaper in 65% of runs.
- Tested the script for next summer's use by giving 60 past planned changes a new closing code. It counted all 60 as worn-out failures and gave no warning.
- Moved DATA\_END to July 31, 2027. The script then scheduled no planned changes for 2027.
- Looked at all four memo pages and the first Stations sheet page image. The memo is within four pages and readable. The age chart does not match the sentence that cites it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the input files, with 2026 prices. DATA: 647 unplanned core changes from July 2015 to July 2026: 430 true core failures (262 new, 168 rebuilt), 126 jams, 91 no fault found. 56 AMPS pulls, 50 of them failing. 136 ten-year pulls, all sound, with median core life of only about 690 run hours; 77% were pulled before the best change point. Of the 136 replacements 113 were rebuilt, and 25 of those have since failed; none of the 23 new ones has. LIFE FITS (Weibull, run hours, delayed entry): new shape 3.54 (95% interval 3.30-3.85), scale 1,758 h (1,705-1,814), mean 1,583 h. Rebuilt shape 0.78 (0.69-0.88), scale 770 h (636-955), mean about 890 h. Wrong routes for comparison: no delayed entry 3.90 and 1,853 h; AMPS pulls as sound 3.73 and 1,849 h; both errors 4.09 and 1,932 h; every swap a failure 1.77 and 1,432 h; reused cores restarted at zero 2.31 and 1,615 h; new and rebuilt pooled 1.16 and 1,407 h; calendar years 1.25 and 12.9 years. Because the first two errors move the change point by only about 60 hours, look for the method as well as the final figure. UNIT COSTS: planned \$2,067. Unplanned extra over the core \$2,273 (labor and dispatch \$543, vacuum truck \$1,228, claims \$502), so \$4,158 with a new core and \$3,233 with a rebuilt one. Claims: cap each loss at \$10,000, add up those on core-change work orders, divide by 647. CHANGE POINT: minimise [unplanned cost x F(T) + planned cost x (1-F(T))] / expected hours to T. Best T is 1,363 h (1,320-1,406) at \$2.21 per run hour. At 1,200 h \$2.24; at 1,500 h \$2.22; new run to failure \$2.63; rebuilt run to failure \$3.63. The fleet runs about 64,000 hours a year. REBUILT CORES IN SERVICE: 206. Expected remaining hours rise with hours survived, so leave them until they fail. Rebuilt cores already paid for are close to break-even if used up on call-outs; either using or scrapping them is acceptable if argued. A refinement worth praise, not required: do not put a cleaned core back in service if it already has about 1,300 hours or more. SCHEDULE: new cores past 1,363 h number about 37 today, 45 at January 1, 2027 and 54 by July 1, 2027. Ranked by yearly failure cost at stake, the leading 24 for 2027 are GP-3043, 3016, 2147, 1059, 3028, 3080, 2076, 2011, 3061, 3096, 3012, 3020, 2083, 3034, 2014, 2148, 1081, 3055, 1172, 3029, 2065, 3009, 2070, 2090. Differences in the lower half are fine. GP-2020 (about 25 h a year, 4-5% yearly risk), GP-3049 and GP-1175 are past or near 1,363 h but can wait. FIVE-YEAR FORECASTS (simulation, 2027 to 2031). Current practice: about 75 unplanned a year, \$261,000-274,000 a year, \$1.35 million in all. New cores, run to failure, no planned changes: unplanned 66, 62, 60, 58, 58; \$238, 221, 214, 204, 202 thousand; \$1.08 million. New cores with the hour rule and 24 a year: about 20-22 planned changes actually done (some scheduled cores fail first); unplanned 59, 52, 47, 44, 43; \$252, 226, 205, 192, 179 thousand; \$1.055 million. The same with jam and no-fault swaps cut by two thirds: unplanned 47, 39, 35, 32, 30; \$224, 196, 177, 166, 152 thousand; \$0.915 million. A forecast that counts all 24 planned changes as done will be slightly higher in cost. One-year scatter is about \$22,000-27,000. LIMITS: with the reduced-swap plan there is about a 1 in 7 chance of staying under \$200,000 in 2027, 6 in 10 in 2028 and better than 85% from 2029. The chance of 35 or fewer unplanned changes is about 58% in 2029 and 81% in 2031; with swap habits unchanged it is about 4% in 2029. Skipping planned changes in 2027 still costs about \$209,000 and leaves about 47 unplanned changes in 2029. Using rebuilt cores to get under the limit raises later costs to \$250,000-270,000. Acceptable recommendations: allow about \$225,000-255,000 in 2027, or a \$1.0 million five-year total, or move the 35 target to 2030 or 2031; any is fine if sized and defended. Bringing back the clamp-meter check is a good extra idea: from 2019 to 2023 it caught 50 failing new cores against 113 that failed unplanned (about 3 in 10), with 6 false alarms. It needs a second man. SHELF: 41 new-core call-outs a year x 23/52 = 18.1, and the Poisson 95% point is 25; at 46 a year it is 28. Counting jam swaps as used up (60 a year) gives 35. Ten weeks only gives 13-14. The level can fall toward 17-20 by 2031.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- New and rebuilt cores behave in opposite ways. Serials ending -R1, -R2 and so on (work\_orders.csv) are rebuilt. New cores wear out; rebuilt cores fail early. Pooled, the two cancel (shape about 1.16) and suggest that planned changes never pay. The supplier's quote says rebuilt is equal to new. A professional splits the classes and compares cost per run hour, not price.
- The closing code PUMP means only that the core was changed. The bench log shows a third of those cores were sound. Joining the two by work order number is needed. The same join shows that most AMPS pulls (planned) were cores about to fail, so treating them as healthy makes new cores look longer-lived.
- Core hours must be assembled. Meters belong to the panel and restart at zero on 21 panel replacements; sound cores go back on the shelf and reappear at other stations under the same serial with hours already on them. Restarting reused cores at zero drops the new-core shape to about 2.3.
- Records start July 1, 2015 but phases 1 and 2 were built in 2004-05 and 2010-11. Early failures are missing, so the surviving cores must enter at the hours they had that day.
- The limits do not fit together. The stock of overdue new cores (about 45 past 1,363 hours at January 1, 2027) exceeds the crew limit of 24 and pushes 2027 over \$200,000. The limit of 35 unplanned changes counts sound-core swaps, about 19-20 a year, which no replacement rule touches. The professional moves the 2027 spending limit and changes the swap habit.
- Cores are ordered only after quarterly meetings (resolution) and take 10 weeks (quote), so the shelf must cover 23 weeks, not 10.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Recommends new cores only, showing rebuilt cores fail early and cost more per run hour | Memo tells the board to stop installing rebuilt cores, on planned jobs and on call-outs, with evidence from the records. Rebuilt cores are analysed separately from new ones and show early failure (Weibull shape below 1, about 0.7-0.9; mean life about 750-1,100 run hours against about 1,500-1,650 for new). Run-to-failure cost per run hour about \$3.60 rebuilt (accept \$2.90-4.50) against about \$2.60 new, or \$2.20 new with timely planned changes. Equivalent evidence is fine: about 101 of 168 rebuilt-core failures came before 200 run hours, and no new-core wear failures did. |
| c2 | 9 | Bases the rule on run hours and shows new cores wear out on that scale | Life is measured in run hours on the core, not years in the ground, and new cores are shown to wear out: Weibull shape about 3.2-3.9 and scale about 1,700-1,820 hours (or an equivalent rising failure rate with mean life about 1,530-1,640 hours). Says why years mislead: stations run from about 20 to over 600 hours a year, and on a calendar scale the wear-out pattern nearly vanishes (shape about 1.25). |
| c3 | 8 | Uses bench findings to decide which removals were real core failures | Joins work orders to the bench log. Does not count as failures the roughly 217 of 647 unplanned swaps (about one third) where the bench found wipes or no fault (about 126 and 91). Does count as wear failures the roughly 50 of 56 AMPS pulls that the bench found failing, or runs it both ways and reports the effect. Ten-year pulls found sound are treated as still-working (censored). |
| c4 | 8 | Run hours follow each core across stations and through panel replacements | Open the station sheet and check these current core hours (July 31, 2026, within about 5%): GP-2076 about 1,950; GP-3012 about 1,890; GP-2094 about 1,415 although installed March 2026; GP-1173 about 1,235 although its meter reads about 900; GP-1068 about 900 although its meter reads under 30. The first three cores were cleaned and reused from other stations; the last two stations had new panels with the meter restarted at zero. At least four of five right. |
| c5 | 6 | Cores already in the ground in July 2015 enter the analysis at the hours they had then | Memo, workbook notes or script shows that cores in the opening register count as under observation only from their run hours on July 1, 2015 (called delayed entry or left truncation), because earlier failures were never recorded. Ignoring it gives a new-core scale of about 1,850 hours or more instead of about 1,758. |
| c6 | 6 | Unit costs of planned and unplanned changes are right and include the 2027 claim share | Planned change with a new core about \$2,067 (accept \$2,030-2,100): \$1,885 core plus about \$182 labor and dispatch. Unplanned about \$4,160 (accept \$4,000-4,350): core, about \$543 labor and dispatch, about \$1,228 vacuum truck at the four-hour minimum, about \$500 backup claims using the Authority's new \$10,000 share averaged over all unplanned core changes. |
| c7 | 9 | Sets a planned-change point near 1,350 run hours, derived from a cost balance | Recommends changing new cores at a stated figure between 1,250 and 1,500 run hours, reached by minimising long-run cost per run hour (age-replacement or renewal-reward calculation, simulation, or equivalent). States or shows that cost is nearly flat around the best point (roughly 1,200-1,500 hours is within about 2%), so a round number is safe. |
| c8 | 6 | Leaves rebuilt cores already in service alone until they fail | States that the roughly 206 stations now holding rebuilt cores are not scheduled for planned change because of their rebuild, and gives the reason: the failure rate falls with hours survived, so one that has lasted is a better risk than it was on day one and replacing it early wastes money. The workbook agrees. |
| c9 | 8 | 2027 list holds 24 stations or fewer, chosen by failure cost at stake, not age | At most 24 in 2027, ranked by chance or cost of failure in the coming year (hours on the core and hours run per year together). At least 8 of these 10 are in 2027: GP-3043, 3016, 2147, 1059, 3028, 3080, 2076, 2011, 3061, 3096. Slow seasonal stations GP-2020, GP-3049 and GP-1175 are not. Very heavy users such as GP-2147 (about 660 hours a year) appear a second time by 2030. |
| c10 | 9 | Says plainly which board limits cannot be met and proposes a sized change | States that the \$200,000 limit cannot be relied on in 2027 even with the best rule, gives an expected 2027 cost (about \$252,000 with swap habits unchanged, about \$224,000 with fewer jam swaps; accept \$205,000-285,000), and proposes a specific change such as a one-year overrun of a stated amount or a five-year total. States that planned changes alone miss the limit of 35 unplanned in 2029 (about 47 expected; accept 40-54). Recognises year-to-year scatter of about \$20,000-30,000 or 5-7 calls. |
| c11 | 7 | Finds that jam and no-fault swaps must be cut to reach the 35 limit | Points out that about 19-20 unplanned core changes a year (last five years) are sound cores pulled for wipes or no fault, that no replacement rule can prevent them, and proposes a practical fix such as clearing on site, checking sensor and power before swapping, or homeowner contact at repeat stations (34 stations account for about 45% of jams; GP-2058 and GP-2047 lead). Shows the effect on the 2029 count: cutting them by about two thirds gives about 35. |
| c12 | 7 | Sizes the shelf for the full time between order decisions plus delivery | Protection period is about 23 weeks: 13 weeks between quarterly approvals plus 10 weeks delivery. Applies a Poisson or similar 95% calculation to expected new-core use on call-outs (about 40-46 a year in 2027), giving about 25-28 cores on hand plus on order (accept 23-30). Clearly says six is far too few, and that planned cores are ordered on top. |
| c13 | 5 | First page gives a lay board the decision, its cost and where savings come from | On page one a non-engineer can find the rule, the new-core decision, the limit to move and the saving against current practice (current about \$270,000 a year and 75 unplanned; accept \$240,000-300,000). Says honestly that most of the saving comes from ending rebuilt cores, and that planned changes by hours add little within five years (about \$10,000-30,000) but cut call-outs. Terms such as Weibull are absent or explained. |

Fatal mistakes:

- Recommends planned changes using rebuilt cores as the main programme. This raises unplanned changes to about 80-98 a year and costs more than today.
- Recommends keeping the ten-year calendar rule, or another rule based only on years in the ground.
- No station-by-station schedule is supplied, or the schedule contradicts the rule in the memo for most stations.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
