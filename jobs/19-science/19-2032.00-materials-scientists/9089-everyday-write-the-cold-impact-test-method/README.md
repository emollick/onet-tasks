# Write the cold impact test method

[All jobs](../../../README.md) › [Science](../../README.md) › [Materials Scientists](../README.md) › everyday assignment for O\*NET task 9089

> **O\*NET task:** Devise testing methods to evaluate the effects of various conditions on particular materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a lab test method and matching Excel record workbook for measuring how cold and moisture change the impact strength of three snowboard binding plastics. |
|:---|:---|
| Employer (invented) | Lone Rock Snowsports, Burlington, VT |
| To hand over | Word test method (TM-147) and Excel record workbook, blank and filled with trial data |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **1 hour 50 minutes**, so 93.5% of a person's time is saved (three judges: 1 hour 45 minutes, 1 hour 50 minutes, 2 hours) |
| Mistakes that matter | **5**, and 4 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MLAB-2291: Test method for cold impact and moisture, binding baseplate resins**
>
> Requester: Pedro Vargas, Binding Engineering  
> Assigned to: Abebe Garza, Materials Lab  
> Opened: Tue 15 Sep 2026, 11:52  
> Needed by: Thu 24 Sep 2026  
> Priority: High
>
> Abebe,
>
> Typing this between two tooling reviews, sorry. We're choosing the MY28 baseplate resin. 204 is current, 231 and 236 are the candidates. I have no test I trust for what cold and water do to them. Shirley ran trials in August, and she'll tell you herself they weren't a method yet.
>
> I need two things:
>
> 1. The test method, in Word, on Frances's template. TM-147 is reserved for it. Notched Charpy on molded bars, +23 down to -30 °C, with the bars dry, normal and soaked. Timothy Baker has to be able to run it without asking Shirley. Richard Hernandez's lab at Addison Molded Products will run it too, and they should get the same numbers we do.
> 2. The record workbook, in Excel. One resin lot per file, raw readings in, results out. Send it blank and ready to use, plus a second copy with Shirley's August numbers for 204 loaded so I can see it working.
>
> What it has to fit:
>
> - Addison sends 200 bars per lot. That's the lot, spares and checks included.
> - One technician, three weeks from bars on the bench to results.
> - If two resins differ by 15% at the same condition, I need to be able to see it and believe it.
> - Equipment we already have. Nothing to buy.
>
> No pass/fail limit please, I'll set that after 204 has been through. And I'm not asking which resin to pick.
>
> Addison molds the bars the week of the 28th and Frances wants to sign before then. Everything we have is attached. I'm in reviews until Thursday.
>
> Pedro

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cold\_impact\_trials\_Aug2026.xlsx](inputs/Cold_impact_trials_Aug2026.xlsx) · Excel workbook, 17 KB
- [Equipment\_register\_extract.xlsx](inputs/Equipment_register_extract.xlsx) · Excel workbook, 9 KB
- [Resin\_datasheets\_204\_231\_236.pdf](inputs/Resin_datasheets_204_231_236.pdf) · PDF, 6 KB
- [Returned\_baseplates\_email.eml](inputs/Returned_baseplates_email.eml) · email, 2 KB
- [TM-000\_RevF\_Test\_method\_template.docx](inputs/TM-000_RevF_Test_method_template.docx) · Word document, 39 KB
- [Trial\_notes\_S\_Hart.docx](inputs/Trial_notes_S_Hart.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TM-147-F1\_RevA.xlsx](output/TM-147-F1_RevA.xlsx) · Excel workbook, 80 KB
- [TM-147-F1\_RevA\_204-Aug2026.xlsx](output/TM-147-F1_RevA_204-Aug2026.xlsx) · Excel workbook, 85 KB
- [TM-147\_RevA.docx](output/TM-147_RevA.docx) · Word document, 137 KB

TM-147\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TM-147_RevA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TM-147_RevA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pedro,
>
> The test method and the record workbook are ready: a blank copy, plus one loaded with Shirley's August numbers for 204. I tested the blank with a made-up full lot, and the means, scatter and lot comparisons matched a separate calculation. I used LibreOffice, so open both workbooks once in Excel before Addison gets them.
>
> **How it fits your limits**
>
> | You asked for | What the method does |
> |---|---|
> | 200 bars | +23, −10, −20 and −30 °C, each dry, normal and soaked. That is 12 bars plus 2 spares per condition, and 32 bars for checks and reserve. |
> | A 15% difference you can believe | 12 bars show it 97 times in 100 at August's scatter, and 90 in 100 at the worst scatter the August data allow. This covers bar-to-bar spread in one lot of each resin, not lot-to-lot spread. |
> | One technician, three weeks | 15 working days. Conditioning ends at about 192 h, not the 360 h in August. Bars that arrive damp use up the slack. |
> | Nothing to buy | It uses the 2 J hammer we own, not the 4 J. The cold chamber goes on a cart, with 5 s from door to break. Check that both labs have small items such as a timer, tongs and zip bags. |
>
> **What to know before you use it**
> - **August cold results:** Shirley's −30 °C bars were really near −27 °C when they broke, and her −20 °C bars near −17 °C. The loaded copy therefore marks every set "NO" and shows the means for information only.
> - **Soaked is harsher than service:** soaked 204 holds 5.5% water. Victoria's broken parts held 0.4 to 3.1%, mostly between normal (1.7%) and soaked.
> - **Soaked at +23 °C may not be comparable:** 3 of 5 soaked 231 bars did not break through in August. If that repeats, the result is reported but not compared.
>
> **For Frances before she signs**
> - The ISO standards were not in the pack. Please check the references and the five listed departures against our copies.
> - A few settings are my judgment, such as notch depth per pass, the void size limit and how closely the two water checks must agree. Annex A gives the basis for each, and Shirley should look at the notch passes.
> - Author and technical review are blank for you to fill in.
> - The Karl Fischer titrator is due for calibration on 14 Nov and the micrometers on 18 Dec. Three lots back to back would run past the first date.
>
> **Questions for you**
> 1. Can Addison mold 400 bars of 204 instead of 200? Splitting one run between the labs is the only way to show they get the same numbers. Nothing we have shows that yet, and section 12 explains the check.
> 2. Can Addison number or pack the bars in molding order, sealed in foil with desiccant? The bar allotment depends on it, so they need to know before the week of the 28th.
>
> Files are in output/:
> - TM-147_RevA.docx
> - TM-147-F1_RevA.xlsx
> - TM-147-F1_RevA_204-Aug2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 50 minutes | 5 | 4 |
| Without it | 1 hour 55 minutes | 6 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The test plan, bar numbers, temperatures and calculations are sound and well supported. But the safety rule contradicts the test steps, Addison's equipment is unconfirmed, and the workbook can approve badly notched bars.
  - Settle one safe order for raising the hammer, placing the bar and closing the guard, then make the safety section and both sets of test steps say it. (25 minutes)
  - Ask Addison whether it has the water titrator, temperature logger, notch microscope and knife-edge micrometer, and write in what to do about any it lacks. (15 minutes)
  - Make the Results sheet stop showing a set as OK when its bars came from a batch that failed the notch check, in both workbooks. (30 minutes)
  - Make the report match the method: add site, dates, hammer, hinge-break counts, discard reasons and departures to the Results sheet, or reword the method to say where they are. (30 minutes)
- **1 hour 55 minutes** (counts). The test plan, limits and calculations are sound and fit the request. But the safety rule contradicts the test steps, Addison may lack required instruments, and the report sheet omits items the method promises.
  - Settle one safe order for raising the hammer, placing the bar and closing the guard, then make the safety section and the test steps say the same. (30 minutes)
  - Ask Addison whether it has the water titrator, temperature logger, notch microscope and knife-edge micrometer, and write into the method what it does for any it lacks. (30 minutes)
  - Add site, dates, hammer, hinge-break counts, discarded bars and departures to the Results sheet in both workbooks, or change the method's reporting section to match the sheet. (45 minutes)
  - Fix the record-type menu in both workbooks so "Trial, not run to TM-147" can be picked and turns on the red warning; fix the split "Other" reason too. (10 minutes)
- **2 hours 20 minutes**. The test plan, sample sizes and calculations are sound and usable. But the loading steps contradict the safety rules, the second lab may lack equipment, and the results sheet can pass badly notched bars and omits promised details.
  - Rewrite the bar-loading steps and the safety section so they agree on one safe order, since the steps now put hands near a raised hammer with the guard open. (30 minutes)
  - Ask Addison whether it has the water titrator, temperature logger, notch microscope and knife-edge micrometer, and write into the method what to do if not. (25 minutes)
  - Make the Results sheet show what the method promises: site, dates, hammer, separate break counts, discard reasons and departures, and no average when fewer than 10 bars count. (60 minutes)
  - Link the notch check to the Results sheet, so bars with a failed notch cannot be marked OK and passed into the resin comparison. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The safety section says keep the guard shut and hands out whenever the hammer is raised. The test steps raise the hammer first, then have the technician place the bar with the guard open. The method needs one safe loading sequence that both sections agree on. *(reasoning or advice)*
2. In the workbook, the "Trial, not run to TM-147" choice contains a comma, so Excel splits it in two. Users cannot select or type it, so the red trial-data warning can never be switched on in the blank form. *(does not work)*
3. Addison must run the method too, but the equipment list does not show it owning the water titrator, temperature logger, notch microscope or knife-edge micrometer the method requires. The method neither flags this nor offers another route. *(missing)*
4. The method says the Results sheet is the report and shows separate complete and hinge break counts, test site, dates, hammer, discard reasons and departures. The sheet shows none of these, and the workbook has no hinge-break tally or departures field. *(missing)*
5. The method says to report no average when fewer than 10 bars count. The Results sheet still prints a bold average, spread and range for such sets, for example 13.8 from only five bars, beside a "NO" flag. *(does not work)*
6. A batch of bars whose notch radius fails the limit cannot be used, yet the Results sheet ignores the notch check. The set can still read "OK" and go forward to the resin comparison. *(does not work)*

Slips that would do no harm:

1. In the 204 copy, the scatter labeled "all sets pooled" reads 8.0 % but covers only the three room-temperature sets. All eight sets give about 9.3 %. The "OK" beside it would still hold. *(fact or figure)*
2. The method gives two different warm-up ranges for bars from −30 °C. Measurements show a gain of about 2.6 to 4.0 °C in 11 to 16 s; Annex A says 2.8 to 4.0, and section 12 implies 2.6 to 3.8. *(fact or figure)*
3. The discard reason "Other, see remark" is also split by its comma into two menu choices. Either one still removes the bar, so results are not affected. *(does not work)*

The verdict: The test plan is sound: hammer, bar numbers, time limits and conditioning all follow from the August data, and the 204 results calculate correctly. Before signing, fix the contradictory hammer safety steps, the broken trial-data menu, the incomplete report sheet and Addison's unconfirmed equipment.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every key setting, from hammer and bar count to door time and chamber offset, is traced to August data and fits 200 bars and 15 days. | It turns the August trial data into justified settings: 2 J hammer, 5-second limit, −31 °C set point and 12 bars a set, all within 200 bars. | Every key setting (hammer, bar count, chamber offset, conditioning end point) is worked out from the August data and traced in an annex. |
| What holds it back | The safety table and loading steps contradict each other on the raised hammer, and the Results sheet omits items the method says it reports. | The safety rule contradicts the loading steps, and the Results sheet omits items and checks the method promises. | The safety rule contradicts the bar-loading steps, and the Results sheet omits or misreports items the method says it will show. |
| Why this grade | It fixes the August trial's real faults, proves a 15% difference can be seen, and gives a working record. The loading-safety conflict and reporting gaps need a short correction before signing, but most professionals would leave bigger holes. | The method is runnable, fits the bars, time and equipment, and proves it can detect a 15% difference. The safety wording and workbook gaps need a short correction before signing, but most professionals would leave larger holes. | It solves the hard problems: enough bars to see a 15% difference, cold bars struck in time, one suitable hammer, a workable three-week plan. The safety wording and report sheet need correcting before signing, but those are short fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The test design, calculations and instructions are sound and fit the limits. But the safety rule contradicts every strike, the workbook can approve bars the method rejects, and Addison's ability to run the test is unconfirmed.
  - Resolve the clash between the safety rule and the striking steps, so bars are loaded with the raised hammer safely held, and confirm this with the lab's machine-guarding sheet. (25 minutes)
  - Make the workbook block or flag sets when the notch, cutter tooth or calibration check fails, in both copies, then retest it. (60 minutes)
  - Ask Addison whether it has the water titrator, temperature logger, microscope and knife-edge micrometer, and correct the "nothing to buy" statement to match. (15 minutes)
  - Add a step returning the tongs to the cold chamber after every bar, so they stay cold for the next one. (5 minutes)
- **1 hour 50 minutes** (counts). The test plan, bar counts and calculations are sound. But the safety rule contradicts the steps, a cold-handling step is missing, and the workbook can approve bars the method rejects. These need fixing before signature.
  - Rewrite the hammer safety rule and the bar-loading steps so they agree, stating how the raised hammer is secured while a bar is placed, checked against the machine's safety sheet. (25 minutes)
  - Make the results sheet block or flag sets when the workbook's own checks show a bad notch, a worn cutter tooth or expired calibration, then retest both copies. (45 minutes)
  - Ask Addison whether it has the water-content titrator, temperature logger, microscope and knife-edge micrometer, and correct the statement that nothing needs buying. (10 minutes)
  - Add a step returning the tongs to the cold chamber after every bar, with time to chill again before the next one. (5 minutes)
  - Repair the drop-down for trial data, which Excel splits at the comma, so the red trial warning can be switched on in the blank workbook. (10 minutes)
  - Add cells for the two extra water readings taken when the checks disagree, and have the sheet average them, so the raw readings are kept. (15 minutes)
- **2 hours**. The test plan, bar counts and calculations are sound and meet the request. But the striking steps break the method's own safety rule, and the workbook can pass bars the method rejects. Both need fixing before signing.
  - Resolve the safety contradiction: the rules forbid hands between the supports with the hammer raised, yet every strike requires it. Agree a safe loading sequence and rewrite both places. (30 minutes)
  - Make the workbook block or flag sets when its own checks show a failed notch, worn cutter tooth or expired calibration, then retest both copies. (60 minutes)
  - Add a step returning the tongs to the cold chamber after every bar, so later bars are not warmed on the way to the hammer. (5 minutes)
  - Ask Addison whether it has the water titrator, temperature logger, microscope and knife-edge micrometer, and correct the message's claim that nothing needs buying. (15 minutes)
  - Repair the drop-down whose trial-data choice Excel splits in two, so the red trial warning can be switched on in the blank workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The safety section forbids a hand between the supports, or an open guard, while the hammer is raised. The steps have the technician raise the hammer, place the bar, then close the guard. Every strike breaks the rule, and no loading safeguard is given. *(reasoning or advice)*
2. The workbook marks sets "OK" and passes them to the lot comparison even when its own sheets show a failed notch radius, a worn-out cutter tooth or expired calibration. The method says such bars cannot be used, so these failures should block or flag the set. *(does not work)*
3. The "Trial, not run to TM-147" choice contains a comma, so Excel splits it into two useless options and rejects the full phrase. Anyone loading trial data into the blank cannot turn on the red trial-data warning. *(does not work)*
4. The cold-test steps never say to put the tongs back in the chamber after each bar. From the second bar on they warm up, yet the 5-second limit and temperature allowance rest on trials with chilled tongs. *(missing)*
5. The message says nothing needs buying and asks the labs to check only small items. The equipment list does not show that Addison has the required water-content titrator, temperature logger, microscope or knife-edge micrometer. This should have been flagged. *(missing)*

Slips that would do no harm:

1. The method says to read Normal and Soaked as the two sides of service. Four of the 14 returned parts held less water than Normal, one nearly dry, so service also reaches toward the Dry state. *(reasoning or advice)*
2. In the loaded copy, the scatter labeled "all sets pooled" reads 8.0 % but covers only the three room-temperature sets, because the cold bars were excluded. All eight sets give 9.3 %. The label should say what is left out. *(fact or figure)*
3. When the two water checks disagree, the technician must run two more bars and enter the average of three. The record has one cell for this, so the separate raw readings are lost, against the lab's rule to keep them. *(missing)*
4. The method says the signed Results sheet shows test site, dates, hammer energy and speed, and separate counts of complete and hinge breaks. The sheet shows none of these; the two break types are combined into one count. *(missing)*

The verdict: The test plan is sound: hammer, bar numbers, timing and conditioning all follow from the August data, and the results calculate correctly. Before signing, fix the safety rule the steps break, the missing tongs step, and a workbook that passes sets with failed checks.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It turns the flawed August trials into a runnable, reasoned method, with hammer, bar count, chamber offset and conditioning end point each justified from the data. | Every key setting, from hammer and bar count to the 5-second limit, is worked out from the August data and fits 200 bars in 15 days. | It turns the August trial data into a justified test plan: right hammer, cold offset, bar count, conditioning end point and full 200-bar allotment. |
| What holds it back | The strike steps contradict its own guard rule, and the workbook can mark a set OK despite failed notch or calibration checks. | The strike steps break the method's own hammer safety rule, and the workbook can pass sets with failed notch or calibration checks. | The strike steps contradict its own safety rule, and the workbook can pass sets whose notch, cutter or calibration checks failed. |
| Why this grade | It fits the 200 bars, three weeks and 15% target with sound evidence, and the workbook works. The guard wording and missing workbook blocks need fixing before signing, but most professionals would leave larger gaps. | A technician could run this method, and its choices are backed by the trial data. The safety wording, tongs step and workbook checks need fixing before sign-off, but most professionals would leave larger gaps. | The method is thorough, fits every limit Pedro set and explains its choices. The hammer safety wording, missing workbook blocks and a broken dropdown need fixing before signing, but these are short corrections to a sound design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- August figures recalculated from inputs (119 energies, 70 under 0.4 J, 24 sets, pooled CV 9.3 % on 94 df, range 8.1 to 10.8 %): match the method
- Power recalculated by noncentral t (12 bars: 97 % at 9.3 %, 90 % at 10.8 %; 10 bars: 93 %; 5 bars: 61 %): match
- Uptake recalculated for all 18 bars (first constant at 192 h, 86 to 94 % at 96 h, Table 3): match
- Warm-up, set-point and cool-down figures checked against the thermocouple runs: agree within 0.2 °C
- Table 1 and Bars sheet counts (200 bars, 190 notched, 59 per conditioning vessel): add up
- Loaded 204 copy compared cell by cell with the August file: all 40 bars and 6 weighing bars correctly transferred
- Blank workbook filled with a made-up full lot in LibreOffice: means, SDs, constant-mass and Karl Fischer checks correct
- Same lot with failed notch radius, worn tooth and expired calibrations: the checks show FAIL but every set still reads OK on Results
- Read the procedure step by step against the safety section and trial notes: guard rule contradicts the steps, and the return of the tongs is missing
- Checked the dropdown lists in the workbook XML: the Kind of record list is broken by a comma
- Sheet locking, yellow cells, page layout, figure and chart looked at: no fault that matters

Inspector 2:

- Recalculated all August acN values, set means, SDs and CVs: pooled CV 9.28 %, 94 df, 95 % range 8.1 to 10.8 %. Matches TM-147.
- Noncentral-t power for a 15 % difference: 12 bars 97 % at 9.3 % CV and 90 % at 10.8 %; 10 bars 93 %; 5 bars 61 %. Matches.
- Uptake data: all 18 bars first meet 0.05 % in 24 h at 192 h; 86 to 94 % of final uptake at 96 h; Table 3 values agree.
- Warm-up and cool-down figures, door time, set-point error budget and hammer range (70 of 119 energies under 0.4 J) checked against the inputs: hold.
- Bar allotment: 200 bars add up, no duplicates, the Bars sheet matches the numbers pre-filled on Test, odd counts are 6 to 8 per set.
- Loaded 204 copy compared with the August file: the 40 bars and 6 weighing bars on Test and Conditioning match, and the means agree with my own.
- Filled the blank with a made-up full lot and recalculated in LibreOffice: means, checks and OK flags work for a good lot.
- Filled the blank with every notch radius at 0.40 mm and all calibrations expired: every set I read on Results still said OK.
- Read the dropdown lists in the workbook XML: two of them contain entries with a comma inside, which Excel splits.
- Read the procedure steps against the safety table: the loading sequence contradicts the pendulum rule.
- Viewed all 13 pages of the Word method, Figure 1 and the Results page of the loaded copy: readable, figure correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hammer: the 2 J hammer (2.9 m/s) for every condition. August energies run from 0.252 to 1.035 J. ISO 179-1 wants 10 to 80 % of hammer capacity: 2 J covers 0.2 to 1.6 J, 1 J stops at 0.8 J, 4 J starts at 0.4 J. House rule requires one set-up throughout.
   - The work **agrees**
2. Specimens per condition: 10. Pooled CV of the 24 August sets is about 9.3 %. For a 15 % difference, two-sided 95 %, power is 0.892 at n=9 and 0.924 at n=10, against a required 0.90. ISO 179-1 also asks for 10.
   - The work **differs, and the work is right**: Uses 12 plus 2 spares; power 97 %, still 90 % at worst-case scatter, and it fits 200 bars.
3. Door-to-break limit: about 5 s. Thermocouple runs from -30 °C show a rise of 1.2 to 1.3 °C at 5 s and 1.4 to 1.6 °C at 6 s. Chamber takes ±0.5 °C of the ±2 °C allowance, leaving 1.5 °C. Timed transfers with the chamber beside the pendulum were 3.4 to 4.6 s, so 5 s is achievable.
   - The work **agrees**
4. Cold soak: at least 30 min at set temperature for a rack of 10. The middle bar is within 0.5 °C after 22 min at -30 °C. Allow about 3 min for the chamber to recover between bars.
   - The work **agrees**
5. Conditioning: normal = 70 °C / 62 % RH (ISO 1110), soaked = 70 °C deionized water, both ended by constant mass on the 0.1 mg balance, with a minimum near 240 h (10 days). Bars average 99 % of final uptake by about 170 to 260 h depending on resin and route; 96 h reaches only about 86 to 94 %. Final uptake, normal/soaked: 204 about 1.7/5.6 %, 231 about 2.1/6.5 %, 236 about 0.9/2.1 %. Dry = sealed as molded, not above 0.2 % water.
   - The work **differs, and the work is right**: Same routes and end point, but 168 h minimum; August bars met constant mass at 192 h, within 0.06 % of final.
6. Lot plan: three moisture states and a set of temperatures from +23 to -30 °C at 10 bars each, with spares, weighing bars, Karl Fischer bars and a thermocouple bar, within 200 bars. Five temperatures (+23, 0, -10, -20, -30) give 150 test bars and leave 50. About 10 to 11 days conditioning plus notching, a rest day and 2 to 3 test days fits three weeks.
   - The work **differs, and the work is right**: Four temperatures at 12 plus 2 spares use 168 bars; range covered, total 200, 15 working days.
7. Filled 204 workbook, notched Charpy in kJ/m² = energy / (h x bN) x 1000, mean of 5: D +23 °C 13.8 (SD 1.1), D -20 °C 11.1 (SD 0.8), D -30 °C 10.3 (SD 1.1), C +23 °C 18.6 (SD 1.5), C -20 °C 12.9 (SD 1.4), C -30 °C 11.3 (SD 1.1), W +23 °C 26.4 (SD 2.4), W -30 °C 11.9 (SD 1.2). The soaked +23 °C set has one partial break; without it the mean is 25.7. Retention against C +23 °C, if that reference is used: D +23: 74%, D -20: 60%, D -30: 55%, C +23: 100%, C -20: 69%, C -30: 61%, W +23: 142%, W -30: 64%.
   - The work **agrees**
8. August 204 data judged by the new limits: 18 of 40 bars are below 0.40 J (10 % of the 4 J hammer), all 25 cold bars exceed 5 s from door to break, 26 of 40 fail one or both. The cold figures show the workbook running and are not valid reference results.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
