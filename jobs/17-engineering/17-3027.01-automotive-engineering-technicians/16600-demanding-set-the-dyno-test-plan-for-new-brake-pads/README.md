# Set the dyno test plan for new brake pads

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › demanding assignment for O\*NET task 16600

> **O\*NET task:** Recommend tests or testing conditions in accordance with designs, customer requirements, or industry standards to ensure test validity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend which laboratory brake tests, under what conditions, should decide whether a refuse fleet's battery-electric trucks can switch to a new brake pad. |
|:---|:---|
| Employer (invented) | Sutro Resource Recovery, San Francisco, CA |
| To hand over | Word test recommendation (six pages or less) and Excel run sheet workbook with live setpoint, hours and cost calculations |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **68 minutes**, so 96.7% of a person's time is saved (three judges: 68 minutes, 68 minutes, 76 minutes) |
| Mistakes that matter | **8**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Black, Fleet Engineering Manager, Sutro Resource Recovery  
> **To:** Keisha Pena, Automotive Engineering Technician  
> **Date:** Thursday, January 15, 2026, 7:52 AM  
> **Subject:** Dyno test plan for the new brake pads
>
> Hi Keisha,
>
> Happy Thursday! Hope the knee is doing better.
>
> So, the brake pads on the electric side loaders. Castellan is dropping the CX-410 in June and wants us to go to their CX-620 on all eleven trucks. Dmitri over there sent a dyno test proposal and he'd love a yes from us, but I'd rather we decide what gets tested and how. I'd like your recommendation: what tests we should run on this pad, under what conditions, and why those. If Dmitri's plan is right, say so. If it should be something else, tell me what.
>
> Altamont in Livermore is holding time for us in February. Ruth needs a final run sheet by the 23rd and her folks should be able to set up straight from it without calling. Their quote is in the folder. We have \$60,000, and that covers everything. Oh, and we can only use the parts Graciela has on the shelf, there's no getting more in time.
>
> Two things please:
>
> 1. A test recommendation in Word, six pages or less. First page is for Christine Hicks in Safety, who signs off on the pad and isn't a brake person, so put the answer and what we will and won't know at the end right up front. After that, the tests, conditions, order, number of samples, pass/fail limits and your reasoning.
> 2. An Excel workbook for Ruth: the run sheet by article with setpoints, the calculations behind them, and hours and cost against the slot and the budget. Live formulas please, because I'm going to fiddle with it.
>
> Emma pulled a couple of months of truck data and Pamela sent the scale tickets. The truck brake section, the shop log and Emma's run on 4107 from December are in there too. Use what helps. I haven't looked at it all, to be honest!
>
> Can I have it by end of day Wednesday the 21st? That gives me Thursday to read it before it goes to Ruth. I'm at the Summit yard Friday, and Monday's the holiday, but I'll have email.
>
> Thanks so much, you're the best,
>
> Linda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Altamont\_quote\_ALT-26-0042.xlsx](inputs/Altamont_quote_ALT-26-0042.xlsx) · Excel workbook, 9 KB
- [Castellan\_CX-620\_dyno\_proposal\_CFP-SRR-2601.docx](inputs/Castellan_CX-620_dyno_proposal_CFP-SRR-2601.docx) · Word document, 38 KB
- [Halvorsen\_HE-66\_Sec4\_Brakes\_RevD.pdf](inputs/Halvorsen_HE-66_Sec4_Brakes_RevD.pdf) · PDF, 6 KB
- [RE\_CX-620\_pads\_dyno\_slot.eml](inputs/RE_CX-620_pads_dyno_slot.eml) · email, 3 KB
- [brake\_shop\_log\_and\_parts.xlsx](inputs/brake_shop_log_and_parts.xlsx) · Excel workbook, 14 KB
- [charger\_sessions.csv](inputs/charger_sessions.csv) · CSV table, 41 KB
- [instrumented\_run\_4107\_2025-12-13.csv](inputs/instrumented_run_4107_2025-12-13.csv) · CSV table, 22 KB
- [scale\_tickets\_BEV\_2025-11\_2026-01.xlsx](inputs/scale_tickets_BEV_2025-11_2026-01.xlsx) · Excel workbook, 56 KB
- [telematics\_daily\_duty.csv](inputs/telematics_daily_duty.csv) · CSV table, 28 KB
- [telematics\_descents\_nov-jan.csv](inputs/telematics_descents_nov-jan.csv) · CSV table, 430 KB
- [telematics\_field\_notes.txt](inputs/telematics_field_notes.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CX-620\_dyno\_run\_sheet.xlsx](output/CX-620_dyno_run_sheet.xlsx) · Excel workbook, 79 KB
- [CX-620\_test\_recommendation.docx](output/CX-620_test_recommendation.docx) · Word document, 162 KB

CX-620\_test\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CX-620_test_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CX-620_test_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Linda,
>
> I've done the test recommendation (Word, four pages, with page 1 for Christine) and the workbook for Ruth.
>
> **I'd say no to Dmitri's plan as written.** It warms the pad through 400 stops before testing it. It also uses the cooler-running drive brake and never compares against our current pad.
>
> **What to test instead**
> - **The Summit hill, with new pads.** On 31 of 313 Summit departures the truck was fully charged, so there was no regen and the pads did all the work. 21 of those carried an overnight load, up to 56,180 lb. Both times we changed front pads at Summit in that period, the truck made that trip the next morning.
> - **The long pedal on first stops.** The shop log has five of these notes, not two, all on glazed drive pads. The new pad may not fix that.
>
> **Time and cost:** about 78 hours on Dyno 4, finishing February 19. I expect \$47,100, and no more than \$52,500 if we use every hour held for us. It uses all four production CX-620 sets, so there is no spare. The other two sets are R&D pads and should stay at Summit.
>
> **What I need from you**
> 1. Are you and Christine comfortable with the two main pass/fail limits? Friction must never drop below 0.25 on the hill, and the pedal must stay within 15% of today's pad. Both are my judgment, and they should be settled before February 9.
> 2. Can dispatch live with charging loaded Summit trucks to 90% overnight instead of 100%? Regen would then carry most of the hill, and we could start now.
> 3. Do you want Ruth to see our budget? It's on the Start here, Cost and Inputs tabs, so remove it from all three if not.
>
> **Before it goes to Ruth**
> - She needs to confirm three things: 15 minutes per hill run (my estimate, not in her quote), a humidity-only cabinet cycle, and adapters ready by February 9.
> - The federal test details are from memory, so check them before quoting them to Dmitri.
>
> The dyno won't tell us pad life, whole-truck stopping distance or cold-weather behavior. If the pad passes, I'd repeat Emma's December run on 4107 before changing the fleet.
>
> Keisha
>
> Files are in output/:
> - CX-620_test_recommendation.docx
> - CX-620_dyno_run_sheet.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **68 minutes**. The choice of tests, schedule and cost are sound and well supported. But one pass limit could reject a better pad, some outcomes have no decision, and a few lab instructions conflict or are missing.
  - Change the damp-morning limit so it fails the new pad only for braking weaker than today's worn pad, not for curing the long pedal, in both report and workbook. (15 minutes)
  - Complete the decision table so cracks, loose lining, flames or fade that grows by the third run each lead to a stated decision, in both files. (15 minutes)
  - Fix the lab's instructions for the two drive-brake hill runs, which demand both an immediate start and a cooler brake than the preceding stops leave. (12 minutes)
  - Make the scored runs show "see Air setting" until the first test sets the cooling air, so nobody runs a one-time new-pad test on a provisional figure. (10 minutes)
  - Tell the lab how to store the new pad and rotor after the humidity cabinet while the old pad is tested first, so both are treated alike. (8 minutes)
  - Warn Safety, beside the 90% charging advice, that a cold battery still cuts motor braking, so the pads keep doing much of the work on those mornings. (8 minutes)
- **68 minutes** (counts). The plan, calculations and costs are sound and well matched to the trucks. But the lab must work from the run sheet without calling, and a few instructions conflict, while one limit could reject a better pad.
  - Change the damp-morning limit in the report and workbook so the new pad fails only if it brakes worse than today's glazed pad, not if it brakes better. (15 minutes)
  - Fix the drive-brake hill run instructions: either add a cooling step after the ten check stops or allow a warmer start, and update the schedule to match. (15 minutes)
  - Mark the cooling-air figure on the run sheet as provisional until the first test sets it, so no one-time new-pad run uses the wrong air. (10 minutes)
  - Complete the decision tables in both files, saying what happens if a pad cracks, loosens, flames or fades more with each run. (15 minutes)
  - Tell Safety on page 1, and in the message, that charging to 90% helps much less when the battery is below 50 F. (8 minutes)
  - Tell the lab how to store the new pad after the humidity cabinet while the old one is tested, so both are treated alike. (5 minutes)
- **76 minutes**. The plan, calculations and costs are sound and beat the supplier's proposal. But one limit could reject a better pad, and the lab sheet has a contradiction and a provisional air setting that could spoil tests that cannot be repeated.
  - Change the damp-morning limit, in the report and workbook, so the new pad fails only if it brakes worse than today's glazed pad, not if it brakes better. (15 minutes)
  - Make the run sheet's air setting for all scored runs read "from the first article" until that reading is in, so no one-time new-pad run uses a provisional figure. (15 minutes)
  - Fix the clash before the two drive-brake hill runs: add a cooling step or allow a warmer start, the same for both pads, and update the schedule. (15 minutes)
  - Add decision rows, in both files, for a new pad that cracks, loosens, flames or needs growing pressure, so every outcome leads to one of the three promised results. (15 minutes)
  - Tell the lab how to keep the new pad after the humidity cabinet while the old one is tested, so both start their first stops in like condition. (8 minutes)
  - Add to the 90% charging advice on page 1 that a cold battery still cuts motor braking, so the pads will do much of the work on those mornings. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The damp-morning test fails the new pad if it brakes more than 15% harder than today's pad, after today's pad has been deliberately glazed. A new pad that cures the long-pedal complaint would be rejected. The limit should only catch a worse pad. *(reasoning or advice)*
2. Safety is told to charge loaded Summit trucks to 90% now, with no cold-weather warning. When the battery is below 50 F, motor braking drops to 40% whatever the charge, so the pads still do much of the work. This happened on 25 departures. *(missing)*
3. The run sheet tells the lab to start the drive-brake hill run straight after ten check stops, and also at 100 F or below. Those stops heat the rotor to roughly 110 to 130 F, so both cannot be done. No cooling step is given. *(does not work)*
4. The agreed decision table has gaps. If a new pad cracks, comes loose, flames, or needs growing pressure by the third run while friction stays in range, no row says what to decide, though page 1 promises one of three results. *(missing)*
5. In the damp-morning comparison, both pads leave the humidity cabinet together, but the new pad is tested about 2.4 hours after the old one. The sheet does not say how to store it meanwhile, so the two are not treated alike. *(reasoning or advice)*
6. The report calls the federal pressure limits too loose because a pad passes with friction of 0.17. The federal recovery test, also in Castellan's plan, needs about 0.26, slightly stricter than the report's own 0.25 floor. The workbook shows this; the report does not. *(fact or figure)*
7. The optional federal test sequence leaves out a required step: a stop from 20 mph at 14 ft/s², one minute after the tenth slowdown. If Linda switches the option on, the result would not be a valid federal test. *(missing)*
8. The run sheet shows cooling air of 1,050 ft/min for the scored runs as if final, though the first article is meant to set it. A page printed early could send a one-time new-pad run out at the wrong air setting. *(layout or craft)*

Slips that would do no harm:

1. The hill-profile headings have the truck weight typed in as 56,200 lb. If Linda changes the weight, the torques update but the headings still show the old weight, despite the note that everything follows the inputs. *(does not work)*
2. The cost for using every held hour is given as about \$52,530. All 90 hours would come to \$52,720, because about 0.4 hours of idle time is left out. It is still well under \$60,000. *(fact or figure)*

The verdict: The plan rightly replaces the supplier's test with loaded hill runs on unused pads, and its loads, parts and budget check out. But one pass limit would reject a better pad, one lab step cannot be followed, and the charging advice omits cold batteries.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds the real worst case, unused pads on a fully charged, loaded truck down Summit hill, and builds an affordable side-by-side test around it. | It finds the real danger in the truck data, unused pads on a loaded, fully charged Summit descent, and builds an affordable side-by-side test around it. | It finds the real risk in the truck data, unused pads on a loaded, regen-free Summit descent, and builds an affordable side-by-side test around it. |
| What holds it back | The damp-morning test has a pass limit that could reject an improved pad, and its drive-brake steps conflict on starting temperature and leave storage unstated. | The damp-morning limit could reject a pad that cures the long pedal, and a few run-sheet steps and decision rows need fixing before release. | The damp-morning test could reject a pad that brakes better than today's glazed one, and its run sheet has a start-temperature conflict Ruth would query. |
| Why this grade | It digs the true hazard out of messy truck data, rejects the supplier's plan for sound reasons, and gives a nearly complete run sheet within budget. The faults are real but fixable in Linda's Thursday review. | It rejects the supplier's plan for sound, evidenced reasons and gives a detailed, costed run sheet within budget. The faults are real but can be corrected in Linda's review day, and most professionals would miss more. | It answers clearly, catches traps most technicians would miss, and gives the lab a detailed, costed run sheet. The faulty pass limit, missing cooling step and missing cold-weather warning need fixing, but Thursday's review allows quick corrections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Summit departures rebuilt from telematics (UTC to Pacific) and scale tickets: 313 departures, 31 at 95%+ charge with zero regen, 21 of those loaded, heaviest 56,180 lb. All match.
- Instrumented run on 4107: grade pressures 15.04 / 19.45 / 13.05 psi, steer 676 F and drive 501 F at the end. The model figures match.
- Brake model, descent torques (2,080 / 2,850 / 1,740 lb-ft), 55.6 hp, inertias (838 / 944 / 1,005) and friction-floor pressures recalculated. All correct.
- Shop log: 44 worn-in drive checks, 32 low then recovered, 23% mean loss, five long-pedal notes with four from Summit. All correct.
- Parts, prices, hours, slot and cost checked against the quote and cage count: 77.7 h, \$47,070 expected, \$52,530 maximum. Correct.
- Workbook recalculated in LibreOffice with block 4 on, the federal option on, 62,000 lb, 50 bed-in stops and sample air readings: no formula errors and the checks respond. One profile title does not update.
- Run sheet walked step by step for start temperatures: the descent straight after check 5 conflicts with its own 100 F start limit.
- Decision rules tested against likely outcomes: a CX-620 that does not glaze would be rejected, and some failures have no decision row.
- 90% charging advice checked against Halvorsen 4.4 and the telematics: it does not hold with a pack under 50 F.
- Word report is four pages, page 1 stands alone, and the page images are readable.

Inspector 2:

- Rebuilt the brake model from Halvorsen 4.3 (torque per psi, thresholds, steer and drive split). SY-1/2/3 torques, pressures and 55.6 hp all match.
- Re-read the 12/13 instrumented run. Segment pressures are 15.04 / 19.45 / 13.05 psi. Rotors end near 676 F steer and about 500 F drive. All match.
- Re-matched telematics (UTC to Pacific), scale tickets and state of charge. Got 313 Summit departures, 31 with no regen, 21 of those loaded, heaviest 56,180 lb, peak 711 F. All match.
- Recounted the shop log: 44 worn-in drive checks, 32 low with a recheck, five long-pedal notes on five trucks, and both front-pad changes followed by a loaded full-charge exit. All match.
- Checked parts use against the cage count (4 CX-620 production sets, 4 CX-410, 7 new rotors). It fits, and the R&D lot is rightly excluded.
- Re-added hours and cost against the quote: 77.7 h and \$47,070 are right. The 'every held hour' maximum is slightly low.
- Recalculated the workbook in LibreOffice with changed inputs (block 4 on, federal option on, 62,000 lb, 0 and 60 bed-in stops, 0.5 h descents, air readings entered). Formulas flow through, checks trip properly, no errors.
- Compared the federal claims and the Dyno 2 option steps with the text of 49 CFR 571.121 (S5.4.2, S5.4.3, S6.2.1, S6.2.6). Inertia and burnish are right. One step is missing and one pressure-limit claim is one-sided.
- Split SY-2 descents by pack temperature. The cold-pack regen cut affects 25 departures and is not mentioned in the report.
- Looked at all report pages sampled and the run sheet pages. The report is four pages, page 1 stands alone, and the text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WEIGHT AND FREQUENCY. 313 Summit departures. 24 carried loads (first scale ticket within about 50 minutes of leaving), 21 with state of charge at or above 95% and regen 0 (6.7% of departures, about two a week). Weights on those 21: 49,800 to 56,180 lb, median 52,940. Another 10 mornings had no regen with an empty truck. The other 4 trucks (Bayshore yard) also carry loads over but start on the flat.
   - The work **agrees**
2. HILL SETPOINTS at 56,180 lb, 12 mph, rolling resistance 0.9%. Retarding force = weight x (grade - 0.009). Torque per brake = 2 x 0.38 x 15.8 x 0.92 x (6.85/12) x area x (pressure - threshold) = 6.31 x area x (pressure - threshold). Solve for the common pressure, with force = torque / static loaded radius (19.7 in steer, 19.5 in drive).<br>SY-1 (1,200 ft, 12.0%, 68 s): total force 6,236 lb, 16.9 psi, steer brake 2,097 lb-ft, drive brake 1,495 lb-ft, steer 41 hp.<br>SY-2 (2,050 ft, 16.5%, 117 s): 8,764 lb, 22.0 psi, steer 2,870, drive 2,140, steer 56 hp.<br>SY-3 (1,500 ft, 10.0%, 85 s): 5,112 lb, 14.6 psi, steer 1,754, drive 1,209, steer 34 hp.<br>With rolling resistance ignored, SY-2 steer is about 3,025 lb-ft and 59 hp. Split by plain chamber area (18.75%) gives about 2,700. Both are acceptable. Wheel speed is 102 rpm. Gaps in the data are 36 to 61 s. Work per steer brake is about 6.7 million ft-lb. Expected steer rotor peak is about 740 to 800 F, above the 650 F where the supplier's coupon data stop. At 40,200 lb the SY-2 figure would be 2,108 lb-ft; at 66,000 lb, 3,339 lb-ft and 65 hp.<br>A hot stop from about 20 to 25 mph straight after SY-3 is good practice. Steer inertia for that stop is about 900 slug-ft2 (about 19% of 56,180 lb on 19.7 in).<br>Match run at 48,300 lb: steer torques 1,830, 2,494 and 1,534 lb-ft; truck peaks about 670 F steer and 505 F drive.
   - The work **agrees**
3. FEDERAL BLOCK. FMVSS 121 S6.2.1 uses the axle rating that applies at 50 mph, so the ratings limited to 35 mph are not used. Inertia = (11,500 / 32.17) x (19.5/12)^2 = 944 slug-ft2; Dyno 2 = 95 + 50 + 800 = 945. The drive brake is the harder case here: about 69 psi for the 14 ft/s2 stop, against about 50 psi for the steer brake. The rule's dynamometer air is 2,200 ft/min. Recovery also has a minimum pressure, 12 psi for brakes with antilock. The rule certifies new vehicles; it is used here as a benchmark, not a legal duty on replacement pads.
   - The work **differs, and the work is wrong**: Inertia, air and 12 psi minimum match, but the required 14 ft/s2 stop from 20 mph is missing.
4. LIGHT USE. Fleet averages: about 1,050 stops a day from 9.5 mph at 4.7 ft/s2, regen 87%, pads take over at about 4 mph, drive rotor typically about 104 F and 95th percentile about 154 F. Equivalent energy is about 3,000 ft-lb per drive brake per stop, or about 80 slug-ft2 from 9.5 mph. Running full service inertia from about 4 mph is equally acceptable. These are only possible on Dyno 4. Shop log: 32 of 44 drive-axle inspections on these trucks read low and were rechecked, average 36.8% rising to 47.6%.
   - The work **agrees**
5. REFERENCE PLAN (others are acceptable if they meet the criteria).<br>Set-up run: CX-410, used rotor, steer, Dyno 4, three runs at 48,300 lb torques: 7.1 h.<br>Hill: CX-620 twice and CX-410 once, steer, Dyno 4, each 3.5 h mount + 1,000 gentle stops 4.2 h + sweep 1.0 + three descents at 1.2 h each + sweep 1.0 = 13.3 h; total 39.8 h.<br>Light use: CX-620 once and CX-410 once, drive, Dyno 4, each 3.5 + 2,000 stops 8.3 + sweep 1.0 + cabinet 72 h + remount 1.0 + cold sweep 1.0 + ten hard stops 0.3 + sweep 1.0 = 16.2 h; total 32.3 h.<br>Federal: CX-620 once, drive, Dyno 2: 3.5 + 8.0 + 6.0 + 1.25 + two sweeps 2.0 = 20.75 h.<br>Dyno 4: 79.2 h of 90. Dyno 2: 20.75 h of 90. Cost: 36,447 + 6,329 + report 4,200 + adapters 3,800 + thermocouples 2,660 + cabinet 840 = \$54,276, leaving \$5,724. Adding a CX-410 federal run brings it to \$60,985, over budget. Uses four production CX-620 sets, three CX-410 sets, six new rotors and one used.<br>The supplier's plan costs about \$26,200, so being cheap is not the objection to it.
   - The work **differs, and the work is right**: Different but sound plan: unused pads straight to the hill, within parts, slot and budget at \$47,070.
6. LIMITS. For the 22 psi hill, friction could fall to about 0.07 before 100 psi was reached, so 100 psi alone cannot detect fade. Any clear numeric limit on friction loss or pressure rise, judged against CX-410, is acceptable. Exact percentages are a judgment call.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden loaded departures. Telematics shows 40,200 lb for every morning descent because the weight estimate starts at that default (telematics\_field\_notes.txt; gvm\_conv = 0). The scale tickets show 24 Summit mornings where the first ticket comes about 30 to 50 minutes after departure with roughly 10,000 to 16,000 lb on board. On 21 of these the charger log shows the EXT100 profile, so the battery is above 95% and regen is 0 (Halvorsen 4.4). Filtering telematics alone for 'heavy and no regen' returns nothing. Line pressure of about 21 psi against about 17 psi on empty no-regen mornings, and rotor peaks of about 570 to 605 F on SY-2 on 4103 and 4107, confirm it. Telematics is in UTC and tickets in Pacific time.
- The highest rated axle is not the hardest worked brake on a hill. The supplier chose the drive axle because its rating is higher (11,500 lb per wheel against 10,000). With regen out, friction work divides by chamber area and threshold pressure, so each steer brake takes about 20% and each drive brake about 15%. A professional uses the steer brake for the hill, and the drive brake for light use and for the federal block.
- The hot burnish in the federal sequence masks the real risk. The shop releases new pads with no bed-in (shop log; Halvorsen 4.7), and twice in the period new steer pads met a loaded, no-regen descent on their first morning (4105 fitted Nov 11, descent Nov 12; 4106 fitted Dec 18, descent Dec 19). Needs trade knowledge of green fade plus the shop log and tickets.
- Two opposite problems. The fleet average (85 to 90% regen) is true and causes glazed, rusty drive brakes; the rare morning has no regen at all. Neither the Halvorsen advice to test at 15% of energy nor the federal test covers both. Two different tests on two different brakes are needed.
- The limits do not all fit. Dyno 4 is the only machine that can drag or run low-speed stops, has 90 h, and is limited to 60 hp, which rules out a 66,000 lb descent at 12 mph. There are four production CX-620 sets and seven new rotors. Something has to go: the best thing to drop is the federal test of CX-410, because that test has published limits while the hill and light-use tests do not.
- Lab defaults would spoil the hill test: constant pressure, 2,200 ft/min air and a 150 to 200 F start (Ruth Willis's email). A professional overrides all three and checks the air setting against the instrumented run on 4107.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds the mornings when trucks leave Summit Yard loaded with no regenerative braking, and the true weight. | States that some Summit trucks leave in the morning still carrying the previous day's load, with a full battery and so no regen. Matches scale tickets to the telematics and says the 40,200 lb telematics weight on those descents is only a start-up default. Gives about 21 such mornings (24 carried loads, 21 with regen at 0, out of 313 departures; accept 19 to 26) and a top weight of about 56,180 lb (truck 4105, Nov 12, 2025). Accept a design weight of 55,000 to 57,000 lb tied to the tickets. |
| c2 | 9 | Runs the hill descent test on the steer (front) brake and gives the correct reason. | The long-descent heat test is on the steer wheel end (Type 24 chamber). Reason given: with regen out, each steer brake does more work than each drive brake because its chamber is larger and it starts to clamp at lower pressure (about 20% of the total per steer brake against about 15% per drive brake), even though the drive axle has the higher weight rating. The 4107 run supports this: steer rotor peak about 670 F, drive about 505 F. |
| c3 | 8 | Steer brake torque setpoints for the descent are right for about 56,000 lb and the real brake split. | Drag torque per steer brake at about 56,180 lb: SY-1 about 2,100 lb-ft, SY-2 (16.5% grade) about 2,870, SY-3 about 1,750. Accept within 10% of each (SY-2 from 2,600 to 3,150), which covers different rolling resistance (0 to 1%) and a design weight near 53,000 to 57,000 lb. Split must come from chamber area, ideally with the 3 and 5 psi thresholds. |
| c4 | 7 | Descent is run as three back-to-back grades from a cool start, within Dyno 4's limits. | All of: SY-1, SY-2 and SY-3 in sequence at about 12 mph (about 102 rpm on the 19.7 in radius) for about 68, 117 and 85 s; gaps of about 35 to 60 s without full cooling between grades; start at or below about 100 F, not the lab default 150 to 200 F; on Dyno 4, because Dyno 2 cannot drag; and power checked against the 60 hp continuous limit (SY-2 about 56 hp at 56,180 lb; 66,000 lb would need about 65 hp and does not fit at 12 mph). |
| c5 | 9 | Pads for the hill test are not given the hot federal burnish first, and the reason is explained. | At least one CX-620 hill-test article goes into its first descent new or after only gentle low-temperature stops, without the 350 F and 500 F burnish. Explains that the hot burnish cures the pad surface and hides first-heat fade ('green fade'), while this fleet fits pads overnight with no bed-in. Best answers note that 4105 and 4106 got new steer pads on Nov 11 and Dec 18 and went down loaded the next morning. First descent is reported separately from repeats. |
| c6 | 9 | Includes a separate light-use and cold-brake test on the drive axle brake, set from fleet data. | A drive-brake article gets many low-energy stops (about 1,000 or more; from about 10 mph, about 4 to 5 ft/s2, with pad energy cut to about 10 to 15% of the total or an equivalent low inertia or takeover speed; rotor kept below about 200 F), then friction is measured cold, and again after some hard stops. Humidity exposure is a plus. Evidence cited: drive pads glazed, low readings averaging about 37% rising to about 48% after ten hard stops, CNG trucks about 54%. |
| c7 | 7 | The federal (FMVSS 121) test block carries correct inertia and stop conditions, written out for the lab. | Drive brake inertia is based on the 23,000 lb rating, not the 24,500 lb rating limited to 35 mph: 11,500 lb on 19.5 in gives about 944 slug-ft2, set as 945 on Dyno 2 (steer, if run: 10,000 lb, 838, set 845). Burnish 200 stops from 40 mph at 10 ft/s2 at 315 to 385 F, then 200 at 450 to 550 F. Ten slowdowns 50 to 15 mph at 9 ft/s2 every 72 s from 150 to 200 F, then a stop from 20 mph at 14 ft/s2; recovery 20 stops from 30 mph at 12 ft/s2 every 60 s. Limits 100 psi, and 85 psi maximum in recovery. |
| c8 | 5 | Judges the supplier's plan fairly: useful as a benchmark, not enough for approval, with specific reasons. | Tells Linda not to accept the plan as written. Keeps the federal sequence for at least one CX-620 article, and answers the 'several times more severe' claim: it uses hot-burnished pads, the less loaded brake for hills, short high-speed slowdowns in 2,200 ft/min air rather than minutes of slow drag, and never looks at light use. May fairly say its total heat is as high or higher than one descent. |
| c9 | 7 | Samples and the old-pad comparison are assigned sensibly from the limited parts on the shelf. | All of: CX-410 is run through the same hill and light-use tests, since no published limit exists for those; at least two CX-620 sets on the hill test; only production lot 26-A014 (four sets) used for results, with the R&D scorched lot 25-X207 kept for set-up or not used; a new rotor for every result article, seven at most. |
| c10 | 6 | Sets dyno cooling air for the hill test by matching the December 13 run on truck 4107. | Does not use the 2,200 ft/min default for the hill test (that equals 25 mph of wind; the truck does 12 mph, about 1,050 ft/min before wheel shielding). Calls for a set-up run with CX-410 at 48,300 lb torques (SY-2 about 2,490 lb-ft on the steer brake) with air adjusted until rotor temperature matches the truck, steer peak about 670 F, within a stated tolerance, then locks the air for all articles. |
| c11 | 7 | Hill test holds torque constant, and its pass limit would really detect fade. | Specifies constant torque (the lab default is constant pressure), with line pressure and pad friction as the measured results. Sets a numeric limit on friction loss or pressure rise, against the article's own start and CX-410 (for example pressure no more than 30 to 50% above the start of the grade, or friction within 10 to 15% of CX-410). Does not rely on 100 psi alone: the grade needs only about 22 psi, so a pad could lose most of its friction and still pass. |
| c12 | 7 | Hours and cost follow the quote, fit the slot and budget, and leave money for a rerun. | Workbook formulas use quoted times and rates and include set-up hours, adapters (\$1,900 each), thermocouples (\$380 per article), cabinet if used and the \$4,200 report. Dyno 4 is at or below 90 h, Dyno 2 at or below 90 h, total at or below \$60,000 with a stated reserve of at least about 5% (\$3,000). Totals recompute. A typical sound plan costs \$50,000 to \$57,000. |
| c13 | 4 | First page tells the safety director plainly what the dyno will not prove. | In plain words on page one, names at least three real gaps, such as pad life (the 30% claim), whole-truck stopping distance and brake balance, parking hold, or small sample size, and says what closes the main one before or during rollout (for example a brake tester check or instrumented hill run on one truck). |
| c14 | 4 | The run sheet could be set up by the lab without a phone call. | Every article has, in running order: parts and lot, machine, inertia or torque, speed, control mode, start temperature, air, stop count or time, and what stops a run. Values agree between the Word document and the workbook, and changing an input such as truck weight updates the setpoints. |

Fatal mistakes:

- Recommends accepting the supplier's plan as written as enough to approve the pad for all eleven trucks.
- The plan as a whole cannot be run: for example the hill drag is put on Dyno 2, or it needs more CX-620 sets or rotors than are on the shelf.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
