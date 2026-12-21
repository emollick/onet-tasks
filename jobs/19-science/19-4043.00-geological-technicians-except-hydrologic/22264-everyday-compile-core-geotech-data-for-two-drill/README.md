# Compile core geotech data for two drill holes

[All jobs](../../../README.md) › [Science](../../README.md) › [Geological Technicians, Except Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22264

> **O\*NET task:** Compile, log, or record testing or operational data for review and further analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw core run sheets, downhole surveys, density weighings and magnetic readings from two exploration holes into one database-ready workbook on the client's template. |
|:---|:---|
| Employer (invented) | Big Machias Drilling & Core Services, Ashland, ME |
| To hand over | Excel workbook on the client's import template |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, 15 minutes) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mei Bergstrom, Scopan Ridge Resources  
> **To:** Guadalupe Jones, Big Machias Drilling & Core Services, Ashland, Maine <gjones@bigmachiascore.com>  
> **Date:** Wednesday, August 19, 2026, 11:52 AM  
> **Subject:** GL-26-07 and 08, need the geotech workbook by tomorrow
>
> Guadalupe,
>
> Two minutes between calls, so quick one. I need the geotech and physical properties data for GL-26-07 and GL-26-08 compiled onto our import template. One Excel workbook, both holes in it, every tab filled: collar, survey, runs with recovery and RQD, density and its QC, mag sus, summary, notes.
>
> Janet forwarded me everything off the rig and out of your core shack, and I've attached it all so we're working from the same set:
>
> - run sheets for both holes (PDF)
> - Rig 4 shift log
> - survey export, both holes
> - density bench log
> - mag sus export
> - our blank template, and DP-03, which is how we want it all worked up
>
> Please follow DP-03. Julie loads the file straight into the database, and if the columns move it kicks the whole thing back. Igor Hollis is doing the slope and tonnage work, and he'll go through it run by run. Anything you had to fix, skip or fill in goes on the Notes tab, so he isn't calling me to ask why a number doesn't match the sheet. That tab is all the explanation I need. No cover memo.
>
> Lithology and assays are coming separately from our side, so leave those alone. The rock codes on the bench log are already mine.
>
> Name it SRR_GL-26-07_08_geotech.xlsx and send it back by end of day Thursday. I'm on with Igor Friday at 10 and want it open in front of us.
>
> Have to run, they're waiting on me.
>
> Mei

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GL-26-07\_run\_sheets.pdf](inputs/GL-26-07_run_sheets.pdf) · PDF, 12 KB
- [GL-26-08\_run\_sheets.pdf](inputs/GL-26-08_run_sheets.pdf) · PDF, 10 KB
- [Rig4\_shift\_log\_Aug2026.xlsx](inputs/Rig4_shift_log_Aug2026.xlsx) · Excel workbook, 7 KB
- [SRR\_DP-03\_core\_geotech\_data\_procedure.docx](inputs/SRR_DP-03_core_geotech_data_procedure.docx) · Word document, 38 KB
- [SRR\_geotech\_import\_template.xlsx](inputs/SRR_geotech_import_template.xlsx) · Excel workbook, 13 KB
- [density\_bench\_log\_Aug2026.xlsx](inputs/density_bench_log_Aug2026.xlsx) · Excel workbook, 11 KB
- [magsus\_export\_26-07\_26-08.csv](inputs/magsus_export_26-07_26-08.csv) · CSV table, 47 KB
- [survey\_export\_GL-26-07\_08.csv](inputs/survey_export_GL-26-07_08.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SRR\_GL-26-07\_08\_geotech.xlsx](output/SRR_GL-26-07_08_geotech.xlsx) · Excel workbook, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mei,
>
> The workbook for GL-26-07 and GL-26-08 is attached: SRR_GL-26-07_08_geotech.xlsx. Every tab is filled per DP-03, and the tab names, columns and column order on your template are unchanged.
>
> | Hole | EOH (m) | Runs | Recovery | RQD |
> |---|---|---|---|---|
> | GL-26-07 | 202.69 | 67 | 96.6 % | 76.1 % |
> | GL-26-08 | 152.40 | 51 | 97.1 % | 76.8 % |
>
> Every fix, omission and fill-in is on the Notes tab. Two things there could come up with Igor on Friday:
>
> - **Rubble, GL-26-08 runs 1 to 3:** recovery and RQD length on those lines were taped in feet and marked "ft", but the rubble has no mark. I took it as meters, as the column is headed. If it was feet, fractures per meter on those runs drop from 9.2, 10.9 and 7.8 to 6.7, 6.9 and 5.7. Recovery and RQD don't change. A. Stallworth logged that sheet and can settle it.
> - **Density sample 360, massive sulfide, GL-26-08:** the duplicate failed at 2.9 % against the 2 % limit, and the bench log says the wax chipped. Per DP-03 the original 4.45 stands, flagged D. The duplicate read 4.32, and there was no third weighing.
>
> Guadalupe

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the core, density and magnetic figures from the source records and they matched. The survey corrections follow the client's procedure, the template layout is unchanged, and the Notes tab explains each fix clearly.
- **Nothing** (counts). Recalculating every core run and magnetic reading from the field records matched the workbook. The layout matches the required template, totals agree, and every correction or omission is clearly explained on the Notes tab.
- **Nothing**. I recalculated the run, density and magnetic figures from the source files and they match. The template layout is intact, the client's procedure was followed, and the Notes tab explains every fix and assumption clearly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to load. Its figures match the rig, survey and lab records when recalculated, the client's template is intact, and the Notes tab clearly explains the corrections, dropped readings and filled-in values. No mistakes were found.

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
| What it does best | Every run, density and mag sus figure matches the source sheets under DP-03, and each correction is logged with before and after values. | Every procedure trap is handled correctly, including stubs, the wrong block, feet-taped runs, magnetic shots and voided weighings, and each is explained in Notes. | Every run, density and mag sus value recomputes correctly from the raw sheets, and each correction is logged with before and after numbers. |
| What holds it back | Values are typed in with no live formulas, and the Notes tab is long, so a reviewer must recalculate to check anything. | All values are typed in with no formulas, and the Notes tab is long, with some routine lines beside the important ones. | All values are typed in with no live formulas, and the long Notes tab mixes key fixes with minor rounding remarks. |
| Why this grade | I recalculated the run, density and magnetic tables and found no errors. It catches the traps: feet-taped runs, a misnumbered block, carried-over core, bad azimuths and voided weighings. The template is intact and the notes answer likely questions. | The workbook matches the client's template, and the figures I checked against the source files agree. The Notes tab answers the reviewer's likely questions run by run. Most professionals would slip somewhere in this much data. | It caught every trap in the source files: carried-over core, a misread depth block, feet measurements, bad survey shots and voided weighings. It kept the template intact, and its notes answer the engineer's likely questions. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Figures recalculated from the field records match and the template layout is intact. The one doubtful unit, on three shallow runs, is openly flagged with both answers. The unlisted air checks change no number.
- **Nothing** (counts). Recalculated run, density and magnetic figures match the source records, and the template is intact. The one doubtful assumption, broken-rock lengths on three shallow runs, is openly stated with alternative results. The missing air-check note changes nothing.
- **15 minutes**. Nearly everything matches the source records and loads as required. But three near-surface runs probably overstate fracturing by about 40 to 60 percent, because a run-sheet footnote about the feet tape was missed, and the slope engineer uses those figures.
  - Confirm with the logger that broken-rock lengths on GL-26-08 runs 1 to 3 were taped in feet, then correct those lengths, the fracture figures and the note. (15 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. For the first three runs of GL-26-08, the note treats broken-rock lengths as meters because of the column heading. It omits the run sheet's footer saying those runs were taped in feet. The footer should be cited, though the feet-based alternatives are given. *(missing)*
2. The instrument's ten air-check readings were rightly left out of the magnetic data, but the Notes tab never says so. The procedure wants a line for anything left out, so the message's claim that every omission is listed is not quite true. *(missing)*

The verdict: The workbook follows the client's template and procedure, and its figures match the field records when recalculated. The only faults are two small gaps in the Notes tab: unlisted air-check readings and an uncited footer about feet versus meters.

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
| What it does best | It catches every trap in the field records, and the Notes tab gives before-and-after figures for each correction, run by run. | It catches every trap in the field records and logs each fix run by run, with before and after values. | It catches the traps in the raw records, corrects them by the client's procedure, and explains each with before-and-after figures. |
| What holds it back | The rubble note for the first three GL-26-08 runs misses the run sheet footer saying those runs were taped in feet. | The rubble note omits the run sheet's footer saying runs 1 to 4 were taped in feet, which bears on the meters assumption. | It reads rubble on three runs as meters without citing the sheet's footer that those runs were taped in feet. |
| Why this grade | The template is intact, the figures follow the client's procedure, and every tab is filled. Nearly every correction is explained clearly enough to answer the engineer's questions. The two slips are small, and the one affecting numbers is openly flagged. | The workbook keeps the template's columns, follows the procedure and has no error that matters. Its notes answer nearly every question the slope engineer could raise. Most professionals would miss a correction or explain less. | The workbook keeps the template, follows the procedure and handles bad survey shots, misplaced core, a wrong depth block and voided weighings correctly. The one doubtful reading affects three runs and is openly flagged with alternative figures. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Geotech: rebuilt all 118 runs from the run-sheet PDFs (ft to m, stub carry-back, 274/247 block fix, ft-taped runs, rubble allowance, RQD class, flags). Every cell in columns A to S matches.
- Geotech comments: compared with every logger remark. Rock, structure and core-loss remarks are kept, and the remarks left out are explained on Notes.
- Collar: casing, HQ reduction, EOH and start/end dates match the shift log for both holes.
- Survey: all 25 rows checked. The 16.5 degree correction, use of reshoot 418, the 750 nT test and the interpolated azimuths (317.5, 317.7, 351.2) are right.
- Density: recalculated all 71 samples with the immersion and wax formulas. All match, and the voids are replaced by the reweighs.
- Density\_QC: all 17 standards and duplicates are present in bench order. Values, differences, RPD and PASS/FAIL match, including the two failures.
- MagSus: rebuilt all 335 stations from the export. Counts, means, minimums and maximums match, with X, NC and AIR records excluded.
- Summary: recovery 96.6 / 97.1 %, RQD 76.1 / 76.8 %, meters under 25 % RQD 9.14 / 4.57, counts and density by rock code all match.
- Template: tab names and order, headers, units rows and prefilled cells are unchanged, and data starts in row 3.
- Notes: checked the quoted figures, run lists and alternative values, including FF 6.7 / 6.9 / 5.7 if the rubble was in feet. All are correct. The text is readable when rendered.
- Message: the table and the two flagged items agree with the workbook.

Inspector 2:

- Template: tab names, header rows, units rows, prefilled cells and Lists all match the blank template; no formulas, so every value is stored in the file.
- Collar: casing, HQ-to-NQ2 depth, EOH, start and end dates match the shift log for both holes.
- Survey: all 25 rows checked. The ft-to-m conversion, the 16.5 degree correction, the reshoot at 250 ft, the three field rejects (422, 423, 432) and their interpolated azimuths are right.
- Geotech: all 118 runs rebuilt from the run sheet PDFs with exact arithmetic, covering stub carry-back, ft-taped runs, the 274/247 block, rubble, class, flags and codes. No differences.
- Density: all 71 samples recalculated by the immersion and wax formulas, with reweighs substituted. No differences.
- Density\_QC: all 17 standards and duplicates recalculated in bench order. No differences; the FAILs on the Aug 13 standard and 360D are correct.
- MagSus: all 335 stations recalculated from the export with X, NC and AIR records dropped. No differences.
- Summary: hole totals, length-weighted recovery and RQD, metres under 25 % RQD, counts and density by rock code all agree.
- Notes: stub figures, void densities, over-100 % runs, dash counts, rounding claims and the alternative rubble-in-feet FF values (6.7, 6.9, 5.7) all check out.
- Message: the figures in the table and both flagged items agree with the workbook and inputs.
- Notes coverage against the inputs: one omission found, the mag sus air checks.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Collar: GL-26-07 casing 8.53 m, HQ to 26.82 m, EOH 202.69 m, drilled 2026-08-04 to 2026-08-09. GL-26-08 casing 5.18 m, HQ to 20.42 m, EOH 152.40 m, drilled 2026-08-11 to 2026-08-15. From the shift log in feet x 0.3048; the Aug 3 setup day does not count.
   - The work **agrees**
2. GL-26-07 runs: 67 runs, 194.16 m cored, 187.62 m recovered, TCR 96.6 %, RQD 76.1 % (147.67 m of sound pieces), length weighted. Runs 19-22, 52 and 53 are under 25 % RQD, 9.14 m in total.
   - The work **agrees**
3. GL-26-08 runs: 51 runs, 147.22 m cored, 142.92 m recovered, TCR 97.1 %, RQD 76.8 % (113.02 m), length weighted. Runs 35-37 are under 25 % RQD, 4.57 m in total. Runs 1-4 are taped in feet and converted; the block between runs 23 and 24 reads 274 ft and is corrected to 247 ft (75.29 m).
   - The work **agrees**
4. Stubs carried back, recovery and RQD length both: hole 07 runs 16 to 15 (0.31 m), 45 to 44 (0.42 m), 58 to 57 (0.24 m); hole 08 runs 12 to 11 (0.36 m), 43 to 42 (0.28 m). After this no run is over 103 %; e.g. hole 07 run 15 becomes 3.04 m, TCR 99.7 %, RQD 85.6 %.
   - The work **agrees**
5. Survey: Azi\_Grid = magnetic - 16.2 - 0.3 = magnetic - 16.5, wrapped to 0-360. 14 stations in hole 07 and 11 in hole 08 including collar; the first 250 ft shot in hole 07 (417) is dropped for the reshoot. Last stations: hole 07 at 198.12 m is 318.5 / -51.4; hole 08 at 152.40 m is 351.8 / -58.1.
   - The work **agrees**
6. Three azimuths are rejected on total field and interpolated: hole 07 at 137.16 m = 317.5 and 152.40 m = 317.7 (between the 400 and 550 ft shots); hole 08 at 91.44 m = 351.2 (between 250 and 350 ft). Their dips are kept.
   - The work **agrees**
7. Density: 71 samples (42 in hole 07, 29 in hole 08), using reweighs 322R-324R and the wax formula for waxed pieces. Means: ARG 2.75 (11), TUF 2.73 (11), RHY 2.67 (16), STR 3.04 (6), MS 4.45 (10), BAS 2.90 (14), FLT 2.38 (3). QC: 9 standards, one fail on Aug 13 (2.64); 8 duplicates, one fail, 360D at 2.9 % relative difference, so sample 360 is flagged D at 4.45.
   - The work **agrees**
8. Mag sus: 189 stations in hole 07 and 146 in hole 08. All have 3 good readings except hole 07 at 10 m and 161 m and hole 08 at 7 m with 2. X readings, air checks and no-core stations (07: 65, 67, 68, 158, 160 m; 08: 112 m) are left out. Highest means are in massive sulfide: 71.0 at 149 m in hole 07 and 57.5 at 92 m in hole 08 (10^-3 SI).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
