# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPL\_DW\_Development\_Standards\_v3.2.pdf

[Open the file](inputs/BPL_DW_Development_Standards_v3.2.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
Brays Point Linen & Uniform Service   DW Development Standards v3.2   Internal and contractors
Page 1
Data Warehouse Development Standards
Brays Point Linen & Uniform Service, Business Intelligence
Version
Date
Changed by
Change
3.0
2025-02-10
Ravi Hernandez
Rewritten for SQL Server 2022
3.1
2025-10-06
Ravi Hernandez
Load framework procedures added (6.1)
3.2
2026-05-18
Ravi Hernandez
Required tests (8.2) and review severities (9.2) added
1. Use of this document
These standards apply to everything that goes into the DW database, whether built by our own staff or by a
contractor. "Must" is a requirement. "Should" is the normal way of doing it, and a different choice is fine if the reason
is written in the header comment. Exceptions to a "must" are agreed with the DBA before the build and noted in the
design spec.
2. Names and headers
2.1
Tables are singular, in PascalCase, in schema dw. They start with Dim or Fact. Stage tables keep the source
name with a source prefix (stg.RT_ for RouteTrak).
2.2
Columns are in PascalCase. Surrogate keys end in Key. Other endings: Id and Nbr for source identifiers, Cd
for codes, Name, Desc, Amt for money, Pct for percentages, Flag for Y/N, Date, Dtm for date and time.
Quantities start with Qty, bit columns with Is.
2.3
Constraints and indexes are named by type, table and columns: PK_Table, UQ_Table_Columns,
FK_Table_ReferencedTable, DF_Table_Column, IX_Table_Columns.
2.4
Load procedures are etl.usp_Load_ followed by the table name. Reporting views are in schema mart and
start with vw_.
2.5
Every procedure and view must start with a header comment block giving object, purpose, author, release
and change history.
3. Data types
3.1
Column types and lengths must match the approved design spec. Text columns are at least as long as the
source column.
3.2
Money must be decimal. Use decimal(12,2) for extended amounts and decimal(9,4) for unit prices. Float, real
and money are not used for any Amt column.
3.3
Calendar dates are date. Timestamps are datetime2(0), except watermarks, which are datetime2(3) to match
the source.
4. Tables
4.1
Every Dim and Fact table has an integer identity surrogate key as its primary key.
4.2
The grain must be enforced by the database. A Type 1 dimension has a unique constraint on the source key,
a Type 2 dimension on the source key and RowStartDate, and a fact table on the source columns that make
up its grain.
4.3
Every Dim and Fact table must have the four audit columns InsertBatchId, UpdateBatchId, InsertDtm and
UpdateDtm.
4.4
Every dimension must have an unknown member with key -1, inserted by the table script.

--- page 2 of 3 ---
Brays Point Linen & Uniform Service   DW Development Standards v3.2   Internal and contractors
Page 2
4.5
Fact tables must declare foreign keys to their dimensions, and the key columns are NOT NULL.
4.6
The table script must end with a rollback block that removes everything the release adds, in an order that will
run.
5. Slowly changing dimensions
5.1
The design spec lists which columns are Type 1 and which are Type 2. A change to a Type 1 column is
written to every version of the row. A change to any Type 2 column closes the current version and opens a
new one.
5.2
Change detection must treat NULL as a value, so that NULL to a value and a value to NULL both count as
changes. Use this form:
WHERE EXISTS (SELECT s.ColA, s.ColB EXCEPT SELECT d.ColA, d.ColB)
5.3
RowStartDate and RowEndDate are both inclusive. The first version of a row starts on 1900-01-01. A later
version starts on the load date, and the version before it ends on the day before. The open version ends on
9999-12-31. For any one date there must be exactly one version of a source key.
6. Load procedures
6.1
Every load procedure takes @BatchId, logs its start and end through etl.usp_StepStart and etl.usp_StepEnd,
and does its writes inside one transaction in a TRY/CATCH block. On error it rolls back, logs status F and
rethrows.
6.2
Joins between source tables must use the full source key as documented in the design spec.
6.3
A fact row must never be lost because a dimension row is missing. Look up dimensions with an outer join and
use key -1 when nothing is found. For a Type 2 dimension, look up the version in effect on the business date
of the fact row.
6.4
Where a source document can be corrected or cancelled after it is loaded, the next run must bring the fact
into line with the source, including removing rows that no longer qualify.
6.5
Incremental loads use a watermark in etl.LoadWatermark. It must be set from the latest source timestamp
among the rows read from stage in that run. If no rows were read, it stays where it was. The server clock is
not used.
6.6
Running a procedure a second time for the same batch must leave the tables as they were after the first run.
6.7
Not allowed in load code: SELECT *, hard-coded database names or batch numbers, NOLOCK, cursors.
7. Reporting views
7.1
Ratios and percentages are worked out from summed quantities, never by averaging row-level ratios. Convert
to decimal before dividing, and guard against a zero denominator.
7.2
Round only in the final column list.
8. Testing
8.1
Development test data must include every plant the release will load in production.
8.2
The test plan must include at least the tests below, where they apply to the objects in the release.
Test
What it must show
a. Reconciliation
Fact row count and summed quantities equal stage, by plant
b. Rerun
Second run of the same batch changes nothing

--- page 3 of 3 ---
Brays Point Linen & Uniform Service   DW Development Standards v3.2   Internal and contractors
Page 3
Test
What it must show
c. Type 2 change
One change for each Type 2 column, plus NULL to value and value to NULL where the column
allows NULL. Version dates checked for gaps and overlaps
d. Unknown member
One fact row with no match for each dimension, loaded with key -1
e. Late fact
A fact row dated before the current version of its dimension row picks up the older version
f. Correction and cancellation
A document corrected after it was loaded, and one cancelled after it was loaded
g. Calculations
Each calculated column checked by hand, including both sides of any threshold
8.3
A test is marked Pass only when the actual result equals the expected result. There is no tolerance on counts
or sums. A difference is marked Fail and explained. Every planned test must have been run before the
release can be approved.
9. Peer review
9.1
No release is deployed without a completed Peer Review Record. The reviewer is someone who did not write
the code. The review covers the scripts, the test plan and the results, read against the approved design spec
and these standards.
9.2
Severity of findings:
Severity
Use when
Critical
In ordinary nightly running the code would load wrong, missing or duplicate data, or would show users
wrong figures
Major
A "must" in these standards or a point in the design spec is not met, but that alone would not put wrong data
in front of users. Includes missing, incomplete or wrongly marked tests
Minor
Names, headers, comments or layout only
9.3
Decision:
Decision
Use when
Approved
No findings
Approved with minor changes
Minor findings only. The author fixes them and the release goes ahead without a second
review
Rework and re-review
Any Critical or Major finding is open
9.4
Each separate defect is its own finding. Give the file, the object, the line numbers in the file as delivered, the
standard or spec reference, what is wrong, what it does to the data or the users, and the change required.
The reviewer does not edit the scripts.
```

## PR-2026-031\_Peer\_Review\_Record.xlsx

[Open the file](inputs/PR-2026-031_Peer_Review_Record.xlsx) · Excel workbook, 11 KB

**Sheet: Record**

| Peer Review Record |   |
|---|---|
| Brays Point Linen &amp; Uniform Service, Business Intelligence   Form BI-07, rev. 4 |   |
| Review number | PR-2026-031 |
| Release | R26-09B Route Delivery and Linen Loss |
| Author | Abebe Peterson, Sabine Fork Data Partners |
| Reviewer | Priya Jordan |
| Package received | 2026-09-15 |
| Review due | 2026-09-17 |
| Planned deployment | 2026-09-26 |
| Files reviewed |   |
| Date reviewed |   |
| Hours spent |   |
| Findings | Count |
| Critical | 0 |
| Major | 0 |
| Minor | 0 |
| Total | 0 |
| Decision |   |
| Decision (std 9.3) |   |
| Reason, and what must be back for re-review |   |
| Reviewer sign-off |   |
| BI Manager (Kelly Scott) |   |

**Sheet: Checklist**

| Checklist |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Answer Yes, No or N/A. Every No needs a finding number. |   |   |   |   |   |   |
| No. | Area | Check | Standard | Answer | Finding no. | Comment |
| 1 | Design | Tables, columns, types and lengths match the approved design spec | 3.1 |   |   |   |
| 2 | Design | Names of tables, columns, constraints, indexes and procedures follow the standard | 2.1-2.4 |   |   |   |
| 3 | Design | Amt columns are decimal | 3.2 |   |   |   |
| 4 | Design | Surrogate primary key on every table | 4.1 |   |   |   |
| 5 | Design | Unique constraint enforces the grain of every table | 4.2 |   |   |   |
| 6 | Design | Four audit columns on every table | 4.3 |   |   |   |
| 7 | Design | Unknown member inserted for every dimension | 4.4 |   |   |   |
| 8 | Design | Foreign keys declared on facts | 4.5 |   |   |   |
| 9 | Design | Rollback block present, complete and in a workable order | 4.6 |   |   |   |
| 10 | Dimensions | Type 1 changes reach every version | 5.1 |   |   |   |
| 11 | Dimensions | Every Type 2 column in the spec is compared | 5.1 |   |   |   |
| 12 | Dimensions | Change detection treats NULL as a value | 5.2 |   |   |   |
| 13 | Dimensions | Version dates leave no gap and no overlap | 5.3 |   |   |   |
| 14 | Loads | Step logging, TRY/CATCH and one transaction in every procedure | 6.1 |   |   |   |
| 15 | Loads | Joins use the full source key | 6.2 |   |   |   |
| 16 | Loads | Unmatched dimension rows go to key -1 and no fact row is dropped | 6.3 |   |   |   |
| 17 | Loads | Type 2 lookups use the version in effect on the business date | 6.3 |   |   |   |
| 18 | Loads | Corrected and cancelled documents are brought into line | 6.4 |   |   |   |
| 19 | Loads | Watermark is set from the source timestamps read | 6.5 |   |   |   |
| 20 | Loads | Nothing on the not-allowed list | 6.7 |   |   |   |
| 21 | Views | Percentages come from summed quantities, with decimal division and a zero guard | 7.1 |   |   |   |
| 22 | All code | Header comment block on every procedure and view | 2.5 |   |   |   |
| 23 | Testing | Test data covers every plant in the release | 8.1 |   |   |   |
| 24 | Testing | All required tests that apply are in the plan | 8.2 |   |   |   |
| 25 | Testing | Every planned test was run, and Pass is used only where actual equals expected | 8.3 |   |   |   |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per defect. Line numbers are those in the file as delivered. The last two columns are for the author. |   |   |   |   |   |   |   |   |   |   |
| No. | File | Object | Lines | Severity | Standard or spec ref. | What is wrong | Effect | Required change | Author response | Fixed on |
| 1 |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |

## R26-09B\_01\_tables.sql

[Open the file](inputs/R26-09B_01_tables.sql) · SQL code, 7 KB

```
/* =====================================================================================
   Release   : R26-09B  Route Delivery and Linen Loss
   Script    : 01 of 03 - tables, unknown members, watermark row
   Author    : Abebe Peterson, Sabine Fork Data Partners
   Run order : 01 tables, 02 load procs, 03 mart view
   Needs     : schemas stg, dw, etl, mart; dw.DimDate; etl.LoadWatermark (all in PROD now)

   Change history
   2026-08-24  AP  First cut from design spec v1.2
   2026-09-02  AP  Added indexes for the loss view, page compression on the fact
   2026-09-04  AP  Rollback block moved to the end of this script
   ===================================================================================== */
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* -------------------------------------------------------------------------------------
   dw.DimCustomerSite   Type 2. One row per delivery site per version.
   ------------------------------------------------------------------------------------- */
CREATE TABLE dw.DimCustomerSite
(
    SiteKey             int IDENTITY(1,1)   NOT NULL,
    SiteId              varchar(10)         NOT NULL,
    CustomerNbr         varchar(10)         NOT NULL,
    SiteName            varchar(80)         NOT NULL,
    CityName            varchar(40)         NULL,
    StateCd             char(2)             NULL,
    PostalCd            varchar(10)         NULL,
    SiteStatusCd        char(1)             NOT NULL,
    SegmentCd           char(3)             NOT NULL,
    HomePlantCd         char(3)             NOT NULL,
    RouteNbr            varchar(6)          NULL,
    PriceGroupCd        varchar(4)          NOT NULL,
    LossAllowancePct    decimal(5,2)        NULL,
    RowStartDate        date                NOT NULL,
    RowEndDate          date                NOT NULL,
    IsCurrent           bit                 NOT NULL,
    InsertBatchId       int                 NOT NULL,
    UpdateBatchId       int                 NULL,
    InsertDtm           datetime2(0)        NOT NULL
        CONSTRAINT DF_DimCustomerSite_InsertDtm DEFAULT (SYSDATETIME()),
    UpdateDtm           datetime2(0)        NULL,
    CONSTRAINT PK_DimCustomerSite PRIMARY KEY CLUSTERED (SiteKey),
    CONSTRAINT UQ_DimCustomerSite_SiteId_RowStartDate UNIQUE (SiteId, RowStartDate)
);
GO

/* -------------------------------------------------------------------------------------
   dw.DimLinenItem   Type 1. One row per item number.
   ------------------------------------------------------------------------------------- */
CREATE TABLE dw.DimLinenItem
(
    ItemKey             int IDENTITY(1,1)   NOT NULL,
    ItemNbr             varchar(12)         NOT NULL,
    ItemDesc            varchar(60)         NOT NULL,
    CategoryCd          char(3)             NOT NULL,
    StdWeightLb         decimal(6,3)        NOT NULL,
    ReplacementCostAmt  decimal(9,2)        NOT NULL,
    RfidFlag            char(1)             NOT NULL,
    InsertBatchId       int                 NOT NULL,
    UpdateBatchId       int                 NULL,
    InsertDtm           datetime2(0)        NOT NULL
        CONSTRAINT DF_DimLinenItem_InsertDtm DEFAULT (SYSDATETIME()),
    UpdateDtm           datetime2(0)        NULL,
    CONSTRAINT PK_DimLinenItem PRIMARY KEY CLUSTERED (ItemKey),
    CONSTRAINT UQ_DimLinenItem_ItemNbr UNIQUE (ItemNbr)
);
GO

/* -------------------------------------------------------------------------------------
   dw.FactDeliveryLine   One row per plant, ticket and line.
   ------------------------------------------------------------------------------------- */
CREATE TABLE dw.FactDeliveryLine
(
    DeliveryLineKey     bigint IDENTITY(1,1) NOT NULL,
    DeliveryDateKey     int                 NOT NULL,
    SiteKey             int                 NOT NULL,
    ItemKey             int                 NOT NULL,
    PlantCd             char(3)             NOT NULL,
    TicketNbr           varchar(10)         NOT NULL,
    LineNbr             smallint            NOT NULL,
    QtyDelivered        int                 NOT NULL,
    QtyReturned         int                 NOT NULL,
    QtyLost             int                 NOT NULL,
    PriceUomCd          char(2)             NOT NULL,
    UnitPriceAmt        decimal(9,4)        NOT NULL,
    ExtendedAmt         decimal(12,2)       NOT NULL,
    UnitReplCostAmt     decimal(9,2)        NOT NULL,
    LossValueAmt        float               NOT NULL,
    InsertBatchId       int                 NOT NULL,
    UpdateBatchId       int                 NULL,
    InsertDtm           datetime2(0)        NOT NULL
        CONSTRAINT DF_FactDeliveryLine_InsertDtm DEFAULT (SYSDATETIME()),
    UpdateDtm           datetime2(0)        NULL,
    CONSTRAINT PK_FactDeliveryLine PRIMARY KEY CLUSTERED (DeliveryLineKey),
    CONSTRAINT FK_FactDeliveryLine_DimDate
        FOREIGN KEY (DeliveryDateKey) REFERENCES dw.DimDate (DateKey),
    CONSTRAINT FK_FactDeliveryLine_DimCustomerSite
        FOREIGN KEY (SiteKey) REFERENCES dw.DimCustomerSite (SiteKey),
    CONSTRAINT FK_FactDeliveryLine_DimLinenItem
        FOREIGN KEY (ItemKey) REFERENCES dw.DimLinenItem (ItemKey)
)
WITH (DATA_COMPRESSION = PAGE);
GO

CREATE NONCLUSTERED INDEX IX_FactDeliveryLine_DeliveryDateKey
    ON dw.FactDeliveryLine (DeliveryDateKey)
    INCLUDE (SiteKey, QtyDelivered, QtyLost, LossValueAmt)
    WITH (DATA_COMPRESSION = PAGE);

CREATE NONCLUSTERED INDEX idx_fact_site
    ON dw.FactDeliveryLine (SiteKey)
    WITH (DATA_COMPRESSION = PAGE);
GO

/* -------------------------------------------------------------------------------------
   Unknown members (key -1)
   ------------------------------------------------------------------------------------- */
SET IDENTITY_INSERT dw.DimCustomerSite ON;
INSERT INTO dw.DimCustomerSite
    (SiteKey, SiteId, CustomerNbr, SiteName, SiteStatusCd, SegmentCd, HomePlantCd,
     PriceGroupCd, RowStartDate, RowEndDate, IsCurrent, InsertBatchId)
VALUES
    (-1, 'UNKNOWN', 'UNKNOWN', 'Unknown site', 'U', 'UNK', 'UNK',
     'UNK', '1900-01-01', '9999-12-31', 1, 0);
SET IDENTITY_INSERT dw.DimCustomerSite OFF;

SET IDENTITY_INSERT dw.DimLinenItem ON;
INSERT INTO dw.DimLinenItem
    (ItemKey, ItemNbr, ItemDesc, CategoryCd, StdWeightLb, ReplacementCostAmt, RfidFlag, InsertBatchId)
VALUES
    (-1, 'UNKNOWN', 'Unknown item', 'UNK', 0, 0, 'N', 0);
SET IDENTITY_INSERT dw.DimLinenItem OFF;
GO

/* -------------------------------------------------------------------------------------
   Watermark row. 1900-01-01 makes the first run take everything in stage.
   ------------------------------------------------------------------------------------- */
IF NOT EXISTS (SELECT 1 FROM etl.LoadWatermark WHERE ProcessName = 'FactDeliveryLine')
    INSERT INTO etl.LoadWatermark (ProcessName, WatermarkDtm)
    VALUES ('FactDeliveryLine', '1900-01-01');
GO

/* =====================================================================================
   ROLLBACK R26-09B  - run by hand, in this order
   -------------------------------------------------------------------------------------
   DROP VIEW IF EXISTS mart.vw_SiteLossMonthly;
   DROP PROCEDURE IF EXISTS etl.usp_Load_FactDeliveryLine;
   DROP PROCEDURE IF EXISTS etl.usp_Load_DimLinenItem;
   DROP PROCEDURE IF EXISTS etl.usp_Load_DimCustomerSite;
   DROP TABLE IF EXISTS dw.FactDeliveryLine;
   DROP TABLE IF EXISTS dw.DimLinenItem;
   DROP TABLE IF EXISTS dw.DimCustomerSite;
   DELETE FROM etl.LoadWatermark WHERE ProcessName = 'FactDeliveryLine';
   ===================================================================================== */
```

## R26-09B\_02\_load\_procs.sql

[Open the file](inputs/R26-09B_02_load_procs.sql) · SQL code, 14 KB

```
/* =====================================================================================
   Release   : R26-09B  Route Delivery and Linen Loss
   Script    : 02 of 03 - load procedures
   Contents  : etl.usp_Load_DimCustomerSite
               etl.usp_Load_DimLinenItem
               etl.usp_Load_FactDeliveryLine
   Author    : Abebe Peterson, Sabine Fork Data Partners
   ===================================================================================== */
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* -------------------------------------------------------------------------------------
   Object    : etl.usp_Load_DimCustomerSite
   Purpose   : Nightly Type 2 load of delivery sites from RouteTrak.
   Author    : Abebe Peterson
   Release   : R26-09B

   Change history
   2026-08-26  AP  Created
   2026-09-01  AP  Type 1 columns now overwritten on all versions, per spec v1.3
   2026-09-03  AP  Blank route numbers turned into NULL
   ------------------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_Load_DimCustomerSite
    @BatchId   int,
    @LoadDate  date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @StepId       int,
            @RowsInserted int = 0,
            @RowsUpdated  int = 0,
            @ErrMsg       nvarchar(2048);

    SET @LoadDate = ISNULL(@LoadDate, CAST(SYSDATETIME() AS date));

    EXEC etl.usp_StepStart @BatchId  = @BatchId,
                           @StepName = N'usp_Load_DimCustomerSite',
                           @StepId   = @StepId OUTPUT;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- 1. Working copy of stage. ZZ sites are RouteTrak training accounts.
        SELECT  SiteId           = RTRIM(s.SITE_ID),
                CustomerNbr      = RTRIM(s.CUST_NO),
                SiteName         = LTRIM(RTRIM(s.SITE_NAME)),
                CityName         = NULLIF(LTRIM(RTRIM(s.CITY)), ''),
                StateCd          = NULLIF(s.STATE, ''),
                PostalCd         = NULLIF(RTRIM(s.ZIP), ''),
                SiteStatusCd     = s.STATUS_CD,
                SegmentCd        = s.SEGMENT_CD,
                HomePlantCd      = s.PLANT_CD,
                RouteNbr         = NULLIF(LTRIM(RTRIM(s.ROUTE_NO)), ''),
                PriceGroupCd     = RTRIM(s.PRICE_GROUP),
                LossAllowancePct = s.LOSS_PCT_ALLOW
        INTO    #Src
        FROM    stg.RT_CUSTOMER_SITE AS s
        WHERE   s.SITE_ID NOT LIKE 'ZZ%';

        -- 2. Type 1 columns: overwrite on every version of the site.
        UPDATE  d
        SET     d.CustomerNbr   = s.CustomerNbr,
                d.SiteName      = s.SiteName,
                d.CityName      = s.CityName,
                d.StateCd       = s.StateCd,
                d.PostalCd      = s.PostalCd,
                d.SiteStatusCd  = s.SiteStatusCd,
                d.UpdateBatchId = @BatchId,
                d.UpdateDtm     = SYSDATETIME()
        FROM    dw.DimCustomerSite AS d
        JOIN    #Src AS s
                ON s.SiteId = d.SiteId
        WHERE   EXISTS (SELECT s.CustomerNbr, s.SiteName, s.CityName, s.StateCd, s.PostalCd, s.SiteStatusCd
                        EXCEPT
                        SELECT d.CustomerNbr, d.SiteName, d.CityName, d.StateCd, d.PostalCd, d.SiteStatusCd);

        SET @RowsUpdated = @@ROWCOUNT;

        -- 3. Sites with a Type 2 change.
        SELECT  s.SiteId
        INTO    #Changed
        FROM    #Src AS s
        JOIN    dw.DimCustomerSite AS d
                ON  d.SiteId    = s.SiteId
                AND d.IsCurrent = 1
        WHERE   d.SegmentCd        <> s.SegmentCd
           OR   d.HomePlantCd      <> s.HomePlantCd
           OR   d.RouteNbr         <> s.RouteNbr
           OR   d.LossAllowancePct <> s.LossAllowancePct;

        -- 4. Close the current version.
        UPDATE  d
        SET     d.RowEndDate    = @LoadDate,
                d.IsCurrent     = 0,
                d.UpdateBatchId = @BatchId,
                d.UpdateDtm     = SYSDATETIME()
        FROM    dw.DimCustomerSite AS d
        JOIN    #Changed AS c
                ON c.SiteId = d.SiteId
        WHERE   d.IsCurrent = 1;

        SET @RowsUpdated = @RowsUpdated + @@ROWCOUNT;

        -- 5. Open the new version.
        INSERT INTO dw.DimCustomerSite
               (SiteId, CustomerNbr, SiteName, CityName, StateCd, PostalCd, SiteStatusCd,
                SegmentCd, HomePlantCd, RouteNbr, PriceGroupCd, LossAllowancePct,
                RowStartDate, RowEndDate, IsCurrent, InsertBatchId)
        SELECT  s.SiteId, s.CustomerNbr, s.SiteName, s.CityName, s.StateCd, s.PostalCd, s.SiteStatusCd,
                s.SegmentCd, s.HomePlantCd, s.RouteNbr, s.PriceGroupCd, s.LossAllowancePct,
                @LoadDate, '9999-12-31', 1, @BatchId
        FROM    #Src AS s
        JOIN    #Changed AS c
                ON c.SiteId = s.SiteId;

        SET @RowsInserted = @@ROWCOUNT;

        -- 6. Sites not seen before. First version starts 1900-01-01 (standard 5.3).
        INSERT INTO dw.DimCustomerSite
               (SiteId, CustomerNbr, SiteName, CityName, StateCd, PostalCd, SiteStatusCd,
                SegmentCd, HomePlantCd, RouteNbr, PriceGroupCd, LossAllowancePct,
                RowStartDate, RowEndDate, IsCurrent, InsertBatchId)
        SELECT  s.SiteId, s.CustomerNbr, s.SiteName, s.CityName, s.StateCd, s.PostalCd, s.SiteStatusCd,
                s.SegmentCd, s.HomePlantCd, s.RouteNbr, s.PriceGroupCd, s.LossAllowancePct,
                '1900-01-01', '9999-12-31', 1, @BatchId
        FROM    #Src AS s
        WHERE   NOT EXISTS (SELECT 1 FROM dw.DimCustomerSite AS d WHERE d.SiteId = s.SiteId);

        SET @RowsInserted = @RowsInserted + @@ROWCOUNT;

        COMMIT TRANSACTION;

        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'S',
                             @RowsInserted = @RowsInserted, @RowsUpdated = @RowsUpdated, @RowsDeleted = 0;
    END TRY
    BEGIN CATCH
        SET @ErrMsg = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'F', @ErrorMessage = @ErrMsg;
        THROW;
    END CATCH;
END;
GO

/* -------------------------------------------------------------------------------------
   Object    : etl.usp_Load_DimLinenItem
   Purpose   : Nightly Type 1 load of the linen item master from RouteTrak.
   Author    : Abebe Peterson
   Release   : R26-09B

   Change history
   2026-08-27  AP  Created
   ------------------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_Load_DimLinenItem
    @BatchId   int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @StepId       int,
            @RowsInserted int = 0,
            @RowsUpdated  int = 0,
            @ErrMsg       nvarchar(2048);

    EXEC etl.usp_StepStart @BatchId  = @BatchId,
                           @StepName = N'usp_Load_DimLinenItem',
                           @StepId   = @StepId OUTPUT;

    BEGIN TRY
        BEGIN TRANSACTION;

        SELECT  ItemNbr            = RTRIM(i.ITEM_NO),
                ItemDesc           = LTRIM(RTRIM(i.ITEM_DESC)),
                CategoryCd         = i.CATEGORY_CD,
                StdWeightLb        = ISNULL(i.STD_WT_LB, 0),
                ReplacementCostAmt = ISNULL(i.REPL_COST, 0),
                RfidFlag           = CASE WHEN i.RFID_FLG = 'Y' THEN 'Y' ELSE 'N' END
        INTO    #Src
        FROM    stg.RT_ITEM AS i;

        UPDATE  d
        SET     d.ItemDesc           = s.ItemDesc,
                d.CategoryCd         = s.CategoryCd,
                d.StdWeightLb        = s.StdWeightLb,
                d.ReplacementCostAmt = s.ReplacementCostAmt,
                d.RfidFlag           = s.RfidFlag,
                d.UpdateBatchId      = @BatchId,
                d.UpdateDtm          = SYSDATETIME()
        FROM    dw.DimLinenItem AS d
        JOIN    #Src AS s
                ON s.ItemNbr = d.ItemNbr
        WHERE   EXISTS (SELECT s.ItemDesc, s.CategoryCd, s.StdWeightLb, s.ReplacementCostAmt, s.RfidFlag
                        EXCEPT
                        SELECT d.ItemDesc, d.CategoryCd, d.StdWeightLb, d.ReplacementCostAmt, d.RfidFlag);

        SET @RowsUpdated = @@ROWCOUNT;

        INSERT INTO dw.DimLinenItem
               (ItemNbr, ItemDesc, CategoryCd, StdWeightLb, ReplacementCostAmt, RfidFlag, InsertBatchId)
        SELECT  s.ItemNbr, s.ItemDesc, s.CategoryCd, s.StdWeightLb, s.ReplacementCostAmt, s.RfidFlag, @BatchId
        FROM    #Src AS s
        WHERE   NOT EXISTS (SELECT 1 FROM dw.DimLinenItem AS d WHERE d.ItemNbr = s.ItemNbr);

        SET @RowsInserted = @@ROWCOUNT;

        COMMIT TRANSACTION;

        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'S',
                             @RowsInserted = @RowsInserted, @RowsUpdated = @RowsUpdated, @RowsDeleted = 0;
    END TRY
    BEGIN CATCH
        SET @ErrMsg = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'F', @ErrorMessage = @ErrMsg;
        THROW;
    END CATCH;
END;
GO

/* -------------------------------------------------------------------------------------
   Object    : etl.usp_Load_FactDeliveryLine
   Purpose   : Nightly incremental load of delivery ticket lines. Tickets touched since
               the last run are deleted from the fact and put back in full.
   Author    : Abebe Peterson
   Release   : R26-09B

   Change history
   2026-08-31  AP  Created
   2026-09-03  AP  Pound-priced lines use standard weight (BR-10)
   2026-09-08  AP  Added LINE_TYPE filter, fuel surcharge lines were coming in
   ------------------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_Load_FactDeliveryLine
    @BatchId   int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @StepId       int,
            @FromDtm      datetime2(3),
            @RowsInserted int = 0,
            @RowsDeleted  int = 0,
            @ErrMsg       nvarchar(2048);

    EXEC etl.usp_StepStart @BatchId  = @BatchId,
                           @StepName = N'usp_Load_FactDeliveryLine',
                           @StepId   = @StepId OUTPUT;

    BEGIN TRY
        SELECT  @FromDtm = w.WatermarkDtm
        FROM    etl.LoadWatermark AS w
        WHERE   w.ProcessName = 'FactDeliveryLine';

        BEGIN TRANSACTION;

        -- 1. Tickets touched since the last run. Delivered and corrected only.
        SELECT  PlantCd      = h.PLANT_CD,
                TicketNbr    = RTRIM(h.TICKET_NO),
                SiteId       = RTRIM(h.SITE_ID),
                DeliveryDate = h.DELIV_DT
        INTO    #Tickets
        FROM    stg.RT_DELIVERY_HDR AS h
        WHERE   h.LAST_UPD_DTM  > @FromDtm
          AND   h.TICKET_STATUS IN ('D', 'C')
          AND   h.SITE_ID NOT LIKE 'ZZ%';

        -- 2. Their lines, with keys and amounts.
        SELECT  DeliveryDateKey = CONVERT(int, CONVERT(char(8), t.DeliveryDate, 112)),
                SiteKey         = ISNULL(cs.SiteKey, -1),
                ItemKey         = li.ItemKey,
                PlantCd         = t.PlantCd,
                TicketNbr       = t.TicketNbr,
                LineNbr         = l.LINE_NO,
                QtyDelivered    = ISNULL(l.QTY_DELIV, 0),
                QtyReturned     = ISNULL(l.QTY_RETN, 0),
                QtyLost         = ISNULL(l.QTY_LOST, 0),
                PriceUomCd      = l.PRICE_UOM,
                UnitPriceAmt    = l.UNIT_PRICE,
                ExtendedAmt     = CASE l.PRICE_UOM
                                      WHEN 'LB' THEN ROUND(ISNULL(l.QTY_DELIV, 0) * li.StdWeightLb * l.UNIT_PRICE, 2)
                                      ELSE           ROUND(ISNULL(l.QTY_DELIV, 0) * l.UNIT_PRICE, 2)
                                  END,
                UnitReplCostAmt = li.ReplacementCostAmt,
                LossValueAmt    = ISNULL(l.QTY_LOST, 0) * li.ReplacementCostAmt
        INTO    #Lines
        FROM    #Tickets AS t
        JOIN    stg.RT_DELIVERY_LINE AS l
                ON  l.TICKET_NO = t.TicketNbr
        JOIN    dw.DimLinenItem AS li
                ON  li.ItemNbr = l.ITEM_NO
        LEFT JOIN dw.DimCustomerSite AS cs
                ON  cs.SiteId    = t.SiteId
                AND cs.IsCurrent = 1
        WHERE   l.LINE_TYPE = 'I';

        -- 3. Take out what we loaded before for these tickets.
        DELETE  f
        FROM    dw.FactDeliveryLine AS f
        JOIN    #Tickets AS t
                ON  t.PlantCd   = f.PlantCd
                AND t.TicketNbr = f.TicketNbr;

        SET @RowsDeleted = @@ROWCOUNT;

        -- 4. Put them back.
        INSERT INTO dw.FactDeliveryLine
               (DeliveryDateKey, SiteKey, ItemKey, PlantCd, TicketNbr, LineNbr,
                QtyDelivered, QtyReturned, QtyLost, PriceUomCd, UnitPriceAmt, ExtendedAmt,
                UnitReplCostAmt, LossValueAmt, InsertBatchId)
        SELECT  n.DeliveryDateKey, n.SiteKey, n.ItemKey, n.PlantCd, n.TicketNbr, n.LineNbr,
                n.QtyDelivered, n.QtyReturned, n.QtyLost, n.PriceUomCd, n.UnitPriceAmt, n.ExtendedAmt,
                n.UnitReplCostAmt, n.LossValueAmt, @BatchId
        FROM    #Lines AS n;

        SET @RowsInserted = @@ROWCOUNT;

        -- 5. Move the watermark up.
        UPDATE  etl.LoadWatermark
        SET     WatermarkDtm = SYSDATETIME()
        WHERE   ProcessName  = 'FactDeliveryLine';

        COMMIT TRANSACTION;

        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'S',
                             @RowsInserted = @RowsInserted, @RowsUpdated = 0, @RowsDeleted = @RowsDeleted;
    END TRY
    BEGIN CATCH
        SET @ErrMsg = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'F', @ErrorMessage = @ErrMsg;
        THROW;
    END CATCH;
END;
GO
```

## R26-09B\_03\_mart\_view.sql

[Open the file](inputs/R26-09B_03_mart_view.sql) · SQL code, 2 KB

```
-- R26-09B script 03 of 03 - mart view for the monthly loss report
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

CREATE OR ALTER VIEW mart.vw_SiteLossMonthly
AS
WITH SiteMonth AS
(
    SELECT  dd.MonthStartDate,
            f.SiteKey,
            QtyDelivered = SUM(f.QtyDelivered),
            QtyLost      = SUM(f.QtyLost),
            LossValueAmt = SUM(f.LossValueAmt)
    FROM    dw.FactDeliveryLine AS f
    JOIN    dw.DimDate AS dd
            ON dd.DateKey = f.DeliveryDateKey
    GROUP BY dd.MonthStartDate, f.SiteKey
),
SiteMonthPct AS
(
    SELECT  sm.MonthStartDate,
            sm.SiteKey,
            sm.QtyDelivered,
            sm.QtyLost,
            sm.LossValueAmt,
            LossPct = sm.QtyLost / NULLIF(sm.QtyDelivered, 0) * 100
    FROM    SiteMonth AS sm
)
SELECT  p.MonthStartDate,
        cs.SiteId,
        cs.SiteName,
        cs.CustomerNbr,
        cs.SegmentCd,
        cs.HomePlantCd,
        cs.RouteNbr,
        p.QtyDelivered,
        p.QtyLost,
        LossPct          = CAST(p.LossPct AS decimal(7,2)),
        LossAllowancePct = ISNULL(cs.LossAllowancePct, 0),
        p.LossValueAmt,
        BillableLossAmt  = CAST(CASE
                                    WHEN p.LossPct > ISNULL(cs.LossAllowancePct, 0)
                                    THEN ROUND(p.LossValueAmt
                                               * (p.LossPct - ISNULL(cs.LossAllowancePct, 0))
                                               / p.LossPct, 2)
                                    ELSE 0
                                END AS decimal(12,2))
FROM    SiteMonthPct AS p
JOIN    dw.DimCustomerSite AS cs
        ON cs.SiteKey = p.SiteKey;
GO
```

## R26-09B\_Design\_Spec\_v1.3.docx

[Open the file](inputs/R26-09B_Design_Spec_v1.3.docx) · Word document, 42 KB

Design specification, release R26-09B  
Prepared for Brays Point Linen & Uniform Service, Houston, by Sabine Fork Data Partners

| **Version** | **Date**   | **By**         | **Change**                                                                                                    |
|-------------|------------|----------------|---------------------------------------------------------------------------------------------------------------|
| 1.0         | 2026-08-10 | Abebe Peterson | First draft after workshops with Route Operations                                                             |
| 1.1         | 2026-08-14 | Abebe Peterson | Price group and loss allowance made Type 2 at Beatriz Garcia's request                                        |
| 1.2         | 2026-08-21 | Layla Spencer  | Approved by Beatriz Garcia (Route Operations) and Kelly Scott (BI)                                            |
| 1.3         | 2026-09-01 | Abebe Peterson | BR-02 Type 1 wording clarified, Appendix A figures refreshed at month end. Approved by Kelly Scott 2026-09-02 |

#### 1. Purpose

Contracts let Brays Point bill a customer for linen lost beyond an agreed percentage of what was delivered. Route Operations works this out today in one spreadsheet per plant, about two weeks after month end. This release puts delivery ticket lines into the warehouse every night and gives Route Operations a view with monthly loss and the billable amount by site. Beatriz Garcia's team will use the view for customer invoices starting with September 2026 deliveries.

#### 2. Source

RouteTrak is the route accounting system at all three plants: Houston (HOU), Beaumont (BMT) and Corpus Christi (CCT). The existing extract copies it to stage every night from 01:15 to about 01:40. The loads in this release start at 02:00. The extract is already in production and is not part of this release.

| **Stage table**      | **Contents**                   | **Key**                      | **Notes**                                                                                             |
|----------------------|--------------------------------|------------------------------|-------------------------------------------------------------------------------------------------------|
| stg.RT_CUSTOMER_SITE | Delivery sites, full copy      | SITE_ID                      | Company-wide numbering. Closed sites stay in the table with STATUS_CD X.                              |
| stg.RT_ITEM          | Linen item master, full copy   | ITEM_NO                      | Company-wide numbering. New items are sometimes delivered a few days before the plant keys them here. |
| stg.RT_DELIVERY_HDR  | Delivery tickets, last 60 days | PLANT_CD, TICKET_NO          | Each plant has its own ticket counter. Numbers are not reused within a plant.                         |
| stg.RT_DELIVERY_LINE | Ticket lines, last 60 days     | PLANT_CD, TICKET_NO, LINE_NO | Any change to a line also updates LAST_UPD_DTM on the header.                                         |

Facts about the source that affect the loads:

- Ticket status is O (open, truck still out), D (delivered), C (corrected) or V (void).

- Plants correct and void tickets for up to 45 days after delivery. Most voids are of tickets that were already at status D on an earlier night.

- Some hospital tickets are keyed from paper and arrive days or weeks after the delivery date.

- The third shift at each plant closes and corrects tickets overnight, until about 05:00.

- A new site is set up by Sales first. The plant gives it a route number later, and Contracts enters the loss allowance once the agreement is signed.

#### 3. Target model

Star schema with one fact table, two new dimensions and the existing dw.DimDate (DateKey as yyyymmdd). Each table also has the four standard audit columns, which are not repeated below.

##### 3.1 dw.DimCustomerSite (Type 2, one row per site per version)

| **Column**       | **Type**     | **Null** | **Source in stg.RT_CUSTOMER_SITE**        | **SCD type** |
|------------------|--------------|----------|-------------------------------------------|--------------|
| SiteKey          | int identity | No       | Surrogate key                             |              |
| SiteId           | varchar(10)  | No       | SITE_ID                                   | Key          |
| CustomerNbr      | varchar(10)  | No       | CUST_NO                                   | 1            |
| SiteName         | varchar(80)  | No       | SITE_NAME                                 | 1            |
| CityName         | varchar(40)  | Yes      | CITY                                      | 1            |
| StateCd          | char(2)      | Yes      | STATE                                     | 1            |
| PostalCd         | varchar(10)  | Yes      | ZIP                                       | 1            |
| SiteStatusCd     | char(1)      | No       | STATUS_CD                                 | 1            |
| SegmentCd        | char(3)      | No       | SEGMENT_CD (HOS, CLN, SNF, HTL, RST, IND) | 2            |
| HomePlantCd      | char(3)      | No       | PLANT_CD                                  | 2            |
| RouteNbr         | varchar(6)   | Yes      | ROUTE_NO, blank becomes NULL              | 2            |
| PriceGroupCd     | varchar(4)   | No       | PRICE_GROUP                               | 2            |
| LossAllowancePct | decimal(5,2) | Yes      | LOSS_PCT_ALLOW                            | 2            |
| RowStartDate     | date         | No       | Set by the load                           |              |
| RowEndDate       | date         | No       | Set by the load                           |              |
| IsCurrent        | bit          | No       | Set by the load                           |              |

##### 3.2 dw.DimLinenItem (Type 1, one row per item)

| **Column**         | **Type**     | **Null** | **Source in stg.RT_ITEM** |
|--------------------|--------------|----------|---------------------------|
| ItemKey            | int identity | No       | Surrogate key             |
| ItemNbr            | varchar(12)  | No       | ITEM_NO                   |
| ItemDesc           | varchar(60)  | No       | ITEM_DESC                 |
| CategoryCd         | char(3)      | No       | CATEGORY_CD               |
| StdWeightLb        | decimal(6,3) | No       | STD_WT_LB, NULL becomes 0 |
| ReplacementCostAmt | decimal(9,2) | No       | REPL_COST, NULL becomes 0 |
| RfidFlag           | char(1)      | No       | RFID_FLG, Y or N          |

##### 3.3 dw.FactDeliveryLine (one row per plant, ticket and line)

| **Column**      | **Type**        | **Null** | **Source or rule**                                      |
|-----------------|-----------------|----------|---------------------------------------------------------|
| DeliveryLineKey | bigint identity | No       | Surrogate key                                           |
| DeliveryDateKey | int             | No       | Header DELIV_DT as yyyymmdd                             |
| SiteKey         | int             | No       | DimCustomerSite, see BR-04 and BR-05                    |
| ItemKey         | int             | No       | DimLinenItem, see BR-06                                 |
| PlantCd         | char(3)         | No       | Header PLANT_CD                                         |
| TicketNbr       | varchar(10)     | No       | Header TICKET_NO                                        |
| LineNbr         | smallint        | No       | Line LINE_NO                                            |
| QtyDelivered    | int             | No       | Line QTY_DELIV, NULL becomes 0                          |
| QtyReturned     | int             | No       | Line QTY_RETN, NULL becomes 0                           |
| QtyLost         | int             | No       | Line QTY_LOST, NULL becomes 0                           |
| PriceUomCd      | char(2)         | No       | Line PRICE_UOM (PC or LB)                               |
| UnitPriceAmt    | decimal(9,4)    | No       | Line UNIT_PRICE                                         |
| ExtendedAmt     | decimal(12,2)   | No       | See BR-10                                               |
| UnitReplCostAmt | decimal(9,2)    | No       | DimLinenItem.ReplacementCostAmt at the time of the load |
| LossValueAmt    | decimal(12,2)   | No       | See BR-11                                               |

#### 4. Business rules

| **Rule** | **Text**                                                                                                                                                                                          |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-01    | All three plants load in one run. A ticket is identified by plant and ticket number together.                                                                                                     |
| BR-02    | Section 3.1 lists the Type 1 and Type 2 columns. Type 1 changes are written to all versions of the site.                                                                                          |
| BR-03    | Sites with an ID starting ZZ are RouteTrak training accounts. Neither the sites nor their tickets are loaded.                                                                                     |
| BR-04    | Each ticket takes the version of the site that was in effect on the delivery date.                                                                                                                |
| BR-05    | A ticket whose site is not in DimCustomerSite is loaded with SiteKey -1.                                                                                                                          |
| BR-06    | A line whose item is not in DimLinenItem is loaded with ItemKey -1. Its replacement cost and loss value are 0, and its extended amount is 0 if it is priced by the pound.                         |
| BR-07    | Only tickets with status D or C are in the fact table.                                                                                                                                            |
| BR-08    | A ticket that is voided or reopened after it was loaded is taken out of the fact table by the next run.                                                                                           |
| BR-09    | Only item lines (LINE_TYPE I) are loaded. Fuel surcharge (F) and note (N) lines are not.                                                                                                          |
| BR-10    | ExtendedAmt is quantity delivered times unit price for PC lines, and quantity delivered times standard weight times unit price for LB lines, rounded to cents per line.                           |
| BR-11    | LossValueAmt is quantity lost times replacement cost. QTY_LOST is negative when missing linen turns up later, and that reduces the loss.                                                          |
| BR-12    | LossPct in the view is total quantity lost divided by total quantity delivered for the month, times 100, shown to two decimals.                                                                   |
| BR-13    | When LossPct is above the allowance, BillableLossAmt = LossValueAmt x (LossPct - LossAllowancePct) / LossPct, using the unrounded percentage and rounding the result to cents. Otherwise it is 0. |
| BR-14    | A NULL loss allowance means no allowance and is treated as 0 in the view.                                                                                                                         |
| BR-15    | The fact load takes tickets whose LAST_UPD_DTM is later than the watermark. The watermark follows section 6.5 of the BPL standards.                                                               |

#### 5. mart.vw_SiteLossMonthly

One row per calendar month and site version. If a site's route, segment or allowance changes during a month, that site has two rows for the month, each with its own allowance. Beatriz Garcia agreed to this on 2026-08-13. Closed versions stay in the view.

Columns: MonthStartDate, SiteId, SiteName, CustomerNbr, SegmentCd, HomePlantCd, RouteNbr, QtyDelivered, QtyLost, LossPct (BR-12), LossAllowancePct (BR-14), LossValueAmt, BillableLossAmt (BR-13).

#### 6. Worked example for BR-12 and BR-13

Site 104231, one month: 4,180 pieces delivered, 130 lost, loss value \$611.00, allowance 2.00%.

- LossPct = 130 / 4,180 x 100 = 3.1100..., shown as 3.11

- BillableLossAmt = 611.00 x (3.1100... - 2.00) / 3.1100... = \$218.08

#### 7. Nightly order

etl.usp_Load_DimLinenItem and etl.usp_Load_DimCustomerSite run first, then etl.usp_Load_FactDeliveryLine. SQL Agent passes the batch number from the existing nightly job.

#### Appendix A. Stage profile, production, 2026-09-01

Taken from production stage after the extract that ran early on 2026-09-01. Tickets and lines cover 2026-07-03 to 2026-08-31.

| **Measure**                            | **HOU** | **BMT** | **CCT** | **Total** |
|----------------------------------------|---------|---------|---------|-----------|
| Sites in RT_CUSTOMER_SITE              | 1,207   | 521     | 590     | 2,318     |
| of which ZZ training accounts          | 3       | 2       | 2       | 7         |
| Ticket headers                         | 12,940  | 5,310   | 7,204   | 25,454    |
| Lowest TICKET_NO                       | 310574  | 207118  | 318602  |           |
| Highest TICKET_NO                      | 323513  | 212427  | 325805  |           |
| Ticket lines, all types                | 90,212  | 37,055  | 49,870  | 177,137   |
| Item lines with ITEM_NO not in RT_ITEM | 9       | 2       | 11      | 22        |

| **Measure**                                                                  | **Count**               |
|------------------------------------------------------------------------------|-------------------------|
| Headers at status D / C / V / O                                              | 24,611 / 512 / 289 / 42 |
| Void headers that were at status D on an earlier night                       | 203                     |
| Headers last updated more than 2 days after the delivery date                | 1,148 (longest 41 days) |
| Headers with LAST_UPD_DTM between 01:15 and 05:00                            | 1,902                   |
| Sites with blank or NULL ROUTE_NO                                            | 61                      |
| Sites with NULL LOSS_PCT_ALLOW                                               | 412                     |
| NULL in SEGMENT_CD, PLANT_CD, PRICE_GROUP, CATEGORY_CD, UNIT_PRICE, DELIV_DT | 0                       |
| Longest SITE_NAME (column is varchar(80))                                    | 71 characters           |

## R26-09B\_Test\_Plan\_and\_Results.xlsx

[Open the file](inputs/R26-09B_Test_Plan_and_Results.xlsx) · Excel workbook, 12 KB

**Sheet: Summary**

| R26-09B Test Plan and Results |   |
|---|---|
| Route Delivery and Linen Loss   Sabine Fork Data Partners |   |
| Tester | Yuki Nelson |
| Developer | Abebe Peterson |
| Environment | BPLDEV01, SQL Server 2022, database DW\_DEV |
| Scripts tested | 01, 02 and 03 as delivered 2026-09-08 |
| Test data | HOU production stage copy of 2026-09-01, limited to August 2026 tickets. The BMT and CCT copies have not been loaded to DEV yet. |
| Test dates | 2026-09-08 to 2026-09-11 |
| Notes | Stage and dw tables were restored to the starting copy after each test that changed data, except the site changes in TC-03 to TC-05, which were left in. TC-12 and TC-13 used the fact load from TC-07. |
| Result | Cases |
| Pass | 13 |
| Fail | 0 |
| Not run | 1 |
| Total | 14 |

**Sheet: Test cases**

| Test cases |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Test | Object | Rule | What is tested | Steps | Expected | Actual | Evidence | Status | Run on | Tester comment |
| TC-01 | DimCustomerSite | BR-03 | First load, row count, training accounts left out | Empty table, run proc, count rows | 1,204 sites plus the unknown member. No ZZ sites. | 1,204 plus 1. No ZZ sites. |   | Pass | 2026-09-08 |   |
| TC-02 | DimLinenItem | Spec 3.2 | First load, row count | Empty table, run proc, count rows | 486 items plus the unknown member | 486 plus 1 |   | Pass | 2026-09-08 |   |
| TC-03 | DimCustomerSite | BR-02 | Type 2 change of segment | Change site 104417 from CLN to HOS in stage, run proc | Old version closed, new version open and current | Two versions, second one current | E-03 | Pass | 2026-09-08 |   |
| TC-04 | DimCustomerSite | BR-02 | Type 2 change of route | Change site 104102 from route 14 to route 22 in stage, run proc | Old version closed, new version open and current | Two versions, second one current | E-03 | Pass | 2026-09-08 |   |
| TC-05 | DimCustomerSite | BR-02 | Type 1 change of name | Change SITE\_NAME of 104417 in stage, run proc | New name on both versions | New name on both versions |   | Pass | 2026-09-08 |   |
| TC-06 | FactDeliveryLine | BR-05 | Ticket for a site that is not in the dimension | Set SITE\_ID to 999990 on 5 stage tickets (23 item lines), run proc | 23 lines with SiteKey -1 | 23 lines with SiteKey -1 |   | Pass | 2026-09-09 |   |
| TC-07 | FactDeliveryLine | BR-01, BR-09 | Reconcile fact to stage | Full load of August, compare item lines and pieces delivered | Fact equals stage: 41,872 lines, 1,913,406 pieces | 41,866 lines, 1,913,358 pieces | E-07 | Pass | 2026-09-09 | 6 lines short, 0.01%. Probably timing. Looks immaterial, please confirm. |
| TC-08 | FactDeliveryLine | BR-10, BR-11 | Extended amount and loss value | Work out 10 lines by hand, both PC and LB | All 10 agree | All 10 agree | E-08 | Pass | 2026-09-09 |   |
| TC-09 | FactDeliveryLine | BPL std 6.6 | Second run of the same batch | Run the fact proc twice with the same batch number | Row count and sums unchanged |   |   | Not run |   | Ran out of time on Friday. Will do during UAT. |
| TC-10 | FactDeliveryLine | BR-07 | Void and open tickets left out | Set 3 stage tickets to V and 2 to O before the first load, run proc | None of the 5 tickets in the fact | None of the 5 tickets in the fact |   | Pass | 2026-09-10 |   |
| TC-11 | FactDeliveryLine | BR-09 | Only item lines loaded | Count F and N lines in stage, check fact | 3,117 lines in stage, none in the fact | None in the fact |   | Pass | 2026-09-10 | Retest after the 09-08 fix |
| TC-12 | vw\_SiteLossMonthly | Spec 5 | One row per month and site version | Count rows in the view and distinct month and site version in the fact | Counts equal | 1,131 and 1,131 | E-12 | Pass | 2026-09-11 |   |
| TC-13 | vw\_SiteLossMonthly | BR-13 | Site under its allowance is not billed | Check site 104388, which lost less than its allowance in August | BillableLossAmt 0.00 | BillableLossAmt 0.00 | E-12 | Pass | 2026-09-11 |   |
| TC-14 | FactDeliveryLine | BR-15 | Corrected ticket is reloaded | Change QTY\_DELIV on one line of a loaded ticket, set status C and a new LAST\_UPD\_DTM, run proc | Ticket is in the fact once with the new quantity | Ticket is in the fact once with the new quantity |   | Pass | 2026-09-11 |   |

**Sheet: Evidence**

| Evidence |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Query output pasted from SSMS |   |   |   |   |   |   |   |   |   |   |   |   |
| E-03  DimCustomerSite after TC-03 and TC-04, sites 104417 and 104102 |   |   |   |   |   |   |   |   |   |   |   |   |
| SiteKey | SiteId | SegmentCd | HomePlantCd | RouteNbr | RowStartDate | RowEndDate | IsCurrent |   |   |   |   |   |
| 88 | 104102 | HTL | HOU | 14 | 1900-01-01 | 2026-09-08 | 0 |   |   |   |   |   |
| 1206 | 104102 | HTL | HOU | 22 | 2026-09-08 | 9999-12-31 | 1 |   |   |   |   |   |
| 371 | 104417 | CLN | HOU | 31 | 1900-01-01 | 2026-09-08 | 0 |   |   |   |   |   |
| 1205 | 104417 | HOS | HOU | 31 | 2026-09-08 | 9999-12-31 | 1 |   |   |   |   |   |
| E-07  Stage item lines against fact lines by item category, August 2026, HOU |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage side: RT\_DELIVERY\_HDR joined to RT\_DELIVERY\_LINE, status D or C, LINE\_TYPE I, left join RT\_ITEM for the category. Fact side: FactDeliveryLine joined to DimLinenItem. |   |   |   |   |   |   |   |   |   |   |   |   |
| CategoryCd | Stage lines | Stage pieces | Fact lines | Fact pieces | Line diff | Piece diff |   |   |   |   |   |   |
| BLK | 3874 | 121650 | 3874 | 121650 | 0 | 0 |   |   |   |   |   |   |
| GWN | 5218 | 236904 | 5218 | 236904 | 0 | 0 |   |   |   |   |   |   |
| MAT | 4096 | 18733 | 4096 | 18733 | 0 | 0 |   |   |   |   |   |   |
| SHT | 9127 | 498211 | 9127 | 498211 | 0 | 0 |   |   |   |   |   |   |
| TBL | 4655 | 264870 | 4655 | 264870 | 0 | 0 |   |   |   |   |   |   |
| TWL | 11302 | 702318 | 11302 | 702318 | 0 | 0 |   |   |   |   |   |   |
| UNI | 3594 | 70672 | 3594 | 70672 | 0 | 0 |   |   |   |   |   |   |
| NULL | 6 | 48 | 0 | 0 | -6 | -48 |   |   |   |   |   |   |
| Total | 41872 | 1913406 | 41866 | 1913358 | -6 | -48 |   |   |   |   |   |   |
| E-08  Ten lines worked out by hand |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Line | Item | Uom | QtyDelivered | Unit price | Std weight | Extended by hand | Extended in fact | QtyLost | Repl. cost | Loss by hand | Loss in fact |
| 318811 | 1 | SHT-6610W | PC | 120 | 0.485 | 1.45 | 58.2 | 58.2 | 4 | 6.85 | 27.4 | 27.4 |
| 318811 | 4 | TWL-2448W | PC | 260 | 0.215 | 0.62 | 55.9 | 55.9 | 9 | 3.1 | 27.9 | 27.9 |
| 319027 | 2 | GWN-ISO-L | PC | 180 | 0.3975 | 0.54 | 71.55 | 71.55 | 0 | 7.25 | 0 | 0 |
| 319140 | 1 | TWL-BAR | LB | 400 | 0.79 | 0.11 | 34.76 | 34.76 | 22 | 0.65 | 14.3 | 14.3 |
| 319140 | 3 | TBL-7272B | PC | 64 | 1.15 | 1.32 | 73.6 | 73.6 | 1 | 9.4 | 9.4 | 9.4 |
| 320066 | 5 | MAT-3X5-G | PC | 6 | 3.25 | 6.75 | 19.5 | 19.5 | 0 | 41 | 0 | 0 |
| 320418 | 2 | SHT-3666F | LB | 310 | 0.825 | 0.95 | 242.96 | 242.96 | -3 | 5.2 | -15.6 | -15.6 |
| 321275 | 1 | BLK-THRM | PC | 45 | 0.92 | 2.1 | 41.4 | 41.4 | 2 | 11.75 | 23.5 | 23.5 |
| 321902 | 6 | UNI-SHRT-M | PC | 22 | 1.05 | 0.7 | 23.1 | 23.1 | 0 | 14.6 | 0 | 0 |
| 322540 | 2 | TWL-2040W | LB | 540 | 0.79 | 0.46 | 196.24 | 196.24 | 15 | 2.35 | 35.25 | 35.25 |
| E-12  First 8 rows of mart.vw\_SiteLossMonthly for MonthStartDate 2026-08-01, ordered by QtyDelivered descending |   |   |   |   |   |   |   |   |   |   |   |   |
| SiteId | SegmentCd | RouteNbr | QtyDelivered | QtyLost | LossPct | LossAllowancePct | LossValueAmt | BillableLossAmt |   |   |   |   |
| 104006 | HOS | 03 | 41280 | 908 | 0 | 2 | 4131.4 | 0 |   |   |   |   |
| 104388 | HOS | 07 | 36915 | 443 | 0 | 2.5 | 1966.92 | 0 |   |   |   |   |
| 104051 | HOS | 03 | 29604 | 1184 | 0 | 2.5 | 5150.4 | 0 |   |   |   |   |
| 104417 | HOS | 31 | 18230 | 401 | 0 | 1.5 | 1900.74 | 0 |   |   |   |   |
| 104102 | HTL | 22 | 15744 | 614 | 0 | 3 | 2112.16 | 0 |   |   |   |   |
| 104275 | HTL | 22 | 13390 | 281 | 0 | 0 | 1003.17 | 0 |   |   |   |   |
| 104231 | HTL | 18 | 9816 | 305 | 0 | 2 | 1433.5 | 0 |   |   |   |   |
| 104519 | SNF | 11 | 8452 | 118 | 0 | 1.75 | 519.2 | 0 |   |   |   |   |
