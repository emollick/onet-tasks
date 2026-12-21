# Build a four-day master collection route

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7390

> **O\*NET task:** Develop business methods and procedures, including accounting systems, file systems, office systems, logistics systems, and production schedules.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reset pickup frequencies for 71 used cooking oil accounts and build a four-week, four-day route with daily driver sheets that meets the company's planning standard. |
|:---|:---|
| Employer (invented) | Box Springs Renewable Oil Recovery, Riverside, CA |
| To hand over | Excel workbook with service plan, 16 daily route sheets and cycle summary |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 27) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 hours 17 minutes, in 3 goes: the first 2 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-0341**
>
> | | |
> |---|---|
> | **Organization** | Box Springs Renewable Oil Recovery, Riverside, CA |
> | **Opened** | Monday, August 17, 2026 |
> | **Requested by** | Floyd Marshall, Operations Manager |
> | **Assigned to** | Logan Mensah, Operations Analyst |
> | **Needed by** | Wednesday, August 26, 2026 |
> | **Subject** | New master route, four-day week |
>
> Mr. Mensah,
>
> Effective Monday, September 14, 2026, the used cooking oil route will move from five days a week to four, Monday through Thursday. Please prepare the new four-week master route for Truck 3. It must cover every active account and the four new accounts that begin that week, and it must follow OPS-04, Revision D.
>
> Please set each account's pickup frequency again from the pickup log. Several containers have been found overfull, and others are being pumped at about a third full. Customers may be moved to any day their access terms allow. Plan every stop at its normal volume for the cycle. Dispatch will handle the changeover from the present routes separately.
>
> Please deliver one Excel workbook containing:
>
> 1. **Service plan.** One line per account: daily rate, frequency, weekday, week or weeks of the cycle, planned gallons and percent full at pickup. Show the present day and frequency beside the new ones and mark each account that changes. Ms. Harris will send the customer notices from this list.
> 2. **Route sheets.** One for each of the 16 route days, stops in driving order with times and breaks, laid out as on Form OPS-11. Each must print on one page. Mr. Begay will drive from them.
> 3. **Cycle summary.** For each route day: stops, planned gallons, drive minutes and time back at the yard, with totals for the four weeks. Ms. Kaplan will review this before she approves the change.
>
> Attached:
>
> - Account Master, August 14
> - Pickup Log, February 2 to August 14
> - Drive Times
> - OPS-04 Route Planning Standard, Revision D
> - Form OPS-11, completed sheet for Tuesday, August 11, as a sample of the layout
>
> Respectfully,  
> Floyd Marshall  
> fmarshall@boxspringsoil.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Account\_Master\_2026-08-14.xlsx](inputs/Account_Master_2026-08-14.xlsx) · Excel workbook, 14 KB
- [Drive\_Times.xlsx](inputs/Drive_Times.xlsx) · Excel workbook, 27 KB
- [OPS-04\_Route\_Planning\_Standard\_RevD.docx](inputs/OPS-04_Route_Planning_Standard_RevD.docx) · Word document, 38 KB
- [OPS-11\_Route\_Sheet\_Tue\_2026-08-11.xlsx](inputs/OPS-11_Route_Sheet_Tue_2026-08-11.xlsx) · Excel workbook, 7 KB
- [Pickup\_Log\_2026-02-02\_to\_2026-08-14.csv](inputs/Pickup_Log_2026-02-02_to_2026-08-14.csv) · CSV table, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Master\_Route\_Box\_Springs\_2026-09-14.xlsx](output/Master_Route_Box_Springs_2026-09-14.xlsx) · Excel workbook, 80 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mr. Marshall,
>
> The new four-week master route for Truck 3 is ready as one Excel workbook. It has the service plan, the cycle summary, the 16 route sheets and a sheet showing how each rate and frequency was worked out. I rechecked the finished workbook against OPS-04 Revision D and the source files and found no exceptions. Each route sheet prints on one page.
>
> | Four weeks | New route | Present route (July 20 to August 14, from the log) |
> |---|---|---|
> | Route days | 16 | 20 |
> | Stops | 189 | 188 |
> | Drive minutes | 2,141 | 2,441 |
> | Planned gallons | 20,325 | n/a |
>
> The heaviest day is 1,470 gallons against the 1,500 limit. All 71 accounts are covered, including the four new ones.
>
> **Decision for you and Ms. Kaplan**
> - **Is it acceptable for three Thursdays to have no time to spare?** Weeks 2, 3 and 4 are planned back at 2:49, 2:50 and 2:49 PM, against the 2:50 limit. I found a second plan that is back by 2:27 PM every day for 9 more drive minutes over the four weeks. I used the shorter one because Section 9 prefers the fewest drive minutes. If you want the second plan, please decide before the notices go out, because some days and weeks would differ.
>
> **Frequencies**
> - **More often, 3 accounts:** Highlander Wings and Lincoln Avenue Fish Fry go to weekly, and Foothill Fried Pies goes to every 2 weeks. They were reaching 89% to 94% full.
> - **Less often, 8 accounts:** These were being pumped at about 27% to 36% full.
> - **Valley Medical Pavilion:** It stays weekly only because of its contract minimum. It will be about 15% full at pickup.
>
> **For Ms. Harris**
> - 43 accounts change day only, 1 changes frequency only, and 10 change both.
> - Opal Street Skate & Snack keeps its day and frequency but moves to a different week. It is marked "WEEKS ONLY".
> - I added each account's first date on the new route. Dispatch's changeover may add pickups before then.
>
> **Points to know**
> - Moreno Beach Brewhouse and Green River Grill have their first pickup on September 24, in Week 2. All four new accounts run on estimated rates, so recheck them after a few pickups.
> - Citrus Belt's rate comes from its pickups before the summer closing.
> - The routes came from a computer search. Several separate runs stopped at the same 2,141 minutes, but that does not prove no shorter route exists.
>
> The workbook is `output/Master_Route_Box_Springs_2026-09-14.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every rate, frequency, stop time, drive time, break, access window and load, and all match the company's standard. Each route sheet prints on one page, and the tight Thursdays are openly flagged for the approver.
- **Nothing** (counts). Every active and new customer is covered, and pickup rates, loads, times, breaks and access rules all check out against the company standard. The sheets print cleanly, and the tight Thursdays are openly flagged with an alternative.
- **Nothing**. I recalculated pickup rates, frequencies, gallons, drive times, breaks and access hours for all 16 days, and they follow the company standard. Every account is covered, sheets print on one page, and tight return times are openly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to use. All 16 route days meet the load, time, access and break rules, pickup frequencies match the log, and driving falls from 2,441 to 2,141 minutes. It openly warns that three Thursdays have almost no slack. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | All 16 route days recompute exactly and meet every load, access, lunch hold, break and return-time rule, with low total drive minutes. | Every one of the 16 route days follows the company's load, access, break and return-time rules, with rates and gallons that recompute correctly. | All 16 route days meet every load, time, break and access rule, with correct frequencies and low total driving time. |
| What holds it back | Three Thursdays return within a minute of the 2:50 PM limit, and the roomier alternative plan is mentioned but not supplied. | Three Thursdays return within a minute of the 2:50 PM limit, and the safer plan costing nine more drive minutes is mentioned but not supplied. | Three Thursdays return within a minute of the 2:50 PM limit, and the safer alternative plan is mentioned but not supplied. |
| Why this grade | I rechecked every rate, frequency, stop time and drive time and found no errors. All 71 accounts are covered, the driver can use the sheets as they are, and the manager is told plainly about the tight Thursdays. | I rechecked every rate, frequency, drive time, break and access window and found no error that matters. It cuts driving about 12 percent, flags the tight days honestly, and is ready for the driver, notices and approval. | I recomputed every pickup rate, stop time and drive time, and all matched and followed the company's rules. The sheets are ready to drive from, and the manager is told plainly which days are tight. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rechecking every account, pickup frequency, stop time, break, access window and load against the company's standard turned up no errors. Route sheets print on one page each, and the tight Thursdays are clearly flagged for the managers to decide.
- **Nothing** (counts). I recalculated every rate, frequency, gallon figure, drive time, break, access window and daily limit, and all matched the company's rules. All 71 accounts are covered, sheets print on one page, and the tight Thursdays are openly flagged.
- **Nothing**. I recalculated every pickup rate, frequency, stop time, break, load and drive time from the source files. All matched and met the company standard. The tight Thursdays are within the rules and clearly flagged for management's decision.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The four-week route covers all 71 accounts and meets every rule on load, access times, breaks and return time, with very low driving time. No mistakes were found, and it openly warns that three Thursdays have almost no time to spare.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 16 route days meet every access, break, load and return-time rule, with rates and frequencies correctly rebuilt from the pickup log. | All 16 routes meet every load, access, break and return-time rule when recalculated, while cutting drive time about 12% from the present route. | All 16 routes meet every load, access, break and return-time rule, and cut driving from 2,441 to 2,141 minutes despite four added accounts. |
| What holds it back | Three Thursdays return within a minute of the limit, and the roomier second plan is only described, not supplied. | Three Thursdays return within a minute of the limit, and the safer alternative plan is described but not included. | Three Thursdays return with zero or one minute to spare, and the safer alternative plan is described but not included in the workbook. |
| Why this grade | I recalculated every rate, stop time, break and drive leg and found no errors. It cuts driving by about 12 percent, the driver can use the sheets as printed, and it openly flags the tight Thursdays. | I recalculated every rate, frequency, stop time, break and route against the source files and found no errors. The sheets are ready to drive from, and the one real trade-off is put plainly to the managers. | I recalculated the collection rates, drive times, stop times and access limits and found no errors. The sheets are ready to drive from, and the manager is told plainly about the one real choice. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 71 daily rates from the pickup log and Account Master (first pickup left out, zero-gallon 'no pickup' lines ignored, Citrus Belt from pre-summer pickups, new accounts from estimates): all match.
- Re-derived frequency, planned gallons and percent full under OPS-04 Section 4, including contract minimums and the twice-a-week 4-day and 3-day volumes: all match.
- Compared names, cities, capacities, present day and present frequency, and change labels with the Account Master: all correct. Counts of 43 day only, 1 frequency only, 10 both, 1 weeks only, 12 unchanged and 4 new are right.
- Checked the present week pattern of the unchanged 2-week and 4-week accounts against the log: they keep their pattern, and only Opal Street shifts, as marked.
- Replayed all 16 route sheets minute by minute against Drive Times: every drive time, arrival, departure, stop time, gallon figure, total and return time matches.
- Checked access windows, lunch holds, no-service days, the 1,500-gallon limit and the 2:50 PM return: no violations. The early arrival at Citrus Belt in Week 2 correctly waits until 6:30.
- Checked all breaks: each starts inside its window, follows a finished pickup, and ends before that account's access closes or its lunch hold begins.
- Checked visit patterns: every account is served on the right weeks with one weekday (Monday and Thursday for twice a week), and the first dates are correct.
- Recomputed the cycle summary: 189 stops, 20,325 gallons and 2,141 drive minutes, with correct weekly subtotals.
- Recomputed the present-route comparison from the log for July 20 to August 14: 20 days, 188 stops, 2,441 minutes, as stated.
- Ran my own route search in several runs from the submitted plan: none found a plan shorter than 2,141 minutes.
- Converted the workbook to PDF: each route sheet prints on one landscape page, and the pages I viewed are legible and follow the OPS-11 layout.

Inspector 2:

- Recomputed daily rates for all 71 active and new accounts from the pickup log and Account Master (first pickup left out, NO PICKUP lines ignored, Citrus Belt taken before the summer closing): all match.
- Reset every frequency under the 80% rule and the contract minimums: all 71 match, and no container is planned above 80%.
- Checked capacity, name, city, present day and frequency, change marks, first dates and the change counts (43 day, 1 frequency, 10 both, 4 new, 1 weeks only, 12 none): all correct.
- Checked the Opal Street 'WEEKS ONLY' mark: its present pattern does fall in Week 1. Accounts marked 'No change' also keep their present week pattern.
- Re-ran all 16 route sheets minute by minute (drive times, pumping time, extra minutes, waits): every arrive, leave and return time matches.
- Tested access windows, lunch holds, no-service days, the three break windows, the 1,500-gallon limit and the 2:50 PM return: no violations.
- Matched visits on the route sheets to the weekday and weeks in the service plan for all 71 accounts: all agree, 189 stops in total.
- Checked addresses, containers and access notes on the route sheets against the Account Master: correct. The notes left off do not apply on the scheduled day.
- Recalculated the workbook in LibreOffice: cached values match, and the cycle summary totals are right (189 stops, 20,325 gallons, 2,141 drive minutes).
- Rebuilt the present-route comparison from the log, July 20 to August 14: 20 days, 188 stops, 2,441 minutes, as stated.
- Ran my own simulated-annealing search from the submitted plan (3 long runs): none found a workable plan under 2,141 drive minutes.
- Searched for a plan back by 2:27 PM every day: my short runs reached 2,168 minutes. This neither confirms nor contradicts the stated 2,150-minute second plan, which is not in the workbook.
- Checked page setup on all sheets and viewed a sample of page images: each route sheet is set to one landscape page, and the pages viewed are legible and follow the OPS-11 layout.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 71 accounts are routed: 67 Active plus 4 New (1163, 1164, 1165, 1166). The 3 Closed (1009, 1084, 1118) and 2 On call (1100, 1161) accounts are left off, per OPS-04 section 8.
   - The work **agrees**
2. Frequencies under OPS-04 sections 3 and 4: 2 accounts twice a week (1077, 1094, on Mon and Thu), 24 weekly, 32 every 2 weeks, 13 every 4 weeks. No account is within 7 points of the 80% limit at any frequency, so the result does not depend on rounding.
   - The work **agrees**
3. 11 existing accounts change frequency. More often: 1023 and 1090 (2 weeks to weekly), 1153 (4 weeks to 2 weeks). Less often: 1012, 1053, 1072, 1083, 1110, 1127, 1148 (weekly to 2 weeks), 1096 (2 weeks to 4 weeks).
   - The work **agrees**
4. 1071 Valley Medical Pavilion stays weekly because of its contract minimum; its rate of 2.25 gal/day alone would allow every 4 weeks (about 57% full).
   - The work **agrees**
5. The cycle has 189 stops (2x8 + 24x4 + 32x2 + 13x1) and about 20,325 planned gallons, an average near 1,270 a day against the 1,500 limit. Planned gallons at 1077 are 340 Mon and 255 Thu; at 1094 they are 210 Mon and 158 Thu.
   - The work **agrees**
6. The 16 accounts now served only on Friday must all move to Monday to Thursday and be marked as changed. Other day changes depend on the route chosen.
   - The work **agrees**
7. All 16 days can meet every rule: back at yard by 2:50 PM, 1,500 gal or less, access windows, lunch holds, no-service days (1079, 1099, 1106 not Mon; 1150 not Wed; 1134, 1136, 1141 not Thu), the three break windows, and the same weekday through the cycle. This was confirmed by a separate check against the input files.
   - The work **agrees**
8. Best total drive time found is 2,140 minutes for the four weeks (search runs gave 2,140 to 2,185; not proven optimal). Any route meeting all rules is acceptable; under about 2,350 minutes is strong work, and a quick feasible plan came to about 2,660.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
