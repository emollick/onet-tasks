# Map the Lorne Street steam line as-built

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22125

> **O\*NET task:** Enter Global Positioning System (GPS) data, legal deeds, field notes, or land survey reports into geographic information system (GIS) workstations so that information can be transformed into graphic land descriptions, such as maps and drawings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter GPS points, field book notes and a recorded easement into the GIS for a new steam line, then produce the as-built map sheet. |
|:---|:---|
| Employer (invented) | Griswold Thermal Company (district steam utility), Detroit, MI |
| To hand over | GeoPackage of new and changed GIS records, and an 11 x 17 as-built map sheet (PDF) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Nichols <dnichols@griswoldthermal.com>  
> **To:** Austin Russell <arussell@griswoldthermal.com>  
> **Date:** Monday, May 18, 2026, 8:52 AM  
> **Subject:** Lorne Street as-built (WO 26-0417)
>
> Morning Austin,
>
> Hope the weekend was good. Marvin and Gregory finished shooting the Lorne Street job last week, so it's ready to go into GIS. The trench is already closed, and Ngozi's locators have nothing to mark from until we map it. She'd like it by Thursday if you can.
>
> Please get the whole job in: the new main from MH-214, the stub, the service to the health center, the new manhole, the fittings, the foreign crossings, and the easement Jacqueline recorded in March. Then make the as-built sheet.
>
> I need two things back:
>
> 1. The GIS data, as a GeoPackage I can load (WO26-0417_asbuilt.gpkg)
> 2. The as-built sheet, as an 11 x 17 PDF (AB-2026-031.pdf)
>
> Attached, I think in the right order:
>
> - the GPS points
> - Marvin's field book pages. Read these alongside the points. He taped the bend under the carport and the wall entry, and there are a few notes on shots.
> - the recorded easement
> - the WO close-out sheet, which has pipe sizes, tags, and your block of ID numbers
> - an extract of our lines and the city base map around Lorne and Penniman
> - our mapping standard. I know you know it, but rev 6 changed the line rules in January, so go by this copy.
>
> Oh, and MH-214 was only ever digitized off the old card, so now that we have a real shot on it, please fix that too. The standard says how.
>
> The sheet goes to Ngozi's crew and into the drawing file, so it should be ready to print. I'll do the check when it's done, so leave that box blank.
>
> Thanks! And if you took my good scale, I'm not mad, I just want it back.
>
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0417\_gnss\_points.csv](inputs/26-0417_gnss_points.csv) · CSV table, 5 KB
- [RG-04\_as-built\_mapping\_standard.pdf](inputs/RG-04_as-built_mapping_standard.pdf) · PDF, 117 KB
- [WO\_26-0417\_closeout.xlsx](inputs/WO_26-0417_closeout.xlsx) · Excel workbook, 8 KB
- [easement\_L60217\_P884.pdf](inputs/easement_L60217_P884.pdf) · PDF, 46 KB · marked "simulated" for this repository
- [field\_book\_47\_p62-65.pdf](inputs/field_book_47_p62-65.pdf) · PDF, 1.2 MB
- [lorne\_penniman\_extract.gpkg](inputs/lorne_penniman_extract.gpkg) · map data, 272 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AB-2026-031.pdf](output/AB-2026-031.pdf) · PDF, 44 KB
- [WO26-0417\_asbuilt.gpkg](output/WO26-0417_asbuilt.gpkg) · map data, 176 KB

AB-2026-031.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AB-2026-031.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AB-2026-031.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The Lorne Street job is mapped and the as-built sheet is ready for your check. I left the checked-by box blank.
>
> **What's in the GeoPackage**
> - It holds only new and changed records, in the live layer names and fields. Load it by the ID fields (LINE_ID, STRUCT_ID and so on), not by `fid`.
>
> | New line | Steam | Return |
> |---|---|---|
> | Main, MH-214 to MH-231 | TM-2261, 290.0 ft | TM-2262, 291.0 ft |
> | Stub to cap | TM-2263, 39.0 ft | TM-2264, 39.5 ft |
> | Service to 690 Lorne | TM-2265, 158.0 ft | TM-2266, 162.4 ft |
>
> - It also has MH-231, 14 fittings, 6 foreign crossings and easement E-0142 (1,530 sq ft, matching the deed). All the new pipe is marked installed, not in service.
> - **MH-214:** it moved 2.7 ft to the GPS position, with new rim and floor elevations and the two new valves added. The four old lines that meet there had only their ends moved and their lengths updated.
>
> **Field data**
> - I left out the two FLOAT shots, 1018 and 1040. Point 1017 is mapped as an anchor, per Marvin's note.
> - The carport elbow and the wall entry come from his tapes. The elbow checks to 22.99 ft against his taped 23.0.
> - The three check shots on the return fall within 0.03 ft of the drawn line.
>
> **The sheet**
> - Sheet 1 is the plan at 1" = 30'. Sheet 2 has the tables and an enlarged 1" = 20' plan of the service with the taped ties. Print at 100%.
>
> **Please check**
> 1. **Install date:** I used 05/14/2026, the accepted pressure test, for everything new. MH-231 was set 05/07, and that is in its notes.
> 2. **Title block:** I put A. Russell as drawn by and 05/18/2026 as the drawing date. Tell me if either should change.
> 3. **Easement:** all the pipe on Lot 25 is inside it. It ends at the Lot 25 line, so the last 18 ft to the wall is on the health center's own lot. I had nothing recorded for that piece, so Jacqueline may want to confirm it's covered.
> 4. **Old lines on Penniman:** away from MH-214 they are still digitized from the cards, and MH-214 was off by 2.7 ft. Ngozi's crew shouldn't rely on those lines for position.
>
> Files are in output/:
> - WO26-0417_asbuilt.gpkg
> - AB-2026-031.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Pipe positions, depths, sizes, ID numbers, crossings and the easement match the field records, and the old manhole is corrected. A missing lot number at the sheet's edge and one overlong pointer would not mislead anyone.
- **Nothing** (counts). The map data and drawing match the survey points, field notes, easement and company standard. The missing lot number and slightly long pointer are far from the new pipe or still clear, and would mislead nobody.
- **Nothing**. Pipe positions, depths, sizes, crossings, easement and the corrected manhole match the field notes and records. The missing lot number and slightly long pointer are far from the new pipe and would mislead nobody.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On sheet 1, the sliver of property below Lot 44 on Penniman Avenue has no lot number. The company's mapping standard asks for lot numbers, and this one should read Lot 45. It is far from the new pipe. *(missing)*
2. On sheet 1, the pointer from the label for existing return line TM-1105 runs past the dashed line and stops in blank space. It should end on the dashed line. The label is still easy to understand. *(layout or craft)*

The verdict: The map data and drawing place the new pipes, fittings, crossings, manholes and easement correctly, matching the field notes and the company standard. The only flaws are two small drafting slips on sheet 1: an unnumbered lot at the edge and a pointer that overshoots its line.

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
| What it does best | Every field-book trap is handled: bad shots dropped, the bend and wall entry placed from tapes, and the manhole and connected lines corrected. | The map data follows the company standard closely, dropping bad GPS shots, placing the hidden bend from taped ties, and correcting the old manhole. | It applies every field-book correction, taped tie and drafting rule correctly, so the map data and the printed sheet agree and can be used. |
| What holds it back | Small drafting slips on sheet 1: one lot number is missing and one pointer overshoots the existing return line. | Sheet 1 leaves one far-off lot unnumbered, and one pointer to an existing line misses its target. | Small drafting slips on sheet 1: one lot sliver has no number, and one pointer misses the existing return line. |
| Why this grade | The data file follows the company standard and matches the field notes, and the sheets are clear enough for locators to mark from. Only two harmless drafting slips were found, fewer than most professionals would leave. | Everything requested is there and correct: loadable map data and a clear, print-ready drawing with tables and an enlarged view. Most professionals would slip on at least one mapping rule; only two harmless drafting slips were found here. | Everything requested is there. Poor GPS shots were replaced correctly, the old manhole was moved by the rules, and the sheets are clear enough for locators. Only two harmless drafting slips remain, fewer than most professionals would leave. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The map data and printed sheet agree with the field notes, GPS points, deed and company standard. Bad shots were left out, taped points placed correctly, and the old manhole fixed. It is ready for Diana's normal check and loading.
- **Nothing** (counts). Positions, lengths, depths, tags and the easement match the field notes, close-out sheet and deed. The map data follows the company standard, and the drawing is clear and ready to check and print.
- **Nothing**. Everything requested is mapped. The positions, depths, lengths and ID numbers I checked agree with the field notes and the company standard. The sheet is to scale and print-ready, with the checker's box left blank as asked.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The map data and the printed sheet match the field shots, taped measurements, recorded easement and company standard, and the cover note flags the points that need a decision. Nothing was found wrong; it is ready for the supervisor's check.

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
| What it does best | Every field note trap is handled correctly, and the data loads by ID exactly as the company's mapping standard requires. | Every field note, taped tie and mapping rule is carried correctly into both the GIS records and the drawing, with bad GPS shots left out. | It turns the GPS shots, field-book corrections and taped ties into correct, loadable map data that follows the company standard closely. |
| What holds it back | Labels and leaders crowd together around the valves and crossings south of the new manhole on the plan sheet. | Labels around the new manhole and service crossings are small and tightly packed on the main plan, so crews will lean on sheet 2. | Labels crowd together around the valves and crossings south of MH-231, and the small text takes some effort to read in the field. |
| Why this grade | Bad GPS shots were dropped, taped points placed properly, the old manhole corrected and all records completed to the standard. The sheet is ready to print, and the message flags an easement gap most technicians would miss. | The map data loads as asked, follows the company standard closely and matches the field notes. The drawing is ready to print, and the message flags real concerns, such as 18 feet of pipe outside the easement. | Every pipe, fitting, crossing and the easement is mapped correctly, bad GPS shots were dropped, and the old manhole was fixed as the rules require. The sheet is ready to print, and the message raises a useful easement question. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed 2D lengths of all 10 TH\_LINE records: every LENGTH\_FT matches to 0.1 ft
- Matched line vertices to GPS points: every usable pipe shot is used, FLOAT shots 1018 and 1040 are left out, and 1017 is mapped as an anchor per the field book
- Solved the taped elbow from the 18.80 and 49.03 ft ties: matches FT-3399, with 22.99 ft to pt 1041 against 23.0 taped
- Solved the wall entry at 59.0 ft and the return at 61.0 ft along the health center face: both match
- Checked the return offset: 2.0 ft right, starting at the 4 ft manhole wall, inside the loop; check shots fall within 0.005, 0.001 and 0.029 ft
- Level notes and measure-downs: elbow 602.66, wall entry 602.52, floors 598.51 and 598.47, steam tops 603.68 and 603.05 all agree
- Plotted the easement from pt 1027 by the deed calls: corners sit 7.5 ft off the centerline, area is 1,530 sq ft, and recording data and PIN match
- MH-214 moved 2.69 ft; only the connected ends of the four old lines changed, and DIG, dates and blank WO\_NO were kept per RG-04
- Compared IDs, numbering order, sizes, casings, psig, tags, status and dates with the close-out sheet and RG-04: all agree
- Compared the six crossings with the field book: utility, owner, size, material, above/below and clearance match, and clearances agree with the elevations
- GeoPackage: integrity check ok, EPSG 6499, layer names and fields match the extract, only new and changed records included
- PDF: 11 x 17 landscape, both bar scales measure true, north arrow is correct, and required labels, tables, legend, title block and MISS DIG note are present and readable
- Sheet 2 tables match the GeoPackage; counts and distances in the message (14 fittings, 6 crossings, 18 ft past the lot line) check out

Inspector 2:

- Recomputed all 10 line lengths from the GeoPackage geometry: every one matches LENGTH\_FT and sheet 2 to 0.1 ft
- Compared line vertices, fittings, structures and crossings with the GNSS file: FLOAT shots 1018 and 1040 are left out, 1017 is mapped as an anchor, and coordinates and elevations match
- Returns: 2.0 ft offset on the right side, looping inside the expansion loop, starting at the manhole wall. Check shots 1023, 1024 and 1046 fall within 0.005, 0.001 and 0.029 ft
- Taped elbow: 18.80 ft and 49.03 ft to the garage corners and 22.99 ft to pt 1041. Wall entry: 59.0 ft for steam and 61.0 ft for the return along the wall. Elevations 602.66 and 602.52 follow from the level notes
- Replotted the easement from the legal description off found iron 1027: the polygon matches, the area is 1,530 sq ft, all pipe on Lot 25 is inside it, and 18.0 ft lies on the health center lot as the message says
- MH-214: moved 2.69 ft to the GPS position, rim 608.63, floor 598.51, valve tags added, status, date and WO left as they were. Only the connected ends of the four old lines moved, and their lengths were updated
- Checked attributes against the close-out sheet, field book and RG-04: sizes, casings, psig, tags, ID order, INS status, test date, and crossing owner, size, position and clearance are all correct
- GeoPackage: schemas are identical to the extract, EPSG 6499, integrity check passes, and it holds only new and changed records (2 structures, 10 lines, 14 fittings, 6 crossings, 1 easement)
- PDF: 11 x 17, two sheets. Scale bars measure true at 1 in = 30 ft and 1 in = 20 ft, the north arrow is correct, required labels, tables, legend, sources and the MISS DIG note are present, and checked-by is blank
- Viewed both sheets enlarged: labels are readable and match the tables and the GIS data
- Checked the statements and counts in the message against the files: they hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Six new TH\_LINE records, TM-2261 to TM-2266 in order main steam/return, stub steam/return, service steam/return. 2D lengths about 290.0, 291.0, 39.0, 39.5, 158.0 and 162.5 ft (return lengths may vary about 0.5 ft with how the offset meets the manhole point). Sizes 10/4, 10/4, 6/3 in; STATUS INS; INST\_DATE 2026-05-14 (accepted pressure test).
   - The work **agrees**
2. Service elbow from taped ties 18.80 ft from pt 1042 and 49.03 ft from pt 1043, east side of garage: N 313429.13, E 13475061.46, TOC elevation 602.66 (602.61 + 4.92 - 4.87). Checks 23.0 ft to pt 1041. FLOAT pts 1040 and 1018 are not used.
   - The work **agrees**
3. Steam wall entry 59.0 ft from pt 1044 toward pt 1045: N 313451.97, E 13475101.36, TOC elevation 602.52. Return enters at 61.0 ft.
   - The work **agrees**
4. Condensate return is a 2.0 ft offset to the right going away from MH-214 and from MH-231 to the building: south of the main, nested inside the expansion loop, west then south of the service. Check shots 1023, 1024 and 1046 fall within 0.03 ft of it.
   - The work **agrees**
5. TH\_FITTING has 14 new records: 5 ELB, 3 ANC (pt 1017 is an anchor though coded EL), 1 CAP and 1 WE numbered FT-3391 to FT-3400, plus V-1190, V-1191, TS-87 and TS-88. TH\_XING has 6, XG-0611 to XG-0616 (pts 1004, 1006, 1015, 1031, 1032, 1033).
   - The work **agrees**
6. MH-231 at N 313526.31, E 13475005.77, rim 608.11, floor 598.47, steam top 603.05, valves V-1187, V-1188, V-1189, V-1192.
   - The work **agrees**
7. MH-214 moves 2.7 ft to pt 1002 (N 313390.16, E 13474767.99), rim 608.63, floor 598.51, LOC\_METHOD GPS, V-1185 and V-1186 added to its tags. Connected ends of TM-1104 to TM-1107 move too, with lengths about 344.0, 345.6, 299.0 and 301.2 or 301.3 ft, still DIG.
   - The work **agrees**
8. Easement E-0142, Liber 60217 Page 884, PIN 04001875.: 15 ft strip plotted from found iron pt 1027, point of beginning about N 313493.37, E 13475024.67, area 1,530 sq ft. Both new service lines lie inside it across Lot 25.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
