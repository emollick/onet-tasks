# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LO-014\_Loaner\_Set\_Processing\_RevF.docx

[Open the file](inputs/LO-014_Loaner_Set_Processing_RevF.docx) · Word document, 125 KB

#### LO-014 Loaner Set Processing

| **Revision** | **Date**   | **Change**                                                                          | **Approved** |
|--------------|------------|-------------------------------------------------------------------------------------|--------------|
| D            | 05/2019    | New dock location                                                                   | S. Howard    |
| E            | 10/2021    | LoanerDesk portal replaces faxed requests                                           | S. Howard    |
| F            | 03/06/2023 | Usage reconciliation moved ahead of implant replenishment; return totes re-labelled | S. Howard    |

##### 1 Purpose

This procedure sets out how loaner sets are requested, shipped, returned, processed and made available again.

##### 2 Scope

All sets in inventory organization LOANER-POOL. Consigned sets held at hospitals are covered by LO-022. Sterile-packed joint implants ship separately under DC-007 and are not part of a loaner set.

##### 3 Definitions

Class A set: instruments only.

Class B set: instruments and an implant caddy of plates and screws.

READY: the set is clean, complete and ready for use, and can be allocated to the next request.

Business day: Monday to Friday, except company holidays.

##### 4 References

21 CFR Part 820, Quality System Regulation, sections 820.80 (acceptance activities), 820.86 (acceptance status), 820.140 (handling) and 820.160 (distribution).

ISO 13485:2016.

LO-022 Consigned Sets. QP-031 Control of Nonconforming Product. QP-044 Temporary Deviations.

##### 5 Responsibilities

| **Position**                      | **Responsible for**                                           |
|-----------------------------------|---------------------------------------------------------------|
| Loaner Coordinator                | Bookings and allocation                                       |
| Shipping Technician               | Pick, pack, outbound check, hand-over to carrier              |
| Receiving Technician              | Receipt and decontamination tag check                         |
| Decontamination Technician        | Washing and disinfection; scan of each load as it is unloaded |
| Inspection and Kitting Technician | Count, inspection, assembly                                   |
| Usage Reconciliation Specialist   | Usage and invoicing                                           |
| Inventory Control Specialist      | Replacement instruments and implant replenishment             |
| Quality Release Inspector         | Final verification and release                                |
| Loaner Operations Supervisor      | Daily running of the area; training                           |

##### 6 Procedure

**6.1 Request and allocation**

Hospitals enter requests in LoanerDesk. Requests received by 14:00 ship the same business day when a set is READY.

The Loaner Coordinator confirms the allocation and resolves conflicts by date of surgery.

**6.2 Pick, pack and dispatch**

The Shipping Technician picks the set, checks the tray count against the booking, seals the totes and encloses a return label, a blank usage record and a decontamination tag.

Totes are handed to Ridgeline at the afternoon collection.

**6.3 Return**

The hospital decontaminates the set after use, completes the decontamination tag and books the collection. All returns travel by Ridgeline under the enclosed label.

**6.4 Receipt**

The Receiving Technician scans the booking at Dock 3, checks the number of totes and checks the tag. Totes without a completed tag are quarantined and the Loaner Operations Supervisor calls the hospital.

**6.5 Decontamination**

Trays are opened, sorted and run through washer W1 or W2 on program INSTR-STD. A load that aborts is run again in full.

The technician scans each set at the unload side when its load is complete (event 320).

**6.6 Inspection and count**

The Inspection and Kitting Technician counts every instrument, checks function and wear, and records the implants missing from the caddy on the count sheet.

If an instrument is missing or damaged, Inventory Control repairs or replaces it and the set is inspected again.

**6.7 Usage reconciliation**

When the inspection count is complete, the Usage Reconciliation Specialist compares it with the usage record sent by the hospital. Differences are settled with the hospital before replenishment.

**6.8 Implant replenishment**

Class B only. When usage is reconciled, the Inventory Control Specialist picks implants and fills the caddy to par. Lot numbers are recorded.

**6.9 Assembly and release**

The Inspection and Kitting Technician brings trays and caddy together and completes the set.

The Quality Release Inspector verifies the set against the count sheet and releases it in TraceQ. The inspector who releases a set must not have inspected or assembled it.

Release sets the status READY.

##### 7 Turnaround standard

Class A and Class B sets are READY within two business days of receipt at Dock 3.

##### 8 Records

Meridian transaction history, WashTrack load log, count sheets (retained in TraceQ for seven years), usage records.

##### Appendix 1 Process flow

(picture)

## Loaner\_roster\_and\_user\_IDs.xlsx

[Open the file](inputs/Loaner_roster_and_user_IDs.xlsx) · Excel workbook, 8 KB

**Sheet: Roster**

| Loaner Operations and support: roster with system user IDs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| HR extract 01/30/2026. User IDs are issued to one person and cover Meridian and TraceQ. |   |   |   |   |   |   |   |
| Employee no. | Position | Shift | Hours | User ID | Start date | End date | Reports to |
| 20643 | Loaner Operations Supervisor | 1st | 06:00-14:30 | tsv01 | 2017-10-13 |   | Director, Distribution |
| 20664 | Second Shift Lead | 2nd | 14:30-23:00 | tsv02 | 2019-03-15 |   | Loaner Operations Supervisor |
| 20809 | Loaner Coordinator | Day | 07:00-17:00 | tlc04 | 2020-06-23 |   | Customer Service Manager |
| 20941 | Loaner Coordinator | Day | 07:00-17:00 | tlc07 | 2022-02-02 |   | Customer Service Manager |
| 21055 | Loaner Coordinator | Day | 07:00-17:00 | tlc09 | 2016-02-18 |   | Customer Service Manager |
| 21224 | Receiving Technician | 1st | 06:00-14:30 | trc12 | 2018-02-10 |   | Loaner Operations Supervisor |
| 21335 | Receiving Technician | 1st | 06:00-14:30 | trc15 | 2023-07-28 |   | Loaner Operations Supervisor |
| 21548 | Decontamination Lead | 1st | 06:00-14:30 | tld01 | 2024-12-17 |   | Loaner Operations Supervisor |
| 21630 | Decontamination Lead | 2nd | 14:30-23:00 | tld02 | 2024-11-09 |   | Second Shift Lead |
| 21718 | Decontamination Technician | 1st | 06:00-14:30 | tdc21 | 2019-12-08 |   | Decontamination Lead |
| 21771 | Decontamination Technician | 1st | 06:00-14:30 | tdc23 | 2015-08-08 |   | Decontamination Lead |
| 21899 | Decontamination Technician | 1st | 06:00-14:30 | tdc24 | 2024-05-26 |   | Decontamination Lead |
| 22092 | Decontamination Technician | 2nd | 14:30-23:00 | tdc26 | 2016-08-01 | 2025-08-15 | Decontamination Lead |
| 22100 | Decontamination Technician | 2nd | 14:30-23:00 | tdc27 | 2020-02-20 |   | Decontamination Lead |
| 22234 | Decontamination Technician | 2nd | 14:30-23:00 | tdc28 | 2023-05-08 |   | Decontamination Lead |
| 22259 | Inspection and Kitting Technician | 1st | 06:00-14:30 | tkt31 | 2016-06-27 |   | Loaner Operations Supervisor |
| 22358 | Inspection and Kitting Technician | 1st | 06:00-14:30 | tkt33 | 2023-02-27 |   | Loaner Operations Supervisor |
| 22471 | Inspection and Kitting Technician | 1st | 06:00-14:30 | tkt36 | 2016-06-20 |   | Loaner Operations Supervisor |
| 22542 | Inspection and Kitting Technician | 1st | 06:00-14:30 | tkt38 | 2022-01-21 |   | Loaner Operations Supervisor |
| 22662 | Inspection and Kitting Technician | 2nd | 14:30-23:00 | tkt41 | 2024-06-17 |   | Second Shift Lead |
| 22798 | Inspection and Kitting Technician | 2nd | 14:30-23:00 | tkt42 | 2015-12-25 |   | Second Shift Lead |
| 23011 | Inspection and Kitting Technician | 2nd | 14:30-23:00 | tkt45 | 2016-05-23 |   | Second Shift Lead |
| 23210 | Quality Release Inspector | 1st | 06:00-14:30 | tqr11 | 2023-08-25 |   | Quality Engineer |
| 23361 | Quality Release Inspector | 1st | 06:00-14:30 | tqr14 | 2015-07-22 |   | Quality Engineer |
| 23393 | Quality Release Inspector | 2nd | 14:30-23:00 | tqr22 | 2016-09-12 | 2025-12-12 | Quality Engineer |
| 23593 | Usage Reconciliation Specialist | Day | 07:00-16:00 | tus51 | 2022-10-01 |   | Customer Service Manager |
| 23761 | Usage Reconciliation Specialist | Day | 07:00-16:00 | tus53 | 2022-12-09 |   | Customer Service Manager |
| 23977 | Inventory Control Specialist | 1st | 06:00-14:30 | tic61 | 2023-06-17 |   | Loaner Operations Supervisor |
| 24158 | Inventory Control Specialist | 1st | 06:00-14:30 | tic62 | 2020-03-09 |   | Loaner Operations Supervisor |
| 24179 | Shipping Technician | Day | 08:30-17:00 | tsh71 | 2023-09-21 |   | Loaner Operations Supervisor |
| 24229 | Shipping Technician | Day | 08:30-17:00 | tsh72 | 2019-07-12 |   | Loaner Operations Supervisor |
| 24273 | Quality Engineer | Day | 08:00-17:00 | tqe03 | 2018-01-09 |   | Vice President, Quality |
| 24342 | Systems Analyst, Supply Chain | Day | 08:00-17:00 | tsa06 | 2014-04-04 |   | Director, Distribution |

**Sheet: Position duties**

| Position | Duties from the job description | Job description dated |
|---|---|---|
| Loaner Coordinator | Confirms bookings, resolves allocation conflicts, answers hospitals and sales representatives. | 02/2023 |
| Receiving Technician | Receives returned totes, checks the decontamination tag, matches tote count to booking, moves totes to decontamination. | 02/2023 |
| Decontamination Technician | Opens totes in protective equipment, loads and unloads W1 and W2, hands clean trays to kitting. | 08/2022 |
| Decontamination Lead | Runs the decontamination area on the shift, assigns loads, closes the area's records. | 08/2022 |
| Inspection and Kitting Technician | Counts and inspects instruments, records missing or damaged items, assembles the set. | 02/2023 |
| Inventory Control Specialist | Replenishes implant caddies to par, supplies replacement instruments, raises shortages on the plant. | 02/2023 |
| Usage Reconciliation Specialist | Keys usage records, matches implants used to the booking, passes usage to invoicing. | 05/2021 |
| Quality Release Inspector | Verifies each completed set against its count sheet and releases it in TraceQ. | 02/2023 |
| Shipping Technician | Picks, packs and checks outbound sets, books the carrier, hands over at collection. | 02/2023 |
| Field Sales Representative | Supports surgery at the hospital, completes the usage record with the circulating nurse. | 01/2024 |

## Loaner\_set\_master.xlsx

[Open the file](inputs/Loaner_set_master.xlsx) · Excel workbook, 11 KB

**Sheet: Loaner pool**

| Set serial | Family | Description | Set class | Trays | Instruments per set | Implants per set at par | Implant caddy | In service | Inventory org |
|---|---|---|---|---|---|---|---|---|---|
| TK-100-01 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2017-01-10 | LOANER-POOL |
| TK-100-02 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2020-03-10 | LOANER-POOL |
| TK-100-03 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2018-05-20 | LOANER-POOL |
| TK-100-04 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2020-02-08 | LOANER-POOL |
| TK-100-05 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2022-04-17 | LOANER-POOL |
| TK-100-06 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2017-07-23 | LOANER-POOL |
| TK-100-07 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2023-11-22 | LOANER-POOL |
| TK-100-08 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2020-05-13 | LOANER-POOL |
| TK-100-09 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2019-07-08 | LOANER-POOL |
| TK-100-10 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2023-11-16 | LOANER-POOL |
| TK-100-11 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2022-04-21 | LOANER-POOL |
| TK-100-12 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2017-09-14 | LOANER-POOL |
| TK-100-13 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2018-01-12 | LOANER-POOL |
| TK-100-14 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2022-05-28 | LOANER-POOL |
| TK-100-15 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2019-03-27 | LOANER-POOL |
| TK-100-16 | TK-100 | Total knee instrumentation, primary | A | 3 | 64 | 0 | N | 2023-02-18 | LOANER-POOL |
| TH-120-01 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2020-03-03 | LOANER-POOL |
| TH-120-02 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2018-07-19 | LOANER-POOL |
| TH-120-03 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2018-07-02 | LOANER-POOL |
| TH-120-04 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2023-07-03 | LOANER-POOL |
| TH-120-05 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2023-10-09 | LOANER-POOL |
| TH-120-06 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2022-07-21 | LOANER-POOL |
| TH-120-07 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2023-02-21 | LOANER-POOL |
| TH-120-08 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2023-12-25 | LOANER-POOL |
| TH-120-09 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2017-11-26 | LOANER-POOL |
| TH-120-10 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2024-06-25 | LOANER-POOL |
| TH-120-11 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2020-02-02 | LOANER-POOL |
| TH-120-12 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2024-12-17 | LOANER-POOL |
| TH-120-13 | TH-120 | Total hip broach and reamer | A | 3 | 58 | 0 | N | 2017-02-23 | LOANER-POOL |
| SH-140-01 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2024-07-26 | LOANER-POOL |
| SH-140-02 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2024-11-11 | LOANER-POOL |
| SH-140-03 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2024-01-27 | LOANER-POOL |
| SH-140-04 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2021-04-21 | LOANER-POOL |
| SH-140-05 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2021-07-09 | LOANER-POOL |
| SH-140-06 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2023-01-19 | LOANER-POOL |
| SH-140-07 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2024-01-23 | LOANER-POOL |
| SH-140-08 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2022-04-14 | LOANER-POOL |
| SH-140-09 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2022-10-21 | LOANER-POOL |
| SH-140-10 | SH-140 | Shoulder glenoid preparation | A | 2 | 41 | 0 | N | 2018-10-14 | LOANER-POOL |
| PT-160-01 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2018-01-26 | LOANER-POOL |
| PT-160-02 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2018-09-10 | LOANER-POOL |
| PT-160-03 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2022-06-03 | LOANER-POOL |
| PT-160-04 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2022-09-28 | LOANER-POOL |
| PT-160-05 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2020-08-26 | LOANER-POOL |
| PT-160-06 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2017-12-03 | LOANER-POOL |
| PT-160-07 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2019-12-24 | LOANER-POOL |
| PT-160-08 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2018-10-01 | LOANER-POOL |
| PT-160-09 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2017-12-05 | LOANER-POOL |
| PT-160-10 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2020-01-04 | LOANER-POOL |
| PT-160-11 | PT-160 | Power tool and saw set | A | 2 | 17 | 0 | N | 2019-03-02 | LOANER-POOL |
| SF-300-01 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2023-03-14 | LOANER-POOL |
| SF-300-02 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2022-12-20 | LOANER-POOL |
| SF-300-03 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2021-01-21 | LOANER-POOL |
| SF-300-04 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2023-12-11 | LOANER-POOL |
| SF-300-05 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2019-11-23 | LOANER-POOL |
| SF-300-06 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2019-08-14 | LOANER-POOL |
| SF-300-07 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2020-07-27 | LOANER-POOL |
| SF-300-08 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2024-11-08 | LOANER-POOL |
| SF-300-09 | SF-300 | Small fragment plate and screw | B | 5 | 38 | 164 | Y | 2021-07-27 | LOANER-POOL |

… (65 more rows in the original file)

## Meridian\_loaner\_txn\_export\_2025-09-02\_2026-01-30.csv

[Open the file](inputs/Meridian_loaner_txn_export_2025-09-02_2026-01-30.csv) · CSV table, 811 KB

| TXN\_ID | BOOKING\_NO | SET\_SERIAL | EVENT\_CODE | POSTED\_AT | USER\_ID | TERMINAL | REMARK |
|---|---|---|---|---|---|---|---|
| 58120342 | LB-40215 | DR-320-11 | 110 | 2025-09-02T14:55:14Z | PORTAL | LDESK | SCHED |
| 58120345 | LB-40215 | DR-320-11 | 120 | 2025-09-02T15:02:25Z | IFJOB02 | SYS |   |
| 58120354 | LB-40222 | TK-100-15 | 110 | 2025-09-02T17:10:51Z | PORTAL | LDESK | SCHED |
| 58120356 | LB-40222 | TK-100-15 | 120 | 2025-09-02T18:05:40Z | IFJOB02 | SYS |   |
| 58120363 | LB-40216 | PT-160-06 | 110 | 2025-09-02T20:18:05Z | PORTAL | LDESK | SCHED |
| 58120365 | LB-40213 | DR-320-07 | 110 | 2025-09-02T20:37:04Z | PORTAL | LDESK | SCHED |
| 58120370 | LB-40213 | DR-320-07 | 120 | 2025-09-02T21:02:02Z | IFJOB02 | SYS |   |
| 58120374 | LB-40216 | PT-160-06 | 120 | 2025-09-02T21:02:22Z | IFJOB02 | SYS |   |
| 58120378 | LB-40239 | SF-300-01 | 110 | 2025-09-04T15:09:26Z | PORTAL | LDESK | NOW |
| 58120385 | LB-40222 | TK-100-15 | 130 | 2025-09-04T16:12:46Z | tsh72 | SHIP-01 |   |
| 58120387 | LB-40248 | SH-140-07 | 110 | 2025-09-04T16:25:44Z | PORTAL | LDESK | NOW |
| 58120392 | LB-40222 | TK-100-15 | 140 | 2025-09-04T16:42:35Z | tsh72 | SHIP-02 |   |
| 58120396 | LB-40219 | TH-120-11 | 110 | 2025-09-04T17:31:21Z | PORTAL | LDESK | NOW |
| 58120403 | LB-40254 | TH-120-07 | 110 | 2025-09-04T17:48:41Z | PORTAL | LDESK | NOW |
| 58120408 | LB-40239 | SF-300-01 | 120 | 2025-09-04T18:01:37Z | IFJOB02 | SYS |   |
| 58120414 | LB-40219 | TH-120-11 | 120 | 2025-09-04T18:04:42Z | IFJOB02 | SYS |   |
| 58120415 | LB-40254 | TH-120-07 | 120 | 2025-09-04T18:05:07Z | IFJOB02 | SYS |   |
| 58120419 | LB-40248 | SH-140-07 | 120 | 2025-09-04T18:05:38Z | IFJOB02 | SYS |   |
| 58120420 | LB-40219 | TH-120-11 | 130 | 2025-09-04T18:49:10Z | tsh72 | SHIP-01 |   |
| 58120427 | LB-40239 | SF-300-01 | 130 | 2025-09-04T18:51:18Z | tsh72 | SHIP-01 |   |
| 58120428 | LB-40254 | TH-120-07 | 130 | 2025-09-04T18:56:24Z | tsh72 | SHIP-01 |   |
| 58120435 | LB-40248 | SH-140-07 | 130 | 2025-09-04T18:59:30Z | tsh72 | SHIP-01 |   |
| 58120443 | LB-40239 | SF-300-01 | 140 | 2025-09-04T19:30:54Z | tsh72 | SHIP-02 |   |
| 58120446 | LB-40248 | SH-140-07 | 140 | 2025-09-04T19:38:39Z | tsh72 | SHIP-02 |   |
| 58120447 | LB-40252 | TH-120-05 | 110 | 2025-09-04T19:46:19Z | PORTAL | LDESK | NOW |
| 58120451 | LB-40219 | TH-120-11 | 140 | 2025-09-04T20:14:41Z | tsh72 | SHIP-02 |   |
| 58120458 | LB-40254 | TH-120-07 | 140 | 2025-09-04T20:16:20Z | tsh72 | SHIP-02 |   |
| 58120460 | LB-40252 | TH-120-05 | 120 | 2025-09-04T21:01:25Z | IFJOB02 | SYS |   |
| 58120461 | LB-40248 | SH-140-07 | 150 | 2025-09-04T22:32:55Z | tsh72 | SHIP-02 |   |
| 58120463 | LB-40254 | TH-120-07 | 150 | 2025-09-04T22:35:13Z | tsh72 | SHIP-02 |   |
| 58120467 | LB-40222 | TK-100-15 | 150 | 2025-09-04T22:52:29Z | tsh72 | SHIP-02 |   |
| 58120471 | LB-40219 | TH-120-11 | 150 | 2025-09-04T22:58:53Z | tsh72 | SHIP-02 |   |
| 58120477 | LB-40239 | SF-300-01 | 150 | 2025-09-04T22:59:14Z | tsh72 | SHIP-02 |   |
| 58120478 | LB-40252 | TH-120-05 | 130 | 2025-09-05T13:31:06Z | tsh71 | SHIP-01 |   |
| 58120480 | LB-40252 | TH-120-05 | 140 | 2025-09-05T15:05:20Z | tsh71 | SHIP-02 |   |
| 58120483 | LB-40263 | SH-140-06 | 110 | 2025-09-05T16:19:51Z | PORTAL | LDESK | SCHED |
| 58120492 | LB-40236 | PH-340-12 | 110 | 2025-09-05T16:34:31Z | PORTAL | LDESK | NOW |
| 58120493 | LB-40246 | SF-300-12 | 110 | 2025-09-05T17:43:13Z | PORTAL | LDESK | NOW |
| 58120502 | LB-40263 | SH-140-06 | 120 | 2025-09-05T18:02:36Z | IFJOB02 | SYS |   |
| 58120504 | LB-40236 | PH-340-12 | 120 | 2025-09-05T18:02:42Z | IFJOB02 | SYS |   |
| 58120512 | LB-40246 | SF-300-12 | 120 | 2025-09-05T18:05:18Z | IFJOB02 | SYS |   |
| 58120521 | LB-40242 | SF-300-10 | 110 | 2025-09-05T18:27:21Z | PORTAL | LDESK | NOW |
| 58120525 | LB-40236 | PH-340-12 | 130 | 2025-09-05T18:43:59Z | tsh72 | SHIP-01 |   |
| 58120532 | LB-40246 | SF-300-12 | 130 | 2025-09-05T18:47:30Z | tsh72 | SHIP-01 |   |
| 58120534 | LB-40246 | SF-300-12 | 140 | 2025-09-05T19:38:27Z | tsh72 | SHIP-02 |   |
| 58120541 | LB-40236 | PH-340-12 | 140 | 2025-09-05T19:45:16Z | tsh72 | SHIP-02 |   |
| 58120545 | LB-40270 | TK-100-03 | 110 | 2025-09-05T20:44:05Z | PORTAL | LDESK | SCHED |
| 58120547 | LB-40242 | SF-300-10 | 120 | 2025-09-05T21:01:39Z | IFJOB02 | SYS |   |
| 58120550 | LB-40270 | TK-100-03 | 120 | 2025-09-05T21:05:10Z | IFJOB02 | SYS |   |
| 58120553 | LB-40236 | PH-340-12 | 150 | 2025-09-05T22:28:12Z | tsh72 | SHIP-02 |   |
| 58120554 | LB-40252 | TH-120-05 | 150 | 2025-09-05T22:49:25Z | tsh71 | SHIP-02 |   |
| 58120555 | LB-40246 | SF-300-12 | 150 | 2025-09-05T22:54:10Z | tsh72 | SHIP-02 |   |
| 58120560 | LB-40248 | SH-140-07 | 160 | 2025-09-06T08:04:19Z | IFJOB05 | SYS |   |
| 58120569 | LB-40219 | TH-120-11 | 160 | 2025-09-06T08:06:47Z | IFJOB05 | SYS |   |
| 58120572 | LB-40222 | TK-100-15 | 160 | 2025-09-06T08:08:59Z | IFJOB05 | SYS |   |
| 58120577 | LB-40242 | SF-300-10 | 130 | 2025-09-08T12:37:06Z | tsh71 | SHIP-01 |   |
| 58120578 | LB-40242 | SF-300-10 | 140 | 2025-09-08T13:20:22Z | tsh71 | SHIP-02 |   |
| 58120580 | LB-40309 | DR-320-13 | 110 | 2025-09-08T13:30:58Z | PORTAL | LDESK | NOW |
| 58120587 | LB-40258 | PT-160-08 | 110 | 2025-09-08T15:03:03Z | PORTAL | LDESK | NOW |

… (11,782 more rows in the original file)

## QA-BCH-2024-03\_Quality\_Agreement.pdf

[Open the file](inputs/QA-BCH-2024-03_Quality_Agreement.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Quality Agreement QA-BCH-2024-03
Page 1
Quality Agreement QA-BCH-2024-03
between Tollgate Orthopaedics, Inc., 2280 South Delong Street, Salt Lake City, Utah ("Supplier") and
Bonneville Crossing Health, 610 East Harmon Avenue, Salt Lake City, Utah ("Customer"). Effective July 1,
2024. Term: three years.
1. Purpose
1.1 This Agreement sets out the quality responsibilities of the parties for loaned instrument sets ("Sets")
supplied to the Facilities in Schedule 1. Prices and liability are governed by the Master Supply Agreement
MSA-2024-117.
2. Definitions
2.1 "Process" means the sequence of activities by which Supplier receives a request for, ships, recovers,
prepares and releases a Set.
2.2 "Release" means the recorded decision that a Set is complete, clean and acceptable for dispatch.
2.3 Terms of time are defined in Schedule 3.
3. Supply of Sets
3.1 Supplier shall provide current instructions for use with each Set.
3.2 Each Set shall be delivered to the Facility no later than the arrival limit in Schedule 3.
3.3 Supplier shall enclose a usage record with each Class B Set. The Facility shall complete the record and
return it to Supplier.
4. Process description
4.1 At Customer's request, not more than once in each contract year, Supplier shall provide a written
description of the Process within ten Business Days.
4.2 The description shall set out the Process as performed at the date of issue: each activity and its sequence;
the position responsible; the record made and the system holding it; the times defined in Schedule 3; and the
regulations and recognized standards that apply to the Process, in their editions in force at the date of issue.
4.3 Customer may include the description in its own policies and provide it to its accrediting bodies.
5. Records
5.1 Supplier shall keep records sufficient to show, for each Set returned, the decontamination cycle, the
inspection result, the implants replenished by lot, and the person who made the Release.
5.2 Records shall be available to Customer on audit, on fifteen Business Days' notice.
6. Changes
6.1 Supplier may improve the Process from time to time.
6.2 Supplier shall give Customer at least thirty days' written notice before changing the sequence of, or the
position responsible for, decontamination, inspection, implant replenishment or Release.
6.3 Notice is given to Customer's Director, Perioperative Supply Chain.

--- page 2 of 3 ---
Quality Agreement QA-BCH-2024-03
Page 2
7. Release
7.1 Each Set shall be released by a member of Supplier's quality staff who did not inspect or assemble it.
7.2 Where Supplier confirms that a Set delivered to a Facility was not released in accordance with 7.1, it
shall tell Customer in writing within five Business Days.
8. Complaints and field actions
8.1 Customer shall report suspected device malfunctions to Supplier within two Business Days. Supplier
shall acknowledge each report within one Business Day.
8.2 Each party remains responsible for its own reports to the Food and Drug Administration.
9. Confidentiality
9.1 Documents exchanged under this Agreement shall not name or otherwise identify Supplier's other
customers.
9.2 Documents exchanged under this Agreement shall refer to staff by position. They shall not show
employee names or system user identifiers, except for the signatories and the contacts named in 6.3 and
10.1.
10. General
10.1 Supplier's contact is its Senior Manager, Field Inventory Operations.
10.2 This Agreement is amended only in writing signed by both parties.
For Tollgate Orthopaedics, Inc.
For Bonneville Crossing Health
Sharon Howard
Debra Richards
Vice President, Quality
Director, Perioperative Supply Chain
Signed June 18, 2024
Signed June 21, 2024

--- page 3 of 3 ---
Quality Agreement QA-BCH-2024-03
Page 3
Schedule 1: Facilities
Account site
Facility
City
BCH-SLC
Bonneville Crossing Medical Center
Salt Lake City
BCH-OGD
Ogden Bench Hospital
Ogden
BCH-LGN
Cache Junction Hospital
Logan
BCH-STG
Dixie Mesa Hospital
St. George
Schedule 2: Set classes
Class
Contents
A
Instruments only: joint replacement instrumentation, power tools
B
Instruments with an implant caddy of plates and screws: small fragment, distal radius,
proximal humerus, foot and ankle, pelvic
Schedule 3: Terms of time
S3.1 Business Day: Monday to Friday, except New Year's Day, Memorial Day, Independence Day, Pioneer
Day (July 24), Labor Day, Thanksgiving Day and the day after, and Christmas Day.
S3.2 Times are counted in Business Days after the starting day. The starting day is day 0. A Set that
completes a stage on the starting day has a time of 0.
S3.3 Request to dispatch: from the Facility's request for shipment on the next available collection to
hand-over to the carrier.
S3.4 Outbound transit: from hand-over to the carrier to delivery at the Facility. Return transit: from
collection at the Facility to delivery at Supplier's dock. Transit is stated for each Facility.
S3.5 Turnaround: from delivery at Supplier's dock to READY status. Where a Set is returned without the
carrier, Turnaround starts when Supplier records its receipt. Turnaround is stated for each Set class and is
measured across Supplier's whole loaner pool, since any Set may be assigned to Customer.
S3.6 Typical time: the fewest Business Days within which at least half of the Sets entering a stage complete
it. Nine-in-ten time: the fewest Business Days within which at least nine of every ten Sets entering a stage
complete it.
S3.7 Planning dates: nine-in-ten times of successive stages are added. A Set that becomes READY on one
Business Day is planned for dispatch on the next.
S3.8 Arrival limit: two full Business Days shall fall between the day of delivery and the day of surgery.
Neither the day of delivery nor the day of surgery is counted.
```

## RE\_Loaner\_replenishment\_change\_go-live\_Monday.eml

[Open the file](inputs/RE_Loaner_replenishment_change_go-live_Monday.eml) · email, 2 KB

```
From: Soo-ah Perez <s.perez@tollgateortho.com>
To: Marcus Rivera <m.rivera@tollgateortho.com>, Keisha Bishop <k.bishop@tollgateortho.com>, Stephanie Burke <s.burke@tollgateortho.com>, Dwight Choi <d.choi@tollgateortho.com>
Cc: Sharon Howard <s.howard@tollgateortho.com>, Judy Tanaka <j.tanaka@tollgateortho.com>
Date: Fri, 14 Nov 2025 16:22:08 -0700
Subject: RE: Loaner replenishment change: go-live Monday

All,

DEV-25-118 was approved this afternoon. It takes effect with sets received on Monday, November 17.

What changes, Class B only:
- Usage reconciliation starts when the usage record reaches us. It no longer waits for the inspection count.
- Inventory Control fills the caddy as soon as usage is reconciled and the caddy is back from the washer.
- Trays and caddy meet at final assembly. Kitting compares the inspection count with the usage record there and stops the set if they disagree.

What does not change: receipt, decontamination, inspection, final assembly and release. Class A is not affected.

The deviation runs for 90 days from go-live or until LO-014 Rev G is effective, whichever comes first. Training sign-offs are in TraceQ; Marcus and Keisha, please see that your teams complete them before their first shift on Monday.

Stephanie, on your question: I would rather send the hospitals one notice when Rev G is out than two notices now.

Soo-ah Perez
Quality Engineer
Tollgate Orthopaedics, Inc.

-----Original Message-----
From: Stephanie Burke
Sent: Thursday, November 13, 2025 10:41 AM
To: Soo-ah Perez; Marcus Rivera
Cc: Judy Tanaka
Subject: Loaner replenishment change: go-live Monday

Soo-ah, Marcus,

The coordinators are glad of this. Usage records have been sitting for days in our queue behind the inspection count, and the sets sit with them.

Do we need to tell the hospitals anything before Monday? I have review calls with two of them next week.

Stephanie Burke
Customer Service Manager
```

## Ridgeline\_shipment\_history.xlsx

[Open the file](inputs/Ridgeline_shipment_history.xlsx) · Excel workbook, 103 KB

**Sheet: Shipments**

| Ridgeline Freight &amp; Courier: account 40-7719 shipment history |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pickups 09/02/2025 to 01/30/2026. Times are local at the place of scan. Run 01/31/2026. |   |   |   |   |   |   |   |   |   |   |   |
| Tracking no. | Service | Shipper reference | Set serial | Leg | Account site | Ship from | Ship to | Tendered | Delivered | Pieces | Status |
| RL772415318 | GRD-EXT | LB-40254 | TH-120-07 | OUT | SWM-RKS | Tollgate Orthopaedics, Dock 3 | Sweetwater Mesa Hospital, Rock Springs, WY | 2025-09-04 16:30 | 2025-09-08 09:19 | 3 | DELIVERED |
| RL772413480 | GRD-REG | LB-40248 | SH-140-07 | OUT | BCH-OGD | Tollgate Orthopaedics, Dock 3 | Ogden Bench Hospital, Ogden, UT | 2025-09-04 16:31 | 2025-09-05 09:11 | 2 | DELIVERED |
| RL772404039 | GRD-REG | LB-40222 | TK-100-15 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-04 16:46 | 2025-09-05 12:54 | 3 | DELIVERED |
| RL772410369 | GRD-EXT | LB-40239 | SF-300-01 | OUT | SWM-RKS | Tollgate Orthopaedics, Dock 3 | Sweetwater Mesa Hospital, Rock Springs, WY | 2025-09-04 16:52 | 2025-09-08 11:37 | 5 | DELIVERED |
| RL772403485 | GRD-REG | LB-40219 | TH-120-11 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-04 16:53 | 2025-09-05 10:50 | 3 | DELIVERED |
| RL772408994 | GRD-REG | LB-40236 | PH-340-12 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-05 16:26 | 2025-09-08 11:14 | 5 | DELIVERED |
| RL772413651 | GRD-EXT | LB-40252 | TH-120-05 | OUT | SWM-RKS | Tollgate Orthopaedics, Dock 3 | Sweetwater Mesa Hospital, Rock Springs, WY | 2025-09-05 16:42 | 2025-09-08 10:55 | 3 | DELIVERED |
| RL772412731 | GRD-REG | LB-40246 | SF-300-12 | OUT | SPO-SLC | Tollgate Orthopaedics, Dock 3 | Sugar Pine Orthopaedic Surgery Center, Salt Lake City, UT | 2025-09-05 16:47 | 2025-09-08 14:26 | 5 | DELIVERED |
| RL772423223 | GRD-REG | LB-40266 | TH-120-06 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-08 16:30 | 2025-09-09 12:33 | 3 | DELIVERED |
| RL772417282 | GRD-REG | LB-40258 | PT-160-08 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-08 16:31 | 2025-09-09 14:04 | 2 | DELIVERED |
| RL772426363 | GRD-REG | LB-40275 | DR-320-03 | OUT | BCH-OGD | Tollgate Orthopaedics, Dock 3 | Ogden Bench Hospital, Ogden, UT | 2025-09-08 16:35 | 2025-09-10 11:36 | 4 | DELIVERED |
| RL772441346 | GRD-REG | LB-40311 | PH-340-11 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-08 16:42 | 2025-09-10 10:21 | 5 | DELIVERED |
| RL772440094 | GRD-EXT | LB-40309 | DR-320-13 | OUT | CBH-ELK | Tollgate Orthopaedics, Dock 3 | Copper Basin Community Hospital, Elko, NV | 2025-09-08 16:50 | 2025-09-10 13:52 | 4 | DELIVERED |
| RL772411592 | GRD-REG | LB-40242 | SF-300-10 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-08 16:52 | 2025-09-09 14:08 | 5 | DELIVERED |
| RL772446754 | GRD-REG | LB-40328 | FA-360-07 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-09 16:25 | 2025-09-10 12:12 | 6 | DELIVERED |
| RL772443702 | GRD-REG | LB-40323 | TK-100-13 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-09 16:25 | 2025-09-10 12:22 | 3 | DELIVERED |
| RL772450439 | GRD-EXT | LB-40336 | SF-300-02 | OUT | SRM-IDF | Tollgate Orthopaedics, Dock 3 | Snake Plain Memorial, Idaho Falls, ID | 2025-09-09 16:36 | 2025-09-11 12:30 | 5 | DELIVERED |
| RL772437846 | GRD-REG | LB-40302 | SF-300-07 | OUT | BCH-OGD | Tollgate Orthopaedics, Dock 3 | Ogden Bench Hospital, Ogden, UT | 2025-09-09 16:37 | 2025-09-10 12:52 | 5 | DELIVERED |
| RL772408610 | GRD-EXT | LB-40233 | PH-340-09 | OUT | SWM-RKS | Tollgate Orthopaedics, Dock 3 | Sweetwater Mesa Hospital, Rock Springs, WY | 2025-09-09 16:38 | 2025-09-11 12:13 | 5 | DELIVERED |
| RL772445924 | GRD-EXT | LB-40325 | FA-360-01 | OUT | SRM-IDF | Tollgate Orthopaedics, Dock 3 | Snake Plain Memorial, Idaho Falls, ID | 2025-09-09 16:39 | 2025-09-11 11:58 | 6 | DELIVERED |
| RL772416496 | GRD-REG | LB-40257 | FA-360-11 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-09 16:41 | 2025-09-10 14:24 | 6 | DELIVERED |
| RL772435550 | GRD-EXT | LB-40299 | FA-360-15 | OUT | SRM-IDF | Tollgate Orthopaedics, Dock 3 | Snake Plain Memorial, Idaho Falls, ID | 2025-09-09 16:42 | 2025-09-11 09:49 | 6 | DELIVERED |
| RL772404652 | GRD-REG | LB-40224 | PH-340-04 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-09 16:50 | 2025-09-10 13:07 | 5 | DELIVERED |
| RL772402193 | GRD-EXT | LB-40215 | DR-320-11 | OUT | PNH-POC | Tollgate Orthopaedics, Dock 3 | Portneuf Bench Hospital, Pocatello, ID | 2025-09-10 16:24 | 2025-09-12 11:37 | 4 | DELIVERED |
| RL772402435 | GRD-REG | LB-40216 | PT-160-06 | OUT | TFH-TOO | Tollgate Orthopaedics, Dock 3 | Tooele Flats Hospital, Tooele, UT | 2025-09-10 16:32 | 2025-09-11 10:08 | 2 | DELIVERED |
| RL772421844 | GRD-REG | LB-40264 | SH-140-09 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-10 16:36 | 2025-09-11 09:54 | 2 | DELIVERED |
| RL772449605 | GRD-REG | LB-40335 | PV-380-02 | OUT | BCH-OGD | Tollgate Orthopaedics, Dock 3 | Ogden Bench Hospital, Ogden, UT | 2025-09-10 16:41 | 2025-09-11 10:43 | 8 | DELIVERED |
| RL772439306 | GRD-REG | LB-40306 | TK-100-08 | OUT | SPO-SLC | Tollgate Orthopaedics, Dock 3 | Sugar Pine Orthopaedic Surgery Center, Salt Lake City, UT | 2025-09-10 16:53 | 2025-09-11 09:56 | 3 | DELIVERED |
| RL772414347 | GRD-EXT | LB-40252 | TH-120-05 | RET | SWM-RKS | Sweetwater Mesa Hospital, Rock Springs, WY | Tollgate Orthopaedics, Dock 3 | 2025-09-11 14:15 | 2025-09-15 10:45 | 3 | DELIVERED |
| RL772407540 | GRD-REG | LB-40228 | DR-320-09 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-11 16:32 | 2025-09-12 11:49 | 4 | DELIVERED |
| RL772457626 | GRD-EXT | LB-40342 | DR-320-15 | OUT | SWM-RKS | Tollgate Orthopaedics, Dock 3 | Sweetwater Mesa Hospital, Rock Springs, WY | 2025-09-11 16:34 | 2025-09-15 13:28 | 4 | DELIVERED |
| RL772428340 | GRD-REG | LB-40277 | PV-380-04 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-11 16:39 | 2025-09-12 09:00 | 8 | DELIVERED |
| RL772425111 | GRD-REG | LB-40273 | TK-100-09 | OUT | BCH-OGD | Tollgate Orthopaedics, Dock 3 | Ogden Bench Hospital, Ogden, UT | 2025-09-11 16:48 | 2025-09-12 11:51 | 3 | DELIVERED |
| RL772428679 | GRD-EXT | LB-40280 | SH-140-10 | OUT | PNH-POC | Tollgate Orthopaedics, Dock 3 | Portneuf Bench Hospital, Pocatello, ID | 2025-09-11 16:49 | 2025-09-15 14:40 | 2 | DELIVERED |
| RL772413484 | GRD-REG | LB-40248 | SH-140-07 | RET | BCH-OGD | Ogden Bench Hospital, Ogden, UT | Tollgate Orthopaedics, Dock 3 | 2025-09-12 12:33 | 2025-09-15 14:31 | 2 | DELIVERED |
| RL772403574 | GRD-REG | LB-40219 | TH-120-11 | RET | BCH-LGN | Cache Junction Hospital, Logan, UT | Tollgate Orthopaedics, Dock 3 | 2025-09-12 13:41 | 2025-09-17 13:48 | 3 | DELIVERED |
| RL772434978 | GRD-REG | LB-40296 | FA-360-12 | OUT | SPO-SLC | Tollgate Orthopaedics, Dock 3 | Sugar Pine Orthopaedic Surgery Center, Salt Lake City, UT | 2025-09-12 16:24 | 2025-09-15 11:42 | 6 | DELIVERED |
| RL772470077 | GRD-EXT | LB-40380 | TH-120-13 | OUT | SRM-IDF | Tollgate Orthopaedics, Dock 3 | Snake Plain Memorial, Idaho Falls, ID | 2025-09-12 16:28 | 2025-09-16 09:13 | 3 | DELIVERED |
| RL772420365 | GRD-REG | LB-40263 | SH-140-06 | OUT | SPO-SLC | Tollgate Orthopaedics, Dock 3 | Sugar Pine Orthopaedic Surgery Center, Salt Lake City, UT | 2025-09-12 16:28 | 2025-09-15 11:40 | 2 | DELIVERED |
| RL772409551 | GRD-REG | LB-40238 | PV-380-05 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-12 16:30 | 2025-09-15 11:20 | 8 | DELIVERED |
| RL772445361 | GRD-REG | LB-40324 | DR-320-06 | OUT | OQS-WVC | Tollgate Orthopaedics, Dock 3 | Oquirrh Surgical Hospital, West Valley City, UT | 2025-09-12 16:31 | 2025-09-15 11:15 | 4 | DELIVERED |
| RL772436877 | GRD-REG | LB-40301 | PH-340-10 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-12 16:37 | 2025-09-15 10:24 | 5 | DELIVERED |
| RL772443473 | GRD-REG | LB-40320 | TK-100-10 | OUT | BCH-OGD | Tollgate Orthopaedics, Dock 3 | Ogden Bench Hospital, Ogden, UT | 2025-09-12 16:46 | 2025-09-15 11:09 | 3 | DELIVERED |
| RL772456379 | GRD-REG | LB-40341 | DR-320-12 | OUT | SPO-SLC | Tollgate Orthopaedics, Dock 3 | Sugar Pine Orthopaedic Surgery Center, Salt Lake City, UT | 2025-09-12 16:49 | 2025-09-15 13:11 | 4 | DELIVERED |
| RL772431857 | GRD-REG | LB-40290 | DR-320-08 | OUT | OQS-WVC | Tollgate Orthopaedics, Dock 3 | Oquirrh Surgical Hospital, West Valley City, UT | 2025-09-12 16:51 | 2025-09-16 09:01 | 4 | DELIVERED |
| RL772423584 | GRD-REG | LB-40266 | TH-120-06 | RET | BCH-LGN | Cache Junction Hospital, Logan, UT | Tollgate Orthopaedics, Dock 3 | 2025-09-15 15:02 | 2025-09-16 14:24 | 3 | DELIVERED |
| RL772416140 | GRD-EXT | LB-40254 | TH-120-07 | RET | SWM-RKS | Sweetwater Mesa Hospital, Rock Springs, WY | Tollgate Orthopaedics, Dock 3 | 2025-09-15 15:45 | 2025-09-18 13:31 | 3 | DELIVERED |
| RL772413236 | GRD-REG | LB-40246 | SF-300-12 | RET | SPO-SLC | Sugar Pine Orthopaedic Surgery Center, Salt Lake City, UT | Tollgate Orthopaedics, Dock 3 | 2025-09-15 16:02 | 2025-09-16 13:11 | 5 | DELIVERED |
| RL772400995 | GRD-EXT | LB-40213 | DR-320-07 | OUT | GMR-GJT | Tollgate Orthopaedics, Dock 3 | Book Cliffs Regional, Grand Junction, CO | 2025-09-15 16:25 | 2025-09-18 12:24 | 4 | DELIVERED |
| RL772408167 | GRD-REG | LB-40231 | PH-340-08 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-15 16:26 | 2025-09-17 08:56 | 5 | DELIVERED |
| RL772490763 | GRD-EXT | LB-40435 | PT-160-03 | OUT | SRM-IDF | Tollgate Orthopaedics, Dock 3 | Snake Plain Memorial, Idaho Falls, ID | 2025-09-15 16:37 | 2025-09-18 10:38 | 2 | DELIVERED |
| RL772442431 | GRD-REG | LB-40314 | PV-380-06 | OUT | BCH-SLC | Tollgate Orthopaedics, Dock 3 | Bonneville Crossing Medical Center, Salt Lake City, UT | 2025-09-15 16:40 | 2025-09-16 11:41 | 8 | DELIVERED |
| RL772464257 | GRD-REG | LB-40366 | SF-300-15 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-15 16:41 | 2025-09-16 13:55 | 5 | DELIVERED |
| RL772475928 | GRD-EXT | LB-40396 | TH-120-04 | OUT | PNH-POC | Tollgate Orthopaedics, Dock 3 | Portneuf Bench Hospital, Pocatello, ID | 2025-09-15 16:42 | 2025-09-17 14:36 | 3 | DELIVERED |
| RL772430245 | GRD-EXT | LB-40284 | TH-120-12 | OUT | SRM-IDF | Tollgate Orthopaedics, Dock 3 | Snake Plain Memorial, Idaho Falls, ID | 2025-09-15 16:44 | 2025-09-17 12:57 | 3 | DELIVERED |
| RL772433744 | GRD-EXT | LB-40294 | DR-320-10 | OUT | PNH-POC | Tollgate Orthopaedics, Dock 3 | Portneuf Bench Hospital, Pocatello, ID | 2025-09-15 16:46 | 2025-09-17 12:22 | 4 | DELIVERED |
| RL772431270 | GRD-REG | LB-40286 | TK-100-12 | OUT | BCH-LGN | Tollgate Orthopaedics, Dock 3 | Cache Junction Hospital, Logan, UT | 2025-09-15 16:47 | 2025-09-18 13:11 | 3 | DELIVERED |

… (1,347 more rows in the original file)

**Sheet: Service guide 2026**

| Ridgeline service guide, effective 01/01/2026 |   |   |   |
|---|---|---|---|
| Collection at Tollgate Dock 3: daily 16:15 to 17:00, Monday to Friday. Published transit times are not guaranteed. |   |   |   |
| Account site | Destination | Service | Published transit, business days (each way) |
| BCH-SLC | Salt Lake City, UT | GRD-REG | 1 |
| BCH-OGD | Ogden, UT | GRD-REG | 1 |
| BCH-LGN | Logan, UT | GRD-REG | 1 |
| BCH-STG | St. George, UT | GRD-EXT | 2 |
| TVH-PVO | Provo, UT | GRD-REG | 1 |
| OQS-WVC | West Valley City, UT | GRD-REG | 1 |
| SRM-IDF | Idaho Falls, ID | GRD-EXT | 2 |
| CBH-ELK | Elko, NV | GRD-EXT | 2 |
| GMR-GJT | Grand Junction, CO | GRD-EXT | 2 |
| TFH-TOO | Tooele, UT | GRD-REG | 1 |
| SPO-SLC | Salt Lake City, UT | GRD-REG | 1 |
| PNH-POC | Pocatello, ID | GRD-EXT | 2 |
| SWM-RKS | Rock Springs, WY | GRD-EXT | 2 |

## Station\_observations\_Jan2026.xlsx

[Open the file](inputs/Station_observations_Jan2026.xlsx) · Excel workbook, 10 KB

**Sheet: Observations**

| Station observations, 19 to 21 January 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Hands-on work only, wall clock. Evening shift attended on 19 January until 20:45. |   |   |   |   |   |   |   |   |   |
| Date | Station | Position observed | Set serial | Booking | Class | Start | Stop | Interrupted, min | Remark |
| 2026-01-19 | Inspection and count | Inspection and Kitting Technician | SH-140-06 | LB-41745 | A | 2026-01-19 07:39 | 2026-01-19 08:49 | 15 | Called to another bench. |
| 2026-01-19 | Pick, pack and check | Shipping Technician | TK-100-01 | LB-42014 | A | 2026-01-19 07:46 | 2026-01-19 08:03 | 0 |   |
| 2026-01-19 | Receiving and tag check | Receiving Technician | TH-120-13 | LB-41761 | A | 2026-01-19 07:51 | 2026-01-19 07:59 | 0 |   |
| 2026-01-19 | Implant pick and caddy fill | Inventory Control Specialist | DR-320-03 | LB-41511 | B | 2026-01-19 08:06 | 2026-01-19 08:44 | 0 |   |
| 2026-01-19 | Usage reconciliation | Usage Reconciliation Specialist | PV-380-08 | LB-41826 | B | 2026-01-19 08:32 | 2026-01-19 08:44 | 0 |   |
| 2026-01-19 | Decon: open, sort, load | Decontamination Technician | TH-120-13 | LB-41761 | A | 2026-01-19 08:47 | 2026-01-19 09:05 | 0 |   |
| 2026-01-19 | Receiving and tag check | Receiving Technician | TK-100-02 | LB-41836 | A | 2026-01-19 08:53 | 2026-01-19 09:00 | 0 | Brought in by sales representative |
| 2026-01-19 | Usage reconciliation | Usage Reconciliation Specialist | SF-300-12 | LB-41789 | B | 2026-01-19 09:07 | 2026-01-19 09:31 | 0 |   |
| 2026-01-19 | Final assembly | Inspection and Kitting Technician | SH-140-06 | LB-41745 | A | 2026-01-19 09:12 | 2026-01-19 09:24 | 0 |   |
| 2026-01-19 | Final assembly | Inspection and Kitting Technician | DR-320-03 | LB-41511 | B | 2026-01-19 09:15 | 2026-01-19 09:37 | 0 |   |
| 2026-01-19 | Usage reconciliation | Usage Reconciliation Specialist | PV-380-02 | LB-41823 | B | 2026-01-19 10:06 | 2026-01-19 10:26 | 0 |   |
| 2026-01-19 | Pick, pack and check | Shipping Technician | DR-320-15 | LB-42058 | B | 2026-01-19 10:25 | 2026-01-19 10:44 | 0 |   |
| 2026-01-19 | Receiving and tag check | Receiving Technician | PV-380-06 | LB-41872 | B | 2026-01-19 10:30 | 2026-01-19 10:40 | 0 |   |
| 2026-01-19 | Pick, pack and check | Shipping Technician | TK-100-03 | LB-41977 | A | 2026-01-19 10:36 | 2026-01-19 10:56 | 0 |   |
| 2026-01-19 | Release | Quality Release Inspector | SH-140-06 | LB-41745 | A | 2026-01-19 10:50 | 2026-01-19 11:01 | 0 |   |
| 2026-01-19 | Implant pick and caddy fill | Inventory Control Specialist | PV-380-09 | LB-41890 | B | 2026-01-19 11:02 | 2026-01-19 11:36 | 0 |   |
| 2026-01-19 | Implant pick and caddy fill | Inventory Control Specialist | PV-380-08 | LB-41826 | B | 2026-01-19 11:03 | 2026-01-19 11:32 | 0 |   |
| 2026-01-19 | Receiving and tag check | Receiving Technician | SH-140-04 | LB-41882 | A | 2026-01-19 11:07 | 2026-01-19 11:16 | 0 | Brought in by sales representative |
| 2026-01-19 | Pick, pack and check | Shipping Technician | DR-320-16 | LB-41772 | B | 2026-01-19 11:38 | 2026-01-19 11:55 | 0 |   |
| 2026-01-19 | Release | Quality Release Inspector | DR-320-03 | LB-41511 | B | 2026-01-19 11:40 | 2026-01-19 11:47 | 0 |   |
| 2026-01-19 | Decon: open, sort, load | Decontamination Technician | PV-380-06 | LB-41872 | B | 2026-01-19 11:46 | 2026-01-19 12:24 | 0 |   |
| 2026-01-19 | Decon: open, sort, load | Decontamination Technician | SH-140-04 | LB-41882 | A | 2026-01-19 11:47 | 2026-01-19 12:09 | 0 |   |
| 2026-01-19 | Final assembly | Inspection and Kitting Technician | PV-380-09 | LB-41890 | B | 2026-01-19 12:09 | 2026-01-19 12:29 | 0 |   |
| 2026-01-19 | Usage reconciliation | Usage Reconciliation Specialist | SF-300-15 | LB-41792 | B | 2026-01-19 12:26 | 2026-01-19 12:45 | 0 |   |
| 2026-01-19 | Implant pick and caddy fill | Inventory Control Specialist | PV-380-02 | LB-41823 | B | 2026-01-19 12:33 | 2026-01-19 13:09 | 0 |   |
| 2026-01-19 | Implant pick and caddy fill | Inventory Control Specialist | SF-300-12 | LB-41789 | B | 2026-01-19 12:51 | 2026-01-19 13:18 | 0 |   |
| 2026-01-19 | Final assembly | Inspection and Kitting Technician | PV-380-02 | LB-41823 | B | 2026-01-19 13:38 | 2026-01-19 14:04 | 0 |   |
| 2026-01-19 | Final assembly | Inspection and Kitting Technician | SF-300-12 | LB-41789 | B | 2026-01-19 13:38 | 2026-01-19 14:09 | 0 |   |
| 2026-01-19 | Usage reconciliation | Usage Reconciliation Specialist | PV-380-06 | LB-41872 | B | 2026-01-19 14:05 | 2026-01-19 14:29 | 0 |   |
| 2026-01-19 | Pick, pack and check | Shipping Technician | TH-120-01 | LB-41884 | A | 2026-01-19 14:09 | 2026-01-19 14:27 | 0 |   |
| 2026-01-19 | Release | Inspection and Kitting Technician | PV-380-02 | LB-41823 | B | 2026-01-19 14:51 | 2026-01-19 14:52 | 0 |   |
| 2026-01-19 | Release | Inspection and Kitting Technician | PV-380-09 | LB-41890 | B | 2026-01-19 14:58 | 2026-01-19 14:59 | 0 |   |
| 2026-01-19 | Inspection and count | Inspection and Kitting Technician | TK-100-02 | LB-41836 | A | 2026-01-19 15:39 | 2026-01-19 16:37 | 0 | Set failed: missing |
| 2026-01-19 | Release | Inspection and Kitting Technician | SF-300-12 | LB-41789 | B | 2026-01-19 16:08 | 2026-01-19 16:09 | 0 |   |
| 2026-01-19 | Inspection and count | Inspection and Kitting Technician | TH-120-13 | LB-41761 | A | 2026-01-19 17:05 | 2026-01-19 17:48 | 10 | Called to another bench. |
| 2026-01-19 | Final assembly | Inspection and Kitting Technician | TH-120-13 | LB-41761 | A | 2026-01-19 17:49 | 2026-01-19 17:58 | 0 |   |
| 2026-01-19 | Release | Inspection and Kitting Technician | TH-120-13 | LB-41761 | A | 2026-01-19 17:59 | 2026-01-19 18:01 | 0 |   |
| 2026-01-19 | Inspection and count | Inspection and Kitting Technician | PV-380-06 | LB-41872 | B | 2026-01-19 18:07 | 2026-01-19 20:20 | 10 | Called to another bench. |
| 2026-01-19 | Inspection and count | Inspection and Kitting Technician | SH-140-04 | LB-41882 | A | 2026-01-19 19:06 | 2026-01-19 19:55 | 0 |   |
| 2026-01-19 | Release | Inspection and Kitting Technician | SH-140-04 | LB-41882 | A | 2026-01-19 20:26 | 2026-01-19 20:28 | 0 |   |
| 2026-01-20 | Receiving and tag check | Receiving Technician | DR-320-07 | LB-41837 | B | 2026-01-20 06:17 | 2026-01-20 06:23 | 0 |   |
| 2026-01-20 | Decon: open, sort, load | Decontamination Technician | DR-320-07 | LB-41837 | B | 2026-01-20 07:05 | 2026-01-20 07:39 | 0 |   |
| 2026-01-20 | Decon: open, sort, load | Decontamination Technician | TH-120-10 | LB-41903 | A | 2026-01-20 07:10 | 2026-01-20 07:32 | 0 |   |
| 2026-01-20 | Usage reconciliation | Usage Reconciliation Specialist | SF-300-17 | LB-41744 | B | 2026-01-20 08:32 | 2026-01-20 08:57 | 0 |   |
| 2026-01-20 | Pick, pack and check | Shipping Technician | TH-120-09 | LB-42073 | A | 2026-01-20 08:35 | 2026-01-20 09:00 | 0 |   |
| 2026-01-20 | Pick, pack and check | Shipping Technician | TK-100-14 | LB-42023 | A | 2026-01-20 09:09 | 2026-01-20 09:33 | 0 |   |
| 2026-01-20 | Release | Quality Release Inspector | SF-300-15 | LB-41792 | B | 2026-01-20 09:33 | 2026-01-20 09:45 | 0 |   |
| 2026-01-20 | Usage reconciliation | Usage Reconciliation Specialist | DR-320-10 | LB-41816 | B | 2026-01-20 09:39 | 2026-01-20 09:52 | 0 |   |
| 2026-01-20 | Implant pick and caddy fill | Inventory Control Specialist | PV-380-06 | LB-41872 | B | 2026-01-20 09:39 | 2026-01-20 10:09 | 0 |   |
| 2026-01-20 | Implant pick and caddy fill | Inventory Control Specialist | SF-300-17 | LB-41744 | B | 2026-01-20 10:44 | 2026-01-20 11:18 | 0 |   |
| 2026-01-20 | Final assembly | Inspection and Kitting Technician | PV-380-06 | LB-41872 | B | 2026-01-20 10:48 | 2026-01-20 11:12 | 0 |   |
| 2026-01-20 | Receiving and tag check | Receiving Technician | FA-360-15 | LB-41864 | B | 2026-01-20 12:04 | 2026-01-20 12:13 | 0 |   |
| 2026-01-20 | Receiving and tag check | Receiving Technician | FA-360-13 | LB-41741 | B | 2026-01-20 12:26 | 2026-01-20 12:32 | 0 |   |
| 2026-01-20 | Decon: open, sort, load | Decontamination Technician | FA-360-15 | LB-41864 | B | 2026-01-20 12:32 | 2026-01-20 13:08 | 0 |   |
| 2026-01-20 | Inspection and count | Inspection and Kitting Technician | DR-320-07 | LB-41837 | B | 2026-01-20 12:36 | 2026-01-20 15:01 | 0 |   |
| 2026-01-20 | Receiving and tag check | Receiving Technician | TK-100-15 | LB-41812 | A | 2026-01-20 12:50 | 2026-01-20 13:02 | 0 |   |
| 2026-01-20 | Inspection and count | Inspection and Kitting Technician | TH-120-10 | LB-41903 | A | 2026-01-20 12:52 | 2026-01-20 13:29 | 0 |   |

… (24 more rows in the original file)

## Systems\_and\_interfaces.xlsx

[Open the file](inputs/Systems_and_interfaces.xlsx) · Excel workbook, 9 KB

**Sheet: Systems**

| System | What it is | Owner (position) | Holds | Clock |
|---|---|---|---|---|
| LoanerDesk | Customer web portal | Customer Service Manager | Hospital requests; set availability shown to hospitals | Mountain local |
| Meridian | ERP | Systems Analyst, Supply Chain | Bookings, set status, inventory, usage, invoicing, every scan in the loaner area | UTC (server time) |
| TraceQ | Quality management system | Quality Engineer | Controlled documents, deviations, nonconformances, set release screen | UTC (server time) |
| WashTrack | Stand-alone PC on washers W1 and W2 | Decontamination Lead | Load number, program, cycle start and end, result | Mountain local (panel clock) |
| Ridgeline portal | Carrier web portal | Shipping Technician | Tracking numbers, tender and delivery scans | Local at place of scan |
| Usage mailbox | Shared Outlook mailbox | Usage Reconciliation Specialist | Usage records sent by hospitals and sales representatives | Mountain local |

**Sheet: Interfaces**

| ID | From | To | What moves | When it runs | If it fails | Status |
|---|---|---|---|---|---|---|
| IFJOB01 | Fax gateway | LoanerDesk | Faxed requests | n/a | n/a | Retired 06/2024 |
| IFJOB02 | LoanerDesk | Meridian | New requests, creating the booking and allocating a set (event 120) | 06:00, 09:00, 12:00 and 15:00, Monday to Friday. A request waits for the next run. | Systems Analyst reruns; coordinator keys urgent requests | Live |
| IFJOB03 | TraceQ | Meridian | Release (event 510) sets status READY (event 520) | On event, under two minutes | Alert to Systems Analyst | Live |
| IFJOB04 | Meridian | LoanerDesk | Set availability seen by hospitals | Nightly 02:00 | Previous day's availability stays on screen | Live |
| IFJOB05 | Ridgeline portal | Meridian | Delivery confirmations, outbound only (event 160) | Nightly 02:00. Event carries the job time, not the delivery time. | Retries next night | Live |
| IFJOB06 | Meridian | Ridgeline portal | Shipment manifest at dispatch (event 150) | On event | Shipping keys the manifest | Live |
| Manual | Usage mailbox / paper in tote | Meridian | Usage record, keyed line by line (events 410 and 420) | As worked, day shift | n/a | Live |
| None | WashTrack | n/a | No connection. CSV export saved to the Quality share monthly. | Monthly | n/a | n/a |

**Sheet: Event codes**

| Meridian loaner event codes |   |   |   |
|---|---|---|---|
| The export lists bookings opened on or after 09/02/2025. Extract run at close of 01/30/2026. |   |   |   |
| Code | Event | Posted by | Note |
| 110 | Request logged | LoanerDesk | Remark NOW = ship on the next available collection; SCHED = hospital gave a later ship date |
| 120 | Booking created, set allocated | IFJOB02 |   |
| 130 | Pick started | Shipping |   |
| 140 | Packed and checked | Shipping |   |
| 150 | Dispatched | Shipping | Handed to carrier |
| 160 | Outbound delivery confirmed | IFJOB05 | See Interfaces |
| 220 | Return received at dock | Receiving | Remark HAND CARRY = arrived without a Ridgeline shipment. NO DECON TAG = tag missing or blank |
| 310 | Into decontamination | Decontamination |   |
| 320 | Decontamination complete | Decontamination |   |
| 330 | Inspection started | Kitting | Double scans occur; use the first |
| 340 | Inspection result | Kitting | PASS or FAIL with reason. A failed set has a second 340 after repair or replacement |
| 350 | Instrument repaired or replaced | Inventory control |   |
| 410 | Usage record received | Usage reconciliation | Class B only. Remark = how it arrived |
| 420 | Usage reconciled | Usage reconciliation | Class B only |
| 430 | Implant pick started | Inventory control | Class B only |
| 435 | Implant short | Inventory control | Remark = item short |
| 440 | Implant caddy replenished | Inventory control | Class B only |
| 450 | Set complete, final assembly | Kitting |   |
| 510 | Set released | TraceQ release screen | User signs on to TraceQ |
| 520 | Status READY | IFJOB03 |   |

## Walkthrough\_notes\_Jan2026.docx

[Open the file](inputs/Walkthrough_notes_Jan2026.docx) · Word document, 37 KB

#### Loaner area walk-through, 19 to 21 January 2026

Dwight Choi, for Judy Tanaka. Typed up from my notebook on 23 January. Timings are in the separate observation sheet.

##### Requests and shipping

- Coordinators work from the booking list in Meridian, not from LoanerDesk. Nothing appears on the list until the feed brings it across.

- Shipping pulls in waves. The last wave for the day comes off the noon feed. I watched two urgent requests come over at 15:00 on Monday and both went on the next morning's pile. The shipping technician said they will run for one if a coordinator walks over, but the truck is usually loading by the time it is packed.

- Each outbound tote gets a return label, a blank usage record and a blank decon tag.

##### Returns

- Most totes come off the Ridgeline truck between mid-morning and late afternoon. Anything landing after about 13:30 sits in the dock cage until receiving is back at 06:00. Receiving is day shift only.

- Some sets come back in a sales representative's car. Receiving books them in at the window. Hassan Johnson, who covers the Salt Lake and Ogden accounts, says he does it when the hospital wants the space back, and guessed one in ten. There is no paperwork for the journey.

- I saw two totes with the tag missing. LO-014 says quarantine. The technician put them on the decon cart with an orange sticker, and said everything goes through decon dressed the same way, tag or no tag.

##### Decontamination

- Two washers, W1 and W2, about 70 minutes a load. Trays come out, cool on the rack and go through the pass window to kitting, who start on them as they come.

- The scanner is on the dirty side by the door. The lead works down the load sheet there before hand-over.

- No steriliser anywhere in the building. WashTrack is an old PC bolted to the wall with no network cable.

##### Kitting and implants

- The whole set goes through the washer, then trays and caddy part company. Trays go to kitting; the caddy goes to the implant room and waits there for its usage record. They meet again at the kit bench when both are done. A rack by the bench was full of finished instruments waiting for their implants; I counted eleven sets.

- Usage records: some arrive in the tote, the others come by email from the hospital or the representative, often days after the case. Usage reconciliation had 37 unread on Wednesday morning. They start on a record the day it arrives, whether or not the set is back.

- Implant shortages: the 2.4 and 2.7 locking screws and the 3.5 cortical are on allocation from the plant. Replenishment orders take about eight working days when the plant has stock. Some sets have been waiting since before Christmas.

##### Release

- Day shift: the inspector sits at QA-BENCH-1, pulls the count sheet, opens the trays and checks them against it, then releases. About ten minutes a set.

- Stayed for second shift on Monday until 20:45. Keisha Bishop's kitters finish a set and it goes straight to the outbound rack with a green label. Keisha said nights have kept up well since the holidays.

##### Other

- Rev G of LO-014 is still with document control. Soo-ah Perez expects it to cover the replenishment change and the new tote labels. No date.

- Marcus Rivera asked that we not quote the two-day standard to anyone new until someone has looked at the numbers.

## WashTrack\_load\_log.csv

[Open the file](inputs/WashTrack_load_log.csv) · CSV table, 59 KB

| LOAD\_NO | WASHER | PROGRAM | CYCLE\_START | CYCLE\_END | RESULT | SET\_SERIAL | TRAYS | OPERATOR |
|---|---|---|---|---|---|---|---|---|
| 3309 | W1 | INSTR-STD | 09/12/2025 11:56 | 09/12/2025 13:10 | PASS | TK-100-15 | 3 | D23 |
| 3310 | W1 | INSTR-STD | 09/15/2025 15:00 | 09/15/2025 16:06 | PASS | TH-120-05 | 3 | D27 |
| 3311 | W2 | INSTR-STD | 09/16/2025 09:41 | 09/16/2025 10:52 | PASS | SH-140-07 | 2 | D24 |
| 3312 | W2 | INSTR-STD | 09/16/2025 15:31 | 09/16/2025 16:46 | PASS | SF-300-12 | 5 | D27 |
| 3313 | W1 | INSTR-STD | 09/17/2025 09:21 | 09/17/2025 10:29 | PASS | TH-120-06 | 3 | D23 |
| 3314 | W1 | INSTR-STD | 09/17/2025 15:07 | 09/17/2025 16:15 | PASS | PH-340-04 | 5 | D28 |
| 3314 | W1 | INSTR-STD | 09/17/2025 15:07 | 09/17/2025 16:15 | PASS | PT-160-08 | 2 | D28 |
| 3314 | W1 | INSTR-STD | 09/17/2025 15:07 | 09/17/2025 16:15 | PASS | TK-100-13 | 3 | D28 |
| 3315 | W1 | INSTR-STD | 09/17/2025 17:36 | 09/17/2025 18:55 | PASS | FA-360-11 | 6 | D27 |
| 3316 | W1 | INSTR-STD | 09/18/2025 09:20 | 09/18/2025 10:31 | PASS | SF-300-10 | 5 | D24 |
| 3317 | W2 | INSTR-STD | 09/18/2025 09:42 | 09/18/2025 10:46 | PASS | TH-120-11 | 3 | D23 |
| 3318 | W1 | INSTR-STD | 09/18/2025 15:01 | 09/18/2025 16:15 | PASS | DR-320-09 | 4 | D27 |
| 3318 | W1 | INSTR-STD | 09/18/2025 15:01 | 09/18/2025 16:15 | PASS | PV-380-02 | 6 | D27 |
| 3319 | W2 | INSTR-STD | 09/18/2025 15:30 | 09/18/2025 16:44 | PASS | PV-380-02 | 2 | D28 |
| 3320 | W1 | INSTR-STD | 09/19/2025 09:19 | 09/19/2025 10:34 | PASS | PH-340-12 | 5 | D21 |
| 3320 | W1 | INSTR-STD | 09/19/2025 09:19 | 09/19/2025 10:34 | PASS | SF-300-01 | 5 | D21 |
| 3321 | W2 | INSTR-STD | 09/19/2025 09:46 | 09/19/2025 11:00 | PASS | SF-300-07 | 5 | D23 |
| 3321 | W2 | INSTR-STD | 09/19/2025 09:46 | 09/19/2025 11:00 | PASS | TH-120-07 | 3 | D23 |
| 3322 | W1 | INSTR-STD | 09/19/2025 11:48 | 09/19/2025 12:59 | PASS | FA-360-07 | 6 | D23 |
| 3323 | W1 | INSTR-STD | 09/19/2025 15:10 | 09/19/2025 16:28 | PASS | PH-340-11 | 5 | D27 |
| 3323 | W1 | INSTR-STD | 09/19/2025 15:10 | 09/19/2025 16:28 | PASS | SH-140-06 | 2 | D27 |
| 3323 | W1 | INSTR-STD | 09/19/2025 15:10 | 09/19/2025 16:28 | PASS | TK-100-08 | 3 | D27 |
| 3324 | W1 | INSTR-STD | 09/19/2025 17:32 | 09/19/2025 18:38 | PASS | TK-100-09 | 3 | D28 |
| 3325 | W1 | INSTR-STD | 09/22/2025 15:08 | 09/22/2025 16:25 | PASS | FA-360-15 | 6 | D27 |
| 3325 | W1 | INSTR-STD | 09/22/2025 15:08 | 09/22/2025 16:25 | PASS | PT-160-06 | 2 | D27 |
| 3326 | W1 | INSTR-STD | 09/22/2025 17:30 | 09/22/2025 18:35 | PASS | DR-320-03 | 4 | D27 |
| 3327 | W1 | INSTR-STD | 09/23/2025 09:24 | 09/23/2025 10:41 | PASS | FA-360-01 | 5 | D21 |
| 3327 | W1 | INSTR-STD | 09/23/2025 09:24 | 09/23/2025 10:41 | PASS | PH-340-09 | 5 | D21 |
| 3328 | W2 | INSTR-STD | 09/23/2025 09:43 | 09/23/2025 10:55 | PASS | FA-360-01 | 1 | D23 |
| 3329 | W1 | INSTR-STD | 09/23/2025 15:08 | 09/23/2025 16:27 | PASS | PV-380-05 | 8 | D27 |
| 3330 | W2 | INSTR-STD | 09/23/2025 15:29 | 09/23/2025 16:35 | PASS | DR-320-13 | 4 | D27 |
| 3330 | W2 | INSTR-STD | 09/23/2025 15:29 | 09/23/2025 16:35 | PASS | TK-100-10 | 3 | D27 |
| 3331 | W1 | INSTR-STD | 09/24/2025 09:20 | 09/24/2025 10:29 | PASS | DR-320-12 | 4 | D24 |
| 3331 | W1 | INSTR-STD | 09/24/2025 09:20 | 09/24/2025 10:29 | PASS | SH-140-09 | 2 | D24 |
| 3331 | W1 | INSTR-STD | 09/24/2025 09:20 | 09/24/2025 10:29 | PASS | TK-100-14 | 3 | D24 |
| 3332 | W2 | INSTR-STD | 09/24/2025 09:43 | 09/24/2025 10:49 | PASS | PV-380-06 | 8 | D23 |
| 3333 | W1 | INSTR-STD | 09/24/2025 15:07 | 09/24/2025 15:52 | ABORT | DR-320-08 | 4 | D28 |
| 3333 | W1 | INSTR-STD | 09/24/2025 15:07 | 09/24/2025 15:52 | ABORT | SF-300-15 | 4 | D28 |
| 3333 | W1 | INSTR-STD | 09/24/2025 15:07 | 09/24/2025 15:52 | ABORT | SH-140-10 | 2 | D28 |
| 3334 | W2 | INSTR-STD | 09/24/2025 15:31 | 09/24/2025 16:43 | PASS | SF-300-15 | 1 | D28 |
| 3334 | W2 | INSTR-STD | 09/24/2025 15:31 | 09/24/2025 16:43 | PASS | TH-120-10 | 3 | D28 |
| 3335 | W1 | INSTR-STD | 09/24/2025 17:37 | 09/24/2025 18:55 | PASS | DR-320-08 | 4 | D27 |
| 3335 | W1 | INSTR-STD | 09/24/2025 17:37 | 09/24/2025 18:55 | PASS | SF-300-15 | 4 | D27 |
| 3335 | W1 | INSTR-STD | 09/24/2025 17:37 | 09/24/2025 18:55 | PASS | SH-140-10 | 2 | D27 |
| 3336 | W1 | INSTR-STD | 09/25/2025 09:18 | 09/25/2025 10:24 | PASS | DR-320-11 | 4 | D21 |
| 3336 | W1 | INSTR-STD | 09/25/2025 09:18 | 09/25/2025 10:24 | PASS | SF-300-02 | 3 | D21 |
| 3336 | W1 | INSTR-STD | 09/25/2025 09:18 | 09/25/2025 10:24 | PASS | TK-100-03 | 3 | D21 |
| 3337 | W2 | INSTR-STD | 09/25/2025 09:35 | 09/25/2025 10:43 | PASS | PH-340-02 | 5 | D24 |
| 3337 | W2 | INSTR-STD | 09/25/2025 09:35 | 09/25/2025 10:43 | PASS | SF-300-02 | 2 | D24 |
| 3338 | W1 | INSTR-STD | 09/25/2025 11:52 | 09/25/2025 13:09 | PASS | PV-380-04 | 8 | D24 |
| 3339 | W1 | INSTR-STD | 09/25/2025 15:11 | 09/25/2025 16:26 | PASS | PH-340-08 | 5 | D27 |
| 3339 | W1 | INSTR-STD | 09/25/2025 15:11 | 09/25/2025 16:26 | PASS | SF-300-13 | 5 | D27 |
| 3340 | W2 | INSTR-STD | 09/25/2025 15:32 | 09/25/2025 16:48 | PASS | FA-360-12 | 6 | D28 |
| 3340 | W2 | INSTR-STD | 09/25/2025 15:32 | 09/25/2025 16:48 | PASS | PV-380-09 | 4 | D28 |
| 3341 | W1 | INSTR-STD | 09/25/2025 17:30 | 09/25/2025 18:48 | PASS | DR-320-07 | 4 | D28 |
| 3341 | W1 | INSTR-STD | 09/25/2025 17:30 | 09/25/2025 18:48 | PASS | DR-320-15 | 4 | D28 |
| 3341 | W1 | INSTR-STD | 09/25/2025 17:30 | 09/25/2025 18:48 | PASS | PT-160-03 | 2 | D28 |
| 3342 | W2 | INSTR-STD | 09/25/2025 17:50 | 09/25/2025 18:58 | PASS | PV-380-09 | 4 | D28 |
| 3342 | W2 | INSTR-STD | 09/25/2025 17:50 | 09/25/2025 18:58 | PASS | TH-120-13 | 3 | D28 |

… (754 more rows in the original file)
