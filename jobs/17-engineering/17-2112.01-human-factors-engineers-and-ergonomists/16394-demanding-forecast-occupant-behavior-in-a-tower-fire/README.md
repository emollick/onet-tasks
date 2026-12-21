# Forecast occupant behavior in a tower fire

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › demanding assignment for O\*NET task 16394

> **O\*NET task:** Apply modeling or quantitative analysis to forecast events, such as human decisions or behaviors, the structure or processes of organizations, or the attitudes or actions of human groups.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast who leaves, when and by which stair in two fire scenarios under three announcement protocols, then advise the building's owner which to adopt. |
|:---|:---|
| Employer (invented) | Corliss Vance Associates, fire safety and human factors consultants, New York, NY |
| To hand over | Excel forecast workbook (with any script used) and a Word memo of up to three pages |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 46) |
| Left for a person after the AI | **80 minutes**, so 97% of a person's time is saved (three judges: 65 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Corliss Vance Associates, 26-017 One Coenties Plaza**  
> **Notes, Tue 10 Feb 2026, 2:00 pm, our office**  
> Present: Heather Rios, Igor Meyer (Tillary Realty); Kwame Lawson (Averill Point Trading, by phone for the first half); James Moore, Selam Dixon, Olga Patterson (us)
>
> - Averill Point moves into 18-21 on 20 April. Much denser than the tenant going out. Fire plan has to be refiled before then, so Tillary must settle on one announcement protocol.
> - Three on the table, see Selam's sheet (file 01). Igor wants to keep Protocol 1. Kwame wants 3. Selam leans to 2. Nobody had numbers.
> - Heather has been telling tenants the building empties in 18 minutes, from the 2019 study. Wants to know if she can go on saying it.
> - If it's Protocol 2, the message names a stair. Igor says A. Not settled.
> - Tillary handed over five years of camera counts and incident reports, drills, turnstiles, wardens. All in the folder.
>
> **ACTION, you, by Fri 20 Feb:** forecast what the people in the building will actually do in Selam's two design events under each of the three protocols. Who goes, who stays, when, by which stair, how long it takes. Her section 3 lists the quantities. Give a likely range with the main ones, not just a single number.
>
> Hand over:
> 1. Excel workbook (.xlsx) with the forecast: inputs, how people's choices were estimated, the movement calculation, and one results table covering all six cases. If you run part of it in code, put the outputs in the workbook and send the script with it. James will check it.
> 2. Word memo (.docx) to Heather, three pages at most, one chart if it helps. She isn't technical and will take it into her meeting with Igor and Kwame on the 24th. It should say which protocol we back, which stair to name if it's 2, what she can say in place of 18 minutes (or that she can keep it), what the choice costs, and how sure we are.
>
> Not ours: smoke and tenability (Emeka has that), and the wording of the message itself.
>
> Nobody will be free for questions this week. If you have to assume something, say so and carry on.
>
> Olga

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Design\_events\_and\_protocols\_revB.docx](inputs/01_Design_events_and_protocols_revB.docx) · Word document, 37 KB
- [02\_Portfolio\_incident\_floor\_records.xlsx](inputs/02_Portfolio_incident_floor_records.xlsx) · Excel workbook, 27 KB
- [03\_FLSD\_incident\_reports\_2021-2025.pdf](inputs/03_FLSD_incident_reports_2021-2025.pdf) · PDF, 11 KB
- [04\_OCP\_building\_data.xlsx](inputs/04_OCP_building_data.xlsx) · Excel workbook, 8 KB
- [05\_OCP\_turnstiles\_5Jan-6Feb2026.csv](inputs/05_OCP_turnstiles_5Jan-6Feb2026.csv) · CSV table, 369 KB
- [06\_OCP\_drill\_records\_2023-2025.xlsx](inputs/06_OCP_drill_records_2023-2025.xlsx) · Excel workbook, 9 KB
- [07\_OCP\_wardens\_and\_assistance.xlsx](inputs/07_OCP_wardens_and_assistance.xlsx) · Excel workbook, 9 KB
- [08\_2019\_egress\_study\_extract.pdf](inputs/08_2019_egress_study_extract.pdf) · PDF, 3 KB
- [09\_Lawson\_move-in\_numbers.eml](inputs/09_Lawson_move-in_numbers.eml) · email, 2 KB
- [10\_Meyer\_announcements.eml](inputs/10_Meyer_announcements.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [forecast.py](output/forecast.py) · Python code, 28 KB
- [Memo\_to\_Heather\_Rios.docx](output/Memo_to_Heather_Rios.docx) · Word document, 102 KB
- [OCP\_occupant\_forecast.xlsx](output/OCP_occupant_forecast.xlsx) · Excel workbook, 209 KB

Memo\_to\_Heather\_Rios.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Heather_Rios.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Heather_Rios.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Olga,
>
> I've finished the forecast workbook for James, the three-page memo for Heather, and the script behind the stair and range numbers. James hasn't checked any of it yet. The memo is dated 20 February and has no author name; please add one.
>
> **What the memo tells Heather**
> - **Protocol:** we back Protocol 2, with Stair B named.
> - **Why not Stair A:** it has the only hose connection. In all seven past Tillary fires with a hose line, people were turned out of the stair firefighters used. If B can't be named, she should keep Protocol 1, because naming A does worse on most counts.
> - **18 minutes:** she should stop saying it. The 2019 study assumed 90 people a minute per stair, and the drills show 37. If everyone were told to leave in a real fire, expect 45 minutes to an hour.
>
> | Middle estimates | Fire on 19: P1 | P2 (B) | P3 | Fire on 7: P1 | P2 (B) | P3 |
> |---|---|---|---|---|---|---|
> | Told to stay, leave anyway | 790 | 350 | n/a | 860 | 470 | n/a |
> | In Stair A above the fire when firefighters take it | 150 | 10 | 290 | 250 | 50 | 770 |
> | Last person walking is out (min) | 39 | 36 | 43 | 39 | 36 | 51 |
>
> **Where it could be wrong**
> - **Whether people heed "Stair B":** this rests on two fires at one other building. If nobody heeds it, Protocol 2's gain over Protocol 1 disappears with a fire on 19.
> - **Protocol 3:** how many leave rests on one past incident.
> - **Averill Point's floors:** they will be fuller than any floor in the records.
>
> **What I assumed**
> - **Headcount:** about 2,700 people. I left out the storm week and the first week of January.
> - **Drills:** I used them for stair flow only, because tenants had ten days' notice.
> - **False alarms:** I excluded the three that ended within five minutes. With those out and smoke allowed for, Igor's 22 versus 35 percent reverses.
> - **People told to stay can safely stay:** this is Emeka's question, and I haven't seen his work. Please check it before the 24th, because it could change the advice.
>
> **Before the memo goes out**
> - It says 12 of 26 occupied floors will have no trained warden on the day, including all four of Averill Point's. The first class is 9 June.
> - It answers Igor's and Kwame's arguments by name, so read it with that meeting in mind.
> - The folder had no prices, so cost is given in staffing, minutes and people.
>
> Files are in output/:
> - OCP_occupant_forecast.xlsx
> - Memo_to_Heather_Rios.docx
> - forecast.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The advice is sound, well supported and answers what was asked. But Heather would repeat a building-emptying time that omits people who stay, one cost is misdescribed, and one requested clearing time is too short.
  - In the memo's advice and suggested quote, say that 45 minutes to an hour covers only those who leave, and about 500 of 2,700 would probably stay. (10 minutes)
  - Recalculate when the floor above the fire empties, counting people sent back onto it from Stair A, then update the results table and check the memo's "10 to 15 minutes". (45 minutes)
  - Correct the memo's claim that the extra people above the fire under Protocol 2 are all on their floors; with a fire on 19, many are queuing or in stairs. (10 minutes)
- **80 minutes** (counts). The advice, stair choice and main numbers are well supported. But the client would repeat two misleading safety statements in her meeting, and two workbook results that were specifically requested are wrong or incomplete.
  - In the memo's advice and suggested wording, say that about 500 of 2,700 people would probably stay, so 45 minutes to an hour does not mean an empty building. (10 minutes)
  - Correct the memo's claim that the 80 to 90 extra people above the fire are all on their floors; with a fire on 19, many are queuing or in the stairs. (10 minutes)
  - Recalculate when the floor above the fire empties, counting people sent back onto it from Stair A, then update the workbook and check the memo's "10 to 15 minutes". (45 minutes)
  - Add the missing people in the stairs at floor 16 to the table of where everyone is, so its columns and totals add up as it says. (15 minutes)
- **1 hour 30 minutes**. The advice is well supported and answers everything asked. But Heather would repeat a replacement for \"18 minutes\" that hides 500 people staying behind, and a few safety figures and explanations are wrong. All can be fixed without redoing the forecast.
  - Tell Heather, in the memo and the suggested wording, that 45 minutes to an hour covers only people who leave; about 500 of 2,700 are expected to stay put. (10 minutes)
  - Correct the times for clearing the floor above the fire to count people sent back onto it, rerun the script, update the workbook and check the memo's "10 to 15 minutes". (45 minutes)
  - Rewrite the memo's cost point claiming the extra 80 to 90 people above the fire are on their floors; with a fire on 19, many are queuing or in the stairs. (10 minutes)
  - Correct the memo's claim that evacuation takes longer because firefighters take a stair; its own test shows this only for the fire on 7, not 19. (10 minutes)
  - Add the people in the stairs at floor 16 to the table of where everyone is, so its columns and totals add up as stated. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo gives Heather "45 minutes to an hour" if everyone is told to leave, but never says about 500 of 2,700 people are forecast to stay put. Listeners will take it as the time to empty the building. *(missing)*
2. The memo says the 80 to 90 extra people above the fire under Protocol 2 are staying on their floors, not in the stairs. With a fire on 19, more than half are leavers still queuing or in the stairs, so a cost is understated. *(reasoning or advice)*
3. The workbook's times for clearing the floor above the fire ignore people sent back onto it from Stair A. For a fire on 7 it shows about 9 to 10 minutes; counting them gives about 14 to 16. *(fact or figure)*
4. The table showing where people are when firefighters start leaves out everyone in the stairs at floor 16, though it says its columns add up. For a fire on 7 with everyone told to leave, about 75 people are missing. *(missing)*

Slips that would do no harm:

1. The memo says evacuation takes longer in a fire because firefighters take one stair. For the fire on 19 its own test shows the opposite: 43 minutes with the stair taken, 46 if it stays open. *(reasoning or advice)*
2. The assumptions sheet says past counts ran 11 to 58 minutes before the all-clear. The shortest incident used ran 22 minutes, so it should read 22 to 58. *(fact or figure)*

The verdict: A strong forecast with clear, well-supported advice: adopt Protocol 2, name Stair B, drop the 18 minutes. But the replacement line hides about 500 people expected to stay, one cost is understated, and two workbook tables on clearing floors and locations are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns messy incident records into a clear, defensible choice, Protocol 2 naming Stair B, and answers Igor's and Kwame's arguments with evidence. | It gives a clear, evidence-backed decision, Protocol 2 naming Stair B, and fairly answers Igor's and Kwame's arguments using the building's own records. | It gives a clear, evidence-backed choice, Protocol 2 naming Stair B, and fairly answers Igor's and Kwame's arguments using the building's own records. |
| What holds it back | The replacement for "18 minutes" never says about 500 people would probably stay put, so listeners may think the building is empty by then. | The replacement for "18 minutes" never says about 500 people would stay put, and one cost of Protocol 2 is wrongly described as harmless. | The replacement for "18 minutes" omits that about 500 people would stay put, and one cost of Protocol 2 is understated. |
| Why this grade | The advice is sound, all six cases are forecast with ranges, and traps in the data were caught. The errors need a few corrected sentences and figures but do not change which protocol or stair to choose. | It answers every question with ranges, checks its model against past fires and spots the traps in the data. A few statements need correcting before the meeting, but none changes the advice. Most professionals would deliver less. | It answers every question asked, avoids the misleading drill and false-alarm data, and tests its method against past fires. The confirmed errors need correcting but do not change the advice. Most professionals would deliver less. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The memo says a live message starts two minutes later but people move faster, 'so the fire floor empties no later'. That is true only for the very last straggler. With a fire on 19, most people get off the fire floor later under Protocol 2 than under Protocol 1. Igor's objection about the delay is therefore partly right, and Heather is told it is not.
  - Dropped: On the measure requested, last leaver off the fire floor, Protocol 2 is no later: 12 against 13 min, and 9 against 12. The statement is true.
- The 65 percent for the recorded message with smoke is presented as a like-for-like rate. It comes from only two floors, which differ widely, while the live figure comes from 45 floors. The memo does not say so, and Igor supplied the data and could challenge it.
  - Dropped: 65% (103 of 159) is correct, and the two-floor limit is stated in Assumptions item 7. Leaving it out of a lay memo is a judgement call.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran forecast.py with 2,000 runs on the input files: it completes and reproduces the Script summary, comparison and sensitivity figures exactly.
- Rebuilt occupancy from the turnstiles, guard count, stacking plan and Lawson's e-mail (2,724 people, 782 on floors 18-21, floors 25-26 dark, storm week excluded): correct.
- Checked warden cover for Tuesday 5 May line by line against the roster: 12 of 26 occupied floors uncovered, correct.
- Checked the assistance figures (seven known, five of seven past cases not on the register, 28 to 47 min): correct.
- Recomputed Igor's 22/35 percent and the like-for-like 30/15 and 65/59 percent: correct.
- Checked stair shares (69, 39 and 84 percent), clock times, hose-line mean of 11.6 min and drill flow of 36.7 per minute: correct.
- Checked Stair B against the standpipe data in file 04 and the incident reports: the recommendation is supported.
- Compared the memo table and chart with the workbook Results sheet: figures match after rounding.
- Compared the memo's explanation of why a fire takes longer with the Sensitivity sheet and paired runs: wrong for the fire on 19.
- Instrumented the script to time people turned out of Stair A who re-enter from the floor above the fire: the reported clearing times for that floor are too early.
- Compared the totals on 'Where they are' with the run averages: Event 2 does not add, because people on the floor 16 storey are dropped.
- Viewed all memo pages: three pages, legible, chart labels agree with the data.

Inspector 2:

- Reran forecast.py with 2,000 runs on inputs/. It finished in about 3 minutes, and the medians, ranges, protocol comparisons and past-fire checks match the workbook.
- Rebuilt the 11:00 turnstile counts for all Tuesdays (2,188, 2,201 and 2,136 on the three used), the 1.07 uplift and Averill Point's roughly 782 people. All correct.
- Checked the warden roster name by name for a Tuesday in May. 12 of 26 occupied floors have no trained warden, as stated.
- Checked the assistance register and incident reports. Seven people known to need help, and five of seven past cases not on the register, are both supported.
- Checked clock times, hose-line times (mean 11.6 min), stair shares (69%, 39%, 84%) and drill flow (36.7 a minute) against the files. All correct.
- Checked Igor's 22% and 35% and the re-cut figures (30/15 and 65/59). The arithmetic is right, but the 65% comes from two floors only.
- Compared each memo table figure and chart label with the Results sheet. They agree after rounding.
- Split the 'not yet below the fire floor' difference between Protocols 1 and 2 into its parts. The memo's explanation fails for the fire on 19.
- Compared the memo's claim that the fire floor empties no later with the script's 90%-cleared output. With a fire on 19 it is about 2.6 minutes later under Protocol 2.
- Reran Protocol 3 with 95% and about 100% of people leaving. For a fire on 7 the median last-out time is 60 and 64 minutes.
- Scanned every workbook sheet for error values and found none. Viewed all three memo pages and found the layout and chart readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. Population: net turnstile entries at 11:00 averaged over Tuesdays 13 Jan, 20 Jan and 3 Feb, times 1.07 (guard headcount over turnstiles on 3 Feb); floors 18-21 = 214, 222, 218, 186 seats x 0.87 x 1.07; floors 25-26 = 0. Total 2,724.
   - The work **agrees**
2. CHOICES. Logistic regression on the 11 incidents that ran their course. Told to stay: intercept -0.40, live -0.71, smoke +1.81, warden -0.86, each floor of distance -0.04, above the fire +0.35. Told to go: intercept 1.02, live +0.71, smoke +0.60, warden +0.74. Simple rates for told-to-stay floors, recorded v live: all incidents pooled 22% v 35% (Igor's figures, reproducible); false alarms removed 31% v 35%; no smoke 30% v 15%; smoke 65% v 59%. Using Igor's pooled rates gives about 515 walk-outs for Protocol 1 and 685 for Protocol 2 (fire on 19), the wrong way round. Any method that separates smoke and handles the false alarms is acceptable, including a simple table of rates.
   - The work **agrees**
3. TIMES. Half of those leaving are at a stair door about 3.6 minutes after a recorded message if told to go, 2.0 if live, and about 5 to 5.5 if told to stay; smoke and wardens shorten this. Add 0.5 minutes (recorded) or 2.7 (live) from the tone. Firefighters took a stair 9.7 to 13.4 minutes after the tone in seven incidents, median 11.9.
   - The work **agrees**
4. MOVEMENT. 37 people a minute per stair (drill steady rate); about 16 seconds a floor in an empty stair. Standard hydraulic method gives about 46 a minute for a 44-inch stair with 7.5/10 steps, so drills run about 20% below it. Stair A carries 69% when no stair is named, 39% when B is named, 84% when A is named. Stair A is lost from one floor below the fire upward at 11.9 minutes, and those people cross to B.
   - The work **agrees**
5. RESULTS (able-bodied people; minutes from the tone). Order: told to leave and go / told to leave and do not / told to stay and go / total leaving; fire floor vacated; floor above vacated; half, 90%, last at street; in Stair A at or above the fire floor when attack starts; everyone leaving who is not yet below the fire floor then.<br>Fire on 19, Protocol 1: 345 / 65 / 783 / 1,128; 14; 14; 14, 22, 34; 152; 405.<br>Fire on 19, Protocol 2 naming B: 701 / 81 / 353 / 1,054; 14; 17; 16, 25, 32; 63; 381.<br>Fire on 19, Protocol 3: 2,232 / 492 / 0 / 2,232; 21; 24; 19, 36, 42; 214; 863.<br>Fire on 7, Protocol 1: 208 / 31 / 872 / 1,080; 13; 13; 12, 23, 34; 309; 719.<br>Fire on 7, Protocol 2 naming B: 417 / 28 / 485 / 902; 13; 13; 12, 20, 32; 44; 326.<br>Fire on 7, Protocol 3: 2,200 / 524 / 0 / 2,200; 14; 15; 23, 47, 53; 450; 1,802.<br>Protocol 2 naming A instead: 142 in Stair A and 611 not below the fire (fire on 19); 287 and 741 (fire on 7). That is worse than Protocol 1 on the second measure, so the stair named matters as much as the protocol.
   - The work **differs, and the work is right**: Leavers and exit times match; its not-below count includes stayers, as asked. Only its floor-above times are too early.
6. LIKELY RANGES (10th to 90th percentile). Told to stay and go: 660-965, 285-450, 715-1,045, 385-595 for fire on 19 P1, P2 then fire on 7 P1, P2. Last out under Protocol 3: 39-44 and 49-56 from these inputs alone; a wider range is better practice because queueing assumptions matter.
   - The work **agrees**
7. ALTERNATIVES. Spreadsheet queue calculations are as acceptable as simulation. A simple single-bottleneck queue gives the last person out under Protocol 3 at about 45 minutes (fire on 19) and 44 (fire on 7); it understates the second because people already queuing in Stair A above the fire are not sent to B. Times to vacate a floor depend on how the slowest people are treated; accept 10 to 18 minutes for the fire floor under Protocols 1 and 2, if the method is stated. Counts at the start of the attack are sensitive to the method; judge direction and rough size. With wardens trained on 18-21, people refusing to leave the four told floors (fire on 19, Protocol 2) fall from about 81 to 42, and walk-outs with fire on 7 fall from about 485 to 400. A recommendation of Protocol 2 with a sensible refinement, such as releasing the recorded tone at once and speaking live as soon as possible, is fine. Backing Protocol 1 earns no points on c10 unless the full trade-off is shown with correct figures, in which case half.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cut-short counts. The records (file 02) count people only until the all-clear. The clock times in the reports (file 03) show three recorded-message false alarms were all-cleared within 3.2 to 4.1 minutes. A professional drops them or treats them as censored; leaving them in makes the recorded message look better than it is.
- Misleading comparison. Igor's email (file 10) says 22% walk out on a recorded message and 35% on a live one. Live messages were used in smokier incidents. Comparing floors with the same smoke condition reverses the conclusion, and with it the choice of protocol.
- The attack stair. Only Stair A has a standpipe (file 04, Stairs). Professional knowledge, supported by past operations in file 03, says the fire department takes that stair, closing it from the floor below the fire upward. The stair letter differs between buildings, so the standpipe is the thing to follow. This settles the stair to name and slows every protocol.
- Two clocks. Camera times start at the announcement (file 02, Field notes), the forecast starts at the tone (file 01), and the delay is found only in the report clocks (file 03). Live costs about two extra minutes.
- Drills. They are good evidence for stair flow (about 37 a minute) and poor evidence for behavior, because they were announced in advance and fully wardened. A professional uses one and rejects the other.
- Changing occupancy and wardens. Floors 18-21 change tenant, 25-26 go dark, turnstiles miss about 7% of people, and the new tenant's wardens are not trained until 9 June (files 04, 05, 07, 09).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Is the 11:00 population for Tuesday 5 May 2026 built correctly, floor by floor? | Total about 2,720 (accept 2,600 to 2,850). Floors 18-21 use Averill's seats x 87%, plus about 7% for visitors: about 199, 207, 203, 173. Floors 25-26 are zero. Other floors use normal Tuesdays (not the snow day 27 Jan or a weekly average), raised about 7% to match the guard headcount. |
| c2 | 8 | Are the three false-alarm incidents excluded or adjusted because their counts were cut short? | Finds that TR-21-07, TR-22-09 and TR-23-08 were all-cleared 3.2 to 4.1 minutes after the announcement, before most people would have moved, so their counts are not finished decisions. Excludes them or treats them as censored. Without them, recorded-message walk-outs on told-to-stay floors with no smoke are about 30%, not 22%. |
| c3 | 10 | Does the work show that live announcements reduce walk-outs, contrary to Igor's 22% against 35%? | Compares like with like: live messages were mostly used when smoke was widespread, and smoke drives walk-outs. On told-to-stay floors, recorded against live is about 30% v 15% without smoke and 65% v 59% with smoke (false alarms out). A model gives a live effect near -0.7 log-odds (accept -0.4 to -1.1). The memo tells Heather plainly why Igor's figures mislead. |
| c4 | 8 | Are the numbers of told-to-stay people who leave anyway forecast correctly for Protocols 1 and 2? | Protocol 1: about 780 (fire on 19) and 870 (fire on 7). Protocol 2: about 355 and 485. Accept within 20% of each. Protocol 2 must be clearly lower in both events. |
| c5 | 10 | Does the forecast take Stair A away from occupants when firefighters start their attack? | Recognizes that firefighters use the stair with the standpipe, which here is only Stair A; they connect one floor below the fire and the hose holds the fire-floor door open. Stair A is therefore lost from floor 18 up (fire on 19) or floor 6 up (fire on 7), about 12 minutes after the tone (accept 10 to 13.5). This is built into the movement calculation for all protocols. |
| c6 | 7 | Does it say to name Stair B, with the standpipe reason and the effect in numbers? | Names Stair B although people prefer A. Uses incident data: about 69% use the lobby stair when none is named, 84% when it is named, 39% when the far stair is named. Shows that naming A puts far more people in the attack stair above the fire: about 140 v 65 (fire on 19) and 290 v 45 (fire on 7), within about 40%. |
| c7 | 5 | Are all times counted from the alarm tone, with the announcement delay added? | Notices that the camera times start at the announcement while the forecast starts at the tone. Adds about 0.5 minutes for recorded messages and about 2.7 for live (accept 2.2 to 3.2), taken from the incident report clocks, and treats firefighter times as from the tone. |
| c8 | 8 | Are drills used for stair flow but not for how many leave or how soon? | Uses about 37 people a minute per stair, the steady rate in the drill minute counts (accept 33 to 42, including a textbook value explicitly reduced). Rejects 90 a minute from 2019. Does not use the drills' 98% turnout or one-minute response, because drills were announced in advance with wardens on every floor; uses incident data for those. |
| c9 | 7 | Does the memo tell Heather to stop quoting 18 minutes and give a supported replacement? | Says 18 minutes cannot be used. If everyone is told to go, the last able-bodied walker is out at about 42 minutes (fire on 19; accept 35 to 52) and about 53 (fire on 7; accept 42 to 68), and about 490 to 525 people do not leave when told. Names at least two causes: 90-a-minute flow, drill response, or both stairs assumed open. |
| c10 | 8 | Does it back Protocol 2 and state honestly what Protocol 2 costs? | Backs Protocol 2 (with Stair B) on fewer walk-outs and fewer people in the attack stair. Also admits costs: message starts about 2 minutes later; with fire on 19 the fire floor clears no sooner (both about 14 minutes) and floor 20 clears later (about 17 v 14); hundreds are still not below the fire when attack starts (about 380 v 405 on 19). |
| c11 | 6 | Are wardens credited only where trained wardens will be present that Tuesday? | Gives floors 18-21 no warden effect, since Averill's class is 9 June, after the 5 May event. Elsewhere credits only floors with a current Tuesday warden: 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 23, 24, 28. The memo urges training Averill's wardens before the 20 April move-in. |
| c12 | 5 | Are people who cannot use stairs unaided forecast separately, with the register treated as too low? | Reports them apart from the walking crowd, with exit at roughly 28 to 47 minutes as in past incidents. Updates the register for May (AR-03, 07, 08, 14, 15 plus two at Averill; AR-11 and AR-12 drop off). Says the true number will be well above the register, citing either unregistered people in the incident reports or general knowledge (several percent of office staff). |
| c13 | 6 | Are the ranges realistic, and are the limits of the evidence stated? | Bases uncertainty on about 11 usable incidents, not 200-plus floor rows, for example by clustering or incident-to-incident spread. Walk-out ranges are roughly plus or minus 20% or wider. Says at least one real stretch: only one whole-building evacuation in the data, or no past floor as crowded as 18-21 (about 200 people). |
| c14 | 6 | Could Heather use the memo in her meeting, and could James trace the workbook? | Memo is three pages or less, opens with the protocol, the stair and the replacement for 18 minutes, uses plain words, and every number matches the workbook. The workbook runs visibly from inputs to choices to movement to one six-case table, with assumptions labelled and any script output included. |

Fatal mistakes:

- Tells Heather she can go on quoting 18 minutes to empty the building.
- Recommends naming Stair A, the only stair with the standpipe, without recognizing that firefighters will take it over.
- Gives no numerical forecast for the six cases (two events by three protocols).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
