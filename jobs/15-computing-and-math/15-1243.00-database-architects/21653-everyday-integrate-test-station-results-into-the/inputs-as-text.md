# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_9.4\_Admin\_Guide\_Ch7.pdf

[Open the file](inputs/Corvane_9.4_Admin_Guide_Ch7.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Corvane ERP 9.4  |  Administrator's Guide
Customization and Interfaces
CV-AG-940 Rev C   November 2025   © Corvane Software
7-1
Chapter 7
Customization and Interfaces
This chapter describes what a customer may add to the CORVANE database, and how other systems may
send data to it. Work that follows this chapter is carried forward by the upgrade utility and does not affect
your support agreement. Work outside it is removed or overwritten at upgrade, and Corvane Support may
ask for it to be backed out before taking a call.
7.1 What may be changed
Object
Permitted
Not permitted
Tables, views and
procedures in schema dbo
SELECT on any table
ALTER, DROP, triggers, added indexes
or constraints; INSERT, UPDATE or
DELETE except as listed below
Schema usr
Any table, view, procedure, function or
index. The schema is created at
installation.
Foreign keys from usr tables to dbo
tables (they block the upgrade utility)
UD companion tables
(dbo.entity_ud)
INSERT and UPDATE of ud_ columns;
new columns through
cv_add_ud_column only (7.3)
ALTER TABLE; DELETE
Inbound interface tables
(dbo.ifc_*)
INSERT; UPDATE of rows you sent that
are in status H or E (7.4)
UPDATE or DELETE of rows in status N
or P
Configuration tables
dbo.ifc_source,
dbo.cv_ud_catalog
Through cv_register_source and
cv_add_ud_column
Direct INSERT, UPDATE or DELETE
7.2 Naming, permissions and scripts
•
Name custom tables, views and procedures in schema usr. Begin a view with vq_ if it is to appear in the
client under User Queries; the client lists every usr.vq_ view that the role cv_users can SELECT.
•
Scheduled procedures run under the database role cv_integration. Grant that role EXECUTE on the
procedure. The role already holds SELECT on schema dbo, INSERT and UPDATE on the ifc_ and _ud
tables, and EXECUTE on cv_next_batch.
•
Grant rights to roles, never to individual users.
•
Customization scripts must be safe to run more than once. The upgrade utility re-runs every registered
script after each service pack. A second run must not fail, and must not lose data held in usr tables.
7.3 User-defined (UD) columns
Every master table has a companion table with the same key and the suffix _ud. UD columns appear on
forms and in the report designer (including labels and certificates) as soon as the client is restarted.
EXEC dbo.cv_add_ud_column
     @entity      = 'cust_master',
     @column_name = 'ud_dock_hours',
     @datatype    = 'varchar(20)',
     @label       = 'Dock hours';

--- page 2 of 3 ---
Corvane ERP 9.4  |  Administrator's Guide
Customization and Interfaces
CV-AG-940 Rev C   November 2025   © Corvane Software
7-2
•
Column names begin with ud_ and are no longer than 24 characters. All UD columns are added as
NULL.
•
Permitted types: smallint, int, decimal(p,s), varchar(n) up to 80, date, datetime2(0).
•
The procedure raises error 51020 if the column is already present. Check dbo.cv_ud_catalog first.
•
A companion row is created only when a value is first entered. Code that writes a UD column must
handle both cases: the row exists, or it does not. Leave other UD columns on the row alone.
7.4 Inbound interface: inspection results
Results of receiving, in-process and final inspection are sent to Corvane by writing one row per inspection to
dbo.ifc_qc_hdr and one row per reading to dbo.ifc_qc_dtl. The Corvane Import Service looks for work
every five minutes, validates each inspection and posts it.
Sending a batch
1. Register the source once with cv_register_source. The procedure raises error 51030 if the source code is
already registered. Codes beginning with C are reserved for Corvane.
2. Obtain a batch number from cv_next_batch. Do not take a number if there is nothing to send.
3. Insert headers with ifc_status H (held), then their detail lines.
4. When the whole batch is written, change its headers to N (new) in a single UPDATE. The service
ignores held rows. It may pick up a row within seconds of it becoming N, so detail added afterward is
lost.
ifc_status
Meaning
Set by
H
Held. Not yet complete, not read by the service
Sender
N
New. Ready to post
Sender
P
Posted
Import Service
E
Error. Reason in err_text. Correct the cause and set back to N
Import Service
What the service checks
•
serial_no exists in sn_master, belongs to wo_no, and is not in status SHP or SCR.
•
emp_no exists in emp_master; disp_code exists in qc_disp; every char_code exists in qc_char and has
an active qc_spec row for the item.
•
uom on each line is the uom of the characteristic in qc_char.
•
At least one detail line is present for dispositions ACC and HLD. REJ may be sent without detail.
•
(source_code, ext_ref) is unique. An inspection that has been sent cannot be sent again under the same
reference.
The service does not judge readings. It posts disp_code and in_spec as sent, so the sender must set them
correctly.
More than one inspection of the same serial. Each is kept as history. The one with the latest insp_dt is the
current inspection for its insp_type, and its disposition decides whether the serial can be picked.
Dates. Corvane stores all dates and times in site local time with no offset.

--- page 3 of 3 ---
Corvane ERP 9.4  |  Administrator's Guide
Customization and Interfaces
CV-AG-940 Rev C   November 2025   © Corvane Software
7-3
Purge. Posted interface rows are deleted 30 days after posting. The posted inspection itself is permanent.
7.5 Reading from other databases
Procedures in usr may read other SQL Server databases through a linked server. Bring the rows needed into
a temporary or usr table first and join them to Corvane tables afterward; do not hold a transaction open on
dbo tables while a remote query runs. Where the other database has a different collation, state the collation
on the columns you copy in.
```

## LumaTest-Corvane\_decisions\_2026-07-09.docx

[Open the file](inputs/LumaTest-Corvane_decisions_2026-07-09.docx) · Word document, 38 KB

#### LumaTest to Corvane: decisions

Henry Fork Interconnect, Inc. Meeting of Thursday, July 9, 2026, Conference Room B  
Present: Jacqueline George (Quality), Jeanette Graham (Shipping), Terrence Brown (IT), Minh Olson (IT), Earl Ryan (IT)  
Notes: Earl Ryan. Agreed by all present July 10.

##### Scope

**1** One direction, LumaTest to Corvane. Corvane owns serials, work orders, items, specs and employees. LumaTest owns the readings. Nothing is written to LumaTest.

**2** Everything goes in as final inspection (FIN). Source code in Corvane is LUMA. Our reference for each inspection is LT- followed by the UnitResultID.

##### Which tests count

**3** Only sessions with status complete. Open sessions are picked up once they are closed. Aborted sessions are never used.

**4** Inside a complete session, skip voided results and results the operator abandoned (A).

**5** Skip serials that start with GOLD (daily reference cords) or ENG (engineering samples). They are not production and are not exceptions.

**6** If a serial has several tests left after that, only the latest by time tested counts. Earlier ones stay in LumaTest. If the latest test ends up as an exception, do not fall back to an earlier one.

##### Matching to Corvane

**7** Serials: ignore case, spaces and hyphens. Some scanners send the label’s S identifier in front of the serial (SHF...); drop it.

**8** Jobs: operators type 48213, WO48213, WO00048213 or 48213-00, all the same work order. Anything after a hyphen is a split number and does not matter. Compare with the work order on the serial in Corvane. A blank job is fine; use the work order from Corvane.

**9** Operators: badge number, zero-filled to five, is the Corvane employee number. If there is no badge, or the badge is not in Corvane (agency staff), use 09999.

**10** Readings: match on type and wavelength. Return loss is always positive in Corvane. A wavelength with no active spec for the item is not sent and plays no part in the result.

##### Accept, reject or hold

**11** Round each reading to two decimals, half up, and then compare it with the active Corvane spec. A reading equal to the limit is in spec. LumaTest judges against its generic plan limits, so a P there is not enough by itself.

| **LumaTest result** | **Readings against Corvane spec** | **Disposition** | **Note on the inspection**            |
|---------------------|-----------------------------------|-----------------|---------------------------------------|
| F                   | Either way                        | REJ             | LumaTest fail: IL (or RL, or VIS)     |
| P                   | All in spec                       | ACC             | None                                  |
| P                   | One or more out of spec           | HLD             | Passed LumaTest, outside Corvane spec |

##### Exceptions

**12** A test that counts but cannot be sent is listed for Quality with one reason, the first that applies in this order:

| **Reason**     | **When**                                                                                                                                                                                     |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| UNKNOWN_SERIAL | Serial is not in Corvane                                                                                                                                                                     |
| SERIAL_CLOSED  | Serial is shipped or scrapped                                                                                                                                                                |
| WO_MISMATCH    | A job was entered and it is not the work order on the serial                                                                                                                                 |
| NO_SPEC        | Item has no active spec in Corvane                                                                                                                                                           |
| INCOMPLETE     | LumaTest result is P, but there is not a reading for every active spec characteristic, on every fiber (ud_fiber_ct), at both ends. Not applied to F: the station stops at the first failure. |

**13** Quality wants to see the open exceptions in the Corvane client under User Queries: serial as scanned, job as typed, station, operator, time tested, reason, first seen. An exception is tried again on every run. It closes by itself when that test is sent, or when a later test of the same serial takes its place. Keep closed ones.

##### Certificate fields

**14** Jeanette’s certificate of test prints from the serial. It needs four new fields on the serial: LumaTest test ID (our reference, as in 2), date and time tested, worst insertion loss and worst return loss. Worst means across all readings sent for that test, as rounded. Fill them for every test sent, whatever the disposition; leave a loss field empty if there was no such reading. The certificate form itself is Earl’s.

##### Running it

**15** SQL Agent on HFI-ERP01 runs it every 15 minutes. The linked server on that machine is called LTSRV and has read access to the LumaTest database. Earl owns the linked server and the Agent job.

**16** Each run looks at sessions that ended in the last 14 days and sends whatever has not been sent. For first loads Earl needs to be able to give a start and end date instead. Running it twice must never send anything twice. If a run fails part way, nothing from it should be left behind in Corvane.

**17** Keep a log of runs: start, end, rows sent, open exceptions, error if any.

**18** A test voided in LumaTest after it has been sent is corrected by Quality in Corvane by hand. Out of scope here.

## corvane\_extract\_2026-07-10.xlsx

[Open the file](inputs/corvane_extract_2026-07-10.xlsx) · Excel workbook, 24 KB

**Sheet: About**

| Source | HFI-ERP01, database CORVANE, schema dbo |
|---|---|
| Pulled | Friday, July 10, 2026, 6:15 p.m. Eastern, by E. Ryan |
| Selection | The eleven work orders seen at the test stations July 6 to 10, all their serials, and the items, specs and codes that go with them; test, quality and shipping employees in use there |
| Interface tables | ifc\_source, ifc\_qc\_hdr and ifc\_qc\_dtl hold nothing from LumaTest yet |
| itm\_master | 9 rows |
| itm\_master\_ud | 9 rows |
| wo\_header | 11 rows |
| sn\_master | 334 rows |
| sn\_master\_ud | 10 rows |
| emp\_master | 6 rows |
| qc\_char | 8 rows |
| qc\_spec | 38 rows |
| qc\_disp | 5 rows |

**Sheet: itm\_master**

| item\_id | item\_no | descr | uom | item\_class | serial\_flag | status |
|---|---|---|---|---|---|---|
| 20114 | HFI-LC2LCU-SM-003M | CORD DPX LC/UPC-LC/UPC OS2 3M | EA | CORD | Y | A |
| 20116 | HFI-LC2LCU-SM-010M | CORD DPX LC/UPC-LC/UPC OS2 10M | EA | CORD | Y | A |
| 20131 | HFI-SC1SCA-SM-005M | CORD SPX SC/APC-SC/APC OS2 5M | EA | CORD | Y | A |
| 20138 | HFI-SC2SCA-SM-003M | CORD DPX SC/APC-SC/APC OS2 3M | EA | CORD | Y | A |
| 20177 | HFI-LC2LCM-OM4-003M | CORD DPX LC-LC OM4 3M | EA | CORD | Y | A |
| 20190 | HFI-LC2LCU-SM-ECON | CORD DPX LC/UPC OS2 2M ECONOMY BULK PK | EA | CORD | Y | A |
| 20304 | HFI-MP12A-SM-015M | TRUNK MPO12/APC-MPO12/APC OS2 15M | EA | TRUNK | Y | A |
| 20871 | 70-4412-03 | CORD DPX LC/UPC 3M LOW LOSS PER CUST DWG | EA | CORD | Y | A |
| 20902 | 70-4518-01 | CORD DPX LC/UPC 1M PER CUST DWG REV A | EA | CORD | Y | A |

**Sheet: itm\_master\_ud**

| item\_id | ud\_fiber\_ct | ud\_jacket\_color |
|---|---|---|
| 20114 | 2 | YELLOW |
| 20116 | 2 | YELLOW |
| 20131 | 1 | YELLOW |
| 20138 | 2 | YELLOW |
| 20177 | 2 | AQUA |
| 20190 | 2 | YELLOW |
| 20304 | 12 | YELLOW |
| 20871 | 2 | BLUE |
| 20902 | 2 | YELLOW |

**Sheet: wo\_header**

| wo\_id | wo\_no | item\_id | cust\_no | qty\_ord | status | rel\_dt | due\_dt |
|---|---|---|---|---|---|---|---|
| 61198 | WO00048198 | 20114 |   | 60 | C | 2026-06-15 | 2026-06-26 |
| 61213 | WO00048213 | 20114 | C01180 | 48 | R | 2026-06-29 | 2026-07-10 |
| 61219 | WO00048219 | 20116 | C01180 | 24 | R | 2026-06-29 | 2026-07-10 |
| 61226 | WO00048226 | 20131 |   | 36 | R | 2026-06-30 | 2026-07-13 |
| 61231 | WO00048231 | 20871 | C02047 | 40 | R | 2026-07-01 | 2026-07-14 |
| 61238 | WO00048238 | 20304 | C00963 | 10 | R | 2026-07-01 | 2026-07-15 |
| 61240 | WO00048240 | 20177 | C01322 | 36 | R | 2026-07-01 | 2026-07-15 |
| 61244 | WO00048244 | 20902 | C02047 | 6 | R | 2026-07-02 | 2026-07-14 |
| 61247 | WO00048247 | 20190 |   | 24 | R | 2026-07-02 | 2026-07-17 |
| 61252 | WO00048252 | 20138 | C00963 | 20 | R | 2026-07-06 | 2026-07-17 |
| 61255 | WO00048255 | 20116 |   | 30 | R | 2026-07-06 | 2026-07-20 |

**Sheet: sn\_master**

| sn\_id | serial\_no | item\_id | wo\_id | status | create\_dt |
|---|---|---|---|---|---|
| 918401 | HF262500311 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918402 | HF262500312 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918403 | HF262500313 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918404 | HF262500314 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918405 | HF262500315 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918406 | HF262500316 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918407 | HF262500317 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918408 | HF262500318 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918409 | HF262500319 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918410 | HF262500320 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918411 | HF262500321 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918412 | HF262500322 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918413 | HF262500323 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918414 | HF262500324 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918415 | HF262500325 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918416 | HF262500326 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918417 | HF262500327 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918418 | HF262500328 | 20114 | 61198 | SCR | 2026-06-15 09:14 |
| 918419 | HF262500329 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918420 | HF262500330 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918421 | HF262500331 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918422 | HF262500332 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918423 | HF262500333 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918424 | HF262500334 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918425 | HF262500335 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918426 | HF262500336 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918427 | HF262500337 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918428 | HF262500338 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918429 | HF262500339 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918430 | HF262500340 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918431 | HF262500341 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918432 | HF262500342 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918433 | HF262500343 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918434 | HF262500344 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918435 | HF262500345 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918436 | HF262500346 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918437 | HF262500347 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918438 | HF262500348 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918439 | HF262500349 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918440 | HF262500350 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918441 | HF262500351 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918442 | HF262500352 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918443 | HF262500353 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918444 | HF262500354 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918445 | HF262500355 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918446 | HF262500356 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918447 | HF262500357 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918448 | HF262500358 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918449 | HF262500359 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918450 | HF262500360 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918451 | HF262500361 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918452 | HF262500362 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918453 | HF262500363 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918454 | HF262500364 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918455 | HF262500365 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918456 | HF262500366 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918457 | HF262500367 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918458 | HF262500368 | 20114 | 61198 | SHP | 2026-06-15 09:14 |
| 918459 | HF262500369 | 20114 | 61198 | SHP | 2026-06-15 09:14 |

… (275 more rows in the original file)

**Sheet: sn\_master\_ud**

| sn\_id | ud\_reel\_no |
|---|---|
| 918609 | R-7720 |
| 918610 | R-7720 |
| 918611 | R-7720 |
| 918612 | R-7720 |
| 918613 | R-7721 |
| 918614 | R-7721 |
| 918615 | R-7721 |
| 918616 | R-7721 |
| 918617 | R-7722 |
| 918618 | R-7722 |

**Sheet: emp\_master**

| emp\_no | last\_name | first\_name | dept | status |
|---|---|---|---|---|
| 00388 | Rodriguez | Yasmin | TEST | A |
| 00417 | Duncan | Rosemary | TEST | A |
| 01026 | Coleman | Ravi | TEST | A |
| 00211 | George | Jacqueline | QUAL | A |
| 00174 | Graham | Jeanette | SHIP | A |
| 09999 | UNASSIGNED INSPECTOR |   | TEST | A |

**Sheet: qc\_char**

| char\_code | descr | uom |
|---|---|---|
| ILM85 | INSERTION LOSS 850 NM MM | DB |
| ILM13 | INSERTION LOSS 1300 NM MM | DB |
| ILS13 | INSERTION LOSS 1310 NM SM | DB |
| ILS15 | INSERTION LOSS 1550 NM SM | DB |
| RLS13 | RETURN LOSS 1310 NM SM | DB |
| RLS15 | RETURN LOSS 1550 NM SM | DB |
| LENM | OVERALL LENGTH | M |
| PULN | CABLE RETENTION | N |

**Sheet: qc\_spec**

| item\_id | char\_code | rev | limit\_type | limit\_value | status |
|---|---|---|---|---|---|
| 20114 | ILS13 | 1 | U | 0.3 | A |
| 20114 | ILS15 | 1 | U | 0.3 | A |
| 20114 | RLS13 | 1 | L | 50 | A |
| 20114 | RLS15 | 1 | L | 50 | A |
| 20116 | ILS13 | 1 | U | 0.3 | A |
| 20116 | ILS15 | 1 | U | 0.3 | A |
| 20116 | RLS13 | 1 | L | 50 | A |
| 20116 | RLS15 | 1 | L | 50 | A |
| 20131 | ILS13 | 1 | U | 0.3 | A |
| 20131 | ILS15 | 1 | U | 0.3 | A |
| 20131 | RLS13 | 1 | L | 60 | A |
| 20131 | RLS15 | 1 | L | 60 | A |
| 20138 | ILS13 | 1 | U | 0.3 | A |
| 20138 | ILS15 | 1 | U | 0.3 | A |
| 20138 | RLS13 | 1 | L | 60 | A |
| 20138 | RLS15 | 1 | L | 60 | A |
| 20177 | ILM85 | 1 | U | 0.3 | A |
| 20177 | ILM13 | 1 | U | 0.3 | A |
| 20190 | ILS13 | 1 | U | 0.5 | A |
| 20190 | ILS15 | 1 | U | 0.5 | A |
| 20190 | RLS13 | 1 | L | 45 | A |
| 20190 | RLS15 | 1 | L | 45 | A |
| 20304 | ILS13 | 1 | U | 0.5 | O |
| 20304 | ILS15 | 1 | U | 0.5 | O |
| 20304 | RLS13 | 1 | L | 55 | O |
| 20304 | RLS15 | 1 | L | 55 | O |
| 20304 | ILS13 | 2 | U | 0.35 | A |
| 20304 | ILS15 | 2 | U | 0.35 | A |
| 20304 | RLS13 | 2 | L | 60 | A |
| 20304 | RLS15 | 2 | L | 60 | A |
| 20871 | ILS13 | 1 | U | 0.3 | O |
| 20871 | ILS15 | 1 | U | 0.3 | O |
| 20871 | RLS13 | 1 | L | 50 | O |
| 20871 | RLS15 | 1 | L | 50 | O |
| 20871 | ILS13 | 2 | U | 0.2 | A |
| 20871 | ILS15 | 2 | U | 0.2 | A |
| 20871 | RLS13 | 2 | L | 55 | A |
| 20871 | RLS15 | 2 | L | 55 | A |

**Sheet: qc\_disp**

| disp\_code | descr | blocks\_ship |
|---|---|---|
| ACC | Accepted | N |
| REJ | Rejected | Y |
| HLD | Hold for quality review | Y |
| UAI | Use as is | N |
| RWK | Rework | Y |

## corvane\_tables.sql

[Open the file](inputs/corvane_tables.sql) · SQL code, 7 KB

```
/* ---------------------------------------------------------------------------
   Corvane ERP 9.4.2  -  database CORVANE  (server HFI-ERP01)
   Scripted from CORVANE_TEST by E. Ryan, 10-Jul-2026. Only the tables and
   procedures that touch serials, final inspection and inbound interfaces.
   SQL Server 2019 (15.0.4385), compatibility level 150
   Collation: SQL_Latin1_General_CP1_CI_AS
   --------------------------------------------------------------------------- */

CREATE TABLE dbo.itm_master (
    item_id       int           NOT NULL CONSTRAINT PK_itm_master PRIMARY KEY,
    item_no       varchar(30)   NOT NULL CONSTRAINT UQ_itm_master UNIQUE,
    descr         varchar(60)   NOT NULL,
    uom           varchar(2)    NOT NULL,
    item_class    varchar(6)    NOT NULL,
    serial_flag   char(1)       NOT NULL,          -- Y/N
    status        char(1)       NOT NULL           -- A active, I inactive
);
GO
CREATE TABLE dbo.itm_master_ud (                   -- UD companion, see guide 7.3
    item_id          int          NOT NULL CONSTRAINT PK_itm_master_ud PRIMARY KEY
                                  CONSTRAINT FK_itm_ud REFERENCES dbo.itm_master(item_id),
    ud_fiber_ct      smallint     NULL,            -- fibers in the assembly (1, 2, 12 ...)
    ud_jacket_color  varchar(12)  NULL
);
GO
CREATE TABLE dbo.wo_header (
    wo_id         int           NOT NULL CONSTRAINT PK_wo_header PRIMARY KEY,
    wo_no         varchar(10)   NOT NULL CONSTRAINT UQ_wo_header UNIQUE,   -- 'WO' + 8 digits
    item_id       int           NOT NULL CONSTRAINT FK_wo_item REFERENCES dbo.itm_master(item_id),
    cust_no       varchar(8)    NULL,              -- null = make to stock
    qty_ord       int           NOT NULL,
    status        char(1)       NOT NULL,          -- R released, C closed
    rel_dt        date          NOT NULL,
    due_dt        date          NOT NULL
);
GO
CREATE TABLE dbo.sn_master (
    sn_id         int           NOT NULL CONSTRAINT PK_sn_master PRIMARY KEY,
    serial_no     varchar(20)   NOT NULL CONSTRAINT UQ_sn_master UNIQUE,   -- 'HF' + yyww + 5 digits
    item_id       int           NOT NULL CONSTRAINT FK_sn_item REFERENCES dbo.itm_master(item_id),
    wo_id         int           NOT NULL CONSTRAINT FK_sn_wo REFERENCES dbo.wo_header(wo_id),
    status        char(3)       NOT NULL,          -- WIP, FG, SHP shipped, SCR scrapped
    create_dt     datetime2(0)  NOT NULL
);
GO
CREATE TABLE dbo.sn_master_ud (                    -- UD companion, see guide 7.3
    sn_id         int           NOT NULL CONSTRAINT PK_sn_master_ud PRIMARY KEY
                                CONSTRAINT FK_sn_ud REFERENCES dbo.sn_master(sn_id),
    ud_reel_no    varchar(12)   NULL               -- keyed by Cutting, trunks only
);
GO
CREATE TABLE dbo.emp_master (
    emp_no        char(5)       NOT NULL CONSTRAINT PK_emp_master PRIMARY KEY,   -- zero-filled
    last_name     varchar(30)   NOT NULL,
    first_name    varchar(20)   NULL,
    dept          varchar(6)    NOT NULL,
    status        char(1)       NOT NULL
);
GO
CREATE TABLE dbo.qc_char (                         -- inspection characteristics
    char_code     varchar(8)    NOT NULL CONSTRAINT PK_qc_char PRIMARY KEY,
    descr         varchar(40)   NOT NULL,
    uom           varchar(2)    NOT NULL
);
GO
CREATE TABLE dbo.qc_spec (                         -- what we promised the customer, by item
    item_id       int           NOT NULL CONSTRAINT FK_qcs_item REFERENCES dbo.itm_master(item_id),
    char_code     varchar(8)    NOT NULL CONSTRAINT FK_qcs_char REFERENCES dbo.qc_char(char_code),
    rev           smallint      NOT NULL,
    limit_type    char(1)       NOT NULL,          -- U = value may not exceed limit, L = may not fall below
    limit_value   decimal(7,2)  NOT NULL,
    status        char(1)       NOT NULL,          -- A active, O obsolete (one active rev per item/char)
    CONSTRAINT PK_qc_spec PRIMARY KEY (item_id, char_code, rev)
);
GO
CREATE TABLE dbo.qc_disp (
    disp_code     char(3)       NOT NULL CONSTRAINT PK_qc_disp PRIMARY KEY,
    descr         varchar(40)   NOT NULL,
    blocks_ship   char(1)       NOT NULL           -- Y = serial cannot be picked
);
GO

/* ---------- inbound interface (guide 7.4) -------------------------------- */

CREATE TABLE dbo.ifc_source (
    source_code   char(4)       NOT NULL CONSTRAINT PK_ifc_source PRIMARY KEY,
    descr         varchar(40)   NOT NULL,
    active        char(1)       NOT NULL CONSTRAINT DF_ifc_src_act DEFAULT 'Y'
);
GO
CREATE TABLE dbo.ifc_qc_hdr (
    ifc_id        int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ifc_qc_hdr PRIMARY KEY,
    batch_no      int           NOT NULL,
    source_code   char(4)       NOT NULL CONSTRAINT FK_ifc_qc_src REFERENCES dbo.ifc_source(source_code),
    ext_ref       varchar(30)   NOT NULL,          -- sender's own key for the inspection
    serial_no     varchar(20)   NOT NULL,
    wo_no         varchar(10)   NOT NULL,
    insp_type     char(3)       NOT NULL,          -- RCV, INP, FIN
    insp_dt       datetime2(0)  NOT NULL,          -- site local time
    emp_no        char(5)       NOT NULL,
    disp_code     char(3)       NOT NULL,
    note          varchar(80)   NULL,
    ifc_status    char(1)       NOT NULL CONSTRAINT CK_ifc_qc_st CHECK (ifc_status IN ('H','N','P','E')),
    err_text      varchar(200)  NULL,              -- set by the import service
    create_dt     datetime2(0)  NOT NULL CONSTRAINT DF_ifc_qc_cr DEFAULT SYSDATETIME(),
    CONSTRAINT UQ_ifc_qc_hdr UNIQUE (source_code, ext_ref)
);
GO
CREATE TABLE dbo.ifc_qc_dtl (
    ifc_id        int           NOT NULL CONSTRAINT FK_ifc_qc_dtl REFERENCES dbo.ifc_qc_hdr(ifc_id),
    line_no       smallint      NOT NULL,          -- 1, 2, 3 ... within ifc_id
    char_code     varchar(8)    NOT NULL,
    position_code char(3)       NOT NULL,          -- end + 2-digit fiber: A01, B12
    meas_value    decimal(7,2)  NOT NULL,
    uom           varchar(2)    NOT NULL,
    in_spec       char(1)       NOT NULL,          -- Y/N against the active qc_spec row
    CONSTRAINT PK_ifc_qc_dtl PRIMARY KEY (ifc_id, line_no)
);
GO

/* ---------- customization catalog and vendor procedures ------------------ */

CREATE TABLE dbo.cv_ud_catalog (
    entity        sysname       NOT NULL,          -- base table name, e.g. 'sn_master'
    column_name   sysname       NOT NULL,
    datatype      varchar(30)   NOT NULL,
    label         varchar(40)   NOT NULL,          -- caption on forms and reports
    CONSTRAINT PK_cv_ud_catalog PRIMARY KEY (entity, column_name)
);
GO
/* Signatures only; bodies are encrypted by Corvane.

   dbo.cv_add_ud_column      @entity sysname, @column_name sysname,
                             @datatype varchar(30), @label varchar(40)
   dbo.cv_register_source    @source_code char(4), @descr varchar(40)
   dbo.cv_next_batch         @source_code char(4), @batch_no int OUTPUT
*/
```

## lumatest\_extract\_2026-07-06\_to\_07-10.xlsx

[Open the file](inputs/lumatest_extract_2026-07-06_to_07-10.xlsx) · Excel workbook, 187 KB

**Sheet: About**

| Source | HFI-TEST02, database LumaTest, schema lt |
|---|---|
| Pulled | Friday, July 10, 2026, 6:10 p.m. Eastern, by E. Ryan |
| Selection | Every session started on or after Monday, July 6, with its unit results and measurements |
| Times | UTC, as stored |
| Station | 4 rows |
| Operator | 5 rows |
| TestPlan | 6 rows |
| TestSession | 45 rows |
| UnitResult | 300 rows |
| Measurement | 5186 rows |

**Sheet: Station**

| StationID | StationName | SoftwareVer | Location |
|---|---|---|---|
| 1 | TEST-01 | 4.2.1 | Cords line 1 |
| 2 | TEST-02 | 4.2.1 | Cords line 2 |
| 3 | TEST-03 | 3.9.4 | Cords line 2 |
| 4 | TEST-04 | 4.2.1 | Trunk cell |

**Sheet: Operator**

| OperatorID | LoginName | FullName | BadgeNo |
|---|---|---|---|
| 11 | rduncan | Rosemary Duncan | 417 |
| 12 | yrodriguez | Yasmin Rodriguez | 388 |
| 15 | rcoleman | Ravi Coleman | 1026 |
| 18 | msanchez | Mason Sanchez (agency) | T14 |
| 2 | bench | Shared bench login |   |

**Sheet: TestPlan**

| PlanID | PlanCode | Description | MaxIL | MinRL |
|---|---|---|---|---|
| 101 | SM-UPC-2W | Singlemode UPC, 1310/1550 | 0.3 | 50 |
| 102 | SM-APC-2W | Singlemode APC, 1310/1550 | 0.3 | 60 |
| 103 | SM-UPC-1W | Singlemode UPC, 1550 only (quick check) | 0.3 | 50 |
| 104 | SM-APC-3W | Singlemode APC, 1310/1550/1625 | 0.3 | 60 |
| 110 | MM-2W | Multimode, 850/1300, loss only | 0.3 |   |
| 120 | MPO12-APC-2W | MPO 12 fiber APC, 1310/1550 | 0.35 | 60 |

**Sheet: TestSession**

| SessionID | StationID | OperatorID | PlanID | JobText | PartText | StartedUtc | EndedUtc | Status |
|---|---|---|---|---|---|---|---|---|
| 6611 | 1 | 11 | 101 | REF |   | 2026-07-06 10:48 | 2026-07-06 11:00 | 1 |
| 6612 | 3 | 15 | 101 |   |   | 2026-07-06 10:49 | 2026-07-06 10:58 | 1 |
| 6613 | 2 | 12 | 102 | REF |   | 2026-07-06 10:50 | 2026-07-06 10:58 | 1 |
| 6614 | 1 | 11 | 101 | WO00048213 | HFI-LC2LCU-SM-003M | 2026-07-06 11:06 | 2026-07-06 12:33 | 1 |
| 6615 | 2 | 12 | 102 | 48226 | HFI-SC1SCA-SM-005M | 2026-07-06 11:12 | 2026-07-06 12:08 | 1 |
| 6616 | 3 | 15 | 101 | 48219-00 | LC2LCU 10M | 2026-07-06 11:20 | 2026-07-06 11:58 | 1 |
| 6617 | 1 | 11 | 101 | WO00048213 | HFI-LC2LCU-SM-003M | 2026-07-06 17:10 | 2026-07-06 17:28 | 1 |
| 6618 | 1 | 15 | 101 | eng sample |   | 2026-07-06 18:30 | 2026-07-06 18:39 | 1 |
| 6619 | 3 | 18 | 101 | 48213 | LC2LCU 3M | 2026-07-06 20:02 | 2026-07-06 20:46 | 1 |
| 6620 | 1 | 11 | 101 | REF |   | 2026-07-07 10:48 | 2026-07-07 10:56 | 1 |
| 6621 | 2 | 12 | 102 | REF |   | 2026-07-07 10:49 | 2026-07-07 10:57 | 1 |
| 6622 | 4 | 15 | 120 | REF |   | 2026-07-07 10:50 | 2026-07-07 11:07 | 1 |
| 6623 | 1 | 11 | 101 | WO00048213 | HFI-LC2LCU-SM-003M | 2026-07-07 11:05 | 2026-07-07 11:47 | 1 |
| 6624 | 2 | 12 | 102 |   | HFI-SC1SCA-SM-005M | 2026-07-07 11:15 | 2026-07-07 12:01 | 1 |
| 6625 | 4 | 15 | 120 | 48238 | HFI-MP12A-SM-015M | 2026-07-07 11:30 | 2026-07-07 12:09 | 1 |
| 6626 | 3 | 18 | 103 | 48219 | LC2LCU 10M | 2026-07-07 19:50 | 2026-07-07 20:00 | 1 |
| 6627 | 3 | 18 | 101 | 48219 | LC2LCU 10M | 2026-07-07 21:05 | 2026-07-07 21:25 | 1 |
| 6628 | 1 | 2 | 101 | 48231 | 70-4412-03 | 2026-07-07 23:10 | 2026-07-08 00:04 | 1 |
| 6629 | 1 | 11 | 101 | REF |   | 2026-07-08 10:48 | 2026-07-08 11:00 | 1 |
| 6630 | 2 | 12 | 102 | REF |   | 2026-07-08 10:49 | 2026-07-08 10:57 | 1 |
| 6631 | 3 | 15 | 101 |   |   | 2026-07-08 10:50 | 2026-07-08 11:00 | 1 |
| 6632 | 3 | 15 | 101 | WO48231 | 70-4412-03 | 2026-07-08 11:08 | 2026-07-08 11:42 | 1 |
| 6633 | 2 | 12 | 102 | 48226 | HFI-SC1SCA-SM-005M | 2026-07-08 11:14 | 2026-07-08 11:24 | 1 |
| 6634 | 2 | 12 | 110 | 48240 | HFI-LC2LCM-OM4-003M | 2026-07-08 11:40 | 2026-07-08 12:43 | 1 |
| 6635 | 3 | 15 | 101 | WO00048219 | LC2LCU 10M | 2026-07-08 13:30 | 2026-07-08 13:47 | 1 |
| 6636 | 1 | 11 | 101 | 48244 | 70-4518-01 | 2026-07-08 14:05 | 2026-07-08 14:24 | 1 |
| 6637 | 4 | 15 | 120 | 48238 | HFI-MP12A-SM-015M | 2026-07-08 16:20 | 2026-07-08 17:09 | 1 |
| 6638 | 1 | 18 | 101 | 48198 | HFI-LC2LCU-SM-003M | 2026-07-08 19:45 | 2026-07-08 20:14 | 1 |
| 6639 | 1 | 18 | 101 | 48231 | 70-4412-03 | 2026-07-08 20:25 | 2026-07-08 21:08 | 1 |
| 6640 | 3 | 2 | 101 | 48247 | ECON | 2026-07-09 00:40 | 2026-07-09 00:52 | 2 |
| 6641 | 1 | 11 | 101 | REF |   | 2026-07-09 10:48 | 2026-07-09 10:54 | 1 |
| 6642 | 2 | 12 | 102 | REF |   | 2026-07-09 10:49 | 2026-07-09 10:55 | 1 |
| 6643 | 4 | 15 | 120 | REF |   | 2026-07-09 10:50 | 2026-07-09 11:07 | 1 |
| 6644 | 1 | 11 | 101 | 48247 | HFI-LC2LCU-SM-ECON | 2026-07-09 11:04 | 2026-07-09 11:59 | 1 |
| 6645 | 2 | 12 | 110 | WO00048240 | HFI-LC2LCM-OM4-003M | 2026-07-09 11:10 | 2026-07-09 11:56 | 1 |
| 6646 | 4 | 15 | 120 | 48238-00 | HFI-MP12A-SM-015M | 2026-07-09 11:45 | 2026-07-09 12:24 | 1 |
| 6647 | 1 | 11 | 101 | 48213 | HFI-LC2LCU-SM-003M | 2026-07-09 15:30 | 2026-07-09 15:45 | 1 |
| 6648 | 2 | 2 | 104 | 48252 | HFI-SC2SCA-SM-003M | 2026-07-09 19:40 | 2026-07-09 20:27 | 1 |
| 6649 | 3 | 18 | 101 | 48247 | ECON | 2026-07-09 20:15 | 2026-07-09 20:44 | 1 |
| 6650 | 1 | 11 | 101 | REF |   | 2026-07-10 10:48 | 2026-07-10 10:56 | 1 |
| 6651 | 2 | 12 | 102 | REF |   | 2026-07-10 10:49 | 2026-07-10 10:58 | 1 |
| 6652 | 2 | 12 | 104 | 48252 | HFI-SC2SCA-SM-003M | 2026-07-10 11:06 | 2026-07-10 11:35 | 1 |
| 6653 | 1 | 11 | 101 | 48247 | HFI-LC2LCU-SM-ECON | 2026-07-10 12:02 | 2026-07-10 12:08 | 1 |
| 6654 | 4 | 15 | 120 | 48238 | HFI-MP12A-SM-015M | 2026-07-10 13:15 | 2026-07-10 13:26 | 1 |
| 6655 | 1 | 18 | 101 | 48255 | HFI-LC2LCU-SM-010M | 2026-07-10 21:18 |   | 0 |

**Sheet: UnitResult**

| UnitResultID | SessionID | SerialText | AttemptNo | TestedUtc | Result | FailCode | VoidFlag | VoidReason |
|---|---|---|---|---|---|---|---|---|
| 184302 | 6611 | GOLD-LC-01 | 1 | 2026-07-06 10:53 | P |   | 0 |   |
| 184303 | 6613 | GOLD-SC-01 | 1 | 2026-07-06 10:53 | P |   | 0 |   |
| 184304 | 6612 | GOLD-LC-02 | 1 | 2026-07-06 10:53 | P |   | 0 |   |
| 184305 | 6614 | HF262700102 | 1 | 2026-07-06 11:11 | P |   | 0 |   |
| 184306 | 6614 | HF262700103 | 1 | 2026-07-06 11:14 | P |   | 0 |   |
| 184307 | 6614 | HF262700104 | 1 | 2026-07-06 11:16 | P |   | 0 |   |
| 184308 | 6615 | SHF262700174 | 1 | 2026-07-06 11:16 | P |   | 0 |   |
| 184309 | 6614 | HF262700105 | 1 | 2026-07-06 11:18 | F | IL | 0 |   |
| 184310 | 6615 | SHF262700175 | 1 | 2026-07-06 11:18 | P |   | 0 |   |
| 184311 | 6615 | SHF262700176 | 1 | 2026-07-06 11:20 | P |   | 0 |   |
| 184312 | 6614 | HF262700106 | 1 | 2026-07-06 11:21 | P |   | 0 |   |
| 184313 | 6615 | SHF262700177 | 1 | 2026-07-06 11:22 | P |   | 0 |   |
| 184314 | 6614 | HF262700107 | 1 | 2026-07-06 11:24 | P |   | 0 |   |
| 184315 | 6615 | SHF262700178 | 1 | 2026-07-06 11:24 | P |   | 0 |   |
| 184316 | 6616 | HF2627-00150 | 1 | 2026-07-06 11:25 | P |   | 0 |   |
| 184317 | 6615 | SHF262700179 | 1 | 2026-07-06 11:26 | P |   | 0 |   |
| 184318 | 6614 | HF262700108 | 1 | 2026-07-06 11:27 | P |   | 0 |   |
| 184319 | 6615 | SHF262700180 | 1 | 2026-07-06 11:28 | F | IL | 0 |   |
| 184320 | 6616 | HF2627-00151 | 1 | 2026-07-06 11:28 | P |   | 0 |   |
| 184321 | 6614 | HF262700109 | 1 | 2026-07-06 11:29 | P |   | 0 |   |
| 184322 | 6615 | SHF262700181 | 1 | 2026-07-06 11:30 | P |   | 0 |   |
| 184323 | 6616 | HF2627-00152 | 1 | 2026-07-06 11:30 | P |   | 0 |   |
| 184324 | 6614 | HF262700110 | 1 | 2026-07-06 11:31 | P |   | 0 |   |
| 184325 | 6615 | SHF262700182 | 1 | 2026-07-06 11:31 | P |   | 0 |   |
| 184326 | 6616 | HF2627-00153 | 1 | 2026-07-06 11:33 | P |   | 0 |   |
| 184327 | 6615 | SHF262700183 | 1 | 2026-07-06 11:34 | P |   | 0 |   |
| 184328 | 6614 | HF262700111 | 1 | 2026-07-06 11:34 | P |   | 0 |   |
| 184329 | 6616 | HF2627-00154 | 1 | 2026-07-06 11:35 | F | RL | 0 |   |
| 184330 | 6615 | SHF262700184 | 1 | 2026-07-06 11:36 | P |   | 0 |   |
| 184331 | 6614 | HF262700112 | 1 | 2026-07-06 11:36 | P |   | 0 |   |
| 184332 | 6615 | SHF262700185 | 1 | 2026-07-06 11:37 | P |   | 0 |   |
| 184333 | 6614 | HF262700113 | 1 | 2026-07-06 11:38 | F | RL | 0 |   |
| 184334 | 6616 | HF2627-00155 | 1 | 2026-07-06 11:38 | P |   | 0 |   |
| 184335 | 6615 | SHF262700186 | 1 | 2026-07-06 11:39 | P |   | 0 |   |
| 184336 | 6615 | SHF262700187 | 1 | 2026-07-06 11:41 | P |   | 0 |   |
| 184337 | 6614 | HF262700114 | 1 | 2026-07-06 11:41 | P |   | 0 |   |
| 184338 | 6616 | HF2627-00156 | 1 | 2026-07-06 11:41 | P |   | 0 |   |
| 184339 | 6616 | HF2627-00157 | 1 | 2026-07-06 11:44 | P |   | 0 |   |
| 184340 | 6616 | HF2627-00158 | 1 | 2026-07-06 11:47 | P |   | 0 |   |
| 184341 | 6616 | HF2627-00159 | 1 | 2026-07-06 11:49 | F | IL | 0 |   |
| 184342 | 6616 | HF2627-00160 | 1 | 2026-07-06 11:51 | P |   | 0 |   |
| 184343 | 6615 | SHF262700188 | 1 | 2026-07-06 11:52 | F | VIS | 0 |   |
| 184344 | 6616 | HF2627-00161 | 1 | 2026-07-06 11:53 | P |   | 0 |   |
| 184345 | 6615 | SHF262700189 | 1 | 2026-07-06 11:54 | P |   | 0 |   |
| 184346 | 6614 | HF262700115 | 1 | 2026-07-06 11:55 | P |   | 0 |   |
| 184347 | 6615 | SHF262700190 | 1 | 2026-07-06 11:55 | P |   | 0 |   |
| 184348 | 6614 | HF262700116 | 1 | 2026-07-06 11:57 | P |   | 0 |   |
| 184349 | 6615 | SHF262700191 | 1 | 2026-07-06 11:57 | P |   | 0 |   |
| 184350 | 6615 | SHF262700192 | 1 | 2026-07-06 11:59 | P |   | 0 |   |
| 184351 | 6615 | SHF262700193 | 1 | 2026-07-06 12:01 | P |   | 0 |   |
| 184352 | 6614 | HF262700117 | 1 | 2026-07-06 12:08 | P |   | 0 |   |
| 184353 | 6614 | HF262700118 | 1 | 2026-07-06 12:11 | P |   | 0 |   |
| 184354 | 6614 | HF262700119 | 1 | 2026-07-06 12:14 | P |   | 0 |   |
| 184355 | 6614 | HF262700120 | 1 | 2026-07-06 12:16 | P |   | 0 |   |
| 184356 | 6614 | HF262700121 | 1 | 2026-07-06 12:17 | F | VIS | 0 |   |
| 184357 | 6614 | HF262700122 | 1 | 2026-07-06 12:20 | P |   | 0 |   |
| 184358 | 6614 | HF262700123 | 1 | 2026-07-06 12:22 | P |   | 0 |   |
| 184359 | 6614 | HF262700124 | 1 | 2026-07-06 12:24 | P |   | 0 |   |
| 184360 | 6614 | HF262700125 | 1 | 2026-07-06 12:27 | P |   | 0 |   |

… (241 more rows in the original file)

**Sheet: Measurement**

| MeasurementID | UnitResultID | EndLabel | FiberNo | WavelengthNm | MeasType | Value |
|---|---|---|---|---|---|---|
| 2290411 | 184302 | A | 1 | 1310 | IL | 0.097 |
| 2290412 | 184302 | A | 1 | 1310 | RL | 59.24 |
| 2290413 | 184302 | A | 1 | 1550 | IL | 0.107 |
| 2290414 | 184302 | A | 1 | 1550 | RL | 59.05 |
| 2290415 | 184302 | A | 2 | 1310 | IL | 0.13 |
| 2290416 | 184302 | A | 2 | 1310 | RL | 60.24 |
| 2290417 | 184302 | A | 2 | 1550 | IL | 0.166 |
| 2290418 | 184302 | A | 2 | 1550 | RL | 58.31 |
| 2290419 | 184302 | B | 1 | 1310 | IL | 0.051 |
| 2290420 | 184302 | B | 1 | 1310 | RL | 56.38 |
| 2290421 | 184302 | B | 1 | 1550 | IL | 0.076 |
| 2290422 | 184302 | B | 1 | 1550 | RL | 56.95 |
| 2290423 | 184302 | B | 2 | 1310 | IL | 0.226 |
| 2290424 | 184302 | B | 2 | 1310 | RL | 56.86 |
| 2290425 | 184302 | B | 2 | 1550 | IL | 0.126 |
| 2290426 | 184302 | B | 2 | 1550 | RL | 58.13 |
| 2290427 | 184303 | A | 1 | 1310 | IL | 0.06 |
| 2290428 | 184303 | A | 1 | 1310 | RL | 65.35 |
| 2290429 | 184303 | A | 1 | 1550 | IL | 0.151 |
| 2290430 | 184303 | A | 1 | 1550 | RL | 68.28 |
| 2290431 | 184303 | B | 1 | 1310 | IL | 0.102 |
| 2290432 | 184303 | B | 1 | 1310 | RL | 65.89 |
| 2290433 | 184303 | B | 1 | 1550 | IL | 0.259 |
| 2290434 | 184303 | B | 1 | 1550 | RL | 65.61 |
| 2290435 | 184304 | A | 1 | 1310 | IL | 0.182 |
| 2290436 | 184304 | A | 1 | 1310 | RL | -57.46 |
| 2290437 | 184304 | A | 1 | 1550 | IL | 0.069 |
| 2290438 | 184304 | A | 1 | 1550 | RL | -56.15 |
| 2290439 | 184304 | A | 2 | 1310 | IL | 0.224 |
| 2290440 | 184304 | A | 2 | 1310 | RL | -55.61 |
| 2290441 | 184304 | A | 2 | 1550 | IL | 0.074 |
| 2290442 | 184304 | A | 2 | 1550 | RL | -54.89 |
| 2290443 | 184304 | B | 1 | 1310 | IL | 0.214 |
| 2290444 | 184304 | B | 1 | 1310 | RL | -55.92 |
| 2290445 | 184304 | B | 1 | 1550 | IL | 0.177 |
| 2290446 | 184304 | B | 1 | 1550 | RL | -56.9 |
| 2290447 | 184304 | B | 2 | 1310 | IL | 0.123 |
| 2290448 | 184304 | B | 2 | 1310 | RL | -57.09 |
| 2290449 | 184304 | B | 2 | 1550 | IL | 0.158 |
| 2290450 | 184304 | B | 2 | 1550 | RL | -58.62 |
| 2290451 | 184305 | A | 1 | 1310 | IL | 0.091 |
| 2290452 | 184305 | A | 1 | 1310 | RL | 56.87 |
| 2290453 | 184305 | A | 1 | 1550 | IL | 0.118 |
| 2290454 | 184305 | A | 1 | 1550 | RL | 58.11 |
| 2290455 | 184305 | A | 2 | 1310 | IL | 0.203 |
| 2290456 | 184305 | A | 2 | 1310 | RL | 57.97 |
| 2290457 | 184305 | A | 2 | 1550 | IL | 0.134 |
| 2290458 | 184305 | A | 2 | 1550 | RL | 57.79 |
| 2290459 | 184305 | B | 1 | 1310 | IL | 0.256 |
| 2290460 | 184305 | B | 1 | 1310 | RL | 60.12 |
| 2290461 | 184305 | B | 1 | 1550 | IL | 0.053 |
| 2290462 | 184305 | B | 1 | 1550 | RL | 56.35 |
| 2290463 | 184305 | B | 2 | 1310 | IL | 0.08 |
| 2290464 | 184305 | B | 2 | 1310 | RL | 58.27 |
| 2290465 | 184305 | B | 2 | 1550 | IL | 0.126 |
| 2290466 | 184305 | B | 2 | 1550 | RL | 56.58 |
| 2290467 | 184306 | A | 1 | 1310 | IL | 0.071 |
| 2290468 | 184306 | A | 1 | 1310 | RL | 57.89 |
| 2290469 | 184306 | A | 1 | 1550 | IL | 0.137 |

… (5,127 more rows in the original file)

## lumatest\_tables.sql

[Open the file](inputs/lumatest_tables.sql) · SQL code, 4 KB

```
/* ---------------------------------------------------------------------------
   LumaTest Station Manager 4.2  -  database LumaTest  (server HFI-TEST02)
   Scripted by E. Ryan, 10-Jul-2026. Comments are from the LumaTest
   data dictionary (doc LT-DD-42) unless initialed.
   SQL Server 2019 Express.  Collation: Latin1_General_CI_AS
   Vendor terms: read only. No objects, columns or triggers may be added here.
   --------------------------------------------------------------------------- */

CREATE TABLE lt.Station (
    StationID     int            NOT NULL PRIMARY KEY,
    StationName   nvarchar(20)   NOT NULL,
    SoftwareVer   nvarchar(10)   NOT NULL,
    Location      nvarchar(30)   NULL
);
GO
CREATE TABLE lt.Operator (
    OperatorID    int            NOT NULL PRIMARY KEY,
    LoginName     nvarchar(30)   NOT NULL,
    FullName      nvarchar(60)   NULL,
    BadgeNo       nvarchar(10)   NULL
);
GO
CREATE TABLE lt.TestPlan (
    PlanID        int            NOT NULL PRIMARY KEY,
    PlanCode      nvarchar(20)   NOT NULL,
    Description   nvarchar(80)   NULL,
    MaxIL         decimal(7,3)   NULL,             -- dB, same limit at every wavelength
    MinRL         decimal(7,3)   NULL              -- dB
);
GO
CREATE TABLE lt.TestSession (                      -- one operator, one station, one job
    SessionID     int            NOT NULL PRIMARY KEY,
    StationID     int            NOT NULL REFERENCES lt.Station(StationID),
    OperatorID    int            NOT NULL REFERENCES lt.Operator(OperatorID),
    PlanID        int            NOT NULL REFERENCES lt.TestPlan(PlanID),
    JobText       nvarchar(40)   NULL,             -- free text at the station
    PartText      nvarchar(40)   NULL,             -- free text at the station
    StartedUtc    datetime2(3)   NOT NULL,
    EndedUtc      datetime2(3)   NULL,
    Status        tinyint        NOT NULL          -- 0 open, 1 complete, 2 aborted
);
GO
CREATE TABLE lt.UnitResult (                       -- one attempt at one unit
    UnitResultID  bigint         NOT NULL PRIMARY KEY,   -- assigned when the station syncs, which may be
                                                         -- later than the test if the network was down
    SessionID     int            NOT NULL REFERENCES lt.TestSession(SessionID),
    SerialText    nvarchar(40)   NOT NULL,         -- scanned or typed
    AttemptNo     int            NOT NULL,         -- counts per station; restarts at 1 on another station
    TestedUtc     datetime2(3)   NOT NULL,
    Result        char(1)        NOT NULL,         -- P pass, F fail, A abandoned by operator
    FailCode      nvarchar(5)    NULL,             -- IL, RL, VIS (end-face inspection, done before any reading)
    VoidFlag      bit            NOT NULL DEFAULT 0,
    VoidReason    nvarchar(80)   NULL
);
GO
CREATE TABLE lt.Measurement (
    MeasurementID bigint         NOT NULL PRIMARY KEY,
    UnitResultID  bigint         NOT NULL REFERENCES lt.UnitResult(UnitResultID),
    EndLabel      char(1)        NOT NULL,         -- A or B
    FiberNo       smallint       NOT NULL,
    WavelengthNm  smallint       NOT NULL,
    MeasType      char(2)        NOT NULL,         -- IL insertion loss, RL return loss
    Value         decimal(7,3)   NOT NULL          -- dB. Software 3.x writes RL as reflectance (negative);
                                                   -- 4.x writes it as return loss (positive)
);
GO
CREATE INDEX IX_Measurement_UnitResult ON lt.Measurement (UnitResultID);
CREATE INDEX IX_UnitResult_Session     ON lt.UnitResult (SessionID);
CREATE INDEX IX_TestSession_Ended      ON lt.TestSession (EndedUtc);
GO
```
