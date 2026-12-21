# Reconcile the crew payroll before submission

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › everyday assignment for O\*NET task 2518

> **O\*NET task:** Review time sheets, work charts, wage computation, and other information to detect and reconcile payroll discrepancies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a piano mover's keyed crew payroll against time sheets, slips and the dispatch log, then list every discrepancy, the corrected gross pay and the entries to fix. |
|:---|:---|
| Employer (invented) | Precita Piano Moving & Storage, San Francisco, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Silva <heather@precitapiano.com>  
> **To:** Linh Perez <linh@precitapiano.com>  
> **Date:** Tuesday, December 8, 2026, 8:12 AM  
> **Subject:** Crew payroll needs your eyes before I submit
>
> Hi Linh,
>
> Welcome back! We missed you, and I have a fresh respect for what you do every other Monday. I keyed the crew and shop hours into Halyard myself last night and ran the gross preview. Nothing is submitted yet. I was tired and I don't trust it, so would you please check it against the paper before anyone gets paid from it?
>
> Please go through every day for all seven people: time sheets and slips against the dispatch log, then against what I keyed, then the pay on the preview. I'd like one Excel workbook back with:
>
> 1. The discrepancies, one by one: who, which day, what I keyed, what it should be, what shows it, and the dollar effect.
> 2. A reconciliation for each person by pay code, preview against corrected hours and gross, tying to the preview total and to a new total.
> 3. The corrections to key, in batch-line order, so I can sit down and type them straight in. Use the line numbers from the batch export and mark each one change, add or delete. Put any change to someone's pay rate there too.
>
> Gross only. Halyard does the taxes when I submit.
>
> Attached are the time sheets, the dispatch log, the office slips, my batch export, Halyard's preview and our How We Pay sheet.
>
> Halyard's cutoff is 2:00 tomorrow afternoon for Friday's checks, so if I could have it by end of today I'd be so grateful. There's a box of pears from my sister on your desk. Please take some home.
>
> Thank you, truly,  
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [dispatch\_log\_2026-11-23\_to\_2026-12-06.xlsx](inputs/dispatch_log_2026-11-23_to_2026-12-06.xlsx) · Excel workbook, 11 KB
- [halyard\_gross\_preview\_2026-25.pdf](inputs/halyard_gross_preview_2026-25.pdf) · PDF, 8 KB
- [halyard\_time\_entry\_batch\_2026-25.csv](inputs/halyard_time_entry_batch_2026-25.csv) · CSV table, 5 KB
- [how\_we\_pay.docx](inputs/how_we_pay.docx) · Word document, 37 KB
- [office\_slips\_pp25.pdf](inputs/office_slips_pp25.pdf) · PDF, 20 KB
- [time\_sheets\_2026-11-23\_to\_2026-12-06.pdf](inputs/time_sheets_2026-11-23_to_2026-12-06.pdf) · PDF, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [payroll\_check\_2026-25.xlsx](output/payroll_check_2026-25.xlsx) · Excel workbook, 49 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Heather,
>
> Please don't submit the batch as it stands. I checked every day for all seven people and found 16 discrepancies. Corrected gross is **\$20,168.73**, against \$20,322.29 on the preview, so \$153.56 less. Everyone's pay changes:
>
> | | Preview | Corrected | Change | Why |
> |---|---|---|---|---|
> | David | 3,495.84 | 3,546.74 | +50.90 | 11/24 overtime keyed as regular |
> | Emeka | 3,546.08 | 3,422.00 | −124.08 | Thanksgiving counted toward 40 hours; one double-time hour missed on 12/3 |
> | Billy | 2,762.25 | 2,634.62 | −127.63 | Chidi's Saturday keyed to him; short on 12/2; stair pay missing 11/24 |
> | Donald | 3,554.89 | 3,569.49 | +14.60 | 11/25 is 7 hours per his slip; late-meal premium and one flight missing 12/1 |
> | Chidi | 2,291.90 | 2,621.70 | +329.80 | Raise not entered; Saturday and a missed-meal premium not keyed |
> | Gary | 2,623.83 | 2,536.68 | −87.15 | Thanksgiving counted toward 40 hours; 7:40 keyed as 7.40; one flight missing 12/1 |
> | Monique | 2,047.50 | 1,837.50 | −210.00 | 11/27 keyed twice |
>
> The "Corrections to key" sheet has Chidi's rate change first, then 18 batch entries in line order: 9 changes, 6 adds and 3 deletes. After you key them, rerun the preview. It should show \$20,168.73, and the sheet lists the other totals to check. I also added two backup sheets, one showing what the new preview should say week by week and one showing every day I checked.
>
> **Two things to watch before 2:00 tomorrow:**
>
> 1. **When did Billy leave on Wednesday 12/2?** His sheet says 4:30, but the truck he was on got back at 6:15. I paid him to 6:15, as How We Pay says, and he needs to initial the corrected sheet. David, on the same truck, wrote 6:30. If Billy also stayed until 6:30, key line 50 as 2.50 instead of 2.25, which adds \$11.01 to his gross and to the total.
> 2. **Chidi's raise to \$28.50 must start 11/30.** His week ending 11/29 should still show \$1,114.50. If it shows \$1,173.75, Halyard applied the raise to both weeks, so please fix the effective date before you submit.
>
> Thank you for the pears!
>
> The workbook is `output/payroll_check_2026-25.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the time sheets, slips and dispatch log against the workbook. All 16 errors are real, the totals tie to the preview, and the list of corrections is complete and ready to type in.
- **Nothing** (counts). All 16 errors match the time sheets, dispatch log and slips. The totals tie to the preview and to the new gross of \$20,168.73, and the corrections list can be typed straight in.
- **Nothing**. The 16 errors it lists match the time sheets, slips, truck log and pay rules. Totals tie to the preview and to a new total, and the correction list can be typed straight in.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly finds all 16 payroll errors, proves each from the paper records, and ties the old total of \$20,322.29 to a corrected \$20,168.73. The list of corrections is complete, in order and ready to type in; nothing wrong was found.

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
| What it does best | Finds all 16 keying, rate and premium errors, proves each from the paper, and ties them to the cent from old total to new. | It finds all 16 errors, cites the paper that proves each, and ties them to the cent to a new total of \$20,168.73. | It finds all 16 keying, overtime, stair pay, meal and rate errors, with evidence for each, and ties exactly to both gross totals. |
| What holds it back | The discrepancy list is text-heavy, and the two extra checking sheets are dense and tiny when printed. | The extra week-by-week and day-by-day sheets make it dense, and the open question about Billy's leaving time sits below the main table. | Gary's clock-out an hour after the truck returned is noted only in the day-by-day sheet, not raised as a question for Heather. |
| Why this grade | Every error I could trace in the records is caught and priced correctly, including easily missed late-meal and overtime top-up effects. Heather can type the corrections straight in and check the new preview against expected totals. | Every pay error, including subtle ones such as a late meal and a mid-period raise, is caught, priced and turned into a ready-to-type list. Totals tie exactly. Most clerks would miss an item or a tie-out. | Every error was caught and priced correctly, including subtle overtime and late-meal rules. Heather can key the list straight in and check the new preview against expected figures. Most experienced clerks would miss something or explain less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every correction matches the time sheets, dispatch log, slips and pay rules, and the totals tie to the cent. The typing list is in order and ready to key, with the one open question clearly flagged.
- **Nothing** (counts). Every day, rate and pay figure agrees with the time sheets, dispatch log and slips. The corrections are ready to type in, totals tie, and the one open question about Billy's leaving time is clearly flagged.
- **Nothing**. The corrected hours, pay and totals agree with the time sheets, dispatch log, slips and pay rules. The corrections list can be typed straight in, and the one open question about Billy already follows the written policy.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook finds every keying, overtime, stair-pay, meal and pay-rate error, and its corrected total of \$20,168.73 is right. The corrections are in line order, ready to type in, and the one open question is clearly flagged. Nothing in it is wrong.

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
| What it does best | It finds all 16 pay errors, including subtle overtime, stair and meal premium ones, and ties them to the cent to a new total. | It finds every keying, overtime, stair, meal and rate error, and turns them into a line-by-line keying list that ties to the new total. | It finds every keying and pay-rule error, including subtle overtime, meal and stair-pay ones, and turns them into a correction list ready to type. |
| What holds it back | The discrepancy and day-by-day sheets are dense, with small print and long explanations for a tired owner to read. | The discrepancy and day-by-day sheets are dense, with very small print on the page. | The discrepancy table is dense, with small text and top-up calculations that a tired owner may find slow to follow. |
| Why this grade | Every error is found, proved from the paper records and priced correctly. The owner gets a tick-off list to type from, totals to check afterwards, and warnings about Billy's leaving time and Chidi's raise date. | All 16 errors are caught, priced to the cent and tied to both totals. Heather can type the fixes straight in and check the result. Most clerks would miss a subtle item or leave a total slightly off. | All 16 errors are found, evidenced and priced to the cent, and the totals tie. The corrections can be keyed line by line, with checks afterwards. Most clerks would miss something or leave the top-up effects vague. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every day for all seven people from the time sheets, slips and dispatch log: all hours, overtime, double time, stair pay and meal premiums match the workbook.
- Recalculated corrected gross by person and week, including the stair-pay top-up and meal-premium rates: every person's total matches, and the total is \$20,168.73, down \$153.56 from the preview.
- Compared all 112 batch lines with the corrected days: the same 16 discrepancies result, with none missed and none false.
- Checked the pay, top-up and total effect of the discrepancies: they add to -154.34, +0.78 and -153.56, and the sequential split holds.
- Checked the corrections sheet against the batch export: line numbers, codes, amounts and job refs are right, with 9 changes, 6 adds, 3 deletes, 115 resulting lines and Chidi's rate change first.
- Checked the pay-code reconciliation against the PDF preview: it ties to \$20,322.29 and to the new total, and the by-code hours and dollars are right.
- Tested the message's side figures: Billy leaving at 6:30 adds \$11.01, and Chidi's week 1 is \$1,114.50 at the old rate or \$1,173.75 at the new one. Both are right.
- Traced the workbook formulas: the weekly sheet sums from the day sheet, the reconciliation sums from the weekly sheet, and the tie-out checks work.
- Viewed the rendered sheets and the original time sheet pages: nothing is cut off or overlapping, and the transcribed times match.

Inspector 2:

- Read all seven time sheets, the slips, the dispatch log and How We Pay, and worked out hours, overtime, double time, stair pay and meal premiums for each day. They match the 16 discrepancies, with none missed and none false.
- Rebuilt the preview from the batch export with the How We Pay rules: every week gross and the \$20,322.29 total match Halyard's PDF.
- Applied the 18 keyed corrections and Chidi's rate change to the batch in code: result is 115 lines and \$20,168.73, with every person's gross matching the workbook.
- Checked each change and delete line against the export: line number, employee, date, day, code, hours and amount all agree. The order is correct, with 9 changes, 6 adds and 3 deletes.
- Recalculated the pay and top-up effects of the discrepancies by hand, including the order-dependent ones for Billy, Chidi and Gary. They add up to -\$153.56.
- Checked the by-person and by-code reconciliation: it ties to preview page 3 and to the new total, and the control totals (471.92 REG, 32.67 OT, 2 DT, \$516 STR, \$21.59 RRT, 3 MP) are right.
- Compared the Day by day rows with the sheets and log for times, truck-back, flights and jobs: no transcription errors found.
- Traced the formulas from Day by day to Expected new preview to Reconciliation: ranges, week windows, regular-rate and meal premium logic are sound.
- Checked the message: the per-person table, Billy's \$11.01 alternative for a 6:30 finish, and Chidi's \$1,114.50 and \$1,173.75 week 1 figures are all correct.
- Viewed page images for the discrepancies, reconciliation, corrections, preview and day sheets: no cut-off or overlapping content that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Totals: preview gross \$20,322.29; corrected gross \$20,168.73; net change -\$153.56 (7 hourly employees, biweekly period 11/23-12/6/2026).
   - The work **agrees**
2. Corrected gross by person (preview -> correct, change): Larson 3,495.84 -> 3,546.74 (+50.90); Carpenter 3,546.08 -> 3,422.00 (-124.08); Pruitt 2,762.25 -> 2,634.62 (-127.63); Martin 3,554.89 -> 3,569.49 (+14.60); Andrews 2,291.90 -> 2,621.70 (+329.80); Hudson 2,623.83 -> 2,536.68 (-87.15); Schultz 2,047.50 -> 1,837.50 (-210.00).
   - The work **agrees**
3. Hours and overtime errors: Larson 11/24 10.5 h keyed all REG, should be 8 REG + 2.5 OT (line 3); Carpenter and Hudson Sat 11/28 keyed OT because Thanksgiving hours were counted toward 40, should be 8.00 REG each (lines 27, 95, 96); Carpenter 12/3 13-hour day keyed 5 OT, should be 4 OT + 1 DT (line 35).
   - The work **agrees**
4. Time sheet, slip and log errors: Pruitt 12/2 sheet says out 4:30 but truck T1 was back 6:15, so 10.25 h = 8 REG + 2.25 OT, not 0.50 OT (line 50); Martin 11/25 missed-time slip gives out 3:00, so 7.00 h not 8.00 (line 58); Hudson 11/25 7:40 keyed as 7.40, should be 7.67 (line 92).
   - The work **agrees**
5. Wrong person and duplicate: Sat 12/5 job 6161, 5.50 OT, was Andrews (time sheet and log), keyed to Pruitt (line 55); Schultz 11/27 5.00 REG keyed twice (lines 107 and 112), delete one.
   - The work **agrees**
6. Stair pay: job 6145 on 12/1 is 1 + 2 = 3 flights = \$36 each for Martin and Hudson, keyed \$24 (lines 66, 100); Pruitt was on job 6122 on 11/24 (3 flights, \$36) and it was not keyed.
   - The work **agrees**
7. Missing meal premiums (1.00 MP each): Andrews 12/1, no lunch on a 9.5 h day, \$29.27; Martin 12/1, in at 7:00 and meal at 12:30, after the fifth hour, \$37.17. Carpenter's 11/27 MP is already keyed correctly.
   - The work **agrees**
8. Rate: Andrews goes to \$28.50 effective 11/30/2026 per signed slip; the preview uses \$27.00 for both weeks. Week 1 stays at \$27.00. Corrected week 2 is 40 REG, 7.00 OT, \$36 stair pay, \$2.68 top-up, \$29.27 MP = \$1,507.20.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
