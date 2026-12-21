# Build next week's propane delivery plan

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15904

> **O\*NET task:** Apply analytic methods or tools to understand, predict, or control logistics operations or processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast fuel levels in 446 customer propane tanks, then schedule next week's delivery trucks, load by load, so no tank runs low during a cold snap. |
|:---|:---|
| Employer (invented) | Crow Creek Cooperative, Cheyenne, WY |
| To hand over | Excel workbook with truck load sheets, tank forecast, transport call-in and credit-hold list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **15 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra White <swhite@crowcreekcoop.com>  
> **To:** Kathryn Friedman <kfriedman@crowcreekcoop.com>  
> **Date:** Friday, March 13, 2026, 9:41 AM  
> **Subject:** FW: bobtails week of 3/16
>
> Hi Kathryn, happy Friday!
>
> Can you put together next week's propane delivery plan? Arthur always did it on Fridays before he moved over to the grain side. His planning guide is attached and it's still how we do things.
>
> One Excel workbook please, with:
>
> - a load sheet for each truck for each day it runs, Monday to Friday. Joan prints these for the drivers, so account, address, gallons and any notes for every stop
> - the forecast for all the keep-full tanks behind it, so I can see who's getting close and when
> - a tab for Kai with how many transports to call in and which days they should land. He has to call by 3 today for Monday, so I need the whole thing by 2 if you can
> - oh, and a short list for Amy of any credit hold tanks that will need gas, so she can get on the phone
>
> It looks like it turns cold Thursday and Friday, so please go by the degree days and not by what we ran this week. I really don't want a run-out in that.
>
> Everything should be in Joan's attachments. Thank you!!
>
> Sandra
>
> ---
>
> **From:** Joan Jones  
> **Sent:** Friday, March 13, 2026, 9:18 AM  
> **To:** Sandra White  
> **Subject:** bobtails week of 3/16
>
> Sandra, here's what I have for next week. The tank export is from this morning with everything through yesterday posted. Today's stops are still out, so they show an open ticket. Monitor readings are from 6 this morning, and the degree day file has the forecast on the end.
>
> Truck 24 is in the shop all day Wednesday for its inspection, so Lucas will take 17 that day. Jesse can only drive Monday and Thursday, he's on service calls the rest of the week. Otis is here all week.
>
> Will-calls are in their own file. Two of them we promised for Monday.
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [degree\_days\_cheyenne.csv](inputs/degree_days_cheyenne.csv) · CSV table, 6 KB
- [delivery\_planning\_guide.docx](inputs/delivery_planning_guide.docx) · Word document, 39 KB
- [keepfull\_tanks\_2026-03-13.csv](inputs/keepfull_tanks_2026-03-13.csv) · CSV table, 37 KB
- [tank\_monitors\_2026-03-13.csv](inputs/tank_monitors_2026-03-13.csv) · CSV table, 2 KB
- [trucks\_zones\_plant.xlsx](inputs/trucks_zones_plant.xlsx) · Excel workbook, 8 KB
- [will\_call\_orders.xlsx](inputs/will_call_orders.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Propane\_Delivery\_Plan\_Week\_of\_2026-03-16.xlsx](output/Propane_Delivery_Plan_Week_of_2026-03-16.xlsx) · Excel workbook, 221 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The plan for next week is ready as one workbook: a summary tab, 12 one-page load sheets for Joan to print, the keep-full forecast, and tabs for Kai and Amy. I followed Arthur's guide and the forecast degree days. Every tank that has to go is on a truck in time, and so are all 12 will-calls.
>
> **Kai, before 3 PM today:** call in three transports, to land Monday, Wednesday and Thursday.
> - Three is the fewest that keeps the plant above 12,000 gallons.
> - Monday's isn't strictly needed that early, but on these days any one of them can be a day late and we still stay above the floor.
> - This all rests on Kai's estimate of 21,000 gallons on hand Monday.
>
> **Amy:** two credit hold tanks will need gas. Neither is on a truck.
>
> | Account | Address | Reaches 20% | Release needed by |
> |---|---|---|---|
> | 29312 | 1373 Whitney Rd | Wed 3/18 | End of Monday |
> | 40089 | 4781 Yellowstone Rd | Sun 3/22 | End of Thursday |
>
> **Trucks:** each truck runs one load a day, 95 stops and 28,764 gallons for the week. There is time left every day for a call-in. The longest day is Truck 24 to Chugwater on Thursday, at 481 of 525 minutes.
>
> **Run-outs:** seven tanks will be at 20% or less Monday morning, the lowest at 16%. All seven are on Monday's trucks. If the plan runs as written, no other active keep-full tank gets down to 20% through Tuesday 3/24.
>
> Please watch two things:
> - **Today's stops:** I counted all 21 open tickets as filled. If any get missed, they have to be added to next week, and six of them were already at 20–25% this morning.
> - **Account 47330 (East Cheyenne):** it is using about 21% more than its K-factor says. It isn't on a truck. At its actual rate it would be near 19% on 3/24, so someone should check its monitor Thursday.
>
> If the weather changes, update the shaded numbers on the Degree Days tab. The forecast, gallons and transport totals recalculate, and the summary tab shows any tank that no longer makes its day. Stops don't move on their own.
>
> The workbook is `/work/output/Propane_Delivery_Plan_Week_of_2026-03-16.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every tank forecast and checked every stop, load, promised date and plant balance against the source files. All matched, nothing was missed, and the sheets print cleanly for drivers.
- **Nothing** (counts). I recalculated all 446 tank forecasts and they match. Every tank running low and every promised order is on a suitable truck in time, loads fit, and the supply call-in and credit list are right. Sheets print cleanly.
- **Nothing**. I recalculated every tank. All that need gas are on a suitable truck in time, promised orders are met, loads and hours fit, and the supply calls and credit list are right. The sheets are ready to print.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan is ready to use. All 74 tanks that must be filled and all 12 customer orders are on a truck in time, within load and driver-hour limits. The three transports and two credit holds check out, and no errors were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 74 must-go tanks and 12 will-calls are on a suitable truck by their deadlines, with correct gallons and loads within limits. | All 74 tanks that must be filled, and all 12 customer orders, are on a suitable truck in time, with correct gallons. | Every tank that must be filled is on a truck in time, with correct gallons, legal loads and a transport schedule that survives a late delivery. |
| What holds it back | A monitored tank burning faster than forecast (47330) is only flagged for checking, not added to a truck, despite the worry about run-outs. | The tank past 20% on its actual usage is flagged for a Thursday check rather than simply added to a truck with spare time. | Loads run nearly full, with little room to add released credit hold tanks or missed Friday stops without a second run. |
| Why this grade | I rebuilt the forecast from the source files and every must-go tank, date and gallon figure matched. The load sheets print cleanly, the transport call-in is clear and workable, and the credit list gives Amy usable deadlines. | I recalculated the forecast and found no missed, late or wrongly sized deliveries. Load sheets are ready to print, the transport and credit lists can be acted on today, and it warns of risks most planners would miss. | My recalculation matched: all 74 urgent tanks are delivered on time, and all 12 promised orders are covered. Driver sheets print cleanly, and the transport and credit tabs can be acted on immediately. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every tank. Every tank that must be filled is on a suitable truck in time, with correct gallons. Transport dates and credit list hold up. The faults only matter if the forecast changes later.
- **Nothing** (the middle answer). I recalculated every tank: all that need gas are on a suitable truck in time, with correct gallons. Transport and credit lists hold up. The two known faults matter only if the forecast changes, and the plan is right today.
- **Nothing**. I recalculated every tank: all 74 needing gas and all 12 customer orders are on a suitable truck in time, with correct gallons. Transports and credit list hold up. The faults only matter if the weather forecast changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. On all 12 load sheets, replace the typed labels for keep-full tanks with formulas reading each tank's status from the Forecast tab, then test with colder weather.
- **15 minutes** (counts). Replace the 83 typed labels on the 12 load sheets with a formula pulling each tank's live status from the Forecast tab, then test it with a colder forecast.
- **20 minutes**. Replace the typed labels for regular tanks on all 12 load sheets with formulas reading each tank's live status from the Forecast tab, then test with colder weather.

### Confirmed mistakes

Mistakes that matter:

1. The "Must-go" and "Top-off" labels on the load sheets are typed in and never update. If the forecast turns colder, a tank that becomes a must-go (24836, for example) still prints as a top-off the driver may skip, and nothing warns of this. *(does not work)*

Slips that would do no harm:

1. The message says the summary tab shows any tank that no longer makes its day after a weather change. It shows only a count, such as "75 of 77". The tanks are identified only in the Forecast tab's Status column, which the message does not mention. *(wording)*

The verdict: The plan is sound on the current forecast: every tank that must be filled and every promised order is on a suitable truck in time, and the transport and credit lists are right. Its weak spot is updating for colder weather, when load sheet labels go stale.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 74 tanks that must be filled, and all 12 promised orders, are on a permitted truck in time, with correct gallons. | Every tank that must be filled is on an allowed truck in time, with correct gallons, on clean one-page sheets drivers can use. | Every tank that needs gas is on a suitable truck in time, with correct gallons, drive times and transport days throughout. |
| What holds it back | The must-go and top-off labels on driver sheets are typed in, so a colder forecast could leave an urgent tank marked as skippable. | Must-go and top-off labels on the driver sheets are typed in, so a colder forecast could leave an urgent stop marked as skippable. | Must-go and top-off labels are typed in, so a colder forecast could leave a needed stop marked as one the driver may skip. |
| Why this grade | My own recalculation matched every planned tank, gallon figure and deadline. The sheets print cleanly, and the transport and credit lists are ready to act on. The fixed labels matter only if the forecast changes. | I recalculated the forecast: all 74 urgent tanks are scheduled in time, with correct gallons. Transport timing allows for a late truck, and the credit list is right. The label fault matters only if the weather forecast changes. | I recalculated the forecast and found all 74 urgent tanks scheduled on time with correct gallons. Printable sheets, transport calls and the credit list are ready to use. The fixed labels matter only if the forecast changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the forecast for all 446 tanks from the CSVs (monitors within 3 days, otherwise last delivery). The 425 tanks without an open ticket match the Forecast tab every morning 3/13-3/24. The 21 open tickets start at 80%, per the guide.
- Must-go list: I get 74 active tanks at 20% or less by Tue 3/24 with no open ticket. All 74 are on a load by their deadline, with none late, missing or duplicated.
- All 95 stops: account, site, address, zone, tank size, arrival % and gallons match inputs to the gallon. No hold or open-ticket tank is on a truck.
- Notes and access: every tank note carries onto its load sheet. The one TRUCK 17 ONLY stop (42879) is on truck 17.
- Will-calls: all 12 are on a truck on or before the promised day, with correct FILL or ordered gallons.
- Loads: all are within 2,600 / 1,900 gal, zone pairs are neighbors, and drivers and truck days match the schedule (24 in the shop Wed, Jesse Mon/Thu only).
- Load times: recomputed the two-zone loads, including the longest day at 481 min. All are under 525.
- Top-offs: all are at 35% or less on the day. Where a lower tank was skipped on the loads I checked, it would not have fit in the room left.
- Transports: the day-by-day walk matches. Two are not enough, three (Mon/Wed/Thu) works, and any one a day late still ends above 12,000 (lowest 12,193).
- Credit holds: only 29312 (Wed 3/18) and 40089 (Sun 3/22) reach 20%. 48664 is at 21.9% on 3/24. The deadlines are right.
- 47330 claim: the monitor shows 40.3 points used against 33.3 forecast (21% over), which gives about 19% on 3/24. Correct.
- Raised the degree days by 10 a day from 3/16 and recalculated: the forecast, gallons, transports and check counts all update.
- Looked at the summary, a load sheet and the first forecast page as printed: all readable, and the load sheet fits one page.

Inspector 2:

- Rebuilt the forecast for all 446 keep-full tanks for 12 mornings from the raw files: every cell matches the Forecast tab
- Must-go list: 76 tanks reach 20% by Tue 3/24 (74 active, 2 on credit hold). All 74 active tanks are on a truck by the required day
- Gallons for every keep-full stop match 80% less the forecast level on the delivery morning
- All 12 will-calls: gallons, address, zone and promised day match the order file, and all are on time
- Load limits, neighbor-zone rule, driver and truck schedule, and Truck 17 only notes: no violations
- Minutes for all 12 loads recalculated from the zone table: all match, longest is 481 of 525
- Top-offs: all at 35% or less, and the skipped lower tanks would not have fit in the room left
- Transports: daily walk gives 3 loads, ends of day 22,571 / 17,081 / 21,193 / 22,766 / 17,236. The one-day-late figures and the Tue/Thu/Fri alternative also check
- Credit holds: 29312 reaches 20% Wed 3/18 and 40089 Sun 3/22. The other 8 stay above 20%, lowest 21.9%
- Message claims check: 21 open tickets, six at 20-25% today, seven tanks at 20% or less Monday, 47330 using about 21% more than its K-factor
- Every stop note in the tank export and the will-call file is carried onto the load sheets
- Changed the degree days and recalculated: forecast, gallons, transports and check counts update. The Why labels on the load sheets do not
- Viewed the summary, sample load sheets, Kai, Amy and will-call pages: readable, and each load sheet prints on one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Degree days: 79 for Fri-Sun 3/13-3/15 and 281 for Mon 3/16 through Mon 3/23 (30, 26, 33, 46, 46, 40, 32, 28), read from the forecast rows. Both feed the Tuesday 3/24 morning level.
   - The work **agrees**
2. Must-go tanks: 74 of the 415 schedulable keep-full tanks (446 rows less 21 open tickets and 10 credit holds) reach 20% or less by the morning of 3/24. By zone: N 17, W 13, B 9, C 8, E 8, P 7, G 6, S 6.
   - The work **agrees**
3. Must-go deadlines: 7 by Mon, 3 by Tue, 9 by Wed, 11 by Thu, 44 by Fri (last workday before the day the tank reaches 20%). The seven Monday tanks are accounts 20658, 22446, 26603, 35450, 40153, 40884 and 45744, already at 16.2% to 19.7% Monday morning.
   - The work **agrees**
4. Gallons: the 74 must-gos take about 23,300 gal if each is filled to 80% on its deadline day (about 22,000 if all were filled Monday). The 12 will-calls add 3,368 gal, so the required minimum is about 25,400 to 26,700 gal before any top-offs.
   - The work **agrees**
5. Monitors: the 3/13 readings replace the K-factor estimate and change six outcomes. 15647-1 and 20432-2 drop off the must-go list; 16432-1, 25262-1, 35450-1 and 38132-1 reach 20% on a different day. The two monitors last heard from on 2/24 (11913-1 and 41578-1) are ignored.
   - The work **agrees**
6. Credit holds for Amy: account 29312 reaches 20% on Wed 3/18 and account 40089 on Sun 3/22. The other eight holds stay above 20% through 3/24.
   - The work **agrees**
7. A complete plan fits: one checked plan has 14 loads, 117 stops (74 must-go, 12 will-call, 31 top-off) and about 32,500 gal, with every load within its truck limit and the longest driver day at 519 of 525 minutes. Must-go account 42879 (zone W) has to ride on truck 17, which runs Mon, Wed and Thu only. Other valid plans will differ.
   - The work **agrees**
8. Transports: 3 loads (27,000 gal) for any plan between about 25,000 and 34,000 gal, since 21,000 on hand + 27,000 - deliveries - 2,000 dock sales must be at least 12,000 on Friday night. One has to land Monday if Monday's bobtails load more than 8,600 gal. For the checked plan Mon, Tue, Thu works, with day-end levels of 18,438, 20,397, 15,517, 18,969 and 13,454; leaving Tuesday without one would end that day at 11,397, under the floor.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
