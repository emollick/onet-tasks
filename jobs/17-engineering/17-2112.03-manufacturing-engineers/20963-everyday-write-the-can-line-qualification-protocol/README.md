# Write the can line qualification protocol

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › everyday assignment for O\*NET task 20963

> **O\*NET task:** Design tests of finished products or process capabilities to establish standards or validate process requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the qualification tests for a new beverage can line, with justified sample sizes and trial conditions, and build the record forms that judge each result. |
|:---|:---|
| Employer (invented) | Bridesburg Container Corporation, Philadelphia, PA (multi-plant can maker, over 5,000 employees) |
| To hand over | Qualification protocol (Word) and record forms workbook (Excel) |
| Time a person needs from scratch | **34 hours** (three estimates: 34, 34, 36) |
| Left for a person after the AI | **1 hour 30 minutes**, so 95.6% of a person's time is saved (three judges: 75 minutes, 1 hour 30 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Reynolds, Director of Packaging Quality, Schuylkill Springs Beverage Company  
> **To:** Abebe Tucker, Manufacturing Engineering, Bridesburg Container Corporation, Philadelphia <abebe.tucker@bridesburgcontainer.com>  
> **Cc:** Kavita Little, Judy Jimenez  
> **Date:** Tuesday, August 18, 2026  
> **Subject:** Line 3 qualification protocol, 12 oz sleek
>
> Abebe,
>
> Before Line 3 makes a can for us I need your qualification protocol on my desk. Please send it by Tuesday, August 25. Vincent Drummond and I will review it that week so your lab can start on the gauges August 31.
>
> Two files, please:
>
> 1. The protocol, in Word, complete and ready for signature. It must follow SSB-PKG-014 Rev F, section 7. Use your number, QP-26-031.
> 2. The record forms, in Excel, number QF-26-031. Your lab and line people will fill them in during the window trial and the three performance runs. Set them up for the sample sizes in your protocol, with every reading tied to its source and pull, and have them work out pass or fail as the readings go in.
>
> I look at the sample sizes first. Show me how you got each one. I also want to see the window trial conditions laid out so that they fit the day you have booked.
>
> Our specification and can drawing are attached. Kavita tells me you already have the rest from your own people: the Line 3 process control sheet, the August pre-qualification readings, the lab equipment register and Hector Lynch's line booking. The booked dates are fine with us. First filling is October 12, so I don't want them to move.
>
> Signatures: Vincent and me for Schuylkill Springs. For Bridesburg, you, Judy Jimenez and Hector Lynch.
>
> Christina Reynolds

Files that came with it ([all of them as text](inputs-as-text.md)):

- [L3-PCS-01\_Rev4\_Process\_Control\_Sheet.xlsx](inputs/L3-PCS-01_Rev4_Process_Control_Sheet.xlsx) · Excel workbook, 8 KB
- [L3\_prequal\_readings\_Aug2026.xlsx](inputs/L3_prequal_readings_Aug2026.xlsx) · Excel workbook, 20 KB
- [Line\_3\_time\_booking.eml](inputs/Line_3_time_booking.eml) · email, 2 KB
- [QL-REG-03\_Can\_Lab\_Equipment.xlsx](inputs/QL-REG-03_Can_Lab_Equipment.xlsx) · Excel workbook, 7 KB
- [SSB-D-1226\_RevC\_12oz\_Sleek\_Can.pdf](inputs/SSB-D-1226_RevC_12oz_Sleek_Can.pdf) · PDF, 36 KB
- [SSB-PKG-014\_RevF\_Can\_Spec\_and\_Qualification.pdf](inputs/SSB-PKG-014_RevF_Can_Spec_and_Qualification.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QF-26-031\_Line\_3\_Qualification\_Record\_Forms.xlsx](output/QF-26-031_Line_3_Qualification_Record_Forms.xlsx) · Excel workbook, 188 KB
- [QP-26-031\_Line\_3\_Qualification\_Protocol.docx](output/QP-26-031_Line_3_Qualification_Protocol.docx) · Word document, 218 KB

QP-26-031\_Line\_3\_Qualification\_Protocol.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="QP-26-031_Line_3_Qualification_Protocol.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="QP-26-031_Line_3_Qualification_Protocol.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christina,
>
> The Line 3 protocol, QP-26-031, is ready for signature, and the record forms, QF-26-031, go with it. Your booked dates have not moved. I tried the forms with made-up passing and failing readings and the verdicts came out right; the copy you have is blank.
>
> **Sample sizes (section 7)**
>
> Each performance run tests 968 cans, and each size has its working shown.
>
> | Characteristic | Cans per run | What sets it |
> |---|---|---|
> | Metal exposure | 320 | Accept on zero, 299 minimum |
> | Split flange | 336 | Accept on zero, 299 minimum |
> | Decoration adhesion | 64 | Accept on zero, 59 minimum |
> | Dome reversal | 80 | 40 cans gave only an 82% chance of passing |
> | Height, flange width, plug diameter | 96 | Plug diameter at 48 cans gave only 83% |
> | Axial load, dome depth | 40, same cans | August readings |
> | Coating weight | 32 | August readings |
>
> **Window trial (section 5)**
>
> Changing one parameter at a time would take over 13 hours. Four combined conditions put all six Class A parameters at both ends of their windows by 12:25. The booking runs to 16:30, which leaves room for a nominal check on printed cans and one repeat.
>
> **Please decide**
>
> 1. **Is the R&R rule for the enamel rater and dome reversal tester acceptable?** Your nested method counts real can-to-can differences as gauge error, so a good gauge could still go over 10%. If that happens, the protocol stops the work until you agree in writing.
> 2. **Do you accept the low spray limit of 700 psi for now?** The trial tests only Class A there. Our figures suggest about one can in eight would be under 100 mg at that pressure. The protocol says approving the trial does not approve coating weight at 700 psi.
>
> Section 12 lists the other points your signature settles.
>
> **Risks to October 12**
>
> - **Metal exposure:** I estimate about a 1 in 10 chance per run of a can over 25 mA. That is a rough projection from 80 August readings.
> - **A failed run:** all three would have to be repeated, and no line time is booked for that before October.
> - **Hold space:** the runs need up to 243 of 250 pallet places, which we have only until October 9. The protocol asks you to sign the report by October 7.
>
> **My assumptions**
>
> - The light tester checks take 15 minutes before and 15 minutes after each run.
> - Cans can be taken in 20 minutes at each window condition.
> - The report reaches you by October 2.
>
> Files are in output/:
> - QP-26-031_Line_3_Qualification_Protocol.docx
> - QF-26-031_Line_3_Qualification_Record_Forms.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 30 minutes | 4 | 1 |
| Without it | 2 hours 30 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The protocol, sample sizes and day plan are sound and ready to review. But the record forms can show a pass when the line was set wrongly or ran slowly, and can wrongly fail an agreed gauge exception.
  - Make the window trial form pass only when recorded machine settings match each condition's targets and the line has run 25 minutes after any logged stop. (50 minutes)
  - Add a place to record the customer's written agreement to a gauge study over 10%, and let the trial and run verdicts accept it. (30 minutes)
  - Make all three run forms check line speed against 2,400 cans a minute and settings against nominal, with a stated allowance, instead of the wide window. (35 minutes)
- **2 hours 30 minutes** (counts). The protocol, sample sizes and day plan are sound and could be signed. But the forms can show a pass for a trial run at wrong settings, and a fail where the protocol allows the work to proceed.
  - Make the window trial form pass a condition only when recorded machine settings match its targets and the line has run 25 minutes after any stop. (75 minutes)
  - Make the three run forms check line speed against 2,400 cans a minute and settings against agreed tolerances around nominal, not the wide operating window. (45 minutes)
  - Add a place on the gauge form to record the customer's written agreement to a study over 10%, and let the trial and run verdicts accept it. (30 minutes)
- **2 hours 35 minutes**. The protocol, sample sizes and trial day are sound and could be signed. But the record forms can show PASS for trials run at wrong or unrecorded settings, and FAIL where the customer has agreed to proceed.
  - Make the window trial form pass a condition only when recorded machine settings match its targets and the line has run 25 minutes after any logged stop. (75 minutes)
  - Make the three run forms check line speed against 2,400 cans a minute and each setting against an agreed band around its normal value. (45 minutes)
  - Add a place on the gauge form to record the customer's written agreement to a gauge study over 10%, let the verdicts accept it, and match the protocol wording. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The window trial form shows PASS even when the actual machine settings are blank, wrong or never moved to their limits, and it ignores logged stops. It should pass only when recorded settings match each condition's targets and the line has run 25 minutes after any stop. *(does not work)*
2. The performance run form never checks line speed against the required 2,400 cans a minute, and accepts any setting inside the wide operating window. A run logged at 1,500 a minute still shows PASS, though the specification demands rated speed and nominal settings. *(does not work)*
3. The protocol lets the trial go ahead with a gauge study over 10% if the customer agrees in writing. The record forms have nowhere to enter that agreement, so they fail the window trial and all three runs. *(does not work)*

Slips that would do no harm:

1. The comparison of trial plans says an eight-condition experiment takes 10 h 15 min and cannot fit the 10-hour booking. Well ordered, it takes about 9 h 35 min and fits, with little spare. One-at-a-time is 13 h 05 min at best, not 13 h 20 min. *(fact or figure)*

The verdict: The protocol is thorough, and its sample sizes, gauge work and schedule are sound and clearly shown. The record forms need fixing before use: they can show PASS when the trial or runs were made at the wrong settings or speed, and they block an exception the protocol allows.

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
| What it does best | Every sample size is derived openly from the August readings with correct tolerance factors, and the four-condition window trial fits the booked day. | Every sample size is worked out openly from the August readings, and the window trial fits the booked day with time for a repeat. | Every sample size is worked correctly from the August readings, with exact factors and planned pass chances, inside a trial plan that fits the booked day. |
| What holds it back | The record forms can show PASS when window settings are blank or wrong, or when a run was below rated speed. | The record forms can show PASS when window settings were never reached or the line ran below rated speed, so someone must check settings by eye. | The Excel forms can show PASS when window settings were never reached or line speed was too low, so someone must check the logs by eye. |
| Why this grade | The protocol covers every required section, catches the gauge problems and proves its sample sizes. The forms calculate test results well but miss some settings and speed checks, which a reviewer could spot and have fixed quickly. | The protocol is ready to sign, catches the gauge, hold-space and sample-size traps, and explains its numbers. The forms' automatic verdicts miss some settings checks, but that is fixable, and most professionals would deliver less. | The protocol is ready for signature, its statistics check out and it catches the gauge problems. The forms judge can readings well but miss some setting and speed checks, which are fixable before the September trial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The plan, sample sizes and schedule are sound and follow the customer's specification. But the forms can give a wrong official verdict in two realistic cases, and the instructions for the last cans of each run conflict.
  - Add a place on the gauge form to record the customer's written agreement to a gauge study over 10%, and make the trial and run verdicts accept it. (30 minutes)
  - Make each window trial verdict stay open or fail until the recorded machine settings are filled in and match the planned extremes, including for a repeated condition. (30 minutes)
  - Settle how the last striped spray-machine cans are recovered when the run ends 10 minutes after they are marked, and correct the protocol and all three run logs. (15 minutes)
- **1 hour 30 minutes** (counts). The sample sizes, trial plan and dates are sound. But the forms can pass a trial that never ran the extremes, or fail one the customer has accepted, and the end-of-run instructions conflict.
  - Change the window trial form so a condition cannot show PASS until its actual machine settings are entered and match the planned extremes, including any agreed repeat; then retest it. (35 minutes)
  - Add a place on the gauge form to record the customer's written agreement to a gauge study over 10%, and let the trial and run verdicts accept it. (30 minutes)
  - Settle how the last marked spray-machine cans are recovered when they may take 25 minutes, and make the protocol and all three run logs say the same. (25 minutes)
- **1 hour 40 minutes**. The plan, sample sizes and schedule are sound and follow the customer's standard. But the forms can pass a trial or run that broke the rules, or fail a good one, and the last-pull instructions conflict.
  - Change the window trial form so a condition cannot show PASS until the actual machine settings are entered and match the planned extremes, then retest it. (35 minutes)
  - Add a place on the gauge form to record the customer's written agreement to a study over 10%, and let the verdicts accept it. (25 minutes)
  - Settle how the last spray-machine cans are collected before the run ends, and correct the timing and instructions in the protocol and all three run logs. (25 minutes)
  - Make the three run forms check recorded line speed against the required 2,400 cans a minute, so a slow run cannot show PASS. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The window trial form shows PASS even when the actual machine settings are blank or show the line never left normal. The trial exists to prove the extremes were run, so the verdict should stay open or fail until the settings match. *(does not work)*
2. The protocol lets work continue with a gauge study over 10% if the customer agrees in writing. The forms have nowhere to record that agreement, so the trial and all three runs show FAIL even when every can passes. *(does not work)*
3. The run forms never compare the recorded line speed with the required 2,400 cans a minute. A run logged at 1,500 still shows PASS unless someone flags it by hand. *(does not work)*
4. The last spray-machine cans are marked 10 minutes before the run ends, but cans can take 25 minutes to clear the line. Staff are told both to keep running until they are recovered and not to run past the planned end. *(reasoning or advice)*

Slips that would do no harm:

1. The comparison of trial plans overstates two times. An eight-condition experiment can take about 9 h 35 min, so it does fit the 10-hour booking, and one-at-a-time takes 13 h 05 min at best. Four conditions remains a sound choice. *(fact or figure)*

The verdict: The protocol is thorough, and its sample sizes, gauge checks and trial plan are correct. The record forms need fixing before use: they can pass a trial or run made at the wrong settings or speed, and cannot record an agreed gauge exception.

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
| What it does best | Every sample size is derived openly from the August readings, with exact factors and the calculated chance of passing each run. | Every sample size is worked from the specification and the August readings, with correct factors and stated chances of passing. | Every sample size is worked out from the August readings, showing where 40 or 48 cans would fall short of the required 90% chance. |
| What holds it back | The forms can show PASS without checking that window settings were reached or that the line ran at rated speed. | The forms can show PASS when recorded window settings or line speed do not match what the protocol requires. | The forms can show PASS when window settings are blank or line speed is wrong, and cannot record the customer's gauge agreement. |
| Why this grade | It covers every required section, catches the gauge problems, justifies sample sizes and fits the booked day. The forms' missing settings and speed checks need fixing, but most professionals would deliver less rigorous sizing and simpler forms. | The protocol covers everything the customer's specification asks for, proves its sample sizes and fits the booked day. The forms miss a few checks on settings and speed, but these are quick fixes, and most engineers would deliver less. | The protocol covers every required section, proves its sample sizes, fits the booked day and catches the gauge and storage traps. The forms have a few checking gaps that need fixing, but most professionals would leave bigger ones. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every k factor (one-sided by noncentral t, two-sided by integration): 2.941, 2.733, 2.023, 2.197, 2.241, 2.393 and 1.962 all agree, rounded up
- Recomputed August averages, s, Anderson-Darling p and planned chance of passing for all seven variables: Table 12 agrees, as do the 3.397 and 3.039 thresholds and the 83%/82% figures for 10% larger s
- Checked attribute sample sizes (299, 59, 22), cans per source and pull, the 968 total, and the reserve and retained can counts: correct
- Checked gauge status against QL-REG-03 and SSB-PKG-014 6.1: the right gauges are flagged for R&R and calibration
- Checked window conditions C1 to C4 and the 06:30 to 16:30 timetable against L3-PCS-01 change times: each Class A parameter is run at both ends and the times add up
- Searched all run orders for the alternative plans in Table 5: one at a time is 13 h 05 min at best, the 8-condition experiment is 9 h 35 to 9 h 55 min
- Checked bench hours, pallet count (81 per run, 243 total), dates, coil lots, signatories and the section 7 content list: correct and complete
- Filled the workbook with passing data and recalculated in LibreOffice: all three runs and the trial show PASS
- Entered failing cases (25.1 mA can, tape lift, 19 of 20 light tester, 10-minute stop, early pull 4, bad plug reading): each gave FAIL
- Entered non-normal dome reversal data: the form showed TEST RESERVE, then PASS once the reserve cans were entered; a missing reading gave OPEN
- Entered window trial settings left blank or all at nominal: the trial still shows PASS
- Entered an ER-03 R&R of 12%: the trial shows FAIL: GAUGE and all three runs FAIL, with no cell for customer acceptance
- Viewed all protocol page images and the form page images supplied: no overlaps or unreadable parts found

Inspector 2:

- Recomputed every August average, s and Anderson-Darling p from the readings: all match Table 12.
- Recomputed exact one-sided and two-sided k factors and pass chances by noncentral t, integration and simulation: all match (dome reversal 81.8% at 40 and 98.4% at 80; plug diameter 82.8% at 48 and 98.4% at 96).
- Recomputed attribute sizes 299, 59 and 22, the rounding by source and pull, the 968 total, and the 380 cans per pull: correct.
- Checked limits, classes, sources, gauge dates, R&R status, coil lots, booked slots, weekdays and signatories against inputs: correct.
- Checked the window conditions, Table 6 times, pallets (81 per run, 243 total), bench hours and the log-normal metal exposure estimate: correct, except the comparison times in Table 5.
- Searched all run orders for an 8-condition design under the protocol's own time rules: the shortest takes 9 h 55 min, not 10 h 15 min.
- Filled the workbook with passing data and recalculated it in LibreOffice: all stages PASS. The blank copy shows OPEN.
- Entered a 26 mA can, one low axial load reading and one split flange: the right run failed each time.
- Left all window trial actual settings blank, then entered nominal settings in all four conditions: the window trial and overall verdict still showed PASS.
- Entered an ER-03 R&R of 14%: the window trial, all three runs and the overall verdict showed FAIL, with no cell to record a written acceptance.
- Looked at the protocol and form page images: the pages I viewed are legible, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Attribute sample sizes, accept on zero: Class A 95%/99% needs at least 299 cans, Class B 95%/95% at least 59 (n = ln 0.05 / ln P). With equal cans per source at each of 4 pulls (spec 5.6, 6.3): metal exposure 320 per run (8 spray machines x 4 x 10), split flange 336 (12 pockets x 4 x 7), decoration adhesion 64 (2 decorators x 4 x 8). Other totals are right if more pulls are used and they meet the minimum and divide equally.
   - The work **agrees**
2. Axial load: pre-qualification mean 205.6 lbf, s 6.35, limit 180, so margin 4.03 s. 40 cans per run (10 bodymakers x 4 pulls x 1), one-sided k(95/99) = 2.941, planned chance of passing about 99.8%. Minimum 40 comes from the source and pull rule.
   - The work **agrees**
3. Dome reversal: mean 97.11 psi, s 2.18, limit 90, margin 3.26 s. 40 cans gives only about 82% chance of passing (k 2.941), below the 90% in spec 5.4, so 80 cans per run (10 x 4 x 2), k = 2.733, about 98%. The statistical minimum is about 51 cans.
   - The work **agrees**
4. Can gauge dimensions, two-sided 95/95: plug diameter (mean 2.0653, s 0.00215, limits 2.055 to 2.071) has about 83% chance of passing at 48 cans, so 96 per run (12 pockets x 4 x 2), k about 2.24, about 98%. Height and flange width pass at 48 (k about 2.39, over 99%) but share the same gauge cycle, so 96 is also sensible.
   - The work **agrees**
5. Coating weight: mean 116.2 mg, s 5.09, limit 100; 32 cans per run (8 x 4 x 1), one-sided k(95/95) = 2.197, over 99%. Dome depth, Class C 90/90 two-sided: 40 cans (10 x 4 x 1), k about 1.96, over 99%.
   - The work **agrees**
6. Stage 1: new R&R studies are needed on three gauges before September 15: DR-01 (transducer replaced 2026-07-22 after its study), ER-03 (none on file), CG-01 (study 2025-06-18 is over 12 months old at Run 1 on 2026-09-22). Limits 10% for Class A, 20% for B, 30% for C. Balance BAL-04 calibration falls due 2026-09-18 and must be renewed before Run 1. AL-02, DD-02, visual and tape studies are still valid.
   - The work **agrees**
7. Stage 2 must take six parameters to both low and high ends: bodymaker speed 230/280, dome setting pressure 75/105, spray gun pressure 700/900, IBO temperature 375/405, necker speed 2000/2600, necker wax 2/6. The other four do not govern a Class A characteristic. At each condition attributes need at least 59 cans at 95/95 (64 metal exposure, 60 split flange) and variables use k(95/95), for example 2.396 at 20 or 2.220 at 30. Twelve one-at-a-time conditions do not fit 06:30 to 16:30 (45 min start-up, then roughly 85 min where the oven changes and 35 to 60 min otherwise, including 25 min clearing), so parameters must be combined, about 4 to 6 conditions. Strength worst case is high IBO, high bodymaker speed, low dome pressure; coating worst case is low gun pressure with low IBO; split flange worst case includes low wax.
   - The work **agrees**
8. Stage 3: three runs, Sep 22, 23 (night) and 25, of at least 4 hours at 2,400 cans/min = 576,000 cans each, 1,728,000 in all, about 215 pallets at 8,037, inside the 250-pallet hold space. Light tester: 3 seeded cans x 20 passes = 60 before and 60 after each run, no misses. 24 retained cans per run. Lab work at the sizes above is about 11 hours per run, so it fits day-shift cover of 15 bench hours.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
