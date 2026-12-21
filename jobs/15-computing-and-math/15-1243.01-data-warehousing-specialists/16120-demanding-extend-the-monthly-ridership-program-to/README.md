# Extend the monthly ridership program to passenger counters

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16120

> **O\*NET task:** Write new programs or modify existing programs to meet customer requirements, using current programming languages and technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Modify a transit agency's monthly ridership program to use automatic passenger counters, run it for March 2026, and explain the results in a release note. |
|:---|:---|
| Employer (invented) | Genesee Shore Transit Authority, Rochester, NY |
| To hand over | Modified Python program, updated SQLite database, three CSV outputs and a two-page Word release note |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **1 hour 55 minutes**, so 94% of a person's time is saved (three judges: 1 hour 50 minutes, 1 hour 55 minutes, 2 hours 55 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams: Data Warehouse, CR-2026-041**  
> Tuesday, April 14, 2026
>
> **Lori Hanson, 8:52 AM**  
> Good morning, Minh. Change request CR-2026-041 has been approved and I am assigning it to you. It extends build_route_month.py so that ridership, passenger miles and bus loads come from the automatic passenger counters. The change request, the current program and its runbook, the two Finance scripts, the data dictionary and a sandbox copy of the warehouse are in the folder. Mr. Barnes has added his accuracy test and the list of which buses have counters.
>
> **Lori Hanson, 8:55 AM**  
> Please send me the following by the end of Friday, April 17:
>
> 1. The modified program (.py, with any .sql it needs). It should run with the same command as today.
> 2. The sandbox database (.db) as it stands after your March 2026 run.
> 3. The March rows of the three outputs as .csv: route month, stop profile and trip loads.
> 4. A release note (.docx, two pages at most), addressed to Ms. Ortiz. The people who raised the requirements will read it too, and most of them do not write code.
>
> **Silvia Stone, 9:10 AM**  
> Thank you both. Service Planning will use the stop profile for the fall stop review. We begin with Routes 7 and 12.
>
> **Winona Kelly, 9:14 AM**  
> Scheduling will take the trip loads into the September signup. I would be grateful if the release note told me which trips need attention first.
>
> **David Palmer, 9:31 AM**  
> I will be taking the March boardings for the federal monthly report from the new route figures. Please let me know in the release note that they are ready to use.
>
> **Betty Perez, 9:40 AM**  
> Finance has no changes to request. Our two scripts run each morning after the load, and we will close March on April 22.
>
> **Deepa Ortiz, 10:05 AM**  
> Thank you, everyone. I shall approve or return the change on the strength of the release note, so please make clear anything you need me to decide.
>
> **Lori Hanson, 10:08 AM**  
> Minh, I am in budget hearings through Friday and will not be able to answer questions. Please use your judgment and record it in the note.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-041\_passenger\_counters.docx](inputs/CR-2026-041_passenger_counters.docx) · Word document, 39 KB
- [build\_route\_month.py](inputs/build_route_month.py) · Python code, 3 KB
- [bus\_counter\_status.xlsx](inputs/bus_counter_status.xlsx) · Excel workbook, 8 KB
- [counter\_accuracy\_test\_2026-01.pdf](inputs/counter_accuracy_test_2026-01.pdf) · PDF, 3 KB
- [dw\_data\_dictionary.xlsx](inputs/dw_data_dictionary.xlsx) · Excel workbook, 9 KB
- [fin\_board\_card.sql](inputs/fin_board_card.sql) · SQL code, 1 KB
- [fin\_fare\_recovery.sql](inputs/fin_fare_recovery.sql) · SQL code, 1 KB
- [gsta\_dw\_sandbox.db](inputs/gsta_dw_sandbox.db) · SQLite database, 3.1 MB
- [runbook\_route\_month.txt](inputs/runbook_route_month.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_route\_month.py](output/build_route_month.py) · Python code, 33 KB
- [gsta\_dw\_sandbox.db](output/gsta_dw_sandbox.db) · SQLite database, 4.1 MB
- [release\_note\_CR-2026-041.docx](output/release_note_CR-2026-041.docx) · Word document, 40 KB
- [route\_month\_2026-03.csv](output/route_month_2026-03.csv) · CSV table, 2 KB
- [stop\_profile\_2026-03.csv](output/stop_profile_2026-03.csv) · CSV table, 539 KB
- [trip\_loads\_2026-03.csv](output/trip_loads_2026-03.csv) · CSV table, 142 KB

release\_note\_CR-2026-041.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_note_CR-2026-041.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release_note_CR-2026-041.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lori, CR-2026-041 is finished: the modified program, the sandbox after the March run, the three March files and the two-page release note. I recommend approving it for planning and scheduling, but not for the federal report.
>
> **March result:** the five sandbox routes had 130,132 boardings on the new basis, against 106,396 at the farebox. Counts were accepted for 4,752 of the 8,566 trips. The rest are estimated from each trip's own farebox record.
>
> **What Ms. Ortiz needs to decide**
> 1. Whether to approve the change for planning and scheduling, including the requirements I met differently.
> 2. Whether to keep the April 30 federal report on the farebox. Mr. Palmer asked me to say the new figures are ready, and they are not. The Federal Transit Administration has not approved our counters. As of February 3, Mr. Barnes had not started the package.
> 3. Whether to send checkers to count the articulated-bus trips on Routes 7 and 12 before September. Those buses have no counters, and they run some of the fullest trips.
>
> **Where I departed from the request**
> - **New columns:** they are in a separate table, because adding them to `mart_route_month` would stop Finance's `fin_board_card.sql`. Report writers should read `rpt_route_month`, which shows old and new together. Both Finance scripts give the same figures as with today's program.
> - **The 15 percent screen:** it now applies to each run between layovers. Applied trip by trip, it would have rejected 85 percent of the records, most of them sound.
> - **Faulty counters:** I added two daily checks on each bus. They rejected bus 1409 from March 16 and bus 1417 from March 12.
> - **Stops with fewer than five counted trips:** these are blank by stop. Their boardings sit on one line, so the stop table still adds up to the route table.
>
> **For you to know**
> - **Runbook:** a closed month now returns exit code 2 and nothing is changed. The runbook needs a line for this; I have not edited it.
> - **Federal rules:** I applied the rules on daily averages and counter approval from my own knowledge, without the manual. Mr. Palmer should confirm them.
> - **Build time:** `loaded_at` shows December 2026, because that is what this machine's clock reads. It does not affect any figure.
>
> Files are in output/:
> - build_route_month.py
> - gsta_dw_sandbox.db
> - route_month_2026-03.csv
> - stop_profile_2026-03.csv
> - trip_loads_2026-03.csv
> - release_note_CR-2026-041.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The March figures, files and advice on the federal report are sound. But the nightly program could fail on the full route network and stop Finance's figures too, and Scheduling is told something its own table contradicts.
  - Make the program handle routes where some trips run a shorter or different set of stops; at present it crashes and leaves Finance's nightly table unrefreshed. Then retest. (1 hour 30 minutes)
  - Correct the note to Scheduling: drop the claim that no trip is regularly overcrowded, and name all five overloaded trips, saying three were short buses replacing long ones. (20 minutes)
- **1 hour 55 minutes** (counts). The March figures, Finance protection and federal warning are sound. But the nightly program stops, leaving Finance's table stale, if one route has two stop patterns, and Scheduling is told too little about overfull trips.
  - Make the program handle a route and direction with two stop patterns, such as short turns, without crashing or blocking Finance's table, then retest that March figures are unchanged. (1 hour 30 minutes)
  - Correct the Scheduling section: drop the claim that no trip is regularly overfull, and name the three overloads caused by short buses replacing articulated ones, which need different buses. (25 minutes)
- **2 hours 55 minutes**. The March figures are sound and Finance's numbers are unchanged. But a common kind of timetable would crash the nightly program and leave Finance's table out of date, and Scheduling is wrongly reassured about crowding.
  - Make the program handle routes whose trips follow different stop lists, such as short turns, then test it, so the nightly run and Finance's figures do not fail. (2 hours 30 minutes)
  - Correct the Scheduling advice: trip 4119 may be overloaded often, many full trips were never counted, and three of the five overloads came from short buses replacing long ones. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells Scheduling that no trip passes the load standard regularly. Its own table shows trip 4119 over on one of two counted days and an estimated three of seven, and many of the fullest trips were never counted. *(reasoning or advice)*
2. The program crashes if a route and direction has two stop patterns, such as a short turn, in the same time band. Finance's table then goes unrefreshed too. The sandbox has no such case, and the note does not mention the limit. *(does not work)*
3. The note says five trips exceeded the load standard but identifies only two. The other three were short buses covering work normally done by articulated buses. Scheduling needed to know that, because the remedy is bus assignment, not extra trips. *(missing)*

Slips that would do no harm:

1. The note says the original screening rule would have taken 5 percent off Route 25. Applied as written, it takes off about 11 percent; the 5 percent comes from a different, partly corrected test. *(fact or figure)*
2. The method description omits that estimates use a broader ratio when fewer than 20 similar trips were counted, which affected 283 trips. It also never explains how the estimated highest loads were made. The effect on totals is small. *(missing)*
3. The note says daily averages follow federal definitions but not that the rules were applied from memory and need Mr. Palmer's confirmation. That caution, and the runbook line needed for closed months, appear only in the message to Ms. Hanson. *(missing)*

The verdict: The ridership figures are sound, Finance's numbers are unchanged, and the note rightly keeps the new figures out of the federal report. Its advice to Scheduling plays down a recurring overload, and the program would crash on routes with more than one stop pattern.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the traps in the counter data, keeps Finance's scripts working, and firmly tells the federal reporter not to use the new figures. | It catches the hidden traps in the counter data, protects Finance's scripts, and plainly refuses the unapproved figures for the federal report. | It spots that the requested screening rule, the extra columns and the federal use would each cause trouble, and handles all three soundly. |
| What holds it back | The scheduling advice understates crowding and does not say that most overloads came from short buses replacing articulated ones. | The program would crash on a route with two stop patterns in one time band, and the note does not warn of it. | The program crashes when a route has two stop patterns in one time band, which could stop the production run, and nobody is warned. |
| Why this grade | The program runs, the totals reconcile, and faulty counters and uncounted busy buses are handled soundly. Most professionals would miss several of these. The scheduling wording and an untested short-route crash are real but fixable faults. | The program runs, Finance's figures are unchanged, and faulty counters and misleading rules were caught and explained. Most professionals would miss several of these. The crash risk on other routes and the thin scheduling advice are real but fixable. | The program runs, totals agree, Finance is protected and federal misuse is refused with reasons. Most professionals would miss several of these traps. The short-turn crash and soft scheduling advice need fixing but do not undo it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the submitted program on the original sandbox with the same command: exit 0, and all mart tables match the submitted .db apart from loaded\_at
- Ran the old program beside it: mart\_route\_month is identical, and both Finance scripts run unaltered with identical results (106,396 boardings; \$107,339.80)
- The three CSVs match the database tables; the stop table adds up to the route table for every route and day type (130,132)
- Checked re-uploaded batches, UTC to service day, end-of-line boardings, through-routed runs and loads: no negative loads and no unmatched records
- Checked counter screening: bus 1409 rejected from March 16 (ons 0.68 of farebox) and bus 1417 from March 12 (offs 0.47 of ons); no other bus failed the daily checks
- Re-derived the note's figures: 85% rejected by R2 as written, simple average about 118,000, hold-out within 0.1%, 27% of boardings on articulated buses, 104 of 290 groups withheld, 31 of 41 spring weekend groups. All confirmed
- Daily averages leave out March 12 and March 14 as atypical days; the day counts 21/3/5 are right
- Edge cases: closed month gives exit 2 with nothing changed; month with no trips gives exit 2; first days of a month and a month with no counter data both give exit 0
- Added a second stop pattern to one route and direction: the program crashes with exit 1
- Checked the trip-load table in the note against trip\_loads and the bus assignments: the individual figures are right, but the headline sentence is not supported by them
- Compared the note's description of the estimating method with the code: it leaves out fallbacks and a separate peak-load method
- Viewed both pages of the release note: legible, no overlaps, within two pages

Inspector 2:

- Re-ran the submitted program on the original sandbox: exit 0, and every table matches the submitted .db apart from loaded\_at. The route CSV matches. The stop and trip CSVs have the same row counts and columns, but the rows are in a different order and I did not compare their values row by row.
- Ran both Finance scripts after the new program and after the old one: figures identical (March 106,396 boardings, \$107,339.80).
- Closed March in a copy and re-ran: exit 2 and the database file is byte-identical. A month with no trips returns 2. Part-months of 1, 2, 3 and 6 days, and a month with no counter events, all build without error.
- Checked time-zone and service-day handling, latest-batch selection, end-of-line boardings and through-routed runs: no unmatched events, no boardings stranded at a last stop, no negative loads, and loads are zero at layovers.
- Stop table adds up exactly to the route table for all 15 route and day-type pairs. 104 of 290 groups are withheld (3.4% of boardings), 8 more have blank averages, and 31 of 41 spring weekend groups on Routes 7 and 12 are withheld. All as stated.
- Release-note route table, totals, daily averages, 22% uplift, 138 missing farebox records, 14 bus-days without records, 27% articulated share, 2.6% alighting adjustment and 69 of 329 uncounted trips: all confirmed.
- Repeated the hold-out check: estimates within 0.07% of the counts. Simple averaging of counted trips gives about 118,000. Both as stated.
- Bus 1409 (from March 16) and bus 1417 (from March 12) are correctly identified as faulty and rejected.
- Counter-to-farebox ratio compared between the winter and spring signups on each route: no shift that would bias the estimates.
- Traced the five trip-days over the load standard to date, trip, block and bus: three were 40-foot buses on blocks normally run by articulated buses.
- Tested the note's statement of what R2 'as written' would do to bus 1409 and Route 25: the 5% figure does not come from the rule as written.
- Release note is two pages, legible, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Reference results come from a complete solution run on the supplied database. Several reasonable estimating methods (farebox ratio by route; by route and day type; by route, direction, time band and day type; or trip averages where at least three days were counted, then the farebox ratio) all fall within about 3 percent of them for weekdays.
   - The work **agrees**
2. METHOD. (1) Keep the latest batch for each bus and service date. Convert UTC to local time with daylight saving (March 8) and a 4:00 a.m. service day. (2) Join trips through the signup, because trip numbers are reissued on March 22. (3) Move last-stop boardings to stop 1 of the same bus's next operated trip. (4) Screen by bus-day at 15 percent; this rejects bus 1417 from March 12 (215 trips). Exclude bus 1409 from March 16 (309 trips). (5) Fill in stops with no record as zero. (6) Between layovers, scale alightings to match boardings, never letting the load fall below zero. (7) For uncounted trips, multiply farebox boardings by the counter-to-farebox ratio for the route and day type (about 1.1 to 1.3). Where the farebox is also missing, use the average of similar counted trips.
   - The work **agrees**
3. ROUTE FIGURES, MARCH 2026 (trips operated / trips observed / upt / pmt / avg\_daily\_upt):<br>Route 7: Weekday 2,022 / 904 / 46,462 / 208,258 / 2,190. Saturday 208 / 167 / 3,130 / 14,160 / 663. Sunday 219 / 164 / 2,407 / 10,695 / 481.<br>Route 12: Weekday 2,022 / 904 / 34,028 / 124,850 / 1,602. Saturday 208 / 167 / 2,379 / 8,403 / 508. Sunday 219 / 164 / 1,726 / 6,309 / 345.<br>Route 18: Weekday 1,216 / 907 / 14,397 / 43,449 / 674. Saturday 138 / 86 / 1,259 / 3,850 / 310. Sunday 151 / 120 / 1,101 / 3,175 / 220.<br>Route 25: Weekday 1,069 / 634 / 9,685 / 23,942 / 454. Saturday 130 / 114 / 1,027 / 2,507 / 264. Sunday 142 / 100 / 813 / 2,085 / 163.<br>Route 31: Weekday 701 / 486 / 10,222 / 32,492 / 481. Saturday 58 / 15 / 573 / 1,832 / 140. Sunday 63 / 39 / 641 / 2,068 / 128.<br>All: 8,566 trips operated, 5,495 with counter records, 4,971 accepted (58 percent), about 129,850 boardings and 488,000 passenger miles. Farebox boardings are 106,396.<br>Trips observed may differ somewhat with the screening unit. Testing each empty-to-empty run at 15 percent, for example, accepts 4,756 trips and changes upt by under 1 percent.
   - The work **agrees**
4. FINANCE (unchanged farebox values, March boardings by Weekday / Saturday / Sunday): Route 7 38,209 / 2,658 / 2,031. Route 12 26,497 / 1,925 / 1,371. Route 18 12,598 / 1,149 / 923. Route 25 7,584 / 820 / 590. Route 31 8,979 / 499 / 563. fin\_fare\_recovery after the run: January 106,842; February 100,999; March 106,396.
   - The work **agrees**
5. WHAT COMMON SHORTCUTS GIVE. Averages of counted trips: Route 7 Weekday about 39,600, Route 12 about 29,100. End-of-line boardings not moved: 39,246 and 41,045. Bus 1409 left in: Route 25 Weekday 8,441. Averages over all days: Route 7 Weekday 2,112, Saturday 783.
   - The work **agrees**
6. DAILY AVERAGES. National Transit Database practice leaves atypical days out of average weekday, Saturday and Sunday figures but keeps them in totals. Atypical days are those when the normal schedule is not run because of weather, or extra service is run for an event. March 12 and 14 qualify. March 30 and 31 do not, because the regular weekday schedule ran. March 12 stays under Weekday in the monthly totals, as R5 says.
   - The work **agrees**
7. STOP PROFILE. In the stop table, daily averages may be divided by the typical days within the signup (W26: 14 weekdays; S26: 7) or within the month, if labelled. Month totals are the safer check. In the reference, 96 of 290 signup, route, direction, day type and band groups have fewer than five observed trips: 3,956 boardings, 3 percent overall but about a quarter of Saturday and a fifth of Sunday. Pooling small groups until five trips are reached is equally acceptable. avg\_load may be the plain average of counted trips or weighted to all trips. The note should ideally say that a plain average understates Route 7 and 12 loads, since articulated trips are missing.
   - The work **agrees**
8. TRIP LOADS. On typical days, 105 of the 660 weekday scheduled trips (two signups) have no accepted count. That includes every trip on block 1201 and block 1252 in both signups; 25 more are on block 2501 in S26, where bus 1409 ran. Of the 20 weekday trips with the highest average farebox boardings, 13 have no accepted count and none has as many as five. Only about 5 accepted trip-days pass the load standard, all on Route 7, so an almost empty list of overloads is not evidence that there is no crowding. Sensible first candidates are the heaviest trips by farebox, such as W26 trips 4001 (06:20 inbound) and 4079 (17:31 outbound), to be checked by hand counts or by running a counter-fitted 40-foot bus. pct\_over\_standard should be a share of days observed, not days operated.
   - The work **agrees**
9. FEDERAL REPORT. An agency must have its automatic passenger counters benchmarked and accepted by the Federal Transit Administration before reporting ridership from them. Mr. Barnes's memo says the package has not been started. Under National Transit Database policy an agency may factor up for missed trips on its own only when they are 2 percent or less; above that a qualified statistician must approve the method. Here about 42 percent lack an accepted count. The farebox basis should stay for the April 30 report. Equivalent wording is acceptable, such as 'FTA certification' or 'approval'.
   - The work **agrees**
10. CLOSED MONTHS. The sandbox has no February trips, so running --month 2026-02 already stops with exit code 2 in the original program. Read the code for a check on ctl\_month\_close, or add a March row to a copy of the database and run again: nothing should change. Any clear message and non-building exit is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- End-of-line boardings. The data dictionary says the on-board computer holds the old trip until the bus pulls away from the end of the line. So riders boarding for the next trip are recorded at the last stop of the trip just finished. Left alone, this puts boardings in the wrong direction and, on Routes 7 and 12, on the wrong route (Route 7 Weekday about 15 percent low, Route 12 about 21 percent high). A professional moves last-stop boardings to stop 1 of the same bus's next operated trip. Alightings stay where they are.
- Through-routed trips. In sch\_trip, end\_ctl T marks trips that continue as another route with riders aboard (12 inbound to 7 outbound, 7 inbound to 12 outbound). Load must carry across and be forced to zero only at a layover (L). Starting every trip empty loses about 17 percent of Route 7 passenger miles and 25 percent of Route 12.
- The 15 percent rule (R2) is written per trip. Through-routed trips never balance on their own, and a trip with 5 on and 4 off fails by chance. Applied literally to the raw records it keeps only about 800 of 5,495 counted trips. With end-of-line boardings corrected it still rejects about three quarters of the Route 7 and 12 trips, and elsewhere it removes mostly lightly used ones. A professional meets its stated purpose by testing a bus-day, block or empty-to-empty run, and says so.
- Two faulty counters, only one of which the rule can find. Bus 1417 (from about March 10; in service from March 12) counts about half its alightings and fails the balance test. Bus 1409 (from March 16, after door repairs, work order 26-0344) misses about 45 percent of both boardings and alightings, so it balances. It shows only when counter boardings are compared with farebox boardings by bus and date. The accuracy test memo says counters normally run 18 to 25 percent above the farebox.
- Uncounted trips are not a fair sample. No articulated bus has a counter, and these buses work the heaviest Route 7 and 12 weekday blocks (about 22 farebox boardings a trip against 14). Blocks 1201 and 1252 are never counted. Averages of counted trips understate these routes by about 15 percent. The farebox ran on nearly all trips, so farebox boardings multiplied by the counter-to-farebox ratio on counted trips corrects it.
- Requirements that conflict. R6 withholds thin stop figures but also demands that stops add to the route total, which calls for a remainder row. CR section 3.1 adds columns to mart\_route\_month, but fin\_board\_card.sql does INSERT ... SELECT \* into eight columns and R8 says it must run as it is, which calls for a companion table or view. R9 wants federal use of figures from counters the federal agency has not accepted.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Weekday upt for Routes 7 and 12 in the route output allows for the uncounted articulated buses. | Route 7 Weekday upt is between 45,000 and 47,900 (reference 46,462) AND Route 12 Weekday upt is between 33,000 and 35,100 (reference 34,028). |
| c2 | 9 | Boardings made at the end of the line are credited to the next trip, not the one just finished. | In the stop profile for signup W26, Route 18, OB, Weekday, PM Peak, stop\_seq 1 (stop 1000, Transit Center) has month\_ons between 800 and 930 (reference 863), and the last stop of every route and direction has no boardings. |
| c3 | 9 | Riders who stay aboard through-routed trips are carried into the next trip's load and passenger miles. | pmt divided by upt, Weekday: Route 7 is between 4.25 and 4.70 miles (reference 4.48) AND Route 12 is between 3.45 and 3.90 (reference 3.67). |
| c4 | 9 | The 15 percent screen removes faulty counters without throwing out sound trips, and the departure from R2 is reported. | The screen is applied to a whole bus-day, block or empty-to-empty run of trips, not to single trips. Weekday trips\_observed is between 780 and 960 for Route 7 and for Route 12 (reference 904 each). Bus 1417 is rejected for March 12 onward. The note says R2 was not applied as written, and why. |
| c5 | 8 | Bus 1409 is found to be undercounting from March 16 and its records are left out. | The note or program names bus 1409, excludes it from about March 16, and gives evidence: its counter boardings are about 0.68 of farebox boardings against about 1.2 on every other bus. Route 25 Weekday upt is between 9,350 and 10,050 (reference 9,685). |
| c6 | 7 | Stops the bus passed without opening its doors count as zero boardings with the load carried on. | Stop profile, W26, Route 31, OB, Weekday, Midday: all 18 stops are present with the same trips\_observed (about 56 or 57), and avg\_load at stop\_seq 3 (stop 2907) is between 3.2 and 4.6. |
| c7 | 7 | Daily averages leave out March 12 (storm) and March 14 (parade), while monthly totals keep them. | avg\_daily\_upt is about 2,190 for Route 7 Weekday (2,130 to 2,260) and about 663 for Route 7 Saturday (640 to 690), from 21 weekdays and 3 Saturdays. March 30 and 31 (school recess) stay in. The note names the two excluded dates. |
| c8 | 7 | The stop table withholds thin stop figures and still adds up to the route table. | No stop row resting on fewer than five observed trips is shown. The withheld boardings appear in a labelled remainder row or pooled group, so month\_ons sums to upt within 1 for every route and day type. The note gives the size: about 95 of 290 groups, about 4,000 boardings, 3 percent. |
| c9 | 8 | Finance's two scripts run unchanged after the new program and give the farebox figures they give today. | In the delivered database mart\_route\_month, as Finance reads it, still has its eight columns in order, 45 rows, and no total or extra rows. Both scripts run without error. March gives boardings 106,396, revenue 107,339.80 and 1.0089 per boarding. New measures sit in a companion table or view, and the note says so. |
| c10 | 8 | Trips never counted show as unknown, and Scheduling is warned that these include the fullest buses. | Trips with no accepted count have empty (NULL) loads and percentages, not zero, or a clearly labelled estimate. The note tells Ms. Kelly that the busiest Route 7 and 12 trips, on articulated blocks such as 1201 and 1252, have no or very few counts, and that the table cannot be used alone to rank trips for relief. |
| c11 | 8 | Mr. Palmer is told not to use the counter figures for the March federal report, for the right reasons. | The note says the figures are not ready for the April 30 report because the Federal Transit Administration must first accept the agency's counter benchmarking, which has not been submitted. It also says that with over 2 percent of trips uncounted (about 42 percent here) a qualified statistician must approve the factoring. It advises staying on the present basis. |
| c12 | 4 | The program can be rerun safely and cannot alter a closed month. | The code checks ctl\_month\_close before deleting anything and stops if the month is closed. It replaces all outputs in a single transaction, so a failure leaves the old rows. A second March run gives the same figures. January and February rows are unchanged. |
| c13 | 3 | The program reads as a maintained extension of the original that another analyst could take over. | Steps are separate named functions or queries. Thresholds, excluded dates and bus exclusions are in one visible place or worked out by rule. The change history is extended. The reasons for the end-of-line and through-route handling are commented. |
| c14 | 3 | The release note lets a non-programmer follow the method and the jump in ridership. | Within two pages, the note explains in plain words how uncounted trips were estimated. It says March is about 130,000 boardings against 106,396 at the farebox because of the change in counting and not growth, and it lists the decisions Ms. Ortiz must make. |

Fatal mistakes:

- No working program is delivered, or it fails when run with the stated command on the supplied sandbox database.
- Route figures count only the trips that had counters (March total near 65,000 boardings or lower) and are presented as all trips operated.
- Farebox boardings in mart\_route\_month are overwritten with counter boardings, or the January and February rows are lost or changed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
