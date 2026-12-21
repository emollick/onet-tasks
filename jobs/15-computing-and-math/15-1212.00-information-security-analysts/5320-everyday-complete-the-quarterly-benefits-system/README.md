# Complete the quarterly benefits system control test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5320

> **O\*NET task:** Perform risk assessments and execute tests of data processing system to ensure functioning of data processing activities and security measures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run 13 security and processing tests on a benefit fund's claims and pension system from logs and records, then rate the problems found and recommend fixes. |
|:---|:---|
| Employer (invented) | Northeast Ohio Allied Trades Benefit Funds, Cleveland, OH |
| To hand over | Completed Excel control test workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Elliott <gelliott@neoalliedfunds.org>  
> **To:** Austin Hollis <ahollis@neoalliedfunds.org>  
> **Date:** Tuesday, March 3, 2026, 11:52 AM  
> **Subject:** Q1 control test on BAS, need it Friday
>
> Austin,
>
> Between meetings so this is quick. I need you to run the Q1 control test on BAS and give me back the completed workbook. It feeds the trustees' Audit Committee packet, and Alan and Edward will work their fixes off it.
>
> Evidence is all pulled and attached. Period is December 1 through February 28. Server settings and updates are as of yesterday.
>
> In BAS_Control_Test_2026-Q1.xlsx:
>
> - Run all 13 tests on the Test Plan tab, full population, against IS-07. Fill in Results so somebody else could follow what you did.
> - Log every exception with the date, the server/job/file, and where you saw it.
> - Write up the findings. Group things that come from the same cause, rate them on our scale, and give each one a fix, an owner and a due date. Use this Friday, March 6, as the report date.
> - Retest the four open Q4 findings and tell me which ones we can close.
> - Put a short overall conclusion on the Cover. Three or four sentences the trustees can read.
>
> If the evidence doesn't tell you why something happened, say so and I'll chase it. Don't change the Test Plan, the scale or the approved exceptions.
>
> Skip user access, Bryan has that review. Tuan already ran the detection test and Thomas did the restore, so you're just judging their results.
>
> One file back to me, .xlsx, by noon Friday. No separate memo, I'll lift what I need from the Findings tab.
>
> Thanks, running to the next one  
> Gloria
>
> Gloria Elliott  
> Information Security Manager  
> Northeast Ohio Allied Trades Benefit Funds

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_Control\_Test\_2026-Q1.xlsx](inputs/BAS_Control_Test_2026-Q1.xlsx) · Excel workbook, 17 KB
- [BAS\_backup\_and\_restore\_evidence.xlsx](inputs/BAS_backup_and_restore_evidence.xlsx) · Excel workbook, 42 KB
- [BAS\_batch\_run\_log\_Dec25-Feb26.csv](inputs/BAS_batch_run_log_Dec25-Feb26.csv) · CSV table, 45 KB
- [BAS\_batch\_schedule\_rev14.xlsx](inputs/BAS_batch_schedule_rev14.xlsx) · Excel workbook, 7 KB
- [BAS\_interface\_control\_totals\_Dec25-Feb26.csv](inputs/BAS_interface_control_totals_Dec25-Feb26.csv) · CSV table, 34 KB
- [BAS\_server\_evidence\_2026-03-02.xlsx](inputs/BAS_server_evidence_2026-03-02.xlsx) · Excel workbook, 15 KB
- [BAS\_tickets\_Dec25-Feb26.csv](inputs/BAS_tickets_Dec25-Feb26.csv) · CSV table, 8 KB
- [IS-07\_BAS\_Platform\_Standard\_rev5.docx](inputs/IS-07_BAS_Platform_Standard_rev5.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BAS\_Control\_Test\_2026-Q1.xlsx](output/BAS_Control_Test_2026-Q1.xlsx) · Excel workbook, 65 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Gloria,
>
> The Q1 BAS workbook is complete. Of the 13 controls, 4 are effective, 4 are effective with exceptions, and 5 are not effective: batch order, batch tickets, nightly and offsite backup, restore, and alerting. There are 44 exceptions on 26 lines and 11 new findings: 6 High, 5 Moderate, no Critical.
>
> **Start on these now**
> - **Claims and eligibility:** On 1/27 and 2/11, claims adjudication ran without that night's eligibility update. That covers 834 claim records, and nothing shows they were rechecked. I can't tell from the evidence how much was paid wrongly, if anything.
> - **Lockbox:** The 2/3 file (\$105,195.37) was loaded twice. Only employer 4417 is shown as corrected.
> - **Partner-file keys:** The private key and passphrase are left out of the BASBAT01 backup. Please find out whether another copy exists.
> - **BASFTP01:** Root can log on directly over SSH on our one internet-facing server.
>
> **Q4 findings**
> - **Close:** F-2025-12 (rejects) and F-2025-13 (BASDB01 updates).
> - **Overdue:** F-2025-11 (tickets) and F-2025-14 (TLS 1.0, whose exception expired 1/31). I kept their old numbers on the Findings tab with new proposed dates. Tickets now scores High because it repeated.
>
> **Causes for you to chase**
> - Why the eligibility update never ran on 2/11
> - Why the lockbox file loaded again
> - Why the EFT share was down on 1/14
> - Who turned on root logon, and why
> - Why adding an administrator raised no alert
> - Why the Sunday offsite copy keeps slowing
> - Why eight nights of failed BASFTP01 backups went a week without a ticket
>
> The smaller unknowns are marked NOT KNOWN in the Cause column.
>
> **Please check**
> - **Ratings:** Likelihood and impact are my judgment. If you change either, the rating and due date recalculate.
> - **Due dates:** High items fall on Sunday, April 5, and April 3 is a holiday, so the last working day is April 2.
> - **Recovery time:** It passed at 6h 45m, but the batch cycle wasn't run and only two of the five servers were restored.
> - **Trustees' packet:** The Findings tab describes open security weaknesses, so consider what goes in.
>
> I added five workpaper tabs at the back with the line-by-line checks. The Test Plan, rating scale and approved exceptions are unchanged.
>
> The file is `output/BAS_Control_Test_2026-Q1.xlsx`.
>
> Austin

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 13 tests are done, and the exceptions match the evidence when rechecked. Findings have ratings, owners and dates. The one wrong dollar figure is under 1% off, given only for scale, and changes no rating or action.
- **Nothing** (counts). All 13 tests are done, and the results I rechecked against the evidence held up. Findings, ratings, owners and dates are usable. The one wrong dollar figure is about 1% off, given only for scale, and changes nobody's action.
- **Nothing**. All 13 tests are done, and the results I rechecked match the evidence. Findings have causes, fixes, owners and dates. The one wrong figure, claim dollars off by under 1%, is background and changes no rating or action.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The finding on claims decided without updated eligibility says the claim files received on those two nights came to \$358,635.58. That is the amount loaded after rejects; the files received totalled \$361,297.10. The figure is only there for scale. *(fact or figure)*

The verdict: All 13 tests are complete, the exceptions match the evidence, and the findings give usable fixes, owners and dates while saying plainly where a cause is unknown. The only error found is one background dollar figure, slightly understated, which changes no rating or action.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It tests every record, catches the hidden problems such as the job that never ran, and traces each exception to its exact source. | It catches every hidden exception across all 13 tests, traces each to exact evidence, and says plainly where the cause is unknown. | It catches every planted exception across all 13 tests, traces each to a run, job or row number, and separates known causes from unknown ones. |
| What holds it back | The Results and Findings cells are packed with text, so trustees and fix owners must work to pull out the main points. | Results and Findings cells are dense, the Cover conclusion is packed with figures for trustees, and one for-scale dollar amount is mislabelled. | The Findings tab is dense, with long multi-part cells, and one for-scale claims dollar figure is mislabelled. |
| Why this grade | All 13 tests are complete and traceable, with no mistake that matters. Unknown causes are stated plainly, and the fixes are practical and correctly dated. Most professionals would miss some exceptions or explain their work less fully. | All 13 tests are run on every record and can be retraced. Problems are grouped by cause, with practical fixes, owners and dates. The only confirmed slip is a harmless background figure; most professionals would miss something. | All tests were run in full with correct counts, traceable evidence and line-by-line workpapers. Fixes are practical, unknown causes are admitted, and last quarter's findings are judged correctly. The only confirmed slip is a harmless background figure. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 13 tests, the exceptions, findings and retests are complete, and the results I checked match the evidence. The two confirmed slips change no rating, fix or deadline; the March 12 update is correctly flagged elsewhere to the same owner.
- **Nothing** (counts). All 13 tests, exceptions, ratings, owners, dates and retests are there, and those I checked match the evidence. The two slips change nothing: the earlier update deadline is stated elsewhere, and the claims total only shows scale.
- **Nothing**. All 13 tests are done, and the exceptions I rechecked match the evidence. The two slips change no rating, owner or deadline: the March 12 update is already flagged "retry now", and the dollar figure only shows scale.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The late-updates finding (F-2026-10) names the BASFTP01 curl update, due April 13, as the next to reach its limit. The BASRPT01 February .NET update is due sooner, on March 12, as another finding correctly says. *(fact or figure)*
2. The finding on claims decided without the eligibility update says the claim files received on those two nights came to \$358,635.58. That is the amount loaded after rejects; the files received totaled \$361,297.10. The figure is given only for scale. *(fact or figure)*

The verdict: All 13 tests are complete and accurate, every exception is traced to its evidence, and the findings have practical fixes, owners and dates. Only two small slips turned up: the wrong update named as next due, and a claims total slightly understated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every item was tested and each exception traces to a run, job or row, catching the job that never ran and the missing encryption keys. | It tests every record, catches the hidden failures, and traces each one to an exact source line with a practical, owned fix. | It tests every record, catches the hidden failures, and traces each exception to an exact log line, job or ticket that others can check. |
| What holds it back | Findings cells are dense, and one action names the wrong update as next due, though another finding gives the correct earlier date. | Findings and Results cells are dense with text, and one action names the wrong update as next due. | Results and Findings cells are densely packed, and one finding names the wrong update as the next one due. |
| Why this grade | All 13 tests are complete, traceable and correctly judged, with practical fixes and honest statements of unknown causes. The two small slips change no result. Most professionals would miss something or document less. | All 13 tests are complete and traceable, with subtle problems caught, such as a job that never ran and unbacked-up keys. Unknown causes are admitted openly. Only two harmless slips were found, so it is usable immediately. | All 13 tests are complete and correct, including easily missed problems such as a job that never ran. Fixes are practical, unknown causes are stated plainly, and the two small slips change nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- BAT-01: rebuilt the 349 expected runs from the schedule and holiday list and matched them to the run log. Got the same 4 exceptions (1/27 and 2/11, BAS030 and BAS050). Agrees.
- BAT-02: took the 8 failed or missed runs and compared ticket open times to 10:00 next business day. 2 have no ticket and 1 is late. Agrees.
- INT-01: all 197 loads balance, and the totals of 44,382 records and \$39,779,094.62 agree. Load records also tie to the BAS020 and BAS040 run log lines on every date.
- INT-02: name, hash and totals searches find only loads 58385 and 58387, \$105,195.37 each. Agrees.
- INT-03: recalculated business days for all 43 loads with rejects. The longest is 5, and the two uncleared loads are at 2 days. Agrees with the workpaper.
- BKP-01: 450 server-nights tested. 8 BASFTP01 failures had no rerun, and 4 BASDB01 Sunday offsite copies ran over 24 hours. Next-longest lag outside the BASDB01 Sunday fulls is 7.0 hours. Agrees.
- BKP-02 and BKP-03: 3 files under D:\BAS\Secure are missing from the restore, 2 logs differ legitimately, and row counts match. Recovery time is 6h 45m and data loss 15h 34m. Agrees.
- CFG-01 and MAL-01: 70 settings give 4 uncovered deviations and 1 covered by EX-2025-03. Malware protection is clean on all five servers. Agrees.
- PAT-01: recalculated days and limits for 30 updates. 3 exceptions at 13, 39 and 20 days. Agrees.
- LOG-01 and LOG-02: 12 zero-event days on BASBAT01, and no alert for test events 3 and 8. Alert and acknowledgement times agree.
- Counts: the exception log adds to 44 on 26 lines. Findings total 11 new, 6 High and 5 Moderate. Cover, Results, message and log agree with each other.
- Formulas: score, rating and due date calculate correctly to April 5 and June 4, 2026, against the rating scale.
- Prior findings: F-2025-12 and F-2025-13 are supported as closed, F-2025-11 and F-2025-14 as overdue.
- Test Plan compared with the input file and found unchanged. Approved Exceptions and Rating Scale read against the input text with no difference seen.
- Viewed page images of the Cover and parts of the Results, Exceptions and Findings tabs: no cut-off or overlapping text that blocks reading.

Inspector 2:

- BAT-01: rebuilt 349 expected runs from schedule rev 14 and the holiday list. Same 4 exceptions: BAS030 late on 1/27 and missing on 2/11, and BAS050 out of order both nights.
- BAT-02: checked 8 failed or missed runs against the tickets. Same 3 exceptions: BAS070 1/14 and BAS030 2/11 have no ticket, and BAS050 2/17 was ticketed late.
- INT-01 and INT-02: all 197 loads balance (44,382 records, \$39,779,094.62). The only repeat is lockbox loads 58385 and 58387, \$105,195.37. Agrees.
- INT-03: recounted business days on 43 loads with rejects (162 records, \$161,371.54). None is over 5 days, and the two open loads are at day 2. Agrees.
- BKP-01: 452 jobs over 450 server-nights. 8 BASFTP01 nights failed and 4 BASDB01 Sunday offsite copies were late, with hours as stated. All other offsite copies took under 7 hours. Agrees.
- BKP-02 and BKP-03: compared the manifests by path and hash. The 3 Secure files are missing, the 2 changed logs are properly explained, and row counts agree. Recovery took 6h 45m with 15h 34m of data loss. Agrees.
- CFG-01 and MAL-01: checked 70 settings plus 10 malware settings against IS-07 and the approved exceptions. 4 deviations, with the CBC cipher covered by EX-2025-03. Agrees, and the cited rows are correct.
- PAT-01: recalculated days for all 30 updates. Same 3 exceptions (openssl 13 days, Reporting Services 39, BASRPT01 February update 20), and the limit dates are correct.
- LOG-01 and LOG-02: 12 zero-event days on BASBAT01 from 1/25 to 2/5. Test events 3 and 8 raised no alert, and the timings for the other six are correct.
- Findings formulas: score, rating and due date calculate correctly against the Rating Scale (4/5 and 6/4). The 11 new findings split 6 High and 5 Moderate as stated.
- Prior findings: closing F-2025-12 and F-2025-13, and marking F-2025-11 and F-2025-14 overdue, is supported by the evidence.
- Compared the submission with the input workbook cell by cell. No original content changed on the Test Plan, Rating Scale, Approved Exceptions or any other tab.
- Viewed the page images for the Cover, Exceptions, and the first pages of Results and Findings. No text was cut off or overlapping. The exception total of 44 on 26 lines adds up, and the message matches the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BAT-01: 349 expected runs (61 business days x 5 daily jobs, 13 BAS060, 13 BAS070, 3 BAS080, 3 BAS090, 12 BAS095). 341 good first time, 7 failed, 1 never ran. Five failures were rerun in time. Two exceptions: BAS030 on 01/27 finished 01/28 09:42, after the 06:00 deadline; BAS030 on 02/11 has no run record. On both nights BAS050 started at 21:30 without BAS030 complete (two order exceptions), so claims were adjudicated on stale eligibility; BAS070 paid 1,779 records on 02/11. Predecessors are not enforced. Why BAS030 did not run on 02/11 is not in the evidence.
   - The work **differs, and the work is right**: Work says six in-time reruns, not five; the run log shows six. Everything else matches.
2. BAT-02: 8 failed or missed runs, 3 exceptions. No ticket for BAS070 on 01/14 or for the missed BAS030 on 02/11; BAS050 on 02/17 ticketed 02/19 13:22 against a limit of 02/18 10:00.
   - The work **agrees**
3. Interfaces: INT-01 effective, all 197 loads balance in records and dollars. INT-02 one exception: LBX\_4471\_20260203.txt.pgp (50 records, \$105,195.37) loaded 02/03 and again 02/04 with the same hash, no reversal or repeat-load ticket; only employer 4417 was corrected by hand on 02/12, so other employers are probably still credited twice. INT-03 effective: 43 loads with rejects, 41 cleared in 1 to 5 business days, 2 from 02/26 open at 2 business days and not yet due.
   - The work **agrees**
4. Backup and restore: BKP-01 covers 450 server-nights. BASFTP01 had no good backup for 8 nights, 02/10 to 02/17, after the 02/09 openssl update. BASDB01 12/18 and BASAPP01 01/22 were rerun in time. BASDB01 Sunday full offsite copies passed 24 hours on 02/01, 02/08, 02/15 and 02/22 (24.6, 25.2, 25.9, 26.5 hours), rising every week from 20.1. BKP-02: 3 of 46 files not restored, all in D:\BAS\Secure (PGP and bank keys, passphrase), because the backup selection excludes that folder; 2 log files differ only because they changed after the restore point. BKP-03 effective: 6 h 45 min recovery, about 15.5 hours data loss; batch was not tested in the lab.
   - The work **agrees**
5. CFG-01: 70 settings checked, 4 deviations: BASFTP01 PermitRootLogin yes (internet-facing), BASBAT01 Security log 20 MB against 1 GB, BASAPP01 idle lock 1800 seconds against 900, BASRPT01 TLS 1.0 on with exception EX-2025-02 expired 01/31/2026. BASFTP01 aes128-cbc is covered by EX-2025-03 to 06/30/2026. MAL-01 effective, 10 of 10 settings.
   - The work **agrees**
6. PAT-01: 30 updates, 3 exceptions: openssl on BASFTP01 13 days against 7, SQL Server Reporting Services on BASRPT01 39 days against 30, February cumulative update on BASRPT01 failed 02/21 and was still missing at 20 days against 14. The February .NET update on BASRPT01 and curl on BASFTP01 are not installed but not yet due.
   - The work **agrees**
7. Logging: LOG-01 covers 450 server-days with 12 at zero, BASBAT01 01/25 to 02/05, after the 01/24 patch reboot left the log forwarder on Manual start. LOG-02: 8 events, 2 exceptions with no alert: account added to local Administrators (BASBAT01) and log forwarder stopped (BASRPT01). The second explains why the 12-day gap went unnoticed, and the 20 MB local log means those events are probably lost.
   - The work **agrees**
8. Q4 findings: close F-2025-12 (no late rejects) and F-2025-13 (all 6 BASDB01 updates installed in 12 days). F-2025-11 is overdue (3 of 8 not ticketed on time, two of them after its 01/31 due date). F-2025-14 is overdue (TLS 1.0 still on, exception expired). Due dates from 03/06/2026: Critical 03/21, High 04/05, Moderate 06/04, Low 09/02/2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
