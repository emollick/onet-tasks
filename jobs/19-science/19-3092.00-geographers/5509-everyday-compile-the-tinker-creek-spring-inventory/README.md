# Compile the Tinker Creek spring inventory

[All jobs](../../../README.md) › [Science](../../README.md) › [Geographers](../README.md) › everyday assignment for O\*NET task 5509

> **O\*NET task:** Gather and compile geographic data from sources such as censuses, field observations, satellite imagery, aerial photographs, and existing maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine field forms, aerial photo interpretation, digitized map springs and a 1981 water list into one spring inventory workbook and matching point file for a watershed. |
|:---|:---|
| Employer (invented) | Owyhee Headwaters Trust, Boise, ID |
| To hand over | Excel workbook and GeoJSON point file |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Kelly <dkelly@owyheeheadwaterstrust.org>  
> **To:** Alexander Luna <aluna@owyheeheadwaterstrust.org>  
> **Cc:** Peggy Stone <pstone@owyheeheadwaterstrust.org>  
> **Date:** Monday, November 9, 2026  
> **Subject:** Tinker Creek spring inventory
>
> Dear Alexander,
>
> Please compile the spring inventory for the Tinker Creek watershed from the sources we have gathered this year. The Restoration Committee will use it on December 3 to choose the springs we fence and repair in 2027, and Peggy will load it into our database.
>
> The attached sources are:
>
> - the 22 visit forms from this season's two field crews, with the waypoint file from Lucas and Hannah's GPS
> - Emma's interpretation log from the 2023 aerial imagery
> - the springs Ethan digitized from the Tinker Butte and Coyote Rim quads
> - the grazing association's 1981 list of range water developments
>
> I have also attached the base file with the watershed boundary, quad outlines and sections, our compilation standard (revision 4), and the blank workbook template.
>
> Kindly follow the standard throughout. I would like one row for each spring inside the watershed, and every record in the four sources accounted for, including those that do not become a site. Please use the remarks to explain any match or position that a committee member might question.
>
> By Friday, November 20, please send me:
>
> 1. the completed inventory workbook, as TK_spring_inventory_2026.xlsx
> 2. the same sites as a point file, TK_spring_sites_2026.geojson
>
> The committee will not need a separate report.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Denise Kelly  
> Director of Research  
> Owyhee Headwaters Trust, Boise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [compilation\_standard\_rev4.docx](inputs/compilation_standard_rev4.docx) · Word document, 40 KB
- [crew1\_waypoints.gpx](inputs/crew1_waypoints.gpx) · GPX file, 2 KB
- [field\_forms\_2026.pdf](inputs/field_forms_2026.pdf) · PDF, 30 KB
- [photo\_interpretation\_log\_2023.csv](inputs/photo_interpretation_log_2023.csv) · CSV table, 4 KB
- [quad\_springs\_digitized.xlsx](inputs/quad_springs_digitized.xlsx) · Excel workbook, 8 KB
- [range\_water\_list\_1981.pdf](inputs/range_water_list_1981.pdf) · PDF, 3 KB
- [spring\_inventory\_template.xlsx](inputs/spring_inventory_template.xlsx) · Excel workbook, 8 KB
- [tinker\_creek\_base.geojson](inputs/tinker_creek_base.geojson) · map data, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TK\_spring\_inventory\_2026.xlsx](output/TK_spring_inventory_2026.xlsx) · Excel workbook, 28 KB
- [TK\_spring\_sites\_2026.geojson](output/TK_spring_sites_2026.geojson) · map data, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've completed the Tinker Creek spring inventory workbook and a matching point file. It lists 45 springs inside the watershed, and all 120 source records are accounted for.
>
> | Status | Springs |
> |---|---|
> | Visited, water present | 14 |
> | Visited, dry | 4 |
> | Visited, no spring found | 1 |
> | Not visited, seen on 2023 imagery | 17 |
> | Not visited, quad or 1981 list only | 9 |
>
> Of the 120 records, 102 belong to a site, 7 are outside the boundary, 8 are not springs and 3 are low-confidence photo records held back. The spring Lucas and Hannah asked about (F26-10) is 386 m outside the watershed.
>
> **Before the committee chooses sites**
> - **Unvisited springs:** 26 of the 45 have no 2026 visit, so they have no condition rating or current flow. Eight of those have structures on record.
> - **Twin Pipe (TK-030) and Arregui (TK-037):** these are known only from the 1981 list, and their positions are good to about 285 m at best. They need to be found before any work is planned.
> - **Pole Corral Seep (TK-006):** the crew read its position off the quad by hand, to about 25 m. It needs a GPS fix.
> - **Shearing Corral (TK-005):** it flowed at 0.112 L/s in June but was dry on September 16, so it is listed as dry. The June readings are in the remarks.
>
> **Matches someone may question**
> - **Badger Spring (TK-016):** I matched it to "Badger Hole Spr" on the 1981 list, which is placed one quarter-quarter to the south. This is the least certain match. If it is wrong, the headbox, trough and 1981 flow belong to a separate spring.
> - **Juniper Trough (TK-018), Mud Flat (TK-022) and North Fork No 1 (TK-027):** these were matched to the 1981 list by quarter-quarter alone, because the quad gives them no name. Under the standard's naming order, the crew's "Two Posts Spring" is listed as Juniper Trough Spring.
> - **Magpie (TK-034):** the quad symbol is 125 m from the source. The crew confirmed it is the same spring.
> - **Unnamed quad spring (TK-035):** the crew searched and found nothing. It stays in the inventory at the quad position, as the standard requires.
>
> **For Peggy:** I converted the quad positions with the office constants, not NADCON. The template's columns, order and code lists are unchanged; I only widened some columns and added print settings. Where a field holds more than one record number, they are separated by semicolons.
>
> Files are in output/:
> - TK_spring_inventory_2026.xlsx
> - TK_spring_sites_2026.geojson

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

- **Nothing**. All 45 springs and every source record are accounted for. Positions, flows, names and statuses matched the sources when recalculated. The map file agrees with the workbook, and doubtful matches are explained in plain remarks.
- **Nothing** (counts). All 120 source records are accounted for. The 45 springs' positions, flows, elevations and matches agree with the sources and the office standard, doubtful cases are explained, and the map file matches the workbook.
- **Nothing**. All 45 springs sit inside the watershed, every source record is accounted for, and positions, flows and codes I checked follow the standard. Doubtful matches are explained in the remarks, and the map file matches the workbook.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The inventory lists 45 springs, accounts for all 120 source records, and follows the Trust's standard. Positions, flows, elevations and matches held up when recalculated, the map file agrees with the workbook, and remarks explain doubtful cases. No mistakes were found.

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
| What it does best | Every source record is traced to a site or a stated reason, with the tricky matches and positions handled correctly under the standard. | All 120 source records are traced to 45 correctly placed springs, with the awkward matches and positions explained in plain remarks. | Every one of the 120 source records is traced to a site or a stated reason for exclusion, with conversions and matches correct. |
| What holds it back | Some remarks are long, and doubts the committee should weigh, such as unvisited sites, are only found row by row. | The wide sites table has no filters or summary, so committee members must scan 31 columns to pick out candidate springs. | The wide 31-column sheet gives the committee no quick way to pick out priority springs, though the standard did not ask for one. |
| Why this grade | All 45 springs and 120 source records are accounted for. The positions, flows and codes I checked hold up, the map file matches the workbook, and remarks explain each doubtful match. Most professionals would slip somewhere in this. | It follows a detailed standard almost flawlessly. Coordinates, sections, flows and codes checked out, tricky cases were settled correctly, and doubtful matches are flagged. Most professionals would slip on several of these details. | It handles every trap in the sources correctly: old map coordinates, duplicates, a pipeline leak, misplaced symbols and springs outside the boundary. It explains doubtful matches plainly, and the map file matches the workbook exactly. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 120 source records are accounted for. Positions, flows, matches and codes I checked against the sources and standard hold up, the two files agree, and doubtful springs are clearly flagged for the committee.
- **Nothing** (counts). All 45 springs and 120 source records are accounted for under the Trust's standard. Positions, sections, and the map file checked out. Doubtful matches and weak positions are clearly explained for the committee.
- **Nothing**. All 120 source records are accounted for, the 45 springs follow the office standard, the map file matches the workbook, and doubtful matches and positions are clearly explained for the committee.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The inventory is sound: 45 springs, correctly placed, matched and numbered, with all 120 source records accounted for and the map file matching the workbook. Doubtful matches and rough positions are plainly flagged, and checking against the sources turned up no mistakes.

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
| What it does best | It resolves every tricky match and position by the office standard, and explains each questionable one in specific, checkable remarks. | Every one of the 120 source records is traced correctly to a spring or a stated reason for exclusion, following the standard's tricky rules. | All 120 source records are traced to 45 correctly placed springs, and the remarks explain each doubtful match or position. |
| What holds it back | The wide sites table splits across printed pages, so committee members must flip between sheets to read one spring's full record. | Remarks are dense and technical in places, so committee members must read long cells to find what affects their choices. | Routine remarks and record notes make the wide table dense for committee members, who must dig for the few that matter. |
| Why this grade | All 120 records are accounted for, positions and flows check out, and the map file matches the workbook. The traps in the sources were caught, and the message tells the committee which springs still need care. | Positions, matches, flows and codes follow the trust's rules with no significant error found. Doubtful matches are explained openly, the map file agrees with the workbook, and the message warns the committee what to check first. | It follows the office standard closely, handles the difficult matches, map conversions and repeat visits correctly, and its two files agree. It also warns the committee which springs need checking first. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-derived all 120 source positions (GPX to UTM, NAD27 constants, quarter-quarter centers from the section polygons): all match SOURCE\_RECORDS within 1 m
- Boundary test on every record: the same 7 fall outside, at the same distances (386, 951, 382, 370, 654, 909 and 836 m)
- Dispositions: 102 SITE, 7 OUT, 8 NOTSPR and 3 HELD, all consistent with section 4 of the standard; every record is present and in source order
- 45 sites: north-to-south numbering, LAT/LON, section, quad, position source and accuracy all check out
- Record IDs in SITES agree with SOURCE\_RECORDS in both directions; N\_SOURCES is correct, including the NOTF visit left uncounted
- 1981 list matches: all sit in the stated quarter-quarter except Badger, which is one to the south and flagged; nothing else adjoins Twin Pipe or Arregui
- Discharges recalculated from mean fill times (10 L and 1 gal containers): all match to 3 places
- 1981 gpm to L/s, green area sums (including Mahogany 1,340 + 560) and elevations (DEM, or feet to meters): all match
- Visit dates, water quality, spring type, condition, status and development checked against the 22 forms: all match, with the latest visit used for Shearing Corral
- Distances quoted in the remarks agree with the coordinates
- GeoJSON: 45 points, all SITES fields under the same names, nulls for blanks, ISO dates, values identical to the workbook
- Template headers, code lists and dropdowns are unchanged; number formats show the required decimals; the SITES pages I viewed are readable
- Counts in the message (14/4/1/17/9, 26 unvisited, 8 with structures) are correct

Inspector 2:

- Rebuilt the compilation independently from all four sources: 120 records give 45 sites, 102 SITE / 7 OUT / 8 NOTSPR / 3 HELD, the same as submitted
- Recomputed every converted position (GPX to UTM, NAD27 office constants, quarter-quarter centers from section polygons): all 120 SOURCE\_RECORDS rows agree within rounding
- Tested every record against the watershed boundary: the OUT records and the stated distances (386, 951, 382, 370, 654, 909, 836 m) are right
- Recomputed LAT/LON, section and quad for all 45 sites: all correct, including the neatline spring TK-039 listed on both quads; north-to-south numbering is correct
- Recalculated volumetric discharges (10 L and 1 gal containers, mean fill time) and 1981 gpm to L/s: all correct
- Recalculated GREEN\_M2 and ELEV\_M, including the two-patch Mahogany site and quad elevations converted from feet: all correct
- Checked the matching and status rules: Shearing Corral two visits, NOTF site TK-035, hand-read TK-006, pipeline leak F26-14/P022, Badger Hole adjoining quarter-quarter, the two Basque springs, TB-17/CR-13 duplicate, Magpie 125 m offset: all follow the standard
- Checked the remarks about neighbouring quarter-quarters (TK-016, TK-018, TK-022, TK-027, TK-030, TK-037) by geometry: true
- Compared the GeoJSON with the SITES sheet field by field: 45 points, same values, nulls for blanks, ISO dates, lon/lat order correct
- Compared the workbook with the template: columns, order, code lists and drop-down validations unchanged, only widths and print settings differ, as the message says
- Checked the message's counts (14/4/1/17/9, 26 unvisited, 8 unvisited with structures) against the workbook: correct
- Viewed the page images of the SITES sheet and the first SOURCE\_RECORDS page: readable, no cut-off text

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every source record is accounted for, coordinates and all coded fields follow the standard, and the few inherent position and match uncertainties are explained in the remarks and covering message. The committee can use it as it stands.
- **Muse Ember (Meta): nothing**. Audited against standard and sources; counts, coordinates, discharges, elevations and cross-file links reconcile, and uncertain matches and unvisited sites are flagged in remarks/message, so it can go to committee and database as is.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 45 springs inside the watershed, TK-001 (E 532515, N 4772857) to TK-045 (E 529692, N 4765193), numbered north to south. Follows from converting all positions to NAD83 UTM 11N (quads: E -78 m, N +201 m), matching, and testing against the boundary.
   - The work **agrees**
2. All 120 source records accounted for (22 field, 38 photo, 38 quad, 22 list): 102 SITE, 7 OUT (F26-10, P002, TB-01, P001, TB-18, RW-117, CR-20), 8 NOTSPR (pipeline leak F26-14 and P022, plus 4 reservoirs and 2 wells on the 1981 list), 3 HELD (P015, P021, P031).
   - The work **agrees**
3. STATUS counts: FLOW 14, DRY 4 (F26-21 unnamed, Shearing Corral, Sage Hen, Alkali), NOTF 1 (TB-10 / F26-07), PHOTO 17, UNVER 9. Shearing Corral is DRY because the September visit governs; the June flow (about 0.112 L/s) belongs in remarks.
   - The work **agrees**
4. LOC\_SOURCE counts: FIELD 17, PHOTO 17, MAP 9, PLSS 2 (Arregui near E 531325 N 4767064; Twin Pipe near E 534144 N 4767886, both 285 m). The not-found site keeps its quad position (E 527120, N 4767427). Pole Corral Seep (F26-20) was read by hand in NAD27, so it is MAP, 25 m, E 532382 N 4771971, elevation 1177 m.
   - The work **agrees**
5. Matches that need names or notes: Magpie Spring is one site although the quad symbol is about 130 m away (F26-16, P034, CR-14); Upper and Lower Basque are two sites about 180 m apart, RW-110 going to Lower; Mahogany is one site with two photo patches (P036 + P037 = 1,900 m2); TB-17 and CR-13 are one neatline spring; RW-143 Badger Hole matches Badger Spring from the adjoining quarter-quarter.
   - The work **agrees**
6. Discharge, L/s (volume over mean fill time; 1 gal = 3.785 L): Coffeepot 0.322, Lower Basque 0.538, Upper Basque 0.235, Juniper Trough 0.167, Chokecherry 0.381, F26-13 unnamed 0.093, Mahogany 0.263, Magpie 0.121, F26-17 unnamed 0.067. Estimates: Slickrock 0.010, Dobbin 0.030, Pole Corral 0.020. Rye Patch and Cattail Bench 0.000, method N. Total of latest visits about 2.25.
   - The work **agrees**
7. 1981 flows in L/s (gpm x 0.0631), for example Lower Basque 0.599, Chokecherry 0.442, Line Camp 0.379, Coffeepot 0.315, Shearing Corral 0.252; Rye Patch blank.
   - The work **agrees**
8. DEVELOPED counts: Y 16 (8 visited, 8 unvisited from the photo log, quad symbol or 1981 list), N 10, U 19. Chokecherry is N because the 2026 visit overrides the trough on the 1981 list.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
