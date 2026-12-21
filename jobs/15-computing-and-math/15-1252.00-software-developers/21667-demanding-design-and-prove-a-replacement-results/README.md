# Design and prove a replacement results dispatcher

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › demanding assignment for O\*NET task 21667

> **O\*NET task:** Design, develop and modify software systems, using scientific analysis and mathematical models to predict and measure outcomes and consequences of design.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and build software that sends lab results to clients, predict and measure its effect against two alternatives, and advise a change board on go-live. |
|:---|:---|
| Employer (invented) | Balcones Reference Laboratories, Austin, TX |
| To hand over | Zip of Python code with tests, CSV of results, and Word design note of up to four pages |
| Time a person needs from scratch | **45 hours** (three estimates: 45, 45, 46) |
| Left for a person after the AI | **4 hours 5 minutes**, so 90.9% of a person's time is saved (three judges: 3 hours 40 minutes, 4 hours 5 minutes, 4 hours 40 minutes) |
| Judges from other companies say | Muse Ember: 4 hours 10 minutes; DeepSeek V4.1 Flash: 5 hours |
| Mistakes that matter | **6** |
| The AI worked for | 5 hours 22 minutes, in 5 goes: the first 4 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Victoria Diaz, Manager, Integration Engineering  
> **To:** Caleb Berry  
> **Date:** Thursday, May 14, 2026, 11:22 AM  
> **Subject:** resultpump replacement, need it for Tuesday's board
>
> Caleb,
>
> Between meetings so this is quick. Monday's backlog has gone all the way up to Teresa. I want to replace the resultpump dispatcher, not patch it again, and I want you to design and build it.
>
> George says set workers to 32 and we're done. Maybe he's right. I need numbers on his option and on yours, worked out on paper first and then measured by replaying real traffic. I don't want to learn the answer in production. Please show me where the prediction and the measurement disagreed.
>
> Run both May 4 and May 11, as they happened, and again with the June 1 load on top, when the three groups go live on HCHE. Compare three setups: 16 workers as today, 32 workers, and your design.
>
> What I need by noon Monday:
>
> 1. **resultpump4.zip**: the new dispatcher, your replay and model code, and tests. It has to run against the same queue tables as the current one and follow RI-114. Include a short README so Carl can run it and repeat your numbers.
> 2. **results.csv**: one row per day, load (today or June), setup, endpoint and priority, with message count, percent inside the standard, p95 and longest wait in seconds.
> 3. **design_note.docx**: four pages at most, for the Change Advisory Board. Teresa chairs and she isn't a programmer. How the new one works, what you predicted, what you measured, what could go wrong, how we back out, and a straight recommendation on what we do on May 30 and June 1. If something needs a decision from her or from Patricia, say so at the top.
>
> Everything I have is in the folder: current code and ini, the two Monday logs, RI-114, the endpoint registry, George's email and test, HCHE's guide, Patricia's cutover plan and this month's tickets.
>
> I'm in budget reviews until Monday, so make your own assumptions where you have to and write them down.
>
> Thanks, sorry for the rush
>
> Victoria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HCHE\_connectivity\_guide\_v3.2.pdf](inputs/HCHE_connectivity_guide_v3.2.pdf) · PDF, 5 KB
- [RE\_morning\_backlog\_workers.eml](inputs/RE_morning_backlog_workers.eml) · email, 1 KB
- [RI-114\_outbound\_results\_interface\_rev6.docx](inputs/RI-114_outbound_results_interface_rev6.docx) · Word document, 39 KB
- [client\_tickets\_may.csv](inputs/client_tickets_may.csv) · CSV table, 3 KB
- [endpoint\_registry.xlsx](inputs/endpoint_registry.xlsx) · Excel workbook, 13 KB
- [june\_cutover\_plan.xlsx](inputs/june_cutover_plan.xlsx) · Excel workbook, 7 KB
- [loadtest\_2026-05-09.csv](inputs/loadtest_2026-05-09.csv) · CSV table, 1 KB
- [outbound\_2026-05-04.csv](inputs/outbound_2026-05-04.csv) · CSV table, 1.6 MB
- [outbound\_2026-05-11.csv](inputs/outbound_2026-05-11.csv) · CSV table, 1.6 MB
- [resultpump.ini](inputs/resultpump.ini) · INI file, 1 KB
- [resultpump.py](inputs/resultpump.py) · Python code, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [design\_note.docx](output/design_note.docx) · Word document, 144 KB
- [resultpump4.zip](output/resultpump4.zip) · ZIP archive, 159 KB
- [results.csv](output/results.csv) · CSV table, 106 KB

design\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Victoria,
>
> The new dispatcher, the results file and the board note (three pages) are ready. George's 32 workers does not fix the backlog.
>
> **Needs doing today:** HCHE takes 15 business days to add connections. A CR-7 form received by 14:00 on Monday, May 18 gives us more on June 9. No date we can still make gets them by June 1. Ask for three and we open two. I have not sent it.
>
> STAT results on time, all clients (standard is 95% within 15 minutes):
>
> | Traffic | 16 workers | 32 workers | New design |
> |---|---|---|---|
> | May 4 | 85% | 87% | 100% |
> | May 11 | 72% | 75% | 99% |
> | May 4 + June | 41% | 40% | 100% |
> | May 11 + June | 29% | 29% | 99% |
>
> - **Why 32 fails:** HCHE takes one result at a time, about 6.5 seconds each, and the workers all end up waiting for it. On these two Mondays, 32 workers also doubled the number of charts left showing an older result.
> - **The new design has one limit in June:** with all three groups on HCHE's one connection, about 40% of HCHE's routine results miss the hour.
>
> **What I recommend**
> - **May 30:** install the new dispatcher.
> - **June 1:** move only Bastrop. It stays inside the standard, but narrowly: the longest routine wait was 53 minutes against 60. If HCHE ran 10% slower, it would miss.
> - **June 15:** move Slaughter Lane and San Marcos. Patricia has to agree to that.
>
> **Prediction against measurement:** 98% of the lines in `results.csv` came within one point. The note lists where they disagreed, mainly Onion Creek's outage and the clients that refuse results.
>
> **What you should know before Tuesday**
> - **SQL Server is untested.** I had none here, so the new dispatcher has only run on SQLite. The note asks Teresa to approve on condition that a rehearsal on T1 passes by May 28, and says you will report the result to her.
> - **The replay ran on a simulated clock.** I checked it against real network connections for the worst hours of May 11, and it agreed.
> - **Some patient results need checking now.** On those two Mondays clients refused 40 results that our log calls delivered, including two critical finals: 26124-06320 (Kyle Crossing) and 26131-07647 (Pecan Springs). Another 32 HCHE charts got an older result after a newer one. They are all in `results_to_check.csv` in the zip.
>
> My assumptions, the steps for Carl, and the cause of each ticket this month are in the README.
>
> Files are in output/:
> - resultpump4.zip
> - results.csv
> - design_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 hours 5 minutes | 6 | 0 |
| Without it | 2 hours 25 minutes | 7 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The program, measurements and recommendation hold up. But the note tells the board that results resume by themselves after a line failure, which is untrue, and the back-out steps could put duplicate results in patient charts.
  - Correct the note on broken client lines: waiting results go to staff and stay unsent until released. Fix the Onion Creek explanation and warn about short exchange drops on June 1. (35 minutes)
  - Add a back-out step, in the instructions and the note, to find and hold results sent without a reply, so the old program cannot file them twice. (25 minutes)
  - State beside Table 1 that the 9-minute longest urgent wait on May 11 leaves out 15 urgent results that were never delivered. (10 minutes)
- **2 hours 25 minutes** (counts). The design, measurements and recommendation are sound and the tests pass. But the board would be misled about what happens when a client's line drops, and two restart situations could put duplicate or outdated results in patient charts.
  - Correct the note on line outages: results nearing their limit are pulled for staff and not sent automatically, which caused Onion Creek's missed critical; warn about the 84-result pile-up on June 1. (50 minutes)
  - Fix the back-out steps, in the instructions and the note, so results sent without a reply are found and held before the old program restarts and files them twice. (35 minutes)
  - Fix the program so an older result released by staff while it is stopped cannot overwrite a newer one after restart, and add a test. (50 minutes)
  - State beside Table 1 that the 9-minute longest urgent wait on May 11 leaves out 15 urgent results that were never delivered. (10 minutes)
- **4 hours**. The design, measurements and recommendation hold up and the tests pass. But the note misdescribes what happens when a client's line drops, and a brief drop on June 1 could strand dozens of patient results until staff act.
  - Change the program so results set aside while a client's line is down go out automatically when it returns, then retest and rerun the affected figures. (2 hours 30 minutes)
  - Correct the board note on line outages: what really happens to waiting results, why Onion Creek's critical result was missed, and that the 9-minute longest wait excludes undelivered results. (35 minutes)
  - Fix the restart gap that lets an older result, released by staff while the program is stopped, overwrite a newer one; add a test. (35 minutes)
  - Add a back-out step to find and hold results already sent without a reply, so the old program does not file them twice. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note says results wait when a client's line is down and go when it returns. The program instead pulls waiting results out part-way through their time limit and never sends them unless staff release them, along with every later result for that order. *(does not work)*
2. The note blames the missed critical result at Onion Creek on a 42-minute line outage. The line came back while that result still had over three minutes left; the program's own parking rule stopped it being sent. *(reasoning or advice)*
3. Table 1 gives the new design's longest urgent wait on May 11 as 9 minutes. That leaves out 13 STAT and 2 critical results never delivered, and the note does not say so there. The board would read it as a worst case. *(fact or figure)*
4. The back-out steps can file a result twice. A result sent without a reply looks like an ordinary waiting one after a clean stop, so the old program sends it again under a new ID. The steps should find and hold these first. *(does not work)*
5. If staff release a held older result while the dispatcher is stopped, it is sent after restart and lands on top of the newer one. The note promises a preliminary can no longer land on top of a final. *(does not work)*
6. Under the June 1 plan, a two-minute drop in the exchange's line at the morning peak leaves 84 routine results unsent and in the staff error queue, though all would have arrived on time. The note does not warn of this. *(missing)*
7. The note says Onion Creek's STAT shortfall came from results about to run late. Five of the eight were held only because an earlier result for the same order was held, three of them released after the line recovered. *(reasoning or advice)*

Slips that would do no harm:

1. Several Table 1 percentages are 0.1 too high because rounded figures were rounded again. For example, May 11 routine with 16 workers is 99.7, not 99.8. *(fact or figure)*
2. The note says 32 exchange charts received an older result after a newer one. The two logs show 36; the 32 are only those where the older result was left as the last one filed. *(fact or figure)*

The verdict: The diagnosis, the replayed figures and the advice to move only Bastrop on June 1 hold up well. But the new program leaves some urgent results unsent after a line outage, the note tells the board otherwise, and the restart and back-out steps have gaps.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the real bottleneck, one slow exchange connection, proves 32 workers will not fix it, and gives a workable dated rollout plan. | It finds the real bottleneck, builds a working dispatcher, proves it with a repeatable replay, and gives the board a sound staged go-live plan. | It shows that one slow client causes the backlog, proves extra workers won't help, and gives the board a dated, staged plan. |
| What holds it back | The note misdescribes what happens when a client's line drops: the program parks waiting results for staff, and the worst-case figure omits undelivered urgent ones. | The note misdescribes what happens when a client's line drops, hiding undelivered urgent results, and the back-out steps can file a result twice. | The note misdescribes what happens when a client's line drops, hiding that the program itself holds back urgent results until staff release them. |
| Why this grade | The dispatcher's tests pass, the measurements are thorough and the board gets a clear, sound decision. Its line-outage handling is misreported and needs correcting before installation, but most professionals would deliver less and miss more. | The program runs, its tests pass, and the new-design replay I ran gave the note's figures. The advice on 32 workers and June 1 is right. Line-outage and back-out wording needs correcting, but most professionals would deliver less. | It finds the true cause, builds and tests a fix, and gives a clear plan conditional on a rehearsal. Line-outage handling and back-out steps need correcting, but most professionals would deliver less with similar slips. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 40 minutes**. The design, figures and recommendation are sound and well tested. But after a line outage, urgent results stay unsent until staff release them, and the board note says otherwise. The board should not approve it on that basis.
  - Change the program so results flagged to the desk during a line outage still go out automatically, in order, when the line returns, and test this with short drops at HCHE. (2 hours)
  - Rerun the May 11 and June replays, then correct the results file, the board note's tables and its account of outages and the missed critical result at Onion Creek. (60 minutes)
  - Add a step to the back-out instructions, in README and board note, to find and hold results sent without a reply before restarting the old program, and test it. (30 minutes)
  - Rewrite the README's desk instructions so a phoned or faxed result is still delivered electronically, as the lab's own standard requires. (10 minutes)
- **4 hours 5 minutes** (counts). The design, measurements and recommendation are sound. But the board would be told that results go out when a line returns, when urgent ones stay stuck until staff act, and the way back could file results twice.
  - Change the program so results set aside during a line outage go out automatically when the line returns, then add tests, rerun the replays and refresh the results files. (2 hours 30 minutes)
  - Correct the board note on line outages: what really happens to waiting results, why Onion Creek's critical result was missed, and how many urgent results never arrived. (35 minutes)
  - Add a step to the way back that finds and holds results already sent without a reply, so the old program cannot file them twice, and test it. (35 minutes)
  - Warn the board that a few minutes' line drop at the shared exchange on a June morning can make over 100 routine results late, and say who handles them. (20 minutes)
  - Correct the desk instructions so a phone call or fax never replaces electronic delivery of a result held up by a dead line. (5 minutes)
- **4 hours 40 minutes**. The design, measurements and recommendation are sound and the tests pass. But urgent results can stay unsent after a line recovers, the board note says otherwise, and the back-out steps could file results twice.
  - Change the program so results held during a client's line outage still alert staff but go automatically when the line returns, and test this, including a short drop at HCHE. (2 hours 30 minutes)
  - Rerun the May 11 and June replays with the changed program, then update the results file and the note's tables, longest waits and prediction comparison. (60 minutes)
  - Correct the board note's account of line outages and the missed Onion Creek critical result, and state plainly any urgent results still undelivered. (25 minutes)
  - Add a step to the back-out instructions that finds and holds results already sent without a reply, so the old program cannot file them twice; test it and amend the note. (35 minutes)
  - Rewrite the README's instructions for desk staff so a phone call or fax never replaces electronic delivery of a result held by a dead line. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The board note says results wait when a client's line is down and go when it returns. In fact urgent ones are pulled out after 5 or 10 minutes and never sent unless staff release them. On May 11, ten Onion Creek results stayed undelivered. *(fact or figure)*
2. The note blames a missed critical result at Onion Creek on the 42-minute line outage. The new program's own 5-minute rule caused it: left in the queue, the result would have arrived in about 6.5 minutes, inside the 10-minute standard. *(reasoning or advice)*
3. The way back to the old program is called safe, but a result sent without a reply and waiting to retry would be sent again under a new ID. The client could file it twice. The steps should find and hold these first. *(does not work)*
4. On the recommended June 1 set-up, a four-minute line drop at HCHE, the shared exchange, during the morning peak pushes over 100 late routine results into the manual error queue. They are not sent when the line returns, and the note never warns of this. *(does not work)*
5. The results table gives 9 minutes as the new design's longest urgent wait on May 11. That leaves out nine critical and STAT results at Onion Creek that were never delivered, and the board note does not say so. *(fact or figure)*
6. The README tells desk staff to phone or fax a result held by a dead line and release it only if the client wants it electronically. The lab's own standard says a phone call does not replace electronic delivery. *(reasoning or advice)*

The verdict: The analysis is strong: it shows why 32 workers fails, its figures can be repeated, and the June plan is sound. But the board note misdescribes what happens when a client's line drops, hides undelivered urgent results, and gives back-out steps that could file results twice.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the real bottleneck, proves by replay that 32 workers fails, and gives a phased June plan built around HCHE's connection lead time. | It proves with a replay matching the real logs that 32 workers will not help, and gives a dated, workable June plan. | It finds the true bottleneck, proves by replay that 32 workers fails, and gives a dated, staged plan the board can act on. |
| What holds it back | Urgent results held during a line outage never send unless staff release them, and the board note says they go when the line returns. | The board note says results wait out a line failure and then go, but urgent ones are pulled and stay unsent until staff act. | When a client's line drops, urgent results are pulled out and not sent automatically, while the board note says they go when the line returns. |
| Why this grade | The dispatcher runs, its tests pass and a replay I repeated worked. The numbers settle George's question and the board gets clear decisions. The outage rule and rollback steps need correcting, but the planned rehearsal leaves time. | It delivers a working dispatcher, repeatable numbers and a clear board recommendation, and admits it is untested on the production database. The line-failure rule and rollback steps need correcting before launch, but most professionals would deliver less. | The program runs, its tests pass, and predictions are honestly compared with measurements. The recommendation is sound and openly conditional on a rehearsal. The line-outage rule and its description need fixing first, but most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-read both logs independently: message counts, 796 HCHE results released 08:00-09:00, 98% of worker time on HCHE, 40 refused results, 17+15 HCHE charts ending on an older result, and STAT on time of 85.2% / 71.6% all match the note
- Re-ran model.py: output is byte-identical to the shipped predictions (hashes match)
- Re-ran 9 of the 12 main replays: every row of results.csv for those runs reproduced exactly
- Recomputed Table 1 from results.csv (percentages, longest waits, clients missing a standard, 98% of 1,764 lines within one point): correct
- Checked CR-7 dates with Memorial Day: May 18 gives June 9, and May 21 is safely in time for June 15. Correct
- Ran the test suite: 24 tests, all pass, one skipped because INPUTS was not set
- Replayed Onion Creek on May 11 with the desk-parking rule on and off: with it on, 10 results are never sent, including a critical; with it off, that critical arrives in 387 s
- Replayed the recommended June 1 set-up (Bastrop only) with a 4-minute HCHE line drop at 10:30: 104 routine results end in the error queue and stay there
- Tested rollback with a result awaiting retry: clean stop, --inflight reports 0 claimed, 3.4.2 started, and the result was filed twice
- Looked at all three page images of the note: readable, no overlaps, within the four-page limit

Inspector 2:

- Ran the package's 24 tests: all pass, including kill/restart and roll back to 3.4.2.
- Re-ran model.py: predictions.csv and predictions\_extra.csv reproduced byte for byte, and the SHA-256 values match.
- Re-ran 6 of the 12 main replays (May 4 at 16, 32 and new; May 11 at 16 and new; May 4 + June at 16): every endpoint/priority row matches results.csv.
- results.csv has 1,764 unique rows. Recomputing Table 1 from it gives the note's measured percentages, longest waits and clients-missing counts.
- 98.3% of the 1,764 lines are within one point of the prediction, as claimed.
- Recomputed from the raw logs, all agreeing with the note: 796 HCHE messages 08:00-09:00, 6.49 s mean reply, 98% of worker time on HCHE, 40 refused results (two critical finals), 32 HCHE charts with an older result last, and the order counts for Slaughter Lane and San Marcos.
- Registry against policy.csv: connections and duplicate checks match for all 64 endpoints (33 recognize repeats, 31 do not).
- CR-7 dates checked with Memorial Day: May 18 gives June 9, and May 21 is the last day that is ready before June 15. Both correct.
- Ticket causes checked in the logs for the accessions named in the tickets: they agree.
- Looked at all three page images: within the four-page limit, readable, no overlaps.
- Replayed a line outage through the new dispatcher and traced the Onion Creek results still undelivered at midnight: found the faults listed.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): 4 hours 10 minutes**. Core per-client design and replay are sound, but line-down parking, rollback duplicates and June 1 outage risk could cause undelivered or double-filed results, so they must be fixed before the board approves installation.
  - Stop parking never-sent results during a line outage; keep them queued to send on return, alert the desk only, and update settings, replay overrides, and tests. (75 minutes)
  - Rerun the affected days and setups, regenerate results.csv, and rewrite the board note's Onion Creek cause, undelivered counts, and longest-wait figures to include never-delivered results. (60 minutes)
  - Test a four-minute HCHE outage at the June 1 morning peak for Bastrop only and warn the board of the resulting late routine results and any desk workload. (40 minutes)
  - Before rollback, park every result sent without a reply, including retry-waiting queue rows, so the old dispatcher cannot use a new ID, and document and test this. (60 minutes)
  - Fix the desk instructions in the README and board note so phoning is only an alert and electronic delivery still occurs when the line returns, per RI-114. (15 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 5 hours**. The core design and replay are credible, but as delivered it can leave urgent results undelivered when a line drops and can file results twice on rollback; the note also misstates this. Fix these first.
  - Change the dispatcher so results on a dead line are not parked and forgotten; keep them visible at risk and send them when the line returns; add tests and rerun the 12 scenarios and results. (2 hours 30 minutes)
  - Before rollback, find and park every result already sent without a reply (state RETRY) so 3.4.2 cannot resend it under a new control ID; update the steps and add a test. (45 minutes)
  - Correct the board note's line-down text and cover message: the 5-minute rule, not the 42-minute outage, caused the missed Onion Creek critical; left queued it would have arrived in 6.5 minutes. (20 minutes)
  - Fix Table 1, its footnote and the results summary: nine critical/STAT and one routine Onion Creek result were never delivered, so the longest urgent wait cannot be 9 minutes. (25 minutes)
  - Add the four-minute HCHE line drop at the June 1 morning peak to the note's risk section, quantify the over-100 routine results affected, and rerun that case. (50 minutes)
  - Correct the README's dead-line instruction: phoning or faxing does not replace electronic delivery; release the result so it is also sent electronically when the line returns. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WAITS ARE SECONDS FROM verified\_at TO ACCEPTANCE. Refused (AE/AR) and parked messages count as misses. An answer that counts refusals as delivered will show one fewer critical miss per day; accept it in c1 and c2. VOLUMES. May 4: 14,589 messages, 5,701 to HCHE. May 11: 14,196 messages, 5,548 to HCHE. HCHE mean reply 6.49 s, so capacity is about 555 an hour. HCHE arrivals in the busiest hour: 796 (08:00, May 4, load 1.43) and 716 (07:00, May 11, load 1.29). HCHE messages per accession about 1.5 (1.50 and 1.47). AS LOGGED, 16 WORKERS. May 4: HCHE p95 1,441, others 1,333; criticals over 10 min 22 of 84; STAT over 15 min 128 of 866. May 11: HCHE 3,192, others 3,096; criticals 31 of 103; STAT 267 of 939. The dashboard's 128 s and 131 s start at claimed\_at and so leave out nearly all the wait. A correct simulation gives the same values within about 1%. 32 WORKERS. May 4: others p95 about 1,227, criticals missed 21, STAT missed 114 to 119. May 11: others about 2,338, criticals 30, STAT 233. Wrong-order pairs rise to about 37 to 48 and 38 to 40. Rule of thumb: other clients wait about HCHE's wait minus workers x 6.49 s. May 11 gains more because Onion Creek's outage takes longer to fill 32 workers. With June load and 32 workers, others' p95 is about 5,600 to 5,900 s and nearly every client fails. NEW DESIGN, TODAY'S LOAD, ONE HCHE CONNECTION, PRIORITY WITH ACCESSION ORDER KEPT. Others p95 about 3 s (May 4) and 2 s (May 11). HCHE p95 about 1,509 and 1,260. Criticals missed: 1 each day, both refused by the client. STAT missed: 0 and 8 (4 refused at EP-044, 4 at EP-022 during its outage). Without priority, 8 criticals a day miss. On one connection the time at which HCHE's backlog clears cannot be changed by any dispatcher; only the order within it can. JUNE LOAD. All three groups on one connection: 8,230 to 8,250 HCHE messages (May 4 base) and 7,885 to 7,930 (May 11 base); p95 about 5,800 to 6,400 s; 62 to 68% inside 60 min; results over 30 minutes late until about 15:00 to 16:30. Smoother assumptions for Bastrop's arrivals give p95 near 5,500 s; accept 4,800 to 6,600. Criticals still meet 10 min with priority. The two existing groups without Bastrop: p95 4,120 to 4,620 s, 83 to 86% inside, fails. Bastrop alone: about 6,360 to 6,550 messages, p95 2,100 to 3,160 s, all inside 60 min. Any one group alone meets 95%; any two fail. Bastrop must be the one because it has no other route after May 31. MORE CONNECTIONS, ALL THREE GROUPS. 2: p95 about 220 to 280 s. 3: about 145 to 190 s. 4: about 380 s. Four still meets the standard but is the worst of the three. Two leaves little spare capacity at a June peak hour of about 960 to 1,055, so a good answer mentions headroom or asks for three. Throughput per hour is 240 x 3,600 / elapsed: 556, 1,019, 1,108, 940. LEAD TIME. 15 business days, day of receipt not counted, May 25 is Memorial Day. Received May 14 by 14:00: June 5. May 15: June 8. May 18: June 9. May 19: June 10. A sensible plan moves the two groups after that, for example the week of June 15, and Slaughter Lane before June 30. REFUSED BUT LOGGED AS DELIVERED. 40: May 4 EP-044 11, EP-009 6, EP-026 3; May 11 EP-044 10, EP-009 6, EP-026 4. Criticals: 26124-06320 (msg 71008357, EP-009, May 4 about 07:29) and 26131-07647 (msg 71110319, EP-044, May 11 about 12:38). Criticals are also telephoned under LP-031, so the right request is to confirm the call was made and resend now. WRONG ORDER. 20 pairs on May 4 and 16 on May 11, all at EP-012, for example 26124-06360, 26131-05271 and 26131-07002. Counting accessions instead of pairs gives nearly the same number. TIMEOUTS. Parked: May 4 EP-038 4, EP-053 4; May 11 EP-022 16 (tunnel outage), EP-038 4, EP-053 1. Fit on delivered messages: EP-038 about 1.2 s + 9.6 s per 1,000 KB; EP-053 about 0.9 s + 8.1 s per 1,000 KB. The largest, about 6,245 KB, needs about 61 s. ACCEPTABLE ALTERNATIVES. Threads or asyncio. One lane per endpoint, per connection, or a scheduler with per-endpoint limits. Parking a refused message and then either holding or releasing the later messages for that accession, if the note states the rule and the desk is alerted. An order key of endpoint plus accession, or a coarser one such as patient. Moving San Marcos first is poor, because Bastrop would have no route.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared worker pool (resultpump.py with the logs and George's email). One slow client ties up all workers. The load test spread traffic evenly, so its 75% gain is real but irrelevant. A professional simulates the code against the log and finds 32 workers saves about 16 x 6.5 s on a normal Monday.
- HCHE overload in June (logs, cutover plan and HCHE guide). One connection can carry about 555 messages an hour. Orders must be converted to messages, and two groups are already in the logs on other endpoints with faster reply times. The extra connection cannot be ready by June 1. A professional stages the cutover: Bastrop first, the other two after activation.
- More connections are not always better (HCHE guide annex). Throughput peaks at three and falls at four. Two or three is right.
- Refusals counted as delivered (resultpump.py with ack\_code in the logs). Knowing HL7, AE and AR mean the client did not accept the message. Forty results in two days, two of them critical, are not in the chart and nobody knows.
- Broken order within an accession (resultpump.py with the logs). The code comment says the lock keeps order, but Python locks are not fair. Adding priority naively makes a new version of the same fault: a critical final overtakes its preliminary.
- Duplicate PDFs (logs, tickets and registry). Large reports take longer than 30 s to file, so each is sent five times and then parked. Their true reply times never appear in the log and must be projected from smaller messages. A new control ID on every attempt also defeats the duplicate check at clients that have one.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The replay of the current 16-worker setup is checked against the logged waits and matches. | Wait is measured from verified\_at to final acceptance, not from claimed\_at. A simulated 16-worker run is set beside the log for both days and agrees within about 10%. Log values, all clients except HCHE (EP-012): p95 about 1,333 s (22 min) on May 4 and 3,096 s (52 min) on May 11. For HCHE: about 1,441 s and 3,192 s. All messages together: about 1,373 s and 3,145 s. |
| c2 | 8 | The 32-worker option is shown to fail, with numbers and the true cause. | States that 32 workers leaves the standards unmet: p95 for the other clients falls only to about 1,230 s on May 4 and 2,340 s on May 11 (accept within 15%), and criticals over 10 minutes stay near 21 of 84 and 30 of 103. Cause: workers sit waiting for the single HCHE connection (and Onion Creek, EP-022, in its outage), so every client queues behind them. Says George's load test cannot show this because its 64 stubs were equally loaded and equally fast. |
| c3 | 9 | Shows June's three groups on one HCHE connection break the routine standard, with size and duration. | HCHE gets about 7,800 to 8,300 messages a Monday. EP-031 and EP-047 traffic is moved from the logs, not added twice, and timed at HCHE's reply time of about 6.5 s. Bastrop's 560 orders become about 820 to 850 messages (about 1.5 per order). Arrivals exceed the one-connection capacity of about 555 an hour; peak hour is about 950 to 1,060. Routine p95 is about 80 to 110 minutes, about 60 to 80% inside 60 minutes, and the backlog lasts into mid-afternoon (about 14:00 to 16:30). Says no dispatcher design can remove this on one connection. |
| c4 | 9 | Recommends a staged June cutover that fits HCHE's lead time and each group's contract. | Bastrop goes live June 1 because it has no other route. Slaughter Lane and San Marcos stay on their direct interfaces until the extra HCHE connection is active, and Slaughter Lane moves before June 30. Dates the connection correctly: form received May 14 gives June 5, May 15 gives June 8, May 18 gives June 9, May 19 gives June 10 (Memorial Day May 25 excluded). Shows that Bastrop alone on one connection stays inside 60 minutes (p95 about 30 to 55 minutes) and says the margin is thin. Asks for the form to go now, and names Patricia or Teresa for the decision. |
| c5 | 6 | Chooses two or three HCHE connections, not four, from the certification run. | Works out throughput from the run: about 556, 1,019, 1,108 and 940 messages an hour for 1, 2, 3 and 4 connections. Picks 2 or 3 with a reason, and says 4 is slower than both and pushes some replies past 30 s. Uses the slower reply times in the June replay; expected HCHE p95 is under about 10 minutes. |
| c6 | 9 | Finds results the client refused that the current system recorded as delivered, and treats them as urgent. | Reports 40 messages with ack\_code AE or AR logged as DELIVERED (20 each day, at EP-009, EP-026 and EP-044). Names the two criticals: accession 26124-06320 (EP-009) and 26131-07647 (EP-044). Puts this near the top of the note as something to act on now, not at release. The new code treats only AA (or CA) as delivered and parks or alerts on refusals. |
| c7 | 6 | Identifies that the current system already delivers results for one accession out of order, and why. | Reports about 20 same-accession pairs acknowledged in the wrong order on May 4 and about 16 on May 11 (accept 15 to 22 and 12 to 18), or cites several correct accessions. Cause: Python's threading.Lock gives no first-come-first-served guarantee, so waiting workers pass each other. Notes that 32 workers makes it worse (roughly double). |
| c8 | 6 | New code never sends results for one accession out of order, even when a critical is promoted. | In the code, only the earliest unfinished message of an accession can be sent, or a promoted critical pulls its earlier messages forward with it. The same rule holds across two or more HCHE connections and while a message is being retried. A test covers a critical final behind a waiting preliminary. The replay reports zero order breaks. |
| c9 | 6 | Traces duplicate reports to large PDFs outlasting the 30-second timeout, and fixes the timeout. | Shows that reply time grows with size at EP-038 and EP-053 (about 8 to 10 s per MB plus about 1 s), so messages above about 3,000 to 3,600 KB take 31 to 61 s, always time out, are sent five times and then parked (13 in the two days). Fix: timeout set by size or at least about 90 s for these endpoints. Says these clients do not check for duplicates, so reusing the ID alone is not enough. The replay uses estimated full reply times, not 30 s. |
| c10 | 5 | New code keeps one message control ID for all retries and after a restart, and checks the reply's ID. | MSH-10 is the same on every attempt for a message, including after a process restart (stored or derived from msg\_id). The reply's MSA-2 is compared with the ID sent. The connection is closed after a timeout so a late reply cannot be matched to the next message. |
| c11 | 9 | Measured results for the new design on both Mondays show other clients freed, including during the Onion Creek outage. | p95 for clients other than HCHE falls to seconds (about 2 to 5 s; accept under 60 s) on both days. HCHE's own wait stays near 18 to 26 minutes p95, and the note says so. No critical misses 10 minutes except the refused ones. On May 11 Onion Creek's results are held through 07:04 to 07:46 without using up their retries, then delivered; only that client is late. Pecan Springs (EP-044) is shown still failing because its refusals are a code-table fault, not a speed fault. |
| c12 | 7 | The code runs, and the replay exercises the same scheduling code that production would use. | From the README, the tests pass and the replay regenerates results.csv. The dispatcher starts against the existing SQLite tables and delivers to a simple test server. The replay drives the dispatcher's real scheduling logic with a simulated clock, not a second copy of the rules. Standard library only. Messages in flight when the process stops are recovered. |
| c13 | 5 | A worked prediction is set beside the measurement and the gaps are explained. | Gives a calculation made before the replay, for example utilization by hour (HCHE's busiest hour is about 1.4 on May 4 and 1.3 on May 11), a backlog calculation, or 'extra workers save 16 x 6.5 s, about 104 s'. Compares it with measured values in a table. Explains misses honestly: results arrive in racks, arrivals exceed capacity for part of the morning so steady-state queue formulas fail, and the outage breaks the 104 s rule on May 11 (about 760 s saved). |
| c14 | 6 | The design note lets a non-programmer chair decide after one reading. | Four pages or fewer. Decisions needed, with owner and date, come first. Terms such as worker, connection and p95 are explained or avoided. Separate clear recommendations for May 30 and June 1. Back-out steps are specific: who does what, and what happens to messages in flight. Residual risks are named. Figures match results.csv. |

Fatal mistakes:

- Recommends 32 workers as enough to meet the standards.
- Recommends moving all three groups to HCHE on June 1 over one connection without saying the routine standard will be missed.
- Relies on opening extra HCHE connections on June 1, before HCHE can have activated them.
- The new dispatcher drops, merges or withholds superseded results, or can send a later result for an accession before an earlier one in normal running.
- The code does not run, or the reported measurements were not produced by it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
