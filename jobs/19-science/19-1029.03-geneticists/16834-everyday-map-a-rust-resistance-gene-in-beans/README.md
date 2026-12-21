# Map a rust resistance gene in beans

[All jobs](../../../README.md) › [Science](../../README.md) › [Geneticists](../README.md) › everyday assignment for O\*NET task 16834

> **O\*NET task:** Evaluate genetic data by performing appropriate mathematical or statistical calculations and analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze greenhouse and DNA marker data from bean crosses to show how rust resistance is inherited, where the gene lies, and how reliable marker selection would be. |
|:---|:---|
| Employer (invented) | Perrine Seed Group, Twin Falls, ID |
| To hand over | Excel analysis workbook and Word report with linkage map |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Dr. Lars Padilla, Contract Genetics Services, Perrine Seed Group, Twin Falls, Idaho (lars.padilla@perrineseedgroup.com)  
> **From:** Marilyn Begay, Director of Variety Development, Snake Plain Bean Improvement Association, Rupert, Idaho  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Analysis of rust resistance data, SPB-R14 crosses (Service Agreement PSG-26-014)
>
> Dear Dr. Padilla,
>
> Our greenhouse work on the rust resistance in SPB-R14 is complete, and I am writing to request the statistical analysis provided for in our agreement. The data are attached.
>
> Please determine the following.
>
> 1. Whether resistance is inherited as a single dominant gene. Please test every segregating generation in both crosses, and the two crosses together where that is justified.
> 2. Where the gene lies on Pv04. We need the order of the markers and the gene, with recombination fractions, LOD scores and Kosambi distances, and the closest usable marker on each side.
> 3. Which F2 plants have recombined between the gene and either of those two markers. We will keep the F3 seed of these plants.
> 4. What the cross with Mexico 309 tells us about Ur-5, including the largest recombination fraction between the two genes that the result still allows at 95% confidence.
>
> In June we will genotype F2 seedlings from new crosses with SPB-R14 at the two flanking markers, keeping only those homozygous for the SPB-R14 allele at both. Please state what proportion of the seedlings we keep should be expected not to be homozygous resistant.
>
> Kindly send an Excel workbook containing the calculations, and a report in Word of no more than three pages, with the linkage map as a figure. The report will go to the breeders at our three cooperating programs, who will order markers from it.
>
> I would be grateful to have both by Friday, March 27.
>
> Yours sincerely,
>
> Marilyn Begay  
> Director of Variety Development  
> Snake Plain Bean Improvement Association
>
> Attachments:
> - SPBIA_rust_reaction_data_2025-26.xlsx
> - Protocol_GH-12_bean_rust_scoring.docx
> - TVG-25-1187_genotyping_report.pdf
> - TVG-25-1187_genotypes.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Protocol\_GH-12\_bean\_rust\_scoring.docx](inputs/Protocol_GH-12_bean_rust_scoring.docx) · Word document, 38 KB
- [SPBIA\_rust\_reaction\_data\_2025-26.xlsx](inputs/SPBIA_rust_reaction_data_2025-26.xlsx) · Excel workbook, 25 KB
- [TVG-25-1187\_genotypes.csv](inputs/TVG-25-1187_genotypes.csv) · CSV table, 13 KB
- [TVG-25-1187\_genotyping\_report.pdf](inputs/TVG-25-1187_genotyping_report.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SPB-R14\_rust\_analysis.xlsx](output/SPB-R14_rust_analysis.xlsx) · Excel workbook, 139 KB
- [SPB-R14\_rust\_report.docx](output/SPB-R14_rust_report.docx) · Word document, 184 KB

SPB-R14\_rust\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SPB-R14_rust_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SPB-R14_rust_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Begay,
>
> The three-page report, with the linkage map as Figure 1, and the Excel workbook of calculations are ready.
>
> 1. **Inheritance.** Resistance is inherited as a single dominant gene. Every segregating generation in both crosses fits. Pooling the two crosses is justified; pooled F2 is 240 resistant to 83 susceptible (P = 0.77), and the pooled backcross to the susceptible parents is 68 to 69 (P = 0.93).
>
> 2. **Position.** The gene lies on Pv04 between SPB04-0247 and SPB04-0293, and these are the two markers to order. Marker order, with all LOD scores and distances, is in Table 3.
>
> | Marker | Recombination with gene | LOD | Kosambi distance |
> |---|---|---|---|
> | SPB04-0247 | 2.1% | 63.8 | 2.1 cM |
> | SPB04-0293 | 1.5% | 67.3 | 1.5 cM |
>
> 3. **Recombinants.** Please keep F3 seed of SR1-001, 037, 049, 050, 057, 064, 076, 105, 116, 133 and 164. All are firm except SR1-001.
>
> 4. **Ur-5.** All 408 F2 plants from the Mexico 309 cross were resistant, so the two genes are not independent. The result still allows up to 17.1% recombination between them (95% confidence). The gene may be Ur-5 or a separate linked gene, and should not yet be called Ur-5.
>
> 5. **June selection.** About 0.06% of the seedlings you keep, or 1 in about 1,600, should be expected not to be homozygous resistant. Sample mix-ups and calling errors are not included in that figure and may be the larger risk.
>
> **Before anyone orders or discards seed**
> - **Test the susceptible parents first.** Each program should type its own susceptible parent at both markers. Only SPB-P208 is known to differ from SPB-R14; SPB-GN31 was never genotyped.
> - **Do not order SPB04-0366.** The laboratory could not separate its heterozygotes, so I left it off the map.
> - **Recheck SR1-001.** Its markers and its family disagree, and a DNA mix-up is at least as likely as a true double recombinant. Typing about ten of its F3 plants at both markers would settle it. I kept it in the estimates; without it they are 1.8% and 1.2%, and the marker order is unchanged.
>
> **Two questions for you**
> - Was the F1 of SPB-R14 / Mexico 309 confirmed as a true hybrid? The pedigree sheet does not say, and I assumed it was. If it was not, the Ur-5 result does not stand.
> - Can the plant or plants graded 3,4 in flat T-18 be progeny-tested? If one was really susceptible, the 17.1% limit rises to 21.5%.
>
> The 95% limits on the map distances and the multipoint check of gene order were computed outside the workbook. They are entered there as values and marked in blue.
>
> Yours sincerely,
>
> Lars Padilla  
> Contract Genetics Services, Perrine Seed Group
>
> Files are in /work/output:
> - SPB-R14_rust_report.docx
> - SPB-R14_rust_analysis.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four questions and the June question are answered. The counts and the list of recombined plants match the original data when redone. The one doubtful plant is clearly flagged, and the marker advice is safe to order from.
- **Nothing** (counts). Every question is answered within three pages. The plant counts, recombinant list, Ur-5 limit and June proportion agree with the source data when rechecked. Doubtful plants and the unreliable marker are clearly flagged for the breeders.
- **Nothing**. Every question is answered. My recheck from the raw data matched the recombinant plants, the 17.1% limit and the June figure. The doubtful plant and unreliable marker are flagged, and breeders can order markers from the report.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work answers every question correctly: one dominant gene, its place on the chromosome, the two markers to order, the eleven recombinant plants, the Ur-5 limit and the June risk. Recalculating from the raw data gave the same figures, and doubtful points are flagged honestly.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every question gets a correct, traceable answer, and the report rejects the unreliable marker and refuses to call the gene Ur-5 too early. | Every question gets a correct, checkable answer, and the report refuses to call the gene Ur-5 when the data still allow 17.1% recombination. | Every question gets a correct, traceable answer, and breeders are told exactly which two markers to order, which alleles to keep and what to check first. |
| What holds it back | The layout leaves large blank areas, and the section on the Mexico 309 cross is dense for breeders who are not statisticians. | Some steps, such as the multipoint likelihoods and confidence limits, were run outside the workbook and pasted in, and the text is dense for breeders. | Some mapping checks and confidence limits were run outside the workbook and pasted in, and the report is dense with uneven page space. |
| Why this grade | All the questions are answered correctly with live calculations. It also flags a suspect plant, warns breeders to check their own parents before ordering markers, and limits its claims, which many professionals would not do. | All the requested answers are right and easy to find. It catches the suspect plant, rejects the faulty marker, warns breeders to test their own parents first, and backs the figures with live calculations. | The plant counts I rechecked match the raw data. It avoids the unreliable marker, flags one suspicious plant, refuses to overclaim that the gene is Ur-5, and gives breeders practical ordering advice within three pages. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All the questions are answered correctly. I recounted the plant counts and the list of recombinant plants from the raw data and they match. The report fits three pages, and the doubtful plant and assumptions are clearly flagged.
- **Nothing** (counts). All five questions are answered. My recalculation from the raw data gave the same counts, marker distances, recombinant plants and risk figures. The doubtful plant and the untested parents are clearly flagged, and the report fits three pages.
- **Nothing**. Recalculating from the raw data gave the same ratios, map distances, recombinant plants, Ur-5 limit and June figure. The report answers every question within three pages and clearly flags the one doubtful plant and the assumptions.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work answers every question correctly: one dominant gene, its place between two markers, the eleven plants to keep, the Ur-5 limit and the June error rate all hold up when recalculated. It flags the doubtful plant and untested parents; nothing found is wrong.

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
| What it does best | Answers every question correctly with live calculations, and flags the suspect plant, the unreliable marker and the untested parent before anyone orders. | Every question gets a correct, checkable answer, with the doubtful plant SR1-001, the unreliable marker and the limits of the Ur-5 result handled honestly. | Every question gets a correct, traceable answer, with the suspect plant SR1-001, the unreliable marker and the limits of the Ur-5 result clearly flagged. |
| What holds it back | The suspect plant SR1-001 stays in the headline distances, and the confidence limits and multipoint check were run outside the workbook. | Confidence limits and the multipoint order check were run outside the workbook and pasted in as values, and the report text is dense for breeders. | The confidence limits and multipoint order check were run outside the workbook and pasted in, and the report's statistics are dense for breeders. |
| Why this grade | All questions are answered correctly within three pages, with traceable calculations. It also warns breeders about a bad marker, a possible sample mix-up and untested parents, which many professionals would miss or mention only in passing. | All five answers hold up against the raw data, including the full list of eleven recombinant plants. It also warns breeders to test their own parents before ordering markers, which many professionals would miss. | All the requested answers are right and usable: the inheritance tests, map, eleven recombinant plants, Ur-5 limit and June error rate. It also warns breeders to test their own parents before ordering markers, which many professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the F2, backcross and F2:3 family classes from the greenhouse workbook under GH-12 (133:51, 107:32, 39:33, 29:36, 44:84:47). All counts, chi-squares, P values and heterogeneity tests match.
- Re-estimated every two-point r, LOD, Kosambi distance and 95% limit by maximum likelihood from the raw CSV. All match Table 3 and the TwoPoint sheet.
- Wrote an independent multipoint hidden Markov model with the gene placed in all nine positions, with and without SR1-001. All log-likelihoods match to three decimals.
- Permuted every three neighbouring loci. The next best order is 8.46 LOD worse, as stated.
- Searched all 184 plants for recombinants. I found the same 11 plants with the same crossover sides, and the missing-call and unclassified lists are correct.
- Checked the Ur-5 limit: 408 plants, none susceptible, gives r = 17.1%. One susceptible plant gives 21.5%. About 600 testcross plants are needed for r = 1%. All correct.
- Checked the June selection figures: 0.064% (1 in 1,567), 23% kept, 0.27% at the upper limits, 4.1% and 2.9% on a single marker. All correct.
- Checked marker positions, alleles, dyes, call rates and the SPB04-0366 warning against the laboratory report. All correct.
- Recalculated the workbook in LibreOffice. No errors and no changed values, and the SR1 plant and family data agree with the inputs.
- Viewed all three report pages. The map figure is legible and to scale, the tables agree with the text, and the three-page limit is met.
- Compared the message with the report and workbook. The figures, plant list, assumptions and caveats are consistent.

Inspector 2:

- Rescored every SR1 and SR2 F2 grade by the first-grade rule: 133:51, 107:32 and pooled 240:83. All chi-squares and P values match.
- Reclassified all 177 F3 families under GH-12: 44:84:47, with SR1-126 and SR1-132 unclassified. Matches.
- Recalculated backcross totals, heterogeneity tests and the rejected two-gene ratios. All match.
- Recoded all 12 assays from the lab CSV and compared every plant, marker and gene genotype with sheet SR1\_data: no differences.
- Re-estimated every F2 recombination fraction, LOD and Kosambi distance by maximum likelihood. Table 3 and sheet TwoPoint match (0247-gene 2.08%, LOD 63.8; gene-0293 1.48%, LOD 67.3).
- Wrote a separate multipoint model and tried the gene in four intervals, including the best and the two beside it. The log-likelihoods match sheet Map, and the next best placement is 8.46 units worse.
- Dropped SR1-001 and re-estimated: 1.8% and 1.2%, with the order unchanged, as stated.
- Listed plants recombined between the gene and each flanking marker from the raw data: the same 11 plants, on the same sides. The list of plants with missing calls is also right.
- Ur-5: recounted 408 resistant and 0 susceptible. The upper limit 2\*sqrt(1-0.05^(1/408)) is 17.1%. The 21.5% limit, 4e-12 probability and 600-plant testcross figures are also right.
- June selection: recalculated 0.064% not homozygous resistant, 23% kept, 0.27% at the upper limits, and 4.1% and 2.9% for single markers. All match.
- Checked marker alleles, positions, call rates and the exclusion of SPB04-0366 against the lab report. Correct.
- Viewed all three report pages: within the page limit, figure and tables legible and consistent with the text. No error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Single dominant gene supported. F2 resistant:susceptible, classed by first grade: SR1 133:51 (chi-square 0.72, P 0.40), SR2 107:32 (0.29, P 0.59), pooled 240:83 (0.08, P 0.77), heterogeneity 0.93, 1 df, P 0.33. F1 and backcrosses to SPB-R14 all resistant.
   - The work **agrees**
2. Backcross to susceptible parent fits 1:1: SR1 39:33 (chi-square 0.50, P 0.48), SR2 29:36 (0.75, P 0.39), pooled 68:69 (0.01, P 0.93), heterogeneity 1.25, P 0.26.
   - The work **agrees**
3. F2:3 families under protocol rules: 44 homozygous resistant, 84 segregating, 47 homozygous susceptible (chi-square 0.38, 2 df, P 0.83). SR1-126 (10:0) and SR1-132 (7:0) are unclassified; 7 plants gave no family. Family result overrides the F2 score for SR1-074 and SR1-087 (one each way, so F2 totals do not change).
   - The work **agrees**
4. Eleven markers fit 1:2:1; SPB04-0366 does not (49:53:48, chi-square 12.9, P 0.002), from heterozygotes called homozygous, so it is left out of the map. The Pv06, Pv07 and Pv11 markers are unlinked to the gene (r 0.48 to 0.55, LOD below 0.5).
   - The work **agrees**
5. Order: 0041, 0118, 0196, 0247, gene, 0293, 0502, 0731, 0988. Two-point maximum likelihood, F3-classified plants: SPB04-0247 to gene r 0.021, 2.1 cM, LOD 63.8 (7 recombinant gametes in 340); gene to SPB04-0293 r 0.015, 1.5 cM, LOD 67.3 (5 in 340). Whole map about 35 cM. Multipoint software may give slightly different figures.
   - The work **agrees**
6. Recombinant plants: SR1-001, 037, 049, 050, 057, 064, 076, 105, 116, 133, 164. SR1-001 is an apparent double recombinant (gene homozygous susceptible, both flanks heterozygous) and is not seen by comparing the flanking markers alone.
   - The work **agrees**
7. Allelism cross: 408 resistant, 0 susceptible. This rejects 15:1 (chi-square 27.2, P about 2e-7), so the gene is allelic or linked to Ur-5. In repulsion the susceptible frequency is r squared/4; the 95% upper limit 1-0.05^(1/408)=0.0073 gives r up to about 0.17 (about 18 cM). Allelism is not proved.
   - The work **agrees**
8. Seedlings homozygous for SPB-R14 alleles at both flanks: expected not homozygous resistant = 1-[(1-r1)(1-r2)/((1-r1)(1-r2)+r1r2)]^2, about 0.06% (roughly 6 in 10,000), assuming no interference. With one marker alone it would be about 4.1% (0247) or 2.9% (0293).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
