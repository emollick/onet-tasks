# Build the P-7 corn yield map

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › demanding assignment for O\*NET task 20874

> **O\*NET task:** Analyze data from harvester monitors to develop yield maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw logs from two combines into a corrected, scale-checked corn yield map of one field, with supporting data files and a record of every correction. |
|:---|:---|
| Employer (invented) | Econ River Utilities Authority, Orlando, FL |
| To hand over | 11 x 17 PDF map sheet, completed grid CSV, point CSV, and a processing record of up to three pages |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **3 minutes**, so 99.8% of a person's time is saved (three judges: nothing, 3 minutes, 4 minutes) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ECON RIVER UTILITIES AUTHORITY**  
> Reuse & Land Application Division, Orlando, Florida
>
> **MEMORANDUM**
>
> **To:** Precision Agriculture Technician, Taylor Creek Reuse Farm  
> **From:** Evelyn Castro, Manager, Reuse & Land Application  
> **Copy:** Deepa Reyes, P.E.; Christine Lynch  
> **Date:** May 11, 2026  
> **Subject:** P-7 yield map, 2025 corn
>
> I need the 2025 corn yield map for pivot P-7, made from the combine logs. No map was ever made. Deepa Reyes will take cell yields from it into the crop removal exhibit for the reuse permit renewal, and the Department's reviewer will have the same files you have. Every number must trace back to them.
>
> P-7 was cut July 15 and 16, 2025, by Palm Hammock Custom Harvest with two combines. Christine has put everything we hold in the inputs folder:
>
> - the log export from each combine, and the display setup dump
> - the contractor's harvest notes and the grain cart load-out sheet
> - the elevator's scale statement
> - the P-7 boundary and the issued 60 ft grid
> - our yield map standard, LAR-07, rev. 3
>
> Follow LAR-07. Hand over four files:
>
> 1. `P7_2025_yield_map.pdf`, the map sheet, 11 x 17.
> 2. `P7_2025_grid.csv`, the issued grid, completed.
> 3. `P7_2025_points.csv`, the point file.
> 4. `P7_2025_processing_record`, DOCX or PDF, three pages at most.
>
> Open the processing record with the field result: planted acres, total dry bushels from P-7, average dry yield, and how far out you think that average could be. I want one figure for each, and the same figures on the map sheet.
>
> The rest of the record is for someone who will try to repeat your work. Where you removed, changed or kept something that a careful reader might question, say so and say why.
>
> Close the record with a short paragraph addressed to Deepa. Tell her how far she can rely on the map cell by cell, and what to use anywhere she should not. She is an engineer and has never worked with a yield monitor, so write it accordingly.
>
> I do not want agronomic recommendations or a comparison with other fields. I want a map that holds up when someone checks it.
>
> Everything is due to me by noon on Friday, May 15. I will not have time to send it back for corrections.
>
> E. Castro

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LAR-07\_Yield\_Map\_Standard\_rev3.docx](inputs/LAR-07_Yield_Map_Standard_rev3.docx) · Word document, 38 KB
- [LakeHarney\_scale\_statement\_25-0719.pdf](inputs/LakeHarney_scale_statement_25-0719.pdf) · PDF, 7 KB
- [P7\_2025\_Unit1\_processed.csv](inputs/P7_2025_Unit1_processed.csv) · CSV table, 1.3 MB
- [P7\_2025\_Unit2\_ADV.txt](inputs/P7_2025_Unit2_ADV.txt) · text, 1.0 MB
- [P7\_boundary.geojson](inputs/P7_boundary.geojson) · map data, 14 KB
- [P7\_grid60.csv](inputs/P7_grid60.csv) · CSV table, 87 KB
- [display\_setup\_P7.txt](inputs/display_setup_P7.txt) · text, 2 KB
- [grain\_cart\_loadout\_P7.xlsx](inputs/grain_cart_loadout_P7.xlsx) · Excel workbook, 8 KB
- [harvest\_notes\_P7.eml](inputs/harvest_notes_P7.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P7\_2025\_grid.csv](output/P7_2025_grid.csv) · CSV table, 103 KB
- [P7\_2025\_points.csv](output/P7_2025_points.csv) · CSV table, 2.1 MB
- [P7\_2025\_processing\_record.pdf](output/P7_2025_processing_record.pdf) · PDF, 70 KB
- [P7\_2025\_yield\_map.pdf](output/P7_2025_yield_map.pdf) · PDF, 154 KB

P7\_2025\_processing\_record.pdf (the first 1 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="P7_2025_processing_record.pdf, page 1" width="300"></a>

P7\_2025\_yield\_map.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="P7_2025_yield_map.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Evelyn,
>
> The P-7 yield map, completed grid, point file and processing record are done to LAR-07, rev. 3. The record is three pages and closes with the paragraph to Deepa.
>
> | Field result | |
> |---|---|
> | Planted acres | 121.89 ac |
> | Total dry corn from P-7 | 21,666 bu |
> | Average dry yield | 177.8 bu/ac |
> | How far out the average could be | ± 2 bu/ac |
>
> Bushels are at 15.5% moisture. The total comes from 25 certified scale tickets, less the corn Palm Hammock cut in P-8 to top off the last trailer. The finished map, added up cell by cell, comes within 0.14% of the scale. The ± 2 is my judgment; the record shows what went into it.
>
> **Points a reviewer is most likely to raise:**
>
> - **Northwest bottom.** Mr. Ortega advised discarding the near-zero readings there and filling in from the corn around them. I kept them. If that corn had been average, the trailers would have held about 29,000 lb more than the monitors recorded, and they did not. Filling it in would have added about 520 bushels that were never hauled.
> - **Strip with no data.** Unit 2's display was locked from 11:52 a.m. to 1:06 p.m. on July 16. The 52 cells in that strip are marked N with no yield, as LAR-07 requires. The strip's corn was weighed and averaged 183 bu/ac, which is the figure for Deepa to use there. Five small cells at the edge and pad are also N; she should use the field average for those.
> - **Unit 1's lunchtime recalibration.** It was set from the elevator's net bushels, which are already reduced for moisture. Unit 1 read 5.6% light afterward, so I rescaled it to the certified weights.
> - **Combine settings.** The displays' grain delays were 4 seconds short on both machines. Unit 2 was also set to a 20 ft swath on Tuesday with a 15 ft head. Both are corrected.
>
> **Two loose ends:**
>
> - Load 48827 is 2.1% off the scale and I could not find out why. Every other fully logged load is within 1.2%.
> - The map steps up about 8 bu/ac from Unit 1 to Unit 2 where they met on Wednesday. I left it in and noted it in the record.
>
> **Before you file it:** the preparer's name and signature on the map sheet are blank and need filling in. I dated the sheet May 15, 2026, your due date; change it if it is signed on another day.
>
> Files are in output/:
> - P7_2025_yield_map.pdf
> - P7_2025_grid.csv
> - P7_2025_points.csv
> - P7_2025_processing_record.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Field total and average rest on certified truck weights and hold up. The one wrong cell is about 9 bushels high, within the stated error; the other slips change no yield. Only the usual sign-off remains.
- **3 minutes** (counts). Field totals match the truck scales and the difficult choices are explained. The missed spike shifts one small cell by less than the stated error, and the other slips change no yields. Only the sign-off is missing.
  - Fill in the preparer's name on the map sheet, sign it, and correct the date if it is signed on another day. (3 minutes)
- **4 minutes**. The field total rests on certified truck weights, and the hard decisions are sound and explained. The known slips affect one cell within its stated margin, discarded readings and two unprinted numbers. Only the sign-off is missing.
  - Fill in the preparer's name and signature on the map sheet, which the yield map standard calls for, and check that the printed date matches the day of signing. (4 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. One false spike in the grain-flow log was kept as a good reading at 277.7 bu/ac, though the record says such spikes were removed. It lifts map cell R16C06 to 160.7 bu/ac; it should be about 151.5. The field total is unaffected. *(fact or figure)*
2. The processing record says positions logged without full GPS correction were about 8 ft off sideways. The files show roughly 10 to 27 ft. Those readings were all discarded, so no yield changes. *(fact or figure)*
3. Two map cells just south of the pivot pad are shaded but carry no number, and the map's note says only cells on the field boundary are left blank. They should show 194 and 198, or the note should mention them. *(layout or craft)*

The verdict: A dependable yield map: the field total, average, corrections and no-data cells hold up against the scale tickets and machine logs, and doubtful choices are explained. Only small slips remain: one cell about 9 bu/ac high, one misstated GPS error, and two unnumbered cells.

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
| What it does best | It finds every hidden fault in the combine logs, corrects each with evidence, and ties the map to certified truck weights within 0.14%. | It finds every fault in the combine logs, corrects each with stated evidence, and ties the map to certified truck weights within 0.14%. | It finds every buried trap in the logs, including wrong delays, swath and calibration plus P-8 grain, and ties the map to certified scale weight. |
| What holds it back | One false grain-flow spike was kept, raising one map cell by about 9 bu/ac, and two shaded cells by the pad lack numbers. | One false flow spike was left in, overstating a single map cell by about 9 bu/ac despite the record saying spikes were removed. | Small slips remain: one false spike inflates a single cell, the GPS offset is understated, and two shaded cells lack numbers without explanation. |
| Why this grade | All four files follow the standard and the field totals hold up. It rejects the contractor's bad advice with proof from the scale, where many professionals would miss a trap. The remaining slips touch only a few cells. | All four files follow the standard and the totals trace to scale tickets. It catches traps many would miss, including the neighboring field's grain and the bad recalibration. The slips affect one cell and some wording. | All four files follow the standard, and the totals trace to truck scale tickets. It rejects the contractor's bad advice with evidence and tells the engineer plainly what to trust. The remaining slips are tiny and leave the totals unchanged. |

<details>
<summary>1 report that did not hold when checked</summary>

- The strip weight subtracts everything Unit 2 logged after the restart. By the record's own 12 s delay, the first six records after the restart are grain cut inside the unlogged strip. That grain should stay with the strip, which makes it about 184 bu/ac, not 183.
  - Dropped: The 82,463 lb also includes about 260 lb from the 12 s before lock-up. That offsets the grain cited, so 183 on 7.74 ac stands.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scale basis: traced all 66 cart lines to 25 tickets. 1,276,040 lb less 17,036 lb from P-8, converted at each load's bench moisture, gives 21,666 bu, and 177.8 bu/ac on 121.89 ac. Agrees.
- Tank-by-tank logged pounds recomputed from the raw logs. Every fully logged load's error reproduces to within about 0.5 point. Factors 0.9415, 1.0589 and 1.1012 reproduce.
- Grain delay tested by disagreement between adjacent passes. The minimum falls at 2 further records for Unit 1 (14 s) and 6 records for Unit 2 (12 s). Correct.
- Swath: Unit 2 Tuesday passes are 15 ft apart, and the closing passes have 10 ft and 5 ft left. Corrections are right.
- Lunch recalibration: 838.45 bu x 56 / 52,758 lb = 0.890, and 0.9415 / 1.0589 = 0.889. The explanation holds.
- Point file: all 29,268 records present, EPSG:6438 coordinates match to 0.005 ft, code counts match the record, and the yield formula reproduces.
- Grid: issued columns and order unchanged. n\_pts matches in all 1,567 cells, yields reproduce within rounding, and my own run of the N test gives the same 57 cells.
- Northwest bottom: missing grain at field average comes to about 29,400 lb across the same seven loads, and the ground is about 3 ft lower. Keeping the readings is supported.
- Locked strip: area 7.74 ac and 82,463 lb reproduce. A small handling slip at the restart is listed below.
- Map closure: M cells hold 20,954 bu on 117.83 ac, and the total with N ground is 0.14% above the scale. Agrees.
- Map sheet: 11 x 17, scale 1 in = 260 ft correct, legend acres correct, every printed number matches the grid file, and it reads in greyscale. 92 M cells carry no printed number.
- Record is three pages, opens with the field result and closes with the paragraph to Deepa. Field figures are the same on the map, record and message.

Inspector 2:

- Tickets and load-out: rebuilt all 25 trailer-to-ticket matches. Net 1,276,040 lb, less 17,036 lb of P-8 corn, gives 21,666 dry bu on 121.89 ac = 177.8 bu/ac. Agrees.
- Boundary reprojected to EPSG:6438: circle 122.80 ac, pad 0.22, lane 0.69, planted 121.89. field\_ac matches in every cell.
- Point file: 29,268 rows, all export records present. Times, positions, distances, flow and moisture shifts, scale factors, swath corrections and the yield formula all reproduce.
- Grain delay: my own neighbouring-pass test gives a minimum at 14 s total for Unit 1 and 12 s for Unit 2. Agrees.
- Load reconciliation: logged pounds, calibration factors (0.9415, 1.0589, 1.1012) and the per-load moisture fit (within 0.15 point) reproduce. Load 48827 is over the scale in my run too.
- Display-lock strip: nine full passes and two part passes, about 7.7 ac, 82,463 lb, 183 bu/ac. Agrees.
- Northwest bottom: about 3.5 ac, about 500 bu and 29,000 lb avoided, seven loads net +1,829 lb. Agrees.
- Grid: issued columns and order kept. The N test on 1 ft squares gives the same 57 cells. Cell means and the eight-nearest fallback reproduce. M cells total 20,954 bu.
- Map sheet: 11 x 17 in, scale correct, every printed cell number matches the CSV, legend acres correct, readable in grayscale, all required elements present.
- Accepted records screened for leftover flow spikes: one found, Unit 1 at 19:29:12Z.
- GPS-rejected records measured against the pass they belong to: the sideways shift is 10 to 27 ft, not about 8 ft.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All values below were computed from the supplied files and checked. LOAD MATCHING: log times are UTC and cart and ticket times are Eastern (UTC less 4 h). Cart sheet times give the unloading stops. Trailer number and the next ticket time give the ticket. 25 of the 40 tickets belong to P-7: 48819, 48822, 48825, 48827, 48830, 48832, 48834, 48836, 48837, 48838, 48841, 48844, 48847, 48849, 48850, 48852, 48853, 48854, 48855, 48858, 48861, 48864, 48866, 48868, 48869. Net total 1,276,040 lb. CALIBRATION (ticket net wet lb / logged lb, least squares over the 22 good loads): Unit 1 before lunch July 16 0.938; Unit 1 after 1.056; Unit 2 1.098. Predicted loads agree with tickets within about 1.3%, except 48827 at 2.4%. Using single-combine loads only gives nearly the same values. MOISTURE: against ticket moisture, Unit 1 reads about 1.1 points low and Unit 2 about 0.8 points high. A good worker corrects this. It moves cell yields by only about 1%, so it is not scored separately. FIELD TOTAL: 1,276,040 lb less about 17,130 lb of P-8 corn = 1,258,910 lb wet. Convert load by load: dry bu = lb x (100 - moisture) / 84.5 / 56 = 21,663 bu. Divided by 121.89 planted acres = 177.7 bu/ac. A corn bushel is 56 lb whatever the test weight. Elevator net bushels (1.4% per point to 15.0%, plus handling) are a settlement figure and not this basis; all 25 loads give 21,538, or 176.7 bu/ac, which is close only by coincidence. DELAY: Unit 1 about 4 s beyond its export, Unit 2 about 12 s. WIDTH: Unit 2 July 15 15 ft, not 20. Closing passes 10 ft (Unit 1) and 5 ft (Unit 2). LOW AREA: centered about 690 ft west and 500 ft north of the pivot, about 3.5 ac under 100 bu/ac, lowest cells 11 to 20. Filling it at 185 bu/ac would add about 570 bu, or 33,000 lb wet, that never crossed the scale. GAP: nine whole Unit 2 passes and parts of two more, 7.7 ac. 154,960 - 72,350 = 82,600 lb wet = 1,423 dry bu = 184 bu/ac. The N area is smaller than the gap (about 78 cells, 4.5 ac) because LAR-07 counts ground within 30 ft of good records as supported. A few N cells at the field edge are normal. RECONCILIATION: M cells give about 20,820 bu on 117.4 ac. Adding the N ground at 184 bu/ac gives about 21,645 bu, within 0.1% of the scale figure. Anything within about 1.5% is good. The exports hold 16,522 Unit 1 records and 12,746 Unit 2 records, 29,268 in all, and the point file should have that many rows. ALTERNATIVES: any sound gridding method is acceptable (cell mean, inverse distance, kriging) if the check cells agree. Combine widths may be measured by geometry instead of by rule. The closing passes may be removed or rescaled. Factors may be given either way up. Cell colors and class breaks are the worker’s choice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unit 1 was recalibrated at lunch on July 16 (harvest notes). Monitors do not correct earlier records, and the operator worked from the elevator’s shrunk net bushels, so Unit 1 reads about 6% heavy before and about 5% light after. The notes say it has agreed with the elevator since, which is true only of shrunk bushels. A professional matches trailers to tickets and sets one factor for each period.
- The Unit 2 display was down from 11:51:38 am to 1:06:20 pm EDT on July 16. This shows only as a time jump in the log and a bare strip on the map. Three trailers (48847, 48849, 48853) hold unlogged corn, which would wreck the Unit 2 calibration if used. A professional leaves them out, sets the factor from the other loads, then uses the shortfall to find the yield of the strip.
- The contractor blames a plugged sensor for near-zero flow in the northwest and advises deleting it. Trailer weights balance with the low readings included, so the low yield is real. Routine outlier filters (three standard deviations) also delete much of it.
- The Unit 1 export already has a 10 s delay applied and the Unit 2 export has none (setup dump). Neither display setting is correct. The true delays are about 14 s and 12 s and can only be found from the data.
- Unit 2 logged a 20 ft width on July 15 with a 15 ft head. The setup dump shows only the later, correct setting. Pass spacing and the acreage count reveal it. Flow and load weights are unaffected, so calibration alone does not cure it.
- The closing passes of both combines were narrower than the head (10 ft and 5 ft) but logged at full width, which makes false low stripes.
- The last trailer (48869) holds corn from three P-8 passes. The Unit 1 log still calls them P-7, and they lie north of the boundary. Their calibrated weight, about 17,100 lb, must come off the field total.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Field result: planted acres, total dry bushels and average dry yield for P-7, each stated once. | Acres 121.9 (121.8 to 122.0). Total 21,663 dry bu at 15.5% (accept 21,550 to 21,780). Average 177.7 bu/ac (accept 176.9 to 178.6). The P-8 corn in the last trailer (ticket 48869, about 17,100 lb wet, about 298 dry bu) has been taken out. A stated error of roughly 0.3% to 2.5% is given with a reason. |
| c2 | 9 | Unit 1 has two calibration factors, split at the Wednesday lunch stop. | The record gives separate scale-weight / monitor-weight factors for Unit 1: about 0.94 (accept 0.925 to 0.950) for everything cut before the stop of about 12:05 to 12:48 pm EDT on July 16, and about 1.056 (accept 1.045 to 1.067) after it. The same factors may be given inverted (1.066 and 0.947) or as percent errors (reads about 6% heavy, then about 5% light). |
| c3 | 8 | Unit 2 calibration factor is right and leaves out the trailers with missing log data. | Unit 2 factor about 1.098 (accept 1.080 to 1.115; inverted 0.91). The record says tickets 48847, 48849 and 48853 were not used to set it because part or all of their corn was never logged. |
| c4 | 5 | Calibration compares net wet ticket weight with all grain logged, before any records are removed. | The record makes both points clear: (1) load weights were summed from every logged flow record between unloading stops, including turns, pass ends and header-up records; (2) they were compared with net wet pounds on the ticket, not with shrunk or net bushels. |
| c5 | 9 | Grain flow delay is worked out from the logs separately for each combine. | Unit 1 needs about 4 s more than the 10 s already in its export, so about 14 s in all (accept 3 to 6 s more). Unit 2 needs about 12 s from zero (accept 11 to 14 s), not the 8 s on its display. Evidence is given, such as lining up neighboring passes cut in opposite directions, the wet area edges, or the access lane. |
| c6 | 8 | Unit 2 cutting width for Tuesday is corrected from 20 ft to 15 ft. | The record says Unit 2 logged a 20 ft (240 in) swath on July 15 although it has a six-row, 15 ft head, and cites the 15 ft spacing between passes or the acreage check (about 22.8 ac logged against 17.1 ac cut). Every July 15 Unit 2 record uses 15 ft, or 5 to 15 ft if width is measured by geometry. This raises those yields by one third. |
| c7 | 5 | The two narrow closing passes are given their true width or removed. | The record identifies both: Unit 1 closing pass about 10 ft wide (about 540 ft west of the pivot, last Wednesday pass in P-7) and Unit 2 closing pass about 5 ft wide (about 205 ft east of the pivot). Each is recalculated at true width or rejected with a code. The map has no low one-cell-wide north-south stripe at either place. |
| c8 | 10 | The northwest low area is kept as real yield, against the contractor’s advice, with load-weight evidence. | Grid cells R14C11 and R15C12 show under 30 bu/ac, and about 3 to 4 acres are under 100. The record rejects the plugged-sensor explanation and gives the decisive evidence: the trailers filled while cutting through it (for example 48830, 48832, 48836) agree with the Unit 1 factor within about 1%, whereas a sensor failure would have left roughly 33,000 lb unaccounted for. Supporting evidence, such as ground 2 to 3 ft lower, standing water noted by the cart driver, or agreement between passes in both directions, is welcome but not enough for full points. |
| c9 | 5 | Ground cut while the Unit 2 display was down is coded N and left blank. | A north-south strip about 510 to 650 ft east of the pivot is N with blank yield: most of grid column C32 from R05 to R42 and column C33 from R05 to R12. About 55 to 105 cells, or 3.5 to 6.5 acres, are N in all. The map shows the strip in a pattern or color that cannot be mistaken for low yield. |
| c10 | 8 | Yield of the unlogged Unit 2 strip is worked out from the trailer weights. | The record states that the log is missing from about 11:52 am to 1:06 pm EDT on July 16, over about 7.7 acres (accept 7.2 to 8.2). Tickets 48847, 48849 and 48853 total 154,960 lb. Less about 72,400 lb logged and calibrated, about 82,600 lb is unlogged, which is about 1,420 dry bu or 184 bu/ac (accept 175 to 193). |
| c11 | 7 | Twelve check cells in the grid file match the known yields. | At least 11 of 12 are right. Under 30: R14C11, R15C12. Within 10 bu/ac of: R36C37 193; R32C37 198; R19C40 165; R27C13 209; R25C10 212; R20C26 190; R30C14 194; R20C14 182; R12C20 187; R35C29 178. |
| c12 | 4 | Pass ends, where the combine is filling or emptying, are removed after the delay shift. | The record says the first and last few seconds of each pass (about 4 to 10 s) were rejected after flow was moved to its true position, with a count. The map has no false low ring of cells at the field edge. A mild drop to about 150 to 165 bu/ac near the edge is real and is correct. |
| c13 | 8 | The map sheet looks like professional cartography and reads correctly at 11 x 17 and in gray. | Cells are shown at true shape and clipped or fitted to the round field. One ordered color ramp runs steadily from light to dark, so it survives a black-and-white copy. Class breaks show variation in the 130 to 220 range as well as the low area. N strip, pivot pad and lane are each distinct and labeled. The legend states dry bu/ac at 15.5%. Text is legible, nothing overlaps, and the map fills the sheet. |
| c14 | 6 | The closing paragraph tells the engineer, in plain words, where to rely on the map. | It has no unexplained trade terms and covers all of these: the mapped cells are usable, with a cell error stated (roughly 5 to 15 bu/ac); the low northwest area is real and should be used as mapped; the N strip has no cell values and its trailer-based average (about 184 bu/ac) should be used there instead; the field total comes from scale weight. |

Fatal mistakes:

- The map or grid is made from the logged flow and width with no calibration to the scale tickets, so cell yields do not trace to certified weight.
- The map or grid file is missing, will not open, or places yields in the wrong cells (for example, the low area is not in the northwest).
- Yields are reported as wet bushels, or on another moisture basis, while labeled as dry bushels at 15.5%.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
