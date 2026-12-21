# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WCE-IS-GRH\_v2.0\_2026-01-14.docx

[Open the file](output/WCE-IS-GRH_v2.0_2026-01-14.docx) · Word document, 78 KB

Interface Specification WCE-IS-GRH, version 2.0  
Wachusett Clinical Equipment, Inc., 41 Millbrook Street, Worcester, MA

**Contents**

[1 Document control 2](#document-control)

[1.1 Revision history 2](#revision-history)

[2 Scope and file summary 2](#scope-and-file-summary)

[3 Transport and schedule 3](#transport-and-schedule)

[3.1 How to know a set is complete 3](#how-to-know-a-set-is-complete)

[4 Record layouts 4](#record-layouts)

[4.1 EQM, equipment 4](#eqm-equipment)

[4.2 MOV, movements 5](#mov-movements)

[4.3 WOR, work orders 6](#wor-work-orders)

[4.4 CTL, control 7](#ctl-control)

[5 Code tables 8](#code-tables)

[5.1 DEVCAT, device category (EQM.DEVICE_CAT) 8](#devcat-device-category-eqm.device_cat)

[5.2 OWNER, ownership (EQM.OWNERSHIP) 8](#owner-ownership-eqm.ownership)

[5.3 ASTAT, unit status (EQM.STATUS) 8](#astat-unit-status-eqm.status)

[5.4 RISK, risk class (EQM.RISK_CLASS) 8](#risk-risk-class-eqm.risk_class)

[5.5 MTYPE, move type (MOV.MOVE_TYPE) 9](#mtype-move-type-mov.move_type)

[5.6 MREAS, move reason (MOV.REASON) 9](#mreas-move-reason-mov.reason)

[5.7 WTYPE, work order type (WOR.WO_TYPE) 9](#wtype-work-order-type-wor.wo_type)

[5.8 WPRI, priority (WOR.PRIORITY) 9](#wpri-priority-wor.priority)

[5.9 WSTAT, order status (WOR.WO_STATUS) 9](#wstat-order-status-wor.wo_status)

[5.10 FAIL, failure code (WOR.FAIL_CODE) 10](#fail-failure-code-wor.fail_code)

[5.11 RESOL, resolution code (WOR.RESOL_CODE) 10](#resol-resolution-code-wor.resol_code)

[5.12 PMRES, PM outcome, and single-letter values 10](#pmres-pm-outcome-and-single-letter-values)

[5.13 Locations (EQM.LOC_CODE, MOV.FROM_LOC, MOV.TO_LOC) 11](#locations-eqm.loc_code-mov.from_loc-mov.to_loc)

[6 Selection and update rules 12](#selection-and-update-rules)

[6.1 Which rows are sent 12](#which-rows-are-sent)

[6.2 Load order 12](#load-order)

[6.3 Movements 12](#movements)

[6.4 Work orders 13](#work-orders)

[6.5 A unit that has left 13](#a-unit-that-has-left)

[6.6 A movement or work order for a unit that is not in that night's EQM 14](#a-movement-or-work-order-for-a-unit-that-is-not-in-that-nights-eqm)

[7 Control totals and load checks 14](#control-totals-and-load-checks)

[7.1 How to recompute the control totals 14](#how-to-recompute-the-control-totals)

[7.2 Checks the loader should run 14](#checks-the-loader-should-run)

[8 Mapping to the GRH import layouts 16](#mapping-to-the-grh-import-layouts)

[8.1 Equipment (A.1), from EQM 16](#equipment-a.1-from-eqm)

[8.2 Location history (A.2), from MOV 17](#location-history-a.2-from-mov)

[8.3 Work order history (A.3), from WOR 18](#work-order-history-a.3-from-wor)

[8.4 Values that depend on more than one field 18](#values-that-depend-on-more-than-one-field)

[8.5 Crosswalks 20](#crosswalks)

[8.6 Dates and times 22](#dates-and-times)

[8.7 WCE fields with no place in the GRH layouts 23](#wce-fields-with-no-place-in-the-grh-layouts)

[9 Traced example 24](#traced-example)

[9.1 Unit WC004417, business date January 13, 2026 24](#unit-wc004417-business-date-january-13-2026)

[9.2 Harder rows from the same night 26](#harder-rows-from-the-same-night)

[9.3 Totals to test the loader against 26](#totals-to-test-the-loader-against)

[10 Changes since the last version issued to us 27](#changes-since-the-last-version-issued-to-us)

[10.1 All files 27](#all-files)

[10.2 EQM 27](#eqm)

[10.3 MOV 27](#mov)

[10.4 WOR 27](#wor)

[10.5 Where the version 1.3 fields are now 28](#where-the-version-1.3-fields-are-now)

[11 Support and resends 28](#support-and-resends)

[11.1 Contacts 28](#contacts)

[11.2 When a night is missed 28](#when-a-night-is-missed)

[11.3 How a resend is named and what is in it 28](#how-a-resend-is-named-and-what-is-in-it)

[11.4 How to load a resend 28](#how-to-load-a-resend)

[12 Open points 29](#open-points)

#### 1 Document control

| **Item**        | **Value**                                                                    |
|-----------------|------------------------------------------------------------------------------|
| Document number | WCE-IS-GRH                                                                   |
| Version         | 2.0                                                                          |
| Date            | 2026-01-14                                                                   |
| Author          | Omar Mensah, Logistics Engineering, Wachusett Clinical Equipment (WCE)       |
| Replaces        | Version 1.3, 2022-09-12, in full. Do not use 1.3 for anything.               |
| Written to      | Greendale Regional Hospital standard HTM-IT-07 Rev C, 2025-11-03             |
| Describes       | Production job GRH_NIGHTLY, job version 31, last modified 2025-12-08         |
| Examples        | Taken from the production set for business date 2026-01-13 (sent 2026-01-14) |

##### 1.1 Revision history

| **Version** | **Date**   | **Change**                                                                                                                                                                                |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 2019-04-15 | First issue. EQM file only.                                                                                                                                                               |
| 1.1         | 2020-02-03 | MOV file added.                                                                                                                                                                           |
| 1.2         | 2021-06-21 | WOR file added. PM_RESULT codes A and N added.                                                                                                                                            |
| 1.3         | 2022-09-12 | LAST_EST_DATE added to EQM. Contacts updated.                                                                                                                                             |
| 2.0         | 2026-01-14 | Complete reissue to HTM-IT-07 Rev C. Brings the document up to the feed as it runs today and adds the mapping to the GRH import layouts. Changes to the feed since 1.3 are in section 10. |

#### 2 Scope and file summary

WCE sends Greendale Regional Hospital (GRH) one set of four files every night from DepotTrak, the WCE equipment tracking and maintenance system. The files cover every unit assigned to GRH: WCE units on rental, WCE loaners, and GRH-owned units that WCE maintains under contract. In the January 13, 2026 set that was 175 units: 159 rental, 1 loaner and 15 GRH-owned.

GRH equipment that WCE does not maintain is not in the feed. The files have no patient fields. WOR.NOTES is free text typed by technicians.

| **File** | **Holds**                                                                             | **Full or incremental**                                            | **Record key**                                       |
|----------|---------------------------------------------------------------------------------------|--------------------------------------------------------------------|------------------------------------------------------|
| EQM      | Equipment. One row for each unit assigned to GRH, as it stands at run time            | Full snapshot, every night                                         | ASSET_TAG                                            |
| MOV      | Movements. One row for each unit moved                                                | Incremental: moves posted on the business date                     | MOVE_ID                                              |
| WOR      | Work orders closed, cancelled or reopened                                             | Incremental: orders whose status last changed on the business date | WO_NO + WO_REV. WO_NO appears at most once in a file |
| CTL      | Control file. One row for each of the three data files, with row count and hash total | Written for each set                                               | FILE_NAME                                            |

**Terms.** A set is the four files for one business date. A unit is one piece of equipment with one WCE asset tag. A field is written FILE.FIELD, for example EQM.STATUS. In the code tables, "client" means GRH.

#### 3 Transport and schedule

| **Item**         | **Value**                                                                                                                                                                           |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Method           | SFTP push by WCE, SSH key authentication, port 22                                                                                                                                   |
| Host and folder  | sftp.greendaleregional.org, /inbound/wce/                                                                                                                                           |
| Run time         | 03:15 every day, weekends and holidays included, America/New_York                                                                                                                   |
| Business date    | The calendar day before the run, 00:00:00 to 23:59:59 local time. The run at 03:15 on January 14 is business date January 13. File names carry the business date, not the run date. |
| File names       | WCE_GRH_EQM_YYYYMMDD.txt, WCE_GRH_MOV_YYYYMMDD.txt, WCE_GRH_WOR_YYYYMMDD.txt, WCE_GRH_CTL_YYYYMMDD.txt. A resend adds \_R1, \_R2 and so on before .txt (section 11).                |
| Send order       | EQM, MOV, WOR, then CTL                                                                                                                                                             |
| Encoding         | UTF-8, no byte order mark                                                                                                                                                           |
| Delimiter        | Pipe ( \| ) between fields. No pipe after the last field.                                                                                                                           |
| Text qualifier   | None. Text is never quoted. Turn quote handling off in the parser: a quote mark in the data is a plain character, and commas are common.                                            |
| Line ends        | CR LF, on the last line too                                                                                                                                                         |
| Header           | First line of every file is the field names, spelled as in section 4. There is no trailer row.                                                                                      |
| Empty values     | Nothing between the two pipes. The word NULL is never sent. Trailing spaces are removed.                                                                                            |
| Dates and times  | YYYY-MM-DD and YYYY-MM-DD HH:MM:SS, 24-hour, Eastern local time. No UTC offset is sent (section 8.6 gives the rule to add one).                                                     |
| Nothing to send  | The file is still sent, with the header row only. Its CTL line shows REC_COUNT 0. Read HASH_TOTAL as 0 whether it arrives as 0 or empty.                                            |
| Upload           | Each file is uploaded as name.txt.tmp and renamed to name.txt when the upload is complete. Ignore anything ending in .tmp.                                                          |
| Delivery failure | WCE makes 3 attempts, 15 minutes apart. If the set is not delivered by 06:00 the WCE feeds desk is alerted by e-mail. The desk works Monday to Friday (section 11).                 |

##### 3.1 How to know a set is complete

1.  Wait for WCE_GRH_CTL_YYYYMMDD.txt without the .tmp ending. It is sent last.

2.  Read it. It must have three rows, one each for EQM, MOV and WOR.

3.  Check that the three files it names are in the folder, then run the file checks in section 7.

CTL does not list itself. If CTL is not there by 06:00, treat the night as missed and follow section 11.

#### 4 Record layouts

**Req** is R = required, always filled; C = conditional, the condition is in the description; O = optional. **Max** is the longest value WCE can send, in characters. **Code set** points to section 5. Load every field typed Text as text, even where it looks like a number: serial numbers, UDI and software versions lose leading or trailing zeros otherwise.

##### 4.1 EQM, equipment

20 fields. Sorted by ASSET_TAG. Examples are from unit WC004417.

| **Pos** | **Field**      | **Type**  | **Max** | **Req** | **Format**          | **Code set** | **Description**                                                                                                 | **Example**                                 |
|---------|----------------|-----------|---------|---------|---------------------|--------------|-----------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| 1       | ASSET_TAG      | Text      | 8       | R       | WC + 6 digits       |              | WCE asset tag, bar-coded on the unit. Never reused. Record key.                                                 | WC004417                                    |
| 2       | SERIAL_NO      | Text      | 30      | R       |                     |              | Manufacturer serial number from the data plate. Unique only within a manufacturer, so never match on it alone.  | 81700603                                    |
| 3       | MODEL_CODE     | Text      | 12      | R       |                     |              | Manufacturer model or catalog number.                                                                           | HV-8100                                     |
| 4       | MFR_NAME       | Text      | 40      | R       |                     |              | Manufacturer name.                                                                                              | Halden Medical                              |
| 5       | MODEL_DESC     | Text      | 50      | R       | Cut at 50           |              | Model description. WCE holds up to 80 characters and cuts to 50, so a long one ends mid-word.                   | Infusion pump, large volume, single channel |
| 6       | DEVICE_CAT     | Text      | 3       | R       | 3 letters           | DEVCAT       | Device category.                                                                                                | INF                                         |
| 7       | UDI_DI         | Text      | 14      | C       | 14 digits           |              | Device identifier part of the UDI (GTIN-14). Leading zeros matter. Empty for models labeled before UDI applied. | 00840312008109                              |
| 8       | SW_VERSION     | Text      | 15      | C       |                     |              | Installed software or firmware version. Empty for devices with no software.                                     | 9.33.2                                      |
| 9       | OWNERSHIP      | Text      | 1       | R       | 1 letter            | OWNER        | Who owns the unit.                                                                                              | R                                           |
| 10      | STATUS         | Text      | 2       | R       | 2 letters           | ASTAT        | Unit status at run time.                                                                                        | DP                                          |
| 11      | LOC_CODE       | Text      | 8       | R       |                     | Location     | Where the unit is at run time: a GRH unit code, or DEPOT.                                                       | M4-ICU                                      |
| 12      | LOC_DATE       | Date      | 10      | R       | YYYY-MM-DD          |              | Date the unit reached LOC_CODE. Moves that were later reversed are ignored.                                     | 2026-01-13                                  |
| 13      | DEPLOY_DATE    | Date      | 10      | R       | YYYY-MM-DD          |              | Date the unit was assigned to GRH, for the present assignment. Can be earlier than the delivery.                | 2025-01-27                                  |
| 14      | PM_INTERVAL_MO | Integer   | 2       | R       | No leading zeros    |              | Scheduled PM interval in months.                                                                                | 12                                          |
| 15      | LAST_PM_DATE   | Date      | 10      | R       | YYYY-MM-DD          |              | Date of last passed PM. Set by the incoming inspection on a new unit. A failed or missed PM does not change it. | 2026-01-13                                  |
| 16      | NEXT_PM_DATE   | Date      | 10      | R       | YYYY-MM-DD          |              | PM due date: the last day of the month in which LAST_PM_DATE + PM_INTERVAL_MO falls.                            | 2027-01-31                                  |
| 17      | LAST_EST_DATE  | Date      | 10      | C       | YYYY-MM-DD          |              | Date of last passed electrical safety test. Empty for non-powered units.                                        | 2026-01-13                                  |
| 18      | RISK_CLASS     | Text      | 1       | R       | 1 letter            | RISK         | Maintenance risk class.                                                                                         | H                                           |
| 19      | RECALL_FLAG    | Text      | 1       | R       | Y or N              | 5.12         | Y if an open manufacturer recall or field action applies to the unit, else N.                                   | N                                           |
| 20      | LAST_UPD_TS    | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | Last change of any kind to the unit record.                                                                     | 2026-01-13 10:55:17                         |

Header line:

ASSET_TAG\|SERIAL_NO\|MODEL_CODE\|MFR_NAME\|MODEL_DESC\|DEVICE_CAT\|UDI_DI\|SW_VERSION\|OWNERSHIP\|STATUS\|LOC_CODE\|LOC_DATE\|DEPLOY_DATE\|PM_INTERVAL_MO\|LAST_PM_DATE\|NEXT_PM_DATE\|LAST_EST_DATE\|RISK_CLASS\|RECALL_FLAG\|LAST_UPD_TS

Rows as sent. The second has no software and no UDI:

WC004417\|81700603\|HV-8100\|Halden Medical\|Infusion pump, large volume, single channel\|INF\|00840312008109\|9.33.2\|R\|DP\|M4-ICU\|2026-01-13\|2025-01-27\|12\|2026-01-13\|2027-01-31\|2026-01-13\|H\|N\|2026-01-13 10:55:17

WC007012\|RD77448\|SB-RD6\|Stonebridge Bed Co.\|Mattress, pressure redistribution, 36 x 80 in\|MAT\|\|\|R\|DP\|N5-NEUR\|2025-12-16\|2025-09-11\|12\|2026-01-13\|2027-01-31\|\|L\|N\|2026-01-13 11:15:54

Long lines wrap on these pages. In the file each row is one line.

##### 4.2 MOV, movements

12 fields. Sorted by MOVE_ID. Examples are from move 318414, except REV_MOVE_ID (from move 318417) and SWAP_ASSET (from move 318412).

| **Pos** | **Field**   | **Type**  | **Max** | **Req** | **Format**          | **Code set** | **Description**                                                                                                                    | **Example**         |
|---------|-------------|-----------|---------|---------|---------------------|--------------|------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| 1       | MOVE_ID     | Integer   | 10      | R       | No leading zeros    |              | Move number. Record key. Goes up in the order moves are posted. Gaps are normal: numbers are shared with moves that are not yours. | 318414              |
| 2       | MOVE_TYPE   | Text      | 2       | R       | 2 letters           | MTYPE        | Type of move.                                                                                                                      | TR                  |
| 3       | ASSET_TAG   | Text      | 8       | R       | WC + 6 digits       |              | Unit moved.                                                                                                                        | WC004417            |
| 4       | FROM_LOC    | Text      | 8       | R       |                     | Location     | Location the unit left. On a CN row, the same value as on the move being cancelled.                                                | M1-EQRM             |
| 5       | TO_LOC      | Text      | 8       | R       |                     | Location     | Location the unit went to. On a CN row, the same value as on the move being cancelled.                                             | M4-ICU              |
| 6       | MOVE_TS     | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | When the unit physically moved: handheld scan, or time keyed from a paper ticket.                                                  | 2026-01-13 10:55:03 |
| 7       | POSTED_TS   | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | When the move was posted to DepotTrak. Later than MOVE_TS, by days when a ticket is keyed late. Always falls on the business date. | 2026-01-13 10:55:17 |
| 8       | TICKET_NO   | Text      | 12      | R       |                     |              | Delivery ticket. One ticket can cover several units.                                                                               | T26-00176           |
| 9       | REASON      | Text      | 2       | R       | 2 letters           | MREAS        | Reason for the move.                                                                                                               | RQ                  |
| 10      | TECH_ID     | Text      | 4       | R       |                     |              | Driver or technician who made the move.                                                                                            | D112                |
| 11      | REV_MOVE_ID | Integer   | 10      | C       | No leading zeros    |              | Filled only when MOVE_TYPE is CN: the MOVE_ID being cancelled. Empty on all other rows.                                            | 318416              |
| 12      | SWAP_ASSET  | Text      | 8       | C       | WC + 6 digits       |              | Filled only when MOVE_TYPE is SW: the tag of the other unit in the swap. Empty on all other rows.                                  | WC002868            |

Header line:

MOVE_ID\|MOVE_TYPE\|ASSET_TAG\|FROM_LOC\|TO_LOC\|MOVE_TS\|POSTED_TS\|TICKET_NO\|REASON\|TECH_ID\|REV_MOVE_ID\|SWAP_ASSET

Rows as sent. An ordinary transfer, a reversal and one side of a swap:

318414\|TR\|WC004417\|M1-EQRM\|M4-ICU\|2026-01-13 10:55:03\|2026-01-13 10:55:17\|T26-00176\|RQ\|D112\|\|

318417\|CN\|WC004959\|M1-EQRM\|M5-MS\|2026-01-13 11:02:24\|2026-01-13 11:09:10\|T26-00177\|KE\|D112\|318416\|

318412\|SW\|WC008036\|DEPOT\|M2-OR\|2026-01-13 09:04:45\|2026-01-13 09:04:54\|T26-00173\|RP\|D108\|\|WC002868

##### 4.3 WOR, work orders

16 fields. Sorted by WO_NO, then WO_REV. Examples are from order W0058211, except FAIL_CODE (from order W0058334).

| **Pos** | **Field**    | **Type**  | **Max** | **Req** | **Format**          | **Code set** | **Description**                                                                                                                        | **Example**                                                                     |
|---------|--------------|-----------|---------|---------|---------------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| 1       | WO_NO        | Text      | 8       | R       | W + 7 digits        |              | Work order number.                                                                                                                     | W0058211                                                                        |
| 2       | WO_REV       | Integer   | 2       | R       | No leading zeros    |              | 0 when the order is first closed or cancelled. Goes up by 1 at each later status change. Numbers can be skipped (section 6.4).         | 0                                                                               |
| 3       | ASSET_TAG    | Text      | 8       | R       | WC + 6 digits       |              | Unit worked on.                                                                                                                        | WC004417                                                                        |
| 4       | WO_TYPE      | Text      | 2       | R       | 2 letters           | WTYPE        | Type of work.                                                                                                                          | PM                                                                              |
| 5       | PRIORITY     | Text      | 1       | R       | 1 digit             | WPRI         | Priority.                                                                                                                              | 4                                                                               |
| 6       | OPEN_TS      | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | When the order was first opened. A reopen does not change it.                                                                          | 2026-01-05 06:00:00                                                             |
| 7       | CLOSE_TS     | Date-time | 19      | C       | YYYY-MM-DD HH:MM:SS |              | When the order was closed or cancelled. Filled when WO_STATUS is C or X. Empty when it is R.                                           | 2026-01-13 09:41:18                                                             |
| 8       | WO_STATUS    | Text      | 1       | R       | 1 letter            | WSTAT        | Order status.                                                                                                                          | C                                                                               |
| 9       | FAIL_CODE    | Text      | 3       | C       | 3 letters           | FAIL         | Failure found. Filled on a closed CM order. Can be empty on a cancelled one. Keeps its value on a reopen. Empty for other order types. | BAT                                                                             |
| 10      | RESOL_CODE   | Text      | 3       | R       | 3 letters           | RESOL        | What was done. On a reopened order this is the value from the earlier closing.                                                         | PMC                                                                             |
| 11      | LABOR_MIN    | Integer   | 5       | R       | No leading zeros    |              | Labor on the order to date, in minutes, all revisions together. Not the increase since the last send.                                  | 35                                                                              |
| 12      | PM_RESULT    | Text      | 1       | C       | 1 letter            | PMRES        | PM outcome. Filled on a closed PM order. Can be empty on a cancelled one. Keeps its value on a reopen. Empty for other order types.    | P                                                                               |
| 13      | EST_RESULT   | Text      | 1       | C       | P or F              | 5.12         | Electrical safety test outcome. Empty if no test was done on this order.                                                               | P                                                                               |
| 14      | TECH_ID      | Text      | 4       | R       |                     |              | Technician who closed, cancelled or reopened the order.                                                                                | B203                                                                            |
| 15      | NEXT_PM_DATE | Date      | 10      | C       | YYYY-MM-DD          |              | PM due date set by this order. Filled only on a closed PM order with PM_RESULT P or A.                                                 | 2027-01-31                                                                      |
| 16      | NOTES        | Text      | 120     | O       | Cut at 120          |              | Technician notes. Pipes and line breaks are replaced by a space, then the text is cut at 120, so a long note ends mid-word.            | Annual PM. Flow accuracy 0.8% at 125 mL/hr. Battery runtime ok. New PM sticker. |

Header line:

WO_NO\|WO_REV\|ASSET_TAG\|WO_TYPE\|PRIORITY\|OPEN_TS\|CLOSE_TS\|WO_STATUS\|FAIL_CODE\|RESOL_CODE\|LABOR_MIN\|PM_RESULT\|EST_RESULT\|TECH_ID\|NEXT_PM_DATE\|NOTES

Rows as sent. A completed PM, and a repair closed for the second time:

W0058211\|0\|WC004417\|PM\|4\|2026-01-05 06:00:00\|2026-01-13 09:41:18\|C\|\|PMC\|35\|P\|P\|B203\|2027-01-31\|Annual PM. Flow accuracy 0.8% at 125 mL/hr. Battery runtime ok. New PM sticker.

W0058296\|2\|WC003494\|CM\|2\|2026-01-06 09:14:04\|2026-01-13 13:26:51\|C\|OCC\|RPL\|130\|\|P\|B204\|\|Came back with same occlusion alarm. Force sensor replaced and calibrated. 3 occlusion tests pass at 20, 35 and 60 mL.

##### 4.4 CTL, control

5 fields. Three rows, in the order EQM, MOV, WOR. Examples are from the EQM row.

| **Pos** | **Field**  | **Type**  | **Max** | **Req** | **Format**          | **Code set** | **Description**                                   | **Example**              |
|---------|------------|-----------|---------|---------|---------------------|--------------|---------------------------------------------------|--------------------------|
| 1       | FILE_NAME  | Text      | 40      | R       |                     |              | Name of the data file. On a resend, the \_R name. | WCE_GRH_EQM_20260113.txt |
| 2       | BUS_DATE   | Date      | 10      | R       | YYYY-MM-DD          |              | Business date of the set.                         | 2026-01-13               |
| 3       | REC_COUNT  | Integer   | 8       | R       | No leading zeros    |              | Data rows in the file. The header is not counted. | 175                      |
| 4       | HASH_TOTAL | Integer   | 15      | R       | No leading zeros    |              | Sum of the key digits (section 7.1).              | 974056                   |
| 5       | CREATE_TS  | Date-time | 19      | R       | YYYY-MM-DD HH:MM:SS |              | When the data file was written.                   | 2026-01-14 03:15:06      |

The whole file for January 13, 2026:

FILE_NAME\|BUS_DATE\|REC_COUNT\|HASH_TOTAL\|CREATE_TS

WCE_GRH_EQM_20260113.txt\|2026-01-13\|175\|974056\|2026-01-14 03:15:06

WCE_GRH_MOV_20260113.txt\|2026-01-13\|20\|6368348\|2026-01-14 03:15:07

WCE_GRH_WOR_20260113.txt\|2026-01-13\|17\|989414\|2026-01-14 03:15:09

#### 5 Code tables

These are all the codes the feed can carry. Two are retired, and they behave differently: **NFF can still arrive, IU cannot.** GRH loads the FAIL and RESOL tables alongside the work orders, so load NFF with them.

##### 5.1 DEVCAT, device category (EQM.DEVICE_CAT)

| **Code** | **Meaning**                                   | **Status** |
|----------|-----------------------------------------------|------------|
| INF      | Large-volume infusion pump                    | Active     |
| SYR      | Syringe pump                                  | Active     |
| PCA      | Patient-controlled analgesia pump             | Active     |
| ENT      | Enteral feeding pump                          | Active     |
| VNT      | Transport / portable ventilator               | Active     |
| BIP      | Bilevel / CPAP unit                           | Active     |
| SCD      | Sequential compression device                 | Active     |
| BLS      | Bladder scanner                               | Active     |
| WND      | Negative pressure wound therapy unit          | Active     |
| BAR      | Bariatric bed                                 | Active     |
| MAT      | Pressure redistribution mattress, non-powered | Active     |
| MON      | Vital signs monitor, portable                 | Active     |
| WRM      | Forced-air patient warmer                     | Active     |

##### 5.2 OWNER, ownership (EQM.OWNERSHIP)

| **Code** | **Meaning**                                                        | **Status** |
|----------|--------------------------------------------------------------------|------------|
| R        | WCE-owned, on rental                                               | Active     |
| L        | WCE-owned, no-charge loaner covering a unit out for repair         | Active     |
| C        | Client-owned, maintained and tracked by WCE under service contract | Active     |

##### 5.3 ASTAT, unit status (EQM.STATUS)

| **Code** | **Meaning**                                                                                            | **Status**                                                               |
|----------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| DP       | Deployed on a patient care unit                                                                        | Active                                                                   |
| SB       | Standby, clean and ready in a client equipment room                                                    | Active                                                                   |
| PM       | Tagged out for scheduled PM                                                                            | Active                                                                   |
| RP       | Tagged out or at depot for repair, still assigned to the client                                        | Active                                                                   |
| IT       | Loaded for delivery, not yet dropped at the client. LOC_CODE stays DEPOT until the DL or SW move posts | Active                                                                   |
| QH       | Quarantine hold: recall, incident or infection control. Not to be used or moved                        | Active                                                                   |
| MS       | Missing. Not found on two consecutive rounds                                                           | Active                                                                   |
| IU       | In use at client                                                                                       | Retired 2024-08-26. Cannot arrive: every unit was converted to DP or SB. |

##### 5.4 RISK, risk class (EQM.RISK_CLASS)

| **Code** | **Meaning**                                         | **Status** |
|----------|-----------------------------------------------------|------------|
| H        | High: life support or delivers drugs or energy      | Active     |
| M        | Medium: diagnostic or therapeutic, not life support | Active     |
| L        | Low                                                 | Active     |

##### 5.5 MTYPE, move type (MOV.MOVE_TYPE)

| **Code** | **Meaning**                                                                               | **Status** |
|----------|-------------------------------------------------------------------------------------------|------------|
| DL       | Delivery, depot to client                                                                 | Active     |
| PU       | Pickup, client to depot                                                                   | Active     |
| TR       | Transfer between two client locations                                                     | Active     |
| SW       | Swap. Two rows on one ticket, one for each unit: one leaves the client, the other arrives | Active     |
| CN       | Reversal of an earlier move. Repeats the FROM and TO of the cancelled move                | Active     |

##### 5.6 MREAS, move reason (MOV.REASON)

| **Code** | **Meaning**                                                                               | **Status** |
|----------|-------------------------------------------------------------------------------------------|------------|
| NR       | New rental order                                                                          | Active     |
| ER       | End of rental. Unit is released from the client when posted                               | Active     |
| PL       | Par level top-up                                                                          | Active     |
| RQ       | Clinical unit request                                                                     | Active     |
| RD       | Redistribution on rounds                                                                  | Active     |
| RP       | Repair. On PU the unit stays assigned to the client; on SW the unit going out is released | Active     |
| PM       | Scheduled PM                                                                              | Active     |
| KE       | Keying error (CN only)                                                                    | Active     |

##### 5.7 WTYPE, work order type (WOR.WO_TYPE)

| **Code** | **Meaning**                          | **Status** |
|----------|--------------------------------------|------------|
| PM       | Preventive maintenance               | Active     |
| CM       | Corrective maintenance               | Active     |
| II       | Incoming inspection before first use | Active     |
| RC       | Recall or manufacturer field action  | Active     |

##### 5.8 WPRI, priority (WOR.PRIORITY)

| **Code** | **Meaning**                       | **Status** |
|----------|-----------------------------------|------------|
| 1        | Critical. Response within 4 hours | Active     |
| 2        | Next business day                 | Active     |
| 3        | Routine. Within 5 business days   | Active     |
| 4        | Scheduled work                    | Active     |

##### 5.9 WSTAT, order status (WOR.WO_STATUS)

| **Code** | **Meaning**                               | **Status** |
|----------|-------------------------------------------|------------|
| C        | Closed                                    | Active     |
| X        | Cancelled                                 | Active     |
| R        | Reopened after having been sent as closed | Active     |

##### 5.10 FAIL, failure code (WOR.FAIL_CODE)

| **Code** | **Meaning**                                         | **Status**                                             |
|----------|-----------------------------------------------------|--------------------------------------------------------|
| ALM      | Alarm fault                                         | Active                                                 |

… (the rest is in the original file)
