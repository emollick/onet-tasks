# Review release SQL scripts against standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14658

> **O\*NET task:** Identify program deviance from standards, and suggest modifications to ensure compliance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check five database scripts for a title company's software release against its SQL coding standard, and record every deviation with corrected code. |
|:---|:---|
| Employer (invented) | Wornall Land Title Company, Kansas City, MO |
| To hand over | Excel workbook (completed standards review record) |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tiffany Thompson, QA Manager  
> **To:** Linh Wells, QA Analyst  
> **Date:** Tuesday, October 13, 2026, 8:12 AM  
> **Subject:** FW: Landmark 26.10 scripts ready for standards review
>
> Linh,
>
> Please do the standards review on these five scripts. Check all nine objects against DB-STD-004 Rev 3.1 and fill in the whole QA-FRM-011 form: the results page, the findings and the rule checklist. Write each proposed modification as code the developers can paste in. They will fix from your form, so don't open bug tickets.
>
> This is a read-through. Functional testing comes after the fixes, so you don't need to run anything.
>
> Save the form as QA-FRM-011_LMK_26.10.xlsx and send me that one file by end of day Wednesday. It goes to Marvin for the fixes and to Evelyn Drummond for the Change Board on Thursday morning.
>
> Thanks,  
> Tiffany
>
> ---------- Forwarded message ----------  
> **From:** Marvin Novak, Data Services  
> **To:** Tiffany Thompson  
> **Cc:** Keoni Oliver, Albert Rojas, Danielle Montgomery  
> **Date:** Monday, October 12, 2026, 4:20 PM  
> **Subject:** Landmark 26.10 scripts ready for standards review
>
> Tiffany,
>
> The 26.10 scripts are ready for QA. There are five files:
>
> - 01 and 02: positive pay (Keoni)
> - 03: second approver on large voids (Albert)
> - 04: trial balance sort and the outstanding check view (Albert)
> - 05: recording fee dates and the 1099-S extract (Danielle)
>
> The manifest has the object list, waivers on file, the existing columns the scripts use, and the current app settings. I've also attached the standard and a blank form.
>
> Deployment is Saturday, October 24. If we have the findings by Thursday, we can send corrected scripts back to you on Monday the 19th.
>
> Marvin Novak  
> Data Services, Wornall Land Title Company  
> mnovak@wornalllandtitle.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DB-STD-004\_TSQL\_Standard\_Rev3.1.pdf](inputs/DB-STD-004_TSQL_Standard_Rev3.1.pdf) · PDF, 133 KB
- [LMK\_26.10\_01\_PositivePay\_Tables.sql](inputs/LMK_26.10_01_PositivePay_Tables.sql) · SQL code, 4 KB
- [LMK\_26.10\_02\_PositivePay\_Build.sql](inputs/LMK_26.10_02_PositivePay_Build.sql) · SQL code, 3 KB
- [LMK\_26.10\_03\_VoidCheck.sql](inputs/LMK_26.10_03_VoidCheck.sql) · SQL code, 3 KB
- [LMK\_26.10\_04\_Escrow\_Reports.sql](inputs/LMK_26.10_04_Escrow_Reports.sql) · SQL code, 5 KB
- [LMK\_26.10\_05\_Closing\_Tax.sql](inputs/LMK_26.10_05_Closing_Tax.sql) · SQL code, 4 KB
- [LMK\_26.10\_Release\_Manifest.xlsx](inputs/LMK_26.10_Release_Manifest.xlsx) · Excel workbook, 12 KB
- [QA-FRM-011\_Standards\_Review\_Record.xlsx](inputs/QA-FRM-011_Standards_Review_Record.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QA-FRM-011\_LMK\_26.10.xlsx](output/QA-FRM-011_LMK_26.10.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tiffany,
>
> The standards review for Landmark 26.10 is done, and the completed form is attached. None of the five scripts can be deployed as submitted. Seven of the nine objects fail, `rpt.vw_OutstandingCheck` passes with one advisory, and `cls.ufn_RecordingFee_Get` passes.
>
> There are 47 findings: 42 required, 4 advisory, and 1 covered by waiver W-2026-03 (the trial balance cursor).
>
> **Most serious for the Change Board**
> - **Positive pay (Nos. 4, 9, 21):** full bank account numbers are copied into a new table that every login can read.
> - **Trial balance (Nos. 37, 40):** anything posted after midnight at the start of the period's last day is left out. The sort option is also open to SQL injection.
> - **Void check (Nos. 28, 29):** it can act on uncommitted data. Where a check number repeats, it can void the wrong check.
> - **1099-S extract (Nos. 42, 44, 46):**
>   - It will probably fail when run, because a table has no schema name.
>   - One hand-keyed form in the year would empty the extract.
>   - It writes full taxpayer IDs to a log that staff can read.
>
> I applied all the proposed code to copies of the scripts, except the cursor rewrite, which waits for the waiver to end. The changes fit together on a read-through, but nothing was run on SQL Server. Scripts 01 and 02 must be fixed and deployed together.
>
> **Questions for Marvin's team**
> 1. If two issued checks share a number, which one should be voided? I assumed the latest (No. 29).
> 2. Is `WORNALL\svc_escrow` in `role_lmk_app`? If the Disbursements screen uses that login and it isn't in the role, No. 25 will stop voids from working.
> 3. What date did Albert make the LMK-4427 change? The script doesn't show it, so No. 23 has a placeholder.
> 4. Does the trial balance now in production use the same date filter? If so, past reports may be missing last-day postings, and Escrow Accounting should know.
>
> **Outside the standard, so not on the form**
> - Two people voiding the same check at the same moment could still both post a reversal, even after the fixes.
> - A check printed after the nightly positive pay run would never be sent to the bank, because each run picks up only one issue date.
> - The 1099-S extract skips sellers with no proceeds amount and doesn't report them.
>
> I dated the review October 13. I also added short notes under the checklist and one above the findings.
>
> Linh
>
> Files are in /work/output:
> - QA-FRM-011_LMK_26.10.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All nine items were checked, the totals agree, and the fixes fit together. The one slip is in a note for after January; it names exactly what to remove, so a developer would handle it without trouble.
- **Nothing** (counts). All nine objects are checked, the counts agree, and the fixes for this release fit together. The one slip is in a note for after January 2027; it names the right variables and would fail visibly at once.
- **Nothing**. All nine items were checked, the problems found are real, and the fixes fit together. The one loose instruction is for after January, names exactly what to remove, and would not mislead a developer.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Finding 38, for use only after the waiver ends, says to remove two variables and cites lines 29-30. Line 29 also holds the DECLARE keyword the remaining variable needs, so deleting those lines whole breaks the procedure. The corrected line should be given. *(does not work)*

The verdict: The review is complete and accurate: all 47 rule breaches are recorded with correct results, and the replacement code for this release fits together. The only slip is a loosely worded clean-up note for a later release.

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
| What it does best | It records the rule breaks across all nine objects with correct line numbers and paste-ready fixes that fit together when all are applied. | It catches the rule breaks across all nine objects and gives paste-in fixes that work together, with correct line numbers and cross-references. | All 47 findings carry correct line numbers and paste-ready code, and the fixes are cross-referenced so they work together when all are applied. |
| What holds it back | Finding 38's post-waiver cleanup note would delete a line holding a keyword still needed, so that later fix needs correcting. | The fix held for after the waiver ends tells developers to delete a line that also carries a keyword still needed. | The after-waiver cursor fix tells the developer to delete lines 29-30, which would also remove the DECLARE keyword that is still needed. |
| Why this grade | All three form pages are complete and agree with each other. The fixes are real code, cross-referenced where they overlap, with sensible warnings about leftover permissions and missing settings. The one slip affects only a future change. | All three parts of the form are complete and agree with each other. The fixes are ready to use and warn of side effects. The one slip affects only code not needed until the waiver ends next year. | It catches every rule breach I could find, including subtle ones, and counts and results agree across all three pages. The code can be pasted in. The one slip affects only a fix not due until the waiver ends. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All nine objects are checked, the counts agree, and the fixes are pasteable and fit together. The one code slip sits in a fix nobody will use until a waiver ends, and any developer would spot it.
- **Nothing** (counts). All nine objects are checked, the faults found are real, and the fixes fit together. The one flawed instruction concerns code not for use until a waiver ends next year, so this release is unaffected.
- **Nothing**. The form is complete, its findings match the scripts and the standard, and the fixes fit together. The one faulty instruction is for code not to be used until a waiver ends next year, and would show up immediately.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Finding 38's replacement code for the trial balance loop says to delete lines 29-30. Line 29 also holds the DECLARE keyword that line 31 needs, so the procedure would not compile. The code is only for use after the waiver ends. *(does not work)*

The verdict: The review is complete and accurate: all 47 rule breaches are found, correctly rated, and given replacement code that fits together. The one slip is a deletion instruction in the postponed cursor rewrite that would stop that procedure compiling.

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
| What it does best | It finds the rule breaks across all nine objects and gives line-referenced replacement code that fits together when every fix is applied. | It finds the rule breaks across all nine objects and gives paste-in fixes that fit together, with line numbers and cross-references. | It records every rule breach by line number, with paste-in fixes that fit together and respect the waiver, the approval and the form's rules. |
| What holds it back | The replacement code for the waived cursor deletes a DECLARE keyword that is still needed, so it would not compile if pasted in later. | The deferred cursor rewrite tells developers to delete a line holding the DECLARE keyword, so that code would not compile as written. | The cursor rewrite for after the waiver ends tells the developer to delete a line holding the DECLARE keyword, so it would not compile. |
| Why this grade | The form is complete and reliable, with ready-to-paste fixes and correct handling of waivers and approvals. The message flags the gravest risks and useful open questions. The only confirmed slip affects code not needed until a waiver ends. | The form is complete, correctly scored and usable at once by developers and the Change Board. It catches subtle traps most reviewers would miss. The only confirmed slip is in code not needed until next year. | All nine objects are judged correctly, and developers can paste in the fixes. It catches traps many reviewers miss, such as a login permission surviving the fix. The one code slip affects only a later, optional rewrite. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all five scripts against all 31 rules before opening the form: I got the same 47 findings (42 required, 4 advisory, 1 waived), object by object.
- Object and script results: counts, Pass/Fail and deployability all follow rules 2.3, 2.4 and the manifest; 7 of 9 objects fail, as the message says.
- Line numbers: all cited lines match the scripts as submitted.
- Proposed code: traced each replacement into the scripts by hand. Column counts, commas, declarations, GO batches and shared lines (Nos. 2/3, 10/11, 30/31, 32/40) fit together. Not run on SQL Server.
- Positive pay fixes: the 8-column INSERT matches the SELECT once the account number and join are removed, and COMMIT now comes before the e-mail, inside TRY/CATCH.
- Trial balance fixes: half-open ranges, join, ClosedOn filter, sort allow-list and sp\_executesql parameter are right; the four allowed sort names match the manifest.
- 1099-S fixes: the NULL trap in NOT IN, schema name, last-four TIN and minimum from the setting are right; the result-set approval is correctly respected.
- Setting names, waiver W-2026-03 and its end date, developers, tickets and new/modified status match the manifest.
- Rule checklist: every D and W has a finding and every finding has a D or W; the NA entries I checked are defensible under 1.2, 1.3 and 7.3.
- Message claims: totals, finding numbers, and the three points outside the standard all hold against the code.
- Layout: rendered the workbook and looked at the pages; no code or text is cut off, and the form's drop-downs are intact.

Inspector 2:

- Reviewed all nine objects against DB-STD-004 independently before opening the form: 47 deviations (42 required, 4 advisory, 1 waived). The form has the same 47, by object and rule.
- Recounted required, waived and advisory findings per object, and the Pass/Fail results, against rule 2.3: all correct.
- Checked the line numbers of all findings against the submitted scripts: correct.
- Compared the rule checklist with the findings: every D and W has a finding, every finding has a D or W, and the NA entries are defensible.
- Traced the proposed code line by line onto scripts 01, 02, 03 and 05 (read only, no SQL Server available): column lists, deleted lines, TRY/CATCH, COMMIT order and shared lines fit together.
- Traced the proposed code onto script 04: the 26.10 changes fit together. The future cursor rewrite in No. 38 has one wrong delete instruction.
- Checked the waiver, the 8.2 approval, the AppSetting names and the sort column list against the manifest: correct.
- Compared the form with the blank template: no original labels changed, all sheets filled in, drop-down lists kept.
- Looked at page images 1, 2, 6 and 8, covering the results page, part of the findings and the checklist: readable, no clipped code seen.
- Checked the counts and finding numbers quoted in message.md against the form: they agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Totals: 47 findings (one per rule per object): 42 unwaived Required, 1 waived, 4 Advisory. Results: Fail for esc.PositivePayBatch, esc.PositivePayItem, esc.Disbursement, esc.sp\_BuildPositivePay, esc.VoidCheck, rpt.usp\_EscrowTrialBalance and tax.usp\_Form1099S\_Extract; Pass with advisories for rpt.vw\_OutstandingCheck; Pass for cls.ufn\_RecordingFee\_Get. Each script holds at least one failed object, so none of the five can be deployed as submitted (rule 2.4).
   - The work **agrees**
2. Script 01: PositivePayBatch 1 finding: 5.3 (lines 29, 38: BatchDate to DATE, SentOn to DATETIME2(0)). PositivePayItem 8: 3.3 (66, 82), 4.2 (64, 82), 4.4 (86, grant to public), 5.1 (74 MONEY), 5.4 (ModifiedBy and ModifiedOn missing, 76-78), 5.5 (70, no foreign key to esc.Disbursement), 5.6 advisory (70), 8.2 (71, full account number). Disbursement 2: 3.3 (92, unnamed default, should be DF\_Disbursement\_IsPositivePaySent) and 4.2 (91-92, no existence check).
   - The work **agrees**
3. Script 02, esc.sp\_BuildPositivePay, 11 findings: 3.2 (19, 105; rename such as esc.usp\_PositivePayBatch\_Build, since the object is new), 5.1 (29 FLOAT), 5.3 (21), 6.1 (44, INSERT without columns), 6.4 (61 DATEDIFF on IssuedOn), 7.1 (25, no XACT\_ABORT), 7.2 (33-97, no TRY/CATCH; 7.3 is not recorded separately), 7.4 (41 @@IDENTITY), 7.5 (91-95 mail before COMMIT), 8.2 (47), 8.3 (92, 93; use Mail.ProfileName and Mail.EscrowAccounting).
   - The work **agrees**
4. Script 03, esc.VoidCheck, 9 findings: 4.1 (no LMK-4427 history row, after 14), 4.2 (19-23 DROP and CREATE), 4.4 (109 login grant), 4.5 advisory (84-86), 5.2 (25, @CheckNumber INT should be VARCHAR(10)), 6.3 (44, 57 NOLOCK), 6.6 (40, TOP without ORDER BY), 7.3 (98-104, no error log, RAISERROR instead of THROW), 8.3 (65, 25000.00; use Escrow.VoidSecondApproverLimit). The non-standard name is not a finding because the object already exists (1.2).
   - The work **agrees**
5. Script 04, rpt.usp\_EscrowTrialBalance, 9 findings: 4.6 advisory (96), 5.1 (40-43 MONEY), 6.1 (91 SELECT \*), 6.2 (74-76 comma join), 6.4 (79 ISNULL on ClosedOn), 6.5 (68, 71, 78: entries after midnight on the last day are left out; use &lt; DATEADD(DAY, 1, @PeriodEnd)), 6.7 waived by W-2026-03 (46-86), 7.1 (after 28, no NOCOUNT), 8.1 (94, 96, 98; sp\_executesql with a parameter, and an allowed list plus QUOTENAME for the sort column). NOLOCK is allowed here under 6.3. rpt.vw\_OutstandingCheck has only 4.5 advisory (123).
   - The work **agrees**
6. Script 05: cls.ufn\_RecordingFee\_Get has no findings. tax.usp\_Form1099S\_Extract has 6: 4.3 (67, ClosingParty without cls), 6.4 (69 YEAR(); use a January 1 to January 1 range), 6.8 (72-74, NOT IN on nullable Form1099SLog.ClosingId; one hand-keyed form for the year would empty the extract; use NOT EXISTS), 7.1 (54, no XACT\_ABORT), 8.2 (84, full TIN in dbo.ProcessLog; the approval covers the result set only, so line 98 is fine), 8.3 (71, 600.00; use Tax.Form1099SMinimumProceeds).
   - The work **agrees**
7. The modifications must fit together: dropping AccountNumber from PositivePayItem means dropping it from the build procedure's INSERT and its BankAccount join; the INSERT needs a column list once the audit columns are added; a procedure rename also changes its GRANT; and mail moves after COMMIT. Clear Changes results = Y cases include 6.5 and 6.8, 6.6 in VoidCheck, 7.4, and 8.2 and the public grant in 4.4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
