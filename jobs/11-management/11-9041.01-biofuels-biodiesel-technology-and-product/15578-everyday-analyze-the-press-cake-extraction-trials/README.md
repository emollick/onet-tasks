# Analyze the press cake extraction trials

[All jobs](../../../README.md) › [Management](../../README.md) › [Biofuels/Biodiesel Technology and Product Development Managers](../README.md) › everyday assignment for O\*NET task 15578

> **O\*NET task:** Analyze data from biofuels studies, such as fluid dynamics, water treatments, or solvent extraction and recovery processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn eleven pilot runs of hexane oil extraction into a workbook of material balances, factor effects and a chosen operating condition for a longer confirmation run. |
|:---|:---|
| Employer (invented) | Rhea Creek Growers Cooperative, Ione, OR |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Lopez <rlopez@rheacreekgrowers.com>  
> **To:** Brittany Baker <bbaker@rheacreekgrowers.com>  
> **Cc:** Alexander Esposito <aesposito@rheacreekgrowers.com>  
> **Date:** Thursday, July 9, 2026, 8:12 AM  
> **Subject:** XP-26-03 press cake extraction: data analysis
>
> Brittany,
>
> The pilot extraction campaign is complete and Thuy has released the last of the laboratory results. Please analyze the data according to our protocol and send me the finished analysis workbook (.xlsx) by the end of Wednesday, July 15.
>
> The workbook should contain:
>
> 1. The reduced data for every run: operating conditions, material balances, residual oil, oil recovery, solvent loss and the other quantities listed in Section 5 of the protocol, with the acceptance check for each run.
> 2. The factor effects for residual oil, phosphorus and solvent loss, with their significance.
> 3. The comparison of each condition with the limits in Section 7, and the condition you select for the August confirmation run.
> 4. For that run, 120 hours at 100 kg/h of cake, the expected crude oil and meal in kilograms and the make-up hexane in gallons. Kayla will order the hexane from your figure.
>
> Please make the first sheet a summary that prints on one page and includes whatever chart or charts best show the result. Alexander and I will work from that page on Thursday the 16th when we settle the set points. Kindly keep the calculations as live formulas so that he can trace any figure back to the run sheets and laboratory results.
>
> The protocol, run sheets, historian export and laboratory results are attached.
>
> Thank you for your careful work on this study.
>
> Sincerely,
>
> Rosemary Lopez  
> Director of Processing and Energy  
> Rhea Creek Growers Cooperative  
> Ione, Oregon
>
> Attachments:  
> XP-26-03_study_protocol.docx  
> XP-26-03_run_sheets.pdf  
> XP-26-03_historian_5min.csv  
> XP-26-03_lab_results.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [XP-26-03\_historian\_5min.csv](inputs/XP-26-03_historian_5min.csv) · CSV table, 111 KB
- [XP-26-03\_lab\_results.xlsx](inputs/XP-26-03_lab_results.xlsx) · Excel workbook, 16 KB
- [XP-26-03\_run\_sheets.pdf](inputs/XP-26-03_run_sheets.pdf) · PDF, 27 KB
- [XP-26-03\_study\_protocol.docx](inputs/XP-26-03_study_protocol.docx) · Word document, 118 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [XP-26-03\_analysis\_workbook.xlsx](output/XP-26-03_analysis_workbook.xlsx) · Excel workbook, 159 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosemary,
>
> The XP-26-03 analysis workbook is finished. **I select the center point for the August confirmation run: solvent ratio 1.1 kg/kg, bed temperature 55 °C, retention 45 min.** At 100 kg/h of cake that is 110 kg/h of solvent.
>
> All 11 completed runs pass the acceptance check. Run 7 was aborted, and Run 7R takes its place.
>
> | Center point, mean of 3 runs | Result | Limit |
> |---|---|---|
> | Residual oil, moisture- and solvent-free | 0.92 wt% | 1.00 |
> | Phosphorus in crude oil | 290 mg/kg | 350 |
> | Solvent loss | 2.95 gal/ton | 3.40 |
>
> Oil recovery at this condition is 93.0%. Only one other condition meets all three limits: 1.3 kg/kg, 60 °C, 30 min (Run 5). It circulates 15% more solvent per kg of oil recovered, so the protocol rule picks the center point.
>
> **Expected for 120 hours at 100 kg/h**
> - **Crude oil:** 1,215 kg
> - **Meal:** 11,032 kg
> - **Make-up hexane for Kayla to order:** 39 gallons
>
> **Factor effects, significant at 95%**
> - **Residual oil** falls with more solvent, a hotter bed and longer retention.
> - **Phosphorus** rises with temperature and retention.
> - **Solvent loss** rises with solvent ratio and retention, but not with temperature.
> - **Temperature and retention interact** for both residual oil and phosphorus.
>
> **For Thursday's discussion**
> - **Residual oil has the least room.** The three center runs gave 0.90 to 0.94 wt%, but the 95% range for a single repeat run reaches 1.04. The August run could come in slightly over the limit.
> - **Run 7R (0.9 kg/kg, 50 °C, 60 min) can look like a pass.** The laboratory sheet shows 0.96% oil as-is. On the moisture- and solvent-free basis the protocol requires, it is 1.07%, so it does not qualify.
> - **About 95% of the solvent loss is vent plus unaccounted.** Very little leaves in the meal or oil.
>
> **Question for you**
> - Do you want a margin on the hexane order? The 39 gallons is expected steady use with nothing added. If loss ran at the 3.40 limit, the run would use 45 gallons. I also estimate about 1 extra gallon for each start and stop.
>
> The first sheet is the one-page summary with charts. The calculations are live formulas that trace back to the run sheets, laboratory results and historian data, all included in the workbook. My assumptions are on the "Basis & notes" tab.
>
> The workbook is at `output/XP-26-03_analysis_workbook.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures follow the protocol and match the lab, run sheet and instrument records. The chosen condition and hexane order are sound, and the one-page summary is clear. The two faulty notes change no decision at the delivered limits.
- **Nothing** (counts). I recalculated the main results from the run sheets and laboratory data, and they matched. The chosen condition, oil, meal and hexane figures are right. The two known wording slips change no decision.
- **Nothing**. The figures trace back to the run sheets and laboratory results, the choice of condition follows the protocol, and the hexane order figure is right. The two wording faults change no result or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Two notes on the summary page name specific test conditions in fixed text. If someone changes a limit, as the workbook invites, the headline updates but these notes can contradict it. They are correct at the limits as delivered. *(does not work)*
2. The notes say the aborted Run 7 is excluded everywhere. Its operating day and feed hours are in fact used in the side estimate of start-up and shutdown hexane. It is excluded only from the run results and factor effects. *(wording)*

The verdict: The workbook reduces every run correctly, picks the right condition for the August run, and gives sound oil, meal and hexane figures with traceable formulas. Its only faults are two small note-wording problems that change no result.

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
| What it does best | Every figure traces by live formula to the run sheets and lab results, and the traps in the data are handled correctly. | Picks the right test condition through live, traceable formulas, avoids every data trap, and puts the decision on one clear page. | The one-page summary gives the correct set points, order quantity and limit comparisons, all traceable by live formulas to run sheets and lab results. |
| What holds it back | Two summary notes name specific conditions in fixed text, so they could contradict the headline if someone changes a limit. | Some summary notes are fixed text, so they could contradict the results if someone changes a limit. | A couple of summary notes name conditions in fixed text, and the hexane order figure carries no contingency, leaving the buyer to add one. |
| Why this grade | It picks the right condition, gives sound oil, meal and hexane figures, and fits the decision on one clear page. It also shows how firm the result is and warns about start-up hexane, which most would omit. | All four requested items are there and correct, and the one-page summary can settle the set points and hexane order. It also shows how tight the residual oil result is. The confirmed slips do no harm. | It picks the right condition, handles the superseded lab result, hexane top-ups and aborted run correctly, and warns how tight the oil limit is. Most professionals would miss something or present it less usefully. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested item is there, the figures trace to the run sheets and laboratory results, and the chosen condition follows the protocol. The typed-in notes only mislead if someone changes the protocol's fixed limits.
- **Nothing** (counts). The calculations follow the protocol, the source data match, and the chosen condition and hexane figure hold up. The two typed-in notes are correct at the approved limits, so they change nothing for Thursday's decision.
- **Nothing**. Source data match the originals, the calculations follow the protocol, and the chosen condition and hexane quantity are right. The typed-in note wording goes wrong only if someone changes the approved limits, which this meeting does not need.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says results follow when a limit is changed, but two notes on the summary page have condition names and verdicts typed in. With a different residual oil limit they contradict the headline. They are correct at the limits as delivered. *(does not work)*

The verdict: The analysis is sound: the run results, factor effects, chosen operating condition and confirmation-run quantities all check against the source records, on a clear one-page summary. The only flaw is minor: two summary notes would not update if someone changed the limits.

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
| What it does best | It gets every figure right and puts the decision, limits, charts, effects and hexane order on one traceable summary page. | It reaches the right operating condition through fully traceable live formulas and puts the decision, charts and hexane order on one clear page. | It avoids every trap in the data and gives a correct, traceable choice of set points on a one-page summary. |
| What holds it back | Two summary notes have typed-in condition names and verdicts that would go stale if someone changed a limit. | Two summary notes have condition names and verdicts typed in, so they would contradict the headline if someone changed the residual oil limit. | Two summary notes have condition names and verdicts typed in, so they would go stale if a limit were changed. |
| Why this grade | The chosen condition and hexane order are correct and traceable to source records. It avoids the traps in the data, such as a superseded lab result, and warns where the August run could miss a limit. | Everything requested is there and correct, including traps such as superseded lab results, mid-run hexane additions and the dry-basis oil limit. It also warns that the chosen condition could narrowly miss the oil limit in August. | The selected condition, forecasts and hexane order are right and trace back to the source records. It also warns how close residual oil sits to its limit. Most professionals would deliver less checking and a weaker summary page. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 11 completed runs from the run sheets, LIMS export and historian (balances, closures, MSF residual oil, recovery, solvent loss, solvent circulated): all match the workbook. Solvent carried to the DT differs by under 1%, from the disclosed choice of meal solids rather than cake solids.
- Checked the data traps: superseded Run 9 meal oil excluded, 25 kg hexane added back in Runs 4, 8 and 11, Run 7 replaced by 7R, hexane not subtracted twice from meal, Run 5 TT-501 bad readings skipped. All handled correctly.
- Compared the Lab results and Historian tabs cell by cell with the input files, and the Run sheets tab with the PDF: no differences.
- Recalculated the five acceptance checks for each run: all 11 pass, as stated.
- Recalculated the factor effects, pure error (2 df), t tests and curvature for the three responses: values and significance calls match.
- Applied the Section 7 limits: only the center point and Run 5 qualify; the center point circulates less solvent (10.94 against 12.59 kg/kg), so the selection is correct.
- Recalculated the 120 h forecast: 1,215 kg crude oil, 11,032 kg meal, 39.0 gal hexane, and 45.0 gal at the 3.40 limit. All match.
- Recalculated the 95% single-run ranges, the 15% extra solvent figure, the 95% vent share and the start/stop estimate of about 0.9 gal: all supported.
- Traced formulas on the calculation tabs: live, correctly referenced, and limits and constants are held as inputs.
- Rendered the Summary sheet: prints on one page, charts readable and in agreement with the tables and the message.

Inspector 2:

- Independently recomputed all 11 completed runs from the run sheets, Final lab results and the 73 historian points per window. Residual oil, recovery (both ways), closures, solvent loss and its split, and solvent circulated all match. Solvent to the DT differs by under 1% only because I divided by cake solids, not meal solids; the workbook states its basis.
- Traps in the data: fresh hexane (25 kg) is added back in Runs 4, 8 and 11, the superseded Run 9 meal oil pair is excluded, Run 7 is replaced by 7R, hexane is not subtracted twice, and Run 5 Bad Input points are skipped. All handled correctly.
- Acceptance checks: all 11 runs pass all five criteria, as claimed.
- Recomputed all seven effects plus curvature for the three responses with 2-df pure error (t = 4.303). Values and significance flags match.
- Selection: only the center point (10.94 kg/kg oil) and Run 5 (12.59) meet all three limits. The center point is correct under Section 7.
- Confirmation run: 1,215 kg crude, 11,032 kg meal and 39.05 gal hexane reproduced. 95% single-run ranges also reproduced.
- Start/stop hexane estimate (about 0.9 gal) traced to the tank weights and historian cells. The references and arithmetic are right.
- Lab results and Historian tabs compared cell by cell with the input files: no differences. Run sheet transcription gives the same results as the PDF.
- Rendered the workbook: Summary fits one landscape page, charts are legible and match the table, and no error cells were found.
- Changed the residual oil limit and recalculated: selection, forecast and headline update, but two Summary notes do not fully follow.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Valid runs: 11 (Runs 1-6, 8-11 and 7R). Run 7 was aborted at 13:20 and has no balance; 7R replaces it. All 11 pass the protocol's acceptance checks: oil closure 98.2 to 101.1%, solids closure 99.1 to 100.4%, with feed, temperature and ratio inside tolerance.
   - The work **agrees**
2. Residual oil in meal, moisture- and solvent-free = as-is oil / (1 - oven moisture and volatiles), wt%: Run 1 0.93, 2 1.29, 3 0.83, 4 1.58, 5 0.84, 6 0.90, 7R 1.07, 8 0.61, 9 1.12, 10 0.82, 11 0.94. Center mean 0.925. Run 9 uses only the Final rerun pair (0.99, 1.01). Hexane is already in the oven loss and is not deducted again.
   - The work **agrees**
3. Solvent loss = TK-210 start - end + fresh make-up (25.0 kg in Runs 4, 8 and 11), at 5.60 lb/gal, gal per short ton of cake: Run 1 2.92, 2 3.15, 3 2.85, 4 2.38, 5 3.14, 6 2.97, 7R 2.81, 8 3.58, 9 2.44, 10 3.56, 11 2.97. Center mean 2.95. About 95% of the center-point loss is vent plus unaccounted; hexane in meal is about 0.24 kg of 5.0 kg.
   - The work **agrees**
4. Oil recovery by the oil-free dry solids tie runs from 87.9% (Run 4) to 95.3% (Run 8). Center mean 93.0%, against 93.6% from weighed crude oil.
   - The work **agrees**
5. Effects, high minus low, tested at t = 4.303 with 2 df. Residual oil: ratio -0.26, temperature -0.34, retention -0.38, temperature x retention +0.12, all significant; curvature (factorial mean minus center) +0.095, significant. Phosphorus: temperature +112, retention +61, temperature x retention +26 mg/kg significant; ratio +6 not. Solvent loss: ratio +0.74 and retention +0.42 gal/ton significant; temperature +0.03 not. The smallest significant effect is about 0.07 wt%, 18 mg/kg and 0.09 gal/ton.
   - The work **agrees**
6. Only two conditions meet all three limits: Run 5 (1.3 kg/kg, 60 °C, 30 min: 0.84%, 305 mg/kg, 3.14 gal/ton) and the center point (0.925%, 290 mg/kg, 2.95 gal/ton). Run 3 fails phosphorus at 383; Run 8 fails phosphorus at 395 and loss; Run 10 fails loss at 3.56; Runs 2, 4, 7R and 9 fail residual oil.
   - The work **agrees**
7. Selected condition: the center point, 1.1 kg/kg, 55 °C, 45 min, because it circulates about 10.9 kg solvent per kg oil recovered against 12.6 for Run 5.
   - The work **agrees**
8. Confirmation run, 12,000 kg cake (13.23 short tons) at center-point means: about 1,205 kg crude oil (1,215 kg from drum weights), about 11,030 kg meal, and about 39 gal make-up hexane (13.23 x 2.95) before any ordering margin.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
