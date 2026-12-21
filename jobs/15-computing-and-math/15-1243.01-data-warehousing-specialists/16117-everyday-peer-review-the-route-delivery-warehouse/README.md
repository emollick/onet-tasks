# Peer review the route delivery warehouse release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16117

> **O\*NET task:** Review designs, codes, test plans, or documentation to ensure quality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a contractor's data warehouse code and test results against the approved design and company standards, then complete the peer review record with findings and a decision. |
|:---|:---|
| Employer (invented) | Brays Point Linen & Uniform Service, Houston, TX |
| To hand over | Completed peer review record (Excel workbook) |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Layla Spencer, Sabine Fork Data Partners  
> **To:** Priya Jordan, Brays Point Linen & Uniform Service  
> **Date:** Tuesday, September 15, 2026, 9:34 AM  
> **Subject:** R26-09B ready for your review (at last!)
>
> Hi Priya,
>
> Hope the new puppy is letting you sleep. The route delivery release is finally ready for peer review, so here's the whole package: the design spec, Abebe's three SQL scripts, and Yuki's test plan with her results. Beatriz and Kelly have already approved the spec, so take that as settled. I also put in your standards v3.2 and a blank review record. I numbered it PR-2026-031, shout if that's taken.
>
> What I need back is the review record filled in, as Excel: the front sheet with your decision, the checklist, and the findings. Same as last time, Abebe works straight from the Findings tab, so please give him the line numbers, and where it's a code fix put the actual SQL in the "Required change" column. That saved us about three rounds of email in June. If a test is missing, just say what the test should do and Yuki will write it. No separate write-up needed, and leave the two author columns for us.
>
> Oh, before I forget: Yuki came up 6 lines short on TC-07 and wasn't sure if it matters. She marked it Pass but would like your view, so could you cover that in the record too?
>
> It's a read-through this time. The dev server is down for patching until Monday, so there's nothing to run anything against. The production stage counts you asked about are at the back of the spec.
>
> Could I have it by end of day Thursday, the 17th? Kelly is holding Saturday the 26th for deployment, and Abebe has all of next week free for fixes.
>
> Thank you!! And the kolaches last week were wonderful, please tell whoever brought them.
>
> Layla

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BPL\_DW\_Development\_Standards\_v3.2.pdf](inputs/BPL_DW_Development_Standards_v3.2.pdf) · PDF, 10 KB
- [PR-2026-031\_Peer\_Review\_Record.xlsx](inputs/PR-2026-031_Peer_Review_Record.xlsx) · Excel workbook, 11 KB
- [R26-09B\_01\_tables.sql](inputs/R26-09B_01_tables.sql) · SQL code, 7 KB
- [R26-09B\_02\_load\_procs.sql](inputs/R26-09B_02_load_procs.sql) · SQL code, 14 KB
- [R26-09B\_03\_mart\_view.sql](inputs/R26-09B_03_mart_view.sql) · SQL code, 2 KB
- [R26-09B\_Design\_Spec\_v1.3.docx](inputs/R26-09B_Design_Spec_v1.3.docx) · Word document, 42 KB
- [R26-09B\_Test\_Plan\_and\_Results.xlsx](inputs/R26-09B_Test_Plan_and_Results.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PR-2026-031\_Peer\_Review\_Record.xlsx](output/PR-2026-031_Peer_Review_Record.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Layla,
>
> The review record for R26-09B is filled in. The decision is **Rework and re-review**, with 9 Critical, 11 Major and 2 Minor findings.
>
> **TC-07:** Yuki's 6 lines do matter, and the test is a Fail. It isn't timing. Those lines have items that aren't in the item master, and the load drops them when it should use ItemKey -1. Production stage has 22 lines like that. Finding 13 covers the test and finding 6 the fix.
>
> **The two most serious findings**
> - **Ticket lines are joined without the plant (finding 5).** Houston and Corpus Christi share 4,912 ticket numbers, so those tickets would pick up each other's lines. Testing used Houston data only, so it couldn't show this.
> - **The view bills \$0.00 for practically every site (finding 9).** The loss percentage is calculated with whole-number division. In Yuki's own evidence, 6 of the 8 sites shown should be billed, \$4,911.82 in total.
>
> **For Abebe:** every code fix has its line numbers and replacement SQL. Findings 1 and 2 are one edit. Findings 3 and 7 must go in together, and finding 8 needs the SQL from finding 4. None of the SQL has been run on SQL Server, so please treat it as untested until DEV is back.
>
> **The 26th is at risk.** The code fixes are short, but Beaumont and Corpus Christi data has to be loaded to DEV and every test run again. To leave a day for the re-review, the package would need to be back by Thursday the 24th. Please let Kelly know.
>
> **A question for Beatriz and Kelly, not a finding:** the spec doesn't say what happens when a missing item is keyed later. Its lines stay at ItemKey -1 with no loss value unless the ticket is touched again, so that loss is never billed. Is that acceptable?
>
> **Still blank:** date reviewed, hours spent and reviewer sign-off are for Priya to complete, and Kelly's line is for Kelly. The two author columns are empty, as you asked. I couldn't check whether PR-2026-031 is already taken.
>
> The file is `output/PR-2026-031_Peer_Review_Record.xlsx`.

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

- **Nothing**. The review catches the serious faults, gives usable fixes with correct line numbers, answers the question about the six missing lines and reaches the right decision. One check figure is a cent low, which changes nothing anyone does.
- **Nothing** (counts). The review finds the serious faults, gives correct line numbers and usable fixes, answers the TC-07 question and reaches the right decision. One check figure is a cent low, which changes nothing. Priya only needs to sign and date it.
- **Nothing**. It finds the real faults in the code and tests, gives correct line numbers and usable fixes, answers the TC-07 question and reaches the right decision. The one-cent slip in a check figure changes nothing anyone does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Findings 9 and 20 give site 104051's August bill as \$1,930.96 and the six-site total as \$4,911.82. The spec's formula gives exactly \$1,930.965, which rounds to \$1,930.97, for a total of \$4,911.83. The check figure is one cent low. *(fact or figure)*

The verdict: A thorough, accurate review: it catches every serious defect in the scripts and tests, gives line numbers and usable SQL, rightly fails TC-07 and sends the release back for rework. The only slip is one expected billing figure, and its total, a cent low.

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
| What it does best | It finds all the serious load and billing defects, each with correct line numbers and SQL the developer can paste in directly. | Finds all the serious code defects and gives exact line numbers, production impact and ready-to-paste SQL that fits together across findings. | It finds every serious load and billing defect, with correct line numbers and ready-to-paste SQL that accounts for how the fixes depend on each other. |
| What holds it back | The Findings tab is dense, some fixes depend on one another, and one hand-worked check figure is a cent low. | The Findings tab is dense, findings 1 and 2 repeat the same SQL, and one hand-worked check figure is a cent low. | Some Findings cells are dense, date reviewed and hours are left blank, and one hand-worked check figure is a cent low. |
| Why this grade | It catches every defect that would corrupt data or bill customers wrongly, gives working fixes, and proves the six missing lines are a real fault. Most experienced reviewers would miss a few of these or explain them less fully. | It catches every fault that would misbill customers, gives the developer usable fixes, settles the six missing lines as a real failure, and reaches the decision the standards require. Most reviewers would miss something or explain less. | The review catches all the faults that would corrupt data or bill customers nothing, gives the developer exact fixes, and explains the six missing lines correctly. Most experienced reviewers would miss a few of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The review finds the serious faults, gives correct line numbers and workable fixes, answers the TC-07 question and reaches the right decision. One example bill is a cent out, which changes nothing anyone will do.
- **Nothing** (counts). The review catches the serious faults, gives correct line numbers and usable fixes, and answers the missing-lines question. The one-cent slip is in an illustrative figure already described as likely to move, so it changes nothing.
- **Nothing**. The record finds the real defects, gives correct line numbers and workable replacement code, answers the TC-07 question and reaches the right decision. The one-cent slip is in an illustrative figure and changes nothing anyone does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The expected August bill for site 104051 is given as \$1,930.96. The exact figure is \$1,930.965, which rounds to \$1,930.97, so the six-site total should be \$4,911.83, not the \$4,911.82 in the record and message. *(fact or figure)*

The verdict: A thorough, accurate review: it finds every serious defect, gives usable replacement code with correct line numbers, and rightly fails the six-line shortfall test. The only slip is one expected billing figure, and the total built on it, being a cent low.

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
| What it does best | It catches all the planted-deep load, view and test defects, each with exact line numbers and replacement SQL Abebe can paste in. | It finds every serious load and billing defect, with exact line numbers and replacement SQL that fits the delivered scripts and works together. | Finds every serious loading and billing defect, with correct line numbers and ready-to-paste SQL, and explains which fixes depend on each other. |
| What holds it back | Findings cells are dense and long, and one expected August bill is a cent too low. | One expected test figure is a cent low, and the replacement SQL is untested, which the record says openly. | The Findings tab is dense, with some cut-off file names, and one expected billing figure is a cent out. |
| Why this grade | It finds every serious fault in the code and tests, explains the six missing lines correctly, gives usable fixes and the right decision. Most experienced reviewers would miss one or two of these; the only error is one cent. | It catches all the faults that would lose, duplicate or misbill deliveries, proves the six missing lines are a real failure, and gives the developer ready-to-paste fixes. Most reviewers would miss one or two. | It catches all the faults that would corrupt data or bill customers nothing, settles the six-line question with evidence, and gives the developer usable fixes. Most reviewers would miss a few of these or the links between fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reviewed the three scripts independently against standards v3.2 and spec v1.3 before opening the record: 9 wrong-data defects, the float column, the missing fact unique constraint, 2 naming/header slips and the test gaps. All are in the record, and I found no defect it misses.
- Checked every cited line number and test-plan row against the delivered files: all correct.
- Read each replacement SQL block in place, alone and combined (1/2, 3/7, 4/8, 6): commas, semicolons, aliases and declarations fit, and each does what the standard requires. Read only, not run on SQL Server.
- Worked through decimal precision and scale for the finding 9 fix with lines 43-48: the spec section 6 example gives 3.11 and 218.08.
- Recalculated billing from E-12: 374.92, 1,930.96, 604.59, 487.38, 1,003.17 and 510.80, total 4,911.82. 6 of 8 sites are over their allowance and 104388 is 1.20%. All match.
- Recalculated the HOU/CCT ticket overlap: 318602 to 323513 is 4,912 numbers, and extra lines come to about 68,200 as an upper bound. Matches.
- TC-07: the E-07 shortfall of 6 lines and 48 pieces is all in the NULL category, so the missing-item cause and the Fail verdict are right.
- Severities and decision against std 9.2 and 9.3: consistent. COUNTIF totals are 9, 11, 2 and 22.
- Checklist: all 25 answers agree with the code, and every No has a correct finding number.
- Compared the form with the blank: no template text changed, dropdowns intact, author columns and sign-offs left blank as asked.
- Dates in the message (Thursday the 24th, Saturday the 26th, DEV back Monday) are right, and its counts match the workbook.
- Rendered the pages at high resolution: no clipped or overlapping text in the parts checked.

Inspector 2:

- Reviewed all three scripts, the test plan and the results against spec v1.3 and standards v3.2 before opening the record: every defect I found is in it, with no false findings and none missing
- Checked every cited script line number against the delivered files: all correct
- Read each replacement SQL block in context for syntax, column scope, commas, decimal precision and dependencies between fixes: sound. Not run, because no SQL Server was available here
- Recalculated billable loss from E-12: 6 of 8 sites over allowance, \$4,911.82 in total, and each site figure matches
- Recalculated the HOU/CCT ticket overlap: 318602 to 323513 is 4,912 numbers, about 68,000 extra lines, as stated
- TC-07: 6 lines and 48 pieces, all in the NULL category. The cause given (inner join to the item dimension) and the Fail verdict are right
- Severities and decision against standards 9.2 and 9.3: 9 Critical, 11 Major, 2 Minor, Rework and re-review is correct, and the COUNTIF totals agree
- Checklist: all 25 answers and their finding cross-references agree with the scripts and the findings
- Required tests 8.2a to 8.2g compared with the test plan: every gap is reported, with a workable description of the test to add
- Form compared with the blank template: labels, dropdowns and formulas intact, author columns left empty as asked
- Rendered the pages at high resolution: no clipped or unreadable text in the main findings columns
- Message compared with the record: counts, dates and finding numbers agree, and Thursday the 24th is the correct weekday

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision is 'Rework and re-review', because Critical and Major findings are open (standard 9.3). The reviewer does not hand back edited scripts, and leaves the author columns blank.
   - The work **agrees**
2. Critical findings in usp\_Load\_FactDeliveryLine (file 02), part 1. (1) Lines 291-292 join ticket lines on TICKET\_NO only. The key is plant plus ticket (BR-01, std 6.2). HOU (310574-323513) and CCT (318602-325805) ranges overlap by 4,912 numbers, so tickets with the same number pick up each other's lines. Fix: add l.PLANT\_CD = t.PlantCd. (2) Lines 293-294 inner join DimLinenItem, which drops lines for items not in the master (BR-06, std 6.3). Fix: LEFT JOIN, ISNULL(li.ItemKey,-1) at line 274, and ISNULL(...,0) on weight and replacement cost at lines 284, 287 and 288. (3) Lines 295-297 look up the site with IsCurrent = 1. Fix: t.DeliveryDate BETWEEN cs.RowStartDate AND cs.RowEndDate (BR-04, std 6.3).
   - The work **agrees**
3. Critical findings in usp\_Load\_FactDeliveryLine (file 02), part 2. (4) Line 268 keeps only status D and C when building #Tickets, and the delete at lines 301-304 uses #Tickets, so a ticket voided or reopened after loading stays in the fact (BR-08, std 6.4; 203 such voids in the profile). Fix: take all changed tickets with their status, delete on all of them, and insert only D and C. (5) Lines 322-324 set the watermark to SYSDATETIME(). Stage is extracted from 01:15 and the load starts at 02:00, so tickets changed in between are skipped for good (BR-15, std 6.5). Fix: use MAX(LAST\_UPD\_DTM) of the tickets read, and leave the watermark unchanged if there were none.
   - The work **agrees**
4. Critical findings in usp\_Load\_DimCustomerSite (file 02). (6) Lines 89-92 compare with &lt;>, so NULL to value and value to NULL are missed for RouteNbr and LossAllowancePct (std 5.2). A newly entered allowance would stay NULL, be treated as 0 and lead to overbilling. (7) The same test leaves out PriceGroupCd, which the spec lists as Type 2 (BR-02). One EXISTS (SELECT the five s. columns EXCEPT SELECT the five d. columns) fixes both. (8) Line 96 closes the old version on @LoadDate, the same day the new one starts at line 114, so versions overlap, as evidence E-03 shows. Fix: DATEADD(day, -1, @LoadDate) (std 5.3). This has to be fixed together with the as-of lookup or tickets on the change date will load twice. Severity of (7) and (8) may reasonably be argued as Major.
   - The work **agrees**
5. Critical finding in the view (file 03, line 27): QtyLost / NULLIF(QtyDelivered, 0) \* 100 is integer division, so LossPct and BillableLossAmt come out as 0 for nearly every site (BR-12, BR-13, std 7.1). Fix: 100.0 \* sm.QtyLost / NULLIF(sm.QtyDelivered, 0). Evidence E-12 shows it: six of the eight sites are over their allowance but show 0.00. Correct examples are 104006 at 2.20% and \$374.92, and 104051 at 4.00% and \$1,930.97. The eight rows should total \$4,911.83.
   - The work **differs, and the work is wrong**: Same defect and fix, but site 104051 is exactly 1,930.965, which rounds to 1,930.97; the work says 1,930.96.
6. Table and header findings. Major: LossValueAmt is float at file 01 line 89, spec says decimal(12,2) (std 3.1, 3.2). Major: FactDeliveryLine (file 01, lines 73-104) has no unique constraint on PlantCd, TicketNbr, LineNbr (std 4.2). Minor: index idx\_fact\_site at file 01 line 111 should be IX\_FactDeliveryLine\_SiteKey (std 2.3). Minor: the view in file 03 has no header comment block (std 2.5).
   - The work **agrees**
7. TC-07 must be marked Fail, and the 6 lines do matter. It is not timing. In E-07 the whole difference, 6 lines and 48 pieces, is in the NULL category, meaning items that are not in RT\_ITEM. They are lost by the inner join to DimLinenItem. The expected result after the fix is 41,872 lines and 1,913,406 pieces, with the 6 lines at ItemKey -1. Standard 8.3 allows no tolerance.
   - The work **agrees**
8. Other test findings, all Major. Test data is HOU only, so the ticket number clash could not show (std 8.1). TC-09 rerun was not run (std 8.3). Missing tests under 8.2: Type 2 changes for HomePlantCd, PriceGroupCd and LossAllowancePct, NULL to value and back for RouteNbr and LossAllowancePct, and a date overlap check; unknown item; late fact; void or reopen after load; billable loss above the allowance (TC-13 covers only below). Checklist items that should be Yes: 4, 6, 7, 8, 9, 10, 14 and 20. All others are No.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
