# Clear seven tickets on the garage report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16134

> **O\*NET task:** Provide technical support for existing reports, dashboards, or other tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Diagnose and repair faults users reported in a parking company's weekly revenue workbook, then write the cause, fix and reply for each support ticket. |
|:---|:---|
| Employer (invented) | Corlears Parking Corporation, New York, NY |
| To hand over | Repaired Excel report workbook and completed support ticket log |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **25 minutes**, so 94% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 17 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Vargas <rvargas@corlearsparking.com>  
> **To:** Otis Herrera <oherrera@corlearsparking.com>  
> **Date:** Tuesday, January 20, 2026, 12:06 PM  
> **Subject:** Open tickets on the Weekly Garage Flash
>
> Otis,
>
> Jacob started his leave Thursday and left seven open tickets on the Weekly Garage Flash. Please take all seven today.
>
> Attached:
>
> - Weekly_Garage_Flash_v3.4.xlsx, the current file. I loaded last week's data this morning, so it runs through Sunday, January 18.
> - BI_Support_Log_2026-01-20.xlsx. The seven are on the Open tab. The Closed tab has the older ones.
> - Jason Palmer's PARCS summary, which goes with BI-1192.
> - Astrid's net revenue by garage from the GL, through 1/18. The Flash should agree to it.
>
> I need two files back:
>
> 1. The repaired Flash, saved as Weekly_Garage_Flash_v3.5.xlsx and set to week ending 1/18/2026. Keep the layout people are used to, on one landscape page. Every week in the dropdown that we have data for should come out right, not just this one. The fixes also have to hold when I paste in next Monday's load, so please repair the formulas and leave the PARCS rows as they were loaded. Add a line to the version list on Read_Me.
>
> 2. The support log with Status, Cause, Fix, Reply to requester and Closed filled in for all seven. Write each reply the way you want the person to read it. I'll send them straight from the log. If a ticket turns out not to be a fault in the report, leave the report alone and explain the number to them.
>
> The Flash goes to Charles and Beverly for the operations meeting tomorrow at 10, so I need both by end of day.
>
> Thanks,  
> Ruth
>
> Ruth Vargas  
> Director, Business Intelligence  
> Corlears Parking Corporation

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI-1192\_G106\_PARCS\_weekly\_summary\_WE\_2026-01-11.pdf](inputs/BI-1192_G106_PARCS_weekly_summary_WE_2026-01-11.pdf) · PDF, 3 KB
- [BI\_Support\_Log\_2026-01-20.xlsx](inputs/BI_Support_Log_2026-01-20.xlsx) · Excel workbook, 11 KB
- [RevAcct\_Net\_Revenue\_by\_Garage\_thru\_2026-01-18.xlsx](inputs/RevAcct_Net_Revenue_by_Garage_thru_2026-01-18.xlsx) · Excel workbook, 31 KB
- [Weekly\_Garage\_Flash\_v3.4.xlsx](inputs/Weekly_Garage_Flash_v3.4.xlsx) · Excel workbook, 659 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BI\_Support\_Log\_2026-01-20.xlsx](output/BI_Support_Log_2026-01-20.xlsx) · Excel workbook, 14 KB
- [Weekly\_Garage\_Flash\_v3.5.xlsx](output/Weekly_Garage_Flash_v3.5.xlsx) · Excel workbook, 742 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ruth,
>
> The repaired Flash (v3.5, set to week ending 1/18/2026) and the support log are ready. Six of the seven tickets were report faults and are fixed. Jason's wasn't.
>
> **Week ending 1/18:** company net revenue is \$855,356, up 0.1% on the prior week and 9.0% on last year. v3.4 would have shown \$748,579, down 4.6% on last year. The Flash agrees to Astrid's file to the penny, by garage, for all 19 weeks in it. I also checked all 55 loaded weeks against the PARCS rows.
>
> | Ticket | Cause |
> |---|---|
> | BI-1186 Charles | Dec 29–31 was filed under January 2025 |
> | BI-1188 Nicole | LaneLogic puts extra spaces after the garage code, so the Flash skipped G110 and G112 |
> | BI-1189 Gerald | Jackson Ave never got a row on the Flash |
> | BI-1191 Beverly | Spaces always used the 2023 capacity |
> | BI-1192 Jason | Not a fault: the \$6,346 is parking tax |
> | BI-1194 Astrid | The first three faults above, split out by week in her reply |
> | BI-1195 Beverly | Chart dates were typed by hand; they now follow the week picked |
>
> **Before you send the replies**
> - **Charles:** the December pages were low too, by \$11,050 to \$117,023 a week. I ask him to replace any that went to the lender.
> - **Beverly:** E 96th St had the same capacity problem in reverse. It has shown 15 to 17 points too empty since September; last week was 80%, not 64%. She sets rates off that column.
> - **Jason:** his page for week ending 1/4 really was short, \$25,615 instead of \$47,949. I say so because he mentioned his bonus. I don't know whether the bonus plan uses net revenue or receipts, so I told him to ask whoever runs it.
>
> **Next Monday's load**
> - Paste columns A to I as usual, then fill three formula columns down, J to L. Column L is new.
> - A red note appears beside the date if the page doesn't match the rows loaded. I added that check. I tested it with three made-up weeks, including one where the fill-down was skipped.
> - v3.4 would have stopped reading new rows around late May. That limit is gone.
>
> **Please check**
> - I tested in LibreOffice, not Excel. Please open v3.5 in Excel and change the week once before it goes out.
> - All seven tickets are stamped closed 1/20/2026 at 5:00 PM and are still on the Open tab. Change the time if you send them later.
> - Other reports that read the LaneLogic file, possibly Over/Short, could have the same extra-space problem. I haven't seen them.
>
> Otis
>
> Files are in output/:
> - Weekly_Garage_Flash_v3.5.xlsx
> - BI_Support_Log_2026-01-20.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 1 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The report matches the ledger to the penny, earlier weeks come out right, and all seven replies are clear and accurate where it counts. The two small wording slips concern an already corrected figure and a blank-year label.
- **Nothing** (the middle answer). The repaired report matches the accounting ledger, the loaded data is untouched, and the fixes will hold for future weeks. All seven replies are clear and can be sent. The two small wording gaps change no figure or decision.
- **Nothing**. The repaired report matches the accounting ledger, works for the other weeks tried, and prints on one page. All seven replies are clear and their main figures check out. The two wording slips change no result or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In the log's cause note (BI-1186) and reply to the accounting manager (BI-1194), explain that \$335,650.89 was wrongly added and \$227,021.18 wrongly dropped, netting to \$108,629.71.
- **15 minutes** (counts). In the log's BI-1186 cause and BI-1194 reply, state that \$335,650.89 of December 2025 was added and \$227,021.18 for December 30–31, 2024 dropped out, netting \$108,629.71.
- **15 minutes**. In the log's BI-1186 cause and BI-1194 reply, explain that \$335,650.89 was wrongly added and \$227,021.18 for December 30–31, 2024 wrongly dropped, netting to \$108,629.71.

**Confirmed mistakes**

Mistakes that matter:

1. The log blames the \$108,629.71 overstatement for week ending 1/5/2025 only on added December 2025 days (\$335,650.89). The same fault had also dropped December 30 and 31, 2024 (\$227,021.18), so the accounting manager cannot reconcile the two figures. *(reasoning or advice)*

Slips that would do no harm:

1. The reply about the new Jackson Ave garage says its prior-year column shows "n/a". On the page the prior-year dollar column shows 0; only the percentage change column shows "n/a". *(wording)*

The verdict: The repaired report is right for every week tested and matches the ledger to the cent, and the replies are clear and accurate. One explanation to the accounting manager, about the first week of January 2025, gives only half the cause.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every fault is repaired at its source, and the report now matches the ledger without touching the loaded data. | It repairs the root causes by formula, agrees with the ledger every week, and gives each requester a direct, figure-backed reply ready to send. | Every fault is fixed at its root in the formulas, the totals match the ledger, and an on-page warning catches future bad loads. |
| What holds it back | The accounting manager's reply only half explains the early January 2025 overstatement, so she cannot reconcile that one figure from the log. | The note on the first week of January 2025 gives only half the cause, so the accounting manager cannot rebuild that one difference. | The accounting manager's reply only half explains the \$108,629.71 January 2025 overstatement, leaving out the December 2024 days that had dropped out. |
| Why this grade | All seven tickets are resolved, totals agree to the ledger, and replies are ready to send. It also warns about understated December lender pages and a second garage with wrong capacity. The one incomplete explanation is a side point. | All seven tickets are correctly resolved, the report matches the ledger, the loaded data is untouched, and a new check warns of bad loads. The flaws are one incomplete side explanation and one loosely worded phrase. | All seven tickets are correctly resolved, the loaded data is untouched, and the report ties to the ledger. Replies are ready to send and warn people about other affected weeks. One side explanation is incomplete, but its figures are right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The repaired report matches the accounting ledger, handles every loaded week and fits one page. All seven replies give correct figures. The gaps are small wording omissions that would not change what any recipient does.
- **Nothing** (the middle answer). The repaired report matches the ledger, and the weeks I re-ran came out right. All seven replies give correct figures and advice. The gaps are in side explanations and would not change what any reader does.
- **Nothing**. The repaired report matches the loaded data and accounting's totals, fits one page, and will cope with next week's load. All seven replies give correct figures; the gaps are small points of explanation that change nobody's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **17 minutes**
  - Rewrite Astrid's note: \$335,650.89 of December 2025 was wrongly added, \$227,021.18 from December 30-31, 2024 was missing, net \$108,629.71 too high; match the logged cause. (10 minutes)
  - Tell the finance chief both January pages also left out Jackson Ave, Fulton & Cliff and Water St, giving the \$87,276 and \$107,683 shares beside the missing days' \$335,651. (7 minutes)
- **25 minutes** (counts)
  - Rewrite Astrid's reply and the logged cause: \$335,650.89 of December 2025 days wrongly added, less \$227,021.18 of December 30-31, 2024 wrongly left out, gives \$108,629.71. (15 minutes)
  - Reword Charles's reply to say both January pages also left out Jackson Ave, Fulton & Cliff and Water St, giving \$87,276 for 1/4 and \$107,683 for 1/11. (10 minutes)
- **25 minutes**
  - Rewrite Astrid's explanation: \$335,650.89 of December 2025 wrongly added, less \$227,021.18 of December 30-31, 2024 left out, equals \$108,629.71; match the log's cause notes. (15 minutes)
  - Tell the finance chief both January pages also left out Jackson Ave, Fulton & Cliff and Water St, giving \$87,276 and \$107,683 beside the missing days' \$335,651. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Astrid is told the week ending 1/5/2025 was \$108,629.71 too high because December 2025 days were added. Those days total \$335,650.89. The week was also missing \$227,021.18 from December 30-31, 2024, which is never mentioned, so her figures won't reconcile. *(reasoning or advice)*
2. The finance chief's reply blames the bad January pages only on three missing days. Both pages also left out three garages: \$87,276 of the 1/4 shortfall and all \$107,683 of the 1/11 shortfall. The reply links those garages only to December. *(reasoning or advice)*

Slips that would do no harm:

1. Gerald is told Jackson Ave's prior-year column shows "n/a". On the page the prior-year dollar column shows 0, and only the percentage change beside it shows "n/a". *(wording)*

The verdict: The repaired report is sound: every loaded week checked matches the source data and ledger, and all seven tickets are answered with correct figures. Two replies, to the finance chief and to revenue accounting, give only part of the cause and need a short addition before sending.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every loaded week now comes out right through repaired formulas, matches the ledger to the penny, and warns if a future load goes wrong. | Every fault is repaired in the formulas, the page ties to the ledger to the penny, and the loaded data is left untouched. | All the report faults are fixed at the formula level, so every loaded week matches the ledger and future loads are checked automatically. |
| What holds it back | The replies to the finance chief and the accountant give correct totals but only part of the explanation for the January errors. | Two replies, to the finance chief and the accounting manager, explain part of the error incompletely, so a careful reader may come back with questions. | The finance chief's and accounting manager's replies give correct totals but only part of the cause, which could prompt follow-up questions. |
| Why this grade | The report is properly repaired, keeps its layout and should survive next week's load. All seven replies are clear, specific and nearly ready to send. Two explanations are incomplete, but the corrected figures people will use are right. | The report is right for this week and past weeks, should hold for future loads, and now warns of bad loads. Replies are plain and mostly exact. The gaps are in explanation, not in the corrected figures. | The report is right for every week, keeps its layout and can go to tomorrow's meeting. It also caught a second garage with wrong capacity. Two replies explain causes incompletely, but their corrected figures are sound. |

<details>
<summary>1 report that did not hold when checked</summary>

- The reply treats Jackson Ave as the only thing missing from his Brooklyn & Queens subtotal and lists \$13,532 for W/E 1/4. It does not say that his other four garages were also missing Dec 29 to 31 on that page, or that the old W/E 1/4 page should be replaced. Charles and Jason were told about the missing days. Gerald was not.
  - Dropped: The figures check out, but Gerald asked only for Jackson Ave to be added. The reply makes no false claim about his old 1/4 subtotal.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Net revenue by garage rebuilt from the PARCS rows agrees to Astrid's GL file for all 19 weeks, to the penny.
- PARCS\_Data columns A to I are identical in v3.4 and v3.5 across all 8,904 rows.
- Recalculated v3.5 in LibreOffice for 13 dropdown weeks, including 1/5/2025, 1/4/2026 and 1/18/2026. Revenue, tickets and average peak cars by garage matched the PARCS rows every time.
- Capacity switches correctly: G117 to 168 from W/E 9/14, G109 to 186 from W/E 11/23, and G104 to 180 in a simulated W/E 2/8.
- Pasted three simulated future weeks with the fill-down done. The Flash and Trend came out right with no warning.
- Pasted a simulated week with the fill-down skipped, and again with only column L skipped. The red load-check note appeared both times.
- The Flash prints on one landscape page. The chart runs 10/26 to 1/18 and follows the week picked.
- Recomputed the figures in the seven replies (weekly amounts, percentages, occupancy ranges, G106 tax split, v3.4 'showed' values). All the arithmetic agrees.
- In the support log only Status changed among the cells that were already filled. All seven tickets have Cause, Fix, Reply and Closed filled in.

Inspector 2:

- PARCS rows: all 8,904 rows, columns A to I, are identical between v3.4 and v3.5. No duplicates. Formulas in J to L are consistent on every row.
- GL tie-out: I rebuilt net revenue by garage and week from the PARCS rows. It matches Astrid's file for all 19 weeks to the penny.
- Recalculated v3.5 in LibreOffice for W/E 1/5/2025, 3/23/2025, 9/14/2025, 1/4/2026 and 1/18/2026. Every garage row matched my own totals.
- Future load: I added three simulated weeks and picked W/E 2/8/2026. Totals, the capacity switch at G104 (180) and the chart dates all worked.
- Capacity: G109 changes to 186 and G117 to 168 on the right weeks. The occupancy figures in Beverly's reply check out.
- BI-1192: the PDF's daily receipts and tickets match the loaded rows. Tax of \$6,345.52, net of \$34,533.48, and \$25,615 against \$47,949 for W/E 1/4 are all correct.
- BI-1194: the component split for all six weeks recomputes exactly.
- Reply figures for Charles, Nicole and Gerald (revenue, tickets, percentages) recompute correctly.
- Layout: the Flash prints on one landscape page, the chart shows 13 weekly bars ending 1/18, and the log text is not cut off.
- v3.4 recalculated for W/E 1/5/2025: the total is \$865,709.10, but Dec 30 to 31, 2024 (\$227,021.18) is missing from it. The log never mentions this.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Repaired Flash, W/E 1/18/2026: company total net revenue \$855,356 (v3.4 shows \$748,579), prior week \$854,208 (+0.1%), prior year \$784,860 (+9.0%), 18,147 transient tickets, \$34.30 net per ticket, 4,334 spaces, about 72% peak occupancy. Every garage and the total agree to the GL file to the cent.
   - The work **agrees**
2. BI-1186: week key joins calendar YEAR to ISO WEEKNUM, so Dec 29-31, 2025 gets key 2025-01 rather than 2026-01. W/E 1/4/2026 counts only Jan 1-4, and its prior-year week (W/E 1/5/2025) wrongly adds Dec 29-31, 2025 and loses Dec 30-31, 2024. Keying on week-ending date fixes it. W/E 1/4: \$821,257 (was \$398,331), -8.8% vs prior week \$900,785, +8.5% vs prior year \$757,079. W/E 1/11: \$854,208 (was \$746,524), +4.0% vs prior week, +8.0% vs prior year \$790,599.
   - The work **agrees**
3. BI-1188: LaneLogic rows carry garage codes with trailing spaces ('G110 '), so SUMIFS finds nothing for G110 and G112 from 12/15/2025. Match on a trimmed code. W/E 1/18: G110 \$42,031, G112 \$48,905. W/E 12/21: \$48,618 and \$55,021.
   - The work **agrees**
4. BI-1189: G124 is in Garage\_List and Capacity but has no Flash row, the location lookup range stops one row short (row 26), and its codes are padded too. With the row added, W/E 1/18 G124 is \$15,841 (624 tickets, 58% occupancy, prior year n/a) and Brooklyn & Queens subtotal \$114,670 (was \$98,829).
   - The work **agrees**
5. BI-1191: VLOOKUP returns the first Capacity row for a garage, not the one in effect. G109 should use 186 spaces from 11/17/2025, not 124: W/E 1/11 is 80%, not 119% (W/E 1/18 79%, not 118%). G117 has the same problem the other way: 168 from 9/8/2025, not 210, so W/E 1/18 is 80%, not 64% (W/E 1/11 77%). G104's cut to 180 must not apply until 2/2/2026.
   - The work **agrees**
6. BI-1192: not a fault. PARCS receipts of \$40,879.00 include 18.375% parking tax; the Flash is net. Tax is \$6,345.52, net \$34,533.48. Monthly parkers add \$8,761.06, for a G106 total of \$43,294.54 for W/E 1/11.
   - The work **agrees**
7. BI-1194: gaps are the sum of the other faults. 12/7 \$11,050 and 12/14 \$12,190 are G124 only. 12/21 \$117,023 = G124 13,384 + G110 48,618 + G112 55,021. 12/28 \$91,843 = 13,624 + 36,263 + 41,956. 1/4 \$422,927 = 13,532 + 34,150 + 39,595 + 335,651 for Dec 29-31 at the other 21 garages. 1/11 \$107,683 = 15,231 + 43,248 + 49,204. Trend agreed in December because it sums all rows by week without matching garage codes.
   - The work **agrees**
8. BI-1195: the 13 week endings on Trend are typed dates ending 12/28/2025. Tying them to the selected week makes the chart roll; for W/E 1/18/2026 it runs 10/26/2025 to 1/18/2026, ending \$821,257, \$854,208, \$855,356.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
