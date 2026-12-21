# Model the galley attachment loads

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › everyday assignment for O\*NET task 1339

> **O\*NET task:** Formulate mathematical models or other methods of computer analysis to develop, evaluate, or modify design, according to customer engineering requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a live Excel model of how an aircraft galley's weight loads its floor fittings and tie rods, then pick the lightest change that meets the customer's margins. |
|:---|:---|
| Employer (invented) | Marden Keogh Group (global engineering services firm), New York, NY |
| To hand over | Excel workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 15 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosa Moore  
> **To:** Kyle Vargas  
> **Date:** Monday, January 12, 2026, 9:08 AM  
> **Subject:** Verrano G1 galley, attachment load model
>
> Hi Kyle,
>
> Happy Monday! I hope the trains were kinder to you than they were to me.
>
> Verrano's package for the G1 galley came in late Friday and I'd love for you to take it. They need an Excel model of how the galley hangs on the airplane: six floor fittings and the upper tie rods, with the loads shared by stiffness. The drawing configuration goes through it first. Russell is fairly sure the rods won't make it at 9 g forward, and from a quick look I agree. So then please find the change that gets every fitting and rod to the margin they want, for the least added weight. Section 6 of the requirements document lists what we're allowed to touch.
>
> What I need back is one .xlsx, no macros, with everything in section 7. Their stress group will be typing new weights into it for months, so please keep the formulas live all the way through and make it easy for a stranger to see which cells to change. Put a summary on the first sheet with the configuration you picked, its added weight, and the margins before and after. Russell will read that sheet and maybe nothing else. No separate report, they didn't ask for one.
>
> Oh, and the weights are in galley axes and the hardpoints are in aircraft axes. The origin is on the drawing.
>
> Could I have it by end of day Thursday? Natalie Gibson is checking it Friday morning, and it goes to Russell that afternoon. Their loads are due at the airframer on the 20th, so there's a little slack but not much.
>
> Everything's in the folder, with Russell's email on top. Read that first, it explains why they dropped the PDR hand calc.
>
> Thank you! And remind me I owe you a coffee for the lavatory job.
>
> Rosa
>
> Rosa Moore  
> Stress and Loads Manager, Aerospace  
> Marden Keogh Group, New York  
> rosa.moore@mardenkeogh.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dean\_email\_2026-01-09\_G1\_data\_package.eml](inputs/Dean_email_2026-01-09_G1_data_package.eml) · email, 2 KB
- [Tarrant\_TL4400\_tie\_rod\_data\_sheet.pdf](inputs/Tarrant_TL4400_tie_rod_data_sheet.pdf) · PDF, 4 KB
- [VCS-DRD-2217\_RevC\_G1\_attachment\_requirements.pdf](inputs/VCS-DRD-2217_RevC_G1_attachment_requirements.pdf) · PDF, 9 KB
- [VCS-G1-0100\_RevD\_G1\_installation.pdf](inputs/VCS-G1-0100_RevD_G1_installation.pdf) · PDF, 52 KB
- [VCS-WS-2217\_RevD\_G1\_weight\_statement.xlsx](inputs/VCS-WS-2217_RevD_G1_weight_statement.xlsx) · Excel workbook, 10 KB
- [WB330-ICD-2530\_Iss7\_extract.pdf](inputs/WB330-ICD-2530_Iss7_extract.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VCS-G1-0100\_G1\_attachment\_load\_model.xlsx](output/VCS-G1-0100_G1_attachment_load_model.xlsx) · Excel workbook, 3.3 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Rosa,
>
> The G1 attachment model is done, with everything in section 7. The lightest configuration that meets +0.10 adds **1.61 lb** and needs no fourth rod:
>
> | | Drawing Rev D | Selected |
> |---|---|---|
> | Aft fitting row | STA 333 | STA 337 |
> | R1 and R2 | TL4400-08 | TL4400-12 |
> | R3 | TL4400-06 | TL4400-08 |
> | R4 | Not fitted | Not fitted |
> | Lowest margin | −0.405 (R1, 9 g forward) | +0.124 (R1, 9 g forward) |
>
> - **You and Russell were right about the forward case.** R1 and R2 buckle at 9 g, with margins of −0.41 and −0.38.
> - **R3 is short too.** It comes out at −0.06 in the 3 g side-right case, which Russell's email doesn't mention. All six floor fittings pass in both configurations.
> - **Bigger rods alone don't fix it.** They move the limit to the overhead hardpoint, as Russell suspected, and the best they reach is +0.053. Moving the rail aft as well gets it over the line.
>
> I ran all 1,008 combinations section 6 allows. They stay live in the workbook, so after a weight change the first sheet shows whether our pick still passes and is still the lightest.
>
> **For Russell to decide:** the pick has room for only about 28 lb of growth, spread evenly over the galley, before it drops below +0.10. If the next update repeats the 55 lb gained since PDR, item for item, it falls to +0.06. STA 339 with the same rods adds another 0.22 lb, raises the room to about 75 lb, and would just pass that repeat. Section 6 selects on weight alone, so I kept STA 337.
>
> **For Natalie:**
> - The results match a separate calculation I ran outside the workbook, including with changed weights and load factors.
> - I recalculated it in LibreOffice, not Excel, so please open it in Excel and confirm the Checks sheet still reads OK.
> - The weight statement has no line for the tie rods, so their weight isn't in the loads. Including it lowers the margin to about +0.118, and the pick still passes.
> - The aft rail's own strength at the new station was not checked.
> - "Prepared by", "Checked by" and the date are blank on the first sheet.
>
> The coffee is noted.
>
> Kyle
>
> Files are in /work/output:
> - VCS-G1-0100_G1_attachment_load_model.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the loads, margins and all 1,008 options separately, and they match. New weights carry through correctly. The stray zeros clear on recalculation, and the misleading sentence appears only after extreme changes, beside a correct table.
- **Nothing** (counts). My separate calculation gave the same choice, added weight and lowest margin. Changed weights flowed through correctly. The stray zeros clear on recalculation, and the summary wording misleads only in extreme cases, where the table beside it is right.
- **Nothing**. I recalculated all 1,008 permitted setups separately: the chosen one is the lightest that passes, and its margins match. New weights carry through correctly. The stray zeros and one rarely triggered sentence would mislead nobody's decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary's 'In short' sentence can mislead after large input changes. If no permitted configuration passes, it still says the result 'is not enough without R4', implying a fourth rod would fix it. The table beside it correctly shows none pass. *(wording)*
2. On the first sheet, the 'Is it selected?' column shows '0' for the four runner-up configurations when opened in preview or Protected View. Those cells should be blank, and they clear once the workbook recalculates. *(layout or craft)*

The verdict: The workbook is sound: a separate calculation reproduced its margins, its 1.61 lb added weight and its choice of lightest passing configuration, and new weights carry through. Only two small display and wording slips on the summary sheet need tidying.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the truly lightest passing configuration through a live sweep of all 1,008 permitted combinations, so new weights re-test the choice automatically. | It finds the correct lightest fix by live-checking all 1,008 permitted configurations, so the answer re-tests itself when weights change. | It solves all 1,008 permitted configurations with live formulas and correctly picks the lightest that meets the margin. |
| What holds it back | The summary sheet is dense, and one automatic sentence could mislead if future weights leave no configuration passing. | The summary sheet is dense, shows stray zeros in preview, and one sentence could mislead if no configuration passes after big input changes. | Stray zeros in the summary's "Is it selected?" column, and one summary sentence that could mislead after large weight changes. |
| Why this grade | I recomputed the margins and all 1,008 options separately, and the answer matched. New weights flow through to the summary, everything in section 7 is there, and the two known slips do no harm. | My separate calculation matched its lowest margins, added weight and chosen configuration. It covers everything the client required, stays live for new weights, and flags a heavier option with more growth room. The slips are cosmetic. | My separate calculation matched its margins, its chosen configuration and its 1.61 lb added weight. It stays live when weights change, shows every alternative and checks itself. The two known slips are cosmetic or rare. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. A separate recalculation gave the same loads, margins and lightest choice, and new weights carried through correctly. The fixed note is labelled "as issued", with live pass/fail warnings above it; the stray zeros mislead nobody.
- **Nothing** (counts). My separate calculation gave the same lightest choice and the same safety margins. New weights carry through correctly. The fixed note is labelled "as issued", and live lines above it flag any failure. The stray zeros clear on recalculation.
- **Nothing**. A separate recalculation gave the same margins, lightest choice and added weight. New weights update the results correctly. The fixed note is labelled as applying to the issued weights, and the stray zeros mislead nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The first sheet says all values are live, but the bold note comparing STA 337 with STA 339 is typed text. After a weight update it still says "STA 337 stands", even when the lines above show that choice failing. *(does not work)*
2. In the first sheet's list of lightest options, the "Is it selected?" column shows 0 beside the four options not chosen. Those cells should be blank. The zeros show in previews or Protected View and clear once the workbook recalculates. *(layout or craft)*

The verdict: The loads, margins and lightest passing configuration are all correct, matching a separate calculation, and the workbook updates properly when weights change. The only faults are small ones on the first sheet: a typed note that does not update and some stray zeros before recalculation.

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
| What it does best | It gets the right lightest fix and keeps all 1,008 permitted combinations live, so new weights immediately show whether the choice still holds. | It finds the correct lightest passing configuration and keeps all 1,008 permitted combinations live, so new weights immediately show whether the choice still holds. | It picks the correct lightest fix and keeps all 1,008 permitted combinations live, so new weights immediately show whether the choice still holds. |
| What holds it back | One bold line on the first sheet is typed text, so it still says STA 337 stands after a weight update that makes it fail. | A bold typed note on the first sheet still says STA 337 stands after a weight change makes that choice fail. | A bold typed note on the first sheet still says STA 337 stands after a weight change has made that choice fail. |
| Why this grade | My separate calculation matched every margin and the 1.61 lb choice. The workbook updates properly with new weights, the first sheet stands alone, and it warns how little growth room remains. Its slips are cosmetic. | My separate calculation gave the same margins, added weight and best choice. The workbook updates properly when weights change, the first sheet answers the client's questions, and the message warns how little growth room remains. Only cosmetic slips remain. | My separate calculation reproduced its margins, added weight and choice of fix. Changed weights carried through correctly. It also warns how little growth room remains, which many engineers would miss. The remaining slips are cosmetic. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own 6-DOF stiffness model from the DRD, ICD, drawing, rod data sheet and weight statement before opening the work. It gives the same answer: STA 337, R1/R2 -12, R3 -08, no R4, +1.6085 lb, lowest margin +0.1235 (R1, E1).
- Drawing configuration: my margins match (R1 -0.405, R2 -0.381, R3 -0.062, all floor fittings above +0.27), with the same critical cases.
- Solved all 1,008 section 6 combinations independently. Margins and added weights match the 'All configurations' sheet to about 1e-15, and so do the governing support and case for each.
- Transcribed data (floor hardpoints, overhead hardpoints, rod sizes, weights, CGs, load factors, pin points) checked against inputs/: no errors found.
- Live recalculation in LibreOffice with three altered cases (changed weights, CGs, load factors, added items, R4 fitted, different rods and rail). All loads and lowest margins match my code to about 1e-11, and the named lightest configuration is right.
- Trolley rule (no vertical load when nz is negative), Euler/Johnson column check, series rod stiffness and sign convention: all applied as the DRD requires.
- Balance check: applied and interface forces and moments agree in all 11 cases for both configurations.
- Message claims checked: rods-only best +0.053, 28 lb growth left, repeat of the 55 lb gain gives +0.063, STA 339 gives +0.101 after that repeat and 75 lb of room, rod weight included gives +0.118. All true.
- Section 7 contents: loads, margins with case and failure mode, balance check, alternatives with weight and margin, and no macros are all present. The Drawing and Selected sheets use identical formulas.
- Page images viewed for Summary, Inputs, Weights and Selected: legible with no overlaps. The only oddity is the stray zeros on Summary, reported below.

Inspector 2:

- Wrote my own 6-DOF stiffness model from the inputs. Drawing configuration: R1 -0.405, R2 -0.381 (E1), R3 -0.062 (E5), all floor fittings pass. This matches the workbook.
- Ran my own sweep of all 1,008 allowed configurations. The lightest that passes is STA 337, -12 / -08, no R4, +1.6085 lb, margin +0.1235. Same pick and figures as submitted.
- Compared every row of 'All configurations' (margin, weight, critical support and case) with my sweep. Largest difference about 1e-15, with no mismatched critical cases.
- Recalculated the workbook in LibreOffice with changed weights, CGs, an added spare-row item, load factors, rail station, rod sizes and R4. Loads, margins, sweep and status flags all followed and matched my model.
- Compared weights, CGs and the floor hardpoint table with the source files cell by cell, and read the overhead, rod and load factor tables against them. No differences.
- Checked Euler/Johnson column strength, series stiffness, trolley exclusion for negative nz, fitting interaction formula, and rail and rod weight rules. All follow the DRD.
- Checked the message claims: 28 lb and 75 lb growth, +0.06 if the PDR growth repeats (STA 339 gives +0.101), +0.118 with rod weight included, rods-only best +0.053. All correct.
- Checked section 7 content: loads, margins, critical case and mode for both configurations, balance check, alternatives, no macros, inputs marked yellow. All present.
- Looked at rendered pages of the result sheets. They are readable, apart from stray zeros in one Summary column as the file was saved.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Use as it stands. The STA 337 note is correct for the weights issued and is headed as-issued, while live margin and yes/no lines above it show any later failure. The stray zeros clear when Excel recalculates, so neither changes the decision.
- **GPT-6.1 Terra (OpenAI): 15 minutes**. The calculations and current selection are usable, but the prominent fixed recommendation can contradict the updated margins in a workbook intended for repeated weight changes.
  - Make the first-sheet recommendation update with the results, or clearly remove its current recommendation, and check it after a weight change. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Applied load: total galley weight is 1,318.5 lb with CG at galley x 18.41, y 21.16, z 34.65 in (STA 322.41, RBL 57.16, WL 234.65). Case E1 gives 11,866.5 lb forward. Case E4 gives 3,951 lb down, because the 660 lb of trolleys is left out when nz is negative (DRD 3.4).
   - The work **agrees**
2. Drawing configuration (aft row STA 333, R1/R2 -08, R3 -06) fails. R1 carries about -2,318 lb and R2 about -2,297 lb in E1 against Euler column strengths of 1,378 and 1,422 lb, so MS = -0.41 and -0.38. Found from the 6x6 rigid-body stiffness solution with ICD springs and EA/L in series with the overhead hardpoints.
   - The work **agrees**
3. Drawing configuration, R3 also fails: about -1,191 lb in E5 (side right) against a column strength of 1,117 lb, MS = -0.06. All six floor fittings pass; the lowest is F1 at +0.27 in E1.
   - The work **agrees**
4. Larger R1/R2 rods alone do not work. With the aft row at 333, sizes -12 and up clear column buckling, but the 2,470 lb overhead hardpoint UH-1 then governs at about +0.05, below the required +0.10. The -10 size fails as a column at every aft row station (best MS about +0.08, at 339).
   - The work **agrees**
5. Selected configuration: aft row moved from STA 333 to STA 337, R1 and R2 changed to TL4400-12, R3 changed to TL4400-08, no R4. Added weight is about 1.61 lb (0.44 lb rail, 1.05 lb R1/R2, 0.12 lb R3). It is the lightest of the 350 passing configurations out of 1,008.
   - The work **agrees**
6. Selected configuration margins: R1 +0.12 (-2,198 lb, E1, hardpoint UH-1), R2 +0.13 (-2,191 lb, E1, hardpoint UH-3), R3 +0.82 (-1,114 lb, E5, column), F1 +0.25, F2 +0.32, F3 +0.37 (all E1), F4 +1.95 (E5), F5 +2.60 (E3), F6 +1.81 (E6).
   - The work **agrees**
7. Nearest alternatives: aft row at 335 with -12/-08 adds 1.39 lb but gives only +0.09, so it fails. Aft row at 339 with -12/-08 passes at +0.16 but adds 1.83 lb. The lightest passing option with the fourth rod (row at 333, R1/R2 -10, R3 -08, R4 -10) adds about 3.06 lb, minimum MS +0.29.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
