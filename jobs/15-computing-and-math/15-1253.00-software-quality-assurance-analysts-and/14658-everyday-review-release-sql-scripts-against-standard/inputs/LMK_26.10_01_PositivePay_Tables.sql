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
