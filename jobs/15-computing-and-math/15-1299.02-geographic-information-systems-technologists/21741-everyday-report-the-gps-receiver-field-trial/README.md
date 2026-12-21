# Report the GPS receiver field trial

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21741

> **O\*NET task:** Conduct research, data analysis, systems design, or support for software such as Geographic Information Systems (GIS) or Global Positioning Systems (GPS) mapping software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze a field trial of four GPS receivers against surveyed marks, then write the report and workbook recommending what each utility crew should buy. |
|:---|:---|
| Employer (invented) | Garnet Range Electric Cooperative, Missoula, MT |
| To hand over | Word trial report and Excel workbook |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **20 minutes**, so 97.8% of a person's time is saved (three judges: 17 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Tues Nov 17**
>
> Hi, sorry to do this on paper. I'm on the substation rebuild full time from tomorrow and the GPS receiver trial is now yours. Fieldwork is done, quotes are in, nobody has touched the numbers yet.
>
> Ann needs a trial report she can decide from and take to the board. Nancy will cut the POs from it, and Timothy, Billy and Luis will read it for their crews. Ann's email says what she's after, and my trial plan has the accuracy each crew needs and how we said we'd score it.
>
> Two things to hand over:
>
> 1. **The report, Word, about 3 to 5 pages.** How each receiver did against what each crew needs, whether crews can trust the accuracy number on the screen, what to buy for which crew, and what it costs (first year, and each year after). Put in the order quantities by vendor. Also give me the required accuracy to set in Field Maps for each crew, and anything they should do differently in the field.
> 2. **The workbook behind it, Excel.** Every shot with its error from the control mark, the summary by receiver and sky class, and the cost comparison. Live formulas please, so whoever has this next can check it.
>
> Read Hannah and Billy's field log before you run anything. A few shots need fixing or dropping, and they wrote down which. Leave the raw export as it is and do the fixes in your workbook.
>
> Address it to Ann, from GIS. She wants it by Monday the 23rd so she has time with it before the packet goes out.
>
> Files are in the folder:
>
> - GNSS_trial_plan.docx
> - gnss_trial_shots_export.csv
> - field_log.xlsx
> - control_sheet_GR01-GR12.pdf
> - vendor_quotes_Nov2026.pdf
> - FW_receiver_numbers_for_2027.eml
>
> Got to run, they're waiting on me in the conference room.
>
> Zach

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_receiver\_numbers\_for\_2027.eml](inputs/FW_receiver_numbers_for_2027.eml) · email, 1 KB
- [GNSS\_trial\_plan.docx](inputs/GNSS_trial_plan.docx) · Word document, 38 KB
- [control\_sheet\_GR01-GR12.pdf](inputs/control_sheet_GR01-GR12.pdf) · PDF, 4 KB
- [field\_log.xlsx](inputs/field_log.xlsx) · Excel workbook, 7 KB
- [gnss\_trial\_shots\_export.csv](inputs/gnss_trial_shots_export.csv) · CSV table, 51 KB
- [vendor\_quotes\_Nov2026.pdf](inputs/vendor_quotes_Nov2026.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GNSS\_trial\_report.docx](output/GNSS_trial_report.docx) · Word document, 139 KB
- [GNSS\_trial\_workbook.xlsx](output/GNSS_trial_workbook.xlsx) · Excel workbook, 175 KB

GNSS\_trial\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GNSS_trial_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GNSS_trial_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Zach, the report (4 pages, addressed to Ann from GIS, dated Monday the 23rd) and the workbook are done.
>
> **Recommendation:** buy 3 Halden S9 for underground and 9 Corvid RX2 for poles and vegetation.
> - **First year:** \$53,327.60, which is \$2,672.40 under budget.
> - **Each year after:** \$6,480 for network logins.
>
> 95% accuracy in the worst sky each crew works in:
>
> | Crew | Needs | S9 | RX2 | Lite 1 | Tablet | Set in Field Maps |
> |---|---|---|---|---|---|---|
> | Underground | 1.0 ft | **0.47** | 1.8 | 4.9 | 21.4 | 1.0 ft |
> | Poles | 3.0 ft | 0.47 | **1.8** | 4.9 | 21.4 | 1.4 ft |
> | Vegetation | 15 ft | 4.6 | **9.5** | 10.9 | 41.3 | 6.8 ft |
>
> Bold is the receiver we'd buy for that crew.
>
> **The screen number:** crews can trust it on the S9. On the RX2 the real error is about double what it shows wherever the sky is blocked, so its two settings are tighter than the need. One RX2 shot under trees claimed a fix at 0.1 ft and was 8.6 ft off. No setting catches that, so the report gives crews a second-shot check.
>
> **For Ann to decide**
> 1. **Does the two-model limit stand?** The Lite 1 is good enough for vegetation and would save \$3,487.60 the first year and \$2,160 each year after. It would be a third model, so I kept to her limit.
> 2. **Does she want the 3-year RX2 warranty?** It adds \$2,160 and leaves \$512.40. I left it out of the totals.
>
> **For Nancy to sort out**
> - Both quotes expire December 31, three weeks after the board meets. If 2027 money can't be committed in December, she needs extensions in writing.
> - The \$540 login price comes from your trial plan. There is no quote on file, so it needs confirming.
>
> **Field log fixes:** I dropped the shop-door test and the slipped-pole shot, and swapped the two mislabeled RX2 shots back. One RX2 shot was never taken because its battery died. That leaves 239 of the 240 planned shots. The raw export is unchanged.
>
> **My assumption:** the export doesn't store the number crews saw on the screen. I rebuilt it from the receiver's own estimate using the standard 95% factor (1.7308). The RX2 settings depend on that, so compare one live shot before rolling them out.
>
> Files are in output/:
> - GNSS_trial_report.docx
> - GNSS_trial_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 3 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the accuracy figures from the raw data and they match. The field-log fixes, prices and order quantities are right. The recommendation fits the budget and Ann's two-model limit, and the report covers everything asked.
- **Nothing** (counts). I recalculated the accuracy results from the raw data and they match. The field-log fixes, prices, discounts and order totals are right, and the report clearly answers everything Ann and Zach asked for.
- **Nothing**. I recalculated the accuracy results from the raw data and they match. Costs agree with the quotes, field log fixes are handled properly, and the report gives the manager, buyer and crews clear decisions, orders and settings.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report gives a clear, affordable purchase that meets every crew's accuracy need, with usable order quantities, map settings and field advice. The accuracy figures and costs match the source files, the workbook's formulas are live, and no mistakes were found.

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
| What it does best | It finds that the RX2 understates its error by half and turns that into tighter Field Maps settings and plain crew instructions. | It turns correctly computed errors into a compliant purchase, order-ready quantities and Field Maps settings adjusted for the RX2 understating its own error. | It converts the RX2's overconfident screen reading into safe Field Maps settings (1.4 ft and 6.8 ft), backed by a fully live workbook. |
| What holds it back | It is dense for a ten-minute board read, with seven tables and some crew advice, such as the 1 ft recheck, untested. | The report is dense for a ten-minute read, with seven tables, and some crew advice, such as the 1 ft recheck, was not tested. | The four pages are dense with seven tables, and some crew advice, such as the false-fix check, was not tested in the trial. |
| Why this grade | I recomputed the accuracy figures and checked the costs, and they hold. The purchase fits the budget and the two-model limit, orders are ready to place, and the workbook is live. Most professionals would miss some of this. | My recalculation matched its accuracy figures, and the costs follow the quotes. It applies the field log fixes, converts the screen number properly, keeps to budget and the two-model limit, and gives each reader usable instructions. | The log fixes, accuracy figures, costs and order quantities are right. The recommendation fits the budget and the two-model limit. It also catches that one receiver understates its error and adjusts the crew settings, which many professionals would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **17 minutes**. The results, purchase recommendation, costs and order quantities are sound and ready for the board. The crew instructions omit a setting that could silently misplace underground lines, and a needed check appears only in the cover message.
  - Add to the crew instructions that the new receivers need their own location setting in Field Maps, because the tablet's setting puts points about 4.5 feet off without warning. (10 minutes)
  - State in the report that the on-screen accuracy figures were calculated, and that one live shot must be compared before crews use the RX2 settings. (7 minutes)
- **20 minutes** (counts). The results, recommendation, costs and order quantities are right and ready for the board. But the crew instructions omit a setting that could quietly put buried lines several feet off, and one caution never reaches the crews.
  - Add to the crew instructions that the new receivers need their own coordinate setting in Field Maps, different from the tablet's, or positions land about 4.5 feet off without warning. (10 minutes)
  - Say in the report that the on-screen accuracy figures were calculated, not recorded, and that one live shot must be compared before the RX2 settings are used. (10 minutes)
- **20 minutes**. The results, recommendation, costs and orders are sound enough for the board. But the crew instructions miss a setting that could silently misplace underground lines, and a needed check on the RX2 limits appears only in the cover message.
  - Tell crews in the report to switch Field Maps to the new receivers' own coordinate setting, because the tablet's setting puts points about 4.5 ft off without warning. (10 minutes)
  - State in the report that on-screen accuracy numbers were calculated from exported data, and that one live shot must be compared before the RX2 settings are used. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The crew instructions never say the new receivers need a different coordinate setting (location profile) in Field Maps from the tablets' own GPS. Left on the tablet's setting, positions would be about 4.5 ft off with no warning, failing underground and pole needs. *(missing)*
2. The report presents the on-screen accuracy numbers as if they were recorded. They were calculated from exported data, and the advice to compare one live shot before using the RX2 settings is only in the cover message, so Ann and the crew leads won't see it. *(missing)*
3. The workbook says corrections can be added to its Corrections table, but a new row is silently ignored because the formulas read only the four existing rows. Someone could believe a bad shot was removed when the results had not changed. *(does not work)*

Slips that would do no harm:

1. The workbook invites users to test other purchases, but the order sheet shows divide-by-zero errors if either the S9 or RX2 drops out, and its typed item descriptions go stale. The recommended order itself is correct. *(does not work)*

The verdict: The accuracy results, purchase recommendation, costs and order quantities are all correct and clearly presented. The report leaves out a key receiver setup step and a check on the screen-accuracy settings, and the workbook ignores newly added corrections.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives a correct, budget-fitting purchase decision and tightens the RX2 accuracy settings because that receiver understates its real error by half. | It gives Ann a correct, budgeted purchase decision and tightens the RX2 accuracy settings because that receiver understates its real error. | It turns correctly cleaned trial data into a clear purchase decision, exact order quantities and tighter accuracy settings for the receiver that understates its error. |
| What holds it back | Crews are never told the new receivers need their own location profile in Field Maps, which could shift positions about 4.5 ft unnoticed. | It never tells crews the new receivers need a different coordinate setting from the tablets, which could shift positions about 4.5 feet. | Crews are never told the new receivers need their own coordinate setting in Field Maps, which could shift positions about 4.5 ft without warning. |
| Why this grade | The accuracy results I recomputed match, the order and costs are right, and Ann can decide from page one. The missing receiver setup warning is a real gap, but most professionals would leave similar ones. | The results, purchase, costs and orders are right and easy to act on, with sharper field advice than most would give. The missing setup warning and unstated screen-number estimate need a short follow-up note, not a redo. | I recomputed the accuracy results and checked the order totals; all were right. Ann can decide and Nancy can order from it. The missing setup warning matters but is a one-line addition many professionals would also miss. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report says every trial shot in each crew's own sky conditions would still have been accepted at these settings, with two RX2 pole shots 'right at the limit'. That holds only for the averaged figure. On the last live position, two of the 40 RX2 shots read over the 1.4 ft setting, so they would have been held up until the reading settled.
  - Dropped: Averaged figures (1.386, 1.317 ft) pass 1.4. The report itself says two shots were at the limit and crews may wait, which is what the last-position readings show.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 239 usable shots from the raw CSV and control sheet, with the log's fixes applied: every NSSDA 95% figure, shot count, worst error and pass/fail in Tables 1 and 2 matches
- Screen-number comparison (AVG\_H\_RMS to feet x 1.7308): 59/60, 38/59, 59/60 and 60/60 inside, RX2 ratios 2.12 and 2.20, settings 1.0, 1.4 and 6.8 ft all reproduce
- Field log fixes: TEST dropped, slipped LITE1 shot dropped and reshot kept, two RX2 visit 2 shots swapped, dead-battery shot missing; all handled correctly
- Datum check by projecting lat/long to EPSG 6515: S9 and RX2 have no shift, LITE1 and tablet a constant shift of about 4.5 ft, as the workbook says; the 12 S9/RX2 SBAS shots show no consistent offset
- Leave-one-mark-out and leave-one-visit-out: no pass or fail changes, as claimed
- Costs rebuilt from the quotes and email: all six options, \$53,327.60 first year, \$6,480 after, savings, warranty and order totals are correct, with discounts applied properly
- Raw\_export compared cell by cell with the CSV: identical
- Workbook recalculated in LibreOffice: no value differences, no error cells as delivered, Shots formulas consistent down every column
- Changed the blue receiver cells in option A: cost totals follow, but the Purchase orders sheet breaks when no RX2 is chosen
- Looked at the report pages and workbook page images: readable, and the figure matches the data

Inspector 2:

- Recomputed all 239 used shots from the raw CSV and control sheet (test shot and slipped-pole shot dropped, RX2 GR-07/GR-08 swapped). Every 95% figure in Tables 1 and 2 matches.
- Recomputed the screen figures (RMS / 0.3048 x 1.7308), the inside counts (59/60, 38/59, 59/60, 60/60) and the real-to-screen ratios. All match. Settings of 1.0, 1.4 and 6.8 ft follow from them.
- Checked the leave-one-mark-out and leave-one-visit-out claim. No pass or fail in Table 1 changes.
- Rebuilt all six cost options, discounts, freight, logins, warranty and order totals from the quotes and Ann's email. All match, including \$53,327.60 and \$6,480.
- Compared Raw\_export cell by cell with the CSV and Control with the surveyor's sheet. No differences.
- Recalculated the workbook in LibreOffice. No errors, and every value equals the saved one.
- Projected the export latitude and longitude to EPSG 6515. S9 and RX2 show no shift, LITE1 and INT show a constant 4.46 ft shift, as the Read me says.
- Added a fifth correction on the Corrections sheet, as the Read me invites. It was ignored.
- Changed the option A receiver names on Cost comparison, as the Read me invites. Purchase orders returned #DIV/0! when S9 or RX2 quantity became zero.
- Viewed all report pages and workbook page images. Nothing overlaps or is unreadable, and the figure matches the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 239 valid shots out of 241 records: drop OBJECTID 1180 (TEST) and 1315 (pole slipped, GR-10 LITE1 visit 3); swap point\_id on OBJECTID 1254 (really GR-07) and 1257 (really GR-08), both RX2 visit 2. There is no RX2 shot at GR-12 on visit 4 (dead battery), so RX2 Canopy has 19 shots and every other group has 20.
   - The work **agrees**
2. NSSDA 95% horizontal accuracy (1.7308 x RMSEr, feet) for Open / Partial / Canopy: S9 0.08 / 0.47 / 4.63; RX2 0.11 / 1.78 / 9.54; LITE1 2.35 / 4.86 / 10.94; INT (tablet) 12.73 / 21.38 / 41.26.
   - The work **agrees**
3. Against the plan's requirements: Underground (1.0 ft, Open and Partial) only S9 passes. Pole inspection (3.0 ft, Open and Partial) S9 and RX2 pass; LITE1 fails in Partial. Vegetation (15 ft, Canopy) S9, RX2 and LITE1 pass. The tablet's internal GPS fails all three.
   - The work **agrees**
4. On-screen accuracy (95% = 1.7308 x AVG\_H\_RMS, converted from meters to feet): S9, LITE1 and INT hold up (59, 59 and 60 of 60 shots inside the figure shown). RX2 is too optimistic away from open sky: 0.84 ft shown against 1.78 ft real in Partial (13 of 20 shots inside) and 4.34 ft shown against 9.54 ft real in Canopy (10 of 19 inside), so it shows roughly half the real error. One RX2 fixed solution at GR-11 visit 3 (OBJECTID 1318) showed about 0.12 ft and was 8.56 ft off.
   - The work **agrees**
5. Buy 3 Halden S9 for Underground from Palisade and 9 Corvid RX2 for Pole inspection (5) and Vegetation (4) from Rimrock. It is the cheapest choice that passes for every crew with no more than two models.
   - The work **agrees**
6. First-year cost \$53,327.60: Palisade \$21,750.00 (3 x 6,890 + 3 x 345 + 45), Rimrock \$25,097.60 (9 x 2,795 less 8% + 9 x 210 + 65), 12 RTN logins \$6,480. That leaves \$2,672.40 of the \$56,000 budget. Each later year costs \$6,480. The optional 3-year RX2 warranty for 9 units is \$2,160 and would still fit, at \$55,487.60.
   - The work **agrees**
7. Alternatives: 8 S9 + 4 LITE1 is \$68,169.00 and 12 S9 is \$89,211.00, both over budget. 3 S9 + 5 RX2 + 4 LITE1 is \$49,840.00 but is three models, which Ann ruled out.
   - The work **agrees**
8. Field Maps required accuracy (a judgment, applied to the 95% figure on screen): about 1.0 ft for Underground on S9; for RX2 crews, tighter than the work requirement to allow for the understated figure, about 1.4 ft for Pole inspection (3.0 / 2.1) and about 7 ft for Vegetation (15 / 2.2). No setting catches a false fix under canopy, so crews need a field habit such as a second shot after a reset.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
