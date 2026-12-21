# Catalog and document a new lidar delivery

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18260 of [Remote Sensing Scientists and Technologists](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/README.md)

> **O\*NET task:** Organize and maintain geospatial data and associated documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/18260-everyday-catalog-and-document-a-new-lidar-delivery/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Write metadata records for a hydropower company's new lidar, elevation and aerial photo datasets, and update its data catalog to add them and retire older ones. |
|:---|:---|
| Employer (invented) | Soucook River Hydro, LLC, Manchester, NH |
| To hand over | Three FGDC metadata records (XML) and updated data catalog (Excel workbook) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Jean,
>
> Stark Ledge 2026 is in the catalog, and the three metadata records are done.
>
> **Before Friday:** all three datasets are Restricted because their footprints take in the dam. Folake's consultant needs a signed NDA and your approval before the data go out. I saw neither in what you sent.
>
> | Dataset ID | Supersedes | Our accuracy result (95%) |
> |---|---|---|
> | SLG-2026-LPC-02 | SLG-2018-LPC-01, pilot LPC-01 | NVA 0.063 m (0.207 ft), VVA 0.105 m (0.344 ft) |
> | SLG-2026-DEM-02 | SLG-2018-DEM-01, pilot DEM-01 | NVA 0.082 m (0.268 ft), VVA 0.123 m (0.404 ft) |
> | SLG-2026-ORT-03 | SLG-2018-ORT-01, pilot ORT-01 | Horizontal 0.130 m (0.427 ft) |
>
> - **Numbering:** the ortho is 03 because the May drone ortho already holds 02.
> - **Older datasets:** the three 2018 sets are now Superseded and the three pilots Retired, all dated October 14. The 2021 and May 2026 drone orthos and the 2022 drone lidar and DEM stay Active, because each is finer than the new data.
> - **Change Log:** it has nine new lines, one for each row added or changed.
> - **Accuracy:** I ran the statistics from Joe's check points after Deepa had accepted the delivery. They use 24 NVA and 14 VVA points for the lidar and DEM, and 15 photo-identifiable points for the ortho. Our errors are somewhat larger than the vendor's, and the records carry ours.
>
> **For the consultant, also in the DEM record:**
> - Pool cells hold the water surface (371.5 ft on the flight days), not the river bed.
> - Ground returns are thin under softwood in two south-shore tiles, 09500_02450 and 09525_02475.
>
> **Please check:**
> - **Finish date:** I used October 19, the date of your email, with initials SF. My computer's clock reads December 11, so I did not rely on it. If you want a different date, change it in the Metadata Date column, the Change Log, and each XML (`metd` and the last process step).
> - **Supporting files:** breaklines go with the DEM, as the standard says. It doesn't say where files shared by all three products go, so I put the tile index, flight lines, control and vendor report with the point cloud. The other two records point there.
> - **Ortho and the bridge fix:** by the report's dates, the ortho was rectified to the DEM before the Depot Road bridge tiles were rebuilt, and it was not redone. The vendor corrected the bridge deck by hand. The ortho record says so.
>
> Deepa can now move the files from intake. The paths in the records won't work until she does.
>
> Files are in output/:
> - SLG-2026-LPC-02.xml
> - SLG-2026-DEM-02.xml
> - SLG-2026-ORT-03.xml
> - SRH_RS_Catalog.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The accuracy figures, tile counts, sizes, map limits and dates match the source files. The right older datasets are replaced or retired, the house wording is exact, and the change log is complete. It can go out Friday.
- **Nothing** (counts). The catalog rows, retired and replaced datasets, change log and three records follow the house standard. I recalculated the accuracy figures, sizes, counts and map limits from the source files, and they match.
- **Nothing**. The three records and the catalog follow the house standard. I recalculated the accuracy figures, sizes, map limits and counts and they match the source files. The right older datasets are replaced or kept, and the log is complete.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The three records and the updated catalog are ready to use. Dataset numbers, dates, sizes, map limits and accuracy figures all match the source files, and the right older datasets are marked as replaced. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Accuracy figures, tile counts, sizes, map limits and the choice of replaced datasets all match the source files and the house standard. | Every accuracy figure, footprint limit, file size and dataset number I recomputed from the source files matches, across both the records and the catalog. | Every accuracy figure, footprint, size and status decision checks out against the source files and follows the house standard. |
| What holds it back | It comes without a covering note explaining why some older Stark Ledge datasets stay active, so the manager must work that out. | No cover note explains the replacement decisions, and the retired pilot rows still carry the stale note "Replace with final". | It comes with no short note explaining which older datasets stayed active and why, so Jean must work that out from the catalog. |
| Why this grade | I recalculated the accuracy results, sizes and limits and all matched. The right old datasets were replaced, the bridge rework is documented and the log is complete. Most professionals would slip somewhere in this much detail. | All three records and the catalog follow the house standard closely. The accuracy statistics are right, the correct older datasets are retired or replaced, and the bridge rework is documented. It could go to the consultant unchanged. | The three records and catalog can be used as they stand. Accuracy was correctly computed from the company's own check points, the right older datasets were replaced, and traps like the next unused ID number were avoided. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed accuracy from the check-point CSV under RS-STD-04 section 8. LPC: RMSEz 0.106 ft, NVA 0.063 m, VVA 0.105 m. DEM: RMSEz 0.137 ft, NVA 0.082 m, VVA 0.123 m. All match the records, with 24 NVA and 14 VVA points.
- Recomputed orthoimagery accuracy from the 15 photo-identifiable points: RMSEx 0.162 ft, RMSEy 0.186 ft, RMSEr 0.246 ft, 0.130 m at 95%. All match.
- Summed the manifest: 50, 50 and 24 data tiles; 3.561, 0.313 and 10.067 GB. Catalog GB and XML transfer sizes in MB match.
- Point count of 616,966,217 matches the manifest, and the seven class counts add up to it.
- Took outer limits from the tile index for each product. The lidar/DEM and the smaller orthoimagery bounds match the catalog and XML to four places.
- Checked Dataset IDs. LPC-02, DEM-02 and ORT-03 are the next unused numbers, because ORT-02 is already the in-house UAS dataset.
- Tested supersession by product, footprint and resolution. Only the three 2018 datasets qualify. The 2021, 2022, 2024 and ORT-02 datasets correctly stay Active.
- Pilot rows are Retired with status date 2026-10-14, and the Supersedes and Superseded By links agree in both directions.
- Compared the input and submitted workbooks cell by cell. Only the expected rows changed, and original paths and retention dates are kept.
- Retention review dates (2041 for LPC and DEM, 2036 for ORT), Restricted access, storage paths, CRS, EPSG and geoid follow the standard and file headers.
- The Change Log has nine new lines, one for each row added or changed, with initials and date.
- The stored Holdings values agree with totals recomputed from the Catalog: SLG 9 datasets and 25.0 GB; superseded and retired 62.9 GB.
- All three XML files are well formed, with elements in FGDC order. House-required sections, fixed wording, contacts and cross references are present.
- Checked lineage dates, sensors, flight lines, software, the DEM rework on 5-6 October and the recheck on 13 October against the vendor report and the emails. No conflicts found.

Inspector 2:

- Recomputed check-point accuracy: LPC RMSEz 0.106 ft, NVA 0.063 m, VVA 0.105 m. DEM RMSEz 0.137 ft, NVA 0.082 m, VVA 0.123 m. Both use 24 NVA and 14 VVA points. All match the records.
- Recomputed orthoimagery accuracy on the 15 photo-identifiable points: RMSEx 0.162 ft, RMSEy 0.186 ft, RMSEr 0.246 ft, 95% horizontal accuracy 0.130 m. Matches the record.
- Summed the manifest: 50 LPC, 50 DEM and 24 ORT tiles; 3.6, 0.3 and 10.1 GB; 3561, 313 and 10067 MB; 616,966,217 points. All match.
- Derived bounding limits from the tile index and spot-checked corners by reprojecting EPSG 6525. Both footprints match the catalog and XML to four places.
- Dataset IDs: LPC-02, DEM-02 and ORT-03 are the correct next numbers, since ORT-02 is taken by the UAS flight.
- Supersession: the three 2018 rows meet the footprint and resolution tests. The finer 2021, 2022 and 2026 UAS datasets correctly stay Active. The pilot rows are Retired with links in both directions.
- Compared the catalog with the input cell by cell: only the six status rows, three new rows and nine Change Log lines changed. Retention dates and paths on old rows are kept.
- Retention (2041, 2041, 2036), Restricted access, status date 2026-10-14, CRS, geoid, sensors and flight dates all follow RS-STD-04 and the vendor report.
- Holdings formulas recalculated: SLG 9 datasets, 25.0 GB; total 47 datasets, 294.0 GB. No errors.
- All three XML files are well formed and UTF-8. Element order was read against the FGDC standard and is correct. Every srcused value resolves to a listed source.
- Fixed access, use and liability wording and all contact blocks match the standard and the 2018 pattern exactly.
- Lineage dates, the DEL-02 bridge rework, class codes, nodata value, rows, columns and bands, and the known limits match the vendor report and header dumps.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
