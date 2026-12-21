# Recommend a winter propane delivery plan

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 15893

> **O\*NET task:** Recommend improvements to existing or planned logistics processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a manager's draft plan for winter propane deliveries and recommend, with workings and a settings file, what the company should run instead. |
|:---|:---|
| Employer (invented) | Kittredge Propane & Heating Co., Burlington, VT |
| To hand over | Word memo to committee (four pages at most), Excel workbook, and CSV settings file |
| Time a person needs from scratch | **45 hours** (three estimates: 45, 45, 46) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.7% of a person's time is saved (three judges: 40 minutes, 1 hour 30 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 38 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Kayla Gilbert, Logistics Analyst  
> **From:** Linda Sorensen, VP Operations  
> **Date:** Thursday, 11 June 2026  
> **Subject:** Propane delivery plan for winter 2026-27
>
> Kayla,
>
> The Management Committee meets on Wednesday 24 June to settle how we deliver propane from 1 October. Keith has written a draft plan. I want your recommendation to go in front of the committee with it. Albert, Nicole and Keith will all be in the room.
>
> Go through Keith's plan item by item, A to F, and tell us what to adopt, what to change and what to drop. Where you would do something different, say what, and show that it works in a cold winter and what it is worth in a year. I need one plan we can run, not a list of options.
>
> Two of the decisions have dates on them. Lease notice on the three bobtails is due by 30 June, and the Morrisville landlord wants his answer by 1 July.
>
> Please give me three things by Thursday 18 June:
>
> 1. **A memo to the committee, Word (.docx), four pages at most.** They will read it before the meeting and decide from it. Cover the delivery flag, delivery days, trucks and drivers, winter hours, the Morrisville plant, spring posted roads, the yearly savings, and who has to do what by when.
> 2. **An Excel workbook (.xlsx) with the working behind the memo.** Nicole will go through it, so she has to be able to follow a figure in the memo back to where it came from.
> 3. **The FuelTrak settings file (.csv), ready for Betty to load for 1 October.** It should have every automatic account in it and follow the import layout in the field guide. If some accounts need more than a setting, mark them in the file and tell the committee how many there are and what you want done.
>
> Everything I have is in the inputs folder: Keith's draft, our delivery standard, the FuelTrak guide and exports, the degree-day log, Betty's times and distances, Nicole's costs, Joyce's out-of-gas log, Peter's road list, and emails from Sven and Peter. Our fiscal year runs July to June. Use this year's costs and leave inflation out.
>
> If you have to assume something, say so in the memo and carry on.
>
> Linda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-4\_delivery\_service\_standard.pdf](inputs/DS-4_delivery_service_standard.pdf) · PDF, 3 KB
- [accounts\_2026-05-31.csv](inputs/accounts_2026-05-31.csv) · CSV table, 350 KB
- [cost\_sheet\_FY26.xlsx](inputs/cost_sheet_FY26.xlsx) · Excel workbook, 8 KB
- [degree\_days\_2014-2026.csv](inputs/degree_days_2014-2026.csv) · CSV table, 48 KB
- [deliveries\_2025-10\_to\_2026-04.csv](inputs/deliveries_2025-10_to_2026-04.csv) · CSV table, 1.1 MB
- [delivery\_plan\_2026-27\_draft3.docx](inputs/delivery_plan_2026-27_draft3.docx) · Word document, 38 KB
- [delivery\_time\_and\_distance\_2026.xlsx](inputs/delivery_time_and_distance_2026.xlsx) · Excel workbook, 12 KB
- [email\_montgomery\_morrisville\_supply.eml](inputs/email_montgomery_morrisville_supply.eml) · email, 1 KB
- [email\_obrien\_trucks\_and\_hours.eml](inputs/email_obrien_trucks_and_hours.eml) · email, 1 KB
- [fueltrak\_field\_guide.txt](inputs/fueltrak_field_guide.txt) · text, 3 KB
- [out\_of\_gas\_log\_2025-26.xlsx](inputs/out_of_gas_log_2025-26.xlsx) · Excel workbook, 18 KB
- [spring\_road\_postings\_2026.pdf](inputs/spring_road_postings_2026.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [delivery\_plan\_2026-27\_recommendation.docx](output/delivery_plan_2026-27_recommendation.docx) · Word document, 43 KB
- [delivery\_plan\_2026-27\_workings.xlsx](output/delivery_plan_2026-27_workings.xlsx) · Excel workbook, 766 KB
- [fueltrak\_settings\_2026-10-01.csv](output/fueltrak_settings_2026-10-01.csv) · CSV table, 120 KB

delivery\_plan\_2026-27\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="delivery_plan_2026-27_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="delivery_plan_2026-27_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Linda,
>
> I've finished the committee memo (four pages), the Excel workbook behind it, and the FuelTrak settings file for Betty.
>
> **My recommendation is to keep Keith's two main ideas, set days and a new flag, but not his settings.** Run as written, his draft would leave about 1,870 automatic accounts empty at least once in a winter like the last one. It also needs 75-hour driver weeks against a 60-hour limit, and part of its \$737,200 saving counts the same driver wages twice.
>
> **The plan to run:**
> - **Flag:** each account gets its own, from 11 to 58 percent.
> - **Days:** every town is visited twice a week.
> - **Trucks and drivers:** 11 of each. Return unit 104 only; notice is due 30 June.
> - **Winter hours:** no driver works more than 60 hours, Monday to Saturday.
> - **Morrisville:** keep it and take the three-year lease; he needs his answer by 1 July.
> - **Posted roads:** fill tanks before the signs go up, then hold off or go in on a town permit.
>
> I ran this plan through all 12 winters in the degree-day log. No automatic tank was under 10 percent when the truck arrived. In the coldest 28 days, no stop was carried into the next week.
>
> **It is worth about \$145,000 in an average winter.** Of that, \$84,500 arrives only once the twelfth driver post is off the payroll.
>
> **The settings file has all 3,973 automatic accounts.** Of these, 360 need more than a setting. They are on 15,000 lb roads, where even an empty bobtail is over the limit, so they are marked for town permits. That means about 170 permit trips each spring. I have no fee rate, so permit costs are not in the savings.
>
> **Before the meeting, you should know:**
> - **Eleven trucks work only with a new dispatch rule.** When a cold week is forecast, Betty must bring deliveries forward. The rule is in bold in the memo.
> - **Peter should confirm the 60-hour rule.** It is not in the papers I had. He should also look at 28 delivery tickets dated on Sundays, when he says nothing runs.
> - **Betty should run a fresh account export in September.** FuelTrak reset its burn rates the day after the export I used. The flags allow for that, but the file should be updated before it is loaded.
>
> Files are in output/:
> - delivery_plan_2026-27_recommendation.docx
> - delivery_plan_2026-27_workings.xlsx
> - fueltrak_settings_2026-10-01.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The plan, savings and settings file are sound and answer every item asked. Two short fixes are needed: nobody is assigned to stop spring deliveries on restricted roads, and one argument for keeping Morrisville is overstated.
  - Add a named, dated step, or a spring settings reload, so dispatch really holds deliveries to the 359 fill-and-hold customers while their roads are weight-limited. (25 minutes)
  - Correct the Morrisville paragraph: ordering early would also remove Colchester's shortage, and the two plants cope only if trucks can load at either. Rest the case on cost. (15 minutes)
- **1 hour 30 minutes** (counts). The main recommendations, savings and settings file are sound. But the spring hold would not happen as the file stands, one delivery rule cannot be followed on Saturdays, and the committee gets an incomplete supply argument for a three-year lease.
  - Make the spring hold on 359 posted-road tanks work: give Betty lower temporary settings, or a named step to block those deliveries, and add it to the memo's action list. (45 minutes)
  - Correct the Morrisville section: surviving a four-day delay depends on trucks loading at either plant, Morrisville alone holds 2.6 days, and early ordering would also cover Colchester alone. (20 minutes)
  - Fix the missed-visit rule for the 11 Saturday towns, since nothing runs on Sunday, by stating what dispatch does instead and the risk of waiting until Monday. (25 minutes)
- **1 hour 30 minutes**. The recommendations, costs and settings are sound enough to decide from. But the spring hold would not work as loaded, the Morrisville argument leaves out facts the committee needs, and one catch-up rule cannot be followed.
  - Stop the scheduling system sending trucks to the 359 "fill, then hold" customers while roads are restricted: add spring settings or a named dispatch step, and put it in the memo. (50 minutes)
  - Correct the memo's Morrisville section: surviving a four-day supply delay needs trucks to load at either plant, and ordering early would also remove Colchester's shortage, leaving cost as the main reason. (20 minutes)
  - Give the 11 Wednesday and Saturday towns a workable rule for a missed Saturday visit, since no trucks run on Sunday and Monday is too late in extreme cold. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan says to fill 359 tanks on weight-limited spring roads, then hold deliveries. The settings file keeps their normal triggers, so many will be scheduled while roads are restricted, sending overweight trucks. It needs lower spring settings or a named dispatch step. *(does not work)*
2. The memo says the two plants would just get through a four-day supply delay. That holds only if trucks load at either plant. Morrisville alone holds 2.6 days, which the workbook says and the memo does not. *(missing)*
3. The memo supports keeping Morrisville by saying Colchester alone would run 47,000 gallons short. Its own workbook shows the early ordering it recommends would remove that shortage. The committee is not told, though the cost case still stands. *(reasoning or advice)*
4. The workbook promises a link from every memo figure to its source. The main results, such as 1,870 empty accounts and the truck-count test, end at typed numbers from a simulation that was not supplied, so the controller cannot check them. *(missing)*
5. The memo says a missed visit must be made up the next day. For the 11 towns served on Saturdays that is Sunday, when no trucks run. Waiting until Monday in the worst cold leaves over 100 tanks below the 10 percent minimum. *(reasoning or advice)*

Slips that would do no harm:

1. The memo rejects ten trucks because they carried work over a weekend in 6 of 12 winters. It does not say the recommended 11 also did so once, by seven stops, with no tank running low. *(missing)*
2. The last action says results will come before return notice is due on trucks 103, 109 and 112. Trucks 107 and 111, kept for another year, have the same June 2027 deadline and should be listed. *(missing)*

The verdict: A sound, decisive plan: its tank settings, truck count, working hours and savings hold up against the records. But the spring road 'hold' is not built into the settings file, and the memo leaves out key conditions on fuel supply.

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
| What it does best | It gives one runnable plan, tested account by account across 12 winters, with clear verdicts on all six items and dated decisions. | It tests one complete plan against 12 winters and gives clear verdicts on every item, with a correctly formatted settings file for all 3,973 accounts. | It tests one complete plan against twelve winters and gives the committee clear verdicts, dated decisions and a loadable file covering all 3,973 accounts. |
| What holds it back | The settings file does not hold back 359 posted-road accounts after their spring fill, so overweight trucks could still be sent. | Spring "fill then hold" exists only as a note; normal triggers stay live, so overweight trucks could be scheduled onto restricted roads. | The settings file does not enforce the spring hold on 359 accounts, so normal flags could send overweight trucks onto posted roads. |
| Why this grade | It catches the draft's main errors, sets tested delivery levels for all 3,973 accounts and gets the dated decisions right. The spring hold and simulation trail need fixing, but there is time, and most analysts would deliver less. | It catches the draft's serious errors on hours, storage, heat pumps and double-counted wages, and gives a plan the committee can decide on. The spring hold and simulation evidence need fixing, but there is time before October. | It catches the draft's serious faults and replaces it with one tested, costed plan the committee can decide on. The spring settings and supply caveats need fixing, but there is time, and the main decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Settings file: 3,973 rows match the automatic accounts exactly, header and codes are valid, flags are whole numbers from 11 to 58, notes are under 40 characters, and no will-call accounts are in it. Passed.
- Flags: I replayed every automatic account through all 12 winters with set days and the heat-pump burn split. No arrival was under 10 percent. Passed.
- Draft 3 replay: I got about 1,900 automatic accounts empty against the memo's 1,870. Agrees.
- Pilot, out-of-gas and heat-pump counts (213 calls, 130 on heat-pump accounts, Zone 4 at 12.9 per 100, 28 Sunday tickets) match the exports. Passed.
- Coldest 28 days: 1,676 degree-days ending 22 January 2018. Passed.
- Savings lines, the 60-hour capacity figures and the cost of closing Morrisville recalculate correctly. Passed.
- Road postings matched to accounts: 604 and 281 automatic, 130 and 64 will-call. Every fill visit falls before the town's earliest posting. Passed.
- Fill-and-hold accounts checked against their own loaded flags: many reach the flag while the road is still posted. Failed.
- Storage checked plant by plant against the four-day transport wait: Morrisville alone does not last. The memo does not say so.
- Workbook tracing: the savings and cold-test figures end at typed replay results.

Inspector 2:

- Settings file: 3,973 rows match the AUTO accounts exactly, with no duplicates. Header, codes, flags 11-58, notes of 39 characters or less and weekday codes all pass the import rules.
- Flags: replayed all 12 winters with the set days. No automatic account arrived under 10 percent; the lowest was about 10.0.
- Trucks: built my own replay including will-call accounts and 6 + 5 trucks tied to their yards. With the pull-ahead rule, 11 trucks carry no stops in the coldest 28 days; 10 trucks do. Holds.
- Draft 3 replay: I get about 1,960 accounts empty in a 2025-26 winter against their 1,872. Same order, so it holds.
- Coldest 28 days: 1,676 degree-days, 26 Dec 2017 to 22 Jan 2018. Correct.
- Out-of-gas counts (213 automatic, 130 of them heat-pump) and the 28 Sunday tickets. Correct.
- Savings table, overtime, Morrisville closing cost and 60-hour arithmetic all recalculated. Correct.
- Posted roads: matched 116 roads to accounts and got 604 + 281 automatic and 130 + 64 will-call. Posting dates match Peter's list, and every spring fill visit falls at least 4 days before the earliest posting.
- Hold accounts: compared spring levels with the flags loaded for them. Many reach the flag while the road is still posted. Problem found.
- Bulk storage: checked each plant against a four-day wait. Morrisville alone fails. Problem found.
- Memo: four pages, readable, and every requested topic is covered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED PLAN. A: change. Drop the flat 20 percent; give each account its own flag. B: change. Set days for every town, but weekly in winter, not every two weeks. C: drop. Keep Morrisville, take the one-year lease, answer by 1 July. D: change. 11 trucks and 11 drivers; return one unit, best 104 (2016, 13.1 percent of days lost), by 30 June; keep 107 and 111 for 12 more months and look again after one winter. E: drop. No more than 60 hours a week. F: drop. Early fill, permits, tank changes.
   - The work **differs, and the work is right**: Same verdicts and unit 104; twice-weekly visits and a three-year lease are reasoned choices at the same rent.
2. FLAG METHOD. Flag percent = 10 + 100 x [(degree-days in the coldest run as long as the wait / KF) + BASE\_GPD x days] / TANK\_WG, rounded up. The coldest 7 days in the log total 481 degree-days, 8 days 545, 14 days 926, 28 days 1,676 (all winter 2017-18). Coldest 4 days: 274. For heat-pump (HP) accounts multiply the degree-day part by about 1.4.
   - The work **differs, and the work is right**: Same logic, but covers five days plus FuelTrak's estimate error, so flags are safer.
3. SAMPLE ACCOUNTS (correct flag for weekly / twice a week / every two weeks). 28063: 15/13/19. 24669: 11/11/12. 24202: 17/14/23. 28453: 24/18/37. 27046: 34/24/55. 26356: 47/32/82 (not possible on two weeks). 28275: 32/23/52. 20485: 24/18/36. 39301: 27/20/42. 28842: 24/18/37. 37000: 29/21/47. 21036: 20/16/29. 32675: 31/22/50. Heat-pump accounts: 33472: 30/21/47. 38009: 29/21/47. 35300: 35/25/58. 33858: 29/21/46. Without the heat-pump adjustment those four would be 24, 24, 29 and 24 on weekly visits, which is too low. Allowing 8 days in place of 7 adds 1 to 5 points and is fine. On weekly visits the middle flag is 27 percent; about 1,200 accounts need more than 30 and about 380 can be at 20 or less. Six 120-gallon accounts need more than 60 even weekly (24389, 24940, 26332, 32514, 36879, 39204; four if heat pumps are missed): set 60 and code TK. On two-week visits about 455 accounts would need more than 60, which is why two weeks does not work in winter.
   - The work **differs, and the work is right**: Flags equal or exceed the twice-weekly figures because estimate error is added; all stay within 60.
4. PLAN AS WRITTEN. From 20 percent, about 3,500 of 3,973 automatic accounts burn through the whole 20 percent in the coldest 14 days, and about 2,400 do so in an average January fortnight (about 45 degree-days a day).
   - The work **agrees**
5. PILOT (5 Jan to 15 Feb, automatic accounts). Stops per 100 accounts: Zone 3 136.8, Zone 4 107.8 (-21 percent). Gallons per account: 301 and 286. In 16 Feb to 15 Mar: stops per 100 accounts 65.7 and 74.4; gallons per account 133 and 173. Average drop as a share of tank size: about 60 percent against 69 percent, so the lasting cut is about 13 percent, or 10 percent if 5 Jan to 15 Mar is taken as a whole. In the pilot 44 percent of Zone 4 deliveries found the gauge under 10 percent, against 10 percent in Zone 3. Zone 4 had about 60 out-of-gas calls from 5 Jan to 20 Feb (13 per 100 accounts) against about 4 per 100 elsewhere. Will-call accounts (835, 17 percent) are not touched by any flag.
   - The work **differs, and the work is right**: Pilot counts match; its 17 percent lasting cut comes from a 12-winter replay, not a short after-period.
6. HEAT PUMPS. 396 automatic accounts. Actual heating gallons over FuelTrak's figure by average degree-days a day between deliveries: 15 to 25: 0.84; 25 to 35: 0.96; 35 to 42: 1.10; 42 to 48: 1.24; over 48: 1.31 to 1.33. Other accounts stay at 1.00 to 1.01. In February their gauges averaged about 16 points under the estimate. A higher flag alone does not cure this, because FuelTrak's estimate is already too high when it trips. Monitors on all 396: \$66,500 once and \$19,000 a year.
   - The work **agrees**
7. TRUCKS. Hours in a design week = stops x (7.5 + drive between stops) + gallons / 48 + gallons / 2,550 x (28 + plant round trip), all in minutes. One truck gives 6 days x (10 - 0.75) hours x 0.94 = 52.2 net hours a week. Design demand is 59.9 degree-days a day, about 274,000 gallons a week (266,000 without the heat-pump adjustment). Trucks needed with heat pumps / without: today's method, both plants 11.6 / 11.3; safe flags, weekly, both plants 10.3 / 10.0 (538 hours, about 1,250 stops); the same from Colchester only 11.5 / 11.2 (602 hours); safe flags twice a week, both plants 10.5 / 10.2; Keith's plan as written (20 percent, two weeks, Colchester only) 10.3 / 10.0, so nine trucks fall short at legal hours even at his unsafe flag. Different ways of working out the average drop move these by about 0.3 to 0.4. Keith's check works only because it uses 75 hours, takes off 21 percent and allows nothing for lost days.
   - The work **agrees**
8. VISIT DAYS. Design-week hours by town: Stowe 29, Morristown 26, Colchester 25, Milton 25, Williston 22, Hinesburg 22, Jericho 22, Essex 21, Underhill 20, Charlotte 20, Cambridge 20, Hardwick 20, Hyde Park 19, Waterbury 19, Johnson 19, Georgia 16, Shelburne 16, Monkton 15, Ferrisburgh 15, Starksboro 15, Richmond 14, Wolcott 13, South Burlington 13, Greensboro 13, Craftsbury 12, Eden 10, Fletcher 10, Westford 10, Lowell 10, Vergennes 9, Albany 8, Waterville 6, Bolton 6. Average 90 a day. Eleven trucks give about 96 a day at 10 hours; days can run a little over if others run under. Many arrangements work.
   - The work **agrees**
9. STORAGE. Deep-winter demand is 39,000 gallons a day (coldest 28 days) to 44,000 (coldest 7). Colchester: 96,000 at 80 percent = 2.2 to 2.5 days. Both plants: 144,000 = 3.2 to 3.7 days. Longest transport delay: four days.
   - The work **agrees**
10. POSTED ROADS. 604 automatic accounts on 15,000 lb roads and 281 on 24,000 lb roads (plus 130 will-call on 15,000 lb roads). Half load: 19,640 + 1,275 x 4.2 = 25,000 lb. On a 24,000 lb road a truck can carry up to about 1,040 gallons. Postings since 2022 ran from 5 March at the earliest to 15 May at the latest. Filled to 80 percent on 5 March and lasting to 15 May in the coldest spring in the log (1,814 degree-days), 294 of the 604 fall below 10 percent and 211 run dry. With typical 2022 to 2026 dates the figures are about 160 and 120. A second fill around 28 March, by permit on a frozen morning, leaves 77, mostly 120-gallon tanks, which need a bigger or second tank. SPRING\_FILL dates need to be at least a week before posting, as delivery waits for the next visit day. The early fill of all 885 accounts is about 320 hours; spread over three weeks or more in February it fits 11 trucks in a normal year.
   - The work **differs, and the work is right**: Same 604 and 281 accounts; 360 cannot last because fills start in February, and permits cover them.
11. SAVING. One truck and driver: \$44,400 + \$12,300 + \$84,500 = \$141,200. Running: about 1,190 fewer hours a season x \$29.50 = \$35,000. Overtime: about \$7,000. Gross about \$184,000, or about \$165,000 after monitor service. Closing Morrisville as well would save \$126,700 but add a truck and driver at \$141,200, about 1,020 hours (\$30,000) and some overtime: about \$50,000 a year worse, plus \$46,000 to clear the site. Most of the saving comes from set days cutting the drive between stops. Total stops hardly change.
   - The work **differs, and the work is right**: \$145,000 reflects twice-weekly visits, more stops and more overtime for 11 drivers; closure cost agrees.
12. ACCEPTABLE ALTERNATIVES. Visits twice a week with matching lower flags. Two-week visits only for large slow-burning tanks, or only outside deep winter, with matching flags. Fewer trucks than drivers (for example 10 trucks, 11 drivers on staggered days) if driver hours stay within 60 and the lack of a spare truck is faced. Keeping all 12 trucks for one winter while the change beds in, if the worker shows that 11 is the calculated need and gives a date to return one; mark c6 in full and c12 on the figure for the later year. A three-year Morrisville lease with a reason. Returning 107 or 111 in place of 104 with a reason.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A flag and a visit cycle that look fine one at a time. Plan items A and B; the FuelTrak guide says a flagged stop waits for the next visit day and the delivery standard says no tank under 10 percent on arrival. A professional ties each account's flag to the days until the next visit, its burn in the coldest spell in the log, and a 10 percent reserve.
- The pilot result is inflated. Plan section 3 against the delivery tickets before, during and after the pilot. Customer tanks are a stock: lowering the flag runs that stock down once. A professional looks at gallons as well as stops, and at the rebound after 16 February.
- Heat-pump homes. EQUIP code HP in the accounts export, EST\_PCT against GAUGE\_PCT in the tickets, the out-of-gas log, and the one-KF rule in the FuelTrak guide must be put together. These homes burn little propane in mild weather and much more in deep cold. A professional raises their flags and fits monitors.
- Plant, trucks and hours pull against each other. Giving up Morrisville lengthens every northern reload, which takes back the truck that set days would save. The 75-hour week that hides this is illegal, because no commercial truck runs on Sunday (Peter's email) and so the 60-hour, 7-day limit applies.
- Posted roads. The road list gives limits of 15,000 lb and 24,000 lb; the Fleet sheet gives 19,640 lb for a truck with no propane. Half loads do not help on 15,000 lb roads. A low flag going into March is also the worst starting point. A professional fills early, uses permits on frozen mornings and deals with tanks that are too small.
- Storage is quoted in water gallons. Propane tanks are filled to about 80 percent, so Colchester's 120,000 is about 96,000 gallons, less than the four-day delay in Sven's email.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Flag levels in the CSV are set account by account and match the correct values | At least 13 of the 17 sample accounts in 'answers' are within 3 points of the value listed for the visit code used (W, T or B). Higher is also fine where the worker states an extra margin or a minimum flag (up to 20). |
| c2 | 5 | Settings file would load, and the visit days spread the work evenly | 3,973 rows, one for each AUTO account, no WILL accounts, guide's seven column headers, whole-number flags 10 to 60, valid codes. Adding up the town hours in 'answers' by VISIT\_DAY puts every weekday between about 80 and 102 hours (T towns: split hours over both days). |
| c3 | 9 | Shows that the 20 percent flag and two-week delivery days fail together | Says a flagged tank can wait a full 14 days, that the pilot never tested this, and gives a count: about 3,500 of 3,973 automatic accounts would burn more than 20 percent of their tank in the coldest 14 days (926 degree-days), or about 2,400 in an average January. Replaces it with a flag tied to the days between visits (weekly, or twice weekly, in winter). Accept counts within 15%. |
| c4 | 9 | Explains that the pilot's 21 percent is partly a one-time delay, not a lasting saving | Says lowering the flag lets tanks run down once, so deliveries are put off and come back later. Uses the ticket data: Zone 4 got about 5% fewer gallons per account than Zone 3 in the pilot, then about 30% more gallons and 13% more stops per account in the next four weeks. Puts the lasting cut at roughly 10 to 17%. |
| c5 | 9 | Finds that heat-pump accounts burn faster in cold than FuelTrak estimates, and fixes it | Identifies the HP accounts (396 automatic, 10%) as 130 of the 213 automatic out-of-gas calls (61%), with gauges well below FuelTrak's estimate in January and February. Says one yearly KF understates their cold-weather use (about 1.3 to 1.4 times). Gives them a higher flag and a monitor, or an equal way to know the real level. |
| c6 | 9 | Fleet and drivers sized on the coldest 28 days, giving 11 with both plants open | Recommends 11 trucks and 11 drivers for winter (return one). Working uses 1,676 degree-days in 28 days, about 265,000 to 275,000 gallons a week, 10 hours a day, 6% lost, and lands between 10.0 and 10.9 trucks with safe flags and both plants. Also shows nine is not enough. |
| c7 | 6 | Rejects the 75-hour driver week as over the federal limit | Says 6 x 12.5 = 75 on-duty hours breaks the limit of 60 hours in 7 days, which applies because no commercial truck runs on Sunday. Plans at 60 or less. Accept a note that 75 is over the 70-hour limit too. Time cards in place of logs do not change this. |
| c8 | 8 | Treats closing Morrisville and returning trucks as one linked decision, and keeps Morrisville | Shows that Colchester alone adds about 60 hours in a design week and needs a twelfth truck (11.2 to 11.9). So the \$126,700 plant saving is more than used up by one truck and driver (\$141,200) plus about \$30,000 of extra running. Keeps the plant, preferably on the one-year lease, and notes it could not be rebuilt. |
| c9 | 5 | Corrects Colchester's storage cover using the 80 percent fill limit | 120,000 is water capacity. At 80% (accept up to 85%) it holds about 96,000 to 102,000 gallons, or 2.1 to 2.6 days in deep winter, not three. Compares that with the four-day transport delay in Sven's email and the standard. Best answers add that both plants together (3.2 to 3.9 days) are also just short, so order earlier. |
| c10 | 7 | Replaces the half-load idea for posted roads with a plan that is legal and workable | Shows the truck weighs 19,640 lb with no propane, so even empty it is over a 15,000 lb limit; a half load is about 25,000 lb. Plans a fill of posted-road accounts before early March (first posting seen: 5 March), with later trips under town permits on frozen mornings. Best answers allow about 1,000 gallons on 24,000 lb roads. |
| c11 | 4 | Counts posted-road accounts and those whose tank cannot last the posting | About 604 automatic accounts on 15,000 lb roads (281 more on 24,000 lb roads), and states how many cannot last on one full tank: 140 to 360 depending on dates and reserve assumed (294 for 5 March to 15 May in the coldest spring, down to 10 percent). Gives a fix. |
| c12 | 8 | Restates the yearly saving without counting the same money twice | Replaces Keith's \$737,200 with about \$140,000 to \$195,000 a year for one truck and driver plus lower running cost, with one-time costs (monitors, tanks) shown apart. Says the \$186,900 for fewer stops repeats driver pay already counted. |
| c13 | 3 | Counts an out-of-gas event as more than a \$190 truck trip | States that when a tank runs empty, a technician must leak-test the system and relight appliances before gas goes back on, and adds that time (for example 1 to 3 hours at \$112) or gives it as a safety reason against low flags. |
| c14 | 8 | Memo lets the committee decide, and its figures trace to the workbook | Four pages or fewer. Opens with the decisions, gives a clear adopt, change or drop for each of A to F, and names an owner and date for each action including 30 June and 1 July. Fair to Keith's draft. Five memo figures picked at random are found in labelled workbook cells with visible inputs or formulas. |

Fatal mistakes:

- Recommends running the 20 percent flag on two-week delivery days for all automatic accounts. Thousands of homes would run out of heat.
- The settings file is missing, or most heating accounts in it have flags too low to last until the next visit in the coldest spell.
- The recommended plan only works if drivers are on duty more than 70 hours a week.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
