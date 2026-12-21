# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Equipment\_Change\_Log\_June\_2026.xlsx

[Open the file](inputs/Equipment_Change_Log_June_2026.xlsx) · Excel workbook, 7 KB

**Sheet: June 2026**

| Equipment Change Log, June 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Facilities and Equipment. Kept by J. Huang. Form F-044. |   |   |   |   |   |   |   |
| Date | System | Type | Description | From | To | Change Control | Entered |
| 2026-06-01 | FRZ-13 | New | -80 freezer, finished goods. Thermo TSX60086A, s/n 1131260701260412. Owner Distribution. |   | Rm 140 | CC-26-011 | JH |
| 2026-06-04 | INC-02 | Moved | Relocated to make room for new bench | Rm 118 | Rm 121 | CC-26-014 | JH |
| 2026-06-05 | REF-03 | Owner change | Fresh grafts now picked by Distribution. Unit has not moved. | Processing | Distribution | - | JH |
| 2026-06-09 | AUT-02 | PM | Door gasket replaced, same part number |   |   | - | JH |
| 2026-06-11 | FRZ-07 | Out of service | Failed mapping, DEV-26-028. Emptied to FRZ-01. Gasket on order, ETA July 10. | Active | Out of Service | - | JH |
| 2026-06-15 | LYO-02 | PM | Vacuum pump oil changed before requal |   |   | - | JH |
| 2026-06-16 | FRZ-13 | Released | Placed in service |   | Active | CC-26-011 | JH |
| 2026-06-17 | FRZ-03 | Contents moved | Moved to FRZ-13 | FRZ-03 | FRZ-13 | CC-26-011 | JH |
| 2026-06-18 | BSC-02 | PM | UV lamp replaced, same part number |   |   | - | JH |
| 2026-06-22 | CLR-03 | Part replaced | Ceiling HEPA filter H-3 replaced, s/n 26-118804 |   |   | CC-26-016 | JH |
| 2026-06-22 | FRZ-03 | Retired | Defrosted, decontaminated, picked up for disposal. Tag DT-26-03. | Active | Retired | CC-26-011 | JH |
| 2026-06-22 | CSV-03 | Version change | Label printing system moved to production on new version | LabelView Pro 8.2 | LabelView Pro 9.1 | CC-26-010 | JH |
| 2026-06-22 | WSH-01 | Repair pending | Dryer heater element failed, wash and thermal stages unaffected. Part ETA July 17. |   |   | - | JH |
| 2026-06-23 | SLR-05 | New | Tray sealer, packaging. Belco BM 2020-S, s/n BM-14487. Owner Processing. |   | Rm 135 | CC-26-012 | JH |
| 2026-06-25 | MIL-01 | PM | Spindle lubrication, 6-month |   |   | - | JH |
| 2026-06-29 | REF-04 | No change | Still tagged out, compressor quote approved, part on order |   |   | - | JH |

## QA-SOP-031\_Validation\_Tracking\_Database\_Rev4.docx

[Open the file](inputs/QA-SOP-031_Validation_Tracking_Database_Rev4.docx) · Word document, 41 KB

#### QA-SOP-031 Validation Tracking Database

| Revision | 4                     | Effective   | 15-Sep-2025                     |
|----------|-----------------------|-------------|---------------------------------|
| Author   | E. Torres, Validation | Approved    | A. Carroll, Director of Quality |
| Replaces | Rev 3, 01-Mar-2024    | Next review | September 2027                  |

#### 1. Purpose and scope

1.1 The Validation Tracking Database (VTD-001) is the single list of validated equipment, rooms, utilities, processes, dose families and computerized systems, and of the work that keeps them validated. It supports 21 CFR 1271.200 and 1271.230 and the AATB Standards.

1.2 It is an index. The signed protocol, report or certificate in Document Control is the official record.

1.3 VTD-001 is reissued once a month with an as-of date of the last day of the month. The file name carries that date.

#### 2. Responsibilities

| **Role**                 | **Does**                                                                            |
|--------------------------|-------------------------------------------------------------------------------------|
| Validation Engineer      | Keeps VTD-001, issues the monthly update                                            |
| Document Control         | Collects the month's packets and sends them for entry                               |
| Facilities and Equipment | Keeps the equipment change log, Form F-044                                          |
| QA Specialist            | Approves validation reports, keeps the deviation log, reviews each issue of VTD-001 |
| Director of Quality      | Approves extensions, Form F-031-2                                                   |

#### 3. Systems tab

3.1 One row per system, in System ID order. Retired systems keep their row.

3.2 Lifecycle is Active, Out of Service or Retired. A new system is added as Active when it is installed. In Service is the date it was released for use, and stays blank until then.

3.3 Location, owner, model, version and serial number are kept current from the equipment change log. Preventive maintenance and like-for-like parts are not entered in VTD-001.

3.4 Requal activity, interval and risk class come from this table.

| **Prefix** | **Category**              | **Requal activity** | **Interval, months** | **Risk class** |
|------------|---------------------------|---------------------|----------------------|----------------|
| AUT        | Steam autoclave           | RQ                  | 12                   | A              |
| BSC        | Biosafety cabinet         | CERT                | 6                    | A              |
| CEN        | Centrifuge                | RQ                  | 24                   | B              |
| CLR        | Classified room           | CERT                | 6                    | A              |
| CSV        | Computerized system       | CSV                 | 36                   | B              |
| DSE        | Sterilization dose family | DA                  | 3                    | A              |
| FRZ        | Ultra-low freezer         | RQ                  | 24                   | A              |
| GRN        | Bone mill                 | RQ                  | 36                   | B              |
| INC        | Incubator                 | RQ                  | 12                   | B              |
| LYO        | Lyophilizer               | RQ                  | 12                   | A              |
| MIL        | CNC allograft mill        | RQ                  | 36                   | B              |
| MST        | Moisture analyzer         | RQ                  | 12                   | B              |
| PRC        | Validated process         | PV                  | 24                   | A              |
| PW         | Purified water system     | RQ                  | 12                   | A              |
| REF        | Refrigerator              | RQ                  | 24                   | A              |
| SHP        | Qualified shipper         | PQ                  | 36                   | B              |
| SLR        | Heat sealer               | RQ                  | 12                   | A              |
| WSH        | Washer-disinfector        | RQ                  | 12                   | A              |

#### 4. Activities tab

4.1 One row per activity per system. A certificate that covers several systems gets one row for each, all with the same report number.

4.2 Activity IDs run VA-YY-### within the year. New activities take the next numbers in order of execution start, then System ID.

4.3 An activity is entered once its execution has started, and the same row is updated until it closes.

| **Record status** | **Meaning on the as-of date**                                                             |
|-------------------|-------------------------------------------------------------------------------------------|
| In Progress       | Execution started and not finished. Exec End, Report Approved and Outcome are blank.      |
| In Review         | Execution finished, report not yet approved by QA. Report Approved and Outcome are blank. |
| Closed            | Report approved by QA on or before the as-of date.                                        |

4.4 Scope is Full when the activity covers everything the requalification protocol requires. IQ and OQ on their own, and verification after a change (VER), are Partial. PQ, IOPQ and all periodic activities are Full.

4.5 Outcome is Pass, Pass with Deviation, or Fail. A cabinet or room repaired and retested in the same visit is judged on the as-left result and entered as Pass with Deviation.

4.6 A report can be approved as passing with a minor deviation open. A major deviation must be closed first.

#### 5. Results tab

5.1 Results are entered when the activity is Closed. Enter one row per test code per run. Use run labels such as 1, 2, 3, Empty, Loaded, Low, High, As found, As left. Use a dash for a single result.

5.2 Where the source gives several points, enter the worst case.

5.3 Where an as-found test fails and is repeated, enter both. Tests that were not repeated get one row.

5.4 Use the units and limits on the Lookups tab. If the source is in another unit, convert it and put the original value in Comment. 1 m³ is 35.315 ft³. Round particle counts to the nearest 10.

#### 6. Deviations tab

6.1 One row for each validation deviation, taken from the QA deviation log, with its activity ID. Status is Open or Closed on the as-of date.

#### 7. Last Qualified, Next Due and Status

7.1 Last Qualified is the Exec End of the latest Closed, Full activity with an outcome of Pass or Pass with Deviation. Last Activity ID is the ID of that activity. Partial, failed and unapproved work does not move it.

7.2 Next Due is the last day of the month that falls one interval after Last Qualified. Example: last qualified 12-Nov-2025, interval 6 months, next due 31-May-2026.

7.3 An approved extension goes in Extended Due with its reference. It is used in place of Next Due for Status and the Due List, and is cleared when the requalification closes. Next Due itself does not change.

7.4 Status is the first line of this table that applies.

| **Status**       | **Applies when**                                                                                    |
|------------------|-----------------------------------------------------------------------------------------------------|
| Retired          | Lifecycle is Retired                                                                                |
| Not Validated    | The latest Closed activity with an outcome of Fail has not been followed by a passing Full activity |
| Suspended        | Lifecycle is Out of Service                                                                         |
| In Qualification | There is no passing, Closed, Full activity yet                                                      |
| Overdue          | The due date is before the as-of date                                                               |
| Due Soon         | The due date is on or before the last day of the third month after the as-of month                  |
| Validated        | None of the above                                                                                   |

7.5 Next Due is blank for systems that are Retired, Not Validated, Suspended or In Qualification. Last Qualified is kept.

#### 8. Due List and Cover

8.1 The first block of the Due List shows every Overdue and Due Soon system by due date, then System ID. The second block shows systems that are Not Validated, In Qualification or Suspended. Use Comment for anything the schedulers need to know.

8.2 The Cover carries the as-of date, the count of systems by status and the review lines. Reviewed by and Reviewed on are filled in by QA.

#### 9. Change Log

9.1 Every issue is traceable. Enter one line for each record added to Systems, Activities or Deviations, one line for each field changed on an existing record, and one line for a change to the workbook itself. Closing an open activity or deviation is a single line. Give the old value, the new value and the source.

9.2 Results rows are covered by the line for their activity. Last Qualified, Last Activity ID, Next Due and Status are not logged.

9.3 The log restarts at CL-YY-001 each January.

#### 10. Revision history

| **Rev** | **Date**    | **Change**                                                       |
|---------|-------------|------------------------------------------------------------------|
| 4       | 15-Sep-2025 | Extensions added. Due Soon changed from 60 days to three months. |
| 3       | 01-Mar-2024 | Results tab added, effective for activities from January 2025.   |
| 2       | 10-Jan-2023 | Moved from paper index to Excel.                                 |

## VTD-001\_2026-05-31.xlsx

[Open the file](inputs/VTD-001_2026-05-31.xlsx) · Excel workbook, 61 KB

**Sheet: Cover**

| Glassell Tissue Services, Inc. |   |
|---|---|
| Validation Tracking Database |   |
| Document no. | VTD-001 |
| Governing procedure | QA-SOP-031 Rev 4 |
| As-of date | 2026-05-31 |
| Prepared by | E. Torres |
| Prepared on | 2026-06-03 |
| Reviewed by | J. Vargas |
| Reviewed on | 2026-06-04 |
| Status | Systems |
| Validated | 36 |
| Due Soon | 24 |
| Overdue | 1 |
| Not Validated | 0 |
| In Qualification | 0 |
| Suspended | 1 |
| Retired | 2 |
| Total | 64 |
| Activities before January 2023 are in the paper validation binders. Results are entered for activities started January 2025 or later. |   |

**Sheet: Systems**

| System ID | Description | Category | Make / Model / Version | Serial No. | Location | Owner | Risk Class | Lifecycle | In Service | Requal Activity | Interval (mo) | Last Qualified | Last Activity ID | Next Due | Extended Due |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AUT-01 | Autoclave, instrument prep | Steam autoclave | Getinge 533LS | SEU1640227 | Rm 112 | Processing | A | Active | 2016-11-02 | RQ | 12 | 2025-06-19 | VA-25-032 | 2026-06-30 |   |
| AUT-02 | Autoclave, packaging | Steam autoclave | Steris AMSCO 400 | 033411805 | Rm 126 | Processing | A | Active | 2018-05-14 | RQ | 12 | 2025-10-16 | VA-25-048 | 2026-10-31 |   |
| BSC-01 | Biosafety cabinet, Suite 1 | Biosafety cabinet | Baker SterilGARD SG604 | 118342 | Rm 131 | Processing | A | Active | 2017-02-20 | CERT | 6 | 2025-12-09 | VA-25-058 | 2026-06-30 |   |
| BSC-02 | Biosafety cabinet, Suite 1 | Biosafety cabinet | Baker SterilGARD SG604 | 118343 | Rm 131 | Processing | A | Active | 2017-02-20 | CERT | 6 | 2025-12-09 | VA-25-059 | 2026-06-30 |   |
| BSC-03 | Biosafety cabinet, Suite 2 | Biosafety cabinet | Baker SterilGARD SG604 | 121907 | Rm 132 | Processing | A | Active | 2019-08-12 | CERT | 6 | 2025-12-09 | VA-25-060 | 2026-06-30 |   |
| BSC-04 | Biosafety cabinet, Suite 2 | Biosafety cabinet | NuAire NU-543-600 | 194655081619 | Rm 132 | Processing | A | Active | 2019-08-12 | CERT | 6 | 2025-12-10 | VA-25-061 | 2026-06-30 |   |
| BSC-05 | Biosafety cabinet, micro lab | Biosafety cabinet | NuAire NU-543-400 | 187120052218 | Rm 118 | Microbiology | A | Active | 2018-07-09 | CERT | 6 | 2025-12-10 | VA-25-062 | 2026-06-30 |   |
| BSC-06 | Biosafety cabinet, Suite 3 | Biosafety cabinet | NuAire NU-543-600 | 231877042324 | Rm 133 | Processing | A | Active | 2024-06-17 | CERT | 6 | 2025-12-10 | VA-25-063 | 2026-06-30 |   |
| BSC-07 | Biosafety cabinet, old micro lab | Biosafety cabinet | Forma 1284 | 102338-411 | - | Microbiology | A | Retired | 2008-03-01 | CERT | 6 |   |   |   |   |
| CEN-01 | Refrigerated centrifuge | Centrifuge | Eppendorf 5810 R | 5811GH204417 | Rm 118 | Microbiology | B | Active | 2020-03-30 | RQ | 24 | 2024-04-17 | VA-24-012 | 2026-04-30 |   |
| CLR-01 | Processing Suite 1, ISO 7 | Classified room | - | - | Rm 131 | Processing | A | Active | 2017-02-20 | CERT | 6 | 2026-05-12 | VA-26-011 | 2026-11-30 |   |
| CLR-02 | Processing Suite 2, ISO 7 | Classified room | - | - | Rm 132 | Processing | A | Active | 2017-02-20 | CERT | 6 | 2026-05-12 | VA-26-012 | 2026-11-30 |   |
| CLR-03 | Processing Suite 3, ISO 7 | Classified room | - | - | Rm 133 | Processing | A | Active | 2024-06-17 | CERT | 6 | 2026-05-13 | VA-26-013 | 2026-11-30 |   |
| CLR-04 | Gowning / anteroom, ISO 8 | Classified room | - | - | Rm 130 | Processing | A | Active | 2017-02-20 | CERT | 6 | 2026-05-13 | VA-26-014 | 2026-11-30 |   |
| CLR-05 | Packaging room, ISO 8 | Classified room | - | - | Rm 135 | Processing | A | Active | 2017-02-20 | CERT | 6 | 2026-05-13 | VA-26-015 | 2026-11-30 |   |
| CSV-01 | Continuous temperature monitoring | Computerized system | Vaisala viewLinc 5.1 | - | Server room | Facilities | B | Active | 2021-04-05 | CSV | 36 | 2024-03-22 | VA-24-006 | 2027-03-31 |   |
| CSV-02 | Donor and graft tracking database | Computerized system | GraftTrack 4.6 | - | Server room | Quality | B | Active | 2017-09-25 | CSV | 36 | 2023-09-21 | VA-23-040 | 2026-09-30 |   |
| CSV-03 | Label printing system | Computerized system | LabelView Pro 8.2 | - | Server room | Processing | B | Active | 2018-02-12 | CSV | 36 | 2024-02-15 | VA-24-002 | 2027-02-28 |   |
| CSV-04 | Micro results workbook | Computerized system | Excel template F-118 r6 | - | Rm 118 | Microbiology | B | Active | 2019-01-14 | CSV | 36 | 2025-01-15 | VA-25-001 | 2028-01-31 |   |
| DSE-01 | Dose audit, freeze-dried bone | Sterilization dose family | VDmax25 | - | Contract irradiator | Microbiology | A | Active | 2016-06-01 | DA | 3 | 2026-03-19 | VA-26-005 | 2026-06-30 |   |
| DSE-02 | Dose audit, frozen soft tissue | Sterilization dose family | VDmax25 | - | Contract irradiator | Microbiology | A | Active | 2016-06-01 | DA | 3 | 2026-03-24 | VA-26-006 | 2026-06-30 |   |
| DSE-03 | Dose audit, dermis | Sterilization dose family | VDmax25 | - | Contract irradiator | Microbiology | A | Active | 2022-03-01 | DA | 3 | 2026-03-27 | VA-26-008 | 2026-06-30 |   |
| FRZ-01 | -80 freezer, quarantine | Ultra-low freezer | Thermo TSX60086A | 1126445701190311 | Rm 140 | Distribution | A | Active | 2019-04-08 | RQ | 24 | 2024-09-11 | VA-24-046 | 2026-09-30 |   |
| FRZ-02 | -80 freezer, quarantine | Ultra-low freezer | Thermo TSX60086A | 1126445801190311 | Rm 140 | Distribution | A | Active | 2019-04-08 | RQ | 24 | 2024-09-13 | VA-24-048 | 2026-09-30 |   |
| FRZ-03 | -80 freezer, finished goods | Ultra-low freezer | Revco UXF60086A | 0134988201130722 | Rm 140 | Distribution | A | Active | 2013-08-26 | RQ | 24 | 2024-08-14 | VA-24-042 | 2026-08-31 |   |
| FRZ-04 | -80 freezer, finished goods | Ultra-low freezer | Thermo TSX60086A | 1127730201200615 | Rm 140 | Distribution | A | Active | 2020-07-13 | RQ | 24 | 2024-07-17 | VA-24-039 | 2026-07-31 |   |
| FRZ-05 | -80 freezer, finished goods | Ultra-low freezer | Thermo TSX60086A | 1127730301200615 | Rm 140 | Distribution | A | Active | 2020-07-13 | RQ | 24 | 2025-02-12 | VA-25-006 | 2027-02-28 |   |
| FRZ-06 | -80 freezer, finished goods | Ultra-low freezer | Stirling SU780XLE | SU780-21-04417 | Rm 141 | Distribution | A | Active | 2021-03-01 | RQ | 24 | 2025-02-19 | VA-25-007 | 2027-02-28 |   |
| FRZ-07 | -80 freezer, incoming tissue | Ultra-low freezer | Panasonic MDF-DU76VA | 16050133 | Rm 108 | Recovery | A | Active | 2016-06-20 | RQ | 24 | 2024-06-12 | VA-24-031 | 2026-06-30 |   |
| FRZ-08 | -80 freezer, incoming tissue | Ultra-low freezer | Panasonic MDF-DU76VA | 16050134 | Rm 108 | Recovery | A | Active | 2016-06-20 | RQ | 24 | 2024-06-14 | VA-24-033 | 2026-06-30 |   |
| FRZ-09 | -80 freezer, in-process | Ultra-low freezer | Stirling SU780XLE | SU780-21-04418 | Rm 134 | Processing | A | Active | 2021-03-01 | RQ | 24 | 2025-03-26 | VA-25-014 | 2027-03-31 |   |
| FRZ-10 | -80 freezer, in-process | Ultra-low freezer | Stirling SU780XLE | SU780-21-04502 | Rm 134 | Processing | A | Active | 2021-10-11 | RQ | 24 | 2025-10-22 | VA-25-049 | 2027-10-31 |   |
| FRZ-11 | -80 freezer, samples | Ultra-low freezer | Thermo TSX40086A | 1130021801251020 | Rm 118 | Microbiology | A | Active | 2026-01-27 | RQ | 24 | 2026-01-20 | VA-26-001 | 2028-01-31 |   |
| FRZ-12 | -80 freezer, finished goods | Ultra-low freezer | Thermo TSX60086A | 1130044901251103 | Rm 141 | Distribution | A | Active | 2026-02-02 | RQ | 24 | 2026-01-21 | VA-26-002 | 2028-01-31 |   |
| GRN-01 | Bone mill | Bone mill | Tissue Machine TM-200 | TM2-0417 | Rm 131 | Processing | B | Active | 2017-11-06 | RQ | 36 | 2023-11-08 | VA-23-046 | 2026-11-30 |   |
| INC-01 | Incubator 30-35 C | Incubator | Binder BD 115 | 14-09922 | Rm 118 | Microbiology | B | Active | 2015-01-19 | RQ | 12 | 2026-04-15 | VA-26-009 | 2027-04-30 |   |
| INC-02 | Incubator 30-35 C | Incubator | Binder BD 115 | 17-20418 | Rm 118 | Microbiology | B | Active | 2017-10-02 | RQ | 12 | 2026-04-16 | VA-26-010 | 2027-04-30 |   |
| INC-03 | Incubator 20-25 C | Incubator | Memmert IPP260 | V518.0087 | Rm 118 | Microbiology | B | Active | 2018-07-09 | RQ | 12 | 2025-07-16 | VA-25-041 | 2026-07-31 |   |
| INC-04 | Incubator 20-25 C | Incubator | Memmert IPP260 | V520.0211 | Rm 118 | Microbiology | B | Active | 2020-02-24 | RQ | 12 | 2025-05-21 | VA-25-024 | 2026-05-31 |   |
| LYO-01 | Lyophilizer 1 | Lyophilizer | SP VirTis Genesis 35 | GEN-35-22107 | Rm 136 | Processing | A | Active | 2015-09-14 | RQ | 12 | 2026-03-17 | VA-26-007 | 2027-03-31 |   |
| LYO-02 | Lyophilizer 2 | Lyophilizer | SP VirTis Genesis 35 | GEN-35-22961 | Rm 136 | Processing | A | Active | 2018-04-16 | RQ | 12 | 2025-06-24 | VA-25-038 | 2026-06-30 |   |
| LYO-03 | Lyophilizer 3 | Lyophilizer | Millrock Magnum 40 | M40-1830 | Rm 136 | Processing | A | Active | 2021-08-23 | RQ | 12 | 2025-08-19 | VA-25-042 | 2026-08-31 |   |
| MIL-01 | CNC allograft mill | CNC allograft mill | Haas OM-2A | 1102417 | Rm 132 | Processing | B | Active | 2018-05-21 | RQ | 36 | 2024-05-08 | VA-24-013 | 2027-05-31 |   |
| MIL-02 | CNC allograft mill | CNC allograft mill | Haas DM-1 | 1187730 | Rm 133 | Processing | B | Active | 2025-02-18 | RQ | 36 | 2025-02-12 | VA-25-004 | 2028-02-29 |   |
| MST-01 | Moisture analyzer, Karl Fischer | Moisture analyzer | Metrohm 917 | 1.917.00104133 | Rm 118 | Microbiology | B | Active | 2019-06-03 | RQ | 12 | 2025-06-18 | VA-25-039 | 2026-06-30 |   |
| PRC-01 | DBM demineralization | Validated process | Work Instr. P-210 | - | Rm 131 | Processing | A | Active | 2016-09-12 | PV | 24 | 2025-09-18 | VA-25-045 | 2027-09-30 |   |
| PRC-02 | Cortical bone cleaning | Validated process | Work Instr. P-205 | - | Rm 131 | Processing | A | Active | 2016-07-18 | PV | 24 | 2024-07-19 | VA-24-037 | 2026-07-31 |   |
| PRC-03 | Antimicrobial soak, soft tissue | Validated process | Work Instr. P-222 | - | Rm 132 | Processing | A | Active | 2017-01-09 | PV | 24 | 2025-01-28 | VA-25-002 | 2027-01-31 |   |
| PRC-04 | Freeze-dry cycle, cortical/cancellous | Validated process | Work Instr. P-240 | - | Rm 136 | Processing | A | Active | 2017-06-05 | PV | 24 | 2025-06-13 | VA-25-025 | 2027-06-30 |   |
| PRC-05 | Dermis freeze-dry cycle | Validated process | Work Instr. P-246 | - | Rm 136 | Processing | A | Active | 2021-12-06 | PV | 24 | 2025-12-12 | VA-25-055 | 2027-12-31 |   |
| PW-01 | Purified water loop | Purified water system | Mar Cor RO/DI | MC-40771 | Rm 110 | Facilities | A | Active | 2016-08-01 | RQ | 12 | 2025-06-18 | VA-25-026 | 2026-06-30 |   |
| REF-01 | Refrigerator, quarantine | Refrigerator | Helmer HLR245 | 965120 | Rm 140 | Distribution | A | Active | 2016-06-20 | RQ | 24 | 2024-08-21 | VA-24-043 | 2026-08-31 |   |
| REF-02 | Refrigerator, reagents | Refrigerator | Helmer HLR125 | 1048237 | Rm 118 | Microbiology | A | Active | 2018-04-02 | RQ | 24 | 2025-04-09 | VA-25-015 | 2027-04-30 |   |
| REF-03 | Refrigerator, fresh grafts | Refrigerator | Helmer HLR245 | 1048355 | Rm 134 | Processing | A | Active | 2018-04-02 | RQ | 24 | 2025-04-11 | VA-25-016 | 2027-04-30 |   |
| REF-04 | Refrigerator, incoming tissue | Refrigerator | Follett REF45 | D60418 | Rm 108 | Recovery | A | Out of Service | 2014-10-13 | RQ | 24 | 2024-09-18 | VA-24-049 |   |   |
| SHP-01 | Dry ice shipper, 72 h | Qualified shipper | ThermoSafe E65 | - | Rm 142 | Distribution | B | Active | 2017-12-04 | PQ | 36 | 2023-12-08 | VA-23-054 | 2026-12-31 |   |
| SHP-02 | Refrigerated shipper, 48 h | Qualified shipper | Sonoco EOS 12L | - | Rm 142 | Distribution | B | Active | 2021-08-16 | PQ | 36 | 2024-08-09 | VA-24-040 | 2027-08-31 |   |
| SHP-03 | Refrigerated shipper, 72 h | Qualified shipper | Sonoco EOS 28L | - | Rm 142 | Distribution | B | Active | 2022-03-14 | PQ | 36 | 2025-03-07 | VA-25-009 | 2028-03-31 |   |
| SLR-01 | Pouch sealer, Suite 1 | Heat sealer | Accu-Seal 635 | 63518-0442 | Rm 131 | Processing | A | Active | 2018-01-22 | RQ | 12 | 2026-01-21 | VA-26-003 | 2027-01-31 |   |

… (5 more rows and more columns in the original file)

**Sheet: Activities**

| Activity ID | System ID | Activity Type | Scope | Reason | Change Control | Protocol No. | Report No. | Exec Start | Exec End | Report Approved | Outcome | Record Status | Executed By | Deviation No. | Comments |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VA-23-001 | PRC-03 | PV | Full | Periodic |   | VP-200 r2 | VR-23-002 | 2023-01-16 | 2023-01-30 | 2023-02-07 | Pass | Closed | E. Torres |   |   |
| VA-23-002 | SLR-01 | RQ | Full | Periodic |   | VP-150 r3 | VR-23-001 | 2023-01-23 | 2023-01-24 | 2023-02-02 | Pass | Closed | E. Torres |   |   |
| VA-23-003 | WSH-02 | RQ | Full | Periodic |   | VP-112 r2 | VR-23-003 | 2023-02-10 | 2023-02-13 | 2023-02-22 | Pass | Closed | E. Torres |   |   |
| VA-23-004 | FRZ-05 | RQ | Full | Periodic |   | VP-130 r4 | VR-23-004 | 2023-02-13 | 2023-02-14 | 2023-02-27 | Pass | Closed | E. Torres |   |   |
| VA-23-005 | FRZ-06 | RQ | Full | Periodic |   | VP-130 r4 | VR-23-005 | 2023-02-20 | 2023-02-21 | 2023-03-06 | Pass | Closed | E. Torres |   |   |
| VA-23-006 | DSE-01 | DA | Full | Periodic |   | VP-210 r3 | VR-23-008 | 2023-02-28 | 2023-03-17 | 2023-03-28 | Pass | Closed | F. Nelson |   |   |
| VA-23-007 | DSE-02 | DA | Full | Periodic |   | VP-210 r3 | VR-23-009 | 2023-03-06 | 2023-03-27 | 2023-04-03 | Pass | Closed | F. Nelson |   |   |
| VA-23-008 | LYO-01 | RQ | Full | Periodic |   | VP-115 r4 | VR-23-006 | 2023-03-07 | 2023-03-15 | 2023-03-24 | Pass | Closed | E. Torres |   |   |
| VA-23-009 | DSE-03 | DA | Full | Periodic |   | VP-210 r3 | VR-23-011 | 2023-03-09 | 2023-03-27 | 2023-04-10 | Pass | Closed | F. Nelson |   |   |
| VA-23-010 | SLR-04 | RQ | Full | Periodic |   | VP-150 r3 | VR-23-007 | 2023-03-13 | 2023-03-14 | 2023-03-27 | Pass | Closed | E. Torres |   |   |
| VA-23-011 | FRZ-09 | RQ | Full | Periodic |   | VP-130 r4 | VR-23-010 | 2023-03-27 | 2023-03-28 | 2023-04-05 | Pass | Closed | E. Torres |   |   |
| VA-23-012 | REF-02 | RQ | Full | Periodic |   | VP-132 r2 | VR-23-013 | 2023-04-10 | 2023-04-11 | 2023-04-24 | Pass | Closed | E. Torres |   |   |
| VA-23-013 | REF-03 | RQ | Full | Periodic |   | VP-132 r2 | VR-23-014 | 2023-04-12 | 2023-04-13 | 2023-04-24 | Pass | Closed | E. Torres |   |   |
| VA-23-014 | INC-01 | RQ | Full | Periodic |   | VP-140 r3 | VR-23-012 | 2023-04-17 | 2023-04-18 | 2023-04-24 | Pass | Closed | E. Torres |   |   |
| VA-23-015 | INC-02 | RQ | Full | Periodic |   | VP-140 r3 | VR-23-015 | 2023-04-17 | 2023-04-18 | 2023-05-01 | Pass | Closed | E. Torres |   |   |
| VA-23-016 | CLR-01 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-016 | 2023-05-12 | 2023-05-12 | 2023-05-30 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-017 | CLR-02 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-016 | 2023-05-12 | 2023-05-12 | 2023-05-30 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-018 | CLR-04 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-016 | 2023-05-15 | 2023-05-15 | 2023-05-30 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-019 | CLR-05 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-016 | 2023-05-15 | 2023-05-15 | 2023-05-30 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-020 | INC-04 | RQ | Full | Periodic |   | VP-140 r3 | VR-23-017 | 2023-05-19 | 2023-05-22 | 2023-05-31 | Pass | Closed | E. Torres |   |   |
| VA-23-021 | DSE-01 | DA | Full | Periodic |   | VP-210 r3 | VR-23-024 | 2023-06-05 | 2023-06-22 | 2023-07-03 | Pass | Closed | F. Nelson |   |   |
| VA-23-022 | DSE-02 | DA | Full | Periodic |   | VP-210 r3 | VR-23-025 | 2023-06-05 | 2023-06-26 | 2023-07-03 | Pass | Closed | F. Nelson |   |   |
| VA-23-023 | PRC-04 | PV | Full | Periodic |   | VP-200 r2 | VR-23-019 | 2023-06-05 | 2023-06-16 | 2023-06-23 | Pass | Closed | E. Torres |   |   |
| VA-23-024 | PW-01 | RQ | Full | Periodic |   | VP-105 r3 | VR-23-021 | 2023-06-05 | 2023-06-21 | 2023-06-27 | Pass | Closed | F. Nelson |   |   |
| VA-23-025 | AUT-01 | RQ | Full | Periodic |   | VP-110 r4 | VR-23-022 | 2023-06-08 | 2023-06-19 | 2023-06-28 | Pass | Closed | E. Torres |   |   |
| VA-23-026 | DSE-03 | DA | Full | Periodic |   | VP-210 r3 | VR-23-027 | 2023-06-08 | 2023-06-26 | 2023-07-06 | Pass | Closed | F. Nelson |   |   |
| VA-23-027 | BSC-01 | CERT | Full | Periodic |   | VP-125 r3 | VR-23-018 | 2023-06-09 | 2023-06-09 | 2023-06-20 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-028 | BSC-02 | CERT | Full | Periodic |   | VP-125 r3 | VR-23-018 | 2023-06-09 | 2023-06-09 | 2023-06-20 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-029 | BSC-03 | CERT | Full | Periodic |   | VP-125 r3 | VR-23-018 | 2023-06-09 | 2023-06-09 | 2023-06-20 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-030 | SLR-02 | RQ | Full | Periodic |   | VP-150 r3 | VR-23-020 | 2023-06-09 | 2023-06-12 | 2023-06-26 | Pass | Closed | E. Torres |   |   |
| VA-23-031 | BSC-04 | CERT | Full | Periodic |   | VP-125 r3 | VR-23-018 | 2023-06-12 | 2023-06-12 | 2023-06-20 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-032 | BSC-05 | CERT | Full | Periodic |   | VP-125 r3 | VR-23-018 | 2023-06-12 | 2023-06-12 | 2023-06-20 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-033 | LYO-02 | RQ | Full | Periodic |   | VP-115 r4 | VR-23-026 | 2023-06-16 | 2023-06-26 | 2023-07-03 | Pass | Closed | E. Torres |   |   |
| VA-23-034 | MST-01 | RQ | Full | Periodic |   | VP-165 r2 | VR-23-023 | 2023-06-16 | 2023-06-19 | 2023-06-28 | Pass | Closed | E. Torres |   |   |
| VA-23-035 | WSH-01 | RQ | Full | Periodic |   | VP-112 r2 | VR-23-028 | 2023-06-23 | 2023-06-26 | 2023-07-07 | Pass | Closed | E. Torres |   |   |
| VA-23-036 | INC-03 | RQ | Full | Periodic |   | VP-140 r3 | VR-23-029 | 2023-07-13 | 2023-07-14 | 2023-07-21 | Pass | Closed | E. Torres |   |   |
| VA-23-037 | LYO-03 | RQ | Full | Periodic |   | VP-115 r4 | VR-23-030 | 2023-08-09 | 2023-08-17 | 2023-08-29 | Pass | Closed | E. Torres |   |   |
| VA-23-038 | DSE-01 | DA | Full | Periodic |   | VP-210 r3 | VR-23-031 | 2023-08-31 | 2023-09-18 | 2023-09-25 | Pass | Closed | F. Nelson |   |   |
| VA-23-039 | DSE-02 | DA | Full | Periodic |   | VP-210 r3 | VR-23-035 | 2023-09-04 | 2023-09-25 | 2023-10-04 | Pass | Closed | F. Nelson |   |   |
| VA-23-040 | CSV-02 | CSV | Full | Periodic |   | VP-300 r2 | VR-23-032 | 2023-09-05 | 2023-09-21 | 2023-09-27 | Pass | Closed | E. Torres |   |   |
| VA-23-041 | PRC-01 | PV | Full | Periodic |   | VP-200 r2 | VR-23-034 | 2023-09-11 | 2023-09-21 | 2023-10-02 | Pass | Closed | E. Torres |   |   |
| VA-23-042 | DSE-03 | DA | Full | Periodic |   | VP-210 r3 | VR-23-036 | 2023-09-12 | 2023-09-29 | 2023-10-06 | Pass | Closed | F. Nelson |   |   |
| VA-23-043 | SLR-03 | RQ | Full | Periodic |   | VP-150 r3 | VR-23-033 | 2023-09-18 | 2023-09-19 | 2023-09-29 | Pass | Closed | E. Torres |   |   |
| VA-23-044 | AUT-02 | RQ | Full | Periodic |   | VP-110 r4 | VR-23-037 | 2023-10-09 | 2023-10-18 | 2023-10-25 | Pass | Closed | E. Torres |   |   |
| VA-23-045 | FRZ-10 | RQ | Full | Periodic |   | VP-130 r4 | VR-23-038 | 2023-10-23 | 2023-10-24 | 2023-11-06 | Pass | Closed | E. Torres |   |   |
| VA-23-046 | GRN-01 | RQ | Full | Periodic |   | VP-172 r1 | VR-23-039 | 2023-11-07 | 2023-11-08 | 2023-11-20 | Pass | Closed | E. Torres |   |   |
| VA-23-047 | CLR-01 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-040 | 2023-11-13 | 2023-11-13 | 2023-11-27 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-048 | CLR-02 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-040 | 2023-11-13 | 2023-11-13 | 2023-11-27 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-049 | CLR-04 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-040 | 2023-11-13 | 2023-11-13 | 2023-11-27 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-050 | CLR-05 | CERT | Full | Periodic |   | VP-120 r5 | VR-23-040 | 2023-11-13 | 2023-11-13 | 2023-11-27 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-051 | DSE-01 | DA | Full | Periodic |   | VP-210 r3 | VR-24-002 | 2023-12-04 | 2023-12-21 | 2024-01-02 | Pass | Closed | F. Nelson |   |   |
| VA-23-052 | DSE-02 | DA | Full | Periodic |   | VP-210 r3 | VR-24-004 | 2023-12-04 | 2023-12-25 | 2024-01-08 | Pass | Closed | F. Nelson |   |   |
| VA-23-053 | PRC-05 | PV | Full | Periodic |   | VP-200 r2 | VR-24-003 | 2023-12-04 | 2023-12-15 | 2024-01-02 | Pass | Closed | E. Torres |   |   |
| VA-23-054 | SHP-01 | PQ | Full | Periodic |   | VP-220 r1 | VR-23-041 | 2023-12-04 | 2023-12-08 | 2023-12-18 | Pass | Closed | E. Torres |   |   |
| VA-23-055 | BSC-01 | CERT | Full | Periodic |   | VP-125 r3 | VR-24-001 | 2023-12-11 | 2023-12-11 | 2024-01-02 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-056 | BSC-02 | CERT | Full | Periodic |   | VP-125 r3 | VR-24-001 | 2023-12-11 | 2023-12-11 | 2024-01-02 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-057 | BSC-03 | CERT | Full | Periodic |   | VP-125 r3 | VR-24-001 | 2023-12-11 | 2023-12-11 | 2024-01-02 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-058 | BSC-04 | CERT | Full | Periodic |   | VP-125 r3 | VR-24-001 | 2023-12-11 | 2023-12-11 | 2024-01-02 | Pass | Closed | A. Lynch (FCC) |   |   |
| VA-23-059 | BSC-05 | CERT | Full | Periodic |   | VP-125 r3 | VR-24-001 | 2023-12-11 | 2023-12-11 | 2024-01-02 | Pass | Closed | A. Lynch (FCC) |   |   |

… (146 more rows in the original file)

**Sheet: Results**

| Result ID | Activity ID | System ID | Test Code | Parameter | Run | Result | Unit | Low Limit | High Limit | P/F | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-00001 | VA-25-001 | CSV-04 | CSV-T1 | Test scripts executed | - | 100 | % | 100 |   | P |   |
| R-00002 | VA-25-001 | CSV-04 | CSV-T2 | Script failures unresolved at close | - | 0 | count |   | 0 | P |   |
| R-00003 | VA-25-002 | PRC-03 | PRC03-T1 | Log reduction, lowest | 1 | 4.4 | log10 | 3 |   | P |   |
| R-00004 | VA-25-002 | PRC-03 | PRC03-T1 | Log reduction, lowest | 2 | 4.3 | log10 | 3 |   | P |   |
| R-00005 | VA-25-002 | PRC-03 | PRC03-T1 | Log reduction, lowest | 3 | 4.2 | log10 | 3 |   | P |   |
| R-00006 | VA-25-003 | SLR-01 | SLR-T1 | Seal strength, lowest | 1 | 1.59 | lbf/in | 1 |   | P |   |
| R-00007 | VA-25-003 | SLR-01 | SLR-T2 | Dye leaks found | 1 | 0 | count |   | 0 | P |   |
| R-00008 | VA-25-003 | SLR-01 | SLR-T1 | Seal strength, lowest | 2 | 1.96 | lbf/in | 1 |   | P |   |
| R-00009 | VA-25-003 | SLR-01 | SLR-T2 | Dye leaks found | 2 | 0 | count |   | 0 | P |   |
| R-00010 | VA-25-003 | SLR-01 | SLR-T1 | Seal strength, lowest | 3 | 1.52 | lbf/in | 1 |   | P |   |
| R-00011 | VA-25-003 | SLR-01 | SLR-T2 | Dye leaks found | 3 | 0 | count |   | 0 | P |   |
| R-00012 | VA-25-004 | MIL-02 | IQ-T1 | Installation checks not met at close | - | 0 | count |   | 0 | P |   |
| R-00013 | VA-25-004 | MIL-02 | MIL-T1 | Dimensional error, largest | - | 0.14 | mm |   | 0.25 | P |   |
| R-00014 | VA-25-005 | WSH-02 | WSH-T1 | A0, lowest | 1 | 4760 | s | 3000 |   | P |   |
| R-00015 | VA-25-005 | WSH-02 | WSH-T2 | Residual protein, highest | 1 | 1.5 | µg/cm² |   | 6.4 | P |   |
| R-00016 | VA-25-005 | WSH-02 | WSH-T1 | A0, lowest | 2 | 3758 | s | 3000 |   | P |   |
| R-00017 | VA-25-005 | WSH-02 | WSH-T2 | Residual protein, highest | 2 | 2.3 | µg/cm² |   | 6.4 | P |   |
| R-00018 | VA-25-005 | WSH-02 | WSH-T1 | A0, lowest | 3 | 3914 | s | 3000 |   | P |   |
| R-00019 | VA-25-005 | WSH-02 | WSH-T2 | Residual protein, highest | 3 | 2.2 | µg/cm² |   | 6.4 | P |   |
| R-00020 | VA-25-006 | FRZ-05 | FRZ-T1 | Warmest reading, any location | Loaded | -69.8 | °C |   | -65 | P |   |
| R-00021 | VA-25-006 | FRZ-05 | FRZ-T2 | Recovery time after door opening | - | 27 | min |   | 60 | P |   |
| R-00022 | VA-25-006 | FRZ-05 | FRZ-T3 | Alarm dispatch time | - | 7 | min |   | 15 | P |   |
| R-00023 | VA-25-007 | FRZ-06 | FRZ-T1 | Warmest reading, any location | Loaded | -71 | °C |   | -65 | P |   |
| R-00024 | VA-25-007 | FRZ-06 | FRZ-T2 | Recovery time after door opening | - | 44 | min |   | 60 | P |   |
| R-00025 | VA-25-007 | FRZ-06 | FRZ-T3 | Alarm dispatch time | - | 4 | min |   | 15 | P |   |
| R-00026 | VA-25-008 | DSE-01 | DSE-T1 | Positive sterility tests of 10 | - | 0 | count |   | 1 | P |   |
| R-00027 | VA-25-008 | DSE-01 | DSE-T2 | Average bioburden | - | 17 | CFU/unit |   | 1000 | P |   |
| R-00028 | VA-25-008 | DSE-01 | DSE-T3 | Highest delivered dose, percent of verification dose | - | 101 | % |   | 110 | P |   |
| R-00029 | VA-25-009 | SHP-03 | SHP-T2 | Coldest payload reading, refrigerated | 1 | 2.2 | °C | 1 |   | P |   |
| R-00030 | VA-25-009 | SHP-03 | SHP-T3 | Warmest payload reading, refrigerated | 1 | 7.3 | °C |   | 10 | P |   |
| R-00031 | VA-25-009 | SHP-03 | SHP-T2 | Coldest payload reading, refrigerated | 2 | 2.1 | °C | 1 |   | P |   |
| R-00032 | VA-25-009 | SHP-03 | SHP-T3 | Warmest payload reading, refrigerated | 2 | 7.4 | °C |   | 10 | P |   |
| R-00033 | VA-25-009 | SHP-03 | SHP-T2 | Coldest payload reading, refrigerated | 3 | 2.7 | °C | 1 |   | P |   |
| R-00034 | VA-25-009 | SHP-03 | SHP-T3 | Warmest payload reading, refrigerated | 3 | 5.8 | °C |   | 10 | P |   |
| R-00035 | VA-25-010 | DSE-02 | DSE-T1 | Positive sterility tests of 10 | - | 0 | count |   | 1 | P |   |
| R-00036 | VA-25-010 | DSE-02 | DSE-T2 | Average bioburden | - | 46 | CFU/unit |   | 1000 | P |   |
| R-00037 | VA-25-010 | DSE-02 | DSE-T3 | Highest delivered dose, percent of verification dose | - | 104 | % |   | 110 | P |   |
| R-00038 | VA-25-011 | LYO-01 | LYO-T1 | Shelf temperature, largest difference from setpoint | - | 0.8 | °C |   | 2 | P |   |
| R-00039 | VA-25-011 | LYO-01 | LYO-T2 | Ultimate vacuum | - | 19 | mTorr |   | 50 | P |   |
| R-00040 | VA-25-011 | LYO-01 | LYO-T3 | Pressure rise, 30 min | - | 11 | mTorr |   | 30 | P |   |
| R-00041 | VA-25-011 | LYO-01 | LYO-T4 | Residual moisture, highest | 1 | 2.3 | % |   | 6 | P |   |
| R-00042 | VA-25-011 | LYO-01 | LYO-T4 | Residual moisture, highest | 2 | 2.7 | % |   | 6 | P |   |
| R-00043 | VA-25-011 | LYO-01 | LYO-T4 | Residual moisture, highest | 3 | 2.6 | % |   | 6 | P |   |
| R-00044 | VA-25-012 | DSE-03 | DSE-T1 | Positive sterility tests of 10 | - | 0 | count |   | 1 | P |   |
| R-00045 | VA-25-012 | DSE-03 | DSE-T2 | Average bioburden | - | 75 | CFU/unit |   | 1000 | P |   |
| R-00046 | VA-25-012 | DSE-03 | DSE-T3 | Highest delivered dose, percent of verification dose | - | 103 | % |   | 110 | P |   |
| R-00047 | VA-25-013 | FRZ-09 | FRZ-T1 | Warmest reading, any location | Loaded | -62.9 | °C |   | -65 | F |   |
| R-00048 | VA-25-013 | FRZ-09 | FRZ-T2 | Recovery time after door opening | - | 66 | min |   | 60 | F |   |
| R-00049 | VA-25-013 | FRZ-09 | FRZ-T3 | Alarm dispatch time | - | 5 | min |   | 15 | P |   |
| R-00050 | VA-25-014 | FRZ-09 | FRZ-T1 | Warmest reading, any location | Loaded | -72.8 | °C |   | -65 | P |   |
| R-00051 | VA-25-014 | FRZ-09 | FRZ-T2 | Recovery time after door opening | - | 42 | min |   | 60 | P |   |
| R-00052 | VA-25-014 | FRZ-09 | FRZ-T3 | Alarm dispatch time | - | 5 | min |   | 15 | P |   |
| R-00053 | VA-25-015 | REF-02 | REF-T1 | Coldest reading, any location | - | 2.5 | °C | 1 |   | P |   |
| R-00054 | VA-25-015 | REF-02 | REF-T2 | Warmest reading, any location | - | 6.1 | °C |   | 10 | P |   |
| R-00055 | VA-25-015 | REF-02 | REF-T3 | Alarm dispatch time | - | 2 | min |   | 15 | P |   |
| R-00056 | VA-25-016 | REF-03 | REF-T1 | Coldest reading, any location | - | 3.2 | °C | 1 |   | P |   |
| R-00057 | VA-25-016 | REF-03 | REF-T2 | Warmest reading, any location | - | 6.6 | °C |   | 10 | P |   |
| R-00058 | VA-25-016 | REF-03 | REF-T3 | Alarm dispatch time | - | 5 | min |   | 15 | P |   |
| R-00059 | VA-25-017 | INC-01 | INC30-T1 | Coldest reading, any location | - | 31.6 | °C | 30 |   | P |   |

… (243 more rows in the original file)

**Sheet: Deviations**

| Deviation No. | Activity ID | System ID | Opened | Class | Description | Disposition | Closed | Status |
|---|---|---|---|---|---|---|---|---|
| DEV-25-004 | VA-25-002 | PRC-03 | 2025-01-23 | Minor | Sample 2-07 plated 3 h after the 24 h hold limit. | Repeat plate within limit, original result kept. | 2025-02-03 | Closed |
| DEV-25-011 | VA-25-013 | FRZ-09 | 2025-03-12 | Major | Warmest probe -62.9 °C, door recovery 66 min. Gasket worn. | Gasket replaced, full repeat passed. | 2025-04-01 | Closed |
| DEV-25-016 | VA-25-024 | INC-04 | 2025-05-21 | Minor | Door opened for 2 min during hour 6 of map. | Readings stayed in range. | 2025-05-27 | Closed |
| DEV-25-024 | VA-25-042 | LYO-03 | 2025-08-14 | Minor | Run 2 vial tray loaded one shelf lower than protocol drawing. | Worst-case shelf still covered. | 2025-08-25 | Closed |
| DEV-25-028 | VA-25-044 | DSE-02 | 2025-09-12 | Minor | Bioburden samples held 2 days over the protocol limit. | Counts comparable with prior four quarters. | 2025-09-26 | Closed |
| DEV-25-033 | VA-25-048 | AUT-02 | 2025-10-10 | Minor | Thermocouple 7 failed post-run calibration check, run 3. | Channel excluded, 11 of 12 remain, protocol allows one. | 2025-10-22 | Closed |
| DEV-25-041 | VA-25-059 | BSC-02 | 2025-12-09 | Major | HEPA leak 0.024 % as found. | Patched and retested same day. No monitoring excursions. | 2025-12-15 | Closed |
| DEV-26-009 | VA-26-004 | WSH-02 | 2026-02-11 | Minor | Load photographs for run 2 not saved. | Photographs to be repeated at next run of same load. |   | Open |
| DEV-26-019 | VA-26-009 | INC-01 | 2026-04-15 | Minor | Probe 6 moved during loading, hour 2. | Remaining 22 h valid. | 2026-04-24 | Closed |
| DEV-26-027 | VA-26-015 | CLR-05 | 2026-05-13 | Minor | Pressure gauge label missing calibration due date. | Gauge in calibration. Label to be replaced. |   | Open |

**Sheet: Due List**

| Due List |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As of 2026-05-31. Overdue, and due through 2026-08-31. |   |   |   |   |   |   |   |   |   |
| System ID | Description | Status | Requal Activity | Last Qualified | Due | Days to Due | Extension Ref | Owner | Comment |
| CEN-01 | Refrigerated centrifuge | Overdue | RQ | 2024-04-17 | 2026-04-30 | -31 |   | Microbiology | Booked June 3. Non-release work only until done. |
| INC-04 | Incubator 20-25 C | Due Soon | RQ | 2025-05-21 | 2026-05-31 | 0 |   | Microbiology |   |
| AUT-01 | Autoclave, instrument prep | Due Soon | RQ | 2025-06-19 | 2026-06-30 | 30 |   | Processing |   |
| BSC-01 | Biosafety cabinet, Suite 1 | Due Soon | CERT | 2025-12-09 | 2026-06-30 | 30 |   | Processing |   |
| BSC-02 | Biosafety cabinet, Suite 1 | Due Soon | CERT | 2025-12-09 | 2026-06-30 | 30 |   | Processing |   |
| BSC-03 | Biosafety cabinet, Suite 2 | Due Soon | CERT | 2025-12-09 | 2026-06-30 | 30 |   | Processing |   |
| BSC-04 | Biosafety cabinet, Suite 2 | Due Soon | CERT | 2025-12-10 | 2026-06-30 | 30 |   | Processing |   |
| BSC-05 | Biosafety cabinet, micro lab | Due Soon | CERT | 2025-12-10 | 2026-06-30 | 30 |   | Microbiology |   |
| BSC-06 | Biosafety cabinet, Suite 3 | Due Soon | CERT | 2025-12-10 | 2026-06-30 | 30 |   | Processing |   |
| DSE-01 | Dose audit, freeze-dried bone | Due Soon | DA | 2026-03-19 | 2026-06-30 | 30 |   | Microbiology |   |
| DSE-02 | Dose audit, frozen soft tissue | Due Soon | DA | 2026-03-24 | 2026-06-30 | 30 |   | Microbiology |   |
| DSE-03 | Dose audit, dermis | Due Soon | DA | 2026-03-27 | 2026-06-30 | 30 |   | Microbiology |   |
| FRZ-07 | -80 freezer, incoming tissue | Due Soon | RQ | 2024-06-12 | 2026-06-30 | 30 |   | Recovery |   |
| FRZ-08 | -80 freezer, incoming tissue | Due Soon | RQ | 2024-06-14 | 2026-06-30 | 30 |   | Recovery |   |
| LYO-02 | Lyophilizer 2 | Due Soon | RQ | 2025-06-24 | 2026-06-30 | 30 |   | Processing |   |
| MST-01 | Moisture analyzer, Karl Fischer | Due Soon | RQ | 2025-06-18 | 2026-06-30 | 30 |   | Microbiology |   |
| PW-01 | Purified water loop | Due Soon | RQ | 2025-06-18 | 2026-06-30 | 30 |   | Facilities |   |
| SLR-02 | Pouch sealer, packaging | Due Soon | RQ | 2025-06-12 | 2026-06-30 | 30 |   | Processing |   |
| WSH-01 | Washer-disinfector, instruments | Due Soon | RQ | 2025-06-25 | 2026-06-30 | 30 |   | Processing |   |
| FRZ-04 | -80 freezer, finished goods | Due Soon | RQ | 2024-07-17 | 2026-07-31 | 61 |   | Distribution |   |
| INC-03 | Incubator 20-25 C | Due Soon | RQ | 2025-07-16 | 2026-07-31 | 61 |   | Microbiology |   |
| PRC-02 | Cortical bone cleaning | Due Soon | PV | 2024-07-19 | 2026-07-31 | 61 |   | Processing |   |
| FRZ-03 | -80 freezer, finished goods | Due Soon | RQ | 2024-08-14 | 2026-08-31 | 92 |   | Distribution | To be retired when FRZ-13 is qualified. |
| LYO-03 | Lyophilizer 3 | Due Soon | RQ | 2025-08-19 | 2026-08-31 | 92 |   | Processing |   |
| REF-01 | Refrigerator, quarantine | Due Soon | RQ | 2024-08-21 | 2026-08-31 | 92 |   | Distribution |   |
| No due date, action needed |   |   |   |   |   |   |   |   |   |
| System ID | Description | Status | Requal Activity | Last Qualified |   |   |   | Owner | Comment |
| REF-04 | Refrigerator, incoming tissue | Suspended | RQ | 2024-09-18 |   |   |   | Recovery | Compressor failed 2026-04-20. Repair quote under review. |

**Sheet: Lookups**

| Categories |   |   |   |   |
|---|---|---|---|---|
| Prefix | Category | Requal | Interval (mo) | Risk Class |
| AUT | Steam autoclave | RQ | 12 | A |
| BSC | Biosafety cabinet | CERT | 6 | A |
| CEN | Centrifuge | RQ | 24 | B |
| CLR | Classified room | CERT | 6 | A |
| CSV | Computerized system | CSV | 36 | B |
| DSE | Sterilization dose family | DA | 3 | A |
| FRZ | Ultra-low freezer | RQ | 24 | A |
| GRN | Bone mill | RQ | 36 | B |
| INC | Incubator | RQ | 12 | B |
| LYO | Lyophilizer | RQ | 12 | A |
| MIL | CNC allograft mill | RQ | 36 | B |
| MST | Moisture analyzer | RQ | 12 | B |
| PRC | Validated process | PV | 24 | A |
| PW | Purified water system | RQ | 12 | A |
| REF | Refrigerator | RQ | 24 | A |
| SHP | Qualified shipper | PQ | 36 | B |
| SLR | Heat sealer | RQ | 12 | A |
| WSH | Washer-disinfector | RQ | 12 | A |
| Test codes |   |   |   |   |
| Test Code | Parameter | Unit | Low Limit | High Limit |
| AUT-T1 | Lowest exposure temperature | °C | 121 |   |
| AUT-T2 | Highest exposure temperature | °C |   | 124 |
| AUT-T3 | Lowest accumulated F0 | min | 15 |   |
| AUT-T4 | Biological indicators positive | count |   | 0 |
| BSC-T1 | Average inflow velocity | fpm | 100 |   |
| BSC-T2 | Average downflow velocity | fpm | 50 | 60 |
| BSC-T3 | HEPA leak, highest penetration | % |   | 0.01 |
| CEN-T1 | Speed error, highest | % |   | 2 |
| CEN-T2 | Chamber temperature error, highest | °C |   | 2 |
| CLR-T3 | Differential pressure, lowest | in. w.c. | 0.02 |   |
| CLR-T4 | HEPA leak, highest penetration | % |   | 0.01 |
| CLR7-T1 | Particles &gt;=0.5 µm, highest location (ISO 7) | per m³ |   | 352000 |
| CLR7-T2 | Air changes per hour (ISO 7) | per h | 30 |   |
| CLR8-T1 | Particles &gt;=0.5 µm, highest location (ISO 8) | per m³ |   | 3520000 |
| CLR8-T2 | Air changes per hour (ISO 8) | per h | 20 |   |
| CSV-T1 | Test scripts executed | % | 100 |   |
| CSV-T2 | Script failures unresolved at close | count |   | 0 |
| DSE-T1 | Positive sterility tests of 10 | count |   | 1 |
| DSE-T2 | Average bioburden | CFU/unit |   | 1000 |
| DSE-T3 | Highest delivered dose, percent of verification dose | % |   | 110 |
| FRZ-T1 | Warmest reading, any location | °C |   | -65 |
| FRZ-T2 | Recovery time after door opening | min |   | 60 |
| FRZ-T3 | Alarm dispatch time | min |   | 15 |
| GRN-T1 | Particles in 125-850 µm range | % | 90 |   |
| INC20-T1 | Coldest reading, any location | °C | 20 |   |
| INC20-T2 | Warmest reading, any location | °C |   | 25 |
| INC30-T1 | Coldest reading, any location | °C | 30 |   |
| INC30-T2 | Warmest reading, any location | °C |   | 35 |
| IQ-T1 | Installation checks not met at close | count |   | 0 |
| LYO-T1 | Shelf temperature, largest difference from setpoint | °C |   | 2 |
| LYO-T2 | Ultimate vacuum | mTorr |   | 50 |
| LYO-T3 | Pressure rise, 30 min | mTorr |   | 30 |
| LYO-T4 | Residual moisture, highest | % |   | 6 |
| MIL-T1 | Dimensional error, largest | mm |   | 0.25 |
| MST-T1 | Recovery of water standard, mean | % | 97 | 103 |
| MST-T2 | Repeatability, n=6 | % RSD |   | 2 |
| PRC01-T1 | Residual calcium, highest | % |   | 8 |
| PRC02-T1 | Residual lipid, highest | % |   | 2 |

… (25 more rows in the original file)

**Sheet: Change Log**

| Log No. | Date | Tab | Record ID | Field | Old Value | New Value | Source | By |
|---|---|---|---|---|---|---|---|---|
| CL-26-001 | 2026-02-04 | Systems | FRZ-11 | New record |   | Thermo freezer, Rm 118 | CC-25-029 | ET |
| CL-26-002 | 2026-02-04 | Systems | FRZ-12 | New record |   | Thermo freezer, Rm 141 | CC-25-030 | ET |
| CL-26-003 | 2026-02-04 | Activities | VA-25-055 | Record Status | In Review | Closed, Pass | VR-26-002 | ET |
| CL-26-004 | 2026-02-04 | Activities | VA-25-056 | Record Status | In Review | Closed, Pass | VR-26-001 | ET |
| CL-26-005 | 2026-02-04 | Activities | VA-25-057 | Record Status | In Review | Closed, Pass | VR-26-003 | ET |
| CL-26-006 | 2026-02-04 | Activities | VA-25-064 | Record Status | In Review | Closed, Pass | VR-26-004 | ET |
| CL-26-007 | 2026-02-04 | Activities | VA-26-001 | New record |   | FRZ-11 IOPQ, Closed | VR-26-005 | ET |
| CL-26-008 | 2026-02-04 | Activities | VA-26-002 | New record |   | FRZ-12 IOPQ, In Review | VP-130 r4 | ET |
| CL-26-009 | 2026-02-04 | Activities | VA-26-003 | New record |   | SLR-01 RQ, In Review | VP-150 r3 | ET |
| CL-26-010 | 2026-02-04 | Due List | - | Reissued | As of 2025-12-31 | As of 2026-01-31 | - | ET |
| CL-26-011 | 2026-03-04 | Activities | VA-26-002 | Record Status | In Review | Closed, Pass | VR-26-006 | ET |
| CL-26-012 | 2026-03-04 | Activities | VA-26-003 | Record Status | In Review | Closed, Pass | VR-26-007 | ET |
| CL-26-013 | 2026-03-04 | Activities | VA-26-004 | New record |   | WSH-02 RQ, Closed | VR-26-008 | ET |
| CL-26-014 | 2026-03-04 | Deviations | DEV-26-009 | New record |   | WSH-02, minor, open | QA deviation log | ET |
| CL-26-015 | 2026-03-04 | Due List | - | Reissued | As of 2026-01-31 | As of 2026-02-28 | - | ET |
| CL-26-016 | 2026-04-03 | Activities | VA-26-005 | New record |   | DSE-01 DA, Closed | VR-26-010 | ET |
| CL-26-017 | 2026-04-03 | Activities | VA-26-006 | New record |   | DSE-02 DA, In Review | VP-210 r3 | ET |
| CL-26-018 | 2026-04-03 | Activities | VA-26-007 | New record |   | LYO-01 RQ, Closed | VR-26-090 | ET |
| CL-26-019 | 2026-04-03 | Activities | VA-26-008 | New record |   | DSE-03 DA, In Review | VP-210 r3 | ET |
| CL-26-020 | 2026-04-03 | Due List | - | Reissued | As of 2026-02-28 | As of 2026-03-31 | - | ET |
| CL-26-021 | 2026-05-05 | Systems | REF-04 | Lifecycle | Active | Out of Service | Equipment change log | ET |
| CL-26-022 | 2026-05-05 | Activities | VA-26-006 | Record Status | In Review | Closed, Pass | VR-26-012 | ET |
| CL-26-023 | 2026-05-05 | Activities | VA-26-008 | Record Status | In Review | Closed, Pass | VR-26-011 | ET |
| CL-26-024 | 2026-05-05 | Activities | VA-26-009 | New record |   | INC-01 RQ, Closed | VR-26-013 | ET |
| CL-26-025 | 2026-05-05 | Activities | VA-26-010 | New record |   | INC-02 RQ, Closed | VR-26-014 | ET |
| CL-26-026 | 2026-05-05 | Deviations | DEV-26-019 | New record |   | INC-01, minor, closed | QA deviation log | ET |
| CL-26-027 | 2026-05-05 | Due List | - | Reissued | As of 2026-03-31 | As of 2026-04-30 | - | ET |
| CL-26-028 | 2026-06-03 | Activities | VA-26-011 | New record |   | CLR-01 CERT, Closed | VR-26-015 | ET |
| CL-26-029 | 2026-06-03 | Activities | VA-26-012 | New record |   | CLR-02 CERT, Closed | VR-26-015 | ET |
| CL-26-030 | 2026-06-03 | Activities | VA-26-013 | New record |   | CLR-03 CERT, Closed | VR-26-015 | ET |
| CL-26-031 | 2026-06-03 | Activities | VA-26-014 | New record |   | CLR-04 CERT, Closed | VR-26-015 | ET |
| CL-26-032 | 2026-06-03 | Activities | VA-26-015 | New record |   | CLR-05 CERT, Closed | VR-26-015 | ET |
| CL-26-033 | 2026-06-03 | Activities | VA-26-016 | New record |   | CSV-03 CSV, In Progress | VP-300 r2 | ET |
| CL-26-034 | 2026-06-03 | Deviations | DEV-26-027 | New record |   | CLR-05, minor, open | QA deviation log | ET |
| CL-26-035 | 2026-06-03 | Due List | - | Reissued | As of 2026-04-30 | As of 2026-05-31 | - | ET |

## Validation\_Packets\_June\_2026.pdf

[Open the file](inputs/Validation_Packets_June_2026.pdf) · PDF, 106 KB

```
--- page 1 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 1
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
CEN-01 Refrigerated centrifuge
Report no.
VR-26-016
Make / model
Eppendorf 5810 R
Protocol
VP-160 r1
Serial no.
5811GH204417
VTD activity
to be assigned
Location
Rm 118
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
03-Jun-2026
Execution end
03-Jun-2026
Speed (optical tachometer TA-04)
Set rpm
Measured rpm
Error %
1,000
1,003
0.3
2,500
2,510
0.4
4,000
3,992
0.2
Accept: error not more than 2.0 %
Chamber temperature (thermocouple TC-11)
Set °C
Measured °C
Error °C
4.0
5.1
1.1
20.0
20.6
0.6
Accept: error not more than 2.0 °C
Conclusion
Meets acceptance criteria. Requalification was due April 30; the unit was used for non-release work only until this report was
approved.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Josiah Huang
Josiah Huang
04-Jun-2026
QA approval
Julie Vargas
Julie Vargas
10-Jun-2026

--- page 2 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 2
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
INC-02 Incubator 30-35 C
Report no.
VR-26-017
Make / model
Binder BD 115
Protocol
VP-140 r3, section 7
Serial no.
17-20418
VTD activity
to be assigned
Location
Rm 121 (moved from Rm 118)
Change control
CC-26-014
Activity
Verification after change (VER)
Reason
Change
Scope
[ ] Full [X] Partial
Deviation
none
Execution start
04-Jun-2026
Execution end
05-Jun-2026
24 h map after move from Rm 118 to Rm 121, empty chamber, setpoint 32.5 °C
Probe
Location
Coldest °C
Warmest °C
1
Top left
32.2
33.4
2
Top right
32.1
33.6
3
Center
32.3
33.1
4
Bottom left
31.6
32.7
5
Bottom right
31.4
32.6
Accept: 30.0 to 35.0 °C at every probe
Conclusion
Chamber performance unchanged by the move. Verification after relocation only; loaded-chamber runs not repeated.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
08-Jun-2026
QA approval
Julie Vargas
Julie Vargas
11-Jun-2026

--- page 3 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 3
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
FRZ-13 -80 freezer, finished goods
Report no.
VR-26-018
Make / model
Thermo TSX60086A
Protocol
VP-130 r4
Serial no.
1131260701260412
VTD activity
to be assigned
Location
Rm 140
Change control
CC-26-011
Activity
Installation, operational and performance qualification
(IOPQ)
Reason
Initial
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
02-Jun-2026
Execution end
09-Jun-2026
IQ, June 2
Checks
Met
Not met at close
22
22
0
Accept: none open at close
OQ, June 3-4. Empty map, 24 h, setpoint -80 °C
Probe
Location
Coldest °C
Warmest °C
1
Top front left
-80.6
-75.9
2
Top rear right
-80.9
-77.7
3
Top center
-79.9
-74.6
4
Middle front right
-82.3
-75.8
5
Middle rear left
-79.6
-78.5
6
Middle center
-81.9
-77.1
7
Bottom front left
-80.0
-76.8
8
Bottom rear right
-80.9
-76.6
9
Bottom center
-80.0
-78.3
Accept: -65.0 °C or colder at every probe
PQ, June 8-9. Loaded map, 24 h, setpoint -80 °C
Probe
Location
Coldest °C
Warmest °C
1
Top front left
-80.8
-71.8
2
Top rear right
-81.1
-76.4
3
Top center
-80.4
-77.7
4
Middle front right
-82.2
-73.8
5
Middle rear left
-80.0
-75.2
6
Middle center
-79.6
-77.1
7
Bottom front left
-80.3
-77.1
8
Bottom rear right
-80.2
-77.7
9
Bottom center
-79.9
-77.1
Accept: -65.0 °C or colder at every probe
Function tests, June 4
Test
Result
Accept
Door open 60 s, time to return to -65 °C or
colder
31 min
60 min or less
High-temperature alarm, time to dispatch
4 min
15 min or less
Conclusion
Qualified for use. Replaces FRZ-03. Released to Distribution on approval of this report.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
10-Jun-2026
QA approval
Julie Vargas
Julie Vargas
16-Jun-2026

--- page 4 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 4
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
FRZ-07 -80 freezer, incoming tissue
Report no.
VR-26-019
Make / model
Panasonic MDF-DU76VA
Protocol
VP-130 r4
Serial no.
16050133
VTD activity
to be assigned
Location
Rm 108
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
DEV-26-028
Execution start
10-Jun-2026
Execution end
11-Jun-2026
Loaded map, 24 h, setpoint -80 °C
Probe
Location
Coldest °C
Warmest °C
1
Top front left
-79.7
-61.8
2
Top rear right
-77.4
-71.4
3
Top center
-79.9
-73.9
4
Middle front right
-77.7
-69.3
5
Middle rear left
-77.3
-70.9
6
Middle center
-77.9
-73.7
7
Bottom front left
-77.4
-71.5
8
Bottom rear right
-78.6
-69.4
9
Bottom center
-79.5
-70.8
Accept: -65.0 °C or colder at every probe
Function tests
Test
Result
Accept
Door open 60 s, time to return to -65 °C or
colder
74 min
60 min or less
High-temperature alarm, time to dispatch
4 min
15 min or less
Conclusion
DOES NOT MEET acceptance criteria at probe 1 and for door recovery. Upper door gasket is torn and frosted. Contents
moved to FRZ-01 on June 11 and unit tagged out. DEV-26-028 (major) opened. Repeat the full requalification after repair.
Outcome
[ ] Pass [ ] Pass with Deviation [X] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
12-Jun-2026
QA approval
Julie Vargas
Julie Vargas
18-Jun-2026

--- page 5 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 5
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
FRZ-08 -80 freezer, incoming tissue
Report no.
VR-26-020
Make / model
Panasonic MDF-DU76VA
Protocol
VP-130 r4
Serial no.
16050134
VTD activity
to be assigned
Location
Rm 108
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
11-Jun-2026
Execution end
12-Jun-2026
Loaded map, 24 h, setpoint -80 °C
Probe
Location
Coldest °C
Warmest °C
1
Top front left
-79.5
-74.5
2
Top rear right
-82.1
-70.3
3
Top center
-79.5
-72.7
4
Middle front right
-79.8
-75.1
5
Middle rear left
-80.4
-71.5
6
Middle center
-82.2
-77.3
7
Bottom front left
-81.0
-74.4
8
Bottom rear right
-80.4
-77.3
9
Bottom center
-82.1
-75.2
Accept: -65.0 °C or colder at every probe
Function tests
Test
Result
Accept
Door open 60 s, time to return to -65 °C or
colder
41 min
60 min or less
High-temperature alarm, time to dispatch
5 min
15 min or less
Conclusion
Meets acceptance criteria.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
15-Jun-2026
QA approval
Julie Vargas
Julie Vargas
18-Jun-2026

--- page 6 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 6
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
CSV-03 Label printing system
Report no.
VR-26-021
Make / model
LabelView Pro 9.1
Protocol
VP-300 r2
Serial no.
-
VTD activity
VA-26-016
Location
Server room
Change control
CC-26-010
Activity
Computer system validation (CSV)
Reason
Change
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
26-May-2026
Execution end
12-Jun-2026
Test scripts, LabelView Pro 9.1
Script group
Planned
Executed
Passed
Unresolved
Installation and
configuration
8
8
8
0
User access and audit
trail
11
11
11
0
Label content and
barcode, 14
templates
21
21
21
0
Backup and restore
4
4
4
0
Interface to
GraftTrack
6
6
6
0
Total
50
50
50
0
Accept: all scripts executed, none unresolved at close
Conclusion
Version 9.1 validated for intended use. Full script set run. Moved to production June 22.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
15-Jun-2026
QA approval
Julie Vargas
Julie Vargas
22-Jun-2026

--- page 7 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 7
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
PW-01 Purified water loop
Report no.
VR-26-022
Make / model
Mar Cor RO/DI
Protocol
VP-105 r3
Serial no.
MC-40771
VTD activity
to be assigned
Location
Rm 110
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
01-Jun-2026
Execution end
17-Jun-2026
Ten sampling days, June 1-12. Highest value at each point of use. Last plates read June 17.
Point of use
Conductivity at 25 °C,
µS/cm
TOC, ppb
Bioburden, CFU/mL
POU-1 Rm 110 loop return
0.84
121
3
POU-2 Rm 112 washers
0.88
138
2
POU-3 Rm 131
0.91
117
4
POU-4 Rm 132
0.86
109
7
POU-5 Rm 136
0.83
112
1
Accept: conductivity 1.3 µS/cm or less, TOC 500 ppb or less, bioburden 100 CFU/mL or less
Conclusion
Meets acceptance criteria at all points of use.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Folake Nelson
Folake Nelson
18-Jun-2026
QA approval
Julie Vargas
Julie Vargas
22-Jun-2026

--- page 8 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 8
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
DSE-01 Dose audit, freeze-dried bone
Report no.
VR-26-023
Make / model
VDmax25
Protocol
VP-210 r3
Serial no.
-
VTD activity
to be assigned
Location
Contract irradiator
Change control
none
Activity
Dose audit (DA)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
01-Jun-2026
Execution end
18-Jun-2026
Dose audit, VDmax25, second quarter 2026
Item
Result
Accept
Lot sampled
FDB-26-0519
-
Average bioburden, 10 units
12 CFU/unit
1,000 or less
Delivered dose, lowest, % of
verification dose
97 %
-
Delivered dose, highest, % of
verification dose
104 %
110 % or less
Sterility tests, 10 units, 14 days, in test
June 4-18
0 positive of 10
1 or fewer
Conclusion
Audit accepted. 25 kGy dose remains substantiated.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Folake Nelson
Folake Nelson
19-Jun-2026
QA approval
Julie Vargas
Julie Vargas
23-Jun-2026

--- page 9 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 9
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
AUT-01 Autoclave, instrument prep
Report no.
VR-26-024
Make / model
Getinge 533LS
Protocol
VP-110 r4
Serial no.
SEU1640227
VTD activity
to be assigned
Location
Rm 112
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
09-Jun-2026
Execution end
18-Jun-2026
Three loaded runs, 121 °C, 30 min exposure, 12 thermocouples, 10 biological indicators per run. Indicators
incubated 7 days, last read June 18.
Run
Date
Lowest °C
Highest °C
Lowest F0, min
BI positive of 10
1
June 9
121.4
122.5
33.6
0
2
June 10
121.3
122.4
32.9
0
3
June 11
121.5
122.7
34.2
0
Accept: 121.0 to 124.0 °C during exposure, F0 15.0 min or more, no BI growth
Conclusion
Meets acceptance criteria.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
19-Jun-2026
QA approval
Julie Vargas
Julie Vargas
24-Jun-2026

--- page 10 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 10
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
SLR-05 Tray sealer, packaging
Report no.
VR-26-025
Make / model
Belco BM 2020-S
Protocol
VP-151 r1
Serial no.
BM-14487
VTD activity
to be assigned
Location
Rm 135
Change control
CC-26-012
Activity
Installation qualification (IQ)
Reason
Initial
Scope
[ ] Full [X] Partial
Deviation
none
Execution start
24-Jun-2026
Execution end
24-Jun-2026
Installation checks
Group
Checks
Met
Not met at close
Identification and
documents
6
6
0
Utilities: 120 V, air 80 psi
4
4
0
Calibration of temperature,
pressure and timer
3
3
0
Safety and guarding
3
3
0
Accept: none open at close
Conclusion
Installed per specification. Proceed to OQ. Not released for production.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
24-Jun-2026
QA approval
Julie Vargas
Julie Vargas
24-Jun-2026

--- page 11 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 11
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
SLR-02 Pouch sealer, packaging
Report no.
VR-26-026
Make / model
Accu-Seal 635
Protocol
VP-150 r3
Serial no.
63519-0117
VTD activity
to be assigned
Location
Rm 135
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
DEV-26-033
Execution start
17-Jun-2026
Execution end
18-Jun-2026
Three runs at nominal settings, 30 pouches per run (15 peel, 15 dye)
Run
Seal strength
lowest, lbf/in
Average
Highest
Dye leaks of 15
1
1.52
1.81
2.10
0
2
1.47
1.76
2.04
0
3
1.61
1.88
2.17
0
Accept: every seal 1.0 lbf/in or stronger, no dye leaks
Conclusion
Meets acceptance criteria. DEV-26-033 (minor): tensile tester TT-02 was used with its calibration certificate not yet on file.
Remains open until the certificate is filed; results not affected per QA.
Outcome
[ ] Pass [X] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
19-Jun-2026
QA approval
Julie Vargas
Julie Vargas
25-Jun-2026

--- page 12 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 12
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
CLR-03 Processing Suite 3, ISO 7
Report no.
VR-26-027
Make / model
-
Protocol
VP-120 r5, section 8
Serial no.
-
VTD activity
to be assigned
Location
Rm 133
Change control
CC-26-016
Activity
Verification after change (VER)
Reason
Change
Scope
[ ] Full [X] Partial
Deviation
none
Execution start
22-Jun-2026
Execution end
22-Jun-2026
Filter H-3, post-installation leak test
Filter
Highest penetration, %
Accept
H-3 (new, s/n 26-118804)
0.004
0.010 or less
Airborne particles 0.5 µm and larger, at rest
Location
Average, particles per ft³
1
880
2
1,020
3
1,240
4
960
5
790
Accept, ISO 7: 10,000 per ft³ (352,000 per m³) or fewer
Room
Test
Result
Accept
Air changes per hour
44
30 or more
Differential pressure to Rm 130
0.031 in. w.c.
0.020 or more
Conclusion
Room passes at rest after replacement of HEPA filter H-3. Other filters not tested; full certification last done May 13, 2026.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Arthur Lynch, Foothill Cleanroom
Certification
Arthur Lynch
23-Jun-2026
QA approval
Julie Vargas
Julie Vargas
26-Jun-2026

--- page 13 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 13
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
DSE-02 Dose audit, frozen soft tissue
Report no.
VR-26-028
Make / model
VDmax25
Protocol
VP-210 r3
Serial no.
-
VTD activity
to be assigned
Location
Contract irradiator
Change control
none
Activity
Dose audit (DA)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
04-Jun-2026
Execution end
23-Jun-2026
Dose audit, VDmax25, second quarter 2026
Item
Result
Accept
Lot sampled
FST-26-0522
-
Average bioburden, 10 units
58 CFU/unit
1,000 or less
Delivered dose, lowest, % of
verification dose
98 %
-
Delivered dose, highest, % of
verification dose
106 %
110 % or less
Sterility tests, 10 units, 14 days, in test
June 9-23
1 positive of 10
1 or fewer
Conclusion
Audit accepted with one positive of ten. 25 kGy dose remains substantiated. Isolate sent for identification, for trending.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Folake Nelson
Folake Nelson
24-Jun-2026
QA approval
Julie Vargas
Julie Vargas
26-Jun-2026

--- page 14 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 14
FOOTHILL CLEANROOM CERTIFICATION
1120 W. Magnolia Blvd., Burbank, CA 91506
Biosafety Cabinet Field Certification, NSF/ANSI 49 Class II Type A2
Customer
Glassell Tissue Services, Inc.
Certificate
FCC-26-1187
Site visit
06/16/2026 and 06/17/2026
Certifier
Arthur Lynch
Photometer
ATI 2i, cal due 01/2027
Velocity meter
TSI 9565, cal due 11/2026
Cabinet
Serial no.
Room
Date
Inflow,
avg fpm
Downflow,
avg fpm
HEPA leak,
highest %
Result
BSC-01
118342
Rm 131
06/16/2026
106
55
0.003
PASS
BSC-02
118343
Rm 131
06/16/2026
104
54
0.005
PASS
BSC-03
121907
Rm 132
06/16/2026
108
56
0.002
PASS
BSC-04
194655081619
Rm 132
06/17/2026
103
53
0.032 *
PASS after
repair
BSC-05
187120052218
Rm 118
06/17/2026
105
57
0.004
PASS
BSC-06
231877042324
Rm 133
-
-
-
-
NOT TESTED **
Limits: inflow 100 fpm or more. Downflow 50 to 60 fpm. HEPA leak 0.010 % or less. Smoke patterns acceptable in all five cabinets tested.
* BSC-04: leak of 0.032 % as found at lower left edge of downflow filter. Patched with RTV silicone, about 2 sq in. Leak test
repeated: 0.004 % as left. Velocities were taken after the patch.
** BSC-06: in use for a donor run both days. Return visit booked for 07/08/2026.
Certifier
Arthur Lynch
06/17/2026
Glassell Tissue Services: vendor report acceptance, Form F-031-3
Report no.
VR-26-029
Protocol
VP-125 r3
Activity
CERT, full, periodic
Systems
accepted
BSC-01 to BSC-05
Deviation
DEV-26-030 (BSC-04 as-found leak, major),
closed 26-Jun-2026
Outcome
Pass. BSC-04: Pass with
Deviation
Role
Name
Signature
Date
QA approval
Julie Vargas
Julie Vargas
29-Jun-2026

--- page 15 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 15
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
LYO-02 Lyophilizer 2
Report no.
VR-26-030
Make / model
SP VirTis Genesis 35
Protocol
VP-115 r4
Serial no.
GEN-35-22961
VTD activity
to be assigned
Location
Rm 136
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
DEV-26-031
Execution start
15-Jun-2026
Execution end
23-Jun-2026
Shelf temperature, 5 probes per shelf
Shelf
At -40.0 °C: coldest
warmest
At +25.0 °C: coldest
warmest
1
-40.8
-39.3
24.4
25.7
2
-40.6
-39.1
24.6
25.9
3
-40.9
-38.6
24.3
26.1
4
-40.7
-39.2
24.5
25.8
Accept: within 2.0 °C of setpoint
Vacuum
Test
Result
Accept
Ultimate vacuum, empty and dry
27 mTorr
50 or less
Pressure rise over 30 min, isolated
14 mTorr
30 or less
Residual moisture, three product runs, 6 samples per run
Run
Average %
Highest %
1
2.6
3.1
2
3.0
3.6
3
2.4
2.9
Accept: 6.0 % or less
Conclusion
Meets acceptance criteria. DEV-26-031 (minor): logger channel 9 lost signal for 40 min in run 1; the paired channel 10
covered the gap. Closed June 26.
Outcome
[ ] Pass [X] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
24-Jun-2026
QA approval
Julie Vargas
Julie Vargas
29-Jun-2026

--- page 16 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 16
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
SLR-05 Tray sealer, packaging
Report no.
VR-26-031
Make / model
Belco BM 2020-S
Protocol
VP-151 r1
Serial no.
BM-14487
VTD activity
to be assigned
Location
Rm 135
Change control
CC-26-012
Activity
Operational qualification (OQ)
Reason
Initial
Scope
[ ] Full [X] Partial
Deviation
none
Execution start
25-Jun-2026
Execution end
29-Jun-2026
Controls
Test
Set
Measured
Error
Platen temperature, °C
130.0
131.2
1.2
Platen temperature, °C
145.0
146.8
1.8
Platen temperature, °C
160.0
161.5
1.5
Dwell time, s
1.00
1.02
0.02
Dwell time, s
2.00
2.04
0.04
Accept: temperature error 3.0 °C or less, dwell error 0.10 s or less
Seal window, 30 pouches per setting (15 peel, 15 dye)
Setting
Seal strength lowest, lbf/in
Average
Dye leaks of 15
Low: 130 °C, 1.0 s
1.18
1.37
0
High: 160 °C, 2.0 s
1.66
1.92
0
Accept: every seal 1.0 lbf/in or stronger, no dye leaks
Conclusion
Operating window confirmed at 130 to 160 °C, 1.0 to 2.0 s. PQ scheduled for the week of July 13. Not released for
production.
Outcome
[X] Pass [ ] Pass with Deviation [ ] Fail
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
30-Jun-2026
QA approval
Julie Vargas
Julie Vargas
30-Jun-2026

--- page 17 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 17
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
MST-01 Moisture analyzer, Karl Fischer
Report no.
VR-26-032
Make / model
Metrohm 917
Protocol
VP-165 r2
Serial no.
1.917.00104133
VTD activity
to be assigned
Location
Rm 118
Change control
none
Activity
Requalification (RQ)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
24-Jun-2026
Execution end
25-Jun-2026
Water standard, 1.00 %, six replicates
Replicate
1
2
3
4
5
6
Recovery %
99.2
100.4
99.8
98.9
100.1
99.6
Accept: mean recovery 97.0 to 103.0 %, RSD 2.0 % or less
Summary
Mean recovery
RSD
99.7 %
0.6 %
Conclusion
Submitted for QA review June 26.
Outcome
[ ] Pass [ ] Pass with Deviation [ ] Fail (pending QA review)
Role
Name
Signature
Date
Executed by
Emma Torres
Emma Torres
26-Jun-2026
QA approval
Julie Vargas
IN QA REVIEW

--- page 18 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 18
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Validation Report Summary
Form F-031-1
System
DSE-03 Dose audit, dermis
Report no.
not issued
Make / model
VDmax25
Protocol
VP-210 r3
Serial no.
-
VTD activity
to be assigned
Location
Contract irradiator
Change control
none
Activity
Dose audit (DA)
Reason
Periodic
Scope
[X] Full [ ] Partial
Deviation
none
Execution start
18-Jun-2026
Execution end
in progress
Dose audit, VDmax25, second quarter 2026. Interim page.
Step
Status
Lot sampled
DRM-26-0611
Samples pulled and shipped to irradiator
June 18
Irradiated samples received, sterility tests started
June 23
14-day incubation ends
July 7
Conclusion
No results yet. Report to follow after final reading.
Role
Name
Signature
Date
Executed by
Folake Nelson
in progress
QA approval
Julie Vargas

--- page 19 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 19
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Requalification Extension
Form F-031-2
Extension ref.
VEX-26-02
System
WSH-01 Washer-disinfector,
instruments
Requalification
RQ, 12 months, VP-112 r2
Last qualified
25-Jun-2025
Current due date
30-Jun-2026
Extended due
date
31-Jul-2026
Reason
The dryer heater element failed on June 22. The replacement is due July 17. Requalification will be run once the dryer
works, so that it covers the repaired unit.
Controls until then
Wash and thermal disinfection stages are unaffected. A0 printout is checked by the operator and a second person on every
cycle (3,000 or more). Instruments are dried in the Rm 112 cabinet. No printout below 3,000 in the past 12 months.
Role
Name
Signature
Date
Requested by
Emma Torres
Emma Torres
23-Jun-2026
Owner
Oscar Gray
Oscar Gray
23-Jun-2026
Approved, Quality
Adaeze Carroll
Adaeze Carroll
24-Jun-2026

--- page 20 of 20 ---
Closed and open validation packets, June 2026. Summary pages. Document Control
Page 20
Glassell Tissue Services, Inc.
3450 N. San Fernando Rd., Los Angeles, CA 90065
Deviation Log Extract
Form F-012-2
Validation deviations opened or closed June 1 to June 30, 2026. Printed 01-Jul-2026 by J. Vargas.
Deviation
System
Opened
Class
Description
Disposition
Closed
DEV-26-027
CLR-05
13-May-2026
Minor
Pressure gauge label missing
calibration due date.
Gauge in calibration. Label
replaced.
12-Jun-2026
DEV-26-028
FRZ-07
11-Jun-2026
Major
Warmest probe -61.8 °C and
door recovery 74 min in loaded
map. Upper door gasket torn.
Unit emptied and tagged
out. Gasket on order.
OPEN
DEV-26-030
BSC-04
17-Jun-2026
Major
HEPA leak 0.032 % as found at
lower left filter edge.
Patched and retested same
day. Environmental
monitoring since December
reviewed, no excursions, no
tissue affected.
26-Jun-2026
DEV-26-031
LYO-02
17-Jun-2026
Minor
Logger channel 9 lost signal for
40 min in run 1.
Paired channel 10 covered
the gap. Data accepted.
26-Jun-2026
DEV-26-033
SLR-02
18-Jun-2026
Minor
Tensile tester TT-02 used with
calibration certificate not on file.
Certificate requested from
calibration vendor.
OPEN
Numbers not listed belong to other departments.
```
