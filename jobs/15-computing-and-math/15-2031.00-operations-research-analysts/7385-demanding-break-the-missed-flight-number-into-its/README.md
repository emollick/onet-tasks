# Break the missed-flight number into its parts

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › demanding assignment for O\*NET task 7385

> **O\*NET task:** Break systems into their components, assign numerical values to each component, and examine the mathematical relationships between them.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Split an air medical service's missed helicopter flights into four interacting causes, put a value on each, and build a working model with a short note. |
|:---|:---|
| Employer (invented) | Highland Rim LifeFlight Services, Nashville, TN |
| To hand over | Excel workbook with a working model and a Word note of up to two pages |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 46) |
| Left for a person after the AI | **75 minutes**, so 97% of a person's time is saved (three judges: 75 minutes, 75 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Lawson, Director, Operations Analysis  
> **To:** Brandon Riley  
> **Date:** Tuesday, February 10, 2026  
> **Subject:** Taking the missed-flight number apart for Stephen
>
> Hi Brandon,
>
> Thank you again for the ground-unit work last month. People are still quoting it.
>
> Stephen has asked a question I love and can't answer. We declined 1,075 helicopter requests in 2025. He has the decline-code pie and the four scorecard numbers (committed, aircraft, crew, weather), but nobody has ever shown him how those four fit together to produce the flights we do and don't fly. He takes next year's budget into the leadership retreat on March 5, and he wants to understand the machine before anyone asks him for money. The thread that started it is attached.
>
> Would you take it apart for him? I'm hoping for:
>
> - The path from request to completed flight, broken into its components, with a 2025 value on each one, by base and for the system.
> - What each of the four costs us in completed flights a year: on its own, in combination with the others, and as a split across the four that adds up to the whole. By "on its own" I mean as if that one thing had never stood in our way in 2025 and everything else had been as it was.
> - What one percentage point on each of the four is worth.
> - Which bases carry most of it.
>
> Please count missed patients the way CC-204 does.
>
> Two things to hand over:
>
> 1. An **Excel workbook** (.xlsx) with your working model. Stephen likes to try things, so let him change a component, for one base or all of them, and watch completed flights move. I'll want to trace your numbers back to the logs.
> 2. A **Word note to Stephen** (.docx), two pages at most. He flew for twenty years and is sharp, but he isn't a math person, and he'll read the note long before he opens the workbook. Please answer what he asks in the thread.
>
> I'm not looking for a recommendation on what to buy. That's what the retreat is for. I just want him walking in with numbers he can lean on, and knowing how hard he can lean.
>
> In the folder: the 2025 CAD export and Vincent's field notes, the aircraft, crew and weather logs, the run card, CC-204, Margaret's scorecard, and the email thread.
>
> Friday, February 20 would be perfect. I really appreciate you taking this one on.
>
> Warmly,  
> Keisha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAD\_field\_notes.txt](inputs/CAD_field_notes.txt) · text, 1 KB
- [CAD\_requests\_CY2025.csv](inputs/CAD_requests_CY2025.csv) · CSV table, 565 KB
- [CC-204\_request\_intake\_SOP.docx](inputs/CC-204_request_intake_SOP.docx) · Word document, 38 KB
- [CY2025\_availability\_scorecard.pdf](inputs/CY2025_availability_scorecard.pdf) · PDF, 80 KB
- [FW\_decline\_report\_thread.eml](inputs/FW_decline_report_thread.eml) · email, 2 KB
- [aircraft\_oos\_log\_CY2025.xlsx](inputs/aircraft_oos_log_CY2025.xlsx) · Excel workbook, 20 KB
- [base\_weather\_status\_CY2025.csv](inputs/base_weather_status_CY2025.csv) · CSV table, 298 KB
- [crew\_gap\_log\_CY2025.csv](inputs/crew_gap_log_CY2025.csv) · CSV table, 40 KB
- [run\_card\_rev11.xlsx](inputs/run_card_rev11.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Missed\_flights\_model\_CY2025.xlsx](output/Missed_flights_model_CY2025.xlsx) · Excel workbook, 5.5 MB
- [Note\_to\_Stephen\_missed\_flights.docx](output/Note_to_Stephen_missed_flights.docx) · Word document, 90 KB

Note\_to\_Stephen\_missed\_flights.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Stephen_missed_flights.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Stephen_missed_flights.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keisha,
>
> I've built the two-page note to Stephen and the workbook. The decline pie points at the wrong thing: weather cost us the most completed flights in 2025. Aircraft out of service, the biggest slice, cost about as many as crew.
>
> | | Declines coded to it | Completed flights lost, on its own | Share of the whole | One point is worth |
> |---|---|---|---|---|
> | Weather | 288 | 445 | 550 | 18 |
> | Committed | 287 | 275 | 285 | 31 |
> | Aircraft | 329 | 125 | 200 | 11 |
> | Crew | 171 | 125 | 125 | 20 |
> | All four together | 1,075 | 1,160 | 1,160 | |
>
> - **Missed patients:** there were 979, counted the CC-204 way.
> - **Stephen's question:** fixing aircraft and crew together brings back about 250 flights, half of the 500 in those two slices.
> - **Aircraft at 97 percent:** the scorecard leaves out scheduled inspections. With them counted, an aircraft was ready 89 percent of the year.
> - **Bases:** Cookeville, Jackson and Crossville carry 45 percent of the loss.
>
> **Calls I made that you should know about**
> - **Weather includes flights the decline report never sees.** About 60 launched and turned back. About 95 more come from hospital transfer calls that were never made, because those calls drop by half when a base shows RED on the portal. The 95 is inferred. On calls we actually received, weather is about 350 and still first.
> - **"On its own" follows your definition,** so every figure is a ceiling, not what a purchase would deliver.
> - **About 40 of the aircraft flights come from the Cookeville hangar accident.** The workbook can take it out.
> - **Two patients were declined, then cancelled when they called back.** I counted them as missed.
>
> **How well it ties out:** the workbook rebuilds all 1,075 decline codes from the logs and matches the scorecard. A separate minute-by-minute replay of the year came within about 15 flights on every combination. The ranges and the replay were run outside the workbook, and those cells are marked in brown.
>
> **Before it goes to Stephen**
> - The note says the inspection leads' habit of working under bad weather saves about 85 flights a year. Carlos may want to see that first.
> - The note is from "Operations Analysis" and dated February 20. Change either if you like.
> - I checked the workbook in LibreOffice, not Excel. It is about 6 MB and may take a few seconds to calculate when it opens.
>
> Files are in output/:
> - Note_to_Stephen_missed_flights.docx
> - Missed_flights_model_CY2025.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The main figures match the logs and a separate replay, and Stephen's questions are answered clearly. But one figure he could quote at the retreat is wrong, and two statements about weather would lead him to lean too hard.
  - Correct the claim that losing a point costs about 17 flights for any cause; it is nearer 25 for committed and 21 for aircraft or crew, in note and workbook. (45 minutes)
  - Say in the note that the 18 flights per weather point covers only no-fly hours, so clearing them all returns about 240 flights, not 445. (10 minutes)
  - Tell Stephen that weather's firm first place leans partly on the 95 estimated flights; on calls actually received it leads by about 350 to 275, with less certainty. (20 minutes)
- **75 minutes** (counts). The main answers are sound, traceable and clearly explained. But Stephen will quote this note in budget talks, and it misstates what losing a point costs, leaves the weather point open to misreading, and oversells one certainty.
  - Correct the claim that losing a point costs about 17 flights for any cause, in the note and workbook, and fix or flag the workbook's minus entries. (40 minutes)
  - Say in the note that weather's 18 flights per point covers only no-fly hours, which return about 240 of the 445 flights. (10 minutes)
  - Retest weather's first place without the estimated 95 flights from calls never made, then soften the "lean hard" advice to match. (20 minutes)
  - Change "hangar accident" to "ramp accident" in the note, message and workbook labels, as the maintenance log records. (5 minutes)
- **1 hour 35 minutes**. The main counts, costs, split and base figures hold up and answer the request. But the value of a point, which was asked for directly, is wrong for losses and unclear for weather, and one confidence claim is too strong.
  - Correct the claim that losing a point costs about 17 flights for any cause, in the note and workbook, and make the workbook's minus entries give the right losses. (60 minutes)
  - Say in the note that the 18 flights per weather point covers only official no-fly hours, and clearing all of those returns about 240 flights, not 445. (10 minutes)
  - Retest weather's first place without the estimated calls never made, then reword the advice to lean hard on that ranking to match. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says losing a point costs about 17 flights whichever of the four it is. Replaying the year gives about 25 for aircraft already on calls and about 21 for aircraft or crew. The workbook's minus entries understate losses the same way. *(fact or figure)*
2. The note lists weather at 445 flights lost and 18 per point without saying the 18 covers only no-fly (RED) hours. Clearing all of those returns about 240 flights; the rest is pilot refusals and flights that turned back. *(missing)*
3. The note tells Stephen to lean hard on weather ranking first because it held in over 99% of tests. That relies on about 95 estimated flights he is told to lean on lightly. Without them the lead is narrower and less certain. *(reasoning or advice)*

Slips that would do no harm:

1. In the workbook, removing the Cookeville accident and then adding aircraft points there gives too little credit. The base shows 100% ready but gains about 47 flights instead of 55, because points are still divided by the outage including the accident. *(does not work)*
2. The note, message and workbook call the Cookeville event a hangar accident. The maintenance log says the tug hit the tail rotor on the ramp. *(fact or figure)*

The verdict: The work rebuilds every 2025 decline from the logs and answers Stephen's questions clearly, with sound main figures. It understates what losing a point costs, leaves the weather point value unexplained, and sounds too sure that weather ranks first.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | about the same | about the same |
| What it does best | It rebuilds every decline from the logs and shows Stephen that weather, not aircraft, cost the most flights, including transfer calls hospitals never made. | It rebuilds every decline from the logs and shows that the decline pie points at the wrong cause, checked against a separate replay. | It rebuilds every decline from the logs, separates decline codes from true flight costs, and answers Stephen's questions plainly in two pages. |
| What holds it back | It understates what losing a point costs and tells Stephen to lean hard on a weather lead that partly rests on estimated calls. | It understates what losing a point costs, and it oversells how certain weather's first place is when part of that figure is estimated. | The note understates what losing a point costs and does not say the weather point covers only no-fly hours. |
| Why this grade | It answers every question in two pages, backed by a live, traceable workbook, and finds effects most analysts would miss. The errors touch side figures and stated confidence, not the main costs or the base picture. | It answers every question in two readable pages, with a live, traceable model. It catches hidden effects most analysts would miss. The errors touch side figures and stated confidence; the main results hold. | The main figures tie to the logs and scorecard, the live workbook works, and it finds hidden weather losses most analysts would miss. The errors touch secondary figures and how confidently weather is ranked first, not the core answer. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 1,075 decline codes from the aircraft, crew, weather and flight logs: 287 / 329 / 171 / 288, every one matches CAD
- Linked the call-backs per CC-204: 4,036 patients, 979 missed, 3,057 accepted, 2,821 completed. All match
- Recomputed the scorecard percentages and the whole-year versions (aircraft 88.8%, 94.8% outside RED, crew 94.1%) by minute. All match
- Wrote an independent minute-by-minute replay of all 15 combinations: committed 275, aircraft 122, crew 131, weather 433, aircraft+crew 251, aircraft+weather 743, all four 1,158. Agrees with the workbook within about 15
- Split across the four from my replay: 279 / 204 / 126 / 549, against their 284 / 201 / 124 / 548. Agrees
- Unheard transfer calls: 179 received under RED against about 378 expected, ratio 0.47. Agrees
- Inspection claims: 75% of scheduled hours fell under RED. Moving inspections at random loses about 91 flights, against their 85. Agrees
- Cookeville accident: 38 to 40 flights in my replay, against their 41. The outage ran 45 days. Agrees
- 172 of the aircraft and crew declines came in with the first-due base RED. Confirmed
- One point better: my replay gave aircraft about 11.5 and crew about 23.6, and committed about 25 to 27. Close to their 11, 20 and 31
- One point worse on committed: my replay gave about 27 to 28 flights lost, and 130 for five points. The workbook gives 17 and 86. Does not agree
- Recalculated the Try it sheet in LibreOffice with 12 settings: totals moved correctly and the checks held, except when the accident switch was combined with aircraft points at Cookeville
- Read both pages of the note: two pages, readable, and the chart and tables match the workbook

Inspector 2:

- Rebuilt all 4,132 uncancelled requests against the aircraft, crew, weather and committed logs: every decline code and accepting base reproduced, 0 mismatches.
- Missed patients under CC-204: 979 confirmed. 4,036 patients, 2,608 first-due, 408 second-due, 41 call-back, 3,057 accepted and 2,821 completed all tie.
- Wrote my own replay of the year. Committed 277, aircraft 122, crew 128, weather 453, aircraft+crew 250, all four about 1,200. The submission's 274 / 127 / 124 / 444 / 249 / 1,158 is in line.
- Shapley split: my 284 / 212 / 128 / 577 is in line with 284 / 201 / 124 / 548.
- Scorecard ties, 89% aircraft ready, 95% ready in non-RED hours, 75% of inspection hours under RED, and 172 of 500 code 02/03 calls under RED: all confirmed.
- Inspection timing side run (85 flights): my random-shift version gave about 94, so it is supported.
- Recalculated the workbook in LibreOffice with about 50 Try it and Assumptions scenarios. It responds and all 60 checks pass. Two problems are reported below.
- Bootstrapped the weeks of 2025 5,000 times: weather beats committed in over 99% with unheard calls included, but only about 92% on received calls.
- Replayed one point lost on aircraft and crew: about 19 to 22 flights, not 17.
- Checked note names, dates and events against the source logs: the accident location is wrong. Note is two pages and the chart is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each non-cancelled request, take the first-due and second-due base from the run card. At the received minute, test each base for: on a mission (RECEIVED\_Z to AVAILABLE\_Z of its accepted requests), aircraft log interval, crew gap interval, weather status. Rebuilt this way, all 1,075 decline codes match the logs. Pilots asked under GREEN said go 2,860 of 2,952 times (96.9%), under YELLOW 197 of 345 (57.1%), under RED never. Where the pilot was never asked, use those rates. A patient is recovered if, with the chosen component(s) removed, either base could have gone. COUNTS. 4,301 requests, 169 cancelled, 4,132 eligible, 4,036 patients, 3,057 accepted, 1,075 declined requests, 979 missed patients, 2,821 completed (92.3%). 979 x 0.923 = 903 completed flights. Codes by request: aircraft 329, weather 288, committed 287, crew 171. COMPONENT VALUES, percent of requests blocked, by first-due base: RIM-1: committed 14.3, aircraft 5.5, crew 5.2, weather RED 7.7, weather no-go 13.8; RIM-2: committed 8.1, aircraft 6.9, crew 2.0, weather RED 8.4, weather no-go 15.9; RIM-3: committed 10.2, aircraft 9.5, crew 6.0, weather RED 9.3, weather no-go 15.0; RIM-4: committed 9.7, aircraft 22.7, crew 6.9, weather RED 10.5, weather no-go 17.0; RIM-5: committed 15.1, aircraft 9.3, crew 4.1, weather RED 6.4, weather no-go 14.2; RIM-6: committed 11.5, aircraft 8.9, crew 17.1, weather RED 8.0, weather no-go 14.9; RIM-7: committed 10.7, aircraft 9.0, crew 3.2, weather RED 7.7, weather no-go 14.4; RIM-8: committed 9.6, aircraft 9.1, crew 6.7, weather RED 14.4, weather no-go 21.7; RIM-9: committed 11.3, aircraft 6.2, crew 3.2, weather RED 5.5, weather no-go 11.6; SYS: committed 11.4, aircraft 9.8, crew 6.3, weather RED 8.6, weather no-go 15.3. Calendar-hour values, committed/aircraft/crew/RED: RIM-1: 13.3/8.9/4.7/12.1; RIM-2: 7.7/10.1/3.2/13.1; RIM-3: 9.6/10.1/5.7/12.0; RIM-4: 8.9/20.0/5.0/17.1; RIM-5: 10.5/11.0/5.3/13.3; RIM-6: 8.5/9.3/13.6/11.9; RIM-7: 9.7/10.1/3.8/13.0; RIM-8: 8.2/12.7/7.4/23.6; RIM-9: 9.2/8.6/4.4/13.3; SYS: 9.5/11.2/5.9/14.4. RECOVERED COMPLETED FLIGHTS, first figure without knock-on effect, second from replaying the year with it: committed 274/274; aircraft 142/124; crew 138/129; weather 310/281; committed+aircraft 394/395; committed+crew 389/389; committed+weather 572/572; aircraft+crew 277/251; aircraft+weather 556/515; crew+weather 457/422; committed+aircraft+crew 506/508; committed+aircraft+weather 788/788; committed+crew+weather 694/694; aircraft+crew+weather 698/650; all four 903/903. ORDER-FREE SPLIT (Shapley): committed 242/267, aircraft 178/170, crew 128/124, weather 356/342. ONE-OFF. RIM-4 outage 46/38 flights, recurring aircraft 96/86. Scheduled inspections alone account for about 57 and other recurring unscheduled work about 42. If inspections had ignored the weather, about 125 fewer flights would have been completed. CREW. Open shifts about 89 flights, pilot limits about 34, the rest sickness and late relief. The Jackson pilot vacancy alone is about 38. ONE POINT: committed 24, crew 20-22, weather 18-20, aircraft 13-15 on a request basis. On calendar hours aircraft is 11-13 and crew 22-23. BY BASE, no knock-on effect, completed flights for committed/aircraft/crew/weather: RIM-1 39/7/16/36; RIM-2 20/4/1/42; RIM-3 32/14/15/38; RIM-4 44/62/17/54; RIM-5 46/17/8/35; RIM-6 43/13/51/27; RIM-7 29/9/8/43; RIM-8 31/11/14/53; RIM-9 33/11/10/34. CYCLE TIME (extra): 10 minutes off every mission returns about 15 flights a year. UNCERTAINTY. Resampling weeks gives 90% ranges of about 237-313 committed, 103-186 aircraft, 115-161 crew, 255-368 weather. ACCEPTABLE ALTERNATIVES. Treating YELLOW as always go gives aircraft 168 and crew 151; as never go, 109 and 128. Either is acceptable if stated and tested. Figures in missed patients are fine if converted to completed flights somewhere. Counting the 63 flights turned back for weather as a weather loss is acceptable if shown separately from the 903. Any simulation, replay or formula method is acceptable if it lands in the ranges.
   - The work **differs, and the work is right**: Counts, committed, aircraft and crew match. Weather is higher because it openly adds turn-backs and calls never made; without them, 288.

</details>

<details>
<summary>Complications built into the files</summary>

- Masked causes. CC-204 sections 3 and 5 show that checks stop at the first failure and only the first-due base's reason is coded. The second-due base's reason appears nowhere. A professional joins every declined request to the aircraft, crew, weather and mission records for both bases and rebuilds all the causes present.
- Aircraft downtime is timed for bad weather. This appears only by overlaying the aircraft log on the weather log (75% of scheduled hours are in RED weather), with faint clues in some remarks and in Carlos's email. Multiplying averages predicts 968 declines against 1,075 actual, which looks close, but it overstates aircraft on its own by more than half: about 240 patients against 134-154. The close total comes from two errors that offset: inspections hidden in bad weather, and bad weather hitting neighboring bases together (75% chance the second-due base is RED when the first-due is, against 14% normally).
- Single values do not add. Aircraft and weather together return about 105-111 more flights than their separate values added up. Other pairs overlap slightly. The four single values happen to add to 89-96% of the total, so the causes can look separate when they are not. An order-free split is needed.
- Committed time depends on the other three. Recovered flights occupy aircraft for about 170 minutes (interfacility) or 105 (scene), so some later requests are lost. This needs a replay of the year or a busy-fraction formula.
- One-off event. A single row in the aircraft log (WO-50710, RIM-4) produces about a third of the aircraft value. It should be separated before the figure is used for next year. By contrast, the thread says the Jackson pilot vacancy is still open, so it carries forward.
- Requests never made. CC-204 section 4 says hospitals can see base weather status live. Request rates in RED hours are about half the GREEN rate. Weather measured at request time (8.6%) therefore looks better than by the clock (14.4%), and the true weather loss is larger than any figure drawn from the request log.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Are missed patients, and the flights they represent, counted correctly? | Shows 979 missed patients (1,075 declined requests less linked call-backs), and about 903 lost completed flights after applying the 92.3% completion rate (2,821 completed of 3,057 accepted). Allow 970-985 patients and 890-915 flights. |
| c2 | 7 | Are the four component values rebuilt from the logs, not copied from the scorecard? | System share of time or requests blocked, within 1 point. At request time: committed 11.4%, aircraft 9.8%, crew 6.3%, weather RED 8.6% (15.3% including pilot no-gos). Or by calendar hours: committed 9.5%, aircraft 11.2%, crew 5.9%, RED 14.4%. States which basis is used. By-base values are shown (see answers). |
| c3 | 11 | Are the four 'on its own' values right, in completed flights a year? | Committed about 274 (245-305); aircraft about 124-142 (105-170); crew about 129-138 (115-155); weather about 281-310 (265-345). Low ends include the knock-on effect of busier aircraft, high ends do not. If given as missed patients, divide these by 0.923. |
| c4 | 7 | Does the note answer Stephen: do aircraft plus crew return both slices of the pie? | Says no. Fixing both returns about 250-277 completed flights (accept 225-310), about half the 500 declines in the two slices. The workbook also gives the other pairs: aircraft+weather 515-556, committed+weather about 572, committed+aircraft about 395, committed+crew about 389, crew+weather 422-457 (each within 10%). |
| c5 | 7 | Is there a four-way split that adds to the whole and does not depend on order? | Uses a Shapley or equivalent average over all orders. Sums to about 903 completed flights: committed 242-267, aircraft 170-178, crew 124-128, weather 342-356 (each within 10%). Explains in plain words how shared losses are divided. |
| c6 | 9 | Does it explain why aircraft is the biggest code but returns under half of it? | Finds that aircraft downtime and bad weather fall together: about 75% of scheduled inspection hours fall in RED weather, against RED in 14% of all hours (or aircraft down 47% of RED time and 5% of other time). Code 02 therefore hides losses weather would have caused anyway. Says the practice saves flights and should be kept, or that cutting code 02 by itself could mislead. |
| c7 | 8 | Is 'committed' treated as a result of the flights flown, not an independent setting? | The model or a calculation shows that recovered flights tie up aircraft and block some later requests. This trims the single gains for aircraft, crew and weather by roughly 6-13% (about 18, 9 and 30 flights). Also says that 'never committed' amounts to unlimited aircraft, so it is a ceiling. |
| c8 | 8 | Is the one-off Cookeville (RIM-4) outage separated from normal aircraft downtime? | Identifies the June 3 to July 18 tug damage (WO-50710, about 1,087 hours). Sizes it at about 38-46 completed flights (accept 33-52), leaving about 86-96 a year from recurring aircraft downtime. Says the recurring figure is the one to carry into next year. |
| c9 | 7 | Does it notice that the request log understates weather losses? | Shows requests fall when a base is RED: about 3.1 per 100 base-hours against 5.8 when GREEN, or 352 requests against about 590 expected (any estimate of 200-320 never made). Links this to hospitals seeing status on the portal. Keeps it outside the 903 total or labels it an estimate. |
| c10 | 6 | Does the note say weather losses, and pilot limits, are not targets to push on? | Says plainly that the weather figure is a ceiling set by conditions and safety, not flights to win back by accepting more or leaning on pilots' go/no-go calls. Also treats pilot duty limits as fixed by regulation, so crew gains come from cover, not longer duty. |
| c11 | 6 | Is one percentage point of each component valued in completed flights, with the basis stated? | Committed about 24 (20-30), crew about 20-23 (17-26), weather about 18-22 (15-24), aircraft about 11-15 (9-17) per point a year. Says what a point is a point of (requests or hours). Shows a crew point is worth clearly more than an aircraft point. |
| c12 | 5 | Are the bases that carry the losses named with the right cause? | Names Jackson (RIM-6) for crew, about 51 flights or over a third of all crew losses, tied to the vacant pilot line; and Cookeville (RIM-4) for aircraft, about 62, mostly the one-off outage. Allow 15%. Committed losses are spread out, largest at RIM-5, RIM-4 and RIM-6 (43-46 each). |
| c13 | 8 | Does the workbook recalculate, and does it keep the real overlap between causes? | Changing one component, for one base or all, changes completed flights through live formulas. With no change it shows 2,821. With aircraft set to perfect it adds about 124-142 (105-170), matching the analysis. A model that just multiplies four averages adds about 220-250 here and fails this test. |
| c14 | 5 | Does the note tell Stephen how far he can rely on the numbers? | Gives ranges or an equivalent measure that respect clustered outages and weather (about 103-186 for aircraft, 115-161 for crew, similar accepted). Says the aircraft and crew totals are too close to rank on 2025 alone, and names the main assumption: how pilots would have answered requests that never reached them. |

Fatal mistakes:

- Reports the decline-code counts (329, 287, 288, 171), or those counts scaled, as what each component costs in flights.
- Tells management that weather losses can be recovered by accepting more flights in marginal weather, pressing pilots on go/no-go calls, or extending pilot duty.
- Workbook holds only pasted results, with no way to change a component and see completed flights change.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
