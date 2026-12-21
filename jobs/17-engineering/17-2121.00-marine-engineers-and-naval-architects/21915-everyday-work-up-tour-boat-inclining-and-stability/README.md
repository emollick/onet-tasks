# Work up tour boat inclining and stability

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Marine Engineers and Naval Architects](../README.md) › everyday assignment for O\*NET task 21915

> **O\*NET task:** Conduct analyses of ships, such as stability, structural, weight, and vibration analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce a refitted tour boat's inclining test to a new light ship, check five loading conditions, and find how many passengers the upper deck can carry. |
|:---|:---|
| Employer (invented) | Ocotillo Range Resorts & Attractions, Inc., Fleet Engineering, Phoenix, AZ |
| To hand over | Excel stability calculation workbook with a PDF print |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Havasu Heron refit: notes from Wed 14 Jan 2026, 9:30**  
> Present: me, William Kaplan, Cheyenne Jones, Raul Medina (phone), Cynthia Kennedy  
> Typed between meetings, sorry for the shorthand.
>
> - Boat inclined last Thursday at Bridgewater. Readings good, Coast Guard watched. Nathan's test record is in.
> - Tidewell & Marsh re-ran damage only. Intact side is ours. Marisol's booklet extract has the hydrostatics, tanks and damage KG limit.
> - Cheyenne wants 149 aboard with 85 upstairs for sunset trips. Today it's 60 up. William has cleared 85 for deck area and exits, so it comes down to stability.
> - Raul sent crew and stores. Cynthia's HH-101 Rev D is as built.
>
> **ACTION (you): stability calc for the Heron, to me by Wed 21 Jan.** William sends it to the Marine Safety Center that Friday.
>
> I need:
>
> 1. The inclining worked up, down to a new light ship weight, LCG and VCG. Show the change from the 2008 light ship.
> 2. The five loading conditions in FE-STD-07, 149 passengers with 85 up, checked against all the criteria in there.
> 3. If 85 doesn't pass, the most we can have upstairs with 149 still aboard, and those conditions run at that number. Cheyenne needs a number, not a range.
>
> Hand over one Excel workbook with live formulas, so William and I can follow it and change the passenger split, plus a PDF print of the same thing for the submittal. One summary page in front: light ship, pass/fail for each condition, the upper deck number. Cheyenne will read that page and nothing else, so keep it plain.
>
> No separate report. MSC just wants the calc.
>
> Everything's in the folder. Hydrostatics and tank tables are also in Excel so you don't have to retype them, and the drawing is there as DXF for measuring areas.
>
> Marilyn Sorensen  
> Director, Fleet Engineering

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FE-STD-07\_Rev5\_Intact\_Stability\_Basis.docx](inputs/FE-STD-07_Rev5_Intact_Stability_Basis.docx) · Word document, 39 KB
- [HH-101\_RevD\_Profile\_and\_Decks.dxf](inputs/HH-101_RevD_Profile_and_Decks.dxf) · CAD drawing (DXF), 96 KB
- [HH-101\_RevD\_Profile\_and\_Decks.pdf](inputs/HH-101_RevD_Profile_and_Decks.pdf) · PDF, 207 KB
- [Hull214\_Hydrostatics\_Tanks\_Rev3.xlsx](inputs/Hull214_Hydrostatics_Tanks_Rev3.xlsx) · Excel workbook, 13 KB
- [Incl\_Test\_Record\_Havasu\_Heron\_2026-01-08.xlsx](inputs/Incl_Test_Record_Havasu_Heron_2026-01-08.xlsx) · Excel workbook, 13 KB
- [RE\_Heron\_operating\_loads.eml](inputs/RE_Heron_operating_loads.eml) · email, 1 KB
- [TM-0814-03\_Rev3\_Stability\_Booklet\_Extract.pdf](inputs/TM-0814-03_Rev3_Stability_Booklet_Extract.pdf) · PDF, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Havasu\_Heron\_Stability\_Calc.pdf](output/Havasu_Heron_Stability_Calc.pdf) · PDF, 199 KB
- [Havasu\_Heron\_Stability\_Calc.xlsx](output/Havasu_Heron_Stability_Calc.xlsx) · Excel workbook, 314 KB

Havasu\_Heron\_Stability\_Calc.pdf (the first 2 of 23 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Havasu_Heron_Stability_Calc.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Havasu_Heron_Stability_Calc.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Marilyn,
>
> I've finished the Heron stability calc as one Excel workbook with live formulas, plus the PDF print (23 pages). Cheyenne's page is in front.
>
> **85 upstairs does not pass. The most you can have upstairs with 149 aboard is 66, with 83 on the main deck.** All five conditions pass at 66.
>
> | | Weight, LT | LCG, ft aft of FP | VCG, ft above baseline |
> |---|---|---|---|
> | New light ship | 94.1 | 45.13 | 8.02 |
> | 2008 light ship | 86.9 | 45.60 | 7.62 |
> | Change | +7.2 | -0.47 | +0.40 |
>
> **Why 85 fails:** the loaded center of gravity is above Tidewell & Marsh's damage KG limit in all three conditions with passengers. It is over by 0.09 ft at departure and mid trip, and by 0.11 ft at arrival. Wind and passenger heel pass at 85, and so do both no-passenger conditions.
>
> **For William before Friday:**
> - **66 has almost no margin.** At arrival it clears the damage limit by 0.003 ft, and each person moved upstairs uses 0.006 ft. Cheyenne should not sell trips at 66 until the Coast Guard approves it. The front page says so, and that the sign stays at 60 until then.
> - **One pendulum decides between 66 and 65.** I used all three pendulums and every reading. The third one reads slightly high, mostly from the move 6 reading retaken after the sheriff's boat wake. Leaving out that pendulum, or just that reading, gives 65. He should be ready for that question.
> - **Was the Coast Guard inspector aboard during the readings?** Nathan's weight survey doesn't list the inspector, so I assumed not. If the inspector was on the main deck, the result shifts slightly in our favor. Please check with Nathan.
>
> To try another split, change the case A number on sheet 1. The upper deck limit recalculates if you change the weights or the total aboard, up to 149. The other assumptions are listed at the end of sheet 1. I left the prepared by, reviewed by and date lines on the front page blank for you.
>
> Files are in output/:
> - Havasu_Heron_Stability_Calc.xlsx
> - Havasu_Heron_Stability_Calc.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The inclining test, five conditions and 66-person limit follow the company standard and source records, with a plain summary page and live workbook. The known slips are small note and rounding matters that change no result or decision.
- **Nothing** (counts). It gives a firm answer, 66 upstairs, from inputs that match the test record, drawing and company standard. The workbook recalculates when the split changes. The known slips are small wording points that change no result or decision.
- **Nothing**. The new empty-boat weight, the five loading checks and the 66-passenger limit follow the company standard and source records. The workbook updates when the split changes. The known slips are small wording points that change no result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If someone tries 67 upstairs, the summary page says the boat fails the flooding limit "by 0.00 ft", which looks contradictory. The real shortfall is about 0.003 ft. The FAIL result is right, and the issued 85 and 66 results are unaffected. *(wording)*
2. A note on the upper limit sheet says the main deck holds "up to 89" today. With 149 aboard and no more than 60 upstairs, 89 is the fewest on the main deck, not the most. No calculation uses the note. *(fact or figure)*
3. The inputs sheet credits the 14.8 ft upper deck height to drawing notes 4 and 6. Note 4 is about the 7.0 ft main deck edge; the 14.8 ft figure is in the upper deck plan title. The height used is correct. *(fact or figure)*

The verdict: The calculation is sound and complete: it correctly finds that 85 upstairs fails the flooding limit and that 66 is the most allowed, with a clear front page and a working workbook. Only three small labeling slips turned up, and none changes a result.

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
| What it does best | It gives one traceable answer, 66 upstairs, from a correct live calculation covering every condition and criterion, and openly shows how thin the margin is. | It carries the test readings through to one firm number, 66 upstairs, with live formulas that update when the passenger split is changed. | Gives one firm upper deck number, 66, backed by a live, traceable calculation from the test readings through every loading condition. |
| What holds it back | The limit of 66 rests on a margin of 0.003 ft, and the pendulum choice that would make it 65 appears only on the inputs sheet. | The 66 limit passes by only 0.003 ft, and the finding that dropping one pendulum gives 65 sits in an inputs-sheet note. | The 66 has almost no margin, and the note that dropping one doubtful pendulum reading gives 65 sits on the inputs sheet, not the summary. |
| Why this grade | Everything requested is there and right: the new empty-boat weight, all five conditions, and a single passenger number. The front page is plain, the workbook updates when the split changes, and the remaining slips affect no result. | Everything requested is there and no mistake that matters was found. The front page is plain enough for a non-engineer, the workbook recalculates properly, and the thin margin is admitted. Most professionals would deliver something less thorough. | It answers all three requests correctly, with a plain front page, working formulas and a matching print. The only confirmed slips are small wording and source notes that change no result. Most professionals would leave more to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation from the test record gave the same empty-boat weight, the same failures at 85 and the same limit of 66. The workbook updates correctly, the front page is plain, and the thin margin is disclosed.
- **Nothing** (counts). The calculation follows the company standard and gives one clear upper deck number, 66. The front page is plain, the workbook updates when the split changes, and the thin margin is stated openly.
- **Nothing**. It gives one clear number, 66 upstairs, backed by a live workbook that follows the company standard and matches the test records. The front page is plain, and the thin margin and open questions are stated honestly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The calculation is sound: it correctly finds that 85 passengers upstairs fails the flooding limit and 66 is the most allowed. The workbook recalculates properly, the front page is plain, and the very thin margin is stated openly. No mistakes were found.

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
| What it does best | It gives one firm upper deck number, 66, backed by a live, traceable calculation and an honest warning about how thin the margin is. | Gives a correct, traceable upper deck limit of 66 from a fully live workbook, and openly shows how thin the margin is. | It gives one defensible number, 66 upstairs, traced by live formulas from the test readings and checked against every criterion. |
| What holds it back | The 66 limit clears by only 0.003 ft and drops to 65 if one pendulum is questioned, a point the front page only hints at. | The limit rests on a 0.003 ft margin, and the one-pendulum sensitivity sits in notes and the message, not on the front page. | The limit of 66 clears by only 0.003 ft, and the front page does not say that one pendulum decides between 66 and 65. |
| Why this grade | Everything requested is there and no mistake that matters was found. The front page is plain enough for the operator, the workbook recalculates, and the reviewer is told exactly where the Coast Guard may push back. | Everything asked for is there and the figures hold up. The front page is plain enough for a non-engineer, the passenger split can be changed live, and the reviewer is warned about the weak points before submittal. | Everything asked for is there and correct: the new empty-boat weight, five conditions, and a single passenger number. The front page is plain, the workbook recalculates, and the message warns honestly how thin the margin is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked the drafts from the freeboards on my own: midships 3.864 ft, trim 0.794 ft, displacement 98.11 LT, KMT 12.489 ft. All match.
- Reworked the pendulum regressions from the raw readings: mean GM 4.651 ft. Matches.
- Reworked the light ship from the weight survey, including relocated items and tank liquids: 94.14 LT, LCG 45.13 ft, VCG 8.02 ft. Matches, as does the change from 2008 (+7.2, -0.47, +0.40).
- Measured passenger areas, stair openings, bar and galley positions, deck edge and windage outlines from the DXF: centroids, b values, area and H all match.
- Ran all five conditions at 85 up with my own trim solver: damage KG is over by 0.090, 0.093 and 0.109 ft, and wind and passenger heel pass. Matches.
- Found the upper deck limit on my own: 66 passes (least margin 0.0027 ft at arrival) and 67 fails (-0.003 ft). Matches.
- Checked the sensitivity claims: without P3 gives 65, without P3 move 6 gives 65, one pooled fit gives 66, 0.0059 ft per person moved up. All true.
- Checked the Coast Guard inspector claim by taking 190 lb off at the main deck: margin rises to 0.0049 ft and the limit stays 66. True.
- Checked the hydrostatics: booklet PDF, supplied Excel and sheet 10 are identical in all 84 rows.
- Recalculated the workbook in LibreOffice with other splits, totals, stores weights, person weights and pendulum switches: summary, conditions and limit all updated, with no formula errors for valid splits.
- Compared sheets 7 and 8 cell by cell: formulas are the same apart from the passenger split they point to.
- Looked at all 23 PDF pages: readable, no overlaps, and the figures agree with the workbook and the message.
- Checked the request: light ship and change from 2008, five conditions at 85 and at the limit, one number, front summary page, live workbook and PDF are all there.

Inspector 2:

- Reworked the inclining independently (5-station draft fit, trimmed hydrostatics, 3 pendulum fits, survey, tanks): 94.14 LT and VCG 8.02 ft match; LCG 45.13 ft follows from the trim term, whose sign I checked
- Change from the 2008 light ship (+7.2 LT, -0.47 ft, +0.40 ft) is correct
- Recomputed all five conditions at 85 and 66 upstairs: displacement, KG, GM, wind area and lever, freeboard, and weather, heel and damage margins agree with sheets 7 and 8
- Independent search for the upper deck limit with 149 aboard gives 66; 67 fails the arrival damage KG by 0.003 ft
- Checked the sensitivity claims: P3 removed gives 65, P3 move 6 reading removed gives 65, pooled fit gives 66, inspector aboard lowers light ship KG slightly; all true
- Checked freeboards, pendulum readings, weights, survey items, tank tables, damage KG curve, hydrostatics and DXF vertices against inputs; no transcription errors found. Hydrostatics sheet matches the source in every cell
- Recalculated the workbook with 14 changed inputs (case A splits 0 to 149, total aboard, stores, person weight, pendulum use, survey item): Summary, sheet 8 and the limit all update with no formula errors
- Cached workbook values match a fresh recalculation, and the PDF print shows the same figures
- Viewed the PDF pages: 23 pages, summary in front, tables and charts readable, nothing cut off
- Checked the request list: light ship and change, five conditions at 85, single upper deck number, conditions at that number, live workbook, PDF and plain summary page are all present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. As-inclined displacement about 98.1 LT (accept 97.8 to 98.4): mean freeboards subtracted from deck edge heights give a midships draft of 3.86 ft and trim of 0.79 ft by the stern; interpolating the trimmed hydrostatics gives KMT 12.49 ft and LCB 45.60 ft.
   - The work **agrees**
2. As-inclined GM about 4.65 ft fluid (slope of moment against tangent about 456 ft-LT over all three pendulums, maximum moment 15.15 ft-LT to port and 15.17 to starboard). Fluid KG is 7.84 ft; the two slack fuel tanks (1.02 ft-LT, 0.01 ft) bring solid KG to 7.83 ft. LCG is about 45.55 ft aft of FP.
   - The work **agrees**
3. New light ship about 94.1 LT, LCG 45.13 ft aft of FP, VCG 8.02 ft above baseline, after removing fuel, water and the 15 'to come off' items, adding 8 items and relocating 2. Tolerance about 0.3 LT, 0.1 ft LCG, 0.03 ft VCG.
   - The work **agrees**
4. Change from the 2008 light ship (86.90 LT, 45.60 ft, 7.62 ft): about +7.2 LT (+8.3%), LCG 0.47 ft forward, VCG up 0.40 ft.
   - The work **agrees**
5. 149 passengers with 85 up fails. Fluid KG against the damage limit: departure (111.1 LT) 8.67 against 8.58 ft, mid trip (109.9 LT) 8.69 against 8.60 ft, arrival (109.2 LT) 8.71 against 8.61 ft. Over by about 0.09, 0.09 and 0.11 ft.
   - The work **agrees**
6. At 85 up the GM criteria pass: available GM 3.00, 3.06 and 3.07 ft against weather requirements of about 2.79, 2.71 and 2.65 ft (windage about 1,330 sq ft with the 3% rail allowance, H about 11.0 ft, half-freeboard angle about 7 degrees) and passenger heel requirements of about 1.3 to 1.4 ft.
   - The work **agrees**
7. Both no-passenger conditions pass everything: departure 98.8 LT, GM 4.49 ft, weather requirement 2.73 ft; arrival 96.9 LT, GM 4.60 ft, requirement 2.62 ft; fluid KG about 0.78 ft under the damage limit.
   - The work **agrees**
8. Most passengers on the upper deck with 149 aboard is 66 (83 on the main deck), governed by the damage KG limit at arrival: fluid KG 8.602 against 8.605 ft. At 67 arrival fails by 0.003 ft. Each passenger moved up raises KG about 0.006 ft, so normal interpolation and rounding differences give 63 to 69. The present 60 up passes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
