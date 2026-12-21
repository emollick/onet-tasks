# Diagnose electric shuttle range loss and battery claims

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 16437

> **O\*NET task:** Design or analyze automobile systems in areas such as aerodynamics, alternate fuels, ergonomics, hybrid power, brakes, transmissions, steering, calibration, safety, or diagnostics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why ten electric shuttles lost range, which battery packs to claim under warranty, and which bus can run each new route from May 4. |
|:---|:---|
| Employer (invented) | Berryessa Coach & Shuttle, San Jose, CA |
| To hand over | Excel workbook and a memo of up to three pages in Word |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 28) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: nothing, nothing, 24 minutes; three more on the confirmed mistakes: 45 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dennis Hughes <dhughes@berryessashuttle.com>  
> **To:** Fatima Stevens <fstevens@berryessashuttle.com>  
> **Date:** Tuesday, April 14, 2026, 4:52 PM  
> **Subject:** FW: Electric bus batteries, warranty and the May 4 blocks
>
> Hey Fatima,
>
> See Glenda's note below. This one's yours if you're up for it. Matthew finished full capacity checks on all ten buses in March, and everything I could round up is in the folder: his logs, the trip and charger exports, work orders, the Norvane paperwork and Latoya's new blocks.
>
> What I'd like back by Friday:
>
> - A workbook with your numbers, bus by bus, so Matthew and Wei can follow how you got there (.xlsx).
> - A memo to Glenda, three pages tops, that I can forward as is (.docx). Tell her what's really going on with each bus, which packs we send a claim on and when, what the shop does next and in what order, and which bus runs which block from May 4. If something in the plan doesn't work, say so and tell her what you'd do about it.
>
> Nobody's going to be around to answer questions this week, so make the call where you have to and say what you assumed.
>
> Thanks a bunch,  
> Dennis
>
> ---------- Forwarded message ----------  
> **From:** Glenda Jenkins <gjenkins@berryessashuttle.com>  
> **Date:** Tuesday, April 14, 2026, 10:18 AM  
> **To:** Dennis Hughes  
> **Cc:** Latoya Woods, Wei Johnston  
> **Subject:** Electric bus batteries, warranty and the May 4 blocks
>
> Dennis,
>
> Drivers have been telling us since winter that the electric buses don't go as far as they used to. The dashboard now has five of them under 80% battery health: E02, E03, E04, E06 and E08. The Norvane warranty is five years and the first buses hit that in May, so Wei is ready to put in claims on those five. I want to be sure we're sending the right ones and not missing the window.
>
> Latoya also needs to lock the new blocks that start Monday, May 4. She has nine blocks and ten buses and wants to know which bus can do which one on a hot day and still get home.
>
> Can somebody who knows these buses sort this out for me in plain English?
>
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025-11-03\_charging\_to\_80.eml](inputs/2025-11-03_charging_to_80.eml) · email, 1 KB
- [E25\_vehicle\_data\_sheet.pdf](inputs/E25_vehicle_data_sheet.pdf) · PDF, 3 KB
- [NES350\_pack\_warranty.pdf](inputs/NES350_pack_warranty.pdf) · PDF, 5 KB
- [SG-350\_service\_guide\_extract.pdf](inputs/SG-350_service_guide_extract.pdf) · PDF, 44 KB
- [capacity\_check\_notes\_mkim.txt](inputs/capacity_check_notes_mkim.txt) · text, 1 KB
- [capacity\_checks\_mar2026.xlsx](inputs/capacity_checks_mar2026.xlsx) · Excel workbook, 194 KB
- [cell\_snapshots\_mar2026.csv](inputs/cell_snapshots_mar2026.csv) · CSV table, 25 KB
- [charger\_sessions\_2026Q1.csv](inputs/charger_sessions_2026Q1.csv) · CSV table, 45 KB
- [fleet\_status\_2026-04-10.xlsx](inputs/fleet_status_2026-04-10.xlsx) · Excel workbook, 7 KB
- [may4\_blocks\_rev3.xlsx](inputs/may4_blocks_rev3.xlsx) · Excel workbook, 7 KB
- [trip\_energy\_2026Q1.csv](inputs/trip_energy_2026Q1.csv) · CSV table, 38 KB
- [work\_orders\_aug25\_apr26.xlsx](inputs/work_orders_aug25_apr26.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Electric\_bus\_battery\_workbook.xlsx](output/Electric_bus_battery_workbook.xlsx) · Excel workbook, 536 KB
- [Memo\_electric\_bus\_batteries.docx](output/Memo_electric_bus_batteries.docx) · Word document, 41 KB

Memo\_electric\_bus\_batteries.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_electric_bus_batteries.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_electric_bus_batteries.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dennis,
>
> The memo to Glenda (three pages, from Fatima, dated April 15) and the workbook are done. The memo is ready to forward.
>
> **Three things can't wait for Friday**
> 1. **Park E05 now.** Its right rear brake looks to have been dragging since the February 6 parking brake cable job. By my estimate the pad reached its 3 mm limit about two working days after April 10. The battery is fine.
> 2. **E07 needs a warranty claim, and it isn't on the dashboard list.** The current sensor we fitted in October reads about 7% high, which hides a worn pack. It measures 77%, and the claim line is 80%. The last safe day for Norvane to have the claim is May 6; I'm aiming for April 22.
> 3. **Matthew needs to find the April to July 2025 service records.** Norvane wants 12 months of history, and our folder starts August 6. Without those records the claim isn't complete.
>
> **The rest in short**
> - **Claims:** send E07, then E03 by April 30. Wei should hold E02, E04, E06 and E08. They would likely be turned down, at \$6,200 each plus freight.
> - **E04:** it does test under 80%, but only because the module from E11 is out of step with the rest. It needs about nine days on a charger.
> - **May 4 blocks:** all nine can be covered on a 95 °F day if three things hold:
>   - Charging goes back to 100%.
>   - E08 gets a midday charge on block 301.
>   - E10 stays on block 302, which no other bus can do.
>
> **Glenda has two decisions to make**
> - Does she approve ending the 80% charging limit she set in November? The plan doesn't work without it.
> - Does she approve a rental as the spare while the two packs are away? It comes to about \$23,000, and the first order is due April 27.
>
> **What I assumed**
> - E05 has had no brake work since March 19.
> - Energy use per mile in summer matches this winter, plus A/C.
> - Norvane takes its full allowed time.
> - The warranty could end a day earlier than our tracker shows, so I used the earlier date.
> - The names in the workbook's shop plan are my suggestions, based on past work orders.
>
> Block 302 is the tightest: E10 gets home with 18% against the 15% minimum, and about 14% if things run slightly worse than planned. Trimming about three local miles would let E04, E05 or E08 back it up.
>
> Files are in output/:
> - Memo_electric_bus_batteries.docx
> - Electric_bus_battery_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It names the right two batteries to claim, catches the unsafe brake, and gives a bus plan that works. The known slips are side remarks; correcting them would not change the claims, repairs, bus assignments or decisions requested.
- **Nothing** (the middle answer). It picks the right two claims, catches a hidden worn battery and a dangerous brake, and gives every route a bus that gets home. The confirmed slips are small wording or backup points that change no main decision.
- **24 minutes**. The battery findings, claims and bus assignments are sound and well supported. But the memo overstates the safety margin on a hard warranty deadline, and its backup for one block breaks the planner's own rule.
  - Move bus E07's claim earlier than April 22, or plan an early completeness check with Norvane, and correct the "two weeks" claim in the memo, workbook and covering message. (12 minutes)
  - Rewrite the fallback for block 301 when bus E08 misses its midday charge: name the replacement vehicle and say it needs Latoya's exception to her no-swap rule. (12 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Say Norvane's reply could come as late as May 6, move E07's filing date earlier, request an early completeness check, and update the memo, workbook and cover message. (20 minutes)
  - Say an afternoon swap breaks the planner's rule and needs Latoya's approval, then name the spare that would finish block 301 in each period, after checking its charge. (25 minutes)
- **45 minutes** (counts)
  - Move E07's filing to the earliest workable day, have Norvane check the papers at hand-over, and correct the "two weeks" wording and April 22 date in memo, workbook and message. (20 minutes)
  - Say plainly that a mid-block swap breaks Latoya's rule and needs her exception, then name the stand-in for each period (E07, rental, E03) after checking it can finish the afternoon. (25 minutes)
- **50 minutes**
  - Move E07's claim delivery a few days earlier, say April 17 to 20, state honestly how little correction time remains, and update the date in the memo, workbook and cover message. (25 minutes)
  - Say that switching buses mid-route breaks the planner's rule and needs her approval, then name the spare for each period after checking it has enough charge for the afternoon. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says filing bus E07's claim on April 22 leaves two weeks to fix anything sent back. Norvane may take 10 working days to reply, which is May 6, the last safe day. That could leave no time to correct it. *(reasoning or advice)*
2. If bus E08 misses its midday charge on block 301, the memo says another bus should take the afternoon. The planner's rules forbid swapping buses mid-block. The memo neither admits this nor names a bus that could do it. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says five buses can run block 309 when charged to 80%. Today only three can. E04 and E05 qualify only after their shop work, a condition the workbook states but the memo omits. Ending the limit is still right. *(fact or figure)*
2. The memo puts overnight charging at about five hours by splitting the energy evenly over four chargers. Nine buses cannot divide evenly, so one charger must serve three and needs about 5.7 hours. It still fits overnight. *(fact or figure)*
3. The block 301 row shows 22% left beside "at least 25 minutes" of charging. The 22% assumes 30 minutes; 25 minutes leaves about 19%. That still clears the 15% minimum. *(fact or figure)*

The verdict: The work correctly finds which two batteries qualify for warranty claims, spots the dragging brake, and gives a workable bus plan backed by sound calculations. Its main faults are overstating the time to fix a rejected E07 claim and a backup that breaks the planner's no-swap rule.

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
| What it does best | It finds the hidden worn pack in E07, keeps four bad claims from going out, and catches E05's dragging brake. | It finds the hidden worn pack in E07, clears four wrongly listed buses and catches E05's dragging brake, all backed by traceable calculations. | It finds that E07, missing from the dashboard list, needs the most urgent claim, and that four of the five listed buses should not be sent. |
| What holds it back | It overstates the time to fix a returned E07 claim, and its fallback for block 301 breaks the no-swap rule. | It overstates the safety margin on E07's claim, and its fallback for a missed midday charge breaks the planner's no-swap rule. | It overstates the slack on E07's April 22 filing, and its fallback for block 301 breaks the planner's no-swap rule without saying so. |
| Why this grade | The claims, repairs and bus assignments are right and traceable, including traps many engineers would miss. The overstated claim cushion and the weak block 301 fallback need a quick fix but do not change the main decisions. | It sends the right two claims, catches a safety fault and gives a workable bus-by-block plan in plain English. Most engineers would miss at least one of these. The deadline and swap slips are easily fixed. | It correctly diagnoses all ten buses, catches a hidden warranty claim and a dangerous brake, and gives a workable bus plan in plain English. The deadline and backup slips are real but easily fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-integrated all ten March charge logs, netted off aux draw and converted with Table 5: E01 88, E02 87, E03 75-76, E04 78, E05 89, E06 82, E07 77, E08 90, E09 86, E10 94%. All match the workbook within rounding.
- Compared BMS with dispenser meters: D4 reads about 5% low and the E07 sensor about 7% high. Both confirmed.
- Cell snapshots: E03 group 47 is both first empty and first full, and E04 module 2 sits high. Both diagnoses hold, and the roughly 206 h bleed time checks out.
- Re-ran the traction regression (0.781 local, 1.081 freeway kWh/mi) and the 95 °F block energy. The pull-in percentages and the 80% limit table match.
- E05: the energy step starts after the Feb 6 cable job, not after the tires. The pad reaches 3 mm at about 71,932 mi, as stated.
- Checked weekdays, the 10 and 25 working-day counts, holidays, the 90-day release limit, rental days (28 + 29) and cost (\$23,370). All correct.
- Compared the claim margin with Norvane's reply time: an Apr 22 filing gets an answer as late as May 6, which is the last safe day.
- Checked the plan against Latoya's planning notes: the 301 fallback breaks the no-mid-block-swap rule.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Source data copied into the Data sheets matches inputs.
- Viewed the memo pages: three pages, legible, nothing overlapping.

Inspector 2:

- Recomputed all ten March capacity checks from the 30-second logs, with Table 5 temperature conversion. All match the submission within about 0.3 points: E03 76%, E04 78%, E06 82%, E07 77% by the D1 meter.
- Compared bus and dispenser readings over 522 overnight charges. D4 reads about 5% low and the E07 sensor about 7% high, as stated.
- Checked the cell snapshots. E03 group 47 is first empty and first full. E04 module 2 is last empty and first full. The claim and equalize calls are right.
- Reworked E04 equalizing: 37 to 41 Ah at 0.20 A gives about 186 to 206 hours. The dates given fit.
- Refit traction energy: 0.781 local and 1.081 freeway kWh/mi, same as the workbook. E05 rises about 13 to 14% after the February 6 cable job.
- Recalculated E05 pad wear: about 3.3 mm on April 10, reaching 3 mm about two working days later. Correct.
- Checked the 95 °F block table at 100% and 80% charge. The assignments all clear 15%, and only E10 can do block 302.
- Checked warranty dates, the 10 and 25 working-day periods, the 90-day release, rental days and cost. All correct.
- Checked the midday charge on block 301. The 22% figure needs 30 minutes on the charger; 25 minutes gives about 19%.
- Checked overnight charging with nine whole buses on four dispensers. The shortest possible time is about 5.7 hours, not 4.8.
- Viewed the memo pages and the main workbook sheets. The memo is within three pages, everything asked for is there, and no formula errors were found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW CAPACITY IS FOUND. For each test, add up BMS current over time during the charge, or take the dispenser's Ah and subtract the auxiliary current (about 2.2 to 3.0 A, 5 to 8 Ah). Divide by 350 and by the Table 5 factor for mean pack temperature.<br>Bus: BMS Ah / mean temp / percent of rated at 25 °C / dashboard / warranty end<br>E01: 302 / 18 °C / 88.0 / 85 / 2026-05-21. Healthy.<br>E02: 295 / 16 / 87.0 / 77 / 2026-06-04. Healthy, dashboard wrong.<br>E03: 262 / 21 / 75.5 / 76 / 2026-07-19. Weak group 47. CLAIM.<br>E04: 269 / 22 / 77.5 as tested, about 88.5 after balancing / 78 / 2026-08-12. Balance, no claim.<br>E05: 303 / 17 / 88.5 / 86 / 2026-10-08. Pack healthy, rear brake dragging.<br>E06: 270 / 11 / 81.4 / 79 / 2026-09-20. Passes narrowly, retest warm.<br>E07: 287 by BMS, 267 by charger / 20 / 77.4 (83.4 if the BMS is believed) / 84 / 2026-05-07. CLAIM, urgent.<br>E08: 302 / 15 / 89.5 / 79 / 2026-10-15. Healthy, dashboard wrong.<br>E09: 296 / 19 / 86.0 / 83 / 2026-11-05. Healthy.<br>E10: 325 / 20 / 94.0 / 93 / 2027-08-15. Healthy.
   - The work **agrees**
2. METER CHECK. For each night compute (BMS charge kWh + auxiliary kWh) / dispenser kWh. Nine buses give 1.00 on D1, D2 and D3 and 1.05 on D4. E07 gives 1.07 to 1.075 on D1 to D3 and 1.13 on D4. So E07's sensor is 7.5% high and D4's meter 5% low. If D4 is taken at face value E06 comes out near 77% and E09 near 82%, both wrong. The likely cause on E07 is that the replacement sensor does not match the scaling stored in the BMS (service guide section 2). Its September 2025 check was 282 Ah; a pack cannot gain capacity with age.
   - The work **agrees**
3. E04. At the empty end groups 11 to 20 rest at about 3.204 V, which is 12 to 13% charge in Table 3; the rest are at 2.90 to 3.00 V. Recovered capacity is about 269 / (1 - 0.13) / 0.99 = 310 to 312 Ah, 88 to 89%. It was 318 Ah in September 2025 before the module swap. Excess is 0.13 x 310 = about 40 Ah; at 0.20 A that is about 200 hours. It cannot balance while the limit is 80%, because groups never go above 3.40 V. Between April 14 and May 4 there is time if the bus is held on a charger for 8 to 9 days. Planning E04 as unbalanced (77.5%) or balanced and rechecked (88.5%) is acceptable if stated.
   - The work **agrees**
4. E05. Energy to move the bus = BMS kWh (E07 divided by 1.075) minus HVAC minus DC-DC. Fleet fit: 0.78 kWh per local mile and 1.08 per freeway mile, with 0.90 kW for DC-DC. E05 matches the fleet until February 6, then runs 0.12 kWh/mi above it (about 0.87 rising to 1.00 kWh/mi). That is several kilowatts of heat at the brake at road speed. Order of shop work: E05 first (now), then E04 on the charger, because the current service needs nine of ten buses. Fix E07's sensor or scaling and have D4's meter checked as well.
   - The work **agrees**
5. BLOCK ENERGY on a 95 °F day = 0.78 x (local + deadhead miles) + 1.08 x freeway miles + (0.90 + 4.2 kW) x key-on hours. Results in kWh: 301 117.2; 302 105.3; 303 95.9; 304 95.8; 305 96.0; 306 91.4; 307 84.1; 308 83.8; 309 77.4. Accept within 4%. A worker who carries winter energy per mile forward, heater included, will get different and wrong figures.
   - The work **agrees**
6. USABLE ENERGY from 100% down to 15% = Ah at 25 °C x 386 V x 0.85, in kWh: E01 101; E02 100; E03 87; E04 89 unbalanced, 102 balanced; E05 102 repaired; E06 94; E07 89; E08 103; E09 99; E10 108. Starting from 80%, even E10 has only about 83 kWh, so only 309 is within reach, and only for E05, E08 and E10.
   - The work **differs, and the work is right**: Usable energy matches within about 1%, but E01 and balanced E04 also just clear 309 at 80%.
7. ONE SOUND PLAN. 301 E08 with a midday top-up of at least 14 kWh; 302 E10; 303 E01; 304 E05 repaired; 305 E02; 306 E06; 307 E04; 308 E07; 309 E03; spare E09. The five stronger buses (E01, E02, E05, E08, E09) can be swapped freely among 301, 303, 304, 305 and the spare, and can also take lighter blocks; E01, E02 and E09 need about 16 to 18 kWh on 301. E03, E04 and E07 can be swapped among 307 to 309. A plan that puts E10 on 301 leaves 302 short and needs another fix for 302. E07 can stay in service until its pack is released, because Norvane allows 90 days after acceptance.
   - The work **agrees**
8. CLAIMS. Norvane must receive the complete E07 package by May 7, 2026, with the charger figure as the independent instrument (the meter class is 1% against the 1.5% allowed), and E03 by July 19. Both are far enough under 80% for a 1 to 2% measurement error not to matter. E04, E02 and E08 would cost \$6,200 each plus freight if sent. Each pack is away 25 working days, so release one at a time. While one is away nine buses cover nine blocks with no spare; a rental at about \$410 a day is the alternative.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- E07's current sensor, replaced October 21, 2025, reads 7.5% high. The bus then looks healthy (84%) but thirsty. Seen only by joining the trip file to the charger export. A professional trusts the independent charger meters once they are shown to agree with the other nine buses.
- Dispenser D4's own meter reads 5% low. E06 and E09 were tested on it. Comparing only the ten test sessions makes E06 look like a failed pack. A professional compares every bus on every dispenser across the quarter and separates bus faults from meter faults.
- E03 and E04 both test under 80% and look alike in the totals. Cell voltages at both ends separate them: a weak group is first to empty and first to fill, an out-of-balance module is highest at both ends. Warranty clause 3.4 excludes the second. This needs expert knowledge, the cell snapshots and the work order for the swapped module.
- E06 was tested cold after a night outside. Corrected to 25 °C it passes by just over a point. The right call is no claim now and a warm retest before September 20.
- E05 and E07 show almost the same high dashboard energy use (1.28 and 1.29 kWh/mi). E05's is real and starts in the week of February 9, after parking brake work. E07's is false and runs all quarter.
- The 80% limit was meant to protect the packs. On LFP cells it removes the full-charge reset and stops balancing, so dashboard health drifts. Starting from 80%, only block 309 is within reach, and only for the strongest buses.
- The plan does not all fit. Only E10 can run 302, nothing can run 301 without a top-up, the three weakest packs just fill the three light blocks, and there is no spare while a pack is away for repair.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | The list of packs to claim now is exactly E03 and E07. | Memo says to claim on E03 and E07 and on no others now. It rejects the general manager's list of five (E02, E03, E04, E06, E08) for E02, E04, E06 and E08. |
| c2 | 11 | E07's on-board current sensor is found to read about 7 to 8% high, hiding a failed pack. | States that E07's BMS current or energy reads about 7.5% high (accept 6.5 to 8.5%) compared with the charger meters, and that true capacity at 25 °C is about 77.4% of rated, 271 Ah (accept 76 to 79%), not the 82 to 84% the bus reports. Links it to the sensor replaced October 21, 2025, or shows the error on several dispensers. |
| c3 | 8 | Dispenser D4's meter is found about 5% low, and E06 and E09 are not marked down. | States that D4 reads about 5% low for every bus (accept 4 to 6%), so the D4 totals for the E06 and E09 tests are corrected or set aside. E06 stays near 81% and E09 near 86%. |
| c4 | 8 | The workbook gives each bus's capacity at 25 °C, as Ah or percent of 350 Ah, with correct values. | All ten within 1.5 percentage points of: E01 88.0, E02 87.0, E03 75.5, E04 77.5 as tested, E05 88.5, E06 81.4, E07 77.4, E08 89.5, E09 86.0, E10 94.0. These include the temperature correction. |
| c5 | 7 | E06 is held back as a near miss and given a retest before its warranty ends September 20, 2026. | Says E06 looks under 80% (about 77%) only because the pack was cold, about 11 °C, and is about 81% at 25 °C. Does not claim now, citing the thin margin or the \$6,200 inspection charge, and schedules a warm retest in summer, before September 20, 2026. |
| c6 | 10 | E04 is diagnosed as one out-of-balance module, not a worn-out pack, using cell voltages. | Says module 2 (groups 11 to 20), the module fitted from E11 in November 2025, sits about 12 to 13% of charge above the rest: it is highest at the empty end (about 3.20 V against 2.94 V) and first to fill, while the others stop near 3.37 V. Concludes capacity should return to about 88 to 89% (accept 86 to 91%) after balancing, so no claim. |
| c7 | 6 | Balancing E04 with its built-in bleed circuit is worked out as roughly 200 hours. | About 40 Ah (accept 35 to 48) at 0.20 A, so about 200 hours or 8 to 9 days plugged in at a 100% limit (accept 175 to 240 hours). The plan allows this time, or uses an outside module charger or discharger instead, and calls for a recheck afterwards. |
| c8 | 6 | E03 is shown to have one weak cell group, number 47, rather than an imbalance or a wiring fault. | Names group 47 (module 5) as both first to empty (2.90 V rested while the others are near 3.20 V) and first to fill (3.60 V), and says this pattern means low capacity that balancing cannot fix. |
| c9 | 8 | E05 is diagnosed as a dragging rear brake and pulled for inspection straight away. | Says E05's pack is healthy (about 88%) and it uses about 0.12 kWh more per mile (accept 0.09 to 0.15) from about February 9, after the February 6 parking brake work, not after the January 23 tires. Cites uneven rear pad wear (10 and 6 mm) or similar. Treats it as a safety matter (heat, fire or brake fade): inspect now, before more service. |
| c10 | 9 | The 80% charge limit is named as the reason the health readings cannot be trusted, and it is lifted. | Explains that with no full charges since November 3, 2025 the BMS has had no full-charge reset and estimates health from the flat part of the LFP voltage curve, so E02 and E08 read 77 and 79 when they are about 87 and 90. Recommends charging to 100% regularly, at least weekly and nightly for the May blocks, and says this suits LFP cells. |
| c11 | 7 | Every bus-to-block pairing for May 4 finishes with at least 15% left on a 95 °F day. | Nine blocks covered by different buses. E10 is on 302. E03, E04 (if not yet balanced) and E07 are only on 307, 308 or 309. E06 is only on 306 to 309. 303, 304 and 305 go to E01, E02, E05 (repaired), E08, E09 or a balanced E04. Block 301 is marked under c12, not here. |
| c12 | 4 | Block 301 is reported as too long for any bus on one charge, with a workable fix. | Says 301 needs about 117 kWh (accept 112 to 122), more than any bus can give while keeping 15%. Uses the 35-minute midday yard stop to add enough charge for the bus chosen: about 14 kWh for E08, 16 to 17 for E01 or E02 (roughly 20 to 25 minutes). A shortened block or a rental is acceptable if the stop is considered. |
| c13 | 3 | The two warranty repairs are timed so both packs are not away together. | Sends E07's complete claim so Norvane receives it by May 7, 2026, and E03's by July 19, 2026. Releases one pack at a time (25 working days each) and tells Glenda there will be no spare bus while one is away. |

Fatal mistakes:

- Recommends sending warranty claims on all five packs the dashboard flags (E02, E03, E04, E06, E08).
- Puts E03, E07 or an unbalanced E04 on block 301 or 302 with no extra charge, so the bus would run flat before getting home on a hot day.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
