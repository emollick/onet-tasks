# Build the barley genomic selection model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17713

> **O\*NET task:** Develop or apply data mining and machine learning algorithms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable script that predicts yield, protein and heading for 180 new barley lines from marker data, then pick 60 for the fall yield trial. |
|:---|:---|
| Employer (invented) | Carondelet Grain Genetics LLC, St. Louis, MO |
| To hand over | Python or R script and Excel workbook of predictions and trial picks |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **15 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 15 minutes, 15 minutes, 16 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bonnie Haddad <bonnie@carondeletgraingenetics.com>  
> **To:** Selam Stewart <selam@carondeletgraingenetics.com>  
> **Cc:** Tyler Ortiz <tyler@carondeletgraingenetics.com>  
> **Date:** Tuesday, June 23, 2026, 7:52 AM  
> **Subject:** Genomic selection for the 2025 crosses
>
> Good morning Selam,
>
> The last Highland plots came off in good shape, and Tyler has the 2026 numbers in the plot book. The marker data on the 180 new doubled haploids came back Thursday too, so we have what we need to pick this fall's yield trial.
>
> Would you please build this year's genomic selection model and run the new lines through it? Train it on all three harvests. Peter's house rules still stand, including the index, the 60 trial slots and the limits on heading, seed and lines per cross.
>
> Peter ran his in ASReml, and we let that license go when he left. I'd love a script of our own this time, in Python or R with free packages only. Tyler will run it himself next June with a fourth harvest and a new set of plates, so please put the file names and settings at the top, with a few lines on how to run it.
>
> Two things back from you, please:
>
> 1. The script.
> 2. An Excel workbook, GS2026_predictions.xlsx, laid out like Peter's from last year: predictions and a decision for all 180 lines, the list of 60 for Tyler to pack seed from, and the model page with the leave-one-cross-out check.
>
> Everything is in the folder:
>
> - yield_trials_2024-2026.xlsx
> - training_lines_2022-2024_crosses.vcf.gz
> - candidates_2025_crosses.vcf.gz
> - candidates_2026.xlsx (crosses, plates and seed on hand)
> - GS_house_rules.docx
> - GS2025_predictions.xlsx
>
> Tyler would like to start packing on Monday, so Friday afternoon would be perfect.
>
> Thank you so much. I know this one lands right on top of harvest, and I'm really glad it's in your hands.
>
> Bonnie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GS2025\_predictions.xlsx](inputs/GS2025_predictions.xlsx) · Excel workbook, 19 KB
- [GS\_house\_rules.docx](inputs/GS_house_rules.docx) · Word document, 37 KB
- [candidates\_2025\_crosses.vcf.gz](inputs/candidates_2025_crosses.vcf.gz) · GZ file, 303 KB
- [candidates\_2026.xlsx](inputs/candidates_2026.xlsx) · Excel workbook, 12 KB
- [training\_lines\_2022-2024\_crosses.vcf.gz](inputs/training_lines_2022-2024_crosses.vcf.gz) · GZ file, 458 KB
- [yield\_trials\_2024-2026.xlsx](inputs/yield_trials_2024-2026.xlsx) · Excel workbook, 117 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GS2026\_predictions.xlsx](output/GS2026_predictions.xlsx) · Excel workbook, 21 KB
- [gs\_model.py](output/gs_model.py) · Python code, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Bonnie,
>
> The script and the workbook are ready, and Tyler can pack from the "PYT list" sheet. All 60 trial slots are filled.
>
> | Decision | Lines |
> |---|---|
> | PYT | 60 |
> | Late | 13 |
> | Short seed | 12 |
> | Cross full | 3 |
> | Hold | 89 |
> | No genotype | 3 |
>
> **How well it predicts**
>
> This is the leave-one-cross-out check, with Peter's figures from last year beside this year's:
>
> | Correlation | Yield | Protein | Heading |
> |---|---|---|---|
> | All lines together | 0.70 (was 0.54) | 0.87 (was 0.74) | 0.79 (was 0.76) |
> | Average within a cross | 0.51 (was 0.40) | 0.63 (was 0.57) | 0.53 (was 0.46) |
>
> - **Against Peter's model:** I ran the script on just the 2024 and 2025 harvests. It came within 0.01 of every one of his check figures.
> - **Against the 2026 harvest:** Peter's predictions for the lines we trialled correlated 0.42 with yield, 0.78 with protein and 0.78 with heading.
>
> **For Tyler**
>
> - **Leaf to send again:** CGG25-047, CGG25-118 and CGG25-163 had too many missing marker calls to predict.
> - **Tight seed:** CGG25-133 has exactly 630 g, so there is none to spare.
> - **Right at the heading limit:** CGG25-054 is in the trial, but only just. Its predicted heading is 123.05, the same as the limit to two decimals.
> - **First reserves:** if a line drops out, CGG25-094 is next, then CGG25-109. Neither would break the limit of 10 per cross.
>
> **Choices the house rules leave open**
>
> - **Weighting:** each line counts in the model according to how many plots it had, which matches Peter's results closely. Counting every line equally would change 11 of the 60.
> - **Plot codes:** I left out yield and protein from the 55 plots coded goose damage, waterlogged, combine mix-up or not harvested. Their heading was kept, and lodged plots were used in full.
> - **Lines without DNA:** four older trial lines have no marker data, so they helped adjust the field means but not train the model.
>
> **Next June**
>
> The script uses Python and free packages only. The file names, settings and running instructions are at the top. Tyler will need to list this year's candidate marker file as training data alongside the older one, and the instructions show how. I rehearsed that with a made-up fourth harvest and a new set of plates, and it ran cleanly.
>
> I left the name and date off the top of the workbook. Peter signed his, so add yours if you'd like.
>
> Files are in output/:
> - gs_model.py
> - GS2026_predictions.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 2 | 0 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script reran cleanly and gave the same workbook, the predictions matched an independent calculation, and the 60 picks follow the house rules. The plot-code wording only matters next year, and the script stops safely.
- **Nothing** (the middle answer). The script reran cleanly and reproduced the workbook exactly. The 60 picks follow the house rules, so packing can start. The unclear instruction matters only if a new plot code appears, and then the script stops without giving wrong results.
- **Nothing**. The script runs cleanly and reproduces the workbook, which follows the house rules and last year's layout. The unclear note about adding plot codes only matters next June, and the script stops rather than giving wrong results.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. Reword the new-year instructions at the top of the script: insert a row above the blank one on the Codes sheet for any new code, keeping the blank row before the notes.
- **4 minutes** (counts). Reword the how-to-run notes at the top of the script: insert a new row above the blank one on the Codes sheet, and type the new plot code there.
- **5 minutes**. Reword the new-year instructions at the top of the script: insert a row directly under the last plot code, keeping the blank row above the notes, then test it.

**Confirmed mistakes**

Mistakes that matter:

1. The instructions say to add any new plot code to the Codes sheet. Typed in the blank row or below the notes, it stops the script with a misleading message. They should say to insert a row above the blank one. *(does not work)*

The verdict: The predictions, decisions and 60-line packing list follow the house rules, and rerunning the script reproduces the workbook exactly. The one fault is for next year: adding a new plot code as instructed can stop the script with a confusing message.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | The script runs cleanly in seconds, follows every house rule, and reproduces the workbook exactly, so Tyler can pack seed from the list. | The script runs first time, follows every house rule, and closely reproduces Peter's 2025 model when given last year's harvests. | The script runs cleanly in seconds, follows every house rule, and reproduces the delivered workbook and its 60-line packing list exactly. |
| What holds it back | The note on adding a new plot code leaves out where to put it, so next June's run could stop with a confusing message. | Instructions for adding a new plot code don't say where to put it, so next June's run could stop with a confusing message. | The instructions for adding a new plot code will stop Tyler's run with a confusing message unless he inserts a row above the blank one. |
| Why this grade | The picks follow the house rules, the workbook matches last year's layout, and borderline lines are flagged. The script checks plates and data for next year. The one confirmed fault halts safely and is quickly fixed. | The 60-line packing list can be used on Monday: rerunning the script gave identical decisions, and its method matches last year's trusted results. The one flaw affects next year's setup, stops safely, and is quickly fixed. | The seed list can be used on Monday, and the rules, data quirks and model check are handled correctly. The one confirmed fault affects only a future new plot code, and the script stops rather than giving wrong results. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script runs cleanly and reproduces the workbook, the 60 picks follow the house rules, and the layout matches last year's. The two faults matter only if a line drops out or a new plot code appears.
- **Nothing** (the middle answer). The script reruns cleanly and reproduces the workbook exactly. The 60 lines follow the house rules, so packing can start. The reserve-line slip matters only if certain lines drop out; the new-code snag stops the script rather than giving wrong results.
- **Nothing**. The script runs and reproduces the workbook exactly, the house rules are followed, and the 60 lines can be packed. The reserve advice and new-code instruction have small gaps that affect only unlikely later situations.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**
  - Rewrite the message's reserve advice: CGG25-016 replaces a lost X2501 line, CGG25-034 a lost X2502 line, and CGG25-094 then CGG25-109 cover losses from other crosses. (5 minutes)
  - Make the script accept any Codes sheet row with a code and Yes or No, skipping blanks and notes, then test both placements and update the instructions. (10 minutes)
- **15 minutes** (counts)
  - Reword the message's reserve line: replace a lost X2501 line with CGG25-016, a lost X2502 line with CGG25-034, and any other with CGG25-094, then CGG25-109. (5 minutes)
  - Make the script accept codes typed below the blank row or notes, or tell Tyler to insert a row above the blank one, then test with a made-up code. (10 minutes)
- **16 minutes**
  - Reword the message's reserve advice: replace a lost X2501 line with CGG25-016, a lost X2502 line with CGG25-034, and any other with CGG25-094, then CGG25-109. (6 minutes)
  - Make the script accept codes typed below the blank row or notes, or tell Tyler to insert a row above the blank one, then test with a made-up code. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message names CGG25-094 as first reserve for any dropout. If the lost line is from cross X2501 or X2502 (20 of the 60), a higher-ranked line held back by the 10-per-cross limit should replace it: CGG25-016 or CGG25-034. *(reasoning or advice)*
2. The instructions say to add any new plot code to the Codes sheet. Typed in the next empty row or below the notes, it stops the script with a misleading error. Tyler must insert a row above the blank one, which he is never told. *(does not work)*

The verdict: The predictions, the 60 trial picks and the accuracy check are sound, and the script reproduces the workbook exactly. The reserve-line advice is wrong for a third of the picks, and adding a new plot code as instructed can stop next year's run.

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
| What it does best | The script runs cleanly, reproduces the delivered workbook's results, follows every house rule, and was validated against Peter's published check figures. | The script reruns cleanly, follows every house rule, and was checked against last year's model, so the 60-line packing list can be trusted. | The script runs cleanly in seconds, follows every house rule, and was checked against Peter's published figures from last year. |
| What holds it back | The first-reserve advice is wrong if a line drops out of a full cross, and adding a new plot code can stop the script. | The reserve-line advice is wrong when the lost line comes from a full cross, and the new-plot-code instructions can stop next year's run. | The reserve-line advice is wrong if a dropout comes from a full cross, and adding a new plot code can stop next year's script. |
| Why this grade | The 60 lines follow the rules and can be packed Monday. The script ran in seconds and gave the same results. The two slips affect only a later dropout or a new plot code, and both are easily fixed. | The 60 picks follow the rules, the workbook matches last year's layout, and the script reproduces it in seconds. Checking against the old model is more than most would do. The two slips affect only dropouts and new codes. | The 60-line list is ready to pack, the workbook matches last year's layout, and the script is reusable and tested against the old model. The two confirmed faults affect only dropouts and next year's new codes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran gs\_model.py on the supplied inputs: it finished in about 2 seconds and reproduced every cell of the submitted workbook (0 differences).
- Rebuilt the weighted GBLUP/REML separately with scipy: all 177 predictions agree to within 0.00001 for yield, protein and heading.
- House rules (marker filters, plot codes, index, heading limit, 630 g seed, 10 per cross, 60 slots): all applied correctly. The decision tally is 60/13/12/3/89/3 as stated.
- Applied the decision code to Peter's 2025 table: it matches his decisions except for one pair swapped by rounding (index -0.24 and -0.25).
- Retrained on 2024 and 2025 only: 215 lines, leave-one-cross-out 0.541/0.746/0.765 together and 0.398/0.575/0.465 within a cross, Avalon 119.7. The 'within 0.01 of Peter' claim holds.
- Peter's predictions against the 2026 harvest: 0.42, 0.78 and 0.78, as stated.
- Equal weighting changes 11 of the 60, as stated. Weighting by plots does match Peter's predictions better than equal weighting.
- Marker files: no REF/ALT mismatches between versions, plate controls match, and no candidate conflicts with its parents. The three dropped samples have 44%, 71% and 86% missing calls.
- Field data: 55 coded plots lose yield and protein and keep heading, 2024 heading dates convert correctly, and there are 8 site-years. All correct.
- Simulated June 2027 with a fourth harvest, both older marker files and new plates, following the script's instructions: it ran cleanly.
- Looked at the page images for the first Predictions page, the PYT list and the Model sheet: all readable, and laid out like Peter's workbook.
- Dropped each of the 60 PYT lines in turn and re-ran the selection: CGG25-094 is the correct replacement for 40 of them, but not for the other 20.

Inspector 2:

- Re-ran gs\_model.py on the supplied inputs: it finishes cleanly and reproduces all three workbook sheets cell for cell.
- Field data: plot codes, the 2024 heading dates (leap year), the 55 excluded plots, 8 site-years and Avalon at 120.05 all hold up.
- Markers: 1,774 shared, with no allele or position mismatches. 1,201 remain after filtering, and the three dropped samples are 44-86% missing. Plate controls match at 98.7-99.4%.
- Parent check: no candidate conflicts with its listed parents (worst is 0.7% of markers), so there is no sign of sample swaps.
- Leave-one-cross-out check: 0.70/0.87/0.79 together and 0.51/0.63/0.53 within a cross, on 272 lines, all confirmed.
- Claim of matching Peter's check figures within 0.01 on the 2024 and 2025 harvests: confirmed.
- Claim that Peter's predictions correlate 0.42/0.78/0.78 with the 2026 harvest: confirmed on the 60 trialled lines.
- Claim that equal weighting changes 11 of the 60 lines: confirmed.
- Decision rules (index, Late, Short seed, limit of 10 per cross, Hold): counts are right. The same code run on Peter's 2025 table gives his decisions, apart from one swap of adjacent lines caused by rounding.
- Removed each of the 60 lines in turn and refilled by the house rules: the reserve advice fails for the 20 lines from X2501 and X2502.
- Mock June 2027 run with a fourth harvest, new plates and two training VCFs: runs cleanly when no new plot code is added.
- Mock 2027 run with a new plot code on the Codes sheet: stops when the code goes in the next empty row or below the notes. It works only if a row is inserted above the blank row.
- Viewed the page images for pages 1, 4, 5 and 6: readable, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. No genotype: CGG25-047, CGG25-118 and CGG25-163 have more than 20% missing calls (about 71%, 44% and 86%), so 177 of 180 candidates get predictions. The six control samples on the plates (\_P1, \_P2) are not candidates.
   - The work **agrees**
2. Training set: 275 lines have both markers and field data (272 from 24 crosses plus checks Endeavor, Violetta, Avalon). CGG22-058, CGG22-093, CGG23-031 and CGG23-077 have field data but no markers. 1,774 markers are shared by the two VCFs; about 1,200 remain after the 20% missing and 5% minor allele filters (1,201 when both files are filtered together; the count moves if frequency is taken on training lines only).
   - The work **agrees**
3. Field data: 1,744 plots, eight site-years. Yield and protein are dropped on the 55 plots coded GD, WL, CM or NH and kept on L; heading is kept on all. 2024 heading is stored as dates and must become day of year. Avalon's adjusted heading is about day 120.1, so the Late cutoff is about 123.1.
   - The work **agrees**
4. Leave-one-cross-out correlations with a two-step GBLUP, all lines together: yield about 0.70, protein 0.87, heading 0.79; average within a cross about 0.5, 0.63 and 0.53. Random 10-fold gives a higher yield figure (about 0.80) and is not what the rules ask for.
   - The work **agrees**
5. Decisions in the reference run: 60 PYT, 89 Hold, 13 Late, 12 Short seed, 3 Cross full, 3 No genotype. Late ranges 13 to 16 with reasonable modelling choices. Lines near the heading cutoff (CGG25-054, CGG25-058, CGG25-112, CGG25-113) can go either way.
   - The work **agrees**
6. Reference top ten trial picks by index: CGG25-137, 162, 103, 005, 002, 003, 099, 100, 112, 149. High-index lines that must not be picked: CGG25-060, 056, 059 and 062 (Late) and CGG25-031 and 028 (seed under 630 g). CGG25-133 has exactly 630 g and qualifies. Crosses X2501 and X2502 reach the 10-line cap.
   - The work **agrees**
7. Core of the 60: 48 lines are chosen under all four GBLUP variants tried (with or without block, weighted or not): CGG25-001, 002, 003, 005, 006, 010, 013, 019, 021, 024, 026, 029, 030, 033, 040, 043, 045, 046, 057, 063, 069, 075, 076, 079, 080, 087, 088, 090, 091, 097, 099, 100, 103, 114, 119, 120, 123, 128, 130, 133, 137, 144, 148, 149, 153, 157, 159, 162. A sound GBLUP or ridge model should share roughly 49 or more of the reference 60; the other 12 are 014, 032, 054, 058, 065, 085, 112, 155, 164, 170, 173, 180.
   - The work **agrees**
8. Candidate averages, on the adjusted-mean scale: yield about 108 bu/ac (checks about 94 to 100), protein about 10.9%, heading about day 120.3. The data were simulated; reference predictions correlate with true values at about 0.74 for yield, 0.83 for protein and 0.87 for heading.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
