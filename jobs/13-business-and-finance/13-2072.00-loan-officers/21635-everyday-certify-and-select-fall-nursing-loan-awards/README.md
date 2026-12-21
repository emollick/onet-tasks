# Certify and select fall nursing loan awards

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Loan Officers](../README.md) › everyday assignment for O\*NET task 21635

> **O\*NET task:** Assist in selection of financial award candidates using electronic databases to certify loan eligibility.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The people in this assignment and their license numbers are invented.

| What was asked | Check 71 nursing student loan applications against student and federal records, rank the eligible students, and award a limited loan fund in order. |
|:---|:---|
| Employer (invented) | Teal Lake Health System, College of Nursing and Health Sciences, Negaunee, MI |
| To hand over | Excel workbook for the loan committee and a CSV award load file |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teal Lake Health System Service Desk**
>
> **Request:** REQ0061847  
> **Opened:** Mon 10/19/2026 9:12 AM  
> **Opened by:** Kathryn Clark, Director, Student Financial Services, College of Nursing and Health Sciences, Negaunee, MI  
> **Assigned to:** Loan Officer, Student Financial Services  
> **Category:** Loan funds / Award selection  
> **Needed by:** Thu 10/22/2026 12:00 PM
>
> **Short description:** Nursing Student Loan fall round: certify applicants and select awards
>
> **Description:**
>
> The fall NSL round closed October 9. Please certify the applicants against the system extracts, rank them, and award the fund as far as it goes. Follow SFS-214 (attached). This morning's SIS, ISIR, NSLDS and packaging extracts are attached, along with the application file and John Sims's September 30 ledger for fund 7140. Use October 19 as the certification date.
>
> I need two files:
>
> 1. An Excel workbook for the Nursing Loan Committee. Helen Weber's group votes from it on Friday the 23rd. It needs:
>    - every application, with its status, reason codes and a few words on why
>    - the certified applicants in rank order, showing group, remaining need, what set the award amount, the award, and fall and spring disbursements
>    - the waiting list, with amounts
>    - the fund position, from closing cash down to what is left after awards
> 2. The award load file (CSV) in the SFS-214 layout. Wei Edwards in Student Accounts will load it once the Committee has voted.
>
> Please keep the need figures in the workbook (COA, SAI, aid counted) so that I can trace any award back to the extracts. Student IDs only, no names.
>
> Nothing further is coming in on the open files before Friday, so work from what the extracts show.
>
> **Contact:** kathryn.clark@teallakehealth.org, ext. 4418
>
> **Attachments (7):**  
> SFS-214_NSL_Certification_and_Selection.docx  
> NSL_applications_2627.csv  
> SIS_enrollment_requirements_20261019.xlsx  
> ISIR_extract_2627_20261019.csv  
> NSLDS_history_20261019.csv  
> Packaging_extract_2627_20261019.xlsx  
> NSL_fund_7140_ledger_20260930.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ISIR\_extract\_2627\_20261019.csv](inputs/ISIR_extract_2627_20261019.csv) · CSV table, 4 KB
- [NSLDS\_history\_20261019.csv](inputs/NSLDS_history_20261019.csv) · CSV table, 13 KB
- [NSL\_applications\_2627.csv](inputs/NSL_applications_2627.csv) · CSV table, 5 KB
- [NSL\_fund\_7140\_ledger\_20260930.xlsx](inputs/NSL_fund_7140_ledger_20260930.xlsx) · Excel workbook, 17 KB
- [Packaging\_extract\_2627\_20261019.xlsx](inputs/Packaging_extract_2627_20261019.xlsx) · Excel workbook, 18 KB
- [SFS-214\_NSL\_Certification\_and\_Selection.docx](inputs/SFS-214_NSL_Certification_and_Selection.docx) · Word document, 41 KB
- [SIS\_enrollment\_requirements\_20261019.xlsx](inputs/SIS_enrollment_requirements_20261019.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NSL\_Committee\_Workbook\_2627\_Fall.xlsx](output/NSL_Committee_Workbook_2627_Fall.xlsx) · Excel workbook, 61 KB
- [NSL\_LOAD\_2627\_FALL.csv](output/NSL_LOAD_2627_FALL.csv) · CSV table, 3 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn, the Committee workbook and the load file are ready. The round funds 29 students for \$121,510, which leaves \$2.48 of the \$121,512.48 available.
>
> | Status | Applications |
> |---|---|
> | Certified | 43 |
> | Not eligible | 19 |
> | Incomplete | 6 |
> | Late | 2 |
> | Replaced by a later application | 1 |
> | **Total** | **71** |
>
> - **Where the money goes:** All 16 in group A and all 6 licensed practical nurses in group B are funded in full. Group C has 7 of its 21 funded.
> - **Cutoff:** The money runs out at rank 29, T00217054, who is offered \$1,710 of a \$3,100 award.
> - **Waiting list:** It has 15 students and totals \$54,080. T00217054 is first, for the other \$1,390.
> - **Load file:** It has 57 rows: \$62,055 on November 4 and \$59,455 on January 20. Please have Wei hold it until the Committee has voted. If the vote changes any award, the file must be redone.
>
> **Check before paying**
> - **T00238808 (rank 6, \$3,400):** This award depends on the \$13,600 in NSL the student reports from Little Bay Community College. Nothing in the extracts confirms it, so please confirm it with that school before November 4.
> - **T00206161 (rank 23, \$4,500):** An earlier NSL was 22 days past due on September 30. With no payment, it reaches the 120-day limit on January 6, before the spring disbursement.
>
> **Where the sources disagree**
> - **Certified on NSLDS:** The ISIR flags T00221175 for default and T00212753 for an overpayment, but NSLDS shows both resolved.
> - **Not eligible on NSLDS:** The ISIR shows no problem for T00192978, but NSLDS shows an unresolved default.
>
> **Outside this request:** The packaging extract still shows active federal aid for these students, and someone should review it:
> - **Unresolved default:** T00192978 and T00216097
> - **Overpayment still owed:** T00199524
> - **Suspended academic progress:** T00223891 and T00228566
> - **Now at 0 credits:** T00199190
> - **Now at 4 credits:** T00215712
>
> To trace an award, start at the Need figures and Award limits sheets. Their formulas draw on the aid lines and prior NSL loans listed behind them.
>
> Files are in output/:
> - NSL_Committee_Workbook_2627_Fall.xlsx
> - NSL_LOAD_2627_FALL.csv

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

- **Nothing**. I recalculated every decision, ranking, award and payment from the source files, and all of them matched. The workbook has everything requested, the payment file follows the required layout, and the few points to watch are clearly flagged.
- **Nothing** (counts). I recalculated every application's status, ranking, award and payment from the source files, and all of them matched. The fund balance and load file also agree, and the few items to watch are clearly flagged for the Committee.
- **Nothing**. I reworked every application from the source records. All statuses, rankings, award amounts, the fund balance and the payment file matched exactly. The layout is clear, and the two accounts worth watching are already flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook and payment file are ready to use: every status, ranking, award and fund figure matches the source records and the lending procedure. It also flags two borrowers to check before money goes out. No mistakes were found.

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
| What it does best | Every status, rank, award and load-file row matches an independent recalculation from the extracts, and each award traces back through live formulas. | Every status, rank, award and the load file matches an independent recalculation from the extracts, with live formulas tracing each award back to its source. | Every status, rank, award and disbursement matches an independent recalculation from the extracts, and live formulas let the Director trace each figure. |
| What holds it back | The summary gives no list of the six incomplete files, and the many supporting sheets are dense for committee members. | The workbook is dense, and the many supporting sheets are more than a voting committee needs to read. | The self-reported \$13,600 from another school is flagged only for later confirmation, and the supporting sheets are dense for committee members. |
| Why this grade | All 71 applications are decided correctly under a trap-filled procedure, the money is allocated to the last \$10, and the payment file is ready to load. It also flags two awards to check before paying. | I recomputed all 71 decisions, the ranking, the award amounts and the fund balance, and everything agreed. It also warns the Committee about an unconfirmed outside loan and a past-due borrower, which many officers would miss. | All 71 decisions, the ranking, the partial last award and the payment file check out against the rules. It also warns about two accounts to check before paying. Most professionals would slip somewhere in this many traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rechecking every application against the extracts gave the same decisions, rankings, awards, fund balance and payment file. The message loosely calls two repayment cases "resolved", but the workbook describes them correctly and both awards stand.
- **Nothing** (counts). I recalculated every status, ranking and award from the source files and all matched, as did the fund balance. The message's loose "resolved" wording changes no award, and the workbook states both cases correctly.
- **Nothing**. Recalculating from the source records gave the same statuses, ranking, awards, waiting list and payment file. The message wrongly calls two repayment arrangements "resolved", but the workbook explains both correctly and no award changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says federal records show one student's default and another's grant overpayment as "both resolved". Both are still being repaid: the students qualify because of their repayment arrangements. The awards and the workbook's notes are right. *(wording)*

The verdict: The eligibility decisions, ranking, award amounts, waiting list, fund balance and payment file all match the source records and the lending procedure. The only slip is in the cover message, which calls two students' old debts \"resolved\" when they are still being repaid.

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
| What it does best | Every award is correct under the procedure and can be traced by live formulas back to individual aid lines and prior loans. | Every status, rank and award follows the procedure correctly, and live formulas let the director trace each figure back to the source extracts. | Applies every eligibility, need and ranking rule correctly, and lets the director trace each award back to the source extracts through live formulas. |
| What holds it back | The message calls one student's default and another's overpayment "resolved" when both are still being repaid under arrangements. | The message loosely calls a default and an overpayment "resolved" when both are still being repaid, though the awards are right. | The cover message calls one student's default and another's overpayment "resolved" when both are still being repaid under arrangements. |
| Why this grade | All 71 applications are sorted, ranked and funded correctly under a rule-heavy procedure where most people would slip somewhere. The load file is ready to use, and the risky awards are flagged before payment. Only one loose word was found. | All 71 applications are decided correctly and the fund is spent to within \$2.48. The payment file matches the awards. It also flags risks to check before paying, which many professionals would miss. Only one loosely worded sentence is off. | All 71 applications are sorted, ranked and funded under the college's rules with no mistake that matters. The files are ready to vote on and load, and useful risks are flagged. Only one loose word in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I worked out the status and reason codes for all 71 applications from the extracts. I got 43 certified, 19 not eligible, 6 incomplete, 2 late and 1 replaced, and every status and code matches the workbook.
- I recomputed COA, SAI (highest transaction), other aid and remaining need for the 43 certified applicants and the 3 who failed on need. All match, including the treatment of loans that replace SAI and of declined aid.
- I recomputed the award limits: amount requested, need, annual and one-term maximum, and the \$17,000 lifetime limit net of returns, including the August emergency awards. All full awards and the 'what set it' labels match.
- I recomputed the group and rank order, including the T00239908 / T00223737 tie broken by received time and the lapsed LPN license for T00208114. All 43 ranks match.
- I recomputed the fund position: closing cash \$137,862.48, less \$1,350 commitments, less \$15,000 reserve, gives \$121,512.48. Awards are \$121,510 and \$2.48 is left. This matches.
- I checked the cutoff and waiting list: rank 29 is partly funded at \$1,710 of \$3,100, and 15 students wait for \$54,080. This matches.
- I compared the load file row by row with my expected disbursements. All 57 rows match on ID, application number, term, date and amount, with \$62,055 in fall and \$59,455 in spring, and the columns follow SFS-214 section 8.
- I compared the 197 aid lines with the packaging extract and found no differences. I read the prior NSL lines against the ledger and they agree.
- I recalculated the whole workbook in LibreOffice. Every stored value reproduced and there were no formula errors.
- I read the reasons in the Why column and the notes in the message against the sources, including the source conflicts, the January 6 date for 120 days past due, and the students with active aid. They hold up.
- I viewed page images of the Summary, Applications, Ranked awards, Waiting list, Fund position, Need figures and Award limits sheets and the last Aid lines page. They are readable, with nothing cut off, and show student IDs only, with no names.

Inspector 2:

- Re-coded SFS-214 from the raw extracts for all 71 applications: status and reason codes match the Applications sheet line for line (43 certified, 19 not eligible, 6 incomplete, 2 late, 1 replaced).
- Recomputed COA, SAI, aid counted and remaining need for the 43 certified and the 3 N cases: all match the Need figures sheet.
- Recomputed annual, one-term and \$17,000 limits, including the August emergency awards, returned principal and the other-school NSL: all full awards match.
- Re-ranked by group, need percentage and received time, including the T00239908 / T00223737 tie: the order matches for all 43.
- Rebuilt the fund position: closing cash \$137,862.48, less \$1,350 and \$15,000, gives \$121,512.48. Awards of \$121,510 leave \$2.48. The partial award at rank 29 is \$1,710. All match.
- Waiting list: 15 students and \$54,080 confirmed.
- Load file: name, columns, dates, amount format, 57 rows and the \$62,055 / \$59,455 split are correct. Each row agrees with the Ranked awards sheet, and the fall-only student is paid in full on November 4.
- Checked the Aid lines sheet line by line by script and read the Prior NSL sheet against the ledger: no differences found.
- Traced the workbook formulas: the links, the fund cutoff and the limit labels work as described.
- Checked the message's claims: the January 6 date for 120 days past due, the ISIR/NSLDS conflicts, and the seven students with active aid. All are supported except the word "resolved" (see the mistake listed).
- Viewed page images 1-5, 7 and 8 (Summary, Applications, Ranked awards, Waiting list, Need figures, Award limits): readable, nothing cut off, student IDs only.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Status of the 71 applications: 43 certified, 19 not eligible, 6 incomplete, 2 late (NSL27-070 T00204968 and NSL27-071 T00233243, received after 5:00 p.m. on 10/09), 1 replaced (NSL27-012, superseded by NSL27-057 for T00196197).
   - The work **agrees**
2. Not eligible, with codes: NSL27-001 T00199524 O; NSL27-008 T00222199 P,V; NSL27-009 T00228439 D; NSL27-010 T00206047 P; NSL27-011 T00192978 D; NSL27-014 T00223891 S; NSL27-015 T00213112 P; NSL27-016 T00203436 N; NSL27-022 T00198473 H,S; NSL27-023 T00185668 P; NSL27-024 T00213085 P; NSL27-028 T00204909 N; NSL27-030 T00198759 P; NSL27-042 T00199190 H; NSL27-047 T00200504 N; NSL27-048 T00185335 P; NSL27-054 T00216097 D; NSL27-065 T00215712 H; NSL27-068 T00228566 S. T00192978 shows no problem on the ISIR but NSLDS now has loans in DU; T00228439 is 164 days past due on this fund; T00215712 and T00199190 were half time or more at census but are now below 6 credits.
   - The work **agrees**
3. Incomplete, with codes: NSL27-007 T00220457 V; NSL27-026 T00197439 V; NSL27-039 T00232983 F; NSL27-055 T00216370 F; NSL27-064 T00206066 C; NSL27-067 T00190641 V. Cleared despite flags: T00221175 (NSLDS status DX), T00200678 (DP), T00212753 (overpayment with satisfactory arrangement), T00237064 (citizenship documents satisfied).
   - The work **agrees**
4. Fund available for the round: \$137,862.48 closing cash less \$1,350.00 commitments less \$15,000 reserve = \$121,512.48. Awards total \$121,510, leaving \$2.48 above the reserve. Scheduled collections are not counted.
   - The work **agrees**
5. 29 awards in rank order (rank, student, group, award): 1 T00232713 A \$3,000; 2 T00222964 A \$4,500; 3 T00209329 A \$5,200; 4 T00185558 A \$2,600; 5 T00189188 A \$3,700; 6 T00238808 A \$3,400; 7 T00188053 A \$3,000; 8 T00221806 A \$3,300; 9 T00239908 A \$5,200; 10 T00223737 A \$5,200; 11 T00221175 A \$5,200; 12 T00205010 A \$3,300; 13 T00187681 A \$5,200; 14 T00185846 A \$3,300; 15 T00184517 A \$5,200; 16 T00231301 A \$5,200; 17 T00235826 B \$3,300; 18 T00185119 B \$4,500; 19 T00187768 B \$4,000; 20 T00228222 B \$5,200; 21 T00203400 B \$5,200; 22 T00212753 B \$5,000; 23 T00206161 C \$4,500; 24 T00237064 C \$5,000; 25 T00200678 C \$5,200; 26 T00188746 C \$3,100; 27 T00235695 C \$5,000; 28 T00196197 C \$3,300; 29 T00217054 C \$1,710. Group A 16 for \$66,500, group B 6 for \$27,200, group C 7 for \$27,810.
   - The work **agrees**
6. The last award is partial: T00217054 (rank 29) qualifies for \$3,100 and is offered the \$1,710 balance.
   - The work **agrees**
7. Waiting list totals \$54,080 across 15 students: 29 T00217054 \$1,390; 30 T00190741 \$1,400; 31 T00205072 \$2,600; 32 T00213724 \$5,200; 33 T00196490 \$5,200; 34 T00208114 \$5,200; 35 T00239223 \$2,600; 36 T00224731 \$5,200; 37 T00194209 \$3,000; 38 T00234403 \$5,200; 39 T00201327 \$3,300; 40 T00232635 \$5,000; 41 T00216243 \$2,500; 42 T00199331 \$4,290; 43 T00200149 \$2,000. The first is the unfunded rest of the partial award. All certified amounts total \$175,590.
   - The work **agrees**
8. Load file: 57 rows totalling \$121,510.00, of which FA26 on 2026-11-04 is \$62,055 and SP27 on 2027-01-20 is \$59,455. T00185558 graduates in December, so its \$2,600 is paid in one fall row; the other 28 awards have two equal rows.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
