# Check harbor depth survey against contract standards

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 22112 of [Surveying and Mapping Technicians](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/README.md)

> **O\*NET task:** Compare survey computations with applicable standards to determine adequacy of data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/22112-everyday-check-control-leveling-against-survey/README.md).

| What was asked | Compare three days of harbor depth-survey checks with the contract's accuracy limits, decide which survey lines to keep, and write the boat crew's rerun sheet. |
|:---|:---|
| Employer (invented) | Garcia Bend Hydrographic, Inc., Sacramento, CA |
| To hand over | Excel quality control workbook and one-page PDF rerun sheet |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Ferguson <joan@garciabendhydro.com>  
> **To:** Zachary Li <zachary@garciabendhydro.com>  
> **Cc:** Jose Phillips <jose@garciabendhydro.com>  
> **Date:** Friday, October 16, 2026, 8:05 AM  
> **Subject:** 26-041 Elk Bend: QC against Exhibit C, rerun list
>
> Zach,
>
> Elk Bend pre-dredge is in from the field and edited. Before I build a surface I need to know which lines stand up. Check the whole job against Exhibit C of our agreement with the District and tell me what we keep and what goes back.
>
> Two things by end of day:
>
> 1. **QC workbook (.xlsx).** This is the tabulation C-9 asks for, and it goes to Julia Reid at the District with the survey. Every check in C-3 through C-8, with measured value, limit and result, then a disposition for every line run. Put a summary up front. Keep the formulas live so I can follow them. Where Exhibit C lets us keep something that looks off, keep it and cite the clause. Where lines fail, say why.
>
> 2. **Rerun sheet (.pdf), one page,** for Jose and Yasmin. What to run Tuesday, in what order, and the checks to take that day. They have the line files on board, so line numbers are enough for anything already planned. For anything partial, give them start and end coordinates. Say how long the sounding should take.
>
> The boat goes back Tuesday the 20th, launching at 7:15, and I only want to send it once. Harbor gate closes at 4:00.
>
> The crossings file is from the final edited data, so don't re-edit anything.
>
> Attached:
> - EBHD_2026-07_Exhibit_C.pdf
> - 26-041_daily_log.pdf
> - 26-041_field_checks.xlsx
> - 26-041_line_log.xlsx
> - 26-041_crossings_edited.csv
> - 26-041_line_plan.pdf
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-041\_crossings\_edited.csv](inputs/26-041_crossings_edited.csv) · CSV table, 16 KB
- [26-041\_daily\_log.pdf](inputs/26-041_daily_log.pdf) · PDF, 5 KB
- [26-041\_field\_checks.xlsx](inputs/26-041_field_checks.xlsx) · Excel workbook, 10 KB
- [26-041\_line\_log.xlsx](inputs/26-041_line_log.xlsx) · Excel workbook, 16 KB
- [26-041\_line\_plan.pdf](inputs/26-041_line_plan.pdf) · PDF, 38 KB
- [EBHD\_2026-07\_Exhibit\_C.pdf](inputs/EBHD_2026-07_Exhibit_C.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-041\_QC\_tabulation\_Exhibit\_C.xlsx](output/26-041_QC_tabulation_Exhibit_C.xlsx) · Excel workbook, 111 KB
- [26-041\_rerun\_sheet\_2026-10-20.pdf](output/26-041_rerun_sheet_2026-10-20.pdf) · PDF, 38 KB

26-041\_rerun\_sheet\_2026-10-20.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-041_rerun_sheet_2026-10-20.pdf, page 1" width="300"></a>

Covering note. The graders did not see it.

> Joan,
>
> I've checked the whole job against Exhibit C. The QC workbook and Tuesday's rerun sheet are done. We keep 87 of the 104 mainlines, 15 get rerun, and 2 are held for a second crossing. Area A is complete.
>
> **Goes back**
>
> | Lines | Why | Tuesday |
> |---|---|---|
> | 218–231 | Run after the pole strike at about 12:17 on 10/14. The closing bar check read 0.25 to 0.27 ft short (limit 0.10). Against the check lines, bias is +0.263 ft (limit 0.10) and 95% accuracy is 0.553 ft (limit 0.50). C-4.4 rules out a draft correction. | Rerun all 14 |
> | 304 | Gust pushed it 8.3 ft off line (limit 5). There was no obstruction, so there is no exception. | Rerun full length |
> | 311, 312 | Crossed only once, because 392 and 393 stopped short for the tour boat. | Finish the last 70 ft of 392 and 393; don't rerun 311 or 312 |
>
> **Looks off, but stays**
> - **201–217 (C-4.3):** the log puts them before the pole strike, and they pass C-8.3 on their own, with a bias of +0.017 ft.
> - **137 (C-7.2):** it was 14.6 ft off line, going around the anchored sailboat in the log.
> - **All 10/15 lines (C-5.2):** the casts were 4.58 hours apart, but they agree within 3.8 ft/s.
> - **10/13 staff reading (C-6.2):** the 13:05 reading was out, and the repeat ten minutes later passed.
> - **Area A side slope crossings (C-8.2):** they are ragged, but they are reported only.
>
> **Tuesday:** sounding should take about 2 h 10 min, roughly 9:40 to 11:50, and the boat should be out by about 1:30. The 392 and 393 pieces go first, because the tour boat is off the fuel dock only from 9:30 to 11:30.
>
> **Before the workbook goes to Julia**
> 1. **It shows a miss on our side.** No bar check was taken after the pole strike, which C-4.1 requires. I marked it "Not met."
> 2. **Ask Jose about the pole collar.** A collar riding 3 inches high should raise the transducer and make the sounder read deep. It read short, as if the transducer were 3 inches low. The size matches but the direction doesn't. This doesn't change which lines fail, but be sure the cause is fixed before Tuesday.
> 3. **Confirm the bar check depth.** I only had the crossings file, where the deepest sounding is about 13.9 ft against a 15 ft bar. Please check that against the full soundings.
> 4. **Fill in the names.** "Prepared by" and "Reviewed by" are blank.
>
> **Before the boat goes**
> - **Call the harbor.** Confirm the tour boat's hours, and that the hyacinth crew will be clear of the basin.
> - **Weak point in a single trip:** if Tuesday's closing bar check fails, there is only about an hour left to rerun lines before the gate closes. The sheet tells the crew to call you if that happens.
>
> Files are in /work/output:
> - 26-041_QC_tabulation_Exhibit_C.xlsx
> - 26-041_rerun_sheet_2026-10-20.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The keep and rerun decisions match the agreement and field records, and the boat crew's sheet is clear. The backup plan already says to return before 11:30, so an experienced crew would know to break off.
- **Nothing** (counts). Which lines to keep, hold or rerun is right, and the figures match the field records. The unclear backup instruction matters only if the tour boat stays, and it still tells the crew to return before 11:30.
- **Nothing**. The right lines are kept, held or sent back, with sound reasons and figures. The crew sheet is workable. Its backup plan already says to return before 11:30, and an experienced crew can choose where to break off.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If the tour boat is still at the dock, the rerun sheet says to run 304A and Area B, then return before 11:30. Area B alone would last until about 11:44. It should say where to break off, such as after line 224A. *(reasoning or advice)*

The verdict: The workbook correctly sorts every line into keep, hold or rerun, with figures that match the field records. The one-page boat plan is sound and workable; only its backup instruction for a blocked dock is loosely worded, since all of Area B cannot fit before 11:30.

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
| What it does best | It sorts every line correctly, separating the lines run before the pole strike from those after, with the clause cited and live formulas throughout. | It sorts every line correctly under the contract, keeping lines that only look bad and rerunning only those that must go back. | Every keep-or-rerun call is right and tied to its contract clause, including splitting Area B at the pole strike and only holding 311 and 312. |
| What holds it back | The fallback for a tour boat still at the dock doesn't say where to break off Area B to be back before 11:30. | The fallback for a tour boat still at the dock does not say where to break off Area B to return by 11:30. | The fallback for a tour boat still at the dock doesn't say where to break off Area B to get back by 11:30. |
| Why this grade | The keep, rerun and hold decisions are right and traceable to the contract. The one-page boat sheet puts the time-critical dock lines first, with correct coordinates and timed checks. Its only slip is a vague fallback instruction. | All keep, hold and rerun decisions are right, cite the contract clause and trace through live formulas. The one-page boat sheet works around the tour boat and includes the day's checks. The only slip is in a backup plan. | It sorts all 115 line runs correctly with live formulas and clause references, and gives the crew a one-page plan timed around the tour boat and harbor gate. The only flaw is a loose backup instruction. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed C-8.3 floor statistics from the crossings CSV for Area A, Area B, 201-217, 218-231, Area C, and Area C without 304: all match the workbook
- Compared all 339 crossings and all 115 line-log rows with the inputs: every crossing is present, and the line-log values match with no transcription differences
- Recalculated the workbook in LibreOffice: no cached value changed and there were no errors
- Checked RTK radial and vertical differences, bar checks, cast intervals and differences, and staff readings including the 13:15 repeat: all correct against C-3 to C-6
- Checked dispositions against the Exhibit C exceptions: 201-217 kept (C-4.3), 137 kept (C-7.2), 10/15 casts accepted (C-5.2), 304 and 218-231 rerun, 311 and 312 held (C-8.1): all correct
- Recomputed 392A and 393A coordinates from the planned line ends: each starts 220 ft along the line, about 20 ft before the stopping point, re-crosses 310 and then crosses 311 and 312
- Checked rerun timing against logged speeds (about 2.7 kt) and turn gaps: about 2 h 10 min is sound, and the tour boat window, 2 h staff interval, 4 h cast interval and 16:00 gate are all met
- Checked run directions (231A starts at the west end, 224A finishes at the west end by the staff gauge) and the sketch map against the line plan: consistent
- Viewed the rerun sheet, the Summary pages and the chart: readable, no overlaps, and the rerun sheet is one page as asked

Inspector 2:

- Recomputed C-8.3 Floor statistics from the crossings CSV: A -0.016/0.238/0.8%, B all +0.128/0.398, 201-217 +0.017/0.197, 218-231 +0.263/0.553, C +0.035/0.227. All match the workbook.
- Recomputed side slope statistics by area and group. All match, including 5 of 61 over 0.50 ft in Area A.
- Compared all 115 line-log rows with the Lines sheet, and all 339 crossings with the Floor and Slope sheets. No transcription differences.
- Checked position, bar, sound velocity and water level differences and intervals against the field checks file. All values and results are right, including the 4.58 h interval kept under C-5.2 and the 13:05 staff repeat.
- Worked out line dispositions independently: 87 accepted, 218-231 and 304 rerun, 311 and 312 held, 137 kept under C-7.2, 145 not used. They match the workbook.
- Checked check-line length shares (98.6%, 6.6%, 6.8%) and crossing counts. They are right, and only 311 and 312 are short.
- Checked formula patterns down the Lines and crossings columns. They are consistent and live, read limits from the Limits sheet, and show no error values.
- Recomputed the 392A and 393A coordinates from the planned line ends. Both 70 ft segments are right and cross 310, 311 and 312.
- Rebuilt the Tuesday timeline from logged speeds and turn times. About 2 h 10 min is sound, and the staff, sound velocity and gate limits are all met.
- Checked line directions, the end-of-line position near the staff gauge, and the sketch map against the line plan. They agree.
- Viewed the rerun sheet, its map, and the Summary, Lines (first page), water level and check line pages. They are readable with no overlaps, and the rerun sheet is one page as asked.
- Tested the tour boat fallback instruction against the sheet's own times. It does not fit as worded.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Area B lines 218-231 (14 lines, 20,739 ft run) are rejected. The 10/14 closing bar check reads -0.25, -0.26 and -0.27 ft at 5, 10 and 15 ft against a 0.10 ft limit. Their 52 Floor crossings have mean +0.263 ft (limit 0.10, fail), 1.96 x RMSE 0.553 ft (limit 0.50, fail) and 1 of 52 (1.9%) over 0.50 ft (pass). No correction is allowed (C-4.4).
   - The work **agrees**
2. Area B lines 201-217 are kept under C-4.3: the log puts the pole strike at about 12:17, after line 217 ended at 12:15, and their 64 Floor crossings pass on their own (mean +0.017 ft, 1.96 x RMSE 0.197 ft, none over 0.50 ft). Area B taken as a whole fails on bias: 116 Floor crossings, mean +0.127 ft, 1.96 x RMSE 0.398 ft.
   - The work **agrees**
3. Cause is the transducer pole repinned about 3 inches (0.25 ft) high after the strike, found on 10/15. The bar error is constant with depth, so it is draft and not sound velocity. RTK position and staff checks stay good because the antenna is on the wheelhouse roof. No bar check was taken after the disturbance as C-4.1 requires.
   - The work **agrees**
4. Area C line 304 is rejected under C-7.2: 8.3 ft off line against 5 ft, with no obstruction. Area A line 137 (14.6 ft against 10 ft) is kept because the log shows an anchored sailboat. Line 145 was aborted, is not used, and is replaced by 145A.
   - The work **agrees**
5. Area C lines 311 and 312 have only one check line crossing each (391), because 392 and 393 stopped short at the tour boat. They are held under C-8.1 until a second crossing is run. Finishing the north end of 392 or 393 does it; for 392, for example, from about N 1853563, E 6700957 to the planned end N 1853617.8, E 6700927.6, while the tour boat is off the dock, 9:30 to 11:30.
   - The work **agrees**
6. Area A and Area C pass C-8.3 on Floor crossings. A: 122 crossings, mean -0.016 ft, 1.96 x RMSE 0.238 ft, 1 over 0.50 ft (0.8%). C: 29 crossings, mean +0.035 ft, 1.96 x RMSE 0.227 ft, none over. Side Slope crossings (A 61, B 8, C 3) are tabulated separately and not held to the limits. Check line lengths are 98.6% (A), 6.6% (B) and 6.8% (C) of mainline length, against 5%.
   - The work **agrees**
7. Other checks pass. Position: largest radial 0.042 ft and vertical 0.061 ft. Water level: the 10/13 13:05 reading is +0.14 ft, and the 13:15 repeat at +0.02 ft governs (C-6.2); all others are within 0.04 ft. Sound velocity: the 10/15 casts are 4 h 35 min apart, accepted under C-5.2 because they agree within 3.8 ft/s at every depth (limit 5.0).
   - The work **agrees**
8. Tuesday's runs are 218-231, 304 and the missing crossing over 311-312, about 2 hours of sounding at the pace logged on 10/14 (218-231 took 1 h 47 min). Full C-3 to C-6 checks are needed that day (C-9.2), with position, bar and cast before and after, staff at start, end and every 2 hours, and a bar check after any knock to the pole. 304 and the missing crossing fit the 9:30 to 11:30 dock window. Final disposition: Area A 61 mainlines kept; B 17 kept, 14 rerun; C 9 kept, 1 rerun, 2 held; all 10 check lines kept.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
