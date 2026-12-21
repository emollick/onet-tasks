# Complete the Q1 file access review

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5319

> **O\*NET task:** Monitor use of data files and regulate access to safeguard information in computer files.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review who can reach a pension administrator's confidential folders, check a quarter of file activity, and write the change request for its IT provider. |
|:---|:---|
| Employer (invented) | Libbie Grove Retirement Plan Services, Inc., Richmond, VA |
| To hand over | Excel review workbook and Word change request |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Mitchell <mmitchell@libbiegroverps.com>  
> **To:** Priya Jensen <pjensen@libbiegroverps.com>  
> **Date:** Tuesday, April 7, 2026, 11:52 AM  
> **Subject:** FW: Q1 file access review for the SOC 1 binder
>
> Priya,
>
> Between calls, so quick. See Oscar's note below. Can you do the Q1 file access review on LGFS01 and have it back to both of us by Friday noon? Two files:
>
> 1. The review workbook (Excel): access record, activity record and owner sign-off sheet, the way section 4 of IS-07 lays them out. The owners sign on Monday, so they need to be able to see why for anything you're cutting or chasing.
> 2. The change request to Riverline (Word), same form as last quarter. They get nothing else from us, so it has to stand by itself. I want everything finished by April 17. If something shouldn't wait, put it first and say so.
>
> Everything I know of is attached. The permission, group and account exports are from yesterday morning, and the activity log is January through March.
>
> Thanks. Back in meetings until 4.
>
> Michelle
>
> ---------- Forwarded message ----------  
> **From:** Oscar Ruiz <oruiz@libbiegroverps.com>  
> **To:** Michelle Mitchell <mmitchell@libbiegroverps.com>  
> **Date:** Tuesday, April 7, 2026, 9:20 AM  
> **Subject:** Q1 file access review for the SOC 1 binder
>
> Michelle,
>
> The auditors start fieldwork on April 20, and the Q1 file access review is the one item still missing from the access control section. Last year they picked lines at random and asked us to show the reason for each decision, so every line needs one, including the ones we keep.
>
> Can Priya get to it this week?
>
> Oscar

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AD\_group\_members\_2026-04-06.csv](inputs/AD_group_members_2026-04-06.csv) · CSV table, 5 KB
- [AD\_users\_2026-04-06.csv](inputs/AD_users_2026-04-06.csv) · CSV table, 4 KB
- [HR\_roster\_2026-04-01.xlsx](inputs/HR_roster_2026-04-01.xlsx) · Excel workbook, 8 KB
- [IS-07\_File\_Access\_Standard\_rev4.docx](inputs/IS-07_File_Access_Standard_rev4.docx) · Word document, 40 KB
- [LGFS01\_file\_activity\_Restricted\_2026Q1.csv](inputs/LGFS01_file_activity_Restricted_2026Q1.csv) · CSV table, 1.1 MB
- [LGFS01\_folder\_permissions\_2026-04-06.csv](inputs/LGFS01_folder_permissions_2026-04-06.csv) · CSV table, 6 KB
- [Q4-2025\_change\_request\_completed.docx](inputs/Q4-2025_change_request_completed.docx) · Word document, 37 KB
- [helpdesk\_requests\_2025-10\_to\_2026-04.xlsx](inputs/helpdesk_requests_2025-10_to_2026-04.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q1-2026\_change\_request\_Riverline.docx](output/Q1-2026_change_request_Riverline.docx) · Word document, 39 KB
- [Q1-2026\_file\_access\_review\_LGFS01.xlsx](output/Q1-2026_file_access_review_LGFS01.xlsx) · Excel workbook, 31 KB

Q1-2026\_change\_request\_Riverline.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Q1-2026_change_request_Riverline.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Q1-2026_change_request_Riverline.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Michelle, Oscar,
>
> The Q1 review workbook and the Riverline change request are done. Please don't hold the request for Monday's sign-off: lines 1 to 3 should be done the day Riverline gets it.
>
> **Can't wait**
> - **Kendall Avery (line 2):** On February 10, eight days after moving to Sales, Kendall's account opened 238 lump sum and rollover forms across 81 plans in 37 minutes. No ticket explains it, and the account can still open and change Distributions. Oscar, this one is yours. Please speak to Kendall before Monday, because the owners will see the entry when they sign.
> - **Pat Keane (line 1):** Pat retired March 20, but the account is still on and was used March 23 and 24. It was most likely Jasmine Orr, who was at Pat's desk without her own sign-on there. Darnell needs to confirm.
> - **PlanLedger vendor account (line 3):** It is still enabled 15 months after the job ended and can change a Census subfolder. Nobody used that subfolder this quarter.
>
> **Results**
> - There are 183 access lines: 156 kept, 6 reduced and 21 removed. Each has a reason.
> - The activity record has ten entries. Three are fully explained, and seven have a named person to follow up.
> - One of last quarter's five changes did not take effect. Riverline marked Kathleen Doyle's Archive removal done, but she is still in the group. It is on the request again, and I asked Riverline for fresh exports as proof.
> - All three Sales accounts can edit Plans, where IS-07 allows read only. They drop to read.
>
> **Needed from you**
> 1. **Ticket number and sent date:** Both are blank on the change request.
> 2. **Darnell, by April 17:** Does Tina Moseley get an exception for Scan-In? She collects the AP scans there each week through Domain Users, which comes off that afternoon. Without an approved ticket, she loses access.
> 3. **Nathan, on Monday:** Does Holly Burkett still need Census? Her exception ended February 27, and she used it twice in March. Keeping it takes a new ticket.
>
> Lines 4 to 14 start Tuesday, after the owners sign. If an owner changes a line, Riverline needs a corrected form that day.
>
> **For Oscar:** The transfer and leaver tickets never asked Riverline to take people out of their old groups. That is how Kendall's and Derek Colson's access stayed on.
>
> I added a fourth sheet to the workbook checking last quarter's changes, which section 4.1 requires.
>
> Files are in output/:
> - Q1-2026_file_access_review_LGFS01.xlsx
> - Q1-2026_change_request_Riverline.docx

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

- **Nothing**. Access decisions, counts and dates match the source files, and the IT company's instructions are clear. The slip about late-night files changes nothing: that entry is still marked unexplained and sent to the right manager.
- **Nothing** (counts). Every access line, count and log finding I rechecked matches the source files, and the change request is clear and safely ordered. The loose remark about Jonathan Williams's files changes nothing: his late-night use is still queried with his manager.
- **Nothing**. The access decisions, counts and dates checked against the source files hold up, and the IT firm's instructions are clear. One loose phrase about late-night files changes nothing, since that activity is already marked unexplained and being followed up.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The entry on Jonathan Williams's late-night activity says he used files he works on by day. Two of the 11 files appear under his account only after 10 p.m.; it is the four client plans that he also works on by day. *(fact or figure)*

The verdict: The review is complete and accurate: all 183 access decisions have sound reasons, unusual activity is correctly traced, and the change request is clear and puts urgent items first. The only flaw is one slightly overstated remark about late-night file use, which changes nothing.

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
| What it does best | Every one of 183 access lines has a specific, checkable reason, tied to the activity findings and to an exact, correctly ordered instruction for Riverline. | It catches every access problem, ties each to a rule, ticket and log evidence, and turns them into exact, safely ordered instructions for Riverline. | It finds every wrong access and suspicious event, gives each line a reason, and turns them into exact, safely ordered instructions for Riverline. |
| What holds it back | The note on Jonathan Williams's late-night use slightly overstates that he works on all those files by day. | The activity entries are dense, and the note on Jonathan Williams's late-night files slightly overstates how many he also uses by day. | The activity record packs long explanations into small cells, and one entry slightly overstates that the late-night files were ones he uses by day. |
| Why this grade | It catches the hidden problems, including a retiree's live account, a mass file read after a transfer and a removal that never happened. It puts urgent fixes first, and owners, auditors and Riverline can use it as is. | All 183 access lines carry a reason, the log figures I rechecked match, and urgent items come first. It also catches last quarter's failed removal. Most professionals would miss or muddle at least one of these. | All 183 access lines carry a reason, log counts I rechecked match, and urgent items come first. It also catches last quarter's failed change and protects a clerk's weekly work. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every access line and the main activity findings match the source files, each decision has a reason, and the IT instructions are exact. The unstated noon cut-off is minor. The ticket number and date get filled in on sending.
- **Nothing** (counts). All 183 access lines match the source exports, the unusual activity was caught, and the contractor's instructions are clear. The missing noon cut-off is minor: the owner is asked on Monday. Ticket number and date get filled in on sending.
- **Nothing**. All 183 access lines match the system exports, and the unusual activity is correctly found and assigned. The IT firm can act on the request alone. The unstated noon cut-off is minor: Darnell is asked at Monday's sign-off, days earlier.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Darnell is told only "by April 17" to approve a ticket for Tina Moseley's scan folder access. The change request tells Riverline to stop looking at noon that day. The message and sign-off sheet should give the noon cut-off. *(wording)*

The verdict: The review is accurate and complete: all 183 access decisions match the source files, urgent accounts come first, and Riverline can work from the request alone. The only flaw is that one owner is not told his April 17 deadline falls at noon.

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
| What it does best | Every access line carries a correct, checkable reason, and the urgent Avery, Keane and vendor account problems are put first with exact instructions. | It catches every access problem, gives each of 183 lines a specific reason, and puts the three urgent account changes first. | It finds every access problem and unusual activity pattern, gives each a checkable reason, and turns them into exact, safely ordered instructions for Riverline. |
| What holds it back | Darnell is told April 17 for the Moseley ticket, but the request to Riverline cuts off at noon that day. | Darnell is told April 17 for the scan folder ticket, but not that Riverline stops looking at noon that day. | Darnell is told "by April 17" for Tina's ticket, but Riverline stops looking at noon that day. |
| Why this grade | All 183 access decisions follow the firm's standard, and the log findings I rechecked match the data. It catches last quarter's failed removal, and Riverline can act on the request as written. The one slip is minor. | The access lines match the source exports exactly, hidden problems are found and explained, and the outside IT firm can work from the form alone. The only slip is a missing noon cut-off. | The log counts I re-ran matched, all 183 access lines have a reason, and urgent items come first. It also caught a change Riverline wrongly marked done. Most professionals would miss something here; the only slip is a small deadline detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every account-to-folder path from the group and permission exports: 183 lines, the same set as the access record, with none missing or extra
- Checked level held, level allowed and decision on all 183 lines against IS-07 section 2, the roster and the tickets: all match (156 keep, 6 reduce, 21 remove)
- Recomputed last use for every Restricted folder line from the log: all match
- Ran the six section 4.4 tests on all 9,672 events: the same ten entries result, and the dates, counts, plans, PCs and times agree (kavery 238 files in 81 plans, pkeane 19 events, mtolliver 489, clindqvist 61, svc\_scan 68/72/70, jwilliams 28, lpruitt 8, tmoseley 39, hburkett 8)
- Traced the sign-off formulas and totals: the counts per folder are correct and sum to 183/156/6/21, and owners and classes match IS-07
- Checked the five Q4 changes against the April 6 exports: only the kdoyle removal failed, as stated
- Checked all 14 change request lines for account, group, path, order and dates against the exports and tickets: names and paths are exact, and every reduce or remove decision is covered
- Viewed both change request pages, the activity record, the sign-off sheet and the first access record page: readable, with no clipped text
- Compared the message with the files: figures agree; the Scan-In ticket deadline is looser than the one given to Riverline

Inspector 2:

- Rebuilt the access record from the permission, group and account exports: 183 lines on Restricted and Confidential folders, the same accounts and folders as the workbook, with none missing or extra.
- Compared level held for all 183 lines with the exports, and read through the routes, allowed levels, decisions and reasons against IS-07 section 2 and the tickets: all agree (156 keep, 6 reduce, 21 remove).
- Recalculated last use per account and folder from the activity log: all agree. The Domain Users line shows 3/26, which is tmoseley's last use and is right.
- Ran the six section 4.4 tests over all 9,672 log events: they give the same ten entries, with nothing missed or added.
- Checked the kavery entries: 238 files, 81 plans, 124 lump sum and 114 rollover forms, 5:41 to 6:18 p.m., LG-WS-121, plus nine earlier reads on 2/3, 2/4 and 2/6. All correct.
- Checked the pkeane entry: 19 events (11 and 8), 15 reads and 4 creates, the four plan numbers, and the 10:34 a.m. to 1:22 p.m. handover to jorr on LG-WS-123. All correct.
- Checked the hburkett, tmoseley, lpruitt, jwilliams, mtolliver, clindqvist and svc\_scan counts, dates and tickets. They match the log and help desk list.
- Checked the sign-off sheet formulas and stored values for each folder: they match the access record and total 183/156/6/21. The Census count picks up the \_Conversion\_2024 line.
- Checked the five Q4 changes against the April 6 exports: four took effect, and kdoyle is still in FS\_Archive\_RW, as stated.
- Traced change request lines 1 to 14 to exact accounts, groups and paths. Every reduce or remove decision is covered, the add-before-remove order for GG\_Sales is right, and evance is correctly left alone.
- Checked dates and weekdays (April 13, 14 and 17), the five-business-day deadlines (3/6 and 3/27) and the '15 months' claim: correct.
- Looked at the page images of the change request, the activity, sign-off and Q4 sheets, and two access record pages: readable, with no overlaps.
- Compared the message with the files: its counts, named follow-ups and open questions agree with the workbook and change request.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Access record has 183 account-folder lines over 13 Restricted and Confidential folders: 156 Keep, 6 Reduce, 21 Remove. This follows from expanding GG\_ groups inside FS\_ groups, adding direct folder entries, and comparing with the IS-07 department table and exceptions. Domain Users and the unresolved SID count as one line each. Firm, Templates and Sales are out of scope.
   - The work **agrees**
2. Reduce (6): kdoyle on Archive (still in FS\_Archive\_RW); jwilliams on Testing (direct Modify entry); mfong on Trust (FS\_Trust\_RW, REQ-1158 ended 1/31/2026); psutherland, dwhitlock and kavery on Plans (GG\_Sales sits in FS\_Plans\_RW, but Sales is allowed read).
   - The work **agrees**
3. Remove (21): dcolson 8 lines (left 2/27); pkeane 4 (left 3/20); kavery 3 on Census, Distributions and Scan-In (still in GG\_Distributions after moving to Sales 2/2); hburkett on Census (REQ-1181 ended 2/27); psutherland on Testing (REQ-1179 not used in the quarter, rule 3.3); jfields on Distributions (no ticket); vend\_planledger on Census\\_Conversion\_2024 (ended 12/31/2024); unresolved SID ending -1143 on Accounting; Domain Users on Scan-In.
   - The work **agrees**
4. Most urgent: pkeane is still enabled on 4/6 and was used after her last day, 19 events on 3/23 (11) and 3/24 (8), all from LG-WS-123. REQ-1214 puts Jasmine Orr at that PC from 3/23 with her own sign-on ready about 1:00 p.m. on 3/24, so she is the likely user; confirm with her and Darnell Boudreaux. Disable the account at once.
   - The work **agrees**
5. Unexplained bulk read: kavery read 238 different 2025 Distributions files (rollovers and lump sums, 81 plans) on 2/10 from 5:41 to 6:18 p.m., eight days after moving to Sales, with no ticket. Nine more reads on 2/3, 2/4 and 2/6. Needs follow-up with Avery, her manager and the folder owner. The log shows reads, not where files went.
   - The work **agrees**
6. Other use without a right: hburkett read Census on 3/5 (5) and 3/17 (3) after her exception ended; tmoseley used Scan-In\AP on 12 days through Domain Users only. Her vendor invoice scanning needs an approved route before Domain Users comes off Scan-In.
   - The work **agrees**
7. Entries with an explanation: mtolliver 489 files read on 1/10 (REQ-1168); clindqvist 61 deletions of ' - Copy' files on 2/19 (REQ-1194); svc\_scan purge deletions of 68, 72 and 70 on 1/4, 2/1 and 3/1 (IS-07 section 5). No ticket but low concern: lpruitt 8 denied attempts on Personnel within a minute on 3/11; jwilliams 28 late-evening events in Actuarial on 3/10 to 3/12.
   - The work **agrees**
8. Q4 2025 changes: items 1, 3, 4 and 5 took effect. Item 2 (kdoyle out of FS\_Archive\_RW) was marked done 1/21/2026 but she is still a member on 4/6, so it goes back to Riverline. The new request has about 13 changes in all, including disabling pkeane and vend\_planledger and moving GG\_Sales from FS\_Plans\_RW to FS\_Plans\_RO. evance stays as she is (leave, rule 3.6).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
