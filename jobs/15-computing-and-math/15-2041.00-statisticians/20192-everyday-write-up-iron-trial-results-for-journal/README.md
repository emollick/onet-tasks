# Write up iron trial results for journal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 20192

> **O\*NET task:** Report results of statistical analyses in peer-reviewed papers and technical manuals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The study in this assignment and its results are invented. They are not medical evidence.

| What was asked | Write the statistical methods, results, tables and figures for a journal paper on a trial of iron supplements in frequent blood donors. |
|:---|:---|
| Employer (invented) | River Bluff Community Blood Center, Memphis, TN |
| To hand over | Word manuscript section with tables and figures |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Parker <eparker@riverbluffblood.org>  
> **To:** Monique Tran <mtran@riverbluffblood.org>  
> **Cc:** Kenneth Guzman <kguzman@riverbluffblood.org>  
> **Date:** Tuesday, April 14, 2026, 8:12 AM  
> **Subject:** MIRD primary paper: statistical analysis, Results, tables and figures
>
> Monique,
>
> Dr. Guzman's draft v4 of the MIRD paper is ready for our part. I need the following, complete and in final wording, by noon on Friday, April 17:
>
> 1. The Statistical analysis subsection of Methods, including sample size.
> 2. The full Results section.
> 3. Table 1 (baseline), Table 2 (primary and secondary outcomes), Table 3 (adverse events).
> 4. Figure 1 (participant flow) and Figure 2 (ferritin by visit), with legends.
> 5. Table S1 for the supplement: the sensitivity and subgroup analyses of the primary outcome.
>
> Send it as one Word file that he can drop into the draft. Number any new references on from his list.
>
> The outputs are final and have been through QC. Report from them; do not rerun or add analyses. SAP version 2.0 governs what was prespecified. The ferritin below 12 analysis was Dr. Guzman's request on April 2. He wants it in the paper, and it goes in as what it is.
>
> Hemotherapy & Donor Medicine sent our last paper back unreviewed over its statistical reporting. Follow Part C of their instructions to the letter, including the word limits and the number formats. Every number in the text must match the tables, and every number in the tables must trace to an output.
>
> Leave the Introduction, the rest of Methods and the Discussion alone. Dr. Guzman writes the Discussion from your Results, so keep interpretation out of them.
>
> Attached: draft v4, SAP v2.0, model output, descriptive tables, Joe Wong's lock memo, and the journal's Part C.
>
> Elizabeth
>
> Elizabeth Parker, PhD  
> Director of Biostatistics  
> River Bluff Community Blood Center, Memphis, TN

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HDM\_Author\_Instructions\_Part\_C\_Statistics.pdf](inputs/HDM_Author_Instructions_Part_C_Statistics.pdf) · PDF, 62 KB
- [MIRD\_SAP\_v2.0.pdf](inputs/MIRD_SAP_v2.0.pdf) · PDF, 89 KB
- [MIRD\_database\_lock\_memo.docx](inputs/MIRD_database_lock_memo.docx) · Word document, 38 KB
- [MIRD\_descriptive\_tables.xlsx](inputs/MIRD_descriptive_tables.xlsx) · Excel workbook, 18 KB
- [MIRD\_final\_model\_output.txt](inputs/MIRD_final_model_output.txt) · text, 21 KB
- [MIRD\_manuscript\_draft\_v4.docx](inputs/MIRD_manuscript_draft_v4.docx) · Word document, 40 KB · marked "simulated" for this repository

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MIRD\_Biostatistics\_sections\_for\_draft\_v4.docx](output/MIRD_Biostatistics_sections_for_draft_v4.docx) · Word document, 729 KB

MIRD\_Biostatistics\_sections\_for\_draft\_v4.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MIRD_Biostatistics_sections_for_draft_v4.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MIRD_Biostatistics_sections_for_draft_v4.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Elizabeth,
>
> The MIRD sections for Dr. Guzman are ready in one Word file, in draft v4's fonts and headings:
> - Statistical analysis
> - Results
> - References 8–13
> - Tables 1–3
> - Figures 1 and 2
> - Table S1
>
> Statistical analysis is 496 words (limit 500) and Results is 959 (limit 1,000), headings included. The article is at the journal's limit of five display items. I reran nothing and added no analyses.
>
> **Please check or decide**
> 1. **Two rounding ties.** The output prints these bounds exactly on the boundary, and I rounded both half up. Please have the unrounded values checked.
>    - Low iron stores, alternate-day vs placebo: upper limit 0.5550, shown as 0.56.
>    - Hemoglobin, daily vs placebo: lower limit 0.3650, shown as 0.37.
> 2. **Two figures that look misrounded but are not.** I rounded these from the counts, not from the printed output.
>    - Placebo deferral is 17.6% (24/136 = 17.647%), though 17.65 is printed.
>    - The alternate-day deferral risk difference has a lower limit of −14.6 (−14.649), though −0.1465 is printed.
> 3. **Gastrointestinal events have a risk difference only.** Part C asks for a relative measure for binary outcomes, but the SAP and output give none. I read Part C's harms rule (counts, denominators, percentages) as governing. If you want a risk ratio, it needs a new run.
> 4. **Ferritin below 12 is labeled post hoc** in Methods, Results and Table 2, with its request date and the fact that codes were already released. I put it in its own block of Table 2 because a sixth display item is not allowed.
> 5. **No reference for the mixed model.** References 8–13 are the six in the SAP, which cites none for it. Add one if you think the statistical editor will want it.
>
> **P values.** Only the two Holm-adjusted primary comparisons and the two interaction tests have them. The output prints others, including .0355 for alternate-day vs daily, which Part C does not allow.
>
> **For Dr. Guzman's Discussion**
> - **Alternate-day vs daily ferritin:** the ratio is 0.88 (95% CI, 0.78 to 0.99) in the primary model. It is 0.92 in both sensitivity analyses, with intervals that include 1. The comparison is descriptive and supports neither superiority nor equivalence.
> - **Alternate-day iron and deferral:** both intervals include no difference.
> - **Ferritin below 12:** the daily-iron estimate rests on 2 events.
> - **SAP version 2.0:** Methods says it was signed after the last study visit but before lock and unblinding. A reviewer may ask about that.
>
> **Where the numbers come from**
>
> | Item | Source |
> |---|---|
> | Table 1 | 14.1.3 |
> | Table 2 | 14.2.1–14.2.4, 14.2.7–14.2.9, PH-1 |
> | Table 3 | 14.3.1–14.3.3 |
> | Figure 1 | 14.1.1, 14.1.2, lock memo section 5 |
> | Figure 2 | 14.2.1 |
> | Table S1 | 14.2.3, 14.2.5, 14.2.6, 14.2.10, lock memo section 5 |
>
> Adherence and total open-label iron use appear only in the text; they come from 14.1.2.
>
> The file is `output/MIRD_Biostatistics_sections_for_draft_v4.docx`.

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

- **Nothing**. Every requested piece is there. The figures I checked match the source outputs, the journal's word limits and number formats are met, the late-added analysis is labelled as such, and interpretation is left out.
- **Nothing** (counts). Every requested section, table and figure is there. The figures I checked match the source outputs, the journal's word limits and number formats are met, and the late-requested analysis is openly labelled as such.
- **Nothing**. Every requested section, table and figure is there. The numbers I checked match the source outputs, word limits and number formats follow the journal's rules, and the late-added analysis is plainly labelled as such.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Every requested section, table and figure is there, and the figures checked match the trial outputs. It follows the journal's statistical rules and word limits and clearly labels the late-added analysis as post hoc. No mistakes were found, so it can go into the draft.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every figure I checked traces to the supplied outputs, correctly converted from the log scale and rounded, while following the journal's reporting rules almost to the letter. | Every figure I checked traces to the outputs, correctly converted from log scale, and the journal's reporting rules are followed almost to the letter. | Every figure traces to the outputs, log-scale results are correctly converted, and the journal's rules on P values, labels and word limits are followed closely. |
| What holds it back | The Results text is dense, repeating many intervals already in the tables, and the Methods section is compressed to just fit its word limit. | The Results text is dense, repeating many numbers already in the tables although the journal asks authors not to repeat them all. | The Results text is dense and repeats many estimates already shown in the tables, which the journal asks authors to limit. |
| Why this grade | Everything requested is there and ready to drop into the paper. Numbers match the sources, the late-added analysis is honestly labelled, word limits are met, and traps that commonly get papers returned are avoided. | Everything requested is there and ready to drop in. Numbers match the outputs, word limits are met, unsupported P values are left out, and the late-requested analysis is plainly labelled post hoc. Most professionals would slip somewhere. | All requested sections, tables and figures are there, the numbers match the source outputs, and the traps (unplanned analysis, misassigned participant, unneeded P values) are handled correctly. It could go into the draft almost untouched. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested section, table and figure is there. The numbers I checked match the final outputs, the journal's length and format rules are met, and the late-added analysis is clearly labeled. The open points raised are minor.
- **Nothing** (counts). Everything requested is there. The figures I checked match the trial outputs, the journal's word limits and number formats are followed, and the late-added analysis is openly labeled. The few judgment calls are sensible and disclosed.
- **Nothing**. Every requested section, table and figure is there. The numbers I checked match the trial outputs, the journal's reporting rules and word limits are followed, and the late-added analysis is openly labeled. The few judgment calls are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sections are complete, within the journal's word limits, and the figures match the trial outputs. The late-added analysis is labeled as unplanned, and borderline roundings are flagged for checking. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | Log-scale output is converted correctly, every journal rule is followed, and each figure I checked traces back to a source output. | Every figure checked traces to the supplied outputs, and the journal's rules on P values, formats, word limits and post hoc labeling are followed closely. | Every figure I traced matches the outputs, correctly converted and formatted, and only the P values the journal permits are reported. |
| What holds it back | Results and the footnotes are dense, and a few small points, such as two rounding ties, are left for the director to settle. | The Results text is dense and repeats many Table 2 numbers, though the journal asks authors not to repeat everything. | The Results text is dense and repeats many numbers already in Table 2, which the journal asks authors to limit. |
| Why this grade | Everything requested is there in final wording and within the word limits. It avoids the usual traps: forbidden P values, mislabeled patient groups and an unlabeled late analysis. The covering note openly flags the few judgment calls. | All requested sections, tables and figures are complete, accurate and ready to drop in. It avoids the traps, such as forbidden P values and the misallocated participant, and openly flags rounding ties for checking. | Everything requested is there, within the word limits and ready to paste in. It avoids the traps in the files, labels the late analysis honestly, and flags rounding ties and open decisions most statisticians would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Exponentiated every log-scale estimate and CI (primary, both sensitivity analyses, subgroups, adjusted means): all match Table 2, Table S1 and the text at 2 or 1 decimals.
- Recalculated the Newcombe risk differences from the counts for low iron stores, deferral, gastrointestinal events and ferritin &lt;12: all match, including the -14.6 limit (-14.649) and 17.6% (17.647%) explained in the message.
- Compared Tables 1 and 3 with workbook tables 14.1.3, 14.3.1 and 14.3.3: counts, percentages, age and BMI rounding, and the serious adverse event terms all agree.
- Compared Figure 1 with 14.1.1, 14.1.2 and lock memo section 5: all counts match, and the exclusions, dropouts and per-protocol losses add up.
- Compared Figure 2 with 14.2.1: points, 95% CI bars and participant numbers match. It is readable in grayscale and above 300 dpi.
- Checked the Methods text against SAP v2.0 and the lock memo: sample size, model, Holm, missing data, SAP changes and timing, analysis sets, post hoc label and software are all correct.
- Checked journal Part C: word limits met (about 498 and 960 by my count), five display items, P values only where allowed, outcome order, number formats, footnote order, editable tables.
- Checked references 8-13 against the SAP list: correct, and cited in order.
- Checked the two printed rounding ties (0.5550 and 0.3650): they cannot be settled from the printed output, and the message flags both openly.
- Viewed all 10 page images: no clipped, overlapping or unreadable content.

Inspector 2:

- Exponentiated every log-scale estimate and CI in outputs 14.2.3, 14.2.5, 14.2.6 and 14.2.10: all geometric means and ratios in the text, Table 2 and Table S1 match at 2 decimals (means at 1).
- Recomputed every Newcombe risk difference from the counts: all match, including -14.649 shown as -14.6 and 9.153 shown as 9.2.
- Recomputed the versus-placebo risk ratio CIs from the printed coefficients and robust SEs: all match. The 0.5550 and 0.3650 bounds cannot be settled from the printed digits, and the message flags both.
- Compared Table 1 with 14.1.3 cell by cell, including age in whole years and BMI to 1 decimal: no differences.
- Compared Table 3 and its serious event footnote with 14.3.1 to 14.3.3: counts, as-treated denominators and events match.
- Checked Figure 1 against 14.1.1, 14.1.2 and lock memo section 5: all numbers match, and the reasons add up to 117, 25/17/21 and the per-protocol losses.
- Checked Figure 2 against 14.2.1: points, error bars and n at each visit agree. It reads in grayscale and the image is 400 dpi.
- Checked Methods against SAP 2.0 and the lock memo: sample size, model, Holm, missing data, SAP revision and timing, analysis sets and post hoc label are all correct.
- Checked power for 125 per group, SD 0.50, ratio 1.25 and alpha 0.025: about 90%. Allowing 15% loss gives 148 per group.
- Counted words, headings included: about 498 for Statistical analysis (limit 500) and 960 for Results (limit 1,000). There are five display items in the article.
- Checked Part C rules: P values only for the two Holm comparisons and two interaction tests, correct P and CI formats, Results order, footnote letters in order, editable tables, post hoc labels present.
- Checked references 8 to 13 against the SAP list: details are correct and numbered in citation order after reference 7.
- Viewed all 10 pages: nothing is clipped, overlapping or unreadable, and every requested item is there.
- Checked the message's claims: they hold, and it discloses the missing gastrointestinal relative measure and the missing mixed-model reference.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Primary outcome, full analysis set (414 of 444 randomized; 30 with no post-baseline ferritin left out: 10 daily, 8 alternate-day, 12 placebo). Week 24 geometric mean ratio vs placebo, from exponentiating Output 14.2.3: daily 1.85 (95% CI, 1.64 to 2.08), alternate-day 1.63 (1.45 to 1.83), both Holm-adjusted P &lt; .001. Adjusted geometric means 42.6 (39.1 to 46.3), 37.5 (34.5 to 40.7) and 23.1 (21.2 to 25.1) ng/mL.
   - The work **agrees**
2. Alternate-day vs daily ferritin ratio at week 24: 0.88 (95% CI, 0.78 to 0.99). It is outside the Holm family, so no P value is given (journal C4, SAP 8.4) and no claim of equivalence or non-inferiority is made.
   - The work **agrees**
3. Low iron stores (ferritin &lt;26) at week 24: 21/122 (17.2%) daily, 32/129 (24.8%) alternate-day, 80/125 (64.0%) placebo. Vs placebo: daily RR 0.29 (0.20 to 0.42), RD -46.8 points (-56.5 to -35.2); alternate-day RR 0.41 (0.30 to 0.56, or 0.55 from the printed 0.5550), RD -39.2 (-49.5 to -27.3). No P values. Modified Poisson was used because the log-binomial model did not converge.
   - The work **agrees**
4. Low-hemoglobin deferral through week 24: 9/138 (6.5%), 16/140 (11.4%), 24/136 (17.6%). Vs placebo: daily RR 0.41 (0.22 to 0.75), RD -11.1 points (-19.0 to -3.4); alternate-day RR 0.68 (0.41 to 1.12), RD -6.2 (-14.6 to 2.2), an inconclusive result that is not evidence of no effect. No P values.
   - The work **agrees**
5. Hemoglobin at week 24: adjusted means 14.3, 14.3 and 13.8 g/dL; difference vs placebo daily 0.51 (0.37 to 0.66; 0.36 or 0.37 both acceptable for the printed 0.3650), alternate-day 0.46 (0.32 to 0.61). No P values.
   - The work **agrees**
6. Sensitivity ratios vs placebo: jump to reference in all 444 randomized, daily 1.67 (1.48 to 1.89), alternate-day 1.54 (1.37 to 1.74); per-protocol (n = 283), daily 1.82 (1.58 to 2.09), alternate-day 1.67 (1.45 to 1.92). Interaction P = .43 for sex and P = .69 for baseline ferritin.
   - The work **agrees**
7. Safety set is by treatment taken (149 daily, 145 alternate-day, 147 placebo) because one participant randomized to alternate-day took daily kits and 3 took no dose. Any gastrointestinal event: 63 (42.3%), 33 (22.8%), 20 (13.6%); RD vs placebo 28.7 points (18.7 to 37.9) daily, 9.2 (0.3 to 17.9; 9.1 acceptable from printed 0.0915) alternate-day. Serious events 2, 5, 4, none judged related.
   - The work **agrees**
8. Ferritin &lt;12 at week 24 is labeled post hoc: 2/122 (1.6%), 5/129 (3.9%), 19/125 (15.2%); RR vs placebo 0.12 (0.03 to 0.50) and 0.27 (0.10 to 0.70). No P values. Sample size text: 125 per group for 90% power at ratio 1.25, SD 0.50, two-sided alpha .025; 148 per group after 15% loss.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
