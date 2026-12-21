# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DepotTrak\_Data\_Dictionary\_2026-01.xlsx

[Open the file](inputs/DepotTrak_Data_Dictionary_2026-01.xlsx) · Excel workbook, 17 KB

**Sheet: Tables**

| Table | Holds | Primary key | Notes |
|---|---|---|---|
| ASSET | One row per unit, current state only | ASSET\_TAG | CLIENT\_CODE is emptied when the unit is released: PU with reason ER, or the outgoing side of SW. No history is kept here. |
| MODEL | One row per manufacturer model | MODEL\_CODE |   |
| LOCATION | Depot and client locations | LOC\_CODE, CLIENT\_CODE | Client unit codes are issued by the client. |
| MOVEMENT | One row per unit per move | MOVE\_ID | Rows are never edited or deleted once posted. An error is corrected by a CN row, then a new move if one is needed. ASSET goes back to the earlier location on a CN. |
| WORK\_ORDER | One row per work order | WO\_NO | Current state only. SEND\_REV and STATUS\_TS change together. |
| CODE\_VALUE | Code sets | CODE\_SET, CODE | Retired codes stay on old rows. |

**Sheet: Columns**

| Table | Column | Type | Nullable | Key | Description |
|---|---|---|---|---|---|
| ASSET | ASSET\_TAG | CHAR(8) | N | PK | WCE asset tag, bar-coded on the unit. WC + 6 digits. Never reused. |
| ASSET | SERIAL\_NO | VARCHAR(30) | N |   | Manufacturer serial number as printed on the data plate. Unique only within manufacturer. |
| ASSET | MODEL\_CODE | VARCHAR(12) | N |   | Manufacturer model or catalog number. FK to MODEL. |
| ASSET | SW\_VERSION | VARCHAR(15) | Y |   | Installed software or firmware version. Empty for devices with no software. |
| ASSET | OWNERSHIP | CHAR(1) | N |   | Who owns the unit. Code set OWNER. |
| ASSET | STATUS | CHAR(2) | N |   | Current unit status. Code set ASTAT. |
| ASSET | CUR\_LOC | VARCHAR(8) | N |   | Where the unit is now. FK to LOCATION. Client unit codes are the client's own. |
| ASSET | CUR\_LOC\_TS | DATETIME | N |   | When the unit reached CUR\_LOC (MOVE\_TS of its last move, ignoring moves later reversed). |
| ASSET | ASSIGN\_DATE | DATE | N |   | Date the unit was assigned to its present client. |
| ASSET | LAST\_PM\_DATE | DATE | N |   | Date of last passed PM. Set by incoming inspection for a new unit. |
| ASSET | NEXT\_PM\_DATE | DATE | N |   | PM due date. Last day of the month in which LAST\_PM\_DATE + PM\_INTERVAL\_MO falls. |
| ASSET | LAST\_EST\_DATE | DATE | Y |   | Date of last passed electrical safety test. Empty for non-powered units. |
| ASSET | RECALL\_FLAG | CHAR(1) | N |   | Y if an open manufacturer recall or field action applies to the unit, else N. |
| ASSET | UPD\_TS | DATETIME | N |   | Last change to the asset row from any screen or handheld. |
| ASSET | CLIENT\_CODE | CHAR(3) | Y |   | Client the unit is assigned to now. Empty when at depot and unassigned. |
| ASSET | PURCHASE\_COST | DECIMAL(10,2) | Y |   | WCE purchase cost. Internal. Not released to clients. |
| ASSET | CLEAN\_TS | DATETIME | Y |   | Last depot cleaning and disinfection. |
| MODEL | MODEL\_CODE | VARCHAR(12) | N | PK | Manufacturer model or catalog number. |
| MODEL | MFR | VARCHAR(40) | N |   | Manufacturer name. |
| MODEL | DESCR | VARCHAR(80) | N |   | Model description used on delivery tickets. |
| MODEL | CATEGORY | CHAR(3) | N |   | Device category. Code set DEVCAT. |
| MODEL | UDI\_DI | CHAR(14) | Y |   | Device identifier portion of the UDI (GTIN-14). Leading zeros matter. Empty for models labeled before UDI applied. |
| MODEL | PM\_INTERVAL\_MO | SMALLINT | N |   | Scheduled PM interval in months. |
| MODEL | RISK\_CLASS | CHAR(1) | N |   | Maintenance risk class. Code set RISK. |
| LOCATION | LOC\_CODE | VARCHAR(8) | N | PK | DEPOT, or the client's unit code. |
| LOCATION | CLIENT\_CODE | CHAR(3) | N | PK | WCE for the depot. |
| LOCATION | DESCR | VARCHAR(60) | N |   | Location name. |
| MOVEMENT | MOVE\_ID | INTEGER | N | PK | System-assigned move number. Ascending in posting order. |
| MOVEMENT | MOVE\_TYPE | CHAR(2) | N |   | Type of move. Code set MTYPE. |
| MOVEMENT | ASSET\_TAG | CHAR(8) | N |   | Unit moved. FK to ASSET. |
| MOVEMENT | FROM\_LOC | VARCHAR(8) | N |   | Location the unit left. FK to LOCATION. |
| MOVEMENT | TO\_LOC | VARCHAR(8) | N |   | Location the unit went to. FK to LOCATION. |
| MOVEMENT | MOVE\_TS | DATETIME | N |   | When the unit physically moved (handheld scan, or time keyed from a paper ticket). |
| MOVEMENT | POSTED\_TS | DATETIME | N |   | When the move was posted to DepotTrak. Later than MOVE\_TS, by days when a ticket is keyed late. |
| MOVEMENT | TICKET\_NO | VARCHAR(12) | N |   | Delivery ticket covering the move. One ticket can cover several units. |
| MOVEMENT | REASON | CHAR(2) | N |   | Reason for the move. Code set MREAS. |
| MOVEMENT | TECH\_ID | CHAR(4) | N |   | Driver or technician who made the move. |
| MOVEMENT | REV\_MOVE\_ID | INTEGER | Y |   | On a CN row, the MOVE\_ID being cancelled. Empty on all other rows. |
| MOVEMENT | SWAP\_ASSET | CHAR(8) | Y |   | On an SW row, the tag of the other unit in the swap. Empty on all other rows. |
| MOVEMENT | CLIENT\_CODE | CHAR(3) | N |   | Client the move belongs to. |
| WORK\_ORDER | WO\_NO | CHAR(8) | N | PK | Work order number. W + 7 digits. |
| WORK\_ORDER | SEND\_REV | SMALLINT | N |   | 0 the first time the order is closed or cancelled. Goes up by 1 at each later status change (reopened, closed again). |
| WORK\_ORDER | ASSET\_TAG | CHAR(8) | N |   | Unit worked on. FK to ASSET. |
| WORK\_ORDER | WO\_TYPE | CHAR(2) | N |   | Type of work. Code set WTYPE. |
| WORK\_ORDER | PRIORITY | CHAR(1) | N |   | Priority. Code set WPRI. |
| WORK\_ORDER | OPEN\_TS | DATETIME | N |   | When the order was first opened. Not changed by a reopen. |
| WORK\_ORDER | CLOSE\_TS | DATETIME | Y |   | When the order was closed or cancelled. Cleared when the order is reopened. |
| WORK\_ORDER | WO\_STATUS | CHAR(1) | N |   | Order status. Code set WSTAT. |
| WORK\_ORDER | FAIL\_CODE | CHAR(3) | Y |   | Failure found. Required to close a CM order; empty for other types. Keeps its value on a reopen. Code set FAIL. |
| WORK\_ORDER | RESOL\_CODE | CHAR(3) | N |   | What was done. Required to close or cancel. Keeps its value on a reopen. Code set RESOL. |
| WORK\_ORDER | LABOR\_MIN | INTEGER | N |   | Total labor minutes on the order to date, all revisions. Not the increment since the last send. |
| WORK\_ORDER | PM\_RESULT | CHAR(1) | Y |   | PM outcome. Required to close a PM order; empty for other types. Keeps its value on a reopen. Code set PMRES. |
| WORK\_ORDER | EST\_RESULT | CHAR(1) | Y |   | Electrical safety test outcome, P or F. Empty if no test was done on this order. |
| WORK\_ORDER | TECH\_ID | CHAR(4) | N |   | Technician who closed, cancelled or reopened the order. |
| WORK\_ORDER | NEXT\_PM\_DATE | DATE | Y |   | New PM due date set by this order. Filled only on a closed PM order with result P or A. |
| WORK\_ORDER | NOTES | VARCHAR(500) | Y |   | Technician notes. |
| WORK\_ORDER | CLIENT\_AT\_OPEN | CHAR(3) | Y |   | Client the unit was assigned to when the order was opened. Does not change if the unit leaves. |
| WORK\_ORDER | STATUS\_TS | DATETIME | N |   | Time of the last status change. Set at each close, cancel and reopen. |
| WORK\_ORDER | BILL\_HOLD | CHAR(1) | Y |   | Internal billing flag. |

**Sheet: CodeValues**

| Code set | Code | Meaning | Active | Retired on | Change ref |
|---|---|---|---|---|---|
| DEVCAT | INF | Large-volume infusion pump | Y |   |   |
| DEVCAT | SYR | Syringe pump | Y |   |   |
| DEVCAT | PCA | Patient-controlled analgesia pump | Y |   |   |
| DEVCAT | ENT | Enteral feeding pump | Y |   |   |
| DEVCAT | VNT | Transport / portable ventilator | Y |   |   |
| DEVCAT | BIP | Bilevel / CPAP unit | Y |   |   |
| DEVCAT | SCD | Sequential compression device | Y |   |   |
| DEVCAT | BLS | Bladder scanner | Y |   |   |
| DEVCAT | WND | Negative pressure wound therapy unit | Y |   |   |
| DEVCAT | BAR | Bariatric bed | Y |   |   |
| DEVCAT | MAT | Pressure redistribution mattress, non-powered | Y |   |   |
| DEVCAT | MON | Vital signs monitor, portable | Y |   |   |
| DEVCAT | WRM | Forced-air patient warmer | Y |   |   |
| OWNER | R | WCE-owned, on rental | Y |   |   |
| OWNER | L | WCE-owned, no-charge loaner covering a unit out for repair | Y |   |   |
| OWNER | C | Client-owned, maintained and tracked by WCE under service contract | Y |   |   |
| ASTAT | DP | Deployed on a patient care unit | Y |   |   |
| ASTAT | SB | Standby, clean and ready in a client equipment room | Y |   |   |
| ASTAT | PM | Tagged out for scheduled PM | Y |   |   |
| ASTAT | RP | Tagged out or at depot for repair, still assigned to the client | Y |   |   |
| ASTAT | IT | Loaded for delivery, not yet dropped at the client. LOC stays DEPOT until the DL or SW move posts | Y |   |   |
| ASTAT | QH | Quarantine hold: recall, incident or infection control. Not to be used or moved | Y |   |   |
| ASTAT | MS | Missing. Not found on two consecutive rounds | Y |   |   |
| ASTAT | IU | In use at client | N | 2024-08-26 | CR-0219 |
| MTYPE | DL | Delivery, depot to client | Y |   |   |
| MTYPE | PU | Pickup, client to depot | Y |   |   |
| MTYPE | TR | Transfer between two client locations | Y |   |   |
| MTYPE | SW | Swap. Two rows on one ticket, one for each unit: one leaves the client, the other arrives | Y |   |   |
| MTYPE | CN | Reversal of an earlier move. Repeats the FROM and TO of the cancelled move | Y |   |   |
| MREAS | NR | New rental order | Y |   |   |
| MREAS | ER | End of rental. Unit is released from the client when posted | Y |   |   |
| MREAS | PL | Par level top-up | Y |   |   |
| MREAS | RQ | Clinical unit request | Y |   |   |
| MREAS | RD | Redistribution on rounds | Y |   |   |
| MREAS | RP | Repair. On PU the unit stays assigned to the client; on SW the unit going out is released | Y |   |   |
| MREAS | PM | Scheduled PM | Y |   |   |
| MREAS | KE | Keying error (CN only) | Y |   |   |
| WTYPE | PM | Preventive maintenance | Y |   |   |
| WTYPE | CM | Corrective maintenance | Y |   |   |
| WTYPE | II | Incoming inspection before first use | Y |   |   |
| WTYPE | RC | Recall or manufacturer field action | Y |   |   |
| WPRI | 1 | Critical. Response within 4 hours | Y |   |   |
| WPRI | 2 | Next business day | Y |   |   |
| WPRI | 3 | Routine. Within 5 business days | Y |   |   |
| WPRI | 4 | Scheduled work | Y |   |   |
| WSTAT | C | Closed | Y |   |   |
| WSTAT | X | Cancelled | Y |   |   |
| WSTAT | R | Reopened after having been sent as closed | Y |   |   |
| FAIL | ALM | Alarm fault | Y |   |   |
| FAIL | BAT | Battery will not hold charge | Y |   |   |
| FAIL | CAL | Out of calibration | Y |   |   |
| FAIL | DOR | Door or latch | Y |   |   |
| FAIL | DSP | Display or keypad | Y |   |   |
| FAIL | FLD | Fluid ingress | Y |   |   |
| FAIL | HSE | Hose, sleeve or tubing connector | Y |   |   |
| FAIL | MEC | Case, pole clamp, caster or other mechanical damage | Y |   |   |
| FAIL | NET | Wireless or data connection | Y |   |   |
| FAIL | NPF | No problem found | Y |   |   |
| FAIL | OCC | Occlusion or pressure sensor | Y |   |   |

… (21 more rows in the original file)

**Sheet: Locations**

| LOC\_CODE | Description | Client |
|---|---|---|
| DEPOT | WCE depot, 41 Millbrook St, Worcester | WCE |
| M1-EQRM | Main 1, central equipment room | GRH |
| M1-ED | Main 1, Emergency | GRH |
| M2-OR | Main 2, operating rooms | GRH |
| M2-PACU | Main 2, recovery | GRH |
| M3-MS | Main 3, medical-surgical | GRH |
| M3-TELE | Main 3, telemetry | GRH |
| M4-ICU | Main 4, intensive care | GRH |
| M4-SDU | Main 4, step-down | GRH |
| M5-MS | Main 5, medical-surgical | GRH |
| M5-ONC | Main 5, oncology | GRH |
| E1-ENDO | East 1, endoscopy | GRH |
| E1-DIAL | East 1, dialysis | GRH |
| E2-LD | East 2, labor and delivery | GRH |
| E2-PP | East 2, postpartum | GRH |
| N1-EQRM | North 1, satellite equipment room | GRH |
| N2-ORTHO | North 2, orthopedics | GRH |
| N3-MS | North 3, medical-surgical | GRH |
| N4-CVICU | North 4, cardiovascular ICU | GRH |
| N5-NEUR | North 5, neurology | GRH |

**Sheet: ChangeLog**

| Change ref | In production | Client | What changed | By |
|---|---|---|---|---|
| CR-0138 | 2022-11-07 | All | Handheld firmware 4.2 rolled out. No effect on exports. | R. Nichols |
| CR-0147 | 2023-02-13 | GRH | All GRH files: comma with quoted text changed to pipe, no quoting. Extension .csv changed to .txt. Commas in model descriptions were splitting rows. | R. Nichols |
| CR-0152 | 2023-04-03 | SBN | New weekly rental billing export for Stonybrook Nursing. Other client only. | R. Nichols |
| CR-0161 | 2023-06-05 | GRH | All GRH files: dates from MM/DD/YYYY to YYYY-MM-DD, times to YYYY-MM-DD HH:MM:SS. Still Eastern local time. | R. Nichols |
| CR-0170 | 2023-08-14 | GRH | Client code added to file names: WCE\_EQM\_ became WCE\_GRH\_EQM\_, same for MOV and WOR. | R. Nichols |
| CR-0188 | 2023-11-20 | GRH | EQM: UDI\_DI and SW\_VERSION added after DEVICE\_CAT. Requested by T. Simmons. | R. Nichols |
| CR-0203 | 2024-04-08 | All | Control file CTL added, sent last, one line per data file. | R. Nichols |
| CR-0211 | 2024-06-17 | All | MOV selection changed from MOVE\_TS to POSTED\_TS. Late-keyed tickets were never being sent. | I. Lindqvist |
| CR-0219 | 2024-08-26 | All | Asset status IU split into DP and SB. All current rows converted. IU retired. QH added. | I. Lindqvist |
| CR-0227 | 2024-11-04 | GRH | EQM: RECALL\_FLAG added before LAST\_UPD\_TS. | I. Lindqvist |
| CR-0231 | 2025-01-13 | All | MOV: REV\_MOVE\_ID and SWAP\_ASSET added at end. New move types SW and CN. Swaps used to go as a separate PU and DL; reversals were not sent. | I. Lindqvist |
| CR-0236 | 2025-03-10 | GRH | Run moved from 05:00 weekdays to 03:15 every day. | I. Lindqvist |
| CR-0244 | 2025-05-19 | TVA | Ticket PDF attached to pickup e-mails for Twin Valley Ambulatory. Other client only. | S. Kim |
| CR-0251 | 2025-06-16 | GRH | WOR: LABOR\_HRS (decimal hours) replaced by LABOR\_MIN (whole minutes), same position. EST\_RESULT added after PM\_RESULT. | I. Lindqvist |
| CR-0266 | 2025-10-06 | GRH | North wing opened. GRH location codes reissued with building prefix, maximum length 6 to 8. All current rows converted. | S. Kim |
| CR-0272 | 2025-12-01 | All | WOR: WO\_REV added after WO\_NO. Reopened orders are now sent, status R. Before this a reopen was never reported. | I. Lindqvist |
| CR-0274 | 2025-12-08 | All | Failure code NFF retired, use NPF. Closed orders not converted. | I. Lindqvist |

## GRH\_NIGHTLY\_job.json

[Open the file](inputs/GRH_NIGHTLY_job.json) · JSON data, 11 KB

```
{
  "job": "GRH_NIGHTLY",
  "description": "Nightly equipment, movement and work order feed to Greendale Regional Hospital",
  "job_version": "31",
  "last_modified": "2025-12-08",
  "owner": "Igor Lindqvist",
  "client_code": "GRH",
  "schedule": {
    "run_at": "03:15",
    "days": "daily, including weekends and holidays",
    "time_zone": "America/New_York",
    "business_date": "calendar day before the run, 00:00:00 through 23:59:59"
  },
  "output": {
    "encoding": "UTF-8",
    "bom": false,
    "line_end": "CRLF",
    "delimiter": "|",
    "text_qualifier": null,
    "header_row": true,
    "trailer_row": false,
    "null_as": "empty string",
    "trim_trailing_spaces": true,
    "file_name": "WCE_GRH_{file}_{business_date:yyyyMMdd}.txt",
    "when_no_rows": "send file with header row only"
  },
  "delivery": {
    "method": "SFTP push",
    "host": "sftp.greendaleregional.org",
    "port": 22,
    "path": "/inbound/wce/",
    "auth": "SSH key",
    "upload_as": "{file_name}.tmp, renamed when complete",
    "send_order": [
      "EQM",
      "MOV",
      "WOR",
      "CTL"
    ],
    "retry": {
      "attempts": 3,
      "wait_minutes": 15
    },
    "alert_if_not_delivered_by": "06:00",
    "alert_to": [
      "feeds@wachusettclinical.com"
    ],
    "local_archive_days": 90
  },
  "resend": {
    "started_by": "feeds desk, on request",
    "file_name": "WCE_GRH_{file}_{business_date:yyyyMMdd}_R{n}.txt",
    "set": "all four files are sent again, CTL names the _R files",
    "missed_nights": "one full set per missed business date, oldest first",
    "note": "EQM has no history. A resent EQM is the snapshot at the time of the resend. MOV and WOR are re-selected for the original business date."
  },
  "support": {
    "desk": "WCE feeds desk",
    "email": "feeds@wachusettclinical.com",
    "phone": "508-555-0142",
    "hours": "Mon-Fri 07:00-17:00 Eastern",
    "after_hours": "dispatch, 508-555-0140, takes a message for the next business day"
  },
  "files": [
    {
      "file": "EQM",
      "type": "full snapshot",
      "from": "ASSET join MODEL on MODEL_CODE",
      "where": "ASSET.CLIENT_CODE = 'GRH'",
      "as_of": "run time",
      "order_by": [
        "ASSET_TAG"
      ],
      "columns": [
        {
          "pos": 1,
          "name": "ASSET_TAG",
          "source": "ASSET.ASSET_TAG",
          "max_len": 8
        },
        {
          "pos": 2,
          "name": "SERIAL_NO",
          "source": "ASSET.SERIAL_NO",
          "max_len": 30
        },
        {
          "pos": 3,
          "name": "MODEL_CODE",
          "source": "ASSET.MODEL_CODE",
          "max_len": 12
        },
        {
          "pos": 4,
          "name": "MFR_NAME",
          "source": "MODEL.MFR",
          "max_len": 40
        },
        {
          "pos": 5,
          "name": "MODEL_DESC",
          "source": "MODEL.DESCR",
          "max_len": 50,
          "format": "truncate"
        },
        {
          "pos": 6,
          "name": "DEVICE_CAT",
          "source": "MODEL.CATEGORY",
          "max_len": 3
        },
        {
          "pos": 7,
          "name": "UDI_DI",
          "source": "MODEL.UDI_DI",
          "max_len": 14
        },
        {
          "pos": 8,
          "name": "SW_VERSION",
          "source": "ASSET.SW_VERSION",
          "max_len": 15
        },
        {
          "pos": 9,
          "name": "OWNERSHIP",
          "source": "ASSET.OWNERSHIP",
          "max_len": 1
        },
        {
          "pos": 10,
          "name": "STATUS",
          "source": "ASSET.STATUS",
          "max_len": 2
        },
        {
          "pos": 11,
          "name": "LOC_CODE",
          "source": "ASSET.CUR_LOC",
          "max_len": 8
        },
        {
          "pos": 12,
          "name": "LOC_DATE",
          "source": "ASSET.CUR_LOC_TS",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 13,
          "name": "DEPLOY_DATE",
          "source": "ASSET.ASSIGN_DATE",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 14,
          "name": "PM_INTERVAL_MO",
          "source": "MODEL.PM_INTERVAL_MO",
          "max_len": 2,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 15,
          "name": "LAST_PM_DATE",
          "source": "ASSET.LAST_PM_DATE",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 16,
          "name": "NEXT_PM_DATE",
          "source": "ASSET.NEXT_PM_DATE",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 17,
          "name": "LAST_EST_DATE",
          "source": "ASSET.LAST_EST_DATE",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 18,
          "name": "RISK_CLASS",
          "source": "MODEL.RISK_CLASS",
          "max_len": 1
        },
        {
          "pos": 19,
          "name": "RECALL_FLAG",
          "source": "ASSET.RECALL_FLAG",
          "max_len": 1
        },
        {
          "pos": 20,
          "name": "LAST_UPD_TS",
          "source": "ASSET.UPD_TS",
          "max_len": 19,
          "format": "yyyy-MM-dd HH:mm:ss"
        }
      ]
    },
    {
      "file": "MOV",
      "type": "incremental",
      "from": "MOVEMENT",
      "where": "MOVEMENT.CLIENT_CODE = 'GRH' and POSTED_TS within business_date",
      "order_by": [
        "MOVE_ID"
      ],
      "columns": [
        {
          "pos": 1,
          "name": "MOVE_ID",
          "source": "MOVEMENT.MOVE_ID",
          "max_len": 10,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 2,
          "name": "MOVE_TYPE",
          "source": "MOVEMENT.MOVE_TYPE",
          "max_len": 2
        },
        {
          "pos": 3,
          "name": "ASSET_TAG",
          "source": "MOVEMENT.ASSET_TAG",
          "max_len": 8
        },
        {
          "pos": 4,
          "name": "FROM_LOC",
          "source": "MOVEMENT.FROM_LOC",
          "max_len": 8
        },
        {
          "pos": 5,
          "name": "TO_LOC",
          "source": "MOVEMENT.TO_LOC",
          "max_len": 8
        },
        {
          "pos": 6,
          "name": "MOVE_TS",
          "source": "MOVEMENT.MOVE_TS",
          "max_len": 19,
          "format": "yyyy-MM-dd HH:mm:ss"
        },
        {
          "pos": 7,
          "name": "POSTED_TS",
          "source": "MOVEMENT.POSTED_TS",
          "max_len": 19,
          "format": "yyyy-MM-dd HH:mm:ss"
        },
        {
          "pos": 8,
          "name": "TICKET_NO",
          "source": "MOVEMENT.TICKET_NO",
          "max_len": 12
        },
        {
          "pos": 9,
          "name": "REASON",
          "source": "MOVEMENT.REASON",
          "max_len": 2
        },
        {
          "pos": 10,
          "name": "TECH_ID",
          "source": "MOVEMENT.TECH_ID",
          "max_len": 4
        },
        {
          "pos": 11,
          "name": "REV_MOVE_ID",
          "source": "MOVEMENT.REV_MOVE_ID",
          "max_len": 10,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 12,
          "name": "SWAP_ASSET",
          "source": "MOVEMENT.SWAP_ASSET",
          "max_len": 8
        }
      ]
    },
    {
      "file": "WOR",
      "type": "incremental",
      "from": "WORK_ORDER",
      "where": "WORK_ORDER.CLIENT_AT_OPEN = 'GRH' and WO_STATUS in ('C','X','R') and STATUS_TS within business_date",
      "order_by": [
        "WO_NO",
        "SEND_REV"
      ],
      "columns": [
        {
          "pos": 1,
          "name": "WO_NO",
          "source": "WORK_ORDER.WO_NO",
          "max_len": 8
        },
        {
          "pos": 2,
          "name": "WO_REV",
          "source": "WORK_ORDER.SEND_REV",
          "max_len": 2,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 3,
          "name": "ASSET_TAG",
          "source": "WORK_ORDER.ASSET_TAG",
          "max_len": 8
        },
        {
          "pos": 4,
          "name": "WO_TYPE",
          "source": "WORK_ORDER.WO_TYPE",
          "max_len": 2
        },
        {
          "pos": 5,
          "name": "PRIORITY",
          "source": "WORK_ORDER.PRIORITY",
          "max_len": 1
        },
        {
          "pos": 6,
          "name": "OPEN_TS",
          "source": "WORK_ORDER.OPEN_TS",
          "max_len": 19,
          "format": "yyyy-MM-dd HH:mm:ss"
        },
        {
          "pos": 7,
          "name": "CLOSE_TS",
          "source": "WORK_ORDER.CLOSE_TS",
          "max_len": 19,
          "format": "yyyy-MM-dd HH:mm:ss"
        },
        {
          "pos": 8,
          "name": "WO_STATUS",
          "source": "WORK_ORDER.WO_STATUS",
          "max_len": 1
        },
        {
          "pos": 9,
          "name": "FAIL_CODE",
          "source": "WORK_ORDER.FAIL_CODE",
          "max_len": 3
        },
        {
          "pos": 10,
          "name": "RESOL_CODE",
          "source": "WORK_ORDER.RESOL_CODE",
          "max_len": 3
        },
        {
          "pos": 11,
          "name": "LABOR_MIN",
          "source": "WORK_ORDER.LABOR_MIN",
          "max_len": 5,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 12,
          "name": "PM_RESULT",
          "source": "WORK_ORDER.PM_RESULT",
          "max_len": 1
        },
        {
          "pos": 13,
          "name": "EST_RESULT",
          "source": "WORK_ORDER.EST_RESULT",
          "max_len": 1
        },
        {
          "pos": 14,
          "name": "TECH_ID",
          "source": "WORK_ORDER.TECH_ID",
          "max_len": 4
        },
        {
          "pos": 15,
          "name": "NEXT_PM_DATE",
          "source": "WORK_ORDER.NEXT_PM_DATE",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 16,
          "name": "NOTES",
          "source": "WORK_ORDER.NOTES",
          "max_len": 120,
          "format": "replace pipe, CR, LF with one space; then truncate"
        }
      ]
    },
    {
      "file": "CTL",
      "type": "control",
      "rows": "one per data file sent",
      "columns": [
        {
          "pos": 1,
          "name": "FILE_NAME",
          "source": "name of the data file",
          "max_len": 40
        },
        {
          "pos": 2,
          "name": "BUS_DATE",
          "source": "business_date",
          "max_len": 10,
          "format": "yyyy-MM-dd"
        },
        {
          "pos": 3,
          "name": "REC_COUNT",
          "source": "rows written, header not counted",
          "max_len": 8,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 4,
          "name": "HASH_TOTAL",
          "source": "EQM: sum of digits 3-8 of ASSET_TAG as a number; MOV: sum of MOVE_ID; WOR: sum of digits 2-8 of WO_NO as a number",
          "max_len": 15,
          "format": "integer, no leading zeros or separators"
        },
        {
          "pos": 5,
          "name": "CREATE_TS",
          "source": "time the data file was written",
          "max_len": 19,
          "format": "yyyy-MM-dd HH:mm:ss"
        }
      ]
    }
  ]
}
```

## HTM-IT-07\_RevC\_Vendor\_Interface\_Documentation.pdf

[Open the file](inputs/HTM-IT-07_RevC_Vendor_Interface_Documentation.pdf) · PDF, 168 KB

```
--- page 1 of 4 ---
Vendor Data Interface Documentation
Requirements for vendors sending equipment or maintenance data to Greendale Regional Hospital
Number
Revision
Effective
Owner
HTM-IT-07
C
2025-11-03
Judy Hudson, Clinical Engineering Systems
 
1. Why we ask for this
From March 2, 2026 the hospital's equipment records move to a new maintenance management system 
(CMMS). Vendor files will be loaded by script. The person writing the loader works from the vendor's 
interface specification and does not have access to the vendor's system, so the document has to stand on its 
own.
2. Form

One Word document (.docx), Letter size. Landscape pages are fine for wide tables.

The vendor's own document number. A change to any record layout is a new major version.

Document number, version, date and page number on every page.

Issued as a complete document that replaces the earlier version. Not a list of amendments to it.
3. Contents, in this order
Section
What we need
1  Document control
Number, version, date, author, revision history carried forward from earlier 
versions.
2  Scope and file summary
What equipment is covered. One table with a line for each file: what it holds, full 
or incremental, record key.
3  Transport and schedule
Method, host and folder, run time and time zone, business date, file names, 
encoding, delimiter, line ends, header, how empty values and empty files are 
sent, how we know a set is complete.
4  Record layouts
For each file, every field in order: position, name, data type, maximum length as 
sent, required / conditional / optional (with the condition), format, code set if any, 
description, and an example value taken from a production file.
5  Code tables
Every code we can meet in the files, with its meaning. Include retired codes that 
can still arrive, marked as retired.
6  Selection and update rules
Which rows are sent and when. How we will see a late entry, a reversal, a swap, 
a reopened order and a unit that has left us. Load order, and what to do with a 
movement or work order for a unit that is not in that night's equipment file.
7  Control totals and load checks
How to recompute any control totals. The checks our loader should run and, for 
each, whether to reject the file, reject the row, or load and report.
8  Mapping to the GRH import 
layouts
Every field in Appendix A, with its source field and rule, or "not supplied". A 
value-by-value crosswalk wherever our list and your codes differ. Where our 
value depends on more than one of your fields, spell out the rule. Mark any field 
where your value can be longer than ours. List your fields that have no place in 
our layouts.
9  Traced example
One unit that appears in all the files of a single night. Show the rows as sent and 
the import values they become.
10  Changes since the last version 
issued to us
By file and field, with the effective date of each change.
11  Support and resends
Who to contact, hours, what happens when a night is missed, how a resend is 
named and handled.
12  Open points
Anything that needs a decision from GRH, with your recommendation. Leave 
out if there are none.
 
HTM-IT-07 Rev C, 2025-11-03   Greendale Regional Hospital, Clinical Engineering   Page 1 of 4

--- page 2 of 4 ---
Appendix A. CMMS import layouts
Req: Y = must be filled, N = may be empty, C = see notes. Dates are MM/DD/YYYY. Date-times are YYYY-MM-DDTHH:MM:SS followed by the UTC 
offset, for example 2025-11-03T14:05:00-05:00. Text longer than the limit is rejected, not cut.
A.1 Equipment
Field
Type
Max
Req
Notes
EquipmentID
Text
20
Y
Vendor's asset tag. Unique. Match key for updates.
VendorCode
Text
6
Y
Assigned by GRH. Wachusett Clinical Equipment is WCE.
SerialNumber
Text
40
Y
Manufacturer
Text
50
Y
ModelNumber
Text
25
Y
Description
Text
40
Y
DeviceType
List
20
Y
List A-1
UDI_DI
Text
14
N
Load as text
SoftwareRev
Text
10
N
OwnerType
List
10
Y
OWNED, RENTAL, LOANER, seen from the hospital's side
EquipStatus
List
15
Y
List A-2
LocationCode
Text
12
Y
GRH unit code. Use OFFSITE-WCE for anything at the vendor's depot
InServiceDate
Date
Y
Date the unit was assigned to GRH
PMFrequency
Integer
Y
PMFreqUnit
List
2
Y
WK, MO or YR
LastPMDate
Date
Y
NextPMDate
Date
Y
RiskScore
Integer
Y
3 = high, 2 = medium, 1 = low
RecallHold
Integer
Y
1 = open recall or field action, 0 = none
AcquisitionCost
Decimal 10,2
N
WarrantyEnd
Date
N
 
A.2 Location history
Field
Type
Max
Req
Notes
TransactionID
Text
20
Y
Unique
EquipmentID
Text
20
Y
Must exist in Equipment, any status
TransactionType
List
10
Y
INSTALL = arrives at GRH. REMOVE = leaves GRH premises. MOVE = between two GRH 
locations. VOID = cancels an earlier transaction
VoidsTransactionID
Text
20
C
Required when TransactionType is VOID
FromLocation
Text
12
Y
As LocationCode
ToLocation
Text
12
Y
As LocationCode
HTM-IT-07 Rev C, 2025-11-03   Greendale Regional Hospital, Clinical Engineering   Page 2 of 4

--- page 3 of 4 ---
Field
Type
Max
Req
Notes
MoveDateTime
Date-time
Y
When the unit physically moved
MovedBy
Text
10
N
Reference
Text
20
N
Ticket or order number
 
A.3 Work order history
Field
Type
Max
Req
Notes
WorkOrderID
Text
20
Y
Match key. A later revision overwrites the earlier one
Revision
Integer
Y
Starts at 0
EquipmentID
Text
20
Y
Must exist in Equipment, any status
WOType
List
12
Y
PM, REPAIR, INSPECTION, RECALL
Priority
List
10
Y
EMERGENCY = same day. URGENT = next business day. ROUTINE = within a week. 
SCHEDULED = planned work
WOStatus
List
10
Y
OPEN, COMPLETED, CANCELLED
OpenedDateTime
Date-time
Y
CompletedDateTime
Date-time
C
Required when COMPLETED or CANCELLED, empty when OPEN
FailureCode
Text
10
N
Vendor's code as sent. We load the vendor's code table alongside
ResolutionCode
Text
10
N
Vendor's code as sent
LaborHours
Decimal 6,2
N
Total hours on the order
PMOutcome
List
10
C
PASS, FAIL, NOT DONE. Required on a completed PM, empty otherwise
Technician
Text
10
N
RequestedBy
Text
40
N
Comments
Text
255
N
 
HTM-IT-07 Rev C, 2025-11-03   Greendale Regional Hospital, Clinical Engineering   Page 3 of 4

--- page 4 of 4 ---
List A-1 DeviceType
Value
Use for
PUMP-INFUSION
Large-volume infusion pumps
PUMP-SYRINGE
Syringe pumps
PUMP-PCA
Patient-controlled analgesia pumps
PUMP-FEEDING
Enteral feeding pumps
VENT-TRANSPORT
Portable and transport ventilators
VENT-NONINV
CPAP and bilevel units
COMPRESSION
Sequential compression units
SCANNER-BLADDER
Bladder scanners
NPWT
Negative pressure wound therapy
BED-SPECIALTY
Bariatric and other specialty beds
SURFACE
Mattresses and overlays, powered or not
MONITOR-VS
Portable vital signs monitors
WARMER-PATIENT
Patient warming units
OTHER
Anything else
 
List A-2 EquipStatus
Value
Use for
IN USE
On a patient care unit
AVAILABLE
On the premises, clean and ready, not on a unit
OUT OF SERVICE
Still assigned to GRH but staff cannot use it: tagged out, under repair, or not on the premises
HOLD
Must not be used or moved, pending a safety, recall or infection control decision
MISSING
Cannot be found
REMOVED
No longer assigned to GRH. Record is kept for its history
 
HTM-IT-07 Rev C, 2025-11-03   Greendale Regional Hospital, Clinical Engineering   Page 4 of 4
```

## WCE-IS-GRH\_v1.3\_2022-09-12.docx

[Open the file](inputs/WCE-IS-GRH_v1.3_2022-09-12.docx) · Word document, 42 KB

Interface Specification  
Wachusett Clinical Equipment, Inc., 41 Millbrook Street, Worcester, MA

| **Document** | **Version** | **Date**   | **Author**      |
|--------------|-------------|------------|-----------------|
| WCE-IS-GRH   | 1.3         | 2022-09-12 | Richard Nichols |

##### Revision history

| **Version** | **Date**   | **Change**                                     |
|-------------|------------|------------------------------------------------|
| 1.0         | 2019-04-15 | First issue. EQM file only.                    |
| 1.1         | 2020-02-03 | MOV file added.                                |
| 1.2         | 2021-06-21 | WOR file added. PM_RESULT codes A and N added. |
| 1.3         | 2022-09-12 | LAST_EST_DATE added to EQM. Contacts updated.  |

#### 1. Purpose

This document describes the three files WCE sends each night to Greendale Regional Hospital (GRH) from DepotTrak, our equipment tracking and maintenance system. It covers rental and loaner equipment at GRH and GRH-owned equipment that WCE maintains. The files carry no patient information.

#### 2. Transport and schedule

| **Item**     | **Value**                                                            |
|--------------|----------------------------------------------------------------------|
| Method       | SFTP push to sftp.greendaleregional.org, /inbound/wce/               |
| Run          | 05:00 Eastern, Monday to Friday. Covers activity since the last run. |
| Format       | Comma separated, text fields in double quotes, header row, UTF-8     |
| Dates        | MM/DD/YYYY. Times MM/DD/YYYY HH:MM, Eastern local time               |
| File names   | WCE_EQM_YYYYMMDD.csv, WCE_MOV_YYYYMMDD.csv, WCE_WOR_YYYYMMDD.csv     |
| Empty values | Two commas, nothing between them                                     |

#### 3. EQM, equipment master

Full list of units assigned to GRH at run time, one row per unit, sorted by ASSET_TAG.

| **Pos** | **Field**      | **Max len** | **Description**                                                                           |
|---------|----------------|-------------|-------------------------------------------------------------------------------------------|
| 1       | ASSET_TAG      | 8           | WCE asset tag, bar-coded on the unit. WC + 6 digits. Never reused.                        |
| 2       | SERIAL_NO      | 30          | Manufacturer serial number as printed on the data plate. Unique only within manufacturer. |
| 3       | MODEL_CODE     | 12          | Manufacturer model or catalog number. FK to MODEL.                                        |
| 4       | MFR_NAME       | 40          | Manufacturer name.                                                                        |
| 5       | MODEL_DESC     | 50          | Model description used on delivery tickets.                                               |
| 6       | DEVICE_CAT     | 3           | Device category. Code set DEVCAT.                                                         |
| 7       | OWNERSHIP      | 1           | Who owns the unit. Code set OWNER.                                                        |
| 8       | STATUS         | 2           | Current unit status. Code set ASTAT.                                                      |
| 9       | LOC_CODE       | 6           | Where the unit is now. FK to LOCATION. Client unit codes are the client's own.            |
| 10      | LOC_DATE       | 10          | When the unit reached its current location.                                               |
| 11      | DEPLOY_DATE    | 10          | Date the unit was assigned to its present client.                                         |
| 12      | PM_INTERVAL_MO | 2           | Scheduled PM interval in months.                                                          |
| 13      | LAST_PM_DATE   | 10          | Date of last passed PM. Set by incoming inspection for a new unit.                        |
| 14      | NEXT_PM_DATE   | 10          | PM due date. Last day of the month in which LAST_PM_DATE + PM_INTERVAL_MO falls.          |
| 15      | LAST_EST_DATE  | 10          | Date of last passed electrical safety test. Empty for non-powered units.                  |
| 16      | RISK_CLASS     | 1           | Maintenance risk class. Code set RISK.                                                    |
| 17      | LAST_UPD_TS    | 16          | Last change to the asset row from any screen or handheld.                                 |

#### 4. MOV, movements

Moves with a MOVE_TS since the last run. Swaps are sent as one PU and one DL. A move keyed in error is corrected in DepotTrak and is not reported.

| **Pos** | **Field** | **Max len** | **Description**                                                                                 |
|---------|-----------|-------------|-------------------------------------------------------------------------------------------------|
| 1       | MOVE_ID   | 10          | System-assigned move number. Ascending in posting order.                                        |
| 2       | MOVE_TYPE | 2           | Type of move. Code set MTYPE.                                                                   |
| 3       | ASSET_TAG | 8           | Unit moved. FK to ASSET.                                                                        |
| 4       | FROM_LOC  | 6           | Location the unit left. FK to LOCATION.                                                         |
| 5       | TO_LOC    | 6           | Location the unit went to. FK to LOCATION.                                                      |
| 6       | MOVE_TS   | 16          | When the unit physically moved (handheld scan, or time keyed from a paper ticket).              |
| 7       | POSTED_TS | 16          | When the move was posted to DepotTrak. Later than MOVE_TS, by days when a ticket is keyed late. |
| 8       | TICKET_NO | 12          | Delivery ticket covering the move. One ticket can cover several units.                          |
| 9       | REASON    | 2           | Reason for the move. Code set MREAS.                                                            |
| 10      | TECH_ID   | 4           | Driver or technician who made the move.                                                         |

#### 5. WOR, work orders

Work orders closed or cancelled since the last run, for units assigned to GRH when the order was opened.

| **Pos** | **Field**    | **Max len** | **Description**                                                                         |
|---------|--------------|-------------|-----------------------------------------------------------------------------------------|
| 1       | WO_NO        | 8           | Work order number. W + 7 digits.                                                        |
| 2       | ASSET_TAG    | 8           | Unit worked on. FK to ASSET.                                                            |
| 3       | WO_TYPE      | 2           | Type of work. Code set WTYPE.                                                           |
| 4       | PRIORITY     | 1           | Priority. Code set WPRI.                                                                |
| 5       | OPEN_TS      | 16          | When the order was opened.                                                              |
| 6       | CLOSE_TS     | 16          | When the order was closed or cancelled.                                                 |
| 7       | WO_STATUS    | 1           | Order status. Code set WSTAT.                                                           |
| 8       | FAIL_CODE    | 3           | Failure found. CM orders only. Code set FAIL.                                           |
| 9       | RESOL_CODE   | 3           | What was done. Code set RESOL.                                                          |
| 10      | LABOR_HRS    | 6           | Total labor in decimal hours, two places.                                               |
| 11      | PM_RESULT    | 1           | PM outcome. PM orders only. Code set PMRES.                                             |
| 12      | TECH_ID      | 4           | Technician who closed or cancelled the order.                                           |
| 13      | NEXT_PM_DATE | 10          | New PM due date set by this order. Filled only on a closed PM order with result P or A. |
| 14      | NOTES        | 120         | Technician notes.                                                                       |

#### 6. Codes

| **Set** | **Code** | **Meaning**                                                        |
|---------|----------|--------------------------------------------------------------------|
| DEVCAT  | INF      | Large-volume infusion pump                                         |
| DEVCAT  | SYR      | Syringe pump                                                       |
| DEVCAT  | PCA      | Patient-controlled analgesia pump                                  |
| DEVCAT  | ENT      | Enteral feeding pump                                               |
| DEVCAT  | VNT      | Transport / portable ventilator                                    |
| DEVCAT  | BIP      | Bilevel / CPAP unit                                                |
| DEVCAT  | SCD      | Sequential compression device                                      |
| DEVCAT  | BLS      | Bladder scanner                                                    |
| DEVCAT  | WND      | Negative pressure wound therapy unit                               |
| DEVCAT  | BAR      | Bariatric bed                                                      |
| DEVCAT  | MAT      | Pressure redistribution mattress, non-powered                      |
| DEVCAT  | MON      | Vital signs monitor, portable                                      |
| DEVCAT  | WRM      | Forced-air patient warmer                                          |
| OWNER   | R        | WCE-owned, on rental                                               |
| OWNER   | L        | WCE-owned, no-charge loaner covering a unit out for repair         |
| OWNER   | C        | Client-owned, maintained and tracked by WCE under service contract |
| ASTAT   | PM       | Tagged out for scheduled PM                                        |
| ASTAT   | RP       | Tagged out or at depot for repair, still assigned to the client    |
| ASTAT   | IT       | Loaded for delivery, not yet dropped at the client                 |
| ASTAT   | MS       | Missing. Not found on two consecutive rounds                       |
| ASTAT   | IU       | In use at client                                                   |
| MTYPE   | DL       | Delivery, depot to client                                          |
| MTYPE   | PU       | Pickup, client to depot                                            |
| MTYPE   | TR       | Transfer between two client locations                              |
| MREAS   | NR       | New rental order                                                   |
| MREAS   | ER       | End of rental. Unit is released from the client when posted        |
| MREAS   | PL       | Par level top-up                                                   |
| MREAS   | RQ       | Clinical unit request                                              |
| MREAS   | RD       | Redistribution on rounds                                           |
| MREAS   | RP       | Repair                                                             |
| MREAS   | PM       | Scheduled PM                                                       |
| WTYPE   | PM       | Preventive maintenance                                             |
| WTYPE   | CM       | Corrective maintenance                                             |
| WTYPE   | II       | Incoming inspection before first use                               |
| WTYPE   | RC       | Recall or manufacturer field action                                |
| WPRI    | 1        | Critical. Response within 4 hours                                  |
| WPRI    | 2        | Next business day                                                  |
| WPRI    | 3        | Routine. Within 5 business days                                    |
| WPRI    | 4        | Scheduled work                                                     |
| WSTAT   | C        | Closed                                                             |
| WSTAT   | X        | Cancelled                                                          |
| FAIL    | ALM      | Alarm fault                                                        |
| FAIL    | BAT      | Battery will not hold charge                                       |
| FAIL    | CAL      | Out of calibration                                                 |
| FAIL    | DOR      | Door or latch                                                      |
| FAIL    | DSP      | Display or keypad                                                  |
| FAIL    | FLD      | Fluid ingress                                                      |
| FAIL    | HSE      | Hose, sleeve or tubing connector                                   |
| FAIL    | MEC      | Case, pole clamp, caster or other mechanical damage                |
| FAIL    | NET      | Wireless or data connection                                        |
| FAIL    | OCC      | Occlusion or pressure sensor                                       |
| FAIL    | PWR      | Power cord or supply                                               |
| FAIL    | USR      | Use error                                                          |
| FAIL    | OTH      | Other, see notes                                                   |
| FAIL    | NFF      | No fault found                                                     |
| RESOL   | ADJ      | Adjusted or recalibrated                                           |
| RESOL   | CLN      | Cleaned                                                            |
| RESOL   | CNL      | Cancelled, no work done                                            |
| RESOL   | INS      | Inspected and accepted                                             |
| RESOL   | NAR      | No action required                                                 |
| RESOL   | PMC      | PM completed                                                       |
| RESOL   | RPL      | Part replaced                                                      |
| RESOL   | RTV      | Returned to manufacturer                                           |
| RESOL   | SWU      | Software updated                                                   |
| RESOL   | UTL      | Unable to locate unit                                              |
| PMRES   | P        | Passed                                                             |
| PMRES   | A        | Passed after adjustment or minor repair                            |
| PMRES   | F        | Failed, CM order opened                                            |
| PMRES   | N        | Not done, unit not located                                         |
| RISK    | H        | High: life support or delivers drugs or energy                     |
| RISK    | M        | Medium: diagnostic or therapeutic, not life support                |
| RISK    | L        | Low                                                                |

GRH location codes are the hospital's own unit codes, up to 6 characters (EQRM, 4ICU, 3MS). DEPOT is the WCE depot.

#### 7. Contacts

| **Name**        | **Role**                  | **Phone**    |
|-----------------|---------------------------|--------------|
| Richard Nichols | Systems, WCE              | 508-555-0147 |
| Timothy Simmons | Clinical engineering, GRH | 508-555-0188 |

## WCE\_GRH\_CTL\_20260113.txt

[Open the file](inputs/WCE_GRH_CTL_20260113.txt) · text, 1 KB

```
FILE_NAME|BUS_DATE|REC_COUNT|HASH_TOTAL|CREATE_TS
WCE_GRH_EQM_20260113.txt|2026-01-13|175|974056|2026-01-14 03:15:06
WCE_GRH_MOV_20260113.txt|2026-01-13|20|6368348|2026-01-14 03:15:07
WCE_GRH_WOR_20260113.txt|2026-01-13|17|989414|2026-01-14 03:15:09
```

## WCE\_GRH\_EQM\_20260113.txt

[Open the file](inputs/WCE_GRH_EQM_20260113.txt) · text, 35 KB

```
ASSET_TAG|SERIAL_NO|MODEL_CODE|MFR_NAME|MODEL_DESC|DEVICE_CAT|UDI_DI|SW_VERSION|OWNERSHIP|STATUS|LOC_CODE|LOC_DATE|DEPLOY_DATE|PM_INTERVAL_MO|LAST_PM_DATE|NEXT_PM_DATE|LAST_EST_DATE|RISK_CLASS|RECALL_FLAG|LAST_UPD_TS
WC001246|NP559694|TP-NP3|Tarrant Peak|Negative pressure wound therapy unit, 300 mL|WND|00824507000031|2.2.0|R|DP|M3-MS|2026-01-08|2025-10-01|12|2025-10-10|2026-10-31|2025-10-10|M|N|2026-01-08 10:44:34
WC001266|LS5517250|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M2-PACU|2026-01-06|2025-11-25|12|2025-04-02|2026-04-30|2025-04-02|L|N|2026-01-06 16:06:26
WC001366|T7-2901-B|BW-T7|Brightwell Respiratory|Transport ventilator, turbine, adult/pediatric, wi|VNT|00862214000074|7.2.11|R|DP|M1-ED|2025-12-05|2025-09-26|6|2026-01-13|2026-07-31|2026-01-13|H|N|2026-01-13 13:52:51
WC001379|LS9702672|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M5-MS|2026-01-13|2025-09-18|12|2025-06-23|2026-06-30|2025-06-23|L|N|2026-01-13 11:10:25
WC001382|LS5620540|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|N2-ORTHO|2025-12-30|2025-09-22|12|2025-06-20|2026-06-30|2025-06-20|L|N|2025-12-30 11:43:16
WC001408|83180817|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|SB|M1-EQRM|2025-12-04|2025-08-29|12|2026-01-13|2027-01-31|2026-01-13|H|N|2026-01-13 10:28:12
WC001429|81937956|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.1|R|SB|N1-EQRM|2025-11-25|2025-07-07|12|2026-01-13|2027-01-31|2026-01-13|H|N|2026-01-13 11:37:13
WC001437|81266306|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.1|R|DP|M3-TELE|2025-12-15|2025-11-10|12|2025-02-19|2026-02-28|2025-02-19|H|N|2026-01-07 13:08:10
WC001487|B40-8982|BW-B40|Brightwell Respiratory|Bilevel / CPAP unit with heated humidifier|BIP|00862214000401|3.4|R|RP|N1-EQRM|2025-12-19|2024-07-12|6|2025-07-15|2026-01-31|2026-01-13|H|N|2026-01-13 14:48:12
WC001523|LS7219511|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M5-MS|2026-01-06|2025-11-28|12|2025-09-30|2026-09-30|2025-09-30|L|N|2026-01-06 14:53:28
WC001567|B40-2429|BW-B40|Brightwell Respiratory|Bilevel / CPAP unit with heated humidifier|BIP|00862214000401|3.4|R|DP|M4-SDU|2025-12-26|2025-10-24|6|2025-12-18|2026-06-30|2025-12-18|H|N|2025-12-26 16:27:25
WC001592|LS4096561|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M3-MS|2025-12-26|2025-10-10|12|2025-04-11|2026-04-30|2025-04-11|L|N|2025-12-26 15:19:52
WC001679|83881100|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|M3-TELE|2025-11-26|2025-10-28|12|2025-04-24|2026-04-30|2025-04-24|H|N|2025-12-08 09:41:34
WC001704|CS2-91192|CS-200|Corvane Systems|Syringe pump, 1 to 60 mL|SYR|00857706002001|4.1.0|R|DP|E2-LD|2025-12-17|2025-11-06|12|2025-10-08|2026-10-31|2025-10-08|H|N|2025-12-17 16:50:58
WC001776|BV926207|ES-BV9|Echosound|Bladder scanner, 3D, cart mounted, with thermal pr|BLS|00881145000090|6.10.2|L|DP|M3-MS|2026-01-13|2026-01-13|12|2025-07-04|2026-07-31|2025-07-04|M|N|2026-01-13 13:19:31
WC001840|84505479|HV-PCA4|Halden Medical|PCA pump with bolus cord and lockbox|PCA|00840312004040|5.0.8|R|DP|N2-ORTHO|2025-11-14|2024-12-06|12|2025-09-26|2026-09-30|2025-09-26|H|N|2025-12-08 14:17:23
WC001941|L374647|LM-SCD1|Larkmoor|Sequential compression device (legacy)|SCD|||R|DP|M2-PACU|2025-12-10|2024-03-26|12|2025-12-16|2026-12-31|2025-12-16|L|N|2025-12-26 07:34:56
WC002000|VS5-15478|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.1.0|C|SB|N1-EQRM|2025-12-30|2023-07-03|12|2025-06-18|2026-06-30|2025-06-18|M|N|2025-12-30 11:19:27
WC002093|VS5-93270|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.1.0|C|DP|E1-ENDO|2025-12-26|2023-07-03|12|2025-05-22|2026-05-31|2025-05-22|M|N|2025-12-26 08:42:38
WC002126|LS9616395|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M3-MS|2025-10-08|2024-09-20|12|2025-03-12|2026-03-31|2025-03-12|L|N|2026-01-05 11:28:05
WC002173|LS6389332|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|N2-ORTHO|2025-10-06|2025-04-08|12|2025-06-19|2026-06-30|2025-06-19|L|N|2026-01-02 08:26:24
WC002223|NF3028037|NF-30|Nutriva|Enteral feeding pump, feed and flush|ENT|00819991000308|2.07|R|DP|N5-NEUR|2025-12-18|2024-10-02|12|2025-05-21|2026-05-31|2025-05-21|M|N|2025-12-18 11:48:00
WC002366|83592462|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|SB|M1-EQRM|2026-01-13|2026-01-13|12|2025-05-16|2026-05-31|2025-05-16|H|N|2026-01-13 08:21:10
WC002389|CS2-52932|CS-200|Corvane Systems|Syringe pump, 1 to 60 mL|SYR|00857706002001|4.2.1|R|DP|M4-ICU|2025-12-12|2024-08-23|12|2025-05-30|2026-05-31|2025-05-30|H|N|2025-12-30 07:07:39
WC002461|81831035|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.12.40|R|DP|M1-ED|2025-11-21|2024-05-27|12|2025-05-16|2026-05-31|2025-05-16|H|N|2025-12-08 16:04:16
WC002488|83983426|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|E2-PP|2025-11-12|2024-03-29|12|2025-11-10|2026-11-30|2025-11-10|H|N|2026-01-12 12:36:49
WC002520|T7-2500-B|BW-T7|Brightwell Respiratory|Transport ventilator, turbine, adult/pediatric, wi|VNT|00862214000074|7.2.11|R|DP|M1-ED|2025-12-16|2025-08-08|6|2025-12-05|2026-06-30|2025-12-05|H|N|2026-01-02 08:50:56
WC002688|84612284|HV-PCA4|Halden Medical|PCA pump with bolus cord and lockbox|PCA|00840312004040|5.0.8|R|DP|N2-ORTHO|2025-10-17|2024-10-31|12|2025-04-25|2026-04-30|2025-04-25|H|N|2026-01-12 15:19:06
WC002774|L825527|LM-SCD1|Larkmoor|Sequential compression device (legacy)|SCD|||R|DP|M5-MS|2025-12-09|2025-03-13|12|2025-08-13|2026-08-31|2025-08-13|L|N|2025-12-12 12:08:07
WC002845|84182091|HV-PCA4|Halden Medical|PCA pump with bolus cord and lockbox|PCA|00840312004040|5.0.8|R|DP|M3-MS|2026-01-05|2025-10-10|12|2025-05-20|2026-05-31|2025-05-20|H|N|2026-01-09 11:19:55
WC002882|83383876|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|SB|M1-EQRM|2026-01-02|2025-07-29|12|2025-02-21|2026-02-28|2025-02-21|H|N|2026-01-02 15:10:23
WC002913|81735953|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.1|R|DP|M5-ONC|2025-11-21|2024-08-09|12|2025-05-02|2026-05-31|2025-05-02|H|N|2025-12-29 09:13:07
WC002942|81497199|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.12.40|R|DP|M1-ED|2025-11-21|2025-09-05|12|2025-05-16|2026-05-31|2025-05-16|H|N|2025-11-21 14:35:33
WC002991|83658200|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2.0418|R|DP|E1-ENDO|2025-12-18|2025-09-12|12|2025-11-26|2026-11-30|2025-11-26|H|N|2026-01-08 15:13:48
WC003002|1000-2099|SB-1000|Stonebridge Bed Co.|Bariatric bed, 1000 lb, expandable 36 to 48 in, po|BAR|00836609010009||C|SB|M1-EQRM|2025-11-10|2023-07-03|12|2025-05-15|2026-05-31|2025-05-15|M|N|2025-12-08 09:08:54
WC003076|LS2319695|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|PM|M1-EQRM|2025-11-28|2025-06-02|12|2025-01-21|2026-01-31|2025-01-21|L|N|2025-12-30 15:31:15
WC003107|RD58541|SB-RD6|Stonebridge Bed Co.|Mattress, pressure redistribution, 36 x 80 in|MAT|||R|DP|M3-MS|2026-01-02|2025-11-28|12|2025-07-10|2026-07-31||L|N|2026-01-02 15:07:43
WC003184|81775606|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|DP|E2-LD|2025-11-13|2024-07-25|12|2025-05-02|2026-05-31|2025-05-02|H|N|2026-01-08 16:05:08
WC003189|NF3051649|NF-30|Nutriva|Enteral feeding pump, feed and flush|ENT|00819991000308|2.07|R|DP|M4-SDU|2025-12-05|2024-04-26|12|2025-03-17|2026-03-31|2025-03-17|M|N|2025-12-05 10:32:00
WC003228|B40-1735|BW-B40|Brightwell Respiratory|Bilevel / CPAP unit with heated humidifier|BIP|00862214000401|3.4|R|DP|M1-ED|2026-01-09|2025-02-27|6|2025-12-18|2026-06-30|2025-12-18|H|N|2026-01-09 08:55:33
WC003305|VS5-84769|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.1.0|C|SB|N1-EQRM|2026-01-02|2023-07-03|12|2025-06-06|2026-06-30|2025-06-06|M|N|2026-01-13 14:17:23
WC003312|81572946|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.1|R|SB|N1-EQRM|2025-11-26|2025-11-14|12|2025-05-06|2026-05-31|2025-05-06|H|N|2025-12-02 08:35:43
WC003386|T7-6232-B|BW-T7|Brightwell Respiratory|Transport ventilator, turbine, adult/pediatric, wi|VNT|00862214000074|7.2.14|R|DP|M4-ICU|2025-11-18|2025-11-07|6|2025-10-17|2026-04-30|2025-10-17|H|N|2025-12-25 13:57:39
WC003399|81309880|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|DP|M1-ED|2025-11-25|2025-11-03|12|2025-08-22|2026-08-31|2025-08-22|H|N|2025-12-12 07:53:50
WC003484|81673855|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.1|R|SB|N1-EQRM|2025-11-28|2025-11-07|12|2025-12-04|2026-12-31|2025-12-04|H|N|2026-01-12 10:18:49
WC003494|CS2-25186|CS-200|Corvane Systems|Syringe pump, 1 to 60 mL|SYR|00857706002001|4.1.0|R|DP|M2-OR|2025-12-15|2025-11-19|12|2025-10-23|2026-10-31|2025-10-23|H|N|2026-01-13 13:26:39
WC003527|83412520|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2.0418|R|DP|M1-ED|2025-11-17|2024-12-26|12|2025-02-20|2026-02-28|2025-02-20|H|N|2026-01-09 13:59:21
WC003583|81822372|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|SB|N1-EQRM|2026-01-01|2025-10-23|12|2025-06-25|2026-06-30|2025-06-25|H|N|2026-01-08 11:38:18
WC003601|VS5-13744|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.0.3|C|DP|M3-MS|2025-12-01|2023-07-03|12|2025-09-26|2026-09-30|2025-09-26|M|Y|2026-01-02 15:46:19
WC003616|CS2-72477|CS-200|Corvane Systems|Syringe pump, 1 to 60 mL|SYR|00857706002001|4.1.0|R|DP|N4-CVICU|2026-01-13|2025-10-30|12|2025-04-02|2026-04-30|2025-04-02|H|N|2026-01-13 14:21:50
WC003649|BV973773|ES-BV9|Echosound|Bladder scanner, 3D, cart mounted, with thermal pr|BLS|00881145000090|6.10.2|R|DP|M3-MS|2025-12-12|2025-09-10|12|2025-04-18|2026-04-30|2025-04-18|M|N|2025-12-26 09:50:59
WC003706|L167457|LM-SCD1|Larkmoor|Sequential compression device (legacy)|SCD|||R|SB|N1-EQRM|2025-10-31|2024-07-02|12|2025-03-31|2026-03-31|2025-03-31|L|N|2025-12-04 10:59:02
WC003708|LS8495398|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M5-MS|2025-11-03|2024-02-16|12|2025-05-05|2026-05-31|2025-05-05|L|N|2025-12-25 14:06:43
WC003903|83563602|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|RP|M1-EQRM|2025-10-24|2025-08-19|12|2025-05-02|2026-05-31|2025-05-02|H|N|2026-01-13 15:41:41
WC003921|VS5-51171|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.1.0|C|DP|N3-MS|2026-01-13|2023-07-03|12|2025-09-24|2026-09-30|2025-09-24|M|N|2026-01-13 14:38:43
WC003935|83748386|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2.0418|R|DP|E1-ENDO|2026-01-02|2025-11-03|12|2025-12-19|2026-12-31|2025-12-19|H|N|2026-01-06 11:44:47
WC004071|LS4464497|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|SB|N1-EQRM|2025-10-24|2025-07-07|12|2026-01-13|2027-01-31|2026-01-13|L|N|2026-01-13 10:05:06
WC004079|81550620|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.12.40|R|DP|M4-SDU|2025-11-12|2025-10-31|12|2025-12-19|2026-12-31|2025-12-19|H|N|2025-12-19 12:18:35
WC004089|LS4908433|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M3-MS|2025-10-17|2025-09-08|12|2025-11-28|2026-11-30|2025-11-28|L|N|2025-11-28 14:48:01
WC004105|LS9693276|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M3-MS|2025-12-19|2025-09-10|12|2025-11-07|2026-11-30|2025-11-07|L|N|2026-01-02 07:25:16
WC004109|81797297|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.1|R|DP|E1-DIAL|2025-11-28|2025-11-28|12|2025-03-25|2026-03-31|2025-03-25|H|N|2025-12-12 11:51:51
WC004115|81867109|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|SB|M1-EQRM|2026-01-13|2026-01-13|12|2025-09-26|2026-09-30|2025-09-26|H|N|2026-01-13 08:21:04
WC004143|LS9588115|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|N2-ORTHO|2025-10-06|2024-08-16|12|2025-07-17|2026-07-31|2025-07-17|L|N|2025-12-04 13:45:56
WC004271|81535003|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.12.40|R|DP|M4-ICU|2026-01-06|2025-12-16|12|2025-09-22|2026-09-30|2025-09-22|H|N|2026-01-06 16:24:41
WC004414|NF3013031|NF-30|Nutriva|Enteral feeding pump, feed and flush|ENT|00819991000308|2.07|R|DP|M4-SDU|2025-11-28|2024-04-24|12|2025-05-09|2026-05-31|2025-05-09|M|N|2026-01-02 09:17:18
WC004417|81700603|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|DP|M4-ICU|2026-01-13|2025-01-27|12|2026-01-13|2027-01-31|2026-01-13|H|N|2026-01-13 10:55:17
WC004472|83929071|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|M3-TELE|2025-11-17|2025-10-17|12|2025-02-21|2026-02-28|2025-02-21|H|N|2025-12-25 11:51:16
WC004793|BV918622|ES-BV9|Echosound|Bladder scanner, 3D, cart mounted, with thermal pr|BLS|00881145000090|6.10.2|C|SB|M1-EQRM|2025-10-21|2023-07-03|12|2025-02-14|2026-02-28|2025-02-14|M|N|2025-11-25 10:01:21
WC004925|LS5541836|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|N3-MS|2025-10-31|2025-09-26|12|2025-10-01|2026-10-31|2025-10-01|L|N|2025-12-04 08:59:59
WC004959|LS5760529|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|SB|M1-EQRM|2025-11-13|2025-09-19|12|2025-02-19|2026-02-28|2025-02-19|L|N|2026-01-13 11:09:10
WC004960|81478591|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|DP|E2-LD|2025-11-12|2025-11-04|12|2025-07-14|2026-07-31|2025-07-14|H|N|2025-12-09 07:48:29
WC005060|1000-9202|SB-1000|Stonebridge Bed Co.|Bariatric bed, 1000 lb, expandable 36 to 48 in, po|BAR|00836609010009||R|DP|M3-MS|2025-11-03|2025-07-28|12|2025-08-07|2026-08-31|2025-08-07|M|N|2025-12-26 12:00:46
WC005116|NP261122|TP-NP3|Tarrant Peak|Negative pressure wound therapy unit, 300 mL|WND|00824507000031|2.2.0|R|DP|M3-MS|2025-10-31|2024-06-11|12|2025-02-27|2026-02-28|2025-02-27|M|N|2025-11-28 11:24:42
WC005263|81302739|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|DP|M4-SDU|2025-12-31|2025-01-02|12|2025-10-17|2026-10-31|2025-10-17|H|N|2026-01-02 16:34:54
WC005279|NP534089|TP-NP3|Tarrant Peak|Negative pressure wound therapy unit, 300 mL|WND|00824507000031|2.2.0|R|DP|N2-ORTHO|2025-11-07|2025-09-12|12|2025-12-01|2026-12-31|2025-12-01|M|N|2025-12-25 12:27:53
WC005304|LS1387457|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M2-PACU|2025-12-12|2025-12-02|12|2025-12-02|2026-12-31|2025-12-02|L|N|2025-12-12 12:54:37
WC005313|LS1027715|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|N2-ORTHO|2025-11-07|2025-10-17|12|2025-03-07|2026-03-31|2025-03-07|L|N|2025-12-26 16:33:45
WC005334|VS5-52122|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.1.0|C|DP|E1-DIAL|2025-11-10|2023-07-03|12|2025-10-10|2026-10-31|2025-10-10|M|N|2025-12-12 14:35:46
WC005359|83771355|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|E2-PP|2025-10-07|2025-09-15|12|2025-03-28|2026-03-31|2025-03-28|H|N|2026-01-09 07:39:14
WC005437|81457318|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.12.40|R|DP|M1-ED|2026-01-09|2025-05-02|12|2025-10-23|2026-10-31|2025-10-23|H|N|2026-01-09 14:23:56
WC005464|83704611|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|M4-ICU|2025-12-22|2025-12-19|12|2025-05-23|2026-05-31|2025-05-23|H|N|2025-12-26 10:01:55
WC005472|NP464752|TP-NP3|Tarrant Peak|Negative pressure wound therapy unit, 300 mL|WND|00824507000031|2.2.0|R|DP|N2-ORTHO|2025-10-15|2025-03-28|12|2025-07-16|2026-07-31|2025-07-16|M|N|2026-01-02 07:10:26
WC005546|RD39040|SB-RD6|Stonebridge Bed Co.|Mattress, pressure redistribution, 36 x 80 in|MAT|||R|SB|M1-EQRM|2025-12-12|2025-10-31|12|2025-08-14|2026-08-31||L|N|2025-12-19 11:07:12
WC005624|LS2563889|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|SB|M1-EQRM|2026-01-09|2024-06-12|12|2025-11-25|2026-11-30|2025-11-25|L|N|2026-01-13 07:12:30
WC005691|NF3089830|NF-30|Nutriva|Enteral feeding pump, feed and flush|ENT|00819991000308|2.07|R|SB|M1-EQRM|2025-10-10|2025-09-17|12|2025-02-24|2026-02-28|2025-02-24|M|N|2025-12-31 08:06:35
WC005757|83153816|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|M1-ED|2025-11-03|2024-07-29|12|2025-03-14|2026-03-31|2025-03-14|H|N|2025-11-25 15:50:28
WC005776|81995699|HV-8100|Halden Medical|Infusion pump, large volume, single channel|INF|00840312008109|9.33.2|R|DP|M4-ICU|2025-10-07|2024-09-26|12|2025-06-27|2026-06-30|2025-06-27|H|N|2025-11-24 11:53:23
WC005828|NP215502|TP-NP3|Tarrant Peak|Negative pressure wound therapy unit, 300 mL|WND|00824507000031|2.2.0|R|DP|N2-ORTHO|2025-11-24|2025-10-24|12|2025-10-02|2026-10-31|2025-10-02|M|N|2025-12-12 10:59:55
WC005883|83280985|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2.0418|R|IT|DEPOT|2026-01-06|2026-01-13|12|2025-06-06|2026-06-30|2025-06-06|H|N|2026-01-13 16:22:05
WC005895|LS6262316|LM-SCD2|Larkmoor|Sequential compression device, 2-port|SCD|00870033000229|1.9|R|DP|M2-PACU|2025-12-01|2025-11-05|12|2025-09-05|2026-09-30|2025-09-05|L|N|2025-12-30 16:44:41
WC005899|RD50745|SB-RD6|Stonebridge Bed Co.|Mattress, pressure redistribution, 36 x 80 in|MAT|||R|DP|M5-ONC|2025-12-05|2024-08-02|12|2025-08-04|2026-08-31||L|N|2025-12-26 08:49:49
WC005977|VS5-41958|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.0.3|C|DP|E1-DIAL|2025-10-15|2023-07-03|12|2025-02-21|2026-02-28|2025-02-21|M|Y|2026-01-13 09:12:48
WC006060|CS2-19448|CS-200|Corvane Systems|Syringe pump, 1 to 60 mL|SYR|00857706002001|4.1.0|R|SB|M1-EQRM|2025-12-19|2025-11-13|12|2025-04-18|2026-04-30|2025-04-18|H|N|2025-12-22 14:50:20
WC006110|H77546549|HT-775|Hearthside Thermal|Forced-air warming unit|WRM|00893302007750|1.04|R|DP|M2-OR|2025-10-31|2025-10-22|12|2025-05-27|2026-05-31|2025-05-27|M|N|2026-01-13 08:35:25
WC006177|83133270|HV-8120|Halden Medical|Infusion pump, large volume, dual channel with int|INF|00840312008123|9.33.2|R|DP|M3-TELE|2025-10-17|2025-03-14|12|2025-11-12|2026-11-30|2025-11-12|H|N|2025-12-08 12:30:13
WC006192|VS5-42707|CV-VS5|Corvane Systems|Vital signs monitor, portable, NIBP/SpO2/temp on r|MON|00857706005057|12.1.0|C|DP|M3-MS|2025-11-07|2023-07-03|12|2025-11-20|2026-11-30|2025-11-20|M|N|2025-12-05 13:31:26
WC006252|T7-5701-B|BW-T7|Brightwell Respiratory|Transport ventilator, turbine, adult/pediatric, wi|VNT|00862214000074|7.2.11|R|SB|N1-EQRM|2025-10-21|2025-05-16|6|2025-09-03|2026-03-31|2025-09-03|H|N|2025-12-19 12:21:51

… (the rest is in the original file)
```

## WCE\_GRH\_MOV\_20260113.txt

[Open the file](inputs/WCE_GRH_MOV_20260113.txt) · text, 2 KB

```
MOVE_ID|MOVE_TYPE|ASSET_TAG|FROM_LOC|TO_LOC|MOVE_TS|POSTED_TS|TICKET_NO|REASON|TECH_ID|REV_MOVE_ID|SWAP_ASSET
318404|TR|WC005624|N3-MS|M1-EQRM|2026-01-09 16:05:00|2026-01-13 07:12:30|T26-00141|RD|D112||
318405|PU|WC009398|M3-MS|DEPOT|2026-01-12 14:40:00|2026-01-13 07:15:58|T26-00163|ER|D112||
318406|DL|WC009790|DEPOT|M1-EQRM|2026-01-13 08:20:17|2026-01-13 08:20:46|T26-00171|PL|D108||
318407|DL|WC004115|DEPOT|M1-EQRM|2026-01-13 08:20:39|2026-01-13 08:21:04|T26-00171|PL|D108||
318410|DL|WC002366|DEPOT|M1-EQRM|2026-01-13 08:20:51|2026-01-13 08:21:10|T26-00171|PL|D108||
318411|DL|WC007001|DEPOT|N3-MS|2026-01-13 08:46:36|2026-01-13 08:46:48|T26-00172|NR|D108||
318412|SW|WC008036|DEPOT|M2-OR|2026-01-13 09:04:45|2026-01-13 09:04:54|T26-00173|RP|D108||WC002868
318413|SW|WC002868|M2-OR|DEPOT|2026-01-13 09:06:07|2026-01-13 09:06:18|T26-00173|RP|D108||WC008036
318414|TR|WC004417|M1-EQRM|M4-ICU|2026-01-13 10:55:03|2026-01-13 10:55:17|T26-00176|RQ|D112||
318416|TR|WC004959|M1-EQRM|M5-MS|2026-01-13 11:02:24|2026-01-13 11:02:32|T26-00177|RQ|D112||
318417|CN|WC004959|M1-EQRM|M5-MS|2026-01-13 11:02:24|2026-01-13 11:09:10|T26-00177|KE|D112|318416|
318418|TR|WC001379|M1-EQRM|M5-MS|2026-01-13 11:10:18|2026-01-13 11:10:25|T26-00177|RQ|D112||
318422|PU|WC009294|M3-MS|DEPOT|2026-01-13 13:17:04|2026-01-13 13:17:14|T26-00181|RP|D108||
318423|DL|WC001776|DEPOT|M3-MS|2026-01-13 13:19:16|2026-01-13 13:19:31|T26-00181|RQ|D108||
318425|PU|WC005719|M4-SDU|DEPOT|2026-01-13 13:32:52|2026-01-13 13:33:10|T26-00182|ER|D108||
318426|PU|WC007481|M5-ONC|DEPOT|2026-01-13 13:42:50|2026-01-13 13:43:08|T26-00182|ER|D108||
318427|PU|WC007150|N2-ORTHO|DEPOT|2026-01-13 13:50:01|2026-01-13 13:50:19|T26-00182|ER|D108||
318428|TR|WC009203|M1-EQRM|N4-CVICU|2026-01-13 14:20:53|2026-01-13 14:21:02|T26-00185|RQ|D112||
318430|TR|WC003616|M2-OR|N4-CVICU|2026-01-13 14:21:41|2026-01-13 14:21:50|T26-00185|RQ|D112||
318434|TR|WC003921|M1-ED|N3-MS|2026-01-13 14:38:34|2026-01-13 14:38:43|T26-00185|RD|D112||
```

## WCE\_GRH\_WOR\_20260113.txt

[Open the file](inputs/WCE_GRH_WOR_20260113.txt) · text, 3 KB

```
WO_NO|WO_REV|ASSET_TAG|WO_TYPE|PRIORITY|OPEN_TS|CLOSE_TS|WO_STATUS|FAIL_CODE|RESOL_CODE|LABOR_MIN|PM_RESULT|EST_RESULT|TECH_ID|NEXT_PM_DATE|NOTES
W0057688|0|WC008741|PM|4|2025-12-01 06:00:00|2026-01-13 15:20:32|C||UTL|30|N||B207||Not found on rounds 1/6 and 1/13. Last seen M5-MS. Marked missing.
W0057702|1|WC003903|CM|3|2025-12-02 10:40:46||R|NFF|NAR|40|||B204||Channel B air-in-line alarm seen again at equipment room check. Reopened.
W0058120|0|WC003305|RC|3|2025-12-17 09:00:23|2026-01-13 14:17:11|C||SWU|30|||B211||Corvane field action FA-25-11. Updated to 12.1.0, self-test pass.
W0058211|0|WC004417|PM|4|2026-01-05 06:00:00|2026-01-13 09:41:18|C||PMC|35|P|P|B203|2027-01-31|Annual PM. Flow accuracy 0.8% at 125 mL/hr. Battery runtime ok. New PM sticker.
W0058214|0|WC001408|PM|4|2026-01-05 06:00:00|2026-01-13 10:28:12|C||PMC|40|P|P|B203|2027-01-31|Annual PM, both channels. Flow accuracy within 1.5%.
W0058215|0|WC001429|PM|4|2026-01-05 06:00:00|2026-01-13 11:37:13|C||PMC|55|A|P|B203|2027-01-31|Annual PM. Door latch stiff, cleaned and adjusted, retested. Door close force in spec. Pump head cleaned. Cord strain re
W0058219|0|WC004071|PM|4|2026-01-05 06:00:00|2026-01-13 10:05:06|C||PMC|20|P|P|B207|2027-01-31|
W0058220|0|WC006836|PM|4|2026-01-05 06:00:00|2026-01-13 10:24:31|C||PMC|20|P|P|B207|2027-01-31|
W0058223|0|WC007012|PM|4|2026-01-05 06:00:00|2026-01-13 11:15:54|C||PMC|15|P||B207|2027-01-31|Cover, seams and foam checked. No strike-through.
W0058226|0|WC001366|PM|4|2026-01-05 06:00:00|2026-01-13 13:52:51|C||PMC|95|P|P|B211|2026-07-31|6-month PM. Filters, O2 sensor. Leak and volume tests pass at 3 settings.
W0058227|0|WC001487|PM|4|2026-01-05 06:00:00|2026-01-13 14:48:12|C||NAR|50|F|P|B211||6-month PM. Pressure reads 1.6 cmH2O high at 10. CM W0058402 opened.
W0058296|2|WC003494|CM|2|2026-01-06 09:14:04|2026-01-13 13:26:51|C|OCC|RPL|130||P|B204||Came back with same occlusion alarm. Force sensor replaced and calibrated. 3 occlusion tests pass at 20, 35 and 60 mL.
W0058334|0|WC007601|CM|2|2026-01-08 12:48:51|2026-01-13 11:56:51|C|BAT|RPL|45||P|B204||Battery under 1 hr at 25 mL/hr. Replaced pack, full charge and discharge test done.
W0058369|0|WC006110|CM|3|2026-01-12 11:20:59|2026-01-13 08:35:26|X||CNL|0|||B207||Duplicate of W0058366.
W0058377|0|WC005977|CM|2|2026-01-12 15:33:54|2026-01-13 09:12:45|C|HSE|RPL|15|||B207||NIBP hose cracked at connector. Hose replaced on unit.
W0058381|0|WC008024|CM|1|2026-01-13 07:50:32|2026-01-13 09:58:49|C|USR|NAR|25|||B203||Reported as locked out. Wrong door code in use on unit. Reviewed with charge RN. Pump tested ok.
W0058392|0|WC007001|II|4|2026-01-12 13:10:26|2026-01-13 07:31:54|C||INS|60||P|B211||Incoming inspection, new unit. Scale checked at 200 and 500 lb. Put into service.
```
