# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DB-004\_Stored\_Procedure\_Standard.docx

[Open the file](inputs/DB-004_Stored_Procedure_Standard.docx) · Word document, 38 KB

Applies to every stored procedure, view and function in a LotLine database. Read with DB-002 (naming) and DB-003 (tables and indexes).

#### 1. Names and headers

1.1 Procedures are named usp_VerbNoun in the schema that owns the data. Two-part names everywhere. Every object opens with a header giving its name, each change, date and initials.

1.2 Keywords in capitals, four-space indent, one column per line in long lists, aliases with AS.

#### 2. Settings

2.1 Every procedure starts with SET NOCOUNT ON. Procedures that change data also use SET XACT_ABORT ON.

#### 3. Reads

3.1 Reporting and inquiry procedures read with WITH (NOLOCK) on every table so that they do not block the scanners.

3.2 Every join between tenant tables carries TenantID.

#### 4. Loops

4.1 No cursors and no WHILE loops. Parent-child chains are walked with a recursive common table expression.

#### 5. Transactions and errors

5.1 Every procedure that writes to a permanent table uses this frame:

BEGIN TRY  
BEGIN TRANSACTION;  
-- work  
COMMIT TRANSACTION;  
END TRY  
BEGIN CATCH  
IF @@TRANCOUNT \> 0 ROLLBACK TRANSACTION;  
THROW;  
END CATCH;

#### 6. Shared logic

6.1 The same logic is not written twice. A procedure that needs the rows another procedure returns captures them with INSERT ... EXEC.

#### 7. Results

7.1 A released result set is a contract: same columns, same order, same types. New parameters go at the end and have defaults.

#### 8. Times

8.1 Columns ending in Utc hold UTC. Anything shown to a plant is in the plant's local time. All current plants are on Central time.

#### 9. Release scripts

9.1 One file per change. It can be run twice without harm, and it leaves the same roles able to run what they could run before. New objects include their grants.

#### 10. Departures from this standard

10.1 Allowed where there is a reason. State the rule and the reason in the object's header and in the cover note for the change.

## FW\_Ticket\_48117\_Sheffield\_trace.eml

[Open the file](inputs/FW_Ticket_48117_Sheffield_trace.eml) · email, 5 KB

```
From: Tyrone Mills <tmills@turkeycreekdata.com>
To: Maxine Graham <mgraham@turkeycreekdata.com>
Cc: Carolyn Moore <cmoore@turkeycreekdata.com>, Sophia Bell <sbell@turkeycreekdata.com>
Date: Wed, 12 Aug 2026 17:22:00 -0500
Subject: FW: Ticket 48117 - Sheffield trace will not finish

Maxine,

Passing this one up. What we know:

- Trace forward on HW26049B and on HW26051S, supplier Prairie Crown, tenant 14.
  From the desktop client both give "Query timeout expired" at 30 seconds.
  Run by hand with no timeout, HW26051S ended with
  Msg 530: "The statement terminated. The maximum recursion 100 has been
  exhausted before statement completion." I stopped the other at 6 minutes.
- So that Luz had something yesterday, I ran a temporary copy of the procedure
  that stops after two levels, for both lots, and sent her the finished goods
  below. I told her it was interim.

Tyrone Mills
Support Lead, Turkey Creek Data Systems

---------- Interim list sent 11 Aug 2026 16:40, 90 finished lots ----------

26005-2A  FG-BT205-25       26062-1B  FG-BR101-50       26125-2A  FG-BT204-65
26006-2A  FG-BT204-65       26070-4A  FG-PL401-122      26126-3A  FG-SE304-25
26012-1A  FG-BR103-50       26075-3A  FG-SE302-25       26132-2A  FG-BT203-25
26013-2A  FG-BT201-25       26077-2A  FG-BT201-25       26132-3A  FG-SE303-25
26013-2B  FG-BT204-65       26078-3A  FG-SE301-25       26134-1A  FG-BR103-50
26014-1A  FG-BR102-25       26082-3A  FG-SE302-25       26135-3A  FG-SE304-25
26021-1A  FG-BR101-50       26084-3A  FG-SE303-25       26138-2A  FG-BT203-25
26021-2A  FG-BT202-50       26085-1B  FG-BR105-50       26152-2B  FG-BT205-25
26027-2A  FG-BT204-65       26086-3A  FG-SE304-25       26154-1A  FG-BR104-25
26028-2A  FG-BT201-25       26089-1A  FG-BR101-50       26154-2B  FG-BT201-25
26029-1A  FG-BR101-50       26089-3A  FG-SE302-25       26160-1A  FG-BR102-25
26030-2A  FG-BT205-25       26091-2A  FG-BT201-25       26163-2A  FG-BT205-25
26033-2A  FG-BT203-25       26091-3A  FG-SE302-25       26166-1B  FG-BR101-50
26035-2A  FG-BT203-25       26092-3A  FG-SE304-25       26173-2A  FG-BT204-65
26041-2B  FG-BT202-50       26093-2B  FG-BT202-50       26176-1B  FG-BR105-50
26043-2A  FG-BT203-25       26097-3A  FG-SE304-25       26177-1A  FG-BR101-50
26048-1A  FG-BR102-25       26098-1A  FG-BR106-25       26177-2B  FG-BT201-25
26056-1A  FG-BR106-25       26098-3A  FG-SE304-25       26180-2A  FG-BT204-65
26056-1B  FG-BR102-25       26103-3A  FG-SE304-25       26181-2A  FG-BT205-25
26056-2A  FG-BT202-50       26105-1A  FG-BR105-50       26187-1B  FG-BR106-25
26057-1A  FG-BR103-50       26106-3A  FG-SE303-25       26189-2B  FG-BT205-25
26057-1B  FG-BR105-50       26110-2A  FG-BT204-65       26190-1B  FG-BR103-50
26058-1A  FG-BR101-50       26112-3A  FG-SE303-25       26190-2B  FG-BT203-25
26058-1B  FG-BR102-25       26114-2A  FG-BT201-25       26191-1A  FG-BR105-50
26058-2B  FG-BT201-25       26117-2B  FG-BT203-25       26197-2A  FG-BT205-25
26061-1A  FG-BR101-50       26117-3A  FG-SE304-25       26204-2A  FG-BT202-50
26061-1B  FG-BR102-25       26121-3A  FG-SE304-25       26205-1A  FG-BR103-50
26061-2A  FG-BT201-25       26124-1B  FG-BR102-25       26211-2A  FG-BT205-25
26061-3A  FG-SE301-25       26125-1A  FG-BR102-25       26216-1B  FG-BR106-25
26062-1A  FG-BR104-25       26125-1B  FG-BR105-50       26222-2B  FG-BT201-25

---------- Forwarded message ----------
From: Luz Pruitt <lpruitt@sheffieldbreading.com>
Sent: Wednesday, August 12, 2026 3:48 PM
To: Tyrone Mills <tmills@turkeycreekdata.com>
Subject: RE: Ticket 48117 - Sheffield trace will not finish

Tyrone,

Thank you for the interim list. Rachel has those lots on hold, here and at the
outside warehouse, and nothing at all has gone out the door since the notice
came in yesterday morning. The lines are still running.

I have not called any customers. I would rather make one round of calls from a
list I can stand behind than two. Some of what is on the interim list surprises
me, and I will be asked why each lot is on it. Please send the full one as soon
as you have it, with the customers and the pounds.

Our recall plan is attached to the ticket along with the mill's letter.

Luz Pruitt
QA and Food Safety Manager
Sheffield Breading & Seasoning, Inc.

> From: Tyrone Mills
> Sent: Tuesday, August 11, 2026 4:40 PM
> To: Luz Pruitt
> Subject: Ticket 48117 - Sheffield trace will not finish
>
> Luz, the full trace is not finishing on our side. Here is an interim list
> for the two lots on the letter. Treat it as a starting point only.
```

## InvTxn.csv

[Open the file](inputs/InvTxn.csv) · CSV table, 857 KB

| TenantID | TxnID | TxnType | LotID | LocationID | WorkOrderID | ShipmentID | Qty | Uom | TxnUtc | IssueMethod | VoidOfTxnID | RefNo | UserName |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 418077315 | OPN | 20411 | 101 |   |   | 38400 | LB | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077316 | OPN | 20412 | 102 |   |   | 51200 | LB | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418077325 | OPN | 20413 | 103 |   |   | 29500 | LB | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418077326 | OPN | 20414 | 202 |   |   | 320 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077327 | OPN | 20415 | 201 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077358 | OPN | 20416 | 202 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077359 | OPN | 20417 | 201 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077364 | OPN | 20418 | 202 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077424 | OPN | 20419 | 201 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077425 | OPN | 20420 | 202 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077456 | OPN | 20421 | 201 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418077458 | OPN | 20422 | 202 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077459 | OPN | 20423 | 201 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077460 | OPN | 20426 | 202 |   |   | 5 | SS | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077469 | OPN | 20427 | 202 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418077478 | OPN | 20428 | 221 |   |   | 60 | BG | 2026-01-02 15:00:00 |   |   |   | jhall |
| 14 | 418077479 | OPN | 20429 | 221 |   |   | 80 | BG | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418077481 | OPN | 20430 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077482 | OPN | 20431 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | jhall |
| 14 | 418077513 | OPN | 20432 | 222 |   |   | 40 | BG | 2026-01-02 15:00:00 |   |   |   | jhall |
| 14 | 418077522 | OPN | 20433 | 222 |   |   | 60 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077523 | OPN | 20434 | 221 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418077583 | OPN | 20435 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077584 | OPN | 20436 | 222 |   |   | 60 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077586 | OPN | 20437 | 221 |   |   | 80 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077646 | OPN | 20439 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077647 | OPN | 20440 | 222 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077707 | OPN | 20441 | 221 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077767 | OPN | 20443 | 222 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077776 | OPN | 20444 | 221 |   |   | 60 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077777 | OPN | 20445 | 221 |   |   | 60 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077779 | OPN | 20446 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418077780 | OPN | 20447 | 222 |   |   | 80 | BG | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418077811 | OPN | 20449 | 222 |   |   | 120 | CS | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418077812 | OPN | 20450 | 221 |   |   | 90 | CS | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077815 | OPN | 20451 | 221 |   |   | 80 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077824 | OPN | 20452 | 221 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077825 | OPN | 20453 | 221 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418077856 | OPN | 20454 | 222 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | jhall |
| 14 | 418077857 | OPN | 20455 | 221 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077917 | OPN | 20456 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418077920 | OPN | 20457 | 221 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418077951 | OPN | 20458 | 222 |   |   | 80 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077952 | OPN | 20459 | 221 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418077953 | OPN | 20460 | 222 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418078013 | OPN | 20461 | 221 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418078073 | OPN | 20462 | 221 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418078075 | OPN | 20463 | 221 |   |   | 200 | CS | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418078080 | OPN | 20464 | 222 |   |   | 200 | CS | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418078081 | OPN | 20465 | 221 |   |   | 120 | BG | 2026-01-02 15:00:00 |   |   |   | tbriggs |
| 14 | 418078112 | OPN | 20466 | 222 |   |   | 160 | BG | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418078113 | OPN | 20467 | 222 |   |   | 75 | CS | 2026-01-02 15:00:00 |   |   |   | mkowal |
| 14 | 418078173 | OPN | 20468 | 222 |   |   | 240 | CS | 2026-01-02 15:00:00 |   |   |   | dreyes |
| 14 | 418078174 | OPN | 20469 | 210 |   |   | 5200 | LB | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418078234 | OPN | 20470 | 111 |   |   | 600 | LB | 2026-01-02 15:00:00 |   |   |   | lnguyen |
| 14 | 418078236 | OPN | 20471 | 112 |   |   | 400 | LB | 2026-01-02 15:00:00 |   |   |   | sosei |
| 14 | 418078250 | ISS | 20418 | 202 | 26001 |   | -231 | LB | 2026-01-05 12:07:51 | S |   |   | mkowal |
| 14 | 418078281 | ISS | 20415 | 201 | 26001 |   | -231 | LB | 2026-01-05 12:11:36 | S |   |   | tbriggs |
| 14 | 418078290 | ISS | 20419 | 201 | 26001 |   | -385 | LB | 2026-01-05 12:18:53 | S |   |   | dreyes |

… (11,846 more rows in the original file)

## KC-SQL02\_environment.txt

[Open the file](inputs/KC-SQL02_environment.txt) · text, 3 KB

```
KC-SQL02 / LotLine      environment sheet for change CHG-0826-14
Prepared by C. Moore, Database Operations      12 Aug 2026

INSTANCE
  Microsoft SQL Server 2016 (SP3) 13.0.6300.2   Standard Edition (64-bit)
  8 vCPU, 96 GB, max server memory 80 GB, MAXDOP 4, cost threshold 50
  Server clock and time zone: UTC

DATABASE LotLine
  compatibility_level                    130
  is_read_committed_snapshot_on          1        (turned on 15 Oct 2023)
  snapshot_isolation_state_desc          OFF
  collation                              SQL_Latin1_General_CP1_CI_AS
  size                                   212 GB
  tenants                                61 active

ROW COUNTS (inv.InvTxn)
  all tenants                            148,906,212
  largest tenant (tenant 3)               11,402,377
  median tenant                            1,310,000
  tenant 14, Sheffield                        11,905  (went live 2 Jan 2026)

MODULE FLAGS (sys.sql_modules)
  object                        ansi_nulls  quoted_identifier   modified
  inv.usp_CloseWorkOrder             1              1           2022-01-27
  inv.usp_MoveStock                  1              1           2018-10-12
  inv.usp_VoidTxn                    1              1           2016-01-14
  lot.usp_RecallPacket               1              1           2021-08-09
  lot.usp_TraceForward               1              1           2026-03-06
  san.usp_PostCleanSheet             1              1           2019-09-03

EXECUTE PERMISSIONS
  lot.usp_TraceForward               LotLineApp, LotLineReports, Support_RO
  lot.usp_RecallPacket               LotLineApp, Support_RO
  (these roles have no rights on the tables)

WHO CALLS lot.usp_TraceForward
  lot.usp_RecallPacket               see module text
  LotLine desktop client 7.4         Recall > Trace grid. ADO, reads fields by position
  Recall Summary.rpt                 printed report, connects as LotLineReports
  Command timeout on all three is 30 seconds.

CHANGE WINDOW
  Friday 14 Aug 2026, 18:00 to 18:30 CT. Scanners at all plants stay up.
  Schema freeze until the October release (7.5): procedures, views and
  functions may change. Tables, columns, indexes and database settings may not.

HOW IT IS RUN
  One .sql file, from the deployment account:
    sqlcmd -S KC-SQL02 -d LotLine -E -b -i CHG-0826-14.sql -o CHG-0826-14.log
  Back-out is the 7.4 module text.

EXTRACTS FOR THIS CHANGE
  Tenant 14 only, every row, taken 12 Aug 2026 18:00 CT.
  InvTxn, WorkOrder, WorkOrderMaterial, Lot as csv; the rest in
  reference_tables.xlsx, one sheet per table. Column names as in the schema.
```

## Lot.csv

[Open the file](inputs/Lot.csv) · CSV table, 53 KB

| TenantID | LotID | ItemID | LotCode | SupplierID | SupplierLotCode | SupplierBOL | CreatedUtc | QAStatus |
|---|---|---|---|---|---|---|---|---|
| 14 | 20411 | 1001 | R251229-101 | 22 | HW25355A |   | 2026-01-02 15:00:00 | REL |
| 14 | 20412 | 1001 | R251229-102 | 22 | HW25355A |   | 2026-01-02 15:00:00 | REL |
| 14 | 20413 | 1003 | R251229-103 | 27 | YC358-1 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20414 | 1010 | R251219-871 | 31 | K99530 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20415 | 1011 | R251229-787 | 31 | K83992 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20416 | 1012 | R251212-880 | 31 | L57925 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20417 | 1013 | R251213-317 | 31 | K74002 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20418 | 1014 | R251224-997 | 31 | A12186 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20419 | 1015 | R251222-795 | 31 | T39947 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20420 | 1016 | R251222-926 | 31 | K72740 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20421 | 1017 | R251224-175 | 31 | T70137 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20422 | 1018 | R251218-231 | 31 | T37770 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20423 | 1019 | R251224-645 | 31 | L32182 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20426 | 1002 | R251210-380 | 22 | HW25349S |   | 2026-01-02 15:00:00 | REL |
| 14 | 20427 | 1004 | R251210-214 | 31 | L44679 |   | 2026-01-02 15:00:00 | REL |
| 14 | 20428 | 3101 | 25342-1A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20429 | 3101 | 25343-1B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20430 | 3102 | 25346-1A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20431 | 3102 | 25349-1B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20432 | 3103 | 25350-1A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20433 | 3103 | 25350-1B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20434 | 3104 | 25352-1A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20435 | 3104 | 25351-1B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20436 | 3105 | 25349-1A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20437 | 3105 | 25354-1B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20439 | 3106 | 25354-1A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20440 | 3106 | 25355-1B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20441 | 3201 | 25348-2A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20443 | 3201 | 25343-2B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20444 | 3202 | 25354-2A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20445 | 3202 | 25351-2B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20446 | 3203 | 25347-2A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20447 | 3203 | 25344-2B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20449 | 3204 | 25343-2A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20450 | 3204 | 25356-2B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20451 | 3205 | 25353-2A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20452 | 3205 | 25348-2B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20453 | 3301 | 25350-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20454 | 3301 | 25344-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20455 | 3302 | 25352-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20456 | 3302 | 25344-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20457 | 3303 | 25343-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20458 | 3303 | 25355-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20459 | 3304 | 25355-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20460 | 3304 | 25345-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20461 | 3305 | 25356-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20462 | 3305 | 25344-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20463 | 3306 | 25345-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20464 | 3306 | 25346-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20465 | 3307 | 25343-3A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20466 | 3307 | 25352-3B |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20467 | 3401 | 25350-4A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20468 | 3402 | 25345-4A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20469 | 2001 | 25350-5A |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20470 | 2901 | RW-BRD-26 |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20471 | 2902 | RW-SEA-26 |   |   |   | 2026-01-02 15:00:00 | REL |
| 14 | 20473 | 3101 | 26005-1A |   |   |   | 2026-01-05 13:37:38 | REL |
| 14 | 20474 | 3205 | 26005-2A |   |   |   | 2026-01-05 14:11:55 | REL |
| 14 | 20475 | 3301 | 26005-3A |   |   |   | 2026-01-05 15:34:38 | REL |

… (931 more rows in the original file)

## LotLine\_modules.sql

[Open the file](inputs/LotLine_modules.sql) · SQL code, 11 KB

```
/* ---------------------------------------------------------------------------
   LotLine   release 7.4   module text
   Pulled from sys.sql_modules on KC-SQL02.LotLine  2026-08-12 19:11 CT  C. Moore
--------------------------------------------------------------------------- */

-- ==========================================================================
-- lot.usp_TraceForward
-- 2016-11-02  JTW  Created
-- 2019-04-18  JTW  DB-004 pass: NOLOCK added
-- 2026-03-06  SB   Run logging (lot.TraceRun)
-- ==========================================================================
CREATE PROCEDURE lot.usp_TraceForward
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @RunID bigint, @Lots int;

    INSERT INTO lot.TraceRun (TenantID, SupplierID, SupplierLotCode)
    VALUES (@TenantID, @SupplierID, @SupplierLotCode);
    SET @RunID = SCOPE_IDENTITY();

    WITH Walk AS (
        SELECT 0 AS LevelNo, l.LotID
        FROM   inv.Lot AS l WITH (NOLOCK)
        WHERE  l.TenantID = @TenantID
          AND  l.SupplierID = @SupplierID
          AND  l.SupplierLotCode = @SupplierLotCode
        UNION ALL
        SELECT w.LevelNo + 1, p.LotID
        FROM   Walk AS w
        JOIN   inv.InvTxn AS i WITH (NOLOCK)
               ON i.TenantID = @TenantID AND i.LotID = w.LotID AND i.TxnType = 'ISS'
        JOIN   inv.InvTxn AS p WITH (NOLOCK)
               ON p.TenantID = @TenantID AND p.WorkOrderID = i.WorkOrderID AND p.TxnType = 'PRD'
    )
    SELECT   MIN(w.LevelNo) AS LevelNo, w.LotID
    INTO     #Hit
    FROM     Walk AS w
    GROUP BY w.LotID
    OPTION   (MAXRECURSION 100);
    SET @Lots = @@ROWCOUNT;

    SELECT   h.LevelNo,
             h.LotID,
             l.LotCode,
             it.ItemCode,
             it.Description AS ItemDescription,
             CAST(SUM(CASE WHEN t.TxnType IN ('RCV','PRD') THEN  t.Qty * u.LbPerUom ELSE 0 END) AS decimal(18,2)) AS QtyProducedLb,
             CAST(SUM(CASE WHEN t.TxnType = 'SHP'          THEN -t.Qty * u.LbPerUom ELSE 0 END) AS decimal(18,2)) AS QtyShippedLb,
             CAST(SUM(t.Qty * u.LbPerUom) AS decimal(18,2)) AS QtyOnHandLb
    FROM     #Hit AS h
    JOIN     inv.Lot AS l WITH (NOLOCK)     ON l.TenantID = @TenantID AND l.LotID = h.LotID
    JOIN     ref.Item AS it WITH (NOLOCK)   ON it.TenantID = @TenantID AND it.ItemID = l.ItemID
    JOIN     inv.InvTxn AS t WITH (NOLOCK)  ON t.TenantID = @TenantID AND t.LotID = h.LotID
    JOIN     ref.ItemUom AS u WITH (NOLOCK) ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
    GROUP BY h.LevelNo, h.LotID, l.LotCode, it.ItemCode, it.Description
    ORDER BY h.LevelNo, l.LotCode;

    UPDATE lot.TraceRun
    SET    EndedUtc = SYSUTCDATETIME(), LotCount = @Lots
    WHERE  TraceRunID = @RunID;
END
GO

-- ==========================================================================
-- lot.usp_RecallPacket
-- Called by the desktop client, Recall > Print packet
-- 2017-02-20  JTW  Created
-- 2021-08-09  SB   Packet header and lots saved
-- ==========================================================================
CREATE PROCEDURE lot.usp_RecallPacket
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30),
    @RequestedBy     varchar(60)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @PacketID int;

    CREATE TABLE #Trace (
        LevelNo         int,
        LotID           int,
        LotCode         varchar(20),
        ItemCode        varchar(20),
        ItemDescription varchar(80),
        QtyProducedLb   decimal(18,2),
        QtyShippedLb    decimal(18,2),
        QtyOnHandLb     decimal(18,2)
    );

    BEGIN TRY
        BEGIN TRANSACTION;

        INSERT INTO lot.RecallPacket (TenantID, SupplierID, SupplierLotCode, RequestedBy)
        VALUES (@TenantID, @SupplierID, @SupplierLotCode, @RequestedBy);
        SET @PacketID = SCOPE_IDENTITY();

        INSERT INTO #Trace
        EXEC lot.usp_TraceForward @TenantID, @SupplierID, @SupplierLotCode;

        INSERT INTO lot.RecallPacketLot (PacketID, LotID, LevelNo, QtyProducedLb, QtyShippedLb, QtyOnHandLb)
        SELECT @PacketID, LotID, LevelNo, QtyProducedLb, QtyShippedLb, QtyOnHandLb
        FROM   #Trace;

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;

    SELECT   c.CustomerNo, c.CustomerName, c.City, c.State,
             s.BOLNo, s.ShipDate, r.ItemCode, r.LotCode,
             SUM(-t.Qty * u.LbPerUom) AS ShippedLb
    FROM     #Trace AS r
    JOIN     inv.Lot AS l       ON l.TenantID = @TenantID AND l.LotID = r.LotID
    JOIN     inv.InvTxn AS t    ON t.TenantID = @TenantID AND t.LotID = r.LotID AND t.TxnType = 'SHP'
    JOIN     ref.ItemUom AS u   ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
    JOIN     inv.Shipment AS s  ON s.TenantID = @TenantID AND s.ShipmentID = t.ShipmentID
    JOIN     ref.Customer AS c  ON c.TenantID = @TenantID AND c.CustomerID = s.CustomerID
    GROUP BY c.CustomerNo, c.CustomerName, c.City, c.State, s.BOLNo, s.ShipDate, r.ItemCode, r.LotCode
    HAVING   SUM(t.Qty) <> 0
    ORDER BY c.CustomerName, s.ShipDate, s.BOLNo, r.LotCode;
END
GO

-- ==========================================================================
-- inv.usp_CloseWorkOrder
-- Posts backflushed material and closes the order.
-- 2015-05-11  JTW  Created
-- 2022-01-27  SB   Set-based; running total replaces the lot cursor
-- ==========================================================================
CREATE PROCEDURE inv.usp_CloseWorkOrder
    @TenantID    int,
    @WorkOrderID int,
    @UserName    varchar(30) = 'svc_close'
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @Now datetime2(0) = SYSUTCDATETIME();

    BEGIN TRY
        BEGIN TRANSACTION;

        -- oldest book balance first, as many lots as it takes
        WITH Book AS (
            SELECT   m.LineNum, m.ItemID, m.SourceLocationID, t.LotID, l.CreatedUtc,
                     inv.fn_NetPlannedLb(@TenantID, @WorkOrderID, m.LineNum) AS NeedLb,
                     SUM(t.Qty * u.LbPerUom) AS BookLb
            FROM     inv.WorkOrderMaterial AS m
            JOIN     inv.InvTxn AS t  ON t.TenantID = m.TenantID AND t.LocationID = m.SourceLocationID
            JOIN     inv.Lot AS l     ON l.TenantID = t.TenantID AND l.LotID = t.LotID AND l.ItemID = m.ItemID
            JOIN     ref.ItemUom AS u ON u.TenantID = t.TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
            WHERE    m.TenantID = @TenantID AND m.WorkOrderID = @WorkOrderID AND m.IssueMethod = 'B'
            GROUP BY m.LineNum, m.ItemID, m.SourceLocationID, t.LotID, l.CreatedUtc
            HAVING   SUM(t.Qty * u.LbPerUom) > 0
        ), Run AS (
            SELECT *, SUM(BookLb) OVER (PARTITION BY LineNum ORDER BY CreatedUtc, LotID
                                        ROWS UNBOUNDED PRECEDING) - BookLb AS PriorLb
            FROM   Book
        )
        INSERT INTO inv.InvTxn (TenantID, TxnType, LotID, LocationID, WorkOrderID, Qty, Uom, TxnUtc, IssueMethod, UserName)
        SELECT @TenantID, 'ISS', LotID, SourceLocationID, @WorkOrderID,
               -CASE WHEN NeedLb - PriorLb < BookLb THEN NeedLb - PriorLb ELSE BookLb END,
               'LB', @Now, 'B', @UserName
        FROM   Run
        WHERE  PriorLb < NeedLb;

        UPDATE inv.WorkOrder
        SET    CloseUtc = @Now, Status = 'CLOSED'
        WHERE  TenantID = @TenantID AND WorkOrderID = @WorkOrderID AND Status = 'OPEN';

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;
END
GO

-- ==========================================================================
-- inv.usp_MoveStock
-- 2015-06-30  JTW  Created
-- 2018-10-12  JTW  Silo and bin moves: lot defaults to oldest on book
-- ==========================================================================
CREATE PROCEDURE inv.usp_MoveStock
    @TenantID int, @FromLocationID int, @ToLocationID int,
    @Qty decimal(14,4), @Uom varchar(4), @ItemID int,
    @LotID int = NULL, @RefNo varchar(30), @UserName varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @Now datetime2(0) = SYSUTCDATETIME();

    IF @LotID IS NULL
        SELECT TOP (1) @LotID = t.LotID
        FROM   inv.InvTxn AS t
        JOIN   inv.Lot AS l ON l.TenantID = t.TenantID AND l.LotID = t.LotID AND l.ItemID = @ItemID
        WHERE  t.TenantID = @TenantID AND t.LocationID = @FromLocationID
        GROUP BY t.LotID, l.CreatedUtc
        HAVING SUM(t.Qty) > 0
        ORDER BY l.CreatedUtc, t.LotID;

    INSERT INTO inv.InvTxn (TenantID, TxnType, LotID, LocationID, Qty, Uom, TxnUtc, RefNo, UserName)
    VALUES (@TenantID, 'MOV', @LotID, @FromLocationID, -@Qty, @Uom, @Now, @RefNo, @UserName),
           (@TenantID, 'MOV', @LotID, @ToLocationID,    @Qty, @Uom, @Now, @RefNo, @UserName);
END
GO

-- ==========================================================================
-- inv.usp_VoidTxn
-- Posts the mirror of any posted row. The original is never changed.
-- 2016-01-14  JTW  Created
-- ==========================================================================
CREATE PROCEDURE inv.usp_VoidTxn
    @TenantID int, @TxnID bigint, @Reason varchar(30), @UserName varchar(30)
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (SELECT 1 FROM inv.InvTxn WHERE TenantID = @TenantID AND VoidOfTxnID = @TxnID)
        THROW 50021, 'Transaction has already been voided.', 1;

    INSERT INTO inv.InvTxn (TenantID, TxnType, LotID, LocationID, WorkOrderID, ShipmentID, Qty, Uom,
                            TxnUtc, IssueMethod, VoidOfTxnID, RefNo, UserName)
    SELECT TenantID, TxnType, LotID, LocationID, WorkOrderID, ShipmentID, -Qty, Uom,
           SYSUTCDATETIME(), IssueMethod, TxnID, @Reason, @UserName
    FROM   inv.InvTxn
    WHERE  TenantID = @TenantID AND TxnID = @TxnID;
END
GO

-- ==========================================================================
-- san.usp_PostCleanSheet
-- Keyed in the QA office from the paper sanitation sheet, usually next day.
-- 2019-09-03  SB   Created
-- ==========================================================================
CREATE PROCEDURE san.usp_PostCleanSheet
    @TenantID int, @TicketNo varchar(12), @LocationCode varchar(12), @CleanType varchar(4),
    @StartedAt datetime, @CompletedAt datetime,      -- clock times as written on the sheet
    @PerformedBy varchar(60), @SwabResult varchar(20) = NULL,
    @ReleasedBy varchar(40) = NULL, @ReleasedAt datetime = NULL, @Remarks varchar(200) = NULL
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO san.CleanLog (TenantID, CleanID, TicketNo, LocationID, CleanType, StartedAt, CompletedAt,
                              PerformedBy, SwabResult, ReleasedBy, ReleasedAt, Remarks)
    SELECT @TenantID,
           ISNULL((SELECT MAX(CleanID) FROM san.CleanLog WITH (UPDLOCK, HOLDLOCK) WHERE TenantID = @TenantID), 0) + 1,
           @TicketNo, LocationID, @CleanType, @StartedAt, @CompletedAt,
           @PerformedBy, @SwabResult, @ReleasedBy, @ReleasedAt, @Remarks
    FROM   ref.Location
    WHERE  TenantID = @TenantID AND LocationCode = @LocationCode;
END
GO
```

## LotLine\_schema.sql

[Open the file](inputs/LotLine_schema.sql) · SQL code, 8 KB

```
/* ---------------------------------------------------------------------------
   LotLine   release 7.4   schema script (tables, keys, indexes)
   Scripted from KC-SQL02.LotLine  2026-08-12 19:06 CT   C. Moore
   Only objects used by inventory, sanitation and recall are included.
   All tenants share these tables. Keys are unique within a tenant.
--------------------------------------------------------------------------- */
CREATE SCHEMA ref;
GO
CREATE SCHEMA inv;
GO
CREATE SCHEMA san;
GO
CREATE SCHEMA lot;
GO

CREATE TABLE ref.Item (
    TenantID        int           NOT NULL,
    ItemID          int           NOT NULL,
    ItemCode        varchar(20)   NOT NULL,
    Description     varchar(80)   NOT NULL,
    ItemType        varchar(3)    NOT NULL,   -- RM, WIP, RW (rework), FG
    StockUom        varchar(4)    NOT NULL,
    CONSTRAINT PK_Item PRIMARY KEY CLUSTERED (TenantID, ItemID)
);
CREATE TABLE ref.ItemUom (
    TenantID        int           NOT NULL,
    ItemID          int           NOT NULL,
    Uom             varchar(4)    NOT NULL,
    LbPerUom        decimal(12,4) NOT NULL,
    CONSTRAINT PK_ItemUom PRIMARY KEY CLUSTERED (TenantID, ItemID, Uom)
);
CREATE TABLE ref.Location (
    TenantID        int           NOT NULL,
    LocationID      int           NOT NULL,
    LocationCode    varchar(12)   NOT NULL,
    Description     varchar(80)   NULL,
    LocationType    varchar(6)    NOT NULL,   -- RACK, SILO, BIN, 3PL
    IsShared        bit           NOT NULL CONSTRAINT DF_Location_IsShared DEFAULT (0),
                                              -- 1 = silo or bin, contents run together
    CONSTRAINT PK_Location PRIMARY KEY CLUSTERED (TenantID, LocationID)
);
CREATE TABLE ref.Supplier (
    TenantID        int           NOT NULL,
    SupplierID      int           NOT NULL,
    SupplierCode    varchar(12)   NOT NULL,
    SupplierName    varchar(80)   NOT NULL,
    City            varchar(60)   NULL,
    CONSTRAINT PK_Supplier PRIMARY KEY CLUSTERED (TenantID, SupplierID)
);
CREATE TABLE ref.Customer (
    TenantID        int           NOT NULL,
    CustomerID      int           NOT NULL,
    CustomerNo      varchar(12)   NOT NULL,
    CustomerName    varchar(80)   NOT NULL,
    City            varchar(60)   NULL,
    State           char(2)       NULL,
    CONSTRAINT PK_Customer PRIMARY KEY CLUSTERED (TenantID, CustomerID)
);
GO

CREATE TABLE inv.Lot (
    TenantID        int           NOT NULL,
    LotID           int           NOT NULL,   -- numbered per tenant
    ItemID          int           NOT NULL,
    LotCode         varchar(20)   NOT NULL,
    SupplierID      int           NULL,       -- who we bought it from
    SupplierLotCode varchar(30)   NULL,       -- as keyed at the dock
    SupplierBOL     varchar(20)   NULL,
    CreatedUtc      datetime2(0)  NOT NULL,
    QAStatus        varchar(4)    NOT NULL,
    CONSTRAINT PK_Lot PRIMARY KEY CLUSTERED (TenantID, LotID)
);
CREATE INDEX IX_Lot_SupplierLot ON inv.Lot (TenantID, SupplierID, SupplierLotCode);

CREATE TABLE inv.WorkOrder (
    TenantID        int           NOT NULL,
    WorkOrderID     int           NOT NULL,   -- numbered per tenant
    WONo            varchar(12)   NOT NULL,
    ItemID          int           NOT NULL,
    LineCode        varchar(4)    NOT NULL,
    BatchLb         decimal(12,2) NOT NULL,
    StartUtc        datetime2(0)  NOT NULL,   -- operator presses Start
    CloseUtc        datetime2(0)  NULL,       -- supervisor closes the order
    Status          varchar(8)    NOT NULL,   -- OPEN, CLOSED
    CONSTRAINT PK_WorkOrder PRIMARY KEY CLUSTERED (TenantID, WorkOrderID)
);
CREATE INDEX IX_WorkOrder_Start ON inv.WorkOrder (TenantID, StartUtc) INCLUDE (CloseUtc, Status);

CREATE TABLE inv.WorkOrderMaterial (
    TenantID         int           NOT NULL,
    WorkOrderID      int           NOT NULL,
    LineNum          smallint      NOT NULL,
    ItemID           int           NOT NULL,
    PlannedLb        decimal(12,2) NOT NULL,
    IssueMethod      char(1)       NOT NULL,  -- S = scanned, B = backflushed
    SourceLocationID int           NOT NULL,
    CONSTRAINT PK_WorkOrderMaterial PRIMARY KEY CLUSTERED (TenantID, WorkOrderID, LineNum)
);

CREATE TABLE inv.Shipment (
    TenantID        int           NOT NULL,
    ShipmentID      int           NOT NULL,
    BOLNo           varchar(20)   NOT NULL,
    CustomerID      int           NOT NULL,
    ShipDate        date          NOT NULL,   -- date printed on the BOL
    Carrier         varchar(60)   NULL,
    Status          varchar(8)    NOT NULL,
    CONSTRAINT PK_Shipment PRIMARY KEY CLUSTERED (TenantID, ShipmentID)
);

CREATE TABLE inv.InvTxn (
    TenantID        int           NOT NULL,
    TxnID           bigint        NOT NULL IDENTITY(1,1),
    TxnType         char(3)       NOT NULL,   -- OPN RCV ISS PRD MOV ADJ SHP RTN
    LotID           int           NOT NULL,
    LocationID      int           NOT NULL,
    WorkOrderID     int           NULL,
    ShipmentID      int           NULL,
    Qty             decimal(14,4) NOT NULL,   -- signed: in is plus, out is minus
    Uom             varchar(4)    NOT NULL,
    TxnUtc          datetime2(0)  NOT NULL,
    IssueMethod     char(1)       NULL,       -- ISS only
    VoidOfTxnID     bigint        NULL,
    RefNo           varchar(30)   NULL,
    UserName        varchar(30)   NOT NULL,
    CONSTRAINT PK_InvTxn PRIMARY KEY CLUSTERED (TenantID, TxnID)
);
CREATE INDEX IX_InvTxn_Lot ON inv.InvTxn (TenantID, LotID, TxnType)
    INCLUDE (WorkOrderID, ShipmentID, LocationID, Qty, Uom, TxnUtc);
CREATE INDEX IX_InvTxn_WorkOrder ON inv.InvTxn (TenantID, WorkOrderID, TxnType)
    INCLUDE (LotID, LocationID, Qty, Uom);
CREATE INDEX IX_InvTxn_TxnUtc ON inv.InvTxn (TenantID, TxnUtc);
GO

CREATE TABLE san.CleanLog (
    TenantID        int           NOT NULL,
    CleanID         int           NOT NULL,
    TicketNo        varchar(12)   NOT NULL,
    LocationID      int           NOT NULL,
    CleanType       varchar(4)    NOT NULL,   -- DRY, WET
    StartedAt       datetime      NOT NULL,
    CompletedAt     datetime      NULL,
    PerformedBy     varchar(60)   NULL,
    SwabResult      varchar(20)   NULL,
    ReleasedBy      varchar(40)   NULL,
    ReleasedAt      datetime      NULL,
    Remarks         varchar(200)  NULL,
    CONSTRAINT PK_CleanLog PRIMARY KEY CLUSTERED (TenantID, CleanID)
);
GO

CREATE TABLE lot.TraceRun (                    -- one row per trace, kept 3 years
    TraceRunID      bigint        NOT NULL IDENTITY(1,1),
    TenantID        int           NOT NULL,
    SupplierID      int           NULL,
    SupplierLotCode varchar(30)   NOT NULL,
    RunBy           sysname       NOT NULL CONSTRAINT DF_TraceRun_RunBy DEFAULT (ORIGINAL_LOGIN()),
    StartedUtc      datetime2(3)  NOT NULL CONSTRAINT DF_TraceRun_Started DEFAULT (SYSUTCDATETIME()),
    EndedUtc        datetime2(3)  NULL,
    LotCount        int           NULL,
    CONSTRAINT PK_TraceRun PRIMARY KEY CLUSTERED (TraceRunID)
);
CREATE INDEX IX_TraceRun_Running ON lot.TraceRun (TenantID, StartedUtc)
    WHERE EndedUtc IS NULL;                    -- monitoring page, added 2026-03

CREATE TABLE lot.RecallPacket (
    PacketID        int           NOT NULL IDENTITY(1,1),
    TenantID        int           NOT NULL,
    SupplierID      int           NULL,
    SupplierLotCode varchar(30)   NOT NULL,
    RequestedBy     varchar(60)   NOT NULL,
    CreatedUtc      datetime2(0)  NOT NULL CONSTRAINT DF_RecallPacket_Created DEFAULT (SYSUTCDATETIME()),
    CONSTRAINT PK_RecallPacket PRIMARY KEY CLUSTERED (PacketID)
);
CREATE TABLE lot.RecallPacketLot (
    PacketID        int           NOT NULL,
    LotID           int           NOT NULL,
    LevelNo         int           NOT NULL,
    QtyProducedLb   decimal(18,2) NULL,
    QtyShippedLb    decimal(18,2) NULL,
    QtyOnHandLb     decimal(18,2) NULL,
    CONSTRAINT PK_RecallPacketLot PRIMARY KEY CLUSTERED (PacketID, LotID),
    CONSTRAINT FK_RecallPacketLot_Packet FOREIGN KEY (PacketID) REFERENCES lot.RecallPacket (PacketID)
);
GO
```

## Prairie\_Crown\_Recall\_Notice\_2026-08-11.pdf

[Open the file](inputs/Prairie_Crown_Recall_Notice_2026-08-11.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
PRAIRIE CROWN MILLING CO.
Salina, Kansas
URGENT: VOLUNTARY RECALL NOTICE VR-2026-03
11 August 2026
Sheffield Breading & Seasoning, Inc.
Kansas City, Missouri
Attention: Quality Assurance (account 40318)
Prairie Crown Milling Co. is recalling two production lots of hard wheat flour because they may be
contaminated with Salmonella. A retained sample from one tempering bin run confirmed positive on 10
August 2026. We have informed the U.S. Food and Drug Administration.
Product recalled
Mill lot
Product
Pack
Milled
HW26049B
Hard wheat flour, 12.2% protein
Bulk tanker
18 Feb 2026
HW26051S
Hard wheat flour, 12.2% protein
2,000 lb supersack
20 Feb 2026
No other Prairie Crown lots are involved. Lots HW26049A and HW26049C ran on a different
tempering bin and are not part of this notice.
Shipped from Salina to your account
Our BOL
Shipped
Mill lot
Quantity
PCM 88914
24 Feb 2026
HW26049B
46,180 lb, one tanker
PCM 88941
26 Feb 2026
HW26051S
24,000 lb, 12 supersacks
The table lists only what we shipped to you. Both lots were also sold to distributors in Kansas, Missouri
and Nebraska, who resell under our lot numbers. We are writing to those distributors separately.
What we ask you to do
1. Stop using and shipping the recalled flour and any product that contains it.
2. Find and hold affected product on your premises and at any outside storage.
3. Tell your own customers, and keep a record of who was told and when.
4. Return the attached response form to recall@prairiecrownmilling.com within two business days.
This flour is a raw agricultural product. Further cooking by your customers does not remove the need to
act on this notice.
Abigail Bowman
Vice President, Quality

--- page 2 of 2 ---
RESPONSE FORM VR-2026-03
Item
Customer entry
Flour on hand, unopened (lb)
Flour used in production (lb)
Number of finished lots affected
Customers notified (number / date)
Completed by / date
```

## Sheffield\_FS-PLN-07\_Recall\_Plan\_rev6.docx

[Open the file](inputs/Sheffield_FS-PLN-07_Recall_Plan_rev6.docx) · Word document, 38 KB

#### 1. Purpose

This plan sets out how Sheffield finds and accounts for product when an ingredient, package or process is found to be unsafe. It applies to the plant on East 12th Street, the public warehouse used for overflow, and all product shipped under a Sheffield or customer label.

#### 2. Recall team

| Role                   | Person                                 | Covers                                   |
|------------------------|----------------------------------------|------------------------------------------|
| Recall coordinator     | Luz Pruitt, QA and Food Safety Manager | Scope, agency contact, release decisions |
| Sanitation             | Yolanda Herrera, Sanitation Supervisor | Clean records, swabs                     |
| Warehouse and shipping | Rachel Dixon, Warehouse Lead           | Holds, counts, carrier contact           |

#### 3. What counts as affected

3.1 A lot is affected if it contains, or if our records do not show that it does not contain, any of the material under notice.

3.2 A batch that took any affected material is affected in full. So is every lot code the batch was packed under, and everything else packed under that lot code.

3.3 Affected material stays affected when it is blended, reworked, repacked, relabeled, returned or dumped.

#### 4. Silos, rework bins and use bins

4.1 Product in a silo or bin is not kept apart by lot. From the time affected material enters, everything in the silo or bin and everything drawn from it is affected, until there is a lot break.

4.2 A lot break is a wet clean that was completed, passed its swab and was released by QA. A dry clean is not a lot break. Neither is running the silo or bin down to empty.

4.3 Material drawn before affected material entered is not affected on that account. If the record cannot place a draw before that time, or after a lot break, the draw is treated as affected.

#### 5. Records that are missing or disagree

5.1 Where a record is missing, or where two records cannot both be true, the product is treated as affected until the recall coordinator decides otherwise in writing.

5.2 The coordinator is told which records disagree and how much product depends on the answer.

#### 6. Accounting for product

6.1 For each affected lot: pounds produced, shipped, returned and on hand, and where.

6.2 Consignees are everyone who was sent affected product, including feed and by-product buyers and anyone who received goods returned by another customer. Cancelled loads that never left are not listed.

6.3 In-house product includes the public warehouse, the packing stage, batches still running, and the contents of silos and bins.

#### 7. Timing

First affected-lot list within 4 hours of notice. Complete consignee list within 24 hours. Mock recall twice a year; the last was 14 May 2026.

#### 8. Equipment covered by section 4

| Code   | Equipment                           | Used by                                          |
|--------|-------------------------------------|--------------------------------------------------|
| SILO-1 | Wheat flour silo                    | Line 2, and Line 1 when SILO-2 is down           |
| SILO-2 | Wheat flour silo                    | Line 1, mixer M5, and others when SILO-1 is down |
| SILO-3 | Yellow corn flour silo              | Lines 1 and 2                                    |
| RWB-1  | Rework bin, breading and batter     | Lines 1 and 2                                    |
| RWB-2  | Rework bin, seasoning               | Line 3                                           |
| UB-3   | Line 3 use bin (planned, July 2026) | Line 3                                           |

#### 9. Revision history

| Rev | Date        | Change                                                                      |
|-----|-------------|-----------------------------------------------------------------------------|
| 4   | 3 Mar 2024  | Public warehouse added                                                      |
| 5   | 18 Jun 2025 | Rework bins added to section 4                                              |
| 6   | 9 Feb 2026  | LotLine replaces spreadsheets; section 5 rewritten; UB-3 added to section 8 |

## WorkOrder.csv

[Open the file](inputs/WorkOrder.csv) · CSV table, 58 KB

| TenantID | WorkOrderID | WONo | ItemID | LineCode | BatchLb | StartUtc | CloseUtc | Status |
|---|---|---|---|---|---|---|---|---|
| 14 | 26001 | L1-26001 | 3101 | L1 | 7700 | 2026-01-05 11:35:00 | 2026-01-05 19:37:59 | CLOSED |
| 14 | 26002 | L2-26002 | 3205 | L2 | 4500 | 2026-01-05 12:08:00 | 2026-01-05 18:54:59 | CLOSED |
| 14 | 26003 | L3-26003 | 3301 | L3 | 5600 | 2026-01-05 13:06:00 | 2026-01-05 20:44:59 | CLOSED |
| 14 | 26004 | L2-26004 | 3204 | L2 | 4900 | 2026-01-05 19:12:00 | 2026-01-06 01:42:59 | CLOSED |
| 14 | 26005 | L1-26005 | 3103 | L1 | 8000 | 2026-01-05 19:51:00 | 2026-01-06 03:18:59 | CLOSED |
| 14 | 26006 | L1-26006 | 3102 | L1 | 7500 | 2026-01-06 11:33:00 | 2026-01-06 19:20:59 | CLOSED |
| 14 | 26007 | L2-26007 | 3204 | L2 | 4700 | 2026-01-06 12:08:00 | 2026-01-06 19:18:59 | CLOSED |
| 14 | 26008 | L3-26008 | 3307 | L3 | 4400 | 2026-01-06 13:04:00 | 2026-01-06 21:00:59 | CLOSED |
| 14 | 26009 | L1-26009 | 3106 | L1 | 6900 | 2026-01-06 19:49:00 | 2026-01-07 03:36:59 | CLOSED |
| 14 | 26010 | L1-26010 | 3104 | L1 | 7100 | 2026-01-07 11:36:00 | 2026-01-07 19:16:59 | CLOSED |
| 14 | 26011 | L2-26011 | 3201 | L2 | 5200 | 2026-01-07 12:02:00 | 2026-01-07 18:49:59 | CLOSED |
| 14 | 26012 | L3-26012 | 3303 | L3 | 5550 | 2026-01-07 13:03:00 | 2026-01-07 20:57:59 | CLOSED |
| 14 | 26013 | L2-26013 | 3203 | L2 | 5700 | 2026-01-07 19:12:00 | 2026-01-08 01:58:59 | CLOSED |
| 14 | 26014 | L1-26014 | 3102 | L1 | 6600 | 2026-01-07 19:45:00 | 2026-01-08 03:47:59 | CLOSED |
| 14 | 26015 | L1-26015 | 3104 | L1 | 6600 | 2026-01-08 11:30:00 | 2026-01-08 19:19:59 | CLOSED |
| 14 | 26016 | L2-26016 | 3202 | L2 | 5400 | 2026-01-08 12:02:00 | 2026-01-08 18:56:59 | CLOSED |
| 14 | 26017 | L3-26017 | 3302 | L3 | 5600 | 2026-01-08 13:06:00 | 2026-01-08 20:53:59 | CLOSED |
| 14 | 26018 | M5-26018 | 2001 | M5 | 9800 | 2026-01-08 14:08:00 | 2026-01-08 17:59:59 | CLOSED |
| 14 | 26019 | L2-26019 | 3205 | L2 | 4500 | 2026-01-08 19:18:00 | 2026-01-09 01:34:59 | CLOSED |
| 14 | 26020 | L1-26020 | 3103 | L1 | 7800 | 2026-01-08 19:53:00 | 2026-01-09 03:16:59 | CLOSED |
| 14 | 26021 | L1-26021 | 3103 | L1 | 7500 | 2026-01-09 11:33:00 | 2026-01-09 19:24:59 | CLOSED |
| 14 | 26022 | L2-26022 | 3202 | L2 | 5400 | 2026-01-09 12:00:00 | 2026-01-09 18:42:59 | CLOSED |
| 14 | 26023 | L3-26023 | 3306 | L3 | 4200 | 2026-01-09 13:06:00 | 2026-01-09 21:07:59 | CLOSED |
| 14 | 26024 | L2-26024 | 3201 | L2 | 5200 | 2026-01-09 19:13:00 | 2026-01-10 01:26:59 | CLOSED |
| 14 | 26025 | L1-26025 | 3103 | L1 | 7700 | 2026-01-09 19:53:00 | 2026-01-10 03:22:59 | CLOSED |
| 14 | 26026 | L1-26026 | 3103 | L1 | 7300 | 2026-01-12 11:38:00 | 2026-01-12 19:40:59 | CLOSED |
| 14 | 26027 | L2-26027 | 3204 | L2 | 5500 | 2026-01-12 12:01:00 | 2026-01-12 18:40:59 | CLOSED |
| 14 | 26028 | L3-26028 | 3302 | L3 | 5600 | 2026-01-12 13:02:00 | 2026-01-12 20:54:59 | CLOSED |
| 14 | 26029 | L2-26029 | 3201 | L2 | 5100 | 2026-01-12 19:14:00 | 2026-01-13 01:47:59 | CLOSED |
| 14 | 26030 | L1-26030 | 3102 | L1 | 6700 | 2026-01-12 19:48:00 | 2026-01-13 03:39:59 | CLOSED |
| 14 | 26031 | L1-26031 | 3103 | L1 | 7500 | 2026-01-13 11:31:00 | 2026-01-13 19:04:59 | CLOSED |
| 14 | 26032 | L2-26032 | 3201 | L2 | 4800 | 2026-01-13 12:08:00 | 2026-01-13 19:02:59 | CLOSED |
| 14 | 26033 | L3-26033 | 3303 | L3 | 5550 | 2026-01-13 13:00:00 | 2026-01-13 20:45:59 | CLOSED |
| 14 | 26034 | L2-26034 | 3204 | L2 | 5400 | 2026-01-13 19:17:00 | 2026-01-14 01:54:59 | CLOSED |
| 14 | 26035 | L1-26035 | 3103 | L1 | 7500 | 2026-01-13 19:53:00 | 2026-01-14 03:37:59 | CLOSED |
| 14 | 26036 | L1-26036 | 3102 | L1 | 7400 | 2026-01-14 11:36:00 | 2026-01-14 19:14:59 | CLOSED |
| 14 | 26037 | L2-26037 | 3204 | L2 | 4400 | 2026-01-14 12:03:00 | 2026-01-14 18:44:59 | CLOSED |
| 14 | 26038 | L3-26038 | 3301 | L3 | 5600 | 2026-01-14 13:06:00 | 2026-01-14 21:23:59 | CLOSED |
| 14 | 26039 | L4-26039 | 3401 | L4 | 3000 | 2026-01-14 14:17:00 | 2026-01-14 21:02:59 | CLOSED |
| 14 | 26040 | L1-26040 | 3103 | L1 | 7200 | 2026-01-14 19:45:00 | 2026-01-15 03:34:59 | CLOSED |
| 14 | 26041 | L1-26041 | 3106 | L1 | 7300 | 2026-01-15 11:31:00 | 2026-01-15 19:29:59 | CLOSED |
| 14 | 26042 | L2-26042 | 3204 | L2 | 4900 | 2026-01-15 12:06:00 | 2026-01-15 18:53:59 | CLOSED |
| 14 | 26043 | L3-26043 | 3305 | L3 | 4100 | 2026-01-15 13:02:00 | 2026-01-15 20:48:59 | CLOSED |
| 14 | 26044 | L1-26044 | 3105 | L1 | 7100 | 2026-01-15 19:52:00 | 2026-01-16 03:27:59 | CLOSED |
| 14 | 26045 | L1-26045 | 3101 | L1 | 7800 | 2026-01-16 11:34:00 | 2026-01-16 19:18:59 | CLOSED |
| 14 | 26046 | L2-26046 | 3203 | L2 | 5200 | 2026-01-16 12:01:00 | 2026-01-16 19:19:59 | CLOSED |
| 14 | 26047 | L3-26047 | 3304 | L3 | 5550 | 2026-01-16 13:08:00 | 2026-01-16 20:56:59 | CLOSED |
| 14 | 26048 | L2-26048 | 3202 | L2 | 5800 | 2026-01-16 19:14:00 | 2026-01-17 01:51:59 | CLOSED |
| 14 | 26049 | L1-26049 | 3103 | L1 | 7200 | 2026-01-16 19:47:00 | 2026-01-17 03:20:59 | CLOSED |
| 14 | 26050 | L1-26050 | 3101 | L1 | 6700 | 2026-01-20 11:38:00 | 2026-01-20 19:25:59 | CLOSED |
| 14 | 26051 | L2-26051 | 3203 | L2 | 5200 | 2026-01-20 12:06:00 | 2026-01-20 18:38:59 | CLOSED |
| 14 | 26052 | L3-26052 | 3302 | L3 | 5600 | 2026-01-20 13:06:00 | 2026-01-20 20:39:59 | CLOSED |
| 14 | 26053 | L1-26053 | 3105 | L1 | 6900 | 2026-01-20 19:50:00 | 2026-01-21 03:44:59 | CLOSED |
| 14 | 26054 | L1-26054 | 3101 | L1 | 7100 | 2026-01-21 11:35:00 | 2026-01-21 19:33:59 | CLOSED |
| 14 | 26055 | L2-26055 | 3202 | L2 | 4600 | 2026-01-21 12:07:00 | 2026-01-21 18:45:59 | CLOSED |
| 14 | 26056 | L3-26056 | 3306 | L3 | 4600 | 2026-01-21 13:08:00 | 2026-01-21 21:07:59 | CLOSED |
| 14 | 26057 | L2-26057 | 3204 | L2 | 5100 | 2026-01-21 19:12:00 | 2026-01-22 01:49:59 | CLOSED |
| 14 | 26058 | L1-26058 | 3102 | L1 | 7900 | 2026-01-21 19:46:00 | 2026-01-22 03:08:59 | CLOSED |
| 14 | 26059 | L1-26059 | 3105 | L1 | 7900 | 2026-01-22 11:38:00 | 2026-01-22 19:06:59 | CLOSED |

… (693 more rows in the original file)

## WorkOrderMaterial.csv

[Open the file](inputs/WorkOrderMaterial.csv) · CSV table, 131 KB

| TenantID | WorkOrderID | LineNum | ItemID | PlannedLb | IssueMethod | SourceLocationID |
|---|---|---|---|---|---|---|
| 14 | 26001 | 1 | 1001 | 4774 | B | 102 |
| 14 | 26001 | 2 | 1003 | 616 | B | 103 |
| 14 | 26001 | 3 | 1010 | 924 | S | 202 |
| 14 | 26001 | 4 | 1011 | 231 | S | 201 |
| 14 | 26001 | 5 | 1012 | 231 | S | 202 |
| 14 | 26001 | 6 | 1013 | 308 | S | 201 |
| 14 | 26001 | 7 | 1014 | 231 | S | 202 |
| 14 | 26001 | 8 | 1015 | 385 | S | 201 |
| 14 | 26002 | 1 | 1001 | 2025 | B | 101 |
| 14 | 26002 | 2 | 1003 | 1125 | B | 103 |
| 14 | 26002 | 3 | 1010 | 225 | S | 202 |
| 14 | 26002 | 4 | 1015 | 450 | S | 201 |
| 14 | 26002 | 5 | 1016 | 225 | S | 202 |
| 14 | 26002 | 6 | 1017 | 450 | S | 201 |
| 14 | 26003 | 1 | 2001 | 1960 | S | 210 |
| 14 | 26003 | 2 | 1010 | 840 | S | 202 |
| 14 | 26003 | 3 | 1019 | 1400 | S | 201 |
| 14 | 26003 | 4 | 1012 | 560 | S | 202 |
| 14 | 26003 | 5 | 1011 | 280 | S | 201 |
| 14 | 26003 | 6 | 1013 | 280 | S | 201 |
| 14 | 26003 | 7 | 1014 | 280 | S | 202 |
| 14 | 26004 | 1 | 1001 | 2205 | B | 101 |
| 14 | 26004 | 2 | 1003 | 1225 | B | 103 |
| 14 | 26004 | 3 | 1010 | 245 | S | 202 |
| 14 | 26004 | 4 | 1015 | 490 | S | 201 |
| 14 | 26004 | 5 | 1016 | 245 | S | 202 |
| 14 | 26004 | 6 | 1017 | 490 | S | 201 |
| 14 | 26005 | 1 | 1001 | 4960 | B | 102 |
| 14 | 26005 | 2 | 1003 | 640 | B | 103 |
| 14 | 26005 | 3 | 1010 | 960 | S | 202 |
| 14 | 26005 | 4 | 1011 | 240 | S | 201 |
| 14 | 26005 | 5 | 1012 | 240 | S | 202 |
| 14 | 26005 | 6 | 1013 | 320 | S | 201 |
| 14 | 26005 | 7 | 1014 | 240 | S | 202 |
| 14 | 26005 | 8 | 1015 | 400 | S | 201 |
| 14 | 26006 | 1 | 1001 | 4650 | B | 102 |
| 14 | 26006 | 2 | 1003 | 600 | B | 103 |
| 14 | 26006 | 3 | 1010 | 900 | S | 202 |
| 14 | 26006 | 4 | 1011 | 150 | S | 201 |
| 14 | 26006 | 5 | 1012 | 225 | S | 202 |
| 14 | 26006 | 6 | 1013 | 300 | S | 201 |
| 14 | 26006 | 7 | 1014 | 225 | S | 202 |
| 14 | 26006 | 8 | 1015 | 225 | S | 201 |
| 14 | 26006 | 9 | 1018 | 225 | S | 202 |
| 14 | 26007 | 1 | 1001 | 2115 | B | 101 |
| 14 | 26007 | 2 | 1003 | 1175 | B | 103 |
| 14 | 26007 | 3 | 1010 | 235 | S | 202 |
| 14 | 26007 | 4 | 1015 | 470 | S | 201 |
| 14 | 26007 | 5 | 1016 | 235 | S | 202 |
| 14 | 26007 | 6 | 1017 | 470 | S | 201 |
| 14 | 26008 | 1 | 1010 | 1980 | S | 202 |
| 14 | 26008 | 2 | 1012 | 1540 | S | 202 |
| 14 | 26008 | 3 | 1013 | 440 | S | 201 |
| 14 | 26008 | 4 | 1014 | 440 | S | 202 |
| 14 | 26009 | 1 | 1001 | 4278 | B | 102 |
| 14 | 26009 | 2 | 1003 | 552 | B | 103 |
| 14 | 26009 | 3 | 1010 | 828 | S | 202 |
| 14 | 26009 | 4 | 1011 | 207 | S | 201 |
| 14 | 26009 | 5 | 1012 | 207 | S | 202 |

… (4,873 more rows in the original file)

## reference\_tables.xlsx

[Open the file](inputs/reference_tables.xlsx) · Excel workbook, 36 KB

**Sheet: Item**

| TenantID | ItemID | ItemCode | Description | ItemType | StockUom |
|---|---|---|---|---|---|
| 14 | 1001 | RM-FLR-HW | Flour, wheat, hard, bulk | RM | LB |
| 14 | 1002 | RM-FLR-HWSS | Flour, wheat, hard, 2,000 lb supersack | RM | SS |
| 14 | 1003 | RM-CRN-YB | Corn flour, yellow, bulk | RM | LB |
| 14 | 1004 | RM-CRN-Y50 | Corn flour, yellow, 50 lb | RM | BG |
| 14 | 1010 | RM-SALT50 | Salt, fine, 50 lb | RM | BG |
| 14 | 1011 | RM-PEPB50 | Black pepper, table grind, 50 lb | RM | BG |
| 14 | 1012 | RM-PAPR50 | Paprika, 85 ASTA, 50 lb | RM | BG |
| 14 | 1013 | RM-GARL50 | Garlic powder, 50 lb | RM | BG |
| 14 | 1014 | RM-ONIN50 | Onion powder, 50 lb | RM | BG |
| 14 | 1015 | RM-DEXT50 | Dextrose, 50 lb | RM | BG |
| 14 | 1016 | RM-LEAV50 | Leavening, SAPP/soda blend, 50 lb | RM | BG |
| 14 | 1017 | RM-WHEY50 | Whey, sweet dry, 50 lb | RM | BG |
| 14 | 1018 | RM-CAYN50 | Cayenne, 40M HU, 50 lb | RM | BG |
| 14 | 1019 | RM-SUGR50 | Sugar, brown granulated, 50 lb | RM | BG |
| 14 | 2001 | WP-CARA | Carrier Base A (flour/salt) | WIP | LB |
| 14 | 2901 | RW-BRD | Rework, breading and batter | RW | LB |
| 14 | 2902 | RW-SEA | Rework, seasoning | RW | LB |
| 14 | 3101 | FG-BR101-50 | Original Chicken Breading, 50 lb | FG | BG |
| 14 | 3102 | FG-BR102-25 | Hot Chicken Breading, 25 lb | FG | BG |
| 14 | 3103 | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | FG | BG |
| 14 | 3104 | FG-BR104-25 | Cracker-Style Fish Breading, 25 lb | FG | BG |
| 14 | 3105 | FG-BR105-50 | Onion Ring Breading, 50 lb | FG | BG |
| 14 | 3106 | FG-BR106-25 | Country Steak Dredge, 25 lb | FG | BG |
| 14 | 3201 | FG-BT201-25 | Tempura-Style Batter, 25 lb | FG | BG |
| 14 | 3202 | FG-BT202-50 | Corn Dog Batter, 50 lb | FG | BG |
| 14 | 3203 | FG-BT203-25 | Beer Batter Mix, 25 lb | FG | BG |
| 14 | 3204 | FG-BT204-65 | Funnel Cake Mix, 6/5 lb | FG | CS |
| 14 | 3205 | FG-BT205-25 | Hushpuppy Mix, 25 lb | FG | BG |
| 14 | 3301 | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | FG | BG |
| 14 | 3302 | FG-SE302-25 | Country Gravy Mix, 25 lb | FG | BG |
| 14 | 3303 | FG-SE303-25 | Wing Dust, Hot, 25 lb | FG | BG |
| 14 | 3304 | FG-SE304-25 | Savory Fry Seasoning, 25 lb | FG | BG |
| 14 | 3305 | FG-SE305-25 | Rib Rub, Competition, 25 lb | FG | BG |
| 14 | 3306 | FG-SE306-10 | Steak Seasoning, 4/2.5 lb | FG | CS |
| 14 | 3307 | FG-SE307-25 | Smoked Paprika Fry Dust, 25 lb | FG | BG |
| 14 | 3401 | FG-PL401-122 | Stockyard Select Chicken Breading, 12/2 lb | FG | CS |
| 14 | 3402 | FG-PL402-1212 | Stockyard Select Burnt Ends Seasoning, 12/12 oz | FG | CS |

**Sheet: ItemUom**

| TenantID | ItemID | Uom | LbPerUom |
|---|---|---|---|
| 14 | 1001 | LB | 1 |
| 14 | 1002 | LB | 1 |
| 14 | 1002 | SS | 2000 |
| 14 | 1003 | LB | 1 |
| 14 | 1004 | LB | 1 |
| 14 | 1004 | BG | 50 |
| 14 | 1010 | LB | 1 |
| 14 | 1010 | BG | 50 |
| 14 | 1011 | LB | 1 |
| 14 | 1011 | BG | 50 |
| 14 | 1012 | LB | 1 |
| 14 | 1012 | BG | 50 |
| 14 | 1013 | LB | 1 |
| 14 | 1013 | BG | 50 |
| 14 | 1014 | LB | 1 |
| 14 | 1014 | BG | 50 |
| 14 | 1015 | LB | 1 |
| 14 | 1015 | BG | 50 |
| 14 | 1016 | LB | 1 |
| 14 | 1016 | BG | 50 |
| 14 | 1017 | LB | 1 |
| 14 | 1017 | BG | 50 |
| 14 | 1018 | LB | 1 |
| 14 | 1018 | BG | 50 |
| 14 | 1019 | LB | 1 |
| 14 | 1019 | BG | 50 |
| 14 | 2001 | LB | 1 |
| 14 | 2901 | LB | 1 |
| 14 | 2902 | LB | 1 |
| 14 | 3101 | LB | 1 |
| 14 | 3101 | BG | 50 |
| 14 | 3101 | PL | 2000 |
| 14 | 3102 | LB | 1 |
| 14 | 3102 | BG | 25 |
| 14 | 3102 | PL | 2000 |
| 14 | 3103 | LB | 1 |
| 14 | 3103 | BG | 50 |
| 14 | 3103 | PL | 2000 |
| 14 | 3104 | LB | 1 |
| 14 | 3104 | BG | 25 |
| 14 | 3104 | PL | 2000 |
| 14 | 3105 | LB | 1 |
| 14 | 3105 | BG | 50 |
| 14 | 3105 | PL | 2000 |
| 14 | 3106 | LB | 1 |
| 14 | 3106 | BG | 25 |
| 14 | 3106 | PL | 2000 |
| 14 | 3201 | LB | 1 |
| 14 | 3201 | BG | 25 |
| 14 | 3201 | PL | 2000 |
| 14 | 3202 | LB | 1 |
| 14 | 3202 | BG | 50 |
| 14 | 3202 | PL | 2000 |
| 14 | 3203 | LB | 1 |
| 14 | 3203 | BG | 25 |
| 14 | 3203 | PL | 2000 |
| 14 | 3204 | LB | 1 |
| 14 | 3204 | CS | 30 |
| 14 | 3204 | PL | 1800 |

… (30 more rows in the original file)

**Sheet: Location**

| TenantID | LocationID | LocationCode | Description | LocationType | IsShared |
|---|---|---|---|---|---|
| 14 | 101 | SILO-1 | Flour silo 1, 100,000 lb | SILO | 1 |
| 14 | 102 | SILO-2 | Flour silo 2, 100,000 lb | SILO | 1 |
| 14 | 103 | SILO-3 | Corn flour silo 3, 60,000 lb | SILO | 1 |
| 14 | 111 | RWB-1 | Rework bin, breading/batter | BIN | 1 |
| 14 | 112 | RWB-2 | Rework bin, seasoning | BIN | 1 |
| 14 | 113 | UB-3 | Line 3 use bin (commissioned 07/06/2026) | BIN | 1 |
| 14 | 201 | RM-A | Raw material racks, aisle A | RACK | 0 |
| 14 | 202 | RM-B | Raw material racks, aisle B | RACK | 0 |
| 14 | 210 | WIP-1 | WIP cage | RACK | 0 |
| 14 | 220 | STG | Packing stage | RACK | 0 |
| 14 | 221 | FG-C | Finished goods racks, aisle C | RACK | 0 |
| 14 | 222 | FG-D | Finished goods racks, aisle D | RACK | 0 |
| 14 | 230 | HOLD | QA hold cage | RACK | 0 |
| 14 | 240 | OFFSITE | Public warehouse, underground (3PL) | 3PL | 0 |

**Sheet: Supplier**

| TenantID | SupplierID | SupplierCode | SupplierName | City |
|---|---|---|---|---|
| 14 | 22 | PRCRMI | Prairie Crown Milling Co. | Salina, KS |
| 14 | 31 | KAWPNT | Kaw Point Ingredient Supply | Kansas City, KS |
| 14 | 27 | SMKHIL | Smoky Hill Corn Products | Abilene, KS |
| 14 | 35 | MOVSLT | Missouri Valley Salt &amp; Chemical | St. Joseph, MO |
| 14 | 38 | GRTBND | Great Bend Spice Importers | Wichita, KS |
| 14 | 41 | OZKDRY | Ozark Dairy Ingredients | Springfield, MO |

**Sheet: Customer**

| TenantID | CustomerID | CustomerNo | CustomerName | City | State |
|---|---|---|---|---|---|
| 14 | 501 | C0117 | Boulevard Foodservice Distributors | Kansas City | MO |
| 14 | 502 | C0123 | Gateway Restaurant Supply | St. Louis | MO |
| 14 | 503 | C0130 | Wichita Fry House Commissary | Wichita | KS |
| 14 | 504 | C0134 | Flint Hills Meats | Emporia | KS |
| 14 | 505 | C0141 | Omaha Provision Co-op | Omaha | NE |
| 14 | 506 | C0148 | Ozark Catfish Houses, Inc. | Springfield | MO |
| 14 | 507 | C0152 | Tulsa Institutional Foods | Tulsa | OK |
| 14 | 508 | C0160 | Heartland School Nutrition Purchasing | Topeka | KS |
| 14 | 509 | C0166 | Red Bridge Markets DC | Kansas City | MO |
| 14 | 510 | C0171 | Des Moines Cash &amp; Carry | Des Moines | IA |
| 14 | 511 | C0175 | Arkansas River Foods | Fort Smith | AR |
| 14 | 512 | C0183 | Lincoln Wholesale Grocers | Lincoln | NE |
| 14 | 513 | C0188 | Show-Me Concessions | Sedalia | MO |
| 14 | 514 | C0194 | Plainsman Poultry Processing | Garden City | KS |
| 14 | 515 | C0202 | Stockyard Select Brands | Kansas City | MO |
| 14 | 516 | C0209 | Northland Hotel Supply | Liberty | MO |
| 14 | 517 | C0215 | Joplin Frozen Foods | Joplin | MO |
| 14 | 518 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA |
| 14 | 519 | C0226 | Big Bend Casino Kitchens | St. Joseph | MO |
| 14 | 520 | C0233 | Bluestem Barbecue Group | Overland Park | KS |
| 14 | 521 | C0290 | Platte Purchase Feed Co. | Platte City | MO |

**Sheet: Shipment**

| TenantID | ShipmentID | BOLNo | CustomerID | ShipDate | Carrier | Status |
|---|---|---|---|---|---|---|
| 14 | 61502 | SBS-88210 | 506 | 2026-01-05 | Plains LTL | CLOSED |
| 14 | 61503 | SBS-88211 | 513 | 2026-01-05 | Plains LTL | CLOSED |
| 14 | 61504 | SBS-88212 | 519 | 2026-01-05 | Plains LTL | CLOSED |
| 14 | 61505 | SBS-88213 | 516 | 2026-01-05 | Customer pickup | CLOSED |
| 14 | 61506 | SBS-88214 | 520 | 2026-01-06 | Own truck | CLOSED |
| 14 | 61507 | SBS-88215 | 513 | 2026-01-06 | Plains LTL | CLOSED |
| 14 | 61508 | SBS-88216 | 509 | 2026-01-06 | Customer pickup | CLOSED |
| 14 | 61509 | SBS-88217 | 505 | 2026-01-07 | Three Trails Freight | CLOSED |
| 14 | 61510 | SBS-88218 | 511 | 2026-01-07 | Plains LTL | CLOSED |
| 14 | 61511 | SBS-88219 | 516 | 2026-01-07 | Own truck | CLOSED |
| 14 | 61512 | SBS-88220 | 505 | 2026-01-07 | KAW Motor Lines | CLOSED |
| 14 | 61513 | SBS-88221 | 510 | 2026-01-08 | Three Trails Freight | CLOSED |
| 14 | 61514 | SBS-88222 | 507 | 2026-01-08 | Own truck | CLOSED |
| 14 | 61515 | SBS-88223 | 509 | 2026-01-08 | KAW Motor Lines | CLOSED |
| 14 | 61516 | SBS-88224 | 512 | 2026-01-08 | Own truck | CLOSED |
| 14 | 61517 | SBS-88225 | 503 | 2026-01-09 | Plains LTL | CLOSED |
| 14 | 61518 | SBS-88226 | 509 | 2026-01-09 | Own truck | CLOSED |
| 14 | 61519 | SBS-88227 | 512 | 2026-01-09 | Three Trails Freight | CLOSED |
| 14 | 61520 | SBS-88228 | 518 | 2026-01-12 | Plains LTL | CLOSED |
| 14 | 61521 | SBS-88229 | 504 | 2026-01-12 | Customer pickup | CLOSED |
| 14 | 61522 | SBS-88230 | 509 | 2026-01-12 | Customer pickup | CLOSED |
| 14 | 61523 | SBS-88231 | 506 | 2026-01-12 | Customer pickup | CLOSED |
| 14 | 61524 | SBS-88232 | 515 | 2026-01-13 | Customer pickup | CLOSED |
| 14 | 61525 | SBS-88233 | 509 | 2026-01-13 | Three Trails Freight | CLOSED |
| 14 | 61526 | SBS-88234 | 501 | 2026-01-13 | Plains LTL | CLOSED |
| 14 | 61527 | SBS-88235 | 520 | 2026-01-13 | Own truck | CLOSED |
| 14 | 61528 | SBS-88236 | 504 | 2026-01-14 | KAW Motor Lines | CLOSED |
| 14 | 61529 | SBS-88237 | 519 | 2026-01-14 | Plains LTL | CLOSED |
| 14 | 61530 | SBS-88238 | 502 | 2026-01-14 | Plains LTL | CLOSED |
| 14 | 61531 | SBS-88239 | 511 | 2026-01-14 | Three Trails Freight | CLOSED |
| 14 | 61532 | SBS-88240 | 506 | 2026-01-15 | Plains LTL | CLOSED |
| 14 | 61533 | SBS-88241 | 518 | 2026-01-15 | KAW Motor Lines | CLOSED |
| 14 | 61534 | SBS-88242 | 503 | 2026-01-15 | Own truck | CLOSED |
| 14 | 61535 | SBS-88243 | 512 | 2026-01-15 | Own truck | CLOSED |
| 14 | 61536 | SBS-88244 | 519 | 2026-01-16 | Customer pickup | CLOSED |
| 14 | 61537 | SBS-88245 | 508 | 2026-01-16 | Plains LTL | CLOSED |
| 14 | 61538 | SBS-88246 | 517 | 2026-01-16 | Customer pickup | CLOSED |
| 14 | 61539 | SBS-88247 | 511 | 2026-01-16 | Plains LTL | CLOSED |
| 14 | 61540 | SBS-88248 | 509 | 2026-01-20 | Customer pickup | CLOSED |
| 14 | 61541 | SBS-88249 | 518 | 2026-01-20 | Customer pickup | CLOSED |
| 14 | 61542 | SBS-88250 | 505 | 2026-01-20 | Plains LTL | CLOSED |
| 14 | 61543 | SBS-88251 | 513 | 2026-01-21 | KAW Motor Lines | CLOSED |
| 14 | 61544 | SBS-88252 | 517 | 2026-01-21 | Plains LTL | CLOSED |
| 14 | 61545 | SBS-88253 | 511 | 2026-01-21 | Three Trails Freight | CLOSED |
| 14 | 61546 | SBS-88254 | 509 | 2026-01-21 | KAW Motor Lines | CLOSED |
| 14 | 61547 | SBS-88255 | 505 | 2026-01-22 | Customer pickup | CLOSED |
| 14 | 61548 | SBS-88256 | 518 | 2026-01-22 | KAW Motor Lines | CLOSED |
| 14 | 61549 | SBS-88257 | 509 | 2026-01-22 | Customer pickup | CLOSED |
| 14 | 61550 | SBS-88258 | 501 | 2026-01-23 | Own truck | CLOSED |
| 14 | 61551 | SBS-88259 | 508 | 2026-01-23 | Own truck | CLOSED |
| 14 | 61552 | SBS-88260 | 501 | 2026-01-23 | Customer pickup | CLOSED |
| 14 | 61553 | SBS-88261 | 507 | 2026-01-26 | Customer pickup | CLOSED |
| 14 | 61554 | SBS-88262 | 505 | 2026-01-26 | Three Trails Freight | CLOSED |
| 14 | 61555 | SBS-88263 | 503 | 2026-01-26 | Own truck | CLOSED |
| 14 | 61556 | SBS-88264 | 512 | 2026-01-26 | Customer pickup | CLOSED |
| 14 | 61557 | SBS-88265 | 510 | 2026-01-27 | Three Trails Freight | CLOSED |
| 14 | 61558 | SBS-88266 | 506 | 2026-01-27 | Customer pickup | CLOSED |
| 14 | 61559 | SBS-88267 | 503 | 2026-01-28 | Own truck | CLOSED |
| 14 | 61560 | SBS-88268 | 517 | 2026-01-28 | Own truck | CLOSED |

… (483 more rows in the original file)

**Sheet: CleanLog**

| TenantID | CleanID | TicketNo | LocationID | CleanType | StartedAt | CompletedAt | PerformedBy | SwabResult | ReleasedBy | ReleasedAt | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 1180 | SAN-2601 | 102 | DRY | 2026-01-04 07:29 | 2026-01-04 08:40 | R. Salas |   |   |   | Monthly dry clean |
| 14 | 1181 | SAN-2604 | 101 | DRY | 2026-01-04 09:11 | 2026-01-04 10:14 | R. Salas |   |   |   | Monthly dry clean |
| 14 | 1182 | SAN-2606 | 103 | DRY | 2026-01-04 11:47 | 2026-01-04 12:18 | R. Salas / K. Boone |   |   |   | Exterior, filter sock changed |
| 14 | 1183 | SAN-2611 | 111 | DRY | 2026-01-11 08:25 | 2026-01-11 09:01 | R. Salas / K. Boone |   |   |   | Scraped and vacuumed |
| 14 | 1184 | SAN-2614 | 112 | DRY | 2026-01-11 10:43 | 2026-01-11 11:50 | K. Boone |   |   |   | Lid and rim vacuumed |
| 14 | 1185 | SAN-2617 | 103 | DRY | 2026-02-01 08:35 | 2026-02-01 09:06 | R. Salas |   | L. Pruitt | 2026-02-01 10:34 | Headspace and manway vacuumed |
| 14 | 1186 | SAN-2618 | 102 | DRY | 2026-02-01 09:45 | 2026-02-01 10:32 | K. Boone |   |   |   | Vacuum, no product removed |
| 14 | 1187 | SAN-2623 | 101 | DRY | 2026-02-01 10:53 | 2026-02-01 11:30 | R. Salas |   | L. Pruitt | 2026-02-01 12:03 | Filter sock changed |
| 14 | 1188 | SAN-2626 | 112 | DRY | 2026-02-08 09:02 | 2026-02-08 10:35 | K. Boone |   | L. Pruitt | 2026-02-08 11:33 | Scraped and vacuumed |
| 14 | 1189 | SAN-2628 | 111 | DRY | 2026-02-08 10:14 | 2026-02-08 11:28 | R. Salas / K. Boone |   |   |   | Scraped and vacuumed |
| 14 | 1190 | SAN-2630 | 102 | DRY | 2026-03-01 08:55 | 2026-03-01 09:27 | R. Salas |   | L. Pruitt | 2026-03-01 10:50 | Filter sock changed |
| 14 | 1191 | SAN-2634 | 101 | DRY | 2026-03-01 09:48 | 2026-03-01 10:23 | K. Boone |   | L. Pruitt | 2026-03-01 11:03 | Filter sock changed |
| 14 | 1192 | SAN-2638 | 103 | DRY | 2026-03-01 11:05 | 2026-03-01 12:55 | R. Salas / K. Boone |   |   |   | Headspace and manway vacuumed |
| 14 | 1193 | SAN-2639 | 102 | WET | 2026-03-05 07:00 | 2026-03-06 15:30 | R. Salas / K. Boone | PASS 8 RLU | L. Pruitt | 2026-03-06 16:05 | Full washdown, dried overnight with heater |
| 14 | 1194 | SAN-2643 | 112 | DRY | 2026-03-08 08:13 | 2026-03-08 09:53 | night crew |   |   |   | Monthly dry clean |
| 14 | 1195 | SAN-2645 | 111 | DRY | 2026-03-08 11:53 | 2026-03-08 12:08 | night crew |   |   |   | Scraped and vacuumed |
| 14 | 1196 | SAN-2649 | 101 | WET | 2026-03-12 08:00 | 2026-03-13 10:00 | K. Boone | PASS 11 RLU | L. Pruitt | 2026-03-13 10:40 | Cone gasket replaced. Yellow residue at vent, rewashed |
| 14 | 1197 | SAN-2651 | 101 | WET | 2026-03-20 06:00 | 2026-03-21 16:00 | R. Salas / K. Boone | PASS 6 RLU | L. Pruitt | 2026-03-21 16:30 | Full washdown, dried overnight with heater |
| 14 | 1198 | SAN-2655 | 102 | WET | 2026-03-23 06:00 | 2026-03-24 15:00 | R. Salas | PASS 9 RLU | L. Pruitt | 2026-03-24 15:25 | Full washdown |
| 14 | 1199 | SAN-2658 | 111 | WET | 2026-04-03 18:10 | 2026-04-03 19:35 | night crew | PASS 4 RLU | L. Pruitt | 2026-04-03 20:10 | Quarterly wash |
| 14 | 1200 | SAN-2661 | 101 | DRY | 2026-04-05 08:14 | 2026-04-05 09:07 | R. Salas / K. Boone |   |   |   | Monthly dry clean |
| 14 | 1201 | SAN-2665 | 103 | DRY | 2026-04-05 08:18 | 2026-04-05 09:04 | night crew |   |   |   | Exterior, filter sock changed |
| 14 | 1202 | SAN-2668 | 102 | DRY | 2026-04-05 08:23 | 2026-04-05 09:30 | R. Salas |   |   |   | Headspace and manway vacuumed |
| 14 | 1203 | SAN-2671 | 111 | DRY | 2026-04-12 07:28 | 2026-04-12 08:50 | K. Boone |   | L. Pruitt | 2026-04-12 09:45 | Lid and rim vacuumed |
| 14 | 1204 | SAN-2674 | 112 | DRY | 2026-04-12 11:22 | 2026-04-12 12:46 | R. Salas |   |   |   | Lid and rim vacuumed |
| 14 | 1205 | SAN-2676 | 112 | WET | 2026-04-24 15:40 | 2026-04-24 16:45 | night crew | FAIL 412 RLU |   |   | Re-clean to be scheduled |
| 14 | 1206 | SAN-2679 | 101 | DRY | 2026-05-03 07:10 | 2026-05-03 08:51 | R. Salas |   | L. Pruitt | 2026-05-03 09:48 | Exterior, filter sock changed |
| 14 | 1207 | SAN-2682 | 102 | DRY | 2026-05-03 09:28 | 2026-05-03 10:21 | R. Salas |   | L. Pruitt | 2026-05-03 11:17 | Filter sock changed |
| 14 | 1208 | SAN-2685 | 103 | DRY | 2026-05-03 10:09 | 2026-05-03 11:57 | R. Salas |   |   |   | Filter sock changed |
| 14 | 1209 | SAN-2687 | 111 | DRY | 2026-05-10 07:29 | 2026-05-10 08:56 | R. Salas / K. Boone |   | L. Pruitt | 2026-05-10 09:35 | Monthly dry clean |
| 14 | 1210 | SAN-2691 | 112 | DRY | 2026-05-10 11:57 | 2026-05-10 12:25 | K. Boone |   | L. Pruitt | 2026-05-10 13:26 | Scraped and vacuumed |
| 14 | 1211 | SAN-2693 | 112 | WET | 2026-05-20 15:10 | 2026-05-20 16:20 | K. Boone | PASS 7 RLU | L. Pruitt | 2026-05-20 16:50 | Re-clean of 4/24 |
| 14 | 1212 | SAN-2697 | 103 | DRY | 2026-06-07 07:20 | 2026-06-07 08:37 | R. Salas / K. Boone |   | L. Pruitt | 2026-06-07 10:07 | Monthly dry clean |
| 14 | 1213 | SAN-2701 | 101 | DRY | 2026-06-07 09:02 | 2026-06-07 10:41 | R. Salas |   |   |   | Headspace and manway vacuumed |
| 14 | 1214 | SAN-2703 | 102 | DRY | 2026-06-07 10:36 | 2026-06-07 11:18 | R. Salas |   |   |   | Vacuum, no product removed |
| 14 | 1215 | SAN-2707 | 111 | DRY | 2026-06-14 08:00 | 2026-06-14 09:39 | R. Salas / K. Boone |   | L. Pruitt | 2026-06-14 10:12 | Monthly dry clean |
| 14 | 1216 | SAN-2709 | 112 | DRY | 2026-06-14 11:43 | 2026-06-14 12:31 | R. Salas |   | L. Pruitt | 2026-06-14 13:46 | Lid and rim vacuumed |
| 14 | 1217 | SAN-2712 | 113 | WET | 2026-07-02 09:00 | 2026-07-02 10:30 | R. Salas | PASS 3 RLU | L. Pruitt | 2026-07-02 11:15 | Commissioning clean |
| 14 | 1218 | SAN-2716 | 103 | DRY | 2026-07-05 10:11 | 2026-07-05 11:34 | R. Salas |   |   |   | Filter sock changed |
| 14 | 1219 | SAN-2719 | 102 | DRY | 2026-07-05 10:24 | 2026-07-05 11:23 | night crew |   | L. Pruitt | 2026-07-05 12:34 | Monthly dry clean |
| 14 | 1220 | SAN-2722 | 101 | DRY | 2026-07-05 11:35 | 2026-07-05 12:37 | R. Salas / K. Boone |   | L. Pruitt | 2026-07-05 13:38 | Monthly dry clean |
| 14 | 1221 | SAN-2725 | 111 | WET | 2026-07-10 18:20 | 2026-07-10 19:40 | night crew | PASS 5 RLU | L. Pruitt | 2026-07-10 20:15 | Quarterly wash |
| 14 | 1222 | SAN-2726 | 112 | DRY | 2026-07-12 08:00 | 2026-07-12 09:56 | night crew |   |   |   | Monthly dry clean |
| 14 | 1223 | SAN-2730 | 111 | DRY | 2026-07-12 10:02 | 2026-07-12 11:29 | R. Salas |   |   |   | Scraped and vacuumed |
| 14 | 1224 | SAN-2734 | 102 | DRY | 2026-08-02 09:34 | 2026-08-02 10:33 | R. Salas / K. Boone |   | L. Pruitt | 2026-08-02 11:41 | Exterior, filter sock changed |
| 14 | 1225 | SAN-2736 | 103 | DRY | 2026-08-02 10:23 | 2026-08-02 11:07 | R. Salas |   | L. Pruitt | 2026-08-02 12:18 | Vacuum, no product removed |
| 14 | 1226 | SAN-2740 | 101 | DRY | 2026-08-02 10:31 | 2026-08-02 11:37 | K. Boone |   | L. Pruitt | 2026-08-02 12:33 | Exterior, filter sock changed |
| 14 | 1227 | SAN-2741 | 111 | DRY | 2026-08-09 09:41 | 2026-08-09 10:24 | night crew |   |   |   | Scraped and vacuumed |
| 14 | 1228 | SAN-2745 | 112 | DRY | 2026-08-09 10:39 | 2026-08-09 11:06 | R. Salas |   |   |   | Monthly dry clean |
