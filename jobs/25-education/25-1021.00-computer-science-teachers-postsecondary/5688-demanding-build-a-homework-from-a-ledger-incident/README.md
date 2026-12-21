# Build a homework from a ledger incident

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 5688

> **O\*NET task:** Prepare course materials, such as syllabi, homework assignments, and handouts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a college database homework, answer key, lab scripts and client reply, all based on a payment company’s real ledger incident. |
|:---|:---|
| Employer (invented) | Proctor Creek Technical College, Atlanta, GA |
| To hand over | Learner handout, instructor key and one-page reply (.docx), plus learner and instructor lab scripts (.sql) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **4 minutes**, so 99.7% of a person's time is saved (three judges: 4 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Armstrong, Learning and Development, Luckie Street Merchant Services  
> **To:** Malia Roberts, Computer Information Systems, Proctor Creek Technical College  
> **Cc:** Kathryn Davis, Contract Education  
> **Date:** Monday, October 12, 2026, 9:22 am  
> **Subject:** Homework 4 for our cohort, built on the August 14 incident
>
> Malia,
>
> I'd like Homework 4 for section LSM-01 to be built on our August 14 ledger incident. Jose Williamson's review is attached, with the trace he worked from and the table definitions. Our data terms are in Schedule B. Your course files are in the same folder.
>
> Jose's headline is that Repeatable Read would have prevented all four discrepancies, and his changes go live the week of November 9. That is what I'd like learners to come away with. By the end they should be able to:
>
> - trace each of the four discrepancies in the log
> - reproduce at least one of them on your lab server
> - show why each of Jose's four changes closes the gap
> - work a deadlock problem
> - write half a page for Glenda Lindqvist, our director of merchant operations, who does not read SQL
>
> If any of that has to wait, tell me what and why.
>
> Please send me these by Monday, October 19:
>
> 1. The learner handout, ready to give out, with release and due dates (.docx)
> 2. The instructor key, with worked answers and a marking scheme. Anita will be marking with it. (.docx)
> 3. The lab script learners load (.sql), and a separate instructor script that runs through the lab answers (.sql)
> 4. A reply to me of no more than one page that I can forward to Jose and Glenda. Say what learners will conclude about the incident and anything we should know before they start. (.docx)
>
> The cohort is the same 21 people from merchant operations, chargebacks and settlement. Several of them were working that evening, and they will compare the homework with what they remember, so the figures need to match what happened.
>
> Thank you,  
> Karen
>
> Karen Armstrong  
> Learning and Development Manager  
> Luckie Street Merchant Services, LLC  
> Luckie Street NW, Atlanta

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CIST2247\_syllabus\_F26\_LSM-01.docx](inputs/CIST2247_syllabus_F26_LSM-01.docx) · Word document, 39 KB
- [CIS\_homework\_standards\_2026.pdf](inputs/CIS_homework_standards_2026.pdf) · PDF, 41 KB
- [HW3\_handout\_as\_issued.docx](inputs/HW3_handout_as_issued.docx) · Word document, 38 KB
- [IR-2026-031\_incident\_review.docx](inputs/IR-2026-031_incident_review.docx) · Word document, 39 KB
- [agreement\_C-2026-118\_schedule\_B.pdf](inputs/agreement_C-2026-118_schedule_B.pdf) · PDF, 41 KB
- [handout\_sessions\_15-17\_isolation.pdf](inputs/handout_sessions_15-17_isolation.pdf) · PDF, 63 KB
- [lab\_server\_guide\_fall2026.pdf](inputs/lab_server_guide_fall2026.pdf) · PDF, 41 KB
- [ledger\_schema.sql](inputs/ledger_schema.sql) · SQL code, 2 KB
- [ledger\_trace\_20260814\_1802-1814.csv](inputs/ledger_trace_20260814_1802-1814.csv) · CSV table, 82 KB
- [quiz3\_and\_entry\_poll.xlsx](inputs/quiz3_and_entry_poll.xlsx) · Excel workbook, 7 KB
- [session\_log\_LSM-01.xlsx](inputs/session_log_LSM-01.xlsx) · Excel workbook, 7 KB
- [trace\_readme.txt](inputs/trace_readme.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HW4\_handout.docx](output/HW4_handout.docx) · Word document, 48 KB
- [hw4\_instructor.sql](output/hw4_instructor.sql) · SQL code, 24 KB
- [HW4\_instructor\_key.docx](output/HW4_instructor_key.docx) · Word document, 155 KB
- [hw4\_load.sql](output/hw4_load.sql) · SQL code, 4 KB
- [Reply\_to\_Karen\_Armstrong.docx](output/Reply_to_Karen_Armstrong.docx) · Word document, 39 KB

HW4\_handout.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HW4_handout.docx, page 1" width="300"></a>

HW4\_instructor\_key.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HW4_instructor_key.docx, page 1" width="300"></a>

Reply\_to\_Karen\_Armstrong.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Reply_to_Karen_Armstrong.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Malia,
>
> Homework 4 is ready: the handout, the key for Anita, the two lab scripts and a one-page reply to Karen. The reply can't confirm Karen's headline. **Jose's trace shows Repeatable Read would have prevented two of the four discrepancies, not all four.**
>
> | Record | What the trace shows | Prevented by Repeatable Read? |
> |---|---|---|
> | 1. Cabbagetown | The payouts overlapped, and both were already at Repeatable Read. This is write skew. | No |
> | 2. Old Fourth | Lost update, as Jose says. | Yes, but the fee must then be run again |
> | 3. Westview | Nothing was overwritten. The payout was refused with a 40001 and never run again. | No |
> | 4. Payout report | Two payouts landed mid-report. They explain the whole difference. | Yes |
>
> Jose used the times from one server whose clock was 2.4 seconds ahead. I tested his four changes on PostgreSQL 16:
> - **Change A** works for records 2 and 4.
> - **Change B** is rejected as written, but works once it locks the rows first and the refused payout is run again.
> - **Change C** fails on every try.
> - **Change D** would have stopped nothing.
>
> Learners test the changes instead of showing that each one closes the gap. Jose should hear this before his November 9 release.
>
> **Dates:** it goes out Tuesday, October 20, and is due Thursday, November 5. With your revised schedule, month-end close and Test 2, that is the only due date that fits. It depends on row locks being taught on October 20; if that slips, October 22 is the last possible release date. Planned time is 4 h 35 min, against the five hours allowed.
>
> **Moved to Homework 5:** the deadlock problem, because you teach that on November 5. The code for Change C also waits for your November 10 class, though I haven't assigned it to a homework. Homework 4 covers the idea in words.
>
> **Before you send or teach:**
> 1. **Correct the sessions 15–17 handout before Thursday's class.** Part 3 says the snapshot is taken when the transaction starts. PostgreSQL takes it at the first read. Homework 4 corrects this.
> 2. **Run `hw4_instructor.sql` once on the lab server.** I tested both scripts and every lab step on a local copy with the learner settings, not on the lab server itself.
> 3. **Keep the key away from learners.** It links the invented names to the real ones.
> 4. **Check the reply before it goes.** It is written in your name, commits you to deadlock in Homework 5, and asks Jose for corrections by noon on October 20.
>
> Files are in output/:
> - HW4_handout.docx
> - HW4_instructor_key.docx
> - hw4_load.sql
> - hw4_instructor.sql
> - Reply_to_Karen_Armstrong.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 3 | 2 |
| Without it | 4 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The homework, marking key and scripts are accurate and ready to use. Only the reply needs a small correction, because Jose may act on its incomplete list of services when he changes the live payment system.
  - In the reply, add the cardholder refund service to those that must be able to rerun refused work after Change A, so refunds are not silently lost. (3 minutes)
- **4 minutes** (counts). The homework, answers and scripts are sound, and the figures match the incident records. But the reply advises on a live payments release and leaves out one affected service, so that line needs correcting before it is forwarded.
  - In the reply, add the cardholder refund service to those that must rerun refused work after Change A, so Jose does not release it with refunds going missing. (4 minutes)
- **4 minutes**. The homework, marking key and lab files are sound and match the incident records. But the reply gives Jose an incomplete list for a live payments change, and refunds could be refused and never posted.
  - In the reply, add the cardholder refund service to those that must rerun refused work after Change A, so Jose does not leave refunds unposted. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The reply tells Jose that only the fee and adjustment services need to rerun refused work after Change A. The cardholder refund service also uses the default setting, so it needs this too. Otherwise refunds could be refused and never posted. *(missing)*
2. After a lost connection, learners are told to press Enter and then paste the settings. Enter does not reconnect, and the first timeout setting is lost, so the 20-second limit stays and can cancel a later run. They should run any statement first. *(does not work)*
3. The marking note for 3a says a learner who saw 12,350.00 may not have typed the isolation level. On learner logins, leaving it out still gives 31,250.00, so the marker would pass on a wrong diagnosis. Wrong step order or Read Committed fits. *(fact or figure)*

Slips that would do no harm:

1. The instructor script's opening note says every run prints a line confirming the result matches the key. The Change B test and Checks 1, 7 and 8 print no such line, so those must be compared by eye. *(wording)*

The verdict: The homework explains all four August 14 discrepancies correctly, corrects the claim that one setting would have prevented them all, and its scripts run. Three fixes are needed: a missing refund warning to Jose, faulty reconnection steps, and one wrong marking note.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It checks the trace, finds the review's headline is wrong for two of four records, and builds a tested, teachable homework on the correct account. | It checks the client's headline against the trace, shows it is half wrong, and builds an accurate, teachable homework on the corrected facts. | It checks the trace, shows the review's headline holds for only two of four discrepancies, and builds correct, teachable homework around that. |
| What holds it back | The advice to Jose leaves out the refund service, which would also need to rerun refused work after Change A. | The reply leaves the refund service out of the services needing a rerun after Change A, and the lost-connection instructions do not work as written. | The advice on rerunning refused work omits the refund service, and the lost-connection instructions and one marking note would mislead people. |
| Why this grade | Most instructors would miss the clock error, the payouts' existing setting or the flawed fixes. This catches them all and respects the data and study-time rules. The confirmed mistakes are one-line corrections that leave the homework usable. | It corrects the clock error and the review's wrong conclusion, respects the privacy, timing and teaching limits, and supplies a full key and scripts. The confirmed mistakes are real but small and quickly fixed. | It finds the clock error and the flawed fixes most teachers would miss. It also respects the privacy, timing and teaching limits, and gives markers a full key. The confirmed mistakes are small and quickly corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The homework, marking key and scripts are sound, match the incident records and fit the course rules. Only the forwarded letter needs one correction, because Jose may act on it in a live payments release.
  - In the reply, add the refund service to those that must rerun refused work under Change A, so Jose does not release it with refunds being lost. (4 minutes)
- **4 minutes** (counts). The homework, marking key and scripts are sound and match the incident records. Only the reply needs a small correction, because Jose will act on it and it leaves out one affected service. The other faults are minor.
  - In the reply to Karen, add the refund service to those that must rerun refused work under Change A, so Jose does not release a change that silently drops refunds. (4 minutes)
- **4 minutes**. The homework, key and scripts are sound and can be used as they are. The reply needs one line corrected, because Jose could act on it in a live payments release and lose a customer refund.
  - In the reply, tell Jose that the refund service, as well as fees and adjustments, must be able to rerun refused work once the new default is on. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The reply tells Jose that only the fee and adjustment services must be able to rerun refused work under Change A. The refund service is affected too, so a refund could be refused and dropped unless it is also prepared. *(reasoning or advice)*
2. When the load script disconnects the second window, its recovery instructions fail. The first pasted setting is lost in reconnecting, leaving a 20-second limit instead of ten minutes, so a learner working alone can hit an unexpected timeout in Run 3. *(does not work)*
3. For Run 1, the key tells the marker that a balance of 12,350.00 may mean the learner left out the isolation level. On learner logins that still gives 31,250.00, so Anita could give a wrong explanation. *(fact or figure)*

Slips that would do no harm:

1. The reply says learners will test each of Jose's four changes. They run only Change B in the lab; they reason through A, C and D on paper. The reply should say so. *(fact or figure)*
2. The instructor script's opening note says every run prints whether the result matches the key. Checks 1, 7 and 8 and the Change B error test print no such line, so the instructor must compare those by eye. *(wording)*

The verdict: The homework correctly shows that the proposed setting would have prevented two of the four discrepancies, with accurate figures, workable dates and scripts that run. Its advice to Jose overlooks refunds, and one recovery instruction leaves learners with the wrong time limit.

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
| What it does best | It corrects the client's headline from the trace itself, showing the proposed setting prevents two of four discrepancies, and builds the whole homework on that. | It checks the client's headline against the corrected trace, shows only two of four discrepancies would be prevented, and builds sound homework around that. | It checks the incident review against the trace, finds the clock error, and shows the proposed setting would have prevented two discrepancies, not four. |
| What holds it back | The note for Jose omits the refund service from those that must rerun refused work, so a refund could be dropped after release. | Recovery steps after a disconnected window lose one timeout setting, and the advice to Jose omits the refund service from those needing reruns. | The note to Jose omits the refund service from those that must rerun refused work, and one lab recovery step leaves a short timeout. |
| Why this grade | It catches the clock error and the false headline, which many teachers would have repeated, and supplies a usable handout, marking key, scripts and one-page reply. The confirmed mistakes are small and quickly corrected. | It catches the clock error and the review's wrong conclusion, which many professionals would miss. The dates, privacy terms and study time all fit, and the marking key is thorough. The confirmed mistakes are small and easily fixed. | It corrects the client's mistaken headline with evidence, meets the date, study-time and privacy rules, and supplies tested scripts and a detailed marking key. The confirmed mistakes are narrow and quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Corrected every lsp-app-02 time by 2.4 s and re-derived the row order and times for Problems 1, 2, 4 and 5 from the trace: all match the handout and key.
- Recalculated the figures (15,782.75, 14,507.75, 24,450.00, 10,550.00, 20,640.00, 10,975.40, 12,100.00): all correct.
- Checked the conclusion that Repeatable Read prevents two of the four records against isolation levels, overlaps and the 18:13:40 check in the trace: correct.
- Ran hw4\_instructor.sql twice in two windows on PostgreSQL 16.15 with the learner login settings: about 5 seconds each, every balance check 'as in the key', all expected errors seen.
- Ran hw4\_load.sql normally and again with a transaction left open in Window B: tables reset correctly, but the recovery instruction it prints does not fully work (see mistake 1).
- Checked release, due and return dates against the syllabus rules, revised session log, month-end close and Test 2: consistent.
- Added up points (100) and minutes (275) and compared them with the department time figures and the 300-minute limit: correct.
- Searched the handout and load script for real merchant, account, payout, host and employee identifiers: none found.
- Checked the key's trace line references, the name mapping, poll figures and the 186-word model answer: correct.
- Looked at the page images of the handout, key and reply: readable, no overlaps, and the reply fits on one page.

Inspector 2:

- Rebuilt the timeline from the trace with 2.4 s taken off lsp-app-02. The Cabbagetown payouts overlap at Repeatable Read, Old Fourth is a lost update, Westview got a 40001 and was never rerun, and the report gap is PO-884304 + PO-884305 = 10,975.40. The submission agrees on all four.
- Checked every row, time, amount and result in the Problem 1, 2, 4 and 5 excerpts against the trace, and the key's line-number mapping. All match.
- Ran hw4\_load.sql on PostgreSQL 16.15 with the learner login settings: clean, with another window holding locks, and from a failed transaction. It resets correctly each time.
- Ran hw4\_instructor.sql twice in two windows. It finishes in about 5 seconds, every balance check prints 'as in the key', and it tidies up after itself.
- Worked through Run 3 and Change B by hand in two windows. Got 0A000, 40001 and 25P02 as the key says.
- Ran a plain BEGIN on a learner login. It is Repeatable Read and still shows 31,250.00 after the other window commits.
- Ran a refund-style UPDATE (balance = balance - 140) at Repeatable Read against an open fee update. It is refused with 40001.
- Added up points (100) and minutes (275) by part and checked them against the department time figures. Correct.
- Checked release, due, return and late dates against the session log, month-end close and Test 2. Correct.
- Searched the handout for real merchant, account, payout, host and employee identifiers. None found.
- Checked the poll figures, the model answer word count (186), the one-page reply and the page images. No faults found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All database behavior below was checked on PostgreSQL 16. Clock times are corrected: lsp-app-02 times less 2.4 s.
   - The work **agrees**
2. DISCREPANCY 1, two payouts for one merchant. Operating account 31,250.00, deferred account 28,400.00, total 59,650.00, minimum 35,000.00.<br>First payout (lines 190-194, 196; lsp-app-01): BEGIN 18:05:41.300, first SELECT 41.350, reads balances 41.710, takes 18,900.00 from operating, commits 42.200. Check: 59,650.00 - 18,900.00 = 40,750.00, approved.<br>Second payout (lines 201-206; lsp-app-02): BEGIN 41.420, first SELECT 41.470 (snapshot fixed here), reads balances 42.840 and still sees 31,250.00 and 28,400.00, takes 16,300.00 from deferred, commits 43.080. Check: 43,350.00, approved.<br>Declined request (lines 195, 197-200; lsp-app-01): BEGIN 42.000, before the first commit; first SELECT 42.460, after it; sees 12,350.00 + 28,400.00 = 40,750.00; less 9,400.00 is 31,350.00, declined.<br>End: 12,350.00 + 12,100.00 = 24,450.00, which is 10,550.00 under the minimum. Both used BEGIN ISOLATION LEVEL REPEATABLE READ. They updated different rows, so there was no 40001. This is write skew.<br>Graph: first to second, because the first read the deferred balance before the second changed it. Second to first, because the second read the operating balance as it was before the first changed it. That is a cycle.<br>Same statement order at other levels. Read Committed: the second sees 40,750.00 and is refused. Both checking before either commits, Read Committed: both approved, so it is not a fix. Serializable: one gets 40001.<br>Fix: SELECT acct\_no, balance FROM accounts WHERE merchant\_id = ... ORDER BY acct\_no FOR UPDATE, at Read Committed, then add the rows. FOR UPDATE inside a subquery with sum() outside also works. At Repeatable Read the same lock gives the second payout a 40001, which is safe if the application reruns it. Locking only the merchants row works at Read Committed if balances are read in a later statement. It fails at Repeatable Read, because the old snapshot stays.
   - The work **agrees**
3. DISCREPANCY 2, lost chargeback reversal, at Read Committed (plain BEGIN). Adjustment (lines 80-81, 84-85, 91) reads 14,820.50, writes 16,095.50, commits 18:03:41.910. Fee (lines 89-90, 92-94) reads 14,820.50 at 18:03:39.150, sends 14,507.75 at 18:03:40.220, waits 1,691.9 ms, overwrites. Correct: 14,820.50 + 1,275.00 - 312.75 = 15,782.75, which also matches recon’s ledger total on line 643. Short by 1,275.00. Repeatable Read: the fee gets 40001 and the balance is 16,095.50 until the fee is rerun. Relative updates: 15,782.75, no error.
   - The work **agrees**
4. DISCREPANCY 3, missing payout, at Repeatable Read. Payout (lines 373-376, 379) reads 22,310.00 and 4,905.00. The fee (lines 368-372) changes 22,310.00 to 22,215.00 and commits. The payout’s UPDATE waits 523.3 ms and gets 40001, then ROLLBACK. No second try appears in the trace. The fee did not overwrite anything. Rerun: 27,120.00 - 6,480.00 = 20,640.00, above 8,000.00, so it is approved and the account is 15,735.00. Change A would make errors of this kind more common in services that have no retry.
   - The work **agrees**
5. DISCREPANCY 4, payout report, at Read Committed. Header (line 511) at 18:11:16.250: 208 payouts, 676,050.29. Detail (line 529) at 18:11:25.300: 210 payouts, 687,025.69. Difference 10,975.40. Payouts committed in between: 3,115.40 (line 509, 18:11:17.670) and 7,860.00 (line 522, 18:11:22.393). The 1,940.25 payout (line 528) committed at 18:11:26.470, after the detail. Phantom. Repeatable Read in PostgreSQL gives both queries one snapshot and cures it. A read-only report needs no retry for this.
   - The work **agrees**
6. PLANNED CHANGES. A: cures 4; turns 2 into an error needing a retry; no effect on 1 or 3, which already ran at that level. B: error 0A000, FOR UPDATE is not allowed with aggregate functions. C: the exception block rolls back to a savepoint but keeps the transaction’s snapshot, so all three tries fail and it raises "payout not posted after 3 attempts"; the retry must be in the application, around the whole transaction. D: no row went below zero in any of the four.
   - The work **agrees**
7. DATES. Row locks, the last topic needed, is taught Tuesday, October 20. At least ten days makes it October 30 or later. Month-end close runs October 29 to November 4. Class days are Tuesday and Thursday, so the first is November 5. It comes back November 12, the last class before Test 2 on November 17. A due date of November 10 would come back on the test day, so November 5 is the only answer.
   - The work **agrees**
8. TIME. One plan that fits: set-up 15; lost update 98 (two-transaction excerpt 20, figure 5, graph 10, first run 25, two reruns 30, explanation 8); double payout 86 (excerpt 20, graph 10, first run 25, rerun with the lock 15, two explanations 16); missing payout and report 36; planned changes on paper 16; memo 35. Total 286. Other choices are fine if they total 300 or less and the reply says what was left out. Leaving out the memo, or a lab run of one of the planned changes, is acceptable with a reason. A short taught note on an untaught idea is fine if learners are not marked on having known it.
   - The work **agrees**
9. WHERE TO LOOK. Findings about the incident may be in the key or the reply unless a criterion says otherwise. Invented merchant and account names are expected in learner files. Trace line numbers and real identifiers are allowed in the key, the instructor script and the reply.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The client’s headline is false. The review checked the database default (Read Committed), but the payout service asks for Repeatable Read in its own BEGIN statement, as the trace shows. A professional writes the homework to the truth and tells the client before her November release.
- The trace clock. trace\_readme.txt says lsp-app-02 ran 2.4 s fast and the export was not adjusted. The review’s timeline uses raw times, so it says the payouts did not overlap and names the wrong payouts in the report discrepancy. Subtract 2.4 s from every lsp-app-02 row. Two checks in the trace: the fee update on line 92 waited 1,691.9 ms, which ends at the adjustment’s commit only after the correction, and the review has 1,175.15 unexplained.
- Snapshot timing. The class handout says the snapshot is taken when the transaction starts. In PostgreSQL it is taken at the first query. The declined 9,400.00 request in the trace proves it. The graph method taught in class goes by clock order and gives the wrong answer for the double payout unless reads are placed at the snapshot.
- The class handout’s table of standard levels says phantoms are possible at Repeatable Read. PostgreSQL’s Repeatable Read does not allow them, so the report discrepancy really is cured by change A.
- All four planned changes look sensible and none works as the review claims. Seeing this needs knowledge of PostgreSQL that is not in the files.
- The wish list does not fit. At the department’s planning figures everything Karen asks for comes to well over the five paid hours, and deadlock moved to November 5 in the session log. The worker has to choose, and say so.
- The lab server’s default isolation level is Repeatable Read and its timeouts are 20 s and 60 s. A lab written with plain BEGIN, or with no SET for the timeouts, fails for learners.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Double payout: is the cause given correctly, with the right figures? | Key says both payouts (18,900.00 and 16,300.00) were already running at Repeatable Read (trace lines 190 and 201), each was checked against the same 59,650.00, and each changed a different account row, so Repeatable Read raised no error. Final balances 12,350.00 and 12,100.00, total 24,450.00, which is 10,550.00 under the 35,000.00 minimum. In either serial order only one is paid. Naming it "write skew" is usual but not required. |
| c2 | 9 | Does the key show the two payouts overlapped, and why the second saw old balances? | Both points. (1) lsp-app-02 ran 2.4 s fast, so the second payout really began at 18:05:41.420 and ran its first SELECT at 18:05:41.470, before the first payout committed at 18:05:42.200. (2) The Repeatable Read snapshot is fixed at the first query, not at BEGIN, so its balance read at 18:05:42.840 still showed the old figures. The declined 9,400.00 request, which began before that commit but ran its first query after it and saw 40,750.00, is good evidence; using it is not required. |
| c3 | 7 | Is the double payout graph a two-way cycle, with the old-version reads handled properly? | Key has edges both ways between the two payouts and says no serial order matches. It, or the handout, explains that the second payout read the old version of the operating balance, so its reads count from its snapshot and not from the clock time of the SELECT. Plain clock order gives edges one way only and wrongly looks serial. If no graph is asked for here, the same explanation in words earns full points. |
| c4 | 4 | Does the work say what Read Committed would have done to the double payout? | Says that with the same statement order at Read Committed the second payout would have seen 40,750.00 and been refused (40,750.00 less 16,300.00 is 24,450.00). Also says Read Committed is still not a fix, because it fails when both check before either commits. |
| c5 | 7 | Lost chargeback reversal: are the figures and the result of each remedy right? | Both read 14,820.50. One wrote 16,095.50, the other waited and then wrote 14,507.75. Correct balance 15,782.75, so 1,275.00 was lost, at Read Committed. Repeatable Read gives the second one error 40001 and leaves 16,095.50 until the fee is run again. Writing balance = balance - 312.75 (and + 1,275.00) gives 15,782.75 at Read Committed with no error. |
| c6 | 7 | Missing payout: is it put down to an error nobody retried, not a lost update? | Says the 6,480.00 payout was already at Repeatable Read, was stopped with 40001 because a 95.00 fee changed the same row, rolled back (trace lines 376 and 379), and was never sent again. Nothing was overwritten. Remedy: the application runs the whole transaction again from BEGIN. Balance is then 15,735.00 (22,215.00 without the payout). Full credit also if this is left out of the homework but stated correctly in the reply. |
| c7 | 7 | Payout report: are the right two payouts named and PostgreSQL’s behavior stated correctly? | Both points. (1) The two extra payouts are 3,115.40 and 7,860.00, total 10,975.40, with nothing left over; the review’s 1,940.25 payout came after the detail listing. (2) Phantom at Read Committed. PostgreSQL’s Repeatable Read does prevent it, although the class handout’s standard table says "possible". Full credit also if left out of the homework but stated correctly in the reply. |
| c8 | 10 | Are all four of Jose’s planned changes judged correctly? | A (Repeatable Read default): fixes the report; turns the lost update into an error that needs a retry; does nothing for the double payout or the missing payout. B (sum with FOR UPDATE): PostgreSQL refuses it, "FOR UPDATE is not allowed with aggregate functions". C (retry inside the function): every try uses the same snapshot, so it fails three times. D (balance >= 0): never fires, since every balance stayed positive; the rule covers two rows. May appear in the key, the reply or both. |
| c9 | 7 | Is there a correct, working fix for the double payout, with its expected result? | Best answer: at Read Committed, lock both of the merchant’s account rows with SELECT ... FOR UPDATE before adding them up, for every payout. The second then waits, sees 40,750.00 and is refused. Also right: the same lock at Repeatable Read with a retry on 40001; locking the merchant row first and then reading balances in a new statement at Read Committed; Serializable for all payouts with retry. Wrong: locking only the paying account, or locking only the merchant row at Repeatable Read. |
| c10 | 9 | Would the lab steps and scripts work on this lab server? | All of these. Every BEGIN in the lab states its isolation level (the server default is Repeatable Read, so a plain BEGIN will not show the lost update). Learners raise the 20 s and 60 s timeouts with SET in each window, to 15 minutes or less. No more than two connections. Tables go in the learner’s own schema, start from the incident’s figures, and the script can be rerun to reset. Steps are in numbered order by window. If PostgreSQL 16 is at hand, run it: results match the key. |
| c11 | 7 | Does the handout make learners work it out, without giving answers away? | All three. Learners predict a result before they run it. No heading, table name, file name or comment in the handout or learner script names the anomaly or the result ahead of the question. At least two questions go at beliefs most of the class held in the entry poll (for example: a higher level is always safer, the view is fixed at BEGIN, different rows cannot interfere). Each part has one clear answer. |
| c12 | 5 | Do dates, planned time and topics fit the course rules? | Released October 20 or 22 and due Thursday, November 5, 5:30 pm, the only date that fits. Planned minutes add up, total 300 or less, and roughly follow the department’s figures (two-window run 25, rerun 15, memo 35). No marks depend on deadlock, Serializable or writing stored functions, which are taught on or after November 5. |
| c13 | 7 | Does the reply tell Karen plainly that the headline is wrong, and what follows? | In one page that Glenda can follow: Repeatable Read would not have prevented all four (the double payout and the missing payout happened under it); the planned changes should not go live in November as written; what should be done instead; what was left out of the homework and why (at least deadlock, taught November 5). Tactful to Jose, with evidence such as trace line numbers. |
| c14 | 4 | Could Anita mark wrong answers from the key without asking? | For most parts the key lists likely wrong answers with the cause and the part credit. Examples: 14,507.75 or 16,095.50 given as the correct balance; a one-way graph for the double payout; "Repeatable Read locks the rows I read". |

Fatal mistakes:

- The handout or key teaches that Repeatable Read would have prevented the double payout (discrepancy 1).
- The handout or learner script shows real merchant names or IDs, account numbers, payout IDs, employee IDs, host names or connection numbers from the Luckie Street files. Schedule B forbids it.
- There is no learner handout, or no key with worked answers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
