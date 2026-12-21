# Complete the quarterly document library access review

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16237

> **O\*NET task:** Administer document and system access rights and revision control to ensure security of system and integrity of master documents.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review every access line and document check-out in seven controlled libraries, then prepare owner sign-off pages and a file that loads the corrections. |
|:---|:---|
| Employer (invented) | Balsam Gap Markets, Inc. (supermarket chain), Asheville, NC |
| To hand over | Excel review record (register, check-outs, seven sign-off pages) and CSV bulk access load file |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anthony Reed, Manager, Document Control  
> **To:** Document Control, EDMS Administration  
> **Date:** Tuesday, September 15, 2026, 8:12 AM  
> **Subject:** FW: Q3 access review, controlled libraries
>
> John's message is below. Please complete the Q3 review for all seven libraries against DC-STD-006 Rev E. The exports were pulled yesterday and every owner has replied. The load runs Friday, September 18, at 6 p.m.
>
> I need two files by end of day Thursday:
>
> 1. **ACR-2026Q3_Review.xlsx**, the review record as section 7 of the standard sets it out: the register, the check-outs, and one sign-off page per library. Each sign-off page must print on a single sheet. I will send them to the owners for signature on Friday morning, so they have to make sense to someone who has not seen the register.
> 2. **ACR-2026Q3_Load.csv**, in the format in Fairlead_BulkLoad_Format.txt, ready to run as it stands. One bad row rolls back the whole file.
>
> Every line in the export gets a decision. Every change gets a code. If a change is in the register it is in the load file, and the other way round. I will clear the check-outs myself from your list before the load, so that list has to be right.
>
> No covering memo.
>
> Anthony
>
> ---
>
> **From:** John Hughes, Manager, Internal Audit <john.hughes@balsamgapmarkets.com>  
> **To:** Anthony Reed <anthony.reed@balsamgapmarkets.com>  
> **Date:** Monday, September 14, 2026, 4:47 PM  
> **Subject:** Q3 access review, controlled libraries
>
> Anthony,
>
> The Q2 record had 14 changes with no reason code, and three changes went into Fairlead that were not in the record at all. Two milk plant drafts were lost because accounts were removed with documents still checked out.
>
> For Q3 I will test every line, not a sample. Please have the review record, the signed owner pages and the load file in the audit folder by September 25.
>
> John
>
> **Attachments:** DC-STD-006 Rev E (PDF), DC-FRM-021 Access Matrix Rev 11, Fairlead membership export, Fairlead check-out report, HR extract (account numbers only, as usual), owner responses, exceptions and registered accounts, bulk load format

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DC-FRM-021\_Access\_Matrix\_Rev11.xlsx](inputs/DC-FRM-021_Access_Matrix_Rev11.xlsx) · Excel workbook, 9 KB
- [DC-STD-006\_Access\_and\_Revision\_Control\_RevE.pdf](inputs/DC-STD-006_Access_and_Revision_Control_RevE.pdf) · PDF, 48 KB
- [Exceptions\_and\_Registered\_Accounts.xlsx](inputs/Exceptions_and_Registered_Accounts.xlsx) · Excel workbook, 8 KB
- [Fairlead\_BulkLoad\_Format.txt](inputs/Fairlead_BulkLoad_Format.txt) · text, 2 KB
- [Fairlead\_Checkouts\_2026-09-14.csv](inputs/Fairlead_Checkouts_2026-09-14.csv) · CSV table, 4 KB
- [Fairlead\_Membership\_2026-09-14.csv](inputs/Fairlead_Membership_2026-09-14.csv) · CSV table, 38 KB
- [HR\_Extract\_2026-09-14.csv](inputs/HR_Extract_2026-09-14.csv) · CSV table, 25 KB
- [Owner\_Responses\_2026Q3.xlsx](inputs/Owner_Responses_2026Q3.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ACR-2026Q3\_Load.csv](output/ACR-2026Q3_Load.csv) · CSV table, 4 KB
- [ACR-2026Q3\_Review.xlsx](output/ACR-2026Q3_Review.xlsx) · Excel workbook, 97 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Anthony,
>
> The Q3 review record and the load file are ready. **One check-out will roll back the whole load if it is still open on Friday.**
>
> **FUL-SOP-0203, Monthly UST Walkthrough, checked out to E122489.** Section 6.2 says leave it alone, because the account keeps Author. But the account's direct grant moves to the group (line M0167), and Fairlead rejects the REVOKE while the document is out.
> - **What to do:** Ask E122489 to check it in under DCR-26-0248 before 6 p.m. Friday. It can go back out after the load.
> - **If that can't happen:** Delete the last row of the load file, SEQ 92. The rest runs, but the direct grant stays and line M0167 no longer matches the register.
>
> It has its own highlighted band on the Check-outs sheet.
>
> **Results**
>
> | | Count |
> |---|---|
> | Lines reviewed | 432 |
> | Keep | 362 |
> | Reduce | 26 |
> | Remove | 38 |
> | Set expiry | 3 |
> | Move | 3 |
> | Load rows | 92 |
> | Check-outs to clear | 23 of 43 (7 check in, 8 hold copy, 8 undo) |
>
> I ran the load file against the export using the rejection rules in the format sheet. With the 23 cleared and FUL-SOP-0203 in, no row is rejected. The register, sign-off pages and load file agree line for line, and each sign-off page prints on one sheet.
>
> **Before you send the pages and run the load**
> - **Fuel is one approver short.** After the load, James Jordan is the only one. He asked to add E138916, which is marked as not loaded. He needs to send a DC-FRM-018, and that job may hold Approve.
> - **Pharmacy:** Leilani Ross answered Keep for E134036, who left on September 11. Both of that account's lines are removed, and her page says why.
> - **Three open DCRs lose their author:** DCR-26-0151, DCR-26-0255 and DCR-26-0198. Section 6.3 covers reassignment only for check-ins, so I added a line on the owner's page to name a new author.
> - **New check-outs since Monday:** Pull a fresh check-out report just before the load. A new one by any account losing Author or Control would also roll the file back.
>
> I counted people only for Control, so the publishing service is left out. Each library has five.
>
> Files are in output/:
> - ACR-2026Q3_Review.xlsx
> - ACR-2026Q3_Load.csv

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

- **Nothing**. I rechecked all 432 access decisions, the document check-outs and a trial run of the load file against the rules, and everything agreed. The owner pages are clear, fit one sheet each, and flag the one awkward case.
- **Nothing** (counts). I re-ran the rules on all 432 access lines and every decision matched. The load file agrees with the register and breaks no format rule. Owner pages are clear, fit one sheet each, and flag the one document blocking the load.
- **Nothing**. Rechecking every access line, document check-out and load row against the rules gave the same answers. The owner pages are clear and fit one sheet each. The one check-out that could block the load is plainly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 432 access decisions, the check-out list, the seven one-page sign-offs and the load file follow the standard and agree with each other. It also flags one open document that would have made the whole load fail. No mistakes found.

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
| What it does best | It spots that one check-out the standard says to leave would make the whole load fail, and says exactly how to deal with it. | All 432 access decisions follow the standard, and the 92-row load file matches the register and runs without a rejected row. | Every line carries a coded, reasoned decision tied to load rows, and it catches a check-out that would have rolled back the whole load. |
| What holds it back | The register is very wide and prints in tiny type, so it is hard to read on paper. | The register prints in very small type, and one blocking check-out is listed as "leave" with a warning, so it needs careful reading. | The load still depends on one author checking in a document first, and that warning sits only in the check-out list and fuel page. |
| Why this grade | All 432 lines have a decision and reason, and the load file matches the register and should run. Owner pages fit one sheet and read plainly. It also catches a hidden conflict most people would miss. | I re-ran the rules on every line and found no differences. The load file works, the owner pages are plain and fit one sheet, and it catches a hidden check-out that would have rolled back the load. | All 432 access lines are decided and coded, the register and load file agree, and owner pages fit one sheet in plain words. It also spots a hidden conflict most people would miss. No significant error was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked all 432 decisions, the 92 load rows and the check-out list, and they hold up. The one document that could block the load is clearly flagged. The unnamed account only matters if it makes a new check-out.
- **Nothing** (counts). I reworked all 432 decisions, the check-out list and the load file from the source exports, and they agree. The one unnamed account has nothing checked out, and the message already advises pulling a fresh report before loading.
- **Nothing**. My recheck of all 432 decisions matched, the load rows run cleanly, and the owner pages are clear. The message already says to pull fresh check-outs before loading; leaving one account unnamed there changes little.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says only new check-outs by accounts losing Author or Control would undo the load. Account E117055 keeps Author, but its direct grant is being moved, so a new refrigeration-library check-out by it would also undo everything. It should be named. *(missing)*

The verdict: All 432 access decisions, the check-out list, the owner pages and the load file are correct and agree with each other. It also catches a check-out that would have undone the load. The only slip is a slightly narrow warning in the message about new check-outs.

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
| What it does best | It caught the one check-out the standard says to leave alone but the system would reject, and gave a fix and a fallback. | It spots that one check-out the standard says to leave alone would roll back the whole load, and gives a clear fix and fallback. | It spots the one check-out the standard says to leave alone but that would roll back the whole load, and gives a workable fix. |
| What holds it back | The warning about new check-outs omits account E117055, whose moved grant could also roll back the load. | The warning about new check-outs omits account E117055, whose direct grant is also moving and could also roll back the load. | The warning about new check-outs since Monday omits account E117055, whose direct grant is moving and could also roll back the load. |
| Why this grade | All 432 access lines are decided, no mistake that matters was found, and the load file should run once check-outs are cleared. It spots a hidden conflict most people would miss. The only slip is one unnamed account. | All 432 access lines are decided, the changes match the load file, and owner pages are clear and fit one sheet. It caught a hidden conflict most would miss; the only slip is a minor incomplete warning. | Close testing found no mistake that matters across all 432 access decisions, the check-out list and the load file. Owner pages are plain, single-sheet and ready to sign. It catches a hidden load failure most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the section 5.2 tests in order on all 432 export lines with independent code: every decision and code matched (362 keep, 26 reduce, 38 remove, 3 set expiry, 3 move).
- Compared the register's export and HR facts (dates, tickets, expiry, job, status, last day, contract end) with the source files: all agree, and both rehires use the latest HR row.
- Checked matrix levels, owner answers and exceptions: expired exceptions were not relied on, and the four live ones are quoted correctly.
- Simulated all 92 load rows in order: header, numbering, expiry fields, codes and line IDs are valid, with no duplicates, ADD comes before REMOVE or REVOKE, and no reduced account is left with nothing.
- Ran the load's check-out rejection rule after clearing the 23 listed: only SEQ 92 (FUL-SOP-0203) would be rejected, exactly as the message and workbook warn.
- Matched the register's changes to the load file both ways: the same set of lines, and the SEQ numbers and 'holds after load' values all agree.
- Re-derived all 43 check-outs under 6.2 and 6.3: the actions (7 check in, 8 hold copy, 8 undo, 20 leave), parts, ages and Holding file names are correct.
- Recounted Approve and Control holders after the load for each library: all counts match, and the only shortfall is Fuel, one approver short.
- Checked the sign-off pages against 7.3: line counts, changed lines, exceptions, check-outs, shortfall and the unloaded access request are all present and correct.
- Rendered the workbook to PDF: each of the seven sign-off sheets prints on one page with no cut-off or overlapping text.
- Checked the message's claims (totals, three open DCRs losing their author, the Pharmacy leaver, the Fuel request, the fallback of deleting SEQ 92): all hold.

Inspector 2:

- Rebuilt all 432 decisions from the export, HR extract, matrix, exceptions, registered accounts and owner answers, taking the 5.2 tests in order. Decision, code and exception matched the register on every line (KEEP 362, REDUCE 26, REMOVE 38, SET EXPIRY 3, MOVE 3).
- Compared the register's grant, ticket, expiry, last-used and HR facts with the source files: no differences. Both rehires use the latest HR row.
- Simulated the 92-row load against the export: header, SEQ, group names, expiry dates and reason codes are good. There are no duplicate rows, no adds to a group already held, and no account changing level is left with nothing partway through.
- Matched the register's to-do column, load SEQ and 'holds after load' column to the load file: they agree line for line.
- Rebuilt all 43 check-outs under 6.2 and 6.3: 7 CHECK IN, 8 HOLD COPY, 8 UNDO, 20 LEAVE. Actions, 6.2 parts and Holding file names all match.
- Checked the load's check-out rejection rule: once the 23 are cleared, only FUL-SOP-0203 blocks the load (SEQ 92), as the message and the Check-outs sheet say.
- Checked the seven sign-off pages: counts, changed lines, exceptions, check-outs, Approve and Control headcounts, the Fuel shortfall of one and the E138916 request are all correct.
- Printed the workbook to PDF: each sign-off page fits one letter sheet. No clipped or overlapping text on the pages viewed (six of the seven sign-off pages, the Check-outs sheet and the first register page).
- Checked the message's claims (three open DCRs left without an author, five people on Control in each library, E134036 left September 11): all correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 432 export lines get a decision: 362 KEEP, 38 REMOVE, 26 REDUCE, 3 SET EXPIRY, 3 MOVE. This follows from applying the tests in DC-STD-006 section 5 in order.
   - The work **agrees**
2. The 70 changes by code: L1 16, C1 4, S1 2, J1 10, O1 3, J2 10, D1 3, V1 3, U1 10, O2 3, E1 3, G1 3. Examples: M0312 (E134036) is L1 although the owner answered Keep, because HR shows the person left 2026-09-11; E112111 and E115295 are L1 because their last day falls on or before the September 18 load; the two accounts with no HR record (E108834, E111570) are L1.
   - The work **agrees**
3. Lines reviewed and not kept, by library: MPL 91 and 12; DCO 54 and 8; PHM 52 and 9; FSM 79 and 14; FUL 54 and 8; REF 58 and 10; PVL 44 and 9.
   - The work **agrees**
4. The load file has 92 rows: 22 ADD (19 to Read groups, 3 direct grants moved to a group), 60 REMOVE, 7 REVOKE, 3 SETEXP. The 26 REDUCE lines need only 19 Read ADDs, because the other accounts still hold something in the library or have two reduced lines sharing one ADD (E103592 in FSM). Each ADD comes before its REMOVE or REVOKE. ADDs for contingent accounts carry an expiry: X21710 to FL-FSM-READ 2027-01-31, X20493 to FL-MPL-REVIEW 2027-02-28.
   - The work **agrees**
5. The three expiry changes are set to the contract end date: X23726 in FL-FSM-REVIEW to 2026-10-31, X22174 in FL-PVL-AUTHOR to 2027-03-31, X23631 in FL-REF-REVIEW to 2026-12-31.
   - The work **agrees**
6. Of 43 check-outs, 23 are cleared and 20 left. UNDO 8: DCO-SOP-0045, DCO-SOP-0052, DCO-SOP-0207, MPL-SOP-0023, MPL-SOP-0041, MPL-SOP-0061, MPL-SOP-0092, REF-SOP-0109. CHECK IN 7: DCO-SOP-0176, FSM-SOP-0072, MPL-SOP-0019, MPL-SOP-0068, PVL-SPC-0073, REF-SOP-0012, REF-SOP-0041. HOLD COPY 8: DCO-SOP-0161, DCO-SOP-0190, DCO-SOP-0241, FSM-SOP-0103, PHM-SOP-0022, PVL-SPC-0030, PVL-SPC-0058, PVL-SPC-0119.
   - The work **agrees**
7. People holding Approve after the load: MPL 4, DCO 4, PHM 6, FSM 3, FUL 1, REF 4, PVL 4. Every library keeps 5 people holding Control. Fuel (FUL) is one approver short because E102035 left; James Jordan's request to add E138916 is noted as not loaded and needs an access request.
   - The work **agrees**
8. Four lines are kept only because of a current exception: M0238 (EX-26-004, ends 2026-12-31), M0252 (EX-26-006, ends 2026-10-31), M0318 (EX-26-009, ends 2027-03-31) and M0404 (EX-26-007, ends 2026-12-31). EX-25-018 and EX-25-021 have ended, so M0087 is reduced to Read and M0416 is removed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
