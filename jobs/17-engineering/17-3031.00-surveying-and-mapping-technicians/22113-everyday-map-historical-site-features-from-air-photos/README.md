# Map historical site features from air photos

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22113

> **O\*NET task:** Analyze aerial photographs to detect and interpret significant military, industrial, resource, or topographical data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret six air photos from 1939 to 2025 of a vacant Philadelphia industrial parcel, then log and draw every former structure, tank, pond and filled stream. |
|:---|:---|
| Employer (invented) | Wissinoming Geotechnical, Inc., Philadelphia, PA |
| To hand over | Feature log workbook, historical features DXF drawing and a one-sheet PDF plot |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wissinoming Geotechnical, Inc.: job meeting notes**  
> **Job 26-014, 4300 Garrow Street (Port Garrow Cold Storage LLC)**  
> Monday, March 9, 2026, 9:00 am  
> Present: Julia Ruiz PE, Arthur Abebe (drilling), Minh Miller, Ravi Walker. Notes: Bonnie Mason.
>
> **Background**  
> The site is vacant. The client says it was "some kind of mill, then trucking" and has no old plans. Julia will not release boring layout Rev A until she knows what used to stand on the parcel and what was filled in. Minh has six air photos, 1939 to 2025, rectified to one grid.
>
> **Action 1. Ravi, due Thursday, March 12, noon. To Julia, copy Arthur.**
>
> Interpret all six photos and map every historical feature inside the parcel. Hand over:
>
> 1. **Feature log, .xlsx.** Fill in the "Feature log" sheet in Minh's workbook. Follow the "Log rules" sheet exactly. Every column gets filled, and the basis column says what you actually saw in the photo, not just "visible in 1953".
> 2. **Historical features drawing, .dxf.** Add the features to the Rev A base, in the same coordinates, on the layers in the "Drawing layers" sheet. Label each one with its ID and photo years. Do not move or rename anything in the base.
> 3. **Plot of that drawing, .pdf.** One 22x34 sheet at 1" = 40', with title block, legend, north arrow, scale bar and the photo dates. Arthur takes this one into the field, so it has to read in black and white.
>
> Julia's points:
> - She needs heights for any stack or elevated tank, to judge how big the foundations were.
> - If you are not sure what something is, log it and say so in the confidence column. Do not leave it out, and do not call a guess definite.
> - List the borings that hit something. Do not relocate them; she will.
> - IDs, years and limits must match between the log and the drawing.
>
> **Action 2. Arthur.** Hold the PA One Call ticket until Julia issues Rev B.
>
> Files in the job folder: six .jpg photos, the index and log workbook, and the Rev A base .dxf.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-014\_1939.jpg](inputs/26-014_1939.jpg) · picture, 446 KB
- [26-014\_1953.jpg](inputs/26-014_1953.jpg) · picture, 430 KB
- [26-014\_1965.jpg](inputs/26-014_1965.jpg) · picture, 420 KB
- [26-014\_1978.jpg](inputs/26-014_1978.jpg) · picture, 398 KB
- [26-014\_1992.jpg](inputs/26-014_1992.jpg) · picture, 387 KB
- [26-014\_2025.jpg](inputs/26-014_2025.jpg) · picture, 395 KB
- [26-014\_base\_borings\_RevA.dxf](inputs/26-014_base_borings_RevA.dxf) · CAD drawing (DXF), 47 KB
- [26-014\_photo\_index\_and\_log.xlsx](inputs/26-014_photo_index_and_log.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_historical\_features.dxf](output/26-014_historical_features.dxf) · CAD drawing (DXF), 65 KB
- [26-014\_historical\_features.pdf](output/26-014_historical_features.pdf) · PDF, 860 KB
- [26-014\_photo\_index\_and\_log.xlsx](output/26-014_photo_index_and_log.xlsx) · Excel workbook, 19 KB

26-014\_historical\_features.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-014_historical_features.dxf, page 1" width="420"></a>

26-014\_historical\_features.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-014_historical_features.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The feature log, the drawing and the 22x34 plot are done. The six photos show 23 historical features inside the parcel, and 15 of the 20 Rev A borings fall within 10 ft of at least one.
>
> **What stood there**
> - **Mill, 1939 to 1978:** a main mill, a rear building, a boiler house with a stack, a rail siding and a coal pile. A sawtooth-roof building and an elevated tank appear by 1953.
> - **Tanks:** three ground tanks in a berm and one at the boiler house, first seen in 1965.
> - **Houses:** a terrace of eight on Garrow Street, in the 1939 photo only.
> - **Trucking, 1992:** a truck terminal and a fuel island. Both slabs still show in 2025.
>
> **What was filled in**
> - **Stream:** it crossed the northeast part of the parcel and was filled by 1965. It clips the corner of the proposed building at B-20.
> - **Pond:** filled by 1965, entirely under the proposed building.
> - **Two basins, probably wastewater:** the west one was filled by 1965 and the east one by 1978. Both are entirely under the proposed building.
>
> **Heights from shadows**
> - **Stack:** 130 ft.
> - **Elevated tank:** 100 ft to the top of the tank shell.
>
> The same method agrees with the 62 ft church tower to within about 2%.
>
> **Borings within 10 ft of a feature**
>
> | Boring | Feature |
> |---|---|
> | B-1 | Boiler house |
> | B-2, B-7 | Rail siding |
> | B-3, B-4 | Sawtooth building and truck terminal slab |
> | B-5 | Truck terminal slab |
> | B-10 | Middle tank and berm |
> | B-13 | Pond |
> | B-14, B-15 | West basin, east basin |
> | B-16 | Rail siding, possible fill |
> | B-17, B-19 | Possible fill only |
> | B-18 | Storage yard, possible fill |
> | B-20 | Stream, the fill over it, possible fill |
>
> B-6, B-8, B-9, B-11 and B-12 are clear. B-6 is only 16 ft from the fuel island pad.
>
> **Before Rev B**
> - **Possible buried fuel tanks:** four small round marks on the fuel island pad in 1992 look like tank covers. Check tank records before drilling near it.
> - **The stream may now run in a pipe:** none shows in the photos, so check the city sewer records.
> - **The "possible fill" strip (FL-02) is the weakest call:** it rests on tone alone in 1992 and could be just gravel parking.
> - **Uses are partly inferred:** the boiler house, coal pile, basins and fuel island are logged as Probable.
>
> Nothing has been checked in the field or against records. Sharp edges are good to about 2 ft and fill edges to about 10 ft.
>
> The base drawing is unchanged. I added a "Borings" sheet to the workbook with the distance from each boring to its nearest features. "Interpreted by", "Checked by" and the dates are blank for you to fill in.
>
> Files are in output/:
> - 26-014_photo_index_and_log.xlsx
> - 26-014_historical_features.dxf
> - 26-014_historical_features.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 4 |
| Without it | nothing | 0 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All the old structures are mapped, dated and matched to the borings they affect, and the field sheet is clear. The faults are loose remarks that change no boring decision, and the blank name boxes get filled at normal sign-off.
- **Nothing** (counts). Every old structure, pond and filled area is logged, mapped and matched to the planned borings. The slips are in side remarks and change no boring decision. Names and dates get filled in at normal sign-off.
- **Nothing**. Every feature I could see in the six photos is mapped in the right place, and the affected borings are listed. The remaining slips are small wording points and unsigned name boxes, which change no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The boxes for who interpreted the photos, who checked the work and the date are blank on the plot, and the log's name and date are blank too. They should be filled in, or marked as awaiting signature, before the sheet goes to the field. *(missing)*
2. The log says no trace of the rail siding was seen in 1978. The 1978 photo shows a faint darker band along most of the old curve, which should have been noted as a likely ballast trace. *(fact or figure)*
3. The log says the 1992 light strip covers the sites of both basins and the storage yard. It covers only about 71% and 47% of the basins and 86% of the yard. The drawing shows this correctly. *(wording)*
4. The log says the smokestack stands 12 ft off the boiler house wall. That is the distance to the stack's center; the clear gap is about 6 ft, and the log does not say which it means. *(wording)*

The verdict: A thorough, dependable job: every old feature is found, measured, dated and honestly graded, and the log, drawing and boring list agree. Only small slips remain: blank name and date boxes, a missed faint rail trace and two loosely worded remarks.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Finds and maps all 23 features, with shadow-measured heights, honest confidence ratings and IDs, years and limits that match across log, drawing and plot. | It finds and maps every historical feature across six photos, with specific photo evidence, cross-checked heights and honest confidence ratings. | All 23 features are traced tightly to the photos, with evidence, honest confidence ratings and shadow heights cross-checked across several years. |
| What holds it back | Name, checker and date boxes are blank, and a few log remarks are loose, such as missing the faint 1978 trace of the rail siding. | Interpreter, checker and date boxes are blank, and a few log remarks are loose, such as missing the faint 1978 rail trace. | The interpreter, checker and date boxes are blank, and a faint 1978 trace of the old rail siding went unreported. |
| Why this grade | The engineer can revise her boring layout straight from this. Nothing important is wrong, guesses are labelled as guesses, and the black-and-white field sheet lists every affected boring. Only small wording slips and unsigned boxes remain. | The engineer can re-plan her borings directly from this. Log, drawing and plot agree, heights are checked across several photos, guesses are labeled as guesses, and the remaining slips are small paperwork or wording points. | Laid over the six photos, the mapped outlines fit closely. The log, drawing and field sheet agree, affected borings are listed, and guesses are marked as guesses. The remaining slips would not change any drilling decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every old structure, pond and fill area in the photos is logged and mapped, and the affected borings are listed. The slips are loose wording in the message and remarks; they would not change where anyone drills.
- **Nothing** (counts). Every past feature is logged and mapped in the right place, log and drawing agree, and the affected borings are correctly listed. The few loose phrases would not change where anyone drills.
- **Nothing**. Every old structure visible in the six photos is mapped in the right place, and log and drawing agree. The slips are loose wording in the message and remarks, and would not change any drilling decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message lists the main mill, rear building, rail siding and coal pile under "1939 to 1978". The 1978 photo shows all four already gone. The log and drawing give the correct years. *(fact or figure)*
2. The log says the possible-fill strip "covers the sites of" both old basins and the storage yard. As drawn it covers about 71%, 47% and 86% of them, so it should say "covers part of". *(wording)*
3. The log says the smokestack stands 12 ft from the boiler house wall. That is the distance to the stack's centre; the clear gap is about 6 ft, and the log does not say which it means. *(wording)*
4. The log says no scar of the rail siding shows in 1978. A very faint darker band does follow part of the old track line in that photo and should have been noted in the remarks. *(fact or figure)*

The verdict: A thorough, reliable set: log, drawing and plot agree with each other and the photos, heights are sound, uncertain items are flagged, and affected borings are correctly listed. The only faults are a few loose remarks and one loose date range in the message.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds and maps all 23 past features, with heights checked across several photos and a clear list of the borings that hit them. | Every feature is traced tightly to the photos, with specific evidence, honest confidence ratings and a checked list of borings that hit something. | It finds and maps all 23 features, matches log to drawing, and backs each call with what was actually seen in each photo. |
| What holds it back | The cover message and a few log remarks are loosely worded, such as giving 1978 as the end year for mill parts already gone. | A few loose statements, such as the message dating the whole mill to 1978 when several parts were already gone by then. | The cover message groups the mill, siding and coal pile under 1939 to 1978, though they were gone by the 1978 photo. |
| Why this grade | The log, drawing and plot agree, follow the firm's rules and read in black and white. Uncertain items are flagged honestly, and the engineer can revise the borings from it. The slips are only in wording. | The engineer gets a complete log, matching drawing and field sheet she can use straight away. Outlines fit the photos, heights were cross-checked, and guesses are labelled as guesses. The only faults are small wording slips. | Everything asked for is there and follows the office rules. Heights are cross-checked over several photos, guesses are labelled as guesses, and the engineer can re-plan borings from it. The slips are wording only. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Base DXF compared entity by entity: all 42 Rev A base entities are unchanged, and base layers are not renamed.
- All 23 features are on the specified H- layers with the right colours and entity types. Labels are 5 ft high, and IDs and years match the log and the PDF.
- Overlaid every mapped outline on the six photos using the stated grid: outlines fit the photo edges, and I found no loggable feature missing.
- Recomputed centres, sizes and areas from the DXF: they agree with the log under the rounding rules. Stream and track centres are centreline midpoints.
- Recomputed all 20 boring distances: the 15 borings within 10 ft and the 5 clear borings are correct, and the Borings sheet distances agree.
- Recomputed the In proposed building column against C-BLDG-PROP: every Y, N and Part is correct.
- Computed sun altitude for each flight (1953 is 41.4 deg): the 130 ft stack and the tank at about 102 ft, logged as 100 ft, both hold. The 1953 church tower shadow gives about 61 ft against 62 ft.
- Checked first, last and gone-by years against the photos: correct.
- PDF is one 34 x 22 in page at 1 in = 40 ft. It has a title block, legend, north arrow, scale bar and photo dates, and it reads in black and white.
- Original workbook cells are all preserved, and every column of the log is filled for all 23 rows.

Inspector 2:

- Viewed all six photos with the parcel and the submitted DXF features overlaid: every loggable feature I could find is in the log, and the drawn limits sit on the photo edges.
- First photo, last photo and gone-by years for all 23 features checked against the photos: correct.
- Sun elevation computed from date, time and latitude/longitude (1953: 41.4 deg). Stack comes out at about 129-132 ft and elevated tank at about 101-103 ft, which supports the logged 130 and 100 ft.
- Centers, sizes and areas recomputed from the DXF geometry: they match the log after the standard's rounding.
- Distances from all 20 borings to every feature recomputed: 15 are within 10 ft, and the lists in the log, Borings sheet, plot and message agree.
- In-proposed-building flags (Y / N / Part) recomputed against C-BLDG-PROP: all correct.
- DXF compared with the Rev A base: no base entity moved, changed or removed. H- layers have the required names and colors, labels are 5 ft high, and the file audit is clean.
- PDF is one 22x34 in page. Boring spacing confirms 1 in = 40 ft. It is grey and black only, with title block, legend, north arrow, scale bar and photo dates present and labels readable.
- Workbook compared with the original: Photo index, Log rules and Drawing layers sheets are unchanged.
- FL-02 overlap with the older features computed from the DXF: BS-01 71%, BS-02 47%, SP-02 86%.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 22 features under the log rules: 6 buildings (main mill, smaller building beside the boiler house, boiler house, row of 8 houses, sawtooth-roof shed, truck terminal), 1 stack, 5 tanks (3 in the berm, 1 by the boiler house, 1 elevated), 1 berm, 2 water (creek, pond), 2 basins, 1 fill area, 2 stockpile/storage (coal pile, open yard), 1 rail spur, 1 fuel island pad.
   - The work **differs, and the work is right**: Adds one light strip seen in 1992, graded Possible with caveats, as the brief asks for uncertain features.
2. First-last photo years: mill and smaller building 1939-1965 (rubble and slab in 1978); boiler house and stack 1939-1978; houses 1939 only; sawtooth shed and elevated tank 1953-1978; truck terminal and fuel island 1992 only (slab and pad still visible 2025); rail spur 1939-1965 (ballast trace 1978); coal pile, creek and pond 1939-1953; west basin 1953 only; east basin 1953-1965; berm, west and middle tanks, boiler-house tank and storage yard 1965-1978; east tank 1965 only (ring scar 1978); bare fill 1965 only.
   - The work **agrees**
3. Heights from shadows: stack about 130 ft (1965 sun altitude 45.2 deg, shadow about 129-132 ft; 1953 41.4 deg, about 147 ft); elevated tank about 105 ft to top, 95-115 acceptable. Check: the 62 ft church tower casts about 61 ft in 1965 and 70 ft in 1953.
   - The work **agrees**
4. Main sizes: mill 200x60 ft (12,000 sf); smaller building 70x90; boiler house 50x45; houses 128x32; sawtooth shed 160x150 (24,000 sf); terminal 270x65 (17,600 sf); fuel pad 86x38; basins 60x60 each inside; pond about 95x75 (6,000 sf); tanks 36, 36, 24 and 30 ft diameter; elevated tank 30 ft; berm about 136x64; creek about 325 ft long by 24 ft wide; spur about 480 ft in the parcel; fill roughly 20,000-30,000 sf.
   - The work **agrees**
5. Centers (E, N, within about 5 ft): stack 2719835, 251577; boiler-house tank 2719880, 251616; pond 2719948, 251730; west basin 2720000, 251842; east basin 2720073, 251864; elevated tank 2720243, 251683; middle bermed tank 2720160, 251797.
   - The work **agrees**
6. 13 borings lie within 10 ft of a feature: B-1 boiler house; B-2, B-7, B-16 rail spur; B-3, B-4 sawtooth shed and truck terminal; B-5 truck terminal; B-10 berm and middle tank; B-13 pond; B-14 west basin; B-15 east basin; B-18 storage yard; B-20 creek and fill. Clear: B-6, B-8, B-9, B-11, B-12, B-17, B-19 (nearest feature over 15 ft).
   - The work **differs, and the work is right**: Same 13 borings, plus B-17 and B-19, which lie inside the extra possible-fill strip and are labelled so.
7. Against the proposed building: wholly inside are boiler house, stack, coal pile, boiler-house tank, pond, both basins, west bermed tank, storage yard and fuel pad; partly inside are sawtooth shed, truck terminal, berm, middle tank, rail spur, and the creek and fill at the northeast corner; outside are mill, smaller building, houses, elevated tank and east tank.
   - The work **agrees**
8. Confidence should be graded: stack, tanks, spur, creek, sawtooth shed are Definite; fuel island with possible underground tanks (canopy plus four dark covers on a pad), basins' use and storage yard contents are Probable or Possible, not Definite.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
