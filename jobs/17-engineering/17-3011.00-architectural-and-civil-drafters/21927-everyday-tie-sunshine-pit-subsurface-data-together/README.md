# Tie Sunshine Pit subsurface data together

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architectural and Civil Drafters](../README.md) › everyday assignment for O\*NET task 21927

> **O\*NET task:** Correlate, interpret, and modify data obtained from topographical surveys, well logs, and geophysical prospecting reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Put a gravel pit's new topo, old and new drill logs, well log and seismic results on one datum, then deliver a picks workbook and three import files. |
|:---|:---|
| Employer (invented) | Latir Materials, Inc. (sand, gravel and ready-mix producer), Questa, NM |
| To hand over | Excel workbook of hole and seismic picks, plus three CSV point files for Civil 3D |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sunshine-ph3**, Tuesday, July 21, 2026
>
> **Vikram Evans** 8:42 AM  
> morning Shirley! got one for you when you're done with the Taos stockpile sheets. need all the Sunshine Phase 3 ground data pulled onto one datum so Monique can build her pit surfaces. we've got Carolyn's new topo, the 2009 test holes, Elizabeth's six borings from June, the supply well log, and the seismic report. right now none of it talks to each other
>
> **Vikram Evans** 8:44 AM  
> usual DS-07 package:
> - the DS-07 workbook, filled in (.xlsx, template's in the folder): every hole, every seismic station
> - three point files for Civil 3D (.csv): existing ground, top of gravel, top of bedrock
>
> make the call on what's what in the logs and the seismic, just leave me a line on the Notes sheet for anything you changed or had to decide
>
> **Carolyn Elliott** 8:51 AM  
> topo file is raw, read my field notes before you use it. control ties for the old pit grid are on the same sheet
>
> **Omar Kaplan** 8:57 AM  
> heads up, TH-2 is in the stockpile pad now. we cut that down in 2014 so the ground there is a good bit lower than when they drilled it. other old holes shouldn't have been touched
>
> **Monique Andrews** 9:03 AM  
> I'm just going to import the point files as they come, so if it's in there I'm using it 🙂 starting on the surfaces Thursday morning
>
> **Vikram Evans** 9:05 AM  
> so end of day Wednesday would be great. no drawings needed on this one, Monique's doing those off her surfaces. thanks!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BH-26-01\_to\_06\_boring\_logs.pdf](inputs/BH-26-01_to_06_boring_logs.pdf) · PDF, 239 KB
- [DS-07\_Subsurface\_Control\_Data.docx](inputs/DS-07_Subsurface_Control_Data.docx) · Word document, 38 KB
- [DS-07\_template.xlsx](inputs/DS-07_template.xlsx) · Excel workbook, 8 KB
- [PW-1\_OSE\_well\_record\_RG-86214.pdf](inputs/PW-1_OSE_well_record_RG-86214.pdf) · PDF, 4 KB · marked "simulated" for this repository
- [SunshinePh3\_control\_and\_field\_notes.pdf](inputs/SunshinePh3_control_and_field_notes.pdf) · PDF, 4 KB
- [SunshinePh3\_topo\_raw\_2026-07-14.csv](inputs/SunshinePh3_topo_raw_2026-07-14.csv) · CSV table, 18 KB
- [TH-1\_to\_TH-7\_driller\_logs\_2009.pdf](inputs/TH-1_to_TH-7_driller_logs_2009.pdf) · PDF, 11 KB
- [TR-2614\_seismic\_refraction\_report.pdf](inputs/TR-2614_seismic_refraction_report.pdf) · PDF, 292 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SunshinePh3\_DS-07.xlsx](output/SunshinePh3_DS-07.xlsx) · Excel workbook, 29 KB
- [SunshinePh3\_EG.csv](output/SunshinePh3_EG.csv) · CSV table, 16 KB
- [SunshinePh3\_TOB.csv](output/SunshinePh3_TOB.csv) · CSV table, 2 KB
- [SunshinePh3\_TOG.csv](output/SunshinePh3_TOG.csv) · CSV table, 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Vikram, the Sunshine Phase 3 package is done: the filled-in DS-07 workbook and the three point files. Everything is on NAD83 NM Central grid and NAVD88. All 14 holes and 35 seismic stations are in the workbook, and every edit or call has a line on the Notes sheet.
>
> **Calls you'd want to know about**
> - **Topo:** points 1345 to 1427 were 1.00 ft high from the rod height mix-up in Carolyn's notes. I lowered them.
> - **Pit grid:** I left CP-4 out of the fit because it's leaning. The other four monuments fit within 0.03 ft, and the TH-1 and TH-5 caps check within 0.06 ft.
> - **TH-2:** the pad was cut 4.7 ft there. Picks come from the 2009 ground, which leaves about 0.3 ft of overburden on the gravel.
> - **Line S-3:** the deep layer is the water table, not bedrock. BH-26-01, right beside the line, has water at 46.9 ft and gravel to 80 ft. I kept that layer out of the bedrock file.
> - **TH-6:** the malpais at 41 ft is a boulder. Bedrock is at 55 ft.
> - **TH-7 and BH-26-01:** neither reached bedrock, so both are NR and only their gravel picks go out.
> - **S-2 4+80:** the stake was gone, so its position and ground come from the stakes on either side.
>
> **For Monique, before she builds on Thursday**
> - **Top of gravel:** the surface comes out up to 0.7 ft above existing ground in the north and east part of the stockpile pad. It is also about 0.2 ft high at the toe of the west break. Where that happens, use existing ground as top of gravel.
> - **Top of bedrock:** there are no bedrock picks around S-3 and BH-26-01, or around TH-7. Please don't extend the surface into either area. Bedrock is below 7398.1 at BH-26-01 and below 7477.9 at TH-7.
>
> **Assumption:** the well record has no ground elevation, so I took PW-1's 2006 ground as the same as today's, 7474.5.
>
> I left "By / date" blank on each sheet for sign-off. I haven't test-imported the point files in Civil 3D.
>
> Files are in output/:
> - SunshinePh3_DS-07.xlsx
> - SunshinePh3_EG.csv
> - SunshinePh3_TOG.csv
> - SunshinePh3_TOB.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The point files match the source logs, survey and company rules, and every trap in the data was handled and noted. One note understates a small overlap by 0.1 foot, but its instruction still holds.
- **Nothing** (counts). Every hole and seismic station is on one datum, and the three point files match the survey, logs and company rules. The one slip, a tenth of a foot in a note, does not change its advice.
- **Nothing**. All holes and seismic stations are on one datum, the traps in the source files were caught, and the point files match the workbook. One note understates a small overlap by 0.1 ft, but its advice still holds.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Note 22 says the top-of-gravel surface rises up to 0.7 ft above the stockpile pad floor and 0.2 ft at the west break. The real maximums are about 0.8 and 0.3 ft. Its advice to use existing ground there still works. *(fact or figure)*

The verdict: The workbook and three point files are accurate and ready to import: old holes, borings, well and seismic lines all sit correctly on one datum, with judgment calls explained. The only slip is one note that understates a surface overlap by about 0.1 ft, harmlessly.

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
| What it does best | It avoids every trap in the source data, including the rod error, leaning monument, false bedrock and slow water-table layer, and delivers import-ready point files. | It handles every trap in the source data correctly, including the rod error, leaning monument, cut pad, boulder and water table, and logs each decision. | It catches every trap in the source data and delivers point files that can be imported as they are, with live formulas behind them. |
| What holds it back | Note 22 slightly understates how far the gravel surface rises above the cut pad, and 24 notes are more than the single lines requested. | Note 22 slightly understates how far the gravel surface rises above the pad floor, though its advice still works. | The warning about gravel sitting above the cut pad slightly understates the overlap, and it is only on the Notes sheet. |
| Why this grade | All four files are complete, follow the office standard and can be imported as they stand. The hard calls are right and explained, and the surface designer is warned where the data runs out. The only slip is harmless. | All holes, seismic stations and three import files are complete and follow the company standard. The point files can be imported as they are, and the notes warn the surface builder where data runs out. Most professionals would miss something here. | Survey errors, the damaged marker, the lowered ground and the false bedrock readings were all handled correctly and explained briefly. The files follow the office standard and can be used directly; the only slip found is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Ground, gravel and bedrock points match the source logs, survey and company standard, and the tricky calls are right and noted. The slightly understated gravel overlap changes nothing, because the advised fix still handles it.
- **Nothing** (counts). The hole and seismic picks, datum fit and three import files follow the office standard and agree with the source records. The gravel height warning is understated by 0.1 ft, but its advice still works.
- **Nothing**. The point files match the survey and logs, every tricky judgment is right and explained, and the files follow the office standard. The warning about gravel above ground is 0.1 ft understated, but its advice still works.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message and Notes line 22 say the gravel surface sits up to 0.7 ft above existing ground in the stockpile pad and 0.2 ft at the west break. The delivered points give about 0.8 and 0.3 ft. The advised fix still works. *(fact or figure)*

The verdict: The workbook and three point files are correct and ready to import, with the survey error, old pit grid, cut-down hole and water table all handled properly. The only slip is two slightly understated overlap figures, which change nothing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It catches every trap in the source data, including the water table posing as bedrock on S-3, and delivers point files ready to import. | It handles every trap in the source data correctly and keeps the false bedrock layer on line S-3 out of the point files. | It catches every trap in the source data, including the rod error, leaning monument, cut pad, boulder and water table, and logs each decision. |
| What holds it back | The stated overlap of gravel above existing ground is about 0.1 ft low, and the files were not test-imported in Civil 3D. | The stated amount by which the gravel surface rises above existing ground is about 0.1 ft too low. | It slightly understates how far the gravel surface rises above existing ground, and leaves that conflict for Monique to fix in her surfaces. |
| Why this grade | All holes and stations are correctly converted, the survey error is fixed, and misleading log entries are read properly. It also warns the next user where the surfaces will misbehave, which most drafters would miss. | The point files can be imported as they are. Survey errors, the damaged monument, the cut ground and the misleading seismic layer were all handled correctly, with live formulas, clear notes and useful warnings for the next person. | The point files can be imported as they are, and the workbook follows the company standard with live formulas. Every tricky reading was called correctly and explained. The only slip is a tenth of a foot in a warning. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- EG file rebuilt from the raw topo: 419 points match. Points 1345-1427 are lowered 1.00 ft, the CP, CHK, SPT and TOC codes are left out, and field numbers and codes are kept.
- Pit-grid fit on CP-1, 2, 3 and 5: formulas and residuals are right. The CP-4 miss is about 0.95 ft and the caps check within 0.03 ft horizontal and 0.06 ft in elevation.
- All 14 holes checked against the logs. TOG, clay seam, TOB, NR, water, net gravel and remarks are right, including the TH-6 boulder, the TH-4 cemented gravel, the broken rock at TH-5 and BH-26-03, and the BH-26-06 lens.
- Existing ground at TH-2, 3, 4, 6 and 7 re-read from my own TIN: all agree within 0.01 ft.
- PW-1 ground: 7477.60 - 1.00 - 2.1 = 7474.50, correct.
- Clay seam plane refitted: rises about 2 ft per 100 ft to the east, and the seam tops fit within 0.6 ft as stated.
- Seismic depths checked against report Tables 2-4. The tie stations, offsets, ratios, interpolation, classes and the 4+80 lost stake are all consistent with DS-07. S-3 Layer 3 as water table is right.
- TOG (49 points) and TOB (38 points) files compared with the workbook: coordinates, rounding, numbering, order and descriptions all match. NR and water table picks are left out.
- 2026 boring GPS positions converted to state plane: the stated 16 ft and 11 ft differences are right and no boring is mislabelled.
- TOG surface built from the delivered CSV and compared with the EG surface: the places where it is above ground are as described, but the maximums are slightly larger than stated.
- Template headers are unchanged, and the Holes, Seismic and Notes page images I opened are readable.

Inspector 2:

- EG file: rebuilt from the raw topo. All 419 points, numbers, codes and coordinates match. 1.00 ft came off only Pts 1345-1427, and CP, CHK, SPT and TOC are excluded as DS-07 requires.
- Datum fit: independent least squares on CP-1, 2, 3 and 5 gives the same shift, rotation (2.2153 deg), scale (0.99958807), elevation shift (6487.356) and residuals.
- 2009 holes: converted positions and ground match. Existing ground read from my own TIN at TH-2, 3, 4, 6 and 7 agrees within 0.01 ft.
- Hole picks: TOG, CLY, TOB, WT, bottom elevation, OB and net gravel checked against every log for all 14 holes. All correct, including the TH-6 boulder, BH-26-06 lens, TH-4 cemented gravel and the NR holes.
- Clay seam: a plane fitted to the seam tops rises about 2 ft per 100 ft east with residuals of 0.6 ft or less, as the Notes say.
- Seismic: report depths match Tables 2-4. Tie stations, offsets, ratios, interpolation and final elevations are correct for all 35 stations. S-3 Layer 3 is correctly carried as water table.
- TOG (49 points) and TOB (38 points) files: numbering, order, descriptions, classes, rounding and values all match the workbook. No NR or WT picks are in them.
- Handheld boring locations converted to state plane: worst misses are 15.6 ft horizontal and 11.1 ft in elevation, matching Note 7.
- TOB coverage: BH-26-01, S-3 and TH-7 fall outside the TOB triangulation, as stated.
- TOG against EG: built both TINs to check the overshoot warning. The locations are right, but the stated maximums are low.
- Workbook pages viewed: readable, no clipped or overlapping content that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Datum fit: holding CP-1, 2, 3 and 5 (CP-4 is disturbed), scale 0.99959, rotation 2.215 degrees (pit north lies clockwise of grid north), elevation shift +6487.36 ft. Residuals are about 0.02 ft. CP-4 misses by about -0.47 N, +0.83 E, -0.38 elev. Caps found at TH-1 and TH-5 check within 0.06 ft.
   - The work **agrees**
2. Existing ground file: 419 of the 432 raw points (drop 5 CP, 4 CHK, 3 SPT, 1 TOC), with points 1345 to 1427 lowered 1.00 ft for the rod height error. Check on CP-5: 7477.19 becomes 7476.19 against 7476.21.
   - The work **agrees**
3. Top of gravel elevations at holes (+/-0.1): TH-1 7497.5, TH-2 7499.6, TH-3 7495.4, TH-4 7500.2, TH-5 7507.9, TH-6 7512.9, TH-7 7513.4, BH-26-01 7473.6, -02 7489.2, -03 7502.2, -04 7504.0, -05 7520.1, -06 7512.9, PW-1 7468.5. With 35 seismic stations the TOG file has 49 points.
   - The work **agrees**
4. Top of bedrock elevations at holes (+/-0.1): TH-1 7433.5, TH-2 7443.6, TH-3 7438.9, TH-4 7450.7, TH-5 7460.4, TH-6 7464.9 (55 ft; the malpais at 41 ft is a boulder), BH-26-02 7421.5, -03 7454.9, -04 7450.2, -05 7474.0, -06 7466.1, PW-1 7376.5. TH-7 (bottom 7477.9) and BH-26-01 (bottom 7398.1) are NR.
   - The work **agrees**
5. TH-2: ground when drilled 7504.56, existing ground about 7499.9, so picks come off the old elevation and only about 0.3 ft of overburden is left. PW-1 ground is 7474.50 (casing shot 7477.60 less 1.00 rod error less 2.1 stickup).
   - The work **agrees**
6. Clay seam matches by elevation, rising east from about 7461.5 at PW-1 to 7493.9 at TH-7, and is absent at TH-6 (6 in. streak) and BH-26-05. At BH-26-06 the seam is 29.7 to 34.0 ft; the 12.4 to 15.6 ft clay is a separate lens but is deducted, giving net gravel 39.3 ft. The 1.5 ft streak in TH-3 is not deducted (net 51.0 ft).
   - The work **agrees**
7. Layer 3 is basalt on S-1 and S-2 but the water table on S-3: 5,650 ft/s, and it ties to 46.9 ft water at BH-26-01 (elev 7431.2), where gravel continues to 80 ft. S-3 gives top of gravel and water only, so the TOB file has 12 holes + 26 stations = 38 points.
   - The work **agrees**
8. Tie ratios, Layer 2 / Layer 3: TH-3 1.173 / 0.893, BH-26-03 1.060 / 0.927, BH-26-04 1.070 / 0.912, TH-6 1.028 / 0.954, BH-26-01 1.072 / 0.955. Sample results: S-1 3+60 TOG 7499.8, TOB 7447.5 (B); S-1 0+00 TOB 7433.0 (C); S-2 4+80 (lost stake, ground 7518.16 from neighbors) TOG 7510.6, TOB 7460.2 (B).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
