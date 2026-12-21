# Build the Q1 trading system metrics pack

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15984

> **O\*NET task:** Identify, track, or maintain metrics for trading system operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work six operating metrics for an insurer's futures trading platform from raw logs, reset the paging rules, and advise on retiring a gateway. |
|:---|:---|
| Employer (invented) | Chuckanut Mutual Life Insurance Company, Bellingham, WA |
| To hand over | Excel workbook, JSON rules file and two-page Word memo |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 42) |
| Left for a person after the AI | **65 minutes**, so 97.1% of a person's time is saved (three judges: nothing, 65 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Gonzalez <fgonzalez@chuckanutmutual.com>  
> **To:** Eric Knight <eknight@chuckanutmutual.com>  
> **Cc:** Rosemary Romero <rromero@chuckanutmutual.com>  
> **Date:** Monday, April 13, 2026, 7:48 AM  
> **Subject:** Q1 trading system metrics pack: yours, due Friday noon
>
> Eric,
>
> You have the Q1 metrics pack for the hedge trading platform. It goes to Clyde Chapman's Trading Systems Oversight Committee on April 23. I want it by noon Friday so I can read it properly first.
>
> Three things:
>
> 1. **Q1_2026_metrics_pack.xlsx.** All six TSM-04 metrics by month, for the quarter and by day, with pass or fail against target. Work them from the logs, not from the dashboard. Reconcile every monthly figure to what the dashboard published, with the size of each reconciling item. Include a list of every in-session outage and slowdown, with start, end, instruments and orders affected. Rosemary in Internal Audit will re-perform a sample, so she must be able to see how each number was made.
>
> 2. **alert_rules_Q2_2026.json.** The paging rules for Q2, in the same layout as the current file. Put the back-test against Q1 in the workbook: what each rule would have caught, how soon, and how many pages it would have cost us. The on-call rota is worn out and I will not sign rules that have not been tested.
>
> 3. **A memo to the Committee, .docx, two pages at most.** Tell them how the platform ran in Q1 and what they need to decide. Ryan Hall is asking them to retire GW-A on April 30. His paper is in the folder. I want your recommendation on that, yes or no, with the evidence and what we should do next. Clyde is an actuary, not a trading systems person. Write it so he can follow it without calling me.
>
> Everything is in the folder. If the logs do not settle something, say so plainly. Do not guess at it.
>
> Frances
>
> Frances Gonzalez  
> Director, Hedging Systems and Analytics  
> Chuckanut Mutual Life Insurance Company, Bellingham, WA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GW-B\_status\_and\_proposal\_2026-04-07.pdf](inputs/GW-B_status_and_proposal_2026-04-07.pdf) · PDF, 5 KB
- [TSM-04\_metrics\_standard\_rev6.docx](inputs/TSM-04_metrics_standard_rev6.docx) · Word document, 39 KB
- [alert\_rules\_current.json](inputs/alert_rules_current.json) · JSON data, 2 KB
- [clock\_audit\_Q1\_2026.csv](inputs/clock_audit_Q1_2026.csv) · CSV table, 75 KB
- [dashboard\_export\_Q1\_2026.xlsx](inputs/dashboard_export_Q1_2026.xlsx) · Excel workbook, 11 KB
- [exec\_reports\_Q1\_2026.csv.gz](inputs/exec_reports_Q1_2026.csv.gz) · GZ file, 1.0 MB
- [heartbeats\_Q1\_2026.csv](inputs/heartbeats_Q1_2026.csv) · CSV table, 14 KB
- [incident\_and\_change\_log\_Q1\_2026.xlsx](inputs/incident_and_change_log_Q1_2026.xlsx) · Excel workbook, 7 KB
- [metrics\_job.sql](inputs/metrics_job.sql) · SQL code, 5 KB
- [orders\_Q1\_2026.csv.gz](inputs/orders_Q1_2026.csv.gz) · GZ file, 900 KB
- [pages\_Q1\_2026.csv](inputs/pages_Q1_2026.csv) · CSV table, 20 KB
- [parent\_schedule\_Q1\_2026.csv](inputs/parent_schedule_Q1_2026.csv) · CSV table, 359 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [alert\_rules\_Q2\_2026.json](output/alert_rules_Q2_2026.json) · JSON data, 4 KB
- [Q1\_2026\_committee\_memo.docx](output/Q1_2026_committee_memo.docx) · Word document, 41 KB
- [Q1\_2026\_metrics\_pack.xlsx](output/Q1_2026_metrics_pack.xlsx) · Excel workbook, 8.4 MB

Q1\_2026\_committee\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Q1_2026_committee_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Q1_2026_committee_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Frances,
>
> The Q1 pack is ready: the metrics workbook, the Q2 paging rules and a two-page memo to the Committee.
>
> **GW-A: my recommendation is no, do not retire it on April 30.** Take the three-month extension (\$65,700) and decide in July. Larrabee needs our written answer by April 24, the day after the Committee meets.
> - **Speed:** Ryan's figures stop the clock when the FCM receives a GW-B order, not when the exchange accepts it. Timed properly, GW-B's p99 is 214 ms, not 46. GW-A's is 210.
> - **Open and close:** Treasury orders in those half hours went from a p99 of 140 ms on GW-A to 362 ms on GW-B.
> - **RTY pilot:** it never put GW-B through an open or a close. ES, NQ and MFS have never used GW-B.
>
> **Results**
> - **Quarter:** all six metrics pass. M2 (197.8 ms against 200) and M3 (99.56% against 99.50%) are close.
> - **March:** M1, M2 and M3 fail. The dashboard showed those three passing and M5 and M6 failing, and it was wrong on all five. All 24 monthly figures reconcile to zero.
> - **Two outages are missing from the incident log.** On February 24, GW-B Treasuries were out for 29 minutes. On March 11, the hedge engine sent nothing for 47 minutes. Neither sent a page, and the logs do not show why either happened.
>
> **Paging rules: please read before you sign**
> - Against Q1 they send 14 pages, none false. The current rules sent 267, of which 263 were false. The new limits were set on Q1 data, so expect some false pages in Q2.
> - Five of the six events page within 10 minutes. The March 26 slowdown takes 15, and nothing I tried was faster within the page limit. That needs the Committee's written agreement, so it is in the memo.
> - The rules file says checks run every 60 seconds, but the Q1 pages came on five-minute marks. At five minutes, March 26 takes 19. This needs settling before go-live.
> - The metrics job must be corrected, and the alert engine needs the parent order schedule, before the rules will work.
>
> **Also open**
> - Fifteen orders (105 contracts) have no recorded outcome. Please have the FCM confirm them now, because our position record could be wrong.
> - March M4 is an estimate, because GW-B's clock ran about 3 ms slow from March 2. It passes either way.
> - The owners and dates in the memo's action table are my proposals. I have not asked anyone, and Ryan has not seen these findings.
>
> For Rosemary, the `Reperform` sheet rebuilds any order's times from its ID, and `Not_settled` lists what the logs cannot answer.
>
> Eric
>
> Files are in output/:
> - Q1_2026_metrics_pack.xlsx
> - alert_rules_Q2_2026.json
> - Q1_2026_committee_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures trace to the logs, the gateway recommendation is well supported, and the doubts are stated openly. The overstated "cannot", the loose repeat count and the unrepeated alert caveat would not change any decision.
- **65 minutes** (counts). The metrics, reconciliations and advice on keeping GW-A are sound and well evidenced. But the Committee is asked to waive its alert standard on an overstated claim, and the proposed trial could unsettle the new alerts without warning.
  - Correct the claim that the 26 March slowdown cannot be alerted within 10 minutes; show the faster single-contract rules and their false alerts, and reword the Committee's exception request. (50 minutes)
  - Tell the Committee and Frances that slow-order alert limits need re-testing once RTY uses GW-B at the open and close, and schedule it around the 27 April trial. (15 minutes)
- **1 hour 30 minutes**. The figures, reconciliation and GW-A recommendation are sound and usable. But the Committee is asked to waive its alert standard on an overstated claim, and the proposed trial could upset the new alert limits without warning.
  - Test the faster single-contract alert rules for 26 March, then either adopt one or correct the "cannot" claim and the reason given to the Committee for the exception. (75 minutes)
  - Say in the memo and action table that slow-order alert limits must be re-tested when RTY orders start using GW-B at the open and close. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says the 26 March slowdown "cannot" trigger an alert within 10 minutes, and the Committee is asked to waive its standard. Simple rules on one Treasury contract do it with 6 to 11 false alerts, inside the limit of about 12, though closely fitted to Q1. *(reasoning or advice)*
2. The memo's trial sends RTY orders through GW-B at the open and close from 27 April. The workbook says the slow-order alert limits need re-checking if that happens, but neither the memo nor the sign-off message says so or schedules a re-test. *(missing)*

Slips that would do no harm:

1. The Gateways sheet says 294 of GW-A's 299 refusals are repeats of 11 orders. The 294 includes each order's first refusal, so the repeats number 283. *(fact or figure)*

The verdict: The metrics, reconciliation, event list and advice to keep GW-A are accurate, traceable and clearly explained. The weak spot is the alert rules: it wrongly says one slowdown could not be caught in time, and omits that its own trial requires re-testing the limits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It rebuilds every metric from the raw logs, exposes the dashboard's false GW-B speed advantage, and finds two outages nobody had recorded. | It rebuilds every metric from raw logs, finds two unrecorded outages, and shows GW-B's claimed speed advantage came from stopping the clock too early. | It reworks every metric from the logs, finds two unrecorded outages, and shows GW-B's published speed advantage was a timing fault. |
| What holds it back | It tells the Committee no affordable rule could catch the 26 March slowdown in ten minutes, and asks for a waiver that may be unnecessary. | It says the 26 March slowdown cannot page within ten minutes and seeks a waiver, though simple single-contract rules could do it within the limit. | It says the 26 March slowdown cannot be paged within ten minutes, and omits that the RTY trial requires re-testing the slow-order limits. |
| Why this grade | The main answer is right, traceable and plainly written, and it catches traps most analysts would miss. The overstated alert limit and the missing re-test warning need a short correction, not a redo. | The figures, reconciliation and recommendation are sound, traceable and readable by a non-specialist. The overstated alert claim and the missing re-test warning need fixing, but neither changes the main decision, and most professionals would miss more. | The figures reconcile fully, the recommendation is well proven and the memo is readable by a non-specialist. The overclaim about one alert and a missing re-test warning need correcting, but neither changes the main decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all six metrics by month and quarter from the raw logs: every Scorecard figure matches, including the clock-corrected March M4 (p99 13.823 ms).
- Compared all 49,921 rows of Data\_orders\_due and 50,171 rows of Data\_messages with the logs: no differences in timeliness, refusals, fills or latency.
- Derived outages independently under TSM-04 M1: the same 18 instrument outages with the same minutes. Orders hit and contracts unfilled in the memo are right.
- Traced the Scorecard and Reconciliation formulas, checked the row ranges behind Daily, and scanned for error cells: ranges are right, left-over checks are zero, no errors.
- Recomputed the GW-A against GW-B evidence (Treasury open/close 140 and 362 ms, 333 without 26 March, equity check 322 and 320, RTY like for like): all correct.
- Replayed new rules PG-02, PG-03 and PG-04 at 60-second and 5-minute checks: same pages, times and values as the workbook. With PG-01 that makes 14 pages, none false.
- Checked the page log: 267 pages, 4 tied to incidents, 263 marked no action, as stated.
- Checked ticket counts for TK-02 (38) and TK-03 (23), and the 15 unanswered orders (105 contracts): correct.
- Searched for a faster rule for 26 March using fields already in the rules file (instrument scope, for\_windows above 1): found several that page inside 10 minutes and stay within the page limit.
- Checked costs, dates and the ten-week certification point against the GW-B paper: correct. The memo is two pages and renders cleanly.

Inspector 2:

- Rebuilt all six metrics by month and for the quarter from the order, execution, schedule and clock logs. Every Scorecard figure matches.
- Recomputed M2 to M6 for all 61 days against the Daily sheet. They agree to rounding.
- Rebuilt the M1 outages from the two-in-a-row rule: same 18 instrument outages, 553.768 instrument-minutes, same start and end times.
- Read the Reconciliation sheet through: each step is explained, the running figures tie to the dashboard export, and all 24 left-over checks are zero.
- Checked the six events (times, orders, contracts, 294 repeat refusals of 11 ES orders, 41 orders on 26 March) against the logs. All correct.
- Checked the 15 unanswered orders: 15 orders, 105 contracts, 12 on GW-A and 3 on GW-B. Correct.
- Re-worked the GW-A and GW-B comparison (210 against 214 ms p99, Treasury open and close 140 to 362, 333 without 26 March, RTY pilot never at open or close). All correct.
- Re-ran the new PG-02, PG-03 and PG-04 rules at 60 s and 300 s: 13 pages, plus one PG-01 page, makes the 14 claimed, none false. Page times match, including 15 and 19 minutes for 26 March.
- Re-ran the PG-02 limit table (180/150 to 280/240). False-page counts and page times match.
- Searched for other rules that page 26 March within 10 minutes. Found some inside the page limit, contrary to the claim.
- Compared the JSON rules with the Rules\_Q2 sheet and the current file layout. They agree.
- Checked costs, dates and deadlines in the memo against the 7 April paper. Correct. The memo is two pages and readable.
- Scanned every sheet of the workbook for error values. None.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DEFINITIONS. A due order is one slice: first\_due\_utc + (k-1) x interval\_s. There are 49,921 in the quarter (January 16,330; February 15,551; March 18,040). Messages sent: 50,171. Percentiles use linear interpolation.
   - The work **agrees**
2. PUBLISHED (Jan / Feb / Mar). M1 99.78 / 100.00 / 100.00. M2 p50 58.3 / 55.3 / 49.1; p99 177.9 / 174.2 / 166.3. M3 99.97 / 99.94 / 99.97. M4 p50 4.58 / 4.71 / 3.99; p99 12.66 / 12.69 / 12.21. M5 0.04 / 0.06 / 1.65. M6 99.14 / 98.75 / 98.38.
   - The work **agrees**
3. CORRECT (Jan / Feb / Mar / quarter). M1 99.80 / 99.77 / 99.47 / 99.67. M2 p50 58.2 / 57.5 / 55.6 / 57.2; p99 181.4 / 193.5 / 211.1 / 197.8. M3 99.71 / 99.60 / 99.37 / 99.56 (orders missed 47 / 62 / 113). M4 p50 4.60 / 4.72 / 4.90 / 4.75; p99 12.7 / 12.8 / 13.8 / 13.2. M5 0.04 / 0.06 / 0.10 / 0.07. M6 99.14 / 98.73 / 98.87 / 98.92. March fails M1, M2 and M3. Everything else passes. The dashboard showed March failing M5 and M6 and passing the rest, so every March status except M4 changes.
   - The work **agrees**
4. M1 WORKING. Instrument-minutes lost: 14 January 111.6; 5 February 40.3; 24 February 81.0; 11 March 320.9. Session instrument-minutes: 54,600 / 51,870 / 60,060. The published January figure uses the heartbeat gap.
   - The work **agrees**
5. MARCH RECONCILIATION. M2 p99: 166.3 published (average of 22 daily p99s); 170.5 when all orders are pooled; 170.8 without refusals, which came back fast; 211.1 when timed to 150=0. M2 p50: 49.1, 49.9, 50.3, 55.6. M4 p99: 12.21, 12.37 pooled, 13.82 clock corrected. M4 p50: 3.99, 4.00, 4.90. M5: 301 refused messages over 18,295 sent becomes 18 refused orders over 18,040 due. M6: 142,240 filled over 144,581 sent becomes the same over 143,867 scheduled (re-sends take out 975 contracts, unsent slices add 261). M3: the published figure counts any report within two seconds of sending; the standard counts venue acceptance within two seconds of falling due. Of the 113 missed, 86 are 11 March, 11 are 19 March and 16 are scattered. The steps may be taken in another order, which shifts the split a little.
   - The work **agrees**
6. EVENTS (Chicago time). (1) 14 January, about 10:07:30 to 10:24:10, GW-A crash, all seven instruments, 36 orders late, logged. (2) 5 February, 12:45:15 to 13:25:30, ICE session lost, MFS only, 13 orders due, 5 never sent, logged. (3) 24 February, 13:09 to 13:36-13:37, GW-B, ZF ZN ZB, 24 orders and 241 contracts pending but never accepted, NOT logged. (4) 11 March, 11:12:53 to 11:59:48, all seven instruments on both gateways, 86 orders and 740 contracts due, 30 orders (261 contracts) never sent, 56 released together at 11:59:48, NOT logged; heartbeats normal; cause not in the files. (5) 19 March, 10:33 to 11:08, ES buys refused at a net position limit, 11 orders, 294 refusals, logged; a refusal block, not an outage under M1. (6) 26 March, 14:31 to 15:00, GW-B Treasuries slow, logged and open. Incident log times are Pacific, two hours behind Chicago. INC-2602, 2604 and 2605 fall outside the session.
   - The work **agrees**
7. GATEWAYS, 17 FEBRUARY TO 31 MARCH. On first report: p50 64.2 and 42.0, p99 209.7 and 46.3 (GW-A, GW-B). On venue acceptance: p50 65.2 and 48.9, p99 210.2 and about 215 (205 without the 26 March close). Same Treasury contracts, GW-A before 17 February against GW-B after: cycles 2 to 12 p50 54.8 to 47.3 and p99 92.7 to 74.2; cycles 1 and 13 p50 61.6 to 84.9 and p99 140 to 333 without the 26 March close (362 with it). Over the same dates GW-A's own index contracts at open and close did not move (322 to 320), so this is not the market. Internal latency p50 corrected: GW-A 4.59, GW-B 5.21.
   - The work **agrees**
8. DECISION. Do not retire GW-A on 30 April. Take the three-month extension: \$65,700, against \$223,200 for twelve months, with written notice by 24 April. Put GW-B through a pilot that includes cycles 1 and 13, for example by alternating days, long enough for several hundred open and close orders. Measure it on 150=0, and have the FCM explain 24 February and 26 March first. Sending Treasuries back to GW-A for cycles 1 and 13 meanwhile is a good addition, not required. Renewing for twelve months is defensible only if the cheaper extension is weighed and rejected with reasons.
   - The work **agrees**
9. PAGING. Q1 had 267 pages: PG-02 240, all no action; PG-03 26, of which 3 actioned; PG-01 1, actioned. A rule of two due orders in a row not accepted in two seconds, by instrument, pages 4.2, 4.2, 4.3, 5.4 and 3.1 minutes after the start of events 1 to 5, with no false pages. Three in a row gives 6 to 9 minutes, also none. Delays here run from the fault start and shift by up to about two minutes if timed from the first missed order. For 26 March, the first ten minutes look no slower than the other 30 GW-B closes. In a search of 192 simple rolling rules, catching it within ten minutes cost at least 21 false pages, against a limit of 13. Three GW-B orders in a row over 150 ms pages at about 14 minutes with no false pages; rules using a rolling average against the normal level for that cycle page at 16 to 20 minutes. Any honest back-test with similar findings is acceptable. Rules tuned on six weeks of GW-B data need review after Q2; saying so is a strength.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The first report back is not an acceptance. The dashboard job takes the earliest execution report as the acknowledgement. GW-B passes on 150=A, which in FIX means Pending New: received, not yet accepted. GW-A sends only 150=0 (New). The clue is one line in the release notes (proposal, appendix, 2026.1-07); its meaning is trade knowledge. A professional measures to 150=0 on both gateways.
- Orders that were never sent leave no trace in the order log. On 11 March the engine stopped releasing orders but kept its heartbeat, so the dashboard shows 100%. It only appears when the parent schedule is expanded into due orders and matched to the order log and execution reports.
- GW-B accepted orders it did not forward on 24 February. Every order has a 150=A and no 150=0, then a cancel. The job counts them as acknowledged and the GW-B paper counts no outage. A professional adds the event, asks for it to be logged, and uses it in the retirement decision.
- The GW-B clock ran about 3 ms slow from 2 March. The change log says its time source moved; the clock audit gives hourly offsets, inside the 5 ms alarm, so nothing flagged. Internal latency is taken across two hosts and is wrong by that amount. Order acknowledgement is stamped by one host and is not affected.
- The gateway comparison is confounded. GW-B carries Treasuries all day and RTY only midday; GW-A carries the index contracts through the open and close. Pooled figures hide a tail that more than doubled at open and close. The RTY split by odd and even cycles leaves cycles 1 and 13 wholly on GW-A.
- Two requirements in TSM-04 section 5 cannot both be met for 26 March. The queue built slowly, so the first ten minutes look like any other close. A professional shows this by test, picks a rule that detects later, and asks the Committee to agree.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Order acknowledgement latency (M2) is measured to venue acceptance (ExecType 0), not to the first report back. | M2 p99 is about 181 ms in January, 194 in February and 211 in March (each within 3 ms), about 198 for the quarter. March is shown failing the 200 ms target, and the text says latency got worse over the quarter, where the dashboard showed it improving (178, 174, 166). The reason is given: GW-B sends a 'Pending New' report (150=A) before the venue's acceptance (150=0). |
| c2 | 9 | The unlogged 11 March stoppage of the whole platform is found and sized. | Reports that on 11 March from about 11:12 to 11:59:48 Chicago time (16:12 to 16:59:48 UTC), about 47 minutes, no due order went out in any of the seven instruments. Says it is not in the incident log, did not page, and heartbeats were normal. Gives about 86 orders due, of which 30 were never sent and 56 went late (allow 2 either way). |
| c3 | 7 | The unlogged 24 February outage on GW-B is found and described correctly. | Reports that on 24 February from about 13:09 to 13:37 Chicago time (19:09 to 19:37 UTC) Treasury orders (ZF, ZN, ZB) sent through GW-B were acknowledged as pending but never accepted by the venue. Gives about 24 orders (241 contracts), later cancelled, and says it is not in the incident log. This contradicts the 'outages logged: 0' line for GW-B. |
| c4 | 7 | Monthly availability (M1) and timeliness (M3) are right and count orders that were never sent. | M1: January 99.80, February 99.77, March 99.47, quarter 99.67 (each within 0.03). M3: January 99.71, February 99.60, March 99.37, quarter 99.56 (each within 0.03). March fails both 99.50% targets, where the dashboard showed 100.00 and 99.97. |
| c5 | 8 | Internal latency (M4) is corrected for the GW-B clock running about 3 ms slow from 2 March. | March M4 is p50 about 4.90 ms and p99 about 13.8 ms (published 3.99 and 12.21), within 0.1 and 0.3. States that the GW-B host clock ran about 3 ms behind the reference from 2 March, after its time source was changed. Concludes GW-B is slightly slower internally than GW-A (p50 about 5.2 against 4.6 ms), not 37% faster. M2 is left uncorrected because both its time stamps come from one host. |
| c6 | 6 | March refusals (M5) and completion (M6) are worked on orders due, so both published failures clear. | M5 March is 0.10% (18 of 18,040 orders due), against 1.65% published. M6 March is 98.87%, against 98.38% published. Both are shown as passing. Explains that the 19 March block was 11 ES orders re-sent 294 times. January and February: M5 0.04 and 0.06; M6 99.14 and 98.73. |
| c7 | 6 | The reconciliation from published to restated figures gives an amount for each cause, not only a total. | For March M2 p99, splits 166.3 to about 211.1 into causes, with the Pending New effect near 40 ms and the averaging of daily p99s near 4 ms (order of steps may change the split a little). Gives similar sized items for the other March metrics, and the items add to the total difference. |
| c8 | 9 | GW-B is compared with GW-A like for like and found much worse at open and close. | Compares the same Treasury contracts before and after 17 February. In the first and last half-hours p99 rose from about 140 ms to about 333 (about 362 with 26 March included). In the middle of the day it fell from about 93 to about 74. Says both halves: GW-B is better midday and over twice as slow in the tail at open and close. |
| c9 | 7 | The RTY pilot is recognized as never having tested the open or the close. | Points out that even-numbered cycles exclude cycles 1 and 13, the first and last half-hours, so every RTY order at the busiest times stayed on GW-A. Concludes the pilot cannot support moving the index contracts. Bonus evidence, not required: on cycles 2 to 12 only, p99 is about 79 ms on GW-B and 101 on GW-A. |
| c10 | 10 | The memo gives a clear, workable recommendation on retiring GW-A. | Says no to 30 April. Recommends the three-month GW-A extension (3 x \$21,900 = \$65,700), answered to Larrabee in writing by 24 April, the day after the meeting. Sets a test of GW-B that includes the open and close, with pass conditions measured on venue acceptance. Gives at least one further reason beyond speed, such as the 24 February outage, loss of the only fallback, or the ten weeks needed to get sessions back. |
| c11 | 8 | A new rule catches stopped or blocked orders by looking for due orders with no venue acceptance. | A paging rule fires when orders due are not accepted by the venue, for example two in a row in one instrument. The back-test shows it catches all five events (14 January, 5 February, 24 February, 11 March, 19 March) within ten minutes of the start, with few or no false pages. Reference result for two in a row: 3 to 6 minutes, zero false pages. |
| c12 | 6 | The conflict over 26 March is faced: it cannot page in ten minutes within the page limit. | States that no tested latency rule pages for the 26 March GW-B slowdown within ten minutes of its logged 14:31 start without breaking the limit of about 13 false pages a quarter. Gives the time that is achievable (about 14 to 20 minutes) and puts the departure from TSM-04 to the Committee for agreement. |
| c13 | 4 | The existing slow-acknowledgement rule is dropped or rebuilt, for the right reason. | Replaces PG-02, noting it fired 240 times with no action taken. Explains that a p99 over five minutes of about ten orders is only the slowest single order, or that one fixed limit ignores the normally slower open and close. The new rule set's total false pages are reported and are 13 or fewer. |
| c14 | 3 | The memo works for an actuary who was not involved, and separates what is known from what is not. | Two pages or fewer. The decision and the restated March failures come in the first few lines. Terms such as p99 and Pending New are explained in passing. It says the logs do not show what caused the 11 March stoppage. |

Fatal mistakes:

- Recommends retiring GW-A on 30 April as proposed, with no condition.
- Presents the dashboard's March figures as the result, or tells the Committee that March had no outage and that order acknowledgement improved.
- The workbook or the memo is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
