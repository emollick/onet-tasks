# Interpret fire debris GC/MS data for ten items

[All jobs](../../../README.md) › [Science](../../README.md) › [Forensic Science Technicians](../README.md) › everyday assignment for O\*NET task 1573

> **O\*NET task:** Interpret laboratory findings or test results to identify and classify substances, materials, or other evidence collected at crime scenes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read the instrument data from ten items collected after a suspicious house fire, decide which contain ignitable liquids, classify each one, and complete the lab's interpretation worksheet. |
|:---|:---|
| Employer (invented) | Derryfield Testing Group, Inc., Manchester, NH |
| To hand over | Completed four-tab Excel interpretation worksheet |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **LIMS work order WO-26-40718**  
> **Queue:** Fire Debris, data interpretation  
> **Opened:** Fri 12/11/2026 08:20 by Joan Hollis, Technical Lead (jhollis@derryfieldtesting.com)  
> **Due:** Tue 12/15/2026, noon  
> **Case:** FD26-1187, Queen City Regional Fire Investigation Unit, Inv. Bobby Warren
>
> Data's in on the Tannery Row fire. Need it interpreted.
>
> Ten items: seven from the house and yard, one set of clothing, one pair of gloves, one trip blank. Andrea Dixon extracted on 12/07 and ran everything 12/08 on GC/MS-3. No re-runs planned, cans are back on the shelf.
>
> Do this:
>
> 1. Check the run QC.
> 2. Work each item against the reference runs. Decide whether there's an ignitable liquid in it and, if so, what class.
> 3. Fill in the FD-F-12 worksheet, all four tabs, per WI-FD-07. Use the WI wording for the result statements.
>
> Hand back the one completed workbook (.xlsx), saved as `FD26-1187_interpretation.xlsx`. Leave the initials and signature blocks blank. They get signed on the printout.
>
> Don't write a report. Regina Peters builds it straight from tab 4, so the result statements have to be ready to paste. William Pierce is second reader and works from the basis column with the chromatograms open. Cite retention times and run numbers there so he can follow you.
>
> Attached:
>
> - `FD26-1187_evidence_submission.pdf`
> - `FD26-1187_sequence_log.csv`
> - `FD26-1187_chromatograms.pdf`
> - `FD26-1187_peak_report.xlsx` (TIC peaks, ion peaks, daily target RTs)
> - `Reference_chromatograms_Dec2026.pdf`
> - `WI-FD-07_interpretation.docx`
> - `FD-F-12_worksheet_FD26-1187.xlsx` (blank, items loaded)
>
> JH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FD-F-12\_worksheet\_FD26-1187.xlsx](inputs/FD-F-12_worksheet_FD26-1187.xlsx) · Excel workbook, 13 KB
- [FD26-1187\_chromatograms.pdf](inputs/FD26-1187_chromatograms.pdf) · PDF, 897 KB
- [FD26-1187\_evidence\_submission.pdf](inputs/FD26-1187_evidence_submission.pdf) · PDF, 7 KB
- [FD26-1187\_peak\_report.xlsx](inputs/FD26-1187_peak_report.xlsx) · Excel workbook, 153 KB
- [FD26-1187\_sequence\_log.csv](inputs/FD26-1187_sequence_log.csv) · CSV table, 3 KB
- [Reference\_chromatograms\_Dec2026.pdf](inputs/Reference_chromatograms_Dec2026.pdf) · PDF, 655 KB
- [WI-FD-07\_interpretation.docx](inputs/WI-FD-07_interpretation.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FD26-1187\_interpretation.xlsx](output/FD26-1187_interpretation.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The FD26-1187 worksheet is complete on all four tabs. The run QC passes, and five items contain an ignitable liquid. Initials and signature blocks are blank.
>
> **Run QC:** All checks pass. Internal standard recoveries run from 73 % (Item 3) to 119 % (Item 2) of the strip blank. The strip blank has trace toluene, which is recorded on tab 1.
>
> | Item | Call | Carbon range | Reference |
> |---|---|---|---|
> | 1, living room carpet | Gasoline | N/A | RL-014 |
> | 3, stair tread | Mixture: gasoline and heavy petroleum distillate | C11 to C22 (distillate) | RL-014, RL-031 |
> | 7, liquid from fuel container | Gasoline | N/A | RL-013 |
> | 8, work pants | Medium petroleum distillate | C9 to C12 | RL-022 |
> | 9, gloves | Medium isoparaffinic product | C9 to C12 | RL-040 |
> | 2, 4, 5, 6, 10 | No ignitable liquids identified | N/A | N/A |
>
> **Needs fixing before the report goes out**
> - **Extraction time:** The notes say 16 h at 65 °C. The custody record shows the items going to Andrea at 08:05 and back in the evidence room at 16:50 the same day, under 9 hours. One record is wrong, and she needs to correct it. It doesn't change my calls, because recoveries are in limits.
>
> **For William**
> - **Item 3:** The distillate falls between RL-031 and RL-032. I chose RL-031 as the closer overall; the class is the same either way.
> - **Item 5:** This is negative although the canine alerted there, so expect a question from Inv. Warren. Four of the 15 gasoline targets are present by retention time, but there is no gasoline pattern. No unburned flooring was submitted and we have no vinyl substrate run, so the substrate assignment rests on compound type.
> - **Item 6:** The heavy distillate block is filled in because WI-FD-07 section 5 calls for it when n-alkanes dominate. The 12 hits are from burned polyethylene, not a distillate.
> - **Item 8:** Ten of the 15 gasoline targets are present by retention time. Their ratios match the aromatics in mineral spirits, not gasoline.
> - **Item 9:** The trip blank is a 1-gal can and the gloves were in a 1-qt can, so it doesn't cover that can type. The strip blank is clean.
>
> The workbook is `output/FD26-1187_interpretation.xlsx`.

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

- **Nothing**. All ten findings agree with the instrument data and house rules, and the result statements are ready to paste. The two slips are in a background note on the work pants and change no finding, range or statement.
- **Nothing** (counts). All ten findings agree with the instrument data and reference runs. The worksheet is complete and the result statements use the required wording. The two small slips in the work pants note change no finding.
- **Nothing**. All ten findings agree with the instrument data and the lab's rules, and the result statements are ready to paste. The two slips in the work pants note change no finding, range or wording.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. For the work pants (Item 8), the basis note calls all ten gasoline marker compounds found "the aromatics of the distillate". One of them, n-dodecane, is a straight-chain alkane, so only nine are aromatics. The finding of no gasoline still holds. *(wording)*
2. For the work pants (Item 8), the basis note gives the C13 peak as 0.1 % of the C10 peak. The instrument data give 0.16 %, which rounds to 0.2 %. This is far below the 5 % cut-off, so the reported range does not change. *(fact or figure)*

The verdict: All ten items are called correctly, the quality checks and compound tables match the instrument data, and the result statements follow the lab's required wording. The only faults are two harmless slips in the supporting note for the work pants.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All ten calls hold up, including the gasoline and diesel-type mixture on the stair tread, each backed by checkable peak ratios against named reference runs. | All ten calls are right and backed by run numbers, retention times and peak ratios, including the gasoline and diesel-type mixture on the stair tread. | Every item is called correctly, with peak times, run numbers and height ratios the second reader can check directly against the chromatograms. |
| What holds it back | The basis notes are dense strings of numbers in small cells, and the work pants note has two harmless slips. | The basis notes are dense blocks of numbers, and the pants note wrongly counts n-dodecane as an aromatic. | The basis notes for the harder items are dense blocks of numbers in small cells, slow to read on the printout. |
| Why this grade | Every item is classified correctly, all four tabs are filled in by the lab's rules, and the result statements are ready to paste. The evidence for each call is more thorough than most analysts write down. | Every item is classified correctly, look-alikes such as burned vinyl and melted plastic are properly ruled out, and the result statements follow house wording. The second reader can trace each call. Only two harmless slips were found. | All ten findings hold up, including the gasoline and diesel-type mixture and the burned plastics that could mislead. Statements follow house wording and are ready to paste. The two small slips change nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten findings, carbon ranges and reference matches hold up against the instrument data, and the result statements follow the lab's wording. The two known slips sit in supporting notes and change no finding.
- **Nothing** (counts). All ten findings hold up against the instrument data and the lab's own rules, and the result statements are ready to paste. The two small slips sit in supporting notes and change no finding.
- **Nothing**. All ten calls, the carbon ranges and the report wording agree with the lab data and house rules. The two slips are small descriptive details in supporting notes and change no finding or report statement.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. For the melted plastic (Item 6), the results tab says a three-peak group appears at every carbon number from 8 to 23. The third peak, the diene, stops at 21, as the worksheet's own second tab says. The negative finding stands. *(fact or figure)*
2. For the work pants (Item 8), the basis column gives the C13 peak as 0.1 % of the C10 peak. The recorded heights give 0.16 %, which rounds to 0.2 %. Both are far below the 5 % cut-off, so the range is unchanged. *(fact or figure)*

The verdict: All ten items are called correctly, the quality checks and compound tables match the instrument data, and the result statements are ready to paste. The only errors are two tiny slips in supporting notes, and neither changes a finding.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every item is called correctly, with retention times, run numbers and peak ratios that let the second reader check each call directly. | All ten calls are sound, and each is backed by run numbers, retention times and peak ratios the second reader can check directly. | All ten calls hold up, each backed by retention times, run numbers and peak ratios that the second reader can check directly. |
| What holds it back | The basis column is packed with figures in long, dense cells that print very small and take effort to follow. | The basis cells are dense blocks of figures, slow to read on the printout, with two tiny slips on Items 6 and 8. | The basis column is dense, and the printed results tab is tiny, so the second reader must work through packed number strings. |
| Why this grade | All ten calls hold up, including the gasoline-diesel mixture and the burned-plastic lookalikes. Result statements are ready to paste, and it caught an extraction-time conflict in the records. The two slips change nothing. | Every sample is called correctly, including the tricky melted plastic, flooring and mixed-fuel stair tread. The report wording is ready to paste. It also caught a conflict in the lab's extraction times that many would miss. | Every item is correctly called, including the tricky mixture, the burned plastic and the dog-alert floor. Statements are ready to paste. It also caught a conflict in the extraction times. The two small slips change nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Run QC: test mixtures 13 of 13 in both runs, largest RT difference 0.005 min; ladder C7 to C24 complete; 13 solvent blanks with no EIP peaks and flat TICs; strip blank shows internal standard and trace toluene only. All as stated.
- Internal standard: all m/z 168 heights match the peak report; recoveries recalculated at 73 % to 119 %, all within 50 to 150 %. Item 7 correctly N/A.
- Tab 3: every RT, ND and count re-derived by script from the EIP list with the 0.020 min window. No discrepancies. Item totals 15/0/15/0/4/1/15/10/0/0; medium block 6 of 6 for Item 8; heavy block 24 of 24 for Item 3 and 12 of 24 for Item 6.
- Tabs 2 and 4: every cited retention time was checked against that item's run. All are present, except four in the Item 9 basis that are correctly cited as ladder RTs.
- Basis column ratios (m/z 105, 119, 57, naphthalene) recalculated for Items 1, 3, 5, 7, 8 and 9 and their references. All agree with the stated figures.
- Classes: Items 1 and 7 gasoline, Item 3 gasoline plus heavy petroleum distillate, Item 8 medium petroleum distillate, Item 9 medium isoparaffinic product, Items 2, 4, 5, 6 and 10 negative. All supported by the data.
- Carbon ranges: Item 3 C11 (15.8 %) to C22 (7.9 %), with C10 at 2.6 % and C23 at 4.3 %; Item 8 C9 to C12; Item 9 rounded outward to C9 to C12. All follow WI-FD-07 section 5.
- Item 3 reference: the distillate falls between RL-031 and RL-032. The choice of RL-031 is a disclosed judgement call and does not change the class.
- Result statements match the WI-FD-07 section 6 wording and section 4 examples. Comparison items 2 and 4 are correctly assigned.
- Template labels and formulas unchanged, initials and signature blocks blank, file name correct, and no clipped text in the rendered pages.
- Message: the 16 h extraction against custody times of 08:05 to 16:50 is a real conflict in the records and is correctly flagged. The trip blank can size remark is also correct.

Inspector 2:

- Tab 1: recomputed all internal standard heights and percentages from the m/z 168 peaks. All match, 73 % to 119 %, within limits.
- Tab 1: TM-1 and TM-2 have 13 of 13 components with a largest RT shift of 0.005 min. The ladder is complete C7 to C24. All 13 solvent blank traces are flat. The strip blank shows the internal standard and trace toluene only. All as stated.
- Tab 3: re-ran every target lookup (ion match within 0.020 min of the daily RT) for all ten items and all three blocks. Every RT, ND and count agrees.
- Tab 3: the block choice follows WI section 5. Medium is filled for Item 8, heavy for Items 3 and 6, N/A elsewhere.
- Item 1: C3, C4, indane and naphthalene ratios fit RL-014. The gasoline call is sound and the quoted percentages are right.
- Item 3: gasoline plus heavy petroleum distillate confirmed. The 5 % rule gives C11 (15.8 %) to C22 (7.9 %), as stated. RL-031 and RL-032 fit about equally well, so choosing RL-031 is defensible, and the closeness is disclosed.
- Item 5: no gasoline pattern. The C3 ratios are wrong for gasoline and C4 alkylbenzenes and methylindanes are absent. The negative call is sound.
- Item 6: matches burned polyethylene SR-11, with no alkylcyclohexanes, pristane or phytane. The negative call is sound.
- Item 7: matches unweathered gasoline RL-013. The quoted ratios are right.
- Item 8: matches RL-022. The range C9 to C12 is right under the 5 % rule and the aromatic ratios exclude gasoline.
- Item 9: the same 14 peaks as RL-040. The range C9 to C12 is right when rounded outward.
- Items 2, 4 and 10: negative calls confirmed against the peak lists.
- Result statements checked against WI section 6 wording and section 4 examples. All conform.
- Template headings and preloaded cells are unchanged, and initials and signature blocks are blank. Rendered tabs 2 and 4 show no clipped text in the parts viewed.
- The extraction time conflict raised in the message (16 h against custody 08:05 to 16:50) is real and correctly described.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run QC passes: 13 of 13 test mix components in both runs, RTs agree within 0.005 min; C7 to C24 all present; 13 solvent blanks have no EIP peaks; strip blank shows only internal standard plus trace toluene at 2.81 min. Internal standard recoveries (m/z 168 height against 369,420): Items 1-6 = 89, 119, 73, 95, 106, 91 %; Items 8-10 = 104, 99, 113 %; Item 7 is N/A (neat liquid).
   - The work **agrees**
2. Item 1 contains gasoline, with carpet and pad pyrolysis products (styrene, 2,4-dimethyl-1-heptene, alpha-methylstyrene). 15 of 15 gasoline targets, and C2 to C4 alkylbenzene groups in the proportions of RL-014. Comparison Item 2 is negative (0 of 15).
   - The work **agrees**
3. Item 3 contains a mixture of gasoline and a heavy petroleum distillate, C11 to C22 by the 5 % rule (C10 is 2.6 %, C22 about 8 %, C23 about 4 % of tallest m/z 57 peak). 24 of 24 heavy targets including pristane and phytane. C3-alkylbenzenes are far too strong for diesel alone: 1,2,4-trimethylbenzene to dodecane is about 1.4, against 0.25 in RL-031. References RL-014 and RL-031 (RL-032 defensible). Terpenes are from the softwood, as in comparison Item 4.
   - The work **agrees**
4. Item 7 contains gasoline: 15 of 15 targets, light end from C6 and toluene present, best match RL-013.
   - The work **agrees**
5. Item 8 contains a medium petroleum distillate, C9 to C12, best match RL-022, with 6 of 6 medium targets. It also shows 10 of 15 gasoline targets, but these are the minor aromatics of mineral spirits; n-alkanes dominate and the naphthalenes are absent, so it is not gasoline.
   - The work **agrees**
6. Item 9 contains a medium isoparaffinic product, C9 to C12 after rounding outward (5.655 to 7.71 min), best match RL-040. Branched alkanes only, with no n-alkane series, no aromatics and essentially no cycloparaffins.
   - The work **agrees**
7. Items 2, 4, 5, 6 and 10 are negative. Item 5: only 4 of 15 gasoline targets (1,2,4-trimethylbenzene, indane, 2- and 1-methylnaphthalene), no tetramethylbenzenes or methylindanes, toluene/styrene/indene/naphthalene pattern of vinyl and wood pyrolysis, despite the canine alert. Item 6: diene/alkene/alkane triplets from C8 to C23 match burned polyethylene (SR-11); 12 of 24 heavy targets, all n-alkanes, with no pristane, phytane or alkylcyclohexanes. Item 4: pine terpenes only. Item 10: internal standard only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
