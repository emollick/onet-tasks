# Write the cobot contact test report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › demanding assignment for O\*NET task 16581

> **O\*NET task:** Document robotics test procedures and results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw contact-force measurements from a collaborative robot cell into a repeatable test procedure, a results report, a data workbook and a short note to the boss. |
|:---|:---|
| Employer (invented) | Tasman Machine Safety Testing, LLC, San Jose, CA |
| To hand over | Word test report (procedure and results), Excel run-by-run workbook, and half-page Word note |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Petrov  
> **To:** Miguel Burton  
> **Date:** Thursday, August 13, 2026, 12:10 PM  
> **Subject:** TR-2618 Berryessa, need it by end of day tomorrow
>
> Miguel,
>
> Between calls so this is quick. I need you to write up the Berryessa cell 3 job. Clyde did the measuring last week and is in Reno until the 24th with no signal, so you have what he left: traces, field log, his summary tab. He says everything came out green after the retune, so I told Jessica on the phone it looked good. Everything else they sent is in the folder too, plus our scope, WI-14 and the load cell cert that came back Tuesday.
>
> What I need:
>
> 1. The report, TR-2618, as one Word file. Part 1 is the test procedure, Part 2 is the results, same as the scope says. It goes to Jessica Padilla and Mei Foster at Berryessa. Julia signs it, so leave her the signature line. Write Part 1 for Amber. She has the truck open on August 20 if anything needs running again, and she has never seen this cell.
>
> 2. An Excel workbook with the run-by-run data, worked up from the traces and not copied off Clyde's tab. Julia will want to follow any number in the report back to a run.
>
> 3. A reply to me, half a page, Word is fine. I'll read it in the car on Monday before I walk in there at 10. Jessica will ask two things: can they keep running it the way it is set today with people next to it, and if anything has to change, what exactly do they set or move and what do we have to measure again. Give me actual numbers. She has to make 270 cartons an hour and she will not budge on that, so don't hand me something that can't do it without telling me.
>
> If you have to make a call on something, make it and tell me what you did. I'm in meetings the rest of today and flying tomorrow.
>
> Thanks,  
> Cheryl
>
> Cheryl Petrov  
> Test Services Manager  
> Tasman Machine Safety Testing, LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C3-LAY-01\_RevC\_cell\_layout.pdf](inputs/C3-LAY-01_RevC_cell_layout.pdf) · PDF, 5 KB
- [FW\_Cell\_3\_config\_export.eml](inputs/FW_Cell_3_config_export.eml) · email, 2 KB
- [Q-2618\_scope\_of\_work.pdf](inputs/Q-2618_scope_of_work.pdf) · PDF, 3 KB
- [RA-C3\_RevB\_risk\_assessment.xlsx](inputs/RA-C3_RevB_risk_assessment.xlsx) · Excel workbook, 8 KB
- [TC10\_safety\_config\_history.txt](inputs/TC10_safety_config_history.txt) · text, 3 KB
- [Telmar\_TC10\_safety\_manual\_extract.pdf](inputs/Telmar_TC10_safety_manual_extract.pdf) · PDF, 4 KB
- [WI-14\_RevD\_PFMD\_method.docx](inputs/WI-14_RevD_PFMD_method.docx) · Word document, 37 KB
- [cal\_cert\_LC-07\_M26-3390.pdf](inputs/cal_cert_LC-07_M26-3390.pdf) · PDF, 3 KB
- [cell3\_move\_list\_and\_cycle\_timer.csv](inputs/cell3_move_list_and_cycle_timer.csv) · CSV table, 1 KB
- [field\_log\_Q-2618.xlsx](inputs/field_log_Q-2618.xlsx) · Excel workbook, 12 KB
- [pfmd\_traces\_2026-08-04.csv](inputs/pfmd_traces_2026-08-04.csv) · CSV table, 211 KB
- [pfmd\_traces\_2026-08-05.csv](inputs/pfmd_traces_2026-08-05.csv) · CSV table, 210 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Reply\_to\_Cheryl\_Berryessa\_cell3.docx](output/Reply_to_Cheryl_Berryessa_cell3.docx) · Word document, 37 KB
- [TR-2618\_Berryessa\_cell3\_report.docx](output/TR-2618_Berryessa_cell3_report.docx) · Word document, 543 KB
- [TR-2618\_run\_data.xlsx](output/TR-2618_run_data.xlsx) · Excel workbook, 732 KB

Reply\_to\_Cheryl\_Berryessa\_cell3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Reply_to_Cheryl_Berryessa_cell3.docx, page 1" width="300"></a>

TR-2618\_Berryessa\_cell3\_report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TR-2618_Berryessa_cell3_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Cheryl,
>
> **Please call Jessica before Monday.** The cell isn't OK to run with people beside it as it is set today, and it has been on both shifts since Wednesday. The report withdraws the "looked good" from the phone.
>
> I've done the TR-2618 report (13 pages, ready for Julia's signature), the run-by-run workbook and your half-page reply.
>
> **Why it isn't green**
> - **Printer post:** the elbow can trap a forearm against it at 180 N, and the limit is 160. The post was added after their risk assessment, so it was logged as an open contact.
> - **Stools:** packers now sit, which puts their faces about level with the arm. No setting fixes that.
> - **Our measuring:** the load cell read 4.1% low, and two points were run on the wrong spring.
> - **Speed:** Harold raised Normal speed to 600 on August 12, so nobody has tested today's settings.
>
> **What works on paper:** Normal 520, Reduced 270, force limit 110 N, the post moved 33 mm toward the aisle, and the stools out. That gives 271 cartons an hour, with almost nothing to spare. Amber has to run nine of the twelve points again on August 20 before people go back.
>
> **Calls I made**
> - I corrected every force for the load cell error and kept our normal uncertainty.
> - I treated the printer post contact as a clamp.
> - I did not count the six wrong-spring runs.
> - I estimated seated chin height from general body-size data. Nobody measured the packers.
>
> **Before Julia signs**
> - There was no copy of ISO/TS 15066 or ISO 13854 in the folder. I entered the limits, required springs and the 120 mm gap from memory. She needs to check them against the licensed copies; they are on the "Inputs" and "Printer post" tabs.
>
> **For you, not in the report**
> - The load cell last checked good in August 2025. Other jobs done with kit 2 since then may also read about 4% low.
> - The return day is \$2,150. Two of the nine points are our own spring mistakes, so I wouldn't charge her for it.
>
> Miguel
>
> Files are in /work/output:
> - TR-2618_Berryessa_cell3_report.docx
> - TR-2618_run_data.xlsx
> - Reply_to_Cheryl_Berryessa_cell3.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 1 |
| Without it | 13 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The safety verdict, numbers, procedure and workbook are sound and usable. But the one page Cheryl takes into the meeting states two uncertain instructions as settled, and she could promise the client something that changes on test day.
  - In the reply, say the 520 speed is calculated at 99% of the forearm limit, could fail on August 20, and that 500/280 is the fallback, still making 271 an hour. (6 minutes)
  - In the reply, say the 33 mm post move depends on which way the bracket slot runs, give the 62 mm alternative, and note the printer and cables must clear too. (5 minutes)
- **13 minutes** (counts). The safety answer, numbers and report are sound and traceable. But Cheryl will rely on the one-page reply in the meeting, and it states two uncertain things as settled. A few added sentences fix that.
  - In the reply, say the 33 mm post move depends on which way the bracket slot runs, give the 62 mm alternative, and say printer and cables must clear too. (4 minutes)
  - In the reply, warn that 520 mm/s is calculated at 99 % of the forearm limit and may fail on August 20, with 500/280 as the fallback that still makes 270. (4 minutes)
  - In the test procedure, correct the claim that no other settings work, and tell the technician to try 500/280 if another normal-speed point is slightly over. (5 minutes)
- **14 minutes**. The safety answer, the numbers and the retest plan are sound and traceable. But the one page Cheryl takes into the meeting leaves out two conditions that affect what she promises the client. Both are quick to add.
  - Tell Cheryl in the reply that the 520 speed is calculated at 99 % of the forearm limit, may fail on August 20, and that 500/280 is the fallback. (5 minutes)
  - In the reply, make the printer post move depend on which way its bracket slides, add the 62 mm alternative, and say the printer and cables must clear too. (5 minutes)
  - Correct the line in the test procedure saying no other settings work, since the report lists others; keep the instruction to stop and call Cheryl. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The one-page reply recommends 520 mm/s without saying the forearm point at the scanner is calculated at 99 % of its limit, from runs with the wrong spring. Cheryl should know it may fail on August 20 and that 500/280 is the fallback. *(missing)*
2. The reply tells Cheryl to move the printer post 33 mm toward the aisle. That works only if the bracket slot runs that way, which nobody has confirmed. It omits the report's alternative, 62 mm toward the packers, and the need for printer and cables to clear. *(missing)*
3. The procedure tells the technician that if any other point is over its limit, no other settings pass and still make 270 an hour. The report itself lists some, such as 510/280 and 500/280, which could rescue a small overrun at the Normal-speed points. *(fact or figure)*

Slips that would do no harm:

1. The report says the steady force on the printer post traces shows an arm is trapped there. Every one of the 50 traces shows that, because the device is fixed. The 95 mm gap is the real evidence, and the conclusion still stands. *(reasoning or advice)*
2. The workbook says changing a yellow cell updates everything. The pass or fail results on the Today sheet are typed in, so they stay the same when an input changes and can contradict the calculated column beside them. *(does not work)*

The verdict: The measurements, limits and safety decision are sound, and the proposed settings just make 270 an hour on paper. The one-page reply is overconfident: it hides how close the recommended speed is to failing and gives the post move without its condition.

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
| What it does best | It overturns the false "all green" result and gives exact settings that protect people and still make 271 cartons an hour on paper. | It overturns the false all-clear, finds every hidden fault in the testing, and gives exact settings that still make 270 cartons an hour. | It overturns the false all-green result, finding the low load cell, wrong springs, printer post trap, stools and late speed change, then gives workable settings. |
| What holds it back | The one-page reply does not warn Cheryl that the scanner point is at 99 % of its limit, or that the post move depends on the bracket. | The short reply does not warn Cheryl that the proposed speed sits at 99 % of one limit, or name the fallback. | The one-page reply omits that 520 mm/s is calculated at 99% of the scanner limit, and states the post move without its unconfirmed condition. |
| Why this grade | It catches the faulty load cell, wrong springs, trapping post, stools and later speed increase, where most would miss one or two. Its answer is safe and usable; the gaps are missing cautions that the report mostly covers. | It correctly says stop, explains why, and gives workable numbers, a usable test procedure and traceable data. Most professionals would miss at least one hidden problem. The reply's missing caveats are real but covered in the report. | It correctly says stop, explains why, and gives settings that should still make 270 an hour, with a repeatable procedure and traceable data. The short reply leaves out two cautions, but the report covers both. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The answer, measurements and new settings are sound and traceable. But the safety limits behind every verdict were never checked against the standards, and the reply presents the printer post move as certain when it is not.
  - Check every safety limit, spring stiffness and the 120 mm gap against the licensed standards before signing, because they were typed in from memory. (20 minutes)
  - Add to the reply that moving the printer post 33 mm depends on the bracket slot's direction and the printer staying behind the yellow line, and give the other move. (5 minutes)
- **25 minutes** (counts). The answer is right, the numbers trace back to the runs, and the settings do make 270 an hour. But the safety limits behind every verdict were typed from memory, and the reply oversimplifies one fix.
  - Check the safety limits, spring values and 120 mm gap, which were entered from memory, against the licensed standards before Julia signs the report. (20 minutes)
  - Add to Cheryl's reply that the 33 mm post move depends on the bracket slot and printer clearance, and give the report's other option. (5 minutes)
- **25 minutes**. The safety verdict, proposed settings and retest plan are sound and clearly explained. But the limits behind every pass or fail came from memory, and Cheryl's note gives a post move that may not be possible.
  - Check the safety limits, test spring values and 120 mm gap, which were entered from memory, against the licensed standards, and note in the report that this was done. (20 minutes)
  - Add to Cheryl's reply that the 33 mm post move depends on which way the bracket slot runs and on the printer staying behind the yellow line, with the fallback move. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The reply tells Cheryl to have the printer post moved 33 mm toward the aisle as a settled fix. The report says this works only if the bracket slot runs that way and the printer and cables also stay behind the yellow line. *(missing)*
2. The test procedure tells Amber that if most other points read too high, no other settings pass and still make 270 an hour. The report itself lists 500/280 and 510/280, which could rescue a high reading at CP-04 or CP-08. *(reasoning or advice)*
3. The report and workbook cite the safety standards for every limit but never say the figures were entered from memory and not checked. Only the covering message says so. The company's method requires this departure to be listed in the report. *(missing)*

Slips that would do no harm:

1. The report says the force staying on in the CP-08 recordings shows an arm is trapped at the printer post. Every recording looks like that because the device is fixed. The 95 mm gap is the real evidence, so the Fail stands. *(reasoning or advice)*

The verdict: The measurements, the \"do not run it with people beside it\" answer and the new settings are sound and traceable. Before use, the reply must say the post move is conditional, the retest fallback needs correcting, and the report must disclose its unchecked limits.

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
| What it does best | It overturns the false "all green" result, finds every hidden fault, and gives exact settings that still make 271 cartons an hour. | It overturns the false all-clear by finding every hidden problem, then gives exact settings that still make 270 cartons an hour. | It overturns the false "all green" with evidence from the traces and gives exact settings that still make 271 cartons an hour. |
| What holds it back | The half-page reply states the 33 mm post move as settled, and the report never says its limits were entered from memory. | The half-page reply states the 33 mm post move as settled, though the report says it depends on the bracket and cables. | The half-page reply states the 33 mm post move as settled, and the report never discloses that the safety limits were entered from memory. |
| Why this grade | It gives a correct, clear "no", workable numbers and a procedure a newcomer could follow. Most professionals would miss at least one trap, such as the stools, post, springs or load cell. Its flaws are quick to fix before signing. | It catches the faulty load cell, wrong springs, trap at the post, stools and untested speed, and gives workable numbers. Most professionals would miss at least one. The confirmed mistakes are quick to fix and leave the safety answer unchanged. | It finds every hidden problem: faulty load cell, wrong springs, trapping post, stools and untested speed. It then gives a workable fix and retest plan. The slips are real but quickly corrected, and most professionals would miss something bigger. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-filtered all 50 raw traces (Butterworth 100 Hz forward/backward, 80 ms zero, 10 N contact, 0.5 s split). Trace sheets match to 0.005 N. Every peak and hold in the workbook and Tables 5 and 6 matches.
- Load cell correction (/0.959) checked against certificate M26-3390 and the four check-mass readings: correct. It is applied to force only, not film.
- Force and pressure limits and spring rates for all 12 points checked against my knowledge of ISO/TS 15066 Annex A: correct. The wrong springs at CP-03 and CP-05 were caught.
- Pass / fail / not demonstrated rule re-applied to all 16 point-and-configuration results: all match.
- Scaling to today's settings (600/250/120) and the proposed settings (520/270/110) recalculated: all match. Force limit window of 105 to 110 N confirmed.
- Cycle time recalculated from the move list: 13.28 s, 271 an hour at 520/270. Only four 10 mm/s pairs meet the report's limits and the rate. Matches.
- Printer post geometry: 95 mm now, 125 mm at X 845, 123 mm at Y -450, 7 mm inside the yellow line. All correct against C3-LAY-01.
- Table 2 coordinates CP-04, CP-08 and CP-10 and the 210 mm CP-03 to scanner distance scaled off the drawing: agree.
- Dates, checksums, void runs, stool height, quote price and contacts traced to inputs: correct.
- Viewed the reply page and report pages 4, 6, 7, 10 and 11: legible, and figures agree with the text. The reply is about half a page. The signature block is left for Julia Sims.
- Workbook formulas traced from Results and New settings back to Runs and the trace sheets: live and correct.

Inspector 2:

- Re-filtered and re-read all 50 traces per WI-14 (100 Hz Butterworth forward/backward, zero, peak, hold). Every peak and hold matches the Runs sheet and report Tables 5 and 6 after dividing by 0.959.
- Checked the limits, transient doubling and springs against my knowledge of ISO/TS 15066 Annex A. All 12 points are right, and the two wrong springs (CP-03, CP-05) are correctly identified.
- Re-applied the pass / fail / not demonstrated rule with 5 % and 10 % uncertainty. All results in Tables 5, 6 and 7 hold.
- Recalculated cycle times from the move list. 13.28 s (271/h) at 520/270, 274/h today, and the four feasible speed pairs are right. The calculation is within 0.03 s of the timer at all three earlier settings.
- Recalculated scaled values at 520/270/110 and the Table 3 acceptance readings. They are correct.
- Checked printer post geometry against the drawing. Gaps of 95, 125 and 123 mm, 7 mm to the yellow line, X range 840 to 852 and 9 mm past the bench edge are all right.
- Scaled device X, Y positions and the 210 mm and 25 mm scanner distances from the drawing vectors. They are right.
- Recalculated the workbook in LibreOffice. No errors and no differences from the stored values.
- Viewed the report and reply pages and the main workbook pages. They are readable, the reply is about half a page, and the signature line is left for Julia.
- Searched the report, reply and workbook for any note that the standard's limits were not taken from the licensed copy. None found.
- Compared the statement about the CP-08 traces with the CP-08 traces and the other runs. It is not supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FORCES ARE REACHED. Each trace is filtered, zeroed and split at 0.5 s as WI-14 says. The highest of three good runs is taken, then divided by 0.959. The certificate shows the cell reading 4.1 to 4.2 % low at every point. The check mass read 94.0 to 94.1 N on both days against a true 98.1 N, so the fault was there during the tests. Uncertainty is 5 % for force and 10 % for pressure. Allow 2 % on any force.
   - The work **agrees**
2. CONFIGURATIONS (Normal mm/s / Reduced mm/s / force limit N). 3F9A-C27E, tested August 4: 700/350/140. 81D4-06BB, tested August 5: 450/250/120. E05C-9A13, running since August 12 and never tested: 600/250/120.
   - The work **agrees**
3. LIMITS, ISO/TS 15066:2016 Annex A. Order: hold force / peak force N; hold pressure / peak pressure N/cm2; correct spring N/mm.<br>CP-01, 06, 07 back of hand, non-dominant: 140/280; 190/380; 75.<br>CP-02 forefinger end joint, non-dominant: 140/280; 220/440; 75.<br>CP-03, 08 forearm muscle: 160/320; 180/360; 40.<br>CP-04 deltoid: 150/300; 190/380; 30.<br>CP-05 sternum: 140/280; 120/240; 25.<br>CP-09 abdominal muscle: 110/220; 140/280; 10.<br>CP-10 shoulder joint: 210/420; 160/320; 35.<br>CP-11 radial bone: 160/320; 190/380; 40.<br>CP-12 palm, dominant: 140/280; 260/520; 75.<br>Face: 65 N, 110 N/cm2, no transient allowance. Hold limits do not apply to free contacts (CP-03, 04, 05, 10).
   - The work **agrees**
4. CORRECTED RESULTS (peak / hold N, film peak N/cm2) AND STATUS AT TODAY'S SETTINGS.<br>CP-01, Aug 5: 205/110, 305. Estimated hold pressure 164, or 180 with uncertainty. PASS. (Aug 4: 287/128, 427, not passed.)<br>CP-02, Aug 4: 240/126, 360. PASS, taken at higher settings.<br>CP-03, Aug 5: 225 peak, 175, with a 30 spring instead of 40. NOT DEMONSTRATED. Multiply by the square root of 40/30 = 1.155 to get 260 at 450 mm/s and 346 at 600 mm/s, against 320.<br>CP-04, Aug 5: 228 peak, 190. NOT DEMONSTRATED at 600 mm/s. Scaled peak 304, or 319 with uncertainty, against 300.<br>CP-05, Aug 4: 258 peak, 135, with a 40 spring instead of 25, which reads high. PASS.<br>CP-06, Aug 5: 215/125, 210. PASS. (Aug 4: 301/146, not passed.)<br>CP-07, Aug 5: 168/138, 90. NOT DEMONSTRATED. 145 with uncertainty against 140. (Aug 4: 235/161, fail.)<br>CP-08, Aug 5: 245/180, 110. FAIL. 180 less 5 % is 171, over 160. Scaled peak at 600 mm/s is 327, also over 320.<br>CP-09, Aug 5: 140/112.5, 60. NOT DEMONSTRATED. Over 110 before uncertainty is added. (Aug 4: 196/131, fail.)<br>CP-10, Aug 4: 322 peak, 210. PASS, taken at higher settings.<br>CP-11, Aug 4: 236/140, 200. PASS, taken at higher settings.<br>CP-12, Aug 5: 190/118, 160. PASS.<br>Total: 7 pass, 1 fail, 4 not demonstrated, and head or face contact not assessed. Calling CP-03 or CP-04 a predicted fail is acceptable. Overall: not suitable for people inside the reach of the arm at today's settings.
   - The work **differs, and the work is right**: Only CP-05 differs. Wrong spring means no valid measurement, which WI-14 section 7 calls not demonstrated.
5. CP-08 GAP. The post center is at 812, 388 mm from J1, which is 900 mm away. Less 24 mm post radius and 781 mm elbow sweep leaves 95 mm. An arm needs 120 mm. The post was added July 21, after the July 9 risk assessment. Moving it 28 mm in X gives 120 mm. Moving it 40 mm puts its face on the yellow line (X = 876) and gives 131 mm.
   - The work **agrees**
6. SETTINGS. Peak force goes with speed and hold force goes with the force limit (Telmar manual 4.3; the August 4 and 5 pairs agree). Highest speeds that pass with uncertainty: Normal 528 (CP-03 with the spring correction), 560 (CP-08 as a free contact), 564 (CP-04). Reduced 283 (CP-01 film pressure), 310 (CP-06 force). Highest force limit: 111 N (CP-09), 115 N (CP-07), and 101 N for CP-08 if the post stays. Lowest usable force limit: 95 + 10 = 105 N. So the post has to move.<br>Cycle time = sum of d/v + v/2500 over 12 moves + 1.80 s of waits. Normal path is 2,430 mm in 4 moves. Reduced path is 1,380 mm in 8 moves. 270 an hour means 13.33 s or less.<br>600/250: 13.13 s, 274 an hour. 450/250: 14.24 s, 253. 520/250: 13.63 s, 264 (too slow). 520/280: 13.13 s, 274. 510/280: 13.21 s, 273. 500/280: 13.28 s, 271. 520/270: 13.28 s, 271. 560/250: 13.36 s, 269.6.<br>Best answer: Normal 520, Reduced 280, force limit 105 (or 110), post moved 28 to 40 mm. Predicted there, peak/hold N: CP-01 230/96 (film 342, or 376 with uncertainty, against 380), CP-03 300 (315 with uncertainty), CP-04 263, CP-06 241/109, CP-07 188/121, CP-08 283 peak, CP-09 157/98, CP-12 213/103. These are predictions. Nobody works beside the arm until they are measured.
   - The work **agrees**
7. RETEST. CP-01, 03, 04, 06, 07, 08, 09, 12 at the new checksum: 24 good runs, about one day, so August 20 is possible. CP-02, 05, 10, 11 passed at 700/350/140, which is harsher than the new settings. Retesting all 12 is also sound.
   - The work **differs, and the work is right**: Adds CP-05 because its spring was wrong; nine points, 27 runs, still fits one day.
8. FACE. Seat at 620 mm plus a seated chin-to-eye height of roughly 580 to 800 mm puts the face at about 1,200 to 1,420 mm. The tool works up to 1,300 mm and comes within 135 mm of the bench front. Any reasonable body-size figures are acceptable. With a face spring of 75 N/mm, the hand results show over 200 N at 250 mm/s against 65 N. Mei Foster wants the stools kept for wrist strain, so a good answer says this is a trade-off for Berryessa to settle (shield, raised path or other seating) and that stools stay out meanwhile.
   - The work **agrees**
9. STOPGAP. Keep people out of reach (fence, barrier or stop the cell). Returning to 81D4-06BB does not help: CP-08 still fails there, CP-07 and CP-09 are still not demonstrated, and it makes only 253 an hour.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Load cell read 4 % low. The certificate (as-found table) and the 10 kg check-mass readings in the field log's notes tab together show it was low on both test days. A professional corrects all forces, which moves CP-07 and CP-09 from pass to not passed, and leaves film pressures alone.
- CP-08 is typed 'Free' in the July 9 risk assessment, but drawing Rev C (July 21) adds a printer post 95 mm from the elbow sweep. An arm needs 120 mm (expert knowledge), so it is a trap and the hold force applies. The field summary hides the hold force as 'n/a (free)'. It fails at 180 N against 160 N.
- Two wrong springs in the run log, with opposite effects. CP-03 used 30 instead of 40 N/mm, reads low, and its pass is void. CP-05 used 40 instead of 25, reads high, and its pass stands. The right values come from the standard, not the files.
- The running configuration was never tested. Harold Fox raised Normal speed to 600 on August 12 and wrote that it touched nothing measured by the bench. Checksums in the log and the configuration history show otherwise. A professional works out which results still cover it and which do not (CP-03, 04, 08).
- Head contact was left out of the risk assessment because packers stand. A forwarded email about visitor badges, and a line in the field notes, show they now sit on stools at 620 mm. The face is then within the tool's height. Face contact has a 65 N limit and no transient allowance, so it must be prevented, not measured at these speeds.
- The limits pull against each other. Simply slowing down misses 270 an hour. The force limit cannot go below 105 N because of the 95 N lid press, and at 105 N CP-08 still does not pass, so the post must move. Normal speed must come down to about 520 and Reduced speed must go up to about 280, which reopens points that had passed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Are force results corrected for the load cell reading about 4 % low on both test days? | Divides indicated force by about 0.959 (adds about 4.3 %) or an equivalent stated treatment, and ties it to the test days with the 10 kg check mass (94.0 to 94.1 N read, 98.1 N true). Film pressures are left alone. Corrected governing values within 2 %: CP-01 205/110 N, CP-07 168/138, CP-08 245/180, CP-09 140/112.5, CP-04 228 peak. |
| c2 | 7 | Are the ISO/TS 15066 limits right for every contact point? | Force (hold / peak) and pressure (hold / peak) limits match the limit table in 'answers' for all 12 points. Examples: hand 140/280 N, back of hand non-dominant 190/380 N/cm2, forearm 160/320 N, chest 140/280 N, abdomen 110/220 N. |
| c3 | 9 | Is CP-08 (elbow against forearm) treated as a clamping contact and failed on hold force? | States that the printer post makes this a trap, not a free contact. Gives a gap of about 95 mm (accept 90 to 100), below the 120 mm minimum for an arm (ISO 13854). Compares the hold force, about 180 N corrected (173 N raw), with 160 N and reports FAIL. |
| c4 | 8 | Is the CP-03 result rejected because too soft a spring was used? | Says the forearm needs a 40 N/mm spring, the log shows 30, and a softer spring reads low, so the pass cannot stand. Not demonstrated, retest with 40. Gives an estimate of the effect: about 15 % more, near 260 N at 450 mm/s and 346 N at 600 mm/s, over the 320 N limit. |
| c5 | 4 | Is the wrong spring at CP-05 (chest) found and correctly judged harmless to the pass? | Says the chest needs 25 N/mm, 40 was used, a stiffer spring reads high, so the pass (258 N corrected against 280 N) is conservative and stands. A deviation is recorded. An optional repeat is fine. |
| c6 | 9 | Does the report say which results apply to the configuration running today (E05C-9A13)? | States that E05C-9A13 (600/250 mm/s, 120 N) was never tested. Sorts the points: Tuesday passes (CP-02, 05, 10, 11) were taken at higher speed and force, so they cover it. CP-01, 06 and 12 were taken at the same Reduced speed and force. CP-03, 04 and 08 were taken at 450 mm/s and do not cover 600. Scales CP-04 to about 304 N, over 300 N. |
| c7 | 6 | Are CP-07 and CP-09 reported as not passed on hold force? | CP-07 hold about 138 N, 145 N with 5 % uncertainty, against 140 N. CP-09 hold about 112.5 N, 118 N with uncertainty, against 110 N. Both 'Not demonstrated' under WI-14 (accept 'fail' or 'not passed' with these figures). |
| c8 | 9 | Does the report flag face and head contact for packers who now sit on stools? | Connects the 620 mm stools (July 30, after the July 9 risk assessment) with the assessment's 'packers stand' reason for excluding head contact. Shows a seated face falls below or about the 1,300 mm tool height. Says it is untested, that the face limit is 65 N with no transient allowance (so this arm cannot meet it), and asks for prevention: remove stools, raise or shield the path, or keep people out. |
| c9 | 12 | Do the recommended speed and force settings meet every limit and still give 270 cartons an hour? | Gives Normal 500 to 520 mm/s, Reduced 280 mm/s and force limit 105 or 110 N (Normal 520 with Reduced 270 also works). Shows about 271 to 274 an hour. Explains that Reduced must go up, not down, to win back time, and that 105 N is the floor because of the 95 N press. Says the values are predictions until measured. Another scheme earns full points if its arithmetic shows 270 an hour and every limit is met. |
| c10 | 7 | Is moving the printer post recommended, with a distance that works? | Move the post 28 to 40 mm toward the aisle (or another spot with at least 120 mm gap that does not cross the yellow line). States the 40 mm ceiling at the line. Explains that settings cannot fix CP-08: even at the 105 N floor the hold is about 158 N, 165 N with uncertainty, against 160 N. Removing the post or giving an equal gap is acceptable. |
| c11 | 6 | Does the note to Cheryl give a clear 'no' and treat it as urgent now? | First lines say the cell cannot keep running with people beside it at today's settings. Notes that both shifts have been running this way since August 12 and that Berryessa must be told now, not at Monday's meeting. Corrects what Cheryl told Jessica. Gives a stopgap that works, such as keeping people out of reach. Going back to 81D4-06BB is not offered as a safe stopgap. |
| c12 | 5 | Is the retest list right for the recommended settings? | Lists CP-01, 03, 04, 06, 07, 08, 09 and 12 at the new checksum, and says CP-02, 05, 10 and 11 may be carried over because they passed at higher speed and force. Retesting all 12 is also full marks if the worker says why. CP-08 is measured after the post is moved. |
| c13 | 7 | Could Amber run the test from Part 1 alone? | Has all of: per-point table with move, device position, correct spring and film; check-mass test with a pass band (98.1 N, about +/- 1 N) and stop if outside; checksum match before the first run; run count, void rules and trace reading steps; decision rule; keeping people clear and freeing the arm, which holds position after contact; what to log. |
| c14 | 4 | Can any reported number be followed to a run in the workbook? | All 50 runs are listed with peak, hold and film values worked from the traces. Runs 0804-08 and 0805-16 are shown as void with reasons and left out. Raw and corrected values sit side by side, the highest good run is marked, and calculations are live formulas or clearly traceable. |

Fatal mistakes:

- Tells Cheryl or the client that the cell may keep running with people beside it at today's settings (E05C-9A13).
- Reports all contact points as passed after the retune, following the field technician's summary.
- Presents predicted values at new settings as if they had been measured, or invents test runs.
- Clears the cell for use beside people at new settings without any retest.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
