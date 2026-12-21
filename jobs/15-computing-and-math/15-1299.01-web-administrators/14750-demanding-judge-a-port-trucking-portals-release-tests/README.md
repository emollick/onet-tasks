# Judge a port trucking portal's release tests

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14750

> **O\*NET task:** Test issues such as system integration, performance, and system security on a regular schedule or after any major program modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review raw integration, load and security test output for a port trucking portal, give a verdict on every check, and say whether it can go live. |
|:---|:---|
| Employer (invented) | Patapsco Harbor Terminals, Baltimore, MD |
| To hand over | Word test report (up to four pages) and Excel results workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 19, 20, 22) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HarborSlot 7.0 catch-up, Friday 17 April 2026**  
> Me, George, Kevin, Piotr. Typed up by Diana. Sorry, a bit all over the place, we ran long.
>
> - Kevin has trucker notices drafted for a Sunday 26 April cutover and would love to keep that date. Gate leads are already rostered.
> - George takes it to the change board on Thursday the 23rd. He asked me twice whether we can go on the 26th, so that's the question to answer.
> - Randy ran the test packs on Tuesday night and filled in his results sheet. Today was his last day with us. The board wants the verdicts from our own web team, not a contractor's sheet.
> - Piotr's team can have fixes in UAT by Wednesday afternoon if they know what failed. They'll work out the how, they just need the what and the proof.
> - We have UAT Wednesday night, and a second night held the week after.
> - Monique's card processor email is in the folder too. Haven't really digested it.
> - Kevin brought doughnuts. Thank you Kevin.
>
> **Action item (you, please!)**
>
> Go through Tuesday's raw output against the test plan and give us the web team's own verdict on every check. I need two things by noon Tuesday the 21st:
>
> 1. **Test report, Word (.docx), four pages at most.** It's for George and the change board, who are not web people. Start with whether we can cut over on the 26th, and if not, when and what that costs us. Then what failed or isn't settled, with the evidence. Then a running order for the UAT time we have: which packs, what start and end times, anything that has to be run differently from last time, and what you'd leave out and why.
>
> 2. **Results workbook, Excel (.xlsx).** All 20 checks: your verdict, the figure you measured, where it came from, and Randy's result next to it. Include the working behind the figures and lists of any individual records that are wrong, so Piotr and Abebe can look them up.
>
> Everything is in the folder: plan, release notes, Randy's sheet, the raw files from the 14th, the UAT calendar and Monique's email. Nobody will be around over the weekend, so if you have to assume something, say so in the report.
>
> Thank you!! You're a star.
>
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_Tidewater\_API\_v1\_retirement.eml](inputs/FW_Tidewater_API_v1_retirement.eml) · email, 2 KB
- [HarborSlot\_7.0.0-rc4\_Release\_Notes.pdf](inputs/HarborSlot_7.0.0-rc4_Release_Notes.pdf) · PDF, 6 KB
- [HarborSlot\_7.0\_Test\_Plan\_v1.3.docx](inputs/HarborSlot_7.0_Test_Plan_v1.3.docx) · Word document, 40 KB
- [UAT\_calendar\_Apr-May\_2026.xlsx](inputs/UAT_calendar_Apr-May_2026.xlsx) · Excel workbook, 7 KB
- [UAT\_results\_RPerez\_20260414.xlsx](inputs/UAT_results_RPerez_20260414.xlsx) · Excel workbook, 18 KB
- [http\_captures\_20260414.txt](inputs/http_captures_20260414.txt) · text, 14 KB
- [interface\_trace\_20260414.log](inputs/interface_trace_20260414.log) · log, 326 KB
- [load\_run3\_20260414.csv](inputs/load_run3_20260414.csv) · CSV table, 1.2 MB
- [portal\_appointments\_20260414.csv](inputs/portal_appointments_20260414.csv) · CSV table, 265 KB
- [tls\_scan\_20260414.txt](inputs/tls_scan_20260414.txt) · text, 4 KB
- [tos\_visits\_20260414.csv](inputs/tos_visits_20260414.csv) · CSV table, 180 KB
- [webscan\_20260414.log](inputs/webscan_20260414.log) · log, 113 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HarborSlot\_7.0\_UAT\_Results\_Workbook.xlsx](output/HarborSlot_7.0_UAT_Results_Workbook.xlsx) · Excel workbook, 973 KB
- [HarborSlot\_7.0\_UAT\_Test\_Report.docx](output/HarborSlot_7.0_UAT_Test_Report.docx) · Word document, 43 KB

HarborSlot\_7.0\_UAT\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HarborSlot_7.0_UAT_Test_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HarborSlot_7.0_UAT_Test_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diana, the test report (Word, four pages) and the results workbook (Excel) are ready.
>
> **The answer for George is no, we can't go on the 26th.** The earliest date is Sunday 3 May, approved at the 30 April board.
>
> - **Where we stand:** our verdicts are 7 Pass, 10 Fail and 3 Not proven. Of the 14 gate checks, 9 failed and 2 aren't settled. Randy's sheet had 19 passes, and we agree with 7 of them.
> - **Why fixes alone won't save the 26th:** the remaining gate tests need 310 minutes with TOS running. Wednesday has 240, because TOS goes down at 22:00.
> - **What 3 May costs:** Monique's email matters here. Tidewater switches off the card service our current portal uses at 23:59 on 30 April. The portal then can't take cards on Friday 1 and Saturday 2 May, about 405 payments worth \$57,510. They move to ACH or the cashier windows, or wait. Slipping to 10 May makes it about 2,050 payments worth \$291,100.
> - **Worst finding:** one trucking company was shown another's account statement. Bookings also go missing, double up or land on the wrong day in TOS.
>
> **Needed from people:**
> 1. **You:** keep the 28 April test night. Please also name two people to run the tests now Randy has gone, and ask Abebe for a reserve night in the week of 4 May.
> 2. **Kevin:** hold the 26 April notices and move the gate leads to 3 May, provisionally.
> 3. **Piotr:** have the fixes in UAT by 17:00 Wednesday. Lists 1 to 4 in the workbook give him and Abebe the individual wrong records.
> 4. **Abebe:** correct the TOS test clock, which runs 19 seconds slow, and tell us what error E17 means. He and Piotr should also look at posting time together, because TOS only collects bookings once a minute.
> 5. **Monique:** get the card outage notice out by Tuesday 28 April.
>
> **3 May is tight.** If Wednesday is lost, a gate check still fails after the 28th, or a single test payment fails, the date becomes 10 May.
>
> **Please check these before it goes to George:**
> - I made three judgment calls, on PERF-04, SEC-03 and SEC-06. The reasons are in the report's assumptions.
> - The 108-second booking wait is an estimate.
> - The payment results rest on Randy's own list, because there was no raw file to check them against.
>
> Files are in output/:
> - HarborSlot_7.0_UAT_Test_Report.docx
> - HarborSlot_7.0_UAT_Results_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The answer, dates, costs, verdicts and test schedule hold up against the raw files I rechecked. The slips concern an unlikely fallback and one stated reason; neither changes the board's decision or Wednesday's plan.
- **Nothing** (the middle answer). The answer, verdicts, costs and test timetable hold up against the raw files. The two slips concern a backup scenario and one stated reason; neither changes the board's decision or the plan for either night.
- **Nothing**. The answer, costs, verdicts and test timetable agree with the files supplied, and the wrong records are listed. The slip about one failed payment is an over-cautious fallback rule; it changes neither the 3 May plan nor Thursday's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Plan 47 extra payments on 28 April if one fails after a clean Wednesday, adjust that night's times, and correct the 10 May trigger in report and message.
- **25 minutes** (counts). Reword the report and message so one failed payment after a clean Wednesday means 47 more on 28 April, about 12 minutes, adjusting that night's timetable and the 10 May conditions.
- **25 minutes**. Reword the report and message so one failed payment after a clean Wednesday means 47 extra payments on 28 April, not automatically 10 May, and adjust that night's timetable.

### Confirmed mistakes

Mistakes that matter:

1. The report and message say a single failed test payment moves the launch to 10 May. After a clean Wednesday, 47 extra payments on 28 April would reach the 947 needed, within the booked time, so 3 May could still hold. *(reasoning or advice)*

Slips that would do no harm:

1. The report says running all 600 payments on Wednesday would push out the link drill. Even without that drill, the remaining tests need 265 minutes and only 240 are available, so the load run would not fit either. Leaving the 600 out is still right. *(reasoning or advice)*

The verdict: The test verdicts, evidence, cost figures and the answer of no to 26 April, aiming for 3 May, all hold up against the raw files. The one flaw that matters is saying any single failed test payment forces a further week's delay.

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
| What it does best | It re-derives every verdict from raw files, exposing hidden failures such as leaked statements, and turns them into a clear, costed no for 26 April. | It re-derives every verdict from raw files, overturns twelve of the contractor's passes with traceable proof, and gives the board a clear, costed date. | It re-derives every verdict from raw files, exposing hidden faults such as leaked statements, missing bookings and the slow clock, with traceable records. |
| What holds it back | It wrongly says one failed test payment forces 10 May, when extra payments on 28 April could still save 3 May. | It says any single failed test payment forces 10 May, when extra payments on 28 April could still save 3 May. | It wrongly tells the board that one failed test payment forces 10 May, when extra payments on 28 April could still save 3 May. |
| Why this grade | The main answer, costs, verdicts and test schedule are right and traceable, and it catches problems most testers would miss. The one real error concerns a fallback scenario and does not change Thursday's decision. | It correctly says no to 26 April, finds serious faults the contractor missed, prices the delay and gives a workable test schedule. The one notable error concerns a fallback case and leaves the main advice intact. | The answer, costs and test schedule are right and clearly put for non-specialists, and it catches traps most testers would miss. The one real mistake concerns a fallback case and does not change the main decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 1,958 portal appointments to the 1,955 TOS visits: 14 missing, 11 doubled, 3 uncancelled and 60 one-day-late dates all agree with the work
- Recalculated INT-03 and INT-04 with the 19.3 s clock gap from 45 heartbeats: 70.2% within 60 s, 95th percentile about 75 s and slowest cancellation 73 s all agree
- Recalculated the load run over 21:10 to 21:55: counts per type, percentiles, 24 stalled bookings, 37 waiting pages and the 108 s estimate all agree
- Rebuilt the statement cache history: 11 builds, 977 of 1,040 replies from another account, 9 steady-period builds at 4.9 to 7.4 s, all agree
- Read captures C-01 to C-19 and the TLS scans: server 2 header gaps, the cross-company statement and the session and lock results are correctly reported
- Counted the web scan log: sign-out at 22:37:52 and 1,113 later customer-page requests all answered 302, agrees
- Recalculated payment statistics: 2.5% upper bound on 0 of 120, 598 needed with no failure, 947 with one failure, agrees
- Checked costs: 405 payments worth \$57,510 and 2,050 worth \$291,100, agrees
- Checked the running order against pack times, sharing rules, the 22:00 TOS shutdown and the calendar: both nights fit, and the 310 against 240 minutes holds
- Tested the triggers for slipping to 10 May against the report's own schedule: the single failed payment trigger does not hold when Wednesday is clean
- Looked at all four report page images, the first workbook page image and the workbook cell values: no unreadable parts or formula errors found, and the report is four pages

Inspector 2:

- Matched all 1,958 portal appointments to TOS: 1,910 confirmed, 14 missing, 11 doubled, 3 cancelled but still active. Agrees with the work.
- Compared every field: 60 slots at 20:00 or later are one day late, and none of the 1,884 earlier ones are. Agrees.
- Recomputed INT-03 with the clock offset of about 19.3 s: about 70% within 60 s and a 95th percentile of about 75 s. Agrees.
- Recomputed the load run steady period: bookings 1,674 tried, 1,637 made, 37 waiting pages; login 1,149, search 7,983, statement 920. Agrees.
- Checked the booking freeze (21:31:18 to 21:35:20) and the 108 s estimate at design arrivals. Both are sound.
- Checked the nine server-built statements in the steady period: 4.9 to 7.4 s. The 977 of 1,040 cross-account count is consistent with the reply sizes.
- Checked the link drill trace: three cancellations went ahead of their bookings, got error E04 and were not sent again. Agrees.
- Checked the HTTP captures and TLS scan for SEC-01, -02, -03, -04, -06 and -07. The readings match the files.
- Re-counted the web scan: sign-out at 22:37:52, then all 1,113 signed-in requests got a 302. Agrees.
- Recomputed the payment samples: 598 with no failure, 947 with one failure, upper limit 2.5% at 0 of 120. Agrees.
- Checked the delay cost: 405 payments / \$57,510 and 2,050 payments / \$291,100. Agrees.
- Checked the running order against pack times, sharing rules, the 22:00 TOS stop, refreshes and hand-back. Both nights fit.
- Checked the reasons given for what is left out. One does not add up.
- Opened the workbook: no error cells, all sheets visible. The report is four pages, and the three report pages viewed are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS. Pass (7): INT-04, PERF-02, PERF-05, SEC-01, SEC-03, SEC-06, SEC-07. Fail (10): INT-01, INT-02, INT-03, INT-05, PERF-01, PERF-03, PERF-04, PERF-06, SEC-02, SEC-04. Not proven (3): INT-06, PERF-07 (soak not run), SEC-05. Accept Not proven for PERF-01 and PERF-04, and Fail for SEC-05, where the reasoning is right.
   - The work **agrees**
2. FIGURES. Steady period is 21:10 to 21:55 ET on 14 April (01:10 to 01:55 UTC on the 15th).<br>INT-01: portal confirmed 1,910 and TOS active 1,910, but 1,910 - 14 missing + 11 duplicates + 3 ghosts = 1,910. Missing from TOS (error E17 in the trace): HS7-030588, 030694, 030806, 030895, 031151, 031188, 031564, 031599, 031824, 031860, 032079, 032249, 032321, 032325. Two active visits (the bridge resent after 90 s): HS7-030797, 030859, 031323, 031359, 031579, 031646, 031691, 031717, 031751, 031946, 032030.<br>INT-02: 60 visits (58 from the load run, 2 from the functional pack) with evening slots are dated one day late.<br>INT-03: uncorrected 95th percentile 56 s with some negative delays (as low as -7 s). TOS clock is about 19.4 s slow. Corrected about 75 s; 71% within 60 s.<br>INT-04: 40 of 40 cancellations outside the drill, slowest about 73 s after correction. Limit 5 minutes.<br>INT-05: 3 appointments cancelled during the link break are active in TOS (HS7-030484, 030487, 030488). Their cancellations were delivered before the bookings (error E04).<br>INT-06: 0 of 120. Upper 95% bound = 1 - 0.05^(1/120) = 2.47%. Needed: ln 0.05 / ln 0.995 = 597.6, so 598 with no failures. 598 / 4 = 150 min, plus 10 = 160 min. The rule of three gives 600, also fine.<br>PERF-01: steady period counts were login 1,149 (1,125 needed), availability 7,983 (6,750), booking 1,674 (1,800), statement 920 (900). The total of 11,726 against 10,575 hides the booking shortfall.<br>PERF-02: 0.60 s. PERF-05: 1.89 s. Both real passes on this build, to be repeated after the fixes.<br>PERF-03: raw 95th percentile 2.65 s (2.68 s without waiting pages). Freeze 21:31:20 to 21:35:20; 24 samples of 212 to 244 s. Filling in the missed requests gives about 110 s; modelling 40 arrivals a minute gives about 106 s.<br>PERF-04: raw 0.07 s. Real builds in the steady period: 4.9 to 7.4 s, 9 of 9 over 2.0 s.<br>PERF-06: 37 waiting pages, 2.2% of 1,674. No non-200 codes were logged for any transaction.<br>SEC-05: 50 signed-in requests before /logout at 22:37:52; 1,113 customer-page requests after it, all 302.<br>SEC-07: ten 401s, then 429; the right password worked after 15 minutes.
   - The work **agrees**
3. SCHEDULE. On Wednesday 22 April TOS is up only 18:00 to 22:00 (240 min). R 30 + L 75 + D 45 + P 160 (F can run beside P) = 310 min. Even counting the first 120 payments towards the 598, it is about 280. With the old 40-minute P it looks as if it fits (190), which is the trap. One good order for Wednesday: R 18:00-18:30; L 18:30-19:45; D 19:45-20:30 with T beside it; F 20:30-21:05 with H beside it, and a first part of P from 20:30 to 22:00 (up to 320 payments); V 22:00-00:30; R 00:30-01:00. Tuesday 28 April, 18:00 to 04:00: P 18:00-20:40 (or the remainder); R 20:40-21:10; S 21:10-03:10; R 03:10-03:40. P is the sensible pack to hold back: it showed no faults, while L and D failed and need the days before the 28th for any second fix. The soak is not a gate check and can give way if something needs a third run. Other orders that keep the rules earn full marks.
   - The work **agrees**
4. DECISION. No to 26 April. Aim for Sunday 3 May with board approval on 30 April, subject to all gate checks passing. Version 1 card payments stop at 23:59 on Thursday 30 April and version 2 cannot be fitted to 6.4, so 1 and 2 May have no portal card payments: 310 + 95 = 405 payments x \$142 = about \$57,500, which moves to ACH or the cashier windows rather than being lost. Monique needs a couple of days for the notice. A strong answer adds that after 30 April a return to 6.4 also means no cards, and that each further week's slip costs about 1,645 card payments. Holding the old site for two days is better than exposing customers' statements and losing bookings.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Private statements stored at the edge. Release notes rule E4, captures C-10, C-11 and C-15, and the load run (all 20 accounts get the same byte count between rebuilds). A professional fails tenant separation and also throws out the fast statement timing, which came from the same fault.
- A stall hidden by the test design. The load run has 24 booking users who each wait for an answer before sending again (Run 3 settings). In the 4-minute stall they log 24 slow samples, not 160. A professional measures against the planned arrival rate.
- Waiting pages counted as bookings. Release notes section 3 says the waiting page goes out as a 200; C-19 gives its size (486 + 4,318 = 4,804 bytes). A professional checks content and size, not only the status code.
- Slow TOS clock. Heartbeats in the interface trace show TOS stamps about 19.4 s behind the bridge. A professional corrects the posting delay before comparing it with 60 s.
- Zero failures in too small a sample. 120 payments cannot show under 0.5% at 95% confidence. About 598 are needed, which at 4 a minute takes the pack from 40 to 160 minutes, and it then no longer fits before TOS goes down at 22:00 on Wednesday. This is what rules out 26 April even if all fixes work.
- False alarms. Old TLS on an internal-only server and a statement still showing after sign-out look like failures of SEC-01, SEC-06 and SEC-03. A professional reads who can reach the server, and sees the 401 in C-16.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | SEC-04 is a Fail because one customer is served another customer's statement. | SEC-04 marked Fail. Evidence: captures C-10 and C-11 show customer B receiving the copy stored for customer A (same etag and 24,364-byte length, x-cache HIT, age 97). Explains that the edge stores /api/v2/account/\* for 300 s under host, path and query only, so whoever asks next gets the same copy. Treated as one of the most serious findings in the report. |
| c2 | 8 | PERF-04's fast figure is rejected because it timed stored copies, not the statement page. | PERF-04 is Fail or Not proven, not Pass. The 0.07 s figure is the edge replaying a stored copy. The statements really built took 4.9 to 7.4 s (9 in the steady period, 11 in the whole run), all over the 2.0 s limit. Also says that once the private copy is stopped, the extra statement work lands on the servers, so the whole load run must be repeated and earlier passes do not carry over. |
| c3 | 11 | PERF-03 is a Fail because the booking stall was hidden by the way the test was run. | PERF-03 marked Fail. Finds that bookings froze for about 4 minutes (21:31:20 to 21:35:20 ET). All 24 test users were stuck, so only 24 slow samples were logged, where about 160 customers would have arrived at 40 a minute. That is about 9% of 1,800, above the 5% allowed. Gives a corrected 95th percentile near 105 to 110 s (accept 60 to 180 s) or shows by count that 3.0 s is broken. Also records PERF-01 as not met: about 1,674 bookings sent against 1,800. |
| c4 | 8 | PERF-06 is a Fail: waiting pages were counted as successful bookings. | PERF-06 marked Fail. Finds 37 booking requests answered with the waiting page (all 4,804 bytes, 31 to 57 ms, status 200; about 21:36 to 21:38 ET). Rate is 37 of 1,674 = 2.2% in the steady period (or 37 of 1,897 = 2.0% for the whole run) against 0.5%. Supports it with capture C-19 or with the portal count: 1,897 requests less 37 = 1,860 load run appointments. |
| c5 | 9 | INT-03 is a Fail once the slow TOS clock is corrected. | INT-03 marked Fail. Shows that the TOS clock runs about 19 s behind (accept 19 to 20 s), from heartbeats stamped before they were sent or from negative delays. Corrected 95th percentile is about 75 s (accept 74 to 77 s) against 60 s; only about 71% of bookings post within 60 s, not 98%. |
| c6 | 8 | INT-06 is Not proven because 120 clean payments are too few. | INT-06 marked Not proven. 0 failures in 120 only shows the failure rate is under about 2.5% at 95% confidence. States that about 598 to 600 payments with no failures are needed to show under 0.5%, and that at 4 a minute this takes about 150 minutes plus 10 for set-up. |
| c7 | 6 | INT-01 and INT-05 are Fails, with the wrong records listed although totals agree. | Both marked Fail. The equal totals of 1,910 hide 14 confirmed appointments missing from TOS, 11 appointments with two active visits, and 3 cancelled in the portal but still active in TOS (HS7-030484, -030487, -030488) from the link drill. The workbook lists the appointment numbers. The 3 are tied to INT-05. |
| c8 | 4 | INT-02 is a Fail: evening slots carry the wrong date in TOS. | INT-02 marked Fail. After converting UTC to Eastern time, all 60 visits with slots at 20:00, 21:00 and 22:00 are one day late in TOS. Slot times and all other fields match. Accept 58 if the answer says it covers load run bookings only. |
| c9 | 6 | SEC-05 is Not proven because the scan was signed out early. | SEC-05 marked Not proven (accept Fail if the reason is right). The scanner followed /logout at 22:37:52, under 8 minutes into a run of 2 h 24. Every customer page after that returned a 302 redirect: 1,113 requests, against 50 made while signed in. So '0 High' says almost nothing about the signed-in site. |
| c10 | 5 | SEC-02 is a Fail because the second application server lacks required headers. | SEC-02 marked Fail. Responses from hs-app-02 (captures C-08 and C-16) have no strict-transport-security header, and the content security policy is report-only, so not enforced. Notes that Randy's six pages all came from hs-app-01. |
| c11 | 6 | SEC-01, SEC-03 and SEC-06 stay as Passes and apparent faults are explained. | All three are Pass. SEC-01: the old TLS versions are on the internal origin name only, which the public cannot reach. SEC-03: the statement served after sign-out (C-15) came from the edge copy; the same old cookie got 401 at /api/v2/me (C-16), so the session had ended. SEC-06: outside calls got no answer. Noting the old TLS as an observation is fine. |
| c12 | 9 | The report says no to 26 April, names 3 May, and weighs the card payment gap. | Clear no to 26 April, for both reasons: gate checks fail now, and even with every fix in, Wednesday cannot hold the 160-minute payment pack with the other TOS packs (about 310 minutes needed, 240 available before 22:00). Names Sunday 3 May, approved on 30 April, if the reruns pass. States the cost: version 1 card payments stop at the end of 30 April, so no portal cards on Friday 1 and Saturday 2 May, about 405 payments or \$57,500, with ACH and cashier windows as cover. |
| c13 | 6 | The running order fits the rules and fixes the faults in the first tests. | Times work on both nights. Wednesday 22 April, 18:00 to 02:00: R before L; L, D and F finished by 22:00; scan V then a refresh, done by 02:00; H and T beside packs that allow it. Tuesday 28 April: rest of P before 22:00, soak after a refresh, refreshed again by 04:00. Says what changes: bookings sent at a fixed arrival rate, page content checked, both servers tested, scanner kept off sign-out, about 598 payments. Part of P on Wednesday is fine. |
| c14 | 4 | A non-technical board member could decide from the report's first page. | The answer on 26 April, the new date and the main reasons are on page one in plain words. Terms such as percentile or cache are explained or avoided. Findings are ranked by what they mean for truckers and gates, not listed in test order. Four pages or fewer. Verdicts and figures agree between the report and the workbook. |

Fatal mistakes:

- Tells the board that 7.0 is ready to cut over on 26 April as it stands, or asks it to waive a gate check to keep that date.
- Reports SEC-04 as a Pass, so the board is told customers cannot see each other's statements when they can.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
