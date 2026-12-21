# Update Haddon County's road classification file

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › everyday assignment for O\*NET task 16939

> **O\*NET task:** Define or update information such as urban boundaries or classification of roadways.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a county's road classification file for a new urban boundary, road changes and ten local requests, then draft the committee's schedules and map. |
|:---|:---|
| Employer (invented) | Brannock Tull Engineering, Nashville, TN |
| To hand over | Excel workbook (updated line file and five schedules) and 11 x 17 PDF map |
| Time a person needs from scratch | **25 hours** (three estimates: 25, 25, 27) |
| Left for a person after the AI | **10 minutes**, so 99.3% of a person's time is saved (three judges: nothing, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-03187**  
> **Brannock Tull Engineering – Nashville, Mobility Planning**
>
> | | |
> |---|---|
> | Client | Lorimer Area MPO (on-call planning, Task 14) |
> | Requested by | Gloria Pierce, Project Manager (gloria.pierce@brannocktull.com) |
> | Assigned to | Transportation Planner, Mobility Planning |
> | Opened | Mon., March 16, 2026 |
> | Due | Fri., March 20, 2026, noon |
>
> **Subject: Haddon County functional classification update, 2026 cycle**
>
> Bring the MPO's Haddon County classification file up to date and draft the change package. Keith Mejia at the MPO takes it to the Technical Coordinating Committee on April 8.
>
> Three things to work in:
>
> 1. Road system changes since 2022 (Keith's memo).
> 2. The 2020 adjusted urban boundary. FHWA has approved it and the line file is still coded to the 2010 one. Soo-ah Jimenez in GIS has run the route overlay.
> 3. The ten change requests from the City, County and Town. Decide the class for each and give the reason. It goes to the committee as the staff position.
>
> Follow the MPO's coding guide (Rev. 4). Lay out the schedules and map like the approved 2022 package.
>
> **Hand over**
>
> - One Excel workbook (.xlsx): the full updated line file, plus Schedules 1 to 5, each on its own sheet.
> - One map (.pdf), 11 x 17, proposed functional classification, marked Draft and dated March 20, 2026.
>
> Both go straight into the committee packet after Christopher Fox's QC, so finish them to that standard. No cover memo, I'll write it.
>
> **Attached**
>
> - Haddon_FC_LineFile_2025.xlsx
> - Road_System_Changes_2022-2025.docx
> - UAB2020_route_overlay.csv
> - FC_Change_Requests_2026.pdf
> - MPO_FC_Coding_Guide_Rev4.pdf
> - FC_Update_Package_2022_Approved.pdf
> - haddon_fc_lines.geojson, haddon_boundaries.geojson (TN State Plane, US ft)
>
> G. Pierce

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FC\_Change\_Requests\_2026.pdf](inputs/FC_Change_Requests_2026.pdf) · PDF, 446 KB
- [FC\_Update\_Package\_2022\_Approved.pdf](inputs/FC_Update_Package_2022_Approved.pdf) · PDF, 136 KB
- [Haddon\_FC\_LineFile\_2025.xlsx](inputs/Haddon_FC_LineFile_2025.xlsx) · Excel workbook, 17 KB
- [MPO\_FC\_Coding\_Guide\_Rev4.pdf](inputs/MPO_FC_Coding_Guide_Rev4.pdf) · PDF, 10 KB
- [Road\_System\_Changes\_2022-2025.docx](inputs/Road_System_Changes_2022-2025.docx) · Word document, 37 KB
- [UAB2020\_route\_overlay.csv](inputs/UAB2020_route_overlay.csv) · CSV table, 2 KB
- [haddon\_boundaries.geojson](inputs/haddon_boundaries.geojson) · map data, 3 KB
- [haddon\_fc\_lines.geojson](inputs/haddon_fc_lines.geojson) · map data, 69 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Haddon\_FC\_Map\_2026\_Draft.pdf](output/Haddon_FC_Map_2026_Draft.pdf) · PDF, 171 KB
- [Haddon\_FC\_Update\_2026\_Draft.xlsx](output/Haddon_FC_Update_2026_Draft.xlsx) · Excel workbook, 32 KB

Haddon\_FC\_Map\_2026\_Draft.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Haddon_FC_Map_2026_Draft.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Gloria,
>
> The Haddon County workbook and the 11 x 17 draft map are ready for Christopher's QC. The line file now has 129 records (119 before), and 39 of them are marked P. I carried the OffFileLocal sheet over because Schedule 5 draws on it.
>
> **Staff positions**
>
> | Request | Road | Position |
> |---|---|---|
> | 26-01 | SR 388 | Supported in part: class 4 from SR 417 to Gladden Rd, class 5 west of it |
> | 26-02 | Cedar Grove Rd | Supported, 6 |
> | 26-03 | Boat Dock Rd | Not supported, stays 7 |
> | 26-04 | Northfield Dr Extension | Deferred, not built |
> | 26-05 | Veterans Pkwy, full length | Supported, 3 |
> | 26-06 | College St | Supported, 5 |
> | 26-07 | Depot St | Supported, 6 |
> | 26-08 | Sulphur Springs Rd | Supported, 5 |
> | 26-09 | Tate Ln | Supported as modified: 5, not 4 |
> | 26-10 | Parsons Rd | Not supported, stays 6 |
>
> **For your cover memo**
> - **Spring St changes too, though nobody asked for it.** With College St at class 5, Hospital Dr (class 4) would stop short of another arterial. I moved Spring St from SR 417 to College St from 5 to 4 to carry it through.
> - **Bell Station won't get what it hopes for.** Depot St becomes a collector, but a rural minor collector is not eligible for federal aid.
> - **The County loses eligibility on 1.84 miles of Parsons Rd.** That stretch is now outside the urban boundary.
> - **One mileage share is flagged.** Urban minor arterials come to 2.4% of urban miles, against a guide range of 4–14%. The explanation is on Schedule 5.
>
> **Please check**
> 1. **Tate Ln is the closest call.** Class 6 is arguable because of the speed humps and 78% local trips. I chose 5 for its 4,700 AADT and its 2.5-mile link between two arterials. Class 6 would not add or remove a flag on Schedule 5.
> 2. **Some class changes appear only on Schedule 4.** Guide 6.4 says not to repeat them on Schedule 1. This affects the south part of Cedar Grove Rd and the new section of Veterans Pkwy, and Schedule 1 has a cross-reference.
> 3. **The urban code on SR 388 changes at Cedar Grove Rd (3.36).** The boundary actually crosses at 3.42, but the guide's 0.10-mile rule holds it to the existing break.
> 4. **When the boundary splits a record, only the part that changes is marked P.** The other part stays A. The guide doesn't address this directly.
> 5. **Spring St's west end is still described as "Mill St".** Mill St no longer reaches it. Keith's memo says Spring St isn't affected, so I left it, but he may want to reword it.
>
> Files are in output/:
> - Haddon_FC_Update_2026_Draft.xlsx
> - Haddon_FC_Map_2026_Draft.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The road records match the source files and coding guide, all ten requests get a sound decision with a reason, the totals add up, and the map agrees with the schedules. It can go to the planned quality check.
- **Nothing** (counts). Every road change, boundary change and request is handled by the agency's own rules, with sound reasons. The road list, schedules, mileage totals and map agree with each other and the source files. It can go to the planned quality check.
- **Nothing**. All ten requests are decided with sound reasons under the coding guide. The road list, mileage totals, five schedules and map agree with each other and with the source files. It can go to the planned quality check.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook and map are ready for the committee packet. The road records, urban boundary coding, mileage totals and all ten staff positions check out against the source files and coding guide, and the map matches them. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | Line file, five schedules and map all agree, and it catches the knock-on Spring St change that most planners would miss. | It applies the coding guide correctly throughout, including the knock-on Spring Street change and the boundary crossing held to an existing break. | Line file, five schedules and map agree throughout, and it catches the knock-on Spring St change needed when College St is downgraded. |
| What holds it back | Schedules print in very small type, and Cedar Grove Rd's class change is split across two schedules, so readers must follow cross-references. | The printed schedules come out in small type, and some reasons lean on cross-references between sheets that committee members must follow. | Schedule 1 prints in small type, and readers must cross-refer between schedules to follow requests split across them. |
| Why this grade | Every road record, mileage and funding flag I checked held up. All ten requests get sound, guide-based decisions with clear reasons, and the map matches. It could go to quality check and committee almost untouched. | All ten requests get sound, well-reasoned decisions, the road file and mileage totals agree, and the map matches the approved format. It avoids rule-book traps that most practitioners would hit at least once. | Every record, mileage and funding code I checked follows the guide. The ten decisions are sound and explained by road function, and the subtle traps were caught. It could go to quality control almost untouched. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The road records, schedules, totals and map agree and follow the client's guide, and all ten decisions are soundly reasoned. The overbroad funding remark on Depot St is common trade shorthand and changes no road's class.
- **10 minutes** (counts). The road records, mileages, decisions and map are sound and follow the guide. But one sentence going to the committee wrongly tells a small town it cannot get the federal money it hopes to apply for.
  - Correct the statement that Depot Street cannot get federal aid, on Schedule 1 and in the cover-memo advice; sidewalk projects and some paving money remain possible. (10 minutes)
- **10 minutes**. The road file, schedules and map agree with each other and follow the coding guide, and the decisions are well reasoned. One sentence wrongly tells the committee that Bell Station's street cannot get federal money, which could discourage an application.
  - Correct the Depot Street funding statement in Schedule 1, and keep it out of the cover memo: sidewalk projects and some paving can still get federal money. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Schedule 1 and the message say Depot St, as a rural minor collector, cannot get federal aid, so Bell Station's hopes fail. That is too sweeping: federal law (23 U.S.C. 133) still allows sidewalk projects, and some paving money, on such roads. *(fact or figure)*

The verdict: A careful, complete package: the road records, staff positions, mileage tables and map agree with each other and follow the coding guide. Its one fault is telling Bell Station flatly that Depot St cannot get federal aid, when sidewalk money is still possible.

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
| What it does best | The line file, five schedules and map agree with one another, and it catches the unrequested Spring St change needed for network continuity. | The line file, schedules and map agree with each other, and it catches the knock-on Spring St change that nobody asked for. | The line file, schedules and map agree with each other, and it catches the knock-on Spring St change that nobody requested. |
| What holds it back | It tells the committee flatly that Depot St cannot get federal aid, though some sidewalk and paving money remains open to such roads. | It tells the committee Depot St cannot get federal aid, though federal law still allows sidewalk projects and some paving on such roads. | It tells the committee that Depot St cannot get federal aid, which is too sweeping because sidewalk and some paving money remains possible. |
| Why this grade | Every road record, boundary split and mileage total I checked held up, and the decisions follow the guide with sound reasons. The one overstated funding sentence is a quick fix and changes no road's class. | Road records, boundary coding and mileage checked out, and all ten decisions are sound and explained. The overstated funding remark about Depot St needs a one-line fix but changes no classification. Most professionals would leave more to correct. | All ten requests get sound, reasoned decisions under the client's guide, and my record-by-record check of the road file found no errors. The overstated funding remark about one small street is a one-sentence fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the updated line file independently from the 2025 file, Keith's memo, the route overlay and the guide: 129 records, 39 marked P. SEG\_IDs, log miles, lengths, owner, lanes, AADT, FC, URBAN\_ID, NHS, FA\_ELIG, FC\_DATE and STATUS all match the submission.
- Intersected the GIS centerlines with the 2010 and 2020 boundary polygons: the miles inside agree with the overlay and the coded splits. The SR 388 crossing at 3.42 is correctly held to the break at 3.36 under the 0.10-mile rule.
- Recalculated Schedule 5 before and after by class for urban, rural and county, including off-file local miles: every figure and percentage matches. The only share outside Table 2 is urban minor arterial at 2.4%, and it is flagged and explained correctly.
- Checked Schedule 3: 21 records, 24.39 miles rural to urban and 3.09 miles urban to rural. Federal-aid eligibility before and after is correct.
- Checked the ten staff positions against guide sections 5.1 to 5.10 and the request forms: all are defensible, and the facts quoted match the forms. The Spring St consequential change is needed for Hospital Dr continuity.
- Checked Schedule 4 against the memo for C-1 to C-4: dates, log miles, lengths, owners, ordinance numbers and classes all agree.
- Compared the schedule order and columns with the approved 2022 package: they match. Printed pages are legible with nothing cut off.
- Measured the map: 17 x 11 in, scale and scale bar true at 1 inch = 1.79 miles. Colors, highlights, keys, route labels, boundary, date and Draft status are correct, and vacated Mill St is removed.
- Checked the message's counts and claims (119 to 129 records, 39 P, 1.84 miles on Parsons Rd, Tate Ln at class 6 changing no flag): all true.

Inspector 2:

- Line file compared field by field with the 2025 file: 129 records (119 before), 39 marked P. Every difference traces to the memo, the overlay or a request.
- Log miles checked on every route: no gaps or overlaps, and every length equals end minus begin.
- Urban/rural codes checked against the overlay CSV and by intersecting the GIS lines with the 2020 boundary: all match. SR 388 at 3.42 is correctly held to the break at 3.36 under Guide 3.2, and Lick Creek Rd on the boundary is urban under 4.1.
- FA\_ELIG re-derived for all 129 records from class and urban code: no differences.
- Road system changes C-1 to C-4 checked against the memo: log miles, lanes, AADT, dates, deleted record, owner change and the 0.07-mile shift on Industrial Blvd are all correct.
- Ten staff positions tested against Guide Section 5 and Appendix A: all defensible. The Spring St consequential change is needed to keep Hospital Dr continuous. Tate Ln at class 5 rather than 6 is a judgement call, and the message says so.
- Schedules 1 to 4 checked against the line file, request forms and 2022 package: columns, records, miles, AADT, agencies and quoted facts agree. Schedule 3 totals of 24.39 and 3.09 miles are right.
- Schedule 5 recomputed, before and after, urban, rural and county: all figures match. Urban minor arterial at 2.4% is the only share outside Table 2, and the arithmetic in its note adds up.
- Message claims tested, including that putting Tate Ln at class 6 would not change any Schedule 5 flag: true.
- Map checked at 300 dpi: 11 x 17, scale and scale bar agree at 1.79 miles per inch, colors, labels, highlights, keys, boundary, date and Draft status are correct, and the vacated Mill St block is not shown.
- Workbook rendered to pages: no clipped text or formula errors found on the schedules.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Staff positions: 26-01 SR 388 supported in part, 5 to 4 from SR 417 to Gladden Rd only (LM 0.00-6.03), FC 5 stays west of Gladden (AADT drops 7,400 to 2,050, Wardlow County carries 5); 26-02 Cedar Grove Rd supported 7 to 6; 26-03 Boat Dock Rd not supported (dead end, 310 AADT, funding is not a ground); 26-04 Northfield Dr Extension deferred (unbuilt); 26-05 Veterans Pkwy supported at 3, existing and new sections; 26-06 College St supported 4 to 5; 26-07 Depot St supported 7 to 6; 26-08 Sulphur Springs Rd supported 6 to 5 full length; 26-09 Tate Ln supported as modified, 7 to 5 not 4 (78% of trips local, AADT 4,700, 96 driveways); 26-10 Parsons Rd not supported, stays 6 (480 AADT, 1.3 mi from Rocky Branch Rd, funding is not a ground).
   - The work **agrees**
2. Consequential change: dropping College St to 5 strands Hospital Dr (FC 4) at its west end, so Spring St from SR 417 to College St (U2040-020, LM 0.50-0.90) goes 5 to 4 under guide 5.3. Schedule 1 then has 20 existing records, 26.24 mi.
   - The work **differs, and the work is right**: Spring St agrees. Schedule 1 has 19 records, 24.61 mi; Guide 6.4 keeps Cedar Grove's owner-change record on Schedule 4 only.
3. Road system changes: Veterans Pkwy adds U2010-040 (3.74-5.55) and -050 (5.55-8.96) at FC 3, NHS left N; Industrial Blvd new U2100-035 (1.54-2.39) at FC 5 and U2100-040 shifts +0.07 to 2.39-4.36; Old Industrial Blvd U2140-010 (0.00-0.78) becomes FC 7; Mill St U2120-020 (0.36 mi) deleted; Cedar Grove Rd C0310-010 owner becomes City.
   - The work **agrees**
4. Urban/rural coding: 21 existing records change code. 18 go rural to urban (24.39 mi), including Lick Creek Rd 0.00-5.45, which runs along the boundary; 3 go urban to rural (3.09 mi): SR 417 LM 3.48-4.22 and 4.22-4.73, and Parsons Rd LM 3.81-5.65. The SR 388 crossing at LM 3.42 is held to the Cedar Grove Rd break at 3.36 because it is under 0.10 mi away. Updated file has 129 records, up from 119, with 39 marked P.
   - The work **agrees**
5. Federal-aid eligibility: Parsons Rd C0140-020 goes Y to N (rural minor collector). N to Y: both Sulphur Springs Rd records, Lick Creek Rd C0220-010, Midway Rd LM 4.68-6.85, both Cedar Grove Rd records, both Tate Ln records. Depot St stays N even as a collector because it is a rural minor collector. Existing arterials and major collectors stay Y.
   - The work **agrees**
6. Schedule 5 before, urban / rural miles: FC1 6.84 / 17.25; FC3 15.77 / 25.75; FC4 11.55 / 25.26; FC5 12.65 / 38.53; FC6 4.54 / 59.19; FC7 172.67 / 350.17; totals 224.02 / 516.15, county 740.17.
   - The work **agrees**
7. Schedule 5 after, urban / rural miles: FC1 8.57 / 15.52; FC3 29.08 / 21.40; FC4 7.55 / 27.93; FC5 21.54 / 34.86; FC6 13.48 / 49.71; FC7 238.64 / 277.60; totals 318.86 / 427.02, county 745.88 (740.17 + 5.22 Veterans + 0.85 new Industrial - 0.36 Mill St).
   - The work **agrees**
8. Only one after share is outside the guide range: urban Minor Arterial at 2.4% against 4-14%, because Veterans Pkwy moves up to principal arterial and College St down to major collector while the urban total grows with the boundary. Urban principal arterial is 9.1%, inside 4-10%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
