# Compile a gold and silver assay order

[All jobs](../../../README.md) › [Science](../../README.md) › [Chemical Technicians](../README.md) › everyday assignment for O\*NET task 1538

> **O\*NET task:** Compile and interpret results of tests and analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compile fire assay and silver results for an 80-sample drilling order, check all quality control, and list what must be run again. |
|:---|:---|
| Employer (invented) | Tijeras Arroyo Assay, Albuquerque, NM |
| To hand over | Excel workbook |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Thursday, Jan 15, 2026
>
> WO 26-0017, Palo Seco, Sawtooth Draw RC. It's yours from here. I'm on leave from tomorrow and back Feb 2.
>
> Bench work is finished. Nothing has been compiled. I need the compiled workbook for the order, built to section 7 of TAA-QC-04: Results, QC, Repeats, CRM log, Calc. One .xlsx, named WO26-0017_compiled.xlsx. Latoya signs the certificate off it at noon tomorrow, and Mason loads the furnace from your Repeats sheet in the afternoon, so both have to be able to use it without asking you anything.
>
> Where things stand:
>
> - Trays T1 to T4 cover all 80 samples. T2 lost its CRM, so Mason re-fired the whole tray as T5. I have not looked at T5.
> - G1 is the gravimetric tray for the over-limits we knew about on Monday.
> - D1 and D2 are the silver digests. Luz had nebulizer trouble partway through D1. Her comment is in the export.
> - I have not checked any other QC. Check all of it, including what looks fine.
>
> Please be strict about these:
>
> 1. Every line on Deborah Johnson's list appears, in her order, with her sample numbers. Bench sheets use the last three digits of our lab number.
> 2. Nothing goes in as a number unless it passed. Use the entries in 5.3 for the rest.
> 3. Round once, at the end.
> 4. Formulas stay live. Latoya will click through to the reading and the weight.
> 5. On the QC sheet, the tray and batch decisions go at the top, in plain words, with the reason. If the CRM log tells her something she has to act on, put that there too.
>
> Files:
>
> - PSX-26-001_sample_list.xlsx
> - WO26-0017_bench_sheets.xlsx
> - AA_export_Au_WO26-0017.csv
> - AA_export_Ag_WO26-0017.csv
> - CRM_certificates_BR-106_118_131.pdf
> - CRM_log_Au-AA30.xlsx
> - TAA-QC-04_QC_and_reporting_rules.pdf
>
> Samuel Gardner

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AA\_export\_Ag\_WO26-0017.csv](inputs/AA_export_Ag_WO26-0017.csv) · CSV table, 8 KB
- [AA\_export\_Au\_WO26-0017.csv](inputs/AA_export_Au_WO26-0017.csv) · CSV table, 11 KB
- [CRM\_certificates\_BR-106\_118\_131.pdf](inputs/CRM_certificates_BR-106_118_131.pdf) · PDF, 7 KB
- [CRM\_log\_Au-AA30.xlsx](inputs/CRM_log_Au-AA30.xlsx) · Excel workbook, 9 KB
- [PSX-26-001\_sample\_list.xlsx](inputs/PSX-26-001_sample_list.xlsx) · Excel workbook, 9 KB
- [TAA-QC-04\_QC\_and\_reporting\_rules.pdf](inputs/TAA-QC-04_QC_and_reporting_rules.pdf) · PDF, 6 KB
- [WO26-0017\_bench\_sheets.xlsx](inputs/WO26-0017_bench_sheets.xlsx) · Excel workbook, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO26-0017\_compiled.xlsx](output/WO26-0017_compiled.xlsx) · Excel workbook, 84 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Samuel,
>
> The compiled workbook for WO 26-0017 is ready. All 81 lines on Deborah's list are in, in her order. I recalculated every result separately from the raw files, and they all match the Results sheet.
>
> **The certificate can go out tomorrow, but five gold results are still open.** All silver is final.
>
> | Client no. | Lab no. | Au entry | Why |
> |---|---|---|---|
> | 118408 | 008 | PEND | T1 pot marked LOSS |
> | 118450 | 049 | PEND | T3 button 16.9 g, under the 25 g minimum |
> | 118467 | 066 | PEND | T4 pulp duplicate off by 29.6% (limit 15%) |
> | 118478 | 077 | PEND | T4 button 48.3 g with matte, over the 45 g maximum |
> | 118433 | 033 | >10.0 | 10.42 ppm on T5; G1 had already been fired |
>
> 118446 is LNR. From that line on, the client and lab numbers are offset by one more.
>
> **Trays and batches**
> - **T2 is rejected:** its CRM is 3.6 SD low. T5 passes and replaces it for all 20 samples.
> - **Everything else is accepted:** T1, T3, T4, G1, D1 and D2.
> - **D1:** the first readings of tubes 23 to 33 are void because the CCV failed. Luz's re-readings are used.
>
> **Latoya needs to act on BR-118**
> - The last nine BR-118 pots are all below the certified value, averaging 3.5% low. Eight in a row is the signal, so a corrective action must be opened before BR-118 is used again. I took her to be the lab manager named in 6.2.
> - T4 was the eighth, and T5 was then fired with BR-118. I found no corrective action in the files. T4 and T5 results still stand.
>
> **Mason has 13 pots to load**
> - There are nine Au-AA30 pots and four gravimetric pots, QC included. I put BR-106 on the gold tray so he isn't held up by BR-118.
> - The coarse duplicate of 008 needs a second split of the reject, pulverized before he loads.
> - The tray numbers (T6, G2), the pot order, the duplicate parents (049 and 008) and 4 g extra nitre on 077 are my choices. The nitre follows what worked on 071.
> - The bench sheets don't say how much pulp or reject is left, so he should check before weighing.
>
> **CRM log:** I left "By" blank on the five new rows for initials. Your separate CRM log file is unchanged, so those rows still need copying into it.
>
> The file is `output/WO26-0017_compiled.xlsx`.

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

- **Nothing**. Recalculated results match the workbook. The failed tray, lost pots, disagreeing duplicate and late over-limit sample are handled by the lab's rules. The signer gets clear decisions and warnings, and the furnace operator a usable loading list.
- **Nothing** (counts). Readings and weights match the lab records, failed tests are held back correctly, and the rejected tray is replaced. The furnace list is complete and the warning about the reference material is prominent. It can be signed from and loaded from.
- **Nothing**. Every client sample is listed, readings and weights match the lab records, failed tests are held back correctly, and the repeat list and quality warning are clear enough for both colleagues to act on.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is correct and ready to use. All 81 client lines, readings, weights and quality checks match the source files, unproven results are held, the reference-material bias is flagged to the manager, and the furnace list is complete. No mistakes were found.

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
| What it does best | It catches every buried quality problem, including the newly over-limit sample 033 and the BR-118 bias run, and turns each into a clear action. | Every trap in the data is handled correctly, and each reported number traces by live formula to its reading, weight and pass/fail check. | It catches every buried problem, including the new over-limit on 033 and the BR-118 bias run, and explains each decision plainly with live formulas. |
| What holds it back | The QC sheet runs long, with every lead button listed, and some explanatory text and method labels are typed rather than linked. | The QC sheet is long, and some explanatory text, such as sample numbers and bias dates, is typed rather than linked. | The QC and Calc sheets are long and dense, and some "why" text is typed, so it would not update if a decision changed. |
| Why this grade | Results follow the lab's rules, every number traces to its reading and weight, and failed pots are held correctly. The signer sees plain decisions first, and the furnace operator gets a ready loading plan avoiding the suspect reference material. | It rejects the bad tray, holds the right samples, catches the new over-limit and the drifting reference material, and gives the furnace operator a ready loading list. Most professionals would miss at least one of these. | Every fire-assay and silver result I recalculated matched. Failed samples are held, not given numbers. The manager gets clear decisions and a warning to act on, and the furnace operator gets a ready-to-load tray plan. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating the results from the raw readings and weights gave the same figures. Failed tests are held back correctly, the reference-material warning is prominent, and the furnace list is complete and ready to load from.
- **Nothing** (counts). All 81 samples are listed correctly, reported numbers match the raw readings, and failed or unfinished results are properly held. The quality decisions, warning to the manager and furnace loading list are clear enough to act on.
- **Nothing**. I recalculated every result from the raw readings and weights and all match. Failed or unfinished samples are held correctly, quality decisions are clear and right, and the reload list is complete enough to work from.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is accurate and ready to use: every result traces to the right reading and weight, failed tests are held back, and the reference-material warning and furnace reload list are clear. No mistakes were found.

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
| What it does best | It catches every buried quality problem, holds the right five gold results, and keeps each number traceable by live formula to reading and weight. | It catches every trap in the data, including the new over-limit on T5 and the BR-118 bias, with each number traceable to its reading. | It catches every buried problem, including the new over-limit on T5 and the BR-118 bias, and keeps each result traceable through live formulas. |
| What holds it back | Some plain-word reasons, such as "Duplicates pass", are typed text that would not update, and the QC sheet is long to scroll. | The QC sheet is long, and Latoya must still notice that some tray decisions' wording is fixed text rather than fully live. | Some decision reasons and the Repeats list are typed text, so they would not update if a reading or weight changed. |
| Why this grade | All 81 lines are right and in order, the bad tray is rejected, and the drifting reference material is flagged for action. The furnace list is ready to load. Most professionals would miss at least one of these. | Every result is right, and doubtful ones are held back with reasons. The signer gets clear decisions and the bias warning. The furnace operator gets a ready loading list. Most professionals would miss at least one of these points. | All 81 samples are reported correctly, unproven results are held back, and the drifting reference material is flagged. The signer and furnace operator can both act without asking questions. Most professionals would miss or muddle at least one trap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 164 fire-assay pots and digest tubes from the AA exports and bench sheets: readings, DF, weights, buttons, run/seq and remarks on Calc all match
- Compared all 81 Results lines with the client list: order, sample numbers, holes, depths and lab numbers match; 118446 is LNR and the lab-number offset after it is handled
- Rebuilt every reported Au and Ag value with LOD, over-limit and rounding rules: all match, including trailing-zero display
- Recomputed the G1 gravimetric pairs, flux blank correction, oz/ton and BR-131 recoveries: all match; AA Au on 052 and AA Ag on 072 correctly stand
- Checked ICV/CCV/CCB in all runs: only the AG0109 seq 46 CCV fails; the re-readings are used for D1-23 to D1-33
- Checked MB, CRM, PD, CD, buttons and LOSS: T2 fails at z -3.60; 066 PD fails at 29.6%; 008, 049 and 077 are void; everything else passes
- Checked that aqua regia and gravimetric certified values and the between-lab SD were used, not the four-acid values or confidence intervals
- Checked the CRM log: five rows added in firing order, BR-118 run of nine below certified, mean 2.345 ppm (3.5% low), T4 is the eighth
- Checked Repeats: 5 samples in 7 pots plus 6 QC pots = 13; 033 gravimetric in two pots; methods, reasons and client numbers are right
- Recalculated the workbook in LibreOffice: no cached value differs and there are no errors; formulas trace from Results to Calc reading and weight
- Viewed the Results, QC and Repeats page images: readable, with nothing cut off
- Checked the message's claims against the workbook and inputs: they hold

Inspector 2:

- All 208 AA pots and tubes on Calc were compared with the bench sheets and AA exports (reading used, DF, weight, button, remarks, run/seq). No differences. Diluted readings are used for OVR tubes, and the re-readings are used for D1-23 to D1-33.
- All 81 Results lines were compared with the client list for order, sample no., hole, from/to and lab no. All match, including 118446 as LNR and the lab-number offset after it.
- Au and Ag were recomputed independently for every sample from the raw files, with LOD, over-limit and rounding rules applied. Every reported number matches. PEND on 008, 049, 066 and 077 and >10.0 on 033 are correct.
- G1 gravimetric results were recomputed with the flux blank deducted: 013, 052, 071 and 072 in ppm and oz/ton, pair RPDs all under 5%, and rule 4.3 applied. All correct.
- Every Results formula was traced to its Calc row. Each points to the right sample and tray, and none reports from T2.
- All 55 ICV, CCV and CCB rows on QC match the exports. The only failure is the D1 CCV at seq 46 (84.8%), and it is handled per 2.2.
- Blanks, CRMs, PDs, CDs, buttons and losses were checked against section 3 and the certificates. Limits and the aqua regia Ag value are right. T2 fails at z -3.60, the 066 PD fails at 29.6% RPD, and the rest pass.
- BR-118 run in the CRM log was counted: 9 in a row below certified, T4 the eighth, mean 2.345 ppm (3.5% low). The sheet and message state this correctly.
- The Repeats sheet was checked against sections 3 and 4: 9 AA pots (008, 049, 066 x2, 077, MB, CRM, PD, CD) and 4 gravimetric pots (033 x2, CRM, flux blank). Complete, and BR-118 is avoided.
- The workbook was recalculated in LibreOffice. Values are unchanged with no errors. The Results, QC decisions and Repeats page images viewed are readable.
- The message's statements on trays, open results, bias signal and repeats were checked against the workbook and inputs. They are consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tray and batch decisions: T1, T3, T4, T5, D1, D2 and G1 accepted; T2 rejected (BR-118 found 2.207 ppm against 2.43, z = -3.60). Samples 021-040 take Au from T5 (BR-118 2.374, z = -0.90), not T2.
   - The work **agrees**
2. Au is held as PEND for four samples: 008 (pot marked LOSS), 049 (lead button 16.9 g, under 25), 077 (button 48.3 g, over 45), 066 (pulp duplicate 4.61 vs 3.42 ppm, RPD 29.6%, limit 15%). Their Ag results stand.
   - The work **agrees**
3. Sample 033 reads 10.42 ppm Au in T5 (9.50 in rejected T2), so it is over the 10 ppm limit with no gravimetric run: reported as >10.0 and listed for Au-GR in two pots.
   - The work **agrees**
4. Gravimetric results: Au 013 = 14.55 ppm (0.424 oz/ton), 071 = 21.63 (0.631), 072 = 11.51 (0.336); Ag 013 = 183 ppm (5.35 oz/ton), 052 = 131 (3.82), 071 = 262 (7.63), after subtracting the 0.021 mg flux blank. 052 Au stays at AA 6.86 and 072 Ag stays at AA 90.3.
   - The work **agrees**
5. D1 silver CCV failed at 1.696 mg/L against 2 (-15.2%). Readings for tubes D1-23 to D1-33 before it are void and the re-readings after recalibration are used, e.g. sample 030 = 30.1 ppm, 029 = 17.1 ppm.
   - The work **agrees**
6. Counts over 81 client lines: one LNR (118446, line 46, not received). Au: 65 AA values, 7 &lt;0.005, 3 gravimetric, 1 >10.0, 4 PEND. Ag: 66 AA values, 11 &lt;0.5, 3 gravimetric, none held.
   - The work **agrees**
7. CRM log gains five pots (T1 BR-106 0.602, T2 BR-118 2.207, T3 BR-106 0.625, T4 BR-118 2.337, T5 BR-118 2.374). BR-118 is then nine in a row below certified (six earlier plus three), a bias signal under 6.2: tell the lab manager and open a corrective action before the next tray using BR-118. Results are not held for it.
   - The work **agrees**
8. Repeats: one Au-AA30 tray with 008, 049, 077 in one pot each and 066 in two, plus MB, CRM, PD and CD (9 pots); one gravimetric tray with 033 in two pots plus CRM and flux blank (4 pots).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
