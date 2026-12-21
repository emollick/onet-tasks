# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DM-04\_PMG\_database\_conventions.docx

[Open the file](inputs/DM-04_PMG_database_conventions.docx) · Word document, 40 KB

| **Document** | **Revision** | **Effective**   | **Written by** | **Approved by** |
|--------------|--------------|-----------------|----------------|-----------------|
| DM-04        | 3            | 3 November 2025 | Donald Schmidt | Cheryl Ramos    |

This procedure covers the SQLite database for the Puget Sound Milk and Growth Cohort (PMG), pmg_study.db. Column definitions, units, ranges and source fields are in the PMG data dictionary.

#### 1. Identifiers

| **Item**    | **Form**                                                                      | **Example** |
|-------------|-------------------------------------------------------------------------------|-------------|
| Participant | Site code, hyphen, four digits                                                | CR-0031     |
| Visit       | Participant and visit code (V01 week 2, V02 week 6, V03 week 12, V04 week 24) | CR-0031-V02 |
| Specimen    | Barcode, M and six digits. One specimen per visit.                            | M001207     |
| Aliquot     | Specimen and aliquot number                                                   | M001207-A3  |
| Load        | Data period, not the month the load is run                                    | L2026-04    |
| Query       | Data period and sequence number                                               | Q-202604-03 |

- An identifier that differs from the standard form only in case, spaces or a hyphen may be put into standard form and loaded.

- An identifier that is wrong in any other way is never corrected by us, even where the right one seems clear. Hold the record and open a query. Give the likely match in the query.

#### 2. Values

- Dates are stored as YYYY-MM-DD, times as HH:MM (24 hour), and run times as YYYY-MM-DD HH:MM.

- Missing is NULL. No -9, 999, blank text or "NA".

- Codes are the database codes in the codelist table, which also gives the REDCap and lab equivalents.

- infant_age_days is visit date minus date of birth. window_flag is IN for V01 at 10 to 21 days, V02 at 35 to 49, V03 at 70 to 98 and V04 at 147 to 189, limits included, and OUT otherwise. An OUT visit is kept and needs no query.

#### 3. Monthly load

Back up the database, then load in this order: query responses, participants, visits, specimens, aliquots, results. Each inserted row carries the load_id of the load that inserted it, and keeps it when later updated.

- REDCap. The export holds every complete form that was created, changed or re-saved in the period. REDCap is the source of record. Insert new records. Where an existing record differs, update it. Site corrections reach us only through the export, not from the query response.

- Receipt log. Receipt has one row per specimen and Storage one row per aliquot. A specimen links to the visit with the same participant and visit code, and its collection date must equal the visit date.

- Milk analyzer (HMA). Results are run on aliquot A1. All runs are kept. A run is valid when Remark is blank. The latest valid run has is_reported = 1 and every other run has 0. Instrument checks and controls are not loaded.

- An aliquot becomes USED when its first result is loaded. Its freezer, rack, box and position are then set to NULL, because the tube is not returned to its slot.

#### 4. Checks

| **Finding**                                                                                               | **What to do**                                                              |
|-----------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| Row identical in every field to another row in the same file                                              | Load once. Count the copy in rows_duplicate.                                |
| Value outside the hard range in the data dictionary                                                       | Load the record with that value NULL. Open a query.                         |
| Value outside the soft range only                                                                         | Load as received. Open a query.                                             |
| Infant weight, length or head circumference lower than at the previous visit                              | Load as received. Open a query.                                             |
| Visit date before the birth date or after the end of the period                                           | Hold the record. Open a query.                                              |
| Identifier with no match, or specimen that does not agree with its visit                                  | Hold the record. Open a query.                                              |
| Freezer position already taken by another aliquot                                                         | Load the new aliquot with no position (all four fields NULL). Open a query. |
| Milk recorded as collected, visit at least 14 days before the end of the period, and no specimen received | Open a query, unless one has already been raised for that visit.            |

- A record that depends on a held record is held too, under the same query. An aliquot waits for its specimen, and a result waits for its aliquot.

- Open one query for each underlying problem, however many records it touches.

- Held records go in held_record, one row per source row, with record_json holding the row as received. When the query is answered, insert the records, mark them RELEASED and fill in released_load_id.

#### 5. Queries and logs

- Site data queries go to the site coordinator in the site table. Receipt, storage and assay queries go to the Laboratory Manager, Bradley Meyer.

- query_log keeps every query. Once the answer has been acted on, record the response, closed_date and closed_load_id and set the status to CLOSED.

- The query list sent out after each load is an Excel sheet with all open queries, grouped by recipient. Each has the query ID, date opened, source, record, field, value received, the issue, and blank columns for the response and the date answered.

- audit_log has one row for each field changed on an existing record by a REDCap update or a query response. Changes that the load makes by rule (infant age, window flag, is_reported, aliquot status and release of the position after use) are not audited.

- load_log has one row for each source and target table. rows_in is the number of data rows in the source and equals inserted + updated + unchanged + duplicate + excluded + held. For query responses, rows_updated is the number of queries closed. Records released from held_record get their own rows, with source "held_record".

#### 6. Adding an assay

- Results attach to an aliquot.

- Store one row per aliquot, run and analyte. A new analyte is a new row in a lookup table, never a new column. hma_result is older than this rule and stays as it is.

- Plate or run details (date, kit lot, analyst, control outcome, and the curve range for each analyte) are stored once, not repeated on every result. Kit control wells are not loaded as results.

- Keep replicate readings as well as the final value. Some methods have no replicates.

- A result outside the measuring range has a NULL value, a qualifier (\< or \>) and the limit in the reporting unit. Do not substitute a number.

- Keep all runs. At most one result per aliquot and analyte is reported, and the database must enforce this.

- Keys, references and permitted values are enforced by the database, as in the existing tables.

- Every change to the tables raises the version by 0.1, adds a row to schema_version and is written into the data dictionary, including its change log.

## ELISA\_LTF\_IGA\_batch1\_2026-05.xlsx

[Open the file](inputs/ELISA_LTF_IGA_batch1_2026-05.xlsx) · Excel workbook, 17 KB

**Sheet: Notes**

| PMG ELISA batch 1 | Lactoferrin (LTF) and secretory IgA (IGA), human milk |
|---|---|
| Prepared by | Bradley Meyer, Laboratory Manager, 1 June 2026 |
| Samples | 76 week 2 and week 12 specimens from 38 participants. The -A2 aliquot was thawed for both assays and the repeats. |
| Layout | One row per sample per plate. Each sample was run in duplicate wells (Rep 1, Rep 2). Standards are not listed. |
| Rep 1, Rep 2, Mean | Concentration in the well, ng/mL, read from the 4PL curve. Not corrected for dilution. |
| Final | Concentration in the undiluted milk, mg/mL = Mean x dilution / 1,000,000. |
| &lt; and &gt; | Below or above the range of the curve. Final then shows the limit at that dilution. |
| Curve range | LTF 3.12 to 100 ng/mL (0.156 to 5.000 mg/mL at 1:50,000). IGA 15.6 to 1,000 ng/mL (0.078 to 5.000 mg/mL at 1:5,000). |
| Repeats | Samples over range or with duplicate CV over 20% were repeated on plate 03. The repeat replaces the first result. One IGA sample could not be repeated and has no reportable IGA result. |
| QC | QC-L and QC-H are kit controls, run on every plate. All six plates passed. |
| Next | Osteopontin is planned for August and the HMO panel (19 oligosaccharides by LC-MS, one injection per sample, nmol/mL) for the fall. Both will come as one file per batch. |

**Sheet: Plates**

| Plate | Assay | Run date | Kit lot | Analyst | Dilution | Curve low (ng/mL) | Curve high (ng/mL) | QC |
|---|---|---|---|---|---|---|---|---|
| LTF-01 | LTF | 2026-05-12 | LF-2603B | M. Patterson | 1:50,000 | 3.12 | 100 | Pass |
| LTF-02 | LTF | 2026-05-14 | LF-2603B | M. Patterson | 1:50,000 | 3.12 | 100 | Pass |
| LTF-03 | LTF | 2026-05-28 | LF-2603B | M. Patterson | 1:50,000 and 1:200,000 | 3.12 | 100 | Pass |
| IGA-01 | IGA | 2026-05-13 | SA-2511A | B. Meyer | 1:5,000 | 15.6 | 1000 | Pass |
| IGA-02 | IGA | 2026-05-15 | SA-2511A | B. Meyer | 1:5,000 | 15.6 | 1000 | Pass |
| IGA-03 | IGA | 2026-05-29 | SA-2511A | B. Meyer | 1:5,000 | 15.6 | 1000 | Pass |

**Sheet: Results**

| Plate | Wells | Sample | Dilution | Rep 1 (ng/mL) | Rep 2 (ng/mL) | Mean (ng/mL) | CV % | Final (mg/mL) | Comment |
|---|---|---|---|---|---|---|---|---|---|
| LTF-01 | A03-B03 | QC-L | 1 | 11.4 | 11.1 | 11.25 | 1.9 |   | In range |
| LTF-01 | C03-D03 | QC-H | 1 | 62.1 | 60.2 | 61.15 | 2.2 |   | In range |
| LTF-01 | E03-F03 | M001075-A2 | 50000 | 61.09 | 60.45 | 60.77 | 0.7 | 3.038 |   |
| LTF-01 | G03-H03 | M001168-A2 | 50000 | 38.13 | 38.68 | 38.405 | 1 | 1.92 |   |
| LTF-01 | A04-B04 | M001086-A2 | 50000 | 91.07 | 89.7 | 90.385 | 1.1 | 4.519 |   |
| LTF-01 | C04-D04 | M001167-A2 | 50000 | 34.38 | 34.99 | 34.685 | 1.2 | 1.734 |   |
| LTF-01 | E04-F04 | M001131-A2 | 50000 | 95.68 | 96.27 | 95.975 | 0.4 | 4.799 |   |
| LTF-01 | G04-H04 | M001243-A2 | 50000 | 28.9 | 30.75 | 29.825 | 4.4 | 1.491 |   |
| LTF-01 | A05-B05 | M001150-A2 | 50000 | 83.97 | 80.74 | 82.355 | 2.8 | 4.118 |   |
| LTF-01 | C05-D05 | M001244-A2 | 50000 | 36.01 | 23.74 | 29.875 | 29 | 1.494 | CV over 20%, repeat |
| LTF-01 | E05-F05 | M001160-A2 | 50000 | 91.61 | 88.48 | 90.045 | 2.5 | 4.502 |   |
| LTF-01 | G05-H05 | M001272-A2 | 50000 | 33.61 | 33.67 | 33.64 | 0.1 | 1.682 |   |
| LTF-01 | A06-B06 | M001181-A2 | 50000 | 79.11 | 82.51 | 80.81 | 3 | 4.04 |   |
| LTF-01 | C06-D06 | M001282-A2 | 50000 | 26.71 | 25.17 | 25.94 | 4.2 | 1.297 |   |
| LTF-01 | E06-F06 | M001216-A2 | 50000 | 96.01 | 87.09 | 91.55 | 6.9 | 4.578 |   |
| LTF-01 | G06-H06 | M001335-A2 | 50000 | 29.42 | 31.09 | 30.255 | 3.9 | 1.513 |   |
| LTF-01 | A07-B07 | M001231-A2 | 50000 | &gt;100 | &gt;100 |   |   | &gt;5.000 | Over range, repeat at 1:200,000 |
| LTF-01 | C07-D07 | M001333-A2 | 50000 | 28.23 | 32.13 | 30.18 | 9.1 | 1.509 |   |
| LTF-01 | E07-F07 | M001229-A2 | 50000 | 45.65 | 44.59 | 45.12 | 1.7 | 2.256 |   |
| LTF-01 | G07-H07 | M001354-A2 | 50000 | 28.51 | 27.09 | 27.8 | 3.6 | 1.39 |   |
| LTF-01 | A08-B08 | M001359-A2 | 50000 | 99.3 | 92.57 | 95.935 | 5 | 4.797 |   |
| LTF-01 | C08-D08 | M001456-A2 | 50000 | 36.86 | 35.38 | 36.12 | 2.9 | 1.806 |   |
| LTF-01 | E08-F08 | M001378-A2 | 50000 | 36.81 | 40.09 | 38.45 | 6 | 1.923 |   |
| LTF-01 | G08-H08 | M001474-A2 | 50000 | 32.34 | 29.83 | 31.085 | 5.7 | 1.554 |   |
| LTF-01 | A09-B09 | M001041-A2 | 50000 | 76.85 | 77.8 | 77.325 | 0.9 | 3.866 |   |
| LTF-01 | C09-D09 | M001132-A2 | 50000 | 49.3 | 52.51 | 50.905 | 4.5 | 2.545 |   |
| LTF-01 | E09-F09 | M001052-A2 | 50000 | 70.6 | 68.43 | 69.515 | 2.2 | 3.476 |   |
| LTF-01 | G09-H09 | M001136-A2 | 50000 | 44.59 | 46.51 | 45.55 | 3 | 2.277 |   |
| LTF-01 | A10-B10 | M001068-A2 | 50000 | 63.38 | 59.07 | 61.225 | 5 | 3.061 |   |
| LTF-01 | C10-D10 | M001155-A2 | 50000 | 36.95 | 39.48 | 38.215 | 4.7 | 1.911 |   |
| LTF-01 | E10-F10 | M001113-A2 | 50000 | 50.56 | 50.08 | 50.32 | 0.7 | 2.516 |   |
| LTF-01 | G10-H10 | M001221-A2 | 50000 | 46.57 | 47.44 | 47.005 | 1.3 | 2.35 |   |
| LTF-01 | A11-B11 | M001134-A2 | 50000 | 41.3 | 39.85 | 40.575 | 2.5 | 2.029 |   |
| LTF-01 | C11-D11 | M001206-A2 | 50000 | 37.44 | 39.22 | 38.33 | 3.3 | 1.917 |   |
| LTF-01 | E11-F11 | M001200-A2 | 50000 | 56.61 | 51.97 | 54.29 | 6 | 2.715 |   |
| LTF-01 | G11-H11 | M001317-A2 | 50000 | 32.04 | 33.87 | 32.955 | 3.9 | 1.648 |   |
| LTF-01 | A12-B12 | M001254-A2 | 50000 | 45.03 | 43.58 | 44.305 | 2.3 | 2.215 |   |
| LTF-01 | C12-D12 | M001396-A2 | 50000 | 26.68 | 26.82 | 26.75 | 0.4 | 1.337 |   |
| LTF-01 | E12-F12 | M001290-A2 | 50000 | 45.06 | 43.33 | 44.195 | 2.8 | 2.21 |   |
| LTF-01 | G12-H12 | M001403-A2 | 50000 | 41.31 | 39.98 | 40.645 | 2.3 | 2.032 |   |
| LTF-02 | A03-B03 | QC-L | 1 | 11.6 | 11.3 | 11.45 | 1.9 |   | In range |
| LTF-02 | C03-D03 | QC-H | 1 | 60.7 | 58.9 | 59.8 | 2.1 |   | In range |
| LTF-02 | E03-F03 | M001301-A2 | 50000 | &gt;100 | &gt;100 |   |   | &gt;5.000 | Over range, repeat at 1:200,000 |
| LTF-02 | G03-H03 | M001401-A2 | 50000 | 38.76 | 36.35 | 37.555 | 4.5 | 1.878 |   |
| LTF-02 | A04-B04 | M001048-A2 | 50000 | 67.21 | 61.9 | 64.555 | 5.8 | 3.228 |   |
| LTF-02 | C04-D04 | M001147-A2 | 50000 | 46.05 | 47.19 | 46.62 | 1.7 | 2.331 |   |
| LTF-02 | E04-F04 | M001107-A2 | 50000 | &gt;100 | &gt;100 |   |   | &gt;5.000 | Over range, repeat at 1:200,000 |
| LTF-02 | G04-H04 | M001203-A2 | 50000 | 46.59 | 47.48 | 47.035 | 1.3 | 2.352 |   |
| LTF-02 | A05-B05 | M001108-A2 | 50000 | 51.28 | 50.73 | 51.005 | 0.8 | 2.55 |   |
| LTF-02 | C05-D05 | M001202-A2 | 50000 | 34.89 | 32.85 | 33.87 | 4.3 | 1.694 |   |
| LTF-02 | E05-F05 | M001137-A2 | 50000 | 67.95 | 42.43 | 55.19 | 32.7 | 2.76 | CV over 20%, repeat |
| LTF-02 | G05-H05 | M001215-A2 | 50000 | 25.49 | 26.93 | 26.21 | 3.9 | 1.31 |   |
| LTF-02 | A06-B06 | M001212-A2 | 50000 | 56.55 | 47.75 | 52.15 | 11.9 | 2.607 |   |
| LTF-02 | C06-D06 | M001308-A2 | 50000 | 24.08 | 26.7 | 25.39 | 7.3 | 1.27 |   |
| LTF-02 | E06-F06 | M001210-A2 | 50000 | 55.63 | 58.98 | 57.305 | 4.1 | 2.865 |   |
| LTF-02 | G06-H06 | M001325-A2 | 50000 | 18.07 | 17.42 | 17.745 | 2.6 | 0.887 |   |
| LTF-02 | A07-B07 | M001211-A2 | 50000 | 74.66 | 76.77 | 75.715 | 2 | 3.786 |   |
| LTF-02 | C07-D07 | M001329-A2 | 50000 | 37.78 | 38.23 | 38.005 | 0.8 | 1.9 |   |
| LTF-02 | E07-F07 | M001214-A2 | 50000 | 94.56 | 97.11 | 95.835 | 1.9 | 4.792 |   |

… (116 more rows in the original file)

## HMA\_export\_2026-05.csv

[Open the file](inputs/HMA_export_2026-05.csv) · CSV table, 4 KB

| Human milk analyzer, mid-infrared | Serial 40718 | Software 3.2.1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Export period | 01-May-2026 | 31-May-2026 |   |   |   |   |   |   |
| Units | g/100 mL; energy kcal/100 mL |   |   |   |   |   |   |   |
| Sample ID | Run time | Fat | Crude protein | True protein | Carbohydrate | Total solids | Energy | Remark |
| CHECK | 06-May-2026 09:18 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0 | Zero check passed |
| CTRL-07 | 06-May-2026 09:24 | 3.5 | 1.2 | 1.0 | 7.7 | 12.6 | 68 | Control in range |
| M001524-A1 | 06-May-2026 09:32 | 3.5 | 1.2 | 1.0 | 7.7 | 12.6 | 68 |   |
| M001525-A1 | 06-May-2026 09:38 | 5.7 | 1.5 | 1.2 | 7.6 | 15.0 | 89 |   |
| M001526-A1 | 06-May-2026 09:43 | 2.5 | 1.3 | 1.1 | 8.1 | 12.1 | 61 | Air in cell - rerun |
| M001527-A1 | 06-May-2026 09:47 | 1.8 | 1.7 | 1.4 | 7.6 | 11.3 | 54 |   |
| M001528-A1 | 06-May-2026 09:51 | 4.5 | 1.7 | 1.4 | 7.5 | 13.9 | 79 |   |
| M001529-A1 | 06-May-2026 09:56 | 1.6 | 0.8 | 0.7 | 7.7 | 10.3 | 49 |   |
| M001530-A1 | 06-May-2026 10:02 | 4.2 | 1.0 | 0.8 | 7.8 | 13.2 | 74 |   |
| M001531-A1 | 06-May-2026 10:06 | 3.4 | 1.0 | 0.8 | 8.7 | 13.3 | 70 |   |
| M001532-A1 | 06-May-2026 10:10 | 3.9 | 1.5 | 1.2 | 7.9 | 13.5 | 74 |   |
| M001533-A1 | 06-May-2026 10:14 | 3.6 | 0.9 | 0.8 | 7.9 | 12.6 | 68 |   |
| M001534-A1 | 06-May-2026 10:20 | 2.7 | 1.6 | 1.3 | 7.8 | 12.3 | 63 |   |
| M001535-A1 | 06-May-2026 10:26 | 3.7 | 1.3 | 1.1 | 7.9 | 13.1 | 71 |   |
| M001526-A1 | 06-May-2026 10:30 | 3.7 | 1.3 | 1.1 | 8.1 | 13.3 | 72 |   |
| M001503-A1 | 06-May-2026 10:35 | 8.7 | 1.0 | 0.8 | 7.9 | 17.8 | 116 |   |
| CTRL-07 | 06-May-2026 10:40 | 3.5 | 1.2 | 1.0 | 7.6 | 12.5 | 68 | Control in range |
| CHECK | 13-May-2026 09:18 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0 | Zero check passed |
| CTRL-07 | 13-May-2026 09:24 | 3.4 | 1.2 | 1.0 | 7.6 | 12.4 | 67 | Control in range |
| M001536-A1 | 13-May-2026 09:32 | 1.8 | 0.9 | 0.7 | 7.9 | 10.8 | 52 | Air in cell - rerun |
| M001537-A1 | 13-May-2026 09:36 | 4.0 | 0.9 | 0.7 | 7.7 | 12.8 | 71 |   |
| M001538-A1 | 13-May-2026 09:40 | 4.4 | 1.1 | 0.9 | 8.0 | 13.7 | 77 |   |
| M001539-A1 | 13-May-2026 09:46 | 2.6 | 1.1 | 0.9 | 8.0 | 11.9 | 60 |   |
| M001540-A1 | 13-May-2026 09:50 | 3.6 | 1.6 | 1.3 | 7.6 | 13.0 | 70 |   |
| M001541 -A1 | 13-May-2026 09:54 | 2.9 | 1.2 | 1.0 | 8.1 | 12.4 | 64 |   |
| M001542-A1 | 13-May-2026 09:59 | 3.8 | 1.8 | 1.5 | 7.9 | 13.7 | 74 |   |
| M001543A1 | 13-May-2026 10:03 | 2.3 | 0.9 | 0.7 | 7.8 | 11.2 | 56 |   |
| M001544-A1 | 13-May-2026 10:07 | 2.9 | 1.0 | 0.8 | 7.8 | 11.9 | 62 |   |
| M001545-A1 | 13-May-2026 10:12 | 3.3 | 0.7 | 0.5 | 7.9 | 12.1 | 65 |   |
| M001546-A1 | 13-May-2026 10:17 | 4.9 | 1.4 | 1.2 | 7.8 | 14.3 | 82 |   |
| M001547-A1 | 13-May-2026 10:22 | 2.4 | 1.2 | 0.9 | 7.8 | 11.6 | 58 |   |
| M001548-A1 | 13-May-2026 10:26 | 4.5 | 1.6 | 1.3 | 7.6 | 13.9 | 79 |   |
| M001536-A1 | 13-May-2026 10:31 | 3.2 | 0.9 | 0.7 | 7.9 | 12.2 | 65 |   |
| CTRL-07 | 13-May-2026 10:36 | 3.5 | 1.2 | 1.0 | 7.6 | 12.5 | 68 | Control in range |
| M001536-A1 | 13-May-2026 09:32 | 1.8 | 0.9 | 0.7 | 7.9 | 10.8 | 52 | Air in cell - rerun |
| M001537-A1 | 13-May-2026 09:36 | 4.0 | 0.9 | 0.7 | 7.7 | 12.8 | 71 |   |
| M001538-A1 | 13-May-2026 09:40 | 4.4 | 1.1 | 0.9 | 8.0 | 13.7 | 77 |   |
| M001539-A1 | 13-May-2026 09:46 | 2.6 | 1.1 | 0.9 | 8.0 | 11.9 | 60 |   |
| CHECK | 20-May-2026 09:18 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0 | Zero check passed |
| CTRL-07 | 20-May-2026 09:24 | 3.5 | 1.2 | 1.0 | 7.6 | 12.5 | 68 | Control in range |
| M001549-A1 | 20-May-2026 09:32 | 9.8 | 1.1 | 0.9 | 8.2 | 19.3 | 128 |   |
| M001550-A1 | 20-May-2026 09:36 | 1.1 | 1.0 | 0.8 | 8.0 | 10.3 | 46 | Air in cell - rerun |
| M001551-A1 | 20-May-2026 09:41 | 3.4 | 1.0 | 0.8 | 8.2 | 12.8 | 68 |   |
| M001552-A1 | 20-May-2026 09:46 | 4.8 | 0.9 | 0.7 | 7.9 | 13.8 | 80 |   |
| M001553-A1 | 20-May-2026 09:51 | 3.1 | 1.1 | 0.9 | 7.5 | 11.9 | 63 |   |
| M001554-A1 | 20-May-2026 09:55 | 3.5 | 1.1 | 0.9 | 7.9 | 12.7 | 68 |   |
| m001555-a1 | 20-May-2026 10:00 | 4.2 | 1.2 | 1.0 | 7.4 | 13.0 | 73 |   |
| M001556-A1 | 20-May-2026 10:04 | 4.2 | 1.5 | 1.2 | 8.1 | 14.0 | 77 |   |
| M001557-A1 | 20-May-2026 10:09 | 4.6 | 1.5 | 1.2 | 7.7 | 14.0 | 80 |   |
| M001558-A1 | 20-May-2026 10:14 | 1.4 | 1.1 | 0.9 | 7.6 | 10.3 | 48 |   |
| M001550-A1 | 20-May-2026 10:18 | 2.5 | 1.0 | 0.8 | 8.0 | 11.7 | 59 |   |
| CTRL-07 | 20-May-2026 10:23 | 3.6 | 1.2 | 1.0 | 7.6 | 12.6 | 69 | Control in range |
| CHECK | 27-May-2026 09:18 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0 | Zero check passed |
| CTRL-07 | 27-May-2026 09:24 | 3.6 | 1.2 | 1.0 | 7.5 | 12.5 | 68 | Control in range |
| M001559-A1 | 27-May-2026 09:32 | 3.3 | 1.5 | 1.2 | 8.0 | 13.0 | 69 |   |
| M001560-A1 | 27-May-2026 09:37 | 3.9 | 1.7 | 1.4 | 8.2 | 14.0 | 76 |   |

… (14 more rows in the original file)

## PMG\_data\_dictionary\_v1.3.xlsx

[Open the file](inputs/PMG_data_dictionary_v1.3.xlsx) · Excel workbook, 16 KB

**Sheet: Tables**

| Table | Contents | Primary key | References |
|---|---|---|---|
| site | Clinics that enrol participants | site\_code |   |
| codelist | Permitted codes and their REDCap and lab equivalents | codelist, code |   |
| participant | One row per enrolled mother-infant pair | participant\_id | site\_code -&gt; site.site\_code |
| visit | One row per completed study visit | visit\_id | participant\_id -&gt; participant.participant\_id |
| specimen | One row per milk specimen received | specimen\_id | visit\_id -&gt; visit.visit\_id |
| aliquot | One row per aliquot, with its freezer position | aliquot\_id | specimen\_id -&gt; specimen.specimen\_id |
| hma\_result | One row per milk analyzer run | aliquot\_id, run\_datetime | aliquot\_id -&gt; aliquot.aliquot\_id |
| load\_log | One row per source and target table in each load | load\_id, source, target\_table |   |
| query\_log | Every data query and its outcome | query\_id |   |
| held\_record | Source rows waiting on a query | held\_id | query\_id -&gt; query\_log.query\_id |
| audit\_log | Field-level changes to loaded records | audit\_id |   |
| schema\_version | History of table changes | version |   |

**Sheet: Variables**

| Table | Column | Type | Key | Required | Units | Codelist | Hard min | Hard max | Soft min | Soft max | Source | Description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| site | site\_code | TEXT | PK | Y |   |   |   |   |   |   |   | Two-letter site code |
| site | site\_name | TEXT |   | Y |   |   |   |   |   |   |   | Clinic name |
| site | coordinator | TEXT |   | N |   |   |   |   |   |   |   | Site coordinator, receives site queries |
| codelist | codelist | TEXT | PK | Y |   |   |   |   |   |   |   | Name of the code list |
| codelist | code | TEXT | PK | Y |   |   |   |   |   |   |   | Code stored in the database |
| codelist | label | TEXT |   | Y |   |   |   |   |   |   |   | Meaning |
| codelist | redcap\_code | TEXT |   | N |   |   |   |   |   |   |   | Equivalent in the REDCap export |
| codelist | lab\_code | TEXT |   | N |   |   |   |   |   |   |   | Equivalent in the lab receipt log |
| participant | participant\_id | TEXT | PK | Y |   |   |   |   |   |   | REDCap record\_id | Mother-infant pair |
| participant | site\_code | TEXT | FK | Y |   |   |   |   |   |   | REDCap record\_id, first two characters | Enrolling site |
| participant | enrol\_date | TEXT |   | Y | date |   |   |   |   |   | REDCap enrol\_date | Date of consent |
| participant | maternal\_age\_yr | INTEGER |   | N | years |   | 14 | 55 | 18 | 46 | REDCap mat\_age | Mother's age at enrolment |
| participant | parity | INTEGER |   | N | count |   | 0 | 15 | 0 | 6 | REDCap parity | Previous births |
| participant | infant\_dob | TEXT |   | Y | date |   |   |   |   |   | REDCap infant\_dob | Infant date of birth |
| participant | infant\_sex | TEXT |   | N |   | infant\_sex |   |   |   |   | REDCap infant\_sex | Infant sex |
| participant | gest\_age\_days | INTEGER |   | N | days |   | 259 | 301 |   |   | REDCap ga\_weeks x 7 + ga\_days | Gestational age at birth. Term infants only (37w0d or later) |
| participant | delivery\_mode | TEXT |   | N |   | delivery\_mode |   |   |   |   | REDCap delivery | Mode of delivery |
| participant | study\_status | TEXT |   | Y |   | study\_status |   |   |   |   | REDCap study\_status | Current status |
| participant | status\_date | TEXT |   | N | date |   |   |   |   |   | REDCap status\_date | Date of completion, withdrawal or loss. NULL while active |
| participant | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| visit | visit\_id | TEXT | PK | Y |   |   |   |   |   |   | Derived | participant\_id, hyphen, visit\_code |
| visit | participant\_id | TEXT | FK | Y |   |   |   |   |   |   | REDCap record\_id | Participant |
| visit | visit\_code | TEXT |   | Y |   | visit\_code |   |   |   |   | REDCap redcap\_event\_name | Scheduled visit |
| visit | visit\_date | TEXT |   | Y | date |   |   |   |   |   | REDCap visit\_date | Date of visit |
| visit | infant\_age\_days | INTEGER |   | Y | days |   |   |   |   |   | Derived | visit\_date minus infant\_dob |
| visit | window\_flag | TEXT |   | Y |   |   |   |   |   |   | Derived | IN or OUT of the visit window, DM-04 section 2 |
| visit | infant\_weight\_g | INTEGER |   | N | g |   | 1500 | 15000 | 2500 | 11000 | REDCap inf\_wt\_kg x 1000 | Infant weight, unclothed |
| visit | infant\_length\_cm | REAL |   | N | cm |   | 40 | 80 | 45 | 76 | REDCap inf\_len\_cm | Infant recumbent length |
| visit | infant\_hc\_cm | REAL |   | N | cm |   | 28 | 52 | 31 | 48 | REDCap inf\_hc\_cm | Infant head circumference |
| visit | feeding\_status | TEXT |   | N |   | feeding\_status |   |   |   |   | REDCap feeding | Infant feeding in the past 7 days |
| visit | milk\_collected | INTEGER |   | N | 0/1 |   |   |   |   |   | REDCap milk\_collected | Milk specimen collected at this visit |
| visit | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| specimen | specimen\_id | TEXT | PK | Y |   |   |   |   |   |   | Receipt: Barcode | Specimen barcode |
| specimen | visit\_id | TEXT | FK | Y |   |   |   |   |   |   | Receipt: Participant, Visit | Visit at which the milk was collected |
| specimen | collect\_date | TEXT |   | Y | date |   |   |   |   |   | Receipt: Collected | Collection date |
| specimen | collect\_time | TEXT |   | N | time |   |   |   |   |   | Receipt: Time | Collection time |
| specimen | expression\_method | TEXT |   | N |   | expression\_method |   |   |   |   | Receipt: Method | How the milk was expressed |
| specimen | volume\_ml | REAL |   | N | mL |   | 1 | 300 | 3 | 180 | Receipt: Vol (mL) | Volume received |
| specimen | received\_date | TEXT |   | Y | date |   |   |   |   |   | Receipt: Rec'd | Date received at the lab |
| specimen | receipt\_temp\_c | REAL |   | N | deg C |   | -90 | 30 |   |   | Receipt: Temp (C) | Temperature inside the shipper on receipt |
| specimen | condition\_code | TEXT |   | N |   | condition\_code |   |   |   |   | Receipt: Cond | Condition on receipt |
| specimen | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| aliquot | aliquot\_id | TEXT | PK | Y |   |   |   |   |   |   | Storage: Aliquot | Aliquot label |
| aliquot | specimen\_id | TEXT | FK | Y |   |   |   |   |   |   | Storage: Aliquot, before the hyphen | Parent specimen |
| aliquot | volume\_ml | REAL |   | N | mL |   | 0.1 | 5 | 0.5 | 2.5 | Storage: Vol (mL) | Volume at aliquoting |
| aliquot | aliquot\_status | TEXT |   | Y |   | aliquot\_status |   |   |   |   | Derived | IN when stored, USED after first assay |
| aliquot | freezer | TEXT |   | N |   |   |   |   |   |   | Storage: Freezer | Freezer |
| aliquot | rack | TEXT |   | N |   |   |   |   |   |   | Storage: Rack | Rack |
| aliquot | box | TEXT |   | N |   |   |   |   |   |   | Storage: Box | Box, 81 positions |
| aliquot | position | TEXT |   | N |   |   |   |   |   |   | Storage: Pos | Position in box, A1 to I9 |
| aliquot | load\_id | TEXT |   | Y |   |   |   |   |   |   | Load | Load that inserted the row |
| hma\_result | aliquot\_id | TEXT | PK | Y |   |   |   |   |   |   | HMA: Sample ID | Aliquot analyzed (A1) |
| hma\_result | run\_datetime | TEXT | PK | Y | date and time |   |   |   |   |   | HMA: Run time | Time of the run |
| hma\_result | fat\_g\_dl | REAL |   | N | g/dL |   | 0 | 20 | 0.4 | 9 | HMA: Fat | Fat |
| hma\_result | crude\_protein\_g\_dl | REAL |   | N | g/dL |   | 0 | 8 | 0.4 | 3.5 | HMA: Crude protein | Crude protein (nitrogen x 6.38) |
| hma\_result | true\_protein\_g\_dl | REAL |   | N | g/dL |   | 0 | 7 | 0.3 | 3 | HMA: True protein | True protein |
| hma\_result | carbohydrate\_g\_dl | REAL |   | N | g/dL |   | 0 | 15 | 5.5 | 9.5 | HMA: Carbohydrate | Total carbohydrate, oligosaccharides included |
| hma\_result | total\_solids\_g\_dl | REAL |   | N | g/dL |   | 0 | 35 | 7 | 22 | HMA: Total solids | Total solids |
| hma\_result | energy\_kcal\_dl | INTEGER |   | N | kcal/dL |   | 10 | 220 | 35 | 140 | HMA: Energy | Energy |

… (48 more rows in the original file)

**Sheet: Codelists**

| Codelist | Code | Label | REDCap code | Lab code |
|---|---|---|---|---|
| visit\_code | V01 | Week 2 | week\_2\_arm\_1 | Wk 2 |
| visit\_code | V02 | Week 6 | week\_6\_arm\_1 | Wk 6 |
| visit\_code | V03 | Week 12 | week\_12\_arm\_1 | Wk 12 |
| visit\_code | V04 | Week 24 | week\_24\_arm\_1 | Wk 24 |
| study\_status | A | Active | 1 |   |
| study\_status | C | Completed week 24 | 2 |   |
| study\_status | W | Withdrawn | 3 |   |
| study\_status | L | Lost to follow-up | 4 |   |
| infant\_sex | M | Male | 1 |   |
| infant\_sex | F | Female | 2 |   |
| delivery\_mode | VAG | Vaginal | 1 |   |
| delivery\_mode | CSP | Cesarean, planned | 2 |   |
| delivery\_mode | CSE | Cesarean, unplanned | 3 |   |
| feeding\_status | EBF | Exclusive human milk | 1 |   |
| feeding\_status | MIX | Human milk and formula | 2 |   |
| feeding\_status | WEAN | No human milk | 3 |   |
| expression\_method | EP | Electric pump |   | E |
| expression\_method | MP | Manual pump |   | M |
| expression\_method | HE | Hand expression |   | H |
| condition\_code | FS | Frozen solid |   | 1 |
| condition\_code | PT | Partly thawed |   | 2 |
| condition\_code | TH | Thawed |   | 3 |
| condition\_code | LK | Leaked or cracked |   | 4 |
| aliquot\_status | IN | In freezer |   |   |
| aliquot\_status | USED | Thawed for assay |   |   |
| aliquot\_status | SHIP | Shipped to collaborator |   |   |
| aliquot\_status | LOST | Lost or broken |   |   |

**Sheet: Change log**

| Version | Date | By | Change |
|---|---|---|---|
| 1.0 | 2025-03-28 | D. Schmidt | First release. |
| 1.1 | 2025-06-04 | D. Schmidt | Added hma\_result. |
| 1.2 | 2025-09-04 | D. Schmidt | Added audit\_log and held\_record. |
| 1.3 | 2025-11-04 | T. Novak | Added site.coordinator and visit.window\_flag. Freezer position made unique in aliquot. |

## PMG\_redcap\_2026-06-01.csv

[Open the file](inputs/PMG_redcap_2026-06-01.csv) · CSV table, 6 KB

| record\_id | redcap\_event\_name | enrol\_date | mat\_age | parity | infant\_dob | infant\_sex | ga\_weeks | ga\_days | delivery | study\_status | status\_date | enrolment\_complete | visit\_date | inf\_wt\_kg | inf\_len\_cm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SB-0046 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-03-31 | 6.760 | 63.1 |
| SB-0047 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-09 | 7.550 | 65.8 |
| SB-0052 | enrolment\_arm\_1 | 2025-11-26 | 37 | 0 | 2025-11-24 | 2 | 39 | 6 | 1 | 2 | 2026-05-18 | 2 |   |   |   |
| SB-0052 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-18 | 7.020 | 65.7 |
| SB-0053 | enrolment\_arm\_1 | 2025-12-02 | 36 | 0 | 2025-12-01 | 1 | 39 | 4 | 1 | 2 | 2026-05-27 | 2 |   |   |   |
| SB-0053 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-27 | 7.340 | 66.8 |
| SB-0054 | enrolment\_arm\_1 | 2025-12-03 | 34 | 0 | 2025-12-01 | 2 | 39 | 4 | 1 | 2 | 2026-05-11 | 2 |   |   |   |
| SB-0054 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 6.070 | 63.7 |
| SB-0055 | enrolment\_arm\_1 | 2025-12-15 | 31 | 1 | 2025-12-11 | 1 | 39 | 6 | 3 | 2 | 2026-05-21 | 2 |   |   |   |
| SB-0055 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-21 | 7.550 | 69.4 |
| SB-0056 | enrolment\_arm\_1 | 2025-12-16 | 29 | 2 | 2025-12-15 | 1 | 41 | 0 | 3 | 2 | 2026-05-27 | 2 |   |   |   |
| SB-0056 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-27 | 7.310 | 65.1 |
| SB-0062 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 5.430 | 58.7 |
| SB-0063 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-07 | 5.410 | 58.4 |
| SB-0064 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 7.320 | 61.7 |
| SB-0065 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-12 | 4.980 | 59.4 |
| SB-0066 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-19 | 4.150 | 58.7 |
| SB-0068 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-15 | 5.430 | 55.4 |
| SB-0068 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-26 | 6.770 | 59.3 |
| SB-0070 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-01 | 3.130 | 53.4 |
| SB-0070 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-01 | 4.160 | 57.2 |
| SB-0071 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-05 | 4.760 | 56.7 |
| SB-0072 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 4.190 | 52.6 |
| SB-0073 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 4.820 | 57.6 |
| SB-0074 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-13 | 4.070 | 52.1 |
| SB-0074 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 5.290 | 56.4 |
| SB-0075 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-20 | 5.790 | 57.9 |
| SB-0076 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-01 | 4.120 | 52.8 |
| SB-0076 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-18 | 4.580 | 55.6 |
| SB-0077 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-20 | 4.680 | 54.6 |
| SB-0078 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 3.810 | 52.7 |
| SB-0079 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-06 | 3.700 | 50.7 |
| SB-0080 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-06 | 3.510 | 53.9 |
| SB-0081 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 3.610 | 51.6 |
| SB-0082 | enrolment\_arm\_1 | 2026-05-11 | 32 | 1 | 2026-05-05 | 1 | 39 | 4 | 1 | 1 |   | 2 |   |   |   |
| SB-0082 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-19 | 4.450 | 53.7 |
| SB-0083 | enrolment\_arm\_1 | 2026-05-15 | 38 | 0 | 2026-05-07 | 1 | 37 | 4 | 1 | 1 |   | 2 |   |   |   |
| SB-0083 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-21 | 3.690 | 49.0 |
| SB-0084 | enrolment\_arm\_1 | 2026-05-15 | 27 | 2 | 2026-05-14 | 1 | 39 | 3 | 1 | 1 |   | 2 |   |   |   |
| SB-0084 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-28 | 3.380 | 53.6 |
| SB-0085 | enrolment\_arm\_1 | 2026-05-18 | 24 | 1 | 2026-05-10 | 2 | 38 | 3 | 1 | 1 |   | 2 |   |   |   |
| SB-0085 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-26 | 3.640 | 51.6 |
| SB-0086 | enrolment\_arm\_1 | 2026-05-22 | 33 | 1 | 2026-05-20 | 1 | 40 | 5 | 3 | 1 |   | 2 |   |   |   |
| CR-0027 | enrolment\_arm\_1 | 2025-11-03 | 37 | 0 | 2025-10-26 | 2 | 39 | 1 | 3 | 4 | 2026-05-18 | 2 |   |   |   |
| CR-0028 | enrolment\_arm\_1 | 2025-11-10 | 33 | 1 | 2025-11-06 | 1 | 39 | 1 | 1 | 2 | 2026-05-18 | 2 |   |   |   |
| CR-0028 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-18 | 9.240 | 67.7 |
| CR-0030 | enrolment\_arm\_1 | 2025-11-21 | 31 | 0 | 2025-11-17 | 2 | 39 | 2 | 3 | 2 | 2026-05-04 | 2 |   |   |   |
| CR-0030 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-04 | 6.860 | 63.8 |
| CR-0032 | enrolment\_arm\_1 | 2025-12-17 | 33 | 1 | 2025-12-09 | 2 | 40 | 1 | 1 | 2 | 2026-05-28 | 2 |   |   |   |
| CR-0032 | week\_24\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-28 | 6.680 | 64.8 |
| CR-0037 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-09 | 4.930 | 59.7 |
| CR-0041 | enrolment\_arm\_1 | 2026-02-11 | 41 | 1 | 2026-02-04 | 2 | 37 | 3 | 1 | 3 | 2026-05-04 | 2 |   |   |   |
| CR-0043 | week\_12\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-15 | 7.120 | 60.9 |
| CR-0044 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-14 | 4.390 | 56.4 |
| CR-0047 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2025-05-05 | 5.010 | 56.0 |
| CR-0049 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-04-23 | 4.080 | 52.9 |
| CR-0049 | week\_6\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-26 | 5.620 | 57.7 |
| CR-0050 | enrolment\_arm\_1 | 2026-04-27 | 34 | 0 | 2026-04-25 | 1 | 40 | 3 | 1 | 1 |   | 2 |   |   |   |
| CR-0050 | week\_2\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   | 2026-05-11 | 3.920 | 54.8 |

… (28 more rows and more columns in the original file)

## Query\_responses\_2026-05.xlsx

[Open the file](inputs/Query_responses_2026-05.xlsx) · Excel workbook, 6 KB

**Sheet: Responses**

| Query ID | Sent to | Record | Date answered | Response |
|---|---|---|---|---|
| Q-202604-01 | Delia Hansen | SB-0068-V02 | 2026-05-12 | Checked the paper form. Weight was 5.430 kg. Corrected in REDCap 5/12. |
| Q-202604-02 | Kevin Duncan | CR-0044-V02 | 2026-05-14 | Decimal in the wrong place, should be 56.4. Corrected in REDCap 5/14. |
| Q-202604-03 | Bradley Meyer | M001511 | 2026-05-11 | Digits swapped when we logged it. The tube label reads PG-0053, Wk 6. Nothing else on the row changes. Please load the specimen, aliquots and HMA result. |
| Q-202604-04 | Bradley Meyer | M001503-A1 | 2026-05-11 | Repeated on the 6 May run from the rest of the aliquot: 8.7. Use the repeat. It is in the May export. |
| Q-202604-05 | Bradley Meyer | M001518-A4 | 2026-05-11 | Found it. It is in F3 / R01 / B032 / I4. Log sheet was wrong. |
| Q-202604-06 | Delia Hansen | SB-0060-V03 | 2026-05-12 | Milk was collected but the bag split in our freezer and was thrown out. There is no specimen to send. |

## Receipt\_log\_2026-05.xlsx

[Open the file](inputs/Receipt_log_2026-05.xlsx) · Excel workbook, 15 KB

**Sheet: Receipt**

| Barcode | Participant | Visit | Collected | Time | Method | Vol (mL) | Rec'd | Temp (C) | Cond | # Aliq | Init | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M001536 | CR-0041 | Wk 12 | 2026-04-27 | 10:10 | E | 13 | 2026-05-04 | -73 | 1 | 5 | BM |   |
| M001537 | CR-0024 | Wk 24 | 2026-04-30 | 11:00 | E | 47 | 2026-05-04 | -72 | 1 | 5 | BM |   |
| M001538 | CR-0048 | Wk 6 | 2026-04-30 | 09:10 | H | 31 | 2026-05-04 | -71 | 1 | 5 | BM |   |
| M001539 | PG-0056 | Wk 6 | 2026-04-27 | 10:30 | E | 49 | 2026-05-04 | -71 | 1 | 5 | MP |   |
| M001540 | PG-0059 | Wk 2 | 2026-04-27 | 09:50 | E | 50 | 2026-05-04 | -69 | 1 | 5 | MP |   |
| M001541 | PG-0040 | Wk 24 | 2026-04-28 | 13:15 | E | 66 | 2026-05-04 | -66 | 1 | 5 | BM |   |
| M001542 | PG-0060 | Wk 2 | 2026-04-29 | 14:25 | E | 50 | 2026-05-04 | -71 | 1 | 5 | BM |   |
| M001543 | PG-0042 | Wk 24 | 2026-04-30 | 10:50 | E | 25 | 2026-05-04 | -69 | 1 | 5 | MP |   |
| M001544 | PG-0049 | Wk 12 | 2026-05-01 | 08:15 | E | 52 | 2026-05-04 | -73 | 1 | 5 | BM |   |
| M001545 | SB-0050 | Wk 24 | 2026-04-27 | 09:15 | E | 16 | 2026-05-04 | -71 | 1 | 5 | BM |   |
| M001546 | SB-0067 | Wk 6 | 2026-04-29 | 13:40 | E | 68 | 2026-05-04 | -66 | 1 | 5 | MP |   |
| M001547 | sb-0070 | Wk 6 | 2026-05-01 | 09:00 | H | 21 | 2026-05-04 | -76 | 1 | 5 | BM |   |
| M001548 | SB-0076 | Wk 2 | 2026-05-01 | 13:10 | E | 33 | 2026-05-04 | -74 | 1 | 5 | BM |   |
| M001549 | CR-0030 | Wk 24 | 2026-05-04 | 10:15 | E | 18 | 2026-05-11 | -68 | 1 | 5 | BM |   |
| M001550 | CR-0047 | Wk 6 | 2026-05-05 | 15:05 | E | 28 | 2026-05-11 | -67 | 1 | 5 | MP |   |
| M001551 | PG-0050 | Wk 12 | 2026-05-04 | 11:05 | E | 11 | 2026-05-11 | -72 | 1 | 5 | BM |   |
| M001552 | PG-0052 | Wk 12 | 2026-05-06 | 09:15 | E | 33 | 2026-05-11 | -68 | 1 | 5 | MP |   |
| M001553 | PG-0055 | Wk 6 | 2026-05-06 | 15:30 | H | 23 | 2026-05-11 | -74 | 1 | 5 | MP |   |
| M001554 | PG-0048 | Wk 12 | 2026-05-08 | 09:00 | H | 34 | 2026-05-11 | -71 | 1 | 5 | MP |   |
| M001555 | SB-0071 | Wk 6 | 2026-05-05 | 13:15 | M | 15 | 2026-05-11 | -17 | 2 | 5 | MP | soft at edges on arrival |
| M001556 | SB-0008 | Wk 2 | 2026-05-06 | 09:30 | E | 38 | 2026-05-11 | -71 | 1 | 5 | BM |   |
| M001557 | SB-0079 | Wk 2 | 2026-05-06 | 08:30 | M | 17 | 2026-05-11 | -72 | 1 | 5 | MP |   |
| M001558 | SB-0063 | Wk 12 | 2026-05-07 | 09:50 | E | 45 | 2026-05-11 | -70 | 1 | 5 | BM |   |
| M001559 | CR-0051 | Wk 2 | 2026-05-11 | 15:25 | H | 25 | 2026-05-18 | -10 | 2 | 5 | MP | soft at edges on arrival |
| M001560 | CR-0050 | Wk 2 | 2026-05-11 | 10:25 | E | 30 | 2026-05-18 | -71 | 1 | 5 | MP |   |
| M001561 | CR-0043 | Wk 12 | 2026-05-15 | 15:10 | E | 25 | 2026-05-18 | -73 | 1 | 5 | BM |   |
| M001562 | PG-0053 | Wk 12 | 2026-05-12 | 11:50 | H | 13 | 2026-05-18 | -71 | 1 | 5 | BM |   |
| M001563 | PG0058 | Wk 6 | 2026-05-15 | 14:20 | E | 36 | 2026-05-18 | -67 | 1 | 5 | MP |   |
| M001564 | SB-0081 | Wk 2 | 2026-05-11 | 11:30 | E | 28 | 2026-05-18 | -70 | 1 | 5 | MP |   |
| M001565 | SB-0054 | Wk 24 | 2026-05-11 | 10:25 | E | 15 | 2026-05-18 | -71 | 1 | 5 | MP |   |
| M001566 | SB-0072 | Wk 6 | 2026-05-11 | 08:10 | E | 31 | 2026-05-18 | -76 | 1 | 5 | MP |   |
| M001567 | SB-0062 | Wk 12 | 2026-05-11 | 08:15 | E | 23 | 2026-05-18 | -72 | 1 | 5 | MP |   |
| M001568 | SB-0074 | Wk 6 | 2026-05-11 | 10:45 | H | 69 | 2026-05-18 | -69 | 1 | 5 | BM |   |
| M001569 | SB-0064 | Wk 12 | 2026-05-11 | 09:20 | E | 21 | 2026-05-18 | -73 | 1 | 5 | BM |   |
| M001570 | SB 0073 | Wk 6 | 2026-05-11 | 10:25 | E | 29 | 2026-05-18 | -75 | 1 | 5 | MP |   |
| M001571 | SB-0065 | Wk 12 | 2026-05-12 | 08:05 | E | 29 | 2026-05-18 | -69 | 1 | 5 | BM |   |
| M001572 | CR-0028 | Wk 24 | 2026-05-18 | 09:35 | E | 19 | 2026-05-26 | -66 | 1 | 5 | MP |   |
| M001573 | CR-0052 | Wk 2 | 2026-05-22 | 08:25 | E | 25 | 2026-05-26 | -73 | 1 | 5 | MP |   |
| M001574 | PG-0057 | Wk 6 | 2026-05-18 | 13:00 | E | 41 | 2026-05-26 | -68 | 1 | 5 | BM |   |
| M001575 | PG-0061 | Wk 2 | 2026-05-19 | 10:00 | E | 26 | 2026-05-26 | -71 | 1 | 5 | BM |   |
| M001576 | SB-0076 | Wk 6 | 2026-05-18 | 13:05 | E | 77 | 2026-05-26 | -69 | 1 | 5 | BM |   |
| M001577 | SB-0066 | Wk 12 | 2026-05-19 | 09:45 | E | 42 | 2026-05-26 | -68 | 1 | 5 | MP |   |
| M001578 | SB-0082 | Wk 2 | 2026-05-19 | 15:45 | E | 23 | 2026-05-26 | -70 | 1 | 5 | BM |   |
| M001579 | SB-0075 | Wk 6 | 2026-05-20 | 15:05 | E | 14 | 2026-05-26 | -72 | 1 | 5 | BM |   |
| M001580 | SB-0077 | Wk 6 | 2026-05-20 | 08:05 | E | 69 | 2026-05-26 | -67 | 1 | 5 | MP |   |
| M001581 | SB-0083 | Wk 2 | 2026-05-21 | 10:55 | E | 58 | 2026-05-26 | -72 | 1 | 5 | MP |   |
| M001582 | SB-0055 | Wk 24 | 2026-05-21 | 09:15 | E | 24 | 2026-05-26 | -74 | 1 | 5 | BM |   |

**Sheet: Storage**

| Aliquot | Vol (mL) | Freezer | Rack | Box | Pos |
|---|---|---|---|---|---|
| M001536-A1 | 2 | F3 | R01 | B034 | A1 |
| M001536-A2 | 2 | F3 | R01 | B034 | A2 |
| M001536-A3 | 2 | F3 | R01 | B034 | A3 |
| M001536-A4 | 2 | F3 | R01 | B034 | A4 |
| M001536-A5 | 2 | F3 | R01 | B034 | A5 |
| M001537-A1 | 2 | F3 | R01 | B034 | A6 |
| M001537-A2 | 2 | F3 | R01 | B034 | A7 |
| M001537-A3 | 2 | F3 | R01 | B034 | A8 |
| M001537-A4 | 2 | F3 | R01 | B034 | A9 |
| M001537-A5 | 2 | F3 | R01 | B034 | B1 |
| M001538-A1 | 2 | F3 | R01 | B034 | B2 |
| M001538-A2 | 2 | F3 | R01 | B034 | B3 |
| M001538-A3 | 2 | F3 | R01 | B034 | B4 |
| M001538-A4 | 2 | F3 | R01 | B034 | B5 |
| M001538-A5 | 2 | F3 | R01 | B034 | B6 |
| M001539-A1 | 2 | F3 | R01 | B034 | B7 |
| M001539-A2 | 2 | F3 | R01 | B034 | B8 |
| M001539-A3 | 2 | F3 | R01 | B034 | B9 |
| M001539-A4 | 2 | F3 | R01 | B034 | C1 |
| M001539-A5 | 2 | F3 | R01 | B034 | C2 |
| M001540-A1 | 2 | F3 | R01 | B034 | C3 |
| M001540-A2 | 2 | F3 | R01 | B034 | C4 |
| M001540-A3 | 2 | F3 | R01 | B034 | C5 |
| M001540-A4 | 2 | F3 | R01 | B034 | C6 |
| M001540-A5 | 2 | F3 | R01 | B034 | C7 |
| M001541-A1 | 2 | F3 | R01 | B034 | C8 |
| M001541-A2 | 2 | F3 | R01 | B034 | C9 |
| M001541-A3 | 2 | F3 | R01 | B034 | D1 |
| M001541-A4 | 2 | F3 | R01 | B034 | D2 |
| M001541-A5 | 2 | F3 | R01 | B034 | D3 |
| M001542-A1 | 2 | F3 | R01 | B034 | D4 |
| M001542-A2 | 2 | F3 | R01 | B034 | D5 |
| M001542-A3 | 2 | F3 | R01 | B034 | D6 |
| M001542-A4 | 2 | F3 | R01 | B034 | D7 |
| M001542-A5 | 2 | F3 | R01 | B034 | D8 |
| M001543-A1 | 2 | F3 | R01 | B034 | D9 |
| M001543-A2 | 2 | F3 | R01 | B034 | E1 |
| M001543-A3 | 2 | F3 | R01 | B034 | E2 |
| M001543-A4 | 2 | F3 | R01 | B034 | E3 |
| M001543-A5 | 2 | F3 | R01 | B034 | E4 |
| M001544-A1 | 2 | F3 | R01 | B034 | E5 |
| M001544-A2 | 2 | F3 | R01 | B034 | E6 |
| M001544-A3 | 2 | F3 | R01 | B034 | E7 |
| M001544-A4 | 2 | F3 | R01 | B034 | E8 |
| M001544-A5 | 2 | F3 | R01 | B034 | E9 |
| M001545-A1 | 2 | F3 | R01 | B034 | F1 |
| M001545-A2 | 2 | F3 | R01 | B034 | F2 |
| M001545-A3 | 2 | F3 | R01 | B034 | F3 |
| M001545-A4 | 2 | F3 | R01 | B034 | F4 |
| M001545-A5 | 2 | F3 | R01 | B034 | F5 |
| M001546-A1 | 2 | F3 | R01 | B034 | F6 |
| M001546-A2 | 2 | F3 | R01 | B034 | F7 |
| M001546-A3 | 2 | F3 | R01 | B034 | F8 |
| M001546-A4 | 2 | F3 | R01 | B034 | F9 |
| M001546-A5 | 2 | F3 | R01 | B034 | G1 |
| M001547-A1 | 2 | F3 | R01 | B034 | G2 |
| M001547-A2 | 2 | F3 | R01 | B034 | G3 |
| M001547-A3 | 2 | F3 | R01 | B034 | G4 |
| M001547-A4 | 2 | F3 | R01 | B034 | G5 |

… (176 more rows in the original file)

## pmg\_study.db

[Open the file](inputs/pmg_study.db) · SQLite database, 628 KB

**Table: site** (3 rows)

| site\_code | site\_name | coordinator |
|---|---|---|
| SB | Salmon Bay Midwifery Center | Delia Hansen |
| CR | Cedar River Women's Clinic | Kevin Duncan |
| PG | Port Gardner Mother and Infant Clinic | Michelle Henderson |

**Table: codelist** (27 rows)

| codelist | code | label | redcap\_code | lab\_code |
|---|---|---|---|---|
| visit\_code | V01 | Week 2 | week\_2\_arm\_1 | Wk 2 |
| visit\_code | V02 | Week 6 | week\_6\_arm\_1 | Wk 6 |
| visit\_code | V03 | Week 12 | week\_12\_arm\_1 | Wk 12 |
| visit\_code | V04 | Week 24 | week\_24\_arm\_1 | Wk 24 |
| study\_status | A | Active | 1 |   |
| study\_status | C | Completed week 24 | 2 |   |
| study\_status | W | Withdrawn | 3 |   |
| study\_status | L | Lost to follow-up | 4 |   |
| infant\_sex | M | Male | 1 |   |
| infant\_sex | F | Female | 2 |   |
| delivery\_mode | VAG | Vaginal | 1 |   |
| delivery\_mode | CSP | Cesarean, planned | 2 |   |
| delivery\_mode | CSE | Cesarean, unplanned | 3 |   |
| feeding\_status | EBF | Exclusive human milk | 1 |   |
| feeding\_status | MIX | Human milk and formula | 2 |   |

… (12 more rows in the original file)

**Table: participant** (192 rows)

| participant\_id | site\_code | enrol\_date | maternal\_age\_yr | parity | infant\_dob | infant\_sex | gest\_age\_days | delivery\_mode | study\_status | status\_date | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-0001 | PG | 2025-03-11 | 33 | 0 | 2025-03-03 | F | 281 | VAG | C | 2025-08-14 | L2025-03 |
| SB-0001 | SB | 2025-03-11 | 31 | 1 | 2025-03-06 | F | 269 | VAG | W | 2025-05-09 | L2025-03 |
| SB-0002 | SB | 2025-03-12 | 31 | 1 | 2025-03-09 | F | 269 | CSP | C | 2025-08-18 | L2025-03 |
| CR-0001 | CR | 2025-03-18 | 38 | 0 | 2025-03-14 | F | 272 | CSE | C | 2025-08-29 | L2025-03 |
| PG-0002 | PG | 2025-03-18 | 27 | 0 | 2025-03-17 | M | 277 | VAG | C | 2025-09-10 | L2025-03 |
| SB-0003 | SB | 2025-03-19 | 33 | 0 | 2025-03-13 | F | 273 | VAG | C | 2025-08-26 | L2025-03 |
| CR-0002 | CR | 2025-03-21 | 35 | 0 | 2025-03-13 | M | 270 | VAG | C | 2025-09-23 | L2025-03 |
| PG-0003 | PG | 2025-03-21 | 26 | 2 | 2025-03-15 | M | 265 | VAG | W | 2025-06-20 | L2025-03 |
| CR-0003 | CR | 2025-03-21 | 33 | 0 | 2025-03-18 | M | 278 | VAG | C | 2025-08-29 | L2025-03 |
| SB-0004 | SB | 2025-03-26 | 32 | 0 | 2025-03-19 | M | 271 | VAG | C | 2025-09-08 | L2025-03 |
| CR-0004 | CR | 2025-03-26 | 36 | 0 | 2025-03-25 | F | 282 | VAG | C | 2025-09-17 | L2025-03 |
| SB-0005 | SB | 2025-03-27 | 27 | 1 | 2025-03-25 | F | 266 | CSP | C | 2025-09-08 | L2025-03 |
| PG-0004 | PG | 2025-03-27 | 32 | 0 | 2025-03-19 | M | 281 | VAG | C | 2025-09-05 | L2025-03 |
| CR-0005 | CR | 2025-03-28 | 34 | 1 | 2025-03-26 | M | 273 | CSE | C | 2025-09-12 | L2025-03 |
| CR-0006 | CR | 2025-03-31 | 23 | 1 | 2025-03-27 | F | 279 | VAG | C | 2025-09-18 | L2025-03 |

… (177 more rows in the original file)

**Table: visit** (588 rows)

| visit\_id | participant\_id | visit\_code | visit\_date | infant\_age\_days | window\_flag | infant\_weight\_g | infant\_length\_cm | infant\_hc\_cm | feeding\_status | milk\_collected | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-0001-V01 | PG-0001 | V01 | 2025-03-20 | 17 | IN | 3430 | 51.9 | 35.7 | EBF | 1 | L2025-03 |
| PG-0001-V02 | PG-0001 | V02 | 2025-04-17 | 45 | IN | 4430 | 55.4 | 36.4 | EBF | 1 | L2025-04 |
| PG-0001-V03 | PG-0001 | V03 | 2025-05-27 | 85 | IN | 5320 | 59.7 | 38.8 | MIX | 1 | L2025-05 |
| PG-0001-V04 | PG-0001 | V04 | 2025-08-14 | 164 | IN | 6490 | 65.1 | 41.7 | EBF | 1 | L2025-08 |
| SB-0001-V01 | SB-0001 | V01 | 2025-04-01 | 26 | OUT | 4410 | 54.2 | 36.7 | EBF | 1 | L2025-04 |
| SB-0001-V02 | SB-0001 | V02 | 2025-04-22 | 47 | IN | 5350 | 56.7 | 37.6 | EBF | 1 | L2025-04 |
| SB-0002-V01 | SB-0002 | V01 | 2025-03-24 | 15 | IN | 3700 | 53.9 | 34.9 | EBF | 1 | L2025-03 |
| SB-0002-V02 | SB-0002 | V02 | 2025-04-22 | 44 | IN | 4790 | 57.5 | 37.1 | EBF | 1 | L2025-04 |
| SB-0002-V03 | SB-0002 | V03 | 2025-06-20 | 103 | OUT | 6400 | 62.9 | 39.9 | EBF | 0 | L2025-06 |
| SB-0002-V04 | SB-0002 | V04 | 2025-08-18 | 162 | IN | 7150 | 67.4 | 41.6 | MIX | 1 | L2025-08 |
| CR-0001-V01 | CR-0001 | V01 | 2025-03-31 | 17 | IN | 3840 | 50.4 | 36 | MIX | 1 | L2025-03 |
| CR-0001-V02 | CR-0001 | V02 | 2025-04-28 | 45 | IN | 4950 | 54.6 | 37.7 | MIX | 0 | L2025-04 |
| CR-0001-V03 | CR-0001 | V03 | 2025-06-05 | 83 | IN | 6010 | 58 | 40.3 | MIX | 1 | L2025-06 |
| CR-0001-V04 | CR-0001 | V04 | 2025-08-29 | 168 | IN | 7200 | 63.7 | 42.6 | WEAN | 0 | L2025-08 |
| PG-0002-V01 | PG-0002 | V01 | 2025-04-01 | 15 | IN | 3890 | 50.6 | 35.4 | EBF | 1 | L2025-04 |

… (573 more rows in the original file)

**Table: specimen** (534 rows)

| specimen\_id | visit\_id | collect\_date | collect\_time | expression\_method | volume\_ml | received\_date | receipt\_temp\_c | condition\_code | load\_id |
|---|---|---|---|---|---|---|---|---|---|
| M001001 | PG-0001-V01 | 2025-03-20 | 08:40 | HE | 39 | 2025-03-24 | -74 | FS | L2025-03 |
| M001002 | CR-0002-V01 | 2025-03-27 | 08:15 | EP | 59 | 2025-03-31 | -73 | FS | L2025-03 |
| M001003 | SB-0002-V01 | 2025-03-24 | 08:25 | EP | 12 | 2025-03-31 | -70 | FS | L2025-03 |
| M001004 | SB-0003-V01 | 2025-03-28 | 10:30 | EP | 45 | 2025-03-31 | -69 | FS | L2025-03 |
| M001005 | CR-0001-V01 | 2025-03-31 | 09:25 | EP | 75 | 2025-04-07 | -12 | PT | L2025-04 |
| M001006 | CR-0003-V01 | 2025-04-01 | 13:30 | EP | 61 | 2025-04-07 | -70 | FS | L2025-04 |
| M001007 | PG-0003-V01 | 2025-03-31 | 08:25 | EP | 37 | 2025-04-07 | -69 | FS | L2025-04 |
| M001008 | PG-0002-V01 | 2025-04-01 | 14:10 | MP | 8 | 2025-04-07 | -79 | FS | L2025-04 |
| M001009 | PG-0004-V01 | 2025-04-02 | 11:05 | EP | 10 | 2025-04-07 | -77 | FS | L2025-04 |
| M001010 | SB-0001-V01 | 2025-04-01 | 13:10 | EP | 49 | 2025-04-07 | -67 | FS | L2025-04 |
| M001011 | SB-0004-V01 | 2025-04-01 | 09:00 | HE | 59 | 2025-04-07 | -71 | FS | L2025-04 |
| M001012 | CR-0005-V01 | 2025-04-09 | 15:10 | EP | 83 | 2025-04-14 | -74 | FS | L2025-04 |
| M001013 | CR-0004-V01 | 2025-04-09 | 10:55 | EP | 38 | 2025-04-14 | -68 | FS | L2025-04 |
| M001014 | CR-0006-V01 | 2025-04-11 | 09:00 | EP | 15 | 2025-04-14 | -71 | FS | L2025-04 |
| M001015 | SB-0005-V01 | 2025-04-08 | 09:55 | MP | 127 | 2025-04-14 | -76 | FS | L2025-04 |

… (519 more rows in the original file)

**Table: aliquot** (2,668 rows)

| aliquot\_id | specimen\_id | volume\_ml | aliquot\_status | freezer | rack | box | position | load\_id |
|---|---|---|---|---|---|---|---|---|
| M001001-A1 | M001001 | 2 | USED |   |   |   |   | L2025-03 |
| M001001-A2 | M001001 | 2 | IN | F2 | R01 | B001 | A2 | L2025-03 |
| M001001-A3 | M001001 | 2 | IN | F2 | R01 | B001 | A3 | L2025-03 |
| M001001-A4 | M001001 | 2 | IN | F2 | R01 | B001 | A4 | L2025-03 |
| M001001-A5 | M001001 | 2 | IN | F2 | R01 | B001 | A5 | L2025-03 |
| M001002-A1 | M001002 | 2 | USED |   |   |   |   | L2025-03 |
| M001002-A2 | M001002 | 2 | IN | F2 | R01 | B001 | A7 | L2025-03 |
| M001002-A3 | M001002 | 2 | IN | F2 | R01 | B001 | A8 | L2025-03 |
| M001002-A4 | M001002 | 2 | IN | F2 | R01 | B001 | A9 | L2025-03 |
| M001002-A5 | M001002 | 2 | IN | F2 | R01 | B001 | B1 | L2025-03 |
| M001003-A1 | M001003 | 2 | USED |   |   |   |   | L2025-03 |
| M001003-A2 | M001003 | 2 | IN | F2 | R01 | B001 | B3 | L2025-03 |
| M001003-A3 | M001003 | 2 | IN | F2 | R01 | B001 | B4 | L2025-03 |
| M001003-A4 | M001003 | 2 | IN | F2 | R01 | B001 | B5 | L2025-03 |
| M001003-A5 | M001003 | 2 | IN | F2 | R01 | B001 | B6 | L2025-03 |

… (2,653 more rows in the original file)

**Table: hma\_result** (543 rows)

| aliquot\_id | run\_datetime | fat\_g\_dl | crude\_protein\_g\_dl | true\_protein\_g\_dl | carbohydrate\_g\_dl | total\_solids\_g\_dl | energy\_kcal\_dl | remark | is\_reported | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|
| M001001-A1 | 2025-04-02 09:32 | 4.2 | 1.2 | 1 | 7.8 | 13.4 | 75 |   | 1 | L2025-04 |
| M001002-A1 | 2025-04-09 09:32 | 4.5 | 1.4 | 1.1 | 7.5 | 13.6 | 77 |   | 1 | L2025-04 |
| M001003-A1 | 2025-04-09 09:36 | 3 | 1.8 | 1.5 | 7.8 | 12.8 | 66 |   | 1 | L2025-04 |
| M001004-A1 | 2025-04-09 09:41 | 6.8 | 1.3 | 1.1 | 8.2 | 16.5 | 101 |   | 1 | L2025-04 |
| M001005-A1 | 2025-04-16 09:32 | 4.2 | 1.5 | 1.3 | 7.4 | 13.3 | 75 |   | 1 | L2025-04 |
| M001006-A1 | 2025-04-16 09:36 | 3.1 | 1.6 | 1.3 | 8 | 12.9 | 67 |   | 1 | L2025-04 |
| M001007-A1 | 2025-04-16 09:42 | 3.3 | 1.7 | 1.4 | 8 | 13.2 | 70 |   | 1 | L2025-04 |
| M001008-A1 | 2025-04-16 09:47 | 4.4 | 1.6 | 1.3 | 7.7 | 13.9 | 78 |   | 1 | L2025-04 |
| M001009-A1 | 2025-04-16 09:51 | 4.3 | 1.6 | 1.3 | 8 | 14.1 | 78 |   | 1 | L2025-04 |
| M001010-A1 | 2025-04-16 09:56 | 4.5 | 1.4 | 1.2 | 7.3 | 13.4 | 77 |   | 1 | L2025-04 |
| M001011-A1 | 2025-04-16 10:00 | 2.4 | 1.4 | 1.1 | 8 | 12 | 60 |   | 1 | L2025-04 |
| M001012-A1 | 2025-04-23 09:32 | 3.7 | 1.5 | 1.2 | 8 | 13.4 | 72 |   | 1 | L2025-04 |
| M001013-A1 | 2025-04-23 09:38 | 4.8 | 1.8 | 1.5 | 7.8 | 14.6 | 83 |   | 1 | L2025-04 |
| M001014-A1 | 2025-04-23 09:44 | 3.9 | 1.7 | 1.4 | 7.8 | 13.6 | 74 |   | 1 | L2025-04 |
| M001015-A1 | 2025-04-23 09:50 | 5 | 1.6 | 1.3 | 7.9 | 14.7 | 84 |   | 1 | L2025-04 |

… (528 more rows in the original file)

**Table: load\_log** (80 rows)

| load\_id | source | target\_table | load\_date | loaded\_by | rows\_in | rows\_inserted | rows\_updated | rows\_unchanged | rows\_duplicate | rows\_excluded | rows\_held | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L2025-03 | PMG\_redcap\_2025-04-01.csv \[enrolment\] | participant | 2025-04-04 | D. Schmidt | 16 | 15 | 0 | 1 | 0 | 0 | 0 |   |
| L2025-03 | PMG\_redcap\_2025-04-01.csv \[visits\] | visit | 2025-04-04 | D. Schmidt | 10 | 6 | 0 | 4 | 0 | 0 | 0 |   |
| L2025-03 | Receipt\_log\_2025-03.xlsx \[Receipt\] | specimen | 2025-04-04 | D. Schmidt | 4 | 4 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-03 | Receipt\_log\_2025-03.xlsx \[Storage\] | aliquot | 2025-04-04 | D. Schmidt | 20 | 20 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | PMG\_redcap\_2025-05-01.csv \[enrolment\] | participant | 2025-05-05 | D. Schmidt | 17 | 13 | 0 | 4 | 0 | 0 | 0 |   |
| L2025-04 | PMG\_redcap\_2025-05-01.csv \[visits\] | visit | 2025-05-05 | D. Schmidt | 22 | 22 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | Receipt\_log\_2025-04.xlsx \[Receipt\] | specimen | 2025-05-05 | D. Schmidt | 18 | 18 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | Receipt\_log\_2025-04.xlsx \[Storage\] | aliquot | 2025-05-05 | D. Schmidt | 90 | 90 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-04 | HMA\_export\_2025-04.csv | hma\_result | 2025-05-05 | D. Schmidt | 34 | 17 | 0 | 0 | 2 | 15 | 0 | excluded = instrument check and control rows |
| L2025-05 | PMG\_redcap\_2025-06-01.csv \[enrolment\] | participant | 2025-06-04 | D. Schmidt | 15 | 13 | 0 | 2 | 0 | 0 | 0 |   |
| L2025-05 | PMG\_redcap\_2025-06-01.csv \[visits\] | visit | 2025-06-04 | D. Schmidt | 32 | 30 | 0 | 2 | 0 | 0 | 0 |   |
| L2025-05 | Receipt\_log\_2025-05.xlsx \[Receipt\] | specimen | 2025-06-04 | D. Schmidt | 26 | 26 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-05 | Receipt\_log\_2025-05.xlsx \[Storage\] | aliquot | 2025-06-04 | D. Schmidt | 130 | 130 | 0 | 0 | 0 | 0 | 0 |   |
| L2025-05 | HMA\_export\_2025-05.csv | hma\_result | 2025-06-04 | D. Schmidt | 44 | 29 | 0 | 0 | 3 | 12 | 0 | excluded = instrument check and control rows |
| L2025-06 | Query\_responses\_2025-06.xlsx | query\_log | 2025-07-07 | D. Schmidt | 1 | 0 | 1 | 0 | 0 | 0 | 0 | updated = queries closed |

… (65 more rows in the original file)

**Table: query\_log** (23 rows)

| query\_id | load\_id | opened\_date | sent\_to | source | record\_key | field | value\_received | issue | status | response | closed\_date | closed\_load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q-202505-01 | L2025-05 | 2025-06-04 | Michelle Henderson | PMG\_redcap\_2025-06-01.csv | PG-0004-V02 | infant\_weight\_g | 3440 | Infant weight is lower than at V01 (3860 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2025-07-07 | L2025-06 |
| Q-202506-01 | L2025-06 | 2025-07-07 | Michelle Henderson | PMG\_redcap\_2025-07-01.csv | PG-0007-V02 | infant\_length\_cm | 22.4 | Infant length is below the hard minimum of 40 cm. Set to NULL. Please check the value and unit. | CLOSED | Entered in inches. Corrected in REDCap. | 2025-08-04 | L2025-07 |
| Q-202506-02 | L2025-06 | 2025-07-07 | Delia Hansen | PMG\_redcap\_2025-07-01.csv | SB-0011-V02 | milk\_collected | 1 | Milk recorded as collected but no specimen received at the lab. | CLOSED | Sample not kept, volume too low. | 2025-08-04 | L2025-07 |
| Q-202507-01 | L2025-07 | 2025-08-04 | Bradley Meyer | HMA\_export\_2025-07.csv | M001109-A1 | fat\_g\_dl | 9.9 | Fat is above the soft maximum of 9.0 g/dL. Please confirm the result. | CLOSED | Confirmed. Hind milk sample. Leave as reported. | 2025-09-04 | L2025-08 |
| Q-202508-01 | L2025-08 | 2025-09-04 | Delia Hansen | PMG\_redcap\_2025-09-01.csv | SB-0024-V02 | infant\_weight\_g | 3230 | Infant weight is lower than at V01 (3540 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2025-10-06 | L2025-09 |
| Q-202509-01 | L2025-09 | 2025-10-06 | Kevin Duncan | PMG\_redcap\_2025-10-01.csv | CR-0012-V03 | infant\_length\_cm | 24.8 | Infant length is below the hard minimum of 40 cm. Set to NULL. Please check the value and unit. | CLOSED | Entered in inches. Corrected in REDCap. | 2025-11-04 | L2025-10 |
| Q-202510-01 | L2025-10 | 2025-11-04 | Delia Hansen | PMG\_redcap\_2025-11-01.csv | SB-0031-V02 | milk\_collected | 1 | Milk recorded as collected but no specimen received at the lab. | CLOSED | Container broke in transit, not logged by lab. | 2025-12-04 | L2025-11 |
| Q-202511-01 | L2025-11 | 2025-12-04 | Michelle Henderson | PMG\_redcap\_2025-12-01.csv | PG-0015-V04 | infant\_weight\_g | 5410 | Infant weight is lower than at V03 (5830 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-01-05 | L2025-12 |
| Q-202511-02 | L2025-11 | 2025-12-04 | Bradley Meyer | HMA\_export\_2025-11.csv | M001291-A1 | fat\_g\_dl | 9.8 | Fat is above the soft maximum of 9.0 g/dL. Please confirm the result. | CLOSED | Confirmed. Hind milk sample. Leave as reported. | 2026-01-05 | L2025-12 |
| Q-202512-01 | L2025-12 | 2026-01-05 | Kevin Duncan | PMG\_redcap\_2026-01-01.csv | CR-0027-V02 | infant\_weight\_g | 3470 | Infant weight is lower than at V01 (3780 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-02-04 | L2026-01 |
| Q-202601-01 | L2026-01 | 2026-02-04 | Michelle Henderson | PMG\_redcap\_2026-02-01.csv | PG-0025-V04 | infant\_weight\_g | 6180 | Infant weight is lower than at V03 (6490 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-03-04 | L2026-02 |
| Q-202601-02 | L2026-01 | 2026-02-04 | Delia Hansen | PMG\_redcap\_2026-02-01.csv | SB-0027-V04 | milk\_collected | 1 | Milk recorded as collected but no specimen received at the lab. | CLOSED | Mother declined to leave the sample. None to send. | 2026-03-04 | L2026-02 |
| Q-202602-01 | L2026-02 | 2026-03-04 | Kevin Duncan | PMG\_redcap\_2026-03-01.csv | CR-0030-V03 | infant\_weight\_g | 4140 | Infant weight is lower than at V02 (4450 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-04-06 | L2026-03 |
| Q-202602-02 | L2026-02 | 2026-03-04 | Bradley Meyer | HMA\_export\_2026-02.csv | M001430-A1 | fat\_g\_dl | 10.4 | Fat is above the soft maximum of 9.0 g/dL. Please confirm the result. | CLOSED | Confirmed. Hind milk sample. Leave as reported. | 2026-04-06 | L2026-03 |
| Q-202603-01 | L2026-03 | 2026-04-06 | Michelle Henderson | PMG\_redcap\_2026-04-01.csv | PG-0032-V04 | infant\_weight\_g | 5410 | Infant weight is lower than at V03 (5940 g). Please check against the source form. | CLOSED | Entry error. Corrected in REDCap. | 2026-05-04 | L2026-04 |

… (8 more rows in the original file)

**Table: held\_record** (7 rows)

| held\_id | load\_id | source | target\_table | record\_json | query\_id | status | released\_load\_id |
|---|---|---|---|---|---|---|---|
| 1 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Receipt\] | specimen | {"Barcode": "M001511", "Participant": "PG-0035", "Visit": "Wk 6", "Collected": "2026-04-09", "Time": "10:00", "Method": "E", "Vol (mL)": 43, "Rec'd": "2026-04-13", "Temp (C)": -75, "Cond": 1, "# Aliq": 5} | Q-202604-03 | HELD |   |
| 2 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A1", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E2"} | Q-202604-03 | HELD |   |
| 3 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A2", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E3"} | Q-202604-03 | HELD |   |
| 4 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A3", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E4"} | Q-202604-03 | HELD |   |
| 5 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A4", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E5"} | Q-202604-03 | HELD |   |
| 6 | L2026-04 | Receipt\_log\_2026-04.xlsx \[Storage\] | aliquot | {"Aliquot": "M001511-A5", "Vol (mL)": 2.0, "Freezer": "F3", "Rack": "R01", "Box": "B032", "Pos": "E6"} | Q-202604-03 | HELD |   |
| 7 | L2026-04 | HMA\_export\_2026-04.csv | hma\_result | {"Sample ID": "M001511-A1", "Run time": "22-Apr-2026 10:01", "Fat": 2.8, "Crude protein": 1.4, "True protein": 1.1, "Carbohydrate": 7.9, "Total solids": 12.3, "Energy": 63, "Remark": ""} | Q-202604-03 | HELD |   |

**Table: audit\_log** (235 rows)

| audit\_id | table\_name | record\_key | column\_name | old\_value | new\_value | reason | load\_id |
|---|---|---|---|---|---|---|---|
| 1 | participant | CR-0002 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 2 | participant | CR-0002 | status\_date |   | 2025-09-23 | Status change in REDCap | L2025-09 |
| 3 | participant | CR-0004 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 4 | participant | CR-0004 | status\_date |   | 2025-09-17 | Status change in REDCap | L2025-09 |
| 5 | participant | CR-0005 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 6 | participant | CR-0005 | status\_date |   | 2025-09-12 | Status change in REDCap | L2025-09 |
| 7 | participant | CR-0006 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 8 | participant | CR-0006 | status\_date |   | 2025-09-18 | Status change in REDCap | L2025-09 |
| 9 | participant | CR-0007 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 10 | participant | CR-0007 | status\_date |   | 2025-09-24 | Status change in REDCap | L2025-09 |
| 11 | participant | CR-0013 | study\_status | A | W | Status change in REDCap | L2025-09 |
| 12 | participant | CR-0013 | status\_date |   | 2025-09-09 | Status change in REDCap | L2025-09 |
| 13 | participant | PG-0002 | study\_status | A | C | Status change in REDCap | L2025-09 |
| 14 | participant | PG-0002 | status\_date |   | 2025-09-10 | Status change in REDCap | L2025-09 |
| 15 | participant | PG-0004 | study\_status | A | C | Status change in REDCap | L2025-09 |

… (220 more rows in the original file)

**Table: schema\_version** (4 rows)

| version | applied\_date | description |
|---|---|---|
| 1.0 | 2025-03-28 | First release: participant, visit, specimen, aliquot |
| 1.1 | 2025-06-04 | Added hma\_result |
| 1.2 | 2025-09-04 | Added audit\_log and held\_record |
| 1.3 | 2025-11-04 | Added site coordinator, window\_flag; freezer position made unique |
