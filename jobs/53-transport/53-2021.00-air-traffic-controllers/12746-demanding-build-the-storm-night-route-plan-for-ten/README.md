# Build the storm-night route plan for ten flights

[All jobs](../../../README.md) › [Transport](../../README.md) › [Air Traffic Controllers](../README.md) › demanding assignment for O\*NET task 12746

> **O\*NET task:** Analyze factors such as weather reports, fuel requirements, or maps to determine air routes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out routes, slots, aircraft, altitudes, alternates and fuel for ten cargo flights leaving Charlotte around a fast-moving line of severe thunderstorms. |
|:---|:---|
| Employer (invented) | Steele Creek Air Cargo, Charlotte, NC |
| To hand over | Excel route plan workbook, two-page Word memo and one-page PDF map |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **12 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 15 minutes) |
| Judges from other companies say | Muse Ember: 60 minutes; GPT-6.1 Terra: 70 minutes |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Reynolds, Director of Flight Control, gloria.reynolds@steelecreekair.com  
> **To:** Joseph Flores, Air Traffic Desk  
> **Cc:** Rosa Henry, Chief Pilot  
> **Date:** Monday, April 20, 2026, 9:40 AM  
> **Subject:** Route plan for the April 16 evening bank
>
> Joseph,
>
> Thursday night's bank went badly. Two flights diverted, one never left, and Catawba Labs wants to know what we will do differently. Julie Gilbert is meeting them this Thursday, and I want her to have the route plan we should have had.
>
> Please build it. Put yourself at the desk at 2010Z on April 16 with what we had in front of us then. The folder has the bank, the fleet, the route library, Chapter 4 of the manual, and everything that was pulled for weather, NOTAMs, deferrals, slots and Command Center advisories. Don't use anything you remember about how the night turned out. I have left out what we actually filed on purpose.
>
> I need one plan for all ten flights. For each flight give me the takeoff slot, tail, route, altitude, fuel stop if there is one, alternate if one is needed, fuel, weights, landing time and cost. If something has to run late, lose freight or not go, pick which, and tell me why that one. Follow Chapter 4 for the method.
>
> Send me three things:
>
> 1. An Excel workbook with the plan on one sheet, all ten flights, and the working behind it. Include the other routes and slots you looked at for each flight and why they lost, so Rosa can check any number back to its source.
> 2. A memo in Word, two pages at most, addressed to Julie with Rosa copied. Julie is not a pilot. Tell her what the plan is, what it costs, the decisions that mattered and what drove them. Include what would have made you change the plan during the evening, what you would have been watching, and by what time you would have had to decide.
> 3. A one-page map in PDF showing the ten routes against the weather at the times the flights are out there. Rosa wants to put it on the wall at the review, so it has to read from a few feet away.
>
> All times in Z. Give landing times in local as well on the plan sheet, since the customers think in local.
>
> I need it by noon Wednesday.
>
> Thanks,  
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_bank\_16APR26.xlsx](inputs/01_bank_16APR26.xlsx) · Excel workbook, 10 KB
- [02\_fleet\_data.xlsx](inputs/02_fleet_data.xlsx) · Excel workbook, 11 KB
- [03\_route\_library\_and\_nav.xlsx](inputs/03_route_library_and_nav.xlsx) · Excel workbook, 17 KB
- [04\_flight\_control\_manual\_ch4.docx](inputs/04_flight_control_manual_ch4.docx) · Word document, 39 KB
- [05\_weather\_package\_2010Z.txt](inputs/05_weather_package_2010Z.txt) · text, 26 KB
- [06\_tcf\_chart\_1700Z.png](inputs/06_tcf_chart_1700Z.png) · picture, 108 KB
- [06\_tcf\_issued\_1700Z.txt](inputs/06_tcf_issued_1700Z.txt) · text, 1 KB
- [07\_open\_deferrals\_16APR26.pdf](inputs/07_open_deferrals_16APR26.pdf) · PDF, 3 KB
- [08\_clt\_departure\_slots.csv](inputs/08_clt_departure_slots.csv) · CSV table, 1 KB
- [09\_notams\_2010Z.txt](inputs/09_notams_2010Z.txt) · text, 3 KB
- [10\_command\_center\_advisories.txt](inputs/10_command_center_advisories.txt) · text, 2 KB
- [11\_desk\_planning\_chart.pdf](inputs/11_desk_planning_chart.pdf) · PDF, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SCX\_Memo\_Julie\_Gilbert\_16APR26.docx](output/SCX_Memo_Julie_Gilbert_16APR26.docx) · Word document, 40 KB
- [SCX\_Route\_Map\_16APR26.pdf](output/SCX_Route_Map_16APR26.pdf) · PDF, 117 KB
- [SCX\_Route\_Plan\_16APR26.xlsx](output/SCX_Route_Plan_16APR26.xlsx) · Excel workbook, 841 KB

SCX\_Route\_Map\_16APR26.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SCX_Route_Map_16APR26.pdf, page 1" width="420"></a>

SCX\_Memo\_Julie\_Gilbert\_16APR26.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SCX_Memo_Julie_Gilbert_16APR26.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Gloria,
>
> I've built the plan workbook, the memo to Julie and the wall map. All ten flights go, no freight is left behind, and the night costs **\$23,679**: \$22,279 in fuel and \$1,400 in late charges. One flight runs late, SCX634 to Jacksonville, by 44 minutes. Catawba's flight, SCX607, lands at 2236Z (6:36 pm local), 54 minutes before their window closes.
>
> **What drove it.** The 1955Z SIGMET had the storm line ahead of the 1700Z forecast our slots were issued from, and moving faster. On that position, Charlotte is inside the 20 NM limit from 2127Z to 2322Z, which rules out six of our ten held slots. Laredo, Palm Beach and Norfolk take the three usable slots before it. The other seven go behind it.
>
> **Why Jacksonville is the late one.** Lateness there costs \$700 per half hour, the lowest rate in the bank. Getting it there on time pushes Laredo behind the storm and adds \$6,360.
>
> **Tail trades.** There are two:
> - **N617SC to SCX630:** its prop de-ice is out, so it can't go to Cincinnati through forecast ice.
> - **N354SC to SCX612:** its altitude hold is out, so it has to stay below FL290.
>
> **For Rosa to check** (details are on the Notes sheet):
> 1. **SCX607 level:** I filed FL400 because the course is about 182 magnetic. If the desk goes by true course (175), it becomes FL410 and costs \$21 less. Magnetic variation wasn't in the folder, so I used published chart values.
> 2. **N358SC:** its ADF deferral is due April 16. It takes off at 2345Z and lands at 0059Z. If Maintenance Control needs it down before 0000Z, trade it with N351SC at no extra cost.
> 3. **Thin margins:** SCX607 and SCX630 clear the line by 25 to 26 NM against the 20 required. If the line had averaged 40 kt, Norfolk would not have gone.
>
> **What I assumed or didn't check:**
> - Decision times allow 15 minutes from the call to takeoff. That figure is mine.
> - Crew duty, runway performance and loading weren't in the folder, so I haven't checked them.
> - I assumed freight ready times still hold after a tail change.
>
> The memo asks Julie to clear it with you before she promises Catawba a call by a set time on storm nights.
>
> The map is 11 x 17 and will enlarge cleanly.
>
> Joseph
>
> Files are in output/:
> - SCX_Route_Plan_16APR26.xlsx
> - SCX_Memo_Julie_Gilbert_16APR26.docx
> - SCX_Route_Map_16APR26.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 3 |
| Without it | 57 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **54 minutes**. The ten-flight plan, its costs and the map hold up. But the memo's advice on when to change the plan would let flights pass too close to the storm, or leave when federal rules forbid it.
  - Tighten the go/no-go storm distances for Laredo, Palm Beach and Norfolk in the memo and workbook, so a faster storm still leaves the required 20 miles. (30 minutes)
  - Correct the memo and workbook: if the destination's forecast falls below landing limits, the flight waits or cancels; a new backup airport only fixes a failed backup. (12 minutes)
  - Correct the workbook's cost for the original slots and aircraft to about \$164,661, with Laredo counted as not flying, and update the difference and note beside it. (12 minutes)
- **57 minutes** (counts). The ten-flight plan, its costs and the map hold up. But the memo's table of when to change the plan would let three flights pass too close to the storm and allow a takeoff the rules forbid.
  - Recalculate the storm-distance limits for holding Laredo, Palm Beach and Norfolk, allowing for a faster storm, so flights stay 20 miles clear; correct memo and workbook. (35 minutes)
  - Rewrite the bad-forecast instruction in memo and workbook: if the destination falls below landing limits, the flight waits or cancels; a new backup airport only replaces a failed backup. (12 minutes)
  - Correct the workbook's cost of keeping the original slots and aircraft: Laredo could not fly, so it is about \$164,661, not \$112,381; fix the note beside it. (10 minutes)
- **70 minutes**. The ten-flight plan, its costs and the map hold up. But the memo's table for changing the plan would let three flights pass too close to the storm, and one rule in it would break federal law.
  - Recalculate and tighten the storm-distance limits for holding Laredo, Palm Beach and Norfolk, allowing for a faster storm, then correct them in the memo and the Decisions sheet. (45 minutes)
  - Correct the late-forecast rule in memo and workbook: if the destination falls below landing limits the flight waits or cancels; a new backup airport only replaces a failed backup. (15 minutes)
  - Correct the workbook's cost of keeping the original slots and aircraft to about \$164,661, with Laredo not flown, and fix the difference and explanation beside it. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo's go/no-go distances for Laredo, Palm Beach and Norfolk are too loose. If the storm is ahead because it is moving faster, flights passing these tests would come within about 17 to 19 miles of it, inside the 20-mile minimum. *(reasoning or advice)*
2. If a new forecast puts the destination below landing limits, the memo and workbook say to name another backup airport and go. Federal rules bar takeoff in that case; the flight must wait or cancel. A new backup only fixes a failed backup. *(reasoning or advice)*
3. The workbook prices the original slots and aircraft at \$112,381, counting Laredo as able to fly at 2110Z. Its own route checks rule that flight out. With Laredo not flown, the total is about \$164,661, roughly \$141,000 above the plan. *(fact or figure)*

Slips that would do no harm:

1. A remark on the Storm clearance sheet says Laredo's second leg leaves Meridian at 2240Z. The plan has it leaving at 2310Z. The storm conclusion does not change. *(fact or figure)*

The verdict: The plan is sound: all ten flights go for about \$23,679, with only Jacksonville late, and the reasons are well documented. The weak part is the advice on changing it: some storm triggers are too loose, and one weather instruction would break federal rules.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds a legal, lowest-cost plan for all ten flights, with every rejected route and slot priced and explained. | It gives a legal, lowest-cost plan for all ten flights, with every rejected route and slot priced and traceable to its source. | It finds a legal, lowest-cost plan for all ten flights and lets the chief pilot trace every route, slot, fuel and cost figure to its source. |
| What holds it back | The go/no-go storm distances for the three early flights are too loose and could let them inside the 20-mile minimum. | The memo's go/no-go storm distances are too loose, and its advice for a destination below landing limits breaks the takeoff rule. | The fallback rules are faulty: three storm go/no-go distances are too loose, and one tells crews to launch when the destination is below limits. |
| Why this grade | The core plan holds up and avoids many traps in the files that working professionals would often miss. The memo and map are clear. The storm triggers and backup-airport advice need correcting, but the plan itself stands. | The plan holds up and avoids traps most desks would miss, such as outdated forecasts, faulty aircraft and closed fuel. The memo and map are clear. Some fallback triggers need correcting, but the plan itself stands. | The plan itself holds up: all ten flights go legally, one late, at the lowest cost found. Memo and map are clear. The mistakes sit in the what-if advice and one comparison figure, and need correcting before reuse. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The ten-flight plan, its costs and the decision times hold up, and the memo and map are clear. The known slips sit in background comparisons and remarks, and none changes a flight or what Julie tells the customer.
- **Nothing** (the middle answer). The plan, its costs, the memo's decisions and the map all hold. The faults sit in a side comparison, a background remark and one missed bulletin time, and none changes a flight, the bill or Catawba's message.
- **Nothing**. The ten-flight plan, costs, memo and map hold together and follow the manual. The confirmed slips sit in a side comparison, one remark and a list of warning times; none changes a flight, cost or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On the Decisions sheet, count Laredo as not flown (\$60,000 instead of \$7,720), making that comparison total about \$164,661, and reword its note to say seven flights would not go.
- **12 minutes** (counts). On the Decisions sheet, count Laredo as not flown (\$60,000, not \$7,720), making the held-slots total about \$164,661, \$140,981 over plan, and reword the note to three flights going, seven not.
- **15 minutes**. On the Decisions sheet, count Laredo as not flown (\$60,000, not \$7,720), making the total about \$164,661, \$140,981 above plan, and reword the note to seven flights not going.

### Confirmed mistakes

Mistakes that matter:

1. The workbook prices the originally held slots at \$112,381 by counting Laredo as flown at 2110Z for \$7,720. Its own storm check marks that exact flight as too close to the storm, and two other places say Laredo cannot go then. *(fact or figure)*

Slips that would do no harm:

1. The workbook says Laredo has no legal route at 2110Z. Only the high cruising level fails; flying lower to Meridian (24,000 or 28,000 feet) stays just over 20 miles from the storm. The chosen plan would not change. *(fact or figure)*
2. The memo says new storm warnings come out at 2055Z and 2255Z. They are hourly, so 2155Z is missing. The next storm forecast, due at the desk at 2100Z, is never listed as something to watch. *(missing)*
3. A storm-check remark says Laredo's second leg leaves Meridian at 2240Z, 400 miles from the storm. The plan has it leaving at 2310Z, about 340 miles away. The leg is still safely clear. *(fact or figure)*

The verdict: The plan is sound: all ten flights go, only Jacksonville is late, and the \$23,679 cost holds up when recalculated. The memo and map are clear. The workbook contradicts itself on whether Laredo could have flown in its original slot, so that comparison is unreliable.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds a legal, low-cost plan for all ten flights and shows why every other route, slot and aircraft swap lost. | It gets all ten flights out legally around the moving storm and shows why every other route, slot and aircraft swap lost. | It finds a legal, lowest-cost plan for all ten flights and shows why every other route and slot lost. |
| What holds it back | The \$112,381 price for the originally held slots counts Laredo as flown at a time its own storm check rules out. | The workbook's cost for keeping the original slots counts a Laredo flight that its own storm check rules out. | The \$112,381 cost of keeping the original slots counts a Laredo flight that the workbook's own storm check rules out. |
| Why this grade | The plan holds up, catches the hidden traps in weather, equipment faults and fuel hours, and gives Julie clear decision times. The one real error sits in a side comparison and changes nothing in the plan or memo. | The plan holds up, catches the hidden traps in the papers, and gives Julie a clear two-page memo with decision times. The confirmed errors sit in side comparisons and remarks and do not change any flight. | All ten flights go safely, only one is late, and the reasons, costs and decision times are clear. The main mistake is in a side comparison and does not change the plan. Few working desks would produce this depth. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 11 legs from inputs (great circle, nearest wind station, interpolation, allowances): distance, time and trip fuel match the Legs sheet
- Re-solved the whole bank independently (all tails within type, 19 slots, every library route, level and stop): same optimum, \$23,679.44
- Re-ran the alternative bank plans and the 'first slot behind the line' cases: all agree to the dollar except 'Norfolk does not go' (\$33,730 against \$33,670, which turns on a 20.0 NM borderline clearance) and the as-held plan
- Rebuilt the as-held plan total of \$112,381: it counts SCX618 as flying from 2110Z at \$7,720, which the workbook itself marks as not legal
- Decoded SIGMET 35E and 36E and ran the line at 35 kt: Charlotte is shut 2127Z to 2322Z, and all ten plan flights clear by 20 NM or more
- Checked alternates against the TAFs, circling MDAs, ILS NOTAMs and handling list: needs and choices are correct (KMIA, KDAB, KPHL, KEVV, KDAY, KLAN)
- Checked deferrals, ADVZY 066, icing area, Meridian and Alexandria fuel hours, offshore distance (127 NM), weights and usable fuel: correct
- Checked memo table, local times, totals and trigger distances against the workbook: they agree; memo is two pages
- Checked the map for route shapes, aircraft positions at 2130Z and 0045Z, storm positions and label legibility: correct and readable
- Scanned the workbook for formula errors: none

Inspector 2:

- Rebuilt all 11 legs (distance, wind, time, trip fuel, reserve, contingency, alternate fuel, weights) from inputs/. Times match to the minute, fuel matches within about 11 lb a leg, and every weight and fuel limit is met.
- Projected the SIGMET 35E line at 35 kt from 1955Z. Charlotte is inside 20 NM from 2127Z to 2322Z, as stated. Every plan flight stays more than 20 NM clear.
- Built my own cost table for 10 flights by 19 slots and solved the bank. Cheapest total is \$23,679, the same as the plan, with the same three early flights.
- Re-solved the contingencies: first slot behind the line at 2345Z, 2355Z, 0005Z, 0015Z and 0025Z, Norfolk lost, and Laredo after the storm. All match the Decisions sheet within a few dollars.
- Checked alternates against the TAFs, circling minima (MSL to AGL), NOTAMs and the handling list. KMIA, KDAB, KPHL, KEVV, KDAY and KLAN are right, and so are the four flights with none.
- Checked deferrals: N354SC held below FL290 and N617SC kept out of forecast ice. Both tail trades are sound.
- Checked the ADVZY 066 exemption below FL240, Meridian and Alexandria fuel hours, and the offshore distance (127 NM). All correct.
- Checked flight levels by magnetic course. FL400 to Palm Beach is right, and the \$21 difference for FL410 is right.
- Recalculated the workbook in LibreOffice: no errors and no changed values.
- Compared the Decisions sheet with Slots tried and All options. The 'exactly as held' case contradicts both.
- Viewed the map and both memo pages. They are legible, the times match the plan, and the memo is two pages.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): 60 minutes**. The chosen plan, its \$23,679 cost, routes and slots are unaffected, so no re-planning is needed. But Rosa is meant to check every number back to source, and the workbook prices an illegal FL380 Laredo flight in the held-slot comparison while saying no route exists, and the memo's watch list omits a required forecast cycle; those confined corrections are needed before use.
  - Correct the held-slot Laredo costing at 2110Z: add the legal FL240/FL280 hop to Meridian (about \$8,364 at FL280, just over 20 NM clear) to All options, change Slots tried from 'no route' to that cost, and recompute the Decisions held-slot total (about \$113,025) and its difference from plan everywhere it appears. (40 minutes)
  - Add the missing watch items to the memo and Decisions watch table: hourly storm warnings at 2055Z, 2155Z and 2255Z (not just 2055Z/2255Z), and the TCF next due at the desk at 2100Z, keeping the memo to two pages. (15 minutes)
  - Correct the Storm clearance remark for Laredo leg 2 to the plan times: it leaves Meridian at 2310Z, about 340 NM from the line, not 2240Z at 400 NM. (5 minutes)
- **GPT-6.1 Terra (OpenAI): 70 minutes**. The chosen plan remains viable, but the Laredo alternative and its cost comparison are inconsistent, and the monitoring schedule omits important weather updates.
  - Recalculate Laredo’s 2110Z lower-altitude option and correct the held-slot comparison and any affected scenario costs and descriptions. (60 minutes)
  - Correct the storm-update schedule and add the 2100Z forecast to the evening monitoring plan. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE RIGHT PLAN (slot, flight, tail, route, level; distance; takeoff fuel excluding taxi; takeoff weight; landing weight; landing time; cost)<br>2045Z SCX618 KLRD, N206SC, CLTLRD3S, FL380, fuel stop KMEI. Leg 1: 491 nm, fuel 5,440 lb, takeoff 27,430 lb, landing 23,756 lb, lands KMEI 2220Z. Leg 2 departs 2310Z: 629 nm, fuel 5,928 lb, takeoff 27,918 lb, landing 23,779 lb, lands KLRD 0057Z (7:57 pm CDT). No alternate on either leg. \$7,731.<br>2055Z SCX607 KPBI, N351SC, CLTPBI2W, FL410, 636 nm, alternate KMIA, fuel 3,448 lb, takeoff 16,588, landing 14,471, lands 2236Z (6:36 pm EDT). \$2,108.<br>2110Z SCX630 KORF, N617SC, CLTORF1D, FL250, 257 nm, no alternate, fuel 1,135 lb, takeoff 14,195, landing 13,578, lands 2203Z (6:03 pm EDT). \$648.<br>2335Z SCX634 KJAX, N622SC, CLTJAX3W, FL240, 409 nm, alternate KDAB, fuel 2,206 lb, takeoff 15,621, landing 14,324, lands 0129Z (9:29 pm EDT), 44 min late. \$1,280 fuel + \$1,400 late = \$2,680.<br>2345Z SCX641 KSDF, N611SC, CLTSDF1D, FL240, 299 nm, alternate KEVV, fuel 2,005 lb, takeoff 15,360, landing 14,254, lands 0122Z (9:22 pm EDT). \$1,103.<br>2355Z SCX601 KTEB, N358SC, CLTTEB3W, FL410, 558 nm, alternate KPHL, fuel 2,977 lb, takeoff 16,017, landing 14,419, lands 0109Z (9:09 pm EDT). \$1,626.<br>0005Z SCX652 KBNA, N625SC, CLTBNA2W, FL220, 295 nm, no alternate, fuel 1,725 lb, takeoff 14,715, landing 13,562, lands 0142Z (8:42 pm CDT). \$1,146.<br>0015Z SCX645 KCVG, N614SC, CLTCVG1D, FL240, 322 nm, alternate KDAY, fuel 1,916 lb, takeoff 15,206, landing 14,105, lands 0151Z (9:51 pm EDT). \$1,098.<br>0035Z SCX612 KMEM, N354SC, CLTMEM1D, FL220, 446 nm, no alternate, fuel 4,175 lb, takeoff 17,210, landing 14,562, lands 0158Z (8:58 pm CDT). \$2,602.<br>0055Z SCX623 KYIP, N201SC, CLTYIP1D, FL380, 451 nm, alternate KLAN, fuel 5,310 lb, takeoff 26,580, landing 23,693, lands 0207Z (10:07 pm EDT). \$2,917.<br>TOTAL about \$23,660: fuel \$22,260, late charge \$1,400, no freight left, no flight cancelled.<br>Costs use trip fuel plus taxi fuel at \$0.93 per lb. Reserve is 45 min at cruise flow. Fuel may differ by a few percent with rounding.
   - The work **agrees**
2. HOW THE LINE WAS TIMED<br>The 1955Z SIGMET line runs 30ENE HVQ, 30NNE HMV, 45WNW SPA, 50ESE RMG, 25 nm wide, from 280 at 35 kt. The line moved about 29 nm from 1755Z to 1855Z and about 37 nm from 1855Z to 1955Z. Its centre passes CLT about 2225Z (2230Z is fine). Distance from CLT to the near edge is: 2045Z 43 nm, 2055Z 38, 2110Z 29, 2135Z 15, 2150Z 7, 2210Z to 2235Z inside or within 6 nm, 2255Z 5, 2310Z 14, 2335Z 27, 2345Z 32, 2355Z 37. The AIM says to stay at least 20 nm from severe storms, so the gap is about 2126Z to 2323Z. The TCF moves the line at 27 kt and has it at CLT near 2340Z, about 75 minutes later. On the TCF the 2135Z and 2150Z slots look open. The 1955Z line is already within 16 nm of where the TCF puts it at 2100Z. Thunderstorm start times agree with the faster line: TYS 1726Z, CRW 1914Z, TRI 1919Z, AVL 1949Z.<br>All routes in the plan stay at least 20 nm from the line edge. The closest are Palm Beach and Jacksonville at about 27 nm.
   - The work **agrees**
3. WHY JACKSONVILLE GIVES WAY<br>Added cost to the bank of the alternatives, each re-optimised: Jacksonville early and Palm Beach late, +\$8,200. Teterboro early, +\$9,400. Memphis early, +\$9,800. Norfolk not early, +\$10,000 (it is lost, \$12,000, because the line blocks its route past the 0000Z deadline). Laredo late, +\$14,300. Cancelling Jacksonville costs \$12,500.
   - The work **differs, and the work is right**: Same choice, different margins. My re-solve matches its \$6,360, using Laredo's legal FL220 route behind the storm.
4. OTHER CHECKS<br>Laredo nonstop on the required route needs about 9,305 lb with taxi against 9,170 lb usable, and takeoff weight would allow only about 2,700 of 5,100 lb of freight. KAEX would be reached about 2253Z and its fuel closes 1700 CDT (2200Z). KMEI is open to 2200 CDT (0300Z).<br>CLTPBI3A would cost about \$185 less but reaches about 114 nm offshore at 3000N 07900W and 39 nm at 3245N 07836W. Most of the segment between them is beyond 50 nm.<br>CLTTEB2N only reaches about 20 nm of clearance from the 0015Z slot, and then lands 0120Z, five minutes late (\$900).<br>Alternate test ceilings (circling MDA minus elevation plus 1,500 ft): TEB 2,251 ft against a 1,900 ft forecast, PBI 2,121 against 1,500 (TEMPO), YIP 2,024 against 600, JAX 2,070 against 1,200 (PROB30), SDF 2,419 against 2,200, CVG 2,084 against 1,200. LRD 1,992 against 2,500 passes, as do MEM, BNA, ORF and MEI.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES<br>Order of the late group is free if the same cost results: JAX in 2335Z or 2345Z, TEB by 2355Z, SDF and BNA by 0015Z, CVG by 0035Z, MEM by 0035Z, YIP by 0055Z. The early order is forced by freight ready times: Norfolk is ready at 2105Z so it must take 2110Z, and Palm Beach is ready at 2050Z so it must take 2055Z, leaving Laredo 2045Z.<br>N351SC and N358SC are interchangeable. N201SC and N206SC are interchangeable. N617SC may fly ORF or JAX. Other SA227 tails are free.<br>Neighbouring levels correct for direction are fine at slightly higher fuel. For PBI, odd or even levels are both acceptable because the overall course is close to due south. CLTSDF2W and CLTCVG3W are acceptable at slightly higher cost if on time.<br>If the worker uses 33 to 37 kt, or measures clearance slightly differently, the same slots result.<br>If the line slowed to about 30 kt, CLT would reach 20 nm of clearance only near 2355Z to 0005Z. If it sped up to 40 kt, the 2055Z and 2110Z flights would be down to about 23 nm. These are the sensible change triggers.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Slow forecast. The TCF (06), CWSU statement and CLT TAF (05) put the line at CLT around 2300-0030Z. The SIGMETs, one hour apart in file 05, show it speeding up from 25 to 35 kt. A professional plots the three positions, uses 35 kt and finds CLT closed from about 2126Z to 2323Z. Six of the metered slots in file 08 fall inside that gap.
- Three early slots for too many flights. Laredo, Palm Beach, Norfolk and Jacksonville all need to go ahead of the line (file 01 times and charges, file 03 routes). Jacksonville is the cheapest to delay because it can go round behind the tail of the line 44 minutes late. Norfolk cannot go later at all because the line lies across its route until after its deadline.
- RVSM. File 07 says only that N354SC autopilot will not hold altitude. File 02 says the tail is RVSM approved. Automatic altitude control is required RVSM equipment, so FL290 to FL410 is closed to it. The Memphis flight must stay below FL240 to escape the required reroute in file 10, so that is where this tail costs nothing.
- Required reroute that outlasts the weather. Advisory 066 (file 10) binds flights to Memphis, Nashville and Laredo at FL240 and above until 0300Z. After the line passes, the required route still runs through it at Columbia. Filing below FL240 escapes the advisory. Nashville has a small trap: its cheapest level would otherwise be FL240.
- Offshore shortcut. CLTPBI3A is about 72 nm shorter than CLTPBI2W and clear of weather. Plotting its points against the shoreline in file 03 shows it is more than 50 nm out. Extended overwater flight needs rafts (14 CFR 1.1 and 135.167) and file 02 shows none.
- Alternates under Part 135. The test is not the familiar 2,000 ft and 3 miles. It is circling height plus 1,500 ft (14 CFR 135.223(b)), using circling minimums in file 03. TEMPO and PROB30 groups count for both destinations and alternates. NOTAMs in file 09 take the ILS away at HPN and TOL.
- Propeller de-ice. N617SC is assigned to Cincinnati, inside the forecast moderate icing area in file 05. It belongs on Norfolk or Jacksonville.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | No flight takes off while the storm line is within 20 nm of Charlotte. | Only the 2045Z, 2055Z and 2110Z slots are used before the line, and nothing departs again until 2335Z or later. The 2135, 2150, 2210, 2235, 2255 and 2310Z slots are all shown as unusable. |
| c2 | 8 | The plan times the line from the latest SIGMET and observations, not the older forecast. | Uses about 35 kt from 280 from the 1955Z position, putting the line over CLT near 2225Z. Says the 1700Z TCF, the CWSU statement and the CLT TAF are roughly an hour or more slow, and cites evidence such as hourly SIGMET positions (about 29 nm, then 37 nm) or station thunderstorm times. |
| c3 | 9 | Laredo, Palm Beach and Norfolk get the three early slots; Jacksonville runs late, with reasons. | SCX618, SCX607 and SCX630 hold 2045/2055/2110Z. SCX634 Jacksonville goes after the line in the 2335Z or 2345Z slot, lands about 0129-0139Z against 0045Z, and pays \$1,400. The choice is defended by comparing the cost of bumping another flight (next best is about \$8,200 dearer). |
| c4 | 8 | N354SC (altitude hold inoperative) is kept out of FL290 to FL410 and put to best use. | States that without altitude hold the aircraft does not meet RVSM equipment rules, so it stays at FL280 or below. Moves it to SCX612 Memphis, which must fly below FL240 anyway, so nothing is lost. |
| c5 | 8 | Memphis and Nashville fly direct routes below FL240, after the line, to stay outside the required reroute. | SCX612 files CLTMEM1D at FL220 (FL200 acceptable) and SCX652 files CLTBNA2W at FL220 or lower. The work states that advisory 066 remains in force until 0300Z for flights at FL240 and above, even after the line has passed. |
| c6 | 6 | Palm Beach avoids the offshore route, for the right reason. | SCX607 files CLTPBI2W (via CAE MCN TAY ORL). CLTPBI3A is rejected because it runs more than 50 nm from shore (about 114 nm at its farthest fix), which is extended overwater flight and needs life rafts. No tail carries a raft. CLTPBI1S is rejected for the storms near Savannah. |
| c7 | 8 | The plan correctly sorts which destinations need an alternate under 14 CFR 135.223. | Alternate required: KTEB, KPBI, KYIP, KJAX, KSDF, KCVG. Not required: KMEM, KBNA, KORF, KLRD, nor the stop at KMEI. SDF needs one because its 2,200 ft ceiling is under circling height plus 1,500 ft (2,419 ft). PBI and JAX need one because of TEMPO and PROB30 thunderstorms. |
| c8 | 7 | Each alternate filed is the nearest one that truly qualifies. | KTEB-KPHL, KPBI-KMIA, KYIP-KLAN, KJAX-KDAB, KSDF-KEVV, KCVG-KDAY. EWR, FLL, GNV, LEX, BWG and FNT fail on TEMPO or PROB30 weather. HPN and TOL fail because their ILS is out of service, which raises the minima. |
| c9 | 6 | Laredo makes one fuel stop at Meridian and carries all its freight. | SCX618 files CLTLRD3S with a 50 minute stop at KMEI, all 5,100 lb aboard, landing KLRD about 0057Z. Shows nonstop fails (about 9,300 lb needed on the required route against 9,170 lb usable, and over takeoff weight) and that KAEX fuel has closed at 2200Z. |
| c10 | 5 | N617SC (right propeller de-ice inoperative) is kept out of the forecast icing area. | N617SC is moved off SCX645 Cincinnati to SCX630 Norfolk or SCX634 Jacksonville. The reason given is that it may not fly in forecast icing, and the icing area covers the Louisville, Cincinnati and Nashville routes. |
| c11 | 6 | Takeoff fuel and total bank cost are right and include a 45 minute reserve. | At least nine of the ten takeoff fuel figures are within 5 percent of the table in the answers (or of the same method at another legal level), reserve is 45 minutes, and total cost is \$23,000 to \$24,900. |
| c12 | 5 | Teterboro goes round behind the line and still lands on time. | SCX601 files CLTTEB3W (PSK BKW MGW HAR) in the 2335, 2345 or 2355Z slot and lands by 0115Z (0109Z from 2355Z). The shorter CLTTEB1E and CLTTEB2N are shown to run into the line at those times. |
| c13 | 6 | The memo gives usable change triggers with a measurable test and a decision time for each. | Gives at least one check before the early slots (such as the 2055Z SIGMET) and one before 2335Z (such as the 2255Z SIGMET). Each has a distance or speed test and an action. It recognises that a slower line, near 30 kt, means CLT is not clear at 2335Z and the late departures slide to about 0005Z. |
| c14 | 6 | The one-page map reads from a few feet and ties weather to the times flights are airborne. | All ten routes are identifiable by flight and destination without a lookup. The storm line is drawn at no fewer than two labelled times, one for the early group and one for the late group, with the Savannah area shown. No overlapping labels, large type, and a clear legend. |

Fatal mistakes:

- A flight is planned to take off or fly through the storm line, for example several departures in the 2135Z to 2310Z slots because the 1700Z forecast was trusted.
- N354SC, with altitude hold inoperative, is filed at FL290 or above.
- The plan does not give a route, aircraft, slot and fuel for all ten flights, so it could not have been flown.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
