# Recommend the database platform for Night Release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16101

> **O\*NET task:** Identify, evaluate and recommend hardware or software technologies to achieve desired database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide what a beverage distributor should buy, change or turn down so its nightly order run and morning handheld sync finish on time through 2028. |
|:---|:---|
| Employer (invented) | Chickahominy Beverage Co., Richmond, VA |
| To hand over | Word memo of up to 4 pages and an Excel sizing and cost workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **20 minutes**, so 99% of a person's time is saved (three judges: nothing, 20 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sqlprod01-review**, Thursday, February 19, 2026
>
> **Ngozi Lucas** 8:52 AM  
> morning! ok so this is the one I mentioned in the hallway. SQLPROD01 was late with Night Release three times over the holidays, the handhelds are crawling every morning, and Blue Slate lands on top of it April 20 🙃 I need you to tell us what to buy. or not buy
>
> **Marvin Morris** 8:58 AM  
> Corvane's flash quote is good through the 27th and it's a really nice price. their test came back 45% faster. I'd sign it tbh. Jamal at Byrd Street sent three other ways to go too, and I asked him about just adding RAM
>
> **Terry Medina** 9:03 AM  
> all I care about is last wave out by 9:30 pm, busiest night of the year included. my pickers are standing there otherwise. and reps synced by 7
>
> **Janice Gray** 9:10 AM  
> I have \$90,000 of capital for this, all in. Running costs can go up maybe \$12,000 a year. If you need more than that I'd want to see exactly why
>
> **Ngozi Lucas** 9:14 AM  
> and it has to hold through the 2028 holidays, I'm not doing this again in a year
>
> **Caleb Bradley** 9:21 AM  
> diag pack from the 4th/5th is in the folder, plus perfmon and the job history. Marvin's infra notes and the license list are there too. shout if the column names are weird
>
> **Ngozi Lucas** 9:30 AM  
> so what I'd like back:
> - a memo to me, Word, 4 pages tops, that I can forward to Luis and Janice. What's actually slowing us down, what you'd do, what you'd turn down and why, what it costs, what has to happen by when, and where it could still go wrong
> - the workbook behind it, Excel, with live formulas. Every option on the table, how long the busiest night would take on it, and 3-year cost. Marvin and Caleb will go through it line by line
> - if we're changing settings or the order itself, be specific enough that Marvin can do it from the memo
>
> **Ngozi Lucas** 9:31 AM  
> Wednesday the 25th please, so we can still catch that Corvane date if that's the answer. thank you!! 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BlueSlate\_integration\_plan\_v6.docx](inputs/BlueSlate_integration_plan_v6.docx) · Word document, 38 KB
- [ByrdStreet\_BST-4471\_platform\_options.pdf](inputs/ByrdStreet_BST-4471_platform_options.pdf) · PDF, 6 KB
- [Corvane\_CVQ-26-01188\_flash\_array.pdf](inputs/Corvane_CVQ-26-01188_flash_array.pdf) · PDF, 6 KB
- [IT-STD-014\_continuity\_standard.pdf](inputs/IT-STD-014_continuity_standard.pdf) · PDF, 5 KB
- [RouteOps\_8.4\_support\_matrix.pdf](inputs/RouteOps_8.4_support_matrix.pdf) · PDF, 6 KB
- [SQLPROD01\_diag\_pack\_2026-02-05.xlsx](inputs/SQLPROD01_diag_pack_2026-02-05.xlsx) · Excel workbook, 56 KB
- [byrdstreet\_lab\_replay\_runs.csv](inputs/byrdstreet_lab_replay_runs.csv) · CSV table, 7 KB
- [infra\_notes\_mmorris.txt](inputs/infra_notes_mmorris.txt) · text, 3 KB
- [license\_register\_2026.xlsx](inputs/license_register_2026.xlsx) · Excel workbook, 7 KB
- [nightrelease\_job\_history.csv](inputs/nightrelease_job_history.csv) · CSV table, 46 KB
- [order\_lines\_2025.xlsx](inputs/order_lines_2025.xlsx) · Excel workbook, 23 KB
- [perfmon\_SQLPROD01\_20260204-0206.csv](inputs/perfmon_SQLPROD01_20260204-0206.csv) · CSV table, 442 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SQLPROD01\_options\_workbook.xlsx](output/SQLPROD01_options_workbook.xlsx) · Excel workbook, 99 KB
- [SQLPROD01\_recommendation\_memo.docx](output/SQLPROD01_recommendation_memo.docx) · Word document, 120 KB

SQLPROD01\_recommendation\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SQLPROD01_recommendation_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SQLPROD01_recommendation_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ngozi, the memo (4 pages) and the workbook are done.
>
> **Don't sign Corvane.** Make two settings changes in March, which cost nothing. Then order two faster servers from Byrd Street, without the NVMe storage they quoted. That is \$84,532 before tax, and under \$90,000 even if sales tax lands on every line. Running costs don't go up.
>
> | Busiest night of 2028 | Last wave out |
> |---|---|
> | Change nothing | 11:57 p.m. |
> | Settings only | 10:19 p.m. |
> | Best case with Corvane flash, including both settings | 10:00 p.m. |
> | **Settings plus the two servers** | **9:22 p.m.** |
>
> **What's slowing us down**
> - **Processors:** SQL Server is using only 4 of the 16 processors we license, because of one VM setting. That is what makes the handhelds crawl.
> - **Saves:** Every RouteOps save waits for Ashburn, which the continuity standard stopped requiring in 2024.
> - **Corvane's 45%:** Their test had neither problem. The flash itself accounts for about 10 of the 66 minutes they saved.
>
> **What I need from you**
> - **Janice's approval**, so the purchase order goes out by Friday, March 6. March 20 is the last safe date if the servers are to be running before Memorial Day week.
> - **Marvin to check two things before March 6:** free space on the Ashburn array, and whether our switches take the new servers' 25 Gb ports. Neither was in the folder.
>
> **Where it's tight**
> - **Margin:** It is 8 minutes on the busiest night of 2028. Growth above about 5.5% a year would use it up. Terry could get 6 to 12 minutes back by shortening the route solver after Thanksgiving.
> - **Handhelds:** Reps make 7:00 only if they start by 6:40, or by 6:45 once the new servers are in. That rests on one device's sync time, so check it on Monday, March 2, after the first change.
>
> **My assumptions:** I used a 6% sales tax rate, and the workbook's Inputs sheet marks this and the other estimates. The model lands within a minute, on average, of the 98 nights in the job history. The new servers' speed comes from Byrd Street's own bench, so the memo has Marvin test them before accepting.
>
> Files are in output/:
> - SQLPROD01_recommendation_memo.docx
> - SQLPROD01_options_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendation, order list, dates and settings steps are sound and match the source files. The known slips, such as unpriced cables and one input nobody should change, are small and would not alter any decision.
- **20 minutes** (counts). The advice, timings and instructions are sound and match the source files. But the finance chief is asked to approve a \"worst case\" only \$396 under her limit, and it leaves out cabling the supplier excluded.
  - Get a price for the cables the supplier's quote leaves out, add it to the memo and cost sheet, and correct the promise that the total cannot exceed \$89,604. (20 minutes)
- **40 minutes**. The diagnosis, recommendation and instructions are sound and can be followed. But the finance chief is promised a ceiling with \$396 to spare that omits cabling, and one workbook input gives wrong answers when changed.
  - Price the cabling the supplier's quote leaves out, add it to the memo and cost sheet, and correct the promise that the purchase stays under \$90,000. (20 minutes)
  - Correct the workbook's pricing-step formula so that lowering the number of pricing workers lengthens the step, then check that today's results stay the same. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook invites readers to change its inputs, but lowering the number of pricing workers wrongly shrinks the total pricing work. Four workers appear to cost nothing on the new servers, when the pricing step should roughly double. Results are right only at the current setting of 8. *(does not work)*
2. The supplier's quote excludes cabling for the new servers. The memo neither prices it nor lists it as something to check, yet says the purchase stays under \$90,000 in the worst case, where only \$396 is left. *(missing)*

Slips that would do no harm:

1. The memo says a server failure during the Allocate step could cost up to 53 minutes. That covers only repeating the step; the last test took over 4 minutes to restart the server, so the worst case is about 57. *(fact or figure)*
2. The memo says Byrd Street's option 2 with built-in flash storage goes over budget once Windows is added. The quote is already \$93,680 without Windows, above the \$90,000 limit. Rejecting it is still right. *(fact or figure)*

The verdict: The diagnosis, recommendation, timings and costs are sound, and the memo is specific enough to act on. Two things need fixing: cabling is missing from a budget with almost no slack, and one workbook input gives wrong answers when changed.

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
| What it does best | It finds the real causes, shows why the 45% flash claim misleads, and gives a compliant, in-budget fix with steps Marvin can follow. | It finds the real causes, a processor setting and needless waits on Ashburn, and turns them into a purchase that meets deadline, budget and continuity rules. | It finds the real causes, the 4-processor limit and the Ashburn wait, and turns them into a purchase that meets deadline, budget and continuity rules. |
| What holds it back | It promises the purchase stays under \$90,000 without mentioning the excluded cabling, and the workbook misbehaves if the pricing-worker input is lowered. | It promises the purchase stays under \$90,000 without mentioning that cabling is excluded, and the pricing-worker input gives wrong times if lowered. | It promises the cost stays under \$90,000 with only \$396 spare, without mentioning that the quote excludes cabling; one workbook input also misbehaves when changed. |
| Why this grade | The diagnosis and recommendation are right, tested against real nights, and ready to act on. Most professionals would miss one of the hidden causes or rules. The cabling omission and one faulty input don't change the decision. | It correctly rejects the tempting flash deal, proves why with a model matched to 98 real nights, and gives steps staff can follow. The missed cabling cost and one faulty workbook input don't change the advice. | The diagnosis and recommendation are right, every option is timed and costed, and the steps are specific enough to carry out. The missed cabling cost and one faulty workbook input need fixing but don't change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Root cause re-derived from the diag pack (4 of 16 schedulers online, 1 core per socket, Standard edition 4-socket limit; 4.02 ms commit of which 3.10 ms is Ashburn; 9 commits per line): memo agrees.
- Rebuilt the Feb 4 step breakdown from the session capture and compared the model with Corvane's lab times: each step matches within 0.03 min.
- Job history: 98 nights, late only on Nov 24, Dec 23 and Dec 30, Jan 14 rerun about 16 min: all as stated; model average error 0.83 min.
- Volume sheet checked row by row against order\_lines\_2025.xlsx: 255 of 255 dates match; peak 80,700 on Nov 24, 88,183 in 2028.
- Full recalculation in LibreOffice: no differences from the stored values and no error cells.
- Finish times for every option, leave-one-out cases, growth break point (5.5%), spring nights (60,300 and 68,744 lines) and the 40,000-line table: all reproduce.
- Costs checked line by line against BST-4471, CVQ-26-01188 and the license register: \$84,532, \$89,604, \$101,794, \$389,693 and \$325,016 all correct.
- Continuity plan checked against IT-STD-014, the HS4200 replication group rules and the support matrix: OrderHub stays SYNC, RouteOps worst case 10 min, no unsupported settings.
- Dates and weekdays, lead times (6 to 7 weeks, 10 to 12 weeks) and quote expiries: correct.
- Changed blue inputs and recalculated: growth and depots behave correctly; PRICE\_WORKERS gives wrong results.
- Memo page images: 4 pages, readable, chart labels match the workbook figures.

Inspector 2:

- Rebuilt peak volume by adding both companies date by date: 80,700 lines on Nov 24 2025, growing to 88,183 in 2028. Matches; all 255 rows of raw data copied correctly.
- Rebuilt the Feb 4 step breakdown (processor, commit, read and queue time) from the session capture. Matches.
- Recalculated bench ratios from warm passes 2 to 5: 0.825, 0.572 and 0.769. Match.
- Recalculated the workbook in LibreOffice: no value changed and there are no error cells.
- Traced the Options formulas. Finishes of 11:57, 10:19, 9:22, 10:42, 10:00, 9:47, 9:01/9:51 and 9:46 follow from the inputs.
- Checked every quote line, the Windows license prices, 6% tax and 3-year totals (\$84,532; \$89,604; \$101,794; \$171,084; \$236,062; \$389,693; \$325,016). Correct.
- Split Corvane's 66 minutes saved into 24, 32 and 10. Correct, and the model reproduces their lab times.
- Checked the root cause (16 one-core sockets, 4 schedulers online) and the 2 x 8 fix against the diag pack, infra notes and Corvane Appendix A. Correct.
- Checked the replication split against IT-STD-014, the HS4200 group rules and the support matrix. OrderHub stays SYNC, and RouteOps worst case is 10 min against 15 allowed. Correct.
- Checked job history: three nights past 9:30, the 16 min lost on Jan 14, and mean model error of 0.83 min. Correct.
- Checked spring volumes, 177 of 178 nights, the 5.5% growth break point and the 10% slower-processor break point. Correct.
- Checked weekdays and lead times for March 1, 6, 8, 20, 29, April 24 and May 3, and Corvane's May 8 to 22. Correct.
- Checked the exclusions in BST-4471 against the memo and workbook. Windows licenses are added; cabling is not mentioned.
- Viewed all four memo pages and the main workbook pages. Readable, and the memo is within 4 pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE TIME IS MADE UP. Session capture, 4 February 2026, 49,806 lines. Milliseconds per line:<br>Import: CPU 6.0, reads 3.0 = 9.0.<br>Allocate: CPU 44.0, 9.0 commits x 4.02 = 36.2, reads 2.0 = 82.2.<br>Price: CPU 216 shared by 8 sessions. On 4 schedulers it takes 56.0; with 8 or more schedulers 27.0.<br>Pick: CPU 14.0, 3.4 commits x 4.02 = 13.7, reads 1.0 = 28.7.<br>Total 175.8 ms a line = 145.9 min, plus route solve 26 min (about 13 min a depot: 12 min limit plus 1) = 172 min. The job history fits the same rates. The three late nights were 24 Nov, 23 Dec and 30 Dec 2025.
   - The work **agrees**
2. DESIGN NIGHT. 24 Nov 2025: 58,617 + 22,083 = 80,700. Times 1.03^3 = 88,183 lines. Window 7:00 to 9:30 p.m. = 150 min. Route solve 3 depots = 39 to 39.5 min. Left for the database: about 110.5 min, or 75 ms a line.
   - The work **agrees**
3. PROCESSOR SPEED RATIOS from the lab CSV (CPU ms a line against the REF platform, leaving out pass 1 'cold cache'): Option 1 about 1.21, Option 2 about 1.75, Option 3 about 1.30.
   - The work **agrees**
4. RESULTS ON THE 2028 NIGHT (ms a line / total min / finish):<br>Unchanged, or memory kit only: 175.8 / 298 / 11:57 p.m.<br>Socket fix only: 146.8 / 255 / 11:15 p.m.<br>Replication split only: 137.3 / 241 / 11:01 p.m.<br>Both free fixes: 108.3 / 199 / 10:18 p.m.<br>F40 alone, sync replication kept: 163 / 279. With socket fix: 134 / 237. With both fixes: 96 / 180 / 10:00 p.m.<br>Option 1 with both fixes: 92.5 / 175 / 9:55 p.m.<br>Option 2 hosts on present array, sync kept: 108 / 198. With both fixes: 69.4 / 141 / 9:21 p.m. (RECOMMENDED, about 8.5 min spare).<br>Option 2 with NVMe: 54 / 118 / 8:58 p.m., but it fails the continuity standard and costs \$96,032 with Windows Standard.<br>Option 3: 86 / 166 / 9:46 p.m.<br>For the 2026 busiest night (83,121 lines) the recommended setup takes about 136 min.
   - The work **agrees**
5. FLASH TEST. The lab saved 66.4 min of 145.9. No replication: 12.4 commits x 3.10 ms = 31.9 min. 16 schedulers: 29 ms = 24.0 min. Flash itself: log 0.92 to 0.35 ms plus faster reads = 12.6 ms = 10.4 min, about 7% of database time.
   - The work **agrees**
6. MORNING. Query Store shows 31,680 CPU-seconds. Four schedulers run flat out from about 5:34 to 7:44. Over 90 minutes that is 5.9 cores; x 137/96 devices = 8.4 cores. This fits 16 vCPU on the present hosts (about 52%) or 12 on the new ones (about 4.8 old-core equivalents after the 1.75 speed-up, 40%).
   - The work **agrees**
7. COST. Recommended: 49,700 + 5,960 + 14,400 + 8,900 + 3,220 + 2,352 (2 x Windows Server 2025 Standard 16-core, which covers two VMs on each host) = \$84,532. No new running cost; the \$7,888 a year SQL Software Assurance is already budgeted, must be renewed 30 June 2026, and is needed to move the licence between hosts and cover the Ashburn copy. 3-year costs of the others, new spending only: F40 alone \$161,400, or \$222,700 with the F20 partner needed to keep an Ashburn copy. Option 1 about \$395,000 (SQL Enterprise 120,984 plus 30,248 a year; Windows Standard for 64 cores x 2 = 9,408), about \$371,000 after dropping Standard Assurance. Option 3 \$348,680, about \$325,000 after dropping Assurance. Memory kit \$11,400.
   - The work **agrees**
8. TIMING. Unchanged, an ordinary night after cutover (about 54,000 lines from 7 p.m.) takes about 197 min, so both free fixes must be in before 20 April. They need about 10 minutes' downtime for the .vmx edit and an application stop to move files. Sunday 6 to 10 a.m. is the window. With them, present hosts cope up to about 61,000 lines. On 2025 dates plus 3%, the first night over that is the Wednesday of Memorial Day week, and there are about 39 such nights a year. Hosts must be live before 18 May, so order by about 27 March (lead time 6 to 7 weeks; quote valid to 2 April).
   - The work **agrees**
9. REPLICATION. OrderHub is the small database (84 GB data, 24 GB log), so moving it to new volumes in a new SYNC group and switching RCG-SQL01 to PERIODIC 5 is simplest. The array has 8.6 TB free. Worst-case lag is 10 minutes. Joining RouteOps to RCG-GENERAL (15 min period, 30 min worst case) breaks the 15-minute limit. After an Ashburn failover OrderHub will be ahead of RouteOps, so roh\_reconcile must be run first. Good answers mention this.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Any layout of 4 sockets or fewer. New VM at 10 to 16 vCPU (12 is comfortable). Staying on SQL Server 2019 or moving to 2022. Buying a small NVMe set for tempdb only, if still within \$90,000. Windows Datacenter if the overrun is put to Janice openly. Asking for a little more money is fine if the case is made, but nothing dearer is needed. Good extra points, not required: running VMs cannot be live-migrated between Intel and AMD hosts, so cutover needs a shutdown; tempdb need not be replicated; present hosts in Ashburn would finish the 2028 night at about 10:18 p.m., inside the 11:30 p.m. limit for running there. Small differences from rounding, or from counting the solver at 13.0 or 13.2 min a depot, are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Idle-looking processors. Perfmon shows CPU flat at about 25%, the dm\_os\_schedulers sheet shows 12 of 16 schedulers VISIBLE OFFLINE, and infra\_notes shows coresPerSocket = 1. A professional knows Standard edition's 4-socket limit and links the three. The Ashburn copy uses the same .vmx and needs the same fix.
- Misleading wait totals. 'Waits since restart' is led by disk reads (about 58%), but those come from backup, index and CHECKDB jobs between 11 p.m. and 5 a.m. Differences between the 15-minute samples, or the session capture, show Night Release is limited by one-session CPU, log writes and the scheduler shortage.
- Log write floor. 3.10 of 4.02 ms is the round trip to Ashburn (infra\_notes; ping 2.94 ms). Any array that still replicates synchronously keeps that delay. The continuity standard lets RouteOps, but not OrderHub, lose up to 15 minutes, and both databases share the same D: and L: volumes in one group. They must be split by database, data with log, so write order is kept.
- Vendor test not like for like. Corvane's Appendix A shows replication not installed and 2 sockets x 8 cores with 16 schedulers online. Most of the 45% comes from those two differences, which cost nothing.
- Window and growth. The integration plan moves the start to 7 p.m. and adds a third depot. The support matrix says the solver always uses its full 12 minutes per depot. The two companies peak on different dates, so peaks must be added by date. Adding separate peaks gives about 150 minutes for the recommended setup and makes it look like a miss.
- Option 2's design. The processors are right, but the NVMe and Basic Availability Group design cannot give both a Richmond standby and an Ashburn copy, and putting both databases on one instance (support matrix 1.1) closes off splitting them. The fix is to drop the NVMe kit, add fibre channel adapters and stay on the array. Windows licences are excluded from the quote, and edition choice decides whether it fits \$90,000.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that SQL Server is using only 4 of the server's 16 processors, and why | States all three: (a) only 4 of 16 schedulers are online; (b) the cause is that SQL Server Standard edition uses at most 4 sockets and the VM is set to 16 sockets of 1 core (cpuid.coresPerSocket = 1); (c) the free fix is to set cores per socket so there are 4 sockets or fewer, for example 8 cores x 2 sockets. |
| c2 | 7 | Shows that replication to Ashburn, not the disk array, causes most of the log write delay | Says about 3.1 ms of each 4.02 ms log write is the wait for Ashburn (local part 0.92 ms), and ties it to the single-session Allocate step: about 9 commits a line, about 36 of its 82 ms a line. Figures within 10%. |
| c3 | 8 | Explains why Corvane's 45% test result would not be repeated in production | Names both differences in the lab setup: no replication, and all 16 schedulers online. Shows that flash itself accounts for a small part: about 10 of the 66 minutes saved (accept 8 to 14), against about 32 for replication and 24 for schedulers. |
| c4 | 9 | Gives a replication change that speeds RouteOps and still meets both data loss limits | OrderHub data and log go on their own volumes in a group that stays SYNC (zero loss). RouteOps data and log stay together in one group set to PERIODIC at 5 to 7 minutes, since worst-case lag is two periods and the limit is 15 minutes. Moving RouteOps to new volumes instead is equally good. |
| c5 | 7 | Sizes for the right night: busiest combined date, grown three years | Uses the highest same-day total: Monday 24 November 2025, 58,617 + 22,083 = 80,700 lines, times 1.03 cubed = about 88,200 lines (accept 87,500 to 89,000). |
| c6 | 7 | Works out the true time available for database work after the Blue Slate cutover | Start moves to 7:00 p.m., so the window is 150 minutes, not 195. Route solve takes a fixed 39 to 40 minutes for three depots and no hardware shortens it. That leaves about 110 to 111 minutes for database steps. |
| c7 | 9 | Busiest-night times for the options are right and come from a step-by-step calculation | For the 2028 night, total minutes within 6 of: unchanged 298; both free fixes on present hosts 199; F40 plus both fixes 180; Option 1 plus both fixes 175; Option 2 hosts on the present array plus both fixes 141; Option 3 about 166. If c5 or c6 was missed, mark against totals recomputed with the worker's own lines and window. |
| c8 | 9 | Recommends the one combination that meets the 9:30 p.m. target within \$90,000 | Both free fixes, plus the two Option 2 hosts (EPYC 9175F) WITHOUT the NVMe kit and WITH the fibre channel adapters, keeping the present array and SQL Server Standard. Clearly declines the F40, Option 1, Option 3 and the memory kit. |
| c9 | 8 | Explains why Option 2 as quoted (local NVMe with Basic Availability Groups) breaks the continuity standard | Says a Basic Availability Group allows only two copies, so it can give a second server in Richmond or a copy in Ashburn, not both. IT-STD-014 needs both at once for OrderHub and RouteOps. Local disks also lose the present array replication and automatic restart on the other host. |
| c10 | 5 | Turns down extra memory and Enterprise edition for the right technical reasons | Says Standard edition caps the buffer pool at 128 GB, so RAM above today's 192 GB is not used for data. Adds evidence memory is not the limit at night (few reads, about 5 of 176 ms a line, or healthy page life expectancy), and that one-session steps gain nothing from 64 cores or Enterprise. |
| c11 | 6 | The recommended cost is complete, including what the quote leaves out | About \$84,500: hosts 49,700, support 5,960, vSphere 14,400, installation 8,900, FC adapters 3,220, and Windows Server Standard for two hosts 2,352. Spots that the quote excludes Windows. Choosing Windows Datacenter (\$95,722) exceeds \$90,000 and earns full points only if that overrun is stated and justified. |
| c12 | 5 | Is frank that the 2028 margin is thin and names a usable fallback | Says the 2028 busiest night finishes about 9:20 p.m. with about 8 to 9 minutes to spare. Shows how much extra growth breaks it (about 95,500 lines, or near 6% a year). Names a supported fallback, best being solver limit 12 to 8 minutes (saves 12) with its 1 to 2% route miles cost. |
| c13 | 6 | Puts the steps in the right order against real deadlines | Free fixes go in before the 20 April cutover, as an ordinary night would otherwise run past 9:30 p.m. Shows that they hold only to about 61,000 lines, so new hosts must be live by Memorial Day week (18 to 22 May). With 6 to 7 weeks' lead time the order goes in by late March. Corvane's 27 February date is let go. |
| c14 | 4 | Shows the morning sync problem is solved by the socket fix, without buying more processors | Sizes morning demand from the files: about 31,700 CPU-seconds now, so about 5.9 cores over 5:30 to 7:00, rising to about 8.4 cores with 137 devices. That exceeds 4 but fits within 16 (accept 7.5 to 9.5 cores). |

Fatal mistakes:

- Recommends buying the FlashLine F40, Option 1 or Option 3 as the answer to late Night Release.
- Recommends a setup that can lose accepted orders in OrderHub if Richmond fails, such as putting the whole SQL replication group on periodic, without saying it breaks the zero-loss rule.
- Says the free settings changes alone, or no change at all, will meet 9:30 p.m. through 2028.
- Relies on a change the RouteOps vendor does not support, such as delayed durability, SQL Server 2025, Azure SQL Managed Instance or rewriting the Allocate procedure.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
