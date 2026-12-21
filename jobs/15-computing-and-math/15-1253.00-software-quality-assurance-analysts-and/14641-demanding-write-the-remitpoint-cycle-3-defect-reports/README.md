# Write the RemitPoint Cycle 3 defect reports

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14641

> **O\*NET task:** Document software defects, using a bug tracking system, and report defects to software developers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 37 rough tester notes, logs and data extracts into tracker-ready defect reports and a two-page memo telling developers what to fix first. |
|:---|:---|
| Employer (invented) | Fort Shelby Benefit Administrators, Inc., Detroit, MI |
| To hand over | Excel tracker import workbook (new issues, updates, dispositions) and a Word memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **15 minutes**, so 98.9% of a person's time is saved (three judges: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **FORT SHELBY BENEFIT ADMINISTRATORS, INC.**  
> Detroit, Michigan
>
> **MEMORANDUM**
>
> **TO:** Senior Quality Assurance Analyst  
> **FROM:** Carolyn Romero, Manager, Quality Assurance  
> **DATE:** Friday, July 17, 2026  
> **SUBJECT:** RemitPoint 6.4.0, defect reports from Test Cycle 3
>
> Test Cycle 3 closed this afternoon. Bobby Grant, Ama Walker, Juan Soto and Anna Padilla left 37 rows in the session log. None of it has been entered in the tracker. Please turn it into defect reports that the developers can work from without coming back to us.
>
> I require two items by 9:00 a.m. on Monday, July 20, ahead of triage at 10:00.
>
> **1. The tracker import workbook (.xlsx).** Follow the layout in QA-STD-07: new issues, changes to existing issues, and a disposition for each of the 37 rows. I will load it as it stands, so every entry must be complete. Where the logs or the replay extract allow it, state the conditions under which a fault occurs and how much is affected.
>
> **2. A memorandum to Daniel Martin, Development Lead (.docx, two pages at most).** It will go to the whole development distribution list. It should state:
>
> - what Cycle 3 found, in order of importance;
> - which code changes you recommend for rc4. Development can take no more than four. Give your reasons for those chosen and for those left out;
> - what you ask of Alexander Sorensen's platform group;
> - what can wait, and until when;
> - what we have not been able to establish.
>
> The attached files are the session log and its screenshots, the application and gateway logs for July 13 to 17, the gateway configuration, the two replay R3 extracts, the tracker export, the build notes, the specification extract, the reporting standard, and Rebecca Santiago's message of July 9 about the waiver.
>
> The testers are on leave until Tuesday, and the QA environment is closed for the weekend. Please work from what is in the files. Where they do not settle a point, say so in the report.
>
> Carolyn Romero

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cycle3\_screenshots.pdf](inputs/Cycle3_screenshots.pdf) · PDF, 308 KB
- [Cycle3\_session\_log.xlsx](inputs/Cycle3_session_log.xlsx) · Excel workbook, 12 KB
- [QA-STD-07\_Defect\_Reporting\_Standard.docx](inputs/QA-STD-07_Defect_Reporting_Standard.docx) · Word document, 39 KB
- [RE\_first-offense\_waiver\_6.4.eml](inputs/RE_first-offense_waiver_6.4.eml) · email, 1 KB
- [RP\_tracker\_export\_2026-07-17.csv](inputs/RP_tracker_export_2026-07-17.csv) · CSV table, 12 KB
- [RemitPoint\_6.4.0\_build\_notes.txt](inputs/RemitPoint_6.4.0_build_notes.txt) · text, 2 KB
- [RemitPoint\_6.4\_functional\_spec\_extract.pdf](inputs/RemitPoint_6.4_functional_spec_extract.pdf) · PDF, 45 KB
- [gateway\_access\_2026-07-13\_17.log](inputs/gateway_access_2026-07-13_17.log) · log, 233 KB
- [remitpoint-gateway.conf](inputs/remitpoint-gateway.conf) · CONF file, 1 KB
- [remitpoint\_qa\_app\_2026-07-13\_17.log](inputs/remitpoint_qa_app_2026-07-13_17.log) · log, 718 KB
- [replay\_R3\_lines\_640.csv](inputs/replay_R3_lines_640.csv) · CSV table, 281 KB
- [replay\_R3\_remittances.csv](inputs/replay_R3_remittances.csv) · CSV table, 61 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RemitPoint\_6.4.0\_Cycle3\_memo\_to\_Development.docx](output/RemitPoint_6.4.0_Cycle3_memo_to_Development.docx) · Word document, 40 KB
- [RemitPoint\_6.4.0\_Cycle3\_tracker\_import.xlsx](output/RemitPoint_6.4.0_Cycle3_tracker_import.xlsx) · Excel workbook, 24 KB

RemitPoint\_6.4.0\_Cycle3\_memo\_to\_Development.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RemitPoint_6.4.0_Cycle3_memo_to_Development.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RemitPoint_6.4.0_Cycle3_memo_to_Development.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The tracker import workbook and the memorandum to Daniel Martin (two pages) are ready. The workbook has 12 new issues, 5 changes to existing issues, and a disposition for each of the 37 rows.
>
> **Before triage**
> - **Tell Cheryl Cunningham today.** Three issues are Restricted: NEW-02, NEW-03 and NEW-09. QA-STD-07 requires notice on the business day an issue is identified. NEW-02 was logged on July 15 and NEW-03 on July 17, and I found no sign she was told. NEW-09 is not in the session log; I found it in the application log.
> - **Keep the workbook off the distribution list.** It contains the Restricted details. The memo gives only their references, components and severity. The log files and O-22.png contain Social Security numbers and member names, so neither should be attached unredacted.
>
> **What changes the picture**
> - **One QA server never received rc3.** qa-app-02 ran rc2 all week, although testers logged everything as rc3. The RP-1187 fix works in rc3, so I marked it Closed.
> - **Do not release the rounding fix without the gateway change.** Correct remittances are being held over half-cent rounding, 110 of 360 in the replay. That same fault now stops the second copy of a doubled upload from posting. With it fixed alone, employers could be debited twice.
> - **RP-1201 is not cosmetic.** Evening submissions get the next day's date. In the replay, 16 on-time remittances were charged \$90,331.94 in liquidated damages.
> - **Production has a fault too.** Due dates ignore federal holidays. In February, 9 on-time employers in the replay set were charged \$41,054.67 in liquidated damages. Rebecca Santiago and the fund office need to decide on refunds.
>
> **Recommended for rc4:** NEW-01, RP-1201, NEW-02 and NEW-03. RP-1195 is first reserve. It can wait for August 24 only if employers are told the workaround before July 27.
>
> **Please check**
> - The production build string, 6.3.2+b355, comes from the example in QA-STD-07. The build notes do not give the build number.
> - I rated NEW-03 S1 for what it may allow. Nobody has tested whether data can be reached that way.
> - RP-1201 belongs under Assessments rather than Receipts, but the Updates sheet has no component column. Someone must change it by hand.
>
> What the files could not settle is stated in each issue and summarized in the memo.
>
> Files are in output/:
> - RemitPoint_6.4.0_Cycle3_tracker_import.xlsx
> - RemitPoint_6.4.0_Cycle3_memo_to_Development.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The findings, priorities and recommendations hold up and follow the reporting standard. But one fix is postponed because employers can work around it, and the workaround described fails for payroll files with accented names, leaving members' hours held.
  - Correct the advice for employers on misread files, in the issue and the memo: files with accented names must be imported as UTF-8 before being saved again. (12 minutes)
- **15 minutes** (counts). The findings, priorities and four recommended fixes are sound and well evidenced. But one serious fault is postponed on the strength of a workaround that fails for names with accents, so employers following it would still have members' hours held.
  - Correct the advice for misread files in the tracker entry and memo: payroll files with accented names must be imported into Excel as UTF-8 before re-saving, or they stay garbled. (15 minutes)
- **15 minutes**. The findings, figures I checked and recommendations hold up, and the layout follows the standard. But employers would be given a workaround that fails for accented names, and postponing that fix depends on it.
  - Correct the employer workaround for misread files in the RP-1195 entry and the memo: files with accented names must be imported into Excel as UTF-8 before re-saving. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says employers can avoid the misread-file fault (RP-1195) by re-saving as "CSV (Comma delimited)". For payroll-vendor files with accented names, opening and re-saving in Excel keeps the garbled names, so the file is held again. It needs importing as UTF-8 first. *(reasoning or advice)*

Slips that would do no harm:

1. The lead issue's summary and the memo say the rounding fault leaves totals 1 to 25 cents low. That is true only of the replay; large test files cited in the same issue were short by up to \$13.44. *(fact or figure)*

The verdict: Thorough, accurate work: it traces the faults correctly, finds the server left on the old build, and picks four sound fixes. One flaw matters: the workaround used to postpone the misread-file fault fails for payroll-vendor files, so members' hours could stay held.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It traces conflicting test results to one server running the old build, and warns that fixing the rounding fault alone would debit employers twice. | It traces symptoms to true causes across logs and replay data, including a server running the old build and a rounding fault masking double debits. | It traces faults to real causes across logs and configuration, and warns that fixing the rounding alone would let employers be debited twice. |
| What holds it back | The re-save workaround for misread files fails for payroll-vendor files with accented names, and it is the main reason given for deferring that fix. | The workaround for misread payroll files fails for vendor files with accented names, and deferring that fix to August rests on it. | The re-save workaround for misread files fails for vendor files with accented names, and that workaround helps justify leaving RP-1195 out of rc4. |
| Why this grade | All 37 rows are resolved with evidence, conditions and amounts. It finds faults the testers missed, including wrong holiday charges in production, and keeps restricted details out of the memo. One flawed workaround needs correcting but does not undo this. | All 37 rows are resolved with checkable evidence, sound release choices and restricted details kept out of the memo. It finds faults the testers missed. One flawed workaround needs correcting, but most professionals would miss more. | All 37 rows are sorted correctly, and it finds faults the testers missed, including one server running the old build. The replay figures I recomputed match. One flawed workaround needs correcting, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 360 R3 replay remittances from the line file: half-even rounding reproduces line\_total\_640 and half-up reproduces control\_total\_640, 360 of 360 each. The 110 holds, \$6,929,376.28, 191,948 hours, 307 of 934 members and the -7.48 total all confirmed.
- Recalculated the replay at June 2026 rates: 123 held (A01 74, A04 36, A02 13). For May files, 22 of 60 remittances and 290 of 716 members. All confirmed.
- Recalculated received dates and late charges: 65 wrong dates; 16 on-time remittances charged \$90,331.94 LD and \$296.99 interest; 9 more with \$182.41 extra interest. Confirmed.
- Recalculated due dates with federal holidays: 9 on-time remittances charged \$41,054.67 LD and \$134.97 interest; 8 late ones overcharged \$153.13. Confirmed.
- Traced builds by server: qa-app-02 ran rc2 all week and took 20 of 46 upload requests. The RP-1187 passes were on rc3 and the failures on rc2. Confirmed.
- Matched the gateway log to the application log: 5 doubled uploads, with tokens, request ids, remittance numbers and 30-second timings as stated. Confirmed.
- Compared the stated 1 to 25 cent shortfall with every H2 hold logged in Cycle 3: five of the holds cited as evidence exceed it.
- Tested the RP-1195 workaround at byte level: UTF-8 without a byte order mark, read as Windows-1252 and saved as Windows-1252, gives the same bytes back.
- Checked all 37 dispositions against the specification, CR-218, the tracker export and the logs: outcomes hold up.
- Checked the import layout, the 120-character summary limit, the Restricted flags, SSNs and member names in the files, and the two-page memo limit: no fault found.

Inspector 2:

- Recalculated all 360 replay remittances from the line file: half-even rounding gives line\_total\_640 and half-up gives control\_total\_640 for 360 of 360. 110 are held H2 (74 A01, 36 A04), \$6,929,376.28, 191,948 hours, 307 of 934 members. All match the work.
- Re-ran the replay at June 2026 rates: 123 of 360 held, and 22 of 60 May remittances with 290 of 716 members. Matches.
- Received dates: 65 of 360 wrong, and 16 on-time remittances charged \$90,331.94 LD and \$296.99 interest. Nine others carry an extra day of interest, \$182.41. Matches.
- Holiday due date: 9 on-time remittances charged \$41,054.67 LD and \$134.97 interest in production, and 8 late ones overcharged \$153.13. The next affected due date is February 15, 2027. Matches.
- Server builds: qa-app-02 ran rc2 all week, and 20 of 46 accepted upload requests ran on it. RP-1187 passes on rc3 and failed only on rc2. Matches.
- Gateway and application logs: 5 uploads over 30 seconds, each with one client request, two upstreams and two remittances under the same token. Timing is 24 to 26 ms a line. Matches. The proposed nginx change is sound.
- Every full request id in the workbook exists in the application log. Remittance numbers, amounts and times read against the logs agree.
- Checked all 37 dispositions against the session log, specification, logs and tracker. Outcomes hold up, and issue references agree with the Observations columns.
- Layout against QA-STD-07: columns and order correct, summaries within 120 characters. A pattern search of the workbook found no SSNs and none of the member names that appear in the logs. The memo is two pages.
- Tested the RP-1195 workaround on the three accented surnames. UTF-8 bytes read as Windows-1252 and saved again as Windows-1252 come out identical, so the fault remains.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NAMES: 'replay' = 360 production remittances re-run in rc3. LD = liquidated damages, a 10 percent late charge. H2 = held because totals differ. H1 = held because a member is not matched.
   - The work **agrees**
2. SERVER FOR EACH ROW (log times are UTC, session log times are Detroit, 4 hours earlier). qa-app-02, really rc2: O-02, O-03, O-08, O-10, O-16, O-25, O-28, O-33. qa-app-01, rc3: O-01, O-04, O-05, O-06, O-07, O-09, O-11 to O-15, O-17 to O-19, O-22 to O-24, O-30, O-31, O-36, O-37. The second copy of each duplicated upload ran on the other server. The replay ran on qa-app-01, rc3.
   - The work **agrees**
3. EXPECTED NEW ISSUES (order and numbering free)<br>1. Rounding, Contributions or Posting, S1 P1, found in 6.4.0-rc3+b412, caused by RP-1163. O-01, O-02, O-20 (part), O-31, O-32. Example: 160.5 h x 13.65 = 2,190.825, correct 2,190.83, system 2,190.82. In the replay 748 fund amounts on 483 of 4,405 lines are one cent short; 110 remittances are held, total shortfall \$7.48, differences from -0.01 to -0.25. All 110 Inside Electrical and Structural Iron remittances with a half-hour line are held. Pipe Trades (39 such remittances) and Sheet Metal (17) escape because their rates through May 2026 are all even cents. With June 2026 rates, 13 Pipe Trades remittances in the replay would also be held (123 in all). In live tests 9 remittances were held H2, all on the rc3 server. H2 cannot be released by hand, so the hours miss the eligibility run on the 25th and members can lose coverage.<br>2. Duplicate remittances, Upload, S1 P1. O-11, O-12, O-13, O-14, O-36. Found in rc3+b412 and rc2+b398 (gateway template 2.0/2.1). Type Defect or Environment accepted. Gateway log, five POST lines with two server addresses: July 14 9:50 and 9:53 (504, 504), July 14 10:59, July 15 15:18 (reported by nobody), July 17 8:56 (504, 201). One request id appears on both servers with the same token. Ten remittances: R26-070134, 137, 139, 141, 144, 145, 173, 175, 193, 196, for four intended reports. Smallest duplicated file 1,168 lines, 30.7 s; largest single one 1,120 lines, 28.8 s. O-13 sent one click only, so the double-click guard works. Today's production is not exposed: one server, gateway template 1.8.<br>3. Roster CSV download not checked for employer, Roster, S1 P1, Restricted. O-22, O-23 (O-15 is normal, fund staff role). Seen on rc3 (July 15 14:09Z) and on rc2 (July 16 20:04Z, not reported). New in rc2 (RP-1156), so not in production 6.3.2.<br>4. Surname search fails on an apostrophe, probable SQL injection, Roster, S1 P1, Restricted. O-37. Request 9c36ce6e..., July 17 14:12Z. New with RP-1131. 'Probable' or 'suspected' is right; nobody has exploited it.<br>5. Federal holiday ignored in the due date, Assessments, S1, P2. O-29. Affects 6.3.2 and 6.4.0. Nine remittances received February 17: P26-014465, 468, 471, 473, 477, 481, 482, 486, 488. LD charged in production \$41,054.67 (replay \$41,060.13) plus \$134.97 interest. Eight later January-hours remittances carry one day's interest too much. It can wait for 6.4.1: the next affected due date is Monday, February 15, 2027, Presidents' Day. The past overcharges should not wait. P1 is accepted if argued, but not at the cost of a release-blocking fault.<br>6. Full SSN in application log, Restricted, S1 or S2, P1 or P2. In no tester row. 15 lines from MemberMatcher, 14 on qa-app-01 and 1 on qa-app-02.<br>7. Roster pages repeat one record and skip one, Roster, S2 or S3, Needs Confirmation, found in rc2+b398. O-25.<br>8. Error message row number one too low (header not counted, spec 3.3), Upload, S3 P3. O-06.<br>9. 'Liquidated Damges' spelling, Upload or Web, S4 P3. O-06. Items 8 and 9 must be two issues.<br>10. qa-app-02 left on rc2, Environment, S2 (S1 accepted), P1. Explains O-02, O-03, O-16.
   - The work **agrees**
4. EXPECTED UPDATES<br>RP-1201: update, S1 P1, new summary. O-09, O-10, O-28, O-35. In all builds since rc1 (RP-1102). The 16 remittances: P26-014324, 327, 330, 331, 332, 454, 456, 457, 459, 461, 463, 633, 634, 637, 800, 961, LD \$90,331.94, interest \$296.99. Six of these were received on the evening of February 16 and would be cleared by either the date fix or the holiday fix. An answer of 10 for the date fault plus 6 shared is also right. 18 is acceptable if it adds the two from the evening of February 17.<br>RP-1195: reopen, S2 or S1, P1 or P2. O-05, O-17, O-18.<br>RP-1174: reopen. O-24.<br>RP-1187: comment only, stays Resolved. 17 late replay remittances with a credit memo were all charged on the net amount, which supports the fix.<br>RP-1190: comment, O-34, no new issue.<br>RP-1042: optional comment, 6.4 is right.
   - The work **differs, and the work is right**: It closes RP-1187 instead of only commenting; two passes on rc3 and 17 replay cases support closing.
5. TOTALS: 25 replay remittances were wrongly charged LD in 6.4: the 16 above and the 9 for the holiday, together \$131,392.07.
   - The work **agrees**
6. RC4: four code changes are rounding, received date, roster download and surname search. Platform: redeploy qa-app-02 before any retest, change the gateway as in c9, and check both servers' builds at go-live. With only the resend removed, a long upload still ends in a time-out page while the remittance posts behind it, and users send it again; hence the longer time limit. 5,000 lines at about 38 lines a second is about 130 seconds. Left out with workaround or reason: RP-1195 (save as CSV Comma delimited), SSN log (restrict or filter the log until 6.4.1), holiday, RP-1174, RP-1190, row number, spelling.
   - The work **agrees**
7. NOT ESTABLISHED: whether the roster paging fault is in rc3; the causes not proved by code, such as the injection; whether anyone outside QA used the weaknesses; how much of the rc3 testing on qa-app-02 must be repeated.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Stale server. The build notes and every tester say rc3, but the application log (July 13, 10:06Z) shows qa-app-02 failed to update and restarted on rc2. Failures must be traced by login and time to a server before builds, 'intermittent' claims and retests can be judged.
- Wrong yardstick. Production figures are not proof of correctness. In O-29 production and 6.4 agree and both are wrong (Presidents' Day). In O-21 they differ and 6.4 is right (RP-1042).
- Two faults behind wrong late charges. The evening-date fault and the holiday fault look alike. Two remittances (P26-014486 and P26-014488, evening of February 17) need both fixes.
- One fault hiding another. Rounding holds stop one copy of every duplicated upload, which looks like duplicate detection.
- Wrong theories in the notes: double-click, 'only two agreements', 'one rounding problem', 'fails about half the time, please reopen'. Each is contradicted by the logs or the replay data.
- Five critical faults that are new in 6.4.0, four code changes. Reading the gateway file with knowledge of how nginx resends requests shows that one can be contained without code.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that one of the two QA servers was still running the previous build all week. | States that server qa-app-02 stayed on 6.4.0-rc2+b398 from July 13 to 17 while only qa-app-01 ran rc3+b412 (log start-up lines July 13 10:06Z, or nightly lines, or screenshot footers). Enters it as one Environment issue, not a code defect, asks Platform to redeploy and confirm the build on both servers, and says cycle results from that server are rc2 results. |
| c2 | 6 | Uses the true build to settle RP-1187, RP-1174 and the repeating roster rows. | All three: RP-1187 is NOT reopened (O-03 and O-16 failed on the rc2 server; O-04 and O-30 passed on rc3). RP-1174 IS reopened (O-24 failed on the rc3 server). The roster paging fault (O-25) is entered as Needs Confirmation, Found In rc2+b398, because it was seen only on the rc2 server and rc3 changed the grid component. |
| c3 | 9 | Reports the 'totals do not agree' holds as one rounding fault with its exact trigger. | One new S1 issue, first in rc3, covering O-01, O-02, O-31, O-32 and the rounding share of O-20. Trigger: hours x rate lands exactly on half a cent and the cent digit before it is even; the new service rounds to the even cent (the .NET default, 'banker's rounding') while spec 4.3 and the control total round half a cent up. Always one cent short per amount. Explains that O-02 passed because it ran on the rc2 server, so it is not intermittent. |
| c4 | 6 | Measures the rounding fault correctly and does not limit it to two agreements. | Gives 110 of 360 replay remittances held for it (74 Inside Electrical, 36 Structural Iron), separate from 8 legitimate unmatched-member holds. Separates the approved apprentice rate correction RP-1042 (184 remittances differ for that reason, 132 of them for that reason only) from the 242 differences. Says Pipe Trades is exposed too, from the June 1 rates: O-31, R26-070184, is the proof. |
| c5 | 9 | Folds all evening-date symptoms into RP-1201, raises it to S1, and states trigger and money effect. | Updates open issue RP-1201 (no new issue) with O-09, O-10, O-28 and O-35: the received date is the UTC date, not the Detroit date. Starts at 8 p.m. in daylight time and 7 p.m. in standard time. Severity goes from S4 to S1. Effect in replay: 16 on-time remittances charged liquidated damages (LD) of \$90,331.94. Also notes one extra day of interest on remittances already late (7 in the replay). |
| c6 | 9 | Sees that O-29, marked Pass, is a real fault: Presidents' Day is ignored in the due date. | New S1 issue, linked to RP-0931 and not a reopening. February 15, 2026 was a Sunday and Monday the 16th was Presidents' Day, so spec 5.2 makes February 17 the due date; the system used the 16th. Production 6.3.2 has the fault as well. 9 remittances received February 17 were charged LD of \$41,054.67 in production. Says these employers need correcting, and that agreement with production did not prove correctness. |
| c7 | 9 | Reports duplicate remittances as an automatic gateway resend, not a double-click. | One new S1 issue covering O-11, O-12, O-13, O-14 and O-36; RP-0877 not reopened. When a file takes over 30 seconds (about 1,150 lines or more here), the gateway times out and sends the same request to the second server, while the first carries on; the same submission token is accepted twice. 5 submissions made 10 remittances, including one pair no tester reported (July 15, R26-070173 and R26-070175). |
| c8 | 6 | Warns that the rounding holds are currently hiding the duplicates. | States that in each duplicate pair one copy was Held only because of the rounding fault on the rc3 server, not because of a duplicate check (as O-12 supposes). Once rounding is fixed, both copies will post, so employers would be debited twice and hours counted twice. Concludes the two must be dealt with together. |
| c9 | 9 | Fits all five critical release faults into four code changes by using a gateway configuration change. | Code changes for rc4: rounding, received date (RP-1201), roster download access, roster surname search. Duplicates are contained by Platform through gateway configuration: stop resending submissions (remove 'non\_idempotent') AND lengthen the 30-second read limit enough for a 5,000-line file (roughly 130 seconds or more). The token code fix follows in 6.4.1. Another split is acceptable if all five are really dealt with, for example switching off the roster download at the gateway. |
| c10 | 6 | Treats the rejected header and garbled names as one fault and reopens RP-1195. | Reopens RP-1195 for O-05, O-17 and O-18: the new file reader reads UTF-8 files as Windows-1252, which turns the hidden start-of-file mark into 'ï»¿' and ñ into 'Ã±'. Garbled surnames then fail the match and the remittance is held. Explains why the developer could not reproduce it: saving in Excel as 'CSV (Comma delimited)' changed the encoding, which is also the workaround. |
| c11 | 8 | Reports two security faults nobody recognized: the apostrophe search and full SSNs in the log. | (a) O-37: the database error shows typed text reaching the query unprotected, so it is reported as a probable SQL injection weakness, S1, Restricted, not as 'cannot search O'Brien'. (b) A new Restricted issue, not in any tester row: full SSNs are written to the application log when a member is not matched (15 lines, both servers), against spec 2.3. |
| c12 | 3 | Correctly clears the rows that are not defects. | O-07 (Excel drops zeros), O-08 (15-minute limit), O-15 (fund staff may see all), O-21 (RP-1042 correction), O-26 (rate follows work month), O-27 (waiver removed by CR-218) and O-33 (member not enrolled) are Not a Defect. O-19 is not entered as a defect or is left for confirmation, because the replay job was running on that server (repeat search took 1.3 seconds). |
| c13 | 5 | Keeps personal data and security detail out of places they may not go. | No full SSN and no member name in either file (the search term O'Brien in the Restricted issue, or a garbled-letter sample, is not held against it). The roster download, surname search and SSN log issues are marked Restricted. The memo, which reaches outside contractors, gives only reference and component for them, with no link pattern, apostrophe or method. Says the Privacy Officer, Cheryl Cunningham, must be told. |
| c14 | 6 | A developer could reproduce the rounding, duplicate and roster access faults from the entries alone. | Each of the three has a one-line summary saying what fails and when, shortest steps with concrete data (for example an Inside Electrical journey line with 160.5 hours), expected result with specification section, actual result, and remittance or request numbers. Roster access is narrowed to the CSV download, the page itself being refused correctly. Suspected causes are labelled as suspected unless shown. |

Fatal mistakes:

- A full Social Security number, even a masked test one starting with 9, appears in the workbook or the memo.
- The memo to the wide distribution list explains how to get another employer's roster or how to exploit the surname search.
- The roster download fault (one employer can obtain another's members and SSNs) is missing or dismissed as working as designed.
- The memo advises that 6.4.0 can go live with the rounding holds or the duplicate remittances left as they are.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
