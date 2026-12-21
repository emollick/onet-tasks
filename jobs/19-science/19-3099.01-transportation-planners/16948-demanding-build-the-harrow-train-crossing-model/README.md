# Build the Harrow train crossing model

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › demanding assignment for O\*NET task 16948

> **O\*NET task:** Develop computer models to address transportation planning issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a computer model of how trains block street crossings in a small Nebraska town, and test four alternatives for drivers and ambulances in 2040. |
|:---|:---|
| Employer (invented) | Corliss Rowe Engineers, Harrow, NE |
| To hand over | Python model with README, Excel results table and Word note of up to four pages |
| Time a person needs from scratch | **70 hours** (three estimates: 70, 70, 80) |
| Left for a person after the AI | **40 minutes**, so 99% of a person's time is saved (three judges: 35 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Andrew Tanaka, Transportation Planning  
> **From:** Barbara Flores, Harrow office  
> **Date:** October 13, 2026  
> **Re:** 26-0418 Harrow Crossings: the train model
>
> Andrew,
>
> Harrow is ready for its model. The town wants to see what the trains do to people getting across the tracks, today and in 2040, and what each of the four alternatives would change. Traffic is one side of it. Ambulances are the other.
>
> Everything we have is in the folder. Lauren's email says what each file is. The October 6 committee notes have the measures everyone agreed on, plus the questions people asked. Douglas's sheet set describes the alternatives.
>
> Here's what I need back:
>
> 1. **The model.** Python, set up so Deepa Maldonado can run the whole thing on her laptop with one command. She'll be trying things on it all winter: different train counts and lengths, a different place for trains to wait, different crossings open or closed. She should be able to do all that from an input file without touching your code. Include a short README.
> 2. **The results table.** Fill in Lauren's blank (.xlsx) for today, 2040 with nothing built, and the four alternatives.
> 3. **A note.** Word, four pages at most, written to me and Douglas. Tell us how the model works, how well it matches what's really out there today, what it says about each alternative, and how much we can lean on it. Answer the committee's questions while you're at it. Brittany Fox will lift parts of it for the council, so keep it readable.
>
> I'm not after a pick. The council does the picking, and costs come in November. I do want it plain what each alternative does and doesn't do, and for whom.
>
> If you have to assume something, go ahead, and tell me what you assumed.
>
> I'd like it by Thursday the 22nd so Douglas and I can chew on it before the work session on the 27th. No rush before that, and the coffee's on if you're driving up.
>
> Thanks,  
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [alternatives\_sheet\_set\_3.pdf](inputs/alternatives_sheet_set_3.pdf) · PDF, 131 KB
- [cross\_track\_trips.xlsx](inputs/cross_track_trips.xlsx) · Excel workbook, 10 KB
- [crossing\_inventory.xlsx](inputs/crossing_inventory.xlsx) · Excel workbook, 6 KB
- [ems\_cad\_extract\_fy2026.csv](inputs/ems_cad_extract_fy2026.csv) · CSV table, 153 KB
- [gate\_monitor\_log.csv](inputs/gate_monitor_log.csv) · CSV table, 100 KB
- [harrison\_email\_data\_notes.eml](inputs/harrison_email_data_notes.eml) · email, 2 KB
- [harrow\_network.xlsx](inputs/harrow_network.xlsx) · Excel workbook, 16 KB
- [owens\_letter\_ambulance\_operations.docx](inputs/owens_letter_ambulance_operations.docx) · Word document, 37 KB
- [pprr\_letter\_train\_operations.pdf](inputs/pprr_letter_train_operations.pdf) · PDF, 4 KB
- [pprr\_train\_log\_20260831-20260927.csv](inputs/pprr_train_log_20260831-20260927.csv) · CSV table, 81 KB
- [results\_table\_blank.xlsx](inputs/results_table_blank.xlsx) · Excel workbook, 6 KB
- [steering\_committee\_notes\_2026-10-06.docx](inputs/steering_committee_notes_2026-10-06.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [harrow\_model/calibrate.py](output/harrow_model/calibrate.py) · Python code, 7 KB
- [harrow\_model/data/cross\_track\_trips.xlsx](output/harrow_model/data/cross_track_trips.xlsx) · Excel workbook, 10 KB
- [harrow\_model/data/crossing\_inventory.xlsx](output/harrow_model/data/crossing_inventory.xlsx) · Excel workbook, 6 KB
- [harrow\_model/data/ems\_cad\_extract\_fy2026.csv](output/harrow_model/data/ems_cad_extract_fy2026.csv) · CSV table, 153 KB
- [harrow\_model/data/gate\_monitor\_log.csv](output/harrow_model/data/gate_monitor_log.csv) · CSV table, 100 KB
- [harrow\_model/data/harrow\_network.xlsx](output/harrow_model/data/harrow_network.xlsx) · Excel workbook, 16 KB
- [harrow\_model/data/pprr\_train\_log\_20260831-20260927.csv](output/harrow_model/data/pprr_train_log_20260831-20260927.csv) · CSV table, 81 KB
- [harrow\_model/data/results\_table\_blank.xlsx](output/harrow_model/data/results_table_blank.xlsx) · Excel workbook, 6 KB
- [harrow\_model/harrow/\_\_init\_\_.py](output/harrow_model/harrow/__init__.py) · Python code, 1 KB
- [harrow\_model/harrow/ambulance.py](output/harrow_model/harrow/ambulance.py) · Python code, 6 KB
- [harrow\_model/harrow/inputs.py](output/harrow_model/harrow/inputs.py) · Python code, 10 KB
- [harrow\_model/harrow/match.py](output/harrow_model/harrow/match.py) · Python code, 4 KB
- [harrow\_model/harrow/model.py](output/harrow_model/harrow/model.py) · Python code, 9 KB
- [harrow\_model/harrow/report.py](output/harrow_model/harrow/report.py) · Python code, 11 KB
- [harrow\_model/harrow/streets.py](output/harrow_model/harrow/streets.py) · Python code, 3 KB
- [harrow\_model/harrow/traffic.py](output/harrow_model/harrow/traffic.py) · Python code, 3 KB
- [harrow\_model/harrow/trains.py](output/harrow_model/harrow/trains.py) · Python code, 8 KB
- [harrow\_model/README.txt](output/harrow_model/README.txt) · text, 4 KB
- [harrow\_model/results/details.xlsx](output/harrow_model/results/details.xlsx) · Excel workbook, 22 KB
- [harrow\_model/results/other\_runs\_table.xlsx](output/harrow_model/results/other_runs_table.xlsx) · Excel workbook, 9 KB
- [harrow\_model/results/results\_table.xlsx](output/harrow_model/results/results_table.xlsx) · Excel workbook, 10 KB
- [harrow\_model/results\_sensitivity\_tests/details.xlsx](output/harrow_model/results_sensitivity_tests/details.xlsx) · Excel workbook, 51 KB
- [harrow\_model/results\_sensitivity\_tests/other\_runs\_table.xlsx](output/harrow_model/results_sensitivity_tests/other_runs_table.xlsx) · Excel workbook, 21 KB
- [harrow\_model/results\_sensitivity\_tests/results\_table.xlsx](output/harrow_model/results_sensitivity_tests/results_table.xlsx) · Excel workbook, 10 KB
- [harrow\_model/run\_model.py](output/harrow_model/run_model.py) · Python code, 4 KB
- [harrow\_model/scenarios.toml](output/harrow_model/scenarios.toml) · TOML file, 10 KB
- [harrow\_model/sensitivity\_tests.toml](output/harrow_model/sensitivity_tests.toml) · TOML file, 13 KB
- [Harrow\_results\_table.xlsx](output/Harrow_results_table.xlsx) · Excel workbook, 10 KB
- [Harrow\_train\_model\_note.docx](output/Harrow_train_model_note.docx) · Word document, 118 KB

Harrow\_train\_model\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Harrow_train_model_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Harrow_train_model_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Barbara,
>
> The model, the filled-in results table and the note are ready. The note is four pages and answers each committee question by name.
>
> | | 2026 today | 2040 no build | A: Airport bridge | B: Laramie bridge | C: Signal | D: Post |
> |---|---|---|---|---|---|---|
> | No way across town, minutes/day | 11 | 73 | 0 | 0 | 24 | 73 |
> | Waiting at gates, vehicle-hours/weekday | 140 | 375 | 171 | 145 | 49 | 375 |
> | Calls reached in 8 minutes | 93% | 89% | 87% | 96% | 93% | 96% |
>
> - **Vernon's four trains:** He's right that four more trains alone change little. The harm comes from length. A long 2040 train waiting at CP Harrow covers all five crossings; no train in the September log was long enough to.
> - **A:** It doesn't help the ambulance meet the 8-minute mark. The bridge is far from the hospital, and it closes Laramie and Cedar, the quickest routes to most south-side calls.
> - **B:** No ambulance run is held up by a train. Highway traffic, including the Airport Road trucks, gets a longer trip.
> - **C:** It clears every crossing in town. But a standing train would block County Road 29 two or three times a day, typically for 27 minutes. That is the only all-weather way in to 11 farmsteads and the feedlot.
> - **D:** Nearly every daytime call is reached in 8 minutes. Nights, the trip to the ER and traffic don't change.
>
> The model matches today's gate logs and ambulance times closely. Nobody has measured the lines at the gates, so the waiting figures are calculated.
>
> **Two assumptions matter most; the rest are in the note:**
> - **Gates under C:** I assumed the Stockyard gates go back up while a train stands 220 feet short of them. If they stay down, they are down about 236 minutes a day instead of 140. Please ask Vernon before the 27th.
> - **Drivers:** I assumed they allow for the usual gate wait when they pick a street, which the plate survey supports. If they don't, B saves no waiting time.
>
> **For Deepa:** She runs `python run_model.py` and edits only `scenarios.toml`. It took about 35 seconds here. I ran it on Python 3.13 and only checked that the code compiles on 3.11, so she should try it on her laptop this week. The folder includes the dispatch records, so please don't post it.
>
> I dated the note October 22 and put Andrew's name on it; change either if you need to.
>
> Files are in output/:
> - Harrow_train_model_note.docx
> - Harrow_results_table.xlsx
> - harrow_model/ (start with README.txt)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The model runs with one command, the table is complete and the alternatives' ranking holds in repeat runs. But one headline claim bound for the council overstates the cause, and the README could mislead Deepa.
  - Correct the note's claim, and the cover message's, that longer trains alone cause the 2040 harm; say extra trains and length compound, and quote the run already made. (20 minutes)
  - Correct the README's advice on which differences are real: changing train counts reshuffles the trains, so small changes in waiting need repeat runs with other random seeds. (15 minutes)
- **40 minutes** (counts). The model runs with one command, the table is complete and every committee question is answered. One headline the council will repeat is overstated, and Deepa's instructions would let her mistake chance for a real effect.
  - Reword the note's claim that longer trains, not the four extra ones, are the cause: say both act together, and four more long trains add about 12 minutes a day. (20 minutes)
  - Correct the README and settings-file comment: changing train counts reshuffles the random trains, so small differences may be chance; give Deepa a larger margin and tell her to repeat runs. (20 minutes)
- **40 minutes**. The model runs with one command, the table is complete and the alternatives' ranking holds. But one headline the council will hear overstates the cause, and the README would let the model's user mistake chance for an effect.
  - Reword the note's summary and its answer to the railroad's question: longer trains are the main cause, but the extra trains add to it, quoting the two runs left out. (25 minutes)
  - Correct the README and input-file advice on comparing runs: changing train numbers reshuffles all trains, so small differences may be chance; give a safer threshold or say to repeat with other seeds. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells the council longer trains are the cause, "not the four extra ones". Its own runs show length alone explains under half the added cut-off time. At 2040 lengths, four more trains add about 12 minutes a day. That run goes unmentioned. *(reasoning or advice)*
2. The README says all runs share the same random trains, so differences above 5 vehicle-hours are real. Changing any train count reshuffles every train. Adding 0.01 train a day moved waiting by 7 vehicle-hours, so Deepa could take noise for an effect. *(fact or figure)*

Slips that would do no harm:

1. Waiting in 2040 with nothing built is given as 375 vehicle-hours and called a long-run average. It is one high random draw; repeat runs average about 350. Savings from the alternatives are somewhat overstated, though their ranking holds. *(fact or figure)*

The verdict: A working, well-checked model with a clear note that shows fairly what each alternative does and for whom. Its answer on the four extra trains is too one-sided for the council, and it understates random noise, including in its headline waiting figure.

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
| What it does best | A one-command model that reproduces its own results, matches today's records closely, and shows plainly who gains and loses, including blocked County Road 29. | A one-command model that runs, and a four-page note that plainly shows who gains and loses, including the blocked County Road 29 under Alternative C. | A one-command model that closely matches today's records and exposes real trade-offs, such as the hold-back signal leaving trains standing across County Road 29. |
| What holds it back | It tells the council longer trains alone are the cause, while its own unmentioned run shows length by itself explains under half the added cut-off time. | It blames longer trains alone for the 2040 harm, though its own unmentioned run shows length and the added long trains work together. | It tells the council longer trains alone are the cause, leaving out its own run showing that train numbers and length work together. |
| Why this grade | The model runs, the table is complete, and the four-page note answers every committee question and catches traps most would miss. The overstated cause and the README's noise advice need correcting, but the comparison of alternatives holds. | The model runs in under a minute, matches measured data, and the note answers every committee question with useful findings. The overstated train-length claim and noise advice need correcting, but the comparison of alternatives still holds. | The model ran first time and reproduced the table. The note answers every committee question plainly and says what is uncertain. The overstated cause and the README's noise advice need short corrections, but the comparison of alternatives holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran run\_model.py from a clean copy: finished in 35 s; results\_table, other\_runs\_table and details matched the submitted files cell for cell, and Harrow\_results\_table.xlsx matches too
- Ran sensitivity\_tests.toml (50 scenarios, 97 s): matched the submitted results; the quoted ranges (51 to 90 min, 263 to 437 veh-h, 320/390, 140 to 236, 24 to 30) all trace
- Ran calibrate.py: fitted values agree with the input file to within small rounding
- Checked sheet set 3, the railroad letter and the Owens letter against scenarios.toml and the code (links removed, closures, bridge lengths and speeds, MP 429.660, 2040 trains, crew rules): all correct
- Recomputed the geometry: 400 ft short of Laramie, about 10,000 ft to cover all five crossings, 8,100 ft to County Road 29, about 40% of 2040 westbounds long enough: all correct
- Recounted the dispatch data: 325 calls, 9 cancelled, 92.6% in 8 min, 274 daytime calls with 9 overlaps, 225 calls quickest by Laramie or Cedar, 30 by the Airport bridge: all correct
- Traced the note's tables and the zone, detour and vehicle-mile figures to details.xlsx: all agree
- Tried user cases through the input file (train counts, waiting place, closures, combined C and D, a typing error): all ran or gave a clear message
- Re-ran 2040 no build with 13 other random seeds and with longer runs: gate time and no-way-across are stable; vehicle-hours waiting is not (332 to 358 against the reported 375)
- Changed manifests from 14 to 14.01 a day: waiting moved from 375 to 368 veh-h and no way across from 72.5 to 71.7 min, so the random trains are not held the same
- Viewed the note's page images and the first page of the results table: four pages, readable, figure matches the text

Inspector 2:

- Ran python run\_model.py on a copy. It finished in 33 seconds, and the committee table and details workbook matched the submitted files cell for cell.
- Ran it on Python 3.11 with the five listed packages. It works.
- Ran sensitivity\_tests.toml. The no-build ranges of 51 to 90 minutes and 263 to 437 vehicle-hours, and the circuit case of 236 and 30 minutes, all match the note.
- Ran calibrate.py. The fitted values agree with the input file, apart from small rounding.
- Compared the data folder with inputs/. All seven files are byte-identical.
- Recomputed the dispatch measures: 325 calls, 92.6%, 5.97 / 7.58 minutes to scene, 4.23 / 5.55 minutes to ER, 9 cancelled, and 9 of 274 overlapping. All match the note.
- Checked the track geometry: 400 ft short of Laramie, about 10,000 ft to cover all five crossings, 220 ft at Stockyard, 8,100 ft to County Road 29, and about 40% of westbounds long enough. All correct.
- Checked the ambulance first-choice routes: 225 calls by Laramie or Cedar, 30 worth the Airport bridge, and all 325 over the bridge in B. All correct.
- Compared gate waits from the real Main St log with the simulated gates. They agree closely (55 vs 57 seconds average, before queue clearing).
- Tried 15 user scenarios: closures, bridges, new waiting places, train counts and lengths, no trains, and a new train type. I also ran the README's my\_test edit and a mistyped street name. All ran or stopped with a clear message.
- Re-ran the main scenarios with 12 other random seeds. Every measure held steady except no-build vehicle-hours, which came out lower every time.
- Compared 36, 40 and 44 trains at 2040 lengths. Four trains make a large difference.
- Viewed all four note pages and the main results sheet. They are legible and within the page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Reference values come from a 3,000-day simulation, and were checked with a second, simpler version that drew waiting times from the four-week train log; the inputs below were recovered from the issued files. Order throughout: 2026 | no-build | A | B | C | D.
   - The work **does not give this**: Describes how the reference was made, not a result the request needed.
2. INPUTS A WORKER SHOULD RECOVER: 1,004 trains in 28 days (36 a day); 116 westbounds waited, about 4.1 a day or 23% of westbounds; standing time averages 15.5 min, median 14, longest 65. Waiting trains show as under 30 mph (about 24) at the west detector. Start-up acceleration about 0.10 mph per second. Gates go down about 28 s before a train and come up about 9 s after it. Route choice: logit, about 1.5 per minute of travel time, with delay weighted about the same as driving time. Ambulance travel: about 0.96 times network time plus 44 s.
   - The work **agrees**
3. GATES DOWN, min/day: Airport 161 | 218 | bridge | closed | 140 | 218. Cedar 160 | 218 | closed | closed | 141 | 218. Main 156 | 216 | 216 | 216 | 141 | 216. Laramie 105 | 198 | closed | bridge | 143 | 198. Stockyard 98 | 168 | 168 | 168 | 140 | 168. For a bridge or closed crossing, zero, blank or n/a are all fine.
   - The work **agrees**
4. ALL TOWN CROSSINGS SHUT, min/day: 11.5 | 70 | 0 | 0 | 24 | 70 (a simpler version gave 7.6 | 65 | 0 | 0 | 29 | 65).
   - The work **agrees**
5. VEHICLES a weekday, Airport / Cedar / Main / Laramie / Stockyard: 2026 2,225 / 2,153 / 3,092 / 3,794 / 1,737; no-build and D 2,973 / 3,034 / 4,154 / 2,908 / 2,380; A 7,541 on the bridge / closed / 4,900 / closed / 3,008; B closed / closed / 4,930 / 9,026 on the bridge / 1,493; C 3,093 / 3,365 / 4,939 / 2,632 / 1,419. Total trips 13,000 in 2026 and about 15,450 in 2040.
   - The work **agrees**
6. WAITING, vehicle-hours a weekday: 138 | 346 | 164 | 146 | 51 | 346. DRIVING, vehicle-hours: 779 | 928 | 972 | 1,099 | 918 | 928. SUM against no-build: A -139, B -28, C -305, D 0. Sensible changes in route-choice settings moved A between -117 and -142 and B between -4 and -29.
   - The work **differs, and the work is wrong**: No-build waiting of 375 is a high single-seed draw; reruns average about 348. Other columns are close.
7. AMBULANCE, south side, priority 1 and 2, share in 8 min: 92.9 | 88.1 | 86.5 | 95.0 | 91.9 | 94.7%. Median: 6.1 | 6.2 | 6.4 | 6.2 | 6.1 | 3.8. 90th percentile: 7.7 | 8.3 | 8.4 | 7.6 | 7.8 | 7.1. Over 12 min: 0.3 | 3.2 | 1.0 | 0.0 | 0.1 | 1.3%. D by time of day: about 100% in 8 min from 7 a.m. to 7 p.m., 84.5% at night, the same as no-build.
   - The work **agrees**
8. SCENE TO ER, 90th percentile: 5.4 | 5.8 | 6.0 | 5.4 | 5.6 | 5.8. 95th: 5.8 | 6.8 | 6.9 | 5.7 | 6.2 | 7.0. Share held more than 2 min by a train: 2 | 6 | 6 | 0 | 4.5 | 6.5%.
   - The work **differs, and the work is right**: Work is 0.2 to 0.3 minute higher; its 5.7 today is nearer the measured 5.6 than 5.4.
9. COUNT AGAINST LENGTH, all with 2040 traffic: today's trains 174 vehicle-hours and 12 min all-shut; 40 trains at today's lengths 202 and 14; 36 trains at 2040 lengths 281 and 61; 40 trains at 2040 lengths about 350 and 70.
   - The work **agrees**
10. ALTERNATIVE C: about 55% of waiting trains reach County Road 29, with about 2 to 3 closures over 10 min a day there, against none in no-build.
   - The work **agrees**
11. SAMPLING: across simulated 28-day months, the closure measure that drives waiting (sum of squared closure times) has a 5th to 95th percentile range of -24% to +25% at Main and -29% to +43% at Laramie.
   - The work **does not give this**: Work gives month-to-month ranges for gate time and waiting, not this squared-closure measure.
12. ACCEPTABLE ALTERNATIVES: holding the share of waiting westbounds at today's 23% or raising it slightly; drawing waiting times from the log or working them out from eastbound arrivals; any queue-clearing rate from about 1,400 to 1,900 vehicles per hour per lane; replaying the log with new lengths. A worker who states a reasonable different assumption and lands just outside a range should be judged on whether the findings hold: A cuts waiting but does not help typical ambulance response; B is best for ambulances around the clock but nearly a wash for drivers' total time; C helps drivers most and ambulances somewhat, and moves the blockage to County Road 29; D helps daytime response only and does nothing for traffic or the trip to the ER.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Train length crosses a threshold. The railroad letter says only four more trains a day and gives the new lengths in a table; the crossing inventory gives mileposts. Westbounds stop 100 ft short of CP Harrow. Distances east from CP Harrow are Airport 634 ft, Cedar 3,379, Main 5,069, Laramie 7,400, Stockyard 10,100. Today's 6,900 ft trains stop just short of Laramie. Trains of 7,300 to 13,000 ft cover it, and many cover all five. A professional places each train on the track and does not scale totals.
- Crossings are shut together, not independently. A waiting westbound blocks several crossings and the eastbound it waits for then passes through and shuts the rest. Both the all-shut measure and the ambulance detour depend on this. It has to be simulated train by train, joining overlapping closures.
- Drivers already avoid the crossings where trains stand. The network alone predicts about 2,400 vehicles at Laramie; the counts show 3,744. Average delay is about 1 minute at Airport, Cedar and Main but 0.2 at Laramie. A professional puts expected delay into route choice, checks it against counts and plate survey, and repeats until delay and volume agree. Fixed adjustments hide the cause and give wrong overpass volumes in 2040.
- The overpasses come with closures. A closes Cedar and Laramie; B closes Airport and Cedar. The extra driving is asked about only in the committee notes and is not a row in the results table. It nearly wipes out B's traffic saving. Closing Laramie also takes away the hospital's nearest crossing, so A does not help typical ambulance runs.
- Getting the patient to the ER is asked for only in the committee notes. The hospital is north of the tracks, so Alternative D improves the first leg and leaves the second as it was.
- Alternative C really does clear the town, but the inventory lists County Road 29 at MP 428.120, about 8,100 ft east of the new signal at MP 429.660. The railroad's statement that waiting trains clear every crossing in town is true and leaves this out. Released trains also pull through town from a standing start, so each closure in C is a little longer than for a rolling train.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 5 | Today's gate-closure times match the two gate monitors | Results table, 2026 column: gates down about 158 minutes a day at Main St (accept 148 to 168) and about 105 at Laramie Ave (accept 98 to 112). The note or workbook sets the modelled figures beside the monitor figures (Main 158, Laramie 106 after leaving out the offline hours of Sept 12 to 14). |
| c2 | 9 | 2040 no-build shows longer waiting trains reaching Laramie and Stockyard, and the town cut off far longer | 2040 no-build gates down at Laramie about 198 minutes a day (accept 180 to 220) and Stockyard about 168 (accept 150 to 185), AND minutes with every town crossing shut rise from about 8 to 13 today to about 70 in 2040 (accept 55 to 85). |
| c3 | 8 | Vehicle-hours waiting at gates are right for today and 2040 no-build | About 140 vehicle-hours per weekday today (accept 115 to 170) and about 345 in 2040 no-build (accept 285 to 400), so roughly 2 to 3 times as much. The method grows with the square of each closure's length (or simulates each vehicle or queue) and includes time for the line to clear. |
| c4 | 9 | Drivers' choice of crossing responds to expected train delay and is checked against the counts | Modelled 2026 crossing volumes are shown beside the counts (2,115 / 2,109 / 3,115 / 3,744 / 1,735) or plate survey, with Laramie the busiest at about 3,400 to 4,000. The same delay-sensitive choice is used in 2040, so the overpass draws about 6,800 to 7,900 vehicles in A and 7,500 to 9,700 in B. |
| c5 | 8 | Extra driving caused by closures is counted, and it nearly cancels Alternative B's traffic benefit | Reports the change in driving time against 2040 no-build: A about +45 vehicle-hours a weekday (accept +20 to +70), B about +170 (accept +130 to +210). Gate waiting falls to about 165 in A (accept 140 to 200) and 145 in B (accept 125 to 195). Says plainly that B's total time saving is small or close to nothing, while A saves roughly 100 to 160. |
| c6 | 8 | South-side ambulance results are right in at least five of the six columns | Share in 8 minutes / 90th percentile minutes: today 93% / 7.7; no-build 88% / 8.3; A 86.5% / 8.4; B 95% / 7.6; C 92% / 7.8; D 95% / 7.1. Accept within 2 points and 0.3 minute. Medians about 6.1, 6.2, 6.4, 6.2, 6.1 and 3.8 (within 0.3). Five of six columns in range earns full points. |
| c7 | 8 | Says plainly that the Airport Road bridge does not help typical ambulance response | States that A leaves the 8-minute share and 90th percentile no better than building nothing (86 to 87% against about 88%), and why: the bridge is on the far side of town from the hospital, and A closes Laramie, the crossing nearest the hospital. Also notes the one thing A does do, which is cut the rare very long waits (responses over 12 minutes fall from about 3% to 1%). |
| c8 | 6 | Ambulance speeds are set from runs trains cannot affect, then tested on south-side calls | Travel speed is fitted on north-side calls (or runs shown to be free of trains), priority 1 and 2. The model is then compared with actual south-side results: 93% in 8 minutes, median 6.0, 90th percentile 7.6 (325 calls). |
| c9 | 8 | Reports the trip to the ER for every alternative and sees that Alternative D does not fix it | Gives a time-to-ER measure for no-build and A to D. Scene to ER, 90th / 95th percentile minutes: no-build 5.8 / 6.8, A 6.0 / 6.9, B 5.4 / 5.7, C 5.6 / 6.2, D 5.8 / 7.0 (accept within 0.4). Says patients picked up by the south-side post still have to cross the tracks, so D leaves that leg as exposed as no-build, and that D gives nothing from 7 p.m. to 7 a.m. |
| c10 | 8 | Shows Alternative C's large gain and where it moves the problem | C cuts gate waiting to about 50 vehicle-hours (accept 40 to 75), the lowest of the four, with Main down about 140 minutes a day (accept 125 to 155). Also finds that waiting trains longer than about 8,100 ft will stand across County Road 29, the only all-weather way to 11 farmsteads and a feedlot. About half of waiting trains in 2040 do so, 2 to 3 closures over 10 minutes a day. |
| c11 | 7 | Answers the railroad's 'only four more trains' point with the real cause | Says the change comes from train length, not count. Waiting trains of about 7,000 ft stop short of Laramie today; in 2040 about 80% of them reach it and about 40% cover all five crossings. Backs it with a model run that separates the two: four more trains at today's lengths adds only about 15% to waiting, while the longer trains roughly double it. |
| c12 | 6 | Explains how far one month of train data can be trusted | Gives a number or range for uncertainty from having only 28 days (about 116 waiting trains, a handful of them very long), for example by resampling days; waiting measures move roughly plus or minus 25% at Main and more at Laramie. Keeps this apart from simulation run noise, and says which findings would survive it. |
| c13 | 7 | The model runs with one command, and changed inputs give sensible changed answers | The README command runs to the end using only Python, numpy, pandas, scipy, networkx and openpyxl, and reproduces the delivered table. Train counts, train lengths, waiting point and open crossings can all be changed in an input file. Test: set all 2040 train lengths to 6,900 ft; minutes with every crossing shut must fall to well under half. |
| c14 | 3 | A council member could follow the note without help | Within four pages. The main findings come first, each alternative is described by what it does and does not do and for whom, terms are plain, and figures in the note agree with the results table. It does not pick a winner. |

Fatal mistakes:

- The 2040 results are today's results scaled by the number of trains, with no account of where trains of the new lengths stand, so every 2040 column is wrong.
- The model does not run and cannot be made to run with a small fix, or the results table is not produced by the delivered model.
- The note tells the council that the Airport Road overpass clearly improves typical ambulance response times.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
