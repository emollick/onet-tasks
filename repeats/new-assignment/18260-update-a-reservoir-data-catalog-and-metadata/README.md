# Update a reservoir data catalog and metadata

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18260 of [Remote Sensing Scientists and Technologists](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/README.md)

> **O\*NET task:** Organize and maintain geospatial data and associated documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/19-science/19-2099.01-remote-sensing-scientists-and-technologists/18260-everyday-catalog-and-document-a-new-lidar-delivery/README.md).

| What was asked | Bring a water authority's reservoir survey data catalog up to date against the archive drive and write metadata records for five new 2026 datasets. |
|:---|:---|
| Employer (invented) | Blue Wall Hydrographic, LLC, Greenville, SC |
| To hand over | Excel data catalog and five XML metadata records |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **To:** Alexis Jacobs, Blue Wall Hydrographic  
> **From:** Wanda Kealoha, GIS and Records Coordinator, Oolenoy Valley Water Authority  
> **Date:** Thursday, October 15, 2026  
> **Subject:** Reservoir archive: catalog update and 2026 metadata
>
> Alexis,
>
> The 2026 Laurel Shoals data are on the archive drive, so it is time for the catalog and metadata update under our contract. I load everything to our GIS portal on Monday, October 26, and need the files from you by Friday, October 23.
>
> Please send:
>
> 1. **The Reservoir Data Catalog, updated (.xlsx).** Start from the February 2024 file and keep the same tabs and columns. Add a row for every dataset on the drive that does not have one. Check each existing row against the drive and correct what no longer matches, including status. Put your edits in the Change Log tab with your initials. Name the file OVWA_Reservoir_Data_Catalog_2026-10.xlsx.
>
> 2. **A metadata record for each of the five 2026 datasets (.xml).** One file per dataset, named as the standard says.
>
> The catalog has not been touched since Sven Phillips left. The two post-Helene surveys from fall 2024 went onto the drive after that and were never entered. Their metadata records are done and need no changes.
>
> Revision 3 of our data standard applies to all of it. The portal reads the catalog and the records directly, so the values in the two have to agree.
>
> Attached:
>
> - Data standard, Rev. 3
> - Catalog, February 2024
> - Dwight Stephens's file listing and header dump of the drive, both run October 14
> - Your 2026 survey report
> - Metadata records for the 2023 DEM and the two 2024 surveys. The 2023 one loaded cleanly, so use it as the pattern.
>
> Please do not rename or move anything on the drive. I only need the catalog and the five records.
>
> Thank you,
>
> Wanda Kealoha  
> GIS and Records Coordinator  
> Oolenoy Valley Water Authority  
> 864-555-0142

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LSR\_2023\_BATHYDEM\_v01.xml](inputs/LSR_2023_BATHYDEM_v01.xml) · XML, 10 KB
- [LSR\_2024\_BATHYPTS\_v01.xml](inputs/LSR_2024_BATHYPTS_v01.xml) · XML, 9 KB
- [LSR\_2024\_ORTHO\_v01.xml](inputs/LSR_2024_ORTHO_v01.xml) · XML, 8 KB
- [LSR\_2026\_Survey\_Report.docx](inputs/LSR_2026_Survey_Report.docx) · Word document, 142 KB
- [OVWA\_Reservoir\_Data\_Catalog\_2024-02.xlsx](inputs/OVWA_Reservoir_Data_Catalog_2024-02.xlsx) · Excel workbook, 14 KB
- [OVWA\_Reservoir\_Geospatial\_Data\_Standard\_Rev3.pdf](inputs/OVWA_Reservoir_Geospatial_Data_Standard_Rev3.pdf) · PDF, 100 KB
- [archive\_file\_listing\_2026-10-14.csv](inputs/archive_file_listing_2026-10-14.csv) · CSV table, 23 KB
- [archive\_headers\_2026-10-14.txt](inputs/archive_headers_2026-10-14.txt) · text, 49 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LSR\_2026\_BATHYDEM\_v01.xml](output/LSR_2026_BATHYDEM_v01.xml) · XML, 11 KB
- [LSR\_2026\_BATHYPTS\_v01.xml](output/LSR_2026_BATHYPTS_v01.xml) · XML, 9 KB
- [LSR\_2026\_CONTOUR\_v01.xml](output/LSR_2026_CONTOUR_v01.xml) · XML, 12 KB
- [LSR\_2026\_LIDAR\_v01.xml](output/LSR_2026_LIDAR_v01.xml) · XML, 11 KB
- [LSR\_2026\_ORTHO\_v01.xml](output/LSR_2026_ORTHO_v01.xml) · XML, 9 KB
- [OVWA\_Reservoir\_Data\_Catalog\_2026-10.xlsx](output/OVWA_Reservoir_Data_Catalog_2026-10.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders did not see it.

> Wanda,
>
> The updated catalog and the five 2026 metadata records are ready. The catalog now has 31 rows, one for each dataset folder on the drive. I checked every row against Dwight's October 14 listing and headers. The five records parse without errors and agree with their catalog rows. I could not test them in your portal.
>
> **Rows added (OV-025 to OV-031)**
> - The two 2024 post-Helene surveys are entered as Event.
> - The five 2026 datasets are entered as Current.
>
> **Existing rows corrected (31 field changes, all in the Change Log as AJ)**
>
> | Dataset | Correction |
> |---|---|
> | Four 2023 Laurel Shoals datasets and the 2020 lidar | Now Superseded by the 2026 datasets |
> | 2012 Doddies Creek DEM | Now Superseded by the 2022 DEM; missed in the 2022 update |
> | Four 2009 datasets | Folder is `LSR/2009`, not `LSR/old_2009` |
> | 2009 DEM | Heights are NGVD 29 in US survey feet, not NAVD 88 in international feet |
> | 2015 orthoimagery | UTM zone 17N in meters with 0.3 m pixels, not State Plane feet |
> | 2015 lidar | Now LAZ, 204.9 MB |
> | 2020 orthoimagery | Now COG, 23 files, 500.2 MB |
> | 2018 Doddies Creek lidar | West and East were swapped |
> | 2022 Doddies Creek orthoimagery | North had two digits transposed |
> | 2012 Doddies Creek soundings | MetadataFile is now "None" |
>
> **Before you load on October 26**
> 1. **Missing record:** there is no metadata record on the drive for the 2012 Doddies Creek soundings. Do you have a copy? If not, the dataset needs a new one.
> 2. **Older records may not match the catalog:** the records for the 2015 lidar and 2020 orthoimagery are older than the files now on the drive, so their format and size are probably out of date. Those for the 2009 DEM, 2015 orthoimagery, 2018 Doddies Creek lidar and 2022 Doddies Creek orthoimagery could carry the same errors I fixed in the catalog. I did not have any of these six records. Please send them if you want them checked.
> 3. **2026 records are not on the drive yet:** the catalog already lists their file names, so each one needs to go into its dataset folder.
>
> **Choices to check**
> - The log entries and the records' written date are October 15, 2026.
> - The contour record gives coordinate resolution as 0.1 ft. I inferred that from the header extents, because the survey report does not state it.
> - I widened three Change Log columns so the paths can be read. The tabs and columns are otherwise unchanged.
>
> Alexis
>
> Files are in /work/output:
> - OVWA_Reservoir_Data_Catalog_2026-10.xlsx
> - LSR_2026_LIDAR_v01.xml
> - LSR_2026_BATHYPTS_v01.xml
> - LSR_2026_BATHYDEM_v01.xml
> - LSR_2026_CONTOUR_v01.xml
> - LSR_2026_ORTHO_v01.xml

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 31 catalog rows match the drive listing and file headers, every correction is logged, and the five new records open cleanly, follow the standard and agree with the catalog. It can be loaded as delivered.
- **Nothing** (counts). Every folder on the drive has a catalog row, the old errors are corrected and logged, and file counts, sizes and map extents match the drive. The five new records open cleanly and agree with the catalog.
- **Nothing**. Every catalog row matches the drive listing and file headers, old errors are corrected and logged, all seven missing datasets are added, and the five new records open cleanly and agree with the catalog.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The catalog now matches the archive drive row by row, with every correction logged, and the five 2026 metadata records open cleanly and agree with it. Checked against the file listing, headers, survey report and data standard, nothing was found wrong.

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
| What it does best | Every catalog row matches the drive's files and headers, including old hidden errors, and each fix is logged with its basis. | Every catalog row matches the drive's headers and file listing, including hidden old errors such as a wrong height datum, swapped longitudes and transposed digits. | It finds and logs every mismatch between the old catalog and the drive, including subtle ones, and the five records agree with the catalog. |
| What holds it back | No cover note points Wanda to the notable finds, such as the 2012 soundings folder having no metadata record. | No short cover note points Wanda to oddities, such as the 2012 soundings folder that has no metadata record. | No cover note tells Wanda that one 2012 dataset has no metadata record; she must find it in the Change Log. |
| Why this grade | All 31 datasets are listed correctly, old mistakes were found and logged, and the five new records open cleanly and agree with the catalog. Most professionals would miss at least one of these buried errors. | All 31 rows check out against the drive, each correction is logged with its reason, and the five records open cleanly and agree with the catalog. Most professionals would miss at least one buried error. | Every file count, size and map extent I checked matches the drive. Hidden old errors were corrected and logged one by one, and the five records open cleanly and follow the standard. Most professionals would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the file count, size in MB, storage path, record presence and extent of all 31 dataset folders from the listing and headers: every catalog row matches
- Compared EPSG code, units, vertical datum, format and resolution with the headers for all 31 rows: all match, including the corrected OV-002, OV-007, OV-008 and OV-015
- Recomputed the geographic extents from projected corners: the header values hold, and the OV-009 West/East swap and the OV-019 North typo are fixed
- Checked Status and SupersededBy against section 4 of the standard: one Current per reservoir and type, the 2024 surveys are Event, and the missed DCR 2012 DEM is corrected
- Checked new ID order (CollStart, then DatasetName) for OV-025 to OV-031: correct
- Diffed the old and new catalog: 31 changed fields match 31 change log lines by AJ, plus 7 'Row added' lines. Earlier log lines are unchanged
- Ran xmllint on the five XML files: all are well formed, and the element order follows the supplied pattern records
- Compared record titles, dates, extents, formats and sizes with the catalog rows: all agree
- Checked RMSE values, check counts and feet to meter conversions against the survey report: 0.073, 0.064, 0.034, 0.067, 0.088 and 0.152 are all right
- Checked process steps and dates, source entries, row, column, point and line counts, lidar classes and contour attributes against the report and headers: all correct
- Checked access, use and liability wording and the keywords by type against section 7: correct
- Looked at workbook tabs, columns, number formats, drop-down lists and sample page images: kept and readable

Inspector 2:

- Dataset coverage: all 31 folders on the drive have exactly one catalog row. Tabs, columns, Codes tab and earlier log lines are unchanged.
- FileCount, SizeMB, StoragePath and MetadataFile recomputed from the file listing for all 31 rows: all match. The five 2026 records are not on the drive yet because they are part of this delivery.
- Extents, EPSG codes, units, vertical datum, resolution and format compared with the header dump for all rows: all match. This includes the corrections to OV-002, 007, 008, 009, 015 and 019.
- Status and SupersededBy checked against section 4: one Current dataset per reservoir and type, 2024 surveys set to Event, and the missed 2012 DCR DEM now Superseded.
- New CatalogIDs OV-025 to OV-031 follow CollStart then DatasetName order, as the standard requires.
- Change Log compared with a cell-by-cell diff of old and new catalogs: every changed field has one line with correct old and new values, and all seven new rows are logged as AJ.
- All five 2026 XML files parse, and their element layout follows the supplied pattern records.
- XML title, extent, size, format and dataset name compared with catalog rows by script, and dates and RMSE by reading: all agree.
- RMSE feet-to-meter conversions recalculated (0.24 to 0.073, 0.21 to 0.064, 0.11 to 0.034, 0.29 to 0.088, 0.5 to 0.152, 0.22 to 0.067): all correct.
- Process steps and dates, check counts, gaps, point and line counts, rows and columns, classes and contour attributes compared with the survey report and headers: all correct.
- Access, use and liability wording and keywords checked against section 7 for each type: correct.
- Page images reviewed: nothing unreadable that affects the data. Two long titles are only clipped by column width in print.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Final catalog has 31 rows: the 24 existing (OV-001 to OV-024) plus 7 new, one per dataset folder in the listing and header dump.
   - The work **agrees**
2. New IDs, by CollStart then DatasetName: OV-025 LSR\_2024\_ORTHO\_v01, OV-026 LSR\_2024\_BATHYPTS\_v01, OV-027 LSR\_2026\_BATHYDEM\_v01, OV-028 LSR\_2026\_CONTOUR\_v01, OV-029 LSR\_2026\_LIDAR\_v01, OV-030 LSR\_2026\_ORTHO\_v01, OV-031 LSR\_2026\_BATHYPTS\_v01. Both 2024 datasets have status Event and supersede nothing.
   - The work **agrees**
3. Corrections to existing rows from listing and headers: OV-001 to OV-004 StoragePath LSR/old\_2009/ to LSR/2009/; OV-002 NAVD88/GEOID03/ft to NGVD29/N/A/ftUS; OV-006 MetadataFile to None; OV-007 LAS to LAZ, 1177.4 to 204.9 MB; OV-008 EPSG 2273/ft/1 to 26917/m/0.3; OV-009 West and East were swapped (West -82.56580, East -82.54526); OV-015 GeoTIFF to COG, 84 to 23 files, 1388.6 to 500.2 MB; OV-019 North 34.96594 to 34.95694.
   - The work **agrees**
4. Status corrections: OV-005 DCR\_2012\_BATHYDEM\_v01 becomes Superseded by DCR\_2022\_BATHYDEM\_v01. OV-021, 022, 023, 024 (LSR 2023 DEM, contours, ortho, soundings) and OV-014 (LSR\_2020\_LIDAR\_v01) become Superseded by their LSR 2026 counterparts. Exactly one Current row per reservoir and type remains (10 in all).
   - The work **agrees**
5. Change Log gains 38 lines if one line is used per changed field: 31 field changes and 7 'Row added' lines. Earlier lines stay as they were. LastVerified is 2026-10-14 on every row and is not logged.
   - The work **agrees**
6. 2026 file counts and sizes from the listing: BATHYDEM 1 / 41.7 MB, CONTOUR 1 / 46.8 MB, LIDAR 23 / 1134.6 MB, ORTHO 23 / 1371.1 MB, BATHYPTS 1 / 206.9 MB. 2024: ORTHO 6 / 346.3 MB, BATHYPTS 1 / 26.6 MB.
   - The work **agrees**
7. 2026 dates: DEM and contours 2026-02-17 to 2026-03-24 (range of sources), lidar 02-17 to 02-18, ortho 02-19 to 03-02, soundings 03-09 to 03-24. Catalog RMSE in ft and XML value in m: lidar 0.11 / 0.034, soundings 0.21 / 0.064, DEM and contours 0.24 / 0.073 vertical; ortho 0.29 / 0.088 horizontal. Expected horizontal for elevation products: lidar 0.22 ft / 0.067 m, others 0.5 ft / 0.152 m.
   - The work **agrees**
8. Five XML records parse, follow CSDGM order and match catalog extents. Key values: pubdate 20260930; EPSG 6570 and 8228, GEOID18; DEM 5500 rows x 2900 columns; ortho mosaic 70000 rows x 40000 columns; contours 6,412 lines; lidar 231,948,617 points in classes 1, 2, 7, 9, 18, 20; soundings 35,214,886 points, class 40; the 11.4 acre interpolated area stated for DEM and contours; DEM sources are the 2026 lidar and soundings, contour source is the 2026 DEM; access Restricted for soundings, DEM and contours, Open for lidar and ortho.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
