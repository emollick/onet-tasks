# Release survey control for canal bid set

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › everyday assignment for O\*NET task 16290

> **O\*NET task:** Distribute compiled geodetic data to government agencies or the general public.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare an exhibit PDF and a coordinate file of published survey marks within a mile of a canal, for a drainage district's bid package. |
|:---|:---|
| Employer (invented) | Lower Savannah Geodetic Cooperative, Savannah, GA |
| To hand over | Exhibit PDF (map, coordinate table, 13 data sheets) and CSV coordinate file |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeffrey Moore, Data Services, Lower Savannah Geodetic Cooperative  
> **Sent:** Tuesday, July 14, 2026, 10:52 AM  
> **Subject:** Fwd: Control for Cowpen Branch Canal bid set
>
> This one is yours. It's Release 26-041, dated July 16. The District isn't a member, so it goes out as an outside release under DS-4. I pulled the database export this morning. Have both files to me by noon Thursday and I'll send them on from the data desk.
>
> Jeffrey
>
> ---
>
> **From:** Anita Lewis, Project Engineer, West Chatham Drainage District  
> **Sent:** Tuesday, July 14, 2026, 9:20 AM  
> **To:** datadesk@lowersavannahgeodetic.org  
> **Subject:** Control for Cowpen Branch Canal bid set
>
> We advertise the Cowpen Branch Canal widening (Project 24-07) on Friday and the bidders need survey control. Please send everything you can release within one mile of the canal centerline, including around both ends. The centerline DXF is attached. It's in Georgia East, US survey feet.
>
> I need two files:
>
> 1. One letter-size PDF, which goes in the bid set as Exhibit D. Start with a one-page map of the marks against the canal and roads, then a one-page coordinate table, then a data sheet for each mark.
> 2. A CSV of the same marks that bidders can load into a data collector.
>
> NAD 83(2011), NAVD 88, Georgia East, US survey feet. Meters as well on the data sheets is fine.
>
> The bid set is printed in black and white, so the map has to read that way. Bidders will set up on these, so make it plain which marks are good for horizontal and which are elevation only. If a mark is gone or you couldn't find it, say so. I don't want crews spending a morning looking for it.
>
> No lidar or base station files needed.
>
> Anita
>
> **Attachments:** WCDD_24-07_canal_centerline.dxf  
> **In the job folder:** LSGC_control_export_2026-07-14.xlsx, LSGC_DS-4_release_standard.docx, LSGC_26-033_datasheets.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LSGC\_26-033\_datasheets.pdf](inputs/LSGC_26-033_datasheets.pdf) · PDF, 6 KB
- [LSGC\_DS-4\_release\_standard.docx](inputs/LSGC_DS-4_release_standard.docx) · Word document, 38 KB
- [LSGC\_control\_export\_2026-07-14.xlsx](inputs/LSGC_control_export_2026-07-14.xlsx) · Excel workbook, 37 KB
- [WCDD\_24-07\_canal\_centerline.dxf](inputs/WCDD_24-07_canal_centerline.dxf) · CAD drawing (DXF), 49 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LSGC\_26-041\_control.csv](output/LSGC_26-041_control.csv) · CSV table, 1 KB
- [LSGC\_26-041\_control.pdf](output/LSGC_26-041_control.pdf) · PDF, 110 KB

LSGC\_26-041\_control.pdf (the first 2 of 15 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LSGC_26-041_control.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LSGC_26-041_control.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Jeffrey,
>
> Release 26-041 is ready to send: a 15-page PDF for Exhibit D (map, coordinate table, 13 data sheets) and the matching CSV. I checked the coordinates and scale factors against a second projection library, and my calculation also reproduces the values on the 26-033 sheets.
>
> **What is in it**
> - **Good for horizontal and vertical (8):** COWPEN, NORWOOD, TILLMAN, LATERAL B, GRADE, PALMETTO, OLD LINE and PINEY.
> - **Elevation only (5):** WB 12 RESET, WB 13, WB 14, WB 16 and BM 17.
> - **Destroyed, listed but not issued (2):** WB 12 (2015) and WB 15 (2018).
> - **Withheld (2):** one is members only and one is an unadjusted draft. The PDF gives only the count and reasons. I haven't named them here in case you forward this note.
>
> **Please pass on to Anita**
> - **WB 14** was not found in April 2025, and **BM 17** is in poor condition on a cracked, settled headwall. The PDF flags both. The CSV can't, because the DS-4 format has no status column.
> - **Elevation-only marks in the CSV** have northings and eastings good only to ±10 m. Crews should use them to find the mark, not to set up on.
> - **Heights at LATERAL B, PALMETTO, OLD LINE and PINEY** are from GNSS and given to 0.1 ft. For grade work, bidders should use the leveled marks, which are given to 0.01 ft.
> - **WB 12 RESET** is about 0.47 ft lower than the old WB 12. Any District plans that cite WB 12 should be checked.
> - **LATERAL B** is behind a pipe gate that was locked at our last visit, so bidders may need access from the District.
> - **LATERAL B, GRADE and OLD LINE** are 58, 72 and 114 ft from the canal centerline. The District may want to protect them during the widening.
>
> **For the data desk**
> - **PINEY** is on private land. The sheet says permission is needed but leaves out the owner's contact, as DS-4 requires, so expect calls.
> - **Changes from the 26-033 layout:** I added the source to superseded positions, which DS-4 asks for and the old sheets left out. WB 14 and BM 17 have a boxed status line, and every page has an Exhibit D footer.
>
> Files are in output/:
> - LSGC_26-041_control.pdf
> - LSGC_26-041_control.csv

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

- **Nothing**. The right 13 marks are included, and recalculated coordinates and heights match. Missing, damaged and destroyed marks are clearly flagged, confidential ones are held back, and the map reads well in black and white.
- **Nothing** (counts). The right 13 marks are included and their coordinates and heights match the database. Missing, damaged and elevation-only marks are plainly flagged, restricted marks stay undisclosed, and the map reads well in black and white.
- **Nothing**. The right 13 marks are included, and recalculated coordinates and heights match. Missing, damaged and destroyed marks are clearly flagged, restricted ones stay undisclosed, and the map reads well in black and white. Both files can go out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The package is ready to send. It has the right 13 marks with correct coordinates and heights, separates elevation-only marks clearly, and flags missing, damaged and destroyed ones. Restricted marks stay confidential, the map reads in black and white, and no mistakes were found.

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
| What it does best | It picks exactly the right 13 marks, converts every position correctly, and plainly separates full control from elevation-only, missing and damaged marks. | It releases exactly the right 13 marks with correct coordinates, and separates full control from elevation-only marks on map, table, data sheets and file. | Every coordinate and the choice of marks check out, and each mark's use, condition and access problems are plain on the first two pages. |
| What holds it back | The coordinate file does not flag the missing and damaged marks; that warning appears only in the PDF. | The data collector file does not flag the not-found and poor marks, though the table page says so openly and the office format has no status column. | The CSV carries no warning that one mark was not found and another is in poor condition; only the PDF says so. |
| Why this grade | My recalculated coordinates and one-mile selection matched. Restricted marks are withheld without being identified, destroyed ones are listed, and the map reads clearly in black and white. It could go into the bid set unchanged. | Recomputed positions, heights and one-mile selection all matched. Missing, damaged and destroyed marks are plainly flagged, restricted marks stay undisclosed, and the black-and-white map reads clearly. It could go straight into the bid set. | I recomputed the positions and one-mile distances, and all 13 marks match. Restricted marks are withheld correctly, missing and destroyed ones are flagged, and the black-and-white map reads clearly. It could go in the bid set unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right 13 marks are included. Recalculated coordinates and heights match the database, and destroyed, missing and elevation-only marks are plainly flagged. The map reads in black and white, and confidential details are kept out.
- **Nothing** (counts). Every coordinate, height and description matches the database when recalculated. The right marks are included, missing and destroyed ones are flagged, withheld ones stay unnamed, and the map reads clearly in black and white.
- **Nothing**. I recalculated every position and height and they match. The right marks are included, the two restricted ones stay hidden, and missing, damaged and elevation-only marks are plainly flagged. The map reads well in black and white.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package issues the right 13 survey marks with correct coordinates and heights. It clearly separates elevation-only marks, flags missing, damaged and destroyed ones, and keeps restricted details out. No errors were found, and it is ready to send.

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
| What it does best | Every mark is correctly chosen, computed and rounded, and bidders can see at once which are elevation only, missing, damaged or destroyed. | It picks exactly the right 13 marks, with coordinates and heights that check out, and flags missing, damaged, destroyed and elevation-only marks plainly. | It releases exactly the right 13 marks with correct coordinates, and keeps the restricted marks and the landowner's contact details out. |
| What holds it back | The data collector file cannot flag the missing and poor marks, so crews must read the PDF to learn of them. | The data-collector file cannot show that WB 14 was not found or BM 17 is damaged, so crews must read the PDF. | The data collector file gives no warning that one mark was not found and another is in poor condition, though the PDF and message say so. |
| Why this grade | My recalculation matched the mark selection and coordinates. The map reads in black and white, the release rules are followed, restricted marks stay unnamed, and the cover note raises practical issues most professionals would leave out. | Every mark and coordinate I recomputed matched, confidential marks stayed private, and the black-and-white map and table read clearly. The cover note adds practical warnings most surveyors would leave out. It can go straight into the bid set. | My recalculation matched every coordinate and height in the file. The right marks were released or held back, the black-and-white map reads clearly, problem marks are flagged, and the cover message gives useful warnings. It can go out as is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mark selection: measured every station in the export against the DXF centerline (one mile, round ends). 17 fall inside: 13 issued, 2 destroyed, 1 members-only and 1 draft. This matches the submission. The nearest mark left out is WB 10 at 5,865 ft.
- State Plane coordinates: recomputed all 13 marks from latitude and longitude in NAD 83(2011) Georgia East. Every value in meters and US survey feet matches in the table, the data sheets and the CSV, with DS-4 rounding.
- Convergence, grid scale, elevation and combined factors: recomputed for the 8 HV marks with the 6,372,000 m radius. All match to the last printed digit.
- Heights: all current and superseded values in meters and feet match the export. Leveled heights are given to 0.01 ft and GNSS heights to 0.1 ft, as DS-4 requires.
- Data sheet text: a script compared descriptions, stampings, settings, recovery history, network accuracies, geoid heights and superseded positions with the export. It found no differences on any of the 13 sheets.
- DS-4 compliance: the release statement is word for word on the table page and every data sheet. Withheld marks are only counted, with reasons. No owner name or phone number appears. POOR and NOTF status show in the table and on the sheets. The destroyed marks are listed with their years.
- Map: the plotted marks, roads, stations, one-mile limit, grid, scale bars and 1 in. = 4,000 ft scale all check. The symbols are distinct in black and white and the labels can be read.
- CSV: the header, column order, 13 rows, codes and rounding follow DS-4 and agree with the PDF.
- Cover message: the counts, the 58, 72 and 114 ft offsets from the canal, the WB 12 to WB 12 RESET height difference (0.145 m) and the access notes all agree with the files. I could not test its claim of a check against a second projection library, but the values themselves are right.

Inspector 2:

- Selection: I measured every current position in the export against the DXF centerline (21,828.67 ft). 17 marks fall within 5,280 ft: 13 to issue, 2 destroyed and 2 withheld. The next nearest is WB 10 at 5,865 ft. This matches the submission.
- Coordinates: I recomputed State Plane Georgia East for all 13 marks from the database lat/long. Every metre and US survey foot value in the table, data sheets and CSV agrees, with DS-4 rounding applied.
- Factors: convergence, grid scale, elevation factor (R = 6,372,000 m) and combined factor for the 8 HV marks all match to the last printed digit.
- Heights: the current NAVD 88 value was used for every mark. Leveled heights are given to 0.001 m / 0.01 ft and GNSS heights to 0.01 m / 0.1 ft, and the conversions are right.
- Superseded values: datum, source, date and value match the export on every sheet. Marks with none say 'None'.
- Data sheet text: stamping, setting, stability, access, directions and recovery history match the export. Owner name, phone number and office notes are left out, as DS-4 requires.
- Withheld marks: the members-only mark and the draft mark are counted with reasons, and are not named, described or plotted anywhere in the PDF, CSV or message.
- Status: WB 14 NOT FOUND and BM 17 POOR are shown on the map, in the table and on their sheets. WB 12 (2015) and WB 15 (2018) are listed as destroyed with the correct years.
- Map: mark positions, grid labels, both scale bars, the 1 in. = 4,000 ft statement, stationing and the one-mile boundary are correct. It reads in black and white, with different symbols for HV and V marks.
- CSV: the header, column order, 13 rows, station IDs, rounding and lack of thousands separators follow DS-4 section 5 and agree with the table.
- PDF: 15 letter-size pages with fonts embedded, in the order asked for. Sheet references are correct, and the full release statement is on the table page and every data sheet.
- Message: the mark counts, the 58/72/114 ft canal offsets, the locked gate, the height precision notes and the listed layout changes check out against the files. The 'about 0.47 ft' WB 12 to WB 12 RESET difference works out at 0.476 ft, which is close enough for 'about'. I could not verify the claimed check against a second projection library, but my own recalculation gives the same values.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Thirteen marks are issued, so the PDF has 13 data sheets and the CSV has 13 rows: LSG-0061, 0062, 0063, 0065, 0117, 0118, 0131, 0203, 0204, 0241, 0266, 0267, 0268. They follow from converting the 68 current positions to Georgia East US survey feet, taking those within 5,280 ft of the DXF centerline (17), and removing destroyed (2) and unreleased (2) marks. The farthest mark inside is 4,521 ft away and the nearest outside is WB 10 at about 5,865 ft, so the choice is not sensitive to rounding.
   - The work **agrees**
2. Two marks in the area are destroyed and are listed without coordinates: LSG-0060 WB 12 (2015) and LSG-0064 WB 15 (2018). LSG-0061 WB 12 RESET replaces the first.
   - The work **agrees**
3. Two marks are withheld and reported only as a count with the reason: one members-only mark (LSG-0269, release code M) and one draft mark with no final adjustment (LSG-0290, code D). Their names, positions and office notes must not appear in either file. PINEY (LSG-0268) is on private land and its sheet says permission is needed, without the owner's name or number.
   - The work **agrees**
4. Eight marks with horizontal and vertical control, NAD 83(2011) Georgia East and NAVD 88, US survey feet: LSG-0117 COWPEN: N 769221.10, E 924278.73, elev 18.65, HV; LSG-0118 NORWOOD: N 774750.49, E 916610.89, elev 23.66, HV; LSG-0203 TILLMAN: N 767275.36, E 920561.59, elev 20.90, HV; LSG-0204 LATERAL B: N 771559.47, E 920784.98, elev 19.8, HV; LSG-0241 GRADE: N 766264.85, E 926851.17, elev 16.82, HV; LSG-0266 PALMETTO: N 771292.30, E 916405.72, elev 22.8, HV; LSG-0267 OLD LINE: N 764903.50, E 928882.26, elev 15.5, HV; LSG-0268 PINEY: N 777836.83, E 916414.27, elev 27.4, HV. Coordinates can differ by 0.01 ft through rounding.
   - The work **agrees**
5. Five elevation-only marks, with hand-held positions (±10 m) given to the whole foot: LSG-0061 WB 12 RESET: N 772823, E 924254, elev 22.14, V; LSG-0062 WB 13: N 770528, E 924230, elev 20.39, V; LSG-0063 WB 14: N 767699, E 924278, elev 19.81, V; LSG-0065 WB 16: N 765999, E 929031, elev 16.36, V; LSG-0131 BM 17: N 762625, E 929119, elev 14.61, V.
   - The work **agrees**
6. Combined factors (grid scale x 6,372,000/(6,372,000 + ellipsoid height)): LSG-0117 0.99998640, LSG-0118 0.99998152, LSG-0203 0.99998403, LSG-0204 0.99998422, LSG-0241 0.99998808, LSG-0266 0.99998144, LSG-0267 0.99998941, LSG-0268 0.99998122. None is given for the elevation-only marks.
   - The work **agrees**
7. LSG-0063 WB 14 is issued but shown as not found at the April 8, 2025 visit, and LSG-0131 BM 17 is issued but shown as poor (cracked, settled headwall). Both statuses appear in the coordinate table and on the data sheets.
   - The work **agrees**
8. Superseded NAD 83(1994), NAD 83(NSRS2007), NGVD 29 and earlier NAVD 88 values appear only under the superseded heading on the data sheets. WB 12 RESET, GRADE, PALMETTO, OLD LINE and PINEY have none.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
