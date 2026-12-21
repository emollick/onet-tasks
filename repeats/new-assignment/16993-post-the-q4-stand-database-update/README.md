# Post the Q4 stand database update

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16993 of [Remote Sensing Technicians](../../../jobs/19-science/19-4099.03-remote-sensing-technicians/README.md)

> **O\*NET task:** Develop or maintain geospatial information databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/19-science/19-4099.03-remote-sensing-technicians/16993-everyday-post-may-flights-to-the-holdings-database/README.md).

| What was asked | Update a timber company's stand map database with a quarter's harvests, thinnings and plantings, and prepare the acreage tie-out workbook for accounting. |
|:---|:---|
| Employer (invented) | Loosahatchie Land & Timber Company, Memphis, TN |
| To hand over | GeoPackage stand database and Excel tie-out workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 10, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **#stand-database** | Monday, January 12, 2026
>
> **Judith Sorensen** 8:41 AM  
> Arjun, the Q4 activity log closed Friday. I need the stand database posted through 12/31.
>
> **Judith Sorensen** 8:43 AM  
> Start from `LLT_Stands_2025Q3.gpkg`. Post every completed job in `Q4_2025_activity_log.xlsx` to the standard (v3.2, PDF is in the folder): lines, attributes, acres, history, activities, edit log. Harvest and thinning lines are in `Q4_2025_harvest_blocks.kml`.
>
> **Hector Mendez** 8:50 AM  
> No line for LT-25-37 on Coldwater. Drone was down and the crew pulled out before they finished. The 60 ac in the log is the contract number, don't map to it.
>
> **Judith Sorensen** 8:52 AM  
> Take that one off Sentinel-2. Sept 19 and Dec 18 clips are in `S2_Coldwater_clips.zip`. Both are clear.
>
> **Donald Garza** 8:57 AM  
> SP-014 planting didn't finish until last week. That's a Q1 job.
>
> **Tammy Boyd** 9:04 AM  
> I need the tie-out with it. I book Q4 depletion Friday morning off your GIS acres, by stand, with what the stand was before we cut it.
>
> **Judith Sorensen** 9:06 AM  
> So two files, to me and Tammy by end of day Thursday:
>
> 1. `LLT_Stands_2025Q4.gpkg`, the full database, same tables and fields as Q3
> 2. `LLT_TieOut_2025Q4.xlsx`, laid out per section 8
>
> Cruise crews load the gpkg Friday too, so it has to be the finished release. Use APIERCE in edit_by as usual. Thanks.
>
> ---
> *Files in folder:* LLT_Stands_2025Q3.gpkg, LLT_Stand_Database_Standard_v3.2.pdf, Q4_2025_activity_log.xlsx, Q4_2025_harvest_blocks.kml, S2_Coldwater_clips.zip

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LLT\_Stand\_Database\_Standard\_v3.2.pdf](inputs/LLT_Stand_Database_Standard_v3.2.pdf) · PDF, 9 KB
- [LLT\_Stands\_2025Q3.gpkg](inputs/LLT_Stands_2025Q3.gpkg) · map data, 240 KB
- [Q4\_2025\_activity\_log.xlsx](inputs/Q4_2025_activity_log.xlsx) · Excel workbook, 8 KB
- [Q4\_2025\_harvest\_blocks.kml](inputs/Q4_2025_harvest_blocks.kml) · map data, 30 KB
- [S2\_Coldwater\_clips.zip](inputs/S2_Coldwater_clips.zip) · ZIP archive, 830 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LLT\_Stands\_2025Q4.gpkg](output/LLT_Stands_2025Q4.gpkg) · map data, 276 KB
- [LLT\_TieOut\_2025Q4.xlsx](output/LLT_TieOut_2025Q4.xlsx) · Excel workbook, 12 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Judith, Tammy, the Q4 database and the tie-out are done. All 19 completed jobs are posted through 12/31, and tract totals did not move from Q3. Stands have no gaps or overlaps and still match the tract lines.
>
> **Tammy: harvest acres**
> - Book from the Acres GIS column on the Harvest sheet. Stand before, type and origin year are on each row.
>
> | Activity | Acres GIS | Acres reported |
> |---|---|---|
> | Final harvest | 391.1 | 406.0 |
> | First thinning | 153.3 | 154.0 |
> | Salvage | 3.1 | 3.0 |
>
> - **LT-25-37, Coldwater:** this is the only row off by more than 5%. The cut measures 48.4 ac off the 12/18 Sentinel-2 scene, against the 60 ac contract number. I kept the 60 as reported acres and noted what it is.
> - **CW-009:** 69.4 ac were cut. The 2.8 ac wet pocket is still standing, but it is under 5 ac, so it stays in the stand with a remark. The Acres sheet therefore shows all 72.2 ac as cutover; don't deplete from that figure.
>
> **Judith and cruise crews: new stand numbers**
>
> | Old stand | Now |
> |---|---|
> | SP-005 | SP-005 (not thinned, 40.9 ac), SP-025 (thinned, 60.6 ac) |
> | SP-022 | SP-022 (uncut, 26.8 ac), SP-026 (cut, 62.9 ac) |
> | WO-008 | WO-008 (uncut W end, 29.7 ac), WO-022 (cut, 36.8 ac), WO-023 (uncut E end, 24.1 ac) |
> | TB-009 | TB-009 (uncut, 43.0 ac), TB-024 (cut, 39.9 ac) |
> | CW-001 | CW-001 (uncut, 51.3 ac), CW-019 (cut, 48.4 ac) |
> | TB-021 and TB-022 | TB-025 (planted as one block, 126.1 ac) |
>
> - CW-012 is now typed PH, per Hector's cruise.
> - The WO-009 beetle spot is a remark only.
>
> **Judgment calls**
> - SP-014 planting is not posted. It stays site-prepped until Q1, per Donald.
> - I used 2026-01-12 as the edit date on everything. If you want the release date instead, it needs changing in `stands` and `edit_log`.
> - Where new lines meet existing ones, I added a matching vertex to five neighbors: CW-004, SP-014, SP-021, TB-014 and WO-011. Their lines and acres did not change, so I did not log them as edits.
>
> Files are in output/:
> - LLT_Stands_2025Q4.gpkg
> - LLT_TieOut_2025Q4.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every completed job is posted correctly, the unfinished planting is held back, the satellite-drawn cut line matches the imagery, and tract acres balance. Accounting and field crews can use both files as delivered.
- **Nothing** (counts). Every finished job is posted to the company's rules, the map has no gaps or overlaps, the satellite-drawn line follows the visible cut edge, and the acre totals balance. Accounting and field crews can use both files now.
- **Nothing**. Every completed job is posted to the company's rules, the unfinished planting is left out, stand maps have no gaps or overlaps, and the satellite-drawn harvest acreage matches the imagery. Accounting and field crews can use both files.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The database and tie-out workbook are ready to use: every completed job is posted to the company standard, stand lines fit without gaps or overlaps, and acres balance. The satellite-mapped cut follows the visible edge. No errors were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | Every completed job is posted to the standard, with no gaps or overlaps between stands, and the satellite-drawn Coldwater cut line follows the visible edge. | Every completed job is posted to the standard, with clean stand lines, correct new numbers, full history and tract acres that balance exactly. | Every completed job is posted to the written standard, with clean shared boundaries, correct numbering and history, and acres that tie out exactly. |
| What holds it back | Small judgment calls, such as the uncut wet pocket kept inside a cut stand, are explained only in brief row notes. | Notes are sparse: no cover message explains the satellite line, the job held to next quarter or the stands left with uncut pockets. | The over-5% flags are formulas saved without calculated values, so some viewers may show that column blank until the file is recalculated. |
| Why this grade | Maps, acres, history and logs agree with each other and follow the company rules, including the tricky splits, merge and unfinished job. Accounting and field crews can use both files as they are; most professionals would slip somewhere. | The database and workbook can be used Friday as they stand. Maps have no gaps or overlaps, the satellite-drawn cut line follows the visible edge, and the numbering, merging and small-patch rules that usually trip people were followed. | My checks found no gaps, overlaps or wrong acres. The satellite-drawn cut line follows the visible edge, the unfinished planting was held back, and accounting gets before-and-after stand details. Most professionals would slip on at least one rule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Field-by-field diff of all tables, Q3 against Q4: only stands named in completed Q4 jobs changed attributes. SP-014 planting was correctly left for Q1, and the tracts and lookup tables are unchanged.
- gis\_acres recomputed for all 88 stands at 4,046.8564 sq m per acre: all match to 0.1. All are valid single polygons of 5 acres or more, except non-forest stands, which are over 1 acre.
- Topology by tract: no gaps, overlaps or tract line movement. The few unshared vertices were already in the Q3 file.
- KML blocks projected to UTM 16N and compared with the posted lines: new interior lines follow the field lines within about 1 m, and the rest snaps to existing lines. SP-005, SP-022, WO-008 and TB-009 are split correctly.
- LT-25-37 line checked against my own Sentinel-2 change map from dNDVI, dNBR and December NDVI: I get 48.3 to 48.8 ac cut against 48.4 posted. The line is within a pixel and smoothed.
- Stand numbering: new numbers follow completion order, the sold SP-024 is not reused, and the largest uncut piece keeps WO-008. The merge to TB-025 has site index 66, with line source and date from the larger stand.
- Section 6 attributes checked for CC, TH1, SLV, SPC, PL, BRN and CRZ, including origin year 2026 for December plantings and CW-012 retyped to PH: all correct.
- stands\_hist: 13 new rows, with polygons and attributes identical to Q3 and correct reasons and replaced\_by values.
- activities: 20 new rows match the log on dates, acres, contractors and source codes. The 99 ac on LT-25-36 is correctly shared as 58.3 and 40.7.
- edit\_log: one row per stand number per job, with correct actions and parents.
- Acres sheet re-summed from both geopackages: every status row, tract total and the 5,707.6 ac company total agree, and no tract moved.
- Harvest sheet: before-job type and origin, GIS acres, differences, percentages, activity totals and the single flag over 5% (LT-25-37) are all correct. CW-009 is net of the 2.8 ac wet pocket.
- GeoPackage integrity: the SQLite check passes, the schema, SRS and geometry headers match Q3, and the extents are correct. Workbook page images are readable.

Inspector 2:

- Compared every table, Q3 against Q4: 20 job/stand postings match the activity log on code, date, acres, contractor, forester and source. SP-014 planting correctly left out as a Q1 job.
- Attributes by section 6 (CC, TH1, SPC, PL, CRZ, BRN and salvage under 5 ac): all set or left unchanged as the standard requires. December plantings carry origin\_yr 2026.
- Projected the KML to UTM 16N and compared lines: the new lines for SP-025, SP-026, WO-022/023 and TB-024 follow the field lines. Lines within 15 m stay on existing stand lines, and ends are carried to the existing line.
- Sentinel-2 check of LT-25-37: my own dNDVI, dNBR and red-band change give 48.2 to 48.8 ac cut against 48.4 posted. The line follows the cut edge within a pixel and is smoothed.
- Topology: no gaps or overlaps in any tract, all stands are valid single polygons, and tract lines did not move. Unshared vertices are the same ones already in Q3.
- gis\_acres recomputed from every polygon: all agree to 0.1 ac.
- Stand numbers: next in tract including history, in completion order. The largest uncut piece of WO-008 keeps its number. TB-021 and TB-022 merge to TB-025 with site\_idx 66 (66.19 weighted).
- stands\_hist: 13 new rows, polygons identical to Q3, with correct reasons and replaced\_by.
- edit\_log: one row per stand touched per job, with parents filled in. Edited stands carry APIERCE and 2026-01-12.
- Wet pocket in CW-009 is 2.77 ac and the SPB spot in WO-009 is 3.09 ac. Both are under 5 ac and handled as remarks, with net acres of 69.4 and 3.1.
- Acres sheet: every tract/status sum rebuilt from both gpkg files matches, and each tract and the company total (5,707.6 ac) change by 0.0.
- Harvest sheet: all 10 rows match the activities table and the Q3 stand records. The LT-25-36 split (58.3/40.7), the totals and the over-5% flag (only LT-25-37, 24.0%) are right.
- GeoPackage integrity, schema, extents, SRS and sequences checked: sound, with the same tables and fields as Q3.
- Viewed both tie-out page images: legible, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The Q4 stands table has 88 stands, up from 83. New numbers: SP-025 (thinned part of SP-005), SP-026 (cut part of SP-022), WO-022 (cut strip of WO-008), WO-023 (smaller, east uncut piece of WO-008), TB-024 (cut part of TB-009), TB-025 (merge of TB-021 and TB-022), CW-019 (cut part of CW-001). SP starts at 025 because SP-024 is already used in stands\_hist. Order follows completion dates.
   - The work **agrees**
2. Split acres after snapping to stand lines (about +/-0.3 ac): SP-005 101.5 = 40.9 left + SP-025 60.6; SP-022 89.7 = 26.8 left + SP-026 62.9; WO-008 90.6 = 29.7 left + WO-022 36.8 + WO-023 24.1; TB-009 82.9 = 43.0 left + TB-024 39.9.
   - The work **agrees**
3. LT-25-37 read from the Sentinel-2 pair: the north part of CW-001 was cut, about 48.5 ac (one pixel along the line gives roughly 46.5 to 50.5), leaving about 51 ac. CW-019 + CW-001 = 99.7. The reported 60 ac is over by about 24%, the only harvest row past the 5% mark. bnd\_src S2, bnd\_date 2025-12-18.
   - The work **agrees**
4. No split for two jobs: SPB-25-02 is 3.1 ac inside WO-009 (under 5.0 ac, so activity row and remark only, last\_act unchanged), and CW-009 under LT-25-38 stays one stand of 72.2 ac, CO/CUT, with about 2.8 ac uncut noted in remarks and acres\_gis about 69.4. SP-019 (76.5) and TB-008 (57.2) are whole-stand cuts with no line change.
   - The work **agrees**
5. Planting: TB-025 is 126.1 ac, LP, REG, origin 2026, 605 tpa, site\_idx 66 (acre-weighted from 64 on 57.0 ac and 68 on 69.1 ac), bnd\_src NAIP 2021-09-03 from TB-022. WO-021 (605 tpa) and CW-013 (580 tpa) also go to LP, REG, origin 2026. SP-014 stays CO/SPR because planting was not complete by 12/31.
   - The work **agrees**
6. Company acres by status, Q3 to Q4: CUT 209.1 to about 454.5, EST 3231.2 to 3077.9, NON 17.5 unchanged, REG 111.8 to 390.2, SPR 278.9 to 149.2, THN 1859.1 to about 1618.3. Total 5,707.6 both quarters; tract totals unchanged at SP 1683.2, WO 1386.3, TB 1361.0, CW 1277.1 (sums of gis\_acres).
   - The work **agrees**
7. Harvest sheet totals: CC about 391.3 ac mapped (76.5 + 62.9 + 36.8 + 57.2 + 39.9 + 69.4 + 48.6), TH1 153.3 (SP-025 60.6 + TB-011 92.7), SLV 3.1. LT-25-36's 99 reported acres are shared about 58.3 to TB-008 and 40.7 to TB-024.
   - The work **agrees**
8. Row counts: 13 new stands\_hist rows (SPLIT: SP-005, SP-022, WO-008, TB-009, CW-001; TYPE: SP-019, WO-021, TB-008, CW-009, CW-012, CW-013; MERGE: TB-021, TB-022), 30 in all. 20 new activities rows, 150 in all. 28 new edit\_log rows. CW-012 becomes PH from the cruise; SP-017 goes to SPR with no history row.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
