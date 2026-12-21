# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DB-STD-004\_TSQL\_Standard\_Rev3.1.pdf

[Open the file](inputs/DB-STD-004_TSQL_Standard_Rev3.1.pdf) · PDF, 133 KB

```
--- page 1 of 5 ---
Wornall Land Title Company   |   DB-STD-004 Transact-SQL Development Standard   |   Rev 3.1
Transact-SQL Development Standard
Document
DB-STD-004
Revision
3.1, effective March 2, 2026
Owner
Marvin Novak, Data Services
Approved by
Diane Ruiz, Director of Information Technology
Review record form
QA-FRM-011 (Quality Assurance)
1  Scope
1.1  This standard covers all Transact-SQL deployed to the Landmark closing and escrow database (LMK), 
which runs on SQL Server 2019.
1.2  It applies in full to new objects. When an existing object is modified, the whole object is brought up to 
the standard, not only the changed lines. The one exception is section 3: existing objects, columns and 
parameters keep their names, so that callers do not break. New constraints, indexes and columns added to 
an existing table follow section 3.
1.3  For a table, the object under review is the CREATE or ALTER statement in the script together with its 
indexes and grants.
2  Levels, waivers and results
2.1  A Required rule must be met before release, unless a current waiver covers it. An Advisory rule should be 
met. A deviation from it is recorded, and the developer may leave the fix to a later release.
2.2  A waiver covers one rule in one object until its end date. Waivers are listed in the release manifest. A 
waived deviation still goes on the review record, with the waiver number.
2.3  Each object gets one result:
Result
When
Pass
No deviations, or only waived ones.
Pass with advisories
One or more Advisory deviations, and no unwaived Required deviation.
Fail
At least one unwaived Required deviation.
2.4  A script can be deployed only when every object in it has a result of Pass or Pass with advisories.
3  Naming
Rule
Level
Requirement
3.1
Required
Tables are singular PascalCase nouns in the owning schema (esc, cls, tax, rpt, dbo). No tbl 
prefix and no abbreviations.
3.2
Required
Procedures are named usp_Entity_Action, functions ufn_Entity_Action and views vw_Entity. 
Entity is the main table or business item and Action is the verb. The sp_ prefix is not used 
because SQL Server looks in master first.
Internal use   |   Page 1 of 5

--- page 2 of 5 ---
Wornall Land Title Company   |   DB-STD-004 Transact-SQL Development Standard   |   Rev 3.1
Rule
Level
Requirement
3.3
Required
Every constraint and index is named in the script: PK_Table, FK_Child_Parent, 
DF_Table_Column, CK_Table_Column, UQ_Table_Column, IX_Table_Column. System-
generated names differ between environments and break later change scripts.
4  Script layout and deployment
Rule
Level
Requirement
4.1
Required
Each script opens with the standard header: script, object or objects, ticket, author, date, 
purpose and change history. The change history has a row for every ticket that changed the 
object, including the ticket in the current release.
4.2
Required
Scripts can be run twice with the same result. Procedures, functions and views use CREATE 
OR ALTER. DROP followed by CREATE is not used, because it discards permissions. New 
tables, columns and indexes are wrapped in an existence check.
4.3
Required
Tables, views, procedures and functions are referenced with their schema name. Temporary 
tables are exempt.
4.4
Required
Permissions are granted only to the application roles role_lmk_app, role_lmk_batch and 
role_lmk_report. Nothing is granted to public or to an individual login.
4.5
Advisory
Commented-out code is removed before release. Source control holds the history.
4.6
Advisory
ORDER BY names the columns. Ordinal positions are not used.
5  Data types and tables
Rule
Level
Requirement
5.1
Required
Money amounts are DECIMAL(19,4) and rates are DECIMAL(9,6), in tables, temporary 
tables, parameters and variables. MONEY, SMALLMONEY, FLOAT and REAL are not used for 
either.
5.2
Required
A parameter or variable that is compared with, or stored in, a column has the same data 
type and length as that column. (Money types are recorded under 5.1 and date types under 
5.3, not here.)
5.3
Required
A calendar date is DATE. A date with a time is DATETIME2(0). DATETIME and 
SMALLDATETIME are not used in new columns, parameters or variables.
5.4
Required
Every permanent table has a primary key and the four audit columns CreatedBy 
VARCHAR(50) NOT NULL, CreatedOn DATETIME2(0) NOT NULL, ModifiedBy VARCHAR(50) 
NULL and ModifiedOn DATETIME2(0) NULL.
5.5
Required
A column that holds the key of another table has a foreign key to that table.
5.6
Advisory
Each foreign key column, or column that should be one, has a supporting index.
6  Queries
Rule
Level
Requirement
6.1
Required
SELECT lists its columns and INSERT names its target columns. SELECT * and INSERT without 
a column list are not used. COUNT(*) is allowed.
Internal use   |   Page 2 of 5

--- page 3 of 5 ---
Wornall Land Title Company   |   DB-STD-004 Transact-SQL Development Standard   |   Rev 3.1
Rule
Level
Requirement
6.2
Required
Joins use INNER JOIN or OUTER JOIN with an ON clause. Comma-separated tables joined in 
the WHERE clause are not used.
6.3
Required
NOLOCK and READ UNCOMMITTED are not used in any object that writes to a permanent 
table or decides whether money may move. They are allowed in read-only objects in the rpt 
schema.
6.4
Required
In WHERE and ON clauses a column stands alone on its side of the comparison, so that an 
index can be used. Functions and arithmetic go on the other side.
6.5
Required
A range on a date-and-time column is half open: on or after the start, and before the day 
after the end. BETWEEN, and <= an end date, are not used on these columns. Both are fine 
on DATE columns.
6.6
Required
TOP is always used with an ORDER BY that settles which rows are returned.
6.7
Required
Cursors and row-by-row loops are not used where a set-based statement would do the 
work. One kept under a waiver is LOCAL FAST_FORWARD, and the header gives the reason.
6.8
Required
NULL is tested with IS NULL or IS NOT NULL. NOT IN is not used with a subquery on a 
column that allows NULL. Use NOT EXISTS.
7  Procedures and transactions
Rule
Level
Requirement
7.1
Required
Every procedure starts with SET NOCOUNT ON. A procedure that writes to a permanent 
table also has SET XACT_ABORT ON.
7.2
Required
A procedure that runs more than one writing statement against permanent tables does so 
in one explicit transaction inside TRY/CATCH.
7.3
Required
The CATCH block rolls back any open transaction, calls dbo.usp_ErrorLog_Insert (it takes no 
parameters) and then re-raises with THROW. RAISERROR is not used to re-raise. Where 
there is no CATCH block at all, record it under 7.2 only.
7.4
Required
A new identity value is read with SCOPE_IDENTITY() or an OUTPUT clause. @@IDENTITY and 
MAX() + 1 are not used.
7.5
Required
E-mail, file and web calls are made after COMMIT, never while a transaction is open.
8  Security and private data
Rule
Level
Requirement
8.1
Required
Dynamic SQL runs through sp_executesql with parameters for values. An object or column 
name passed in by the caller is checked against a list of allowed names and wrapped in 
QUOTENAME. Values and names are never joined into the string as received.
8.2
Required
Taxpayer IDs (cls.ClosingParty.TaxpayerId) and bank account numbers 
(esc.BankAccount.AccountNumber) stay in those columns. They are not copied to another 
permanent table, written to a log or error message, or returned to a caller, except as the 
last four digits. The release manifest lists any object approved to return the full value, and 
an approval covers only the use it describes.
8.3
Required
E-mail addresses, mail profiles, server names, file paths, and dollar limits set by company 
policy or by a tax or recording rule are held in dbo.AppSetting and read with 
dbo.ufn_AppSetting_Get. Code values, such as a status code, are not settings.
Internal use   |   Page 3 of 5

--- page 4 of 5 ---
Wornall Land Title Company   |   DB-STD-004 Transact-SQL Development Standard   |   Rev 3.1
9  Standards review
9.1  Quality Assurance reviews every script in a release before the Change Board meets and records the 
review on QA-FRM-011.
9.2  The record has one finding for each rule that an object does not meet. If the same rule is missed in 
several places in an object, they go in one finding with all the line numbers. Line numbers are those of the 
script file as submitted, counted from the first line of the file.
9.3  Where one line breaks two rules, each rule has its own finding. A fault that starts in one object and is 
repeated in another, such as a column added to a table and then filled by a procedure, is recorded against 
both.
9.4  Each finding carries a proposed modification, written as the replacement code the developer can use. A 
description on its own is not enough. Proposed modifications must fit together when they are all applied.
9.5  Under “Changes results” enter Y if the data the object stores or returns, or who can see it, could differ 
after the modification. Otherwise enter N. The regression testers use this column to choose their tests.
9.6  The rule checklist on the form shows that every rule was considered for every object: C (complies), D 
(deviates), W (deviates under a current waiver) or NA (the rule has nothing to act on in this object).
Example of a finding, from release 26.08:
Object
Rule
Line(s)
What the code does
Proposed modification
Changes 
results
cls.usp_Closing_SetS
tatus
7.4
41
Reads the new history key with 
MAX(ClosingHistoryId) + 1, so two 
users saving together can get the 
same key.
SET @ClosingHistoryId = 
SCOPE_IDENTITY();
(directly after the INSERT at line 
36; delete line 41)
Y
Appendix A  Model procedure
CREATE OR ALTER PROCEDURE cls.usp_ClosingNote_Add
    @ClosingId      INT,
    @NoteText       NVARCHAR(1000),
    @CreatedBy      VARCHAR(50),
    @ClosingNoteId  INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        INSERT INTO cls.ClosingNote (ClosingId, NoteText, CreatedBy)
        VALUES (@ClosingId, @NoteText, @CreatedBy);
        SET @ClosingNoteId = SCOPE_IDENTITY();
        UPDATE cls.Closing
        SET ModifiedBy = @CreatedBy,
            ModifiedOn = SYSDATETIME()
        WHERE ClosingId = @ClosingId;
        COMMIT TRANSACTION;
Internal use   |   Page 4 of 5

--- page 5 of 5 ---
Wornall Land Title Company   |   DB-STD-004 Transact-SQL Development Standard   |   Rev 3.1
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        EXEC dbo.usp_ErrorLog_Insert;
        THROW;
    END CATCH;
END;
GO
Appendix B  Reading a setting
dbo.ufn_AppSetting_Get is a scalar function. It takes a setting name and returns NVARCHAR(400), or NULL if 
the setting does not exist. Cast the value to the type you need.
DECLARE @WireCutoff TIME(0) =
    CAST(dbo.ufn_AppSetting_Get('Escrow.WireCutoffTime') AS TIME(0));
Revision history
Rev
Date
By
Change
1.0
April 2016
M. Novak
First issue
2.0
September 2019
M. Novak
CREATE OR ALTER replaces DROP and CREATE. DATETIME2 and 
DATE replace DATETIME.
3.0
January 2024
M. Novak
Section 8 added. Waivers moved to the release manifest.
3.1
March 2026
M. Novak
Rule 7.5 added. Rule 8.3 extended to dollar limits.
Internal use   |   Page 5 of 5
```

## LMK\_26.10\_01\_PositivePay\_Tables.sql

[Open the file](inputs/LMK_26.10_01_PositivePay_Tables.sql) · SQL code, 4 KB

```
/* ------------------------------------------------------------------------
   Script    : LMK_26.10_01_PositivePay_Tables.sql
   Objects   : esc.PositivePayBatch, esc.PositivePayItem, esc.Disbursement
   Ticket    : LMK-4412
   Author    : Keoni Oliver
   Date      : 2026-09-22
   Purpose   : Tables for the nightly positive pay file, and a flag on
               esc.Disbursement so a check is only sent to the bank once.

   Change history
   Date        Ticket     By         Change
   2026-09-22  LMK-4412   KOliver    First version
   2026-10-06  LMK-4412   KOliver    Added status code AK (acknowledged)
   ------------------------------------------------------------------------ */
USE LMK;
GO

/* ---- esc.PositivePayBatch : one row per file sent to the bank ---------- */

IF OBJECT_ID(N'esc.PositivePayBatch', N'U') IS NULL
BEGIN
    CREATE TABLE esc.PositivePayBatch
    (
        PositivePayBatchId  INT IDENTITY(1,1)  NOT NULL
            CONSTRAINT PK_PositivePayBatch PRIMARY KEY CLUSTERED,
        BankAccountId       INT                NOT NULL
            CONSTRAINT FK_PositivePayBatch_BankAccount
            FOREIGN KEY REFERENCES esc.BankAccount (BankAccountId),
        BatchDate           DATETIME           NOT NULL,
        ItemCount           INT                NOT NULL
            CONSTRAINT DF_PositivePayBatch_ItemCount DEFAULT (0),
        TotalAmount         DECIMAL(19,4)      NOT NULL
            CONSTRAINT DF_PositivePayBatch_TotalAmount DEFAULT (0),
        StatusCode          CHAR(2)            NOT NULL
            CONSTRAINT DF_PositivePayBatch_StatusCode DEFAULT ('NW')
            CONSTRAINT CK_PositivePayBatch_StatusCode
            CHECK (StatusCode IN ('NW', 'SN', 'AK')),
        SentOn              DATETIME           NULL,
        CreatedBy           VARCHAR(50)        NOT NULL,
        CreatedOn           DATETIME2(0)       NOT NULL
            CONSTRAINT DF_PositivePayBatch_CreatedOn DEFAULT (SYSDATETIME()),
        ModifiedBy          VARCHAR(50)        NULL,
        ModifiedOn          DATETIME2(0)       NULL
    );
END;
GO

IF NOT EXISTS (SELECT 1
               FROM sys.indexes
               WHERE name = N'IX_PositivePayBatch_BankAccountId'
                 AND object_id = OBJECT_ID(N'esc.PositivePayBatch'))
BEGIN
    CREATE NONCLUSTERED INDEX IX_PositivePayBatch_BankAccountId
        ON esc.PositivePayBatch (BankAccountId);
END;
GO

GRANT SELECT ON esc.PositivePayBatch TO role_lmk_app;
GRANT SELECT ON esc.PositivePayBatch TO role_lmk_batch;
GO

/* ---- esc.PositivePayItem : one row per check in the file --------------- */

CREATE TABLE esc.PositivePayItem
(
    PositivePayItemId   INT IDENTITY(1,1)  NOT NULL PRIMARY KEY,
    PositivePayBatchId  INT                NOT NULL
        CONSTRAINT FK_PositivePayItem_PositivePayBatch
        FOREIGN KEY REFERENCES esc.PositivePayBatch (PositivePayBatchId),
    DisbursementId      INT                NOT NULL,
    AccountNumber       VARCHAR(17)        NOT NULL,
    CheckNumber         VARCHAR(10)        NOT NULL,
    PayeeName           NVARCHAR(120)      NOT NULL,
    Amount              MONEY              NOT NULL,
    IssuedOn            DATETIME2(0)       NOT NULL,
    CreatedBy           VARCHAR(50)        NOT NULL,
    CreatedOn           DATETIME2(0)       NOT NULL
        CONSTRAINT DF_PositivePayItem_CreatedOn DEFAULT (SYSDATETIME())
);
GO

CREATE NONCLUSTERED INDEX idx_ppi_batch
    ON esc.PositivePayItem (PositivePayBatchId);
GO

GRANT SELECT ON esc.PositivePayItem TO public;
GO

/* ---- esc.Disbursement : sent flag -------------------------------------- */

ALTER TABLE esc.Disbursement
    ADD IsPositivePaySent BIT NOT NULL DEFAULT (0);
GO
```

## LMK\_26.10\_02\_PositivePay\_Build.sql

[Open the file](inputs/LMK_26.10_02_PositivePay_Build.sql) · SQL code, 3 KB

```
/* ------------------------------------------------------------------------
   Script    : LMK_26.10_02_PositivePay_Build.sql
   Object    : esc.sp_BuildPositivePay
   Ticket    : LMK-4412
   Author    : Keoni Oliver
   Date      : 2026-09-24
   Purpose   : Builds one positive pay batch for a bank account and issue
               date. Run nightly by the LMK_PositivePay job, once for each
               active escrow account.

   Change history
   Date        Ticket     By         Change
   2026-09-24  LMK-4412   KOliver    First version
   2026-10-07  LMK-4412   KOliver    E-mail to Escrow Accounting added
   ------------------------------------------------------------------------ */
USE LMK;
GO

CREATE OR ALTER PROCEDURE esc.sp_BuildPositivePay
    @BankAccountId  INT,
    @IssueDate      DATETIME,
    @RunBy          VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @BatchId      INT,
            @ItemCount    INT,
            @TotalAmount  FLOAT,
            @MailSubject  NVARCHAR(255),
            @MailBody     NVARCHAR(MAX);

    BEGIN TRANSACTION;

    /* 1. Batch header */
    INSERT INTO esc.PositivePayBatch
        (BankAccountId, BatchDate, StatusCode, CreatedBy)
    VALUES
        (@BankAccountId, @IssueDate, 'NW', @RunBy);

    SET @BatchId = @@IDENTITY;

    /* 2. One item for each issued check not sent before */
    INSERT INTO esc.PositivePayItem
    SELECT @BatchId,
           d.DisbursementId,
           b.AccountNumber,
           d.CheckNumber,
           d.PayeeName,
           d.Amount,
           d.IssuedOn,
           @RunBy,
           SYSDATETIME()
    FROM esc.Disbursement AS d
    INNER JOIN esc.BankAccount AS b
            ON b.BankAccountId = d.BankAccountId
    WHERE d.BankAccountId = @BankAccountId
      AND d.Method = 'CHK'
      AND d.StatusCode = 'IS'
      AND d.IsPositivePaySent = 0
      AND DATEDIFF(DAY, d.IssuedOn, @IssueDate) = 0;

    /* 3. Control totals for the bank's trailer record */
    SELECT @ItemCount   = COUNT(*),
           @TotalAmount = COALESCE(SUM(i.Amount), 0)
    FROM esc.PositivePayItem AS i
    WHERE i.PositivePayBatchId = @BatchId;

    UPDATE esc.PositivePayBatch
    SET ItemCount   = @ItemCount,
        TotalAmount = @TotalAmount,
        ModifiedBy  = @RunBy,
        ModifiedOn  = SYSDATETIME()
    WHERE PositivePayBatchId = @BatchId;

    /* 4. Flag the checks so they are not picked up again */
    UPDATE d
    SET d.IsPositivePaySent = 1,
        d.ModifiedBy        = @RunBy,
        d.ModifiedOn        = SYSDATETIME()
    FROM esc.Disbursement AS d
    INNER JOIN esc.PositivePayItem AS i
            ON i.DisbursementId = d.DisbursementId
    WHERE i.PositivePayBatchId = @BatchId;

    /* 5. Tell Escrow Accounting the batch is ready */
    SET @MailSubject = N'Positive pay batch ' + CAST(@BatchId AS NVARCHAR(12)) + N' ready';
    SET @MailBody    = CAST(@ItemCount AS NVARCHAR(12)) + N' checks, total '
                     + FORMAT(@TotalAmount, N'N2') + N'.';

    EXEC msdb.dbo.sp_send_dbmail
         @profile_name = N'LMK_Alerts',
         @recipients   = N'escrowaccounting@wornalllandtitle.com',
         @subject      = @MailSubject,
         @body         = @MailBody;

    COMMIT TRANSACTION;

    SELECT @BatchId     AS PositivePayBatchId,
           @ItemCount   AS ItemCount,
           @TotalAmount AS TotalAmount;
END;
GO

GRANT EXECUTE ON esc.sp_BuildPositivePay TO role_lmk_batch;
GO
```

## LMK\_26.10\_03\_VoidCheck.sql

[Open the file](inputs/LMK_26.10_03_VoidCheck.sql) · SQL code, 3 KB

```
/* ------------------------------------------------------------------------
   Script    : LMK_26.10_03_VoidCheck.sql
   Object    : esc.VoidCheck
   Ticket    : LMK-2086
   Author    : Marvin Novak
   Date      : 2019-05-14
   Purpose   : Voids an issued escrow check and posts the reversing ledger
               entry. Called from the Disbursements screen.

   Change history
   Date        Ticket     By         Change
   2019-05-14  LMK-2086   MNovak     First version
   2021-11-03  LMK-3157   MNovak     Void reason is now passed in
   2024-02-20  LMK-3846   ARojas     Stop a second reversal on the same check
   ------------------------------------------------------------------------ */
USE LMK;
GO

IF OBJECT_ID(N'esc.VoidCheck', N'P') IS NOT NULL
    DROP PROCEDURE esc.VoidCheck;
GO

CREATE PROCEDURE esc.VoidCheck
    @BankAccountId   INT,
    @CheckNumber     INT,
    @VoidReason      NVARCHAR(200),
    @VoidedBy        VARCHAR(50),
    @SecondApprover  VARCHAR(50) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @DisbursementId  INT,
            @EscrowFileId    INT,
            @Amount          DECIMAL(19,4),
            @ErrorText       NVARCHAR(4000);

    /* Find the check */
    SELECT TOP (1)
           @DisbursementId = d.DisbursementId,
           @EscrowFileId   = d.EscrowFileId,
           @Amount         = d.Amount
    FROM esc.Disbursement AS d WITH (NOLOCK)
    WHERE d.BankAccountId = @BankAccountId
      AND d.CheckNumber = @CheckNumber
      AND d.Method = 'CHK'
      AND d.StatusCode = 'IS';

    IF @DisbursementId IS NULL
    BEGIN
        ;THROW 50010, N'No issued check with that number on this account.', 1;
    END;

    /* Already reversed? */
    IF EXISTS (SELECT 1
               FROM esc.EscrowLedger AS l WITH (NOLOCK)
               WHERE l.DisbursementId = @DisbursementId
                 AND l.EntryType = 'V')
    BEGIN
        ;THROW 50011, N'This check already has a reversing entry.', 1;
    END;

    /* LMK-4427: second approver on large voids */
    IF @Amount > 25000.00
       AND (@SecondApprover IS NULL OR @SecondApprover = @VoidedBy)
    BEGIN
        ;THROW 50012, N'A second approver is needed to void this check.', 1;
    END;

    BEGIN TRY
        BEGIN TRANSACTION;

        UPDATE esc.Disbursement
        SET StatusCode     = 'VD',
            VoidedOn       = SYSDATETIME(),
            VoidedBy       = @VoidedBy,
            VoidApprovedBy = @SecondApprover,
            VoidReason     = @VoidReason,
            ModifiedBy     = @VoidedBy,
            ModifiedOn     = SYSDATETIME()
        WHERE DisbursementId = @DisbursementId;

        -- UPDATE esc.EscrowFile
        -- SET LastActivityOn = SYSDATETIME()
        -- WHERE EscrowFileId = @EscrowFileId;

        INSERT INTO esc.EscrowLedger
            (EscrowFileId, BankAccountId, DisbursementId, EntryType,
             Amount, PostedOn, Memo, CreatedBy)
        VALUES
            (@EscrowFileId, @BankAccountId, @DisbursementId, 'V',
             @Amount, SYSDATETIME(),
             N'Void of check ' + CAST(@CheckNumber AS NVARCHAR(10)), @VoidedBy);

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        SET @ErrorText = ERROR_MESSAGE();
        RAISERROR (@ErrorText, 16, 1);
    END CATCH;
END;
GO

GRANT EXECUTE ON esc.VoidCheck TO role_lmk_app;
GRANT EXECUTE ON esc.VoidCheck TO [WORNALL\svc_escrow];
GO
```

## LMK\_26.10\_04\_Escrow\_Reports.sql

[Open the file](inputs/LMK_26.10_04_Escrow_Reports.sql) · SQL code, 5 KB

```
/* ------------------------------------------------------------------------
   Script    : LMK_26.10_04_Escrow_Reports.sql
   Objects   : rpt.usp_EscrowTrialBalance, rpt.vw_OutstandingCheck
   Ticket    : LMK-4431, LMK-4433
   Author    : Albert Rojas
   Date      : 2022-08-30
   Purpose   : Escrow trial balance by account and file, and the list of
               outstanding checks used for the monthly reconciliation.
   Cursor    : The trial balance steps through one bank account at a time.
               See waiver W-2026-03.

   Change history
   Date        Ticket     By         Change
   2022-08-30  LMK-3402   ARojas     Trial balance, first version
   2023-06-12  LMK-3688   ARojas     Office filter
   2026-09-29  LMK-4431   ARojas     Trial balance: caller chooses sort column
   2026-10-01  LMK-4433   ARojas     Outstanding check view, first version
   ------------------------------------------------------------------------ */
USE LMK;
GO

CREATE OR ALTER PROCEDURE rpt.usp_EscrowTrialBalance
    @PeriodStart  DATE,
    @PeriodEnd    DATE,
    @OfficeCode   CHAR(3)       = NULL,
    @SortBy       NVARCHAR(128) = N'FileNumber'
AS
BEGIN
    DECLARE @BankAccountId  INT,
            @AccountLast4   CHAR(4),
            @Sql            NVARCHAR(MAX);

    CREATE TABLE #Balance
    (
        BankAccountId    INT          NOT NULL,
        AccountLast4     CHAR(4)      NOT NULL,
        EscrowFileId     INT          NOT NULL,
        FileNumber       VARCHAR(20)  NOT NULL,
        OfficeCode       CHAR(3)      NOT NULL,
        OpeningBalance   MONEY        NOT NULL,
        PeriodReceipts   MONEY        NOT NULL,
        PeriodDisbursed  MONEY        NOT NULL,
        ClosingBalance   MONEY        NULL
    );

    DECLARE AccountCursor CURSOR LOCAL FAST_FORWARD FOR
        SELECT b.BankAccountId, RIGHT(b.AccountNumber, 4)
        FROM esc.BankAccount AS b
        WHERE b.IsActive = 1
        ORDER BY b.BankAccountId;

    OPEN AccountCursor;
    FETCH NEXT FROM AccountCursor INTO @BankAccountId, @AccountLast4;

    WHILE @@FETCH_STATUS = 0
    BEGIN
        /* Ledger amounts are signed: receipts and voids +, disbursements - */
        INSERT INTO #Balance
            (BankAccountId, AccountLast4, EscrowFileId, FileNumber, OfficeCode,
             OpeningBalance, PeriodReceipts, PeriodDisbursed)
        SELECT @BankAccountId,
               @AccountLast4,
               f.EscrowFileId,
               f.FileNumber,
               f.OfficeCode,
               SUM(CASE WHEN l.PostedOn < @PeriodStart
                        THEN l.Amount ELSE 0 END),
               SUM(CASE WHEN l.PostedOn BETWEEN @PeriodStart AND @PeriodEnd
                         AND l.EntryType = 'R'
                        THEN l.Amount ELSE 0 END),
               SUM(CASE WHEN l.PostedOn BETWEEN @PeriodStart AND @PeriodEnd
                         AND l.EntryType IN ('D', 'V')
                        THEN l.Amount ELSE 0 END)
        FROM esc.EscrowFile AS f WITH (NOLOCK),
             esc.EscrowLedger AS l WITH (NOLOCK)
        WHERE l.EscrowFileId = f.EscrowFileId
          AND l.BankAccountId = @BankAccountId
          AND l.PostedOn <= @PeriodEnd
          AND ISNULL(f.ClosedOn, '99991231') >= @PeriodStart
        GROUP BY f.EscrowFileId, f.FileNumber, f.OfficeCode;

        FETCH NEXT FROM AccountCursor INTO @BankAccountId, @AccountLast4;
    END;

    CLOSE AccountCursor;
    DEALLOCATE AccountCursor;

    UPDATE #Balance
    SET ClosingBalance = OpeningBalance + PeriodReceipts + PeriodDisbursed;

    SET @Sql = N'SELECT * FROM #Balance WHERE 1 = 1';

    IF @OfficeCode IS NOT NULL
        SET @Sql = @Sql + N' AND OfficeCode = ''' + @OfficeCode + N'''';

    SET @Sql = @Sql + N' ORDER BY 1, ' + @SortBy;

    EXEC (@Sql);
END;
GO

GRANT EXECUTE ON rpt.usp_EscrowTrialBalance TO role_lmk_report;
GO

CREATE OR ALTER VIEW rpt.vw_OutstandingCheck
AS
SELECT d.DisbursementId,
       f.FileNumber,
       f.OfficeCode,
       RIGHT(b.AccountNumber, 4)                    AS AccountLast4,
       d.CheckNumber,
       d.PayeeName,
       d.Amount,
       d.IssuedOn,
       DATEDIFF(DAY, d.IssuedOn, SYSDATETIME())     AS DaysOutstanding
FROM esc.Disbursement AS d WITH (NOLOCK)
INNER JOIN esc.EscrowFile AS f WITH (NOLOCK)
        ON f.EscrowFileId = d.EscrowFileId
INNER JOIN esc.BankAccount AS b
        ON b.BankAccountId = d.BankAccountId
WHERE d.Method = 'CHK'
  AND d.StatusCode = 'IS';
--AND d.IssuedOn < DATEADD(DAY, -90, SYSDATETIME());
GO

GRANT SELECT ON rpt.vw_OutstandingCheck TO role_lmk_report;
GO
```

## LMK\_26.10\_05\_Closing\_Tax.sql

[Open the file](inputs/LMK_26.10_05_Closing_Tax.sql) · SQL code, 4 KB

```
/* ------------------------------------------------------------------------
   Script    : LMK_26.10_05_Closing_Tax.sql
   Objects   : cls.ufn_RecordingFee_Get, tax.usp_Form1099S_Extract
   Ticket    : LMK-4419, LMK-4424
   Author    : Danielle Montgomery
   Date      : 2026-09-17
   Purpose   : Recording fee for a document by county and page count, and
               the yearly extract of sellers for Form 1099-S.

   Change history
   Date        Ticket     By          Change
   2023-01-19  LMK-3560   DMontgomery Recording fee, first version
   2026-09-17  LMK-4419   DMontgomery Recording fee: schedule rows now have an
                                      end date, so use the row in force
   2026-10-02  LMK-4424   DMontgomery 1099-S extract, first version
   ------------------------------------------------------------------------ */
USE LMK;
GO

CREATE OR ALTER FUNCTION cls.ufn_RecordingFee_Get
(
    @CountyFips     CHAR(5),
    @DocumentType   VARCHAR(10),
    @PageCount      INT,
    @RecordingDate  DATE
)
RETURNS TABLE
AS
RETURN
(
    SELECT TOP (1)
           s.RecordingFeeScheduleId,
           CAST(s.FirstPageFee
                + CASE WHEN @PageCount > 1
                       THEN (@PageCount - 1) * s.AdditionalPageFee
                       ELSE 0 END AS DECIMAL(19,4)) AS RecordingFee
    FROM cls.RecordingFeeSchedule AS s
    WHERE s.CountyFips = @CountyFips
      AND s.DocumentType = @DocumentType
      AND s.EffectiveFrom <= @RecordingDate
      AND (s.EffectiveTo IS NULL OR s.EffectiveTo >= @RecordingDate)
    ORDER BY s.EffectiveFrom DESC, s.RecordingFeeScheduleId DESC
);
GO

GRANT SELECT ON cls.ufn_RecordingFee_Get TO role_lmk_app;
GO

CREATE OR ALTER PROCEDURE tax.usp_Form1099S_Extract
    @TaxYear  SMALLINT,
    @RunBy    VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        /* Sellers on closings not yet reported for the year */
        SELECT c.ClosingId,
               c.ClosingDate,
               p.ClosingPartyId,
               p.TaxpayerId,
               p.FullName,
               p.MailingAddress,
               p.AllocatedProceeds
        INTO #Extract
        FROM cls.Closing AS c
        INNER JOIN ClosingParty AS p
                ON p.ClosingId = c.ClosingId
        WHERE YEAR(c.ClosingDate) = @TaxYear
          AND p.PartyRole = 'SE'
          AND p.AllocatedProceeds >= 600.00
          AND c.ClosingId NOT IN (SELECT g.ClosingId
                                  FROM tax.Form1099SLog AS g
                                  WHERE g.TaxYear = @TaxYear);

        BEGIN TRANSACTION;

        /* Exceptions for Accounting to chase */
        INSERT INTO dbo.ProcessLog
            (ProcessName, LoggedOn, MessageText, CreatedBy)
        SELECT 'Form1099S',
               SYSDATETIME(),
               N'No mailing address for ' + e.FullName
                   + N', TIN ' + COALESCE(e.TaxpayerId, 'not on file'),
               @RunBy
        FROM #Extract AS e
        WHERE e.MailingAddress IS NULL;

        INSERT INTO tax.Form1099SLog
            (TaxYear, ClosingId, ExtractedOn, CreatedBy)
        SELECT DISTINCT @TaxYear, e.ClosingId, SYSDATETIME(), @RunBy
        FROM #Extract AS e;

        COMMIT TRANSACTION;

        SELECT e.ClosingId,
               e.ClosingDate,
               e.TaxpayerId,
               e.FullName,
               e.MailingAddress,
               e.AllocatedProceeds
        FROM #Extract AS e
        ORDER BY e.ClosingDate, e.ClosingId, e.ClosingPartyId;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        EXEC dbo.usp_ErrorLog_Insert;
        THROW;
    END CATCH;
END;
GO

GRANT EXECUTE ON tax.usp_Form1099S_Extract TO role_lmk_batch;
GO
```

## LMK\_26.10\_Release\_Manifest.xlsx

[Open the file](inputs/LMK_26.10_Release_Manifest.xlsx) · Excel workbook, 12 KB

**Sheet: Objects**

| Landmark release 26.10: manifest |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prepared by Marvin Novak, Data Services, 2026-10-12. Change Board 2026-10-15. Deployment Saturday 2026-10-24. |   |   |   |   |   |   |   |   |
| Seq | Script | Object | Type | New or modified | Ticket | Developer | What it is for | Private data approval (rule 8.2) |
| 1 | LMK\_26.10\_01\_PositivePay\_Tables.sql | esc.PositivePayBatch | Table | New | LMK-4412 | Keoni Oliver | One row for each positive pay file sent to the bank |   |
| 2 | LMK\_26.10\_01\_PositivePay\_Tables.sql | esc.PositivePayItem | Table | New | LMK-4412 | Keoni Oliver | One row for each check in a file. The bank file writer in the batch job joins to esc.BankAccount for the account number. |   |
| 3 | LMK\_26.10\_01\_PositivePay\_Tables.sql | esc.Disbursement | Table | Modified | LMK-4412 | Keoni Oliver | Adds a sent flag |   |
| 4 | LMK\_26.10\_02\_PositivePay\_Build.sql | esc.sp\_BuildPositivePay | Procedure | New | LMK-4412 | Keoni Oliver | Builds the nightly batch. Called only by the LMK\_PositivePay job, which is not yet scheduled in production. |   |
| 5 | LMK\_26.10\_03\_VoidCheck.sql | esc.VoidCheck | Procedure | Modified | LMK-4427 | Albert Rojas | Second approver on voids over the policy limit. Called from the Disbursements screen. |   |
| 6 | LMK\_26.10\_04\_Escrow\_Reports.sql | rpt.usp\_EscrowTrialBalance | Procedure | Modified | LMK-4431 | Albert Rojas | Lets the report choose its sort column: FileNumber, OfficeCode, ClosingBalance or AccountLast4 |   |
| 7 | LMK\_26.10\_04\_Escrow\_Reports.sql | rpt.vw\_OutstandingCheck | View | New | LMK-4433 | Albert Rojas | Outstanding checks for the monthly reconciliation |   |
| 8 | LMK\_26.10\_05\_Closing\_Tax.sql | cls.ufn\_RecordingFee\_Get | Function | Modified | LMK-4419 | Danielle Montgomery | Uses the fee schedule row in force on the recording date |   |
| 9 | LMK\_26.10\_05\_Closing\_Tax.sql | tax.usp\_Form1099S\_Extract | Procedure | New | LMK-4424 | Danielle Montgomery | Yearly seller extract for Form 1099-S | Approved by Diane Ruiz 2026-09-10: may return the full TaxpayerId in its result set, for the IRS e-file. |

**Sheet: Waivers**

| Waivers to DB-STD-004 on file |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| As of 2026-10-12 |   |   |   |   |   |   |
| Waiver | Object | Rule | Reason | Approved by | Approved | Ends |
| W-2025-11 | dbo.usp\_Archive\_Nightly | 6.7 | Deletes in batches to keep the log small | Diane Ruiz | 2025-11-18 | 2027-05-31 |
| W-2026-01 | cls.usp\_ClosingPacket\_Build | 8.3 | Print server path; print service being replaced | Diane Ruiz | 2026-02-09 | 2026-12-31 |
| W-2026-03 | rpt.usp\_EscrowTrialBalance | 6.7 | Account loop kept until the bank statement match is rewritten (LMK-4390) | Diane Ruiz | 2026-04-21 | 2027-01-31 |
| W-2026-04 | esc.usp\_WireQueue\_Release | 7.5 | Bank gateway needs the call inside the transaction | Diane Ruiz | 2026-06-16 | 2026-12-31 |

**Sheet: Columns**

| Existing columns used by this release |   |   |   |   |   |
|---|---|---|---|---|---|
| From the LMK production schema, 2026-10-12. New tables are in script 01. The audit columns (CreatedBy, CreatedOn, ModifiedBy, ModifiedOn) are on every table below and are left out. |   |   |   |   |   |
| Table | Column | Data type | Nulls | Key | Notes |
| esc.EscrowFile | EscrowFileId | INT IDENTITY | No | PK |   |
| esc.EscrowFile | FileNumber | VARCHAR(20) | No | UQ | Such as KC26-004187 |
| esc.EscrowFile | OfficeCode | CHAR(3) | No | FK |   |
| esc.EscrowFile | OpenedOn | DATETIME2(0) | No |   |   |
| esc.EscrowFile | ClosedOn | DATETIME2(0) | Yes |   | NULL while the file is open |
| esc.EscrowFile | LastActivityOn | DATETIME2(0) | Yes |   | Kept by trigger since 2022 |
| esc.BankAccount | BankAccountId | INT IDENTITY | No | PK |   |
| esc.BankAccount | AccountNumber | VARCHAR(17) | No | UQ | Private data, rule 8.2 |
| esc.BankAccount | AccountName | NVARCHAR(80) | No |   |   |
| esc.BankAccount | IsActive | BIT | No |   |   |
| esc.Disbursement | DisbursementId | INT IDENTITY | No | PK |   |
| esc.Disbursement | EscrowFileId | INT | No | FK |   |
| esc.Disbursement | BankAccountId | INT | No | FK |   |
| esc.Disbursement | CheckNumber | VARCHAR(10) | Yes |   | Digits only, no leading zeros. NULL for wires and ACH. Can repeat in an account after a reissue. |
| esc.Disbursement | PayeeName | NVARCHAR(120) | No |   |   |
| esc.Disbursement | Amount | DECIMAL(19,4) | No |   | Always positive |
| esc.Disbursement | Method | CHAR(3) | No |   | CHK, WIR, ACH |
| esc.Disbursement | StatusCode | CHAR(2) | No |   | IS issued, CL cleared, VD void |
| esc.Disbursement | IssuedOn | DATETIME2(0) | No |   | Date and time printed |
| esc.Disbursement | VoidedOn | DATETIME2(0) | Yes |   |   |
| esc.Disbursement | VoidedBy | VARCHAR(50) | Yes |   |   |
| esc.Disbursement | VoidApprovedBy | VARCHAR(50) | Yes |   |   |
| esc.Disbursement | VoidReason | NVARCHAR(200) | Yes |   |   |
| esc.EscrowLedger | EscrowLedgerId | BIGINT IDENTITY | No | PK |   |
| esc.EscrowLedger | EscrowFileId | INT | No | FK |   |
| esc.EscrowLedger | BankAccountId | INT | No | FK |   |
| esc.EscrowLedger | DisbursementId | INT | Yes | FK |   |
| esc.EscrowLedger | EntryType | CHAR(1) | No |   | R receipt, D disbursement, V void |
| esc.EscrowLedger | Amount | DECIMAL(19,4) | No |   | Signed |
| esc.EscrowLedger | PostedOn | DATETIME2(0) | No |   | Date and time posted |
| esc.EscrowLedger | Memo | NVARCHAR(200) | Yes |   |   |
| cls.Closing | ClosingId | INT IDENTITY | No | PK |   |
| cls.Closing | EscrowFileId | INT | No | FK |   |
| cls.Closing | ClosingDate | DATE | No |   |   |
| cls.ClosingParty | ClosingPartyId | INT IDENTITY | No | PK |   |
| cls.ClosingParty | ClosingId | INT | No | FK |   |
| cls.ClosingParty | PartyRole | CHAR(2) | No |   | SE seller, BU buyer, LE lender |
| cls.ClosingParty | FullName | NVARCHAR(120) | No |   |   |
| cls.ClosingParty | TaxpayerId | CHAR(9) | Yes |   | Private data, rule 8.2 |
| cls.ClosingParty | MailingAddress | NVARCHAR(250) | Yes |   |   |
| cls.ClosingParty | AllocatedProceeds | DECIMAL(19,4) | Yes |   | Seller's share of gross proceeds |
| cls.RecordingFeeSchedule | RecordingFeeScheduleId | INT IDENTITY | No | PK |   |
| cls.RecordingFeeSchedule | CountyFips | CHAR(5) | No |   |   |
| cls.RecordingFeeSchedule | DocumentType | VARCHAR(10) | No |   |   |
| cls.RecordingFeeSchedule | EffectiveFrom | DATE | No |   |   |
| cls.RecordingFeeSchedule | EffectiveTo | DATE | Yes |   | NULL for the current row |
| cls.RecordingFeeSchedule | FirstPageFee | DECIMAL(19,4) | No |   |   |
| cls.RecordingFeeSchedule | AdditionalPageFee | DECIMAL(19,4) | No |   |   |
| tax.Form1099SLog | Form1099SLogId | INT IDENTITY | No | PK |   |
| tax.Form1099SLog | TaxYear | SMALLINT | No |   |   |
| tax.Form1099SLog | ClosingId | INT | Yes | FK | NULL for forms Accounting keys by hand |
| tax.Form1099SLog | ExtractedOn | DATETIME2(0) | No |   |   |
| dbo.ProcessLog | ProcessLogId | BIGINT IDENTITY | No | PK |   |
| dbo.ProcessLog | ProcessName | VARCHAR(60) | No |   |   |
| dbo.ProcessLog | LoggedOn | DATETIME2(0) | No |   |   |
| dbo.ProcessLog | MessageText | NVARCHAR(1000) | No |   | All staff with the admin screen can read it |

**Sheet: App settings**

| dbo.AppSetting: rows in production |   |   |
|---|---|---|
| As of 2026-10-12. The same setting names exist in test. |   |   |
| SettingName | SettingValue | Used for |
| Escrow.VoidSecondApproverLimit | 25000.00 | Void above this amount needs a second approver |
| Escrow.WireCutoffTime | 15:30 | Same-day wire cutoff |
| Mail.EscrowAccounting | escrowaccounting@wornalllandtitle.com | Escrow Accounting group mailbox |
| Mail.ItSupport | itsupport@wornalllandtitle.com | IT support mailbox |
| Mail.ProfileName | LMK\_Alerts | Database Mail profile |
| Recording.DefaultCountyFips | 29095 | Jackson County, MO |
| Tax.Form1099SMinimumProceeds | 600.00 | Smallest proceeds reported on Form 1099-S |

## QA-FRM-011\_Standards\_Review\_Record.xlsx

[Open the file](inputs/QA-FRM-011_Standards_Review_Record.xlsx) · Excel workbook, 12 KB

**Sheet: Review record**

| QA-FRM-011  SQL Standards Review Record |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Wornall Land Title Company, Quality Assurance. Form revision 5. Standard: DB-STD-004. |   |   |   |   |   |   |   |
| Release |   |   |   |   |   |   |   |
| Standard revision used |   |   |   |   |   |   |   |
| Submitted by |   |   |   |   |   |   |   |
| Reviewed by |   |   |   |   |   |   |   |
| Date reviewed |   |   |   |   |   |   |   |
| Object results |   |   |   |   |   |   |   |
| Script | Object | New or modified | Developer | Required findings (not waived) | Waived findings | Advisory findings | Result |
| Script results |   |   |   |   |   |   |   |
| Script | Can be deployed as submitted (rule 2.4) | Comment |   |   |   |   |   |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row for each rule an object does not meet (DB-STD-004, section 9). Add rows as needed. |   |   |   |   |   |   |   |   |   |   |
| No. | Script | Object | Rule | Level | Line(s) | What the code does | Proposed modification (replacement code) | Changes results (Y/N) | Waiver | Developer |

**Sheet: Rule checklist**

| Rule checklist |   |   |
|---|---|---|
| C complies   D deviates   W deviates under a current waiver   NA nothing for the rule to act on. Put one object in each column. |   |   |
| Rule | Short title | Level |
| 3.1 | Table names | Required |
| 3.2 | Procedure, function and view names | Required |
| 3.3 | Constraints and indexes named | Required |
| 4.1 | Script header and change history | Required |
| 4.2 | Can be run twice | Required |
| 4.3 | Schema names | Required |
| 4.4 | Grants to application roles only | Required |
| 4.5 | No commented-out code | Advisory |
| 4.6 | ORDER BY names columns | Advisory |
| 5.1 | Money and rate types | Required |
| 5.2 | Parameter types match columns | Required |
| 5.3 | Date types | Required |
| 5.4 | Primary key and audit columns | Required |
| 5.5 | Foreign keys | Required |
| 5.6 | Index on foreign keys | Advisory |
| 6.1 | Column lists | Required |
| 6.2 | Join syntax | Required |
| 6.3 | NOLOCK | Required |
| 6.4 | Columns stand alone in filters | Required |
| 6.5 | Half-open date ranges | Required |
| 6.6 | TOP with ORDER BY | Required |
| 6.7 | Cursors | Required |
| 6.8 | NULL handling | Required |
| 7.1 | SET options | Required |
| 7.2 | Transaction in TRY/CATCH | Required |
| 7.3 | CATCH block | Required |
| 7.4 | Identity values | Required |
| 7.5 | Outside calls after COMMIT | Required |
| 8.1 | Dynamic SQL | Required |
| 8.2 | Private data | Required |
| 8.3 | Settings not hard-coded | Required |
