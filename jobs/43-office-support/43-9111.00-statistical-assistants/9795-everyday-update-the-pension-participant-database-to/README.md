# Update the pension participant database to May 2026

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › everyday assignment for O\*NET task 9795

> **O\*NET task:** File data and related information, and maintain and update databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post a year of hours, pension payroll changes and fund office corrections to a pension plan's participant database, then log and reconcile every change. |
|:---|:---|
| Employer (invented) | Farragut Benefit Consultants, a small actuarial consulting firm, Washington, DC |
| To hand over | Excel workbook: the participant database as of May 1, 2026, with change log, source register, open items and reconciliation |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Farragut Benefit Consultants**
>
> **MEMO**
>
> **To:** Wei Guzman, Statistical Assistant  
> **From:** Joan Chavez, Senior Actuary  
> **Date:** August 10, 2026  
> **Re:** CTS participant database, annual update to May 1, 2026
>
> Wei,
>
> I hope you had a lovely week away. Everything we need for the Chesapeake Tile & Stone Trades update has now come in, so the database is ready for you.
>
> Please bring the participant database forward from May 1, 2025 to May 1, 2026. Zachary Richards will run the valuation straight from it, starting Monday the 17th, so I'd love to have it by the end of Friday.
>
> The files are in the client folder:
>
> - **CTS_Participant_Database_2025-05-01.xlsx**: last year's database, as you left it
> - **PFT_Payroll_Changes_PYE2026.pdf**: the bank's pension payroll changes, received July 22
> - **CTS_Hours_PYE2026.csv**: the Fund office's hours file, received August 4
> - **CTS_Fund_Office_Letter_2026-08-05.docx**: Timothy Khoury's corrections and answers to last year's questions, received August 6
> - **CTS_Database_Procedures.docx**: Jean's procedures, which haven't changed since last year
>
> What I need back is one Excel workbook, the new database, named the usual way. It should have all the usual tabs brought up to date: Participants, Service, Source Register, Change Log and Open Items, plus a Recon 2026 tab beside last year's. Please make sure the reconciliation ties to the bank report and the hours file before you send it.
>
> If anything has to go back to Timothy, just put it on Open Items. I'll send him the list myself when I write to thank him.
>
> You did such a careful job with this last summer, and Zachary told me how easy it made his work. Thank you for taking it on again.
>
> Warmly,  
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CTS\_Database\_Procedures.docx](inputs/CTS_Database_Procedures.docx) · Word document, 39 KB
- [CTS\_Fund\_Office\_Letter\_2026-08-05.docx](inputs/CTS_Fund_Office_Letter_2026-08-05.docx) · Word document, 38 KB
- [CTS\_Hours\_PYE2026.csv](inputs/CTS_Hours_PYE2026.csv) · CSV table, 53 KB
- [CTS\_Participant\_Database\_2025-05-01.xlsx](inputs/CTS_Participant_Database_2025-05-01.xlsx) · Excel workbook, 212 KB
- [PFT\_Payroll\_Changes\_PYE2026.pdf](inputs/PFT_Payroll_Changes_PYE2026.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CTS\_Participant\_Database\_2026-05-01.xlsx](output/CTS_Participant_Database_2026-05-01.xlsx) · Excel workbook, 238 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Joan,
>
> The May 1, 2026 database is ready for Zachary: **CTS_Participant_Database_2026-05-01.xlsx**. All the usual tabs are up to date, and Recon 2026 sits beside last year's.
>
> **The reconciliation ties out with no differences**
>
> | | Database | Source |
> |---|---|---|
> | Open records (808 last year) | 811 | 811 (reconciliation) |
> | Pensions in pay | 344 | 344 (bank) |
> | Monthly amount | \$232,861.55 | \$232,861.55 (bank) |
> | PYE 2026 hours | 427,263.0 | 427,263.0 (hours file) |
>
> The hours are 425,295.0 posted to Service plus 1,968.0 held for 10 people who are not yet participants. The 811 open records are 321 A, 36 IN, 110 TV, 246 R, 24 D, 70 B and 4 AP.
>
> **Records Zachary may ask about**
> - **E03021 and E03479:** Timothy's corrections mean both should have been active last year. They are on line 2 of the reconciliation.
> - **E03260:** the audited 2025 hours gave him his fifth vesting year. He then had a break this year, so he is TV rather than IN.
> - **E03240:** he has only 3 vesting years, but he is vested because he reached 65 with five years since entry. He is also TV after this year's break.
> - **E01646:** he retired in August and died in February. He counts once, as a death out of active.
>
> **For Timothy: seven questions are open on Open Items**
> - **Missing data:** there is no birth date for the survivor E02265-B, who is in pay. The sex of E02379 is still missing from last year. Zachary will need an assumption for both.
> - **Disagreements with the hours file:** the birth dates of E02231 and E03216, and the sex of E02359. I left ours as they were.
> - **Possible duplicate numbers:** E03733 may be E03723, and E03770 may be E02416. All four are counted as separate active participants for now.
>
> Last year's other three questions are answered and closed.
>
> **One for you to decide:** E00333 had a joint and 100% pension with a spouse on file, and the bank shows no survivor benefit after his death. I did not open an item, because the bank says "None" and we have not queried earlier cases like it. You may still want to ask Timothy whether his wife died before him.
>
> I dated the postings August 14, 2026. That is also the status date for E03623, the duplicate record closed this year.
>
> Wei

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

- **Nothing**. Every hour, pension, death, correction and status change was rechecked against the source files and agreed. The totals match the bank report and hours file exactly, and unanswered questions are listed for the Fund office.
- **Nothing** (counts). I recalculated the records from the source files and they matched. Headcount, pension payments and hours all agree with the bank report and hours file, and the remaining questions for the Fund office are properly listed.
- **Nothing**. I rebuilt the update from the bank report, hours file and letter. Every status, total, pension and headcount matched, and the reconciliation ties. Remaining unknowns are properly listed as questions for the Fund office.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The updated database is complete and correct: every status, credit, benefit and pension matches the source files, and the reconciliation ties to the bank report and hours file. It also raises two sensible questions about possible duplicate members. Nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every status, hour, credit and pension amount follows the procedures, and the reconciliation ties exactly to the bank report and hours file. | Every status, credit, pension and hours total checks out against the source files, including the tricky merged numbers, audited hours and age-65 vesting case. | Every status, hour, credit and pension was posted correctly, and the reconciliation ties exactly to both the bank report and the hours file. |
| What holds it back | The possible duplicate pairs counted as new participants appear only on Open Items, with no mention in the reconciliation notes. | No cover note highlights the few open questions that could change the count, such as two possible duplicate members. | Possible duplicate members are raised only as short Open Items, with no note on how they could affect the active count. |
| Why this grade | Rebuilding the update from the source files turned up no errors. It handles the traps most people would slip on, such as merged numbers, audited hours, age-65 vesting and hidden duplicates, and the valuation can run from it. | I recomputed the update from the source files and found no errors. It ties to the bank and hours files, catches the awkward cases most people would miss, and can go straight into the valuation. | I rebuilt the hours, credits, statuses and pension totals from the source files and found no errors. It handles the awkward cases most people slip on, and the valuation can run straight from it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the hours, credits and statuses from the source files and they matched. Pension totals agree with the bank, corrections are posted properly, and unanswered questions are listed for the Fund office.
- **Nothing** (counts). Rebuilding the update from the source files gave the same records, hours and statuses. Headcount, pension and hours totals agree with the bank and Fund office, and the remaining questions are clearly listed for follow-up.
- **Nothing**. The updated database matches the bank report, the hours file and the Fund office's letter. Rule-based calculations check out, the counts balance, and unanswered questions are properly listed for the Fund office, so the valuation can start from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated database is correct and ready for the valuation. Every record matches an independent rebuild from the source files, the counts, pensions and hours tie out exactly, and the open questions are clearly listed. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every posting rule, including the tricky merges, audits and age-65 vesting, is applied correctly, and the reconciliation ties exactly with live formulas. | Every status, service total and pension posting I recomputed matched the source files, and the reconciliation ties with live formulas and no differences. | Every hours posting, status change and pension matches the source files, and the reconciliation ties to the bank and hours file using live formulas. |
| What holds it back | The E00333 missing-survivor question is raised only in the message, not on Open Items where Joan asked for Timothy's questions. | The missing survivor benefit on E00333 is raised only in the message, not logged on Open Items for the Fund office. | The missing survivor benefit on E00333 is raised only in the message, not listed on Open Items for Timothy. |
| Why this grade | I rebuilt the hours, credits and statuses from the source files and found no errors. It catches traps many experienced clerks would miss, ties to the bank and hours file, and can be used for the valuation immediately. | Hundreds of records were updated without an error I could find, including the tricky corrections, merges and vesting cases. Totals agree with the bank and hours file, and doubtful records are clearly flagged. Most professionals would slip somewhere. | I recalculated the whole update from the source files and found no errors, including the tricky cases most people slip on. Possible duplicates and data conflicts are flagged, and the valuation can run straight from it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole May 1, 2026 Participants tab in code from last year's database, the letter, the hours file and the bank PDF. Status, dates, vesting years, credits, accrued benefits and pension fields match on all 1,000 records. My only differences were blank-break-count and LastSource conventions, where the submission follows last year's practice.
- Rebuilt the Service tab: all 3,808 rows match on hours, vesting year, credit and source, with no duplicates or omissions. The audited PYE 2025 hours and the E03623 and E03785 merges are posted correctly.
- Checked the break test, including E03240 (vested at 65), E03260 (fifth vesting year from the audit), the 8 forfeitures and the 3 returns: all correct.
- Checked the bank report item by item (18 pensions, 1 QDRO, 8 survivors, 19 deaths, 2 certain periods ended, 2 amount changes): all posted correctly. 344 payees and \$232,861.55 agree.
- Hours tie-out: 425,295.0 posted plus 1,968.0 held for 10 people equals 427,263.0 on 682 lines.
- Recon 2026: each line agrees with the individual movements, formulas and cached values are right, and all differences are zero. It totals 811 by status.
- Change Log: all 129 new lines replay from last year's statuses to this year's with no mismatch. Earlier log lines are unchanged.
- Compared DOB and sex in the hours file and bank report with the database. Every unresolved mismatch, missing item and possible duplicate is on Open Items, and no others were found.
- Source Register: record counts (50, 682, 17), control total, received dates and the 2033 keep-until date are correct. Recon 2025, Codes and the earlier register rows are unchanged.
- Checked the statements in message.md against the workbook and the inputs: all are supported, including the E00333 note and the seven open questions.
- Rendered Recon 2026 and Open Items and viewed sample Participants pages: readable, with nothing cut off.

Inspector 2:

- Rebuilt PYE 2026 hours by person from the CSV (682 lines, 427,263.0). Every Service row matches in hours, VestYr and BenCredit. 425,295.0 posted plus 1,968.0 held for 10 people ties.
- Ran the break test independently on every A, IN and TV record. Status, VestYrs, BenCredits, AccruedBen and ConsecBreaks all agree, including the age-65 vesting of E03240.
- Rechecked StatusDate for A, IN and TV against the Service history. No exceptions.
- Checked all 17 Fund office letter items (duplicates, audited hours, birth dates, deaths, cash-outs). All posted correctly, with totals and 2025 status redone where needed.
- Checked every line of bank report sections 2 to 7 against Participants (birth dates, forms, amounts, start, end and certain dates, spouse data, survivors, QDRO). All match.
- Pensions in pay recomputed as 344 and \$232,861.55, matching the bank.
- Recalculated Recon 2026. Every column ties to the status counts on Participants (321 A, 36 IN, 110 TV, 246 R, 24 D, 70 B, 4 AP = 811), and all differences are zero.
- Compared DOB and sex in the hours file with the database. The only mismatches are E02231, E03216 and E02359, and all three are on Open Items.
- Searched new and held numbers for DOB matches. The only unresolved pairs are E03733/E03723 and E03770/E02416, and both are on Open Items.
- Compared the old and new files field by field. No unexplained changes, no records lost, and the old Service, Change Log, Recon 2025 and Codes content is preserved apart from the letter's corrections.
- Change Log 2026: 129 lines numbered in sequence. Every status change, new record, DOB correction and pension amount change is logged.
- Source Register: reference order, record counts, control total and KeepUntil dates are correct.
- Checked the statements in message.md against the files, including the claim that earlier J&S deaths with no survivor benefit were not queried (7 such cases). All hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Open records at 05/01/2026: A 321, IN 36, TV 110, R 246, D 24, B 70, AP 4, total 811 (from 808 at 05/01/2025: A 314, IN 39, TV 117, R 245, D 22, B 68, AP 3). All old records are kept, so Participants has 1,000 rows (960 + 31 new participants + 8 survivors + 1 alternate payee).
   - The work **agrees**
2. Reconciliation lines: data corrections A +2, IN -1, TV -1; duplicate merged A -1; new participants A +31; returned to work A +3 (2 from IN, 1 from TV); left vested 9 A to TV; left not vested 8 A to IN; forfeited IN -8; retired 14 to R (5 from A, 9 from TV); disability 3 A to D; died -23 (A 3, TV 2, R 13, D 1, B 4); new survivors B +8; new alternate payee AP +1; cash-outs TV -3; certain period ended B -2. E01646 retired 08/01/2025 and died 02/17/2026, so is one death out of column A.
   - The work **agrees**
3. Pensions in pay at 05/01/2026 are 344, \$232,861.55 a month (R, D, B and AP together), and agree with the bank report.
   - The work **agrees**
4. Hours file of 682 lines and 427,263.0 hours: 425,295.0 hours posted as 350 Service rows for PYE 04/30/2026, and 1,968.0 hours held for 10 new people under 375 hours who are not added. Pensioners E00725, E01528 and E02077 get Service rows with no vesting year or credit and stay R.
   - The work **agrees**
5. Duplicate numbers: E03623 closed as XM into E03021, which becomes A (8 vesting years, 5.5 credits, \$431.20 accrued after 1,182 hours this year). The 868 hours under 03785 go to E03410, which returns from IN to A (3 vesting years, 1.7 credits, \$135.20); no record is made for 03785.
   - The work **agrees**
6. Payroll audit corrections to PYE 2025 hours: E03479 (291 to 655) goes back from IN to A, a data correction; E03260 (682 to 794) gains its fifth vesting year, so its 212 hours this year make it TV and not IN; E02583 (1,088 to 1,262) and E01811 (1,313 to 1,509) gain 0.1 and 0.2 credit. Final accrued: \$282.00, \$362.00, \$778.80 and \$1,852.40.
   - The work **agrees**
7. E03240 becomes TV with only 3 vesting years: 238 hours is a break, but the participant reached 65 in March 2024, more than five years after the 05/01/2018 EntryDate.
   - The work **agrees**
8. Open Items: OI-2025-01, 02 and 03 close on the Fund office letter and OI-2025-04 (sex of E02379) stays open. Four new items: DOB differs for E02231 (ours 11/10/1986, file 11/10/1987) and E03216 (ours 11/12/1990, file 11/15/1990), sex differs for E02359 (ours F, file M), and survivor E02265-B has no birth date. Source files are registered as CTS-2026-01 (bank, 07/22), 02 (hours, 08/04) and 03 (letter, 08/06), keep until 12/31/2033.
   - The work **differs, and the work is right**: All four items are there, plus two fair duplicate-number queries with matching birth date and sex, following last year's precedent.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
