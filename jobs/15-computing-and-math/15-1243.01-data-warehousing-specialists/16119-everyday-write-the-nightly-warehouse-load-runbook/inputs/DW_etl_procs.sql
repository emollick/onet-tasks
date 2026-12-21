/*  CRF_DW  -  load procedures (nightly load and evening rack price load)
    Scripted from CRF-SQL02 on 2026-06-18, N. Castillo
    Schemas: etl = control   stg = staging   dw = dimensions and facts   mart = what Power BI reads

    Control tables
      etl.Batch    BatchID int identity, BatchDate date, FullReload bit, Status varchar(12),
                   StartedAt datetime2(0), EndedAt datetime2(0)
                   Status is RUNNING, COMPLETE or ABANDONED
      etl.StepLog  BatchID int, ProcName sysname, RowsLoaded int, LoggedAt datetime2(0)
*/
USE CRF_DW;
GO

/* ======================================================================
   etl - batch control
   ====================================================================== */
CREATE OR ALTER PROCEDURE etl.usp_OpenBatch
    @BatchDate  date = NULL,      -- business day being loaded; default is yesterday
    @FullReload bit  = NULL       -- default: 1 when run on a Sunday, otherwise 0
AS
BEGIN
    SET NOCOUNT ON;
    SET @BatchDate  = ISNULL(@BatchDate, DATEADD(DAY, -1, CAST(GETDATE() AS date)));
    SET @FullReload = ISNULL(@FullReload,
                             CASE WHEN DATENAME(WEEKDAY, GETDATE()) = 'Sunday' THEN 1 ELSE 0 END);

    DECLARE @msg nvarchar(200), @open int;

    SELECT @open = MAX(BatchID) FROM etl.Batch WHERE Status = 'RUNNING';
    IF @open IS NOT NULL
    BEGIN
        SET @msg = CONCAT('Batch ', @open, ' is still open. Finish it or abandon it first.');
        THROW 50010, @msg, 1;
    END;

    IF EXISTS (SELECT 1 FROM etl.Batch WHERE BatchDate = @BatchDate AND Status = 'COMPLETE')
    BEGIN
        SET @msg = CONCAT('Batch date ', CONVERT(char(10), @BatchDate, 120), ' is already complete.');
        THROW 50011, @msg, 1;
    END;

    INSERT etl.Batch (BatchDate, FullReload, Status, StartedAt)
    VALUES (@BatchDate, @FullReload, 'RUNNING', SYSDATETIME());

    PRINT CONCAT('Batch ', SCOPE_IDENTITY(), ' opened for ', CONVERT(char(10), @BatchDate, 120),
                 ', full reload = ', @FullReload);
END;
GO

CREATE OR ALTER PROCEDURE etl.usp_CheckInboundFiles
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @BatchDate date = (SELECT BatchDate FROM etl.Batch
                               WHERE BatchID = (SELECT MAX(BatchID) FROM etl.Batch));
    DECLARE @d char(8) = CONVERT(char(8), @BatchDate, 112), @found int, @msg nvarchar(300);
    DECLARE @bol  nvarchar(260) = CONCAT('\\CRF-FS01\edi\bol\in\BOL_',   @d, '.csv'),
            @tank nvarchar(260) = CONCAT('\\CRF-FS01\edi\tank\in\TANK_', @d, '.csv');

    -- tank file: say so, but do not hold the load for it
    EXEC master.dbo.xp_fileexist @tank, @found OUTPUT;
    IF @found = 0 PRINT CONCAT('WARNING tank file not here yet: ', @tank);

    EXEC master.dbo.xp_fileexist @bol, @found OUTPUT;
    IF @found = 0
    BEGIN
        SET @msg = CONCAT('File not found: ', @bol);
        THROW 50020, @msg, 1;
    END;
END;
GO

CREATE OR ALTER PROCEDURE etl.usp_CloseBatch
    @Status varchar(12) = 'COMPLETE'      -- or ABANDONED
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch WHERE Status = 'RUNNING');

    IF @BatchID IS NULL
        THROW 50012, 'There is no open batch to close.', 1;
    IF @Status NOT IN ('COMPLETE', 'ABANDONED')
        THROW 50014, 'Status must be COMPLETE or ABANDONED.', 1;

    IF @Status = 'COMPLETE'
       AND NOT EXISTS (SELECT 1 FROM etl.StepLog
                       WHERE BatchID = @BatchID AND ProcName = 'mart.usp_RefreshMarts')
        THROW 50013, 'Marts have not been refreshed for this batch.', 1;

    BEGIN TRAN;
        IF @Status = 'ABANDONED'
        BEGIN
            DELETE dw.FactLift         WHERE BatchID = @BatchID;
            DELETE dw.FactTankSnapshot WHERE BatchID = @BatchID;
        END;
        UPDATE etl.Batch SET Status = @Status, EndedAt = SYSDATETIME() WHERE BatchID = @BatchID;
    COMMIT;

    PRINT CONCAT('Batch ', @BatchID, ' closed as ', @Status);
END;
GO

-- One row: how last night went
CREATE OR ALTER VIEW etl.vLastNight
AS
SELECT b.BatchID, b.BatchDate, b.FullReload, b.Status, b.StartedAt, b.EndedAt,
       (SELECT COUNT(*) FROM dw.FactLift         f WHERE f.BatchID = b.BatchID) AS LiftRows,
       (SELECT COUNT(*) FROM dw.FactDelivery     f WHERE f.BatchID = b.BatchID) AS DeliveryRows,
       (SELECT COUNT(*) FROM dw.FactTankSnapshot f WHERE f.BatchID = b.BatchID) AS TankRows,
       (SELECT MAX(EffectiveDate) FROM dw.FactRackPrice)                        AS LatestRackPrice
FROM   etl.Batch b
WHERE  b.BatchID = (SELECT MAX(BatchID) FROM etl.Batch);
GO

/* ======================================================================
   stg - staging
   ====================================================================== */
-- FuelTrac over the linked server. Weeknights: rows changed since the last COMPLETE batch began.
-- Full reload: everything invoiced in the last 24 months.
CREATE OR ALTER PROCEDURE stg.usp_StageFuelTrac
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch);
    DECLARE @Full bit = (SELECT FullReload FROM etl.Batch WHERE BatchID = @BatchID);
    DECLARE @Since datetime2(0) = (SELECT MAX(StartedAt) FROM etl.Batch WHERE Status = 'COMPLETE');
    DECLARE @From date = DATEADD(MONTH, -24, CAST(GETDATE() AS date)), @rows int;

    TRUNCATE TABLE stg.Customer;
    TRUNCATE TABLE stg.Product;
    TRUNCATE TABLE stg.Terminal;
    TRUNCATE TABLE stg.OpenOrder;
    TRUNCATE TABLE stg.InvoiceLine;

    INSERT stg.Customer (CustNo, CustName, ClassCode, RouteCode, TermsCode, SalesRep, Active)
    SELECT CustNo, CustName, ClassCode, RouteCode, TermsCode, SalesRep, Active
    FROM   FUELTRAC.FuelTrac.dbo.Customer;

    INSERT stg.Product (ProdCode, ProdDesc, ProdGroup)
    SELECT ProdCode, ProdDesc, ProdGroup FROM FUELTRAC.FuelTrac.dbo.Product;

    INSERT stg.Terminal (TermCode, TermName, TCN, City)
    SELECT TermCode, TermName, TCN, City FROM FUELTRAC.FuelTrac.dbo.Terminal;

    INSERT stg.OpenOrder (OrderNo, CustNo, TankNo, ProdCode, OrderGal, PromiseDate)
    SELECT OrderNo, CustNo, TankNo, ProdCode, OrderGal, PromiseDate
    FROM   FUELTRAC.FuelTrac.dbo.OrderHdr WHERE Status = 'O';

    INSERT stg.InvoiceLine (InvNo, LineNum, InvDate, CustNo, TankNo, ProdCode, TermCode, BolNo,
                            GrossGal, NetGal, UnitPrice, FreightAmt, ModifiedAt)
    SELECT InvNo, LineNum, InvDate, CustNo, TankNo, ProdCode, TermCode, BolNo,
           GrossGal, NetGal, UnitPrice, FreightAmt, ModifiedAt
    FROM   FUELTRAC.FuelTrac.dbo.InvoiceLine
    WHERE  (@Full = 1 AND InvDate >= @From)
       OR  (@Full = 0 AND ModifiedAt >= @Since);
    SET @rows = @@ROWCOUNT;

    INSERT etl.StepLog VALUES (@BatchID, 'stg.usp_StageFuelTrac', @rows, SYSDATETIME());
END;
GO

-- TermLink bill of lading file. All-text landing table first, then typed.
CREATE OR ALTER PROCEDURE stg.usp_StageBol
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int, @found int,
            @sql nvarchar(1000), @msg nvarchar(300), @cmd varchar(600);
    DECLARE @d char(8) = (SELECT CONVERT(char(8), BatchDate, 112) FROM etl.Batch WHERE BatchID = @BatchID);
    DECLARE @file nvarchar(260) = CONCAT('\\CRF-FS01\edi\bol\in\BOL_', @d, '.csv');

    EXEC master.dbo.xp_fileexist @file, @found OUTPUT;
    IF @found = 0
    BEGIN
        SET @msg = CONCAT('File not found: ', @file);
        THROW 50020, @msg, 1;
    END;

    TRUNCATE TABLE stg.BolRaw;
    TRUNCATE TABLE stg.Bol;

    SET @sql = CONCAT('BULK INSERT stg.BolRaw FROM ''', @file,
                      ''' WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK)');
    EXEC sys.sp_executesql @sql;

    INSERT stg.Bol (BolNo, TransType, TCN, ProdCode, LiftedAt, CarrierScac, TruckNo, GrossGal, NetGal, TempF, ApiGravity)
    SELECT BolNo, TransType, TCN, ProdCode, CAST(LiftedAt AS datetime2(0)), CarrierScac, TruckNo,
           CAST(GrossGal AS int), CAST(NetGal AS int),
           CAST(TempF AS decimal(5,1)), CAST(ApiGravity AS decimal(5,1))
    FROM   stg.BolRaw;
    SET @rows = @@ROWCOUNT;

    SET @cmd = CONCAT('move /Y "', @file, '" "\\CRF-FS01\edi\bol\archive\"');
    EXEC master.dbo.xp_cmdshell @cmd, no_output;

    INSERT etl.StepLog VALUES (@BatchID, 'stg.usp_StageBol', @rows, SYSDATETIME());
END;
GO

-- TankPoint overnight readings from the customer tank monitors.
CREATE OR ALTER PROCEDURE stg.usp_StageTank
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int, @found int,
            @sql nvarchar(1000), @msg nvarchar(300), @cmd varchar(600);
    DECLARE @d char(8) = (SELECT CONVERT(char(8), BatchDate, 112) FROM etl.Batch WHERE BatchID = @BatchID);
    DECLARE @file nvarchar(260) = CONCAT('\\CRF-FS01\edi\tank\in\TANK_', @d, '.csv');

    TRUNCATE TABLE stg.Tank;

    EXEC master.dbo.xp_fileexist @file, @found OUTPUT;
    IF @found = 0
    BEGIN
        SET @msg = CONCAT('File not found: ', @file);
        THROW 50020, @msg, 1;
    END;

    SET @sql = CONCAT('BULK INSERT stg.Tank FROM ''', @file,
                      ''' WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK)');
    EXEC sys.sp_executesql @sql;
    SET @rows = (SELECT COUNT(*) FROM stg.Tank);

    SET @cmd = CONCAT('move /Y "', @file, '" "\\CRF-FS01\edi\tank\archive\"');
    EXEC master.dbo.xp_cmdshell @cmd, no_output;

    INSERT etl.StepLog VALUES (@BatchID, 'stg.usp_StageTank', @rows, SYSDATETIME());
END;
GO

-- Posted rack prices, effective 6:00 pm. File is named for the day it takes effect.
CREATE OR ALTER PROCEDURE stg.usp_StageRack
    @EffectiveDate date = NULL            -- default today
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    SET @EffectiveDate = ISNULL(@EffectiveDate, CAST(GETDATE() AS date));
    DECLARE @found int, @sql nvarchar(1000), @msg nvarchar(300);
    DECLARE @file nvarchar(260) = CONCAT('\\CRF-FS01\edi\rack\in\RACK_',
                                         CONVERT(char(8), @EffectiveDate, 112), '.csv');

    EXEC master.dbo.xp_fileexist @file, @found OUTPUT;
    IF @found = 0
    BEGIN
        SET @msg = CONCAT('File not found: ', @file);
        THROW 50020, @msg, 1;
    END;

    TRUNCATE TABLE stg.Rack;
    SET @sql = CONCAT('BULK INSERT stg.Rack FROM ''', @file,
                      ''' WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK)');
    EXEC sys.sp_executesql @sql;
END;
GO

/* ======================================================================
   dw - dimensions and facts
   ====================================================================== */
CREATE OR ALTER PROCEDURE dw.usp_LoadDimensions
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int;
    DECLARE @BatchDate date = (SELECT BatchDate FROM etl.Batch WHERE BatchID = @BatchID);

    BEGIN TRAN;

    -- Customer keeps history (type 2). UX_DimCustomer_Current allows one current row per CustNo.
    UPDATE d
    SET    d.IsCurrent = 0, d.ValidTo = @BatchDate
    FROM   dw.DimCustomer d
    JOIN   stg.Customer s ON s.CustNo = d.CustNo
    WHERE  d.IsCurrent = 1
      AND  EXISTS (SELECT s.CustName, s.ClassCode, s.RouteCode, s.TermsCode, s.SalesRep, s.Active
                   EXCEPT
                   SELECT d.CustName, d.ClassCode, d.RouteCode, d.TermsCode, d.SalesRep, d.Active);

    INSERT dw.DimCustomer (CustNo, CustName, ClassCode, RouteCode, TermsCode, SalesRep, Active,
                           ValidFrom, ValidTo, IsCurrent)
    SELECT s.CustNo, s.CustName, s.ClassCode, s.RouteCode, s.TermsCode, s.SalesRep, s.Active,
           @BatchDate, '9999-12-31', 1
    FROM   stg.Customer s
    WHERE  NOT EXISTS (SELECT 1 FROM dw.DimCustomer d WHERE d.CustNo = s.CustNo AND d.IsCurrent = 1);
    SET @rows = @@ROWCOUNT;

    -- Product and terminal are overwritten (type 1)
    MERGE dw.DimProduct AS d USING stg.Product AS s ON d.ProdCode = s.ProdCode
    WHEN MATCHED THEN UPDATE SET ProdDesc = s.ProdDesc, ProdGroup = s.ProdGroup
    WHEN NOT MATCHED THEN INSERT (ProdCode, ProdDesc, ProdGroup) VALUES (s.ProdCode, s.ProdDesc, s.ProdGroup);

    MERGE dw.DimTerminal AS d USING stg.Terminal AS s ON d.TermCode = s.TermCode
    WHEN MATCHED THEN UPDATE SET TermName = s.TermName, TCN = s.TCN, City = s.City
    WHEN NOT MATCHED THEN INSERT (TermCode, TermName, TCN, City) VALUES (s.TermCode, s.TermName, s.TCN, s.City);

    -- New tanks come in from the TankPoint file
    INSERT dw.DimTank (TankNo, CustNo, ProdCode, CapacityGal)
    SELECT s.TankNo, s.CustNo, s.ProdCode, s.CapacityGal
    FROM   stg.Tank s WHERE NOT EXISTS (SELECT 1 FROM dw.DimTank d WHERE d.TankNo = s.TankNo);

    COMMIT;

    INSERT etl.StepLog VALUES (@BatchID, 'dw.usp_LoadDimensions', @rows, SYSDATETIME());
END;
GO

-- Terminal lifts, one row per BOL and product. TransType C corrects a BOL sent on an earlier day.
CREATE OR ALTER PROCEDURE dw.usp_LoadFactLift
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int;

    BEGIN TRAN;

    DELETE dw.FactLift WHERE BatchID = @BatchID;

    UPDATE f SET f.Superseded = 1
    FROM   dw.FactLift f
    JOIN   stg.Bol s ON s.BolNo = f.BolNo AND s.ProdCode = f.ProdCode
    WHERE  s.TransType = 'C';

    INSERT dw.FactLift (BatchID, BolNo, ProdCode, TerminalKey, ProductKey, LiftDateKey, CarrierScac,
                        GrossGal, NetGal, Superseded)
    SELECT @BatchID, s.BolNo, s.ProdCode, t.TerminalKey, p.ProductKey,
           CONVERT(int, CONVERT(char(8), s.LiftedAt, 112)), s.CarrierScac, s.GrossGal, s.NetGal, 0
    FROM   stg.Bol s
    LEFT JOIN dw.DimTerminal t ON t.TCN = s.TCN
    LEFT JOIN dw.DimProduct  p ON p.ProdCode = s.ProdCode;
    SET @rows = @@ROWCOUNT;

    COMMIT;

    INSERT etl.StepLog VALUES (@BatchID, 'dw.usp_LoadFactLift', @rows, SYSDATETIME());
END;
GO

-- Deliveries, one row per FuelTrac invoice line.
CREATE OR ALTER PROCEDURE dw.usp_LoadFactDelivery
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int;
    DECLARE @Full bit = (SELECT FullReload FROM etl.Batch WHERE BatchID = @BatchID);
    DECLARE @FromKey int = CONVERT(int, CONVERT(char(8), DATEADD(MONTH, -24, GETDATE()), 112));

    MERGE dw.FactDelivery WITH (HOLDLOCK) AS f
    USING (SELECT s.*, c.CustomerKey, p.ProductKey, t.TerminalKey,
                  CONVERT(int, CONVERT(char(8), s.InvDate, 112)) AS InvDateKey
           FROM   stg.InvoiceLine s
           JOIN   dw.DimCustomer c ON c.CustNo = s.CustNo AND c.IsCurrent = 1
           JOIN   dw.DimProduct  p ON p.ProdCode = s.ProdCode
           LEFT JOIN dw.DimTerminal t ON t.TermCode = s.TermCode) AS s
       ON f.InvNo = s.InvNo AND f.LineNum = s.LineNum
    WHEN MATCHED AND f.ModifiedAt <> s.ModifiedAt THEN
        UPDATE SET InvDateKey = s.InvDateKey, CustomerKey = s.CustomerKey, ProductKey = s.ProductKey,
                   TerminalKey = s.TerminalKey, TankNo = s.TankNo, BolNo = s.BolNo,
                   GrossGal = s.GrossGal, NetGal = s.NetGal, UnitPrice = s.UnitPrice,
                   FreightAmt = s.FreightAmt, ModifiedAt = s.ModifiedAt, Voided = 0, BatchID = @BatchID
    WHEN NOT MATCHED BY TARGET THEN
        INSERT (InvNo, LineNum, InvDateKey, CustomerKey, ProductKey, TerminalKey, TankNo, BolNo,
                GrossGal, NetGal, UnitPrice, FreightAmt, ModifiedAt, Voided, BatchID)
        VALUES (s.InvNo, s.LineNum, s.InvDateKey, s.CustomerKey, s.ProductKey, s.TerminalKey, s.TankNo, s.BolNo,
                s.GrossGal, s.NetGal, s.UnitPrice, s.FreightAmt, s.ModifiedAt, 0, @BatchID)
    -- full reload only: we hold it, FuelTrac no longer does, so it was deleted over there
    WHEN NOT MATCHED BY SOURCE AND @Full = 1 AND f.InvDateKey >= @FromKey AND f.Voided = 0 THEN
        UPDATE SET Voided = 1, BatchID = @BatchID;
    SET @rows = @@ROWCOUNT;

    INSERT etl.StepLog VALUES (@BatchID, 'dw.usp_LoadFactDelivery', @rows, SYSDATETIME());
END;
GO

-- One reading per tank per night, as of the batch date.
CREATE OR ALTER PROCEDURE dw.usp_LoadFactTankSnapshot
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int;
    DECLARE @DateKey int = (SELECT CONVERT(int, CONVERT(char(8), BatchDate, 112))
                            FROM etl.Batch WHERE BatchID = @BatchID);

    INSERT dw.FactTankSnapshot (BatchID, SnapshotDateKey, TankKey, ReadingGal, UllageGal, WaterIn, ReadAt)
    SELECT @BatchID, @DateKey, d.TankKey, s.ReadingGal, d.CapacityGal - s.ReadingGal, s.WaterIn, s.ReadAt
    FROM   stg.Tank s
    JOIN   dw.DimTank d ON d.TankNo = s.TankNo;
    SET @rows = @@ROWCOUNT;

    INSERT etl.StepLog VALUES (@BatchID, 'dw.usp_LoadFactTankSnapshot', @rows, SYSDATETIME());
END;
GO

CREATE OR ALTER PROCEDURE dw.usp_LoadFactRackPrice
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRAN;
        DELETE f FROM dw.FactRackPrice f
        WHERE  EXISTS (SELECT 1 FROM stg.Rack s WHERE s.EffectiveDate = f.EffectiveDate);

        INSERT dw.FactRackPrice (EffectiveDate, TerminalKey, ProductKey, SupplierCode, PricePerGal)
        SELECT s.EffectiveDate, t.TerminalKey, p.ProductKey, s.SupplierCode, s.PricePerGal
        FROM   stg.Rack s
        JOIN   dw.DimTerminal t ON t.TCN = s.TCN
        JOIN   dw.DimProduct  p ON p.ProdCode = s.ProdCode;
    COMMIT;
END;
GO

/* ======================================================================
   mart - read by Power BI
   ====================================================================== */
CREATE OR ALTER PROCEDURE mart.usp_RefreshMarts
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @BatchID int = (SELECT MAX(BatchID) FROM etl.Batch), @rows int;
    DECLARE @From date = DATEADD(DAY, -45, CAST(GETDATE() AS date));
    DECLARE @FromKey int = CONVERT(int, CONVERT(char(8), @From, 112)),
            @UseKey  int = CONVERT(int, CONVERT(char(8), DATEADD(DAY, -30, GETDATE()), 112));

    BEGIN TRAN;

    -- Dispatch Board: each tank's newest reading, 30-day usage and open order
    TRUNCATE TABLE mart.DispatchBoard;
    INSERT mart.DispatchBoard (TankNo, CustNo, CustName, RouteCode, ProdCode, TankReadingDateKey,
                               ReadingGal, UllageGal, AvgDailyGal, OpenOrderGal, PromiseDate)
    SELECT k.TankNo, k.CustNo, c.CustName, c.RouteCode, k.ProdCode, t.SnapshotDateKey,
           t.ReadingGal, t.UllageGal, u.Gal30 / 30.0, o.OrderGal, o.PromiseDate
    FROM   dw.DimTank k
    JOIN   dw.DimCustomer c ON c.CustNo = k.CustNo AND c.IsCurrent = 1
    LEFT JOIN dw.FactTankSnapshot t
           ON t.TankKey = k.TankKey
          AND t.SnapshotDateKey = (SELECT MAX(x.SnapshotDateKey) FROM dw.FactTankSnapshot x
                                   WHERE x.TankKey = k.TankKey)
    OUTER APPLY (SELECT SUM(f.NetGal) AS Gal30 FROM dw.FactDelivery f
                 WHERE f.TankNo = k.TankNo AND f.Voided = 0 AND f.InvDateKey >= @UseKey) u
    OUTER APPLY (SELECT SUM(s.OrderGal) AS OrderGal, MIN(s.PromiseDate) AS PromiseDate
                 FROM stg.OpenOrder s WHERE s.TankNo = k.TankNo) o;

    -- Daily Margin: last 45 days. Cost is the newest rack price on or before the lift date.
    DELETE mart.MarginDaily WHERE DateKey >= @FromKey;
    INSERT mart.MarginDaily (DateKey, CustomerKey, ProductKey, TerminalKey, NetGal, SalesAmt, RackCostAmt)
    SELECT d.InvDateKey, d.CustomerKey, d.ProductKey, d.TerminalKey,
           SUM(d.NetGal), SUM(d.NetGal * d.UnitPrice), SUM(ISNULL(l.NetGal, d.NetGal) * r.PricePerGal)
    FROM   dw.FactDelivery d
    LEFT JOIN dw.FactLift l ON l.BolNo = d.BolNo AND l.ProductKey = d.ProductKey AND l.Superseded = 0
    OUTER APPLY (SELECT TOP (1) p.PricePerGal FROM dw.FactRackPrice p
                 WHERE p.TerminalKey = d.TerminalKey AND p.ProductKey = d.ProductKey
                   AND p.EffectiveDate <= CONVERT(date, CONVERT(char(8), ISNULL(l.LiftDateKey, d.InvDateKey)), 112)
                 ORDER BY p.EffectiveDate DESC, p.PricePerGal) r
    WHERE  d.InvDateKey >= @FromKey AND d.Voided = 0
    GROUP BY d.InvDateKey, d.CustomerKey, d.ProductKey, d.TerminalKey;
    SET @rows = @@ROWCOUNT;

    COMMIT;

    INSERT etl.StepLog VALUES (@BatchID, 'mart.usp_RefreshMarts', @rows, SYSDATETIME());
END;
GO
