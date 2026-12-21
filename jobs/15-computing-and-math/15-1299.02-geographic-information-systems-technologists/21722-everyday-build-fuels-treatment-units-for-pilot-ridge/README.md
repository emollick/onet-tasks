# Build fuels treatment units for Pilot Ridge

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21722

> **O\*NET task:** Perform geospatial data building, modeling, or analysis, using advanced spatial analysis, data manipulation, or cartography software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Overlay slope, vegetation, stream buffers, protected sites and landowner permissions to divide a 568-acre wildfire fuels project into mapped treatment units with acreages. |
|:---|:---|
| Employer (invented) | Sutterville Forestry & Mapping, Sacramento, CA |
| To hand over | Zipped shapefiles, acreage workbook and 11 x 17 unit map |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 18) |
| Left for a person after the AI | **35 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances West, Program Coordinator, Pilot Ridge Fire Safe Council  
> **To:** Malia Le, GIS Technician, Sutterville Forestry & Mapping, Sacramento <malia.le@suttervilleforestry.com>  
> **Date:** Monday, May 11, 2026  
> **Subject:** Phase 2 treatment units, Project PRFSC-2025-02
>
> Dear Ms. Le,
>
> The Council is ready to proceed with the treatment unit mapping for Phase 2 of the Pilot Ridge Fuels Reduction project, under our agreement with your firm. Please build the treatment units for the full Phase 2 area and assign each one a treatment.
>
> I have attached the following:
>
> - Phase2_Treatment_Unit_Specification.pdf, the rules the Council adopted on May 6
> - PilotRidge_Ph2_BaseData.zip, our base layers as shapefiles
> - PilotRidge_DEM_10ft.tif, the elevation model
> - ROE_Log_2026-05-08.xlsx, the right-of-entry log as of last Friday
>
> Kindly send us:
>
> 1. The TreatmentUnits and NoTreatment shapefiles, zipped together
> 2. The acreage workbook (.xlsx)
> 3. The unit map (PDF, 11 x 17)
>
> Section 7 of the specification gives the contents of each. The shapefiles and the map will go directly into the bid package, and contractors will carry both at the site walk on Thursday, May 28. The workbook is for the Council's own use. Our board will rely on it for the acreage on each parcel, and to see how the treated total compares with the 440 acres in the grant agreement.
>
> Please use the right-of-entry log as it stands. If more forms are returned, we will request a revision separately.
>
> We would be grateful to have everything by Friday, May 22.
>
> Respectfully,
>
> Frances West  
> Program Coordinator  
> Pilot Ridge Fire Safe Council

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Phase2\_Treatment\_Unit\_Specification.pdf](inputs/Phase2_Treatment_Unit_Specification.pdf) · PDF, 238 KB
- [PilotRidge\_DEM\_10ft.tif](inputs/PilotRidge_DEM_10ft.tif) · picture, 1,008 KB
- [PilotRidge\_Ph2\_BaseData.zip](inputs/PilotRidge_Ph2_BaseData.zip) · ZIP archive, 24 KB
- [ROE\_Log\_2026-05-08.xlsx](inputs/ROE_Log_2026-05-08.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PilotRidge\_Ph2\_Acreage.xlsx](output/PilotRidge_Ph2_Acreage.xlsx) · Excel workbook, 22 KB
- [PilotRidge\_Ph2\_TreatmentUnits.zip](output/PilotRidge_Ph2_TreatmentUnits.zip) · ZIP archive, 97 KB
- [PilotRidge\_Ph2\_UnitMap.pdf](output/PilotRidge_Ph2_UnitMap.pdf) · PDF, 578 KB

PilotRidge\_Ph2\_UnitMap.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PilotRidge_Ph2_UnitMap.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. West,
>
> The Phase 2 shapefiles, acreage workbook and unit map are ready. **The treated total is 421.44 acres, which is 18.56 acres (4.2%) short of the 440 in the grant agreement.** The area divides into 53 units on 20 parcels.
>
> | | Acres |
> |---|---|
> | Mastication (MA) | 117.60 |
> | Hand cut and pile (HC) | 191.79 |
> | Prescribed herbivory (PH) | 112.05 |
> | **Treated** | **421.44** |
> | No right of entry | 84.73 |
> | All other no-treatment ground | 61.62 |
> | **Phase 2 total** | **567.79** |
>
> **For the board**
> - **Right of entry:** Six parcels have no signed form, so none of their ground is treated. That includes 104-030-035, where the owner said yes by phone.
> - **What could close the gap:** The form for 104-030-035 would add only about 7.4 acres. Of the six, only 104-030-007 (no response) or 104-040-009 (declined) would reach 440 alone, at about 24 acres each. The workbook's Summary sheet lists all six, for information only.
> - **Roads:** The specification has no rule for roads, so road surface is counted in the units it crosses. At an assumed 20-foot width, that is about 4.3 acres of the treated total. Please check whether the grant allows this, since removing it would widen the shortfall.
>
> **Before the bid package goes out**
> - **Protected areas:** This ground appears only as "Protected area", with no site numbers, species or descriptions. I added one text field, `REASON_TXT`, to the NoTreatment shapefile to carry that wording beside the code.
> - **Workbook:** Please keep it out of the package. It shows each owner's right-of-entry status and conditions.
> - **Owner requests:** Five parcels have notice, gate or working-hours requests that do not change the units and are not on the map. Contractors will need them, and they are listed on the workbook's Notes sheet.
> - **Printing:** Print the map at actual size on 11 x 17. "Fit to page" will throw off the 1 inch = 600 feet scale.
>
> **Choices I made**
> - **Slope:** Patches under 0.5 acre were absorbed before parcel lines were applied, including those over 60 percent. Other reasonable slope methods I tried moved the treated total by less than 0.1 acre.
> - **Rounding:** Each record is rounded to two decimals, so a parcel's total can differ from its measured acres by up to 0.02. The project totals match the boundary exactly.
>
> Files are in output/:
> - PilotRidge_Ph2_TreatmentUnits.zip
> - PilotRidge_Ph2_Acreage.xlsx
> - PilotRidge_Ph2_UnitMap.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 0 |
| Without it | 25 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The areas follow the Council's rules, cover all of Phase 2 and agree across files. The 18.56-acre shortfall is plain. A few map labels sit on smaller pieces, but colors and parcel lines still identify every piece.
- **Nothing** (the middle answer). I recalculated the treatment areas from the source data, and they follow the Council's rules. Acreages agree across all three products. A few map labels sit on smaller pieces, but color and parcel lines still identify every unit.
- **Nothing**. An independent rebuild from the Council's rules gave matching areas and acreages. Files, map and workbook agree, and protected sites are properly disguised. A few map labels sit on smaller pieces, but colors and parcel lines still identify everything.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. On the map, move the three bold labels to each unit's largest piece, add lighter labels to unlabeled pieces over 2 acres, check all other labels, and re-export the PDF.
- **25 minutes** (counts). Move the three bold labels onto each unit's largest piece, add lighter labels to the unlabeled pieces over 2 acres (030-011-MA, 030-014-MA, 030-018-HC), then check and re-export the map.
- **25 minutes**. Move three bold labels to each unit's largest piece, add lighter labels to every other piece over 2 acres, then re-export and check the map PDF.

**Confirmed mistakes**

Mistakes that matter:

1. The map says bold labels mark each unit's main piece. For 030-018-HC, 030-018-PH and 040-003-PH the bold label is on a smaller piece and the largest has none. Some other pieces over 2 acres also lack the promised lighter label. *(layout or craft)*

The verdict: The treatment units, acreages and 18.56-acre shortfall against the grant are correct and match across the shapefiles, workbook and map. The one fault is on the bidders' map, where three units have their main label on a smaller piece and their largest piece unlabeled.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | The units follow the layered rules correctly, fill the whole area without gaps, and agree across shapefiles, workbook and map. | The units and no-treatment areas follow the Council's rules, cover all of Phase 2 without overlaps, and match across shapefiles, workbook and map. | The units follow every buffer, vegetation and owner rule, cover the whole area without overlaps, and match across shapefiles, workbook and map. |
| What holds it back | Some map labels break the map's own promise, with bold labels on smaller pieces and several sizeable pieces left unlabeled. | Three units have their bold map label on a smaller piece, and some larger pieces carry no label, contrary to the map's own note. | The map's bold "main piece" labels sit on smaller pieces for three units, and some other sizeable pieces have no label. |
| Why this grade | The acreage, buffers and owner conditions hold up when checked, and the board sees the 18.56-acre shortfall plainly. Protected sites stay discreet. The label slips are a quick fix, since color and parcel lines still identify each piece. | The acreage is reliable, and the board sees the 18.56-acre shortfall and which unsigned parcels could close it. Protected sites stay discreet. The label slips could briefly confuse contractors, but colors, parcel lines and the unit table resolve them. | My checks of areas, buffers and treatment rules found no errors. The board gets a clear 18.56-acre shortfall and useful notes. The labeling slip is a nuisance at the site walk, but colors and the unit table limit it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Units, acreages and the 440-acre comparison agree across all files. A few map labels sit on smaller pieces, but colors, parcel lines, the unit table and shapefiles still show which unit each piece belongs to.
- **Nothing** (the middle answer). Acreages, map and map files agree and follow the Council's rules. A few map labels sit on smaller pieces, but every unit is labeled, and parcel lines, colors and the acreage table still show which ground belongs where.
- **Nothing**. Acres, treatments and boundaries follow the Council's rules and agree across all files. A few map labels sit on smaller pieces, but colors, parcel lines, the unit table and shapefiles still identify every unit.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Move the three bold labels onto each unit's largest piece, label the other large unlabeled pieces in lighter type, check every unit's labels against measured piece sizes, and re-export the map.
- **35 minutes** (counts). Compare piece sizes in every unit, move the three bold labels to the largest pieces, add lighter labels to other large unlabeled pieces, then re-export and check the map.
- **40 minutes**. Compare piece sizes, move the three bold labels to each unit's largest piece, add lighter labels or pointer lines to other large unlabeled pieces, then re-export and check the map.

### Confirmed mistakes

Mistakes that matter:

1. The map says bold labels mark each unit's main piece. For 030-018-HC, 030-018-PH and 040-003-PH the bold label is on a smaller piece and the largest is unlabeled, so bidders could credit that ground to a neighboring unit. Some other large pieces also lack labels. *(layout or craft)*

The verdict: The treatment units, acreages and no-treatment ground follow the Council's rules, add up exactly, and the 18.56-acre shortfall is stated plainly. The one fault is on the map: three units are labeled on a smaller piece, leaving their largest piece unmarked.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Applies a layered rule set correctly, so units, parcel acres and map agree, and states the 18.56-acre grant shortfall up front with what could close it. | Applies a complicated rule set correctly, and reconciles every acre by parcel against the boundary and the 440-acre grant commitment. | Shapefiles, workbook and map agree exactly, cover the whole project area, and state the 18.56-acre shortfall plainly with what could close it. |
| What holds it back | Three units have their bold "main piece" label on a smaller piece, and some large pieces are unlabeled, which could confuse contractors at the site walk. | On the bidders' map, three units have their bold "main piece" label on a smaller piece, and some large pieces carry no label. | On three units the bold map label sits on a smaller piece while the largest piece is unlabeled, which could confuse bidders. |
| Why this grade | All three products follow the adopted rules, totals reconcile to the boundary, and sensitive sites stay hidden. The cover note flags issues many would miss. Misplaced map labels need a quick fix, but acreage and boundaries hold. | The acreages, shapefiles and confidentiality wording hold up, and the message flags the shortfall, roads and owner requests. The misplaced map labels need a quick fix, but colors, parcel lines and shapefiles still identify the ground. | The acreage is consistent and follows a detailed rulebook, and the cover message warns about roads, confidentiality and owner conditions. Misplaced labels on three units need a quick map fix, but the shapefiles and acreages are unaffected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all units and no-treatment ground independently from the base layers, DEM and right-of-entry log: treated total 421.44 ac, as submitted
- Compared all 53 units and 60 no-treatment records with my geometry: each differs by about 0.0001 ac or less, and ACRES and PIECES agree
- Coverage: no overlaps or gaps; the records together fill the 567.79 ac boundary; all geometry is valid and in EPSG:2226
- Right of entry and owner conditions: six unsigned parcels are RE; equipment and goat bars are applied to the correct four parcels
- Watercourse zone widths, resource and structure buffers (including structures outside the boundary) and order of precedence all follow the specification
- Slope patches under 0.5 ac absorbed as specified; an alternative slope formula moves the treated total by only about 0.01 ac
- Workbook: unit and parcel figures match the shapefiles, formulas and totals are sound, and the 18.56 ac (4.2%) shortfall is correct
- What-if acres for the six unsigned parcels reproduced (24.29, 23.92, 10.34, 7.40, 7.29, 3.06)
- Road claim reproduced: 9,412 ft of road in treated units, about 4.3 ac at 20 ft wide
- Map: 11 x 17 page, scale measures 1 inch = 600 ft, all 53 units are labeled, and the unit table matches the shapefile
- Confidentiality: no site numbers, species or the word 'cultural' on the map or in the shapefile attributes; RP ground is called 'Protected area'
- Message: the counts, the five parcels with notice, gate or hours requests, and the rounding statements agree with the files

Inspector 2:

- Rebuilt all units from the base layers, DEM and ROE log under the specification: 53 units. Every unit's acres matched within 0.005 and every piece count matched.
- Rebuilt all 60 no-treatment records by parcel and reason: all matched within about 0.006 acre. Treated total 421.45 against 421.44.
- Shapefile geometry: valid, EPSG:2226, no overlaps, and the two layers together fill the 567.79-acre boundary.
- Checked for confidential wording in the shapefile attributes and the map text: only "Protected area" appears, with no site IDs, species or "cultural".
- Workbook: formulas trace, parcel rows sum, and the totals agree with the shapefiles. The 18.56-acre (4.2%) shortfall is right.
- What-if acres for the six unsigned parcels: recomputed as 24.29, 23.92, 10.34, 7.40, 7.29 and 3.06. All match.
- Road claim: 9,412 ft of road in treated units and about 4.3 acres at 20 ft wide. Confirmed.
- Slope-method claim: a second slope method moved the treated total by about 0.01 acre. Consistent with the message.
- Map: page is 11 x 17 and the measured scale is exactly 1 inch = 600 feet. Required layers, legend and unit table are present and the table matches the shapefile.
- Map labels: compared each label's position with the unit pieces. Every unit has a label, but three bold labels are not on the unit's largest piece and many sizeable pieces have none.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Phase 2 totals 567.8 acres; treated plus no-treatment ground must sum to this, with no overlaps or gaps.
   - The work **agrees**
2. Treated acreage is about 421.5 acres (420.5 to 422 across reasonable slope-generalizing methods), about 18.5 acres short of the 440-acre grant commitment.
   - The work **agrees**
3. By treatment: mastication about 117.6 ac (117 to 119), hand cut and pile about 191.8 ac (190.5 to 192.5), prescribed herbivory about 112.1 ac. From Horn percent slope on the 10 ft DEM, 35/60 breaks, 0.5 ac sieve, crossed with WHR type.
   - The work **agrees**
4. No treatment, first reason in Section 3 order: RE 84.7, RP 9.4, ST 14.0, SL 8.8, VG 13.1, WG 6.4, OC 9.0, SM about 1.0 to 1.3; total about 146.3 ac.
   - The work **agrees**
5. 20 of 26 parcels are Signed. No units on 104-030-007, -030-035 (Pending, verbal only), -040-009, -040-010, -040-013, -040-021.
   - The work **agrees**
6. 53 units, one per parcel and treatment. Largest: 030-014-HC 27.8 ac, 040-003-HC 26.0, 040-005-MA 25.7, 030-011-HC 24.2.
   - The work **agrees**
7. Owner conditions: 030-021 and 030-027 bar heavy equipment, so no MA units, mastication ground becomes HC (9.1 and 12.8 ac HC). 030-019 and 030-039 bar goats and sheep, so no PH units; that ground is OC, 9.0 ac together.
   - The work **agrees**
8. Watercourse zone widths come from class and SIDESLP\_P by reach: e.g. Class I WC-16 (32%) and WC-22 (33%) 100 ft, other Class I reaches touching the project 75 ft; Class II WC-25 (31%) and WC-35 (33%) 75 ft; Class III WC-12 (35%) and WC-23 (33%) 50 ft. Shapefiles and map call RP ground only 'Protected area'.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
