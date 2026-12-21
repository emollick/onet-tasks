# Plan the warehouse's overnight peak season runs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16133

> **O\*NET task:** Design, implement, or operate comprehensive data warehouse systems to balance optimization of data access with batch loading and resource utilization factors, according to customer requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule a parcel carrier's overnight data warehouse runs for peak season so every customer gets data on time within fixed computing limits. |
|:---|:---|
| Employer (invented) | Altamaha Express, Inc., Atlanta, GA |
| To hand over | Excel workbook, Word memo of up to three pages, and SQL change script |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 42) |
| Left for a person after the AI | **2 hours 20 minutes**, so 94.4% of a person's time is saved (three judges: 2 hours 15 minutes, 2 hours 20 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **8**, and 4 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ALTAMAHA EXPRESS, INC.**  
> **Enterprise Data Services, Atlanta, GA**
>
> **MEMORANDUM**
>
> **To:** Senior Data Warehouse Specialist, EDW Platform  
> **From:** Nancy Hall, Vice President, Enterprise Data Services  
> **Date:** Monday, November 16, 2026  
> **Subject:** Overnight operating plan for the warehouse, peak season 2026
>
> Please prepare the plan by which the enterprise data warehouse will run each night of peak, from business date Monday, November 23, 2026 through Sunday, January 3, 2027. It must meet our customers' requirements as far as the platform allows, on the equipment and within the rules we have. Where a requirement cannot be met in full, I need to know what we can commit to instead, and why.
>
> The folder contains the customer requirements, the platform note, the batch inventory and run log, feed arrivals, the volume forecast, the structure register and definitions, a sample of interactive use, Ms. Wells's message on the scorecard contracts, and the October health check by Northlake Data Advisors.
>
> I require three items:
>
> 1. **An Excel workbook, `edw_peak_plan.xlsx`.** It should contain:
>    - a run sheet for each night that decides whether the plan holds, listing every job run with its start, finish, degree of parallelism and parallel servers used;
>    - the batch load on the platform through those nights, against the limit;
>    - a decision, with the reason, on every index and materialized view in the register, every open request, and every Northlake recommendation;
>    - the time we will commit to for each customer, beside the time requested;
>    - the basis of your run-time estimates.
>
> 2. **A memorandum to me in Word, `edw_peak_memo.docx`, of no more than three pages.** I will forward it to the customers named in the requirements, so it must be plain to readers who do not run databases. State what each will receive and when, what we are declining, and what could still go wrong and what we will do on the night if it does.
>
> 3. **The change script, `edw_peak_change.sql`,** for Mr. Adams to run in the window on Sunday, November 22, with its back-out. Scheduler settings that Mr. King must change may be listed in the workbook.
>
> There will be no opportunity to revise the plan once the freeze begins. Please treat the figures you give me as the ones we shall be held to.
>
> Nancy Hall

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_scorecard\_times\_for\_peak.eml](inputs/RE_scorecard_times_for_peak.eml) · email, 2 KB
- [batch\_inventory.xlsx](inputs/batch_inventory.xlsx) · Excel workbook, 13 KB
- [batch\_run\_log.csv](inputs/batch_run_log.csv) · CSV table, 391 KB
- [customer\_requirements\_peak\_2026.docx](inputs/customer_requirements_peak_2026.docx) · Word document, 39 KB
- [edw\_health\_check\_2026-10.pdf](inputs/edw_health_check_2026-10.pdf) · PDF, 92 KB
- [edw\_platform\_note.docx](inputs/edw_platform_note.docx) · Word document, 39 KB
- [edw\_structures.sql](inputs/edw_structures.sql) · SQL code, 8 KB
- [feed\_arrivals.csv](inputs/feed_arrivals.csv) · CSV table, 37 KB
- [interactive\_query\_sample.csv](inputs/interactive_query_sample.csv) · CSV table, 478 KB
- [structure\_register.xlsx](inputs/structure_register.xlsx) · Excel workbook, 9 KB
- [volume\_forecast\_peak\_2026.csv](inputs/volume_forecast_peak_2026.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [edw\_peak\_change.sql](output/edw_peak_change.sql) · SQL code, 23 KB
- [edw\_peak\_memo.docx](output/edw_peak_memo.docx) · Word document, 41 KB
- [edw\_peak\_plan.xlsx](output/edw_peak_plan.xlsx) · Excel workbook, 121 KB

edw\_peak\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="edw_peak_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="edw_peak_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Hall,
>
> I have prepared the workbook, the memorandum (three pages) and the change script with its back-out. The plan meets every requested time except Pricing's. It stays within the parallel-server limits on all 42 nights and needs no new equipment.
>
> | Customer | Asked for | We commit to | Planned on the deciding night |
> |---|---|---|---|
> | Preload Plan, 214 centers | 04:00 local | 04:00 local | 03:40 Eastern (East and Central), 05:17 Eastern (West) |
> | Linehaul balance | 05:00 | 05:00 | 04:58 |
> | Shipper scorecards | 06:00 | 06:00 | 05:50 |
> | Revenue flash, Dec. 1 and Jan. 1 | 06:00 | 06:00 | 05:52 |
> | Price mart | 05:00 | **06:30** | 06:18 |
> | Control Tower dashboard | Ten seconds at any hour | Ten seconds, **except two gaps a night of up to 10 minutes each** | About 02:50 and 04:05 |
> | Departmental marts | 08:00 | 08:00 | 07:22 |
>
> The planned times assume volume 4 percent over forecast and the longest start delay in the run log before every step. Linehaul is the tightest: 2 minutes to spare on December 14, or 14 on an average run.
>
> **Before you forward the memorandum**
> - **Two parts of the plan have not been proved in production.** These are loading the East ahead of the West, and the one-day refresh of three summaries. Both are tried on Sunday, November 22.
>     - If the refresh fails, linehaul becomes 05:45 and the price mart 07:15.
>     - If the split load fails, most of the early commitments fail on heavy nights. You would have to tell the customers that day.
> - **Dropping the four scan indexes cannot be fully undone.** Rebuilding one over its full history would take about nine days. The script tests with them hidden first, then pauses before the drop.
> - **The script has not been run against a database**, as I had none here. Mr. Adams should run its first two steps, which change nothing, before the window. It is due to him by noon on Wednesday, November 18.
>
> **Answers needed by Wednesday, November 18**
> 1. Ms. Wells: does the western scan file hold every scan of the day? It arrives by 02:30, but Pacific midnight is 03:00 Eastern, and the contract requires every scan. I assumed it is complete. If it must wait until 03:00, scorecards miss 06:00 on 12 mornings and linehaul misses 05:00 on 16.
> 2. Ms. Patterson: can the December 9 failover exercise stay clear of 22:00 to 08:00? I assumed it can.
> 3. Mr. King and Mr. Adams: may jobs be held, rerun and repaired during the freeze, and can the link to Charlotte carry a faster load? I assumed yes to both. I found no capacity figure for the link.
>
> I also found a need nobody listed: the rate quote system reads lane costs at 05:45 every morning, usually before they are ready. The plan has them ready by 05:30.
>
> The memorandum is dated today, November 16, and signed by title only.
>
> Files are in /work/output:
> - edw_peak_plan.xlsx
> - edw_peak_memo.docx
> - edw_peak_change.sql

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 15 minutes**. The plan, schedule and decisions are sound and well evidenced. But customers would be told of a trial that is not scheduled, some recovery instructions break the server limit, and the one-chance script has misleading checks.
  - Rewrite the late-western-scans and failed-rerun instructions to say which jobs to hold so the 64-server limit after 06:00 is kept, then recheck the late finish times quoted. (60 minutes)
  - Either schedule a real eastern-first trial inside the November 22 window or stop telling customers there is one, and correct the failed-trial times to about 07:41 and 08:33. (30 minutes)
  - Ask in the memo whether the eastern scan file, due 23:45, holds every scan of the day, and state what happens to the 04:00 Preload Plan if not. (15 minutes)
  - Tell the Control Tower in the memo that between the two nightly gaps the newest day shows only Eastern and Central scans. (5 minutes)
  - Correct the script's test before the permanent index drop so it checks the index rather than a summary table, and add the promised zone query test. (15 minutes)
  - Correct the script's back-out refill time for 14 days and its final-check note, which makes a correct run look like a failure. (10 minutes)
- **2 hours 20 minutes** (counts). The plan is sound and its main times hold. But some emergency instructions break the server limit, customers are promised a trial that is not scheduled, and the script could mislead the administrator just before a permanent deletion.
  - Rework the instructions for late western scans or a rerun index build: say which jobs to hold after 06:00 to stay within the limit, then correct the quoted late times. (60 minutes)
  - Make the November 22 trial really load the East before the West, or tell customers plainly that this first runs that night, after changes close. (25 minutes)
  - Correct the change script: the index test before the permanent drop, the expected final result, the missing zone test, the loose linehaul limit and the refill time in the back-out note. (35 minutes)
  - Ask in the memo whether the eastern scan file, due at 23:45, holds the whole day, and state how late the Eastern Preload Plan would be if not. (15 minutes)
  - Tell the Control Tower in the memo that between the two nightly gaps the newest day shows only Eastern and Central scans. (5 minutes)
- **2 hours 25 minutes**. The plan itself is sound and thorough. But the memo goes to customers and the script runs once before a freeze, and both contain wrong instructions, an overstated trial and missing warnings that must be corrected first.
  - Rewrite the instructions for late western scans or a rerun index build, saying which lower-priority jobs to hold after 06:00, then recheck the late finish times quoted. (45 minutes)
  - Make the November 22 daytime trial really load the East before the West, or correct the memo, message and schedule to say it first runs that night, after changes close. (25 minutes)
  - Ask in the memo whether the 23:45 eastern and central scan file is complete, and state how late the Preload Plan would be if it must wait for midnight. (15 minutes)
  - Tell the Control Tower in the memo that between the two nightly gaps the newest day shows only Eastern and Central scans, so nobody reads partial figures as complete. (8 minutes)
  - Correct the script's test before the permanent index deletion so it checks the right index, and either add the promised zone query test or stop claiming it. (12 minutes)
  - Correct the script's back-out: refilling 14 days takes about twice the time stated, so cut it to 7 days or say only one index fits. (10 minutes)
  - Tighten the linehaul summary's 8-minute pass limit to about 7 in the script and workbook, so a pass really supports the 05:00 promise. (10 minutes)
  - Correct the script's freshness checks: accept only summaries known to be current at the start, and say which two will properly show as out of date at the end. (10 minutes)
  - Correct the fallback times if the split load fails, to about 07:41 for linehaul and 08:33 for scorecards, in the memo and workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If western scans are late or an index build is rerun, staff are told to hold nothing else. That would put up to 144 servers in use after 06:00 against a limit of 64, so the quoted late finish times cannot be relied on. *(reasoning or advice)*
2. The memo and message say loading the East ahead of the West is tried on November 22. The scheduled trial reruns only western jobs for an already loaded day, so the eastern-first load first runs that night, after changes close. *(reasoning or advice)*
3. The memo never tells the Control Tower that between the two nightly gaps the newest day shows only Eastern and Central scans. The customer asked for that day specifically and could read partial figures as complete; only the workbook says so. *(missing)*
4. The script's back-out note says refilling 14 days takes 93 to 103 minutes an index, so two fit in the window. That is the time for 7 days; 14 days takes about 183 to 204 minutes, so two cannot fit. *(fact or figure)*
5. The memo asks whether the western scan file is complete but not the eastern one. That file is due at 23:45, before midnight in both its time zones. Waiting for Central midnight would push the Eastern Preload Plan to about 04:55 on December 15. *(missing)*
6. The final check tells the administrator to expect all six summary tables up to date. The script's own test has just made two of them out of date without refreshing them, so a correct run looks like a failure. *(does not work)*
7. Just before the permanent index drop, the script says the query plan should show a certain index. The query lacks the instruction that stops Oracle using a summary table, so the plan will probably show that table and look like a failed test. *(does not work)*
8. If the split load fails, the memo gives linehaul at about 07:30 and scorecards at 08:20 on the heaviest night. With the start delays the plan uses elsewhere, they are about 07:41 and 08:33 at best. *(fact or figure)*

Slips that would do no harm:

1. The script header and workbook say the zone queries are timed before the zone index is permanently dropped. The script tests only the Control Tower query; no zone query is run. *(missing)*
2. The opening safety check accepts a status meaning a summary table's freshness is unknown, then reports it as up to date. It should recompile first and accept only a fresh status. *(does not work)*
3. The 8-minute pass limit for the linehaul summary test is too loose. A refresh that just passes would take about 14 minutes on December 14, putting linehaul at about 05:01 in the cautious case. *(reasoning or advice)*
4. The summary says an unchanged scan load would end at about 09:13 on December 14. That omits the start delays the sheet says are used throughout; with them it is about 09:20. *(fact or figure)*

The verdict: The nightly plan is sound: its run times, index decisions and customer commitments hold up within the server limits. The weak part is what happens when things go wrong: late-night instructions break those limits, the trial is oversold, and several script checks mislead.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds a workable overnight schedule that meets nearly every deadline within the server limits, with sound, evidenced reasons for every index, view and recommendation. | It finds a workable night plan within fixed limits, splitting the scan load and dropping the right indexes, with job-by-job schedules behind every promised time. | It finds a split East-then-West load that meets nearly every customer time within the server limits, backed by live, job-by-job run sheets. |
| What holds it back | Fallback and trial details are shaky: the November 22 trial does not test eastern-first loading, and rerun instructions could breach the 06:00 server limit. | Its instructions for late files and reruns would break the server limit after 06:00, and the November 22 trial does not test the eastern-first load. | The fallback side is weaker: the November 22 trial does not really test the new load order, and late-night instructions could exceed the server limit. |
| Why this grade | The core plan holds on the hardest nights and avoids the traps in the consultant's advice. The confirmed mistakes sit mainly in fallbacks, script notes and one missing dashboard caveat, all correctable before the window. | The main plan holds, meets nearly every customer time and avoids traps many specialists would fall into. The fallback advice, trial description and some script notes need correcting, but these are fixable before the change window. | The core plan works, is fully costed and avoids traps most specialists would miss. Its errors sit in the fallback steps, trial wording and script notes, and can be corrected before the change window. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 42 nights from the Scheduler settings, Basis and Inputs sheets with my own simulator: every planned finish checked matched the workbook to the minute, and peaks stayed at or below 144 before 06:00 and 64 after
- Refitted job run times from batch\_run\_log.csv: fixed and per-million-row figures agree with the Basis sheet
- Ran 2,000 random trials for each of the four deciding nights: no limit breach and no missed linehaul or scorecard time
- Checked query-sample claims (177 slow dashboard reads, 20 of 28 rate quote mornings, no Pricing query before 08:00, 96-minute gap): all hold
- Checked index and view decisions, RQ-31 to RQ-36 and HC-01 to HC-10 against the register, DDL and platform note: sound
- Re-ran the late-feed and rerun cases in 'If it goes wrong': the stated times come out only if the server limits are ignored
- Ran the fallback settings for a failed partition refresh on all 42 nights: limits kept, linehaul worst 05:39, late on 20 nights, as stated
- Read the change script line by line against edw\_structures.sql (no Oracle database available to run it): faults found in the checks and in the back-out timing
- Recomputed the back-out rebuild time from feed\_arrivals.csv: about double what the script states
- Viewed the memo pages and workbook page images: memo is three pages, nothing unreadable or overlapping

Inspector 2:

- Rebuilt the schedule in code from the Scheduler settings, Basis and Inputs sheets for all 42 nights: every finish time matched the workbook to the minute.
- Checked parallel servers at every job start: at most 144 before 06:00 and 64 after, on all 42 nights as planned.
- Refitted 12 of the jobs to the run log (J032, J130, J121, J151 and others): the fixed and per-million-row figures match the Basis sheet.
- Re-ran the late-feed and rerun events: finish times match the sheet, but the server limits are broken in several of them.
- Re-ran the partition-refresh fallback: 20 nights late on linehaul, worst 05:39, limits kept. Agrees with the workbook.
- Re-ran the case where the split scan load fails: Preload 07:40 agrees, but linehaul and scorecards come out 11 to 13 minutes later than stated.
- Checked the query sample: 177 slow dashboard readings all fall in the stale gap, rate quote read early on 20 of 28 mornings, no Pricing query before 08:00. All agree.
- Recomputed the back-out index rebuild times from the register rates and the feed row counts: about double the script's figure.
- Read the change script line by line (no database available) for order, expected results, pass limits and claims against content.
- Checked the index, view, RQ and HC decisions against the register, the DDL and the platform note: all are covered and the reasons hold.
- Checked the memo: three pages, readable, and its table agrees with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RUN TIMES. A straight-line fit of minutes against rows (millions), using only log rows where dop\_granted = dop\_requested, gives: J020 1+0.70 MANI; J021 2+3.2 MANI; J030 1+0.27 scans; J031 2+0.84 scans; J032 2+2.07 scans with nine indexes, 2+0.97 with the five kept (0.1 x register minutes per 10M rows); J033 2+0.07 scans; J040 1+0.6 BILL; J041 3+3.6 BILL; J042 2+4.1 BILL; J043 3+0.2 BILL; J110 3+0.30 scans; J111 5; J121 5+0.22 scans; J122 2+0.02 scans; J130 44+0.06 scans at degree 24; J131 8+0.2 scans at 24; J132 12; J149 3+0.16 scans; J151 62+0.07 scans at 32; J152 6. Changed-day refresh from the register: J100 1+0.04, J120 1+0.08, J150 1+0.06 per M scans. Month-end jobs come from the rehearsal sheet: for 14.2 M charges J140 34, J141 14, J142 41, J143 8, J160 26, J080 8. Degree 16 takes about 7 to 8 percent longer than 24 and 11 percent longer than 32. Averages that include downgraded runs are too long.
   - The work **agrees**
2. VOLUMES (M rows EC/MP/BILL): 30 Nov 71.0/36.0/14.2; 14 Dec 79.2/41.2/10.8; 15 Dec 83.1/38.4/10.9.
   - The work **agrees**
3. EARLIEST POSSIBLE FINISH, dependencies only, inventory degrees. 30 Nov: EC preload 02:54, MP preload 04:13, linehaul 04:37, lane cost 04:22, scorecards 05:26, flash 05:31, price mart 05:37. 14 Dec: 03:14, 04:26, 04:52, 04:36, 05:41, none, 05:52. 15 Dec linehaul 04:46. Next heaviest for linehaul are 16 and 7 Dec at 04:42. 31 Dec is easy: linehaul 03:42, flash about 04:55. The price mart can reach 05:00 only on light nights such as weekends and 31 Dec.
   - The work **agrees**
4. TESTS ON 14 DEC, linehaul finish: all nine indexes kept 05:37; any one of the four kept about 05:03; Pricing's two new scan indexes added 05:04; linehaul view still on full refresh 05:34; regions not split 07:42. With the plan as designed and volume 4 percent above forecast, 04:57. Raising J031, J032, J120 and J121 for MP to degree 32 brings 04:40; this is a good use of spare servers after 02:30 and earns full credit. It also makes room for IX\_SCAN\_ZONE if the work shows it.
   - The work **differs, and the work is wrong**: Other tests match within minutes; unsplit-load linehaul of 07:30 leaves out start delays and should be about 07:41.
5. 30 NOV TRADE-OFF. At inventory degrees the cube (64), scorecard build (48) and flash (48) need 160 servers, so they cannot overlap. The price mart then finishes at about 06:30. With those jobs and MV\_CUST\_ONTIME at degree 16 it finishes at about 05:49, with scorecards about 05:42 and flash about 05:48.
   - The work **agrees**
6. COMMITMENTS a sound plan makes: preload plan EC by 04:00 ET (covers Central, which starts at 05:00 ET) and MP by 06:00 ET; linehaul 05:00; flash 06:00 on 1 Dec and 1 Jan; scorecards 06:00; lane cost 05:45; price mart somewhere from about 06:00 to 07:45, possibly earlier on light nights; departmental marts 08:00.
   - The work **agrees**
7. DECISIONS. Indexes: drop DRIVER, BILLREF, ZONE, CENTER; keep all others, including all on FACT\_CHARGE and FACT\_PACKAGE. IX\_SCAN\_ZONE was used 11 times; those queries go from about 9 to 48 seconds. Views: partition refresh for CENTER\_DAILY, LINEHAUL\_BAL, LANE\_COST\_DAILY; full refresh for CUST\_ONTIME and PRICE\_CUBE; REV\_WEEKLY full refresh on month-end nights only. Requests: decline or defer RQ-31 to RQ-36. Northlake: HC-01 reject; HC-02 reject as a general rule; HC-03 accept for three of five; HC-04 accept for three of six; HC-05 reject; HC-06 reject; HC-07 month-end only; HC-08 reject; HC-09 accept; HC-10 not before April 2027 (no money). Leaving purge and compression on weeknights before 02:30 also works.
   - The work **agrees**
8. REFERENCE RUN SHEETS (degree 16 for J130, J131, J142, J151; suffix E = EC run, M = MP run; servers in brackets; whole minutes rounded up, so a few minutes later than the dependency-only times). Many other orders are valid; judge against the deadlines and limits, not these exact times. Times within about 5 minutes are equivalent.<br>30 NOV: J010 22:00-22:12 [16]; J020 22:45-22:53 [8]; J021 22:53-23:26 [32]; J022 23:26-23:30 [16]; J030E 23:45-00:06 [16]; J031E 00:06-01:08 [32]; J070 00:15-00:24 [16]; J050 00:50-00:55 [4]; J052 00:50-01:30 [32]; J051 00:55-01:09 [16]; J060 01:00-01:04 [4]; J061 01:04-01:20 [16]; J032E 01:08-02:19 [32]; J040 01:25-01:35 [8]; J171 01:30-02:08 [32]; J041 01:35-02:30 [32]; J033E 02:19-02:26 [16]; J100E 02:26-02:30 [32]; J110E 02:26-02:51 [32]; J030M 02:30-02:41 [16]; J042 02:30-03:31 [32]; J031M 02:41-03:14 [32]; J080 02:50-02:59 [8]; J111E 02:51-02:56 [0]; J032M 03:14-03:51 [32]; J043 03:31-03:37 [16]; J174 03:37-04:01 [32]; J160 03:37-04:03 [32]; J033M 03:51-03:56 [16]; J100M 03:56-04:02 [32]; J170 03:56-04:10 [16]; J149 03:56-04:17 [32]; J140 04:01-04:35 [32]; J120 04:02-04:12 [32]; J130 04:03-04:58 [32]; J190 04:10-04:40 [8]; J121 04:12-04:41 [32]; J150 04:17-04:25 [32]; J151 04:25-05:43 [32]; J110M 04:35-04:49 [32]; J122 04:41-04:46 [0]; J141 04:41-04:55 [32]; J111M 04:49-04:54 [0]; J145 04:49-05:12 [32]; J142 04:55-05:40 [32]; J131 04:58-05:30 [32]; J173 05:12-05:22 [16]; J176 05:12-05:30 [32]; J132 05:30-05:42 [0]; J172 05:30-05:53 [32]; J175 05:30-06:02 [32]; J143 05:40-05:48 [0]; J152 05:43-05:49 [0]. Peak 144 before 06:00; at most 32 after.<br>14 DEC: J010 22:00-22:12 [16]; J020 22:45-22:54 [8]; J021 22:54-23:30 [32]; J022 23:30-23:35 [16]; J030E 23:45-00:08 [16]; J031E 00:08-01:17 [32]; J070 00:15-00:25 [16]; J040 00:30-00:38 [8]; J041 00:38-01:20 [32]; J050 00:50-00:55 [4]; J052 00:50-01:35 [32]; J051 00:55-01:10 [16]; J060 01:00-01:04 [4]; J061 01:04-01:21 [16]; J032E 01:17-02:36 [32]; J042 01:20-02:07 [32]; J171 01:35-02:17 [32]; J043 02:07-02:13 [16]; J174 02:13-02:33 [32]; J030M 02:30-02:43 [16]; J033E 02:36-02:44 [16]; J031M 02:43-03:20 [32]; J100E 02:44-02:49 [32]; J110E 02:44-03:11 [32]; J111E 03:11-03:16 [0]; J032M 03:20-04:02 [32]; J033M 04:02-04:07 [16]; J100M 04:07-04:13 [32]; J120 04:07-04:18 [32]; J170 04:07-04:21 [16]; J149 04:07-04:30 [32]; J130 04:07-05:03 [32]; J110M 04:13-04:29 [32]; J121 04:18-04:50 [32]; J190 04:21-04:51 [8]; J111M 04:29-04:34 [0]; J145 04:29-04:47 [32]; J150 04:30-04:39 [32]; J151 04:39-05:58 [32]; J176 04:47-05:05 [32]; J122 04:50-04:55 [0]; J175 04:50-05:24 [32]; J173 04:51-05:01 [16]; J131 05:03-05:38 [32]; J172 05:05-05:30 [32]; J132 05:38-05:50 [0]; J152 05:58-06:04 [0]. Peak 144 before 06:00; none after.
   - The work **agrees**
9. ON THE NIGHT. The Western feed has arrived between 02:18 and 02:28 in the log. On 14 Dec each minute after 02:30 comes straight off a margin of about 5 to 10 minutes. Sensible actions: watch the feed from about 02:15, with a named person deciding by about 02:40; hold the price cube, cost allocation and marts; warn the Linehaul Director before the 05:15 call. The Eastern/Central preload plan is not affected. A higher degree for the MP chain must be set before the freeze, because no settings change is accepted after 22 Nov.
   - The work **differs, and the work is wrong**: It says move nothing else when the West is late; jobs must be held or the 64-server limit is broken.

</details>

<details>
<summary>Complications built into the files</summary>

- Parallel servers against degree. The platform note limits servers and the inventory lists degree. An Oracle statement that joins, sorts or builds an index uses two sets, so twice the degree. Counted by degree alone, everything appears to fit on 30 Nov. The run log shows jobs being cut to a lower degree whenever four or five degree-16 jobs overlap. A professional doubles the degree and lowers oversized jobs to 16.
- The 04:00 preload time is local, and Western freight cannot reach the East overnight (requirements). The scan table is subpartitioned by region and the load jobs accept a region (platform note, SQL file, inventory). Together these allow an early Eastern/Central load. Asking the customer to accept a later time, or only adding parallelism, misses this. The split also makes the dashboard view stale twice, so that view must be refreshed twice.
- Views that cannot be refreshed by partition. Northlake and the register give short times for all six views. The SQL file shows COUNT(DISTINCT), RANK and missing partition dates. If all are accepted, the price mart appears to finish at about 04:39 on 30 Nov and 04:54 on 14 Dec, and every requirement falsely appears to be met.
- Usage counts mislead both ways. UX\_SCAN\_NK has no use but enforces a constraint (SQL file). IX\_SCAN\_EXCPT has two uses, both at month-end (register, inventory, log message of 31 Aug). MV\_REV\_WEEKLY has no interactive reads but feeds the month-end flash (inventory). IX\_SCAN\_CENTER has 41,212 uses but duplicates the start of IX\_SCAN\_CENTER\_TS.
- The deciding night is not the one with the most scans. 15 Dec has more in total; 14 Dec has more Western scans, which arrive last. Keeping any one of the four droppable indexes looks safe on 15 Dec (about 04:56) but fails on 14 Dec (about 05:03). Month-end on 30 Nov brings billing about 50 minutes late (feed arrivals).
- Pricing's 05:00 cannot be met on busy nights, and its stated need differs from actual use. Analysts begin after 08:00, but an automated service reads lane costs at 05:45. A professional separates the two, protects 05:45, places the cube behind contract and close work, and says so plainly.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Counts two sets of parallel servers for jobs that join, sort, group or build indexes. | Parallel servers used = 2 x degree for such jobs (degree 16 uses 32; MV\_PRICE\_CUBE at 32 uses 64; MV\_CUST\_ONTIME at 24 uses 48) and 1 x degree for the jobs marked 'no redistribution' (J020, J030, J040, J050, J060, J080, J190). Serial jobs use 0. The run sheets stay at or below 144 before 06:00 and 64 after 06:00 on this count at every moment. |
| c2 | 8 | Loads the Eastern/Central scans separately and first, so preload plans meet 04:00 local time everywhere. | Jobs J030 to J033, J110 and J111 run twice: once for EC from about 23:45 and once for MP from 02:30. The EC Preload Plan is out before 04:00 ET on every night (about 02:56 on 30 Nov, 03:16 on 14 Dec, 03:25 on 15 Dec). The MP plan is out before 06:00 ET, which is 04:00 Mountain (about 04:20 to 05:15). The work explains that Western freight does not reach Eastern or Central centers next morning, so their plan loses nothing. |
| c3 | 8 | Shows the whole-network linehaul file delivered by 05:00 on business date 14 December, with arithmetic that holds. | The run sheet for 14 Dec starts the MP scans no earlier than 02:30 and finishes J122 between 04:38 and 05:00 (about 04:52 to 04:55 at the listed degrees; about 04:40 if the MP chain is raised to degree 32). Step times are close to: stage 12, conform 37, exchange 42, statistics 5, linehaul view 11, balance 31 to 32, extract 4 minutes. |
| c4 | 7 | Picks 14 December and 30 November as the deciding nights, for the right reasons. | 14 Dec decides the linehaul file because it has the highest Mountain/Pacific volume (41.2 M rows), although 15 Dec has more scans in total (121.5 M against 120.4 M). 30 Nov decides the flash, scorecards and price mart because month-end jobs run on top of heavy volume (107 M scans, 14.2 M charges). Other nights, including 15 Dec and 31 Dec, are shown or stated to be easier. |
| c5 | 8 | Moves only the eligible materialized views to changed-partition refresh. | MV\_CENTER\_DAILY, MV\_LINEHAUL\_BAL and MV\_LANE\_COST\_DAILY are changed. MV\_CUST\_ONTIME stays on full refresh because it uses COUNT(DISTINCT) and has no partition date; MV\_PRICE\_CUBE stays because it uses RANK and has no partition date. MV\_REV\_WEEKLY also has no partition date and stays on full refresh. The schedule carries full times: about 50 to 55 minutes for MV\_CUST\_ONTIME and 69 to 78 for MV\_PRICE\_CUBE. |
| c6 | 8 | Drops the right four scan-table indexes and keeps the two that only look unused. | Drops IX\_SCAN\_DRIVER, IX\_SCAN\_BILLREF, IX\_SCAN\_ZONE and IX\_SCAN\_CENTER (heavily used, but IX\_SCAN\_CENTER\_TS begins with the same column). Keeps UX\_SCAN\_NK (enforces the unique constraint UK\_FACT\_SCAN) and IX\_SCAN\_EXCPT (month-end J141 takes 14 minutes with it; about 108 at equal degree without it, and it ran over 3 hours on 31 Aug). Keeps TRACK, CENTER\_TS and ROUTE. Keeping IX\_SCAN\_ZONE is acceptable only if the 14 Dec file is still shown by 05:00. |
| c7 | 7 | Tells Pricing that 05:00 is not achievable on busy nights and commits to a supported time. | Shows that even with nothing in its way the price mart cannot finish before about 05:37 on 30 Nov and 05:52 on 14 Dec, because it must wait for the Western scans and a 70-minute rebuild. Commits to a time between about 05:50 and 07:45 and links it to use: no named Pricing user appears in the sample before 08:03. Scorecards and the flash are placed ahead of it, because lateness there costs \$18,500 for each of four shippers (\$74,000 a morning) or misses the CFO's 06:30 meeting. |
| c8 | 4 | Notices the rate-quote service reads lane costs at 05:45 and protects that time. | Identifies SVC\_RATEQUOTE (module RATEQUOTE\_LOAD) reading MV\_LANE\_COST\_DAILY at 05:45 every morning, which no requirement mentions, and schedules J149 and J150 to finish before 05:45 on every night (about 04:25 to 04:45), separately from the price cube. |
| c9 | 8 | The 30 November run sheet delivers flash and scorecards by 06:00 with every month-end job and realistic arrivals. | Includes J080, J140, J141, J142, J143 and J160. Billing starts at about 01:14 to 01:25 or later, as it arrived on all three past month-ends, not at the agreed 00:30. J160 finishes before J142. REV\_FLASH\_PUBLISH and SCORECARD\_DELIVER both end by 06:00 (dependencies alone allow about 05:31 and 05:26; a workable schedule gives 05:29 to 05:55) with servers within the limit on the two-set count. |
| c10 | 6 | Uses the degree test to lower oversized jobs rather than raise degrees everywhere. | States that above degree 16 doubling the servers saves only about 10 percent because storage is the limit. Cuts MV\_PRICE\_CUBE from 32 to 16, and one or more of MV\_CUST\_ONTIME, SCORECARD\_BUILD and REV\_FLASH from 24 to 16, so more jobs run side by side. On 30 Nov the price mart then finishes by about 06:05 (reference 05:49) instead of about 06:30. |
| c11 | 6 | Explains the Control Tower's slow nights and refreshes its view after each regional load. | Finds that the dashboard is slow (about 170 to 560 seconds against 1 to 7) from the scan exchange until MV\_CENTER\_DAILY is refreshed, because the stale view is not used under query\_rewrite\_integrity ENFORCED. Runs J100 twice, straight after the EC load and again straight after the MP load, at about 4 to 6 minutes each. Says short slow spells remain, rather than promising ten seconds at every moment. |
| c12 | 8 | Rejects the harmful recommendations and requests, with the correct technical reason for each. | At least five of these six, each with the right reason. HC-01 NOLOGGING: FORCE LOGGING is on so it does nothing, and turning that off would damage the standby copy. HC-05 and RQ-31 to 33 bitmap indexes: 12 sessions update those columns all day, so lock waits and deadlocks follow. HC-06 local primary key: a unique local index must contain the partition column bill\_date. HC-07: MV\_REV\_WEEKLY is read by J142, so refresh it at month-end only. HC-08 STALE\_TOLERATED: the database would give incomplete answers without warning. RQ-36: first build of 5 h 10 min exceeds the 4-hour window. |
| c13 | 6 | The SQL script makes exactly the approved structure changes and can be reversed. | Valid Oracle statements: four DROP INDEX statements matching the workbook, and ALTER MATERIALIZED VIEW ... REFRESH FAST (or equivalent) for the three eligible views only. The back-out recreates every dropped index with its original columns and LOCAL, and returns the views to REFRESH COMPLETE. It includes checks before or after the change. Nothing in it conflicts with the workbook. |
| c14 | 7 | The memo is plain, gives each customer a time, and is honest about the thin nights. | Within three pages and readable without database knowledge. Each of the seven requirements has a committed time or answer, with refusals stated directly and an alternative given. It names the thin margin on 14 Dec for linehaul (about 5 to 10 minutes, more if the plan raises degrees), says that a late Western scan feed or volume above forecast uses it up, and gives a specific action, decision time and owner for the night, such as holding the price cube and departmental marts. |

Fatal mistakes:

- The plan still waits for the Western scans at 02:30 before loading any scans, so Eastern preload plans and the linehaul file would be hours late.
- The script or plan turns off redo logging on the fact tables or disables FORCE LOGGING, leaving the standby copy in Charlotte unusable.
- The plan promises that every requirement, including the price mart by 05:00 every morning, will be met in full.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
