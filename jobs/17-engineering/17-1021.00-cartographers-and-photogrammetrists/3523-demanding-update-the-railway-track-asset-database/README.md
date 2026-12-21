# Update the railway track asset database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Cartographers and Photogrammetrists](../README.md) › demanding assignment for O\*NET task 3523

> **O\*NET task:** Build and update digital databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a short railway's track database up to date after a summer of realignment, rail, tie and switch work, with a change list and short note. |
|:---|:---|
| Employer (invented) | Burnham & Calumet Terminal Railway, Chicago, IL |
| To hand over | Updated GeoPackage database, Excel change list and a note of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 34) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-067**  
> **Burnham & Calumet Terminal Railway, Chicago**  
> **Opened:** Monday, September 14, 2026  
> **From:** Sandra Allen, Roadmaster  
> **For:** Track database  
> **Need by:** Friday, September 18, end of day
>
> **Subject: Get the summer's work into the track database**
>
> Hey,
>
> Nobody has touched the track database since May 29 and we had a busy summer. The big one is the main track realignment around 122nd and 124th, which went into service July 26. There was also a fair amount of rail, ties and switch work, plus whatever Bradley and Kathleen shot with the tablets along the way. It's all in the folder: the May file, Noah's standard, Bradley's log and dailies, the surveyor's stuff, the tablet export and a few emails.
>
> Please bring the database up to date through September 11. Put in what's new, close out what's gone, and close the defects the work took care of. Leave the rest open. Lori loads it Monday the 21st before first shift, and after that the foremen key slow orders straight off it, so it has to be right on the ground.
>
> What I need back:
>
> 1. **The updated database**, named `bnct_trackdb_2026-09-21.gpkg`. Same setup as the May one.
> 2. **A change list in Excel.** One line for each record you added, changed or closed, with what it was, what it is now, and where you got it. Bradley is going to check it against his own notes and he doesn't have GIS, so make it something he can follow.
> 3. **A note to me, two pages tops**, Word or PDF. I'd like:
>    - Betty's track miles for the annual report
>    - every defect still open, and where it is now
>    - how a foreman should call out a location between MP 3 and MP 4 these days. They've been asking
>    - anything you had to make a call on, or that one of us needs to go look at
>
> I'm out on the line most of the week, so use your judgment and just tell me what you did.
>
> Thanks!  
> Sandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-18\_crossing\_numbers\_and\_mileage.eml](inputs/2026-08-18_crossing_numbers_and_mileage.eml) · email, 1 KB
- [2026-09-03\_track\_app\_and\_database.eml](inputs/2026-09-03_track_app_and_database.eml) · email, 1 KB
- [2026-09-08\_culverts.eml](inputs/2026-09-08_culverts.eml) · email, 1 KB
- [2026\_daily\_reports\_Jun-Aug.pdf](inputs/2026_daily_reports_Jun-Aug.pdf) · PDF, 13 KB
- [2026\_track\_work\_log.xlsx](inputs/2026_track_work_log.xlsx) · Excel workbook, 11 KB
- [GCSM\_26-118\_asbuilt\_points.csv](inputs/GCSM_26-118_asbuilt_points.csv) · CSV table, 7 KB
- [GCSM\_26-118\_record\_alignment.dxf](inputs/GCSM_26-118_record_alignment.dxf) · CAD drawing (DXF), 83 KB
- [GCSM\_26-118\_record\_drawing.pdf](inputs/GCSM_26-118_record_drawing.pdf) · PDF, 53 KB
- [Track\_Database\_Standard\_v3.2.docx](inputs/Track_Database_Standard_v3.2.docx) · Word document, 40 KB
- [bnct\_trackdb\_2026-05-29.gpkg](inputs/bnct_trackdb_2026-05-29.gpkg) · map data, 188 KB
- [tablet\_export\_20260601-20260911.csv](inputs/tablet_export_20260601-20260911.csv) · CSV table, 6 KB
- [tablet\_setup\_notes.txt](inputs/tablet_setup_notes.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bnct\_trackdb\_2026-09-21.gpkg](output/bnct_trackdb_2026-09-21.gpkg) · map data, 268 KB
- [WO\_26-067\_change\_list.xlsx](output/WO_26-067_change_list.xlsx) · Excel workbook, 142 KB
- [WO\_26-067\_note.docx](output/WO_26-067_note.docx) · Word document, 148 KB

WO\_26-067\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO_26-067_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO_26-067_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sandra,
>
> The track database is updated through September 11. The change list for Bradley and your two-page note are done too.
>
> **Before Monday's load**
> - Lori needs to open the file in QGIS, as Noah's standard calls for. I don't have QGIS here. The file passed the integrity check and my checks against the rest of the standard.
> - The editor initials in the new edit log lines are blank, for whoever signs for this. I dated those lines September 18.
>
> **The short answers**
> - **Betty's track miles:** 7.81 Class 1, 5.78 Class 2, 13.59 total. The same method on the May file gives last year's numbers.
> - **Open defects:** 39. The work closed 22 of the 42 that were open in May. I added 25 from the tablets, and 6 of those were already fixed by later work. The note lists where each open one is now.
> - **MP 3 to MP 4:** Call it as MP 3 plus feet, with the counter zeroed at the MP 3 sign. The signs are 5,517 ft apart now, so foremen should key the measure from the table in the change list, not feet divided by 5,280. The old main still in use is the Grain Lead (L4), called in feet going north from the lead switch.
>
> **Worth knowing**
> - The surveyor's file and the tablets were each about 4 ft off our map, for different reasons. I corrected both and checked them against our monuments. The tablets will stay off until Kathleen changes their output setting.
> - The new south siding switch is 62 ft north of where the drawing shows it. Bradley's daily and the surveyor's own shot agree, so I used that.
> - C6 is not all clear, whatever the log says. Two low-rail defects and one gage defect are still open there.
> - The grouted 24-inch pipe (ST-007) is kept on record, but it won't show on the tablets. Check the database before anyone digs there.
>
> **Your call**
> - Should the low bridge approach at MP 4.93 be a defect? Bradley's June 3 photo note says "watch." I did not open one.
> - Is "124th St Siding" (S8) all right for the new siding? Nobody had given it a name, so I picked that.
>
> The note also lists what needs a field look. The loose joints on the new main and the shelly rail past MP 4 come first.
>
> Files are in output/:
> - bnct_trackdb_2026-09-21.gpkg
> - WO_26-067_change_list.xlsx
> - WO_26-067_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The database, mileage, defect list and change list hold up against the field records. Only a required sign-off and a required opening check remain. The joint missing from the curve C6 comment is in the note's full defect table.
  - Decide who signs for the update and fill their initials into the blank editor column on all 197 new edit log lines, as the railway's standard requires. (5 minutes)
  - Open the database in QGIS, the mapping program, and look it over before Monday's load; the standard requires this and it has not been done. (10 minutes)
- **15 minutes** (counts). The track positions, open defects, mileage and footage advice all agree with the source records. Only two short sign-off steps remain, both openly stated. The loose joint missing from one paragraph is in the note's full defect table.
  - Fill in the initials of whoever is responsible on the 197 new lines of the database's edit log, which the railway's standard requires and which are blank. (5 minutes)
  - Open the database in the QGIS mapping program and glance over the new tracks, a check the standard requires before issue and which was not done. (10 minutes)
- **15 minutes**. The database, track miles, defect list and location guidance hold up against the source records. Only two short formalities in the railway's own standard remain before Monday's load, and the note openly flags both.
  - Fill in the initials of whoever takes responsibility on the 197 new edit log lines, which the railway's standard requires and which were left blank. (5 minutes)
  - Open the database in the mapping program QGIS and look it over before loading, a check the standard requires and the preparer could not do. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note and message say three defects are still open in curve C6. There are four: they leave out D-0435, a joint on the newly laid rail whose bolts need retightening. The full defect table does list it. *(missing)*

Slips that would do no harm:

1. The editor column is blank on all 197 new lines of the database's edit log, though the railway's standard requires it. The note and message both say so and leave it for whoever signs. *(missing)*

The verdict: The database, track miles, 39 open defects and new milepost guidance are all correct and well explained. The summary of curve C6 leaves out one open loose-bolt defect on the new rail, and the edit log still needs editor initials.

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
| What it does best | It caught the traps that would put records in the wrong place: survey foot, satellite datum shift, moved siding switch and stretched MP 3 mileage. | It caught the hidden position errors in the survey and tablet data, corrected both against the railway's own monuments, and placed every defect correctly. | It catches the hidden traps: two coordinate offsets, the moved siding switch, swapped rails and the short rail job, and records them correctly in the database. |
| What holds it back | The note and message name three open defects in curve C6 when there are four, leaving out loose joint D-0435, though the table lists it. | The note names three open defects in curve C6 when there are four, leaving out a loose joint on the new rail. | The note and message say three defects remain in curve C6 when there are four, omitting loose joint D-0435, which only the table shows. |
| Why this grade | The database, change list and note all do what was asked, and hidden position errors were found and fixed. One defect is missing from a summary sentence but is in the full table. Most professionals would miss more. | The database can be loaded and trusted, and traps most people would miss were caught and explained plainly. The C6 miscount is in the summary only; the full table and database list that defect. Blank editor initials are disclosed. | The database, change list and note are all usable, and the mileage matches last year's method. Most professionals would miss at least one trap handled here. The miscounted curve defect is still correct in the database and table. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- GeoPackage setup: integrity\_check returned ok. Schema, column types, CRS and code\_list match the May file, no rows were deleted, and IDs follow on from the highest used.
- Track miles: I re-measured live in-service track along the geometry and got Class 1 7.8105, Class 2 5.7789, total 13.589. The note's 7.81 / 5.78 / 13.59 is right, and the same method on the May file gives 7.88 / 5.74 / 13.62.
- Survey units: the point file only fits the BM-3, BM-4 and BM-5 monuments when read as international feet. After conversion the new main, Grain Lead and siding lines pass within 0.1 ft of the key survey shots.
- Tablet shots: the 9 check shots average 3.13 ft E and 2.93 ft S correction. I re-placed all the defect and culvert shots and confirmed the track, measure and rail side of all 25 added defects.
- Defect closures: I checked each of the 22 old and 6 new closures against the footages in the log and dailies, using true post spacing and the new-main counter. All are right, and 39 open is right.
- C2 transposition, MP 1 short relay (+2,430 to +3,300), C6 high rail, MP 3 + 4,950 relay, Y3 relay rail source and tie limits: all recalculated and all agree.
- Live rail, tie and class rows run end to end with no gaps or overlaps. Every live asset and open defect sits on a live track at its stated measure.
- Realignment: tie-in measures 3.1420 and 3.8680, the as-built siding S switch (62 ft north of plan), crossings, pipes, curves, L4 direction and the left/right swap all check.
- Edit log against change list: the same set of records appears in both, 185 lines, with the Work / Split only / Moved to L4 counts as stated.
- Note: all 39 open-defect rows (feet, measure, rail, type) match the database. The sketch figures and the MP 3 to MP 4 conversion table are right, and the note is two pages.

Inspector 2:

- Survey file units: the CSV/DXF monuments miss ours by about 4.4 ft; scaling by 0.999998 (international to US survey feet) brings BM-3/4/5 within 0.03 ft. The conversion was done and is right.
- Tablet shots: the 9 check shots give a mean offset of about 3.1 ft E and 2.9 ft S. I recomputed track, measure and rail side for every defect shot, and all 25 new defects match the database.
- Realignment: the new M1 runs 4,061.57 ft between tie-ins, held at 3.1420 and 3.8680. MP 3 to MP 4 is 5,517 ft (was 5,312), and measures outside the tie-ins are unchanged. All correct.
- Surveyor's centerline, lead and siding shots fall within 0.12 ft of the new lines. The south siding switch is at point 217, 62 ft north of plan.
- Track miles recomputed from the geometry: 7.81 Class 1, 5.78 Class 2, 13.59 total. The May file gives 7.88 and 5.74 the same way.
- Rail and tie work footages converted to measures (C6, C2 transpose, MP 1 short relay, MP 6, Y3, and WO 26-063/064 on the new counter). All segment limits, brands and relay conditions are correct.
- Defects: 42 open in May, 22 of those closed, 25 added with 6 of them closed, 39 left open. Each closure and each defect left open was checked against the work limits and rail side, and all are right.
- Grain Lead (L4): direction, left/right swap, switch facing, TO-008, XR-009, ST-008, CU-04 and the carried-over defects are all correct.
- Every live rail, tie and class run meets end to end with no holes or overlaps. Every live asset and open defect sits on its line at its measure.
- Schema is identical to May, the integrity check returns ok, and code\_list is unchanged.
- Edit log against the actual record differences: all 185 changed records are logged with matching old and new values. The editor field is blank on all 197 new lines.
- Change list: 185 lines match the 185 changed records, and the counts by action and by Check are right. The foot callouts and the MP 3 to 4 table recompute correctly.
- Note: two pages, all four requested items present, sketch readable, and the open defect table matches the database.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO OPEN THE DATABASE. The .gpkg is an SQLite file. Open it in QGIS or DB Browser for SQLite. Live records have valid\_to empty; open defects have closed\_date empty. New record numbers may be in any order; match new defects by src\_ref (tablet observation number) or by place, not by D- number. Measures are right within 0.001 unless a criterion says otherwise.
   - The work **agrees**
2. KEY GEOMETRY. Tie-ins at ms 3.142 (MP 3 + 754 ft) and 3.868 (old MP 3 + 4,611 ft). Old main between them 3,856.5 ft, new main 4,061.6 ft, 205.1 ft longer. New-main measure = 3.142 + (feet from north tie-in / 4,061.6) x 0.726. MP 3 to MP 4 by counter is now 5,517 ft; the south tie-in is at MP 3 + 4,816 ft. South of it, measure = 3.868 + (counter feet - 4,816) / 5,312. New M1 length 39,385 ft (was 39,180). Either the DXF line scaled to US survey feet or the scaled field points is acceptable.
   - The work **agrees**
3. LEAD L4. ms = (3.868 - old ms) x 5,312 / 5,280. Bumper at old 3.430 gives 0.4407. Rail: L = 1992 BSC 0 to 0.2696, then 1984 CFI to the end. R = 1978 CFI 0 to 0.3501, then 1994 BSC to the end. Ties 2014. Class 1. Curve CU-04 moves to L4 at 0.2923 to 0.3491. Old main from 3.142 to 3.430 is removed.
   - The work **agrees**
4. OTHER NEW OR CHANGED RECORDS. New siding S8 (S7 was used before), 749 ft, 115RE relay rail 1996 BSC, ties 2026, Class 1. New main rail 115RE 2026 SDI, ties 2026. Four new 6-degree curves: 3.1420 to 3.2165, 3.3255 to 3.4090, 3.6104 to 3.6938, 3.7935 to 3.8680. Four new switches: three on the realignment, plus a No. 10 at 1.0200 replacing TO-003 (which is closed). TO-005 and TO-007 removed. TO-009 gets frog\_yr 2026 and TO-001 a low-profile stand (HTR), both in place. TO-013 clamped: OS, or left IS with a remark, both fine; S6 stays in service. New crossings: 122nd DOT 941207K with gates, 124th DOT 941208S with flashers. XR-008 (326425N) closed. XR-003 to concrete, 48 ft. XR-010 to rubber, 36 ft. ST-007 is AB, not deleted. S4 is removed (July 26 or 29 both fine). ST-001, ST-006 and ST-009 move to 0.2352, 2.7118 and 4.1435, pos\_q B. ST-014 is unchanged.<br>Rail: S2 switch site 2.3085 to 2.3267 both rails 115RE 1988 BSC, cond S. Mile 6 L 6.1968 to 6.3255 new 2025 SDI. Ties renewed: 2.7783 to 3.1130, 4.0947 to 4.7388, 3.9027 to 4.0663, L2 0 to 0.3598, Y1 0.0568 to 0.2841.
   - The work **agrees**
5. MILES. In-service feet: M1 39,385; L1 3,905; L2 4,712; L4 2,327; S1 1,377; S3 1,258; S5 1,377; S6 1,768; S8 749; Y1 to Y5 3,699, 3,339, 2,979, 2,619 and 2,259. Total 71,753 ft = 13.59 miles. Class 2 is M1 from 0.65 to 6.40 = 30,513 ft = 5.78 miles. Class 1 is the rest, 7.81. Last year's 7.88, 5.74 and 13.62 can be reproduced from the May file.
   - The work **agrees**
6. OPEN DEFECTS, 39 (ID or tablet number, track, measure, side, type).<br>Already on the books (20): D-0358 M1 1.8850 L RH; D-0360 M1 6.9100 R RJ; D-0364 M1 2.8700 L RJ; D-0366 M1 0.7700 L RH; D-0375 M1 2.3600 B TI; D-0378 M1 1.9120 R RJ; D-0379 M1 1.4100 R RH; D-0388 L4 0.0584 B GG; D-0389 L2 0.5200 R RJ; D-0398 M1 3.9500 L RH; D-0400 Y3 0.1500 L RJ; D-0402 M1 4.6000 B XL; D-0403 M1 5.1600 B GG; D-0405 L4 0.3954 L RH; D-0406 L4 0.2093 R RJ; D-0408 M1 4.0120 R RH; D-0416 S2 0.1100 R RJ; D-0421 M1 5.1870 R RH; D-0422 Y4 0.2000 B GG; D-0423 L4 0.1238 B TI.<br>New from the tablets (19): T2603 M1 5.1500 R RH; T2606 L4 0.2696 R RJ; T2609 M1 1.9250 L RJ; T2612 L1 0.2310 R RJ; T2614 Y2 0.0796 L RH; T2618 Y3 0.1724 R RJ; T2620 M1 1.4300 R RH; T2621 M1 5.1000 L RJ; T2625 L2 0.4451 B TI; T2633 M1 6.2800 L RJ; T2635 M1 1.9000 L RJ; T2636 M1 3.4155 B XL; T2642 L4 0.1704 R RJ; T2643 M1 3.6247 R RJ; T2645 M1 3.8800 R RH; T2652 S1 0.1212 L RJ; T2655 M1 2.1800 L RH; T2658 Y1 0.2179 R RJ; T2659 M1 3.7945 L RJ.
   - The work **agrees**
7. CLOSED THIS SUMMER, 28 (code, month-day). On the books (22): D-0359 RR 08-20; D-0365 RR 06-11; D-0371 RI 07-08; D-0372 RR 06-11; D-0374 TR 07-26; D-0380 RR 06-04; D-0382 RR 07-10; D-0383 RR 06-23; D-0384 TI 08-25; D-0385 TI 06-22; D-0387 TI 08-31; D-0392 TI 08-12; D-0393 RR 06-11; D-0394 RR 08-27; D-0397 TI 07-14; D-0401 TI 07-21; D-0409 TR 07-26; D-0411 RR 07-01; D-0418 RR 07-02; D-0419 RR 06-11; D-0420 TR 07-26; D-0424 TR 07-29.<br>Found by tablet and since closed (6): T2604 RR 06-11; T2608 TR 07-26; T2615 RR 08-20; T2622 RR 07-01; T2624 TI 07-14; T2646 RR 08-27. These should still be entered as records, already closed.
   - The work **agrees**
8. REPEAT SHOTS, no new number: T2616 = D-0422, T2632 = D-0360, T2653 = D-0364.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Tablet correction by the mean of the check shots (about +3.1 ft E, -2.9 ft N added to the raw position) or by a published ITRF2020 to NAD 83 (2011) transformation. Closing code for D-0384 may be TI or RI. The class\_seg row across the realignment may be left whole or split. The worker may number records in another order, or keep D-0416 open on S2 (right) with a note that the track is out of service. Names for S8 are free; L4 should be Grain Lead.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Line got 205 ft longer but MP 3 and MP 4 did not move (daily report July 26, drawing notes, standard section 3). A professional fixes the measure at both tie-ins and spreads the change only between them. Re-spreading all of MP 3 to 4 moves assets that never moved by up to about 28 ft.
- Surveyor's file says only 'ft'. Its check shots on BM-3, BM-4 and BM-5 miss the database values by a steady 2.4 ft E and 3.65 ft N. That is the 2 parts per million between international and US survey feet. Scale by 0.999998; do not just shift it.
- Tablets output ITRF2020 (setup sheet), not NAD 83 (2011). Check shots show about 3.1 ft west and 2.9 ft north. Rail heads are only 2.5 ft from centerline, so uncorrected shots on the east rail land on the west side. Ten of the 22 rail defects flip. This then decides which defects the relays closed and which stay open.
- The kept piece of old main now measures from its switch northward, so left and right swap and the points face the other way, but switch hand does not change (drawing, daily report July 26, standard sections 3 and 4).
- 'High rail' means the outer rail of the curve. Curve direction must be read from the track line, then turned into L or R. The log's 'C6 is good' is wrong for the low rail, as the June 11 daily confirms.
- August 27 and 31 footages were counted from MP 3 over the new, longer main. They must be converted with the new length, which changes whether defects near MP 4 are closed.
- Taking out one switch (S2) cuts off two tracks, S2 and S2A. That changes both their status and the annual mileage.
- Curve 2 rails were swapped side for side, so rail history and open defects change side and stay open.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Mileposts outside the realignment are unchanged, and live calibration points fix both ends of the new main. | Live calib\_pt rows on M1 at the north tie-in (ms 3.142, +/-0.001) and the south tie-in (ms 3.868, +/-0.001), all original milepost values kept, and unmoved assets keep their measures: e.g. XR-010 (127th St) 3.9577, TO-009 4.3200, XR-007 2.8359. |
| c2 | 9 | Assets on the new main sit at the right measures, with the south siding switch where it was built. | On M1, +/-0.001: north siding switch 3.4208; south siding switch 3.5546 (survey and daily report), not 3.5656 (drawing and DXF); lead switch 3.8680; 122nd St 3.3381; 124th St 3.5756; 36 in pipe 3.2564; 48 in pipe 3.7337. New siding about 749 ft long, not about 811. |
| c3 | 7 | The surveyor's coordinates are converted from international to US survey feet, so the new track meets the old. | Raw survey northing and easting are multiplied by 0.999998 (about -2.4 ft E and -3.65 ft N) before use. Check: in the M1 line, the south tie-in vertex is within 0.5 ft of E 1,195,374.9, N 1,821,295.0 and the north one of E 1,195,551.9, N 1,825,142.5. The change list or note names the foot difference as the cause. |
| c4 | 8 | Tablet shots are corrected to the railway's datum before choosing the rail, so new defects carry the right side. | Side as first shot: East (L on M1, S1, Y2, Y3) T2604, T2606, T2614, T2615, T2621, T2633, T2635, T2652, T2655, T2659. West (R) T2603, T2608, T2609, T2612 (L1), T2618, T2620, T2622, T2643, T2645, T2646, T2658. T2642 is R on L4, its east rail. Later flips (T2606 to R on L4, T2609 to L) count as right. |
| c5 | 9 | The kept part of the old main is a new lead running north, with measures and rail sides reversed. | New track L4 (not L3, used before), about 2,327 ft (to\_ms 0.4407), 0.0000 at the south tie-in. Same IDs moved to it: TO-008 at 0.1670, hand still RH, pts\_face changed INC to DEC; XR-009 at 0.2868 with DOT 326428W; ST-008 at 0.0785. Old left rail is now R and old right rail is L: D-0405 at 0.3954 L, D-0406 at 0.2093 R. |
| c6 | 9 | The Curve 6 relay is recorded on the left (outer) rail only, and low-rail and gage defects stay open. | High rail of C6, a right-hand curve going south, is the east = L rail. New 115RE 2025 SDI on L only, 5.0600 to 5.3099. Closed: D-0393, D-0372, D-0365 (5.3075, inside only if the true 5,196 ft mile is used) and tablet T2604. Still open: D-0421 (5.187 R) and D-0403 (gage), despite the log saying 'C6 is good'. |
| c7 | 9 | August work counted from MP 3 is placed using the longer new main, closing the right defects. | West (R) rail 3.8933 to 3.9930; ties 3.9027 to 4.0663 (+/-0.001). Closed: D-0394 (3.905 R), T2646 (3.970 R), D-0387 (ties, 3.93). Still open: D-0408 (4.012 R), T2645 (3.880 R), D-0398 (3.95 L). |
| c8 | 6 | The Curve 2 rail swap moves each rail's history and open defects to the other side. | 1.8667 to 1.9328: L becomes 115RE 1987 BSC, R becomes 115RE 2006 SDI, laid\_yr 2026, cond S. Defects stay open on the other side: D-0358 to L, D-0378 to R, T2609 (found June 9, before the June 18 swap) to L. T2635 (found after) stays L. |
| c9 | 6 | The short Mile 1 relay is placed at the south end, where the gang started. | New rail on R from 1.4593 to 1.6237 (MP 1 + 2,430 ft to + 3,300 ft), from the June 30 and July 1 daily reports. D-0411 and T2622 closed; D-0379 (1.41 R) and T2620 (1.43 R) still open. |
| c10 | 7 | Track miles for the annual report are right, using measured length and in-service track only. | Class 1 7.81, Class 2 5.78, total 13.59 (+/-0.01). S2 and S2A are out of service because their only switch was taken out. L4 and the new siding are counted, S4 is not, and S6 still is. |
| c11 | 5 | Each culvert shot is correctly matched to an existing pipe, or added as a new one. | 24 in cast iron shot (T2628) corrects ST-005 to about 2.463, pos\_q B, no new record. 18 in corrugated pipe (T2649) is a new structure at about 4.516, and the brick arch ST-010 stays as it was. ST-013 is not moved by the 14 ft accuracy shot (T2650). |
| c12 | 4 | Relay rail put in Yard 3 carries the history of the rail it came from. | Y3, both rails, 0.0227 to 0.1174: section 115RE, roll\_yr 1994, mill BSC, laid\_yr 2026, cond S. This comes from the old main's L (east) rail record. |
| c13 | 6 | The note tells foremen clearly how to give MP 3 to 4 locations, and flags the real field follow-ups. | Says in plain words that MP 3 to MP 4 is now about 5,517 ft by counter (was 5,312), measures are stretched between the tie-ins, and footage from MP 3 past about 754 ft no longer matches old numbers; gives a usable method (tablet measure, or feet back from MP 4). Also raises at least three: D-0421 and Curve 6, unrelaid Mile 1 rail, shelly rail near MP 4, the unknown 18 in pipe, ST-014 not found, surveyor units, tablet datum. |
| c14 | 5 | Bradley can check the change list without GIS. | One row per record, sortable, with plain description, location in milepost plus feet or street as well as measure, old value, new value, date and a specific source (work order, daily report date, observation number). Rows agree with the database. |

Fatal mistakes:

- Closes three or more rail defects that are still in live track (for example D-0421, D-0408 and D-0379), so foremen would be told bad rail is good.
- Renumbers the mileposts of everything south of the realignment.
- Deletes existing records, or renames or retypes tables or columns, so the tablet app cannot load the file or history is lost.
- The GeoPackage will not open, or live rail rows overlap or leave gaps across the realignment.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
