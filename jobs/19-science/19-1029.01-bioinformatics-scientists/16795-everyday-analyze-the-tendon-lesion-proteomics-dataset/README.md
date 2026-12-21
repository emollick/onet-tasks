# Analyze the tendon lesion proteomics dataset

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16795

> **O\*NET task:** Analyze large molecular datasets, such as raw microarray data, genomic sequence data, or proteomics data, for clinical or basic research purposes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find which proteins differ between injured and normal tendon from the same patients, separate true differences from blood contamination, and pick 20 proteins for follow-up testing. |
|:---|:---|
| Employer (invented) | East River Orthopedic Research Institute, New York, NY |
| To hand over | Excel results workbook, PDF figures, and one-to-two-page Word methods and results text |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **10 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ERI-2409 tendon study: notes from Tuesday's meeting (10 February 2026)**
>
> Present: Ingrid Reyes, Samantha Campbell, Miguel Kealoha, Adaeze Castillo, Leilani Maldonado, Brenda Huang (notes)
>
> Thank you all for a cheerful hour. After all those months of collecting biopsies it was lovely to talk about actual data!
>
> - Leilani confirmed the sample sheet is final. All 14 patients have a lesion and an adjacent normal biopsy.
> - Miguel's search is finished. His handover email is in the folder.
> - Samantha's analysis plan (v1.2) stands. No changes.
> - Adaeze orders heavy peptides for the PRM panel on Friday 20 February and needs the 20 proteins by then.
> - Ingrid is drafting the manuscript and wants to know what really differs in the lesion, and how much of it is just blood.
>
> **Action item (you, by Wednesday 18 February): run the lesion versus adjacent normal analysis on the discovery proteomics, following the plan.**
>
> Please send back:
>
> 1. **Results workbook (.xlsx)** with the tables in section 10 of the plan: run QC, full protein results, single-region proteins, gene sets, and the PRM list with reserves. Adaeze will work straight from the PRM tab, so please give her gene, direction, fold change and peptide count there.
> 2. **Figures (.pdf)**, the five listed in the plan, ready to drop into the draft.
> 3. **Methods and results text (.docx)**, one to two pages. Ingrid will paste it into the manuscript, so please write it for tendon researchers who don't do proteomics every day.
>
> R or Python, whichever you like. Just name it in the methods.
>
> Everything is in the inputs folder: the DIA-NN matrix and run stats, sample sheet, gene sets, plan and Miguel's email.
>
> Thank you so much for picking this up. We're all excited to see it!
>
> Brenda
>
> Brenda Huang, Research Program Manager  
> East River Orthopedic Research Institute, New York, NY  
> bhuang@eastriverortho.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DIA-NN\_handover.eml](inputs/DIA-NN_handover.eml) · email, 2 KB
- [ERI2409\_analysis\_plan\_v1.2.docx](inputs/ERI2409_analysis_plan_v1.2.docx) · Word document, 39 KB
- [ERI2409\_sample\_sheet.xlsx](inputs/ERI2409_sample_sheet.xlsx) · Excel workbook, 10 KB
- [report.gg\_matrix.tsv](inputs/report.gg_matrix.tsv) · table, 320 KB
- [report.stats.tsv](inputs/report.stats.tsv) · table, 6 KB
- [tendon\_gene\_sets\_v3.gmt](inputs/tendon_gene_sets_v3.gmt) · GMT file, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ERI2409\_analysis.py](output/ERI2409_analysis.py) · Python code, 8 KB
- [ERI2409\_figures.pdf](output/ERI2409_figures.pdf) · PDF, 127 KB
- [ERI2409\_methods\_results.docx](output/ERI2409_methods_results.docx) · Word document, 39 KB
- [ERI2409\_results.xlsx](output/ERI2409_results.xlsx) · Excel workbook, 193 KB

ERI2409\_figures.pdf (the first 4 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="ERI2409_figures.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ERI2409_figures.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="ERI2409_figures.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="ERI2409_figures.pdf, page 4" width="300"></a>

ERI2409\_methods\_results.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="ERI2409_methods_results.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Brenda,
>
> The ERI-2409 lesion versus adjacent normal analysis is done, following plan v1.2. I've attached the results workbook, the five figures, the methods and results text (two pages), and the Python script behind them.
>
> **For Ingrid: what differs, and how much is blood**
> - **Overall:** 76 of 1,067 tested proteins differ by at least twofold, 62 higher and 14 lower in the lesion.
> - **Blood:** 36 of the 62 increases are red cell, plasma or white cell proteins. All but one lose significance once blood content is adjusted for.
> - **What remains:** 36 proteins hold up after adjustment, 26 higher and 10 lower, and 29 of them are matrix proteins or their regulators.
>     - **Higher in the lesion:** aggrecan, HAPLN1, collagens II and XI, tenascin-C, periostin and HTRA1.
>     - **Lower in the lesion:** MMP3, CLEC3A, lubricin, thrombospondin-4 and tenascin-X.
>     - **No clear change:** collagen I.
> - **Caution on the adjustment:** a protein that loses significance is not necessarily from blood. Five of them, including PLOD2 and FABP4, kept most of their change but became less certain.
>
> **The comparison covers 13 patients, not 14.** PT09's normal biopsy, the tiny piece Miguel flagged, gave 445 proteins against a pass mark of 697. The plan then removes the whole pair. For PT04's lesion I used the reinjection.
>
> **For Adaeze, before Friday's order**
> - **Panel:** 33 proteins qualified, so the PRM tab has the 20 for the panel and 13 ranked reserves.
> - **Peptide sequences are still needed:** the files I had give only peptide counts. She will need the precursor-level report from Miguel to choose what to order.
> - **S100B (rank 20):** it has only three peptides, the plan's minimum. The first reserve, COL3A1, has 62.
> - **SPP1 and TIMP3:** both held up after blood adjustment but have two peptides each, so the plan's rule leaves them out.
>
> **For Samantha:** I had no R here, so I wrote the limma and cameraPR calculations in Python. The model fits match a separate statistics package, but I haven't compared the final results with limma itself. A quick run in R before submission would settle that.
>
> The figure legends are on the last page of the PDF. Ingrid will need to add references for DIA-NN, limma and cameraPR.
>
> Files are in output/:
> - ERI2409_results.xlsx
> - ERI2409_figures.pdf
> - ERI2409_methods_results.docx
> - ERI2409_analysis.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The analysis follows the agreed plan, and rerunning it gave the same numbers. The order list of 20 proteins, the tables, the five figures and the manuscript text are complete, clear and cautious about blood.
- **Nothing** (counts). The analysis follows the agreed plan, and rerunning it gave the same protein counts and the same 20-protein list. The tables, figures and text are complete, agree with each other, and are honest about blood and other limits.
- **Nothing**. The analysis follows the agreed plan, handles the failed and repeated runs correctly, and delivers every table, figure and page of text requested. The protein list is ready to order from, and the text answers the blood question.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The analysis follows the agreed plan, and its numbers held up when recalculated from the raw data. The 20-protein list is ready to order from, and the text separates real tendon changes from blood clearly and cautiously. No mistakes were found.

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
| What it does best | Follows the analysis plan exactly and answers Ingrid's "how much is just blood" question with clear numbers and honest limits. | Follows the plan exactly and gives a correct, annotated 20-protein panel with reserves that can be ordered from directly. | It follows the analysis plan exactly and answers how much of the lesion signal is blood, with a PRM list ready to order from. |
| What holds it back | Figures have small, slightly crowded labels, and the dense results text still asks a lot of readers new to proteomics. | The script does not rebuild the figures or the formatted workbook, and the manuscript text is dense for readers outside proteomics. | The text is dense for tendon researchers, and the script does not produce the figures or the formatted workbook. |
| Why this grade | Every requested table, figure and text section is there, and rerunning the code reproduced the main protein results. The protein order list is ready to use with helpful warnings, and the write-up separates real tissue change from blood. | Every requested table, figure and text section is there, and rerunning the script reproduced the key counts and panel. It answers how much of the difference is blood, with honest limits, and needs almost no rework. | Rerunning the script reproduced the protein results and the 20 chosen proteins. Every requested table, figure and text section is there, with honest limits and practical ordering notes that most professionals would leave out. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The analysis follows the plan, the script reproduces the workbook's protein results, and the panel list is ready to order from. Two loosely worded sentences in the draft text change no result or decision.
- **Nothing** (the middle answer). The analysis follows the agreed plan, its numbers reproduce when rerun, and the ordering list is complete and correct. The two loosely worded sentences change no result or decision, and the workbook states the exact rule.
- **Nothing**. The analysis follows the agreed plan, its script reproduces the results, and the list for Friday's order is correct and complete. The two loosely worded sentences change no result or decision and can be tidied in normal manuscript editing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Rewrite the sentence to say 195 of 1,262 proteins went untested, and seven of these were seen in at least nine biopsies of one region and at most two of the other.
- **10 minutes** (counts). In the manuscript text, say 195 of 1,262 detected proteins went untested, and that seven are listed separately for being seen in at least 9 biopsies of one region and at most 2 of the other.
- **10 minutes**. Rewrite the manuscript paragraph to say 195 of 1,262 detected proteins went untested, and seven of those met the stated one-region rule (at least 9 biopsies versus at most 2).

### Confirmed mistakes

Mistakes that matter:

1. The manuscript text says seven proteins were measured too rarely in one region to be tested. In fact 195 went untested. The seven met a stricter rule (at least 9 biopsies in one region, at most 2 in the other) that the text never states. *(wording)*

Slips that would do no harm:

1. The message and text say five proteins that lost significance after blood adjustment kept most of their change. Seven did: the plasma-set proteins C1QC (71%) and TF (61%) also qualify. Neither place says the five exclude blood-related proteins. *(fact or figure)*

The verdict: The analysis follows the plan, and its protein results, blood adjustment, gene sets and 20-protein panel all reproduce from the raw data. The faults are in the wording: the manuscript text misdescribes how seven one-region proteins were chosen, and one count is incomplete.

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
| What it does best | It follows the analysis plan exactly and gives Adaeze a correct, annotated 20-protein order list with ranked reserves and practical warnings. | It follows the plan exactly and gives the peptide buyer a correct, annotated 20-protein list with ranked reserves and practical warnings. | It follows the plan exactly and gives Adaeze a correct, annotated 20-protein list with 13 ranked reserves she can order from. |
| What holds it back | The manuscript text says seven proteins were too rare to test, when 195 went untested and the stricter rule for the seven is never stated. | The manuscript text says only seven proteins were too rarely measured to test, when 195 went untested and the stricter rule is not stated. | The manuscript text implies only seven proteins went untested, when 195 did, and never states the stricter rule that picked those seven. |
| Why this grade | The exclusions, main results, blood check and order list are right and ready to use, with honest cautions. One misleading sentence in the manuscript needs rewording, but it changes no result or decision. | The analysis runs, handles the bad samples correctly, and answers both the lesion and blood questions plainly. The order list can be used as it stands. One misleading manuscript sentence needs a quick fix. | Every requested item is there, the plan's exclusions and rules are applied correctly, and the blood question gets a clear, careful answer. One misleading manuscript sentence needs fixing, but it changes no result or order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted both models in R limma 3.58.1: every primary and blood-adjusted P value matched to about 1e-13. The same 76 proteins were called, the same 36 were retained, and the 33 PRM-eligible proteins came out in the same order.
- Ran cameraPR in R on both models: P values and FDRs matched the workbook for all 13 gene sets.
- Ran the submitted script on inputs/: it finished, and every numeric column in the Proteins tab matched its output.
- Run QC: 11 contaminants removed, median 1161.5, threshold 696.9 and PT09\_N at 445 all confirmed. The PT09 pair was dropped and the PT04\_L reinjection used, as the plan requires. Pool CVs of 11.6% and 11.4% confirmed.
- Checked for sample swaps by run-to-run correlation: every retained lesion and normal pair matched as expected for the same patient, with no sign of a swap.
- PRM list: all plan criteria, ranking, directions, fold changes and peptide counts are correct. The exclusions of TIMP3, SPP1 and FGA are correct.
- Single-region list: the same 7 proteins and counts were reproduced.
- Text figures confirmed: 8 men and 5 women, median age 38, blood index 3.1-fold and higher in 12 of 13, r = 0.97, confidence intervals about 70% wider, OXPHOS 23 of 23 lower by 35%, and the Table 1 counts.
- Figures: all five are present, readable and consistent with the data. Labels in the crowded parts of Figures 3 and 4 were checked at high zoom.
- Retention of fold change after blood adjustment: recalculated for all 40 proteins that were not retained. One small slip found.

Inspector 2:

- Rebuilt run counts from the matrix: median is 1161.5, threshold 696.9, PT09\_N has 445. PT09 is correctly excluded as a pair, and the PT04\_L reinjection is correctly used.
- Ran the submitted script on inputs/: it runs cleanly, and every numeric column in the Proteins tab matches its output to rounding.
- Refitted all 1,067 proteins with statsmodels OLS, primary and blood-adjusted: fold changes agree to 1e-13.
- Re-estimated the empirical Bayes prior by maximum likelihood: same 76 called, same 36 retained and the same 20 panel proteins in the same order. Only reserves LOXL2 and SMOC2, which are near-tied, swap places.
- Checked the cameraPR formula against limma's published method: it matches. Set sizes, directions and the OXPHOS claim (23 of 23 lower, 35% on average) hold.
- Checked the PRM rules (at least 12 pairs, at least 3 proteotypic peptides, not in the blood sets): 33 qualify. TIMP3, SPP1 and FGA are correctly left out, and fold changes, directions and peptide counts are right.
- Checked the single-region list: the seven proteins and their counts are correct under the plan's rule.
- Recomputed the numbers in the text: CVs of 11.6% and 11.4%, blood index higher in 12 of 13 patients at 3.1-fold, r = 0.97, Table 1, confidence intervals about 70% wider, 71 to 88% of fold change kept, 8 men and 5 women, median age 38. All are correct.
- Looked for swapped or mislabelled samples using marker directions and within-pair correlation: none found.
- Viewed all figure and document pages: the five planned figures are present and legible, and the labels and heatmap values I checked match the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Runs analyzed: 26 runs, 13 pairs. The first PT04\_L injection (260 gene groups) is replaced by its reinjection (1,177). PT09\_N fails the 60% rule (445 of a median of 1,161.5 groups, 38%), so the PT09 pair is excluded. The next lowest run is at 89%.
   - The work **agrees**
2. 1,273 gene groups in the matrix, 1,262 after removing 11 Cont\_ rows, 1,067 tested (both samples quantified in at least 9 of 13 pairs). Median-centering uses the 817 groups quantified in all 26 runs. Median pool CV is 11.6% (batch 1) and 11.4% (batch 2).
   - The work **agrees**
3. Primary paired moderated t-test: 262 proteins at adjusted P &lt; 0.05, of which 76 also have |log2FC| >= 1 (62 higher and 14 lower in lesion).
   - The work **agrees**
4. Blood-adjusted model: 36 of the 76 are retained and 40 are not. The 40 are mostly red cell, plasma and neutrophil proteins (HBA1, HBB, CA1, TF, MPO, S100A8). FABP4, MATN4, CFD, TPPP3 and PLOD2 miss the cutoff mainly through lost precision, with fold changes still of similar size. The blood index is higher in lesion in 12 of 13 pairs (median difference 1.68 log2).
   - The work **agrees**
5. PRM panel: 33 proteins qualify. Top 20 by primary P, log2FC in brackets: CLEC3A (-1.79), HAPLN1 (+1.77), ACAN (+2.16), THBS4 (-1.78), MMP3 (-2.21), CHAD (-1.56), PRG4 (-1.81), TNC (+1.80), COL2A1 (+1.74), THBS1 (+1.61), COL11A1 (+1.37), TNXB (-1.55), POSTN (+1.68), TIMP1 (+1.45), FN1 (+1.10), CLEC3B (-1.24), CHI3L1 (+1.22), FNDC1 (+1.74), HTRA1 (+2.00), S100B (+1.08). Reserves in order: COL3A1, COL21A1, COL14A1, MATN3, COL12A1, VCAN, CILP2, SFRP4, LOXL2, SMOC2, CTSK, CRYAB, COL5A2. FGA is retained but is a plasma protein; TIMP3 and SPP1 have only 2 proteotypic sequences.
   - The work **agrees**
6. Single-region proteins (lesion/normal sample counts of 13): IBSP 12/1, MMP13 11/1, TNFAIP6 11/1, COL10A1 10/1, CD59 9/2 in lesion; MYOC 1/10, ALDH1A1 2/9 in normal.
   - The work **agrees**
7. Gene sets with cameraPR (correlation 0.01): in the primary model 11 of 13 sets pass adjusted P &lt; 0.05, led by BLOOD\_PLASMA up and OXPHOS down; PROTEASOME and GLYCOLYSIS\_PPP do not. After blood adjustment BLOOD\_PLASMA, ERYTHROCYTE and MYELOID drop out, and 8 remain: OXPHOS and STRIATED\_MUSCLE down; SECRETORY\_PATHWAY, CYTOSOLIC\_RIBOSOME, COLLAGENS, ECM\_GLYCOPROTEINS, ECM\_REGULATORS and PROTEOGLYCANS up. Preranked GSEA may differ at the margins.
   - The work **agrees**
8. Reading of the result: the lesion shows a matrix-remodeling, cartilage-like profile (ACAN, HAPLN1, COL2A1, COL11A1, TNC, POSTN up; THBS4, TNXB, CHAD, PRG4, CLEC3A down) that survives blood adjustment. Roughly half of the headline list is blood-related or not robust to blood.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
