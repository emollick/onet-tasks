# Compare two fuel cell membranes from durability tests

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › demanding assignment for O\*NET task 16419

> **O\*NET task:** Analyze fuel cell or related test data, using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze eight fuel cell durability tests to say whether a new membrane assembly lasts longer, what life can be advertised, and whether to sign the order. |
|:---|:---|
| Employer (invented) | Robledo Test Laboratories, Las Cruces, NM |
| To hand over | Two-page Word note, Excel results workbook and a runnable R or Python script |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bradley Hall, Chamisal Remote Power (bradley.hall@chamisalremote.com)  
> **To:** Beatriz Peterson, Robledo Test Laboratories (beatriz.peterson@robledotestlabs.com)  
> **Date:** Monday, December 14, 2026  
> **Subject:** KM-120E vs KM-150, what did we learn?
>
> Hey Beatriz,
>
> Anna says you're the one to crunch the numbers on our durability runs. Great, because I've got eight stacks' worth of data and a decision to make.
>
> Quick recap: KM-150 is the MEA we ship today. KM-120E is the one Corvane wants to move us to. I have a purchase order for 4,000 KM-120E sitting on my desk and I'd like to sign it Friday. I'd also like to put "10,000 hours" on the new CRP-60 datasheet.
>
> Elizabeth here took a quick pass last week. She gets KM-120E decaying 36% slower, good for about 12,700 hours to 10% loss. That's what is in my slides right now. Her sheet is in the folder with your raw data, the test plan, the build records, the station log and the rest.
>
> What I'd like to know:
>
> 1. Does KM-120E really decay slower than KM-150? By how much, and how sure are you?
> 2. How many hours should I expect from a CRP-60 with each one, and what number can I honestly print on the datasheet?
> 3. Do I sign the order? Tell me what you'd do in my shoes.
>
> What I need back, by end of day Thursday:
>
> - A note to me, two pages max, in Word. Our board chair and Thuy in production will read it too, so go easy on the jargon. A chart or two is welcome.
> - An Excel workbook with the results behind it, by stack and by cell, so Elizabeth can follow along and see where her numbers and yours differ.
> - The script you used, R or Python, whichever you like. It should run on the files as they came, so we can rerun it.
>
> If something in the data can't answer my question, just say so. I'd rather hear it from you than from a customer.
>
> Thanks a bunch,  
> Bradley
>
> Bradley Hall  
> VP Product, Chamisal Remote Power  
> Deming, NM

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0147\_LSV\_all.csv](inputs/26-0147_LSV_all.csv) · CSV table, 88 KB
- [26-0147\_durability\_C1.csv](inputs/26-0147_durability_C1.csv) · CSV table, 695 KB
- [26-0147\_durability\_C2.csv](inputs/26-0147_durability_C2.csv) · CSV table, 695 KB
- [26-0147\_polcurves.xlsx](inputs/26-0147_polcurves.xlsx) · Excel workbook, 59 KB
- [26-0147\_stack\_build\_records.xlsx](inputs/26-0147_stack_build_records.xlsx) · Excel workbook, 10 KB
- [26-0147\_station\_log.xlsx](inputs/26-0147_station_log.xlsx) · Excel workbook, 16 KB
- [MC-2609-114\_current\_transducer\_cal.pdf](inputs/MC-2609-114_current_transducer_cal.pdf) · PDF, 5 KB
- [RE\_Leftover\_MEAs\_and\_shipping.eml](inputs/RE_Leftover_MEAs_and_shipping.eml) · email, 2 KB
- [RTL-TP-0412\_RevC\_test\_plan.docx](inputs/RTL-TP-0412_RevC_test_plan.docx) · Word document, 40 KB
- [quicklook\_MEA\_Dec7.xlsx](inputs/quicklook_MEA_Dec7.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0147\_results.xlsx](output/26-0147_results.xlsx) · Excel workbook, 62 KB
- [analyze\_26-0147.py](output/analyze_26-0147.py) · Python code, 49 KB
- [KM-120E\_note\_to\_Bradley.docx](output/KM-120E_note_to_Bradley.docx) · Word document, 257 KB

KM-120E\_note\_to\_Bradley.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KM-120E_note_to_Bradley.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KM-120E_note_to_Bradley.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Bradley,
>
> I've finished the two-page note, the results workbook and the script.
>
> **Most urgent: your three pilot CRP-60s near Hatch.** Thuy says they were built entirely from membrane roll 26-0719. In our test, that roll leaked more hydrogen across the membrane the longer it ran. At that pace the first unit locks out around the end of February, possibly by mid-February, and that can't be cleared in the field. Swap all three for KM-150 stacks by January 29.
>
> **Your three questions**
>
> 1. **Does KM-120E decay slower? No.** The good roll (26-0688) decays 3% slower than KM-150, with a 95% range from 4% faster to 9% slower, so I can't tell them apart. Roll 26-0719 looks 42% slower only because its membrane is thinning, which props up the voltage as it wears out.
> 2. **How many hours?**
>    - **KM-150:** expect about 8,000 hours. Print "7,000 hours, projected from 2,500-hour tests at rated load." The data don't support 10,000.
>    - **KM-120E:** about 8,300 hours if the roll is good, and about 3,000 if it's like 26-0719. I'd print no figure for it.
> 3. **Do you sign? No.** Your 4,000 pieces would come from new rolls nobody has tested, and Corvane's screen passed the bad roll. If you still want KM-120E, the note gives a 1,000-hour test for approving each roll.
>
> **Elizabeth's 36%:** her arithmetic is right, but two faults on our side fed it. One stack's last reading was taken without the usual overnight rest, and one station ran at 82 A instead of 80 A for 1,240 hours. Correcting both and using every checkpoint brings 36% down to 22%, and nearly all of that comes from the bad roll. Please take the 36% and the 12,700 hours out of your slides.
>
> **What the data can't answer**
> - How the new rolls will behave.
> - What happens after 2,500 hours. Every life figure assumes wear continues at the same pace.
> - How site conditions such as dust, altitude, and starts and stops change things.
>
> **Two things I need from you**
> - Can we keep the eight stacks for now? Thuy asked for them back. I'd like to open some 26-0719 cells to confirm the thinning and put KM-150 stacks back on test; we'd quote that first.
> - Do you have run hours from KM-150 units in the field? They'd be the best check on the 7,000.
>
> Beatriz
>
> Files are in output/:
> - KM-120E_note_to_Bradley.docx
> - 26-0147_results.xlsx
> - analyze_26-0147.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three questions clearly, catches the failing membrane roll and both test faults, and the script runs and reproduces the key decay figures. The remaining slips are small wording points that change no number or decision that matters.
- **Nothing** (counts). It answers all three questions clearly and correctly, catches the failing membrane roll and the pilot-unit risk, and the script reruns on the supplied files. The small wording and count slips change no decision.
- **Nothing**. All three questions get clear, well-supported answers, and the danger to the pilot units is caught. The script reruns on the original files and reproduces the workbook exactly. The known slips change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says Thuy reported the pilot units were built 'entirely' from the bad membrane roll. She said only that the roll went into those three stacks. This is an inference to confirm with her; the advice to swap them still holds. *(fact or figure)*
2. The note says fixing the two test faults cuts the 36% advantage to about 22%. Those fixes alone give 23%; reaching 22% also needs every checkpoint used, as the cover message correctly says. *(fact or figure)*
3. The workbook's 'Stops between checkpoints' row says each stack had one to three trips. The station log shows two to four unplanned stops per stack, with four on RTL-2603. No result depends on this count. *(fact or figure)*

The verdict: Strong, dependable work: it finds the failing membrane roll, warns about the pilot units in time, corrects both test faults and gives clear, cautious advice on the order and datasheet. Only small wording and count slips remain, and none changes a decision.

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
| What it does best | It traces the apparent gain to one thinning membrane roll and warns that three pilot units in the field use that same roll. | It finds that one membrane roll's apparent advantage comes from wearing thin, and turns that into an urgent, dated warning about the three pilot units. | It finds that one membrane roll is wearing thin, explains the false voltage advantage, and warns that three field units are at risk. |
| What holds it back | A few statements run slightly ahead of the evidence, such as saying the pilot units were built entirely from the bad roll. | A few small statements are looser than the evidence, such as the 22% attribution and the pilots being built "entirely" from the bad roll. | Small wording slips, such as crediting the drop to 22% to two fixes alone and stating that pilots are entirely bad-roll as fact. |
| Why this grade | It answers all three questions plainly, corrects both test faults, separates the two membrane rolls and flags an urgent field risk. The script reruns on the original files, and the known slips change no decision. | It answers all three questions plainly, catches both test faults and the bad roll, and warns about units already in service. The script reran cleanly and the workbook traces every step. The slips change no decision. | It answers all three questions plainly, corrects both test faults, catches an urgent field risk most would miss, and gives a defensible datasheet number. The script reran cleanly on the original files. The slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran analyze\_26-0147.py on the delivered inputs, with default and custom folders: it runs cleanly and reproduces every cell of the submitted workbook (0 differences).
- Decay rates by stack and by roll: KM-150 7.39, roll 26-0688 7.19, roll 26-0719 4.29 µV/h. The 3% figure with a -4% to 9% range and the 42% figure both hold.
- ST-3 current error: the calibration report (82.01 A true against 80.00 A shown) and a 2.5% step in the shunt/display ratio at 1,240 h in RTL-2607 agree. RTL-2603 was unaffected. The correction is applied to the right checkpoints (0, 500, 1000 h).
- RTL-2601 at 2500 h: the log confirms no overnight soak, and leaving that reading out is justified. The on-load trace gives about the same rate (7.31 against 7.22).
- Crossover with the short removed: RTL-2608 cell 3 is a short (intercept stays near 1.3). All 20 cells of roll 26-0719 climb to 2.4-4.7 mA/cm², and the other rolls stay flat.
- 1,000 h roll-acceptance limit of 0.15 mA/cm²: smallest growth in the bad roll is 0.23 and largest elsewhere is 0.10, so it does sort all 40 KM-120E cells.
- Life figures: 8,000 / 7,200 h, 8,300 / 7,400 h and 3,000 / 2,700 h trace through the workbook formulas. Loss at 10,000 h is 12.2%.
- Pilot dates: 2 Nov start plus 2,844 h is 28 Feb, plus 2,596 h is 18 Feb, and 29 Jan is 2,112 h. All correct.
- Elizabeth's 36% and 12,700 h reproduce. The step-by-step bridge was compared with the note's wording, and one figure is off by a point.
- Stops per stack counted from the station log: the workbook's 'one to three' does not match.
- Page images and charts: the note is two pages, the charts are readable and match the data, and the requested note, workbook and script are all present.

Inspector 2:

- Reran analyze\_26-0147.py on inputs/: it finishes in about 3 s and rebuilds the submitted workbook with no cell differences. Both charts are also produced.
- Voltage at 80 A by stack and cell, recomputed from the polarization curves: stack means, slopes and roll splits agree (7.39 / 7.19 / 4.29 µV/h).
- RTL-2607 current error: the calibration report and the shunt/display step (1.019 to 0.994 at 1240 h) both confirm 82 A. The correction is applied to the right checkpoints.
- RTL-2601 at 2500 h had no recovery (station log, 2 June): correctly excluded. My on-load slope to 2500 h is 7.31 µV/h against their 7.22.
- Crossover from my own LSV line fits: roll 26-0719 reaches 2.4 to 4.7 mA/cm² at 2500 h, and the other rolls stay flat. RTL-2608 cell 3 is a short (slope 9.7), as stated.
- Crossover projection: 1/crossover is linear with time, and the worst tested cell reaches 10 mA/cm² at about 3,200 h. The 60-cell and 180-cell estimates and the pilot dates (1,008 h on 14 Dec, 28 Feb, 18 Feb, 29 Jan) check out.
- Roll approval rule (growth over 0.15 mA/cm² at 1000 h): it separates all 40 KM-120E cells. The good roll's largest growth is 0.09 and the bad roll's smallest is 0.22.
- CRP-60 life arithmetic (8,000 / 7,200 / 8,300 / 7,400 h, and 12% loss at 10,000 h) is correct, with the 8 mV recoverable loss included.
- Elizabeth's figures (36%, 12,735 h, 8,133 h, p value) are reproduced correctly. The step-by-step bridge was traced.
- Thinning check: the resistance drop gives about 3.3 µV/h against a roll gap of 2.9 µV/h, so the claim holds.
- Note is two pages in Word, and the charts are readable and match the data. Every page of the workbook was rendered; I looked closely at eight of them and found nothing cut off that matters.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL FIGURES are at 0.80 A/cm², from straight-line fits to the checkpoint curves (0 to 2,500 h, every 500 h). Decay in µV per hour per cell.
   - The work **agrees**
2. STACK DECAY, uncorrected then corrected. KM-150: RTL-2601 9.70 to 7.25; RTL-2603 7.65; RTL-2606 7.69; RTL-2608 7.10. Average 8.04 to 7.42. KM-120E: RTL-2602 6.30; RTL-2604 4.90; RTL-2605 5.81; RTL-2607 3.94 to 5.87. Average 5.24 to 5.72. Gap 2.80 to 1.70 (23%). Elizabeth's 8.27 and 5.31 differ slightly because she used only the first and last points.
   - The work **agrees**
3. CORRECTIONS. RTL-2607 at 0, 500 and 1,000 h: multiply the displayed current by 1.025, then interpolate each curve at a true 80 A (adds about 4 mV). RTL-2601: drop the 2,500 h curve. Raw durability-file trends mix temporary and permanent loss and should not be used directly for the decay rate.
   - The work **agrees**
4. CONFIDENCE. Station pairs (KM-150 minus KM-120E): ST-1 1.44, ST-2 1.39, ST-3 1.78, ST-4 2.20. Mean 1.70, 95% interval 1.11 to 2.30, p = 0.003. Welch test on stack averages: 0.83 to 2.58, p = 0.005.
   - The work **agrees**
5. RESISTANCE. HFR in mΩ·cm² per cell = stack reading in mΩ x 100 cm² / 10 cells. KM-150 56.4 to 56.2. KM-120E: RTL-2602 50.8 to 46.1, RTL-2604 50.4 to 43.3, RTL-2605 50.7 to 46.1, RTL-2607 50.4 to 45.4. After adding back current x HFR, decay is 7.47 (KM-150) and 7.41 (KM-120E), difference 0.06, 95% interval -0.21 to 0.33.
   - The work **agrees**
6. BY ROLL. Decay: 25-0412 7.6, 25-0455 7.3, 26-0688 7.2, 26-0719 4.2. Crossover at 0 and 2,500 h in mA/cm²: 1.26 to 1.31, 1.27 to 1.32, 1.66 to 1.74, 1.63 to 3.32. Open-circuit voltage falls about 31 mV in 26-0719 and 13-16 mV in the others. Steps for 26-0719 every 500 h: 1.63, 1.81, 2.04, 2.34, 2.74, 3.32, clearly accelerating.
   - The work **agrees**
7. CROSSOVER LIFE (first cell to 10 mA/cm²) in the 10-cell stacks RTL-2602, 2604, 2605, 2607. Thinning model, straight line in 1/crossover, best fit: 3,490, 3,190, 4,170, 3,370 h. Exponential: 5,120, 4,490, 6,610, 4,920 h. Quadratic: 4,790, 4,160, 6,490, 4,610 h. Straight line (poor fit): 9,010, 7,450, 12,890, 8,610 h. For 60 cells all from 26-0719, median first failure is about 2,840 h (thinning, lognormal spread) or 3,900 h (exponential). Weibull spreads give about 2,040 to 2,580 h. With 30 such cells: about 2,300 to 4,200 h. The conclusion holds under every one of these models.
   - The work **agrees**
8. VOLTAGE LIFE. 10% of 0.673 V = 67.3 mV, / 7.42 = about 9,070 h for KM-150. 95% interval on the average 8,530 to 9,670 h. One-sided 90% bound 8,780 h. 90/90 bound for single stacks 8,060 h. KM-120E on voltage alone: about 11,800 h, not its true life. Roll 26-0688 alone: about 9,400 h, no better than KM-150.
   - The work **differs, and the work is right**: Work gives 8,000 h after deducting 8 mV that nonstop units never recover; workbook also shows 9,107 h without it.
9. PILOT STACKS. On load since the morning of November 2, 2026. 1,000 h falls about December 14, 2,000 h about January 24, 2027, 2,840 h about February 28, and 3,900 h about April 13.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Mixed models with stack as a random effect, bootstrap by stack, correcting current by the local curve slope, estimating rather than dropping the RTL-2601 point, and 90% or 95% confidence are all fine if results fall in the stated ranges. Conditional advice such as 'sign only if each roll passes a durability test first' counts as holding the order. A worker may say that a good roll of KM-120E looks equal to KM-150 and starts about 4 mV higher.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Station ST-3's current transducer read 2.44% low from the start of RTL-2607 until it was swapped at 1,240 h. It must be pieced together from the calibration report (size), station log (swap time and the July 8 power bump) and auxiliary shunt channel (when it began). A professional re-reads the first three curves at the true current. Uncorrected, it makes KM-120E look better.
- RTL-2601's final curve was run without the recovery soak. Only the station log says so. A professional knows that temporary voltage loss must be recovered before measuring permanent decay, and leaves the point out or adjusts it. Uncorrected, it makes KM-150 look worse.
- RTL-2608 cell 3 has a soft electrical short after re-torquing. At 0.4 V it has the highest reading of any cell and hides the real crossover difference. A professional separates the short (sloping line) from crossover (level offset).
- KM-120E cells come from two membrane rolls mixed within every stack. Only roll 26-0719 is thinning. Found by joining the build records to the sweep and voltage data. The same cells have the slowest voltage decay, because a thinner membrane has less resistance, so the apparent benefit is a symptom of the fault.
- End of life is whichever comes first, voltage or any one cell's crossover (test plan section 3). Crossover growth is accelerating and the product has 60 cells, so both straight-line projection and the 10-cell result overstate life.
- Roll 26-0719 is already in three field stacks, mentioned in passing in the shipping email. A professional raises it unasked.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Corrects stack RTL-2607 for the true current on station ST-3 before the 1,240 h transducer swap. | States that the ST-3 current reading was about 2.4-2.5% low (true 82.0 A when showing 80.0 A) for RTL-2607 from 0 h to the swap at 1,240 h, so its 0, 500 and 1,000 h curves need correcting. Corrected decay about 5.9 µV/h (accept 5.6-6.2), up from about 3.9. Uses the auxiliary shunt channel (ratio to main reading steps from 1.019 to 0.994 at the swap, and was 0.994 throughout RTL-2603) or the log to show that RTL-2603 in campaign 1 was not affected. |
| c2 | 8 | Keeps RTL-2601's 2,500 h curve out of the permanent-decay rate, because no recovery soak was run. | Says the last curve on RTL-2601 was taken straight off load without the overnight soak, so it includes temporary (recoverable) voltage loss of roughly 8 mV that the other curves do not. Excludes or adjusts it. RTL-2601 decay becomes about 7.2 µV/h (accept 6.9-7.6), down from about 9.7. |
| c3 | 5 | Reports corrected average voltage decay rates and the gap between the two types. | KM-150 about 7.4 µV/h (accept 7.2-7.7), KM-120E about 5.7 (accept 5.5-5.9), gap about 1.7 µV/h (accept 1.4-2.0), or roughly 23% slower (accept 19-27%), and says this replaces the client's 36%. |
| c4 | 8 | Bases confidence on four stacks per type, not forty cells per type. | Explains that cells in one stack share one station and history, so the stack is the independent unit. Gives an interval or p value from 4 v 4 stacks, paired by station, or an equivalent mixed model. Paired by station, the corrected gap is 1.7 with 95% interval about 1.1 to 2.3, p about 0.003. Unpaired is about 0.8 to 2.6, p about 0.005. Says the client's p of about 2e-10 overstates certainty. |
| c5 | 8 | Separates the electrical short in RTL-2608 cell 3 from true hydrogen crossover. | Gets crossover from the level part of each voltage sweep extended back to zero volts (or subtracts the slope), not the raw current at 0.4 V. Shows that RTL-2608 cell 3 reads about 5.2 mA/cm² at 0.4 V from 1,500 h on but has true crossover of about 1.3. It is a short of roughly 100 ohm·cm² that appeared after the tie rods were re-torqued at 1,000 h. Concludes that no KM-150 cell has a crossover problem, so the client's 'about the same for both' is wrong. |
| c6 | 11 | Finds that the KM-120E crossover growth comes only from membrane roll 26-0719. | Joins the build records to the cell data. Shows roll 26-0719 cells (20 of 40) rising from about 1.6 to 3.3 mA/cm² on average, worst about 4.7, while roll 26-0688 cells stay near 1.7 (1.66 to 1.74), as flat as KM-150. Says it appears in all four KM-120E stacks, so it is not a station or campaign effect. Also shows by roll that voltage decay is about 4.2 µV/h in 26-0719 and about 7.2 in 26-0688, the same as KM-150's 7.4. |
| c7 | 8 | Explains that KM-120E's voltage advantage is the membrane thinning, not better durability. | Uses the stack resistance (HFR) data: KM-120E falls about 4.6-7.1 mΩ·cm² per cell (average about 5.3, from about 50.6 to 45.2) while KM-150 stays flat near 56. At 0.8 A/cm² that adds back about 1.7 µV/h, the whole gap. With resistance removed, both types decay at about 7.4-7.5 µV/h and the difference is about zero (95% interval about -0.2 to +0.3). |
| c8 | 9 | Shows that KM-120E stacks reach the crossover limit well before 10% voltage loss. | Applies the 10 mA/cm² any-cell limit from the test plan. Recognizes that growth is speeding up, so a straight line is wrong. Projects first-cell failure in the four tested stacks at about 3,200-4,200 h (thinning model, where 1/crossover falls in a straight line) or about 4,200-6,600 h (exponential or quadratic). States that KM-120E's voltage-only figure of about 12,000 h is not its life. |
| c9 | 6 | Scales first-cell failure from 10-cell test stacks to the 60-cell product. | Says that a stack fails at its first bad cell, so a 60-cell stack reaches the limit sooner than a 10-cell one. Gives a figure from the cell-to-cell spread for a stack with roll 26-0719 cells: about 2,000-3,900 h if all 60 are from that roll, or up to about 4,200 h if half are. Central estimate near 2,800-3,000 h with the thinning model. Any stated method with a result in range is acceptable. |
| c10 | 8 | Gives a supportable KM-150 life and rejects 10,000 hours for the datasheet. | KM-150 expected life to 10% voltage loss is about 9,100 h (accept 8,700-9,400). The suggested print figure is lower, between about 8,000 and 8,800 h, and tied to a stated confidence bound (95% interval on the average about 8,500-9,700 h; 90/90 bound for single stacks about 8,000 h). Says plainly that 10,000 is not supported for either type, that no figure can be printed for KM-120E yet, and that this stretches a 2,500 h test more than three times over. |
| c11 | 7 | Advises not signing the KM-120E order as it stands, with workable conditions. | Clear advice to hold the order and keep shipping KM-150. Notes the order will come from new, untested rolls, and one of only two rolls tested was bad. Points out that the supplier's crossover screen cannot catch this, since both rolls passed it and started at about 1.6 mA/cm². Asks for the supplier's explanation and a roll-by-roll durability check, such as an open-circuit hold or fluoride release test. Treats the root cause as unproven. |
| c12 | 6 | Warns that the three pilot stacks in the field use the bad roll, and when they are at risk. | From Thuy Patterson's email: three CRP-60 pilot stacks built from roll 26-0719, on load since November 2, 2026, so about 1,000 h by mid-December. Warns that they could reach the lockout limit around 2,000-3,900 h, roughly late January to mid-April 2027. Advises checking crossover or open-circuit voltage now and planning replacement, and notes hydrogen reaching the air side as a safety matter. |
| c13 | 3 | The note answers the three questions first, in words a board chair can follow. | Two pages or fewer. Answers on decay, life and order appear near the top, technical terms are explained or avoided, and at least one readable labeled chart makes the main point (for example crossover over time by roll). |
| c14 | 4 | Elizabeth can trace her numbers to the corrected ones, and the script reruns. | The workbook steps from 8.3 and 5.3 µV/h (36%) to about 7.4 and 5.7 (23%), showing the effect of each correction, with results for all 8 stacks and 80 cells. The script runs on the supplied files unedited, apart from a folder path, and reproduces the workbook figures. |

Fatal mistakes:

- Tells the client to sign the KM-120E order as it stands, on the grounds that it lasts longer.
- Supports 10,000 hours or more as a datasheet life for KM-120E.
- Invents test data or results that are not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
