# Calculate clinic numbers for HUB-HD trial

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16246

> **O\*NET task:** Calculate sample size requirements for clinical studies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how many dialysis clinics a cluster-randomized infection trial needs, using a year of clinic data, and write the protocol's sample size section. |
|:---|:---|
| Employer (invented) | Chisholm Kidney Care, Wichita, KS |
| To hand over | Excel calculation workbook and one-page Word protocol section |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **20 minutes**, so 96.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Aisha Vasquez <aisha.vasquez@chisholmkidneycare.com>  
> **To:** Ravi Perkins <ravi.perkins@chisholmkidneycare.com>  
> **Cc:** Piotr Walsh <piotr.walsh@chisholmkidneycare.com>  
> **Date:** Monday, June 8, 2026, 8:10 AM  
> **Subject:** HUB-HD sample size, due noon Wednesday
>
> Ravi,
>
> The HUB-HD steering committee meets Thursday and will decide how many clinics to randomize. I need the sample size from you by noon Wednesday. The synopsis, the June 2 minutes, Tammy's baseline extract and our work instruction (WI-BST-012) are attached. Follow the work instruction to the letter.
>
> Two files:
>
> **1. HUB-HD_sample_size.xlsx**, the calculation workbook. It must contain:
>
> - The planning values from Tammy's extract, eligible clinics only, with the count of clinics excluded by reason.
> - The planning case agreed on June 2: clinics per arm and in total.
> - The full grid, clinics to randomize per arm: reductions of 30, 35 and 40%; 12, 18 and 24 months; 80 and 90% power; k as estimated, 0.25 and 0.50. Mark every cell that needs more clinics than we have eligible.
> - The supply case, 40 clinics randomized to each arm: power for a 35% reduction, and the smallest reduction detectable with 80% and with 90% power, at 12, 18 and 24 months. Use the estimated k.
>
> Use live formulas throughout. Piotr will QC it by changing inputs and watching the results move. A pasted number will come back to you.
>
> **2. HUB-HD_section_9-2.docx**, the text of protocol section 9.2, ready to drop into the protocol. One page at most. Give the planning case, how the number moves with k, and what 40 clinics per arm would buy us. Walter and the other clinicians will read this one, and he checks numbers, so every figure in it must match the workbook.
>
> I don't want a cover memo.
>
> Aisha
>
> Aisha Vasquez  
> Director, Biostatistics  
> Clinical Research Division, Chisholm Kidney Care  
> Wichita, KS

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HUB-HD\_baseline\_extract\_DR-26-0419.xlsx](inputs/HUB-HD_baseline_extract_DR-26-0419.xlsx) · Excel workbook, 55 KB
- [HUB-HD\_design\_meeting\_minutes\_2026-06-02.docx](inputs/HUB-HD_design_meeting_minutes_2026-06-02.docx) · Word document, 39 KB
- [HUB-HD\_protocol\_synopsis\_v0.6.docx](inputs/HUB-HD_protocol_synopsis_v0.6.docx) · Word document, 39 KB
- [WI-BST-012\_Sample\_Size\_Calculations\_rev4.pdf](inputs/WI-BST-012_Sample_Size_Calculations_rev4.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HUB-HD\_sample\_size.xlsx](output/HUB-HD_sample_size.xlsx) · Excel workbook, 111 KB
- [HUB-HD\_section\_9-2.docx](output/HUB-HD_section_9-2.docx) · Word document, 39 KB

HUB-HD\_section\_9-2.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HUB-HD_section_9-2.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Aisha,
>
> The workbook and the section 9.2 text (one page) are done. **The planning case needs 46 clinics per arm, 92 in total.** That is for a 35% reduction, 90% power and 18 months, with k estimated at 0.344.
>
> **For Thursday**
> - **Caps:** The planning case needs six more intervention clinics than the 40 the supplier has committed caps for. Harold's new quote would take about six weeks.
> - **40 clinics per arm:** The estimated k is used throughout this table.
>
> | Intervention period | Power for a 35% reduction | Smallest reduction detectable, 80% power | Smallest reduction detectable, 90% power |
> |---|---|---|---|
> | 12 months | 75.9% | 36.6% | 41.6% |
> | 18 months | 86.5% | 32.3% | 36.8% |
> | 24 months | 91.8% | 29.8% | 34.0% |
>
> - **24 months:** At this length the 35% reduction with 90% power needs only 38 clinics per arm. That fits the committed caps.
> - **Clinics:** 99 of the 131 clinics are eligible, so the planning case leaves only seven spare if any decline.
> - **k:** At k = 0.25 the planning case needs 38 per arm. At 0.50 it needs 63, which is more clinics than we have. It stops fitting once k passes about 0.38, not far above our estimate.
> - **Grid:** 20 of the 54 cells need more clinics than are eligible, and they are marked. I compared the total for both arms with the 99.
>
> **How I counted exclusions**
> - Some clinics fail more than one criterion. The workbook shows every failure, and also counts each of the 32 excluded clinics once, under the first criterion it fails in synopsis order.
> - Wichita Midtown (1385) is out only because it was shut in July 2025 and reported 11 of 12 months. I applied the criterion as written.
>
> **For Piotr**
> - All inputs are on the Assumptions sheet, and Tammy's data are included unchanged.
> - I changed inputs and data in five test runs, and the results matched a separate calculation each time.
> - The preparer and QC lines are blank for signature, and WI-BST-012 requires the QC signature before the number leaves the group.
> - The Text_figures sheet lists the calculated figures and planning inputs quoted in section 9.2. The Word text does not update itself, so use that list if an input changes.
>
> Files are in output/:
> - HUB-HD_sample_size.xlsx
> - HUB-HD_section_9-2.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the clinic numbers, the full grid and the 40-clinic results from the raw data, and all match the protocol text. The zero appears only on a cross-reference sheet when untested planning values are entered.
- **Nothing** (the middle answer). I recalculated the clinic counts from the raw data and all match; the protocol page agrees with the workbook. The zero appears only on an extra cross-reference sheet, for trial settings nobody asked for, and the main results still update correctly.
- **Nothing**. I recalculated the clinic counts, power and detectable reductions from the raw data, and all matched. The protocol page agrees with the workbook. The zeros appear only on a cross-reference sheet, for cases nobody agreed to plan on.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Calculate the clinics at the lower and higher k directly from the planning inputs, point the four quoted figures to those results, and test with values outside the grid.
- **20 minutes** (counts). Calculate the four lower-k and higher-k clinic numbers directly from the planning inputs instead of looking them up in the grid, add a check on them, and test with off-grid values.
- **20 minutes**. Calculate the four lower- and higher-k clinic numbers directly from the planning inputs instead of looking them up in the grid, add a check on them, and test with off-grid values.

**Confirmed mistakes**

Mistakes that matter:

1. If the planning reduction, power or trial length is changed to a value outside the grid, the sheet of figures for the protocol text shows 0 clinics for the lower and higher k, while the checks still say all pass. It should calculate them or flag the gap. *(does not work)*

The verdict: The clinic numbers, power figures and one-page protocol text are all correct and match each other. One weakness: four lines in the workbook drop to zero, without a clear warning, when a reviewer tries planning inputs outside the preset grid.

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
| What it does best | The planning numbers are right, follow the work instruction's rounding and k method exactly, and run live from raw clinic data to the protocol text. | Every planning value, grid cell and power figure is correct, runs on live formulas, and matches the one-page protocol text exactly. | Every sample size I recalculated from the raw extract matched, and the one-page protocol text agrees with the live workbook throughout. |
| What holds it back | Changing the planning case to a value outside the grid makes the text-figures sheet show 0 clinics while the overall check still says all pass. | Changing the planning case to an off-grid value makes the text-figures sheet show 0 clinics for other k values, while checks still pass. | Changing the planning case to an off-grid value makes the protocol-figures sheet show 0 clinics for lower and higher k, while checks still pass. |
| Why this grade | I recomputed the key inputs from the raw data and they match. Both files do everything asked, and the one-page text agrees with the workbook. The one real fault appears only when testing unusual inputs. | I recalculated the planning values and all 54 grid results from the raw data and they matched. The protocol page is clear and complete. The one real fault appears only when testing values nobody asked for. | The clinic numbers are right, follow the work instruction and trace back to the raw data. Clinicians can read the protocol page. The one real fault appears only when testing unusual inputs and affects no delivered figure. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. An independent recalculation from the raw data gave the same clinic numbers throughout, and the protocol page matches the workbook. The one fault appears only with planning values nobody asked for, and shows an obviously wrong zero.
- **Nothing** (the middle answer). I recalculated the eligible clinics, planning values and whole grid from the raw data, and all matched. The protocol page agrees with the workbook. The zero appears only in a helper list, for planning values nobody has asked for.
- **Nothing**. I recalculated the clinic numbers, grid and 40-clinic results from the raw data and all matched. The protocol page agrees with the workbook. The zero-clinics fault appears only for untested planning values and is obvious when seen.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Make the four lower-k and higher-k clinic figures calculate directly from the planning inputs instead of looking them up in the grid, then test with off-grid values.
- **20 minutes** (counts). In the Text\_figures sheet, calculate the four lower-k and higher-k clinic numbers directly from the planning inputs instead of looking them up in the grid, then test with off-grid values.
- **20 minutes**. Make the four clinic numbers at lower and higher k calculate directly from the planning inputs instead of looking them up in the grid, then test with off-grid values.

### Confirmed mistakes

Mistakes that matter:

1. If the planning reduction, power or trial length is changed to a value outside the grid, the list for updating the protocol shows 0 clinics at the lower and higher k, while the checks still say all pass. It should calculate the number or warn. *(does not work)*

The verdict: The sample size, full grid and 40-clinic results are all correct, and the one-page protocol text matches the workbook. One weakness: four cells in the list of quoted figures drop to zero, without a clear warning, when planning inputs move off the grid.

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
| What it does best | Every requested number is right, follows the work instruction exactly, and traces through live formulas to the raw clinic data. | Every requested number is correct, follows the work instruction, runs on live formulas, and matches a clear one-page protocol section. | Every requested number is right under the work instruction, traceable through live formulas, and matches the one-page protocol text exactly. |
| What holds it back | Changing the planning case to a value outside the grid makes two protocol-text figures read 0 while the checks still pass. | Changing the planning case to a value outside the grid shows 0 clinics in the protocol figures list, while the checks still pass. | Changing the planning case to off-grid values makes the protocol figures list show zero clinics at other k values, while checks still pass. |
| Why this grade | I recalculated the planning values, all 54 grid cells and the 40-clinic results, and all matched. The protocol page is clear, complete and fits one page. The one fault appears only when inputs move outside the agreed options. | My own recalculation matched the eligible clinics, the planning values and all 54 grid results. The protocol text is usable as it stands. The one real fault appears only with unusual input changes and affects no delivered figure. | I recalculated the planning values, full grid and 40-clinic power from the raw data, and all matched. The protocol page is clear and usable. The one real fault appears only when inputs move outside the agreed options. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Eligibility re-derived in Python from the raw extract: 99 of 131 eligible. Failures by criterion 5/7/3/7/17/6 and first-reason counts 5/7/3/1/10/6 all match the workbook.
- Planning values recalculated per WI-BST-012 section 4: 443 BSIs, 609,625 CVC-days, rate 0.7267 per 1,000, harmonic mean 5,357.36, k 0.3442. All match.
- Planning case recalculated by Hayes and Bennett with one extra cluster and two-step rounding: 42.38 becomes 43, then 46 per arm, 92 in total. Matches.
- All 54 grid cells recalculated and all match. The 20 cells where both arms together exceed 99 clinics are the ones marked.
- Supply case recalculated with 38 clinics per arm at analysis: power 75.9/86.5/91.8%, detectable reduction 36.6/32.3/29.8% at 80% power and 41.6/36.8/34.0% at 90% power. All match.
- Largest k at which the planning case fits 99 clinics: 0.3848 in the workbook. My scan agrees, and the text's 0.38 is right.
- Data\_Notes, Data\_Clinics and Data\_Monthly compared cell by cell with the extract: identical.
- Searched for pasted numbers: the only typed numbers outside the data sheets are inputs on Assumptions and row labels on Grid\_calc.
- Recalculated in LibreOffice after changing eligibility limits, planning inputs, loss, evaluable share, supply, k and raw data: results moved as they should, with no errors and checks passing.
- Section 9.2 checked figure by figure against the workbook and WI-BST-012 section 6.1: all figures match, the required elements are present, and it fits on one page.
- Message figures and claims checked against the workbook, minutes and extract, including seven spare clinics, 38 per arm at 24 months, six extra caps and clinic 1385: all correct. The claim of five test runs cannot be verified from the files.
- Page images of the main results sheets and section 9.2 viewed: readable, nothing overlapping, marking visible.

Inspector 2:

- Recomputed eligibility from the raw extract: 131 clinics, 32 excluded, 99 eligible. Counts by criterion (5/7/3/7/17/6) and by first reason (5/7/3/1/10/6) match.
- Recomputed planning values per WI-BST-012 4.2-4.4: 443 BSIs / 609,625 CVC-days = 0.72668 per 1,000, harmonic mean 5,357.36, k = 0.34420. All match.
- Planning case by Hayes and Bennett with the extra cluster and two-step rounding: 42.385 -> 43 -> 46 per arm, 92 in total. Matches.
- Recomputed all 54 grid cells and the 20 that need more than 99 clinics. All match, and the marks are on the right cells.
- Supply case (38 per arm at analysis): power 75.9/86.5/91.8%; detectable reduction 36.6/32.3/29.8% (80% power) and 41.6/36.8/34.0% (90% power), solved independently. All match.
- Largest k at which the planning case fits: 0.3848, quoted as 0.38. Correct.
- Compared the three data sheets with the original extract: identical.
- Scanned for pasted numbers: the only constants outside the data sheets are the inputs on Assumptions and the row numbers on Grid\_calc.
- Changed 12 inputs one at a time and recalculated in LibreOffice: planning case, grid and supply case all moved with no error values. Four Text\_figures cells fell to 0 when the planning reduction, power or period was set to a value not on the grid.
- Checked every figure in section 9.2 and message.md against the workbook: all match. Section 9.2 fits on one page and covers the items in WI-BST-012 6.1-6.3.
- Viewed the section 9.2 page and the main workbook sheet images: readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Eligible clinics: 99 of 131 (32 excluded). Clinics failing each criterion, overlapping: home-only 5, first treatment after 1 Apr 2024 7, closed 3, fewer than 12 months reported 7, under 2,500 CVC-days 17, other infection-prevention study 6. Applied in that order: 5, 7, 3, 1, 10, 6.
   - The work **agrees**
2. Planning values from eligible clinics: 443 BSIs over 609,625 CVC-days = 0.7267 per 1,000 CVC-days; harmonic mean 5357 CVC-days per clinic-year, so 7232 evaluable CVC-days over 18 months (x 1.5 x 0.90).
   - The work **agrees**
3. Between-clinic k = 0.344: sample variance of clinic rates 0.1982 minus Poisson variance 0.1356 (rate / harmonic mean) = 0.0626; square root divided by the pooled rate.
   - The work **agrees**
4. Planning case (35% reduction, 18 months, 90% power, two-sided 5%, Hayes-Bennett unmatched with +1): 42.38, so 43 clinics per arm at analysis; 43/0.95 rounds up to 46 randomized per arm, 92 in total, within the 99 eligible and above the 40 covered by the cap supply.
   - The work **agrees**
5. Grid, clinics randomized per arm at 12/18/24 months. 90% power: estimated k 30%: 84/64/53; 35%: 59/46/38; 40%: 45/34/29. k 0.25 30%: 73/53/44; 35%: 53/38/31; 40%: 39/29/24. k 0.50 30%: 108/88/77; 35%: 76/63/55; 40%: 57/47/42.
   - The work **agrees**
6. Grid, 80% power: estimated k 30%: 63/48/40; 35%: 45/34/29; 40%: 34/26/23. k 0.25 30%: 55/40/33; 35%: 39/29/24; 40%: 30/23/18. k 0.50 30%: 80/66/58; 35%: 57/47/42; 40%: 44/35/31. Any cell of 50 or more per arm needs more than the 99 eligible clinics and is marked (20 of 54 cells).
   - The work **agrees**
7. Supply case, 40 randomized per arm (38 at analysis): power for a 35% reduction is 75.9% at 12 months, 86.5% at 18 months, 91.8% at 24 months.
   - The work **agrees**
8. Supply case, smallest detectable reduction at 80% / 90% power: 12 months 36.6% / 41.6%; 18 months 32.3% / 36.8%; 24 months 29.8% / 34.0%. The planning case at 24 months needs 38 randomized per arm, which fits the 40-clinic supply.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
