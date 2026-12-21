# Catalog and document a new lidar delivery

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18260

> **O\*NET task:** Organize and maintain geospatial data and associated documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write metadata records for a hydropower company's new lidar, elevation and aerial photo datasets, and update its data catalog to add them and retire older ones. |
|:---|:---|
| Employer (invented) | Soucook River Hydro, LLC, Manchester, NH |
| To hand over | Three FGDC metadata records (XML) and updated data catalog (Excel workbook) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jean Gomez <jgomez@soucookhydro.com>  
> **To:** Sean Friedman <sfriedman@soucookhydro.com>  
> **Date:** Monday, October 19, 2026, 8:12 AM  
> **Subject:** FW: Stark Ledge 2026 lidar and ortho accepted
>
> Sean,
>
> Stark Ledge is accepted. Please get it into the catalog.
>
> I need:
>
> 1. Three metadata records, one each for the point cloud, DEM and orthoimagery. FGDC XML, named by Dataset ID.
> 2. SRH_RS_Catalog.xlsx, updated. Add the three new rows, retire the June pilot rows, sort out which older Stark Ledge datasets this replaces, and fill in the Change Log.
>
> Follow RS-STD-04. The 2018 DEM record is attached as a pattern. Put your own initials and finish date on everything.
>
> Due end of day Thursday, October 22. Folake's dam safety group hands the data to their inundation consultant on Friday, and the records go with it.
>
> Jean
>
> ---------- Forwarded message ----------  
> **From:** Deepa Parker <dparker@soucookhydro.com>  
> **To:** Jean Gomez  
> **Cc:** Folake Burton; Joe Tidwell  
> **Date:** Wednesday, October 14, 2026, 3:40 PM  
> **Subject:** Stark Ledge 2026 lidar and ortho accepted
>
> Jean,
>
> I accepted the Mink Brook delivery today, all three products. Every tile on the manifest is here, checksums match, and edges and headers are clean. The three DEM tiles at the Depot Road bridge came back fixed on October 6, and I rechecked them on the 13th.
>
> Joe's crew shot our check points by RTK on May 5 and 6. I have pulled the point cloud, DEM and ortho values at each one into the CSV. I have not run the statistics.
>
> The manifest lists the files as they now stand. The data are still in intake. I will move them to the archive paths once the Dataset IDs are in the catalog.
>
> Deepa
>
> **Attachments:** SRH_RS_Catalog.xlsx, RS-STD-04_Cataloging_and_Metadata_Rev6.docx, SLG-2018-DEM-01.xml, SLG2026_Final_Project_Report.pdf, SLG2026_vendor_manifest.csv, slg2026_tile_index.geojson, slg2026_header_dumps.txt, SLG2026_SRH_check_points.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RS-STD-04\_Cataloging\_and\_Metadata\_Rev6.docx](inputs/RS-STD-04_Cataloging_and_Metadata_Rev6.docx) · Word document, 41 KB
- [SLG-2018-DEM-01.xml](inputs/SLG-2018-DEM-01.xml) · XML, 13 KB
- [SLG2026\_Final\_Project\_Report.pdf](inputs/SLG2026_Final_Project_Report.pdf) · PDF, 181 KB
- [SLG2026\_SRH\_check\_points.csv](inputs/SLG2026_SRH_check_points.csv) · CSV table, 3 KB
- [SLG2026\_vendor\_manifest.csv](inputs/SLG2026_vendor_manifest.csv) · CSV table, 16 KB
- [SRH\_RS\_Catalog.xlsx](inputs/SRH_RS_Catalog.xlsx) · Excel workbook, 28 KB
- [slg2026\_header\_dumps.txt](inputs/slg2026_header_dumps.txt) · text, 8 KB
- [slg2026\_tile\_index.geojson](inputs/slg2026_tile_index.geojson) · map data, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SLG-2026-DEM-02.xml](output/SLG-2026-DEM-02.xml) · XML, 17 KB
- [SLG-2026-LPC-02.xml](output/SLG-2026-LPC-02.xml) · XML, 18 KB
- [SLG-2026-ORT-03.xml](output/SLG-2026-ORT-03.xml) · XML, 16 KB
- [SRH\_RS\_Catalog.xlsx](output/SRH_RS_Catalog.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jean,
>
> The three Stark Ledge metadata records and the updated catalog are done.
>
> **New datasets**
>
> The June pilot and the May drone ortho had already used the earlier 2026 numbers.
>
> | Dataset | Tiles | Size | Our accuracy result, 95% confidence |
> |---|---|---|---|
> | SLG-2026-LPC-02 (point cloud) | 50 | 3.6 GB | NVA 0.063 m (0.207 ft) |
> | SLG-2026-DEM-02 (DEM) | 50 | 0.3 GB | NVA 0.082 m (0.268 ft) |
> | SLG-2026-ORT-03 (orthoimagery) | 24 | 10.1 GB | Horizontal 0.130 m (0.427 ft) |
>
> All three are Active, accepted October 14, and Restricted because they cover the dam.
>
> **Older datasets**
> - **Retired:** the three pilot rows (LPC-01, DEM-01, ORT-01 of 2026).
> - **Superseded:** the 2018 point cloud, DEM and ortho. Each one falls inside the new footprint by the catalog limits and is coarser.
> - **Still Active:** the 2021, 2022 and May 2026 drone datasets, because they are finer than this delivery. The 2022 bathymetry and 2024 thermal stay too, as different products.
> - **Change Log:** nine new lines.
>
> **Before Friday**
> 1. **Release:** the standard requires a signed NDA and your approval before Restricted data leaves SRH. I saw neither in what I was sent, so please confirm with Folake.
> 2. **Accuracy:** Deepa accepted the data before anyone ran the check point statistics. Our errors are larger than Mink Brook's on all three products; for the DEM, NVA is 0.268 ft against their 0.184 ft. I had no contract limits to test against, so please check the results against the PO.
> 3. **Bridge tiles:** the consultant needs the October 6 versions of 09550_02525, 09575_02500 and 09575_02525. The first versions still had part of the Depot Road bridge deck in the surface.
> 4. **No bathymetry:** the DEM holds the flat water surface, not the river bed. The record says so.
> 5. **Files not moved yet:** the records give the archive paths, but the data are still in intake. Deepa can move them now that the IDs exist.
>
> **Please check**
> - **Finish date:** I used October 19, the date of your request, with initials SF. My computer's clock shows a later date, December 11. If you want a different finish date, change it in the catalog's Metadata Date, the new Change Log lines, and each XML record (`metd` and the last process step).
> - **Supporting files:** the breaklines are listed with the DEM. I listed the tile index, flight lines, control, vendor report and check points with the point cloud, since the standard doesn't say where shared files go. Deepa should file them that way.
>
> Files are in /work/output:
> - SLG-2026-LPC-02.xml
> - SLG-2026-DEM-02.xml
> - SLG-2026-ORT-03.xml
> - SRH_RS_Catalog.xlsx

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

- **Nothing**. Recalculated accuracy figures, sizes, map limits and point counts all match the source files. The right older datasets are retired or replaced, the change log is complete, and the three records follow the house standard.
- **Nothing** (counts). The accuracy figures, sizes, map limits, dates and numbering all match the source files when recalculated. The right older datasets are replaced, the others stay current, and the records follow the house standard.
- **Nothing**. All three records and the catalog follow the house standard. I recalculated the accuracy figures, file sizes, map limits and point counts, and they match. The right older datasets are retired or replaced, and the change log is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The three metadata records and the updated catalog are complete and follow the house standard. Dataset IDs, dates, map limits, sizes, accuracy figures and replaced datasets all match the source files. No mistakes were found, and the records are ready to go with the data.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Accuracy figures, tile extents, file sizes and replacement decisions all match the source files and the house standard when recalculated. | Every accuracy figure, footprint, size, ID and superseded status recomputes correctly from the source files and follows the house standard. | Every figure I recomputed, including accuracy statistics, coordinate limits and file sizes, matches the source files, and the right older datasets are superseded. |
| What holds it back | It comes with no short note telling the manager which older datasets stayed active and why. | It comes with no short cover note telling Jean which older datasets stayed active and why. | No covering note tells Jean which judgment calls were made or reminds her that Friday's release needs a signed non-disclosure agreement. |
| Why this grade | All three records and the catalog update are complete, follow the house rules and agree with each other. Recalculated accuracy figures matched, and it avoided the easy errors over ID numbers, flight dates and finer drone datasets. | All three records and the catalog can be used as they stand. The usual traps were avoided: used ID numbers, the smaller image area, our own accuracy tests, and finer drone datasets kept active. Most professionals would slip somewhere. | The three records and the catalog follow the house standard closely, avoid the traps in the source files, and can go out Friday without correction. Most professionals would slip on at least one detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The accuracy figures, sizes, limits and dates match the source files. The right older datasets are retired or replaced, and the three records follow the house standard. The message flags the release approval the manager must give.
- **Nothing** (counts). The three records and the catalog follow the house standard. ID numbers, map limits, file sizes, accuracy figures and replaced datasets all matched when recalculated from the source files. The message clearly flags the approvals needed before release.
- **Nothing**. The dataset numbers, sizes, map limits, accuracy figures and decisions on older datasets all match the source files and house rules. The three records are complete, and the message flags the release approval and date assumption clearly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The three metadata records and the updated catalog follow the company standard, and their IDs, dates, sizes, map limits, accuracy figures and replacement decisions match the source files. No mistakes were found, and the message flags the release approval needed before Friday.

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
| What it does best | Every ID, accuracy figure, footprint, file size and replacement decision follows the house standard and matches the source files when recalculated. | IDs, footprints, accuracy statistics and replacement decisions all match the source files and the house standard, with every catalog link made in both directions. | Every accuracy figure, footprint limit, file size, dataset number and status change checks out against the source files and the house standard. |
| What holds it back | The finish date was assumed to be the request date, so Jean must confirm it or change it in several places. | The finish date is assumed from the request date, so Jean must confirm it or change it in several places. | The finish date is assumed to be the request date, so Sean must confirm it or edit it in several places. |
| Why this grade | The records and catalog can be used as delivered. Recalculated figures match, older datasets are sorted correctly, and the note warns about the release agreement, weaker accuracy results and replaced tiles before Friday's handover. | I recalculated the accuracy figures, sizes and counts and they hold. It avoids the numbering and replacement traps, follows the standard closely, and warns about release approval and corrected bridge tiles before Friday's handover. | The records and catalog can be used as delivered. It avoided the numbering, replacement and accuracy traps that catch many professionals, and warned about the confidentiality approval and bridge tiles before Friday's handover. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed RMSEz, NVA and VVA for the LPC (0.032/0.063/0.105 m) and DEM (0.042/0.082/0.123 m) from the check point CSV, 24 NVA and 14 VVA points: all match, in meters and feet
- Recomputed ortho RMSEx/y/r (0.049/0.057/0.075 m) and 95% horizontal accuracy (0.130 m) from the 15 photo-identifiable points: match
- Summed the manifest: 50/50/24 tiles, 3.6/0.3/10.1 GB, 3561/313/10067 MB, 616,966,217 points, 11.2 and 5.4 sq mi: all match; class counts add up to the total
- Took bounding limits from the tile index for each product: all west/east/south/north values match in the catalog and the XML
- Dataset IDs: LPC-02, DEM-02 and ORT-03 are the next unused numbers given the pilot rows and the May drone ortho: correct
- Supersession: the 2018 LPC, DEM and ORT limits all fall inside the new footprints at coarser resolution, so Superseded is right; the finer 2021, 2022 and May 2026 sets correctly stay Active
- Compared the catalog cell by cell with the original: only Status, Status Date and Superseded By changed on six old rows; three rows and nine log lines added; retention dates, paths and access correct
- Holdings formulas unchanged and recalculated totals correct (SLG 9 datasets, 25.0 GB; total 47 datasets, 294.0 GB; superseded/retired 62.9 GB); filter range extended to the new rows
- XML: all three files well formed, UTF-8, elements in FGDC order; fixed wording and contact blocks identical to the 2018 pattern
- CRS parameters, EPSG, geoid, nodata, rows/columns/bands, LAS version and class codes checked against the header dumps and vendor report: match
- Lineage dates, flight dates, the redelivered bridge tiles, cloud cover, known limits, cross references and supporting files checked against the report and emails: match
- Message claims (vendor comparison, NDA requirement, bridge tiles, files still in intake, assumed October 19 finish date) checked: supported by the files or openly disclosed

Inspector 2:

- Recomputed point cloud accuracy from the check point CSV (24 NVA, 14 VVA): RMSEz 0.106 ft, NVA 0.207 ft / 0.063 m, VVA 0.3435 ft / 0.105 m. The record matches.
- Recomputed DEM accuracy: RMSEz 0.137 ft, NVA 0.268 ft / 0.082 m, VVA 0.4035 ft / 0.123 m. The record matches.
- Recomputed ortho accuracy on the 15 photo-identifiable points: RMSEx 0.162, RMSEy 0.186, RMSEr 0.246 ft, 95% 0.427 ft / 0.130 m. The record matches.
- Summed the manifest: 50/50/24 tiles; 3561/313/10067 MB; 3.6/0.3/10.1 GB; 616,966,217 points; 11.2 and 5.4 sq mi. All match the rows, records and message.
- Reprojected the manifest tile corners from EPSG 6525 to NAD83: LPC and DEM limits -71.8232/-71.7201/43.1653/43.2271, ORT limits -71.8138/-71.7295/43.1721/43.2202. Catalog and XML match.
- Dataset IDs: LPC-02, DEM-02 and ORT-03 are the next unused numbers, and all 67 catalog IDs are unique.
- Supersession: the 2018 LPC, DEM and ORT fall inside the new limits at coarser resolution, so Superseded is right. The finer 2021, 2022 and May 2026 sets correctly stay Active.
- Pilot rows are Retired with status date 14 October 2026, with links in both directions and original paths and retention dates kept.
- Access and retention: the dam falls inside all three footprints, so Restricted is right. Retention dates of 2041, 2041 and 2036 follow the Codes tab.
- Compared the original and submitted catalog cell by cell: only the six status rows, three new rows and nine Change Log lines changed. Formats and validation are intact.
- Holdings formulas are intact, and the stored totals agree with my recount (SLG 9 datasets, 25.0 GB; superseded/retired 62.9 GB).
- All three XML files are well formed, UTF-8, and valid against the FGDC-STD-001-1998 DTD.
- Access, use and liability wording match RS-STD-04 exactly. Contact details and titles match the standard and the catalog.
- Checked lineage dates, sensor, flight and processing details, class codes and counts, bridge tile rework, nodata, band order and raster sizes against the vendor report and header dumps. No discrepancies found.
- Checked the message's claims (NDA and approval, errors larger than the vendor's, October 6 bridge tiles, no bathymetry, files still in intake, assumed finish date) against the files. All are supported or openly flagged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New Dataset IDs: SLG-2026-LPC-02, SLG-2026-DEM-02 and SLG-2026-ORT-03. The June pilot already used -01 for each product and the May 2026 UAS ortho used ORT-02; IDs are never reused.
   - The work **agrees**
2. Collection dates: LPC and DEM 2026-04-14 to 2026-04-16; ortho 2026-04-16 to 2026-04-21 (two lines reflown). Publication and status date 2026-10-14 for all three. EPSG 6525; NAVD88 with GEOID18 for LPC and DEM, n/a for ortho.
   - The work **agrees**
3. File count and size from the manifest, data tiles only: LPC 50 tiles, 3.6 GB, 616,966,217 points; DEM 50 tiles, 0.3 GB (313 MB); ortho 24 tiles, 10.1 GB.
   - The work **agrees**
4. Limits W/E/S/N from the tile index: LPC and DEM -71.8232, -71.7201, 43.1653, 43.2271; ortho (smaller footprint) -71.8138, -71.7295, 43.1721, 43.2202.
   - The work **agrees**
5. Accuracy from SRH check points, not the vendor table. LPC (24 NVA, 14 VVA): RMSEz 0.106 ft / 0.032 m, NVA 0.207 ft / 0.063 m, VVA 0.343 ft / 0.105 m. DEM: RMSEz 0.137 ft / 0.042 m, NVA 0.268 ft / 0.082 m, VVA 0.403 ft / 0.123 m (feet values sit on a rounding edge, 0.3435 and 0.4035).
   - The work **agrees**
6. Ortho accuracy, 15 photo-identifiable points: RMSEx 0.162 ft, RMSEy 0.186 ft, RMSEr 0.246 ft / 0.075 m, 95% horizontal 0.427 ft / 0.130 m (1.7308 x RMSEr).
   - The work **agrees**
7. Succession: SLG-2018-LPC-01, SLG-2018-DEM-01 and SLG-2018-ORT-01 become Superseded; SLG-2026-LPC-01, -DEM-01 and -ORT-01 become Retired; all dated 2026-10-14 with Superseded By filled. SLG-2021-ORT-01, SLG-2022-LPC-01, SLG-2022-DEM-01 and SLG-2026-ORT-02 stay Active because they are finer or denser; BTH and TIR are other products; 2011 rows are already superseded. Change Log gains nine lines (3 added, 6 changed).
   - The work **agrees**
8. Access Restricted for all three (footprints contain the dam at 43.2115, -71.7380). Retention review 2041-12-31 for LPC and DEM (15 yr), 2036-12-31 for ortho (10 yr).
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/18260-catalog-and-document-a-new-lidar-delivery/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/18260-update-a-reservoir-data-catalog-and-metadata/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
