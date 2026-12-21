# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-014F\_review\_form\_CHG0048213.xlsx

[Open the file](inputs/DBS-014F_review_form_CHG0048213.xlsx) · Excel workbook, 11 KB

**Sheet: 1 Summary**

| DBS-014F  Flowchart review |   |
|---|---|
| Database Services, Oquirrh Freight Systems. Form rev 6. |   |
| Change number | CHG0048213 |
| Job | FCP\_POST |
| Chart and version reviewed |   |
| Drawn by |   |
| Reviewed by |   |
| Review date |   |
| Disposition |   |
| Reason, in one or two sentences |   |
| Must be done before first run |   |
| Input lines, average night |   |
| Input lines, biggest night (and date) |   |
| Rows changed, average night |   |
| Rows changed, biggest night |   |
| Expected run time as drawn |   |
| Expected run time with changes |   |
| Schedule agreed for the job |   |

**Sheet: 2 Table access**

| Table access by step |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row for each table a step reads or changes. Include rows written by triggers. Rows = rows read or changed by the step in one run. |   |   |   |   |   |   |   |   |
| Step | Table | Read / Insert / Update / Delete | How it finds the rows (columns) | Index used today | Seek, scan or other | Rows, average night | Rows, biggest night | Remarks |

**Sheet: 3 Comments**

| Comments for the developer |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Severity is defined in DBS-014 section 7. |   |   |   |   |   |   |
| No. | Step(s) | Severity | What is wrong, and what it would do | Change to make on the chart or in the SQL | DBS-014 section | Who |

**Sheet: 4 Objects**

| New and changed database objects |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Built by Database Services. DDL as it will be run. |   |   |   |   |   |   |
| No. | Object | New / Change / Drop | For step(s) | DDL | Estimated size | Build notes (when, how, order) |

**Sheet: 5 Other jobs**

| Other jobs at the same time |   |   |   |   |
|---|---|---|---|---|
| Jobs that share a table or a time slot with this one. |   |   |   |   |
| Job | Runs | Tables in common | What happens as drawn | What to do |

## DBS-014\_batch\_job\_standard.pdf

[Open the file](inputs/DBS-014_batch_job_standard.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
DBS-014 rev 6
Page 1
Batch job database standard
Oquirrh Freight Systems, Database Services  |  DBS-014, revision 6  |  Effective 02/02/2026  |  Owner: George
Hoffman
1. Scope
1.1  Applies to every scheduled job that changes data in a production database. Database Services reviews
the flowchart before coding starts, using form DBS-014F.
2. Transactions and locks
2.1  Commit at least every 2,000 rows changed. Count rows changed in all tables, including rows written by
triggers.
2.2  No waiting, file handling or email inside an open transaction.
2.3  Rows that belong together (a transaction and the balance it changes) go in the same commit.
2.4  ops.LoadHeader and eqp.Tractor are in use around the clock. No job may hold locks on them for more
than 5 seconds.
3. Restart and errors
3.1  Each run writes a row to dbo.BatchControl at the start and closes it at the end, complete or failed, with
counts.
3.2  A failed job must be able to start again without posting anything twice and without hand clean-up.
3.3  The chart shows what happens when a statement fails, and who is told.
3.4  One bad input row must not stop the rest of the file. Send it to the exceptions table.
4. Access to data
4.1  A lookup or update on a table over 1 million rows needs an index that fits it. Scans of these tables are for
approved maintenance or extract jobs only.
4.2  Over 1,000 input rows, work in sets rather than row by row unless there is a stated reason.
4.3  Updates and deletes touch only rows that need to change.
5. Tables and indexes
5.1  Every permanent table has a primary key, landing tables included.
5.2  Names: PK_, UX_ (unique), IX_ plus table and columns. Tables go on filegroup DATA, nonclustered
indexes on INDEXES.
5.3  Indexes on tables over 1 million rows are built ONLINE = ON, with PAGE compression on tables over 10
million rows. Build outside 23:30-04:30.
5.4  No more than six nonclustered indexes on a table over 5 million rows without the DBA lead's approval.
Widen an existing index before adding another.
6. Schedule
6.1  The batch window is 23:30 to 04:30.
6.2  Where one job needs another's results, chain them. Do not rely on start times.
6.3  Plan for the biggest input in the last 90 days or more, not only the average.

--- page 2 of 2 ---
DBS-014 rev 6
Page 2
7. Review results
Severity
Must fix
Wrong, lost or doubled data; cannot restart; blocks online users or another job; or
breaks section 2, 3 or 4.
Should fix
Works, but slower or harder to run than it needs to be.
Note
For information. No change needed.
Disposition
Approved
No must-fix or should-fix comments.
Approved with changes
No must-fix comments. Coding can start; should-fix items go into the build.
Returned
One or more must-fix comments. Chart is redrawn and reviewed again before coding.
```

## FCP\_flowchart\_v3.pdf

[Open the file](inputs/FCP_flowchart_v3.pdf) · PDF, 65 KB

```
--- page 1 of 3 ---
Fuel Card Posting (FCP) - nightly job
Page 1: get the file and check it
Job
FCP_POST
Change
CHG0048213
Drawn by
Kevin Pena
Version
3   08/10/2026
Database
FleetOps, SLCSQLP04
Page
1 of 3
Start
SQL Agent, daily 01:00
10
Vendor file in
landing folder?
20
Already waited
4 times?
22
No
Wait 15 minutes
24
No
Email Fuel Desk:
no file tonight
26
Yes
End
Yes
Empty the landing table
TRUNCATE fuel.FuelStage
30
Bulk load the file
into the landing table
fuel.FuelStage
40
Trailer count and
amount agree with
the detail lines?
50
Email Fuel Desk:
file rejected, with
both sets of totals
52
No
End
Yes
A
to page 2
Symbols
Start or end
Step, with table name in italics
Decision
Goes to same letter on another page
Step numbers match the step notes (FCP_step_notes_v3)
Revisions
1
07/20/2026
First draft, for walk-through with Fuel Desk
2
07/30/2026
Added truck odometer and IFTA steps. O. Mason comments
3
08/10/2026
Added 170 and 180 so the morning import can be retired.
Moved email to after the commit. Sent for DBA review

--- page 2 of 3 ---
Fuel Card Posting (FCP) - nightly job
Page 2: post each line
Job
FCP_POST
Change
CHG0048213
Drawn by
Kevin Pena
Version
3   08/10/2026
Database
FleetOps, SLCSQLP04
Page
2 of 3
A
Begin transaction
60
Read next detail line
fuel.FuelStage
70
No more lines?
72
Yes
B
to page 3
No
Vendor ref already
in fuel.FuelTxn?
80
Yes, skip it
No
Card on fuel.FuelCard
and active?
90
Write the exception
INSERT fuel.FuelException
92
No
Yes
Set last-used date on the card
UPDATE fuel.FuelCard
100
Odometer on line higher
than eqp.Tractor?
110
Set odometer on the truck
UPDATE eqp.Tractor
112
Yes
No
Find the load the truck was on
SELECT ops.LoadHeader
120
Post the fuel line
INSERT fuel.FuelTxn
130
Load found at 120?
140
Add amount to load fuel cost
UPDATE ops.LoadHeader
142
Yes
No
Owner-operator?
(drv.Driver)
150
Add settlement
deduction
INSERT stl.Settlement-
Deduction
152
Add to fuel owed
UPDATE stl.Driver-
Balance
154
Yes
No
Diesel line?
160
Add gallons to state and month
UPDATE fuel.IFTAStateGallons
162
Yes
No
next line

--- page 3 of 3 ---
Fuel Card Posting (FCP) - nightly job
Page 3: wrap up
Job
FCP_POST
Change
CHG0048213
Drawn by
Kevin Pena
Version
3   08/10/2026
Database
FleetOps, SLCSQLP04
Page
3 of 3
B
from page 2, step 72
Mark fuel lines that have been
settled as S
UPDATE fuel.FuelTxn
170
Delete resolved exceptions
more than 180 days old
DELETE fuel.FuelException
180
Commit transaction
190
Email run totals to Fuel Desk:
lines read, posted, skipped,
exceptions
200
End
```

## FCP\_step\_notes\_v3.docx

[Open the file](inputs/FCP_step_notes_v3.docx) · Word document, 39 KB

#### FCP_POST step notes, version 3

Kevin Pena, 08/10/2026. CHG0048213. Goes with FCP_flowchart_v3.pdf; step numbers are the same.

##### What the job does

Crossroads Fleet Card sends one text file of fuel card purchases. A file covers everything since the last one. They send Monday to Saturday, nothing on Sunday and nothing on some holidays. Today the Fuel Desk runs fuel.usp_FuelImport by hand around 7 in the morning. FCP_POST replaces that and the import screen goes away the same day.

The main reason for the change is Tuesday. The morning import runs after SETTLE_CALC, so fuel bought on Monday misses that week's settlement. Settlements wants the Tuesday file in that week's check.

##### Steps

[TABLE]

##### New table

fuel.FuelStage does not exist in PROD yet. This is what I have in DEV. It only holds one file at a time.

CREATE TABLE fuel.FuelStage (  
RecType char(1), -- D or T  
VendorRef varchar(24),  
CardNo varchar(19),  
SiteNo int,  
TxnDt datetime2(0),  
StateCd char(2),  
ProductCd char(3),  
Gallons decimal(8,3),  
Amount decimal(12,2), -- T record: file total  
DiscountAmt decimal(9,2),  
Odometer int,  
LineCount int, -- T record only  
RawLine varchar(400)  
)

##### DEV run

08/07, first 1,000 lines of CFC_20260806.txt: 4 min 5 sec, all U cards. DEV has about 250,000 rows in FuelTxn. On that basis a normal file is about 25 minutes.

##### Import log columns (from Joshua Howell, Fuel Desk)

- **Lines**: detail lines in the file

- **DupLines**: already in FuelTxn, dropped

- **CardRejects**: card missing or not active, sent to exceptions

- **LinesPosted**: Lines less DupLines less CardRejects. The columns after this count posted lines only

- **FuelStops**: separate stops; one stop is often two or three lines (diesel, DEF, reefer)

- **LoadMatched**: posted lines that found a load

- **NoUnitLines**: lines on driver/cash cards. The Fuel Desk keys the truck in by hand before importing

- **NewSiteLines**: lines from a site not yet in ref.TruckStop. The Fuel Desk adds the site first

## fleetops\_fcp\_tables.sql

[Open the file](inputs/fleetops_fcp_tables.sql) · SQL code, 12 KB

```
/* ======================================================================
   FleetOps (SLCSQLP04) - schema script, tables touched by Fuel Card Posting
   Generated by SSMS 08/10/2026 21:14   Scripted by: DBS
   SQL Server 2019 Enterprise (15.0)    Compatibility level 150
   Permissions, full-text and statistics not scripted
   ====================================================================== */
USE [FleetOps]
GO
SET ANSI_NULLS ON
SET QUOTED_IDENTIFIER ON
GO

/* ---------- fuel.FuelCard --------------------------------------------- */
CREATE TABLE [fuel].[FuelCard](
    [CardNo]        [char](19)      NOT NULL,
    [CardType]      [char](1)       NOT NULL,   -- U = unit card, D = driver/cash card
    [TractorID]     [int]           NULL,       -- NULL on D cards, they are not tied to a unit
    [DriverID]      [int]           NOT NULL,
    [CardStatus]    [char](1)       NOT NULL,   -- A active, H hold, X cancelled
    [IssuedDt]      [date]          NOT NULL,
    [LastUsedDt]    [datetime2](0)  NULL,
    [DailyLimitAmt] [decimal](9, 2) NOT NULL,
    CONSTRAINT [PK_FuelCard] PRIMARY KEY CLUSTERED ([CardNo]) ON [DATA],
    CONSTRAINT [CK_FuelCard_Status] CHECK ([CardStatus] IN ('A','H','X'))
) ON [DATA]
GO
CREATE NONCLUSTERED INDEX [IX_FuelCard_Tractor] ON [fuel].[FuelCard]([TractorID]) ON [INDEXES]
GO

/* ---------- fuel.FuelTxn ---------------------------------------------- */
CREATE TABLE [fuel].[FuelTxn](
    [FuelTxnID]     [bigint] IDENTITY(1,1) NOT NULL,
    [VendorRef]     [varchar](24)   NULL,       -- vendor's ref, one per line. NULL on rows converted from
                                                -- the AS/400 fuel system (before 03/2021)
    [CardNo]        [char](19)      NOT NULL,
    [TractorID]     [int]           NOT NULL,
    [DriverID]      [int]           NOT NULL,
    [LoadID]        [bigint]        NULL,
    [TruckStopID]   [int]           NOT NULL,
    [TxnDt]         [datetime2](0)  NOT NULL,
    [StateCd]       [char](2)       NOT NULL,
    [ProductCd]     [char](3)       NOT NULL,   -- DSL, DEF, RFR (reefer), CSH, MSC
    [Gallons]       [decimal](8, 3) NOT NULL,
    [Amount]        [decimal](9, 2) NOT NULL,
    [DiscountAmt]   [decimal](9, 2) NOT NULL CONSTRAINT [DF_FuelTxn_Disc] DEFAULT (0),
    [Odometer]      [int]           NULL,
    [SettlementID]  [bigint]        NULL,       -- filled by SETTLE_CALC, owner-operator lines only
    [SettleStatus]  [char](1)       NOT NULL,   -- N = company driver (not settled), O = open, S = settled
    [CreatedDt]     [datetime2](0)  NOT NULL CONSTRAINT [DF_FuelTxn_Created] DEFAULT (sysdatetime()),
    [ModifiedDt]    [datetime2](0)  NULL,
    CONSTRAINT [PK_FuelTxn] PRIMARY KEY CLUSTERED ([FuelTxnID]) WITH (DATA_COMPRESSION = NONE) ON [DATA],
    CONSTRAINT [CK_FuelTxn_Settle] CHECK ([SettleStatus] IN ('N','O','S')),
    CONSTRAINT [FK_FuelTxn_Card]      FOREIGN KEY ([CardNo])      REFERENCES [fuel].[FuelCard]([CardNo]),
    CONSTRAINT [FK_FuelTxn_Tractor]   FOREIGN KEY ([TractorID])   REFERENCES [eqp].[Tractor]([TractorID]),
    CONSTRAINT [FK_FuelTxn_TruckStop] FOREIGN KEY ([TruckStopID]) REFERENCES [ref].[TruckStop]([TruckStopID])
) ON [DATA]
GO
CREATE NONCLUSTERED INDEX [IX_FuelTxn_Tractor_TxnDt]  ON [fuel].[FuelTxn]([TractorID],[TxnDt]) INCLUDE ([Gallons],[Amount]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_FuelTxn_Driver_TxnDt]   ON [fuel].[FuelTxn]([DriverID],[TxnDt]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_FuelTxn_SettlementID]   ON [fuel].[FuelTxn]([SettlementID]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_FuelTxn_TruckStop]      ON [fuel].[FuelTxn]([TruckStopID],[TxnDt]) ON [INDEXES]
GO

/* ---------- fuel.FuelException ---------------------------------------- */
CREATE TABLE [fuel].[FuelException](
    [ExceptionID]   [int] IDENTITY(1,1) NOT NULL,
    [FileName]      [varchar](40)   NOT NULL,
    [VendorRef]     [varchar](24)   NULL,
    [CardNo]        [varchar](19)   NULL,
    [ReasonCd]      [char](3)       NOT NULL,   -- NOC no card, INA inactive card, UNT no unit, SIT unknown site
    [RawLine]       [varchar](400)  NOT NULL,
    [CreatedDt]     [datetime2](0)  NOT NULL CONSTRAINT [DF_FuelException_Created] DEFAULT (sysdatetime()),
    [ResolvedDt]    [datetime2](0)  NULL,       -- set by Fuel Desk screen when corrected or written off
    [ResolvedBy]    [varchar](20)   NULL,
    CONSTRAINT [PK_FuelException] PRIMARY KEY CLUSTERED ([ExceptionID]) ON [DATA]
) ON [DATA]
GO

/* ---------- fuel.IFTAStateGallons ------------------------------------- */
-- One row per tractor, state and month. Read by the quarterly IFTA fuel tax return.
-- Rows are created by fuel.usp_FuelImport (the Fuel Desk's morning import) the first time
-- a tractor buys diesel in a state in the month.
CREATE TABLE [fuel].[IFTAStateGallons](
    [TractorID]      [int]            NOT NULL,
    [StateCd]        [char](2)        NOT NULL,
    [TaxMonth]       [date]           NOT NULL,  -- first of month
    [TaxableGallons] [decimal](11, 3) NOT NULL,
    [LastUpdDt]      [datetime2](0)   NOT NULL,
    CONSTRAINT [PK_IFTAStateGallons] PRIMARY KEY CLUSTERED ([TractorID],[StateCd],[TaxMonth]) ON [DATA]
) ON [DATA]
GO
CREATE NONCLUSTERED INDEX [IX_IFTAStateGallons_Month] ON [fuel].[IFTAStateGallons]([TaxMonth],[StateCd]) INCLUDE ([TaxableGallons]) ON [INDEXES]
GO

/* ---------- eqp.Tractor / eqp.TractorAudit ---------------------------- */
CREATE TABLE [eqp].[Tractor](
    [TractorID]      [int]           NOT NULL,
    [UnitNo]         [varchar](8)    NOT NULL,
    [VIN]            [char](17)      NOT NULL,
    [ModelYr]        [smallint]      NOT NULL,
    [UnitStatus]     [char](2)       NOT NULL,   -- AV, IS, SH (shop), SD (sold), RT
    [TerminalCd]     [char](3)       NOT NULL,
    [LastOdometer]   [int]           NULL,
    [LastOdometerDt] [datetime2](0)  NULL,
    [OdometerSrc]    [char](1)       NULL,       -- T telematics, F fuel card, M shop/manual
    [ModifiedDt]     [datetime2](0)  NULL,
    CONSTRAINT [PK_Tractor] PRIMARY KEY CLUSTERED ([TractorID]) ON [DATA]
) ON [DATA]
GO
CREATE UNIQUE NONCLUSTERED INDEX [UX_Tractor_UnitNo] ON [eqp].[Tractor]([UnitNo]) ON [INDEXES]
GO
CREATE TABLE [eqp].[TractorAudit](
    [AuditID]        [bigint] IDENTITY(1,1) NOT NULL,
    [TractorID]      [int]           NOT NULL,
    [OldOdometer]    [int]           NULL,
    [NewOdometer]    [int]           NULL,
    [OldStatus]      [char](2)       NULL,
    [NewStatus]      [char](2)       NULL,
    [ChangedBy]      [nvarchar](128) NOT NULL,
    [ChangedDt]      [datetime2](3)  NOT NULL,
    CONSTRAINT [PK_TractorAudit] PRIMARY KEY CLUSTERED ([AuditID]) ON [DATA]
) ON [DATA]
GO
CREATE TRIGGER [eqp].[TR_Tractor_Audit] ON [eqp].[Tractor] AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT eqp.TractorAudit (TractorID, OldOdometer, NewOdometer, OldStatus, NewStatus, ChangedBy, ChangedDt)
    SELECT i.TractorID, d.LastOdometer, i.LastOdometer, d.UnitStatus, i.UnitStatus, SUSER_SNAME(), SYSDATETIME()
    FROM   inserted i
    JOIN   deleted  d ON d.TractorID = i.TractorID;
END
GO

/* ---------- ops.LoadHeader -------------------------------------------- */
CREATE TABLE [ops].[LoadHeader](
    [LoadID]          [bigint] IDENTITY(1,1) NOT NULL,
    [LoadNo]          [varchar](12)   NOT NULL,
    [CustomerID]      [int]           NOT NULL,
    [LoadStatus]      [char](3)       NOT NULL,  -- PLN, DSP, ENR, DLV, BIL, CXL
    [TractorID]       [int]           NULL,
    [TrailerID]       [int]           NULL,
    [DriverID]        [int]           NULL,
    [OrigLocID]       [int]           NOT NULL,
    [DestLocID]       [int]           NOT NULL,
    [DispatchDt]      [datetime2](0)  NULL,
    [DeliverDt]       [datetime2](0)  NULL,      -- NULL until delivered
    [LoadedMiles]     [int]           NULL,
    [EmptyMiles]      [int]           NULL,
    [LinehaulAmt]     [decimal](10, 2) NULL,
    [FscAmt]          [decimal](10, 2) NULL,
    [FuelCostActual]  [decimal](10, 2) NOT NULL CONSTRAINT [DF_LoadHeader_Fuel] DEFAULT (0),
    [DispatchNote]    [varchar](500)  NULL,
    [CreatedDt]       [datetime2](0)  NOT NULL,
    [ModifiedDt]      [datetime2](0)  NULL,
    CONSTRAINT [PK_LoadHeader] PRIMARY KEY CLUSTERED ([LoadID]) ON [DATA]
) ON [DATA]
GO
CREATE UNIQUE NONCLUSTERED INDEX [UX_LoadHeader_LoadNo]  ON [ops].[LoadHeader]([LoadNo]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_LoadHeader_Status_Disp]    ON [ops].[LoadHeader]([LoadStatus],[DispatchDt]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_LoadHeader_Cust_Disp]      ON [ops].[LoadHeader]([CustomerID],[DispatchDt]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_LoadHeader_Tractor]        ON [ops].[LoadHeader]([TractorID]) ON [INDEXES]
CREATE NONCLUSTERED INDEX [IX_LoadHeader_Trailer]        ON [ops].[LoadHeader]([TrailerID]) ON [INDEXES]
GO

/* ---------- drv.Driver ------------------------------------------------ */
CREATE TABLE [drv].[Driver](
    [DriverID]     [int]          NOT NULL,
    [EmpNo]        [varchar](10)  NULL,
    [DriverType]   [char](1)      NOT NULL,   -- C company, O owner-operator, T trainee
    [DriverStatus] [char](1)      NOT NULL,
    [TerminalCd]   [char](3)      NOT NULL,
    [HireDt]       [date]         NOT NULL,
    [TermDt]       [date]         NULL,
    CONSTRAINT [PK_Driver] PRIMARY KEY CLUSTERED ([DriverID]) ON [DATA]
) ON [DATA]
GO

/* ---------- stl.* ----------------------------------------------------- */
-- One period is open at a time. SETTLE_CALC closes it and opens the next.
CREATE TABLE [stl].[SettlementPeriod](
    [PeriodID]     [int]          NOT NULL,
    [PeriodStart]  [date]         NOT NULL,
    [PeriodEnd]    [date]         NOT NULL,
    [PeriodStatus] [char](1)      NOT NULL,   -- O open, C closed
    [ClosedDt]     [datetime2](0) NULL,
    CONSTRAINT [PK_SettlementPeriod] PRIMARY KEY CLUSTERED ([PeriodID]) ON [DATA]
) ON [DATA]
GO
CREATE TABLE [stl].[SettlementDeduction](
    [DeductionID]  [bigint] IDENTITY(1,1) NOT NULL,
    [DriverID]     [int]            NOT NULL,
    [PeriodID]     [int]            NOT NULL,
    [DeductCd]     [char](4)        NOT NULL,  -- FUEL, CASH, INSR, ESCR, TRLR, MISC
    [Amount]       [decimal](9, 2)  NOT NULL,
    [SourceRef]    [varchar](24)    NULL,
    [CreatedDt]    [datetime2](0)   NOT NULL CONSTRAINT [DF_Deduct_Created] DEFAULT (sysdatetime()),
    CONSTRAINT [PK_SettlementDeduction] PRIMARY KEY CLUSTERED ([DeductionID]) ON [DATA],
    CONSTRAINT [FK_Deduct_Driver] FOREIGN KEY ([DriverID]) REFERENCES [drv].[Driver]([DriverID]),
    CONSTRAINT [FK_Deduct_Period] FOREIGN KEY ([PeriodID]) REFERENCES [stl].[SettlementPeriod]([PeriodID])
) ON [DATA]
GO
CREATE NONCLUSTERED INDEX [IX_Deduct_Driver_Period] ON [stl].[SettlementDeduction]([DriverID],[PeriodID]) INCLUDE ([DeductCd],[Amount]) ON [INDEXES]
GO
-- One row per owner-operator, created at onboarding.
CREATE TABLE [stl].[DriverBalance](
    [DriverID]      [int]            NOT NULL,
    [FuelOwedAmt]   [decimal](10, 2) NOT NULL,
    [EscrowAmt]     [decimal](10, 2) NOT NULL,
    [AdvanceAmt]    [decimal](10, 2) NOT NULL,
    [LastUpdDt]     [datetime2](0)   NOT NULL,
    CONSTRAINT [PK_DriverBalance] PRIMARY KEY CLUSTERED ([DriverID]) ON [DATA],
    CONSTRAINT [FK_DriverBalance_Driver] FOREIGN KEY ([DriverID]) REFERENCES [drv].[Driver]([DriverID])
) ON [DATA]
GO

/* ---------- ref.TruckStop --------------------------------------------- */
CREATE TABLE [ref].[TruckStop](
    [TruckStopID]  [int]          NOT NULL,   -- vendor's site number
    [ChainCd]      [char](3)      NOT NULL,
    [SiteName]     [varchar](60)  NOT NULL,
    [City]         [varchar](40)  NOT NULL,
    [StateCd]      [char](2)      NOT NULL,
    CONSTRAINT [PK_TruckStop] PRIMARY KEY CLUSTERED ([TruckStopID]) ON [DATA]
) ON [DATA]
GO

/* ---------- dbo.BatchControl ------------------------------------------ */
CREATE TABLE [dbo].[BatchControl](
    [BatchRunID]   [bigint] IDENTITY(1,1) NOT NULL,
    [JobName]      [sysname]       NOT NULL,
    [BusinessKey]  [varchar](60)   NOT NULL,   -- file name, period, date: whatever makes the run unique
    [RunStatus]    [char](1)       NOT NULL,   -- R running, C complete, F failed
    [StartDt]      [datetime2](0)  NOT NULL,
    [EndDt]        [datetime2](0)  NULL,
    [RestartKey]   [varchar](60)   NULL,       -- last unit of work committed
    [RowsIn]       [int]           NULL,
    [RowsPosted]   [int]           NULL,
    [RowsRejected] [int]           NULL,
    [ErrorMsg]     [nvarchar](2048) NULL,
    CONSTRAINT [PK_BatchControl] PRIMARY KEY CLUSTERED ([BatchRunID]) ON [DATA],
    CONSTRAINT [UX_BatchControl_Job_Key] UNIQUE NONCLUSTERED ([JobName],[BusinessKey]) ON [INDEXES]
) ON [DATA]
GO
```

## fleetops\_stats\_20260810.xlsx

[Open the file](inputs/fleetops_stats_20260810.xlsx) · Excel workbook, 10 KB

**Sheet: Tables**

| Schema | Table | Rows | Avg row bytes | Data pages (8 KB) | Data MB | Nonclustered index MB | Stats updated |
|---|---|---|---|---|---|---|---|
| dbo | BatchControl | 48213 | 182 | 1096 | 8.6 | 3 | 2026-08-05 |
| drv | Driver | 31877 | 96 | 389 | 3 | 0 | 2026-08-05 |
| eqp | Tractor | 21386 | 118 | 320 | 2.5 | 1 | 2026-08-05 |
| eqp | TractorAudit | 13702551 | 74 | 129270 | 1009.9 | 0 | 2026-08-05 |
| fuel | FuelCard | 9812 | 88 | 111 | 0.9 | 0 | 2026-08-05 |
| fuel | FuelException | 81406 | 236 | 2395 | 18.7 | 0 | 2026-08-05 |
| fuel | FuelTxn | 19512846 | 158 | 390257 | 3048.9 | 2312 | 2026-08-05 |
| fuel | IFTAStateGallons | 2314890 | 42 | 12581 | 98.3 | 84 | 2026-08-05 |
| ops | LoadHeader | 6904118 | 372 | 328768 | 2568.5 | 981 | 2026-08-05 |
| ref | TruckStop | 4288 | 124 | 67 | 0.5 | 0 | 2026-08-05 |
| stl | DriverBalance | 4870 | 56 | 36 | 0.3 | 0 | 2026-08-05 |
| stl | SettlementDeduction | 14233907 | 71 | 129400 | 1010.9 | 611 | 2026-08-05 |
| stl | SettlementPeriod | 554 | 38 | 3 | 0 | 0 | 2026-08-05 |

**Sheet: Indexes**

| Table | Index | Key columns | Included | Seeks since 08/03 | Scans since 08/03 | Updates since 08/03 |
|---|---|---|---|---|---|---|
| fuel.FuelCard | PK\_FuelCard | CardNo |   | 41288 | 12 | 34598 |
| fuel.FuelCard | IX\_FuelCard\_Tractor | TractorID |   | 3120 | 0 | 41 |
| fuel.FuelTxn | PK\_FuelTxn | FuelTxnID |   | 18220 | 96 | 56422 |
| fuel.FuelTxn | IX\_FuelTxn\_Tractor\_TxnDt | TractorID, TxnDt | Gallons, Amount | 210533 | 31 | 34598 |
| fuel.FuelTxn | IX\_FuelTxn\_Driver\_TxnDt | DriverID, TxnDt |   | 60214 | 0 | 34598 |
| fuel.FuelTxn | IX\_FuelTxn\_SettlementID | SettlementID |   | 8941 | 2 | 45510 |
| fuel.FuelTxn | IX\_FuelTxn\_TruckStop | TruckStopID, TxnDt |   | 2207 | 4 | 34598 |
| fuel.FuelException | PK\_FuelException | ExceptionID |   | 612 | 188 | 631 |
| fuel.IFTAStateGallons | PK\_IFTAStateGallons | TractorID, StateCd, TaxMonth |   | 19240 | 0 | 18546 |
| fuel.IFTAStateGallons | IX\_IFTAStateGallons\_Month | TaxMonth, StateCd | TaxableGallons | 88 | 3 | 18546 |
| eqp.Tractor | PK\_Tractor | TractorID |   | 9120554 | 1402 | 1044300 |
| eqp.Tractor | UX\_Tractor\_UnitNo | UnitNo |   | 2280910 | 55 | 12 |
| eqp.TractorAudit | PK\_TractorAudit | AuditID |   | 7 | 9 | 1046112 |
| ops.LoadHeader | PK\_LoadHeader | LoadID |   | 14402771 | 38 | 2204118 |
| ops.LoadHeader | UX\_LoadHeader\_LoadNo | LoadNo |   | 3310402 | 0 | 13702 |
| ops.LoadHeader | IX\_LoadHeader\_Status\_Disp | LoadStatus, DispatchDt |   | 1870226 | 4102 | 61544 |
| ops.LoadHeader | IX\_LoadHeader\_Cust\_Disp | CustomerID, DispatchDt |   | 402118 | 210 | 15920 |
| ops.LoadHeader | IX\_LoadHeader\_Tractor | TractorID |   | 655031 | 3 | 27418 |
| ops.LoadHeader | IX\_LoadHeader\_Trailer | TrailerID |   | 512887 | 1 | 27112 |
| drv.Driver | PK\_Driver | DriverID |   | 5120443 | 690 | 214 |
| stl.SettlementDeduction | PK\_SettlementDeduction | DeductionID |   | 18 | 6 | 14922 |
| stl.SettlementDeduction | IX\_Deduct\_Driver\_Period | DriverID, PeriodID | DeductCd, Amount | 94021 | 16 | 14922 |
| stl.DriverBalance | PK\_DriverBalance | DriverID |   | 88016 | 14 | 12740 |
| stl.SettlementPeriod | PK\_SettlementPeriod | PeriodID |   | 2204 | 910 | 2 |
| ref.TruckStop | PK\_TruckStop | TruckStopID |   | 99014 | 420 | 9 |

**Sheet: Column profile**

| Table | Column | Value | Rows | Remark |
|---|---|---|---|---|
| fuel.FuelTxn | VendorRef | NULL | 9588214 | all created before 03/01/2021 |
| fuel.FuelTxn | VendorRef | not NULL | 9924632 | 9,924,632 distinct. Avg length 17 |
| fuel.FuelTxn | SettleStatus | 'N' | 13489623 |   |
| fuel.FuelTxn | SettleStatus | 'O' | 10846 | none has a SettlementID yet |
| fuel.FuelTxn | SettleStatus | 'S' | 6012377 |   |
| fuel.FuelTxn | SettlementID | not NULL | 6012377 |   |
| fuel.FuelTxn | LoadID | NULL | 1702310 |   |
| fuel.FuelTxn | TractorID | distinct | 20951 |   |
| fuel.FuelCard | CardType | 'D' | 143 | 126 active, TractorID NULL on all |
| fuel.FuelCard | CardType | 'U' | 9669 | 6,842 active |
| fuel.FuelException | ResolvedDt | NULL | 318 |   |
| fuel.FuelException | ResolvedDt | over 180 days old | 72955 | never purged |
| fuel.FuelException | ResolvedDt | 180 days or newer | 8133 |   |
| fuel.IFTAStateGallons | TaxMonth | '2026-06-01' | 40377 |   |
| fuel.IFTAStateGallons | TaxMonth | '2026-07-01' | 40812 |   |
| fuel.IFTAStateGallons | TaxMonth | '2026-08-01' | 13406 | month to date |
| ops.LoadHeader | TractorID | distinct | 20874 | avg 331 loads per tractor, most 1,406 |
| ops.LoadHeader | DeliverDt | NULL | 9204 |   |
| eqp.Tractor | UnitStatus | 'AV','IS','SH' | 6127 | units in fleet |
| drv.Driver | DriverType | 'O' and active | 1894 |   |

**Sheet: Server**

| Setting | Value |
|---|---|
| Server | SLCSQLP04 (2-node availability group, SLCSQLP05 sync secondary) |
| Version | SQL Server 2019 Enterprise CU27, compat level 150 |
| CPU / memory | 24 cores / 384 GB, max server memory 352 GB |
| Recovery model | FULL, log backup every 15 min |
| READ\_COMMITTED\_SNAPSHOT | OFF |
| ALLOW\_SNAPSHOT\_ISOLATION | OFF |
| Lock escalation | TABLE (default) on all tables listed |
| Data files | DATA filegroup 1.62 TB, 210 GB free; INDEXES filegroup 640 GB, 96 GB free |
| Log file | 80 GB on its own volume, usual overnight high mark 22% |
| tempdb | 8 files x 16 GB |
| Taken | 08/10/2026 21:05 |

## fuel\_import\_log\_may-aug2026.csv

[Open the file](inputs/fuel_import_log_may-aug2026.csv) · CSV table, 9 KB

| LogID | RecvdDt | RecvdTime | FileName | Lines | DupLines | CardRejects | LinesPosted | FuelStops | DieselLines | LoadMatched | OwnerOpLines | NoUnitLines | NewSiteLines | AmtPosted | ImportedBy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3381 | 2026-05-01 | 00:32 | CFC\_20260501.txt | 5425 | 0 | 34 | 5391 | 2962 | 2864 | 4987 | 1622 | 6 | 0 | 1150780.33 | JHOWELL |
| 3382 | 2026-05-02 | 00:37 | CFC\_20260502.txt | 5043 | 0 | 32 | 5011 | 2804 | 2718 | 4640 | 1555 | 2 | 0 | 1054567.35 | OMASON |
| 3383 | 2026-05-04 | 00:27 | CFC\_20260504.txt | 8110 | 0 | 68 | 8042 | 4534 | 4388 | 7556 | 2438 | 9 | 0 | 1704690.02 | JHOWELL |
| 3384 | 2026-05-05 | 00:26 | CFC\_20260505.txt | 5432 | 0 | 55 | 5377 | 2978 | 2869 | 5050 | 1653 | 0 | 0 | 1161516.19 | JHOWELL |
| 3385 | 2026-05-06 | 00:31 | CFC\_20260506.txt | 5509 | 0 | 44 | 5465 | 3029 | 2933 | 5056 | 1690 | 6 | 0 | 1177892.81 | OMASON |
| 3386 | 2026-05-07 | 00:26 | CFC\_20260507.txt | 5615 | 0 | 66 | 5549 | 3033 | 2898 | 5155 | 1717 | 11 | 0 | 1123044.76 | OMASON |
| 3387 | 2026-05-08 | 00:27 | CFC\_20260508.txt | 5425 | 0 | 57 | 5368 | 2993 | 2904 | 4967 | 1694 | 3 | 1 | 1133818.53 | JHOWELL |
| 3388 | 2026-05-09 | 00:21 | CFC\_20260509.txt | 5230 | 0 | 43 | 5187 | 2917 | 2839 | 4804 | 1560 | 9 | 0 | 1136242.63 | OMASON |
| 3389 | 2026-05-11 | 00:42 | CFC\_20260511.txt | 8159 | 4 | 83 | 8072 | 4524 | 4388 | 7506 | 2543 | 11 | 0 | 1738124.53 | JHOWELL |
| 3390 | 2026-05-12 | 00:48 | CFC\_20260512.txt | 5332 | 0 | 42 | 5290 | 2904 | 2813 | 4926 | 1587 | 0 | 0 | 1126432.70 | JHOWELL |
| 3391 | 2026-05-13 | 01:22 | CFC\_20260513.txt | 5339 | 0 | 41 | 5298 | 2934 | 2823 | 4916 | 1582 | 3 | 0 | 1116760.82 | OMASON |
| 3392 | 2026-05-14 | 00:33 | CFC\_20260514.txt | 5710 | 0 | 68 | 5642 | 3083 | 2946 | 5205 | 1759 | 5 | 0 | 1126964.39 | OMASON |
| 3393 | 2026-05-15 | 00:23 | CFC\_20260515.txt | 5611 | 0 | 59 | 5552 | 3071 | 2965 | 5120 | 1774 | 3 | 0 | 1186543.59 | JHOWELL |
| 3394 | 2026-05-16 | 00:28 | CFC\_20260516.txt | 5081 | 0 | 35 | 5046 | 2811 | 2735 | 4702 | 1523 | 6 | 0 | 1066975.78 | OMASON |
| 3395 | 2026-05-18 | 00:42 | CFC\_20260518.txt | 8135 | 4 | 58 | 8073 | 4407 | 4233 | 7439 | 2561 | 0 | 2 | 1660652.90 | JHOWELL |
| 3396 | 2026-05-19 | 00:43 | CFC\_20260519.txt | 5383 | 0 | 48 | 5335 | 2996 | 2877 | 4954 | 1691 | 6 | 0 | 1148883.32 | JHOWELL |
| 3397 | 2026-05-20 | 00:27 | CFC\_20260520.txt | 5595 | 4 | 62 | 5529 | 3027 | 2936 | 5161 | 1743 | 5 | 0 | 1171274.75 | OMASON |
| 3398 | 2026-05-21 | 00:38 | CFC\_20260521.txt | 5442 | 0 | 58 | 5384 | 3002 | 2883 | 5065 | 1722 | 6 | 0 | 1132504.41 | OMASON |
| 3399 | 2026-05-22 | 00:32 | CFC\_20260522.txt | 5502 | 0 | 60 | 5442 | 3059 | 2953 | 5023 | 1680 | 0 | 0 | 1169970.08 | JHOWELL |
| 3400 | 2026-05-23 | 00:27 | CFC\_20260523.txt | 5090 | 0 | 47 | 5043 | 2764 | 2670 | 4630 | 1518 | 8 | 0 | 1043763.79 | OMASON |
| 3401 | 2026-05-26 | 00:52 | CFC\_20260526.txt | 11825 | 17 | 110 | 11698 | 6502 | 6216 | 10867 | 3660 | 7 | 0 | 2462462.46 | JHOWELL |
| 3402 | 2026-05-27 | 00:21 | CFC\_20260527.txt | 5551 | 0 | 40 | 5511 | 3089 | 2987 | 5118 | 1756 | 6 | 0 | 1166209.30 | OMASON |
| 3403 | 2026-05-28 | 00:47 | CFC\_20260528.txt | 5398 | 0 | 46 | 5352 | 2984 | 2885 | 5009 | 1628 | 6 | 0 | 1160414.74 | OMASON |
| 3404 | 2026-05-29 | 00:44 | CFC\_20260529.txt | 5479 | 0 | 44 | 5435 | 3002 | 2871 | 5030 | 1674 | 6 | 0 | 1157206.76 | JHOWELL |
| 3405 | 2026-05-30 | 00:28 | CFC\_20260530.txt | 5096 | 0 | 50 | 5046 | 2850 | 2764 | 4669 | 1566 | 0 | 0 | 1076048.71 | OMASON |
| 3406 | 2026-06-01 | 00:45 | CFC\_20260601.txt | 8243 | 0 | 71 | 8172 | 4490 | 4329 | 7534 | 2568 | 0 | 0 | 1760302.23 | JHOWELL |
| 3407 | 2026-06-02 | 00:50 | CFC\_20260602.txt | 5466 | 0 | 45 | 5421 | 3010 | 2917 | 5054 | 1633 | 11 | 0 | 1124190.71 | JHOWELL |
| 3408 | 2026-06-03 | 00:45 | CFC\_20260603.txt | 5454 | 0 | 61 | 5393 | 2944 | 2823 | 4989 | 1658 | 9 | 1 | 1130891.57 | OMASON |
| 3409 | 2026-06-04 | 00:39 | CFC\_20260604.txt | 5688 | 0 | 59 | 5629 | 3089 | 3004 | 5197 | 1715 | 6 | 0 | 1166237.69 | OMASON |
| 3410 | 2026-06-05 | 00:31 | CFC\_20260605.txt | 5526 | 0 | 58 | 5468 | 3005 | 2913 | 5075 | 1691 | 2 | 0 | 1171052.13 | JHOWELL |
| 3411 | 2026-06-06 | 00:35 | CFC\_20260606.txt | 5362 | 0 | 38 | 5324 | 2990 | 2875 | 4997 | 1650 | 6 | 0 | 1122621.83 | OMASON |
| 3412 | 2026-06-08 | 00:46 | CFC\_20260608.txt | 7908 | 0 | 90 | 7818 | 4375 | 4262 | 7230 | 2500 | 9 | 0 | 1634495.29 | JHOWELL |
| 3413 | 2026-06-09 | 01:37 | CFC\_20260609.txt | 5384 | 0 | 61 | 5323 | 2995 | 2869 | 4964 | 1673 | 11 | 0 | 1149943.77 | JHOWELL |
| 3414 | 2026-06-10 | 00:29 | CFC\_20260610.txt | 5315 | 0 | 55 | 5260 | 2909 | 2827 | 4893 | 1598 | 5 | 0 | 1121951.11 | OMASON |
| 3415 | 2026-06-11 | 00:52 | CFC\_20260611.txt | 5718 | 9 | 38 | 5671 | 3196 | 3092 | 5232 | 1776 | 2 | 0 | 1197147.14 | OMASON |
| 3416 | 2026-06-12 | 00:38 | CFC\_20260612.txt | 5592 | 0 | 52 | 5540 | 3109 | 3030 | 5181 | 1712 | 4 | 0 | 1174448.45 | JHOWELL |
| 3417 | 2026-06-13 | 00:50 | CFC\_20260613.txt | 5024 | 0 | 42 | 4982 | 2720 | 2627 | 4656 | 1584 | 8 | 0 | 1041190.07 | OMASON |
| 3418 | 2026-06-15 | 00:32 | CFC\_20260615.txt | 8034 | 0 | 49 | 7985 | 4434 | 4291 | 7384 | 2474 | 5 | 3 | 1663028.98 | JHOWELL |
| 3419 | 2026-06-16 | 00:38 | CFC\_20260616.txt | 5206 | 0 | 31 | 5175 | 2896 | 2768 | 4840 | 1613 | 6 | 0 | 1079169.17 | JHOWELL |
| 3420 | 2026-06-17 | 00:40 | CFC\_20260617.txt | 5676 | 0 | 67 | 5609 | 3134 | 3035 | 5246 | 1758 | 3 | 0 | 1177818.10 | OMASON |
| 3421 | 2026-06-18 | 00:36 | CFC\_20260618.txt | 5567 | 412 | 56 | 5099 | 2831 | 2742 | 4799 | 1603 | 0 | 0 | 1091641.17 | OMASON |
| 3422 | 2026-06-19 | 00:37 | CFC\_20260619.txt | 5461 | 0 | 60 | 5401 | 3045 | 2928 | 5025 | 1665 | 3 | 0 | 1148319.27 | JHOWELL |
| 3423 | 2026-06-20 | 00:48 | CFC\_20260620.txt | 5363 | 0 | 54 | 5309 | 2902 | 2827 | 4951 | 1645 | 0 | 0 | 1119385.99 | OMASON |
| 3424 | 2026-06-22 | 00:28 | CFC\_20260622.txt | 8053 | 0 | 56 | 7997 | 4359 | 4169 | 7457 | 2553 | 8 | 0 | 1665632.99 | JHOWELL |
| 3425 | 2026-06-23 | 00:52 | CFC\_20260623.txt | 5422 | 0 | 62 | 5360 | 3026 | 2915 | 4981 | 1681 | 0 | 0 | 1128920.34 | JHOWELL |
| 3426 | 2026-06-24 | 00:37 | CFC\_20260624.txt | 5605 | 4 | 47 | 5554 | 3091 | 3013 | 5135 | 1704 | 4 | 0 | 1219393.68 | OMASON |
| 3427 | 2026-06-25 | 01:11 | CFC\_20260625.txt | 5372 | 0 | 34 | 5338 | 2963 | 2845 | 4991 | 1658 | 0 | 0 | 1155560.96 | OMASON |
| 3428 | 2026-06-26 | 00:37 | CFC\_20260626.txt | 5627 | 0 | 63 | 5564 | 3109 | 3001 | 5191 | 1735 | 4 | 0 | 1181080.35 | JHOWELL |
| 3429 | 2026-06-27 | 00:24 | CFC\_20260627.txt | 5158 | 0 | 46 | 5112 | 2871 | 2774 | 4762 | 1589 | 6 | 0 | 1067671.78 | OMASON |
| 3430 | 2026-06-29 | 00:36 | CFC\_20260629.txt | 8224 | 0 | 50 | 8174 | 4524 | 4410 | 7573 | 2618 | 0 | 0 | 1745896.16 | JHOWELL |
| 3431 | 2026-06-30 | 00:50 | CFC\_20260630.txt | 5342 | 17 | 58 | 5267 | 2941 | 2831 | 4936 | 1608 | 4 | 1 | 1141331.57 | JHOWELL |
| 3432 | 2026-07-01 | 00:31 | CFC\_20260701.txt | 5331 | 0 | 60 | 5271 | 2969 | 2854 | 4948 | 1681 | 5 | 0 | 1089349.85 | OMASON |
| 3433 | 2026-07-02 | 00:45 | CFC\_20260702.txt | 5548 | 4 | 60 | 5484 | 3025 | 2949 | 5129 | 1756 | 8 | 0 | 1191052.67 | OMASON |
| 3434 | 2026-07-03 | 00:32 | CFC\_20260703.txt | 5595 | 0 | 39 | 5556 | 3049 | 2925 | 5161 | 1720 | 3 | 0 | 1166707.79 | JHOWELL |
| 3435 | 2026-07-06 | 00:48 | CFC\_20260706.txt | 9405 | 0 | 76 | 9329 | 5206 | 5076 | 8588 | 2975 | 6 | 0 | 1980680.14 | JHOWELL |
| 3436 | 2026-07-07 | 00:46 | CFC\_20260707.txt | 5168 | 0 | 60 | 5108 | 2806 | 2723 | 4735 | 1560 | 6 | 0 | 1109042.96 | JHOWELL |
| 3437 | 2026-07-08 | 00:44 | CFC\_20260708.txt | 5585 | 0 | 34 | 5551 | 3077 | 2948 | 5180 | 1711 | 2 | 0 | 1152374.22 | OMASON |
| 3438 | 2026-07-09 | 00:49 | CFC\_20260709.txt | 5685 | 4 | 66 | 5615 | 3070 | 2986 | 5208 | 1752 | 0 | 0 | 1203557.09 | OMASON |
| 3439 | 2026-07-10 | 00:38 | CFC\_20260710.txt | 5558 | 0 | 66 | 5492 | 3100 | 2992 | 5147 | 1718 | 8 | 0 | 1150197.93 | JHOWELL |

… (26 more rows and more columns in the original file)

## sqlagent\_jobs\_SLCSQLP04.csv

[Open the file](inputs/sqlagent_jobs_SLCSQLP04.csv) · CSV table, 2 KB

| JobName | Enabled | DatabaseName | Schedule | StartTime | AvgMin90d | MaxMin90d | TablesRead | TablesWritten | Owner | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| AUDIT\_PURGE | Y | FleetOps | Daily | 22:15 | 9 | 14 |   | eqp.TractorAudit | DBS | deletes audit rows over 90 days old, 5,000 at a time |
| DBCC\_CHECKDB | Y | FleetOps | Sat | 20:00 | 142 | 165 | all |   | DBS |   |
| DIFF\_BACKUP | Y | FleetOps | Mon-Sat | 23:00 | 21 | 28 |   |   | DBS |   |
| DRV\_BAL\_RECON | Y | FleetOps | Daily | 01:30 | 6 | 9 | stl.DriverBalance; stl.SettlementDeduction |   | Settlements | adds up deductions against balances, emails Settlements if a driver is out |
| DW\_EXTRACT\_FLEET | Y | FleetOps | Daily | 03:00 | 41 | 58 | fuel.FuelTxn; ops.LoadHeader; eqp.Tractor; drv.Driver |   | BI | incremental on CreatedDt / ModifiedDt |
| FSC\_RATE\_LOAD | Y | FleetOps | Tue | 00:15 | 1 | 1 |   | ref.FuelSurcharge | Pricing | DOE weekly diesel average |
| FUEL\_PRICE\_LOAD | Y | FleetOps | Daily | 00:05 | 3 | 4 | ref.TruckStop | ref.SitePrice | Fuel Desk |   |
| FUEL\_TAX\_QTR | Y | FleetOps | 15th of Jan/Apr/Jul/Oct | 04:00 | 12 | 12 | fuel.IFTAStateGallons; ops.LoadHeader | tax.IFTAReturn | Tax |   |
| FULL\_BACKUP | Y | FleetOps | Sun | 22:00 | 94 | 118 |   |   | DBS |   |
| IDX\_MAINT\_WEEKLY | Y | FleetOps | Sun | 01:00 | 155 | 190 |   | rebuild/reorg, all tables over 1,000 pages | DBS | ONLINE where the index allows it |
| INV\_BILLING\_NIGHTLY | Y | FleetOps | Mon-Fri | 20:30 | 35 | 52 | ops.LoadHeader | bil.Invoice; ops.LoadHeader | Billing | DLV to BIL |
| LOAD\_STATUS\_SYNC | Y | FleetOps | Every 10 min | 00:00 | 0.5 | 1.5 |   | ops.LoadHeader | Dispatch Systems | status and times from driver tablets, 24x7 |
| LOG\_BACKUP | Y | FleetOps | Every 15 min | 00:00 | 1 | 3 |   |   | DBS |   |
| OLD\_FUEL\_AS400\_PULL | N | FleetOps | Daily | 02:30 |   |   |   | fuel.FuelTxn | DBS | off since 03/2021, keep for audit |
| PM\_DUE\_LIST | Y | FleetOps | Daily | 04:45 | 4 | 5 | eqp.Tractor; shp.ServicePlan | shp.PMDue | Maintenance | uses LastOdometer |
| SETTLE\_CALC | Y | FleetOps | Tue | 02:00 | 48 | 71 | stl.SettlementDeduction; stl.SettlementPeriod; fuel.FuelTxn; ops.LoadHeader; drv.Driver | stl.SettlementHeader; stl.DriverBalance; stl.SettlementPeriod; fuel.FuelTxn (SettlementID) | Settlements | weekly owner-operator settlement; checks must be at the bank by 06:00 |
| SETTLE\_PRINT | Y | FleetOps | Tue | 04:15 | 22 | 30 | stl.SettlementHeader; stl.SettlementDeduction |   | Settlements | starts on the clock, not chained to SETTLE\_CALC |
| STATS\_UPDATE | Y | FleetOps | Wed | 04:00 | 26 | 33 |   |   | DBS |   |
| TELEMATICS\_ODO\_LOAD | Y | FleetOps | Every 30 min | 00:10 | 0.7 | 1.2 |   | eqp.Tractor | Maintenance | about 3,100 units a run, only if reading is higher; 24x7 |
