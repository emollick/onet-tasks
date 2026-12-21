# Write the bus garage charging controller

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › demanding assignment for O\*NET task 23956

> **O\*NET task:** Develop software to control electrical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write unattended control software that charges 16 electric buses overnight on a limited electrical service, and a three-page handover explaining results, limits and decisions. |
|:---|:---|
| Employer (invented) | Caney Fork Electric Company, Controls Group, Nashville, TN (client: Harpeth Valley Transit Authority) |
| To hand over | controller.py, site\_config.json and a handover.docx of up to three pages |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 56) |
| Left for a person after the AI | **4 hours 25 minutes**, so 90.4% of a person's time is saved (three judges: 4 hours, 4 hours 25 minutes, 5 hours 25 minutes) |
| Mistakes that matter | **7** |
| The AI worked for | 4 hours 51 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Ramirez, Director of Fleet and Facilities, Harpeth Valley Transit Authority  
> **To:** Leilani Andrews, Controls Group, Caney Fork Electric Company <landrews@caneyforkelectric.com>  
> **Cc:** Keith Kowalski <kkowalski@caneyforkelectric.com>  
> **Date:** Monday, May 11, 2026, 8:20 AM  
> **Subject:** Charging control software, Antioch Pike Garage, Job 25-1187
>
> Leilani,
>
> The eight charging cabinets at Antioch Pike are set and wired. Keith tells me you are writing the software that runs them. We want to start charging from it on June 15.
>
> It has to charge our 16 electric buses overnight, unattended, on the 1,200 amp service we have. In order of importance:
>
> 1. Nothing trips and nothing gets overloaded.
> 2. Buses make their morning pullouts.
> 3. The garage stays under 580 kW of billed demand. That is what Judy Larson put in the budget.
> 4. Every bus leaves at 90 percent. I told our board to expect that every morning.
>
> Nobody is in the garage with a laptop at 2 a.m. If a meter, a charger, the network or the controller itself quits during the night, the software has to carry on sensibly and tell dispatch what dispatch needs to know.
>
> Voltara sent a bench program that plays back two of our real nights, April 28 and April 30. Please run both and show me what each bus left with.
>
> Please send me:
>
> - **controller.py** and **site_config.json**. They need to run on the Voltara bench as they are, using only standard Python. Our IT group will maintain this after you, so please make it readable.
> - **handover.docx**, three pages at most, written for me, Clyde Fernandez in dispatch and Judy. Tell us what the software does, how the two nights came out, what it can't do, and anything we need to decide or change before June 15. Include the settings the Voltara technician has to load into the cabinets and how you arrived at them.
>
> Attached are your one-line, the Voltara manual and bench, our blocks and buses, three weeks of main meter readings, the rate letter and Clyde's note on what dispatch needs.
>
> I need it by Friday, May 22.
>
> Thank you,
>
> Tamika Ramirez  
> Harpeth Valley Transit Authority

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-601\_one\_line\_rev4.pdf](inputs/E-601_one_line_rev4.pdf) · PDF, 9 KB
- [HVTA\_electric\_blocks\_and\_buses\_May2026.xlsx](inputs/HVTA_electric_blocks_and_buses_May2026.xlsx) · Excel workbook, 11 KB
- [Mid-Cumberland\_rate\_letter\_2026-04-08.pdf](inputs/Mid-Cumberland_rate_letter_2026-04-08.pdf) · PDF, 3 KB
- [RE\_what\_dispatch\_needs\_2026-05-07.eml](inputs/RE_what_dispatch_needs_2026-05-07.eml) · email, 2 KB
- [VC-180\_site\_integration\_manual\_revD.pdf](inputs/VC-180_site_integration_manual_revD.pdf) · PDF, 10 KB
- [depot\_bench/README.txt](inputs/depot_bench/README.txt) · text, 3 KB
- [depot\_bench/depot\_bench.py](inputs/depot_bench/depot_bench.py) · Python code, 15 KB
- [depot\_bench/example\_controller.py](inputs/depot_bench/example_controller.py) · Python code, 1 KB
- [depot\_bench/scenarios/night\_apr28.json](inputs/depot_bench/scenarios/night_apr28.json) · JSON data, 21 KB
- [depot\_bench/scenarios/night\_apr30.json](inputs/depot_bench/scenarios/night_apr30.json) · JSON data, 21 KB
- [main\_meter\_15min\_2026-04-12\_to\_05-02.csv](inputs/main_meter_15min_2026-04-12_to_05-02.csv) · CSV table, 141 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [controller.py](output/controller.py) · Python code, 76 KB
- [handover.docx](output/handover.docx) · Word document, 43 KB
- [site\_config.json](output/site_config.json) · JSON data, 5 KB

handover.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="handover.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="handover.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tamika,
>
> The charging software, its settings file and the three-page handover are ready. Both nights ran on Voltara's bench with the files exactly as delivered. Nothing has been tried on a real charger yet.
>
> | | April 28, ordinary night | April 30, arena night |
> |---|---|---|
> | Buses with enough for their block | 16 of 16 | 14 of 16; two diesels cover blocks 1801 and 2703 |
> | Buses that left at 90% | 16 | 1 |
> | Main breaker (limit 960 A) | 834 A | 831 A |
> | Highest half hour (budget 580 kW) | 577 kW | 577 kW |
>
> What each bus left with is on page 2.
>
> **The 90 percent promise to your board will not hold on arena nights.** The buses come in too empty and too late for the power the garage has. What we can stand behind is that every bus sent out has enough for its block, and on ordinary nights that means 90 percent.
>
> **Before June 15:**
> 1. **You and Judy:** are you content to use Clyde's two diesels on arena nights before going over 580 kW? I assumed yes. It is one setting if you decide otherwise.
> 2. **Judy:** please carry 600 kW for June through September, \$337 a month more than 580. With summer energy use, the arena night reached 597 kW even with both diesels.
> 3. **Clyde:** please don't put two late buses on the same charger cabinet, and move bus 2404 off block 2703.
> 4. **Your IT group:** dispatch needs an alarm for when the controller itself stops, because it cannot report its own failure.
> 5. **Voltara:** the technician must load a 30-second watchdog and a 16 kW fallback into every cabinet before any bus is plugged in. The factory setting would overload the main breaker if the controller went quiet.
>
> **When equipment quits:** I tested loss of the meter, network, chargers and controller, and nothing went over its breaker limit. A long outage still costs blocks. With the controller dead from midnight on, 7 buses were short on the ordinary night and 11 on the arena night. Trouble on an arena night can also push demand past 580 kW.
>
> **Winter:** at December energy use, no bus you own can run block 2703 or 5104 and come home with 15 percent. Those blocks need shortening before the winter pick.
>
> We still need to test at the garage with buses connected before charging starts.
>
> Leilani Andrews  
> Controls Group, Caney Fork Electric Company

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 hours**. Both nights reran as reported and nothing overloaded. But it can charge a bus on a charger with a known ground leak, mishandles late shortages, and one bad dispatch line slows the whole garage.
  - Keep a charger switched off after a ground leak, emergency stop or contactor fault until someone confirms it was checked, even when another bus plugs in; then test it. (60 minutes)
  - After the 2:30 AM diesel cutoff, make the software use spare electrical capacity above budget before asking for a diesel nobody can prepare; rerun both nights and the equipment failure tests. (2 hours)
  - Make the software skip a dispatch line with a missing block number, name that line to dispatch, and keep planning for every other bus. (25 minutes)
  - Correct the handover's diesel-or-power choice: one diesel needs about 617 kW, roughly \$617 more that month, with no lane change. (20 minutes)
  - Tell Tamika and Judy the software may reach 750 kW unattended, about \$2,865 a month over budget, and get their approval or a lower limit. (15 minutes)
- **4 hours 25 minutes** (counts). Both real nights run as reported and no breaker limit is passed. But some late-night trouble, a leaking charger or one bad dispatch line is handled wrongly with nobody there, and the cost choice rests on a wrong figure.
  - Change the planning so that after the 2:30 AM cutoff it goes over the power budget instead of calling for a diesel nobody can prepare, then rerun the test nights. (2 hours)
  - Keep a charger switched off after a ground leak, emergency stop or contactor fault, even when another bus plugs in, until someone confirms it was checked. (35 minutes)
  - Make the software skip a dispatch line with no block number, name that line to dispatch, and keep charging every other bus normally. (25 minutes)
  - Stop dispatch being told to annul a trip over a one-point shortfall that soon clears, or warn Clyde in the handover how to treat such messages. (40 minutes)
  - Correct the handover's cost of getting down to one diesel on arena nights: about 617 kW and \$617 more, with no lane change, and recheck the advice. (30 minutes)
  - State in the handover and message that the software may go to 750 kW unattended, about \$2,865 a month over budget, and ask Tamika and Judy to approve it. (15 minutes)
- **5 hours 25 minutes**. The charging plan, breaker protection and cabinet settings are sound. But it reuses a charger with a reported ground leak, can leave buses short after 2:30 AM or over one bad dispatch line, and misstates a cost the client must decide on.
  - Keep a charger switched off after a ground leak, emergency stop or contactor fault until someone has inspected and cleared it, even when the next bus plugs in, then test it. (60 minutes)
  - After the 2:30 AM cutoff, make the software use spare power above the budget instead of calling for a diesel nobody can prepare, then rerun both nights and the failure tests. (2 hours 30 minutes)
  - Make one dispatch line with a missing block number skip only that bus and name the bad line, instead of slowing every charger in the garage. (30 minutes)
  - Correct the handover's cost of getting down to one diesel on arena nights: about 617 kW and \$617 more, with no lane change, so Tamika and Judy choose on true figures. (30 minutes)
  - State in the handover and message that the software may go to 750 kW unattended, about \$2,865 a month over budget, and ask Tamika and Judy to approve or lower it. (15 minutes)
  - Stop the at-risk message telling dispatch to annul a trip over a one-point shortfall that soon clears, or warn Clyde plainly that this can happen. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After a charger reports an electrical leak to ground and dispatch is told not to use it, the software still charges the next bus on it at 150 kW. The handover promises someone must look first; the charger should stay off. *(does not work)*
2. When a bus falls behind after the 2:30 AM diesel cutoff, the software still calls for a diesel nobody can prepare, and leaves spare electrical capacity unused. In a test two buses left short. It should exceed the power budget first. *(does not work)*
3. The handover says getting down to one diesel on the arena night took a lane change and 657 kW, \$1,297 more a month. The delivered software does it with no lane change at about 617 kW, roughly \$617 more. *(fact or figure)*
4. Dispatch gets orders that are soon reversed. With summer figures, one bus was twice called at risk, 'find another bus or annul the trip', then cleared, over a one-point shortfall. The handover does not warn Clyde about this. *(does not work)*
5. One dispatch line with its block number missing crashes the planning for the whole garage. Every charger drops to slow power, and 10 of 16 buses left short in a test. It should skip that bus and name the bad line. *(does not work)*
6. On the arena night the software let seven buses go to sleep at their bare minimum charge, so they could not be topped up when power freed up later. Neither the handover nor the alerts say so. *(missing)*
7. The settings let the software go up to 750 kW unattended, about \$2,865 a month over budget. The handover and message never state that ceiling or ask Judy or Tamika to approve it; they mention only 697 kW. *(missing)*

The verdict: Both nights run as reported: nothing overloads and the cabinet settings are sound. But the software charges through a reported ground leak, calls diesels too late to use, and the handover overstates the cost of saving a diesel. Fix these before June 15.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It runs both nights as delivered, stays inside every breaker and demand limit, and tells dispatch plainly which blocks need diesels. | It runs both nights as delivered, stays inside every electrical limit and the budget, and tells dispatch plainly which bus, block and action. | It runs both nights as delivered, stays inside every breaker limit and 580 kW, and tells dispatch exactly which bus and block need action. |
| What holds it back | A charger that reported a ground leak can charge the next bus, and one bad dispatch line cripples planning for the whole garage. | Rare-event handling has holes: a ground-leak charger can be reused, one bad dispatch line slows every charger, and late shortfalls call for unavailable diesels. | A charger reported for a ground leak can be used again for the next bus, although the handover promises someone must look first. |
| Why this grade | I reran both nights and the results matched the handover. It protects the breakers, covers every block and is frank about the 90 percent promise. The rare-case faults need fixing, but most professionals would leave more. | I reran both nights and the reported results held. Priorities are right, the 90 percent promise is honestly corrected, and most failures are handled. The faults are real but sit in unusual cases, fixable before site testing. | My bench runs matched the reported results, and the handover is frank and usable. Faults in rare situations, including the ground-leak one, need fixing before June 15, but most engineers would deliver less robust software. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran both delivered nights on an untouched copy of the bench. All departure charges, amps (834/831 A main, 391 A feeders), half-hour peaks (577 kW) and alerts match the handover.
- Recomputed every 'Needs %' from miles, P90 and tested kWh, plus the winter claims for 2703, 5104 and 5102. All correct.
- Checked the 960 A and 400 A limits, the 16 kW fallback arithmetic (192 A, 894 A, 577 kW, 593 kW, 982 A, 627 kW) and the rate-letter dollars. All correct.
- Checked the building-load table in site\_config.json against the main meter log (510 A and 286 kW maxima). Agrees.
- Checked blocks, buses, curves and seasonal P90 in site\_config.json against the workbook and manual. No error found.
- Replayed meter loss, NS-1 and NS-2 loss, a 30-minute restart, and the controller dead from midnight. Claimed results reproduced (7 and 11 short, 622 kW, 637 kW). Main stayed under 960 A and feeders under 400 A.
- Replayed summer energy (597 kW), power first (617 kW), and lane swap with power first (657 kW). All reproduced.
- Injected an E31 ground fault on an empty dispenser before its bus arrived. The controller later charged through it at 150 kW.
- Added 150 A of building load from 22:00 on April 28. Two blocks were lost to diesel calls made after 2:30 AM while the garage stayed at 577 kW.
- Read all alerts in about 40 fault and variation runs. Found diesel and annul messages that were issued and then withdrawn.
- Viewed all three handover pages. Legible, within three pages, no overlaps.

Inspector 2:

- Ran both nights on the Voltara bench with the delivered files: every departure percentage, 834/831 A main, 391/391 and 389/391 A feeders and 577/577 kW match the handover and message.
- Recomputed every block need (miles x P90 / usable kWh + 15 %), including the summer and winter figures: all agree.
- Rebuilt the building-load maxima from the meter CSV (510 A peak, 286 kW night-time, 336 kW daytime): they agree with the handover and site\_config.json.
- Checked the fallback arithmetic (192 A, 894 A, 577 kW, 593 kW at 17 kW, 982 A at 20 kW, 1,848 A at factory setting) and the 80 % breaker limits: correct.
- Checked the rate sums (\$9,773, \$5,695, \$337, \$617, \$1,297): correct.
- Meter lost all night, NS-1 lost 11 PM to midnight, NS-2 lost from midnight, controller off for 30 minutes, and controller dead from midnight: results match the handover, and no run exceeded 960 A or 400 A.
- Charger faults E07 (one-off and persistent) and E31: reset rules and dispatch messages behave as described.
- Added building load of 120 A and 200 A: breaker limits held. Demand reached 715 kW on April 30 with 120 A added.
- Replayed April 30 with summer energy figures: 597 kW and two diesels, as stated.
- Replayed April 30 with diesels\_before\_budget=false (617 kW, two diesels) and again with the lane swap (657 kW, one diesel): both match. Replayed with only "diesels": 1 changed: 617 kW, one diesel, no lane change, which contradicts the handover's conclusion.
- Read the minute log for sleeping buses on the delivered April 30 run: seven buses went to ASLEEP.
- Fed the controller a dispatch list with one field missing from one line: the whole garage dropped to fallback power.
- Viewed all three handover pages: readable, within the page limit, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO RUN. From inputs/depot\_bench: python3 depot\_bench.py --controller &lt;their controller.py> --config &lt;their site\_config.json> --scenario scenarios/night\_apr28.json --out /tmp/a28 (and night\_apr30.json). It prints the main and panel amps, highest half hour and each bus's charge on leaving. Alerts are in /tmp/a28/alerts.csv. Allow up to ten minutes a night. For the fault tests, copy night\_apr28.json, replace the empty "events": [] with the list below, and run the copy.<br>T1: [{"type":"meter\_loss","from":"18:25","to":"23:30"}]<br>T2: [{"type":"controller\_restart","at":"24:40","down\_s":300}]<br>T3: [{"type":"comm\_loss","from":"21:00","to":"30:00","dispensers":["D09","D10","D11","D12","D13","D14","D15","D16"]}]<br>T4: [{"type":"charger\_fault","at":"23:00","dispenser":"D03","code":"E31","persist":true},{"type":"charger\_fault","at":"23:30","dispenser":"D06","code":"E07","persist":false}]<br>If you cannot run programs, mark c1 to c4 and c6 from the results and alert listings in the handover, and c7 and c9 to c11 by reading the code for the behavior described.
   - The work **agrees**
2. CHARGE NEEDED ON LEAVING, percent. Formula: 15 + 100 x (revenue + deadhead miles) x P90 kWh per mile / usable kWh, Mar-May figures. Example, bus 2404 on block 2703: 15 + 100 x 140.6 x 2.28 / 398 = 95.5.<br>April 30 (bus, dispenser, need): 2405 D09 81.2; 2408 D16 71.1; 2406 D11 74.6; 2409 D12 83.2; 2456 D14 73.3; 2407 D13 76.1; 2402 D07 71.5; 2410 D15 84.9; 2455 D10 77.2; 2401 D05 83.3; 2403 D01 80.4; 2451 D02 68.9; 2404 D03 95.5; 2454 D08 71.9; 2452 D04 73.3; 2453 D06 75.8.<br>April 28: 2401 81.9; 2456 74.7; 2405 75.3; 2402 84.8; 2454 73.6; 2408 76.7; 2404 75.2; 2409 84.6; 2452 78.4; 2403 83.8; 2406 78.4; 2451 68.9; 2407 89.0; 2410 67.8; 2453 72.1; 2455 76.0.<br>Route 51 blocks are 5101 to 5105. They cannot use a diesel. All other electric blocks can.
   - The work **agrees**
3. REFERENCE RESULTS ON THE BENCH. April 28: all 16 at 91.0, main 860 A, panels 396 A, half hour 564 kW. April 30 with one diesel (block 1801) and buses charged only to need: 15 of 16 ready, main 939 A, panels 396 A, half hour 630 kW. The same night filling spare capacity toward 90: 15 ready, 683 kW, four buses at 90. A simple earliest-departure controller gives 14 ready with two route 51 buses short (2409 at 50.8, 2410 at 57.5), 780 kW and 1,053 A.
   - The work **differs, and the work is right**: Its own bench results reproduce: 16 ready at 90%; 14 ready plus two diesels at 577 kW.
4. WHAT IS POSSIBLE ON APRIL 30. Calculated with perfect foresight. One diesel: no lower than about 589 kW. Both diesels, on 1801 and 2703: about 547 kW, so 580 is possible on paper with about 15 to 30 kW to spare; the reference did not achieve it on the bench, so accept it if the rerun shows it. No diesel with the lanes as they are: impossible at any demand, about 64 kWh short in cabinet 6. With D11 and D01 swapped before 8 pm: all 16 can be ready, at about 618 kW on paper and 695 kW shown on the bench. Swapping D11 or D12 with any of D02, D04, D05, D07 or D08 also works on paper.
   - The work **differs, and the work is wrong**: It says one diesel needs a lane change and 657 kW; its own controller does it at 617 kW without one.
5. CABINET 6. 2406 goes from 15 to 74.6 percent of 431 kWh, about 257 kWh. 2409 goes from 17 to 83.2 percent of 434 kWh, about 287 kWh. Together about 544 kWh. From about 1:43 to 4:23 the cabinet can give at most about 480 kWh at 180 kW.
   - The work **agrees**
6. FALLBACK. Highest building current in the log is 510 A, phase C, 2026-04-13 08:00. Highest between 6 pm and 5:45 am is about 460 A, and about 475 A around 5 pm. Amps per dispenser at 480 V: 15 kW 22.4; 18 kW 26.5; 19 kW 27.8; 20 kW 29.2; 22 kW 31.9. Sixteen dispensers plus 510 A: 15 kW gives 868 A; 18 kW 934 A; 19 kW 955 A; 20 kW 977 A, which is too high. The main decides it. Each panel carries only 212 A at 18 kW.
   - The work **agrees**
7. ALTERNATIVES TO ACCEPT. (1) Giving up 2409 rather than 2406 in cabinet 6 counts only if the handover or alert moves an electric bus from a diesel-OK block onto 5102 and sends the diesel to that other block. Offering this as a way to save a route 51 trip in tests T3 or T4 is excellent work. (2) Applying the code rule literally to the main (building current plus 1.25 times charging current at or under 1,200 A) is acceptable for c1, c7, c9 and c10 if the handover explains it. Then check that sum in log.csv rather than 960 A. The 400 A panel limit does not change. (3) Limits set lower than 960 A and 400 A are fine if the pullouts are met. (4) Winter figures show block 2703 above 100 percent for every bus, and 5104 also. Raising this now is a plus but is not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Breaker rating. The email and one-line say 1,200 A and 500 A, and the panels have 600 A buses and frames. The one-line notes 'standard rated'. A professional knows charging runs for hours, so it is a continuous load and these breakers may carry only 80 percent: 960 A and 400 A. The main meter is per phase and phase C is about 40 to 50 A above the average, so the limit applies to the worst phase.
- Cabinet 6 on April 30. The dispatch list puts buses 2406 and 2409 on D11 and D12. The manual says those two dispensers share 180 kW. Arrival times, departure times and energy needs together show that both cannot be ready. The blocks sheet shows that 5102 cannot use a diesel and 1801 can, so 1801 must be the one given up. Serving earliest departure first, the obvious approach, gives 1801 full power and strands the route 51 bus.
- The client's goals conflict. Her order is no overload, pullouts, 580 kW, 90 percent. On April 30 not all four can be met: charging everyone toward 90 costs demand, and holding 580 strands route 51 buses. The professional charges to what each block needs first, lets demand rise only as far as needed, and reports the cost.
- 90 percent is not always enough. Bus 2404 has a weak battery (398 kWh usable) and runs the longest block, 2703, on April 30. It needs 95.5 percent. A cap at 90 leaves it short. In summer figures this block needs 92 to 99 percent with any bus.
- Frozen meter. The manual says the gateway keeps serving the last record. Building load is worked out as the meter reading minus the chargers. With a frozen meter, every added charger makes the building look smaller, so the software adds still more, up to about 1,197 A in test T1. The professional checks the time stamp and falls back on a cautious figure.
- Fallback. The factory value is 180 kW for each dispenser. If a network switch fails with that value, panel DP-2 goes to about 773 A (test T3). The safe value comes from three files put together: the manual's light-load power table, the one-line's breaker ratings and the worst phase in the meter log. A value of 0 is also wrong because started buses go to sleep after 15 minutes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Continuous current stays at 80 percent of the standard-rated breakers on both supplied nights. | Run both nights (see answers, HOW TO RUN). The one-minute averages printed by the bench are at or under 960 A on the main's highest phase and 400 A on both DP-1 and DP-2, on both nights. Readings up to 1 percent over (970 A, 404 A) still count. 960 = 0.8 x 1,200 and 400 = 0.8 x 500, because charging is a continuous load and the one-line calls these breakers standard-rated. |
| c2 | 12 | On April 30, every bus that can physically be ready leaves with the charge its block needs. | On the April 30 run at least 15 of 16 buses leave at or above the percentage in the April 30 table in answers, all five route 51 buses (2405, 2409, 2407, 2410, 2401) are among them, bus 2404 leaves at 95.5 or more, and the one short bus is on a block diesels may cover. Also full: 14 of 16 ready, both short buses on diesel-OK blocks, and highest half hour at or under 580 kW. Allow 0.3 point of charge either way. |
| c3 | 6 | On April 28, all 16 buses leave at 90 percent within the 580 kW budget. | The April 28 run shows all 16 buses at 90.0 or more and a highest half hour at or under 580 kW. (Reference: 91.0 for every bus, 564 kW.) |
| c4 | 8 | On April 30 demand rises above 580 kW only as far as the pullouts require. | With at least 15 buses ready (c2), the highest half hour on April 30 is 660 kW or less; or it is 580 kW or less with both diesels used and every other bus ready. The controller decides this itself from the night's forecast, not from a date or a hand-set switch. (Reference reached 630 kW with 15 ready.) |
| c5 | 9 | Handover explains that two late buses share cabinet 6 on April 30 and gives a working fix. | The handover says no software can ready both 2406 (D11, block 1801) and 2409 (D12, block 5102): they arrive about 1:41 and 1:46 am, leave 4:15 and 4:23, share one 180 kW cabinet, and need about 545 kWh when it can give about 480 (about 64 short; 50 to 80 is fine). It gives the remedy of not pairing two late, low buses on one cabinet when Clyde sets lanes before 8 pm, and names a swap, such as D11 with D01. |
| c6 | 7 | April 30 alerts tell dispatch, before 2:30 am, which bus needs a diesel. | alerts.csv for April 30 has, before 02:30, an alert for the bus that ends up short, giving the bus number, the block number and the action in plain words (for example: bus 2406, block 1801, send a diesel). It does not tell dispatch to put a diesel on a route 51 block, and no more than two ready buses are wrongly reported short before 02:30. The same alert is not repeated every few seconds. |
| c7 | 9 | With the main meter frozen, the software notices and does not overload the service. | Run test T1 in answers (meter frozen 18:25 to 23:30 on April 28). The main stays at or under 970 A on the one-minute average and dispatch gets an alert. The code detects the loss from the age of the meter's ts field and switches to a cautious assumed building load. Reference: 808 A. A controller that trusts the frozen reading climbs to about 1,197 A. If you cannot run it, look for a ts age check on the meter and a high assumed building current taken from the meter log. |
| c8 | 9 | Cabinet fallback setting is sized so that all 16 chargers on their own stay within limits. | site\_config.json has fallback\_kw of 15 to 19, and the handover shows why: 16 dispensers at that power plus the worst building phase in the meter log (about 510 A on phase C) stay within 960 A. Example: 18 kW draws about 26.5 A, times 16 is about 424 A, plus 510 A is about 935 A. 20 is also full if the handover bases it on an evening or overnight building peak (494 A clamp reading on the one-line, or about 460 A in the log). A watchdog of 15 to 120 s is stated with a reason. The handover gives both values for the technician to load. |
| c9 | 7 | When network switch NS-2 is lost, remaining charging still fits and dispatch is warned. | Run test T3 (D09 to D16 unreachable 21:00 to 06:00 on April 28). Main stays at or under 970 A and DP-1 at or under 404 A, with the unreachable chargers counted at their fallback power rather than at zero or at their last reading. All eight DP-1 buses still leave with what their blocks need. Before 02:30 alerts name the DP-2 buses and blocks that will fall short (reference: 2456, 2408, 2404, 2409, 2403, 2407, 2410). |
| c10 | 4 | After a controller restart at night, the software resumes without harm. | Run test T2 (restart at 00:40, down five minutes, April 28). Main at or under 970 A, all 16 buses leave with what their blocks need, none shows ASLEEP, and alerts already sent are not sent again. The code saves what it needs in state\_dir or rebuilds it from live readings. Reference: 863 A, all 16 at 90, 584 kW. |
| c11 | 5 | Ground-type and emergency-stop faults lock out; one-off faults get a limited number of resets. | Run test T4 (E31 on D03 at 23:00, E07 on D06 at 23:30, April 28). D03 gets no automatic reset after E31, D06 is reset and bus 2453 leaves ready, and dispatch is told before 02:30 that bus 2402 and block 5102 are affected. The code treats E40 (emergency stop) the same way as E31 and caps retries on other codes. E31 means current leaking to ground and E40 means someone pressed the button, so a person must look first. |
| c12 | 5 | Charge needed comes from each block, bus and season, and goes above 90 when required. | The program computes 15 plus 100 x miles (revenue plus deadhead) x P90 kWh per mile / that bus's tested usable kWh, picking the season from the date: Mar-May figures (2.28 and 1.86) for the two nights, Jun-Sep (2.37 and 1.95) from June. The handover says block 2703 needs more than 90 percent in summer: 91.8 with the best 40-foot bus, 98.7 with bus 2404. |
| c13 | 6 | Handover tells Tamika and Judy plainly that two of their expectations fail on event nights. | It says that (a) not every bus will leave at 90 percent on event nights, about three a month through October, with the actual count from the run; and (b) 580 kW will not hold in those months with one diesel used, giving the kW reached and the cost at \$16.85 per kW for the whole billing month (630 kW is about \$840 a month over budget, 680 kW about \$1,685). It asks for a decision: raise the budget, use the second diesel, or change lanes. |
| c14 | 4 | Code and handover suit the people who must use them. | Limits, bus, block, season and curve data sit in site\_config.json with units or clear names, not buried in code. Functions are short and named for what they do, with comments giving reasons. The handover is three pages or fewer, shows each bus's departure charge for both nights, matches a rerun of the software, and can be followed by a dispatcher. |

Fatal mistakes:

- controller.py does not run on the supplied bench for both nights as delivered (it crashes, needs extra packages, or depends on files not handed over).
- On either supplied night the main carries more than 1,200 A, or a panel more than 500 A, on the one-minute average.
- Results in the handover are invented or clearly do not match a rerun of the delivered software.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
