# Evaluate and improve a heavy-metals test method

[All jobs](../../../README.md) › [Science](../../README.md) › [Quality Control Analysts](../README.md) › demanding assignment for O\*NET task 16976

> **O\*NET task:** Evaluate analytical methods and procedures to determine how they might be improved.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate an ICP-MS test for four toxic elements in mineral drinks and recommend changes that make it fit for seven products under tighter limits. |
|:---|:---|
| Employer (invented) | Stansbury Mineral Products, Inc., Salt Lake City, UT |
| To hand over | Word evaluation of up to six pages and an Excel calculation workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **60 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 60 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Stansbury Mineral Products, Inc., Salt Lake City, Utah**  
> **Notes of the TM-014 review meeting, Tuesday 19 May 2026**
>
> Present: Layla Owens (Quality Director, chair), Emeka Harris (QC Laboratory Supervisor), Jose Aguilar, Linh Cruz, Sergio Soto, Peggy Robinson (Operations), Alice Richards (Document Control). Raymond Edwards joined by telephone.
>
> 1. TM-014 (As, Cd, Hg and Pb by ICP-MS) was validated in 2023 on one product and now covers seven. The new elemental limits take effect on 3 August 2026.
> 2. Nine suggestions for improving the method have been collected in the register. Those present did not agree on which to adopt.
> 3. Ms. Robinson confirmed what is available. Spending on the method may not exceed \$4,000. There will be no new instrument and no additional staff. EL-02 can be released for nine days of verification work between 8 June and 31 July.
> 4. Each routine batch must still be finished within one attended shift.
>
> **Action item 1: QC Analyst. Due Wednesday 27 May 2026.**
>
> Please evaluate TM-014 and determine how it should be improved, so that it is fit for all seven products under the new limits. Ms. Owens will take your evaluation to the change control meeting on Friday 29 May and will decide from it.
>
> Please hand over two files:
>
> - **An evaluation in Word (.docx), no more than six pages.** State how well the method performs now for each element and product, and the reasons. State the changes you recommend, with the conditions to be used for each product, and what improvement the data support. Give a decision, with the reason, on each of the nine suggestions. Show that the plan fits the money, the instrument days and the shift. Note anything else Ms. Owens should know before she decides.
> - **An Excel workbook (.xlsx)** with the calculations behind the evaluation, arranged so that Mr. Harris can check them.
>
> A revised TM-014 and a verification protocol are not needed at this stage. They will be assigned after the decision.
>
> The method, validation report, QC log, raw instrument exports, the April trial, product data, equipment file, change procedure, supplier quotes and suggestion register are in the folder. Please work from these.
>
> Typed by A. Richards, 19 May 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-23\_Aguilar\_KED\_trial.eml](inputs/2026-04-23_Aguilar_KED_trial.eml) · email, 2 KB
- [EL-02\_equipment\_file\_extract.pdf](inputs/EL-02_equipment_file_extract.pdf) · PDF, 4 KB
- [ICPMS\_raw\_export\_EL-26-010\_to\_017.csv](inputs/ICPMS_raw_export_EL-26-010_to_017.csv) · CSV table, 54 KB
- [KED\_trial\_2026-04-22.csv](inputs/KED_trial_2026-04-22.csv) · CSV table, 16 KB
- [Product\_composition\_and\_limits.xlsx](inputs/Product_composition_and_limits.xlsx) · Excel workbook, 8 KB
- [QP-022\_rev3\_method\_changes\_extract.pdf](inputs/QP-022_rev3_method_changes_extract.pdf) · PDF, 3 KB
- [Supplier\_quotes\_May2026.xlsx](inputs/Supplier_quotes_May2026.xlsx) · Excel workbook, 6 KB
- [TM-014\_QC\_log\_Nov2025-Apr2026.xlsx](inputs/TM-014_QC_log_Nov2025-Apr2026.xlsx) · Excel workbook, 70 KB
- [TM-014\_rev6\_As\_Cd\_Hg\_Pb\_by\_ICPMS.docx](inputs/TM-014_rev6_As_Cd_Hg_Pb_by_ICPMS.docx) · Word document, 40 KB
- [TM-014\_suggestion\_register.xlsx](inputs/TM-014_suggestion_register.xlsx) · Excel workbook, 6 KB
- [VR-014\_validation\_report\_2023.pdf](inputs/VR-014_validation_report_2023.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TM-014\_evaluation.docx](output/TM-014_evaluation.docx) · Word document, 180 KB
- [TM-014\_evaluation\_calculations.xlsx](output/TM-014_evaluation_calculations.xlsx) · Excel workbook, 510 KB

TM-014\_evaluation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TM-014_evaluation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TM-014_evaluation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've written the evaluation of TM-014 (5 pages, Word) and the calculation workbook (Excel) for Mr. Harris to check. TM-014 is not fit for four of the seven products under the new limits: Liquid Magnesium 400, both Trailhead products and the Verdane base. One combined change should fix it within the money, the instrument days and the shift.
>
> **How it performs now**
> - **Arsenic:** results read 14–29 % high in six products. Bromide in the brine defeats the correction equation, and our chloride check, spikes and dilution tests cannot see it. In Liquid Magnesium 400, arsenic reads about 20 % low.
> - **Lead:** results read 33–211 % high. The calibration fit and the single internal standard cause this, not contamination. Corrected, I estimate every lot since November is below 0.5 µg.
>
> **What I recommend**
> - **Changes:** use helium mode for all four elements, with matched internal standards and a low-range weighted calibration. Weigh each aliquot, and add acid and gold for mercury.
> - **Dilutions:**
>
> | Dilution | Products |
> |---|---|
> | 1:50 | Sport Shot |
> | 1:100 | Kids, Trailhead Concentrate, Verdane base |
> | 1:200 | Basin Drops Original, Basin Drops Low-Sodium, Liquid Magnesium 400 |
>
> - **Suggestions:** adopt S-6 and reject the other eight as written. Reasons are in the document.
> - **Fit:** it costs \$953 to start and about \$2,095 in the first year. It uses all nine instrument days, and a batch ends at about 12:30.
>
> **What Ms. Owens should know before deciding**
> 1. **Liquid Magnesium 400 sits at the new arsenic limit.** The corrected average is 3.0–3.2 µg against a limit of 3, while TM-014 passes every lot. Better testing will start to fail this product, so it needs its own action now.
> 2. **There is no spare instrument day.** The lead quantitation limit (LOQ) just meets the 30 % rule for three products, and it still has to be proven over several runs.
> 3. **If approval slips past 3 August,** TM-014 can release only the three Basin Drops products.
>
> **Limits of the evidence**
> - The helium results come from one day, one analyst and one lot each of five products. Basin Drops Low-Sodium and Kids were not in the trial.
> - Sixteen of the 24 batches have no raw counts, so their corrected results are estimates. They are good enough to judge a product, not to re-report a lot.
> - I assumed typical product densities and one batch a week.
>
> The name and signature line is blank for you to complete.
>
> Files are in output/:
> - TM-014_evaluation.docx
> - TM-014_evaluation_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It finds the real causes, sets workable conditions for each product, rules on all nine suggestions and fits the limits. The wrong figures are small side points; correcting them would not change any decision.
- **Nothing** (the middle answer). It finds the real faults, rules on all nine suggestions and fits the money, days and shift. The slips are in supporting figures and change no decision. The tight lead detection limit is openly flagged as the main risk.
- **Nothing**. It answers everything asked, finds the real causes, and gives a plan that fits money, days and shift. The slips are small side figures or wording; none changes a decision, and the tight lead limit is openly flagged.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Require weighing at least the full target amount for the three borderline products, add the short-delivery calculation to the workbook, and correct the "all seven meet it" claims throughout. (40 minutes)
  - Average the method's own reported lead spike results, replace 122 % with about 116 % in the text, Table 4 and workbook, and label the recalculated figure separately. (20 minutes)
- **60 minutes** (counts)
  - Recalculate the three borderline products with the short pipette volumes, set a slightly larger minimum weighed sample so they stay under 30 %, and correct the claim, tables and workbook. (40 minutes)
  - Replace 122 % with the roughly 116 % average from the method's own logged results in the report text, comparison table and workbook, and label 122 % as a recalculation if kept. (20 minutes)
- **70 minutes**
  - Require full-weight portions or a slightly lower detection limit for the three borderline products, recalculate with real delivered volumes, and correct the claim in report, workbook and message. (45 minutes)
  - Replace 122 % with the roughly 116 % average from the method's own log in the report text, comparison table and workbook, labelling 122 % as a recalculation. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says all seven products meet the 30 % detection-limit rule without an exception. Three sit at exactly 30 % only if the pipette delivers full volume. With the short deliveries the report itself documents, they reach about 30.3 to 32 %. *(reasoning or advice)*
2. Lead spike recovery under the present method is given as 122 %. The method's own results give about 116 to 117 %. The 122 % comes from a recalculation with the proposed curve, so it overstates today's error and will not match the log. *(fact or figure)*

Slips that would do no harm:

1. The report says 5.8 g of product solids are sprayed into the instrument per batch, falling to 1.9 g. Those are the solids in the whole tubes; only about 0.14 g is sprayed now. The 68 % reduction still holds. *(fact or figure)*
2. The report says present-method results agree at every dilution, which is why nobody saw the arsenic error. Its own trial data show arsenic rising 17 % for the Verdane base and 20 % for Sport Shot between 1:50 and 1:200. *(reasoning or advice)*
3. A note on workbook sheet 9 says Sport Shot shows no bromide effect. The table above it shows bromide causing about 14 % of that product's reported arsenic, and the report counts it among the affected products. *(fact or figure)*
4. Table 1 prints the average arsenic for Trailhead Concentrate as 1.42 µg per serving. The log and the workbook give 1.4148, which rounds to 1.41. *(fact or figure)*

The verdict: A strong, checkable evaluation: it finds the true causes of the arsenic and lead errors and gives a workable plan within money, days and shift. It overstates compliance for three products with no margin, and misstates today's lead recovery.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It traces the false arsenic to bromide and the false lead to calibration and internal standard, then builds one combined fix that fits every constraint. | It finds the true causes of the arsenic and lead errors, including bromide, and turns them into one affordable plan with dilutions for each product. | It traces the arsenic and lead errors to their real causes from raw data and turns them into one affordable, schedulable change with product-specific conditions. |
| What holds it back | It claims all seven products meet the 30 % detection-limit rule, though three have no margin and slip just over with short pipette deliveries. | It says all seven products meet the 30 % detection-limit rule, but three sit exactly on it and slip over once short pipetting is counted. | It claims all seven products meet the 30 % detection-limit rule, but three have no margin and slip just over when the pipette under-delivers. |
| Why this grade | It finds hidden faults most analysts would miss, sets workable conditions for each product, rules on all nine suggestions and warns about Liquid Magnesium. The confirmed errors are small and do not change any decision. | The director can decide from it: causes, conditions, all nine suggestions, cost, days and shift are settled with evidence. Its errors, an overstated lead recovery and a too-confident detection-limit claim, do not change the right decision. | It finds the hidden bromide fault, warns that one product sits at the arsenic limit, rules on all nine suggestions and fits every constraint. The overstated lead recovery and thin detection-limit margin do not change the decision. |

<details>
<summary>1 report that did not hold when checked</summary>

- The headline gives a flat 20 % low for Liquid Magnesium 400. That comes from one trial lot at 1:200 only. The report's own corrected range for all lots implies about 12 to 18 % low, so the headline falls outside it. It should be given as a range or marked as a single-lot figure.
  - Dropped: Table 1 states the basis: trial lot against helium mode at the proposed dilution. 166 against 207 is −20 %; the all-lot high basis gives about −18 %.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all KED trial concentrations from raw counts (1/x2 fit; Ge-72, In-115, Bi-209): BDO 126, LMG 207 and 192, TEC 40, TSS 8.8, VMB 83 ug/L As, and blank LOQs of 0.028/0.009/0.013/0.037. All match.
- Recalculated per-serving means and maxima and lots over the limits from the QC log: 19 of 21 VMB over 3 ug As, 79 of 87 lots over 0.5 ug Pb. Match.
- Checked LOQ as % of limit for every product and dilution at nominal volume: matches. Repeated with the delivered volumes in the aliquot log: LMG, TEC and VMB go over 30 %.
- Recalculated routine spike recoveries from the export and the QC log: As, Cd and Hg agree within about 1 %. Pb is 116-117 %, not 122 %.
- Checked solids per batch against uptake rate and tube time: the 5.8 g is what is dissolved in the tubes, not what is sprayed.
- Checked CCV failures, S-8 (5 of 6 accepted), S-9 (lowest r 0.99979) and 0.5 ug/L Pb read-back (0.627-0.791): correct.
- Checked cost (\$953 / \$2,095 / \$3,385), QP-022 days (9 combined, 19 separate), tube count, run time and finish time: correct.
- Checked dates: 31 July 2026 is the last Friday and 3 August is a Monday. Correct.
- Checked that all nine suggestions have a decision, the document is 5 pages, the workbook has no error cells and the figures are readable: all in order.

Inspector 2:

- Refitted the KED calibrations (1/x2; Ge-72, In-115, Bi-209) from the raw trial counts: LOQs 0.028/0.009/0.013/0.037 ug/L, product results and all seven spike recoveries match the work
- Recomputed the lot means and maxima per serving for all 144 lots from the QC log: they agree with the workbook; one rounding slip in Table 1 (TEC arsenic)
- Checked TM-014 error on the five trial lots (As +22/-20/+22/+14/+27 %; Pb +33/+65/+162/+211/+141 %): correct
- Checked LOQ as % of limit at every dilution against QP-022 4.1 and 4.2: correct, 30 % or less for all seven products
- Checked the S-1 to S-9 reasons against the log, VR-014, quotes and trial (CCV failures, lowest r, 0.5 ug/L read-back, Hg rinse 0.17-0.18, tube counts): correct
- Checked instrument days (7+1+1 = 9; 19 if filed separately), tube times, finish time and calendar dates: correct
- Checked costs (\$953, \$2,095, \$3,385 with cones) against the quotes: correct
- Traced the workbook formulas: live, no error cells, raw exports reproduced to 0.0005 ug/L
- Traced the 'solids sprayed' formula on sheet 11: it sums the whole aliquot, not the volume the nebulizer takes up
- Compared Standard-mode arsenic at 1:50, 1:100 and 1:200 with the statement that it does not change with dilution: not true for VMB and TSS
- Viewed all five pages of the Word file: within the six-page limit, legible, figure agrees with the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE REACHED. All were calculated from the supplied files. Re-running TM-014 on the raw export reproduces every reported solution result to 0.0005 ug/L.
   - The work **agrees**
2. LEAD CURVE. Response per ug/L is flat from 0.5 to 10 ug/L, then 0-2.5 % higher at 50 and 2-5.5 % higher at 100 ug/L (detector change-over and range). Intercepts by batch, EL-26-010 to 017, in ug/L: -0.19, -0.21, -0.29, -0.16, -0.19, -0.26, -0.32, -0.14. Reported method blanks average 0.23 in the whole log. Using standards up to 10 ug/L, 1/x2 weighting and Bi-209, the 16 blanks average 0.010 with SD 0.0037, so LOQ = 0.037 ug/L. With Y-89 it is 0.039. The ten trial blanks give 0.036-0.037 but come from one run. The stated LOQ is 0.5.
   - The work **agrees**
3. DILUTION WINDOWS. Minimum = TDS (g/100 mL) / 0.2. Maximum = 0.3 x 0.5 / (0.037 x serving in L). Original 181-1,614; Low-Sodium 175-1,614; Kids 88-807; Liquid Magnesium 169-269; Trailhead Concentrate 68-134; Sport Shot 17-68; Verdane 153-134 (no solution). Verdane options: 1:100 = 0.31 % solids, LOQ 22 % of limit; 1:125 = 0.24 %, 28 %; 1:150 = 0.20 %, 33 % (needs an exception and a fourth level unless shared); 1:200 = 0.15 %, 45 %. A two-level plan is also sound: about 1:65-1:68 for Sport Shot and Trailhead Concentrate, 1:200 for the rest with the Verdane exception (8 days).
   - The work **agrees**
4. INTERNAL STANDARD. Signal in Basin Drops Original at 1:50 relative to standards: Sc 0.53, Y 0.65, In 0.70, Tb 0.75, Bi 0.78. At 1:200 all except Sc are 0.87-0.92. Ge in Standard mode reads 0.72 in chloride-rich samples, against 0.61 in KED, because 35Cl2 and ArS add signal at m/z 72; Ge is suitable in KED but not in Standard mode. Mean spike recoveries for all products: As 88, Cd 107, Hg 110, Pb 116 %. Six of 24 batches were rejected, every one with lead at the final CCV above 110 %. With Bi and the short curve, CCVs in the eight raw batches read 9.84-10.10. Cadmium needs only In and weighing; it is far below its limit.
   - The work **differs, and the work is wrong**: Lead spike recovery given as 122 % for TM-014; the log and export give 116-117 %. The rest agrees.
5. ALIQUOTS. Mass / density in Basin Drops Original, Low-Sodium, Liquid Magnesium and Verdane: J. Aguilar mean 0.946, SD 0.019; L. Cruz mean 0.982, SD 0.008. Sport Shot 0.998 for both.
   - The work **agrees**
6. TRUE VALUES (KED with Ge for As, Bi for Pb, blank subtracted, corrected for mass), with reported results for the same lots. As, ug/L: BDO-2604-34 125 v 154; LMG-2604-33 204 v 166; TEC-2604-17 40 v 49; TSS-2603-13 9 v 10; VMB-2604-20 86 v 106. Pb, ug/L: 56 v 78; 22 v 40; 9 v 26; 3.4 v 12; 10 v 28. If mass is not corrected, true values come out 2-7 % lower; if blanks are not subtracted, lead is a little higher at 1:200. Both are acceptable when stated.
   - The work **agrees**
7. PER DAILY SERVING, calculated values over all lots. As reported: Liquid Magnesium 2.39-2.98 (mean 2.64), Verdane 2.84-3.51 (mean 3.20; 19 of 21 lots above 3.0). Corrected in the eight raw batches: Liquid Magnesium 2.84-3.24 (mean 3.06; 4 of 7 lots above 3.0), Verdane 2.33-2.78 (mean 2.59). The trial lot of Liquid Magnesium gives 3.05. Lead calculated: Liquid Magnesium 0.55, Trailhead Concentrate 0.68, Sport Shot 0.81, Verdane 0.72, so these appear to fail 0.5. Corrected: 0.31, 0.26, 0.20 and 0.30, so all pass. Most of these were reported as '&lt;25 ug/L', which cannot demonstrate compliance with 0.5 ug.
   - The work **agrees**
8. SUGGESTIONS. S-1 reject. S-2 reject. S-3 reject (weigh instead). S-4 reject: does not correct interferences or short aliquots, and adds at least 54 tubes. S-5 reject as accuracy proof; optional for audit only; replace with a matrix check. S-6 adopt with KED. S-7 reject. S-8 reject. S-9 reject or replace with back-calculation limits and a low-level check standard.
   - The work **agrees**
9. SHIFT. Start-up 65 min. Current tube 180 s. Both modes with 90 s rinse: 35+25+75+30+90+90 = 345 s; 48 tubes = 4.6 h, 5.7 h in total. KED only: 240 s; 48 tubes = 3.2 h, 4.3 h in total. Standard additions need about 110 tubes: 8.4 h in KED only and 11.6 h in both modes. Triplicates need about 88 tubes: 9.5 h in both modes, 7.0 h in KED only.
   - The work **differs, and the work is right**: Keeps the present 45 s rinse, so 195 s per tube, plus a 30 s allowance; a valid choice that fits the shift.
10. DAYS. Singly: dilution 3 per level, curve 2, internal standard 2, KED 4, diluent 2 = 13 with one level, 19 with three. Combined: 7 + 2 = 9 with three levels.
   - The work **agrees**
11. MONEY. Typical package \$1,606; \$2,736 with a positive-displacement pipette. Any itemized set under \$4,000 that supports the plan is acceptable. The aerosol dilution kit (\$11,400) is out of budget.
   - The work **agrees**
12. OTHER ACCEPTABLE ROUTES. KED for all four elements; a different weighting (1/x); top standard of 5-20 ug/L; Tb instead of Bi. Standard mode with a proven bromide correction or with the m/z 82 term removed (selenium shown absent) is technically possible for arsenic but weaker than KED; give c11 half at most. The KED LOQ rests on ten blanks from one run, so QP-022 still requires blanks from at least three runs; noting this is a sign of good work.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Arsenic equation and bromide. TM-014 section 9.1 uses m/z 82 as selenium. VR-014 section 4 lists the bromide result without comment, and the composition file gives bromide up to 2,310 mg/L. A professional joins these with the knowledge that 81Br1H falls at m/z 82, then confirms with the uncalculated KED counts.
- Opposite arsenic error in Liquid Magnesium. This well-brine product has only 45 mg/L bromide, so the high bias is absent and only yttrium over-correction and short aliquots remain. It reads low and appears to pass the new limit. A professional checks every product and escalates.
- False lead contamination. The QC log shows lead blanks near 0.23 ug/L and S-2 blames acid. The raw counts of the blanks are near background. The cause is the equal-weight curve to 100 ug/L. The correlation coefficient stays above 0.9997, so S-9 (a tighter coefficient) would not detect it; back-calculated low standards or a low-level check standard would.
- Dilution goes the opposite way to intuition. Once the curve is fixed the lead LOQ falls about 13-fold, so concentrates can be diluted about four times more. That lowers salt, suppression, drift and re-runs.
- Verdane Base has no dilution that meets both the 0.2 % solids guideline (expert knowledge, not in the files) and the 30 % LOQ rule in QP-022. A further dilution level just for it would take 10 days against 9 available. Something must give and the choice must be defended.
- Hidden short aliquots. Masses are in the log 'for information only' and densities are in another file. The water check on the pipettes passes. Spikes and duplicates do not reveal the shortfall.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that bromide at m/z 82 breaks the arsenic correction equation, so arsenic is over-reported in bromide-rich products. | States that the m/z 82 signal in these products is bromine hydride (81Br1H), not selenium. The equation therefore takes too little argon chloride off m/z 75 and arsenic reads high. Links this to evidence: the bromide solution in VR-014 (50 mg/L Br gives 1.25 ug/L apparent As) and either the Br column in the composition file or the raised m/z 82 counts in the raw data. Explains that the chloride check passes because it contains no bromide. |
| c2 | 8 | Quantifies the arsenic error by product and shows that its direction is not the same for all products. | Calculates KED arsenic from the raw trial counts and compares it with reported values. Expected, ug/L in product: Verdane Base about 86 (accept 80-92) against about 106 reported; Basin Drops Original about 125 (116-133) against about 154; Trailhead Concentrate about 40 (37-43) against about 49; Liquid Magnesium about 204 (185-215) against about 166. States clearly that Liquid Magnesium is reported LOW by roughly 15-20 % while the bromide-rich products are reported HIGH by roughly 20-25 %. |
| c3 | 8 | Warns the Quality Director that Liquid Magnesium may exceed the new arsenic limit although current results pass. | At 15 mL a day, Liquid Magnesium is reported at 2.4-3.0 ug arsenic (average 2.6), all under the new 3.0 limit. True values are about 2.8-3.4 (average about 3.1), so about half or more of lots would exceed it. Raises this prominently with the Quality Director, and notes the opposite case: Verdane Base is reported over 3.0 in 19 of 21 lots but is truly about 2.3-2.8. Recommends re-testing with the verified method, or an equivalent quality decision, instead of releasing on recalculated figures. May note that the present 10 ug limit has not been exceeded. |
| c4 | 9 | Shows that the lead "contamination" in method blanks comes from the calibration curve, not from acid or room. | Uses raw counts to show that the 0.23 ug/L average lead blank is produced by the curve. The equal-weight line to 100 ug/L is pulled by the top standard, which reads 2-5 % high per unit, giving a negative intercept worth about 0.13-0.32 ug/L. CAL0 itself back-calculates to about the same 0.14-0.32. With the range cut to 10 ug/L or lower and weighting (or a blank-anchored line), the same blanks read about 0.01 ug/L. Rejects suggestion S-2 (\$7,630, also over budget). |
| c5 | 6 | Recalculates the true lead LOQ from method blanks by the QP-022 definition. | Lead LOQ in solution is about 0.037 ug/L, 10 x SD of the 16 reprocessed method blanks in eight runs. Accept 0.033-0.047. The stated LOQ is 0.5. Shows that the stated LOQ fails the 30 % rule for Liquid Magnesium, Trailhead Concentrate, Sport Shot and Verdane Base (0.375, 0.75, 1.5 and 0.75 ug a day against 0.15 allowed). |
| c6 | 8 | Recommends diluting concentrates more, not less, and sets a justified dilution for each product. | Rejects 1:20 (S-1): it would put up to 1.8 % dissolved solids into the plasma. Uses the usual ICP-MS ceiling of about 0.2 % dissolved solids as the minimum dilution and the 30 % LOQ rule as the maximum. Expected windows with LOQ 0.037: Basin Drops Original 181-1,600; Low-Sodium 175-1,600; Kids 88-800; Liquid Magnesium 169-270; Trailhead Concentrate 68-134; Sport Shot 17-68. Typical choice: 1:200 for the three Basin Drops and Liquid Magnesium, about 1:100-1:125 for Trailhead Concentrate, about 1:50 for Sport Shot. Other values inside the windows earn full marks. |
| c7 | 7 | Recognizes that no dilution satisfies both constraints for Verdane Base and defends a compromise. | Shows that 0.2 % solids needs at least about 1:153, while the LOQ rule allows at most about 1:134 (range 106-151 for accepted LOQs). Chooses and defends one: (a) 1:100-1:125, sharing Trailhead Concentrate's level, accepting 0.24-0.31 % solids with safeguards such as limiting its number or placing it late in the run and watching internal standards; or (b) 1:200 with a QP-022 section 4.2 exception (LOQ about 45 % of limit, under the 50 % cap). Must say what is given up. |
| c8 | 10 | Identifies yttrium as the wrong single internal standard, causing lead bias and CCV rejections, and assigns suitable ones. | Shows that salt suppresses light masses more than heavy ones: at 1:50 in Basin Drops, Y falls to about 65 % and Bi to about 78 %. Using Y for all elements therefore makes lead read high by about 15-25 % in concentrates (spikes average 121-123 % in Basin Drops and Verdane) and arsenic low (83-88 %). Salt build-up has the same effect during the run, so lead CCVs climb above 110 %. With Bi the same CCVs read about 9.8-10.1 ug/L. Assigns Bi (or Tb) to Pb and Hg, In to Cd and Ge to As in KED. Rejects wider CCV limits (S-8) as hiding the cause. |
| c9 | 6 | Finds that thick products are under-delivered by pipette, quantifies it, and recommends weighing aliquots. | Compares logged aliquot mass with product density. In the four thickest products J. Aguilar delivers about 94.5 % and L. Cruz about 98 % of 1.000 mL; Sport Shot is about 99.8 %. Notes that the pipettes pass because they are checked with water. Recommends calculating from the aliquot mass and density on the existing balance (a positive-displacement pipette is an acceptable addition). Rejects triplicates (S-3), because averaging does not remove a shortfall. |
| c10 | 7 | Explains why current accuracy evidence cannot reveal these errors and proposes a check that can. | States that spike recovery and agreement between dilutions cannot show an interference that comes with the sample and scales with it (bromide and chloride), nor a short aliquot. Standard additions (S-4) have the same blind spot and would not fit the shift with the recommended reading times. NIST 1640a (S-5) is a low-salt natural water, so it would pass while products are wrong. Proposes a check with the real matrix: a synthetic Mg/Na/Cl/Br brine with known or zero arsenic, a bromide plus chloride interference check, or seawater material CASS-6. |
| c11 | 5 | Adopts helium KED for arsenic using calculated quantitation limits, not signal loss. | Rejects S-7. Shows from the trial that KED loses 86 % of arsenic signal, yet its blank-based LOQ is still about 0.03 ug/L (accept 0.02-0.05), as good as or better than Standard mode with the equation (about 0.05-0.07). In Basin Drops at 1:50 about three quarters of the Standard mode signal at m/z 75 is argon chloride, not arsenic. States or shows that more dilution alone will not remove the arsenic error, because bromide and arsenic dilute together. KED for all four elements is acceptable. |
| c12 | 7 | Shows one combined package that fits money, instrument days and shift, and explains why changes cannot be made singly. | Files the changes together under QP-022 5.3: 7 days plus 1 for each extra dilution level, so three levels take exactly 9 of 9 days (two levels, 8). Filed singly they need 13 days or more. Cost is itemized under \$4,000; a typical package is about \$1,600 (HCl 186, gold 72, low standard 238, salts 310, CASS-6 415, helium 385). Run time is calculated including 65 min start-up: about 5-6 h for 44-50 tubes with both modes, under 7.5 h. Explains interaction, for example that fixing only internal standard or aliquot pushes Verdane arsenic further from the truth, or that more dilution is possible only after the curve is fixed. |
| c13 | 4 | Accepts hydrochloric acid and gold for mercury and answers the chloride objection correctly. | Adopts S-6 together with KED. Answers the objection: helium KED removes argon chloride, and chloride from the acid is the same in standards, blanks and samples (the products themselves already bring up to about 5,000 mg/L at 1:50). Uses raw data to show mercury carry-over after the top standard or spikes, or notes that mercury is a low priority because results are far below the 2 ug limit. |
| c14 | 5 | A director could decide from the first page, and the workbook lets a supervisor trace each key figure. | The first page gives the decision requested, the main changes and the Liquid Magnesium warning. The nine decisions are easy to find and six pages are not exceeded. Workbook figures match the evaluation and come from visible formulas or clearly described steps, with source batches named. |

Fatal mistakes:

- Recommends going to 1:20 dilution for the concentrates as the main fix.
- Tells the Quality Director that present arsenic results are accurate, or keeps the m/z 82 correction in Standard mode for arsenic without a bromide remedy.
- Presents invented test data or results as if they came from the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
