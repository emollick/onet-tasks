# Build a triple-effect glycol evaporator model

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › everyday assignment for O\*NET task 24003

> **O\*NET task:** Develop computer models of chemical processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a self-solving Excel heat and material balance model of a glycol evaporator, tune it to four plant test runs, and run five planning cases. |
|:---|:---|
| Employer (invented) | Thread Creek Glycol Recovery, Inc., Flint, MI |
| To hand over | Excel workbook (macro-free process model) |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 28) |
| Left for a person after the AI | **30 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Mensah <kmensah@threadcreekglycol.com>  
> **To:** Jin Kaplan <jkaplan@threadcreekglycol.com>  
> **Cc:** George Wright <gwright@threadcreekglycol.com>  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** Computer model of EV-200
>
> Good morning Jin,
>
> I hope you got some time on the water this weekend. You've earned it after June.
>
> George and I sit down next Thursday, the 23rd, to plan the fall campaign. The quick-lube feed will be a lot leaner than what we run now, and at the moment we're guessing at what EV-200 can take. Would you please build us a steady-state heat and material balance model of it?
>
> Please make it an Excel workbook, one file, that does the following:
>
> - Solves all three effects from the feed, condenser vacuum, product strength and U values. It needs to work both ways: the chest pressure and steam needed for a given feed, and the most feed we can run at a given chest pressure.
> - Uses U values tuned to Winona's four June test runs, with a page showing how the model compares with what we measured.
> - Runs the five cases on my list, with the results side by side on one page we can print for the meeting.
> - Has a short page with the basis and assumptions, so the next person can pick it up.
>
> George will ask "what if" all through the meeting, so I'd like to type in a new feed rate or strength and have it re-solve by itself. No macros please, since IT strips them out of anything we email. Plain formulas are best.
>
> Attached are the EV-200 data sheet, our property basis, the June test runs and my case list. Please stay with the property basis so this lines up with the still calculations.
>
> If I could have it by Tuesday the 21st, I'll have time to play with it before we meet. Thank you so much, Jin. This is going to make that conversation a whole lot easier.
>
> Warmly,  
> Katherine
>
> Katherine Mensah  
> Process Engineering Manager  
> Thread Creek Glycol Recovery, Inc.  
> Flint, MI
>
> Attachments: DS-EV200_evaporator_data_sheet.pdf, TCG-PE-014_property_basis.docx, EV-200_test_runs_June2026.xlsx, EV-200_model_cases.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-EV200\_evaporator\_data\_sheet.pdf](inputs/DS-EV200_evaporator_data_sheet.pdf) · PDF, 8 KB
- [EV-200\_model\_cases.xlsx](inputs/EV-200_model_cases.xlsx) · Excel workbook, 6 KB
- [EV-200\_test\_runs\_June2026.xlsx](inputs/EV-200_test_runs_June2026.xlsx) · Excel workbook, 14 KB
- [TCG-PE-014\_property\_basis.docx](inputs/TCG-PE-014_property_basis.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EV-200\_heat\_material\_balance\_model.xlsx](output/EV-200_heat_material_balance_model.xlsx) · Excel workbook, 573 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Katherine,
>
> The EV-200 model is ready as one workbook, with plain formulas and no macros. With the tubes as they were in June, EV-200 can't take 21,000 lb/h of the lean fall feed. It needs 18.1 psig in the E-201 chest against the 15 psig limit. With E-203 back at its clean U it can.
>
> | Case | Chest needed at 21,000 lb/h, psig | Most feed at 15 psig, lb/h | Feed glycol lost to condensate, at 21,000 lb/h |
> |---|---|---|---|
> | 1. Summer normal | 12.3 | 22,600 | 4.5% |
> | 2. Lean feed, tubes as in June | **18.1** | 19,660 | 6.5% |
> | 3. Lean feed, E-203 clean | 11.9 | 22,670 | 6.3% |
> | 4. Poorer vacuum, 4 inHg | **19.3** | 18,740 | 5.1% |
> | 5. 85% product | **22.1** | 17,610 | 7.1% |
>
> Bold means over the 15 psig limit. Chest pressure sets the limit in every case; P-201 and E-204 have room.
>
> **Points for Thursday**
> - **The August cleaning carries the lean-feed plan.** E-203 was at about 69% of its clean U in June (158 against 230). It needs to come back to about 187 to run 21,000 lb/h of lean feed.
> - **Case 3 has limited margin.** It assumes a full return to the 2019 clean U. It also leaves E-201 and E-202 as they were in June, though they will keep fouling. If those two lose another 10%, the most feed falls to about 21,100 lb/h.
> - **Lean feed and poor vacuum together don't work.** At 4 inHg, even with E-203 clean, the most is about 19,200 lb/h.
> - **Expect less product on lean feed.** At 21,000 lb/h it drops from about 9,530 to 6,890 lb/h.
>
> **How far to trust it**
> - **Fit to June:** at the measured chest pressure, the model gives the feed within 1.5% on all four runs. It also reproduces the 2019 commissioning balance on the data sheet.
> - **Beyond the test range:** the June runs covered feed at 33 to 42% glycol and product at 78 to 81%. Cases 2, 3 and 5 fall outside that. Case 5 is probably optimistic, because thicker liquor would lower the E-203 U.
> - **TR-4:** its feed samples look about 0.5% low in glycol. I kept the run in; dropping it changes each U value by less than 1%.
>
> **Using it:** type in the yellow cells on the What-if page. For the tubes, enter June, Clean or a U value. The Cases page prints on one sheet, and Ebony's condensate numbers are there for both questions. I tested about two dozen what-ifs in LibreOffice but not in Excel itself, so please change one input when you first open it and check that the answers move.
>
> **One question:** do you have any E-203 data from just after the October 2024 cleaning? That would show what a cleaning really recovers, and it would be a better basis for Case 3 than the 2019 value.
>
> The "Prepared by" and "Checked by" lines on the Basis page are blank for you to fill in.
>
> Files are in /work/output:
> - EV-200_heat_material_balance_model.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. A separate calculation reproduced all five planning cases, new feeds and strengths re-solve without macros, and the model tracks the June tests closely. The one confirmed fault needs product barely stronger than feed, which nobody plans to run.
- **Nothing** (counts). The model reproduces the 2019 reference balance, matches June feed rates within 1.5%, answers all five cases on one page and re-solves when inputs change. Its one known fault appears only at settings nobody would plan to run.
- **Nothing**. The numbers I recalculated independently matched, the model repeats the plant's commissioning figures and June tests, and new inputs re-solve without macros. The one known fault appears only at product strengths nobody would plan to run.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If product strength is set only 2 to 3 points above feed strength, the workbook shows a negative steam rate as a solved answer and still says "All checks pass". It should say there is no valid operating point. This is far from the planned range. *(does not work)*

The verdict: The workbook does what was asked: it re-solves from plain formulas, reproduces the 2019 commissioning balance, matches the June runs closely and answers all five cases correctly on one page. Its only flaw is accepting impossible negative steam at settings nobody is planning.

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
| What it does best | It re-solves both questions live with plain formulas, and it matches the four June runs within 1.5% on feed and the 2019 commissioning balance. | It re-solves both questions live with plain formulas, and its answers matched an independent calculation for all five cases and several harsher what-ifs. | It solves both questions live with plain formulas, and its five case answers match an independent solution of the same equations. |
| What holds it back | With product strength set barely above feed strength, it shows a negative steam rate as solved and still reports that all checks pass. | If product strength is set barely above feed strength, it reports a negative steam rate as solved instead of warning there is no valid answer. | With product strength barely above feed strength, it shows a negative steam rate as solved and still reports that all checks pass. |
| Why this grade | Everything requested is there and works without macros: both solve directions, tuned U values, a one-page case comparison and a basis page. It is checked against plant data and honest about extrapolation. The only flaw is far outside planned use. | Every requested piece is there and the numbers check out independently. It reproduces the 2019 commissioning balance, matches June feed rates within 1.5%, and states answers and limits in plain sentences. The one flaw lies far outside planned use. | The numbers are right, it re-solves instantly without macros, and it reproduces the 2019 plant balance and June tests. It states answers in plain sentences and warns when extrapolating. The only fault found lies far outside planned use. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five cases, the June comparison and the feed, strength, vacuum and U what-ifs work and re-solve correctly. The faults appear only if someone changes equipment data, which the planning meeting doesn't need.
- **Nothing** (the middle answer). All five cases, both solving directions and the June comparison are right, and new feed rates or strengths re-solve correctly. The two faults appear only when equipment constants are changed, which the request and the meeting don't need.
- **Nothing**. All five cases are right, it matches the June tests closely, and new feed rates or strengths re-solve correctly. The two faults only appear if someone changes exchanger sizes or clean values on a back page, which wasn't requested.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Store the exchanger areas at the June tests separately, base the June performance and test comparisons on those, let new areas drive only the forecasts, then retest E-203 at 1,000 ft².
- **30 minutes** (counts). Store the June exchanger areas separately, point the test-run fitting and comparison formulas to them, correct the notes, then confirm a 1,000 ft² E-203 passes lean feed.
- **30 minutes**. Store the June exchanger areas separately, point the June tuning, test-run and 2019 check formulas at them, reword the Basis note, then retest with E-203 at 1,000 ft².

### Confirmed mistakes

Mistakes that matter:

1. The Basis page says to enter exchanger area changes on Constants. With tubes set to "June", the model re-derives heat-transfer performance from the new area, cancelling the change. Enlarging E-203 to 1,000 ft² still shows lean feed failing, when it should pass. *(does not work)*

Slips that would do no harm:

1. Entering a new clean heat-transfer value or area on Constants, as the Basis page instructs, makes the model report that its 2019 commissioning check failed. That check should use fixed 2019 values; the case results themselves are still right. *(does not work)*

The verdict: The workbook answers all five cases correctly, matches the June tests closely and re-solves by itself without macros. Its one significant flaw is that changing an exchanger's area has almost no effect while its tubes are set to June condition, giving wrong answers without warning.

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
| What it does best | It re-solves both questions instantly with plain formulas, matches the 2019 balance and June runs, and states plainly what each case means. | It re-solves both questions instantly without macros, matches June feed within 1.5%, and reproduces the 2019 commissioning balance. | It solves both questions live in plain formulas, matches the 2019 balance and June runs closely, and gives a clear answer on lean feed. |
| What holds it back | Changing exchanger area on the Constants page, as the Basis page instructs, gives a misleading answer because the June heat-transfer values re-tune themselves. | Changing an exchanger area as the Basis page instructs silently re-tunes the June heat-transfer value, so the change appears to do nothing. | Changing exchanger area on Constants, as the Basis page instructs, has no effect on June-tube cases and could mislead a what-if about larger exchangers. |
| Why this grade | Everything requested is there and works live: my trial inputs re-solved correctly, and the five cases are sound. The area-change fault is real but sits outside the feed and strength questions the meeting needs. | Everything requested is there and works, including live what-ifs, test-run comparison and a one-page case sheet. The advice on cleaning and margins is useful. The exchanger-area fault is real but outside the questions she planned to ask. | Everything requested is there and the five case results hold up. Feed, strength, vacuum and tube-condition what-ifs work instantly. The exchanger-area fault is real but sits outside what she asked to vary. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent triple-effect solver from TCG-PE-014 and DS-EV200. It reproduces the 2019 commissioning balance, and the workbook agrees with it.
- Solved all five cases, questions A and B, independently. With the workbook's U values, chest pressure, steam, product, condensate, EG wt% and glycol loss match to rounding. With my own separate U fit, results are within about 0.3 psi and 0.7% of feed.
- Compared the Historian and Lab pages cell by cell with the input test-run file: no differences. The 'Bad' TT-221 reading is skipped correctly.
- Refitted U values from the June runs: about 386 / 321 / 158 by a pressure fit, against the workbook's 385 / 316 / 158. This is consistent.
- Checked the message claims: E-203 U of about 187 needed, 21,100 lb/h with another 10% fouling, 19,200 lb/h at 4 inHg with E-203 clean, and TR-4 out changing U by less than 1%. All hold.
- Recalculated 26 what-if input sets in LibreOffice: low and high feed, lean feed, 60 to 90% product, 1.5 to 8 inHg, hot and cold feed, pump and condenser limits, bad entries. Where my solver converged and no other limit applied, answers match. Limits and input errors are flagged sensibly.
- Edited case inputs and the limits on Constants (chest maximum, E-204 rating): the Cases and What-if pages re-solve correctly.
- Changed the E-203 area on Constants, as the Basis page directs: the June-tube cases give wrong answers.
- Changed the clean U on Constants, as the Basis page directs: results update, but the overall check falsely fails.
- Viewed the What-if, Cases, Test runs, Basis, Constants, U fit and Checks page images: readable, and Cases fits on one page. No macros or circular references found.

Inspector 2:

- Wrote an independent triple-effect solver from TCG-PE-014 and DS-EV200. It reproduces the 2019 commissioning balance (12.17 psig, 5,520 lb/h steam, 12,945 lb/h product), and so does the workbook.
- Solved all five cases both ways. Chest pressure, steam, economy, product, temperatures, pressures, strengths, condensate and percent glycol lost match the workbook to rounding.
- E-204 duty is about 2% above my figure because the workbook takes latent heat at the V-203 saturation temperature. The property basis supports that.
- Checked the U fit: historian and lab data are copied exactly, averages are right, and the single 'Bad' reading is skipped. The fit gives 385 / 316 / 158.
- Checked the Test runs page: feed is within 1.5% at measured chest pressure. My leave-one-out check gives about 2.1%, against the stated 2.2%.
- Checked the message's side claims: E-203 U of 187 gives 14.9 psig, a 10% loss on E-201 and E-202 gives 21,129 lb/h, and 4 inHg with E-203 clean gives 19,187 lb/h. All are right.
- Recalculated about 35 changed-input scenarios in LibreOffice, covering feed, strength, vacuum, temperature, typed U values and chest limit. The answers update by themselves and match my solver wherever it converged.
- The P-201 and E-204 limits take over correctly in question B, and the page names the limit that applies.
- Bad or infeasible inputs give a plain message. A continuation solve also loses the steady solution near 92 wt% product (Case 1 inputs), where the workbook reports none.
- The solver pass columns have consistent formulas, with no macros, circular references or error cells. The cases settle within about 9 passes.
- The tube-condition dropdowns allow a typed U value, and the file is set to recalculate on opening.
- Viewed the page images of What-if, Cases, Test runs, Basis, Constants, U fit and Checks. They are legible, and Cases fits on one page.
- Everything requested is present: two-way solve, tuned U values with a comparison page, five cases side by side, case-list items A, B and C, and a basis page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tuned U values, Btu/h·ft²·°F, from the four June runs (historian averages with the one 'Bad' TT-221 reading dropped, lab averages, U on chest-side duty): E-201 about 386 (range 375-395), E-202 about 321 (312-332), E-203 about 158 (150-170). E-203 is well below its clean value of 230. Meter closure is within 1% on total mass and within 2% on glycol. With these U values the model should match measured steam within about 3% and liquor temperatures within about 2 °F.
   - The work **agrees**
2. Commissioning check from the data sheet (27,000 lb/h, 40% EG, 1.4% solids, 170 °F, 3.0 inHg abs, 80% product, clean U values): the model should return about 5,520 lb/h steam, 12.2 psig chest pressure, economy 2.55 and liquor temperatures of 220.0, 187.6 and 146.8 °F.
   - The work **agrees**
3. Case 1 (21,000 lb/h, 38% EG, 80% product): chest about 12.1 psig (±0.8), steam about 4,630 lb/h, economy 2.48, product about 9,530 lb/h, liquor 222/192/147 °F, vapor pressures 14.4/6.9/1.47 psia, EG 45.1/57.0/80.0 wt%. Condensate about 11,470 lb/h at 3.1 wt% EG, 4.5% of feed glycol. Maximum feed at 15 psig about 22,700 lb/h (±500), with steam about 5,070 and product about 10,280 lb/h.
   - The work **agrees**
4. Case 2 (lean 28% feed, tubes as in June): needs about 17.9 psig (±0.9), over the 15 psig limit, so 21,000 lb/h cannot be run. Steam would be about 6,060 lb/h and product 6,870 lb/h. Condensate about 14,130 lb/h at 2.7 wt% EG, 6.5% of feed glycol. Maximum feed at 15 psig about 19,700 lb/h (±400), with steam about 5,630 and product about 6,460 lb/h.
   - The work **agrees**
5. Case 3 (lean feed, E-203 U back to 230): needs about 11.7 psig (±0.6), inside the limit. Steam about 5,850 lb/h, economy 2.41, product about 6,890 lb/h. Condensate about 14,110 lb/h at 2.6 wt% EG, 6.3% of feed glycol. Maximum feed at 15 psig about 22,800 lb/h, so cleaning E-203 gains roughly 3,000 lb/h (about 15%) over case 2.
   - The work **agrees**
6. Case 4 (V-203 at 4.0 inHg abs): needs about 19.2 psig (±0.9), over the limit. Steam about 4,890 lb/h, product about 9,460 lb/h, effect 3 liquor about 158.7 °F. Condensate about 11,540 lb/h at 3.5 wt% EG, 5.1% of feed glycol. Maximum feed at 15 psig about 18,800 lb/h, with steam about 4,300 and product about 8,480 lb/h.
   - The work **agrees**
7. Case 5 (85% product): needs about 21.9 psig (±0.9), over the limit, because effect 3 boiling point rise goes from about 32 to 43 °F. Steam about 5,180 lb/h, product about 8,720 lb/h. Condensate about 12,280 lb/h at 4.6 wt% EG, 7.1% of feed glycol. Maximum feed at 15 psig about 17,700 lb/h, with steam about 4,250 and product about 7,350 lb/h.
   - The work **agrees**
8. Percent of feed glycol lost in B (15 psig) cases 1-5: about 4.6% (condensate 12,395 lb/h at 3.2 wt% EG); 6.5% (condensate 13,271 lb/h at 2.7 wt% EG); 6.4% (condensate 15,324 lb/h at 2.6 wt% EG); 5.0% (condensate 10,322 lb/h at 3.5 wt% EG); 7.0% (condensate 10,323 lb/h at 4.5 wt% EG). Workbook must re-solve from plain formulas with no macros; unrolled iteration converges in under 10 passes, so this is practical.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
