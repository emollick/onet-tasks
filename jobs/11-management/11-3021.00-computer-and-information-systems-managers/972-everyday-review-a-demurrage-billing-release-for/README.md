# Review a demurrage billing release for approval

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › everyday assignment for O\*NET task 972

> **O\*NET task:** Review and approve all systems charts and programs prior to their implementation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a marine terminal's revised billing flowchart, programs and test results before go-live, then complete the approval form with findings and a decision. |
|:---|:---|
| Employer (invented) | Norris Cut Marine Terminals, Inc., Miami, FL |
| To hand over | Completed review and approval form (Word) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Gutierrez, Vice President and Chief Information Officer <jgutierrez@norriscutmarine.com>  
> **To:** Adaeze Delgado, Manager, Application Systems <adelgado@norriscutmarine.com>  
> **Cc:** Zachary Burns; Kavita Owens  
> **Date:** Tuesday, May 19, 2026, 8:42 AM  
> **Subject:** REL-26-031, demurrage release DMG 4.2: review and approval
>
> Ms. Delgado,
>
> Mr. Burns submitted the demurrage release yesterday. Please complete your review under Standard SD-07 and return the form to me by close of business on Thursday, May 21.
>
> The release carries Revision 13 of Item 340, which takes effect on June 1. It consists of the system chart, the table and rate script (DMR205), the assessment program (DMR210) and the posting procedure (DMR220). The requested window is Saturday, May 30.
>
> Please complete Part B of the attached SD-07F in full: the checklist, your findings, any retesting you require, and a disposition for each item and for the release as a whole. Mr. Burns and Ms. Owens will work directly from your findings, so each one should give the exact location and the correction you require. Where a finding affects what a customer would be billed, please include a short example with dates and dollar amounts, as Ms. Knight will read the form as well.
>
> Ms. Knight has also asked whether the May 30 window will hold. Please answer that in section B5. If it is at risk, state what it would mean for June billing to stay on the current version until the next window.
>
> Please return one file, the completed form in Word, with Part A left as submitted. Type your name and the date in the signature block.
>
> Attached:
>
> - SD-07F_REL-26-031.docx (form, Part A completed)
> - SD-07_Review_and_Approval_Standard.pdf
> - FS-DMG-042_Demurrage_Spec.docx
> - SC-DMG-07_System_Chart.pdf
> - DMR205.sql, DMR210.py, DMR220.sql
> - DMG42_Test_Results.xlsx
>
> Thank you.
>
> Judith Gutierrez  
> Vice President and Chief Information Officer  
> Norris Cut Marine Terminals, Inc., Miami, Florida

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DMG42\_Test\_Results.xlsx](inputs/DMG42_Test_Results.xlsx) · Excel workbook, 18 KB
- [DMR205.sql](inputs/DMR205.sql) · SQL code, 3 KB
- [DMR210.py](inputs/DMR210.py) · Python code, 12 KB
- [DMR220.sql](inputs/DMR220.sql) · SQL code, 5 KB
- [FS-DMG-042\_Demurrage\_Spec.docx](inputs/FS-DMG-042_Demurrage_Spec.docx) · Word document, 41 KB
- [SC-DMG-07\_System\_Chart.pdf](inputs/SC-DMG-07_System_Chart.pdf) · PDF, 10 KB
- [SD-07F\_REL-26-031.docx](inputs/SD-07F_REL-26-031.docx) · Word document, 40 KB
- [SD-07\_Review\_and\_Approval\_Standard.pdf](inputs/SD-07_Review_and_Approval_Standard.pdf) · PDF, 65 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SD-07F\_REL-26-031.docx](output/SD-07F_REL-26-031.docx) · Word document, 48 KB

SD-07F\_REL-26-031.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SD-07F_REL-26-031.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SD-07F_REL-26-031.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Ms. Gutierrez,
>
> The completed SD-07F for REL-26-031 is attached. **The release is returned.** I recorded 15 findings, 11 of them Class 1. The system chart is approved with conditions; DMR205, DMR210 and DMR220 are each returned. Part A is as submitted.
>
> **Findings that affect billing**
> - **Wrong tariff revision:** DMR210 picks the revision by gate-out date, not discharge date. A 40' high cube discharged May 26 and out June 8 would be billed \$1,450 instead of \$935.
> - **Terminal holds in free time:** these are miscounted, and the error can go either way.
> - **Containers dropped without notice:** flat racks, open tops, containers with "N/A" in contract days, and inactive customers would get no invoice and no exception.
> - **Double invoicing:** restarting the job after posting, as the instructions direct, invoices the whole day again.
> - **Backout:** it leaves Revision 13 in the tables, so the old program would overbill.
>
> **Password:** DMR210 contains the BILLING batch password in clear text, and it went out with this package. Please treat it as disclosed.
>
> **May 30 window (for Ms. Knight):** It will not hold on this submission. It stays open only if a complete, retested and accepted package reaches me by noon on Wednesday, May 27, which I do not expect. Plan on June 6, with resubmission by noon on June 3.
>
> **June billing on the current version until June 6:** The effect is small.
> - Containers discharged by May 31 are billed correctly.
> - At tariff free time, only reefers discharged from June 1 and out by June 5 are underbilled, by \$335 at most. Containers with short contract free time would be short \$15 to \$35 a day.
> - DMR205 must not be run ahead of the programs.
>
> **Limits of the review**
> - I ran DMR210 4.2.2 against the QA test units, using tariff tables built from the specification. I read DMR205 and DMR220 but did not run them.
> - The current 4.1.0 source was not in the package. The form asks Mr. Burns to report by Friday, May 22, whether the password, dropped-customer and double-invoice faults are already in production.
> - Two points need confirming: whether the production stage table has the new date columns, and whether AR410 prints them on the invoice.
>
> The signature block is dated May 19.
>
> The file is `output/SD-07F_REL-26-031.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is complete and signed, and Part A is unchanged. It catches the serious faults, gives exact places and fixes, and its billing examples check out. It returns the release correctly and answers the May 30 question clearly.
- **Nothing** (counts). The form is complete and signed. It catches the serious faults with exact locations, corrections and dollar examples. The figures I checked against the rules hold up, and it clearly answers whether the May 30 date will hold.
- **Nothing**. The form is complete and signed, with Part A unchanged. It catches the serious billing, security and recovery faults, gives exact locations and fixes, its dollar examples check out, and it answers the May 30 question clearly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The completed form correctly returns the release. It finds every serious billing, posting, password and backout fault, with exact locations, workable corrections and dollar examples that recompute correctly. It also answers the May 30 question clearly, and no real mistakes were found.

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
| What it does best | It catches every serious billing, posting, password and backout fault, with exact line numbers, correct dollar examples and workable fixes. | It finds every serious billing, posting, security and backout fault, with exact line numbers, workable fixes and dollar examples that check out. | It finds every serious billing, posting, backout and testing fault, with exact line numbers, correct dollar examples and fixes the programmer can act on. |
| What holds it back | The findings table is dense, and a possible missing staging-table column that could stop the installation is rated only as minor. | The findings and retest tables are dense, so the billing director must pick her points out of technical detail. | The findings table is dense, and the possible missing staging-table columns are classed as minor though they could stop the release in the window. |
| Why this grade | It correctly rejects the release, shows in dollars how customers would be misbilled, tells staff exactly what to fix and retest, and answers the May 30 question clearly. Most experienced managers would miss some of these faults. | The form is complete and correctly returns the release. The billing examples I recalculated were right, fixes are specific, and the May 30 question gets a clear answer with June's cost. Most reviewers would miss several of these faults. | The form is complete and returns the release for the right reasons. The dollar examples I recalculated are correct, and the May 30 question gets a clear answer with June billing effects. Most experienced managers would miss several of these faults. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form is complete, catches the serious billing, password and backout faults, and answers the window question. The billing examples I recalculated were right. One finding is graded too low, but that script is already sent back and the check is still ordered.
- **Nothing** (counts). The form is complete and signed. It catches the serious faults, and the dollar examples I recalculated are right. It also answers the window question clearly. One finding graded too lightly changes nothing, because that script is already being sent back.
- **Nothing**. The form is complete, catches the serious faults, gives exact fixes and correct dollar examples, and answers the window question. One finding is graded too mildly, but the script is already returned and the check is still ordered.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Finding 10 is graded minor (Class 2), yet it says an unconfirmed table layout could make an installation step fail. The review standard makes missing evidence Class 1. The script is already returned and the check is still required, so nothing changes. *(reasoning or advice)*

The verdict: A thorough, dependable review: it rightly returns the release, pinpoints every serious billing, posting, password and backout fault with correct dollar examples, and answers the May 30 question clearly. The only flaw is one finding graded less serious than the standard requires, with no effect on the outcome.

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
| What it does best | It catches every serious billing, double-posting, password and backout fault, with exact line numbers, correct dollar examples and workable fixes. | It finds every serious fault in the release, giving exact line numbers, correct dollar examples and fixes the programmers can act on directly. | It finds every serious billing, posting and backout fault, with exact line numbers, workable corrections and dollar examples that check out. |
| What holds it back | The tables are dense, and the unconfirmed stage-table layout is graded minor although it could stop the installation. | The possible missing stage-table columns are graded minor although they could stop the installation, and the findings table is dense for a billing reader. | The possible missing stage-table columns are graded minor although they could stop the installation, and the findings table is dense for a billing reader. |
| Why this grade | The form is fully completed and the release rightly returned. Faults are pinned to exact lines with correct billing examples, retests have expected results, and the May 30 question gets a clear answer. Most managers would miss some of this. | It rightly sends the release back, proves each billing fault with correct sums, sets precise retests, and clearly answers the May 30 question. Most experienced managers would miss some of these faults or explain them less exactly. | The review correctly stops a release that would misbill customers, proves each fault with checked examples, tells staff exactly what to fix, and answers the date question clearly. Most experienced managers would miss several of these faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent day-by-day rating model from FS-DMG-042 and recomputed every billing example in findings 1, 2, 3, 4, 6, 7 and 8. All dates, days and dollar amounts agree.
- Ran the rating code of DMR210 4.2.2 on the same examples. It gives the wrong amounts the form says it gives (\$1,450, \$640, \$160).
- Ran the DMR210 main routine on a flat rack and on a contract-days value of N/A. Both were dropped: units read 1, all other counts 0, no exception, return code 0, as finding 4 says.
- Recomputed the expected results for retest cases TC-15, TC-16, TC-21 to TC-26 and TC-29. All are correct, including the \$9,285.00 control total.
- Recomputed the parallel run: 58 units, 33 with charges, \$54,210.00 and one E03. This agrees with finding 7 and TC-34.
- Compared Revision 12 and Revision 13 for every discharge and gate-out pair from 06/01 to 06/05, with tariff and short contract free time. Only reefers differ at tariff free time, \$335 at most, and short contracts differ by \$15 to \$35 a day, as B5 says.
- Checked the 06/12 dry example in B5: \$1,450 due, \$560 billed, short \$890. Correct.
- Checked cited line numbers, chart symbols and test-sheet rows against DMR205, DMR210, DMR220, the chart and the workbook. All point to the right place.
- Looked at both chart sheets. Symbol 12 has no No exit and TerminalCalendar is not shown. Sheet 2 is complete and matches the specification.
- Checked all 15 Revision 13 rates, free days and effective dates in DMR205 against specification section 4. They agree, so 'Met' on 4.7 is right.
- Checked classes, dispositions, window dates and resubmission deadlines against SD-07 sections 5 to 7. The release is correctly returned, and 06/06 with a 06/03 noon deadline is right.
- Compared the Part A XML with the form supplied. It is identical.
- Checked the message against the form: 15 findings, 11 of them Class 1, and the same amounts and dates. They agree.
- Viewed form pages 2, 3, 5 and 8. They are readable, with no overlap or cut-off text, and the signature block is complete.

Inspector 2:

- Compared Part A of the submitted form with the input form, cell by cell: unchanged. All Part B sections are filled in.
- Ran DMR210.py against tariff tables built from the specification, plus an independent day-by-day rating from BR-02 to BR-08. Every dollar example in findings 1, 2, 3, 4, 6, 7 and 8 and in B5 reproduces.
- Recomputed the expected results for TC-21 to TC-26 and TC-29, and the corrected TC-15 and TC-16 dates: all correct.
- Parallel run sheet: 58 units, 33 invoices, \$54,210. System test: 23 lines, \$19,165. Both match the form.
- Checked the cited line numbers for DMR205, DMR210 and DMR220: they point to the right code.
- Checked DMR205 rates, free days and effective dates against specification section 4: all agree, so 4.7 'Met' is right.
- Viewed both chart sheets: symbol 12 has no No exit, TerminalCalendar is not shown, and sheet 2 is complete, as the form says.
- Tested every size and free-time combination discharged from 06/01 and out by 06/05: at tariff free time only reefers are affected, \$335 at most. Tier 1 shortfall is \$15 to \$35 a day.
- Checked the windows and Wednesday-noon deadlines, the dispositions against SD-07 section 6, and the message's counts (15 findings, 11 Class 1): consistent with the form.
- Looked at pages 2 to 8 of the form: nothing clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release disposition is Returned. DMR210 and DMR220 each have Class 1 findings, and SD-07 section 6 gives the release the lowest item disposition. DMR205 can be approved as a script: its 15 Revision 13 rates, free days and dates all match FS-DMG-042 section 4. The chart has documentation gaps: sheet 1 does not show TerminalCalendar, which DMR210 reads, and decision symbol 12 has no 'No' exit. These are Class 2, so Approved with conditions fits; Returned is defensible if the missing exit is classed as a control gap.
   - The work **differs, and the work is right**: Release Returned and chart conditional agree. DMR205 changed after testing and no case covers it, so Returned follows SD-07.
2. DMR210 line 193 picks the tariff by processing date (gate-out), but BR-02 and chart symbol 40 require the discharge date. Containers discharged by May 31 and gated out from June 1 are billed on Revision 13. Example: 40' dry discharged 05/26/2026, out 06/09/2026. Program: 4 free days, 8 charge days, \$1,720. Correct on Revision 12: 5 free days, last free day 06/02, 7 charge days, 5 x \$140 + 2 x \$235 = \$1,170. Overbilled \$550. TC-01 (June/June) and TC-09 (May/May) do not exercise the crossover.
   - The work **agrees**
3. DMR210 lines 198-200 subtract held calendar days from the charge days instead of extending free time (BR-06, chart symbols 44-47). Example: 40' dry discharged 06/08/2026, terminal hold 06/12 only, out 06/19. Program \$1,180 (6 days); correct last free day is Monday 06/15, 4 charge days, \$640. Charge dates on the lines are also wrong when a hold applies, even where the amount is right: TC-15 output ends 06/17 for a container charged through 06/19. Only holds after free time were tested.
   - The work **agrees**
4. DMR210 lines 285-288, added in 4.2.2 on 05/15, catch every error, write only a log warning and continue. Units with no published rate (flat racks, open tops, about a dozen a month) no longer reach DMGEXC as E03 and are in no count, so BR-09 and BR-10 fail and they go unbilled. System test and business acceptance (05/11 to 05/13) were on 4.2.1, so TC-14's pass does not apply to the version submitted. Full regression on the corrected version and new acceptance are required.
   - The work **agrees**
5. DMR220 has no check that a visit or date is already invoiced, and ARInvoice.VisitKey is not unique. Rerunning after a commit, as form section A5 (restart at step 010) and the program header both instruct, creates a second set of invoices, contrary to BR-11 and SD-07 4.5. The test workbook's Coverage sheet says the second posting was not run.
   - The work **agrees**
6. DMR220's inner join to active ARCustomer rows (line 85) silently drops containers whose bill party is missing or inactive. E04 is never written, and nothing compares the posted amount with the control record after the join, contrary to BR-09 and BR-10. The check at step 2 of the procedure only compares the stage tables with the control record. No test case covers E04.
   - The work **agrees**
7. DMR210 line 41 holds the database password in source, contrary to SD-07 4.6. It must move to the credential vault and the password must be changed. The backout plan (A4) restores only the two programs and leaves DMR205 in place. Because 4.1 reads tariff rows where EffTo is null, it would then bill Revision 13 rates. The backout must delete the Revision 13 rows and reopen Revision 12, and deal with the added ARInvoiceLine columns (SD-07 4.12).
   - The work **agrees**
8. Window: to keep May 30, the corrected, retested and re-accepted release must be complete by 12:00 Wednesday 05/27/2026, with Memorial Day on 05/25 in between, so it is at risk. The next window is Saturday 06/06, with resubmission by 12:00 on 06/03. Staying on 4.1 until then is low risk: May discharges remain correctly on Revision 12, and the first Revision 13 charge day is 06/04 for reefers and 06/06 for dry. Only reefers discharged 06/01 or 06/02 and gated out 06/04 or 06/05 would be underbilled (40' reefer discharged 06/01, out 06/05: \$265 against \$600), which Billing can correct by hand. Terminal hold credits stay manual.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
