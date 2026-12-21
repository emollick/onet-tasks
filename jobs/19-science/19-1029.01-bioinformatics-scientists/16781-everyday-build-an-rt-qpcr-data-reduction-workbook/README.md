# Build an RT-qPCR data reduction workbook

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16781

> **O\*NET task:** Provide statistical and computational tools for biologically based activities, such as genetic analysis, measurement of gene expression, or gene function determination.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable, formula-driven Excel workbook that turns raw qPCR plate exports into normalized gene expression results, loaded with one zebrafish toxicity study. |
|:---|:---|
| Employer (invented) | Sims Bayou Aquatic Toxicology, LLC, Houston, TX |
| To hand over | Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: 40 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 48 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gary Patel <gpatel@simsbayoutox.com>  
> **To:** Kai Rogers <krogers@simsbayoutox.com>  
> **Cc:** Omar Wheeler; Fatima Friedman  
> **Date:** Monday, January 12, 2026, 7:48 AM  
> **Subject:** qPCR data reduction workbook, SB-2531 loaded
>
> Kai,
>
> The bench is still using the old ddCt spreadsheet, and it does not follow SOP-MB-014 Rev. 3. Build the molecular group one Excel workbook that takes raw plate exports through to the reported calls. Send it to me with SB-2531 loaded, because Fatima needs those results for her draft report.
>
> What I expect:
>
> 1. Omar's team pastes in each QuantStudio export as it comes off the instrument and fills in samples, groups and genes. They touch nothing else.
> 2. Live formulas from the pasted wells to the results. No macros, no external links. The bench PCs run Excel 2019, so no functions that need 365.
> 3. Room for 12 plates, 24 samples, 8 groups and 4 reference genes. Unused slots stay blank. I do not want to see #N/A or #DIV/0!.
> 4. The SOP as written. Its limits sit in one place in the workbook, not buried in formulas.
> 5. Every well, sample or plate that is dropped, ND, REPEAT or failed is listed with the reason.
> 6. One Results sheet with the Appendix B table and the fold-change figure, set to print landscape. Fatima will lift both straight into the report.
> 7. A short instructions sheet for the bench. Lock everything except the input cells, no password.
>
> Check the SB-2531 numbers against a separate calculation of your own before you send it, and tell me in your reply that they agree. If any acceptance check fails for this study, say so there too.
>
> Attached are the eight plate exports (one tab per plate), Omar's study setup file and the SOP.
>
> Name it MB-014_qPCR_Workbook_SB-2531.xlsx. I need it by noon Thursday.
>
> Gary
>
> Gary Patel  
> Laboratory Director  
> Sims Bayou Aquatic Toxicology, LLC, Houston, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SB-2531\_plate\_exports.xlsx](inputs/SB-2531_plate_exports.xlsx) · Excel workbook, 72 KB
- [SB-2531\_study\_setup.xlsx](inputs/SB-2531_study_setup.xlsx) · Excel workbook, 10 KB
- [SOP-MB-014\_RT-qPCR\_rev3.pdf](inputs/SOP-MB-014_RT-qPCR_rev3.pdf) · PDF, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MB-014\_qPCR\_Workbook\_SB-2531.xlsx](output/MB-014_qPCR_Workbook_SB-2531.xlsx) · Excel workbook, 987 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Gary,
>
> The workbook is attached with SB-2531 loaded. The SB-2531 numbers agree with my separate calculation, and no acceptance check fails. I tested it in LibreOffice, not Excel 2019. Please have Omar open it on a bench PC, re-paste one plate and print Results before Fatima uses it.
>
> **Check against the separate calculation:** I redid SB-2531 from the raw exports in Python. Every curve, sample status and Ct, M value, fold change, interval, p value and call agrees, to better than 1 part in a billion. I ran the same comparison on made-up studies of up to 12 plates, 8 groups and 4 reference genes, with failed plates and REPEATs, and those agree too.
>
> **Acceptance checks**
>
> | Check | SB-2531 |
> |---|---|
> | 6.1 Standard curves | Pass, 8 of 8 plates; efficiency 91.5 to 98.2%, R² at least 0.9995 |
> | 6.2 NTC and NRT | Pass; the late wells on P1 to P3 are more than 15 cycles after the latest sample |
> | 6.3 Reference genes | Pass; highest M is 0.160 |
> | 6.4 Positive control | Pass; *cyp1a* is UP, 48.6-fold |
> | 6.5 Solvent control | Pass; nothing called |
>
> **Calls in the WAF groups**
>
> | Gene | W10 | W100 | W1000 |
> |---|---|---|---|
> | *cyp1a* | NC | NC (1.71) | UP (6.38) |
> | *gstp1* | NC | NC (1.34) | UP (3.04) |
> | *hsp70l* | NC | NC | NC |
> | *cyp19a1b* | NC | UP (2.20) | UP (7.67) |
> | *vtg1* | NC | NC | UP (17.89) |
>
> **For Fatima's report**
> - ***cyp1a* and *gstp1* at W100:** both are statistically significant (adjusted p 0.009 and 0.042) but under 2-fold, so the SOP calls them NC.
> - ***hsp70l*, 2531-W100-3:** this pool is a REPEAT, so W100 is tested on 3 pools. The run log blames a loose tip and says a repeat needs a fresh dilution. Whether to rerun it is your decision.
> - ***vtg1* at W1000:** treat 17.9-fold as approximate. One control pool is ND, and all four control pools read later than the lowest standard in the fit. The SOP has no limit for that.
> - ***vtg1* positive control:** NQ, because 3 of 4 pools are ND. It is not the marker gene, so 6.4 is unaffected.
>
> **What I added or decided**
> - **Input check:** the workbook compares each export's gene and sample names with Setup. It withholds that gene's results if they don't match.
> - **Where the SOP is silent:** my readings are listed on the Instructions sheet, for example ties in rule 4.6 and fold change left out when n&lt;3. Please confirm them with Omar. No tie or n&lt;3 case occurs in SB-2531.
> - **Locking:** everything except the input cells is locked with no password. The one exception is the chart on Results, which Fatima needs to be able to copy.
> - **Pasting:** the bench must use Paste Special > Values, because an ordinary paste can lock the cells.
>
> Kai
>
> Attachment: `output/MB-014_qPCR_Workbook_SB-2531.xlsx`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 1 |
| Without it | 65 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The SB-2531 results are right and ready to lift into the report. But the confirmation the director asked for is missing, and the reusable contamination check could pass a bad plate in a later study.
  - Recalculate the SB-2531 results separately from the raw plate files, compare them with the workbook, and reply to the director that they agree and no acceptance check failed. (45 minutes)
  - Correct the contamination check on all twelve plates so blank control wells with a late signal, at cycle 38 or beyond, are counted, then test it with a made-up case. (20 minutes)
- **65 minutes** (counts). The SB-2531 results are right and ready for the report; my own recalculation matched them. But the confirmation the director asked for is missing, and the contamination check could pass a bad plate in a later study.
  - Recalculate the SB-2531 results separately from the raw plate files, then send the director the reply he asked for: whether the numbers agree and whether any acceptance check failed. (45 minutes)
  - Correct the contamination check so blank control wells that amplify at cycle 38 or later are counted, then test it and confirm the SB-2531 results do not change. (20 minutes)
- **85 minutes**. The SB-2531 results are right and ready to lift into the report. But the confirmation the director asked for is missing, and the contamination check departs from the lab's procedure, so a later contaminated plate could pass.
  - Recalculate the SB-2531 results separately from the raw plate data, compare them with the workbook, and send the director the reply confirming agreement and that no acceptance check failed. (60 minutes)
  - Correct the contamination check on all twelve plates so blank wells with a late signal, at cycle 38 or beyond, are counted, then test it with a made-up contaminated plate. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The contamination check ignores blank control wells that amplify at cycle 38 or later, although the lab's procedure says that cutoff does not apply to them. A contaminated plate for a weakly expressed gene could pass in a future study; SB-2531 is unaffected. *(reasoning or advice)*
2. The director asked for a reply confirming that the SB-2531 numbers agree with a separate calculation, and whether any acceptance check failed. Only the workbook was handed in, and nothing in it records an independent check. *(missing)*
3. If an undetected sample is also dropped because a reference gene failed, the results note says its substitute value was used and also that it was lost. It was not used. SB-2531 is unaffected, but a later client report could carry the false note. *(fact or figure)*

Slips that would do no harm:

1. The instructions say blocks can be copied straight from the study setup file. For the gene table this puts the amplicon length in the Plate column, because the file has two extra columns. The workbook's own check flags the error. *(wording)*
2. The figure caption's number format makes Excel show the upper limit as "2." with a stray decimal point. It should read "2". *(layout or craft)*

The verdict: The SB-2531 results are correct throughout, and the workbook is well built and clearly laid out. However, its contamination check can miss late-amplifying blank wells in future studies, and the requested confirmation of an independent check was not supplied.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All SB-2531 fold changes, intervals and p values matched my separate recalculation, and every dropped well is listed with its rule and reason. | Every SB-2531 fold change, interval and p value matches an independent recalculation, with every dropped well listed by rule and reason. | Every SB-2531 result matches an independent recalculation, with live formulas, one limits sheet, and a full list of exclusions with reasons. |
| What holds it back | No reply confirms the independent check, and the contamination test ignores blank wells that amplify at cycle 38 or later. | No reply confirms the independent check, and the contamination test ignores blank wells amplifying at cycle 38 or later, contrary to the SOP. | The contamination check ignores blank wells amplifying at cycle 38 or later, and the requested reply confirming an independent check is missing. |
| Why this grade | The study results are right, the table and figure are ready for the report, and input errors are caught. The missing confirmation and a rare contamination-check gap are real but quickly fixed; most professionals' workbooks would have more faults. | The workbook is correct for this study, easy to use and ready for the report. It falls short of top marks because the requested confirmation is missing and one contamination rule needs fixing before future studies. | The study's numbers are right and the table and figure are ready for the report. However, one contamination rule departs from the lab procedure for future studies, and the director's requested confirmation was not supplied. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. This study's results are sound: no control well read at cycle 38 or later. But the lab will reuse the workbook, and it could pass a contaminated plate that the written procedure would fail.
  - Make the contamination check count any signal in the blank and no-enzyme wells, including at cycle 38 or later, on all twelve plates, then retest it. (25 minutes)
  - Open the workbook in Excel 2019 on a bench computer, re-paste one plate and print the results, because it was only tested in other software. (10 minutes)
  - Correct the bench instruction on copying from the study setup file, saying which group and gene columns to copy, because the columns do not line up. (5 minutes)
- **45 minutes** (counts). The results for this study are right and match an independent recalculation. But the workbook will be reused, and its contamination check departs from the written procedure, so a later contaminated plate could pass unnoticed.
  - Make the contamination check count every blank or no-enzyme well with a reading, even at cycle 38 or later, on all 12 plates, then retest with a contaminated example. (25 minutes)
  - Open the workbook in Excel 2019 on a lab computer, paste one plate again and print the Results sheet, because it was only tested in different software. (15 minutes)
  - Correct the instruction on copying from the study setup file: say which columns to copy for groups and genes, since the layouts do not fully match. (5 minutes)
- **45 minutes**. The results for this study are right; my own recalculation matches them. But the lab will reuse the workbook, and its contamination check departs from the written procedure, so a contaminated plate could pass unnoticed.
  - Correct the contamination check so blank and no-enzyme wells reading at cycle 38 or later count as detected, on all 12 plates, then test it with a late-reading control. (25 minutes)
  - Open the workbook in Excel 2019 on a bench PC, re-paste one plate and print Results, because it was only tested in LibreOffice. (15 minutes)
  - Correct the bench instructions on copying from the study setup file: say which columns to copy for groups and genes, since the layouts differ. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The contamination check ignores any blank or no-enzyme control well that reads at cycle 38 or later. The lab procedure says that cutoff does not apply to controls, so a contaminated plate for a weakly expressed gene could pass. The workbook does not disclose this choice. *(reasoning or advice)*

Slips that would do no harm:

1. The bench instructions say blocks can be copied straight from the study setup file because the columns match. The gene table has two extra columns before Plate, and the group table has an extra Pools column, so a straight copy fails or is flagged. *(fact or figure)*

The verdict: The workbook's results for this study are correct, and its table, figure and exclusion list are clear and traceable. Before reuse, fix the contamination check, which can pass a bad plate when a control well reads very late, and correct one copying instruction.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns pasted plate exports into correct, traceable SB-2531 results with live formulas, wrong-plate checks, a full exclusions list and a report-ready table and figure. | Live, locked formulas carry raw plate exports through to correct SB-2531 calls, with every excluded well listed by rule and reason. | It takes raw plate exports to correct, SOP-formatted calls with live formulas, traces every excluded well, and catches mismatched or misplaced pastes. |
| What holds it back | The contamination check ignores blank wells at cycle 38 or later, against the SOP, so a contaminated plate for a weakly expressed gene could pass. | Contamination controls reading at cycle 38 or later are silently ignored, against the SOP, so a contaminated weak-gene plate could pass. | The blank and no-enzyme control check ignores wells at cycle 38 or later, so a contaminated plate for a weakly expressed gene could pass unnoticed. |
| Why this grade | The study results are right and usable now, and the workbook handles difficult statistics and exclusions better than most would. One contamination rule is misread; it does not affect this study but needs a small formula fix. | The current study's results are right, checked and report-ready, and the workbook handles failures cleanly. One contamination rule is misapplied for rare late-reading controls, which needs a small fix but does not change this study. | This study's results are right, independently checked and ready for the report, and the workbook is sturdier than most would build. One contamination rule is misread and needs fixing, but it changes nothing in this study. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed SB-2531 independently in Python from the raw exports: all 25 table rows match Results (n, fold change, CI, p, Holm p, call).
- Plate efficiencies, R², curve points, NTC/NRT gaps and geNorm M (0.160, 0.141, 0.138) match Checks. All five acceptance checks pass, as the message states.
- Compared the pasted wells on P1 to P8 with the input exports cell by cell: no differences.
- Exclusions: the 36 listed rows match my own list of omitted, dropped, ND and REPEAT wells, samples and standards, with the right SOP clause.
- Built 11 made-up studies (up to 12 plates, 8 groups, 4 references; failed plates, REPEAT in a reference, ties, two-well sets, n&lt;3, high M, missing or wrong plate, no solvent control) and recalculated them in LibreOffice. Results matched my code or the workbook's documented rule.
- Cleared all inputs and recalculated: no #N/A or #DIV/0! anywhere, and the tables are blank.
- Functions: nothing newer than Excel 2019 (TEXTJOIN, MAXIFS, BETA.DIST, BETA.INV), no macros and no external links.
- Locking: every sheet is protected with no password. Only the Setup input cells and the plate paste columns are unlocked.
- Limits: all SOP limits are named cells on the SOP limits sheet, and the values match the SOP.
- Viewed rendered pages for Results, Checks, Exclusions, Setup and Instructions: landscape where required, readable, and the figure matches the table with lines at 2 and 0.5.
- Checked the message's claims (late wells more than 15 cycles out, vtg1 controls beyond the last fitted standard, hsp70l REPEAT, calls table): correct.
- Compared the Setup column layout with the study setup file: the Genes and Groups blocks do not line up fully.

Inspector 2:

- Rebuilt SB-2531 from the raw exports in Python (well rules, curves, NF, geNorm M, Welch, Holm, calls): all 25 result rows, efficiencies, M values and calls match the workbook
- Compared the pasted P1 to P8 tabs with the supplied exports cell by cell: no differences
- Recalculated the workbook in LibreOffice: no cached value changed and no error cells
- Ran 6 made-up studies, up to 12 plates, 8 groups and 4 reference genes, with REPEAT, ND, n&lt;3, failed plates and shuffled order: all 195 result rows match my own calculation
- Blank workbook: no #N/A or #DIV/0!, and results stay blank
- Failed reference plate, unstable reference gene, REPEAT in a reference gene, swapped plates, unreadable Ct and stray data: each is flagged, held or listed with a reason
- Changed one vtg1 NTC well on P8 to Ct 38.2, 0.48 cycles after the latest sample at 37.72: the workbook still reports 6.2 PASS and ALL ACCEPTANCE CHECKS PASSED
- Function list: nothing that needs 365, no macros and no external links. The Welch p value uses BETA.DIST, so fractional degrees of freedom are kept
- Locking: only the Setup inputs and the plate paste columns are unlocked, with no password
- Viewed the Results, Checks and Exclusions pages: landscape, readable, and the figure matches the table
- Checked the figures in the message against my calculation: they agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Amplification base E (percent efficiency) = 10^(-1/slope) from mean Ct of standards: eef1a1l1 1.968 (96.8%); rpl13a 1.937 (93.7%); rpl8 1.982 (98.2%); cyp1a 1.948 (94.8%); gstp1 1.965 (96.5%); hsp70l 1.915 (91.5%); cyp19a1b 1.943 (94.3%); vtg1 1.950 (95.0%). All R2 above 0.999. vtg1 is fitted on five points because STD6 is ND. gstp1 STD3 loses well G9 before the fit.
   - The work **agrees**
2. Replicate rule 4.6 drops seven single wells: eef1a1l1 F4, rpl13a C8, cyp1a D12, gstp1 A6 and G9, cyp19a1b E2, and hsp70l C7, after which hsp70l 2531-W100-3 still differs by 0.69 cycles and becomes REPEAT. Operator omissions: rpl8 D7, cyp1a B5, vtg1 E11. vtg1 ND samples: 2531-DW-1, 2531-PC-1, 2531-PC-3, 2531-PC-4, plus STD6.
   - The work **agrees**
3. All acceptance checks pass: geNorm M eef1a1l1 0.16, rpl13a 0.14, rpl8 0.14 (limit 0.50); NTC/NRT detections (eef1a1l1 NTC 36.41, rpl13a NRT 35.21, rpl8 NRT 36.96) are all more than 5 cycles after the latest sample; cyp1a is UP in the positive control; no solvent control call.
   - The work **agrees**
4. WAF groups vs dilution water, fold change (95% CI), Holm-adjusted p, call: cyp1a W10: 1.01 (0.81-1.25), adj p 0.947, NC; cyp1a W100: 1.71 (1.30-2.26), adj p 0.009, NC; cyp1a W1000: 6.38 (5.03-8.08), adj p &lt;0.001, UP; gstp1 W10: 0.90 (0.72-1.13), adj p 0.309, NC; gstp1 W100: 1.34 (1.08-1.67), adj p 0.042, NC; gstp1 W1000: 3.04 (2.36-3.91), adj p &lt;0.001, UP; hsp70l W10: 1.19 (0.72-1.95), adj p 0.688, NC; hsp70l W100: 0.81 (0.51-1.27), adj p 0.688, NC; hsp70l W1000: 1.28 (0.81-2.02), adj p 0.688, NC; cyp19a1b W10: 1.10 (0.82-1.47), adj p 0.451, NC; cyp19a1b W100: 2.20 (1.57-3.08), adj p 0.004, UP; cyp19a1b W1000: 7.67 (6.19-9.51), adj p &lt;0.001, UP; vtg1 W10: 1.30 (0.56-2.99), adj p 0.478, NC; vtg1 W100: 1.52 (0.69-3.36), adj p 0.478, NC; vtg1 W1000: 17.89 (8.19-39.08), adj p 0.002, UP. hsp70l W100 has n = 3 vs 4.
   - The work **agrees**
5. UP calls among WAF groups are only: cyp1a, gstp1, cyp19a1b and vtg1 at 1000 mg/L, and cyp19a1b at 100 mg/L. cyp1a and gstp1 at 100 mg/L are significant but below two-fold, so NC. hsp70l has no calls.
   - The work **agrees**
6. Control comparisons, unadjusted p. PC vs SC: cyp1a PC: 48.56 (38.67-60.99), p &lt;0.001, UP; gstp1 PC: 2.44 (1.65-3.60), p 0.002, UP; hsp70l PC: 1.00 (0.71-1.41), p 0.981, NC; cyp19a1b PC: 0.96 (0.71-1.29), p 0.736, NC; vtg1 PC is NQ because 3 of 4 pools are ND. SC vs DW, all NC: cyp1a SC: 0.85 (0.72-1.01), p 0.061, NC; gstp1 SC: 0.92 (0.63-1.32), p 0.562, NC; hsp70l SC: 0.95 (0.61-1.50), p 0.802, NC; cyp19a1b SC: 0.93 (0.69-1.26), p 0.570, NC; vtg1 SC: 0.92 (0.35-2.46), p 0.848, NC.
   - The work **agrees**
7. Confidence limits need unrounded Welch degrees of freedom. Excel's T.INV.2T cuts df to a whole number, which would give for example vtg1 W1000 7.42-43.12 instead of 8.19-39.08. An exact route in Excel 2019 is x = BETA.INV(0.05, df/2, 0.5) and t = SQRT(df\*(1-x)/x).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
