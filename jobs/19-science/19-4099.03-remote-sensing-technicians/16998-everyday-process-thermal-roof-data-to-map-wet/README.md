# Process thermal roof data to map wet insulation

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 16998

> **O\*NET task:** Manipulate raw data to enhance interpretation, either on the ground or during remote sensing flights.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a raw night-time thermal image of a warehouse roof into a readable temperature-difference map, marked-up sheets and a schedule of suspected wet insulation and core locations. |
|:---|:---|
| Employer (invented) | Swope Ridge Roof Consulting, Inc., Kansas City, MO |
| To hand over | Delta-T TIFF with world file, two-sheet 11 x 17 marked-up PDF, and Excel schedule |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Soto <jsoto@swoperidgeroof.com>  
> **To:** Kyle Pierce <kpierce@swoperidgeroof.com>  
> **Cc:** Jesse Morgan; Elijah Perkins  
> **Date:** Wednesday, June 10, 2026, 8:12 AM  
> **Subject:** 26-118 Brubaker Leeds: thermal processing for Friday cores
>
> Kyle,
>
> Elijah flew the Brubaker roof last night and the mosaic is attached as raw counts. Right now it's a gray smear and nobody can read it. I need it worked up so Jesse can walk straight to the wet spots. He's cutting cores Friday at 7:00 AM.
>
> Process it per FS-07 and send back:
>
> 1. The Delta-T image (32-bit TIFF with world file)
> 2. The marked-up sheets, IR-1 and IR-2, in one 11 x 17 PDF. Jesse prints these, so they have to read at arm's length on a roof.
> 3. The schedule of suspect wet areas and core locations (.xlsx)
>
> Three different roofs up there, and the white TPO runs a lot colder than the gravel. I want all three readable on the same sheet.
>
> Kwame's walk notes cover what was running, what he saw and his meter readings. Use them to sort wet insulation from everything else that's warm. Alan's roof plan is in there as DXF and PDF, and the mosaic is already on the plan grid.
>
> The square footage goes into Grace Castro's repair budget at Brubaker, so the totals on the sheet and in the schedule need to match.
>
> I need all of it by end of day Thursday. No cover memo.
>
> Judith
>
> Attachments:
> - 26-118_thermal_raw_counts.tif and .tfw
> - 26-118_flight_log.xlsx
> - 26-118_roof_walk_notes.docx
> - 26-118_roof_plan_R-101.dxf and .pdf
> - FS-07_infrared_processing_and_markup.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118\_flight\_log.xlsx](inputs/26-118_flight_log.xlsx) · Excel workbook, 8 KB
- [26-118\_roof\_plan\_R-101.dxf](inputs/26-118_roof_plan_R-101.dxf) · CAD drawing (DXF), 47 KB
- [26-118\_roof\_plan\_R-101.pdf](inputs/26-118_roof_plan_R-101.pdf) · PDF, 5 KB
- [26-118\_roof\_walk\_notes.docx](inputs/26-118_roof_walk_notes.docx) · Word document, 38 KB
- [26-118\_thermal\_raw\_counts.tfw](inputs/26-118_thermal_raw_counts.tfw) · TFW file, 1 KB
- [26-118\_thermal\_raw\_counts.tif](inputs/26-118_thermal_raw_counts.tif) · picture, 566 KB
- [FS-07\_infrared\_processing\_and\_markup.pdf](inputs/FS-07_infrared_processing_and_markup.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_delta\_t\_F.tfw](output/26-118_delta_t_F.tfw) · TFW file, 1 KB
- [26-118\_delta\_t\_F.tif](output/26-118_delta_t_F.tif) · picture, 2.0 MB
- [26-118\_IR-1\_IR-2\_markup.pdf](output/26-118_IR-1_IR-2_markup.pdf) · PDF, 603 KB
- [26-118\_wet\_area\_schedule.xlsx](output/26-118_wet_area_schedule.xlsx) · Excel workbook, 13 KB

26-118\_delta\_t\_F.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118_delta_t_F.tif, page 1" width="420"></a>

26-118\_IR-1\_IR-2\_markup.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-118_IR-1_IR-2_markup.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="26-118_IR-1_IR-2_markup.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Judith,
>
> The Brubaker files are ready: the Delta-T TIFF with its world file, IR-1 and IR-2 in one PDF, and the schedule. The mosaic shows nine suspect wet areas totaling **4,248 SF, or 4.5% of the roof**. The totals on IR-2 and in the schedule match.
>
> | Section | Suspect areas | SF | % of section |
> |---|---|---|---|
> | A | 4 | 3,166 | 5.5% |
> | B | 3 | 690 | 2.6% |
> | C | 2 | 392 | 3.6% |
>
> **Before the number goes to Grace**
> - **Not all of it is confirmed.** Kwame's meter read wet in three of the nine areas: A-1 at RD-2, A-3 at the north parapet, and B-1 at the fishmouth. Those three make up 2,678 SF. The other 1,570 SF is infrared only until Jesse cores it.
> - **A-2 matters most.** It is 850 SF and reads Strong, but it isn't in the walk notes and has no meter reading.
> - **B-2 is the least certain.** It sits by RTU-5 where Kwame noted worn granules and no open seams. Nothing in his notes explains the heat, so I kept it in.
>
> **Left out of the totals**
> - **Warm but dry:** the EF-2 exhaust (X-1) and the gravel bank (X-2). Kwame's meter read dry on both.
> - **Infrared can't read:** the shiny 2021 patch (NR-1, 240 SF) and the standing water at RD-7 (NR-2, 89 SF). The roof under them is unknown, not cleared.
>
> **For Jesse**
> - There are 12 cores: one per suspect area and one dry control per section. IR-2 gives plan feet and a distance to tape from a drain, skylight, unit, vent or roof edge for each.
> - Print at 100%, not "fit to page", to hold 1" = 30'.
> - B-3 is only 4 ft wide, so its core is in the middle.
>
> **Processing**
> - Infrared matched all three contact probe readings within 0.6 °F. FS-07 allows 2 °F.
> - The TIFF still holds numbers inside NR-1 and NR-2. Don't use them.
> - I added a Processing tab to the schedule with the baselines, meter comparison and settings.
> - "Drawn" and "Checked" are blank on both sheets for you to fill in.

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

- **Nothing**. I reprocessed the raw data and got practically the same areas, temperatures and core spots. Totals match between sheet and schedule, false warm spots are explained and excluded, and the drawings are clear enough to cut from.
- **Nothing** (counts). I recalculated the temperatures and areas from the raw image and they match. Totals agree on sheet and schedule, core spots are sound and easy to find, and warm-but-dry spots are properly excluded.
- **Nothing**. I reprocessed the raw image and got the same wet areas, sizes and temperatures. Core locations suit the office procedure, totals match between sheet and schedule, and the printed sheets are clear enough to use on the roof.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work finds the nine suspect wet areas, keeps the warm-but-dry and unreadable spots out of the totals, and gives core locations that can be taped from roof features. Recalculating from the raw image matched its figures, and no mistakes were found.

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
| What it does best | Wet areas, square footage and core points match the image data, and each core has a tape measurement from a fixture Jesse can find. | It finds all nine suspect wet areas, rules out the warm-but-dry ones with reasons, and gives tape measurements to every core. | Finds all nine suspect areas, correctly separates warm-but-dry and unreadable spots, and gives each core both grid coordinates and tape distances from roof features. |
| What holds it back | Some notes and the tape-from list on the printed sheets are small for reading at arm's length on a roof. | The temperature image still holds meaningless numbers over the shiny patch and standing water, and only the spreadsheet's second tab warns about it. | The no-read areas still hold misleading numbers in the Delta-T image, and the warning sits only on the schedule's second tab. |
| Why this grade | Everything asked for is there and follows the office procedure. My recount of the areas matched the schedule, totals agree everywhere, false warm spots are separated with reasons, and the core cutter can walk straight to each point. | I reprocessed the raw data and the areas, temperatures and core spots held up. Totals match between sheet and schedule, false warm spots are excluded with reasons, and the crew can tape straight to each core. | The areas I re-measured from the image match the schedule, and totals agree between sheet and spreadsheet. Office rules are followed closely, and the crew can tape straight to every core. Most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Reworking the raw image gave the same nine wet areas and square footage. Core spots fall on warm roof, totals match across sheets and schedule, false warm spots are excluded with reasons, and the sheets are clear to print.
- **Nothing** (counts). Recalculating from the raw image gives the same nine areas and square footages. Sheets and schedule agree, warm-but-dry spots are kept out of the totals, and core locations are clear enough to walk to.
- **Nothing**. Recalculating from the raw data gave the same wet areas and square footage. Core spots and taping distances check out, totals match everywhere, and the sheets read clearly. The note says plainly what is confirmed and what isn't.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The temperature image, marked-up sheets and schedule are sound and ready to use. Recalculating from the raw data gives the same nine suspect areas and 4,248 square feet, the core locations check out, and no mistakes were found.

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
| What it does best | Every wet area, core and square-foot total checks out against the raw data, on sheets a roofer can walk from directly. | It separates nine suspect wet areas from exhaust, gravel, shiny metal and ponding, with matching square footage and core points taped from real roof features. | It separates likely wet insulation from other warm spots correctly and gives the core cutter clear coordinates plus taped distances from real roof features. |
| What holds it back | The image file still holds misleading numbers over the shiny patch and standing water, and some sheet notes are small for rooftop reading. | The temperature image still holds unusable numbers in the patch and ponded area, and some sheet notes are small for reading on a roof. | Some side notes and the taping list on the printed sheets are small for reading at arm's length on a roof. |
| Why this grade | My recalculation from the raw data matched its areas and temperatures. It separates wet spots from exhaust, gravel and unreadable patches, gives tape distances for each core, and warns which footage is still unconfirmed before budgeting. | My own reprocessing gave nearly the same temperatures and areas. All three roofs read clearly on one sheet, totals match, false warm spots are excluded, and the crew can walk straight to each core. | All three files follow the firm's procedure, areas recomputed from the image match the schedule, and totals agree everywhere. It warns plainly which square footage is unconfirmed before it reaches the client's budget. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt surface temperature and Delta-T from the raw counts using FS-07 1.1, the section emissivities and -21 C sky: baselines came out 63.8 / 61.0 / 57.1 °F against 63.7 / 61.0 / 57.1 submitted. The field matches to under 0.1 °F, with differences only in edge pixels from filter handling.
- Probe check with unfiltered pixels within 1.5 ft: 62.9, 61.0 and 57.2 °F, all within 0.6 °F of contact readings, as stated.
- Delta-T TIFF: 880 x 600, 32-bit float, world file identical to the raw mosaic, every off-roof pixel -9999, no roof pixel blanked.
- Re-outlined areas at 3.0 °F or more with the 3 ft exclusions: the same nine areas, with matching SF, mean, max, center and class. No area of 16 SF or more was missed.
- X-1 54 SF, X-2 256 SF, NR-1 240 SF and NR-2 89 SF reproduced. The reasons match the walk notes and meter readings.
- Cores: each is at or within about 0.1 °F of the warmest 4 ft spot and at least 2 ft inside the outline. B-3 is at the middle of a narrow area. All clear drains, curbs, vents and skylights by 3 ft.
- Dry controls: Delta-T -0.5, -0.2 and 0.2 °F, all more than 10 ft from any outline, X or NR area.
- All 12 tape-from offsets checked against DXF coordinates: correct.
- Totals: 3,166 + 690 + 392 = 4,248 SF, 4.5% of 95,000. IR-2, the schedule and the message agree. The formulas trace correctly.
- Message split of 2,678 SF meter-confirmed and 1,570 SF infrared only: correct.
- All 14 meter readings and their Delta-T values match the walk notes and the image.
- Sheets: 11 x 17, scale bar and plan measure 1 in = 30 ft. North arrow, title, flight date and time, legend and equipment status are correct. Text is 8.5 pt and larger, with no unreadable overlaps.

Inspector 2:

- Reprocessed the raw counts per FS-07 (0.04 K scale, -21 C sky, e = 0.93/0.92/0.90, 5x5 median by section). The submitted TIFF matches my result within 0.06 F everywhere on the roof.
- Baselines: I get about 63.75, 60.97 and 57.11 F against the submitted 63.7, 61.0 and 57.1. The difference has no effect on any class and almost none on area.
- Probe check: infrared reads 62.86, 60.96 and 57.20 F against probes of 63.4, 61.3 and 57.5. All are within 0.6 F, as stated.
- TIFF format: 32-bit float, 880 x 600, world file identical to the raw one, and -9999 on exactly the off-roof pixels.
- Measured all nine suspect areas at 3.0 F and up. Area, center, mean, maximum and class all agree with the schedule. No qualifying area was missed outside the 3 ft edge zones.
- X-1 (54 SF after the 3 ft fan zone), X-2 (256 SF), NR-1 (240 SF) and NR-2 (89 SF) all reproduce.
- Totals 3,166 / 690 / 392 / 4,248 SF and their percentages are correct. They match across IR-2, the workbook formulas and the message, as does the 2,678 / 1,570 SF split.
- Cores: all sit in their areas at or within about 0.1 F of the warmest 4 ft spot, at least 2 ft inside the outline. B-3 is too narrow, so its core is in the middle as FS-07 allows. Clearances are met.
- Dry controls: Delta-T is -0.5, -0.2 and 0.2 F, and each is more than 10 ft from any outline.
- All 12 tape-from offsets were recalculated from the DXF coordinates and are correct.
- All 14 meter readings, the walk-note quotations, the unit on/off status, and the flight date and times match the inputs.
- Sheets viewed at 150 dpi: 11 x 17, 1 in = 30 ft holds, north arrow, scale bar, legend and title block are present, the linework matches the DXF, and nothing is unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dry baselines after conversion (counts x 0.04 K, then emissivity and -21 C sky correction by section): A about 63.8 F, B about 61.0 F, C about 57.1 F (each within about +/-0.4). All agree with the contact probe (63.4, 61.3, 57.5 F) within 0.5 F. Without the emissivity correction they read about 59.7, 56.5 and 51.8 F and fail the 2 F check.
   - The work **agrees**
2. Nine suspect wet areas at Delta-T of 3 F or more: four in A, three in B, two in C. Areas vary a few percent with the noise filter (5x5 median used here), more on the smallest ones.
   - The work **agrees**
3. Section A: A-1 about 1,627 SF at RD-2, center 53,194, mean 8.0 F, Strong. A-2 about 848 SF, center 161,126, mean 7.0 F, Strong. A-3 about 584 SF at the north parapet, center 158,244, mean 6.7 F, Strong. A-4 about 96 SF, center 31,52, mean 4.6 F, Moderate.
   - The work **agrees**
4. Section B: B-1 about 460 SF, center 294,59, mean 6.8 F, Strong. B-2 about 179 SF east of RTU-5, center 372,42, mean 4.9 F, Moderate. B-3 about 51 SF, center 380,130, mean 4.2 F, Moderate.
   - The work **agrees**
5. Section C: C-1 about 318 SF at the tie-in, center 272,165, mean 5.2 F, Moderate. C-2 about 73 SF, center 314,217, mean 4.1 F, Moderate.
   - The work **agrees**
6. Totals: A about 3,155 SF (5.5% of 57,200), B about 690 SF (2.6% of 27,000), C about 391 SF (3.6% of 10,800). Roof total about 4,240 SF, 4.5% of 95,000; a result within about 5% is sound. Sheet and schedule totals match.
   - The work **agrees**
7. Not wet, tagged X: the gravel bank near 201,32 (about 250 SF, meter 11 to 14) and the EF-2 exhaust streak near 65,118 (about 50 to 85 SF, meter 13). Tagged NR: standing water at RD-7 (320,180; about 90 SF) and the aluminum-coated 2021 patch (232-252 E, 118-130 N; 240 SF), which reads falsely cold. None are in the totals.
   - The work **agrees**
8. Twelve cores: nine at the warmest part of each wet area, 2 ft inside the outline (middle of B-3, near 380,130) and 3 ft clear of drains, so core A-1 is not at RD-2 itself; plus dry controls A-D, B-D and C-D at Delta-T within 1 F of zero, for example 80,70; 320,90; 290,222.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
