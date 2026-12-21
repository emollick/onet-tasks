# Fix the monthly hour bank posting function

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1300

> **O\*NET task:** Test programs or databases, correct errors, and make necessary modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A benefit trust administrator's DBA debugs the function that posts members' work hours, corrects two bad months, and explains the changes to the eligibility desk. |
|:---|:---|
| Employer (invented) | Lilac City Trust Administrators, Spokane, WA |
| To hand over | SQL fix script, SQL check script and Excel workbook of changed members with ticket answers |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anita Khoury, Operations Manager <akhoury@lilaccitytrustadmin.com>  
> **To:** Thuy Flores, Database Administrator  
> **Date:** Thursday, July 9, 2026, 8:20 AM  
> **Subject:** Hour bank posting is wrong for June and July coverage
>
> Thuy,
>
> The hour bank posting has been giving bad results since we moved it from Access to Postgres in May. Two runs have gone through the new function: April work month (June coverage) and May work month (July coverage). Peggy's desk has eight open tickets. March and earlier were posted in Access, and the auditors tied those out.
>
> Please find what is wrong in post_hour_bank, fix it, and correct the two months. Check the whole function against the trust's posting rules, not only what the tickets mention.
>
> I need three things by noon Monday the 13th:
>
> 1. A SQL script to run on production Monday evening. It should install the corrected function, then reverse and repost both runs. If any part fails, nothing should change. Note in the function what you changed.
> 2. A SQL script of checks we can run after every month's posting, starting with the June work month on July 21. It should show plainly whether a run passed, and which members to look at if it didn't.
> 3. An Excel workbook for Peggy Hughes. Put the members whose coverage status changes for June or July on the first sheet. Then list every member whose June or July line changes, with old and new figures. On a last sheet, answer each ticket in words her staff can repeat to the member, including any where the system was right.
>
> Post strictly by the rules. Peggy will decide what to do about anyone who loses a month they were told they had.
>
> Attached are last night's dump of the hour bank database (Postgres 16, plain SQL, loads into an empty database), the posting rules, and the ticket export. June reports are still coming in to production, but nobody will post or reverse a run before you do.
>
> Anita
>
> Attachments: hourbank_2026-07-08.sql, Hour_Bank_Posting_Rules_Rev6.pdf, helpdesk_tickets_hour_bank.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hour\_Bank\_Posting\_Rules\_Rev6.pdf](inputs/Hour_Bank_Posting_Rules_Rev6.pdf) · PDF, 67 KB
- [helpdesk\_tickets\_hour\_bank.csv](inputs/helpdesk_tickets_hour_bank.csv) · CSV table, 2 KB
- [hourbank\_2026-07-08.sql](inputs/hourbank_2026-07-08.sql) · SQL code, 547 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [01\_fix\_and\_repost\_2026-07-13.sql](output/01_fix_and_repost_2026-07-13.sql) · SQL code, 43 KB
- [02\_check\_posting\_run.sql](output/02_check_posting_run.sql) · SQL code, 19 KB
- [Hour\_Bank\_Corrections\_June\_July\_2026.xlsx](output/Hour_Bank_Corrections_June_July_2026.xlsx) · Excel workbook, 52 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Anita,
>
> I found five errors in `post_hour_bank`, all in how it was carried over to Postgres. The repost script, the monthly check script and Peggy's workbook are ready. I tested everything on copies of the July 8 dump; nothing has run on production.
>
> **What was wrong**
>
> | Error | Rule | Effect |
> |---|---|---|
> | Anything accepted or entered on the 20th was left for the next run | 2 | Five employer reports and one adjustment missed their month |
> | New members were skipped | 4 | 15 members had hours posted but no bank |
> | Hours or adjustments were multiplied when a member had more than one report or adjustment | 5 | 16 lines overstated |
> | The bank maximum was applied before the charge | 8 | 125 members with full or nearly full banks lost up to a month's hours |
> | Rates came from the work month, not the coverage month | 9 | 121 Residential members were charged 110 for July, not 115. No ticket mentions this. |
>
> **What changes**
> - 393 lines change, for 239 members. Coverage changes for 15 of them.
> - **Gain June (9):** Aguilar, Luis Arneson, Erwin, Fischer, Rick Hadley, Kovac, Marlow, Radke and Shively.
> - **Gain July (5):** Davenport, Maddox, Odom, Pickett and Wadsworth.
> - **Lose July (3), for Peggy to decide:** Luis Arneson, Kovac and McKinnon. Arneson and Kovac are also in the June gains.
> - The system was right on two tickets: 1192 (Garrity) and 1211 (Leavitt).
>
> **How I tested it**
> - The corrected function reproduced all 15 months of audited Access postings, January 2025 through March 2026, with no differences.
> - A separate calculation from the raw records matched every reposted June and July line.
> - When I forced a failure partway through the repost, nothing changed.
> - The check script passes every Access month and both corrected runs. It fails both bad runs.
>
> **Before Monday evening**
> - The script stops, changes nothing and names the members if any result differs from Peggy's workbook. That could happen if someone changes a member's plan or closed month after July 8. The top of the script explains how to accept a difference.
> - The reversals and new runs are recorded under `tflores`. I assumed that login, so change it at the top if it is wrong.
> - Saving reports or adjustments pauses for a few seconds while it runs.
> - Peggy's staff should hold the ticket answers until the repost is confirmed. Kovac's answer (1204) also waits for her decision.
>
> After the repost, run the check script for both April and May. On July 21, run it right after the June posting.
>
> My test database and working files, which contain member data, are still in `/tmp/pg` and `/work/tmp` on this machine. I was not permitted to delete them, so please have them removed.
>
> Files are in /work/output:
> - 01_fix_and_repost_2026-07-13.sql
> - 02_check_posting_run.sql
> - Hour_Bank_Corrections_June_July_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. On a test copy the repair ran cleanly, both months passed the checks, and all 393 workbook lines matched. The one overbroad staff note still fits every member whose bank was full, the callers it was written for.
- **Nothing** (the middle answer). On a test copy, the correction ran cleanly, undid everything when a problem was introduced, and passed its own checks. The workbook matches the results. One staff note overgeneralises, but the figures beside each member show what applies.
- **Nothing**. I ran both scripts on the supplied database. The repair completed, matched the workbook, and both months passed every check. One staff note about similar calls is too broad, but each member's correct figures are listed.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the staff note on ticket 1191: keep that script for members whose corrected bank hits the maximum, add wording for the 44 below it, and explain Kevin Stroud's drop separately.
- **20 minutes** (counts). Rewrite the ticket 1191 staff note: keep the script for members who reach the maximum, add separate wording for the 44 who don't, and explain Kevin Stroud's lower June bank.
- **20 minutes**. Rewrite the ticket 1191 staff note: keep the script for the 81 members over the maximum, add separate wording for the 44 below it, and explain Kevin Stroud's lower June bank.

**Confirmed mistakes**

Mistakes that matter:

1. The note on ticket 1191 tells staff the same script fits all 125 members hit by the maximum error. For 44 of them it is untrue: their corrected banks are below the maximum and no hours are dropped. One member's June bank actually goes down. *(reasoning or advice)*

The verdict: The repair script runs cleanly, fixes all five faults and gives correct figures for both months, and the monthly checks work. The workbook's figures are right, but one staff note would have 44 members told their bank is full when it is not.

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
| What it does best | The repair script finds all five faults, runs cleanly as one all-or-nothing step, and checks its own results before saving anything. | It fixes all five posting errors and reposts both months in one all-or-nothing script that checks itself against the rules and Peggy's workbook. | It finds and fixes all five posting errors, then reposts both months in one all-or-nothing script that rechecks every line before committing. |
| What holds it back | Ticket 1191 tells staff one script fits all 125 members hit by the maximum error, which is untrue for 44 of them. | The ticket 1191 note says one script fits all 125 members hit by the maximum error, which is untrue for 44 of them. | The ticket 1191 note says one script fits all 125 members hit by the maximum error, which is wrong for 44 of them. |
| Why this grade | I ran both scripts on the supplied database. The fix worked, the checks failed the bad run and passed the corrected ones, and the workbook is clear. One overbroad phone script needs a small correction. | I ran both scripts on the supplied database: the correction worked, and the checks failed the bad July run and passed both corrected months. The workbook is clear and usable. One over-broad staff note needs a small edit. | I loaded the database and ran both scripts. The repair worked, and the check failed the bad run and passed the corrected one. Peggy's workbook is complete and readable. One staff note overgeneralizes, which is easily corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran both scripts on the supplied data: the correction worked, the checks failed the bad July run and passed both corrected months, and all 393 workbook lines matched. The two wording gaps change nobody's figures or coverage.
- **Nothing** (counts). I ran the fix on a copy of the database. It finished cleanly, matched the workbook, and the monthly check failed the bad May run and passed both corrected ones. The two wording gaps change no figures or decisions.
- **Nothing**. On a copy of the database, the repair ran cleanly, and the monthly check failed the bad May run and passed the corrected ones. Coverage changes and ticket answers are clear. The two wording slips alter no figure or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook explains Residential July changes only by the charge rising from 110 to 115. It never says the bank maximum also rose from 660 to 690, so 34 closing balances above 660 are not fully explained. The figures are right. *(missing)*
2. The message says doubling left 16 lines overstated. Two of the 16 were doubled deductions, which made those members' hours too low, so it should say 14 overstated and 2 understated. The corrected figures are right. *(fact or figure)*

The verdict: The work finds and fixes all five errors, and both scripts ran correctly on a copy of the database. Every corrected figure and ticket answer checked was right. Only two small wording gaps in the explanations remain, and neither changes a result.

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
| What it does best | It finds and fixes all five rule errors, including one no ticket mentioned, in an all-or-nothing script that ran cleanly and proves its own results. | It finds all five posting errors, including one no ticket mentioned, and fixes both months in one script that stops safely if anything differs. | It finds all five function errors, including one no ticket mentions, and the repost runs cleanly, stopping unchanged if any result differs. |
| What holds it back | Explanations for July Residential changes mention the higher charge but not the higher bank maximum, so some closing balances are not fully explained. | The workbook never says the Residential bank maximum also rose to 690, so some July balances are not fully explained to staff. | The workbook never tells Peggy's staff that the Residential bank maximum also rose to 690 in July, so some balances look unexplained. |
| Why this grade | I ran the scripts on the supplied database: the bad run failed, the repost worked and the corrected July run passed. The workbook gives clear figures and usable ticket answers. Only small wording slips remain. | I ran both scripts on the supplied database and they worked: the bad run failed and the corrected runs passed. Ticket answers are ready to read to members. The only slips are small wording gaps. | I ran both scripts on the supplied database: the repair worked, and the checks failed the bad May run and passed both corrected ones. Ticket answers are correct and repeatable. Only small wording gaps remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the July 8 dump in Postgres 16 and ran the repost script: it committed, runs 230 and 231 are live, and 228 and 229 are reversed with their ledger lines kept.
- Wrote my own posting calculation in Python from the raw reports, adjustments and rates: it matches all 15 Access months (Jan 2025 - Mar 2026) and every reposted June and July line.
- Compared the workbook's 393 changed lines (239 members) with my old and new figures: no missing, extra or wrong lines, names, plans or figures.
- Coverage changes: 9 gain June, 5 gain July, 3 lose July, 15 members in all. Same as my result.
- Forced a failure by changing a member's plan: the script stopped, named the member, and left the function, runs and ledger unchanged, with or without ON\_ERROR\_STOP. The accept-differences switch worked. A second run was refused.
- Check script: passes the three Access months I tried (Jan 2025, Jun 2025, Mar 2026), both corrected runs and a simulated June posting. It fails old runs 228 and 229 and lists the members.
- Checked all eight ticket answers (nine members) against reports, adjustments and ledger: hours, dates, employers and balances are right, including Garrity (late report) and Leavitt (initial requirement).
- Checked the message's counts: 5 reports and 1 adjustment on the 20th, 15 new members, 16 doubled lines, 125 members hit by the maximum, 121 Residential charges. All agree except the word 'overstated' for the 16 lines.
- Looked at sample page images of the workbook sheets and a fresh render of the ticket sheet: nothing cut off or overlapping.

Inspector 2:

- Loaded the July 8 dump into Postgres 16 and ran script 01. It committed, reversed runs 229 and 228, and posted new runs 230 and 231 for June and July coverage.
- Read the corrected function against rules 1-11. The cutoff, first lines, separate totals, maximum after charge and coverage-month rates are all correct.
- Reversed and reposted January 2025 to March 2026 with the corrected function. All 5,390 audited Access lines matched with no differences.
- Compared all 393 workbook lines with the old and new ledgers: old figures, new figures, names, plans, change in closing and reason text. No differences; 239 members, 154 June lines and 239 July lines.
- Recomputed coverage changes: 9 gain June, 5 gain July, 3 lose July, 15 members in all. This matches the first sheet and the message.
- Traced the ticket answers to reports, adjustments and ledger lines. The figures, dates and right-or-wrong verdicts hold, including Garrity and Leavitt, where the system was right.
- Changed a member's plan and closed month before running script 01. It stopped, named both members and left runs 228 and 229 live. With the accept setting on 'yes' it completed with a warning.
- Added new June reports, a late May report, a late April adjustment and a new member, then ran script 01. It still completed and left the late items for the next run.
- Ran script 01 a second time. It stopped at step 1 and changed nothing.
- Ran script 02 on all 15 Access months and both corrected runs: all passed. It failed both original runs and named the members.
- Posted June with the corrected function: script 02 passed. Posted June with the old function: script 02 failed and listed 145 members.
- Viewed workbook pages 1, 2, 13 and 14: readable, with no overlaps or cut text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Five defects in hb.post\_hour\_bank: (1) cutoff is a date compared with a timestamp, so anything accepted or entered during the 20th is missed (rule 2); (2) inner join to prior ledger drops members with no prior line while their reports are still marked posted (rule 4); (3) remittance lines and adjustments joined together before SUM, so two employers double the adjustment and two adjustments double the hours (rule 5); (4) bank maximum applied before the charge instead of after (rule 8); (5) plan rate looked up by work month instead of coverage month, so Residential July coverage was charged 110/max 660 instead of 115/max 690 (rule 9). No ticket mentions the fifth.
   - The work **agrees**
2. After reverse (229 then 228) and repost (April then May): April work month/June coverage has 392 ledger lines (was 385), 334 covered (was 325), work 48,829.50, adjustments 1,215.00, charge 40,890.00, over max 3,649.50, closing 146,485.50. May work month/July coverage has 399 lines (was 384), 348 covered (was 346), work 50,365.50, adjustments 601.50, charge 43,185.00, over max 2,844.50, closing 151,084.50.
   - The work **agrees**
3. 239 different members have a changed or new line: 154 in June (7 new lines) and 239 in July (15 new lines). 15 members had no line at all before.
   - The work **agrees**
4. June coverage not covered to covered: 102001, 102577, 103084, 103298, 103810, 104584, 104749, 107536, 108287 (9). July not covered to covered: 100805, 105886, 107938 (3). July covered to not covered: 104584, 104749, 108209 (3). New lines covered for July: 109017 and 109105; the other 13 new members are not covered yet.
   - The work **agrees**
5. Tickets where the system was right: 1192 Garrity (Logan Masonry's April report accepted 5/27, after the 5/20 cutoff, so it counts in the July run; June stays not covered, July covered) and 1211 Leavitt (no coverage in prior 12 months, so needs the 300 initial hours; has 257.50).
   - The work **agrees**
6. Other tickets, corrected figures: 1187 Shively covered for June, closing 168.50, July closing 156.50; 1191 Stanton closing 780.00 both months; 1196 Hatch June adjustment 120.50, closing 363.50; 1203 Maddox June 127.00 not covered, July covered with closing 182.00, and Hadley (109008) has 282.00 and is not covered for July because he needs 300; 1204 Kovac covered June, not covered July, bank 108.00; 1208 Sears work 149.00, adjustments 104.00, closing 745.50.
   - The work **agrees**
7. Regression: with the corrected function, reversing and reposting the Access-era months (January 2025 to March 2026 work months) reproduces every audited ledger line with no differences.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
