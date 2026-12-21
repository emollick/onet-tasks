# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DW\_agent\_jobs.sql

[Open the file](inputs/DW_agent_jobs.sql) · SQL code, 11 KB

```
USE [msdb]
GO

/****** Object:  Operator [DW Alerts]    Script Date: 6/18/2026 4:12:37 PM ******/
EXEC msdb.dbo.sp_add_operator @name=N'DW Alerts',
        @enabled=1,
        @email_address=N'dw-alerts@comiteriverfuels.com'
GO

/****** Object:  Job [DW_Nightly_Load]    Script Date: 6/18/2026 4:12:37 PM ******/
BEGIN TRANSACTION
DECLARE @ReturnCode INT
SELECT @ReturnCode = 0

DECLARE @jobId BINARY(16)
EXEC @ReturnCode = msdb.dbo.sp_add_job @job_name=N'DW_Nightly_Load',
        @enabled=1,
        @notify_level_eventlog=2,
        @notify_level_email=2,
        @delete_level=0,
        @description=N'Nightly warehouse load: FuelTrac, TermLink BOLs, TankPoint readings. Feeds Dispatch Board and Daily Margin.',
        @category_name=N'Data Warehouse',
        @owner_login_name=N'CRF\svc_dwetl',
        @notify_email_operator_name=N'DW Alerts', @job_id = @jobId OUTPUT
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Open batch] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Open batch',
        @step_id=1,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC etl.usp_OpenBatch;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Wait for inbound files] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Wait for inbound files',
        @step_id=2,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=6,
        @retry_interval=10,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC etl.usp_CheckInboundFiles;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Stage FuelTrac] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Stage FuelTrac',
        @step_id=3,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=2,
        @retry_interval=5,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC stg.usp_StageFuelTrac;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Stage BOL file] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Stage BOL file',
        @step_id=4,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC stg.usp_StageBol;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Stage tank readings] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Stage tank readings',
        @step_id=5,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=3,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC stg.usp_StageTank;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Load dimensions] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Load dimensions',
        @step_id=6,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC dw.usp_LoadDimensions;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Load FactLift] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Load FactLift',
        @step_id=7,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC dw.usp_LoadFactLift;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Load FactDelivery] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Load FactDelivery',
        @step_id=8,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC dw.usp_LoadFactDelivery;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Load FactTankSnapshot] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Load FactTankSnapshot',
        @step_id=9,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=3,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC dw.usp_LoadFactTankSnapshot;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Refresh marts] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Refresh marts',
        @step_id=10,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=1,
        @retry_interval=2,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC mart.usp_RefreshMarts;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Close batch] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Close batch',
        @step_id=11,
        @cmdexec_success_code=0,
        @on_success_action=1,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC etl.usp_CloseBatch @Status = ''COMPLETE'';',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_update_job @job_id = @jobId, @start_step_id = 1
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Nightly 0115',
        @enabled=1,
        @freq_type=4,
        @freq_interval=1,
        @freq_subday_type=1,
        @freq_subday_interval=0,
        @freq_relative_interval=0,
        @freq_recurrence_factor=0,
        @active_start_date=20230911,
        @active_end_date=99991231,
        @active_start_time=11500,
        @active_end_time=235959
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
COMMIT TRANSACTION
GOTO EndSave
QuitWithRollback:
    IF (@@TRANCOUNT > 0) ROLLBACK TRANSACTION
EndSave:
GO

/****** Object:  Job [DW_RackPrice_Load]    Script Date: 6/18/2026 4:12:37 PM ******/
BEGIN TRANSACTION
DECLARE @ReturnCode INT
SELECT @ReturnCode = 0

DECLARE @jobId BINARY(16)
EXEC @ReturnCode = msdb.dbo.sp_add_job @job_name=N'DW_RackPrice_Load',
        @enabled=1,
        @notify_level_eventlog=2,
        @notify_level_email=2,
        @delete_level=0,
        @description=N'Posted rack prices, effective 6 pm. Feeds Daily Margin.',
        @category_name=N'Data Warehouse',
        @owner_login_name=N'CRF\svc_dwetl',
        @notify_email_operator_name=N'DW Alerts', @job_id = @jobId OUTPUT
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Stage rack file] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Stage rack file',
        @step_id=1,
        @cmdexec_success_code=0,
        @on_success_action=3,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=3,
        @retry_interval=10,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC stg.usp_StageRack;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
/****** Object:  Step [Load FactRackPrice] ******/
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Load FactRackPrice',
        @step_id=2,
        @cmdexec_success_code=0,
        @on_success_action=1,
        @on_success_step_id=0,
        @on_fail_action=2,
        @on_fail_step_id=0,
        @retry_attempts=0,
        @retry_interval=0,
        @os_run_priority=0, @subsystem=N'TSQL',
        @command=N'EXEC dw.usp_LoadFactRackPrice;',
        @database_name=N'CRF_DW',
        @flags=4
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_update_job @job_id = @jobId, @start_step_id = 1
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Mon-Sat 1820',
        @enabled=1,
        @freq_type=8,
        @freq_interval=126,
        @freq_subday_type=1,
        @freq_subday_interval=0,
        @freq_relative_interval=0,
        @freq_recurrence_factor=1,
        @active_start_date=20240205,
        @active_end_date=99991231,
        @active_start_time=182000,
        @active_end_time=235959
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
COMMIT TRANSACTION
GOTO EndSave
QuitWithRollback:
    IF (@@TRANCOUNT > 0) ROLLBACK TRANSACTION
EndSave:
GO
```

## DW\_etl\_procs.sql

[Open the file](inputs/DW_etl_procs.sql) · SQL code, 20 KB

```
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
```

## DW\_incident\_log.xlsx

[Open the file](inputs/DW_incident_log.xlsx) · Excel workbook, 8 KB

**Sheet: Incidents**

| Date | Day | Job | Step | What I saw | Cause | What fixed it | Board ready by 5:15? | Fixed at |
|---|---|---|---|---|---|---|---|---|
| 2025-08-14 | Thu | DW\_Nightly\_Load | 9 Load FactTankSnapshot | Marts step failed at 2:31 am, I restarted from step 6. Board showed every tank twice | Tank readings for the night loaded twice. Step 9 had already run once | Deleted that batch’s rows from dw.FactTankSnapshot, ran step 9 and the marts again, refreshed the board | No | 6:20 am |
| 2025-09-08 | Mon | DW\_Nightly\_Load | 1 Open batch | “Batch 749 is still open” (Error 50010) | Sunday’s load had stopped at step 8 and I did not see the text | Started Sunday’s batch again at step 8 and let it finish, then ran the job from step 1 for Monday | No | 6:05 am |
| 2025-10-05 | Sun | DW\_Nightly\_Load | 8 Load FactDelivery | “The transaction log for database CRF\_DW is full” (Error 9002). Sunday full reload | Log drive L: full, log backups had been failing since Friday | Russell ran the log backup and cleared space. Started at step 8 | Yes | 4:40 am |
| 2025-10-22 | Wed | DW\_Nightly\_Load | 6 Load dimensions | “Cannot insert duplicate key row … UX\_DimCustomer\_Current” (Error 2601) | Customer 30418 was in FuelTrac twice, one active and one not | Deleted the inactive one from stg.Customer, started at step 6. Ravi merged the accounts later that morning | Yes | 3:50 am |
| 2025-11-27 | Thu | DW\_RackPrice\_Load | 1 Stage rack file | File not found (Error 50020) | Thanksgiving, no prices posted | None needed. Margin uses the last posted price | n/a | n/a |
| 2025-12-17 | Wed | DW\_Nightly\_Load | 10 Refresh marts | No text. Still running at 4:15 am | Edward’s margin workbook left open overnight and holding mart.MarginDaily | Killed the session, step went on by itself and finished | Yes | 4:41 am |
| 2025-12-25 | Thu | DW\_RackPrice\_Load | 1 Stage rack file | File not found (Error 50020) | Christmas Day | None needed | n/a | n/a |
| 2026-01-26 | Mon | DW\_Nightly\_Load | Job did not run | Server room lost power in the ice storm, Saturday night to Monday 9:30 am. Two nights missed (batch dates 1/24 and 1/25) | Power | Opened 1/24 by date and ran from step 2, then the same for 1/25 | No | 2:10 pm |
| 2026-02-08 | Sun | DW\_Nightly\_Load | 3 Stage FuelTrac | “Communication link failure” at 2:38 am, and again on both retries. Sunday full reload | Network switch | Started at step 3 at 3:20 am as a full reload. Should have dropped to a weeknight load | No | 6:25 am |
| 2026-03-10 | Tue | DW\_Nightly\_Load | 3 Stage FuelTrac | “Login timeout expired” (Error 7399) | CRF-APP01 being patched. Russell has moved patching to the second Tuesday | Waited until it was back, started at step 3 at 3:05 am | Yes | 4:25 am |
| 2026-03-29 | Sun | DW\_Nightly\_Load | 3 Stage FuelTrac | “Communication link failure” at 2:41 am. Sunday full reload | Same switch. Russell replaced it 3/30 | Abandoned the batch, opened a new one with @FullReload = 0, started at step 2 at 2:55 am | Yes | 4:19 am |
| 2026-04-14 | Tue | DW\_Nightly\_Load | 3 Stage FuelTrac | “Login timeout expired” (Error 7399) | Patch night | Started at step 3 at 3:02 am | Yes | 4:21 am |
| 2026-04-22 | Wed | DW\_Nightly\_Load | 2 Wait for inbound files | BOL file never came, job failed at 2:15 am | TermLink outage, they said not before mid-morning | Copied the header-only file in as BOL\_20260421.csv and started at step 2 at 2:50 am. Real file came 11:20 am, ran the BOL stage, lifts and marts by hand | Yes | 4:14 am; margin 12:05 pm |
| 2026-05-05 | Tue | DW\_Nightly\_Load | 2 Wait for inbound files | BOL file late, got it on the third retry | TermLink running behind | None needed | Yes | n/a |
| 2026-05-12 | Tue | DW\_Nightly\_Load | 3 Stage FuelTrac | “Login timeout expired” (Error 7399) | Patch night | Started at step 3 at 3:08 am | Yes | 4:26 am |
| 2026-05-14 | Thu | DW\_RackPrice\_Load | 1 Stage rack file | File not found (Error 50020) | Rosa was out, nobody saved it | Rosa saved it from home, started the job again at 7:12 pm | n/a | 7:13 pm |
| 2026-05-19 | Tue | DW\_Nightly\_Load | 5 Stage tank readings | No text, job showed Succeeded. Yolanda called at 5:40 am, tank dates on the board were a day old | TankPoint did not send the file | TankPoint sent it at 7:05 am. Ran steps 5, 9 and 10 by hand and refreshed the board | Yes, with old readings | 7:40 am |
| 2026-05-21 | Thu | DW\_Nightly\_Load | 10 Refresh marts | Deadlock (Error 1205) on first try | Someone querying the marts | None needed, the retry worked | Yes | n/a |
| 2026-05-25 | Mon | DW\_RackPrice\_Load | 1 Stage rack file | File not found (Error 50020) | Memorial Day | None needed | n/a | n/a |
| 2026-05-27 | Wed | DW\_Nightly\_Load | 4 Stage BOL file | “Conversion failed … ‘8,512’” (Error 245) | One BOL had a comma in the gross gallons | Kept the original, took out the comma, started at step 4 at 2:58 am. Told Jonathan | Yes | 3:56 am |
| 2026-06-09 | Tue | DW\_Nightly\_Load | 3 Stage FuelTrac | “Login timeout expired” (Error 7399) | Patch night | Started at step 3 at 3:04 am | Yes | 4:24 am |

## RB-03\_FuelTrac\_Nightly\_Backup.docx

[Open the file](inputs/RB-03_FuelTrac_Nightly_Backup.docx) · Word document, 39 KB

| **System**            | FuelTrac database on CRF-APP01       |
|-----------------------|--------------------------------------|
| **Owner**             | Ravi Knight, FuelTrac administrator  |
| **Overnight on call** | Russell Walsh                        |
| **Approved by**       | Russell Walsh, IT Manager, 2/11/2026 |
| **Version**           | 2.1                                  |

#### If the phone just went off

| **The text says**      | **Do this**                                                                                         | **Detail** |
|------------------------|-----------------------------------------------------------------------------------------------------|------------|
| Backup to disk failed  | Check free space on the backup share. Clear it if it is full, then start the job again from step 1. | 5.1        |
| Verify failed          | Start the job again from step 1. If it fails twice, call Ravi.                                      | 5.2        |
| Copy to offsite failed | Leave it until morning. Email Ravi.                                                                 | 5.3        |

#### 1 What this job does

Takes a full copy of the FuelTrac database every night, checks that the copy can be read, and sends it offsite. FuelTrac is where orders, invoices and customer accounts live. If the server dies we go back to this copy, so we could lose up to one day of entries.

#### 2 When it runs and when it has to be done

Starts at 11:00 pm every night. Usually done by 11:40 pm. It has to be finished by 1:00 am, because the warehouse load starts reading FuelTrac at 1:15 am and the two together slow the server badly.

#### 3 Before you start

Connect by VPN, then open SQL Server Management Studio and connect to CRF-APP01 with your own Windows login. The job is under SQL Server Agent \> Jobs \> FuelTrac_Full_Backup. To start it, right-click and choose Start Job at Step.

#### 4 Step by step

| **Step**          | **What it does**                                           | **Usually** | **Safe to run again?**             |
|-------------------|------------------------------------------------------------|-------------|------------------------------------|
| 1 Backup to disk  | Writes FuelTrac_yyyymmdd.bak to \\CRF-FS01\sqlbak\fueltrac | 25 min      | Yes. It overwrites tonight’s file. |
| 2 Verify          | Reads the file back and checks it                          | 9 min       | Yes. It changes nothing.           |
| 3 Copy to offsite | Copies the file to the offsite vault                       | 6 min       | Yes. It replaces the earlier copy. |

#### 5 When it fails

##### 5.1 Backup to disk

Nearly always the share is full (“There is not enough space on the disk”). A backup file is about 38 GB.

1.  Open \\CRF-FS01\sqlbak\fueltrac and delete the oldest .bak files. Keep the newest seven.

2.  Start the job at step 1.

3.  If it is now past 1:00 am, do not start it. Email Ravi and he will run it at noon.

##### 5.2 Verify

The file on disk is bad. Start the job at step 1 so that a new file is written. Starting at step 2 only reads the same bad file again. After a second failure call Ravi at any hour.

##### 5.3 Copy to offsite

The good copy is still on our own file server, so this can wait. Email Ravi and he will copy it in the morning.

#### 6 How to tell it worked

The job shows Succeeded, and the folder has a file with today’s or last night’s date of about 38 GB.

#### 7 Who to call

| **Who**       | **For**                   | **Phone**    | **When**                                  |
|---------------|---------------------------|--------------|-------------------------------------------|
| Ravi Knight   | Anything in FuelTrac      | 225-555-0137 | Any hour for 5.2; otherwise after 7:00 am |
| Russell Walsh | Server or file share down | 225-555-0112 | Any hour                                  |

#### 8 Revision history

| **Version** | **Date**  | **By**    | **Change**                                                        |
|-------------|-----------|-----------|-------------------------------------------------------------------|
| 1.0         | 3/4/2024  | R. Knight | First issue                                                       |
| 2.0         | 9/16/2025 | R. Knight | Added offsite copy                                                |
| 2.1         | 2/11/2026 | R. Knight | Keep seven files, was ten; front table added at Russell’s request |

## RE\_When\_the\_numbers\_are\_late.eml

[Open the file](inputs/RE_When_the_numbers_are_late.eml) · email, 2 KB

```
From: Yolanda Salazar <yolanda.salazar@comiteriverfuels.com>
To: Nadia Castillo <nadia.castillo@comiteriverfuels.com>
Cc: Edward Kim <edward.kim@comiteriverfuels.com>, Jack Dixon <jack.dixon@comiteriverfuels.com>
Date: Wed, 17 Jun 2026 09:42:18 -0500
Subject: RE: When the numbers are late, what do you need to hear?

Nadia,

Thanks for asking before you go. From the dispatch side:

My dispatchers open the board at 5:30 and the first trucks leave at 6:00. That is seven days a week. Sunday is light but I still need it.

If the board is not going to be ready, call me. Do not email, I will not see it. I need the call by 4:45 so I have time to pull open orders out of FuelTrac and build the loads by hand. If you are not sure at 4:45, call me anyway.

If the board is up but the tank readings are yesterday's, text me. We can live with it, but my people will phone the big accounts for a stick reading before they send a truck.

I do not need to know about anything else at that hour.

Enjoy that baby.

Yolanda Salazar
Dispatch Manager
Comite River Fuels, Inc.
225-555-0121


-----Original Message-----
From: Edward Kim <edward.kim@comiteriverfuels.com>
Sent: Wednesday, June 17, 2026 8:11 AM
To: Nadia Castillo <nadia.castillo@comiteriverfuels.com>
Cc: Yolanda Salazar; Jack Dixon
Subject: RE: When the numbers are late, what do you need to hear?

Nadia,

We use Daily Margin in the 8:30 pricing meeting, Monday to Friday. Please email Rosa and me by 8:00 if it is late, if it is missing a day of lifts, or if it is running on an old rack price. That is all I need. No calls overnight.

Edward


-----Original Message-----
From: Nadia Castillo <nadia.castillo@comiteriverfuels.com>
Sent: Tuesday, June 16, 2026 4:55 PM
To: Yolanda Salazar; Edward Kim
Cc: Jack Dixon
Subject: When the numbers are late, what do you need to hear?

Hi both,

Jack starts taking the overnight calls for the warehouse on July 1 and I would like the instructions to say who hears what, and by when. When do you need your report, and what should he do if it is late or only part right?

Thank you!
Nadia
```

## Warehouse\_notes\_NCastillo.docx

[Open the file](inputs/Warehouse_notes_NCastillo.docx) · Word document, 39 KB

#### Warehouse notes

Nadia Castillo. Last tidied 6/18/2026.

##### Where things are

- CRF-SQL02: SQL Server 2019 Standard. Database CRF_DW, the SQL Agent jobs and the Power BI gateway are all on it.

- CRF-APP01: FuelTrac. We read it through a linked server named FUELTRAC. To see if it is answering: EXEC sp_testlinkedserver N'FUELTRAC'

- CRF-FS01: file server. Everything inbound is under \\CRF-FS01\edi.

- Power BI: workspace CRF Operations, datasets Dispatch Board and Daily Margin. Both refresh on their own at 5:15 am. By hand: open the workspace, point at the dataset, Refresh now. Takes about 6 minutes each.

##### Files that come in

| **File**          | **From**                               | **Folder**   | **Here by** | **Notes**                                                                                                             |
|-------------------|----------------------------------------|--------------|-------------|-----------------------------------------------------------------------------------------------------------------------|
| BOL_yyyymmdd.csv  | TermLink, our BOL service              | \edi\bol\in  | 12:45 am    | Dated for the business day, so the file that lands early Tuesday has Monday’s date. Job moves it to \edi\bol\archive. |
| TANK_yyyymmdd.csv | TankPoint, customer tank monitors      | \edi\tank\in | 12:30 am    | Same dating. Moves to \edi\tank\archive. 412 tanks.                                                                   |
| RACK_yyyymmdd.csv | Rosa saves it from the supplier portal | \edi\rack\in | 6:10 pm     | Dated for the evening it takes effect. Mon to Sat. Nothing is posted on holidays. Stays in the folder.                |

There is a header-only BOL file, BOL_HEADER_ONLY.csv, in \\CRF-FS01\edi\bol\template.

##### Access

Jack’s login, CRF\jdixon, is in the dw_oncall role. Russell and I checked it on 6/18. He can start and stop the jobs, run any of the etl, stg, dw and mart procedures, read anything in CRF_DW, delete rows in stg and dw, see who is blocking and kill a session, get at the \edi folders, and refresh the two Power BI datasets. He cannot change a procedure or a job, or restart the server.

##### Alerts

A failed job emails dw-alerts@comiteriverfuels.com, which goes to the on-call phone (225-555-0190) as a text. Only a failed job does that. A job that is stuck, or one that finished without the tanks, sends nothing, so I set an alarm for 4:15 and look at etl.vLastNight on my phone. On a Sunday it is often still on the marts at that point and that is fine.

##### Things I have learned

- Second Tuesday of the month: Russell patches CRF-APP01 from 1:00 to 3:00 am, so the FuelTrac step fails that night. Started in March. I wait until it is back and start again from that step.

- BOL file not here: TermLink’s desk is open all night and can usually resend in half an hour. It drops into the in folder by itself. If it is not going to come in time, copy the header-only file into the in folder under the missing name and go on. Dispatch gets its board, the margin report just has no lifts for that day. When the real file turns up, put it in and run the BOL stage, the lifts and the marts by hand.

- The by-hand fixes only work on the newest batch. Once the next night has started, leave it for the warehouse person in the morning.

- Sunday is the full reload. It is the only thing that catches invoices deleted in FuelTrac. Missing one Sunday does no harm, the next one catches up. So if a Sunday is running late I abandon the batch, open a new one with @FullReload = 0 and let it run like a weeknight.

- A bad line in the BOL file: the file is still in the in folder because the job only moves it once it has loaded. Keep a copy of the original as BOL_yyyymmdd_orig.csv, fix the line if it is plain what it should be, take it out if it is not. Either way send Jonathan the BOL number the same morning. He gets TermLink to send a correction.

- Missed nights: open the batch by hand with its date, then start the job at step 2. Oldest first. Files for missed nights wait in the in folder.

- Marts step normally takes 20 minutes or so. If it has been going over 40 someone has a query open on the mart tables, usually a workbook left open overnight.

- Typical counts in vLastNight: lifts 90 to 140 on a weekday and 25 to 50 for a Saturday or Sunday, tanks 400 to 412. Batch numbers go up by one a night, plus one for any abandoned.

##### People

| **Who**           | **What for**                                 | **Phone**                        | **Hours**                   |
|-------------------|----------------------------------------------|----------------------------------|-----------------------------|
| Winona Rogers     | Warehouse, from 6/23. Second call after Jack | 225-555-0148                     | Any hour                    |
| Jack Dixon        | Overnight on call, from 7/1                  | 225-555-0190 (on-call phone)     | Any hour                    |
| Russell Walsh     | Servers, network, disk space, VPN            | 225-555-0112                     | Any hour                    |
| Ravi Knight       | FuelTrac: bad or duplicate records           | 225-555-0137                     | After 7:00 am               |
| Yolanda Salazar   | Dispatch Manager, Dispatch Board             | 225-555-0121                     | In from 4:30 am, seven days |
| Edward Kim        | Controller, Daily Margin                     | 225-555-0126                     | Email first                 |
| Rosa Pruitt       | Pricing analyst, rack price file             | 225-555-0133                     | Until 9:00 pm               |
| Jonathan Perkins  | Billing, BOL corrections                     | 225-555-0129                     | After 7:00 am               |
| TermLink support  | BOL file                                     | 800-555-0164, customer no. 20719 | 24 hours                    |
| TankPoint support | Tank file                                    | 800-555-0182, account CRF-LA     | 6:00 am to 8:00 pm          |

##### Also on that server, not part of these two jobs

CRF_DW full backup at 12:10 am, about 35 minutes. Index maintenance Sundays at noon. Russell looks after both.

## job\_history\_2026-05.csv

[Open the file](inputs/job_history_2026-05.csv) · CSV table, 68 KB

| job\_name | instance\_id | step\_id | step\_name | run\_status | run\_date | run\_time | run\_duration | retries\_attempted | message |
|---|---|---|---|---|---|---|---|---|---|
| DW\_Nightly\_Load | 418221 | 1 | Open batch | Succeeded | 20260501 | 11500 | 1 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 986 opened for 2026-04-30, full reload = 0 \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418222 | 2 | Wait for inbound files | Succeeded | 20260501 | 11502 | 2 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418223 | 3 | Stage FuelTrac | Succeeded | 20260501 | 11504 | 2515 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418224 | 4 | Stage BOL file | Succeeded | 20260501 | 14020 | 222 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418225 | 5 | Stage tank readings | Succeeded | 20260501 | 14243 | 117 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418226 | 6 | Load dimensions | Succeeded | 20260501 | 14401 | 626 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418227 | 7 | Load FactLift | Succeeded | 20260501 | 15028 | 740 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418228 | 8 | Load FactDelivery | Succeeded | 20260501 | 15808 | 1440 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418229 | 9 | Load FactTankSnapshot | Succeeded | 20260501 | 21248 | 117 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418230 | 10 | Refresh marts | Succeeded | 20260501 | 21405 | 2052 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418231 | 11 | Close batch | Succeeded | 20260501 | 23457 | 11 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 986 closed as COMPLETE \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418232 | 0 | (Job outcome) | Succeeded | 20260501 | 11500 | 12008 | 0 | The job succeeded.  The Job was invoked by Schedule 14 (Nightly 0115).  The last step to run was step 11 (Close batch). |
| DW\_RackPrice\_Load | 418233 | 1 | Stage rack file | Succeeded | 20260501 | 182000 | 4 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_RackPrice\_Load | 418234 | 2 | Load FactRackPrice | Succeeded | 20260501 | 182004 | 22 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_RackPrice\_Load | 418235 | 0 | (Job outcome) | Succeeded | 20260501 | 182000 | 26 | 0 | The job succeeded.  The Job was invoked by Schedule 17 (Mon-Sat 1820).  The last step to run was step 2 (Load FactRackPrice). |
| DW\_Nightly\_Load | 418236 | 1 | Open batch | Succeeded | 20260502 | 11500 | 1 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 987 opened for 2026-05-01, full reload = 0 \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418237 | 2 | Wait for inbound files | Succeeded | 20260502 | 11502 | 2 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418238 | 3 | Stage FuelTrac | Succeeded | 20260502 | 11505 | 2452 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418239 | 4 | Stage BOL file | Succeeded | 20260502 | 13957 | 236 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418240 | 5 | Stage tank readings | Succeeded | 20260502 | 14233 | 118 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418241 | 6 | Load dimensions | Succeeded | 20260502 | 14352 | 600 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418242 | 7 | Load FactLift | Succeeded | 20260502 | 14952 | 826 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418243 | 8 | Load FactDelivery | Succeeded | 20260502 | 15818 | 1908 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418244 | 9 | Load FactTankSnapshot | Succeeded | 20260502 | 21726 | 131 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418245 | 10 | Refresh marts | Succeeded | 20260502 | 21857 | 2258 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418246 | 11 | Close batch | Succeeded | 20260502 | 24155 | 5 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 987 closed as COMPLETE \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418247 | 0 | (Job outcome) | Succeeded | 20260502 | 11500 | 12701 | 0 | The job succeeded.  The Job was invoked by Schedule 14 (Nightly 0115).  The last step to run was step 11 (Close batch). |
| DW\_RackPrice\_Load | 418248 | 1 | Stage rack file | Succeeded | 20260502 | 182000 | 9 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_RackPrice\_Load | 418249 | 2 | Load FactRackPrice | Succeeded | 20260502 | 182009 | 10 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_RackPrice\_Load | 418250 | 0 | (Job outcome) | Succeeded | 20260502 | 182000 | 19 | 0 | The job succeeded.  The Job was invoked by Schedule 17 (Mon-Sat 1820).  The last step to run was step 2 (Load FactRackPrice). |
| DW\_Nightly\_Load | 418251 | 1 | Open batch | Succeeded | 20260503 | 11500 | 2 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 988 opened for 2026-05-02, full reload = 1 \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418252 | 2 | Wait for inbound files | Succeeded | 20260503 | 11502 | 2 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418253 | 3 | Stage FuelTrac | Succeeded | 20260503 | 11504 | 13354 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418254 | 4 | Stage BOL file | Succeeded | 20260503 | 24859 | 308 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418255 | 5 | Stage tank readings | Succeeded | 20260503 | 25208 | 129 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418256 | 6 | Load dimensions | Succeeded | 20260503 | 25337 | 610 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418257 | 7 | Load FactLift | Succeeded | 20260503 | 25948 | 720 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418258 | 8 | Load FactDelivery | Succeeded | 20260503 | 30709 | 4023 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418259 | 9 | Load FactTankSnapshot | Succeeded | 20260503 | 34733 | 126 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418260 | 10 | Refresh marts | Succeeded | 20260503 | 34900 | 2358 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418261 | 11 | Close batch | Succeeded | 20260503 | 41258 | 8 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 988 closed as COMPLETE \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418262 | 0 | (Job outcome) | Succeeded | 20260503 | 11500 | 25807 | 0 | The job succeeded.  The Job was invoked by Schedule 14 (Nightly 0115).  The last step to run was step 11 (Close batch). |
| DW\_Nightly\_Load | 418263 | 1 | Open batch | Succeeded | 20260504 | 11500 | 1 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 989 opened for 2026-05-03, full reload = 0 \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418264 | 2 | Wait for inbound files | Succeeded | 20260504 | 11502 | 2 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418265 | 3 | Stage FuelTrac | Succeeded | 20260504 | 11504 | 2800 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418266 | 4 | Stage BOL file | Succeeded | 20260504 | 14304 | 237 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418267 | 5 | Stage tank readings | Succeeded | 20260504 | 14541 | 136 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418268 | 6 | Load dimensions | Succeeded | 20260504 | 14718 | 520 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418269 | 7 | Load FactLift | Succeeded | 20260504 | 15239 | 701 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418270 | 8 | Load FactDelivery | Succeeded | 20260504 | 15940 | 1519 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418271 | 9 | Load FactTankSnapshot | Succeeded | 20260504 | 21459 | 139 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418272 | 10 | Refresh marts | Succeeded | 20260504 | 21638 | 2001 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_Nightly\_Load | 418273 | 11 | Close batch | Succeeded | 20260504 | 23640 | 9 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 989 closed as COMPLETE \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418274 | 0 | (Job outcome) | Succeeded | 20260504 | 11500 | 12150 | 0 | The job succeeded.  The Job was invoked by Schedule 14 (Nightly 0115).  The last step to run was step 11 (Close batch). |
| DW\_RackPrice\_Load | 418275 | 1 | Stage rack file | Succeeded | 20260504 | 182000 | 9 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_RackPrice\_Load | 418276 | 2 | Load FactRackPrice | Succeeded | 20260504 | 182009 | 19 | 0 | Executed as user: CRF\\svc\_dwetl. The step succeeded. |
| DW\_RackPrice\_Load | 418277 | 0 | (Job outcome) | Succeeded | 20260504 | 182000 | 28 | 0 | The job succeeded.  The Job was invoked by Schedule 17 (Mon-Sat 1820).  The last step to run was step 2 (Load FactRackPrice). |
| DW\_Nightly\_Load | 418278 | 1 | Open batch | Succeeded | 20260505 | 11500 | 1 | 0 | Executed as user: CRF\\svc\_dwetl. Batch 990 opened for 2026-05-04, full reload = 0 \[SQLSTATE 01000\] (Message 0).  The step succeeded. |
| DW\_Nightly\_Load | 418279 | 2 | Wait for inbound files | Retry | 20260505 | 11502 | 1 | 0 | Executed as user: CRF\\svc\_dwetl. File not found: \\\\CRF-FS01\\edi\\bol\\in\\BOL\_20260504.csv \[SQLSTATE 42000\] (Error 50020).  The step failed. |

… (408 more rows in the original file)
