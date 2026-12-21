# Plan routes and levels for Slope shuttle

[All jobs](../../../README.md) › [Transport](../../README.md) › [Airline Pilots, Copilots, and Flight Engineers](../README.md) › everyday assignment for O\*NET task 10575

> **O\*NET task:** Choose routes, altitudes, and speeds that will provide the fastest, safest, and smoothest flights.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the route, cruise level and speed for four Boeing 737 crew-change flights in northern Alaska, and produce the trip plan with a navigation log for each. |
|:---|:---|
| Employer (invented) | Chandalar Petroleum Corporation, Air Operations, Anchorage, AK |
| To hand over | PDF trip plan: front page and four navigation logs |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Wednesday evening, 15 April
>
> Nicole,
>
> Thank you for taking tomorrow's Slope trip, and sorry to hand it over half started. Scheduling needs me in Seattle for a simulator slot that opened up, so I'm on tonight's flight down. The trip sheet already has your name on it.
>
> What's left is the trip plan for SL26-106: Anchorage, Deadhorse, Fairbanks, Deadhorse, and home. Please pick the route, level and speed for all four legs and put together the usual PDF, with the front page and then a nav log for each leg, laid out the way section 4 of the planning guide has it. Save it in the trip folder tonight as SL26-106_trip_plan.pdf. Kwame opens the desk at 0400 and files from it, and you and Noah will have it on your EFBs at report. Cheryl uses the front page to brief the cabin, so keep the bumpy parts easy for her to find.
>
> I've pulled everything into the folder:
>
> - trip sheet (weights and fuel are closed, Robert has finished with them)
> - planning guide and the Slope routes from the route manual
> - 737-700 planning tables
> - Carlos's enroute forecast, with the winds and temperatures file that goes with it
> - terminal weather and NOTAMs, pulled at 1830
>
> Carlos has a strong jet moving across the route during the day, so the four legs may not all want the same answer. I hadn't chosen anything yet, so it's all yours. His next forecast comes out at 0400. Plan on tonight's, and you can look at the new one at report.
>
> Say hello to Stephen in Deadhorse for me. There's good coffee in the second drawer of my desk, and you've earned it.
>
> Safe flying,  
> Reggie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [737-700\_planning\_tables\_rev7.xlsx](inputs/737-700_planning_tables_rev7.xlsx) · Excel workbook, 15 KB
- [enroute\_forecast\_16APR26.txt](inputs/enroute_forecast_16APR26.txt) · text, 3 KB
- [route\_manual\_sec4\_slope\_routes.pdf](inputs/route_manual_sec4_slope_routes.pdf) · PDF, 162 KB
- [slope\_flight\_planning\_guide\_rev11.pdf](inputs/slope_flight_planning_guide_rev11.pdf) · PDF, 5 KB
- [terminal\_wx\_notams\_16APR26.txt](inputs/terminal_wx_notams_16APR26.txt) · text, 2 KB
- [trip\_sheet\_SL26-106.pdf](inputs/trip_sheet_SL26-106.pdf) · PDF, 4 KB
- [winds\_temps\_aloft\_16APR26.csv](inputs/winds_temps_aloft_16APR26.csv) · CSV table, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SL26-106\_trip\_plan.pdf](output/SL26-106_trip_plan.pdf) · PDF, 78 KB

SL26-106\_trip\_plan.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SL26-106_trip_plan.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SL26-106_trip_plan.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> The trip plan for SL26-106 is finished: a front page, then a nav log for each leg. Kwame can file from it at 0400. Cheryl's belts and bumps table has its own block on the front page.
>
> | Leg | Route | Level / Mach | Second choice | Block vs schedule | Burn vs allowance (lb) |
> |---|---|---|---|---|---|
> | 1 PANC–PASC | A1 Koyukuk | FL360 / M.76 | FL380 | 1:34 vs 1:45 | 7,220 vs 7,900 |
> | 2 PASC–PAFA | F3 Flats | FL370 / M.78 | FL350 | 1:15 vs 1:15 | 5,790 vs 6,400 |
> | 3 PAFA–PASC | F2 Haul Road | FL300 / M.76 | FL280 | 1:01 vs 1:15 | 4,750 vs 5,400 |
> | 4 PASC–PANC | A2 Haul Road | FL390 / M.80 | FL370 | **1:42 vs 1:35** | 8,220 vs 8,900 |
>
> The routes differ because Carlos has severe turbulence over the central Brooks Range until 1100 AKDT. That rules out the Haul Road routes for legs 1 and 2. A military exercise then closes Fort Yukon–Fairbanks from 1100 to 1500, so legs 3 and 4 can't use the Flats.
>
> **Watch tomorrow**
> - **Leg 4 is 7 minutes late.** It gets in at 1517, inside the 15-minute limit, but the coaches are there from 1510. No permitted route and level makes 1510. It is in red on the front page for Stephen.
> - **Leg 3 is the weak point.** It reaches the severe area at 1148, 48 minutes after it is forecast to end. If the 0400 forecast extends it, no open route fits the 5,400 lb allowance. F1 burns at least 5,670 lb, so it would need a new fuel order or a later departure. Kwame should check that end time before he files legs 3 and 4.
> - **Leg 2 must push back by 1000.** Later than that, the exercise closes the route, and the fallback is F1 at FL400.
> - **Temperatures on legs 1 and 4.** FL380 on leg 1 and both leg 4 levels are forecast about 1 °C warmer than the altitude table covers. Confirm them on the FMC.
>
> **My judgment calls**
> - **Leg 2 second choice:** FL350 over FL330. The cost is nearly the same and it burns 60 lb less.
> - **Extra belts-on time:** I added it for the leg 1 descent, which passes 14 nm from the severe area, and for passengers throughout leg 3.
> - **Additions to the nav log pages:** each one also has a small map and a table of the choices compared.
>
> The file is `output/SL26-106_trip_plan.pdf`; it still needs to go into the trip folder tonight.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Routes, levels, speeds, times and fuel for all four flights follow the company rules and matched my own recalculation. The bumpy parts are easy to find. The one-minute slip on the first flight changes nothing anyone does.
- **Nothing** (counts). Routes, levels and speeds follow the company's rules and avoid the severe weather and closed airspace. The front page and flight logs are complete. The one-minute slip in when the bumps end changes nothing, because belts stay on past it.
- **Nothing**. All four legs avoid the severe area and closed airspace, stay inside their fuel allowances and follow the company guide. The front page shows the bumps clearly. The one-minute slip on leg 1 changes nothing, because belts stay on.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The plan says the first leg's moderate bumps end at 0728 (1528Z). The climb table puts the aircraft above the bumpy layer at about 0729. Seat belts stay on and crew stay seated until 0730, so nothing changes. *(fact or figure)*

The verdict: A sound, ready-to-use plan: all four legs have the right route, level and speed, the times and fuel check out, and the cabin's bumpy periods are easy to find. The only slip is one bump end time given a minute early, which is harmless.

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
| What it does best | Picks a legal, cheapest route, level and speed for each leg, shows rejected options, and gives worked fallbacks if the forecast or schedule slips. | Picks the right permitted route, level and speed for all four legs, shows rejected options, and gives ready fallbacks if the forecast changes. | Every leg gets the right route, level and speed under the company rules, with rejected options costed and fallbacks ready if the forecast changes. |
| What holds it back | The front page and notes are dense with small type, and one turbulence end time is about a minute early. | Front page and log notes are dense, and the end of the leg 1 bumps is about a minute early. | The front page is dense with small text, and one bump end time is about a minute early. |
| Why this grade | All four legs avoid the severe weather and closed airspace, follow company rules and stay within fuel. The cabin timeline is easy to brief from, and the backup plans exceed what most captains would prepare overnight. | Every leg avoids the severe turbulence and the closed airspace, stays within its fuel allowance and follows company rules. The cabin crew get clear bump times, and the plan says what to do if conditions change. Only a harmless one-minute slip was found. | All four legs avoid the dangerous air and the military closure, and stay within fuel limits. The late arrival is flagged, the cabin crew get a clear bumps timeline, and backup plans go beyond what most pilots would prepare. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four legs avoid the severe weather and closed airspace, follow the company's planning rules and stay within fuel allowances. The late arrival and the forecast to recheck are clearly flagged, so dispatch and crew can use it directly.
- **Nothing** (counts). I recalculated all four legs from the supplied tables and winds, and the times and fuel match. Routes avoid the severe weather and closed airspace, the late arrival is flagged, and the layout follows the company guide.
- **Nothing**. All four flights follow the company's planning rules and avoid the dangerous weather and closed airspace. My recalculation of times and fuel matched. The late arrival, bumpy periods and fallback plans are easy to find.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The plan picks the right route, height and speed for all four flights, and its times, fuel and wind figures hold up when reworked. It flags the late last arrival, the bumpy stretches and the fallbacks clearly. No mistakes were found.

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
| What it does best | Every leg gets the right route and level around timed turbulence and airspace closures, with tested fallbacks if the morning forecast changes. | Picks a compliant route, level and speed for every leg, shows the rejected options, and spells out what changes if the 0400 forecast moves. | It picks a compliant route, level and speed for each leg, and shows exactly what happens if the severe turbulence area lasts longer than forecast. |
| What holds it back | Pages are dense with small text, and the front page carries more detail than a quick cabin briefing needs. | Front page and log pages are dense with small text, and leg 3's belts-on-throughout advice is more cautious than the forecast requires. | The front page is dense, and leg 3 lists a service window while also keeping passengers belted throughout. |
| Why this grade | All four legs follow company rules, avoid the severe turbulence and closed airspace, and stay within fuel limits. It flags the late arrival and the riskiest leg, and gives cabin crew a clear bumps timeline. | All four legs avoid the severe turbulence and closed airspace, fit the fuel limits and follow company rules. The cabin crew get a clear bumps timeline, the late arrival is flagged, and fallback plans are ready. | All four legs avoid the dangerous weather and closed airspace and stay within fuel limits. The late arrival is flagged honestly. Fallbacks and a clear cabin bumps table go beyond what most pilots would prepare in an evening. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all four legs in code from the planning tables and winds file, for every route at every level FL280 to FL410. Block times matched, and planned-leg burns and costs matched to the rounding. F1 comparison figures were within about 25 lb.
- Checked guide rule 2.1 (severe). A1 passes 13.8 nm and F3 17.3 nm from Area B, against 14 and 17 stated. A2 and F2 cross Area B before 1900Z but are clear of it in time for legs 3 and 4.
- Checked guide rules 2.2 and 2.3: 2,000 ft from moderate layers, level for magnetic course, maximum altitude and 10 minutes of level cruise. All planned and second-choice levels comply.
- Checked lowest trip cost. A1 FL360, F3 FL370, F2 FL300 and A2 FL390 are each the cheapest permitted choice.
- Checked the Mach rule: block at M.78 is 1:33, 1:15, 1:01 and 1:44. That gives M.76, M.78, M.76 and M.80, as planned.
- Checked leg 4: the best permitted block is 1:42, in at 1517. The statement that no permitted choice makes 1510 is true, and the overrun is shown on the front page.
- Checked the nav logs: courses, MORA, distances, running totals, times over, wind components, TAS and ground speeds agree with the route manual and my recalculation.
- Checked the exercise area. F3 leaves it about 44 nm before PAFA, so the 1826Z clear time and the 1800Z latest pushback hold.
- Checked the fallback plans: leg 1 A3 FL370 M.76, leg 2 F1 FL400 M.80 and leg 4 A1 FL390 M.80. Block and burn figures agree within 10 lb, and all are permitted.
- Checked the leg 3 contingency. F1 exceeds the 5,400 lb allowance at every level, with a best burn of about 5,680 lb against 5,670 stated.
- Checked the bumps and belts times against the Area A and Area D boundaries and climb and descent times. They agree to about a minute.
- Checked crew, flight numbers, weights, passengers, schedule, taxi times, TAFs and NOTAMs against the inputs. All correct.
- Looked at all five page images. Everything is readable, the maps match the coordinates, and every item in guide section 4 is present.
- Checked the message against the PDF and the inputs. They are consistent.

Inspector 2:

- Rebuilt all four legs from the planning tables and winds file for every route, level FL280-410 and Mach. Flight time, block and burn match the plan to rounding (leg 1 78.0 min/7,220 lb; leg 2 64.2/5,790; leg 3 49.5/4,752; leg 4 90.5/8,225).
- Applied guide 2.1-2.4 (severe areas, moderate layers, level for course, maximum altitude, 10 min level cruise, lowest trip cost). The planned route and level is the cheapest permitted choice on all four legs.
- Applied guide 2.5 speed rule. M.78 blocks are about 93, 75, 61 and 104 min against 105, 75, 75 and 95, giving M.76, M.78, M.76 and M.80 as planned.
- Second-choice levels FL380, FL350, FL280 and FL370 all meet 2.1-2.3. The leg 2 choice of FL350 over the 10 lb cheaper FL330 is disclosed.
- Area geometry computed on great circles. A1 passes 13.9 nm and F3 17.3 nm from Area B, A2 and F2 go through it, and F3 crosses the exercise area. All match the plan.
- Wind periods checked: 1500Z, 1800Z, 2100Z and 2100Z files are right for the 'for use' windows of legs 1 to 4.
- Nav logs checked line by line: courses, MORA, wind components, TAS, ground speed, distances, running totals and UTC times all agree and sum correctly.
- Bumps and belts times for Area A (legs 1 and 4) and Area D (leg 4) recomputed from the climb and descent tables. They agree within a minute.
- Fallbacks recomputed: A3 FL370 on leg 1, F1 FL400 M.80 on leg 2, F1 minimum burn of about 5,680 lb on leg 3, A1 FL390 M.80 on leg 4. All agree within about 10 lb.
- Exercise timing checked: clear about 1826Z on schedule, and a 1000 AKDT pushback still clears before 1900Z.
- Crew, aircraft, weights, passengers, schedule, TAF lines and NOTAMs match the inputs, with UTC and AKDT conversions correct.
- Average wind and ISA+10 temperature warnings checked against the winds file. They are correct.
- Page images viewed: front page plus one nav log per leg, all section 4 items present, nothing unreadable and maps plotted correctly. Message figures match the PDF.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Leg 1 PANC-PASC: route A1 (via Bettles), FL360, M.76; second choice FL380. A2 is about 2 min faster but crosses Area B (occasional severe, FL260-410, to 1900Z). A3 costs about 900 lb-equivalent more. FL340 and below sit in or too near Area A. Even level because most of the cruise is on a westerly magnetic course. Flight time about 1:18 including 4 min arrival, block about 1:34 against 1:45, burn about 7,240 lb against 7,900.
   - The work **agrees**
2. Leg 2 PASC-PAFA: route F3 (via Fort Yukon), FL370, M.78; second choice FL350 or FL330 (nearly equal cost). F2 crosses Area B while it is active. FL390 and FL410 are inside Area C (FL390-430). F1 is about 5 min longer. Flight time about 1:04, block about 1:15 against 1:15, burn about 5,790 lb against 6,400.
   - The work **agrees**
3. Leg 2 timing: Fort Yukon-Fairbanks is free only until 1900Z, when the military reservation goes active. On schedule the flight lands about 1840Z, so there is roughly 20 min of slack for a late pushback from Deadhorse (a useful note, not asked for explicitly).
   - The work **differs, and the work is right**: It counts to leaving the exercise area (1826Z), not landing, so 30 minutes of slack holds.
4. Leg 3 PAFA-PASC: route F2 (direct), FL300, M.76; second choice FL280. Area B has expired; Area D (FL320-350) rules out FL320, FL340 and FL360 under the 2,000 ft rule; FL380 leaves under 10 min of level cruise. F3 is closed by the military reservation 1900-2300Z. Flight time about 0:50, block about 1:01 to 1:02 against 1:15, burn about 4,760 lb against 5,400.
   - The work **agrees**
5. Leg 4 PASC-PANC: route A2 (via Nenana), FL390, M.80; second choice FL370. A1 costs about 270 lb-equivalent more; A3 is closed until 2300Z; FL410 is above the maximum altitude of about FL406 at 122,000 lb. M.78 block is about 1:44 against 1:35, over the 2 min limit, so M.80. Flight time about 1:31, block about 1:42 to 1:43, about 8 min over schedule (in about 1517-1518 AKDT, inside the 15 min limit), burn about 8,230 lb against 8,900.
   - The work **agrees**
6. Top of climb, nm from departure: about 136, 106, 91, 125 for legs 1 to 4. Top of descent, nm before destination: about 136, 101, 108, 116. Allow a few nm for method.
   - The work **agrees**
7. Average cruise wind component: leg 1 about 80 kt tail, leg 2 about 40 kt head, leg 3 about 80 kt tail, leg 4 about 45 to 50 kt head.
   - The work **agrees**
8. Belts on: leg 1 climbing through FL240-340 over the Alaska Range (about 70 to 120 nm from Anchorage); leg 4 climbing through FL320-350 south of Deadhorse (Area D) and descending through FL340-240 over the Alaska Range, about 100 to 70 nm from Anchorage. Legs 2 and 3 forecast smooth to light.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
