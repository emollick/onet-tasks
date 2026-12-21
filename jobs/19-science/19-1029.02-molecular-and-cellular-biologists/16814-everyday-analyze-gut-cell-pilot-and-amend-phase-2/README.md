# Analyze gut-cell pilot and amend Phase 2 design

[All jobs](../../../README.md) › [Science](../../README.md) › [Molecular and Cellular Biologists](../README.md) › everyday assignment for O\*NET task 16814

> **O\*NET task:** Compile and analyze molecular or cellular experimental data and adjust experimental designs as necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work up pilot viability and barrier-resistance data on a pig feed additive, then revise the main experiment's doses, timing, run number and plate maps. |
|:---|:---|
| Employer (invented) | Crabtree Bioassay Laboratories, Raleigh, NC |
| To hand over | Excel analysis workbook and completed protocol amendment (Word) with plate maps for every run |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 17) |
| Left for a person after the AI | **12 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** abigail.carlson@crabtreebioassay.com  
> **Cc:** brenda.ross@crabtreebioassay.com  
> **From:** Gabriel Friedman, Tillery Animal Nutrition  
> **Date:** Monday, November 16, 2026  
> **Subject:** CBL-2617, pilot numbers and what we do next
>
> Hi Abigail,
>
> Hope you're well! Brenda says the Phase 1 plates are all read, and that you're the one who turns them into something I can use. Otis's raw files and notes are attached, plus the protocol, our CoA and your blank amendment form (Brenda said you'd want that).
>
> Two things please:
>
> 1. An Excel workbook with the pilot worked up, raw readings through to final numbers, viability and TEER both. Clyde Delgado, our nutritionist, will go through it line by line, so live formulas where you can, and a front tab with the main results. Douglas is going to ask me first thing whether TGL-12 did anything against the DON, so please put a straight answer on that tab.
>
> 2. The amendment for Phase 2, filled in on your form as a Word file, with the plate maps for every run at the back (insert plates and the 96-well ones). We guessed at the doses and timing back in September, so change whatever the pilot says to change. I'll sign it once Brenda and Piotr have.
>
> Oh, and Clyde would love zinc oxide in there as a comparison, since that's what everyone used in nursery diets. 50 µM, on top of the DON, apical, same 2 h head start as ours. He's used that level on these cells before without trouble. He makes it up as a suspension in culture medium, not ethanol. Can it fit on the same plate?
>
> On money, I've got approval for up to eight insert plates in Phase 2. If three runs isn't enough, just put the number you need.
>
> Do you need more TGL-12? Reggie can run a jar up to Raleigh any day, he's always looking for an excuse. Just say on the form.
>
> Thanks so much,  
> Gabriel
>
> Gabriel Friedman  
> Technical Services, Tillery Animal Nutrition  
> Clinton, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CBL-2617\_TEER\_raw\_readings.xlsx](inputs/CBL-2617_TEER_raw_readings.xlsx) · Excel workbook, 14 KB
- [CBL-2617\_phase1\_bench\_notes.docx](inputs/CBL-2617_phase1_bench_notes.docx) · Word document, 39 KB
- [CBL-2617\_protocol\_v1.0.pdf](inputs/CBL-2617_protocol_v1.0.pdf) · PDF, 116 KB
- [CBL-2617\_viability\_plate\_reads.xlsx](inputs/CBL-2617_viability_plate_reads.xlsx) · Excel workbook, 14 KB
- [F-114\_protocol\_amendment\_form.docx](inputs/F-114_protocol_amendment_form.docx) · Word document, 38 KB
- [TGL-12\_certificate\_of\_analysis\_TA-2608-03.pdf](inputs/TGL-12_certificate_of_analysis_TA-2608-03.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CBL-2617\_F-114\_Amendment\_1.docx](output/CBL-2617_F-114_Amendment_1.docx) · Word document, 49 KB
- [CBL-2617\_Phase1\_results.xlsx](output/CBL-2617_Phase1_results.xlsx) · Excel workbook, 188 KB

CBL-2617\_F-114\_Amendment\_1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CBL-2617_F-114_Amendment_1.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CBL-2617_F-114_Amendment_1.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Gabriel,
>
> The pilot workbook and the Phase 2 amendment are ready. The amendment is filled in on form F-114, with plate maps for all six runs at the back.
>
> **For Douglas:** No, we couldn't detect TGL-12 doing anything against the DON at 30 µg/mL, the one dose we tried.
> - **24 h result:** cells kept 59% of their starting TEER with TGL-12 and 54% without. That 5-point gap is within run-to-run noise (95% CI −3.8 to 13.9, p = 0.24), and 48 h looks the same.
> - **What it doesn't show:** this isn't proof that TGL-12 fails. The pilot was small, and higher doses haven't been tried against DON.
>
> **What changes in Phase 2**
>
> | | September | Now | Why |
> |---|---|---|---|
> | DON | 2 µM | 2 µM | 49% TEER loss with 88% viability at 24 h |
> | Main timepoint | 48 h | 24 h | By 48 h only 49% of cells are viable |
> | TGL-12, µg/mL | 10, 50, 250 | 10, 30, 100 | 300 killed about half the cells; 100 is safe |
> | Runs, one insert plate each | 3 | 6 | Three runs give a 21% chance of seeing a 15-point benefit; six give 89% |
>
> - **Plates:** six is within your eight. We have four and need to order two. If the true benefit is only about 5 points, six runs will probably miss it.
> - **Zinc oxide:** it fits, and takes the last three insert positions. Clyde's suspension has no ethanol, so I've added ethanol to that group to match the others. There's no room for zinc oxide on its own, so we can't tell a direct zinc effect on TEER from protection against DON.
> - **TGL-12:** no more needed. We have 3.9 g and will use about 0.3 g, so Reggie will need another excuse.
>
> **For Clyde:** the workbook runs on live formulas throughout. I left out two inserts and one well under the protocol's rules: one low starting TEER, one punctured membrane and one well that got no reagent. Putting the two inserts back doesn't change the answer.
>
> **Before run 1**
> 1. Can you send at least 0.1 g of zinc oxide, with its certificate and Clyde's suspension method? I've assumed you're supplying it.
> 2. Brenda will need to revise the quote for three more runs plus zinc oxide. I haven't put a price on it.
> 3. Otis should confirm the 96-well volume, as the protocol doesn't give one and I assumed 0.1 mL. He should also check stocks of 96-well plates and viability reagent.
>
> The signature and signing-date boxes are blank, ready for Brenda and Piotr, then you.
>
> Best,  
> Abigail
>
> Files are in output/:
> - CBL-2617_Phase1_results.xlsx
> - CBL-2617_F-114_Amendment_1.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The raw readings match the lab's files, the main results and number of runs hold up, and all twelve plate maps are complete. The inaccurate note on the Settings tab changes no result or decision.
- **Nothing** (counts). The results match the raw readings, the protocol's rules are applied correctly, and the form and all twelve plate maps are complete and consistent. The overstated note on the Settings tab changes no result or decision.
- **Nothing**. The results match the raw readings, the Phase 2 changes follow the protocol's own rules, and all twelve plate maps are consistent. The one overstated note about where fixed numbers sit changes no result or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Settings tab says it holds every fixed number used in the formulas. Some are typed directly into other tabs, including molecular weights, dosing volumes and the 0.05 behind the IC50 confidence ranges. The note should say so; no current result is wrong. *(wording)*

The verdict: The workbook and amendment are sound: the pilot figures check out, the front tab answers the TGL-12 question honestly, and the Phase 2 doses, timing, runs and plate maps follow the protocol. The only fault is a harmless overstatement on the Settings tab.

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
| What it does best | It applies every protocol rule correctly and carries the results into a ready-to-sign Phase 2 form with balanced, consistent plate maps for all six runs. | It applies the protocol's own rules to live-calculated pilot data and turns them into a Phase 2 amendment ready to sign, with every plate mapped. | It applies every protocol rule correctly, from damaged inserts to six runs, and balances ethanol so zinc oxide fits fairly on the same plate. |
| What holds it back | The Settings tab claims to hold every fixed number, but a few are typed into other tabs, which could briefly puzzle a line-by-line reviewer. | The Settings tab claims to hold every fixed number, but a few constants are typed directly into other tabs. | The Settings tab claims to hold every fixed number, but some are typed into other tabs, and the IC50 fitting tab is heavy to follow. |
| Why this grade | The sponsor gets a straight, honest answer, live calculations and a correct new design. It catches traps many would miss, such as the damaged insert and matching ethanol for zinc oxide. The only flaw is a harmless note. | It answers the TGL-12 question plainly and honestly, gets timing, doses and run count right, and catches the zinc oxide solvent mismatch. All twelve plate maps are supplied, and the only confirmed slip is a harmless note. | The sponsor gets an honest, plain answer, a fully live workbook and a form ready to sign with all twelve plate maps. Doses, timing and run numbers follow the pilot data, and only trivial slips were found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The results recalculate correctly, the new design follows the protocol's own rules, and the form and all plate maps are complete. The 48-hour safety figure is on the front tab, and that reading is only secondary.
- **Nothing** (the middle answer). The main results match my recalculation from the raw readings, the new design follows the protocol's own rules, and all plate maps are there. The loose word "safe" and some misplaced constants change no result or decision.
- **Nothing**. The barrier results and run-number calculation held up when recomputed, and the new plan follows the protocol's rules with complete plate maps. The loose word "safe" affects only a secondary 48-hour reading, and the workbook shows that figure.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Say in the message that 100 µg/mL is safe at 24 h only, and warn in amendment rows 7.3 and 7.4 that 48 h viability averaged 82%, below the 90% limit.
- **12 minutes** (counts). Say in the message that 100 µg/mL is safe at 24 h only, and add to the amendment's dose and 48 h reading rows that viability falls to 82% by 48 h.
- **15 minutes**. Say in the message, amendment and workbook front tab that 100 µg/mL passes only at 24 h, and warn that 82% viability at 48 h muddies those barrier readings.

### Confirmed mistakes

Mistakes that matter:

1. The message calls 100 µg/mL TGL-12 "safe" without a time limit. That holds at 24 h only; by 48 h viability averages 82%, below the protocol's 90% limit. The amendment keeps 48 h barrier readings at this dose without warning of that. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's Settings tab claims to hold every fixed number used in the formulas. Several are typed on other tabs instead, including the assumed 0.1 mL well volume, molecular weights and 50 mg per run. Current results are still correct. *(wording)*

The verdict: The pilot analysis, the Phase 2 design and all twelve plate maps are correct, and the TGL-12 answer is straight. The main fault is calling the top TGL-12 dose safe without saying it harms cells by 48 hours, when readings are still taken.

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
| What it does best | It applies every protocol rule correctly to the pilot data and turns the result into a complete, balanced six-run plan with matched ethanol. | It applies the protocol's own rules correctly to reset timepoint, doses and run number, then fits zinc oxide in with matched ethanol and complete plate maps. | It applies the protocol's rules correctly to the pilot data and turns them into a Phase 2 plan, with ethanol-matched zinc oxide and twelve plate maps. |
| What holds it back | It calls the 100 µg/mL dose safe without saying this holds only at 24 hours, though 48-hour readings at that dose continue. | It calls 100 µg/mL TGL-12 safe without saying that holds only at 24 h, though 48 h readings at that dose continue. | It calls the 100 µg/mL dose safe without saying this holds only at 24 h; by 48 h viability falls to about 82%. |
| Why this grade | The answer on the product is straight and properly cautious, the numbers check out, and the plan, dosing and all twelve plate maps are ready to sign. The unqualified "safe" needs one added sentence and changes no decision. | The main answers are right, traceable through live formulas and ready to sign. It catches traps many would miss, such as ethanol balance and cell passage limits. The unqualified "safe" needs one added sentence, not a redo. | The calculations, exclusions, doses, timepoint and run count follow the protocol, and Douglas gets a straight, properly hedged answer. The missing 48 h toxicity warning is a real gap, but it leaves the 24 h main test sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed TEER from the raw readings (cell-free subtraction, × 0.33, % of initial, run means, DON loss): every group mean matches the workbook.
- Recomputed the two-way ANOVA and planned comparison: 24 h difference 5.06, CI -3.83 to 13.95, p 0.238, residual SD 5.00; 48 h difference 2.53, p 0.595. All match.
- Recomputed viability and refitted all 12 logistic curves independently: means and the four geometric-mean IC50s with CIs match.
- Recomputed power with the non-central t: 21%, 48%, 74% and 89% for 3 to 6 runs. Six runs is right.
- Applied protocol 8.1 and 8.2: 2 µM DON, 24 h and TGL-12 at 10/30/100 µg/mL are the correct outcomes.
- Compared the raw tabs cell by cell with the input files: no differences.
- Checked exclusions (T1 C5, T2 B4, V2-24 C6) against protocol 6.3 and the bench notes: correct and complete.
- Switched the two bench-note exclusions to N and recalculated in LibreOffice: the workbook updates with no error cells.
- Checked stock concentrations, dilutions, ethanol balance, ZnO molarity, and TGL-12, DON and ZnO amounts: all correct.
- Counted all 12 plate maps: 3 inserts and 6 wells per group, no group repeats a position, and each group has three outer and three inner insert rows, as claimed.
- Checked form fields, quoted protocol text, stock counts, passages and names against the inputs: consistent.
- Looked at the page images for amendment pages 1 to 8 and workbook pages 1 to 14: readable, with no overlaps.

Inspector 2:

- Compared all 72 TEER insert rows and all six viability plates in the workbook with the input files: no transcription differences.
- Recalculated TEER % of initial and DON loss for every group, run and time with my own code: all match (DON 2 loss 48.6% at 24 h, 71.9% at 48 h).
- Checked exclusions against protocol 6.3 and the bench notes (T1 C5, T2 B4, V2-24 C6): correct and complete.
- Recalculated the two-way ANOVA: residual SD 5.00 at 24 h and 5.67 at 48 h; planned comparison +5.06 points, 95% CI -3.83 to 13.95, p = 0.24. All match.
- Refitted all 12 IC50 curves independently: geometric means 7.89 and 1.92 µM, 314 and 191 µg/mL, with CIs. All match.
- Computed power from the non-central t distribution: 21%, 48%, 74% and 89% for 3 to 6 runs. Six runs is right.
- Applied criteria 8.1 to 8.4: DON 2 µM, 24 h, and 10/30/100 µg/mL are correctly selected.
- Checked stock concentrations, dilutions, ethanol balance and the TGL-12, DON and ZnO quantities: all correct.
- Checked all 12 plate maps: 3 inserts and 6 wells per group, outer wells PBS, no position repeated between runs, outer/inner rows balanced 3 and 3.
- Recalculated the workbook in LibreOffice and switched exclusions and limits: no errors, and the figures update.
- Viewed the page images of the form and the 14 workbook pages supplied: legible, with no overlaps; signature and date boxes blank.
- Checked what is said about 100 µg/mL TGL-12 against the 48 h viability data: the 48 h toxicity is not mentioned in the message or the amendment.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Exclusions (three): run 1 insert C5 (0 h TEER about 832 ohm·cm2, below the 1,000 limit); run 2 insert B4 (membrane punctured at 12 h, excluded at all times); run 2 24 h viability well C6 (no reagent added). Run 3 6 h readings (short equilibration) are kept and noted.
   - The work **agrees**
2. Geometric mean IC50, top fixed at 100 and bottom at 0, fitted per run: DON 24 h about 7.9 µM (6.9, 8.9, 8.0; 95% CI 5.8 to 10.8); DON 48 h about 1.9 µM (95% CI 1.6 to 2.3); TGL-12 24 h about 314 µg/mL (95% CI 260 to 379); TGL-12 48 h about 191 µg/mL (95% CI 146 to 250). Small differences from fitting method are acceptable.
   - The work **agrees**
3. Challenge stays at 2 µM DON but the primary timepoint moves from 48 h to 24 h. At 24 h, 2 µM gives mean DON loss 48.6% and viability 88.1%. At 48 h, 2 µM fails (loss 71.9%, viability 48.7%) and 1 µM fails on viability (loss 43.3%, viability 68.7%). At 24 h, 1 µM (26.2% loss) and 4 µM (72.5% loss, 69.8% viability) fail. The 48 h reading no longer serves the primary question.
   - The work **agrees**
4. TGL-12 doses change from 10, 50 and 250 to 10, 30 and 100 µg/mL. At 24 h, viability at 100 µg/mL is 94.1% (lowest run 92.6%) and at 300 µg/mL is 52.7%. The old 250 µg/mL dose would have been cytotoxic. The high-dose-alone group becomes TGL-12 100 µg/mL.
   - The work **agrees**
5. Did TGL-12 work: not shown by the pilot. At 24 h, DON 2 + TGL 30 was 5.1 points of % of initial above DON 2 (run differences 6.5, 8.4, 0.3), p about 0.24 on the ANOVA residual (12 df). At 48 h the difference was 2.5 points, p about 0.60. The direction is favorable but the pilot was too small to settle it.
   - The work **agrees**
6. Phase 2 needs 6 runs, up from 3. The 24 h residual SD is 5.0 points, so the SD of a paired difference is about 7.1. Power to detect 15 points at two-sided alpha 0.05/3 with a paired t-test is about 0.21 with 3 runs, 0.74 with 5 and 0.89 with 6. Six insert plates is within the eight approved; 4 are in stock, so at least 2 must be ordered.
   - The work **agrees**
7. Zinc oxide fits on the same plate. DON + ZnO 50 µM becomes a seventh group: 7 groups x 3 inserts = 21, plus 3 cell-free = 24, filling the three positions that were empty. The satellite 96-well plate needs 7 x 6 + 6 = 48 of the 60 inner wells. ZnO is a reference outside the three-way Bonferroni adjustment, and its inserts still need ethanol balanced to 0.5%. Six insert maps and six 96-well maps are needed, with group positions changed between runs.
   - The work **agrees**
8. No more TGL-12 is needed. Dosing uses well under 1 mg per run and even 1 mL of fresh 40 mg/mL top stock per run is 240 mg over six runs, against 3.9 g on hand. The 400x ethanol stocks are TGL-12 4, 12 and 40 mg/mL and DON 0.8 mM.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
