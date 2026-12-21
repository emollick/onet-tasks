# Update the port district's control mark database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › everyday assignment for O\*NET task 16295

> **O\*NET task:** Maintain databases of geodetic and related information, including coordinate, descriptive, or quality assurance data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a Chicago port district's survey control database up to date with a quarter's field visits, new marks and a contractor's final coordinates and heights. |
|:---|:---|
| Employer (invented) | Calumet River Port District, Survey & Charts, Chicago, IL |
| To hand over | Excel workbook (updated control database, release 2026.2) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#survey-control** · Tuesday, July 7, 2026
>
> **Theresa Gray** 8:12 AM  
> Rosa, Q2 control update is yours. Kwame closed out the last visit sheet and KG's final adjustment is in. Everything's in the folder:
>
> - `CRPD_Control_DB_2026Q1.xlsx` (current release, 2026.1)
> - `2026Q2_Visit_Sheets_CF2.pdf` (21 sheets)
> - `KG-26-041_Adjustment_Report.pdf` and `KG-26-041_final_coordinates.csv`
> - `SC-07_Control_Database_Procedure_rev4.docx`
>
> **Theresa Gray** 8:14 AM  
> I need the full workbook back as `CRPD_Control_DB_2026Q2.xlsx`, release 2026.2, dated Friday July 10. All 21 visits in, KG's positions and heights in, state plane worked out for the new rows, change log and cover done. SC-07 as usual.
>
> **Kwame Harrison** 8:17 AM  
> Four new marks this quarter, counting the CRPD 13 reset. They need STA_IDs and proper descriptions. My sheets are shorthand, feet only. Keisha set AVE O, the other three are mine.
>
> **Kwame Harrison** 8:18 AM  
> Also three old marks where the ties or the route changed. New tapes are on the sheets.
>
> **Tiffany Ferguson** 8:25 AM  
> I load it to GIS first thing Monday. Same tabs, same headers please, or the load falls over.
>
> **Arthur Lawson** 8:31 AM  
> Dredge survey at Slip 6 starts Monday too. We're pulling control straight off the new release, so I need to be able to trust what says ACTIVE.
>
> **Theresa Gray** 8:33 AM  
> Just the workbook, Rosa. No write-up. Drop it here by Friday noon.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026Q2\_Visit\_Sheets\_CF2.pdf](inputs/2026Q2_Visit_Sheets_CF2.pdf) · PDF, 95 KB
- [CRPD\_Control\_DB\_2026Q1.xlsx](inputs/CRPD_Control_DB_2026Q1.xlsx) · Excel workbook, 56 KB
- [KG-26-041\_Adjustment\_Report.pdf](inputs/KG-26-041_Adjustment_Report.pdf) · PDF, 5 KB
- [KG-26-041\_final\_coordinates.csv](inputs/KG-26-041_final_coordinates.csv) · CSV table, 1 KB
- [SC-07\_Control\_Database\_Procedure\_rev4.docx](inputs/SC-07_Control_Database_Procedure_rev4.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CRPD\_Control\_DB\_2026Q2.xlsx](output/CRPD_Control_DB_2026Q2.xlsx) · Excel workbook, 62 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Theresa, `CRPD_Control_DB_2026Q2.xlsx` is ready: release 2026.2, dated July 10. All 21 visits, KG's final positions and heights, state plane values, the change log and the cover are in. The SC-07 pre-release checks pass.
>
> **Arthur, for Slip 6:**
> - **Came off ACTIVE:**
>   - CRPD 13 and CRPD 35 are DESTROYED.
>   - CRPD 22, CRPD 47 and CRPD 56 are on HOLD. CRPD 22 was good in April, but a loader hit it in June.
> - **Went ACTIVE:** CRPD 41 was found again, and the four new marks are in.
> - **Already off, now worse:** CRPD 28 went from HOLD to LOST after a second NOT FOUND.
> - **Nearest ACTIVE marks:** SLIP 6 (CR-066) and CRPD 44 (CR-044), about 1,075 ft apart. Both have new 2026 positions and leveled heights.
> - **Levels only:** CRPD 12 is still ACTIVE, but a new salt dome blocks the sky, so its `GPS_SUITABLE` is now N.
>
> | Status | 2026.1 | 2026.2 |
> |---|---|---|
> | ACTIVE | 55 | 55 |
> | HOLD | 5 | 6 |
> | LOST | 1 | 2 |
> | DESTROYED | 3 | 5 |
> | Total | 64 | 68 |
>
> **Kwame:**
> - **New IDs:** CRPD 13 RESET is CR-065, SLIP 6 is CR-066, DOTY S is CR-067 and AVE O is CR-068.
> - **New descriptions:** COE 22, CRPD 41 and CRPD 44 have complete new ones, plus the four new marks.
> - **Please check CRPD 52.** It sits about 146 ft south of CRPD 12, so the salt dome is probably just north of it. Nobody visited it this quarter, so I left `GPS_SUITABLE` at Y.
>
> **Tiffany:** Tabs, headers and column order are unchanged, and there are no formulas.
>
> **Calls I made:**
> - **TORRENCE height:** KG's new GNSS height (179.093 m) is loaded with `CURRENT` = N. The 1991 leveled height (179.090 m) stays current, per SC-07.
> - **CRPD 17:** I corrected the stamping and year set from 1987 to 1978. The rubbing, the 1978 description and the original recovery record all agree.
> - **State plane:** My method reproduces all 81 existing positions exactly. If someone checks the new rows with software using the stock EPSG:3435 definition, some northings may differ by 0.001 ft because of a rounded latitude of origin in that definition.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 21 visits and the contractor's positions and heights are loaded correctly. My recalculated map coordinates match, unsafe marks are no longer listed as active, and the tabs and headers are unchanged, so it can be loaded and used.
- **Nothing** (counts). All 21 field visits and the contractor's positions and heights are entered correctly. Recalculated map coordinates match, each mark's usable or not-usable status follows the rules, and the tabs and headers are unchanged for Monday's load.
- **Nothing**. All 21 visits, the contractor's positions and heights, and the new descriptions match their sources. Recalculated coordinates agree, every mark's status follows its latest visit, and tabs and headers are unchanged, so it can be loaded.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The updated control database is complete and can be relied on. All 21 field visits, the contractor's positions and heights, the computed map coordinates, the new descriptions and the change log match the source files and the District's procedure. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | Every mark's status, position, height and state plane value checks out against the field sheets, the contractor's report and the written procedure. | Every status, coordinate, height and log line follows the procedure, including the easily missed rule that a GNSS height never replaces a leveled one. | Every status, coordinate, height and log entry checks out against the field sheets, contractor report and procedure, including the awkward exceptions. |
| What holds it back | Some recovery notes are trimmed, dropping small crew details such as the first-visit remark about the busy trailer lot. | A few visit notes drop small crew remarks, such as the busy trailer lot beside CRPD 22; nothing affects use. | A few crew remarks are trimmed slightly, such as the busy trailer lot near CRPD 22, but nothing affects use. |
| Why this grade | All 21 visits are loaded correctly, the awkward cases are handled by the rules, and recomputed coordinates agree to about a thousandth of a foot. Most professionals would slip somewhere in this much detailed entry. | All 21 visits, four new marks and the contractor's results are loaded correctly. Recomputed map coordinates match, damaged marks are no longer listed as active, and the tabs are unchanged, so it can be loaded and trusted as is. | All 21 visits and eight contractor points are loaded correctly, recomputed coordinates match exactly, and tabs and headers are unchanged. The dredge crew can trust what says ACTIVE. Most professionals would slip somewhere in this much detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 21 visits, the contractor's positions and heights, mark statuses, descriptions and log entries match the sources and the written procedure. The one fault is a harmless, mistaken caution in the message; the workbook is unaffected.
- **Nothing** (counts). All 21 visits, mark statuses, contractor positions and heights, computed coordinates, descriptions and log entries match the sources and the procedure. The one mistaken remark, about a possible 0.001 ft software difference, is only in the message and changes nothing.
- **Nothing**. All 21 visits, new positions, heights, statuses, descriptions and log entries match the source files and the written procedure, and recomputed map coordinates agree. The one mistaken remark is in the message and changes nothing in the workbook.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message warns that checking with the standard EPSG:3435 map definition may shift some northings by 0.001 ft because its origin latitude is rounded. It is not: that definition uses exactly 36°40' and matches every workbook value. *(fact or figure)*

The verdict: The workbook is complete and can be loaded: statuses, coordinates, heights, descriptions, change log and cover all match the field sheets, contractor report and procedure. The only error is a harmless remark in the message about tiny coordinate differences that do not occur.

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
| What it does best | All 21 visits and the contractor's results are loaded correctly, including traps such as the twice-visited mark and the GNSS height that must not replace a leveled one. | Every visit, position, height, status and log line follows the District's procedure, including the awkward cases, so the ACTIVE list can be trusted. | Every visit, position, height, description and log line follows the procedure, and the computed state plane coordinates check out on every row. |
| What holds it back | The message wrongly warns that standard mapping software may show 0.001 ft differences, which could prompt a needless check. | The message gives a needless and incorrect warning that standard mapping software may differ by 0.001 ft, and it runs a little long. | The message wrongly warns that a standard map definition may shift some northings by 0.001 ft, which could prompt a needless check. |
| Why this grade | The database can be loaded and relied on as delivered. Coordinates, statuses, descriptions and log entries checked out against the sources and procedure, and the message tells each colleague what affects them. Most professionals would slip somewhere. | The workbook can be loaded as it stands. It handles the traps most people would slip on, such as a mark damaged after a good visit, and its only error is a harmless remark in the message. | The workbook can be loaded as it stands. It handles the repeat visit, the swapped year digits and the height exception correctly, and tells the dredge crew which marks to trust. The only slip is a harmless remark. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- State plane N/E, convergence, grid scale and combined factor recomputed independently with pyproj for all 89 positions: every value matches, including the 8 new rows.
- The EPSG:3435 caveat in the message was checked: stock definition shifts some northings by 0.001 ft, as stated.
- KG positions, ellipsoid heights, accuracies, dates, orthometric and dynamic heights compared with the CSV and report: all match.
- Feet from rounded metres recomputed for every height row: all match to 0.01 ft.
- TORRENCE GNSS height loaded as CURRENT = N with the 1991 leveled height kept; CRPD 31 and CRPD 50 correctly superseded under SC-07.
- All 21 visit sheets, including ticked condition boxes read from page images, compared with RECOVERY and STATIONS: date, crew, condition, GPS flag and source agree.
- STATUS, CONDITION, LAST\_RECOVERED and GPS\_SUITABLE re-derived from RECOVERY for all 68 marks: no mismatches.
- New STA\_IDs CR-065 to CR-068 follow set order; CR-013 and CR-065 are cross-referenced.
- Seven new descriptions checked against sheets and old text: routes, quadrants, ties, stampings and foot-to-metre conversions are right.
- CRPD 17 stamping and year corrected to 1978; the rubbing, description and original recovery record agree.
- Change log compared with a cell-by-cell diff of 2026.1 and 2026.2: every loggable change is there, with nothing extra and nothing altered without a log line.
- Cover counts, row totals, last IDs, release block and history line recounted: all correct.
- Integrity: one CURRENT position, height and description per mark, no duplicate or orphan IDs, no formulas, dates are real dates, tabs and headers unchanged.
- Message claims checked: status table, SLIP 6 to CRPD 44 distance (1,074.8 ft), CRPD 52 about 146 ft south of CRPD 12, and nearest ACTIVE marks all hold.

Inspector 2:

- Compared every cell of 2026.1 with 2026.2: tabs, headers, column order and all untouched rows are unchanged; the only edits are ones the sheets or the KG file call for.
- Read all 21 CF-2 sheets, including checkboxes, sketches and the CRPD 17 rubbing, against RECOVERY and STATIONS: conditions, statuses, dates, GPS flags, crew and sheet numbers all agree.
- Loaded KG positions and heights match the CSV and PDF for all 8 stations, including observation and leveling dates, accuracies and order/class.
- Recomputed SPC N/E, convergence, scale and combined factor for all 89 positions with my own transverse Mercator code: all match to the last digit.
- Recomputed US survey feet for all 83 heights: all match.
- Height CURRENT rule: TORRENCE GNSS height is loaded as N and the leveled height stays Y. CRPD 31, 44 and 50 are superseded correctly.
- Seven new descriptions: routes, ties, directions, stampings and M/FT conversions all match the sheets and follow SC-07 order.
- Pre-release checks: one CURRENT position, height and description per mark, STATUS agrees with the last visit, no duplicate or orphan IDs. All pass.
- CHANGE\_LOG: all 32 new lines follow the SC-07 rules, CRPD 22 is logged as a net change, and no required line is missing.
- COVER counts, row totals, last IDs and history line agree with the tabs (55/6/2/5 = 68).
- Message distances: SLIP 6 to CRPD 44 is 1,075 ft and CRPD 12 to CRPD 52 is 146 ft. Both are correct.
- Handheld positions on all 21 sheets fall within about 10 ft of the database position for the mark.
- Ran all 89 positions through stock EPSG:3435 in pyproj: zero differences at 0.001 ft, which contradicts the caveat in the message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Station counts in release 2026.2: 68 marks: 55 ACTIVE, 6 HOLD, 2 LOST, 5 DESTROYED (was 55/5/1/3 of 64). Row counts: POSITIONS 89, HEIGHTS 83, RECOVERY 379, DESCRIPTIONS 71; CHANGE\_LOG gains 32 lines (63 total) if SC-07 section 7 is followed line by line.
   - The work **agrees**
2. Status changes from the sheets: CR-013 and CR-035 DESTROYED; CR-028 LOST (second NOT FOUND in a row after 25-Q3-04); CR-047 HOLD (first NOT FOUND); CR-056 HOLD (POOR); CR-022 HOLD (GOOD on Apr 8, then POOR on Jun 23, latest visit governs, two RECOVERY rows); CR-041 HOLD to ACTIVE (found, GOOD). LAST\_RECOVERED is not moved for CR-013, CR-028, CR-035 or CR-047.
   - The work **agrees**
3. New marks in set-date order: CR-065 CRPD 13 RESET (RELATED\_STA CR-013, and CR-013 gets CR-065), CR-066 SLIP 6, CR-067 DOTY S (rod depth 52 ft = 15.8 m, stability A), CR-068 AVE O. All ACTIVE / MONUMENTED.
   - The work **agrees**
4. State plane, SPCS 83 IL East, US survey ft (N, E), about 0.002 ft tolerance: CR-065 1824505.882, 1188189.771; CR-066 1822101.086, 1187862.465; CR-067 1830953.346, 1184645.848; CR-068 1827303.754, 1200501.767; CR-006 1819428.399, 1195272.119; CR-031 1818720.226, 1200667.782; CR-044 1823152.942, 1188083.410; CR-050 1830655.447, 1200473.990. From KG latitude/longitude, zone 1201.
   - The work **agrees**
5. Convergence / grid scale / combined factor: CR-065 +0 29 46.8 / 1.00002253 / 0.99999981; CR-066 +0 29 43.6 / 1.00002238 / 0.99999968; CR-067 +0 29 16.9 / 1.00002089 / 0.99999807; CR-068 +0 31 35.2 / 1.00002844 / 1.00000566; CR-006 +0 30 48.0 / 1.00002589 / 1.00000313; CR-031 +0 31 35.1 / 1.00002853 / 1.00000563; CR-044 +0 29 45.7 / 1.00002248 / 0.99999960; CR-050 +0 31 35.6 / 1.00002843 / 1.00000581. Combined uses R = 6,372,000 m and ellipsoid height.
   - The work **agrees**
6. Heights: CR-006 keeps its leveled 179.090 m as CURRENT; the KG GNSS height 179.093 m is added with CURRENT = N. All others become current, NAVD 88 m / US survey ft: CR-031 179.951 / 590.39, CR-044 179.844 / 590.04, CR-050 178.202 / 584.65, CR-065 178.812 / 586.65, CR-066 178.655 / 586.14, CR-067 179.402 / 588.59, CR-068 179.241 / 588.06. The four held-fixed marks are not reloaded.
   - The work **agrees**
7. Field corrections: CR-017 STAMPING to CRPD 17 1978 and YEAR\_SET to 1978 (rubbing, and the 1978 monumented row and description already agree); CR-012 GPS\_SUITABLE to N (salt dome) while staying ACTIVE / GOOD.
   - The work **agrees**
8. Descriptions: seven new CURRENT rows: CR-065 to CR-068 plus full rewrites for CR-009 (guard shack tie replaced by 7.2 M (23.6 FT) SW of NW corner of scale pad), CR-041 (0.1 M (0.3 FT) below gravel, witness post 0.6 M (2.0 FT) north of mark) and CR-044 (Gate 4 now 323.1 M (1060.0 FT) south, west 115.8 M (380.0 FT), new tie 9.1 M (30.0 FT)). Capitals, meters first, old rows to N.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
