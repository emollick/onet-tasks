# Compare five micro-Pirani sensor element designs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16497

> **O\*NET task:** Investigate characteristics such as cost, performance, or process capability of potential microelectromechanical systems (MEMS) device designs, using simulation or modeling software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and calibrate a thermal model of a MEMS vacuum sensor, then compare five candidate designs on performance, process capability and cost and name one. |
|:---|:---|
| Employer (invented) | Scajaquada Vacuum Instruments LLC, Buffalo, NY |
| To hand over | PDF comparison report (up to 4 pages) and re-runnable model (Excel workbook or Python script) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Sanjay McDonald  
> **From:** Keith Chavez  
> **Date:** Monday, 17 August 2026  
> **Re:** WR-7 element, comparison of candidates A to E
>
> Genesee takes mask layouts until 28 August and we can afford one. I need the five WR-7 candidates compared on performance, process capability and cost, and one of them named.
>
> Do it with the compact model in Ama's note, TN-014 Rev C. Specifically:
>
> 1. Build the model. Fit it to the July SP-20 sweeps, then predict T7 and show me how close it comes. I will not read the rest if that part is missing.
> 2. Run all five candidates at as-built dimensions, 1E-5 to 1000 Torr in nitrogen.
> 3. Run the process spread on each from Genesee's PCM export. Tell me which process variable is driving it.
> 4. Cost each one from quote GMF-Q-2618 and Lori's email.
> 5. Hold every candidate against R1 to R7 on the Requirements sheet. Give actual values, not just pass or fail.
>
> Hand over two things by Thursday:
>
> - **The comparison report, PDF, four pages at most.** It goes to Ama, Virginia and me, and we will decide from it on Friday morning. Start with the one you would send and why. Include one table with all five candidates against all seven requirements, the response curves on one plot, and the T7 check. For each candidate you reject, say what it misses and by how much. For the one you pick, say where it has the least margin.
> - **The model, as an Excel workbook or a Python script.** Virginia will change dimensions and re-run it after you are done, so inputs go in one place, with units.
>
> Do not redesign anything. If a candidate would pass with a small change, one line saying so is enough.
>
> Keith
>
> Attached: TN-014 Rev C; WR-7 candidates and requirements; N2 sweeps, July 2026; Genesee PCM export; quote GMF-Q-2618; L. Ramos email, 13 August

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GMF-Q-2618\_WR-7\_quote.pdf](inputs/GMF-Q-2618_WR-7_quote.pdf) · PDF, 4 KB
- [GMF\_PCM\_export\_2024-07\_to\_2026-07.csv](inputs/GMF_PCM_export_2024-07_to_2026-07.csv) · CSV table, 24 KB
- [N2\_sweeps\_SP-20\_and\_T7\_2026-07.csv](inputs/N2_sweeps_SP-20_and_T7_2026-07.csv) · CSV table, 10 KB
- [Ramos\_WR-7\_cost\_basis\_2026-08-13.eml](inputs/Ramos_WR-7_cost_basis_2026-08-13.eml) · email, 1 KB
- [SVI-TN-014\_micro-Pirani\_compact\_model\_revC.pdf](inputs/SVI-TN-014_micro-Pirani_compact_model_revC.pdf) · PDF, 163 KB
- [WR-7\_candidates\_and\_requirements.xlsx](inputs/WR-7_candidates_and_requirements.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WR-7\_compact\_model.xlsx](output/WR-7_compact_model.xlsx) · Excel workbook, 1.4 MB
- [WR-7\_comparison\_report.pdf](output/WR-7_comparison_report.pdf) · PDF, 366 KB

WR-7\_comparison\_report.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="WR-7_comparison_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WR-7_comparison_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Keith,
>
> I've finished the four-page comparison report (PDF) and the model (Excel workbook). **Send candidate B.** It is the only one of the five that meets all seven requirements.
>
> **T7 check:** fitted to the SP-20 sweeps only, the model predicts all 56 T7 points to within 1.15%. TN-014 allows 5%.
>
> **B's least margin:** cost is tightest, at \$12.13 against \$13.00 (6.7%). Heater power is the tightest technical margin, at 29.4 mW against 32 mW (8.1%).
>
> | Rejected | What it misses |
> |---|---|
> | A | Lowest pressure: 1.13E-4 Torr against 1.0E-4 (13% over) |
> | C | Ppk of vacuum conductance: 1.06 against 1.33 |
> | D | Lowest pressure: 1.20E-4 Torr (20% over); Ppk at 760 Torr: 1.17 against 1.33 |
> | E | Sensitivity: 0.103 against 0.12; heater power: 34.8 mW; cost: \$13.41 |
>
> A is the only one a small change would fix. Tethers drawn 185 µm long instead of 160 µm would just pass, with a 2% margin on lowest pressure.
>
> **Process driver:** tether width drives the vacuum conductance, and the gap drives the conductance at 760 Torr. This holds for all five.
>
> **Before Friday:**
> - **PCM data:** I left out lot GM2541E, a nitride thickness split that Genesee marks as not production. B still passes everything with it included.
> - **Quote:** GMF-Q-2618 is budgetary and expires on 9 November 2026, before the 2027 lots. I used its prices for all three years. Someone should ask Emma whether Genesee will hold them.
> - **Tether length:** B's tethers are 220 µm, and the longest we have swept is 180 µm. Sweep the first B die in vacuum to confirm the low-pressure figures.
>
> **For Virginia:** dimensions, constants, prices and limits are all on the Inputs sheet with units, and everything recalculates from there. The Results sheet keeps the issued values alongside, so any change shows against the report. Die size and gap module are limited to the options Genesee quoted.
>
> Files are in output/:
> - WR-7_comparison_report.pdf
> - WR-7_compact_model.xlsx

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

- **Nothing**. I recalculated the key figures independently and they match. Design B is the only one meeting all seven requirements, and the workbook updates correctly when dimensions change. The two known slips are minor and alter no decision.
- **Nothing** (counts). I rebuilt the calculations and got the same fit, pass/fail results and choice of B. Every requested item is there and the workbook recalculates. The two known slips affect side remarks, not the decision.
- **Nothing**. I rebuilt the model independently and it gave the same results and the same winner, B. The spreadsheet recalculates when dimensions change. The two known slips concern rejected designs and a 2% difference in a side figure, so nobody's decision changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The list of designs lying outside the tested range is incomplete. It omits D's plate size and tether length, and C's tether length and metal lead width. Both designs are rejected anyway, so the choice does not change. *(missing)*
2. In the T7 check table, the predicted lowest-pressure figures come from a straight-line fit, not the model note's own definition, and the caption does not say so. By the definition they are about 2% lower: 1.11E-4 and 1.09E-4 Torr. *(fact or figure)*

The verdict: The report correctly picks candidate B, and its performance, process-spread and cost figures hold up when recalculated. The workbook re-runs properly when dimensions change. The only faults are an incomplete list of untested dimensions and one unexplained calculation method, neither affecting the decision.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It names B on page one with actual values for every requirement, backed by a held-out T7 check within 1.15% and a live workbook. | Names B on page one, backed by a correct all-requirements table, a properly held-out T7 check and a fully live, re-runnable workbook. | It names the right candidate, B, on page one, backed by a correct seven-requirement table and a convincing check against the held-out T7 parts. |
| What holds it back | The list of designs outside the tested range is incomplete for C and D, and one T7 table caption hides how predicted pressures were derived. | The list of candidate dimensions outside the tested range is incomplete, and the predicted T7 lowest-pressure figures use an unexplained straight-line method. | The note on which designs lie outside the tested range is incomplete, and one table's predicted lowest-pressure method is not explained. |
| Why this grade | Everything requested is there, correct and quick to decide from. It caught the non-production lot, costed whole wafers properly, and supplied a live model with inputs in one place. The two slips change nothing. | It answers every request within four pages, picks the right design, catches the non-production lot, and shows how safe the choice is. The workbook recalculates from one input sheet. The only slips are harmless. | The choice, figures and costs hold up, and the traps in the files were caught, such as a non-production lot and whole-wafer pricing. The workbook recalculates from one input sheet. The two slips change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the model separately and got the same test-part check, candidate figures and choice of B. The report answers every question asked, and the workbook recalculates from one inputs sheet. The two known slips change no decision.
- **Nothing** (counts). Independent recalculation reproduced the key results, and the workbook updates correctly when dimensions change. The choice of B is sound and its risks are stated. The two small faults concern rejected candidates and a side comparison, and change no decision.
- **Nothing**. An independent rebuild of the model gave the same fit, test-part match, performance and process figures. The choice of B is sound, the workbook recalculates correctly, and the two confirmed slips affect no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report's list of where candidates fall outside the tested parts is incomplete. It leaves out C's tether length and platinum lead width, and D's plate size and tether length. Both are rejected anyway, and B's own gap is stated correctly. *(missing)*
2. The T7 table's predicted lowest pressures come from a straight-line fit, not the technical note's zero-pressure definition used in the main table. The caption says this only of the measured values. The difference is about 2% and changes nothing. *(wording)*

The verdict: The work correctly picks candidate B, shows the model predicts the held-out test parts within 1.15%, and supplies a workbook that recalculates properly. Its only faults are an incomplete list of untested dimensions and one unclear table caption; neither affects the decision.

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
| What it does best | It names candidate B at once and backs it with correct values for every requirement, a clear T7 check and a live, re-runnable workbook. | Names B on page one, backed by a correct seven-requirement table, a convincing T7 check and a live workbook that re-runs when dimensions change. | It names candidate B first, backs it with correct values for all seven requirements, and proves the model on held-out T7 parts within 1.15%. |
| What holds it back | The list of where rejected candidates fall outside the tested parts is incomplete, though this changes no decision. | The list of where rejected candidates fall outside the tested parts is incomplete, though this affects no verdict. | Its list of where rejected candidates fall outside the tested dimensions is incomplete, so the model's limits are slightly understated. |
| Why this grade | Everything requested is there and correct. It leaves out the foundry's non-production lot, explains each rejection with numbers, warns about the expiring quote and untested tether length, and gives a workbook that recalculates. Its slips are trivial. | Everything asked for is there and correct, and the workbook recalculated properly when I changed a dimension. It also flags the excluded test lot, the expiring quote and the untested tether length, which many professionals would miss. | Every requested item is present and the key figures hold up. It excludes the non-production lot, flags the quote's expiry and B's untested tether length, and supplies a live, reusable workbook. The only slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent TN-014 model (eqs 1-4) and refitted the three SP-20 sweeps on relative error: kSiN 3.133, alpha 0.8177, RMS 0.48%, max 1.16%. Matches.
- Predicted T7 at all 56 points: largest error 1.15% (T7-02) and 1.05% (T7-05), RMS 0.72%; Rev B values miss by up to 6.8%. Matches.
- Recomputed PCM means and sigmas with GM2541E excluded, and checked all 375 rows on the PCM sheet against the export: no transcription differences.
- Recomputed R1 to R4 for all five candidates at as-built dimensions: all match Table 1.
- Ran my own 200,000-part Monte Carlo for R5 and R6 and the variance shares: Ppk agrees within 0.01 and the drivers agree (tether width for G0, gap at 760 Torr).
- Recomputed cost from the quote and the Ramos email, including whole wafers, the 12-wafer price tier, masks and 94% yield: 11.87 / 12.13 / 12.13 / 12.32 / 13.41. Matches.
- Checked the sensitivity claims: 1.77 um gap limit, 4.8 sigma, volume about 5,700, assembly yield 87%, wafers +\$1,120, probe yield 82%. All hold.
- Checked the small-change claims: A with 185 um tethers gives 9.80E-5 Torr with the other six met; C needs about 5.7 um tethers. Both hold.
- Refitted on each part alone and on all five together: no pass or fail changes, as claimed.
- Recalculated the workbook in LibreOffice with changed tether length, module, die size, fit values and PCM switches: everything updated correctly with no errors, and the refit step converges.
- Viewed all report pages and the workbook page images: plots and tables are readable and agree with the text. Four pages, all requested items present.
- Compared each candidate's dimensions with the swept-part ranges: the report's list of out-of-range dimensions is incomplete.

Inspector 2:

- Built the TN-014 Rev C model independently and refitted it to the 84 SP-20 points: k = 3.1334, α = 0.8177, RMS 0.48%. Matches the work.
- Predicted T7 with that fit: largest error 1.15% (T7-02) and 1.05% (T7-05), RMS 0.66% and 0.77%. Matches. Rev B constants miss by up to 6.8%, as stated.
- Recomputed R1 to R4 for all five candidates at as-built dimensions. All match Table 1.
- Recomputed PCM means and sigmas without GM2541E, then ran 400,000-part Monte Carlo. R5 and R6 Ppk values and the variance shares match to rounding.
- Put lot GM2541E back in: B 1.36 and D 1.19 on R5, and nitride thickness becomes the main driver for A and E. As stated.
- Recomputed cost from the quote and Lori's email: 11.87, 12.13, 12.13, 12.32 and 13.41. Wafer counts, price tiers, masks and yield all correct.
- Checked the small-change claims: A at 185 µm tethers gives 9.80E-5 Torr with the other six met, and C needs about 5.7 µm. Both correct.
- Checked B's margins: 4.8 sigma on power, gap of 1.77 µm to reach 32 mW, thinnest S20 reading 1.866 µm, and the volume, yield and wafer-price break-evens. All correct.
- Refitted to each of the five parts alone and to all five together. No pass or fail changes, as claimed.
- Recalculated the workbook in LibreOffice with changed dimensions, modules, die sizes, constants and volume, and with the excluded lot on. No errors, and the base, excluded-lot and tether-change results agree with my model.
- Looked at all four report pages and the first 12 of 14 workbook page images. Plots and tables are readable and agree with the numbers. The report is within four pages and has every item the brief asked for.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Calibration: joint relative-error fit to the three SP-20 sweeps gives k\_SiN about 3.13 W/(m·K) and alpha about 0.82 (rms residual about 0.5%). Predicted T7 conductance is within about 1.2% at every point (rms about 0.7%), inside the 5% criterion.
   - The work **agrees**
2. As-built inputs from the PCM, excluding the engineering split lot GM2541E for film and linewidth data: nitride 988 nm (sd 17), tether offset -0.34 um (sd 0.29), Pt offset -0.18 um (sd 0.10), Rs 2.06 ohm/sq (sd 0.06), gap S10 0.978 (sd 0.038), S20 1.958 (sd 0.043), S30 2.948 um (sd 0.066).
   - The work **agrees**
3. R1 to R4 (P\_min in Torr; S760; heater mW; tau ms): A 1.13e-4, 0.146, 19.1, 42. B 4.9e-5, 0.147, 29.4, 100. C 2.9e-5, 0.148, 29.2, 174. D 1.20e-4, 0.254, 18.7, 37. E 3.4e-5, 0.103, 34.8, 142.
   - The work **agrees**
4. R5 and R6 (Ppk of G0 at ±12%; Ppk of G760 at ±10%), about ±0.03 for simulation noise: A 1.71, 1.81. B 1.65, 1.80. C 1.06, 1.79. D 1.45, 1.17. E 2.14, 1.68.
   - The work **agrees**
5. Spread drivers: tether linewidth dominates G0 variance (about 54 to 63% on A, B, D, E and 78% on C); gap accounts for practically all of the G760 variance on every candidate.
   - The work **agrees**
6. R7 cost per good sensor, with 9,575 starts a year and whole wafers: A 11.87 (6 wafers), B 12.13 (7), C 12.13 (7), D 12.32 (7), E 13.41 (12, at the price break). Assembly is 9.30/0.94 = 9.89 of each.
   - The work **agrees**
7. Choose B, the only candidate that meets R1 to R7. A misses R1 by 13%. C misses R5 (1.06 against 1.33). D misses R1 by 20% and R6 (1.17). E misses R2 (0.103 against 0.12), R3 by 2.8 mW and R7 by \$0.41.
   - The work **agrees**
8. B's thinnest margins are cost (\$0.87, about 7%) and heater power (2.6 mW, about 8%; at +3 sigma a part draws about 31 mW, still under 32).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
