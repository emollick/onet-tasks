# Draw a sewer plan and profile sheet

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineers](../README.md) › everyday assignment for O\*NET task 20491

> **O\*NET task:** Plan and design transportation or hydraulic systems or structures, using computer-assisted design or drawing tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a gravity sewer for a Jacksonville street moving off septic tanks and draw the permit-ready plan and profile sheet. |
|:---|:---|
| Employer (invented) | Pottsburg Utility Company, Jacksonville, FL |
| To hand over | 24 x 36 plan and profile sheet (PDF) and its DXF drawing |
| Time a person needs from scratch | **28 hours** (three estimates: 25, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 23 minutes |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **POTTSBURG UTILITY COMPANY, Engineering Department**
>
> **To:** Dylan Oliver, Design Engineer  
> **From:** Martha Wheeler, P.E., Engineering Manager  
> **Date:** May 12, 2026  
> **Subject:** Project 26-014, Larkmoor Road Septic Conversion: Sheet C-3, sewer plan and profile
>
> Design the gravity sewer for Larkmoor Road and draw the plan and profile sheet for the permit set. The sewer starts at existing manhole SMH 114 on Barrow Hill Road and runs east far enough to serve every property in the lot schedule that needs service. There is no second phase, so end the main at the last manhole those laterals require.
>
> I want the following by Monday, May 18:
>
> 1. Sheet C-3 as a 24 x 36 PDF, plotted to scale.
> 2. The DXF it was plotted from.
>
> Follow Chapters 3 and 7 of our standards exactly, including the layer names and the list of what the sheet must show. Put the manhole table on C-3. Put the lateral table there too if it stays legible. If it does not, put it on C-4, which is held for that purpose, and include C-4 in the same PDF and DXF.
>
> The City's conditions are in Brian's email of May 7. They are permit conditions. Meet all of them.
>
> Label the clearance at every utility crossing. I will check those first, then the inverts against the slopes and lengths.
>
> In the title block, enter yourself as designer and drafter, date it May 18, 2026, and leave "Checked by" blank. I will check, sign and seal it. Theresa Washington files the set with the City on May 20, so the sheet must be complete when it reaches me.
>
> The cover, general notes (C-2) and standard details (C-5) are finished. Do not repeat them.
>
> Attached: base survey (DXF), survey points (CSV), test hole report, SMH 114 inspection card, lot service schedule, standards excerpt, sheet border (DXF), and Brian's email.
>
> M.W.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-014\_base\_survey.dxf](inputs/26-014_base_survey.dxf) · CAD drawing (DXF), 212 KB
- [26-014\_lot\_service\_schedule.xlsx](inputs/26-014_lot_service_schedule.xlsx) · Excel workbook, 7 KB
- [26-014\_survey\_points.csv](inputs/26-014_survey_points.csv) · CSV table, 9 KB
- [26-014\_test\_hole\_report.pdf](inputs/26-014_test_hole_report.pdf) · PDF, 4 KB
- [City\_ROW\_meeting.eml](inputs/City_ROW_meeting.eml) · email, 2 KB
- [PUC\_border\_24x36.dxf](inputs/PUC_border_24x36.dxf) · CAD drawing (DXF), 65 KB
- [PUC\_standards\_ch3\_ch7.pdf](inputs/PUC_standards_ch3_ch7.pdf) · PDF, 7 KB
- [SMH-114\_inspection\_card.pdf](inputs/SMH-114_inspection_card.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_C-3.dxf](output/26-014_C-3.dxf) · CAD drawing (DXF), 424 KB
- [26-014\_C-3.pdf](output/26-014_C-3.pdf) · PDF, 2.0 MB

26-014\_C-3.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-014_C-3.dxf, page 1" width="300"></a>

26-014\_C-3.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-014_C-3.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Martha,
>
> Sheet C-3 is ready for your check: a 24 x 36 PDF plotted to scale, and the DXF it was plotted from. Both tables fit on C-3 with 0.10 in. lettering, so C-4 is not needed.
>
> **Design**
> - The sewer is 1,095.54 ft of 8 in. PVC from SMH 114 to SMH 114-4, with four new manholes and 20 laterals.
> - It ends 8 ft past the last wye (Block 3 Lot 11), which is about as short as the 5 ft wye clearance allows.
> - Block 3 Lot 1 gets no lateral because it is already on sewer. Lots 9 and 10 share one.
>
> **Clearances at main crossings (1.0 ft minimum)**
>
> | Utility | Station | Clearance |
> |---|---|---|
> | 8 in. water main | 0+18.25 | 5.05 ft |
> | 6 in. hydrant lead | 4+47.50 | 3.83 ft |
> | 24 in. storm drain | 7+06.53 | **1.22 ft** |
> | Fiber duct | 8+42.53 | 4.03 ft |
>
> **Inverts**
>
> | Run | Length | Downstream | Upstream |
> |---|---|---|---|
> | 114 to 114-1 | 392.61 ft | 8.05 | 9.63 |
> | 114-1 to 114-2 | 116.20 ft | 9.73 | 10.20 |
> | 114-2 to 114-3 | 393.72 ft | 10.30 | 11.88 |
> | 114-3 to 114-4 | 193.01 ft | 11.98 | 12.76 |
>
> All four runs are labeled 0.40%. Inverts are rounded up, so no run falls below the minimum slope.
>
> **Please look at these**
> 1. **The storm drain controls the grade.** We pass under it with 0.22 ft to spare. Any steeper grade or higher tie-in downstream uses that up. Note 6 says no open cut and to hold line and grade there.
> 2. **Lateral crossing clearances are estimates.** There are no test holes at the laterals. I used surveyed ground less the deepest reported depth for the water main, gas and fiber. The smallest is 1.78 ft, at Block 2 Lot 11. The table marks the utility elevations as estimated, with confirmation required before laying.
> 3. **City lane condition.** The pipe stays at least 3.4 ft south of the road centerline and 4.6 ft inside the south edge of pavement; the City requires 2.5 ft for each. Getting a straight-run sewer around the curve in that lane is why 114-1 and 114-2 are only 116 ft apart.
> 4. **Block 2 Lot 5 is vacant.** It has no tank elevation, so its "highest invert" entry reads VACANT. Every other lateral is at least 4 ft below the highest invert that would work.
>
> **Survey base**
> - The survey linework is unchanged. Much of its lettering would have plotted below 0.08 in., so I enlarged it to that size.
> - I moved a few survey labels (road stations, benchmarks and the Barrow Hill name) clear of the new work.
> - Spot elevations are in the DXF but turned off on the sheet.
> - The plan view is turned 19 degrees on the sheet only.
> - The "(SEAL AND SIGNATURE)" line in our standard border is 0.07 in. I left it alone.
>
> I checked the DXF with a file audit and plotted the PDF from it, but I did not open it in AutoCAD. Please open it once before Theresa files. The layout is set to monochrome.ctb.
>
> "Checked by" and the seal block are blank for you.
>
> Files are in output/:
> - 26-014_C-3.pdf
> - 26-014_C-3.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | 25 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The slopes, levels and main-line pipe clearances I checked are right, and the City's conditions are covered. The missing valve symbols were also absent from the surveyor's drawing; they and the labelling slips don't change the design or permit.
- **25 minutes** (counts). The sewer design holds up: slopes, levels, clearances and the City's lane conditions all check out. But the plan omits three water shutoff valves that company rules require and crews need, and some lines are unidentified.
  - Add the three surveyed water shutoff valves to the plan, with labels, using the survey point list, then re-plot the sheet and drawing file. (15 minutes)
  - Label the overhead power line and roadside ditches, or add them to the legend, so nobody mistakes their broken lines for buried pipes. (10 minutes)
- **30 minutes**. The sewer design is sound: slopes, levels, lateral connections and City conditions hold up. But the sheet leaves out required water shutoffs and has unclear labels, which should be fixed before it is sealed and filed.
  - Draw and label the three surveyed water shutoff valves on the plan, including the one near the Barrow Hill crossing, then replot the sheet. (15 minutes)
  - Label the overhead power line, roadside ditches and trees, or add them to the legend, so their broken lines are not mistaken for buried pipes. (10 minutes)
  - Add a pointer from the BM-2 benchmark label to its mark, and move the blow-off label so the two cannot be confused. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan leaves out three surveyed water valves, including the 8 in. valve about 14 ft from where the sewer crosses the Barrow Hill water main. The company standard requires existing utilities to be shown, and a crew would need these shutoffs. *(missing)*

Slips that would do no harm:

1. The legend says all other existing work is labeled on the plan. The overhead power line, roadside swales and trees have no label or legend entry, and the broken lines can be confused with buried utilities. *(wording)*
2. The label for survey benchmark BM-2 sits about 30 ft from its mark with no leader line. The mark's circle is directly above the words BLOW-OFF and looks like that fitting. The printed coordinates are correct. *(layout or craft)*

The verdict: The sewer design is sound: slopes, inverts, clearances, lane limits and all 20 house connections check out against the survey and standards. The plan needs small drafting fixes, chiefly adding three surveyed water valves that were left off.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The sewer design meets every slope, clearance, lane and manhole rule, and the inverts, lengths and utility clearances check out. | The sewer design holds together: slopes, inverts, lane position and the tight storm drain crossing all meet the standard, with every clearance labeled. | The sewer design holds together: inverts, slopes, lane limits and the tight storm drain crossing all check, with clearances labeled at every crossing. |
| What holds it back | Three surveyed water valves, one near the Barrow Hill main crossing, are not shown on the plan. | Three surveyed water valves are not shown on the plan, including one close to the Barrow Hill water main crossing. | Three surveyed water valves are missing from the plan, including one near the Barrow Hill water main crossing that a crew may need. |
| Why this grade | The hard part, a buildable sewer that meets company rules and City permit conditions, is right and fully documented. The missing valves are a quick fix at review, and many engineers would make more serious errors. | The sewer would work as drawn, meets the City's conditions, and gives clearances even for the small house connections. The missing valves are a real gap, but a quick markup fixes it without changing the design. | The levels, slopes, clearances and City conditions, which the manager checks first, are right and fully shown. The missing valves appear as points in the survey list and are a quick addition at her review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sewer design meets the company standards and the City's conditions, and the elevations, slopes and clearances I checked agree. The remaining faults are a wrong lot name in the message, a loose legend line and two crossed but readable labels.
- **Nothing** (counts). The sewer design meets the company standards and City conditions, and the elevations and clearances I rechecked add up. The remaining faults are a wrong lot named in the message and slight drafting clutter; neither affects permitting or construction.
- **Nothing**. The sewer design, levels, clearances and City conditions hold up, and the sheet is complete and readable. The remaining faults are a wrong lot number in the message, a few unlabeled trees and wires, and lines touching lettering.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says the sewer ends 8 ft past the last connection, at Block 3 Lot 11. The last connection is Block 2 Lot 11; Block 3 Lot 11 is 15 ft from the end. The drawing itself is right. *(fact or figure)*
2. The legend says all other existing features are labeled on the plan. Tree symbols, overhead power lines and roadside swale lines have no label and no legend entry. They should be labeled or added to the legend. *(wording)*
3. Some new lines run through existing lettering. One label's pointer crosses the stake name "STK B3-L4", and a house connection crosses the road curve radius "600.00". The text is still readable but should be moved clear. *(layout or craft)*

The verdict: The sewer design is sound: levels, slopes, pipe clearances, house connections and the City's lane conditions all check out against the survey and standards. Only small slips remain: a wrong lot number in the message, an overstated legend note and some overlapping lettering.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The sewer design meets every company standard and City condition, with correct inverts and a labeled clearance at every utility crossing. | The sewer passes under the storm drain with 1.22 ft clear while meeting the minimum slope, lane limits and tie-in rule, and every figure agrees. | The sewer passes under the storm drain with 1.22 ft clearance while meeting every slope, lane, manhole and City permit rule. |
| What holds it back | Plan lettering is crowded in places, with some new lines crossing existing labels and a few existing symbols left unexplained. | Some new lines and labels run through existing lettering on the plan, and a few existing features are missing from the legend. | Plan lettering is crowded around the curve, with some new lines crossing existing labels and a few survey symbols left unexplained. |
| Why this grade | The slopes, levels and clearances work, all City conditions are met, and the sheet is complete enough to check and seal. Only small drafting clashes and one wrong lot number in the message need fixing. | The design meets the company standards and the City's conditions, the numbers hold together, and the message points the checker to the real risks. Only small drafting touch-ups and one misnamed lot in the message remain. | The design works, its numbers agree, and every permit condition is met on one complete sheet. It also estimates clearances at each house connection and flags the tight spot. Only small drafting cleanup and one message slip remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Run geometry from the manhole coordinates: 392.61, 116.20, 393.72 and 193.01 ft, total 1,095.54 ft; bearings agree within 1 second; all runs are under 400 ft. OK.
- Slopes from the stated inverts: 0.402, 0.404, 0.401 and 0.404%. None is below the 0.40% minimum, and there is 0.10 ft of fall through each new manhole. OK.
- Crown rule at SMH 114: 7.88 + 0.833 - 0.667 = 8.047, so 8.05 is right.
- Main crossings recomputed from the DXF linework and test holes: 0+18.25 / 5.05 ft, 4+47.50 / 3.83 ft, 7+06.53 / 1.22 ft, 8+42.53 / 4.03 ft. All match, and no main crossing is missing.
- City lane condition: the pipe is never closer than 3.41 ft to the road centerline or about 4.8 ft to the south edge of pavement, against 2.5 ft required. Manholes are 5.5 to 6.2 ft off centerline. OK.
- Number of manholes: the curve and the 400 ft limit require four new ones. None is unneeded.
- All 20 laterals rebuilt from the stakes: wye stations, lengths, inverts, highest inverts and estimated clearances match within about 0.02 to 0.03 ft. Block 3 Lot 1 is omitted and Lots 9 and 10 share one lateral, both correct.
- Wye clearance: the closest wye is 8.00 ft from a manhole center, 5.58 ft from the outside wall. OK.
- Separation and cover: the gas main is about 13 ft away, the 6 in. water main over 21 ft, the Lot 4 lateral 11.6 ft from the hydrant lead, and lateral cover at the right-of-way line is at least 6 ft. OK.
- Rims and 50 ft existing grades interpolated from the survey points match within 0.02 ft.
- Profile measured in the DXF: pipe, manholes, utilities and grade are drawn at true station and elevation at 10:1.
- DXF: R2013, audit clean, layer names, colors and lineweights match 7.7, plan on survey coordinates, viewports at 1:40, survey linework identical to the base file.
- PDF: one page, 36 x 24 in., to scale. Title block is filled in as asked and 'Checked by' is blank.
- Lettering: design text 0.10 in., survey text 0.08 in. The only smaller text is the border line disclosed in the message.
- Viewed the full sheet at 130 dpi and crowded areas at 300 dpi: tables, notes and design labels can all be read.

Inspector 2:

- Recomputed run lengths, stations and bearings from the manhole coordinates: 392.61, 116.20, 393.72 and 193.01 ft all match the sheet.
- Recalculated slopes from inverts and lengths: 0.402, 0.404, 0.401 and 0.404%. All meet the 0.40% minimum. The 0.10 ft drops are correct, and the 8.05 tie-in satisfies the crown rule against the 10 in. outlet at 7.88.
- Recalculated main crossings from the base linework and test holes: 5.05, 3.83, 1.22 and 4.03 ft at the stated stations. The main crosses no other mapped utility.
- Recomputed all 20 laterals from the stakes: wye station, side, length, both inverts, highest invert and estimated crossing clearance. All agree within rounding and interpolation.
- Checked each parcel against the lot schedule: Block 3 Lot 1 is omitted and Lots 9 and 10 share one lateral, both correctly.
- Checked the pipe offset from the road centerline: 3.4 to 6.2 ft south, so the City's 5 ft trench stays in the eastbound lane. Manholes are within 1.5 ft of mid-lane.
- Checked manhole spacing, count, rims, depths, wye clearances and cover: all within the standards.
- Checked existing grade and invert values at every 50 ft on the profile against the survey: they match.
- Checked the DXF: R2013, required layers with the right colors and lineweights, survey linework unchanged, border intact, plan and profile viewports at 1:40, no audit errors.
- Checked the PDF: one 24 x 36 page, plots to scale, lettering legible, title block filled in as asked with Checked by blank.
- Compared message.md with the sheet: figures agree, but one lot reference is wrong.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Sheet meets brief and City conditions; drawing, inverts, clearances and tables are correct. The lot misname is only in the cover note, unlabeled surface features do not affect the sewer, and crossed lettering remains readable—none changes design, sealing or filing.
- **GPT-6.1 Terra (OpenAI): 23 minutes**. The drawing identifies the last connection correctly, but the cover message contradicts it. The permit sheet also leaves several existing features unidentified despite its legend.
  - Identify the existing trees, overhead power lines and roadside swales on the plan or in the legend, and update the PDF from the DXF. (20 minutes)
  - Send a correction stating that the last wye is Block 2 Lot 11, 8 feet from the end; Block 3 Lot 11 is 15 feet away. (3 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New 8 in. invert at SMH 114 is 8.05 (no lower than 8.046): existing 10 in. outlet invert 7.88 + 0.833 = crown 8.713; less 0.667 for the 8 in. pipe. Higher is allowed only if the storm crossing still clears.
   - The work **agrees**
2. Four new manholes (114-1 to 114-4) is the minimum. Straight runs of 400 ft or less that stay 2.5 to 8.5 ft south of centerline need two manholes on the R=600 ft curve, one on the east tangent and one terminal. A five-manhole layout (PC, mid-curve, PT, one intermediate, terminal) meets geometry but conflicts with 3.4's 'no unneeded manholes'.
   - The work **agrees**
3. Reference layout: sewer stations about 3+79, 5+23, 7+97 and 11+05; total length about 1,105 ft. Terminal manhole must lie just past the last stake (road sta 10+91, Block 2 Lot 11), with the wye at least 5 ft from the manhole wall. Other positions on the same rules are acceptable.
   - The work **agrees**
4. Slope is held at or very near the 0.40% minimum up to the storm drain. Reference inverts (in from upstream / out to downstream): SMH 114 8.05 in; 114-1 9.67 / 9.57; 114-2 10.35 / 10.25; 114-3 11.55 / 11.45; 114-4 12.79 out only. Rims from the survey are about 18.00, 18.47, 19.23 and 20.08; depths about 8.4, 8.2, 7.8 and 7.3 ft.
   - The work **agrees**
5. Controlling crossing is the 24 in. RCP at about sewer sta 7+07: bottom outside elev. 12.98, sewer invert about 11.09, top 11.76, clearance about 1.22 ft (1.0 ft required). At a steady 0.50% the clearance falls to about 0.5 ft and fails.
   - The work **agrees**
6. Other main crossings, all with sewer below: 8 in. water main on Barrow Hill at about 0+19, clearance about 5.0 ft; 6 in. hydrant lead at about 4+48, about 3.8 ft; fiber duct at about 8+43, about 3.9 ft. The parallel 6 in. water main and 2 in. gas main do not cross the main; they are crossed by laterals only.
   - The work **agrees**
7. 20 laterals: 22 platted lots, less Block 3 Lot 1 (already sewered from Barrow Hill) and less one because Block 3 Lots 9 and 10 are one parcel. Vacant Block 2 Lot 5 gets one. Lengths are about 33 to 36 ft north and 24 to 28 ft south.
   - The work **agrees**
8. Lateral invert at the right-of-way = main invert at wye + 0.50 + 1.00% x length. Example Block 2 Lot 10: wye about 10+00, invert at wye about 12.87, at right-of-way about 13.22, highest workable 18.41 - 94/96 = 17.43. Every lateral serves its building with more than 4 ft to spare and passes at least 1.9 ft under the 6 in. water main.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
