# Build the terminal's storm drain GIS database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22105

> **O\*NET task:** Design or develop information databases that include geographic or topographic data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and load a GIS database of a marine terminal's storm drains from survey shots, field measurements and cleaning records, with a data dictionary to go with it. |
|:---|:---|
| Employer (invented) | Eastern Branch Marine Terminal, Norfolk, VA |
| To hand over | GeoPackage database and Excel data dictionary |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Judy,
>
> I'm off to the Berth 2 bulkhead survey starting tomorrow, so the storm drain database is yours. Sorry to hand it over mid-stream, but the field work is done and everything you need is in the folder. I just never got to the actual building part.
>
> What we need is a working database of the terminal's storm system, loaded with what Lawrence and Pamela picked up in September and with Gerald's cleaning log since 2024. Who wants what out of it is in my notes from the October 1 meeting. Start there.
>
> In the folder:
>
> - `storm_db_meeting_notes_2026-10-01.docx`
> - `EBMT_storm_pts_Sept2026.csv`, the survey points
> - `SD_field_log_Sept2026.xlsx`, structures, pipes, and the crew's codes and notes
> - `storm_cleaning_log_2024-2026.csv`, Gerald's log, all in old numbers
> - `EBMT_drainage_areas_2026-09-28.dxf`, Fatima's drainage areas
> - `SWPPP_Section3_outfalls.pdf`, the outfall table and cleaning intervals
>
> Two things to hand over:
>
> 1. `EBMT_Storm.gpkg`, designed, loaded and ready to open in QGIS
> 2. `EBMT_Storm_data_dictionary.xlsx`
>
> Put one extra tab in the dictionary for anything that wouldn't load or where you had to make a call. Gerald's crew writes things down their own way, so there will be a few. Short is fine.
>
> It goes to Alan, who'll put it on the server, and Jack would like it by Friday the 16th. Peggy will probably run her overdue list off it that same afternoon, so make sure that one's right.
>
> Thanks, I owe you a coffee.
>
> Cheyenne Johnson  
> Facilities Engineering, Eastern Branch Marine Terminal  
> cjohnson@ebmarineterminal.com  
> October 8, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EBMT\_drainage\_areas\_2026-09-28.dxf](inputs/EBMT_drainage_areas_2026-09-28.dxf) · CAD drawing (DXF), 60 KB
- [EBMT\_storm\_pts\_Sept2026.csv](inputs/EBMT_storm_pts_Sept2026.csv) · CSV table, 5 KB
- [SD\_field\_log\_Sept2026.xlsx](inputs/SD_field_log_Sept2026.xlsx) · Excel workbook, 132 KB
- [SWPPP\_Section3\_outfalls.pdf](inputs/SWPPP_Section3_outfalls.pdf) · PDF, 3 KB
- [storm\_cleaning\_log\_2024-2026.csv](inputs/storm_cleaning_log_2024-2026.csv) · CSV table, 8 KB
- [storm\_db\_meeting\_notes\_2026-10-01.docx](inputs/storm_db_meeting_notes_2026-10-01.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EBMT\_Storm.gpkg](output/EBMT_Storm.gpkg) · map data, 412 KB
- [EBMT\_Storm\_data\_dictionary.xlsx](output/EBMT_Storm_data_dictionary.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Cheyenne,
>
> The storm database and its data dictionary are done and ready for Alan. All 68 surveyed structures and outfalls, 63 pipes, 5 drainage areas and 180 cleaning log entries are in.
>
> I don't have QGIS on this machine. I tested the file with GDAL, the library QGIS uses to read it: every layer, list and pick list opens, and values not on a pick list are refused. Alan should open it once in QGIS before it goes on the server, mainly to check the map symbols and drop-downs.
>
> **Peggy's overdue list as of October 1: 14 structures.** I worked it out separately from the raw files and got the same 14.
>
> | Outfall | Overdue |
> |---|---|
> | OF-001 | CB-4, CB-7 |
> | OF-002 | CB-12, CB-16A |
> | OF-003 | CB-19, CB-22, CB-26, TD-2 |
> | OF-004 | CR-1, CB-27, CB-30, S4-11 (no old number or cleaning record) |
> | OF-005 | CB-37, S5-03 (no old number) |
>
> - **Running the list:** she opens `v_overdue_cleaning`. Each quarter she changes the date in `report_settings`.
> - **CB-15:** it counts under OF-003, because the dye test showed it drains there.
>
> **Pipes falling the wrong way: three.**
> - CB-11 to MH-5 is off by 0.46 ft.
> - CB-4 to MH-3 is off by 0.36 ft.
> - MH-14 to CR-1 is off by 0.32 ft. This one is on the OF-004 main.
>
> Seven other pipes have no slope, because S3-07 and S5-04 were never opened. Those two also have no inspection for this year, and the SWPPP requires one.
>
> **Questions for Gerald, ideally before Peggy runs her list**
> 1. Has anything been cleaned since August 12? That is the last entry in his log, and the list assumes nothing has.
> 2. Is the "basin by scale house, no number" S5-03? I assumed so and marked it. S5-03 is overdue either way.
> 3. Where is the "wheel wash sump"? I couldn't match it, so the entry is kept without a structure.
>
> CB-31 and CB-32 are in as removed, with their history but no map location. They never got crew tags, so their old numbers serve as their IDs. The other calls are on the dictionary's last tab, "Exceptions and calls", including two small questions for Lawrence and Pamela.
>
> Files are in output/:
> - EBMT_Storm.gpkg
> - EBMT_Storm_data_dictionary.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the overdue cleaning list, pipe levels and pipe positions from the source files, and they match. Doubtful records are clearly listed. The one known slip affects only future removals, not today's lists.
- **Nothing** (counts). The overdue list, pipe slopes, outfall tracing and cleaning history all match the source records when recalculated. The file opens properly, judgment calls are listed, and the one wording slip about removed structures affects nothing today.
- **Nothing**. I rebuilt the overdue list from the cleaning log and got the same 14 structures. Locations, pipes and saved lists match the field records, and open questions are flagged. The removed-structure wording affects no list today.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The dictionary says structures marked removed drop out of the outfall lists. They stay listed and counted until their connecting pipe is also marked removed, and nothing tells the user to do that. Today's lists are not affected. *(does not work)*

The verdict: The database is accurate and complete: structures, pipes, elevations, cleaning history and the 14-item overdue list all match the source files, and doubtful records are clearly flagged. One small flaw: structures marked removed later will stay on outfall lists unless their pipes are marked too.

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
| What it does best | The overdue-cleaning list is right, counts only true clean-outs, shows why crews could not clean, and reruns each quarter by changing one date. | The overdue cleaning list is right, updates from one date setting, and shows why each structure is late, including failed cleaning visits. | The overdue-cleaning list is right, updates from one date setting, and handles every trap in the field notes and cleaning log correctly. |
| What holds it back | Marking a structure removed does not drop it from outfall lists until its pipe is also marked, and the dictionary says otherwise. | Marking a structure removed does not drop it from the outfall lists until its pipe is also marked, and the dictionary does not say so. | The dictionary wrongly says marking a structure removed drops it from outfall lists; the connecting pipe must be marked removed too. |
| Why this grade | Everything each person asked for is in the file and works. It handles the traps correctly: a bad survey shot, feet-and-inches measurements, a rerouted pipe and unopened structures. The open questions are short and addressed to named people. | Everything each person asked for is in the file and works, the field log's traps were caught, and doubtful records are listed with who should settle them. Most professionals would miss something or build less. | Everything each person asked for is in the file and checks out against the field notes, including the critical overdue list. Doubtful records are flagged with who should answer. The one slip affects only future edits. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Checked against the survey, pipe and cleaning records, the database is right, including the 14 overdue structures. Every layer opens, and open questions are clearly flagged. The month-end slip and cover-count wording change nothing now.
- **Nothing** (counts). I rebuilt the overdue list and the pipe levels from the raw files and they match. Everything asked for is loaded, and open questions are flagged. The month-end date slip and the cover-count wording affect no current result.
- **Nothing**. Structures, pipes, elevations and cleaning history match the field records, and the October 1 overdue list of 14 is right. The two known faults are a rare one-day date quirk and a loosely worded description; neither changes anyone's actions.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The overdue list miscounts six-month due dates at month end. A unit pumped March 31 comes due October 1 instead of September 30, so an October 1 run would miss it. No current record triggers this, and today's list is right. *(does not work)*
2. The dictionary says the cover count is filled only where the crew wrote one. The file shows 1 for 56 ordinary grates and single lids where no number was written, so those are assumptions and should be described that way. *(fact or figure)*

The verdict: The database is complete and accurate: structures, pipes, elevations, drainage areas and the 14-item overdue list all match the source files, and doubtful records are clearly flagged. Only two small slips remain: a month-end due-date quirk and a mislabeled cover count.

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
| What it does best | The overdue list is right, traced to the correct outfalls through the pipes, and can be rerun each quarter by changing one date. | The overdue cleaning list is right, updates from one date setting, and traces each structure to its true outfall, including the misrouted CB-15. | The overdue cleaning list is right, reruns each quarter by changing one date, and catches every trap in the source records. |
| What holds it back | It was never opened in QGIS itself, and six-month due dates can slip a day at month end. | It was never opened in QGIS, so map symbols and drop-downs are untested, and six-month due dates can slip a day at month end. | It was never opened in QGIS, so map symbols and drop-downs are untested, and six-month due dates can slip a day at month end. |
| Why this grade | Everything each person asked for is built and loaded correctly. The field-data traps were caught, and doubtful records are flagged with clear questions. The remaining slips affect nothing today. Few working technicians would deliver a database this complete. | Everything each person asked for is in the file and works. The traps in the field records were caught, doubtful entries are openly flagged with questions, and the remaining slips affect nothing today. | Everything each person asked for is in the database and works. The critical overdue list is correct, odd records are handled sensibly and explained briefly, and the remaining slips affect nothing today. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 68 structure locations, shot elevations, bottoms, types, old numbers, wall materials, conditions and sediment depths from the CSV and field log: all match, including reshot 6002 for S2-09
- Recalculated both end inverts, size, material, length and slope for all 63 pipes, with the 9/17 feet-and-inches converted: all match; the only size difference is S3-05\_S3-04, which is documented
- Compared pipe line geometry end to end: every line runs upstream center to downstream center
- Pipes falling the wrong way: the same three, -0.46, -0.36 and -0.32 ft; seven pipes correctly have null slope
- Matched all 180 cleaning log rows against the CSV for date, work type, depth, crew, remarks and structure: no errors; the assumed and unmatched rows are flagged
- Worked out the overdue list as of October 1, 2026 by hand from the log and SWPPP intervals: the same 14 structures under the same outfalls
- On a copy, added a cleaning and moved the as-of date to 2027-01-01: the overdue list updated correctly
- On a copy, tried off-list work type and condition values: both refused; valid rows accepted
- Compared drainage polygons with the DXF: identical; every structure falls inside the drainage area of the outfall it traces to
- Converted SWPPP outfall latitude and longitude to EPSG:6595: all within 2 ft of the survey, as claimed
- Checked the dictionary against the file: every field is listed, row counts and pick lists match; the 91 respelled rows and 28 omitted points are correct
- Checked the file: integrity and foreign keys clean, the style XML parses; not opened in QGIS because it is not available here

Inspector 2:

- Overdue list: rebuilt separately from the raw log, field log and SWPPP intervals. Got the same 14 structures, under the same outfalls, as v\_overdue\_cleaning and the message.
- Structures: all 68 surveyed checked for location, rim, bottom, type, old number and condition/sediment. All match, including feet-and-inches S4 tags, reshot 6002 and null rim at S3-07.
- Pipes: all 63 checked for ends, direction, size, material, inverts, length and slope. They match the field log to rounding. Wrong-way pipes are the three stated (-0.46, -0.36, -0.32 ft); seven have no slope.
- Cleaning log: all 180 rows compared field by field with the CSV. All match; jetting sits on pipes, 91 respelled rows confirmed, and the only assumed match is flagged.
- Drainage areas: polygons are identical to the DXF, acres and impervious match the SWPPP, and every structure falls inside the area of its traced outfall. Outfall lat/long agree after conversion.
- GeoPackage: integrity check is ok, all layers and views open in GDAL 3.12 as EPSG:6595, and off-list values are refused. I could not test it in QGIS itself.
- Data dictionary: row counts, fields, types and pick lists compared with the file. No mismatches. The exceptions tab figures (28 skipped points, trench lengths, INSP visits) check out.
- Later quarters: changed the as-of date and added new log rows. The list updates correctly except for a month-end case on the 6-month units.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Network counts: 68 located structures (39 drop inlets, 17 manholes, 4 trench drains, 1 junction box, 1 oil/water separator, 1 water quality unit, 5 outfalls) plus 2 removed ones without geometry (CB-31, CB-32), so 70 structure records. 63 pipes, about 11,014 ft center to center, from pairing the OUT and IN rows of the Pipes tab (126 rows).
   - The work **agrees**
2. 7 connections are kept with their structure and not loaded as pipes: roof leaders at S1-08, S1-09, S3-14, S4-08, S4-09; the City line at S3-19; a plugged stub at S2-06.
   - The work **agrees**
3. Structures upstream of each outfall, by tracing pipes: OF-001 11, OF-002 13, OF-003 20, OF-004 11, OF-005 8 (63 total, outfalls not counted). S2-11 drains to OF-003 through S3-09 despite its S2 tag.
   - The work **agrees**
4. Elevations are rim point elevation minus measure-down, with S4 tags converted from feet and inches; outfall inverts are the shot elevations. Pipes falling the wrong way: S1-07\_S1-06 (5.03 to 5.39, about -0.22%), S2-05\_S2-04 (4.39 to 4.85, about -0.29%), S4-04\_S4-01 (-1.36 to -1.04, about -0.13%).
   - The work **agrees**
5. Slope is null on 7 pipes because S3-07 and S5-04 were never opened: S3-07\_S3-04, S3-08\_S3-07, S3-10\_S3-07, S3-13\_S3-07, S5-04\_S5-02, S5-05\_S5-04, S5-06\_S5-04. Size and material come from the opened end. S3-07's elevation is pavement, not a rim. S2-09 uses reshot point 6002, not the float.
   - The work **agrees**
6. Overdue for cleaning as of October 1, 2026, 14 of 45 structures with an interval: OF-001: S1-07, S1-10. OF-002: S2-06, S2-13. OF-003: S3-03, S3-09, S3-12, S3-18. OF-004: S4-01, S4-05, S4-09, S4-11. OF-005: S5-03, S5-07. Only VAC counts; S4-01 is on a 6-month interval (last 2/11/2026); S4-11 and S5-03 have no record.
   - The work **agrees**
7. Cleaning log, 180 rows: 163 match current structures by old number, 5 go to removed CB-31/CB-32, 10 JET rows go to pipes, 2 cannot be matched with certainty (basin by scale house, wheel wash sump) and go on the exceptions tab.
   - The work **differs, and the work is right**: Scale house basin is tied to S5-03, marked assumed, listed as an exception and queried; a sound, disclosed call.
8. Drainage areas from the DXF polygons: 15.0, 15.2, 21.0, 14.8 and 10.9 acres for outfalls 001 to 005 (76.9 total), matching SWPPP Table 3-1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
