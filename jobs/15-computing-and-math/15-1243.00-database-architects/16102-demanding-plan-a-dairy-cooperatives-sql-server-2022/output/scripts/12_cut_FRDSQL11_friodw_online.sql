/* ==============================================================================================
   12_cut_FRDSQL11_friodw_online.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 07:38, as soon as FrioDW_diff.bak is in X:\Seed
   Run by      C. Guzman. T. Brooks checks the result at 10:45
   Allow       2 h 04 min (copy and restore 47, recovery 6, physical check 71, rehearsal 2)
   Purpose     Brings FrioDW online on FRDSQL11 and checks it. Installs the procedures that
               let the nightly load write the dispatch plan first. Users still read FRDSQL01.
   Stop if     CHECKDB reports an error. Keep the messages and call T. Brooks.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

RESTORE DATABASE FrioDW FROM DISK = N'X:\Seed\FrioDW_diff.bak' WITH NORECOVERY, CHECKSUM, STATS = 10;
RESTORE DATABASE FrioDW WITH RECOVERY;
GO
DBCC CHECKDB (N'FrioDW') WITH PHYSICAL_ONLY, NO_INFOMSGS;      -- DBS-07 4.2
GO
DECLARE @o sysname, @sql nvarchar(max);
SELECT @o = owner_name FROM DBAdmin.cr0117.DatabaseInfo WHERE name = N'FrioDW';
SET @sql = N'ALTER AUTHORIZATION ON DATABASE::FrioDW TO ' + QUOTENAME(@o) + N';';      -- same owner as today, so cross-database access does not widen
EXEC sys.sp_executesql @sql;
ALTER DATABASE FrioDW SET TRUSTWORTHY OFF;
ALTER DATABASE FrioDW SET QUERY_STORE = ON (OPERATION_MODE = READ_WRITE, QUERY_CAPTURE_MODE = AUTO, MAX_STORAGE_SIZE_MB = 4096, CLEANUP_POLICY = (STALE_QUERY_THRESHOLD_DAYS = 60));
GO
USE FrioDW;
GO
/* The dispatch plan on its own. Same rule as in etl.usp_CloseLoad: 28-day average by route. Safe to repeat. */
CREATE OR ALTER PROCEDURE etl.usp_WriteDispatchPlan @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    DELETE dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, 1, @LoadDate);
    INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt)
    SELECT DATEADD(DAY, 1, @LoadDate), RouteKey, AVG(NetLb * 1.0), SYSDATETIME() FROM dbo.FactIntake
    WHERE  DateKey > CONVERT(int, CONVERT(char(8), DATEADD(DAY, -28, @LoadDate), 112)) GROUP BY RouteKey;
    IF @@ROWCOUNT = 0 THROW 51050, 'Dispatch plan would be empty', 1;
COMMIT;
GO
/* First step of job DW - Nightly load. If the intake load fails, the plan is still written from the days already loaded. */
CREATE OR ALTER PROCEDURE etl.usp_DispatchPlanFirst @LoadDate date
AS
SET NOCOUNT ON;
IF EXISTS (SELECT 1 FROM dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, 1, @LoadDate)) RETURN;      -- a plan that is already on the board is not changed
DECLARE @err nvarchar(2048);
BEGIN TRY
    EXEC etl.usp_LoadDimProducer;
    EXEC etl.usp_LoadFactIntake @LoadDate = @LoadDate;
END TRY
BEGIN CATCH
    SET @err = N'Intake load failed, plan written from earlier days: ' + ERROR_MESSAGE();
    IF @@TRANCOUNT > 0 ROLLBACK;
END CATCH;
EXEC etl.usp_WriteDispatchPlan @LoadDate = @LoadDate;
IF @err IS NOT NULL THROW 51051, @err, 1;
GO
/* As before, but it does not write the plan a second time */
ALTER PROCEDURE etl.usp_CloseLoad @LoadDate date
AS
SET NOCOUNT ON;
UPDATE etl.LoadControl SET FinishedAt = SYSDATETIME(), StatusCode = 'OK' WHERE LoadDate = @LoadDate;
IF NOT EXISTS (SELECT 1 FROM dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, 1, @LoadDate))
    EXEC etl.usp_WriteDispatchPlan @LoadDate = @LoadDate;
GO
IF USER_ID(N'FRD\svc_dwload') IS NOT NULL GRANT EXECUTE ON SCHEMA::etl TO [FRD\svc_dwload];
GO
SELECT name, state_desc, compatibility_level, recovery_model_desc, SUSER_SNAME(owner_sid) AS owner FROM sys.databases WHERE name = N'FrioDW';      -- ONLINE, 130, SIMPLE
PRINT 'FrioDW is online on FRDSQL11 and its physical check is clean.';
GO
