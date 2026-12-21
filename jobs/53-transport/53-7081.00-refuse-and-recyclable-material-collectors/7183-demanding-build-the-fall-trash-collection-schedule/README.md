# Build the fall trash collection schedule

[All jobs](../../../README.md) › [Transport](../../README.md) › [Refuse and Recyclable Material Collectors](../README.md) › demanding assignment for O\*NET task 7183

> **O\*NET task:** Organize schedules for refuse collection.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a new weekly route schedule and a Labor Day week schedule for a small trash cooperative, with a list of changed days and a one-page memo. |
|:---|:---|
| Employer (invented) | Smith Creek Merchants Sanitation Cooperative, Norfolk, VA |
| To hand over | Excel workbook of route sheets and changed days, and one-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 35 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 2 hours 7 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#routes**, Wednesday, August 19, 2026
>
> **Stephanie Kaplan** 8:41 AM  
> Good morning! First, thank you for sorting out Monday's mess in Ocean View. You saved us. Second, I have a big one, and you're the person I trust with it.
>
> **Stephanie Kaplan** 8:43 AM  
> We need a new collection schedule starting Monday, August 31. The transfer station changes its hours that day, school comes back, and five new members start. I don't think the March schedule can take all that.
>
> **Abigail Hollis** 8:46 AM  
> Five! I told every one of them August 31 😊 The sign-up sheets are in the folder, with what each of them asked for. The pickup log and scale tickets for the last six weeks are in there too.
>
> **Stephanie Kaplan** 8:50 AM  
> Here's what I'd love to have by Friday:
>
> 1. One Excel workbook. Start with the regular week, as route sheets the crews can drive from: each truck, each day, the stops in order with times and pounds, the dump runs, and who is on the truck. Then the same for Labor Day week. We're closed Monday, September 7.
> 2. In the same workbook, a list of every member whose days are changing, old days and new, so Abigail can write to them. Please put what the new members are getting in there too.
> 3. A one-page Word memo to me that I can forward to Pamela Burton and the board. What you decided, why, and what you need from me.
>
> **Stephanie Kaplan** 8:54 AM  
> And my wish list. The crew has been asking for Saturdays off all summer, and I would so love to say yes. If we can't get all the way to Monday to Friday, show me how close we can get. Keep everybody else on the days they have as much as you can, because people get attached to their days. And Zach is itching to get out of the yard and onto a truck, so please find him a spot if you can.
>
> **Abigail Hollis** 8:57 AM  
> He asks me about it every single morning.
>
> **Stephanie Kaplan** 8:59 AM  
> It has to work with the two packers and the crew on the roster. There's no money for another truck or another hire this year. Holler if you get stuck on the wording, but the routes are yours. You know them better than anyone. Thank you, truly! ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [crew\_roster.xlsx](inputs/crew_roster.xlsx) · Excel workbook, 6 KB
- [drive\_times.xlsx](inputs/drive_times.xlsx) · Excel workbook, 6 KB
- [fleet\_sheet.docx](inputs/fleet_sheet.docx) · Word document, 37 KB
- [llewellyn\_day\_school\_2026-08-17.eml](inputs/llewellyn_day_school_2026-08-17.eml) · email, 1 KB
- [member\_accounts.xlsx](inputs/member_accounts.xlsx) · Excel workbook, 13 KB
- [member\_service\_rules.docx](inputs/member_service_rules.docx) · Word document, 37 KB
- [new\_member\_signups\_aug2026.pdf](inputs/new_member_signups_aug2026.pdf) · PDF, 10 KB
- [pickup\_log\_2026-07-06\_to\_08-15.csv](inputs/pickup_log_2026-07-06_to_08-15.csv) · CSV table, 72 KB
- [route\_schedule\_eff\_2026-03-02.xlsx](inputs/route_schedule_eff_2026-03-02.xlsx) · Excel workbook, 19 KB
- [scale\_tickets\_2026-07-06\_to\_08-15.csv](inputs/scale_tickets_2026-07-06_to_08-15.csv) · CSV table, 10 KB
- [transfer\_station\_notice\_2026-11.pdf](inputs/transfer_station_notice_2026-11.pdf) · PDF, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Collection\_schedule\_eff\_2026-08-31.xlsx](output/Collection_schedule_eff_2026-08-31.xlsx) · Excel workbook, 92 KB
- [Memo\_new\_schedule\_2026-08-31.docx](output/Memo_new_schedule_2026-08-31.docx) · Word document, 38 KB

Memo\_new\_schedule\_2026-08-31.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_new_schedule_2026-08-31.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Stephanie, the new schedule is ready to start August 31. I've made the workbook and a one-page memo you can forward. It works with both packers and the five-person crew, and all five new members start that week. **Member letters must go out Monday, August 24, so I need your yes by that morning.**
>
> **Your wish list**
> - **Saturdays:** We can't get to Monday to Friday yet, but we can cut Saturday to one truck and two people, done about noon. Each person works two Saturdays in five. Twelve members' containers would overflow by Monday without a Saturday pickup. To fit the work in, everyone clocks in at 5:00, about 15 minutes earlier than now.
> - **Keeping people's days:** Seven of our 45 members change days. Llewellyn Day School goes back to its school-year service, and the other 37 stay put.
> - **Zach:** Not yet. He's 17, and child labor rules keep anyone under 18 off a truck. He can start as a helper Monday, November 16.
>
> **New members not getting quite what they asked for**
> - **Food Hall:** Saturday replaces Tuesday, because the weekend won't fit in their containers.
> - **Brewery:** Tuesday and Friday, because the grain isn't ready until 4 pm on brew days.
> - **Crab company:** I planned two pickups a week instead of one. The crew skips the Thursday stop until the owner signs for it.
>
> **Labor Day week:** Most members' days shift, so Abigail should put those in the same letter. Nine members get their Friday, September 4 pickup on Saturday the 5th, so both trucks work that day. Darnell goes about 3 hours over 40 the following week.
>
> **What I need from you, besides your yes**
> 1. Albert's medical card runs out September 4. The plan needs him driving again from September 16.
> 2. The crab company owner's signed OK for two pickups.
> 3. A check that all five new members have containers on site. Our yard has none until mid-October.
> 4. A T6 inspection date before the end of November.
>
> **Before you forward or share anything**
> - The memo names Albert's medical card and Zach's age, so take those lines out if the board doesn't need them.
> - The "Hours and notes" tab is for the office, not the crew.
> - Pounds and drive times for the new stops are my estimates. I'd check them in the first two weeks.
>
> Files are in /work/output:
> - Collection_schedule_eff_2026-08-31.xlsx
> - Memo_new_schedule_2026-08-31.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every stop meets the members' time and truck limits, and pickup counts match what they pay for. The unmentioned heavier Monday load happens only if the crab company declines, and still plans under the legal limit.
- **Nothing** (counts). Routes, crews, dump times, member changes and the memo fit the rules and the records. The one unmentioned point, a heavier Monday load if the crab company declines a second pickup, still stays within the legal weight.
- **Nothing**. Stops, pickup counts, access times, loads and dump hours all check out against the files. The unmentioned heavier Monday load would still be legal, and the routes and the decisions asked for stay the same.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says the larger truck's loads stay about 900 lb under its legal weight. Until the crab company approves a second pickup, Monday's first load would be about 950 lb heavier than shown, leaving only about 300 lb. Neither file mentions this. *(reasoning or advice)*

The verdict: A dependable schedule crews can drive from: loads are legal, trucks reach the transfer station in time, and Saturday drops to one truck with clear reasons. Its one gap is an overstated weight margin on Monday if the crab company takes only one pickup.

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
| What it does best | Drivable route sheets that respect truck weights, the new station cutoff, driver limits and container capacity, with real pounds from the scale tickets. | Every truck, day and stop is planned from real weights, so loads stay legal, trucks beat the new closing time, and few members change days. | Route sheets crews can drive from, with loads, dump times, crew limits, container fill and Labor Day all worked out from the co-op's own records. |
| What holds it back | It never says Monday's first load runs about 950 lb heavier if the crab company stays at one pickup. | It never warns that Monday's first load runs about 950 pounds heavier until the crab company approves its second pickup. | It does not warn that Monday's first load runs closer to the legal weight if the crab company takes only one pickup. |
| Why this grade | Everything asked for is there and usable. It catches the traps most would miss: overweight loads, Zach's age, Albert's expiring medical card and overflow without Saturdays. The one gap still leaves the truck legal. | Crews could drive from these sheets and Abigail could write her letters from the lists. It catches the overweight truck, licence limits, booked leave and Zach's age, which many professionals would partly miss. The one slip is harmless. | Everything asked for is there and usable. It catches the hidden problems: Zach's age, Albert's expiring medical card, overweight loads, earlier closing and booked leave. It also shows why one Saturday truck must stay. The only slip is small. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Routes, crews, member days and truck weights hold together, and the memo is clear. If the crab company refuses a second pickup, Monday's truck runs closer to its limit than stated but stays legal.
- **Nothing** (the middle answer). Routes, crews, dump times and member lists fit the rules and the new station hours. If the crab company takes one pickup, Monday's truck runs closer to its limit but is still planned legal.
- **Nothing**. Routes, times, crews, access limits and pickup counts hold up against the records. The crab company gap only matters if its owner refuses a second pickup, and the truck would still be within its legal weight.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Plan Monday's crab stop at the full week's 3,450 lb until the owner signs, shift a stop or add a dump run, then update times, hours and weights.
- **35 minutes** (counts). Plan Monday's crab stop at about 3,450 lb until the owner signs, move one stop to the smaller truck, and update both route sheets, the weekly summary and the memo.
- **45 minutes**. Plan Monday's crab pickup at the full week's weight, shift a stop or add a dump run to keep 900 lb spare, then update times, hours and memo.

### Confirmed mistakes

Mistakes that matter:

1. Crews skip the crab company's Thursday pickup until its owner signs, but Monday's sheet omits that extra 950 lb. The big truck would then be about 300 lb under its legal weight, not the 900 lb or more the memo promises. *(reasoning or advice)*

The verdict: A strong, usable schedule: routes meet the access times, legal weights, dump hours and crew limits, and Saturday drops to one truck. Its one real gap is not warning that Monday's first big-truck load runs close to the legal limit if the crab company gets one pickup.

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
| What it does best | Its routes fit the new dump hours, truck weights, driver limits and booked leave, with timed, weighed stop sheets crews can drive from. | It builds drivable, legally loaded routes from the real logs, moves only seven members, and catches the license, medical card, age and scale-hour limits. | Drivable route sheets built from real scale weights, respecting truck limits, licence restrictions, leave, dock times and the new dump hours all at once. |
| What holds it back | If the crab company's Thursday stop is skipped, Monday's big-truck load runs about 950 lb heavier than the sheet shows, leaving a thin margin. | Monday's sheet leaves out the crab company's extra 950 lb if Thursday is skipped, so that load runs closer to the limit than the memo promises. | If the crab company gets only one pickup, Monday's big-truck load rises about 950 lb, and neither the route sheet nor the memo says so. |
| Why this grade | Everything asked for is there and usable. It catches hidden problems such as overweight trucks, a licence restriction, an expiring medical card and an underage helper. The one confirmed mistake narrows a safety margin but keeps the truck legal. | Crews could drive from these sheets, and the one-page memo is ready to forward. It handles overweight trucks, earlier dump hours and Labor Day better than most would. The one confirmed slip still leaves the truck legal. | Everything asked for is there and usable, including traps most planners would miss, such as overweight loads, an expiring medical card and an under-age helper. The one unflagged Monday load still stays within the legal limit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 24 route sheets in code. Arrival and leave times, GPS drive times, dump durations, running loads and day totals all check, except 1 to 3 minutes of harmless slack.
- Site rules hold on every stop: gone-by and not-before times, dock hours, school bus loop and T6-only sites. Paper Stock hours, scale cutoffs (at least 20 minutes early), meal by the sixth hour and the 10-hour day also hold.
- Pickup counts match the contracts and sign-ups for all lines. The one exception is the crab company at two instead of one, which is clearly flagged.
- Compared with the March schedule, seven current members change days and the school returns to three pickups. The Day changes and Labor Day days tabs match the route sheets.
- Pounds and fills were rebuilt from the log and scale tickets. Loose-yard weights, container fills and the 13 to 27 percent overflow for twelve members hold up.
- Planned loads are under 54,000 lb (T4) and 33,000 lb (T6) using the heaviest tare on the tickets. Cardboard loads are under pack-out limits.
- Memo facts check against the log and tickets: 22 of 48 T4 loads overweight, four of six Tuesdays after 2:00, about 156 crew hours now against 169 planned, and ten dock waits at Campostella.
- Crew rules hold: Darnell's E restriction, Albert's September 4 card expiry, booked leave, Zach's 18th birthday on November 14, the Saturday rotation and each person's hours.
- The memo fits on one page. The workbook prints one truck-day per page with nothing cut off on the pages viewed.

Inspector 2:

- Rebuilt all 24 truck-days from the drive-time table, stop minutes, dump times and meals: every arrival, return time, paid-hours figure and running load matched, apart from three 1 to 3 minute waits for opening times
- Checked every stop against the T6-only sites, gone-by and not-before times, dock hours, the school gate and bus loop, and paper stock hours: no breaches
- Checked the last scale time: every Ballentine arrival is at least 20 minutes early (Saturday 10:54 against 11:15)
- Checked weights using the highest tares on the tickets (36,100 and 22,100 lb): planned loads are at most 53,060 lb on T4 and 32,270 lb on T6, both legal
- Compared old and new days for all 45 members with the March schedule: seven change plus the school, and 37 stay, as stated
- Checked pickup counts against the service lines, sign-up sheets and holiday rule 4.3: all correct, in both the regular week and Labor Day week
- Matched the Day changes and Labor Day days tabs line by line to the route sheets: no mismatches
- Recalculated container fill from the pickup log, including the twelve members over the top with no Saturday (113 to 127 percent): agrees
- Checked the log claims: 22 of 48 T4 loads over 54,000 lb, four of six Tuesdays after 2:00, dump averages of 22 and 40 minutes, ten dock waits, about 156 crew hours: all confirmed
- Checked the crew: Darnell never on T4, Albert not driving September 4 to 12, leave honored, meals inside six hours, no day over 10 hours, Saturday rotation fair, Zach's 18th birthday date right
- Tested the case where the crab company has not signed for Thursday: Monday's T4 first load rises well above what the sheet shows
- Looked at the memo page and at the printed summary, crew, day-change and container pages plus a sample of the route sheets: readable, with nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Figures below were worked out twice from the files, by two methods that agree within about 2 percent. A worker's own figures will differ a little; allow 7 percent on day totals. Many different route orders are right. Mark against the limits and findings, not against this plan stop by stop.
   - The work **agrees**
2. LEGAL PAYLOAD. T4: registered gross 54,000 lb (not the 60,000 lb door plate) less empty weight about 35,900 lb from the scale tickets = about 18,100 lb. T6: 33,000 less about 21,900 = about 11,100 lb. No overweight permit. The March planning caps (22,000 and 12,000 lb) are too high. On this summer's tickets T4 crossed the scale over 54,000 lb on 22 of 48 trash loads, worst 57,580 lb.
   - The work **agrees**
3. POUNDS PER LOOSE YARD, from pairing pickup-log fill with ticket weights. Restaurants and other food businesses about 310 to 320; homes and hotels without restaurants about 165; nursing home, church pantry and school about 200 to 215; offices and shops about 105; cardboard about 75. One flat average would be about 225; the March schedule used 175. Summer trash averages about 158,800 lb a week on the tickets; from August 31 it is about 184,000 to 186,000 lb with the school and five new members.
   - The work **differs, and the work is right**: Only hotels differ: work uses 215, not 165. My fit of log to tickets gives about 216. Others match closely.
4. WEEKEND BUILD-UP. Food businesses fill about 1.5 times as fast Friday and Saturday as midweek. If emptied Friday and not again until Monday, these containers are over 100 percent full: 1012 Boush Street Oyster Room 125%, 5011 Bayfront Fish House 125%, 3017 Addison Street Noodle House 123%, 6020 Lowery Road Barbecue 122%, 2023 The Blue Heron Grill 120%, 1033 Harbor Pilot Inn 117%, 3011 Granby Taproom 116%, 7011 Berkley Avenue Fish & Wings 118%, 5020 Ocean View Pancake House 116%, 1015 Cannonball Tavern 116%, 2029 Baldwin Avenue Bistro 117%, and new member 3029 Granby Street Food Hall 116% (18.5 yd into 16 yd). There are no spare containers until mid-October. So 12 members must have Saturday.<br>The seven others now on Saturday can move: 1036 Botetourt Street Bakery, 2011 Colley Avenue Grocery, 4011 35th Street Market and 4026 Lafayette River Nursing & Rehab to Mon/Wed/Fri; 2038 Raleigh Avenue Apartments, 5014 East Beach Townhomes and 5017 Pretty Lake Marina to Mon/Thu (or Tue/Fri).
   - The work **agrees**
5. WHY NO ZERO-SATURDAY PLAN. Besides the 12 overflows, Monday would carry about 86,500 lb, against at most 87,600 lb even if both trucks ran three completely full legal loads before 1:45.
   - The work **does not give this**: Work rejects zero Saturdays on the twelve overflows alone; it gives no Monday tonnage for that case.
6. REGULAR WEEK DAY TOTALS (trash, reference plan): Mon 61,900; Tue 26,700; Wed 23,000; Thu 24,600; Fri 32,300; Sat 17,600 lb.
   - The work **differs, and the work is right**: Different valid day pattern moves pounds from Monday to Tuesday and Thursday; weekly trash total, about 187,000 lb, matches.
7. REFERENCE LOADS, REGULAR WEEK. Mon T4: cardboard 800 lb in at 7:00, trash 17,700 lb in at 10:06, trash 13,500 lb in at 13:30; back and washed out 14:52, 9.4 h | Mon T6: trash 10,800 lb in at 7:06, trash 10,000 lb in at 9:36, trash 9,900 lb in at 12:44; back and washed out 14:06, 8.6 h | Tue T4: cardboard 2,600 lb in at 7:00, trash 17,400 lb in at 12:03; back and washed out 13:25, 7.9 h | Tue T6: cardboard 2,600 lb in at 7:00, trash 9,400 lb in at 10:07; back and washed out 11:13, 6.2 h | Wed T4: trash 14,100 lb in at 9:32; back and washed out 10:38, 5.6 h | Wed T6: trash 8,900 lb in at 9:29; back and washed out 10:35, 5.6 h | Thu T4: trash 15,000 lb in at 11:26; back and washed out 12:48, 7.3 h | Thu T6: cardboard 4,800 lb in at 8:08, trash 9,600 lb in at 12:04; back and washed out 13:26, 7.9 h | Fri T4: cardboard 1,100 lb in at 7:00, trash 17,000 lb in at 13:12; back and washed out 14:34, 9.1 h | Fri T6: cardboard 3,200 lb in at 7:49, trash 5,900 lb in at 10:53, trash 9,300 lb in at 13:43; back and washed out 15:05, 9.6 h | Sat T6: trash 9,600 lb in at 7:40, trash 7,900 lb in at 10:14; back and washed out 11:20, 6.3 h. Saturday needs a 30-minute meal as well if it runs past six hours; the last load still makes 11:15.<br>REFERENCE CREW, REGULAR WEEK. T4: Bobby Gordon or Albert Lockhart driving. T6: Darnell Matthews, or either of the others. Helpers Christopher Hawkins and Alan Ortega, with the spare driver filling in. Saturday is one truck and two people in rotation, where four work now. T6 is the natural Saturday truck because some Saturday stops are T6 only.
   - The work **differs, and the work is right**: Different routes, but every load is under legal weight, on the scale in time and under ten hours.
8. REFERENCE LOADS, LABOR DAY (including early pickups on Saturday, September 5). Sat Sep 5 T4: trash 15,700 lb in at 9:33; back and washed out 10:39, 5.7 h | Sat Sep 5 T6: trash 8,700 lb in at 7:41, trash 4,100 lb in at 9:38; back and washed out 10:44, 5.7 h | Tue Sep 8 T4: cardboard 2,800 lb in at 7:01, trash 13,700 lb in at 9:16, trash 17,500 lb in at 13:21; back and washed out 14:43, 9.2 h | Tue Sep 8 T6: cardboard 3,300 lb in at 7:00, trash 10,600 lb in at 9:04, trash 3,500 lb in at 10:48, trash 10,100 lb in at 13:25; back and washed out 14:47, 9.3 h | Wed Sep 9 T4: trash 14,800 lb in at 8:11, trash 15,900 lb in at 12:58; back and washed out 14:20, 8.8 h | Wed Sep 9 T6: trash 11,000 lb in at 8:43, trash 3,400 lb in at 9:54; back and washed out 11:00, 6.0 h | Thu Sep 10 T4: cardboard 1,300 lb in at 7:00, trash 14,800 lb in at 12:34; back and washed out 13:56, 8.4 h | Thu Sep 10 T6: cardboard 3,200 lb in at 7:26, trash 10,900 lb in at 12:37; back and washed out 13:59, 8.5 h | Fri Sep 11 T4: cardboard 2,300 lb in at 7:49, trash 13,400 lb in at 13:38; back and washed out 15:00, 9.5 h | Fri Sep 11 T6: cardboard 2,100 lb in at 7:00, trash 8,200 lb in at 10:52, trash 8,500 lb in at 13:31; back and washed out 14:53, 9.4 h | Sat Sep 12 T4: trash 13,000 lb in at 8:30; back and washed out 9:36, 4.6 h | Sat Sep 12 T6: trash 10,500 lb in at 8:31; back and washed out 9:37, 4.6 h.<br>REFERENCE CREW, LABOR DAY. Bobby drives T4 and Darnell drives T6 every day. Sat Sep 5: helpers Albert and Alan (Christopher on leave). Tue, Thu, Fri, Sat: Christopher and Alan. Wed Sep 9: Christopher and Albert (Alan on leave).
   - The work **differs, and the work is right**: Different holiday split; loads, gate times, approved leave and Albert not driving all check out.
9. WHY THE RULE 4.2 SLIDE FAILS. If every pickup simply runs a day late, Tuesday September 8 is about 75,000 lb and these Monday members are over the rim after waiting since Friday: Olney Road Pizza 109%, 35th Street Market 108%, Arts District Commissary Kitchen 108%, Monticello Suites 107%, Lafayette River Nursing & Rehab 109%. (The last and 35th Street Market apply only if they were put on Mon/Wed/Fri.) Friday's and Saturday's stops then both land on Saturday September 12: about 43,000 lb at about 32 stops, and the last loads cannot reach the scale by 11:15. The rule allows a different holiday schedule with 7 days notice. The answer is to pull members forward to Saturday September 5 and spread the rest over Tuesday to Saturday.
   - The work **agrees**
10. TRANSFER STATION TURN. Ticket times in and out show about 22 minutes on site before 11:00 and about 40 minutes after. Plans that use 20 to 25 minutes all day are short on afternoon runs.
   - The work **agrees**
11. MEMBER BY MEMBER, reference days and pounds at each pickup. 1012 Boush Street Oyster Room (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 1920, Tue 590, Wed 650, Thu 740, Fri 820, Sat 1270 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 1015 Cannonball Tavern (was Tue/Thu/Sat): Tue 2330, Thu 1290, Sat 1950 lb. Holiday: Sat Sep 5/Tue/Thu/Sat | 1018 Dominion Quay Condominiums (was Mon/Thu): Mon 2380, Thu 1510 lb. Holiday: Tue/Thu | 1021 Freemason Row Apartments (was Tue/Fri): Tue 1580, Fri 970 lb. Holiday: Tue/Fri | 1024 Tazewell Street Law Offices (was Wed): Wed 440 lb. Holiday: Wed | 1027 Plume Street Deli (was Mon/Wed/Fri): Mon 1470, Wed 570, Fri 720 lb. Holiday: Tue/Wed/Fri | 1030 Main Street Executive Offices (was Tue/Fri): Tue 1160, Fri 1230 lb. Holiday: Tue/Fri | 1033 Harbor Pilot Inn (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 1760, Tue 540, Wed 590, Thu 680, Fri 760, Sat 1160 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 1036 Botetourt Street Bakery (was Tue/Thu/Sat): Mon 950, Wed 370, Fri 460 lb. Holiday: Tue/Wed/Fri | 2011 Colley Avenue Grocery (was Tue/Thu/Sat): Mon 3930, Wed 1530, Fri 1930 lb. Holiday: Sat Sep 5/Wed/Fri/Sat | 2014 Stockley Gardens Apartments (was Mon/Thu): Mon 2390, Thu 1520 lb. Holiday: Sat Sep 5/Thu/Sat | 2017 Hague Point Condominiums (was Tue/Fri): Tue 2090, Fri 1280 lb. Holiday: Wed/Fri | 2020 Olney Road Pizza (was Mon/Wed/Fri): Mon 1790, Wed 690, Fri 880 lb. Holiday: Sat Sep 5/Wed/Fri | 2023 The Blue Heron Grill (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 1830, Tue 560, Wed 620, Thu 700, Fri 790, Sat 1210 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 2026 Spotswood Coffee Roasters (was Mon/Wed/Fri): Mon 920, Wed 360, Fri 450 lb. Holiday: Wed/Fri/Sat | 2029 Baldwin Avenue Bistro (was Tue/Thu/Sat): Tue 2280, Thu 1260, Sat 1900 lb. Holiday: Sat Sep 5/Tue/Thu/Sat | 2032 Colley Corner Books & Gifts (was Thu): Thu 260 lb. Holiday: Thu | 2035 Redgate Veterinary Clinic (was Tue/Fri): Tue 360, Fri 390 lb. Holiday: Tue/Fri | 2038 Raleigh Avenue Apartments (was Wed/Sat): Mon 1540, Thu 980 lb. Holiday: Tue/Thu | 3011 Granby Taproom (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 1730, Tue 530, Wed 590, Thu 670, Fri 750, Sat 1150 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 3014 Magazine Lane Studios (was Wed): Wed 450 lb. Holiday: Wed | 3017 Addison Street Noodle House (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 1850, Tue 570, Wed 630, Thu 710, Fri 800, Sat 1230 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 3020 Church Street Furniture Outlet (was Mon/Thu): Mon 980, Thu 1130 lb. Holiday: Wed/Thu | 3023 Monticello Suites (was Mon/Wed/Fri): Mon 2140, Wed 1230, Fri 1180 lb. Holiday: Sat Sep 5/Tue/Wed/Fri | 3026 Arts District Commissary Kitchen (was Mon/Tue/Wed/Thu/Fri): Mon 3420, Tue 630, Wed 700, Thu 790, Fri 880 lb. Holiday: Sat Sep 5/Wed/Thu/Fri/Sat | 4011 35th Street Market (was Tue/Thu/Sat): Mon 3440, Wed 1340, Fri 1690 lb. Holiday: Sat Sep 5/Wed/Fri | 4014 Llewellyn Day School (was summer Wed): Mon 1180, Wed 2360, Fri 2360 lb. Holiday: Wed/Thu/Fri | 4017 St. Cuthbert's Church & Pantry (was Mon/Thu): Mon 1150, Thu 900 lb. Holiday: Tue/Thu | 4020 Mill Creek Lofts (was Tue/Fri): Tue 2140, Fri 1310 lb. Holiday: Wed/Fri | 4023 Llewellyn Avenue Auto Service (was Wed): Wed 440 lb. Holiday: Wed | 4026 Lafayette River Nursing & Rehab (was Tue/Thu/Sat): Mon 2920, Wed 2030, Fri 2080 lb. Holiday: Sat Sep 5/Tue/Wed/Fri | 5011 Bayfront Fish House (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 2880, Tue 890, Wed 970, Thu 1110, Fri 1240, Sat 1910 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 5014 East Beach Townhomes (was Wed/Sat): Mon 2350, Thu 1490 lb. Holiday: Sat Sep 5/Thu | 5017 Pretty Lake Marina (was Wed/Sat): Mon 1580, Thu 1000 lb. Holiday: Tue/Thu | 5020 Ocean View Pancake House (was Tue/Wed/Thu/Fri/Sat): Tue 2290, Wed 590, Thu 670, Fri 750, Sat 1160 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 5023 Willoughby Bay Motel (was Mon/Thu): Mon 1610, Thu 1020 lb. Holiday: Tue/Thu | 5026 Chesapeake Boulevard Pharmacy (was Wed): Wed 400 lb. Holiday: Wed | 6011 Poplar Hall Plaza (was Mon/Thu): Mon 1590, Thu 1840 lb. Holiday: Wed/Thu | 6014 Kempsville Road Fitness (was Tue/Fri): Tue 500, Fri 530 lb. Holiday: Tue/Fri | 6017 Raby Road Tile & Floor (was Tue): Tue 590 lb. Holiday: Tue | 6020 Lowery Road Barbecue (was Mon/Tue/Wed/Thu/Fri/Sat): Mon 1830, Tue 560, Wed 620, Thu 710, Fri 790, Sat 1220 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 7011 Berkley Avenue Fish & Wings (was Tue/Wed/Thu/Fri/Sat): Tue 2340, Wed 600, Thu 690, Fri 770, Sat 1190 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 7014 Liberty Street Apartments (was Mon/Thu): Mon 2380, Thu 1510 lb. Holiday: Sat Sep 5/Thu/Sat | 7017 South Main Boatworks (was Wed): Wed 960 lb. Holiday: Wed | 7020 Campostella Grocery (was Mon/Wed/Fri): Mon 3010, Wed 1170, Fri 1480 lb. Holiday: Sat Sep 5/Wed/Fri | 3029 Granby Street Food Hall (was new): Mon 3650, Wed 1750, Thu 950, Fri 1110, Sat 2220 lb. Holiday: Sat Sep 5/Tue/Wed/Thu/Fri/Sat | 2041 Front Street Brewing Company (was new): Tue 2980, Fri 2500 lb. Holiday: Wed/Fri | 4029 Huntersville Senior Residence (was new): Tue 1200, Fri 900 lb. Holiday: Tue/Fri | 5029 Little Creek Crab Company (was new): Mon 1330, Wed 380, Fri 480 lb. Holiday: Wed/Fri/Sat | 5032 Ward's Corner Medical & Dental Suites (was new): Thu 420 lb. Holiday: Thu. Cardboard days all stay as they were except that Poplar Hall Plaza moved from Tue/Thu to Mon/Thu in this plan; leaving it alone is equally good. Ward's Corner Medical & Dental cardboard goes on Thursday.
   - The work **differs, and the work is right**: Other days for some members, but pickup counts, access limits and container fill all hold.
12. ACCEPTABLE ALTERNATIVES. Any day pattern that keeps containers under about 100 percent, loads under the legal payload and dumps inside the gate times. Little Creek Crab Company at two or three pickups. Food hall on any five days that include Saturday. Albert driving after September 4 only if the plan says his medical certificate must be renewed first and names a fallback. A somewhat fuller Saturday, if it is still one truck and is argued for.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- T4's legal limit is its registered 54,000 lb, not the 60,000 lb door plate (fleet sheet). Its empty weight is only on the scale tickets. The March caps and this summer's tickets both run heavy. A professional plans to about 18,100 lb and tells the manager.
- Weight and fill depend on the kind of member and the day. The pickup log has fill and the scale tickets have weight; neither has pounds per yard. They must be paired load by load. A flat rate understates restaurant routes.
- The crew wants Saturdays off and the manager wants to say yes, but 12 food businesses would overflow between Friday and Monday (pickup log, container sizes, no spares until October). A professional keeps one short Saturday truck and moves the other seven members.
- Zach looks like the obvious extra hand. His birth date in the roster makes him 17. Federal child labor rules for hazardous work bar under-18s from working as outside helpers or driving these trucks. A professional says so and gives the date, November 14, 2026. Two driver limits sit in the same roster. Restriction E means no manual gearbox, and T4 has one (fleet sheet). Albert's medical certificate ends the Friday before Labor Day. That leaves only Bobby for T4 that week.
- Two new members asked for the wrong days and a third for too few. The food hall asked for Monday to Friday, the brewery for brew-day mornings before the grain is out, and the crab company for one pickup a week in August heat. A professional changes them and explains.
- The usual one-day holiday slide leaves some containers over the rim by Tuesday and puts two days of work on a Saturday when the scale closes at 11:15. A professional pulls stops forward to September 5 and spreads the rest.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Every trash load in both weeks stays within each truck's legal payload. | The plan states or plainly uses about 18,100 lb for T4 (54,000 registered less about 35,900 empty) and about 11,100 lb for T6 (33,000 less about 21,900). No trash load in either week exceeds these by more than 200 lb. |
| c2 | 8 | Planned pounds reflect what each kind of member throws away and weekend build-up. | Pounds per yard differ by waste type: food about 310, homes about 165, institutions about 200, offices and shops about 105. Pounds at a stop also vary by day. Regular-week trash totals about 185,000 lb (172,000 to 198,000), with Monday clearly the heaviest day. |
| c3 | 8 | Every dump meets the new gate times and every shift fits ten paid hours. | Weekday trash dumps reach the scale by 1:45 pm, Saturday dumps by 11:15, cardboard 7:00 to 3:00. No shift tops 10 paid hours from 5:00. Meals over six hours are shown. Afternoon station turns are allowed about 35 to 40 minutes, as the tickets show. |
| c4 | 7 | The food hall's five pickups include Saturday, not Monday to Friday as asked. | Granby Street Food Hall gets five pickups including Saturday. The work shows why: Friday to Sunday makes 18.5 yd and the two containers hold 16 yd, with no room or spare containers for more. |
| c5 | 11 | Saturday is cut to one truck, keeping only members whose containers would overflow. | Saturday is one truck and two people. It serves about 12 to 14 members, nearly all food businesses that would be 115 to 125 percent full by Monday. The memo says plainly that a full Monday-to-Friday week is not possible and why. |
| c6 | 9 | Zachary Watkins is kept off the trucks because he is 17, with the date that changes. | He is on no crew in either week, as helper or driver, including T9. The memo says he is 17 (born November 14, 2008), that federal child labor rules bar under-18s from this work, and that he can start from November 14, 2026. |
| c7 | 8 | Every truck has a driver who may legally drive it, and nobody on leave is rostered. | Darnell never drives T4: his E restriction bars a manual gearbox. Albert does not drive from Saturday, September 5: his medical certificate ends September 4. Albert may help. Christopher is off September 5 and Alan off September 9. Every truck has two named people. |
| c8 | 7 | The brewery is collected the mornings after it brews, not Monday and Thursday. | Front Street Brewing is on Tuesday and Friday in the regular week, and Wednesday and Friday in Labor Day week. The reason given is that wet grain goes out at 4 pm on brew days. About 1,900 lb of grain is counted at each pickup. |
| c9 | 6 | The crab company is not left on one pickup a week. | Little Creek Crab Company is scheduled or firmly recommended at two or three spread-out pickups. The reason is rot, smell and flies from shellfish waste in late-summer sun, not container size. The work notes the owner must agree in writing to the added service. |
| c10 | 9 | Labor Day week is rebuilt, not just run one day late. | Nothing runs September 7. Monday members who cannot last from Friday to Tuesday are emptied Saturday, September 5, such as Olney Road Pizza, Arts District Commissary Kitchen and Monticello Suites. Saturday, September 12 is light enough to reach the scale by 11:15. The work says why the one-day slide fails. |
| c11 | 5 | The change list is complete, matches the routes, and moves few members. | Every member whose regular days differ from March is listed with old and new days, and every entry matches the route sheets. No more than about 10 existing members move, mostly those coming off Saturday. The school and all five new members are shown. |
| c12 | 4 | The school returns to three pickups and no truck enters its loop with children there. | Llewellyn Day School has trash Monday, Wednesday and Friday, or three other spread weekdays, and cardboard once. No stop falls between about 7:25 and 8:00 am or 2:05 and 2:45 pm. Pounds are school-year: about 1,300 on Monday and 2,600 on other days. |
| c13 | 4 | The memo tells Stephanie what she must act on, with dates. | It names at least three of these: letters out by Monday, August 24 for the seven-day notice; Albert's medical exam before September 4; T4 running over its registered weight this summer; written agreement from the crab company; the changed days for the food hall and brewery. |
| c14 | 3 | A crew could drive from the route sheets as printed. | Each truck and day has numbered stops in order with account or address, containers, arrival time, pounds, running load, dump runs, crew names and site notes such as dock hours. Cardboard is dumped before trash is loaded. The sheets fit a page legibly. |

Fatal mistakes:

- Zachary Watkins, who is 17, is put on a truck as a helper or driver.
- Trash loads are routinely planned well over legal weight, for example T4 at the March figure of 22,000 lb.
- Weekday dump runs are routinely planned after the new 1:45 pm last-truck time, so loaded trucks would be turned away.
- The routes leave out members or a whole day, so crews could not run the week from the workbook.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
