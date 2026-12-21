/* ============================================================================
   DMR220   POST DEMURRAGE TO ACCOUNTS RECEIVABLE                 Version 4.2.0
   Norris Cut Marine Terminals, Inc.   Information Systems - Revenue Systems

   Job     DMR2_NIGHTLY, step 030
   Input   DMGTRN, DMGCTL and DMGEXC files for the processing date (from DMR210)
           dbo.ARCustomer
   Output  dbo.ARInvoice, dbo.ARInvoiceLine, dbo.DmgException
   Spec    FS-DMG-042

   Restart: rerun from the top. The stage tables are cleared on entry.

   Modification log
   06/14/21  ZB  4.0.0  Replaces COBOL DMR220
   08/19/24  ZB  4.1.0  Exceptions held in a table for DMR230
   04/29/26  ZB  4.2.0  Tier, tariff revision and charge dates on invoice lines;
                        reefer revenue to 4320
   ============================================================================ */
USE BILLING;
GO
CREATE OR ALTER PROCEDURE dbo.usp_DMR220_PostDemurrage
    @ProcDate date,
    @DataDir  nvarchar(200) = N'\\ncfile01\batch\dmr'
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @Stamp char(8) = CONVERT(char(8), @ProcDate, 112),
            @Sql   nvarchar(max),
            @StgLines int, @StgAmount decimal(13,2),
            @CtlLines int, @CtlAmount decimal(13,2),
            @Invoices int, @Lines int;

    /* ---- 1. Load the stage tables --------------------------------------- */
    TRUNCATE TABLE dbo.stg_DmgTrn;
    TRUNCATE TABLE dbo.stg_DmgExc;
    TRUNCATE TABLE dbo.stg_DmgCtl;

    SET @Sql = N'
        BULK INSERT dbo.stg_DmgTrn FROM ''' + @DataDir + N'\DMGTRN_' + @Stamp + N'.csv''
            WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK);
        BULK INSERT dbo.stg_DmgExc FROM ''' + @DataDir + N'\DMGEXC_' + @Stamp + N'.csv''
            WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK);
        BULK INSERT dbo.stg_DmgCtl FROM ''' + @DataDir + N'\DMGCTL_' + @Stamp + N'.csv''
            WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK);';
    EXEC sys.sp_executesql @Sql;

    /* ---- 2. Balance the stage tables to the control record -------------- */
    SELECT @StgLines = COUNT(*), @StgAmount = COALESCE(SUM(Amount), 0)
    FROM   dbo.stg_DmgTrn;

    SELECT @CtlLines = LinesWritten, @CtlAmount = AmountTotal
    FROM   dbo.stg_DmgCtl
    WHERE  ProcDate = @ProcDate;

    IF @CtlLines IS NULL
        THROW 52001, 'DMR220: no control record for the processing date.', 1;

    IF @StgLines <> @CtlLines OR @StgAmount <> @CtlAmount
        THROW 52002, 'DMR220: stage tables do not balance to the control record.', 1;

    /* ---- 3. Post -------------------------------------------------------- */
    BEGIN TRY
        BEGIN TRANSACTION;

        DECLARE @New TABLE (InvoiceNo int PRIMARY KEY, VisitKey varchar(12));

        INSERT INTO dbo.ARInvoice
               (InvoiceNo, CustomerId, InvoiceDate, DueDate, SourceCode,
                VisitKey, UnitNbr, BLNbr, DischargeDate, FreeDays,
                FreeStart, FreeEnd, GateOutDate, InvoiceAmount)
        OUTPUT inserted.InvoiceNo, inserted.VisitKey INTO @New
        SELECT NEXT VALUE FOR dbo.seq_InvoiceNo,
               t.CustomerId, t.InvoiceDate, t.DueDate, 'DMG',
               t.VisitKey, t.UnitNbr, t.BLNbr, t.DischDate, t.FreeDays,
               t.FreeStart, t.FreeEnd, t.GateOutDate, t.Amount
        FROM  (SELECT c.CustomerId,
                      CAST(SYSDATETIME() AS date) AS InvoiceDate,
                      DATEADD(day, c.TermsDays, CAST(SYSDATETIME() AS date)) AS DueDate,
                      s.VisitKey, s.UnitNbr, s.BLNbr, s.DischDate, s.FreeDays,
                      s.FreeStart, s.FreeEnd, s.GateOutDate,
                      SUM(s.Amount) AS Amount
               FROM   dbo.stg_DmgTrn s
               JOIN   dbo.ARCustomer c
                      ON  c.CustomerCode = s.BillParty
                      AND c.ActiveFlag   = 'Y'
               GROUP  BY c.CustomerId, c.TermsDays, s.VisitKey, s.UnitNbr, s.BLNbr,
                         s.DischDate, s.FreeDays, s.FreeStart, s.FreeEnd,
                         s.GateOutDate) t;
        SET @Invoices = @@ROWCOUNT;

        INSERT INTO dbo.ARInvoiceLine
               (InvoiceNo, LineNbr, EquipGroup, TariffRev, TierNo,
                FirstDate, LastDate, Qty, UnitRate, LineAmount, GLAccount)
        SELECT n.InvoiceNo,
               ROW_NUMBER() OVER (PARTITION BY n.InvoiceNo ORDER BY s.Tier),
               s.EquipGroup, s.TariffRev, s.Tier,
               s.FirstDate, s.LastDate, s.Days, s.Rate, s.Amount, s.GLAcct
        FROM   dbo.stg_DmgTrn s
        JOIN   @New n ON n.VisitKey = s.VisitKey;
        SET @Lines = @@ROWCOUNT;

        /* Exceptions from DMR210, for the DMR230 report */
        DELETE FROM dbo.DmgException WHERE ProcDate = @ProcDate;

        INSERT INTO dbo.DmgException
               (ProcDate, VisitKey, UnitNbr, BillParty, ReasonCode, Detail)
        SELECT ProcDate, VisitKey, UnitNbr, BillParty, ReasonCode, Detail
        FROM   dbo.stg_DmgExc;

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;

    PRINT CONCAT('DMR220 ', @Stamp, ': ', @Invoices, ' invoices, ', @Lines, ' lines posted.');
END;
GO
