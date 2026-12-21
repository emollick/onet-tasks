# Simulate a utility's storm outage messages

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14688

> **O\*NET task:** Complete models and simulations, using manual or automated tools, to analyze or predict system performance under different operating conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and validate a simulation of a utility's outage message system, predict five storm cases, and find one group of settings to run for the season. |
|:---|:---|
| Employer (invented) | Badger Shore Electric & Gas, Milwaukee, WI |
| To hand over | Word report of up to four pages, Excel results workbook, and a rerunnable model (Python script or Excel) with instructions |
| Time a person needs from scratch | **50 hours** (three estimates: 48, 50, 52) |
| Left for a person after the AI | **20 minutes**, so 99.3% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 59 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Memo**
>
> **To:** Systems Engineering  
> **From:** Winona Carr, Manager, Operations Systems Engineering, Badger Shore Electric & Gas  
> **Date:** Monday, August 10, 2026  
> **Subject:** Simulation of the outage message path for the storm readiness review
>
> Stephanie Kaplan holds the storm readiness review on August 20. I need a simulation of the path that carries outage messages from the meters to the outage management system, and a report on what it predicts.
>
> Build the model from the files in the folder. Show first that it reproduces the storm of July 29, 2025. Then run these five cases against objectives A and B in SR-009:
>
> 1. Level 3 storm, all nodes running
> 2. Level 4 storm, all nodes running
> 3. Level 4 storm, one application node out from the start
> 4. Level 3 storm, running from Appleton
> 5. Level 4 storm, running from Appleton
>
> Run each case with today's settings. For each one tell me whether the objectives are met, how late messages get, when, and which substations are affected.
>
> Then find the settings we should run for the rest of the season, within the ranges in OPS-SD-114. It has to be one set for all five cases, because we can't change settings in a storm. Raul wants more workers and Sean wants a higher forward rate (their emails are in the folder). Show what each of those does on its own, and what each part of your set contributes. I don't want to change anything we don't need to. If a case can't meet the objectives with any settings we're allowed, say so and say by how much it misses.
>
> No hardware or software changes are possible before winter. Paul Jenkins is holding the change window on August 30 for whatever we decide.
>
> Please send me:
>
> - A report in Word, four pages at most, that I can take into the review. Put the answer first. Include how far the predictions can be trusted.
> - An Excel workbook with the results of every run you rely on, and the model inputs with where each one came from.
> - The model itself, as a Python script or an Excel workbook, with short instructions so my team can run it again with other settings or another storm.
>
> Winona

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BC-27\_backup\_site\_runbook\_extract.pdf](inputs/BC-27_backup_site_runbook_extract.pdf) · PDF, 3 KB
- [OPS-SD-114\_outage\_message\_path.docx](inputs/OPS-SD-114_outage_message_path.docx) · Word document, 39 KB
- [RE\_outage\_messages\_how\_many\_workers.eml](inputs/RE_outage_messages_how_many_workers.eml) · email, 2 KB
- [change\_records.csv](inputs/change_records.csv) · CSV table, 1 KB
- [feeders.csv](inputs/feeders.csv) · CSV table, 31 KB
- [load\_test\_2026-05.xlsx](inputs/load_test_2026-05.xlsx) · Excel workbook, 10 KB
- [planning\_storms\_2026.xlsx](inputs/planning_storms_2026.xlsx) · Excel workbook, 114 KB
- [service\_objectives\_outage\_information.pdf](inputs/service_objectives_outage_information.pdf) · PDF, 3 KB
- [settings\_export\_2026-08-03.json](inputs/settings_export_2026-08-03.json) · JSON data, 1 KB
- [sql\_trace\_2026-06-17.txt](inputs/sql_trace_2026-06-17.txt) · text, 3 KB
- [storm\_2025-07-29\_message\_sample.csv](inputs/storm_2025-07-29_message_sample.csv) · CSV table, 1.5 MB
- [storm\_2025-07-29\_operations.xlsx](inputs/storm_2025-07-29_operations.xlsx) · Excel workbook, 85 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model/model\_inputs.json](output/model/model_inputs.json) · JSON data, 4 KB
- [model/outage\_path\_model.py](output/model/outage_path_model.py) · Python code, 16 KB
- [model/README.txt](output/model/README.txt) · text, 3 KB
- [model/run\_review\_cases.py](output/model/run_review_cases.py) · Python code, 4 KB
- [outage\_message\_path\_report.docx](output/outage_message_path_report.docx) · Word document, 202 KB
- [outage\_message\_path\_results.xlsx](output/outage_message_path_results.xlsx) · Excel workbook, 344 KB

outage\_message\_path\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="outage_message_path_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="outage_message_path_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Winona,
>
> The report (three pages), the workbook and the model are ready.
>
> **Today's settings miss objective A in all five cases.** They miss B in every case but Case 1. All of a substation's messages go to one worker, so a lost substation's messages pile up behind that worker while others sit idle.
>
> **One set meets both objectives in Cases 1 to 4:**
>
> | Setting | Now | Recommended | Needed for |
> |---|---|---|---|
> | Topic key | Substation | Feeder | All five cases |
> | Forward rate | 90 a second | 120 a second | Level 4 storms |
> | Workers per node | 6 | 12 | Case 3; also helps Case 5 |
> | Acknowledgement timeout | 120 s | 480 s | Case 5 only |
>
> **Case 5 (Level 4 from Appleton) can't meet A with any settings we're allowed.** On this set, its worst 15-minute window has 77% posted within 5 minutes, against the 95% needed. B is right on its limit, with the latest message at 14 to 16 minutes.
>
> **Raul's and Sean's changes:**
> - **On their own:** neither one meets A in any case, and nor do both together. Sean's 150 a second makes Level 4 worse: the latest message goes from 35 to 62 minutes.
> - **As part of the set:** more workers and a higher rate are both needed.
>
> **The model reproduces July 29, 2025 closely.** The longest wait in partition 6, where 0746's messages queued, was 13.4 minutes in the logs and 13.5 to 13.7 in the model. The Appleton figures are the least certain, because the only real run there posted 41 messages.
>
> Questions for you:
> 1. **Is 12 workers a node acceptable, rather than 9?** Nine also passes Cases 1 to 4, but Case 3 fails if the database is 10% slower or there are 10% more messages. I recommend 12 because it holds in both.
> 2. **Do you want the timeout change?** Cases 1 to 4 pass without it, so it is the one to drop if you want fewer changes. In Case 5 it cuts the latest message from 27 to 16 minutes.
> 3. **Can Paul bring the August 30 window forward?** Until then, even a Level 3 storm would miss A.
>
> I assumed Cases 4 and 5 start with the path already running in Appleton. BC-27 allows 20 minutes for the move, so moving during a storm would very likely miss B whatever the settings. The Appleton standby nodes are listed separately, so they need the same changes in the window.
>
> Files are in output/:
> - outage_message_path_report.docx
> - outage_message_path_results.xlsx
> - model/ (start with README.txt)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The model, main findings and settings hold up and answer the request. But the manager must decide on the timeout change, and the report leaves out the one test that counts against it.
  - Say in the report that the 480-second resend timeout broke the 15-minute limit in Cases 1 to 4 when 0.2% of sends were lost, while 120 seconds would pass. (20 minutes)
- **20 minutes** (counts). The model matches last year's storm and the main advice holds. But the manager must choose whether to change the resend timeout, and the report leaves out its own test showing that change can do harm.
  - Say in the report that the optional 480-second resend timeout breaks the 15-minute limit in Cases 1 to 4 if a few messages are lost, while 120 seconds passes. (20 minutes)
- **25 minutes**. The model matches last year's storm and the main advice holds. But the report presents the longer resend timeout as safe, while its own workbook shows a drawback the review must know before approving it.
  - Say in the report and message that the 480-second timeout breaks the 15-minute limit in Cases 1 to 4 if 0.2% of sends are lost, while 120 seconds passes. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report recommends a 480-second resend timeout and says a message lost once still arrives in time. It never says its own test, losing 0.2% of sends, breaks the 15-minute limit in Cases 1 to 4. Today's 120 seconds would pass. *(missing)*

Slips that would do no harm:

1. The instructions say the supplied script repeats the runs in the report. It leaves out last year's storm on today's and the recommended settings, the settings search, the sensitivity tests and the 40 other storm tracks. *(does not work)*
2. The report says the settings were tested with 10% more messages. One message type was raised only 4%, so the total rose about 8%. A true 10% increase gives the same passes and failures. *(fact or figure)*
3. For a Level 3 storm on today's settings, the report names five substations delayed alongside 0335. There are six: 0892 (Watertown) also has about 54 messages slightly over 5 minutes in every run. *(fact or figure)*

The verdict: The model matches last July's storm, and its settings fix four of the five cases while being honest that the fifth fails. But it hides that the longer resend timeout makes those four miss the 15-minute limit if a few messages are lost.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The model closely reproduces last July's storm, then isolates the real cause, the substation key, and shows what each setting change contributes. | It reproduces last July's storm closely from the logs, then shows case by case what each setting does and why the topic key matters most. | A working model closely matches last year's storm, finds the true cause, and shows clearly what each proposed change does in all five cases. |
| What holds it back | It recommends a 480-second resend timeout without saying its own lost-message test then breaks the 15-minute limit in Cases 1 to 4. | It recommends a 480-second timeout without saying its own lost-message test then breaks the 15-minute limit in Cases 1 to 4. | It recommends a 480-second resend timeout without reporting that its own lost-message test then breaks the 15-minute limit in Cases 1 to 4. |
| Why this grade | It answers every question clearly, with a working, well-checked model and honest limits. The undisclosed downside of the longer timeout matters, but that change is flagged as optional and the main advice stands without it. | The model is well proven, the answer comes first and every question is covered in three pages. The undisclosed timeout risk is real, but no message loss was seen and the report marks that change as optional. | It answers every question in three clear pages, backed by a model that runs and matches the real storm. The timeout advice hides a risk, but the report calls that change optional and the main fixes hold. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The timeout change is listed as 'Needed for: Case 5 only' and is in the set to be approved. It is not needed to meet any objective: Cases 1 to 4 pass without it, and Case 5 still misses A and is reported as missing B with it. The brief said 'I don't want to change anything we don't need to', so the timeout should stay at 120 s in the recommended set, with 480 s offered at most as an option.
  - Dropped: The report and message both say Cases 1 to 4 pass without it, give the Case 5 gain and offer to drop it. A defended, disclosed choice.
- The reason given for 120 a second is that it 'is below the 132 a second that 48 busy workers can post'. That figure is for four nodes in Milwaukee. It does not apply to Case 5, where 48 workers in Appleton post only about 112 a second, so 120 is above capacity there. The report also does not say that 150 a second, in the same set, still passes Cases 1 to 4 and narrows the Case 5 miss on A from about 18 points to about 13.
  - Dropped: 132 a second is right for the Milwaukee cases that need the rate. At 150, Case 5's latest message is later; the workbook shows it and the report gives the 83% ceiling.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief and all inputs. Confirmed July 2025 ran 16 workers, substation key and rate 90. CRC-32 partitions match every send in the sample.
- Recomputed the main model inputs from the raw files: reach shares, 70.2 ms posted and 24.0 ms duplicate with one worker busy, 17 and 4 round trips, and load-test waits. All agree.
- Recomputed the July log figures: 85.2% and 75.0% windows, 10.2 and 13.1 min latest for 0746, and at most 8 workers busy. All agree with the report.
- Read the simulation code against OPS-SD-114 (queue, timer, copies, partition sharing, duplicates) and SR-009 scoring. No rule errors found.
- Ran README-style commands (July check, another storm track, CSV output). They work, and the July repeat matches the workbook.
- Started the author's full case script with two repeats. Only the first had finished when last checked, and its output files were not compared with the workbook.
- Re-filtered the 216-combination search. The substation key never meets A, Case 5 never meets A (best 82.7%), and rates 105 to 200 pass Cases 1 to 4 with 12 workers and timeout 480 s. The report's claims hold.
- Ran feeder key, 12 workers, rate 120 with 0.2% of sends lost, at timeouts of 120, 300 and 480 s, three repeats of Cases 1 to 4. B is met every time at 120 and 300 s and missed every time at 480 s.
- Ran feeder key, 9 workers, timeout 120 s at rates 120 and 105, five repeats of Cases 1 to 4. Every result seen met A and B (lowest window 96.0%, latest 9.2 min); the output of one repeat (Case 3, rate 120, repeat 4) was not viewed.
- Viewed all three report pages. Legible, no overlaps, within the four-page limit.

Inspector 2:

- Reran run\_review\_cases.py in full at five repeats: all 380 rows it produced match the Runs sheet on worst window, latest message and extra copies. The sheet has 10 more rows the script does not produce.
- Checked inputs against the July sample, SQL trace, load test and BC-27: report rates, 70 ms and 24 ms service times, 17 and 4 round trips, 0.2 and 4.0 ms. All correct.
- Checked the July 29 log figures: 345,429 sends, 24,881 waiting, 805 s oldest, 85% and 75% windows, 10.2 and 13.1 min for 0746. All correct.
- Read the model code against OPS-SD-114 (queue, timer, copies, partition and worker mapping) and SR-009 scoring. No fault found.
- Checked the settings search sheet: no substation-key set meets A in any case, Case 5 peaks at 82.7%, and rates 105 to 200 pass Cases 1 to 4 with the rest of the recommended set. The report agrees.
- Ran Case 5 with 8 round trips: meets A and B in three repeats. With 9 it misses A. The report's claim holds.
- Ran the July storm on the recommended set, two repeats: no message over 5 minutes. The claim holds.
- Checked feeder 0746-03 at 48 partitions: partition 4, as stated.
- Ran Cases 1 to 4 with 0.2% of sends lost, at timeouts of 120, 300 and 480 s. 480 s misses B in all four cases; 120 s and 300 s meet it.
- Compared the 'substations affected' table with the Substations sheet and with fresh runs. One substation is missing from Case 1.
- Looked at the report pages and workbook page images. Nothing overlapping or cut off seen; the report is three pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE MODEL. Event-by-event simulation: head-end queue (first in, first out, at the forward rate), partitions by CRC-32 of the key, one message at a time per worker, repeats after the timeout. Inputs: share of meters heard, 0.735 last gasp, 0.957 power-up, 0.523 momentary (message sample times 25, divided by meters affected). Median radio delay about 8, 36 and 26 s. Posting time = 70 ms x [1 + 0.010(n-1) + 0.0022 n(n-1)], n = workers busy; the bracket is fitted to the load test, whose own base is 54 ms. Random spread about 0.5 of the mean. Duplicates cost 0.34 of a post. Appleton adds 17 x 3.8 = 65 ms a post and 4 x 3.8 = 15 ms a duplicate. Messages from 16:00 to midnight: 2025 about 305,000; Level 3 about 391,000; Level 4 about 876,000. Busiest 15 minutes: Level 3 about 48 a second, Level 4 about 105.
   - The work **agrees**
2. HOW TO READ THE RESULTS. Each cell is the 95th-percentile delay in minutes in the worst 15-minute window / lowest percent posted within 5 min in any window / latest message in minutes. Objective A needs at least 95% in every window; objective B needs the latest at or under 15. Order: Level 3 | Level 4 | Level 4 one node out | Level 3 Appleton | Level 4 Appleton. Averages of three random repeats; percent is the lowest of the three.<br>Today (substation key, 6 workers a node, 120 s, 90/s): 8.6/85/11.7 | 30.6/0/34.3 | 35.3/0/39.2 | 30.9/65/43.3 | 105.6/0/112.4. Sends per message 1.08, 1.13, 1.19, 1.44, 1.56. Failing windows: 2, 8, 10, 8, 19.<br>12 workers a node only: 7.5/89/11.7 | 27.4/0/32.0 | 29.1/0/32.8 | 15.9/83/24.8 | 88.3/0/95.3.<br>Rate 150 only: 9.1/85/12.1 | 51.9/54/62.5 | 69.6/0/72.1 | 32.9/65/46.3 | 135.8/0/145.3. Sends per message in Level 4: 1.35.<br>Feeder key only: 2.3/100/3.3 | 12.4/0/14.5 | 16.4/0/19.7 | 4.4/97/7.5 | 34.4/0/38.8.<br>Timeout 600 s only: 7.5/86/10.2 | 21.7/0/26.1 | 21.8/0/26.2 | 17.0/77/20.4 | 95.9/0/102.1.<br>REFERENCE SET (feeder key, 12 workers a node, 120/s, 600 s): 2.3/100/3.3 | 3.4/100/5.7 | 3.8/97/7.4 | 4.3/97/6.5 | 9.7/63/18.9. The first four pass; the last fails both objectives.<br>FEWEST CHANGES (feeder key, 9 workers a node, 120/s, timeout left at 120 s): 2.3/100/3.3 | 3.9/97/9.2 | 4.8/96/9.0 | 4.3/97/6.4 | 25.4/0/37.1. The first four pass, thinly.
   - The work **agrees**
3. TAKING ONE CHANGE OUT OF THE REFERENCE SET. Substation key: 7.5 | 18.0 | 17.9 | 15.8 | 94.8. Rate 90: 2.3 | 9.6 | 9.7 | 4.3 | 14.5. 6 workers a node: 2.3 | 4.6 | 9.3 | 4.3 | 27.4. Timeout 120 s: 2.3 | 3.5 | 4.2 | 4.3 | 18.8.
   - The work **agrees**
4. WHICH SETS PASS THE FIRST FOUR CASES. Always the feeder key. With 12 workers a node: timeout 600-900 s at 100-200/s, or 120 s at 110-200/s. With 9 workers a node: timeout 600-900 s at 100-200/s, or 120 s at 110-120/s only. Nothing passes with the substation key, 6 workers a node, or 90/s. A rate of 100 passes at 4.8-4.9 min, very thin. So three changes (key, workers, rate) are the fewest possible, and the timeout is optional. Any set on this list is acceptable if defended. A timeout of 900 s passes in the model but would let a lost message break objective B.
   - The work **agrees**
5. LEVEL 4 FROM APPLETON. Best found is about 9.5 min, 66% and latest about 19 min (feeder key, 12 workers a node, 150-200/s, 600-900 s). It falls short under every defensible treatment of contention: if a worker waiting on the link is assumed not to slow the others, the best is about 5.6 min, 92% and latest about 10 min, so objective A still fails although B is met. If the busy-worker slowdown is wrongly applied to network time too, the result is over 100 min.
   - The work **differs, and the work is right**: Same conclusion, but best is 83%, not 66%. Work adds load-test lock waits unscaled, which its storm check supports.
6. WHERE AND WHEN, TODAY. Level 3: about 9,300 late messages with meter times 17:08 to 18:03, about 7,100 of them from 0335; the rest mostly 0595, 0218, 0377, 0581 and 0611, all in partition 23. Level 4: about 453,000 late (52%), meter times 16:52 to 20:31, 130 of 138 substations with more than 100 late; worst 0534, 0324, 0148, 0902, 0954. Level 3 from Appleton: about 46,000 late (12%), 27 substations, led by 0335, 0377, 0218, 0246 and 0937. Level 4 from Appleton: about 678,000 late (77%), nearly every substation.
   - The work **agrees**
7. 2025 CHECK. Logs: worst window 18:00, about 11.0 min, 74% within 5 min, two failing windows, latest 14.7 min, partition 6 (which holds 0746) 805 s behind at 18:25. The one-in-25 message sample alone gives about 10.7 min, 75% and 14.7 min. An independent model built only from the worker's files gives 11.1 min, 74%, 15.1 min and 1.135 sends per message.
   - The work **agrees**
8. SENSITIVITY. Posting time +10%: reference set 2.5 | 3.9 | 4.7 | 4.5 | 19.1 (the four still pass); fewest-changes set fails Level 4 one node out (6.3) and is at or just over the limit in Level 4 (5.1). Posting time +20%: reference set 2.7 | 4.8 | 5.7 | 4.7 | 38.4, so Level 4 one node out fails.
   - The work **differs, and the work is right**: Rerun at 20% slower, lock waits included: Case 3 still passes, at 95.3% or better.
9. TOLERANCE. Other sound models (minute-by-minute flow by partition, different random seeds, slightly different fits) should agree within about 15-20% on delays of several minutes or more, and on every pass or fail above except sets described as thin. Judge thin cases on the worker's own evidence.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One busy partition, not total capacity, sets the delay. Found by combining the CRC-32 rule in OPS-SD-114, the substation numbers in the storm file and the one-worker-per-partition rule. In Level 3, substation 0335 and eight others share partition 23 of 24. Average load looks comfortable, so a whole-system average or a standard queueing formula misses it. A professional models every partition and sees that only the feeder key splits a lost substation over several workers.
- The load test flatters the system. It reports 183 messages a second at 24 workers, on a database with 90 days of history, an even spread and no duplicates. The July 2025 sample, compared at the same number of busy workers, shows each post takes about 30% longer. A professional keeps the shape of the test curve and rescales it to production.
- Sending faster can make things worse. With today's partitions a higher forward rate moves the queue from the head end into the slow partitions, timeouts expire, copies are sent, and duplicates take worker time. Level 4 goes from about 31 to about 52 min at 150 a second. Yet the higher rate is essential once the key is changed, because Level 4 arrives at about 105 a second over its busiest 15 minutes, above the present 90. The same setting is wrong alone and needed in combination.
- Appleton looks harmless: 4 ms, 4% link use, no faults in the test. But workers send 17 statements one at a time (SQL trace), so each post takes about 65 ms longer. This needs the trace, the runbook and the knowledge that round trips add up. The March test posted only 41 messages and proves nothing about load.
- The July 2025 storm ran on 16 workers; the change to 24 came in March 2026 (change\_records.csv). The replay must use the old setup, or the model will seem wrong or be adjusted wrongly.
- Not everything can be met. Level 4 from Appleton fails with every allowed setting. Winona also wants as few changes as possible, so the worker must separate essential changes (key, workers, rate) from margin (timeout), and note that a long timeout slows recovery of lost messages.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Does the model reproduce the July 29, 2025 storm, using the settings in force that day? | The replay uses the 2025 setup (16 workers and 16 partitions, substation key, 90 a second, 120 s timeout), not today's 24. Model and logs are shown side by side and agree within about 15% on at least two of these: worst 15-minute window has 95th-percentile delay of about 11 min (meter times from 18:00; about 74-75% within 5 min); two windows fail; latest message about 15 min; partition 6 peaks about 13 min behind (805 s in the log); about 1.13 sends per message. |
| c2 | 9 | Is posting time taken from the production storm sample, not straight from the May load test? | Finds that production is about 25-35% slower than the load test at the same number of busy workers: about 70 ms a message with one worker busy, against 54 ms in the test. Says why the test is optimistic (history trimmed to 90 days against 7 years, no duplicates, or load spread evenly). Still lets time per message rise with the number of busy workers, using the shape of the load-test curve. The resulting production ceiling is about 130-150 a second near 20 busy workers, not 183. |
| c3 | 6 | Does the model include repeat sends after a timeout, and the work duplicates cause? | The model re-sends a message not posted within the timeout, puts the copy at the back of the head-end queue, allows up to three repeats, and charges a worker for each duplicate at about one third of a normal post (30-40%; the trace gives 21.7 against 65.3 ms). The report or workbook shows sends per message rising with delay, for example about 1.13 for Level 4 today and about 1.35 at 150 a second. |
| c4 | 9 | Is the Appleton delay worked out per database round trip, about 65 ms for each posted message? | Multiplies 17 round trips per posted message by the extra 3.8 ms (4.0 less 0.2) to add about 65 ms (64-68 accepted), and adds about 15 ms (4 trips) for each duplicate. This roughly doubles the time per message with few workers busy. The 12 set-up trips and the indented statements inside post\_summary are not counted as trips. |
| c5 | 10 | Are all five cases with today's settings reported as failing, with about the right delays? | All five miss objective A. Worst-window 95th-percentile delay, with accepted range: Level 3, 8.6 min (7-10.5); Level 4, 31 (25-38); Level 4 one node out, 35 (29-42); Level 3 Appleton, 31 (25-38); Level 4 Appleton, 106 (85-135). Objective B is met only in the Level 3 Milwaukee case (latest about 12 min). Results are judged by 15-minute window of meter time, and the failing windows are named (Level 3: 17:00 and 17:45; Level 4: about 17:00 to 19:00). An equivalent measure, such as percent within 5 min by window, is fine if it agrees with the answers section. |
| c6 | 6 | Does the report name the affected substations and explain them by shared partitions? | Level 3: delay is concentrated in partition 23 of 24, led by 0335 (about three quarters of the late messages), with 0595, 0218, 0377, 0581 and 0611 late because they share it, though they did not lose supply as whole substations. Level 4: says delay spreads to nearly all 138 substations because the head-end queue itself backs up, with the lost ones worst (0534, 0324, 0148, 0902, 0954). |
| c7 | 9 | Are more workers alone and a higher forward rate alone each tested and shown to fail? | Both are run on their own in all five cases and both fail every one. 12 workers a node: Level 3 about 7.5 min, Level 4 about 27 min; a substation's messages still go through one worker. Rate 150: Level 3 about 9 min, and Level 4 gets worse, from about 31 to about 52 min (40-62 accepted), because it fills the slow partitions sooner, sets off repeats and adds duplicate work. The report says plainly that neither Raul's nor Sean's change works alone. |
| c8 | 13 | Does the one recommended set actually meet both objectives in the four cases that can be met? | Recommends one set with all three of: feeder key; 9 or 12 workers a node; forward rate raised to 110-200 a second; with the timeout at 120 s or longer (60 s fails Level 3 Appleton). If workers are 9 a node and the timeout stays at 120 s, the rate must be 110-120. Shows Level 3, Level 4, Level 4 one node out and Level 3 Appleton all passing. Example, feeder key / 12 workers / 120 a second / 600 s: about 2.3, 3.4, 3.8 and 4.3 min. Defends the choice between fewest changes (9 workers, 120 s, worst case 4.8 min, thin) and more margin (12 workers, 600 s, worst about 4.3 min). |
| c9 | 6 | Is the contribution of each setting shown by removing it from the recommended set? | Shows runs with each change taken out of the final set. Without feeder key: Level 3 fails (about 7.5 min) and Level 4 about 18. Without the higher rate: Level 4 about 9.6. Without more workers: Level 4 one node out about 9.3. Without the longer timeout, if it was changed: the four cases still pass, and the gain is mainly margin and Level 4 from Appleton (about 19 min against about 10). Says which changes are essential and which are for margin. |
| c10 | 7 | Does the report say Level 4 from Appleton cannot be met, and by how much it misses? | States that no allowed setting meets the objectives in this case, backed by a search that includes the feeder key, 12 workers a node and several rates and timeouts. Gives the best result and the gap: reference about 9.5-10 min in the worst window against 5, about 65% within 5 min against 95%, latest about 18-20 min against 15. Best results of 5.5-20 min are acceptable, as they depend on how time waiting on the link affects database contention. If the miss is under about 8 min, objective B may be shown as met. |
| c11 | 4 | Does the report weigh the drawback of a longer acknowledgement timeout? | Says the timeout is also the only way to recover a message that is lost or held by a node that dies, so a long one delays recovery. At 900 s a recovered message would already break the 15-minute objective. Chooses 600 s or thereabouts (300-700), or keeps 120 s, for that reason. |
| c12 | 6 | Does the report test how far its predictions hold, with numbers, and name the real weak points? | Reruns the recommended set with at least one key input changed, such as posting time 10-20% slower, and reports whether it still passes. Reference for feeder key / 12 workers / 120 a second / 600 s: the four cases pass at +10% (worst 4.7 min); Level 4 one node out fails at +20% (5.7 min). Also names at least two limits: checked against one smaller storm only (about 305,000 messages against 876,000); production never observed at more than 16 workers; Appleton never tested under load (41 messages in March). |
| c13 | 4 | Does the supplied model run from its instructions and reproduce the reported numbers? | Following the instructions, a marker can run one case from the supplied files and get the reported result within about 10%. Settings (workers, key, timeout, rate, nodes out, site) and the storm file can be changed as inputs, without editing the logic. |
| c14 | 3 | Could Winona take the report into the review as it stands? | The first half page gives the settings to load, that four cases then pass, and that Level 4 from Appleton does not. At least one clear chart or table compares today's and recommended settings across all five cases against the 5-minute line. It is within four pages, readable by managers, and its figures match the workbook. |

Fatal mistakes:

- Recommends only more workers or only a higher forward rate, so the path would still fail in every storm case.
- Recommends keying messages by transformer or meter, or any setting outside the allowed ranges, which would break outage grouping or cannot be loaded.
- Tells the review that all five cases meet the objectives, including Level 4 from Appleton.
- Recommends different settings for different cases, when settings cannot be changed in a storm.
- No working model is supplied, or results are given with no sign that a simulation was run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
