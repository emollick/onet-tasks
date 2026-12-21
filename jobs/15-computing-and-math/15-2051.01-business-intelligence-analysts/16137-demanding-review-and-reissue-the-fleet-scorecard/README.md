# Review and reissue the fleet scorecard design

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 16137

> **O\*NET task:** Create or review technical design documentation to ensure the accurate development of reporting solutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a draft technical design for an equipment rental scorecard, issue the version to build from, and work out control figures to test it. |
|:---|:---|
| Employer (invented) | Hawk Ridge Equipment Rental, Duluth, MN |
| To hand over | Technical design v1.0 (Word), control figures workbook (Excel) and one-page cover note (Word) |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 38) |
| Left for a person after the AI | **30 minutes**, so 98.5% of a person's time is saved (three judges: 20 minutes, 30 minutes, 40 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Priya Rojas  
> **From:** Donna Kennedy  
> **Date:** Tuesday, April 21, 2026  
> **Subject:** Fleet Utilization Scorecard, over to you
>
> Hi Priya,
>
> Thank you for taking this on. I'm out from tomorrow for my knee and won't be reachable, but I'm glad the scorecard is going to you.
>
> Jacob has sent his technical design, v0.7. He starts building from it on Monday the 27th, and he builds what's on the page. Please give it a full technical review against the requirements and what Joyce, Hector, Sara and Vincent have told us, then issue the version he builds from. Where something needs to change, change it in the document. You have my authority to settle design questions. Anything that belongs to the business should go to them.
>
> By end of day Friday, please hand over three things:
>
> 1. **The technical design, v1.0 (Word).** Complete, so Jacob can work from it alone, with tables, load steps, measures, security and tests. Include a short record of what you changed from v0.7 and why.
> 2. **March 2026 control figures (Excel).** The scorecard measures by branch and for the company, worked from the two RentLedger extracts Tunde pulled, so Jacob has firm numbers to check his build against. Show enough of the working that he can trace a difference.
> 3. **A cover note to Joyce and Sara (Word, one page).** What they're getting, and what you need from them or Vincent. Neither of them reads SQL.
>
> Everything I have is in the folder: the requirements, my workshop notes, Jacob's design, the RentLedger data guide, the extracts from April 8 and April 17, Sara's March revenue accounts, the last Excel scorecard, and two email threads that came in last week.
>
> The tools are settled: the RentLedger replica, Azure SQL and Power BI Pro. Please don't spend time on alternatives.
>
> Jacob is good to work with and he'll be happy to have a clear answer. There's a tin of my ginger cookies in the second drawer. They're yours.
>
> Thank you, truly.
>
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Branch\_Scorecard\_2026-03.pdf](inputs/Branch_Scorecard_2026-03.pdf) · PDF, 3 KB
- [FUS\_Business\_Requirements\_v1.1.pdf](inputs/FUS_Business_Requirements_v1.1.pdf) · PDF, 68 KB
- [FUS\_Technical\_Design\_v0.7.docx](inputs/FUS_Technical_Design_v0.7.docx) · Word document, 150 KB
- [GL\_revenue\_accounts\_2026-03.xlsx](inputs/GL_revenue_accounts_2026-03.xlsx) · Excel workbook, 9 KB
- [RE\_February\_numbers\_moved.eml](inputs/RE_February_numbers_moved.eml) · email, 2 KB
- [RE\_nightly\_load\_window.eml](inputs/RE_nightly_load_window.eml) · email, 2 KB
- [RentLedger\_data\_guide.xlsx](inputs/RentLedger_data_guide.xlsx) · Excel workbook, 10 KB
- [RentLedger\_extract\_2026-04-08\_close.xlsx](inputs/RentLedger_extract_2026-04-08_close.xlsx) · Excel workbook, 1.6 MB
- [RentLedger\_extract\_2026-04-17.xlsx](inputs/RentLedger_extract_2026-04-17.xlsx) · Excel workbook, 1.8 MB
- [Workshop\_notes\_2026-03-26.docx](inputs/Workshop_notes_2026-03-26.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FUS\_Control\_Figures\_2026-03.xlsx](output/FUS_Control_Figures_2026-03.xlsx) · Excel workbook, 606 KB
- [FUS\_Cover\_Note\_Joyce\_Sara.docx](output/FUS_Cover_Note_Joyce_Sara.docx) · Word document, 38 KB
- [FUS\_Technical\_Design\_v1.0.docx](output/FUS_Technical_Design_v1.0.docx) · Word document, 410 KB

FUS\_Cover\_Note\_Joyce\_Sara.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FUS_Cover_Note_Joyce_Sara.docx, page 1" width="300"></a>

FUS\_Technical\_Design\_v1.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="FUS_Technical_Design_v1.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Priya, the technical design v1.0, the March control figures and the cover note are ready. The cover note goes out under your name, so please read it before you send it.
>
> **What changed in the design**
> - v0.7 would have given wrong figures. Its data was weekly, it ended rent at check-in, it dropped sold machines, and it counted the rent twice when a machine was swapped. It also let every branch manager see every branch.
> - All of that is corrected, and Appendix C gives each change and the reason.
> - The February argument is settled by keeping two answers for a closed month. The closed figure is frozen, and bonuses are paid on it. The corrected history sits beside it.
> - The report should be ready at 5:37 am. That relies on step times from Jacob's v0.7 test, so he needs to time it again in the first week.
>
> **March figures**
> - Rent agrees with Sara's ledger to within a cent on every account, in every branch: \$3,548,992 in total.
> - Company time utilization is **50.8%**, against 56.4% on the Excel scorecard. Most of the drop comes from stopping rent at the call-off, as the signed requirements say.
>
> **What needs your attention**
> 1. **The bonus gate.** On the Excel scorecard all seven branches met 48% in March. On the new measure four would. This is Vincent's decision, before the April letters go out. The design keeps 48% until he says otherwise.
> 2. **The April close.** Please ask Tunde now for an extract on the evening Sara closes April, probably around 8 May. If the build runs late, that close can't be rebuilt without it.
> 3. **Other answers needed.**
>    - **Joyce:** the managers' names and sign-ins.
>    - **Vincent:** the January and February letter figures, and whether March was paid on the Excel scorecard. I assumed it was.
>    - **Sara:** her April close date, and whether she wants ledger figures shown for older months.
>
> **What has not been tested**
> - I ran the main load queries on both extracts in a test database, and they reproduce the control figures.
> - Nothing has been run on Azure SQL. The month-end lock, the nightly run procedure and the Power BI measures have not been run at all.
> - Jacob should expect to fix some syntax, but the rules should stay as written.
> - He should test March against the two extracts, not the live replica, because March keeps being corrected there.
>
> Files are in output/:
> - FUS_Technical_Design_v1.0.docx
> - FUS_Control_Figures_2026-03.xlsx
> - FUS_Cover_Note_Joyce_Sara.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The rules, March figures and cover note are sound and match the ledger. But the developer builds exactly what is written, and two required company figures have no formula and one test would fail a correct build.
  - Add the missing formulas for company fleet cost and company rental revenue, in both the closed and corrected versions, and list them for the main scorecard page. (15 minutes)
  - Correct the February to March company fleet cost in acceptance test T9 from \$151,188,802 to \$151,188,793, so that a correct build passes. (5 minutes)
- **30 minutes** (counts). The rules, load steps, security and March figures are sound, and rent matches the ledger. But the developer builds only what is written, and two required scorecard items lack formulas and one test would wrongly fail.
  - Add the missing formulas for company fleet cost and company rental revenue, as closed and as corrected, and list them on the scorecard page. (15 minutes)
  - Correct the February to March company fleet cost in test T9 to \$151,188,793, so a correct build does not fail. (5 minutes)
  - Bring the time of the last good load into the report model and give the formula that shows it on the scorecard page. (10 minutes)
- **40 minutes**. The rules, March figures and cover note are sound, and rent matches the ledger. But the developer builds exactly what is written, and the design has a few small gaps and one wrong test figure to fix first.
  - Add the missing company formulas for fleet cost and rental revenue, in both the closed and corrected halves, and list them for the main scorecard page. (15 minutes)
  - Correct the February to March company fleet cost in test T9 to \$151,188,793, so a correct build does not fail. (5 minutes)
  - Fix the claim that any failed step can be repeated by 5:50: retry the data copy table by table, or say a full repeat misses 6:00. (10 minutes)
  - Bring the load log's last successful finish time into the report and add the formula that shows it on the scorecard page. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The main scorecard page must show company figures beside each branch for all measures. The design defines them only for the two utilization percentages, so company fleet cost and company rental revenue have no formula for the developer to build. *(missing)*
2. Acceptance test T9 gives February to March company fleet cost as \$151,188,802. The extracts give \$151,188,793. The test allows only \$1 of difference, so a correct build would fail and the developer would hunt for a fault that isn't there. *(fact or figure)*
3. The design says repeating any single failed step still finishes by 5:50 am. Repeating the 27-minute data extract would finish at about 6:04, after the 6:00 yard call the report must be ready for. *(reasoning or advice)*

Slips that would do no harm:

1. The scorecard page is meant to show the time of the last good load. The log table holding that time is not brought into the report model and no formula is given, so the developer must fill the gap. *(missing)*
2. The design says the whole report model is under half a million rows. The tables it imports come to roughly 550,000. That is still far inside the 1 GB limit, so the design choice stands. *(fact or figure)*

The verdict: A strong, thorough redesign: the March figures check out against the source data and match the ledger to the cent. Before building starts, it needs two missing company figures added, one wrong test number corrected and an over-optimistic retry claim fixed.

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
| What it does best | It finds and fixes the old design's serious faults, and its March rent agrees with the ledger to within a cent in every branch. | It finds and fixes the draft design's serious faults, and its March rent matches the ledger to the cent in every branch. | It finds and fixes the design's serious faults, then proves the new rules by matching March rent to the ledger within a cent. |
| What holds it back | The main page lacks formulas for company fleet cost and company revenue, and the claim about recovering from a failed extract is wrong. | The scorecard page lacks formulas for company fleet cost and revenue, and one acceptance test carries a figure \$9 out that would fail a correct build. | Company fleet cost and revenue have no formulas for the main page, and one acceptance test carries a figure that would fail a correct build. |
| Why this grade | The developer can build from this, the March figures are traceable, and the bonus problem is raised clearly. The missing formulas, a \$9 test error and one wrong timing claim are quick fixes that most professionals' versions would exceed. | The developer can build from it, the March figures are proven against the accounts, and the bonus problem is raised plainly. The missing formulas, the \$9 test error and the optimistic retry time are quick fixes. | The developer can build from it, the March figures tie to the accounts and can be traced, and the cover note raises the bonus question plainly. The errors are real but small and quickly fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt March M1, M2 and OEC on rent by branch from both extracts: every branch and company figure in set A and set B matches
- Rebuilt rent by day, by owning branch and writing branch, from both extracts: set A rent earned is \$3,553,958.34, less \$4,965.97 credits = \$3,548,992.37, and set B is \$3,488,110.66. Both match the workbook
- Ledger figures typed on 'Ledger tie' against Sara's accounts: all 28 match, and differences are within a cent
- Excel scorecard figures against the PDF and the check-in step (55.9%): match
- Late call-offs: 473 keyed on existing rows, 57 and 26 stamps unmoved, 11 reversed, 51 in March with 21 on Hibbing machines: all confirmed
- April to 17 April: Duluth, Ashland and Brainerd are above 48%, so three of seven is right
- P3 (373 rentals, \$382,896.51), P4 (126 and 110 machines, 17 for Grand Rapids), the T8 swap line and \$3,643,724.45 invoiced: confirmed
- T9 two-month figures: utilization 50.41% and dollar utilization 27.49% confirmed. Fleet OEC does not match
- Nightly timing: 27 + 12 + 13 minutes from 4:45 gives 5:37, as stated. The retry claim does not hold
- Read the SQL, measures, roles and page specs against the requirements: rules are sound, but P1 lacks two company measures
- Looked at page images of the design, the cover note and the workbook's main sheets: readable, and the cover note is one page

Inspector 2:

- Rebuilt March set A and set B from the two RentLedger extracts with my own code: M1, M2, M3, M4, rank and rent written match the Control sheet for every branch and the company.
- Rebuilt ledger accounts 4010, 4011, 4012 and 4019 by writing branch: all 28 agree with Sara's print to within a cent; total \$3,548,992.37.
- Rebuilt the Excel scorecard (four Fridays, check-in, home branch now, sold machines out) and the next step on 'Old to new': both columns match for every branch.
- Late-keying counts are right: 473 call-offs keyed, 57 with no CONTRACT\_LINE stamp, 26 with neither stamp, 11 reversed lines, 51 late March call-offs, 21 of them on Hibbing machines.
- P3 and P4 counts are right: 373 rentals, 3,882 days, \$382,896.51, 110 machines; Grand Rapids 95 rentals and 17 machines.
- Test T8 is right: \$1,832.68, \$3,332.14 and \$3,643,724.45.
- Test T9: time utilization 50.41% and dollar utilization 27.49% are right; the fleet OEC figure is wrong.
- Appendix C effects (\$226,000 swap double count, \$112,000 sold-machine rent, 5.1 points for check-in) reproduce from the extracts.
- The cover note's 'three of seven' for April to date is right (Duluth, Ashland and Brainerd). The note is one page and its table matches the workbook.
- Read the T-SQL, DAX, role filters, first-load steps and lock logic by eye: no logic error found in the load, close or security rules. Not run on SQL Server.
- Checked the nightly timing: 27 + 12 + 13 minutes from 4:45 gives 5:37, as stated. The retry claim does not hold for the extract step.
- Looked at both figures and the rendered pages: readable, and they match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONTROL FIGURES, MARCH 2026 (31 days)<br>Method for time utilization: convert UTC times to Central time. For each day take every OWN or LSE machine with in\_service\_date on or before the day and no disposal\_date on or before the day. Branch is the last TRANSFER received before midnight; if none, the from\_branch of the first transfer; if no transfers, current\_branch. A machine is on rent if out\_ts is before midnight at the end of the day and off\_rent\_ts is blank or at or after that midnight. Divide the sum of on-rent cost by the sum of fleet cost over 31 days.
   - The work **agrees**
2. At close (April 8 extract), time utilization, average fleet cost, revenue by owning branch, revenue by writing branch, dollar utilization, rank:<br>Duluth 58.33%, \$43,768,119, \$1,165,009, \$1,191,026, 31.34%, 1<br>Superior 51.18%, \$27,922,090, \$648,581, \$633,910, 27.35%, 2<br>Cloquet 44.69%, \$15,825,590, \$348,358, \$361,139, 25.92%, 5<br>Hibbing 50.07%, \$17,627,717, \$409,124, \$379,973, 27.33%, 3<br>Grand Rapids 44.37%, \$15,164,205, \$312,578, \$356,072, 24.27%, 6<br>Ashland 37.31%, \$5,913,269, \$117,796, \$127,255, 23.45%, 7<br>Brainerd 48.63%, \$24,036,226, \$552,513, \$504,583, 27.07%, 4<br>Company 50.81%, \$150,257,216, \$3,553,958, \$3,553,958, 27.85%
   - The work **differs, and the work is right**: Work's closed revenue includes -\$4,966 prior-period credits, matching Sara's ledger total; it also shows \$3,553,958 separately.
3. With corrections (April 17 extract), time utilization, revenue by owning branch, revenue by writing branch, dollar utilization, rank:<br>Duluth 57.49%, \$1,148,471, \$1,177,444, 30.90%, 1<br>Superior 50.52%, \$641,432, \$627,473, 27.05%, 2<br>Cloquet 44.46%, \$346,604, \$358,782, 25.79%, 6<br>Hibbing 45.92%, \$382,477, \$352,555, 25.55%, 4<br>Grand Rapids 44.70%, \$312,696, \$350,833, 24.28%, 5<br>Ashland 37.78%, \$118,113, \$126,598, 23.52%, 7<br>Brainerd 46.95%, \$538,318, \$494,425, 26.37%, 3<br>Company 49.71%, \$3,488,111, \$3,488,111, 27.33%<br>Average fleet cost is the same in both. A few branches rise slightly because a late-entered swap brought in one of their machines. March revenue falls by \$65,848 after close. That amount belongs to April in the ledger.
   - The work **agrees**
4. Method for revenue: take RENT lines, spread each amount evenly over bill\_from to bill\_to (both included), credits too. Add days on the line in March with no invoice, at rate\_amt divided by 1, 7 or 28. Days on a line run from the out date to the day before call-off, or at least one day. Each day goes to the machine most recently sent out on the line by the end of that day. Leave out RR machines (\$123,404, ledger 4020). Of the \$3,553,958 at close, \$600,310 was not yet invoiced. The total agrees to ledger accounts 4010, 4011 and 4012 in every branch. Account 4019 (-\$4,966) is for earlier months and is not part of March.
   - The work **differs, and the work is right**: Same method, but it keeps account 4019 in closed revenue, following Sara's rule that late corrections go in the month found.
5. WHAT COMMON SLIPS GIVE (company time utilization, close): Fridays only 52.3%; ending rent at return 55.9%; times left in UTC 51.3%; re-rent included 51.9%. Using today's branch leaves the company at 50.8% but moves Hibbing to 56.0% and Ashland to 44.3%. Invoiced rent in the month is \$3,643,724. Joining invoices to ASSIGNMENT on contract and line makes it \$3,842,887.
   - The work **agrees**
6. CORRECTIONS BETWEEN EXTRACTS THAT TOUCH MARCH: 62 in all. 16 call-offs stamped on both tables (the draft's load catches only these). 26 call-offs with no change to either modified\_ts, 19 of them on Hibbing contracts. 9 swaps entered late, stamped on ASSIGNMENT only. 11 check-outs removed from both tables. The draft misses 46; using ASSIGNMENT's own stamp still misses 37. Posted invoice lines did not change, so loading those by POSTED\_TS is sound. Counts within two or three of these are fine, as are counts given as rows (the 9 swaps are 18 rows).
   - The work **agrees**
7. LOAD WINDOW: 4:45 to 6:00 is 75 minutes. Less 12 (Azure SQL) and 13 (Power BI) leaves 50, or 600,000 rows at 12,000 a minute. All tables total about 841,000 rows, or 70 minutes. All but invoices total about 319,500 rows, or 27 minutes, leaving room for new invoice lines or even a long trailing read of them. Also acceptable: reading keys only to find removed rows, plus a full read of ASSIGNMENT and CONTRACT\_LINE for recent or open rentals, plus a full reload on Sunday, as long as late call-offs with no stamp are caught before the month is closed. A full reload on Sunday alone, with the draft's nightly load, is half credit at most.
   - The work **agrees**
8. SECURITY: several designs are acceptable. The company table must hold company totals only. Rank must be worked out before the model is secured. For P3, a separate table with one row for each viewing branch is the cleanest. An either-branch rule directly on the main revenue table needs care, because a manager's own totals must not then pick up part of another branch's revenue. Managers can save personal bookmarks as Viewers.
   - The work **agrees**
9. CLOSED MONTHS: the locked copy can be at branch and month level or machine and day level. It can only begin with months closed from now on; an answer that says older months have no locked copy, and that the April 8 extract can serve for March, is better than one that is silent. Making the closed or the live view the default is the worker's choice if it is stated.
   - The work **agrees**
10. GATE AT 48%: old scorecard, all seven met it. New definition at close: Duluth, Superior, Hibbing and Brainerd (four). After corrections: Duluth and Superior only. March was paid or not on the old basis; April is the first month on the new report. The note should leave the gate to Vincent.
   - The work **agrees**
11. OLD SCORECARD LESS NEW FIGURE AT CLOSE, points: Duluth 2.8, Superior 4.6, Cloquet 3.9, Hibbing 13.8, Grand Rapids 7.9, Ashland 12.1, Brainerd 3.8, company 5.6.
   - The work **agrees**
12. MODEL SIZE: about 2,450 machines times 1,200 days is 2.9 million rows with four or five small columns. Even at 100 bytes a row with no compression it is under 300 MB. Any reasoned estimate well under 1 GB is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Fleet count. The draft (sections 4.1, 4.2, R3, 6.2, 6.3) counts on Fridays, ends rent at return, uses today's branch and drops sold machines. The requirements say every calendar day, call-off, and the branch that held the machine. The daily table was rejected on size, which is wrong because Power BI compresses such rows heavily. A professional moves to a daily table built from TRANSFER, disposal dates and OFF\_RENT\_TS. TRANSFER is not even in the draft's source list.
- Revenue. The draft uses invoice date, the writing branch and a join that repeats swapped lines (section 4.3, 6.4, R6, A2). The workshop notes say revenue is earned by day, each day belongs to the machine on the job, and an owning yard's cost should be set against what its machines earn. The ledger stays with the writing branch. A professional builds a row per line per day with both branches, adds unbilled days, and uses owning branch for dollar utilization and writing branch to agree to the ledger.
- Load. Assumption A1 can only be disproved by comparing the two extracts. The obvious repair, using ASSIGNMENT.MODIFIED\_TS, still misses late call-offs from the dispatch board and removed check-outs. Tunde's email gives the numbers that show a full read of everything takes 70 minutes and does not fit in 50, while everything except invoices does. With the draft's load, or the obvious repair, Hibbing would read 49.9% when the corrected figure is 45.9%.
- Security. The draft's company and rank measures look right to anyone with full access and fail silently for branch managers. Contributors bypass row security. USERELATIONSHIP cannot be used on a table held by row security. Page P3 must show a row to two managers, which neither a single branch filter nor two filters together will do. The fixes affect each other, so they have to be designed together.
- Closed months. The requirements say corrections show in the report, Vincent says the paid figure never moves, Hector wants the true history, and Sara wants agreement to a ledger she will not reopen. The draft rebuilds 13 weeks each night. A professional keeps a locked copy at close and a live view, and explains the bridge to the ledger. March is a live example: Hibbing and Brainerd met the 48% gate at close and fall below it after corrections.
- Acceptance and the gate. The draft's test T2 asks the build to match the old scorecard within 1 point. A right build misses it in all seven branches. The same gap means the 48% gate, set from old scorecards, is harder to meet under the new definition. The worker should replace the test and put the gate to its owner.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | March time utilization as it stood at the April 8 close is right for every branch. | Control workbook shows, from the April 8 extract, within 0.2 point each: Duluth 58.3%, Superior 51.2%, Cloquet 44.7%, Hibbing 50.1%, Grand Rapids 44.4%, Ashland 37.3%, Brainerd 48.6%, company 50.8%. Average fleet cost (OEC) is within 0.5%: company \$150.26 million, Duluth \$43.77 million, Hibbing \$17.63 million. |
| c2 | 7 | March time utilization is also given with later corrections, and the movement since close is shown. | From the April 17 extract, within 0.2 point: Duluth 57.5%, Superior 50.5%, Cloquet 44.5%, Hibbing 45.9%, Grand Rapids 44.7%, Ashland 37.8%, Brainerd 46.9%, company 49.7%. The movement from close is shown, with Hibbing the largest fall (about 4.2 points). |
| c3 | 10 | March rental revenue is earned by day, includes unbilled days, and is shown by owning branch. | April 8 basis, own fleet only, within 0.5%: company \$3,553,958. By branch that owned the machine: Duluth \$1,165,009; Superior \$648,581; Cloquet \$348,358; Hibbing \$409,124; Grand Rapids \$312,578; Ashland \$117,796; Brainerd \$552,513. It also shows revenue by writing branch agreeing to ledger accounts 4010+4011+4012 (Duluth \$1,191,026; Hibbing \$379,973; Brainerd \$504,583). |
| c4 | 6 | March dollar utilization uses owning-branch revenue and a 365-day year. | April 8 basis, within 0.2 point: Duluth 31.3%, Superior 27.3%, Cloquet 25.9%, Hibbing 27.3%, Grand Rapids 24.3%, Ashland 23.5%, Brainerd 27.1%, company 27.8%. The v1.0 measure scales by 365 over the days in the chosen period, so quarter and year to date also work. |
| c5 | 9 | Fleet table is daily, with each machine's branch that day, and the size worry is answered. | v1.0 replaces the Friday table with one row per machine per day. Branch comes from transfer history (sending branch until checked in), not today's branch. Sold machines stay in for days before sale. On rent ends at call-off, not return. It rejects the 1 GB worry with reasoning: about 3 million narrow rows compress to roughly 100 to 300 MB or less. |
| c6 | 8 | Revenue table is one row per contract line per day, without double counted swaps or missing open rentals. | v1.0 spreads each rent line over its billed days, adds days out and not yet billed at rate divided by 1, 7 or 28, and gives each day to the one machine on the job that day. It carries both owning and writing branch. It states that joining invoices to ASSIGNMENT on contract and line repeats revenue for swapped lines (about \$199,000 too much on March invoices). |
| c7 | 10 | Nightly load catches unstamped corrections and removed rows, and is shown to fit the time window. | Uses the two extracts to disprove assumption A1: 26 March call-offs were keyed later with no stamp change on either table, 9 swaps stamped only ASSIGNMENT, and 11 check-outs were removed. v1.0 reads contracts and assignments in full (or an equal method that catches all three) and deletes missing rows. Arithmetic shown: 75 minutes less 12 and 13 leaves 50, or 600,000 rows; all tables but invoices take about 27 minutes. |
| c8 | 8 | Branch managers get true company figures and rank, without seeing other branches. | Explains that Power BI row security applies before measures run, so ALL(DimBranch) would show a manager only his or her own branch as the company, and rank 1. v1.0 uses a separate company-only table with no security and ranks worked out before load and secured by branch. Managers become Viewers (or app users), because Contributors bypass row security. |
| c9 | 7 | Access works for shared and double roles, and both managers can see cross-branch rentals. | A user-to-branch table replaces the single ManagerUPN, covering Adaeze Shaw's two branches and the assistants at Duluth and Hibbing. Page P3 works for both sides: for example one row per viewing branch, or an either-branch rule on a separate table. It drops USERELATIONSHIP onto the secured DimBranch, which fails under row security, and does not secure two branch tables at once, which would hide the row from both managers. |
| c10 | 8 | Design keeps the closed figure fixed, also shows the corrected one, and explains how each agrees to the ledger. | v1.0 saves a locked copy of each month at Sara's close and never rebuilds it; bonus and rank are paid from it. A live view takes corrections, for Hector. Both are labelled. It states that only the closed copy agrees to that month's ledger, and later changes (\$65,848 less for March) must be added to the month they are found in for that month to agree. |
| c11 | 4 | Acceptance tests no longer use the old scorecard and would catch the real failures. | T2 is replaced by the new control figures, with the reason: the old scorecard is 2.8 to 13.8 points higher by branch because it uses Fridays, return dates and today's branch, so a right build would fail. Tests are added for signing in as a branch manager (not only Joyce) and for a removed or late-keyed rental. |
| c12 | 3 | Parts of the draft that were already right are left alone. | v1.0 keeps all of these: down machines in fleet cost, finance-leased machines in, re-rent out, conversion with AT TIME ZONE 'Central Standard Time' (SQL Server adjusts it for daylight time), and new invoice lines by POSTED\_TS or an equally safe read. None is reported as an error. |
| c13 | 5 | v1.0 is one consistent document that a developer could build from without asking. | Table definitions, diagram, load steps, source-to-target list, measures, pages, refresh times and tests all describe the same new design. No trace of FactFleetWeek, Friday dates, RETURN\_TS as end of rent, or the old role is left in force. Keys and the meaning of one row are stated for every new table. Change record gives reasons. |
| c14 | 5 | Cover note tells Joyce and Sara what will look different and asks the right owners to decide. | One page in plain words. It says utilization will read lower than managers are used to (company 50.8% against 56.4%), that the 48% gate was set on the old basis, and that for March seven branches met it before and four do now. It asks Vincent or Joyce to confirm or reset the gate before April bonuses. It does not change the gate itself. |

Fatal mistakes:

- v1.0 still counts fleet on Fridays only, or still ends a rental when the machine is returned, so every utilization figure Jacob builds is wrong.
- The control figures are copied from the old March scorecard, or are invented and cannot be traced to the extracts.
- There is no complete v1.0, only a list of comments on v0.7, so Jacob has nothing to build from on Monday.
- The design as written would let branch managers see every other branch's figures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
