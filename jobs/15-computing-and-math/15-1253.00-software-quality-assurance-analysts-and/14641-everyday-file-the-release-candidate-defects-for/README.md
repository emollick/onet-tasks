# File the release candidate defects for triage

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14641

> **O\*NET task:** Document software defects, using a bug tracking system, and report defects to software developers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an absent tester's run sheet, notes, screenshots and server log into complete bug tracker entries for the developers of ice rink management software. |
|:---|:---|
| Employer (invented) | Elmwood Facility Software, Inc., Buffalo, NY |
| To hand over | Completed bug tracker import workbook (Excel) |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Khoury <tkhoury@elmwoodfacilitysoftware.com>  
> **To:** Winona Mendez <wmendez@elmwoodfacilitysoftware.com>  
> **Cc:** Christian Esposito <cesposito@elmwoodfacilitysoftware.com>  
> **Date:** Friday, February 13, 2026, 8:22 AM  
> **Subject:** rc2 bugs into the tracker before 3:00 triage
>
> Winona,
>
> Austin ran the 7.4.0-rc2 pass yesterday and is off until the 18th. He didn't get to writing anything up. I need his defects filed before triage at 3:00 today. Ann is deciding then whether the 24th still holds.
>
> Everything is in the run folder: his run sheet, his notes, screenshots, the QA2 server log, and this morning's export of the RD bugs.
>
> Please fill in the import template and send it back as one Excel file, RD_import_2026-02-13.xlsx:
>
> - New Issues: one row per defect, written up in full. Wei, Melissa, Floyd and Carmen will work straight from these and they can't ask Austin, so steps, data and log references all need to be in there.
> - Existing Issues: the comment to post on anything we already have in RD.
> - Run Sheet Fails: every Fail accounted for.
>
> His notes have a couple of things that never made it onto the run sheet. File those too.
>
> Follow the filing guide for severity and for when to reopen. The 7.4.0 release notes are there for what's supposed to happen. Don't rename the columns or tabs, Christian's import reads them by name. He'll load the file at 2:30 and attach the screenshots and log.
>
> You don't need to rerun anything. QA2 is being rebuilt today anyway.
>
> Thanks,  
> Teresa
>
> Teresa Khoury  
> QA Manager, Elmwood Facility Software, Inc.  
> Buffalo, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RD\_bugs\_export\_2026-02-13.csv](inputs/RD_bugs_export_2026-02-13.csv) · CSV table, 13 KB
- [RD\_import\_template.xlsx](inputs/RD_import_template.xlsx) · Excel workbook, 11 KB
- [RinkDesk\_7.4.0\_release\_notes\_draft3.pdf](inputs/RinkDesk_7.4.0_release_notes_draft3.pdf) · PDF, 38 KB
- [RinkDesk\_defect\_filing\_guide\_v6.pdf](inputs/RinkDesk_defect_filing_guide_v6.pdf) · PDF, 51 KB
- [qa2\_app\_2026-02-12.log](inputs/qa2_app_2026-02-12.log) · log, 35 KB
- [rc2\_run\_sheet.xlsx](inputs/rc2_run_sheet.xlsx) · Excel workbook, 13 KB
- [rc2\_screenshots.docx](inputs/rc2_screenshots.docx) · Word document, 576 KB
- [rc2\_session\_notes\_Austin.txt](inputs/rc2_session_notes_Austin.txt) · text, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RD\_import\_2026-02-13.xlsx](output/RD_import_2026-02-13.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Teresa,
>
> Attached is RD_import_2026-02-13.xlsx, ready for Christian to load at 2:30. It has 10 new issues and 3 existing ones, and all 16 Fails are accounted for. Tabs and column names are unchanged. Nothing was rerun.
>
> **For Ann's decision on the 24th**
> - **N-01 (S1):** Two portal customers can buy the same hour and both get charged. It happened on 3 of 10 tries. The day view shows both bookings with no warning.
> - **N-02 (S1):** Refunding a part cash, part card sale says complete, but no money goes back. It can't be redone. Austin's run sheet says the \$48.00 went to the card, but his notes and the log show the gateway refused it.
> - **RD-3240 (reopen):** The contract deposit fix works for one rink but not for two.
> - **S2:**
>   - N-03: series times are an hour late after Mar 8.
>   - N-04: tax is charged before the discount. This is RD-2871 back again, so it's a new issue linked to that one.
>   - N-05: the late fee is charged on cancellations made more than 48 hours ahead.
>   - N-06: Front Desk can void invoices.
>
> N-07 to N-09 are S3 and N-10 is S4. RD-3188 (Safari drag) and RD-3102 (export commas) get comments only. N-06 and N-10 are the two from Austin's notes that weren't on the run sheet.
>
> **Not filed**
> - **SCH-009:** The case is out of date with the release notes and needs its expected result changed.
> - **INT-002:** The QA2 mail catcher was down, and the case passed on rerun.
>
> **Please check these calls**
> - **N-05 is S2** because the front desk could refund the rest. Staff get no prompt that the fee was wrong, so you could argue S1.
> - **N-03 may be worse than it looks.** Austin fixed Mar 10 by hand, but the contract PDF he printed later still shows the wrong time. I asked Wei to check.
> - **N-06 is one issue** covering both the role check and the missing void reason. Nobody tried the row menu as Manager or Admin. If it skips the reason for them too, that should be split out.
>
> **Also for triage**
> - The draft release notes describe RD-3240, RD-3144, RD-3158, RD-3161 and RD-3170 as working. In rc2 they don't fully work.
> - RPT-009 was not run, and INT-008 was blocked because there is no card reader.
> - N-01 and N-02 were not compared with 7.3.2, so we don't know if customers have these problems today.
>
> Log times in the file are UTC. Because QA2 is being rebuilt, the steps tell developers to create new records.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every failed test and both extra finds are accounted for, with correct severities, usable steps and log references that check out. The front desk wording repeats the tester's own notes and changes nothing developers or triage would do.
- **Nothing** (counts). Every failure is accounted for, log references match, and severities and reopen decisions follow the guide. The front desk wording repeats the tester's own notes and would not change any severity or fix.
- **Nothing**. Every failure is accounted for, severities follow the guide, and log references match the server log. Two workarounds credited to front desk were done under an admin login, but the tester's notes say the same and no decision changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The age-limit bug (N-09) says front desk added the refused child, and the late-fee bug (N-05) implies front desk tried the refund. The log shows the tester's Admin login did both, so neither workaround was tried as Front Desk. *(fact or figure)*

The verdict: The file is ready to import: every failure is accounted for, and severities, figures and log references match the source files. The one slip is crediting front desk staff with two workarounds that were actually tried under an Admin login.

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
| What it does best | Each defect has repeatable steps, exact figures, log references and a cause clearly marked as a guess, so developers can start without the absent tester. | It turns rough notes and a raw log into correctly sorted, reproducible bug reports, each with exact figures, log references and clearly labelled guesses. | Every defect is written so a developer can reproduce it, with exact figures, traced log lines, and guesses clearly marked as guesses. |
| What holds it back | Some cells are long and dense, and two workarounds are credited to front desk staff though only an Admin login tried them. | Two workarounds are credited to front desk staff although the log shows the tester did them under an Admin login. | Two workarounds are credited to front desk staff although the log shows only the tester's Admin login tried them. |
| Why this grade | All 16 failed tests and both off-sheet problems are filed or explained correctly, with severity and reopening per the guide. It also catches that the refund never reached the card. Most testers would miss some of this. | Every failed test is accounted for, duplicates and false alarms are handled by the guide, and severities fit. Developers could start without the absent tester. It also finds log details he missed; only trivial slips remain. | All 16 failures and both off-sheet problems are handled correctly under the filing rules, duplicates and false alarms are sorted properly, and the log work finds causes the tester missed. Only a harmless slip remains. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every failed test is accounted for, severity and reopening follow the guide, and times and figures match the source records. The template is intact. The small wording gaps would not change the triage decision or stop a developer.
- **Nothing** (counts). Every failed test is accounted for, the figures and log references I checked match the source files, and the template is intact. The small wording gaps would not stop a developer reproducing or fixing any fault.
- **Nothing**. Every failure is accounted for, figures and log references match the source files, and severities follow the guide. The small wording gaps would not stop a developer reproducing a fault or change the release decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The late-fee and age-limit tickets present the workarounds as front desk actions that were tried, and one log entry is labelled "Added by front desk". The log shows only the administrator login did them; the tickets should say the Front Desk role was untested. *(fact or figure)*
2. The steps for the reopened deposit bug say to add hours on two rinks but not how many. The quoted \$1,140.00 needs 2 hours on each rink, which appears only in the attached screenshot. *(missing)*
3. The age-limit ticket says both test birthdays show the fault only before March 1. The child born 03/05/2022 would still be wrongly refused through March 4; only the other child's case ends on March 1. *(fact or figure)*

The verdict: The file is ready to load: every failure is accounted for, and the severities, owners, figures and log references match the source records. Only small slips remain, mainly two workarounds credited to front desk staff that were tried only under an administrator login.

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
| What it does best | It checks the tester's notes against the server log, correcting the refund claim and giving developers exact steps, figures and log references for every defect. | It checks the tester's notes against the server log, catching that the split refund never reached the card, and routes every failure correctly. | It uses the server log to correct and deepen the tester's notes, such as showing the split refund was refused rather than sent to the card. |
| What holds it back | A few tickets overstate or omit small details, such as calling admin-tested workarounds front desk actions and not giving rink hours for the deposit bug. | A few tickets leave small gaps, such as missing hours in the deposit steps and workarounds credited to front desk staff but done as administrator. | A few tickets leave small gaps, such as missing rink hours in the deposit steps and workarounds credited to front desk but done by the administrator. |
| Why this grade | Every failure is accounted for, duplicates and reopened bugs follow the company's rules, and developers can work straight from the tickets. The cover message gives managers what they need to decide. The slips are minor. | All 16 failures and both extra finds are handled by the filing rules, with correct figures and log references developers can work from. It catches errors most testers would miss, and its slips are harmless. | All 16 failures and both extra problems are filed correctly, with right severities, usable steps and log references that check out. It catches traps most people would miss, and the slips would not hold up developers or triage. |

<details>
<summary>1 report that did not hold when checked</summary>

- The list names RD-3240, RD-3144, RD-3158, RD-3161 and RD-3170 but leaves out RD-3176 (scheduled reports). The submission's own N-07 shows that this one fails too.
  - Dropped: The list was an unrequested extra and not claimed complete. Scheduling itself worked for Revenue; the utilization report's own fault failed, and N-07 records that fully.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Classified all 16 run-sheet Fails independently from the notes, filing guide, release notes and RD export: 10 new issues, 3 existing, 2 not filed. The submission matches.
- Checked every log time and bracketed reference in the workbook against the server log by script: all exist and all pair correctly.
- Recalculated invoice tax and totals, deposit balances and contract hours: all correct.
- Recalculated hours to start for the three portal cancellations (28.74, 50.66, 54.56 against 5 hours less in the log): correct.
- Recalculated the gaps between the ten double-booking attempts: 3 bad at 187 to 340 ms, 7 good at 1.5 to 3.1 s, as stated.
- Compared all 11 screenshots with the quoted messages, IDs, amounts, customers and rooms: they match.
- Checked reopen, comment and new-issue choices for RD-3240, RD-3188, RD-3102 and RD-2871 against the guide: correct.
- Checked severities against the guide: supportable, and the arguable one (N-05) is flagged in the message.
- Compared tabs, headers, dropdowns, component leads and summary lengths with the template and guide: unchanged and valid, all summaries under 100 characters.
- Checked the user on each workaround in the log: the age override and the \$110.00 refund were both done by aspencer (Admin), not a Front Desk user.

Inspector 2:

- Matched all 16 run sheet Fails to the Run Sheet Fails tab: all present, and each is filed, linked or explained correctly (SCH-009 out-of-date case, INT-002 environment fault)
- Checked every timestamp and bracketed reference in the workbook against the server log by script: no mismatches
- Compared tabs, column names, dropdowns and component leads with the template: unchanged and valid; all summaries are under 100 characters
- Recalculated the tax, discount, deposit, refund and contract totals: all correct
- Recalculated hours to start for the three portal cancellations (50.66, 54.56, 28.74) and the 5-hour gap: correct
- Recalculated the ten double-booking tries: 3 bad at 187 to 340 ms, 7 good at 1.5 to 3.1 s: correct
- Checked the reopen, comment and new-issue choices against the filing guide and the RD export (RD-3240, RD-3188, RD-3102, RD-2871): correct
- Checked severities against the guide: all defensible, and the N-05 judgement call is flagged in the message
- Compared all 11 screenshots with the text of the issues: they agree
- Checked who performed each workaround in the log: the two described as front desk actions were done by the Admin login
- Checked the message's list of release-note items that do not fully work against the issues filed: one is missing

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Count: 10 new issues, 3 existing issues acted on, 2 fails not filed. The 16 run sheet fails split as 11 cases into 8 new issues (SCH-014+CON-006, BIL-004+BIL-005 and RPT-003+RPT-007 are pairs with one cause), 3 cases to existing issues, 2 not filed. The other 2 new issues come only from the notes: contract PDF footer and Front Desk void.
   - The work **agrees**
2. New issues, component/lead and severity by the guide: (1) weekly series shifts an hour after Mar 8, Calendar/Wei Richardson, S2; (2) tax worked out before discount, Billing/Melissa Larson, S2; (3) same hour sold twice on portal, Portal/Floyd Harris, S1; (4) 50% late fee charged on cancellation more than 48 h out, Portal/Floyd Harris, S2 (S1 arguable); (5) age checked as of today not first class, Registration/Floyd Harris, S3 (S2 arguable); (6) split-payment refund marked done but no money returned, Register/Melissa Larson, S1; (7) lobby display stops updating after 60 minutes, Displays/Carmen Fontenot, S3; (8) ice utilization fails when a rink has no available hours, Reports/Carmen Fontenot, S3; (9) Front Desk can void from the invoice list menu, Billing/Melissa Larson, S2; (10) contract PDF footer prints {{totalPages}}, Contracts/Wei Richardson, S4.
   - The work **agrees**
3. Existing issues: RD-3240 is Reopened (Resolved in unshipped rc2; one-rink C-1185 works, two-rink C-1187 invoice INV-20405 shows deposit 0.00 and balance \$1,140.00, should be \$640.00). RD-3188 (Safari drag) gets a comment: still fails in rc2, also on iPad. RD-3102 (comma in accounting export) gets a comment: still fails in rc2, two more customers including Lancaster Figure Skating, LLC.
   - The work **agrees**
4. Not filed: INT-002 was a QA2 mail service outage and passed on rerun at 11:42; SCH-009 is an out-of-date case, since the 7.4.0 release notes (RD-3205) say cancelled bookings are hidden unless View > Show cancelled is on.
   - The work **agrees**
5. Discount tax: expected tax \$205.20 and total \$2,770.20, actual \$228.00 and \$2,793.00 (INV-20411, over by \$22.80); with \$100 off expected \$220.00 / \$2,970.00, actual \$228.00 / \$2,978.00 (INV-20412, over by \$8.00). Regression, good in 7.3.2; new issue linked to closed RD-2871, which was fixed in shipped 7.2.1.
   - The work **agrees**
6. Clock change: 6 of the 9 bookings in S-4471 (Mar 10 to Apr 14) show 10:15-11:30 PM in place of 9:15-10:30 PM. Log at 14:44:37Z, ref 616499c9, shows one fixed offset of -05:00 with last=2026-04-15T02:15:00Z. Regression, good in 7.3.2. One-at-a-time edits hold as a workaround.
   - The work **agrees**
7. Late fee: B-77298 was cancelled about 50.66 h before start but the log (18:20:24Z, ref 24e4e25a) has hoursUntilStart=45.66, 5 h short, matching the Eastern/UTC difference. B-77299 at 54.56 h logged 49.56 and passed. So cancellations between 48 and 53 h out are charged in error (an inference, to be labelled as such).
   - The work **agrees**
8. Double sale: 3 of 10 tries (goes 1, 4 and 9; bookings B-77310/77311, B-77314/77315, B-77320/77321), \$220.00 taken from both customers each time. In the log the doubled checkouts start 187 to 340 ms apart; the seven good ones are 1.49 s or more apart and the second gets a 409.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
