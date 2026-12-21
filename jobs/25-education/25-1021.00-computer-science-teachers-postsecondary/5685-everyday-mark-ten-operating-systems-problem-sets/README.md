# Mark ten operating systems problem sets

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 5685

> **O\*NET task:** Evaluate and grade students' class work, laboratory work, assignments, and papers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Mark ten students' operating systems problem sets against the instructor's scheme, apply late rules, and write a page of feedback for each student. |
|:---|:---|
| Employer (invented) | Oakwood Apprentice College, Raleigh, NC |
| To hand over | Excel mark sheet and Word document of student feedback |
| Time a person needs from scratch | **9 hours** (three estimates: 8.5, 9, 9) |
| Left for a person after the AI | **3 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 3 minutes, 3 minutes, 4 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Abigail Simpson <asimpson@oakwoodapprentice.org>  
> **To:** Daniel Kennedy <dkennedy@oakwoodapprentice.org>  
> **Date:** Tuesday, February 17, 2026, 8:12 AM  
> **Subject:** FW: CSC 240 Problem Set 2, marking
>
> Daniel,
>
> You are taking Caleb's Problem Set 2. Ten scripts, all marked, by noon on Thursday. I release them to the students at 12:30, so what you send me must be ready to go out as it stands.
>
> Two files:
>
> 1. **PS2_mark_sheet.xlsx**, on the attached template. Points for every part, late penalties applied, and the Deductions tab complete.
> 2. **PS2_feedback.docx**, one page per student, in candidate order.
>
> Follow Caleb's scheme for the points and AS-07 for everything else. The sponsor companies reimburse tuition on these marks, and they do query them. The same mistake must cost the same on every script, and every total must add up. "Good work" and "see notes" are not feedback.
>
> No covering memo. The two files are enough.
>
> Abigail Simpson  
> Academic Dean, Oakwood Apprentice College, Raleigh
>
> ---
>
> **From:** Caleb Dominguez  
> **To:** Abigail Simpson  
> **Sent:** Monday, February 16, 2026, 9:20 PM  
> **Subject:** CSC 240 Problem Set 2, marking
>
> Abigail,
>
> The trial is now expected to run to the end of the month, so I can't get to PS2. Everything is attached: the handout, my marking scheme, the scripts in one PDF, the submission log and the blank mark sheet.
>
> Two things for whoever takes it:
>
> - I gave candidate 4127 an extension to Sunday, February 15, 11:59 p.m. The log doesn't know about it.
> - There is no written answer key. I change the numbers every term and work the problems myself before I start marking.
>
> Thanks, and sorry for the short notice.
>
> Caleb

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AS-07\_Marking\_and\_Feedback\_Standard.pdf](inputs/AS-07_Marking_and_Feedback_Standard.pdf) · PDF, 31 KB
- [PS2\_handout.pdf](inputs/PS2_handout.pdf) · PDF, 83 KB
- [PS2\_mark\_sheet\_template.xlsx](inputs/PS2_mark_sheet_template.xlsx) · Excel workbook, 7 KB
- [PS2\_marking\_scheme.docx](inputs/PS2_marking_scheme.docx) · Word document, 38 KB
- [PS2\_submission\_log.csv](inputs/PS2_submission_log.csv) · CSV table, 1 KB
- [PS2\_submissions\_batch.pdf](inputs/PS2_submissions_batch.pdf) · PDF, 532 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS2\_feedback.docx](output/PS2_feedback.docx) · Word document, 50 KB
- [PS2\_mark\_sheet.xlsx](output/PS2_mark_sheet.xlsx) · Excel workbook, 15 KB

PS2\_feedback.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PS2_feedback.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PS2_feedback.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Abigail,
>
> The PS2 mark sheet and the feedback pages are attached, with all ten scripts marked. I worked the problems myself first, since there is no key, and checked later parts against each student's own earlier figures. The totals, the Deductions tab and the feedback pages agree.
>
> | Candidate | Before penalty | Late penalty | Final (of 50) |
> |---|---|---|---|
> | 4102 | 48.5 | – | 48.5 |
> | 4105 | 41 | – | 41 |
> | 4109 | 43.5 | – | 43.5 |
> | 4113 | 42 | – | 42 |
> | 4118 | 24.5 | – | 24.5 |
> | 4121 | 45.5 | – | 45.5 |
> | 4127 | 48.5 | – | 48.5 |
> | 4130 | 44 | 5 | 39 |
> | 4134 | 37 | – | 37 |
> | 4139 | 48.5 | 10 | 38.5 |
>
> **Late work.** The log flags four scripts as late, but only two lose points. The reasons are in cell comments in the Days late column.
> - **4127** met Caleb's extended deadline.
> - **4134** arrived 9 minutes after the deadline, inside the grace period.
> - **4130** counts as one day late.
> - **4139** counts as two days late.
>
> 4118 is the only student below 60%, and the page carries the Learning Center invitation.
>
> **Three judgment calls a sponsor might query**
> - **4134, 3b (2 of 6):** the two counting semaphores are swapped throughout. The scheme gives each wait and each signal its own point, so I took off all four.
> - **4113, 2c (2 of 3):** the threads use two different locks. I took off the lock point only, because the values and the reason given are correct for one shared lock.
> - **4130, 3b (5 of 6):** the producer never takes the mutex. I charged that once and kept the point for waiting on the right semaphore.
>
> **Please check:** I entered "Daniel Kennedy" as marker and February 17, 2026 as the date marked. Change the date if you record it differently.
>
> Late penalties appear only on the Marks tab. The Deductions tab lists points lost in the parts, so it agrees with "Total before penalty", not with the final mark.
>
> Files are in output/:
> - PS2_mark_sheet.xlsx
> - PS2_feedback.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 1 | 0 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I checked all ten students' marks, totals and late penalties against the scripts and rules, and they are right. Each student gets one clear, specific page. One loosely worded remark to one student changes no mark or advice.
- **Nothing** (the middle answer). All ten scripts are marked correctly and consistently, totals and late penalties agree, and each student gets a clear page. One overstated remark about a scheduling method changes no mark and leaves the main advice sound.
- **Nothing**. Marks, totals and late penalties are right and consistent, and every lost point is explained. One side remark to one student is slightly too narrow, but it changes no mark and not the advice given.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. In candidate 4105's 1d feedback, reword the sentence to say SRTF gives the lowest average waiting and turnaround times, but not necessarily the best response time.
- **4 minutes** (counts). In candidate 4105's 1d comment, reword the sentence to say SRTF gives the lowest average waiting and turnaround times, but not the best response time; leave the mark alone.
- **4 minutes**. In candidate 4105's 1d comment, rewrite the one sentence to say SRTF gives the lowest average waiting and turnaround times, but not the best response time; leave the mark unchanged.

**Confirmed mistakes**

Mistakes that matter:

1. Candidate 4105's feedback on 1d says the SRTF scheduling method is "optimal only for average waiting time". It also gives the lowest average turnaround time, as the student had implied, so the comment teaches something false. The mark is still right. *(fact or figure)*

The verdict: The marks, late penalties and deductions are all correct, consistent and add up, and each student gets a specific one-page explanation. One sentence needs fixing before release: candidate 4105 is wrongly told that a scheduling method is optimal only for waiting time.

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
| What it does best | Marks apply the scheme, follow-through and late rules consistently on all ten scripts, and the feedback shows each student exactly how to fix each error. | Every mark follows the scheme, carries student errors forward fairly, handles late work correctly, and matches a specific reason on the Deductions tab. | Every part is marked to the scheme, the same mistake costs the same on every script, and lateness and follow-through cases are handled correctly. |
| What holds it back | One comment to candidate 4105 wrongly says SRTF is optimal only for average waiting time, when it also minimises average turnaround. | Candidate 4105 is wrongly told that SRTF is optimal only for average waiting time, a false statement going straight to a student. | One feedback line tells candidate 4105 that SRTF is optimal only for average waiting time, which is false and would go out to the student. |
| Why this grade | Marks, penalties and totals held up when I checked them against the scripts, and every lost point is explained specifically. One sentence of theory is wrong but changes no mark. Most markers working to this deadline would slip more. | I checked all ten scripts and found the points, penalties and totals right and consistent. Each student gets one clear page showing how to fix each mistake. One wrong sentence to one student changes no mark. | Marks, totals, late penalties and reasons all hold up against the ten scripts, and each student gets one specific page they can learn from. One wrong sentence in one student's feedback changes no mark. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Marks, totals, late penalties and reasons follow the scheme and college rules, and the same mistakes cost the same. Each student gets one clear, specific page. One overstated phrase about a scheduling method changes no mark or advice.
- **Nothing** (the middle answer). All ten scripts are marked to the scheme, totals and deductions agree, late penalties are right, and each student gets one clear page. One loosely worded sentence for candidate 4105 changes no mark and no advice.
- **Nothing**. All ten scripts are marked correctly and consistently, totals and penalties add up, and each student gets a clear page. One overstated sentence to one student changes no mark and leaves the main lesson right.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. In candidate 4105's feedback on 1d, reword one sentence to say SRTF gives the lowest average waiting and turnaround times, but not the best response time; leave the mark unchanged.
- **3 minutes** (counts). In candidate 4105's 1d feedback, reword the sentence to say SRTF gives the lowest average waiting and turnaround times, but not the best response time; leave the mark alone.
- **4 minutes**. On candidate 4105's page, reword the 1d sentence to say SRTF gives the lowest average waiting and turnaround times, but not the best response time; leave the mark unchanged.

### Confirmed mistakes

Mistakes that matter:

1. Candidate 4105's feedback on 1d says the SRTF scheduling method "is optimal only for average waiting time". It also gives the lowest average turnaround time, as the student had correctly suggested. The mark of 1 out of 3 is still right. *(fact or figure)*

The verdict: All ten scripts are marked accurately and consistently, with correct totals, late penalties and deductions, and each student gets a clear, specific page. One sentence on candidate 4105's page teaches a false fact about scheduling and should be corrected before release.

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
| What it does best | Marks follow the scheme consistently on all ten scripts, crediting work carried on from earlier errors, with totals, deductions and feedback pages all agreeing. | Every mark follows the scheme consistently, with carried-forward errors and late penalties handled correctly, and each student gets specific corrections they can act on. | Marks are right and consistent across all ten scripts, and each deduction is explained so the student can fix the mistake from the page alone. |
| What holds it back | One student's page wrongly says SRTF is optimal only for average waiting time, contradicting a correct point the student made. | Candidate 4105's page wrongly says SRTF is optimal only for average waiting time, contradicting a correct point the student made about turnaround. | Candidate 4105 is wrongly told that SRTF is optimal only for waiting time, contradicting a correct point the student made. |
| Why this grade | Marks, late penalties and reasons held up against the scripts and rules, and each student gets a specific, usable page. One wrong sentence of theory changes no mark. Most experienced markers would leave more inconsistencies. | I found no wrong marks, totals or late penalties, and the deductions match the feedback. Each page explains errors in the student's own work. One misleading sentence to one student changes no mark. Most markers would slip more often. | Every mark, penalty and total I checked holds up, and the tricky late cases and carried-forward errors are handled correctly. The feedback is specific and fits one page each. One wrong sentence changes no mark. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all four problems from the handout (SRTF and RR charts, averages, race values, Need matrix, safe sequences, P4's request) before opening the marks; the true answers given in the feedback match mine.
- Marked all ten scripts independently against the scheme with follow-through; all 140 part marks and all ten totals agree with the mark sheet.
- Compared the Deductions tab with the Marks tab by script; points lost agree for every candidate and part.
- Checked late penalties against the log, the 15-minute grace period and 4127's extension; 4130 at 1 day (-5), 4139 at 2 days (-10) and 4127 and 4134 at no penalty are right.
- Checked that the same error costs the same across scripts (missing reason in 2c, missing 10 in 2a, wrong waiting definition in 1c, no safety run in 4c); consistent.
- Checked the feedback pages: ten pages, one per candidate in order, with part, problem and final marks matching the sheet, and the Learning Center invitation only on 4118; nothing cut off or overlapping.
- Recomputed the figures quoted in the feedback (4118's own averages 8.8/4.0/10.2/5.4, 4130's corrected 6.0, Work vectors, true answers after follow-through); all right.
- Checked the technical statements made to students; one is false (4105, 1d).

Inspector 2:

- Worked all four problems independently (code for round robin, by hand for the rest): the SRTF and RR charts, averages 8.4/3.6 and 11.4/6.6, race values 8/10/13/16, Need matrix, safe sequences and the refusal in 4c match the feedback's true answers.
- Marked all ten scripts part by part against the scheme, with follow-through: every part mark matches or is a defensible, disclosed judgment (4113 2c, 4130 3b, 4134 3b).
- Compared the Deductions tab with the Marks tab by script: every part agrees and nothing is left over; totals and late-penalty formulas are correct.
- Late work checked against the log, the 4127 extension and AS-07: 4127 and 4134 on time, 4130 one day (-5), 4139 two days (-10). All correct.
- Consistency of repeated errors (missing 10, no reason in 2c, no figure in 1d, safety check skipped in 4c, swapped or missing semaphores): charged the same on each script.
- Feedback pages: ten pages in candidate order; marks match the sheet; strengths, practice points, true answers and the Learning Center invitation for 4118 are present and accurate.
- Checked the technical statements in the feedback: one false statement found, on 4105's page under 1d.
- Viewed all the scripts except the last two pages of 4139 (read as text), and sample pages of the feedback and mark sheet: the charts match the extracted text and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Marks by candidate, points before penalty -> final out of 50 (allow about 1 point either way per script where a part needs judgment): 4102 48.5 -> 48.5; 4105 41 -> 41; 4109 43.5 -> 43.5; 4113 42 -> 42; 4118 24.5 -> 24.5; 4121 45.5 -> 45.5; 4127 48.5 -> 48.5; 4130 44 -> 39; 4134 37 -> 37; 4139 48.5 -> 38.5.
   - The work **agrees**
2. Part marks in order 1a,1b,1c,1d,2a,2b,2c,3a,3b,3c,4a,4b,4c,4d: 4102: 4,4,4.5,3,4,3,2,3,6,3,3,4,3,2; 4105: 4,3,5,1,3,3,1,3,6,1,3,4,2,2; 4109: 1,4,5,3,4,3,3,1,6,3,2.5,4,3,1; 4113: 4,4,3,2,3,3,2,3,5,3,3,2,3,2; 4118: 3,2,4,0.5,2,0,0,2,5,0,3,2,1,0; 4121: 3,4,5,3,4,2,3,3,5,3,3,4,2.5,1; 4127: 4,4,5,2.5,3,3,3,3,6,3,3,4,3,2; 4130: 4,3,4.5,3,4,1,2,3,5,3,3,3.5,3,2; 4134: 4,4,3,3,2,3,3,3,2,2,3,2,2,1; 4139: 4,4,5,2,4,3,3,3,6,3,2.5,4,3,2.
   - The work **agrees**
3. Late penalties: only 4130 (2 hours late, 1 day, -5) and 4139 (received Saturday 4:20 p.m., 2 days, -10). 4127 is inside the instructor's extension and 4134 is inside the 15-minute grace period although the log flags both LATE. 4121 is marked on attempt 2. The penalty is 10% of the 50 points available, not of the points earned.
   - The work **agrees**
4. Problem 1 true results: SRTF P1 0-3, P2 3-5, P3 5-6, P1 6-11, P5 11-16, P4 16-24, average turnaround 8.4 and waiting 3.6. RR q=3 P1 0-3, P2 3-5, P1 5-8, P3 8-9, P4 9-12, P5 12-15, P1 15-17, P4 17-20, P5 20-22, P4 22-24, averages 11.4 and 6.6. 1c is marked on the student's own chart: 4105, 4109 and 4121 keep all 5; 4113 (completion - burst) and 4134 (start - arrival) each lose 2 for a wrong waiting-time definition; 4118 loses 1 for missing averages; 4102 loses 0.5 for the RR average waiting 6.4 instead of 6.6; 4130 loses 0.5 for P5's RR waiting 5 instead of 6.
   - The work **agrees**
5. Problem 2 true results: possible values 8, 10, 13, 16; with one shared mutex 13 and 16 remain because a lock does not fix the order. 2a: 4105 and 4127 omit 10 (-1 each), 4113 adds 5 (-1), 4118 and 4134 give only two values (-2 each). 2b: 4121's trace ends at 10 (2 of 3), 4130 is prose only (1 of 3), 4118 blank. 2c: 4113 uses two different mutexes (-1), 4118 locks only the store and says always 16 (0), 4105 says only 16 (1 of 3), 4102 and 4130 give no reason (-1 each, same cost).
   - The work **agrees**
6. Problem 3 true results: empty 8, full 0, mutex 1. 3a: 4109 swaps empty and full (-2, not charged again in 3b), 4118 starts mutex at 0 (-1). 3b: 4113 never signals empty in the consumer (-1), 4121's consumer signals full instead of empty (-1), 4118 updates in outside the mutex (-1), 4130's producer has no mutex although there are two producers (-1), 4134 reverses the counting semaphores in both routines (-4). 4127 signalling before releasing the mutex and 4139's helper functions are correct. 3c is deadlock once the buffer is full: 4105 says it only slows down (1 of 3), 4134 does not explain why consumers cannot wake the producer (2 of 3), 4118 says race condition (0).
   - The work **agrees**
7. Problem 4 true results: Need P0 (5,5,1), P1 (3,0,0), P2 (4,0,1), P3 (1,1,3), P4 (3,5,3); six safe sequences: P1 P3 P2, P3 P1 P2 or P3 P2 P1, each followed by P0 P4 or P4 P0. After granting P4 (0,1,2), Available is (3,1,1), only P1 can finish, Work (3,2,2), so the state is unsafe and the request is refused.
   - The work **agrees**
8. Problem 4 marking: 4139's wrong Need for P2 (3 instead of 4 in A) costs 0.5 in 4a only; its sequence starting with P2 and its decision to grant are right on its own matrix and earn full follow-through, and the feedback must give the true answer (refuse). 4109's wrong P0 entry costs 0.5 only. 4113's sequence P1, P2 is invalid (P2 needs 4 A, 3 free), -2. 4134 adds Max instead of Allocation, -2 in 4b, and tests only P4 in 4c, -1. 4130 has one addition slip in Work after P2, -0.5. 4121 does not reduce P4's Need, -0.5. 4105 and 4118 grant without rerunning the safety check (2 of 3 and 1 of 3). 4118 is the only script under 60% before penalty, so it gets the Learning Center invitation.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
