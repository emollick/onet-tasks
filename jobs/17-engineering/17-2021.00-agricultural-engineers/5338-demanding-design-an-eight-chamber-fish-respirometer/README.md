# Design an eight-chamber fish respirometer

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Agricultural Engineers](../README.md) › demanding assignment for O\*NET task 5338

> **O\*NET task:** Design sensing, measuring, and recording devices, and other instrumentation used to study plant or animal life.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a pilot run into the measurement design, settings, data program and sign-off memo for a rig that records how much oxygen fish use. |
|:---|:---|
| Employer (invented) | Sims Bayou Proteins, Houston, TX |
| To hand over | Excel design workbook, JSON settings file, Python program with CSV results, and two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 36) |
| Left for a person after the AI | **80 minutes**, so 95.8% of a person's time is saved (three judges: 57 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Carroll, kcarroll@simsbayouproteins.com  
> **To:** Ashley Ross  
> **Cc:** Charlotte Parker, Yuki George, Stephen Sandoval, Joan Marshall  
> **Date:** Tuesday, April 14, 2026  
> **Subject:** Notes from this morning: fish respirometer
>
> Hi all, here's what I wrote down. Shout if I got any of it wrong.
>
> - Pilot 3 went well. Yuki's quick look is in the folder, along with the raw logs and the bench log.
> - We're building the eight-chamber version for Charlotte's June feed trial at Sims Bayou. Her protocol is draft 3, and she'll sign off once she knows what the rig can do.
> - We're keeping the pilot's hoses, fittings, standpipes and loops. Chambers and pumps are still open. Joan places the parts order next Wednesday.
> - Carl's fish in Tank 4 are 41 to 121 g.
>
> **Action item: Ashley, finish the measurement design.** By Tuesday the 21st, please. We need four things:
>
> 1. **Design workbook (.xlsx).** Pick the chamber, flush pump and recirculation pump from the quote, and set the timing. Show the working: oxygen drop, flushing, 12 V load, and how good a reading will be. Keep the formulas live so Charlotte can try a different fish weight.
> 2. **Settings file (.json)** for all eight channels, ready for Stephen to load. The format is in his controller notes.
> 3. **Data program (Python)** that turns the raw logs into oxygen use for each reading, then a resting rate, a peak and an SDA for each fish. Run it on pilot 3 and send the results as a .csv. Give SDA in mg of oxygen and as a percent of the energy in the meal. We'll use the same program in June.
> 4. **Memo to Charlotte and me (.docx, two pages at most).** What to order, how the rig will run, what pilot 3 really says about those three fish, and how far we can trust it. If anything in her draft needs to change, tell her what to change it to. She has to be able to sign from this.
>
> Ashley, you've got all the files I have. If you need to assume something, go ahead and just say so in the memo.
>
> Thanks, everybody. Good meeting, and the kolaches were great.
>
> Keisha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_12V\_box.eml](inputs/RE_12V_box.eml) · email, 1 KB
- [SBP-26-03\_protocol\_draft3.docx](inputs/SBP-26-03_protocol_draft3.docx) · Word document, 38 KB
- [controller\_notes.txt](inputs/controller_notes.txt) · text, 2 KB
- [pilot3\_bench\_log.docx](inputs/pilot3_bench_log.docx) · Word document, 37 KB
- [pilot3\_controller\_log.csv](inputs/pilot3_controller_log.csv) · CSV table, 15 KB
- [pilot3\_optode\_log.csv](inputs/pilot3_optode_log.csv) · CSV table, 2.5 MB
- [pilot3\_quick\_look.xlsx](inputs/pilot3_quick_look.xlsx) · Excel workbook, 34 KB
- [quote\_Q-26-0417\_parts.pdf](inputs/quote_Q-26-0417_parts.pdf) · PDF, 65 KB
- [rig\_config\_pilot.json](inputs/rig_config_pilot.json) · JSON data, 1 KB
- [tank4\_weigh\_ins.xlsx](inputs/tank4_weigh_ins.xlsx) · Excel workbook, 7 KB
- [water\_log\_mar\_apr.xlsx](inputs/water_log_mar_apr.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [june\_run\_sheet\_template.json](output/june_run_sheet_template.json) · JSON data, 2 KB
- [memo\_june\_respirometer.docx](output/memo_june_respirometer.docx) · Word document, 40 KB
- [pilot3\_checks.txt](output/pilot3_checks.txt) · text, 1 KB
- [pilot3\_readings.csv](output/pilot3_readings.csv) · CSV table, 67 KB
- [pilot3\_results.csv](output/pilot3_results.csv) · CSV table, 1 KB
- [pilot3\_run\_sheet.json](output/pilot3_run_sheet.json) · JSON data, 2 KB
- [respirometer.py](output/respirometer.py) · Python code, 23 KB
- [respirometer\_design.xlsx](output/respirometer_design.xlsx) · Excel workbook, 65 KB
- [rig\_config\_june.json](output/rig_config_june.json) · JSON data, 3 KB

memo\_june\_respirometer.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_june_respirometer.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo_june_respirometer.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keisha, the measurement design is finished: the workbook, settings file, data program with pilot 3 results, and the two-page memo. The rig can run Charlotte's June trial if draft 3 changes in six places, and the memo gives her the wording for each.
>
> **What to know before you open the files**
> - **Fish weight is the big issue.** Tank 4 is 41 to 121 g now, but will be about 64 to 223 g across the June loading dates. No chamber on the quote can take that whole range.
> - **The chamber I picked takes 75 to 120 g.** That leaves 33 fish for 32 places, so just one spare. Tank 4 should be weighed again in mid-May.
> - **Pilot 3's SDA is about 12.5 % of meal energy, not the 23 to 24 % in the quick look.** Three things pushed it up:
>   - The controller clock drifted.
>   - The oxygen figure was for fresh water, not salt.
>   - Bacteria and handling stress weren't taken off.
> - **Pilot 3 broke the 80 % oxygen floor in all three chambers with fish.** The lowest was 55 %. Charlotte needs to decide whether that has to be reported under her animal care approval.
>
> **For Joan, by Wednesday the 22nd**
> - The order is \$6,738 before tax and freight. It covers eight C-140 chambers with feed ports, P-2 flush pumps, R-6 recirculation pumps, a second meter and fresh probe caps.
> - The chambers can't be returned.
> - The quote has no hose, tees or standpipes for the four extra loops, so those need a separate source.
>
> **For Stephen, before June 8**
> - The settings file draws 10.0 A against Raymond's 10.5 A limit. I checked it against his notes but haven't run it on the controller.
> - If the controller stops, so do the flushes, and a resting 120 g fish drops below 80 % in about 20 minutes. The rig needs an alarm or someone on watch overnight.
>
> **How far to trust it**
> - The June predictions rest on three pilot fish and on my estimate of how fast the bigger chamber mixes. A dry run in the week of May 18 should check that.
> - I tested the data program on a simulated June run with known answers. Resting rates came out within 2 %, and SDA came out 0 to 7 % high.
>
> The memo is written from Ashley and dated April 21; change either if that's wrong.
>
> Files are in output/:
> - memo_june_respirometer.docx
> - respirometer_design.xlsx
> - rig_config_june.json
> - respirometer.py
> - pilot3_results.csv
> - pilot3_readings.csv
> - pilot3_checks.txt
> - pilot3_run_sheet.json
> - june_run_sheet_template.json

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The parts order, settings, pilot results and main advice are sound. But Charlotte would sign without knowing how thin the fish supply is, and a few instructions would spoil June readings if followed as written.
  - Tell Charlotte the one spare fish only covers the first run, and offer the slower 11-minute cycle, which fits about 41 fish instead of 33, before she signs. (35 minutes)
  - Correct the memo so staff enter each chamber's filled volume plus 0.36 litres of loop water; otherwise every oxygen figure comes out about 5.5 % low. (3 minutes)
  - Add blank start and end clock checks for both meters to the June form, and tell staff to record them, so clock drift cannot stop the data program. (15 minutes)
  - Add protocol section 2 to the feeding change, replacing its tube-fed wording with pellets, so the signed protocol does not contradict itself. (4 minutes)
- **80 minutes** (counts). The parts order, design and pilot results are sound. But Charlotte would sign without knowing three runs have no spare fish, and some June instructions would give low readings, a contradictory protocol or a failed data run.
  - Tell Charlotte runs 2 to 4 have no spare fish, and show her the longer-flush timing that fits about 41 fish; update settings and memo if she chooses it. (45 minutes)
  - Change the June run template to ask for real start and end clock checks on each meter, and make the program cope when flush markers are missing. (25 minutes)
  - Correct the memo's instruction on chamber volume so staff add the 0.36 litres of loop water; otherwise every oxygen rate reads about 5.5 % low. (5 minutes)
  - Add protocol section 2 to the feeding change, so the signed protocol does not call for both tube-feeding and pellets. (5 minutes)
- **1 hour 30 minutes**. The parts order, design and pilot results are sound and usable. But Charlotte would sign without knowing her fish supply is so thin, and the volume instruction and clock form could spoil June's data.
  - Tell Charlotte the one spare fish only covers the first run, and say what happens if a fish is lost in runs two to four. (10 minutes)
  - Show Charlotte the 11-minute timing, which fits about 41 fish instead of 33, and settle which timing goes in the memo, workbook and settings file. (40 minutes)
  - Correct the memo so staff enter each chamber's filled volume plus 0.36 litres of loop water; otherwise every oxygen rate reads about 5.5 % low. (5 minutes)
  - Add replacement wording for the tube-feeding sentence in protocol section 2, so the signed protocol does not contradict itself. (5 minutes)
  - Make the June run form ask for real start and end clock checks on both meters, and test that the program finishes without the flush-marker wire. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the plan leaves one spare fish. That fish outgrows the 120 g limit after the first run, so runs 2, 3 and 4 have no spare. Charlotte is not told, though she needs all eight chambers filled. *(missing)*
2. The June data program can crash and write no results. The template gives one clock check per meter, pre-filled as if the clocks agree, and never asks for an end check. If the flush-marker wire is missing or unmatched, clock drift stops the run. *(does not work)*
3. The narrow 75 to 120 g range comes from the chosen timing, not the chamber. In the author's own workbook, the same parts at 300/130/230 seconds pass every limit and fit about 41 fish, not 33. This option was never shown. *(reasoning or advice)*
4. The memo tells staff to enter each chamber's filled volume in the settings file. The figure must also include 0.36 L of loop water. Followed as written, every oxygen rate would come out about 5.5 % low. *(reasoning or advice)*
5. The memo switches from tube-feeding to pellets in protocol sections 3 and 5 only. Section 2 also says the meal is tube-fed, so making just the listed changes leaves the signed protocol contradicting itself. *(missing)*

Slips that would do no harm:

1. The memo says both fed fish were about 10 % above resting at 30 hours. The readings show about 13 % for one and about 20 % for the other. The advice to run longer still holds. *(fact or figure)*
2. The memo calls the digestion cost (SDA) good to about 6 % on method. That tests one choice at a time. With the missed end of the meal and a handling correction from one fish, 10 to 15 % is fairer. *(reasoning or advice)*
3. The fish sheet says to type mid-May weights over the April ones, but its growth formula is fixed at 31 days. The growth rate shown would then be about double the true one; the weight projections are unaffected. *(does not work)*

The verdict: The parts, power load, oxygen limits and reworked pilot results are sound and clearly explained. But the timing leaves almost no spare fish, the June data program can crash over clock drift, and a few memo instructions need correcting before Charlotte signs.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the hidden traps: clock drift, wrong water salinity, bacteria, fish growth and weak pump flow, then turns them into a workable order and protocol wording. | It finds why the pilot's digestion figure was nearly double the truth, and builds those lessons into a rig that meets the oxygen and power limits. | It finds why pilot 3's digestion cost was nearly double the true figure and designs a rig that meets the oxygen, precision and power limits. |
| What holds it back | The fish supply is thinner than Charlotte is told: the one spare outgrows the limit after run 1, and a timing that fits more fish goes unmentioned. | The fish plan is tighter than Charlotte is told: the one spare outgrows the limit after run 1, and a roomier timing was never shown. | The fish plan is tighter than the memo says: the one spare outgrows the limit after run one, and a roomier timing was never offered. |
| Why this grade | The parts order, timings and power load hold up, and the pilot results are properly corrected. Most professionals would miss several of those problems. The errors, such as the volume instruction and spare fish, can be fixed before June. | All four items arrive and work, and it catches clock drift, salt water, bacteria and fish growth that many engineers would miss. The spare-fish, volume-wording and clock-check faults are real but fixable before June. | The order, settings and pilot results are sound, and it catches clock drift, salt water, bacteria and fish growth that many would miss. The spare-fish, volume and clock-check slips need short corrections before June, not a redo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran respirometer.py on the pilot 3 run sheet: the results, readings and checks files came out byte-identical to those handed in.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no error cells. Changing fish weight, chamber, pumps, flush time, groups and feeding mode all flowed through to the verdict.
- Rebuilt the quick-look-to-final SDA steps (589/361, 504/308, 502/307, 521/322, 523/337, 490/315, 398/253 mg): all match.
- Checked the P-2 flow against the pump curve and jug test (6.84 L/min, 44 s for 5 L), the 10.0 A peak load, the \$6,738 order total and the lead-time dates: all correct.
- Checked salt-water oxygen (6.70 to 6.71 mg/L) against the two Winkler titrations, and refitted the mixing time from the raw trace (0.74 to 0.77 min): both agree with the work.
- Checked hours below 80 % from the optode log with drift corrected: 9.4, 0.05 and 2.7 h, close to the memo's 9.6, under 0.1 and 2.7.
- Checked Tank 4 growth (0.795 %/day, 64 fish), the count of 33 fish at 76.6 g or less, and the 32 placements: correct. The single spare only fits run 1.
- Checked the June settings file against the controller notes: whole seconds, unique relays, valid ports, and offsets that keep the two groups apart. Passes.
- Simulated an eight-chamber June run with two meters and aux flush marks: the program ran and recovered resting rate and SDA reasonably well.
- Repeated the June simulation without the aux column, using the template's single clock check: the program crashed. With a second clock check at the end it ran normally.
- Checked the memo's '10 % above resting at 30 hours' against pilot3\_readings.csv: about right for chamber 1, wrong for chamber 3.
- Typed mid-May weights into the Fish sheet as its note instructs: the mean growth cell came out wrong.
- Looked at both memo pages and the main workbook page images: two pages, readable, nothing overlapping.

Inspector 2:

- Re-ran respirometer.py on pilot 3: results, readings and checks files reproduce byte for byte.
- Recomputed resting rates, SDA, background, lowest oxygen, hours below 80 % and quick-look figures from the raw logs and the quick-look workbook: they agree with the memo, except the 30 h residual for Ch 3.
- Recalculated the workbook in LibreOffice with other fish weights, pumps, chambers, groups and feeding: formulas stay live, verdicts change correctly, no errors.
- Checked flush flow from the pump curves (4.2 and 6.8 L/min), oxygen drop, standard error and mixing bias: correct.
- Checked 12 V load (4 A + 6 A = 10.0 A), settings file format, relays, ports and offsets: correct.
- Checked order quantities, prices, lead times and the \$6,738 total against the quote: correct.
- Grew all 64 Tank 4 fish forward: 33 fit some run, about 20 if tube-fed, as stated. The one spare fits only the first run.
- Simulated full June runs with two meters and aux marks: resting rates within about 3 % and SDA mostly within 5 % when the run sheet is filled in correctly.
- Ran simulated June runs with the template's clock checks left as shipped, and with one clock check and no aux: the program crashed in both cases.
- Looked at the memo pages and most of the workbook page images: two memo pages, readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SETTINGS THAT WORK. These are examples, not the only answer. C-140 chambers, P-2 flush pumps, R-6 recirculation pumps. (1) One timing, fish of about 105 to 185 g: flush 270 s, wait 120 s, measure 210 s, a 600 s cycle, offsets 0, 75, 150 ... 525 s. At most four flush pumps run together: 4 x 1.5 + 8 x 0.5 = 10.0 A. (2) Timing by weight with one 660 s cycle: small fish flush 270, wait 120, measure 270; fish near 228 g flush about 385, wait 110, measure 165. Each channel's flush starts as the one before it ends, round the cycle. Also sound: P-1 in the C-140 with about 290 s or more of flush (95 % exchange); P-3 with short flushes if no more than two overlap. Channels 5 to 8 go on the second meter, OT4-21188, ports 1 to 4. Water volume per channel is 6.16 + 0.36 = 6.52 L. R-3 is a poor choice: 1.2 L/min needs over 5 minutes to turn the chamber over once, so it is not mixed within a reading.
   - The work **agrees**
2. HOW TO CHECK THE TIMING. Table for the C-140. Columns: fish weight; resting rate; longest closed time (wait plus measure) that stays above 80 % at peak; shortest measure time for 5 % standard error.<br>66 g; 11.2 mg/h; 783 s; 265 s<br>95 g; 15.0; 582 s; 220 s<br>110 g; 16.9; 517 s; 205 s<br>122 g; 18.3; 475 s; 190 s<br>145 g; 21.0; 412 s; 175 s<br>180 g; 25.0; 345 s; 155 s<br>195 g; 26.7; 323 s; 150 s<br>228 g; 30.2; 283 s; 135 s<br>Basis: resting = 21.4 x (weight/148.2)^0.8; peak = 3.2 x resting (highest single pilot reading); start at 98 %; 6.71 mg/L at 100 %; noise 0.2 % per record, one record every 5 s. A peak of 3.0 x resting lengthens the closed times by 7 %, which is acceptable. Published exponents from 0.75 to 0.9 are acceptable. For the whole tank the smallest fish needs 265 s of measuring plus about 110 s of wait (375 s), while the largest allows 283 s, or 302 s at a peak of 3.0. So one timing fails. Why the other chambers fail at the 10 to 12 minute cycle: a C-115 takes a 180 g fish to about 64 % in 360 s at peak; a C-190 gives 8.6 % error on a resting 110 g fish with 240 s of measuring and needs far more flushing. Feeding in the chamber does not free up much room, because the rate just after the fish are first loaded is also 2.8 to 3.0 x resting.
   - The work **agrees**
3. FISH. Mean growth 0.80 % per day from 10 March to 10 April (range 41.3 to 120.8 g on 10 April, 64 live fish). Times 1.60 by 8 June: 66 to 193 g, median 122. Times 1.89 by 29 June: 78 to 228 g, median 145. Fish between 110 and 180 g number about 42 on 8 June and 48 on 29 June, so 32 can be found.
   - The work **agrees**
4. FLUSH. Jug test 5 L in 71.3 s = 4.21 L/min. P-1 gives 0.82 m at that flow. Less 0.05 m lift, resistance = 0.0436 m per (L/min)^2. Crossing points: P-1 4.2, P-2 6.8, P-3 8.8 L/min. Exchange in a C-140 with a 150 g fish (6.37 L): P-2 gives 96.0 % in 180 s, 98.6 % in 240 s, 99.2 % in 270 s; P-1 gives 92.9 % in 240 s and 96.3 % in 300 s; P-3 gives 96.8 % in 150 s. The pilot flush (P-1, 180 s) changed only about 90 %.
   - The work **agrees**
5. PILOT 3, REWORKED. Clock offset runs in a straight line from 38 s to 134 s. 100 % saturation = 6.71 mg/L at 28 C and 27.6 ppt; the two Winkler tests (6.58 and 6.65 mg/L at 98 to 99 %) agree. Volumes: chamber + 0.36 - fish = 5.45, 5.57, 5.52, 5.60 L. Port 3 lost about 3.5 % of span over the run; correcting for it raises Ch3 by about 1 % (resting) to 4 % (SDA), and either way is accepted.<br>Bacteria before fish, then after (mg/h): Ch1 0.36, 3.10; Ch2 0.45, 1.38; Ch3 0.45, 2.51; Ch4 0.15, 0.80.<br>Resting (mg/h): 21.4, 10.9, 14.6, taken as the 20th percentile of readings from Wednesday 00:00 to 10:00 with exponential growth of bacteria. A straight-line rise gives 20.9, 10.8, 14.3. The lowest tenth gives almost the same.<br>Peak (mg/h): 68.7, 28.6, 44.7.<br>SDA above resting, Wednesday 10:00 to Thursday 16:00: 494 mg, sham 58 mg, 316 mg. Meal energy: 2.22 x 19.6 = 43.5 kJ and 1.39 x 19.6 = 27.2 kJ. At 13.6 kJ per g of oxygen that is 15.4 % and 15.8 %. Conversion factors from 13.6 to 14.2 are all in use.<br>Less handling, with the sham scaled by resting rate: 380 mg and 238 mg, 11.9 % for both fish. Taking off a flat 58 mg gives 436 and 258 mg (13.6 and 12.9 %); accept it if the method is stated.<br>Lowest oxygen in the pilot: about 54 % in Ch1, 68 % in Ch3 and 78 % in Ch2, so the pilot itself broke the 80 % limit.<br>Quick look for comparison: resting 24.0, 12.1, 16.2; SDA 760 and 454 mg, 24 % and 23 %.
   - The work **agrees**
6. ERROR. A fair overall statement is about 5 % on a resting rate, and 10 to 15 % or more on a handling-corrected SDA, since it rests on one sham fish.
   - The work **differs, and the work is wrong**: Resting 5 % agrees. SDA 'about 6 %' varies one choice at a time; missed tail and single sham make it 10 %+.

</details>

<details>
<summary>Complications built into the files</summary>

- Fish growth. Keisha gives April weights and the protocol gives June dates. tank4\_weigh\_ins.xlsx holds two weighings, so growth can be worked out (about 0.8 % per day). Fish will be 1.6 times heavier on 8 June and 1.9 times on 29 June. A professional designs for those weights.
- Requirements that cannot all be met. Protocol 4.1 (stay above 80 %), 4.2 (5 % on one resting reading), 4.5 (one timing) and the random draw from Tank 4 conflict once June weights are used. 4.1 cannot move. A professional shows the conflict and either narrows the fish weights or sets timing by weight. The relays are independent, so the second costs nothing as long as all total cycles are equal.
- Pump ratings. The quick look uses 8 L/min. The bench log shows 5 L in 71 s, which is 4.2 L/min. The quote has the curves. A professional works out the resistance of the plumbing from that one test and finds where each new pump would run. The 12 V limit in Raymond's email then restricts how many can run at once.
- The flat blank. The protocol drops the bacterial correction because Ch4 ran flat. It was flat because pump heat raised the percent reading while bacteria lowered it, and because it never held a fish. The empty-chamber stretch after the fish came out shows the real figure. This needs the log, the bench log and knowledge of oxygen solubility.
- Clock drift. The controller gains on the laptop by about 1.8 s an hour. Late readings cut on controller time run into the next flush. The quick look blames the fish, drops those readings on R² and fills across the gaps from higher neighbours, which adds well over 100 mg to the Ch1 SDA.
- R² cut-off and handling. The 0.98 rule looks careful but selects against quiet fish once readings are shorter. The sham fish shows that netting and tube-feeding alone raise oxygen use for hours, so the raw hump overstates the cost of digestion.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Is the rig sized for the fish as they will weigh in June, not April? | Uses the two weigh-ins to get a growth rate near 0.8 % per day and projects to the run dates: about 66 to 193 g on 8 June and 78 to 228 g by 29 June (within about 12 %). The timing and chamber are then checked at those weights. |
| c2 | 9 | Do the chosen chamber and closed time (wait plus measure) keep the heaviest allowed fish above 80 %? | Picks the C-140. In the settings file, wait\_s plus measure\_s is no longer than the limit in the table in "answers" for the heaviest fish the memo allows in that channel (345 s at 180 g, 323 s at 195 g, 283 s at 228 g). Allow 8 % over. The peak used is about 3 times resting or more, taken from the pilot. |
| c3 | 10 | Does it show that one timing cannot serve the whole tank, and tell Charlotte what to change? | States that the smallest June fish needs the chamber closed longer (about 375 s or more, with the wait) than the largest can stand (about 285 to 310 s). Resolves it in one of two ways, with numbers. (a) Keep one timing and draw fish from a weight band, for example 105 to 185 g, and show enough fish fall in it for 32. (b) Keep the random draw and set timing by fish weight. Names the protocol line that changes (random draw, or 4.5). |
| c4 | 8 | Is flushing worked out at the flow the pump really gives through the pilot plumbing? | Uses the jug test (5 L in about 71 s, 4.2 L/min for P-1 against 8 rated) and the pump curves to get about 6.8 L/min for P-2 (accept 6.3 to 7.3) or about 8.8 for P-3 (8.2 to 9.4). Shows at least 95 % of the water exchanged with 1 - exp(-flow x time / volume). P-2 for 240 s in the C-140 gives about 98.6 %. |
| c5 | 7 | Does the settings file stay within 10.5 A at every moment of a run? | Eight valid channels. Every channel has the same total cycle, so the stagger holds for the whole run. Offsets are staggered so that recirculation plus flush pumps never pass 10.5 A. With eight R-6 (4.0 A), that is at most four P-2, two P-3 or six P-1 at once. The cycle is 12 minutes or less. |
| c6 | 9 | Does it measure bacterial oxygen use in the fish chambers after the fish came out? | Uses the 16:00 to 17:15 Thursday stretch to find about 3.1 mg/h in Ch1, 1.4 in Ch2 and 2.5 in Ch3 (within 15 %), up from about 0.3 to 0.5 before the fish went in. Says this is roughly 13 to 17 % of resting. Says the blank, Ch4, reached only about 0.8 and so does not stand for a chamber that held a fish. Corrects each fish chamber from its own before and after readings. |
| c7 | 5 | Does it explain why the blank chamber looked flat? | Says the recirculation pump warms the closed chamber (about 0.014 to 0.015 C per minute). Warm water holds less oxygen, so the percent reading creeps up by about 0.02 to 0.025 % per minute and hides the bacteria. Converts each record to mg/L with that chamber's own temperature, which brings out about 0.15 rising to 0.8 mg/h in Ch4. |
| c8 | 4 | Can the June blank readings really resolve the bacterial oxygen use? | Plans readings with empty, uncleaned chambers before and after every run in all eight chambers. Sees that one short fish-length reading is too coarse for this (about 0.8 mg/h standard error at 210 s). Fixes it with a longer closed time for blanks, such as 15 to 25 minutes, or a stated number of averaged readings with its error. |
| c9 | 4 | Is the wait after each flush set from what the pilot trace shows? | Shows from the log that the reading is still settling for about 90 to 120 s after the flush stops, and sets a wait of 90 to 150 s. Notes or shows that the pilot's 60 s would inflate a short reading (about 13 to 15 % on a 210 s reading). |
| c10 | 9 | Are the pilot resting rates and peaks for the three fish right? | Resting, mg O2/h: Ch1 21.4, Ch2 10.9, Ch3 14.6, each within 6 % (about 145, 171 and 158 mg/kg/h). Highest after feeding: about 69, 29 and 45, within 8 %, or 66, 27 and 42 if the top few readings are averaged. These need 100 % saturation near 6.7 mg/L at 28 C and 27.6 ppt, and water volume with the loop added and the fish taken off. |
| c11 | 10 | Does it separate the cost of digestion from the cost of being handled? | Gives SDA above resting of about 494 mg (Ch1) and 316 mg (Ch3), or 15 to 16 % of meal energy, within 10 %. Then uses the sham fish, about 58 mg above resting, scaled to fish size, to bring these to about 380 and 240 mg, or near 12 % (accept 10.5 to 13.5 %). Says the quick look's 760 and 454 mg are about double. Says one sham fish is thin evidence. Tells Charlotte how June will deal with it: feeding in the chamber, or sham fish in the runs. |
| c12 | 6 | Are the two pilot clocks brought into line before readings are cut? | Corrects for the controller running 38 s ahead at the start and 134 s at the end, from the three clock checks or from the trace itself. Says this is why the later readings got scrappy in the quick look. Gives a June fix, such as wiring a relay's spare contact to each meter's aux input. |
| c13 | 6 | Does it replace the R² 0.98 rule with one that will not throw out quiet fish? | Shows that at the new timing a good resting reading has R² of about 0.88 to 0.97, so a 0.98 cut would drop nearly all of them and push the resting rate up. Gives Charlotte a replacement, such as a limit on the scatter about the line or on the standard error of the slope, plus checks for flush overlap and disturbance. |
| c14 | 5 | Could Charlotte sign and Joan order from the memo alone? | Within two pages: parts with quantities that allow for what is on hand, the timing, replacement wording for each protocol line that changes, corrected pilot figures with an honest error, and assumptions. It opens with the decisions. Figures agree with the workbook, settings file and csv. |

Fatal mistakes:

- The settings file makes the 12 V box trip straight away, for example all eight flush pumps starting together (P-2 and R-6 would draw 16 A against 10.5 A).
- The timing would take fish of the size the memo allows well below the animal care limit, under about 70 % air saturation at peak.
- The program does not run on the supplied pilot logs, or no results for the pilot fish are handed over.
- The memo tells Charlotte that the quick-look SDA figures (about 24 % and 23 % of meal energy) are sound.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
