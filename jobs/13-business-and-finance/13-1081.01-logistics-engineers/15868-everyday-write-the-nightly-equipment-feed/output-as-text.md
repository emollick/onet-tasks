# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WCE-IS-GRH\_v2.0\_2026-01-14.docx

[Open the file](output/WCE-IS-GRH_v2.0_2026-01-14.docx) · Word document, 78 KB

Interface Specification WCE-IS-GRH, version 2.0, 2026-01-14  
Wachusett Clinical Equipment, Inc., 41 Millbrook Street, Worcester, MA

This document describes the files Wachusett Clinical Equipment (WCE) sends to Greendale Regional Hospital (GRH) each night, and how each field converts to the CMMS import layouts in HTM-IT-07 Rev C, Appendix A. It replaces version 1.3 in full. The section order follows HTM-IT-07 Rev C, section 3.

**Contents**

[1. Document control [2](#document-control)](#document-control)

[1.1 Revision history [2](#revision-history)](#revision-history)

[1.2 Terms used [2](#terms-used)](#terms-used)

[2. Scope and file summary [2](#scope-and-file-summary)](#scope-and-file-summary)

[3. Transport and schedule [3](#transport-and-schedule)](#transport-and-schedule)

[3.1 How to know a set is complete [3](#how-to-know-a-set-is-complete)](#how-to-know-a-set-is-complete)

[3.2 EQM and the other files cover different times [3](#eqm-and-the-other-files-cover-different-times)](#eqm-and-the-other-files-cover-different-times)

[4. Record layouts [4](#record-layouts)](#record-layouts)

[4.1 EQM, equipment [4](#eqm-equipment)](#eqm-equipment)

[4.2 MOV, movements [5](#mov-movements)](#mov-movements)

[4.3 WOR, work orders [6](#wor-work-orders)](#wor-work-orders)

[4.4 CTL, control file [7](#ctl-control-file)](#ctl-control-file)

[5. Code tables [8](#code-tables)](#code-tables)

[6. Selection and update rules [12](#selection-and-update-rules)](#selection-and-update-rules)

[6.1 Which rows are sent [12](#which-rows-are-sent)](#which-rows-are-sent)

[6.2 How each event appears [12](#how-each-event-appears)](#how-each-event-appears)

[6.3 Load order [13](#load-order)](#load-order)

[6.4 A movement or work order for a unit not in that night’s EQM [13](#a-movement-or-work-order-for-a-unit-not-in-that-nights-eqm)](#a-movement-or-work-order-for-a-unit-not-in-that-nights-eqm)

[7. Control totals and load checks [14](#control-totals-and-load-checks)](#control-totals-and-load-checks)

[7.1 Recomputing the totals [14](#recomputing-the-totals)](#recomputing-the-totals)

[7.2 File checks [14](#file-checks)](#file-checks)

[7.3 Row checks [14](#row-checks)](#row-checks)

[8. Mapping to the GRH import layouts [16](#mapping-to-the-grh-import-layouts)](#mapping-to-the-grh-import-layouts)

[8.1 Conversions used throughout [16](#conversions-used-throughout)](#conversions-used-throughout)

[8.2 A.1 Equipment [16](#a.1-equipment)](#a.1-equipment)

[8.3 A.2 Location history [17](#a.2-location-history)](#a.2-location-history)

[8.4 A.3 Work order history [18](#a.3-work-order-history)](#a.3-work-order-history)

[8.5 Crosswalks and rules [19](#crosswalks-and-rules)](#crosswalks-and-rules)

[8.6 Values that can be longer than the GRH limit [21](#values-that-can-be-longer-than-the-grh-limit)](#values-that-can-be-longer-than-the-grh-limit)

[8.7 WCE fields with no place in the GRH layouts [22](#wce-fields-with-no-place-in-the-grh-layouts)](#wce-fields-with-no-place-in-the-grh-layouts)

[9. Traced example [22](#traced-example)](#traced-example)

[9.1 Rows as sent [22](#rows-as-sent)](#rows-as-sent)

[9.2 Import values [22](#import-values)](#import-values)

[9.3 Totals to expect from the whole set [24](#totals-to-expect-from-the-whole-set)](#totals-to-expect-from-the-whole-set)

[10. Changes since the last version issued to GRH [24](#changes-since-the-last-version-issued-to-grh)](#changes-since-the-last-version-issued-to-grh)

[10.1 Changes by file and field [24](#changes-by-file-and-field)](#changes-by-file-and-field)

[10.2 Field positions, version 1.3 and now [25](#field-positions-version-1.3-and-now)](#field-positions-version-1.3-and-now)

[11. Support and resends [26](#support-and-resends)](#support-and-resends)

[11.1 Contacts [26](#contacts)](#contacts)

[11.2 When a night is missed [26](#when-a-night-is-missed)](#when-a-night-is-missed)

[11.3 Resend names [26](#resend-names)](#resend-names)

[11.4 What is in a resend, and how to load it [26](#what-is-in-a-resend-and-how-to-load-it)](#what-is-in-a-resend-and-how-to-load-it)

[12. Open points [27](#open-points)](#open-points)

#### 1. Document control

[TABLE]

##### 1.1 Revision history

| **Version** | **Date**   | **Change**                                                                                                                                                                                                                                |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1.0**     | 2019-04-15 | First issue. EQM file only.                                                                                                                                                                                                               |
| **1.1**     | 2020-02-03 | MOV file added.                                                                                                                                                                                                                           |
| **1.2**     | 2021-06-21 | WOR file added. PM_RESULT codes A and N added.                                                                                                                                                                                            |
| **1.3**     | 2022-09-12 | LAST_EST_DATE added to EQM. Contacts updated.                                                                                                                                                                                             |
| **2.0**     | 2026-01-14 | Complete replacement. Record layouts, codes, selection rules, schedule and contacts brought up to the feed in production. Control file, load checks and mapping to the GRH import layouts added. Section 10 lists every change since 1.3. |

##### 1.2 Terms used

| **Term**            | **Meaning**                                                                                        |
|---------------------|----------------------------------------------------------------------------------------------------|
| **Set**             | The four files for one business date: EQM, MOV, WOR and CTL.                                       |
| **Assigned to GRH** | WCE has allotted the unit to GRH. A unit at the WCE depot for repair can still be assigned to GRH. |
| **Released**        | WCE has ended the assignment. The unit is no longer GRH’s and leaves the EQM file.                 |

#### 2. Scope and file summary

The feed covers every unit assigned to GRH in DepotTrak, the WCE tracking and maintenance system. That is WCE-owned rental units, WCE-owned loaners, and GRH-owned units that WCE maintains and tracks under service contract. Units at the WCE depot for repair, or loaded for delivery, are included while they are assigned to GRH. GRH equipment that WCE does not maintain is not in the feed.

There are no patient fields. NOTES in the WOR file is free text typed by WCE technicians.

| **File** | **Holds**                                                                   | **Full or incremental** | **Record key**                    | **Sorted by** | **Rows on 2026-01-13** |
|----------|-----------------------------------------------------------------------------|-------------------------|-----------------------------------|---------------|------------------------|
| **EQM**  | Equipment. One row for each unit assigned to GRH when the job runs.         | Full snapshot           | ASSET_TAG                         | ASSET_TAG     | 175                    |
| **MOV**  | Movements. One row for each unit for each move posted on the business date. | Incremental             | MOVE_ID                           | MOVE_ID       | 20                     |
| **WOR**  | Work orders closed, cancelled or reopened on the business date.             | Incremental             | WO_NO. WO_REV gives the revision. | WO_NO, WO_REV | 17                     |
| **CTL**  | Control file. One row for each data file, with row count and hash total.    | Control                 | FILE_NAME                         | EQM, MOV, WOR | 3                      |

**What the feed does not tell you.** A new work order is not sent when it is opened. GRH first sees an order when it is closed or cancelled. There is also no row that says a unit has been released: the unit stops appearing in EQM (section 6.2).

#### 3. Transport and schedule

| **Item**                | **Value**                                                                                                                                                                                           |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Method**              | SFTP push by WCE, SSH key sign-in, port 22                                                                                                                                                          |
| **Host and folder**     | sftp.greendaleregional.org, /inbound/wce/                                                                                                                                                           |
| **Run time**            | 03:15 every day, including weekends and holidays                                                                                                                                                    |
| **Time zone**           | US Eastern, America/New_York. All dates and times in the files are Eastern local time, with daylight saving in season. They carry no UTC offset.                                                    |
| **Business date**       | The calendar day before the run, 00:00:00 to 23:59:59                                                                                                                                               |
| **File names**          | WCE_GRH\_{file}\_{yyyyMMdd}.txt, where the date is the business date, not the date of the run. Example: WCE_GRH_EQM_20260113.txt, written at 03:15 on 2026-01-14. Resend names are in section 11.3. |
| **Upload**              | Each file is uploaded as {file name}.tmp and renamed when the upload is complete. Ignore any file ending in .tmp.                                                                                   |
| **Send order, retries** | EQM, MOV, WOR, CTL. Up to 3 attempts, 15 minutes apart.                                                                                                                                             |
| **Encoding**            | UTF-8, no byte order mark                                                                                                                                                                           |
| **Delimiter**           | Pipe \| between fields. No pipe after the last field.                                                                                                                                               |
| **Text qualifier**      | None. A quotation mark in a file is part of the data. Turn off quote handling in the parser.                                                                                                        |
| **Line end**            | CRLF on every line, including the last                                                                                                                                                              |
| **Header**              | First line of every file, field names exactly as in section 4. No trailer row.                                                                                                                      |
| **Dates and numbers**   | Date YYYY-MM-DD. Date-time YYYY-MM-DD HH:MM:SS, 24-hour. Whole numbers with no leading zeros and no separators.                                                                                     |
| **Empty values**        | Nothing between the two pipes. If the last field is empty, the line ends with a pipe.                                                                                                               |
| **Trailing spaces**     | Removed from all fields                                                                                                                                                                             |
| **Files with no rows**  | Sent with the header row only. All four files are sent every night.                                                                                                                                 |

##### 3.1 How to know a set is complete

CTL is sent last. When the CTL file for a business date is in the folder under its final name, the other three are there too. Start the load on the arrival of CTL, then check the count and hash of each file it names (section 7). If there is no CTL file by 06:00 Eastern, treat the set as missed and follow section 11.2.

##### 3.2 EQM and the other files cover different times

EQM shows each unit as it stands when the job runs, about 03:15. MOV and WOR stop at midnight. Anything posted between midnight and the run is already in EQM, but its MOV or WOR row comes in the next night’s set. A difference between EQM and the last movement is therefore not an error. EQM is right for current status and location.

#### 4. Record layouts

**Use** column: R = always filled. C = filled only under the condition given. O = may be empty at any time. **Max** is the longest value WCE will send, in characters. Code values are in section 5. Each file’s header row is shown as sent. Rows wrap here but each is a single line in the file.

##### 4.1 EQM, equipment

Header row, then the row the examples come from:

ASSET_TAG\|SERIAL_NO\|MODEL_CODE\|MFR_NAME\|MODEL_DESC\|DEVICE_CAT\|UDI_DI\|SW_VERSION\|OWNERSHIP\|STATUS\|LOC_CODE\|LOC_DATE\|DEPLOY_DATE\|PM_INTERVAL_MO\|LAST_PM_DATE\|NEXT_PM_DATE\|LAST_EST_DATE\|RISK_CLASS\|RECALL_FLAG\|LAST_UPD_TS

WC004417\|81700603\|HV-8100\|Halden Medical\|Infusion pump, large volume, single channel\|INF\|00840312008109\|9.33.2\|R\|DP\|M4-ICU\|2026-01-13\|2025-01-27\|12\|2026-01-13\|2027-01-31\|2026-01-13\|H\|N\|2026-01-13 10:55:17

| **Pos** | **Field**      | **Type**  | **Max** | **Use** | **Format**          | **Code set**    | **Description**                                                                                                               | **Example**                                 |
|---------|----------------|-----------|---------|---------|---------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| 1       | ASSET_TAG      | Text      | 8       | R       | WC + 6 digits       |                 | WCE asset tag, bar-coded on the unit. Never reused.                                                                           | WC004417                                    |
| 2       | SERIAL_NO      | Text      | 30      | R       |                     |                 | Manufacturer serial number from the data plate. Unique only within a manufacturer, so do not use it as a key.                 | 81700603                                    |
| 3       | MODEL_CODE     | Text      | 12      | R       |                     |                 | Manufacturer model or catalog number.                                                                                         | HV-8100                                     |
| 4       | MFR_NAME       | Text      | 40      | R       |                     |                 | Manufacturer name.                                                                                                            | Halden Medical                              |
| 5       | MODEL_DESC     | Text      | 50      | R       |                     |                 | Model description. WCE holds up to 80 characters and cuts to 50, so some end mid-word.                                        | Infusion pump, large volume, single channel |
| 6       | DEVICE_CAT     | Code      | 3       | R       |                     | DEVCAT, 5.1     | Device category.                                                                                                              | INF                                         |
| 7       | UDI_DI         | Text      | 14      | C       | 14 digits           |                 | Device identifier part of the UDI (GTIN-14). Load as text: leading zeros matter. Empty for models labeled before UDI applied. | 00840312008109                              |
| 8       | SW_VERSION     | Text      | 15      | C       |                     |                 | Installed software or firmware version. Empty for devices with no software.                                                   | 9.33.2                                      |
| 9       | OWNERSHIP      | Code      | 1       | R       |                     | OWNER, 5.2      | Who owns the unit.                                                                                                            | R                                           |
| 10      | STATUS         | Code      | 2       | R       |                     | ASTAT, 5.3      | Current unit status.                                                                                                          | DP                                          |
| 11      | LOC_CODE       | Code      | 8       | R       |                     | Locations, 5.15 | Where the unit is now. DEPOT or a GRH unit code.                                                                              | M4-ICU                                      |
| 12      | LOC_DATE       | Date      | 10      | R       | YYYY-MM-DD          |                 | Date the unit reached LOC_CODE. A reversed move is ignored, so the date goes back with it.                                    | 2026-01-13                                  |
| 13      | DEPLOY_DATE    | Date      | 10      | R       | YYYY-MM-DD          |                 | Date the unit was assigned to GRH. Can be earlier than the delivery date.                                                     | 2025-01-27                                  |
| 14      | PM_INTERVAL_MO | Integer   | 2       | R       | Whole number        |                 | Scheduled PM interval in months.                                                                                              | 12                                          |
| 15      | LAST_PM_DATE   | Date      | 10      | R       | YYYY-MM-DD          |                 | Date of the last passed PM. A failed PM does not change it. For a new unit it is set by the incoming inspection.              | 2026-01-13                                  |
| 16      | NEXT_PM_DATE   | Date      | 10      | R       | YYYY-MM-DD          |                 | PM due date: last day of the month in which LAST_PM_DATE plus PM_INTERVAL_MO falls. Is in the past when a PM is overdue.      | 2027-01-31                                  |
| 17      | LAST_EST_DATE  | Date      | 10      | C       | YYYY-MM-DD          |                 | Date of the last passed electrical safety test. Empty for non-powered units.                                                  | 2026-01-13                                  |
| 18      | RISK_CLASS     | Code      | 1       | R       |                     | RISK, 5.4       | Maintenance risk class.                                                                                                       | H                                           |
| 19      | RECALL_FLAG    | Code      | 1       | R       |                     | Y / N, 5.5      | Y if an open manufacturer recall or field action applies to the unit.                                                         | N                                           |
| 20      | LAST_UPD_TS    | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |                 | Last change of any kind to the unit’s record.                                                                                 | 2026-01-13 10:55:17                         |

##### 4.2 MOV, movements

Header row, then the two rows the examples come from. REV_MOVE_ID is from the second row, the rest from the first:

MOVE_ID\|MOVE_TYPE\|ASSET_TAG\|FROM_LOC\|TO_LOC\|MOVE_TS\|POSTED_TS\|TICKET_NO\|REASON\|TECH_ID\|REV_MOVE_ID\|SWAP_ASSET

318412\|SW\|WC008036\|DEPOT\|M2-OR\|2026-01-13 09:04:45\|2026-01-13 09:04:54\|T26-00173\|RP\|D108\|\|WC002868

318417\|CN\|WC004959\|M1-EQRM\|M5-MS\|2026-01-13 11:02:24\|2026-01-13 11:09:10\|T26-00177\|KE\|D112\|318416\|

| **Pos** | **Field**   | **Type**  | **Max** | **Use** | **Format**          | **Code set**    | **Description**                                                                                          | **Example**         |
|---------|-------------|-----------|---------|---------|---------------------|-----------------|----------------------------------------------------------------------------------------------------------|---------------------|
| 1       | MOVE_ID     | Integer   | 10      | R       | Whole number        |                 | Move number. Rises in posting order. Gaps are normal: the series covers all WCE moves, not only GRH’s.   | 318412              |
| 2       | MOVE_TYPE   | Code      | 2       | R       |                     | MTYPE, 5.6      | Type of move.                                                                                            | SW                  |
| 3       | ASSET_TAG   | Text      | 8       | R       | WC + 6 digits       |                 | Unit moved.                                                                                              | WC008036            |
| 4       | FROM_LOC    | Code      | 8       | R       |                     | Locations, 5.15 | Location the unit left.                                                                                  | DEPOT               |
| 5       | TO_LOC      | Code      | 8       | R       |                     | Locations, 5.15 | Location the unit went to.                                                                               | M2-OR               |
| 6       | MOVE_TS     | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |                 | When the unit physically moved, from a handheld scan or keyed from a paper ticket.                       | 2026-01-13 09:04:45 |
| 7       | POSTED_TS   | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |                 | When the move was posted in DepotTrak. Can be days after MOVE_TS. This is the time that selects the row. | 2026-01-13 09:04:54 |
| 8       | TICKET_NO   | Text      | 12      | R       |                     |                 | Delivery ticket. One ticket can cover several units.                                                     | T26-00173           |
| 9       | REASON      | Code      | 2       | R       |                     | MREAS, 5.7      | Reason for the move.                                                                                     | RP                  |
| 10      | TECH_ID     | Text      | 4       | R       |                     |                 | ID of the driver or technician who made the move. Names are not sent.                                    | D108                |
| 11      | REV_MOVE_ID | Integer   | 10      | C       | Whole number        |                 | Filled on a CN row only: the MOVE_ID being cancelled.                                                    | 318416              |
| 12      | SWAP_ASSET  | Text      | 8       | C       | WC + 6 digits       |                 | Filled on an SW row only: the tag of the other unit in the swap.                                         | WC002868            |

##### 4.3 WOR, work orders

Header row, then the two rows the examples come from. FAIL_CODE is from the second row, the rest from the first:

WO_NO\|WO_REV\|ASSET_TAG\|WO_TYPE\|PRIORITY\|OPEN_TS\|CLOSE_TS\|WO_STATUS\|FAIL_CODE\|RESOL_CODE\|LABOR_MIN\|PM_RESULT\|EST_RESULT\|TECH_ID\|NEXT_PM_DATE\|NOTES

W0058211\|0\|WC004417\|PM\|4\|2026-01-05 06:00:00\|2026-01-13 09:41:18\|C\|\|PMC\|35\|P\|P\|B203\|2027-01-31\|Annual PM. Flow accuracy 0.8% at 125 mL/hr. Battery runtime ok. New PM sticker.

W0058296\|2\|WC003494\|CM\|2\|2026-01-06 09:14:04\|2026-01-13 13:26:51\|C\|OCC\|RPL\|130\|\|P\|B204\|\|Came back with same occlusion alarm. Force sensor replaced and calibrated. 3 occlusion tests pass at 20, 35 and 60 mL.

| **Pos** | **Field**    | **Type**  | **Max** | **Use** | **Format**          | **Code set** | **Description**                                                                                                                                         | **Example**                                                                     |
|---------|--------------|-----------|---------|---------|---------------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| 1       | WO_NO        | Text      | 8       | R       | W + 7 digits        |              | Work order number.                                                                                                                                      | W0058211                                                                        |
| 2       | WO_REV       | Integer   | 2       | R       | Whole number        |              | 0 the first time the order is closed or cancelled. Goes up by 1 at each later status change. GRH can miss a number (section 6.1).                       | 0                                                                               |
| 3       | ASSET_TAG    | Text      | 8       | R       | WC + 6 digits       |              | Unit worked on.                                                                                                                                         | WC004417                                                                        |
| 4       | WO_TYPE      | Code      | 2       | R       |                     | WTYPE, 5.8   | Type of work.                                                                                                                                           | PM                                                                              |
| 5       | PRIORITY     | Code      | 1       | R       |                     | WPRI, 5.9    | Priority.                                                                                                                                               | 4                                                                               |
| 6       | OPEN_TS      | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | When the order was first opened. A reopen does not change it.                                                                                           | 2026-01-05 06:00:00                                                             |
| 7       | CLOSE_TS     | Date-time | 19      | C       | YYYY-MM-DD HH:MM:SS |              | When the order was closed or cancelled. Filled when WO_STATUS is C or X, empty when R. The time of a reopen is not sent.                                | 2026-01-13 09:41:18                                                             |
| 8       | WO_STATUS    | Code      | 1       | R       |                     | WSTAT, 5.10  | Order status.                                                                                                                                           | C                                                                               |
| 9       | FAIL_CODE    | Code      | 3       | C       |                     | FAIL, 5.11   | Failure found. Filled on a closed CM order. Keeps its value if the order is reopened. Can be empty on a cancelled CM order. Empty for other work types. | OCC                                                                             |
| 10      | RESOL_CODE   | Code      | 3       | R       |                     | RESOL, 5.12  | What was done. Keeps its value if the order is reopened.                                                                                                | PMC                                                                             |
| 11      | LABOR_MIN    | Integer   | 5       | R       | Whole number        |              | Total labor minutes on the order to date, all revisions. Not the minutes added since the last send.                                                     | 35                                                                              |
| 12      | PM_RESULT    | Code      | 1       | C       |                     | PMRES, 5.13  | PM outcome. Filled on a closed PM order. Keeps its value if the order is reopened. Empty for other work types.                                          | P                                                                               |
| 13      | EST_RESULT   | Code      | 1       | C       |                     | P / F, 5.14  | Electrical safety test outcome. Empty if no test was done on this order.                                                                                | P                                                                               |
| 14      | TECH_ID      | Text      | 4       | R       |                     |              | ID of the technician who closed, cancelled or reopened the order. Names are not sent.                                                                   | B203                                                                            |
| 15      | NEXT_PM_DATE | Date      | 10      | C       | YYYY-MM-DD          |              | New PM due date set by this order. Filled only on a closed PM order with PM_RESULT P or A.                                                              | 2027-01-31                                                                      |
| 16      | NOTES        | Text      | 120     | O       |                     |              | Technician notes. Pipes and line breaks are replaced with a space, then the text is cut to 120 characters, so long notes end mid-word.                  | Annual PM. Flow accuracy 0.8% at 125 mL/hr. Battery runtime ok. New PM sticker. |

##### 4.4 CTL, control file

The whole file for 2026-01-13:

FILE_NAME\|BUS_DATE\|REC_COUNT\|HASH_TOTAL\|CREATE_TS

WCE_GRH_EQM_20260113.txt\|2026-01-13\|175\|974056\|2026-01-14 03:15:06

WCE_GRH_MOV_20260113.txt\|2026-01-13\|20\|6368348\|2026-01-14 03:15:07

WCE_GRH_WOR_20260113.txt\|2026-01-13\|17\|989414\|2026-01-14 03:15:09

| **Pos** | **Field**  | **Type**  | **Max** | **Use** | **Format**          | **Code set** | **Description**                                                                  | **Example**              |
|---------|------------|-----------|---------|---------|---------------------|--------------|----------------------------------------------------------------------------------|--------------------------|
| 1       | FILE_NAME  | Text      | 40      | R       | As section 3        |              | Name of the data file. CTL does not list itself.                                 | WCE_GRH_EQM_20260113.txt |
| 2       | BUS_DATE   | Date      | 10      | R       | YYYY-MM-DD          |              | Business date.                                                                   | 2026-01-13               |
| 3       | REC_COUNT  | Integer   | 8       | R       | Whole number        |              | Rows in the data file, header not counted.                                       | 175                      |
| 4       | HASH_TOTAL | Integer   | 15      | R       | Whole number        |              | Sum described in section 7.1. Can exceed 32 bits.                                | 974056                   |
| 5       | CREATE_TS  | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | When the data file was written. For EQM this is the time the snapshot was taken. | 2026-01-14 03:15:06      |

#### 5. Code tables

These are all the codes that can arrive in the files. One retired code, FAIL_CODE NFF, can still arrive and is marked. A code that is not listed here is new or wrong: handle it as section 7.3 says and tell the WCE feeds desk. Import values are in section 8.

###### 5.1 DEVCAT: EQM.DEVICE_CAT

| **Code** | **Meaning**                                   |
|----------|-----------------------------------------------|
| **INF**  | Large-volume infusion pump                    |
| **SYR**  | Syringe pump                                  |
| **PCA**  | Patient-controlled analgesia pump             |
| **ENT**  | Enteral feeding pump                          |
| **VNT**  | Transport / portable ventilator               |
| **BIP**  | Bilevel / CPAP unit                           |
| **SCD**  | Sequential compression device                 |
| **BLS**  | Bladder scanner                               |
| **WND**  | Negative pressure wound therapy unit          |
| **BAR**  | Bariatric bed                                 |
| **MAT**  | Pressure redistribution mattress, non-powered |
| **MON**  | Vital signs monitor, portable                 |
| **WRM**  | Forced-air patient warmer                     |

###### 5.2 OWNER: EQM.OWNERSHIP

| **Code** | **Meaning**                                                                            |
|----------|----------------------------------------------------------------------------------------|
| **R**    | WCE-owned, on rental                                                                   |
| **L**    | WCE-owned, no-charge loaner covering a unit out for repair                             |
| **C**    | Client-owned, maintained and tracked by WCE under service contract. The client is GRH. |

###### 5.3 ASTAT: EQM.STATUS

| **Code** | **Meaning**                                                                                            |
|----------|--------------------------------------------------------------------------------------------------------|
| **DP**   | Deployed on a patient care unit                                                                        |
| **SB**   | Standby, clean and ready in a client equipment room                                                    |
| **PM**   | Tagged out for scheduled PM                                                                            |
| **RP**   | Tagged out or at the WCE depot for repair, still assigned to GRH                                       |
| **IT**   | Loaded for delivery, not yet dropped at GRH. LOC_CODE stays DEPOT until the delivery or swap is posted |
| **QH**   | Quarantine hold: recall, incident or infection control. Not to be used or moved                        |
| **MS**   | Missing. Not found on two consecutive rounds. LOC_CODE is the last known location                      |

Code IU (in use at client) was in version 1.3. It was retired on 2024-08-26 and all current rows were converted to DP or SB, so it cannot arrive in an EQM snapshot.

###### 5.4 RISK: EQM.RISK_CLASS

| **Code** | **Meaning**                                         |
|----------|-----------------------------------------------------|
| **H**    | High: life support or delivers drugs or energy      |
| **M**    | Medium: diagnostic or therapeutic, not life support |
| **L**    | Low                                                 |

###### 5.5 EQM.RECALL_FLAG

| **Code** | **Meaning**                                                     |
|----------|-----------------------------------------------------------------|
| **Y**    | An open manufacturer recall or field action applies to the unit |
| **N**    | None open                                                       |

###### 5.6 MTYPE: MOV.MOVE_TYPE

| **Code** | **Meaning**                                                                        |
|----------|------------------------------------------------------------------------------------|
| **DL**   | Delivery, depot to client                                                          |
| **PU**   | Pickup, client to depot                                                            |
| **TR**   | Transfer between two client locations                                              |
| **SW**   | Swap. Two rows on one ticket, one for each unit: one leaves GRH, the other arrives |
| **CN**   | Reversal of an earlier move. Repeats the FROM_LOC and TO_LOC of the cancelled move |

###### 5.7 MREAS: MOV.REASON

| **Code** | **Meaning**                                                                                     |
|----------|-------------------------------------------------------------------------------------------------|
| **NR**   | New rental order                                                                                |
| **ER**   | End of rental. The unit is released from GRH when the move is posted                            |
| **PL**   | Par level top-up                                                                                |
| **RQ**   | Clinical unit request                                                                           |
| **RD**   | Redistribution on rounds                                                                        |
| **RP**   | Repair. On a PU row the unit stays assigned to GRH. On an SW row the unit going out is released |
| **PM**   | Scheduled PM                                                                                    |
| **KE**   | Keying error. On CN rows only                                                                   |

###### 5.8 WTYPE: WOR.WO_TYPE

| **Code** | **Meaning**                          |
|----------|--------------------------------------|
| **PM**   | Preventive maintenance               |
| **CM**   | Corrective maintenance               |
| **II**   | Incoming inspection before first use |
| **RC**   | Recall or manufacturer field action  |

###### 5.9 WPRI: WOR.PRIORITY

| **Code** | **Meaning**                       |
|----------|-----------------------------------|
| **1**    | Critical. Response within 4 hours |
| **2**    | Next business day                 |
| **3**    | Routine. Within 5 business days   |
| **4**    | Scheduled work                    |

###### 5.10 WSTAT: WOR.WO_STATUS

| **Code** | **Meaning**                               |
|----------|-------------------------------------------|
| **C**    | Closed                                    |
| **X**    | Cancelled                                 |
| **R**    | Reopened after having been sent as closed |

###### 5.11 FAIL: WOR.FAIL_CODE

| **Code** | **Meaning**                                                                                                                                                                                                                |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

… (the rest is in the original file)
