# Build a container-tracking decoder for Building 4

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › everyday assignment for O\*NET task 14626

> **O\*NET task:** Apply theoretical expertise and innovation to create or apply new technology, such as adapting principles for applying computers to new uses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Adapt speech-recognition decoding to turn noisy radio-tag readings into a reliable record of where temperature-controlled air cargo containers were, and test it against the current rule. |
|:---|:---|
| Employer (invented) | Kishwaukee Air Cargo, Inc., Rockford, IL |
| To hand over | Python program, visit log (CSV) and Word write-up |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 22) |
| Left for a person after the AI | **75 minutes**, so 94.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 75 minutes, 75 minutes, 1 hour 40 minutes) |
| Judges from other companies say | Muse Ember: 40 minutes; GPT-6.1 Terra: 1 hour 30 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bonnie Harris <bharris@kishwaukeeaircargo.com>  
> **To:** Keoni Torres <ktorres@kishwaukeeaircargo.com>  
> **Cc:** Tunde Russell <trussell@kishwaukeeaircargo.com>; Hector Anderson <handerson@kishwaukeeaircargo.com>  
> **Date:** Monday, July 13, 2026, 7:52 AM  
> **Subject:** Building 4 tag tracking: build the decoder
>
> Keoni,
>
> Go ahead with the idea you floated in June: treat a container moving through Building 4 the way a speech recognizer treats a word. Hidden zones, noisy readings, a decoder that knows which doors connect to what. The dashboard's strongest-gateway rule has containers hopping between rooms, and the cool-chain desk has stopped believing it.
>
> Hector has pulled everything together. Read his notes first. They cover the data, the current rule, the out-of-cooler clock, the bar we agreed with Tunde and the log layout.
>
> I need three things by Wednesday noon:
>
> 1. **The decoder, in Python.** It should run from the command line on any night's file, with the site config, survey and manifest as inputs. Hector's team will run it, so tell them how in the header. Overnight batch is fine. Live can wait.
> 2. **The visit log for the night of July 8, as CSV,** in Hector's layout. All 17 containers.
> 3. **A write-up in Word, four pages or so,** for Tunde and Alan Garza. How the method works and what you assumed. How it scores on the 12 runs next to the current rule, run by run: zone accuracy, zone changes against the true count, and out-of-cooler minutes. Whether it clears the bar. Then out-of-cooler minutes for each of the 17 containers on July 8, which ones went over their limit, and what the current rule would have said. Tell them where it still gets things wrong.
>
> Fit on the survey and the site config only. The 12 runs are for scoring, so keep them out of the fitting.
>
> Alan will decide from this whether we change the dashboard, so give him a straight recommendation.
>
> Bonnie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B4\_tag\_data\_notes.docx](inputs/B4_tag_data_notes.docx) · Word document, 38 KB
- [B4\_zone\_plan.pdf](inputs/B4_zone_plan.pdf) · PDF, 5 KB
- [coolchain\_manifest\_2026-07-08.xlsx](inputs/coolchain_manifest_2026-07-08.xlsx) · Excel workbook, 7 KB
- [night\_2026-07-08.csv](inputs/night_2026-07-08.csv) · CSV table, 1.3 MB
- [runs\_rssi.csv](inputs/runs_rssi.csv) · CSV table, 111 KB
- [runs\_truth.csv](inputs/runs_truth.csv) · CSV table, 6 KB
- [site\_config.json](inputs/site_config.json) · JSON data, 3 KB
- [survey\_jun23-24.csv](inputs/survey_jun23-24.csv) · CSV table, 151 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [B4\_decoder\_writeup.docx](output/B4_decoder_writeup.docx) · Word document, 94 KB
- [b4\_tag\_decoder.py](output/b4_tag_decoder.py) · Python code, 28 KB
- [visit\_log\_2026-07-08.csv](output/visit_log_2026-07-08.csv) · CSV table, 11 KB

B4\_decoder\_writeup.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="B4_decoder_writeup.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="B4_decoder_writeup.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Bonnie,
>
> The decoder, the July 8 visit log and the write-up are done. The decoder clears the bar, and the write-up tells Alan to change the dashboard.
>
> **The 12 runs**
>
> | | Bar | Decoder | Current rule |
> |---|---|---|---|
> | Windows in the right zone | at least 90% | 97.8% | 81.6% |
> | Worst out-of-cooler error | within 3 min | 0.63 min | 13.08 min |
> | Zone changes (true count 108) | none set | 108 | 406 |
>
> The fit uses only the survey and site config. I scored the decoder on the runs once and changed no decoding setting afterwards.
>
> **July 8:** four of the 17 containers went over their limit. The current rule would have flagged 12: these four plus eight false alarms.
>
> | ULD | Minutes out | Limit |
> |---|---|---|
> | RAP10215K7 (the re-tagged one) | 96.00 | 60 |
> | RKN10427K7 | 94.50 | 60 |
> | RKN10328K7 | 142.75 | 120 |
> | RAP10290K7 | 111.00 | 90 |
>
> None of the 17 results is close: every container is at least 13 minutes from its limit. Nobody rode along that night, so I checked the log against the manifest. All 34 arrivals and departures are on the side of the building the manifest lists.
>
> **Before you forward it**
> - **Live screen:** this is an overnight batch, so it doesn't fix the live screen. Until a live version exists, nobody should read a container's clock from that screen.
> - **Gateway restarts:** Hector's team must give the program each night's restarts. I blanked the cooler gateway in the runs as a test. Undeclared, two runs missed the clock by 4.7 and 8.4 minutes; declared, all 12 passed. The program warns when a gateway looks off, but don't rely on that alone.
> - **Easier test conditions:** the runs were short, in daytime, with no missing rows. I'd expect results a little below 97.8% in regular use. Single aisle visits are the least reliable part of the log.
> - **Memo header:** it is dated July 15 and shows Keoni as the sender. Change either if that's wrong.
>
> Files are in output/:
> - b4_tag_decoder.py
> - visit_log_2026-07-08.csv
> - B4_decoder_writeup.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 1 | 0 |
| Without it | 75 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I re-ran the program: it reproduced the July 8 log exactly and the test scores, well inside the agreed bar. The missed dead-receiver warning is only a backup; instructions and report both say to enter outages from the log.
- **Nothing** (the middle answer). The program runs as described and reproduces the reported scores and the July 8 log exactly. It clears the agreed bar easily. The missing warning for a dead receiver is an extra safeguard, and the report already says to declare outages.
- **Nothing**. The program runs, reproduces its scores and the July 8 log exactly, and clears the agreed bar easily. The missed warning is an extra; the report already says switched-off receivers must be declared from the restart log.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**. Extend the switched-off check to catch receivers silent all night or never returning, without false alarms when containers simply leave, then test by blanking receivers and update the instructions and write-up.
- **75 minutes** (counts). Extend the switched-off check to receivers silent all night or to the end, without flagging rooms that simply emptied; test by blanking receivers, and correct the instructions and report.
- **75 minutes**. Extend the program's check to catch receivers that never start or never come back, without false alarms when containers simply leave, then test with simulated failures and update the instructions and write-up.

**Confirmed mistakes**

Mistakes that matter:

1. The program promises to warn when a receiver looks switched off, but stays silent if one fails and never comes back, or is dead all night. In a test, one container's clock moved 9.75 minutes with no warning; it should check for this. *(does not work)*

The verdict: The decoder runs as described, clears the agreed bar on all 12 test runs, and its July 8 log and over-limit calls hold up when re-run. Its one real fault is that it gives no warning when a receiver dies and stays dead.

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
| What it does best | The decoder runs as delivered, reproduces every reported score, and clears the agreed bar by a wide margin without touching the test runs. | The decoder runs as documented, reproduces every reported score and the July 8 log exactly, and clears the agreed bar by a wide margin. | The decoder runs as instructed, reproduces every reported figure and the visit log, and clears the agreed bar by a wide margin. |
| What holds it back | Its warning for a switched-off gateway stays silent when one dies and never returns, so an undeclared failure could skew a container's clock. | Its warning for a switched-off receiver misses one that dies and never returns, so an undeclared failure could quietly distort a container's clock. | Its promised warning misses a gateway that dies and never returns, so an unreported failure could quietly shift a container's clock. |
| Why this grade | I re-ran the program and its scores and July 8 log matched exactly. The recommendation is clear and limits are stated honestly. The faulty warning matters, but the report already tells staff to rely on the restart log. | I reran the program and it matched the report: 97.8% right zones, worst clock error 0.63 minutes. The recommendation is clear and limits are honest. The faulty outage warning matters, but the report tells users to declare outages. | All three items are delivered, and rerunning the program reproduced the scores and log. The recommendation is direct and the limits are candid. The faulty warning matters on future nights, but users are told to enter outages. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I re-ran the program: scores and the July 8 log came out identical, and it clears the agreed bar. The switched-off warning misses some cases, but the write-up already makes the restart log the safeguard.
- **Nothing** (the middle answer). I re-ran the program: the visit log and test scores matched exactly. The switched-off warning misses some cases, but it is only a backup; both documents tell staff to enter every restart, which they already log.
- **Nothing**. Re-running the program gave identical scores and July 8 log, comfortably clearing the agreed bar. The warning misses all-night gateway failures, but staff are told to enter every restart, and my tests changed no July 8 result.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**. Extend the program's switched-off check to gateways silent from the start, to the end or all night, test it by blanking gateways, and update the instructions, write-up and message.
- **75 minutes** (counts). Extend the program's warning to gateways silent from the start, to the end or all night, test it by blanking gateways, and match the instructions, write-up and message.
- **1 hour 40 minutes**. Rewrite the warning to flag any gateway silent while nearby tags should be heard, including from the start, to the end or all night; test for misses and false alarms; update write-up.

### Confirmed mistakes

Mistakes that matter:

1. The program and write-up say it warns when a gateway looks switched off. It stays silent if the gateway is dead from the start, to the end, or all night. In one test a container's clock was 18 minutes wrong with no warning. *(does not work)*

The verdict: The decoder runs as described, clears the agreed bar easily, and its July 8 results and recommendation hold up when re-run. Its one real fault is that the warning for an undeclared dead gateway misses any outage touching the start or end of the night.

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
| What it does best | The decoder runs as instructed, reproduces every headline figure, and beats the agreed bar by a wide margin without fitting on the test runs. | The decoder runs as instructed, reproduces every reported score and the July 8 log exactly, and clears the agreed bar by a wide margin. | The decoder runs as described, clears the agreed bar by a wide margin, and reproduces the submitted visit log exactly. |
| What holds it back | The promised warning for a switched-off gateway stays silent when the gateway is dead from the start, to the end, or all night. | Its warning for a switched-off gateway stays silent when the outage touches the start or end of the night, and the write-up doesn't say so. | Its gateway-off warning stays silent when a gateway is dead from the start, to the end, or all night, and the write-up doesn't say so. |
| Why this grade | I re-ran the program and got the same log and scores. The recommendation is clear and limits are stated honestly. The faulty warning matters, but readers are told to declare outages and not rely on it. | I ran the program and it matched the report. It tracks containers far better than today's rule, with a clear recommendation and honest limits. The outage warning has a gap, but staff are told repeatedly to declare outages themselves. | I re-ran the program and its scores and visit log matched. The recommendation is clear and limits are stated honestly. The warning gap matters, but users are told firmly to declare every outage and not rely on it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the decoder on the July 8 file with the header command: it finished in about a minute and reproduced the submitted visit log byte for byte. The --outages CSV route gave the same log.
- Re-ran the 12-run scoring: every per-run figure and total in the write-up matches (97.8% vs 81.6%, worst clock error 0.63 vs 13.08 min, 108 vs 406 zone changes).
- Checked zone order, the 43 wrong windows, crossing errors (average 11 s, worst 44 s) and Main aisle East at 82%: all match.
- Checked the code for leakage: the fit uses only the survey and site config, and the truth file is used only for marking.
- Recomputed all 17 July 8 clocks from the log, plus limits, overruns, the times each limit was passed and the zone breakdowns: all match.
- Recomputed the current rule on July 8 (minutes, 12 flagged, 4,242 changes, 1,579 without an opening, reference tag 70%, two false alarms caused only by the outage): all match.
- Checked the log layout: columns, sort order, exit equals next enter, legal openings only, re-tagged container on one clock with the correct tag, reference tag excluded. No faults.
- Checked arrivals, departures, customs exams and the load change against the manifest: all agree.
- Blanked the assigned cooler's gateway in the runs: declared gives 97.6% and 0.63 min; undeclared gives misses of 4.7 and 8.4 min, as stated.
- Doubled, halved or switched off the main settings on July 8: no clock moved more than 0.5 min and the same four containers were over.
- Replayed the runs with a one-minute delay: about 98% and a worst error of 0.63 min, consistent with the write-up.
- Left out --outage for July 8: the program printed the GW13 warning. With GW13 blank to the end of the file, or all night, it printed no warning.
- Looked at all four page images: tables and figure are readable and match the text. The simulated-shift figures could not be checked because no simulation code was supplied.

Inspector 2:

- Re-ran the decoder on the July 8 night with the header's command: the visit log came out byte-identical to the one submitted, and the clock table matched the write-up for all 17 containers.
- Re-ran the 12-run scoring: 97.8% zone accuracy, worst clock error 0.63 min, 108 zone changes. Every run row matches the table.
- Wrote my own version of the strongest-gateway rule: 81.6%, worst error 13.08 min, 406 changes, and the same minutes for all 12 runs and all 17 containers.
- Checked limits, coolers, ULDs, tags and the re-tagged container against the manifest. The four overruns, the eight false alarms, the limit-crossing times and the margins are all right.
- Checked arrivals and departures against the manifest: all 34 are on the listed dock side or the ramp. Both customs exams and the load change are in the log.
- Checked the error claims: 43 wrong windows, all within 30 s of a crossing; mean crossing error 11 s, worst 44 s; main aisle East 82%. All are right.
- Checked the July 8 claims: 4,242 rule changes, 1,579 between zones with no opening, 33 min of missing rows, reference tag 70% under the rule. All are right.
- Repeated the gateway-off test on the runs: declared 97.6% and 0.63 min; undeclared, two runs miss by 4.68 and 8.38 min. Matches the write-up.
- Doubled and halved the evidence weight, blocking loss, reach and tag-offset spread, and doubled, halved and switched off the blocking chance: no clock moved more than 0.5 min and no result changed.
- Replayed the runs with a one-minute delay: 98.0% and 0.63 min, as stated.
- Read the code for use of the truth file: it is used only for marking, and the signal fit uses only the survey and config.
- Tested the undeclared-outage warning: it fires for the real 01:12-02:03 outage, but not for an outage that runs from the start of the shift, to the end of it, or all night.
- Looked at all four write-up pages: the tables and figure are readable and match the text.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 40 minutes**. Otherwise sound and scores check out, but a silent gateway failure can move a clock by 9.75 minutes - over the 3-minute bar - with no prompt to investigate, so it should be fixed before nightly use.
  - Extend the switched-off gateway warning to gateways that never return or never start, and test the new warning. (40 minutes)
- **GPT-6.1 Terra (OpenAI): 1 hour 30 minutes**. The decoder and July 8 results are reproducible, but an undetected gateway failure can materially change a container’s clock while the program gives no warning.
  - Fix and test outage warnings for gateways that fail before or during the night and stay silent through the end, so staff can check affected clocks. (1 hour 30 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Current strongest-gateway rule on the 12 runs (1,998 windows): 81.6% of windows correct; 406 zone changes against a true 108. Follows exactly from runs\_rssi.csv, home zones and the lower-number tie rule.
   - The work **agrees**
2. Current rule, out-of-cooler error by run, R01-R12 in minutes (window count / 4, absolute): 5.75, 2.0, 0.5, 1.25, 11.75, 0.25, 0.75, 1.5, 0.5, 13.0, 2.0, 2.0. It fails both parts of the bar (81.6% &lt; 90%; R01, R05 and R10 exceed 3 min).
   - The work **agrees**
3. A hidden Markov decoder fitted on the survey only, with transitions limited to the listed openings and stays from site\_config, scores about 96-97.5% of windows, about 108-116 zone changes, and every run within about 1.5 min out-of-cooler. It clears both parts of the bar, so the recommendation is to change the dashboard. Exact figures vary slightly with emission model.
   - The work **agrees**
4. July 8 out-of-cooler minutes, manifest lines 1-17 (reference decoder; sound variants agree within about 2 min, up to 6 on line 2): 46.5, 56.5, 142.8, 60.0, 73.0, 96.3, 55.3, 53.8, 73.8, 72.8, 94.5, 51.3, 46.8, 111.0, 35.8, 57.5, 41.0.
   - The work **agrees**
5. Four containers went over their limit: RKN10328K7 (about 143 vs 120), RAP10215K7 (about 96 vs 60), RKN10427K7 (about 94 vs 60), RAP10290K7 (about 111 vs 90).
   - The work **agrees**
6. The current rule would have flagged 12 of 17: the four true ones plus eight false alarms, lines 1, 2, 4, 9, 12, 13, 15 and 17 (172.5, 307.3, 165.8, 180.5, 196.3, 74.0, 93.3 and 137.8 min). It misses none.
   - The work **agrees**
7. Data handling: 37 exact duplicate rows dropped from 26,075; BT-0001 left out of the log; BT-0428 and BT-0452 joined as one container (RAP10215K7); blank GW13 from 01:12 to 02:03 treated as no information, not as a tag out of range.
   - The work **agrees**
8. Remaining errors sit mostly in short aisle and ante-room passages and at the build-up floor/main aisle East boundary near D7; the fixed reference tag BT-0001 still flips between BLD and AIE some of the time, but far less than under the current rule (721 changes).
   - The work **differs, and the work is right**: Errors do cluster at aisle crossings, but my re-run kept BT-0001 on the build-up floor in every window.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
