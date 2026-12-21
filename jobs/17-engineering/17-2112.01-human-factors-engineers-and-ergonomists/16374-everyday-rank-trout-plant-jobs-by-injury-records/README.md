# Rank trout plant jobs by injury records

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › everyday assignment for O\*NET task 16374

> **O\*NET task:** Review health, safety, accident, or worker compensation records to evaluate safety program effectiveness or to identify jobs with high incidence of injury.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review three years of injury logs, hours and compensation claims for a trout processing plant, and identify the three jobs that should get on-site ergonomics assessments. |
|:---|:---|
| Employer (invented) | Magic Valley Processors Safety Group, Twin Falls, ID |
| To hand over | Excel workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Torres <ltorres@mvprocessorssafety.com>  
> **To:** Chidi Scott <cscott@mvprocessorssafety.com>  
> **Date:** Tuesday, January 13, 2026, 8:12 AM  
> **Subject:** FW: Cedar Draw Trout records, 2023–2025
>
> Chidi,
>
> This one is yours. Cedar Draw gets three on-site ergonomics assessments this year, and the records decide which jobs get them. I want one Excel workbook by end of day Friday, January 16:
>
> 1. **Front sheet.** The ranked jobs, the three that get assessments, and the reason for each in a sentence or two. Bruce hands this to their safety committee, so it has to print on one page and make sense to people who run fillet lines.
> 2. **Job table.** Every job, three years pooled: hours, cases, MSD cases, days, the four rates and incurred cost. Also cases and recordable rate by year.
> 3. **Case register.** Every log line, coded, with its claim number and incurred cost.
> 4. **Claims with no log line.**
> 5. **Tie-out** to the 300As and the loss run. I expect zero differences.
>
> Follow RR-04, attached. Rates to one decimal, as live formulas I can trace back to the register and the hours. Nothing pasted in. Leave out fixes; we haven't seen the jobs yet.
>
> Linda
>
> ---------- Forwarded message ----------  
> **From:** Bruce Gonzalez <bgonzalez@mvprocessorssafety.com>  
> **To:** Linda Torres <ltorres@mvprocessorssafety.com>  
> **Date:** Monday, January 12, 2026, 3:47 PM  
> **Subject:** Cedar Draw Trout records, 2023–2025
>
> Linda,
>
> Lorraine Padilla in their HR sent the 300 logs, the 300As and the hours by pay code, with her list of job titles on the last tab. The loss run is from Sawtooth Mutual, valued December 31. Names are off everything, but the employee numbers match across the log and the loss run.
>
> Their safety committee meets Thursday, January 22. Adam Walker, the plant manager, expects all three to go to the trim lines because "that's where everybody gets hurt." He'll want to see the numbers either way.
>
> Bruce

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CedarDraw\_Hours\_by\_PayCode.xlsx](inputs/CedarDraw_Hours_by_PayCode.xlsx) · Excel workbook, 13 KB
- [CedarDraw\_OSHA300A\_2023-2025.pdf](inputs/CedarDraw_OSHA300A_2023-2025.pdf) · PDF, 7 KB
- [CedarDraw\_OSHA300\_2023-2025.xlsx](inputs/CedarDraw_OSHA300_2023-2025.xlsx) · Excel workbook, 18 KB
- [RR-04\_Records\_Review\_Conventions.docx](inputs/RR-04_Records_Review_Conventions.docx) · Word document, 38 KB
- [SawtoothMutual\_LossRun\_2025-12-31.xlsx](inputs/SawtoothMutual_LossRun_2025-12-31.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CedarDraw\_Records\_Review\_2023-2025.xlsx](output/CedarDraw_Records_Review_2023-2025.xlsx) · Excel workbook, 75 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Linda,
>
> The Cedar Draw workbook is done. The three assessments go to Freezer & palletizing, Pin-bone and Hand trim. Cases, days, hours, claims and total incurred all tie to the 300As and the loss run with zero differences.
>
> | Rank | Job | MSD cases | MSD rate | Severity rate | Incurred cost |
> |---|---|---|---|---|---|
> | 1 | Freezer & palletizing | 7 | 17.9 | 1,335.7 | \$102,842 |
> | 2 | Pin-bone | 6 | 11.8 | 499.4 | \$73,239 |
> | 3 | Hand trim | 11 | 9.2 | 371.6 | \$120,987 |
> | 4 | Packing | 5 | 5.6 | 95.7 | \$21,902 |
>
> **For Adam Walker:** Hand trim does have the most injuries (14 of 77), the most MSDs and the highest cost. It also has the most hours, so its MSD rate is about half that of Freezer & palletizing. It gets one assessment, not three.
>
> **Other measures:** Severity and cost both put the same three jobs on top. By cost, Hand trim would be first.
>
> **Judgment calls**
> - **Lent workers:** Two people were hurt while lent out, so I moved their cases to the job they were doing. Case 24-27 went from Packing to Freezer & palletizing, and 24-13 from Evisceration to Sanitation. Leaving 24-27 in Packing would not change the order.
> - **Receiving & live tanks:** Its MSD rate is 8.3, but on only two cases, so it is listed as too few to rank. One more MSD would have put it second, so expect a question.
> - **Event codes:** Four shoulder and elbow cases could take a different event code. They are MSDs either way, and the register notes say why.
> - **Claims with no log line:** All 23 (\$6,052 in total) read as first aid. That is my reading of short loss descriptions, not clinic notes.
>
> **Before Bruce shares it**
> - Send the committee only the front sheet. The register and claims sheets show employee numbers with diagnoses.
> - Four small jobs on the front sheet have a single case each (Stun & bleed, QA, Production leads and Office). Their cost figure is one person's claim. RR-04 calls for the figures, so I left them in. Hide those four if you would rather not show them.
>
> I added two source sheets at the back, hours and the loss run, so every rate traces within the file. The front-sheet sentences assume the current ranking. If a coding change reorders the jobs, the tie-out sheet flags it and the wording will need an edit.
>
> The file is `output/CedarDraw_Records_Review_2023-2025.xlsx`.
>
> Chidi

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The three jobs are correctly picked under the house rules, every total agrees with the company's and insurer's records, and figures trace back by formula. The reasons run slightly long, but are clear and fit one page.
- **Nothing** (counts). The ranking follows the firm's rules, the figures trace back to the records, and every total agrees with the source documents. The reasons run slightly long, but they are accurate, readable and fit on one page.
- **Nothing**. The job ranking follows the firm's rules, the figures trace back to the records, and every total agrees with the official summaries and the insurer's list. The slightly long reasons are accurate and still fit on one page.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the front sheet, the reasons for the three chosen jobs run to four, three and four sentences. The request asked for a sentence or two each. What they say is accurate and the sheet still fits on one page. *(wording)*

The verdict: The workbook picks the right three jobs, codes every injury correctly, and matches the official summaries and insurer's totals exactly, with formulas that can be traced. The only fault is that the front-sheet reasons run longer than the sentence or two requested.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every rate traces by live formula to the case register and hours, and everything ties to the 300As and loss run with zero differences. | Every rate traces by live formula to the case register and hours, and everything ties to the 300As and loss run with zero differences. | Every case, claim and hour traces by live formula to the source records, and all totals tie to the 300As and loss run with zero differences. |
| What holds it back | The front sheet is dense, and the reasons for the three chosen jobs run longer than the sentence or two requested. | The front sheet is dense, with small print and reasons running three or four sentences where one or two were asked for. | The front sheet is dense, with small type and reasons longer than the sentence or two requested for a shop-floor committee. |
| Why this grade | It picks the right three jobs, handles the tricky records correctly (lent workers, a crossed-out case, agency staff), and proves its totals. The one-page summary is plain enough for plant staff, though slightly wordy. | It picks the right three jobs and handles the traps: lent workers, agency staff, a struck-out case and late-dated claims. It explains its judgment calls and reconciles exactly. The only slip is slightly long reasons on page one. | It picks the right three jobs under the firm's own rules, handles lent workers, agency staff and the struck-out entry correctly, and reconciles exactly. Judgement calls are noted openly. The only fault is slightly wordy reasons. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The ranking follows the firm's rules, every total matches the official records with zero differences, and the front page prints on one sheet in plain words. The small wording faults do not change which jobs are chosen.
- **Nothing** (the middle answer). The three picks follow the firm's rules, every figure traces to the injury log and hours, and all totals match. The front sheet prints on one page. Its loose "by days" wording changes nothing, and hiding rows is optional.
- **Nothing**. The three picks follow the firm's own rules, the rates are live formulas, and everything ties to the source records with zero differences. The front sheet prints on one page. The wording slips change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the message's hiding advice: blank only the four jobs' cost figures and keep their rows visible, because hiding them cuts off the safety committee note alongside.
- **10 minutes** (counts). Move the safety committee note below the job table, confirm it survives hiding the four rows and still prints on one page, and adjust the message's hiding advice to match.
- **12 minutes**. Move the safety committee note to its own full-width row below the job table, then check that hiding the four small jobs leaves it whole on one printed page.

### Confirmed mistakes

Mistakes that matter:

1. The message suggests hiding four small jobs on the front sheet before sharing it. The required safety committee note shares those rows, so hiding them cuts it off after one line. The message should warn of this, or the note should sit elsewhere. *(does not work)*

Slips that would do no harm:

1. The front sheet says that "by days" Pin-bone comes ahead of Hand trim. That is the order by days per hours worked. By actual days lost or restricted, Hand trim (446) is ahead of Pin-bone (254). The three picks do not change. *(wording)*
2. The request asked for each chosen job's reason in a sentence or two. The front sheet gives three or four short sentences for each. They are accurate and still fit on one page. *(wording)*

The verdict: The workbook picks the right three jobs, its figures match the source records, and its rates trace back through live formulas. The main flaw is advice to hide four rows, which would cut off the safety committee note; one \"by days\" ranking is also mislabelled.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every case, hour and claim ties to the source records with zero differences, and live formulas carry through to a correct, plainly explained ranking. | Every case, day, hour and claim ties to the source records with zero differences, and every rate traces back by live formula. | It picks the right three jobs, with every rate traceable by live formula and all totals matching the source records with zero differences. |
| What holds it back | The message suggests hiding four small-job rows, which would cut off the required safety committee note on the front sheet. | The message suggests hiding four rows on the front sheet, which would cut off the safety committee note beside them. | Its optional advice to hide four small-job rows would cut off the required safety committee note on the front sheet. |
| Why this grade | The three picks are right, the lent-worker and lined-out traps are handled, and everything reconciles. The sheet is usable as sent; the bad row-hiding tip is optional and its effect easily spotted. | It picks the right three jobs, handles lent workers and lined-out cases correctly, and reconciles completely. It also answers the plant manager's doubt. The faults are one poor optional tip and slightly long wording. | The ranking is right, lent workers and crossed-out cases are handled properly, and everything reconciles. The front page is usable as delivered. The row-hiding tip is a real but optional trap, and most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 16 jobs from the raw log, hours and loss run: hours, cases, MSDs, DART, days, all four rates and incurred cost match the Job table
- Compared all 78 log lines, 97 loss-run claims and 75 pay-code hour rows with inputs/: no transcription differences
- Reviewed MSD, event and region codes for all 78 cases against RR-04 section 3: no wrong code found; the arguable event codes are noted in the register
- Checked both lent-out workers (24-13, 24-27), the lined-out case 24-15, the agency cases and the hearing shift: handled as RR-04 requires
- Checked claim matching: 73 matched, 1 lined out, 23 with no log line, total \$435,480.98. This agrees with the loss run
- Checked the 300A tie-out for each year against the PDF: zero differences
- Traced formulas: rates are live, ranges cover every row, and no pasted values stand in for rates
- Checked the message's claims (Receiving at one more MSD, 24-27 left in Packing, 14 of 77, \$6,052): all correct
- Rendered the workbook: the front sheet prints on one landscape letter page with no cut-off or overlapping text
- Tested the front sheet's severity and cost orderings: right by severity rate and by cost, but the 'By days' wording is wrong for actual day totals

Inspector 2:

- Compared all 78 register lines with the three 300 logs on employee no., title, date, place, description, column, days and type: no differences
- Compared all 97 loss-run lines and all 75 pay-code hour lines with the source files: no differences
- Recalculated the workbook in LibreOffice: every stored value reproduced, no errors
- Checked MSD, event and region coding of every case against RR-04, including slips and falls, the lined-out case, first-named body part and the two lent workers: all sound
- Checked pooled rates, the ranking, the three-MSD cutoff, and severity and cost order: Freezer & palletizing 17.9, Pin-bone 11.8 and Hand trim 9.2 are right
- Checked the tie-out to the 300A PDF and loss-run totals: zero differences, with 73 matched, 1 lined-out and 23 unlogged claims
- Checked the counts and sentences on the front sheet and in the message, including the sensitivity claims for 24-27 and Receiving: correct
- Viewed page images of the front sheet, job table, first register page, claims sheet and tie-out: the front sheet prints on one page and is readable
- Hid front-sheet rows 20-23 as the message suggests and printed to PDF: the safety committee note was cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Assessments go to: 1 Freezer & palletizing, MSD rate 17.9 (7 MSD cases / 78,010 h); 2 Pin-bone, 11.8 (6 / 101,717 h); 3 Hand trim, 9.2 (11 / 240,056 h). Rate = MSD cases x 200,000 / (regular + overtime + agency hours), 2023-2025 pooled.
   - The work **agrees**
2. Remaining ranked jobs (3 or more MSD cases): 4 Packing 5.6 (5 cases), 5 Sanitation 5.1 (3), 6 Evisceration 4.8 (3). The other ten jobs have fewer than three MSD cases and are 'too few to rank', including Receiving & live tanks at 8.3 on 2 cases.
   - The work **agrees**
3. Plant totals: 77 counted cases (24, 26, 27 by year), 44 MSD, 64 DART, 1,894 days (491 away + 1,403 restricted), 1,525,535 hours (499,295 / 509,932 / 516,308). Rates: recordable 10.1, DART 8.4, MSD 5.8, severity 248.3. All agree to the 300As.
   - The work **agrees**
4. Recordable / DART / severity rates: Freezer 23.1 / 23.1 / 1,335.7; Pin-bone 13.8 / 13.8 / 499.4; Hand trim 11.7 / 10.0 / 371.6. Severity gives the same top three in the same order. Incurred cost puts Hand trim first (\$120,986.73), then Freezer (\$102,842.41), then Pin-bone (\$73,238.65). Hand trim has the most cases (14) but not the highest rate.
   - The work **agrees**
5. Sanitation has the second-highest recordable rate, 15.4 (9 cases), but only 3 are MSDs; the rest are slips and falls, chemical exposure and a cut. Fillet machine is 15.1 with 1 MSD. Both are notes for the safety committee.
   - The work **agrees**
6. Lent workers are counted in the job being done: case 24-27 (Packer) goes to Freezer & palletizing, and case 24-13 (Gutter) goes to Sanitation. Case 24-15 is lined out, shown in the register but not counted.
   - The work **agrees**
7. Loss run: 97 claims, \$435,480.98 = 73 matched to counted cases (\$429,006.41) + 1 on the lined-out case (\$423.03) + 23 with no log line (\$6,051.54).
   - The work **agrees**
8. Four counted cases have no claim: 24-09, 25-21 and 25-22 (agency workers) and 23-17 (hearing shift). Hand trim and Pin-bone costs are therefore slightly understated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
